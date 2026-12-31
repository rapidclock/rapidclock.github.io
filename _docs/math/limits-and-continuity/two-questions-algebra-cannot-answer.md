---
title: "Two Questions Algebra Cannot Answer"
description: "How fast was the car at the moment when it passed the sign? How much water went through the gate while the flow kept changing? Both questions defeat ordinary algebra: the first ends in 0 divided by 0, the second needs a sum with no last term. This lesson answers both with one new idea, the limit, and finds that the two questions undo each other. You work out speeds at an instant and areas under curves by hand, say how large the error of an approximation is, and meet a case in which an approximation gets closer and closer to a picture and stays wrong. The paper is George Berkeley's attack of 1734 on the first users of this idea."
level: Intermediate
time: 150 min
math: true
prereqs:
  - /math/functions/reading-a-graph/
  - /math/advanced-algebra/sums-worth-knowing/
  - /math/advanced-algebra/infinite-geometric-series/
next:
  - /math/limits-and-continuity/limits-from-tables-and-graphs/
---

## The problem

A car brakes hard on a dry road. Its event recorder shows that after t seconds of braking the car has covered

$$s(t) = 30t - 3t^2 \text{ metres}$$

until it stands still. After 2 seconds it passes a sign, 48 metres from the point where the braking began. Behind the sign the limit is 50 km/h. The insurance company wants to know one number: how fast was the car when it passed the sign?

{% include figure.html name="two-brake" caption="The position of the car. Between two dots you can always work out an average speed. The question is about one dot." %}

A speed is a distance divided by a time, so divide.

- From the start to the sign: $$\tfrac{48}{2} = 24$$ m/s. That is 86 km/h. But the car was slowing down all the time, so this average holds the fast beginning. At the sign it was slower.
- Over the whole stop: the car stands after 5 seconds and 75 metres, and $$\tfrac{75}{5} = 15$$ m/s, or 54 km/h. This average holds the slow end as well. At the sign the car was faster.

Neither number belongs to the sign. So take the moment of the sign alone. In that moment the car covers 0 metres in 0 seconds, and $$\tfrac{0}{0}$$ is not a number. A photograph of the car at the sign shows a car. It does not show a speed.

Here is a second question. Someone opens a sluice gate, slowly and steadily. After t minutes the water flows through it at the rate

$$f(t) = 3t^2 \text{ cubic metres per minute}$$

After ten minutes the gate is wide open, and the flow is 300 cubic metres per minute. How much water has gone through in these ten minutes?

{% include figure.html name="two-gate" caption="The flow through the gate. With a constant flow the amount of water would be a rectangle: flow times minutes. This region has a curved top." %}

Water is flow times time, so multiply. But which flow? The flow at the end gives 3000 cubic metres, which is far too much. The flow after five minutes, 75, gives 750. The mean of the first and the last flow, 150, gives 1500. Three attempts, three answers, and no reason to trust one of them.

The first question divides by a time that is 0. The second multiplies by a flow that never stands still. All the algebra of the last seven stages does not help, because the trouble is not in the algebra.

**What can a speed at one instant mean, how do you add up a flow that keeps changing, and what do the two questions have to do with each other?**

## Building the idea

### Step 1: Shrink the stretch of time

You cannot use one moment, but you can use two that are close together. Take the sign, at 2 seconds, and a moment h seconds later. Work out the average speed between them:

$$\text{average speed} = \frac{s(2 + h) - s(2)}{h}$$

For h = 1 the car goes from 48 m to 63 m, so its average speed is 15 m/s. Now make h smaller.

| h in seconds | position after 2 + h seconds | average speed in m/s |
| --- | --- | --- |
| 1 | 63 | 15 |
| 0.5 | 56.25 | 16.5 |
| 0.1 | 49.77 | 17.7 |
| 0.01 | 48.1797 | 17.97 |
| 0.001 | 48.017997 | 17.997 |

You can also look back, at a moment shortly before the sign. Then h is negative. For h = −1 the car goes from 27 m to 48 m in one second, which is 21 m/s.

| h in seconds | position after 2 + h seconds | average speed in m/s |
| --- | --- | --- |
| −1 | 27 | 21 |
| −0.5 | 38.25 | 19.5 |
| −0.1 | 46.17 | 18.3 |
| −0.01 | 47.8197 | 18.03 |
| −0.001 | 47.981997 | 18.003 |

After the sign the averages are a little below 18, and before the sign they are a little above. Both columns close in on the same number.

### Step 2: One number that all of them agree on

A table suggests 18. Algebra shows it. Work out the average speed with the letter h:

$$\begin{aligned} s(2 + h) &= 30(2 + h) \\[4pt] &\quad {} - 3(4 + 4h + h^2) \\[4pt] &= 48 + 18h - 3h^2 \\[4pt] \frac{s(2 + h) - s(2)}{h} &= \frac{18h - 3h^2}{h} = 18 - 3h \end{aligned}$$

The last step divides by h, so it holds for every h except 0. That is no loss. The question was about short stretches of time, and every stretch, however short, has an h that is not 0.

Now read the result, $$18 - 3h$$. How close does the average speed come to 18? As close as anybody wants. Somebody asks for an average within 0.01 of 18. Take any h shorter than a 300th of a second, because then 3h is less than 0.01. Somebody asks for a millionth. Take any h shorter than a three-millionth of a second. No wish is so strict that it cannot be met, and once it is met it stays met for every shorter h.

No other number has this property. Try 17.9. As soon as h is shorter than a hundredth of a second, the averages lie between 17.97 and 18.03, and they never come back to 17.9.

So the short stretches single out one number. It is called the **limit** of the average speeds as h goes to 0, and it is written

$$\lim_{h \to 0} \frac{s(2 + h) - s(2)}{h} = 18$$

Read it aloud: "the limit, as h goes to zero, of the average speed is 18". In words: the quotient comes as close to 18 as you like, and stays that close, for every h that is near enough to 0 and is not 0 itself.

Now the question of the insurance company can be answered, because it has a meaning. The **speed at an instant** is the limit of the average speeds over shorter and shorter stretches around that instant. At the sign it was 18 m/s, which is 64.8 km/h. The car was too fast.

This is a decision about the meaning of a word, and it is the right one. Any instrument in the car, however quick, measures over some short stretch of time. As long as its readings are exact, a quicker instrument comes closer to 18. (What happens when they are rounded is Example 3.)

### Step 3: What the limit looks like

On the graph an average speed is the slope of a line through two points of the curve, a **chord**. Lesson 3.2 read average rates of change that way and called the line a secant line. (Strictly, the chord is the piece between the two points.) When h shrinks, the second point slides along the curve towards the first, and the chord turns.

{% include figure.html name="two-chords" caption="Chords from the sign to later points. As the second point slides towards the sign, the chord turns towards one line, which only touches the curve there." %}

The chords settle on one line through the point of the sign. It has the slope 18, and near the sign it runs along the curve without crossing it. That line is the **tangent line** of the curve at this point, or for short its tangent, from the Latin word for touching. So the speed at an instant is the slope of the tangent.

Another way to see it is to zoom in. Look at the curve through a window that gets smaller and smaller, and blow each window up to the same size.

{% include figure.html name="two-zoom" caption="Three windows round the sign, each blown up to the same size. The bend goes away. What is left is a straight line, and a straight line has a slope." %}

In the last window you see a straight line. A bent curve has no single slope, but this curve, looked at closely enough, stops being bent. The limit is the slope that you see then. Not every curve does you this favour, as Problem 8 shows.

{% include viz.html type="function-plot" family="chord" caption="Move h towards 0 from both sides and read the slope of the chord. Then set h to 0, and see what the formula has to say. Then try another point." %}

### Step 4: Hem the water in

Now the sluice gate. The trouble was that the flow never stands still. So cut the ten minutes into ten pieces of one minute each. Within one minute the flow still changes, but you know between which two values. The flow only rises. So during the fourth minute, from t = 3 to t = 4, it is at least $$f(3) = 27$$ and at most $$f(4) = 48$$ cubic metres per minute. Between 27 and 48 cubic metres went through in that minute.

Do that for all ten minutes and add. With the lower value each time:

$$\begin{aligned} &0 + 3 + 12 + 27 + 48 + 75 + 108 + 147 \\[4pt] &\quad {} + 192 + 243 \\[4pt] &\quad = 855 \end{aligned}$$

With the higher value each time:

$$\begin{aligned} &3 + 12 + 27 + 48 + 75 + 108 + 147 + 192 \\[4pt] &\quad {} + 243 + 300 \\[4pt] &\quad = 1155 \end{aligned}$$

So more than 855 and less than 1155 cubic metres went through. This is not an estimate. It is certain.

{% include figure.html name="two-stairs" caption="Ten columns under the curve, and ten columns that reach above it. The water is the region under the curve, so it lies between the two sums." %}

The two sums share nearly all their terms. They differ only by the first of one list and the last of the other: $$1155 - 855 = 300 - 0$$. In general, for a rising flow,

$$\begin{aligned} \text{gap} &= (\text{last flow} - \text{first flow}) \\[4pt] &\quad \cdot \text{width of one column} \end{aligned}$$

That is a very useful fact, because you control the width. Take 20 columns of half a minute, and the gap is 150. Take 1000 columns, and it is 3.

| columns | too little | too much | gap |
| --- | --- | --- | --- |
| 5 | 720 | 1320 | 600 |
| 10 | 855 | 1155 | 300 |
| 20 | 926.25 | 1076.25 | 150 |
| 100 | 985.05 | 1015.05 | 30 |
| 1000 | 998.5005 | 1001.5005 | 3 |

{% include viz.html type="function-plot" family="columns" caption="Another rising curve. Raise the number of columns and watch the gap. Each time the number of columns doubles, the gap is halved." %}

### Step 5: One number that fits into every gap

The two columns of the table close in on 1000. Again algebra turns the guess into certainty. Cut the ten minutes into n pieces. Each is $$\tfrac{10}{n}$$ minutes wide, and the k-th piece ends at $$t = \tfrac{10k}{n}$$. The sum with the higher values is

$$\frac{10}{n} \sum_{k=1}^{n} 3\left(\frac{10k}{n}\right)^2 = \frac{3000}{n^3} \sum_{k=1}^{n} k^2$$

Lesson 5.3 found the sum of the first n squares, $$\tfrac{n(n+1)(2n+1)}{6}$$. Put it in and give each factor one of the three n below the line:

$$\begin{aligned} \text{too much} &= \frac{3000}{6} \cdot \frac{n}{n} \cdot \frac{n+1}{n} \cdot \frac{2n+1}{n} \\[4pt] &= 1000 \left(1 + \frac{1}{n}\right)\left(1 + \frac{1}{2n}\right) \end{aligned}$$

The sum with the lower values has the same terms without the last square. It is the sum of the first n − 1 squares, and the same steps give

$$\text{too little} = 1000 \left(1 - \frac{1}{n}\right)\left(1 - \frac{1}{2n}\right)$$

Test both with n = 10: $$1000 \cdot 1.1 \cdot 1.05 = 1155$$ and $$1000 \cdot 0.9 \cdot 0.95 = 855$$. Good.

The true amount of water lies between these two for every n. Could it be 1001? No. For n = 10,000 the upper sum is already 1000.15. Could it be 999? No, because the lower sum climbs past it. Only one number lies between "too little" and "too much" for every n, and that is 1000. So exactly 1000 cubic metres went through.

This is a limit again, of the same kind as before: as n grows without end, both sums come as close to 1000 as you like. In signs, $$\lim_{n \to \infty}$$ stands in front of the sum, read "the limit, as n goes to infinity". The ∞ is no number that n reaches. It says that n grows past every bound. Nobody ever adds up infinitely many columns. The limit is the number that all the finite sums point to.

Nothing here depended on the ten minutes. With T minutes in place of 10 the same steps give the volume

$$V(T) = T^3$$

### Step 6: The two questions undo each other

The gate has let through $$V(T) = T^3$$ cubic metres after T minutes. Ask the first question about this function: how fast does the volume grow at the moment T = 5?

$$\frac{(5 + h)^3 - 5^3}{h} = \frac{75h + 15h^2 + h^3}{h} = 75 + 15h + h^2$$

As h goes to 0 this goes to 75. And 75 is $$3 \cdot 5^2$$, the flow through the gate at that moment.

Of course it is. The speed at which the volume grows is the flow. You began with the flow, added it up to get the volume, and asking for the rate of the volume gave the flow back.

It works for the car as well. The steps of Step 2, with t in place of 2, give its speed at any moment: $$v(t) = 30 - 6t$$. The graph of this speed is a falling straight line. The area under it from 0 to 2 is a trapezium with the parallel sides 30 and 18 and the width 2:

$$\frac{30 + 18}{2} \cdot 2 = 48$$

These are the 48 metres to the sign. You began with the position, asked for its rate and got the speed, and adding up the speed gave the position back. More exactly, it gave the way since t = 0. A car that begins at the 200-metre mark has the same speeds, and they do not tell you the 200.

{% include figure.html name="two-undo" caption="Volume and flow. The slope of the left curve at 5 minutes is the height of the right curve there. The area under the right curve up to 5 minutes is the height of the left curve there." %}

| | from a total to its rate | from a rate to its total |
| --- | --- | --- |
| the question | how fast, at this instant? | how much, up to this instant? |
| on a graph | the slope of the curve | the area under the curve |
| what defeats algebra | the stretch of time would have to be 0 | the number of columns would have to be infinite |
| the limit | shorter and shorter stretches | more and more columns |
| name | the **derivative**, Stage 9 | the **integral**, Stage 10 |

That slope and area belong together is not obvious from a picture. It is the central discovery of this part of mathematics, which is called **calculus**, and it makes hard areas easy: to find the area under a curve, look for a function whose rate is the height of this curve. For the curve $$3t^2$$ that is $$t^3$$, and no columns are needed.

### Step 7: What is new, and three sentences to avoid

Algebra takes finitely many steps. You add, multiply, divide or draw a root, and after the last step you have the answer. Neither of our questions has a last step. Each has an endless supply of approximations, and the answer is the one number on which they agree. You have met such numbers before: the speed of a falling stone in lesson 3.7, the number e in lesson 4.2, the sum of an endless series in lesson 5.4. Each time a special trick found them. Here finding that number becomes an operation of its own, and it has its own rules. This stage is about them.

Three sentences are often heard here, and each does harm.

- "In the end, h becomes 0." It never does. If it did, you would divide by 0. The limit is a statement about the values for h near 0.
- "We take an infinitely small h." There is no such number among the real numbers. Every h in Step 2 was an ordinary number like 0.001.
- "So $$\tfrac{0}{0}$$ is 18." It is not. The same $$\tfrac{0}{0}$$ would turn up at another moment, where the speed is different. $$\tfrac{0}{0}$$ is the sign that the plain formula has nothing to say, and that you must look at the neighbours.

## Where the formula comes from

The two answers of this lesson came from two particular functions. The same steps work with letters, and then they give rules.

**The rate of a square.** Let the position be $$s(t) = at^2 + bt + c$$. Go h further and subtract:

$$\begin{aligned} s(t + h) - s(t) &= a\,(2th + h^2) + bh \\[4pt] \frac{s(t + h) - s(t)}{h} &= 2at + b + ah \end{aligned}$$

The constant c has cancelled: where the road begins has no influence on the speed. For h near 0 the last term is as small as you like, so the speed at the time t is

$$v(t) = 2at + b$$

With a = −3 and b = 30 this is the speed of the car, $$30 - 6t$$. The error of the average is $$ah$$, so it shrinks in step with h: half the stretch, half the error.

**The rate of a cube.** For $$V(t) = t^3$$ the quotient is $$3t^2 + 3th + h^2$$, and the last two terms go to 0. The rate is $$3t^2$$.

**The area under a square.** Take $$f(t) = kt^2$$ with a positive k, from 0 to T, and n columns of width $$\tfrac{T}{n}$$. The sum with the higher values is

$$\begin{aligned} &\frac{T}{n}\sum_{j=1}^{n} k\left(\frac{jT}{n}\right)^2 \\[4pt] &\quad = \frac{kT^3}{n^3} \cdot \frac{n(n+1)(2n+1)}{6} \\[4pt] &\quad = \frac{kT^3}{3}\left(1 + \frac1n\right)\left(1 + \frac{1}{2n}\right) \end{aligned}$$

and the lower sum has minus signs in the brackets. Both go to the same number, and the area is trapped between them. So it is

$$A(T) = \frac{kT^3}{3}$$

With k = 3 and T = 10 this is 1000. For k = 1 it says that the area under $$y = x^2$$ is one third of the box around it, whose sides are T and T². Archimedes knew this area more than two thousand years ago. Lesson 5.3 followed him when he used the same sum of squares for a spiral.

**The two definitions.** Here are the two ideas in general, for a function f. The rate of change of f at the place a is

$$\lim_{h \to 0} \frac{f(a + h) - f(a)}{h}$$

and the area under the graph of f between a and b, for a positive f, is

$$\lim_{n \to \infty} \sum_{k=1}^{n} f\!\left(a + k\,\tfrac{b-a}{n}\right) \cdot \frac{b - a}{n}$$

Each is meant only when the limit exists. For the area, a rising or a falling function is always on the safe side: the gap is the difference of the two end heights times the width of a column, and the width can be made as small as you like.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** *Rate:* go h further, subtract, divide by h, simplify until no h is left alone below the line, and only then ask what happens near h = 0. *Total:* cut into n columns, take one sum that is certainly too small and one that is certainly too large, and look for the number that lies between them for every n.
</div>

## Worked by hand

### Example 1: A train leaves the station

**Asked.** A train starts from rest. After t seconds it has gone $$s(t) = 0.35\,t^2$$ metres. How fast is it after 20 seconds? When does it reach 90 km/h, and how far has it gone by then?

**Plan.** The first question asks for a speed at an instant, so work out the average speed from t to t + h and look at what is left near h = 0. Do it with the letter t and not with 20, because the second question needs the speed at every moment.

**Work.** Go h further and subtract:

$$\begin{aligned} s(t + h) - s(t) &= 0.35\,(t^2 + 2th + h^2) \\[4pt] &\quad {} - 0.35\,t^2 \\[4pt] &= 0.7\,th + 0.35\,h^2 \\[4pt] \frac{s(t + h) - s(t)}{h} &= 0.7\,t + 0.35\,h \end{aligned}$$

Near h = 0 the second term is as small as you like. So $$v(t) = 0.7\,t$$.

After 20 seconds the speed is $$0.7 \cdot 20 = 14$$ m/s, which is 50.4 km/h.

For the second question write 90 km/h in the units of the formula: $$\tfrac{90}{3.6} = 25$$ m/s. Then $$0.7\,t = 25$$ gives $$t = 35.7$$ seconds. By then the train has gone $$0.35 \cdot 35.71^2 = 446$$ metres.

**Close.** Three checks. A table: from 20 to 20.01 seconds the average speed is $$14 + 0.0035 = 14.0035$$ m/s, close to 14. The units: 0.35 stands for metres per second squared, and times seconds that gives metres per second. And the other question, backwards: the area under the line $$v = 0.7\,t$$ up to 20 seconds is a triangle, $$\tfrac12 \cdot 20 \cdot 14 = 140$$ metres, and $$s(20) = 0.35 \cdot 400 = 140$$ metres.

The train does 14 m/s after 20 seconds. It reaches 90 km/h after 35.7 seconds and 446 metres.

### Example 2: Glass for an arch

**Asked.** A doorway has an arched window above it. The window is 4 m wide at the bottom and 3 m high in the middle, and its edge follows the curve $$y = 3 - 0.75\,x^2$$, with x measured from the middle. Special glass is sold by the square metre. What is the area of the window?

{% include figure.html name="two-arch" caption="The arch in its box of 4 by 3 metres. The columns under the arch are certainly too small." %}

**Plan.** The window is the same on both sides, so find the area of the right half, from x = 0 to x = 2, and double it. The curve falls there, so the left edge of each column gives too much and the right edge too little. Start with four columns to get a first idea, and then take n columns.

Your move: with four columns on the right half, each 0.5 m wide, find a number that is certainly too small and one that is certainly too large. Then open.

<details class="check" markdown="1">
<summary>Four columns</summary>

The heights at x = 0, 0.5, 1, 1.5 and 2 are 3, 2.8125, 2.25, 1.3125 and 0. The right edges give

$$0.5\,(2.8125 + 2.25 + 1.3125 + 0) = 3.1875$$

and the left edges give

$$0.5\,(3 + 2.8125 + 2.25 + 1.3125) = 4.6875$$

Doubled, the window has more than 6.375 and less than 9.375 square metres. The gap of 3 is twice the difference of the end heights, 3, times the width 0.5.

</details>

Your move: now take n columns of width $$\tfrac2n$$ on the right half, and find the lower sum with the formula for the squares. What does it go to?

<details class="check" markdown="1">
<summary>n columns</summary>

The right edge of the k-th column is at $$x = \tfrac{2k}{n}$$, where the height is $$3 - 0.75 \cdot \tfrac{4k^2}{n^2} = 3 - \tfrac{3k^2}{n^2}$$. Add n of them and multiply by the width:

$$\begin{aligned} \frac2n \sum_{k=1}^{n}\left(3 - \frac{3k^2}{n^2}\right) &= 6 - \frac{6}{n^3} \cdot \frac{n(n+1)(2n+1)}{6} \\[4pt] &= 6 - \left(1 + \frac1n\right)\left(2 + \frac1n\right) \end{aligned}$$

For n = 4 this is $$6 - 1.25 \cdot 2.25 = 3.1875$$, as before. For large n the brackets go to 1 and 2, so the sum goes to $$6 - 2 = 4$$. The upper sum is larger by $$3 \cdot \tfrac2n$$, which goes to 0, so it goes to 4 as well. The right half has 4 square metres, and the window has 8.

</details>

**Close.** The number 8 lies between 6.375 and 9.375. There is a quicker road, and it agrees. The arch is its box less the piece above the curve. On the right half that piece is the area under $$0.75\,x^2$$ from 0 to 2, and the rule gives $$\tfrac{0.75 \cdot 8}{3} = 2$$. The half box has 6, and $$6 - 2 = 4$$.

The window needs 8 square metres of glass, which is two thirds of its box. That share is the same for every arch of this shape, whatever its width and height.

### Example 3: Off the usual path. A clock that ticks

A crash-test sled is pushed along a rail by a steady force. A sensor writes down its position once every millisecond and rounds it to the nearest millimetre. The engineer needs the speed of the sled at the time 0.737 s. It is known that the sled gains at most 8 m/s in every second. Here is a part of the list.

| time in s | position in mm | time in s | position in mm |
| --- | --- | --- | --- |
| 0.637 | 3534 | 0.738 | 4393 |
| 0.687 | 3949 | 0.739 | 4401 |
| 0.717 | 4207 | 0.742 | 4428 |
| 0.727 | 4295 | 0.747 | 4473 |
| 0.736 | 4375 | 0.757 | 4563 |
| 0.737 | 4384 | 0.837 | 5313 |

**Asked.** The speed at 0.737 s, and how far the answer can be wrong.

**Plan.** By Step 2, average speeds over shorter and shorter stretches. Work out the average from 0.737 s to 0.837, 0.757, 0.747, 0.742, 0.739 and 0.738 s. Look hard at what you get. Then decide which of them you would sign. Work it before you open the solution.

<details class="check" markdown="1">
<summary>Solution</summary>

**Work.** Each average is the difference of the positions divided by the time between them. A millimetre per millisecond is a metre per second.

| stretch h in ms | distance in mm | average in m/s |
| --- | --- | --- |
| 100 | 929 | 9.29 |
| 20 | 179 | 8.95 |
| 10 | 89 | 8.90 |
| 5 | 44 | 8.80 |
| 2 | 17 | 8.50 |
| 1 | 9 | 9.00 |

At first the averages settle down: 9.29, 8.95, 8.90. Then they begin to jump. The reason is the rounding. Each position can be off by half a millimetre, so a difference of two can be off by 1 mm. Over 100 ms that matters little. Over 1 ms it is an error of up to 1 m/s, and the "speed" always comes out as a whole number, here 8 or 9.

So two errors work against each other. Over a stretch of h seconds the speed itself changes by at most 8h, and the average is off by at most half of that, $$4h$$. The rounding adds at most $$\tfrac{0.001}{h}$$ m/s. Together:

$$\text{error} \le 4h + \frac{0.001}{h}$$

The first part falls with h and the second one grows. Lesson 5.10 finds the best compromise. The product of the two parts is always 0.004, so their sum is smallest when they are equal: $$4h^2 = 0.001$$, so $$h = 0.0158$$ s. The error is then at most 0.126 m/s. So a stretch of about 16 ms is the best, not one of 1 ms.

{% include figure.html name="two-sensor" caption="The two errors and their sum. To the left of the lowest point, a shorter stretch makes the possible error larger." %}

There is a better idea. The force is steady, so the speed grows evenly, and then the average over a stretch is the speed in its middle (Problem 4 proves it). So put 0.737 s into the middle. From 0.637 s to 0.837 s the sled goes $$5313 - 3534 = 1779$$ mm in 200 ms, which is 8.895 m/s. Now the change of the speed causes no error at all, and a long stretch makes the rounding harmless: at most $$\tfrac{1}{200} = 0.005$$ m/s.

**The wrong turn** is to remember "h must go to 0" and to take the shortest stretch in the list, 1 ms. That gives 9.00 m/s, and the next line gives 8.50. That 9.00 lies near the final answer is luck. Over 1 ms only a whole number can come out, and all you know is that it is wrong by at most 1 m/s or so. The check that exposes it: do the last few averages settle? If they jump, h is too short for the data. The limit belongs to the function, for which you can take h as small as you please. A list of measured numbers has no limit. It has a best h.

**Answer:** 8.895 m/s, with an error of at most 0.005 m/s, from a stretch of 0.1 s on both sides.

</details>

## What people get wrong

- **"At one instant nothing moves, so the speed is 0."** A photograph does not show the speed, and it does not show that there is none. The speed at an instant is a statement about the short stretches around it. *How to notice:* by the same argument every speed would be 0 at every moment, and the car would never arrive.
- **"The speed after 2 seconds is s(2) divided by 2."** That is the average since the start. The two agree at every moment only when the speed is constant. *How to notice:* the answer uses the starting point. Move the start of the clock by one second, and a true speed does not care.
- **Putting h = 0 too early.** At h = 0 the quotient reads $$\tfrac{0}{0}$$. First simplify, for h ≠ 0. *How to notice:* a zero below the line. It means that the work is not finished, and it does not mean that there is no answer.
- **"A limit is never reached, so the answer is only approximate."** The averages are approximate. The limit is the number 18, exactly, just as $$0.999\ldots$$ is exactly 1 (lesson 5.4). *How to notice:* ask the person by how much 18 is wrong. Every number they name is too large.
- **Columns on one side only.** A sum that is too small tells you nothing about how much is missing. *How to notice:* you cannot say how large the error is. Take the other sum as well.
- **Mixing up the two questions.** *How to notice:* the units. A rate has "per second" and comes from a division. A total comes from a multiplication, such as metres per second times seconds.
- **"It looks closer and closer, so the number gets closer and closer."** Not always. Problem 13 shows a staircase that comes as close to a diagonal as you like and never gets shorter. *How to notice:* there is no second wall. In this lesson the answer was always shut in from two sides.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** For each function, write the average rate of change from a to a + h, simplify it until no h is left alone below the line, and give the rate at a.

- (a) $$f(x) = x^2$$ at a = 3
- (b) $$f(x) = 5x - 2$$ at any a
- (c) $$f(x) = \tfrac1x$$ at a = 2
- (d) $$f(x) = \sqrt{x}$$ at a = 4

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\tfrac{(3 + h)^2 - 9}{h} = \tfrac{6h + h^2}{h} = 6 + h$$, which goes to 6.

(b) $$\tfrac{5(a + h) - 2 - (5a - 2)}{h} = \tfrac{5h}{h} = 5$$. No h is left at all. A straight line has the same rate everywhere, its slope.

(c) Bring the two fractions together first:

$$\frac{1}{h}\left(\frac{1}{2 + h} - \frac12\right) = \frac1h \cdot \frac{2 - (2 + h)}{2(2 + h)} = \frac{-1}{2(2 + h)}$$

Near h = 0 the bottom is close to 4, so this goes to $$-\tfrac14$$. The minus sign fits: the curve falls.

(d) The roots stand in the way. Multiply above and below by $$\sqrt{4 + h} + 2$$, as in lesson 1.9:

$$\frac{\sqrt{4 + h} - 2}{h} = \frac{(4 + h) - 4}{h\left(\sqrt{4 + h} + 2\right)} = \frac{1}{\sqrt{4 + h} + 2}$$

This goes to $$\tfrac{1}{2 + 2} = \tfrac14$$.

**Check.** Put h = 0.01 into the original quotients: (a) 6.01, (b) 5, (c) −0.24876, (d) 0.249844. All are close to the limits.

**Answer:** (a) 6. (b) 5. (c) $$-\tfrac14$$. (d) $$\tfrac14$$.

</details>

**2.** The area under the line y = x from 0 to 4 is a triangle, so you know it already. Pretend that you do not.

- (a) Find the lower and the upper sum with n = 8 columns.
- (b) Find both sums for any n.
- (c) To which number do they go? Compare with the triangle.
- (d) How many columns do you need so that the two sums differ by less than 0.01?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Each column is 0.5 wide. The heights at the left edges are 0, 0.5, 1, up to 3.5, and they add up to 14. So the lower sum is $$0.5 \cdot 14 = 7$$. The right edges give 0.5 up to 4, which adds up to 18, and the upper sum is 9.

(b) The width is $$\tfrac4n$$ and the k-th edge is at $$\tfrac{4k}{n}$$. With $$1 + 2 + \dots + n = \tfrac{n(n+1)}{2}$$ the upper sum is

$$\frac4n \cdot \frac4n \cdot \frac{n(n + 1)}{2} = 8\left(1 + \frac1n\right)$$

The lower sum leaves out the last term and has $$8\left(1 - \tfrac1n\right)$$.

(c) Both go to 8. The triangle has $$\tfrac12 \cdot 4 \cdot 4 = 8$$.

(d) The gap is $$(4 - 0) \cdot \tfrac4n = \tfrac{16}{n}$$. It is below 0.01 when n is larger than 1600.

**Check.** For n = 8 the formulas of (b) give $$8 \cdot 0.875 = 7$$ and $$8 \cdot 1.125 = 9$$, as in (a).

**Answer:** (a) 7 and 9. (b) $$8\left(1 - \tfrac1n\right)$$ and $$8\left(1 + \tfrac1n\right)$$. (c) 8. (d) More than 1600.

</details>

**3.** Rate, total or neither? Say what each question asks for: the slope of the graph at a point, the area under it, or something simpler. Give the unit of the answer.

- (a) A graph shows how many litres per second leak from a tank. How much has leaked in the first hour?
- (b) A graph shows the temperature of an oven against the time in minutes. How quickly is it warming up after 5 minutes?
- (c) A graph shows the power that a house draws, in kilowatts, against the time in hours. How much energy does it use in a day?
- (d) A graph shows the height of a hiking path in metres against the distance walked in kilometres. How steep is it at the third kilometre?
- (e) A graph shows how many people per minute pass the gates of a stadium that was empty. How many are inside at kick-off, if nobody leaves?
- (f) A graph shows how much water is in a tank, in litres. How much has leaked between 2 o'clock and 3 o'clock?

<details class="check" markdown="1">
<summary>Solution</summary>

Ask what the height of the graph means. If the height is already a "per second", a "how much" is an area. If the height is an amount, a "how fast" is a slope.

(a) The height is a rate, and the question asks for an amount: area, in litres. The hour must be written as 3600 seconds.

(b) The height is an amount, and the question asks how fast: slope, in degrees per minute.

(c) A kilowatt is a rate, an amount of energy per time. Area, in kilowatt-hours.

(d) Slope, in metres per kilometre. The word "fast" does not have to appear, and time does not have to be on the axis.

(e) Area, in people.

(f) Neither. The height is the amount itself. Read two heights, at 2 o'clock and at 3 o'clock, and subtract.

**Check.** The units decide. An area has the unit of the height times the unit of the width: litres per second times seconds. A slope has the unit of the height divided by that of the width.

**Answer:** (a) area, litres. (b) slope, degrees per minute. (c) area, kilowatt-hours. (d) slope, metres per kilometre. (e) area, people. (f) neither, a difference of two heights, in litres.

</details>

**4.** The middle of a stretch. Between 1 s and 3 s the braking car of the opening goes from 27 m to 63 m.

- (a) Compare its average speed over this stretch with its speed at 2 s.
- (b) Show that this is no accident: for every position $$s(t) = at^2 + bt + c$$ the average speed from p to q is exactly the speed at the middle, $$\tfrac{p+q}{2}$$.
- (c) Does it hold for every motion? Try $$s(t) = t^3$$ from 1 to 3.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The average is $$\tfrac{63 - 27}{2} = 18$$ m/s, and the speed at 2 s is 18 m/s. They are equal.

(b) Work out the average:

$$\frac{a(q^2 - p^2) + b(q - p)}{q - p} = a(q + p) + b$$

The speed at the time t is $$2at + b$$. At $$t = \tfrac{p+q}{2}$$ this is $$a(p + q) + b$$, the same.

(c) The average is $$\tfrac{27 - 1}{2} = 13$$. The rate of $$t^3$$ is $$3t^2$$, which is 12 in the middle, at t = 2. So it does not hold for a cube.

**Check.** The braking car from 0 to 5 s: the average 15 m/s should be the speed at 2.5 s, and $$30 - 6 \cdot 2.5 = 15$$.

This is why Example 3 put the moment of interest into the middle of the stretch. For a motion with a steady force the trick is exact. For others the error is still much smaller than with a stretch on one side.

**Answer:** (a) Both are 18 m/s. (b) Both sides are $$a(p + q) + b$$. (c) No: 13 against 12.

</details>

### In the wild

**5.** In 1971 the astronaut David Scott dropped a hammer and a feather on the Moon, and they landed together. On the Moon a dropped body falls $$0.81\,t^2$$ metres in t seconds. On Earth, without air, it would be $$4.9\,t^2$$.

- (a) How fast does the hammer fall after 1 second?
- (b) It fell from about 1.6 m. How long did it fall, and how fast was it when it landed?
- (c) A drop from 1 m on Earth ends with a certain speed. From which height on the Moon does a body land with the same speed?

<details class="check" markdown="1">
<summary>Solution</summary>

By the rule for a square, the speed is $$2 \cdot 0.81\,t = 1.62\,t$$ on the Moon and $$9.8\,t$$ on Earth.

(a) 1.62 m/s.

(b) $$0.81\,t^2 = 1.6$$ gives $$t = \sqrt{1.9753} = 1.405$$ s. The speed is then $$1.62 \cdot 1.405 = 2.28$$ m/s.

(c) On Earth, $$4.9\,t^2 = 1$$ gives t = 0.45175 s, and the speed is $$9.8 \cdot 0.45175 = 4.427$$ m/s. The Moon needs $$t = \tfrac{4.427}{1.62} = 2.733$$ s to reach it. In that time a body falls $$0.81 \cdot 2.733^2 = 6.05$$ m.

**Check.** The answer to (c) should be larger than 1 m by the same factor by which the Earth pulls harder: $$\tfrac{9.8}{1.62} = 6.05$$. It is.

**Answer:** (a) 1.62 m/s. (b) 1.41 s and 2.28 m/s. (c) From 6.05 m.

</details>

**6.** After a night of rain a river rises. A station reports how many cubic metres of water pass it per second.

| hours after midnight | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| flow in m³/s | 40 | 52 | 75 | 110 | 150 |

The flow rose all the time, also between the readings.

- (a) Between which two numbers does the water of these four hours lie?
- (b) Find the gap without the two sums.
- (c) The dam below the station needs the total within 12,000 m³. How often would the station have to read the flow?
- (d) Suppose you were not told that the flow rose all the time. What can you still say?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Each hour has 3600 seconds. With the flow at the beginning of each hour: $$(40 + 52 + 75 + 110) \cdot 3600 = 277 \cdot 3600 = 997{,}200$$. With the flow at the end of each hour: $$(52 + 75 + 110 + 150) \cdot 3600 = 387 \cdot 3600 = 1{,}393{,}200$$. The total lies between them.

(b) The gap is the difference of the last and the first flow times the width: $$(150 - 40) \cdot 3600 = 396{,}000$$ m³.

(c) With readings every d seconds the gap is $$110\,d$$. It is at most 12,000 when d is at most 109 seconds. A reading every 100 seconds would do. Halfway between the two sums the error is at most half the gap, so with that estimate a reading every 200 seconds is enough.

(d) Nothing certain. A short wave could have passed between two readings. The two sums are walls only because the flow between two readings stays between them.

**Check.** The two sums of (a) differ by $$1{,}393{,}200 - 997{,}200 = 396{,}000$$, as (b) says.

**Answer:** (a) Between 997,200 and 1,393,200 m³. (b) 396,000 m³. (c) Every 109 seconds or more often, or every 218 seconds with the value halfway. (d) Nothing certain.

</details>

**7.** Shut in a circle. Draw a regular polygon with n sides inside a circle of radius 1, and another one outside that touches it.

{% include figure.html name="two-polygons" caption="A circle between two polygons, with 6 and with 12 sides. The numbers are the areas of the polygons." %}

- (a) Show that the inner one has the area $$\tfrac n2 \sin\tfrac{2\pi}{n}$$ and the outer one $$n\tan\tfrac{\pi}{n}$$.
- (b) Work out both for n = 6, 12 and 96. What do you know about the area of the circle after each step?
- (c) Lesson 6.14 showed that $$\tfrac{\sin x}{x}$$ comes as close to 1 as you like for small x. Use it to find the number to which the inner areas go.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Cut the inner polygon from the centre into n triangles. Each has two sides of length 1 and the angle $$\tfrac{2\pi}{n}$$ between them, so its area is $$\tfrac12 \sin\tfrac{2\pi}{n}$$. Cut the outer polygon into 2n right triangles. Each has the side 1 along the radius, the angle $$\tfrac{\pi}{n}$$ at the centre and so the opposite side $$\tan\tfrac{\pi}{n}$$. The area is $$2n \cdot \tfrac12\tan\tfrac{\pi}{n}$$.

(b)

| n | inside | outside |
| --- | --- | --- |
| 6 | 2.5981 | 3.4641 |
| 12 | 3.0000 | 3.2154 |
| 96 | 3.1394 | 3.1427 |

The area of the circle lies between the two numbers of each row. After 96 sides it is known to be 3.14.

(c) Write $$x = \tfrac{2\pi}{n}$$. Then $$\tfrac n2 = \tfrac{\pi}{x}$$, and the inner area is $$\pi \cdot \tfrac{\sin x}{x}$$. When n grows, x shrinks to 0, and the area goes to π.

**Check.** The rows get narrower, and 3.14159 lies in every one of them.

**Answer:** (a) As shown. (b) The circle has between 2.5981 and 3.4641, then between 3.0000 and 3.2154, then between 3.1394 and 3.1427. (c) π.

</details>

**8.** The moment of the bounce. A ball is dropped and hits the floor after 0.6 s. Its height in metres is

$$\begin{aligned} &\text{up to } t = 0.6\text{:} \\[4pt] &\quad h(t) = 1.764 - 4.9\,t^2 \\[4pt] &\text{from } t = 0.6 \text{ to } t = 1.5\text{:} \\[4pt] &\quad h(t) = 4.41\,(t - 0.6) - 4.9\,(t - 0.6)^2 \end{aligned}$$

{% include figure.html name="two-bounce" caption="The height of the ball. At the floor the curve has a corner. However far you zoom in, the corner stays." %}

- (a) Find the average velocity over the last d seconds before the bounce, and its limit.
- (b) Do the same for the first d seconds after the bounce.
- (c) What is the velocity at the moment of the bounce?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At t = 0.6 the height is $$1.764 - 4.9 \cdot 0.36 = 0$$. At $$t = 0.6 - d$$ it is $$1.764 - 4.9\,(0.36 - 1.2\,d + d^2) = 5.88\,d - 4.9\,d^2$$. So the average velocity is

$$\frac{0 - (5.88\,d - 4.9\,d^2)}{d} = -5.88 + 4.9\,d$$

It goes to −5.88 m/s.

(b) At $$t = 0.6 + d$$ the height is $$4.41\,d - 4.9\,d^2$$, so the average velocity is $$4.41 - 4.9\,d$$. It goes to 4.41 m/s.

(c) There is none. The averages before the bounce agree on one number and the averages after it on another. No single number has all short stretches on its side, so the limit does not exist.

**Check.** The speed after the bounce is $$\tfrac{4.41}{5.88} = 0.75$$ of the speed before it. A ball that keeps three quarters of its speed is a normal ball.

What does it mean? The model is too coarse at this one moment. A real ball touches the floor for a few thousandths of a second, is squeezed, stops and is thrown back, and its velocity runs through all values from −5.88 to 4.41. A film with enough pictures per second shows it.

**Answer:** (a) −5.88 m/s. (b) 4.41 m/s. (c) It has none: the two sides disagree.

</details>

**9.** A bath with 150 litres is emptied. After t minutes it holds $$V(t) = 150\left(1 - \tfrac{t}{10}\right)^2$$ litres.

- (a) How fast does the water run out after 4 minutes?
- (b) After 5 minutes half the time is over. Is half the water gone?
- (c) At which moment does the water run out at 10 litres per minute?
- (d) Draw the graph of the outflow against the time, and find from it how much water runs out altogether.

<details class="check" markdown="1">
<summary>Solution</summary>

Multiply out: $$V(t) = 150 - 30\,t + 1.5\,t^2$$. By the rule for a square, its rate is $$-30 + 3t$$ litres per minute. The minus sign says that the bath gets emptier.

(a) $$-30 + 12 = -18$$. The water runs out at 18 litres per minute.

(b) $$V(5) = 150 \cdot 0.25 = 37.5$$ litres are left. Three quarters are gone.

(c) $$30 - 3t = 10$$ gives $$t = 6\tfrac23$$ minutes.

(d) The outflow $$30 - 3t$$ falls along a straight line from 30 at the beginning to 0 after 10 minutes. The area under it is a triangle, $$\tfrac12 \cdot 10 \cdot 30 = 150$$ litres. That is the whole bath.

**Check.** The answer to (d) had to be 150. The total of the rate gives back the amount.

**Answer:** (a) 18 litres per minute. (b) No, three quarters are gone. (c) After 6 minutes and 40 seconds. (d) 150 litres.

</details>

**10.** Four colleagues give the speed of the braking car at the sign. Each says something true and draws a false conclusion. Find both.

- Ada: "It needed 2 seconds for 48 metres. So it did 24 m/s."
- Ben: "It began with 30 m/s and ended with 0. So at the sign it did 15 m/s."
- Cem: "At the sign h is 0, and the formula gives 0/0. So at that moment it had no speed."
- Dora: "In the half second after the sign it covered 8.25 m. So it did 16.5 m/s, and that is as exact as one can be."

<details class="check" markdown="1">
<summary>Solution</summary>

Ada: true is the average of the first two seconds. But at the sign the car was slower than on the average before it.

Ben: true is that 15 m/s is the average over the whole stop, and because the speed falls evenly it is also the speed in the middle of the time, at 2.5 s. The sign comes earlier, so the car was faster there.

Cem: true is that $$\tfrac{0}{0}$$ is not a number. But this only says that the quotient has no value at h = 0. The speed is defined by the quotients near h = 0, and they agree on 18.

Dora: true is the average over that half second. It is too low by $$3h = 1.5$$ m/s, because the car goes on slowing down during the half second. And one can be more exact: a shorter stretch, or a stretch with the sign in its middle. From 1.75 s to 2.25 s the car goes from 43.3125 m to 52.3125 m, which is 9 m in half a second, and that is 18 m/s.

**Check.** The three averages must stand in the right order. Earlier stretches are faster: 24 before the sign, 18 at the sign, 16.5 just after it. They do.

**Answer:** The speed was 18 m/s. Ada and Dora give averages of other stretches, Ben the speed at another moment, and Cem takes "the formula is silent" for "there is no speed".

</details>

### Stretch

**11.** One power further.

- (a) Lesson 5.3 gives the sum of the first n cubes as $$\left(\tfrac{n(n+1)}{2}\right)^2$$. Find the area under $$y = x^3$$ from 0 to T.
- (b) Find the rate of change of $$x^4$$.
- (c) Write down the rates of $$x^2$$, $$x^3$$ and $$x^4$$ and the areas under $$x$$, $$x^2$$ and $$x^3$$. Which rule do you see for $$x^n$$? Why must the two rules fit together?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) With n columns of width $$\tfrac Tn$$ the upper sum is

$$\begin{aligned} \frac Tn \sum_{k=1}^{n}\left(\frac{kT}{n}\right)^3 &= \frac{T^4}{n^4} \cdot \frac{n^2(n + 1)^2}{4} \\[4pt] &= \frac{T^4}{4}\left(1 + \frac1n\right)^2 \end{aligned}$$

and the lower sum has $$\left(1 - \tfrac1n\right)^2$$. Both go to $$\tfrac{T^4}{4}$$.

(b) By the binomial theorem of lesson 5.8, $$(x + h)^4 = x^4 + 4x^3h + 6x^2h^2 + 4xh^3 + h^4$$. Subtract $$x^4$$ and divide by h:

$$4x^3 + 6x^2h + 4xh^2 + h^3$$

Every term but the first still holds an h, so the limit is $$4x^3$$.

(c) The rates are $$2x$$, $$3x^2$$ and $$4x^3$$. The rule seems to be $$n\,x^{n-1}$$. The areas are $$\tfrac{T^2}{2}$$, $$\tfrac{T^3}{3}$$ and $$\tfrac{T^4}{4}$$. The rule seems to be $$\tfrac{T^{n+1}}{n+1}$$.

They must fit because the two questions undo each other. The rate of the area $$\tfrac{x^{n+1}}{n+1}$$ has to be the curve again, and by the first rule it is $$\tfrac{(n+1)\,x^n}{n+1} = x^n$$.

**Check.** For T = 2 and n = 10 the sums of (a) are $$4 \cdot 0.81 = 3.24$$ and $$4 \cdot 1.21 = 4.84$$, and $$\tfrac{2^4}{4} = 4$$ lies between them.

**Answer:** (a) $$\tfrac{T^4}{4}$$. (b) $$4x^3$$. (c) The rate is $$n\,x^{n-1}$$ and the area $$\tfrac{T^{n+1}}{n+1}$$. Stages 9 and 10 prove both.

</details>

**12.** Why the two questions undo each other. Let f be any rising positive function, and let V(T) be the area under its graph from 0 to T.

{% include figure.html name="two-strip" caption="From T to T + h a strip is added. It contains the low rectangle and lies inside the high one." %}

- (a) Between which two rectangles does the new area $$V(T + h) - V(T)$$ lie, for a positive h?
- (b) Divide by h. What does it say about the average rate of V?
- (c) What do you need to know about f to conclude that the rate of V at T is f(T)?
- (d) At T = 6 a pump is switched on, and the flow jumps from 20 to 50 litres per minute. What does the graph of the volume look like there?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The strip is h wide. Its lowest height is f(T) and its greatest height is f(T + h), because f rises. So

$$h \cdot f(T) \le V(T + h) - V(T) \le h \cdot f(T + h)$$

(b) Divide by the positive number h:

$$f(T) \le \frac{V(T + h) - V(T)}{h} \le f(T + h)$$

The average rate of V over the strip lies between two heights of the curve.

(c) The left wall is f(T) and does not move. The right wall must come down to f(T) when h shrinks. That is so if f does not jump at T: if f(T + h) comes as close to f(T) as you like. Then the average rate is squeezed onto f(T). For a strip on the left of T the same argument works with the walls exchanged.

(d) Before 6 minutes the volume grows by 20 litres per minute, after it by 50. The volume itself does not jump, but its graph has a corner. At this moment it has no rate, as in Problem 8.

**Check.** The gate: f(5) = 75 and f(5.1) = 78.03. The average rate of the volume from 5 to 5.1 is $$\tfrac{5.1^3 - 125}{0.1} = 76.51$$, which lies between them.

You have just proved one half of the main theorem of calculus, for rising functions without jumps. Stage 10 removes the word "rising" and adds the other half.

**Answer:** (a) Between $$h\,f(T)$$ and $$h\,f(T + h)$$. (b) It lies between f(T) and f(T + h). (c) That f does not jump at T. (d) It has a corner: slope 20 on the left, 50 on the right.

</details>

**13.** A limit that lies. A square has sides of length 1. Go from one corner to the opposite one along a staircase with n equal steps.

{% include figure.html name="two-corners" caption="Staircases with 2, 6 and 24 steps along the diagonal of a square." %}

- (a) How long is the staircase with n steps? What is the limit for growing n?
- (b) How long is the diagonal? What is wrong with the sentence "the staircase becomes the diagonal, so its length becomes the length of the diagonal"?
- (c) How large is the area between the staircase and the diagonal? What is its limit?
- (d) In Step 4 staircases also came closer and closer to a curve, and the answer was right. What is the difference?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) All the horizontal pieces together are 1 long, and so are all the vertical ones. The length is 2 for every n. The limit of 2, 2, 2, ... is 2.

(b) The diagonal is $$\sqrt2 = 1.414$$ long. Every point of the staircase comes as close to the diagonal as you like. But the length does not depend on where the points are alone. It depends on the direction in which the line runs, and the staircase never runs in the direction of the diagonal, not even in the smallest step. So "the picture gets close" and "the number gets close" are two different statements, and the second one needs its own reason.

(c) Between the staircase and the diagonal lie n triangles, each with two sides of $$\tfrac1n$$ at a right angle. Together they have $$n \cdot \tfrac12 \cdot \tfrac{1}{n^2} = \tfrac{1}{2n}$$, which goes to 0. For the area the staircase is a good approximation.

(d) In Step 4 the area was shut in: one sum was certainly too small, the other certainly too large, and the gap went to 0. That is a proof. For the length of the diagonal the staircase gives only one wall, "at most 2", and nothing on the other side.

**Check.** For n = 24 the length is $$48 \cdot \tfrac{1}{24} = 2$$, and the area between the lines is $$\tfrac{1}{48} = 0.021$$.

**Answer:** (a) 2 for every n, so the limit is 2. (b) $$\sqrt2$$. Points that come close do not make lengths that come close. (c) $$\tfrac{1}{2n}$$, with the limit 0. (d) The area was held between two walls whose gap goes to 0, and the length is not.

</details>

## In a paper

George Berkeley, *The Analyst; or, a Discourse Addressed to an Infidel Mathematician*, London, 1734.

By 1734 calculus was more than sixty years old and had explained the paths of the planets. Nobody could say why it worked. Its users did in one line what you did in Step 2: they gave the variable a small increase, divided by it, and then left it out. George Berkeley, a philosopher who became a bishop in that year, read this with care. His short book is an attack, and it is one of the most useful attacks in the history of science, because on the main point he was right.

He takes the power $$x^n$$ and calls the increase o. He gives x the increase, subtracts, divides by o, and finds an expression that begins with $$n x^{n-1}$$ and goes on with terms that hold an o. Up to this place o had to be something, because you cannot divide by nothing. Then his opponents say (section XIII):

> Let now the Increments vanish

So now o is nothing. But the result was only obtained because o was something. His verdict in section XIV:

> All which seems a most inconsistent way of arguing, and such as would not be allowed of in Divinity.

The users of calculus had a way out: these increases were neither something nor nothing, but quantities on the point of vanishing. What Berkeley says to that in section XXXV became famous:

> They are neither finite Quantities, nor Quantities infinitely small, nor yet nothing. May we not call them the Ghosts of departed Quantities?

**Do it by hand.** In section XXVI Berkeley treats a small case himself. A curve is wanted with this property: the area under it from 0 to x is exactly xx. (He writes xx for x².) How high is the curve at x? Call its height y.

{% include figure.html name="two-berkeley" caption="Berkeley's figure. When x grows by o, the area grows by a rectangle, y times o, and by a small piece on top of it." %}

Let x grow by o. The area grows by $$(x + o)^2 - x^2 = 2xo + oo$$. In the figure the new strip is a rectangle with the sides y and o, and a small piece on top of it, which he calls qoo. So

$$2xo + oo = yo + qoo$$

Divide by o:

$$2x + o = y + qo$$

His opponents now let o vanish and read off y = 2x. Berkeley agrees with the result and not with the way. He explains the success like this: q is 1, so the o on the left and the qo on the right are equal and cancel, although nobody has set anything to zero.

**Read the claims closely.** How does he know that q is 1? The small piece is $$oo$$ for every o exactly when the curve is the straight line y = 2x. But that y is 2x was the question. So the explanation uses the answer. The critic of faulty reasoning has walked in a small circle himself.

Now do it with the tools of this lesson, and the ghosts are gone. Assume only that the curve rises. The strip to the right of x is at least as large as the rectangle with the height y:

$$y \cdot o \le 2xo + oo \quad\text{so}\quad y \le 2x + o$$

The strip to the left of x, from x − o to x, has the area $$x^2 - (x - o)^2 = 2xo - oo$$, and it is at most as large as the rectangle with the height y. So $$y \ge 2x - o$$. Together:

$$2x - o \le y \le 2x + o \quad\text{for every positive } o \text{ up to } x$$

Which number y has this property? Not 2x + 0.001, because o = 0.0001 rules it out. Every number except 2x is ruled out by some o. So y = 2x. Nowhere was o zero, nowhere was it infinitely small, and nothing vanished. The o was always an ordinary positive number, and the word "every" did the work.

It took until about 1820 before this way of speaking was found, by Bolzano in Prague and Cauchy in Paris. The exact definition comes later in this stage. When you read a physics text today that says "let dx be an infinitely small length", you may translate it: a sentence about every small length, and about the number on which all of them agree.

## In code

Optional. Nothing later depends on it.

The first function works out average rates before and after a point. The second one adds up the columns that are too low and the columns that are too high, for a function that rises.

```python
def average_rate(f, a, h):
    """Average rate of change of f between a and a + h."""
    return (f(a + h) - f(a)) / h


def staircases(f, a, b, n):
    """Columns too low and columns too high under a rising f."""
    width = (b - a) / n
    heights = [f(a + k * width) for k in range(n + 1)]
    return sum(heights[:-1]) * width, sum(heights[1:]) * width


def car(t):
    return 30 * t - 3 * t**2


def flow(t):
    return 3 * t**2


if __name__ == "__main__":
    print("speed of the car near t = 2")
    print("       h     before      after")
    for h in (1, 0.1, 0.01, 0.001):
        before = average_rate(car, 2, -h)
        after = average_rate(car, 2, h)
        print(f"{h:8} {before:10.4f} {after:10.4f}")

    print("water through the gate in 10 minutes")
    print(" columns    too low   too high       gap")
    for n in (10, 100, 1000, 10000):
        low, high = staircases(flow, 0, 10, n)
        print(f"{n:8} {low:10.3f} {high:10.3f} {high - low:9.3f}")
```

```text
speed of the car near t = 2
       h     before      after
       1    21.0000    15.0000
     0.1    18.3000    17.7000
    0.01    18.0300    17.9700
   0.001    18.0030    17.9970
water through the gate in 10 minutes
 columns    too low   too high       gap
      10    855.000   1155.000   300.000
     100    985.050   1015.050    30.000
    1000    998.501   1001.501     3.000
   10000    999.850   1000.150     0.300
```

**Your turn.** If a small h is good, a tiny h should be better. For the car, print the error of the average speed after 2 seconds, `(car(2 + h) - car(2)) / h - 18`, for h = 10⁻¹, 10⁻³, 10⁻⁵ and so on down to 10⁻¹⁵. By the algebra of Step 2 the error is −3h. Where does the program stop agreeing with the algebra? Which example of this lesson does that remind you of?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
print("     h        error      by algebra")
for power in range(1, 16, 2):
    h = 10.0**-power
    error = average_rate(car, 2, h) - 18
    print(f"{h:.0e} {error:14.3e} {-3 * h:14.3e}")
```

```text
     h        error      by algebra
1e-01     -3.000e-01     -3.000e-01
1e-03     -3.000e-03     -3.000e-03
1e-05     -3.000e-05     -3.000e-05
1e-07     -3.581e-07     -3.000e-07
1e-09      1.489e-06     -3.000e-09
1e-11     -5.314e-04     -3.000e-11
1e-13     -2.327e-02     -3.000e-13
1e-15     -3.789e+00     -3.000e-15
```

The two columns agree down to h = 10⁻⁵. Then they part. From 10⁻⁷ on the error grows again, and in the last line the program gives 14.2 m/s for a speed of 18. The computer keeps about 16 digits of each position. When h is tiny, the two positions agree in nearly all of them, and the few digits in which they differ are the badly rounded ones. This is the sensor of Example 3 once more, with a rounding near 10⁻¹⁴ metres in place of a millimetre. Again there is a best h, and it is not the smallest.

</details>
