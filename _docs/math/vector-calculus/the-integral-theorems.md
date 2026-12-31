---
title: "The Integral Theorems of Green, Gauss and Stokes"
description: "Walk once round a lake with a phone in your pocket, and the app tells you how large the lake is, although you have never been on the water. How can the shore know what lies inside? The answer is one idea: add up the small changes inside, and everything cancels except what happens on the rim. Green, Gauss and Stokes gave it three names. With it you find out why a crane needs less force under water, where a leak must be without digging, how heavy the Earth is from a clock in a coal mine, and why a small plane has to wait behind a large one. The paper finds the weight of any body by walking along its edges."
level: Advanced
time: 5 h
math: true
prereqs:
  - /math/vector-calculus/surface-integrals-and-flux/
  - /math/vector-calculus/line-integrals/
  - /math/multivariable-calculus/double-and-triple-integrals/
next:
  - /math/vector-calculus/conservation-laws/
---

## The problem

Three friends walk round a lake. Each has a phone with a free app in it. The app notes where the phone is, again and again, and when the walk is over it shows the length of the way and the area of what you have walked round.

{% include figure.html name="fw-lake" caption="The lake, with the places that the app has noted. One square is 100 metres wide, so it is one hectare. The jetty J is the origin. A narrow footbridge leads across the middle." %}

Noor starts at the jetty and keeps the water on the left. The app says: 2.7 kilometres, **47.5 hectares**.

Kim walks the same way in the other direction. The app says: 2.7 kilometres, **−47.5 hectares**.

Robin begins at the north end of the bridge, crosses it to the south, walks round the western half of the lake, crosses the bridge a second time, again from north to south, and then walks round the eastern half. Robin has seen every metre of the shore. The app says: **2.5 hectares**.

Nobody has been on the water, except on the bridge. So here are the questions.

- How can a walk along the *shore* know how much water lies *inside*? The app has nothing but a list of places on the rim.
- What is a lake of minus 47.5 hectares?
- Where have Robin's other 45 hectares gone?

You already hold all the pieces. Lesson 16.2 added up a field along a closed walk. Lesson 16.3 asked what happens on a very small walk, round one place. This lesson puts the small walks together. What comes out is one of the most useful sentences of mathematics, and you will meet it in five costumes.

## Building the idea

### Step 1: Many small walks make a large one

Take a flat region and any field **F** = (P, Q). Cut the region into small patches, like a sheet of stamps. Walk round each patch, against the clock, and add up the field along your way. Write the result into the patch.

Now add up all these results. What do you get?

{% include figure.html name="fw-cells" caption="On the left each patch has its own small walk. Every inner side is walked twice, once in each direction. On the right is what remains when these pairs have cancelled: the walk along the rim." %}

Look at one side in the inside of the sheet. It belongs to two patches. The walk round the left patch goes *up* along this side, and the walk round the right patch goes *down* along it. The field is the same both times, and the direction is the opposite one. So the two parts are equal and have opposite signs. They cancel.

This happens on every inner side. Only the sides on the rim belong to one patch alone, and nothing cancels them. So:

> The sum of all the small walks is the walk along the rim.

Nothing here depends on the field, and nothing on the size of the patches. You have met the trick before. In lesson 10.3 you added up small changes along a line, and all the places in between dropped out: what is the end of one step is the beginning of the next. There the "rim" had only two points.

### Step 2: The theorem in the plane

How much does one small walk bring? Lesson 16.2 found it: for a very small patch it is $$(Q_x - P_y)$$ times the area of the patch. We called this bracket *the profit of a small round trip, per area*. In lesson 16.3 the same number told how fast a cork turns.

So the sum over all patches is an integral over the region, and Step 1 says what it is equal to. This is **Green's theorem**:

$$\oint_{\text{rim}} P\,dx + Q\,dy = \iint_{\text{inside}} (Q_x - P_y)\,dA$$

The rim is walked against the clock. On the left stands a sum along a line, and on the right a sum over an area.

Test it on something that you know. The wind on the frozen lake of lesson 16.2 was (10 + 0.2y, 0), and the walk went round a rectangle of 400 by 300 metres. Along the four sides you found −24 kilojoules, against the clock. On the right side of the theorem you need one line: the profit per area is −0.2 everywhere, the area is 120,000, and the product is −24,000 joules.

Test it on something harder, where the bracket is not the same everywhere. Take **F** = (−y², 0) on the triangle with the corners (0, 0), (3, 0) and (0, 3).

*Inside.* The bracket is 0 − (−2y) = 2y. At the height y the triangle is 3 − y wide:

$$\begin{aligned} \int_0^3 2y\,(3 - y)\,dy &= \Big[3y^2 - \tfrac23y^3\Big]_0^3 \\[4pt] &= 27 - 18 = 9 \end{aligned}$$

*On the rim.* On the lower side y = 0, and there is no field. On the left side the field is crosswise to the way and counts nothing. On the slanted side go from (3, 0) to (0, 3) with x = 3 − t, y = t, so dx = −dt:

$$\int_0^3 -t^2\cdot(-dt) = \frac{27}{3} = 9$$

Both sides are 9.

**The same theorem for flows.** The rim can also be asked the *other* question: how much goes out across it? For a small patch the answer was the divergence times the area. And what leaves one patch through an inner side enters its neighbour, so it cancels as well. A step (dx, dy) along the rim, turned to the right by a quarter, is (dy, −dx). If the region lies on your left, this arrow points outwards. So

$$\oint_{\text{rim}} P\,dy - Q\,dx = \iint_{\text{inside}} (P_x + Q_y)\,dA$$

It is the same theorem for the field turned by a quarter. You need not learn it separately. Learn the two questions: *along* the rim goes with *turning*, and *across* the rim goes with *growing*.

### Step 3: A field that counts area

Back to the phone. It walks along the rim, and it is to find the area. So we want a field whose profit per area is **1** everywhere. Then the right side of Green's theorem is the area itself.

There are many such fields. (0, x) is one, and (−y, 0) is another one. The mean of the two is the most even one:

$$\mathbf F = \tfrac12(-y,\ x), \qquad Q_x - P_y = \tfrac12 + \tfrac12 = 1$$

So

$$\text{area} = \tfrac12\oint x\,dy - y\,dx$$

Along a straight piece from $$(x_1, y_1)$$ to $$(x_2, y_2)$$ this is

$$\tfrac12\,(x_1y_2 - x_2y_1)$$

You know this number. It is half of a determinant (lesson 12.8): the area of the triangle between the origin and the piece of the way. It is positive if you go against the clock as seen from the origin.

{% include figure.html name="fw-fan" caption="Each piece of the shore makes a triangle with the jetty. The numbers are twice the areas, in hectares. Two pieces of the shore end at the jetty and make no triangle at all." %}

The app does no more than this:

| from | to | $$x_1y_2 - x_2y_1$$ |
| --- | --- | --- |
| (0, 0) | (4, −1) | 0 |
| (4, −1) | (7, 1) | 4 + 7 = 11 |
| (7, 1) | (8, 5) | 35 − 8 = 27 |
| (8, 5) | (5, 7) | 56 − 25 = 31 |
| (5, 7) | (3, 5) | 25 − 21 = 4 |
| (3, 5) | (1, 6) | 18 − 5 = 13 |
| (1, 6) | (−1, 3) | 3 + 6 = 9 |
| (−1, 3) | (0, 0) | 0 |

The sum is 95, and half of it is **47.5 hectares**. That is two multiplications for each new place. The app can even throw the older places away. It needs only the last one and the sum so far.

*Does it matter where the origin is?* No. The field with another origin differs only by a constant field, and a constant field brings nothing on a closed walk. If the origin lies outside the lake, some of the triangles are negative. They take away the land between you and the water.

Now the other two readings make sense. **Kim** walked with the clock. Each piece is walked backwards, so each number changes its sign. Minus 47.5 means: 47.5 hectares, on the *right* side of the walker. A good app would show the size and forget the sign. **Robin** walked the western half with the clock and the eastern half against it. The halves measure 22.5 and 25 hectares, so the app shows 25 − 22.5 = 2.5. It is not wrong. It has answered the question that a rim integral answers: how much area lies on the left, minus how much lies on the right.

### Step 4: Keep the region on your left

What is the rim of a region that has a hole? Say there is an island in the lake, and you want the water without the island.

The rim has two parts now, the shore of the lake and the shore of the island. And there is one rule for both: **walk so that the region lies on your left.** On the outer shore that is against the clock. On the island it is *with* the clock.

{% include figure.html name="fw-island" caption="A region with a hole. On both parts of the rim the region lies to the left of the walker. On the right a cut joins the two parts to one single walk. The cut is walked twice, there and back, and so it counts nothing." %}

Then Step 1 works as before: cut the region into patches, and all inner sides cancel. What is left is the outer walk plus the inner walk, each in its proper direction. For the app: walk round the lake against the clock and round the island with the clock, and the sum is the water.

This gives a powerful tool. Suppose that the profit per area is 0 everywhere *between* two loops. Then the outer walk plus the inner walk (with the clock) is 0. Turn the inner one round, and it says:

> If $$Q_x - P_y$$ = 0 everywhere between two loops, both loops have the same total.

So you may push a loop about, stretch it and dent it, and its total does not change, *as long as it does not pass over a place where the bracket is not 0*.

The whirl of lesson 16.1 shows what this is good for. Its field is (−y, x)/r². In lesson 16.2 you found that its bracket is 0 at every place, except in the centre, where the field does not exist. A circle round the centre brings 2π, for every radius. Now you know much more: *every* walk that goes once round the centre, against the clock, brings 2π: a square, an egg or the shore of a lake. And every walk that does not enclose the centre brings 0.

And here is the trap. If you apply Green's theorem to the full circle and look only at the bracket, you find 0 on the right side and 2π on the left. The theorem is not wrong. It needs a field that exists at *every* place inside and has smooth slopes there. **One bad point is enough to spoil it.** Look for such points before you use the theorem, not after.

### Step 5: The same with boxes

Everything in Step 1 can be done in space. Cut a body into small boxes. For each box find how much flows *out*, through all six walls together. Lesson 16.3 told how much that is: the divergence times the volume of the box.

Now add up all the boxes. An inner wall belongs to two boxes. What goes out of the left box through it goes *into* the right one. One is counted plus and the other one minus, and they cancel. Only the walls on the outside remain.

{% include figure.html name="fw-boxes" caption="Two boxes with a common wall. What leaves the first box through this wall enters the second one. For the two together only the outer walls count." %}

$$\iint_{\text{skin}} \mathbf F\cdot d\mathbf A = \iiint_{\text{inside}} \nabla\cdot\mathbf F\;dV$$

The skin must be *closed*, and the area arrows point outwards. This is the **divergence theorem**, and many books call it Gauss's theorem. In words it is what you would tell a child: *what comes out must have been made inside*. (If what is made is negative, it is swallowed there.)

Here are three uses, each in one line.

*The growing stream of lesson 16.4.* Its divergence was 0.4, and 2.199 went in through the mouth of the net and 4.084 out through the bag. The difference is 1.885. The bag holds 3π/2 = 4.712 cubic metres, and 0.4 · 4.712 = 1.885. This was a guess there. Now it is a theorem.

*A volume from its skin.* The field ⅓(x, y, z) has the divergence ⅓ + ⅓ + ⅓ = 1. So its flux out of any closed skin is the volume inside, and this is the brother of the app. Try it on a ball with the radius R. On its skin the field points straight out and has the length R/3, so the volume is R/3 times the skin: (R/3) · 4πR² = ⁴⁄₃πR³. In lesson 12.3 a program found the volume of a printed part from its triangles, in exactly this way.

*An even field.* It has no divergence, so nothing remains: as much goes in as comes out, whatever the body looks like. Since that is so for every even field, the area arrows of a closed skin add up to **0**. That is a quick test for a file of triangles. If the sum of all area arrows is not 0, there is a hole in the skin, or a triangle is turned the wrong way. (The other direction does not hold: two mistakes can cancel.)

The trap is the same as in Step 4. The spring in space, "straight out, 1/r²", has the divergence 0 at every place except in the middle. Through each closed skin round it goes 4π and not 0. One bad point is enough.

### Step 6: A region that is bent

Now take the flat region of Step 1 and lift it up in the middle, like a soap film on a wire that somebody blows at. The rim stays where it is. The region is a bent surface in space.

Does Step 1 still work? Cut the surface into small patches. Walk round each of them. Every inner side is walked twice, in opposite directions, and cancels. What remains is the walk along the rim. *Nothing in this argument needs a flat region.*

{% include figure.html name="fw-bag" caption="A bent surface over a rim, cut into patches. Each inner side is again walked twice. The flat disc with the same rim, and every other surface with this rim, must give the same total." %}

And how much does one small walk bring? The patch lies in space at some slant, and lesson 16.3 told it only for patches at a right angle to one of the three axes: there the walk brings one of the three numbers of the curl, times the area. The trick of Step 1 does the rest. Cut a tiny corner off a box. The cut is a slanted triangle, and behind it lie three more triangles, one at a right angle to each axis. Walk round these three. The edges between them are walked twice and cancel, and what remains is the walk round the slanted one. So the slanted walk brings the sum of the three: each number of the curl times the area of its triangle. These three areas are the shadows of the slanted patch, and by lesson 16.4 they are the three parts of its area arrow. So a small walk brings curl **F** · d**A**. (In other words: a wheel with the axis **n** feels the part of the curl along **n**.) The sum of all of them is a *flux*, and this is **Stokes' theorem**:

$$\oint_{\text{rim}}\mathbf F\cdot d\mathbf r = \iint_{\text{surface}} (\nabla\times\mathbf F)\cdot d\mathbf A$$

The two directions belong together: if the fingers of your right hand follow the walk, your thumb shows the side to which the area arrows point.

Take **F** = (z, x, y). Its curl is (1, 1, 1). Let the rim be the circle with the radius R in the plane z = 0. On the rim z = 0 and dz = 0, and only ∮ x dy is left. By Step 3 that is the area πR². Now the surface. For the flat disc, the area arrow is (0, 0, πR²), and (1, 1, 1) · (0, 0, πR²) = πR² ✓. For the *dome* over the same rim it looks harder. But the curl is even, so you need only the total area arrow of the dome. With the flat disc as a floor it makes a closed skin, and there the sum is 0. So the dome has the same total arrow as the disc, (0, 0, πR²), and we get πR² again ✓.

Two things follow at once.

- **Same rim, same total.** The flux of a *curl* through a surface depends only on the rim. So you may exchange an ugly surface for a simple one. (For other fields you may do it if the divergence is 0 in between, lesson 16.4. For a curl it is always so, if the field is smooth on both surfaces. Look for bad points here too. In space the whirl fails on a whole line, the z axis, and *every* surface over a circle round this line is pierced by it. So the curl is 0 beside the line, and the circle still brings 2π.)
- **No rim, nothing.** A closed skin has no rim. So the flux of a curl out of any closed skin is 0. By Step 5 the divergence of a curl is then 0 everywhere, and that is one of the two zeros of lesson 16.3.

### Step 7: One sentence

Put side by side what you have seen, and add the two theorems that you had before.

| region | inside | rim |
| --- | --- | --- |
| part of a line | slope f′ | its two ends |
| a path | ∇V along it | its two ends |
| flat region | $$Q_x - P_y$$ | a closed walk |
| bent surface | curl **F** | its closed rim |
| a body | div **F** | its closed skin |

In the first line stands the fundamental theorem of lesson 10.3, ∫ f′ dx = f(b) − f(a). In the second stands lesson 16.2: a field that has a height brings the difference of two heights. All five lines say this:

> **Add up the small changes everywhere inside, and what you get is the total on the rim.**

{% include figure.html name="fw-ladder" caption="One idea in three sizes. In each picture the inner borders cancel in pairs, and what is left is the rim: two points, a closed walk, a closed skin." %}

In each line the rim has one dimension less than the region. And a rim has itself no rim: a closed walk has no ends, and a closed skin has no edge. That is the reason for the two zeros of lesson 16.3. The curl of a gradient is 0, because a closed walk has no ends. The divergence of a curl is 0, because a closed skin has no rim.

What is the sentence good for? It is an exchange office. You have a sum that you do not like, and you get another one for it.

- *The rim is easier:* the area of a lake, the volume of a printed part.
- *The inside is easier:* a complicated walk or a skin with many faces, but a bracket or a divergence that is simple, or even 0.
- *Another rim or another surface is easier:* move the loop, or exchange the bag for a disc.
- *Only the rim can be reached:* nobody can put a meter into the middle of the Earth, into a pipe under the road or into each cloud. But one can go round it.

{% include viz.html type="function-plot" family="quilt" caption="A field on a rectangle that is cut into patches. Each patch shows what its own small walk brings. The arrows show the walk along the rim." %}

*Try it:* begin with the first field, which counts area. Change the number of patches: the numbers in them get smaller, and their sum does not move. With the second field some patches bring a gain and others a loss, and the sum of all is still the rim. Then take the third field, the whirl. Every patch brings 0, except the one that holds the centre, and this one brings 6.28. Move the centre out of the rectangle and look at both sums. (The third number adds up bracket times area, with the bracket taken in the middle of each patch. With few patches it is a poor guess, with many a good one, and with the whirl it never notices the centre.)

### Step 8: From the whole to each place

The theorems turn a statement about a large region into a statement about each place, and back. Both ways are used all the time. Here is the first example, and it pays an old debt.

A quantity V in space has the Laplacian 0 everywhere in some region. Think of the temperature inside a block at rest, or of the energy of a charge in empty space. Take a ball in this region, and let M(R) be the mean of V over its *skin*, when the radius is R. What happens to M if the ball grows?

Each point of the skin moves outwards. So V changes there with the slope of V straight outwards, and this is ∇V · **n**. The mean changes with the mean of these slopes:

$$\begin{aligned} M'(R) &= \frac{1}{4\pi R^2}\iint_{\text{skin}}\nabla V\cdot d\mathbf A \\[8pt] &= \frac{1}{4\pi R^2}\iiint_{\text{ball}}\nabla\cdot\nabla V\;dV = 0 \end{aligned}$$

The second line is the divergence theorem, and the divergence of the gradient is the Laplacian, which is 0. (The dV at the end is a small piece of volume and has nothing to do with the V before it.) So M does not change at all. For a tiny ball it is the value in the middle, and so it is that for every ball:

> If the Laplacian of V is 0 in a ball, the mean of V over the skin is exactly the value in the middle.

{% include figure.html name="fw-mean" caption="A ball grows in a region where the Laplacian is 0. Through its skin goes as much slope outwards as inwards, and so the mean over the skin stays what it was at the start: the value in the middle." %}

In lesson 16.3 this was true "for close neighbours", up to small terms. Now it is exact, and for balls of any size, as long as they stay inside the region. And it closes a gap that Problem 9 of lesson 13.7 left open. There an energy with the Laplacian 0 was to have no hollow, so that no arrangement of fixed charges can hold another charge in its place. The proof there needed that not all three second derivatives are 0. Now that is not needed. In a hollow all the close neighbours are higher than the middle. Then their mean is higher too. But the mean *is* the middle. So there is no hollow.

## Where the formula comes from

In Step 2 the small walks were only *nearly* equal to bracket times area. Here is the argument without "nearly". It begins with one box, and it needs only lesson 10.3.

**One rectangle.** Let x go from a to b, and y from c to d. Take the first half of the bracket and add up in the x direction first:

$$\begin{aligned} &\int_c^d\!\!\int_a^b Q_x\,dx\,dy \\[4pt] &\quad = \int_c^d \big[Q(b, y) - Q(a, y)\big]\,dy \end{aligned}$$

That is the fundamental theorem, once for each height y. Read what stands there. Q(b, y) added up over dy is the walk *up* the right side. Minus Q(a, y) is the walk *down* the left side. Now the second half, in the y direction first:

$$\begin{aligned} &\int_a^b\!\!\int_c^d -P_y\,dy\,dx \\[4pt] &\quad = \int_a^b \big[P(x, c) - P(x, d)\big]\,dx \end{aligned}$$

That is the lower side to the right and the upper side to the left. Together they are the four sides of the rectangle, against the clock. For a rectangle Green's theorem is *exact*, however large it is.

**Any region.** Put rectangles together. By Step 1 the theorem holds for the whole heap, also exactly. A lake is not a heap of rectangles. But with small ones you can fill it up to thin slivers along the shore. What does the walk round one sliver bring? Here we may not use the theorem, because it is what we want to prove. But a constant field brings nothing on a closed walk. So take the value of the field at one corner of the sliver away from the field. What is left is small. If the squares have the side h, it is at most a fixed number times h, because the slopes are limited. The way round the sliver is only a few h long. So one sliver brings at most a fixed number times h². The shore crosses about (its length)/h squares, so all slivers together bring at most a fixed number times h. Halve the squares, and this bound is halved. The area of the slivers shrinks in the same way. So nothing is lost in the end.

{% include figure.html name="fw-stair" caption="Squares fill the region up to small slivers along the rim. The rim of the squares is a staircase. It is longer than the shore, however small the squares are, but the walks along both bring nearly the same." %}

Look at the staircase in the picture. Its *length* does not come close to the length of the shore. (On a slanted straight piece at 45° it is always 1.41 times as long.) But its *sum* does. So do not say "the staircase becomes the shore, so everything about it becomes equal". The reason lies in the area between the two.

**A box.** In space nothing new happens. Add up $$R_{z}$$ in the z direction first, and you get R at the top minus R at the bottom, for each (x, y). That is the flow out through the lid plus the flow out through the floor. $$P_x$$ gives the right and the left wall, and $$Q_y$$ the front and the back.

**A bent surface.** Describe it by **r**(u, v), as in lesson 16.4. A step du moves you by $$\mathbf r_u\,du$$, and brings $$\mathbf F\cdot\mathbf r_u\,du$$. So a walk on the surface is a walk on the flat map, in a field with the two parts $$\mathbf F\cdot\mathbf r_u$$ and $$\mathbf F\cdot\mathbf r_v$$. For the map Green's theorem holds. Its bracket is

$$\begin{aligned} &(\mathbf F\cdot\mathbf r_v)_u - (\mathbf F\cdot\mathbf r_u)_v \\[4pt] &\quad = \mathbf F_u\cdot\mathbf r_v - \mathbf F_v\cdot\mathbf r_u \end{aligned}$$

because the two terms with the mixed derivative $$\mathbf r_{uv}$$ cancel. Along the step $$\mathbf r_u$$ the field changes by $$J\mathbf r_u$$, with the table of slopes J. As in Problem 13 of lesson 16.1, split this table into a symmetric part S, half the sum of J and its transpose, and a turning part W, half the difference. The numbers in W are the halves of the parts of the curl **c**. For an arrow **a** the first part of W**a** is ½($$P_y - Q_x$$) times the second part of **a** plus ½($$P_z - R_x$$) times the third, and this is just the first part of ½ **c** × **a**. The two other rows go in the same way. So W works like ½ **c** × . S is symmetric, so it brings the same in both terms and drops out. What is left is

$$\begin{aligned} &\tfrac12(\mathbf c\times\mathbf r_u)\cdot\mathbf r_v - \tfrac12(\mathbf c\times\mathbf r_v)\cdot\mathbf r_u \\[4pt] &\quad = \mathbf c\cdot(\mathbf r_u\times\mathbf r_v) \end{aligned}$$

and that is the curl times the area arrow of the patch. So Stokes' theorem is Green's theorem on the map.

**The names** do not fit the history very well. Joseph-Louis Lagrange, Carl Friedrich Gauss, Mikhail Ostrogradsky and George Green all had pieces or forms of the theorem for bodies between about 1760 and 1830. The theorem for a flat region stands in a paper of Augustin-Louis Cauchy from 1846, without a proof, and Bernhard Riemann proved it in 1851. The theorem for bent surfaces was in a letter that William Thomson wrote to George Stokes in July 1850. Stokes set it as a question in an examination in 1854, and so it got his name.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Draw two patches with a common side, and an arrow round each of them. The common side is walked twice, up and down, and it cancels. So the sum over all patches is the walk along the rim. What one small patch brings, you know already: bracket times area for a walk, divergence times volume for a box. That is all. If you are in doubt about a sign, test with a field for which you know both sides, such as ½(−y, x) on a square, or (x, 0, 0) on a cube.
</div>

So the shore knows nothing about the water. But a sum along the shore is a sum over the inside in disguise, and with the right field each square metre inside counts exactly 1. This also explains why such an app is so good. Each place that a phone notes is wrong by a few metres. For the *length* these errors add up, because every zigzag makes the way longer (lesson 10.11). In the *area* they cancel: a place that is noted too far out adds a thin triangle, and the next one, too far in, takes one away. The program at the end of this page walks round the lake 500 times with errors of 4 metres. The length comes out 4 per cent too long each time. The area is right to about 0.2 per cent.

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The statue at the bottom of the sea

A diver has found a statue of marble, 40 metres down. It weighs 1,350 kilograms, and marble has 2,700 kilograms per cubic metre. The winch on the boat can lift 1,000 kilograms. Sea water has 1,025 kilograms per cubic metre.

**Asked.** How much must the winch carry while the statue hangs in the water? Can the boat take it on board?

**Plan.** The water presses on every spot of the statue, on the nose, the folds of the coat and the soles of the feet, everywhere at a right angle to the skin and deeper down more strongly. To add up all this over such a skin is hopeless. But the skin is closed, and the pressure is a simple function of the place. So exchange the skin for the inside.

{% include figure.html name="fw-statue" caption="The water presses on every spot of the skin, at a right angle to it, and more strongly further down. The sum of all these pushes needs no knowledge of the shape." %}

**Work.** Let z point upwards, with 0 at the surface of the sea. At the depth −z the pressure is

$$p = p_0 - \rho g z$$

with the pressure p₀ of the air, ρ = 1,025 and g = 9.81. The water pushes on a piece with the area arrow d**A** with the force −p d**A**: *inwards*, so against the area arrow. (Inside the statue there is marble and no water. That does no harm. The water counts only on the skin, and for the inside the theorem needs any smooth field that is right on the skin. The formula for p is one. It is the pressure that was there before the statue came.)

*The upward part.* It is −p times the z part of d**A**, and this is the flux of the field (0, 0, −p). Its divergence is −∂p/∂z = ρg, the same everywhere. So

$$\text{lift} = \iiint \rho g\,dV = \rho g V$$

*The sideways part.* It is the flux of (−p, 0, 0), and p does not depend on x. So the divergence is 0, and there is no push sideways.

The lift is the weight of the water that would fill the place of the statue. This is the rule of Archimedes, and now you know why the shape does not come into it.

*Numbers.* The volume is 1,350/2,700 = 0.5 cubic metres. The lift is 1,025 · 0.5 = 512.5 kilograms (as a force, times 9.81: 5,028 newtons). The winch carries

$$1{,}350 - 512.5 = 837.5\ \text{kg}$$

That is less than 1,000. It works.

*At the surface.* Now the statue comes out of the water. If only the volume W is still under water, the lift is 1,025 W, and the winch must carry 1,350 − 1,025 W. It can carry 1,000, so W must be at least 350/1,025 = 0.341 cubic metres. That is 68 per cent of the statue. As soon as a third of it is out of the water, the winch stops.

**Close.** Test the rule on a body where you can add up the skin by hand: a box with a base of 0.5 square metres and a height of 1 metre. On the four sides the pushes cancel. The pressure below is larger than above by 1,025 · 9.81 · 1 = 10,055 pascals, and times 0.5 this is 5,028 newtons ✓. Note what does *not* appear: the depth. At 40 metres the water presses five times as strongly as the air. But it presses everywhere, from above and from below, and an even field brings nothing. *Only the change of the pressure counts.*

**Answer:** The winch carries 838 kilograms under water, but it cannot take the statue out of the sea. They tow it, hanging in the water, to a larger crane in the harbour.

### Example 2: Your move. Where does the hook go?

A factory casts whole walls of houses in concrete. This is the wall under a gable, with a window. The numbers are metres.

{% include figure.html name="fw-panel" caption="The wall with its corners in metres, and the window. The dashed line goes straight up from the centre of mass." %}

The outline is (0, 0), (6, 0), (6, 3), (2, 5), (0, 3), and the window is (3.5, 1), (5, 1), (5, 2.5), (3.5, 2.5). The wall is 20 centimetres thick, and a square metre of it weighs 480 kilograms. A crane is to lift it.

- (a) Find the area of the outline with the rule of the app, the area of the wall without the window, and the mass.
- (b) The triangle from the origin to the side from $$(x_1, y_1)$$ to $$(x_2, y_2)$$ has its centre at a third of the sum of its three corners. Make a formula from this for "area times x of the centre", for any outline. Apply it to the outline of the wall.
- (c) Do the same for the height of the centre. Then take away the window, and give the centre of mass of the wall.
- (d) The crane has one hook. At which point of the upper edge must it hold the wall, so that the wall hangs straight? A worker fastens it to the highest corner instead, because it is so easy to find. By which angle does the wall tilt?
- (e) The file from the drawing office lists the corners of the window *with* the clock. Must the program do something special?

<details class="check" markdown="1">
<summary>Part (a): the area</summary>

The numbers x₁y₂ − x₂y₁ for the five sides are 0, 6 · 3 − 6 · 0 = 18, 6 · 5 − 2 · 3 = 24, 2 · 3 − 0 · 5 = 6 and 0. The sum is 48, and half of it is 24 square metres. The window has 1.5 · 1.5 = 2.25. What is left is 21.75 square metres, and 21.75 · 480 = 10,440 kilograms.

</details>

<details class="check" markdown="1">
<summary>Part (b): the centre, along x</summary>

One corner of each triangle is the origin, so its centre has the x value $$(x_1 + x_2)/3$$. Its area is $$\tfrac12(x_1y_2 - x_2y_1)$$. Multiply and add up:

$$A\,\bar x = \tfrac16\sum\,(x_1 + x_2)(x_1y_2 - x_2y_1)$$

Triangles with a negative area take their share away again, and that is right.

For the wall only three sides count: 12 · 18 + 8 · 24 + 2 · 6 = 216 + 192 + 12 = 420, and a sixth of it is **70**.

(The other way is by Green's theorem. The field (0, x²/2) has the bracket x, so the integral of x over the inside is ½ ∮ x² dy. For straight sides it gives the same.)

</details>

<details class="check" markdown="1">
<summary>Part (c): the height, and the window</summary>

With y in place of x in the first bracket: 3 · 18 + 8 · 24 + 8 · 6 = 54 + 192 + 48 = 294, and a sixth of it is **49**.

The window has its centre at (4.25, 1.75). Its shares are 2.25 · 4.25 = 9.5625 and 2.25 · 1.75 = 3.9375. Take them away and divide by the area that is left:

$$\begin{aligned} \bar x &= \frac{70 - 9.5625}{21.75} = 2.779 \\[10pt] \bar y &= \frac{49 - 3.9375}{21.75} = 2.072 \end{aligned}$$

The window is on the right, so the centre has moved to the left, from 70/24 = 2.917 to 2.779.

</details>

<details class="check" markdown="1">
<summary>Part (d): the hook</summary>

A body hangs so that its centre of mass is straight below the hook. So the hook belongs to x = 2.779. The right side of the roof falls from 5 to 3 on 4 metres, so at x = 2.779 the edge has the height 5 − 0.779/2 = 4.61.

At the highest corner, (2, 5), the hook is 0.779 metres too far to the left, and 5 − 2.072 = 2.928 metres above the centre. The wall turns until the centre hangs below the hook. The angle has the tangent 0.779/2.928 = 0.266. That is **14.9 degrees**. The lower edge of the wall, 6 metres long, then has one end 1.5 metres higher than the other.

</details>

<details class="check" markdown="1">
<summary>Part (e): the direction of the window</summary>

No, it is even welcome. With the clock the area of the window comes out as −2.25, and both shares get a minus as well. So the program simply adds up everything, the outline and all the windows. It is the rule of Step 4: on every part of the rim the concrete lies on the left. *Dangerous* is a file in which the windows go against the clock like the outline. Then they are added, and the wall gets too heavy. A test for the program: a window must have a negative area.

</details>

**Answer:** (a) 24 and 21.75 square metres, 10,440 kilograms. (b) 70, by a sum over the sides. (c) 49; the centre is (2.78, 2.07). (d) At (2.78, 4.61); 14.9° if it is at the top. (e) No, just add up.

**Close.** This is how a drawing program tells you the weight and the centre of any shape. It has no idea what the *inside* is. It goes along the edges once.

### Example 3: Off the usual path. The valve that ought to float

Look into the water tank of a toilet. In many of them a hollow rubber cap lies over the outlet at the bottom. A chain leads from it to the lever. Suppose the cap has straight sides, is 3 centimetres high and has a base of 50 square centimetres, which covers the outlet. It weighs 60 grams. The water stands 24 centimetres high above the outlet.

{% include figure.html name="fw-valve" caption="On the left the cap is closed. Below it is the drain, with no water in it. On the right it has been lifted a little, and now there is water all round." %}

**Asked.** How strongly must the chain pull to open it?

**The wrong turn.** The cap has a volume of 3 · 50 = 150 cubic centimetres. By Example 1 the water lifts it with the weight of 150 grams of water. The cap itself weighs only 60. So it goes up with 90 grams, and the chain need not pull at all.

If that were so, the cap would never stay closed, and every toilet would run day and night.

**What went wrong.** The theorem speaks of a *closed* skin, and in Example 1 there was water on all of it. Here the water touches the top and the sides. Below the cap is the drain, and there is only air. One wall of the skin is missing, and it is exactly the one that would push *up*.

**How to notice.** Before you use the divergence theorem, go round the skin with your finger. At each spot ask: is the field really here? A formula does not tell you that. A drawing does. And a result like "it opens by itself" should be compared with the toilet.

**The right way.** Add up what is there. On the sides the water pushes sideways, and that cancels. On the top it stands 24 − 3 = 21 centimetres high, so it presses down with the weight of 21 · 50 = 1,050 grams of water. Together with the cap itself the chain must pull with 1,050 + 60 = **1,110 grams**.

The wrong answer can also be repaired. On the closed skin the lift is 150. It is the push from below minus the push from above, and the push from below would be 24 · 50 = 1,200. That one is missing here, so take it away: 150 − 1,200 = −1,050 ✓. (The air presses on the water from above and on the cap from below, through the drain. That cancels.)

Now pull the chain. As soon as the cap has moved a little, water runs under it. The skin is closed and wet all round, and *now* Example 1 holds: the cap goes up with 90 grams, it floats, and it stays open without anybody holding the chain. The tank empties. When the water has sunk to the cap, it falls back onto the outlet, and the new water presses it tight.

**Close.** The same small cap is once held down with a kilogram and once lifted with 90 grams, and the only difference is a wall of the skin. Engineers know this well. A ship that has settled into soft mud does not come up with the tide, although it would float easily, until somebody gets water under it.

## What people get wrong

**A skin with a hole in it.** You use the divergence theorem for a bowl, a tent or a roof, and forget that they are open below. *How to notice:* put a marble inside and ask whether it can get out without going through the surface. If it can, close the surface with a flat lid, use the theorem, and take the flux through the lid away again.

**A bad point inside.** The bracket or the divergence is 0 "everywhere", so the result is 0, and in truth it is 2π or 4π. *How to notice:* look for denominators and logarithms in the field, and ask where they fail. If such a point lies inside, cut it out with a small circle or ball. That gives a second rim.

**The direction of the rim.** With the clock all signs are turned. With a hole the inner rim must go the other way round. *How to notice:* walk along the rim in your mind and look to the left. There must be the region. For Stokes use your right hand.

**Along instead of across.** Somebody wants to know how much flows *out* and puts $$Q_x - P_y$$ under the integral, or the other way round. *How to notice:* use a field for which you know the answer. The spring field (x, y) flows out and does not turn. The wheel (−y, x) turns and does not flow out.

**The middle for the whole.** The divergence is taken at one place and multiplied by the volume, although it changes from place to place. *How to notice:* ask whether the number still contains x, y or z. Then it has to stand *under* the integral. The short way is allowed if the divergence is the same everywhere, or if the box is very small.

**"The loop gives 0, so there is nothing inside."** The rim knows only the *sum* of what is inside. A source and a sink of the same strength give 0 together, and Robin's app shows 2.5 hectares for a lake of 47.5. *How to notice:* a total of 0 is one equation. If you want to know that nothing is there, *every* small loop must give 0.

**The corners in a mixed order.** The rule of the app needs the corners in the order in which you walk. If two of them are exchanged, the walk crosses itself, and the result is some other number, and it can look quite reasonable. *How to notice:* draw the points and join them in the order of the list. Or compare with a rough rectangle round the figure.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Take **F** = (x − y², 3xy) and the rectangle with x from 0 to 3 and y from 0 to 2.

- (a) Walk along the four sides, against the clock, and add up the field along the way.
- (b) Find $$Q_x - P_y$$ and add it up over the inside. Compare.
- (c) How much flows out across the rim? Do it on the rim and inside.
- (d) What changes in (a) and what changes in (c) if you walk with the clock?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *Lower side,* y = 0: P = x, and ∫₀³ x dx = 4.5. *Right side,* x = 3: Q = 9y, and ∫₀² 9y dy = 18. *Upper side,* y = 2, from right to left: P = x − 4, and the integral from 3 to 0 is −(4.5 − 12) = 7.5. *Left side,* x = 0: Q = 0. Together 4.5 + 18 + 7.5 = 30.

(b) $$Q_x - P_y$$ = 3y + 2y = 5y. Over y it gives 5 · 2 = 10, and times the width 3 that is 30 ✓.

(c) *On the rim.* Out through the right side goes P at x = 3: ∫₀² (3 − y²) dy = 6 − 8/3 = 10/3. Out through the left side goes −P at x = 0: ∫₀² y² dy = 8/3. Out through the upper side goes Q at y = 2: ∫₀³ 6x dx = 27. Through the lower side, where Q = 0, nothing. Together 33. *Inside.* $$P_x + Q_y$$ = 1 + 3x, and 2 · ∫₀³ (1 + 3x) dx = 2 · (3 + 13.5) = 33 ✓.

(d) In (a) every piece is walked backwards, so the result is −30. In (c) nothing changes: "out" is out, no matter how you walk. Only the formula P dy − Q dx needs the region on the left.

**Check.** Two questions, two brackets, and both times the rim and the inside agree. ✓

**Answer:** (a) 30. (b) 5y, 30. (c) 33 both ways. (d) −30; the 33 stays.

</details>

**2.** Areas from corners.

- (a) The triangle (1, 1), (5, 2), (3, 6).
- (b) The figure with the corners (0, 0), (6, 1), (7, 5), (2, 4).
- (c) Somebody exchanges the second and the third corner of (b): (0, 0), (7, 5), (6, 1), (2, 4). What does the rule give, and what has happened?
- (d) The ellipse x = a cos t, y = b sin t.
- (e) Find the area of (a) again, this time with ∮ x dy.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 1 · 2 − 5 · 1 = −3, then 5 · 6 − 3 · 2 = 24, then 3 · 1 − 1 · 6 = −3. The sum is 18, and the area is 9.

(b) 0, then 6 · 5 − 7 · 1 = 23, then 7 · 4 − 2 · 5 = 18, then 0. The sum is 41, and the area is 20.5.

(c) 0, then 7 · 1 − 6 · 5 = −23, then 6 · 4 − 2 · 1 = 22, then 0. The sum is −1, and the "area" is −0.5. The walk now crosses itself. One part of the figure lies on the left and the other one on the right, and they nearly cancel.

(d) x dy − y dx = ab cos² t dt + ab sin² t dt = ab dt. Half of its integral over a full turn is πab.

(e) On a straight side the mean of x is half the sum of the ends. So ∮ x dy = 3 · 1 + 4 · 4 + 2 · (−5) = 3 + 16 − 10 = 9 ✓.

**Check.** (a) with a rectangle round it: 4 · 5 = 20, minus the three triangles at the corners, 2 + 4 + 5 = 11. That leaves 9 ✓.

**Answer:** (a) 9. (b) 20.5. (c) −0.5: the walk crosses itself. (d) πab. (e) 9.

</details>

**3.** True or false? Give a reason or an example against it.

- (a) If $$Q_x - P_y$$ is 0 at every place where the field exists, every closed walk brings 0.
- (b) As much of an even stream goes into a potato as comes out of it.
- (c) If one closed walk brings 0, the bracket is 0 everywhere inside.
- (d) The flux of a curl through a half ball and through its flat floor is the same, if you count the same side.
- (e) If the divergence is positive everywhere in a ball, more flows out of it than into it.
- (f) If something flows out at every place of the skin, the divergence is positive at every place inside.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) False. The whirl (−y, x)/r² has the bracket 0 wherever it exists, and a walk round the centre brings 2π.

(b) True. An even stream has the divergence 0, and the skin of the potato is closed.

(c) False. Only the *sum* inside is 0. For the field (0, x²/2) the bracket is x, and on a square round the origin the right half cancels the left half.

(d) True. Both have the same rim. Or: together they are a closed skin, and out of that a curl brings 0.

(e) True. The flux out is the sum of only positive numbers.

(f) False. It is enough that the *sum* is positive. Think of a strong source in the middle and a weak sink near the skin.

**Check.** (e) and (f) are the two directions of one sentence, and only one of them is right. The theorem compares sums. From "every part is positive" you may conclude "the sum is positive", and not the other way round. ✓

**Answer:** (a) false, (b) true, (c) false, (d) true, (e) true, (f) false.

</details>

**4.** Choose the easier side, and calculate.

- (a) ∮ eˣ dx + y⁵ dy along the shore of some lake.
- (b) ∮ (3y − sin x²) dx + (8x + √(1 + y⁴)) dy round the circle with the radius 2, against the clock.
- (c) The flux of (x³, y³, z³) out of the ball with the radius 1.
- (d) The flux of (yz, xz, xy) out of a potato.
- (e) The flux of (y², z², 3z) upwards through the dome x² + y² + z² = 4, z ≥ 0.
- (f) The flux of the curl of (−y, x, z²) through a crumpled bag, whose rim is the circle with the radius 3 in the plane z = 0. (Count it to the side that belongs to a walk against the clock, seen from above.)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Inside: the bracket is 0 − 0 = 0, so **0**.

(b) Inside: the bracket is 8 − 3 = 5, and the area is 4π. So 20π = 62.8. (On the rim you would meet the integrals of sin x² and of √(1 + y⁴), and for these there is no formula.)

(c) Inside: the divergence is 3x² + 3y² + 3z² = 3r². Add up shells: ∫₀¹ 3r² · 4πr² dr = 12π/5 = 7.54.

(d) Inside: each part does not depend on its own letter, so the divergence is 0, and the flux is **0**.

(e) The dome is open below. Close it with the disc z = 0. The divergence is 3, and the half ball has the volume ⅔π · 8 = 16π/3, so 16π go out of the closed skin. Through the floor goes (y², 0, 0) · (0, 0, −1) = 0. So all 16π = 50.3 go through the dome.

(f) On the rim: z = 0 there, and ∮ −y dx + x dy is twice the area of the disc, 2 · 9π = 18π = 56.5.

**Check.** (c) on the rim, for the z part only: the flux of (0, 0, z³) is the mean of z⁴ over the sphere times 4π, and the mean of z⁴ is 1/5. Three such parts give 12π/5 ✓.

**Answer:** (a) 0. (b) 20π. (c) 12π/5. (d) 0. (e) 16π. (f) 18π.

</details>

**5.** A flat region has been cut into twelve patches, 0.5 metres wide and 0.5 metres high. In each stands what a small walk round it brings, against the clock. One number cannot be read. The walk round the whole sheet brings 17.

| | | | |
| --- | --- | --- | --- |
| 3 | −1 | 0 | 2 |
| 5 | 4 | ? | 1 |
| 0 | −4 | 6 | −1 |

- (a) Find the missing number.
- (b) What does the walk round the two columns on the left bring?
- (c) The side between the 5 and the 4 brings 1.5 to the walk round the left patch. How much does it bring to the right one?
- (d) Where is the mean profit per area largest, and how large is it?
- (e) Find a block of two patches whose rim brings 0, although something happens inside.
- (f) A cork with a cross floats in the middle of the patch with the 6. How does it turn?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The other eleven add up to 4 + 10 + 1 = 15. So the missing one is 2.

(b) 3 − 1 + 5 + 4 + 0 − 4 = 7.

(c) −1.5. It is the same side, walked the other way.

(d) In the patch with the 6: 6/0.25 = 24 per square metre. It is a mean over the patch. At single places it may be more.

(e) The 4 and the −4 below it. (The 1 and the −1 on the right edge are another such pair.)

(f) The bracket is the curl, and it is 24. The cork turns with half of it, 12 radians per second (if the field is a velocity in metres per second), against the clock. That holds if the bracket is about the same all over the patch.

**Check.** (b) and the two columns on the right, 0 + 2 + 2 + 1 + 6 − 1 = 10, give 7 + 10 = 17 ✓.

**Answer:** (a) 2. (b) 7. (c) −1.5. (d) 24 per square metre, at the 6. (e) The 4 and the −4. (f) Against the clock, about 12 radians per second.

</details>

### In the wild

**6.** *Leak or broken meter?* A water company has divided a small town into four zones and has put a meter into every pipe that leads from one zone to another. All numbers are cubic metres per hour.

{% include figure.html name="fw-zones" caption="Four zones and their meters. Water comes in at A and at D. In each zone stands what the meters in the houses show together." %}

- (a) How much water does the town lose? Which meters do you need for that?
- (b) How much does each zone lose? Where would you dig?
- (c) A week later the meter between A and B shows 220. All others show what they did. What do you find for each zone and for the town? What has happened?
- (d) In another week the supply meter at D shows 230, and all others are as in the drawing. Is it a leak in D or a wrong meter? Can you tell?
- (e) The company can check only a few meters each year. Which ones are the most important?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A zone is a box, and a pipe between two zones is an inner wall. What is "made" inside is minus the loss.

(a) In come 500 + 200 = 700. The houses use 177 + 118 + 95 + 278 = 668. So 32 are lost. You need the two supply meters and the houses, and none of the four meters between the zones.

(b) In minus out minus used:

- A: 500 − 180 − 140 − 177 = 3
- B: 180 − 60 − 118 = 2
- C: 140 − 20 − 95 = 25
- D: 200 + 60 + 20 − 278 = 2

Together 32 ✓. Dig in C.

(c) A: 500 − 220 − 140 − 177 = −37. B: 220 − 60 − 118 = 42. C and D are as before, and so is the town: −37 + 42 + 25 + 2 = 32. A zone cannot lose *minus* 37. One zone has 40 too few, its neighbour has 40 too many, and the whole is untouched. That is an error on an *inner wall*: the meter between A and B shows 40 too much.

(d) D now loses 32 instead of 2, and the town 62 instead of 32. This looks exactly like a new leak in D. From these numbers alone nobody can tell. A second meter in the same pipe could, or a measurement at night, when the houses use almost nothing.

(e) The ones on the rim. An error of an inner meter gives itself away by the pair of plus and minus, and it does not change the total. An error on the rim looks like a leak, and it goes into the total.

**Check.** In (c) the changes are −40 and +40 and in (d) +30 alone. So the pattern shows on which kind of wall the error sits. ✓

**Answer:** (a) 32, from the supplies and the houses. (b) 3, 2, 25, 2: dig in C. (c) The meter from A to B shows 40 too much. (d) No. (e) The meters on the rim.

</details>

**7.** *Rain on a land without rain gauges.* The air carries water as vapour. At the four corners of a large land, balloons rise twice a day and measure how much vapour flows past, in the whole column of air: so many kilograms per second across each metre of a line. Here are the means of ten years, as arrows (to the east, to the north).

| station | place, km | arrow, kg/(m s) |
| --- | --- | --- |
| A | (0, 0) | (160, 40) |
| B | (900, 0) | (170, 60) |
| C | (1200, 800) | (130, 50) |
| D | (200, 1000) | (120, 30) |

On each side take the mean of its two ends.

- (a) How much vapour flows *out* across each of the four sides, in millions of kilograms per second? How much out of the land altogether?
- (b) The land has 880,000 square kilometres. (Check that with the rule of the app.) How many millimetres of water a day stay in the land? 1 kilogram on a square metre is 1 millimetre.
- (c) What does this number say about rain? What does it not say?
- (d) All the rivers of this land meet in one river, and at its mouth flow 9,100 cubic metres a second. Compare.
- (e) Suppose that the instrument at station D had shown 5 per cent more in the first number, 126 instead of 120. What becomes of (b)? Why is the method so delicate?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Nobody has to know what happens inside. The rim is enough: the flow across the rim is the total of what is made or swallowed.

(a) Out across a side goes P̄ Δy − Q̄ Δx, if the land lies on the left.

- AB: 165 · 0 − 50 · 900 = −45,000
- BC: 150 · 800 − 55 · 300 = 103,500
- CD: 125 · 200 + 40 · 1,000 = 65,000
- DA: −140 · 1,000 + 35 · 200 = −133,000

These are kilograms per second and metre, times kilometres. In millions of kilograms per second: −45, 103.5, 65 and −133. The sum is **−9.5**. So 9.5 million kilograms more come in than go out, each second.

(b) The area: ½(0 + 720,000 + 1,040,000 + 0) = 880,000 ✓. In a day come 9.5 million · 86,400 = 8.208 · 10¹¹ kilograms, on 8.8 · 10¹¹ square metres. That is **0.93 millimetres a day**.

(c) It is rain *minus* evaporation. What rains down and dries up again within the land does not cross the rim, and the rim knows nothing about it. It may rain 2 millimetres a day, or 5.

(d) 9,100 cubic metres are 9.1 million kilograms a second, and 0.89 millimetres a day. Over ten years the ground can store only little. So what stays in the land must leave through the river, and the two numbers should agree. They do, to 4 per cent. In a study of the land around the Baltic Sea both numbers were 0.7 millimetres a day.

(e) 126 instead of 120. The arrow of D is in the sides CD and DA, with a half each: ½ · 6 · 200 − ½ · 6 · 1,000 = −2,400. So −9.5 becomes −11.9 million, and 0.93 becomes 1.17 millimetres. An error of 5 per cent at one station changes the result by a quarter. The reason: 178 million come in and 168.5 go out, and the result is the small difference.

**Check.** An even wind must bring 0. Give all four stations (100, 0): the sides bring 0, 80,000, 20,000 and −100,000 ✓.

**Answer:** (a) −45, 103.5, 65, −133; together −9.5. (b) 0.93 mm a day. (c) Rain minus evaporation. (d) 0.89 mm a day. (e) 1.17 mm; a small difference of large numbers.

</details>

**8.** *A clock weighs the Earth.* In 1854 George Airy hung two equal pendulums in a coal mine near Harton in the north of England, one at the top and one 1,256 feet below. The lower one ran faster, by 2.24 seconds a day.

You know from lesson 16.4: a small mass m pulls with Gm/r², straight towards itself. Through a closed skin this brings −4πGm if the mass is inside, and 0 if it is outside.

- (a) The Earth is made of balanced shells, so its pull g depends only on the distance r from the centre. Show that g(r) = G M(r)/r², where M(r) is the mass *inside* r.
- (b) If you go down by a depth c, two things change. You are nearer to the centre, and the shell above you no longer counts. Let R be the radius of the Earth. Let D be the mean mass of one cubic foot of the Earth, and d that of one cubic foot of the rock above. Show that for a small c

$$\frac{g_{\text{below}}}{g_{\text{above}}} \approx 1 + \frac{2c}{R} - \frac{3c}{R}\cdot\frac{d}{D}$$

- (c) When does the pull grow on the way down?
- (d) A pendulum swings in proportion to √g. By which part is the pull greater below?
- (e) R is 20.9 million feet, and Airy found the rock 2.5 times as dense as water. How dense is the Earth?
- (f) Today D is known: 5.51 times water. How much should the lower clock have gained? What does this say about the method?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A mass is a bad point, and a skin round it gets its full share, wherever the mass lies inside. So the skin counts the mass within it.

(a) Take a sphere with the radius r. The pull goes straight inwards and has the same strength g everywhere on it, so the flux is −g · 4πr². It is also −4πG times all the mass inside. Divide: g = G M(r)/r². The shells further out bring nothing.

(b) The whole mass is M = ⁴⁄₃πR³D, and the shell above has 4πR²c · d. So the mass changes by the factor 1 − 4πR²cd/(⁴⁄₃πR³D) = 1 − 3cd/(RD). The distance changes from R to R − c, and 1/(1 − c/R)² ≈ 1 + 2c/R. Multiply, and leave out the tiny product.

(c) If 2 is more than 3d/D, so if d < ⅔D. The rock on top must be lighter than two thirds of the mean.

(d) √g changes by half the part. So the part is 2 · 2.24/86,400 = 0.00005185 = 1/19,286. *This is the number in Airy's report.*

(e) c/R = 1,256/20,900,000 = 0.00006010. So

$$\begin{aligned} 0.0001803\cdot\frac dD &= 0.0001202 - 0.0000519 \\[4pt] &= 0.0000683 \end{aligned}$$

and D = 2.5 · 0.0001803/0.0000683 = **6.6**, compared with water. (Airy took account of the hills and the sea as well, and got 6.57.)

(f) With D = 5.51: 0.0001202 − 0.0001803 · 2.5/5.51 = 0.0000384. Half of it, times 86,400, is 1.66 seconds a day. So Airy was off by only about half a second a day. But the whole effect is less than two seconds, and half a second made the Earth 20 per cent too heavy. A method that lives on a tiny effect needs a very good clock. (It needs the right rock as well. In (e) D is proportional to the 2.5. If the rock is 10 per cent lighter, so is the Earth.)

**Check.** For an Earth that is the same all through, d = D, the formula gives 1 − c/R. By (a) the pull is then proportional to r, and that is the same ✓.

**Answer:** (a) By a sphere with the radius r. (b) Shell away, distance shorter. (c) If d < ⅔D. (d) 1/19,286. (e) About 6.6 times water. (f) 1.66 s; half a second of error makes the Earth 20 per cent too heavy.

</details>

*An addition.* The Earth is more than twice as dense as the rock on top. So something very heavy must lie inside. Lesson 13.12 found the same in another way.

**9.** *Wait two minutes.* On a runway a small plane has to wait for two or three minutes after a very large one has taken off. The reason is invisible. A wing is carried only if the air turns round it: along a loop round the wing the velocity adds up to a total Γ that is not 0. The law is

$$\text{lift per metre of wing} = \rho\,v\,\Gamma$$

At each end of the wing a whirl comes off, a long thread in which the air turns, and it stays behind in the air. Outside the threads the air does not turn: its curl is 0.

{% include figure.html name="fw-wake" caption="A large plane from behind and above. Two threads of whirling air trail from the wings. The loop L round the wing can be pushed off the wing tip only by letting it slide over the thread." %}

A large plane has a mass of 285,000 kilograms and flies at 75 metres per second. The air has 1.2 kilograms per cubic metre, and the two threads are 50 metres apart. Take the wing as 50 metres long, with the same Γ everywhere.

- (a) Find Γ.
- (b) Slide the loop L outwards along the wing, over the tip and off into the open air. There it brings 0. Why does it follow that a whirl *must* come off at the tip, and that a loop round the thread brings the same Γ?
- (c) How fast is the air 8 metres from the middle of a thread?
- (d) Each thread lies in the wind of the other one, 50 metres away. In which direction do they move, and how fast? Where are they after two minutes, if the ground is far below?
- (e) Can a thread simply end somewhere in the middle of the air?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A loop whose total is not 0 is a sign that every surface over this loop is pierced by whirling air.

(a) The lift carries the weight: 1.2 · 75 · Γ · 50 = 285,000 · 9.81. So Γ = 2,795,850/4,500 = **621** square metres per second.

(b) A loop may be moved without changing its total as long as it does not sweep over a place with a curl. Round the wing it brings 621, and out in the open air 0. So on the way it *must* have swept over whirling air, and this air must carry just 621. That is the thread. A loop round the thread alone encloses the same whirling air, and so it brings the same Γ. (The wing itself is no air at all. The loop may not slide *through* it, only along it.)

(c) By symmetry the velocity is the same all round the thread: v · 2πr = 621, so v = 621/(2π · 8) = **12.4 metres per second**. On one side it goes up, on the other side down.

(d) Between the threads the air goes down. (Behind a wing that pushes air downwards it could not be otherwise.) Each thread is carried down by the other one with 621/(2π · 50) = **2.0 metres per second**. In two minutes that is about 240 metres. So a pilot who follows stays *above* the path of the large plane. (Close to a runway the threads cannot sink so far. No air goes into the ground. So they stay about 20 metres above it and drift apart instead, one to the left and one to the right, again with about 2 metres per second. A light wind from the side can hold one of them just over the runway. That is why one has to wait on the ground as well.)

(e) No. Suppose it did. Put a loop round the thread. It brings 621. Now take as the surface over this loop not a disc, but a long bag that goes round the end of the thread. No whirling air goes through this bag, so the loop would have to bring 0. *Same rim, same total.* So the thread must reach the ground, or run round and close to a ring. (In real air it gets wider and weaker with time, and this friction is what the two minutes are for. It is not in the picture.)

**Check.** (c) and (d) use the field Γ/(2πr) of a whirl, and its curl outside is 0, as was demanded ✓. Overviews for pilots give a sinking speed of 200 to 500 feet a minute, which is 1 to 2.5 metres per second ✓.

**Answer:** (a) 621 m²/s. (b) It can lose its total only over whirling air. (c) 12.4 m/s. (d) Down, 2.0 m/s, 240 m. (e) No: a bag over the end would bring 0.

</details>

**10.** *The wheel that reads areas.* In 1854 Jakob Amsler built an instrument of two arms and a little wheel. You draw a pen once round the edge of a figure, and the wheel shows the area. When he died in 1912, his workshop had sold about 50,000 of them. Here is a simpler relative. A straight arm is 20 centimetres long. At one end is the pen, and the other end, the elbow, slides in a straight groove, the x axis. On the arm sits a small wheel that rolls on the paper. It turns only if it moves *crosswise* to the arm. If it moves along the arm, it just slides.

{% include figure.html name="fw-wheel" caption="The arm with the elbow E in the groove and the pen S on the edge of the figure. The short arrow at the pen shows the direction that the wheel counts." %}

- (a) The pen is at (x, y). Write down the arrow of length 1 that is crosswise to the arm at this place. That is the field whose sum the wheel shows.
- (b) Find its bracket. What does the wheel show after one round?
- (c) Test it on the rectangle from (0, 0) to (6, 4), side by side.
- (d) On a map of the scale 1 : 25,000 you go round a forest, and the wheel has rolled 4.6 centimetres. How large is the forest?
- (e) The wheel is not at the pen but somewhere on the arm. Why does it show the same after a full round?
- (f) The wheel can be read to a tenth of a millimetre. How do you measure the area ten times as exactly?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A sum along the edge that gives the area: the bracket must be a constant.

(a) The arm goes from the elbow to the pen by $$(\sqrt{400 - y^2},\ y)$$. Turn it by a quarter and divide by 20:

$$\mathbf F = \tfrac1{20}\,\big({-y},\ \sqrt{400 - y^2}\,\big)$$

(b) Q does not contain x, so $$Q_x = 0$$. And $$-P_y$$ = 1/20. The bracket is 1/20 everywhere. So the wheel shows the area divided by 20 centimetres. **Area = length of the arm times the way of the wheel.**

(c) *Lower side,* y = 0: P = 0, nothing. *Right and left side:* Q is the same on both, once upwards and once downwards, and cancels. *Upper side,* y = 4, from 6 to 0: P = −0.2, and −0.2 · (−6) = 1.2. So the wheel shows 1.2, and 20 · 1.2 = 24 = 6 · 4 ✓.

(d) 4.6 · 20 = 92 square centimetres. A centimetre is 250 metres, so a square centimetre is 62,500 square metres or 6.25 hectares. The forest has **575 hectares**.

(e) Let the wheel be at the distance w from the elbow. The crosswise motion of a point on the arm has two parts: that of the elbow, the same for all points, and the turning of the arm, w times the change of its angle. After a full round the arm is back at its old angle, and the changes add up to 0. So w does not matter.

(f) Go round ten times. The wheel adds up ten areas, and the reading error stays the same. Divide by ten.

**Check.** (b) by units: centimetres of the wheel times centimetres of the arm are square centimetres ✓.

**Answer:** (a) (−y, √(400 − y²))/20. (b) 1/20; area = 20 · reading. (c) 1.2, so 24. (d) 575 hectares. (e) The angle of the arm comes back. (f) Ten rounds.

</details>

### Stretch

**11.** *How many times round?* A star with five points is drawn with one line, without lifting the pen. Its corners lie on a circle with the radius 1, and each stroke goes to the corner after the next.

{% include figure.html name="fw-star" caption="The star, drawn with one line of five strokes. The line goes round some places once and round others twice." %}

- (a) What does the rule of the app give for this walk?
- (b) The five-cornered piece in the middle has its corners at the distance 0.382 from the centre. How large is it?
- (c) What is the true area of the star, and which mistake does the app make?
- (d) Cut the walk at its crossings into simple loops, and show in general: ½ ∮ x dy − y dx adds up *how many times the walk goes round each place*, against the clock.
- (e) What does the app show after three rounds on a running track? And for the figure of an eight? What must a walk be like if it shows 0?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Each stroke turns by 144° as seen from the centre. Its triangle has the area ½ sin 144° = 0.2939. Five of them: **1.469**.

(b) Five triangles with the sides 0.382 and the angle 72°: 5 · ½ · 0.382² · sin 72° = **0.347**.

(c) The five triangles of (a) overlap. Look at the middle: seen from there, the pen goes round *twice* (5 · 144° = 720°). So the middle piece is counted twice, and each point of the star once. The true area is 1.469 − 0.347 = **1.123**.

(d) At a crossing the walk comes to the same place twice. Between these two moments it makes a closed loop. Take this loop out. What is left is a closed walk again, with fewer crossings. Go on until there are only simple loops. The sum does not change by this, because the same pieces are walked. Each simple loop brings its area, with a plus against the clock and a minus with the clock. So a place is counted as often as loops go round it. (If a piece of the way is walked there and back, it brings 0.)

(e) Three times the area of the field. For an eight: one half minus the other half. It shows 0 if everything cancels: an eight with two halves of the same size, or a walk there and back on the same way.

**Check.** The star by another way: it consists of ten triangles with the sides 1 and 0.382 and the angle 36°. 10 · ½ · 0.382 · sin 36° = 1.123 ✓.

**Answer:** (a) 1.469. (b) 0.347. (c) 1.123; the middle is counted twice. (d) By taking out loops. (e) Three times the area; the difference of the halves; equal parts on the left and on the right.

</details>

**12.** *The rim decides everything.* The temperature of a block at rest obeys ∇²T = f, where f describes the heaters inside. (At a heater f is negative, because there it is warmer than the mean of the neighbours.) The temperature on the skin is given. Is there only one possible state inside?

- (a) Show with the product rule: ∇ · (w∇w) = ∇w · ∇w + w ∇²w.
- (b) Suppose there are two states, T₁ and T₂, with the same heaters and the same values on the skin. Let w be their difference. What do you know about w on the skin and about its Laplacian inside?
- (c) Use the divergence theorem for w∇w, and show that w = 0 everywhere.
- (d) Now somebody gives not the temperature on the skin but how fast it rises straight outwards there, ∇T · **n**. (This tells the flow of heat through the skin, which goes the other way, from warm to cold.) How many states are there? And for which heaters is there none at all?
- (e) Let T have the Laplacian 0. Compare it with any other function T + w that has the same values on the skin. Show that the total of ∇T · ∇T over the inside is smaller for T.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The divergence of (w $$w_{x}$$, w $$w_{y}$$, w $$w_{z}$$) is $$w_{x}^2$$ + w $$w_{xx}$$ and the same for y and z. Together that is ∇w · ∇w + w ∇²w.

(b) On the skin w = 0, because both have the same values there. Inside ∇²w = f − f = 0.

(c) Out of the skin goes the flux of w∇w, and there w = 0. So the flux is 0. Inside the divergence is ∇w · ∇w + w · 0. So

$$\iiint \nabla w\cdot\nabla w\;dV = 0$$

A sum of squares can only be 0 if each of them is 0. So ∇w = 0 everywhere, and w is constant. On the skin it is 0, so it is 0 everywhere. *The two states are one and the same.*

(d) Now ∇w · **n** = 0 on the skin, and the flux of w∇w is again 0. So w is constant, but nothing says that it is 0. All states differ only by a constant: the block may be warmer by the same amount everywhere. And by the divergence theorem for ∇T the total of f inside must be the total of ∇T · **n** over the skin, which is given. If this does not fit, there is no state of rest. (A closed box with a heater gets hotter and hotter.)

(e) ∇(T + w) · ∇(T + w) = ∇T · ∇T + 2∇T · ∇w + ∇w · ∇w. The middle part: ∇ · (w∇T) = ∇w · ∇T + w∇²T = ∇w · ∇T, and its total is the flux of w∇T out of the skin, where w = 0. So it is 0, and the last part is not negative. T + w has the larger total, or it is T.

**Check.** In one dimension: T″ = 0 with given ends is a straight line, and there is only one. And (e) says that the straight line is the way between two points with the smallest total of slope squared ✓.

**Answer:** (a) Product rule. (b) w = 0 on the skin, ∇²w = 0 inside. (c) The total of ∇w · ∇w is 0. (d) One, up to a constant; none if the heaters do not fit to the flow through the skin. (e) The mixed part brings 0.

</details>

*Keep (c) and (e).* The paper lab of this stage uses them to repair a picture: the colours on the rim of a hole and the rule "no peaks inside" decide every point in the hole.

**13.** *Why the circle wins.* A closed walk without crossings has the length L. How large can the area inside be? Here is a proof of Erhard Schmidt from 1939, and it uses nothing but the rule of the app.

{% include figure.html name="fw-best" caption="Above the walk, and below it a circle that is exactly as wide. While one finger goes along the walk, another one moves on the circle with the same x." %}

Let the walk lie between the lines x = −r and x = r, and let it touch both. Below it draw a circle with the radius r. Go along the walk against the clock with the length s, so that x′² + y′² = 1. For each point (x, y) of the walk take the point (x, Y) of the circle with the *same x*: on the lower half while the walk is on its way from the left line to the right one, and on the upper half while it is on its way back.

- (a) Why is the area of the walk A = ∮ x y′ ds, and the area of the circle πr² = −∮ Y x′ ds?
- (b) Show: A + πr² ≤ rL. (Read x y′ − Y x′ as a dot product.)
- (c) Conclude: A ≤ L²/(4π).
- (d) The shore of our lake is 2.73 kilometres long. How large could a lake with such a shore be at most? What part of it has ours?
- (e) An advertisement praises a lake "with a shore of 3 kilometres and 80 hectares of water". What do you say?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The field (0, x) has the bracket 1, and so has (−y, 0). The first one is used for the walk and the second one for the circle. (The point on the circle may go back and forth when the walk does. What is walked there and back brings 0, and in the end it has gone round once.)

(b) Add the two: A + πr² = ∮ (x y′ − Y x′) ds. In the brackets stands the dot product of (x, −Y) and (y′, x′). A dot product is at most the product of the lengths (lesson 12.2). The first length is √(x² + Y²) = r, because (x, Y) lies on the circle. The second one is √(y′² + x′²) = 1. So the sum is at most r · L.

(c) By lesson 5.10, twice the geometric mean of two numbers is at most their sum:

$$2\sqrt{A\cdot\pi r^2} \le A + \pi r^2 \le rL$$

Square it: 4Aπr² ≤ r²L². The r² drops out, and A ≤ L²/(4π).

(d) 2.73²/(4π) = 0.593 square kilometres, 59.3 hectares. Ours has 47.5, which is 80 per cent.

(e) With 3 kilometres the most is 9/(4π) = 0.716 square kilometres, 71.6 hectares. So one of the two numbers is wrong.

**Check.** For a circle L = 2πr, and L²/(4π) = πr² ✓. So the bound is reached.

**Answer:** (a) Two fields with the bracket 1. (b) Dot product with lengths r and 1. (c) A ≤ L²/(4π). (d) 59.3 hectares; 80 per cent. (e) Impossible: at most 71.6 hectares.

</details>

## In a paper

Brian Mirtich, "Fast and Accurate Computation of Polyhedral Mass Properties", *Journal of Graphics Tools*, volume 1, number 2, 1996, pages 31 to 50. The numbers of the formulas and the quotations are from the author's own version of 15 pages.

**The task.** In a computer game a crate falls down the stairs. To know how it turns and bounces, the program needs ten numbers for each body: its mass, the place of its centre of mass, and six numbers that say how hard it is to turn it about each axis (lesson 13.11 has the moment of inertia). All ten are integrals over the inside. But the program has no inside. It has a list of flat faces with their corners, a *polyhedron*. The body may have hundreds of faces, notches and tunnels. How do you get the ten numbers quickly, and with nearly no error?

**The idea.** In his words:

> The basic idea is to use the divergence theorem to reduce each of the volume integrals (18–27) to a sum of surface integrals over the individual faces of the polyhedron. Each of these surface integrals are evaluated in terms of integrals over a planar projection of the surface. For polygons in the plane, Green's theorem reduces the planar integration to a sum of line integrals around the edges of the polygon.

It is the whole lesson in three sentences: from the body to its skin, from the skin to a shadow, from the shadow to its rim. Then only the corners are left.

{% include figure.html name="fw-reduce" caption="The way of the paper, for the slanted pyramid of its first table. The integral over the body becomes one over the slanted face, then one over the shadow of this face, then one along the edges of the shadow." %}

**Count along.** The ten integrals have the names T₁ (of 1), $$T_x$$ (of x), $$T_{x^2}$$ (of x²), $$T_{xy}$$ (of xy), and so on.

*From the body to the skin.* For $$T_x$$ one needs a field with the divergence x. The paper chooses (½x², 0, 0), "a particularly simple choice", because two of its parts are 0. The outward normal of a flat face is constant and can stand in front:

$$T_x = \tfrac12\sum_{\text{faces}} \hat n_x\int_{\mathcal F} x^2\,dA \tag{30}$$

*From the skin to the shadow.* A face lies slanted in space. So look at its shadow Π on one of the three coordinate planes. In lesson 16.4 each part of an area arrow was the area of a shadow. Turned round, the area on the face is the area of the shadow divided by $$\lvert\hat n_\gamma\rvert$$, where γ is the direction in which the shadow falls:

$$\int_{\mathcal F} f\,dA = \frac{1}{\lvert\hat n_\gamma\rvert}\int_\Pi f\,d\alpha\,d\beta \tag{40}$$

(On the right side the third coordinate in f is calculated from the plane of the face.) The letters α, β, γ stand for x, y, z in one of three orders, and the program chooses for each face the order with the largest shadow.

*From the shadow to its rim.* Now Green's theorem, in the form for flows:

$$\int_\Pi \nabla\cdot\mathbf H\,dA = \oint_{\partial\Pi} \mathbf H\cdot\hat{\mathbf m}\,ds \tag{69}$$

∂Π is the usual sign for the rim of Π, and $$\hat{\mathbf m}$$ points outwards. On a straight edge everything is a polynomial, and only the end points are left. For example, for a shadow whose corners go against the clock:

$$\begin{aligned} \int_\Pi \alpha\,dA = \tfrac16\sum_{\text{edges}} & (\beta_{e+1} - \beta_e) \\[4pt] & \cdot(\alpha_{e+1}^2 + \alpha_{e+1}\alpha_e + \alpha_e^2) \end{aligned} \tag{90}$$

**Work it.** Table 1 of the paper has a test body: the pyramid with the corners (0, 0, 0), (5, 0, 0), (0, 4, 0) and (0, 0, 3). Its volume is 10.

- (a) Find $$T_x$$ and $$T_{x^2}$$ by (30) and its sister with ⅓x³. Which faces count? (For the triangle with the corners (0, 0), (1, 0), (0, 1) you may use: the integral of (1 − u − v)² is 1/12, and that of (1 − u − v)³ is 1/20.)
- (b) Where is the centre of mass?
- (c) Calculate ∫ y dA over the shadow in the plane of y and z with (90), and check it in another way.
- (d) The table gives 16 for $$T_{y^2}$$ and 9 for $$T_{z^2}$$. Let each unit of volume have the mass 1. Find the moment of inertia about the x axis, and from it the one about the parallel axis through the centre of mass.
- (e) Which shadow does the paper choose for the slanted face, and why the largest?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A face counts only if its normal has an x part. Two faces contain the x axis, so theirs has none. The face in the plane x = 0 has one, but on it x² = 0. Only the slanted face is left. There $$\hat n_x\,dA$$ is dy dz, the shadow on the plane of y and z, and x = 5(1 − y/4 − z/3). With u = y/4 and v = z/3 the shadow becomes the small triangle, and dy dz = 12 du dv:

$$\begin{aligned} T_x &= \tfrac12\cdot25\cdot12\cdot\tfrac1{12} = 12.5 \\[4pt] T_{x^2} &= \tfrac13\cdot125\cdot12\cdot\tfrac1{20} = 25 \end{aligned}$$

Both are in the table ✓.

(b) 12.5/10 = 1.25 along x, and in the same way 1 along y and 0.75 along z. This is a quarter of each edge, as it must be for a pyramid: the mean of its four corners.

(c) The corners (y, z) are (0, 0), (4, 0), (0, 3). On the first edge z does not change. On the second it grows by 3, and the bracket is 0 + 0 + 16. On the third all y are 0. So 3 · 16/6 = 8. *Another way:* the area is 6, and the mean of y is a third of 0 + 4 + 0. 6 · 4/3 = 8 ✓.

(d) The squared distance from the x axis is y² + z², so 16 + 9 = 25. The mass is 10, and the centre lies at the squared distance 1² + 0.75² = 1.5625 from the axis. Lesson 13.11: 25 − 10 · 1.5625 = 9.375.

(e) The normal has the direction (1/5, 1/4, 1/3). The third part is the largest, so the shadow falls on the floor. It has the area ½ · 5 · 4 = 10, against 6 and 7.5 for the two others. One divides by $$\lvert\hat n_\gamma\rvert$$. If the shadow is only a narrow strip, this number is close to 0, and small rounding errors become large.

**Answer:** (a) 12.5 and 25; only the slanted face. (b) (1.25, 1, 0.75). (c) 8. (d) 25 and 9.375. (e) The one on the floor; to divide by a number that is not small.

</details>

**What came out.** For the pyramid and for a cube all values were right to at least 15 digits. The pyramid took 64 millionths of a second, on a computer of 1996. Then Mirtich took balls made of triangles, with 20 faces at first and four times as many at each further step. The volume should be ⁴⁄₃π = 4.189:

| faces | T₁ | missing |
| --- | --- | --- |
| 20 | 2.536 | 1.653 |
| 80 | 3.659 | 0.530 |
| 320 | 4.047 | 0.142 |
| 1,280 | 4.153 | 0.036 |
| 5,120 | 4.180 | 0.009 |
| 20,480 | 4.187 | 0.002 |

Is the method that bad for few faces? No. The paper is careful to keep two errors apart. The volume of the *body with 20 faces* is 2.536, and the program finds it exactly. What is missing lies between this body and the ball: "These latter errors should not be attributed to the algorithm itself." With each step the triangles are half as wide, and the missing part falls to a quarter. That is the law of lesson 10.9.

**Read closely.** First, how many rims has a face? The paper promises: "There are no restrictions on the convexity or genus of the polyhedra, nor on the shape of the bounding faces." But its theorem speaks of "a region in the plane bounded by the single curve ∂Π", and the program goes once round the corners of a face. The front wall of a house with a window has *two* rims. As it stands, the program cannot take it. The repair is Step 4 of this lesson: go round the window in the other direction as well, or cut the wall from the edge to the window and walk along the cut twice.

Second, the theorem is said to hold "for any vector field F defined on V". You know better. Take the spring field 1/r², and give it the value 0 in the middle, so that it is defined everywhere. Its flux out of a ball is 4π, and its divergence is 0 everywhere except in one point. The field must also be *smooth*. For the polynomials of this paper that is no question.

Third, a number that does not mean what it says. To judge the errors, the paper compares each body with two balls, one round it and one "inscribed" in it. For 20,480 faces the volumes of these balls are said to differ by 2.8 · 10⁻³. The program below builds the same bodies, and it finds all the values of the table above. But a ball that fits *inside* all faces differs by 3.6 · 10⁻³. The 2.8 belong to a ball that touches the faces *furthest* from the centre, and it sticks out through many of the others. Nothing in the paper falls with this, because the missing volume is only 2.3 · 10⁻³. *But if you repeat a calculation and one number does not come out, do not stop at "rounding". Find out what the number is.*

**Four things for a reader.**

- With every "we reduce this to that", ask which dimension goes away and which theorem does it.
- Ask of each closed curve in a theorem: may there be holes? In which direction are the rims walked?
- Test with a body for which you know the answer, and then with one that has a hole.
- Keep the error of the *model* and the error of the *calculation* apart. More digits help against the second one only.

## In code

Optional. Nothing later depends on it.

`area` is the rule of the app. `loop` adds up any field along a closed walk, and `inside` adds up a bracket over small squares. It uses `turns`, which finds out how many times the walk goes round a place, by adding up the angle under which one sees each piece. The last part walks round the lake 500 times and gives every place an error of about 4 metres.

```python
import math
import random

LAKE = [(0, 0), (4, -1), (7, 1), (8, 5), (5, 7), (3, 5), (1, 6), (-1, 3)]
EIGHT = [(3, 5), (4, -1), (0, 0), (-1, 3), (1, 6),
         (3, 5), (4, -1), (7, 1), (8, 5), (5, 7)]


def steps(corners):
    """The pieces of a closed walk, from each corner to the next."""
    return zip(corners, corners[1:] + corners[:1])


def area(corners):
    return sum(a[0] * b[1] - b[0] * a[1] for a, b in steps(corners)) / 2


def length(corners):
    return sum(math.dist(a, b) for a, b in steps(corners))


def loop(field, corners, n=200):
    """Add up a field along the closed walk."""
    total = 0
    for (x, y), (u, v) in steps(corners):
        for k in range(n):
            t = (k + 0.5) / n
            p, q = field(x + t * (u - x), y + t * (v - y))
            total += (p * (u - x) + q * (v - y)) / n
    return total


def turns(x, y, corners):
    """How many times does the walk go round this point?"""
    angle = 0
    for a, b in steps(corners):
        p, q, r, s = a[0] - x, a[1] - y, b[0] - x, b[1] - y
        angle += math.atan2(p * s - q * r, p * r + q * s)
    return round(angle / (2 * math.pi))


def inside(gain, corners, h=0.05):
    """Add up profit times area over small squares inside the walk."""
    total = 0
    for i in range(int(-2 / h), int(9 / h)):
        for j in range(int(-2 / h), int(8 / h)):
            x, y = (i + 0.5) * h, (j + 0.5) * h
            total += turns(x, y, corners) * gain(x, y) * h * h
    return total


def shore(corners, gap, error):
    """Places along the shore, each measured with a random error."""
    places = []
    for a, b in steps(corners):
        n = max(1, round(math.dist(a, b) / gap))
        for k in range(n):
            places.append(tuple(random.gauss(p + k / n * (q - p), error)
                                for p, q in zip(a, b)))
    return places


def spread(values):
    mean = sum(values) / len(values)
    return mean, math.sqrt(sum((v - mean) ** 2 for v in values) / len(values))


if __name__ == "__main__":
    print("the app, in hectares")
    for name, walk in (("against the clock", LAKE),
                       ("with the clock", LAKE[::-1]), ("eight", EIGHT)):
        print(f"  {name:18}{area(walk):7.1f}")
    print("both sides of the theorem")
    for name, field, gain in (
            ("(-y, x)", lambda x, y: (-y, x), lambda x, y: 2),
            ("(-y*y, 0)", lambda x, y: (-y * y, 0), lambda x, y: 2 * y),
            ("(y, x)", lambda x, y: (y, x), lambda x, y: 0)):
        rim = abs(round(loop(field, LAKE), 1))
        print(f"  {name:12} rim {rim:6.1f}   inside {inside(gain, LAKE):6.1f}")
    random.seed(5)
    runs = [shore(LAKE, 0.2, 0.04) for _ in range(500)]
    print("places wrong by about 4 metres each, 500 walks")
    print("  area    {:.2f} +- {:.2f} ha".format(*spread(list(map(area, runs)))))
    print("  shore   {:.2f} +- {:.2f} km".format(
        *spread([length(r) / 10 for r in runs])))
```

It prints:

```text
the app, in hectares
  against the clock    47.5
  with the clock      -47.5
  eight                 2.5
both sides of the theorem
  (-y, x)      rim   95.0   inside   95.1
  (-y*y, 0)    rim  268.7   inside  269.0
  (y, x)       rim    0.0   inside    0.0
places wrong by about 4 metres each, 500 walks
  area    47.50 +- 0.09 ha
  shore   2.84 +- 0.02 km
```

The rim and the inside agree up to the slivers along the shore. In the last lines the area is right on average, and a single walk misses it by about 0.09 hectares, or 0.2 per cent. The length is too long in every walk: 2.84 kilometres instead of 2.73. Both are made from the same places. *One sum forgives errors, and the other one collects them.*

**Your turn.** Repeat the test of the paper. Write a function that finds T₁ and $$T_{x^2}$$ of a body from its triangles. (For the pyramid from the origin to a triangle the integral of x² is its volume times (a² + b² + c² + (a + b + c)²)/20, where a, b, c are the x values of the three corners.) Test it with the pyramid of Table 1. Then build the body with 20 equal triangles in the ball with the radius 1, cut each triangle into four, push the new corners out onto the ball, and do this five times. At last find the largest ball that fits inside.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def volume(faces):
    """A body from its triangles, each against the clock from outside."""
    one = xx = 0
    for a, b, c in faces:
        # six times the pyramid from the origin to this triangle
        six = (a[0] * (b[1] * c[2] - b[2] * c[1])
               + a[1] * (b[2] * c[0] - b[0] * c[2])
               + a[2] * (b[0] * c[1] - b[1] * c[0]))
        one += six / 6
        x = [a[0], b[0], c[0]]
        xx += six * (sum(v * v for v in x) + sum(x) ** 2) / 120
    return one, xx


def reach(a, b, c):
    """How far is the plane of this triangle from the origin?"""
    u, v = ([q - p for p, q in zip(a, d)] for d in (b, c))
    across = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2],
              u[0] * v[1] - u[1] * v[0])
    return volume([(a, b, c)])[0] * 6 / math.hypot(*across)


def middle(a, b):
    """The middle of an edge, pushed out onto the ball."""
    m = [p + q for p, q in zip(a, b)]
    return tuple(v / math.hypot(*m) for v in m)


def ball():
    """The twenty faces of the icosahedron with its corners on the ball."""
    g = (1 + math.sqrt(5)) / 2
    far = [(0, s, t * g) for s in (1, -1) for t in (1, -1)]
    far = [c[k:] + c[:k] for c in far for k in range(3)]
    faces = []
    for a in far:
        for b in far:
            for c in far:
                near = all(abs(math.dist(p, q) - 2) < 1e-9
                           for p, q in ((a, b), (b, c), (c, a)))
                if near and a == min(a, b, c) and volume([(a, b, c)])[0] > 0:
                    size = math.hypot(*a)
                    faces.append(tuple(tuple(v / size for v in p)
                                       for p in (a, b, c)))
    return faces


box = [(x, y, z) for x in (0, 5) for y in (0, 4) for z in (0, 3)]
o, p, q, r = box[0], box[4], box[2], box[1]
print("tetrahedron", volume([(o, q, p), (o, p, r), (o, r, q), (p, q, r)]))
faces = ball()
for step in range(1, 7):
    one, xx = volume(faces)
    print(f"{step}{len(faces):7}{one:8.3f}{xx:9.4f}")
    planes = [reach(*f) for f in faces]
    faces = [t for a, b, c in faces
             for d, e, f in [(middle(a, b), middle(b, c), middle(c, a))]
             for t in ((a, d, f), (d, b, e), (f, e, c), (d, e, f))]
print(f"ball    {4 * math.pi / 3:8.3f}{4 * math.pi / 15:9.4f}")
for name, r in (("nearest", min(planes)), ("farthest", max(planes))):
    print(f"ball that touches the {name} faces: smaller by"
          f" {4 * math.pi / 3 * (1 - r ** 3):.1e}")
```

```text
tetrahedron (10.0, 25.0)
1     20   2.536   0.3670
2     80   3.659   0.6692
3    320   4.047   0.7911
4   1280   4.153   0.8258
5   5120   4.180   0.8347
6  20480   4.187   0.8370
ball       4.189   0.8378
ball that touches the nearest faces: smaller by 3.6e-03
ball that touches the farthest faces: smaller by 2.8e-03
```

All six rows are the ones of the paper, to the last digit, and so is the pyramid. The last two lines are the point of the third remark above. The paper gives 2.8 · 10⁻³ for the ball inside, and that is the ball that touches the farthest faces.

</details>
