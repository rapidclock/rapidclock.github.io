---
title: "Partial Differential Equations"
description: "A roast of 6 centimetres is done after 65 minutes. How long does one of 12 centimetres need? Twice as long, says the cookbook, and serves it raw. You will cook it on paper, with a pencil and nothing but means of neighbours, and find out why the answer is four times. The same thought explains the tone of a guitar, the drying of a floor, the spread of an animal over Europe, a haystack that sets itself on fire, and a famous mistake about the age of the Earth. In all of them the unknown is a whole curve that changes, and the law looks at one thing only: how strongly the curve is bent. The paper cleans a picture without washing away its edges."
level: Advanced
time: 5 h
math: true
prereqs:
  - /math/differential-equations/solving-by-steps/
  - /math/multivariable-calculus/partial-derivatives/
  - /math/integral-calculus/trigonometric-integrals-and-substitutions/
next:
  - /math/differential-equations/from-words-to-an-equation/
---

## The problem

A flat roast, 6 centimetres thick, comes out of the refrigerator with 10 degrees. It goes into a steam oven of 80 degrees. After 65 minutes it has 60 degrees in the middle, and it is perfect.

For the big family party the butcher cuts the same roast twice as thick, 12 centimetres. The cookbook gives the time *per kilogram*. Twice the weight, twice the time. So after 130 minutes the roast stands on the table, thirteen people sit round it, and in the middle it has 38 degrees.

{% include figure.html name="he-profile" caption="The temperature across the thin roast, from face to face, at five moments. The middle hardly notices anything for the first ten minutes." %}

How long would it have needed? Try to answer it with the tools that you have, and you get stuck at once. How quickly the middle gets warm depends on how warm it is one centimetre further out. That in turn depends on how warm it is another centimetre further out. Everything in the roast changes at the same time, and every place waits for its neighbour.

Until now the unknown was a number that changes, or two or three of them. Now the unknown is *a whole curve that changes*. Its law speaks of two kinds of slope at once: how it changes with time at one place, and how it changes from place to place at one moment. Such a law is called a **partial differential equation**, because the slopes in it are partial derivatives.

That sounds like a new and much harder subject. In fact, three laws of this kind carry a large part of physics, and all three look at the same thing: how strongly the curve is bent. You have nearly everything that you need. We begin with a pencil and a roast.

## Building the idea

### Step 1: A place looks only at its two neighbours

Cut the roast in thought into slices 1 centimetre thick. The heat comes in through the two large faces. (The rim is far away from most of the meat, and we leave it out.) Between two slices heat flows from the warm one to the cold one, and *twice the difference gives twice the flow*. This is all the physics that there is. Joseph Fourier built a whole book on it in 1822.

Take a slice with the temperature T. Its left neighbour has A, its right neighbour has B. In a short time a certain share r of each difference comes across:

$$\begin{aligned} \text{change of } T &= r\,(A - T) + r\,(B - T) \\[4pt] &= 2r\left(\frac{A+B}{2} - T\right) \end{aligned}$$

Look at the bracket. It is *the mean of the two neighbours, minus yourself*. So a place that is colder than the mean of its neighbours gets warmer. A place that is warmer than this mean gets colder. And a place that lies exactly at the mean stays as it is, even if it is very hot on the left and very cold on the right. As much heat leaves it as comes in.

In the words of lesson 15.2, each place is a **follower**. It runs after the mean of its two neighbours. And those run after theirs.

{% include figure.html name="he-slice" caption="Three slices. The one in the middle gets a share of the left difference and loses a share of the right one. Dashed: the mean of the two neighbours, which it runs after." %}

### Step 2: Cook on paper

How large is r? It depends on the meat, on how thick the slices are and on how long we wait. For slices of 1 centimetre and a wait of 6 minutes it is ½. (Step 4 shows how to find this.) That is a lucky number, for with r = ½ the law becomes

$$\text{new } T = \text{mean of the two neighbours}$$

Now you can cook with a pencil. The faces have 80 degrees all the time, the steam takes care of that. The roast is the same on both sides, so half of it is enough:

| min | face | 1 cm | 2 cm | middle |
| --- | --- | --- | --- | --- |
| 0 | 80 | 10 | 10 | 10 |
| 6 | 80 | 45 | 10 | 10 |
| 12 | 80 | 45 | 27.5 | 10 |
| 18 | 80 | 53.8 | 27.5 | 27.5 |
| 24 | 80 | 53.8 | 40.6 | 27.5 |
| 30 | 80 | 60.3 | 40.6 | 40.6 |
| … | | | | |
| 60 | 80 | 68.9 | 63.4 | 57.9 |
| 66 | 80 | 71.7 | 63.4 | 63.4 |

Take a pencil and fill in the four lines that are missing. (The neighbours of the middle are the two places at 2 centimetres, one on each side. They are equal, so the middle takes over their value.) It takes two minutes, and you will never again forget what this equation says.

The middle passes 60 degrees a little after one hour. The real roast took 65 minutes. And you see how the heat works its way in: in this table the middle does not know for twelve minutes that it is in an oven.

### Step 3: Twice as thick is four times as long

Now the thick roast. Cut it into six slices as well. They are 2 centimetres thick now. If only r is ½ again, then *every line of the table is right for the thick roast too*. Only the clock on the left is another one. How long does one line take now?

There are two reasons why it takes longer, and each of them gives a factor of 2:

- The same difference of temperature now stretches over twice the distance. The slope is half as steep, and half as much heat flows.
- Each slice holds twice as much meat, and so it needs twice as much heat for each degree.

Together this is a factor of 4. A line of the table takes 24 minutes instead of 6. So the thick roast needs 4 · 65 = 260 minutes, *four hours and twenty minutes*. It came out of the oven at half time.

{% include figure.html name="he-two" caption="Two roasts, each cut into six slices. The same numbers go through both, but in the thick one each line of the table takes four times as long." %}

This is the most useful sentence of the lesson: **the time grows with the square of the thickness.** It holds in all directions at once. If a roast is twice as long, twice as wide and twice as high, it has eight times the weight and needs four times the time. And if it is only twice as *long*, with the same thickness, it has twice the weight and needs the same time. In both cases "minutes per kilogram" is wrong. *Measure the thickness, not the weight.*

One condition is hidden in this. Our faces had 80 degrees from the first moment on, because steam gives off its heat at once. A biscuit that cools in the room is another case, and so is the tea of lesson 10.15. There the surface lets the heat through so slowly that the inside has time to even out. Twice as thick then means twice as much biscuit behind each square centimetre of surface, and so only *twice* the time. A roast in the dry air of an ordinary oven lies between the two. So ask first where the heat has to wait: inside the thing, or at its surface. The square belongs to the inside.

Read the other way round: in four times the time, heat gets only twice as far.

### Step 4: From slices to a law

Slices are only a help. Make them thinner and thinner. With the width Δx the two neighbours have, by the second-order formula of lesson 11.4,

$$\begin{aligned} A &= T - T_x\,\Delta x + \tfrac12 T_{xx}\,\Delta x^2 - \dots \\[4pt] B &= T + T_x\,\Delta x + \tfrac12 T_{xx}\,\Delta x^2 + \dots \end{aligned}$$

(As in lesson 13.5, a small letter below means a partial derivative: $$T_{xx}$$ is the second derivative along the place.) In A + B − 2T the slopes cancel, and $$T_{xx}\,\Delta x^2$$ is left. So the mean of the neighbours minus yourself is *the bend of the curve*, up to a factor. If the wait is h, the rate is $$\frac{r\,\Delta x^2}{h}\,T_{xx}$$. The factor in front must not depend on how we cut, so it is a property of the meat. It is called D, the **diffusivity**:

$$T_t = D\,T_{xx}$$

This is the **heat equation**. For meat D is about 5 square centimetres per hour, nearly the same as for water, because meat is mostly water. Now you can find r yourself: r = Dh/Δx² = 5 · 0.1/1 = ½ for six minutes and one centimetre.

You have met this equation before. In Problem 8 of lesson 13.2 the summer went down into a cellar, and D for the soil was 0.05 square metres per day. Say it in words:

> The temperature at a place rises at a rate that is D times the bend of the curve at this place.

In a valley the curve bends upwards, so the valley fills up. On a hill it bends downwards, so the hill is worn down. A straight slope, *however steep*, does not change at all. A lot of heat flows through it, but nothing stays.

{% include figure.html name="he-bend" caption="A curve of temperature at one moment. The arrows show where it goes next. They are long where the bend is sharp, and there is none on the straight slope, although it is the steepest part." %}

From this follows something that you can use as a watchman. The top of a hill always sinks. *So no place ever gets hotter than the hottest one at the beginning or at the edge.* This is called the **maximum principle**, and the same is true for the lowest.

What must be given, so that there is one answer? For an ordinary equation it was one starting value. Here it is a whole **starting curve**, and in addition, *for all times, what happens at the two ends*. Either the ends are held at a temperature, as by the steam, or they are sealed, so that nothing flows through. Then the slope there is 0. These are the **boundary conditions**.

### Step 5: A shape that keeps its form

Pencil and slices give numbers. We want a formula. First take away the state of rest. In the end the whole roast has 80 degrees, so let u = 80 − T be what is *still missing*. At the start u = 70 everywhere, and at the faces u = 0 all the time. A constant has no slope and no bend, so u follows the same law, $$u_t = D\,u_{xx}$$.

Now remember lesson 15.6. There we looked for mixtures that keep their proportions, because each of them has a single clock. Here we look for *a shape that keeps its form and only gets lower*. In such a shape every place loses the same share per hour. By the law, the loss is D times the bend. So we need a curve whose bend at every place is the same negative multiple of its height.

You know one. The second derivative of sin kx is −k² sin kx. And it must be 0 at both faces, so a whole number n of half waves must fit into the thickness L: kL = nπ. This gives the **pure shapes**

$$u = \sin\frac{n\pi x}{L} \cdot e^{-D(n\pi/L)^2\,t}$$

Each fades with a clock of its own, L²/(n²π²D). For the thin roast:

| half waves n | 1 | 2 | 3 | 5 |
| --- | --- | --- | --- | --- |
| clock in minutes | 43.8 | 10.9 | 4.9 | 1.8 |

*Fine ripples die quickly, because they are bent sharply.* The broad hump stays longest. And in the clock you see the square of the thickness again.

{% include figure.html name="he-shapes" caption="The shapes with one, three and five half waves at the start and 5 minutes later. The fifth has nearly gone, the third is down to a third, the first has hardly begun." %}

### Step 6: Every start is a sum of pure shapes

The roast does not start with a sine. It starts with u = 70 everywhere. But the law is linear: if two curves follow it, their sum follows it as well. So we write the start as a sum of pure shapes:

$$\begin{aligned} 70 = 89.1\,\Big(&\sin\frac{\pi x}{L} + \frac13\sin\frac{3\pi x}{L} \\[4pt] &+ \frac15\sin\frac{5\pi x}{L} + \dots\Big) \end{aligned}$$

(The number is 70 · 4/π. The next section shows how to find it. That *every* reasonable start can be written like this is a great discovery, and a good part of Stage 17 is about it.) Now each part goes its own way, with its own clock. In the middle the sines are 1, −1, 1, …, so there

$$\begin{aligned} u = 89.1\,\Big(&e^{-t/43.8} - \frac13\,e^{-9t/43.8} \\[4pt] &+ \frac15\,e^{-25t/43.8} - \dots\Big) \end{aligned}$$

When is the middle at 60 degrees? Then 20 are missing. After an hour the second term is smaller than 0.001, so *one term is enough*:

$$\begin{aligned} 89.1\,e^{-t/43.8} &= 20 \\[4pt] t &= 43.8 \cdot \ln 4.455 \\[4pt] &= 65.4 \text{ minutes} \end{aligned}$$

There is the recipe. For the thick roast the clock is four times as long, 175 minutes, and t = 262 minutes.

At the very beginning one term is not enough. At t = 0 it would say that 89 degrees are missing in the middle, and that the meat has −9 degrees. The more recent the start, the more terms you need.

{% include figure.html name="he-sum" caption="What is missing at the start (a flat line at 70), built from 1, 3 and 15 pure shapes. Right: the same three sums after 20 minutes. They can hardly be told apart." %}

### Step 7: If the bend gives a kick

Now a guitar string. Cut it in thought into short pieces, and look at one of them with its two neighbours. Each neighbour pulls at it, along the string. If the three lie on a straight line, the two pulls cancel. If the string is bent there, they do not cancel, and the piece is pulled *towards the mean of its neighbours*. It is the same bracket as in the roast.

But a pull is a force, and a force does not give a speed. It gives an acceleration. So this time the bend decides about the *second* derivative with respect to time:

$$u_{tt} = c^2\,u_{xx}$$

This is the **wave equation**. In lesson 13.2 you saw that every wave F(x − ct) that runs with the speed c follows it, and every one that runs the other way as well. For a string c² is the tension divided by the mass per metre.

The pure shapes are the same as before. In sin kx every place has the bend −k² times its height. So every place now obeys u″ = −(ck)²u, and that is the free swing of lesson 15.3, with the frequency ω = ck for all of them:

$$u = \sin\frac{n\pi x}{L} \cdot \cos\frac{n\pi c\,t}{L}$$

The whole string swings in step, and the n − 1 places in between where the sine is 0 never move. This is a **standing wave**, and such a resting place is a **node**. It does not fade, and it makes n · c/(2L) swings per second: twice, three times, four times as many as the first. *That is why a string has a tone and not a noise.* All its shapes come back together after the time 2L/c.

And it does not contradict the running waves. By lesson 6.8, 2 sin kx cos ωt = sin(kx − ωt) + sin(kx + ωt): a standing wave is two equal waves that run against each other.

{% include figure.html name="he-hump" caption="The same hump under two laws. Left the heat equation: it sinks and gets broader, and it forgets its form. Right the wave equation: it splits into two halves that run away and keep their form." %}

### Step 8: The same law for a crowd

A drop of ink falls into still water. Each little part of it is pushed about by the water, to the left as often as to the right. Look at two thin slices, one with many parts and one with few. From each slice the same *share* wanders over to the other. But a share of many is more than a share of few. So on balance something moves from the full slice to the empty one, and twice the difference gives twice the flow. *Nobody wants to go there. There are only more on one side who can leave.*

This is Fourier's sentence once more, with "number" instead of "heat". So the concentration c follows

$$c_t = D\,c_{xx}$$

and now it is called the **diffusion equation**. If everything starts at one point, the solution is the bell of lesson 13.13 with σ² = 2Dt. It is the square again: ten times as far needs a hundred times as long. A scent in still air has D = 0.1 cm² per second. For σ to be 5 metres it would need

$$t = \frac{\sigma^2}{2D} = \frac{500^2}{0.2} = 1{,}250{,}000 \text{ s}$$

That is two weeks. If you smell the coffee from the kitchen after a minute, the air has carried it, and not the diffusion.

And when everything has come to rest? Then the bend is 0 everywhere, and between two held ends the curve is a straight line. In a plate there are two bends, and at rest $$T_{xx} + T_{yy} = 0$$. This is **Laplace's equation**. It says that every place is the mean of its neighbours, as in the block of concrete in Problem 8 of lesson 12.6.

Put the three side by side:

| law | bend gives | n half waves |
| --- | --- | --- |
| $$u_t = D\,u_{xx}$$ | the rate | fade n² times as quickly |
| $$u_{tt} = c^2\,u_{xx}$$ | a pull | swing n times as fast |
| $$u_{xx} = 0$$ | no bend | a straight line |

{% include viz.html type="function-plot" family="bender" caption="A curve under the heat equation or the wave equation. Choose the law and the start, and let the time run. The height is what is too much or too little against the state of rest. The arrows show which way each place goes next, the longer the faster. The thin curve is the first pure shape alone." %}

*Try it:* choose "heat" and "one warm spot", and move the time slowly. The spot is gone soon, and then the curve is the thin one. Now change to "wave". The spot runs to both ends, is thrown back upside down, and at the time 1 (once there and back) the start is back again. Then take "cold all over" with 1, 3 and 15 shapes at the time 0.

## Where the formula comes from

**The balance.** Let q be the heat that flows to the right through one square centimetre per hour. Fourier's sentence is q = −K $$T_x$$, with the conductivity K of the material. The minus says: downhill. A slice from x to x + Δx gets q(x) and loses q(x + Δx). The difference is −$$q_x$$ Δx = K $$T_{xx}$$ Δx. To make this slice one degree warmer it needs C Δx, where C is the heat for one cubic centimetre and one degree. Divide, and Δx cancels:

$$T_t = \frac{K}{C}\,T_{xx}$$

So D = K/C. A material passes a change on quickly if it conducts well *or* if it can store little.

**The pull on a string.** Let S be the tension, the force with which the string pulls along itself, and m the mass of one metre. The string stands only a little off its line. Then the part of S that points to the side is S times the slope, S $$u_x$$, because for small angles the sine and the slope are nearly the same (lesson 6.14). A piece from x to x + Δx is pulled to one side by its right neighbour with S $$u_x$$ at x + Δx, and to the other side by its left neighbour with S $$u_x$$ at x. The difference is S $$u_{xx}$$ Δx. A force is mass times acceleration, and the mass of the piece is m Δx. Divide, and Δx cancels:

$$u_{tt} = \frac{S}{m}\,u_{xx}$$

So c² = S/m. A tighter string is quicker and sounds higher, a heavier one is slower and sounds lower. That is why the low strings of a guitar are wound with wire.

**Separating the variables.** How does one find the pure shapes without guessing? Try a product u = X(x) · G(t), a form times a height. Put it into $$u_t = D\,u_{xx}$$ and divide by D · X · G:

$$\frac{G'}{D\,G} = \frac{X''}{X}$$

The left side knows only the time. The right side knows only the place. Move along the roast at one moment: the left side can not change, so the right side does not change either. *Both are the same constant.* The partial equation has fallen apart into two ordinary ones. This is the method of **separation of variables** for partial differential equations.

Could the constant be positive, or 0? Then X would be a mixture of $$e^{mx}$$ and $$e^{-mx}$$, or a straight line. Such a curve passes through 0 at most once, unless it is 0 everywhere. But we need 0 at both faces. So the constant is negative, −k², and X = a cos kx + b sin kx. At x = 0 only the sine is 0, so a = 0. At x = L we need sin kL = 0, so kL = nπ. *The ends choose the shapes.* And from G′ = −Dk²G comes the fading. For the wave equation the left side is G″/(c²G), and G″ = −(ck)²G gives the swing.

And if the edge is not held, but goes up and down with the seasons? Then take $$G = e^{i\omega t}$$. The two sides are iω/D, so X″ = (iω/D)X, and $$X = e^{-px}$$ with p² = iω/D. That is the winter that goes down to the water pipe in Problem 9 of lesson 7.9.

**How much of each shape?** Let the start be f(x) = $$b_1$$ sin(πx/L) + $$b_2$$ sin(2πx/L) + … To find $$b_m$$, multiply both sides by the shape m and integrate from 0 to L. By lesson 10.7, the product of two different shapes has the mean 0, and only a shape with its own likeness gives the mean ½. So all terms vanish except one, and $$\int_0^L f \sin\frac{m\pi x}{L}\,dx = b_m \cdot \frac L2$$:

$$b_m = \frac2L\int_0^L f(x)\,\sin\frac{m\pi x}{L}\,dx$$

(The shapes stand at right angles to each other, in the sense of lesson 12.13, and $$b_m$$ is a projection.) For the flat start f = 1 the integral is L(1 − cos mπ)/(mπ). It is 0 for even m, and for odd m we get $$b_m$$ = 4/(mπ). This is the 4/π from Step 6.

**The bell, and the frost of lesson 10.14.** Take $$c = \frac{1}{\sqrt{4\pi Dt}}\,e^{-x^2/(4Dt)}$$. Differentiate once by t and twice by x:

$$\begin{aligned} c_t &= \left(\frac{x^2}{4Dt^2} - \frac{1}{2t}\right)c \\[4pt] c_{xx} &= \left(\frac{x^2}{4D^2t^2} - \frac{1}{2Dt}\right)c \end{aligned}$$

So $$c_t = D\,c_{xx}$$. It is the bell with σ² = 2Dt.

Now the ground of lesson 10.14. It has 10 degrees at every depth, and on the first of January its surface jumps to −10 and stays there. Think of a second ground above the surface, a mirror of the first, that is as much colder than −10 as the real one is warmer: −30. Where they touch, it stays at −10 for ever, by symmetry. At the start the whole curve is one jump of 40 degrees. The slope $$T_x$$ follows the heat equation too (differentiate the equation by x), and it starts as a single spike with the total of 40. So it is 40 times the bell. Add up the slopes from the surface down:

$$T = -10 + 40\int_0^x \frac{e^{-s^2/(4Dt)}}{\sqrt{4\pi Dt}}\,ds$$

With $$v = s/\sqrt{4Dt}$$ this is the formula of lesson 10.14, and with D = 0.05 square metres per day the root there is √(0.2t).

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** What comes in less what goes out, and flow downhill in proportion to the slope: that gives $$u_t = D\,u_{xx}$$. If the bend is a force, it gives $$u_{tt} = c^2u_{xx}$$. Take away the state of rest. Put in form times height, and both sides are the same constant. The ends choose how many half waves fit. Each shape fades with the clock 1/(Dk²), or swings with the frequency ck. Add them up so that the start is right. And for a first answer: time = length²/D, times a number that you find once.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Where to pluck a string

The A string of a guitar is 65 centimetres long between its two ends and swings 110 times per second. A player pulls it 4 millimetres to the side and lets go. Plucked in the middle it sounds round and soft. Plucked near the bridge, where the strings end, it sounds bright and thin. It is the same string with the same pitch.

**Asked.** How fast do waves run on this string? How much of each pure shape is in the tone if one plucks in the middle, and how much if one plucks 13 centimetres from the bridge, at one fifth?

**Plan.** The string follows $$u_{tt} = c^2u_{xx}$$ with both ends held. At the start it is at rest and has the form of a triangle. So write the triangle as a sum of the shapes sin(nπx/L). Each of them then swings for itself.

**Work.** *The speed.* The first shape makes c/(2L) swings per second. So c = 2 · 0.65 · 110 = 143 metres per second.

*The triangle.* Let it have its corner at x = a with the height H. Its slope is H/a up to the corner and −H/(L − a) after it. Write k for nπ/L. We need $$\int_0^L f \sin kx\,dx$$. Integrate by parts once. The end terms vanish, because f is 0 at both ends:

$$\int_0^L f\,\sin kx\,dx = \frac1k\int_0^L f'\cos kx\,dx$$

Now f′ is constant on each piece. The integral of cos kx is (sin kx)/k. It is 0 at both ends and (sin ka)/k at the corner. So

$$\begin{aligned} \int_0^L f'\cos kx\,dx &= \left(\frac Ha + \frac{H}{L-a}\right)\frac{\sin ka}{k} \\[4pt] &= \frac{HL}{a(L-a)} \cdot \frac{\sin ka}{k} \end{aligned}$$

Multiply by 1/k and by 2/L, and put in k = nπ/L. With p = a/L:

$$b_n = \frac{2H}{\pi^2\,p(1-p)} \cdot \frac{\sin n\pi p}{n^2}$$

Only the last factor depends on n. Compared with the first shape:

| n | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| p = ½ | 1 | 0 | −0.11 | 0 | 0.04 |
| p = ⅕ | 1 | 0.40 | 0.18 | 0.06 | 0 |

**Close.** In the middle all even shapes are missing, and the third has only a ninth of the first. At one fifth the second and the third are strong. This is the bright sound. *And at one fifth the fifth shape is missing.* Look at the factor sin nπp: it is 0 when the shape n has a node exactly where the finger is. You can not wake a shape by pulling it at a place where it does not move. In the same way a finger that lightly touches the string in the middle kills all shapes except those with a node there, and the tone jumps up an octave.

One thing more. The heat equation would wipe out the corner in a moment. The wave equation keeps it: the corner splits into two and runs along the string at 143 metres per second. In real strings the shapes do fade, the high ones first. So the bright sound becomes soft by itself after a second or two. The law has left out the friction.

{% include figure.html name="he-pluck" caption="The plucked string and its first five shapes. Plucked in the middle, and plucked at one fifth." %}

### Example 2: Your move. The floor that never dries

A new house gets a floor of wet cement, 5 centimetres thick, on a plastic sheet. The parquet may only be laid when the floor is dry. A rule of the trade says: *one day for each millimetre up to 50, and two days for each millimetre above.* So it takes 50 days. The neighbours have pipes for heating in the floor, and theirs is 7.5 centimetres thick.

Water moves through cement by diffusion. Let u be the moisture above the state of rest. At the top u = 0, for the air carries everything away. At the start u = 1 everywhere. The floor counts as dry when u = 0.1 at the wettest place.

- (a) At the bottom lies the sheet. What does it demand from the curve there?
- (b) Which shapes sin kx fit, if x is counted from the top? What is the longest clock?
- (c) Find D, if the rule is right for 50 millimetres.
- (d) What does the law say for 75 millimetres, and for 100? What does the rule say?
- (e) When has half of all the surplus water gone? What does this mean for a builder who is in a hurry?

<details class="check" markdown="1">
<summary>Part (a): a sealed end</summary>

No water gets through the sheet. The flow is −D $$u_x$$, so $$u_x = 0$$ at the bottom: the curve arrives there *level*.

</details>

<details class="check" markdown="1">
<summary>Part (b): quarter waves</summary>

The slope of sin kx is k cos kx, and at x = L it must be 0. So kL = π/2, 3π/2, 5π/2, … A quarter of a wave fits, then three quarters, and so on. The longest clock is

$$\frac{1}{Dk^2} = \frac{4L^2}{\pi^2 D}$$

It is the clock of a floor of the thickness 2L that dries on both sides. That is no accident. Put a mirror under the floor. Then you have such a floor, and through its middle nothing flows, because it is the same on both sides.

{% include figure.html name="he-floor" caption="The floor on its sheet (solid), and its mirror image (dashed). Together they are a floor of double thickness that dries on both sides." %}

</details>

<details class="check" markdown="1">
<summary>Part (c): the number for the cement</summary>

By the mirror, the bottom is the middle of the double floor, so one term gives u = (4/π) $$e^{-t/\text{clock}}$$. With u = 0.1 at t = 50 days: clock = 50/ln 12.73 = 19.65 days. So

$$D = \frac{4 \cdot 5^2}{9.87 \cdot 19.65} = 0.516 \text{ cm}^2 \text{ per day}$$

</details>

<details class="check" markdown="1">
<summary>Part (d): the square against the rule</summary>

The square: 50 · 1.5² = 112.5 days, and 50 · 2² = 200 days. The rule: 50 + 2 · 25 = 100 days, and 50 + 2 · 50 = 150 days.

*The rule is the square, bent out of two straight pieces.* That is why it needs "two days for each millimetre above". A little beyond the bend it does no great harm. At 10 centimetres it is 50 days too short. And a rule with one single number of days per millimetre is wrong everywhere except at one thickness.

</details>

<details class="check" markdown="1">
<summary>Part (e): the first half is quick</summary>

The mean of a half wave is 2/π of its top. So the mean of u is (4/π)(2/π) $$e^{-t/19.65}$$ = 0.811 $$e^{-t/19.65}$$. It is ½ for t = 19.65 · ln 1.621 = 9.5 days.

(The next shape has lost nearly everything by then: its clock is a ninth.) Half of the water goes in 9 or 10 days, and the floor looks and feels dry at the top. *The surface says nothing about the bottom.* The parquet would close the lid, and the moisture from below would lift it in the following months. So one drills a small hole and measures below.

</details>

**Answer:** (a) $$u_x = 0$$. (b) k = π/(2L), 3π/(2L), …, and 4L²/(π²D). (c) 0.516 cm² per day. (d) 112.5 and 200 days, against 100 and 150. (e) After 9.5 days.

### Example 3: Off the usual path. Finer slices, and a roast of minus 7,270 degrees

A careful cook has done the table of Step 2 on a computer and finds the slices too coarse. "Half a centimetre is better than one," says the cook, and changes one number. The wait of 6 minutes stays as it was.

**Asked.** How warm is the thin roast after 24 minutes?

**The wrong turn.** The slices are now 0.5 centimetres thick, so r = Dh/Δx² = 5 · 0.1/0.25 = 2. The law is new T = T + r(A + B − 2T) = 2A + 2B − 3T. The first five places after each round:

| min | 0 | 0.5 cm | 1.0 cm | 1.5 cm | 2.0 cm |
| --- | --- | --- | --- | --- | --- |
| 0 | 80 | 10 | 10 | 10 | 10 |
| 6 | 80 | 150 | 10 | 10 | 10 |
| 12 | 80 | −270 | 290 | 10 | 10 |
| 18 | 80 | 1,550 | −1,390 | 570 | 10 |
| 24 | 80 | −7,270 | 8,410 | −4,470 | 1,130 |

**What went wrong.** The law is right, and the arithmetic is right too. Look at the first round. The slice at the face has 10 degrees, and the mean of its neighbours is 45. It ought to run after the 45. But with r = 2 it goes four times as far as the whole way: 10 + 4 · 35 = 150. It has shot past the goal, and by more than it was away before. In the next round it shoots back even further. *This is the exploding walk of lesson 15.9.* There a step had to be shorter than twice the quickest clock. Here the quickest clock belongs to the finest zigzag that the slices can show. If you make the slices finer, you allow finer zigzags, and they have quicker clocks.

**How to notice.** Use the watchman. *Nothing can get hotter than the steam.* The 150 in the second line is already impossible, and you do not have to wait for the minus signs. Neighbours with changing signs are the second mark.

**The right way.** A slice must not run past the mean of its neighbours. So 2r ≤ 1, or

$$h \le \frac{\Delta x^2}{2D}$$

For half a centimetre this is 0.25/10 hours, which is 1.5 minutes. *Twice as fine slices need four times as many steps*, and each step has twice as many slices. Eight times the work. With these steps the middle has 30.1 degrees after 24 minutes. The truth is 28.7. The 27.5 in the table of Step 2 looks even better, but that is luck. Every value there stands still for one round, and at 18 minutes, when the truth was 21.7, the table said 27.5 as well. Over the whole time the slices of one centimetre miss the middle by up to 6 degrees, those of half a centimetre by no more than 1.4.

**Close.** For a roast, eight times the work is nothing. For the weather or for a picture with a million points it is a lot. Then one asks at the end of the step instead of at its start, as with the greenhouse pane in lesson 15.9. That costs a system of equations in each round, but then no step is so long that the walk explodes. (Whether it is still *accurate* is another question. Calm is not the same as right.)

## What people get wrong

**Time per kilogram.** *How to notice:* try the rule on a case where you know the answer. A roast that is twice as long and equally thick needs the same time. A rule that gives another answer measures the wrong thing. Ask first which way the heat has to go, and how long this way is.

**Separating before the state of rest is taken away.** Someone puts T = X(x)G(t) with faces of 80 degrees. Then X(0)G(t) = 80 for all t, so G can not change at all. *How to notice:* put x = 0 into your product. If the end is not 0 there, a fading G is impossible. First find the state of rest, subtract it, and separate what is left.

**"It is steep, so it changes quickly."** The steepest place in the curve has the strongest flow. But the rate comes from the bend, and in the middle of a long straight slope it is 0. *How to notice:* say aloud what comes in and what goes out. If both are the same, nothing changes, however large they are.

**One term, too early.** The one-term formula says that the roast begins with −9 degrees in the middle. *How to notice:* put in t = 0, or compare with the second term. If Dt/L² is smaller than about 0.05, use the bell and its area instead, as for the frost in the ground, once for each face, and add up what the two do. (Below about 0.02 the nearer face alone is enough. The two do not know of each other yet.)

**Giving the spread a speed.** "The dye came 2 centimetres in the first day, so it will be 20 in ten days." It will be 6.3. *How to notice:* if somebody quotes a speed for something that spreads by chance or by conduction, ask over which time it was measured. The speed is large at first and falls for ever.

**Running it backwards.** "The picture was blurred by a law, so we follow the law back." Backwards each shape *grows* with its clock, and the finest ones grow fastest. A speck of dust becomes a pattern that covers everything. *How to notice:* change the last digit of one measured value and run it back once more. If the two pasts have nothing in common, you have asked for something that your measurement no longer contains (Problem 13).

**Too few conditions, or too many.** Without the ends the heat equation has no single answer. And a wave needs two starting curves, the form *and* the speed of each place, because its law has two derivatives in time. *How to notice:* ask at one place of the string: could it be moving up or down at this moment? If you can not say, a starting curve is missing.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** *Read the bend.* A long rod is warm in places. Here are the temperatures of eight neighbouring points at one moment. The law is new T = T + r(A + B − 2T) with r = ¼, where A and B are the neighbours.

| point | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T | 20 | 26 | 32 | 38 | 36 | 30 | 30 | 24 |

- (a) Which of the points 2 to 7 get warmer, which get colder, which stay? Say it before you calculate.
- (b) Calculate their new values.
- (c) At point 3 the heat flow is among the strongest in the rod. Why does nothing change there?
- (d) A colleague uses r = 0.75 and gets 32 for point 4. Is that possible? What is wrong with it all the same?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Compare each point with the mean of its neighbours. Points 2 and 3 lie on a straight slope: they stay. Point 4 is a top: colder. Point 5 has the mean 34: colder. Point 6 has the mean 33: warmer. Point 7 has the mean 27: colder.

(b) The change is ¼(A + B − 2T). Point 4: ¼(32 + 36 − 76) = −2, so 36. Point 5: ¼(38 + 30 − 72) = −1, so 35. Point 6: ¼(36 + 30 − 60) = 1.5, so 31.5. Point 7: ¼(30 + 24 − 60) = −1.5, so 28.5.

(c) From the right come 6 degrees' worth of heat, and to the left go 6. What comes in goes out.

(d) 38 + 0.75 · (−8) = 32. Correctly calculated. But the mean of the neighbours is 34. The point was warmer than its neighbours, and now it is colder than both of them were on average. It has run past its goal. With r above ½ the next rounds swing to and fro.

**Check.** Point 6 and point 7 have the same temperature, and one gets warmer and the other colder. So the temperature itself does not decide. ✓

**Answer:** (a) 6 gets warmer, 4, 5 and 7 colder, 2 and 3 stay. (b) 26, 32, 36, 35, 31.5, 28.5. (c) As much comes in as goes out. (d) r is larger than ½.

</details>

**2.** *Does it follow the law?* Put each function into $$u_t = D\,u_{xx}$$ and find the number a for which it is a solution.

- (a) u = x² + at
- (b) u = x³ + axt
- (c) $$u = e^{-x + at}$$
- (d) $$u = e^{-at}\,\sin 3x$$
- (e) u = sin(x − at). Can it be a solution? Of which other law of this lesson is it one?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$u_t = a$$ and $$u_{xx} = 2$$, so a = 2D. (A bowl fills up evenly. It is also the sentence "the mean square grows by 2Dt", which you know from the bell.)

(b) ax = D · 6x, so a = 6D.

(c) $$u_t = a u$$ and $$u_{xx} = (-1)^2 u$$, so a = D.

(d) −a = −9D, so a = 9D.

(e) $$u_t = -a\cos(x - at)$$ and $$u_{xx} = -\sin(x - at)$$. A cosine is not a multiple of a sine. So no a fits, except a = 0 and D = 0. A form that runs without fading is not a matter for the heat equation. But $$u_{tt} = -a^2\sin(x - at)$$, so it follows the wave equation with c = a.

**Check.** The unit of D is length² per time. In (a) x² and Dt fit together. In (b) x³ and D · x · t. ✓

**Answer:** (a) 2D. (b) 6D. (c) D. (d) 9D. (e) No. The wave equation with c = a.

</details>

**3.** *An egg from an ostrich.* A hen's egg of 60 grams is hard after 10 minutes in boiling water. An ostrich egg has about the same form and weighs 1,400 grams. A quail's egg weighs 12.

- (a) How long do the two others take?
- (b) What would a rule "so many minutes per gram" say?
- (c) Why can you do this without D, without the temperatures and without the formula for an egg?
- (d) Someone cuts the ostrich egg open and fries it as a flat cake of 1 centimetre. Which length counts now?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The time goes with length², and the weight with length³. So the time goes with weight to the power ⅔. For the ostrich the weight is 23.3 times as large: $$23.33^{2/3}$$ = 8.17, so 82 minutes. For the quail $$0.2^{2/3}$$ = 0.342, so 3.4 minutes.

(b) 233 minutes and 2 minutes. *Too long for the large one and too short for the small one.* A proportional rule that is right in the middle is wrong on both sides, in opposite directions.

(c) All three eggs follow the same law with the same D, and they have the same form and the same temperatures. Measure each length in egg lengths and each time in units of length²/D. Then all three are *one and the same problem*, with one answer.

(d) The thickness of the cake. The heat takes the short way.

**Check.** Cookbooks give about an hour and a half for an ostrich egg, and three to four minutes for a hard quail's egg. ✓

**Answer:** (a) 82 and 3.4 minutes. (b) 233 and 2 minutes. (c) The three problems are the same up to the units. (d) The thickness.

</details>

**4.** *A bar that gets warmer in ice.* A copper bar of 40 centimetres has its two ends in ice water of 0 degrees. For copper D = 1.1 square centimetres per second. At the start its temperature is

$$T = 60\,\sin\frac{\pi x}{40} + 20\,\sin\frac{3\pi x}{40}$$

- (a) What are the clocks of the two shapes?
- (b) How warm is the middle at the start and after 30 seconds?
- (c) When is the middle warmest, and how warm is it then?
- (d) No heat comes from outside. So how can the middle get warmer? Does this break the maximum principle?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 40²/(π² · 1.1) = 147.4 seconds, and a ninth of it, 16.4 seconds.

(b) In the middle the sines are 1 and −1. At the start 60 − 20 = 40 degrees. After 30 seconds

$$\begin{aligned} T &= 60\,e^{-0.2035} - 20\,e^{-1.832} \\[4pt] &= 48.95 - 3.20 = 45.75 \end{aligned}$$

(c) Write s for $$e^{-t/147.4}$$. Then T = 60s − 20s⁹. The derivative by s is 60 − 180s⁸, and it is 0 for s⁸ = ⅓. So t = 147.4 · (ln 3)/8 = 20.2 seconds, and T = 60 · 0.8717 − 20 · 0.2906 = 46.5 degrees.

(d) The start has two hills, with a hollow between them in the middle. The hills fill the hollow. The principle speaks of *the hottest place of all*. At a quarter of the length the start had 60 · 0.7071 + 20 · 0.7071 = 56.6 degrees, and 46.5 is well below.

**Check.** At the start the second derivative in the middle is proportional to −60 + 9 · 20 = 120. That is positive: a valley. ✓

**Answer:** (a) 147.4 s and 16.4 s. (b) 40 and 45.75 degrees. (c) After 20.2 s, 46.5 degrees. (d) The middle is a hollow between two warmer hills. No.

</details>

**5.** *A closed tube.* A glass tube of 10 centimetres is full of still water and closed at both ends. A drop of ink is put in at the left end. For the ink D = 0.000005 square centimetres per second.

- (a) What holds at the two ends? Which pure shapes fit?
- (b) One of the shapes does not fade. Which one, and what does this mean?
- (c) How long is the longest of the other clocks?
- (d) With c̄ for the mean concentration, the solution at the right end is c = c̄(1 − 2 $$e^{-t/\tau}$$ + 2 $$e^{-4t/\tau}$$ − …). When does the right end have 90 per cent of the mean?
- (e) You stir once, and the ink is drawn out into threads that are two tenths of a millimetre apart. How long does it take now?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Nothing flows through the ends, so $$c_x = 0$$ there. Sines are steep at x = 0. Cosines are level: cos(nπx/L) with n = 0, 1, 2, … is level at both ends.

(b) n = 0, the constant. It is the mean, and it stays because no ink gets out.

(c) L²/(π²D) = 100/(9.87 · 0.000005) = 2,026,000 seconds, or 23.5 days.

(d) 2 $$e^{-t/\tau}$$ = 0.1, so t = τ ln 20 = 23.45 · 2.996 = 70 days. (The next term is then 0.00001.)

(e) Now the ink has to go only to the middle between two threads, for there it meets the ink of the next one. (By symmetry nothing flows through this middle. It is like the closed end of a tube.) That is a tenth of a millimetre, a thousandth of the length of the tube. The time is a millionth: 2 seconds for the clock, and 6 seconds in all.

*That is what stirring does. It does not mix. It makes the ways short, and then diffusion mixes.*

**Check.** At t = 0 the right end has no ink: 1 − 2 + 2 − 2 + … swings between 1 and −1, with the mean 0. (In the sense of lesson 11.1 it has no sum. For every t > 0 it has one.) ✓

**Answer:** (a) $$c_x = 0$$, and cos(nπx/L). (b) n = 0, the mean, for no ink is lost. (c) 23.5 days. (d) After 70 days. (e) About 6 seconds.

</details>

### In the wild

**6.** *Three measurements against a law.* In the 1850s a company wanted to lay a telegraph cable through the Atlantic. A long cable swallows signals: it must first be charged. Let V be the voltage, ρ the resistance of a mile of the wire, and κ the charge that a mile takes up per volt.

- (a) The current is i = −$$V_x$$/ρ, and what flows into a piece and not out of it charges it: κ$$V_t$$ = −$$i_x$$. Which law follows, and what is D?
- (b) A cable through the Black Sea, 300 miles long, carried five words per minute. The Atlantic cable had to be six times as long. What does William Thomson's "law of squares" say for the same kind of cable?
- (c) Thomson's advice was a wire and a cover both six times as thick. κ depends only on the *ratio* of the two. What does this do?
- (d) Wildman Whitehouse, the electrician of the company, measured how long it took until the first trace of a signal came out: 0.08 seconds through 83 miles, 0.79 seconds through 498, and 1.42 seconds through 1,020. Find the exponent n in "time ∝ lengthⁿ" from the first pair and from the second pair.
- (e) He concluded that the law was false. Name two reasons why these numbers do not decide it.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A flow in proportion to a slope, and a balance. That is the heat equation, whatever it is that flows.

(a) $$V_t = \frac{1}{\rho\kappa}\,V_{xx}$$. So D = 1/(ρκ).

(b) Six times the length, 36 times the time: a word would need 7 minutes and 12 seconds instead of 12 seconds.

(c) A wire that is six times as thick has 36 times the area, so ρ is 36 times smaller, and κ stays. D is 36 times larger. This makes up exactly for the length. But the cable needs 36 times as much copper for each mile.

(d) First pair: ln(0.79/0.08)/ln(498/83) = 2.290/1.792 = 1.28. Second pair: ln(1.42/0.79)/ln(1,020/498) = 0.586/0.717 = 0.82. Nowhere near 2, and not even the same number twice.

(e) First, *what was measured?* The law of squares compares moments at which the same share has arrived. "The first trace" depends on how sensitive the instrument is and how strong the battery is. If these change from one cable to the next, the lengths are not compared alone. Second, the coils of the receiver have a delay of their own, and the equation knows nothing of it. Thomson answered with just these points: the varying power of the batteries, the sensitivity of the instruments, and the coils.

{% include figure.html name="he-cable" caption="Whitehouse's three measurements with both axes logarithmic. The dashed line has the slope 2 of the law of squares and starts at the first point." %}

The company laid a thin cable in 1858. During the tests, words went through at twenty in sixteen minutes. It had promised its shareholders ten per minute. The cable died after a few weeks, when it had been driven with higher and higher voltage. The cable of 1866 was much thicker, and it worked.

**Check.** (b): 36 · 12 seconds = 432 seconds. ✓

**Answer:** (a) The heat equation with D = 1/(ρκ). (b) 36 times as slow, 7.2 minutes for a word. (c) D grows by 36, the speed stays, the copper grows by 36. (d) 1.28 and 0.82. (e) Batteries and instruments were not the same, and the coils have a delay that is not in the law.

</details>

**7.** *A haystack that sets itself on fire.* Hay that was stacked too damp makes heat of its own. If nothing could escape, it would get warmer by q = 2 degrees a day. A stack has the thickness L and the temperature of the outside air on both sides. For hay D = 0.016 square metres per day. Let u be the temperature above the outside air.

- (a) Write down the law.
- (b) Find the curve at rest. How warm is the middle for L = 1, 2 and 3 metres?
- (c) How long is the clock of the slowest shape for these three?
- (d) Warm hay makes more heat: q + 0.06u degrees a day. How fast does the slowest shape grow or fade now? Above which thickness is there no rest at all?
- (e) A farmer checks the stack for a week, finds it only warm, and goes on holiday. What do you say?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The heat equation, with a source at every place.

(a) $$u_t = D\,u_{xx} + q$$, and u = 0 at x = 0 and x = L.

(b) At rest $$u_{xx} = -q/D$$. That is a parabola with zeros at 0 and L: u = q x(L − x)/(2D). In the middle qL²/(8D) = 15.6 L²: *16, 63 and 141 degrees above the air*. The square again.

(c) L²/(π²D) = 6.33 L² days: 6, 25 and 57 days.

(d) For the shape sin(πx/L), D $$u_{xx}$$ takes away the share Dπ²/L² per day, and the hay adds the share 0.06. So the shape has the factor $$e^{(0.06 - D\pi^2/L^2)\,t}$$. (And the steady q? It feeds this shape with 4q/π more each day, as the flat start did in Step 6. If the factor fades, feeding and fading come to a balance, and that is the state of rest. If the factor grows, both push the same way, and there is none.) It grows if L² > π²D/0.06 = 2.632, so if

$$L > \pi\sqrt{\frac{D}{0.06}} = 1.62 \text{ metres}$$

Then no state of rest is ever reached. The stack gets hotter and hotter until something else happens. *A thin stack gets rid of its heat faster than it makes it, and a thick one does not.*

(e) The clock of a 3-metre stack is two months. After a week it has hardly begun. "Only warm" says nothing yet. Such fires come weeks after the harvest. Go on measuring in the middle for weeks, and pull the stack apart while it is still only warm. (Not when it is hot. Above about 70 degrees it can burst into flames as soon as air gets in, and then it is a matter for the fire brigade.)

**Check.** (b): the slope of the parabola at x = 0 is qL/(2D), so the flow out is D · qL/(2D) = qL/2 on each side. Both sides together: qL, all that the hay makes. ✓

**Answer:** (a) $$u_t = Du_{xx} + q$$. (b) q x(L − x)/(2D), and 16, 63, 141 degrees. (c) 6, 25 and 57 days. (d) With the rate 0.06 − Dπ²/L², and there is no rest above 1.62 m. (e) A week is far too short for a clock of 57 days.

</details>

**8.** *Muskrats.* In 1905 a few muskrats from America were set free near Prague. By 1930 they lived in large parts of Central Europe. Each animal wanders about without a plan. And they multiply: without any wandering their number would grow like $$e^{rt}$$. Let n be the number per kilometre along a line.

- (a) Show: if c follows $$c_t = Dc_{xx}$$, then $$n = e^{rt}c$$ follows $$n_t = Dn_{xx} + rn$$.
- (b) Take the bell for c. The "border" is where n has a certain small value. Show that for large t it lies at about x = 2√(rD) · t.
- (c) From measurements on the animals r is between 0.2 and 1.1 per year and D between 51 and 230 km² per year. How fast should the border move? In five directions from Prague the maps show 10 to 25 kilometres per year.
- (d) Compare with animals that wander with D = 100 and do not multiply: where is σ after 1, 4 and 25 years? And with r = 0.5, where is the border after these times?
- (e) By trapping you want to halve the speed of the border. By how much must r go down?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Diffusion and growth at the same time. Both are linear in n, so a factor $$e^{rt}$$ takes care of the growth.

(a) $$n_t = re^{rt}c + e^{rt}c_t = rn + D\,e^{rt}c_{xx} = rn + D\,n_{xx}$$.

(b) $$n = \frac{N}{\sqrt{4\pi Dt}}\,e^{rt - x^2/(4Dt)}$$. The exponent decides. At the border it is a fixed number. Measured against rt, which grows without end, a fixed number and the slowly changing root in front do not matter. So x²/(4Dt) ≈ rt, x² ≈ 4rDt², and x ≈ 2√(rD) · t.

(c) 2√(0.2 · 51) = 6.4 and 2√(1.1 · 230) = 31.8 kilometres per year. The maps lie in between. That is a good result, for r and D were measured on single animals and not on maps.

(d) σ = √(200t): 14, 28 and 71 kilometres. The border: 2√50 = 14.1 kilometres *each year*, so 14, 57 and 354 kilometres.

(e) The speed goes with the root of r. So r must go down to a *quarter*.

*Wandering alone gets slower and slower. Wandering together with growth has a constant speed.* The few animals that have come far ahead do not wait for the others. They found a new crowd there. For a rumour, a weed or an illness it is the same.

**Check.** Units of √(rD): √(1/year · km²/year) = km/year. ✓

**Answer:** (a) By the product rule. (b) x²/(4Dt) ≈ rt. (c) Between 6.4 and 31.8 km a year, and the maps agree. (d) 14, 28, 71 km against 14, 57, 354 km. (e) To a quarter.

</details>

**9.** *A lake that tips to and fro.* On Lake Geneva the water at the end of the lake sometimes rises by some decimetres, sinks again, and comes back after 74 minutes, for hours. In long waves in water of the depth h, the height u of the surface follows $$u_{tt} = gh\,u_{xx}$$. At the ends of the lake no water can flow through, and from this follows $$u_x = 0$$ there.

- (a) Which shapes fit into a lake of the length L? How long does one swing of the slowest take?
- (b) The lake is 72.3 kilometres long and 152.7 metres deep on average. What do you get?
- (c) The answer does not fit. In truth the lake has two parts: 49 kilometres with a mean depth of 172 metres, and 23.3 kilometres with only 41 metres. How long does a wave need for each part? For there and back?
- (d) Where in the lake would you put a gauge, if you want to see these swings? And where not?
- (e) A bath tub is 1.5 metres long, and the water is 20 centimetres deep. How long does one swing take?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The wave equation with sealed ends. So cosines instead of sines.

(a) cos(nπx/L). It swings with ω = nπ√(gh)/L. For n = 1 one swing takes 2π/ω = 2L/√(gh): *once there and back* with the speed √(gh).

(b) √(9.81 · 152.7) = 38.7 metres per second. 144,600/38.7 = 3,736 seconds, or 62 minutes. The lake needs 74.

(c) Deep part: √(9.81 · 172) = 41.1 m/s, so 49,000/41.08 = 1,193 seconds or 19.9 minutes. Shallow part: √(9.81 · 41) = 20.05 m/s, so 1,162 seconds or 19.4 minutes. There and back 78.5 minutes.

*The small part takes as long as the large one.* A mean depth hides this, because the time does not go with the depth but with 1 divided by its root, and then the shallow places count most. The truth lies between the box and the two boxes. (At the step in depth a part of the wave is thrown back, so "there and back" is not exact either.)

(d) At the ends, where the cosine is 1 in size. Not near the node. In the simple box this is the middle.

(e) √(9.81 · 0.2) = 1.40 m/s, and 3/1.40 = 2.1 seconds. If you move to and fro in this rhythm, the water goes over the edge. It is the bucket of lesson 15.4.

{% include figure.html name="he-lake" caption="The slowest swing of a lake in a box: the surface at one moment and half a swing later. In the middle the water does not rise." %}

**Check.** Units: metres divided by √(m/s² · m) = metres divided by m/s = seconds. ✓

**Answer:** (a) cos(nπx/L), 2L/√(gh). (b) 62 minutes. (c) 19.9 and 19.4 minutes, 78.5 there and back. (d) At an end, not at the node. (e) 2.1 s.

</details>

**10.** *How old is the Earth?* In 1862 William Thomson, later Lord Kelvin, thought like this: the Earth was once melted, with 3,900 degrees everywhere. Then its surface got cold and stayed cold. Since then the cold has been creeping inwards. In mines it gets warmer with depth, by 36.5 degrees per kilometre. For rock D = 0.0000012 square metres per second.

- (a) From the frost formula, find the slope $$T_x$$ at the surface at the time t. The jump is $$T_0$$.
- (b) How old is the Earth? (A year has 31,560,000 seconds.)
- (c) How deep has the cold come in this time? Take σ.
- (d) Today we know: 4,540 million years. Which slope should Thomson have found in the mines?
- (e) In 1895 his former assistant John Perry wrote: what if the inside is not stiff rock, but can flow slowly? Then a stiff lid lies on a well-stirred inside. How thick is the lid, if the slope is right? Why does this give a much larger age?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The frost in the ground, on a large scale. The Earth is so large that its surface looks flat.

(a) The slope is the whole jump of 2$$T_0$$ (with the mirror) times the bell at x = 0:

$$T_x = \frac{2T_0}{\sqrt{4\pi Dt}} = \frac{T_0}{\sqrt{\pi Dt}}$$

(b) So t = $$T_0^2/(\pi D\,T_x^2)$$. With 0.0365 degrees per metre:

$$t = \frac{3{,}900^2}{\pi \cdot 1.2 \cdot 10^{-6} \cdot 0.0365^2} = 3.03 \cdot 10^{15} \text{ s}$$

That is 96 million years. (Thomson knew how uncertain his numbers were, and gave 20 to 400 million.)

(c) √(2Dt) = √(7.27 · 10⁹) = 85,000 metres. *Four fifths of all the heat that has gone came from the outermost 85 kilometres of 6,371.* Below 3σ, 256 kilometres, it is still as hot as on the first day, to within 10 degrees.

(d) The slope goes with 1/√t: 36.5 · √(96/4,540) = 5.3 degrees per kilometre.

(e) In a well-stirred inside the temperature is the same everywhere, and all the fall lies in the lid. It is 3,900/36.5 = 107 kilometres thick. Now the heat for this slope no longer comes from the outermost 85 kilometres. *The whole Earth supplies it,* and that lasts for thousands of millions of years.

The law was right. The calculation was right. The mistake was in the sentence "the inside is stiff". Many geologists had said that 96 million years were far too few. But the calculation looked so sure that for thirty years others gave in to it. You often read that radioactivity has solved the riddle, for it heats the Earth from inside. But in Thomson's model it would only help in the outermost 85 kilometres, and there it is not enough. The age itself was measured with radioactivity later. What was wrong with the model, Perry had already said.

**Check.** (b) and (c): 3,900 degrees over some 107 kilometres is the slope at the surface, and 85 is of the same size. ✓

**Answer:** (a) $$T_0/\sqrt{\pi Dt}$$. (b) 96 million years. (c) 85 km. (d) 5.3 degrees per km. (e) 107 km. The heat then comes from the whole Earth.

</details>

### Stretch

**11.** *A dumpling.* In a ball the temperature depends only on the distance r from the centre, and the law is

$$T_t = D\left(T_{rr} + \frac2r\,T_r\right)$$

(The second part is there because the outer shells are larger than the inner ones.)

- (a) Put w = r · T. Show that w follows the plain law $$w_t = D\,w_{rr}$$.
- (b) What must w be at the centre? With T = 0 on the surface r = R, find the pure shapes and the longest clock.
- (c) A dumpling of 6 centimetres across, a flat cake 6 centimetres thick, the same dough. Compare the clocks.
- (d) If 1 is missing everywhere at the start, then in the centre $$u = 2\left(e^{-t/\tau} - e^{-4t/\tau} + e^{-9t/\tau} - \dots\right)$$ is missing. When does a ball of meat of 6 centimetres reach 60 degrees in the middle, from 10 degrees in the steam of 80? (D = 5 cm² per hour.)
- (e) Where does the 2 in front come from?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$w_t = rT_t$$. And $$w_r = T + rT_r$$, $$w_{rr} = 2T_r + rT_{rr}$$. So $$D\,w_{rr} = rD\left(T_{rr} + \frac2r T_r\right) = rT_t = w_t$$.

(b) w = 0 · T = 0 at the centre, for T is finite there. And w = 0 at r = R. So w is a roast of the thickness R with both faces held: w = sin(nπr/R). The shapes of the temperature are sin(nπr/R)/r. The longest clock is R²/(π²D).

(c) For the ball the length is the *radius* 3, for the cake the whole thickness 6. So the clock of the ball is a quarter as long. The heat comes from all sides, and there is little meat in the middle.

(d) τ = 9/(9.87 · 5) = 0.1824 hours = 10.9 minutes. 20 of 70 are missing: 2 $$e^{-t/\tau}$$ = 0.2857, so t = 10.94 · ln 7 = 21.3 minutes. (The second term is 2/7⁴ = 0.0008. That does not matter.) The flat roast needed 65.

(e) At the start w = r. Its shares are $$b_n = \frac2R\int_0^R r\,\sin\frac{n\pi r}{R}\,dr = \pm\frac{2R}{n\pi}$$, by parts, with + for odd n. Near the centre sin(nπr/R)/r becomes nπ/R (lesson 6.14). The product is ±2 for every n.

**Check.** (d): 21.3 minutes against 65.4 is a third and not a quarter, because the ball begins with 2 and the cake with 4/π. ✓

**Answer:** (b) w = 0, sin(nπr/R)/r, R²/(π²D). (c) A quarter. (d) After 21.3 minutes. (e) From the start w = r.

</details>

**12.** *Why ½, and why ¼ in a picture.* Slices with new T = T + r(A + B − 2T).

- (a) Show: for r ≤ ½ the new T always lies between the smallest and the largest of T, A and B.
- (b) Take the zigzag 1, −1, 1, −1, … By what is it multiplied in one round? What happens for r = 0.6 in 20 rounds?
- (c) Take sin(jθ) at the place number j. Show that one round multiplies it by 1 − 4r sin²(θ/2).
- (d) The truth would be the factor $$e^{-r\theta^2}$$. For which r do the two agree up to and including θ⁴?
- (e) In a picture each point has four neighbours: new T = T + r(sum of the four − 4T). What is the largest safe r?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) New T = (1 − 2r)T + rA + rB. For r ≤ ½ no weight is negative, and together they are 1. So it is a weighted mean, and a mean lies between the smallest and the largest. *This is the maximum principle for slices.* No hill can grow.

(b) At a 1 both neighbours are −1: 1 + r(−2 − 2) = 1 − 4r. For r = 0.6 it is −1.4, and in 20 rounds the zigzag grows by 1.4²⁰ = 837. For r = ½ it is −1: it neither grows nor fades. That is the pairing in the table of Step 2, where every value stands still for one round.

(c) sin(jθ + θ) + sin(jθ − θ) = 2 sin jθ cos θ. So the factor is 1 + r(2 cos θ − 2) = 1 − 4r sin²(θ/2). The shape stays a pure shape, also in slices.

(d) 2 cos θ − 2 = −θ² + θ⁴/12 − … So the factor is 1 − rθ² + rθ⁴/12. The truth is 1 − rθ² + r²θ⁴/2. They agree for r/12 = r²/2, so r = ⅙. With this step the slices are far more exact than with a smaller one, for the two misses cancel.

(e) The weight of T is 1 − 4r, and it must not be negative: r ≤ ¼. The chessboard gets the factor 1 − 8r, and it is −1 just at ¼.

**Check.** (c) with θ = π: 1 − 4r, as in (b). ✓

**Answer:** (a) It is a weighted mean. (b) By 1 − 4r, and it grows 837 times. (d) r = ⅙. (e) ¼.

</details>

**13.** *One answer, and no way back.* Let u follow $$u_t = D\,u_{xx}$$ with u = 0 at both ends.

- (a) Let $$E = \frac12\int_0^L u^2\,dx$$. Show that $$E' = -D\int_0^L u_x^2\,dx$$.
- (b) Two solutions have the same start and the same ends. Show that they are equal at all later times.
- (c) For the wave equation take $$E = \frac12\int_0^L \left(u_t^2 + c^2u_x^2\right)dx$$. How does it change? What is it?
- (d) The thin roast comes out after 65.4 minutes. With a very good thermometer someone measures the whole curve to 0.1 degrees and wants to know from it how the temperature was distributed when it went in. How much of the shape with n = 3 is still there, and how much of n = 5?
- (e) How large would an error of 0.1 degrees in the shape n = 3 become, if one calculates back?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) E′ = ∫u $$u_t$$ dx = D∫u $$u_{xx}$$ dx. By parts this is D[u $$u_x$$] − D∫$$u_x^2$$ dx, and the bracket is 0 because u is 0 at the ends. So E never grows. It is a height that always falls, as in lesson 15.7.

(b) Let w be the difference of the two. It follows the same law, is 0 at the ends and 0 at the start. So its E starts at 0, can not grow and can not be negative. It stays 0, and so w = 0.

(c) E′ = ∫($$u_tu_{tt} + c^2u_xu_{xt}$$) dx. Integrate the second part by parts: $$c^2[u_xu_t] - c^2\int u_{xx}u_t\,dx$$. The bracket is 0, because the ends do not move. What is left is ∫$$u_t(u_{tt} - c^2u_{xx})$$ dx = 0. So E is *kept*. It is the energy, of motion and of tension. *The one law forgets and the other does not.*

(d) The first shape has the factor $$e^{-1.494}$$ = 0.224 = 1/4.455. The third has the ninth power of this: 1.4 · 10⁻⁶. The fifth has the 25th: 6 · 10⁻¹⁷.

(e) 0.1 divided by 1.4 · 10⁻⁶ is 70,000 degrees. The measurement says how high the broad hump was at the start, and nothing about the finer shapes. *It is not that we calculate badly. A present that is known only to 0.1 degrees does not contain it any more.*

**Check.** (d): 4.455⁹ = 691,000, and 1/691,000 = 1.4 · 10⁻⁶. ✓

**Answer:** (a) By parts. (b) The difference has E = 0. (c) E is kept, it is the energy. (d) 1.4 · 10⁻⁶ and 6 · 10⁻¹⁷. (e) About 70,000 degrees.

</details>

## In a paper

Pietro Perona and Jitendra Malik, "Scale-Space and Edge Detection Using Anisotropic Diffusion", *IEEE Transactions on Pattern Analysis and Machine Intelligence* 12 (1990), 629–639.

**The task.** A computer is to find the outlines of things in a photo. An outline is a place where the brightness changes suddenly. But every photo has noise, and noise is full of sudden changes. So one blurs the picture first. This removes the noise, *and it washes away the outlines too*. The authors put it like this:

> Gaussian blurring does not "respect" the natural boundaries of objects.

The green of a tree gets mixed with the blue of the sky, they say, long before the leaves have grown together into a tree.

**The idea.** Blurring with a bell is the heat equation. The brightness I is the temperature, and "more blur" is "more time". With the same D everywhere, brightness flows across every edge. So let the picture be a roast of a material that conducts well inside of things and badly at their edges. We do not know the edges. But we have a guess: *where the brightness is steep, there is probably an edge.* So let D depend on the steepness itself. Along one line of the picture:

$$I_t = \big(g(I_x)\cdot I_x\big)_x$$

For g the authors take one of these two, with a fixed number K:

$$\begin{aligned} g(s) &= e^{-(s/K)^2} \\[4pt] g(s) &= \frac{1}{1 + (s/K)^2} \end{aligned}$$

For small differences g is nearly 1, and it is the old heat equation. For differences far above K it is nearly 0, and the edge is closed.

**Count along.** On the computer the slices are the points of the picture. Between two neighbours with the difference s flows the amount φ(s) = g(s) · s. In each round a point gets λ times what comes in from its four neighbours. The authors demand that λ lies between 0 and ¼, so that the scheme is stable.

**Work it.**

- (a) Why ¼, although now g is in the formula as well?
- (b) One line of a picture has the values 10, 14, 10, 50, 46, 50. Take the second g with K = 10, and λ = ¼. What do the four inner points become after one round? What would they become with g = 1?
- (c) For which s is φ(s) largest, for the first g and for the second?
- (d) A soft edge: 0, 5, 45, 50. Calculate one round for the two inner points, again with the second g. What has happened to the edge?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The new value of a point is a sum: each neighbour with the weight λg, and the point itself with 1 minus all these weights. Each of the four g is at most 1. So the last weight is at least 1 − 4λ, and for λ ≤ ¼ it is not negative. It is a weighted mean, as in Problem 12.

(b) The differences are 4, −4, 40, −4, 4. For them φ(4) = 4/1.16 = 3.448 and φ(40) = 40/17 = 2.353. *Through the large step flows less than through the small one.*

| before | 14 | 10 | 50 | 46 |
| --- | --- | --- | --- | --- |
| careful | 12.28 | 11.45 | 48.55 | 47.72 |
| g = 1 | 12 | 21 | 39 | 48 |

The noise gets smaller at nearly the same rate in both. The edge of 40 becomes 37.1 with the careful flow and 18 with the plain one.

(c) Second g: the derivative of s/(1 + s²/K²) is 0 for s = K. First g: the derivative of $$s\,e^{-(s/K)^2}$$ is $$(1 - 2s^2/K^2)\,e^{-(s/K)^2}$$. It is 0 for s = K/√2 = 0.71 K.

(d) φ(5) = 5/1.25 = 4 and φ(40) = 2.353. The second point: 5 + ¼(2.353 − 4) = 4.59. The third point: 45 + ¼(4 − 2.353) = 45.41. The edge had 40 and has 40.8 now. *It has become steeper.*

</details>

Part (d) is the surprise of the paper. A material that lets less through when the slope gets steeper does not only keep an edge. It sharpens it. Put the balance into a formula: $$I_t = \varphi'(I_x)\,I_{xx}$$. Where φ falls, D is *negative*, and the heat equation runs backwards. The authors see the danger, and they answer it with the maximum principle: no point can leave the range of its neighbours.

{% include figure.html name="he-flux" caption="How much flows for a difference s, in units of K. Straight: plain blurring. The two curves are the two choices of the paper. Beyond their tops a steeper edge lets less through." %}

**What came out.** Pictures. A view of Venice by Canaletto keeps its edges sharp while the areas between them become smooth. In another picture the outlines come out as thin lines that still meet in corners after 80 rounds, where the usual method had shifted them and torn the corners apart. There is no table in the paper, and no number says how much better it is. The reader is asked to look.

**Read closely.** Three things.

First, *K is not the same K.* The authors write of "the abscissa K of the peak of the flux function". By (c) this is right for the second g. For the first, the peak is at 0.71 K. Whoever changes from one to the other and leaves K as it is has moved the border between noise and edge by 30 per cent.

Second, *what the maximum principle does not say.* The paper writes: "In our case this concern is unwarranted: the maximum principle guarantees that ripples are not produced." It guarantees that no value leaves the range of its neighbours. But stairs do not leave it either. Take a perfectly even ramp with the step 15 from point to point, and K = 10. All its steps are on the falling side of φ. The smallest unevenness decides which of them grow at the expense of the others. In the program below the ramp turns into a wall of 42 with much flatter land on both sides. *An edge that nobody has photographed.*

Third, the first of their three demands is that "no spurious detail should be generated". They reason that a new blob would be a new maximum, and that the principle forbids it. Along a line this is true. In a picture it is not true, *not even for plain blurring*. Here is a high place on the left, a narrow ridge, and a plain on the right:

| left | | | | right |
| --- | --- | --- | --- | --- |
| 10 | 1 | 1 | 7 | 7 |
| 10 | 9 | 8 | 7 | 7 |
| 10 | 1 | 1 | 7 | 7 |

From the right one walks uphill along the ridge all the way to the left. Only the left is a summit. Now one round with λ = ¼: each point becomes the mean of its four neighbours. The 8 on the ridge becomes (9 + 7 + 1 + 1)/4 = 4.5. The 7 beside it becomes (8 + 7 + 7 + 7)/4 = 7.25. *Now it is higher than everything around it: a second hill.* No value has left the range of its neighbours. The ridge is thin and has sunk faster than the plain, and so the plain is left behind as a hill of its own. The principle speaks of the highest value in place *and time*. The word "blob" speaks of place alone.

**Four things for a reader.**

1. If a paper says "diffusion", look for the balance: what flows, along which slope, and what is D?
2. When D depends on the solution, look at the slope of the flow φ, not at D itself. If φ falls, something runs backwards.
3. A theorem in the appendix may be right. Ask whether the sentence in the text says the same as the theorem.
4. If the results of two choices are called similar to the eye, that is a statement about eyes. Look for a number, and if there is none, remember that there is none.

## In code

Optional. Nothing later depends on it.

The program cooks the roast in slices and with the sum of pure shapes, the thin one and the thick one. Then it repeats the mistake of Example 3.

```python
"""Cook a roast twice: in slices, and with a sum of pure shapes."""
from math import exp, pi, sin

D = 5.0                       # square centimetres per hour


def one_round(row, r, flow=lambda s: s, sealed=False):
    """What comes in less what goes out, for every slice at once."""
    across = [flow(b - a) for a, b in zip(row, row[1:])]
    new = [row[i] + r * (across[i] - across[i - 1])
           for i in range(1, len(row) - 1)]
    if sealed:                # nothing gets through the two ends
        return [row[0] + r * across[0], *new, row[-1] - r * across[-1]]
    return [row[0], *new, row[-1]]


def in_slices(thick, minutes, slices, r=0.5):
    """The middle of a roast from 10 degrees in steam of 80."""
    wait = r * (thick / slices) ** 2 / D * 60
    row = [80.0] + [10.0] * (slices - 1) + [80.0]
    for _ in range(round(minutes / wait)):
        row = one_round(row, r)
    return row[slices // 2]


def by_shapes(thick, minutes, terms):
    """The same, as a sum of the first pure shapes."""
    missing = 0.0
    for n in range(1, 2 * terms, 2):
        fading = exp(-D * (n * pi / thick) ** 2 * minutes / 60)
        missing += 70 * 4 / (pi * n) * sin(n * pi / 2) * fading
    return 80 - missing


def main():
    print("thick  minutes   6 slices   24 slices   1 shape   60 shapes")
    for thick, times in ((6, (0, 12, 30, 60, 66)), (12, (132, 264))):
        for t in times:
            print(f"{thick:4} {t:8} {in_slices(thick, t, 6):10.1f}"
                  f" {in_slices(thick, t, 24, 1 / 6):11.1f}"
                  f" {by_shapes(thick, t, 1):9.1f}"
                  f" {by_shapes(thick, t, 60):11.1f}")
    print()
    row = [80.0] + [10.0] * 11 + [80.0]
    for k in range(1, 5):
        row = one_round(row, 2)
        print(f"12 slices, r = 2, round {k}:", [round(x) for x in row[:6]])


if __name__ == "__main__":
    main()
```

It prints:

```text
thick  minutes   6 slices   24 slices   1 shape   60 shapes
   6        0       10.0        10.0      -9.1        10.4
   6       12       10.0        14.8      12.2        14.7
   6       30       40.6        35.2      35.1        35.2
   6       60       57.9        57.4      57.4        57.4
   6       66       63.4        60.3      60.3        60.3
  12      132       40.6        38.2      38.1        38.1
  12      264       63.4        60.3      60.3        60.3

12 slices, r = 2, round 1: [80, 150, 10, 10, 10, 10]
12 slices, r = 2, round 2: [80, -270, 290, 10, 10, 10]
12 slices, r = 2, round 3: [80, 1550, -1390, 570, 10, 10]
12 slices, r = 2, round 4: [80, -7270, 8410, -4470, 1130, 10]
```

The thick roast at 264 minutes has the same numbers as the thin one at 66. One single shape is enough from half an hour on, and at the start it is nonsense. (Sixty shapes give 10.4 at the start and not 10. The sum of a jump comes in slowly.) The slices of 1 centimetre are up to 6 degrees off on the way, and that comes from the pairs of equal values in the table. The fine ones use the lucky r = ⅙ of Problem 12.

**Your turn.** Try the paper on one line of a picture. Take a clean edge from 20 to 70 and an even ramp, add some noise, and give both of them 40 rounds, once with the plain flow and once with the careful one. The function `one_round` can already do it, you only have to hand it another flow.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
from random import Random


def careful(s, k=10):
    """The flow of the paper: strong for small steps, weak for edges."""
    return s / (1 + (s / k) ** 2)


def show(name, row):
    print(f"{name:7}", " ".join(f"{x:3.0f}" for x in row))


chance = Random(4)
flat = [20] * 5 + [70] * 5               # one real edge
ramp = [15 * i for i in range(10)]       # no edge at all
for name, clean in (("an edge", flat), ("a ramp", ramp)):
    noisy = [x + chance.gauss(0, 2) for x in clean]
    print(name)
    show("noisy", noisy)
    for label, flow in (("plain", lambda s: s), ("careful", careful)):
        row = noisy
        for _ in range(40):
            row = one_round(row, 0.25, flow, sealed=True)
        show(label, row)
```

It prints:

```text
an edge
noisy    20  21  19  21  22  71  73  68  70  69
plain    34  35  37  40  44  47  51  54  56  57
careful  23  24  25  26  28  63  65  66  67  67
a ramp
noisy    -2  15  30  46  61  79  92 102 120 134
plain    46  48  52  58  64  71  78  84  88  90
careful  27  29  32  45  49  91  94  99 104 107
```

For the edge the paper is right. After 40 rounds the plain flow has made a gentle slope of it, and the careful one still has a wall between 28 and 63, with calm land on both sides. For the ramp it invents a wall. *The method can not know what is an edge. It knows only what is steeper than K.*

</details>
