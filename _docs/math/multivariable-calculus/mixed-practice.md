---
title: "Stage 13 Mixed Practice"
description: "Twenty-four problems from the whole stage on multivariable calculus, in no order and without labels, each with a complete solution. Two hoses and one adapter, a school for three villages, a window that streams with water, a caravan that refuses to stand level: several things change at once in each of them, and nobody tells you which tool to take. You practise asking the right question first. What depends on what, what is held still, and what is being asked: a rate, a best place, or a total?"
kind: practice
level: Advanced
time: 3 h
math: true
prereqs:
  - /math/multivariable-calculus/the-gaussian-integral/
next:
  - /math/multivariable-calculus/paper-lab/
---

A lesson on gradients asks for a gradient. Outside, nobody does. You are asked which hose should get the new adapter, or why the window streams although the heating is on. Several things change at once, and the first question is which of them depends on which.

This page has twenty-four problems from all thirteen lessons, in no order.

## How to work

The four moves stay the same, in writing:

1. **Asked.** A rate, a place, a total, a yes or no? In which unit?
2. **Plan.** First write down what depends on what. Then listen to the question. "How much does it change if …" wants a **derivative**, and you must say what is held still. "What is best" wants a **flat place**, or, if there is a limit, **two gradients in one line**. "How much altogether", "on average" and "what share" want an **integral**, and the shape of the region chooses the coordinates. "Step by step towards" wants the **eigenvalues of the Hessian**.
3. **Work.** Draw the region or the map of contour lines, even badly. Most mistakes on this page are mistakes of the picture and not of the algebra.
4. **Close.** Put the answer back. Then test an extreme case, and ask what the model leaves out.

Every solution opens with a line called **Recognise it**. It says what in the wording gives the kind of problem away. Read it even where you were right.

Do them in two sittings of twelve.

## Problems 1 to 12

**1.** Answer without calculating, or nearly. One line of reason for each.

- (a) At a point of a hillside, the ground rises by 5 per cent towards the east and falls by 12 per cent towards the north. How steep is it at most? In which direction can you walk level?
- (b) At a level place $$f_{xx} = 4$$, $$f_{yy} = 1$$ and $$f_{xy} = -3$$. Both slices bend upwards. Is it a lowest place?
- (c) A double integral runs over $$0 \le x \le 1$$ and, for each x, over $$x^2 \le y \le 1$$. Write the limits for the other order.
- (d) A workshop has 80 hours a week, and at its best plan the multiplier is λ = 2.5 euros per hour. Somebody offers one more hour for 3 euros, and somebody else up to ten more hours for 2 euros each. What do you say?
- (e) f is convex and has a flat place. Can there be a lower place somewhere else? Can there be another place that is just as low?
- (f) For a change of variables from (u, v) to (x, y) the Jacobian determinant is 3 at some place. What is it for the way back?
- (g) What is $$\iint e^{-(x^2+y^2)/8}\,dx\,dy$$ over the whole plane?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** None of these wants a calculation. Each asks for one fact that you can say in a sentence. If a sentence is missing, that lesson deserves a second visit.

(a) The gradient is (0.05, −0.12) and its length is **0.13**, so 13 per cent. Level is every direction at a right angle to it: (12, 5), or the opposite (lesson 13.3).

(b) No. $$4\cdot1 - (-3)^2 = -5$$ is negative, so it is a **pass**. Walk along (1, 1): the bend is 4 − 6 + 1 = −1 (lesson 13.7).

(c) $$0 \le y \le 1$$ and $$0 \le x \le \sqrt y$$ (lesson 13.11).

(d) The first offer is no, since the hour brings 2.5 and costs 3. The second begins well. But λ is the value of the *next* hour, not of the tenth. It usually falls as the hours grow. So take some, and look at λ again (lesson 13.8).

(e) Lower: never. Just as low: yes, a gutter has a whole line of them (lesson 13.9).

(f) $$\tfrac13$$ (lesson 13.12).

(g) Here 2σ² = 8. So the volume is 2πσ² = **8π** (lesson 13.13).

**Check.** (b) $$f = 2x^2 - 3xy + \tfrac12y^2$$ has these derivatives. At (1, 1) it is −0.5, below the 0 of the level place ✓.

**Answer:** (a) 13 per cent, level along (12, 5). (b) No, a pass. (c) y from 0 to 1, x from 0 to √y. (d) No to the first, some of the second. (e) Never lower, possibly equal. (f) 1/3. (g) 8π.

</details>

**2.** *Two hoses and one adapter.* A garden pool is filled by two hoses at the same time. The thin one alone would need x = 6 hours, the thick one alone y = 3 hours. In a drawer there is one adapter. On whichever hose it is put, that hose alone would need half an hour less.

- (a) How long do both together need, as a formula in x and y, and here?
- (b) Which hose should get the adapter? Answer first with derivatives, and then exactly.
- (c) A different adapter makes the water of one hose flow 20 per cent faster. Which hose now?
- (d) "The slow one is the bottleneck, so the slow one must be helped." When would that be right?
- (e) Show that $$x\,T_x + y\,T_y = T$$. What does it say in words?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Which of the two should be changed" compares two partial derivatives of one result.

(a) In one hour they fill 1/x + 1/y of the pool. So

$$\begin{aligned} T &= \frac{1}{1/x + 1/y} = \frac{xy}{x + y} \\[4pt] T(6, 3) &= \frac{18}{9} = 2\text{ hours} \end{aligned}$$

(b) By the quotient rule, with the other letter held still:

$$\begin{aligned} T_x &= \frac{y^2}{(x+y)^2} = \frac{9}{81} = \frac19 \\[4pt] T_y &= \frac{x^2}{(x+y)^2} = \frac{36}{81} = \frac49 \end{aligned}$$

*Half an hour at the thick hose is worth four times as much.* Exactly: with the adapter on the thin one, 5.5 · 3/8.5 = 1.941 hours, which saves 3.5 minutes. On the thick one, 6 · 2.5/8.5 = 1.765 hours, which saves **14 minutes**.

(c) The thin one then needs 6/1.2 = 5 hours, and T = 15/8 = 1.875. The thick one needs 2.5 hours, and T = 1.765 again. **Still the thick one**, but the lead is smaller. Twenty per cent of a small flow is little water.

(d) If each had its own half to do, and the end had to wait for the slower one. Then the time is the larger of two numbers, and help for the faster one is lost. (*One after the other* is a third case. There the times add, and half an hour less is worth the same at either hose.) Here they work side by side on one thing, and nobody waits. *Before you look for the bottleneck, ask whether anybody is waiting.*

(e) Put in: $$\frac{xy^2 + yx^2}{(x+y)^2} = \frac{xy(x+y)}{(x+y)^2} = T$$. In words: if *both* hoses become 1 per cent slower, the filling takes 1 per cent longer. The two shares are $$\tfrac69$$ of an hour and $$\tfrac{12}9$$ of an hour.

**Check.** Two equal hoses: $$T_x = T_y = \tfrac14$$, so it does not matter which one gets it ✓.

**Answer:** (a) xy/(x + y), 2 hours. (b) The thick one: 14 minutes against 3.5. (c) The thick one. (d) If somebody has to wait. (e) Both 1 per cent slower, the whole 1 per cent slower.

</details>

**3.** *The last of the water.* A glass is a cylinder with the radius r = 3 centimetres and the height h = 14 centimetres. You tilt it slowly and let the water run out, until the surface touches the rim on one side and cuts the bottom exactly in half.

{% include figure.html name="mx-glass" caption="Left, the tilted glass from the side. Right, its bottom seen from above: over half of it there is still water, and the more the further it is from the middle line." %}

- (a) Guess first: which share of the full glass is still in it?
- (b) Describe the half of the bottom that is under water, and the depth over each of its points, measured along the glass.
- (c) Work out the volume.
- (d) A round glass, and there is no π in the answer. Find the reason with another way of cutting.
- (e) How far must you tilt it so that exactly *half* of the full glass remains? No integral is needed.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A volume over a flat region, with a height that changes from place to place. That is a double integral, and the region is half a disc, which asks for polar coordinates.

(b) Let x be the distance from the middle line. The surface is flat, so the depth grows in proportion to x, from 0 at the line to h at the rim: **depth = hx/r**. The region is $$0 \le \rho \le r$$, −90° ≤ θ ≤ 90°, with x = ρ cos θ.

(c)

$$\begin{aligned} V &= \int_{-\pi/2}^{\pi/2}\int_0^r \frac hr\,\rho\cos\theta\;\rho\,d\rho\,d\theta \\[4pt] &= \frac hr\cdot\frac{r^3}{3}\cdot 2 = \tfrac23 r^2h \end{aligned}$$

That is 2/3 · 9 · 14 = **84 cubic centimetres**. The full glass holds π · 9 · 14 = 396. So **21 per cent** remain. *Most people guess a quarter or more.*

(d) Cut at a right angle to the middle line. At the distance y from the centre the piece is a *triangle* with the base $$x = \sqrt{r^2 - y^2}$$ and the height hx/r. Its area is $$\tfrac12\cdot\tfrac hr(r^2 - y^2)$$. The root has disappeared, and only a polynomial is left to integrate. No circle is ever measured, so no π can come in.

(e) Until the surface touches the rim on one side and the *edge of the bottom* on the other. Water and air then have the same shape. Seen from the glass, the surface climbs h = 14 over the width 2r = 6. So the glass leans by arctan(14/6) = 67 degrees from upright. (In (c) it was arctan(14/3) = 78 degrees.)

**Check.** The way of (d): $$\frac{h}{2r}\int_{-r}^{r}(r^2 - y^2)\,dy = \frac{h}{2r}\cdot\frac{4r^3}{3} = \tfrac23r^2h$$ ✓.

**Answer:** (b) Half a disc, depth hx/r. (c) ⅔r²h = 84 cm³, 21 per cent. (d) The cuts are triangles. (e) Until it just covers the whole bottom.

</details>

**4.** *The electricity bill in January.* A house is kept at 20 degrees by a heat pump. It loses 0.2 kilowatts of heat for each degree of difference between inside and outside. For each kilowatt of electricity the pump delivers 4 + 0.1T kilowatts of heat, where T is the temperature outside in degrees Celsius. (The numbers are invented, but typical.)

- (a) How much electric power does the pump take at 0 degrees, and at −10 degrees?
- (b) Outside it gets one degree colder. By how much does the power rise at T = 0? Draw what depends on what, and split the rise into its roads.
- (c) The heat needed at −10 degrees is one and a half times that at 0 degrees. Why is the bill twice as high?
- (d) How much do you save if you are content with 19 degrees inside? Is that the same number at −10?
- (e) In a month with the mean temperature 0, half of the days had −10 and half +10. Was the bill that of a month with 0 degrees every day?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The outside temperature enters twice: in the heat that is needed, and in how well the pump works. One cause and two roads: the chain rule.

(a) Need N = 0.2(20 − T), yield C = 4 + 0.1T, power P = N/C. At 0: 4/4 = **1 kilowatt**. At −10: 6/3 = **2 kilowatts**.

(b)

$$\begin{aligned} \frac{dP}{dT} &= \underbrace{\frac1C\cdot(-0.2)}_{\text{need}} + \underbrace{\Bigl(-\frac{N}{C^2}\Bigr)\cdot0.1}_{\text{yield}} \\[4pt] &= -0.05 - 0.025 = -0.075 \end{aligned}$$

One degree colder costs **75 watts** more, 7.5 per cent. *Two thirds because more heat is needed, one third because the pump finds it harder.* Whoever thinks only of the heat overlooks a third.

(c) 1.5 times the need, and only 3/4 of the yield: 1.5/0.75 = 2. The two roads multiply here. The straight line of (b) would give 1.75, so it is already too low.

(d) Now only the need changes: $$\frac{\partial P}{\partial T_{\text{in}}} = \frac{0.2}{C}$$. At 0 degrees that is 0.05 kilowatts or **5 per cent**. At −10 it is 0.2/3 = 0.067 kilowatts, *more* in kilowatts, but only 3.3 per cent of 2. So the well-known sentence "one degree saves so and so many per cent" depends on the weather.

(e) No. At +10: 2/5 = 0.4 kilowatts. The mean of 2 and 0.4 is **1.2**, not 1. P bends upwards as a function of T, and then the mean of the values lies above the value at the mean (lesson 9.10).

**Check.** Directly: $$P = \frac{40 - 2T}{40 + T}$$, $$P' = \frac{-120}{(40 + T)^2}$$, at 0: −120/1,600 = −0.075 ✓.

**Answer:** (a) 1 and 2 kW. (b) 75 W: 50 from the need, 25 from the yield. (c) Need times 1.5, yield times 0.75. (d) 5 per cent at 0, 3.3 per cent at −10. (e) No, 20 per cent more.

</details>

**5.** *A school for three villages.* Three villages get one new school. In A live 60 children, in B 30, in C 40. On the map, in kilometres, A = (0, 0), B = (8, 0) and C = (0, 6). The ways are straight, and the sum of all ways to school shall be as short as possible.

- (a) Write the sum S(x, y). Where does it have no gradient?
- (b) Somebody proposes the centre of gravity of all children. Compare it with a school in village A.
- (c) Show that no place at all is better than A, although fewer than half of the children live there.
- (d) Families move away from A. From how many children on is A no longer the best place?
- (e) For which other question would the centre of gravity be the right answer? And for which the point (4, 3)?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "As short as possible" and no limit: look for the flat places. But a sum of distances has kinks, and a kink can be the lowest place without any derivative being 0 there.

(a)

$$\begin{aligned} S &= 60\sqrt{x^2 + y^2} + 30\sqrt{(x-8)^2 + y^2} \\ &\quad + 40\sqrt{x^2 + (y-6)^2} \end{aligned}$$

It has no gradient in the three villages, since a distance has the shape of a cone with its tip there.

(b) Centre of gravity: (30 · 8/130, 40 · 6/130) = (1.85, 1.85), with S = **531 kilometres**. In A: 30 · 8 + 40 · 6 = **480 kilometres**.

(c) Walk away from A by a short piece t in the direction **u**. The children of A have 60t more. B and C pull with arrows of the lengths 30 and 40, towards the east and towards the north. Together they are the arrow (30, 40) of length 50. So they save at most 50t. *The way grows by at least 10t in every direction.* So A is lowest among its neighbours. And S is a sum of convex functions, so it is convex, and then a place that is lowest among its neighbours is lowest of all.

{% include figure.html name="mx-school" caption="The three villages. The arrows at A show how hard B and C pull at a school that stands in A." %}

(d) **Below 50.** The pull of the two others is 50, whatever A does. At fewer than 50 children the school leaves A and moves off in the direction (3, 4).

(e) The centre of gravity makes the sum of the *squares* of the ways smallest (lesson 12.13). It fears long ways more than many ways. The point (4, 3) lies 5 kilometres from each village, and it makes the *longest* way as short as possible. *Three fair people can want three different schools. Mathematics cannot decide between them, but it can say what each of them is counting.*

**Check.** One hundred metres to the east of A: S = 60 · 0.1 + 30 · 7.9 + 40 · 6.0008 = 483.03, so 3 kilometres more than in A. One hundred metres in the direction (3, 4), where B and C pull hardest, S = 481.02. That is still 1 kilometre more ✓.

**Answer:** (b) 531 against 480 km. (c) 60 is more than the pull of 50. (d) From 49 on. (e) For the sum of the squares; for the longest way.

</details>

**6.** *Where two roofs meet.* A house has the shape of an L. Over one wing the roof rises towards the east by 0.8 metres per metre, over the other towards the north by 0.6. At the inner corner the two roofs meet in a valley, and all the water runs together there. The tile maker writes: "Watertight from a slope of 0.5 on."

{% include figure.html name="mx-valley" caption="The inner corner of the house from above. The thin lines join places of equal height. The thick line is the valley." %}

- (a) In which direction does the valley run on the plan?
- (b) How steep is it?
- (c) Check with the gradient of each roof.
- (d) Is the maker's condition met?
- (e) Show that for any two such roofs the slopes satisfy $$\frac1{s^2} = \frac1{s_1^2} + \frac1{s_2^2}$$. What follows from it for every valley?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The slope *in a certain direction* that is not the steepest one: a directional derivative.

(a) In the valley both roofs have the same height: 0.8x = 0.6y. So y : x = 4 : 3, and the valley runs along (0.6, 0.8), nearer to the north.

(b) After 5 metres along that line, at x = 3 and y = 4, the height is 2.4 metres. The slope is 2.4/5 = **0.48**.

(c) East roof: (0.8, 0) · (0.6, 0.8) = 0.48. North roof: (0, 0.6) · (0.6, 0.8) = 0.48 ✓. *Both must agree, since the valley belongs to both.*

(d) Each roof alone is steep enough. **The valley is not.** It is flatter than the way straight down either roof, and the water of both runs in it. This is why roofers line a valley with sheet metal, and why old houses leak there first.

(e) Go up to the height 1. On the first roof that takes $$1/s_1$$ metres towards the east, on the second $$1/s_2$$ towards the north. The point of the valley with the height 1 therefore lies at $$(1/s_1, 1/s_2)$$, at the distance 1/s from the corner. Pythagoras gives the formula. *So a valley is always flatter than each of its two roofs.* For two equal roofs it is s₁/√2.

**Check.** 1/0.64 + 1/0.36 = 1.5625 + 2.7778 = 4.3403, and 1/0.48² = 4.3403 ✓.

**Answer:** (a) Along (3, 4). (b) 0.48. (d) No, not in the valley. (e) The valley is always flatter than both roofs.

</details>

**7.** *The blue circle.* The map on a phone shows a blue point and around it a pale circle. The maker says: "The accuracy is 15 metres. That is the radius within which you are with a chance of 68 per cent." Suppose that the errors towards the east and towards the north are bells with the same σ and have nothing to do with each other.

- (a) Show that the share within the distance R of the true place is $$1 - e^{-R^2/(2\sigma^2)}$$.
- (b) How large is σ? "In a bell, 68 per cent lie within one σ, so σ is 15 metres." What is wrong?
- (c) Within which radius are you with 95 per cent? And what is the share within 30 metres?
- (d) At which place are you most probably? At which *distance* from the blue point?
- (e) You stand still, and in one minute the phone measures 60 times. May you divide the 15 metres by √60?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A share within a circle, and a round hill above it. Cut it into rings. (They are the bales of hay from Problem 7 of lesson 13.13. Did the phone remind you of them?)

(a) The hill is $$\frac{1}{2\pi\sigma^2}e^{-r^2/(2\sigma^2)}$$, a ring has the area 2πr dr. So

$$\begin{aligned} \int_0^R \frac{r}{\sigma^2}\,e^{-r^2/(2\sigma^2)}\,dr &= \Bigl[-e^{-r^2/(2\sigma^2)}\Bigr]_0^R \\[4pt] &= 1 - e^{-R^2/(2\sigma^2)} \end{aligned}$$

(b) From $$e^{-225/(2\sigma^2)} = 0.32$$ it follows that σ = 15/√(−2 ln 0.32) = 15/1.510 = **9.9 metres**. The 68 per cent within one σ belong to *one* direction, to a strip. A circle of radius σ lies inside that strip and holds only $$1 - e^{-1/2}$$ = 39 per cent.

(c) R = σ√(−2 ln 0.05) = 9.94 · 2.448 = **24.3 metres**. Within twice the radius the exponent is four times as large: 1 − 0.32⁴ = **99 per cent**. *Doubling the circle does far more here than in one direction.*

(d) The most probable *place* is the blue point itself. Each square metre there is the best one. The most probable *distance* is where $$r\,e^{-r^2/(2\sigma^2)}$$ is largest: at r = σ, about 10 metres. A ring further out is thinner in probability but longer. *Both are true, and they answer different questions.*

(e) Where does √60 come from? For independent errors the squares add (lesson 13.13). So the sum of 60 errors has the width σ√60, and the mean, a sixtieth of the sum, has σ/√60. That holds only if the 60 errors have nothing to do with each other. But they do. The satellites have hardly moved in a minute, and the house wall that reflects the signal has not moved at all. The mean of 60 readings with the same error has the same error. Stage 14 takes this up.

**Check.** 1 − $$e^{-15^2/(2\cdot 9.94^2)}$$ = 1 − $$e^{-1.139}$$ = 0.680 ✓.

**Answer:** (b) 9.9 m; that rule is for one direction. (c) 24.3 m; 99 per cent. (d) At the point; at the distance σ, about 10 m. (e) No, since the errors hang together.

</details>

**8.** *A parcel and three metres of ribbon.* A box with the edges x and y and the height z is tied with 300 centimetres of ribbon, once lengthwise and once across. (Without the bow.)

{% include figure.html name="mx-ribbon" caption="The ribbon runs twice along x, twice along y and four times along the height." %}

- (a) Which box has the largest volume?
- (b) How much does one more centimetre of ribbon bring? How much do ten bring, by λ and exactly?
- (c) The parcel has to go onto a shelf that is only 20 centimetres high. Which box now? What is one centimetre of ribbon worth now, and what one centimetre of shelf?
- (d) Another shelf is 30 centimetres high. What is one centimetre of that shelf worth?
- (e) A pupil sets the gradient of the volume to **0** and finds places. Which ones?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "The largest, with this much ribbon": something is to be best under a limit.

(a) V = xyz with 2x + 2y + 4z = 300. The gradients must lie in one line:

$$yz = 2\lambda, \qquad xz = 2\lambda, \qquad xy = 4\lambda$$

The first two give x = y, the second and third y = 2z. Then 4z + 4z + 4z = 300: **z = 25, x = y = 50**. The volume is 62,500 cubic centimetres, 62.5 litres. It is the largest and not the smallest, since V falls to 0 towards every edge of the triangle of allowed boxes. *Each of the three directions gets the same length of ribbon, 100 centimetres.*

(b) λ = xy/4 = **625 cubic centimetres** for each centimetre. Ten would bring 6.25 litres. Exactly V = 4z³ with z = 310/12: 68,961, so 6.46 litres more. The volume grows with the cube of the ribbon, so here the price *rises* with the amount.

(c) The best box is too high, so the shelf decides: z = 20. The rest of the ribbon is 2x + 2y = 220, so **x = y = 55**, and V = 60,500. The ribbon is now worth yz/2 = 550 per centimetre. For the shelf, one centimetre more height brings xy = 3,025, but it uses 4 centimetres of ribbon, worth 2,200. What is left is **825**.

(d) **Nothing.** The best box is 25 high and does not touch the shelf. *A limit that does not bind has the price 0.*

(e) From yz = xz = xy = 0 it follows that at least two edges are 0. Those are the *smallest* boxes. The gradient of V looks for a place where more of everything does not help, and there is none.

**Check.** (c) With z = 21 and x = y = 54: 61,236, which is 736 more. The straight line promised 825, with the bend it is less ✓.

**Answer:** (a) 50 by 50 by 25 cm, 62.5 litres. (b) 625 cm³; 6.25 against 6.46 litres. (c) 55 by 55 by 20; 550 and 825 cm³. (d) 0. (e) The empty boxes.

</details>

**9.** *Take a deep breath.* You breathe n times a minute, v litres each time. But d = 0.15 litres of every breath only fill the mouth and the windpipe and come out again unused. So the fresh air that reaches the lung is A = n(v − d) litres per minute. At rest n = 12 and v = 0.5.

- (a) How much air moves in a minute, and how much of it is fresh air for the lung?
- (b) Work out all three partial derivatives, with units.
- (c) What helps more: 10 per cent more breaths or 10 per cent deeper ones?
- (d) A frightened person takes 24 breaths of 0.25 litres. What do you notice?
- (e) Somebody builds a snorkel of one metre, with 0.2 litres of space in the tube. How much fresh air is left at rest? How deep must a breath be to make up for it, and how many breaths would be needed instead?
- (f) By the formula, two breaths of 3 litres are better still. What does it leave out?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** One result, three causes, "what helps more": compare derivatives, but only after you have made the units comparable.

(a) 12 · 0.5 = **6 litres**, and 12 · 0.35 = **4.2 litres**.

(b) $$A_n = v - d = 0.35$$ litres per breath. $$A_v = n = 12$$ per minute, so for each litre of depth 12 litres a minute. $$A_d = -n = -12$$.

(c) *0.35 and 12 cannot be compared*, since one belongs to a breath and the other to a litre. Ten per cent are 1.2 breaths or 0.05 litres. That gives 1.2 · 0.35 = 0.42 and 0.05 · 12 = **0.6**. Deeper is better. Each extra breath pays the 0.15 litres again, each deeper one does not.

(d) Again 6 litres move in a minute. But the lung gets only 24 · 0.10 = **2.4** instead of 4.2. *As much air goes in and out as before, and it does not arrive.* This is why "slow and deep" is good advice.

(e) Now d = 0.35, and A = 12 · 0.15 = **1.8 litres**, less than half. By depth: v = 0.35 + 0.35 = **0.7 litres**. By number: 4.2/0.15 = **28 breaths**. Whoever does not notice it breathes faster, which is the dearer way. *And do not try it.* One metre down, the water presses with 100 grams on each square centimetre of the chest. Nobody can breathe in against that for long, however deep or fast. The formula knows nothing about it. Real snorkels are shorter than 40 centimetres.

(f) The work of breathing. The lung and the ribs are springs, and stretching a spring twice as far costs four times the work. *Between many shallow breaths, which waste air, and few deep ones, which waste force, lies a best one, and the body finds it without calculus.* And a formula says nothing about whether such a breath fits at all.

**Check.** (c) Exactly: 13.2 · 0.35 = 4.62 and 12 · 0.40 = 4.8. The gains are 0.42 and 0.6 ✓.

**Answer:** (a) 6 and 4.2 L. (b) 0.35 L, 12 and −12 per minute. (c) Deeper: 0.6 against 0.42. (d) 2.4 L for the same 6. (e) 1.8 L; 0.7 L deep or 28 breaths. (f) The work of stretching.

</details>

**10.** *How many people were there?* An evening on a large square, with the stage at the wall of a house. At the stage 4 people stand on each square metre. Further back it gets emptier: at the distance r metres there are $$4e^{-r/10}$$ on a square metre, in every direction in front of the wall. A newspaper writes: "The square was full to a depth of 50 metres, with 4 people on every square metre, so almost 16,000 came."

- (a) How does the newspaper get its number?
- (b) How many people were really there?
- (c) How many stood within 10 metres of the stage? Within which distance did half of them stand?
- (d) Where is the crowd densest? At which distance do most people stand?
- (e) The length 10 metres is an estimate from a photo and may be wrong by 10 per cent. What does that do to the number?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A total over a region, and the density depends only on the distance: polar coordinates, and the factor r must not be forgotten.

(a) Half a disc of radius 50: ½ · π · 2,500 · 4 = 15,708.

(b)

$$\begin{aligned} N &= \int_0^{\pi}\int_0^{\infty} 4e^{-r/10}\,r\,dr\,d\theta \\[4pt] &= 4\pi\cdot 10^2 = 400\pi \approx \mathbf{1{,}257} \end{aligned}$$

since $$\int_0^\infty r\,e^{-r/b}\,dr = b^2$$ (lesson 10.10). *The front rows were full, and the newspaper took them for the whole square.* It is wrong by more than a factor of 12.

(c) By parts, the share within r = bs is $$1 - (1 + s)e^{-s}$$. For s = 1 that is 1 − 2/e = 0.264, so **332 people**. Half: (1 + s)$$e^{-s}$$ = ½ gives s = 1.678 by trying, so **17 metres**.

(d) Densest at the stage. But on a half ring at the distance r there are $$4\pi r\,e^{-r/10}$$ people per metre of depth, and that is largest at r = **10 metres**. Close to the stage it is tight, but there is little room.

(e) N = 4πb² grows with the square: 10 per cent in b are about **20 per cent** in N, from 1,018 to 1,521. *Report "between 1,000 and 1,500", not "1,257".*

**Check.** Forget the factor r, and you get 4π · 10 = 126 "people per metre". The unit gives the mistake away ✓.

**Answer:** (a) Half a disc, all full. (b) 1,257. (c) 332; 17 m. (d) At the stage; at 10 m. (e) About 20 per cent.

</details>

**11.** *The best biscuit.* A baker has tried many trays and fitted a formula to the marks of the tasters. Let s be the sugar above 100 grams, in steps of 10 grams, and t the time in the oven above 12 minutes, in minutes. The mark is

$$f(s, t) = 70 + 10s + 11t - 2s^2 - 3st - 2t^2$$

- (a) Find the best biscuit and its mark. Prove that it is a highest place.
- (b) An assistant first looks for the best time at 100 grams of sugar, then keeps this time and looks for the best sugar. Where does this end after one round?
- (c) In which direction may the baker be careless, and in which not? How far may one go in each until one point is lost?
- (d) What do these two directions mean in the bakery?
- (e) The oven always gives one minute too much. Is it better to leave the sugar as it is, or to change it?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The best of two numbers without a limit: a flat place. "Careless in which direction" asks for the eigenvectors of the Hessian.

(a) $$f_s = 10 - 4s - 3t = 0$$ and $$f_t = 11 - 3s - 4t = 0$$ give s = 1, t = 2. So **110 grams, 14 minutes**, and f = 70 + 10 + 22 − 2 − 6 − 8 = **86**. The Hessian has the rows (−4, −3), (−3, −4), with the determinant 7 and a negative corner: highest place. f has degree 2 and bends downwards everywhere, so it is the highest of all.

(b) With s = 0: t = 11/4 = 2.75, mark 85.1. Then s = (10 − 8.25)/4 = 0.44, mark 85.5. *Each step is right by itself, and still the assistant is not at the top.* The line of best times slopes: with more sugar, less time.

(c) Measured in these steps of 10 grams and one minute. Eigenvalues of H: −1 for (1, −1)/√2 and −7 for (1, 1)/√2. At the distance δ from the top the loss is ½ · 1 · δ² or ½ · 7 · δ². One point is lost at δ = √2 = **1.41** along (1, −1), but already at **0.53** along (1, 1).

{% include figure.html name="mx-biscuit" caption="Lines of equal marks: one, four and nine points below the best. The cross shows the best biscuit." %}

(d) (1, −1) is more sugar and less time: the biscuits brown faster with sugar, so the shorter time makes up for it. (1, 1) is more of both, and they burn. Ten grams more and one minute less cost ½ · 1 · 2 = 1 point, ten grams more and one minute more cost 7.

(e) t = 3 is given. Then the best s is (10 − 9)/4 = 0.25: *less* sugar, 102.5 grams. The mark is 85.1, against f(1, 3) = 84. **Change it.** A mistake in one thing can be repaired in part by the other.

**Check.** f(2, 1) = 70 + 20 + 11 − 8 − 6 − 2 = 85, one point below 86 ✓.

**Answer:** (a) 110 g, 14 min, 86. (b) At s = 0.44, t = 2.75 with 85.5. (c) 1.41 along (1, −1), 0.53 along (1, 1). (d) More sugar with less time forgives, more of both burns. (e) Take less sugar: 85.1 against 84.

</details>

**12.** *Which mast does your phone take?* A weak phone mast stands at A = (0, 0), a strong one with four times the power at B = (3, 0), in kilometres. A phone takes the mast that it receives more strongly. In open country the strength falls with the square of the distance.

- (a) On which line are both equally strong? What shape does the area of the weak mast have?
- (b) A farm lies 4 kilometres to the *west* of A, so A is between the farm and B. Which mast does it take?
- (c) You stand on the border at (1, 0) and walk straight to the north. Which mast wins?
- (d) In a town the strength falls with the fourth power of the distance. What is the border now? For whom is this good?
- (e) What happens to the border if both masts are equally strong?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Where are two functions equal" is a contour line: the line on which their quotient is 1.

(a) $$\frac{1}{x^2 + y^2} = \frac{4}{(x-3)^2 + y^2}$$. Cross-multiply:

$$\begin{aligned} (x-3)^2 + y^2 &= 4x^2 + 4y^2 \\ 3x^2 + 6x + 3y^2 &= 9 \\ (x+1)^2 + y^2 &= 4 \end{aligned}$$

**A circle** around (−1, 0) with the radius 2. The area of the weak mast is the disc inside. *The mast does not stand in the middle of its own area.*

{% include figure.html name="mx-masts" caption="The two masts and the area of the weak one: in open country the inner disc, in the town the larger one." %}

(b) On the axis the disc goes from −3 to 1. The farm at −4 lies outside. **It takes B**, although A is nearer and lies on the way. Test: 1/16 = 0.063 against 4/49 = 0.082.

(c) The circle is vertical at (1, 0) and bends to the west. Whoever walks straight on leaves it: **B**. At (1, 0.5): 1/1.25 = 0.80 against 4/4.25 = 0.94.

(d) Equal if $$r_B^4 = 4r_A^4$$, so $$r_B = \sqrt2\,r_A$$:

$$\begin{aligned} (x-3)^2 + y^2 &= 2x^2 + 2y^2 \\ (x+3)^2 + y^2 &= 18 \end{aligned}$$

Again a circle, now with the radius 4.24, and its area is 4.5 times as large. *The faster the strength falls, the more nearness counts and the less power.* It is good for the weak mast.

(e) The squares cancel, and what is left is a straight line, x = 1.5. It is the limit of circles that grow without end.

**Check.** (a) At (1, 0): 1/1 = 1 and 4/4 = 1 ✓. At (−3, 0): 1/9 and 4/36 ✓.

**Answer:** (a) The circle around (−1, 0) with the radius 2, a disc. (b) B. (c) B. (d) The circle around (−3, 0) with the radius 4.24; for the weak mast. (e) The straight line halfway.

</details>

## Problems 13 to 24

**13.** *The window that streams.* Air can carry only so much water, and the more the warmer it is. If air is cooled, there comes a temperature at which it is full: the **dew point** D. On everything colder than D, water settles. Weather services find D from the temperature T (in degrees Celsius) and the relative humidity H (a share between 0 and 1) with

$$\begin{aligned} g(D) &= g(T) + \ln H \\[4pt] g(T) &= \frac{17.62\,T}{243.12 + T} \end{aligned}$$

In a bedroom it is 20 degrees, and H = 0.50.

- (a) Without solving for D, find how D changes with H and how it changes with T, as formulas.
- (b) Here D = 9.26. How much does D rise if the humidity rises by one percentage point? And if the room gets one degree warmer and H stays the same?
- (c) The inside of the window pane is at 11 degrees. From which humidity on does it stream? Estimate with (b), then calculate exactly.
- (d) "Then I heat the room to 22 degrees, and the window stays dry." Somebody else says: "Heating raises the dew point, you have just worked it out." Who is right?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** D is hidden in an equation, and you are asked how it reacts: implicit differentiation. In (d) the question is which quantity is really held still.

(a) Move everything to one side: G = g(D) − g(T) − ln H = 0. Then

$$\begin{aligned} \frac{\partial D}{\partial H} &= -\frac{G_H}{G_D} = \frac{1}{H\,g'(D)} \\[4pt] \frac{\partial D}{\partial T} &= -\frac{G_T}{G_D} = \frac{g'(T)}{g'(D)} \\[4pt] g'(T) &= \frac{17.62\cdot243.12}{(243.12 + T)^2} \end{aligned}$$

(b) g′(9.26) = 0.0673 and g′(20) = 0.0619. So one percentage point brings 0.01/(0.5 · 0.0673) = **0.30 degrees**, and one degree at the same H brings 0.0619/0.0673 = **0.92 degrees**.

(c) 11 − 9.26 = 1.74 degrees, and 1.74/0.297 = 5.9. So from about **56 per cent** on. Exactly: ln H = g(11) − g(20) = 0.7627 − 1.3393 = −0.5766, H = 0.562. *One shower without an open window is enough.*

(d) The second person has used $$\partial D/\partial T$$ *with H held still*. But whoever heats a room adds no water. The amount of water stays the same, and so H *falls*: ln H falls by exactly as much as g(T) rises, down to H = 0.44. The right side g(T) + ln H does not move at all, and **D stays at 9.26**. Heating does not dry the air, and it does not raise the dew point either. It helps because the *pane* gets warmer. *What lowers D is less water: open the window for five minutes.*

**Check.** g(9.26) = 163.16/252.38 = 0.6465, and g(20) + ln 0.5 = 1.3393 − 0.6931 = 0.6462 ✓.

**Answer:** (a) 1/(H g′(D)) and g′(T)/g′(D). (b) 0.30 and 0.92 degrees. (c) About 56 per cent. (d) The first is nearer to the truth: with the same water D stays where it is, and only the pane gets warmer.

</details>

**14.** *The kiosk in the round park.* A park is a disc with the radius R = 300 metres. Visitors sit everywhere on the grass, equally dense, and walk straight to the kiosk.

{% include figure.html name="mx-park" caption="The park seen from the gate G at its edge. In each direction the way ends at the opposite edge, and the longest way goes through the centre." %}

- (a) The kiosk stands in the centre. How far is the way on average?
- (b) It stands at the gate, at the edge. Guess the mean way, and then work it out with polar coordinates *around the gate*.
- (c) For the *square* of the way there is a rule that holds for every place at the distance c from the centre: the mean square is R²/2 + c². Prove it without an integral in polar coordinates.
- (d) What does the model overlook?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "On average" over an area: an integral divided by the area. The function is a distance from one point, so that point belongs at the origin.

(a) $$\frac{1}{\pi R^2}\int_0^{2\pi}\int_0^R r\cdot r\,dr\,d\theta = \tfrac23R$$ = **200 metres** (lesson 10.12).

(b) Put the gate at the origin and the centre on the axis. In the direction θ the park reaches to r = 2R cos θ, by the theorem of Thales, and θ runs from −90° to 90°:

$$\begin{aligned} &\int_{-\pi/2}^{\pi/2}\int_0^{2R\cos\theta} r^2\,dr\,d\theta \\[4pt] &\quad = \frac{8R^3}{3}\int_{-\pi/2}^{\pi/2}\cos^3\theta\,d\theta \\[4pt] &\quad = \frac{8R^3}{3}\cdot\frac43 = \frac{32}{9}R^3 \end{aligned}$$

Divided by πR²: $$\frac{32}{9\pi}R = 1.132R$$ = **340 metres**. *On average the way to the gate is 70 per cent longer than to the centre.* (It is the fire station at the edge of the town, from Problem 10 of lesson 10.12. The story is new, the integral is not.)

(c) Let the kiosk be at (c, 0). The square of the way is (x − c)² + y² = x² + y² − 2cx + c². On average over the disc, x is 0 by symmetry. And x² + y² = r² is spread *evenly* from 0 to R²: the places with r² below s fill a disc with the area πs, which grows in step with s. So its mean is R²/2, and R²/2 + c² is left. It is the same thought as with parallel axes in lesson 13.11.

(d) Nobody sits equally dense: near the kiosk, in the shade and at the lake there are more. And who comes in at the gate passes it anyway. *The mean over the area is right only if the area is what counts.*

**Check.** For the gate the root of the mean square is R√1.5 = 367 metres. It must be a little larger than the mean 340, and it is ✓.

**Answer:** (a) 200 m. (b) 340 m. (c) The term with x has the mean 0. (d) The visitors choose their places.

</details>

**15.** *The caravan that will not stand level.* A caravan rests on its axle and on two jacks at the back, which stand 2 metres apart and 3 metres behind the axle. The left one stands x centimetres too high, the right one y centimetres. The error is the sum of the squares of the two slopes, along and across:

$$f = \Bigl(\frac{x + y}{6}\Bigr)^2 + \Bigl(\frac{x - y}{2}\Bigr)^2$$

At the start x = 0 and y = 10: the left jack already stands as it should.

- (a) Where do the 6 and the 2 come from? In which unit is a slope here?
- (b) You turn only the left jack until f is as small as possible, then only the right one, and so on. What does the first turn do to the left jack, which needed nothing?
- (c) After a turn, how high does the turned jack stand compared with the other one? How far off are the jacks after ten turns?
- (d) Find two movements that get it done at once.
- (e) For which position of the jacks would the method of (b) work at once?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Step by step towards the lowest place", and it takes long: a long valley. Look at the eigenvalues of the Hessian.

(a) The back of the caravan is too high by (x + y)/2, and that over 3 metres: (x + y)/6. Across, x − y over 2 metres. Both are centimetres per metre, so per cent.

(b) Multiply out: $$36f = 10x^2 - 16xy + 10y^2$$. With y held still, 20x − 16y = 0, so **x = 0.8y = 8**. *You turn a jack that was correct, and make it wrong by 8 centimetres.* It is not stupid: for that one jack it really is the best answer to the mistake of the other. Then y = 0.8x = 6.4, and so on.

(c) Each turn sets one jack to **0.8** of the height of the other: 10, 8, 6.4, 5.12 and so on. After ten turns the last one stands at 10 · 0.8¹⁰ = 1.07 centimetres, and the other at 1.34. (The error f is made of squares. From the second turn on it goes down to 0.8² = 0.64 each time.) *From turn to turn it looks as if it were getting better, and it does, but so slowly that one gives up.*

{% include figure.html name="mx-caravan" caption="The two errors, and lines of equal f. The steps go to and fro between the walls of a long valley." %}

(d) The eigenvectors: (1, 1), which moves only the first slope, and (1, −1), which moves only the second. So: first turn **both by the same amount in opposite directions** until the caravan is level across. Then **both by the same amount in the same direction** until it is level along. Here: left up 5, right down 5, then both down 5. Two movements, whatever the mistake was.

(e) If the term with xy vanished. That needs the same number in both denominators: twice the distance to the axle must equal the distance between the jacks. A caravan is longer than that. *The knobs of a machine are seldom the directions of its valley. Look for the combinations that do not disturb each other.*

**Check.** (d) (0, 10) → (5, 5) → (0, 0) ✓. With eigenvalues: 36f has 20 − 16 = 4 and 20 + 16 = 36 in its Hessian, the condition number is 9 ✓.

**Answer:** (b) It moves it from 0 to 8. (c) At 0.8 of it; 1.07 and 1.34 cm. (d) Both opposite, then both together. (e) If the jacks stood twice as far apart as they are behind the axle.

</details>

**16.** *The water in an oval pond.* A pond has the shape of an ellipse, 30 metres long and 20 metres wide. In the middle it is 2.4 metres deep, and towards the edge the bottom rises like a bowl:

$$\text{depth} = 2.4\Bigl(1 - \frac{x^2}{225} - \frac{y^2}{100}\Bigr)$$

Against algae you need 2 grams of a powder for each cubic metre.

- (a) Find new variables in which the pond becomes a disc of radius 1. What is the factor?
- (b) How much powder do you need?
- (c) What is the mean depth? Does it depend on how long or how wide the pond is?
- (d) A neighbour's pond has the same edge and the same deepest place, but its bottom falls like a funnel, by the same amount with every step. How much water is in that one?
- (e) You do not know the shape of the bottom. Which single measurement tells the two apart?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A volume over an ellipse. The region is simple only in stretched coordinates, so change the variables and remember the factor.

(a) x = 15u, y = 10v. Then x²/225 + y²/100 = u² + v², and the Jacobian determinant is 15 · 10 = **150**. Every square metre in (u, v) stands for 150 in the pond.

(b) With polar coordinates for (u, v):

$$\begin{aligned} V &= 150\cdot2.4\int_0^{2\pi}\int_0^1 (1 - \rho^2)\,\rho\,d\rho\,d\theta \\[4pt] &= 360\cdot2\pi\cdot\tfrac14 = 180\pi \approx 565\text{ m}^3 \end{aligned}$$

So **1.13 kilograms**.

(c) The area is 150π = 471 square metres. The mean depth is 180π/(150π) = **1.2 metres**, half of the deepest. The 15 and the 10 cancel: *it depends only on the shape of the bottom.*

(d) Depth 2.4(1 − ρ): the integral is $$2\pi(\tfrac12 - \tfrac13) = \tfrac\pi3$$, and V = 360 · π/3 = 120π = **377 cubic metres**. The mean depth is a third, 0.8 metres. There, 1.13 kilograms would be one and a half times the right amount.

(e) The depth *halfway* between the middle and the edge: the bowl has 2.4 · ¾ = **1.8 metres**, the funnel **1.2**. *Two ponds with the same edge and the same deepest point can hold very different amounts. Measure in between.*

**Check.** Forget the factor, and V = 3.77. For a pond of 30 by 20 metres that is absurd at first sight ✓.

**Answer:** (a) x = 15u, y = 10v, factor 150. (b) 565 m³, 1.13 kg. (c) 1.2 m; no. (d) 377 m³. (e) The depth halfway: 1.8 or 1.2 m.

</details>

**17.** *How fast do we walk?* An old rule for hikers says: 12 minutes for each kilometre and 10 minutes for each 100 metres of climbing. A family has timed two tours: 6 kilometres with 300 metres of climbing took 135 minutes, 3 kilometres with 600 metres took 126.

- (a) Which two rates fit both tours exactly?
- (b) Two tours are few. Therefore the family looks for the rates **w** that make $$\lvert X\mathbf w - \mathbf y\rvert^2 + \lambda\lvert\mathbf w - \mathbf w_0\rvert^2$$ smallest, where $$\mathbf w_0 = (12, 10)$$ is the old rule. Find the gradient and the equation for **w**.
- (c) Solve it for λ = 9. It is easiest to calculate with **d** = **w** − $$\mathbf w_0$$.
- (d) What happens for λ → 0 and for λ → ∞?
- (e) From (4, 3) the answer has gone back to (3.4, 2.9). Split both into the directions (1, 1) and (1, −1). What do you see, and why is it so?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A smallest value over a whole list of unknowns: the derivative with respect to a vector. The second term is a pull towards something that you believed before.

(a) 6a + 3b = 135 and 3a + 6b = 126 give a = 16, b = 13: **16 and 13 minutes**.

(b) The gradient is $$2X^{\mathsf T}(X\mathbf w - \mathbf y) + 2\lambda(\mathbf w - \mathbf w_0)$$. It is **0** if

$$(X^{\mathsf T}X + \lambda I)\,\mathbf w = X^{\mathsf T}\mathbf y + \lambda\mathbf w_0$$

(c) Subtract $$(X^{\mathsf T}X + \lambda I)\mathbf w_0$$ on both sides: $$(X^{\mathsf T}X + \lambda I)\,\mathbf d = X^{\mathsf T}(\mathbf y - X\mathbf w_0)$$. The old rule predicts 102 and 96 minutes, so 33 and 30 are missing:

$$\begin{aligned} \begin{pmatrix} 54 & 36 \\ 36 & 54 \end{pmatrix}\mathbf d &= \begin{pmatrix} 6 & 3 \\ 3 & 6 \end{pmatrix}\begin{pmatrix} 33 \\ 30 \end{pmatrix} = \begin{pmatrix} 288 \\ 279 \end{pmatrix} \\[4pt] \mathbf d &= \begin{pmatrix} 3.4 \\ 2.9 \end{pmatrix} \end{aligned}$$

So **w = (15.4, 12.9)**. For 9 kilometres and 400 metres that means 190 minutes. The old rule says 148.

(d) λ → 0: the two tours alone, (16, 13). λ → ∞: nobody listens to the tours, (12, 10).

(e) (4, 3) = 3.5(1, 1) + 0.5(1, −1), and (3.4, 2.9) = 3.15(1, 1) + 0.25(1, −1). The first part has kept 90 per cent, the second 50. For $$X^{\mathsf T}X$$ has the eigenvalues 81 and 9 in these directions, and the factors are 81/(81 + 9) and 9/(9 + 9). *The tours say loudly that this family is slow altogether, and that is believed. They say only softly whether the kilometres or the climbing are to blame, and there the old rule keeps half of its weight.*

**Check.** 54 · 3.4 + 36 · 2.9 = 183.6 + 104.4 = 288 ✓.

**Answer:** (a) 16 and 13 min. (c) (15.4, 12.9). (d) (16, 13) and (12, 10). (e) 90 per cent of the sum is kept, 50 per cent of the difference.

</details>

**18.** *One hand under the pizza.* A round pizza with the radius R = 16 centimetres is cut into eight equal slices. You want to carry one slice on two fingertips. Where must they be?

- (a) Write the distance of the centre of gravity from the tip as a quotient of two integrals.
- (b) Work it out for a slice with the half-angle α, and then for this one.
- (c) What comes out for a very thin slice? For the whole pizza? Which figures do you know with these values?
- (d) In the outer 2 centimetres the crust is so thick that it weighs twice as much per area. How far does the point move?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A centre of gravity is a mean of a coordinate over an area. A slice has a centre and an angle: polar coordinates.

(a) Put the tip at the origin and the middle of the slice on the x-axis:

$$\bar x = \frac{\iint x\,dA}{\iint dA} = \frac{\int_{-\alpha}^{\alpha}\int_0^R r\cos\theta\,r\,dr\,d\theta}{\int_{-\alpha}^{\alpha}\int_0^R r\,dr\,d\theta}$$

(b) The upper one is R³/3 · 2 sin α, the lower one R²/2 · 2α:

$$\bar x = \frac{2R}{3}\cdot\frac{\sin\alpha}{\alpha}$$

Here α = 22.5° = 0.3927, and sin α/α = 0.9745. So 10.67 · 0.9745 = **10.4 centimetres** from the tip, almost two thirds of the way out.

(c) α → 0: ⅔R. *A thin slice is a triangle, and the centre of a triangle lies at two thirds from the tip.* α = π: 0, the middle of the pizza. In between, α = π/2 gives 4R/(3π), the half disc of lesson 10.12.

(d) Think of the thicker crust as a second, equally heavy layer on the outer ring from 14 to 16. It adds (16² − 14²)/16² = 0.2344 to the weight and (16³ − 14³)/16³ = 0.3301 to the upper integral. So

$$\bar x = 10.39\cdot\frac{1.3301}{1.2344} = \mathbf{11.2}\text{ cm}$$

*Hold it eight millimetres further out.* The same weight counts more where the arm is longer.

**Check.** The centre of the outer ring alone: 10.39 · 0.3301/0.2344 = 14.6 centimetres. It must lie between 14 and 16, or a little less because of the angle ✓.

**Answer:** (b) (2R/3) sin α/α, here 10.4 cm. (c) ⅔R, 0. (d) 11.2 cm.

</details>

**19.** *The tug and the barge.* A tug goes 12 kilometres alone to fetch a barge, and then tows it 12 kilometres back. The water's drag grows with the square of the speed. Alone the tug needs 0.02v² litres of fuel for each kilometre, with the barge eight times as much. (v in kilometres per hour, numbers invented.) There are 72 litres in the tank.

- (a) Which two speeds bring the barge home soonest?
- (b) How long does it take? How long would it take at the same speed both ways?
- (c) What is one litre more worth, in minutes?
- (d) Compare the fuel per *hour* on both legs. State the rule that a racing cyclist can take from it.
- (e) When does the rule fail?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The shortest time with a fixed amount of fuel: best under a limit.

(a) Smallest is T = 12/a + 12/b, with the fuel $$12(0.02a^2 + 0.16b^2) = 72$$. The derivative of the time must be proportional to that of the fuel, with a minus, since more fuel means less time:

$$\begin{aligned} \frac{12}{a^2} &= \lambda\cdot12\cdot0.04a \\[4pt] \frac{12}{b^2} &= \lambda\cdot12\cdot0.32b \end{aligned}$$

So 0.04a³ = 0.32b³ = 1/λ, a³ = 8b³, and **a = 2b**. In the limit: 0.08b² + 0.16b² = 6, b² = 25. **10 kilometres per hour alone, 5 with the barge.**

(b) 1.2 + 2.4 = **3.6 hours**. At one speed: 12 · 0.18v² = 72, v = 5.77, and 24/5.77 = **4.16 hours**, more than half an hour longer.

(c) λ = 1/(0.04 · 1,000) = 0.025 hours per litre = **1.5 minutes**.

(d) Alone: 0.02 · 100 · 10 = 20 litres per hour. With the barge: 0.16 · 25 · 5 = 20. **The same.** *Hold the power, not the speed.* That is what a cyclist does who watches a power meter and not the speedometer: slower alone at the front than behind a friend, but not harder.

(e) If the drag does not go with the square, or if there are other costs: climbing, a motor that works well only at one speed, a tide that turns. A cyclist at a hill meets a force that does not depend on the speed at all. Then only the part that belongs to the *air* must be equal, and that would mean the same speed uphill as on the flat. No leg can do that, but the direction is right: push harder uphill. In a headwind the drag goes with the square of the speed *through the air* and not over the road. There too it pays to push somewhat harder than in a calm.

**Check.** A little to the side: a = 9.5, then 0.16b² = 6 − 1.805, b = 5.120, T = 1.2632 + 2.3436 = 3.607, longer ✓.

**Answer:** (a) 10 and 5 km/h. (b) 3.6 against 4.16 hours. (c) 1.5 minutes. (d) 20 litres an hour both times: equal power. (e) If other forces than drag count.

</details>

**20.** *Two people in the same street.* A street is 1.2 kilometres long, with houses everywhere equally dense. Two inhabitants are picked at random. How far apart do they live on average?

- (a) "On average everybody lives in the middle. So the mean distance is 0." What is wrong?
- (b) Draw the square of all pairs (x, y). Where is the distance large, where small? Work out the mean.
- (c) A town is a square with sides of 1.2 kilometres, and its streets run only east to west and north to south. How long is the way between two people there, on average?
- (d) The straight distance in this square is 0.5214 of the side, by a long integral. Compare. Is there a bound that is easy to see?
- (e) In another street everybody lives in one of two towers, one at each end, half of the people in each. What is the mean distance now?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Two at random" and "on average": the mean of a function of two variables over a square. The function has a kink on the diagonal, so split the region there. (It is the lift between two random floors, from Problem 12 of lesson 10.12, lying on its side. Now the picture is a square.)

(a) The mean of the distances is not the distance of the means. $$\lvert x-y\rvert$$ is convex and never negative, and it is 0 only for two people at the same place. A mean of such numbers is positive.

(b) The distance is 0 on the diagonal and largest in the two corners away from it. Both halves of the square are equal, so take the one with y < x, twice. With the side L:

$$\begin{aligned} \frac{2}{L^2}\int_0^L\int_0^x (x - y)\,dy\,dx &= \frac{2}{L^2}\int_0^L \frac{x^2}{2}\,dx \\[4pt] &= \frac{2}{L^2}\cdot\frac{L^3}{6} = \frac L3 \end{aligned}$$

So **400 metres**. *Without the split, ∫∫(x − y) gives 0. The kink punishes everybody who overlooks it.*

(c) The way is $$\lvert x_1-x_2\rvert$$ + $$\lvert y_1-y_2\rvert$$, and each part has the mean L/3. Together **800 metres**. Four variables, and no fourfold integral: the mean of a sum is the sum of the means.

(d) 0.5214 · 1.2 = 626 metres. The straight way is never longer than the way along the streets, so it had to lie below 800. And it is never shorter than the sum divided by √2, which gives 566. The value lies between the two ✓.

(e) With probability ½ both live in the same tower (0), otherwise in different ones (1.2). The mean is **600 metres**, more than before. *The mean place of the people is the same, and their distances are not.*

**Check.** (b) Pairs of three houses at 0.2, 0.6, 1.0: the nine distances add up to 2(0.4 + 0.4 + 0.8) = 3.2, the mean is 0.356. A coarse sum, but near to 0.4 ✓.

**Answer:** (a) A mean of distances is not a distance of means. (b) L/3 = 400 m. (c) 800 m. (d) 626 m, between 566 and 800. (e) 600 m.

</details>

**21.** *How much sun does the Earth get?* Above the air, sunlight brings 1,361 watts to each square metre that faces the Sun. Where the Sun stands lower, the same light spreads over more ground. At the angle θ from the place under the Sun it is only 1,361 cos θ, and on the night side nothing.

- (a) Integrate over the lit half of the Earth in spherical coordinates. Which much simpler reasoning gives the same?
- (b) What is the mean over the whole Earth, day and night?
- (c) Which share of the lit half gets more than half of the full power? Guess first.
- (d) The Earth throws 30 per cent of the light back. It radiates σT⁴ for each square metre, with σ = 5.67 · 10⁻⁸ (in watts, metres and kelvin). At which T does it lose as much as it gets?
- (e) The real mean near the ground is about 288 kelvin. What follows, and what does not?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A total over a sphere, and the function depends on one angle only. So take that direction as the axis.

(a) The piece of the surface is R² sin θ dθ dφ:

$$\begin{aligned} &\int_0^{2\pi}\int_0^{\pi/2} 1{,}361\cos\theta\;R^2\sin\theta\,d\theta\,d\phi \\[4pt] &\quad = 1{,}361\,R^2\cdot2\pi\cdot\tfrac12 = 1{,}361\,\pi R^2 \end{aligned}$$

*This is what a flat disc of the same radius would catch.* Naturally: the Earth takes out of the light exactly its own round shadow. For the total, the bulge does not matter.

(b) The surface is 4πR². So 1,361/4 = **340 watts** per square metre.

(c) cos θ > ½ means θ < 60°. The cap has the area 2πR²(1 − cos 60°) = πR², and the lit half has 2πR². **Exactly half.** That is so for every share: a cap with cos θ > c has the share 1 − c of the half. *On the lit side all values of cos θ are equally frequent.*

(d) 0.7 · 340.25 = 238.2 = σT⁴. So T⁴ = 4.201 · 10⁹ and **T = 254.6 kelvin**, about 18 degrees below zero.

(e) The ground is some 33 degrees warmer than such a bare ball. Something between the ground and space holds heat back: the air, with its water vapour and carbon dioxide. That there is such a difference follows from two numbers. *How much of it each gas causes does not follow, nor how it reacts to a change.* And a mean of temperatures is not quite the temperature of the mean, since T⁴ is bent.

**Check.** (c) and (b) agree: if cos θ is equally spread between 0 and 1, its mean on the lit side is ½. That gives 680 there and 340 over all ✓.

**Answer:** (a) 1,361 πR², the shadow. (b) 340 W/m². (c) Half. (d) 255 K. (e) The air holds heat back; how much each part does is not said.

</details>

**22.** *A test that both passed.* A program is to learn a matrix W with two rows and two columns, by making $$E(W) = \tfrac12\lvert W\mathbf x - \mathbf t\rvert^2$$ small. Two students have written down the table of derivatives. With **e** = W**x** − **t**, one has $$\mathbf e\mathbf x^{\mathsf T}$$, the other $$\mathbf x\mathbf e^{\mathsf T}$$.

- (a) Why do the shapes not decide here? When would they?
- (b) They test with

$$W = \begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix},\quad \mathbf x = \begin{pmatrix} 1 \\ 2 \end{pmatrix},\quad \mathbf t = \begin{pmatrix} 0 \\ 1 \end{pmatrix}$$

What does each of them get? Why does this test say nothing?

- (c) Take **t** = (0, 2) instead. Move only the entry in the first row and second column by ±0.01 and measure the slope of E. Who is right?
- (d) Derive the right table with "move the whole matrix".
- (e) How do you choose a test point that gives a mistake no chance to hide?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A derivative with respect to a matrix, and a claim that can be tested with two evaluations.

(a) Both tables are 2 by 2. If **x** had three numbers and **t** two, W would be 2 by 3, and then only $$\mathbf e\mathbf x^{\mathsf T}$$ would fit. *A square case hides a forgotten transpose.*

(b) W**x** = (1, 3), **e** = (1, 2). This happens to be **x** itself. So both get $$\mathbf x\mathbf x^{\mathsf T}$$, with the rows (1, 2) and (2, 4). *The two answers agree at this point, right or wrong.* A test can only tell apart what differs there.

(c) Now **e** = (1, 1). The first student says 2 for this entry, the second 1. With W₁₂ = ±0.01 the first component of W**x** is 1 ± 0.02, the second stays 3:

$$\frac{\tfrac12(1.02^2 + 1) - \tfrac12(0.98^2 + 1)}{0.02} = \frac{0.04}{0.02} = 2$$

**The first one is right.**

(d) W → W + K changes W**x** by K**x**, so to first order E changes by

$$\mathbf e^{\mathsf T}K\mathbf x = \operatorname{tr}(\mathbf x\mathbf e^{\mathsf T}K) = \langle\mathbf e\mathbf x^{\mathsf T}, K\rangle$$

What stands beside K is the table: $$\mathbf e\mathbf x^{\mathsf T}$$. Entry by entry: how strongly input j was there, times how wrong output i was.

(e) Crooked numbers from a random generator, such as 0.37 and −1.42: no zeros, no ones, no repeats, and nothing symmetric. Different numbers of rows and columns. And test in several directions. *A passed test is no proof. A test at a special point is worse, because it makes you sure.*

**Check.** The second student's table for (c) has the rows (1, 1), (2, 2), the first one's (1, 2), (1, 2). Now they differ ✓.

**Answer:** (a) W is square. (b) Both (1, 2; 2, 4), since **e** = **x**. (c) The slope is 2: $$\mathbf e\mathbf x^{\mathsf T}$$. (e) Random and crooked numbers, tables that are not square.

</details>

**23.** *Why you have two eyes.* Your eyes are 2a = 6.4 centimetres apart. Seen from above, with x to the side and y straight ahead, the left eye is at (−a, 0) and the right one at (a, 0). They see a point P = (x, y) under the angles α and β from straight ahead:

$$\alpha = \arctan\frac{x + a}{y}, \qquad \beta = \arctan\frac{x - a}{y}$$

- (a) Work out the Jacobian table of (α, β) at a point (0, y) straight ahead.
- (b) Turn it round: how do small changes of α and β become changes of x and y?
- (c) Good eyes notice a change of the *difference* between the two angles from about 0.0001 radians on. How exactly do you see the distance at 40 centimetres, at 2 metres and at 100 metres?
- (d) From which distance on do two eyes tell nothing about how far something is?
- (e) Close one eye. What becomes of the table? How do you still thread a needle?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two numbers are measured and two others are wanted. The errors go through the *inverse* of the Jacobian table.

(a) The derivative of arctan(p/y) is $$\frac{y}{p^2 + y^2}$$ in p and $$\frac{-p}{p^2 + y^2}$$ in y. At x = 0, with s = y² + a²:

$$J = \frac1s\begin{pmatrix} y & -a \\ y & a \end{pmatrix}, \qquad \det J = \frac{2ay}{s^2}$$

(b) Add and subtract the two rows:

$$\begin{aligned} dx &= \frac{s}{2y}(d\alpha + d\beta) \\[4pt] dy &= \frac{s}{2a}(d\beta - d\alpha) \end{aligned}$$

*The sum of the angles tells the side, the difference tells the depth.*

(c) $$dy = \frac{y^2 + a^2}{2a}\cdot0.0001$$:

- at 40 cm: 1,610/6.4 · 0.0001 = 0.025 cm, **a quarter of a millimetre**
- at 2 m: **6 millimetres**
- at 100 m: **16 metres**

The error grows with the *square* of the distance.

(d) When dy is as large as y: y²/(2a) · 0.0001 = y, so y = 2a · 10,000 = **640 metres**. Further away you judge by size, haze and what covers what. *That is why distances in high mountains are so often misjudged.*

(e) One row is left, a table with one row and two columns. It has a whole direction that it does not see: along the line of sight. The way back does not exist any more. You can still move your head, which gives a second angle a moment later, or touch the needle with the thread.

With the Earth's orbit in place of the eyes, 2a is 300 million kilometres. This is how Bessel measured the first distance of a star (the lab of Stage 6).

**Check.** (c) At 200 centimetres the two angles differ by 2 arctan(3.2/200) = 0.03200, and 6 millimetres further away by 2 arctan(3.2/200.6) = 0.03190. The change is 0.0001 ✓.

**Answer:** (a) (1/s)(y, −a; y, a). (b) dy = s/(2a) · (dβ − dα). (c) 0.25 mm, 6 mm, 16 m. (d) 640 m. (e) The distance is lost, unless you move.

</details>

**24.** *A price goes up. Must everything be calculated again?* A farm builds a potato bin without a lid, with a square floor of side x and walls of height h, for 8 cubic metres. The floor costs p = 20 euros per square metre, the walls cost q = 10.

- (a) Find the cheapest bin.
- (b) The floor gets 10 per cent dearer. What does the *old* bin cost now? What does the new cheapest one cost? How much did the new calculation save?
- (c) Let C(x, p) be the cost with the height already fitted to the volume, x\*(p) the best side and C\*(p) = C(x\*(p), p) the lowest cost. Show that $$\frac{dC^*}{dp} = \frac{\partial C}{\partial p}$$. Which road of the chain rule falls out, and why?
- (d) Draw C\* as a function of p, together with the cost of the old bin. Why does one curve never cross the other?
- (e) When is it wrong to rely on this?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "How does the best value change with a number that I do not choose": the chain rule along a flat place. Lesson 9.11 calls it the envelope theorem.

(a) h = 8/x², so C = px² + 4qxh = 20x² + 320/x. From 40x = 320/x² it follows that x = 2 and h = 2. *The cheapest open bin is a cube, since here the floor costs twice as much as the walls.* C = 80 + 160 = **240 euros**.

(b) p = 22. The old bin: 88 + 160 = **248**. The new best: x³ = 320/44, x = 1.937, C = **247.75**. The new calculation saves **25 cents**.

(c)

$$\frac{dC^*}{dp} = \underbrace{\frac{\partial C}{\partial x}}_{=\,0}\cdot\frac{dx^*}{dp} + \frac{\partial C}{\partial p} = x^{*2}$$

*The road over x falls out, because at the best place the derivative with respect to x is 0.* The best side does move, by about 3 per cent. But at the bottom of a valley a small step to the side costs nothing to first order. So one euro more per square metre costs exactly the area of the floor, 4 euros.

(d) The old bin costs 4p + 160, a straight line. C\*(p) can never be more than that, since the old bin is always allowed. At p = 20 they are equal. *So the line touches the curve from above, and touching means the same slope.* This proves (c) a second time, without a derivative. And because it holds for every bin, C\* lies below all its tangents: it is bent downwards.

{% include figure.html name="mx-price" caption="The cost of the old bin is a straight line in p. The lowest cost touches it at p = 20 and stays below it everywhere else." %}

(e) If the change is large: at p = 40 the old bin costs 320 and the best one 302. If the best place lies on an edge, or if there are two valleys and the other one becomes the deeper. And if a rebuild costs something itself, then even 18 euros do not pay for it.

**Check.** By (c) the price rise costs about 4 · 2 = 8 euros. In truth 7.75 ✓.

**Answer:** (a) x = h = 2 m, 240 euros. (b) 248, 247.75, 25 cents. (c) The road over x, since C has no slope there. (d) The old bin is always allowed. (e) Large changes, edges, a second valley.

</details>

## After the twenty-four

Look at what went wrong for you, and sort it.

- **You did not know what depends on what.** Draw the map of dependence first, with one arrow for each road. (Problems 4, 13 and 24.)
- **You held the wrong thing still.** Say aloud what stays the same while you change the one letter. In Problem 13 two people are both right in their calculation, and only one has answered the question. (Problems 2, 9 and 13.)
- **You looked for a flat place, and there was none, or it was not the answer.** Look for kinks, edges and limits before you set a derivative to 0. (Problems 5, 8 and 19.)
- **You lost the factor.** After every change of coordinates, let the unit speak. (Problems 3, 10, 14, 16 and 18.)
- **You compared numbers in different units.** Ask for per cent, or for steps that cost the same. (Problems 2, 9 and 11.)
- **You gave an answer without its price in exactness.** Which direction is steep, and which is flat? (Problems 11, 15, 17 and 23.)

One thing runs through all of it. *With several variables, the first mistake is almost never a wrong derivative. It is a wrong picture of what moves together.* In the lab you meet three papers that live from this stage: one that invents the walk downhill, one that finds the widest street between two crowds, and one that asks what to believe when you know almost nothing.
