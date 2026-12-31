---
title: "Averages and Accumulated Quantities"
description: "Your blood pressure is 120 over 80, and its average is not 100. The buses come every ten minutes on average, and you wait longer than five. Every average is a total that has been shared out evenly, and the whole question is: over what? You learn to find the mean value of a function, to add up a rate, a force along a way and the pull of a weight on a lever, and to find the one point at which a thing balances. Then you empty a pond, hang up a crooked sign, make the buses better without buying one, and prove the law of the waiting line from a paper of 1961 by counting one area twice."
level: Intermediate
time: 4 h
math: true
prereqs:
  - /math/integral-calculus/the-definite-integral/
  - /math/integral-calculus/areas-volumes-and-lengths/
  - /math/differential-calculus/the-second-derivative/
next:
  - /math/integral-calculus/sums-and-integrals/
---

## The problem

A nurse measures your blood pressure: 120 over 80. The first number is the highest pressure during a heartbeat, the second is the lowest. (The unit is millimetres of mercury.) A doctor wants to know the *average* pressure, because that is what pushes the blood through the kidneys and the brain. What is it?

One hundred, you say. It lies in the middle between 80 and 120.

But look at one heartbeat. It lasts 0.9 seconds. The pressure shoots up from 80 to 120 in a tenth of a second. Then it falls for 0.8 seconds, quickly at first and then more and more slowly.

{% include figure.html name="av-pulse" caption="The pressure during one heartbeat. The dashed line at 100 is the middle between the highest and the lowest value. The other line is the mean: the two shaded areas have the same size." %}

The pressure is above 100 for less than a third of the time. A hundred is much too high. A rule that doctors learn says: take the lower number and add *a third* of the difference. That gives 93. For the curve in the picture the true mean is 94.

The highest and the lowest value say nothing about what happens in between. For an average you need the whole curve, and you have to add up. This lesson is about sums of this kind. It has two questions:

- What is the average of something that changes all the time?
- *Over what* is the average taken? This second question sounds like a detail. It is the one that people get wrong.

## Building the idea

### Step 1: The level with the same area

The average of ten numbers is their sum divided by 10. One can also say it like this: replace all ten numbers by one and the same number, so that the sum does not change.

For a function on the stretch from a to b the sum is the area. The **mean value** is the height of the flat line that has the same area under it:

$$\bar f\,(b - a) = \int_a^b f(x)\,dx$$

and therefore

$$\bar f = \frac{1}{b - a}\int_a^b f(x)\,dx$$

Think of a tank with sand in it. The surface is a curve. Shake the tank until the sand lies flat. The height is now the mean value. What was above it has filled the hollows below it. So the area above the mean line and the area below it are equal.

For the heartbeat, count the time t from the start of the beat. The first tenth is a straight line from 80 to 120. After that the curve is close to $$75 + 45e^{-s/0.364}$$, with s = t − 0.1. The area of the first part is 0.1 · 100 = 10. The area of the second is

$$\begin{aligned} & \int_0^{0.8} \bigl(75 + 45e^{-s/0.364}\bigr)ds \\[4pt] &\quad = 60 + 45 \cdot 0.364 \cdot \bigl(1 - e^{-2.198}\bigr) \\[4pt] &\quad = 60 + 14.56 = 74.56 \end{aligned}$$

Together 84.56, and divided by 0.9 seconds that is 94.0.

The mean has the unit of f, not of the area. Pressure times time, divided by time, is a pressure.

### Step 2: Where is the mean?

It lies between the smallest and the largest value, and a continuous function takes it at least once (lesson 10.2). Three rules of thumb save much work.

- **A straight line** has its mean exactly in the middle. The mean of 3x + 1 from 0 to 10 is its value at 5, that is 16.
- **Symmetry.** Over a full period, a wave around the level c has the mean c.
- **A curve that is bent upwards**, like the falling part of the heartbeat, stays below the straight line between its ends (lesson 9.10). So its mean is *less* than the mean of the two end values. If it is bent downwards, it is more.

The third rule explains the doctors. The longer the pressure lies low between two beats, the further the mean moves down from the middle. When the heart beats fast, there is less time to fall, and the rule with the third gives too little.

{% include viz.html type="function-plot" family="balance" caption="Move the level until the areas above and below it are equal. Then move the support until the shape no longer tips. The first search finds the mean value, the second finds the balance point." %}

### Step 3: Per what?

A car needs two hours for a trip. For the first hour it crawls at 40 kilometres per hour, for the second it goes 120. The average speed is 80. That is the average *over time*: every minute counts the same.

Now stand beside the road, at a kilometre stone that you have chosen by chance, and ask how fast the car is when it passes. There are 40 slow kilometres and 120 fast ones. Per kilometre the average is

$$\frac{40 \cdot 40 + 120 \cdot 120}{160} = 100$$

It is the same car and the same trip. The averages are 80 and 100, and both are right. They answer different questions.

In general there is a **weight** w(x), which says how much each piece counts:

$$\text{mean} = \frac{\displaystyle\int w(x)\,f(x)\,dx}{\displaystyle\int w(x)\,dx}$$

Over time, w = 1. Over the way, w is the speed, because a second at high speed covers more metres. In lesson 10.11 you measured the mean speed of oil in a pipe, and there w was 2πr, because a ring far out has more room. In all of these the lower integral is the size of what you share over: hours, kilometres, square metres.

This is why both of these sentences can be true: "Our trains are on average 30 per cent full" and "I always have to stand". The first counts trains. The second counts people, and most people are in the full trains.

### Step 4: The mean of a function is not the function of the mean

A cable in a village street gets warm. The heat per second goes with the *square* of the current. By day 60 amperes flow, by night 20. The mean is 40. The mean of the squares is

$$\frac{60^2 + 20^2}{2} = 2{,}000$$

The square of the mean is only 40² = 1,600.

A steady current of 40 would lose a fifth less. Whoever puts the mean current into the formula for the heat gets a wrong answer, and it is always too small, because the square is bent upwards.

Only for straight lines is it allowed to put the mean in first. If f(x) = mx + c, then the mean of f is m times the mean of x, plus c. For everything else, first apply the function, then average.

Engineers save the simple formula with a trick. They use the current that *would* heat as much if it flowed steadily, √2,000 = 44.7 amperes. It is called the **root mean square**. The "230 volts" at a socket are such a number. The voltage swings between +325 and −325, its mean is 0, and the mean of its square is ½ · 325². The root of that is 230.

### Step 5: Totals

Turn the first formula around: *total = mean times length*. Often the total is what you want, and the mean is only a way to say it.

Something is delivered at a rate r(t), and the total is the integral of r. You know this from lesson 10.1: litres per minute give litres, kilowatts give kilowatt hours. The rule does not need a time. Whenever you know "so much per so much", the integral over the lower unit gives the upper one:

| you know | you add over | you get |
| --- | --- | --- |
| grams per centimetre | the length | grams |
| people per square kilometre | the area | people |
| newtons (= joules per metre) | the way | joules |

The last line is worth a step of its own.

### Step 6: Work

Lift a bag of 10 kilograms by 2 metres. Its weight is 98.1 newtons, and the **work** is force times way, 196 joules. But what if the force changes on the way?

Then cut the way into pieces. On a short piece the force hardly changes, and dW = F(x) dx. So

$$W = \int_a^b F(x)\,dx$$

*A spring.* The force is proportional to how far you have pulled: F = kx. Then W = ½kx². The second centimetre costs three times as much as the first, because the squares go 0, 1, 4.

*A hanging rope.* You pull up a rope of 40 metres that weighs 0.8 newtons per metre. When x metres are up, 40 − x still hang, and F = 0.8(40 − x). The work is 0.8 · 800 = 640 joules. There is a second way to see it. The piece that is y metres down has to go up by y. So W = ∫ 0.8 y dy, again 640. In the first way you follow the *pull*, in the second you follow the *pieces*. For water in a tank only the second way is comfortable: each layer has its own way to go (Example 1).

And there is a third way: the whole rope weighs 32 newtons, and its middle goes up by 20 metres. 32 · 20 = 640. Is that always allowed? For that we need to know what the middle is.

### Step 7: The point of balance

Two children sit on a seesaw. One has 20 kilograms and sits 3 metres from the support, the other has 30 kilograms and sits 2 metres away on the other side. It balances, because 20 · 3 = 30 · 2. What counts is mass times distance. That product is called the **moment**. A small mass far away can hold a large mass that is close.

Now take a board with a mass that is spread out: ρ(x) kilograms per metre. Where must the support be, so that nothing tips? Call this place x̄. Each piece ρ dx pulls with its distance x − x̄, to the left if that is negative. The sum must be zero:

$$\int (x - \bar x)\,\rho(x)\,dx = 0$$

Solve this for x̄:

$$\bar x = \frac{\displaystyle\int x\,\rho(x)\,dx}{\displaystyle\int \rho(x)\,dx}$$

Compare this with Step 3. It *is* the formula with the weight. The **centre of mass** is the average place, and each place counts as much as the mass that is there. The word "weight" for w comes from here.

{% include figure.html name="av-balance" caption="A flat shape on a support. Cut it into strips. Each strip pulls with its mass times its distance from the support. At 2.4 the pulls to the left and to the right are equal." %}

For a flat plate under a curve y = f(x), the strip at x has the mass f(x) dx, apart from a constant that cancels. So x̄ = ∫x f dx / A. For the height of the balance point, remember that the middle of a strip lies at half its height, ½f(x):

$$\begin{aligned} \bar x &= \frac1A\int x\,f(x)\,dx \\[4pt] \bar y &= \frac1A\int \tfrac12\,f(x)^2\,dx \end{aligned}$$

Under y = √x from 0 to 4 the area is 16/3, and ∫x√x dx = 64/5. So x̄ = (64/5)/(16/3) = 2.4, and ȳ = ½ · 8/(16/3) = 0.75. The 2.4 is the number that lesson 10.11 found in a roundabout way, from the volume of a turned body.

Two things make such calculations short. A line of symmetry goes through the balance point. And a thing made of parts can be treated as if each part were a single point: find the balance of the parts first, then the balance of these points. A hole is a part with *negative* mass.

### Step 8: When the middle can stand for the whole

Back to the rope. The work is ∫ y · (weight at y) dy, and that is the total weight times ȳ. So yes: for lifting, the whole may be replaced by its centre of mass. The same holds for the volume of a turned body (it needs the *mean* distance from the axis), and for the share of a load that each support of a beam has to carry (Problem 8).

Why does it work here and not in the warm cable? Because the quantity y stands in the formula *as it is*, not squared, not under a root. This is the rule behind the whole lesson:

> If what you want depends on x along a straight line, the average x is all you need to know about it. If it depends on x along a curve, the average is not enough.

The time a stone needs to fall goes with √h. The energy of a spinning wheel goes with r². The power of the wind goes with v³. For these you have to go back to the integral.

## Where the formula comes from

**The mean value.** Take n readings of f at even distances, and form the ordinary average:

$$\begin{aligned} & \frac{f(x_1) + \cdots + f(x_n)}{n} \\[4pt] &\quad = \frac{1}{b - a}\sum_{i=1}^n f(x_i)\,\frac{b - a}{n} \end{aligned}$$

On the right stands a sum for the integral with strips of the width (b − a)/n. For more and more readings it goes to ∫f dx / (b − a). So the new mean is the limit of the old one ✓. Note the words *at even distances*. If the readings are close together in one part, that part counts more. Then you have a weight, whether you wanted it or not.

**The change of the ruler.** Let the way s and the time t belong together, with ds = v dt. The mean of a quantity f over the way is

$$\frac{\int f\,ds}{\int ds} = \frac{\int f\,v\,dt}{\int v\,dt}$$

That is substitution (lesson 10.5). A mean over one ruler is a weighted mean over any other, and the weight is the rate at which the rulers pass each other.

**The balance point does not depend on where you start to count.** Move the zero of the ruler by c. Then every x becomes x − c, and

$$\frac{\int (x - c)\,\rho\,dx}{\int \rho\,dx} = \bar x - c$$

The point itself stays where it is in the board. And the parts rule: split the upper integral into two stretches. The first gives m₁x̄₁, the second m₂x̄₂. So x̄ = (m₁x̄₁ + m₂x̄₂)/(m₁ + m₂) ✓. With a hole, m₂ is subtracted above and below.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** There is only one formula: *add up (value times weight), and divide by the sum of the weights*. For the plain mean the weight is dx. For a balance point the value is the place and the weight is the mass. For work there is no division, because you want the total. Before you calculate, finish the sentence "the average over all …". The word that you put there is your weight.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Emptying a pond

A garden pond is round and shaped like a funnel with a flat bottom. At the height z above the bottom its radius is 2 + 2z metres. It is full to a depth of 2 metres. A pump has to lift all the water over a wall, and the top of the wall is 2.5 metres above the bottom. How much energy does that take?

**Asked.** The work against the weight of the water. A cubic metre of water weighs 9,810 newtons.

**Plan.** The water does not all have the same way to go. Water at the top has to rise by half a metre, water at the bottom by 2.5. But all the water *in one layer* has the same way. So the piece is a flat layer at the height z, and I follow each piece on its way.

{% include figure.html name="av-pond" caption="The pond from the side. A layer at the height z has to rise by 2.5 − z. The lower half of the depth holds a quarter of the water, but it needs almost half of the work." %}

**Work.** The layer is a disc with the volume π(2 + 2z)² dz = 4π(1 + z)² dz. It rises by 2.5 − z. So

$$W = 9{,}810 \cdot 4\pi\int_0^2 (1 + z)^2\,(2.5 - z)\,dz$$

It is easier with u = 1 + z, from 1 to 3. Then 2.5 − z = 3.5 − u:

$$\begin{aligned} & \int_1^3 (3.5u^2 - u^3)\,du \\[4pt] &\quad = \Bigl[\tfrac{3.5}{3}u^3 - \tfrac14u^4\Bigr]_1^3 \\[4pt] &\quad = 11.25 - 0.917 = 10.33 \end{aligned}$$

W = 9,810 · 4π · 10.33 = 1,273,000 joules, about 1.27 megajoules.

**Close.** Check it with Step 8. The pond holds 4π · 26/3 = 108.9 cubic metres. The mean height of the water is 1.31 metres (Problem 5 shows how), so on average it rises by 1.19 metres: 108.9 · 9,810 · 1.19 = 1,271,000 ✓.

Someone in a hurry would say: "The water is between 0 and 2 metres high, so on average 1, and it rises by 1.5." That gives 1.60 megajoules, a quarter too much. It is the average over the *depth*. What is needed is the average over the *water*, and most of the water is near the top, where the pond is wide.

And what does it mean in practice? 1.27 megajoules are 0.35 kilowatt hours. Even a pump that turns only 40 per cent of its electricity into lifting needs less than one. Lifting 109 tonnes of water over a garden wall costs about as much as an hour of ironing.

### Example 2: Your move. A sign that hangs crooked

A shop sign is cut from sheet steel, 8 kilograms per square metre. Its upper edge is straight and 1.2 metres long. Below it, at the distance x from the left end, the sign reaches down by

$$h(x) = 0.5\left(1 - \frac{x^2}{1.44}\right) \text{ metres}$$

- (a) How heavy is it?
- (b) Where is its centre of mass? Give the distance from the left end and the depth below the upper edge.
- (c) The sign is to hang from a single hook on the upper edge, and the edge is to be level. Where does the hook go? What happens if it is put in the middle, at 0.6?
- (d) A round window with the radius 0.1 metres is cut out. Its centre is 0.3 metres from the left end and 0.2 metres below the edge. Where does the hook go now?
- (e) During the night the sign slips and hangs from its left upper corner. How steep is the upper edge?

<details class="check" markdown="1">
<summary>Part (a): the mass</summary>

$$\begin{aligned} A &= \int_0^{1.2} 0.5\left(1 - \frac{x^2}{1.44}\right)dx \\[4pt] &= 0.5\,(1.2 - 0.4) = 0.40 \end{aligned}$$

0.40 square metres have 3.2 kilograms. (A parabola fills two thirds of its box: ⅔ · 1.2 · 0.5 ✓.)

</details>

<details class="check" markdown="1">
<summary>Part (b): the centre</summary>

Strips again, now with the weight x:

$$\begin{aligned} \int_0^{1.2} x\,h(x)\,dx &= 0.5\left(\frac{1.44}{2} - \frac{1.44^2}{4 \cdot 1.44}\right) \\[4pt] &= 0.5\,(0.72 - 0.36) = 0.18 \end{aligned}$$

So x̄ = 0.18/0.40 = 0.45 metres. For the depth, the middle of each strip is at ½h:

$$\begin{aligned} & \int_0^{1.2} \tfrac12\,h(x)^2\,dx \\[4pt] &\quad = 0.125 \cdot 1.2\left(1 - \frac23 + \frac15\right) = 0.08 \end{aligned}$$

and 0.08/0.40 = 0.20 metres below the edge.

{% include figure.html name="av-sign" caption="The sign with its centre of mass. The circle is the window of part (d)." %}

</details>

<details class="check" markdown="1">
<summary>Part (c): one hook</summary>

The hook must be exactly above the centre of mass, at 0.45 metres. Then the weight pulls straight through the hook, and nothing turns the sign.

If the hook is at 0.60, the weight pulls 0.15 metres to the left of it. The moment is 3.2 · 9.81 · 0.15 = 4.7 newton metres. The left end sinks, until the centre of mass is below the hook again.

</details>

<details class="check" markdown="1">
<summary>Part (d): the window</summary>

The window is a part with negative mass. Its area is π · 0.01 = 0.0314.

$$\begin{aligned} \bar x &= \frac{0.40 \cdot 0.45 - 0.0314 \cdot 0.30}{0.40 - 0.0314} \\[4pt] &= \frac{0.1706}{0.3686} = 0.463 \end{aligned}$$

The hook moves by 1.3 centimetres to the right, *away* from the hole. The depth stays at 0.20, because the window has its centre at that depth too.

</details>

<details class="check" markdown="1">
<summary>Part (e): hanging from the corner</summary>

The centre of mass comes to rest straight below the corner. Seen from the corner, it lies 0.45 along the edge and 0.20 at a right angle to it. (With the window: 0.463 and 0.20.) The angle between the edge and the vertical is

$$\arctan\frac{0.20}{0.45} = 24^\circ$$

So the edge does not hang straight down. It makes an angle of 66 degrees with the horizontal.

**Check.** This works backwards as well. Hang any flat shape from one point and draw the vertical line through it. Do the same from a second point. The lines cross in the centre of mass. No integral is needed, and it is a good test for one.

</details>

### Example 3: Off the usual path. The bus every ten minutes

A bus company promises "a bus every ten minutes, on average". The passengers do not look at a timetable. They come to the stop whenever they like. They complain that they wait much longer than five minutes. The company measures the ten gaps between eleven buses in a row. In minutes:

3, 17, 6, 14, 10, 2, 18, 9, 11, 10

They add up to 100. The average gap is 10 minutes, just as promised.

**The wrong turn.** "Whoever comes to the stop by chance comes, on average, in the middle of a gap. The average gap is 10 minutes. So the average wait is 5 minutes. The passengers exaggerate."

**Work.** Draw the wait as a function of the moment t at which you arrive. Right after a bus has left you wait for the whole gap g. Then the wait falls, one minute per minute, down to 0. So the curve is a row of right triangles, and each has the area ½g².

{% include figure.html name="av-bus" caption="How long you wait, if you come at the moment t. The gaps are 3, 17, 6, 14, 10, 2, 18, 9, 11 and 10 minutes. The line at 6.3 is the mean over the time." %}

The mean over the time is the whole area divided by 100 minutes:

$$\frac{\tfrac12\,(3^2 + 17^2 + \cdots + 10^2)}{100} = \frac{630}{100} = 6.3$$

The passengers are right. They wait 6.3 minutes. The first half of the wrong turn was correct: within *their* gap they wait half of it. But their gap is not an average gap. A gap of 18 minutes catches nine times as many people as a gap of 2. The gap in which a passenger stands is, on average,

$$\frac{3 \cdot 3 + 17 \cdot 17 + \cdots}{100} = 12.6 \text{ minutes}$$

The company averages *over buses*. The passengers average *over minutes*. In the second average each gap has its own length as its weight.

**How to notice.** Ask who is counted. If you choose a *moment* by chance and look at what is going on, you hit long things more often than short ones. The same trap is everywhere. Ask the patients who are in a hospital today how long they have been staying, and the long stays are far too frequent. Ask students how full their lecture is, and you hear about the full ones. Look at your running programs at any moment, and you see mostly slow ones.

**What to do.** The formula says how to help without buying a single bus. Not the number of buses matters, but the sum of the squares. If each driver who is too close to the bus in front waits a little at some stops, the gaps may become 7, 13, 8, 12, 10, 7, 13, 9, 11, 10. The average is still 10, and the mean wait is 5.23 minutes. With perfectly even gaps it is 5. If the buses always arrive in pairs, it approaches 10, and in bunches of three 15, still with the same number of buses.

**Close.** For any gaps the mean wait is ½ · (mean of g²)/(mean of g). The mean of the squares is never smaller than the square of the mean (lesson 9.10). So the mean wait is *at least* half of the mean gap, and it is equal only if all gaps are equal. The passengers who complain are not unlucky. It follows from the arithmetic.

## What people get wrong

- **The middle between the highest and the lowest.** You can count on that for a straight line, and for a curve that looks the same after half a turn, like a whole wave. A mirror is not enough: x² on [−1, 1] is symmetrical, but the middle is ½ and the mean is ⅓. *How to notice:* ask how long the thing stays near each of the two ends.
- **No answer to "per what?".** Per minute, per kilometre, per person and per litre give different averages of the same thing. *How to notice:* finish the sentence "the average over all …". If two people quarrel about an average, this is almost always the reason.
- **An average of averages.** One stretch of 10 kilometres at 50, one of 90 at 100: the mean is not 75. *How to notice:* the parts have different sizes, and the sizes do not occur in your calculation.
- **First average, then apply the formula.** Allowed only if the formula is a straight line. *How to notice:* look for a square, a root, a product of two changing things, or an x below a fraction bar.
- **The same way for all pieces.** Multiplying the whole weight of the water by the height of the wall. *How to notice:* ask where the first drop starts and where the last one does.
- **The distance without the mass, or the mass without the distance.** Both have to be in a moment. *How to notice:* the units. A moment has kilograms times metres. A centre of mass must come out in metres.
- **A balance point outside of the thing.** That is no mistake. The centre of a ring lies in the hole. But if x̄ is outside the whole *stretch* from a to b, something is wrong.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Find the mean value of the function on the stretch. At which place does the function take it? Compare it with the mean of the two end values.

- (a) x² on [0, 3]
- (b) $$e^{-x}$$ on [0, 2]
- (c) 1/x on [1, e²]
- (d) √x on [0, 4]

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 9/3 = 3. The function takes it at √3 = 1.73. The mean of the end values is 4.5.

(b) (1 − $$e^{-2}$$)/2 = 0.432, taken at −ln 0.432 = 0.839. The end values have the mean 0.568.

(c) ln e² = 2, divided by the width e² − 1 = 6.389: 0.313, taken at 6.389/2 = 3.19. The end values have the mean 0.568.

(d) (2/3 · 8)/4 = 4/3, taken at 16/9 = 1.78. The end values have the mean 1.

**Check.** The first three are bent upwards, and their mean is below the mean of the ends. √x is bent downwards, and its mean is above ✓.

**Answer:** (a) 3 at 1.73. (b) 0.432 at 0.839. (c) 0.313 at 3.19. (d) 1.333 at 1.78.

</details>

**2.** Find the mean value without an antiderivative. Use straight lines, symmetry, or an area that you know.

- (a) 8 − 3x on [−2, 4]
- (b) 5 + 2cos(πt/12) on [0, 24]
- (c) √(9 − x²) on [−3, 3]
- (d) the distance of x from 2, on [0, 8]
- (e) x³ on [−2, 2], and then the size of x³ without its sign

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A straight line. The middle of the stretch is 1: 8 − 3 = 5.

(b) One full wave around the level 5. The mean is 5.

(c) A half disc with the area 9π/2 = 14.14, on the width 6: 3π/4 = 2.356.

(d) Two triangles: ½ · 2 · 2 + ½ · 6 · 6 = 20. Divided by 8 that is 2.5.

(e) The two halves cancel: 0. Without the sign: 2 · (16/4)/4 = 2.

**Check.** (c) is π/4 = 0.785 times the largest value 3. That is the share of a disc in its square ✓.

**Answer:** (a) 5. (b) 5. (c) 2.356. (d) 2.5. (e) 0 and 2.

</details>

**3.** Find the total, with its unit.

- (a) A heater takes 2.4 − 0.2t kilowatts, t hours after the start, for 6 hours.
- (b) A tapered rod is 4 metres long. At x metres from its thick end it has 3 − 0.5x kilograms per metre.
- (c) You push a cupboard over a carpet with a force of 40 + 15x newtons, for 2 metres.
- (d) At r kilometres from the centre of a town live 4,000$$e^{-r/3}$$ people per square kilometre. How many live within 6 kilometres?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A straight line, so mean times length: at t = 3 it is 1.8, and 1.8 · 6 = 10.8 kilowatt hours.

(b) In the middle, at x = 2, it is 2 kilograms per metre: 2 · 4 = 8 kilograms.

(c) In the middle 55 newtons: 55 · 2 = 110 joules.

(d) Rings, with the area 2πr dr:

$$\begin{aligned} & 8{,}000\pi\int_0^6 r\,e^{-r/3}\,dr \\[4pt] &\quad = 8{,}000\pi \cdot 9\,\bigl(1 - 3e^{-2}\bigr) = 134{,}000 \end{aligned}$$

**Check.** (d) The disc has 113 square kilometres. So the mean is 1,190 people per square kilometre, between the 4,000 in the centre and the 541 at the edge ✓. It is closer to the lower value, because most of the area lies outside.

**Answer:** (a) 10.8 kWh. (b) 8 kg. (c) 110 J. (d) about 134,000 people.

</details>

**4.** Find the work.

- (a) A spring with k = 200 newtons per metre is stretched by 10 centimetres, and then by 10 centimetres more. Give both parts.
- (b) A ship pulls up its anchor. The anchor has 900 kilograms. It hangs on a chain of 60 metres with 30 kilograms per metre. (Leave out the push of the water.) How long does a winch of 12 kilowatts need?
- (c) A piston is pushed in against a force of 60/x newtons, from x = 1 metre to x = 0.5.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) ½ · 200 · 0.1² = 1 joule. The whole 20 centimetres take ½ · 200 · 0.2² = 4 joules. So the second part takes 3.

(b) The anchor goes up by 60 metres: 900 · 9.81 · 60 = 529,740 joules. The chain has 1,800 kilograms, and its middle goes up by 30 metres: 1,800 · 9.81 · 30 = 529,740 joules, by chance the same. Together 1.06 megajoules. At 12,000 joules per second that takes 88 seconds.

(c) The force acts towards smaller x. The work is 60 · ln(1/0.5) = 60 · 0.693 = 41.6 joules.

**Check.** (c) The force goes from 60 to 120 newtons over half a metre, so the work is between 30 and 60 joules, and below 45, because 60/x is bent upwards ✓.

**Answer:** (a) 1 J and 3 J. (b) 1.06 MJ, 88 seconds. (c) 41.6 J.

</details>

**5.** Find the point of balance.

- (a) 4, 6 and 10 kilograms at the marks 1, 3 and 8 of a light rod
- (b) the triangle with the corners (0, 0), (6, 0) and (6, 3)
- (c) a half disc with the radius r, lying on its straight side
- (d) the water in the pond of Example 1: at what height is its centre of mass?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) (4 · 1 + 6 · 3 + 10 · 8)/20 = 102/20 = 5.1.

(b) The upper edge is y = ½x and the area is 9. ∫x · ½x dx from 0 to 6 is 36, so x̄ = 4. ∫½ · ¼x² dx is 9, so ȳ = 1. In every triangle the point lies at a third of the height above each side.

(c) By symmetry it is on the middle line. The strip at x has the height √(r² − x²):

$$\bar y = \frac{\tfrac12\int_{-r}^{r}(r^2 - x^2)\,dx}{\tfrac12\pi r^2} = \frac{\tfrac23r^3}{\tfrac12\pi r^2} = \frac{4r}{3\pi}$$

That is 0.424r.

(d) The weight of a layer is (1 + z)² dz. With u = 1 + z:

$$\begin{aligned} \bar z &= \frac{\int_1^3 (u - 1)\,u^2\,du}{\int_1^3 u^2\,du} \\[4pt] &= \frac{20 - 8.667}{8.667} = 1.31 \text{ m} \end{aligned}$$

**Check.** (c) with Pappus: turn the half disc around its straight side. The middle goes 2π · 4r/(3π) = 8r/3 far, times the area ½πr² gives (4/3)πr³, the ball ✓.

**Answer:** (a) 5.1. (b) (4, 1). (c) 4r/(3π) = 0.424r above the straight side. (d) 1.31 m.

</details>

### In the wild

**6.** *The jump from the bridge.* A bungee cord is 20 metres long when it hangs loose. When it is stretched by x metres, it pulls with 50x newtons. A jumper of 70 kilograms falls from a bridge.

- (a) At the lowest point the jumper is at rest for a moment. All the energy of the fall is then in the cord. Write this as an equation for x.
- (b) How far below the bridge is the lowest point?
- (c) How hard does the cord pull there, compared with the weight of the jumper?
- (d) The water is 70 metres below the bridge. A jumper of 95 kilograms wants to use the same cord. What do you say?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The weight does work over the whole fall, 20 + x metres. The cord takes up ∫50x dx = 25x²:

$$686.7\,(20 + x) = 25x^2$$

(b) 25x² − 686.7x − 13,734 = 0 gives

$$\begin{aligned} x &= \frac{686.7 + \sqrt{686.7^2 + 100 \cdot 13{,}734}}{50} \\[4pt] &= 40.9 \end{aligned}$$

So the lowest point is 60.9 metres below the bridge.

(c) 50 · 40.9 = 2,045 newtons. That is three times the weight.

(d) The weight is 932 newtons. The same equation gives x = 51.7 and a depth of 71.7 metres. That is under the water. Say no, and take a stronger cord or a shorter one. 36 per cent more mass cost 10.8 metres. A real operator weighs everybody and changes the cord.

**Check.** (b) 686.7 · 60.9 = 41,820 and 25 · 40.9² = 41,820 ✓.

**Answer:** (b) 60.9 m. (c) 2,045 N, about three times the weight. (d) No: 71.7 m.

</details>

**7.** *How warm is the lake?* A lake is 20 metres deep. At the depth z the water has 4 + 18$$e^{-z/5}$$ degrees. The lake becomes narrower with the depth. At the depth z it has the area $$A_0(1 - z/20)$$.

- (a) A diver takes the temperature every metre on the way down and forms the average. What does the diver get, about?
- (b) An engineer wants to take heat out of the lake with a heat pump. What is the average temperature of the *water*?
- (c) Why is (b) higher? Would it be higher in any lake?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The mean over the depth: $$\int_0^{20} 18e^{-z/5}\,dz = 90(1 - e^{-4}) = 88.35$$. So 4 + 88.35/20 = 8.4 degrees.

(b) Now each layer counts with its volume, $$A_0(1 - z/20)\,dz$$. The sum of the weights is 10 (times $$A_0$$). Integration by parts gives

$$\int_0^{20} z\,e^{-z/5}\,dz = 25\,(1 - 5e^{-4}) = 22.71$$

and $$\int_0^{20} e^{-z/5}\,dz = 4.908$$. So

$$4 + \frac{18}{10}\left(4.908 - \frac{22.71}{20}\right) = 10.8$$

The water has 10.8 degrees on average.

(c) The warm layers are at the top, and there the lake is wide. In a lake with upright walls both averages would be the same. In a cave that becomes wider with the depth, (b) would be lower. It would also be lower in the same lake in winter, when the water under the ice is colder than the water below.

**Check.** The lowest value is 4, the highest is 22, and half of the volume lies above 5.9 metres, where the water has more than 9.5 degrees ✓.

**Answer:** (a) 8.4 degrees. (b) 10.8 degrees. (c) The weight is the area, and it is large where the water is warm.

</details>

**8.** *Two axles.* A lorry has its front axle at 0 and its rear axle at 5 metres. The empty lorry presses with 3.0 tonnes on the front axle and with 2.0 on the rear. The bed reaches from 1 to 7 metres. The law allows 5.0 tonnes in front and 7.0 at the rear. Six tonnes of machine parts are on the bed, more and more of them towards the rear: at x metres there are 0.5 + (x − 1)/6 tonnes per metre.

- (a) Check the six tonnes, and find the centre of mass of the load.
- (b) What does the load add to each axle? (Take moments around the front axle.) Is the lorry legal?
- (c) The load is turned around, so that the heavy end is in front. And now?
- (d) What if it is spread evenly?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Count u = x − 1 from the front of the bed. The mass is ∫(0.5 + u/6) du = 3 + 3 = 6 ✓. The moment is ∫(0.5u + u²/6) du = 9 + 12 = 21. So the centre is at u = 21/6 = 3.5, and x̄ = 4.5 metres.

{% include figure.html name="av-lorry" caption="The load of part (a) on the bed. The arrow marks its centre of mass." %}

(b) Around the front axle the load turns with 6 · 4.5 = 27. The rear axle must hold against it, 5 metres away: 27/5 = 5.4 tonnes. The front axle gets the rest, 0.6. Together with the empty lorry: 3.6 in front and 7.4 at the rear. *Not legal*, although the lorry as a whole has only 11 of its 12 tonnes.

(c) Now the centre is 6 − 3.5 = 2.5 metres behind the front of the bed, x̄ = 3.5. Rear: 6 · 3.5/5 = 4.2, front 1.8. In total 4.8 and 6.2. Both are allowed.

(d) The centre is in the middle, x̄ = 4. Rear 4.8, front 1.2. In total 4.2 and 6.8. Allowed, but close to the limit at the rear.

**Check.** In each case both axles together carry 6 tonnes of load ✓. If the centre were behind x = 5, the load would take weight *off* the front axle, and the lorry would steer badly.

**Answer:** (a) 4.5 m. (b) 3.6 t and 7.4 t, not legal. (c) 4.8 t and 6.2 t, legal. (d) 4.2 t and 6.8 t, legal.

</details>

**9.** *The can that does not tip.* A drink can is 12 centimetres high. Empty it has 15 grams, with its centre in the middle. Full it holds 330 grams of drink. You drink, and the can stands on the table with a level of h centimetres.

- (a) Where is the centre of mass of can and drink together, as a function of h?
- (b) Where is it when the can is full, and when it is empty?
- (c) Without calculus: imagine that you pour a thin layer into the can. When does the centre go down, and when up? So where is it lowest?
- (d) Find this h. Is it a good idea to put a can down with that level on a shaking table in a train?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) One centimetre of drink has 330/12 = 27.5 grams, and its centre is at ½h:

$$y(h) = \frac{15 \cdot 6 + 27.5h \cdot \tfrac12h}{15 + 27.5h}$$

(b) Full and empty: both times 6 centimetres.

(c) A new layer sits at the height h. If h is below the centre of mass, the layer pulls the centre down. If it is above, it pulls it up. So the centre is lowest exactly when *the level is at the centre of mass*: y(h) = h.

(d) 90 + 13.75h² = 15h + 27.5h², so 13.75h² + 15h − 90 = 0 and

$$h = \frac{-15 + \sqrt{225 + 4{,}950}}{27.5} = 2.07$$

At a level of 2.07 centimetres the centre is also at 2.07 centimetres. With this level the can may be tilted furthest before it falls over. A shaking table tilts and jerks, so yes: two centimetres are better there than a full or an empty can. (A knock with the elbow is another question. There the weight counts as well, and the full can is harder to tip over.)

{% include figure.html name="av-can" caption="The height of the centre of mass against the level of the drink. The dashed line is the level itself. It meets the curve at its lowest point." %}

**Check.** y(2.07) = (90 + 58.9)/(15 + 56.9) = 2.07 ✓.

**Answer:** (b) 6 cm both times. (c) When the level is at the centre of mass. (d) 2.07 cm.

</details>

**10.** *Where does the fire engine stand?* Find the mean distance from the station to a house.

- (a) A village lies along a straight road of 12 kilometres. The station is in the middle, or at one end.
- (b) A round town has the radius 6 kilometres, with houses everywhere equally dense. The station is in the centre.
- (c) The same town, but the houses are denser in the middle: proportional to 1 − r/6.
- (d) As in (b), but the station is on the edge of the town. (Put the station at the origin. In polar coordinates the town is r ≤ 12cos θ.)
- (e) The engine drives 40 kilometres per hour. For which of these questions is the mean distance enough: the mean driving time; the share of houses that are reached within 8 minutes?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) From the middle the distances run evenly from 0 to 6: mean 3. From the end, from 0 to 12: mean 6.

(b) The weight of the ring at r is 2πr:

$$\frac{\int_0^6 r \cdot r\,dr}{\int_0^6 r\,dr} = \frac{72}{18} = 4$$

Two thirds of the radius.

(c) The weight is r(1 − r/6):

$$\frac{\int_0^6 (r^2 - r^3/6)\,dr}{\int_0^6 (r - r^2/6)\,dr} = \frac{72 - 54}{18 - 12} = 3$$

(d) Seen from the station, cut the town into thin wedges with the angle dθ. The wedge in the direction θ reaches as far as C = 12cos θ. A small piece of it at the distance r has the area r dr dθ. The inner integral adds up these pieces along one wedge, and θ stands still meanwhile. It gives $$\tfrac13C^3 = 576\cos^3\theta$$. The outer integral then adds up the wedges:

$$\begin{aligned} & \int_{-\pi/2}^{\pi/2}\int_0^{C} r^2\,dr\,d\theta \\[4pt] &\quad = \int_{-\pi/2}^{\pi/2} 576\cos^3\theta\,d\theta = 768 \end{aligned}$$

and divided by the area 36π this is 6.79 kilometres. The drive becomes 70 per cent longer.

(e) Time is distance divided by 40, a straight line. So the mean distance is enough: 4 kilometres mean 6 minutes. The share is another question. In 8 minutes the engine gets 5.33 kilometres far, and in (b) that is (5.33/6)² = 79 per cent of the houses. The mean distance alone does not tell you that. The town in (c) and another one with the same mean may have quite different shares.

**Check.** (d) must be more than the 6 kilometres to the centre, because the centre is the middle of the town, and distances are bent upwards ✓.

**Answer:** (a) 3 km and 6 km. (b) 4 km. (c) 3 km. (d) 6.79 km. (e) Enough for the time, not for the share.

</details>

### Stretch

**11.** *The average that runs along.* Let A(x) be the mean value of f from 0 to x:

$$A(x) = \frac1x\int_0^x f(t)\,dt$$

- (a) Show that x · A′(x) = f(x) − A(x). Say in words what it means.
- (b) Where can A have a top?
- (c) Somebody only recorded the running average, A(x) = 6x − x². Find f. Check (b).
- (d) The version with single numbers: after n values the mean is $$A_n$$. Then comes the value x. Show that $$A_{n+1} = A_n + \dfrac{x - A_n}{n + 1}$$. After 10 exams the mean is 6.4. What must the next one be to raise it to 6.5?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) x · A(x) = ∫₀ˣ f. Differentiate both sides: A + xA′ = f. So the average rises while the newest value is *above* it, and falls while it is below. The further you are along, the slower it moves, because of the x.

(b) Where A′ = 0, that is, where f = A. The newest value is just average. This is the can of Problem 9, and it is the rule of lesson 9.1: the average cost is lowest where the last unit costs exactly the average.

(c) f = A + xA′ = 6x − x² + x(6 − 2x) = 12x − 3x². A has its top at x = 3 with A = 9, and f(3) = 36 − 27 = 9 ✓.

(d) The sum of n + 1 values is $$nA_n + x = (n + 1)A_n + (x - A_n)$$. Divide by n + 1 ✓. For the exam: 6.5 = 6.4 + (x − 6.4)/11, so x = 7.5.

**Check.** (d) 64 + 7.5 = 71.5, and 71.5/11 = 6.5 ✓. A program needs only this line to keep an average of endlessly many values. It does not have to store any of them.

**Answer:** (b) where f = A. (c) f = 12x − 3x². (d) 7.5.

</details>

**12.** *Two random places.* The lift in a high building goes from one random floor to another. Let the building have the height 1, and let start x and goal y be anywhere between 0 and 1, all equally likely.

- (a) The start is at x. What is the mean distance to the goal?
- (b) What is the mean over all starts as well?
- (c) What is the mean of the *square* of the distance, and its root?
- (d) The head of an old hard disk moves like this from track to track. Suppose that a move over the whole disk takes 12 milliseconds, and that the time goes with the *square root* of the distance. The distance d occurs with the density 2(1 − d). What is the mean time? What would someone get who puts the mean distance into the root?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Two triangles, one below x and one above: ½x² + ½(1 − x)².

(b) The mean of this over x: ½ · ⅓ + ½ · ⅓ = ⅓. On average the lift goes over a third of the building.

(c) For a fixed x it is ⅓x³ + ⅓(1 − x)³. The mean over x is ⅓ · ¼ + ⅓ · ¼ = ⅙. The root is 0.408. It is larger than ⅓, as it must be.

(d) First apply the root, then average:

$$\int_0^1 \sqrt d \cdot 2(1 - d)\,dd = 2\left(\frac23 - \frac25\right) = \frac{8}{15}$$

So 12 · 0.533 = 6.4 milliseconds. With the mean distance first: 12 · √(1/3) = 6.93 milliseconds, too much. The root is bent downwards, so the mean of the roots is below the root of the mean.

**Check.** The density in (d) gives the mean distance ∫d · 2(1 − d) dd = 1 − ⅔ = ⅓, as in (b) ✓.

**Answer:** (a) ½x² + ½(1 − x)². (b) ⅓. (c) ⅙, root 0.408. (d) 6.4 ms; the short way gives 6.93 ms.

</details>

**13.** *The flood wall.* A concrete wall keeps back a river. At the depth z below the surface the water presses with 9,810z newtons on each square metre. Look at one metre of the wall's length.

- (a) The water stands h metres high. What is the whole force on the wall?
- (b) One single push with this force should have the same effect. At what height must it act? (It must have the same moment around the foot of the wall.)
- (c) Show that the moment that wants to tip the wall over is 1,635h³ newton metres.
- (d) The wall is 1.5 metres high and d metres thick. Concrete has 2,400 kilograms per cubic metre. It holds only by its weight, and it would tip over its rear edge. How thick must it be for h = 1.5, and how thick for h = 1.0?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\displaystyle\int_0^h 9{,}810z\,dz = 4{,}905h^2$$.

(b) The mean depth, with the pressure as the weight:

$$\bar z = \frac{\int_0^h z \cdot z\,dz}{\int_0^h z\,dz} = \frac{h^3/3}{h^2/2} = \frac23h$$

So the push acts at the height h/3 above the foot.

{% include figure.html name="av-wall" caption="The pressure of the water grows with the depth. The whole push acts at a third of the height. The weight of the wall works against it, with half of the thickness as its lever." %}

(c) 4,905h² · h/3 = 1,635h³ ✓.

(d) One metre of the wall weighs 2,400 · 9.81 · 1.5 · d = 35,316d newtons. Its centre is ½d in front of the rear edge. So 17,658d² must be at least 1,635h³.

For h = 1.5: d² = 5,518/17,658 = 0.3125, d = 0.56 metres. For h = 1.0: d² = 0.0926, d = 0.30 metres.

**Check.** Half as much water again, 1.5 in place of 1.0, makes the moment 1.5³ = 3.4 times as large. That is why walls that have held for a hundred years fail in the one flood that is a little higher. (A real wall also needs a margin, because water gets under the foot and lifts it.)

**Answer:** (a) 4,905h² N. (b) h/3 above the foot. (d) 0.56 m and 0.30 m.

</details>

## In a paper

J. D. C. Little, "A Proof for the Queuing Formula: L = λW", Operations Research, 1961. The paper has five pages, and its formula, known as **Little's law**, is one of the most used in the whole subject. It connects three averages of anything that people or things enter and leave again: a shop, a hospital, a warehouse, a web server.

**The setting.** From the abstract:

> In a queuing process, let 1/λ be the mean time between the arrivals of two consecutive units, L be the mean number of units in the system, and W be the mean time spent by a unit in the system.

So λ is the number of arrivals per minute. Look at the three averages. λ and L are means *over time*. W is a mean *over units*. The formula L = λW says that they belong together. People had used it for years, and there were proofs for special cases. The heart of Little's proof is one sentence under his only figure. Here $$n_s$$ is the number of units inside at the time s:

> The area under the curve $$n_s$$ from 0 to $$t_m$$ is, except for certain carry-over effects at the ends of the interval, the sum of the waiting times of the units that arrived during the interval.

**Work it.** A repair counter for bicycles is open for two hours, 120 minutes. Seven customers come.

| customer | comes at | leaves at |
| --- | --- | --- |
| 1 | 5 | 25 |
| 2 | 12 | 42 |
| 3 | 20 | 50 |
| 4 | 40 | 60 |
| 5 | 47 | 82 |
| 6 | 75 | 95 |
| 7 | 90 | 115 |

- (a) Draw the number of customers inside, n(t), and find the area under it. In what unit is it?
- (b) Find the same area from the table, without the drawing. Then find L, λ and W, and check the formula.
- (c) Show that L = λW holds *exactly* for every shop that is empty at the start and at the end, whatever happens in between.
- (d) Now look only at the time from 0 to 45. What are the sum of the stays of those who arrived, the area, and the "carry-over effect"? When does it no longer matter?
- (e) Use the formula. A hospital has 170 patients on an average day, and 34 are admitted each day. A server gets 500 requests a second, and each stays for 0.2 seconds. A shelf holds on average 60 jars, and each jar stands there for 40 days.
- (f) In a shop that is too small, more people come than leave, all day long. The manager measures λ and the mean number L so far, and calculates W = L/λ. What is wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) From 5 to 12 there is one customer inside, from 12 to 20 there are two, from 20 to 25 three, and so on. The columns are

7 + 16 + 15 + 30 + 6 + 10 + 9 + 20 + 15 + 14 + 8 + 10 + 20 = 180

The unit is customers times minutes: 180 *customer minutes*.

(b) The stays are 20, 30, 30, 20, 35, 20 and 25 minutes. Their sum is 180 as well. It is the same area, cut into rows: each customer is a bar of the height 1, as long as the stay. (You counted a pile in this way in lessons 10.2 and 10.6.)

{% include figure.html name="av-count" caption="The seven customers as bars, and the number of people inside at each moment. Both pictures have the area 180. One is counted by rows, the other by columns." %}

L = 180/120 = 1.5 customers. λ = 7/120 per minute. W = 180/7 = 25.7 minutes. And λW = (7/120) · (180/7) = 1.5 ✓.

(c) Let T be the opening time and m the number of customers. The area is ∫n dt = T · L, by columns, because L is the mean of n over the time. It is also the sum of all stays, m · W, by rows. So

$$T \cdot L = m \cdot W \quad\text{and}\quad L = \frac mT\,W = \lambda W$$

Nothing about chance was needed. It does not matter who is served first, how many counters there are, or whether the customers come in crowds. The paper says so too:

> The results are remarkably free of specific assumptions about arrival and service distributions, independence of interarrival times, number of channels, queue discipline, etc.

(d) Up to minute 45 four customers have come, and their stays add up to 100. But number 3 is still inside for 5 minutes after 45, and number 4 for 15. These 20 customer minutes lie to the right of the end. The area up to 45 is 80. The 20 are the piece that Little calls B in his figure.

The formula is about averages, so everything is divided by the time. If the number of people inside *and* the length of their stays remain bounded while T grows, B stays bounded too, and B/T goes to 0. (The number alone is not enough. A single guest with a stay of years makes n only 1 larger, but B huge.) That is what the four pages around the picture are for. They say precisely in which sense a process with chance in it "stays bounded".

(e) Hospital: W = 170/34 = 5 days. Nobody had to follow a single patient. Server: L = 500 · 0.2 = 100 requests are inside at any time. So there must be room for a hundred. Shelf: λ = 60/40 = 1.5 jars are sold per day.

(f) The carry-over effect does not stay bounded. The line grows, and at every moment many people are inside whose stay is not over yet. They are in L, but a good part of their stay still lies in the future. A W calculated from this is too small, and it does not describe the next customer either. The formula needs a shop that keeps up. Little's condition for this is that the process is "strictly stationary": it looks the same today and next year.

</details>

**When does it not hold?** The paper asks this itself. Suppose some people look through the door, see the line and go away. If λ counts them, the formula is wrong. The paper gives two repairs. Either λ counts "only those arrivals that join the system". Or one says that those who go away have a stay of length zero, and includes them in the mean W. Both are right, and they give different values for λ *and* for W. It is once more the question "the average over all what?".

**What came of it.** The paper leaves open what "the system" is. If you draw the border around the waiting line only, you get $$L_q = \lambda W_q$$ for the line. If you draw it around the counter, you get the mean number of busy counters. The same λ goes through each of them. That is why the formula can be used for a part of a computer, for a ward, or for all goods on the sea. Whoever knows two of the three averages gets the third for nothing.

**Four things for a reader.** If two averages are taken over different things, look for the *total* that they have in common. Here it is one area. Draw that total and cut it in two directions. If a proof has a picture, find the sentence that says what the picture proves, and test it on seven customers. And ask what the many pages around it are for: usually for the ends of the interval and for what "in the long run" means.

## In code

Optional. Nothing later depends on it.

The program lets visitors come to a single counter by chance, one a minute on average. It measures the area under the number of people inside *up to the last arrival*, as the paper does. So the carry-over effect is in it. The load is the mean time that a visitor needs at the counter, in minutes. With 0.8 the counter keeps up. With 1.2 it does not.

```python
"""One area, counted by columns and by rows: the law of the waiting line."""
from random import Random


def visits(m, load, rng):
    """m visitors at one counter: (time of arrival, time of leaving)."""
    result, now, free = [], 0.0, 0.0
    for _ in range(m):
        now += rng.expovariate(1.0)                       # one a minute
        free = max(free, now) + rng.expovariate(1 / load)
        result.append((now, free))
    return result


def columns(people, end):
    """Area under the number of people inside, from 0 to end."""
    steps = sorted([(a, 1) for a, _ in people] + [(b, -1) for _, b in people])
    area, inside, last = 0.0, 0, 0.0
    for t, change in steps:
        t = min(t, end)
        area += inside * (t - last)
        inside, last = inside + change, t
    return area


if __name__ == "__main__":
    print("  load  visitors        L   rate x W")
    for load in (0.8, 1.2):
        for m in (10, 100, 1000, 100_000):
            people = visits(m, load, Random(5))
            end = people[-1][0]                           # the last arrival
            stay = sum(b - a for a, b in people) / m
            print(f"{load:6} {m:9} {columns(people, end) / end:8.2f} "
                  f"{m / end * stay:10.2f}")
```

```text
  load  visitors        L   rate x W
   0.8        10     1.12       1.44
   0.8       100     6.66       6.99
   0.8      1000     3.11       3.12
   0.8    100000     3.94       3.94
   1.2        10     2.19       3.11
   1.2       100    17.08      25.89
   1.2      1000    87.10      95.72
   1.2    100000  7910.73    9459.54
```

In the upper half the two columns come together. In the lower half they do not, however long you wait. There the people who are still inside at the end are always a fixed share of all.

**Your turn.** Stand at the bus stop of Example 3 at 100,000 random moments. How long do you wait on average, and how long is the gap into which you have come? Do it for the measured gaps, for the repaired ones, and for buses that come in pairs, with gaps of 1 and 19 minutes in turn.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.


def meet(gaps, rng, tries=100_000):
    """Mean wait and mean gap for somebody who comes at a random moment."""
    wait = met = 0.0
    for _ in range(tries):
        t = rng.random() * sum(gaps)
        for g in gaps:
            if t < g:
                break
            t -= g
        wait += g - t
        met += g
    return wait / tries, met / tries


print("  gaps         mean wait   mean gap met")
for name, gaps in (("as measured", (3, 17, 6, 14, 10, 2, 18, 9, 11, 10)),
                   ("repaired", (7, 13, 8, 12, 10, 7, 13, 9, 11, 10)),
                   ("in pairs", (1, 19) * 5)):
    wait, met = meet(gaps, Random(7))
    print(f"  {name:12} {wait:8.2f} {met:12.2f}")
```

```text
  gaps         mean wait   mean gap met
  as measured      6.30        12.59
  repaired         5.23        10.46
  in pairs         9.02        18.08
```

The mean gap is 10 minutes in all three cases. The passenger meets a gap of 12.6, 10.5 or 18 minutes, and waits half of that.

</details>
