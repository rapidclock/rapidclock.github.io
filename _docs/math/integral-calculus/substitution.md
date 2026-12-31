---
title: "Substitution"
description: "An ice core holds five times as much dust per metre at the bottom as at the top, and exactly the same dust per year. One total, two rulers. You learn to change the ruler of an integral so that the function becomes simple: run the chain rule backwards, find the inside whose derivative stands beside it, carry the limits along, and notice when a ruler turns back. Then you use it on the air in a duct, a grass runway, sunlight, seeds, planets, pipelines and first digits."
level: Intermediate
time: 4 h
math: true
prereqs:
  - /math/integral-calculus/antiderivatives/
  - /math/differential-calculus/the-chain-rule/
  - /math/exponentials-and-logarithms/laws-of-logarithms/
next:
  - /math/integral-calculus/integration-by-parts/
---

## The problem

A drill has brought up a core of ice, 1,600 metres long. It comes from an ice sheet on which 20 centimetres of ice settle every year. The ice holds dust that the wind once carried there. A laboratory melts the core piece by piece and weighs the dust. All numbers are for a column with a cross-section of one square metre.

| depth, m | dust in one metre of ice, mg |
| --- | --- |
| 0 | 100 |
| 400 | 125 |
| 800 | 167 |
| 1,200 | 250 |
| 1,600 | 500 |

A formula fits the readings well: at the depth z there are $$\tfrac{100}{1 - z/2000}$$ milligrams in a metre.

- **Ana** wants the total. She cuts the 1,600 metres into short pieces, multiplies, adds and gets 322 grams. It works, and it takes her an hour.
- **Ben** looks at the curve and drafts a press release: "When the deepest ice fell as snow, the air was five times as dusty as it is today."
- **Chen** has looked at the ice itself. Every year has left a layer that one can see. Near the surface a layer is 20 centimetres thick, at 800 metres it is 12 and at 1,600 metres only 4, because the ice is pressed flat and flows out to the sides. "I have melted single layers," says Chen. "There are 20 milligrams in each of them, at the top and at the bottom."

Check Chen: 0.12 metres times 167 milligrams is 20, and 0.04 times 500 is 20 as well. All three have the same ice. How can the same dust make a curve that shoots up and also a level line? Which of the two says something about the past? And can Ana have her total without an hour of adding?

(In real ice cores the last ice age *is* much dustier, per year too. But one can see that only after doing what this lesson is about.)

## Building the idea

### Step 1: One total, two rulers

Every place in the core has two addresses. One is its depth z in metres. The other is its age t in years. Take one thin slice. On the first ruler it is dz metres wide, on the second it is dt years wide. The dust in the slice does not care which ruler you hold against it:

$$\text{dust per metre} \cdot dz = \text{dust per year} \cdot dt$$

The two widths are linked by the thickness of a layer. In one year the ice covers 0.2 · (1 − z/2000) metres of depth, so

$$dz = 0.2\left(1 - \frac{z}{2000}\right)dt$$

Put this in on the left. The bracket cancels, and the dust per year is 100 · 0.2 = 20, at every depth. Where the slices are *wide* on the ruler of years, the curve is *low*, by the same factor. The area of each slice stays.

Now add up all the slices, once along each ruler:

$$\int_0^{1600} \frac{100}{1 - z/2000}\,dz = \int_0^T 20\,dt = 20\,T$$

The difficult integral has become the area of a rectangle. Only T is missing, the age of the deepest ice. A line stands inside, so Step 5 of [lesson 10.4](/math/integral-calculus/antiderivatives/) gives it:

$$\begin{aligned} T &= \int_0^{1600} \frac{dz}{0.2\,(1 - z/2000)} \\[4pt] &= \Bigl[-10{,}000\,\ln(1 - z/2000)\Bigr]_0^{1600} \\[4pt] &= 10{,}000\,\ln 5 = 16{,}094 \text{ years} \end{aligned}$$

Times 20 milligrams, this is 321,900 milligrams or 322 grams. ✓ Ana's hour in two lines.

{% include figure.html name="sb-core" caption="The same eight slices of ice, measured in metres and in years. Each slice keeps its area. What gets wider gets lower." %}

This is the whole idea of **substitution**. *You change the ruler along which you add, and you choose one on which the function becomes simple. The total stays the same, as long as you change the widths together with the heights.*

It also settles Ben's case. The height of a curve under which you add is never just "dust". It is dust *per* something. Ben read a height per metre as if it were a height per year.

### Step 2: The chain rule, read backwards

Now the same for calculating. [Lesson 9.5](/math/differential-calculus/the-chain-rule/) said: if F′ = f, then the derivative of F(g(x)) is f(g(x)) · g′(x). Read this from right to left:

$$\int f(g(x))\,g'(x)\,dx = F(g(x)) + C$$

In practice you do not search for F and g. You give the inside a name, u = g(x). It is the new ruler. A small step dx on the old ruler is a step

$$du = g'(x)\,dx$$

on the new one. Then you replace *everything*, the inside and the dx, and you have an integral in which only u occurs:

$$\int f(g(x))\,g'(x)\,dx = \int f(u)\,du$$

Take $$\displaystyle\int 2x\cos(x^2)\,dx$$. The inside is u = x². Then du = 2x dx, and 2x dx is just what stands there beside the cosine.

$$\begin{aligned} \int \cos(x^2) \cdot 2x\,dx &= \int \cos u\,du \\[4pt] &= \sin u + C \end{aligned}$$

At the end go back to the old ruler: sin(x²) + C. Differentiate, and the chain rule returns 2x cos(x²). ✓

A *number* may be missing. In $$\displaystyle\int x\,e^{-x^2/2}\,dx$$ the inside is u = −x²/2 with du = −x dx. So x dx is −du, and the integral is

$$-\int e^u\,du = -e^{-x^2/2} + C$$

The dx is not a decoration at the end of the line. It is the width of a slice, and when the ruler changes, the width changes.

### Step 3: Look for an inside with its derivative beside it

How do you find u? Look for something that stands *inside*: under a root, in an exponent, in a denominator, in a bracket with a power. Then ask one question. **Does its derivative stand beside it as a factor, up to a number?**

| function | u | du | becomes |
| --- | --- | --- | --- |
| x/(1 + x²) | 1 + x² | 2x dx | ½ · 1/u |
| (ln x)/x | ln x | dx/x | u |
| cos³x sin x | cos x | −sin x dx | −u³ |
| eˣ/(1 + eˣ) | 1 + eˣ | eˣ dx | 1/u |
| $$e^{1/x}$$/x² | 1/x | −dx/x² | −eᵘ |
| tan x | cos x | −sin x dx | −1/u |

In the last line the derivative hides. You see it when you write tan x as sin x/cos x. The first, the fourth and the last line have the same pattern: *the top is the derivative of the bottom.* Whenever that is so, up to a number, a logarithm comes out:

$$\int \frac{g'(x)}{g(x)}\,dx = \ln\lvert g(x)\rvert + C$$

For tan x this gives $$-\ln\lvert\cos x\rvert + C$$.

And when the derivative is not there? In $$\displaystyle\int e^{-x^2}dx$$ the inside −x² would need an x beside it. There is none, and you cannot conjure one up. It has long been proved that this function has no antiderivative in the usual formulas, so no choice of u can save it. In $$x\,e^{-x^2}$$ the x is there, and the integral takes one line. A single factor decides.

### Step 4: The limits belong to the ruler

An integral with limits becomes even easier, because you need not go back. Take

$$\int_0^2 \frac{x}{1 + x^2}\,dx \qquad u = 1 + x^2$$

The 0 and the 2 are marks on the ruler x. On the ruler u the same two places have the marks 1 and 5. So

$$\begin{aligned} \int_0^2 \frac{x}{1 + x^2}\,dx &= \frac12\int_1^5 \frac{du}{u} \\[4pt] &= \frac12\ln 5 = 0.805 \end{aligned}$$

You may also go back to x first and then use 0 and 2. Both ways are right. Only the mixture is wrong: the old marks on the new ruler. Here you would have to calculate ln 0.

Sometimes the new ruler runs the other way. In $$\displaystyle\int_0^{\pi/2} \frac{\sin x}{1 + \cos^2 x}\,dx$$ take u = cos x. While x climbs from 0 to π/2, u falls from 1 to 0, and du = −sin x dx:

$$-\int_1^0 \frac{du}{1 + u^2} = \int_0^1 \frac{du}{1 + u^2} = \frac\pi4$$

Write the limits in the order in which they are *reached*, start below and end above. Do not sort them by size. The two minus signs then take care of each other.

Try it. Above the axis stands the function on the ruler x, below it, drawn downwards, the function on the ruler u. Both have true units, so you can compare the areas by eye.

{% include viz.html type="function-plot" family="swap" caption="One strip on two rulers. The width is multiplied by the slope of the new ruler, the height is divided by it." %}

### Step 5: When something is left over

**The rest can be written in u.** In $$\displaystyle\int x\sqrt{x + 1}\,dx$$ the inside is u = x + 1 with du = dx. An x is left over. But x = u − 1:

$$\begin{aligned} \int (u - 1)\sqrt u\,du &= \int \bigl(u^{3/2} - u^{1/2}\bigr)\,du \\[4pt] &= \tfrac25\,u^{5/2} - \tfrac23\,u^{3/2} + C \end{aligned}$$

With u = x + 1 put back, that is $$\tfrac25(x + 1)^{5/2} - \tfrac23(x + 1)^{3/2} + C$$. A product with a sum under the root has become two powers. That is the real gain: the *sum* has moved to where one can multiply it out.

**The derivative is not there at all.** In $$\displaystyle\int \frac{dx}{1 + \sqrt x}$$ the root is what disturbs. So choose the ruler on which it disappears: u = √x, which means x = u². Then dx = 2u du:

$$\begin{aligned} \int \frac{2u}{1 + u}\,du &= \int \left(2 - \frac{2}{1 + u}\right)du \\[4pt] &= 2\sqrt x - 2\ln(1 + \sqrt x) + C \end{aligned}$$

Here you do not find du in the function. You *solve for x* and get dx. That is the second direction of the method, and it always gives you a new integral. Whether the new one is easier is another matter.

**One rule for both.** When you have finished replacing, there must be no x left, neither in the function nor in the d. If one remains and cannot be written in u, take another u. Never carry an x out in front of an integral over u. On the new ruler x is not a constant.

### Step 6: A ruler that turns back

The area under x² from −1 to 1 is ⅔. Somebody takes u = x². The limits become u = 1 and u = 1, and the integral from 1 to 1 is 0. What went wrong?

To write x² dx in u, you need dx = du/(2x), and for the x you put √u. But on the left half x is *negative*, so there x = −√u. While x walks from −1 to 1, the mark on the ruler u runs from 1 down to 0 and back to 1. It turns. Each value of u belongs to two places, and one formula cannot name both. Cut at the turn, at x = 0, and do each half by itself: ⅓ and ⅓.

But now look at $$\displaystyle\int_{-1}^1 x\,e^{x^2}dx$$, again with u = x². The limits are 1 and 1, the result is 0, and this time it is *right*. The function has opposite values left and right of 0, and the ruler that runs back takes away exactly what it adds later.

The difference is worth remembering:

- **You found g′(x) dx in the function and replaced it by du.** Then the ruler may turn as often as it likes.
- **You solved for x.** Then the ruler must run in one direction on the whole stretch, or you must cut the stretch at the turns.

In both cases the ruler must not jump. What 1/x does as a ruler from −1 to 1 is the subject of Problem 13.

{% include figure.html name="sb-turn" caption="Left: x² from −1 to 1. Right: the ruler u = x² with one arrow for each half of the way. It runs down from 1 to 0 and back up. A formula with √u knows only the way up." %}

### Step 7: What you can see without an antiderivative

A change of ruler is useful even if you cannot integrate at all.

**Letters come out.** What does the area of a quarter circle, $$\displaystyle\int_0^R \sqrt{R^2 - x^2}\,dx$$, have to do with R? Measure x in radii: x = Ru, dx = R du.

$$\int_0^R \sqrt{R^2 - x^2}\,dx = R^2\int_0^1 \sqrt{1 - u^2}\,du$$

What is left is one number, the same for all circles. You know before you integrate that the area grows with R². Whoever has to find such an integral for a hundred values of R has to find it once.

**Only the ratio counts.** For the area under 1/x from a to b take x = au. The a cancels: dx/x = du/u.

$$\int_a^b \frac{dx}{x} = \int_1^{b/a} \frac{du}{u}$$

From 1 to 3 there is as much area as from 10 to 30 or from 0.1 to 0.3. Each stretch is stretched sideways and pressed down by the same factor. That is why logarithms turn ratios into differences.

**Read from the other end.** With u = a − x the stretch from 0 to a is walked backwards:

$$\int_0^a f(x)\,dx = \int_0^a f(a - u)\,du$$

So $$\displaystyle\int_0^{\pi/2}\sin^2 x\,dx$$ and $$\displaystyle\int_0^{\pi/2}\cos^2 x\,dx$$ are equal, because sin(π/2 − u) is cos u. Together they are the integral of 1, which is π/2. So each is π/4, and nobody had to look for an antiderivative.

{% include figure.html name="sb-scale" caption="Two areas under 1/x. The right one is twice as wide and half as high at every place. Both are ln 2." %}

## Where the formula comes from

**The proof in three lines.** Let g have a continuous derivative on the stretch from a to b, and let f be continuous at all the values that g takes there. Then f has an antiderivative F, and by the chain rule F(g(x)) is an antiderivative of f(g(x)) g′(x). Use the fundamental theorem twice, once on each ruler:

$$\begin{aligned} \int_a^b f(g(x))\,g'(x)\,dx &= F(g(b)) - F(g(a)) \\[4pt] &= \int_{g(a)}^{g(b)} f(u)\,du \end{aligned}$$

Look for the place where g would have to run in one direction. There is none. Only the marks at the two ends count. That is why the ruler may turn in the first direction of Step 6.

In the second direction you *start* from the integral over x and set x = g(u). Then the formula is read from right to left. The limits a and b are now marks of u, and you have to find them: which u gives the lower x, and which gives the upper one? If g runs in one direction, there is exactly one answer for each.

**The proof that you can see.** Cut the stretch of x into pieces of the width h. The marks x₀, x₁, x₂, … become marks u₀, u₁, u₂, … on the other ruler. How wide is a piece there? By the [mean value theorem](/math/differential-calculus/the-mean-value-theorem/) there is a place c in the piece with

$$u_1 - u_0 = g'(c)\,h$$

Not approximately. Exactly. Now read the height at this place, on both rulers:

$$f(g(c))\,g'(c) \cdot h = f(g(c)) \cdot (u_1 - u_0)$$

On the left stands a strip under the first curve, on the right a strip under the second. *They have the same area, strip by strip, however coarse the cut is.* So the two sums are one and the same number. The left one tends to the integral over x, the right one to the integral over u, and one number cannot tend to two different values.

In the language of machines, g′ says how much the ruler is stretched at each place. The width is multiplied by g′ and the height is divided by it. "du = g′(x) dx" is the bookkeeping of this fact. You may use it like a fraction, because the chain rule and the mean value theorem have checked beforehand that it works.

**The rule for "per".** Often you do not have to calculate a total. You have a curve per metre and need the curve per year. The dust in the slice is the same, so

$$\text{per year} = \text{per metre} \cdot \left\lvert\frac{dz}{dt}\right\rvert$$

The bars are there because a share of something is never negative, even if the second ruler runs the other way. A height *per something* is called a **density**. Densities change with the ruler. Areas under them do not.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Draw one strip and ask: how wide is it on the other ruler? Everything else follows. The factor stands with the width, the limits are the marks at the two ends, and the height of a density changes by the inverse factor. When you are done, differentiate, and the chain rule tells you if you were right.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The air in a duct

A workshop needs 8,000 cubic metres of fresh air an hour. It comes through a round duct with a radius of 25 centimetres. The inspector drills a hole, holds a probe into the middle of the duct and reads 12 metres per second. "The cross-section is 0.196 square metres. Times 12 that is 2.36 cubic metres a second, or 8,480 an hour. Passed."

But air sticks to the wall. In a fast stream through a smooth duct the speed at the distance r from the middle follows, as a rule of thumb,

$$v(r) = 12\left(1 - \frac rR\right)^{1/7}$$

**Asked.** (a) How much air comes through in an hour? (b) What share of the reading in the middle is the mean speed? (c) Where should one hold the probe, so that it shows the mean speed directly?

**Plan.** Cut the cross-section into thin rings. A ring at the distance r has the length 2πr and the width dr, and all the air in it has the same speed. So the flow is the integral of v(r) · 2πr dr. The bracket with the seventh root is what disturbs. Take it as the new ruler: u = 1 − r/R. That is the distance from the *wall*, measured in radii.

**Work.** (a) From u = 1 − r/R you get r = R(1 − u) and dr = −R du. In the middle u = 1, at the wall u = 0.

$$\begin{aligned} Q &= \int_0^R 12\left(1 - \frac rR\right)^{1/7} 2\pi r\,dr \\[4pt] &= \int_1^0 12\,u^{1/7} \cdot 2\pi R\,(1 - u) \cdot (-R)\,du \\[4pt] &= 24\pi R^2\int_0^1 \bigl(u^{1/7} - u^{8/7}\bigr)\,du \\[4pt] &= 24\pi R^2\left(\frac78 - \frac7{15}\right) = 9.8\,\pi R^2 \end{aligned}$$

In the third line the minus sign has turned the limits round. In the last one 24 · 49/120 = 9.8. With R = 0.25 the area πR² is 0.19635, so Q = 1.924 cubic metres a second, or 6,927 an hour. *Not* passed.

(b) The flow is area times 9.8. So the mean speed is 9.8 metres per second, 49/60 or 82 per cent of the reading in the middle.

(c) The speed is the mean where $$u^{1/7} = \tfrac{49}{60}$$, so $$u = \left(\tfrac{49}{60}\right)^7 = 0.242$$. The probe belongs at a quarter of the radius from the wall, here 6 centimetres.

**Close.** The two letters R and the 12 came out in front before anything was integrated. So the 82 per cent hold for every round duct with such a profile, thick or thin, fast or slow. The place holds as well: the standard ISO 7145, on measuring the flow in a round pipe at a single point, puts the probe at 0.242 of the radius from the wall. The mean is so near to the largest value because the profile is flat. Halfway to the wall the air still has 91 per cent of the speed in the middle. But most of the area lies outside, where the speed falls steeply in the end, and it is there that the inspector lost his 1,550 cubic metres.

{% include figure.html name="sb-duct" caption="Left: the speed across the duct. Right: the same air on the ruler of the area, from the middle to the wall. The level line at 9.8 encloses as much as the curve." %}

### Example 2: Your move. A runway of grass

A small aircraft starts on a level strip of grass, 240 metres long. The propeller pulls, the air holds back, and at the speed v the aircraft gains speed at the rate

$$a = 2.5 - 0.0015\,v^2$$

in metres per second squared. It lifts off at 30 metres per second. The pilot has no formula for the speed as a function of time. She has one for the acceleration as a function of the *speed*. So she takes the speed as her ruler.

- (a) Why is dx = v dv/a?
- (b) How long is the run to lift-off when there is no wind?
- (c) A friend leaves the air resistance out. What does he get, and what would happen?
- (d) A wind of 5 metres per second blows from the front. Wings and air resistance feel the speed through the *air*, u = v + 5. How long is the run on the ground now? *Hint: the derivative of artanh(u/c) is* $$\tfrac{c}{c^2 - u^2}$$.

<details class="check" markdown="1">
<summary>Part (a): the speed as a ruler</summary>

In a short time dt the aircraft moves by dx = v dt, and its speed grows by dv = a dt. From the second, dt = dv/a. Put it into the first: dx = v dv/a. Both say how wide the same short moment is on three rulers: time, speed and distance. This works because the speed only grows. Each speed belongs to one moment.

</details>

<details class="check" markdown="1">
<summary>Part (b): no wind</summary>

$$x = \int_0^{30} \frac{v\,dv}{2.5 - 0.0015\,v^2}$$

Take w = 2.5 − 0.0015v², the bottom. Then dw = −0.003 v dv, and v dv is there. The limits: at v = 0, w = 2.5, and at v = 30, w = 2.5 − 1.35 = 1.15.

$$\begin{aligned} x &= -\frac{1}{0.003}\int_{2.5}^{1.15} \frac{dw}{w} = \frac{1}{0.003}\,\ln\frac{2.5}{1.15} \\[4pt] &= 333.3 \cdot 0.7765 = 259 \text{ metres} \end{aligned}$$

The strip is 240 metres long.

</details>

<details class="check" markdown="1">
<summary>Part (c): without the air</summary>

$$\displaystyle\int_0^{30} \tfrac{v\,dv}{2.5} = \tfrac{900}{5} = 180$$ metres. That looks like 60 metres in reserve. In truth the aircraft reaches the end of the strip 19 metres too early. The resistance is small at first, but the last part of the run is the fastest, and there it takes more than half of the pull. This is where the metres are used up.

</details>

<details class="check" markdown="1">
<summary>Part (d): wind from the front</summary>

On the ground the aircraft moves with v = u − 5. It starts at u = 5 and lifts off at u = 30, and du = dv.

$$x = \int_5^{30} \frac{u - 5}{2.5 - 0.0015\,u^2}\,du$$

Split it. The part with u is as in (b): 333.3 · ln(2.4625/1.15) = 253.8. For the part with 5, divide top and bottom by 0.0015. Then the bottom is c² − u² with c² = 1,666.7 and c = 40.825:

$$\begin{aligned} & \int_5^{30} \frac{5\,du}{2.5 - 0.0015\,u^2} \\[4pt] &\quad = \frac{5}{0.0015\,c}\Bigl[\text{artanh}\frac uc\Bigr]_5^{30} \\[4pt] &\quad = 81.65 \cdot (0.9392 - 0.1231) = 66.6 \end{aligned}$$

Together 253.8 − 66.6 = 187 metres. A wind with a sixth of the lift-off speed saves more than a quarter of the way. That is why aircraft start against the wind.

</details>

{% include figure.html name="sb-runway" caption="The speed along the strip. With the wind from the front the aircraft lifts off after 187 metres. Without wind it is not fast enough when the grass ends." %}

### Example 3: Off the usual path. Where is sunlight strongest?

A book on lighting shows the spectrum of the Sun: the power for each nanometre of wavelength. The curve has its peak at 502 nanometres, in the green. [Lesson 8.7](/math/limits-and-continuity/continuity-and-the-intermediate-value-theorem/) calculated this peak. A book on radio astronomy shows the spectrum of the same Sun over the frequency: the power for each terahertz. (Frequency is the speed of light divided by the wavelength, f = c/λ, with c = 299,792 when f is in terahertz and λ in nanometres.)

**Asked.** Where is the peak in the second book? And what can one say about "the strongest light of the Sun"?

**The wrong turn.** "The peak is at 502 nanometres, so in the other book it must be at 299,792/502 = 597 terahertz." But the second book has its peak at 339 terahertz. That is 884 nanometres, in the infrared, where nobody can see anything. So one of the books has a misprint? And what about the well-known sentence that our eyes are most sensitive to green *because* sunlight is strongest there?

**How to notice.** Ask of each curve: per what? The first one is per nanometre, the second per terahertz. These are different widths, and their relation changes from place to place. A band of 1 nanometre is c/λ² terahertz wide. At 500 nanometres that is 1.20, at 884 nanometres only 0.38. A peak is a comparison of heights at different places. If the heights are multiplied by a factor that changes from place to place, the highest place moves.

**Work.** For a body as hot as the Sun, Planck's law says that the power per nanometre is proportional to

$$\frac{1}{\lambda^5\,(e^{q/\lambda} - 1)} \qquad q = 2{,}493 \text{ nm}$$

Change the ruler. From λ = c/f follows that $$\left\lvert\tfrac{d\lambda}{df}\right\rvert$$ is c/f² or λ²/c. So the power per terahertz is proportional to

$$\frac{1}{\lambda^3\,(e^{q/\lambda} - 1)}$$

Two powers of λ less. To find both peaks at once, use x = q/λ. The curves are then x⁵/(eˣ − 1) and x³/(eˣ − 1). For the power n, set the derivative of the logarithm to 0:

$$\frac nx = \frac{e^x}{e^x - 1} \quad\text{or}\quad x = n\,(1 - e^{-x})$$

For n = 5 this is the equation of lesson 8.7, with x = 4.965 and λ = 2,493/4.965 = 502. For n = 3, start with 3 and repeat: 2.851, 2.827, 2.822, 2.821. So λ = 2,493/2.821 = 884 nanometres. Both books are right.

**Close.** What is true in both books? The *areas*. The light between 400 and 700 nanometres makes up 37 per cent of the total, on each ruler. Half of the power lies above 712 nanometres, on each ruler. These are statements about the Sun. "The peak lies in the green" is a statement about the Sun *and* the ruler. On a ruler that counts equal ratios, as musicians do with octaves, the peak lies at 636 nanometres, in the red. The well-known sentence about our eyes explains nothing. The eye may be well adapted to daylight, but the peak of a curve per nanometre does not show it.

{% include figure.html name="sb-sun" caption="The same sunlight, per nanometre and per terahertz. The shaded band is the visible light. It has 37 per cent of the area on both sides, but only one of the peaks lies in it." %}

## What people get wrong

**The old limits on the new ruler.** "$$\displaystyle\int_0^2 \tfrac{x}{1 + x^2}\,dx = \tfrac12\int_0^2 \tfrac{du}{u}$$." **How to notice:** after each substitution say aloud what u is at the lower end and at the upper end. Often the mixture gives itself away, here by ln 0. Often it does not.

**Writing du for dx.** "$$\displaystyle\int \cos(5x)\,dx$$, u = 5x, so sin 5x." The width is du/5. **How to notice:** differentiate the result. Or look at the size: a narrower wave has a smaller area.

**Carrying an x out in front.** "$$\displaystyle\int e^{x^2}dx = \tfrac{1}{2x}\int e^u\,du$$." **How to notice:** two letters in one line that depend on each other. Every x has to go, before you integrate.

**Sorting the limits by size.** The ruler runs from 1 to 0, one writes it from 0 to 1 and keeps the minus sign too. **How to notice:** the function is positive, and the result is negative.

**Solving for x across a turn.** Out comes 0, or too little, for an area that is clearly there. **How to notice:** the two new limits are equal, or a root appears although x takes both signs. Look at u along the whole way and not only at its ends.

**Forgetting the way back.** An integral without limits was asked in x and is answered in u. **How to notice:** the letter of the answer is not the letter of the question.

**Comparing heights of densities on different rulers.** "The peak is in the green", "the air was five times as dusty", "most seeds lie at the foot of the tree". **How to notice:** ask "per what?" and turn the statement into an area.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** The inside is given. Write down du, change the ruler, integrate and go back to x.

- (a) $$\displaystyle\int 2x\,(x^2 + 5)^7\,dx$$ with u = x² + 5
- (b) $$\displaystyle\int x^2\,e^{x^3}\,dx$$ with u = x³
- (c) $$\displaystyle\int \cos^3 x\,\sin x\,dx$$ with u = cos x
- (d) $$\displaystyle\int \frac{(\ln x)^2}{x}\,dx$$ with u = ln x
- (e) $$\displaystyle\int \frac{e^{\sqrt x}}{\sqrt x}\,dx$$ with u = √x
- (f) $$\displaystyle\int \frac{e^x}{1 + e^{2x}}\,dx$$ with u = eˣ

<details class="check" markdown="1">
<summary>Solution</summary>

(a) du = 2x dx. ∫u⁷ du = u⁸/8, so (x² + 5)⁸/8 + C.

(b) du = 3x² dx, so x² dx = du/3. The result is ⅓ $$e^{x^3}$$ + C.

(c) du = −sin x dx. −∫u³ du = −u⁴/4, so −¼ cos⁴x + C.

(d) du = dx/x. ∫u² du = u³/3, so ⅓ (ln x)³ + C.

(e) du = dx/(2√x), so dx/√x = 2 du. The result is 2$$e^{\sqrt{x}}$$ + C.

(f) du = eˣ dx, and $$e^{2x}$$ is u². So ∫ du/(1 + u²) = arctan u, and the result is arctan(eˣ) + C.

**Check.** Differentiate (e): 2$$e^{\sqrt{x}}$$ · 1/(2√x) = $$e^{\sqrt{x}}$$/√x ✓. In (f) somebody might take the whole bottom as u. Its derivative is $$2e^{2x}$$, and that does not stand on the top. The top decides.

**Answer:** (a) (x² + 5)⁸/8. (b) ⅓ $$e^{x^3}$$. (c) −¼ cos⁴x. (d) ⅓ (ln x)³. (e) 2$$e^{\sqrt{x}}$$. (f) arctan(eˣ). Each with + C.

</details>

**2.** Find the inside yourself.

- (a) $$\displaystyle\int \frac{x}{x^2 + 4}\,dx$$
- (b) $$\displaystyle\int \frac{\sin x}{\cos^2 x}\,dx$$
- (c) $$\displaystyle\int (x + 1)\sqrt{x^2 + 2x + 6}\,dx$$
- (d) $$\displaystyle\int \tanh x\,dx$$
- (e) $$\displaystyle\int \frac{dx}{x\ln x}$$
- (f) $$\displaystyle\int \frac{x}{\sqrt{1 - x^4}}\,dx$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) u = x² + 4, du = 2x dx. ½ ln(x² + 4) + C. No bars are needed, the bottom is always positive.

(b) u = cos x, du = −sin x dx. −∫u⁻² du = 1/u, so 1/cos x + C.

(c) u = x² + 2x + 6, du = (2x + 2) dx = 2(x + 1) dx. ½ · ⅔ $$u^{3/2}$$, so ⅓ $$(x^2+2x+6)^{3/2}$$ + C.

(d) tanh x = sinh x/cosh x, and the top is the derivative of the bottom: ln(cosh x) + C.

(e) u = ln x, du = dx/x. ∫du/u, so $$\ln\lvert\ln x\rvert + C$$.

(f) Under the root stands 1 − (x²)². With u = x² and du = 2x dx you get ½ ∫ du/√(1 − u²), so ½ arcsin(x²) + C.

**Check.** (f) is the tricky one. The whole root as inside would need x³ beside it. There is only an x, and x belongs to x². Differentiate: ½ · 2x/√(1 − x⁴) ✓. In (b) the derivative of 1/cos x is sin x/cos²x ✓.

**Answer:** (a) ½ ln(x² + 4). (b) 1/cos x. (c) ⅓ $$(x^2+2x+6)^{3/2}$$. (d) ln(cosh x). (e) $$\ln\lvert\ln x\rvert$$. (f) ½ arcsin(x²). Each with + C.

</details>

**3.** Carry the limits along, and do not go back to x.

- (a) $$\displaystyle\int_0^2 x\,e^{-x^2/2}\,dx$$
- (b) $$\displaystyle\int_1^{20} \frac{\ln x}{x}\,dx$$
- (c) $$\displaystyle\int_0^{\pi/3} \frac{\sin x}{\cos^3 x}\,dx$$
- (d) $$\displaystyle\int_0^{\sqrt 3} \frac{x^3}{\sqrt{x^2 + 1}}\,dx$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) u = x²/2, du = x dx, limits 0 and 2: $$\displaystyle\int_0^2 e^{-u}du = 1 - e^{-2} = 0.865$$. The limits look the same as before, but they are new. 2²/2 happens to be 2.

(b) u = ln x, limits 0 and ln 20 = 2.996: ½ · 2.996² = 4.487.

(c) u = cos x, limits 1 and ½, du = −sin x dx:

$$-\int_1^{1/2} \frac{du}{u^3} = \left[\frac{1}{2u^2}\right]_1^{1/2} = 2 - \frac12 = 1.5$$

(d) u = x² + 1, du = 2x dx, limits 1 and 4. Of x³ dx one part x dx goes into du, and x² = u − 1 is left:

$$\begin{aligned} \frac12\int_1^4 \frac{u - 1}{\sqrt u}\,du &= \frac12\left[\tfrac23 u^{3/2} - 2\sqrt u\right]_1^4 \\[4pt] &= \frac12\left(\tfrac{14}{3} - 2\right) = \frac43 \end{aligned}$$

**Check.** (d): at the end x = √3 the function has the height 5.196/2 = 2.6, and it starts flat at 0. An area of 1.33 on a width of 1.73 is a mean height of 0.77. ✓ Plausible.

**Answer:** (a) 0.865. (b) 4.487. (c) 1.5. (d) 4/3.

</details>

**4.** Here something is left over, or the derivative of the inside is not there at all.

- (a) $$\displaystyle\int x\sqrt{x + 4}\,dx$$
- (b) $$\displaystyle\int x\,(x - 3)^9\,dx$$
- (c) $$\displaystyle\int_0^9 \frac{dx}{1 + \sqrt x}$$
- (d) $$\displaystyle\int \frac{dx}{\sqrt{e^x - 1}}$$ *Take the whole root as u, and solve for x.*

<details class="check" markdown="1">
<summary>Solution</summary>

(a) u = x + 4, x = u − 4: ∫($$u^{3/2}$$ − 4$$u^{1/2}$$) du = ⅖ $$(x+4)^{5/2}$$ − (8/3)$$(x+4)^{3/2}$$ + C.

(b) u = x − 3, x = u + 3: ∫(u¹⁰ + 3u⁹) du = (x − 3)¹¹/11 + 3(x − 3)¹⁰/10 + C. Without the new ruler you would have to multiply out a tenth power.

(c) By Step 5 with the limits 0 and 3 for u: $$\Bigl[2u - 2\ln(1 + u)\Bigr]_0^3 = 6 - 2\ln 4 = 3.227$$.

(d) u² = eˣ − 1, so x = ln(1 + u²) and dx = 2u du/(1 + u²). The u cancels against the root:

$$\int \frac{2\,du}{1 + u^2} = 2\arctan\sqrt{e^x - 1} + C$$

**Check.** (c): the function falls from 1 to ¼ on a width of 9. An area of 3.2 is a mean height of 0.36 ✓. (a): differentiate, and you get $$(x+4)^{3/2}$$ − 4$$(x+4)^{1/2}$$ = √(x + 4) · x ✓.

**Answer:** (a) ⅖ $$(x+4)^{5/2}$$ − (8/3)$$(x+4)^{3/2}$$. (b) (x − 3)¹¹/11 + 3(x − 3)¹⁰/10. (c) 3.227. (d) 2 arctan √(eˣ − 1).

</details>

**5.** Five workings from a notebook. Which are right? Where a mistake was made, name the step and give the right result.

- (a) $$\displaystyle\int_0^1 x\,e^{x^2}dx = \tfrac12\int_0^1 e^u\,du = \tfrac12(e - 1)$$ with u = x²
- (b) $$\displaystyle\int_0^3 \frac{x}{\sqrt{x^2 + 16}}\,dx = \tfrac12\int_0^3 \frac{du}{\sqrt u} = \sqrt 3$$ with u = x² + 16
- (c) $$\displaystyle\int_0^\pi \cos^2 x\,\sin x\,dx = -\int_1^{-1} u^2\,du = \tfrac23$$ with u = cos x
- (d) $$\displaystyle\int \sqrt{1 + x^2}\,dx = \frac{1}{2x}\int \sqrt u\,du = \frac{(1 + x^2)^{3/2}}{3x} + C$$ with u = 1 + x²
- (e) With u = sin x: cos x dx = du and cos x = √(1 − u²). At x = 0 and at x = π, u is 0. So $$\displaystyle\int_0^\pi \cos^2 x\,dx = \int_0^0 \sqrt{1 - u^2}\,du = 0$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Right. The limits were *carried over* and not forgotten: 0² = 0 and 1² = 1. A teacher might ask whether the writer knew that.

(b) The limits. At x = 0, u = 16, and at x = 3, u = 25. Right: ½ · [2√u] from 16 to 25 = 5 − 4 = 1.

(c) Right. The ruler runs from 1 to −1, and the minus sign belongs to du.

(d) An x was carried out in front. x changes along with u. Differentiate the claim, and the quotient rule brings a second term. (The right answer needs a different idea and comes in lesson 10.7.)

(e) cos x = √(1 − u²) is true only up to π/2. After that the cosine is negative, and the ruler sin x runs back. Here the writer *solved* for cos x, so the turn matters. Cut at π/2. Each half gives π/4, together π/2.

**Check.** (e): a square is never negative, so its integral cannot be 0. This check takes two seconds. (b): the function lies between 0 and 0.6 on a width of 3, so the area is less than 1.8. √3 = 1.73 slips through this check. An estimate does not find every mistake, and naming the new limits aloud does.

**Answer:** (a) and (c) are right. (b) 1. (d) wrong step: the x in front. (e) π/2.

</details>

### In the wild

**6.** *A planet in front of its star.* Astronomers find planets of other stars by the small dip in the light when the planet passes in front. But a star is brighter in the middle of its disc than at the edge. At the distance r from the middle, measured in radii of the star, the brightness is

$$I(r) = 0.4 + 0.6\sqrt{1 - r^2}$$

compared with the middle.

- (a) Find the mean brightness of the disc. *Hint: rings, and u = 1 − r².*
- (b) The planet has a tenth of the radius of the star. So it covers 1 per cent of the disc. By how many per cent does the light drop when it stands in the middle, and when it stands at r = 0.9? (Take the brightness behind the planet as constant.)
- (c) Somebody does not know about the darker edge and calculates the radius of the planet from the dip in the middle. What does he get?
- (d) At which distance from the middle would his calculation be right?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A ring has the area 2πr dr, and the disc has π. So the mean is $$\displaystyle\int_0^1 I(r)\,2r\,dr$$. With u = 1 − r², du = −2r dr, limits 1 and 0:

$$\int_0^1 \bigl(0.4 + 0.6\sqrt u\bigr)\,du = 0.4 + 0.6 \cdot \tfrac23 = 0.8$$

(b) The planet takes away 1 per cent of the area, but the light that comes from there is I(r) times as strong as in the middle, and the whole star has the mean 0.8. In the middle: 0.01 · 1/0.8 = 1.25 per cent. At r = 0.9: I = 0.4 + 0.6 · 0.4359 = 0.6615, and 0.01 · 0.6615/0.8 = 0.83 per cent.

(c) He takes 1.25 per cent for the share of the area: √0.0125 = 0.112. The planet comes out 12 per cent too large.

(d) Where the brightness equals the mean: 0.4 + 0.6s = 0.8 gives s = ⅔ for the root. So r² = 1 − 4/9 and r = 0.745.

{% include figure.html name="sb-disc" caption="Left: the star with rings of equal area and two places of the planet. Right: the brightness on the ruler u, on which the mean of the disc is an ordinary mean." %}

**Check.** The ruler u = 1 − r² has a meaning. Rings of equal width in u have equal *area*. So the mean over the disc is an ordinary mean along u. ✓ And the mean 0.8 lies between 0.4 and 1, nearer to 1, because √u is above ½ for most of the way.

**Answer:** (a) 0.8. (b) 1.25 and 0.83 per cent. (c) 0.112 in place of 0.1. (d) At r = 0.745.

</details>

**7.** *All the water above your head.* A weather balloon rises and radios two numbers again and again: the air pressure p in pascals and the share q of water vapour, in kilograms of water per kilogram of air. The forecaster wants to know how much rain is up there. The amount of water above one square metre is

$$W = \int_0^H q\,\rho\,dz$$

where z is the height and ρ the density of the air at that height. But the balloon does not measure ρ. What she knows is this: the pressure falls with height, because there is less and less air above, and dp = −ρg dz with g = 9.81.

- (a) Show that the mass of air between two heights, above one square metre, is (p₁ − p₂)/g. How much air is above you if the pressure on the ground is 100,000 pascals?
- (b) Change the ruler from z to p in the formula for W.
- (c) On a summer day q = 0.012 · (p/100,000)³. How much water is in the air? One kilogram on a square metre is a layer of 1 millimetre.
- (d) What share of it lies below the level where p = 80,000 pascals, at about 2 kilometres?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) ρ dz = −dp/g. So the mass is $$\displaystyle\int \rho\,dz = -\frac1g\int_{p_1}^{p_2} dp = \frac{p_1 - p_2}{g}$$. For the whole atmosphere 100,000/9.81 = 10,190 kilograms. Ten tonnes on every square metre.

(b) Below, z = 0 and p = p₀. At the top p is practically 0:

$$W = \int_0^{p_0} \frac{q}{g}\,dp$$

The density of the air is gone. On the ruler p equal steps are equal masses of air.

(c) With s = p/100,000 and dp = 100,000 ds:

$$\begin{aligned} W &= \frac{100{,}000 \cdot 0.012}{9.81}\int_0^1 s^3\,ds \\[4pt] &= \frac{122.3}{4} = 30.6 \end{aligned}$$

kilograms, a layer of 30.6 millimetres.

(d) The part from s = 0.8 to 1 is 1 − 0.8⁴ = 0.59 of the whole. In the lowest fifth of the air there are three fifths of the water.

**Check.** The units in (b): (kg/kg) · Pa/(m/s²). A pascal is a newton per square metre, kg/(m s²). What remains is kg/m². ✓ A warm, humid day has 30 to 50 millimetres. In a thunderstorm more than that can fall, because the wind brings new air in from the sides.

**Answer:** (a) 10,190 kg. (b) W = ∫ q dp/g. (c) 30.6 mm. (d) 59 per cent.

</details>

**8.** *Seeds under a tree.* At the distance r metres from the trunk of a maple lie $$40\,e^{-r^2/200}$$ seeds per square metre.

- (a) How many seeds lie within the distance R of the trunk? How many are there in all?
- (b) Within which distance lies half of them?
- (c) One ranger says: "Most seeds lie at the foot of the trunk." The other has counted ring by ring, each ring 1 metre wide, and says: "Most of them lie 10 metres away." Calculate the seeds per metre of distance, and judge.
- (d) A seedling needs a place at least 12 metres from the trunk to get enough light. What share of the seeds has a chance?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A ring has the area 2πr dr. With u = r²/200, du = r dr/100:

$$\begin{aligned} & \int_0^R 40\,e^{-r^2/200}\,2\pi r\,dr \\[4pt] &\quad = 8{,}000\,\pi\int_0^{R^2/200} e^{-u}\,du \\[4pt] &\quad = 25{,}133\,\bigl(1 - e^{-R^2/200}\bigr) \end{aligned}$$

In all 25,133.

(b) $$e^{-R^2/200} = \tfrac12$$, so R² = 200 ln 2 = 138.6 and R = 11.8 metres.

(c) Per metre of distance there are $$n(r) = 80\pi\,r\,e^{-r^2/200}$$. The derivative of r $$e^{-r^2/200}$$ is (1 − r²/100) times the exponential, so the peak is at r = 10. There n = 80π · 10 · 0.6065 = 1,524 seeds per metre. Both have counted correctly, on different rulers. *Per square metre* the peak is at the trunk. *Per metre of distance* it is 10 metres away, because the rings get longer. But the word "most" is wrong in both mouths. A peak is not a majority: the fullest ring holds 1,524 of 25,133 seeds, and that is 6 per cent.

{% include figure.html name="sb-seeds" caption="The same seeds per square metre and per metre of distance. Half of them lie within 11.8 metres, whichever curve one draws." %}

(d) $$e^{-144/200} = e^{-0.72} = 0.487$$. Nearly half.

**Check.** (b) and (d) fit: half lie within 11.8 metres, a little less than half beyond 12. ✓ These are statements about areas, and no ranger can quarrel with them.

**Answer:** (a) 25,133 · (1 − $$e^{-R^2/200}$$), in all 25,133. (b) 11.8 m. (c) Both, each on his own ruler. (d) 49 per cent.

</details>

**9.** *The recorder that ran down.* For 24 hours a pen has written the flow of a spring on a strip of paper. A clockwork pulls the paper. At the start it ran at 1 centimetre an hour, but the spring of the clockwork got weaker, and after t hours the speed was only $$e^{-t/40}$$ centimetres an hour.

- (a) How long is the strip? Write the place s on the paper as a function of t, and show that ds = (1 − s/40) dt.
- (b) On the paper the flow rises along a straight line: 3 + 0.1s cubic metres an hour, with s in centimetres. How much water came in 24 hours?
- (c) A colleague stretches the strip evenly to 24 centimetres and takes the area. What does he get?
- (d) At s = 15 centimetres there is a sharp peak, from a cloudburst. When was it, and when does the colleague think it was?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The place is the integral of the speed: $$s = \displaystyle\int_0^t e^{-w/40}\,dw = 40\,(1 - e^{-t/40})$$. At t = 24 that is 40 · (1 − 0.54881) = 18.048 centimetres. From the formula $$e^{-t/40} = 1 - \tfrac{s}{40}$$, and this is ds/dt.

(b) The water is the integral over the *time*: dt = ds/(1 − s/40). Take u = 1 − s/40, so s = 40(1 − u), ds = −40 du, limits 1 and 0.54881. The flow is 3 + 4(1 − u) = 7 − 4u.

$$\begin{aligned} V &= 40\int_{0.54881}^1 \frac{7 - 4u}{u}\,du \\[4pt] &= 40\,\bigl(7 \cdot 0.6 - 4 \cdot 0.45119\bigr) \\[4pt] &= 40 \cdot 2.39524 = 95.8 \end{aligned}$$

cubic metres. (−ln 0.54881 is 0.6, of course.)

(c) The area on the paper is 3 · 18.048 + 0.05 · 18.048² = 54.14 + 16.29 = 70.43. Stretched by 24/18.048 it is 93.7 cubic metres. He is 2 per cent too low. The late hours are squeezed on the paper, and there the flow is largest.

(d) 1 − 15/40 = 0.625, so t = −40 ln 0.625 = 18.8 hours. The colleague: 15 · 24/18.048 = 19.9 hours. More than an hour too late.

**Check.** If the flow were constant, the colleague would be right: the stretched area is then flow times 24. His error comes only from the *change* of the flow. That is why the total is nearly right and the time is clearly wrong.

**Answer:** (a) 18.05 cm. (b) 95.8 m³. (c) 93.7 m³. (d) After 18.8 hours. He says 19.9.

</details>

**10.** *How much gas is in the pipe?* Natural gas flows through a pipeline of 120 kilometres. At the start the pressure is 80 bar, at the end 50 bar. Gas expands on its way and flows faster and faster, so the pressure does not fall evenly. What falls evenly is its *square*: p² = 6,400 − 32.5x, with x in kilometres. The amount of gas in the pipe is proportional to the mean pressure along the pipe.

- (a) What is the pressure in the middle?
- (b) Find the mean pressure along the pipe. *Take p as the ruler.*
- (c) Show that for any two pressures the mean is $$\tfrac23 \cdot \tfrac{p_1^3 - p_2^3}{p_1^2 - p_2^2}$$. What does it give when p₂ is nearly p₁, and when p₂ = 0?
- (d) At night the valves at both ends are closed, and the pressure evens out. What must the last kilometres be able to stand, though in operation there are never more than 52 bar in them?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) p² = 6,400 − 1,950 = 4,450, so p = 66.7 bar.

(b) From p² = 6,400 − 32.5x follows 2p dp = −32.5 dx. At x = 0, p = 80, and at x = 120, p = 50.

$$\begin{aligned} & \frac{1}{120}\int_0^{120} p\,dx = \frac{1}{120} \cdot \frac{2}{32.5}\int_{50}^{80} p^2\,dp \\[4pt] &\quad = \frac{2}{3{,}900} \cdot \frac{512{,}000 - 125{,}000}{3} \\[4pt] &\quad = 66.2 \end{aligned}$$

(c) With the length L the square falls by (p₁² − p₂²)/L in each kilometre. The same steps give $$\tfrac{2}{p_1^2 - p_2^2} \cdot \tfrac{p_1^3 - p_2^3}{3}$$. For p₂ near p₁ set p₂ = p₁ − h. The top is about 3p₁²h and the bottom about 2p₁h, so the mean is p₁, as it should be. For p₂ = 0 the mean is ⅔ p₁, and not half of it.

(d) The gas spreads until the pressure is the same everywhere, and its amount stays: 66.2 bar. The end of the pipe has to be built for that, not for 52.

**Check.** The mean lies above the mean of the two ends, 65, and a little below the pressure in the middle, 66.7. The curve of p bends downwards, so it lies above its chord. ✓

**Answer:** (a) 66.7 bar. (b) 66.2 bar. (c) p₁ and ⅔ p₁. (d) 66.2 bar.

</details>

### Stretch

**11.** Four integrals for which you need no antiderivative, only another ruler. Use u = a − x or u = −x, and add the old form and the new one.

- (a) $$\displaystyle\int_0^{\pi/2} \frac{\sqrt{\sin x}}{\sqrt{\sin x} + \sqrt{\cos x}}\,dx$$
- (b) $$\displaystyle\int_0^\pi \frac{x\sin x}{1 + \cos^2 x}\,dx$$
- (c) $$\displaystyle\int_{-2}^2 \frac{x^2}{1 + e^x}\,dx$$
- (d) What did you use about √sin in (a), about sin x/(1 + cos²x) in (b), and about x² and 1/(1 + eˣ) in (c)? Write one more integral of each kind.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) With u = π/2 − x sine and cosine change places. So the integral J equals the same integral with √cos on top. The two together are the integral of 1 from 0 to π/2. 2J = π/2, J = π/4.

(b) With u = π − x the sine stays, cos²x stays, and x becomes π − x. So J = $$\displaystyle\int_0^\pi \frac{(\pi - x)\sin x}{1 + \cos^2 x}\,dx$$. Add: 2J = π times the integral without the x. That one is, with u = cos x, $$\displaystyle\int_{-1}^1 \frac{du}{1 + u^2} = \frac\pi2$$. So J = π²/4 = 2.467.

(c) With u = −x: J = $$\displaystyle\int_{-2}^2 \frac{x^2}{1 + e^{-x}}\,dx$$. The two fractions 1/(1 + eˣ) and 1/(1 + e⁻ˣ) add up to 1. So 2J is the integral of x², 16/3, and J = 8/3.

(d) In (a) nothing at all about the root: any positive function in its place gives π/4. In (b) that the factor beside x is the same at x and at π − x. In (c) that x² is even and that the values of 1/(1 + eˣ) at x and at −x add up to 1. Examples: $$\displaystyle\int_0^{\pi/2} \frac{\sin^5 x}{\sin^5 x + \cos^5 x}\,dx = \frac\pi4$$, $$\displaystyle\int_0^\pi x\sin x\,dx = \frac\pi2 \cdot 2 = \pi$$, and $$\displaystyle\int_{-1}^1 \frac{\cos x}{1 + e^x}\,dx = \sin 1$$.

**Check.** (a): the function runs from 0 to 1 and is ½ in the middle. Half of the width π/2 is π/4 ✓.

**Answer:** (a) π/4. (b) π²/4. (c) 8/3. (d) Only the symmetry counts.

</details>

**12.** *The first digit.* Take the lengths of a thousand rivers and look only at the digits, without the decimal point: 6,650 km and 6.65 km are both 6.65. So every number becomes an x from 1 to 10. How often is the first digit a 1? If there is a law for this, it must not depend on whether one measures in kilometres or in miles.

- (a) Somebody supposes that x is spread evenly, with the density 1/9 on the stretch from 1 to 10. Then he doubles all the numbers. What is the density of the new x? Which share begins with a 1 before, and which after? *Numbers from 5 on give 10 to 20 and are moved back to 1 to 2.*
- (b) Now try the density k/x. Which k makes the whole area 1?
- (c) Show that this density stays as it is when all the numbers are multiplied by a factor c between 1 and 10.
- (d) What share of the numbers begins with 1, with 2, with 9?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) From x = 1 to 5 the new number is y = 2x, on 2 to 10. The ruler is stretched by 2, so the density is halved: 1/18. From x = 5 to 10 the new number is y = x/5, on 1 to 2. This ruler is pressed together by 5, so the density is 5/9. Before, one ninth or 11 per cent began with a 1. After, 5/9 or 56 per cent. The law does not survive a change of the unit, so it is none.

(b) $$\displaystyle\int_1^{10} \frac kx\,dx = k\ln 10 = 1$$, so k = 1/ln 10 = 0.4343.

(c) From 1 to 10/c the new number is y = cx. The new density is (k/x) · dx/dy = (k/x)/c = k/y. From 10/c to 10 it is y = cx/10, and the density is (k/x) · 10/c = k/y again. This is Step 7: under the curve 1/x only ratios count, and multiplying does not change a ratio.

(d) From d to d + 1 the area is k ln((d + 1)/d), which is the logarithm to the base 10 of 1 + 1/d. For 1: 0.301. For 2: 0.176. For 9: 0.046.

**Check.** The nine shares add up to log 2 + log 3/2 + … + log 10/9 = log 10 = 1. The product collapses. ✓ This is **Benford's law**. Lengths of rivers, populations and electricity bills follow it well. Heights of people and telephone numbers do not, because they do not reach over several powers of ten or are no measurements at all.

**Answer:** (a) 1/18 on 2 to 10 and 5/9 on 1 to 2; 11 and 56 per cent. (b) 1/ln 10. (d) 30.1, 17.6 and 4.6 per cent.

</details>

**13.** *A ruler that jumps.* Take u = 1/x, so x = 1/u and dx = −du/u².

- (a) Show that this turns $$\displaystyle\int_{-1}^1 \frac{dx}{1 + x^2}$$ into minus itself, so that it would be 0. What is its true value, and where is the mistake?
- (b) Use the same ruler from 1 to b, with b > 1. Which rule about the arctangent comes out?
- (c) Find $$\displaystyle\int_{1/3}^3 \frac{\ln x}{1 + x^2}\,dx$$.
- (d) Find $$\displaystyle\int_{1/\sqrt 3}^{\sqrt 3} \frac{dx}{(1 + x^2)(1 + x^n)}$$ for every n.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\frac{1}{1 + 1/u^2} \cdot \frac{-1}{u^2} = \frac{-1}{1 + u^2}$$, and the limits −1 and 1 stay −1 and 1. So J = −J. But the function is positive, and the true value is arctan 1 − arctan(−1) = π/2. The ruler: while x goes from −1 to 0, u runs from −1 to −∞. Then it jumps to +∞ and comes down to 1. It never passes the stretch from −1 to 1. The formula demands a ruler with a continuous derivative on the *whole* stretch, and 1/x has none at 0.

(b) On 1 to b nothing jumps. The limits become 1 and 1/b:

$$\int_1^b \frac{dx}{1 + x^2} = \int_{1/b}^1 \frac{du}{1 + u^2}$$

arctan b − π/4 = π/4 − arctan(1/b), so arctan b + arctan(1/b) = π/2.

(c) The limits change places, the factor is the one from (a), and ln(1/u) = −ln u. Together J = −J. This time nothing jumps, so J = 0. The function is negative below 1 and positive above.

(d) With u = 1/x the factor 1/(1 + xⁿ) becomes uⁿ/(1 + uⁿ), and the rest is as in (b). Add the old form and the new one: the two fractions add up to 1. So 2J = arctan √3 − arctan(1/√3) = π/3 − π/6 and J = π/12, for every n.

**Check.** (d) for n = 0 the factor is ½ everywhere, and half of π/6 is π/12 ✓. For a very large n the factor is a switch: 1 below x = 1 and 0 above. Then J is π/4 − π/6 = π/12 ✓.

**Answer:** (a) π/2, the ruler jumps at 0. (b) arctan b + arctan(1/b) = π/2. (c) 0. (d) π/12.

</details>

## In a paper

D. J. Rezende and S. Mohamed, "Variational Inference with Normalizing Flows", *Proceedings of the 32nd International Conference on Machine Learning*, 2015. The paper is about one question. A computer can easily draw random numbers from a bell curve. How can it draw from a complicated distribution with several hills, and still know the height of the density at each number that it draws? The answer is this lesson:

> A normalizing flow describes the transformation of a probability density through a sequence of invertible mappings. By repeatedly applying the rule for change of variables, the initial density 'flows' through the sequence of invertible mappings.

Think of the numbers as seeds along a line. q(z) is their **density**: the share of all numbers per unit of z. Now every number z is moved to a new place z′ = f(z). Which density do the new numbers have? The paper gives the rule as its formula (5), for vectors. For numbers on a line it reads

$$q(z') = \frac{q(z)}{\lvert f'(z)\rvert}$$

For f the authors propose a very simple kind of function. On a line, with two of its three letters set to 1 and 0, it is

$$f(z) = z + u\tanh z$$

The number u says how strongly the middle is stretched. The numbers z come from the bell curve $$q_0(z) = 0.3989\,e^{-z^2/2}$$. (Why 0.3989 makes its area 1, you will see in Stage 13.) What the stretching does, the paper says in words:

> For an expansion, the map z′ = f(z) pulls the points z away from a region [...], reducing the density in that region while increasing the density outside the region.

{% include figure.html name="sb-flow" caption="The ruler of the paper with u = 2. Above: the bell curve. Below: the density of the moved numbers. The lines connect equal numbers. The middle is stretched by 3 and gets lower. The numbers pile up on both sides." %}

**When does the function go wrong?** Not every u is allowed. The appendix says:

> When using h(x) = tanh(x), a sufficient condition for f(z) to be invertible is that w⊤u ≥ −1.

On our line w is 1, so the condition is u ≥ −1.

**Work it.**

- (a) Derive the rule for q(z′) from one strip. Then the paper says in formula (8) that a mean over the new numbers can be computed "without explicitly knowing" their density. Which formula of this lesson is that?
- (b) Take u = 2. Calculate z′, the stretch f′(z), and the new density for z = 0, 1 and 2. *The derivative of tanh z is* $$1/\cosh^2 z$$.
- (c) The authors show a picture and conclude that a bell can be turned into a distribution with two hills "by applying two successive transformations". Show that on a line *one* is enough, as soon as u > 1. *Hint: take the logarithm of the new density and look at its slope near z = 0, where tanh z is nearly z.*
- (d) Where does the condition u ≥ −1 come from? What happens to the density exactly at u = −1? For u = −3, the numbers z = 0, z = 2.985 and z = −2.985 all land on z′ = 0. What does formula (5) say about the density there, and what is right?
- (e) The authors want to use any number u without checking. So they replace it by $$\hat u = -1 + \ln(1 + e^u)$$. Show that û is always allowed. A programmer sets u = 0, "so that nothing happens at the start". What happens?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The numbers in a strip of the width dz are moved to a strip of the width $$\lvert f'(z)\rvert\,dz$$. Their share stays: $$q(z')\,\lvert f'(z)\rvert\,dz = q(z)\,dz$$. A mean over the new numbers is $$\displaystyle\int h(z')\,q(z')\,dz'$$. With the ruler z it becomes $$\displaystyle\int h(f(z))\,q_0(z)\,dz$$. That is the substitution formula, and the unknown density has dropped out.

(b) f′(z) = 1 + 2/cosh²z.

| z | z′ | stretch | old | new |
| --- | --- | --- | --- | --- |
| 0 | 0 | 3.000 | 0.399 | 0.133 |
| 1 | 2.523 | 1.840 | 0.242 | 0.132 |
| 2 | 3.928 | 1.141 | 0.054 | 0.047 |

At z′ = 0 and at z′ = 2.5 the new curve has nearly the same height, while the old one fell from 0.399 to 0.017 on this way.

(c) The logarithm of the new density is a constant − z²/2 − ln(1 + u/cosh²z). The derivative of 1/cosh²z is −2 tanh z/cosh²z. So the slope with respect to z is

$$-z + \frac{2u\tanh z/\cosh^2 z}{1 + u/\cosh^2 z}$$

Near 0 replace tanh z by z and cosh z by 1. What remains is

$$z\left(\frac{2u}{1 + u} - 1\right) = z \cdot \frac{u - 1}{u + 1}$$

For u > 1 this is positive on the right of 0 and negative on the left. The curve *rises* away from the middle on both sides. Far out it goes to 0. So there is a valley between two hills. The paper's sentence is not wrong, two steps do it. But they are not needed.

(d) f′(z) = 1 + u/cosh²z, and 1/cosh²z runs from nearly 0 up to 1, which it reaches at z = 0. So the smallest stretch is 1 + u. For u > −1 it is positive everywhere, and the ruler runs in one direction. At u = −1 the stretch is 0 at z = 0, only there. The function can still be undone, but the rule divides by 0: at z′ = 0 the density has no height. It shoots up without bound, over an area that stays 1.

For u = −3 the ruler turns back between z = −1.146 and 1.146. Formula (5) used with z = 0 gives 0.3989/2 = 0.199. Used with z = 2.985 it gives 0.00463/0.970 = 0.0048. Neither is right. The numbers from *all three* places pile up at z′ = 0, so the density is the sum, 0.199 + 0.0048 + 0.0048 = 0.209.

(e) $$\ln(1 + e^u)$$ is the logarithm of something larger than 1, so it is positive, and û > −1. That is even strictly larger, so the case with the division by 0 is excluded too. But at u = 0, û = −1 + ln 2 = −0.307. The middle is pressed together: the density at 0 is 0.399/0.693 = 0.576 in place of 0.399. Nothing happens only for û = 0, which needs $$1 + e^u = e$$, so u = ln(e − 1) = 0.541.

**Check.** For (b) and (c) look at the figure: two low hills at z′ = ±1.8 with the height 0.138, and between them the valley with 0.133. The valley is shallow, because u = 2 is not far above 1.

**Answer:** (a) The substitution formula. (b) 0.133, 0.132, 0.047. (d) Infinite at one place; 0.209, the sum over all three. (e) A contraction with û = −0.307.

</details>

**Four things for a reader.** First, translate a formula for vectors into one for numbers on a line before you judge it. The determinant in the paper becomes a derivative, and the condition w⊤u ≥ −1 becomes something that you can draw. Stage 12 and Stage 13 bring the way back. Second, with every density ask how many places lead to it. The rule with a single term needs a ruler that runs one way. Third, "non-decreasing" and "increasing" are not the same. The appendix proves its condition with the first word, the rule for the density needs the second, and the repair quietly delivers it. Fourth, set the parameters of a formula to 0 and look at what is left. Here it is not what most people expect. (And in formula (19) of the paper an ln is missing on the right side. You see it when you compare it with (18).)

## In code

Optional. Nothing later depends on it.

The rule of the paper on trial. The program draws 200,000 numbers from the bell curve and moves each one with u = 2. Then it counts how many land in each stretch, and compares this with "height times width", with the heights from the rule.

```python
import math
import random

random.seed(5)


def flow(z, u):
    return z + u * math.tanh(z)


def slope(z, u):
    return 1 + u / math.cosh(z) ** 2


def bell(z):
    return math.exp(-z * z / 2) / math.sqrt(2 * math.pi)


def back(y, u):
    """The z that lands on y, by halving. The ruler must run one way."""
    low, high = -20.0, 20.0
    while high - low > 1e-10:
        middle = (low + high) / 2
        if flow(middle, u) < y:
            low = middle
        else:
            high = middle
    return (low + high) / 2


def density(y, u):
    z = back(y, u)
    return bell(z) / abs(slope(z, u))


if __name__ == "__main__":
    u = 2.0
    points = [flow(random.gauss(0, 1), u) for _ in range(200_000)]
    print("  from    to   counted   height x width")
    for k in range(-1, 8):
        a, b = 0.6 * k, 0.6 * (k + 1)
        counted = sum(a <= y < b for y in points) / len(points)
        fine = [density(a + 0.06 * (j + 0.5), u) for j in range(10)]
        print(f"{a:6.1f}{b:6.1f}{counted:10.4f}{sum(fine) * 0.06:15.4f}")
```

```text
  from    to   counted   height x width
  -0.6   0.0    0.0800         0.0800
   0.0   0.6    0.0801         0.0800
   0.6   1.2    0.0807         0.0809
   1.2   1.8    0.0830         0.0822
   1.8   2.4    0.0816         0.0819
   2.4   3.0    0.0752         0.0755
   3.0   3.6    0.0568         0.0571
   3.6   4.2    0.0295         0.0300
   4.2   4.8    0.0101         0.0100
```

**Your turn.** Do the same for u = −3, where the ruler turns back. Compare the counts with the rule used at the *one* z that the halving happens to find, and with the sum over all z that land on the place.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.


def all_back(y, u):
    """Every z between -20 and 20 that lands on y."""
    found = []
    step = 0.01
    for k in range(-2000, 2000):
        z = (k + 0.5) * step
        if (flow(z, u) - y) * (flow(z + step, u) - y) <= 0:
            found.append(z + step / 2)
    return found


u = -3.0
points = [flow(random.gauss(0, 1), u) for _ in range(200_000)]
print("\n  from    to   counted   one z only   all of them   places")
for k in range(0, 5):
    a, b = 0.4 * k, 0.4 * (k + 1)
    counted = sum(a <= y < b for y in points) / len(points)
    one = every = 0.0
    for j in range(20):
        y = a + 0.02 * (j + 0.5)
        one += density(y, u) * 0.02
        places = all_back(y, u)
        every += sum(bell(z) / abs(slope(z, u)) for z in places) * 0.02
    print(f"{a:6.1f}{b:6.1f}{counted:10.4f}{one:13.4f}{every:14.4f}{len(places):9d}")
```

```text
  from    to   counted   one z only   all of them   places
   0.0   0.4    0.0859       0.0011        0.0858        3
   0.4   0.8    0.1011       0.0003        0.1013        3
   0.8   1.2    0.1669       0.0001        0.1673        3
   1.2   1.6    0.1465       0.0000        0.1140        1
   1.6   2.0    0.0000       0.0000        0.0000        1
```

The halving finds one of the outer places, where hardly any numbers come from, and so it misses nearly everything. The sum over all places is right in the first three rows and in the last one. In the fourth it is clearly too small. There, at z′ = 1.303, the ruler turns. The stretch is 0 at this place, the density shoots up without bound, and twenty columns miss much of the area under such a spike. How one deals with heights without a bound is the subject of lesson 10.10.

</details>
