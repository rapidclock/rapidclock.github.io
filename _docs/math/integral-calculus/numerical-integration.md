---
title: "Numerical Integration"
description: "A wine merchant puts a stick into a barrel, and Johannes Kepler does not trust him. Three cuts through the barrel are enough to do better. You learn to replace a curve by slanted lines and by parabolas, to say in advance how far off the result can be, and to let two runs judge each other when nobody knows the true value. Then you load a ferry, measure a heart, find out why a new spreadsheet cannot do a circle, and see how a neural network adds up the light along a ray."
level: Intermediate
time: 4 h
math: true
prereqs:
  - /math/integral-calculus/adding-up-change/
  - /math/integral-calculus/the-definite-integral/
  - /math/integral-calculus/integration-by-parts/
  - /math/differential-calculus/the-second-derivative/
next:
  - /math/integral-calculus/improper-integrals/
---

## The problem

In the autumn of 1613 Johannes Kepler married for the second time, and he bought some barrels of wine for it. When they lay in his cellar in Linz, the merchant came and put a stick through the bung hole, slanting down to the far edge of the lid. He read off a length and named a price. He did the same with every barrel, thick or thin, long or short, without any calculation. Kepler had spent years on the areas of planetary orbits. He could not leave this alone, and two years later he published a book about the contents of wine barrels.

Take such a barrel. It is 90 centimetres long. The two lids have a diameter of 56 centimetres, and at the belly it is 70. How much wine does it hold?

The volume is an integral. Cut the barrel into thin discs. A disc at the place x has the area A(x) and the thickness dx, so

$$V = \int_{0}^{90} A(x)\,dx$$

But what is A(x)? Nobody has a formula for the bend of the staves. You have three numbers, from a tape measure:

| place | diameter | area of the cut |
| --- | --- | --- |
| left lid | 56 cm | 2,463 cm² |
| middle | 70 cm | 3,848 cm² |
| right lid | 56 cm | 2,463 cm² |

{% include figure.html name="nu-barrel" caption="Kepler's question. Three cuts through the barrel are known, and the wine is everywhere in between." %}

This is the normal case. In the last six lessons every function had a formula, and most had an antiderivative. In practice you have readings from an instrument, or a formula like $$e^{-x^2}$$ that has no antiderivative, or a program that gives you a value for every x and does not tell how. [Lesson 10.1](/math/integral-calculus/adding-up-change/) added strips in such cases. It also showed that more strips help. But you cannot saw a barrel into a hundred slices.

So the question of this lesson is: what is the *best* you can do with the readings you have? And how do you know how good it is, when nobody can tell you the true value?

## Building the idea

### Step 1: Two bad guesses that need each other

**Guess one** uses the lids only. If the barrel went straight from lid to lid, it would be a cylinder: 90 · 2,463 cm³ = 221.7 litres. That is too little, because the belly is missing.

**Guess two** uses the middle only: 90 · 3,848.5 cm³ = 346.4 litres. That is too much.

They are 125 litres apart, and the truth is in between. In the middle? Lesson 10.1 looked at exactly this pair. The first guess is a trapezoid sum with one strip, the second a midpoint sum. Problem 13 there found something strange: the two miss on opposite sides, and *the trapezoid misses by twice as much*. If that holds here, too, then the truth is not halfway. It lies twice as close to the second guess as to the first. So take two parts of M and one part of T:

$$\frac{2M + T}{3} = \frac{692.7 + 221.7}{3} = 304.8 \text{ litres}$$

That is about 305 one-litre jugs.

Write the mixture with the three areas. T has half of each lid, M the full middle:

$$V = \frac{L}{6}\,\bigl(A_{\text{left}} + 4A_{\text{middle}} + A_{\text{right}}\bigr)$$

This is called **Kepler's barrel rule**. The middle counts four times, the ends once, and since that makes six, one divides by six.

### Step 2: Why the middle counts four times

The first guess laid a straight line through the two outer readings. The second laid a level line through the middle one. Why not use all three? Two points fix a line, and three points fix a parabola. A parabola bends, and so does a barrel.

{% include figure.html name="nu-parabola" caption="Through the three readings goes exactly one parabola. The area under it is known, and the 1, 4, 1 comes out of it." %}

The area under a parabola is easy. If the three readings y₀, y₁, y₂ stand at the same distance h from each other, it is

$$\frac h3\,(y_0 + 4y_1 + y_2)$$

(The next section shows it in four lines. The whole width is 2h, so h/3 is the L/6 from above.) So for every curve that *is* a parabola the rule is exact, however few readings you have.

Now a surprise. Try it on x³ from 0 to 2, with h = 1:

$$\tfrac13\,(0 + 4 \cdot 1 + 8) = 4$$

And the true value is 2⁴/4 = 4. The rule was built from squares, and it gets cubes right as well. The reason is balance. A cube that is centred in the middle has as much area below the axis on one side as above it on the other, and the rule sees the same: its two outer readings cancel.

And the barrel itself? If the *staves* are bent like a parabola, then the area of the cut is π times the square of that, and a fourth power gets in. The exact volume is then 303.0 litres. The rule says 304.8. It is off by six parts in a thousand, with three measurements.

And the merchant? Kepler found, to his surprise, that the stick was not a bad judge. The barrels of Austria had nearly the shape that holds the most for a given length of the stick. Near a maximum a small change of the shape hardly changes the volume (lesson 9.11), so one length was enough. For barrels of another shape it is not.

For almost every solid from school the rule is even exact, because their cuts grow at most like a square. A cone of height H on a base G has the cuts 0, G/4 and G, so its volume is H/6 · (0 + G + G) = GH/3 ✓. A ball of radius r has the cuts 0, πr², 0 over a length of 2r, so 2r/6 · 4πr² = $$\tfrac43$$πr³ ✓.

### Step 3: Many strips

Over a long stretch one parabola is not enough. So cut the stretch into n strips of width h, take them in *pairs*, and lay a parabola over each pair. A reading in the middle of a pair counts 4. A reading at the edge between two pairs belongs to both, so it counts 1 + 1 = 2. Only the first and the last count 1:

$$\begin{aligned} S_n &= \tfrac h3\,\bigl(y_0 + 4y_1 + 2y_2 + 4y_3 \\ &\qquad + \dots + 4y_{n-1} + y_n\bigr) \end{aligned}$$

This is **Simpson's rule**. n must be even. The **trapezoid rule** for the same readings is

$$T_n = h\,\bigl(\tfrac12 y_0 + y_1 + y_2 + \dots + y_{n-1} + \tfrac12 y_n\bigr)$$

Try both on something you know: the area under 1/x from 1 to 2 is ln 2 = 0.693147. Four strips, h = 0.25:

| x | 1 | 1.25 | 1.5 | 1.75 | 2 |
| --- | --- | --- | --- | --- | --- |
| 1/x | 1 | 0.8 | 0.6667 | 0.5714 | 0.5 |

$$\begin{aligned} T_4 &= 0.25\,(0.5 + 0.8 + 0.6667 \\ &\qquad + 0.5714 + 0.25) = 0.69702 \\[4pt] S_4 &= \tfrac{0.25}{3}\,(1 + 3.2 + 1.3333 \\ &\qquad + 2.2857 + 0.5) = 0.69325 \end{aligned}$$

The same five readings and the same work. The first misses by 0.0039, the second by 0.0001. Only the weights are different.

You do not even need the weights if you have a T with half as many strips. Then (4T₂ₙ − Tₙ)/3 is the same as S₂ₙ (Problem 13).

### Step 4: How fast the miss shrinks

Double the strips, and look at the misses for ln 2:

| strips | trapezoid | midpoint | Simpson |
| --- | --- | --- | --- |
| 2 | 0.0152 | −0.0074 | 0.0013 |
| 4 | 0.0039 | −0.0019 | 0.00011 |
| 8 | 0.00097 | −0.00049 | 0.0000074 |
| 16 | 0.00024 | −0.00012 | 0.0000005 |

Go down a column. In the first two each line is a quarter of the line above. In the last it comes closer and closer to a *sixteenth*. That can be understood without a formula.

A rule is exact for the first few powers. The trapezoid and the midpoint are exact for lines. The first power they get wrong is x². On a small strip of width h, the part of the curve that looks like x² is about as high as h². Its area is about h³. There are 1/h strips on each unit of length. Together: h².

Simpson is exact up to x³. The first power it gets wrong is x⁴. The part is as high as h⁴, its area is h⁵, and all strips together make h⁴. *Halve h, and h² becomes a quarter, h⁴ a sixteenth.*

{% include figure.html name="nu-order" caption="The miss against the number of strips, on scales on which every step is a factor of ten. The steeper the line, the more a further reading is worth. The upper line for Simpson belongs to a curve with an upright edge." %}

### Step 5: A promise in advance

Now put numbers to it. Let K₂ be a number that $$\lvert f''\rvert$$ does not exceed between a and b, and K₄ such a number for the fourth derivative. Then the miss is

| rule | at most |
| --- | --- |
| midpoint | $$\dfrac{(b - a)\,h^2}{24}\,K_2$$ |
| trapezoid | $$\dfrac{(b - a)\,h^2}{12}\,K_2$$ |
| Simpson | $$\dfrac{(b - a)\,h^4}{180}\,K_4$$ |

You see the 2 to 1 of Step 1 again. And you see *what* counts: a trapezoid does not care how high or how steep a curve is, but only how strongly it bends.

Use it on a function without an antiderivative, $$f(x) = e^{-x^2}$$ from 0 to 1. The readings at 0, ¼, ½, ¾, 1 are 1, 0.93941, 0.77880, 0.56978 and 0.36788.

$$\begin{aligned} S_4 &= \tfrac{1}{12}\,\bigl(1 + 4 \cdot 0.93941 + 2 \cdot 0.77880 \\ &\qquad + 4 \cdot 0.56978 + 0.36788\bigr) \\ &= 0.74686 \end{aligned}$$

How good is that? The fourth derivative is (16x⁴ − 48x² + 12) $$e^{-x^2}$$. It is largest at 0, with 12. So the miss is at most

$$\frac{1 \cdot 0.25^4}{180} \cdot 12 = 0.00026$$

The area lies between 0.7466 and 0.7472. You know that for certain, and you never needed a formula for the area. (With more strips one gets 0.746824. The true miss was 0.00003. A bound is allowed to be careful.)

The other way round, the table tells how many strips you need. To be sure of six decimals of this area, the trapezoid rule needs about 580 strips, Simpson 20. You will calculate one such case in Problem 4.

### Step 6: Let two runs judge each other

Often nobody can say what the fourth derivative is. The function is a program, or a table. There is a way out, and it is used in every serious program for integrals. Calculate twice, once with n and once with 2n strips. (The old readings can be used again.)

If all is well, the miss of the second run is a sixteenth of the miss of the first. So the *difference* between the two is fifteen sixteenths of the first miss, and that is fifteen times the second. Turn it round:

$$\begin{aligned} \text{true value} - S_{2n} &\approx \frac{S_{2n} - S_n}{15} \\[6pt] \text{true value} - T_{2n} &\approx \frac{T_{2n} - T_n}{3} \end{aligned}$$

For ln 2: S₄ − S₂ = 0.69325 − 0.69444 = −0.00119. A fifteenth of it is −0.00008, so S₄ should be too large by 0.00008. It is too large by 0.00011.

But "if all is well" is a condition. Test it. Do *three* runs, and divide the first difference by the second. If the quotient is near 16 (for trapezoids near 4), all is well. If it is not, the curve has something that the rule does not know about:

| quotient (Simpson) | what is behind it |
| --- | --- |
| near 16 | a smooth curve: divide by 15 |
| near 2.8 | an upright edge, as at the end of √x |
| jumps about, signs change | a corner or a jump inside |
| no pattern, tiny numbers | noise or rounding: stop |

Example 3 is about somebody who divided by 15 without looking.

### Step 7: Repair the curve before you refine the strips

If the quotient is wrong, more strips are the most expensive way out. Look for the place, and take it away.

- **A corner or a jump.** Cut there, and treat the two sides as two integrals. A tariff changes at 10 o'clock: one integral to 10, one from 10.
- **An upright edge.** Change the ruler. For √(1 − x²) put x = sin θ, as in [lesson 10.7](/math/integral-calculus/trigonometric-integrals-and-substitutions/), and the edge is gone.
- **A narrow peak.** Spend the strips there. A few wide ones elsewhere are enough. (Programs do this by themselves. They halve only those strips in which the two runs disagree. This is called **adaptive quadrature**.)
- **Noise.** Finer strips and parabolas do not help against wrong readings. Use the trapezoid rule and better instruments.

*Quadrature* is the old word for finding an area. Papers use it to this day for every rule of this kind.

### Step 8: Over full periods use the simplest rule

There is one large family of functions for which all of this is turned upside down. Integrate 1/(5 + 3 cos θ) over a full turn. The true value is π/2 = 1.570796.

| strips | trapezoid | Simpson |
| --- | --- | --- |
| 4 | 1.610066 | 1.492257 |
| 8 | 1.571275 | 1.558345 |
| 16 | 1.5707964 | 1.570637 |

The plain trapezoid rule wins, and by far. With 16 readings it has seven digits. What is going on?

The miss of the trapezoid rule comes from the bend, strip by strip. Add up "bend times width" along the way. By the fundamental theorem that is the *change of the slope*, f′(b) − f′(a). So to a very good approximation

$$T_n - \int_a^b f\,dx \approx \frac{h^2}{12}\,\bigl(f'(b) - f'(a)\bigr)$$

Only the slopes at the two *ends* count. What the curve gets wrong in its valleys it makes good on its hills. And over a full period the slope at the end is the same as at the start. The bracket is 0, and if the curve is smooth all the way round, what is left shrinks faster than any power of h. Simpson mixes this excellent sum with a poorer one from half as many strips, and spoils it.

This is why three strips were enough for the pendulum in lesson 10.7. The length of an ellipse, the energy of an alternating current, the mean over a day or over a turn: over full periods take equal strips and equal weights. Two conditions belong to this. The curve has no corner and no jump: for $$\lvert\sin\theta\rvert$$, the current behind a rectifier, the miss only falls to a quarter each time, as usual. And each wave gets several strips. Problem 8 shows what happens if it gets one.

For all other functions the formula is a present. If you know the two slopes, take the right side off, and the trapezoid rule becomes as good as Simpson. For ln 2 with four strips, f′ goes from −1 to −¼. The correction is $$\tfrac{0.0625}{12} \cdot 0.75 = 0.0039$$, and 0.69702 − 0.00391 = 0.69311.

{% include viz.html type="function-plot" family="roofs" caption="Choose a curve and a rule, and raise the number of strips. The caption compares the miss with the one for half as many strips. Look for 4, for 16, and for the curves that refuse." %}

### Step 9: The rule should look like the curve

A parabola is not holy. Behind every rule stands an opinion: *between two readings the curve looks like this.* Level, straight, a parabola. If you know better, build a better rule.

The level of a drug in the blood falls by the same factor in equal times. Between two readings y₀ and y₁ it is not a line but a decaying exponential. The area under that is known: height difference divided by the rate, and the rate is ln(y₀/y₁)/h. So

$$\text{area of the strip} = h \cdot \frac{y_0 - y_1}{\ln(y_0/y_1)}$$

For such a curve this rule is exact with two readings, where the trapezoid is always too large. Drug trials are evaluated with it (Problem 7), and the paper at the end uses the same thought for light.

## Where the formula comes from

**The 1, 4, 1.** Put the middle reading at 0 and the two others at −h and h. The parabola is y = A + Bx + Cx². Its area from −h to h is 2Ah + ⅔Ch³. The term with B cancels. Now the readings: y₁ = A, and y₀ + y₂ = 2A + 2Ch². So Ch² = ½(y₀ + y₂) − y₁. Put it in:

$$\begin{aligned} 2h\left(A + \tfrac13 Ch^2\right) &= 2h\left(y_1 + \tfrac{y_0 + y_2}{6} - \tfrac{y_1}{3}\right) \\[4pt] &= \frac h3\,(y_0 + 4y_1 + y_2) \end{aligned}$$

A further term Dx³ changes neither the area nor y₀ + y₂. So the rule is exact for cubics.

**The miss of one trapezoid.** Take a strip from 0 to h. Integrate the bend with the weight ½x(h − x), a small hill that is 0 at both ends. By parts, twice ([lesson 10.6](/math/integral-calculus/integration-by-parts/)):

$$\begin{aligned} & \int_0^h \tfrac12 x(h - x)\,f''(x)\,dx \\[4pt] &\quad = 0 - \int_0^h \left(\tfrac h2 - x\right)f'(x)\,dx \\[4pt] &\quad = \tfrac h2\,\bigl(f(h) + f(0)\bigr) - \int_0^h f(x)\,dx \end{aligned}$$

On the right stands "trapezoid minus area", the miss. Exactly, without any "about". On the left stands the bend, weighted with a hill whose area is h³/12. If f″ never exceeds K₂, the miss is at most h³/12 · K₂. With (b − a)/h strips it is at most (b − a)h²/12 · K₂ ✓. And since the weight is nowhere negative, the miss of the strip is h³/12 times *some* value of f″ in it. Add these values, each times h, and you have a sum for the integral of f″. That is f′(b) − f′(a), the formula of Step 8.

**The 24 of the midpoint.** Again one example gives the number. Take x² from −h/2 to h/2. Its bend is 2 everywhere. The midpoint reads 0, and the area is h³/12. So the rule is too small by h³/24 times the bend. The trapezoid is too large by h³/12 times the bend, twice as much and on the other side. That is the pair of Step 1 ✓.

**The 180.** With two rounds more the same method works for Simpson's rule, with a weight for the fourth derivative that has one sign as well. If you accept this, one example gives the number. Take x⁴ from −h to h. Its fourth derivative is 24 everywhere. The rule says h/3 · 2h⁴ = ⅔h⁵, the truth is ⅖h⁵. The miss is 4h⁵/15 = 24 · h⁵/90. So a pair of strips misses by h⁵/90 times the fourth derivative. A pair is 2h long, and that makes h⁴/180 for each unit of length ✓.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** A rule replaces the curve by something whose area you know. 1, 4, 1 is the parabola, and the weights add up to the width. How fast the miss shrinks follows from the first power that the rule gets wrong. If you doubt a formula, test it on 1, x, x² and x³. If you doubt a result, calculate it twice.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: How deep does the ferry sink?

A small ferry is 80 metres long. For the loading plan the captain wants one number: how many tonnes push the ship one centimetre deeper? For that you need the area of the slice that the water surface cuts out of the ship. The yard's drawing gives half the width at this level, every 10 metres from bow to stern:

| x in m | 0 | 10 | 20 | 30 | 40 |
| --- | --- | --- | --- | --- | --- |
| half width | 0 | 4.1 | 6.6 | 7.9 | 8.4 |

| x in m | 50 | 60 | 70 | 80 |
| --- | --- | --- | --- | --- |
| half width | 8.4 | 8.0 | 6.3 | 3.0 |

**Asked.** (a) The area. (b) How sure is it? (c) The tonnes for each centimetre, in sea water of 1.025 tonnes per cubic metre, and how much deeper the ship lies with twelve trucks of 18 tonnes.

**Plan.** Nine readings are eight strips, an even number, so Simpson's rule works. For (b) use every second reading as well and compare.

**Work.** (a) First sort the readings by their weights. That is safer than writing 1, 4, 2, 4 … in a row.

- once: 0 + 3.0 = 3.0
- four times: 4.1 + 7.9 + 8.4 + 6.3 = 26.7
- twice: 6.6 + 8.4 + 8.0 = 23.0

Together 3.0 + 106.8 + 46.0 = 155.8. Times h/3, and times 2 for both halves of the ship:

$$A = 2 \cdot \tfrac{10}{3} \cdot 155.8 = 1{,}039 \text{ m}^2$$

{% include figure.html name="nu-ferry" caption="The slice that the water cuts out of the ferry, seen from above. Nine stations, eight strips, four parabolas on each side." %}

(b) With every second station, h = 20: 0 + 4 · (6.6 + 8.0) + 2 · 8.4 + 3.0 = 78.2, and 2 · $$\tfrac{20}{3}$$ · 78.2 = 1,043. The difference is 4. May you divide it by 15? First do the third run of Step 6. With h = 40 there are three readings, and 2 · $$\tfrac{40}{3}$$ · (0 + 4 · 8.4 + 3.0) = 976. The first difference is 67, the second −4, and the quotient is about −17. That is nowhere near 16: with stations 40 metres apart the rule does not see the shape of the bow yet. So the fifteenth is not allowed, and the careful estimate is the whole difference, 4 square metres. Even so the rule is not the weak point. The tape is: if each half width may be off by 5 centimetres, the area may be off by 2 · 80 · 0.05 = 8 square metres. (Trapezoids give 1,024. They cut off every curve on the inside, and that is 1½ per cent.)

(c) One centimetre deeper displaces 1,039 · 0.01 = 10.4 cubic metres of water. That is 10.6 tonnes. Twelve trucks weigh 216 tonnes, and 216/10.6 is 20 centimetres.

**Close.** The box around the slice is 80 by 16.8 metres, 1,344 square metres. The slice fills 77 per cent of it, which is plausible for a ferry with a sharp bow ✓. This is how it was done in shipyards before there were computers. The weights stand in a column next to the readings, and one adds.

### Example 2: Your move. How much blood does a heart pump?

You cannot look into a beating heart with a measuring jug. But you can inject 8 milligrams of a harmless dye into a vein in front of it, and measure behind it how much dye is in the blood. If a flow of Q litres per second carries the dye past the instrument, then all of the dye passes: Q times the area under the concentration is 8 milligrams.

| t in s | 0 | 3 | 6 | 9 | 12 |
| --- | --- | --- | --- | --- | --- |
| mg per litre | 0 | 1.2 | 4.9 | 8.0 | 7.4 |

| t in s | 15 | 18 | 21 | 24 |
| --- | --- | --- | --- | --- |
| mg per litre | 5.0 | 2.9 | 1.6 | 0.9 |

- (a) Find the area from 0 to 24 seconds with Simpson's rule, and judge it with every second reading.
- (b) After 24 seconds the first dye comes round for the second time, and the readings are useless. How does the curve go on, if the blood carried only fresh dye? Estimate the missing tail.
- (c) How many litres does the heart pump in a minute?
- (d) What would you get without the tail? Why is this mistake always on the same side?

<details class="check" markdown="1">
<summary>Part (a): the readings</summary>

Once: 0 + 0.9 = 0.9. Four times: 1.2 + 8.0 + 5.0 + 1.6 = 15.8. Twice: 4.9 + 7.4 + 2.9 = 15.2.

$$S_8 = \tfrac33\,(0.9 + 63.2 + 30.4) = 94.5$$

in milligram seconds per litre. With h = 6: 2 · (0.9 + 4 · (4.9 + 2.9) + 2 · 7.4) = 93.8. The difference is 0.7. A third run with h = 12 gives 4 · (4 · 7.4 + 0.9) = 122, so the quotient of the differences is about −40 and not 16. Three readings do not see the hill. So do not divide by 15. Take the whole 0.7 as the uncertainty. It is less than 1 per cent, about what the readings themselves are worth.

</details>

<details class="check" markdown="1">
<summary>Part (b): the tail</summary>

Look at the end: 2.9, 1.6, 0.9. Each value is about 0.56 times the one before. That is a decay with the rate ln(1.6/0.9)/3 = 0.192 per second. The area under such a tail is its first height divided by the rate:

$$\frac{0.9}{0.192} = 4.7$$

{% include figure.html name="nu-heart" caption="The dye behind the heart. The readings end at 24 seconds. The tail is not measured but continued, because its law is known." %}

</details>

<details class="check" markdown="1">
<summary>Part (c): the heart</summary>

The whole area is 94.5 + 4.7 = 99.2. So Q = 8/99.2 = 0.0806 litres per second. In a minute that is 4.8 litres. An adult at rest has about five.

</details>

<details class="check" markdown="1">
<summary>Part (d): without the tail</summary>

8/94.5 · 60 = 5.1 litres, 5 per cent too much. The tail is always positive. Whoever leaves it out divides by an area that is too small, and every heart looks stronger than it is. In medicine that is the dangerous side.

**Answer:** (a) 94.5. (b) 4.7. (c) 4.8 litres a minute. (d) 5.1; the area is always too small.

</details>

### Example 3: Off the usual path. A spreadsheet that cannot do a circle

An engineering office has written a sheet for areas: put in readings, get Simpson's rule for n and for 2n strips, and the estimate "difference divided by 15" as the uncertainty. Before it is used for real tunnels, somebody tests it with a shape that everybody knows. A quarter of a circle with the radius 1, times 4, must be π:

$$4\int_0^1\sqrt{1 - x^2}\,dx$$

| strips | 8 | 16 | 32 |
| --- | --- | --- | --- |
| Simpson | 3.12119 | 3.13440 | 3.13905 |

**The wrong turn.** "Difference of the last two: 0.00465. Divided by 15: 0.0003. So the area is 3.1391, give or take 0.0003." The sheet prints this with a green tick. But π is 3.14159, and the last number misses it by 0.0025. That is *eight times* the uncertainty that was promised.

**How to notice.** Do not look at the last difference only. The first is 3.13440 − 3.12119 = 0.01321. The quotient is 0.01321/0.00465 = 2.84. It should have been 16. The 15 comes from the 16, so it has no right to be here.

**Why.** At x = 1 the circle comes down vertically. No parabola can do that.

{% include figure.html name="nu-quarter" caption="Two parabolas under a quarter circle. The first one, from 0 to 0.5, cannot be told from the arc. The second one swings out above it and then cuts off a piece at the upright edge." %}

**Repair one, with the quotient that is there.** If each miss is 1/2.84 of the one before, then the rest after the last run is the last difference divided by 2.84 − 1:

$$3.13905 + \frac{0.00465}{1.84} = 3.14158$$

From the same three numbers. The rule for the uncertainty is always "difference divided by (quotient − 1)". The 15 and the 3 are special cases.

**Repair two, at the root.** Put x = sin θ. The integral becomes $$4\displaystyle\int_0^{\pi/2}\cos^2\theta\,d\theta$$. Now take the *trapezoid* rule with two strips, θ = 0, π/4, π/2. The readings are 4, 2 and 0:

$$\frac\pi4\,(2 + 2 + 0) = \pi$$

Two strips, and exact. The slope of cos² is 0 at both ends (Step 8).

**Close.** The office kept the sheet and added one line. It does three runs and shows the quotient in red if it is not between 12 and 20. A test with a known answer had cost ten minutes.

## What people get wrong

1. **An odd number of strips.** Simpson needs pairs. With nine strips one is left over. *How to notice:* count the strips and not the readings. Nine readings are fine, nine strips are not. (Repair: a trapezoid for the last strip, or better readings.)
2. **Losing the pattern.** 1, 4, 2, 4, 2, 4, 1. *How to notice:* add up the weights. Times h/3 they must give b − a. For a constant function the rule must be right.
3. **Dividing by 15 without a third run.** *How to notice:* the quotient of the differences (Example 3).
4. **Simpson over a corner.** The parabola swings to both sides of the corner, and the result can be worse than with trapezoids. *How to notice:* draw the curve, or look for signs that change. Cut at the corner.
5. **Believing that the readings see everything.** A peak between two readings does not exist for any rule. *How to notice:* you cannot, from the readings. You have to know the process. (Problem 8 is about a machine that switches on and off.)
6. **Finer strips against noise.** The trapezoid rule averages errors of the readings away. Subtracting T from 4T magnifies them. *How to notice:* the quotient has no pattern any more.
7. **Confusing the miss with its bound.** "At most 0.0003" does not mean 0.0003. *How to notice:* the largest bend occurs at one place, and the bound pretends that it is everywhere.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Use three readings (two strips) and the weights 1, 4, 1. Then compare with the true value.

- (a) $$\displaystyle\int_0^4(x^2 - 3x + 5)\,dx$$
- (b) $$\displaystyle\int_1^3 x^3\,dx$$
- (c) $$\displaystyle\int_0^2 x^4\,dx$$
- (d) In (c) the fourth derivative is the same everywhere. Does the formula of Step 5 give the miss exactly?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) h = 2. The readings are 5, 3, 9. $$\tfrac23(5 + 12 + 9) = \tfrac{52}{3}$$. True: 64/3 − 24 + 20 = 52/3 ✓.

(b) h = 1. The readings are 1, 8, 27. $$\tfrac13(1 + 32 + 27) = 20$$. True: (81 − 1)/4 = 20 ✓.

(c) h = 1. The readings are 0, 1, 16. $$\tfrac13(0 + 4 + 16) = 6.667$$. True: 32/5 = 6.4. The rule is too large by 0.267.

(d) The fourth derivative is 24. (2 · 1⁴/180) · 24 = 0.267. Yes, exactly.

**Check.** For (c) count from the middle, with u = x − 1. Then x⁴ = 1 + 4u + 6u² + 4u³ + u⁴, and only u⁴ is beyond the rule. It has the readings 1, 0, 1, so the rule gives ⅔ for it. Its area from −1 to 1 is only ⅖, because it stays close to 0 for most of the way. ⅔ − ⅖ = 0.267, too large ✓.

**Answer:** (a) 52/3, exact. (b) 20, exact. (c) 6.667 instead of 6.4. (d) Yes.

</details>

**2.** $$\displaystyle\int_0^2\sqrt{1 + x^3}\,dx$$ has no formula. Find T₄ and S₄, and then judge S₄ with S₂.

<details class="check" markdown="1">
<summary>Solution</summary>

The readings at 0, 0.5, 1, 1.5, 2 are 1, 1.06066, 1.41421, 2.09165 and 3.

T₄ = 0.5(0.5 + 1.06066 + 1.41421 + 2.09165 + 1.5) = 3.2833.

S₄ = (0.5/3)(1 + 4 · 1.06066 + 2 · 1.41421 + 4 · 2.09165 + 3) = 3.2396.

S₂ = (1/3)(1 + 4 · 1.41421 + 3) = 3.2190.

The difference is 0.0207, and a fifteenth of it is 0.0014. So the value should lie near 3.241.

**Check.** With 64 strips one gets 3.2413 ✓. The curve bends upwards, so T must be too large ✓.

**Answer:** T₄ = 3.2833, S₄ = 3.2396, with a miss of about 0.0014, so 3.241.

</details>

**3.** Simpson's rule was used on four functions from 0 to 1. One is smooth, one has an upright edge at 0, one has a corner and one has a jump. Which is which? Give the best value you can, or say what must be done.

| strips | A | B | C | D |
| --- | --- | --- | --- | --- |
| 8 | 0.6631 | 0.2917 | 0.7083 | 0.693155 |
| 16 | 0.6654 | 0.2896 | 0.7292 | 0.693148 |
| 32 | 0.6662 | 0.2901 | 0.6979 | 0.693147 |

<details class="check" markdown="1">
<summary>Solution</summary>

Differences first.

A: 0.0023 and 0.0008. The quotient is 2.9, with the same sign. That is the upright edge. The rest is 0.0008/1.9 = 0.0004, so about 0.6666.

B: −0.0021 and 0.0005. The sign changes, and the differences are small. A corner. Cut there.

C: 0.0209 and −0.0313. The sign changes, and the difference *grows*. A jump. Cut there, and until then trust nothing.

D: −0.000007 and −0.000001. As far as the digits show, the quotient is large. That is the smooth one: 0.693147.

**Check.** The four functions were √x with the area 2/3 = 0.6667, $$\lvert x - 0.3\rvert$$ with 0.29, a step from 0 to 1 at 0.3 with 0.7, and 1/(1 + x) with ln 2 ✓.

**Answer:** A edge, 0.6666. B corner. C jump. D smooth, 0.693147.

</details>

**4.** You need the area under $$e^{-x}$$ from 0 to 2 and must *guarantee* a miss below 0.000001. How many strips does the trapezoid rule need, how many Simpson?

<details class="check" markdown="1">
<summary>Solution</summary>

All derivatives of $$e^{-x}$$ have the size $$e^{-x}$$, and that is at most 1 here. So K₂ = K₄ = 1.

Trapezoid: 2h²/12 ≤ 10⁻⁶ gives h ≤ 0.00245, and 2/h is 816.5. So 817 strips.

Simpson: 2h⁴/180 ≤ 10⁻⁶ gives h⁴ ≤ 0.00009, h ≤ 0.0974, and 2/h is 20.5. The next even number is 22.

**Check.** 22 strips: h = 0.0909, and 2 · 0.0909⁴/180 = 7.6 · 10⁻⁷ ✓.

**Answer:** 817 and 22.

</details>

**5.** Repair a trapezoid sum with two slopes. For 1/(1 + x²) from 0 to 1, calculate T₄, then take off $$\tfrac{h^2}{12}(f'(1) - f'(0))$$. The true value is π/4. What do you find?

<details class="check" markdown="1">
<summary>Solution</summary>

The readings at 0, ¼, ½, ¾, 1 are 1, 0.941176, 0.8, 0.64 and 0.5. T₄ = 0.25 · (0.5 + 0.941176 + 0.8 + 0.64 + 0.25) = 0.782794.

f′(x) = −2x/(1 + x²)². So f′(0) = 0 and f′(1) = −½. The correction is (0.0625/12) · (−½) = −0.002604. Taking it off:

$$0.782794 + 0.002604 = 0.785398$$

π/4 = 0.785398. All six digits are right, from five readings.

**Check.** The slope falls in total, so the curve bends down on the whole, and T is too small ✓.

**Answer:** T₄ = 0.782794, repaired 0.785398.

</details>

### In the wild

**6.** A dam for a road is 10 metres wide at the top. Its sides fall by 1 metre for every 2 metres outwards. Where the dam is H metres high, its cut has the area 10H + 2H². On a stretch of 60 metres the height grows evenly from 2 to 8 metres. The builder is paid by the cubic metre.

- (a) In many contracts the volume is "mean of the two end areas times length". What does that give?
- (b) Use the cut in the middle as well. Why is the result exact?
- (c) A cubic metre costs 14 euros. How much is at stake?
- (d) The two sides agree on more cuts, at equal distances, and on trapezoids. How many pieces bring the excess below 1 per cent?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The end areas are 20 + 8 = 28 and 80 + 128 = 208 square metres. 60 · 118 = 7,080 cubic metres.

(b) In the middle H = 5 and the area is 50 + 50 = 100. (60/6)(28 + 400 + 208) = 6,360 cubic metres. H is a line in x, so the area is a polynomial of degree 2 in x, and for those the rule is exact.

(c) 720 cubic metres, 11 per cent too much, 10,080 euros on 60 metres of road.

{% include figure.html name="nu-dam" caption="Left: the cuts at the two ends and in the middle. Right: the area of the cut along the road. The straight roof of the contract lies above the curve everywhere." %}

(d) The bend of the area is the same everywhere. So the excess goes exactly with 1/n²: 720/n². It must be below 63.6, so n² > 11.3, and n = 4.

**Check.** With n = 2 the pieces give 30 · 64 + 30 · 154 = 6,540, and that is 180 = 720/4 too much ✓.

**Answer:** (a) 7,080 m³. (b) 6,360 m³. (c) 720 m³, about 10,000 euros. (d) 4 pieces.

</details>

**7.** After an injection of an antibiotic the level in the blood is measured.

| t in h | 0 | 2 | 4 | 8 | 12 |
| --- | --- | --- | --- | --- | --- |
| mg per litre | 40 | 24.3 | 14.7 | 5.4 | 2.0 |

The area under this curve decides about the dose. Note that the readings are not equally spaced.

- (a) Find the area with trapezoids, piece by piece.
- (b) Why is it too large? Derive the rule of Step 9 for one piece, and use it.
- (c) The rule of (b) is wrong for a piece in which the level *rises*, for example after a tablet. Why does it fail completely if a reading is 0?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 2 · 32.15 + 2 · 19.5 + 4 · 10.05 + 4 · 3.7 = 64.3 + 39.0 + 40.2 + 14.8 = 158.3 mg · h per litre.

(b) A decay bends upwards. The straight roof lies above it. In a piece of length h the level is y₀$$e^{-kx}$$ with y₁ = y₀$$e^{-kh}$$, so k = ln(y₀/y₁)/h. The area is (y₀ − y₁)/k = h(y₀ − y₁)/ln(y₀/y₁).

| piece | area |
| --- | --- |
| 0 to 2 | 2 · 15.7/0.4984 = 63.0 |
| 2 to 4 | 2 · 9.6/0.5026 = 38.2 |
| 4 to 8 | 4 · 9.3/1.0014 = 37.1 |
| 8 to 12 | 4 · 3.4/0.9933 = 13.7 |

Together 152.0. The trapezoids are 4 per cent too large, and most of that comes from the two long pieces.

(c) During a rise the drug is flowing in and being broken down at the same time, and that is not an exponential. The curve bends down there, so the line is the better guess. And for y₁ = 0 the logarithm is infinite and the area 0: a decay never reaches 0. In drug trials the two rules are therefore mixed: lines while the level rises, logarithms while it falls.

**Check.** The data were made with 40$$e^{-0.25t}$$. The true area is 160(1 − e⁻³) = 152.0 ✓.

**Answer:** (a) 158.3. (b) 152.0. (c) A rise is no decay, and ln(y₀/0) does not exist.

</details>

**8.** The motor of a refrigerator draws 120 watts for 5 minutes, then rests for 10, and so on all day. A meter reads the power at fixed times.

- (a) How much energy does it use in a day?
- (b) The meter reads every 15 minutes, and the first reading falls into a run of the motor. What does the trapezoid rule say? What if the first reading falls into a pause?
- (c) Step 8 said that the trapezoid rule is excellent for periodic functions. What has gone wrong?
- (d) What happens with a reading every 5 minutes? Every 7 minutes?
- (e) Somebody proposes: one reading in each quarter of an hour, but at a *random* moment of it. Why does this help?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A third of the time: 40 watts on average. 0.04 · 24 = 0.96 kilowatt-hours.

(b) Every reading sees the same moment of the cycle. Always 120 watts: 2.88 kilowatt-hours, three times too much. Or always 0, and the meter reports nothing.

{% include figure.html name="nu-fridge" caption="Above: a reading every 15 minutes, always at the same moment of the cycle. Below: one reading at a random moment of each quarter of an hour. A third of them hit a run." %}

(c) Step 8 is about many strips in *one* period. Here a strip is exactly as long as the period. So all readings are one and the same reading. (The function also jumps, but that is not the point. A smooth wave would be read just as wrongly.)

(d) Every 5 minutes: one of three readings hits the run, 40 watts, correct. Every 7 minutes: the readings fall 7 minutes later in the cycle each time, at 0, 7, 14, 6, 13, 5, 12, 4 … So after 15 readings every minute of the cycle has had its turn once. Five of fifteen hit the run: correct as well.

(e) Each reading then has the chance 1/3 to hit the run, whatever the machine does. Single readings are still wrong, but they are wrong in both directions, and over 96 readings that averages out. The error becomes jitter instead of an offset (lesson 10.1, Step 7).

**Check.** Mean power times 24 hours: 120/3 · 24 = 960 watt-hours ✓.

**Answer:** (a) 0.96 kWh. (b) 2.88 kWh or 0. (c) The step equals the period. (d) Both are correct. (e) It turns a fixed error into a random one that averages out.

</details>

**9.** The metre was once defined so that the way from the pole to the equator is 10,000 kilometres (Problem 6 of lesson 6.1). Today we know the Earth as an ellipse with the half axes a = 6,378.137 and b = 6,356.752 kilometres. The way is

$$\int_0^{\pi/2}\sqrt{a^2\sin^2\theta + b^2\cos^2\theta}\,d\theta$$

- (a) Use the trapezoid rule with a single strip.
- (b) Use two strips. The reading at 45° is $$\sqrt{\tfrac12(a^2 + b^2)}$$ = 6,367.4535.
- (c) With 100 strips one gets 10,001.96548. How good were (a) and (b)? Why?
- (d) By how much did the surveyors of the 1790s miss their goal, for each metre?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) (π/2) · ½(6,378.137 + 6,356.752) = (π/2) · 6,367.4445 = 10,001.958.

(b) (π/4) · (½ · 6,378.137 + 6,367.4535 + ½ · 6,356.752) = (π/4) · 12,734.898 = 10,001.965.

(c) With two readings the miss is 7 metres on ten thousand kilometres. With three it is less than a metre. The function has a period of π, it is symmetrical, and its slope is 0 at the pole and at the equator. So this is the case of Step 8, and since the ellipse is nearly a circle there is hardly anything left to miss.

(d) 1.965 km on 10,000 km is 0.0197 per cent. The metre is about 0.2 millimetres too short.

**Check.** The result lies between (π/2) · b = 9,985 and (π/2) · a = 10,019 ✓.

**Answer:** (a) 10,001.958 km. (b) 10,001.965 km. (c) Right to 7 m and to less than 1 m, because the slopes at both ends are 0. (d) 0.2 mm.

</details>

**10.** A program looks for 20 sick patients among many healthy ones. The *precision* is the share of real cases among its alarms, the *recall* the share of the 20 that it has found. At one setting it has 5 real cases and 5 false alarms, at the next 10 real cases and 30 false alarms. Programs are often compared by the area under the curve of precision against recall.

- (a) Give precision and recall at both settings. Which area does a trapezoid give for this piece?
- (b) Between the two settings each further real case comes with 5 false alarms. Give the precision when x further cases have been found. Is it a straight line?
- (c) Calculate the true area of the piece.
- (d) How far off is the trapezoid, how far a parabola through the middle?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The recall goes from 0.25 to 0.5, the precision from 0.5 to 0.25. The trapezoid is 0.25 · 0.375 = 0.0938.

(b) 5 + x real cases and 5 + 5x false alarms give the precision (5 + x)/(10 + 6x). At x = 2.5 it is 7.5/25 = 0.30 and not 0.375. The curve sags.

(c) The recall is (5 + x)/20, so its width is dx/20. The fraction is as heavy above as below ([lesson 10.8](/math/integral-calculus/integrating-rational-functions/)):

$$\begin{aligned} & \frac{1}{20}\int_0^5\frac{5 + x}{10 + 6x}\,dx \\[4pt] &\quad = \frac{1}{20}\int_0^5\left(\frac16 + \frac{10}{3} \cdot \frac{1}{10 + 6x}\right)dx \\[4pt] &\quad = \frac{1}{20}\left(\frac56 + \frac59\ln 4\right) = 0.0802 \end{aligned}$$

{% include figure.html name="nu-recall" caption="Precision against recall between two settings of the program. The straight line promises results that no setting can deliver." %}

(d) The trapezoid is 17 per cent too large. Simpson with the middle: (0.25/6)(0.5 + 1.2 + 0.25) = 0.0813, 1.3 per cent too large.

**Check.** The true area lies between 0.25 · 0.25 = 0.0625 and 0.25 · 0.5 = 0.125 ✓.

**Answer:** (a) 0.0938. (b) (5 + x)/(10 + 6x), no line. (c) 0.0802. (d) 17 per cent; 1.3 per cent.

</details>

### Stretch

**11.** So far the places of the readings were given. If you may *choose* them, you can do better. Take the stretch from −1 to 1 and two readings, at −t and t, each with the weight 1.

- (a) Why is this exact for lines, whatever t is?
- (b) For which t is it exact for x²? What about x³?
- (c) Move the rule to the stretch from 1 to 2, and find ln 2 with it. Compare with Simpson, which needs three readings.
- (d) Why can the captain of Example 1 not use this?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A constant c gives 2c, right. For x the two readings cancel, and the area is 0.

(b) 2t² = ⅔, so t = 1/√3 = 0.57735. For x³ the readings cancel again, and the area is 0: exact as well. So two well-chosen readings can do what Simpson does with three.

(c) The middle is 1.5 and half the width 0.5, so the places are 1.5 ± 0.28868, that is 1.21132 and 1.78868. 1/x gives 0.82554 and 0.55907. Each has the weight ½: 0.69231. The miss is −0.0008. Simpson with 1, 1.5 and 2 gives 0.69444 and misses by 0.0013.

(d) The drawing has readings at the stations and nowhere else. For a program that can calculate every value the choice is free. Then this method, named after Gauss, is the usual one.

**Check.** Test the rule in (c) on x from 1 to 2: ½(1.21132 + 1.78868) = 1.5 ✓.

**Answer:** (b) t = 1/√3; also exact for x³. (c) 0.69231. (d) The places are fixed.

</details>

**12.** Why is the trapezoid rule so good over a full turn? Take n equal steps of 2π/n. (Over a full turn the first and the last reading are the same, so all n readings have the weight 2π/n.) The function of Step 8 is a sum of waves, and each has a third of the size of the one before:

$$\begin{aligned} & \frac{1}{5 + 3\cos\theta} \\[4pt] &\quad = \frac14 - \frac{\cos\theta}{6} + \frac{\cos 2\theta}{18} - \frac{\cos 3\theta}{54} + \dots \end{aligned}$$

- (a) Show that the rule is exact for cos kθ and sin kθ if k is 1, 2, …, n − 1. *Hint: the n-th roots of 1, lesson 7.6.*
- (b) What does it give for cos nθ? Compare with Problem 8.
- (c) Predict the miss for the function of Step 8 with 8 strips, and compare with the table there.
- (d) How many strips are needed for twelve decimals?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The readings of cos kθ are the real parts of $$z^0, z^k, z^{2k}, \dots$$ with $$z = e^{2\pi i/n}$$, those of sin kθ the imaginary parts. The step $$q = z^k$$ is not 1 as long as k is not a multiple of n. So the sum is $$\tfrac{q^n - 1}{q - 1}$$, and qⁿ = 1. The sum is 0, and so is the true area.

(b) At all places cos nθ is 1. The rule gives 2π instead of 0. This is the refrigerator: the wave is as long as the step.

(c) All waves up to k = 7 are treated correctly. The first wrong one is k = 8. Its size is ½ · (⅓)⁸ = 0.0000762, times 2π it is 0.000479. The table: 1.571275 − 1.570796 = 0.000479 ✓.

(d) The miss is about π · 3⁻ⁿ. It is below 10⁻¹² if n · ln 3 > ln(3.14 · 10¹²) = 28.8, so n = 27. With an ordinary function the trapezoid rule would need hundreds of thousands.

**Check.** With n = 16: π · 3⁻¹⁶ = 7.3 · 10⁻⁸, and the table has 1.5707964 instead of 1.5707963 ✓.

**Answer:** (b) 2π. (c) 0.000479. (d) 27.

</details>

**13.** *Doubling as a machine.* Let T₁, T₂, T₄, T₈ be trapezoid sums for 1/x from 1 to 2: 0.75, 0.708333, 0.697024, 0.694122.

- (a) Show that (4T₂ₙ − Tₙ)/3 is Simpson's sum S₂ₙ.
- (b) Calculate S₂, S₄ and S₈ from the four numbers.
- (c) The miss of S shrinks by 16 each time. Make a mixture of S₂ₙ and Sₙ in which it cancels, and use it twice.
- (d) The miss of the new column shrinks by 64. Go one step further. How close do you come to ln 2 = 0.693147?
- (e) For which functions does this machine produce rubbish?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Let h be the width of the small strips. T₂ₙ has h at every inner place and h/2 at the ends. Tₙ has 2h at every second place, and h at the ends. In 4T₂ₙ − Tₙ the places that both have get 4h − 2h = 2h, the others 4h, the ends 2h − h = h. Divided by 3 that is h/3 times 1, 4, 2, 4, …, 1 ✓.

(b) S₂ = 0.694444, S₄ = 0.693254, S₈ = 0.693155.

(c) (16S₂ₙ − Sₙ)/15. This gives 0.693175 and 0.693148.

(d) (64 · 0.693148 − 0.693175)/63 = 0.693148. With more digits it is 0.6931475, a miss of 0.0000003 from nine readings of a fraction. T₈ alone misses by 0.001.

(e) For all in which the quotients 4, 16, 64 are wrong: upright edges, corners, jumps, noise. Each column divides by a number that is no longer true, and the last one looks the most precise.

**Check.** The weights in each mixture add up to 1: 4/3 − 1/3, 16/15 − 1/15, 64/63 − 1/63 ✓. They must, or a constant would come out wrong.

**Answer:** (b) 0.694444, 0.693254, 0.693155. (c) 0.693175, 0.693148. (d) To about 3 · 10⁻⁷. (e) For curves that are not smooth, and for noisy readings.

</details>

## In a paper

B. Mildenhall, P. P. Srinivasan, M. Tancik and three co-authors, "NeRF: Representing Scenes as Neural Radiance Fields for View Synthesis", 2020, quoted from the version on arXiv. From some photographs of a scene the method learns to show it from any other side. The scene is stored in a neural network. You ask the network for a point, and it answers with two things: how dense the scene is there, σ, and which colour it has there, c.

**A pixel is an integral.** To colour one pixel, send a ray from the camera into the scene. The light that arrives comes from all the points along the ray. A point counts more if the scene is dense there, and it counts less if there is something in front of it. The paper writes, here with the letters for the direction left out:

$$\begin{aligned} C &= \int_{t_n}^{t_f} T(t)\,\sigma(t)\,c(t)\,dt \\[4pt] T(t) &= \exp\left(-\int_{t_n}^t \sigma(s)\,ds\right) \end{aligned} \qquad (1)$$

T is what is left of the light on its way. It begins with 1 at the near end tₙ and shrinks by the share σ dt in every small step.

> We numerically estimate this continuous integral using quadrature.

You know the word now. The function has no formula, each value costs a run through a network, and every pixel of every picture needs such an integral. So the rule matters.

**The rule.** The paper cuts the ray at places t₁, t₂, …, asks the network there, and takes

$$\begin{aligned} \hat C &= \sum_{i=1}^{N} T_i\,\bigl(1 - e^{-\sigma_i\delta_i}\bigr)\,c_i \\[4pt] T_i &= \exp\Bigl(-\sum_{j=1}^{i-1}\sigma_j\delta_j\Bigr) \end{aligned} \qquad (3)$$

> where $$\delta_i = t_{i+1} - t_i$$ is the distance between adjacent samples.

That is no trapezoid and no Simpson. Where does the 1 − $$e^{-\sigma \delta}$$ come from?

{% include figure.html name="nu-ray" caption="A ray through haze and into a wall. Above: the density at the four samples, each held until the next. Below: what is left of the light, and how much each piece adds to the pixel." %}

**Work it.** Take a ray from t = 2 to 6. Up to t = 4 there is a thin haze with σ = 0.1 and the brightness c = 0.5. At 4 a wall begins, with σ = 10 and c = 0.9. The four samples fall at 2.5, 3.5, 4.2 and 5.5.

- (a) Suppose σ and c are constant on a piece of length δ, and T has the value Tᵢ at its start. Integrate Tσc over the piece. Compare with (3).
- (b) Show that all the weights Tᵢ(1 − $$e^{-\sigma_i\delta_i}$$) together are never more than 1. Why must that be so?
- (c) Calculate Ĉ for the four samples. Then calculate the plain sum, with σᵢδᵢ in place of 1 − $$e^{-\sigma_i\delta_i}$$.
- (d) Calculate C exactly with (1). Where does the difference come from?
- (e) What does the text not say about the last sample, and why is that harmless here?
- (f) The samples are not equally spaced. Each is drawn at random from its own bin. What would go wrong with fixed places? Which problem of this lesson is that?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) In the piece T falls as Tᵢ$$e^{-\sigma s}$$, with s from 0 to δ.

$$\begin{aligned} & \int_0^\delta T_i\,e^{-\sigma s}\,\sigma\,c\,ds \\[4pt] &\quad = T_i\,c\,\Bigl[-e^{-\sigma s}\Bigr]_0^\delta = T_i\,\bigl(1 - e^{-\sigma\delta}\bigr)\,c \end{aligned}$$

That is one term of (3). So the rule is *exact* whenever the scene consists of blocks. It is Step 9: the rule looks like the curve.

(b) Tᵢ$$e^{-\sigma_i\delta_i}$$ is the light at the start of the next piece, Tᵢ₊₁. So each weight is Tᵢ − Tᵢ₊₁, and the sum collapses to 1 − (what is left at the end). A pixel cannot receive more than all of the light.

(c) The δ are 1.0, 0.7 and 1.3.

| i | light left | share stopped | weight |
| --- | --- | --- | --- |
| 1 | 1 | 1 − $$e^{-0.1}$$ = 0.0952 | 0.0952 |
| 2 | 0.9048 | 1 − $$e^{-0.07}$$ = 0.0676 | 0.0612 |
| 3 | 0.8437 | 1 − $$e^{-13}$$ = 1.0000 | 0.8437 |
| 4 | 0.0000 | | 0 |

Ĉ = 0.5(0.0952 + 0.0612) + 0.9 · 0.8437 = 0.8375.

The plain sum has 13 in place of 1 for the wall: 0.9 · 0.8437 · 13 = 9.87. With the haze it is 9.95. The pixel would be ten times brighter than anything in the scene.

(d) The haze is 2 long. The light at the wall is $$e^{-0.2}$$ = 0.81873. The haze contributes 0.5(1 − 0.81873) = 0.0906 and the wall 0.9 · 0.81873 = 0.7369. Together 0.8275.

The rule holds each reading *until the next one*. So the haze between 2 and 2.5 is missing altogether, and the wall begins at 4.2 instead of 4.

(e) For i = N the text needs tN₊₁, and there is no such sample. You have to decide something, for example the far end of the ray. Here no light is left when it comes to the fourth sample, so the choice does not matter. For a ray that goes past everything into the open it does.

(f) The network would be asked at the same places all the time, and it would learn nothing about what lies between them. The paper says that fixed places "would effectively limit our representation's resolution". It is the refrigerator of Problem 8.

**Check.** The weights in (c) add up to 1, up to rounding, and no light is left behind the wall ✓.

**Answer:** (a) exact for blocks. (b) The sum is 1 minus the light that is left. (c) 0.8375, and 9.95 for the plain sum. (d) 0.8275; the first half metre is missing, and the wall is seen late. (e) The last δ is not defined. (f) What lies between fixed places is never seen.

</details>

**Four things for a reader.** First, when a paper writes a sum where you expect an integral, ask what the function is supposed to be between the samples. The answer explains the odd factor. Second, look at both ends. Here the way from the near end to the first sample is not counted, and the last distance is undefined. Third, ask how fast the miss shrinks. The rule reads each block at its *front* edge, so for a smooth fog it is a left sum: twice the samples, half the miss. If each sample stood in the middle of its block, the same formula would gain a factor of four. The program shows it. Fourth, the samples are not spread evenly in the end. After a first round with 64 of them the paper places 128 more where the weights were large:

> This procedure allocates more samples to regions we expect to contain visible content.

That is the narrow peak of Step 7.

## In code

Optional. Nothing later depends on it.

The program runs Simpson's rule with 8, 16 and 32 strips and prints the last value and the quotient of the two differences. Beside it stands the trapezoid rule with 32 strips. The last two columns are what the rule believes about its own miss (difference divided by 15) and the real miss.

```python
"""Two rules for areas, and a test of whether to believe them."""
from math import cos, exp, log, pi, sqrt


def readings(f, a, b, n):
    h = (b - a) / n
    return h, [f(a + k * h) for k in range(n + 1)]


def trapezoid(f, a, b, n):
    h, y = readings(f, a, b, n)
    return h * (y[0] / 2 + sum(y[1:-1]) + y[-1] / 2)


def simpson(f, a, b, n):
    if n % 2:
        raise ValueError("Simpson needs an even number of strips")
    h, y = readings(f, a, b, n)
    return h / 3 * (y[0] + 4 * sum(y[1:-1:2]) + 2 * sum(y[2:-1:2]) + y[-1])


def judge(rule, f, a, b, n):
    """Last value, and the quotient of the last two differences."""
    first, second, third = (rule(f, a, b, k) for k in (n, 2 * n, 4 * n))
    return third, (second - first) / (third - second), third - second


if __name__ == "__main__":
    cases = [
        ("1/x", lambda x: 1 / x, 1, 2, log(2)),
        ("e^(-x^2)", lambda x: exp(-x * x), 0, 1, 0.746824132812),
        ("circle", lambda x: 4 * sqrt(1 - x * x), 0, 1, pi),
        ("corner", lambda x: abs(x - 0.3), 0, 1, 0.29),
        ("full turn", lambda t: 1 / (5 + 3 * cos(t)), 0, 2 * pi, pi / 2),
    ]
    print("curve      trapezoid   Simpson quotient   believed       real")
    for name, f, a, b, true in cases:
        s, quotient, last = judge(simpson, f, a, b, 8)
        t = trapezoid(f, a, b, 32)
        print(f"{name:9} {t:10.6f} {s:9.6f} {quotient:8.2f} "
              f"{last / 15:10.1e} {true - s:10.1e}")
```

```text
curve      trapezoid   Simpson quotient   believed       real
1/x         0.693208  0.693147    15.54   -3.0e-08   -3.0e-08
e^(-x^2)    0.746764  0.746824    15.95   -7.8e-09   -7.8e-09
circle      3.135102  3.139052     2.84    3.1e-04    2.5e-03
corner      0.290234  0.290104    -4.00    3.5e-05   -1.0e-04
full turn   1.570796  1.570796    77.06    1.1e-05    2.4e-08
```

Read the line of the circle. The quotient says 2.84, and the belief is eight times too small. At the corner the quotient is negative, and even the sign of the belief is wrong. In the line of the full turn the quotient is far above 16, and the belief is far too modest. The trapezoid sum with the same readings is better still there: it is right to all the digits that the computer has.

**Your turn.** Write the rule (3) of the paper as a function of three lists. Test it on a fog with σ = t and c = t/2 from 0 to 2, once with the samples at the front edge of each block and once in the middle. The exact value is 0.462809. Print the misses for 4, 8, 16 and 32 blocks.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.


def pixel(density, colour, length):
    light, total = 1.0, 0.0
    for s, c, d in zip(density, colour, length):
        passed = exp(-s * d)
        total += light * (1 - passed) * c
        light *= passed
    return total


for n in (4, 8, 16, 32):
    d = 2 / n
    line = f"{n:3}"
    for shift in (0, 0.5):
        t = [(k + shift) * d for k in range(n)]
        value = pixel(t, [x / 2 for x in t], [d] * n)
        line += f" {value - 0.462809:10.6f}"
    print(line)
```

```text
  4  -0.067365  -0.002807
  8  -0.033393  -0.000704
 16  -0.016762  -0.000176
 32  -0.008414  -0.000044
```

At the front edge the miss halves each time. In the middle it is a quarter each time. The formula is the same, and nothing costs more. Only the places have changed.

</details>
