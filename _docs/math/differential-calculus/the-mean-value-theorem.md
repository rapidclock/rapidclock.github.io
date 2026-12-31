---
title: "The Mean Value Theorem"
description: "Two readings are taken, and nobody looked in between. What do they prove about the rate in the gap? And if you know how fast a quantity can change, what do they prove about its values there? One theorem answers both. You learn to count the solutions of an equation, to turn a limit on a rate into a guarantee, to compare two functions by their rates, to know when a repeated calculation really arrives, and where the theorem must not be used."
level: Intermediate
time: 4 h
math: true
prereqs:
  - /math/limits-and-continuity/continuity-and-the-intermediate-value-theorem/
  - /math/limits-and-continuity/what-the-real-numbers-guarantee/
  - /math/differential-calculus/the-derivative-as-a-function/
  - /math/differential-calculus/maxima-and-minima/
next:
  - /math/differential-calculus/lhopitals-rule/
---

## The problem

A diver comes up from a wreck. Her club has one rule that stands above the others: never rise faster than 9 metres a minute, because the gas that has dissolved in the blood needs time to leave it. A second rule says: wait near 5 metres for a while before you leave the water.

Her wrist computer is an old one. It saves the depth every two minutes and nothing else.

| minute of the dive | 40 | 42 | 44 |
| --- | --- | --- | --- |
| depth in metres | 27.0 | 5.4 | 5.4 |

The instructor reads the log. "You came up too fast."

"Nobody measured my speed," she says. "You have a few depths, and between them you know nothing. But look at the last two. There I stopped and waited for two minutes, as the second rule asks."

Both of them draw a conclusion about minutes that nobody watched, and only one of them is entitled to it.

**The first gap.** From minute 40 to minute 42 she rose by 21.6 metres. At 9 metres a minute, two minutes are enough for 18. So at some moment she was faster than 9. No further evidence is needed, and no excuse is possible. More than that: at some moment her speed was exactly 10.8 metres a minute, the average of the two minutes, although we shall never know at which.

**The second gap.** The two readings are equal, so the average speed is 0. Did she wait at 5.4 metres? At 9 metres a minute it takes 36 seconds to reach the surface and 36 more to come back. She could have put her head out of the water, looked for the boat for 48 seconds and been at 5.4 metres again for the next reading. The log would look the same.

{% include figure.html name="mvt-dive" caption="Left: three ways to get from 27.0 to 5.4 metres in two minutes. Every one of them has a moment at which it runs parallel to the straight line, marked by a dot. Right: two ways to have the reading 5.4 twice. One of them goes up to the surface and back, and never faster than 9 metres a minute." %}

So the same two numbers can prove a great deal about the rate and very little about the values. This lesson is about what exactly they prove.

It also pays a debt. Since lesson 9.2 this course has used two sentences without a proof: a function with the slope 0 everywhere on an interval is a constant, and a function with a positive slope rises. The sign test, the solution of $$y' = ky$$, the error bounds of lesson 9.9 and every sketch of the last lesson stand on them. Both follow from the instructor's argument.

## Building the idea

### Step 1: Somewhere the rate equals the average

Draw the depth against the time and join the two readings by a straight line. Its slope is the average rate over the gap.

Now lay a ruler along that line and push it away from the line without turning it. As long as it cuts through the curve, there is more of the curve beyond it. Go on until the ruler is just about to leave the curve. At this last touch the curve does not cross the ruler. It only touches it, so the two run in the same direction, and the slope of the curve is the slope of the ruler. That is the average rate.

{% include figure.html name="mvt-ruler" caption="The straight line through the two ends is moved without turning it. Where it touches the curve for the last time, the curve has the same slope as the line." %}

That picture is the theorem, and the word *mean* in its name is an old word for *average*.

> **The mean value theorem.** Let f be continuous on the interval from a to b, ends included, and let it have a derivative at every place strictly between them. Then there is a place c strictly between a and b with
>
> $$f'(c) = \frac{f(b) - f(a)}{b - a}$$

Multiply by the length of the interval, and you have the form in which it is mostly used:

$$f(b) - f(a) = f'(c)\,(b - a)$$

**A change is a rate times a length, exactly, if the rate is taken at the right place.** Compare that with lesson 9.9. There the change was *nearly* f′(a) times the step, because the rate was taken at the start. Here the sign is an equals sign, and the price is that we do not know the place.

Three examples by hand.

- **x² from 1 to 5.** The average slope is $$\tfrac{25 - 1}{4} = 6$$. The slope 2x is 6 at c = 3, the middle.
- **x³ from −1 to 2.** The average slope is $$\tfrac{8 + 1}{3} = 3$$. The slope 3x² is 3 at 1 and at −1. But −1 is the end of the interval. Strictly inside there is one place, c = 1, and it is not the middle.
- **x³ from −2 to 2.** The average slope is $$\tfrac{8 + 8}{4} = 4$$, and 3x² = 4 gives x = 1.155 and x = −1.155. Both are inside.

You have seen the theorem at work before. The mountain stage of lesson 9.2 climbed 6 per cent on average, and its gradient was exactly 6 per cent at kilometre 4.23 and at kilometre 15.77.

Read the sentence once more and notice what it does not say. It does not say where c is. It does not say that there is only one. It does not say that c is in the middle, or that the rate stays near the average for any length of time. It promises **one moment**. All the power of the theorem comes from the fact that one moment is often enough.

Police in several countries use it on motorways. Two cameras stand some kilometres apart and note the time at which a car passes. No device measures its speed. But the distance divided by the time was exactly its speed at some moment in between, and if that number is above the limit, the driver broke the law.

{% include viz.html type="function-plot" family="ruler" caption="Choose a curve and the two ends, then step through the argument: the line through the ends, the height of the curve above it, the largest of these heights, and every place where the slope is the average. Find ends for which there are two such places. Then take the curve with the corner and find ends for which there is none." %}

### Step 2: The same height twice

If f(a) = f(b), the average slope is 0, and the theorem says that somewhere in between the curve is level. This case has its own name, **Rolle's theorem**, after Michel Rolle, who used it for polynomials in 1691. A ball that you throw up and catch at the same height stands still at one moment.

It looks like the poorest case of the theorem. It is the one that counts solutions.

> Between two zeros of f there is always a zero of f′.

Turn it round. If f′ has no zero on an interval, f cannot have two zeros there. If f′ has one zero, f has at most two. In general:

> On an interval, f has at most **one zero more** than f′.

**How many solutions has $$3^x = 2x + 1$$?** No algebra solves this equation. But two solutions can be guessed. At x = 0 both sides are 1, and at x = 1 both sides are 3. Are there others, perhaps far out, perhaps between the two?

Bring everything to one side: $$f(x) = 3^x - 2x - 1$$. Its derivative is $$f'(x) = 3^x \ln 3 - 2$$. That is 0 where $$3^x = \tfrac{2}{\ln 3} = 1.820$$, and since $$3^x$$ rises all the way, this happens at one place only. So f has at most two zeros. We have two. The list is complete, on the whole line, and nobody had to look anywhere else.

{% include figure.html name="mvt-count" caption="Left: the exponential curve and the line meet at 0 and at 1. Right: their difference. Between its two zeros it must be level somewhere. A third zero would need a second level place, and the derivative has only one zero." %}

The intermediate value theorem of lesson 8.7 and this rule are a pair. The first says **at least**: a change of sign guarantees a solution. The second says **at most**. When the two numbers agree, you know exactly how many there are, and a search can stop.

If f′ itself is hard to count, use the rule on it: f′ has at most one zero more than f″. Each derivative gives you one more solution to allow for. Problem 3 counts down three floors in this way.

{% include figure.html name="mvt-floors" caption="Counting floor by floor. A second derivative without a zero allows one zero for the first derivative and two for the function." %}

### Step 3: From the sign of the rate to the direction

Now the two debts. Let f have a derivative on an interval, and take **any** two places p and q in it, with p before q. The theorem says

$$f(q) - f(p) = f'(c)\,(q - p)$$

for some c between them, and q − p is positive. So the sign of the change is the sign of f′ at one place inside.

- If f′ is **0** everywhere on the interval, the right side is 0. So f(q) = f(p), for any two places. **The function is a constant.**
- If f′ is **positive** everywhere, the right side is positive. So f(q) is larger than f(p). **The function rises.**
- If f′ is **negative** everywhere, the function falls. If f′ is **never negative**, the function never falls.

We do not know c, and we do not need to. Whatever place the theorem picks, the sign there is the same.

Look back at the argument that failed in lesson 9.2. It cut the way from p to q into tiny steps and said that nothing changes over a tiny step. Then it had to add up a great many errors, each of them small and none of them known. The proof here does not cut anything. It takes the whole way as one step and asks for the rate at one place.

A third sentence follows at once. If f and g have the same derivative on an interval, then f − g has the derivative 0, so it is a constant:

> Two functions with the same derivative on an interval differ by a constant.

This gives a way to prove that two formulas are equal without any algebra. Show that they have the same rate, and show that they agree at one place. Take $$\cosh^2 x - \sinh^2 x$$. Its derivative is $$2\cosh x \sinh x - 2\sinh x \cosh x = 0$$. At x = 0 its value is 1. So it is 1 everywhere.

**The words "on an interval" carry weight.** Let $$f(x) = -\tfrac1x$$. The slope $$\tfrac{1}{x^2}$$ is positive wherever the function exists. But f(−1) = 1 and f(1) = −1: from −1 to 1 the function has gone down. It rises on the left piece, and it rises on the right piece. Between them is a gap, and the theorem needs f at every place between p and q.

{% include figure.html name="mvt-gap" caption="Two functions with a gap at 0. Left: the slope is positive everywhere, and yet the right piece lies lower than the left one. Right: the slope is 0 everywhere, and the function has two values." %}

And one thing is allowed that looks forbidden. If f′ is positive except at some single places where it is 0, the function still rises. On each side of such a place it rises, and at the place the pieces are joined. That is how x³ gets past 0, and why x − sin x rises for ever although its slope 1 − cos x is 0 at every full turn.

### Step 4: From a limit on the rate to a limit on the change

The diver's club sets a limit of 9 metres a minute on the way up. Suppose that she keeps to it in both directions, up and down. Let K be such a limit: the size of f′ is never more than K. Take the sizes on both sides of the theorem:

$$\lvert f(b) - f(a) \rvert \le K\,\lvert b - a \rvert$$

In words: with a top speed of K you get at most K times the time away from where you were. A function that obeys this for every pair of places is called **Lipschitz** with the constant K, after Rudolf Lipschitz. The word is everywhere in papers on learning, on optimisation and on differential equations, and it means a speed limit.

**One reading gives a cone.** If you know f(a), the value at a distance d from a lies between f(a) − K d and f(a) + K d. Draw it, and you get two straight lines that open like a cone. The curve cannot leave it.

**Two readings give a diamond.** Between two readings, the curve has to obey the cone of the first and also the cone of the second. What is left is a shape with four sides.

{% include figure.html name="mvt-diamond" caption="Left: from one reading the curve can go anywhere inside the cone. Right: with a second reading both cones hold, and the diamond remains. Its top corner is the highest value that the gap can hide." %}

How high is its top corner? From the first reading go up at the rate K for a time s, and from there go down at the rate K until the second reading. The whole gap is h long, so

$$f(a) + K s = f(b) + K\,(h - s)$$

Both sides are the height of the corner. Add them and halve the sum. Then s disappears:

> In a gap of length h between two readings, a function with the speed limit K stays below
>
> $$\frac{f(a) + f(b)}{2} + \frac{K h}{2}$$
>
> and above the same average **minus** $$\tfrac{Kh}{2}$$.

**Use it on the log.** The readings 5.4 and 5.4 have the average 5.4, and $$\tfrac{Kh}{2} = \tfrac{9 \cdot 2}{2} = 9$$. So the depth in the gap was somewhere between −3.6 and 14.4 metres. The surface is at 0, inside this range. The log does not show that she waited. (And the first gap has just caught her breaking the limit. If 9 is not even true for her, the range is wider still.)

How often would the computer have to save the depth so that no trip of more than half a metre could hide? With equal readings, $$\tfrac{Kh}{2}$$ must be at most 0.5. That gives $$h = \tfrac19$$ of a minute, which is 6.7 seconds. This is how a sampling rate is chosen when it is chosen well: not by looking at the data, but from what the quantity is able to do.

**Where does K come from?** Never from the readings themselves. The steepest step in a table is only an average over a gap, and by the theorem the true rate was *at least* that somewhere. K has to come from outside: from a rule, from physics, from the largest power of a heater, or from the formula, as the largest size of f′ on the interval. If f′ is continuous on a closed interval, the extreme value theorem of lesson 8.9 says that there is such a largest size.

But readings can **refute** a K. If somebody tells you that a temperature cannot change by more than 2 degrees an hour, and two readings an hour apart differ by 5, then either the limit or a reading is wrong.

### Step 5: You need the range of the rate, not the place

"There is a place c, but nobody tells you which one." At first that sounds useless for a calculation. It is not. If you know that f′ lies between two numbers m and M on the whole interval, then f′(c) lies between them as well, wherever c is:

$$m\,(b - a) \le f(b) - f(a) \le M\,(b - a)$$

**A root with a guarantee.** What is $$\sqrt{104}$$? The slope of $$\sqrt x$$ is $$\tfrac{1}{2\sqrt x}$$. Between 100 and 104 it is less than $$\tfrac{1}{20}$$. And $$\sqrt{104}$$ is less than 10.2, because 10.2² = 104.04, so the slope is more than $$\tfrac{1}{20.4}$$. The step is 4 long:

$$10 + \tfrac{4}{20.4} < \sqrt{104} < 10 + \tfrac{4}{20}$$

That is 10.1960 and 10.2. The true value is 10.1980. The tangent line of lesson 9.9 would have given 10.2 and a promise to be close. Here both sides are proved.

**The logarithm between two fractions.** For x > 0 take ln from 1 to 1 + x. Its slope $$\tfrac1t$$ lies between $$\tfrac{1}{1 + x}$$ and 1. So

$$\frac{x}{1 + x} \le \ln(1 + x) \le x$$

One per cent of growth is worth between 0.00990 and 0.01000 on the log scale. You will meet this line in the first pages of many proofs about algorithms.

**A race.** Two runners start side by side, and one of them is at no moment slower than the other. Then she is never behind.

> If f(a) ≥ g(a), and f′ ≥ g′ from a on, then f ≥ g from a on.

The reason is one line: f − g starts at 0 or above, and its slope is never negative, so it never falls.

*The exponential and its tangent.* $$e^x$$ and 1 + x are both 1 at x = 0. To the right of 0 their rates are $$e^x$$ and 1, and $$e^x$$ is the larger. So $$e^x \ge 1 + x$$ there. To the left of 0 let the race run backwards. The line falls by 1 for each step to the left, and the exponential by less. So again $$e^x \ge 1 + x$$.

*A ladder.* One race can start the next, because every result is a statement about the rates in another race. Begin with nothing but cos x ≤ 1, and let x be positive.

| both start at | the rates | so |
| --- | --- | --- |
| 0 | cos x ≤ 1 | sin x ≤ x |
| 1 | −sin x ≥ −x | $$\cos x \ge 1 - \tfrac{x^2}{2}$$ |
| 0 | the line above | $$\sin x \ge x - \tfrac{x^3}{6}$$ |
| 1 | minus the line above | $$\cos x \le 1 - \tfrac{x^2}{2} + \tfrac{x^4}{24}$$ |
| 0 | the line above | $$\sin x \le x - \tfrac{x^3}{6} + \tfrac{x^5}{120}$$ |

At x = 0.5 the third and the fifth line say that sin 0.5 lies between 0.479167 and 0.479428. That is three correct digits, proved, out of the fact that a cosine is never more than 1. Stage 11 climbs this ladder without end.

{% include figure.html name="mvt-ladder" caption="The first rungs for the sine. Each new curve comes from comparing rates that were settled one rung below. The sine is always between two neighbouring rungs." %}

### Step 6: When a repeated calculation arrives

Press the cosine key of a calculator again and again, and the display settles at 0.739085. Lesson 6.9 watched it. Lesson 9.5 said what happens near a fixed point p: each round multiplies a small gap, nearly, by the slope at p, which for the cosine key is −0.67. But the gap at the start need not be small, and "nearly" is not a proof. With the theorem both reservations can go.

Let g be the key and p its fixed point, so g(p) = p. The gap after the next round is

$$g(x) - p = g(x) - g(p) = g'(c)\,(x - p)$$

for a place c between x and p. **The new gap is exactly the old gap times the slope at some place in between.** So if the size of g′ is at most k on an interval that contains p and that the calculation never leaves, every round shrinks the gap at least by the factor k:

$$\lvert x_n - p \rvert \le k^n\,\lvert x_0 - p \rvert$$

For k below 1 this goes to 0. A key of this kind is called a **contraction**.

**The cosine key from 1.** The first value is cos 1 = 0.5403, and from then on all values lie between 0.5403 and 1. There the slope −sin x has at most the size sin 1 = 0.8415. The first gap is 0.2609. So after 20 rounds the gap is at most

$$0.8415^{20} \cdot 0.2609 = 0.0083$$

The true gap is about 0.0001, because near p the factor is 0.67 and not 0.84. A guarantee is cautious. It has to hold for the worst place on the way.

**The debt of lesson 9.5** is paid by the same line. Suppose the slope at p itself is smaller than 1 in size, and g′ is continuous. Pick a k between that size and 1. Close enough to p all slopes are at most k in size. Take an interval with p in its middle on which this holds. A start inside it comes nearer to p in every round, so it never leaves the interval, and the factor k works for ever. Every start near enough arrives.

**When may you stop?** You do not know p, so you cannot see the gap. But the theorem works for two neighbouring values too: each step is at most k times the step before it. That is the condition of the stopping rule of lesson 8.9, which needed "a factor q below 1" and did not say where to get one. Now you know. It is the largest size of the slope:

> The rest of the way is at most $$\tfrac{k}{1 - k}$$ times the last step.

With k = 0.5 a last step of 0.001 means an error of at most 0.001. With k = 0.98 it may be an error of 0.049. The display looks equally calm in both cases.

{% include figure.html name="mvt-key" caption="Left: a curve whose slope stays between −k and k lies inside a double cone around the fixed point, and every round brings the value closer to it. Right: the gap after each round for the cosine key, with the guarantee above it." %}

### Step 7: What it does not say

- **Nothing across a corner.** $$\lvert x \rvert$$ from −1 to 2 has the average slope $$\tfrac13$$. Its slope is −1 or 1, and never $$\tfrac13$$.
- **Nothing across a gap.** That was the end of Step 3.
- **The conditions are enough, and they are not necessary.** The cube root has no derivative at 0. From −1 to 8 its average slope is $$\tfrac{2 + 1}{9} = \tfrac13$$, and at x = 1 the slope is $$\tfrac13$$ all the same. A broken condition cancels the promise. It does not forbid the result.
- **Not the middle, and not the mean of the end rates.** For x³ from 0 to 3 the average slope is 9. The slope in the middle is 6.75. The mean of the slopes at the two ends is 13.5. The place is c = 1.73.
- **One number at a time.** A runner who completes a lap of the track is back where she started. Her average velocity over the lap is zero, and she never stood still. A position in the plane is two numbers, and each of them has its own c. Example 3 shows what can still be said.
- **Each function has its own place.** From 0 to 2, x² takes its average slope at 1 and x³ takes its own at 1.155. So the quotient of the two changes is not the quotient of the two slopes at one of these places. Lesson 9.15 needs one common place, and it will find a sharper version of the theorem that has it.

## Where the formula comes from

**Rolle's theorem.** Let f be continuous from a to b, with a derivative inside, and let f(a) = f(b). By the extreme value theorem of lesson 8.9, f has a largest and a smallest value on the closed interval. If both are taken at the ends, they are equal, since f(a) = f(b). Then f is constant, and every place inside is level. Otherwise at least one of them is taken at a place c strictly inside. There f has a derivative, and by Fermat's theorem of lesson 9.11 it is 0.

**The tilted case.** Now let f(a) and f(b) be different. Take away the straight line through the two ends and look at the height of the curve above it:

$$\begin{aligned} h(x) &= f(x) - f(a) \\[4pt] &\quad - \frac{f(b) - f(a)}{b - a}\,(x - a) \end{aligned}$$

At both ends the curve is on the line, so h(a) = h(b) = 0. The line has the same slope everywhere, so

$$h'(x) = f'(x) - \frac{f(b) - f(a)}{b - a}$$

By Rolle's theorem h′(c) = 0 for some c inside, and that is the claim. The place is where the curve is furthest from the line. That is where the ruler touched it for the last time.

{% include figure.html name="mvt-tilt" caption="Taking the line away turns the tilted case into the level one. The largest height above the line is at the place where the curve runs parallel to it." %}

**Where the conditions were used.** The ends had to belong to the interval, or there might be no largest value. A function that jumps at an end can climb all the way and still have f(a) = f(b). The derivative had to exist inside, or the largest value could sit on a corner. It was not needed at the ends, because c is never an end. So the half circle $$\sqrt{4x - x^2}$$ from 0 to 4, which stands upright at both ends, is within the theorem.

See how deep the foundation lies. The sentence "a positive slope means rising" looks as if it needed no proof. Its proof goes through the mean value theorem, Rolle's theorem and the extreme value theorem to the fact that the real numbers have no holes. On a number line with holes it is false, and so is its sister about the slope 0. If only fractions existed, the function that is 0 where x² < 2 and 1 where x² > 2 would have the slope 0 everywhere. It would not be a constant, and there would be no gap that anybody could point to.

**Many small steps, done right.** Cut the way from a to b into n equal steps of the length h. On each of them use the theorem:

$$\begin{aligned} & f(b) - f(a) \\[4pt] &= \text{the sum of all the small changes} \\[4pt] &= f'(c_1)\,h + f'(c_2)\,h + \dots + f'(c_n)\,h \end{aligned}$$

There is no "nearly" in this line, for any n. The whole change is exactly the sum of rates times lengths, if each rate is taken at the right place of its step. That repairs the argument of lesson 9.2. And it is the door to Stage 10, which reads the line from right to left: if you know the rate everywhere, add up rate times length, and you get the change.

**Rebuild, do not memorise.**

- The theorem: push a ruler away from the line through the two ends until it is about to leave the curve.
- Its use: "change = rate somewhere × length". Then ask what you know about the rate *everywhere*: its sign, its zeros, its largest size, or how it compares with another rate. That knowledge passes to the change.
- The count: between two zeros there is a level place. So at most one zero more than the derivative.
- The diamond: go up at full speed from one reading and come down at full speed to the next.
- The key: new gap = slope somewhere × old gap.
- The conditions: ask whether the ruler can stop on a corner, or fall through a gap.

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: A table for a small chip

An electronic piano lets a note fade. After x seconds its loudness is $$e^{-x}$$ times the loudness at the start. The sound chip costs a few cents. It has no time to compute an exponential for every sample, but it can look a number up. So the designer wants to store $$e^{-x}$$ in a table for x from 0 to 4. The factor that comes out may be wrong by at most 0.002.

**Asked.** How many steps does the table need (a) if the chip takes the nearest entry, (b) if the spacing may change from second to second, (c) if the chip takes the two neighbouring entries and goes along the straight line between them?

**Plan.** The error is the change of f from the entry to the true place. So it is a rate times a distance. The distance is known from the spacing, and the rate has a largest size.

**Work.** (a) With entries at the spacing h, every place is at most $$\tfrac h2$$ from the nearest entry. The slope of $$e^{-x}$$ has the size $$e^{-x}$$, which is at most 1 on the whole range. So

$$\text{error} \le 1 \cdot \tfrac h2 \le 0.002 \qquad\text{if}\qquad h \le 0.004$$

From 0 to 4 that makes $$\tfrac{4}{0.004} = 1{,}000$$ steps.

(b) The slope has the size 1 only at the start. After one second it is at most $$e^{-1} = 0.3679$$, after two at most 0.1353, after three at most 0.0498. Divide 0.004 by the largest slope of each second:

| second | largest slope | spacing | steps |
| --- | --- | --- | --- |
| 1st | 1 | 0.004 | 250 |
| 2nd | 0.3679 | 0.01087 | 92 |
| 3rd | 0.1353 | 0.02956 | 34 |
| 4th | 0.0498 | 0.0803 | 13 |

Together 389 steps. The table was paying everywhere for the steepness of its first second.

(c) A straight line between two entries follows the slope, so its error comes from the bend alone. Problem 13 proves that it is at most $$\tfrac{h^2}{8}$$ times the largest size of f″. Here f″ = $$e^{-x}$$ is at most 1, so

$$\tfrac{h^2}{8} \le 0.002 \quad\text{if}\quad h \le \sqrt{0.016} = 0.1265$$

That makes $$\tfrac{4}{0.1265} = 31.6$$, so 32 steps. One subtraction and one multiplication for each look-up shrink the table from 1,000 steps to 32.

{% include figure.html name="mvt-table" caption="The start of the curve with the three kinds of table, drawn with much wider spacing than in the example. Nearest entry: a staircase that is off by up to half a step times the slope. Straight lines: the error is the thin sliver between the line and the curve." %}

**Close.** Test the guarantees at the worst places. With h = 0.004, half-way from the first entry to the second the true value is $$e^{-0.002} = 0.998002$$, and the table says 1: an error of 0.001998. ✓ With h = 0.125 the line gives $$\tfrac{1 + 0.882497}{2} = 0.941248$$ at the middle of the first step, and the true value is 0.939413: an error of 0.001835. ✓ Both guarantees hold, and neither gives much away.

Notice when the numbers were known: before a single entry was computed. And do not spend the whole tolerance on the spacing. The stored numbers are rounded as well. If that costs 0.0005, only 0.0015 is left, and version (a) needs h = 0.003.

### Example 2: Your move. The friction in a water pipe

A water company pumps 0.5 metres a second through a pipe that is 0.2 metres wide. The pressure lost to friction is proportional to a number λ, the friction factor. Since 1939 engineers have taken it from Cyril Colebrook's formula, which has λ on both sides. With $$u = \tfrac{1}{\sqrt\lambda}$$ it reads, for this flow and a steel pipe,

$$\begin{aligned} u &= g(u), \quad\text{where} \\[4pt] g(u) &= -2\log_{10}(0.0000541 + 0.0000251\,u) \end{aligned}$$

It cannot be solved for u. The usual way is to guess u, put it into the right side, and repeat. For a steel pipe like this one u lies between 5 and 10. (The derivative of $$\log_{10} x$$ is $$\tfrac{1}{x \ln 10}$$.)

- (a) Find g′(u) and its largest size for u from 5 to 10.
- (b) Show that a calculation that starts between 5 and 10 never leaves this range.
- (c) Show that there is exactly one solution between 5 and 10.
- (d) How many rounds guarantee an error of at most 0.01 in u, from any start in the range? Do them from u = 5.
- (e) Find λ and the pressure loss for a kilometre of pipe, which is λ · 5,000 · 125 pascals.
- (f) A colleague solves the same equation for the other u: $$u = \tfrac{10^{-u/2} - 0.0000541}{0.0000251}$$. He starts from 7.25, which is right to two decimals. What will happen?

<details class="check" markdown="1">
<summary>Parts (a) to (c): the slope, the range and the count</summary>

(a) By the chain rule

$$g'(u) = -\frac{2}{\ln 10} \cdot \frac{0.0000251}{0.0000541 + 0.0000251\,u}$$

The minus sign says that g falls. The size is largest where the bottom is smallest, at u = 5. There the bottom is 0.0000541 + 0.0001255 = 0.0001796, and the size is

$$0.8686 \cdot \frac{0.0000251}{0.0001796} = 0.1214$$

So k = 0.1214 for the whole range.

(b) g falls, so on the range its largest value is g(5) = 7.491 and its smallest is g(10) = 7.031. After the first round every value is between these two, and so inside the range.

(c) Let F(u) = g(u) − u. F(5) = 2.49 is positive, and F(10) = −2.97 is negative. So there is at least one zero. The slope g′(u) − 1 is negative everywhere, so F falls and has at most one. Exactly one.

</details>

<details class="check" markdown="1">
<summary>Parts (d) and (e): how many rounds, and the pressure</summary>

(d) The first gap is at most 5, the width of the range. After n rounds it is at most $$5 \cdot 0.1214^n$$. For n = 2 that is 0.074, and for n = 3 it is 0.0089. **Three rounds are enough.** From 5:

$$5 \to 7.4914 \to 7.2319 \to 7.2556$$

The stopping rule says it even better. The last step was 0.0237, so the rest of the way is at most $$\tfrac{0.1214}{0.8786} \cdot 0.0237 = 0.0033$$. (The solution is 7.2536, and the true rest is 0.0020.)

(e) $$\lambda = \tfrac{1}{7.2556^2} = 0.0190$$. The loss is 0.0190 · 5,000 · 125 = 11,875 pascals for each kilometre, the weight of 1.2 metres of water. An error of 0.01 in u changes λ by 0.3 per cent. Nobody knows the roughness of an old pipe that well, so three rounds are more than the data deserve.

</details>

<details class="check" markdown="1">
<summary>Part (f): the same equation turned round</summary>

His key undoes ours. By lesson 9.7 the slope of an inverse function is one over the slope of the function. At the solution ours is −0.0923, so his is about $$\tfrac{1}{-0.0923} = -10.8$$. Every round multiplies the gap by about eleven and changes its side.

$$7.25 \to 7.292 \to 6.843 \to 12.94 \to -2.14$$

The next value is 469,000. He began closer to the solution than we did after two rounds, and it did not help him.

{% include figure.html name="mvt-pipe" caption="The gap to the solution after each round, on a logarithmic scale. One equation, solved for one u and then for the other. Ours shrinks by a factor of about eleven in each round. His grows by about the same factor until it is far away." %}

</details>

**Close.** An equation of the form x = g(x) can always be turned round, and near a solution the two slopes are each other's reciprocals. If one direction runs away, try the other. If the slope is near 1 or −1, neither helps, and you need lesson 9.16.

### Example 3: Off the usual path. The boat that came back

On a lake, hired motor boats may go no faster than 5 metres a second. Each boat carries a tracker that reports its position. One report comes at 15:00:00 and the next at 15:01:00, and the two positions are the same. People on the shore complain that the boat was racing in circles. Work out what the tracker proves before you open the rest.

<details class="check" markdown="1">
<summary>The rest of the example</summary>

**Asked.** What do two positions prove about the speed in between?

**The wrong turn.** The young man who hired the boat has had some calculus. "Same place, so my average velocity over the minute was zero. By the mean value theorem there was a moment when my velocity was exactly zero. I was drifting."

**How to notice.** Ask what f is. The theorem speaks about a function whose value is **one number**. A position on a lake is two numbers, east and north. For each of them there is a moment at which its rate is zero, and nothing says that it is the same moment.

Try it on a circle with a radius of 60 metres, one lap a minute. East is $$60\cos\tfrac{2\pi t}{60}$$, and its rate is zero after 30 seconds, at the far side. North is $$60\sin\tfrac{2\pi t}{60}$$, and its rate is zero after 15 and after 45 seconds. When one of them rests, the other is at its fastest. The speed is $$\tfrac{2\pi \cdot 60}{60} = 6.28$$ metres a second all the time.

**Plan.** Make one number out of the position. Two reports lie at the places P and Q, D metres apart in a straight line, with T seconds between them. Take the direction from P to Q, and measure only how far the boat has got in this direction. That is one number, s. It is 0 at the first report and D at the second.

**Work.** The mean value theorem holds for s. At some moment its rate was $$\tfrac{D}{T}$$. A boat that moves at an angle to this direction is faster than s, never slower, because a leg of a right triangle is not longer than the hypotenuse. So at that moment the speed of the boat was **at least** $$\tfrac{D}{T}$$.

What the tracker can prove about the circle therefore depends on how often it reports:

| report every | distance | proved speed |
| --- | --- | --- |
| 60 s | 0 m | 0 m/s |
| 30 s | 120 m | 4.0 m/s |
| 20 s | 103.9 m | 5.2 m/s |
| 10 s | 60.0 m | 6.0 m/s |
| 5 s | 31.1 m | 6.2 m/s |

With a report every 20 seconds it is proved that the limit was broken. With one every 30 seconds nothing is proved, and with one every minute the boat might have been at anchor.

{% include figure.html name="mvt-boat" caption="Left: one lap. The straight line between two reports is shorter than the way along the circle, so it proves less than the true speed. Right: the rates of the two coordinates. Each of them is zero at some moment, and never both at once." %}

**Close.** For things with a direction, the equality of the theorem is lost and the inequality is kept:

$$\text{distance made} \le \text{top speed} \times \text{time}$$

Keep that in mind when you read papers. "By the mean value theorem" is often followed by an equation for a whole list of numbers with a single c. Read it as one equation for each number, each with its own c, or as the inequality. And the diver? Depth is one number. If she also swam sideways, her speed through the water was higher than the log says, and not lower.

</details>

## What people get wrong

1. **Taking c for the middle.** For a parabola it is the middle. For nothing else can you count on it. *How to notice:* you wrote f′ at $$\tfrac{a + b}{2}$$ and an equals sign.

2. **Forgetting the gap.** "The slope is positive wherever the function exists, so the function rises." $$-\tfrac1x$$ and the tangent say no. *How to notice:* before you compare two places, walk from one to the other. Is f defined at every step?

3. **"Equal readings, so nothing happened."** Equal readings say that the changes add up to 0. *How to notice:* compute the diamond. If its corners are far from the readings, the readings say little.

4. **One moment read as the whole time.** The theorem says that the rate was 10.8 once. It does not say "about 10.8 most of the time". *How to notice:* the word "somewhere" has disappeared from your sentence.

5. **Taking K from the table.** The steepest step between two readings is an average, and the true rate was at least as large. *How to notice:* your limit comes from the same readings that you want to judge with it.

6. **Comparing rates from values.** From f′ ≥ g′ and a common start follows f ≥ g. From f ≥ g nothing follows about the rates. A runner who is ahead may be the slower one at this moment. *How to notice:* your argument runs from the heights of two curves to their slopes.

7. **A small last step taken for a small error.** *How to notice:* you have not asked for k. With k = 0.98 the error can be 49 times the last step.

8. **One c for several numbers.** Positions, colours, weights of a network: each entry has its own place. *How to notice:* f′(c) is a list, and there is one c.

9. **Using the count in the wrong direction.** Between two zeros of f there is a zero of f′. Between two zeros of f′ there need not be a zero of f: x³ − 3x + 5 is level at −1 and at 1, and both places lie above the axis. *How to notice:* you concluded "exactly" and used only this rule. It says "at most". For "at least" you need a change of sign.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Find every place c strictly inside the interval at which the slope equals the average slope. Say each time whether it is the middle.

- (a) x² − 3x from 1 to 6
- (b) $$\sqrt x$$ from 4 to 36
- (c) $$\tfrac1x$$ from 2 to 18
- (d) x³ from −2 to 4

<details class="check" markdown="1">
<summary>Solution</summary>

(a) f(1) = −2 and f(6) = 18. The average slope is $$\tfrac{20}{5} = 4$$. The slope is 2x − 3, and 2c − 3 = 4 gives c = 3.5. That is the middle.

(b) The average slope is $$\tfrac{6 - 2}{32} = \tfrac18$$. The slope is $$\tfrac{1}{2\sqrt x}$$, so $$2\sqrt c = 8$$ and c = 16. The middle is 20.

(c) The values are $$\tfrac12$$ and $$\tfrac1{18}$$. The change is $$\tfrac{1}{18} - \tfrac{9}{18} = -\tfrac{8}{18}$$, and over the length 16 that is $$-\tfrac{1}{36}$$. The slope is $$-\tfrac{1}{x^2}$$, so c² = 36 and c = 6. The middle is 10. Notice that 36 = 2 · 18: here c is the geometric mean of the ends (lesson 5.2). Problem 11 follows this up.

(d) The average slope is $$\tfrac{64 + 8}{6} = 12$$. The slope is 3x², so c² = 4, which gives 2 and −2. But −2 is an end. Only c = 2 is strictly inside. The middle is 1.

**Check.** In each case the curve is steeper than the average on one side of c and less steep on the other. For (b): the slope is $$\tfrac14$$ at 4 and $$\tfrac1{12}$$ at 36, and $$\tfrac18$$ lies between them. ✓

**Answer:** (a) 3.5, the middle. (b) 16, not the middle (20). (c) 6, not the middle (10). (d) 2, not the middle (1); −2 does not count, because it is an end.

</details>

**2.** For each function, say whether the mean value theorem may be used on the interval. Then find out whether a place c with the average slope exists all the same.

- (a) $$\lvert x - 2 \rvert$$ from 0 to 5
- (b) the cube root of x from −8 to 8
- (c) tan x from 0 to π
- (d) $$\sqrt{4x - x^2}$$ from 0 to 4

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Not allowed: there is a corner at 2, inside the interval. The average slope is $$\tfrac{3 - 2}{5} = \tfrac15$$. The slope is −1 before 2 and 1 after it. No place c exists.

(b) Not allowed: at 0 the curve is upright and has no derivative. The average slope is $$\tfrac{2 + 2}{16} = \tfrac14$$. The slope is $$\tfrac{1}{3 x^{2/3}}$$. It equals $$\tfrac14$$ where $$x^{2/3} = \tfrac43$$, which is at $$x = \pm\left(\tfrac43\right)^{3/2} = \pm 1.54$$. Both places are inside. The promise was off, and the result is there anyway.

(c) Not allowed: the tangent has a gap at $$\tfrac\pi2$$. Both ends have the value 0, so the average slope is 0. The slope is $$1 + \tan^2 x$$, which is never less than 1. No place c exists.

(d) Allowed. The function is continuous from 0 to 4 with the ends, and it has a derivative at every place strictly inside. That it is upright at 0 and at 4 does not matter. It is the upper half of a circle with the middle (2, 0) and the radius 2. Both ends have the value 0, and the curve is level at c = 2.

**Check.** (d) $$4x - x^2 = 4 - (x - 2)^2$$, so y² + (x − 2)² = 4, a circle. ✓ (b) $$1.5396^{2/3} = 1.3333$$. ✓

**Answer:** (a) not allowed, and no c. (b) not allowed, yet c = 1.54 and c = −1.54. (c) not allowed, and no c. (d) allowed, c = 2.

</details>

**3.** How many solutions does each equation have, exactly? Give a reason for "at least" and one for "at most".

- (a) $$x^5 + 2x = 1$$
- (b) $$\ln x = x - 2$$
- (c) $$2^x = x^2$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Let $$f(x) = x^5 + 2x - 1$$. f(0) = −1 and f(1) = 2, so there is at least one zero between 0 and 1. The derivative $$5x^4 + 2$$ is never 0, so there is at most one on the whole line. **Exactly one.**

(b) Let $$f(x) = \ln x - x + 2$$ for x > 0. The derivative $$\tfrac1x - 1$$ is 0 only at 1, so there are at most two zeros. f(1) = 1 is positive. Near 0 the logarithm goes to −∞, and far out −x wins, so f is negative at both edges. Each change of sign gives a zero. **Exactly two**, one below 1 and one above it.

(c) Let $$f(x) = 2^x - x^2$$. Two zeros can be guessed: x = 2 and x = 4. The derivative $$2^x \ln 2 - 2x$$ is no easier to count than f. Go down: $$f''(x) = 2^x (\ln 2)^2 - 2$$, and $$f'''(x) = 2^x (\ln 2)^3$$, which is positive everywhere. So f″ has at most one zero, f′ at most two, and f at most **three**. Is there a third? f(0) = 1 is positive and $$f(-1) = \tfrac12 - 1$$ is negative. So there is one between −1 and 0. **Exactly three.**

**Check.** The third one is −0.7667: $$2^{-0.7667} = 0.5878$$ and 0.7667² = 0.5878. ✓ People who solve (c) with a picture in the window from 0 to 5 find two solutions and stop.

**Answer:** (a) one. (b) two. (c) three: 2, 4 and −0.7667.

</details>

**4.** Give two fractions or decimals between which the number must lie. Use only slopes, and no calculator for the function itself.

- (a) $$\sqrt{50}$$, starting from 49
- (b) ln 1.2, starting from 1
- (c) ln 1.2 again, going from 1 to 1.1 and from 1.1 to 1.2
- (d) By how much can the cosine of an angle change, at most, when the angle changes by 1 degree?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The slope $$\tfrac{1}{2\sqrt x}$$ is less than $$\tfrac{1}{14}$$ beyond 49. And $$\sqrt{50}$$ is less than 7.1, because 7.1² = 50.41, so the slope is more than $$\tfrac{1}{14.2}$$. The step is 1 long. So $$\sqrt{50}$$ lies between 7 + 0.0704 = 7.0704 and 7 + 0.0715 = 7.0715.

(b) The slope $$\tfrac1x$$ lies between $$\tfrac{1}{1.2}$$ and 1. The step is 0.2 long. So ln 1.2 lies between $$\tfrac{0.2}{1.2} = 0.1667$$ and 0.2.

(c) On the first half the slope lies between $$\tfrac{1}{1.1}$$ and 1, on the second between $$\tfrac{1}{1.2}$$ and $$\tfrac{1}{1.1}$$. Add the changes of the two halves:

$$\begin{aligned} \tfrac{0.1}{1.1} + \tfrac{0.1}{1.2} &= 0.0909 + 0.0833 = 0.1742 \\[4pt] 0.1 + \tfrac{0.1}{1.1} &= 0.1 + 0.0909 = 0.1909 \end{aligned}$$

So ln 1.2 lies between 0.1742 and 0.1909. The gap between the two bounds was 0.0333 and is now 0.0167, half as wide.

(d) The slope of the cosine is −sin x, whose size is at most 1. One degree is $$\tfrac{\pi}{180} = 0.01745$$ radians. So the cosine changes by at most 0.01745.

**Check.** The true values are 7.07107 and 0.18232. Both lie between their bounds. ✓

**Answer:** (a) 7.0704 and 7.0715. (b) 0.1667 and 0.2. (c) 0.1742 and 0.1909. (d) 0.01745. With more and shorter pieces the two bounds in (c) close in on ln 1.2 from both sides. That is how Stage 10 begins.

</details>

**5.** True or false? Give a reason or a counterexample.

- (a) If f′ is positive at every place where f is defined, then f(1) < f(2).
- (b) If f rises on an interval and has a derivative there, then f′ is positive at every place of it.
- (c) If the size of f′ is at most 2 everywhere and f(0) = 1, then f(10) lies between −19 and 21.
- (d) If f′(c) = 0, then there are two places, one on each side of c, at which f has equal values.
- (e) If f has four zeros on an interval and can be differentiated twice there, then f″ has at least two.
- (f) If f′ and g′ are equal on an interval and f and g agree at one place of it, they agree at every place of it.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) **False.** There may be a gap between 1 and 2. Take $$f(x) = \tfrac{1}{1.5 - x}$$. Its slope $$\tfrac{1}{(1.5 - x)^2}$$ is positive wherever it is defined. But f(1) = 2 and f(2) = −2.

(b) **False.** x³ rises everywhere, and its slope is 0 at 0. "Never negative" would be true.

(c) **True.** The change from 0 to 10 has at most the size 2 · 10 = 20. So f(10) is at least 1 − 20 and at most 1 + 20.

(d) **False.** x³ is level at 0 and has different values at any two places. This is Rolle's theorem read backwards, and backwards it does not hold.

(e) **True.** Between four zeros there are three gaps, each with a zero of f′. Between these three there are two gaps, each with a zero of f″.

(f) **True.** f − g has the slope 0 on an interval, so it is a constant. At one place it is 0, so the constant is 0.

**Check.** For (e) take a function with four known zeros: x(x − 1)(x − 2)(x − 3) = $$x^4 - 6x^3 + 11x^2 - 6x$$. Its second derivative 12x² − 36x + 22 is 0 at 0.85 and at 2.15. Two. ✓

**Answer:** true are (c), (e) and (f). False are (a), (b) and (d).

</details>

### In the wild

**6.** A lorry has a limiter: its engine cannot drive it faster than 80 kilometres an hour on the flat. A stretch of motorway, flat and 12 kilometres long, has a camera at each end.

- (a) What is the shortest time in which the lorry can cover the stretch?
- (b) One night it takes exactly this time. What do you know about its speed half-way? Prove it. (Cut the stretch in two at any place you like.)
- (c) On another night it takes 9 minutes and 20 seconds. Could it have stopped? For how long at most?
- (d) On a third night it takes 8 minutes and 45 seconds. What follows?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At most 80 kilometres in an hour are $$\tfrac{80}{60} = \tfrac43$$ kilometres in a minute. For 12 kilometres the lorry needs at least $$12 \cdot \tfrac34 = 9$$ minutes.

(b) It drove at exactly 80 all the way. Take any two moments of the drive. They cut it into three parts, and in each part it covered at most $$\tfrac43$$ kilometres a minute. If in the middle part it had covered less than that, the other two would have had to make up for it, and they cannot. So the average speed between **any** two moments was exactly 80. The speed at one moment is the limit of such averages, so it was 80 at every moment.

An average that equals the limit leaves no room anywhere.

(c) Yes. If it drives at 80 whenever it moves, it needs 9 minutes, and 20 seconds are left. So it stood still for at most 20 seconds. (In truth for less, because a lorry needs time to brake and to get going again.)

(d) The average speed was $$12 : \tfrac{8.75}{60} = 82.3$$ kilometres an hour. By the mean value theorem that was its speed at some moment. So the limiter does not work, or the road is not flat, or a clock is wrong. The theorem says that the statements cannot all be true. It does not say which one is false.

**Check.** 9 minutes and 20 seconds are $$\tfrac{560}{3600}$$ hours, and the average is 77.1 kilometres an hour, below the limit. ✓

**Answer:** (a) 9 minutes. (b) It was 80 at every moment. (c) Yes, for at most 20 seconds. (d) At some moment it did 82.3, so one of the assumptions is wrong.

</details>

**7.** A potter's kiln writes down its temperature every ten minutes. At full power it heats by 6 degrees a minute. With the power off it cools by at most 4 degrees a minute. A glaze is spoiled above 830 degrees. The log says 812 and, ten minutes later, 816.

- (a) What is the highest temperature that the kiln can have reached in between? Draw the diamond. Its sides have two different slopes.
- (b) And the lowest?
- (c) The potter says: "Four degrees in ten minutes, that is as calm as it gets." What do you answer?
- (d) How often must the kiln write down its temperature so that no peak can be more than 5 degrees above two equal readings?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Heat at full power for s minutes, then cool as fast as possible for the other 10 − s:

$$812 + 6s = 816 + 4\,(10 - s)$$

$$10s = 44$$ gives s = 4.4 minutes, and the corner is at 812 + 26.4 = **838.4** degrees.

(b) First cool, then heat. For s minutes down and 10 − s up:

$$812 - 4s = 816 - 6\,(10 - s)$$

$$10s = 56$$ gives s = 5.6, and the corner is at 812 − 22.4 = **789.6** degrees.

(c) "Four degrees in ten minutes" is the average. The log is compatible with a peak of 838.4, which spoils the glaze. It is also compatible with a perfectly calm kiln. The log cannot decide it. If the glaze matters, look at the pots, or write down the temperature more often.

(d) For two equal readings, h minutes apart, the corner is where 6s = 4(h − s), so $$s = 0.4h$$ and the peak is 2.4 h above the readings. It is at most 5 for h ≤ 2.08. So every two minutes is enough: the peak is then at most 4.8 degrees.

{% include figure.html name="mvt-kiln" caption="The diamond of the kiln. Its upper corner lies above the line at which the glaze is spoiled, although both readings are well below it." %}

**Check.** At the corner of (a): from 838.4 down to 816 are 22.4 degrees in 5.6 minutes, 4 a minute. ✓

**Answer:** (a) 838.4 degrees. (b) 789.6 degrees. (c) The log does not exclude a spoiled glaze. (d) Every two minutes (at most 2.08).

</details>

**8.** In a very large network, computers are joined at random, with c links for each computer on average. If c is above 1, one huge connected piece forms. The share S of all computers that belong to it solves

$$S = 1 - e^{-cS}$$

A program starts with S = 1, puts S into the right side again and again, and stops when a step is smaller than 0.001.

- (a) Find the slope of $$g(S) = 1 - e^{-cS}$$, and show that at a solution it is c(1 − S).
- (b) For c = 3 the solution is 0.9405. The program stops at 0.94053. For c = 1.2 it stops at 0.3179, after a last step of 0.0009. Find k at the solution for both cases, and estimate how far the second answer still is from the solution.
- (c) Between the start and the solution the slope of g is at most its value at the solution. Why? What does that make of your estimate?
- (d) A colleague starts with S = 0 "because a network begins empty". What happens? Use the slope.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$g'(S) = c\,e^{-cS}$$. At a solution $$e^{-cS} = 1 - S$$, so the slope is c(1 − S).

(b) For c = 3: k = 3 · 0.05952 = 0.1786. The rest of the way is about $$\tfrac{0.1786}{0.8214} = 0.22$$ times the last step. The answer is good.

For c = 1.2 we do not know the solution, but the last value is near it: k = 1.2 · (1 − 0.3179) = 0.8185. Then $$\tfrac{k}{1 - k} = 4.5$$, and the rest is about 4.5 · 0.0009 = 0.004. So the solution is near 0.314. (It is 0.3137. Rounded to two decimals, the program says 0.32 and the truth is 0.31.)

(c) $$g'(S) = c\,e^{-cS}$$ falls as S grows. The program comes down from 1 to the solution, so every place on its way is above the solution, and the slope there is smaller than at the solution. So the slope at the solution is a k for the whole way, and with it the estimate is a guarantee. We took k at 0.3179 instead, which is a little above the solution, so our k is a little too small. At 0.3137 it is 0.8236 and the factor is 4.67.

(d) S = 0 solves the equation: 1 − e⁰ = 0. The program stops at once and reports that there is no huge piece. It has found a fixed point, and the wrong one. The slope there is c, which is above 1, so 0 pushes its neighbours away. A start at 0.01 runs away from 0 and arrives at the right answer in the end. Only the start at exactly 0 never leaves.

**Check.** Put 0.3137 into the right side: 1.2 · 0.3137 = 0.37644 and $$1 - e^{-0.37644} = 0.3137$$. ✓

**Answer:** (a) c(1 − S). (b) k = 0.179 and about 0.82; the second answer is off by about 0.004. (c) g′ falls, so its value at the solution is the largest on the way, and the estimate becomes a guarantee. (d) The program stays at 0, a fixed point that repels.

</details>

**9.** Two accounts start with 1,000 euros. The first pays 3 per cent a year, with interest on interest: after t years it holds $$1{,}000 \cdot 1.03^t$$. The second pays 3.6 per cent of the first deposit every year: it holds 1,000 + 36t.

- (a) At the start, which account grows faster?
- (b) Show that after the start the two accounts can be equal at most once more.
- (c) Find the year in which that happens.
- (d) A saver compares the accounts after 7 years, sees the second one ahead by 22 euros and says: "It is ahead, and it was ahead all the time. It will stay ahead." What does the theorem say about the moment at which its lead is largest? Find it.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The rates in euros a year at t = 0 are 1,000 · ln 1.03 = 29.56 and 36. The second grows faster.

(b) Let D(t) = 1,000 · 1.03ᵗ − 1,000 − 36t. Its derivative $$29.56 \cdot 1.03^t - 36$$ rises, so it is 0 at most once. So D has at most two zeros. One is t = 0. There is room for one more.

(c) After 12 years the accounts hold 1,425.76 and 1,432. After 13 years they hold 1,468.53 and 1,468. So the first overtakes in the 13th year (at t = 12.93). After that there is no zero left, and it stays ahead for ever.

(d) D is 0 at the start and 0 again at 12.93. By Rolle's theorem its derivative is 0 in between, and there the lead of the second account is largest. $$1.03^t = \tfrac{36}{29.56} = 1.218$$ gives $$t = \tfrac{\ln 1.218}{\ln 1.03} = 6.67$$. The saver looked at the accounts just after the turning point. From then on the first account was growing faster, although it was still behind. Being ahead is about values, and what comes next is about rates.

**Check.** The lead of 22 euros after 7 years: 1.03⁷ = 1.22987, so the first holds 1,229.87 and the second 1,252. ✓ The difference is 22.13.

**Answer:** (a) the second, 36 against 29.56 euros a year. (b) D′ has at most one zero, so D has at most two. (c) In the 13th year. (d) After 6.67 years, just before the saver looked.

</details>

**10.** A dye works wants to know at which temperature wool takes up most of a dye. Each test costs a day. Five tests are done.

| temperature, °C | 60 | 70 | 80 | 90 | 100 |
| --- | --- | --- | --- | --- | --- |
| dye taken up, % | 52 | 57 | 63 | 60 | 54 |

From long experience the works knows that the uptake never changes by more than 0.8 points for each degree.

- (a) For each of the four gaps, find the highest uptake that it can hide.
- (b) Which gaps need no further test?
- (c) A test at 83 °C gives 62. What is the highest uptake that is still possible anywhere from 60 to 100?
- (d) Would you go on testing?
- (e) Another works reports 49 at 100 °C instead of 54, and trusts the 0.8 as well. What do you tell them?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Half the sum of the two readings, plus $$\tfrac{0.8 \cdot 10}{2} = 4$$:

| gap | half the sum | ceiling |
| --- | --- | --- |
| 60 to 70 | 54.5 | 58.5 |
| 70 to 80 | 60 | 64 |
| 80 to 90 | 61.5 | 65.5 |
| 90 to 100 | 57 | 61 |

(b) The best test so far gave 63. The first gap cannot beat it, and neither can the last. They are finished, and no test in them would be worth a day.

(c) The gap from 80 to 90 is now two gaps, 3 and 7 degrees long. From 80 to 83 the ceiling is $$\tfrac{63 + 62}{2} + 1.2 = 63.7$$. From 83 to 90 it is $$\tfrac{62 + 60}{2} + 2.8 = 63.8$$. The gap from 70 to 80 still has 64. So nothing above 64 is possible anywhere.

(d) The best test gave 63, and the best possible value is 64. A further day can bring at most one point. Whether that is worth it is a question for the works. The mathematics has done its part: it has turned "maybe there is something much better" into "at most one point".

(e) From 60 at 90 °C to 49 at 100 °C the uptake falls by 11 points in 10 degrees. By the mean value theorem there is a temperature in between where it falls by 1.1 points for each degree. So the limit of 0.8 is false for their wool, or a reading is wrong. Every conclusion that used 0.8 is worthless for them, the ones about the other gaps included.

{% include figure.html name="mvt-search" caption="The four gaps with their diamonds. The dashed line marks the best test so far. Only two of the upper corners reach above it." %}

**Check.** The corner of the gap from 80 to 90: 63 + 0.8s = 60 + 0.8(10 − s) gives s = 3.125 and the height 65.5. ✓ So 83 °C was a good place for the next test, right below the highest corner.

**Answer:** (a) 58.5, 64, 65.5 and 61. (b) The first and the last. (c) 64. (d) At most one point can be gained. (e) Their readings refute the 0.8.

</details>

### Stretch

**11.** Every function has its own mean. For a function f and two places a < b, let c be the place at which f takes its average slope from a to b.

- (a) Show that for x² this is always the arithmetic mean $$\tfrac{a + b}{2}$$, and for $$\tfrac1x$$ (with a and b positive) the geometric mean $$\sqrt{ab}$$.
- (b) Find it for ln x. Lesson 8.2 used this mean for a heat exchanger. Compute all three for a = 12 and b = 75.
- (c) Show that for all positive a < b the mean of ln x lies between the other two. (Write $$b = a\,e^{2s}$$ and use two races from Step 5 with cosh and sinh.)
- (d) For x³ on the interval from m − d to m + d, find c. How far is it from the middle for m = 10 and d = 1? For m = 10 and d = 0.1?
- (e) What does (d) say about the size of the error if you take the middle for c on a short interval?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\tfrac{b^2 - a^2}{b - a} = a + b$$, and 2c = a + b gives $$c = \tfrac{a + b}{2}$$. For $$\tfrac1x$$:

$$\frac{\tfrac1b - \tfrac1a}{b - a} = \frac{a - b}{ab\,(b - a)} = -\frac{1}{ab}$$

and $$-\tfrac{1}{c^2} = -\tfrac{1}{ab}$$ gives $$c = \sqrt{ab}$$.

(b) $$\tfrac1c = \tfrac{\ln b - \ln a}{b - a}$$, so $$c = \tfrac{b - a}{\ln b - \ln a}$$, the **logarithmic mean**. For 12 and 75: geometric $$\sqrt{900} = 30$$, logarithmic $$\tfrac{63}{\ln 6.25} = \tfrac{63}{1.8326} = 34.38$$, arithmetic 43.5.

(c) With $$b = a\,e^{2s}$$ and s > 0, all three means have the factor $$a\,e^s$$:

$$\begin{aligned} \sqrt{ab} &= a\,e^s \\[4pt] \frac{b - a}{\ln b - \ln a} &= \frac{a\,(e^{2s} - 1)}{2s} = a\,e^s\,\frac{\sinh s}{s} \\[4pt] \frac{a + b}{2} &= \frac{a\,(e^{2s} + 1)}{2} = a\,e^s \cosh s \end{aligned}$$

So the claim is $$1 \le \tfrac{\sinh s}{s} \le \cosh s$$, or s ≤ sinh s ≤ s cosh s.

*First race.* s and sinh s both start at 0. Their rates are 1 and cosh s, and cosh s ≥ 1. So sinh s ≥ s.

*Second race.* sinh s and s cosh s both start at 0. Their rates are cosh s and cosh s + s sinh s. The second is larger by s sinh s, which is not negative. So s cosh s ≥ sinh s.

(d) The average slope is $$\tfrac{(m + d)^3 - (m - d)^3}{2d} = \tfrac{6m^2 d + 2d^3}{2d} = 3m^2 + d^2$$. So

$$c = \sqrt{m^2 + \tfrac{d^2}{3}}$$

For m = 10 and d = 1 that is $$\sqrt{100.3333} = 10.01665$$, which is 0.01665 from the middle. For d = 0.1 it is $$\sqrt{100.003333} = 10.000167$$, which is 0.000167 from the middle.

(e) An interval ten times shorter brings c a hundred times closer to the middle. The distance shrinks with the square of the length. So on short intervals the middle is a very good guess for c. There is one exception, a middle at which f″ is 0. For x³ that is m = 0, and there the formula gives $$c = \tfrac{d}{\sqrt3}$$, more than half of the way to the end, however short the interval is. But the *slope* in the middle is a good guess even then. It is 3m², the average is 3m² + d², and the miss is d² for every m. That is why the difference quotient *across* a place, from x − h to x + h, was so much better in lesson 9.1 than the one to the right.

**Check.** In (b): 30 < 34.38 < 43.5. ✓ Put c = 34.38 back: $$\tfrac{1}{34.38} = 0.02909$$ and $$\tfrac{1.8326}{63} = 0.02909$$. ✓

**Answer:** (a) as shown. (b) $$\tfrac{b - a}{\ln b - \ln a}$$; 30, 34.38 and 43.5. (c) s ≤ sinh s ≤ s cosh s, by two races. (d) $$\sqrt{m^2 + d^2/3}$$; 0.01665 and 0.000167. (e) It shrinks with the square of the length.

</details>

**12.** Counting changes of sign. In 1637 René Descartes stated a rule, now called **Descartes' rule of signs**: *a polynomial has at most as many positive zeros as its coefficients have changes of sign.* (Leave out the zeros among the coefficients. The coefficients 1, −3, 1 have two changes.)

- (a) A project costs 100 now and 40 after a year. Then it brings 60 after two, three and four years. At the yearly factor q its value today is $$-100 - \tfrac{40}{q} + \tfrac{60}{q^2} + \tfrac{60}{q^3} + \tfrac{60}{q^4}$$. Multiply by q, look at the derivative, and show that at most one positive q makes the value 0.
- (b) Lesson 7.10 had a gravel pit with the payments −100, 220, −61 and −66, and found the two rates 10% and 50%. Show without solving anything that there cannot be a third positive q.
- (c) Prove Descartes' rule. Use (a) and (b) as the pattern: multiply by a power that puts a change of sign at the exponent 0, and differentiate.
- (d) How many real zeros has $$x^7 - 3x^2 + 1$$? How many of its seven zeros are not real?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Multiplying by q changes no positive zero:

$$W(q) = -100q - 40 + \frac{60}{q} + \frac{60}{q^2} + \frac{60}{q^3}$$

Every term with a q in it falls as q grows: the first because of its minus, the others because q is in the bottom. So W′ is negative everywhere, W falls, and it has at most one zero. The payments change their sign once, and there is one rate of return: 9.8 per cent, by trying.

(b) Multiply by q again:

$$\begin{aligned} W(q) &= -100q + 220 - \frac{61}{q} - \frac{66}{q^2} \\[4pt] W'(q) &= -100 + \frac{61}{q^2} + \frac{132}{q^3} \end{aligned}$$

W′ has one change of sign, and it falls, because both fractions do. So W′ has at most one positive zero, and by the rule of Step 2 W has at most two. Lesson 7.10 found two. The list is complete.

(c) Use the number V of changes. If V = 0, all terms have the same sign for positive x, and there is no positive zero. So the rule holds for V = 0.

Now suppose that it holds for V − 1 changes, and take a sum of powers with V. Pick one of the changes. It happens between two neighbouring terms with the exponents m < n. Take a number r between m and n and multiply everything by $$x^{-r}$$. No positive zero is gained or lost. The term $$a_k x^k$$ becomes $$a_k x^{k - r}$$, and its derivative is

$$(k - r)\,a_k\,x^{k - r - 1}$$

For all terms up to m the factor k − r is negative, so their coefficients change sign. For all terms from n on it is positive, and they keep it. So the change between m and n disappears, and all the others stay. The derivative has V − 1 changes, and so at most V − 1 positive zeros. By the rule of Step 2 the function has at most V.

Starting from V = 0 this gives the rule for V = 1, then for 2, and so on (induction, lesson 5.5).

(d) The coefficients 1, −3, 1 have two changes, so there are at most two positive zeros. At 0 the value is 1, at 1 it is −1, and far out it is positive. So there are exactly two.

For the negative zeros put −x for x: $$-x^7 - 3x^2 + 1$$. One change, so at most one. The value is 1 at 0 and negative far out, so exactly one. And 0 is not a zero. That makes three real zeros. Each of them is a simple one: at a double zero the derivative would be 0 as well, and $$7x^6 - 6x = x\,(7x^5 - 6)$$ is 0 only at 0 and at 0.970, where the polynomial has the values 1 and −1.01. So the three count once each, and four of the seven are not real.

**Check.** In (a), q = 1.098: −100 − 36.43 + 49.77 + 45.33 + 41.28 = −0.05, nearly 0. ✓ In (d), four is an even number, as it must be: zeros that are not real come in mirror pairs (lesson 7.10). ✓

**Answer:** (a) W falls, so at most one zero. (b) W′ has at most one zero, so W has at most two. (c) Induction on the number of changes: each step loses one change and allows one zero more. (d) Three real zeros, two of them positive, and four that are not real.

</details>

**13.** The straight line between two table entries. Let f have a second derivative whose size is at most M from a to b, and let h = b − a. Let L be the straight line through the two points of the curve at a and at b.

- (a) Show that w(x) = (x − a)(b − x) is largest in the middle, with the value $$\tfrac{h^2}{4}$$.
- (b) Take a place p strictly between a and b. Choose the number C so that the function $$F(x) = f(x) - L(x) - C\,w(x)$$ is 0 at p. How many zeros has F? What follows for F″?
- (c) Conclude that $$f(p) - L(p) = -\tfrac12 f''(z)\,(p - a)(b - p)$$ for some place z between a and b, and that the error of the line is at most $$\tfrac{M h^2}{8}$$.
- (d) A table gives the sine for every full degree. How large can the error of a straight line between two entries be?
- (e) From 0° to 180° such a table with lines is wrong in one direction only. Which one, and why?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) w′(x) = (b − x) − (x − a) = a + b − 2x, which is 0 in the middle, and w is a parabola that opens downwards. In the middle both factors are $$\tfrac h2$$.

(b) At a and at b the line meets the curve and w is 0. So F is 0 at a, at b and by the choice of C at p. Three zeros. Then F′ has at least two zeros, one between a and p and one between p and b. And F″ has at least one zero z between those two.

(c) L is a straight line, so L″ = 0. And w″ = −2. So F″(z) = f″(z) + 2C = 0, and $$C = -\tfrac12 f''(z)$$. Put this into F(p) = 0:

$$\begin{aligned} f(p) - L(p) &= C\,w(p) \\[4pt] &= -\tfrac12\,f''(z)\,(p - a)(b - p) \end{aligned}$$

The size of f″(z) is at most M, and w(p) is at most $$\tfrac{h^2}{4}$$. So the error is at most $$\tfrac12 \cdot M \cdot \tfrac{h^2}{4} = \tfrac{M h^2}{8}$$.

(d) In radians h = 0.0174533, and the second derivative −sin x has at most the size 1. So the error is at most $$\tfrac{0.00030462}{8} = 0.0000381$$. Four decimals survive.

(e) From 0° to 180° the second derivative −sin x is negative, so the formula of (c) gives f(p) − L(p) > 0. The curve lies above every one of its chords there, and the table with lines is always a little too small. It is the picture of lesson 9.10: a dome lies above its chords.

**Check.** Test (d) at 89.5°. The line gives $$\tfrac{\sin 89° + \sin 90°}{2} = \tfrac{0.99984770 + 1}{2} = 0.99992385$$, and the true value is 0.99996192. The error is 0.0000381. ✓

**Answer:** (a) $$\tfrac{h^2}{4}$$. (b) F has at least three zeros, so F″ has at least one. (c) as shown. (d) at most 0.0000381. (e) Too small, because the curve is a dome.

</details>

## In a paper

Ishaan Gulrajani, Faruk Ahmed, Martin Arjovsky, Vincent Dumoulin and Aaron Courville, "Improved Training of Wasserstein GANs", 2017. The quotations follow the third version of the preprint, of December 2017.

**The machine.** A network called the generator makes samples, for example pictures. A second network, the critic, gives every sample one number, and it learns to give high numbers to real samples and low numbers to made ones. Its success is measured by a difference:

$$\begin{aligned} \text{success} = {} & \text{mean of } D \text{ over the real} \\[4pt] & {}- \text{mean of } D \text{ over the made} \end{aligned}$$

The generator then learns to make samples that the critic rates higher. Lesson 8.7 read the paper before this one, which showed why the difference is a good measure of distance.

**Why the critic needs a speed limit.** Without one, a critic could multiply all its numbers by a thousand and be a thousand times as successful, without having learned anything. So D must be 1-Lipschitz: its value may change by at most the distance between two samples. The older paper forced this by keeping all the weights small. This paper looks for something better, and it begins with the sentence of this lesson. A differentiable function is 1-Lipschitz, it says,

> if and only if it has gradients with norm at most 1 everywhere

**Both halves for one input.** Read "gradient with norm at most 1" as "slope of size at most 1".

*If* the slope has at most the size 1 everywhere, then $$\lvert D(y) - D(x) \rvert = \lvert D'(c) \rvert \, \lvert y - x \rvert \le \lvert y - x \rvert$$. That is Step 4, and it is the mean value theorem.

*Only if:* suppose D is 1-Lipschitz. Then every difference quotient has at most the size 1, and so has its limit, the slope. That half needs no theorem.

For a sample with many inputs, walk from x to y along the straight line, and watch D as a function of one number, the way travelled. That is the trick of Example 3. It needs every place of the line to belong to the domain, and so "everywhere" means everywhere on the way as well, not only at the samples.

**A critic by hand.** Let a sample be a single number. The real samples are 0 and 6. The made ones are 2 and 3. Pair the made with the real ones, 2 with 0 and 3 with 6. Then the success of the critic is

$$\begin{aligned} & \tfrac12\bigl[D(0) - D(2)\bigr] + \tfrac12\bigl[D(6) - D(3)\bigr] \\[4pt] &\le \tfrac12 \cdot 2 + \tfrac12 \cdot 3 = 2.5 \end{aligned}$$

by the speed limit. No critic can beat 2.5. One that reaches it must lose the full 2 on the way from 0 to 2 and gain the full 3 on the way from 3 to 6. Now remember the lorry of Problem 6: an average that equals the limit leaves no room anywhere. So D has the slope −1 on the whole way from 0 to 2 and the slope +1 on the whole way from 3 to 6. This is what the paper proves in its Proposition 1 for samples with any number of inputs, and the words of its proof are the words of that problem: "so the inequalities have to actually be equalities".

{% include figure.html name="mvt-critic" caption="Three critics that all reach the success 2.5. The filled dots are the real samples and the hollow ones the made samples. On the two paired stretches the slope is forced to be 1 in size. Between 2 and 3 nothing is forced." %}

**Two slips to check a proof by.** The proposition gives the points between a pair as $$x_t = tx + (1 - t)y$$, and the proof claims that $$\lVert x_t - x \rVert = t \lVert y - x \rVert$$. Put in t = 0. The first line gives the point y, and the second says that it is no distance away from x. In the proof the letters are the other way round, $$x_t = (1 - t)x + ty$$. A few lines later this appears as $$(1 - t)x - ty$$, with a minus. With t = 1 that would be −y. Neither slip hurts the result. Both are found in ten seconds by putting in the ends, and that is worth doing with every formula for "a point between".

**From a theorem to a penalty.** A network with millions of weights cannot be forced to obey a limit everywhere. The paper samples:

> Given that enforcing the unit gradient norm constraint everywhere is intractable, enforcing it only along these straight lines seems sufficient and experimentally results in good performance.

"These straight lines" run from a real sample to a made one. At a random place on such a line the slope is measured, and the critic pays 10 · (size of the slope − 1)². Two gaps lie between this and the theorem.

*Places that were not tested.* The mean value theorem needs the limit at every place of the way. A slope of 1 at 99 per cent of the places and of 20 on the last per cent gives a change of 0.99 + 0.20 = 1.19 over a way of 1. No finite number of tests excludes this. The authors say so themselves: "seems sufficient" is the word of an experiment and not of a proof.

*Pairs that do not belong together.* The proposition speaks about the best pairing. The algorithm draws the real sample and the made one separately. In our example the pair of 0 and 3 is drawn as often as the pair of 0 and 2. On its line the critic is asked to have a slope of size 1 also between 2 and 3, where nothing forces it, and where a smooth critic has to turn from −1 to +1 and must be level somewhere. The flat critic of the picture is one of the best and pays a penalty all the same: a random place falls between 2 and 3 with the chance $$\tfrac14\left(\tfrac13 + \tfrac14\right) = 0.146$$, and there it pays the full 10.

**Work it.** Take one real sample and one made sample at the distance d. The critic has a constant slope v between them, so its success is v d, and it pays 10(v − 1)².

- (a) Which v is best for the critic?
- (b) How large is it for d = 1, for d = 3 and for d = 20? Is the critic 1-Lipschitz?
- (c) What does its success say about the distance, compared with the truth d?
- (d) How would you change the number 10 to bring v closer to 1, and what does the paper report about 10?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Maximise v d − 10(v − 1)². The derivative d − 20(v − 1) is 0 at

$$v = 1 + \frac{d}{20}$$

(b) 1.05, 1.15 and 2. The critic is never 1-Lipschitz. A penalty is not a limit: near v = 1 it costs next to nothing to go a little further, because the square is level there, while the gain grows at the full rate d. This is lesson 9.11: the cost of a small miss is of second order.

(c) The success is $$d + \tfrac{d^2}{20}$$. For d = 3 it is 3.45 in place of 3, and for d = 20 it is 40 in place of 20. The further apart the samples are, the more the critic exaggerates.

(d) With the factor λ in place of 10 the best slope is $$1 + \tfrac{d}{2\lambda}$$. A larger λ brings it closer to 1. The paper uses λ = 10 throughout, which its authors "found to work well across a variety of architectures and datasets". That is a report of experience, and it depends on how far apart samples are, which is to say on the unit in which they are measured.

**Check.** For d = 3 and v = 1.15 the critic has 3.45 − 10 · 0.0225 = 3.225. With v = 1 it would have 3, and with v = 1.3 it would have 3.9 − 0.9 = 3. ✓

</details>

**Four things for a reader.**

- **Look for the word "everywhere".** It turns a statement about slopes into one about values. If the text then tests only some places, the theorem no longer applies, and an experiment takes over.
- **A limit in a theorem and a penalty in a program are different things.** Work out where the best compromise lies. With a square for a penalty it is always beyond the limit, and how far depends on how much there is to gain: 5 per cent for d = 1, and 100 per cent for d = 20.
- **When an inequality is reached, everything inside it is reached.** This turns one equation about the ends into a statement about every place in between. Many proofs in optimisation end like this.
- **Put the ends into every formula for "a point between".** t = 0 and t = 1 find exchanged letters and wrong signs at once.

## In code

Optional. Nothing later depends on it.

Problem 10 looked for the best dyeing temperature by hand. The program does the same with a function, and it never needs its derivative, only a limit for it. It keeps a list of gaps with the height of their diamonds, and it always tests at the highest corner that is left. When that corner is less than 0.001 above the best test, it stops, with a proof in its hands.

```python
"""Find the largest value of a costly function, with a guarantee."""
import heapq
from math import sin


def f(x):
    return sin(x) + 0.5 * sin(7 * x)


K = 4.5         # the slope is cos(x) + 3.5 cos(7x), never more than 1 + 3.5


def corner(a, fa, b, fb, k):
    """Place and height of the upper corner of the diamond over a gap."""
    height = (fa + fb) / 2 + k * (b - a) / 2
    place = (a + b) / 2 + (fb - fa) / (2 * k)
    return place, height


def search(f, a, b, k, tolerance):
    """Test the highest corner again and again until nothing can hide."""
    fa, fb = f(a), f(b)
    tests, best = 2, max((fa, a), (fb, b))
    gaps = []

    def add(a, fa, b, fb):
        place, height = corner(a, fa, b, fb, k)
        heapq.heappush(gaps, (-height, place, a, fa, b, fb))

    add(a, fa, b, fb)
    while True:
        top, x, a, fa, b, fb = heapq.heappop(gaps)
        yield tests, best, -top
        if -top - best[0] <= tolerance:
            return
        fx = f(x)
        tests, best = tests + 1, max(best, (fx, x))
        add(a, fa, x, fx)
        add(x, fx, b, fb)


if __name__ == "__main__":
    print("tests   best value      at   nothing is higher than")
    show = {2, 3, 5, 10, 20, 40}
    for tests, (value, x), ceiling in search(f, 0, 6, K, 0.001):
        if tests in show:
            print(f"{tests:5d}   {value:10.5f}  {x:6.4f}   {ceiling:10.5f}")
    print(f"{tests:5d}   {value:10.5f}  {x:6.4f}   {ceiling:10.5f}   done")
    grid = max(f(6 * i / 10000) for i in range(10001))
    print(f"a grid of 10001 tests finds {grid:.5f}")
```

```text
tests   best value      at   nothing is higher than
    2      0.00000  0.0000     13.13116
    3      0.72169  2.9180      6.92643
    5      0.72169  2.9180      3.71905
   10      0.74899  2.2520      2.23402
   20      1.40449  1.1430      1.56609
   40      1.40467  2.0017      1.43015
  195      1.40468  1.1392      1.40566   done
a grid of 10001 tests finds 1.40468
```

Read the last column. After 20 tests the best value is almost right already, but the program cannot know it, because a peak of 1.566 is still possible somewhere. Most of the work goes into the proof and not into the search. A grid with 10,001 tests finds the same number, and says nothing about what lies between its places.

The function has two hills of the same height, at 1.139 and at 2.002. The program has to close the gaps at both of them.

**Your turn.** The guarantee is only as good as K. Run the search with K = 2.5 and with K = 1. Then write a function that goes through the finished tests and looks for two neighbours that no function with this K could give.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def refuted(tests, k):
    """Return two tests that no function with the limit k could give."""
    tests = sorted(tests)
    for (a, fa), (b, fb) in zip(tests, tests[1:]):
        if abs(fb - fa) > k * (b - a):
            return (a, fa), (b, fb)
    return None


for k in (4.5, 2.5, 1.0):
    seen = {}

    def noted(x):
        seen[x] = f(x)
        return seen[x]

    for tests, (value, x), ceiling in search(noted, 0, 6, k, 0.001):
        pass
    bad = refuted(seen.items(), k)
    verdict = "no contradiction seen"
    if bad:
        (a, fa), (b, fb) = bad
        verdict = f"refuted: slope {(fb - fa) / (b - a):.2f} near {a:.2f}"
    print(f"K = {k}: {tests:3d} tests, best {value:.4f}, {verdict}")
```

```text
K = 4.5: 195 tests, best 1.4047, no contradiction seen
K = 2.5:  26 tests, best 1.4022, no contradiction seen
K = 1.0:   6 tests, best 1.3088, refuted: slope 1.24 near 0.00
```

With K = 1 the search stops after six tests and is wrong. The check finds it out, because two of its tests are too far apart in height. With K = 2.5 the search stops after 26 tests. Its answer, 1.4022, is wrong as well: the true value is 1.4047, and the program had promised to be within 0.001. **And no two tests contradict the limit.** Tests can refute a K, and they can never confirm one. The slope that breaks the limit may lie in a gap, and that is exactly where nobody has looked.

</details>
