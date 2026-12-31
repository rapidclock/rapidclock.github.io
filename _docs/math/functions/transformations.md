---
title: "Transformations"
description: "How to move, stretch and flip a graph by changing its formula, and how to read such changes back out of a formula. You learn the four moves f(x) + k, f(x − h), a·f(x) and f(bx), why the two sideways moves seem to work backwards, how to combine moves by tracking key points, and what even and odd functions are."
level: Beginner
time: 120 min
math: true
prereqs:
  - /math/functions/reading-a-graph/
next:
  - /math/functions/composing-functions/
---

## The problem

A river gauge at the village of A, up in the hills, records how far the water stands above its normal level during a night of heavy rain.

{% include figure.html name="moves-wave" caption="The flood wave at gauge A: the rise of the water above its normal level, in metres, against the hours after midnight." %}

The crest of the wave, 3 metres, passes A at 6 in the morning. Forty kilometres downstream lies the town of B. The people who look after this river know two things about it. A wave needs 5 hours from A to B. And the valley is wider at B, so the same water rises only 0.6 times as far there.

The quay of B is under water when the river stands more than 1.2 m above normal. The town wants to know, as early as possible: when will the quay be flooded, and for how long?

Nobody at B has to wait and measure. Whatever the river does at B, it did at A five hours before. The curve at B will be the curve at A, moved and squeezed. With a formula for "moved and squeezed", the answer can be read off the data of A before the water arrives.

A first try at the formula. "0.6 times as high" is a factor 0.6. "5 hours later" suggests adding 5 to the time:

$$B(t) = 0.6 \cdot A(t + 5) \qquad \text{(a first try)}$$

Test it with the one moment that everybody understands, the crest. It passes A at 6, so it must pass B at 11. The formula says $$B(11) = 0.6 \cdot A(16)$$, and at 16 o'clock the wave at A has almost gone: that gives about 10 centimetres. And where does the formula put the crest? At $$B(1) = 0.6 \cdot A(6) = 1.8$$: at 1 in the morning, five hours *before* the crest passed A. In this formula the wave runs uphill.

So "later" is not "+5" inside the brackets.

**How do you write "the same graph, moved, stretched or flipped" as a formula, and why do the sideways moves seem to come out backwards?**

## Building the idea

### Step 1: Up and down: f(x) + k

Start with the easiest move. The gauge at A has a staff with a scale. The normal level of the river stands at 1 m on that staff, so the reading on the staff is

$$L(t) = A(t) + 1$$

The function A has done its work, and then 1 is added to its output. Every output is 1 larger than before. So every point of the graph moves up by 1: the point $$(x, y)$$ goes to $$(x, y + 1)$$.

In general, the graph of $$y = f(x) + k$$ is the graph of f moved **up by k**. If k is negative, that is a move down.

Look at what the move keeps and what it changes. The crest is still at 6 o'clock, but its height is 4 and not 3. The places of the peaks stay, and all the values change. In particular the zeros are gone: A was 0 before the rain, and L is never 0.

### Step 2: Left and right: f(x − h)

Now the 5 hours. Forget the factor 0.6 for a moment, and let $$C(t)$$ be the rise at a gauge that sees the same wave 5 hours later.

Say slowly what that means. *At the time t, the lower gauge shows what A showed 5 hours earlier.* Five hours earlier than t is $$t - 5$$. So

$$C(t) = A(t - 5)$$

Test it with the crest: $$C(11) = A(11 - 5) = A(6) = 3$$. The crest passes at 11, as it must. Some more values:

| t | 5 | 9 | 11 | 14 | 17 | 23 |
| --- | --- | --- | --- | --- | --- | --- |
| $$t - 5$$, the question that is put to A | 0 | 4 | 6 | 9 | 12 | 18 |
| $$C(t) = A(t - 5)$$ | 0 | 2 | 3 | 2 | 1 | 0 |

Every point of the graph has moved 5 to the right: the point $$(x, y)$$ goes to $$(x + 5, y)$$.

In general, the graph of $$y = f(x - h)$$ is the graph of f moved **right by h**. And $$f(x + 3)$$ is $$f(x - (-3))$$: a move 3 to the left.

A minus that moves to the right looks backwards. Here are two ways to see that it is not.

- **The new function looks back.** To know its value now, it asks what f was h ago. A function that always reports old news trails behind by h. On a time axis, behind means later, and later is to the right.
- **Ask where a key point goes.** The crest of f sits where the input of f is 6. In $$f(x - 5)$$ the input of f is $$x - 5$$, and that is 6 when $$x = 11$$.

The second way is the method for everything that happens inside the brackets: **set the inside equal to the old input, and solve for x.**

### Step 3: Taller and flatter: a·f(x)

The valley at B is wider, and the water rises 0.6 times as far. Forget the delay for a moment:

$$0.6 \cdot A(t)$$

Every output is multiplied by 0.6. Every point keeps its place and changes its height: $$(x, y)$$ goes to $$(x, 0.6\,y)$$. The graph is squeezed towards the horizontal axis.

In general, the graph of $$y = a \cdot f(x)$$ has every height multiplied by a.

| a | What happens |
| --- | --- |
| greater than 1 | taller: stretched away from the x-axis |
| between 0 and 1 | flatter: squeezed towards the x-axis |
| −1 | every height changes its sign: the graph is **mirrored in the x-axis** |
| another negative number | mirrored, and stretched or squeezed |

A change of unit in the output is such a move: the same wave in centimetres is $$100 \cdot A(t)$$.

What it keeps: the zeros, because a times 0 is 0, and the places of the peaks. What it changes: every other height. With a negative a, peaks turn into valleys.

### Step 4: Narrower and wider: f(bx)

One move is left. Suppose that in a steeper valley the same wave passes in half the time: everything happens twice as fast. At the time t that gauge shows what A showed at the time 2t:

$$D(t) = A(2t)$$

Where is the crest? Set the inside equal to the old input: $$2t = 6$$ gives $$t = 3$$. Every point keeps its height and halves its distance from the vertical axis: $$(x, y)$$ goes to $$\left(\frac{x}{2}, y\right)$$. The graph is squeezed to half its width.

In general, the graph of $$y = f(bx)$$ has every x-position **divided by b**.

| b | What happens |
| --- | --- |
| greater than 1 | narrower: squeezed towards the y-axis |
| between 0 and 1 | wider: stretched away from the y-axis |
| −1 | every x-position changes its sign: the graph is **mirrored in the y-axis** |

A change of unit in the input is such a move. With the time in minutes, m, the wave is $$A\!\left(\frac{m}{60}\right)$$: sixty times as wide, because an hour is sixty minutes wide.

What it keeps: all the heights, and the y-intercept, because b times 0 is 0. What it changes: every other place.

{% include figure.html name="moves-four" caption="The four moves, each applied to the wave A (dashed). The arrow follows the crest (6, 3)." %}

### Step 5: One rule for all four

| Formula | The change is | Each point $$(x, y)$$ goes to | In words |
| --- | --- | --- | --- |
| $$f(x) + k$$ | outside | $$(x,\ y + k)$$ | up by k |
| $$a \cdot f(x)$$ | outside | $$(x,\ a\,y)$$ | heights times a |
| $$f(x - h)$$ | inside | $$(x + h,\ y)$$ | right by h |
| $$f(bx)$$ | inside | $$\left(\frac{x}{b},\ y\right)$$ | widths divided by b |

**Outside** changes act on the output, after f has done its work. They do to the graph exactly what they say: plus k adds k to every height.

**Inside** changes act on the input, before f does its work. To the graph they do the *opposite* of what they say: minus h moves to the right, and times b divides the widths.

The reason is the one of Step 2. An outside change alters the answer of f. An inside change alters the question that f is asked. To get an old answer back, the new x has to undo the change: if the inside takes 5 away, x has to bring 5 more.

{% include viz.html type="function-plot" family="transform" caption="Move one slider at a time. Before each move, say where the peak (2, 3) will go, and then look. The two inside sliders are the ones that surprise." %}

### Step 6: Several moves at once: follow the key points

Now town B can have its answer. The wave arrives 5 hours later and 0.6 times as high:

$$B(t) = 0.6 \cdot A(t - 5)$$

Do not try to imagine the whole graph moving. Take the key points of A, and move each one: the place by the inside rule, and the height by the outside rule.

| Point of A | $$(0, 0)$$ | $$(4, 2)$$ | $$(6, 3)$$ | $$(9, 2)$$ | $$(12, 1)$$ | $$(18, 0)$$ |
| --- | --- | --- | --- | --- | --- | --- |
| New place: solve $$t - 5 = \text{old place}$$ | 5 | 9 | 11 | 14 | 17 | 23 |
| New height: 0.6 times the old one | 0 | 1.2 | 1.8 | 1.2 | 0.6 | 0 |

{% include figure.html name="moves-town" caption="The wave at A (dashed) and the wave at B. The quay of B is under water while the curve is above 1.2 m." %}

The crest reaches B at 11 o'clock and is 1.8 m high. The water stands above 1.2 m between 9 and 14 o'clock. The quay will be flooded from 9 in the morning until 2 in the afternoon, for 5 hours. The town can know each of the two times five hours ahead: the gauge at A rises through 2 m at 4 o'clock, and falls through 2 m at 9.

The same answer comes out of the formula alone, without a new graph:

$$\begin{aligned} & B(t) > 1.2 \\[4pt] \iff \ & 0.6 \cdot A(t - 5) > 1.2 \\[4pt] \iff \ & A(t - 5) > 2 \\[4pt] \iff \ & 4 < t - 5 < 9 \\[4pt] \iff \ & 9 < t < 14 \end{aligned}$$

The third step reads the graph of A: it is above 2 between 4 and 9 o'clock.

All four moves together have the form

$$y = a \cdot f\big(b\,(x - h)\big) + k$$

and a point $$(p, q)$$ of the graph of f goes to the point with

$$\begin{aligned} &\text{new } x: \ \text{solve } b\,(x - h) = p, \\[4pt] &\quad \text{ so } \ x = \frac{p}{b} + h \\[4pt] &\text{new } y: \ a\,q + k \end{aligned}$$

Inside: first divide by b, then add h. Outside: first multiply by a, then add k. You do not have to remember these orders if you compute the points like this.

One trap deserves its name already here. $$f(2x - 6)$$ does not have the form $$f(b\,(x - h))$$, and it is not a shift by 6. Factor first: $$f(2x - 6) = f(2\,(x - 3))$$. The shift is 3. Or solve directly: $$2x - 6 = p$$ gives $$x = \frac{p}{2} + 3$$. Example 3 walks into this trap.

### Step 7: Six shapes, and formulas read as moves

The four moves pay off because a handful of basic graphs are enough to start from.

{% include figure.html name="moves-gallery" caption="Six graphs to know by heart, with the points to follow. On each grid one step is 1." %}

Every formula that is built from one of them by the four moves can now be sketched without a table of values. Take

$$y = -2\sqrt{x + 3} + 1$$

The base shape is $$\sqrt{x}$$, with the key points $$(0, 0)$$, $$(1, 1)$$ and $$(4, 2)$$.

- *Inside:* $$x + 3$$. Solve $$x + 3 = p$$: the new place is $$p - 3$$. Three to the left.
- *Outside:* times −2, then plus 1. Twice as tall, mirrored in the x-axis, then up by 1.

| Point of $$\sqrt{x}$$ | $$(0, 0)$$ | $$(1, 1)$$ | $$(4, 2)$$ |
| --- | --- | --- | --- |
| New point | $$(-3, 1)$$ | $$(-2, -1)$$ | $$(1, -3)$$ |

{% include figure.html name="moves-root" caption="Three key points of the square root, and where the formula sends them." %}

The domain and the range move with the graph. The root needs $$x + 3 \ge 0$$, so the domain is $$[-3, \infty)$$. The outputs of $$\sqrt{x}$$ are at least 0. Times −2 makes them at most 0, and plus 1 makes them at most 1: the range is $$(-\infty, 1]$$.

You have met this before. The vertex form of a quadratic in [lesson 1.8](/math/algebra-refresher/quadratics/), $$y = a\,(x - h)^2 + k$$, is the graph of $$x^2$$ with its turning point moved from $$(0, 0)$$ to $$(h, k)$$. It was the first three moves of this lesson all along.

### Step 8: Mirror images: even and odd functions

Step 3 and Step 4 each contained a mirror: $$-f(x)$$ mirrors the graph in the x-axis, and $$f(-x)$$ mirrors it in the y-axis. Some graphs are their own mirror image, and these have names.

- f is **even** if $$f(-x) = f(x)$$ for every x in its domain. The graph is its own mirror image in the y-axis. Examples: $$x^2$$, $$\lvert x \rvert$$, $$x^4 - 3x^2$$.
- f is **odd** if $$f(-x) = -f(x)$$ for every x in its domain. The graph looks the same after half a turn about the origin: with every point $$(x, y)$$ it contains $$(-x, -y)$$. Examples: $$x$$, $$x^3$$, $$\frac{1}{x}$$.

{% include figure.html name="moves-even-odd" caption="An even function and an odd function. Left: the mirror partner of a point lies at the same height. Right: the partner lies on the opposite side of the origin." %}

The test is algebra: replace x by $$-x$$ everywhere, in brackets, and simplify.

$$
\begin{aligned}
f(x) = x^4 - 3x^2: \quad f(-x) &= (-x)^4 - 3\,(-x)^2 \\
&= x^4 - 3x^2 = f(x) &&\text{even} \\[6pt]
f(x) = x^3 + x: \quad f(-x) &= (-x)^3 + (-x) \\
&= -x^3 - x = -f(x) &&\text{odd} \\[6pt]
f(x) = x^2 + x: \quad f(-x) &= x^2 - x &&\text{neither}
\end{aligned}
$$

The last one is neither $$f(x)$$ nor $$-f(x)$$. Most functions are neither even nor odd. The names come from the powers: an even power of x is an even function, and an odd power is an odd function.

Symmetry halves the work. If you know an even or an odd function for $$x \ge 0$$, you know it everywhere. It will also make whole calculations vanish in later stages: the sine is odd and the cosine is even, and half of the terms of many long formulas disappear for that reason alone.

## Why it works

**Claim.** The graph of $$g(x) = f(x - h)$$ is the graph of f, moved h to the right.

**Proof.** A point $$(p, q)$$ lies on the graph of f exactly when $$q = f(p)$$.

Take such a point. Then $$g(p + h) = f\big((p + h) - h\big) = f(p) = q$$. So the point $$(p + h, q)$$ lies on the graph of g: it is the old point, moved h to the right.

Conversely, take any point $$(x, y)$$ on the graph of g. Then $$y = g(x) = f(x - h)$$, so $$(x - h, y)$$ lies on the graph of f, and $$(x, y)$$ is that point moved h to the right.

So the graph of g consists of exactly the points of the graph of f, each moved h to the right. ∎

Nothing in the argument depended on the inside being a subtraction. Let the inside be any expression $$u(x)$$, and $$g(x) = f(u(x))$$. The point $$(x, y)$$ lies on the graph of g exactly when $$(u(x), y)$$ lies on the graph of f. So an old point $$(p, q)$$ reappears above the x that solves

$$u(x) = p$$

Solving that equation means undoing u. That is the whole secret of the backwards moves: **the graph is moved by the undoing of the inside change, and not by the change itself.** Undoing "minus h" is "plus h". Undoing "times b" is "divide by b". Undoing "times 2, then minus 6" is "plus 6, then divide by 2".

For an outside change there is nothing to undo. With $$g(x) = a \cdot f(x) + k$$, the point $$(p, q)$$ goes straight to $$(p,\ a\,q + k)$$.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Outside changes the answer. Inside changes the question. For any formula, take one key point of the old graph and ask: which x makes the inside equal to the old input? That x, together with the outside applied to the old output, is the new point. If one key point lands where it should, the formula is right.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: A graph from four points

The dashed graph in the figure is a function f. It consists of straight pieces through $$(-2, 0)$$, $$(0, 2)$$, $$(2, 1)$$ and $$(4, -1)$$. Sketch $$g(x) = -2\,f(x + 1) + 3$$. Give the domain and the range of g, and its largest and smallest value with their places.

**Asked.** The graph of g, its domain and range, its maximum and minimum.

**Plan.** Move the four key points. Inside: solve $$x + 1 = p$$, so the new place is $$p - 1$$. Outside: the new height is $$-2q + 3$$.

**Work.**

| Point $$(p, q)$$ of f | $$(-2, 0)$$ | $$(0, 2)$$ | $$(2, 1)$$ | $$(4, -1)$$ |
| --- | --- | --- | --- | --- |
| New place $$p - 1$$ | −3 | −1 | 1 | 3 |
| New height $$-2q + 3$$ | 3 | −1 | 1 | 5 |

The four moves turn straight pieces into straight pieces, so join the four new points by straight lines.

{% include figure.html name="moves-example" caption="The function f (dashed) and g(x) = −2f(x + 1) + 3." %}

*Domain.* f lives on $$[-2, 4]$$. Every place moves 1 to the left, so g lives on $$[-3, 3]$$.

*Range.* The outputs of f fill $$[-1, 2]$$. The smallest, −1, goes to $$-2\,(-1) + 3 = 5$$. The largest, 2, goes to $$-2 \cdot 2 + 3 = -1$$. The range of g is $$[-1, 5]$$.

*Largest and smallest.* g has its maximum 5 at $$x = 3$$. It comes from the *minimum* of f. And g has its minimum −1 at $$x = -1$$, which comes from the *maximum* of f. The negative factor has turned the graph upside down, and highest and lowest have changed roles.

**Close.** *Check a point that was not used.* Halfway between $$(0, 2)$$ and $$(2, 1)$$, the graph of f has the point $$(1, 1.5)$$. So $$g(0) = -2\,f(0 + 1) + 3 = -2 \times 1.5 + 3 = 0$$. In the sketch, the piece of g from $$(-1, -1)$$ to $$(1, 1)$$ passes through $$(0, 0)$$. It fits.

g goes through $$(-3, 3)$$, $$(-1, -1)$$, $$(1, 1)$$ and $$(3, 5)$$. Its domain is $$[-3, 3]$$ and its range is $$[-1, 5]$$. The maximum is 5 at $$x = 3$$, and the minimum is −1 at $$x = -1$$.

### Example 2: The same day in other units

[Lesson 3.2](/math/functions/reading-a-graph/) read a winter day off a graph: $$T(t)$$ in °C, with t in hours after midnight. Its maximum was 6 °C at $$t = 15$$, its minimum −5 °C at $$t = 6$$, and its zeros were at 9 and 21. A partner station wants the same day as a function F in degrees Fahrenheit, against the time m in *minutes* after midnight. Fahrenheit is 1.8 times Celsius, plus 32.

(a) Write $$F(m)$$ in terms of T. (b) What is the maximum of F, and where? When does F pass the freezing point, 32 °F? Does F have zeros? (c) The morning's average rate of change was 1.5 °C per hour. What is it in °F per minute?

**Asked.** A formula, the main features of the new graph, and one rate in new units.

**Plan.** A change of unit in the output is an outside change. A change of unit in the input is an inside change: at the minute m, the old function has to be asked about the hour that belongs to it.

<details class="check" markdown="1">
<summary>Your move: the formula of (a), and one test of it. Then open.</summary>

The minute m is the hour $$\frac{m}{60}$$. That goes inside. The conversion to Fahrenheit is done to the output:

$$F(m) = 1.8 \cdot T\!\left(\frac{m}{60}\right) + 32$$

*Test with noon.* Noon is the minute 720. $$F(720) = 1.8 \cdot T(12) + 32 = 1.8 \times 4 + 32 = 39.2$$. And 4 °C is indeed 39.2 °F.

The inside is $$\frac{m}{60}$$ and not $$60m$$, although "minutes are hours times 60". The inside must turn the new input into the old one.

</details>

<details class="check" markdown="1">
<summary>Your move: the features of (b). Then open.</summary>

A point $$(t, T)$$ of the old graph goes to $$(60\,t,\ 1.8\,T + 32)$$.

*Maximum.* $$(15, 6)$$ goes to $$(900,\ 42.8)$$. The maximum of F is 42.8 °F, at the minute 900.

*Freezing point.* $$F = 32$$ exactly when $$T = 0$$. The zeros of T, 9 and 21, go to the minutes 540 and 1,260.

*Zeros of F.* $$F(m) = 0$$ would need $$T = -\frac{32}{1.8} \approx -17.8$$ °C. The day's minimum was −5 °C, which is $$1.8 \times (-5) + 32 = 23$$ °F. So F never falls below 23, and it has no zeros.

The zeros of T did not survive. The factor 1.8 alone would have kept them. The "+32" moved them away. Zero degrees Fahrenheit is simply another temperature than zero degrees Celsius.

</details>

<details class="check" markdown="1">
<summary>Your move: the rate of (c). Then open.</summary>

The morning went from $$(6, -5)$$ to $$(12, 4)$$. In the new units these points are $$(360,\ 23)$$ and $$(720,\ 39.2)$$.

$$\frac{39.2 - 23}{720 - 360} = \frac{16.2}{360} = 0.045 \text{ °F per minute}$$

Compare with the old rate: $$1.5 \times 1.8 \div 60 = 0.045$$. The rate is multiplied by the outside factor 1.8 and by the inside factor $$\frac{1}{60}$$. The "+32" has no effect on it, because a shift changes both ends by the same amount.

</details>

**Close.** *Units:* degrees Fahrenheit over minutes. *Size:* 0.045 °F per minute is 2.7 °F per hour, and 1.5 Celsius degrees are $$1.5 \times 1.8 = 2.7$$ Fahrenheit degrees. *The other key point:* the minimum $$(6, -5)$$ goes to $$(360, 23)$$, which is the 23 °F used above.

$$F(m) = 1.8 \cdot T\!\left(\frac{m}{60}\right) + 32$$. Its maximum is 42.8 °F at the minute 900. It passes 32 °F at the minutes 540 and 1,260, and it has no zeros. The morning warms at 0.045 °F per minute.

### Example 3: Twice as fast, six seconds in

A radio editor has a recorded clip of 60 seconds. Its signal at the second t of the recording is $$s(t)$$, for $$0 \le t \le 60$$. In a broadcast the clip is to begin at second 6 and to be played at double speed. Write the broadcast signal $$g(t)$$ in terms of s, and say during which seconds of the broadcast the clip is heard.

Here is the plan. Work it before you open the solution.

**Plan.** Build the formula from the two changes. Then test it with the one moment you are sure of: the first instant of the clip, $$s(0)$$, must be heard at second 6 of the broadcast.

<details class="check" markdown="1">
<summary>Solution</summary>

**The wrong turn.** "Double speed is $$2t$$. Starting 6 seconds later is minus 6. So $$g(t) = s(2t - 6)$$."

Test it. The beginning of the clip is $$s(0)$$. The inside is 0 when $$2t - 6 = 0$$, at $$t = 3$$. This formula starts the clip at second 3 of the broadcast, and not at second 6.

*How to notice:* test a key point. And look at the form: $$2t - 6 = 2\,(t - 3)$$. The shift in this formula is 3.

**Work**, in the order in which things happen. At the second t of the broadcast, the clip has been running for $$t - 6$$ seconds. At double speed, $$t - 6$$ seconds of playing get through $$2\,(t - 6)$$ seconds of the recording. So

$$g(t) = s\big(2\,(t - 6)\big) = s(2t - 12)$$

The clip is heard while the inside lies in the domain of s:

$$\begin{aligned} &0 \le 2\,(t - 6) \le 60 \ \iff 0 \le t - 6 \le 30 \\[4pt] &\quad \iff 6 \le t \le 36 \end{aligned}$$

{% include figure.html name="moves-clip" caption="The clip, the broadcast as planned, and the broadcast that the first formula would have produced." %}

**Check.** The start: $$g(6) = s(0)$$. The end: $$g(36) = s(60)$$. The length: 30 seconds, half of 60, as double speed demands. The middle of the clip, $$s(30)$$, is heard when $$2\,(t - 6) = 30$$, at $$t = 21$$, which is halfway between 6 and 36.

**Answer:** $$g(t) = s\big(2\,(t - 6)\big)$$. The clip is heard from second 6 to second 36 of the broadcast.

</details>

Two inside changes do not commute. "Start 6 later, at double speed" and "at double speed, shifted by 6 on the recording" are different broadcasts. Whenever an inside has both a factor and a shift, factor it into the form $$b\,(x - h)$$, or test a key point, before you say what the shift is.

## What people get wrong

- **"$$f(x + 3)$$ moves the graph to the right."** It moves it to the left. *How to notice:* find the x that makes the inside 0. Here it is −3, so the point that used to sit above 0 now sits above −3.
- **"$$f(2x)$$ is twice as wide."** It is half as wide. *How to notice:* ask which x makes $$2x$$ equal to the place of an old peak.
- **"$$f(2x - 6)$$ is a shift by 6."** The shift is 3. *How to notice:* factor the inside into $$2\,(x - 3)$$, or solve "inside = old input" for one point.
- **"$$2 f(x)$$ and $$f(2x)$$ are the same thing."** One changes heights and the other changes widths. *How to notice:* try $$f(x) = x^2$$ at $$x = 1$$: the first gives 2, and the second gives 4.
- **Doing the outside moves in the wrong order.** $$2 f(x) + 3$$ and $$2\,(f(x) + 3)$$ differ by 3. *How to notice:* follow the order of operations of the formula: what happens to the output first?
- **Taking $$-f(x)$$ and $$f(-x)$$ for the same mirror.** *How to notice:* send the point $$(2, 3)$$ through each. One gives $$(2, -3)$$, and the other gives $$(-2, 3)$$.
- **Forgetting that the domain moves too.** *How to notice:* put the inside into the inequality of the old domain, as Example 3 did.
- **Expecting zeros to survive a shift up or down.** Only a factor outside keeps the zeros. *How to notice:* a zero is a height of 0, and "plus k" changes every height.
- **"$$x^2 + x$$ is even, because it has an $$x^2$$."** *How to notice:* test the whole formula with one number. $$f(1) = 2$$ and $$f(-1) = 0$$.

## Your turn

Thirteen problems. Whenever you are unsure which way a move goes, follow one point.

### Warm-up

**1.** The point $$(4, -2)$$ lies on the graph of f. Name one point that must lie on the graph of (a) $$f(x) + 5$$ (b) $$f(x - 3)$$ (c) $$3 f(x)$$ (d) $$f(2x)$$ (e) $$-f(x)$$ (f) $$f(-x)$$ (g) $$2 f(x + 1) - 4$$ (h) $$f(2x - 6)$$.

<details class="check" markdown="1">
<summary>Solution</summary>

New place: solve "inside = 4". New height: apply the outside to −2.

| | Inside = 4 gives | Outside gives | New point |
| --- | --- | --- | --- |
| (a) | $$x = 4$$ | $$-2 + 5 = 3$$ | $$(4, 3)$$ |
| (b) | $$x - 3 = 4$$, so $$x = 7$$ | −2 | $$(7, -2)$$ |
| (c) | $$x = 4$$ | $$3 \times (-2) = -6$$ | $$(4, -6)$$ |
| (d) | $$2x = 4$$, so $$x = 2$$ | −2 | $$(2, -2)$$ |
| (e) | $$x = 4$$ | 2 | $$(4, 2)$$ |
| (f) | $$-x = 4$$, so $$x = -4$$ | −2 | $$(-4, -2)$$ |
| (g) | $$x + 1 = 4$$, so $$x = 3$$ | $$2 \times (-2) - 4 = -8$$ | $$(3, -8)$$ |
| (h) | $$2x - 6 = 4$$, so $$x = 5$$ | −2 | $$(5, -2)$$ |

**Check.** Put each new x back into the formula. For (h): $$f(2 \times 5 - 6) = f(4) = -2$$. For (g): $$2\,f(3 + 1) - 4 = 2 \times (-2) - 4 = -8$$.

**Answer:** (a) $$(4, 3)$$ (b) $$(7, -2)$$ (c) $$(4, -6)$$ (d) $$(2, -2)$$ (e) $$(4, 2)$$ (f) $$(-4, -2)$$ (g) $$(3, -8)$$ (h) $$(5, -2)$$

</details>

**2.** Each formula is one of the six basic shapes, moved. Name the shape and the moves, and say where the given point of the basic shape ends up. (a) $$y = (x - 4)^2 + 1$$, the point $$(0, 0)$$ (b) $$y = \lvert x + 2 \rvert - 3$$, the point $$(0, 0)$$ (c) $$y = -\sqrt{x}$$, the point $$(1, 1)$$ (d) $$y = \dfrac{1}{x - 1} + 2$$, the point $$(1, 1)$$ (e) $$y = (2x)^3$$, the point $$(1, 1)$$ (f) $$y = \sqrt{-x}$$, the point $$(1, 1)$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$x^2$$, moved 4 to the right and 1 up. The turning point $$(0, 0)$$ goes to $$(4, 1)$$.

(b) $$\lvert x \rvert$$, moved 2 to the left and 3 down. The corner goes to $$(-2, -3)$$.

(c) $$\sqrt{x}$$, mirrored in the x-axis. $$(1, 1)$$ goes to $$(1, -1)$$. The starting point $$(0, 0)$$ stays.

(d) $$\frac{1}{x}$$, moved 1 to the right and 2 up. $$(1, 1)$$ goes to $$(2, 3)$$. The break of the curve moves from $$x = 0$$ to $$x = 1$$.

(e) $$x^3$$, squeezed to half its width. $$(1, 1)$$ goes to $$\left(\frac{1}{2}, 1\right)$$.

(f) $$\sqrt{x}$$, mirrored in the y-axis. $$(1, 1)$$ goes to $$(-1, 1)$$. The domain is now $$x \le 0$$.

**Check.** Put the new point into the formula. (d): $$\frac{1}{2 - 1} + 2 = 3$$. (e): $$\left(2 \times \frac{1}{2}\right)^3 = 1$$. (f): $$\sqrt{-(-1)} = 1$$.

A second look at (e): $$(2x)^3 = 8x^3$$. So the same graph is also $$x^3$$ with every height multiplied by 8. For a power of x, a squeeze sideways and a stretch upward cannot be told apart.

**Answer:** (a) $$(4, 1)$$ (b) $$(-2, -3)$$ (c) $$(1, -1)$$ (d) $$(2, 3)$$ (e) $$\left(\frac{1}{2}, 1\right)$$ (f) $$(-1, 1)$$

</details>

**3.** Write the formula. (a) The graph of $$x^2$$, moved 5 to the left and 2 down. (b) The graph of $$\sqrt{x}$$, mirrored in the y-axis and then moved 1 up. (c) The graph of $$\lvert x \rvert$$, stretched to 3 times its height and then moved 6 down. (d) The graph of $$\lvert x \rvert$$, moved 6 down and then stretched to 3 times its height. (e) The graph of $$\frac{1}{x}$$, squeezed to half its width and then moved 3 to the right.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Left by 5 is $$x + 5$$ inside: $$y = (x + 5)^2 - 2$$

(b) $$y = \sqrt{-x} + 1$$

(c) First times 3, then minus 6: $$y = 3\lvert x \rvert - 6$$

(d) First minus 6, then times 3, and the factor reaches the 6 as well: $$y = 3\,(\lvert x \rvert - 6) = 3\lvert x \rvert - 18$$

(e) Half the width is $$2x$$ inside: $$\frac{1}{2x}$$. Then 3 to the right replaces x by $$x - 3$$: $$y = \dfrac{1}{2\,(x - 3)}$$

**Check.** Follow the corner $$(0, 0)$$ of $$\lvert x \rvert$$. In (c): times 3 leaves it at height 0, and minus 6 puts it at −6. The formula gives $$3 \times 0 - 6 = -6$$. In (d): minus 6 puts it at −6, and times 3 at −18. The formula gives −18. For (e), the point $$(1, 1)$$ goes to $$\left(\frac{1}{2}, 1\right)$$ and then to $$(3.5, 1)$$, and $$\frac{1}{2\,(3.5 - 3)} = 1$$.

**Answer:** (a) $$(x + 5)^2 - 2$$ (b) $$\sqrt{-x} + 1$$ (c) $$3\lvert x \rvert - 6$$ (d) $$3\lvert x \rvert - 18$$ (e) $$\dfrac{1}{2(x - 3)}$$. In (c) and (d) the same two moves in different orders give different graphs.

</details>

**4.** The figure shows a function f.

{% include figure.html name="moves-practice" caption="The graph of f for problem 4: straight pieces through five points." %}

Give the five key points of each graph: (a) $$f(x) - 2$$ (b) $$f(x + 3)$$ (c) $$-f(x)$$ (d) $$f\!\left(\frac{x}{2}\right)$$ (e) $$\frac{1}{2} f(x - 1) + 1$$. For (d) and (e), give the domain and the range as well.

<details class="check" markdown="1">
<summary>Solution</summary>

The key points of f are $$(-4, 0)$$, $$(-2, 3)$$, $$(0, 1)$$, $$(2, 2)$$ and $$(4, -2)$$. Its domain is $$[-4, 4]$$ and its range is $$[-2, 3]$$.

| | Rule for a point $$(p, q)$$ | The five points |
| --- | --- | --- |
| (a) | $$(p,\ q - 2)$$ | $$(-4, -2)$$, $$(-2, 1)$$, $$(0, -1)$$, $$(2, 0)$$, $$(4, -4)$$ |
| (b) | $$(p - 3,\ q)$$ | $$(-7, 0)$$, $$(-5, 3)$$, $$(-3, 1)$$, $$(-1, 2)$$, $$(1, -2)$$ |
| (c) | $$(p,\ -q)$$ | $$(-4, 0)$$, $$(-2, -3)$$, $$(0, -1)$$, $$(2, -2)$$, $$(4, 2)$$ |
| (d) | $$(2p,\ q)$$ | $$(-8, 0)$$, $$(-4, 3)$$, $$(0, 1)$$, $$(4, 2)$$, $$(8, -2)$$ |
| (e) | $$\left(p + 1,\ \frac{q}{2} + 1\right)$$ | $$(-3, 1)$$, $$(-1, 2.5)$$, $$(1, 1.5)$$, $$(3, 2)$$, $$(5, 0)$$ |

(d) Domain $$[-8, 8]$$, range $$[-2, 3]$$. The widths double, and the heights stay.

(e) Domain $$[-3, 5]$$. The range: the lowest output −2 goes to $$\frac{-2}{2} + 1 = 0$$, and the highest, 3, goes to 2.5. So the range is $$[0, 2.5]$$.

**Check.** (d) at the new point $$(4, 2)$$: $$f\!\left(\frac{4}{2}\right) = f(2) = 2$$. (e) at $$(5, 0)$$: $$\frac{1}{2} f(5 - 1) + 1 = \frac{1}{2} \times (-2) + 1 = 0$$.

**Answer:** see the table. (d) domain $$[-8, 8]$$, range $$[-2, 3]$$. (e) domain $$[-3, 5]$$, range $$[0, 2.5]$$

</details>

**5.** Even, odd, or neither? (a) $$x^4 - 3x^2$$ (b) $$x^3 + x$$ (c) $$x^2 + x$$ (d) $$\lvert x \rvert$$ (e) $$\dfrac{1}{x^2}$$ (f) $$2x + 1$$ (g) $$x\,\lvert x \rvert$$ (h) the constant function 5

<details class="check" markdown="1">
<summary>Solution</summary>

Replace x by $$-x$$ and compare with the original.

(a) $$(-x)^4 - 3\,(-x)^2 = x^4 - 3x^2$$: the same. Even.

(b) $$(-x)^3 + (-x) = -(x^3 + x)$$: the opposite. Odd.

(c) $$x^2 - x$$: neither the same nor the opposite. Neither.

(d) $$\lvert -x \rvert = \lvert x \rvert$$. Even.

(e) $$\dfrac{1}{(-x)^2} = \dfrac{1}{x^2}$$. Even.

(f) $$-2x + 1$$. The opposite of $$2x + 1$$ would be $$-2x - 1$$. Neither.

(g) $$(-x)\,\lvert -x \rvert = -x\,\lvert x \rvert$$: the opposite. Odd.

(h) 5 is 5 whatever goes in. Even.

**Check.** One number each, $$x = 2$$ against $$x = -2$$. (c): 6 against 2. (f): 5 against −3. (g): 4 against −4, which fits "odd".

**Answer:** even: (a), (d), (e), (h). Odd: (b), (g). Neither: (c), (f)

</details>

### In the wild

**6.** A common approximation for the speed of sound in air is $$v(c) = 331 + 0.6\,c$$ metres per second, where c is the temperature in °C. A Fahrenheit temperature F belongs to the Celsius temperature $$c = \dfrac{F - 32}{1.8}$$. (a) Write the speed of sound as a function w of the Fahrenheit temperature, and simplify. (b) Check it at 32 °F and at 68 °F, which is 20 °C. (c) A colleague writes $$w(F) = v(1.8F + 32)$$. What went wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The function v wants a Celsius temperature. From the new input F, the inside has to produce the old input:

$$\begin{aligned} w(F) &= v\!\left(\frac{F - 32}{1.8}\right) \\[4pt] &= 331 + 0.6 \cdot \frac{F - 32}{1.8} \\[4pt] &= 331 + \frac{F - 32}{3} \end{aligned}$$

(b) $$w(32) = 331 + 0 = 331$$, and that is $$v(0)$$. $$w(68) = 331 + \frac{36}{3} = 343$$, and $$v(20) = 331 + 12 = 343$$.

(c) The colleague converted in the wrong direction. $$1.8F + 32$$ turns a Celsius number into a Fahrenheit number. The inside has to do the opposite: take the new unit and hand the old one to v. The test shows it at once: $$v(1.8 \times 32 + 32) = v(89.6) \approx 385$$ metres per second, for air at the freezing point.

**Check.** The slope of w is $$\frac{1}{3}$$ metres per second for each Fahrenheit degree. A Fahrenheit degree is $$\frac{1}{1.8}$$ of a Celsius degree, and $$0.6 \div 1.8 = \frac{1}{3}$$.

**Answer:** (a) $$w(F) = 331 + \dfrac{F - 32}{3}$$, (b) 331 and 343 metres per second, as for 0 °C and 20 °C, (c) the inside must convert Fahrenheit to Celsius, and the colleague's inside converts Celsius to Fahrenheit

</details>

**7.** A museum opens at 9:00. On an ordinary day, the number of visitors inside is $$W(t)$$, where t is the time in hours since the opening, for $$0 \le t \le 8$$. The largest number, 240, is reached at $$t = 3$$. (a) Write the number of visitors as a function V of the clock time c, in hours. Give its domain, and its maximum with its place. (b) On Sundays the museum opens at 10:30, the day runs in the same way after the opening, and at every stage there are 25% more visitors. Write the Sunday function $$S(c)$$, with its domain and its maximum.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At the clock time c the museum has been open for $$c - 9$$ hours:

$$V(c) = W(c - 9)$$

Domain: $$0 \le c - 9 \le 8$$, so $$9 \le c \le 17$$. The maximum 240 is reached when $$c - 9 = 3$$, at $$c = 12$$: at noon.

(b) On Sunday the museum has been open for $$c - 10.5$$ hours, and every output is multiplied by 1.25:

$$S(c) = 1.25 \cdot W(c - 10.5)$$

Domain: $$0 \le c - 10.5 \le 8$$, so $$10.5 \le c \le 18.5$$: from 10:30 to 18:30. The maximum is $$1.25 \times 240 = 300$$ visitors, when $$c - 10.5 = 3$$, at $$c = 13.5$$: at half past one.

**Check.** The opening moment: $$V(9) = W(0)$$ and $$S(10.5) = 1.25 \cdot W(0)$$. Both ask W about the moment of opening, as they should. The Sunday peak lies an hour and a half after the weekday peak, the same delay as the opening.

**Answer:** (a) $$V(c) = W(c - 9)$$ on $$[9, 17]$$, maximum 240 at $$c = 12$$, (b) $$S(c) = 1.25 \cdot W(c - 10.5)$$ on $$[10.5, 18.5]$$, maximum 300 at $$c = 13.5$$

</details>

**8.** A curve $$h(x)$$ shows how many students got the score x in an exam. It has its peak at $$x = 62$$, and it has dropped to half of its peak height at $$x = 54$$ and at $$x = 70$$. A teacher replaces each score x by $$z = \dfrac{x - 62}{8}$$: the distance from the centre, counted in half-widths. Over the z-axis the same curve is $$g(z) = h(8z + 62)$$. (a) Where is the peak of g, and where has g dropped to half of its peak height? (b) Describe how the graph of h has to be moved to give the graph of g. (c) A student scored 78. What is her z, and what does it say?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Set the inside equal to the old places.

$$\begin{aligned} 8z + 62 &= 62 \Rightarrow z = 0 \\[4pt] 8z + 62 &= 54 \Rightarrow z = -1 \\[4pt] 8z + 62 &= 70 \Rightarrow z = 1 \end{aligned}$$

The peak is at 0, and the half-height points are at −1 and 1.

(b) Each old place p goes to $$z = \frac{p - 62}{8}$$: first 62 to the left, then all the widths divided by 8. The heights do not change. Factored, the inside is $$8\,(z + 7.75)$$, which says the same thing in the other order: widths divided by 8, then 7.75 to the left.

(c) $$z = \frac{78 - 62}{8} = 2$$. Her score lies two of the curve's half-widths above its centre.

**Check.** Both descriptions in (b) must send 70 to 1. The first: $$70 - 62 = 8$$, then $$8 \div 8 = 1$$. The second: $$70 \div 8 = 8.75$$, then $$8.75 - 7.75 = 1$$.

**Answer:** (a) the peak at $$z = 0$$, half height at $$z = -1$$ and $$z = 1$$, (b) 62 to the left, then squeezed to an eighth of the width, (c) $$z = 2$$. This change of scale moves the centre of any such curve to 0 and its half-width to 1, so that curves of different exams can be laid on top of each other. The *standard score* of statistics is built in the same way, with another measure of the width in the bottom. You meet it in the paper below

</details>

**9.** The point $$(4, 5)$$ lies on the graph of f. A student describes $$f(2x - 6)$$ like this: "The graph is squeezed to half its width, and then moved 6 to the right. So the point goes to $$(2, 5)$$ and then to $$(8, 5)$$." Find the mistake, give the right point, and give two correct descriptions of the moves.

<details class="check" markdown="1">
<summary>Solution</summary>

**Test.** At $$x = 8$$ the formula asks for $$f(2 \times 8 - 6) = f(10)$$, and not for $$f(4)$$. So $$(8, 5)$$ is not the point.

**The right point.** Solve $$2x - 6 = 4$$: $$x = 5$$. The point is $$(5, 5)$$.

**The mistake.** The student read the 6 as the shift without factoring. $$2x - 6 = 2\,(x - 3)$$, so after the squeeze the shift is 3.

**Two correct descriptions.** Undo the inside, "times 2, then minus 6", in either of two ways.

- Squeeze to half the width, then move 3 to the right: $$(4, 5) \to (2, 5) \to (5, 5)$$.
- Move 6 to the right, then squeeze to half the width: $$(4, 5) \to (10, 5) \to (5, 5)$$.

**Check.** $$f(2 \times 5 - 6) = f(4) = 5$$.

**Answer:** the point is $$(5, 5)$$. Either squeeze first and then shift by 3, or shift by 6 first and then squeeze. The student took the shift of the second recipe and the order of the first

</details>

**10.** Complete the square, and read each parabola as $$x^2$$ moved. Give the moves, the turning point and, for (a), the zeros. (a) $$y = x^2 - 6x + 5$$ (b) $$y = -2x^2 + 8x - 3$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$x^2 - 6x + 5 = (x - 3)^2 - 9 + 5 = (x - 3)^2 - 4$$. The graph of $$x^2$$, moved 3 to the right and 4 down. Turning point $$(3, -4)$$.

The zeros move too. $$x^2 - 4$$ has the zeros −2 and 2, and the move to the right sends them to 1 and 5.

(b) Take out the −2 first:

$$\begin{aligned} -2x^2 + 8x - 3 &= -2\,(x^2 - 4x) - 3 \\[4pt] &= -2\,\big((x - 2)^2 - 4\big) - 3 \\[4pt] &= -2\,(x - 2)^2 + 5 \end{aligned}$$

The graph of $$x^2$$, with heights doubled, mirrored in the x-axis, moved 2 to the right and 5 up. Turning point $$(2, 5)$$, and it is the highest point, because the parabola opens downward.

**Check.** (a): the zeros 1 and 5 in the original: $$1 - 6 + 5 = 0$$ and $$25 - 30 + 5 = 0$$. (b): at $$x = 2$$ the original gives $$-8 + 16 - 3 = 5$$. And at $$x = 0$$ both forms give −3.

**Answer:** (a) $$(x - 3)^2 - 4$$: right 3, down 4, turning point $$(3, -4)$$, zeros 1 and 5. (b) $$-2\,(x - 2)^2 + 5$$: doubled and mirrored, right 2, up 5, turning point $$(2, 5)$$, a maximum

</details>

### Stretch

**11.** About a function f you know: its domain is $$[-3, 6]$$, its range is $$[-2, 5]$$, its zeros are −1 and 4, and its maximum 5 is reached at $$x = 2$$ only. For each of the following functions give the domain, the range, the zeros, and the maximum with its place. Write "cannot be decided" where the information does not reach. (a) $$f(x - 2)$$ (b) $$3 f(x)$$ (c) $$f(2x)$$ (d) $$-f(x)$$ (e) $$f(x) + 1$$

<details class="check" markdown="1">
<summary>Solution</summary>

| | Domain | Range | Zeros | Maximum, and where |
| --- | --- | --- | --- | --- |
| (a) $$f(x - 2)$$ | $$[-1, 8]$$ | $$[-2, 5]$$ | 1 and 6 | 5 at $$x = 4$$ |
| (b) $$3 f(x)$$ | $$[-3, 6]$$ | $$[-6, 15]$$ | −1 and 4 | 15 at $$x = 2$$ |
| (c) $$f(2x)$$ | $$[-1.5, 3]$$ | $$[-2, 5]$$ | −0.5 and 2 | 5 at $$x = 1$$ |
| (d) $$-f(x)$$ | $$[-3, 6]$$ | $$[-5, 2]$$ | −1 and 4 | 2, place cannot be decided |
| (e) $$f(x) + 1$$ | $$[-3, 6]$$ | $$[-1, 6]$$ | cannot be decided | 6 at $$x = 2$$ |

(d) The maximum of $$-f$$ is the opposite of the minimum of f, so it is 2. It is reached where f has its minimum, and nobody said where that is.

(e) The zeros of $$f(x) + 1$$ are the solutions of $$f(x) = -1$$. The value −1 is in the range, so there is at least one. Where, the information does not say.

**Check.** The rules of thumb from the lesson: inside changes leave the range alone, as in (a) and (c). Outside changes leave the domain alone, as in (b), (d) and (e). A factor outside keeps the zeros, as in (b) and (d). A shift up does not, as in (e).

**Answer:** see the table. Two entries cannot be decided: the place of the maximum of $$-f(x)$$, and the zeros of $$f(x) + 1$$

</details>

**12.** The average rate of change of f from p to q is r. (a) Show that $$f(x) + k$$ has the same rate r from p to q, and that $$a \cdot f(x)$$ has the rate $$a\,r$$. (b) Show that for $$b > 0$$ the function $$g(x) = f(bx)$$ has the rate $$b\,r$$ from $$\frac{p}{b}$$ to $$\frac{q}{b}$$. (c) A sprinter covers a stretch of track at an average of 9 metres per second. A slow-motion replay runs 4 times slower, on a screen on which 1 metre of track is 2 centimetres. At what rate does the runner's picture move over that stretch?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) For the shift the k cancels, and for the factor the a comes out in front:

$$\begin{aligned} \frac{(f(q) + k) - (f(p) + k)}{q - p} &= \frac{f(q) - f(p)}{q - p} = r \\[4pt] \frac{a\,f(q) - a\,f(p)}{q - p} &= a \cdot \frac{f(q) - f(p)}{q - p} = a\,r \end{aligned}$$

(b) At the new ends, g asks f about the old ends: $$g\!\left(\frac{q}{b}\right) = f(q)$$ and $$g\!\left(\frac{p}{b}\right) = f(p)$$. The interval has become shorter by the factor b:

$$\begin{aligned} \frac{g\!\left(\frac{q}{b}\right) - g\!\left(\frac{p}{b}\right)}{\frac{q}{b} - \frac{p}{b}} &= \frac{f(q) - f(p)}{\frac{q - p}{b}} \\[4pt] &= b \cdot \frac{f(q) - f(p)}{q - p} \\[4pt] &= b\,r \end{aligned}$$

(c) Let $$d(t)$$ be the sprinter's distance in metres after t seconds. On the screen, the position in centimetres at the replay time t is

$$P(t) = 2 \cdot d\!\left(\frac{t}{4}\right)$$

An outside factor 2 and an inside factor $$\frac{1}{4}$$. By (a) and (b) the rate is $$2 \times \frac{1}{4} \times 9 = 4.5$$ centimetres per second.

**Check.** Take one second of the real race. The runner covers 9 m, which is 18 cm on the screen, and the replay needs 4 seconds for it: $$18 \div 4 = 4.5$$ cm per second. It is also the 0.045 of Example 2, where the factors were 1.8 and $$\frac{1}{60}$$.

**Answer:** (a) and (b) see above, (c) 4.5 centimetres per second. A rate is multiplied by the outside factor and by the inside factor, and a shift on either side leaves it alone

</details>

**13.** Assume that all functions here are defined for all real numbers. (a) Prove: the sum of two even functions is even, and the product of two odd functions is even. (b) Prove: a function that is both even and odd is 0 everywhere. (c) For any function f, let $$E(x) = \dfrac{f(x) + f(-x)}{2}$$ and $$O(x) = \dfrac{f(x) - f(-x)}{2}$$. Show that E is even, that O is odd, and that $$E + O = f$$. Find E and O for $$f(x) = (x + 1)^3$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Let f and g be even, and $$s(x) = f(x) + g(x)$$. Then $$s(-x) = f(-x) + g(-x) = f(x) + g(x) = s(x)$$. So s is even.

Let f and g be odd, and $$m(x) = f(x)\,g(x)$$. Then $$m(-x) = f(-x)\,g(-x) = \big(-f(x)\big)\big(-g(x)\big) = f(x)\,g(x) = m(x)$$. So m is even: the two minus signs cancel.

(b) Let f be even and odd. For every x: $$f(-x) = f(x)$$ because f is even, and $$f(-x) = -f(x)$$ because f is odd. So $$f(x) = -f(x)$$, which gives $$2 f(x) = 0$$ and $$f(x) = 0$$.

(c) Replace x by $$-x$$. In E the two terms change places, and the sum stays: $$E(-x) = \frac{f(-x) + f(x)}{2} = E(x)$$. In O they change places, and the difference changes its sign: $$O(-x) = \frac{f(-x) - f(x)}{2} = -O(x)$$. Adding: $$E(x) + O(x) = \frac{2 f(x)}{2} = f(x)$$.

For $$f(x) = (x + 1)^3 = x^3 + 3x^2 + 3x + 1$$, the even powers make up E and the odd powers make up O:

$$E(x) = 3x^2 + 1 \qquad O(x) = x^3 + 3x$$

**Check.** With $$x = 2$$: $$f(2) = 27$$ and $$f(-2) = -1$$. So $$E(2) = \frac{27 - 1}{2} = 13$$, and $$3 \times 4 + 1 = 13$$. And $$O(2) = \frac{27 + 1}{2} = 14$$, and $$8 + 6 = 14$$.

**Answer:** (a), (b) see above, (c) $$E(x) = 3x^2 + 1$$ and $$O(x) = x^3 + 3x$$. Every function on the real numbers is an even function plus an odd one. And there is only one way to do it, which is what (b) is good for: if $$E + O = E_2 + O_2$$, then $$E - E_2 = O_2 - O$$. The left side is even and the right side is odd, so this function is both, and by (b) it is 0. So $$E_2 = E$$ and $$O_2 = O$$

</details>

## In a paper

> $$\hat{x}_i \leftarrow \frac{x_i - \mu_{\mathcal{B}}}{\sqrt{\sigma_{\mathcal{B}}^2 + \epsilon}}$$
>
> $$y_i \leftarrow \gamma\,\hat{x}_i + \beta \equiv \mathrm{BN}_{\gamma,\beta}(x_i)$$

Sergey Ioffe and Christian Szegedy, "Batch Normalization: Accelerating Deep Network Training by Reducing Internal Covariate Shift", 2015, the last two lines of Algorithm 1, in the paper's notation. The paper labels the first line "normalize" and the second "scale and shift". This step, or a close relative of it that takes the mean and the spread over another group of numbers, is built into most deep networks since.

Read the letters first, as [lesson 2.1](/math/reading-and-reasoning/reading-a-formula-aloud/) taught.

- **$$x_i$$** is one of the numbers in a batch, $$x_1, \dots, x_m$$. The arrow $$\leftarrow$$ means "is set to".
- **$$\mu_{\mathcal{B}}$$** is the mean of the batch, and **$$\sigma_{\mathcal{B}}^2$$** is the mean of the squared distances from that mean. Its square root $$\sigma_{\mathcal{B}}$$ measures how widely the batch is spread.
- **$$\epsilon$$** is a tiny positive constant. It keeps the bottom away from 0 if all the numbers of a batch happen to be equal. Leave it out when you work by hand.
- **$$\gamma$$** and **$$\beta$$** are two parameters that the network learns.
- **$$\equiv$$** says "which we call": the result is named $$\mathrm{BN}_{\gamma,\beta}(x_i)$$, a function of $$x_i$$ with two parameters in the subscript.

Now the moves. The first line subtracts the centre and divides by the spread. It is the move of problem 8, with $$\sigma_{\mathcal{B}}$$ in the place of the half-width, and in this form it is called the **standard score**. Whatever the batch looked like, afterwards its centre is 0 and its spread is 1. The second line multiplies by $$\gamma$$ and adds $$\beta$$: a new spread $$\gamma$$ and a new centre $$\beta$$.

Rebuild it with a batch of four numbers: 2, 4, 6, 8.

$$\begin{aligned} &\mu_{\mathcal{B}} = 5 \\[4pt] &\sigma_{\mathcal{B}}^2 = \frac{9 + 1 + 1 + 9}{4} = 5 \\[4pt] &\sigma_{\mathcal{B}} = \sqrt{5} \approx 2.236 \end{aligned}$$

| $$x_i$$ | 2 | 4 | 6 | 8 |
| --- | --- | --- | --- | --- |
| $$\hat{x}_i$$ | −1.342 | −0.447 | 0.447 | 1.342 |
| $$y_i$$ with $$\gamma = 2$$, $$\beta = 10$$ | 7.317 | 9.106 | 10.894 | 12.683 |

The results are centred at 10 and spread by 2, as ordered.

Put the two lines together, and for one batch the whole step is $$y = \frac{\gamma}{\sigma}\,(x - \mu) + \beta$$: a shift and a change of scale, exactly as from Celsius to Fahrenheit in Example 2. What makes it more than a change of units is that $$\mu$$ and $$\sigma$$ are measured on the data. In whatever scale the numbers arrive, they leave in the scale that the network has chosen.

## In code

Optional. Nothing later depends on it.

The point rule of Step 6 is one line of code.

```python
def moved(points, a=1, b=1, h=0, k=0):
    """Key points of y = a*f(b*(x - h)) + k, from key points (p, q) of y = f(x)."""
    return [(round(p / b + h, 6), round(a * q + k, 6)) for p, q in points]


WAVE = [(0, 0), (4, 2), (6, 3), (9, 2), (12, 1), (18, 0)]

if __name__ == "__main__":
    print(moved(WAVE, a=0.6, h=5))
    print(moved([(-2, 0), (0, 2), (2, 1), (4, -1)], a=-2, h=-1, k=3))
    print(moved([(4, 5)], b=2, h=3))
```

It prints the key points of the wave at town B, `[(5.0, 0.0), (9.0, 1.2), (11.0, 1.8), (14.0, 1.2), (17.0, 0.6), (23.0, 0.0)]`, then the four points of Example 1, `[(-3.0, 3), (-1.0, -1), (1.0, 1), (3.0, 5)]`, and then `[(5.0, 5)]`, the point of problem 9.

Task: write `standardise(xs)`, which turns a list of numbers into standard scores, and `batch_norm(xs, gamma, beta)`, which does the two lines of the paper without the $$\epsilon$$. Check that the batch 2, 4, 6, 8 with $$\gamma = 2$$ and $$\beta = 10$$ comes out with the mean 10 and the spread 2.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
import math


def mean(xs):
    return sum(xs) / len(xs)


def spread(xs):
    """The square root of the mean squared distance from the mean."""
    m = mean(xs)
    return math.sqrt(mean([(x - m) ** 2 for x in xs]))


def standardise(xs):
    m, s = mean(xs), spread(xs)
    return [(x - m) / s for x in xs]


def batch_norm(xs, gamma, beta):
    return [gamma * z + beta for z in standardise(xs)]


if __name__ == "__main__":
    y = batch_norm([2, 4, 6, 8], 2, 10)
    print([round(v, 3) for v in standardise([2, 4, 6, 8])])
    print([round(v, 3) for v in y])
    print(round(mean(y), 6), round(spread(y), 6))
```

It prints `[-1.342, -0.447, 0.447, 1.342]`, then `[7.317, 9.106, 10.894, 12.683]`, then `10.0 2.0`.

Try a batch in quite another scale, such as 2000, 4000, 6000, 8000. The first line of output does not change at all. That is the purpose of the step: the scale of what comes in no longer matters.

</details>
