---
title: "Improper Integrals"
description: "A gas well gives less every year. Four formulas fit its first year equally well, and they disagree about the gas it will give in all: two name an amount, and two say that there is no end to it. You learn what an area without an end means, why it is not enough that a curve goes to zero, how a spike of infinite height can hold a finite area, and how to decide such questions without calculating. Then you find out whether a robot ever arrives, why your phone works in a city, how many mistakes are left in a program, and why the average of some things does not exist."
level: Intermediate
time: 4 h
math: true
prereqs:
  - /math/integral-calculus/the-fundamental-theorem-of-calculus/
  - /math/integral-calculus/substitution/
  - /math/integral-calculus/integration-by-parts/
  - /math/limits-and-continuity/limits-at-infinity-and-infinite-limits/
  - /math/advanced-algebra/infinite-geometric-series/
next:
  - /math/integral-calculus/areas-volumes-and-lengths/
---

## The problem

A gas well is strongest on its first day. After that the pressure in the rock falls, and so does the flow. This one began with a rate of 60 million cubic metres a year. After exactly one year the rate was 30.

Now the owner wants to sell it, and the buyer has one question: *how much gas will come out of this well in all?*

To answer it you need a formula for the years that have not happened yet. The engineer has four. All of them say 60 at the start and 30 after a year:

| formula for the rate | after 2 years | after 5 years |
| --- | --- | --- |
| A: $$60 \cdot 2^{-t}$$ | 15.0 | 1.9 |
| B: $$\dfrac{60}{(1 + 0.414t)^2}$$ | 17.9 | 6.4 |
| C: $$\dfrac{60}{1 + t}$$ | 20.0 | 10.0 |
| D: $$\dfrac{60}{\sqrt{1 + 3t}}$$ | 22.7 | 15.0 |

{% include figure.html name="ii-well" caption="Four forecasts for one well. All of them go through the two readings that exist, and all of them go down to zero." %}

They look like four shades of the same thing. Each falls for ever, and each goes to zero. So one would expect four numbers for the gas in all, some smaller and some larger.

Add up the gas, as in [lesson 10.1](/math/integral-calculus/adding-up-change/), up to a late year T:

| million m³ | A | B | C | D |
| --- | --- | --- | --- | --- |
| 10 years | 86.5 | 116.7 | 143.9 | 182.7 |
| 100 years | 86.6 | 141.4 | 276.9 | 654.0 |
| 1,000 years | 86.6 | 144.5 | 414.5 | 2,151.3 |

A has stopped long ago. B seems to be about to stop. C and D do not think of it. The well that gives less and less, and in the end next to nothing, would give more gas than there is on Earth.

This is not a puzzle made up for a lesson. The four belong to a family of formulas that J. J. Arps wrote down in 1945, and wells are valued with it to this day. (Arps is usually quoted with the range from A to C. Curves beyond C, such as D, came into use later.) For wells in shale rock the first years often fit best with a curve like C or D. Then the calculation for "in all" returns *infinity*, and somebody has to decide by hand where to stop.

So what separates A and B from C and D? How do you see it in a formula before you have calculated for a thousand years? And what do you tell the buyer?

## Building the idea

### Step 1: An area without an end is a limit

Up to now every integral had two ends. What should this mean?

$$\int_0^\infty 60 \cdot 2^{-t}\,dt$$

You cannot put ∞ into an antiderivative. It is not a number (lesson 8.4). But you can do what the table did: stop at T, and then ask where the result goes when T grows.

$$\int_0^T 60 \cdot 2^{-t}\,dt = \frac{60}{\ln 2}\,\bigl(1 - 2^{-T}\bigr)$$

For T = 10 the bracket is 0.999. For T = 30 it is 0.999999999. The limit is 1, and the well holds 60/ln 2 = 86.6 million cubic metres.

An integral with an endless stretch, or with an endless height, is called an **improper integral**. It is defined by walking towards the bad place without ever standing on it:

$$\int_a^\infty f(x)\,dx = \lim_{T \to \infty} \int_a^T f(x)\,dx$$

If the limit is a number, the integral **converges**, and that number is its value. If there is no such number, it **diverges**, and it has no value at all. That second case includes "grows beyond every bound", and also "swings for ever and never settles".

Do it for the other three:

$$\begin{aligned} \text{B:} &\quad \int_0^T \frac{60}{(1 + 0.414t)^2}\,dt \\[2pt] &\quad = 144.9\left(1 - \frac{1}{1 + 0.414T}\right) \to 144.9 \\[6pt] \text{C:} &\quad \int_0^T \frac{60}{1 + t}\,dt \\[2pt] &\quad = 60\ln(1 + T) \to \infty \\[6pt] \text{D:} &\quad \int_0^T \frac{60}{\sqrt{1 + 3t}}\,dt \\[2pt] &\quad = 40\left(\sqrt{1 + 3T} - 1\right) \to \infty \end{aligned}$$

So the table was right. For A and B there is a last cubic metre. For C and D there is none.

For a decay with the rate k there is a shortcut that you have used twice already, for the dye and for the antibiotic of [lesson 10.9](/math/integral-calculus/numerical-integration/). The tail from any place on is *first height divided by rate*:

$$\int_a^\infty y_a\,e^{-k(x - a)}\,dx = \frac{y_a}{k}$$

After five years, well A still gives 1.875 a year. Its rate is ln 2 = 0.693. So 1.875/0.693 = 2.7 million cubic metres are left in it. That is all the gas from year five to the end of time, and it is less than one and a half years' worth at the rate of year five.

### Step 2: Going to zero is not enough

All four curves go to zero. So that cannot be the point. What is it?

Look at 1/x from 1 onwards, but not in equal steps. Cut it at 1, 2, 4, 8, 16. Every piece is twice as long as the one before.

{% include figure.html name="ii-blocks" caption="Pieces that double in length. Above, under 1/x, each piece is twice as long and half as high as the one before, so all have the same area. Below, under 1/x², each is twice as long and a quarter as high, so the areas halve." %}

From one piece to the next the length doubles and the height halves. *The area stays the same.* Each piece has ln 2 = 0.693. And there is no end of pieces. So the sum passes every number, although the curve gets as low as you like.

Now the same with 1/x². The length doubles, but the height goes down to a quarter. So each piece has *half* the area of the one before: ½, ¼, ⅛ … From [lesson 5.4](/math/advanced-algebra/infinite-geometric-series/) you know that such a sum has an end. It is 1.

That is the whole secret. *A curve must fall faster than the pieces grow.* For $$x^{-p}$$ the length goes by 2 and the height by $$2^{-p}$$. So the areas go by

$$r = 2 \cdot 2^{-p} = 2^{1 - p}$$

and a geometric sum has an end when r < 1. That means p > 1:

$$\int_1^\infty \frac{dx}{x^p} = \begin{cases} \dfrac{1}{p - 1} & \text{if } p > 1 \\[6pt] \text{no value} & \text{if } p \le 1 \end{cases}$$

The border is 1/x, and 1/x itself is on the wrong side. Go back to the well. Far out, B looks like 1/t², with p = 2. C looks like 1/t. D looks like $$t^{-1/2}$$. The engineer could have told the owner in ten seconds.

(And A? An exponential halves its height with every fixed step, while the pieces grow. It beats every power, [lesson 8.6](/math/limits-and-continuity/orders-of-growth/).)

### Step 3: The other wall

The rain basin of [lesson 10.8](/math/integral-calculus/integrating-rational-functions/) emptied through a hole in its floor, and its time was the area under 5,000/√h from h = 0 to 2.25. At h = 0 this curve is infinitely high. The power rule gave 15,000 seconds and did not complain. Was that allowed?

Do the same as before. Do not stand on the bad place. Start at a small ε, and let it go to 0 from the right:

$$\int_\varepsilon^1 \frac{dx}{\sqrt x} = 2 - 2\sqrt\varepsilon \to 2$$

So yes. The curve goes up without a bound, and the area under it is 2.

The pieces explain it again. Now they *halve* in length: from ½ to 1, from ¼ to ½, from ⅛ to ¼. The height of 1/√x goes up by √2 from one to the next, and the length goes down by 2. So each area is $$\sqrt2/2 = 0.71$$ of the one before. A geometric sum, and it has an end.

For $$x^{-p}$$ the height goes up by $$2^p$$ and the length down by 2. So $$r = 2^{p - 1}$$. Everything is turned round:

$$\int_0^1 \frac{dx}{x^p} = \begin{cases} \dfrac{1}{1 - p} & \text{if } p < 1 \\[6pt] \text{no value} & \text{if } p \ge 1 \end{cases}$$

| | towards 0 | towards ∞ |
| --- | --- | --- |
| $$1/\sqrt x$$ | 2 | no value |
| $$1/x$$ | no value | no value |
| $$1/x^2$$ | no value | 1 |

There is a picture that shows why the table is so symmetrical. Fold the plane along the diagonal, so that x and y change places. The curve y = 1/√x becomes x = 1/√y, and that is y = 1/x². The thin chimney over 0 turns into the thin tail along the axis. *They are the same region.*

{% include figure.html name="ii-mirror" caption="The chimney of 1/√x over the stretch from 0 to 1, and its mirror image: the tail of 1/x² to the right of 1. If one has an area, so has the other." %}

The chimney above height 1 has the area of the tail of 1/x², which is 1. Under it lies a square with the area 1. Together 2 ✓.

And 1/x is its own mirror image. It fails on both sides. That is why it is the border.

{% include viz.html type="function-plot" family="blocks" caption="Choose a side and a power. The bars show the areas of the pieces, one after the other. Look for the power at which they stop shrinking." %}

### Step 4: Count the bad places first

This integral looks harmless:

$$\int_0^\infty \frac{dx}{\sqrt x\,(1 + x)}$$

It has *two* bad places: the end that is infinitely far away, and 0, where it is infinitely high. Each gets its own limit. So cut somewhere in between, for example at 1, and ask both sides.

- Near 0 the bracket is about 1. The curve looks like $$x^{-1/2}$$. p < 1: fine.
- Far out the bracket is about x. The curve looks like $$x^{-3/2}$$. p > 1: fine.

Both have a value, so the whole has one. (It is π. Put x = u², then dx = 2u du, and what is left is 2/(1 + u²).)

If only one side fails, the whole fails. For 1/x² from 0 to ∞ the far end is fine and the near end is not, so there is no value. For no power p do both sides work. *A pure power never has a finite area from 0 to ∞.* You will need this for the paper.

A bad place can also lie in the middle. Then it counts twice, once from each side. This is a trap, because the formula does not warn you:

$$\int_{-1}^{8} \frac{dx}{\sqrt[3]{x}} \qquad\text{and}\qquad \int_{-1}^{8} \frac{dx}{x}$$

Both are infinitely high at 0. For the first, p = ⅓. Both sides are fine: −1.5 from the left and 6 from the right, 4.5 together. For the second, p = 1. Both sides fail, and "ln 8 − ln 1 = 2.08" is not an area of anything.

So make it a habit, before any calculation: **where is the stretch endless, and where is the height endless?** Mark these places on a line. One limit for each side of each place.

### Step 5: You need not calculate to decide

Often there is no antiderivative, and often you do not need the number at once. You want to know *whether* there is one. Then compare.

**From above.** If 0 ≤ f(x) ≤ g(x) and g has a finite area, so has f. There is simply not enough room to do otherwise. Take $$e^{-x^2}$$ from 1 on. For x ≥ 1 we have x² ≥ x, so $$e^{-x^2} \le e^{-x}$$, and the area under that is 1/e = 0.37. So the tail of the bell exists and is smaller than 0.37.

**From below.** If f lies above something with an endless area, then f has an endless area. $$\tfrac{2 + \sin x}{x}$$ is never below 1/x. So it diverges.

**Look-alike.** What counts is only how the function behaves *near the bad place*. If f and g are positive there and f/g goes to a number that is neither 0 nor ∞, then both share the same fate. So replace every sum by its strongest term (lesson 8.6):

| function, far out | looks like | verdict |
| --- | --- | --- |
| $$\dfrac{x + 7}{x^3 - 2x + 9}$$ | $$1/x^2$$ | converges |
| $$\dfrac{1}{\sqrt{x^2 + 5x}}$$ | $$1/x$$ | diverges |
| $$x^{50}\,e^{-x/10}$$ | a decay | converges |

The third line needs one more thought, because no quotient with a plain decay settles there. Use "from above". Far enough out $$x^{50}$$ is smaller than $$e^{x/20}$$ (lesson 8.6), so the function is smaller than $$e^{-x/20}$$, and that has a finite area.

Beware of the wrong direction. "Smaller than something infinite" says nothing. 1/x² is smaller than 1/x, and it is fine all the same. "Larger than something finite" says nothing either.

### Step 6: When it holds only because plus and minus cancel

So far all functions were positive. Then the sum can only grow: it settles, or it runs away. With both signs there is a third way.

{% include figure.html name="ii-arches" caption="The curve sin x / x. Each arch is smaller than the one before, and they take turns above and below the axis." %}

Under sin x/x the arches have the areas 1.852, −0.434, 0.257, −0.183 and so on. They shrink to zero, and they take turns. So the running sum swings with ever smaller swings, and it settles, at π/2. But take away the signs, and the arches together have no end. They shrink only like 1/k, and that is the border case again.

Such an integral lives on cancelling alone. It has a value, but you must be careful with it. The next one shows how careful:

$$\int_{-1}^{1} \frac{dx}{x}$$

"The left side is minus infinity, the right side plus infinity, the curve is symmetrical, so it is 0." Stop at −ε on the left and at 2ε on the right:

$$\ln\varepsilon - \ln 2\varepsilon = -\ln 2$$

for every ε, however small. Go closer on the one side than on the other, and any number you like comes out. So it has no value. (If a paper takes the same ε on both sides, it says so: it is then called the **Cauchy principal value** and marked with P or PV. That is an agreement, not an area.)

The safe test: put bars around f. If $$\lvert f\rvert$$ has a finite area, then f has one, and no order and no cut can disturb it.

One more thing that sounds true and is not: "if the area to infinity is finite, the curve must go to zero." Think of spikes of height 1 at 1, 2, 3 …, and make the k-th one $$1/2^k$$ wide. The areas together are less than 1, and the curve returns to the height 1 for ever. So going to zero is neither enough nor necessary. *What counts is the area of the pieces.*

### Step 7: How far is far enough?

In practice you stop somewhere. Then the tail is your mistake, and you must know how big it is. The two families could not be more different:

| tail from b on | is | below 0.001 from |
| --- | --- | --- |
| $$e^{-x}$$ | $$e^{-b}$$ | b = 6.9 |
| $$1/x^2$$ | 1/b | b = 1,000 |
| $$1/x^{1.1}$$ | $$10/b^{0.1}$$ | b = $$10^{40}$$ |

With a decay you just go a little farther. With a power you never get there with strips. But you do not have to. *Calculate the near part and add the tail by hand.* For 1/(1 + x²) from 0 on, the tail looks like 1/x², so it is about 1/b. Stop at b = 10:

$$\arctan 10 + \tfrac{1}{10} = 1.4711 + 0.1 = 1.5711$$

The true value is π/2 = 1.5708. Without the tail, one would have to go to 3,000 for that.

Or bend the ruler (lesson 10.5). With x = 1/u the far end moves to 0, and an endless stretch becomes a short one:

$$\int_1^\infty \frac{dx}{1 + x^4} = \int_0^1 \frac{u^2}{1 + u^4}\,du$$

The left side frightens every program. The right side is a job for Simpson with eight strips. The other kind goes away in the same manner. A root in the bottom disappears with x = u²: $$\tfrac{dx}{\sqrt x} = 2\,du$$.

### Step 8: What infinity is telling you

A diverging integral is not a failure of mathematics. It is a message, and there are two versions of it.

*The formula is used where it does not hold.* No well gives gas for a thousand years. No crack has an infinite stress at its tip (Problem 9). An electron with the radius 0 would have infinite energy (Problem 10). Somewhere before the bad place another law takes over.

*The answer depends on where you stop.* Then you have to say where you stop. For well C the honest sentence is not "206 million cubic metres". It is "206 million *in 30 years*, 247 in 60". With a convergent forecast the horizon hardly matters after some time. With a divergent one the horizon *is* the answer.

And that is what one should tell the buyer. Two readings cannot decide between the four formulas. Up to the fifth year they lie between 84 and 120, and there one can talk about a price. "In all" is a question about a part of the curve that nobody has seen.

## Where the formula comes from

**The powers.** For p ≠ 1 the antiderivative of $$x^{-p}$$ is $$\tfrac{x^{1-p}}{1-p}$$. So

$$\int_1^T \frac{dx}{x^p} = \frac{T^{1-p} - 1}{1 - p}$$

If p > 1, the exponent 1 − p is negative, $$T^{1-p}$$ goes to 0, and 1/(p − 1) is left. If p < 1, the exponent is positive, and it grows without a bound. For p = 1 the antiderivative is ln T, and it grows without a bound too, only slowly. The other end is the same formula with ε instead of T:

$$\int_\varepsilon^1 \frac{dx}{x^p} = \frac{1 - \varepsilon^{1-p}}{1 - p}$$

Now $$\varepsilon^{1-p}$$ goes to 0 if 1 − p is *positive*.

**The comparison.** Let 0 ≤ f ≤ g, and let G be the area under g from a on. Look at

$$F(T) = \int_a^T f(x)\,dx$$

Since f is never negative, F never falls. Since f ≤ g, it never passes G. Something that never falls and has a ceiling settles. That is the theorem on rising sequences from [lesson 8.5](/math/limits-and-continuity/limits-of-sequences/) (take T = 1, 2, 3, …; in between F is caught between its two neighbours), and it stands on the property of the real numbers in lesson 8.9. It tells you that a value exists. It does not tell you which.

**The look-alike test.** Let f and g be positive far out, and suppose f/g → c, with c > 0. Then from some place on the quotient lies between c/2 and 2c. So from there on

$$\tfrac c2\,g(x) \le f(x) \le 2c\,g(x)$$

If g has a finite area, the right side gives f one. If g has none, the left side denies it to f. What lies before that place is an ordinary integral and does not matter.

**Why bars are safe.** The function $$f + \lvert f\rvert$$ is either 0 or $$2\lvert f\rvert$$. So it lies between 0 and $$2\lvert f\rvert$$, and if $$\lvert f\rvert$$ has a finite area, then by comparison so has this. Take $$\lvert f\rvert$$ away again:

$$f = \bigl(f + \lvert f\rvert\bigr) - \lvert f\rvert$$

A difference of two numbers is a number ✓.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Cut towards the bad place in pieces that double (or halve), and ask by which factor the areas change. If the factor stays safely below 1, there is an end. If it is 1 or more, there is none. 1/x is the border on both sides and fails on both. (Very close to the border one has to look more closely, Problem 12.) If you forget which powers are good where, test 1/x²: its tail is short and its chimney is thick.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Does the robot ever arrive?

A robot in a warehouse drives up to a shelf and has to stop in front of it. It starts to slow down 4 metres before. Two programmers have written a rule for the speed. Let s be the distance that is still to go, in metres, and v the speed in metres per second.

- Rule A: *the speed is half of what is left.* v = 0.5s.
- Rule B: *with the root.* v = 0.8√s.

In both the robot gets slower and slower and has the speed 0 at the shelf. In the first test one of the two robots stands at the shelf after five seconds. The other is reported as "stuck".

**Asked.** (a) How long does each need? (b) How long does A need until it is within a centimetre, how long until it is within a millimetre? (c) What if v goes with some other power of s?

**Plan.** For a short way ds the robot needs the time ds/v. The whole time is the sum of these from s = 0 to s = 4. At s = 0 the speed is 0, so 1/v is infinitely high there. One bad place, so one limit: stop at a distance ε before the shelf.

**Work.** (a) Rule B:

$$\int_\varepsilon^4 \frac{ds}{0.8\sqrt s} = 2.5\,\bigl(\sqrt4 - \sqrt\varepsilon\bigr) \to 5 \text{ s}$$

Rule A:

$$\int_\varepsilon^4 \frac{ds}{0.5s} = 2\ln\frac4\varepsilon \to \infty$$

B arrives after 5 seconds. A never arrives.

(b) For ε = 0.01 it is 2 ln 400 = 12.0 seconds. For ε = 0.001 it is 2 ln 4,000 = 16.6 seconds. Each further tenth of the distance costs another 2 ln 10 = 4.6 seconds, and this goes on without an end.

{% include figure.html name="ii-robot" caption="The distance that is left, over the time. With the root the robot arrives and stands. With the straight proportion it creeps, and it never gets there." %}

(c) Near 0 the time goes with $$1/s^p$$. Lesson, Step 3: finite for p < 1, infinite for p ≥ 1. So the speed must go down more slowly than the distance does.

**Close.** Rule B is nothing exotic. v = 0.8√s means v² = 0.64s, and that is braking with the constant 0.32 metres per second squared, as in a car (lesson 8.1). A car does stop. Rule A is what one writes first, because it looks natural. It is used, too, but then with a sentence such as "within 5 millimetres counts as arrived". That sentence is the cut that Step 8 asks for. ✓

### Example 2: Your move. Why does a phone work in a city?

A phone listens to one mast. All the other masts of the city send at the same time, and for this phone they are noise. The farther away a mast is, the less of it arrives. In free space the power goes down with 1/r². Between houses it goes down faster, like 1/r³ or 1/r⁴. Write 1/r^α, and count in units of what one mast gives at a distance of 1 kilometre.

Take an endless city with one mast on each square kilometre. The phone's own mast is 0.5 kilometres away. The others are spread evenly from 1 kilometre outwards.

{% include figure.html name="ii-rings" caption="The masts around a phone, sorted into rings. A ring farther out has more masts, but each of them is weaker." %}

- (a) How many masts stand in a ring from r to r + dr? How much noise do they send? Write the whole noise as an integral.
- (b) Work it out for α = 4 and for α = 3. How many times stronger than the noise is the phone's own mast?
- (c) Now α = 2. What happens, and what does it mean?
- (d) For α = 4 and α = 3: which share of the noise comes from beyond 10 kilometres?

<details class="check" markdown="1">
<summary>Part (a): the rings</summary>

A thin ring has the area "length times width", 2πr dr (the oaks of lesson 9.5). With one mast on each square kilometre that is also the number of masts. Each gives 1/r^α. So

$$N = \int_1^\infty 2\pi r \cdot \frac{1}{r^\alpha}\,dr = 2\pi\int_1^\infty \frac{dr}{r^{\alpha - 1}}$$

</details>

<details class="check" markdown="1">
<summary>Part (b): four and three</summary>

For α = 4 the power is p = 3. N = 2π · ½ = 3.14. The phone's own mast gives $$1/0.5^4 = 16$$. That is 5.1 times the noise.

For α = 3 the power is p = 2. N = 2π = 6.28. The phone's own mast gives $$1/0.5^3 = 8$$, only 1.3 times the noise.

The noise is weaker where the houses swallow more. The walls that weaken your own signal protect you from all the others.

</details>

<details class="check" markdown="1">
<summary>Part (c): two</summary>

p = 1. The integral has no value. Up to R kilometres it is 2π ln R: 14.5 at 10 kilometres, 28.9 at 100. The phone's own mast gives 4. In an endless flat city with a free view in all directions nobody could make a call: each ring adds the same noise as the one before, if it is twice as wide.

No real city is endless, and there is always something in the way: houses, hills, in the end the curve of the Earth. The integral says that these obstacles are not a detail. The system works *because of* them.

</details>

<details class="check" markdown="1">
<summary>Part (d): the far masts</summary>

The tail from b on is $$2\pi \cdot \tfrac{b^{2 - \alpha}}{\alpha - 2}$$. Compared with the whole that is $$b^{2-\alpha}$$. For α = 4: 1/100. For α = 3: 1/10. For α = 4 a planner may forget everything beyond 10 kilometres. For α = 3 only if 10 per cent do not matter.

**Answer:** (a) as shown. (b) 5.1 times and 1.3 times. (c) No value: the horizon decides. (d) 1 per cent and 10 per cent.

</details>

### Example 3: Off the usual path. The last week brought only one

A team tests a new program and writes down every mistake it finds. In the first week there were many. Then it became quieter. After 27 weeks the manager looks at the curve. The weekly finds follow this formula closely, with t in weeks:

$$g(t) = \frac{60}{(1 + t)^{1.2}}$$

| weeks | 6 | 13 | 27 |
| --- | --- | --- | --- |
| found in all | 96.7 | 123.0 | 145.9 |

**The wrong turn.** "In the last week we found one. We have 146. If something important were still missing, it would not have become so quiet. One in 146 is less than one per cent, so we have about 99 per cent of them. Release it."

**How to notice.** The manager compares the total with the *next* piece of the same width. But the weeks that follow are not one piece. They are endlessly many. Look at pieces that double. Take 1 + t as the ruler: 7, 14, 28.

- from week 6 to week 13: 26.3 mistakes
- from week 13 to week 27: 22.9 mistakes

The second piece is twice as long and has almost as many. The factor is 22.9/26.3 = 0.871. That is not far below 1. This curve does not stop soon.

**The repair.** If the factor stays the same, then the pieces to come are a geometric sum:

$$\begin{aligned} & 22.9\,\bigl(0.871 + 0.871^2 + \dots\bigr) \\[4pt] &\quad = 22.9 \cdot \frac{0.871}{1 - 0.871} = 155 \end{aligned}$$

So 155 mistakes are still in the program, *more than have been found.* The integral says the same:

$$\int_0^\infty \frac{60}{(1 + t)^{1.2}}\,dt = \frac{60}{0.2} = 300$$

and 300 − 145.9 = 154.

Both numbers assume that the formula goes on after week 27 as it did before. Nobody has seen that part of the curve (Step 8). So do not report "154". Report "about as many again, if the finds go on falling as they have done so far". The manager's 99 per cent needs an assumption too, namely that they suddenly fall much faster, and nothing in the data speaks for it.

{% include figure.html name="ii-bugs" caption="The mistakes found, over the weeks. Each mark on the axis stands for twice the time of the one before. The curve looks flat on a calendar. Here one sees how far it still has to go." %}

**What it means.** To have half of them the team will need 31 weeks. For 90 per cent it would need 100,000. One cannot find these mistakes by testing on in the same way. They sit in places that hardly anybody visits. Other means are necessary: read the code, test the rare cases on purpose, or accept them and make sure that they do no harm.

**Close.** With 1.0 in place of 1.2 in the exponent there would be no total at all, and with an exponential the manager would have been right. All three curves look alike in the last weeks. In books on the reliability of software the two kinds even have names: models with finitely many failures and models with infinitely many. Which kind you are dealing with can be seen from the *factor between doubling pieces*, and hardly from the last week.

## What people get wrong

1. **"It goes to zero, so the area is finite."** 1/x goes to zero. *How to notice:* you have not asked how fast. Compare with 1/x.
2. **"It is infinitely high, so the area is infinite."** 1/√x has the area 2. *How to notice:* turn your head. A chimney is a tail that stands upright.
3. **Mixing up the two rules.** p > 1 is good far out, p < 1 is good near 0. *How to notice:* test with 1/x². Its tail from 1 on is 1, its chimney is endless.
4. **Overlooking a bad place inside.** The formula gives a number for 1/x² from −1 to 1, and it is −2, for a curve that is nowhere negative. *How to notice:* mark the zeros of the bottom before you integrate.
5. **∞ − ∞ = 0.** *How to notice:* two bad places have been taken in *one* limit. Each needs its own.
6. **Judging by the last piece.** "The last hundred terms hardly changed anything." *How to notice:* double the range and not just the next step (Example 3).
7. **Comparing in the wrong direction.** Being smaller than something infinite proves nothing. *How to notice:* say the sentence aloud: "There is less room than in something *finite*." or "There is more than in something *infinite*." No other sentence helps.
8. **Feeding a program with ∞.** It takes a large number instead, or a clever change of the ruler, and gives a number in any case. *How to notice:* run it with two far ends that differ by a factor of 1,000. If the results differ, look for the power.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Give the value, or say that there is none.

- (a) $$\displaystyle\int_2^\infty \frac{8}{x^3}\,dx$$
- (b) $$\displaystyle\int_0^\infty 3e^{-x/5}\,dx$$
- (c) $$\displaystyle\int_1^\infty \frac{dx}{x^{0.9}}$$
- (d) $$\displaystyle\int_0^{16} \frac{dx}{\sqrt[4]{x}}$$
- (e) $$\displaystyle\int_{-\infty}^0 e^{2x}\,dx$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The antiderivative is −4/x². At T it goes to 0, at 2 it is −1. So the value is 1.

(b) First height divided by rate: 3/0.2 = 15.

(c) p = 0.9 is less than 1, and the bad place is far out. No value.

(d) The bad place is 0, and p = ¼ is less than 1. The antiderivative is $$\tfrac43x^{3/4}$$, and $$16^{3/4} = 8$$. The value is 32/3 = 10.67.

(e) Stop at −T: $$\tfrac12(1 - e^{-2T}) \to \tfrac12$$.

**Check.** (a) by pieces: from 2 to 4 it is 1 − ¼ = ¾, and each doubling piece has a quarter of the one before. ¾ · 1/(1 − ¼) = 1 ✓.

**Answer:** (a) 1. (b) 15. (c) none. (d) 32/3. (e) ½.

</details>

**2.** Do not calculate. Mark the bad places, say what the function looks like there, and decide.

- (a) $$\displaystyle\int_0^\infty \frac{dx}{x^2 + \sqrt x}$$
- (b) $$\displaystyle\int_0^3 \frac{dx}{(x - 2)^2}$$
- (c) $$\displaystyle\int_0^1 \frac{\sin x}{x}\,dx$$
- (d) $$\displaystyle\int_0^\infty \frac{e^{-x}}{x}\,dx$$
- (e) $$\displaystyle\int_1^\infty \frac{dx}{x\sqrt{x - 1}}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Two bad places. Near 0 the root is the stronger term: $$x^{-1/2}$$, fine. Far out the square is stronger: $$x^{-2}$$, fine. It converges.

(b) One bad place, in the middle, at 2. There it is p = 2, too strong. No value.

(c) None. At 0 the formula has a hole, but the function goes to 1 there. This is an ordinary integral.

(d) Two. Far out there is a decay, fine. Near 0 the top is about 1, so it looks like 1/x. No value.

(e) Two. Near 1 it looks like $$1/\sqrt{x - 1}$$, a chimney with p = ½, fine. Far out it looks like $$x^{-3/2}$$, fine. It converges.

**Check.** The trap in (b) is that the formula gives a number: −1/(x − 2) from 0 to 3 is −1.5. For a positive curve that cannot be ✓.

**Answer:** (a) yes. (b) no. (c) yes, nothing is bad. (d) no. (e) yes.

</details>

**3.** Integrate by parts, and take the limit at the end.

- (a) $$\displaystyle\int_0^\infty x\,e^{-x/4}\,dx$$
- (b) $$\displaystyle\int_0^1 \ln x\,dx$$
- (c) Find (b) without any calculation, from a picture of $$e^x$$ for negative x.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) One piece x, the other $$e^{-x/4}$$ with the antiderivative $$-4e^{-x/4}$$:

$$\begin{aligned} & \Bigl[-4x\,e^{-x/4}\Bigr]_0^\infty + 4\int_0^\infty e^{-x/4}\,dx \\[4pt] &\quad = 0 + 4 \cdot 4 = 16 \end{aligned}$$

The bracket is 0 at both ends, far out because the decay beats x.

(b) The antiderivative is x ln x − x (lesson 10.6). At 1 it is −1. Near 0, x ln x goes to 0 (lesson 9.15). So the value is −1.

(c) The region between ln x and the axis, from 0 to 1, lies below the axis. Fold it along the diagonal. It becomes the region under $$e^x$$ from −∞ to 0, and that has the area 1. With the sign: −1.

**Check.** (a) The mean of a decay with the time constant 4 is 4, and 16/4 = 4 ✓.

**Answer:** (a) 16. (b) −1. (c) It is the mirror image of the tail of $$e^x$$.

</details>

**4.** Decide by comparing. Name the function that you compare with, and the direction.

- (a) $$\displaystyle\int_1^\infty \frac{3 + \cos x}{x^2}\,dx$$
- (b) $$\displaystyle\int_2^\infty \frac{dx}{\sqrt{x^2 - 1}}$$
- (c) $$\displaystyle\int_1^\infty \frac{\sqrt x}{x^2 + x + 1}\,dx$$
- (d) $$\displaystyle\int_0^1 \frac{e^x}{\sqrt x}\,dx$$
- (e) $$\displaystyle\int_2^\infty \frac{dx}{\ln x}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Never above 4/x². Converges.

(b) The root is smaller than x, so the fraction is larger than 1/x. Diverges.

(c) Below $$\sqrt x/x^2 = x^{-3/2}$$. Converges.

(d) $$e^x$$ is at most e there, so it is below e/√x. Converges.

(e) ln x is smaller than x, so the fraction is larger than 1/x. Diverges.

**Check.** Each time the sentence is one of the two allowed: "less than something finite" in (a), (c), (d), "more than something infinite" in (b), (e) ✓.

**Answer:** (a), (c), (d) converge. (b), (e) diverge.

</details>

**5.** You need $$\displaystyle\int_1^\infty \frac{dx}{x^3 + x}$$ to four digits.

- (a) Somebody lets a program add strips up to a far end b and forgets the rest. How large must b be if the rest is to be below 0.0001?
- (b) Up to b = 10 a program gives 0.341598. Add the tail by hand.
- (c) Bring the far end to 0 with x = 1/u. Find the exact value.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Far out the function looks like 1/x³ and lies a little below it. The tail of 1/x³ from b on is 1/(2b²). It is below 0.0001 if b² > 5,000, so b = 71.

(b) 1/(2 · 100) = 0.005. Together 0.346598.

(c) dx = −du/u². The limits 1 and ∞ become 1 and 0:

$$\begin{aligned} & \int_1^0 \frac{1}{\frac{1}{u^3} + \frac1u} \cdot \left(-\frac{du}{u^2}\right) = \int_0^1 \frac{u}{1 + u^2}\,du \\[4pt] &\quad = \tfrac12\ln 2 = 0.346574 \end{aligned}$$

**Check.** The tail in (b) was a little too large, since 1/x³ lies above the function. The result is too large by 0.00002 ✓.

**Answer:** (a) 71. (b) 0.3466. (c) ½ ln 2 = 0.346574.

</details>

### In the wild

**6.** A defibrillator charges a capacitor to 2,000 volts and lets it run out through the chest of the patient. The power in watts falls as $$P(t) = P_0\,e^{-t/\tau}$$. For a chest with a resistance of 50 ohms, $$P_0$$ is 80,000 and τ is 3.75 milliseconds.

- (a) How much energy would the chest receive if one waited for ever?
- (b) The device cuts the pulse off after 8 milliseconds, because a long weak tail can set the heart fluttering again. How much has been given by then?
- (c) When have 95 per cent been given?
- (d) Another patient has 80 ohms. Then $$P_0$$ is 50,000 and τ is 6 milliseconds. Answer (a) and (b) again. What must a good device do?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) First height times time constant: 80,000 · 0.00375 = 300 joules.

(b) What is left is the tail from 8 milliseconds on, and it is $$e^{-8/3.75} = 0.118$$ of the whole. So 88.2 per cent, 264 joules, have been given.

(c) The tail must be 5 per cent: t = 3.75 · ln 20 = 11.2 milliseconds.

(d) 50,000 · 0.006 = 300 joules. The same: the whole is what was in the capacitor, whoever takes it. But after 8 milliseconds the tail is still $$e^{-8/6} = 0.264$$. This patient has only 221 joules. The device has to measure the resistance and make the pulse longer. With 8 · 80/50 = 12.8 milliseconds the patient gets 88.2 per cent as well.

**Check.** The energy in a capacitor is ½CU². Here C = 150 microfarads: ½ · 0.00015 · 2,000² = 300 joules ✓.

**Answer:** (a) 300 J. (b) 264 J. (c) 11.2 ms. (d) 300 J, but only 221 J in 8 ms; the length of the pulse must fit the resistance.

</details>

**7.** A railway company gives an old bridge to the town and pays a sum once, for the upkeep *for ever*. The upkeep costs 50,000 euros a year at present and rises by 1 per cent a year. Money that is put away earns 3 per cent a year. A payment at the time t (in years) therefore has to be covered by $$50{,}000\,e^{0.01t}\,e^{-0.03t}$$ euros today.

- (a) How much must the railway pay?
- (b) How much of it is for the time after the first hundred years?
- (c) The town's engineer thinks that building costs will rise by 2 per cent a year, or by 2.5, or by 3. How much would it be then?
- (d) What do you advise the town?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The two exponentials together are a decay with the rate 0.02. 50,000/0.02 = 2,500,000 euros.

(b) The tail from 100 on is $$e^{-2} = 0.135$$ of the whole: 338,000 euros.

(c) With 2 per cent the rate is 0.01: 5 million. With 2.5 per cent it is 0.005: 10 million. With 3 per cent it is 0: the integrand is 50,000 for all time, and no sum is enough.

(d) The result depends on the *difference* of two percentages that nobody knows for a hundred years. Half a per cent more in the costs changes 2.5 millions to 3.3, and close to the border it changes them without limit. "For ever" is no solid basis. The town should agree on a period, for example 80 years, until the bridge has to be rebuilt anyway, and have both rates checked every ten years. Over 80 years the sum lies between 2.0 and 4.0 million in all these cases.

**Check.** 80 years: with the rate 0.02 it is $$2{,}500{,}000\,(1 - e^{-1.6})$$ = 1,995,000, with the rate 0 it is 80 · 50,000 = 4,000,000 ✓.

**Answer:** (a) 2.5 million. (b) 338,000. (c) 5 million, 10 million, no sum. (d) Agree on a period.

</details>

**8.** *Why is it dark at night?* Suppose that space is endless and that stars are spread evenly in it, n in each unit of volume, all as bright as the Sun, with the light L. A star at the distance r sends L/(4πr²) on each square metre here.

- (a) How many stars are in a shell from r to r + dr? How much of their light arrives here? (The surface of a ball is 4πr².)
- (b) Add up all shells.
- (c) Somebody objects that near stars cover far ones. Does that make the night dark?
- (d) Light needs time, and the universe is 13.8 billion years old. What does this do to the integral?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 4πr² · n · dr stars. Each sends L/(4πr²). The r² cancels: n · L · dr. *Every shell sends the same light*, whether it is near or far. There are more stars in the far ones, by exactly the factor by which each is weaker.

(b) $$\displaystyle\int_0^\infty nL\,dr$$. The integrand does not even fall. The sky would have to be infinitely bright.

(c) It makes the light finite, but not small. In an endless space every line of sight ends on some star sooner or later. So the whole sky would be as bright as the surface of a star, day and night. A star does not get darker with the distance, it only gets smaller.

(d) Light from farther away than about 13.8 billion light years has not arrived yet. The integral stops there, and nL times this distance is a small number, because the stars are so thinly spread. The dark night sky tells us that the world, or at least its light, *had a beginning*.

**Check.** The units: n is per cubic metre, L in watts, dr in metres. Watts per square metre ✓.

**Answer:** (a) 4πr²n dr stars, light nL dr. (b) No value. (c) No: it would be as bright as a star everywhere. (d) It cuts the integral off.

</details>

**9.** In front of the tip of a crack in a metal sheet the tension is

$$\sigma(x) = \frac{K}{\sqrt{2\pi x}}$$

where x is the distance from the tip. In a loaded sheet of an aircraft K is 30 (in units that give σ in megapascals if x is in metres). The sheet is 5 millimetres thick.

- (a) Give the tension 1 millimetre, 0.1 millimetres and 0.01 millimetres in front of the tip.
- (b) At the tip it is infinite. Is the force that the first 10 millimetres carry infinite, too?
- (c) Which share of this force is carried by the first 0.1 millimetres?
- (d) The metal gives way at 500 megapascals. How far does the zone reach in which the formula cannot be right?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$30/\sqrt{2\pi \cdot 0.001} = 378$$ megapascals, then 1,197 and 3,785. For each hundredth of the distance ten times as much.

(b) No. The force is tension times area, and the area of a thin strip is 0.005 dx. With p = ½ the chimney is harmless:

$$\begin{aligned} & 0.005\int_0^{0.01} \frac{30}{\sqrt{2\pi x}}\,dx \\[4pt] &\quad = 0.005 \cdot \frac{30}{\sqrt{2\pi}} \cdot 2\sqrt{0.01} \\[4pt] &\quad = 0.0120 \end{aligned}$$

in meganewtons, 12 kilonewtons, the weight of a small car.

{% include figure.html name="ii-crack" caption="The tension in front of a crack. The formula climbs without a bound. The metal gives way at the dashed line, and only in a zone of about half a millimetre." %}

(c) The area goes with √x. $$\sqrt{0.1/10} = 0.1$$: 10 per cent.

(d) σ = 500 gives $$\sqrt{2\pi x} = 0.06$$, so x = 0.0036/6.283 = 0.00057 metres, about 0.6 millimetres.

**Check.** The area up to 0.57 millimetres is $$\sqrt{0.057} = 0.24$$ of the force in (b). So a quarter of the force comes from the zone where the formula is wrong. The formula is good for the whole and bad for the tip, and engineers therefore judge a crack by K and not by the tension at the tip ✓.

**Answer:** (a) 378, 1,197, 3,785 MPa. (b) No, 12 kN. (c) 10 per cent. (d) About 0.6 mm.

</details>

**10.** Around an electron there is an electric field, and a field holds energy. In a shell from r to r + dr it is

$$\frac{0.72}{r^2}\,dr$$

in million electron volts, with r in femtometres.

- (a) Think of the electron as a small ball with the radius a. How much energy is in the field outside it?
- (b) What happens if a goes to 0?
- (c) By E = mc² the electron as a whole has 0.511 million electron volts. How large would it have to be if all of this were in the field?
- (d) Experiments have found nothing of a size down to 0.001 femtometres. What would the field energy be then? What do you conclude?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\displaystyle\int_a^\infty \frac{0.72}{r^2}\,dr = \frac{0.72}{a}$$. The far end is harmless.

(b) It grows without a bound. For the near end p = 2 is far too strong.

(c) a = 0.72/0.511 = 1.41 femtometres. That is about the size of the nucleus of a hydrogen atom.

(d) At least 720 million electron volts, 1,400 times as much as the whole electron has. So the formula does not hold down there. Physicists have known this since about 1900, and it took until the 1940s to understand what takes its place: at such small distances the empty space around the electron takes part. The infinity was the sign that something was missing.

**Check.** Compare with Problem 9. There the infinite height was harmless for the sum, here it is not. p = ½ against p = 2 ✓.

**Answer:** (a) 0.72/a. (b) Without a bound. (c) 1.41 fm. (d) 720 or more, so the law must change.

</details>

### Stretch

**11.** For every number a let

$$I(a) = \int_0^\infty \frac{dx}{(1 + x^2)(1 + x^a)}$$

- (a) Find I(0).
- (b) Substitute x = 1/u. What do you get?
- (c) Add the new form and the old one. Find I(a) for every a.
- (d) Use the same substitution to find $$\displaystyle\int_0^\infty \frac{\ln x}{1 + x^2}\,dx$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$x^0 = 1$$, so the second bracket is 2, and I(0) = ½ · π/2 = π/4.

(b) dx = −du/u², and the two ends change places. The minus sign turns them back:

$$\begin{aligned} & \int_0^\infty \frac{1}{\left(1 + \frac{1}{u^2}\right)\left(1 + \frac{1}{u^a}\right)} \cdot \frac{du}{u^2} \\[4pt] &\quad = \int_0^\infty \frac{u^a}{(1 + u^2)(1 + u^a)}\,du \end{aligned}$$

(c) The letter does not matter. The tops 1 and $$x^a$$ add up to $$1 + x^a$$, and the bracket cancels:

$$2I(a) = \int_0^\infty \frac{dx}{1 + x^2} = \frac\pi2$$

So I(a) = π/4 for every a.

(d) ln x becomes −ln u, and everything else stays the same. So the integral is equal to its own negative, and it is 0. (It has a value: near 0 the logarithm is weaker than $$x^{-1/2}$$, far out it is weaker than √x.)

**Check.** For a = 2 the integrand is 1/(1 + x²)², and lesson 10.8 gives π/4 for it as well ✓.

**Answer:** (a) π/4. (b) The same with $$u^a$$ on top. (c) π/4. (d) 0.

</details>

**12.** *The border under a magnifying glass.* Between $$1/x$$ and $$1/x^{1.001}$$ there is still room.

- (a) For which p does $$\displaystyle\int_2^\infty \frac{dx}{x\,(\ln x)^p}$$ have a value? Find it for p = 2.
- (b) For p = 1 it has none. How far must you go to collect an area of 5?
- (c) Take the pieces from $$2^k$$ to $$2^{k+1}$$ for p = 1 and for p = 2. What is the factor from one piece to the next, for large k? What does this say about the test with doubling pieces?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Put u = ln x, du = dx/x. It becomes $$\displaystyle\int_{\ln 2}^\infty \frac{du}{u^p}$$. So it has a value for p > 1. For p = 2 it is 1/ln 2 = 1.443.

(b) The area up to b is ln(ln b) − ln(ln 2). For 5 we need $$\ln b = \ln 2 \cdot e^5 = 102.9$$, so b = $$10^{44.7}$$. No program will ever notice that this area is infinite.

(c) On the ruler u all these pieces have the length ln 2. For p = 1 a piece has the area ln((k + 1)/k), for p = 2 it has

$$\frac{1}{\ln 2}\left(\frac1k - \frac{1}{k + 1}\right) = \frac{1}{\ln 2 \cdot k(k + 1)}$$

In both cases the factor goes to 1. For p = 2 it is k/(k + 2), so 0.83 at k = 10 and 0.98 at k = 100. One of the two has a value, the other has not. So: a factor that stays below a number less than 1 means yes, a factor of 1 or more means no, and a factor that *creeps up to* 1 means that you have to calculate.

**Check.** The pieces for p = 2 add up from k = 1: (1/ln 2)(1 − ½ + ½ − ⅓ + …) = 1/ln 2 ✓.

**Answer:** (a) p > 1; 1.443. (b) To about $$10^{45}$$. (c) It goes to 1 in both cases, and then the test is silent.

</details>

**13.** *A horn that you can fill but not paint.* Evangelista Torricelli found it in the 1640s, and philosophers quarrelled about it for decades. Let the curve y = 1/x turn around the x-axis, from x = 1 to infinity.

- (a) The cut at x is a disc with the radius 1/x. Find the volume, as in lesson 10.9.
- (b) Cut the horn lengthwise. How large is the cut?
- (c) "Fill the horn with paint. That takes π units. Now the wall is painted all over. But the wall is larger than the lengthwise cut, and that is infinite. So a finite amount of paint has painted an infinite wall." Where is the mistake?
- (d) For which powers $$y = x^{-q}$$ is the volume finite and the cut infinite?

{% include figure.html name="ii-horn" caption="Torricelli's horn. It is endless, its volume is π, and its lengthwise cut has no finite area." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\displaystyle\int_1^\infty \frac{\pi}{x^2}\,dx = \pi$$.

(b) The cut reaches from −1/x to 1/x. $$\displaystyle\int_1^\infty \frac2x\,dx$$ has no value.

(c) To paint means: a layer of a certain thickness, everywhere the same. A layer of the thickness d on an infinite wall needs infinitely much paint. That is right. But the paint *in* the horn does not form such a layer. Far out the horn is narrower than d, and from there on its paint is thinner than any layer. If you allow layers that get thinner and thinner, then a finite amount is enough for an infinite wall outside as well. An area and a volume cannot be compared at all.

(d) The volume needs 2q > 1, the cut is infinite for q ≤ 1. So for ½ < q ≤ 1.

**Check.** With paint of 0.1 millimetres and 1 decimetre as the unit, the horn is narrower than the layer from x = 1,000 on, that is after 100 metres. Up to there the lengthwise cut has 2 ln 1,000 = 13.8 square decimetres, quite an ordinary number ✓.

**Answer:** (a) π. (b) Infinite. (c) The layer in the horn has no fixed thickness. (d) ½ < q ≤ 1.

</details>

## In a paper

A. Clauset, C. R. Shalizi and M. E. J. Newman, "Power-Law Distributions in Empirical Data", SIAM Review, 2009, quoted from the version on arXiv. The sizes of cities, the strength of solar flares, the hits on web sites: in such lists most values are small, and a few are enormous. Often the share of values falls with a power of the size. The paper asks how one can tell whether this is really so, and it does it for twenty-four collections of data. Several well-known claims did not survive the test.

**The setting.** The chance that a value lies between x and x + dx is p(x) dx, with

$$p(x) = C\,x^{-\alpha} \qquad \text{for } x \ge x_{\min} \qquad (2.1)$$

The area under p from one end to the other must be 1, because every value lies *somewhere*. So the first question is an improper integral.

> Clearly this density diverges as x → 0 so Eq. (2.1) cannot hold for all x ≥ 0; there must be some lower bound to the power-law behavior.

**Work it.**

- (a) For which α can the area be 1? Find C. And is "it diverges as x → 0" really the reason why a lower bound is needed?
- (b) Which share of the values is larger than x?
- (c) The mean of all values is the integral of x · p(x). For which α does it exist? The spread around the mean needs the integral of x² · p(x). For which α does that exist? The paper says that α is typically between 2 and 3. What does this mean for a list of such data?
- (d) For the wars from 1816 to 1980 the paper finds α = 1.7 and $$x_{\min}$$ = 2.1 (deaths in battle for each 10,000 inhabitants). The largest value is 382. How much do the values up to b contribute to the mean of the power law? Take the C of (a). Put in b = 382, then b = 3,820.
- (e) How large is the largest of n values, roughly? Take the size that one of n values exceeds: P(x) = 1/n. Do it for the three lines of the table.

| data | α | $$x_{\min}$$ | n | largest |
| --- | --- | --- | --- | --- |
| cities (thousands) | 2.37 | 52.46 | 580 | 8,009 |
| solar flares | 1.79 | 323 | 1,711 | 231,300 |
| earthquakes (thousands) | 1.64 | 0.794 | 11,697 | 63,096 |

- (f) The paper never works with the mean of the values. It works with the mean of $$\ln(x/x_{\min})$$. What is that for a power law? Why is it the better choice?

{% include figure.html name="ii-mean" caption="What the values up to b contribute to the mean of a power law. For α = 2.5 it settles. For α = 2 and α = 1.7 it depends on where one cuts, however far out." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Far out, p must fall faster than 1/x: α > 1. Then

$$C\int_{x_{\min}}^\infty x^{-\alpha}\,dx = \frac{C\,x_{\min}^{1 - \alpha}}{\alpha - 1} = 1$$

So $$C = (\alpha - 1)\,x_{\min}^{\alpha - 1}$$, and this is the first line of the paper's Table 2.1.

The reason in the quotation is a little too short. A density may go to infinity at 0 and still be a good one: 1/(2√x) from 0 to 1 has the area 1. The true reason has two halves. The far end needs α > 1, and with α > 1 the near end has no value. No single power works at both ends (Step 4). So one end has to be cut off, and here it is the near one.

(b) The same integral from x on:

$$P(x) = \left(\frac{x}{x_{\min}}\right)^{1 - \alpha}$$

This is the paper's (2.6).

(c) x · p(x) goes with $$x^{1 - \alpha}$$. Far out this needs α − 1 > 1: the mean exists only for α > 2, and then it is

$$\frac{\alpha - 1}{\alpha - 2}\,x_{\min}$$

x² · p(x) goes with $$x^{2-\alpha}$$ and needs α > 3. So in the typical case, 2 < α < 3, there *is* a mean, but the spread around it has no value. One can calculate a spread from any list, but with longer and longer lists it does not settle. It grows.

(d) With the C from (a):

$$\begin{aligned} & C\int_{2.1}^b x^{-0.7}\,dx \\[4pt] &\quad = \frac{0.7 \cdot 2.1^{0.7}}{0.3}\,\bigl(b^{0.3} - 2.1^{0.3}\bigr) \\[4pt] &\quad = 3.922\,\bigl(b^{0.3} - 1.249\bigr) \end{aligned}$$

For b = 382 this is 3.922 · (5.951 − 1.249) = 18.4. For b = 3,820 it is 3.922 · (11.875 − 1.249) = 41.7. (If values beyond b are impossible, the area up to b must be made 1 again. Then the means are 18.9 and 41.9, hardly a difference.) If wars ten times as terrible as the worst so far are possible, the "average war" is more than twice as bad. The paper's table gives the mean 15.70 for these data. This number describes the 115 wars that have happened. For the next one it promises nothing.

(e) $$(x/x_{\min})^{1 - \alpha} = 1/n$$ gives $$x = x_{\min}\,n^{1/(\alpha - 1)}$$.

| data | expected | found |
| --- | --- | --- |
| cities | 5,460 | 8,009 |
| flares | 4,000,000 | 231,300 |
| quakes | 1,800,000 | 63,096 |

New York is about where the largest city should be, within a factor of 1.5. But the largest flare is 17 times too small, and the largest quake 29 times. If these were true power laws, there would most likely have been much larger ones. Something cuts the tail off. This is just what the paper finds with a far more careful test: "moderate" support for cities, and for flares and quakes a power law only "with cut-off". A cut-off is no surprise. The Sun does not have endless energy, and neither do the rocks of California.

(f) Put $$u = \ln(x/x_{\min})$$. Then $$x = x_{\min}e^u$$ and dx = x du, and

$$p(x)\,dx = (\alpha - 1)\,e^{-(\alpha - 1)u}\,du$$

The logarithm turns the heavy tail into a plain decay, and the mean of a decay is 1 divided by its rate: 1/(α − 1). It exists for *every* α > 1, even when the values themselves have no mean. So take the mean of the logarithms from the data, and solve for α:

$$\hat\alpha = 1 + \frac{1}{\text{mean of } \ln(x/x_{\min})}$$

This is the formula (3.1) with which the paper finds its α.

**Check.** (b) at $$x = x_{\min}$$ is 1: all values are at least as large as the smallest ✓. (c) for α = 3 gives 2, twice the smallest value ✓.

**Answer:** (a) α > 1, $$C = (\alpha - 1)x_{\min}^{\alpha - 1}$$; both ends together are the reason. (b) $$(x/x_{\min})^{1-\alpha}$$. (c) α > 2, α > 3. (d) 18.4 and 41.7. (e) See the table: cities fit, flares and quakes are cut off. (f) 1/(α − 1), and it always exists.

</details>

**Four things for a reader.** First, before you use the mean or the spread of a quantity, ask whether it exists. For a list you can always calculate one. The question is whether it stays put when the list gets longer. Second, small slips do not make a paper bad, but you must be able to see them. In Section 3 it says that a power law "obeys ln p(x) = α ln x + constant". The line falls, so a minus sign is missing: −α ln x. A few lines further on the paper speaks of the "absolute slope", and all is well again. Third, compare numbers inside a paper. The introduction gives the average population of the places in the United States as 8,226, the table as 9.00 thousand, both from the census of 2000. The two lists need not be the same, but you should have noticed. Fourth, see what the authors did with a quantity that may have no mean: they used a function of it that has one. This is a good move wherever a few giants spoil an average.

## In code

Optional. Nothing later depends on it.

The program cuts an endless stretch into pieces that double, calculates each with Simpson's rule and compares the last two. If the factor between them is below 1, it adds the rest as a geometric sum.

```python
"""Does an endless area have a value? Ask pieces that double in length."""
from math import exp, log


def piece(f, a, b, n=64):
    """Simpson's rule on one piece."""
    h = (b - a) / n
    inner = sum((4 if k % 2 else 2) * f(a + k * h) for k in range(1, n))
    return h / 3 * (f(a) + inner + f(b))


def doubling(f, start, rounds):
    """Areas of the pieces from start to 2 start, to 4 start, and so on."""
    edges = [start * 2 ** k for k in range(rounds + 1)]
    return [piece(f, a, b) for a, b in zip(edges, edges[1:])]


def judge(f, start, rounds=20):
    """Sum so far, factor of the last two pieces, estimate of the whole."""
    areas = doubling(f, start, rounds)
    so_far = sum(areas)
    r = areas[-1] / areas[-2] if areas[-2] > 0 else 0.0
    whole = so_far + areas[-1] * r / (1 - r) if r < 0.999 else None
    return so_far, r, whole


if __name__ == "__main__":
    cases = [
        ("1/x^2", lambda x: x ** -2, 1),
        ("e^(-x)", lambda x: exp(-x), 1),
        ("1/x^1.2", lambda x: x ** -1.2, 1),
        ("1/x", lambda x: 1 / x, 1),
        ("1/sqrt(x)", lambda x: x ** -0.5, 1),
        ("1/(x ln^2 x)", lambda x: 1 / (x * log(x) ** 2), 2),
    ]
    print("function        up to 2^20   factor   estimate of the whole")
    for name, f, start in cases:
        so_far, r, whole = judge(f, start)
        text = "no value" if whole is None else f"{whole:.6f}"
        print(f"{name:14} {so_far:11.4f} {r:8.4f}   {text}")
```

```text
function        up to 2^20   factor   estimate of the whole
1/x^2               1.0000   0.5000   1.000000
e^(-x)              0.3679   0.0000   0.367879
1/x^1.2             4.6875   0.8706   5.000000
1/x                13.8629   1.0000   no value
1/sqrt(x)        2046.0000   1.4142   no value
1/(x ln^2 x)        1.3740   0.9048   1.406628
```

Look at the third line. Up to $$2^{20}$$, a million, only 4.69 have come together, and the estimate is 5.000000 all the same. The last line shows the limit of the method. The true value is 1.442695. The factor 0.9048 is not constant here. It creeps up to 1 (Problem 12), and the rest is larger than the program believes.

**Your turn.** Make lists of n values that follow the power law of the paper with $$x_{\min} = 1$$. The paper gives the recipe: $$x = (1 - r)^{-1/(\alpha - 1)}$$, with r between 0 and 1. Take r = (k − ½)/n for k = 1 to n in place of random numbers. Print the mean, the mean of the logarithms, and the share of the largest value in the sum, for α = 3.5 and α = 1.8 and for n = 100, 10,000 and 1,000,000.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.


def values(alpha, n):
    """n values of a power law from 1 on, spread as evenly as chance would."""
    return [(1 - (k - 0.5) / n) ** (-1 / (alpha - 1))
            for k in range(1, n + 1)]


print("alpha        n     mean   mean of ln   share of the largest")
for alpha in (3.5, 1.8):
    for n in (100, 10_000, 1_000_000):
        x = values(alpha, n)
        logs = sum(log(v) for v in x) / n
        print(f"{alpha:5} {n:8} {sum(x) / n:8.3f} {logs:12.4f} "
              f"{max(x) / sum(x):22.4f}")
```

```text
alpha        n     mean   mean of ln   share of the largest
  3.5      100    1.644       0.3986                 0.0506
  3.5    10000    1.665       0.4000                 0.0032
  3.5  1000000    1.667       0.4000                 0.0002
  1.8      100   16.030       1.2457                 0.4692
  1.8    10000   59.340       1.2500                 0.4008
  1.8  1000000  196.298       1.2500                 0.3832
```

For α = 3.5 the mean settles at 5/3. For α = 1.8 it goes from 16 to 59 to 196: whoever collects more data gets a larger mean. And of a million values a single one makes up 38 per cent of the sum. The mean of the logarithms is 1/(α − 1), 0.4 and 1.25, in both cases, and a hundred values are enough to see it.

</details>
