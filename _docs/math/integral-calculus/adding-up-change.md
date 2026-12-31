---
title: "Adding Up Change"
description: "If you know how fast something changes, how much has it changed? A ferry in fog has nothing but a list of its own speeds, and three people on the bridge get three positions out of it. You learn to cut the time into pieces, to hold the rate still in each piece and to add up rate times length: with the reading at the start of each piece, at its end, in its middle, or with the mean of two. You learn how far off each of these can be before you know the true value, what the shape of the curve tells you for nothing, what a rate below zero does, which errors die out when the pieces get shorter, and which ones pile up all the same."
level: Intermediate
time: 4 h
math: true
prereqs:
  - /math/limits-and-continuity/two-questions-algebra-cannot-answer/
  - /math/advanced-algebra/sum-and-product-notation/
  - /math/differential-calculus/linear-approximation-and-error-propagation/
  - /math/differential-calculus/the-mean-value-theorem/
next:
  - /math/integral-calculus/the-definite-integral/
---

## The problem

A small car ferry leaves the pier. In the first minute lightning kills the radar and the satellite receiver, and then the fog comes down. What still works is the log, a little wheel under the hull that measures the speed through the water. The mate writes it down every five minutes, in metres per second.

| min | 0 | 5 | 10 | 15 | 20 | 25 | 30 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| m/s | 0 | 2.73 | 4.52 | 5.71 | 6.49 | 7.00 | 7.34 |

The chart says: the channel runs straight for 9,100 metres. Then it bends to the north. A ship that misses the bend is on a reef 200 metres further on.

After thirty minutes the captain asks how far they have come.

- **Ana:** "I take each speed as it was written down and keep it for the next five minutes. That makes 7,935 metres. We have more than a kilometre to go."
- **Ben:** "I take the speed at the *end* of each five minutes. That makes 10,137 metres. We are on the reef."
- **Chen:** "So take the middle, 9,036 metres. We reach the bend in nine seconds."
- **The captain:** "And how far off can that be?"

Nobody answers. That is the real question. Three numbers have been made from the same table with the same care, and they lie more than two kilometres apart. The channel is 200 metres wide in the direction that counts.

In Stage 9 you had a position and asked for the speed. This is the opposite question. **The rate is known, and the change is wanted.** It comes up wherever a meter shows a rate: litres per second, kilowatts, visitors per hour, degrees per minute, money per month. The answer to the captain is worked out in this lesson, with nothing but multiplication and addition. At 30 minutes the ferry is between 9,109 and 9,115 metres from the pier. She has just reached the bend.

{% include figure.html name="au-ferry" caption="The log of the ferry. The curve is what the speed did between the readings, which nobody wrote down. The distance hides in the space between the curve and the axis." %}

## Building the idea

### Step 1: Hold the speed still

If the speed did not change, the question would be easy. At 5 metres per second, 300 seconds make 1,500 metres. Rate times length of time.

The speed does change. But in five minutes it changes less than in thirty. So cut the half hour into six pieces of 300 seconds, pretend that the speed stands still inside each piece, and add up.

Which speed? In the second piece, from minute 5 to minute 10, the log showed 2.73 at the start and 4.52 at the end. In between it climbed. So in this piece the ferry made at least 2.73 · 300 = 819 metres and at most 4.52 · 300 = 1,356 metres. Do that six times.

| from | to | at least | at most |
| --- | --- | --- | --- |
| 0 | 5 | 0 | 819 |
| 5 | 10 | 819 | 1,356 |
| 10 | 15 | 1,356 | 1,713 |
| 15 | 20 | 1,713 | 1,947 |
| 20 | 25 | 1,947 | 2,100 |
| 25 | 30 | 2,100 | 2,202 |
| | total | 7,935 | 10,137 |

These are Ana's number and Ben's number. They are not two opinions. They are two walls, and the truth stands between them, as long as the speed only climbs. So the captain could have had a first answer at once: *somewhere between 7.9 and 10.1 kilometres.* It is not good enough, but it is true, and 9,036 without a "how far off" is neither.

{% include figure.html name="au-stairs" caption="Each column is a piece of time wide and a speed high, so its area is a distance. Left: with the speed at the start of each piece. Right: with the speed at its end. The curve runs between the two staircases." %}

Look at the units before you go on. A column is 300 seconds wide and 2.73 metres per second high. Its area is

$$2.73\ \tfrac{\text{m}}{\text{s}} \cdot 300\ \text{s} = 819\ \text{m}$$

The seconds cancel. On this kind of graph **an area is a distance**. If the height is a rate and the width is what the rate is *per*, the area is the amount that has come together. The minutes had to become seconds first. A speed in metres per second times 5 minutes is not a distance in any unit that you know.

### Step 2: Four ways to read a table, in shorthand

Now give the parts names. The quantity runs from a to b, in n equal pieces. Each piece has the width

$$h = \frac{b - a}{n}$$

and the places where you cut are

$$x_0 = a,\quad x_1 = a + h,\quad \dots,\quad x_n = b$$

or in one line, $$x_k = a + k\,h$$. For the ferry a = 0, b = 1,800 seconds, n = 6 and h = 300. There are **six pieces and seven readings**. A fence with six panels has seven posts. Many wrong sums are wrong for this reason, and it is worth a second look every time.

With f for the rate, Ana's sum takes the left end of each piece, and Ben's the right end:

$$\begin{aligned} L_n &= \sum_{k=0}^{n-1} f(x_k)\,h \\[4pt] R_n &= \sum_{k=1}^{n} f(x_k)\,h \end{aligned}$$

Read them aloud. "Add up, for k from 0 to n − 1, the rate at place number k times the width of a piece." These are called the **left sum** and the **right sum**. The two have the same terms except for one at each end: the left sum starts with the first reading and stops before the last, the right sum starts with the second and takes the last.

Chen took the mean of the two. In each piece that is the mean of the two readings at its ends, times the width:

$$T_n = \frac{L_n + R_n}{2} = \sum_{k=1}^{n} \frac{f(x_{k-1}) + f(x_k)}{2}\,h$$

The column now has a slanting roof from one reading to the next. That is a trapezoid, so this one is called the **trapezoid sum**. To work it out, add all the readings, but count the first and the last only half, and multiply by h.

There is a fourth way. Take one reading in the middle of each piece:

$$M_n = \sum_{k=1}^{n} f\!\left(\frac{x_{k-1} + x_k}{2}\right) h$$

This is the **midpoint sum**. You cannot get it from the mate's table, because he did not look at the log at minute 2½. The ship has a paper strip that records all the time, though, and it gives 1.50, 3.72, 5.18, 6.14, 6.77 and 7.19. So

$$M_6 = 30.50 \cdot 300 = 9{,}150 \text{ metres}$$

{% include figure.html name="au-four" caption="One piece of the ferry's half hour, read in four ways: at its start, at its end, with a slanting roof between the two, and in its middle." %}

A sum of this kind, one height for each piece times the width of the piece, is called a **Riemann sum**, after Bernhard Riemann. It does not matter for the name where in the piece you take the height.

### Step 3: How far off, by the readings alone

Lay Ben's staircase on top of Ana's. In every piece there is a block between them, as wide as the piece and as high as the change of the rate. Push all these blocks to the side, into one column. They stand exactly on top of each other, because one block ends where the next begins. The column is h wide and as high as the whole climb.

> If the rate only rises, or only falls, then
>
> $$\text{upper} - \text{lower} = \lvert f(b) - f(a)\rvert \cdot h$$
>
> and the true change lies between the two.

For the ferry that is 7.34 · 300 = 2,202 metres, the 10,137 minus 7,935 of Step 1. You could have known it before adding up anything. And you can turn it round: to be sure within 10 metres, the pieces must be at most 10/7.34 = 1.36 seconds long. That is more than 1,300 readings of the log.

If the rate goes up *and* down, do it piece by piece. Take the smaller of the two readings in each piece for the lower wall, the larger one for the upper wall. The blocks between the walls then add up to the width of a piece times all the climbing and all the falling together. One thing has to be true for this: inside a piece the rate must not go beyond its two ends. A peak that stands *between* two readings is in no table, and no arithmetic will find it. You have to know from somewhere else that there is none. Example 1 is about a case in which it matters.

### Step 4: What the shape gives you for nothing

Look at the ferry's curve. It climbs, but less and less. It bends like a dome.

Under a dome, a straight roof from one reading to the next stays *below* the curve. So the trapezoid sum is too small. And what about the midpoint sum? Take the flat roof at the height of the middle and tilt it about its middle until it touches the curve there. What it gains on one side it loses on the other, so the area is the same. The tilted roof is now the tangent, and a tangent lies *above* a dome. So the midpoint sum is too large.

{% include figure.html name="au-dome" caption="One piece under a dome. The chord between the two readings runs below the curve. The tangent at the middle runs above it, and it has the same area below it as the flat roof through the middle." %}

> If the curve of the rate bends like a dome on the whole stretch, the trapezoid sum is too small and the midpoint sum too large. If it bends like a bowl, it is the other way round.

So these two sums are walls as well, and much closer ones. With six pieces

$$9{,}036 < \text{distance} < 9{,}150$$

That is a doubt of 114 metres in place of 2,202, from the same half hour. Now take the paper strip with one reading every minute, thirty pieces.

| pieces | left | right | trapezoid | midpoint |
| --- | --- | --- | --- | --- |
| 6 | 7,935 | 10,138 | 9,037 | 9,151 |
| 30 | 8,889 | 9,330 | 9,110 | 9,114 |
| 180 | 9,076 | 9,149 | 9,113 | 9,113 |

(These are worked out with more digits than the mate wrote down. That is why the first line differs from the table by a metre here and there.)

With thirty pieces the two outer walls are still 440 metres apart. The two inner ones are less than five. This is the answer for the captain: between 9,109 and 9,115 metres, at the bend. Nothing was measured more precisely. Somebody looked at the shape.

{% include viz.html type="function-plot" family="pile" caption="Choose a curve and a way of reading it, then raise the number of pieces. Watch how fast the miss goes down. With the ferry, going from 10 pieces to 20 halves the miss of the left and right sums, and it divides the miss of the other two by four. Then look at the puff of air with few pieces, and with 10 and 20. It ends almost where it began, so its left and right sums are nearly the same, and here they are as good as the trapezoid sum." %}

### Step 5: Pieces of different length

Nothing asks for equal pieces. If the readings come when they come, each rate gets the width of its own piece:

$$\sum_{k=1}^{n} f(c_k)\,(x_k - x_{k-1})$$

where $$c_k$$ is any place in piece number k. There is no common h to take out of the sum, and that is the only difference. A common mistake is to add the readings and multiply by a mean width. That gives a short piece as much say as a long one.

Uneven pieces are often better. Look for the blocks between the walls: each is (width) × (change of the rate in this piece). Spend your readings where that product is large, which is where the rate changes fast. Where the rate hardly moves, one reading an hour is enough.

### Step 6: Below the axis

A rate can be negative. A shunting engine drives forward at 4 m/s for 30 seconds, stands for 10, and backs up at 2.5 m/s for 40 seconds.

$$\begin{aligned} 4 \cdot 30 &+ 0 \cdot 10 + (-2.5) \cdot 40 \\ &= 120 - 100 = 20 \end{aligned}$$

{% include figure.html name="au-engine" caption="Above the axis the engine drives forward, below it backs up. The two areas have opposite signs in the sum." %}

The engine is 20 metres ahead of where it started. The sum has worked out the **net change**, the change from the beginning to the end. An area below the axis counts as negative, and that is right for this question.

The engine has driven 220 metres. That is another question, and it needs another sum: with the sizes of the rates, $$\lvert f\rvert$$ in place of f. Fuel, wear and the driver's overtime follow the 220. Where the engine stands follows the 20. A water meter that turns back when water flows back shows the net amount. A meter that cannot turn back shows something else.

> The sum of rate × length is the net change. The sum of (size of the rate) × length is the total amount of movement. They agree only when the rate never goes below zero.

### Step 7: What dies out and what piles up

Shorter pieces cure the error that comes from holding the rate still. There are two other errors. One of them shorter pieces do not touch at all, and the other they cure only slowly.

**An offset.** The log measures the speed through the water. Suppose that the water itself moves with the ferry, 0.3 metres per second, and nobody knows it. Every reading is too small by 0.3. Then every column is too low by 0.3, and the sum is too small by

$$0.3 \cdot 1{,}800 = 540 \text{ metres}$$

With six pieces or with six million, it is 540. An error that always points the same way is itself a rate, and it adds up like one. It is more than a hundred times what was left of the captain's doubt in Step 4. After an hour it would be 1,080 metres. So the answer of Step 4 is good for still water only. With this current the ferry has come 9,650 metres and not 9,113, and she struck the reef before the half hour was over.

**Jitter.** Suppose instead that each reading is off by up to 0.05, sometimes up and sometimes down. At worst all are off to the same side, and the sum is off by 0.05 · 1,800 = 90 metres. This is the one bound that is always safe. But mostly the errors cancel. By the rule of [lesson 9.9](/math/differential-calculus/linear-approximation-and-error-propagation/), independent errors add in squares. If each of n readings is off by a typical amount e, the sum is off by about

$$h \cdot e\,\sqrt n = \frac{e\,(b - a)}{\sqrt n}$$

With e = 0.05 and thirty pieces that is 16 metres, with 1,800 pieces it is 2.

| Error | what more pieces do to it |
| --- | --- |
| holding the rate still, left or right | divides like n |
| holding the rate still, middle or trapezoid | divides like n² |
| jitter of the readings | divides like √n |
| an offset | nothing at all |

{% include figure.html name="au-errors" caption="The four errors of the ferry's distance, on scales where every step up is ten times as much. Three of them go down with the number of pieces, each at its own speed. The fourth does not move." %}

So when somebody offers you a sum with a million pieces, ask about the last line. In navigation this trade is called **dead reckoning**: from speed and time alone, without a look at the land. It is right for a while, and then it drifts. What cures the drift is one look at something fixed, a buoy or a lighthouse. The paper at the end of this lesson is about the same trouble in a telephone.

## Where the formula comes from

Why does a sum of columns have anything to do with the distance? The tool is the mean value theorem of [lesson 9.14](/math/differential-calculus/the-mean-value-theorem/).

Let F(x) be the quantity that nobody has measured, the position of the ferry. Its rate is the f that you know: F′ = f. Cut the stretch from a to b at the places x₀ to $$x_n$$. In piece number k, the theorem says that somewhere inside there is a place $$c_k$$ with

$$F(x_k) - F(x_{k-1}) = f(c_k)\,(x_k - x_{k-1})$$

That is exact, with an equals sign and for any length of piece. Now add up all the pieces. On the left everything cancels except the two ends, as in the collapsing sums of [lesson 5.3](/math/advanced-algebra/sums-worth-knowing/):

> $$F(b) - F(a) = \sum_{k=1}^{n} f(c_k)\,(x_k - x_{k-1})$$

So the change *is* a Riemann sum. There is only one catch: you do not know the places $$c_k$$. You take the left end, the middle or whatever you have. How much does that cost?

**From the highest and lowest rate.** In each piece both f(c) and the rate that you took lie between the lowest and the highest rate in that piece. So the piece is off by at most (highest − lowest) × width. That was Step 3.

**From a bound on the slope of the rate.** Suppose that the rate itself changes at most at the speed K, that is, $$\lvert f'(x)\rvert \le K$$ everywhere. With the left end, $$f(x_{k-1})\cdot h$$ is what the tangent of F at $$x_{k-1}$$ predicts for the change of F over the step h. By lesson 9.9 the tangent misses by at most half of the largest second derivative times the square of the step. The second derivative of F is f′. So each piece is off by at most ½Kh², and n = (b − a)/h pieces together by at most

$$\lvert\text{miss of } L_n\rvert \;\le\; \frac{K\,(b - a)\,h}{2}$$

The same holds for the right sum. Halve the width, and the bound is halved.

And any other place in the piece? There the rate that you took and the right one, f(c), differ by at most K times the width of the piece. So the piece is off by at most Kh², and all of them together by at most twice the bound above.

**So all of them agree in the end.** Whatever place you choose in each piece, the miss goes to 0 with h, as long as f does not change infinitely fast. That is what gives the question "how far has the ferry come?" one answer and not four. The next lesson takes it as the definition of something new.

**A promise kept.** Lesson 9.14 trapped ln 1.2 between two numbers without a logarithm key. The rate of ln x is 1/x, which falls. So on the way from 1 to 1.2 the right sum is too small and the left sum too large. It took one piece, then two. Now you can go on:

| pieces | too small | too large | midpoint |
| --- | --- | --- | --- |
| 1 | 0.16667 | 0.20000 | 0.18182 |
| 2 | 0.17424 | 0.19091 | 0.18219 |
| 10 | 0.18067 | 0.18400 | 0.18232 |
| 100 | 0.18215 | 0.18249 | 0.18232 |

The true value is 0.182322. A logarithm has come out of ordinary divisions, because ln 1 is 0 and all the rest is adding up change.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Draw one column. Its height is a rate, its width is what the rate is per, so its area is an amount. Everything else follows from the picture: left and right sums differ by the climb times one width, the chord lies under a dome and the tangent above it, and an offset is a long flat column of its own.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: One breath

At the doctor's you breathe in as deeply as you can and then blow into a tube, as hard and as long as you can. The device measures how fast the air comes out, in litres per second. Doctors look at two volumes: the air that came out in the first second, V₁, and all the air that came out, V. If V₁ is less than 70 per cent of V, the airways may be narrowed, and more tests follow.

These are the readings of one breath.

| second | litres per second |
| --- | --- |
| 0 | 0 |
| 0.1 | 6.4 |
| 0.2 | 5.2 |
| 0.4 | 3.6 |
| 0.6 | 2.5 |
| 0.8 | 1.9 |
| 1 | 1.5 |
| 1.5 | 1.0 |
| 2 | 0.7 |
| 3 | 0.4 |
| 4 | 0.2 |
| 5 | 0.1 |
| 6 | 0 |

**Asked.** (a) What are V₁ and V? (b) How far off can they be, if the peak is at 0.1 seconds? Is the ratio surely below 0.7? (c) A cheap device takes a reading only every half second and finds 0, 3.0 and 1.5 for the first second. What does it report? (d) Where would you put two more readings?

**Plan.** The pieces have different lengths, so each mean of two readings gets its own width. The flow rises to a peak and then falls, so the walls are built piece by piece, from the smaller and from the larger reading.

**Work.** (a) The first second, piece by piece:

| piece | mean flow | width | litres |
| --- | --- | --- | --- |
| 0 to 0.1 | 3.2 | 0.1 | 0.32 |
| 0.1 to 0.2 | 5.8 | 0.1 | 0.58 |
| 0.2 to 0.4 | 4.4 | 0.2 | 0.88 |
| 0.4 to 0.6 | 3.05 | 0.2 | 0.61 |
| 0.6 to 0.8 | 2.2 | 0.2 | 0.44 |
| 0.8 to 1 | 1.7 | 0.2 | 0.34 |

Together V₁ = 3.17 litres. The rest of the breath is 0.625 + 0.425 + 0.55 + 0.30 + 0.15 + 0.05 = 2.10 litres. So V = 5.27 litres, and the ratio is 3.17/5.27 = 0.60. That is below 0.7.

(b) Take the smaller reading in each piece, then the larger one:

$$\begin{aligned} 2.42 &< V_1 < 3.92 \\ 1.55 &< \text{the rest} < 2.65 \end{aligned}$$

The ratio is V₁ over V₁ plus the rest. It is largest when V₁ is as large as possible and the rest as small as possible: 3.92/5.47 = 0.72. So from the walls alone it is *not* certain that the ratio is below 0.7.

The shape helps. After the peak the readings fall more and more slowly: by 12 for each second at first, then by 8, 5.5, 3, 2, 1 and so on. That is what a bowl looks like. We assume that the curve is a bowl between the readings too. The table cannot prove that. Somebody who has seen many such curves can say it. Under a bowl the mean of two readings is too large, in the first second and in the rest. So the rest is at most 2.10 and not 2.65. In the first second only the piece before the peak can hold more than its mean, at most 0.64 in place of 0.32. That gives at most 3.17 + 0.32 = 3.49 litres for V₁. For the rest take the lower wall, 1.55:

$$\frac{3.49}{3.49 + 1.55} = 0.692$$

If the curve is a bowl after its peak, it is now certain, if only just: below 0.7.

(c) The device adds (0 + 3.0)/2 · 0.5 + (3.0 + 1.5)/2 · 0.5 = 1.875 litres. It has missed the peak completely. With the same 2.10 litres for the rest its ratio is 1.875/3.975 = 0.47. That is a much sicker patient. Nothing is wrong with the arithmetic or with the readings. The rate did something between two readings, and nobody looked.

(d) The blocks between the walls are 0.64 for the first piece, 0.32 for the piece from 0.2 to 0.4, then 0.30 for the piece from 2 to 3. The two readings belong into the first two of these, at 0.05 and at 0.3 seconds. Half a second near the end of the breath is worth less than five hundredths at the beginning.

**Close.** Do the sizes make sense? A grown person breathes out between 3 and 6 litres. ✓ And the units: litres per second times seconds are litres. ✓ The important number of this example is not 0.60. It is the step from "0.60" to "below 0.7 for certain", which took the walls and the shape. (Whether the person is ill is for the doctor to say. A single number does not decide that.)

{% include figure.html name="au-breath" caption="The breath. Left: all six seconds with slanting roofs from reading to reading. Right: the first second. The dashed line is what the half-second device saw." %}

### Example 2: Your move. The battery in the cellar

A house has solar cells on the roof and a battery in the cellar that holds at most 10 kilowatt-hours. An app shows the power that the cells have left over for the battery, in kilowatts. When the house takes power out of the battery, the number is negative. At 6 o'clock in the morning the battery holds 3.0 kilowatt-hours.

| clock | 6 | 8 | 10 | 12 | 14 |
| --- | --- | --- | --- | --- | --- |
| kW | −0.4 | 0.2 | 1.4 | 2.4 | 2.2 |

| clock | 16 | 18 | 20 | 22 | 24 |
| --- | --- | --- | --- | --- | --- |
| kW | 1.0 | −0.8 | −1.8 | −1.0 | −0.5 |

- (a) A neighbour says: "2.4 kilowatts for two hours, that is 1.2 kilowatts per hour." Put it right.
- (b) Find the net change from 6 to 24 o'clock with the trapezoid sum, and what the battery should hold at midnight.
- (c) The battery really holds 2.7 kilowatt-hours at midnight. Keep a running total and find out what happened.
- (d) At what time was the battery full, if the power goes straight from reading to reading?
- (e) A battery wears out with all the energy that goes in and comes out. How much went in, and how much came out, by the readings of the app?

<details class="check" markdown="1">
<summary>Part (a): the units</summary>

A kilowatt is already a rate: so much energy *per hour*. Two hours at 2.4 kilowatts make 2.4 kW · 2 h = 4.8 kilowatt-hours. The hours multiply. "Kilowatts per hour" would say how fast the power itself is rising, and that is the slope of the curve and not the area below it.

</details>

<details class="check" markdown="1">
<summary>Part (b): the net change</summary>

There are ten readings and nine pieces of 2 hours. All readings count in full, except the first and the last, which count half:

$$\begin{aligned} -0.2 &+ 0.2 + 1.4 + 2.4 + 2.2 + 1.0 \\ &- 0.8 - 1.8 - 1.0 - 0.25 = 3.15 \end{aligned}$$

Times 2 hours that is 6.3 kilowatt-hours. So the battery should hold 3.0 + 6.3 = 9.3.

</details>

<details class="check" markdown="1">
<summary>Part (c): the running total</summary>

Each piece is worth the sum of its two readings, because the mean times 2 hours is the sum.

| until | piece | total |
| --- | --- | --- |
| 8 | −0.2 | 2.8 |
| 10 | 1.6 | 4.4 |
| 12 | 3.8 | 8.2 |
| 14 | 4.6 | **12.8** |

Stop. The battery holds 10. From some time after 12 the app shows power that the full battery cannot take. It goes into the public grid. So at 14 o'clock the total is 10 and not 12.8, and it stays there until the power turns negative.

Between 16 and 18 the power goes from 1.0 down to −0.8. It crosses zero after 1.0/1.8 · 2 = 1.11 hours. In the remaining 0.89 hours 0.8/2 · 0.89 = 0.36 kilowatt-hours flow out.

| until | piece | total |
| --- | --- | --- |
| 18 | −0.36 | 9.64 |
| 20 | −2.6 | 7.04 |
| 22 | −2.8 | 4.24 |
| 24 | −1.5 | 2.74 |

That is the 2.7 of the battery.

</details>

<details class="check" markdown="1">
<summary>Part (d): the time</summary>

At 12 o'clock the battery holds 8.2, so 1.8 are missing. The power is 2.4 at 12 and falls by 0.1 for each hour. After t hours the piece is worth 2.4t − 0.05t². Setting this to 1.8 gives

$$t = \frac{2.4 - \sqrt{5.76 - 0.36}}{0.1} = 0.762$$

hours, which is 46 minutes. The battery is full at 12:46.

</details>

<details class="check" markdown="1">
<summary>Part (e): in and out</summary>

Two pieces change their sign inside and must be cut at the zero. From 6 to 8 the power goes from −0.4 to 0.2: 0.27 out and 0.07 in. From 16 to 18: 0.56 in and 0.36 out.

By the app 0.07 + 1.6 + 3.8 + 4.6 + 3.2 + 0.56 = 13.83 kilowatt-hours went in, and 0.27 + 0.36 + 2.6 + 2.8 + 1.5 = 7.53 came out. The difference is the 6.3 of (b). ✓ But of the 13.83 the battery took only 7.27, because it was full. That is what it held at the end, 2.74, plus 7.53 taken out, minus the 3.0 at the start.

</details>

**Close.** The total at the end can be right in every step and still be wrong about the world. A sum of rate times length knows nothing of a wall in the way. Whenever the quantity has a limit, a full tank, an empty account, a lift that stops at the top floor, keep the *running* total and look where it hits the limit.

{% include figure.html name="au-battery" caption="Left: the power, with the parts above and below the axis. Right: the running total. The dashed line is the total that ignores the size of the battery." %}

### Example 3: Off the usual path. A mountain by the lake

Somebody walks along a lake for two hours. The path is level, within a few centimetres. At home the watch says: *total climb 1,080 metres*.

The watch measures its height from the air pressure, once in every second, and adds up all the rises. Here are twelve seconds of the walk, thirteen readings in metres.

> 312.0, 312.3, 311.9, 312.1, 312.5, 312.2, 311.8, 312.0, 312.4, 312.1, 312.2, 311.9, 312.1

**Asked.** (a) What does the watch add up in these twelve seconds, and what does that make in two hours? (b) The maker suggests a better sensor that reads ten times a second, "because finer is more exact". What will happen? (c) What should the watch do?

**Plan.** Work it out for the readings of every second, then for every fourth reading and for the first and the last alone. If the sum means anything, it should settle when the pieces get shorter.

**The wrong turn.** "Shorter pieces, better sum. That was the whole lesson." So take the reading every tenth of a second.

**Work.** (a) The rises are 0.3, 0.2, 0.4, 0.2, 0.4, 0.1 and 0.2. Together 1.8 metres in twelve seconds. Two hours are 600 times twelve seconds, and 600 · 1.8 = 1,080 metres. The watch has calculated correctly.

(b) With fewer readings:

| a reading every | rises in 12 s | in 2 hours |
| --- | --- | --- |
| 1 s | 1.8 m | 1,080 m |
| 4 s | 0.5 m | 300 m |
| 12 s | 0.1 m | 60 m |

It does not settle. The finer you look, the higher the mountain. With ten readings a second it will be thousands of metres. The reason is in the last line of the table: the *net* change is 0.1 metres, however often you look. In the net change the jitter cancels, because each reading between the first and the last appears once with a plus and once with a minus. In the sum of the rises nothing cancels. Every wobble of the pressure counts as a step upwards, and the number of wobbles grows with the number of readings.

**How to notice.** Do the sum three times, with a step, with half of it and with a quarter of it, and look at the two *changes*. In a sum of rate times length the second change is about half of the first or less. (The ferry's left sum grows too, from 7,935 to 8,543 to 8,833. But it grows by 608 and then by only 290.) If the second halving adds about as much as the first, or more, then you are measuring the jitter and not the path.

(c) The watch must decide what a climb is before it adds. A usual rule: count a rise only when the height has gone up by at least 3 metres from the last low point. By that rule the lake gives 0. On a real mountain with one ascent of 700 metres it gives very nearly 700, with every sensor.

**Close.** The sum of rate × length works because each piece shrinks when it gets shorter. A *rise* between two readings contains the error of the readings, and that does not shrink. The coast of [lesson 8.9](/math/limits-and-continuity/what-the-real-numbers-guarantee/) grew without end for a similar reason. Before you add up many small things, ask what each of them does when you cut finer.

{% include figure.html name="au-lake" caption="Twelve seconds of a level walk. The thin line joins all readings, the thick one every fourth. The arrows are the rises that the watch adds up." %}

## What people get wrong

**Counting readings and not pieces.** Seven readings, so seven times the width. **How to notice:** the widths must add up to the whole stretch. 7 · 5 minutes are 35 minutes, and the ferry sailed for 30.

**Mixing the units of rate and width.** Kilometres per hour times minutes. **How to notice:** write the units into one column of the picture and cancel. If the time does not cancel, convert first.

**Taking a mean of the readings and multiplying by the whole length, with pieces of different length.** **How to notice:** ask whether a reading from a short piece got as much weight as one from a long piece. For the breath the plain mean of the 13 readings is 1.81, and times 6 seconds that is nearly 11 litres. No lung holds that.

**Believing that the walls hold when the rate turns round inside a piece.** Left and right sums are bounds only if the rate goes one way in each piece. **How to notice:** look for a reading that is higher, or lower, than both its neighbours. In one of the two pieces beside it the rate may turn round. And take no comfort from two sums that agree. For a rate that goes up and comes back to where it was, the left and the right sum are equal, and both can be far off.

**Reporting the sum without a doubt.** 9,036 metres sounds exact. **How to notice:** you have no answer to "how far off can that be?". Work out the climb times the width before you work out the sum.

**Refining against an offset.** Ten times as many readings of a meter that shows too little give the same wrong total with more digits. **How to notice:** let the meter run while nothing happens. If the total grows, it is an offset.

**Taking the net change for the total.** A lift that goes up and down all day has moved nowhere. **How to notice:** ask what the number is for. Position, stock and account balance follow the net change, and wear, fuel and fees follow the total.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** The rate is f(x) = 12/x, for x from 1 to 4, in three equal pieces.

- (a) Work out the left sum, the right sum and the trapezoid sum.
- (b) Work out the midpoint sum.
- (c) Which of the four are certainly too large and which certainly too small? Between which two of them does the true value lie, as closely as you can say?
- (d) How many pieces does the left sum need for a miss that is certainly below 0.1?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The width is 1 and the readings are 12, 6, 4 and 3.

$$\begin{aligned} L_3 &= 12 + 6 + 4 = 22 \\ R_3 &= 6 + 4 + 3 = 13 \\ T_3 &= \tfrac{22 + 13}{2} = 17.5 \end{aligned}$$

(b) The middles are 1.5, 2.5 and 3.5. The rates there are 8, 4.8 and 3.429, and the sum is 16.23.

(c) The rate falls, so the left sum is too large and the right sum too small. The curve bends like a bowl. So the chord lies above it, and the trapezoid sum is too large. The tangent lies below it, and the midpoint sum is too small. The closest walls are 16.22 and 17.5. (The sum is 16.2286. A lower wall is rounded down.)

(d) The gap between left and right is (12 − 3) · h = 9h, and the left sum misses by less than that. 9h ≤ 0.1 needs h ≤ 0.0111, and that is 270 pieces.

**Check.** The rate of 12 ln x is 12/x. So the true value is 12 ln 4 = 16.64. It lies between 16.23 and 17.5. ✓

**Answer:** (a) 22, 13 and 17.5. (b) 16.23. (c) Left and trapezoid are too large, right and midpoint too small. The value lies between 16.22 and 17.5. (d) 270 pieces.

</details>

**2.** Read the shorthand.

- (a) $$\displaystyle\sum_{k=0}^{7} \frac14\left(2 + \frac k4\right)^2$$ is a left sum. For which function, over which stretch, and with how many pieces?
- (b) What has to be changed in (a) to make it the right sum? And the midpoint sum?
- (c) Write the right sum of $$\sqrt x$$ from 0 to 5 with n pieces.
- (d) Somebody writes the sum of (c) from k = 0 to n. What is wrong with it in general, and why does it do no harm here?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The factor ¼ is the width h. The places are 2 + k/4, from 2 for k = 0 to 3.75 for k = 7. These are the left ends of eight pieces from 2 to 4. The function is x². (You can also read k/4 as the place. Then it is (2 + x)² from 0 to 2, again in eight pieces. That is right too: the same curve, pushed 2 to the left, with the same columns.)

(b) For the right sum k runs from 1 to 8. For the midpoint sum k runs from 0 to 7 and the place is 2 + (k + ½)/4.

(c) h = 5/n and $$x_k = \tfrac{5k}{n}$$, so

$$R_n = \frac5n \sum_{k=1}^{n} \sqrt{\frac{5k}{n}}$$

(d) From 0 to n there are n + 1 columns for n pieces, so one column too many. Here the extra column has the height √0 = 0 and adds nothing. That is the worst kind of mistake: it passes the first test and waits for the next function.

**Check.** For (a) the left sum is 0.25 · (4 + 5.0625 + 6.25 + 7.5625 + 9 + 10.5625 + 12.25 + 14.0625) = 17.19, a little below the area under x² from 2 to 4, which is (64 − 8)/3 = 18.67 by lesson 5.3.

**Answer:** (a) x² from 2 to 4 in 8 pieces. (b) k from 1 to 8, and k + ½ in the place of k. (c) See the solution. (d) It has one column too many. Here that column is empty.

</details>

**3.** The four curves below stand for four rates. For each, say whether the left sum, the right sum, the trapezoid sum and the midpoint sum are too large or too small.

{% include figure.html name="au-shapes" caption="Four rates. Every curve goes one way and bends one way on the whole stretch." %}

<details class="check" markdown="1">
<summary>Solution</summary>

Left and right depend on the direction, trapezoid and midpoint on the bend.

| | left | right | trapez. | middle |
| --- | --- | --- | --- | --- |
| A | small | large | large | small |
| B | small | large | small | large |
| C | large | small | large | small |
| D | large | small | small | large |

A rises and bends like a bowl, B rises and bends like a dome, C falls like a bowl and D falls like a dome.

**Check.** Turn curve A upside down and you get D. "Small" and "large" then change places in every column. In the table they do.

**Answer:** Rising: the left sum is too small and the right sum too large. Falling: the other way round. Bowl: the trapezoid sum is too large and the midpoint sum too small. Dome: the other way round.

</details>

**4.** What does the area of a column mean, and in which unit does it come out?

- (a) Height: litres per minute. Width: minutes.
- (b) Height: people in a waiting room. Width: hours.
- (c) Height: newtons of pull on a rope. Width: metres of rope.
- (d) Height: degrees above 10 °C. Width: days.
- (e) Height: euros per kilogram. Width: hours.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Litres. How much has flowed.

(b) Person-hours. All the time that all the people together have spent waiting. Divide it by the number of people and you have the mean wait. The rate does not have to be a flow. A count that lasts for a while adds up as well.

(c) Newton-metres. That is an energy, the work that has been done on the load.

(d) Degree-days. Gardeners add these up over the spring, because many plants and insects develop in proportion to them. A day at 18 °C counts 8, a day at 10 °C counts nothing.

(e) Euro-hours per kilogram. Nobody has a use for that. A product of two axes always has a unit, but it does not always have a meaning. A rate has to be *per* the thing on the other axis, or the product has to be something that people care about, as in (b) and (d).

**Check.** Ask in each case what twice the width means. Two hours of the same waiting room are twice as much waiting. ✓ Two hours of the same price are not twice anything.

**Answer:** (a) Litres, the amount. (b) Person-hours, the total waiting. (c) Newton-metres, the work. (d) Degree-days, the warmth that counts. (e) Euro-hours per kilogram, with no meaning.

</details>

**5.** True or false? Give a reason or a counterexample.

- (a) If the rate is positive everywhere, the left sum is too small.
- (b) If the left sum and the right sum are equal, both are correct.
- (c) The midpoint sum always lies between the left and the right sum.
- (d) With twice as many pieces every Riemann sum gets closer to the true value.
- (e) If a rate never changes its sign, the net change and the total have the same size.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) False. The direction decides and not the sign. A falling positive rate has a left sum that is too large, as in Problem 1.

(b) False. Left and right differ by (last − first) · h, so they are equal whenever the rate ends where it began. Take one piece with a rate that starts at 0, climbs to 1 and comes back to 0. Both sums are 0.

(c) False. In the example of (b) the midpoint sum with one piece is as high as the peak, and both others are 0. For a rate that only rises or only falls it is true.

(d) False. Take the rate f(x) = 1 + cos 2πx from 0 to 2. It swings up and down, and the true change is 2, because the hills and valleys of the cosine cancel. With one piece the midpoint sum is 2 · f(1) = 4. With two pieces it is f(0.5) + f(1.5) = 0. The miss is as large as before. With four pieces the sum is exactly 2. In the long run the sums do go to the true value. A single doubling promises nothing.

(e) True. If f is never negative, its size is f itself, and the two sums have the same terms. If f is never positive, all the terms have the other sign.

**Check.** For (d) with four pieces: the middles are 0.25, 0.75, 1.25 and 1.75. The cosine is 0 at all of them, so the sum is 0.5 · 4 = 2. ✓

**Answer:** (a) False. (b) False. (c) False. (d) False. (e) True.

</details>

### In the wild

**6.** A sledge has a small speed sensor. On one run it reads, every three seconds: 0, 4, 7, 9, 10, 6 and 0 metres per second.

- (a) Find the length of the run with the trapezoid sum.
- (b) Find the lower and the upper wall. By which sum of climbing and falling can you check their difference?
- (c) The children say that the sledge was faster than 10 m/s at one moment. Which of your two walls is then no longer certain?
- (d) The sledge brakes in the last three seconds. Suppose that its speed goes down along a straight line. How long is its way during the braking?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The readings with the ends halved add up to 36. Times 3 seconds that is 108 metres.

(b) The smaller readings are 0, 4, 7, 9, 6 and 0, together 26, which gives 78 metres. The larger ones are 4, 7, 9, 10, 10 and 6, together 46, which gives 138 metres. The rate climbs by 10 and falls by 10, together 20. Times 3 that is 60 = 138 − 78. ✓

(c) The upper one. If the peak lies between two readings, the piece can hold more than 10 · 3. The lower wall stands, as long as the speed does not dip between two readings.

(d) From 6 to 0 the mean is 3, so 9 metres.

**Check.** The mean speed is 108/18 = 6 m/s, or 21.6 km/h. For a run with a top speed of 36 km/h that is a sensible mean.

**Answer:** (a) 108 metres. (b) 78 and 138 metres, with 20 · 3 = 60 between them. (c) The upper one. (d) 9 metres.

</details>

**7.** Rain falls on a flat roof of 40 square metres. All the water runs into an empty barrel that holds 300 litres. A gauge on the roof gives the mean strength of the rain in millimetres per hour: 12 for the first ten minutes, 48 for the next five, then 20 for fifteen minutes and 4 for the last half hour.

- (a) How many millimetres fall in the hour? (One millimetre of rain is one litre on each square metre.)
- (b) How much water comes from the roof?
- (c) When does the barrel overflow?
- (d) Somebody takes the plain mean of the four numbers, 21, and says that 21 millimetres fell in the hour. What has gone wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Each strength gets its own length of time, in hours:

$$12 \cdot \tfrac{10}{60} + 48 \cdot \tfrac{5}{60} + 20 \cdot \tfrac{15}{60} + 4 \cdot \tfrac{30}{60}$$

That is 2 + 4 + 5 + 2 = 13 millimetres.

(b) 13 · 40 = 520 litres.

(c) 300 litres are 300/40 = 7.5 millimetres. The running total is 2 after 10 minutes and 6 after 15. Another 1.5 millimetres are needed, at 20 millimetres per hour. That takes 1.5/20 hours, or 4.5 minutes. The barrel overflows after 19.5 minutes.

(d) The plain mean gives the five minutes of cloudburst as much weight as the half hour of drizzle. The right mean weighs each strength with its time, and that is 13 millimetres per hour.

**Check.** After 19.5 minutes: 2 + 4 + 20 · 4.5/60 = 7.5. ✓

**Answer:** (a) 13 millimetres. (b) 520 litres. (c) After 19.5 minutes. (d) The pieces have different lengths, and the mean must be weighed with them.

</details>

**8.** Noise harms the ear by its strength and by its length. A usual rule for workplaces allows 8 hours at 85 decibels, and half the time for every 3 decibels more. So the allowed time at the level L is

$$A(L) = \frac{8}{2^{(L - 85)/3}} \text{ hours}$$

A trumpet player has this working day: 4 hours at 82 decibels, 2 hours at 88, 1 hour at 94 and half an hour at 97.

- (a) What is the allowed time for each of the four levels?
- (b) No level is played for longer than its allowed time. Is the day therefore within the limit? Work out for each stretch which share of the allowed time it uses, and add the shares.
- (c) What is the *rate* that is being added up here, and what is its unit?
- (d) With earplugs all levels are 15 decibels lower at the ear. What does the day add up to then?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At 82 the exponent is −1 and the time 16 hours. At 88 it is 4 hours, at 94 it is 1 hour, and at 97 it is ½ hour.

(b) The shares are 4/16, 2/4, 1/1 and 0.5/0.5, that is

$$0.25 + 0.5 + 1 + 1 = 2.75$$

The full allowance is 1. The day uses 2.75 of it. The player who looks at each stretch alone finds nothing wrong, and the ear has had nearly three days of noise in one.

(c) The share of the daily allowance that is used up *per hour*: 1/A(L). At 94 decibels it is 1 per hour, at 97 it is 2 per hour. So the sum is again rate times length of time.

(d) 15 decibels are five times 3, so every allowed time becomes 2⁵ = 32 times as long, and every share 32 times smaller. 2.75/32 = 0.086, less than a tenth of the allowance.

**Check.** For the first stretch directly: 67 decibels allow 8 · 2⁶ = 512 hours, and 4/512 = 0.0078 = 0.25/32. ✓

**Answer:** (a) 16, 4, 1 and ½ hours. (b) No. The shares add up to 2.75. (c) The used share of the allowance per hour, 1/A(L). (d) To 0.086.

</details>

**9.** Find the mistakes. A runner on a treadmill writes down the speed every five minutes, from 0 to 30: 8, 10, 12, 12, 10, 8 and 6 kilometres per hour. In the training diary stands: "8 + 10 + 12 + 12 + 10 + 8 + 6 = 66. Times 5 that is 330. I ran 330 kilometres."

- (a) What gives the entry away before any calculation?
- (b) There are two mistakes. Name both.
- (c) After the first repair the runner has 5.5 kilometres. Why does that look fine and is still wrong?
- (d) Give the distance with the trapezoid sum, and the largest possible miss if the speed changed in one direction between readings.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At no time was the speed above 12 kilometres per hour, so in half an hour at most 6 kilometres are possible.

(b) The width is 5 *minutes*, and the speeds are per *hour*. So the width is 5/60. And there are seven readings for six pieces, so one column is too many.

(c) 66 · 5/60 = 5.5 is below the 6 of part (a), so it passes that test. But seven columns of five minutes are 35 minutes. The mistake is 5 minutes at about 7 kilometres per hour, 0.6 kilometres, and nobody sees that in the size of the number. Only the count of the pieces shows it.

(d) With the ends halved the readings add up to 59, and 59 · 5/60 = 4.92 kilometres.

The speed climbs by 4 and falls by 6. So the walls are 10 · 5/60 = 0.83 kilometres apart. The trapezoid sum stands exactly in the middle between them, because in each piece it is the mean of the smaller and the larger reading. So it is off by at most 0.42 kilometres.

**Check.** The left sum is 60 · 5/60 = 5.00 and the right sum 58 · 5/60 = 4.83. Their mean is 4.92. ✓

**Answer:** (a) 12 km/h for half an hour are 6 km. (b) Minutes against hours, and seven columns for six pieces. (c) The size is possible. Only the count of the pieces shows the mistake. (d) 4.92 km, off by at most 0.42 km.

</details>

**10.** In April 2010 a drilling platform exploded in the Gulf of Mexico, and oil ran from the well into the sea for about 85 days. In August a group of scientists published its result: about 62,000 barrels a day at the beginning, 53,000 a day at the end, and 4.9 million barrels in all, with a doubt of about 10 per cent.

- (a) Assume only that the flow never rose. Between which two totals must the truth lie?
- (b) Which total does a straight line from the first to the last rate give? Compare it with the published one.
- (c) Suppose that the flow fell quickly at first and slowly later. On which side of (b) is the total then?
- (d) How large is the doubt of 10 per cent in barrels? Compare it with the doubt that comes from not knowing the course between the two rates. Where should one have worked for a better number?
- (e) 0.8 million barrels were caught before they reached the sea. How much was not?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At least 53,000 · 85 = 4.51 million, at most 62,000 · 85 = 5.27 million barrels.

(b) The mean rate is 57,500, and 57,500 · 85 = 4.89 million. Rounded that is the published 4.9.

(c) Then the curve bends like a bowl. It runs below the straight line, so the total is less than 4.89 million, but not less than 4.51.

(d) 10 per cent of 4.9 million are 0.49 million. By (a) and (b) the unknown course costs at most 0.38 million to either side. The doubt of the rates themselves is the larger one, and it cannot be cured by more readings of the same kind, because it is mostly an offset: if the method of measuring shows 10 per cent too much on one day, it does so every day. A better *method* was needed, not more days.

(e) 4.9 − 0.8 = 4.1 million barrels.

{% include figure.html name="au-oil" caption="The two walls and the straight line. Nearly all of the area is certain without any further reading. The dashed curve is a possible course for (c)." %}

**Check.** Half the distance between the walls of (a) is (5.27 − 4.51)/2 = 0.38. ✓

**Answer:** (a) Between 4.5 and 5.3 million barrels. (b) 4.89 million, which is the published number. (c) Below it. (d) 0.49 million against 0.38 million. In the measuring of the rates. (e) 4.1 million.

</details>

### Stretch

**11.** The rate is x³, and x goes from 0 to 1 in n equal pieces.

- (a) Use the sum of the cubes, $$1^3 + 2^3 + \dots + n^3 = \left(\tfrac{n(n+1)}{2}\right)^2$$, to write the right sum as a formula in n.
- (b) Do the same for the left sum.
- (c) Work out both for n = 10. Which number lies between them for every n?
- (d) The trapezoid sum is ¼ + 1/(4n²). Show it. By how much does its miss shrink when n is doubled, and by how much the miss of the right sum?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The width is 1/n and the k-th place is k/n:

$$\begin{aligned} R_n &= \frac1n \sum_{k=1}^{n} \frac{k^3}{n^3} = \frac{1}{n^4} \cdot \frac{n^2(n+1)^2}{4} \\[4pt] &= \frac14\left(1 + \frac1n\right)^2 \end{aligned}$$

(b) The left sum has the cubes from 0 to n − 1. Put n − 1 in the place of n in the formula for the cubes:

$$L_n = \frac{1}{n^4} \cdot \frac{(n-1)^2 n^2}{4} = \frac14\left(1 - \frac1n\right)^2$$

(c) For n = 10: ¼ · 1.21 = 0.3025 and ¼ · 0.81 = 0.2025. For every n the left sum is below ¼ and the right sum above, and both come as close to ¼ as you like. So the true change is ¼.

(d) The mean of the two:

$$\frac18\left[\left(1 + \tfrac1n\right)^2 + \left(1 - \tfrac1n\right)^2\right] = \frac18\left(2 + \frac{2}{n^2}\right)$$

which is ¼ + 1/(4n²). When n is doubled this miss becomes a quarter. The miss of the right sum is 1/(2n) + 1/(4n²). For a large n the first part rules, and it is halved.

**Check.** The rate of $$\tfrac{x^4}{4}$$ is x³, and it grows from 0 to ¼. ✓ And x³ bends like a bowl, so the trapezoid sum has to be too large. ✓

**Answer:** (a) ¼(1 + 1/n)². (b) ¼(1 − 1/n)². (c) 0.3025 and 0.2025. The number is ¼. (d) A quarter for the trapezoid sum, about half for the right sum.

</details>

**12.** For the rate 1/x equal pieces are not the best choice. Cut the stretch from 1 to 2 so that every cut is the same *number of times* the one before: 1, q, q², …, qⁿ = 2.

- (a) How wide is the piece from qᵏ to qᵏ⁺¹? What are the left and the right column of this piece worth?
- (b) Write both sums for n pieces, and work them out for n = 1, 10 and 100.
- (c) Do the same for the stretch from 5 to 10, cut in the same proportions. What do you notice?
- (d) Call the true change of the quantity with the rate 1/x from 1 to a by the name G(a). Use (c) to explain why G(ab) = G(a) + G(b).

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The width is qᵏ⁺¹ − qᵏ = qᵏ(q − 1). The rate at the left end is 1/qᵏ, so the left column is worth q − 1. The rate at the right end is 1/qᵏ⁺¹, so the right column is worth (q − 1)/q = 1 − 1/q. The letter k has gone. **All the columns have the same area.** The piece is wider where the rate is lower, in just the right proportion.

(b) $$q = 2^{1/n}$$, so the sums are $$n\,(2^{1/n} - 1)$$ and $$n\,(1 - 2^{-1/n})$$.

| n | too large | too small |
| --- | --- | --- |
| 1 | 1 | 0.5 |
| 10 | 0.7177 | 0.6697 |
| 100 | 0.6956 | 0.6908 |

Both go to ln 2 = 0.6931. With h = 1/n the first of them is (2ʰ − 1)/h, which lesson 8.2 followed towards 0 in a table.

(c) The cuts are 5, 5q, 5q², and so on. The width of a piece is 5 times as large, and the rate is 5 times as small. So each column is worth q − 1 again, and both sums are the same for every n. From 5 to 10 the quantity changes as much as from 1 to 2. Only the ratio of the two ends counts.

{% include figure.html name="au-ratio" caption="Four columns from 1 to 2 and four from 5 to 10, cut in the same proportion. Each of the eight has the same area." %}

(d) Go from 1 to a, and then from a to ab. The second stretch has the same ratio of its ends as the stretch from 1 to b, so by (c) the change on it is G(b). Together G(ab) = G(a) + G(b). That is the law of logarithms from [lesson 4.4](/math/exponentials-and-logarithms/laws-of-logarithms/), seen in a picture of columns.

**Check.** For n = 10: $$2^{0.1} = 1.071773$$, and 10 · 0.071773 = 0.7177. ✓

**Answer:** (a) qᵏ(q − 1). The columns are worth q − 1 and 1 − 1/q. (b) See the table. (c) The sums are the same. (d) The stretch from a to ab is worth as much as the one from 1 to b.

</details>

**13.** How to get more out of the same readings. Take the ferry with six pieces: L = 7,935.0, R = 10,138.0, T = 9,036.5 and M = 9,150.9. The true distance is 9,112.8.

- (a) In each piece the rate climbs by some amount u. If it climbed along a straight line, how much would the left column miss? Add this up over all pieces and show that the left sum should miss by about (f(b) − f(a)) · h/2.
- (b) Compare this estimate with the true miss of the left sum. Why is adding the estimate to the left sum the same thing as taking T?
- (c) Compare the miss of T with the miss of M, in size and in sign.
- (d) Use (c) to mix T and M so that the two misses cancel. Which number comes out?
- (e) Test your mixture on Problem 1, where T = 17.5, M = 16.2286 and the true value is 16.6355.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The missing part is a triangle with the width h and the height u, so it is worth uh/2. The climbs of all the pieces add up to f(b) − f(a), and so the missing parts add up to (f(b) − f(a)) · h/2.

(b) The estimate is 7.343 · 300/2 = 1,101.5. The true miss is 9,112.8 − 7,935.0 = 1,177.8. The estimate explains more than nine tenths of it. L plus half of (R − L) is (L + R)/2 = T.

(c) T misses by 9,112.8 − 9,036.5 = 76.3 metres, and it is too small. M misses by 38.1 and is too large. The miss of M is half as large and has the other sign.

(d) Take two parts of M and one part of T. Then twice the miss of M cancels the miss of T:

$$\frac{2M + T}{3} = \frac{18{,}301.8 + 9{,}036.5}{3} = 9{,}112.8$$

This is the true distance to the last digit shown, from thirteen readings of a log.

(e) (2 · 16.2286 + 17.5)/3 = 16.6524. The miss is 0.017. T alone missed by 0.86 and M by 0.41.

**Check.** The parts 2/3 and 1/3 add up to 1. They have to: for a rate that never changes T and M are both right, and the mixture must be right too.

**Answer:** (a) See the solution. (b) 1,101.5 against 1,177.8. The repaired left sum is T. (c) 76.3 too small, 38.1 too large. (d) (2M + T)/3 = 9,112.8. (e) 16.652, off by 0.017.

</details>

The mixture in Problem 13 has a name and a theory. Lesson 10.9 gives both.

## In a paper

Changhao Chen, Xiaoxuan Lu, Andrew Markham and Niki Trigoni, "IONet: Learning to Cure the Curse of Drift in Inertial Odometry", posted in January 2018 and presented at the AAAI conference on artificial intelligence in the same year.

**The trouble.** A telephone knows its own acceleration. A small sensor measures it a hundred times a second. Add up acceleration times time and you have the velocity. Add up velocity times time and you have the way. So a phone should be able to say where it is, in a tunnel or a warehouse, with no satellite at all. That is the ferry's dead reckoning, done twice in a row. The first page says how it goes:

> low-cost inertial sensors, as commonly found in smartphones, are plagued by bias and noise, which leads to unbounded growth in error when accelerations are double integrated to obtain displacement.

"Integrated" is the word for this kind of adding up, and Lesson 10.2 explains it. "Bias" is the offset of Step 7 and "noise" is the jitter.

**The rules, read as sums.** With dt for the time between two readings, the paper writes the two steps as

$$\begin{aligned} v(t) &= v(t-1) + s(t)\,dt \\ L(t) &= L(t-1) + v(t-1)\,dt \end{aligned}$$

Here L is the location and v the velocity. I have written s(t) for the acceleration after the phone's tilt and gravity have been taken out. You know both lines. In the first, a piece gets the reading at its *end*: a right sum. In the second, it gets the velocity at its *start*: a left sum.

**An error that adds up twice.** To take gravity out, the phone has to know which way is down. The paper gives an example:

> a 1 degree attitude error will cause an additional 0.1712 m/s2 acceleration on the horizontal plane, leading to 1.7 m/s velocity error and 8.56 m location error within 10 seconds.

"Attitude" is the tilt. Check it with areas. A tilt of 1° turns the part g · sin 1° = 9.81 · 0.017452 = 0.1712 of gravity into a sideways acceleration that is not there. ✓ It is an offset, so it stays the same.

- The area below a constant 0.1712 over 10 seconds is a rectangle: 1.712 metres per second. ✓
- The area below a straight line from 0 to 1.712 over 10 seconds is a triangle: ½ · 10 · 1.712 = 8.56 metres. ✓

In general the location is wrong by $$\tfrac12 \cdot 0.1712\,t^2$$. After a minute that is 308 metres, for a phone that lies on a table.

{% include figure.html name="au-drift" caption="One degree of tilt, added up twice. Each curve is the area below the one before it. The dashed curve starts again at the right speed every two seconds." %}

**A word that is too strong.** The paper says several times that this error grows "exponentially". Look at the numbers when the time doubles:

| seconds | 10 | 20 | 40 | 80 |
| --- | --- | --- | --- | --- |
| metres | 8.56 | 34.2 | 137 | 548 |

Each doubling of the *time* makes the error four times as large. That is the sign of a power, t², by [lesson 4.6](/math/exponentials-and-logarithms/power-laws-and-scaling/). An exponential would be multiplied by the same factor in every *second*. Could another error in these rules grow like that? No. However wrong the phone is about its direction, a wrong direction cannot make more out of the measured acceleration than twice its size. So the false acceleration has a ceiling, and the area below a flat ceiling, taken twice, is again a power t². "Fast and without a limit" is true. "Exponentially" is not.

**The cure.** The paper's idea is to stop adding up over long stretches:

> our novel insight is to break the cycle of continuous integration, and segment inertial data into independent windows.

A window is 200 readings long, which is 2 seconds. In each window a neural network finds out how far the phone has come. It learns the starting speed from the pattern of the steps and does not carry it over from the window before. Why should that help? Work out what the tilt costs if every window starts with the right speed. In 2 seconds the way is wrong by ½ · 0.1712 · 2² = 0.342 metres, and five windows in 10 seconds make 1.71 metres in place of 8.56. In two minutes it is 60 · 0.342 = 20.5 metres in place of 1,233.

With windows of the length w, a time T has T/w windows, so the total is

$$\frac Tw \cdot \frac12 a w^2 = \frac{a\,w\,T}{2}$$

The square of T has become a plain T. It has not become zero: this is still an offset. But one of the two adding-ups has been cut into short pieces.

**Work it.**

- (a) The paper writes the way in a window of n readings as $$\Delta L = n\,v(0)\,dt + [(n-1)s_1 + (n-2)s_2 + \dots + s_{n-1}]\,dt^2$$. Get this from the two rules for n = 4. Why does the first reading count most?
- (b) Set all the s equal. How far is the formula from the ½st² of the text, for n = 200 readings at dt = 0.01 s?
- (c) A line above it, the paper writes the same way as $$\displaystyle\int_{t=0}^{n-1} v(t)\,dt$$, which means "the area below v from t = 0 to t = n − 1". Test it on a phone that moves at a constant speed v. Do the two formulas agree?
- (d) The phone also measures how fast it turns. Suppose that this sensor shows 0.01 degrees per second while the phone lies still. How large are the errors of the tilt, of the velocity and of the location after one minute? By which factor does the last one grow when the time doubles?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) By the second rule the way is [v(0) + v(1) + v(2) + v(3)] dt. By the first rule

$$\begin{aligned} v(1) &= v(0) + s_1\,dt \\ v(2) &= v(0) + (s_1 + s_2)\,dt \\ v(3) &= v(0) + (s_1 + s_2 + s_3)\,dt \end{aligned}$$

Collect the terms: v(0) appears four times, s₁ three times, s₂ twice and s₃ once. That is the formula. The first reading counts most because a push at the beginning acts on all the time that follows. The last reading, s₄, does not appear at all. It changes a speed that is used only in the next window.

(b) The bracket is s · (3 + 2 + 1) for n = 4, and in general s · n(n − 1)/2. With t = n dt = 2 seconds the formula gives s · 199 · 200/2 · 0.0001 = 1.99s, and ½s · 2² = 2s. The left sum is too small by half a per cent, one part in n. The formula ½st² is what the staircase tends to.

(c) No. The area below a constant v from 0 to n − 1 is (n − 1)v, and in seconds (n − 1)v dt. The sum has n v dt. From reading 0 to reading n − 1 there are n − 1 pieces and n readings: posts and panels. The authors mean the sum. For 200 readings the difference is half a per cent and does no harm to their method. It would spoil your check of the next line if you took the sign at its word.

(d) The tilt grows by the same amount in each second, so after 60 seconds it is 0.6 degrees. In radians the rate is 0.01 · π/180 = 0.0001745 per second. The false acceleration is g times the tilt, 9.81 · 0.0001745 · t. That is a straight line, so the velocity is wrong by a triangle:

$$\tfrac12 \cdot 9.81 \cdot 0.0001745 \cdot 60^2 = 3.08 \text{ m/s}$$

The location is the area below ½ · 9.81 · 0.0001745 · t². The area below t² from 0 to T is T³/3, by [lesson 5.3](/math/advanced-algebra/sums-worth-knowing/). So it is 9.81 · 0.0001745 · 60³/6 = 61.6 metres. When the time doubles, the error is 2³ = 8 times as large. Every adding-up raises the power by one.

</details>

**Four things for a reader.**

- **Ask of every error how it adds up.** A constant error gives a line after one adding-up, a parabola after two, a cubic after three. That tells you how long a method can be trusted.
- **"Exponentially" has a meaning.** Take two doublings of the time from the paper's own numbers. The same factor both times means a power.
- **An integral sign over readings is a sum.** Count its pieces.
- **A cure that restarts often** replaces the square of the time by the time multiplied by the length of a window. Look for what has to be known at each restart. Here it is the speed, and finding it is what the network is for.

## In code

Optional. Nothing later depends on it.

The first function makes the four sums for a rate that you can ask for at any moment. The second makes the two walls from a table with uneven times. The program prints how far each sum is from the true distance of the ferry, and then the walls for the breath.

```python
"""Four ways to add up a rate, and how far off each of them is."""
import math


def four_sums(rate, a, b, n):
    """Left, right, trapezoid and midpoint sum with n equal pieces."""
    h = (b - a) / n
    ends = [rate(a + k * h) for k in range(n + 1)]
    middles = [rate(a + (k + 0.5) * h) for k in range(n)]
    left = h * sum(ends[:-1])
    right = h * sum(ends[1:])
    return left, right, (left + right) / 2, h * sum(middles)


def walls(times, readings):
    """Lower wall, trapezoid sum and upper wall for uneven pieces."""
    low = mean = high = 0.0
    for k in range(1, len(times)):
        width = times[k] - times[k - 1]
        pair = readings[k - 1], readings[k]
        low += min(pair) * width
        mean += sum(pair) / 2 * width
        high += max(pair) * width
    return low, mean, high


def ferry(t):
    """Speed in metres per second, t seconds after leaving the pier."""
    return 8 * (1 - math.exp(-t / 720))


TRUE = 8 * 1800 - 5760 * (1 - math.exp(-2.5))

if __name__ == "__main__":
    print("the ferry's true distance:", round(TRUE, 1), "m")
    print("pieces      left     right  trapezoid  midpoint")
    for n in (6, 60, 600):
        l, r, t, m = [s - TRUE for s in four_sums(ferry, 0, 1800, n)]
        print(f"{n:6d} {l:9.1f} {r:9.1f} {t:10.3f} {m:9.3f}")

    times = [0, 0.1, 0.2, 0.4, 0.6, 0.8, 1, 1.5, 2, 3, 4, 5, 6]
    flow = [0, 6.4, 5.2, 3.6, 2.5, 1.9, 1.5, 1, 0.7, 0.4, 0.2, 0.1, 0]
    print("one breath, in litres")
    for name, last in (("first second", 7), ("whole breath", 13)):
        low, mean, high = walls(times[:last], flow[:last])
        print(f"  {name}: {low:.2f} < {mean:.2f} < {high:.2f}")
```

```text
the ferry's true distance: 9112.8 m
pieces      left     right  trapezoid  midpoint
     6   -1177.8    1025.2    -76.272    38.054
    60    -110.9     109.4     -0.765     0.382
   600     -11.0      11.0     -0.008     0.004
one breath, in litres
  first second: 2.42 < 3.17 < 3.92
  whole breath: 3.97 < 5.27 < 6.57
```

Go down a column. With ten times as many pieces the misses of the left and of the right sum are about ten times smaller, and those of the trapezoid and of the midpoint are a hundred times smaller. The last two have opposite signs, and one is half of the other, in every line.

**Your turn.** Give the ferry a bad log. It shows 0.3 metres per second too little, and each reading has a jitter of up to 0.05 to either side. Print the misses of the left sum and of the midpoint sum for 6, 60, 600 and 6,000 pieces. Which of the three errors do you still see at the end?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
import random

random.seed(4)


def bad_log(t):
    return ferry(t) - 0.3 + random.uniform(-0.05, 0.05)


print("pieces      left  midpoint")
for n in (6, 60, 600, 6000):
    left, _, _, middle = four_sums(bad_log, 0, 1800, n)
    print(f"{n:6d} {left - TRUE:9.1f} {middle - TRUE:9.1f}")
```

```text
pieces      left  midpoint
     6   -1767.0    -508.7
    60    -652.6    -549.1
   600    -547.8    -538.3
  6000    -540.9    -540.5
```

The misses settle at −540 metres, the offset times the half hour. The error of the method and the jitter have died out. The midpoint sum with only six pieces looks *better* than all the others. It is too large by 38 metres for its own reason, and that hides a part of the offset. A result that gets worse when you refine it is not a sign that refining is bad. It is a sign that two errors were covering each other.

</details>
