---
title: "Integrating Rational Functions"
description: "A freight train climbs with full power towards a speed that it never reaches. How long each metre per second takes is a fraction of two polynomials, and the total is the area under it. You learn to ask the places where the bottom is zero, one after the other, and each answers with a logarithm of distances or with an angle. With that you can integrate every fraction of polynomials there is. Then you time a reaction, brake a parachute, catch a computer that adds strips across a wall, and check the table behind the best-known equation of biochemistry."
level: Intermediate
time: 4 h
math: true
prereqs:
  - /math/advanced-algebra/partial-fractions/
  - /math/integral-calculus/trigonometric-integrals-and-substitutions/
  - /math/integral-calculus/substitution/
  - /math/functions/rational-functions/
next:
  - /math/integral-calculus/numerical-integration/
---

## The problem

A freight train of 1,000 tonnes climbs a long grade. Its locomotive gives 3,000 kilowatts at the wheels. The slope and the friction of the wheels pull back with 100 kilonewtons, at every speed. (The air is left out for now.)

Power is force times speed. So the faster the train runs, the less the locomotive can pull: 300 kilonewtons at 10 metres per second, 150 at 20, and 100 at 30. At 30 metres per second the pull is just as large as what pulls back. That is the top speed on this grade, 108 kilometres an hour.

After a slow stretch the train enters the grade with 10 metres per second. The dispatcher sees it reach 20 after 108 seconds. "Ten more," she says, "so in another 108 seconds it is at full speed and off my line." A quarter of an hour later the train is still on her line, and still not at full speed.

What is wrong with her sum? The force that is left over makes the train faster. Divided by the mass, at the speed v it is

$$\frac{3000/v - 100}{1000} = \frac{30 - v}{10\,v}$$

metres per second in each second. To gain one small step dv more, the train needs the time dv divided by that. So the time from 10 to some speed is an area:

$$T = \int_{10} \frac{10\,v}{30 - v}\,dv$$

The height under which this area lies is the price of one more metre per second. At v = 10 it is 5 seconds. At 20 it is 20 seconds. At 29 it is 290.

{% include figure.html name="rf-train" caption="The speed of the train. Each dot halves the gap to the top speed. The time from one dot to the next does not get shorter, so the train never arrives." %}

The function is a fraction of two polynomials, a **rational function**. The substitution u = 30 − v would manage this one. But add the air, and the bottom gets a v³. Mix two chemicals, warm a satellite in the sun, or connect a filter, and other fractions appear, with two, three or four factors below. You could look for a new trick each time. This lesson does something better. It asks the places where the bottom is zero. Lesson 3.7 called them **poles**. For the train there is one, at v = 30. It turns out that the poles know everything.

## Building the idea

### Step 1: What a pole has to say

The simplest fraction with a pole is $$\tfrac{1}{x - p}$$. By [lesson 10.4](/math/integral-calculus/antiderivatives/) its antiderivative is $$\ln\lvert x - p\rvert$$. Put in two limits:

$$\int_a^b \frac{dx}{x - p} = \ln\frac{\lvert b - p\rvert}{\lvert a - p\rvert}$$

Now read this as a sentence. $$\lvert a - p\rvert$$ is the distance from the pole at the start, and $$\lvert b - p\rvert$$ the distance at the end. So *the area is the logarithm of the ratio of the two distances*. Nothing else counts. If you walk from 1 to 2 metres away from the pole, the area is ln 2 = 0.693. From 10 to 20 metres it is ln 2 again, and from one millimetre to two as well.

{% include figure.html name="rf-ratio" caption="Two areas beside the pole at 0, from 1 to 2 and from 4 to 8. The second is four times as wide and a quarter as high. Both are ln 2." %}

Walking away counts plus, coming closer counts minus. A number A on top multiplies the report. Lesson 5.11 called this number the **strength** of the pole.

For the train the bottom is 30 − v and not v − 30. That turns the sign, so here coming closer counts plus. In the report of the pole, every halving of the gap to 30 has the same price. (Step 2 adds a second part, which makes the first halvings cheaper.) From 20 to 25, from 25 to 27.5, from 27.5 to 28.75: the gap is halved each time. To arrive, it would have to be halved endlessly often.

### Step 2: Is the top as heavy as the bottom? Divide first

The pole does not say everything about the train. Far away from it, a report of the kind A/(30 − v) fades. The price $$\tfrac{v}{30 - v}$$ does not fade. For a very large v it goes to −1. So there is a part that belongs to no pole, and you get it by dividing. Write the top as v = 30 − (30 − v):

$$\frac{v}{30 - v} = \frac{30}{30 - v} - 1$$

A pole of strength 30, and a constant. Now each part is easy. From 10 to v:

$$T = 10\left[30\,\ln\frac{20}{30 - v} - (v - 10)\right]$$

| v | gap | T in seconds |
| --- | --- | --- |
| 15 | 15 | 36 |
| 20 | 10 | 108 |
| 25 | 5 | 266 |
| 29 | 1 | 709 |
| 29.9 | 0.1 | 1,390 |

The dispatcher's 108 seconds are right. But the next five metres per second take 158, and the last tenth before 30 cannot be had for any number of seconds.

How far does the train get in this time? In the time dt it goes v dt. So one more v belongs on top, and the fraction is top-heavy by one degree more. Divide again. From v² = 900 − (30 − v)(30 + v):

$$\begin{aligned} & \int_{10}^{29}\frac{10\,v^2}{30 - v}\,dv \\[4pt] &\quad = 10\int_{10}^{29}\left(\frac{900}{30 - v} - 30 - v\right)dv \\[4pt] &\quad = 10\,\bigl(900\ln 20 - 570 - 370.5\bigr) \\[4pt] &\quad = 17{,}557 \text{ metres} \end{aligned}$$

A grade that is 17.6 kilometres long is rare. In practice nobody will ever see this train at 29 metres per second here.

*The rule:* if the degree of the top is not smaller than the degree of the bottom, divide first ([lesson 5.11](/math/advanced-algebra/partial-fractions/), Step 4). The polynomial that comes out is integrated power by power. The rest belongs to the poles.

### Step 3: Never walk across a pole

Somebody puts v = 35 into the formula for T. The gap is 30 − 35 = −5, and with the absolute value the logarithm has no complaint:

$$10\,\bigl(30\,\ln\tfrac{20}{5} - 25\bigr) = 166 \text{ seconds}$$

A positive number, and it even looks sensible. But the train would be at 35 before it is at 25, and it can never be faster than 30.

{% include figure.html name="rf-cross" caption="The formula for T on both sides of the pole. The left branch climbs beyond every bound. The right branch comes back down from there. No path leads from one to the other." %}

The formula consists of two branches that do not belong together. Lesson 10.4 said so for $$\ln\lvert x\rvert$$. On each side the function has an antiderivative, but the bracket "value at the end minus value at the start" is only good on *one* side. So the first question about a rational function is never "how do I integrate it?". It is: **where is the bottom zero, and is one of these places in my stretch?** If yes, stop. There is no such area. (Cancel first what top and bottom have in common. A zero that disappears in this way is only a hole, lesson 3.7, and one missing point takes nothing from an area: $$\tfrac{x^2 - 4}{x - 2}$$ from 0 to 3 is the area under x + 2, which is 10.5. And whether a pole at the very *end* of a stretch can be saved is the subject of lesson 10.10.)

The other side alone is fine. A train that enters the grade with 35 slows down. From 35 to 31 the distance to the pole goes from 5 to 1, and T = 10(30 ln 5 + 4) = 523 seconds.

### Step 4: Several poles speak one after the other

Lesson 5.11 split fractions into pieces, one for each pole, and promised that this would be useful for integrating. Here is its first example:

$$\frac{5x - 4}{(x - 2)(x + 1)} = \frac{2}{x - 2} + \frac{3}{x + 1}$$

An area of a sum is a sum of areas. So ask each pole separately and add. From 3 to 5:

| pole | strength | distance | report |
| --- | --- | --- | --- |
| 2 | 2 | 1 to 3 | 2 ln 3 = 2.197 |
| −1 | 3 | 4 to 6 | 3 ln 1.5 = 1.216 |

Together 3.414. (The function falls from 2.75 to 1.17 over a width of 2, so the area must lie between 2.3 and 5.5 ✓.)

{% include figure.html name="rf-reports" caption="The area under the fraction from 3 to 5 is made of two layers. Each layer belongs to one pole." %}

Such a table is all you need for poles that occur once. You get the strengths with the cover-up rule: cover the factor of the pole, and put the pole into what is left.

Two things can be read off the strengths before you calculate. *Far out* the function looks like (sum of the strengths)/x. If the sum is 0, the reports cancel far out, and the area stops growing. And if two strengths are opposite, the result is the logarithm of one single quotient. For a share x between 0 and 1

$$\begin{aligned} \int\frac{dx}{x(1 - x)} &= \int\left(\frac1x + \frac{1}{1 - x}\right)dx \\[4pt] &= \ln\frac{x}{1 - x} + C \end{aligned}$$

x/(1 − x) is the odds: a share of 0.9 has the odds 9 to 1. Whatever spreads by contact between those who have it and those who do not runs evenly on this scale. Lesson 10.15 builds on that.

### Step 5: A pole that occurs twice

If (x − p)² stands below, the pole gets two pieces (lesson 5.11, Step 5). The one with the square is a plain power:

$$\int\frac{dx}{(x - p)^2} = -\frac{1}{x - p} + C$$

No logarithm. Here the distances themselves count and not their ratio: to the right of the pole the area is one over the distance at the start minus one over the distance at the end. (To the left it is the other way round. There you come closer, and the function is positive all the same: with the pole at 2, the area from −4 to −1 is ⅓ − ⅙.) Example, from 2 to 4:

$$\begin{aligned} & \int_2^4\frac{3x + 1}{(x - 1)^2}\,dx \\[4pt] &\quad = \int_2^4\left(\frac{3}{x - 1} + \frac{4}{(x - 1)^2}\right)dx \\[4pt] &\quad = 3\ln\tfrac31 + 4\left(\tfrac11 - \tfrac13\right) = 5.963 \end{aligned}$$

Where do double poles come from? Think of two single ones that have run into each other. Put poles at 1 and at 0.9 under a 1. The strengths are 10 and −10, large and opposite, and from 2 to 4

$$10\left(\ln\frac31 - \ln\frac{3.1}{1.1}\right) = 0.625$$

With 1 and 0.99 it is 0.662. With a double pole at 1 it is 1 − ⅓ = 0.667. Nothing jumps. But look at what you subtract: two nearly equal logarithms, multiplied by a large number. When two poles are almost at the same place, the formula with the logarithms loses digits, and the one with the double pole is the better approximation.

### Step 6: A pole beside the road

x² − 4x + 13 has no zero. Nowhere does 1/(x² − 4x + 13) run away. It only has a hump, highest at x = 2. No pole, so nobody to ask?

There is somebody. She does not stand *on* the road. Complete the square: x² − 4x + 13 = (x − 2)² + 3². By Pythagoras this is the square of a distance, from the point x on the road to a point that is level with x = 2 and 3 metres to the side. Call the place (a, b) and the distance r:

$$(x - a)^2 + b^2 = r^2$$

{% include figure.html name="rf-watcher" caption="Somebody stands beside the road and watches you pass. She notices two things: how your distance changes, and how far she has to turn her head." %}

She stands there and watches you walk along the road. She notices two things. Your *distance* changes, and she has to *turn her head*. These two are the two integrals that are needed:

$$\begin{aligned} & \int\frac{x - a}{(x - a)^2 + b^2}\,dx \\[4pt] &\quad = \ln\frac{\text{distance at the end}}{\text{distance at the start}} \\[8pt] & \int\frac{b}{(x - a)^2 + b^2}\,dx \\[4pt] &\quad = \text{angle turned} \end{aligned}$$

The angle is measured in radians. (Why this is so stands in the next section.) As antiderivatives they are ln r and arctan((x − a)/b).

Every fraction over this bottom is a mixture of the two. Take

$$\int_2^6\frac{3x + 5}{x^2 - 4x + 13}\,dx$$

Write the top with x − 2: 3x + 5 = 3(x − 2) + 11. The first part is 3 times the distance integral. The second is 11/3 times the angle integral, because that one wants a 3 on top. Now walk. At x = 2 you are right in front of her, 3 metres away. At x = 6 you are 4 metres further, and the distance is 5. The angle has the tangent 4/3, so it is 0.9273.

$$\begin{aligned} 3\ln\tfrac53 + \tfrac{11}{3} \cdot 0.9273 &= 1.5325 + 3.4001 \\[4pt] &= 4.933 \end{aligned}$$

{% include viz.html type="function-plot" family="roadside" caption="Move the watcher and the two ends of the walk. The shaded area under the road is the integral. For the kind 'angle' it equals the angle between the two lines of sight, for the kind 'distance' the logarithm of the ratio of their lengths. Then bring her down to the road and see what is left of the angle." %}

If she steps onto the road, b = 0, the angle is 0 as long as you stay on one side of her. Only the distance is left. That is Step 1. So a pole on the road is not a different thing. It is a watcher who never has to turn her head.

### Step 7: One rule for all poles

If [Stage 7](/math/complex-numbers/) is still fresh, look at this once more. x² − 4x + 13 does have zeros: 2 + 3i and 2 − 3i. That is exactly the place of the watcher, and its mirror image on the other side of the road. x − p is the arrow from the pole p to you. The logarithm of an arrow has two parts, the logarithm of its length and its angle (lesson 7.11). So

$$\int_a^b\frac{dx}{x - p} = \ln\frac{b - p}{a - p}$$

holds for every pole, on the road or beside it. The real part is the change of distance, the imaginary part is the angle. All pieces of lesson 5.11 are one piece. You do not need this for calculating by hand. The program at the end needs nothing else.

### Step 8: Beside the road, and twice

One case is left, ((x − a)² + b²)². It is rare, and it needs no new idea. Put the watcher at 0, take x = b tan θ from [lesson 10.7](/math/integral-calculus/trigonometric-integrals-and-substitutions/), and the square of a cosine is left:

$$\begin{aligned} & \int\frac{dx}{(x^2 + b^2)^2} \\[4pt] &\quad = \frac{1}{2b^3}\left(\arctan\frac xb + \frac{b\,x}{x^2 + b^2}\right) + C \end{aligned}$$

An angle and a rational function. That was the half with a number on top. The half with x − a on top is easier, because x − a is half the derivative of the quadratic inside: it gives $$-\tfrac{1}{2\,((x - a)^2 + b^2)}$$. For higher powers the same steps are repeated.

### Step 9: The list is complete

Lesson 5.11 proved that every fraction of polynomials splits into such pieces. Every piece now has an integral. So this is the whole list:

| Piece | What it gives |
| --- | --- |
| a polynomial | powers |
| $$\dfrac{A}{x - p}$$ | A · ln of the ratio of distances |
| $$\dfrac{A}{(x - p)^m}$$ | $$-\dfrac{A}{(m - 1)(x - p)^{m-1}}$$ |
| $$\dfrac{x - a}{(x - a)^2 + b^2}$$ | ln of the ratio of distances |
| $$\dfrac{1}{(x - a)^2 + b^2}$$ | the angle, divided by b |
| the last two with a power of the bottom | a rational function; for the second also the angle (Step 8) |

That is rare in this stage. For roots, for waves and for $$e^{-x^2}$$ there are integrals without a formula. For rational functions there are none. *Every* one of them can be integrated, and nothing but powers, logarithms and angles ever comes out.

The price is that you must know the poles. For a bottom of degree 2 there is a formula. For a higher degree you search for them, with [Newton's method](/math/differential-calculus/newtons-method/) if need be. Example 3 does that.

**In disguise.** Many other integrals become rational after one substitution. The half angle of lesson 10.7 does it for sines and cosines. For $$\tfrac{1}{1 + \sqrt x}$$ take u = √x, so x = u² and dx = 2u du. The fraction is 2u/(1 + u), a train. For $$\tfrac{1}{1 + e^x}$$ take u = eˣ. The fraction is 1/(u(1 + u)), two poles. Even 1/cos θ is one: with s = sin θ it is ds/(1 − s²), and the two poles at 1 and −1 give ½ ln((1 + s)/(1 − s)). That is the result of lesson 10.7 in another dress.

**The four questions, in this order.** Where is the bottom zero, and is one of these places in my stretch? Is the top as heavy as the bottom? Which pieces, and with which strengths? What does each piece report, and does the sum lie between the smallest and the largest height times the width?

## Where the formula comes from

**Why only the ratio counts.** Compare the area under 1/s from 1 to 2 with the one from c to 2c. Cut both into the same number of strips. Each strip of the second is c times as wide, and since it stands c times as far out, it is c times lower. So the strips have equal areas, one by one. The area from A to B depends on B/A only. A function of a ratio that adds when ratios multiply is a logarithm (lesson 4.4), and that its base is e was the discovery of lesson 9.6.

**What the watcher sees.** You take one small step dx along the road. Seen from her place, the step has two parts: one along her line of sight, and one across it.

{% include figure.html name="rf-step" caption="One step on the road, seen from the watcher. The part along the line of sight changes the distance. The part across it turns her head. The small triangle has the same angles as the large one." %}

The small triangle at your feet has the same angles as the large one with the sides b, x − a and r. So the part along the line of sight is $$\tfrac{x - a}{r}\,dx$$, and the part across is $$\tfrac br\,dx$$.

The first part is the change of the distance, dr. Divide by r: $$\tfrac{dr}{r} = \tfrac{x - a}{r^2}\,dx$$. Add up all steps, and the left side is ln r.

The second part is a small piece of a circle around her with the radius r. In radians such a piece is r dθ. So $$d\theta = \tfrac{b}{r^2}\,dx$$. Add up all steps, and the left side is the whole angle.

And r² is (x − a)² + b². Both formulas stand there. The calculation is no longer than the sentence, and it says why logarithm and arctangent always turn up *together*: they are length and direction of the same line.

**Why two poles close together become a double pole.** Under a 1, poles at p and q have the strengths 1/(p − q) and −1/(p − q). So the antiderivative is

$$\frac{\ln\lvert x - p\rvert - \ln\lvert x - q\rvert}{p - q}$$

That is a difference quotient: how much $$\ln\lvert x - s\rvert$$ changes when s goes from q to p, for each unit. When q goes to p it becomes the derivative of $$\ln\lvert x - s\rvert$$ with respect to s, and that is −1/(x − p). It is the antiderivative of 1/(x − p)² ✓.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Look for the zeros of the bottom and imagine somebody standing at each. Whoever stands on the road reports the logarithm of how many times farther away you are at the end. Whoever stands beside the road reports that and an angle. If a pole lies between start and end, nobody reports anything, because there is no area. And what is left when all poles are silent is a polynomial: you find it by dividing.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: When is the lye used up?

Soap is made by splitting fat with lye. Schools and laboratories do the same with ethyl acetate, the solvent in nail varnish remover, because it goes well in water. In one litre there are 0.050 mol of the ester and 0.030 mol of lye. Each molecule of one uses up one molecule of the other. The speed is proportional to what is left of *both*. Chemists call this a **second-order reaction**. With x for the amount that has reacted so far

$$\frac{dx}{dt} = k\,(0.050 - x)(0.030 - x)$$

and k = 0.11 litres per mol and second at 25 °C.

**Asked.** (a) After what time are 90 per cent of the lye used up? (b) And 99 per cent? (c) After what time are 70 per cent of the ester split?

**Plan.** One small step dx takes the time dx divided by the speed. So the time is

$$T = \frac{1}{k}\int_0^x\frac{dx}{(0.050 - x)(0.030 - x)}$$

First the poles, then the pieces, then a table.

**Work.** The poles are 0.030 and 0.050. The stretch must stay below 0.030.

Cover-up rule for x = 0.030: the other factor is 0.020, and one over it is 50. For x = 0.050 the other factor is −0.020, which gives −50.

$$\begin{aligned} & \frac{1}{(0.050 - x)(0.030 - x)} \\[4pt] &\quad = \frac{50}{0.030 - x} - \frac{50}{0.050 - x} \end{aligned}$$

The bottoms are written as "pole minus x", so coming closer counts plus. And 50/k = 454.5 seconds.

(a) 90 per cent of 0.030 is x = 0.027.

| pole | distance | report |
| --- | --- | --- |
| 0.030 | 0.030 to 0.003 | ln 10 = 2.303 |
| 0.050 | 0.050 to 0.023 | −ln 2.174 = −0.777 |

T = 454.5 · 1.526 = 694 seconds, about 11½ minutes.

(b) x = 0.0297. The first distance is now 0.0003, and the report is ln 100 = 4.605. The second is −ln(0.050/0.0203) = −0.901. T = 454.5 · 3.704 = 1,683 seconds, 28 minutes.

Look where the time goes. Between 90 and 99 per cent the second pole hardly changes its report. The ester left over stays near 0.020, and the lye decays like anything that loses a fixed share in each second. The rate is 0.11 · 0.020 = 0.0022 per second, with a half-life of 0.693/0.0022 = 315 seconds.

(c) 70 per cent of 0.050 is x = 0.035. Somebody types it into the formula:

$$\begin{aligned} & 454.5\left(\ln\frac{0.030}{0.005} - \ln\frac{0.050}{0.015}\right) \\[4pt] &\quad = 454.5\,(1.792 - 1.204) = 267 \text{ seconds} \end{aligned}$$

A calm, positive, wrong number. There is only 0.030 mol of lye, so x can never be 0.035. The stretch from 0 to 0.035 leads across the pole at 0.030. The answer is: never.

{% include figure.html name="rf-soap" caption="The amount that has reacted. It comes close to 0.030, the amount of the scarcer partner, and stops there. That is the pole." %}

**Close.** Check (a) with the smallest and the largest speed. At the start the speed is 0.11 · 0.050 · 0.030 = 0.000165, and at the end 0.11 · 0.023 · 0.003 = 0.0000076. So the 0.027 mol take between 164 and 3,560 seconds ✓. And the 267 seconds of (c) would be less than the 694 for a smaller amount. That alone is enough to throw them out.

### Example 2: Your move. A parachute opens

A skydiver falls with 50 metres per second and opens the parachute. Under the open canopy the air brakes with a force that grows with the square of the speed. At 5 metres per second it carries the full weight, and that will be the final speed. So, with the speed v counted downwards and g = 9.8:

$$\frac{dv}{dt} = -9.8\left(\frac{v^2}{25} - 1\right) = -\frac{9.8}{25}\,(v^2 - 25)$$

- (a) Where are the poles of dt/dv? May you go from 50 down to 6? Down to 5? Split 1/(v² − 25).
- (b) How long does it take to brake from 50 to 6 metres per second?
- (c) How many metres does the skydiver fall in this time?
- (d) How strong is the braking at the first moment, in multiples of g? What do you conclude about the model?

<details class="check" markdown="1">
<summary>Part (a): the poles and the pieces</summary>

v² − 25 = (v − 5)(v + 5). The poles are 5 and −5. From 50 to 6 there is none in between. The pole at 5 can be approached and never reached. Cover-up: 1/10 at 5 and −1/10 at −5.

$$\frac{1}{v^2 - 25} = \frac{1}{10}\left(\frac{1}{v - 5} - \frac{1}{v + 5}\right)$$

</details>

<details class="check" markdown="1">
<summary>Part (b): the time</summary>

dt = −(25/9.8) dv/(v² − 25). The minus sign turns the limits round: integrate from 6 to 50. The distance to 5 goes from 1 to 45, the one to −5 from 11 to 55.

$$\begin{aligned} T &= \frac{25}{9.8} \cdot \frac{1}{10}\,\bigl(\ln 45 - \ln 5\bigr) \\[4pt] &= 0.2551 \cdot \ln 9 = 0.56 \text{ seconds} \end{aligned}$$

</details>

<details class="check" markdown="1">
<summary>Part (c): the way</summary>

In the time dt the fall is v dt. Now v stands on top, and v/(v² − 25) has the strengths ½ and ½ (or: the top is half the derivative of the bottom).

$$\begin{aligned} s &= \frac{25}{9.8} \cdot \tfrac12\,(\ln 45 + \ln 5) \\[4pt] &= 1.2755 \cdot \ln 225 = 6.9 \text{ metres} \end{aligned}$$

Check with (b): 6.9 metres in 0.56 seconds is a mean speed of 12.3. That lies between 6 and 50, and nearer to 6, because the high speeds are gone at once ✓.

</details>

<details class="check" markdown="1">
<summary>Part (d): what the model says about the skydiver</summary>

At v = 50: 50²/25 − 1 = 99. The braking is 99 g. The formula would say that somebody of 80 kilograms is pulled up with the weight of eight tonnes. Nobody survives that.

So the model is wrong at the start: it takes the canopy as fully open from the first moment. A real canopy is held together at first, by a small sheet that slides down the lines, and it opens over some seconds. During this time the factor 1/25 grows slowly. The calculation says *why* it must be built like that. From about 10 metres per second on (3 g) the model is good.

**Answer:** (a) 5 and −5; down to 6 yes, down to 5 never. (b) 0.56 s. (c) 6.9 m. (d) 99 g; the canopy must not open at once.

</details>

### Example 3: Off the usual path. The computer adds up a wall

The train of the opening again, now with the air. At v metres per second the air pulls back with 0.04 v² kilonewtons. That is 4 at 10 and 25 at 25, small beside the 100 of the slope. The timetable wants to know how long it takes from 10 to 25. Without the air it was 266 seconds.

The left-over force is 3000/v − 100 − 0.04v². Divide the mass 1,000 by it and multiply top and bottom by 25v:

$$T = \int_{10}^{25}\frac{25{,}000\,v}{75{,}000 - 2{,}500\,v - v^3}\,dv$$

**The wrong turn.** A cubic below does not look inviting. So the planner lets the computer add strips, as in lesson 10.1: five strips of width 3, with the height in the middle. It says 741 seconds. "Twelve minutes, the air costs a lot," he writes into the timetable. A colleague asks for more digits:

| strips | 5 | 10 | 15 | 30 |
| --- | --- | --- | --- | --- |
| seconds | 741 | 8,285 | −176 | 2,984 |

With 100 strips it is 81, with 1,000 strips 711.

**How to notice.** Finer strips must bring the number to rest. These do not, and one of them is negative. The program does not complain, because it never hits the wall exactly. It only steps over it, each time at another place.

You could have seen it before the first strip. Put both ends into the bottom. At v = 10 it is 49,000. At v = 25 it is 75,000 − 62,500 − 15,625 = −3,125. The sign has changed, so by lesson 8.7 there is a zero in between. There lies the new top speed. It is *below* 25. The train never gets there, and the timetable asks for something that does not exist.

{% include figure.html name="rf-wind" caption="What pulls and what pulls back. Without the air the lines cross at 30. With the air they cross at 24.3 already, below the speed that the timetable asked for." %}

**The right way.** Ask the pole. Newton's method for v³ + 2,500v = 75,000 gives v = 24.277. So a sensible question is: how long to 24? Divide the cubic by the factor of the pole. What is left is a quadratic without zeros:

$$\begin{aligned} & 75{,}000 - 2{,}500\,v - v^3 \\[4pt] &\quad = (24.277 - v) \, \cdot \\[4pt] &\qquad (v^2 + 24.277\,v + 3{,}089.4) \end{aligned}$$

With the square completed it is (v + 12.138)² + 54.24². So there are two who speak: one on the road at 24.277, and a watcher beside it, level with −12.138 and 54.24 to the side. The cover-up rule gives the strength of the first, 25,000 · 24.277/(2 · 24.277² + 3,089.4) = 142.2. The rest follows by comparing v² and the constant terms:

$$\begin{aligned} & \frac{142.2}{24.277 - v} \\[4pt] &\quad + \frac{142.2\,(v + 12.138) - 19{,}822}{(v + 12.138)^2 + 54.24^2} \end{aligned}$$

From 10 to 24 the three reports are:

| who | what | seconds |
| --- | --- | --- |
| the pole | 142.2 · ln(14.277/0.2768) | 560.7 |
| the watcher, distance | 142.2 · ln(65.18/58.58) | 15.2 |
| the watcher, angle | −(19,822/54.24) · 0.2002 | −73.2 |

Together 503 seconds. Without the air the same speed would take 221. The program below finds the same number, and strips agree as well: here they come to rest.

**Close.** The mistake was not in the arithmetic. It was the order of the questions. "How do I integrate this?" came before "does this area exist?". A look at the sign of the bottom at both ends takes ten seconds. (It does not find everything. Two poles in the stretch turn the sign twice. If in doubt, draw the bottom.)

## What people get wrong

1. **Walking across a pole.** The absolute value in the logarithm hides it, and the result is often positive and plausible. *How to notice:* find the zeros of the bottom first. Compare with the result for a shorter stretch. Refine the strips and see whether the number comes to rest.
2. **Splitting a top-heavy fraction without dividing.** The strengths come out right, and the polynomial is missing. *How to notice:* far out the pieces fade. If the fraction does not, something is missing.
3. **Forgetting the number in front of x.** $$\displaystyle\int\frac{dx}{2x + 3}$$ is ½ ln(2x + 3) and not ln(2x + 3). *How to notice:* differentiate. Or write the bottom as 2(x + 1.5), and the pole and its strength ½ stand there.
4. **A logarithm for every bottom.** $$\displaystyle\int\frac{dx}{(x - 1)^2}$$ is not ln (x − 1)², and $$\displaystyle\int\frac{dx}{x^2 + 9}$$ is not ln(x² + 9). *How to notice:* the logarithm needs the derivative of the bottom on top.
5. **An arctangent for every quadratic.** x² + 6x + 5 is a quadratic bottom, but it has zeros, so it has two logarithms. *How to notice:* complete the square. (x + 3)² − 4 has a minus, so the poles are on the road. A plus puts them beside it.
6. **Losing the b.** $$\displaystyle\int\frac{dx}{x^2 + 9}$$ is ⅓ arctan(x/3). Without the ⅓ it is the angle, and that belongs to a 3 on top. *How to notice:* near 0 the height is 1/9, so a walk of 1 gives about 0.11.
7. **Degrees.** The watcher counts in radians. *How to notice:* no angle that she turns can be larger than π.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** One pole each. Say in words what the pole reports, then give the number. One of them has no answer.

- (a) $$\displaystyle\int_3^9\frac{dx}{x - 1}$$
- (b) $$\displaystyle\int_{-4}^{-1}\frac{dx}{x - 2}$$
- (c) $$\displaystyle\int_0^5\frac{dx}{x - 3}$$
- (d) $$\displaystyle\int_0^6\frac{dx}{2x + 3}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The pole is at 1. The distance goes from 2 to 8, four times as far. ln 4 = 1.386.

(b) The pole is at 2. The distance goes from 6 to 3, half as far. ln ½ = −0.693. The function is negative on this side, so a negative area is right.

(c) The pole at 3 lies between 0 and 5. There is no such area. The formula would give ln(2/3) = −0.405, a number without a meaning.

(d) 2x + 3 = 2(x + 1.5). The pole is at −1.5 with the strength ½. The distance goes from 1.5 to 7.5. ½ ln 5 = 0.805.

**Check.** (d) the height falls from 1/3 to 1/15 over a width of 6. The area must lie between 0.4 and 2 ✓.

**Answer:** (a) ln 4. (b) −ln 2. (c) none. (d) ½ ln 5.

</details>

**2.** Top-heavy. Divide, then integrate from 0 to 4.

- (a) $$\dfrac{x}{x + 1}$$
- (b) $$\dfrac{x^2 + 2}{x + 1}$$
- (c) $$\dfrac{6x - 1}{2x + 1}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) x = (x + 1) − 1, so the fraction is 1 − 1/(x + 1). The area is 4 − ln 5 = 2.391.

(b) x² + 2 = (x + 1)(x − 1) + 3. So it is x − 1 + 3/(x + 1), and the area is 8 − 4 + 3 ln 5 = 8.828.

(c) 6x − 1 = 3(2x + 1) − 4. So it is 3 − 4/(2x + 1). The second part has the pole −½ and the strength −2. The area is 12 − 2 ln 9 = 7.606.

**Check.** Far out (a) is near 1, (b) grows like x, (c) is near 3. Each polynomial says the same ✓. For (c) at x = 0: 3 − 4 = −1 ✓.

**Answer:** (a) 2.391. (b) 8.828. (c) 7.606.

</details>

**3.** Make a table of poles, strengths, distances and reports.

- (a) $$\displaystyle\int_2^5\frac{x + 7}{(x - 1)(x + 3)}\,dx$$
- (b) $$\displaystyle\int_3^6\frac{12}{x(x - 2)(x + 4)}\,dx$$
- (c) What does the sum of the strengths in (a) and in (b) tell you about large x?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At 1: 8/4 = 2. At −3: 4/(−4) = −1.

| pole | strength | distance | report |
| --- | --- | --- | --- |
| 1 | 2 | 1 to 4 | 2 ln 4 |
| −3 | −1 | 5 to 8 | −ln 1.6 |

Together ln(16/1.6) = ln 10 = 2.303.

(b) At 0: 12/(−2 · 4) = −1.5. At 2: 12/(2 · 6) = 1. At −4: 12/(−4 · (−6)) = 0.5.

| pole | strength | distance | report |
| --- | --- | --- | --- |
| 0 | −1.5 | 3 to 6 | −1.5 ln 2 |
| 2 | 1 | 1 to 4 | ln 4 |
| −4 | 0.5 | 7 to 10 | 0.5 ln(10/7) |

Together −1.0397 + 1.3863 + 0.1783 = 0.525.

(c) In (a) the sum is 1. Far out the function looks like 1/x, and the area keeps growing, by ln 2 at each doubling. In (b) the sum is 0. The function fades faster than 1/x, and the area comes to rest.

**Check.** (b) at x = 3 the height is 12/21 = 0.571, at x = 6 it is 12/240 = 0.05. The area over the width 3 must lie between 0.15 and 1.71 ✓.

**Answer:** (a) ln 10 = 2.303. (b) 0.525. (c) 1 and 0: the first area grows without end, the second does not.

</details>

**4.** Poles that occur twice.

- (a) $$\displaystyle\int_0^2\frac{x + 5}{(x + 2)^2}\,dx$$
- (b) $$\displaystyle\int_1^3\frac{x^2 + x + 2}{x^2(x + 1)}\,dx$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) x + 5 = (x + 2) + 3. So the fraction is 1/(x + 2) + 3/(x + 2)². The first gives ln(4/2). The second gives 3(1/2 − 1/4).

$$\ln 2 + 0.75 = 1.443$$

(b) Pieces A/x + B/x² + D/(x + 1). Cover-up for the square: B = 2/1 = 2. At −1: D = 2/1 = 2. Far out the function is like 1/x, so A + D = 1 and A = −1. From 1 to 3:

$$-\ln 3 + 2\left(1 - \tfrac13\right) + 2\ln\tfrac42 = 1.621$$

**Check.** (b) at x = 1: −1 + 2 + 1 = 2, and the fraction is 4/2 = 2 ✓.

**Answer:** (a) 1.443. (b) 1.621.

</details>

**5.** Three neighbours. Integrate 1/(x² + 6x + c) from 1 to 3 for c = 5, for c = 9 and for c = 13. For each one say first where the poles are.

<details class="check" markdown="1">
<summary>Solution</summary>

Complete the square: (x + 3)² + (c − 9).

c = 5: (x + 3)² − 4 = (x + 1)(x + 5). Two poles on the road, −1 and −5, with the strengths ¼ and −¼. The distances go from 2 to 4 and from 6 to 8:

$$\tfrac14\left(\ln 2 - \ln\tfrac86\right) = \tfrac14\ln 1.5 = 0.101$$

c = 9: (x + 3)². A double pole at −3. The distance goes from 4 to 6: ¼ − ⅙ = 0.083.

c = 13: (x + 3)² + 2². A watcher level with −3, 2 to the side. The angle is arctan(6/2) − arctan(4/2) = 1.2490 − 1.1071 = 0.1419. Divided by 2: 0.071.

{% include figure.html name="rf-neighbours" caption="Three functions that differ by a number in the bottom. Two poles run together, meet, and leave the road. The areas from 1 to 3 hardly notice, but their formulas are a logarithm, a power and an angle." %}

**Check.** The larger c, the smaller the function and the area: 0.101, 0.083, 0.071 ✓.

**Answer:** ¼ ln 1.5 = 0.101; 1/12 = 0.083; ½(arctan 3 − arctan 2) = 0.071.

</details>

### In the wild

**6.** Phenytoin is a drug against epilepsy. The liver breaks it down with an enzyme that is almost fully busy at the usual doses. With typical numbers the level c in the blood, in milligrams per litre, falls at the rate

$$\frac{10\,c}{c + 5} \quad\text{mg per litre and day}$$

People differ a lot, so real levels are always measured. The levels from 10 to 20 are the ones that help. A patient comes in with 40.

- (a) How long until the level is 20, without a further dose?
- (b) How long from 20 to 10, from 10 to 5, from 2.5 to 1.25?
- (c) The leaflet of another drug says "half-life 8 hours". What goes wrong if somebody thinks in half-lives here?
- (d) Now a steady supply of D mg per litre and day. Which level does it lead to? Compare D = 8 and D = 9.

<details class="check" markdown="1">
<summary>Solution</summary>

A fall by dc takes the time (c + 5)/(10c) dc. The top is as heavy as the bottom, so divide: 0.1 + 0.5/c.

(a) From 20 to 40: 0.1 · 20 + 0.5 ln 2 = 2 + 0.35 = 2.35 days.

(b) 0.1 · 10 + 0.35 = 1.35 days. Then 0.85 days. From 2.5 to 1.25 it is 0.125 + 0.347 = 0.47 days.

(c) Each halving costs 0.35 days, which is 8.3 hours, *plus* a tenth of a day for every milligram. At low levels only the first part is left, and then the drug has a half-life. At 40 the second part is six times as large as the first. Whoever expects the level 20 after 8 hours is wrong by two days.

(d) The level stays where the breakdown equals the supply: 10c/(c + 5) = D, so c = 5D/(10 − D). D = 8 gives 20. D = 9 gives 45. An eighth more of the drug, and the level more than doubles. D = 10 is a pole: from there on the level rises without end.

**Check.** (a) at 40 the rate is 8.9 per day and at 20 it is 8. So 20 mg take between 2.25 and 2.5 days ✓.

**Answer:** (a) 2.35 days. (b) 1.35, 0.85 and 0.47 days. (c) The time for a halving is not constant; it is 2.35 days at the top and tends to 8.3 hours. (d) c = 5D/(10 − D): 20 and 45.

</details>

**7.** A village line consists of two parallel wires. Each has the radius 6 millimetres, and their centres are 1.2 metres apart. A current of 100 amperes flows out through one and back through the other. At the distance x from the centre of a wire its magnetic field is $$2 \cdot 10^{-7} \cdot \tfrac{100}{x}$$ tesla. Between the wires the two fields point the same way.

- (a) How much field passes between the wires for each metre of line? Integrate from surface to surface.
- (b) Why not from centre to centre?
- (c) By how many per cent does the result grow if the wires hang twice as far apart? If they are half as thick?
- (d) When the current alternates 50 times a second, the voltage lost along the line is 2π · 50 times this amount. How much is that for a kilometre? Modern lines are twisted cables whose centres are 15 millimetres apart, with a radius of 5. What does that change?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) With the first wire at 0 and the second at 1.2:

$$\begin{aligned} & 2 \cdot 10^{-5}\int_{0.006}^{1.194}\left(\frac1x + \frac{1}{1.2 - x}\right)dx \\[4pt] &\quad = 2 \cdot 10^{-5} \cdot 2\ln\frac{1.194}{0.006} \\[4pt] &\quad = 4 \cdot 10^{-5} \cdot 5.293 = 2.12 \cdot 10^{-4} \end{aligned}$$

(b) The centres are the poles. The formula 1/x holds outside a wire only. The poles are in the formula and not in the copper.

(c) 2.394/0.006 = 399, and ln 399 = 5.989. That is 13 per cent more. With half the radius the quotient is 1.197/0.003 = 399 again: also 13 per cent. Only the ratio counts.

(d) 314.2 · 2.117 · 10⁻⁴ · 1,000 = 66.5 volts on a kilometre. That is a great deal for a line of 230 volts. For the cable the quotient is 10/5 = 2, and ln 2 = 0.693 instead of 5.293. The loss falls to 13 per cent of it, 8.7 volts. (The resistance of the wires comes on top, in both cases.)

{% include figure.html name="rf-wires" caption="The field between the two wires. Each wire is a pole. Most of the area lies close to them, so the distance between the wires matters little." %}

**Check.** In the middle the field is 2 · 10⁻⁵ · 2/0.6 = 6.7 · 10⁻⁵, the smallest value. Times 1.188 metres it is 0.79 · 10⁻⁴, and the area must be larger ✓.

**Answer:** (a) 2.12 · 10⁻⁴ (volt seconds for each metre). (b) The poles lie there, and inside a wire the formula does not hold. (c) 13 per cent in both cases. (d) 66.5 V; with the cable 8.7 V.

</details>

**8.** A server can answer 100 requests a second. If n come in each second, a request spends on average 1000/(100 − n) milliseconds in it. (That is the help desk of lesson 3.7, only faster.) Between 8 and 9 o'clock the load rises evenly from 50 to 95.

- (a) What is the mean of this time over the hour?
- (b) Somebody takes the mean load, 72.5, and puts it into the formula. What comes out, and why is it too small?
- (c) What does the average *request* experience? (More requests come when the load is high.)
- (d) Next month the load will rise from 50 to 105. What does the formula say, and what will really happen?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Evenly means that every load between 50 and 95 has the same share of the hour.

$$\begin{aligned} \frac{1}{45}\int_{50}^{95}\frac{1000}{100 - n}\,dn &= \frac{1000}{45}\ln\frac{50}{5} \\[4pt] &= 51.2 \text{ ms} \end{aligned}$$

(b) 1000/27.5 = 36.4 ms. The function is bent upwards. The last minutes before the pole cost more than the first ones save.

(c) Weight each load with n, and divide by the sum of the weights. n/(100 − n) = 100/(100 − n) − 1.

$$\begin{aligned} & \int_{50}^{95}\frac{1000\,n}{100 - n}\,dn \\[4pt] &\quad = 1000\,(100\ln 10 - 45) = 185{,}259 \end{aligned}$$

The weights add up to ½(95² − 50²) = 3,262.5. The quotient is 56.8 ms.

(d) The pole at 100 lies in the stretch. The formula has no mean to offer. It was made for a load that stays constant for so long that the queue has settled, and with n above 100 a queue never settles. What really happens: for the last five minutes or so more requests come in than go out, and the queue grows second by second. Its length depends on how long this lasts. You need another model, not another integral.

**Check.** (a) the time goes from 20 ms to 200 ms. 51 lies in between, and nearer to 20, because most of the hour is quiet ✓.

**Answer:** (a) 51.2 ms. (b) 36.4 ms. (c) 56.8 ms. (d) No mean exists; the queue grows as long as n is above 100.

</details>

**9.** A thin panel on a satellite comes out of the shadow of the Earth. In the sun it would settle at 330 kelvin, where it radiates as much as it takes in. Radiation goes with the fourth power of the temperature. With y for the temperature divided by 330 K, and the time in seconds, the balance of heat for this panel is

$$745\,\frac{dy}{dt} = 1 - y^4$$

- (a) Split 1/(1 − y⁴). Who has something to say, and where do they stand?
- (b) How long does the panel need from 165 K to 297 K?
- (c) In the shadow the 1 is missing: 745 dy/dt = −y⁴. How long does it take to cool from 297 K to 165 K?
- (d) How long does it take for each further factor 10 by which the panel comes closer to 330 K?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 1 − y⁴ = (1 − y²)(1 + y²), and

$$\frac{1}{1 - y^4} = \frac12 \cdot \frac{1}{1 - y^2} + \frac12 \cdot \frac{1}{1 + y^2}$$

The first splits again, into poles at 1 and −1. The second is a watcher level with 0, at the distance 1 from the road. She reports an angle only. So an antiderivative is

$$\tfrac14\ln\frac{1 + y}{1 - y} + \tfrac12\arctan y$$

(b) From y = 0.5 to y = 0.9. At 0.9: ¼ ln 19 + ½ · 0.7328 = 0.7361 + 0.3664 = 1.1025. At 0.5: ¼ ln 3 + ½ · 0.4636 = 0.2747 + 0.2318 = 0.5065. The difference is 0.5960, times 745 it is 444 seconds.

(c) Only the pole at 0 is left, and it occurs four times. No logarithm:

$$\begin{aligned} & 745\int_{0.5}^{0.9}\frac{dy}{y^4} \\[4pt] &\quad = \frac{745}{3}\left(\frac{1}{0.5^3} - \frac{1}{0.9^3}\right) = 1{,}646 \text{ s} \end{aligned}$$

Cooling takes nearly four times as long as warming between the same temperatures.

{% include figure.html name="rf-panel" caption="The panel warms in the sun and cools in the shadow, between the same two temperatures. In the sun a pole at 330 K holds it back at the end. In the shadow the pole lies at 0 K." %}

(d) Close to y = 1 only the pole there still changes its report. Its strength is ¼. A factor 10 in the distance costs ¼ ln 10 · 745 = 429 seconds. 330 K itself is never reached.

**Check.** (b) the speed 1 − y⁴ goes from 0.9375 to 0.3439. So 0.4/0.9375 · 745 = 318 and 0.4/0.3439 · 745 = 867 are bounds ✓.

**Answer:** (a) ¼ ln((1 + y)/(1 − y)) + ½ arctan y. (b) 444 s. (c) 1,646 s. (d) 429 s.

</details>

**10.** A basin for rainwater has a floor of 50 square metres and upright walls. In a storm 20 litres flow in every second. Through a hole at the bottom 10√h litres flow out every second, with the level h in metres.

- (a) At which level would inflow and outflow balance?
- (b) Set up the time as an integral, and make the fraction rational with u = √h.
- (c) The basin is empty at the start. When does the water stand at 1 metre, when at 2.25?
- (d) The walls are 3.5 metres high. When does the basin overflow? The forecast says that the storm lasts for 6 hours.
- (e) The storm ends when the level is 2.25 metres. How long does it take to run empty?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 10√h = 20, so h = 4 metres.

(b) In cubic metres: 50 dh = (0.02 − 0.01√h) dt. So dt = 5,000 dh/(2 − √h). With h = u² and dh = 2u du

$$\begin{aligned} T &= 10{,}000\int_0^{\sqrt h}\frac{u}{2 - u}\,du \\[4pt] &= 10{,}000\left(2\ln\frac{2}{2 - \sqrt h} - \sqrt h\right) \end{aligned}$$

It is the train of the opening again: one pole, and a constant that is found by dividing.

(c) For h = 1: 10,000(2 ln 2 − 1) = 3,863 seconds, 64 minutes. For h = 2.25, √h = 1.5: 10,000(2 ln 4 − 1.5) = 12,726 seconds, 3.5 hours.

(d) √3.5 = 1.8708. T = 10,000(2 ln(2/0.1292) − 1.8708), which is about 36,100 seconds, 10 hours. The storm is over before that. But the balance of (a) lies half a metre above the wall. A storm of more than 10 hours does flood the yard.

(e) Now only the outflow: 50 dh = −0.01√h dt. No pole trouble, a plain power:

$$\begin{aligned} T &= 5{,}000\int_0^{2.25}\frac{dh}{\sqrt h} \\[4pt] &= 10{,}000 \cdot 1.5 = 15{,}000 \text{ s} \end{aligned}$$

That is 4.2 hours. (At h = 0 the height of 1/√h is infinite. Why the area is finite all the same is the subject of lesson 10.10. Here the power rule gives it.)

**Check.** (c) without a hole 1 metre would take 50/0.02 = 2,500 seconds. With the hole it must be more, and less than with the outflow of the end, 50/0.01 = 5,000 ✓.

**Answer:** (a) 4 m. (b) as shown. (c) 64 min and 3.5 h. (d) After 10 h; a storm of 6 h stays inside. (e) 4.2 h.

</details>

### Stretch

**11.** Hiss contains all frequencies equally. A simple filter lets through the share 1/(1 + x²) of the power at the frequency x, measured in units of its corner frequency. A better one, the second-order filter of Butterworth, lets through 1/(1 + x⁴). An ideal filter would cut everything off beyond 1, and the hiss behind it would have the power 1.

- (a) How much hiss passes the simple filter up to the frequency X? What does this come close to for large X?
- (b) x⁴ + 1 has no zero on the road. Show that x⁴ + 1 = (x² + √2 x + 1)(x² − √2 x + 1). Where do the two watchers stand?
- (c) Show that

$$\begin{aligned} & \frac{1}{1 + x^4} = \frac{1}{2\sqrt2} \cdot \\[4pt] &\quad \left(\frac{x + \sqrt2}{x^2 + \sqrt2\,x + 1} - \frac{x - \sqrt2}{x^2 - \sqrt2\,x + 1}\right) \end{aligned}$$

- (d) Walk from 0 to very far out. What do the two watchers report together? How much hiss passes the better filter?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) arctan X. For large X it comes close to π/2 = 1.571. The simple filter lets through 57 per cent more hiss than the ideal one.

(b) (x² + 1)² − (√2 x)² = x⁴ + 2x² + 1 − 2x² = x⁴ + 1 ✓. Complete the squares: (x + 1/√2)² + ½ and (x − 1/√2)² + ½. The watchers stand level with −0.707 and with 0.707, both 0.707 to the side.

(c) Bring both to the common bottom. The top is (x + √2)(x² − √2 x + 1) − (x − √2)(x² + √2 x + 1). The first product is x³ − x + √2, the second x³ − x − √2. The difference is 2√2 ✓.

(d) For the first watcher x + √2 = (x + 1/√2) + 1/√2. That is one distance integral plus one angle integral, because her b is 1/√2. For the second x − √2 = (x − 1/√2) − 1/√2: a minus sign stands in front, so one distance *minus*, and one angle plus.

The distances. At 0 both are 1 away. Very far out the two distances are nearly the same. So the ratios cancel, and nothing is left.

The angles. At 0 the first sees you at 45° ahead, the second at 45° behind her. Far out both look straight along the road, at 90°. The first has turned by 45°, the second by 135°. Together half a circle, π. So

$$\int_0^\infty\frac{dx}{1 + x^4} = \frac{\pi}{2\sqrt2} = 1.111$$

11 per cent more than the ideal filter.

{% include figure.html name="rf-butter" caption="The two watchers for 1/(1 + x⁴), at the start of the walk and far out. One turns by 45 degrees, the other by 135." %}

**Check.** From 0 to 1 the function lies between ½ and 1, and beyond 1 it is below 1/x⁴, whose area is ⅓. So the total is between 0.5 and 1.34 ✓. Leibniz thought in 1702 that this integral could not be done with logarithms and angles. He had not seen the factors of (b).

**Answer:** (a) arctan X, near 1.571. (b) At (∓0.707, 0.707). (d) An angle of π, so π/(2√2) = 1.111.

</details>

**12.** Is π equal to 22/7? Look at

$$J = \int_0^1\frac{x^4(1 - x)^4}{1 + x^2}\,dx$$

- (a) Why is J positive, without any calculation?
- (b) Expand the top, divide, and calculate J.
- (c) Without the bottom the integral is 1/630. Show this. Between which two multiples of 1/630 must J lie?
- (d) What do you know about π now?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Between 0 and 1 the top and the bottom are positive.

(b) (1 − x)⁴ = 1 − 4x + 6x² − 4x³ + x⁴, so the top is x⁸ − 4x⁷ + 6x⁶ − 4x⁵ + x⁴. Divided by x² + 1:

$$x^6 - 4x^5 + 5x^4 - 4x^2 + 4 - \frac{4}{1 + x^2}$$

From 0 to 1 the powers give 1/7 − 4/6 + 5/5 − 4/3 + 4 = 22/7. The watcher turns by 45°, so the last part gives 4 · π/4 = π.

$$J = \frac{22}{7} - \pi$$

(c) 1/9 − 4/8 + 6/7 − 4/6 + 1/5. Over the bottom 630: (70 − 315 + 540 − 420 + 126)/630 = 1/630 ✓. The bottom 1 + x² lies between 1 and 2. So J lies between ½ · 1/630 and 1/630.

(d) J is positive, so π is smaller than 22/7. And π lies between 22/7 − 1/630 = 3.14127 and 22/7 − 1/1260 = 3.14206. A single integral, and π is caught between two fractions that are less than a thousandth apart.

**Check.** The factor in (b): at x = 1 the polynomial is 1 − 4 + 5 − 4 + 4 = 2, minus 4/2 gives 0, and the top is 0 at 1 ✓.

**Answer:** (b) J = 22/7 − π. (c) Between 1/1260 and 1/630. (d) 3.14127 < π < 3.14206, so π is not 22/7. (D. P. Dalzell published this integral in 1944.)

</details>

**13.** When does no logarithm appear? Take

$$f(x) = \frac{x^2 + c}{(x^2 - 1)^2}$$

- (a) For c = 1: show that −x/(x² − 1) is an antiderivative.
- (b) The poles at 1 and −1 occur twice. To find the strength of the piece with the *first* power at 1, cover the square, differentiate what is left, and put in 1. Explain why that works, and calculate the strength for a general c.
- (c) For which c does the integral contain no logarithm?
- (d) Calculate the area from 2 to 3 for c = 1 and for c = 0. *Hint: write x² + c as a mixture of x² + 1 and x² − 1.*

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Quotient rule: −[(x² − 1) − x · 2x]/(x² − 1)² = (x² + 1)/(x² − 1)² ✓.

(b) Near 1 the function is B/(x − 1)² + A/(x − 1) + something calm. Multiply by (x − 1)²: g(x) = B + A(x − 1) + (x − 1)² · something calm. At 1 the value is B, and the derivative is A ✓.

Here g(x) = (x² + c)/(x + 1)². Its derivative is

$$\begin{aligned} g'(x) &= \frac{2x(x + 1) - 2(x^2 + c)}{(x + 1)^3} \\[4pt] g'(1) &= \frac{4 - 2 - 2c}{8} = \frac{1 - c}{4} \end{aligned}$$

The function is the same for x and −x, so the strength at −1 is −(1 − c)/4.

(c) Only for c = 1.

(d) c = 1: from −x/(x² − 1), the area is −3/8 + 2/3 = 7/24 = 0.2917.

c = 0: x² = ½(x² + 1) + ½(x² − 1). The first half gives ½ · 7/24. The second leaves ½ · 1/(x² − 1), whose poles have the strengths ¼ and −¼: ¼(ln(2/1) − ln(4/3)) = ¼ ln 1.5. Together 0.1458 + 0.1014 = 0.247.

**Check.** The strengths ¼ and −¼ for c = 0 agree with (b) ✓. And a smaller top gives a smaller area ✓.

**Answer:** (b) (1 − c)/4. (c) c = 1. (d) 0.2917 and 0.247.

</details>

## In a paper

L. Michaelis and M. L. Menten, "Die Kinetik der Invertinwirkung", *Biochemische Zeitschrift* 49, 1913, read here in the complete English translation by R. S. Goody and K. A. Johnson, 2011. Every textbook of biochemistry has the **Michaelis–Menten equation**, and [lesson 3.7](/math/functions/rational-functions/) met its shape, x/(K + x). But the paper does not stop there. Its last pages integrate.

**What was measured.** Invertase is an enzyme from yeast. It cuts cane sugar into two halves, fructose and glucose. Sugar in water turns the direction of polarised light, and the mixture of the two halves turns it the other way. So one can watch the reaction from outside, minute by minute.

**The picture behind the equation.** Each molecule of the enzyme has one place. Sugar sits down there and is cut. But fructose and glucose like the place too. They sit down, nothing happens, and the place is taken. At the start a is the amount of sugar. After a while x of it has been cut, a − x is left, and there are x of each half. The speed is proportional to the share of the places on which sugar sits:

$$\frac{dx}{dt} = C \cdot \frac{a - x}{a + k - x\,(1 - k\,q)} \qquad (5)$$

k says how loosely the sugar sits, and q how tightly the two halves sit together. The paper goes on:

> The general integral of the equation can be calculated without difficulty:

And after the limits have been put in:

> $$\begin{aligned} C \cdot t &= k\,(1 + a\,q)\,\ln\frac{a}{a - x} \\[4pt] &\quad + (1 - k\,q)\,x \qquad (6) \end{aligned}$$

It describes the result in words:

> Like the Henri function, this is characterized by a superposition of a linear and a logarithmic function

You have seen this shape three times on this page: the train, the drug, the basin. Then the paper divides by k, puts in what it measured before in other experiments, 1/k = 60 and q = 28, and gets its equation (9). With the natural logarithm it reads

$$\frac1t\left[(1 + 28a)\ln\frac{a}{a - x} + 32\,x\right] = \text{const}$$

This is the test. The left side can be calculated for every reading. If the picture is right, the same number must come out every time, whatever the time and whatever the amount of sugar.

**Work it.** Here are four readings of the paper. a and x are in mol per litre, and the share is x/a.

| a | t in min | share | const |
| --- | --- | --- | --- |
| 0.333 | 117 | 0.2137 | 0.0407 |
| 0.333 | 1,052 | 0.9834 | [0.0498] |
| 0.0833 | 208 | 0.900 | 0.0486 |
| 0.0208 | 88 | 0.611 | 0.0500 |

- (a) Derive (6) from (5). Where is the pole, what does it mean, and what is its strength?
- (b) Why does equation (9) have a 32?
- (c) Calculate the constant for the first and the third row.
- (d) Do (c) again for halves that do *not* sit down, q = 0. What do you see?
- (e) One time in the table is misprinted. Which one, and what must it be?
- (f) The authors put the value for 1,052 minutes in brackets and leave it out of their mean. Suppose the share was measured one hundredth too high. What would the constant be?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Turn it over: C dt = (a + k − x(1 − kq))/(a − x) dx. The top is as heavy as the bottom, so divide. At x = a the top is k + akq = k(1 + aq). Write the top as (1 − kq)(a − x) + k(1 + aq). Then

$$\begin{aligned} & \int_0^x\left((1 - kq) + \frac{k(1 + aq)}{a - x}\right)dx \\[4pt] &\quad = (1 - kq)\,x + k(1 + aq)\ln\frac{a}{a - x} \end{aligned}$$

That is (6) ✓. The pole is at x = a, where all sugar has been cut. It is never reached. Its strength k(1 + aq) contains q: the halves that take places make the end of the reaction slow.

(b) (1 − kq)/k = 1/k − q = 60 − 28 = 32.

(c) First row: x = 0.2137 · 0.333 = 0.07116, and ln(1/0.7863) = 0.2404.

$$\begin{aligned} & \frac{10.324 \cdot 0.2404 + 32 \cdot 0.07116}{117} \\[4pt] &\quad = \frac{2.482 + 2.277}{117} = 0.0407 \ ✓ \end{aligned}$$

Third row: x = 0.07497, ln 10 = 2.3026, and 1 + 28 · 0.0833 = 3.332. (7.673 + 2.399)/208 = 0.0484. The paper has 0.0486, a small slip.

(d) Now the factor in front of the logarithm is 1, and the other is 60. First row: (0.2404 + 4.270)/117 = 0.0385. Third row: (2.3026 + 4.498)/208 = 0.0327. In the same way the second row gives 0.0226. The "constant" falls the longer the reaction runs. So the enzyme seems to get tired, and in truth its places are taken.

(e) Solve for t in each row. The last one: x = 0.01271, ln(1/0.389) = 0.9442, 1 + 28 · 0.0208 = 1.582. The bracket is 1.494 + 0.407 = 1.901. With the constant 0.0500 the time is 38 minutes and not 88. The list of the raw readings earlier in the paper says 38 as well.

(f) As measured: ln(1/0.0166) = 4.098, and (10.324 · 4.098 + 10.479)/1,052 = 0.0502. With the share 0.9734: ln(1/0.0266) = 3.627, and the constant is 0.0455. One hundredth in the share is a tenth in the constant. So close to the pole the logarithm sees only the small rest, and that is the difference of two nearly equal readings.

**Check.** Dimension of (6): k and x are amounts per litre, the logarithm is a pure number, and C is an amount per litre and minute ✓.

**Answer:** (a) The pole is x = a, with the strength k(1 + aq). (b) 60 − 28. (c) 0.0407 and 0.0484. (d) 0.0385 and 0.0327: it falls. (e) 88 must be 38. (f) 0.0455 instead of 0.0502.

</details>

{% include figure.html name="rf-enzyme" caption="The constant for the readings of all five experiments, against the share of the sugar that has been cut. Dots: with the two halves taking places. Rings: without. The dots stay level. The rings sink." %}

The authors sum up their table like this:

> The value of the constant is very similar in all experiments and despite small variation shows no tendency for systematic deviation neither with time nor with sugar concentration

The figure agrees with them.

**Four things for a reader.** First, "can be calculated without difficulty" is an invitation. Accept it, with a pencil. Here it is one division and one logarithm, and afterwards you know what each letter does. Second, look at what is *tested*. 60 and 28 come from separate experiments, with first speeds only. In the table nothing is adjusted any more but one number. That is far stronger than a curve that was fitted to the same points. Third, recalculate a few rows. In this table the 88 is not the only slip: for 90 minutes at 0.0833 the printed share gives 0.0487 and not 0.0447, and the last values of two other experiments, which are in brackets, come out about ten times smaller than printed. None of this touches the conclusion. (The translators note that they put right a sign in the line between (5) and (6).) Fourth, the famous part of a paper is not always its strongest. Everybody quotes the formula for the first speeds. The proof that the picture holds from the first minute to the last is the integral.

## In code

Optional. Nothing later depends on it.

The program finds all zeros of the bottom, also those beside the road (with the method of lesson 7.10), and asks each pole for the logarithm of the arrow (Step 7). The real part is the report about the distance, the imaginary part the angle. The strength of a pole is the top divided by the derivative of the bottom. That is the cover-up rule: near a zero p the bottom is (x − p) times "the rest", and by the product rule its derivative at p is just "the rest". As a check it adds strips.

```python
"""Integrate a fraction of polynomials by asking its poles.

A polynomial is a list of numbers, the highest power first.
Every pole must occur only once.
"""
import cmath


def value(poly, x):
    total = 0
    for number in poly:
        total = total * x + number
    return total


def slope(poly):
    n = len(poly) - 1
    return [c * (n - k) for k, c in enumerate(poly[:-1])]


def divide(top, bottom):
    """Return the polynomial part and what is left on top."""
    rest, whole = list(top), []
    while len(rest) >= len(bottom):
        q = rest[0] / bottom[0]
        whole.append(q)
        for k, c in enumerate(bottom):
            rest[k] -= q * c
        rest.pop(0)
    return whole, rest


def zeros(poly):
    """All zeros at once: each guess is pushed away by the others."""
    n = len(poly) - 1
    size = max(abs(c / poly[0]) ** (1 / (k + 1))
               for k, c in enumerate(poly[1:]))
    guess = [size * (0.4 + 0.9j) ** k for k in range(n)]
    for _ in range(300):
        for i in range(n):
            others = poly[0]
            for j in range(n):
                if j != i:
                    others *= guess[i] - guess[j]
            guess[i] -= value(poly, guess[i]) / others
    return [p.real if abs(p.imag) < 1e-9 else p for p in guess]


def area(top, bottom, a, b, tell=False):
    poles = zeros(bottom)
    if any(p.imag == 0 and a <= p.real <= b for p in poles):
        return None
    whole, rest = divide(top, bottom)
    total = 0
    for k, c in enumerate(whole):
        n = len(whole) - k
        total += c * (b**n - a**n) / n
    if tell and whole:
        print(f"  polynomial part {total:+9.4f}")
    for p in poles:
        strength = value(rest, p) / value(slope(bottom), p)
        seen = cmath.log((b - p) / (a - p))
        total += (strength * seen).real
        if tell:
            print(f"  pole {p.real:7.3f} {p.imag:+7.3f}i  ln ratio "
                  f"{seen.real:+7.4f}  angle {seen.imag:+7.4f}")
    return total


def strips(top, bottom, a, b, n):
    h = (b - a) / n
    mids = [a + (k + 0.5) * h for k in range(n)]
    return h * sum(value(top, x) / value(bottom, x) for x in mids)


if __name__ == "__main__":
    wind = [-1, 0, -2500, 75000]
    cases = [
        ("the train, 10 to 29", [10, 0], [-1, 30], 10, 29),
        ("Step 6", [3, 5], [1, -4, 13], 2, 6),
        ("with the air, 10 to 24", [25000, 0], wind, 10, 24),
        ("with the air, 10 to 25", [25000, 0], wind, 10, 25),
    ]
    for name, top, bottom, a, b in cases:
        print(name)
        exact = area(top, bottom, a, b, tell=True)
        if exact is None:
            print("  a pole lies in the stretch: no area")
        else:
            print(f"  area {exact:.4f}")
        some = [strips(top, bottom, a, b, n) for n in (10, 100, 1000)]
        print("  strips", " ".join(f"{s:.3f}" for s in some))
```

```text
the train, 10 to 29
  polynomial part -190.0000
  pole  30.000  +0.000i  ln ratio -2.9957  angle +0.0000
  area 708.7197
  strips 676.698 708.272 708.715
Step 6
  pole   2.000  -3.000i  ln ratio +0.5108  angle -0.9273
  pole   2.000  +3.000i  ln ratio +0.5108  angle +0.9273
  area 4.9326
  strips 4.936 4.933 4.933
with the air, 10 to 24
  pole -12.138 -54.240i  ln ratio +0.1066  angle -0.2002
  pole -12.138 +54.240i  ln ratio +0.1066  angle +0.2002
  pole  24.277  +0.000i  ln ratio -3.9430  angle +0.0000
  area 502.6871
  strips 446.667 501.233 502.672
with the air, 10 to 25
  a pole lies in the stretch: no area
  strips 8285.378 81.130 711.419
```

Look at the last case. The strips give a number each time. Only the program that looks for poles first knows that there is nothing to calculate.

**Your turn.** Let the program integrate equation (5) of the paper, and print the constant for three readings each of the experiments with a = 0.333 and a = 0.0833. Do it for q = 28 and for q = 0. *Hint: (5) turned over is a fraction of two polynomials of degree 1, and the constant is the area divided by k · t.*

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.


K = 1 / 60
readings = {
    0.333: [(7, 0.0164), (117, 0.2137), (1052, 0.9834)],
    0.0833: [(49.5, 0.352), (125, 0.690), (208, 0.900)],
}
print("  a       t    share   q = 28    q = 0")
for a, rows in readings.items():
    for t, share in rows:
        line = f"{a:.4f} {t:6.1f}  {share:.4f}"
        for q in (28, 0):
            top = [-(1 - K * q), a + K]
            time = area(top, [-1, a], 0, share * a)
            line += f"   {time / (K * t):.4f}"
        print(line)
```

```text
  a       t    share   q = 28    q = 0
0.3330    7.0  0.0164   0.0494   0.0492
0.3330  117.0  0.2137   0.0407   0.0385
0.3330 1052.0  0.9834   0.0502   0.0226
0.0833   49.5  0.3520   0.0482   0.0443
0.0833  125.0  0.6900   0.0459   0.0370
0.0833  208.0  0.9000   0.0484   0.0327
```

With q = 28 all six values lie between 0.041 and 0.050, and there is no direction in them. With q = 0 they fall in both experiments, in the first to less than half.

</details>
