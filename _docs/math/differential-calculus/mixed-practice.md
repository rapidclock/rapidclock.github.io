---
title: "Stage 9 Mixed Practice"
description: "Twenty-four problems from the whole stage on differential calculus, in no order and without labels, each with a complete solution. You practise seeing which rule an expression asks for, and which question a situation holds: a rate at one moment, a rate against another rate, a best value, a doubt that is handed on, a promise about a whole stretch, or an equation that only Newton's method can solve."
kind: practice
level: Intermediate
time: 3 h
math: true
prereqs:
  - /math/differential-calculus/newtons-method/
next:
  - /math/differential-calculus/paper-lab/
---

In a lesson on the chain rule every problem wants the chain rule. That is good for learning the rule and useless for learning when to use it. Outside, an expression does not say which rule it needs, and a situation does not even say that it is about a derivative. You get a kettle, a tax table, a fish on a line, a page of answers from a program that sounds very sure of itself.

This page has twenty-four problems from all sixteen lessons, in no order. Some also need the logarithms of Stage 4, the geometry of Stage 6 or the limits of Stage 8.

## How to work

The four moves stay the same, in writing:

1. **Asked.** What exactly is wanted: a rate, a place, a best value, a doubt, a yes or no, a mistake to be found? In which unit will it come out?
2. **Plan.** For an *expression*, ask which operation you would do last if you worked out its value with a calculator. A product, a quotient, a sum, an outer function: that operation names the first rule. But look first whether a line of algebra makes the expression shorter. For a *situation*, ask what depends on what, and what is held fixed.
3. **Work.** One line per step. Whenever you use a theorem, name the condition that lets you use it.
4. **Close.** Test the answer in a second way: a small step on the calculator, the units, the sign, a special case that you know.

Every solution opens with a line called **Recognise it**. It says what in the wording gives the kind of problem away. Read it even where you were right.

Some answers are "there is none", or "the data cannot say". In several problems somebody has been there before you and has made a mistake.

Do them in two sittings of twelve.

## Problems 1 to 12

**1.** Somebody films the display of a thermometer in an electric kettle. There is one litre of water in it. The readings, in degrees, are 20 seconds apart:

| seconds | reading |
| --- | --- |
| 0 | 18 |
| 20 | 21 |
| 40 | 31 |
| 60 | 41.5 |
| 80 | 52 |
| 100 | 62.5 |
| 120 | 73 |
| 140 | 83.5 |
| 160 | 94 |
| 180 | 100 |
| 200 | 100 |

- (a) How fast does the water get warmer at 100 seconds? One litre takes 4,186 joules for each degree. How many watts reach the water?
- (b) When did the water begin to boil?
- (c) A spreadsheet finds every rate from the reading before and the reading after. What does it say for 160 and for 180 seconds? What do these two numbers mean?
- (d) What is the derivative of the temperature at the moment when the water begins to boil?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "How fast at 100 seconds", from a table: a symmetric quotient, as in lesson 9.1. "At the moment when it begins to boil" is a place where the behaviour changes. There a derivative may be missing (lesson 9.2).

(a) From the readings at 80 and 120 seconds:

$$\frac{73 - 52}{40} = 0.525 \text{ degrees a second}$$

From 40 to 160 seconds every step is 10.5 degrees. So the curve is straight here and the number can be trusted. Times 4,186 joules for each degree: 0.525 · 4,186 = 2,198 joules a second. That is 2.2 kilowatts, the size that is printed on such kettles.

(b) At 160 seconds the water has 94 degrees, and 6 are missing. At 0.525 degrees a second that takes $$\tfrac{6}{0.525} = 11.4$$ seconds. So it was at about 171 seconds, between two readings.

(c) For 160 seconds: $$\tfrac{100 - 83.5}{40} = 0.41$$. For 180 seconds: $$\tfrac{100 - 94}{40} = 0.15$$. Neither of them is a rate that the water ever had. It warmed at 0.525 and then at 0. Each quotient straddles the moment of the change and mixes the two sides. The same happens at 20 seconds, where the heating plate had to get hot first.

(d) There is none. From the left the quotients go to 0.525, from the right to 0. The curve has a corner. The heat still flows in at 2.2 kilowatts, but now it makes steam.

**Check.** 2,200 watts for 171 seconds are 376,000 joules. The water took 82 · 4,186 = 343,000. The rest went into the plate and the walls of the kettle, mostly at the start. ✓

**Answer:** (a) 0.525 degrees a second, 2.2 kilowatts. (b) After about 171 seconds. (c) 0.41 and 0.15, mixtures of two rates. (d) It has none: a corner.

</details>

**2.** For each expression, say first which operation comes last. Then differentiate, and give the slope at x = 1. In three of them a line of algebra before the start saves most of the work.

- (a) $$x^2 \ln x - \tfrac12 x^2$$
- (b) $$\ln\left(x^2 e^{-x}\right)$$
- (c) $$\dfrac{e^{-x}}{1 + e^{-x}}$$
- (d) $$\sqrt{1 + \sin^2 x}$$
- (e) $$\dfrac{(x + 1)^2}{x^2 + 1}$$
- (f) $$\arctan\sqrt x$$

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The order of the operations in an expression, read from the last to the first, is the order of the rules. This is how the chain rule was found in lesson 9.5. The products and quotients are in lesson 9.4, and the exponentials in lesson 9.6.

(a) The last operation is a difference, so each part goes by itself. The first part is a product:

$$2x\ln x + x^2 \cdot \frac1x - x = 2x\ln x$$

Two terms cancel. At 1 the slope is 0.

(b) The last operation is the logarithm, but do not start. A logarithm turns products into sums: $$2\ln x - x$$. The derivative is $$\tfrac2x - 1$$, and at 1 it is 1.

(c) The last operation is a division. Multiply top and bottom by eˣ first, and the expression becomes $$\tfrac{1}{e^x + 1}$$. Now it is a reciprocal:

$$-\frac{e^x}{(e^x + 1)^2}$$

At 1: $$-\tfrac{2.7183}{3.7183^2} = -0.1966$$.

(d) The last operation is the root. Inside it is a sum, and in the sum a square, and in the square a sine. Four links, from outside to inside:

$$\begin{aligned} &\frac{1}{2\sqrt{1 + \sin^2 x}} \cdot 2\sin x \cdot \cos x \\[4pt] &\quad = \frac{\sin x\cos x}{\sqrt{1 + \sin^2 x}} \end{aligned}$$

At 1: $$\tfrac{0.45465}{1.30693} = 0.3479$$.

(e) A division. Multiply out the top: $$x^2 + 1 + 2x$$. So the expression is $$1 + \tfrac{2x}{x^2 + 1}$$, and the 1 has the slope 0:

$$\frac{2(x^2 + 1) - 2x \cdot 2x}{(x^2 + 1)^2} = \frac{2(1 - x^2)}{(x^2 + 1)^2}$$

At 1 the slope is 0. The expression has its greatest value there, 2.

(f) The last operation is the arctangent, and inside it is a root:

$$\frac{1}{1 + x} \cdot \frac{1}{2\sqrt x}$$

At 1: $$\tfrac12 \cdot \tfrac12 = 0.25$$. The square of the root is x, and that is where the 1 + x comes from.

**Check.** For (c) with a small step: at 1.001 the value is 0.268745, at 0.999 it is 0.269138. The difference −0.000393 divided by 0.002 is −0.1965. ✓

**Answer:** (a) 2x ln x, 0. (b) 2 ⁄ x − 1, 1. (c) −0.1966. (d) 0.3479. (e) 0. (f) 0.25.

</details>

**3.** A parcel service takes parcels up to "length plus girth 300 cm". The girth is the way once round the parcel, across its length.

- (a) What is the greatest volume of a box, and which measures does it have?
- (b) A second firm has the same rule and allows no length above 80 cm. What is the greatest box there?
- (c) What is the greatest volume of a round tube under the first rule?
- (d) In (a) and (c) the best length is the same. Show that this is so for every shape of the cross-section, and say why.
- (e) Can a framed picture of 120 by 80 cm be sent?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Greatest", with a condition that ties the measures together: optimisation from words, lesson 9.12. In (b) an extra limit cuts the range, so look at the edge (lesson 9.11).

(a) For a given girth the square has the largest area (lesson 5.10). So let the ends be squares of side w. The girth is 4w, and the length may be 300 − 4w. The volume is

$$V = w^2(300 - 4w) = 300w^2 - 4w^3$$

and V′ = 600w − 12w² = 12w(50 − w). It is positive below 50 and negative above. So w = 50, the length is 100, and the volume is 250,000 cubic centimetres: 250 litres.

(b) A length of at most 80 means 300 − 4w ≤ 80, so w ≥ 55. There V′ is negative: V falls from w = 55 on. The best is at the edge, w = 55 and length 80, with 55² · 80 = 242,000. That is 242 litres, only 3 per cent less than without the second rule. A miss near a level place costs little.

(c) With the radius r the length is 300 − 2πr. V = πr²(300 − 2πr), and V′ = 600πr − 6π²r² = 6πr(100 − πr). So r = $$\tfrac{100}{\pi} = 31.8$$ cm. The girth is 200 and the length 100. The volume is $$\tfrac{10^4}{\pi} \cdot 100 = 318{,}310$$ cubic centimetres, 318 litres.

(d) Let g be the girth. For a given shape the area of the cross-section is a fixed number c times g². (It is $$\tfrac{1}{16}$$ for a square and $$\tfrac{1}{4\pi}$$ for a circle.) So

$$V = c\,g^2(300 - g)$$

A factor in front does not move the best place. The derivative of g²(300 − g) is 3g(200 − g), so g = 200 for every shape. One third goes into the length and two thirds into the girth, because the girth counts twice in the volume.

(e) The longest side is 120. The girth is 2(80 + d) with the thickness d, and it may be 180. So d can be up to 10 cm. Yes, in a flat box.

**Check.** Neighbours in (a): w = 49 gives 249,704, and w = 51 gives 249,696. Both are less than 250,000. ✓

**Answer:** (a) 50 by 50 by 100, 250 litres. (b) 55 by 55 by 80, 242 litres. (c) 318 litres. (d) The shape is only a factor. (e) Yes, up to 10 cm thick.

</details>

**4.** The clock on a church tower has a minute hand of 1.2 metres and an hour hand of 0.9 metres. A pigeon sits on each tip.

- (a) Give the distance D of the pigeons as a function of the angle θ between the hands.
- (b) How fast does D change at 3 o'clock?
- (c) At which angle does the distance change fastest? What is special about the triangle then? When is that for the first time after 3 o'clock?
- (d) A pupil gets 3.96 metres a minute for (b). What happened, and how could the pupil have noticed?

{% include figure.html name="mix9-clock" caption="The two hands at 3 o'clock and the line between their tips." %}

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The hands turn at known rates, and the rate of a distance is wanted: related rates, lesson 9.8. The distance comes from the law of cosines (lesson 6.10).

(a) In metres:

$$\begin{aligned} D^2 &= 1.2^2 + 0.9^2 - 2 \cdot 1.2 \cdot 0.9\cos\theta \\[4pt] &= 2.25 - 2.16\cos\theta \end{aligned}$$

(b) In a minute the minute hand turns by 6 degrees and the hour hand by half a degree. After 3 o'clock the angle between them shrinks by 5.5 degrees a minute, which is $$\theta' = -5.5 \cdot \tfrac{\pi}{180} = -0.09599$$ radians a minute. Differentiate the line above:

$$2D\,D' = 2.16\sin\theta \cdot \theta'$$

At 3 o'clock θ is a right angle, so D = 1.5 and sin θ = 1:

$$D' = \frac{1.08 \cdot (-0.09599)}{1.5} = -0.0691$$

They come nearer at 6.9 centimetres a minute.

(c) The size of the rate is 0.09599 times $$S = \tfrac{1.08\sin\theta}{D}$$. Take the square, which has its top at the same place, and write c for cos θ. Up to a factor it is

$$\frac{1 - c^2}{2.25 - 2.16c}$$

The top of the derivative is −2c(2.25 − 2.16c) + 2.16(1 − c²) = 2.16c² − 4.5c + 2.16. It is 0 for c = 0.75 and for c = $$\tfrac43$$, and a cosine can only be the first. So θ = 41.4 degrees. The number 0.75 is $$\tfrac{0.9}{1.2}$$: the short hand is the shadow of the long one, so **the triangle has its right angle at the tip of the hour hand.** The rate is then 0.9 · 0.09599 = 0.0864, or 8.6 centimetres a minute.

You can see why. Sit on the minute hand. The other tip goes round on a circle of 0.9 metres, at 0.0864 metres a minute. All of this speed counts when it moves exactly towards you or away from you, and that is when its circle's radius is at a right angle to the line of sight.

From 90 degrees to 41.4 it takes $$\tfrac{48.6}{5.5} = 8.8$$ minutes: at about 3:09.

(d) The pupil used θ′ = −5.5, in degrees: 1.08 · 5.5 ⁄ 1.5 = 3.96. The rule for the cosine needs radians. *How to notice:* the tip of the minute hand itself makes only 2π · 1.2 ⁄ 60 = 0.126 metres a minute. No distance to it can change thirty times as fast.

**Check.** One minute after 3 the angle is 84.5 degrees and D = √(2.25 − 2.16 · 0.09585) = 1.4293. The change is −0.0707, near −0.0691 and a little larger, as the rate is growing. ✓

**Answer:** (a) D = √(2.25 − 2.16 cos θ). (b) −6.9 centimetres a minute. (c) At 41.4 degrees, at about 3:09. (d) Degrees.

</details>

**5.** A climbing hall sells day tickets for 12 euros and has 1,000 visitors a week. In one week it asks 12.60, and 965 come. In another town the same firm asks 18 euros and has 780 visitors. A week at 18.90 brings 733.

- (a) What does one per cent more on the price cost in visitors, in per cent, in each of the two halls?
- (b) Let q(p) be the number of visitors at the price p. Show that the takings R = p q(p) have the rate $$q\,(1 + \varepsilon)$$, where ε is the elasticity of lesson 9.5. Which hall should raise its price, and which should lower it?
- (c) Suppose both halls have the same kind of customers. Estimate the price with the greatest takings.
- (d) Each visitor costs the hall 3 euros, for cleaning and worn holds. Show that the *surplus* is greatest where $$\varepsilon \cdot \tfrac{p - 3}{p} = -1$$. What does the second hall do now?
- (e) A week with the same price brings sometimes 970 visitors and sometimes 1,030. What does that mean for the answers?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Per cent against per cent is an elasticity (lesson 9.5). "Takings" are a product of two things that both change with the price (lesson 9.4). The greatest value is where the rate changes its sign (lesson 9.11).

(a) First hall: the price rises by 5 per cent, the number falls by 3.5 per cent. So ε = −0.7. Second hall: 5 per cent more, and $$\tfrac{47}{780} = 6.0$$ per cent fewer. So ε = −1.2.

(b) By the product rule

$$R' = q + p\,q' = q\left(1 + \frac{p\,q'}{q}\right) = q\,(1 + \varepsilon)$$

In the first hall 1 + ε is 0.3: raise the price. In the second it is −0.2: lower it. The takings themselves say the same: 12,000 and then 12,159 euros, against 14,040 and then 13,854.

(c) The best price has ε = −1. From 12 to 18 euros ε goes from −0.7 to −1.2. On a straight line between them −1 is reached after $$\tfrac{0.3}{0.5}$$ of the way, at 12 + 0.6 · 6 = 15.60 euros.

(d) The surplus is (p − 3) q. Its rate is

$$q + (p - 3)q' = q\left(1 + \varepsilon\,\frac{p - 3}{p}\right)$$

It is 0 where ε · (p − 3) ⁄ p = −1. In the second hall −1.2 · $$\tfrac{15}{18}$$ = −1.0. So 18 euros is already the best price. The rule "lower it" was right for the takings and wrong for what is left of them.

(e) The first hall has seen 35 visitors fewer. The ordinary scatter from week to week is about 30. So a single week says almost nothing: ε could as well be −0.1 or −1.3. The method is sound, and the data are not enough. Compare many weeks, or change the price by more.

**Check.** (d) by numbers in the second hall: 15 · 780 = 11,700 at 18 euros, and 15.90 · 733 = 11,655 at 18.90. Nearly level, as it should be at a best place. ✓

**Answer:** (a) 0.7 and 1.2 per cent. (b) The first raises, the second lowers. (c) About 15.60 euros. (d) It stays at 18. (e) One week is not enough.

</details>

**6.** Six limits, handed in with reasons. Judge the results and the reasons.

- (1) $$\displaystyle\lim_{x \to 0}\frac{x^2 + 1}{x + 2}$$. "Top and bottom differentiated: $$\tfrac{2x}{1}$$, so 0."
- (2) $$\displaystyle\lim_{x \to \infty}\frac{2x + \cos x}{x}$$. "The rule gives 2 − sin x, and that has no limit. So there is none."
- (3) $$\displaystyle\lim_{x \to 0}\frac{\sin x}{x + x^2}$$. "$$\tfrac{\cos x}{1 + 2x}$$, then $$\tfrac{-\sin x}{2}$$, so 0."
- (4) $$\displaystyle\lim_{x \to 0}\frac{1 - \cos 3x}{x^2}$$. "$$\tfrac{3\sin 3x}{2x}$$, then $$\tfrac{9\cos 3x}{2}$$, so $$\tfrac92$$."
- (5) $$\displaystyle\lim_{x \to 1}\frac{\ln x}{x^2 - 1}$$. "The quotient rule gives $$\tfrac{(x^2 - 1)/x - 2x\ln x}{(x^2 - 1)^2}$$, again 0 over 0. It never ends."
- (6) $$\displaystyle\lim_{x \to 0^+}x^{(x^2)}$$. "0 to the power 0 is 1. So 1."

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** This is L'Hôpital's rule, lesson 9.15. The first question before *every* round is the form: is it 0 over 0, or something over something that passes every bound?

(1) Wrong. At 0 the top is 1 and the bottom is 2. That is no form at all. Put in the number: the limit is $$\tfrac12$$.

(2) Wrong. The form is right, but the rule speaks only if the new quotient has a limit. If it has none, the rule is silent. Divide by x instead: $$2 + \tfrac{\cos x}{x}$$, and the second term is at most 1 ⁄ x in size. The limit is 2.

(3) Wrong. The first round was allowed, and it gives $$\tfrac11 = 1$$. That is the end. The second round has been applied to 1 over 1.

(4) Right, with the right reasons: 0 over 0 before both rounds. The limit is $$\tfrac92$$. You know it from lesson 6.14 as well: 1 − cos u is about $$\tfrac12u^2$$, with u = 3x.

(5) Wrong tool. The rule of L'Hôpital differentiates top and bottom *separately*. It is not the derivative of a quotient. $$\tfrac{1/x}{2x}$$ is $$\tfrac12$$ at 1. That is the limit.

(6) The right number for a reason that is worth nothing. 0 to the power 0 is a form, and such powers can go to anything. Take the logarithm: $$x^2\ln x$$ goes to 0, since a power beats the logarithm. So the expression goes to e⁰ = 1.

**Check.** Numbers near the places: (1) at 0.01: 0.4976. (2) at 1,000: 2.0006. (3) at 0.01: 0.9901. (5) at 1.01: 0.4950. (6) at 0.1: 0.9772. ✓

**Answer:** (1) ½. (2) 2. (3) 1. (4) right. (5) ½. (6) 1, but not for that reason.

</details>

**7.** A gauge records how fast the level of a lake changes. The figure shows the *rate* over one year, in centimetres a month. The months are counted from 1 January, so x = 1 is 1 February.

{% include figure.html name="mix9-lake" caption="The rate at which the level of the lake changes, in centimetres a month, over one year. The curve crosses the axis at 1, 6 and 11." %}

- (a) On which days is the level highest and lowest?
- (b) When does it fall fastest, and how fast?
- (c) True or false? (i) In May the lake is rising, because the curve goes up. (ii) On 1 July the level is 0. (iii) In August the lake rises faster every day. (iv) On 1 December the lake stands as high as on 1 February.
- (d) Sketch the level itself. What can you *not* read from the figure?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The picture shows a derivative, and the questions are about the function. The *sign* of the curve says whether the lake rises. Its *slope* says how the lake bends (lessons 9.2, 9.10 and 9.13).

(a) The rate is positive until 1, negative from 1 to 6, positive from 6 to 11, then negative. So the level climbs in January, falls until 1 July, climbs until 1 December and falls again. The hilltops are on 1 February and 1 December. The lowest level is on 1 July: the fall before it lasts five months, and the climb in January only one.

(b) Where the rate is lowest: a little after 3, so at the beginning of April, with nearly 10 centimetres a month. That is a point of inflection of the level.

(c) (i) False. In May, from 4 to 5, the curve goes up, but it is below the axis. The lake still falls, only more slowly. (ii) False. The *rate* is 0. The level is at its lowest, whatever that is. (iii) True. From 7 to 8 the curve is above the axis and still climbs. That goes on until about 27 September. After that the lake rises more slowly every day. (iv) True. The curve looks the same on both sides of 6, only turned upside down. What the lake loses between 1 and 6 it gets back between 6 and 11.

(d) The level goes up to a hilltop at 1, down with the steepest place at 3.1, through a valley at 6, up with the steepest place at 8.9, and to a second hilltop of the same height at 11. What the figure cannot say is how deep the lake is. Every curve that is the same but higher or lower has this rate. One single reading of the level would settle it.

**Check.** Between 1 and 6 the rate is mostly between −5 and −10. Five months of that are a fall of about 30 centimetres. In January the rate drops from 13 to 0, about 6 centimetres of climb. So 1 July is lower than 1 January. The other edge, 31 December, is about 6 centimetres below the hilltop of 1 December, so it is far above 1 July as well. ✓

**Answer:** (a) Highest on 1 February and 1 December, lowest on 1 July. (b) At the beginning of April, nearly 10 centimetres a month. (c) False, false, true, true. (d) Not the level itself, only its changes.

</details>

**8.** Scouts want to know the width w of a river. A tree stands at the water on the other side. They start directly opposite the tree, walk 40 metres along the bank, and measure the angle α between the bank and the direction to the tree: 80 degrees. Then w = b tan α. Their walk is good to 0.2 metres, and their compass to half a degree.

- (a) Find w, and the first-order formula for the per cent error of w.
- (b) How large are the two parts of the error?
- (c) At which angle is the compass least harmful? What should the scouts do?
- (d) One of them computes the part of the compass as $$\tfrac{2 \cdot 0.5}{\sin 160^\circ} = 2.9$$, "290 per cent". What went wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two readings with doubts, and a formula: the doubt is handed on (lesson 9.9). In (c) the doubt itself is a function, and you look for its lowest value (lesson 9.11).

(a) w = 40 · 5.6713 = 226.9 metres. Take the logarithm and differentiate: ln w = ln b + ln tan α. The derivative of tan α is $$\tfrac{1}{\cos^2\alpha}$$. Divided by tan α that is $$\tfrac{1}{\sin\alpha\cos\alpha} = \tfrac{2}{\sin 2\alpha}$$. So

$$\frac{\Delta w}{w} \approx \frac{\Delta b}{b} + \frac{2}{\sin 2\alpha}\,\Delta\alpha$$

with Δα in radians.

(b) The walk: $$\tfrac{0.2}{40} = 0.5$$ per cent. The compass: half a degree is 0.00873 radians, sin 160° is 0.342, so $$\tfrac{2 \cdot 0.00873}{0.342} = 5.1$$ per cent. That is about 12 metres. The compass spoils everything.

(c) sin 2α is largest, namely 1, at α = 45 degrees. Then the compass costs $$2 \cdot 0.00873 = 1.7$$ per cent. So they should go on along the bank until they see the tree at 45 degrees. That is after about 227 metres, and the walk then *is* the width. Even if the longer walk is only good to 1 metre, the total is about 2 per cent.

(d) The 0.5 was in degrees. The derivative of the tangent holds for radians. *How to notice:* an error of 290 per cent for half a degree would mean that nobody can measure anything with a compass.

**Check.** Exact: tan 80.5° = 5.976 and tan 79.5° = 5.396. That is +5.4 and −4.9 per cent, around the 5.1. ✓

**Answer:** (a) 227 metres. (b) 0.5 and 5.1 per cent. (c) 45 degrees: walk until the angle is that. (d) Degrees in place of radians.

</details>

**9.** An angler hauls up a cod from a depth of 40 metres, at half a metre a second. Many fish have a closed bubble of gas inside, the swim bladder. The gas follows Boyle's law: pressure times volume stays the same. At the depth of d metres the pressure is $$P = 1 + \tfrac{d}{10}$$ bar.

- (a) By how many per cent a second does the bubble grow at 40 metres, and at 5 metres?
- (b) By which factor does it grow on the way from 40 to 30 metres, and on the way from 10 metres to the surface?
- (c) The bubble keeps its shape. How fast does its diameter grow at 5 metres, in per cent a second?
- (d) An angler who wants to put the fish back alive hauls so that the bubble grows by the same 1 per cent in every second. How must the depth depend on the time? How long does it take from 40 metres?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Per cent a second" is the derivative of the logarithm (lesson 9.6). The volume depends on the pressure, the pressure on the depth, the depth on the time: a chain (lesson 9.5). In (d) the rate is given and the function is wanted.

(a) V = c ⁄ P, so ln V = ln c − ln P and

$$\frac{V'}{V} = -\frac{P'}{P} = -\frac{d'/10}{1 + d/10} = -\frac{d'}{10 + d}$$

With d′ = −0.5: at 40 metres $$\tfrac{0.5}{50} = 1$$ per cent a second, at 5 metres $$\tfrac{0.5}{15} = 3.3$$ per cent a second.

(b) The volumes are as the pressures turned over: $$\tfrac54 = 1.25$$ for the first ten metres and $$\tfrac21 = 2$$ for the last ten. The same way, and near the surface the bubble doubles. That is what kills the fish.

(c) The volume goes with the third power of the diameter, so the per cents of the diameter are a third of those of the volume: 1.1 per cent a second.

(d) The equation −d′ = 0.01 (10 + d) says that 10 + d shrinks by 1 per cent of itself each second. So

$$10 + d = 50\,e^{-0.01t}$$

At the surface 10 = 50 $$e^{-0.01t}$$, so t = 100 ln 5 = 161 seconds. The angler starts at half a metre a second and ends at a tenth of a metre a second. At a constant half metre a second it would have been 80 seconds. Does it save the fish? Look at what the speed does not change: at the surface the bubble is five times as large, on every way up. A cod needs many hours to take gas out of its bladder. The plan spares it the rush at the end and not the damage. The question "how fast?" was the angler's, and the answer that counts is "how far".

**Check.** At the surface d′ = −0.01 · 10 = −0.1, and (10 + d) has gone from 50 to 10, while the bubble has become 5 times as large: $$e^{0.01 \cdot 161}$$ = 5.00. ✓

**Answer:** (a) 1 and 3.3 per cent a second. (b) 1.25 and 2. (c) 1.1 per cent a second. (d) 10 + d = 50 $$e^{-0.01t}$$, 161 seconds.

</details>

**10.** A rubber sealing ring for a pump has the shape of the curve

$$x^2 - 2xy + 4y^2 = 12$$

with x and y in centimetres. It is to be cut from a sheet.

{% include figure.html name="mix9-ring" caption="The outline of the sealing ring. It is an ellipse that lies aslant." %}

- (a) Which direction does the outline have at the point (0, √3)?
- (b) How large must a rectangular sheet be, if its sides are parallel to the axes?
- (c) Test (b) without calculus: solve the equation for y.
- (d) A worker puts x = 0 and y = 0 into the formula for the slope and gets 0 over 0. "The slope at the centre cannot be found." What do you say?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** x and y are tied by an equation that is not solved for y: implicit differentiation, lesson 9.8. The sheet touches the ring where its outline is level or upright.

(a) Differentiate the whole equation, with y as a function of x:

$$\begin{aligned} 2x - 2y - 2x\,y' + 8y\,y' &= 0 \\[4pt] y' &= \frac{y - x}{4y - x} \end{aligned}$$

At (0, √3) that is $$\tfrac{\sqrt3}{4\sqrt3} = \tfrac14$$. The outline climbs by 1 in 4.

(b) The highest point has y′ = 0, so y = x. Put that into the equation: x² − 2x² + 4x² = 3x² = 12, so x = 2 and y = 2. The lowest is (−2, −2). The ring is 4 centimetres high.

At the point on the far right the outline is upright. There the bottom of the fraction is 0, so x = 4y: 16y² − 8y² + 4y² = 12y² = 12, so y = 1 and x = 4. The ring is 8 centimetres wide. The sheet must be 8 by 4 centimetres.

(c) As a quadratic in y: 4y² − 2xy + x² − 12 = 0, so

$$y = \frac{x \pm \sqrt{48 - 3x^2}}{4}$$

The root exists only for x² ≤ 16, so x runs from −4 to 4. ✓ That is the width. For the height solve the same equation for x: $$x = y \pm \sqrt{12 - 3y^2}$$. This root exists only for y² ≤ 4, so y runs from −2 to 2. ✓

(d) The centre does not lie on the ring: 0 is not 12. The formula for y′ is only good for points on the curve. There is no slope to be found, because there is no curve.

**Check.** (2, 2): 4 − 8 + 16 = 12 ✓, and (4, 1): 16 − 8 + 4 = 12 ✓.

**Answer:** (a) The slope ¼. (b) 8 by 4 centimetres. (d) The point is not on the curve.

</details>

**11.** You ask a program for six derivatives, and it answers at once, without a trace of doubt. You have no time to derive them again. Find the wrong ones by *tests*: a small step at one place, symmetry, signs, places where the slope must be 0.

- (1) $$x^2 \cdot 3^x$$ has the derivative $$2x \cdot 3^x \ln 3$$
- (2) $$\sqrt{x^2 + 9}$$ has the derivative $$\tfrac{1}{2\sqrt{x^2 + 9}}$$
- (3) $$\tfrac{x}{x + 4}$$ has the derivative $$\tfrac{4}{(x + 4)^2}$$
- (4) $$\sin^2 5x$$ has the derivative $$10\sin 5x$$
- (5) $$\ln 5x$$ has the derivative $$\tfrac{1}{5x}$$
- (6) $$e^{-x^2}$$ has the derivative $$-2x\,e^{-x^2}$$

Then correct the wrong ones. Which test would you use if you had only one?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** You are not asked for derivatives. You are asked how to catch a wrong one. A derivative is a limit of quotients, and one quotient with a small step costs ten seconds.

(1) Wrong, and it is a sly one. At 0 both sides are 0, so a test at 0 passes. At 1 the claim is 6 · 1.0986 = 6.59. A small step: 1.01² · $$3^{1.01}$$ − 3 = 0.0941, divided by 0.01 that is 9.41. The product rule has been skipped. Right: $$2x \cdot 3^x + x^2 \cdot 3^x\ln 3$$, which is 9.30 at 1.

(2) Wrong. The function is the same for x and −x, so it is level at 0. The claim says $$\tfrac16$$ there. The inner derivative is missing. Right: $$\tfrac{x}{\sqrt{x^2 + 9}}$$.

(3) Passes. At 0: $$\tfrac{0.01}{4.01} = 0.002494$$, divided by 0.01 that is 0.2494, against $$\tfrac14$$. The sign is right as well, since the function climbs everywhere.

(4) Wrong. The function is never above 1. At x = $$\tfrac{\pi}{10}$$ it is 1, a hilltop, so the slope is 0 there. The claim says 10. Right: $$10\sin 5x\cos 5x$$, which is 5 sin 10x.

(5) Wrong. ln 5x = ln 5 + ln x is the curve of ln x, shifted upwards. A shift changes no slope. Right: $$\tfrac1x$$.

(6) Passes. A bell: level at 0, falling on the right, climbing on the left. At 1 the claim is −0.7358. A small step on both sides: (0.36056 − 0.37527) ⁄ 0.02 = −0.736.

One test for all: pick a place that is nothing special, such as 0.7, and compare with a symmetric quotient. **At 0 and 1 too many mistakes are invisible**, because x and x² and √x agree there, and products vanish. Two such places together let hardly anything through.

**Check.** For the corrected (4) at 0.7: 5 sin 7 = 3.285. The quotient with the step 0.001 is 3.285. ✓

**Answer:** (1), (2), (4) and (5) are wrong. (3) and (6) pass. The best single test is a symmetric quotient at an ordinary place.

</details>

**12.** For a PET scan a patient gets sugar that is marked with radioactive fluorine. The sugar collects in a tumour, and the share that has arrived after t minutes is $$1 - e^{-t/30}$$. Meanwhile the fluorine decays. Half of it is gone after 110 minutes. What shines in the tumour is the product of the two.

- (a) Write down the brightness f(t). Why is it neither best to scan at once nor to wait for ever?
- (b) Let a be the rate in the exponent of the sugar and b the rate at which the fluorine decays, both for each minute. Show that the best moment is $$t = \tfrac1a\ln\left(1 + \tfrac ab\right)$$, and work it out.
- (c) The patient before this one was late. What does it cost to scan at 45 or at 75 minutes?
- (d) A hospital wants to use carbon with a half-life of 20.4 minutes for the same sugar. When should it scan, and how bright is the picture then?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** One factor climbs, the other falls: there is a best moment between. The product rule finds it (lessons 9.4 and 9.11), and the exponentials keep their own shape under it (lesson 9.6).

(a) The decay rate is $$b = \tfrac{\ln 2}{110} = 0.006301$$ for each minute, and a = $$\tfrac{1}{30}$$.

$$f(t) = \left(1 - e^{-at}\right)e^{-bt}$$

At 0 no sugar has arrived. Much later it is all there and no longer shines.

(b) Multiply out, $$f = e^{-bt} - e^{-(a + b)t}$$, and differentiate:

$$f' = -b\,e^{-bt} + (a + b)\,e^{-(a + b)t} = 0$$

Divide by $$e^{-bt}$$: $$(a + b)e^{-at} = b$$, so $$e^{at} = 1 + \tfrac ab$$. That is the formula. Here $$\tfrac ab = 5.290$$ and t = 30 ln 6.290 = 55.2 minutes. Before it f′ is positive, after it negative. Many hospitals let their patients rest for about an hour.

(c) f(55.2) = 0.841 · 0.706 = 0.594. f(45) = 0.585 and f(75) = 0.572. That is 1.5 and 3.7 per cent less. Near a level place a delay costs little.

(d) b = $$\tfrac{\ln 2}{20.4} = 0.03398$$, a ⁄ b = 0.981, and t = 30 ln 1.981 = 20.5 minutes. The brightness is 0.495 · 0.498 = 0.247, less than half of the other. The carbon is gone before the sugar has arrived. A tracer has to live about as long as the thing that it is to show.

**Check.** The rate at 55.2 minutes from both parts: −0.006301 · 0.706 = −0.00445, and 0.03963 · $$e^{-0.03963 \cdot 55.2}$$ = 0.00445. ✓

**Answer:** (b) 55 minutes. (c) 1.5 and 3.7 per cent. (d) After 20.5 minutes, with 0.247 in place of 0.594.

</details>

## Problems 13 to 24

**13.** In a hall that is 8 metres wide a new wooden floor is laid tight from wall to wall. In a wet winter the boards swell, and across the hall they become 5 millimetres longer than the room. The floor rises in the middle, in a flat arc of a circle.

- (a) Let φ be half the angle of the arc. Show that $$\dfrac{\sin\varphi}{\varphi} = \dfrac{8}{8.005}$$.
- (b) Find a start from the approximation $$\sin\varphi \approx \varphi - \tfrac{\varphi^3}{6}$$, and do one round of Newton's method. What does the round change?
- (c) How high does the floor rise? Guess before you compute.
- (d) Show that the height is about $$\sqrt{3x}$$ metres when the boards swell by x metres. Why could no tangent at x = 0 have told you this?
- (e) What do floor layers do about it?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** φ stands inside a sine and outside it: an equation for Newton's method (lesson 9.16). In (d) a small cause has a large effect. That is the sign of a curve that is upright at the start, where the straight-line rule of lesson 9.9 has nothing to offer.

(a) With the radius R the arc is 2Rφ = 8.005. The width of the hall is the chord, 2R sin φ = 8. Divide the second by the first.

(b) $$1 - \tfrac{\varphi^2}{6} = \tfrac{8}{8.005} = 0.99937539$$, so φ² = 6 · 0.00062461 = 0.0037477 and φ = 0.061218.

For the round take f(φ) = sin φ − 0.99937539 φ, with f′(φ) = cos φ − 0.99937539. At the start f = 7.2 · 10⁻⁹ and f′ = −0.0012486, so the step is 0.0000057 and φ = 0.061224. It changes the fifth digit. (Look at the size of f: two numbers near 0.0612 agree in seven decimals. A calculator with ten digits has only two or three good digits left in f. That is enough for this correction, and for no more.)

(c) The height of the arc is

$$\begin{aligned} R(1 - \cos\varphi) &= \frac{8.005\,(1 - \cos\varphi)}{2\varphi} \\[4pt] &= 65.37 \cdot 0.0018736 \\[4pt] &= 0.1225 \end{aligned}$$

More than 12 centimetres, from 5 millimetres. Hardly anybody guesses that.

(d) For small φ: 1 − cos φ ≈ φ² ⁄ 2, so the height is about $$\tfrac{8}{2\varphi} \cdot \tfrac{\varphi^2}{2} = 2\varphi$$. And φ² ≈ 6 · $$\tfrac x8 = \tfrac{3x}{4}$$. So the height is $$2\sqrt{\tfrac{3x}{4}} = \sqrt{3x}$$. For x = 0.005 that is 0.1225.

The root has no slope at 0: it starts upright. Its rate of change there passes every bound. So "a small cause has a small effect" is still true, but not *in proportion*. A quarter of the swelling, 1.25 millimetres, still lifts the floor by half as much, 6 centimetres.

(e) They leave a gap of a centimetre or more along the walls and hide it under the skirting board. The gap costs nothing. The missing gap costs the floor.

**Check.** By Pythagoras, with the floor as two straight pieces of 4.0025 metres: √(4.0025² − 4²) = 0.141. The arc must be somewhat lower than such a roof. ✓

**Answer:** (b) φ = 0.061218, then 0.061224. (c) 12 centimetres. (d) A root is upright at 0. (e) They leave a gap.

</details>

**14.** In Germany the income tax for the year 2024 follows a formula in the law. For a taxable income of x euros, with x from 17,006 to 66,760, take $$z = \tfrac{x - 17{,}005}{10{,}000}$$. The tax is

$$T = (181.19\,z + 2{,}397)\,z + 991.21$$

From 66,761 to 277,825 it is T = 0.42x − 10,636.31, and above that T = 0.45x − 18,971.06.

- (a) What is the tax on 40,000 euros? What part of the income is that, and what part of the *next* euro goes to the tax?
- (b) A colleague with 40,000 euros is offered 1,000 more. "No, thank you. I would slip into a higher rate and have less in the end." Work it out.
- (c) Is there a jump or a corner at 66,760? And at 277,825?
- (d) Show that the average rate T ⁄ x rises exactly as long as the rate on the next euro is above it.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "The next euro" is a derivative (lesson 9.1). A function given in pieces has to be tested at the joints: first the values, then the slopes (lesson 9.2). (d) is a quotient (lesson 9.4).

(a) z = 2.2995, and T = (416.65 + 2,397) · 2.2995 + 991.21 = 7,461 euros. That is 18.7 per cent of the income. By the chain rule, with z′ = $$\tfrac{1}{10{,}000}$$:

$$\begin{aligned} T' &= \frac{2 \cdot 181.19\,z + 2{,}397}{10{,}000} \\[4pt] &= \frac{3{,}230.3}{10{,}000} = 0.323 \end{aligned}$$

Of the next euro 32.3 cents go to the tax.

(b) About 0.323 · 1,000 = 323 euros more tax. (Exactly 325, since the rate grows a little on the way.) So 675 of the 1,000 euros remain. A higher rate holds only for what is *above* the border, never for the whole. The colleague has mixed up T′ and T ⁄ x.

(c) At 66,760: z = 4.9755. The first formula gives 17,402.95 and the second 17,402.89, the same up to rounding. The slopes: $$\tfrac{2 \cdot 181.19 \cdot 4.9755 + 2{,}397}{10{,}000} = 0.4200$$, and 0.42. No jump and no corner. Those who wrote the law have joined the parabola to the straight line smoothly, and that is where a number like 181.19 comes from.

At 277,825 the values are 106,050.19 and 106,050.19, so there is no jump. The slope goes from 0.42 to 0.45. That is a corner: the tax is continuous, and the rate jumps.

(d)

$$\left(\frac Tx\right)' = \frac{T'x - T}{x^2} = \frac{T' - T/x}{x}$$

The sign is that of T′ − T ⁄ x. The next euro pulls the average towards itself, like a new mark in a list of marks.

**Check.** (b) by the formula at 41,000: z = 2.3995 and T = (434.77 + 2,397) · 2.3995 + 991.21 = 7,786. The difference is 325. ✓

**Answer:** (a) 7,461 euros; 18.7 per cent; 32.3 cents. (b) 675 euros more. (c) Smooth at 66,760, a corner at 277,825.

</details>

**15.** Where is the x? Sometimes it is in the base, sometimes in the exponent, sometimes in both. Differentiate.

- (a) $$x^\pi$$
- (b) $$\pi^x$$
- (c) $$x^{\sqrt x}$$
- (d) $$(\ln x)^3$$
- (e) $$\ln\left(x^3\right)$$
- (f) $$2^{x^2}$$
- (g) $$\log_{10} x$$
- (h) $$(x^2 + 1)^x$$

For large x, which of (a), (b), (c), (f) and (h) grows fastest? Put the five in order.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The rule of powers wants a fixed exponent (lesson 9.3), the rule of exponentials a fixed base (lesson 9.6). If both move, neither fits, and the logarithm has to help.

(a) Fixed exponent: $$\pi\,x^{\pi - 1}$$.

(b) Fixed base: $$\pi^x\ln\pi$$.

(c) Both move. Let y be the expression: $$\ln y = \sqrt x\,\ln x$$. Differentiate both sides: $$\tfrac{y'}{y} = \tfrac{\ln x}{2\sqrt x} + \tfrac{\sqrt x}{x} = \tfrac{\ln x + 2}{2\sqrt x}$$. So

$$y' = x^{\sqrt x} \cdot \frac{\ln x + 2}{2\sqrt x}$$

(d) A power outside, a logarithm inside: $$\tfrac{3(\ln x)^2}{x}$$.

(e) The power is inside the logarithm. It comes out in front: 3 ln x, so $$\tfrac3x$$.

(f) An exponential outside, a square inside: $$2^{x^2}\ln 2 \cdot 2x$$.

(g) $$\tfrac{\ln x}{\ln 10}$$, so $$\tfrac{1}{x\ln 10}$$.

(h) Both move. $$\ln y = x\ln(x^2 + 1)$$, so

$$y' = (x^2 + 1)^x\left(\ln(x^2 + 1) + \frac{2x^2}{x^2 + 1}\right)$$

For the order compare the logarithms, as in lesson 8.6: (a) π ln x, (c) √x ln x, (b) x ln π, (h) about 2x ln x, (f) x² ln 2. In this order each is beaten by the next.

**Check.** (c) at x = 4: y = 16, and y′ = 16 · $$\tfrac{1.3863 + 2}{4} = 13.545$$. A small step: 4.001^√4.001 = 16.01355. The quotient is 13.55. ✓

**Answer:** as above. The order from slow to fast is (a), (c), (b), (h), (f).

</details>

**16.** A round hill has the profile $$y = 40 - \tfrac{x^2}{250}$$ in metres, above level ground, so it reaches from x = −100 to x = 100. On its top stands a mast of 30 metres with a lamp.

{% include figure.html name="mix9-lamp" caption="The hill with its mast. The last ray touches the hill at one point. The thick stretch of the slope below that point stays dark." %}

- (a) How far down the slope does the light reach?
- (b) Which strip of the ground lies in the dark?
- (c) How high must the mast be so that no part of the hill or the ground is dark?
- (d) To light the slope twice as far from the top, how much higher must a mast be?
- (e) A pupil says: "The hill has the slope −0.8 at its foot. So the last ray starts at the lamp with the slope −0.8." Where would this ray go?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The last ray that passes the hill touches it without cutting it: it is a tangent. The point where it touches is not known. What is known is another point of the line, the lamp. This is a tangent from outside (lessons 9.1 and 9.3).

(a) Let the ray touch the hill at x = t. Its slope is y′(t) = −$$\tfrac{2t}{250}$$. The tangent there is

$$y = 40 - \frac{t^2}{250} - \frac{2t}{250}(x - t)$$

At x = 0 it has to pass the lamp, at the height 70:

$$40 - \frac{t^2}{250} + \frac{2t^2}{250} = 40 + \frac{t^2}{250} = 70$$

So t² = 7,500 and t = 86.6. The light reaches down to 86.6 metres from the middle, where the hill is still 10 metres high.

(b) The ray has the slope −$$\tfrac{2 \cdot 86.6}{250} = -0.6928$$. From the height 10 it needs $$\tfrac{10}{0.6928} = 14.4$$ metres to the ground, and lands at 101.0. The foot of the hill is at 100. So the lowest part of the hill from 86.6 to 100 is dark, and on the ground a strip of one metre.

(c) The ray must touch at the foot, t = 100: 40 + $$\tfrac{10{,}000}{250} = 80$$. The mast must be 40 metres high.

(d) With the mast height m the rule is $$\tfrac{t^2}{250} = m$$, so t = √(250m). Twice as far means four times as high.

(e) From the height 70 with the slope −0.8 the ray would come to the ground at $$\tfrac{70}{0.8} = 87.5$$. But there the hill is still 9.4 metres high. The ray would have to go through the hill. The slope of a curve belongs to a place, and the pupil has used the slope of one place at another.

**Check.** Between the lamp and the touching point the ray is above the hill: at x = 50 it is at 70 − 34.6 = 35.4, and the hill is at 30. ✓

**Answer:** (a) To 86.6 metres. (b) From 100 to 101 metres. (c) 40 metres. (d) Four times. (e) Into the hill.

</details>

**17.** A tram leaves one stop and stands at the next, 900 metres on, exactly 60 seconds later. The speed limit is 50 kilometres an hour.

- (a) The driver says: "I was never faster than 50." Decide.
- (b) Show that it had the speed of 15 metres a second at two moments at least.
- (c) A tram gains and loses at most 1.2 metres a second in each second, for the sake of those who stand. Show that this one must have reached at least 21.3 metres a second.
- (d) How long must the timetable allow for this stretch?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Nothing is known about single moments, only a change over a whole stretch and a bound for a rate. That is the mean value theorem, lesson 9.14. "At two moments at least" adds the intermediate value theorem, lesson 8.7.

(a) The average speed is $$\tfrac{900}{60} = 15$$ metres a second, which is 54 kilometres an hour. The position is differentiable, so at some moment the speed was exactly that. The driver is wrong, and no measurement of the speed was needed.

(b) If the speed had never been *above* 15, then the average could be 15 only with 15 the whole time. But at both ends it was 0. So at some moment it was above 15. The speed is continuous, so it passed 15 on the way up and again on the way down.

(c) By the mean value theorem for the speed, v(t) ≤ 1.2t, since it starts at 0. In the same way v(t) ≤ 1.2 (60 − t), since it ends at 0. If V is the greatest speed, the graph of v lies under a trapezium: up to V in $$\tfrac{V}{1.2}$$ seconds, along, and down again. The distance is at most its area,

$$V\left(60 - \frac{V}{1.2}\right) \ge 900$$

Written as V² − 72V + 1,080 ≤ 0, this holds from 36 − √216 = 21.3 to 36 + √216. So V ≥ 21.3 metres a second, 77 kilometres an hour. The driver was not a little too fast.

(d) With V = 13.89 metres a second, which is 50 kilometres an hour: 900 = 13.89 (T − $$\tfrac{13.89}{1.2}$$), so T = 64.8 + 11.6 = 76.4 seconds. Whoever writes 60 seconds into the timetable forces the drivers to break the limit.

**Check.** (c) at 21.3: 21.3 · (60 − 17.75) = 899.9. ✓

**Answer:** (a) Wrong: 54 was passed. (c) At least 77 kilometres an hour. (d) At least 76 seconds.

</details>

**18.** When a neural network is trained, the size of the steps, called the learning rate, is lowered on the way. A common plan over T steps is half a cosine wave:

$$\eta(t) = \frac{\eta_0}{2}\left(1 + \cos\frac{\pi t}{T}\right)$$

- (a) What are the values at the start, in the middle and at the end? Find the rate η′(t).
- (b) When does the plan fall fastest? Compare with a plan that falls on a straight line from η₀ to 0.
- (c) For what part of the time is the learning rate above 90 per cent of η₀, and for what part below 10 per cent? And on the straight line?
- (d) Before the cosine many people put a warm-up: a straight climb from 0 to η₀ over the first S steps. Where is this plan continuous, and where is it differentiable? Change the warm-up so that no corner is left.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A cosine with a stretched inside: the chain rule, lesson 9.7. "Falls fastest" asks about the rate itself, so about its own level places (lesson 9.10). (d) is a function in pieces, as in lesson 9.2.

(a) η₀, half of η₀, and 0. The inside has the rate $$\tfrac\pi T$$, so

$$\eta'(t) = -\frac{\pi\eta_0}{2T}\sin\frac{\pi t}{T}$$

(b) The sine is 1 in the middle, at t = $$\tfrac T2$$. There the plan falls with $$\tfrac\pi2 \cdot \tfrac{\eta_0}{T}$$, which is 1.57 times the slope of the straight line. At the start and at the end it is level.

(c) Above 90 per cent means 1 + cos > 1.8, so cos $$\tfrac{\pi t}{T}$$ > 0.8 and $$\tfrac tT < \tfrac{\arccos 0.8}{\pi} = 0.205$$. By symmetry it is below 10 per cent for the last 20.5 per cent. The straight line has 10 per cent each. So the cosine stays large for longer, comes down quickly, and has twice the time for the fine work at the end.

(d) At t = S both pieces have the value η₀, so it is continuous. The slope jumps from $$\tfrac{\eta_0}{S}$$ to 0: a corner. Take half a cosine for the climb as well: $$\tfrac{\eta_0}{2}\left(1 - \cos\tfrac{\pi t}{S}\right)$$. It has the slope 0 at t = S, and at t = 0 too. For the training a corner does no harm, since the plan is only read at whole steps. In a machine that has to follow such a plan it would be a jolt.

**Check.** (b) with a small step round the middle: at 0.49 T the plan is at 0.5157 η₀ and at 0.51 T at 0.4843 η₀. It loses 0.0314 η₀ in 0.02 T, and that is 1.57 $$\tfrac{\eta_0}{T}$$. ✓

**Answer:** (b) In the middle, 1.57 times as fast as the line. (c) 20.5 per cent each, against 10. (d) Continuous everywhere, a corner at S.

</details>

**19.** Lesson 9.6 showed that $$y = C e^{kx}$$ has the rate $$y' = ky$$. Is there anything else with this property?

- (a) Let f be *any* function with f′ = k f for all x. Look at $$g(x) = f(x)\,e^{-kx}$$ and find g′. What follows for f?
- (b) A cup cools with $$T' = -0.05\,(T - 20)$$. Use (a) to find all functions with this property. The tea starts with 80 degrees. Give its temperature after 20 minutes.
- (c) A pupil finds that for x² at x = 2 the slope is 4 and the value is 4. "So x² has y′ = y, and it is an exponential function." Judge.
- (d) Change one thing: f′ = f². Show that $$\tfrac{1}{1 - x}$$ has this property and starts at 1. What happens at x = 1? What does that say about a forecast that takes the rate to be proportional to the square?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Is there anything else?" is a question about *all* functions. A derivative that is 0 everywhere gives the answer: such a function is constant (lesson 9.14).

(a) By the product rule and the chain rule

$$\begin{aligned} g' &= f'e^{-kx} - k f e^{-kx} \\[4pt] &= (f' - kf)\,e^{-kx} = 0 \end{aligned}$$

for every x. So g is a constant C, and $$f = C e^{kx}$$. There is nothing else. That is why nobody who knows "the rate is proportional to the amount" has to search for the function.

(b) Let u = T − 20. The 20 is constant, so u′ = T′ = −0.05u. By (a) u = C $$e^{-0.05t}$$, and

$$T = 20 + C e^{-0.05t}$$

At the start T = 80, so C = 60. After 20 minutes: 20 + 60 · e⁻¹ = 20 + 22.1 = 42.1 degrees.

(c) The equation y′ = y is meant for *all* x. For x² it says 2x = x², and that is true at 2 and at 0 and nowhere else. One place is no function.

(d) $$\left(\tfrac{1}{1 - x}\right)' = \tfrac{1}{(1 - x)^2}$$, which is the square of the function, and at 0 it is 1. As x goes to 1, the function passes every bound. The rule looks as harmless as that of (a), and it runs into infinity after a *finite* time. An exponential never does that. So a forecast with such a rule cannot be right for long: something in the model has to give way before x = 1.

**Check.** (b): the rate at the start is −0.05 · 60 = −3 degrees a minute, and the derivative of 60 $$e^{-0.05t}$$ at 0 is −3. ✓

**Answer:** (a) Only $$C e^{kx}$$. (b) 20 + 60 $$e^{-0.05t}$$, 42 degrees. (c) No. (d) It breaks down at x = 1.

</details>

**20.** A car jack is a rhombus of four steel arms, each 16 centimetres long. A long screw runs through the left and the right corner. Every turn draws these corners 2 millimetres nearer to each other, and the top goes up.

{% include figure.html name="mix9-jack" caption="The jack. The screw shortens the width w, and the height h grows." %}

- (a) Find how the height h changes with the width w.
- (b) How much does one turn lift the car at a height of 8, of 16 and of 24 centimetres?
- (c) How many turns does it take from 8 to 24 centimetres? Somebody has divided 16 centimetres by the lift of the first turn. What did they get?
- (d) The car presses down with 4,000 newtons. What force must the screw pull with at the three heights? (Without friction, force times way is the same on both sides.)

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two lengths tied together by an equation: related rates, lesson 9.8. In (c) the rate changes on the way, so one rate cannot stand for all.

(a) The halves of w and h are the legs of a right triangle with the arm as its longest side. So

$$w^2 + h^2 = 32^2 = 1{,}024$$

Differentiate with respect to w:

$$2w + 2h\,\frac{dh}{dw} = 0 \quad\text{so}\quad \frac{dh}{dw} = -\frac wh$$

(b) At h = 8: w = √(1,024 − 64) = 30.98, and one turn lifts 0.2 · $$\tfrac{30.98}{8} = 0.77$$ centimetres. At 16: w = 27.71, and 0.35 centimetres. At 24: w = 21.17, and 0.18 centimetres.

(c) From w = 30.98 to 21.17 are 9.82 centimetres, at 0.2 for each turn: 49 turns. The other calculation gives $$\tfrac{16}{0.77} = 21$$. The first turn is the best one, and the rate falls by a factor of more than four on the way. If you know both ends, use the ends and not a rate.

(d) Screw force times 0.2 = 4,000 times lift. So the force is 4,000 · $$\tfrac wh$$: 15,500 newtons, 6,900 and 3,500. Close to the ground each turn lifts much and is hard. High up it is easy and slow. With h near 0 the force passes every bound, and that is why no jack folds completely flat.

**Check.** A real turn from h = 8: w goes from 30.984 to 30.784, and h from 8 to √(1,024 − 947.66) = 8.74. That is a lift of 0.74, near 0.77 and a little less, as the rate is falling. ✓

**Answer:** (a) −w ⁄ h. (b) 7.7, 3.5 and 1.8 millimetres. (c) 49 turns, not 21. (d) 15,500, 6,900 and 3,500 newtons.

</details>

**21.** The number of primes up to x is roughly

$$f(x) = \frac{x}{\ln x}$$

(lesson 8.6). Sketch f for all x > 0 for which it has a value. Use the questions of lesson 9.13: where does it live, what sign has it, what happens at the edges, where does it rise, how does it bend?

- (a) Answer the questions.
- (b) For which numbers x is this formula no use for counting primes?
- (c) Near x = 1,000 and near x = 1,000,000: about one number in how many is a prime? Use f′.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Sketching from a formula, lesson 9.13. In (c) "one number in how many near x" is a *local* rate: the derivative and not the quotient f(x) ⁄ x.

(a) *Lives:* x > 0 but not x = 1, where ln x is 0. *Sign:* negative between 0 and 1, positive beyond 1. *Edges:* for x → 0 the top goes to 0 and the bottom to minus infinity, so f → 0. (That is no form. Both help.) At 1 from the left f goes to minus infinity, from the right to plus infinity. Far out f passes every bound, and $$\tfrac{f(x)}{x} \to 0$$.

*Rise.*

$$f' = \frac{\ln x - x \cdot \tfrac1x}{(\ln x)^2} = \frac{\ln x - 1}{(\ln x)^2}$$

It is negative from 0 to 1 and from 1 to e, and positive after e. So there is a valley at x = e with the value e.

*Bend.* Write $$f' = \tfrac{1}{\ln x} - \tfrac{1}{(\ln x)^2}$$. Then

$$f'' = -\frac{1}{x(\ln x)^2} + \frac{2}{x(\ln x)^3} = \frac{2 - \ln x}{x(\ln x)^3}$$

Negative on (0, 1): a dome. Positive from 1 to e²: a bowl. Negative beyond e² = 7.39: a dome again. So there is a point of inflection at 7.39, with the value 3.69. The dome on (0, 1) fits the rest: near 0 the slope is nearly 0, and from there the curve drops faster and faster towards the asymptote.

{% include figure.html name="mix9-primes" caption="The sketch of x ⁄ ln x: a branch below the axis between 0 and 1, an upright asymptote at 1, a valley at e and an inflection at 7.39." %}

(b) Below e it falls, and a count can never fall. So it is of no use at the beginning.

(c) At 1,000: ln x = 6.908, and $$f' = \tfrac{5.908}{47.72} = 0.124$$, one in 8. At a million: ln x = 13.816, f′ = $$\tfrac{12.816}{190.9} = 0.0671$$, one in 15. So the primes become rarer, and very slowly. Lesson 8.6 had another rule, one in ln x, which gives one in 7 and one in 14. The two differ by the term $$\tfrac{1}{(\ln x)^2}$$. Which is nearer? Counting decides: from 1,000,000 to 1,001,000 there are 75 primes, one in 13. The older rule is better. x ⁄ ln x is only a rough formula for the number of primes, some per cent too small, and **the slope of a rough formula is no better than the formula.**

**Check.** Between 1,000 and 1,100 there are 16 primes, one in 6. The rough formula has the right size. ✓

**Answer:** (a) As in the figure: valley at (e, e), inflection at (7.39, 3.69). (b) Below e. (c) One in 8 and one in 15.

</details>

**22.** A town uses 0.6 per cent less water every year. Its population grows by 1.1 per cent a year. The average household gets smaller, by 0.4 per cent a year.

- (a) How fast does the use *per household* change, and the use *per person*?
- (b) What are these changes over 20 years?
- (c) The town plans to bring its total down by 2 per cent a year, and expects the population to go on growing as before. What does each person have to save a year?
- (d) A leaflet says: "Each household saves more than 2 per cent a year. We are all being careful!" What is right about it, and what is not?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Growth in per cent, and quantities made by multiplying and dividing: take logarithms and differentiate. Products become sums of the per cent rates, quotients become differences (lessons 9.4 and 9.6).

(a) The number of households is population divided by household size, so it grows by 1.1 − (−0.4) = 1.5 per cent. The use per household is total divided by households: −0.6 − 1.5 = −2.1 per cent. Per person: −0.6 − 1.1 = −1.7 per cent.

(b) Rates are added, and over a long time they work through the exponential: $$e^{-0.021 \cdot 20} = 0.657$$, which is 34 per cent less per household. Per person $$e^{-0.017 \cdot 20} = 0.712$$, 29 per cent less. Not 42 and 34 per cent: each year takes its share from what the year before has left.

(c) −2 − 1.1 = −3.1 per cent a year.

(d) The number is right. The reason is not. A part of the saving, 0.4 of the 2.1 per cent, comes from the fact that there are fewer people in a household. Being careful is measured per person, 1.7 per cent. And that also contains new washing machines.

**Check.** Exact yearly factors: 0.994 ⁄ 1.011 = 0.98318, a fall of 1.68 per cent. To first order it was 1.7. ✓

**Answer:** (a) −2.1 and −1.7 per cent a year. (b) −34 and −29 per cent. (c) 3.1 per cent a year.

</details>

**23.** In 1943 Robert Dorfman had an idea for the blood tests of recruits. Mix a little blood from n people and test the mixture once. If it is clean, all n are clean. If not, test each of the n one by one. Let p be the share of the sick, and let the people be independent of each other.

- (a) Show that the number of tests for each person is on average $$C(n) = \tfrac1n + 1 - (1 - p)^n$$.
- (b) For p = 0.01: find a good n with the approximation $$(1 - p)^n \approx 1 - np$$. How many tests are saved?
- (c) Improve n with one round of Newton's method for C′. Does it matter?
- (d) For which p is the method of no use at all, whatever n is?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** One part falls with n and the other rises: a best value between them, of the kind a ⁄ n + bn (lesson 9.12). n is a whole number, so find the best real n and look at the neighbours. (c) is lesson 9.16 on a derivative.

(a) The mixture is one test for n people, $$\tfrac1n$$ each. The chance that at least one of n is sick is 1 − (1 − p)ⁿ. In this case each of the n needs one more test.

(b) C ≈ $$\tfrac1n + np$$, with the rate $$-\tfrac{1}{n^2} + p$$. It is 0 at $$n = \tfrac{1}{\sqrt p} = 10$$. C(10) = 0.1 + 1 − 0.9044 = 0.196. So 100 people need about 20 tests in place of 100. Four tests in five are saved.

(c) With q = 0.99 and ln q = −0.010050:

$$\begin{aligned} C' &= -\frac{1}{n^2} - q^n\ln q \\[4pt] C'' &= \frac{2}{n^3} - q^n(\ln q)^2 \end{aligned}$$

At 10: C′ = −0.01 + 0.0090893 = −0.0009107, and C″ = 0.002 − 0.0000914 = 0.0019086. The step is +0.48, so n = 10.48. The next whole numbers are 10 and 11, with C = 0.19562 and 0.19557. It does not matter at all: near a level place everything is nearly equally good. Take 10, which is easier in the laboratory.

(d) It helps if C(n) < 1 for some n, so if $$(1 - p)^n > \tfrac1n$$, which is $$1 - p > n^{-1/n}$$. How small can $$n^{-1/n}$$ get? Its logarithm is $$-\tfrac{\ln n}{n}$$, with the derivative $$\tfrac{\ln n - 1}{n^2}$$: lowest at n = e. For whole numbers compare 2 and 3: 0.7071 and 0.6934. So 3 is best, and the method can help only if 1 − p > 0.6934, that is p < 0.307. If three people in ten are sick, test everybody.

Two warnings from practice. A mixture is thinner, so one sick person among 50 may be missed. And people from one family are not independent: put them into the *same* mixture, and fewer mixtures turn out sick.

**Check.** p = 0.3 and n = 3: $$\tfrac13 + 1 - 0.343 = 0.990$$, just below 1. At p = 0.31: 1.005. ✓

**Answer:** (b) n = 10, about 0.196 tests for each person. (c) 10.48; no. (d) For p above 0.307.

</details>

**24.** Now backwards. Each of these is a derivative. Which function did it come from? Find one, and test it by differentiating.

- (a) $$6x^2 - 4x + 1$$
- (b) $$\cos 3x$$
- (c) $$2x\,e^{x^2}$$
- (d) $$\dfrac{1}{x + 5}$$ for x > −5
- (e) $$\dfrac{1}{1 + x^2}$$
- (f) $$(x + 1)\,e^x$$
- (g) $$\dfrac{x\cos x - \sin x}{x^2}$$
- (h) $$e^{-x^2}$$

How many right answers does (a) have? Which of them has the value 10 at x = 1?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** You are looking for the footprints of the rules. A factor that is the derivative of something inside: the chain rule. A sum of two terms with the same factor: the product rule. A square in the bottom and a minus in the top: the quotient rule.

(a) $$2x^3 - 2x^2 + x$$. Each power goes up by one, and the coefficient is divided by the new exponent.

(b) sin 3x has the derivative 3 cos 3x, three times too much. So $$\tfrac13\sin 3x$$.

(c) The 2x is the derivative of the exponent. So $$e^{x^2}$$.

(d) $$\ln(x + 5)$$.

(e) $$\arctan x$$. You have to know this one.

(f) $$x e^x + e^x$$ is what the product rule makes of $$x e^x$$.

(g) A square in the bottom, a difference on top: a quotient with x in the bottom. $$\tfrac{\sin x}{x}$$.

(h) You will not find one. A first idea, $$\tfrac{e^{-x^2}}{-2x}$$, fails the test: the bottom has an x of its own, and the quotient rule adds a second term. It has been proved that no combination of the functions you know has this derivative. A function with it exists all the same, and it is among the most used in statistics.

(a) has endlessly many answers: add any constant, and the derivative stays the same (lesson 9.14). With C: 2 − 2 + 1 + C = 10 gives C = 9.

**Check.** (g): $$\tfrac{\cos x \cdot x - \sin x \cdot 1}{x^2}$$. ✓ Testing is easy, finding is not. That is the way it is with this whole trade, and the next stage is about it.

**Answer:** (a) 2x³ − 2x² + x + C, with C = 9. (b) ⅓ sin 3x. (c) $$e^{x^2}$$. (d) ln(x + 5). (e) arctan x. (f) x eˣ. (g) sin x ⁄ x. (h) No formula.

</details>

## After the twenty-four

Look at what went wrong for you, and sort it.

- **You took the wrong rule.** Do Problems 2, 11 and 15 again tomorrow, without looking. For each expression say only the last operation, and do not differentiate at all. The choice is what needs training.
- **You took the right rule and lost a factor.** Test every derivative with one small step at an ordinary place, such as 0.7. It takes ten seconds.
- **The numbers were wild.** Check two things first: radians, and whether you used the rate of one place at another (Problems 4, 8, 16 and 20).
- **You found a level place and stopped.** Ask what is at the edges, and whether the level place is what the question asked for (Problems 3, 5 and 23).
- **You believed the data too quickly.** A rate from two readings carries the scatter of both (Problems 1 and 5).

One thing runs through all of it. A derivative is a statement about *one place*. It tells you what happens next, if nothing else changes. As soon as you use it for a whole stretch, you need something more: a bound that holds everywhere, a new look at each step, or a way to add up all the small changes. The third of these is the next stage.
