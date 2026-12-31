---
title: "Power Laws and Scaling"
description: "What it means that one quantity scales as a power of another: a fixed factor in the input gives a fixed factor in the output. You learn to find the exponent from two measurements, to tell a power law from an exponential, to scale lengths, areas and volumes, to combine power laws and run them backwards, and to see where a power law stops being true."
level: Beginner
time: 120 min
math: true
prereqs:
  - /math/exponentials-and-logarithms/exponential-and-logarithmic-equations/
next:
  - /math/exponentials-and-logarithms/log-scales/
---

## The problem

A resting mouse of 25 grams turns food into heat at a rate of about 0.21 watts. A person of 70 kilograms is 2,800 times as heavy. How much power does a resting person need?

The obvious approach is proportion: 2,800 times the mass, so 2,800 times the power. That gives $$0.21 \cdot 2{,}800 = 588$$ watts, the output of a small electric heater. It would take about 12,000 kilocalories of food a day to keep it going. The measured value is about 80 watts, which is 1,650 kilocalories a day. Proportion is wrong by a factor of 7.

For an elephant of 5,000 kilograms, 200,000 times the mouse, proportion gives 42,000 watts. The measured value is about 2,000 watts. Now proportion is wrong by a factor of 21.

So a larger animal needs more power, and less than in proportion. There is a pattern in how much less. Among mammals, from the mouse to the elephant, twice the mass goes with about 68% more resting power, wherever on that range you start. Max Kleiber found the pattern in 1932 with animals from the rat to the steer, and later measurements extended it to the mouse and to the elephant.

A function for which twice the input always gives the same factor in the output is not new. The doubling test of [lesson 3.9](/math/functions/choosing-a-function/) found it in tables and called it a power function.

**What can you compute from a rule of the form "so many times the input gives so many times the output"? How do you find its exponent from two measurements? And how do you tell it from the exponentials of this stage, which multiply as well?**

## Building the idea

### Step 1: A rule about factors

A **power law** is a relationship of the form

$$y = c \cdot x^{\,p}$$

with two constants, c and p. The input x is the base, and the exponent p is fixed. In an exponential it is the other way round: there the input is the exponent. In this lesson x, y, c and every factor k are positive, as lengths, masses and times are. Then every exponent p is allowed, and every logarithm below exists.

See what happens when the input is multiplied by a number k.

$$c \cdot (kx)^p = c \cdot k^p \cdot x^p = k^p \cdot \left(c\,x^p\right)$$

**Multiply the input by k, and the output is multiplied by $$k^p$$.** The factor $$k^p$$ depends on k and on p. It does not depend on where you start, and it does not depend on c. This one sentence is the whole lesson, and the steps below are its uses.

Kleiber's pattern is a power law with $$p = 0.75$$, and "68% more for twice the mass" is the factor $$2^{0.75} \approx 1.68$$.

| Mass multiplied by | 2 | 10 | 100 | 1,000 | 2,800 | 200,000 |
| --- | --- | --- | --- | --- | --- | --- |
| Power multiplied by | 1.68 | 5.62 | 31.6 | 178 | 385 | 9,457 |

Now the opening is two multiplications. The person: $$0.21 \cdot 385 \approx 81$$ watts. The elephant: $$0.21 \cdot 9{,}457 \approx 1{,}990$$ watts. Both agree with the measurements.

A calculator finds $$2{,}800^{0.75}$$ as $$e^{0.75 \cdot \ln 2800}$$. By hand, 0.75 is three quarters: take the square root twice and cube the result. $$\sqrt{2{,}800} \approx 52.92$$, $$\sqrt{52.92} \approx 7.275$$, and $$7.275^3 \approx 385$$.

**The notation.** Papers write a power law without its constant.

$$y \propto x^p$$

Read it "y is proportional to x to the power p", or "y scales as x to the power p". It means $$y = c\,x^p$$ for some constant c that the writer does not need. It says everything about factors and nothing about amounts.

**The exponents you will meet most.**

| p | Name in words | Twice the input gives |
| --- | --- | --- |
| 1 | proportional | twice the output |
| 2 | goes with the square | 4 times |
| 3 | goes with the cube | 8 times |
| $$\tfrac{1}{2}$$ | goes with the square root | 1.41 times |
| −1 | inversely proportional | half |
| −2 | inverse square | a quarter |
| 0 | does not depend on x | the same |

{% include figure.html name="pow-family" caption="Power laws with c = 1. All pass through the point (1, 1). An exponent above 1 bends upwards, an exponent between 0 and 1 flattens, and a negative exponent falls." %}

**A warning about the name.** Lesson 4.4 had a "power law" among the laws of logarithms, $$\ln\left(x^p\right) = p \ln x$$. It shares the name and nothing else. From here on, *power law* means the relationship $$y = c\,x^p$$, and the law of lesson 4.4 is called the rule for the logarithm of a power.

### Step 2: The exponent from two measurements

One metre of copper wire, 0.5 mm thick, has a resistance of 87.6 milliohms. One metre of wire 2.0 mm thick has 5.47 milliohms.

The diameter is 4 times as large, and the resistance is multiplied by $$\tfrac{5.47}{87.6} \approx 0.0624$$, which is close to $$\tfrac{1}{16}$$. Four times is two doublings, and $$\tfrac{1}{16}$$ is a quarter of a quarter. Each doubling gives a quarter, so $$p = -2$$.

Measurements seldom come at doubled inputs. A third wire, 1.6 mm thick, has 8.55 milliohms. From 0.5 to 1.6 the factor is 3.2. The rule of Step 1 says

$$3.2^{\,p} = \frac{8.55}{87.6} \approx 0.0976$$

The unknown is an exponent, and [lesson 4.3](/math/exponentials-and-logarithms/logarithms/) solves that: $$p = \tfrac{\ln 0.0976}{\ln 3.2} \approx \tfrac{-2.327}{1.163} \approx -2.00$$. The same exponent again.

For any two measurements $$(x_1, y_1)$$ and $$(x_2, y_2)$$ of a power law:

$$p = \frac{\ln \dfrac{y_2}{y_1}}{\ln \dfrac{x_2}{x_1}}$$

In words: the logarithm of the factor in the output, divided by the logarithm of the factor in the input. Any base will do, as long as it is the same above and below.

One measurement then gives the constant. From $$87.6 = c \cdot 0.5^{-2} = c \cdot 4$$ follows $$c = 21.9$$. With the diameter d in millimetres and the resistance R in milliohms:

$$R = \frac{21.9}{d^{\,2}}$$

Test it on the wire that was not used: $$\tfrac{21.9}{1.6^2} = \tfrac{21.9}{2.56} \approx 8.55$$. And use it: a wire of 2.5 mm has $$\tfrac{21.9}{6.25} \approx 3.50$$ milliohms.

The exponent has a reason here. The current flows through the cross-section of the wire, which is an area, and an area goes with the square of the diameter (Step 4). Twice the diameter gives four times the room, and a quarter of the resistance.

Two cautions.

- **Two points always give an exponent.** Put any two measurements into the formula and a number comes out, whether the data follow a power law or not. Only a third point tests the law. Example 3 is about what happens without one.
- **Keep the order.** If $$y_2$$ is on top in the upper fraction, $$x_2$$ is on top in the lower one.

### Step 3: Power law or exponential?

Both multiply the output by a fixed factor. They differ in what has to be done to the input.

| | You do this to x | and y is multiplied by |
| --- | --- | --- |
| Power law $$y = c\,x^p$$ | **multiply** it by k | $$k^p$$ |
| Exponential $$y = a\,b^x$$ | **add** d to it | $$b^d$$ |

{% include figure.html name="pow-ladders" caption="The same test on two families. In the power law, a fixed factor in x gives a fixed factor in y. In the exponential, a fixed step in x gives a fixed factor in y." %}

That gives a test for a table. Look for inputs with equal ratios, and for inputs with equal differences.

| x | 1 | 2 | 3 | 4 | 6 | 8 |
| --- | --- | --- | --- | --- | --- | --- |
| A | 3 | 12 | 27 | 48 | 108 | 192 |
| B | 3 | 6 | 12 | 24 | 96 | 384 |

*Table A.* The inputs 1, 2, 4, 8 double each time, and A goes 3, 12, 48, 192: times 4 each time. From 3 to 6 it also goes times 4. A fixed factor in x gives a fixed factor in A, so A is a power law, with $$2^p = 4$$ and $$p = 2$$. Along the equal steps 1, 2, 3, 4 the factors are 4, 2.25 and 1.78. Not constant: A is no exponential.

*Table B.* Along the equal steps 1, 2, 3, 4, B goes 3, 6, 12, 24: times 2 each time. From 4 to 6 is two steps, and the factor is $$4 = 2^2$$. A fixed step in x gives a fixed factor in B, so B is an exponential with $$b = 2$$. Along the doublings 1, 2, 4, 8 the factors are 2, 4 and 16. Not constant: B is no power law.

Three things follow from the difference.

**An exponential has a scale of its own, and a power law has none.** An exponential doubles in a fixed stretch of x, its doubling time ([lesson 4.1](/math/exponentials-and-logarithms/exponential-growth-and-decay/)). A power law doubles when x is multiplied by a fixed factor, $$2^{1/p}$$, and that is a different stretch of x at every size. So a power law looks the same at every scale. The step from mouse to rat and the step from horse to elephant follow one rule. Papers call such a relationship scale-free.

**The exponent of a power law does not depend on the units.** Measure the wire of Step 2 in metres, and the constant changes from 21.9 to 0.0000219, while the exponent stays −2. In an exponential, a change of unit changes the base (lesson 4.1, Step 7). An exponent of a power law is a pure number, on which people with different units agree.

**In the long run every growing exponential overtakes every power law.**

{% include figure.html name="pow-vs-exp" caption="The square and the exponential with base 2. They are equal at 2 and at 4. Between them the square is a little ahead, and after 4 the exponential leaves it behind for good." %}

The base may be close to 1 and the exponent large, and it still happens. $$x^{10}$$ is ahead of $$1.1^x$$ up to about $$x = 685$$, where both are near $$2 \times 10^{28}$$. After that the exponential is ahead for ever. "Why it works" has the reason.

### Step 4: Lengths, areas and volumes

Enlarge a shape so that every length is multiplied by k. Then, for any shape whatever:

$$\begin{aligned} &\text{every length} \times k, \\[4pt] &\text{every area} \times k^2, \\[4pt] &\text{every volume} \times k^3 \end{aligned}$$

{% include figure.html name="pow-cube" caption="Twice the side: the square holds 4 of the small squares. Twice the edge: the cube holds 8 of the small cubes, and each of its faces has 4 times the area." %}

- A map at the scale 1 to 50,000 shows 500 metres as 1 centimetre. A square centimetre of the map is $$500 \cdot 500$$ square metres of land, a quarter of a square kilometre.
- A model at the scale 1 to 10 has $$\tfrac{1}{100}$$ of the surface of the real thing and $$\tfrac{1}{1{,}000}$$ of its volume.
- A round table 1.8 metres across has $$1.5^2 = 2.25$$ times the top of one 1.2 metres across.

The most useful consequence comes from putting two of these side by side. The weight of a body goes with its volume, so with $$k^3$$. The strength of a bone, a rope or a column goes with the area of its cross-section, so with $$k^2$$. Divide the two.

$$\frac{\text{weight}}{\text{area that carries it}} \ \propto\ \frac{k^3}{k^2} = k$$

A structure that is enlarged 10 times, in the same shape and material, has to carry 10 times the load on every square centimetre. Galileo wrote this down in 1638. It is why an elephant is not an enlarged mouse but has legs like pillars, and why a bridge is not an enlarged plank.

The same division the other way round gives the surface for each unit of volume.

$$\frac{\text{surface}}{\text{volume}} \ \propto\ \frac{k^2}{k^3} = \frac{1}{k}$$

Small things have much surface for their volume. Crushed ice melts faster than a block, powder dissolves faster than a lump, and a small animal loses heat faster for each gram than a large one. That is one reason why the mouse of the opening needs more power for each gram than the elephant.

### Step 5: Combining power laws

Products, quotients and chains of power laws are power laws again, and the exponents follow the rules for powers ([lesson 1.2](/math/algebra-refresher/powers-roots-scientific-notation/)).

| If | and | then |
| --- | --- | --- |
| $$u \propto x^p$$ | $$w \propto x^q$$ | $$u \cdot w \propto x^{p+q}$$ and $$\dfrac{u}{w} \propto x^{p-q}$$ |
| $$y \propto x^p$$ | $$z \propto y^q$$ | $$z \propto x^{pq}$$ |
| $$y \propto x^p$$ | | $$x \propto y^{1/p}$$ |

Step 4 used the quotient of the first row twice. Here is the product, and then the other two rows together.

**A product.** The wind turbine of lesson 3.9 gave 8 times the power for twice the wind. In the language of this step, its exponent 3 is a sum, 1 + 2. The air that passes the blades each second is proportional to the wind speed v. The energy of motion in each kilogram of air goes with $$v^2$$. The power is the product: $$v \cdot v^2 = v^3$$.

**Removing a variable.** For bodies of one shape, the surface goes with the square of the length, $$A \propto L^2$$, and the volume with the cube, $$V \propto L^3$$. Turn the second round, which is the third row of the table: $$L \propto V^{1/3}$$. Then put it into the first. That makes a chain, from V to L to A, and by the second row its exponents are multiplied.

$$A \propto \left(V^{1/3}\right)^2 = V^{2/3}$$

The surface goes with the volume to the power two thirds. For animals of similar shape and density, the skin goes with the mass to the power $$\tfrac{2}{3}$$. If the heat lost through the skin decided how much power an animal needs, the exponent of the opening would be 0.667. Kleiber measured 0.75. The two are close, and problem 12 asks how much data it takes to tell them apart.

### Step 6: Running it backwards

So far the question was "the input is multiplied by k, what happens to the output?". The question is as often the other way round: the output should change by a factor m, so what has to happen to the input?

$$k^p = m \qquad\text{so}\qquad k = m^{1/p}$$

- **Wire.** For half the resistance, with $$p = -2$$: $$k = \left(\tfrac{1}{2}\right)^{-1/2} = \sqrt{2} \approx 1.41$$. The wire must be 41% thicker, not twice as thick.
- **Wind.** For twice the power from the same turbine, with $$p = 3$$: $$k = 2^{1/3} \approx 1.26$$. A wind that is 26% stronger is enough.
- **Mass.** For twice the resting power, with $$p = 0.75$$: $$k = 2^{1/0.75} = 2^{1.333} \approx 2.52$$. The animal has to be two and a half times as heavy.

A large exponent makes the output sensitive to the input, and the input insensitive to the output. With $$p = 3$$, a small change of the wind is a large change of the power. For the same reason a large change of the power you ask for needs only a small change of the wind.

### Step 7: Small changes

How much does the output change when the input changes by a few percent? For a small change r of the input, written as a decimal:

$$(1 + r)^p \approx 1 + p\,r$$

**One percent more input gives about p percent more output.** With $$p = 3$$:

| Input up by | 1% | 5% | 10% | 50% | 100% |
| --- | --- | --- | --- | --- | --- |
| The rule says | 3% | 15% | 30% | 150% | 300% |
| Exactly | 3.03% | 15.8% | 33.1% | 237.5% | 700% |

The rule is good for a few percent and useless for large changes. What has to be small is the product $$p\,r$$, not only r: with $$p = 10$$, an input that is 5% up gives $$1.05^{10} \approx 1.63$$, so 63% more, and the rule says 50%. Use it for small ones, and the factor $$k^p$$ of Step 1 for everything else.

Its main use is with errors of measurement.

- The edge of a cube is measured 1% too long. The volume that you compute from it is 3% too large.
- The radius of a ball is 2% off. Its surface is off by about 4%, and its volume by about 6%.
- A lamp is 1% farther away than you thought. With $$p = -2$$, it is 2% dimmer.
- The length of a pendulum is 1% too long. Its period goes with the square root of the length, so the period is 0.5% too long.

The exponent is the sensitivity of the output to the input. Economists call it the elasticity.

### Step 8: Where a power law ends

**Every measured power law has a range.** Kleiber's rule was measured on mammals between a mouse and an elephant. It promises nothing about a bacterium. The inverse-square law of a lamp gives an endless brightness at the distance 0, where the lamp has a size and the law no longer applies. A power law without its range is half a statement.

**A sum of two power laws is not a power law.** Take

$$y = 50\,x + 0.02\,x^2$$

For small x the first term is nearly all of y, and twice the input gives about twice the output. For large x the second term is nearly all of y, and twice the input gives about 4 times the output. In between, the factor for a doubling climbs from 2 to 4, and the exponent that Step 2 computes from two neighbouring points climbs from 1 to 2. There is no single p.

This gives the test that Step 2 asked for. Compute the exponent from several pairs of points. If the values agree, the data follow a power law over that range. If they drift, they do not, and the direction of the drift says which kind of term is taking over.

## Why it works

**Why the factor is the same everywhere.** It is one line, and Step 1 wrote it: $$c\,(kx)^p = k^p \cdot c\,x^p$$. The power of a product is the product of the powers, so the k comes out of the bracket with the exponent p, and what is left is the old output.

**A power law is a straight line between the logarithms.** Take the logarithm of both sides of $$y = c\,x^p$$.

$$\ln y = \ln c + p \cdot \ln x$$

Write u for $$\ln x$$ and v for $$\ln y$$. Then $$v = p\,u + \ln c$$, a line with the slope p ([lesson 1.6](/math/algebra-refresher/lines/)). Multiplying x by k adds $$\ln k$$ to u, so it adds $$p \ln k$$ to v, and that multiplies y by $$k^p$$. The formula of Step 2 is the slope of this line, rise over run:

$$p = \frac{v_2 - v_1}{u_2 - u_1} = \frac{\ln y_2 - \ln y_1}{\ln x_2 - \ln x_1}$$

Do the same with an exponential $$y = a\,b^x$$, and you get $$\ln y = \ln a + x \cdot \ln b$$: a line between $$\ln y$$ and x itself. Both families are straight lines in disguise. They differ in which of the two quantities has to be replaced by its logarithm. The next lesson draws these lines.

**Why areas go with the square and volumes with the cube.** Cover a flat shape with small squares of side s. Enlarged, each square has the side $$ks$$ and the area $$k^2 s^2$$. Every square has grown by $$k^2$$, so their sum has too, and the squares can be made so small that they fill the shape as closely as you like. Small cubes do the same for a volume, with $$k^3$$.

**Why one percent gives p percent.** Write the power with e: $$(1 + r)^p = e^{\,p \ln(1 + r)}$$. For small r, $$\ln(1 + r) \approx r$$, which is the rule $$e^x \approx 1 + x$$ of [lesson 4.2](/math/exponentials-and-logarithms/the-number-e/) read backwards. So the power is about $$e^{\,p r}$$, and if $$p\,r$$ is small too, that is by the same rule about $$1 + p\,r$$.

**Why the exponential wins in the end.** Compare what one more step of x does to each. The exponential $$b^x$$ is multiplied by b, every time. The power $$x^p$$ is multiplied by $$\left(1 + \tfrac{1}{x}\right)^p$$, which is about $$1 + \tfrac{p}{x}$$ and comes closer to 1 the larger x is. Once x is large enough for this factor to be below b, the exponential gains at every step, by a factor that approaches b. However far behind it was, it catches up.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Write the new output out, $$c\,(kx)^p$$, and pull $$k^p$$ to the front. For an area or a volume, enlarge a square or a cube in your head. For anything else, ask what the output is made of: a length, an area, a volume, or a product or quotient of these.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The moons of Jupiter

The four large moons of Jupiter, with their distance from the planet and the time for one orbit.

| Moon | Io | Europa | Ganymede | Callisto |
| --- | --- | --- | --- | --- |
| Distance in thousands of km | 421.7 | 671.1 | 1,070.4 | 1,882.7 |
| Days for one orbit | 1.769 | 3.551 | 7.155 | 16.689 |

(a) Find the exponent from Io and Callisto. (b) Test the power law on the other two moons. (c) How long would a spacecraft take for one orbit at 1,000 thousand km? (d) At which distance does an orbit take 10 days?

**Asked.** An exponent, a test of it, one value forwards and one backwards.

**Plan.** The exponent is the logarithm of the factor in the time, divided by the logarithm of the factor in the distance. For everything after that, write the law from a known point: the time is Io's time, multiplied by $$k^p$$, with k the distance as a multiple of Io's. Then no constant c is needed.

**Work.**

(a) Factor in the distance: $$\tfrac{1{,}882.7}{421.7} \approx 4.4645$$. Factor in the time: $$\tfrac{16.689}{1.769} \approx 9.4341$$.

$$p = \frac{\ln 9.4341}{\ln 4.4645} \approx \frac{2.2443}{1.4962} \approx 1.500$$

(b) With $$p = 1.5$$, a factor k in the distance gives $$k^{1.5} = k \cdot \sqrt{k}$$ in the time. Europa: $$k = \tfrac{671.1}{421.7} \approx 1.5914$$, and $$1.5914 \cdot \sqrt{1.5914} \approx 2.0076$$. The time is $$1.769 \cdot 2.0076 \approx 3.551$$ days. Measured: 3.551. Ganymede: $$k \approx 2.5383$$, and $$k^{1.5} \approx 4.0440$$. The time is $$1.769 \cdot 4.0440 \approx 7.154$$ days. Measured: 7.155.

(c) $$k = \tfrac{1{,}000}{421.7} \approx 2.3714$$, and $$k^{1.5} \approx 3.6517$$. The time is $$1.769 \cdot 3.6517 \approx 6.46$$ days.

(d) Backwards, as in Step 6. The factor in the time is $$\tfrac{10}{1.769} \approx 5.6529$$. The factor in the distance is that to the power $$\tfrac{1}{1.5} = \tfrac{2}{3}$$: $$5.6529^{2/3} \approx 3.1733$$. The distance is $$421.7 \cdot 3.1733 \approx 1{,}338$$ thousand km.

**Close.** The test in (b) used two moons that did not go into the exponent, and both agree to four figures. The answers to (c) and (d) lie where they should: 6.46 days is between Europa's and Ganymede's, as 1,000 is between their distances, and 1,338 is between Ganymede and Callisto, as 10 days is between their times.

{% include figure.html name="pow-moons" caption="The four moons lie on one curve, the power law with the exponent 1.5. The hollow point is the answer to (c)." %}

**Answer:** the exponent is 1.5. The law fits the two other moons to four figures. An orbit at 1,000 thousand km takes about 6.5 days, and an orbit of 10 days lies at about 1,338 thousand km. The exponent $$\tfrac{3}{2}$$ is the one that Kepler found for the planets in 1619: the square of the time goes with the cube of the distance (lesson 2.1, problem 9). Around another body the constant is different, and the exponent is the same.

### Example 2: A statue from a model

A sculptor's model in solid bronze is 30 cm tall. It weighs 2.4 kg, and it takes 60 millilitres of wax to coat it. The finished statue is to have the same shape, in solid bronze, and to be 1.8 m tall. Its coat of wax is to be as thin as the model's.

(a) How much will it weigh? (b) How much wax will it take? (c) By what factor does the load on each square centimetre of the ankles grow? (d) The bronze can bear 10 times the load that the ankles of the model carry on each square centimetre. How tall can a statue of this shape be?

**Asked.** Three quantities of the enlarged shape, and the size at which a limit is reached.

**Plan.** Find the factor k for the lengths. Decide for each quantity whether it is a length, an area or a volume, or a quotient of these, and use the matching power of k.

<details class="check" markdown="1">
<summary>Your move: find k, and say which power of k belongs to the weight, the wax and the load on each square centimetre. Then open.</summary>

$$k = \tfrac{180}{30} = 6$$, with both heights in centimetres.

- The weight goes with the volume of bronze: $$k^3$$.
- The wax covers the surface: $$k^2$$.
- The load on each square centimetre is the weight divided by the area of the cross-section of the ankles: $$\tfrac{k^3}{k^2} = k$$.

</details>

<details class="check" markdown="1">
<summary>Your move: work out (a), (b) and (c). Then open.</summary>

(a) $$2.4 \cdot 6^3 = 2.4 \cdot 216 = 518.4$$ kg.

(b) $$60 \cdot 6^2 = 60 \cdot 36 = 2{,}160$$ millilitres, a little over 2 litres.

(c) The factor is $$k = 6$$. The ankles carry 216 times the weight on 36 times the area.

</details>

<details class="check" markdown="1">
<summary>Your move: do (d), check and close. Then open.</summary>

(d) The load on each square centimetre goes with k. It may grow by the factor 10, so $$k = 10$$. The statue can be $$10 \cdot 30$$ cm, which is 3 metres tall.

**Check.** Do (c) from the numbers. The model's ankles carry 2.4 kg on some area a. The statue's carry 518.4 kg on $$36a$$, which is $$\tfrac{518.4}{36} = 14.4$$ kg on each a. And $$\tfrac{14.4}{2.4} = 6$$.

**Answer:** the statue weighs about 518 kg and takes about 2.2 litres of wax. Each square centimetre of its ankles carries 6 times what the model's carry, and a statue of this shape reaches the limit of the bronze at 3 metres. Six times as tall is 216 times as heavy. Proportion would have given 14.4 kg, and a plinth built for that.

</details>

### Example 3: Off the happy path. The benchmark that promised two hours

A program builds a report from the rows of a table. A developer times it with small tables.

| Rows | 100 | 200 |
| --- | --- | --- |
| Seconds | 5.2 | 10.8 |

The customer's table has 100,000 rows. How long will the report take?

**Asked.** A running time far outside the measured sizes.

**Plan.** Find the exponent from the two measurements, as in Step 2, and scale from 100 rows to 100,000.

Here is the plan. Work it before you open the solution.

<details class="check" markdown="1">
<summary>Solution</summary>

**The wrong turn.** The plan itself. Twice the rows give $$\tfrac{10.8}{5.2} \approx 2.077$$ times the time, so $$p = \tfrac{\ln 2.077}{\ln 2} \approx \tfrac{0.7309}{0.6931} \approx 1.054$$. From 100 rows to 100,000 is a factor of 1,000, and $$1{,}000^{1.054} \approx 1{,}450$$. The forecast is $$5.2 \cdot 1{,}450 \approx 7{,}500$$ seconds, about two hours. The report was started in the evening. It ran for 57 hours.

*How to notice:* two points give an exponent and cannot test it (Step 2). Before a forecast over a factor of 1,000, measure at more sizes. That costs minutes.

| Rows | 100 | 200 | 400 | 800 | 1,600 | 3,200 | 6,400 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Seconds | 5.2 | 10.8 | 23.2 | 52.8 | 131.2 | 364.8 | 1,139.2 |
| Factor from the size before | | 2.08 | 2.15 | 2.28 | 2.48 | 2.78 | 3.12 |
| Exponent from this pair | | 1.05 | 1.10 | 1.19 | 1.31 | 1.48 | 1.64 |

The factor for a doubling is not constant. It climbs, and so does the exponent. This is no power law. And the climb looks like one towards 4, the factor of an exponent 2: a term with a square may be taking over (Step 8). The table alone cannot say that it stops at 4, so test the guess.

**What it is.** Look at the time for each row, in milliseconds: divide each time by its number of rows.

| Rows | 100 | 200 | 400 | 800 | 1,600 | 3,200 | 6,400 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Milliseconds for each row | 52 | 54 | 58 | 66 | 82 | 114 | 178 |

From 100 to 200 rows it grows by 2, from 200 to 400 by 4, from 400 to 800 by 8. It grows by 2 for every 100 rows, and it would be 50 for no rows at all: the time for each row is $$50 + 0.02\,n$$ milliseconds for n rows. Multiply by n.

$$T(n) = 50\,n + 0.02\,n^2 \ \text{ milliseconds}$$

That is a sum of two power laws. One part of the work is done once for each row. Another part is done once for each pair of rows, and it hides at small sizes.

For 100,000 rows: $$50 \cdot 10^5 + 0.02 \cdot 10^{10} = 5 \times 10^6 + 2 \times 10^8 = 2.05 \times 10^8$$ milliseconds. That is 205,000 seconds, or 56.9 hours.

{% include figure.html name="pow-benchmark" caption="Seven measurements and the forecast from the first two. At 6,400 rows the forecast is already wrong by a factor of 2.7." %}

**Check.** The formula gives every row of the table: for 3,200 rows, $$160{,}000 + 204{,}800 = 364{,}800$$ milliseconds. The two terms are equal where $$50n = 0.02n^2$$, at 2,500 rows. The two measurements were made far below that, where the square term is less than 8% of the whole.

**Answer:** about 57 hours, and not 2. The forecast was wrong by a factor of 27. Each step of the first calculation was right. What was missing is the test with a third point, which would have shown in one minute that there is no single exponent to scale with. A measurement tells you about the range in which it was made.

</details>

## What people get wrong

- **"Twice as big, so twice as much."** Twice which measure? Twice the length is 4 times the area and 8 times the volume and the weight. *How to notice:* ask whether the quantity is a length, an area or a volume before you scale it.
- **"$$(2x)^3$$ is $$2x^3$$."** The factor goes into the power with the x: $$(2x)^3 = 8x^3$$. *How to notice:* try $$x = 1$$.
- **"The exponent is the factor in y divided by the factor in x."** It is the quotient of their logarithms. From 100 to 200 rows with 2.077 times the time, the quotient of the factors is 1.04 and means nothing. *How to notice:* try $$y = x^2$$ from 1 to 3. The factors are 9 and 3, their quotient is 3, and the exponent is 2.
- **"It grows exponentially."** In everyday speech that means "fast". A square and a cube grow fast and are power laws. *How to notice:* ask what multiplies the output by a fixed factor. If it is a fixed step of the input, the growth is exponential. If it is a fixed factor of the input, it is a power law.
- **"Ten percent more input gives p times ten percent more output."** Only roughly. With $$p = 3$$ it gives 33.1%, and 100% more gives 700%, not 300%. *How to notice:* compute $$1.1^3$$.
- **"With a negative exponent, twice the input takes away 200%."** Factors are multiplied. With $$p = -2$$, twice the input leaves a quarter, a loss of 75%. *How to notice:* a quantity cannot lose more than all of itself.
- **"The constant c matters for the factor."** It cancels. That is why $$y \propto x^p$$ is enough for every question of the form "how many times". *How to notice:* work one case with two different values of c.
- **"Two points have shown that it is a power law."** Two points fit a power law, an exponential and a line equally well. *How to notice:* compute the exponent from a second pair of points.
- **"The law holds outside the range where it was measured."** It may, and nothing in the measurements says so. *How to notice:* write the range next to the law.

## Your turn

Thirteen problems. In each one, say first which quantity is the input and which the output, and whether the question asks for a factor or for an amount. For a factor you do not need the constant.

### Warm-up

**1.** y is proportional to $$x^p$$. By what factor does y change? (a) x is doubled, $$p = 3$$   (b) x is tripled, $$p = 2$$   (c) x is halved, $$p = 2$$   (d) x is multiplied by 10, $$p = \tfrac{1}{2}$$   (e) x is doubled, $$p = -1$$   (f) x is tripled, $$p = -2$$   (g) x is multiplied by 4, $$p = \tfrac{3}{2}$$   (h) x is divided by 10, $$p = -2$$

<details class="check" markdown="1">
<summary>Solution</summary>

The factor is $$k^p$$ each time.

(a) $$2^3 = 8$$. (b) $$3^2 = 9$$. (c) $$\left(\tfrac{1}{2}\right)^2 = \tfrac{1}{4}$$. (d) $$10^{1/2} = \sqrt{10} \approx 3.16$$. (e) $$2^{-1} = \tfrac{1}{2}$$. (f) $$3^{-2} = \tfrac{1}{9}$$. (g) $$4^{3/2} = \left(\sqrt{4}\right)^3 = 8$$. (h) $$\left(\tfrac{1}{10}\right)^{-2} = 10^2 = 100$$.

**Check.** The direction is right in each: with a positive exponent, a larger input gives a larger output, as in (a), (b), (d) and (g). With a negative exponent it is the other way round, so the smaller input of (h) gives a larger output.

**Answer:** 8, 9, $$\tfrac{1}{4}$$, 3.16, $$\tfrac{1}{2}$$, $$\tfrac{1}{9}$$, 8 and 100.

</details>

**2.** Find the power law $$y = c\,x^p$$ through the two points. (a) $$(2, 12)$$ and $$(6, 108)$$   (b) $$(4, 10)$$ and $$(25, 4)$$   (c) $$(3, 5.2)$$ and $$(12, 41.6)$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Factor in x: 3. Factor in y: 9. $$p = \tfrac{\ln 9}{\ln 3} = 2$$. Then $$12 = c \cdot 2^2$$, so $$c = 3$$.

(b) Factor in x: 6.25. Factor in y: 0.4. $$p = \tfrac{\ln 0.4}{\ln 6.25} \approx \tfrac{-0.9163}{1.8326} = -0.5$$. Then $$10 = c \cdot 4^{-1/2} = \tfrac{c}{2}$$, so $$c = 20$$.

(c) Factor in x: 4. Factor in y: 8. $$p = \tfrac{\ln 8}{\ln 4} = \tfrac{3 \ln 2}{2 \ln 2} = 1.5$$. Then $$5.2 = c \cdot 3^{1.5} \approx c \cdot 5.196$$, so $$c \approx 1.00$$.

**Check.** Put the second point into each law. (a) $$3 \cdot 6^2 = 108$$. (b) $$\tfrac{20}{\sqrt{25}} = 4$$. (c) $$12^{1.5} = 12 \cdot \sqrt{12} \approx 41.57$$, which is 41.6 to the rounding of c.

**Answer:** (a) $$y = 3x^2$$. (b) $$y = \tfrac{20}{\sqrt{x}}$$. (c) $$y \approx x^{1.5}$$.

</details>

**3.** For each table, decide whether it is a power law, an exponential or neither. Give the exponent or the base.

| (a) x | 1 | 2 | 4 | 8 |
| --- | --- | --- | --- | --- |
| y | 5 | 20 | 80 | 320 |

| (b) x | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| y | 5 | 20 | 80 | 320 |

| (c) x | 1 | 2 | 3 | 6 |
| --- | --- | --- | --- | --- |
| y | 6 | 24 | 54 | 216 |

| (d) x | 1 | 2 | 4 | 8 |
| --- | --- | --- | --- | --- |
| y | 3 | 5 | 9 | 17 |

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The inputs double, and y is multiplied by 4 each time. A fixed factor in x gives a fixed factor in y: a power law with $$2^p = 4$$, so $$p = 2$$. With $$c = 5$$: $$y = 5x^2$$.

(b) The same outputs, and now the inputs go in equal steps of 1. A fixed step gives the factor 4: an exponential with $$b = 4$$, $$y = 5 \cdot 4^x$$. It cannot be a power law in any case: a power law with a positive exponent gives 0 for the input 0, and here it gives 5.

(c) The inputs are neither in equal steps throughout nor all doubled, so look for pairs. From 1 to 2 and from 3 to 6 the input doubles, and y goes times 4 both times. From 1 to 3 and from 2 to 6 the input triples, and y goes times 9 both times. $$4 = 2^2$$ and $$9 = 3^2$$: a power law with $$p = 2$$, $$y = 6x^2$$.

(d) The inputs double, and the factors in y are $$\tfrac{5}{3} \approx 1.67$$, $$\tfrac{9}{5} = 1.8$$ and $$\tfrac{17}{9} \approx 1.89$$. Not constant: no power law. There are no three inputs in equal steps to test for an exponential, but the slopes settle it: $$\tfrac{5 - 3}{1}$$, $$\tfrac{9 - 5}{2}$$ and $$\tfrac{17 - 9}{4}$$ are all 2. It is the line $$y = 2x + 1$$.

**Check.** (a) $$5 \cdot 8^2 = 320$$. (b) $$5 \cdot 4^3 = 320$$. (c) $$6 \cdot 6^2 = 216$$. (d) $$2 \cdot 8 + 1 = 17$$.

**Answer:** (a) a power law, $$p = 2$$. (b) an exponential, $$b = 4$$. (c) a power law, $$p = 2$$. (d) neither: a line that does not pass through the origin. The factors in (d) creep towards 2, as they do for every line far from the origin, and never get there.

</details>

**4.** A ball has the radius r, the surface S and the volume V. (a) The radius is tripled. What happens to S and to V? (b) The volume is to be doubled. By what factor must the radius grow, and what happens to the surface? (c) Write V as a power law in S, and say what happens to the volume when the surface is doubled.

<details class="check" markdown="1">
<summary>Solution</summary>

A surface goes with $$k^2$$ and a volume with $$k^3$$.

(a) $$3^2 = 9$$ times the surface and $$3^3 = 27$$ times the volume.

(b) $$k^3 = 2$$, so $$k = 2^{1/3} \approx 1.26$$. The surface is multiplied by $$k^2 = 2^{2/3} \approx 1.587$$.

(c) From $$S \propto r^2$$ follows $$r \propto S^{1/2}$$. Put it into $$V \propto r^3$$: $$V \propto \left(S^{1/2}\right)^3 = S^{3/2}$$. Twice the surface gives $$2^{3/2} \approx 2.83$$ times the volume.

**Check.** (b) and (c) fit together. In (b), the surface factor 1.587 should give the volume factor $$1.587^{1.5}$$, and $$1.587 \cdot \sqrt{1.587} \approx 1.587 \cdot 1.260 \approx 2.00$$.

**Answer:** (a) 9 times and 27 times. (b) The radius grows by 26% and the surface by 59%. (c) $$V \propto S^{3/2}$$, and twice the surface holds 2.83 times the volume. None of this used the formulas for the ball. It holds for any shape that is enlarged.

</details>

**5.** Use the rule for small changes, then compute the exact value. (a) The radius of a circle is measured 2% too large. How wrong is its area? (b) The wind is 3% stronger. How much more power does a turbine give, with $$p = 3$$? (c) You move 5% closer to a lamp. How much brighter is it, with $$p = -2$$? (d) A square is enlarged by 60% in each direction. How much larger is its area?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Rule: $$2 \cdot 2\% = 4\%$$. Exactly: $$1.02^2 = 1.0404$$, so 4.04%.

(b) Rule: $$3 \cdot 3\% = 9\%$$. Exactly: $$1.03^3 \approx 1.0927$$, so 9.27%.

(c) The distance changes by −5%. Rule: $$(-2) \cdot (-5\%) = +10\%$$. Exactly: $$0.95^{-2} = \tfrac{1}{0.9025} \approx 1.108$$, so 10.8%.

(d) Rule: $$2 \cdot 60\% = 120\%$$. Exactly: $$1.6^2 = 2.56$$, so 156%.

**Check.** The rule is close in (a), (b) and (c), where the change is 5% or less, and far off in (d). The exact value is the larger one in all four, since the rule leaves out terms that are positive here.

**Answer:** (a) 4%, exactly 4.04%. (b) 9%, exactly 9.27%. (c) 10% brighter, exactly 10.8%. (d) The rule gives 120%, the truth is 156%. A change of 60% is not small, and the rule should not be used for it.

</details>

### In the wild

**6.** For a first estimate, a dose of a medicine is scaled with the resting power of the animal, which goes with the mass to the power 0.75. The dose for a cat of 4 kg is 20 mg. (a) Estimate the dose for a dog of 32 kg, and compare it with scaling by weight. (b) The same for a horse of 500 kg. (c) How does the dose for each kilogram depend on the mass? Give it for the cat and for the horse.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The dog has 8 times the mass. $$8^{0.75} = 2^{2.25} \approx 4.76$$, so the dose is $$20 \cdot 4.76 \approx 95$$ mg. By weight it would be $$20 \cdot 8 = 160$$ mg.

(b) The horse has 125 times the mass. $$125^{0.75} = 5^{2.25} \approx 37.4$$, so the dose is $$20 \cdot 37.4 \approx 748$$ mg. By weight it would be $$20 \cdot 125 = 2{,}500$$ mg.

(c) The dose for each kilogram is the dose divided by the mass: $$\tfrac{M^{0.75}}{M} = M^{-0.25}$$. It falls with the mass. The cat gets $$\tfrac{20}{4} = 5$$ mg for each kilogram, and the horse $$\tfrac{748}{500} \approx 1.5$$ mg.

**Check.** (c) by its own power law: 125 times the mass gives $$125^{-0.25} \approx 0.299$$ times the dose for each kilogram, and $$5 \cdot 0.299 \approx 1.5$$.

**Answer:** (a) about 95 mg, against 160 mg by weight. (b) about 750 mg, against 2,500 mg. (c) The dose for each kilogram goes with $$M^{-0.25}$$: 5 mg for the cat and 1.5 mg for the horse. Scaling by weight would give the horse more than three times the right dose. It is the mistake of the opening, with a patient.

</details>

**7.** The engine power that a ship needs goes with the cube of its speed. A ferry needs 2,400 kW at 14 knots. (a) How much at 18 knots? (b) How much at 11 knots? (c) The fuel for one crossing goes with the power multiplied by the time of the crossing. How does it depend on the speed, and what does the ferry save at 11 knots? What does that cost in time? (d) At which speed does it need twice the power of 14 knots?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$k = \tfrac{18}{14} \approx 1.286$$, and $$k^3 \approx 2.125$$. The power is $$2{,}400 \cdot 2.125 \approx 5{,}100$$ kW.

(b) $$k = \tfrac{11}{14} \approx 0.786$$, and $$k^3 \approx 0.485$$. The power is $$2{,}400 \cdot 0.485 \approx 1{,}164$$ kW.

(c) The time for a fixed distance goes with $$v^{-1}$$. So the fuel goes with $$v^3 \cdot v^{-1} = v^2$$. At 11 knots that is $$0.786^2 \approx 0.617$$ of the fuel at 14 knots, a saving of 38%. The crossing takes $$\tfrac{14}{11} \approx 1.27$$ times as long, 27% more.

(d) $$k^3 = 2$$, so $$k = 2^{1/3} \approx 1.26$$, and the speed is $$14 \cdot 1.26 \approx 17.6$$ knots.

**Check.** (a) and (d) agree: 17.6 knots need twice the power, and 18 knots need a little more than twice, 2.125 times.

**Answer:** (a) about 5,100 kW. (b) about 1,160 kW. (c) The fuel for a crossing goes with the square of the speed. At 11 knots the ferry burns 38% less and takes 27% longer. (d) At 17.6 knots. A quarter more speed costs twice the power, which is why shipping lines slow down when fuel is dear.

</details>

**8.** Orbits around the Earth follow a power law with the same exponent 1.5 as the moons of Jupiter. The space station circles 6,780 km from the centre of the Earth, and one orbit takes 92.7 minutes. (a) A satellite is to stay above one place, so its orbit must take 1,436 minutes, one turn of the Earth. How far from the centre of the Earth must it be? (b) The Moon is 384,400 km away. Predict the time for its orbit in days. (c) The measured time is 27.3 days. How far off is the prediction? (d) Why can the law of Example 1 not be used with its numbers?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Backwards. The factor in the time is $$\tfrac{1{,}436}{92.7} \approx 15.49$$. The factor in the distance is that to the power $$\tfrac{1}{1.5} = \tfrac{2}{3}$$: $$15.49^{2/3} \approx 6.214$$. The distance is $$6{,}780 \cdot 6.214 \approx 42{,}130$$ km.

(b) Forwards. $$k = \tfrac{384{,}400}{6{,}780} \approx 56.70$$, and $$k^{1.5} = 56.70 \cdot \sqrt{56.70} \approx 426.9$$. The time is $$92.7 \cdot 426.9 \approx 39{,}570$$ minutes. Divide by 1,440 minutes in a day: 27.5 days.

(c) $$\tfrac{27.5}{27.3} \approx 1.007$$. The prediction is 0.7% too long.

(d) The exponent is the same, and the constant is not. It depends on the mass of the body in the middle. Io's numbers belong to Jupiter. For the Earth, the space station gives the known point.

**Check.** (a) Put the answer in forwards: $$6.214^{1.5} = 6.214 \cdot \sqrt{6.214} \approx 15.49$$, the factor in the time. The distance agrees with the height at which such satellites are placed, about 35,800 km above the ground, since the Earth's radius is about 6,370 km.

**Answer:** (a) about 42,130 km from the centre. (b) 27.5 days. (c) 0.7% off, from a station that orbits in an hour and a half to the Moon, a factor of 57 in distance. (d) The constant belongs to the body in the middle.

</details>

**9.** Find the mistake. A shop sells screens of the same shape and puts up a sign.

> Our 55-inch screen: 37.5% more picture than a 40-inch screen.

The sizes are diagonals.

<details class="check" markdown="1">
<summary>Solution</summary>

The arithmetic on the sign is right for the diagonal: $$\tfrac{55}{40} = 1.375$$. But a diagonal is a length, and the picture is an area. For screens of one shape, the area goes with the square of any length: $$1.375^2 \approx 1.891$$.

**Check.** A screen in the common shape 16 to 9 with a diagonal of 40 inches is 34.9 inches wide and 19.6 high, which is 684 square inches. With 55 inches it is 47.9 by 27.0, which is 1,293 square inches. $$\tfrac{1{,}293}{684} \approx 1.89$$.

**Answer:** the screen has 89% more picture, not 37.5%. The sign scaled an area as if it were a length. Here the mistake is to the shop's disadvantage.

</details>

**10.** Two measurements are known: $$(2, 12)$$ and $$(4, 48)$$. (a) Find the power law through them. (b) Find the exponential $$y = a\,b^x$$ through them. (c) Find the line through them. (d) What does each predict for $$x = 8$$? (e) Which family is right?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Twice the input gives 4 times the output: $$p = 2$$, and $$12 = c \cdot 4$$ gives $$c = 3$$. $$y = 3x^2$$.

(b) A step of 2 in the input gives the factor 4: $$b^2 = 4$$, so $$b = 2$$. Then $$12 = a \cdot 2^2$$ gives $$a = 3$$. $$y = 3 \cdot 2^x$$.

(c) Slope $$\tfrac{48 - 12}{4 - 2} = 18$$. Through $$(2, 12)$$: $$y = 18x - 24$$.

(d) The power law: $$3 \cdot 64 = 192$$. The exponential: $$3 \cdot 256 = 768$$. The line: $$144 - 24 = 120$$.

(e) It cannot be decided. All three pass through both points, and they differ by a factor of more than 6 at $$x = 8$$. One more measurement decides, at an input where the three differ: at $$x = 8$$, or at $$x = 6$$, where they give 108, 192 and 84.

**Check.** Each formula at $$x = 4$$: $$3 \cdot 16 = 48$$, $$3 \cdot 16 = 48$$ and $$72 - 24 = 48$$.

**Answer:** $$y = 3x^2$$, $$y = 3 \cdot 2^x$$ and $$y = 18x - 24$$ all fit. They predict 192, 768 and 120. It cannot be decided from two points which is right. Two points have room for two constants, and each of these families has two.

</details>

**11.** Two rough rules for mammals: the heart rate goes with the mass to the power $$-\tfrac{1}{4}$$, and the length of life with the mass to the power $$+\tfrac{1}{4}$$. A mouse of 25 g has about 600 heartbeats a minute and lives about 2.5 years. (a) Estimate the heart rate of an elephant of 5,000 kg. (b) Estimate how long it lives. (c) How does the number of heartbeats in a life depend on the mass? Estimate it.

<details class="check" markdown="1">
<summary>Solution</summary>

The elephant has 200,000 times the mass. $$200{,}000^{1/4}$$ is the square root of the square root: $$\sqrt{200{,}000} \approx 447.2$$ and $$\sqrt{447.2} \approx 21.15$$.

(a) The heart rate is divided by 21.15: $$\tfrac{600}{21.15} \approx 28$$ beats a minute.

(b) The life is multiplied by 21.15: $$2.5 \cdot 21.15 \approx 53$$ years.

(c) The number of beats is the rate multiplied by the time: $$M^{-1/4} \cdot M^{1/4} = M^0$$. It does not depend on the mass. For the mouse: a year has 525,600 minutes, so $$600 \cdot 525{,}600 \cdot 2.5 \approx 7.9 \times 10^8$$ beats.

**Check.** The elephant from its own numbers: $$28.4 \cdot 525{,}600 \cdot 52.9 \approx 7.9 \times 10^8$$. The same, as it has to be.

**Answer:** (a) about 28 beats a minute. (b) about 53 years. (c) The two exponents cancel, and the number of heartbeats in a life does not depend on the size of the animal: about 800 million by these rules. Both rules are rough, so the result is a rule of thumb. That a mouse and an elephant come out within the same order of magnitude at all is what the two power laws say together.

</details>

### Stretch

**12.** Step 5 gave two candidates for the exponent of the opening: $$\tfrac{2}{3}$$, if the skin decides, and $$\tfrac{3}{4}$$, which Kleiber measured. Start from the mouse: 25 g and 0.21 W. (a) What does each exponent predict for the person, 2,800 times as heavy, and for the elephant, 200,000 times? (b) For which ratio of masses do the two predictions differ by a factor of 2? (c) Measurements of single animals scatter by about 30% around any such rule. Which ratio of masses is needed before the two predictions differ by more than that?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) With $$\tfrac{2}{3}$$: $$2{,}800^{2/3} \approx 198.7$$, so $$0.21 \cdot 198.7 \approx 41.7$$ W for the person. $$200{,}000^{2/3} \approx 3{,}420$$, so $$0.21 \cdot 3{,}420 \approx 718$$ W for the elephant. With $$\tfrac{3}{4}$$, from Step 1: 81 W and 1,990 W.

(b) The quotient of the two predictions for a ratio k of the masses is itself a power law.

$$\frac{k^{3/4}}{k^{2/3}} = k^{\,3/4 - 2/3} = k^{1/12}$$

It is 2 when $$k = 2^{12} = 4{,}096$$.

(c) $$k^{1/12} > 1.3$$ means $$k > 1.3^{12} \approx 23.3$$.

**Check.** (a) against (b): for the elephant, $$\tfrac{1{,}990}{718} \approx 2.77$$, and $$200{,}000^{1/12} \approx 2.77$$. For the person, $$\tfrac{81}{41.7} \approx 1.94$$, and $$2{,}800^{1/12} \approx 1.94$$: just under 2, as 2,800 is under 4,096.

**Answer:** (a) 41.7 W against 81 W for the person, 718 W against 1,990 W for the elephant. (b) A ratio of 4,096 in the masses. (c) A ratio of more than 23, such as from a cat of 4 kg to a sheep of 94 kg. Two exponents that differ by $$\tfrac{1}{12}$$ can only be told apart over a wide range, because their quotient grows with the twelfth root of the range. A few animals of similar size cannot decide between them, however carefully each of them is measured. It takes a wide range, or so many animals that the scatter averages out.

</details>

**13.** (a) Show that $$a^{\log_b n} = n^{\log_b a}$$ for positive a, b and n, with $$b \ne 1$$. (b) Check it with $$3^{\log_2 5}$$ and $$5^{\log_2 3}$$. (c) The graphs of $$x^{10}$$ and $$2^x$$ cross at about $$x = 1.08$$, and once more further out. Find the second crossing to two figures. Which of the two is larger at $$x = 30$$, and at $$x = 100$$?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Take the logarithm to base b of each side, with the rule for the logarithm of a power. The left side gives $$\log_b n \cdot \log_b a$$. The right side gives $$\log_b a \cdot \log_b n$$. These are equal, and the logarithm is one-to-one, so the two sides are equal.

(b) $$\log_2 5 \approx 2.32193$$ and $$\log_2 3 \approx 1.58496$$. With $$\ln 3 \approx 1.09861$$ and $$\ln 5 \approx 1.60944$$: $$3^{2.32193} = e^{2.32193 \cdot 1.09861} = e^{2.5509} \approx 12.82$$, and $$5^{1.58496} = e^{1.58496 \cdot 1.60944} = e^{2.5509} \approx 12.82$$.

(c) $$x^{10} = 2^x$$. Take the logarithm to base 2: $$10 \log_2 x = x$$. The unknown stands inside a logarithm and outside it, so this is an equation of Step 8 of the last lesson. A bracket from 50 to 70 and halving, as there, will find it. Here is a shorter way: put an estimate into the left side and take the result as the next estimate. It works at this crossing because the left side hardly reacts to x. Near 58, a change of 1 in x moves $$10 \log_2 x$$ by only about 0.25, so each round leaves about a quarter of the error. Near the other crossing it moves by about 13, and there the estimates run away.

| x | 50 | 56.44 | 58.19 | 58.63 | 58.73 | 58.76 |
| --- | --- | --- | --- | --- | --- | --- |
| $$10 \log_2 x$$ | 56.44 | 58.19 | 58.63 | 58.73 | 58.76 | 58.77 |

The crossing is at about 59. At $$x = 30$$: $$30^{10} \approx 5.9 \times 10^{14}$$ and $$2^{30} \approx 1.1 \times 10^9$$. The power is larger. At $$x = 100$$: $$100^{10} = 10^{20}$$ and $$2^{100} \approx 1.3 \times 10^{30}$$. The exponential is larger.

**Check.** At the crossing both sides should agree: $$2^{58.77} = 10^{58.77 \cdot 0.30103} \approx 10^{17.69}$$, and $$58.77^{10} = 10^{10 \cdot \log_{10} 58.77} = 10^{10 \cdot 1.7692} \approx 10^{17.69}$$.

**Answer:** (a) Both sides have the same logarithm. (b) Both are about 12.82. (c) The second crossing is at about 59. Between the crossings the power is ahead, by a factor of half a million at $$x = 30$$. After 59 the exponential is ahead for good, by a factor of ten billion at $$x = 100$$.

</details>

## In a paper

Multiplying two tables of numbers with n rows and n columns each, two matrices, takes about $$2n^3$$ operations by the method that everyone learns. For a long time it was believed that this could not be improved. In 1969 Volker Strassen showed in three pages that it can ("Gaussian Elimination is Not Optimal", Numerische Mathematik, 1969). The paper begins:

> Below we will give an algorithm which computes the coefficients of the product of two square matrices A and B of order n from the coefficients of A and B with less than $$4.7 \cdot n^{\log 7}$$ arithmetical operations (all logarithms in this paper are for base 2, thus $$\log 7 \approx 2.8$$; the usual method requires approximately $$2n^3$$ arithmetical operations).

And later, for sizes that are powers of 2:

> Thus one may multiply two matrices of order $$2^k$$ with $$7^k$$ number multiplications and less than $$6 \cdot 7^k$$ additions and subtractions.

Read it with this lesson.

- **"$$2n^3$$"** and **"$$4.7 \cdot n^{\log 7}$$"** are two power laws in n, with the exponents 3 and $$\log_2 7 \approx 2.807$$. The whole paper is about replacing one exponent by a smaller one.
- **"all logarithms in this paper are for base 2"** is the kind of sentence that lesson 4.3 told you to look for. Without it, $$\log 7$$ could be 0.845 or 1.946.
- **"order $$2^k$$ with $$7^k$$ number multiplications"** is the same power law seen from the side of the doublings. Each doubling of the order multiplies the work by 7. With $$n = 2^k$$, so $$k = \log_2 n$$, problem 13 turns $$7^{\log_2 n}$$ into $$n^{\log_2 7}$$.

<details class="check" markdown="1">
<summary>Work it: (a) The order n is doubled. By what factor does the work grow for the usual method, and by what factor for Strassen's? (b) From which n on does Strassen's count stay below the usual one? (c) By what factor is it smaller for n = 1,000, and for n = 1,000,000? Then open.</summary>

(a) The usual method: $$2^3 = 8$$. Strassen's: $$2^{\log_2 7} = 7$$. The constants 2 and 4.7 play no part in this.

(b) Set the two counts equal and divide by $$n^{2.807}$$ and by 2.

$$4.7\,n^{2.807} = 2\,n^3 \qquad\text{so}\qquad n^{\,3 - 2.807} = n^{0.193} = 2.35$$

Run it backwards, as in Step 6: $$n = 2.35^{1/0.193}$$. With $$\ln 2.35 \approx 0.8544$$ this is $$e^{0.8544/0.193} \approx e^{4.43} \approx 84$$. The exact exponent 0.19265 gives 84.4. So Strassen's count is the smaller one from $$n = 85$$ on.

(c) The quotient of the counts is $$\tfrac{2}{4.7} \cdot n^{0.193}$$. For 1,000: $$0.4255 \cdot 1{,}000^{0.19265} \approx 0.4255 \cdot 3.784 \approx 1.6$$. For 1,000,000: $$0.4255 \cdot 14.32 \approx 6.1$$.

The smaller exponent wins in the end, as it must: the quotient is a power law with a positive exponent, so it grows without limit. But the exponent of the quotient is only 0.193, and a small exponent means slow growth. A matrix a thousand times as large in each direction makes the advantage less than four times as great. Which of two power laws is ahead at the sizes you have is decided by the constants as much as by the exponents.

</details>

## In code

Optional. Nothing later depends on it.

The test of Step 8 as a program: the exponent from every pair of neighbouring points.

```python
import math


def exponent(x1, y1, x2, y2):
    """The exponent of the power law through two points."""
    return math.log(y2 / y1) / math.log(x2 / x1)


def local_exponents(points):
    """The exponent from each pair of neighbouring points."""
    pairs = zip(points, points[1:])
    return [round(exponent(x1, y1, x2, y2), 2) for (x1, y1), (x2, y2) in pairs]


MOONS = [(421.7, 1.769), (671.1, 3.551), (1070.4, 7.155), (1882.7, 16.689)]
REPORT = [(100, 5.2), (200, 10.8), (400, 23.2), (800, 52.8),
          (1600, 131.2), (3200, 364.8), (6400, 1139.2)]
DOUBLING = [(1, 6), (2, 12), (3, 24), (4, 48), (5, 96)]


if __name__ == "__main__":
    print(local_exponents(MOONS))
    print(local_exponents(REPORT))
    print(local_exponents(DOUBLING))
```

```text
[1.5, 1.5, 1.5]
[1.05, 1.1, 1.19, 1.31, 1.48, 1.64]
[1.0, 1.71, 2.41, 3.11]
```

The moons give the same exponent from every pair: a power law. The report of Example 3 drifts from 1 towards 2: a sum of two power laws. The last table is the exponential $$3 \cdot 2^x$$. Read as a power law, its exponent climbs without end. That is the long run of Step 3 in numbers: an exponential behaves like a power law whose exponent keeps growing.

**Task.** Write `is_power_law(points, tolerance=0.02)`, which says whether all the local exponents agree to within the tolerance, and `scaled(y1, k, p)` for the output after the input is multiplied by k. Use them on the three tables, on part (c) of Example 1 and on the statue of Example 2.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def is_power_law(points, tolerance=0.02):
    """True if all local exponents agree to within the tolerance."""
    found = local_exponents(points)
    return max(found) - min(found) <= tolerance


def scaled(y1, k, p):
    """The output after the input is multiplied by k."""
    return y1 * k**p


if __name__ == "__main__":
    print(is_power_law(MOONS), is_power_law(REPORT), is_power_law(DOUBLING))
    print(round(scaled(1.769, 1000 / 421.7, 1.5), 2))
    print(round(scaled(2.4, 6, 3), 1), round(scaled(60, 6, 2)))
```

```text
True False False
6.46
518.4 2160
```

`scaled` needs no constant c. It starts from a known output and multiplies by $$k^p$$, as Example 1 did by hand. The tolerance is a choice. Real measurements scatter, and with too small a tolerance no measured table would ever pass.

</details>
