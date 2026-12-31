---
title: "Line Integrals"
description: "Two people pull equal sledges to the same hut, one by a short steep path, the other by a long gentle road. Who has worked more? The hill does not care which way was taken, and the snow cares about nothing else. This lesson teaches you to add up a push along any path, bent or straight, and to tell from a formula alone whether the way matters. You use it on an engine that runs on a cup of tea, on a hill that has to be rebuilt from its slopes, and on the clamp with which an electrician reads a current without touching the wire. The paper ranks films with the same question: can opinions be the slopes of one hill, or do they go round in circles?"
level: Beginner
time: 5 h
math: true
prereqs:
  - /math/vector-calculus/vector-fields/
  - /math/multivariable-calculus/gradient-and-directional-derivatives/
  - /math/integral-calculus/substitution/
next:
  - /math/vector-calculus/divergence-curl-and-the-laplacian/
---

## The problem

It is winter, and a hut in the mountains gets its firewood by sledge. From the last car park two ways lead up. The hunters' path goes straight up the slope. The forest road winds round the hill and is four times as long. Runa and Ivo have equal loads. Runa takes the path, Ivo takes the road, and at the hut each is sure to have worked harder.

"You had it easy," says Runa. "My sledge hung on the rope like a stone." "For ten minutes," says Ivo. "Mine hung on the rope for an hour."

Here are the numbers. A sledge with wood weighs 400 newtons, which is about 40 kilograms. The hut is 150 metres above the car park. On the map the path is 600 metres long and the road 2,400 metres. The runners slide well. The snow holds them back with a twentieth of the force that presses them down.

{% include figure.html name="wd-sledge" caption="The two ways, stretched out straight and seen from the side. Both climb 150 metres. The bars show what each way costs, separated into the work against the weight and the work against the snow." %}

- Who has worked more, and by how much?
- Is there a rule that tells which part of the work depends on the way and which does not?
- Runa's plan for the summer: a round trip on which the wind pushes more than it holds back, so that one gets home with a profit. Is there such a round?

The first question needs a way to add up a force along a path. The second needs one idea, and it is the main idea of this lesson. The third is an old dream. People have built machines for it for more than eight hundred years, and you will be able to say when it is hopeless and when it is not.

## Building the idea

### Step 1: A push counts only along the way

Pull a sledge ten metres over flat snow with 50 newtons, straight ahead. The **work** is force times way: 50 · 10 = 500. The unit is the newton-metre, and it is called joule.

Now the rope goes up at an angle, 60 degrees to the ground. The same 50 newtons now partly lift the sledge and partly pull it ahead. Only the part along the way moves it: 50 · cos 60° = 25 newtons. The work is 250 joules. And if a friend pushes on the side of the sledge, across the way, this push does no work at all, however strong it is.

{% include figure.html name="wd-part" caption="Three pushes of the same strength on the same way. What counts is the shadow of the push on the way: all of it, half of it, nothing." %}

You know this shadow. It is the dot product of lesson 12.2. If the force is the arrow **F** and the way is the arrow **d**, then

$$\text{work} = \mathbf F\cdot\mathbf d = F_1 d_1 + F_2 d_2$$

If the push points partly against the way, the number is negative. The push then takes something away. That is not an exception. It is what happens on half of all ways.

### Step 2: On a bent way, add up small pieces

The rule needs a constant force and a straight way. Nature gives you neither. The wind is stronger at one place than at another, and ways have bends.

Here is a case for the rest of this lesson. A frozen lake lies between the car park of a village and a second hut. The ice is flat, so there is nothing to climb. A strong wind blows from the west. Near the southern shore a forest takes most of it away, and further out it gets stronger. On a big bale of hay on a sledge it pushes with

$$\mathbf F(x, y) = (10 + 0.2\,y,\ 0)$$

newtons, where x and y are metres to the east and to the north. The village A lies at (0, 0), and the hut B at (400, 300). (The person who pulls walks slowly compared with the wind. So we leave out that the push depends a little on their own speed.)

{% include figure.html name="wd-lake" caption="The lake from above. The arrows show the push of the wind, weak at the shore below and strong at the far side. Three ways lead from the village A to the hut B." %}

How much does the wind help on the straight way from A to B? Cut the way into four equal pieces. Each of them is the arrow (100, 75). On each piece the wind changes only a little, so take its value in the middle:

| middle at y = | push (N) | step (m) | work (J) |
| --- | --- | --- | --- |
| 37.5 | (17.5, 0) | (100, 75) | 1,750 |
| 112.5 | (32.5, 0) | (100, 75) | 3,250 |
| 187.5 | (47.5, 0) | (100, 75) | 4,750 |
| 262.5 | (62.5, 0) | (100, 75) | 6,250 |

The sum is 16,000 joules. The more pieces you take, the less it matters where in a piece you look. The number to which all these sums settle is the **line integral** of the field along the path C:

$$\int_C \mathbf F\cdot d\mathbf r$$

Read it as it stands: *add up, along C, push times small step.* The d**r** is the small step, an arrow (dx, dy). If you multiply out the dot product, you get the second way to write it. You will meet it just as often:

$$\int_C P\,dx + Q\,dy$$

Now take the other two ways. Along the southern shore the push is 10 newtons, for 400 metres: 4,000 joules. Then the way turns north, across the wind, and there the wind gives nothing. Total: **4,000**. The other way goes north first. That costs and brings nothing. Then it goes east along the far side, where the wind pushes with 10 + 0.2 · 300 = 70 newtons, for 400 metres: **28,000** joules.

Three ways between the same two places, and three answers: 4,000, 16,000, 28,000.

### Step 3: A clock turns the path into an ordinary integral

For a bent path, four pieces by hand are not enough. Let somebody walk along it with a clock. At the time t they are at **r**(t) = (x(t), y(t)). In a short time dt they make the step $$d\mathbf r = \mathbf r'(t)\,dt$$. So everything becomes a function of t:

$$\int_C \mathbf F\cdot d\mathbf r = \int_a^b \mathbf F\big(\mathbf r(t)\big)\cdot\mathbf r'(t)\,dt$$

This is a recipe with four moves:

1. **Describe the path** with a clock: x(t) and y(t), and from when to when.
2. **Put the path into the field.** The field asks "where?", and the clock answers.
3. **Differentiate the path** and take the dot product.
4. **Integrate** over the time. That is an integral of Stage 10.

Take a bent way over the lake: x = 400t, y = 300t², for t from 0 to 1. It leaves the village along the shore and turns north later. The field along it is (10 + 60t², 0). The speed is (400, 600t). The dot product is 400(10 + 60t²), and

$$\begin{aligned} \int_0^1 \left(4000 + 24000\,t^2\right)dt &= 4000 + 8000 \\[4pt] &= 12{,}000 \end{aligned}$$

{% include figure.html name="wd-pieces" caption="The bent way over the lake, cut into short straight steps. Each step gets the arrow of the field in its middle. The sum of push times step comes near the line integral, and the shorter the steps, the nearer." %}

What if the person walks slowly at first and hurries later? Try x = 400s², y = 300s⁴. That is the same path with another clock. Now the speed is (800s, 1200s³), and the dot product is 800s(10 + 60s⁴). Its integral is 4,000 + 8,000 again. *A line integral belongs to the path and not to the walker.* Only the direction matters: walk the path backwards, and each step changes its sign, and so does the sum.

### Step 4: Two different sums along a path

The snow does something else. It does not push to the east or to the north. It holds the sledge back, *whichever way it goes*. So the friction is not a field of arrows at all, because its arrow depends on the direction in which you move. But there is a price for each metre: 400 newtons on the runners, a twentieth of that is 20 newtons, so 20 joules a metre. For such things one adds up

$$\int_C f\,ds,\qquad ds = \left\lvert\mathbf r'(t)\right\rvert dt$$

Here ds is the *length* of the small step, and f is what one metre costs at this place. On the lake f = 20 everywhere. The straight way is 500 metres long and costs 10,000 joules, and each way round the corner costs 14,000.

| | ∫ **F** · d**r** | ∫ f ds |
| --- | --- | --- |
| adds up | the part along the way | the price per metre |
| way back | the sign changes | the same again |
| for | wind, weight, electric force | friction, length, paint, snow |

Before you calculate, ask which of the two you need. *If you go back, do you get back what you have paid?* For a hill, yes. For friction, never.

### Step 5: If there is a height, only the two ends count

Back to the hut on the hill, and to the main idea. Why does the weight not care about the way?

Every step up costs 400 newtons times *the height gained in this step*. Add up all the steps. The sum of all gains is the total gain, 150 metres, whether you make it in 600 metres or in 2,400, with or without detours. If the way goes down for a while, you get something back and pay it again later. So the weight costs 400 · 150 = 60,000 joules on both ways.

The same argument works for every field that has a height behind it. In lesson 16.1 a gradient field was the gradient of some height V, and V was called its **potential**. By lesson 13.3 a small step d**r** changes the height by $$\nabla V\cdot d\mathbf r$$. So for such a field the sum of push times step is a sum of small changes of V. And small changes add up to the whole change:

$$\int_C \nabla V\cdot d\mathbf r = V(\text{end}) - V(\text{start})$$

{% include figure.html name="wd-stairs" caption="Contour lines of a height, and two paths from A to B. Each path crosses the lines from 10 to 40. Whatever goes up and down in between cancels. Both sums are 30." %}

This is the fundamental theorem of calculus once more. On a straight road it said: the sum of all small changes is the whole change. Now the road may have bends.

Try it with V = xy. Its gradient is the field (y, x). From (0, 0) to (2, 3) every way must give 2 · 3 − 0 = 6. Along the axis to (2, 0) the field is (0, x), across the way, so that is 0. Then up the line x = 2 the field is (y, 2), and its part along the way is 2, for 3 metres: 6. ✓

Three sentences now say the same thing, and it is worth knowing them together:

- The field has a height.
- The total depends only on the two ends, and not on the way.
- Every round trip gives exactly zero.

The first gives the second, as you just saw. The second gives the third: on a round trip start and end are the same place. The third gives the second: go there one way and back the other, and the two totals cancel. That the second gives the first is proved below.

A field of this kind is called a **conservative field**. For forces one uses the height with the opposite sign, U = −V, and calls it the **potential energy**. Then the force pushes *down*hill, and the work that it does is the energy that it loses. The 60,000 joules of the weight are not lost. They are stored in the wood at the hut.

The wind on the lake has no height. Three ways gave three totals. So a round trip can bring a profit: go out along the far side, with 28,000, and come back along the shore against the weak wind, with −4,000. That makes a gain of 24,000 joules. Runa's dream is possible on this lake, as far as the wind goes. It is no miracle. The wind pays. But the snow wants its share too. The round is 1,400 metres long and costs 28,000 joules, so with this sledge it ends 4,000 below zero. A larger round can win: on 500 by 400 metres the wind brings 40,000, and the snow takes 36,000. Step 6 shows why size helps. The wind pays by the area, and the snow charges by the metre.

### Step 6: A test at each place

You cannot walk all round trips. You need a test that looks at the formula. The idea is to walk round a *very small* box.

{% include figure.html name="wd-loop" caption="A small box with the sides h and k. On the lower side the field is P, on the upper side it is a little different, and one walks back. The same holds for the right and the left side. What is left over is the difference." %}

Let the box have its lower left corner at (x, y), the width h and the height k. Walk round it against the clock.

- The lower side brings P · h. The upper side is walked backwards, and there P is larger by $$P_y\,k$$. So these two together leave $$-P_y\,k\,h$$.
- The right side brings Q · k, with a Q that is larger by $$Q_x\,h$$ than on the left side, and the left side is walked backwards. These two leave $$+Q_x\,h\,k$$.

The whole round gives

$$\left(\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}\right)\cdot hk$$

So the bracket is *the profit of a small round trip, per area*. If there is a height, no round trip has a profit, and the bracket must be zero at each place:

$$\frac{\partial Q}{\partial x} = \frac{\partial P}{\partial y}$$

You have met this test in lesson 13.2, Problem 12, from another side. If P = Vₓ and Q = $$V_{y}$$, then both sides are the mixed derivative $$V_{xy}$$, and the order does not matter. There it was a rule for functions. Now you see what it means: it is the round trip round a tiny box.

On the lake Q = 0 and P = 10 + 0.2y. The bracket is −0.2, everywhere. So no height. It even tells the size of the profit. The big round trip has an area of 400 · 300 = 120,000 square metres. Against the clock it brings −0.2 · 120,000 = −24,000, and with the clock +24,000. That is exactly the number from Step 5. It is no accident, and lesson 16.5 makes a theorem of it.

In space there are three parts (P, Q, R) and three directions in which a small box can stand. So there are three comparisons:

$$Q_x = P_y,\qquad R_y = Q_z,\qquad P_z = R_x$$

### Step 7: Build the height

A test only says "possible". Then one wants the height. Take **F** = (2x + y, x + 3y²). The test: Qₓ = 1 and $$P_{y}$$ = 1. ✓

**By undoing.** V must have Vₓ = 2x + y. Undo the derivative, with y as a constant: V = x² + xy + g(y). The "constant" may contain y. Now $$V_{y}$$ = x + g′(y) must be x + 3y². So g = y³, and

$$V = x^2 + xy + y^3$$

**By walking.** Define V(x, y) as the total on the way from (0, 0): first along the axis to (x, 0), then straight up. The first part is $$\int_0^x 2s\,ds = x^2$$. The second is $$\int_0^y (x + 3t^2)\,dt = xy + y^3$$. The same height.

The second method is the one that works in practice, where nobody gives you a formula. It says: *a height is a table of totals.* Choose a place with height 0, walk to all the others, and write down what you got. If the field is conservative, it does not matter how you walked.

A constant may be added to V without any change of the field. Only differences of height count. That is why one has to say "above sea level", and why an electrician always measures *between* two points.

### Step 8: The hole in the middle

Now the trap, and it is a famous one. Take the wheel of lesson 16.1 with the strength 1/r:

$$\mathbf W(x, y) = \left(\frac{-y}{x^2 + y^2},\ \frac{x}{x^2 + y^2}\right)$$

Do the test with the quotient rule. Both sides come out as

$$Q_x = P_y = \frac{y^2 - x^2}{(x^2 + y^2)^2}$$

They are equal, at each place where the field exists. So no small round trip has a profit. Now go once round the circle of radius 1. The field has the strength 1 there and always points along the way. The way is 2π long. The total is **2π**, and not zero.

How can that be? Ask for the height. On this field you gain exactly as much as your *angle* grows, seen from the middle. For a step straight out lies across the arrows and brings nothing. A step round the middle by the small angle dφ is r dφ long, and the push along it is 1/r, so it brings 1/r · r dφ = dφ. So the angle is the height. Go once round, and the angle is larger by 2π, although you are at the same place. It is like the ramp in a car park: at every point it looks like an ordinary slope, and after one turn you are one floor higher.

{% include figure.html name="wd-ramp" caption="Left: the height behind the field is the angle. It rises all the way round, and at the end of a round the numbers do not fit together. Right: the ramp of a car park does the same. Each piece of it is an ordinary slope." %}

The field is not defined in the middle. There is a hole. A small round trip beside the hole gives zero. A round trip *about* the hole cannot be cut into small boxes, because one of these boxes would have the hole in it.

So the full rule has two parts:

> If the test holds at each place **and** the region has no hole, then there is a height. "No hole" means: every loop in the region can be pulled together to a point without leaving the region.

If there is a hole, the test alone decides nothing. Then walk *once round the hole*. If that total is zero, there is a height. If it is not, there is none, and every further round adds the same amount again. With several holes, ask each of them.

In space a hole must be a line without ends: one that runs on for ever, or one that closes to a ring, as each circuit does. Past a single missing point, or past a piece of line with two ends, a loop can always slip. Round a wire it cannot. Remember the wire. You will need it in Example 3.

{% include viz.html type="function-plot" family="towpath" caption="A path from A to B in three different fields. Bend it and watch the total." %}

*Try it:* start with field 1, the lake, and change the bend. The total changes with every bend. Then take field 2, which has a height. Bend the path as you like: the sum on the way goes up and down, but at B it is always the same. Now take field 3, the wheel with the hole. The total does not change while you bend, until the path jumps over the hole. Then it is suddenly different, by 6.28.

## Where the formula comes from

**The clock does not matter.** Let t = g(s) be another clock for the same path, with the same direction. The chain rule gives the speed by the new clock as $$\mathbf r'(g(s))\,g'(s)$$. So the new integral is

$$\int \mathbf F\big(\mathbf r(g(s))\big)\cdot\mathbf r'(g(s))\;g'(s)\,ds$$

and with t = g(s), dt = g′(s) ds that is the old one. It is the substitution rule of lesson 10.5, and nothing else.

**With a height only the ends count.** Follow the height along the walk: V(**r**(t)) is an ordinary function of t. By the chain rule of lesson 13.4 its derivative is $$\nabla V\cdot\mathbf r'(t)$$. So the line integral is the integral of a derivative:

$$\int_a^b \frac{d}{dt}V\big(\mathbf r(t)\big)\,dt = V\big(\mathbf r(b)\big) - V\big(\mathbf r(a)\big)$$

**If the way never matters, there is a height.** Choose a starting place S. Define V(x, y) as the total from S to (x, y), on any way you like. This makes sense only because the way does not matter. Now go a small step h further to the east, on a straight line. V grows by $$\int_x^{x+h} P(s, y)\,ds$$, and that is nearly P(x, y) · h. Divide by h and let h shrink: Vₓ = P. With a small step to the north you get $$V_{y}$$ = Q in the same way. So the field is the gradient of V.

**The test is enough in a box.** Suppose that Qₓ = $$P_{y}$$ everywhere in a rectangle, and let (0, 0) be in it. Define V by one special way: first up the y-axis, then across.

$$V(x, y) = \int_0^y Q(0, t)\,dt + \int_0^x P(s, y)\,ds$$

Then Vₓ = P is clear. For $$V_{y}$$ take the derivative under the integral sign, as in lesson 10.14:

$$V_y = Q(0, y) + \int_0^x P_y(s, y)\,ds$$

Here the test comes in. Replace $$P_{y}$$ by Qₓ. The integral of Qₓ from 0 to x is Q(x, y) − Q(0, y). So $$V_{y}$$ = Q(x, y). ✓ Look where the box was used: the way up and across must stay in the region, for each (x, y). With a hole in the region, some of these ways run into it.

**Why this sum is called work.** Let a force **F** push a body of the mass m, and nothing else. Then by Newton **F** = m**v**′, and the small step is **v** dt. So

$$\begin{aligned} \int_C \mathbf F\cdot d\mathbf r &= \int m\,\mathbf v'\cdot\mathbf v\,dt \\[4pt] &= \int\frac{d}{dt}\left(\tfrac12 m\,\mathbf v\cdot\mathbf v\right)dt \end{aligned}$$

*The work is the change of ½mv².* If the force also has a height, with **F** = −∇U, then the same work is the loss of U. So ½mv² + U stays the same. That is the law of energy, and it has two conditions that you can now name: only forces with a height, and a height that does not change with time.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Push times small step, added up along the way: put the path into the field, multiply by the speed, integrate. If the field is the slope of a height, the steps are steps of a stair, and the sum is top minus bottom. To test for a height, walk round a tiny box: right minus left side gives Qₓ, top minus bottom gives $$P_{y}$$, and they must cancel. Then look for holes. If there is one, walk once round it.
</div>

And the hut? The weight costs 60,000 joules on both ways. For the snow there is a small surprise. On a slope the sledge presses down with less than its weight, 400 times the cosine of the slope angle. The way is longer than on the map, by 1 over the same cosine. The two cancel. So the snow costs 20 joules for each metre *on the map*: 12,000 for Runa and 48,000 for Ivo. Together that is 72,000 and 108,000. Ivo has worked half as much again. Runa pulled with 116 newtons, more than twice as hard as Ivo with 45. Both are right about what they felt, and only one of them is right about the work.

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: An engine on a cup of tea

There is a toy that stands on a cup of hot tea and turns a small wheel until the tea is cold. A bit of air is locked up in it, under a piston. The air is moved to the hot side below and then to the cold side above, again and again. When it is hot it pushes the piston out, and when it is cold the wheel pushes the piston in again.

The air takes up 100 cubic centimetres when the piston is in and 110 when it is out. In the room, at 20 degrees Celsius, it has the ordinary pressure of 100,000 newtons per square metre at 100 cubic centimetres. The tea has 80 degrees. One round has four parts:

1. The air is hot and pushes the piston from 100 to 110.
2. The piston stands still, and the air cools down.
3. The air is cold, and the wheel pushes the piston back to 100.
4. The piston stands still, and the air gets hot.

**Asked.** How much work does the engine do in one round? And why can it do any at all, although at the end of each round everything is as it was at the start?

**Plan.** Nothing here moves over a map. But the state of the air is a pair of numbers, volume and pressure. So it is a point in a plane, and one round is a closed path in this plane. If the volume grows by dV under the pressure p, the air does the work p dV. (Force times way: pressure times area of the piston, times the small step.) So the work is a line integral of the field (p, 0) in the plane with the axes V and p.

**Work.** *The paths.* As long as the temperature stays the same, pressure times volume stays the same. In the cold: 100,000 newtons per square metre times 0.0001 cubic metres is 10 joules, so p = 10/V. In the heat this product is larger in the ratio of the absolute temperatures, 353 to 293 (degrees above absolute zero). So p = 12.05/V.

*Part 1*, hot, with V as the clock:

$$\int_{100}^{110} \frac{12.05}{V}\,dV = 12.05\,\ln 1.1 = 1.148\ \text{J}$$

(The units of V cancel in the quotient 110/100, so cubic centimetres will do.)

*Parts 2 and 4.* V does not change. dV = 0, and the field (p, 0) stands across the way. No work.

*Part 3*, cold, from 110 back to 100: $$10\,\ln\tfrac{100}{110} = -0.953$$ J. The wheel has to give this back.

*The round:* 1.148 − 0.953 = **0.195 joules**.

{% include figure.html name="wd-engine" caption="The round of the engine in the plane of volume and pressure. The upper line is the hot air, the lower one the cold air. The work of one round is the area that the path encloses." %}

*Why is it not zero?* Do the test. In the plane of V and p the field is P = p, Q = 0. Then ∂Q/∂V − ∂P/∂p = 0 − 1 = −1, at each place. There is no height. The profit of a round trip against the clock is −1 per area, and this path goes *with* the clock. So the work is the area inside it.

**Close.** Work is not something that a gas *has*. If there were a height, a "work content" of the air for each volume and each pressure, then every round would give zero, and no engine could run. All heat engines in the world live on the fact that this field fails the test. *Check:* the loop is 10 cubic centimetres wide and between 18,600 and 20,500 newtons per square metre high. That is roughly 0.00001 · 19,500 = 0.195 joules. ✓ At four rounds a second it makes 0.8 watts. The toy gives far less, because its air is never quite as hot as the tea nor quite as cold as the room, and because the bearings take their share.

### Example 2: Your move. The hill from its slopes

A sensor on a ski measures the slope of the ground at each place, to the east and to the north. It does not measure any height. For a snowfield 100 metres wide and 50 metres deep, somebody has fitted two formulas to the readings, in metres of rise per metre:

$$\begin{aligned} P &= 0.3 - 0.002x + 0.001y \\[4pt] Q &= 0.001x - 0.0015y \end{aligned}$$

The south-west corner (0, 0) is to have the height 0. Do each part yourself before you open it.

- (a) Can P and Q be the slopes of one hill?
- (b) Find the height z(x, y).
- (c) How high is the north-east corner (100, 50)? Work it out a second time, by a walk along two sides of the field.
- (d) A second sensor is worn out. For Q it gives the same, but for P it gives 0.3 − 0.002x + 0.0014y. You use it on a walk once round the whole field, against the clock. What do you find?
- (e) A third sensor reads 0.01 too much for P, everywhere. Does a walk round the field show it? What does it do to the height of the corner?

<details class="check" markdown="1">
<summary>Part (a): can it be a hill?</summary>

∂P/∂y = 0.001 and ∂Q/∂x = 0.001. They are equal everywhere, and the field is a rectangle without a hole. So there is a height.

**Answer:** yes.

</details>

<details class="check" markdown="1">
<summary>Part (b): the height</summary>

Undo ∂/∂x, with y as a constant: z = 0.3x − 0.001x² + 0.001xy + g(y). The derivative with respect to y is 0.001x + g′(y), and it must be Q = 0.001x − 0.0015y. So g′ = −0.0015y and g = −0.00075y². The constant is 0, because the corner has the height 0.

**Answer:** z = 0.3x − 0.001x² + 0.001xy − 0.00075y².

</details>

<details class="check" markdown="1">
<summary>Part (c): the far corner, twice</summary>

By the formula: 30 − 10 + 5 − 1.875 = 23.125 metres.

By a walk, first north and then east. North, along x = 0: Q = −0.0015y, and

$$\int_0^{50} -0.0015\,y\,dy = -1.875$$

East, along y = 50: P = 0.35 − 0.002x, and

$$\int_0^{100} (0.35 - 0.002x)\,dx = 35 - 10 = 25$$

Together 23.125. ✓

**Answer:** 23.125 metres.

</details>

<details class="check" markdown="1">
<summary>Part (d): the worn sensor</summary>

You need not walk. The profit per area is Qₓ − $$P_{y}$$ = 0.001 − 0.0014 = −0.0004, the same at each place. The field has 5,000 square metres. So the round brings −0.0004 · 5000 = −2 metres.

After one round you are two metres lower than when you started, *on the same spot*. No hill does that. So you know that a sensor is wrong, without any map to compare with.

**Answer:** the sum is −2 metres and should be 0, so the readings are wrong.

</details>

<details class="check" markdown="1">
<summary>Part (e): the error that no loop finds</summary>

The error is the constant field (0.01, 0). It passes the test. It has a height of its own, 0.01x. So each round trip still gives 0, and nothing looks wrong. But the corner comes out 0.01 · 100 = 1 metre too high.

**Answer:** no loop shows it, and the corner is 1 metre too high.

</details>

**Close.** To rebuild a surface from its slopes is a daily job. A camera can get the slopes of a face from its shading. A telescope measures the slopes of the light wave that comes through the restless air, and bends its mirror to match. In both cases the loops are a test that needs no second instrument. But they find only those errors that *are not themselves the slopes of some hill*. A sensor that is tilted all the time makes a tilted world, and that world fits together perfectly.

### Example 3: Off the usual path. The clamp that cannot work

An electrician wants to know whether a heater takes any current. They do not cut the wire. They take a clamp meter: its iron jaw opens, closes round the wire like a ring, and a number appears. For a heater of 1,000 watts at 230 volts it shows 4.35 amperes.

Now a physics student comes by and says: "This cannot work."

**Asked.** What does the jaw add up? Why does it show the current? And what does it show if one puts it round the whole cord?

**The wrong turn.** "Round a long straight wire the magnetic field runs in circles," says the student. "Its strength is k/r. As a field that is

$$\mathbf B = k\cdot\frac{(-y,\ x)}{x^2+y^2}$$

The jaw adds up this field along its ring. That is a line integral round a loop. But look, I do the test: Qₓ and $$P_{y}$$ are equal, everywhere in the iron. So there is a height, and every round trip gives zero. This meter should always show 0."

**What went wrong.** The test is right. The conclusion is not. The field has a hole, the wire itself, and the jaw goes round it. For such a loop the test at each place of the jaw says nothing.

**How to notice.** Before you say "so it has a height", ask two questions. *Where does the formula break down?* Here at r = 0. *Can my loop be pulled together to a point without crossing that place?* Here it cannot. The wire is in the way.

**The right way.** Walk once round. On a circle with the radius r the field is k/r and points along the way, and the way is 2πr. The product is 2πk. *The r has dropped out.* On any other loop round the wire, each step brings k times the small change of the angle, as in Step 8. The sum is k times the whole angle, 2πk again.

In the mixed practice of Stage 11 you were told that such a ring adds up all the currents that run through it. This is the reason. And it is what makes the tool so good. The number does not depend on how large the jaw is, whether it is round or square, or whether the wire is in the middle or touches the iron. It depends only on k, and k is proportional to the current. (Measured in tesla and metres, 2πk is the current times 0.000001257. This is a law of nature, and you will meet it in lesson 16.7. The number is for a ring in air. Iron makes the field inside it many thousand times stronger, and that is why the jaw is made of it. But this multiplies the whole sum by one fixed number, so nothing in the argument changes.)

And a wire that passes *outside* the jaw? Seen from this wire, you walk along the jaw first one way round and then back. The angle comes back to where it was. The sum is 0. So the lamp cable next to it does not disturb the reading at all.

Now the cord. It contains two wires. In one the current flows to the heater, in the other it flows back. If the jaw closes round both, the sums are 2πk and −2πk. The meter shows **0.0**, while the heater glows.

{% include figure.html name="wd-clamp" caption="Three positions of the jaw. Round one wire it shows the current. A wire outside adds nothing. Round the whole cord, there and back, it shows 0." %}

**Close.** The zero on the whole cord is dangerous. It is the reading of a dead cord, and somebody who trusts it may cut into a live one. *A round trip that gives zero does not show that there is no field.* It shows that the holes inside add up to zero. The safety switch in a house uses this on purpose. It has just such a ring round both wires. As long as all the current comes back, the ring sees 0. If some of it takes another way, through a person into the ground, the ring sees the difference and cuts everything off. *Check:* lead one wire through the jaw twice, and the meter shows 8.7 amperes. That is the trick for a current that is too small to read.

## What people get wrong

**1. They multiply the size of the push by the length of the way.** Then the wind helps even if it blows from the side. *How to notice:* your answer cannot come out negative. A real line integral can.

**2. They put the path into the field and forget the speed.** From x = 400t, y = 300t² they write ∫(10 + 60t²) dt = 30. *How to notice:* the units. Newtons integrated over a number are newtons, and work needs metres. The metres are in **r**′(t).

**3. They lose the sign of the way back.** On a loop one side is walked from right to left. There dx is negative. If you use x as the clock, the integral must run from the larger number to the smaller one. *How to notice:* a constant field must give 0 on every loop. Try your loop with it.

**4. They pass the test and stop thinking.** No profit on small loops does not mean no profit on large ones. *How to notice:* look for places where the formula divides by zero, and ask whether a loop can go round them.

**5. They take one lucky zero for a proof.** One loop with the sum 0 shows nothing. On the lake a loop in the form of an 8, with two equal halves, gives 0 too. *How to notice:* ask what would happen with half the loop.

**6. They look for the height behind the friction.** Friction is no field, because its arrow depends on where you are going. *How to notice:* ask for the arrow at a place where nothing moves. If nobody can tell you, there is no field.

**7. They mix up the two signs.** In mathematics **F** = ∇V, and one climbs along the arrows. For forces **F** = −∇U, and one rolls down along them. *How to notice:* a stone falls. If your potential energy is larger at the bottom, turn the sign.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** A ferry crosses a river. The current pushes on it with the same force everywhere: (60, 0) newtons, down the river. The ferry goes in two straight pieces, from (0, 0) to (20, 80) and from there to (−10, 120), all in metres.

- (a) How much work does the current do on each piece, and in all?
- (b) Show that for a constant field only the arrow from start to end counts.
- (c) A wind comes up and pushes with (0, −25) as well. What do both together do on the whole way? And on the way there and back?
- (d) Cyclists know that a ride out and back in a steady wind takes longer than on a day without wind. Does that contradict (c)?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) First piece: (60, 0)·(20, 80) = 1,200 joules. Second piece: the step is (−30, 40), so (60, 0)·(−30, 40) = −1,800. In all −600.

(b) Each piece gives **F** · d**r** with the same **F**. Take it out of the sum: **F** · (sum of all steps). The sum of all steps is the arrow from start to end. So a constant field has a height: P x + Q y.

(c) The whole step is (−10, 120), the force is (60, −25). That is −600 − 3,000 = −3,600 joules. There and back: 0.

(d) No, for two reasons. First, (c) counts joules, and the cyclist counts minutes. Over a hill and back the weight gives back every joule, and still one loses time, because the slow half lasts longer than the fast half. Second, in (c) the push is the same, whichever way one goes. For a cyclist it is not. The air resistance depends on the speed *against the air*, and more than in proportion. At 8 metres a second in a wind of 4 it goes from 8² = 64 up to 12² = 144 against the wind, and down to 4² = 16 with it: 80 more on one way, only 48 less on the other. A push that depends on your own movement is not a field, and the rule does not speak about it.

**Check.** (b) with the ferry: (60, 0)·(−10, 120) = −600, as in (a).

**Answer:** (a) 1,200 and −1,800, in all −600 J. (b) The constant arrow can be taken out of the sum. (c) −3,600 J, and 0 there and back. (d) No: (c) is about joules and not about minutes, and the air resistance depends on one's own movement and is not a field.

</details>

**2.** The field is F(x, y) = (xy, x²). Go from (0, 0) to (1, 1)

- (a) on the straight line,
- (b) on the parabola y = x²,
- (c) first along the x-axis, then up,
- (d) first up, then across.
- (e) Do the test. Then put *one number* in front of xy so that all four ways give the same, and say what they give.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) x = y = t. The field is (t², t²), the speed (1, 1): ∫2t² dt = 2/3.

(b) x = t, y = t². The field is (t³, t²), the speed (1, 2t): ∫(t³ + 2t³) dt = 3/4.

(c) On the axis y = 0, so P = 0. Up the line x = 1: Q = 1, for the length 1. Total 1.

(d) Up the axis x = 0: Q = 0. Across the line y = 1: P = x, total ½.

(e) Qₓ = 2x and $$P_{y}$$ = x. Not equal. With (2xy, x²) both are 2x. The height is x²y, and each way gives 1.

**Check.** The profit per area is 2x − x = x. The round trip (c) and back by (d) is 1 − ½ = ½. And the integral of x over the square is ½. ✓

**Answer:** (a) 2/3. (b) 3/4. (c) 1. (d) 1/2. (e) Qₓ = 2x, $$P_{y}$$ = x. With (2xy, x²) all give 1.

</details>

**3.** Which of these fields have a height? Find it where there is one.

- (a) (2x + 3, 4y − 1)
- (b) (y², 2xy + 1)
- (c) (y², x²)
- (d) (x/r², y/r²), with r² = x² + y²
- (e) in space: (yz, xz, xy + 2z)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) P has no y and Q has no x. So both sides of the test are 0. V = x² + 3x + 2y² − y.

(b) Qₓ = 2y = $$P_{y}$$. V = xy² + y.

(c) Qₓ = 2x and $$P_{y}$$ = 2y. They are equal only on the line x = y. A test that holds on a line only is not passed. No height.

(d) Both sides are −2xy/r⁴. There is a hole at the origin, so the test is not enough. But try: the arrow points straight out with the strength 1/r. What grows by 1/r for each metre outwards? The logarithm. V = ln r. *A hole need not do any harm.* On a circle round it this field stands across the way, so the total is 0.

(e) Three comparisons: Qₓ = z = $$P_{y}$$, $$R_{y}$$ = x = $$Q_{z}$$, $$P_{z}$$ = y = Rₓ. V = xyz + z².

**Check.** (d): Vₓ = (1/r)·(x/r) = x/r². ✓

**Answer:** (a) x² + 3x + 2y² − y. (b) xy² + y. (c) None. (d) ln r. (e) xyz + z².

</details>

**4.** The field is F(x, y) = (−y, x). The path is a quarter of a circle, from (2, 0) to (0, 2).

- (a) Take the clock x = 2 cos t, y = 2 sin t and find the total.
- (b) Take x = 2 cos(πs²/2), y = 2 sin(πs²/2) for s from 0 to 1. Do you have to calculate?
- (c) Walk it backwards. What are ∫ **F** · d**r** and ∫ 1 ds now?
- (d) Take the straight line from (2, 0) to (0, 2) instead. Why is the total smaller?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) t runs from 0 to π/2. The field is (−2 sin t, 2 cos t), and the speed is the same arrow. The dot product is 4. Total 4 · π/2 = 2π.

(b) No. It is the same path in the same direction with another clock: 2π.

(c) −2π, because each step has turned round. The length is π, as before. It has no direction.

(d) x = 2 − 2t, y = 2t. The field is (−2t, 2 − 2t), the speed (−2, 2). The dot product is 4t + 4 − 4t = 4, for the time 1: total 4. It is smaller because this field has a profit of Qₓ − $$P_{y}$$ = 2 per area. Between the arc and the line lies a piece of the disc with the area π − 2, and 2(π − 2) = 2π − 4. ✓

**Check.** The field has the strength 2 on the arc and points along it. The arc is π long. 2 · π. ✓

**Answer:** (a) 2π. (b) 2π, without a calculation. (c) −2π and π. (d) 4, less by twice the area in between.

</details>

**5.** Two drawings. On the left you see the contour lines of a height V, and the field is its gradient. On the right the field is (y, 0), and there are three loops with arrows.

{% include figure.html name="wd-map" caption="Left: contour lines from 0 to 50, and three paths from A to B. Right: layers that slide over each other, faster further up, and three loops." %}

- (a) What is the total from A to B on each of the three paths?
- (b) On which path does the total fall below 0 on the way? How low? On which does it rise above its last value, and how high?
- (c) On the right: which loop has a positive total, which a negative, which zero?
- (d) The large loop is twice as wide and twice as high as a small one. How do the totals compare?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A lies on the line 10, B on the line 40. So 30 on each of them.

(b) The upper path first goes back to the line 0. There the total is −10. The lower path goes on to the line 50 and comes back. There the total is 40, and at the end it is 30.

(c) The field is stronger above. A loop that goes *with* the arrows on its upper side and against them on its lower side wins: that is loop 1, which runs with the clock. Loop 2 runs against the clock and loses. Loop 3 is an 8. One half runs with the clock, the other against it, both of the same size: 0.

(d) The profit per area is Qₓ − $$P_{y}$$ = −1 everywhere, for loops against the clock. So the total is minus the area, or plus the area with the clock. Twice as wide and twice as high is four times the area: loop 2 loses four times as much as loop 1 wins.

**Check.** For a box of width w and height h with its lower side at y₀: above (y₀ + h)w, below −y₀w. Sum hw, and y₀ has dropped out.

**Answer:** (a) 30 each. (b) The upper path falls to −10, the lower one rises to 40. (c) 1 positive, 2 negative, 3 zero. (d) Four times as large.

</details>

### In the wild

**6.** Before a bridge is built, a surveyor wants to know the heights of five marks A to E. With a level and a staff one can only measure *differences*, from one mark to the next. They go once round:

| leg | difference (m) | length (km) |
| --- | --- | --- |
| A to B | +4.218 | 1.0 |
| B to C | −1.536 | 1.5 |
| C to D | +2.907 | 0.5 |
| D to E | −6.131 | 2.0 |
| E to A | +0.554 | 1.0 |

- (a) What should the sum be, and what is it? For ordinary work a misfit of up to 8 mm times the square root of the length in kilometres is allowed. Is this good enough?
- (b) Spread the misfit over the legs in proportion to their lengths. A is 100.000 metres high. How high is C?
- (c) On another day the sum of the same loop is +105 mm. Somebody has read the staff wrong by 10 centimetres, but where? They measure one more line, straight from A to C, and get +2.675. On that day A to B was +4.216, B to C −1.540, C to D +3.009, D to E −6.133, E to A +0.553. In which part is the mistake?
- (d) Name an error that no loop can ever find.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Differences from place to place, and a round trip. The heights exist, whatever the instrument says. So the sum must be 0, and what is left is pure error.

(a) 4.218 − 1.536 + 2.907 − 6.131 + 0.554 = +0.012. The misfit is 12 mm on 6 kilometres. Allowed are 8√6 = 19.6 mm. Good enough.

(b) 12 mm on 6 km are 2 mm for each kilometre. Take off 2, 3, 1, 4 and 2 mm. Then A to B is 4.216 and B to C is −1.539. C is 100 + 4.216 − 1.539 = 102.677 metres high.

(c) The new line cuts the loop into two. A, B, C and back to A: 4.216 − 1.540 − 2.675 = +0.001. That is fine. A, C, D, E, A: 2.675 + 3.009 − 6.133 + 0.553 = +0.104. So the mistake is in one of the legs C to D, D to E, E to A. The first loop is cleared.

{% include figure.html name="wd-marks" caption="The new line cuts the loop into two. Each part has its own misfit, and together they make the 105 mm of the whole." %}

(d) A staff whose marks are all too far apart, by one part in a thousand, say. It makes all differences too small in the same proportion. The sum of 0 is still 0. The measured hill is a real hill, only a little flatter than the true one. (Compare part (e) of Example 2.)

**Check.** (c): 0.001 + 0.104 = 0.105. The two small loops add up to the large one, because the line A to C is walked once in each direction.

**Answer:** (a) 0, and it is +12 mm. Allowed are 19.6 mm, so yes. (b) 102.677 m. (c) In C to D, D to E or E to A. (d) A staff with a wrong scale.

</details>

**7.** The cable from an aerial to a television has a thin wire in the middle and a tube of metal round it. Between them the electric field points straight out from the wire, and its strength is c/r, where r is the distance from the axis. The *voltage* between two places is the line integral of the electric field. The wire has the radius 0.5 mm, and the tube has the radius 3 mm.

- (a) Find the voltage between wire and tube. Which way did you take, and why may you?
- (b) A cable of this kind is used for 2,000 volts. How strong is the field at the surface of the wire, in volts per metre?
- (c) Air stands about 3 million volts per metre before a spark jumps. The seller says: "If you need more, take a thinner wire, then there is more room." Is that good advice?
- (d) Which radius of the wire is best for this tube?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A field straight out with the strength 1/r, as in Problem 3(d). It has the height c ln r.

(a) Straight out along a radius: $$\int_a^b \frac cr\,dr = c\ln\frac ba$$. With b/a = 6 it is 1.792c. The way does not matter, because the field has a height. A way that winds round the wire on its way out gives the same.

(b) c = 2000/1.792 = 1,116 volts. At r = 0.0005 m the field is 1,116/0.0005 = 2.23 million volts per metre. It holds, but without much to spare.

(c) At the wire the field is $$E = \dfrac{V}{a\,\ln(b/a)}$$. For a thinner wire the logarithm grows slowly, and a falls quickly. With a = 0.1 mm: 2000/(0.0001 · 3.401) = 5.9 million. A spark. *Bad advice.*

(d) Make a ln(b/a) as large as possible. The derivative with respect to a is ln(b/a) − 1. It is 0 for b/a = e, so a = 3/2.718 = 1.10 mm. Then the field at the wire is 2000/0.0011036 = 1.81 million volts per metre.

**Check.** For a thicker wire still, 2 mm: 2000/(0.002 · 0.405) = 2.47 million, worse again. ✓

**Answer:** (a) c ln 6 = 1.792c, along any way. (b) 2.23 million V/m. (c) No, the field at a thinner wire is stronger. (d) 1.10 mm.

</details>

**8.** An inventor shows a machine without a motor. A steel ball of 20 grams lies still at the foot of a small ramp. Magnets along the ramp pull it up. At the top it falls through a hole, and it leaves the machine on the table with 0.25 metres a second. "Now you see it," says the inventor. "It started from rest, and it has come out with speed, at the same level. I only have to lead it back to the start with a bent rail, and it will run for ever."

- (a) How much energy has the ball got, and from where, if start and end are at the same level?
- (b) The magnets do not move. What does the round trip bring?
- (c) What will happen on the bent rail? Give a number.
- (d) The inventor adds stronger magnets, and later a lower exit. Does one of them help?
- (e) A real electric motor does run for ever, as long as it is plugged in. Where does the argument of (b) fail for it?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A round trip in a field that does not change with time, made by things that stand still. The weight has a height. The pull of magnets at rest on a piece of steel has one too.

(a) ½ · 0.02 · 0.25² = 0.000625 joules, or 0.625 millijoules. (If the ball rolls, its spin holds a little more. We leave that out.) The weight has given nothing, because the level is the same. So the magnets have done it. In the "height" of the magnets, the exit is lower than the start by at least this much.

(b) Zero for the weight, zero for the magnets, and the friction takes something. In all less than zero.

(c) On the way back to the start the ball has to climb out of the magnets again, by the same 0.625 millijoules or more. With all its speed it just gets there if nothing rubs, and it arrives *at rest*. With friction it stops before that and rolls back.

(d) No. Stronger magnets pull harder on the way in and hold harder on the way back. A lower exit brings more speed, and the way back up costs just as much. Both change the numbers and not the sum.

(e) In the motor the magnets are switched and turned all the time. The field changes while the round trip is under way, so it has no height that stays the same. The profit is real, and the power station pays for it.

**Check.** A test for the inventor: put the ball at rest at the exit, on a level table, and let go. If the magnets are felt there at all, it rolls back *into* the machine, not on along the rail.

**Answer:** (a) 0.625 mJ, from the magnets. (b) Zero from weight and magnets, minus the friction. (c) It needs at least 0.625 mJ to get back, so it stops before the start. (d) No. (e) Its field changes with time, and the power station pays.

</details>

**9.** With each beat the left chamber of the heart goes through a round. In the drawing its volume V is in millilitres and its pressure p in mmHg, the unit of doctors. The four parts are: it fills, it presses with closed valves, it drives the blood out, it relaxes.

{% include figure.html name="wd-heart" caption="One beat of the left chamber of the heart, simplified to straight lines. The corners are (50, 5), (120, 10), (120, 80), (90, 120) and (50, 100)." %}

- (a) Find ∫ p dV on each of the five sides, in mmHg · ml.
- (b) What is the sum for one round? What does its sign mean?
- (c) 1 mmHg · ml is 0.0001333 joules. How many joules does the heart do in one beat, and how many watts at 70 beats a minute?
- (d) A patient's vessels are narrow. The upper corners now lie at 120, 160 and 140 in place of 80, 120 and 100. The heart pumps as much as before. By how much does its work grow?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A closed path in the plane of volume and pressure, as with the engine on the cup of tea. The work is the area. But look at the direction: this path goes *against* the clock.

(a) On a straight side, p dV gives the mean pressure times the change of V.

- Filling: 7.5 · 70 = +525.
- Pressing, V stays at 120: 0.
- Driving out, first half: 100 · (−30) = −3,000.
- Second half: 110 · (−40) = −4,400.
- Relaxing, V stays at 50: 0.

(b) 525 − 7,400 = −6,875. p dV is the work that the *blood does on the wall*. It is negative. So the wall does 6,875 on the blood. An engine goes with the clock and gives work. A pump goes against the clock and needs it.

(c) 6,875 · 0.0001333 = 0.92 joules a beat. Times 70, divided by 60: 1.07 watts.

(d) The two parts of driving out get 40 mmHg more in the mean: 140 · 30 + 150 · 40 = 4,200 + 6,000 = 10,200. Minus 525 is 9,675. That is 1.41 times as much, so 41 per cent more work for the same blood. *This is one of the reasons why high blood pressure is hard on the heart.*

**Check.** The additional area is a strip of the height 40 and the width 70: 2,800. And 6,875 + 2,800 = 9,675. ✓

**Answer:** (a) 525, 0, −3,000, −4,400, 0. (b) −6,875: the heart does this work on the blood. (c) 0.92 J, 1.07 W. (d) By 41 per cent.

</details>

**10.** A round hollow with a radius of 50 metres is full of soft snow. Outside of it the snow is firm. A metre on firm snow costs you 1 unit of strength. Inside, at the distance r from the middle, a metre costs 5 − 0.08r units. You want to get from the western rim to the eastern rim.

{% include figure.html name="wd-snow" caption="The hollow from above, with rings where a metre costs 2, 3 and 4 units, and three ways from west to east." %}

- (a) What does the straight way through the middle cost?
- (b) What does the way round on the rim cost?
- (c) What about a compromise: straight in to r = 30, half round there, straight out?
- (d) What does the way back cost? Do you get anything back?
- (e) In a shallower hollow a metre costs 1 + k(1 − r/50). From which k on is the way round on the rim better than the straight one?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A price per metre, not a push. So ∫ f ds, and all steps count as positive.

(a) From the rim to the middle and out again, twice the same:

$$\begin{aligned} 2\int_0^{50} (5 - 0.08r)\,dr &= 2\,(250 - 100) \\[4pt] &= 300 \end{aligned}$$

(b) On the rim a metre costs 5 − 4 = 1. Half the circle is 50π = 157 metres, so 157 units.

(c) In and out: $$2\int_{30}^{50} (5 - 0.08r)\,dr = 2\,(100 - 64) = 72$$. Half round at r = 30: a metre costs 2.6, and the way is 30π = 94.2 metres, so 245. In all 317. *The compromise is worse than both.*

(d) The same, 157 on the rim. Nothing comes back. A price per metre has no height.

(e) Straight: $$2\int_0^{50}\left(1 + k - \tfrac{kr}{50}\right)dr = 100 + 50k$$. Round: 157.1. So k > 57.1/50 = 1.14.

**Check.** The hollow above has k = 4: 100 + 200 = 300 ✓.

**Answer:** (a) 300. (b) 157. (c) 317. (d) The same again. (e) From k = 1.14 on.

</details>

### Stretch

**11.** How much heat is in a gas? One mole of air is described by its temperature T and its volume V. If T rises by dT and V by dV, it takes up the heat

$$c\,dT + \frac{RT}{V}\,dV,\qquad c = 20.8,\ R = 8.31$$

(in joules, with T in degrees above absolute zero). So heat is a line integral in the plane of T and V.

- (a) Do the test.
- (b) The air goes from 300 degrees and 1 litre to 600 degrees and 2 litres. How much heat does it take up if it is heated first and then expands? And in the other order?
- (c) Divide the field by T. Do the test again and find the height S.
- (d) By how much does S grow from the first state to the second?
- (e) Somebody asks: "How much heat is in this air?" What do you answer?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) With T in the place of x and V in the place of y: P = c and Q = RT/V. ∂Q/∂T = R/V, and ∂P/∂V = 0. Never equal. No height.

(b) Heated first: 20.8 · 300 = 6,240, and then at 600 degrees 8.31 · 600 · ln 2 = 3,456. In all 9,696 joules. Expanding first: at 300 degrees 8.31 · 300 · ln 2 = 1,728, and then 6,240. In all 7,968 joules.

(c) Now P = c/T and Q = R/V. Both sides are 0. The height is S = c ln T + R ln V.

(d) c ln 2 + R ln 2 = 29.11 · 0.6931 = 20.2 joules per degree.

(e) The question has no answer. Heat is something that *passes*, as work is. From the same start to the same end, 9,696 joules may have come in, or 7,968. But S is a height. "How much S is in it?" has an answer, up to a constant. It is called the **entropy**. Rudolf Clausius found it in the nineteenth century, when he saw that in an engine without losses the heat divided by the temperature adds up to 0 in each round. (All this holds if the changes are slow. In a gas that bursts out, T and p are not even defined.)

**Check.** S on the first way: 20.8 ln 2 for the heating, 8.31 ln 2 for expanding. On the other way the same two numbers, in the other order. ✓

**Answer:** (a) R/V and 0, not equal. (b) 9,696 J and 7,968 J. (c) S = c ln T + R ln V. (d) 20.2 J per degree. (e) There is no such number, because heat has no height.

</details>

**12.** A field passes the test everywhere, except at two holes. Once round the first hole, against the clock, it gives 3. Once round the second, also against the clock, it gives −2.

{% include figure.html name="wd-cases" caption="Two holes and three loops. One goes round both, one is an 8, one goes round neither of them." %}

- (a) What does each of the three loops give?
- (b) Which totals are possible at all for a round trip?
- (c) Find a loop that goes round the holes several times and still gives 0.
- (d) Two people go from A to B. One gets 7.4, the other 4.4. What do you know about their ways?
- (e) Give a field in formulas that does all this, with the holes at (−1, 0) and (1, 0).

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Where there is no hole, a loop may be pulled about without any change. *Round both:* pull it together to a loop round the first and one round the second: 3 − 2 = 1. *The 8:* against the clock round the first gives 3, with the clock round the second gives +2. In all 5. *Round neither:* 0.

(b) With m rounds about the first and n about the second: 3m − 2n. That is every whole number, for 3 − 2 = 1, and any multiple of it. Nothing in between.

(c) m = 2 and n = 3: twice round the first, three times round the second.

(d) Go there one way and back the other. This loop gives 7.4 − 4.4 = 3. The simplest case is that the first hole lies between the two ways and the second does not. (But m = 3, n = 3 would give 3 as well.) They have certainly not walked the same way up to small bends.

(e) The wheel 1/r round a hole gives 2π. So with r₁² = (x + 1)² + y² and r₂² = (x − 1)² + y²:

$$\mathbf F = \frac{3}{2\pi}\cdot\frac{(-y,\ x+1)}{r_1^2} - \frac{2}{2\pi}\cdot\frac{(-y,\ x-1)}{r_2^2}$$

**Check.** (b) for 4: m = 2, n = 1 gives 6 − 2 = 4. ✓

**Answer:** (a) 1, 5 and 0. (b) All whole numbers, 3m − 2n. (c) Twice round the first and three times round the second. (d) The loop of both ways gives 3, so at least one hole lies between them. (e) 3/(2π) times the first wheel minus 2/(2π) times the second.

</details>

**13.** Take a field that looks the same from all sides. It consists of a part straight out, with the strength f(r), and a part that goes round, with the strength g(r):

$$\mathbf F = f(r)\,\frac{(x,\ y)}{r} + g(r)\,\frac{(-y,\ x)}{r}$$

- (a) Show that the first part always has a height, whatever f is.
- (b) What does a circle with the radius r give? Which of the two parts takes part?
- (c) Walk round a thin piece of a ring, between r and r + h, over a small angle. From this find the profit per area.
- (d) For which g does the whole field pass the test? For which g does it have a height?
- (e) A hurricane north of the equator turns against the clock, seen from above. Outside the eye the wind goes round with a speed roughly like 1/√r. In the eye it is like r. Where does a small round trip have a profit, and of which sign?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Let H be an antiderivative of f. The gradient of H(r) is H′(r) times the gradient of r, and that is f(r) · (x, y)/r. So V = H(r).

(b) On the circle the first part stands across the way and gives 0. The second points along it: 2πr · g(r).

(c) Let the piece have the angle α. The outer arc is (r + h)α long and is walked against the clock: (r + h)g(r + h)α. The inner arc is walked back: −r g(r)α. The two straight sides lie across the round part, and in the part straight out they cancel. So the sum is α times the change of r g, which is nearly α (r g)′ h. The area is rα h. The profit per area is

$$\frac{(r\,g)'}{r} = g' + \frac gr$$

(d) The test is passed if r g is constant, so g = c/r. *The wheel with the strength 1/r is the only one.* A height exists only if a round about the middle gives 0 as well: 2πc = 0. So g = 0. *On a whole ring, no field that goes round has a height.*

(e) Outside: r g = √r, and it grows. (r g)′/r = $$\tfrac12\,r^{-3/2}$$, positive but small, and smaller further out. In the eye: g = ar, r g = ar², and (r g)′/r = 2a. A constant profit, positive.

**Check.** (e) in the eye: (−ay, ax) has Qₓ − $$P_{y}$$ = 2a. ✓

**Answer:** (a) V is the antiderivative of f. (b) 2πr g(r), only the round part. (c) (r g)′/r. (d) Test: g = c/r. Height: only g = 0. (e) Positive in both, constant in the eye and falling outside.

</details>

## In a paper

Xiaoye Jiang, Lek-Heng Lim, Yuan Yao and Yinyu Ye, "Statistical ranking and combinatorial Hodge theory", *Mathematical Programming*, Series B, 127, 2011.

**The task.** Half a million people have given stars to films. Which film is the best? The mean number of stars is a poor judge. Each person has seen another handful of films, some people give five stars to everything, and the taste of a whole year may differ from that of the next. Safer is a comparison: *those who have seen both a and b, by how much did they like b better?* This gives a number for a pair of films. The authors want to make one ranking list out of all these numbers. And they want to know whether such a list deserves any trust, because opinions may go round in circles: b is better than a, c is better than b, and a is better than c.

**The idea.** Draw a dot for each film and an arrow for each pair, with the number on it. Now ask the question of this lesson. Is there a *height* for each dot, a score, such that every number is the difference of two scores? In the words of the paper:

> … following a loop i → j → ··· → i where each edge is in E, the amount of scores raised should be equal to the amount of scores lowered; so after a loop of comparisons we should return to the same score on the same alternative.

Real opinions will not do that exactly. So the authors split the numbers into two parts: one that comes from scores, and one that only runs in circles. The first is the ranking. The second tells how far you can trust it. They call it a "certificate of reliability".

**Count along.** $$Y_{ij}$$ is the number on the arrow from i to j. It says by how much j is better, so $$Y_{ji} = -Y_{ij}$$. The scores are $$s_i$$. The "gradient" of the scores is formula (6):

$$(\operatorname{grad} s)(i, j) = s_j - s_i$$

A "line integral" is here the sum of the numbers along a chain of arrows. The smallest loop is a triangle, and its total has a name in the paper, the curl, formula (13):

$$(\operatorname{curl} Y)(i, j, k) = Y_{ij} + Y_{jk} + Y_{ki}$$

If every pair of n films has been compared and each pair counts the same, the best scores have a simple form, printed as (29) with the mean score 0. For film i add up all the numbers on the arrows that *leave* i, divide by n, and turn the sign.

**Work it.** Four questions, with paper and pencil:

- (a) Money can be ranked too. On 6 November 2007 one dollar was 0.6869 euros, one euro was 0.6974 pounds, and one pound was 2.0875 dollars. Go round once. Why do the authors take logarithms here?
- (b) They write $$a_{ij} = \pi_j/\pi_i$$ for the rate "1 unit i = $$a_{ij}$$ unit j", and say that π measures "the values of goods". Try it with the dollar and the euro. What is wrong?
- (c) Three films: $$Y_{ab} = 3$$, $$Y_{bc} = 2$$, $$Y_{ac} = 2$$. Split the numbers into a part with scores and a part that runs round. Which share of the whole is the second part, if one compares the sums of the squares?
- (d) The figure below shows Figure 1 of the paper on its left. Check all triangles. Is there a score for each of the six dots? Split this one too.

{% include figure.html name="wd-rank" caption="Left: the network of Figure 1 of the paper, with all its numbers. Middle: the part that comes from scores. Right: the part that only runs in circles. On each line the left number is the sum of the two others. Two arrows in the middle run the other way, and their numbers count as minus." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 0.6869 · 0.6974 · 2.0875 = 1.0000. You end with the dollar you had. Exchange rates are *multiplied* along a chain, and the logarithm makes a sum of it: −0.3756 − 0.3604 + 0.7360 = 0.0000. A loop that did not give 0 would be a machine for money. Such loops exist for seconds, and computers look for them.

(b) One euro is worth more than one dollar. The table gives 1.4558 dollars for a euro. So with i = euro and j = dollar the rate is the value of the euro divided by the value of the dollar, $$\pi_i/\pi_j$$. *The formula stands upside down.* What it calls π is one over the value: how much of the money you get. The table at the end of the paper knows this. Its last line is exp(−x), with a minus sign, and there the euro has 2.4890 and the dollar 1.7097. And 2.4890/1.7097 = 1.4558 ✓.

(c) The loop a, b, c, a gives 3 + 2 − 2 = 3. A part that only runs round begins nowhere and ends nowhere: at each dot as much must arrive as leaves. So it must be the same on all three arrows, and it is 1 on each. Take it away: a to b has 2, b to c has 1, and c to a has −3, so a to c has 3. That fits: 2 + 1 = 3. The scores are 0, 2, 3, or with the mean 0: −5/3, 1/3, 4/3. The formula gives the same: for a it is −(3 + 2)/3 ✓. Squares: 3 for the round part, 9 + 4 + 4 = 17 for the whole. That is 17.6 per cent. And the part with scores has 4 + 1 + 9 = 14, and 14 + 3 = 17. It is Pythagoras: the two parts stand at right angles to each other, because a round trip through scores gives 0.

(d) Triangle A, B, C: 1 + 1 − 2 = 0. Triangle E, F, A: 1 + 1 − 2 = 0. There are no other triangles. But the large loop gives 6. So there are no scores. *Every small loop is in order, and the large one is not*: this network has a hole in its middle, just like the wheel of Step 8.

For the split let q run from C to D, and from D to E. Between A and C the round part has two ways. In the triangle nothing may be left over, so the direct arrow has twice as much as each of the two others: y, y and 2y. What arrives at C must leave it: 3y = q. It is the same between E and A. The loop A, C, D, E, A must give 6: 2y + q + q + 2y = 6. With q = 3y that is 10y = 6. So y = 0.6 and q = 1.8. The rest has the scores 0, 0.4, 0.8, 0, −0.8, −0.4 for A to F.

</details>

**What came out.** The authors take six films that people rated in each of 74 months, and compare three ways to get the numbers. With simple votes, "better" or "worse", only 0.30 per cent of the whole runs in circles. So for these films a ranking list makes sense. Nothing but a least squares problem has to be solved for it, as in lesson 12.13.

**Read closely.** Three things.

First, the caption of Figure 1 calls the network "a harmonic pairwise ranking". Nine pages later the paper defines the word: "Harmonic rankings are exactly those pairwise rankings that are both curl-free and divergence-free." The second word means that at each dot as much comes in as goes out. Look at C in the figure: 1 and 2 come in, and 1 goes out. So *the example is not harmonic by the definition of its own paper*. It is locally in order and has a harmonic part, the one on the right in our drawing. For the argument in the text, that is enough.

Second, the table of exchange rates. "As the reader can check," the paper says, these data give 0 for every triangle "up to machine precision". Check it with a pound, yen, and back: one pound is printed as 239.3791 yen, and one yen as 0.0042 pounds. The product is 1.0054. Half a per cent of profit in two steps! There is no such machine. The yen has been printed with two digits. *A test for zero can only be as sharp as the digits in the table.*

Third, the shares. In the free version of the paper from 2009, the table gives the round parts as 0.77, 1.15 and 0.30, without any unit. The second cannot be right. The two parts stand at right angles, so a part can never be larger than the whole. The printed version of 2011 has the cure: there the line is called "Cyclicity ratio (%)". So 1.15 is 1.15 per cent. Without that sign, a very good result looks like a very bad one.

**Four things for a reader.**

- When something is "ranked", ask for the loop. Is there a way from a to b to c and back to a, and what does it add up to?
- A test on small loops needs a second question: is there a hole? In data, a hole is a comparison that nobody has made.
- Check a share against its limits before you believe it. A share above 1 means a wrong formula, a wrong unit, or a missing sign.
- If the free version and the printed version differ, read the printed one. If you can get only the free one, write down which one you had.

## In code

Optional. Nothing later depends on it.

The function `total` is the whole lesson in ten lines: cut the path into 4,000 steps, take the field in the middle of each, multiply, add. A path is a function that gives a place for each t from 0 to 1.

```python
"""Add up a field along a path: when do only the two ends count?"""

import math


def total(field, path, n=4000):
    """The sum of field times step along path(t), t from 0 to 1."""
    s, (x, y) = 0.0, path(0.0)
    for k in range(1, n + 1):
        u, v = path(k / n)
        p, q = field((x + u) / 2, (y + v) / 2)
        s += p * (u - x) + q * (v - y)
        x, y = u, v
    return s


def corners(*places):
    """The path along straight lines from place to place."""
    m = len(places) - 1

    def path(t):
        k = min(int(t * m), m - 1)
        (a, b), (c, d), w = places[k], places[k + 1], t * m - k
        return a + w * (c - a), b + w * (d - b)

    return path


def ring(x0, y0, wide, high):
    """Once round an ellipse, against the clock."""
    return lambda t: (
        x0 + wide * math.cos(2 * math.pi * t),
        y0 + high * math.sin(2 * math.pi * t),
    )


def lake(x, y):
    return 10 + 0.2 * y, 0.0


def hill(x, y):  # the height behind it is xy/10
    return y / 10, x / 10


def whirl(x, y):
    rr = x * x + y * y
    return -y / rr, x / rr


if __name__ == "__main__":
    A, B, P, Q = (0, 0), (400, 300), (400, 0), (0, 300)
    ways = {
        "straight": corners(A, B),
        "along the shore": corners(A, P, B),
        "by the far side": corners(A, Q, B),
        "bent": lambda t: (400 * t, 300 * t * t),
        "round trip": corners(A, P, B, Q, A),
    }
    print("way               wind on the lake     field with a height")
    for name, way in ways.items():
        a, b = total(lake, way), total(hill, way)
        print(f"{name:17s} {round(a):14d} J {round(b):19d} J")
    print()
    print("whirl, in full turns of 2 pi:")
    for name, way in {
        "circle round the eye": ring(0, 0, 1, 1),
        "flat ellipse round the eye": ring(1, 0.2, 4, 0.7),
        "circle beside the eye": ring(3, 0, 2, 2),
    }.items():
        turns = abs(total(whirl, way)) / (2 * math.pi)
        print(f"  {name:28s} {turns:6.3f}")
```

It prints:

```text
way               wind on the lake     field with a height
straight                   16000 J               12000 J
along the shore             4000 J               12000 J
by the far side            28000 J               12000 J
bent                       12000 J               12000 J
round trip                -24000 J                   0 J

whirl, in full turns of 2 pi:
  circle round the eye          1.000
  flat ellipse round the eye    1.000
  circle beside the eye         0.000
```

Five ways over the lake give five totals, and the field with a height does not care. The whirl counts how often you have gone round its eye, and nothing else.

**Your turn.** Build the clamp meter of Example 3 on the computer. Its jaw is a circle with a radius of 2 centimetres. Move the wire slowly out of the middle, up to the iron and through it. What does the meter show? Then put the whole cord in, with its two wires. Then lead one wire through twice.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
MU = 4e-7 * math.pi  # tesla times metre per ampere


def wire(current, x0, y0):
    """The magnetic field round a long straight wire, in tesla."""

    def arrow(x, y):
        p, q = whirl(x - x0, y - y0)
        c = MU * current / (2 * math.pi)
        return c * p, c * q

    return arrow


def clamp(*wires):
    """What a jaw with the radius 2 cm shows, in amperes."""

    def field(x, y):
        parts = [w(x, y) for w in wires]
        return sum(p for p, _ in parts), sum(q for _, q in parts)

    return total(field, ring(0, 0, 0.02, 0.02)) / MU


print("the wire of a heater, 4.35 A, moved out of the jaw:")
for cm in (0.0, 1.0, 1.9, 2.1, 3.0):
    shown = abs(clamp(wire(4.35, cm / 100, 0)))
    print(f"  {cm:3.1f} cm from the middle {shown:8.2f} A")
there, back = wire(4.35, -0.002, 0), wire(-4.35, 0.002, 0)
print(f"the whole cord, there and back {abs(clamp(there, back)):5.2f} A")
twice = wire(4.35, -0.002, 0), wire(4.35, 0.005, 0)
print(f"the wire led through twice {clamp(*twice):9.2f} A")
```

```text
the wire of a heater, 4.35 A, moved out of the jaw:
  0.0 cm from the middle     4.35 A
  1.0 cm from the middle     4.35 A
  1.9 cm from the middle     4.35 A
  2.1 cm from the middle     0.00 A
  3.0 cm from the middle     0.00 A
the whole cord, there and back  0.00 A
the wire led through twice      8.70 A
```

The reading does not move by a hundredth of an ampere while the wire goes from the middle to the edge, although the field on one side of the jaw becomes very strong and on the other weak. Then, in the moment in which the wire passes through the iron, it falls to 0. No small field remains. It is a count, not a measurement of nearness.

</details>
