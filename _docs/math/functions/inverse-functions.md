---
title: "Inverse Functions"
description: "A function answers the question 'what comes out?'. Its inverse answers 'what went in?'. You learn when a function can be run backwards, two ways to find the inverse, what its domain and its graph are, how to cut a function down until it can be inverted, and why an inverse that exists can still be useless for measuring."
level: Beginner
time: 115 min
math: true
prereqs:
  - /math/functions/composing-functions/
next:
  - /math/functions/polynomial-functions/
---

## The problem

A greenhouse is run by a small controller. It cannot feel the temperature. It has a sensor of a common kind, which puts out a voltage: 0.5 volts at 0 °C, and 0.01 volts more for every degree.

$$V(T) = 0.5 + 0.01\,T$$

This function runs from the temperature to the voltage, because that is how the sensor works. The controller needs the other direction. It sees 0.73 volts on its input and has to decide whether to open the windows. **Which temperature gave this voltage?**

{% include figure.html name="undo-sensor" caption="One line, read in two directions. The sensor goes from the temperature to the voltage. The controller has to go from the voltage to the temperature." %}

Here the way back is easy to find: 0.73 is 0.23 above 0.5, and 0.23 volts are 23 steps of 0.01. It is 23 °C.

A colleague now proposes a second measurement, for the water tank outside. "Water changes its density with the temperature. Put in a float that measures the density, and work back to the temperature." Here is the density of water in kg/m³.

| Temperature in °C | 0 | 2 | 4 | 6 | 8 | 10 |
| --- | --- | --- | --- | --- | --- | --- |
| Density | 999.84 | 999.94 | 999.97 | 999.94 | 999.85 | 999.70 |

One cold morning the float reports 999.94. Is the tank at 2 °C, close to freezing, or at a harmless 6 °C? The table has no answer. Both temperatures give the same density, and no amount of arithmetic can tell them apart.

{% include figure.html name="undo-water" caption="Water is densest at 4 °C. A density of 999.94 belongs to two temperatures, so the way back from the density to the temperature does not exist." %}

Going backwards is what measuring is: every instrument turns the thing you want into a thing you can read, and you have to undo that. Solving an equation is going backwards. Decoding a message is going backwards.

**When can a function be run backwards, how do you find the function that does it, and what do you do when it cannot be done?**

## Building the idea

### Step 1: The question asked backwards

A function f answers: *this is the input, what is the output?* Its **inverse function**, written $$f^{-1}$$ and read "f inverse", answers the opposite question: *this is the output, what was the input?*

$$f^{-1}(y) = \text{the input } x \text{ for which } f(x) = y$$

For the sensor, $$V^{-1}(0.73) = 23$$, because $$V(23) = 0.73$$. With a table, the inverse costs nothing. Swap the two rows.

| T | 0 | 10 | 20 | 23 | 30 |
| --- | --- | --- | --- | --- | --- |
| $$V(T)$$ | 0.50 | 0.60 | 0.70 | 0.73 | 0.80 |

| V | 0.50 | 0.60 | 0.70 | 0.73 | 0.80 |
| --- | --- | --- | --- | --- | --- |
| $$V^{-1}(V)$$ | 0 | 10 | 20 | 23 | 30 |

Keep one sentence in mind for the whole lesson. It turns every question about an inverse into a question about the function itself:

$$f^{-1}(b) = a \quad \text{says the same as} \quad f(a) = b$$

### Step 2: When it can be done

The definition says "*the* input for which $$f(x) = y$$". That makes sense only if there is exactly one. For the water there were two, and the way back broke down.

A function is **one-to-one** if different inputs always give different outputs. Said the other way round: whenever $$f(a) = f(b)$$, it follows that $$a = b$$. [Lesson 3.1](/math/functions/what-a-function-is/) warned that for a function in general you may *not* draw this conclusion. The one-to-one functions are exactly the ones for which you may. Papers also say **injective** for one-to-one, and **invertible** for "has an inverse".

> A function has an inverse exactly when it is one-to-one.

On a graph the test is a horizontal line. A horizontal line at the height y meets the graph at every input whose output is y. If some horizontal line meets the graph twice, two inputs share an output, and there is no inverse.

{% include figure.html name="undo-lines" caption="The horizontal line test. Compare it with the vertical line test of lesson 3.1: vertical lines decide whether a graph is a function, horizontal lines decide whether the function can be undone." %}

Two tools are enough for nearly every case.

- **To show that a function is not one-to-one,** give two inputs with the same output. One pair settles it: it is a counterexample in the sense of [lesson 2.6](/math/reading-and-reasoning/direct-proof-and-counterexample/). For the water: 2 and 6.
- **To show that a function is one-to-one,** show that it is increasing on its whole domain, or decreasing on its whole domain. Such a function can never come back to a height where it has been. ("Why it works" proves this.) The sensor's line rises everywhere, so it is one-to-one.

### Step 3: Undo the steps, the last one first

Take $$f(x) = 3x - 5$$. It does two things to its input: it multiplies by 3, and then it subtracts 5. To get back, undo both, and undo the *last one first*: add 5, then divide by 3.

$$f^{-1}(y) = \frac{y + 5}{3}$$

{% include figure.html name="undo-steps" caption="Each machine of the bottom row undoes the machine above it. The bottom row runs from right to left." %}

You have done this before. It is the socks and shoes of [lesson 1.4](/math/algebra-refresher/equations-and-formulas/): in the morning socks, then shoes, and in the evening shoes first. Solving the equation $$3x - 5 = 7$$ *was* computing $$f^{-1}(7)$$.

In the language of [lesson 3.4](/math/functions/composing-functions/), f is a chain of two links, and the inverse of a chain is the chain of the inverses in the opposite order:

$$(g \circ h)^{-1} = h^{-1} \circ g^{-1}$$

So you only need to know how each simple link is undone.

| Step | Undone by |
| --- | --- |
| add c | subtract c |
| multiply by c, with $$c \neq 0$$ | divide by c |
| cube | take the cube root |
| square, for inputs $$x \ge 0$$ only | take the square root |
| take "one over" | take "one over" again |
| change the sign | change the sign again |

Two entries deserve a second look. Multiplying by 0 cannot be undone: every input becomes 0. And squaring can be undone only on half of its domain. Step 7 comes back to that.

### Step 4: Solve for the input

Peeling off steps works when x occurs once in the formula. In

$$f(x) = \frac{2x + 1}{x - 3}$$

it occurs twice, and there is no "last step" to x. The second method needs no last step: write $$y = f(x)$$, and solve this equation for x, as in [lesson 1.9](/math/algebra-refresher/algebraic-fractions-and-roots/). It works whenever you are able to solve the equation. (For $$y = x^3 + x$$ you are not, although the inverse exists. Problem 13 deals with that case.)

$$
\begin{aligned}
y &= \frac{2x + 1}{x - 3} \\[4pt]
y\,(x - 3) &= 2x + 1 \\[4pt]
yx - 2x &= 3y + 1 \\[4pt]
x\,(y - 2) &= 3y + 1 \\[4pt]
x &= \frac{3y + 1}{y - 2}
\end{aligned}
$$

The moves: multiply by the bottom, collect everything with x on one side, take x out as a factor, divide. The result is the inverse: $$f^{-1}(y) = \dfrac{3y + 1}{y - 2}$$, for $$y \neq 2$$. (For $$y = 2$$ the fourth line would read $$0 = 7$$, so 2 is not an output of f.)

Is f one-to-one at all? The two tools of Step 2 do not help here. The solving has answered the question: for every output y there came out exactly *one* x, so no two inputs can share an output. If solving gives two values, as with a $$\pm$$, the function is not one-to-one.

Check it with one number. $$f(4) = \frac{9}{1} = 9$$, and $$f^{-1}(9) = \frac{28}{7} = 4$$.

**A word on letters.** Many textbooks add a last move and swap the letters, to get $$f^{-1}(x) = \frac{3x + 1}{x - 2}$$. That is allowed, because the name of the input does not matter. But as soon as the letters *mean* something, do not swap them. The inverse of the sensor is

$$T = \frac{V - 0.5}{0.01}$$

with T still the temperature and V still the voltage. Swapping letters that carry a meaning is the quickest way to lose track of what you have computed.

### Step 5: Two checks, and the domain of the inverse

An inverse undoes the function, and the function undoes the inverse:

$$\begin{aligned} f^{-1}(f(x)) &= x \ \text{ for every } x \text{ in the domain of } f \\[4pt] f(f^{-1}(y)) &= y \ \text{ for every } y \text{ in the range of } f \end{aligned}$$

Both chains are the identity function of lesson 3.4. These two lines are the test for any inverse that you compute, or that somebody hands you.

You need **both**. Take $$f(x) = x^2$$ on all real numbers and the candidate $$g(y) = \sqrt{y}$$. The second check passes: $$f(g(y)) = \left(\sqrt{y}\right)^2 = y$$. The first fails: $$g(f(-3)) = \sqrt{9} = 3$$, and not −3. So the root is not an inverse of the square on all real numbers.

The inverse runs the other way, so its sets are swapped:

$$\begin{aligned} &\text{domain of } f^{-1} = \text{range of } f \\[4pt] &\text{range of } f^{-1} = \text{domain of } f \end{aligned}$$

This has a practical side. The sensor is built for temperatures from −40 °C to 125 °C, so its voltages run from $$V(-40) = 0.1$$ to $$V(125) = 1.75$$. The domain of the inverse is $$[0.1,\ 1.75]$$: the list of all readings that can occur. If the controller ever sees 2.3 volts, the formula would say 180 °C. The domain says something more useful: this is not a temperature at all. A wire is broken.

### Step 6: The graph of the inverse is a mirror image

If the point $$(a, b)$$ lies on the graph of f, then $$f(a) = b$$, so $$f^{-1}(b) = a$$, so the point $$(b, a)$$ lies on the graph of $$f^{-1}$$. The graph of the inverse consists of the same points with their coordinates swapped. Swapping the coordinates of a point reflects it in the line $$y = x$$.

{% include figure.html name="undo-mirror" caption="The right half of the parabola and the square root are mirror images in the line y = x. The left half of the parabola had to be cut away first: Step 7." %}

Three things can be read off the mirror.

- **Slopes turn into their reciprocals.** A piece of f that rises by 2 for each step to the right becomes a piece of $$f^{-1}$$ that rises by $$\frac{1}{2}$$. The sensor gives 0.01 volts per degree, and its inverse 100 degrees per volt.
- **Steep becomes flat, and flat becomes steep.** Where f hardly changes, $$f^{-1}$$ changes violently. Example 3 shows what that does to a measurement.
- **Increasing stays increasing.** A mirror image of a rising curve in this line rises as well.

If you have kept the letters, as for the sensor, you need no second graph at all. Read the one graph from the vertical axis to the horizontal axis, as the right half of the first figure did.

### Step 7: When it cannot be undone, restrict the domain

The square, $$f(x) = x^2$$, is not one-to-one: $$(-3)^2 = 3^2$$. It still has the most famous "inverse" there is. How?

By a cut. Throw away half of the domain. On $$[0, \infty)$$ alone the square is increasing, so there it is one-to-one, and there it has an inverse. That inverse is, by agreement, what the sign $$\sqrt{\phantom{x}}$$ means. It is why $$\sqrt{9}$$ is 3 and never −3.

The other half, $$(-\infty, 0]$$, can be inverted just as well, and its inverse is $$-\sqrt{y}$$. So the plan for a function that fails the horizontal line test is:

1. Find the pieces of the domain on which the function only rises or only falls. The turning points separate them.
2. Choose the piece that the question needs. A length is positive. A time lies after the start. The situation decides, and not the algebra.
3. Invert the function on that piece alone.

Take $$f(x) = x^2 - 4x$$. Completing the square, as in [lesson 1.8](/math/algebra-refresher/quadratics/), shows where it turns: $$f(x) = (x - 2)^2 - 4$$, with the turning point at $$x = 2$$. On the right piece, $$[2, \infty)$$:

$$\begin{aligned} &y = (x - 2)^2 - 4 \ \iff (x - 2)^2 = y + 4 \\[4pt] &\quad \iff x - 2 = +\sqrt{y + 4} \end{aligned}$$

The plus sign is the choice of the piece: there $$x - 2 \ge 0$$. So $$f^{-1}(y) = 2 + \sqrt{y + 4}$$ for $$y \ge -4$$. On the left piece the same lines end with the minus sign, and the inverse is $$2 - \sqrt{y + 4}$$.

Now look again at the quadratic formula, which would have given $$x = 2 \pm \sqrt{y + 4}$$. The $$\pm$$ is both pieces written in one line. It is a correct list of solutions, and it is not a function, because it gives two outputs. Choosing the sign is choosing the piece.

### Step 8: Reading the notation

**$$f^{-1}(x)$$ is not $$\dfrac{1}{f(x)}$$.** The raised −1 is a label that says "inverse function". It is not a power. For $$f(x) = 2x$$, the inverse is $$f^{-1}(x) = \frac{x}{2}$$, and "one over f" is $$\frac{1}{2x}$$. At $$x = 4$$ these are 2 and $$\frac{1}{8}$$. If a paper means one over f, it writes $$\frac{1}{f(x)}$$ or $$\big(f(x)\big)^{-1}$$.

The label is well chosen all the same. Lesson 3.4 said that some papers write $$f^2$$ for $$f \circ f$$. In that reading $$f^{-1}$$ is the function with $$f^{-1} \circ f = \mathrm{id}$$, just as $$a^{-1} \cdot a = 1$$ for numbers.

**$$f^{-1}$$ of a set.** Papers also write $$f^{-1}(B)$$ for a set B of outputs. That means: the set of *all* inputs that f sends into B. It is called the **preimage** of B, and it exists for every function, with or without an inverse. For the square, $$f^{-1}(\{9\}) = \{-3, 3\}$$. When you meet $$f^{-1}$$, look at what stands in the brackets: a number or a set.

**Bijection.** A paper that says "f is a bijection from A to B" tells you two things at once: f is one-to-one, and its outputs are all of B. Then $$f^{-1}$$ is a function from B to A, defined on every element of B.

## Why it works

**Increasing means one-to-one.** Let f be increasing on its domain, and let a and b be two different inputs. One of them is the smaller one. Call it a, so $$a < b$$. Because f is increasing, $$f(a) < f(b)$$. In particular $$f(a) \neq f(b)$$. So different inputs have different outputs. For a decreasing function the proof is the same with the last inequality turned round.

The converse is false. $$f(x) = \frac{1}{x}$$ is one-to-one, since $$\frac{1}{a} = \frac{1}{b}$$ forces $$a = b$$. But on its whole domain it is neither increasing nor decreasing: $$f(-1) < f(1)$$, and $$f(1) > f(2)$$.

**The inverse of a chain runs backwards.** Feed $$f(g(x))$$ into $$g^{-1} \circ f^{-1}$$ and watch the inner pair cancel first:

$$g^{-1}\Big(f^{-1}\big(f(g(x))\big)\Big) = g^{-1}\big(g(x)\big) = x$$

So $$g^{-1} \circ f^{-1}$$ undoes $$f \circ g$$. In the other order, $$f^{-1} \circ g^{-1}$$, the pair that meets in the middle would be $$g^{-1}$$ and f, which have nothing to do with each other.

**Why swapping coordinates is a reflection.** Take the points $$P = (a, b)$$ and $$Q = (b, a)$$ with $$a \neq b$$. The middle of the segment between them is $$\left(\frac{a + b}{2}, \frac{a + b}{2}\right)$$, which lies on the line $$y = x$$. The slope of the segment is $$\frac{a - b}{b - a} = -1$$. The line $$y = x$$ has the slope 1, and $$1 \times (-1) = -1$$, so by [lesson 1.6](/math/algebra-refresher/lines/) the segment crosses the line at a right angle. A line that cuts the segment PQ in its middle and at a right angle is the mirror between P and Q.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** $$f^{-1}(b) = a$$ says the same as $$f(a) = b$$. An inverse exists exactly when no two inputs share an output. Find it by undoing the steps last one first, or by solving $$y = f(x)$$ for x. Its domain is the range of f, and it is taken from f, not from the formula of the inverse. If the function is not one-to-one, cut the domain down to a piece that the situation needs. Then check: both chains must give back what went in.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: An inverse with its domain

Find the inverse of $$f(x) = \sqrt{2x - 6} + 1$$, with its domain and its range.

**Asked.** A formula for $$f^{-1}$$, and the two sets.

**Plan.** First the domain and the range of f, because they become the range and the domain of the inverse. Then make sure that f is one-to-one. Then undo the steps, the last one first. Then check.

**Work.**

*The sets of f.* The root needs $$2x - 6 \ge 0$$, so the domain is $$[3, \infty)$$. A root takes every value from 0 upwards, and f adds 1, so the range is $$[1, \infty)$$.

*One-to-one?* f is a chain of three links: $$x \mapsto 2x - 6$$, then the root, then plus 1. Each link is increasing, and a chain of increasing functions is increasing (problem 12 of lesson 3.4). So f is one-to-one.

*Undo.* The steps of f are: multiply by 2, subtract 6, take the root, add 1. Backwards: subtract 1, square, add 6, divide by 2.

$$f^{-1}(y) = \frac{(y - 1)^2 + 6}{2} \qquad \text{for } y \ge 1$$

*The domain.* The formula on the right accepts every number. The condition $$y \ge 1$$ does not come from it. It is inherited from f: the inverse is defined only for the outputs of f.

**Close.** *One number there and back.* $$f(5) = \sqrt{4} + 1 = 3$$, and $$f^{-1}(3) = \frac{4 + 6}{2} = 5$$.

*What the condition is for.* Try the formula at $$y = 0$$, outside the domain: $$\frac{1 + 6}{2} = 3.5$$. But $$f(3.5) = \sqrt{1} + 1 = 2$$, and not 0. The formula has invented an input for an output that f never produces. The general check shows where the condition is needed:

$$f(f^{-1}(y)) = \sqrt{(y - 1)^2} + 1 = \lvert y - 1 \rvert + 1$$

and that is y exactly when $$y \ge 1$$.

$$f^{-1}(y) = \dfrac{(y - 1)^2 + 6}{2}$$ with the domain $$[1, \infty)$$ and the range $$[3, \infty)$$. Its graph is the right half of a parabola, and not the whole of it.

### Example 2: The hangers of a bridge

The road of a suspension bridge runs for 200 m between two towers. The main cable hangs between the tops of the towers. At the distance x metres from the left tower its height above the road, in metres, is

$$h(x) = 0.01\,(x - 100)^2 + 5 \qquad \text{for } 0 \le x \le 200$$

(The cable of a real bridge hangs much flatter, by about a tenth of the span. These numbers are chosen so that you can work without a calculator.) Vertical hangers of steel connect the cable with the road. They are cut to length in a workshop and arrive on site in a pile. A worker picks one up and measures it: 30 m. Where does it belong?

(a) Why does h have no inverse on $$[0, 200]$$? (b) Find the inverse on the left half and on the right half of the bridge. (c) What is the domain of these inverses? (d) Where do hangers of 30 m, of 55 m, of 4 m and of 110 m belong?

{% include figure.html name="undo-bridge" caption="The cable and the road. The function h goes from a place on the road to a length. The worker needs the way back, from a length to a place." %}

**Asked.** A reason, two formulas, one domain, and places for four lengths.

**Plan.** Two inputs with one output for (a). Then solve $$y = h(x)$$ for x, and let the half of the bridge decide the sign. The range of h gives (c), and it has to be checked before anything is put into the formulas of (b).

<details class="check" markdown="1">
<summary>Your move: two places with the same height, (a). Then open.</summary>

$$h(50) = 0.01 \times (-50)^2 + 5 = 30$$ and $$h(150) = 0.01 \times 50^2 + 5 = 30$$. Two inputs share the output 30, so h is not one-to-one. The figure says the same: the cable is symmetrical about the middle of the bridge, and every horizontal line between 5 and 105 meets it twice.

</details>

<details class="check" markdown="1">
<summary>Your move: the two inverses, (b). Then open.</summary>

$$\begin{aligned} & y = 0.01\,(x - 100)^2 + 5 \\[4pt] \iff \ & (x - 100)^2 = 100\,(y - 5) \\[4pt] \iff \ & x - 100 = \pm 10\sqrt{y - 5} \end{aligned}$$

On the left half, $$0 \le x \le 100$$, the number $$x - 100$$ is negative or 0, so the minus sign is the right one. On the right half it is the plus sign.

$$\begin{aligned} &\text{left: } x = 100 - 10\sqrt{y - 5} \\[4pt] &\text{right: } x = 100 + 10\sqrt{y - 5} \end{aligned}$$

On the left half h is decreasing and on the right half it is increasing, so each half alone is one-to-one.

</details>

<details class="check" markdown="1">
<summary>Your move: the domain of the inverses, (c). Then open.</summary>

It is the range of h on each half. The lowest value is $$h(100) = 5$$, in the middle. The highest is $$h(0) = h(200) = 105$$, at the towers. Both inverses have the domain $$[5, 105]$$: hangers shorter than 5 m or longer than 105 m do not occur on this bridge.

</details>

<details class="check" markdown="1">
<summary>Your move: the four hangers, (d). Then open.</summary>

*30 m.* In the domain. $$100 \pm 10\sqrt{25} = 100 \pm 50$$: at 50 m and at 150 m.

*55 m.* In the domain. $$100 \pm 10\sqrt{50} \approx 100 \pm 70.7$$: at 29.3 m and at 170.7 m.

*4 m.* Below 5. The formula stops by itself, at the root of −1.

*110 m.* Above 105. Here the formula does not stop: $$100 \pm 10\sqrt{105} \approx 100 \pm 102.5$$ gives −2.5 m and 202.5 m. Both lie outside the bridge. The formula has answered a question that has no answer, and only the domain of (c) catches it.

</details>

**Close.** *Back through h.* $$h(29.3) = 0.01 \times 70.7^2 + 5 \approx 55.0$$. *Sense:* each length that occurs belongs to two places, equally far from the middle, as the symmetry demands. So one measurement cannot place a hanger. It needs one more fact: which half of the bridge the pile was unloaded for.

On the left half $$x = 100 - 10\sqrt{y - 5}$$, on the right half $$x = 100 + 10\sqrt{y - 5}$$, both for $$5 \le y \le 105$$. A 30 m hanger belongs at 50 m or at 150 m, a 55 m hanger at 29.3 m or at 170.7 m, and hangers of 4 m and of 110 m belong to another bridge.

### Example 3: The reading that could not be trusted

A laboratory measures how much of a substance is in a sample of blood. The instrument makes the substance glow and measures the light. For a concentration of c milligrams per litre it shows the reading

$$r(c) = \frac{10\,c}{c + 2}$$

A reading is accurate to 0.1 up or down. Three samples give the readings 5.0, 9.5 and 10.1. Report the three concentrations.

Here is the plan. Work it before you open the solution.

**Plan.** Invert r by solving for c. Put in the three readings. Then find out how well each answer is known: put in each reading minus 0.1 and plus 0.1 as well.

<details class="check" markdown="1">
<summary>Solution</summary>

*Is r one-to-one?* Rewrite it: $$\frac{10c}{c + 2} = \frac{10\,(c + 2) - 20}{c + 2} = 10 - \frac{20}{c + 2}$$. As c grows from 0, the fraction that is subtracted shrinks, so r rises. It is increasing, and so one-to-one. Its values start at $$r(0) = 0$$ and come as close to 10 as you like without reaching it. The range is $$[0, 10)$$.

*The inverse.* c occurs twice, so solve for it.

$$\begin{aligned} & r\,(c + 2) = 10\,c \\[4pt] \iff \ & 2r = 10\,c - r\,c \\[4pt] \iff \ & c = \frac{2r}{10 - r} \qquad \text{for } 0 \le r < 10 \end{aligned}$$

*The three readings, each with its neighbours.*

| Reading | 4.9 | **5.0** | 5.1 | 9.4 | **9.5** | 9.6 | **10.1** |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $$\dfrac{2r}{10 - r}$$ | 1.92 | **2.00** | 2.08 | 31.3 | **38.0** | 48.0 | **−202** |

**The wrong turn.** "The inverse gives a number for every reading, and that number is the concentration." It gives 2.0, 38.0 and −202.

*How to notice:* two checks, and both come from this lesson.

1. **Is the reading in the domain of the inverse?** 10.1 is not. The curve of r stays below 10, whatever is in the sample. An error of 0.1 would have to be used up to the last bit to get from there to 10.1. So either the sample is far too strong and the error a little larger than promised, or something is wrong with the instrument. The formula knows nothing of this and turns the reading into a concentration below zero. There is nothing to report for this sample.
2. **How steep is the inverse there?** Around 5.0 the three neighbours give 1.92 to 2.08. The reading pins the concentration down to about 4%. Around 9.5 the *same* uncertainty of the reading gives anything from 31 to 48. Up there the curve of r is nearly flat, so its mirror image is nearly vertical, and it blows a small error of the reading up into a large error of the answer.

{% include figure.html name="undo-assay" caption="The same uncertainty of the reading, sent back through the curve at two places. Where the curve is flat, the way back is useless." %}

**What a laboratory does about it.** It moves the measurement to the steep part of the curve. Mix one part of the second sample with nine parts of water. The concentration is now a tenth, and the reading comes out as 6.55. Go back: $$\frac{2 \times 6.55}{3.45} \approx 3.80$$, and times 10 for the dilution: 38.0. With the neighbours 6.45 and 6.65 the result runs from 36.3 to 39.7. This is a chain in the sense of lesson 3.4, "divide by 10, then r", undone link by link in the opposite order.

**Check.** Forwards again: $$r(2) = \frac{20}{4} = 5$$ and $$r(38) = \frac{380}{40} = 9.5$$. And the diluted sample: $$r(3.8) = \frac{38}{5.8} \approx 6.55$$.

**Answer:** the first sample has 2.0 mg/L, known to about 0.08 up or down. The second has about 38 mg/L, but the first reading only says "between 31 and 48". After a dilution of 1 to 10 it is 38 mg/L, known to about 1.7 up or down. The third reading lies outside what the instrument can show. It has no concentration, and the sample must be diluted and measured again.

</details>

An inverse can exist and still be of no use. Whenever you work back from a measurement, ask two things before you believe the number: could this reading occur at all, and how far does the answer move when the reading moves a little?

## What people get wrong

- **Reading $$f^{-1}(x)$$ as $$\dfrac{1}{f(x)}$$.** *How to notice:* try $$f(x) = 2x$$ at $$x = 4$$. The inverse gives 2, and one over f gives $$\frac{1}{8}$$.
- **Inverting a function that is not one-to-one.** The sign of trouble is a $$\pm$$ in the "inverse". *How to notice:* look for two inputs with the same output before you start, and choose a piece of the domain.
- **Undoing the steps in the order in which they were done.** For $$3x - 5$$ this gives $$\frac{y}{3} + 5$$. *How to notice:* one number there and back. $$f(4) = 7$$, but $$\frac{7}{3} + 5$$ is not 4.
- **Taking the domain of the inverse from its own formula.** It is the range of f. *How to notice:* put a number from outside the range into the inverse and send the result through f, as in Example 1.
- **Checking only one of the two chains.** *How to notice:* $$\left(\sqrt{y}\right)^2 = y$$ holds, and $$\sqrt{x^2} = x$$ fails for negative x. Test with a negative number.
- **Swapping letters that mean something.** *How to notice:* say the result aloud with its units. "The voltage is the temperature minus 0.5, divided by 0.01" is nonsense.
- **Taking "there and back" for an inverse.** A rise of 25% is not undone by a cut of 25%: $$1.25 \times 0.75 = 0.9375$$. The inverse of "times 1.25" is "divide by 1.25", which is a cut of 20%. *How to notice:* compose the two and see whether the identity comes out.
- **Trusting an inverse where the function is flat.** *How to notice:* move the output a little and watch the input, as in Example 3.

## Your turn

Thirteen problems. After every inverse, send one number there and back.

### Warm-up

**1.** Two functions are given by a table.

| x | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| $$f(x)$$ | 4 | 7 | 1 | 9 | 3 |
| $$g(x)$$ | 5 | 3 | 5 | 2 | 8 |

(a) Which of the two has an inverse? (b) Find $$f^{-1}(7)$$, $$f^{-1}(1)$$, $$f^{-1}(f(4))$$ and $$f(f^{-1}(3))$$. (c) Find $$f^{-1}(5)$$. (d) Solve $$f^{-1}(x) = 5$$. (e) Find $$f^{-1}(f^{-1}(4))$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The outputs of f are 4, 7, 1, 9, 3: all different. f is one-to-one and has an inverse. g is not: $$g(1) = g(3) = 5$$.

(b) Read the table of f from the bottom row to the top row. $$f^{-1}(7) = 2$$, because $$f(2) = 7$$. $$f^{-1}(1) = 3$$. $$f^{-1}(f(4)) = f^{-1}(9) = 4$$. $$f(f^{-1}(3)) = f(5) = 3$$.

(c) 5 does not occur among the outputs of f. $$f^{-1}(5)$$ is not defined.

(d) $$f^{-1}(x) = 5$$ says the same as $$f(5) = x$$. So $$x = 3$$.

(e) $$f^{-1}(4) = 1$$, and then $$f^{-1}(1) = 3$$.

**Check.** The last two values of (b) had to be 4 and 3 without any looking up: a function and its inverse cancel. For (e): forwards, $$f(3) = 1$$ and $$f(1) = 4$$.

**Answer:** (a) only f, (b) 2, 3, 4 and 3, (c) not defined, (d) $$x = 3$$, (e) 3

</details>

**2.** Find the inverse of each function, with its domain. (a) $$f(x) = 4x - 7$$ (b) $$f(x) = 2x^3 + 1$$ (c) $$f(x) = \dfrac{1}{x + 4}$$ (d) $$f(x) = \dfrac{3x - 1}{x + 2}$$ (e) $$f(x) = 5 - \sqrt{x}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Times 4, minus 7. Backwards: plus 7, divided by 4. $$f^{-1}(y) = \dfrac{y + 7}{4}$$, for all real y.

(b) Cube, times 2, plus 1. Backwards: minus 1, divided by 2, cube root. $$f^{-1}(y) = \sqrt[3]{\dfrac{y - 1}{2}}$$, for all real y.

(c) Plus 4, one over. Backwards: one over, minus 4. $$f^{-1}(y) = \dfrac{1}{y} - 4$$, for $$y \neq 0$$: a fraction with the top 1 is never 0, so 0 is not an output of f.

(d) x occurs twice, so solve: $$y\,(x + 2) = 3x - 1$$ gives $$yx - 3x = -1 - 2y$$, so $$x\,(y - 3) = -(2y + 1)$$ and

$$f^{-1}(y) = \frac{2y + 1}{3 - y} \qquad \text{for } y \neq 3$$

(e) Root, change of sign, plus 5. Backwards: minus 5, change of sign, square. $$f^{-1}(y) = (5 - y)^2$$. The domain is the range of f. A root is at least 0, so f is at most 5: $$y \le 5$$.

**Check.** One number there and back for each. (a) $$f(3) = 5$$, $$\frac{12}{4} = 3$$. (b) $$f(2) = 17$$, $$\sqrt[3]{8} = 2$$. (c) $$f(-2) = \frac{1}{2}$$, $$2 - 4 = -2$$. (d) $$f(1) = \frac{2}{3}$$, and $$\frac{4/3 + 1}{3 - 2/3} = \frac{7/3}{7/3} = 1$$. (e) $$f(9) = 2$$, $$(5 - 2)^2 = 9$$. And the condition of (e) is needed: at $$y = 7$$ the formula gives 4, but $$f(4) = 3$$.

**Answer:** (a) $$\frac{y + 7}{4}$$, all real y. (b) $$\sqrt[3]{\frac{y - 1}{2}}$$, all real y. (c) $$\frac{1}{y} - 4$$, $$y \neq 0$$. (d) $$\frac{2y + 1}{3 - y}$$, $$y \neq 3$$. (e) $$(5 - y)^2$$, $$y \le 5$$

</details>

**3.** One-to-one or not? If not, give two inputs with the same output. If so, give the reason. (a) $$f(x) = x^2 + 1$$ on all real numbers (b) $$f(x) = x^3$$ (c) $$f(x) = \lvert x - 2 \rvert$$ (d) $$f(x) = \dfrac{1}{x}$$ for $$x \neq 0$$ (e) the function that gives every person their birthday (f) the function that gives every registered car its number plate (g) $$f(x) = x^2$$ on $$(-\infty, 0]$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) No. $$f(-2) = f(2) = 5$$.

(b) Yes. The cube is increasing on all real numbers.

(c) No. $$f(0) = f(4) = 2$$: two numbers at the same distance from 2.

(d) Yes. From $$\frac{1}{a} = \frac{1}{b}$$ it follows that $$a = b$$, by taking "one over" on both sides.

(e) No. Many people share a birthday. From a birthday alone you cannot find the person.

(f) Yes, and on purpose. A number plate exists so that one can go back from the plate to the car. Two cars with the same plate would defeat it.

(g) Yes. On $$(-\infty, 0]$$ the square is decreasing: $$(-3)^2 = 9$$, $$(-2)^2 = 4$$, $$(-1)^2 = 1$$.

**Check.** (a) and (g) have the same formula and different answers. Whether a function is one-to-one depends on its domain as much as on its rule. That is what makes Step 7 possible.

**Answer:** (a) no (b) yes (c) no (d) yes (e) no (f) yes (g) yes

</details>

**4.** The figure shows the graph of a function f.

{% include figure.html name="undo-graph" caption="The graph of f for problem 4. It consists of straight pieces." %}

(a) Find $$f^{-1}(2)$$, $$f^{-1}(0)$$ and $$f^{-1}(-1)$$. (b) Find $$f^{-1}(-2)$$ and $$f^{-1}(2.5)$$. (c) What are the domain and the range of $$f^{-1}$$? (d) Through which five corner points does the graph of $$f^{-1}$$ go, and what is its slope between $$(0, 1)$$ and $$(2, 2)$$? (e) Find $$f^{-1}(4)$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Start on the vertical axis, go across to the graph and down. $$f^{-1}(2) = 2$$, $$f^{-1}(0) = 1$$, $$f^{-1}(-1) = -1$$.

(b) The height −2 is reached on the first piece, which rises from $$(-4, -3)$$ with the slope $$\frac{2}{3}$$. One unit up needs 1.5 units to the right: $$f^{-1}(-2) = -2.5$$. The height 2.5 is reached on the last piece, which rises from $$(2, 2)$$ with the slope $$\frac{1}{2}$$. Half a unit up needs 1 unit to the right: $$f^{-1}(2.5) = 3$$.

(c) The domain of $$f^{-1}$$ is the range of f: $$[-3, 3]$$. Its range is the domain of f: $$[-4, 4]$$.

(d) Swap the coordinates of the corners of f: $$(-3, -4)$$, $$(-1, -1)$$, $$(0, 1)$$, $$(2, 2)$$ and $$(3, 4)$$. Between $$(0, 1)$$ and $$(2, 2)$$ the slope is $$\frac{2 - 1}{2 - 0} = \frac{1}{2}$$. The matching piece of f, from $$(1, 0)$$ to $$(2, 2)$$, has the slope 2. The two are reciprocals.

(e) Not defined. The largest output of f is 3.

**Check.** Forwards: $$f(-2.5) = -3 + \frac{2}{3} \times 1.5 = -2$$ and $$f(3) = 2 + \frac{1}{2} \times 1 = 2.5$$.

**Answer:** (a) 2, 1 and −1, (b) −2.5 and 3, (c) domain $$[-3, 3]$$, range $$[-4, 4]$$, (d) $$(-3, -4)$$, $$(-1, -1)$$, $$(0, 1)$$, $$(2, 2)$$, $$(3, 4)$$, with the slope $$\frac{1}{2}$$, (e) not defined

</details>

**5.** Somebody claims that g is the inverse of f. Decide with the two checks of Step 5. Where the claim is false, find the mistake and the correct inverse. (a) $$f(x) = 2x + 6$$, $$g(x) = \dfrac{x}{2} - 3$$ (b) $$f(x) = (x - 1)^3$$, $$g(x) = \sqrt[3]{x} - 1$$ (c) $$f(x) = x^2$$ on all real numbers, $$g(x) = \sqrt{x}$$ (d) $$f(x) = 5 - x$$, $$g(x) = 5 - x$$ (e) $$f(x) = 3x - 5$$, $$g(x) = \dfrac{x}{3} + 5$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) True. $$g(f(x)) = \frac{2x + 6}{2} - 3 = x$$ and $$f(g(x)) = 2\left(\frac{x}{2} - 3\right) + 6 = x$$.

(b) False. $$g(f(x)) = (x - 1) - 1 = x - 2$$. The mistake: "minus 1" was undone by another "minus 1". The correct inverse is $$\sqrt[3]{x} + 1$$.

(c) False. $$f(g(x)) = x$$ holds for every $$x \ge 0$$, but $$g(f(-3)) = \sqrt{9} = 3$$. On all real numbers f is not one-to-one and has no inverse. For f restricted to $$[0, \infty)$$ the claim is true.

(d) True. $$f(f(x)) = 5 - (5 - x) = x$$. This function is its own inverse.

(e) False. $$g(f(x)) = \frac{3x - 5}{3} + 5 = x + \frac{10}{3}$$. The mistake: the steps were undone in the order in which they were done. The correct inverse is $$\frac{x + 5}{3}$$.

**Check.** One number through each false pair. (b) $$f(3) = 8$$, and $$g(8) = 1$$, not 3. (e) $$f(4) = 7$$, and $$g(7) = \frac{22}{3}$$, not 4.

**Answer:** (a) true, (b) false, the inverse is $$\sqrt[3]{x} + 1$$, (c) false on all real numbers, true on $$[0, \infty)$$, (d) true, (e) false, the inverse is $$\frac{x + 5}{3}$$

</details>

**6.** Let $$f(x) = x^2 + 6x$$. (a) Show that f is not one-to-one on all real numbers. (b) Find the inverse of f on the piece $$[-3, \infty)$$, with its domain. (c) Find the inverse on the piece $$(-\infty, -3]$$. (d) Which inputs give the output 7?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$f(x) = x\,(x + 6)$$, so $$f(0) = 0$$ and $$f(-6) = 0$$.

(b) Complete the square: $$f(x) = (x + 3)^2 - 9$$. The turning point is at $$x = -3$$, and the smallest output is −9.

$$\begin{aligned} &y = (x + 3)^2 - 9 \ \iff (x + 3)^2 = y + 9 \\[4pt] &\quad \iff x + 3 = \pm\sqrt{y + 9} \end{aligned}$$

On $$[-3, \infty)$$ the number $$x + 3$$ is not negative: plus sign. $$f^{-1}(y) = -3 + \sqrt{y + 9}$$, for $$y \ge -9$$.

(c) On $$(-\infty, -3]$$: minus sign. $$f^{-1}(y) = -3 - \sqrt{y + 9}$$, for $$y \ge -9$$.

(d) One input from each piece: $$-3 + \sqrt{16} = 1$$ and $$-3 - \sqrt{16} = -7$$.

**Check.** $$f(1) = 1 + 6 = 7$$ and $$f(-7) = 49 - 42 = 7$$. The two inputs lie at the same distance, 4, on either side of the turning point −3.

**Answer:** (a) $$f(0) = f(-6) = 0$$, (b) $$-3 + \sqrt{y + 9}$$ for $$y \ge -9$$, (c) $$-3 - \sqrt{y + 9}$$ for $$y \ge -9$$, (d) 1 and −7

</details>

### In the wild

**7.** An exchange office at an airport changes dollars into euros. It keeps a fee of 3 dollars and changes the rest at 0.92 euros per dollar: $$E(d) = 0.92\,(d - 3)$$. (a) Find $$E^{-1}$$ and say what question it answers. (b) A traveller needs 500 euros. How many dollars must she hand over? (c) The same office changes euros back into dollars. It keeps a fee of 3 euros and pays 1.04 dollars per euro: $$B(e) = 1.04\,(e - 3)$$. A traveller changes 500 dollars into euros and, his flight being cancelled, straight back. What does he get? (d) Is B the inverse of E?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) E subtracts 3 and multiplies by 0.92. Backwards: divide by 0.92, add 3.

$$E^{-1}(e) = \frac{e}{0.92} + 3$$

It answers: how many dollars do I have to hand over to receive e euros?

(b) $$E^{-1}(500) = \frac{500}{0.92} + 3 \approx 543.48 + 3 = 546.48$$ dollars.

(c) $$E(500) = 0.92 \times 497 = 457.24$$ euros. Then $$B(457.24) = 1.04 \times 454.24 \approx 472.41$$ dollars. He has lost 27.59 dollars in a few minutes.

(d) No. An inverse would give back the 500: $$E^{-1}(457.24) = 497 + 3 = 500$$. Compare the two rules. $$E^{-1}$$ pays about 1.087 dollars per euro and *adds* 3. B pays 1.04 dollars per euro and *takes* 3. "The way back" that the office offers is another function, and the difference between it and the true inverse is what the office lives on.

**Check.** (b) forwards: $$E(546.48) = 0.92 \times 543.48 \approx 500.00$$. (c) by composing: $$B(E(d)) = 1.04\,\big(0.92\,(d - 3) - 3\big) = 0.9568\,d - 5.99$$, and for $$d = 500$$ that is $$478.40 - 5.99 = 472.41$$. The slope 0.9568 is not 1 and the intercept is not 0, so this chain is not the identity.

**Answer:** (a) $$E^{-1}(e) = \frac{e}{0.92} + 3$$, the dollars needed for e euros, (b) 546.48 dollars, (c) 472.41 dollars, (d) no: $$B \circ E$$ is not the identity

</details>

**8.** Before clocks were common, people told the time at night with a candle. A candle 24 cm long burns down at a steady 1.5 cm per hour: $$L(t) = 24 - 1.5\,t$$, with L in centimetres and t in hours since it was lit. (a) For which t does the formula hold, and why is L one-to-one? (b) Find the inverse with its domain. (c) The candle is 9 cm long. How long has it been burning? (d) What is the slope of the inverse, with its unit, and what does it mean? (e) A visitor measures a candle of this kind and finds 26 cm. What do you conclude?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The candle is used up when $$24 - 1.5\,t = 0$$, at $$t = 16$$. So $$0 \le t \le 16$$. L is a line with a negative slope: it is decreasing, and so one-to-one.

(b) Times −1.5, plus 24. Backwards: minus 24, divided by −1.5.

$$t = \frac{L - 24}{-1.5} = \frac{24 - L}{1.5} \qquad \text{for } 0 \le L \le 24$$

The domain is the range of L: every length between the full candle and nothing.

(c) $$\frac{24 - 9}{1.5} = 10$$ hours.

(d) The slope is $$-\frac{1}{1.5} = -\frac{2}{3}$$ hours per centimetre. Each centimetre that has gone stands for two thirds of an hour, which is 40 minutes. It is the reciprocal of the −1.5 centimetres per hour of the candle, and the units are turned over with it.

(e) 26 is not in the domain of the inverse. The formula would say $$\frac{24 - 26}{1.5} \approx -1.33$$ hours: lit an hour and twenty minutes in the future. The honest conclusion is that this is not a candle of 24 cm, or that the measurement is wrong.

**Check.** (c) forwards: $$L(10) = 24 - 15 = 9$$. (d): in 40 minutes the candle loses $$1.5 \times \frac{2}{3} = 1$$ cm.

**Answer:** (a) $$0 \le t \le 16$$, decreasing, (b) $$t = \frac{24 - L}{1.5}$$ for $$0 \le L \le 24$$, (c) 10 hours, (d) $$-\frac{2}{3}$$ hours per centimetre: 40 minutes for each centimetre, (e) 26 cm is not a possible reading for this candle

</details>

**9.** A gas tank has the shape of a ball. With the radius r in metres its volume in cubic metres is $$V(r) = \frac{4}{3}\,\pi\,r^3$$. (a) Find the inverse. (b) A tank has to hold 50 m³. What radius does it need? (c) A second tank has to hold twice as much. By what factor is its radius larger? (d) A planner wants a radius that is 10% larger. How much more volume is that?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Cube, times $$\frac{4}{3}\pi$$. Backwards: divide by $$\frac{4}{3}\pi$$, cube root.

$$r(V) = \sqrt[3]{\frac{3V}{4\pi}} \qquad \text{for } V \ge 0$$

(b) $$\frac{3 \times 50}{4\pi} \approx 11.94$$, and its cube root is about 2.29 metres.

(c) $$r(2V) = \sqrt[3]{2} \cdot \sqrt[3]{\frac{3V}{4\pi}} = \sqrt[3]{2} \cdot r(V)$$. The factor is $$\sqrt[3]{2} \approx 1.26$$: 26% more radius for 100% more volume.

(d) Forwards: $$V(1.1\,r) = 1.1^3 \cdot V(r) = 1.331\,V(r)$$. About 33% more volume.

**Check.** (b) forwards with more digits: $$\frac{4}{3}\,\pi \times 2.285^3 \approx 49.97$$. (c) and (d) fit together: the cube makes small changes of the radius large in the volume, and its inverse, the cube root, makes large changes of the volume small in the radius.

**Answer:** (a) $$r(V) = \sqrt[3]{\frac{3V}{4\pi}}$$, (b) about 2.29 m, (c) by $$\sqrt[3]{2} \approx 1.26$$, (d) about 33% more

</details>

**10.** The table gives the length of the day, from sunrise to sunset, for a town at 48° north. The values come from a simple model of the Sun's path and are rounded.

| Date | 21 Dec | 21 Jan | 21 Feb | 21 Mar | 21 Apr | 21 May | 21 Jun |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Hours | 8.2 | 8.8 | 10.2 | 12.0 | 13.8 | 15.2 | 15.8 |

| Date | 21 Jun | 21 Jul | 21 Aug | 21 Sep | 21 Oct | 21 Nov | 21 Dec |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Hours | 15.8 | 15.2 | 13.8 | 12.0 | 10.2 | 8.8 | 8.2 |

(a) A historian studies an old photograph of the town square. From the shadows and the clock on the tower she works out that the day was 13.8 hours long. On which date was the photograph taken? (b) On the back she finds the words "the days are drawing in". And now? (c) On which piece of the year does the function "date to length of day" have an inverse that includes this date? (d) A second photograph leads her to 16.5 hours. What does that tell her? (e) For which lengths of the day is the date certain without any further information?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) It cannot be decided. The table has 13.8 hours twice: on 21 April and on 21 August. The function from the date to the length of the day is not one-to-one over a year, and the photograph fixes only the length.

(b) "Drawing in" means that the days are getting shorter. That is the second half of the year. The photograph was taken on 21 August.

(c) From 21 June to 21 December the length of the day only falls. On this piece the function is decreasing, so it is one-to-one and has an inverse, and that inverse sends 13.8 to 21 August. The note on the back did what Step 7 asks for: it chose the piece.

(d) 16.5 is not in the range. The longest day in this town has 15.8 hours. So no date belongs to it: either her working is wrong, or the photograph shows another town, further north.

(e) For 15.8 hours and for 8.2 hours. They are the largest and the smallest value, each reached once, at the turning points. Every length in between is reached twice.

**Check.** Each row of the table alone has no repeated value, and the two rows contain the same values in opposite order. That is the picture of one rising piece and one falling piece.

**Answer:** (a) cannot be decided: 21 April or 21 August, (b) 21 August, (c) from 21 June to 21 December, (d) no date has 16.5 hours: an error, or another town, (e) only for 15.8 and 8.2 hours

</details>

### Stretch

**11.** (a) Show that $$f(x) = \dfrac{2x + 3}{x - 2}$$ is its own inverse. (b) What does this mean for its graph? (c) Find all lines $$f(x) = mx + c$$ that are their own inverse.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Compose f with itself, for $$x \neq 2$$, and multiply the top and the bottom by $$x - 2$$.

$$\begin{aligned} f(f(x)) &= \frac{2 \cdot \frac{2x + 3}{x - 2} + 3}{\frac{2x + 3}{x - 2} - 2} \\[4pt] &= \frac{2\,(2x + 3) + 3\,(x - 2)}{(2x + 3) - 2\,(x - 2)} = \frac{7x}{7} \\[4pt] &= x \end{aligned}$$

The chain is allowed for every $$x \neq 2$$, because $$f(x)$$ is never 2: $$2x + 3 = 2\,(x - 2)$$ would mean $$3 = -4$$. So $$f \circ f$$ is the identity, and f undoes itself.

(b) The graph of the inverse is the mirror image of the graph in the line $$y = x$$. Here the inverse is f. So the graph is its own mirror image: it is symmetrical about the line $$y = x$$.

(c) $$f(f(x)) = m\,(mx + c) + c = m^2 x + (mc + c)$$. This is x for every x exactly when $$m^2 = 1$$ and $$c\,(m + 1) = 0$$. With $$m = 1$$ the second condition forces $$c = 0$$: the identity. With $$m = -1$$ the second condition holds for every c.

**Check.** (a) with a number: $$f(3) = \frac{9}{1} = 9$$ and $$f(9) = \frac{21}{7} = 3$$. (c) with $$f(x) = -x + 4$$: $$f(1) = 3$$ and $$f(3) = 1$$. The lines with the slope −1 cross the mirror at a right angle, and so they are their own mirror images.

**Answer:** (a) $$f(f(x)) = x$$, (b) the graph is symmetrical about the line $$y = x$$, (c) the identity $$f(x) = x$$, and every line $$f(x) = -x + c$$

</details>

**12.** Prove or disprove. (a) If f is increasing, then $$f^{-1}$$ is increasing. (b) A function that is even and defined on all real numbers is never one-to-one. (c) Every odd function is one-to-one. (d) If f and g are one-to-one, then $$f \circ g$$ is one-to-one.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) True. Take two outputs $$u < v$$ of f, and let $$a = f^{-1}(u)$$ and $$b = f^{-1}(v)$$, so that $$f(a) = u$$ and $$f(b) = v$$. Suppose that a is not smaller than b. If $$a = b$$, then $$u = v$$. If $$a > b$$, then $$f(a) > f(b)$$, because f is increasing, so $$u > v$$. Both contradict $$u < v$$. So $$a < b$$, which says $$f^{-1}(u) < f^{-1}(v)$$.

(b) True. For an even function $$f(-1) = f(1)$$, and $$-1 \neq 1$$. Two inputs share an output.

(c) False. $$f(x) = x^3 - x$$ is odd: $$f(-x) = -x^3 + x = -f(x)$$. But $$f(0) = 0$$ and $$f(1) = 0$$.

(d) True. Suppose $$f(g(a)) = f(g(b))$$. Because f is one-to-one, its two inputs are equal: $$g(a) = g(b)$$. Because g is one-to-one, $$a = b$$.

**Check.** (a) on an example: $$f(x) = x^3$$ is increasing, and so is $$\sqrt[3]{x}$$. (c): the counterexample has a third input with the output 0 as well, $$f(-1) = 0$$. (d) on an example: $$x \mapsto 2x + 1$$ and the cube are one-to-one, and $$(2x + 1)^3$$ is too.

**Answer:** (a) true, by contradiction, (b) true: −1 and 1, (c) false: $$x^3 - x$$ sends 0 and 1 to 0, (d) true: peel off f, then g

</details>

**13.** Let $$f(x) = x^3 + x$$. (a) Show that f is one-to-one. (b) Find $$f^{-1}(10)$$, $$f^{-1}(0)$$, $$f^{-1}(-2)$$ and $$f^{-1}(30)$$. (c) Find $$f^{-1}(5)$$ to two decimal places. (d) You have not found a formula for $$f^{-1}$$. Does the inverse exist all the same?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Let $$a < b$$. Then $$a^3 < b^3$$, because the cube is increasing. Add the two inequalities: $$a^3 + a < b^3 + b$$. So f is increasing, and an increasing function is one-to-one.

(b) $$f^{-1}(10)$$ asks: for which x is $$x^3 + x = 10$$? Try small whole numbers. $$2^3 + 2 = 10$$, so $$f^{-1}(10) = 2$$. In the same way $$f^{-1}(0) = 0$$, $$f^{-1}(-2) = -1$$ and $$f^{-1}(30) = 3$$. Because f is one-to-one, each of these is the only answer, and the search can stop at the first hit.

(c) $$f(1) = 2$$ is too small and $$f(2) = 10$$ too large, so the answer lies between 1 and 2. Because f is increasing, every trial says on which side the answer lies.

| x | 1.5 | 1.6 | 1.51 | 1.52 | 1.515 |
| --- | --- | --- | --- | --- | --- |
| $$x^3 + x$$ | 4.875 | 5.696 | 4.953 | 5.032 | 4.992 |

The answer lies between 1.515 and 1.52. To two decimal places, $$f^{-1}(5) \approx 1.52$$.

(d) Yes. The inverse exists because f is one-to-one, and for no other reason. A formula is a convenience. $$f^{-1}(5)$$ is a perfectly definite number, and (c) shows how to get as many of its digits as you want.

**Check.** (b): $$(-1)^3 + (-1) = -2$$ and $$27 + 3 = 30$$. (c): $$1.516^3 + 1.516 \approx 5.0002$$, so the answer is about 1.516.

**Answer:** (a) f is increasing, (b) 2, 0, −1 and 3, (c) about 1.52, (d) yes: one-to-one is what counts, and the values of the inverse can be computed without a formula

</details>

## In a paper

> (a) Deciphering the enciphered form of a message M yields M. Formally, $$D(E(M)) = M$$.
>
> (d) If a message M is first deciphered and then enciphered, M is the result. Formally, $$E(D(M)) = M$$.

R. L. Rivest, A. Shamir and L. Adleman, "A Method for Obtaining Digital Signatures and Public-Key Cryptosystems", *Communications of the ACM*, 1978, section II. This is the paper that introduced the method now called RSA, which protects a large part of the traffic on the internet. M is a message, written as a number. E is the procedure that enciphers it, and D the one that deciphers. The two sentences are the first and the last of four properties that the paper demands of the pair.

Read them with this lesson. They are the two checks of Step 5: D undoes E, and E undoes D. In these two sentences the paper is asking for a function with an inverse, and for nothing else. The properties (b) and (c) say what makes the pair useful: both E and D are easy to compute, and by publicly revealing E the user does not reveal an easy way to compute D. The paper's name for an E with the properties (a) to (c) is a "trap-door one-way function".

The paper's own functions are, with two whole numbers e and d and a large whole number n,

$$\begin{aligned} E(M) &= \text{the remainder of } M^e \text{ on division by } n \\[4pt] D(C) &= \text{the remainder of } C^d \text{ on division by } n \end{aligned}$$

Rebuild them with numbers that fit on paper: $$n = 33$$, $$e = 3$$ and $$d = 7$$. The messages are the whole numbers from 0 to 32.

*Encipher $$M = 4$$.* $$4^3 = 64$$, and $$64 = 1 \times 33 + 31$$. So $$E(4) = 31$$.

*Decipher $$C = 31$$.* You need the remainder of $$31^7$$. The number is large, but the remainder may be taken after every multiplication, a fact that Stage 19 proves. $$31^2 = 961 = 29 \times 33 + 4$$, so the square leaves 4. Then the fourth power leaves $$4^2 = 16$$. And $$31^7 = 31^4 \cdot 31^2 \cdot 31$$ leaves the same remainder as $$16 \times 4 \times 31 = 1984 = 60 \times 33 + 4$$. So $$D(31) = 4$$. The message is back.

A few more values of E:

| M | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $$E(M)$$ | 8 | 27 | 31 | 26 | 18 | 13 | 17 | 3 | 10 |

No value occurs twice, and that stays true for all 33 messages: E is one-to-one on the set from 0 to 32, and its outputs are again all the numbers from 0 to 32. In the words of Step 8, E is a bijection from this set to itself.

Now the point of the paper. Everybody may know E, that is, the numbers 3 and 33. Its inverse exists, as you have just seen. But to *find* the inverse, to find the 7, one has to know that $$33 = 3 \times 11$$. For 33 anybody can see that. The paper's own "small example" uses $$n = 47 \cdot 59 = 2773$$, with $$e = 17$$ and $$d = 157$$. The numbers n in use today have more than six hundred digits. For these, no method that today's computers can carry out finds the two factors in a lifetime. Problem 13 showed an inverse that exists without a formula. Here is an inverse that exists, has a simple formula, and still cannot be found by anyone who does not hold the secret.

## In code

Optional. Nothing later depends on it.

Problem 13 found a value of an inverse by trying, and by using each trial to narrow the search. A program can do this for any unbroken increasing function, with no formula for the inverse, and it can cut the interval exactly in half each time.

```python
def undo(f, y, lo, hi, steps=60):
    """The x between lo and hi with f(x) = y, for a function that is increasing there."""
    if not f(lo) <= y <= f(hi):
        raise ValueError(f"{y} is not an output of the function on [{lo}, {hi}]")
    for _ in range(steps):
        mid = (lo + hi) / 2
        if f(mid) < y:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def cube_plus(x):
    return x**3 + x


def reading(c):
    return 10 * c / (c + 2)


if __name__ == "__main__":
    print(round(undo(cube_plus, 5, 1, 2), 4))
    print([round(undo(reading, r, 0, 1000), 2) for r in (4.9, 5.0, 5.1)])
    print([round(undo(reading, r, 0, 1000), 2) for r in (9.4, 9.5, 9.6)])
    try:
        undo(reading, 10.1, 0, 1000)
    except ValueError as problem:
        print(problem)
```

It prints `1.516`, then `[1.92, 2.0, 2.08]`, then `[31.33, 38.0, 48.0]`, then `10.1 is not an output of the function on [0, 1000]`: the answer of problem 13, the two rows of Example 3, and the reading that the instrument cannot show. The first two lines of `undo` are the domain of the inverse, written as a test. Each turn of the loop keeps the half of the interval in which the answer lies. That is only correct because the function is increasing.

Task: write `undo_any`, which works for a function that is increasing *or* decreasing between `lo` and `hi`. Use it to place the 55 m hanger of Example 2 on each half of the bridge. Then call it on the interval from 0 to 180, which contains both places. What happens, and why?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
def undo_any(f, y, lo, hi, steps=60):
    """Like undo, for a function that is increasing or decreasing between lo and hi."""
    rising = f(lo) < f(hi)
    if not min(f(lo), f(hi)) <= y <= max(f(lo), f(hi)):
        raise ValueError(f"{y} is not an output of the function on [{lo}, {hi}]")
    for _ in range(steps):
        mid = (lo + hi) / 2
        if (f(mid) < y) == rising:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def cable(x):
    return 0.01 * (x - 100) ** 2 + 5


if __name__ == "__main__":
    print(round(undo_any(cable, 55, 0, 100), 2), round(undo_any(cable, 55, 100, 200), 2))
    try:
        print(undo_any(cable, 55, 0, 180))
    except ValueError as problem:
        print(problem)
```

It prints

```text
29.29 170.71
55 is not an output of the function on [0, 180]
```

On each half of the bridge the program finds the place. On the interval from 0 to 180 it says that there is no answer, although there are two, at 29.29 and at 170.71. The program looks only at the two ends, where the cable is 105 m and 69 m high, and takes for granted that the function runs straight from one to the other. It cannot see the turn in the middle. Restricting the domain to a piece on which the function is one-to-one is your job. No program does it for you.

</details>
