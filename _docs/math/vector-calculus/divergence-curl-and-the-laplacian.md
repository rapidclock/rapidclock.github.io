---
title: "Divergence, Curl and the Laplacian"
description: "Two hundred floats are spread over a piece of sea as large as a city. A week later more than half of them lie together on the area of a small field. How can water gather things, if water itself cannot be squeezed? The answer is in three numbers that every field has at every place. One says how fast a small patch grows, one says how fast a cork turns, and one says how much higher the neighbours are. In this lesson you build all three with four floats and a cork. You find a thunderstorm with four weather stations, repair a dead sensor, and learn why tea leaves gather in the middle of the cup. The paper is the one that brought smoke to computer games."
level: Beginner
time: 5 h
math: true
prereqs:
  - /math/vector-calculus/line-integrals/
  - /math/multivariable-calculus/jacobians-hessians-and-second-order-approximation/
  - /math/linear-algebra/determinants/
next:
  - /math/vector-calculus/surface-integrals-and-flux/
---

## The problem

In the winter of 2016 a research ship laid out about two hundred floats in the Gulf of Mexico. Each was a light ring that lay flat on the water, with a small sail hanging below it, so that the water moved it and not the wind. Each told a satellite where it was. They were spread over an area of about 20 by 20 kilometres. The usual picture was that things which drift in the sea slowly move apart.

A week later more than half of the floats lay in an area of 60 by 60 metres.

{% include figure.html name="wr-floats" caption="What happened within a week, drawn from the numbers in the report and not from the real positions. Left: the floats at the start. Right: more than half of them are in one spot, which would be far too small to see on this map." %}

Nobody had pulled at them. There was only the current, an ordinary field of arrows. And there is a riddle in it. Sea water cannot be squeezed. If the surface of the sea carries things together from all sides, then it carries the water together too. Where does this water go?

- How must a current be made, so that floats come together in it? Can you read it from the formula of the field?
- Where does the water go, and how fast?
- At such places the water also turns, slowly, like a big wheel. Is there a number for the turning too, and does the one depend on the other?

If you look at a map of arrows, your eye tells you something about all this. In lesson 16.1 we said of a field that it "grows along the arrows" or "grows across the arrows". The eye can be wrong here, quite badly, and Example 3 shows how. So we now turn these words into numbers.

## Building the idea

### Step 1: Four floats

Put four floats on the corners of a square, 100 metres wide, with the sides to the east and to the north. In the middle lies a fifth one. Near this place the current is, in metres per second,

$$\begin{aligned} P &= 0.10 - 0.0002\,x - 0.0004\,y \\[4pt] Q &= 0.05 + 0.0006\,x - 0.0001\,y \end{aligned}$$

with x and y in metres, counted from the float in the middle. The 0.10 and the 0.05 move all five in the same way. They carry the square away, and do nothing else to it. Forget them. What counts is the *difference* between the corners.

Take ten seconds and look at one difference after the other.

- **Width.** The eastern floats are 100 metres further east than the western ones. So their P is lower by 0.0002 · 100 = 0.02. They fall back by 0.02 metres each second. After ten seconds the square is 99.8 metres wide.
- **Height.** The northern floats have a Q that is lower by 0.0001 · 100 = 0.01. After ten seconds the height is 99.9 metres.
- **Slant of the north side.** The northern floats have a P that is lower by 0.0004 · 100 = 0.04. They slip 0.4 metres to the west.
- **Slant of the east side.** The eastern floats have a Q that is larger by 0.0006 · 100 = 0.06. They slip 0.6 metres to the north.

{% include figure.html name="wr-patch" caption="The five floats now and a while later, with the changes drawn much too large. The square gets narrower and lower, and its sides lean. The common drift has been left out." %}

How large is the area now? The two sides of the new shape are the arrows (99.8, 0.6) and (−0.4, 99.9). The area is their determinant, as in lesson 12.8:

$$\begin{aligned} 99.8\cdot 99.9 + 0.4\cdot 0.6 &= 9970.02 + 0.24 \\[4pt] &= 9970.26 \end{aligned}$$

Of 10,000 square metres 29.74 are gone. That is 0.297 per cent in ten seconds.

Now look which of the four slopes has done this. The width lost 0.02 per cent a second and the height 0.01 per cent. Together that is 0.03 per cent a second, or 0.3 per cent in ten. The two slants have added only 0.24 square metres, because this part is a product of *two* small things. Make the time ten times shorter, and it gets a hundred times smaller. For a short time it does not count at all.

This is what you know from a stack of paper. Push it sideways, so that it leans. Every sheet slides a little, and the side view of the stack is still as large as before.

### Step 2: The divergence says how fast a patch grows

So only two of the four slopes change the area, and what they do is added. Their sum has a name. The **divergence of a field** (P, Q) at a place is

$$\operatorname{div}\mathbf F = \frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y}$$

> The divergence is the share by which a small patch grows, per second.

In our case it is −0.0002 − 0.0001 = −0.0003 per second. It is negative, and so the patch shrinks. A negative divergence is also called a *convergence*.

Look at the two parts. The first asks: does the part of the arrow *to the east* get stronger if one goes *to the east*? The second asks the same for north and north. So each part of the arrow is differentiated in its own direction. That is what "grows along the arrows" was meant to say. The two other slopes, across, are not in it.

The unit is "per second", and the metres are gone: metres per second, per metre. A share per second is something that you know from Stage 4. If the divergence stays the same for the whole journey, the area is an exponential function of the time:

$$A(t) = A_0\,e^{-0.0003\,t}$$

After one hour, t = 3600, that is $$e^{-1.08} = 0.34$$. Only a third is left. Two hours more and it is a twenty-fifth. A number that looks like nothing, three hundredths of a per cent, empties a piece of sea before lunch.

Here are five fields that you know from lesson 16.1, and what each of them does to a small patch.

{% include figure.html name="wr-five" caption="Five fields, and in each a small square of floats, now and a moment later. The common drift of each patch is part of the picture. Only in the first one does the area change." %}

| field | Pₓ + $$Q_{y}$$ | the patch |
| --- | --- | --- |
| straight out, (x, y) | 1 + 1 = 2 | grows |
| saddle, (x, −y) | 1 − 1 = 0 | longer and lower |
| side wind, (y, 0) | 0 + 0 = 0 | leans |
| wheel, (−y, x) | 0 + 0 = 0 | turns |
| spring, (x, y)/r² | 0 | wider and thinner |

The last line needs a closer look. The arrows go out from the middle in all directions, and still nothing grows. Do it with the quotient rule. With r² = x² + y²,

$$P_x = \frac{y^2 - x^2}{r^4},\qquad Q_y = \frac{x^2 - y^2}{r^4}$$

and the sum is 0. A patch that moves away from the middle gets wider, because its two sides drift apart. But it also gets thinner, because its front is slower than its back: the arrows grow shorter on the way out. The two effects cancel exactly. That happens for the strength 1/r and for no other power of r (Problem 12). So "arrows that run apart" and "positive divergence" are two different things.

### Step 3: Where the water goes

Now change the point of view. Up to now the patch moved with the water. Let us nail a box to the sea, with the width h and the height k, and count what flows through its four sides.

{% include figure.html name="wr-box" caption="A box that stands still, and what flows through its sides each second. What goes out on the right is a little different from what comes in on the left, and the same holds above and below." %}

- On the right P · k flows out, and on the left P · k flows in. The P on the right is larger by $$P_x\,h$$. So these two sides together let out $$P_x\,h\,k$$ more than they let in.
- Above and below it is the same with Q: $$Q_y\,k\,h$$.

All in all

$$\text{out} - \text{in} = \left(P_x + Q_y\right)\cdot hk$$

It is the same number again, with a second meaning:

> The divergence is what flows out of a small box, minus what flows in, per second and per area.

If it is positive, there must be something in the box that delivers: a **source**. If it is negative, something takes away: a **sink**.

This solves the riddle of the floats. In the uppermost layer of the sea the current is more or less the same from top to bottom. Let this layer be 20 metres deep. In our case the divergence is −0.0003 per second. So into each square metre of this layer more water comes from the sides than goes out, namely

$$0.0003\cdot 20 = 0.006\ \text{cubic metres a second}$$

It cannot pile up, and it cannot be squeezed. There is only one way left, and it goes down. At a depth of 20 metres the water sinks at 6 millimetres a second.

{% include figure.html name="wr-sink" caption="The upper layer of the sea from the side. The water comes together and goes down. The floats come together and stay." %}

*The water can leave, and the floats cannot.* That is the whole secret. Foam, seaweed, plastic and oil gather in lines on the sea for the same reason. Such a line is a good place to look for a thing that went overboard.

In space there is a third part R, and a box has six sides. The divergence is then

$$\operatorname{div}\mathbf F = P_x + Q_y + R_z$$

For water it is zero, at each place. That is how one writes in a formula that water cannot be squeezed. At the surface of our sea $$P_x + Q_y$$ is not zero, but only because the third term makes up for it.

### Step 4: A cork that turns

Now the turning. Stick two thin rods through a cork, so that they make a cross, and lay it on the water. One rod points to the east and one to the north. How fast does the water turn this cross?

Take the rod to the east, with the half length s. Only the current *across* the rod can turn it, and that is Q. At the right end it is larger by $$Q_x\,s$$ than in the middle, and at the left end smaller by the same amount. So the right end moves away to the north with the speed $$Q_x\,s$$. Speed over radius is the speed of turning. So this rod alone would turn with $$Q_x$$ radians per second, against the clock.

The other rod points to the north. Across it goes P. If P is larger at its upper end, the end moves to the *east*, and that is a turn *with* the clock. So this rod alone would turn with $$-P_y$$.

{% include figure.html name="wr-cork" caption="The cross on the water. The current across the first rod turns it against the clock, if Q grows to the east. The current across the second one turns it with the clock, if P grows to the north." %}

The rods are fixed to each other. The cork must find one speed for both, and it takes the middle:

$$\omega = \tfrac12\left(\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}\right)$$

The bracket is the **curl** of the field:

$$\operatorname{curl}\mathbf F = \frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}$$

> The curl is twice the speed at which a small cork turns.

You have met this bracket before. In lesson 16.2 it was the profit of a small round trip, per area. Why should that be the same? Let the water near the cork turn like a solid disc with the speed ω. On a small circle with the radius s it moves with ωs, always along the way, and the way is 2πs long. The profit of the round is $$2\pi\omega s^2$$. Divide by the area πs², and 2ω is left. So *a small round trip brings a profit exactly where a cork turns*. (A large one about a hole can bring a profit although no cork turns on its way. You will see that with the whirl in a moment.)

In our sea the curl is 0.0006 + 0.0004 = 0.0010 per second. The floats turn with 0.0005 radians a second, against the clock. One full turn needs 2π/0.0005 = 12,566 seconds, three and a half hours.

Here the eye is easily deceived, in both directions.

{% include figure.html name="wr-turns" caption="Three corks on their way, each drawn at several moments, with one rod marked. On the wheel the cork turns once in each round. In the whirl it goes round without turning. In the side wind it goes straight on and turns." %}

- **Side wind, (y, 0).** All arrows are straight and parallel. The curl is 0 − 1 = −1. The cork turns, because its upper side is pushed more than its lower side.
- **Wheel, (−y, x).** The curl is 1 + 1 = 2, *everywhere*, and not only in the middle. A horse on a merry-go-round turns once while it goes round once: it looks to the north, to the west, to the south, to the east.
- **Whirl, (−y, x)/r².** The curl is 0, everywhere outside the middle. The cork goes round and round, and its marked rod always points the same way. The cabins of the big wheel in lesson 6.3 do that.

In the whirl two effects cancel once more. On its way round the cork is turned against the clock. But the water nearer to the middle is faster and pushes the inner side of the cork ahead, and this turns it with the clock.

So the curl does not ask whether the *path* is bent. It asks whether the *cork* turns.

### Step 5: Four slopes, four movements

At each place a field has four slopes, and we have used all four of them:

$$J = \begin{pmatrix} P_x & P_y \\ Q_x & Q_y \end{pmatrix}$$

This is the Jacobian matrix of lesson 13.5. It says what a field does to its neighbourhood. The sum along one diagonal is the divergence. The difference on the other one is the curl. That is two numbers out of four. What do the other two do?

Take away the growth and the turning, and see what remains. For our sea, in thousandths per second,

$$\begin{pmatrix} -0.2 & -0.4 \\ 0.6 & -0.1 \end{pmatrix}$$

is the sum of three simple parts:

$$\begin{aligned} &\begin{pmatrix} -0.15 & 0 \\ 0 & -0.15 \end{pmatrix} + \begin{pmatrix} 0 & -0.5 \\ 0.5 & 0 \end{pmatrix} \\[6pt] &\quad + \begin{pmatrix} -0.05 & 0.1 \\ 0.1 & 0.05 \end{pmatrix} \end{aligned}$$

The first has half of the divergence in both places. It makes everything smaller, equally in all directions. The second is a wheel with half the curl. The third is what is left. It has no divergence and no curl. It is a saddle: it draws a patch out in one direction and presses it together in the other, at right angles to it. The name is **strain**. In everyday words it is stretching.

{% include figure.html name="wr-split" caption="What a field does to a small round patch in a short time. It is always the same three things together: it makes the patch larger or smaller, it turns it, and it makes a long shape of the round one." %}

You did the first half of this in lesson 16.1, Problem 13, where a matrix was split into S and W. Now S has been split once more. *Whatever a smooth field does to a small patch, it is a mixture of these: it carries it along, makes it grow, turns it, and stretches it.* A small circle becomes a small ellipse.

And this answers the last question at the beginning. Growing and turning are different numbers. There are fields with the one and without the other. That both appear together in the sea is not mathematics. It has to do with the turning of the Earth.

### Step 6: In space the curl is an arrow

In space a cork can turn about any axis. So one number is not enough. One needs the axis and the speed, and that is an arrow.

Lesson 16.2 had three comparisons for the three ways in which a small box can stand. Each of them is the turning about one axis:

$$\operatorname{curl}\mathbf F = \begin{pmatrix} R_y - Q_z \\ P_z - R_x \\ Q_x - P_y \end{pmatrix}$$

The third number is the old one: turning in the plane of x and y, that is, *about* the z-axis. The arrow points along the axis, and its length is twice the speed. For its direction take your right hand. If the fingers bend the way the cork turns, the thumb shows where the arrow points.

You need not learn this by heart. Write the three signs for "differentiate" as if they were an arrow,

$$\nabla = \left(\frac{\partial}{\partial x},\ \frac{\partial}{\partial y},\ \frac{\partial}{\partial z}\right)$$

and use the products of Stage 12. Times a number V it gives the gradient ∇V. The dot product with a field gives the divergence, and the cross product gives the curl:

$$\operatorname{div}\mathbf F = \nabla\cdot\mathbf F,\qquad \operatorname{curl}\mathbf F = \nabla\times\mathbf F$$

This is how most papers write it. It is only shorthand. ∇ is not a real arrow. It is hungry: it wants something on its right that it can differentiate.

### Step 7: The Laplacian asks the neighbours

Take a height V. Its gradient is a field. And of a field one can take the divergence. This gives a number for each place again:

$$\nabla^2 V = \operatorname{div}(\nabla V) = V_{xx} + V_{yy}$$

(and $$V_{zz}$$ in space). It is the **Laplacian** of V. Many books write it ΔV. You have met it in lesson 15.10, where it was the "bend" of a temperature. But what does it tell?

Put V on a grid of squares. One place has the value 10. Its neighbours at the distance h have 12, 8, 11 and 13. The second derivative to the east is nearly (left + right − 2 · middle)/h². It is the same to the north. Add the two:

$$\nabla^2 V \approx \frac{12 + 8 + 11 + 13 - 4\cdot 10}{h^2} = \frac{4}{h^2}$$

The sum of the neighbours minus four times the middle is four times the difference between their *mean* and the middle. So

> The Laplacian says how much higher the neighbours are, on average, than the place itself. Mean of the four neighbours − middle ≈ $$\tfrac{h^2}{4}\,\nabla^2 V$$, and the smaller the step h, the better. (In space there are six neighbours, and the 4 becomes a 6.)

{% include figure.html name="wr-star" caption="A place and its four neighbours. Left: the neighbours are higher on average, and the Laplacian is positive. Middle: two are higher and two are lower, and it is zero. Right: the neighbours are lower, and it is negative." %}

Now read the great equations of lesson 15.10 once more, in words.

- **Heat**, $$u_t = D\,\nabla^2 u$$. A place gets warmer as long as its neighbours are warmer on average. Of course.
- **Waves**, $$u_{tt} = c^2\,\nabla^2 u$$. A piece of a drum is pulled up as long as its neighbours are higher on average.
- **Rest**, $$\nabla^2 u = 0$$. Each place is the mean of its close neighbours: nearly for the four on the grid, and exactly for a whole circle round it, as lesson 16.5 will show. So there can be no place inside that is higher than all others round it, and none that is lower.

The two meanings fit together. The gradient of V points uphill. If the neighbours are higher all round, the arrows of the gradient all lead away from the middle, and that is a source. A hollow of V is a source of its gradient, and a hill is a sink.

### Step 8: What eats what, and two zeros

There are now four operations, and each of them eats one kind of thing and gives back one kind of thing. If you keep this in mind, you find half of all mistakes in long formulas at a glance.

| | eats | gives | asks |
| --- | --- | --- | --- |
| ∇V | height | arrows | where is up? |
| div **F** | arrows | number | does it grow? |
| curl **F** | arrows | arrow | does it turn? |
| ∇²V | height | number | are the neighbours higher? |

So "div V" for a temperature V is nonsense, and "the gradient of the divergence" is fine.

If you do two of them one after the other, two combinations always give zero:

$$\operatorname{curl}(\nabla V) = 0,\qquad \operatorname{div}(\operatorname{curl}\mathbf F) = 0$$

The first one is old news. On a hill a round trip brings no profit. So a field of slopes never turns a cork. The second is new, and it is used the other way round: *if you want a field without sources, take the curl of something*. In the plane this is a simple recipe. Take any function ψ, and let

$$P = \psi_y,\qquad Q = -\psi_x$$

This is the curl of the field (0, 0, ψ), as the formula of Step 6 shows. Its divergence is $$\psi_{yx} - \psi_{xy} = 0$$, whatever you took. People who need smoke, water or wind on a screen make them in this way (Problem 11).

{% include viz.html type="function-plot" family="flotilla" caption="A patch of floats, a cork with a cross, and a thin stick, in a field that you set with three numbers." %}

*Try it:* first set all three numbers to 0 and move the time. Nothing happens. Then change only "grow", then only "turn", then only "stretch", and move the time in between. Now set grow 0, turn −1 and stretch 0.5. The arrows are straight and parallel: it is the side wind. The patch leans, its area stays at 1.00, and the cross turns although nothing goes round. Look at the stick at the same time. It lies along the wind at the start, and it does not turn at all.

## Where the formula comes from

**Any patch, not only a square.** For a short time dt each place moves by **F** dt. Near a place the difference vectors between the floats are changed by the matrix $$I + J\,dt$$. By lesson 12.8 such a matrix multiplies *all* areas by its determinant, whatever their shape:

$$\begin{aligned} \det&(I + J\,dt) \\[4pt] &= (1 + P_x\,dt)(1 + Q_y\,dt) - P_y\,Q_x\,dt^2 \\[4pt] &= 1 + (P_x + Q_y)\,dt + (\det J)\,dt^2 \end{aligned}$$

The last term has dt². Divide the growth by dt and let dt shrink. Only the divergence is left. In Step 1 the last term was the 0.24 square metres of the two slants and 0.02 for the corner that width and height had both taken away. In space it is the same with three rows, and volumes in place of areas.

**Any cross, not only this one.** Lay a thin rod on the water at the angle α. Its end is at s(cos α, sin α). There the current differs from the current in the middle by

$$s\begin{pmatrix} P_x\cos\alpha + P_y\sin\alpha \\ Q_x\cos\alpha + Q_y\sin\alpha \end{pmatrix}$$

Only the part across the rod counts, so take the dot product with (−sin α, cos α), and divide by s:

$$\begin{aligned} \omega(\alpha) = {}& Q_x\cos^2\alpha - P_y\sin^2\alpha \\[4pt] &+ (Q_y - P_x)\sin\alpha\cos\alpha \end{aligned}$$

So each rod would like to turn at its own speed. Now take a second rod, at right angles to the first. Then cos α becomes −sin α, and sin α becomes cos α. Add the two and halve the sum. The last term cancels, and cos² + sin² = 1. What is left is $$\tfrac12(Q_x - P_y)$$, *without any α*. So it does not matter how you lay the cross on the water, and a round disc, which is a cross in all directions at once, turns at the same speed. That is why the curl is a property of the field, and not of the axes.

**The neighbours on a whole circle.** Is the Laplacian an accident of the grid? Walk round a circle with the small radius h, and take the mean of V over the whole circle. By lesson 13.5, near the middle

$$\begin{aligned} V \approx V_0 &+ V_x\,x + V_y\,y \\[4pt] &+ \tfrac12 V_{xx}\,x^2 + V_{xy}\,xy + \tfrac12 V_{yy}\,y^2 \end{aligned}$$

Take the mean of each term. The means of x, y and xy are 0, because for each point there is another one that cancels it. The mean of x² is h²/2: x² + y² is h² all the way round, and neither of the two is preferred. So

$$\text{mean} - V_0 = \tfrac{h^2}{4}\left(V_{xx} + V_{yy}\right)$$

It is the same as with four neighbours. The circle has no directions. So the Laplacian does not know how you have laid your axes.

**The two zeros.** Write them out. In the plane curl(∇V) is $$\partial_x V_y - \partial_y V_x$$, two mixed derivatives in a different order, and by lesson 13.2 they are equal. For div(curl **F**) there are six terms:

$$\begin{aligned} &(R_{yx} - Q_{zx}) \\[4pt] {}+{} &(P_{zy} - R_{xy}) \\[4pt] {}+{} &(Q_{xz} - P_{yz}) \end{aligned}$$

They cancel in pairs, for the same reason.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Lay out four floats. Width and height change with Pₓ and $$Q_{y}$$, so the area grows by their sum. Lay a cross on the water. Its rods turn with Qₓ and with $$-P_{y}$$, so the cork turns with half their sum. *Along itself: growing. Across itself: turning.* If you are not sure of a sign, try the two fields that you know by heart: (x, y) must give 2 for the divergence and 0 for the curl, and the wheel (−y, x) must give 0 and 2. And the Laplacian is the neighbours' mean against the middle.
</div>

And the floats in the Gulf? The report says that they came together at fronts, the lines where lighter water meets heavier water. There the water turned against the clock, with a curl of up to 0.001 per second, and it sank with up to one centimetre a second. That is much more than people had thought. Later the floats began to drift apart again, slowly, as the usual picture says. So both are true: things in the sea move apart in the long run, and on the way they meet, again and again, where the water goes down.

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: A thunderstorm that nobody can see yet

It is a hot afternoon, and the sky over a small town is still blue. Four weather stations stand around it, 20 kilometres to the west, to the east, to the south and to the north. They report the wind near the ground, in metres per second, as (part to the east, part to the north):

| station | wind |
| --- | --- |
| west | (6, 1) |
| east | (−2, 5) |
| south | (1, 4) |
| north | (−3, −2) |

{% include figure.html name="wr-storm" caption="The four stations and the wind that they report. The town lies in the middle." %}

**Asked.** Does the air gather over the town? If so, how fast does it rise? Does it turn? And could all this be an error of the instruments, if each of these numbers may be wrong by half a metre per second?

**Plan.** The four slopes of the field can be estimated from differences. Along the line from west to east we get Pₓ and Qₓ, along the line from south to north $$P_{y}$$ and $$Q_{y}$$. For divergence and curl we need two of them each. Then the box: what comes in from the sides must go up.

**Work.** West and east are 40,000 metres apart, and so are south and north. *Along itself:*

$$\begin{aligned} P_x &\approx \frac{-2 - 6}{40\,000} = -2.0\cdot10^{-4} \\[10pt] Q_y &\approx \frac{-2 - 4}{40\,000} = -1.5\cdot10^{-4} \end{aligned}$$

So div **F** = −3.5 · 10⁻⁴ per second. The air gathers. *Across itself:*

$$\begin{aligned} Q_x &\approx \frac{5 - 1}{40\,000} = 1.0\cdot10^{-4} \\[10pt] P_y &\approx \frac{-3 - 1}{40\,000} = -1.0\cdot10^{-4} \end{aligned}$$

So curl **F** = 1.0 · 10⁻⁴ + 1.0 · 10⁻⁴ = 2.0 · 10⁻⁴ per second, against the clock.

*Up.* Suppose that the lowest 1,000 metres of the air move like this. Air can be squeezed, but in the open it does not need to be: it goes out of the way. The ground is below, so it goes up. At the top of the layer it rises with 3.5 · 10⁻⁴ · 1000 = **0.35 metres per second**.

That is slower than you walk. But it does not stop. If it goes on in the same way, the air there is a kilometre higher after 1000/0.35 = 2,857 seconds, 48 minutes. Rising air gets colder, by about ten degrees in a kilometre, and then its water turns into clouds.

*The errors.* A difference of two numbers, each wrong by at most 0.5, is wrong by at most 1. So each slope may be wrong by 1/40,000 = 0.25 · 10⁻⁴, and the sum of two slopes by at most 0.5 · 10⁻⁴. The divergence is between −4.0 and −3.0 times 10⁻⁴. It is negative in any case. The curl is between 1.5 and 2.5 times 10⁻⁴, and so the turning is not an error either.

**Close.** The mean of the four winds is (0.5, 2). A traveller in the town would notice a light breeze from the south and nothing else. The number that matters is in the *differences* between places that are out of sight of each other. *Check:* all four stations have a wind that blows into the square between them, so the sign is right. *What the model leaves out:* between the stations we have assumed that the wind changes evenly. If the air gathers along a narrow line, as it often does, the number at the line is much larger, and the four stations see only the mean. It would be better to have them closer. But look at the error: with a distance of 10 kilometres in place of 40, the same half metre per second gives an error of 2 · 10⁻⁴. A finer net needs better instruments.

### Example 2: Your move. Where the chip makes its heat

A computer chip is a thin plate of silicon. A row of tiny sensors on it reports the temperature. Here are five of them, 5 millimetres apart, in degrees Celsius. The middle one says 74.

{% include figure.html name="wr-chip" caption="Five sensors on a chip. They stand 5 millimetres apart, and the numbers are degrees Celsius." %}

In silicon heat flows from warm to cold with the strength **q** = −150 ∇T, in watts per square metre, if the gradient is given in degrees per metre. Do each part yourself before you open it.

- (a) What is the gradient at the middle sensor?
- (b) In which direction does the heat flow there, and how strongly?
- (c) What is the Laplacian at the middle sensor? Say in words what the number means.
- (d) How much heat is made around this sensor? Give it per cubic metre, and then for the piece of the chip that belongs to the sensor, 5 by 5 by 0.5 millimetres.
- (e) In another corner of the chip a sensor is dead. Its neighbours say 63 and 60 (left and right) and 65 and 64 (up and down). No circuit is at work there. What would it say?

<details class="check" markdown="1">
<summary>Part (a): the gradient</summary>

Right minus left, over the distance of 10 millimetres: (72 − 68)/0.01 = 400 degrees per metre. Up minus down: (71 − 69)/0.01 = 200.

**Answer:** ∇T = (400, 200) degrees per metre. The middle sensor itself is not used at all.

</details>

<details class="check" markdown="1">
<summary>Part (b): the flow</summary>

**q** = −150 · (400, 200) = (−60,000, −30,000). To the left and down, against the gradient. Its length is 150 · √(400² + 200²) = 150 · 447.2 = 67,080.

**Answer:** to the left and a little down, with about 67,000 watts per square metre.

</details>

<details class="check" markdown="1">
<summary>Part (c): the Laplacian</summary>

The sum of the neighbours is 68 + 72 + 71 + 69 = 280. Four times the middle is 296. So

$$\begin{aligned} \nabla^2 T &\approx \frac{280 - 296}{0.005^2} = \frac{-16}{0.000025} \\[4pt] &= -640{,}000 \end{aligned}$$

in degrees per square metre. In words: the mean of the neighbours is 70, and the middle is 4 degrees warmer.

**Answer:** −640,000 degrees per square metre. The place is warmer than its neighbours are on average.

</details>

<details class="check" markdown="1">
<summary>Part (d): the heat that is made there</summary>

The temperature stays as it is. So all the heat that flows out of a small box, minus what flows in, must have been made in it. Per volume that is the divergence of **q**:

$$\operatorname{div}\mathbf q = -150\,\nabla^2 T = 96{,}000{,}000$$

watts per cubic metre. The piece has 0.005 · 0.005 · 0.0005 = 1.25 · 10⁻⁸ cubic metres. That makes 1.2 watts.

**Answer:** 9.6 · 10⁷ watts per cubic metre, and 1.2 watts in the piece.

</details>

<details class="check" markdown="1">
<summary>Part (e): the dead sensor</summary>

No heat is made there, and the temperature is steady. So the divergence of the flow is 0, and with it the Laplacian. Then the place has the mean of its neighbours: (63 + 60 + 65 + 64)/4 = 63.

**Answer:** 63 degrees.

</details>

**Close.** Look at (b) and (d) side by side. The *gradient* tells where the heat goes *through*. The *Laplacian* tells where it comes *from*. A place can have a strong flow and make nothing: heat runs through it as water runs through a pipe. And at the hottest place of all the gradient is 0, but the Laplacian is not. If you look for the circuit that wastes power, a map of the temperature is not enough. It is smeared out. A map of its Laplacian shows the culprit. *What the model leaves out:* in the end all the heat leaves the plate through its upper side to the cooler. What leaves right above the sensor has to be added to the number of (d). And in (e) the dead place gives some heat to the cooler too, so in truth it is a little colder than the mean of its neighbours. And the Laplacian needs good sensors. An error of 0.1 degrees in the middle changes it by 16,000.

### Example 3: Off the usual path. The lines run together

Two maps show the wind near the ground on two different days. On map A the lines of the wind run together towards the east, like the rails of a railway in a picture. On map B they are straight and parallel. Somebody has to say on which of the two days the air rises, because there will be clouds.

{% include figure.html name="wr-two" caption="Two maps of the wind. The lines show the direction, and the arrows on them also the strength. On which of the two does the air gather?" %}

**Asked.** On which day does the air gather, A or B?

**The wrong turn.** "That is easy," says the new assistant, Tovi. "On map A the lines come together, so the air comes together too. It cannot stay there, so it rises. On map B all lines are parallel. Nothing comes together, and nothing happens. Clouds on day A."

**What went wrong.** Tovi has looked at the lines only. A line shows the *direction* of the wind and says nothing about its strength. But the air between two lines can come through a narrow place without piling up, if it goes *faster* there. A river does it at each bridge.

**How to notice.** Look at two things at a time: do the lines come nearer to each other, *and do the arrows get longer?* If both happen, they work against each other, and the eye cannot decide which one wins. Then you must calculate. There is a second warning sign: parallel lines with arrows that change. There the eye sees "nothing", and something is going on.

**The right way.** The two maps belong to these fields (in metres per second, with x and y in metres):

$$\begin{aligned} \text{A:}\quad & (5 + 0.0001x,\ -0.0001y) \\[4pt] \text{B:}\quad & (5 - 0.0001x,\ 0) \end{aligned}$$

Map A: 0.0001 − 0.0001 = **0**. The air is pressed together from the sides and drawn out along its way, and the two cancel exactly. Where the lines are half as far apart, the wind is twice as strong. Map B: **−0.0001** per second. The front of each patch is slower than its back, and the back runs up to it. If the lowest 1,000 metres do this, the air rises with 0.1 metres per second. The clouds are on day B.

**Close.** Both things have a name in the weather service, and the names are easily confused. Lines that run together are *confluence*. Air that gathers is *convergence*. The one is a matter of the picture, the other of the numbers. *Check with a patch of floats:* on map B a square patch keeps its width across the wind and gets shorter along the wind, so its area shrinks. On map A it gets narrower and longer.

## What people get wrong

**"The arrows go out from the middle, so the divergence is positive."** For the field (x, y)/r² they go out, and the divergence is 0. *How to notice:* lay a small box *beside* the middle and compare all four sides. If the arrows run apart but get shorter, calculate.

**"The arrows go round, so there is a curl."** In the whirl with the strength 1/r they go round, and no cork turns. In the side wind all arrows are straight, and every cork turns. *How to notice:* do not follow the path of the cork. Look at the rods on the cork.

**Mixing up the slopes.** $$P_y + Q_x$$ and $$P_x - Q_y$$ are neither divergence nor curl. They belong to the stretching. *How to notice:* test your formula on (x, y), which must give 2 and 0, and on (−y, x), which must give 0 and 2.

**Reading the curl as the speed of turning.** The cork turns with *half* the curl. *How to notice:* the wheel (−y, x) turns with 1 radian per second. That is its definition. Its curl is 2.

**"The Laplacian is 0, so nothing happens here."** Take T = 5x. The Laplacian is 0 everywhere, and heat flows through everywhere. *How to notice:* zero means "as much out as in", and not "nothing".

**The wrong distance in the star.** For the gradient one divides the difference of two neighbours by *two* steps. For the Laplacian one divides by the square of *one* step. *How to notice:* take V = x² with the step 1. At x = 3 the neighbours have 4 and 16. The slope is (16 − 4)/2 = 6 ✓, and the second derivative is 4 + 16 − 18 = 2 ✓.

**Feeding an operation with the wrong thing.** "The divergence of the temperature" does not exist. *How to notice:* ask each time what goes in and what comes out, as in the table of Step 8.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Find the divergence and the curl of these fields in the plane.

- (a) (3x, −2y)
- (b) (x², xy)
- (c) (−y³, x³)
- (d) (sin y, sin x)
- (e) $$(e^x\cos y,\ e^x\sin y)$$
- (f) (x, y)/r, the pure direction "straight out"
- (g) In which part of the plane do small patches shrink in the field of (b)?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) div = 3 − 2 = 1. curl = 0 − 0 = 0.

(b) div = 2x + x = 3x. curl = y − 0 = y.

(c) div = 0 + 0 = 0. curl = 3x² + 3y² = 3r². It is a wheel that turns faster and faster on the outside.

(d) div = 0 + 0 = 0. curl = cos x − cos y.

(e) div = $$e^x\cos y + e^x\cos y = 2e^x\cos y$$. curl = $$e^x\sin y + e^x\sin y = 2e^x\sin y$$. (For the second one: P has cos y, and its derivative is −sin y. Minus minus gives plus.)

(f) $$P = x/r$$, and $$r_x = x/r$$. So

$$P_x = \frac1r - \frac{x^2}{r^3} = \frac{y^2}{r^3},\qquad Q_y = \frac{x^2}{r^3}$$

The sum is r²/r³ = 1/r. And $$Q_x$$ and $$P_y$$ are both $$-xy/r^3$$, so the curl is 0.

(g) Where 3x is negative: on the left of the y-axis.

**Check.** (f): the arrows all have the length 1, so a patch keeps its length along the way. Across the way it gets wider in proportion to r. A width that is proportional to r grows by the share 1/r per metre, and the patch makes one metre a second. ✓

**Answer:** (a) 1 and 0. (b) 3x and y. (c) 0 and 3r². (d) 0 and cos x − cos y. (e) $$2e^x\cos y$$ and $$2e^x\sin y$$. (f) 1/r and 0. (g) for x < 0.

</details>

**2.** Four square patches of floats, with the side 1, were photographed twice. The second picture was taken a tenth of a second later.

{% include figure.html name="wr-patches" caption="Four patches, before and a tenth of a second later. In A the side has kept its length. In B the new sides are 0.8 and 0.9, in C the upper side has slipped by 0.3, and in D the new sides are 1.25 and 0.8." %}

- (a) For each patch, is the divergence positive, negative or zero? And the curl?
- (b) In which patch does the field do nothing but stretch?
- (c) How large is the divergence in B, if it is the same all the time? Use the exponential function.
- (d) How large is the curl in C, and at what speed does a cork turn there?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A: the area is still 1, so 0. The patch has turned against the clock: curl positive. B: the area is 0.72: divergence negative. Nothing has turned: curl 0. C: the base is 1 and the height is 1, so the area is still 1: divergence 0. The upper side has moved to the right, so P grows upwards, and $$-P_y$$ is negative: curl negative. D: the area is 1.25 · 0.8 = 1: divergence 0. Nothing has turned: curl 0.

(b) D. (C stretches too, but it also turns.)

(c) The area goes from 1 to 0.72 in 0.1 seconds. $$e^{0.1 D} = 0.72$$ gives D = 10 · ln 0.72 = −3.29 per second.

(d) The upper side is 1 higher than the lower one and has slipped 0.3 in 0.1 seconds. So P is larger there by 3, and $$P_y = 3$$. The curl is −3 per second. A cork turns with 1.5 radians a second, with the clock.

**Check.** (c) by the two sides: 10 · ln 0.8 = −2.23 for Pₓ and 10 · ln 0.9 = −1.05 for $$Q_{y}$$. The sum is −3.28, and the difference to −3.29 is rounding. ✓

**Answer:** (a) A: 0 and positive. B: negative and 0. C: 0 and negative. D: 0 and 0. (b) D. (c) −3.29 per second. (d) −3 per second, so 1.5 radians per second with the clock.

</details>

**3.** Now in space. Find the divergence and the curl.

- (a) (x, y, z)
- (b) (−y, x, 5)
- (c) (yz, xz, xy)
- (d) (z, x, y)
- (e) A solid ball turns with 3 radians a second about an axis through its middle, in the direction (1, 2, 2). By lesson 12.3 each point **r** of it moves with **ω** × **r**. What is **ω**, what is the field, and what is its curl?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) div = 1 + 1 + 1 = 3. All mixed slopes are 0, so the curl is (0, 0, 0). A volume grows with the share 3 per second, because it has three directions to grow in.

(b) div = 0. curl = (0 − 0, 0 − 0, 1 + 1) = (0, 0, 2). It is a wheel that moves along its own axis: a screw.

(c) div = 0. curl = (x − x, y − y, z − z) = (0, 0, 0). It is the gradient of xyz.

(d) div = 0. $$R_y - Q_z = 1 - 0$$, $$P_z - R_x = 1 - 0$$, $$Q_x - P_y = 1 - 0$$. So the curl is (1, 1, 1).

(e) (1, 2, 2) has the length 3. So **ω** itself is (1, 2, 2). The cross product with (x, y, z) is

$$(2z - 2y,\ \ 2x - z,\ \ y - 2x)$$

Its curl: (1 + 1, 2 + 2, 2 + 2) = (2, 4, 4). That is 2**ω**: along the axis, with twice the speed.

**Check.** (e): the divergence of this field is 0 + 0 + 0 = 0. A solid ball does not grow. ✓

**Answer:** (a) 3 and (0, 0, 0). (b) 0 and (0, 0, 2). (c) 0 and (0, 0, 0). (d) 0 and (1, 1, 1). (e) **ω** = (1, 2, 2), the field is (2z − 2y, 2x − z, y − 2x), the curl is (2, 4, 4) = 2**ω**.

</details>

**4.** Find the Laplacian, and say in words what it tells about the neighbours.

- (a) x² + y²
- (b) x² − y²
- (c) $$e^x\sin y$$
- (d) ln r, with r² = x² + y² and r not 0
- (e) sin(kx)
- (f) A sensor says 50, and its four neighbours at the distance 2 say 44, 52, 47 and 61.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 2 + 2 = 4. The neighbours are always higher on average, everywhere by the same amount.

(b) 2 − 2 = 0. Two neighbours are higher and two are lower, by the same amount.

(c) $$e^x\sin y - e^x\sin y = 0$$. Each place is the mean of its neighbours.

(d) The gradient of ln r is (x, y)/r². Its divergence was worked out in Step 2: 0.

(e) −k² sin(kx). Where the wave is high, the neighbours are lower, and where it is low, they are higher. The shorter the wave, the larger the difference, and with the square.

(f) The mean of the neighbours is 204/4 = 51. They are 1 higher. With h = 2 the Laplacian is 4 · 1/4 = 1.

**Check.** (a) with numbers: at (0, 0) the value is 0, and the four neighbours at the distance 1 have 1. The mean is higher by 1, and h²/4 · 4 = 1. ✓

**Answer:** (a) 4. (b) 0. (c) 0. (d) 0. (e) −k² sin(kx). (f) 1.

</details>

**5.** V is a height, **F** and **u** are fields of arrows, all in space. Which of these expressions make sense? What comes out, a number or an arrow? Which are always 0?

- (a) ∇(div **F**)
- (b) div(∇V)
- (c) curl(div **F**)
- (d) div(curl **F**)
- (e) curl(∇V)
- (f) curl(curl **F**)
- (g) div V
- (h) **u** · ∇V. If V is the temperature of the water and **u** its speed, what does it tell a fish that drifts along?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) div gives a number for each place, that is a height, and ∇ eats heights. An arrow comes out.

(b) Makes sense, a number: the Laplacian.

(c) Nonsense. The curl needs arrows, and div gives a number.

(d) Makes sense, a number, and it is always 0.

(e) Makes sense, an arrow, and it is always (0, 0, 0).

(f) Makes sense, an arrow. It is not 0 in general.

(g) Nonsense.

(h) A number: the slope of the temperature in the direction in which the fish moves, times its speed. By the chain rule of lesson 13.4 it is how fast the water *around the fish* gets warmer, in degrees per second, if the temperature at each fixed place stays the same.

**Check.** (h) with units: metres per second times degrees per metre gives degrees per second. ✓

**Answer:** Nonsense are (c) and (g). Numbers are (b), (d), (h). Arrows are (a), (e), (f). Always 0 are (d) and (e). (h) is how fast the drifting fish feels the water get warmer.

</details>

### In the wild

**6.** Take the numbers of the report at the beginning. Within a week a patch of 20 by 20 kilometres became one of 60 by 60 metres. (In truth it was only somewhat more than half of the floats.)

- (a) By which factor did the area shrink?
- (b) Suppose the divergence was the same all the time. How large was it, per second? What share of the area was left after one day?
- (c) Let the upper layer be 20 metres deep. How fast did the water sink in the mean, in metres per day?
- (d) The report measured up to 1 centimetre a second in some places. If that was at a depth of 20 metres: how large was the divergence there, and in what time does an area halve?
- (e) The old picture said that the divergence of the sea's surface is practically 0, and that floats still move apart. How can that be? Take a saddle, (0.00001x, −0.00001y) metres per second, and a patch of 1 by 1 kilometre. What does it look like after a week?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** An area and how it changes in the course of time. The divergence is the *share* per second, so this is an exponential function, and its rate comes from a logarithm.

(a) (20,000/60)² = 111,111.

(b) $$e^{-Dt} = 1/111\,111$$. With ln 111,111 = 11.62 and t = 7 · 86,400 = 604,800 seconds, D = 11.62/604,800 = 1.92 · 10⁻⁵. So the divergence is −1.92 · 10⁻⁵ per second. In one day the exponent is 11.62/7 = 1.66, and $$e^{-1.66} = 0.19$$. So 19 per cent were left after a day.

(c) 1.92 · 10⁻⁵ · 20 = 3.84 · 10⁻⁴ metres per second. Times 86,400: 33 metres a day.

(d) 0.01/20 = 5 · 10⁻⁴ per second. The area halves in ln 2/0.0005 = 1,386 seconds, 23 minutes. That is 26 times the mean of (b). Such strong places are small and do not live long.

(e) The divergence is 0, so the area stays at one square kilometre. But the length grows by $$e^{0.00001\cdot 604800} = e^{6.05} = 424$$, and the width shrinks by the same factor. The patch is 424 kilometres long and 2.4 metres wide. *An area can stay the same, and nearly all pairs of neighbours still move far apart.*

**Check.** (e): 424 km · 2.36 m = 1,000,000 square metres. ✓ In the real sea such a thread is bent and folded, and mixing makes it wide again.

**Answer:** (a) 111,111. (b) −1.92 · 10⁻⁵ per second, 19 per cent. (c) 33 metres a day. (d) −5 · 10⁻⁴ per second, 23 minutes. (e) The area stays, but the patch is 424 kilometres long and 2.4 metres wide.

</details>

**7.** A canal flows to the east. At the bank the water stands still, and 5 metres from the bank it moves with 0.6 metres per second. In between, the speed grows evenly. A round raft and a long thin log drift in this strip.

- (a) Write down the field, with y as the distance from the southern bank. What are divergence and curl?
- (b) How long does the raft need for one full turn, and which way does it turn?
- (c) The log lies at the angle α to the stream. With the formula for one rod, how fast does it turn? At which angle does it turn fastest, and at which not at all?
- (d) At first the log lies straight across, at 90 degrees. How long does it take until it is 10 degrees from the direction of the stream? And until 1 degree? (The function whose derivative is −1/sin²α is cos α/sin α.)
- (e) So why do logs in a canal mostly lie along the stream, although "every cork turns"?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The side wind of Step 4 on water. The raft is a cork, a disc. The log is only one of the two rods.

(a) (0.12y, 0). The divergence is 0, the curl is −0.12 per second.

(b) Half of the curl: 0.06 radians per second, with the clock. One turn takes 2π/0.06 = 105 seconds.

(c) Only $$P_y$$ is not 0. The formula gives ω = −0.12 sin²α. It is fastest at 90 degrees, twice as fast as the raft. At 0 degrees, along the stream, it is 0.

(d) dα/dt = −0.12 sin²α. Separate as in lesson 10.15: −dα/sin²α = 0.12 dt. The left side is the change of cos α/sin α. It starts at 0 for 90 degrees. So cos α/sin α = 0.12 t.

$$\begin{aligned} 10^\circ:\quad & 5.671/0.12 = 47\ \text{s} \\[4pt] 1^\circ:\quad & 57.29/0.12 = 477\ \text{s} \end{aligned}$$

{% include figure.html name="wr-log" caption="The angle of the log against the stream. It falls quickly and then creeps towards 0." %}

(e) A cork turns with the mean over all directions. A log is one direction only. It is turned quickly when it lies across, and hardly at all when it lies along. So it spends nearly all its time along the stream. (A real log has some thickness. That is why it turns over again after a long while, and why the picture is not quite so still.)

**Check.** (b) and (c): the mean of sin²α over all angles is ½, and 0.12 · ½ = 0.06. ✓

**Answer:** (a) (0.12y, 0), divergence 0, curl −0.12 per second. (b) 105 seconds, with the clock. (c) −0.12 sin²α, fastest across, not at all along. (d) 47 seconds, 477 seconds. (e) It turns fast across and slowly along, so it is mostly along.

</details>

**8.** After a concert a crowd walks towards a stairway. Far from it people walk with 1.3 metres per second, and there are 1.5 of them on each square metre. On the last 20 metres before the stairs they slow down evenly to 0.5 metres per second. The way has the same width everywhere. Above about 5 people per square metre a crowd becomes dangerous.

- (a) What is the divergence of the walking field on the last 20 metres?
- (b) How long does one person need for these 20 metres?
- (c) How crowded is it at the foot of the stairs? Follow a small group of people and use the divergence.
- (d) Work it out a second time, by counting how many people pass each second.
- (e) At which walking speed at the stairs does it get dangerous?
- (f) An architect wants the crowd to stay at 1.5 per square metre, although people slow down. What has to be done with the width of the way, which is 4 metres now?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** People do not vanish, like water. But they can be pressed together, unlike water. If the divergence is negative, the same group has less room.

(a) With x from the beginning of the last piece, P = 1.3 − 0.04x. The divergence is −0.04 per second.

(b) dx/dt = 1.3 − 0.04x. The speed falls with the clock 1/0.04 = 25 seconds: it is $$1.3\,e^{-0.04t}$$. It is 0.5 at t = 25 ln(1.3/0.5) = 25 · 0.9555 = 23.9 seconds.

(c) The room of a group shrinks with the share 0.04 per second, for 23.9 seconds: by $$e^{-0.9555} = 0.3846$$. So the number of people on a square metre grows by 1/0.3846 = 2.6. That makes 1.5 · 2.6 = 3.9 people per square metre.

(d) Each second 1.3 · 1.5 = 1.95 people pass on each metre of width. It must be the same at the stairs: 1.95/0.5 = 3.9.

(e) 1.95/5 = 0.39 metres per second.

(f) Then the divergence has to be 0. The people must be able to go sideways as fast as they are pressed together. The width has to grow by the factor 2.6 on these 20 metres: from 4 to 10.4 metres.

**Check.** (c) and (d) give the same, on two different ways. The first one follows the people, and the second one stands still and counts. These are the two meanings of the divergence. ✓

**Answer:** (a) −0.04 per second. (b) 23.9 s. (c) 3.9 per square metre. (d) The same. (e) 0.39 m/s. (f) It has to widen to 10.4 metres.

</details>

**9.** A greenhouse has a net of thermometers. Two of them, A and B, stand side by side, and both are dead. The living neighbours show these degrees:

{% include figure.html name="wr-grid" caption="Two dead thermometers and their six living neighbours." %}

There is no heating and no cooling near these two places, and the temperature is steady.

- (a) Write down one equation for A and one for B, and solve them.
- (b) Do it without equations. Start with 25 for both. Then set A to the mean of its neighbours, then B, then A again, and so on. How many rounds do you need for one digit after the point?
- (c) Why can the answer never be higher than 30 or lower than 20, whatever the net looks like?
- (d) Somebody says: "Simpler: take the mean of all six living neighbours for both." What is wrong with that?
- (e) The living neighbour with 30 is wrong and should be 32. By how much do A and B change?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Nothing is made there, so the Laplacian is 0. Each place is the mean of its four neighbours, also if one of the neighbours is itself unknown.

(a) A = (20 + 24 + 22 + B)/4 and B = (30 + 28 + 26 + A)/4. So 4A − B = 66 and 4B − A = 84. Four times the first plus the second: 15A = 348. A = 23.2, and B = 4 · 23.2 − 66 = 26.8.

(b) A = (66 + 25)/4 = 22.75. B = (84 + 22.75)/4 = 26.69. A = (66 + 26.69)/4 = 23.17. B = (84 + 23.17)/4 = 26.79. After two rounds both are right to one digit. Each round makes the error 16 times smaller.

(c) Suppose that the highest of all places were a dead one. It is the mean of its neighbours. A mean can only be the highest if all four are just as high. So they are all equal, and then their neighbours too, until one arrives at a living one. So the highest value is always found among the living ones. It is the same with the lowest.

(d) The mean of all six is 25. It would give both places the same temperature. But on the left it is colder than on the right, and the two dead places lie in this slope.

(e) Only the equation for B changes: 4B − A = 86. Then 15A = 350, A = 23.33 and B = 27.33. So A rises by 0.13 and B by 0.53.

**Check.** (a) A: (20 + 24 + 22 + 26.8)/4 = 92.8/4 = 23.2 ✓. B: (30 + 28 + 26 + 23.2)/4 = 107.2/4 = 26.8 ✓.

**Answer:** (a) A = 23.2, B = 26.8. (b) Two rounds. (c) A mean cannot be the highest or the lowest. (d) It ignores the slope from left to right. (e) A by 0.13, B by 0.53.

</details>

If many places next to each other are dead, one does the same, with one equation for each. In the paper lab of this stage a damaged photograph is repaired in this way.

**10.** Stir a cup of tea with some leaves in it, and take the spoon out. The leaves lie on the bottom, because they are heavier than water. You would expect that they are flung to the outside. But after a while they all lie in the middle. Einstein wrote about it in 1926. Close to the bottom the cup holds the water back. It turns more slowly there and cannot keep itself on its circle. So it is pushed inwards. Say that close to the bottom the field is

$$(-0.2x - 3y,\ \ 3x - 0.2y)$$

in centimetres and seconds, with (0, 0) in the middle of the cup.

- (a) Split the field into two fields from Step 2 and say what each of them does.
- (b) What are divergence and curl? How long does a leaf need for one round?
- (c) How long does a leaf need from 3 centimetres to half a centimetre? How often does it go round in this time?
- (d) The water near the bottom cannot go into the bottom. This inward layer is 2 millimetres thick. Where does the water go, and how fast?
- (e) Then why does it not take the leaves along? And what must the water do near the surface of the tea?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** It is the sea of the opening, in a cup and upside down. The water comes together and has to leave, and what cannot follow it stays.

(a) −0.2(x, y) goes straight in, and 3(−y, x) is the wheel. The first one brings the leaves to the middle, the second one takes them round.

(b) The divergence is −0.4 per second, the curl is 6 per second. The turning speed is half of the curl, 3 radians a second. One round takes 2π/3 = 2.1 seconds.

(c) The distance falls by the share 0.2 per second: $$r = 3\,e^{-0.2t}$$. It is 0.5 when 0.2t = ln 6 = 1.792, at t = 9.0 seconds. In this time the leaf turns by 3 · 8.96 = 26.9 radians, 4.3 rounds.

(d) Into each square centimetre of the layer flow 0.4 · 0.2 = 0.08 cubic centimetres a second more than flow out. So the water rises, at 0.08 centimetres, or 0.8 millimetres, per second.

(e) The leaves sink through still water faster than 0.8 millimetres a second. So the rising water is too slow to lift them. Near the surface everything is the other way round: there the water that comes up in the middle has to go outwards, and at the wall it goes down again. So the divergence is positive there.

{% include figure.html name="wr-tea" caption="The cup from the side. The water makes a slow ring besides its turning. The leaves are left behind where it turns upwards." %}

**Check.** (b) and (c): the area of a patch of leaves shrinks with $$e^{-0.4t}$$. Lengths shrink with the root of it, $$e^{-0.2t}$$. ✓

**Answer:** (a) Straight in, and a wheel. (b) −0.4 and 6 per second, 2.1 s. (c) 9.0 s, 4.3 rounds. (d) Up, at 0.8 mm/s. (e) They sink faster than the water rises. At the surface it flows outwards.

</details>

### Stretch

**11.** For a computer game you need wind that swirls. It must not make smoke pile up anywhere. So you want a field without divergence. The recipe: take any height ψ (say "psi") and let P = $$\psi_y$$ and Q = $$-\psi_x$$.

- (a) Show that the divergence is always 0.
- (b) Express the curl by ψ.
- (c) Take ψ = xy, then ψ = −½(x² + y²), then ψ = ln r. Which old friends come out?
- (d) Show that smoke moves along the lines on which ψ stays the same. So how do you make sure that no wind blows through a wall?
- (e) Between two of these lines, with ψ = 2 and ψ = 5, how much air flows through each second? (Per metre of height. Take a straight cut between them along the y-axis.)
- (f) Let c say how many grams of smoke are in a cubic metre. One needs div(c**u**). Show that for every height c and every field **u** this is **u** · ∇c + c div **u**. What is left of it in your wind?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$P_x + Q_y = \psi_{yx} - \psi_{xy} = 0$$, because the order of the two derivatives does not matter.

(b) $$Q_x - P_y = -\psi_{xx} - \psi_{yy} = -\nabla^2\psi$$.

(c) ψ = xy: (x, −y), the saddle. ψ = −½(x² + y²): (−y, x), the wheel. Its curl is −(−1 − 1) = 2 ✓. ψ = ln r: $$\psi_y = y/r^2$$ and $$-\psi_x = -x/r^2$$. That is (y, −x)/r², the whirl with the strength 1/r, running with the clock.

(d) Along the way of the smoke ψ changes by $$\nabla\psi\cdot(P, Q) = \psi_x\psi_y - \psi_y\psi_x = 0$$. So ψ stays the same. If ψ has the same value all along the wall, the wall itself is such a line, and no wind crosses it.

(e) Through a small piece dy of the cut flows P dy = $$\psi_y\,dy$$. That is the change of ψ. Added up from one line to the other: 5 − 2 = 3 square metres per second, which is 3 cubic metres per second for each metre of height. It is the same at every other cut. Where the lines are close together, the wind is strong.

(f) By the product rule $$(cP)_x + (cQ)_y = c_xP + c_yQ + c(P_x + Q_y)$$. With div **u** = 0 only **u** · ∇c is left. The smoke is moved and nowhere made denser.

**Check.** (d) with the saddle: its lines were y = c/x in lesson 16.1, that is, xy = constant. ✓

**Answer:** (a) The two mixed derivatives cancel. (b) −∇²ψ. (c) The saddle, the wheel, and the whirl 1/r with the clock. (d) ∇ψ stands across the wind; give ψ one value along the wall. (e) 3 m³ per second for each metre of height. (f) **u** · ∇c.

</details>

**12.** A field goes straight out, and its strength depends only on the distance r. In the plane it is g(r) · (x, y)/r, in space g(r) · (x, y, z)/r.

- (a) Show that in the plane the divergence is $$\dfrac{(r\,g)'}{r}$$, and in space $$\dfrac{(r^2 g)'}{r^2}$$. (You know the divergence of the pure direction in the plane from Problem 1(f). In space it is 2/r.)
- (b) For which strengths g is it 0 outside the middle, in the plane and in space?
- (c) Explain the two formulas without any calculation, with rings and shells.
- (d) A height depends only on r. Show that its Laplacian is $$V'' + V'/r$$ in the plane and $$V'' + 2V'/r$$ in space. For which powers $$V = r^n$$ is it 0 in space?
- (e) In lesson 13.7, Problem 9, you were told a law about electric charges: in empty space $$V_{xx} + V_{yy} + V_{zz} = 0$$, and so no charge can be held in place by other charges at rest. Now give the reason for the law. (The energy of a charge at the distance r from another one is k/r.)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) By Problem 11(f), with c = g and **u** the pure direction **e**: div(g**e**) = **e** · ∇g + g div **e**. The first part is the slope of g straight outwards, g′. The second one is g/r in the plane and 2g/r in space. And (rg)′/r = (g + rg′)/r = g′ + g/r ✓, and (r²g)′/r² = (2rg + r²g′)/r² = g′ + 2g/r ✓.

(b) It is 0 if r · g stays the same: g = b/r in the plane. In space, if r² · g does: g = b/r². These are exactly the strengths of lesson 16.1, and no other power will do.

(c) Through a ring with the radius r flows 2πr · g each second. Between the rings r and r + dr there is the area 2πr dr, and what is made in it is the difference of the two flows, 2π(rg)′ dr. Divide: (rg)′/r. In space a shell has the area 4πr², and it goes in the same way.

(d) The gradient of V(r) goes straight out with the strength g = V′. Put this into (a): V″ + V′/r and V″ + 2V′/r. For $$r^n$$ in space: $$n(n-1)r^{n-2} + 2n\,r^{n-2} = n(n+1)\,r^{n-2}$$. This is 0 for n = 0, which is a constant, and for n = −1. So 1/r.

(e) Each fixed charge gives an energy k/r, with r measured from this charge. Its Laplacian is 0 everywhere outside the charge, by (d). A Laplacian of a sum is the sum of the Laplacians. So the whole energy V has $$V_{xx} + V_{yy} + V_{zz} = 0$$ in empty space, however many charges there are. If one of the three is positive, another one must be negative. The charge can be held in one direction, and it runs away in another. (If all three are 0, one needs a better argument. Lesson 16.5 brings it.)

**Check.** (d) in the plane: for ln r, V′ = 1/r and V″ = −1/r², so V″ + V′/r = 0. That is Problem 4(d). ✓

**Answer:** (a) By the product rule. (b) 1/r in the plane, 1/r² in space. (c) Flow through a ring or shell, compared with the next one. (d) n = 0 and n = −1. (e) The energy of each charge is k/r, its Laplacian is 0, and sums of such energies have the Laplacian 0 as well.

</details>

**13.** A field has the slopes $$J = \begin{pmatrix} 3 & -1 \\ 5 & 1 \end{pmatrix}$$ at some place.

- (a) Find divergence and curl, and split J into growing, turning and stretching.
- (b) Somebody has laid their axes in another direction, turned by the angle α. By lesson 12.10 they find the matrix $$R^{\mathsf T} J R$$ in place of J, where R is the rotation. Show that they find the same divergence and the same curl.
- (c) What do they find for the stretching part? Is there anything about it that stays the same?
- (d) How fast does a short line between two floats grow, if it has the best direction for growing? And in the worst direction? (Lesson 12.14: ask the eigenvalues.)
- (e) How fast do these two directions let the area grow, taken together? Compare with (a).

<details class="check" markdown="1">
<summary>Solution</summary>

(a) div = 3 + 1 = 4. curl = 5 + 1 = 6. So

$$J = \begin{pmatrix} 2 & 0 \\ 0 & 2 \end{pmatrix} + \begin{pmatrix} 0 & -3 \\ 3 & 0 \end{pmatrix} + \begin{pmatrix} 1 & 2 \\ 2 & -1 \end{pmatrix}$$

(b) Take the three parts one by one. The first is 2 times the unit matrix, and $$R^{\mathsf T}(2I)R = 2R^{\mathsf T}R = 2I$$. The second is 3 times a rotation by 90 degrees. In the plane two rotations can be exchanged, so $$R^{\mathsf T}$$ and R meet and cancel. It stays as it is. The third remains symmetric, and its trace remains 0 (lesson 12.10). So it adds nothing to divergence or curl. Both stay the same.

(c) Its entries change. With a on the diagonal and b beside it, the pair (a, b) turns by the angle 2α. But a² + b² = 5 stays the same. So the *strength* of the stretching, √5, is a property of the field, and the direction in which it stretches is one too.

(d) For a short line in the direction **n** the turning part gives nothing, because it moves the end across the line. The rest is **n** · S**n** with S = $$\begin{pmatrix} 3 & 2 \\ 2 & 1 \end{pmatrix}$$. The largest and smallest value are the eigenvalues of S: 2 ± √5. So 4.24 per second at best, and −0.24 at worst: such a line gets shorter, although the patch as a whole grows.

(e) 4.236 − 0.236 = 4. That is the divergence. The two directions are at right angles, and the shares by which length and width grow are added.

**Check.** (d): the product of the eigenvalues is (2 + √5)(2 − √5) = 4 − 5 = −1, and det S = 3 − 4 = −1. ✓

**Answer:** (a) 4 and 6; the three matrices above. (b) Growing and turning are not changed by a rotation of the axes, and the third part has no divergence and no curl. (c) Other entries, but the same a² + b² = 5. (d) 4.24 and −0.24 per second. (e) Together 4, the divergence.

</details>

## In a paper

Jos Stam, "Stable Fluids", *Proceedings of SIGGRAPH 99*, 1999.

**The task.** Smoke on a screen should curl and swirl like real smoke, and it should answer at once when somebody moves the mouse. The laws of flowing water and air had been known for more than 150 years. But the programs that solved them in small steps had a bad habit. If the steps were too long, the numbers "blew up", and the smoke flew off the screen. Stam's method cannot blow up, however long the steps are. Nearly every swirl of smoke in a computer game since then has something of it.

**The idea.** Do the parts of the law one after the other: push, carry along, rub, and *repair*. The repair is what this lesson is about. After the first three, the field is no longer free of sources. Somewhere air would pile up. So one asks: which field of slopes must be taken away, so that the divergence becomes 0?

**Count along.** The law consists of two lines. **u** is the velocity, p the pressure, ρ the density, ν the friction in the fluid, and **f** a push from outside:

$$\nabla\cdot\mathbf u = 0 \tag{1}$$

$$\begin{aligned} \frac{\partial\mathbf u}{\partial t} = {}& -(\mathbf u\cdot\nabla)\mathbf u - \frac1\rho\nabla p \\[4pt] &+ \nu\nabla^2\mathbf u + \mathbf f \end{aligned} \tag{2}$$

You can read all of it now. The first line says that nothing is made and nothing is lost. In the second, **u** · ∇ is the change that a drifting fish feels (Problem 5). The fluid is pushed from high to low pressure. And ∇²**u**, taken for each part of the arrow, compares a place with its neighbours: friction makes the slow ones faster and the fast ones slower.

For the repair the paper uses an old theorem:

> A mathematical result, known as the Helmholtz-Hodge Decomposition, states that any vector field **w** can uniquely be decomposed into the form: **w** = **u** + ∇q, where **u** has zero divergence: ∇ · **u** = 0 and q is a scalar field. Any vector field is the sum of a mass conserving field and a gradient field.

That is its formula (3). Take the divergence on both sides. The part of **u** drops out, and there remains formula (4):

$$\nabla\cdot\mathbf w = \nabla^2 q$$

The left side is known. So one looks for a height q whose Laplacian is given at each place. On a grid this is Problem 9: one equation for each cell, "sum of the neighbours minus four times the middle is so and so much". Then **u** = **w** − ∇q.

**Work it.** Four questions, with paper and pencil:

- (a) Take **w** = (x − y, x + y). Find its divergence, then a height q with this Laplacian that looks the same from all sides, and then **u**. Which two friends has the field been taken apart into?
- (b) For the same **w** try q = x². Is this also a correct split? What does that do to the word "uniquely"?
- (c) Now the grid. The appendix of the paper calculates the divergence in a cell as half the difference between the right and the left neighbour (the width of a cell is 1), the Laplacian as "right plus left minus twice the middle", and the slope of q again as half the difference of the neighbours. Take a row of four cells that is closed to a ring. The first cell has the wind 4 along the ring, the others have 0. Do one repair. (Choose q so that its sum is 0.)
- (d) Find the divergence of the result. What do you notice?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) div **w** = 1 + 1 = 2. A height that looks the same from all sides and has the Laplacian 2 is q = ½(x² + y²), by Problem 4(a). Its gradient is (x, y). So **u** = (x − y, x + y) − (x, y) = (−y, x). The field has been taken apart into "straight out" and the wheel.

(b) q = x² has the Laplacian 2 too. Its gradient is (2x, 0), and what remains is **u** = (−x − y, x + y). Its divergence is −1 + 1 = 0. So this is a correct split as well. The two differ by a saddle, which is a gradient *and* has no divergence. It can stand on either side. "Uniquely" is true only if one also says what happens at the border. The paper does this in the next lines: for (4) it demands that the slope of q across the wall is 0. Then nothing goes through the wall, and the choice is gone.

(c) Divergence in the four cells: (0 − 0)/2 = 0, (0 − 4)/2 = −2, (0 − 0)/2 = 0, (4 − 0)/2 = 2. The equations for q: right plus left minus twice the middle must be 0, −2, 0, 2. The solution is q = (0, 1, 0, −1). Test the second cell: 0 + 0 − 2 = −2 ✓. The slopes: (1 − (−1))/2 = 1, (0 − 0)/2 = 0, (−1 − 1)/2 = −1, 0. So **u** = (4 − 1, 0, 0 + 1, 0) = (3, 0, 1, 0).

(d) The divergence of (3, 0, 1, 0) is (0, −1, 0, 1). *Half of it is still there.* On a ring a wind without sources would have to be the same everywhere: (1, 1, 1, 1). Another repair gives (2.5, 0, 1.5, 0), then (2.25, 0, 1.75, 0), and it all ends at (2, 0, 2, 0). By the paper's formula this has the divergence 0, because the formula never looks at the cell itself.

{% include figure.html name="wr-ring" caption="Four cells in a ring and their wind: before the repair, after one, after two, and in the end." %}

</details>

**What came out.** Pictures that moved in real time on a workstation of 1999, with steps "as large as the animator wishes". The four parts became the usual way to do this. And the paper is honest about the price: "The model would not be accurate enough for most engineering applications."

**Read closely.** Three things.

First, the caption of Figure 1. "The last projection step ensures that the field is divergent free after the entire simulation step." You have just done this step by hand, and half was left over. The reason is that divergence and slope look two cells wide, and the Laplacian looks only one cell wide. So the Laplacian of q is not quite the divergence of the slope of q, and *the identity div(∇q) = ∇²q, which is true for functions, is not true for these formulas on a grid*. How bad is it? For a wave that is n cells long the share sin²(π/n) is left over: 50 per cent for four cells, 15 for eight, 4 for sixteen. For wide swirls nobody sees it. The finest wave, up and down from cell to cell, is not touched at all.

Second, the version for a world without walls, where what leaves on the right comes in on the left. There the paper takes the field apart into waves, and for each wave the arrow is made exactly perpendicular to the direction in which the wave runs. That version has no such rest. *So one sentence of the paper is true for one of its two methods and only nearly true for the other.*

Third, the missing accuracy. The paper calls it "numerical dissipation": the flow comes to rest too soon. Where does it come from? In the step "carry along" the wind has to be taken from places between the cells, and there the program uses a mean of the neighbours. By Step 7 a mean of the neighbours is the old value plus a bit of Laplacian. And a bit of Laplacian in each step is friction. Nobody has ordered it. It comes with the averaging.

**Four things for a reader.**

- Read a formula with ∇ from the inside to the outside, and say at each step whether you hold a number or an arrow.
- If a theorem says "uniquely", look for the condition at the border. It often stands two lines further down.
- A law that holds for functions need not hold for its version on a grid. Try it on four cells.
- "Not accurate enough for engineers" is not a weakness of a paper. It tells you what it may be used for.

## In code

Optional. Nothing later depends on it.

The function `floats` is the experiment of Step 1. It lays four floats round a place, lets them drift for a hundredth of a second, and measures how much the area has grown and by how much the four have turned, in the mean. The two functions `div` and `curl` know nothing about floats. They only take differences of the field.

```python
"""Divergence and curl, measured with four floats and a cork."""

import math


def slopes(field, x, y, h=1e-4):
    """The four slopes P_x, P_y, Q_x, Q_y at one place."""
    (a, b), (c, d) = field(x + h, y), field(x - h, y)
    (e, f), (g, k) = field(x, y + h), field(x, y - h)
    w = 2 * h
    return (a - c) / w, (e - g) / w, (b - d) / w, (f - k) / w


def div(field, x, y):
    px, _, _, qy = slopes(field, x, y)
    return px + qy


def curl(field, x, y):
    _, py, qx, _ = slopes(field, x, y)
    return qx - py


def drift(field, x, y, time, n=200):
    """Where a float is after a while (middle of each step)."""
    h = time / n
    for _ in range(n):
        p, q = field(x, y)
        p, q = field(x + h / 2 * p, y + h / 2 * q)
        x, y = x + h * p, y + h * q
    return x, y


def floats(field, x, y, side=0.01, time=0.01):
    """Four floats and a middle: growth and turning per second."""
    s = side / 2
    first = [(s, s), (-s, s), (-s, -s), (s, -s)]
    mx, my = drift(field, x, y, time)
    last = []
    for a, b in first:
        u, v = drift(field, x + a, y + b, time)
        last.append((u - mx, v - my))
    size, turn = 0.0, 0.0
    for k in range(4):
        (a, b), (c, d) = last[k - 1], last[k]
        size += (a * d - b * c) / 2
        (a, b), (c, d) = first[k], last[k]
        turn += math.atan2(a * d - b * c, a * c + b * d) / 4
    return (size / side**2 - 1) / time, turn / time


FIELDS = {
    "straight out": lambda x, y: (x, y),
    "saddle": lambda x, y: (x, -y),
    "side wind": lambda x, y: (y, 0.0),
    "wheel": lambda x, y: (-y, x),
    "whirl, 1/r": lambda x, y: (-y / (x * x + y * y), x / (x * x + y * y)),
    "spring, 1/r": lambda x, y: (x / (x * x + y * y), y / (x * x + y * y)),
    "floats in the Gulf": lambda x, y: (-0.2 * x - 0.4 * y, 0.6 * x - 0.1 * y),
}

if __name__ == "__main__":
    print("at (1.2, 0.5)       growth     div    turning  curl/2")
    for name, field in FIELDS.items():
        grow, turn = floats(field, 1.2, 0.5)
        d, c = div(field, 1.2, 0.5), curl(field, 1.2, 0.5) / 2
        row = [round(v, 2) + 0.0 for v in (grow, d, turn, c)]
        print("{:18s} {:7.2f} {:7.2f} {:10.2f} {:7.2f}".format(name, *row))
```

It prints:

```text
at (1.2, 0.5)       growth     div    turning  curl/2
straight out          2.02    2.00       0.00    0.00
saddle                0.00    0.00       0.00    0.00
side wind             0.00    0.00      -0.50   -0.50
wheel                 0.00    0.00       1.00    1.00
whirl, 1/r            0.00    0.00       0.00    0.00
spring, 1/r           0.00    0.00       0.00    0.00
floats in the Gulf   -0.30   -0.30       0.50    0.50
```

Growing and divergence agree, and so do turning and half the curl. (The 2.02 in the first line is not an error of the method. During the hundredth of a second the patch gets larger, and the larger patch grows more.) Look at the last three lines before the floats: a wheel, a whirl and a spring. Only the first of these turns a cork, and none of them makes a patch grow.

**Your turn.** Program the repair of the paper on a ring of cells. Start with the wind 4, 0, 0, 0 and do it several times. Then take waves of different lengths and find out how much is left after one repair. In one dimension a wave has to vanish completely, because only a wind that is the same everywhere is free of sources.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.


def outflow(w):
    """The divergence on a ring of cells, as in the paper."""
    n = len(w)
    return [(w[(i + 1) % n] - w[i - 1]) / 2 for i in range(n)]


def heights(f):
    """q with q[i+1] + q[i-1] - 2 q[i] = f[i], found wave by wave."""
    n, q = len(f), [0.0] * len(f)
    for k in range(1, n):
        a = 2 * math.pi * k / n
        c = sum(f[j] * math.cos(a * j) for j in range(n)) / n
        s = sum(f[j] * math.sin(a * j) for j in range(n)) / n
        for i in range(n):
            q[i] += (c * math.cos(a * i) + s * math.sin(a * i)) / (
                2 * math.cos(a) - 2
            )
    return q


def project(w):
    """One projection step: take the slope of q away from w."""
    g = outflow(heights(outflow(w)))
    return [a - b for a, b in zip(w, g)]


u = [4.0, 0.0, 0.0, 0.0]
for step in range(4):
    print(f"after {step} steps:", *(f"{abs(v):6.3f}" for v in u))
    u = project(u)
print()
print("cells per wave    left after one step")
for m in (2, 3, 4, 6, 8, 16, 32):
    w = [math.cos(2 * math.pi * i / m) for i in range(m)]
    left = sum(a * b for a, b in zip(w, project(w)))
    left /= sum(a * a for a in w)
    print(f"{m:8d} {100 * left:19.1f} per cent")
```

```text
after 0 steps:  4.000  0.000  0.000  0.000
after 1 steps:  3.000  0.000  1.000  0.000
after 2 steps:  2.500  0.000  1.500  0.000
after 3 steps:  2.250  0.000  1.750  0.000

cells per wave    left after one step
       2               100.0 per cent
       3                75.0 per cent
       4                50.0 per cent
       6                25.0 per cent
       8                14.6 per cent
      16                 3.8 per cent
      32                 1.0 per cent
```

The first part repeats what you did by hand. The second shows the share sin²(π/n). A wave of 32 cells loses 99 per cent in one step, and a wave of two cells loses nothing. If you see a fine pattern like a chessboard in somebody's smoke, you now know where it lives.

</details>
