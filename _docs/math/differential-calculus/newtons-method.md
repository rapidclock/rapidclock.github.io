---
title: "Newton's Method"
description: "Most equations that come out of real work have no formula for their solution. You learn to solve them all the same: replace the curve by its tangent, walk to where the tangent crosses zero, and repeat. You see why the number of correct digits doubles in every round, how good the first guess has to be, six ways in which it goes wrong and how each of them looks from outside, how to choose a start that cannot fail, and how to pick the form of the equation that makes the work short."
level: Intermediate
time: 4 h
math: true
prereqs:
  - /math/limits-and-continuity/continuity-and-the-intermediate-value-theorem/
  - /math/differential-calculus/linear-approximation-and-error-propagation/
  - /math/differential-calculus/the-second-derivative/
  - /math/differential-calculus/the-mean-value-theorem/
next:
  - /math/differential-calculus/mixed-practice/
---

## The problem

A farmhouse is heated with oil. The tank is a cylinder that lies on its side, 1.60 metres high, and holds 3,000 litres. There is no gauge. The owners push a stick down to the bottom and look how far it comes up wet. They want a mark on the stick that says: a quarter left, order now.

The surface of the oil cuts the round end of the tank along a straight line. Let θ be the angle that this line spans at the centre. What lies under the line is a sector without a triangle. With the radius R, the sector has the area $$\tfrac12 R^2 \theta$$ and the triangle has $$\tfrac12 R^2 \sin\theta$$. Divide by the whole circle, πR². The share of the tank that is full and the depth of the oil are

$$\begin{aligned} \text{share} &= \frac{\theta - \sin\theta}{2\pi} \\[4pt] \text{depth} &= R\left(1 - \cos\tfrac\theta2\right) \end{aligned}$$

For a quarter, the first formula has to be $$\tfrac14$$:

$$\theta - \sin\theta = \frac\pi2$$

And there you are stuck. θ stands inside a sine and outside it. No key on a calculator undoes that, and no rearranging gets θ alone on one side.

Three friends help.

- **Ana:** "A quarter of the oil is a quarter of the depth. Put the mark at 40 centimetres."
- **Ben:** "Halve. At θ = 2 the left side is too small and at θ = 3 it is too large. Try the middle, keep the half with the change of sign, and go on. Twenty rounds, and you have six decimals."
- **Chen:** "I need three rounds." On the paper there are four numbers: 2, 2.3390, 2.310063, 2.309881.

Ana's mark is wrong. At 40 centimetres θ is $$\tfrac{2\pi}{3}$$, and the share is 0.196, not 0.25. The round tank is narrow at the bottom, so the last quarter stands deeper than a quarter. Ben's way is the one of lesson 8.7. It is right and it is slow. Chen's last number is right in all its digits. The mark belongs at

$$0.80 \cdot \left(1 - \cos 1.154941\right) = 0.477 \text{ metres}$$

{% include figure.html name="nw-tank" caption="Left: the round end of the tank with a quarter of the oil in it. The angle θ belongs to the surface line. Right: θ − sin θ against θ. The question is where the curve reaches the height π ⁄ 2." %}

What does Chen do? This: **the curve is too hard to solve, so solve its tangent, walk there, and look again.** The method is about 350 years old, and it is at work today in your phone and in nearly every program that computes anything. It has one weakness. You have to start somewhere, and a bad start can send you anywhere. So this lesson has two questions. Why is it so fast? And how do you notice that it has gone wrong?

## Building the idea

### Step 1: Solve the tangent instead

First bring everything to one side. The equation then says that a function is zero:

$$f(\theta) = \theta - \sin\theta - \frac\pi2 = 0$$

Guess: θ = 2. How good is the guess? Put it in. f(2) = −0.4801. We are below the axis, by 0.4801.

How steep is the curve here? $$f'(\theta) = 1 - \cos\theta$$, and f′(2) = 1.4161. For each unit to the right the curve climbs by about 1.4161.

We need a climb of 0.4801. At 1.4161 for each unit, that takes

$$\frac{0.4801}{1.4161} = 0.3390$$

units to the right. So the next guess is 2.3390. That is the whole method.

{% include figure.html name="nw-tangent" caption="One round. At the guess, go to the curve. Follow the tangent there until it crosses the axis. The height divided by the slope is the length of the step." %}

It is the question of every walk uphill. You are 48 metres below the hut, and the path climbs 142 metres for each kilometre. How far is it? Height divided by slope is a distance. The answer would be exact if the slope stayed the same all the way. It does not, so you look again when you get there.

> **Newton's method.** To solve f(x) = 0, start from a guess and replace each guess x by
>
> $$x_{\text{new}} = x - \frac{f(x)}{f'(x)}$$

The minus takes care of the direction. Above the axis on a climbing curve the solution lies to the left, and the quotient is positive. Below the axis it is negative, and minus a negative number goes to the right. On a falling curve everything is turned round, and it works out as well. You can get the rule from the tangent line itself. The tangent at x₀ is

$$y = f(x_0) + f'(x_0)\,(x - x_0)$$

Set y to 0 and solve for x.

*The units keep watch.* If f is in litres and x in metres, f′ is in litres per metre, and litres divided by litres per metre are metres. If you have the quotient upside down, the units tell you.

### Step 2: Do it again

One round moved us from 2 to 2.3390. Now do the same from there. The letter k counts the rounds.

| k | guess | f | f′ | step |
| --- | --- | --- | --- | --- |
| 1 | 2 | −0.4801 | 1.4161 | 0.3390 |
| 2 | 2.3390 | 0.0491 | 1.6949 | −0.0290 |
| 3 | 2.310063 | 0.000304 | 1.6737 | −0.000182 |
| 4 | 2.309881 | 0.000000 | 1.6736 | |

The first step was too long, and the second one went back. Look at the last column. The steps do not shrink by a fixed factor, as they did with the cosine key of lesson 9.14. They collapse.

To see how fast, take an equation of which more digits are known. In a tract of 1669 Isaac Newton showed the method on

$$x^3 - 2x - 5 = 0$$

Lesson 5.9 solved the same equation by halving. After five rounds it had 2.109, with a doubt of 0.016. Now start from 2, with $$f' = 3x^2 - 2$$:

| k | guess | error |
| --- | --- | --- |
| 0 | 2 | −0.095 |
| 1 | 2.1 | 0.0054 |
| 2 | 2.094568 | 0.000017 |
| 3 | 2.0945514817 | 0.00000000016 |
| 4 | 2.0945514815423265915 | $$1.4 \cdot 10^{-20}$$ |

Count the zeros in the last column. One, two, four, nine, nineteen. **The number of correct digits doubles in every round.** Halving would need 66 rounds to get as far as the fourth of these.

Here is the law behind it. Divide each error by the *square* of the one before it. For the rounds 1, 2, 3 and 4 that gives 0.609, 0.561, 0.563 and 0.563. So near the solution

$$\text{new error} \approx 0.563 \cdot (\text{old error})^2$$

An error of a thousandth becomes one of about half a millionth, and that one becomes one of about $$2 \cdot 10^{-13}$$. Lesson 8.6 put this at the fast end of its table of speeds and called it **quadratic convergence**.

(In 1669 the method wore other clothes. Newton wrote no derivative. He put 2 + p for x, dropped the small powers of p, found p = 0.1, and then rewrote the equation for the rest. Joseph Raphson saw in 1690 that one rule can be repeated, and the form with the derivative was printed by Thomas Simpson in 1740.)

### Step 3: Why the digits double

The number 0.563 is no accident. Lesson 9.9 has everything that is needed for it.

The tangent at the guess x misses the curve, because the curve bends. At a distance e from the guess it misses by about $$\tfrac12 f''\,e^2$$: half the bend times the square of the distance. Take for e the distance to the solution. There the curve has the height 0, so the tangent has a height of about $$\tfrac12 f''\,e^2$$, up or down. That is the whole mistake of the round. It is a height. Divide it by the slope, and you have the distance between the point where the tangent crosses the axis and the point where the curve does:

$$\text{new error} \approx K \cdot e^2 \qquad\text{with}\quad K = \frac{f''}{2f'}$$

{% include figure.html name="nw-miss" caption="Where the new error comes from. At the solution the curve has the height 0, and the tangent misses it by half the bend times the square of the old error. Divided by the slope, this height becomes the new error." %}

For Newton's cubic f″ = 6x. At the solution that is 12.567, and f′ is 11.161. So

$$K = \frac{12.567}{2 \cdot 11.161} = 0.563$$

A bent curve makes K large, a steep one makes it small. For a straight line K is 0, and one round is enough from anywhere.

**How near is near enough?** Multiply the law by K:

$$K \cdot \text{new error} \approx (K \cdot \text{old error})^2$$

So K times the error is a pure number that is squared in every round. If it is 0.1, it becomes 0.01, then 0.0001. If it is 0.9, it becomes 0.81, 0.66, 0.43, and only then does the race begin. If it is above 1, squaring makes it larger, and the law promises nothing at all. **The good neighbourhood of a solution reaches about $$\tfrac1K$$ far, if the slope stays much the same on the way.** For Newton's cubic $$\tfrac1K$$ is 1.8, and to the right you may go that far. To the left you may not. The curve is level at 0.816, only 1.28 away, and well before that the slope is too small: from 1.2 the next guess is 3.64, further off than before. So ask two questions. How large is $$\tfrac1K$$? And where is the nearest level place? The nearer of the two sets the limit.

**When may you stop?** The new guess is so much better than the old one that the step you have just made is nearly the whole of the old error. So the error that is *left* is about

$$K \cdot (\text{last step})^2$$

For the tank $$K = \tfrac{\sin 2.3099}{2 \cdot 1.6736} = 0.221$$. The third step was 0.000182. So the error after it is about $$0.221 \cdot 0.000182^2 = 7 \cdot 10^{-9}$$. In practice you make one more round when the step has become small, and see that nothing changes in the digits that you need.

{% include figure.html name="nw-digits" caption="Correct decimals after each round for the equation of 1669. Halving adds three decimals in ten rounds. A rule that shrinks the error to a tenth adds one in each round. Newton's method doubles them." %}

{% include viz.html type="function-plot" family="newton" caption="Choose a curve and a start, and go through the rounds one by one. Each picture shows the tangent and where it lands. Try the starts that go wrong as well: near a level place, on the wrong side, and on a curve that has no zero." %}

### Step 4: Six ways to go wrong

All of this was said about guesses near a solution. Far from one, the tangent is just a line that somebody has drawn. Here are six things that happen. Each of them has a face by which you can know it.

{% include figure.html name="nw-fail" caption="Six starts that do not arrive as they should. Top: a nearly level tangent, a circle of two guesses, a run without end. Bottom: a curve that is upright at its zero, a double zero, and a curve without a zero." %}

**A nearly level tangent.** Start the tank at θ = 0.5. There f = −1.5502, and the slope is only 0.1224. The step is $$\tfrac{1.5502}{0.1224} = 12.7$$, and the new guess 13.2 is more than two full turns. A small slope below the line makes a long step. *How to notice:* a guess that makes no sense for the thing itself.

**A circle.** For $$x^3 - 2x + 2$$ from 0: f = 2 and f′ = −2, so the next guess is 1. There f = 1 and f′ = 1, so the next guess is 0. And so on for ever. This circle even catches its neighbours. From 0.1 the guesses are drawn into it as well, although a solution exists at −1.769. *How to notice:* the steps do not get smaller.

**A run without end.** For $$x\,e^{-x}$$, which has its only zero at 0, start at 2. That is beyond the top of the hill at 1, on the falling side. The tangent there leads to 4, and then to 5.33, 6.56, 7.74 and on. Look at the heights meanwhile: 0.27, 0.073, 0.026, 0.009. They go to 0. A program that stops "when f is small enough" stops somewhere out there and reports a zero where there is none. *How to notice:* f gets small and the steps do not.

**A curve that is upright at its zero.** The cube root is 0 at 0. From x the rule leads to $$x - 3x = -2x$$, on the other side and twice as far away. Every round doubles the error. *How to notice:* the sign changes in every round and the size grows.

**A double zero.** $$x^3 - 3x + 2 = (x - 1)^2(x + 2)$$ touches the axis at 1 and does not cross it. From 2 the guesses are 1.556, 1.298, 1.155, 1.080, 1.040. They arrive, but the error is only halved in every round. The slope is 0 at the solution itself, so K has no value and its law is off. *How to notice:* the steps shrink by a fixed factor, here $$\tfrac12$$. Problem 11 repairs it.

**No zero at all.** $$x^2 + 1$$ is never 0. The rule does not know that. From 0.5 it gives −0.75, 0.29, −1.57, −0.47, 0.84, and it never settles. *How to notice:* nothing settles, and nothing grows. Then draw the curve before you try another start. Problem 13 shows that this disorder is governed by a very simple law.

And there is a seventh case that looks perfectly healthy: **the wrong zero.** The rounds arrive with all digits, at a solution that you did not ask for. Nothing in the numbers warns you. Example 3 is about that.

### Step 5: A start that cannot fail, and a net

**The safe side.** Look at the tank once more. Between 0 and π the curve rises, and it bends upwards, since f″ = sin θ is positive there. Now stand to the right of the solution, above the axis. The tangent of a curve that bends upwards lies *below* the curve. So it reaches the axis before the curve does: to the right of the solution, and to the left of where you stand. You come nearer, and you never jump over.

> **The safe side.** Suppose that everywhere between the start and the solution f′ keeps one sign and f″ keeps one sign, and that f has the same sign there as f″. Then every guess lies between the solution and the guess before it, and the guesses go to the solution.

For the tank take θ = π, the half-full tank. f is positive there, and f″ = sin θ is positive all the way from there down to the solution. (At π itself it is 0. That does no harm. What counts is the bend on the way.) The guesses are 3.1416, 2.3562, 2.3103, 2.30988. They come down like a staircase and never pass the solution. The same start serves every mark below the half. For the mark "5 per cent left" it takes six rounds, and nothing can go wrong. This is worth more than a clever guess: **one start that is safe for every question.**

And from the other side? There f and f″ have different signs. The first step jumps over the solution, as it did from 2, and lands on the safe side. That is fine, if it does not jump out of the region where all this holds. From 0.5 it did.

{% include figure.html name="nw-safe" caption="Left: from the half-full tank the guesses come down to the solution without passing it. Right: from the other side the first step passes the solution, and how far depends on the slope at the start." %}

**The net.** Sometimes you know nothing about the bend, but you know an interval in which f changes its sign. Then join the two methods. Lesson 8.7 asked for this program.

1. Keep an interval with a change of sign.
2. Work out the tangent step. If it lands inside the interval, and if it is at most half as long as the step before it, take it. (So every round halves something, the step or the interval.)
3. Otherwise halve.
4. In both cases look at the sign at the new place and make the interval smaller.

For the tank from 0.5, with the interval from 0.5 to 2π, the tangent says 13.2. That is outside, so halve: 3.39. From there the tangents give 2.341, 2.3101 and 2.30988. A program with this net is never much slower than halving, and near the end it is as fast as Newton. The equation solvers in good libraries are built in this spirit.

### Step 6: Choose the equation

One solution belongs to many equations. $$e^x = 1000$$ and x = ln 1000 say the same, and so does $$e^{x/2} = \sqrt{1000}$$. For the rule they are different curves, and it matters which one you give it.

Take $$f = e^x - 1000$$, and suppose you have no logarithm. From x = 1 the slope is only 2.718, so the first step goes to 368. Now look what happens there. Far out, the 1000 does not count, and

$$\frac{f}{f'} = \frac{e^x - 1000}{e^x} \approx 1$$

So the guesses go down by 1 in each round: 367.9, 366.9, 365.9. It takes 366 rounds until nine decimals are right. Lesson 9.6 told you this in other words: the tangent to an exponential reaches zero one time constant away, wherever you draw it. From x = 8, a guess on the safe side and near, five rounds give nine decimals.

So before you compute, look at the shape and ask: **can I write the same equation so that the curve is nearly straight?** For a straight line one round is enough.

- If an exponential dominates, take logarithms on both sides.
- If the unknown is in a bottom, try its reciprocal as the unknown, or multiply up.
- If the numbers are huge or tiny, choose units in which the answer is about 1. This does not make the curve any straighter, and the rounds stay the same. But it makes "small enough" a question that has an answer (Problem 8).

Two warnings. Whoever multiplies both sides by something with x in it may bring in a zero that the old equation did not have (Problem 7). And whoever divides by it may lose one.

### Step 7: Relatives

**Without a derivative.** If f comes out of a long program or a measurement, there is no formula for f′. Then take the slope between your last two points in place of the slope of the tangent. This is called the **secant method**. It is nearly as fast: the number of digits grows by the factor 1.6 in each round, and each round needs only one new value of f. Problem 12 finds out why it is 1.6.

**For x = g(x).** Lesson 9.14 solved equations of this form by pressing a key again and again. It failed if the slope of g at the solution was near 1 or −1, and the lesson sent you here. Write f(x) = x − g(x). Then f′ = 1 − g′, and the rule is

$$x_{\text{new}} = x + \frac{g(x) - x}{1 - g'(x)}$$

The key takes the step g(x) − x as it is. Newton divides it by 1 − g′. If g′ is 0.94, the key does six hundredths of what should be done, and the division repairs exactly that. It works for every slope but 1.

**For the best value.** A best place is a zero of f′. Use the rule on f′, and the step is

$$-\frac{f'(x)}{f''(x)}$$

Lessons 9.3 and 9.10 met it. One old debt can be paid in passing. The godwit of lesson 9.3 with 3 watts more on its account flies cheapest where $$F(v) = 0.0032v^4 - 3v - 162$$ is 0. From v = 15: 16.119, 16.0070, 16.0058. But this step looks for a *level* place, and does not care what kind. Started near a hilltop, it climbs to the hilltop. Check the sign of f″ at the end, and better at every round.

## Where the formula comes from

The rule itself is the tangent line, set to 0. Three things remain to be proved: the exact size of the new error, that a near start arrives, and that the safe side is safe.

**The miss of the tangent, exactly.** Lesson 9.9 had a bound for it. Here is an equation. Fix the guess x, and let t run. The miss of the tangent and the square of the distance are

$$\begin{aligned} m(t) &= f(t) - f(x) - f'(x)(t - x) \\[4pt] s(t) &= (t - x)^2 \end{aligned}$$

Both are 0 at t = x. So Cauchy's theorem of lesson 9.15 gives a place c₁ between x and t with

$$\frac{m(t)}{s(t)} = \frac{m'(c_1)}{s'(c_1)} = \frac{f'(c_1) - f'(x)}{2(c_1 - x)}$$

On the right stands half of an average slope of f′, and by the mean value theorem that is $$\tfrac12 f''(c)$$ for some c between x and c₁. So

$$\begin{aligned} f(t) &= f(x) + f'(x)(t - x) \\[4pt] &\quad + \tfrac12 f''(c)\,(t - x)^2 \end{aligned}$$

**The new error.** Put in t = r, the solution. The left side is 0. Divide by f′(x), and bring the terms of the rule together:

$$0 = \frac{f(x)}{f'(x)} + r - x + \frac{f''(c)}{2f'(x)}(r - x)^2$$

The first three terms are $$r - x_{\text{new}}$$. So

$$x_{\text{new}} - r = \frac{f''(c)}{2f'(x)}\,(x - r)^2$$

There is no "about" in this line. The bend is taken at some place c between the guess and the solution, and the slope is taken at the guess.

**A near start arrives.** Let f′ not be 0 at r, and let f″ be continuous. Near r the size of $$\tfrac{f''(c)}{2f'(x)}$$ then stays below some number K, for all x and c in an interval around r. Make the interval so small that K times its half width is below 1. A start in it has K·e below 1. The next error is at most K·e·e, which is less than e, so the next guess is in the interval too. And

$$K e_{n + 1} \le (K e_n)^2$$

gives after n rounds

$$K e_n \le (K e_0)^{2^n}$$

The exponent doubles in every round. That is the doubling of the digits.

**The safe side is safe.** Let f′ and f″ be positive between the solution r and the start, and stand to the right of r. By the equation for the new error $$x_{\text{new}} - r$$ is positive: you have not passed r. And $$\tfrac{f(x)}{f'(x)}$$ is positive, so $$x_{\text{new}}$$ is less than x. The guesses fall and never go below r. By lesson 8.9 such a sequence has a limit L. In the limit the rule reads

$$L = L - \frac{f(L)}{f'(L)}$$

so f(L) = 0, and the only zero there is r. The three other cases are mirror images of this one.

<div class="callout callout-tip" markdown="1">

**Rebuild, do not memorise.**

- Height divided by slope is a distance. That is the step.
- The tangent misses by half the bend times the square of the distance. Divided by the slope, this is the new error. So errors are squared, and digits double.
- K times the error must be below 1. A small slope makes K large, and level places are dangerous.
- Where the curve bends away from the axis, the tangent cannot jump over. Start there.
- A small f is no proof, and a small step is only half of one. You need both, and a drawing.

</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The lamp in the bicycle shed

Somebody wants to light a bicycle shed with a red light-emitting diode, an LED, from an old 5-volt phone charger. An LED must not be connected to that directly. A resistor in the same circuit takes up the rest of the voltage. There is a 100-ohm resistor in the drawer.

The data sheet says: at 1.8 volts a current of 20 milliamperes flows, and with every 0.05 volts more it grows by the factor e. More than 25 milliamperes will ruin the lamp in the long run.

**Asked.** (a) Which current flows with the 100-ohm resistor? (b) A program solves the same equation from the start V = 5 and needs 69 rounds. Why? What would it do with a 48-volt supply? (c) Is there a better form of the equation? (d) Which resistor gives 20 milliamperes?

**Plan.** The current goes through both parts. With the voltage V at the LED it is $$0.02\,e^{(V - 1.8)/0.05}$$ amperes. The resistor takes 100 volts for each ampere. The two voltages together are 5:

$$V + 100 \cdot 0.02\,e^{20(V - 1.8)} = 5$$

One unknown, inside an exponent and outside it. That is a case for this lesson. The guess is 1.8, the only number that the data sheet offers.

**Work.** (a) With

$$\begin{aligned} f(V) &= V + 2e^{20(V - 1.8)} - 5 \\[4pt] f'(V) &= 1 + 40\,e^{20(V - 1.8)} \end{aligned}$$

| k | V | f | f′ | step |
| --- | --- | --- | --- | --- |
| 1 | 1.8 | −1.2 | 41 | 0.0293 |
| 2 | 1.8293 | 0.4206 | 72.83 | −0.0058 |
| 3 | 1.8235 | 0.0231 | 64.99 | −0.0004 |
| 4 | 1.8231 | 0.0001 | 64.54 | |

The slopes were enormous, and still the guess was good enough: f is steep, so a large f does not mean a large error. The voltage at the LED is 1.8231 volts. The resistor has the rest, 3.1769 volts, so the current is 0.0318 amperes. That is 31.8 milliamperes, too much for the lamp.

(b) At V = 5 the exponent is 64, and $$e^{64}$$ is a number with 28 digits. Beside it the V and the 5 do not count, and $$\tfrac{f}{f'}$$ is $$\tfrac{2}{40} = 0.05$$. So the guess goes down by 0.05 in each round: 5, 4.95, 4.90. The way from 5 to 1.82 takes 64 such rounds, and a few more finish it. With 48 volts the exponent is $$20 \cdot 46.2 = 924$$. The largest number that a computer stores in the usual way is about $$e^{709}$$. The program stops with an overflow before the first round is over.

(c) Take the logarithm. From $$2e^{20(V - 1.8)} = 5 - V$$ follows

$$V = 1.8 + 0.05\ln\frac{5 - V}{2}$$

Bring it to one side and call it h(V). Its slope is $$1 + \tfrac{0.05}{5 - V}$$, which is between 1.01 and 1.02 for every V from 1 to 2.5. The curve is nearly a straight line, with a slope of nearly 1. From the poor guess V = 1 the rounds are 1.8244 and 1.823137, and that is it. With 48 volts it goes just as well, since the logarithm of 48 is a small number.

You do not even need the slope here. As a key in the sense of lesson 9.14, the right side has the slope $$-\tfrac{0.05}{5 - V} = -0.016$$. Each press shrinks the error to a sixtieth. From 1.8 it gives 1.8235, 1.82313, 1.823137.

{% include figure.html name="nw-led" caption="The same equation in two forms. Left: with the exponential. From the right the tangents creep down in steps of 0.05. Right: with the logarithm. The curve is so nearly straight that one tangent finds the solution." %}

(d) This needs no method at all. 20 milliamperes flow when the LED has 1.8 volts. Then 3.2 volts are left for the resistor, and $$\tfrac{3.2}{0.02} = 160$$ ohms. Asked for the current, you have to solve an equation. Asked for the resistor, you only have to divide.

**Close.** Test (a): $$2e^{20 \cdot 0.023137} = 2 \cdot 1.5884 = 3.1769$$, and 1.8231 + 3.1769 = 5.0000. ✓ Three habits are in this example. A large f is not a large error: divide by the slope. Where an exponential rules, take the logarithm first. And before you solve anything, look whether the question can be turned round.

### Example 2: Your move. The comet, for the third time

Lesson 8.5 followed Halley's comet with Kepler's equation

$$E - e\sin E = M \qquad\text{with } e = 0.967$$

M is the time since the comet was nearest to the Sun, as an angle: one whole orbit is 2π. E is the angle from which its place follows. Pressing the key $$M + e\sin E$$ took 207 rounds for M = 0.01, 68 for M = 0.05 and 12 for M = 1, each time for an error below $$10^{-6}$$. Lesson 8.7 needed 19 halvings for each of them. Both lessons promised you something better.

- (a) Write down the rule for one round. Where between 0 and π does the curve bend upwards? Show that E = M + e is on the safe side.
- (b) Do the rounds for M = 0.05 from E = 1.017.
- (c) From the start M + e the errors are below $$10^{-6}$$ after 6 rounds for M = 0.01, and after 2 rounds for M = 1. Why is the first case the harder one? Find K at the two solutions, 0.2377 and 1.9114.
- (d) A program starts from E = 0, "because the comet starts there". Do the first round for M = 1. What has gone wrong?
- (e) One orbit takes 76 years, and the distance from the Sun is $$17.8\,(1 - e\cos E)$$ in units of the distance of the Earth. Where is the comet in (b), and how long is it since the closest approach?

<details class="check" markdown="1">
<summary>Part (a): the rule and the safe side</summary>

With f(E) = E − e sin E − M the slope is 1 − e cos E, so

$$E_{\text{new}} = E - \frac{E - e\sin E - M}{1 - e\cos E}$$

f″ = e sin E is positive between 0 and π, so the curve bends upwards there. The slope is at least 1 − 0.967 = 0.033, so it is positive. The safe side is where f is positive too. At E = M + e

$$\begin{aligned} f &= M + e - e\sin(M + e) - M \\[4pt] &= e\,\bigl(1 - \sin(M + e)\bigr) \end{aligned}$$

which is never negative. So M + e is at the solution or to the right of it, and it is a safe start as long as M + e is not above π. For later moments take π itself, where f = π − M is positive as well.

</details>

<details class="check" markdown="1">
<summary>Part (b): the rounds</summary>

| E | f | f′ | step |
| --- | --- | --- | --- |
| 1.0170 | 0.14453 | 0.4914 | −0.2941 |
| 0.7229 | 0.03317 | 0.2749 | −0.1207 |
| 0.6022 | 0.00444 | 0.2031 | −0.0219 |
| 0.5804 | 0.00013 | 0.1913 | −0.0007 |
| 0.57968 | | | |

All steps go down, as promised. After these four rounds the error is below $$10^{-6}$$. The old ways took 68 presses or 19 halvings. One more round gives E = 0.579681, and nothing changes after that.

</details>

<details class="check" markdown="1">
<summary>Part (c): why the early moment is harder</summary>

$$K = \frac{e\sin E}{2(1 - e\cos E)}$$

At E = 0.2377 that is $$\tfrac{0.2277}{2 \cdot 0.0602} = 1.89$$. At E = 1.9114 it is $$\tfrac{0.9114}{2 \cdot 1.3231} = 0.344$$.

The good neighbourhood reaches about $$\tfrac1K$$ far: 0.53 in the first case and 2.9 in the second. For M = 0.01 the start 0.977 is 0.74 away from the solution, outside the good neighbourhood. The first rounds are slow there, and only the safe side makes sure that they arrive. For M = 1 the start is 0.06 away.

The reason is the slope. Near the Sun it is only a little more than 0.033, and a small slope below the line makes K large. In the sky this is the moment when the comet races.

</details>

<details class="check" markdown="1">
<summary>Part (d): the innocent start</summary>

At E = 0: f = −1 and f′ = 0.033. The step is $$\tfrac{1}{0.033} = 30.3$$. The next guess is nearly five full turns away, for a comet that is not yet a sixth of its orbit time under way.

The start 0 is on the wrong side, and it is the very place where the slope is smallest. Part (c) seemed to allow it, since 0 is only 1.91 away from the solution and $$\tfrac1K$$ is 2.9. But that K was made with the slope at the solution, 1.323. The slope at the start is forty times smaller. The rounds then stagger about: 30.3, −22.4, −9.8, −3.9, −0.6, 4.5. In this case they find the solution after 13 rounds, by luck. Nobody should build on that. For small M the same start works well, and so the program may pass all its tests and fail later.

</details>

<details class="check" markdown="1">
<summary>Part (e): where it is</summary>

cos 0.5797 = 0.8366, so the distance is 17.8 · (1 − 0.8090) = 3.40. The comet is 3.4 times as far from the Sun as the Earth is.

M = 0.05 is the part $$\tfrac{0.05}{2\pi} = 0.00796$$ of an orbit, and of 76 years that is 0.605 years, a little over seven months.

</details>

**Close.** The three methods have different prices. The key needs no thought and gets slow where its slope is near 1. Halving is slow everywhere, and it never fails. Newton is fast, if you give it a start that is safe. A program that follows a comet has to do this for thousands of moments, and then a safe start for *all* of them is the real solution.

{% include figure.html name="nw-comet" caption="Left: Kepler's curve for the comet, with the rounds from the safe start. Right: the first step from the start 0 leaves the picture, because the curve is nearly level there." %}

### Example 3: Off the usual path. The drain that has two answers

A round concrete pipe carries rain water away under a street. Running full it carries 300 litres a second. After a change in the street it has to carry 315. The water runs downhill in it with an open surface, as in a brook. The question is how deep it stands. The town allows it if the pipe is not quite full.

With the angle θ of the oil tank, the flow as a share of the flow of the full pipe is

$$q(\theta) = \frac{(\theta - \sin\theta)^{5/3}}{2\pi\,\theta^{2/3}}$$

(This is Manning's formula. For a channel of any shape the flow goes with the wet area to the power $$\tfrac53$$, divided by the length of the wetted wall to the power $$\tfrac23$$. In the wide channel of lesson 9.6 the area is b · h and the wall is nearly b, and what is left is $$b\,h^{5/3}$$. In the pipe the wet area is proportional to θ − sin θ, and the wetted wall to θ.) The pipe is 60 centimetres wide. We need q = 1.05.

**The wrong turn.** "A full pipe has q = 1, so the answer must be close to full. I start at θ = 2π," says the engineer. The program does what it always does:

| round | θ | q − 1.05 |
| --- | --- | --- |
| 1 | 6.2832 | −0.0500 |
| 2 | 5.8119 | −0.0015 |
| 3 | 5.7956 | −0.00001 |
| 4 | 5.7955 | 0.0000 |

Fast, clean, all digits. The depth is $$30\,(1 - \cos 2.8977) = 59.1$$ centimetres. "It just fits," says the report: nine millimetres of air.

**How to notice.** Look at the numbers of the first round again. At θ = 2π the share is 1. The program went to *less* water in the pipe and got *more* flow. The slope is negative there: q′(2π) = −0.106. How can a pipe carry more when there is less in it?

It can. In the last bit below the top, the water gets very little more room and a great deal more wall to rub against. So the flow has a highest value *before* the pipe is full. Draw it:

{% include figure.html name="nw-drain" caption="The flow in a round pipe against the depth, both as shares of the full pipe. The greatest flow comes at 94 per cent of the depth. A flow of 1.05 occurs at two depths, and a flow of 1.10 at none." %}

A level place, a curve that goes up and comes down again: so there are two solutions, one on each side of the top. The program found the one that was nearer to its start. That is all that Newton's method ever promises.

**The right way.** When the rain sets in, the pipe fills from below. It reaches q = 1.05 on the *rising* side first. Start there, at the half-full pipe or a little below. From θ = 3 the guesses are 4.4746, 4.7476, 4.8243, 4.8315 and 4.8316. The depth is

$$30\,(1 - \cos 2.4158) = 52.4 \text{ centimetres}$$

And the other solution? It exists, but the water does not stay there. Suppose a small wave makes it a little deeper. On the falling side a deeper pipe carries less. So the water piles up behind, gets deeper still, and the pipe runs full. A full pipe carries 1.00 and not 1.05. The rest comes up through the grating. On the rising side a small wave runs off by itself. **The sign of the slope at the solution said which of the two is real.**

**Two more surprises.** Someone starts at 5.3, close to the top. The slope there is −0.005, and the step goes to 10.4. The rounds end calmly at θ = 8.1348. The program prints the depth 30 (1 − cos 4.0674) = 48.0 centimetres, and that looks perfectly reasonable. But 8.13 is more than a full turn. There is no such pipe. The cosine has folded a nonsense angle back into a sensible depth. So test the unknown itself, and not only what you make of it.

Then the town plans for a heavier rain, 330 litres, q = 1.10. The program runs and runs: 5.00, 5.47, 4.79, 5.20, 6.61, 5.05, 5.57. It circles round the top. After a dozen rounds a guess comes too near to the level place and is thrown out to 20.7, and some rounds later the program stops with an error, because the angle has become negative. From other starts it settles at 8.336, beyond a full turn, and prints 45.5 centimetres. That is the nonsense of the paragraph above once more. The top is at 1.076. In the pipe there is no solution, and the pipe is too small. **When Newton wanders about a level place, the likeliest reason is that the curve does not reach the axis there.**

**Close.** What does the engineer write? "At 315 litres the water stands at 52 centimetres, 87 per cent. The pipe can carry this only with an open surface. If anything makes it run full, its capacity falls to 300 litres, and it will flood. Take the next size." The number came from the method. The decision came from the drawing. Put 4.8316 into the formula: q = 1.0500. ✓ And 5.7955 gives 1.0500 too, which is exactly why the test alone does not protect you.

## What people get wrong

1. **Stopping because f is small.** For $$x\,e^{-x}$$ at 10 the value is 0.0005, and the zero is 10 away. *How to notice:* f has a unit and a scale. Divide by the slope to get a distance.

2. **Stopping because the step is small.** At a double zero the steps are halved each time, and what is left is as large as the last step. *How to notice:* compare the last two steps. If the newer one is not very much smaller, the digits are not doubling.

3. **Taking the solution for the solution you wanted.** The method finds *a* zero. *How to notice:* you have not counted the zeros. Draw the curve, or look for changes of sign.

4. **Concluding that there is no solution because the rounds failed.** The start may be bad. *How to notice:* you tried one start. Look for a change of sign first.

5. **Concluding that there is a solution because the rounds stopped.** *How to notice:* put the result into the original equation, not into the one you made of it.

6. **The sign.** x + f ⁄ f′ in place of x − f ⁄ f′. *How to notice:* the first step goes away from the place where the sign changes, and the values of f grow.

7. **Degrees.** The derivative of sin is cos only in radians. With the calculator in degrees the guesses still go somewhere. *How to notice:* the digits do not double, or the result fails in a test by hand.

8. **An old slope, or the slope of another function.** Who changes f and forgets f′ gets rounds that creep. *How to notice:* the steps shrink by a fixed factor at a zero that is not double. This is the commonest mistake in programs, because the result is right in the end.

9. **Asking for more digits than there are.** Below the rounding error of f the guesses jitter. *How to notice:* the last digits change for ever, in no order. Stop when the step is as small as the last digits of x.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** One round for each. Give the new guess to four decimals.

- (a) x² − 7 = 0 from 3
- (b) x³ + x − 1 = 0 from 1
- (c) 3x − 12 = 0 from 100
- (d) ln x = 1 from 2
- (e) eˣ = 5 from 2
- (f) sin x = x ⁄ 2 from 2, in radians

<details class="check" markdown="1">
<summary>Solution</summary>

First bring each to the form f(x) = 0.

(a) f = 2, f′ = 6, and 3 − 0.3333 = 2.6667. ($$\sqrt7$$ is 2.6458.)

(b) f = 1, f′ = 3x² + 1 = 4, and 1 − 0.25 = 0.7500.

(c) f = 288, f′ = 3, and 100 − 96 = 4. For a straight line one round gives the solution, from anywhere.

(d) f = ln x − 1 = −0.30685, f′ = ½, and 2 + 0.6137 = 2.6137. (The solution is e.)

(e) f = eˣ − 5 = 2.3891, f′ = eˣ = 7.3891, and 2 − 0.3233 = 1.6767.

(f) f = sin x − x ⁄ 2 = −0.09070, f′ = cos x − ½ = −0.91615, and 2 − 0.0990 = 1.9010. Here f and f′ are both negative, so the step goes to the left.

**Check.** Each new guess should make f smaller in size. For (f): sin 1.9010 − 0.9505 = −0.0045, a twentieth of the old value. ✓

**Answer:** (a) 2.6667. (b) 0.7500. (c) 4. (d) 2.6137. (e) 1.6767. (f) 1.9010.

</details>

**2.** Machines that can only add and multiply still have to divide and to take roots.

- (a) Show that for x² − a = 0 the rule becomes $$\tfrac12\left(x + \tfrac ax\right)$$. Where have you met it?
- (b) Find the rule for the cube root of a, and use it for ∛20 from 3, two rounds.
- (c) For the reciprocal $$\tfrac1a$$ a student writes f = ax − 1. What does the rule become, and why is it useless? Show that $$f = \tfrac1x - a$$ gives x(2 − ax), without any division.
- (d) Use it for $$\tfrac17$$ from 0.1, three rounds.
- (e) Let the *miss* be 1 − ax. Show that in (c) the new miss is exactly the square of the old one. From which starts does the rule arrive?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$x - \tfrac{x^2 - a}{2x} = x - \tfrac x2 + \tfrac{a}{2x}$$, which is half of $$x + \tfrac ax$$. It is the Babylonian rule of lesson 5.6. It is thousands of years older than the derivative, and it is the same method.

(b) $$x - \tfrac{x^3 - a}{3x^2} = \tfrac13\left(2x + \tfrac{a}{x^2}\right)$$. From 3: $$\tfrac13(6 + 2.2222) = 2.7407$$. Then $$\tfrac13(5.4815 + 2.6626) = 2.7147$$. The true value is 2.7144.

(c) $$x - \tfrac{ax - 1}{a} = \tfrac1a$$. One round is enough, but the round *is* the division that the machine cannot do. With $$f = \tfrac1x - a$$ and $$f' = -\tfrac{1}{x^2}$$:

$$x + x^2\left(\frac1x - a\right) = 2x - ax^2 = x(2 - ax)$$

(d) 0.1 · 1.3 = 0.13. Then 0.13 · 1.09 = 0.1417. Then 0.1417 · 1.0081 = 0.142848. The true value is 0.142857.

(e) $$1 - a x(2 - ax) = 1 - 2ax + (ax)^2 = (1 - ax)^2$$. For (d) the misses are 0.3, 0.09, 0.0081, 0.0000656. They are squared exactly, so they go to 0 if the first is below 1 in size: $$\lvert 1 - ax \rvert < 1$$, which is 0 < x < $$\tfrac2a$$. For a = 7 a start of 0.3 has the miss −1.1. The next ones are 1.21 and 1.46, and it runs away.

**Check.** (d) after three rounds: 7 · 0.142848 = 0.999936, and 1 − 0.999936 = 0.000064, near the predicted 0.0000656. ✓

**Answer:** (a) The Babylonian rule. (b) $$\tfrac13\left(2x + \tfrac{a}{x^2}\right)$$; 2.7407 and 2.7147. (c) The first form divides by a. (d) 0.13, 0.1417, 0.142848. (e) From every start between 0 and $$\tfrac2a$$.

</details>

**3.** Four programs solve four equations. Each prints its last guesses. Say what kind of method, or of zero, is behind each list, and how many decimals of the last number you would trust.

- (A) 1.5, 1.25, 1.125, 1.1875, 1.21875
- (B) 0.7640, 0.7221, 0.7504, 0.7314, 0.7442
- (C) 0.750000, 0.739111, 0.739085, 0.739085
- (D) 3.5000, 3.2500, 3.1250, 3.0625, 3.03125

<details class="check" markdown="1">
<summary>Solution</summary>

Take the steps, and divide each by the one before it.

(A) −0.25, −0.125, 0.0625, 0.03125. The size of each step is half of the one before, but the direction changes without any pattern. A tangent does not behave like that. This is halving. The last interval reaches 0.03 to each side, so not even the second decimal is safe: 1.22 ± 0.03.

(B) −0.0419, 0.0283, −0.0190, 0.0128. The quotient is −0.67 every time. This is a key pressed again and again, with a slope of −0.67 at the solution. By lesson 9.14 what is left is at most $$\tfrac{0.67}{1 - 0.67} = 2$$ times the last step, and as the sign changes it is less than the last step. One decimal: 0.74 ± 0.01.

(C) −0.010889, −0.000026, 0.000000. This is Newton. What is left is about K times the square of the last visible step, below $$10^{-9}$$. All six decimals.

(D) −0.25, −0.125, −0.0625, −0.03125. The quotient is ½ and the direction never changes. That is Newton at a double zero. What is still to go is as much as the last step, so the true zero is near 3.0000, and the last number has an error of 0.03 in spite of its five decimals. (Halving could print the same list, if it kept the lower half every time. Then the zero lies between 3.00 and 3.06, and the last number is again wrong by up to 0.03.)

**Check.** (B) and (C) solve the same equation, cos x = x, with the solution 0.739085. The last value of (B) is off by 0.0051, less than its last step 0.0128. ✓

**Answer:** (A) halving, 1.2. (B) a key with the slope −0.67, 0.7. (C) Newton, all six. (D) a double zero, near 3.0.

</details>

**4.** The figure shows $$f(x) = \tfrac16(x + 3)(x - 1)(x - 4)$$ and six starts, A at −5, B at −1.2, C at 0, D at 2.6, E at 3 and F at 6.

{% include figure.html name="nw-starts" caption="A cubic with the zeros −3, 1 and 4, and six starts on the axis." %}

- (a) Without computing: which starts are on a safe side? Where do they end?
- (b) Decide for the other starts from the drawing where the first tangent goes.
- (c) Compute the first round for B, D and E. Which zero does each start find? Is it the nearest one?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) F: the curve rises and bends upwards there, and f is positive. It goes down to 4. A: the curve is below the axis and bends downwards, so f and f″ are both negative. It goes up to −3. The curve is a cubic, so its bend changes sign once, at $$x = \tfrac23$$, the mean of the three zeros. C at 0 is on the piece that bends downwards, with f = 2 above the axis. So it is not on a safe side, but it is steep there and near the zero 1.

(b) C goes to a point just beyond 1 and then settles at 1. B is just to the right of the hilltop, on the falling side. Its tangent is nearly level and falls to the right, so it goes far to the right. D is just to the left of the bottom of the valley. Its tangent falls slightly to the right, and it is below the axis, so it goes far to the left. E is just to the right of that bottom, below the axis on the rising side, so it goes to the right.

(c) With $$f' = \tfrac16(3x^2 - 4x - 11)$$:

- B: f(−1.2) = 3.432 and f′ = −0.3133. The guess is −1.2 + 10.953 = 9.75. From there it comes down on the safe side to 4. The nearest zero is −3.
- D: f(2.6) = −2.0907 and f′ = −0.1867. The guess is 2.6 − 11.2 = −8.6. From there it goes up to −3. The nearest zeros are 4 and 1, and both are missed.
- E: f(3) = −2 and f′ = $$\tfrac23$$. The guess is 6, which is F. It ends at 4.

**Check.** D: $$\tfrac16 \cdot 5.6 \cdot 1.6 \cdot (-1.4) = -2.0907$$. ✓

**Answer:** (a) A to −3, F to 4. (c) B to 4, D to −3, E to 4. A start does not find the nearest zero, but the one that its tangents lead to.

</details>

**5.** Five notes from a homework folder. What is wrong in each of them?

- (1) "x² = 5. So f = x² − 5, and from 2 I get $$2 + \tfrac{-1}{4} = 1.75$$."
- (2) "x = cos x. From 1: $$1 - \tfrac{\cos 1}{-\sin 1} = 1.64$$."
- (3) "x³ = 0.001. From x = 0 the method fails, so there is no solution."
- (4) "The tank again: sin 2 = 0.0349, so f(2) = 2 − 0.0349 − 1.5708 = 0.3943."
- (5) "x⁵ = 0. From 1 I got 0.8, 0.64, 0.512, 0.4096. The method doubles the digits, so after ten rounds I shall have a thousand of them."

<details class="check" markdown="1">
<summary>Solution</summary>

(1) The sign. The rule is minus f over f′: $$2 - \tfrac{-1}{4} = 2.25$$. The test: 1.75² is 3.06, further from 5 than 2² was.

(2) The equation was not brought to one side. The note has used f = cos x, which is 0 at $$\tfrac\pi2$$, and that is where it will end. With f = x − cos x and f′ = 1 + sin x it is $$1 - \tfrac{0.4597}{1.8415} = 0.7504$$.

(3) At 0 the slope of x³ is 0, and there the rule divides by 0. That says something about the start and nothing about the equation. The solution is 0.1.

(4) The calculator is in degrees. In radians sin 2 = 0.9093 and f(2) = −0.4801.

(5) The zero is five-fold. The slope is 0 at the solution, and the error is multiplied by $$\tfrac45$$ in each round: $$x - \tfrac{x^5}{5x^4} = \tfrac45 x$$. After ten rounds the error is $$0.8^{10} = 0.107$$. There is not even one correct decimal.

**Check.** (2): at 1 the value of x − cos x was 0.4597, and at 0.7504 it is 0.7504 − 0.7314 = 0.0190. ✓ (The solution is 0.739085, as in Problem 3.)

**Answer:** (1) sign, (2) f was not brought to one side, (3) level start, (4) degrees, (5) a zero that counts five times.

</details>

### In the wild

**6.** A farmer ties a goat to a post on the edge of a round meadow with a radius of 10 metres. It is to have exactly half of the grass. How long must the rope be?

The rope and the edge of the meadow meet at two points. Let a be the angle at the post between the lines to these two points. Then the rope has the length $$20\cos\tfrac a2$$, and the goat reaches the area

$$100\,(\pi + a\cos a - \sin a)$$

- (a) Guess first. The farmer thinks of 10 metres, the radius. Which share of the grass would that be?
- (b) Show that half of the grass means sin a − a cos a = $$\tfrac\pi2$$, and that the slope of the left side is a sin a.
- (c) Solve from a = 2 to six decimals, and give the length of the rope.
- (d) A knot takes up some rope, and the length is right only to 10 centimetres. How much does the share change?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) For a rope of 10: cos(a ⁄ 2) = ½, so a = $$\tfrac{2\pi}{3} = 2.0944$$. The area is 100 (3.1416 − 1.0472 − 0.8660) = 122.8, and the meadow has 314.2. That is 39 per cent. The rope must be longer.

(b) 100 (π + a cos a − sin a) = 50π gives sin a − a cos a = $$\tfrac\pi2$$. By the product rule the slope is cos a − cos a + a sin a = a sin a.

(c) From a = 2: f = 0.90930 + 0.83229 − 1.57080 = 0.17079, f′ = 1.81859, step −0.09392, a = 1.90608. Then f = 0.000699, f′ = 1.79995, step −0.000388, a = 1.905696. The next step is only $$-1.3 \cdot 10^{-8}$$. The rope is

$$20\cos 0.952848 = 11.587 \text{ metres}$$

(d) The share is $$\tfrac{1}{\pi}(\pi + a\cos a - \sin a)$$, with the rate $$-\tfrac{a\sin a}{\pi} = -0.573$$ against a. The rope has the rate −10 sin(a ⁄ 2) = −8.15 against a. So 0.1 metres of rope are 0.0123 of a, and 0.0070 of the share. The goat has 49.3 or 50.7 per cent of the grass in place of 50, and will not notice.

**Check.** On the safe side? Between 0 and 2 the slope a sin a grows, so the curve bends upwards, and f(2) is positive. ✓ All guesses come down.

**Answer:** (a) 39 per cent. (c) a = 1.905696, 11.59 metres. (d) By about 0.7 per cent of the meadow.

{% include figure.html name="nw-goat" caption="The meadow and the circle that the goat can reach. The rope is longer than the radius of the meadow, because the goat's circle hangs over the edge." %}

</details>

**7.** Somebody has paid 100 euros into a savings plan at the end of each month for seven years, 84 payments. The bank pays out 10,000 euros. Which monthly rate r was that? With interest the payments are worth

$$100 \cdot \frac{(1 + r)^{84} - 1}{r}$$

- (a) To get rid of the fraction, multiply by r. Show that r solves $$F(r) = (1 + r)^{84} - 1 - 100r = 0$$. Which solution of this equation is nonsense, and where does it come from?
- (b) Start at r = 0.001, "a tenth of a per cent, something small". Do two rounds. Where do they lead?
- (c) Where is F lowest? What does that say about a good start?
- (d) Use the parabola of lesson 9.10 to find a start by hand: for small r, $$(1 + r)^{84} \approx 1 + 84r + 3{,}486r^2$$. Then do two rounds.
- (e) What is the rate for a year?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Set the worth equal to 10,000, divide by 100 and multiply by r. The result has the solution r = 0: 1 − 1 − 0 = 0. But at the rate 0 the plan pays out 8,400, not 10,000. This zero was brought in by the multiplication with r.

(b) F(0.001) = −0.012417 and F′(r) = 84(1 + r)⁸³ − 100 = −8.734. The step is −0.001422, and r is −0.000422. The next round gives −0.000032. The rounds go to 0, to the nonsense. The program reports "0.0000 per cent", with all digits correct.

(c) F′ = 0 where $$(1 + r)^{83} = \tfrac{100}{84} = 1.1905$$, so 83 ln(1 + r) = 0.17435 and r = 0.0021. F bends upwards everywhere. It is 0 at 0, falls until 0.0021 and rises again. The true solution is to the right of the valley. Every start to the right of it is safe, and the start in (b) was to the left of the valley.

(d) 1 + 84r + 3,486r² − 1 − 100r = 0 gives 3,486 r = 16 and r = 0.00459. With this start F = 0.010141 and F′ = 22.844, so r = 0.004146. The next round gives F = 0.000988, F′ = 18.419 and r = 0.004092. That is 0.409 per cent a month.

(e) $$1.004092^{12} = 1.0502$$, so 5.02 per cent a year.

**Check.** $$1.0040916^{84} = 1.40916$$, and $$100 \cdot \tfrac{0.40916}{0.0040916} = 10{,}000$$. ✓

**Answer:** (a) r = 0, from the multiplication. (b) To 0. (c) At 0.0021; start to the right of it. (d) 0.409 per cent a month. (e) 5.02 per cent.

{% include figure.html name="nw-saver" caption="The curve F has two zeros. The left one, at 0, was brought in when both sides were multiplied by r. A start to the left of the valley runs into it." %}

</details>

**8.** A drop of vinegar falls into a tub of pure water. The acid that arrives is $$10^{-6}$$ mole in each litre. How acid is the water? The chemist needs the number h of moles of hydrogen ions in a litre. For acetic acid it solves

$$\begin{aligned} h^3 &+ 1.8 \cdot 10^{-5}h^2 - 1.801 \cdot 10^{-11}h \\[4pt] &- 1.8 \cdot 10^{-19} = 0 \end{aligned}$$

- (a) A program starts at h = 0 and stops "when the step is smaller than 0.000001". Do its first round. What does it report?
- (b) Measure h in millionths: h = 10⁻⁶ x. Show that x solves $$x^3 + 18x^2 - 18.01x - 0.18 = 0$$.
- (c) Solve that from x = 1, two rounds.
- (d) The pH is −log₁₀ h. What is it? What would the program of (a) have made of its number?
- (e) Give the program a better rule for stopping.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) f(0) = $$-1.8 \cdot 10^{-19}$$ and f′(0) = $$-1.801 \cdot 10^{-11}$$. The new guess is $$0 - \tfrac{1.8 \cdot 10^{-19}}{1.801 \cdot 10^{-11}} = -10^{-8}$$, nearly. The step is a hundredth of a millionth, smaller than the bound, so the program stops after one round and reports $$h = -10^{-8}$$. A negative number of ions.

(b) Put in h = 10⁻⁶ x. The four terms get the factors 10⁻¹⁸, 1.8 · 10⁻¹⁷, 1.801 · 10⁻¹⁷ and 1.8 · 10⁻¹⁹. Divide by 10⁻¹⁸.

(c) f(1) = 1 + 18 − 18.01 − 0.18 = 0.81 and f′(1) = 3 + 36 − 18.01 = 20.99. So x = 0.9614. Then f = 0.0312 and f′ = 19.374, and x = 0.95980.

(d) h = 9.598 · 10⁻⁷, and pH = 6 − log₁₀ 0.9598 = 6.018. Pure water has 7. The program in (a) would ask for the logarithm of a negative number and stop with an error, if you are lucky.

(e) Compare the step with x itself: stop when it is smaller than a millionth *of the guess*. "Small" always needs an answer to the question: against what? Best of all, choose units in which the answer is about 1, as in (b). Then both kinds of rule work. The start has to go as well. With the better rule and the old start 0 the program runs on to $$-9.9 \cdot 10^{-9}$$, a true zero of the cubic, with all its digits, and still nonsense. A safe start is h = 10⁻⁶, where all the acid has split: f is positive there and the curve bends upwards.

**Check.** The cubic has three zeros. f(0) is negative and f(1) positive, so there is one between 0 and 1. The two others are negative (−0.0099 and −18.95) and mean nothing here. The program of (a) was on its way to one of them. ✓

**Answer:** (a) −10⁻⁸ after one round. (c) 0.9598. (d) 6.02. (e) A step small against the guess.

</details>

**9.** Strike a metal bar that lies loosely on two strings, as in a glockenspiel. It bends to and fro in several patterns at once, and each of them gives a tone. The theory of bending says: the patterns belong to the positive solutions of

$$\cos x \cdot \cosh x = 1$$

and the pitch of each tone, in swings per second, is proportional to x².

- (a) Why must every large solution lie close to a zero of the cosine? Give a start for the first three.
- (b) Two forms are on offer: f = cos x cosh x − 1 and g = cos x − $$\tfrac{1}{\cosh x}$$. Do one round for each from $$x = \tfrac{3\pi}{2}$$. Use cosh 4.71239 = 55.6634.
- (c) A careless start for the first tone is x = 4. The form f leads to 10.66 and g to 4.87. Explain the difference with the slopes 2.83 and 0.793 and the values −18.85 and −0.690.
- (d) The solutions are 4.7300, 7.8532 and 10.9956. How do the tones relate to each other? A string gives 1 : 2 : 3.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) cos x = $$\tfrac{1}{\cosh x}$$, and for large x the right side is nearly 0. So the starts are $$\tfrac{3\pi}{2} = 4.712$$, $$\tfrac{5\pi}{2} = 7.854$$ and $$\tfrac{7\pi}{2} = 10.996$$. (Near $$\tfrac\pi2$$ there is no solution: cosh is still small there, and the two sides do not meet.)

(b) At $$\tfrac{3\pi}{2}$$ the cosine is 0 and the sine is −1.

- f = −1, and f′ = −sin x cosh x + cos x sinh x = 55.6634. The guess is 4.71239 + 0.01797 = 4.73035.
- g = −0.017965, and g′ = −sin x + $$\tfrac{\sinh x}{\cosh^2 x}$$ = 1.01796. The guess is 4.71239 + 0.01765 = 4.73004.

The solution is 4.730041. The second form has six digits after one round and the first has four.

(c) The steps are $$\tfrac{18.85}{2.83} = 6.66$$ and $$\tfrac{0.690}{0.793} = 0.87$$. In f the cosh multiplies everything and makes the curve swing up and down more and more wildly, with a valley near 4. In g it is gone, and what remains is a cosine with a small correction, which is nearly straight near its zeros. It is the same equation, and one form sends you to the third tone when you asked for the first.

(d) The squares are 22.37, 61.67 and 120.90, which are as 1 to 2.76 to 5.40. These are no whole numbers. That is why a bar sounds like a bell and not like a string. Makers of marimbas cut an arch into the bar until the second tone is exactly 4 times the first.

**Check.** 1 ⁄ cosh 4.73004 = 0.01765, and cos 4.73004 = 0.01765. ✓

**Answer:** (a) Because $$\tfrac{1}{\cosh x}$$ is nearly 0 there. (b) 4.73035 and 4.73004. (c) The first form is nearly level at 4. (d) 1 : 2.76 : 5.40.

{% include figure.html name="nw-bar" caption="The equation of the bar as the meeting of two curves. The faint one falls so fast that the solutions lie almost at the zeros of the cosine." %}

</details>

**10.** A small computer on a bicycle measures the power P of the rider in watts and shows the speed v on a level road, in metres per second. On a level road in still air

$$P = 0.2v^3 + 4v$$

- (a) Solve for P = 200 from v = 8, two rounds.
- (b) A second later the rider gives 230 watts. The programmer starts from the last speed and does a single round. How large is the error? The solution is 9.8414.
- (c) Why does this work so well, second after second?
- (d) Downhill the slope of the road pulls, and the equation becomes $$P = 0.2v^3 - 30v$$. The rider stands at the top, v = 0, and gives 50 watts. Show what the display says after the first round, and why more rounds do not help.
- (e) Find a start that is safe for this hill, whatever P is, and explain why.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) f = 0.2v³ + 4v − 200 and f′ = 0.6v² + 4. From 8: f = −65.6, f′ = 42.4, v = 9.547. Then f = 12.23, f′ = 58.69, v = 9.339. (The solution is 9.334, which is 33.6 kilometres an hour.)

(b) From 9.3344: f = −30, f′ = 56.28, so v = 9.8675. The error is 0.026 metres per second, less than a tenth of a kilometre an hour.

(c) The solution moves little from one second to the next, so the old one is an excellent start. The error of one round is K times the square of the change. Here $$K = \tfrac{1.2v}{2(0.6v^2 + 4)}$$ is about 0.1, and the change was 0.51. This is called a warm start. Programs that follow something from moment to moment live on it.

(d) f = 0.2v³ − 30v − 50. At 0: f = −50, f′ = −30, and v = −1.67. The display says that the rider goes backwards. More rounds settle at −1.70, which is a solution of the cubic and none of the ride. The slope at 0 is negative, because at low speed the hill gives more than the air takes. The curve first goes down, to a valley at $$v = \sqrt{50} = 7.07$$, and the solution lies beyond it.

(e) For v > 0 the curve bends upwards, f″ = 1.2v. To the right of the valley it rises. So every start that lies to the right of the solution is safe, for example v = 20, where f = 1,600 − 600 − P is positive for every P below 1,000. From there: 15.48, 13.48, 13.03, 13.008.

**Check.** (e) $$0.2 \cdot 13.008^3 - 30 \cdot 13.008 = 440.2 - 390.2 = 50.0$$. ✓

**Answer:** (a) 9.547 and 9.339. (b) 9.8675, an error of 0.026. (d) −1.67. (e) v = 20, or any speed that is surely too high.

{% include figure.html name="nw-bike" caption="Downhill: the power that is needed at each speed, minus the 50 watts of the rider. From the start 0 the tangent leads backwards. From a speed that is surely too high it leads down to the solution." %}

</details>

### Stretch

**11.** A zero is m-fold if $$f(x) = (x - r)^m\,h(x)$$ with h(r) not 0.

- (a) Take h = 1 first. Show that every round multiplies the error by $$1 - \tfrac1m$$.
- (b) A program gives the errors 0.0904, 0.0606, 0.0405, 0.0271. What is m?
- (c) Show for h = 1 that the rule $$x - m\,\tfrac{f}{f'}$$ arrives in one round. What happens with it at a simple zero, for m = 2?
- (d) Show that $$u = \tfrac{f}{f'}$$ has a simple zero at r, whatever m is.
- (e) $$x^3 - 3x + 2$$ has a double zero at 1. A computer knows f only up to about $$2 \cdot 10^{-16}$$. How closely can it find the zero? What does that mean for its sixteen digits?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) With e = x − r: $$\tfrac{f}{f'} = \tfrac{e^m}{m e^{m - 1}} = \tfrac em$$. The new error is $$e - \tfrac em$$.

(b) The quotients are 0.670, 0.668 and 0.669, so $$1 - \tfrac1m = \tfrac23$$ and m = 3.

(c) $$e - m \cdot \tfrac em = 0$$. At a simple zero f ⁄ f′ is nearly e, so with m = 2 the new error is about e − 2e = −e. The guesses jump from one side to the other and never arrive. Use the factor only if you have seen the slow approach.

(d) Differentiate: $$f' = (x - r)^{m - 1}\bigl(m\,h + (x - r)h'\bigr)$$. So

$$u = (x - r) \cdot \frac{h}{m\,h + (x - r)h'}$$

and at r the second factor is $$\tfrac1m$$, not 0. Newton's rule for u doubles the digits again. The price is that it needs f″.

(e) Near 1, f ≈ 3(x − 1)², since x + 2 ≈ 3. For the computer f is 0 as soon as $$3e^2 < 2 \cdot 10^{-16}$$, so $$e < 8 \cdot 10^{-9}$$. It can find the zero to about 8 digits and no better, whatever it does with the values of f. (Only somebody who *knows* that the zero is double has a way out: solve f′ = 0 instead. There the 1 is a simple zero.) **At a double zero half of the digits are lost**, and at a triple one two thirds. For the same reason such zeros are fragile. If the 2 becomes 2.0001, the double zero is gone.

**Check.** (b) $$0.0904 \cdot \left(\tfrac23\right)^3 = 0.0268$$, near the last value. ✓

**Answer:** (b) 3. (c) It jumps to and fro. (e) To about $$10^{-8}$$: half of the digits.

</details>

**12.** The secant method takes the last two guesses x and y and uses the slope of the line through their two points in place of f′.

- (a) Write down its rule. Show that for f = x² − a it becomes $$\tfrac{xy + a}{x + y}$$.
- (b) Let r = √a. Show that the new error is exactly $$\tfrac{(x - r)(y - r)}{x + y}$$. Compare it with Newton's error for the same equation.
- (c) In general the new error is about K times the product of the two errors before it. Let dₙ be the number of digits of K · eₙ, that is −log₁₀ of it. What rule do the dₙ obey? Which numbers of Stage 5 is that?
- (d) By which factor does the number of digits grow in each round?
- (e) A value of f costs a minute of computing time, and one of f′ costs another minute. Which method gets further in an hour?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$y - f(y) \cdot \tfrac{y - x}{f(y) - f(x)}$$. For x² − a the slope is $$\tfrac{y^2 - x^2}{y - x} = x + y$$, so

$$y - \frac{y^2 - a}{x + y} = \frac{xy + a}{x + y}$$

(b) Subtract r and use a = r²:

$$\begin{aligned} \frac{xy + r^2}{x + y} - r &= \frac{xy - rx - ry + r^2}{x + y} \\[4pt] &= \frac{(x - r)(y - r)}{x + y} \end{aligned}$$

Newton is the case x = y: $$\tfrac{(x - r)^2}{2x}$$. The secant method multiplies the last error by the one before it, and not by itself.

(c) $$K e_{n + 1} \approx (K e_n)(K e_{n - 1})$$. Logarithms turn that into $$d_{n + 1} = d_n + d_{n - 1}$$. This is the rule of the Fibonacci numbers in lesson 5.6.

(d) By lesson 5.6 the quotient of neighbours goes to the golden ratio 1.618. After many rounds each round multiplies the number of digits by that.

(e) In two minutes Newton does one round and doubles the digits. The secant method does two rounds, since each needs only one new value, and has the factor $$1.618^2 = 2.618$$. So the secant method wins, if f′ is as dear as f.

**Check.** For Newton's cubic from 2 and 2.1 the errors are 0.00030, 0.00000092 and $$1.6 \cdot 10^{-10}$$. With K = 0.563: $$0.563 \cdot 0.00030 \cdot 0.00000092 = 1.6 \cdot 10^{-10}$$. ✓

**Answer:** (b) The product of the two errors over x + y. (c) dₙ₊₁ = dₙ + dₙ₋₁, Fibonacci. (d) 1.618. (e) The secant method.

</details>

**13.** x² + 1 = 0 has no real solution, and the rule wanders for ever. There is order in it.

- (a) Show that the rule is $$x \to \tfrac12\left(x - \tfrac1x\right)$$.
- (b) Write x = cot φ, with φ between 0 and π. Show that the new guess is cot 2φ. (Lesson 6.8 has sin 2φ and cos 2φ.)
- (c) Which positive start gives the guess 0 after one round, so that the second round has to divide by zero? Find a start that comes back to itself after three rounds.
- (d) Two computers start at 0.5 and at 0.5001. How long do they agree? Think of the angles.
- (e) Now start at the complex number 1 + i, with the same rule. Do two rounds. Where does it go?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$x - \tfrac{x^2 + 1}{2x} = \tfrac x2 - \tfrac{1}{2x}$$.

(b)

$$\begin{aligned} \frac12\left(\frac{\cos\varphi}{\sin\varphi} - \frac{\sin\varphi}{\cos\varphi}\right) &= \frac{\cos^2\varphi - \sin^2\varphi}{2\sin\varphi\cos\varphi} \\[4pt] &= \frac{\cos 2\varphi}{\sin 2\varphi} \end{aligned}$$

**Every round doubles an angle**, and a full half turn π may be left out, since the cotangent repeats after π. That is all that the wild numbers hide.

(c) A guess of 0 is fatal, and it belongs to φ = $$\tfrac\pi2$$. One round earlier the angle was $$\tfrac\pi4$$, with cot = 1: from 1 the rule gives 0 and then nothing. For a circle of three, 8φ must be φ plus a multiple of π: φ = $$\tfrac\pi7$$. The guesses are 2.0765, 0.7975, −0.2282 and 2.0765 again.

(d) The slope of φ = arccot x at 0.5 is $$-\tfrac{1}{1 + 0.25} = -0.8$$, so the two angles differ by 0.00008. The difference doubles in each round. After 10 rounds it is 0.08, after 14 rounds 1.3, and then the two have nothing in common any more. A computer with sixteen digits loses them all in the same way, after about 50 rounds. What it prints then is noise.

(e) $$\tfrac{1}{1 + i} = \tfrac{1 - i}{2}$$, so the first guess is $$\tfrac12\left(1 + i - \tfrac{1 - i}{2}\right) = 0.25 + 0.75i$$. The next one is −0.075 + 0.975i, and the one after it 0.0017 + 0.9973i. It goes to i, with doubling digits. The equation has solutions, as Stage 7 taught. A start on the real line can never leave that line, and it lies exactly midway between i and −i.

**Check.** (b) at x = 0.5: φ = arccot 0.5 = 1.10715, and cot 2.21430 = −0.75, which is $$\tfrac12(0.5 - 2)$$. ✓

**Answer:** (b) Doubling the angle. (c) 1; and cot $$\tfrac\pi7$$ = 2.0765. (d) About 14 rounds. (e) To i.

{% include figure.html name="nw-angle" caption="Left: the guesses for x² + 1 from the start 0.5, one after the other, without any visible order. Right: the angles that belong to them. Each is twice the one before, with half turns left out." %}

</details>

## In a paper

Chris Lomont, "Fast Inverse Square Root", a note of twelve pages, first written in February 2003.

**The code.** On an internet forum for game programmers Lomont found five lines that compute $$\tfrac{1}{\sqrt x}$$. A game needs this number all the time: to give an arrow in space the length 1, one divides it by the root of a sum of squares. The lines in the note are, with its comments:

```c
float xhalf = 0.5f*x;
int i = *(int*)&x;       // get bits for floating value
i = 0x5f3759df - (i>>1); // gives initial guess y0
x = *(float*)&i;         // convert bits back to float
x = x*(1.5f-xhalf*x*x);  // Newton step, repeating increases accuracy
```

There is no root in it and no division. Lomont measured that it was "roughly 4 times faster" than the obvious way, and that its result is never wrong by more than 0.175228 per cent. He asks three questions: "1) how does it work, 2) can it be improved, and 3) what bit master designed such an incredible hack?" The first two are for us.

**The last line is this lesson.** Let y be the number that we want. The note says:

> Define f(y) = 1/y² − x. Then the value we seek is the positive root of f(x). Newton's root finding method, given a suitable approximation yₙ to the root, gives a better one yₙ₊₁

(The second f(x) should be f(y). In the last line of the code x is no longer the input. It has become the guess.) With $$f' = -\tfrac{2}{y^3}$$ the rule is

$$\begin{aligned} y_{\text{new}} &= y + \frac{y^3}{2}\left(\frac{1}{y^2} - x\right) \\[4pt] &= \frac y2\,(3 - x y^2) \end{aligned}$$

That is the last line, to the letter. The choice of f is Step 6 at its best. With f = xy² − 1 the rule would contain a division by y. This form needs only products and one subtraction, like the reciprocal in Problem 2.

**The start is a logarithm in disguise.** What is the mysterious third line? A computer stores a number as $$x = (1 + M) \cdot 2^e$$, with M between 0 and 1. It writes e + 127 and then M, one after the other. Read as *one* whole number, and divided by $$2^{23}$$, this is

$$\text{code}(x) = e + 127 + M$$

Take the powers of two. The code of 1 is 127, of 2 it is 128, of 4 it is 129. So code − 127 is the logarithm to the base 2, exactly at the powers of two, and with straight lines in between. We want $$y = x^{-1/2}$$, so $$\log_2 y = -\tfrac12\log_2 x$$. In codes that is

$$\text{code}(y) \approx 190.5 - \tfrac12\,\text{code}(x)$$

since $$127 + \tfrac{127}{2} = 190.5$$. "i>>1" halves the code. And 0x5f3759df, divided by $$2^{23}$$, is 190.4324. One subtraction, and a power law has been computed from the ruler of lesson 4.7.

**By hand, for x = 16.** 16 = 1 · 2⁴ has the code 131. Then 190.4324 − 65.5 = 124.9324. So e = −3 and M = 0.9324, and

$$y_0 = \frac{1.9324}{8} = 0.24155$$

The note has 0.241553. The truth is 0.25, so the start is 3.4 per cent too small. One round:

$$\begin{aligned} y_1 &= \frac{0.24155}{2}\,(3 - 16 \cdot 0.24155^2) \\[4pt] &= 0.120775 \cdot 2.06646 = 0.24958 \end{aligned}$$

Now it is 0.17 per cent too small. This works equally well for a millionth and for a billion, because the code has taken the size out.

**How the error is squared.** Measure the error as a share: $$y = \tfrac{1 + \delta}{\sqrt x}$$. Then xy² = (1 + δ)², and the rule gives $$\tfrac{1 + \delta}{2\sqrt x}\bigl(3 - (1 + \delta)^2\bigr)$$. Multiply out:

$$\text{new share of error} = -\tfrac32\delta^2 - \tfrac12\delta^3$$

There is no x in it. For the worst start of the code, δ = −0.034376, this is −0.0017726 + 0.0000203 = −0.0017523. The note measured 0.175228 per cent over all the numbers that such a computer knows. ✓

{% include figure.html name="nw-fast" caption="Left: the relative error of the start, for x from 1 to 4, and after one round of Newton. From 4 on the pattern repeats. Right: what one round makes of a relative error. A start that is too large costs a little more than one that is too small by the same share." %}

**The question that the note leaves open.** Lomont looked for a better constant. With a page of calculus and a numerical search he found the one whose *start* has the smallest worst error, 0x5f37642f. Then came a surprise. After one round it was *worse* than the old one. He searched by trial and found 0x5f375a86, which is best after one round. The note ends:

> A final question is to analyze why the best initial approximation to the answer is not the best after one Newton iteration.

You can answer it with the line above. The square treats +δ and −δ alike. The cube does not. Compute the worst starts on both sides, and send them through one round. All numbers are per cents:

| constant | too small | too large | after one round |
| --- | --- | --- | --- |
| …59df | 3.4376 | 3.3960 | 0.1752 and 0.1749 |
| …642f | 3.4213 | 3.4213 | 0.1736 and 0.1776 |
| …5a86 | 3.4365 | 3.3976 | 0.1751 and 0.1751 |

The constant of the calculus has the two sides equal *before* the round. Then the side that is too large comes out worse. To have them equal *after* the round, the start must lean a little to the small side. The third constant does exactly that, and the old one very nearly does. Whoever chose it knew this, or had tried it out.

**A slip to find.** The note works the example x = 16 as well, in the notation of the machine. It says that the mantissa "is 0xb759df - 0x4000000 = 0x7759DF". In this notation each place is worth 16 times the next. The second number has one place more than the first, so it is larger, and the difference would be negative. There is one zero too many: 0x400000 is right, and then the result is right too.

**Work it.**

- (a) Do the start and one round for x = 3. The code of 3 = 1.5 · 2¹ is 128.5. How large are the two errors?
- (b) Predict the worst error after *two* rounds. The note has 4.66 · 10⁻⁴ per cent.
- (c) How bad may a start be? For which δ does the new guess become 0 or negative?
- (d) Let the start be too small by at most a and too large by at most b. Show that the errors after one round are equal if a − b is about $$\tfrac{s^2}{3}$$, where s is the size of both. Test it on the third constant.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 190.4324 − 64.25 = 126.1824, so e = −1 and M = 0.1824, and y₀ = 0.5912. One round: $$0.2956 \cdot (3 - 3 \cdot 0.34952) = 0.2956 \cdot 1.95144 = 0.57685$$. The truth is 0.57735. The start is 2.4 per cent too large, and the new guess is 0.09 per cent too small. It is too small although the start was too large: the new error is negative for every δ above −3.

(b) $$\tfrac32 \cdot 0.0017523^2 = 4.606 \cdot 10^{-6}$$, which is 4.6 · 10⁻⁴ per cent. The measured value is a little larger, because the machine rounds each result to about seven digits, and its own rounding error is by now nearly visible.

(c) The new guess has the factor 3 − (1 + δ)². It is 0 for 1 + δ = √3. So a start that is 73 per cent too large gives 0, and a larger one gives a negative guess. On the other side there is no such limit: from a start far too small each round multiplies by about 1.5, and it arrives in the end. This is the safe side.

(d) Too small means δ = −a, with the new error $$\tfrac32a^2 - \tfrac12a^3$$ in size. Too large means δ = b, with $$\tfrac32b^2 + \tfrac12b^3$$. They are equal if

$$\tfrac32(a - b)(a + b) = \tfrac12(a^3 + b^3)$$

With a and b both near s that is $$\tfrac32(a - b) \cdot 2s = \tfrac12 \cdot 2s^3$$, so $$a - b = \tfrac{s^2}{3}$$. For s = 0.0342 it is 0.00039. The third constant has 0.034365 − 0.033976 = 0.00039. ✓

</details>

**Four things for a reader.**

- **Look for the equation behind an update rule.** A line like x = x·(1.5 − ½·a·x·x) is Newton for some f. Ask which number is left unchanged by it, and you have the solution.
- **A strange constant is the answer to a question.** Take it apart in the units of the thing it is subtracted from.
- **Best before a step is not best after it.** If a result goes through a further step, optimise what comes out at the end.
- **A measured table is a test for your formula.** Compute one of its numbers by hand before you believe either.

## In code

Optional. Nothing later depends on it.

The program has the bare rule and the rule with a net from Step 5. It uses both on the oil tank, and then it makes the whole stick: the depth in centimetres for eight levels, always from the same start, the half-full tank.

```python
"""Newton's method with a net, and a stick for the oil tank."""
from math import cos, pi, sin


def newton(f, slope, x, rounds=60):
    """The bare rule. Returns all guesses."""
    guesses = [x]
    for _ in range(rounds):
        step = f(x) / slope(x)
        if abs(step) <= 1e-12 * abs(x):
            break
        x -= step
        guesses.append(x)
    return guesses


def guarded(f, slope, low, high, x):
    """The same inside an interval where f changes its sign.
    A tangent that leads out of it, or that hardly helps, is replaced
    by a halving."""
    rising = f(high) > 0
    guesses, last = [x], high - low
    for _ in range(200):
        if (f(x) > 0) == rising:
            high = x
        else:
            low = x
        step = f(x) / slope(x) if slope(x) else last
        if abs(step) <= 1e-12 * abs(x):
            break
        new = x - step
        if not low < new < high or abs(step) > last / 2:
            new = (low + high) / 2
        last, x = abs(new - x), new
        guesses.append(x)
    return guesses


def tank(share):
    """The function that is zero at the right angle, and its slope."""
    return (lambda t: t - sin(t) - 2 * pi * share), (lambda t: 1 - cos(t))


if __name__ == "__main__":
    f, slope = tank(0.25)
    print("bare rule from 2:  ", *(f"{t:.6f}" for t in newton(f, slope, 2.0)))
    lost = newton(f, slope, 0.5)
    print("bare rule from 0.5:", *(f"{t:.1f}" for t in lost[:6]), "...")
    print(f"   and after {len(lost) - 1} rounds: {lost[-1]:.1f}")
    print("with the net:      ",
          *(f"{t:.6f}" for t in guarded(f, slope, 0.0, 2 * pi, 0.5)))
    print()
    print(" full   mark in cm   rounds")
    for percent in (2, 5, 10, 25, 50, 75, 90, 98):
        path = guarded(*tank(percent / 100), 0.0, 2 * pi, pi)
        depth = 80 * (1 - cos(path[-1] / 2))
        print(f"{percent:4d}%{depth:12.1f}{len(path) - 1:9d}")
```

```text
bare rule from 2:   2.000000 2.339014 2.310063 2.309881 2.309881
bare rule from 0.5: 0.5 13.2 -50.6 894.9 423.8 206.6 ...
   and after 60 rounds: -30457158.0
with the net:       0.500000 3.391593 2.341165 2.310091 2.309881 2.309881

 full   mark in cm   rounds
   2%         8.4        7
   5%        15.6        6
  10%        25.0        5
  25%        47.7        4
  50%        80.0        0
  75%       112.3        4
  90%       135.0        5
  98%       151.6        6
```

From 2 the bare rule needs four rounds for twelve digits. From 0.5 it is thrown out of the tank and does not come back in 60 rounds. With the net the same bad start is repaired by a single halving. In the table the start π is on the safe side for every mark. Look at the first and the last mark: they need the most rounds, because near the bottom and near the top of the tank the curve is almost level.

The marks are the answer to the owners' question, and more than they asked for. The marks for 10 and for 90 per cent lie equally far from the two ends, as they must. Between 25 and 75 per cent a centimetre is worth almost the same everywhere. Near the ends it is worth much less. A stick with equal divisions, like Ana's, is right only at the two ends and in the middle. It lies most at about a fifth of the depth, where it says 20 per cent and the tank holds 14, and that is just where one wants to order.

**Your turn.** Program the start of the paper. Python can show the code of a number: `struct` packs it as a 32-bit number with "f" and unpacks the same bits as a whole number with "i". Then find the worst errors for x from 1 to 4, before and after one round, for the three constants.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
from struct import pack, unpack


def start(x, magic):
    """One subtraction in whole numbers: a guess for 1 / sqrt(x)."""
    code = unpack("i", pack("f", x))[0]
    return unpack("f", pack("i", magic - (code >> 1)))[0]


def worst(magic, rounds):
    """Extreme relative errors for x from 1 to 4, after some rounds."""
    low = high = 0.0
    for k in range(30000):
        x = 1 + k / 10000
        x = unpack("f", pack("f", x))[0]
        y = start(x, magic)
        for _ in range(rounds):
            y = y * (1.5 - 0.5 * x * y * y)
        miss = y * x ** 0.5 - 1
        low, high = min(low, miss), max(high, miss)
    return 100 * low, 100 * high


print("start for x = 16:", round(start(16.0, 0x5F3759DF), 6))
print("constant     start, per cent       after one round")
for magic in (0x5F3759DF, 0x5F37642F, 0x5F375A86):
    a, b = worst(magic, 0)
    print(f"{magic:#x}  {a:8.4f} {b:+8.4f}   {worst(magic, 1)[0]:12.5f}")
print("two rounds: ", f"{worst(0x5F3759DF, 2)[0]:.6f} per cent")
```

```text
start for x = 16: 0.241554
constant     start, per cent       after one round
0x5f3759df   -3.4375  +3.3960       -0.17522
0x5f37642f   -3.4213  +3.4213       -0.17758
0x5f375a86   -3.4365  +3.3976       -0.17512
two rounds:  -0.000460 per cent
```

The table of the paper comes out, with both sides of the start error. The stretch from 1 to 4 is enough: when x becomes four times as large, its code grows by 2, the code of y falls by 1, and all relative errors repeat.

</details>
