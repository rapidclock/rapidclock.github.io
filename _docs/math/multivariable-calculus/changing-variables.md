---
title: "Changing Variables"
description: "A volcano has thrown ash over the land, and the wind has blown it to one side. How much ash is it? In x and y the sum is hopeless. In distance and direction it takes one line, if you remember that cells far away are larger. You learn where this factor comes from, how to find it for any new pair of letters with one determinant, and how to add up over discs, cylinders and balls. Then you find out how much light of a lamp lands on a table, why the core of the Earth must be heavy, why the mean temperature of the globe cannot be read off a table of latitudes, and why nearly all of a ball in many dimensions is peel. The paper builds a machine for pictures around a determinant that costs nothing."
level: Advanced
time: 4 h
math: true
prereqs:
  - /math/multivariable-calculus/double-and-triple-integrals/
  - /math/multivariable-calculus/jacobians-hessians-and-second-order-approximation/
  - /math/trigonometry/polar-coordinates-and-parametric-curves/
next:
  - /math/multivariable-calculus/the-gaussian-integral/
---

## The problem

A volcano has been quiet again for a week. A team drives through the country with a spade and measures how thick the ash lies. All around the crater it gets thinner with the distance, and since the wind blew to the east, there is more of it in the east. Their numbers fit the rule

$$h = 20\,e^{-r/5}\,(1 + 0.8\cos\theta)$$

in centimetres, with r kilometres from the crater and the angle θ measured from the east. Five kilometres to the east lie 13 cm, five kilometres to the west 1.5 cm.

{% include figure.html name="cv-ash" caption="Lines of equal thickness around the crater. Each square is 5 km wide." %}

**How much ash has come down in all?** The number decides how the eruption is ranked, and how many lorries are needed.

It is a double integral: thickness times area, added over the whole country. But what would you write? In x and y the rule becomes a monster with roots and fractions. In r and θ it is a product of two simple factors. So you would like to integrate over r and over θ. Can you just write dr dθ instead of dx dy?

## Building the idea

### Step 1: Cells that fit the shape

Do not cut the country into squares. Cut it with circles around the crater and with rays from the crater. A cell then lies between the distances r and r + dr and between the directions θ and θ + dθ.

How large is it? In the direction outwards it is dr long. Across it is *not* dθ long. An angle is not a length. The arc at the distance r is r dθ long (lesson 6.1). A small cell is nearly a rectangle with these two sides:

$$dA = dr\cdot r\,d\theta = r\,dr\,d\theta$$

{% include figure.html name="cv-cells" caption="Two cells with the same dr and the same step in the angle. The outer one is three times as far away and three times as large." %}

The factor r says what everybody knows from a pizza: the same slice is wider at the crust. *Two cells with the same dr and dθ are not equally large. The one farther out counts more.*

Now the ash. Limits first: r goes from 0 on without end, and θ goes once around, from 0 to 2π. The integrand is a product, and so is the region, since no limit contains a letter. So both integrals fall apart (lesson 13.11):

$$\begin{aligned} &\int_0^{2\pi}\int_0^\infty 20\,e^{-r/5}(1 + 0.8\cos\theta)\;r\,dr\,d\theta \\[4pt] &\quad = 20\cdot\int_0^\infty r\,e^{-r/5}\,dr \\[4pt] &\qquad\quad \cdot\int_0^{2\pi}(1 + 0.8\cos\theta)\,d\theta \\[4pt] &\quad = 20\cdot 25\cdot 2\pi \approx 3142 \end{aligned}$$

The unit is centimetres times square kilometres. One centimetre on a square kilometre is 10,000 cubic metres. So about 31 million cubic metres of ash have come down.

Two things are worth a look. The wind has dropped out: ∫ cos θ dθ over a full turn is 0. *The wind moves the ash, but it does not make more of it.* And without the factor r the result would be 20 · 5 · 2π = 628, five times too little. The unit would have given it away: centimetres times kilometres is not a volume.

### Step 2: Read the limits as a box

In polar coordinates a disc is the simplest region of all: r from 0 to R, θ from 0 to 2π. Both limits are numbers. In a plane with the axes r and θ it is a *rectangle*. That is the real gain. The change of letters has turned a round region into a box.

| Region | Limits |
| --- | --- |
| disc of radius R | r: 0 to R, θ: 0 to 2π |
| ring | r: a to b, θ: 0 to 2π |
| slice of a disc | r: 0 to R, θ: α to β |
| disc through 0, centre (a, 0) | r: 0 to 2a cos θ, θ: −π/2 to π/2 |

The last line shows that an inner limit may contain the outer letter, as always. The ray in the direction θ leaves this disc at r = 2a cos θ.

**When are polar coordinates worth it?** Look for one of two signs: the edge of the region is round, or the function contains x² + y². Best is both. The volume under the tent z = 4 − x² − y² above the ground is such a case. The edge is the circle with radius 2, and x² + y² = r²:

$$\int_0^{2\pi}\int_0^2(4 - r^2)\,r\,dr\,d\theta = 2\pi\,(8 - 4) = 8\pi$$

In x and y you would need limits with √(4 − x²) and a page of roots.

### Step 3: Any change of letters

Now the general question. You replace x and y by new letters u and v. So x and y are functions of u and v, a map from the (u, v) plane to the (x, y) plane. A small square with the sides du and dv is carried over. What becomes of its area?

Seen from close up every smooth map is a matrix (lesson 13.5). It is the Jacobian matrix, and its columns say where the two sides go:

$$J = \begin{pmatrix} \partial x/\partial u & \partial x/\partial v \\ \partial y/\partial u & \partial y/\partial v \end{pmatrix}$$

The small square becomes a small parallelogram. By lesson 12.8 its area is the size of the determinant times the old area:

$$dx\,dy \;\longrightarrow\; \lvert\det J\rvert\;du\,dv$$

This number is called the **Jacobian determinant**. For polar coordinates, x = r cos θ and y = r sin θ:

$$\begin{aligned} &\det\begin{pmatrix} \cos\theta & -r\sin\theta \\ \sin\theta & r\cos\theta \end{pmatrix} \\[4pt] &\quad = r\cos^2\theta + r\sin^2\theta = r \end{aligned}$$

There it is again, this time without a picture.

{% include figure.html name="cv-map" caption="A small square in the plane of the new letters and its image. The image is nearly a parallelogram, and the determinant says how much larger it is." %}

So the rule is: **put the new letters into the function, find limits for the new letters, and multiply by the size of the Jacobian determinant.**

$$\begin{aligned} &\iint_R f(x, y)\,dx\,dy \\[4pt] &\quad = \iint_S f\big(x(u, v),\,y(u, v)\big)\,\lvert\det J\rvert\,du\,dv \end{aligned}$$

This is the substitution of lesson 10.5 with more letters. There, dx became (dx/du) du. One letter has a length factor, two letters have an area factor, three a volume factor.

### Step 4: New letters for a slanted region

The square with the corners (1, 0), (0, 1), (−1, 0) and (0, −1) stands on its tip. You want ∬ (x + y)² dA over it. With x and y you have to cut it in pieces. But its edges are the lines x + y = 1, x + y = −1, x − y = 1 and x − y = −1. *Take what the edges tell you:* u = x + y and v = x − y. Then the region is the box −1 ≤ u ≤ 1, −1 ≤ v ≤ 1, and the function is u².

The factor is asked for as ∂(x, y) by ∂(u, v), but you know u and v as functions of x and y. No need to solve. The way back has the inverse matrix (lesson 13.5), and so the *inverse* determinant. Here

$$\begin{aligned} &\det\begin{pmatrix} \partial u/\partial x & \partial u/\partial y \\ \partial v/\partial x & \partial v/\partial y \end{pmatrix} \\[4pt] &\quad = \det\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix} = -2 \end{aligned}$$

So one unit of area in (x, y) becomes 2 units in (u, v). The other way it is ½:

$$\int_{-1}^{1}\int_{-1}^{1}u^2\cdot\tfrac12\,du\,dv = \tfrac12\cdot\tfrac23\cdot 2 = \tfrac23$$

A test with f = 1: ½ · 2 · 2 = 2, and a square with the diagonal 2 has the area 2. ✓ *Always make this test. If the factor stands the wrong way round, the area shows it at once.*

{% include viz.html type="function-plot" family="cells" %}

*Try it:* take the polar net and pull the first slider outwards. The cell on the right grows, although the one on the left stays the same. Then make the cell smaller, and watch how the ratio of the areas comes closer to the determinant. In the net of parabolas, find the place where the determinant is 0.

### Step 5: Three letters

**Cylinder coordinates** are polar coordinates with a height: r, θ and z. The cell has the sides dr, r dθ and dz:

$$dV = r\,dr\,d\theta\,dz$$

**Spherical coordinates** describe a point by its distance ρ from the centre, by the angle φ down from the north pole, and by the angle θ around the axis, like a place on the globe. A small step in each letter goes this far:

- ρ grows by dρ: the step is dρ, straight outwards.
- φ grows by dφ: the step is ρ dφ, along a line from pole to pole.
- θ grows by dθ: you walk on a circle around the axis. Its radius is not ρ but ρ sin φ. So the step is ρ sin φ dθ.

The three steps stand at right angles to each other. So the small box has the volume

$$dV = \rho^2\sin\varphi\;d\rho\,d\varphi\,d\theta$$

{% include figure.html name="cv-sphere" caption="A small box in spherical coordinates. The circle around the axis gets smaller towards the pole, and with it the third side of the box." %}

The sine matters. Near the pole the same steps in the angles give tiny boxes. On a globe the fields between the lines of latitude and longitude shrink to slivers in the far north.

A whole ball has φ from 0 to π and θ from 0 to 2π:

$$\begin{aligned} V &= \int_0^R\rho^2\,d\rho\,\cdot\int_0^\pi\sin\varphi\,d\varphi\,\cdot\int_0^{2\pi}d\theta \\[4pt] &= \tfrac13R^3\cdot 2\cdot 2\pi = \tfrac43\pi R^3 \end{aligned}$$

If a function depends on ρ alone, the two angles always give 4π together. Then ∭ f dV = ∫ f(ρ) · 4πρ² dρ: the ball as an onion, layer by layer.

**A warning about letters.** Many books on physics call the angle from the pole θ and the angle around the axis φ, just the other way. On maps the latitude is counted from the equator, and then the factor is a cosine. *Look for the angle that is measured from the axis. Its sine is the factor.*

## Where the formula comes from

**The polar cell, exactly.** A slice of a disc with the angle dθ and the radius r has the area ½r² dθ. The cell is the difference of two such slices:

$$\tfrac12(r + dr)^2\,d\theta - \tfrac12r^2\,d\theta = \Big(r + \frac{dr}2\Big)dr\,d\theta$$

So the exact factor is the *middle* radius. When the cells shrink, dr/2 disappears beside r.

**The general factor.** Take the small square with a corner at (u, v). To first order, the step (du, 0) is carried to du times the first column of J, and (0, dv) to dv times the second column. These two arrows span a parallelogram with the area $$\lvert\det J\rvert$$ du dv. The real image differs from it a little, since the map is curved. But the differences are of second order (lesson 13.5): if you halve the sides, the area falls to a quarter, and the error of the area to about an eighth. There are four times as many cells. So the error of the whole sum halves, and it goes to 0.

**Why the size, and not the sign?** A negative determinant means that the map turns the cell over, like a mirror. Its area is still positive. In lesson 10.5 the sign was kept, because there the limits could run backwards. Here the region is only a set of points, without a direction.

**Two conditions.** No point may be counted twice. So the map must hit each point of R exactly once. Single lines and points do not matter, since they have no area: for the disc, r = 0 gives the centre for every θ, and that does no harm. And the determinant must not change its sign inside the region. Where it does, the map folds. An example: x = u² and y = v, with u from −1 to 1 and v from 0 to 1. The determinant 2u changes its sign at u = 0. The image is the unit square with the area 1, but the rule gives ∬ $$\lvert 2u\rvert$$ du dv = 2, because each x between 0 and 1 is hit from u and from −u. The second condition alone is not enough: with θ from 0 to 4π the factor is r everywhere, and still the disc is counted twice.

**The spherical factor by determinant.** The columns of the Jacobian are the three small steps, and they stand at right angles. By lesson 12.8 the determinant of such a matrix is, up to the sign, the product of the lengths of its columns: 1 · ρ · ρ sin φ.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Draw one cell. How far do you move if only the first letter takes a small step? How far if only the second does? If the two steps stand at right angles, multiply their lengths. If they do not, put them as columns in a determinant. Then test the factor with f = 1 on a region whose area you know.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The lamp over the round table

**Asked.** A small lamp hangs 0.8 m above the middle of a round table with a radius of 0.6 m. It shines equally in all directions, with 100 candela. How much of its light lands on the table? What share of the whole is that?

The laws of light: at the distance d, a surface that faces the lamp gets 100/d² lux. If the light comes in at a slant, this is multiplied by the cosine of the angle to the upright. Lux times square metres are lumens, and the lamp sends out 4π · 100 lumens in all.

**Plan.** The brightness depends only on the distance r from the middle of the table. The table is a disc. So use polar coordinates, and do not forget the r.

**Work.** A point at the distance r is d = √(r² + 0.64) away from the lamp. The cosine of the slant is 0.8/d. So the brightness is 100 · 0.8/d³:

$$E(r) = \frac{80}{(r^2 + 0.64)^{3/2}}$$

In the middle that is 156 lux, at the edge, where d = 1, it is 80. Now add over the disc:

$$\int_0^{2\pi}\int_0^{0.6}\frac{80}{(r^2 + 0.64)^{3/2}}\;r\,dr\,d\theta$$

The factor r is a gift here. With s = r² + 0.64 you have r dr = ½ ds, and s goes from 0.64 to 1:

$$\begin{aligned} &2\pi\int_{0.64}^{1}\frac{80}{s^{3/2}}\cdot\tfrac12\,ds \\[4pt] &\quad = 2\pi\cdot 80\,\Big[-s^{-1/2}\Big]_{0.64}^{1} \\[4pt] &\quad = 2\pi\cdot 80\cdot(1.25 - 1) = 40\pi \end{aligned}$$

That is 126 lumens. The lamp sends out 400π. So one tenth of the light reaches the table.

**Close.** A test: 126 lumens on 1.13 square metres are 111 lux on average. It lies between 80 and 156, and below their mean of 118, since there is more table near the edge than near the middle. And the letters say more than the numbers. The share is ½(1 − cos α), where α is the angle at the lamp between the upright and the edge of the table. *Nine tenths of the light goes to the walls, the ceiling and the floor. That is why lamps over tables have a shade.*

### Example 2: Your move. Five regions

Choose letters that turn the region into a box or make the function simple. Test your factor with f = 1 wherever you know the area.

- (a) ∬ xy dA over the quarter of the disc x² + y² ≤ 4 with x ≥ 0 and y ≥ 0.
- (b) The area of the ellipse x²/9 + y²/4 ≤ 1, and the average of x² over it.
- (c) The area of the region with x > 0 between the curves xy = 1 and xy = 3 and the lines y = x and y = 4x.
- (d) How far is a random point of a ball of radius R from the centre, on average?
- (e) A scoop of ice cream fills a cone and rises above it, so that the whole is a part of a ball with radius 10 cm: all points of the ball whose direction from the centre is at most 20° away from the axis. The tip of the cone is the centre of the ball. Find its volume.

<details class="check" markdown="1">
<summary>Part (a): a quarter disc</summary>

The angle goes from 0 to π/2, and xy = r² cos θ sin θ. With the factor r:

$$\int_0^2 r^3\,dr\cdot\int_0^{\pi/2}\cos\theta\sin\theta\,d\theta = 4\cdot\tfrac12 = 2$$

Check with the average: 2/π = 0.64 for xy. At the middle of the arc xy = 2, at the straight edges 0. ✓

</details>

<details class="check" markdown="1">
<summary>Part (b): stretch a disc</summary>

Put x = 3u and y = 2v. The edge becomes u² + v² = 1, a circle. The matrix is diagonal, and the factor is 3 · 2 = 6 everywhere. So the area is 6 · π. In general it is πab.

The average of x² = 9u² is 9 times the average of u² over the unit disc. By symmetry this is half the average of u² + v² = r²:

$$\frac1\pi\int_0^{2\pi}\int_0^1 r^2\cdot r\,dr\,d\theta = \frac1\pi\cdot 2\pi\cdot\tfrac14 = \tfrac12$$

So the average of x² is 9 · ¼ = 2.25.

</details>

<details class="check" markdown="1">
<summary>Part (c): the edges tell you the letters</summary>

The edges are xy = 1, xy = 3, y/x = 1 and y/x = 4. So take u = xy and v = y/x. The region is the box 1 ≤ u ≤ 3, 1 ≤ v ≤ 4. For the factor use the way back:

$$\det\begin{pmatrix} y & x \\ -y/x^2 & 1/x \end{pmatrix} = \frac yx + \frac yx = 2v$$

So dx dy = du dv/(2v), and the area is

$$\int_1^3\int_1^4\frac{1}{2v}\,dv\,du = 2\cdot\tfrac12\ln 4 = \ln 4 \approx 1.39$$

</details>

<details class="check" markdown="1">
<summary>Part (d): layer by layer</summary>

The function is ρ itself, so the two angles give 4π:

$$\frac{3}{4\pi R^3}\int_0^R\rho\cdot 4\pi\rho^2\,d\rho = \frac{3}{R^3}\cdot\frac{R^4}{4} = \tfrac34R$$

Three quarters, not one half. In a disc it is ⅔R, on a line ½R. *The more dimensions, the more room there is near the edge.*

</details>

<details class="check" markdown="1">
<summary>Part (e): a box with an angle</summary>

ρ from 0 to 10, φ from 0 to 20°, θ all around. All limits are numbers:

$$\begin{aligned} V &= \frac{10^3}{3}\cdot(1 - \cos 20°)\cdot 2\pi \\[4pt] &= 333.3\cdot 0.0603\cdot 6.283 = 126 \end{aligned}$$

About 126 cubic centimetres. Compare with a plain cone of the height 10 and the radius 10 · tan 20° = 3.64 cm: 139. That cone is a little larger, since its flat lid sticks out at the edge beyond the ball. ✓ (Its slanted side would be 10.6 cm long.)

</details>

### Example 3: Off the usual path. Random places in a round lake

**Asked.** A team wants to take water samples from a round lake with a radius of 400 m, at 1,000 random places, every part of the lake with the same chance. How should a program choose the places?

**The wrong turn.** "Draw a random distance between 0 and 400, and a random direction between 0 and 2π. Both are random, so the place is random."

**What went wrong.** The place *is* random, but not evenly spread. The distance falls below 200 in half of the cases. The inner disc with the radius 200 has only a quarter of the area. So 500 samples come from the inner quarter of the lake, and 500 from the outer three quarters. In letters: equal chances for r and θ mean the density dr dθ/(2πR). An area element is r dr dθ. So per square metre the density is 1/(2πRr), and it grows without bound towards the middle.

**How to notice.** Draw the points. There is a dark knot in the centre, as on the left of the picture. Or count: how many points lie in a region of known area? *A test with one simple region finds almost every mistake of this kind.*

**The right way.** The share of the lake inside the distance r is (r/R)². Let U be a random number between 0 and 1, and let it play the part of this share:

$$U = \frac{r^2}{R^2}, \qquad r = R\sqrt U$$

The direction may stay as it was. Test: r < 200 means √U < ½, so U < ¼. A quarter of the samples. ✓ Half of them now lie inside 400 · √½ = 283 m.

{% include figure.html name="cv-lake" caption="The same 400 random numbers, used in two ways. Left: equal chances for the distance. Right: equal chances for the area. The dashed circle holds a quarter of the lake." %}

**Close.** The root bends the numbers just as much as the cells grow. The same question comes back on the globe (Problem 11), in a crowd of points in many dimensions (Problem 13), and in the paper, where a machine *learns* the bending.

## What people get wrong

**Forgetting the factor.** *How to notice:* check the unit. dr dθ is a length, and an area is asked for. Or test with f = 1.

**Taking the factor of the wrong direction.** If u and v are given by x and y, the determinant of *that* map belongs under the fraction line. *How to notice:* the area comes out wrong with f = 1. A factor of 4 instead of ¼ cannot be missed.

**Keeping the old limits.** New letters need new limits. *How to notice:* x and y still stand somewhere in the integral. If the old limits were numbers, you cannot see it. Then put f = 1, and compare with the area of the region.

**Counting a region twice.** With r from −R to R *and* θ from 0 to 2π, the disc is covered twice. *How to notice:* ask how many pairs (r, θ) lead to the point (1, 0).

**Mixing up the two angles of the sphere.** *How to notice:* where is the factor 0? It must be 0 at the poles, since the circles shrink to a point there.

**Using degrees.** The arc r dθ is right in radians only. *How to notice:* a disc of radius 1 has the area 180 instead of 3.14.

**Taking "random" for "evenly spread".** *How to notice:* say with respect to which area or volume the chances are equal.

**Keeping the sign of the determinant.** *How to notice:* an area or a mass is negative.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Cells.

- (a) How large is the cell between r = 2 and r = 2.1 and between θ = 0.5 and θ = 0.6? Compare r dr dθ with r = 2, and the exact value.
- (b) Two cells have dr = 1 cm and dθ = 1°. One lies 10 cm from the centre, the other 50 cm. How do their areas compare? And two boxes on spheres of these radii, at the equator, with dρ = 1 cm and both angles 1°?
- (c) A globe is divided by lines of longitude and latitude, one for each degree. How large is a field at 60° north compared with one at the equator?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) With r = 2: 2 · 0.1 · 0.1 = 0.0200. Exact: ½(2.1² − 2²) · 0.1 = 0.0205. This is the middle radius 2.05 times dr dθ.

(b) The areas go with r: one to five. The boxes go with ρ²: one to twenty-five.

(c) One side is the same. The other one lies on a circle that is smaller by cos 60° = ½. So half as large. (Measured from the pole the angle is 30°, and sin 30° = ½.)

**Check.** (a) all 63 cells of this kind around the ring (2π/0.1 = 62.8) make the ring π(2.1² − 2²) = 1.288, and 62.83 · 0.0205 = 1.288. ✓

**Answer:** (a) 0.0200 against 0.0205. (b) 1 to 5, and 1 to 25. (c) Half as large.

</details>

**2.** Go over to polar coordinates and calculate.

- (a) $$\displaystyle\iint (x^2 + y^2)\;dA$$ over the disc with radius 2
- (b) $$\displaystyle\int_0^1\int_0^{\sqrt{1-x^2}}\sqrt{x^2 + y^2}\;dy\,dx$$
- (c) ∬ y dA over the half ring 1 ≤ r ≤ 2, y ≥ 0
- (d) The area inside the curve r = 2 cos θ, for θ from −π/2 to π/2

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 2π ∫₀² r² · r dr = 2π · 4 = 8π.

(b) The limits describe a quarter of the unit disc. (π/2) ∫₀¹ r · r dr = π/6.

(c) y = r sin θ. ∫₁² r² dr · ∫ sin θ dθ from 0 to π = 7/3 · 2 = 14/3.

(d) The inner limit contains θ. The inner integral of r from 0 to 2 cos θ is ½(2 cos θ)² = 2 cos² θ. Over the half turn cos² θ has the average ½, so the area is 2 · ½ · π = π.

**Check.** (d) is the disc with radius 1 and centre (1, 0), and its area is π. ✓

**Answer:** (a) 8π. (b) π/6. (c) 14/3. (d) π.

</details>

**3.** Find the factor in dx dy = (factor) · du dv.

- (a) x = 3u, y = 2v
- (b) x = u + v, y = u − v
- (c) x = u/v, y = uv, for positive u and v
- (d) $$x = e^u\cos v$$, $$y = e^u\sin v$$
- (e) u = x² − y², v = 2xy. Here the new letters are given. Express the factor by x and y.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 6.

(b) The determinant is 1 · (−1) − 1 · 1 = −2, so the factor is 2.

(c) The columns are (1/v, v) and (−u/v², u). The determinant is u/v + u/v = 2u/v.

(d) The columns are $$e^u$$(cos v, sin v) and $$e^u$$(−sin v, cos v). They have the length $$e^u$$ and stand at right angles. The factor is $$e^{2u}$$. (This is the polar net, with r = $$e^u$$: dr = r du, so r dr dθ = r² du dθ.)

(e) The determinant of (2x, −2y; 2y, 2x) is 4x² + 4y². This is the factor of the way there. So dx dy = du dv/(4(x² + y²)).

**Check.** (b) with u and v from 0 to 1: the image has the corners (0, 0), (1, 1), (2, 0) and (1, −1). It is a square with the diagonal 2, area 2. ✓

**Answer:** (a) 6. (b) 2. (c) 2u/v. (d) $$e^{2u}$$. (e) 1/(4(x² + y²)).

</details>

**4.** True or false?

- (a) If R is a disc, dx dy = dr dθ.
- (b) The map x = u + v², y = v does not change any area.
- (c) If you exchange the names u and v, the determinant changes its sign. So the integral changes its sign.
- (d) For the same ρ and the same steps in the letters, a spherical box is largest at the equator.
- (e) If the factor is 0 along a line in the region, the rule cannot be used.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) False. The factor r is missing. The region has nothing to do with it.

(b) True. The matrix is (1, 2v; 0, 1), and its determinant is 1 everywhere. The map pushes each row sideways as a whole, by a different amount for each row.

(c) False. The sign changes, but the rule uses the size.

(d) True, for the same ρ. sin φ is largest at φ = 90°.

(e) False in general. In polar coordinates the factor is 0 along r = 0. A line has no area. What matters is that the map does not fold, so that no point is hit twice.

**Check.** (b) with the unit square: the image lies between the curves x = y² and x = 1 + y² for y from 0 to 1. Each level strip has the length 1, so the area is 1. ✓

**Answer:** (a) False. (b) True. (c) False. (d) True. (e) False.

</details>

**5.** Set up and calculate.

- (a) The volume of an upright cone with the height h and a floor of radius R, in cylinder coordinates.
- (b) The volume between the two bowls z = r² and z = 8 − r².
- (c) How high is the centre of mass of a solid half ball of radius R that lies on its flat side?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At the distance r the cone is h(1 − r/R) high:

$$\begin{aligned} &2\pi\int_0^R h\Big(1 - \frac rR\Big)r\,dr \\[4pt] &\quad = 2\pi h\Big(\frac{R^2}{2} - \frac{R^2}{3}\Big) = \frac{\pi R^2h}{3} \end{aligned}$$

(b) They meet where r² = 8 − r², at r = 2. Above each point the body is 8 − 2r² high: 2π ∫₀² (8r − 2r³) dr = 2π(16 − 8) = 16π.

(c) The height is z = ρ cos φ, and φ goes from 0 to π/2:

$$\int_0^R\rho^3\,d\rho\cdot\int_0^{\pi/2}\cos\varphi\sin\varphi\,d\varphi\cdot 2\pi = \frac{\pi R^4}{4}$$

Divide by the volume ⅔πR³: the height is ⅜R.

**Check.** (c) must be less than ½R, since a half ball is wider below. ✓

**Answer:** (a) πR²h/3. (b) 16π. (c) ⅜R.

</details>

### In the wild

**6.** To test a lawn sprinkler, five cups are set out in one line, 1, 3, 5, 7 and 9 m from it. After an hour they hold 8, 7, 6, 4 and 2 mm of water. The sprinkler waters a disc with a radius of 10 m.

- (a) Somebody takes the mean of the five cups. What is wrong with that? Find the right mean for the lawn.
- (b) How many litres does the sprinkler use in an hour? (1 mm on 1 square metre is 1 litre.)
- (c) The sprinkler is set to swing back and forth over only three quarters of the circle, with the same amount of water per hour. What does each cup show now?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The average of a function of r over a disc: each cup speaks for a ring.

(a) The mean of the cups is 5.4 mm. But the ring around the cup at 9 m is nine times as large as the one at 1 m. Each cup must count with its r:

$$\begin{aligned} &\frac{1\cdot 8 + 3\cdot 7 + 5\cdot 6 + 7\cdot 4 + 9\cdot 2}{1 + 3 + 5 + 7 + 9} \\[4pt] &\quad = \frac{105}{25} = 4.2 \end{aligned}$$

The rings from 0 to 2, 2 to 4 and so on have the areas 4π, 12π, 20π, 28π and 36π, so exactly in the ratio 1 : 3 : 5 : 7 : 9.

(b) 4.2 mm on π · 100 = 314 square metres are 1,319 litres.

(c) The same water on ¾ of the area: if the line of cups lies in the part that is watered, each cup gets 4/3 as much, so 10.7, 9.3, 8, 5.3 and 2.7 mm. (In the dry quarter all of them would stay empty.)

**Check.** Ring by ring in litres: (4 · 8 + 12 · 7 + 20 · 6 + 28 · 4 + 36 · 2) · π = 420π = 1,319. ✓ With the wrong mean one would expect 1,696 litres, and the water meter would not agree.

**Answer:** (a) 4.2 mm and not 5.4. (b) 1,319 litres. (c) 4/3 of each value.

</details>

**7.** Light-emitting diodes. A simple one sends the intensity $$I = I_0\cos\varphi$$ in the direction φ from its axis, and nothing backwards. Intensity times solid angle is light, and a small piece of the sphere of directions has the solid angle sin φ dφ dθ.

- (a) Its data sheet promises 60 lumens in all. What is $$I_0$$, in candela?
- (b) A lens turns it into a spotlight with $$I = I_0\cos^m\varphi$$, and at 30° from the axis only half of $$I_0$$ is left. Find m. The lens swallows nothing. What is $$I_0$$ now?
- (c) A shop advertises the second one as "three times as bright". What do you say?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A sum over directions. It is an integral over a half sphere of radius 1.

(a) With u = cos φ, −du = sin φ dφ:

$$2\pi I_0\int_0^{\pi/2}\cos\varphi\sin\varphi\,d\varphi = \pi I_0$$

So $$I_0$$ = 60/π = 19.1 candela.

(b) cos 30° = 0.8660, and 0.8660 to the power m is ½. So m = ln 0.5/ln 0.8660 = 4.82. The integral of $$\cos^m\varphi\sin\varphi$$ is 1/(m + 1), and the total light is $$2\pi I_0/(m + 1)$$. So $$I_0$$ = 60 · 5.82/(2π) = 55.6 candela.

(c) It is brighter on its axis, 55.6 against 19.1 candela. It does not give more light. Both give 60 lumens. *Candela say how strong it is in one direction, lumens say how much it is in all. The integral stands between them.*

**Check.** m = 1 gives 2πI₀/2 = πI₀, as in (a). ✓

**Answer:** (a) 19.1 cd. (b) m = 4.82, 55.6 cd. (c) Only in the middle. The amount of light is the same.

</details>

**8.** What is inside the Earth? Rock at the surface has a density of about 3 tonnes per cubic metre. In the centre it is about 13. Suppose the density falls evenly: D = 13 − 10s at the share s of the radius.

- (a) Find the average density. Why is it not (13 + 3)/2 = 8? (Measured: 5.5.)
- (b) The moment of inertia of a ball about its axis is the sum of mass times squared distance from the *axis*. Show that a ball of even density has ⅖MR².
- (c) From the slow swing of the Earth's axis one knows that its value is 0.331 · MR². What does the even fall of (a) give? What does the difference tell you?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A function of ρ alone, so layers. In (b) and (c) also the angle.

(a) The share of the volume in a layer is 3s² ds:

$$\int_0^1(13 - 10s)\,3s^2\,ds = 13 - \frac{30}{4} = 5.5$$

The heavy parts lie in the small inner layers. The outer half of the radius holds seven eighths of the volume, and there it is light.

(b) The distance from the axis is ρ sin φ. So the angles give ∫∫ sin² φ · sin φ dφ dθ = 2π · 4/3 = 8π/3 instead of 4π. That is ⅔ of what a function of ρ would get. With even density, in shares of M and R:

$$\frac23\int_0^1 s^2\cdot 3s^2\,ds = \frac23\cdot\frac35 = \frac25$$

(c) Now with the density, divided by its average 5.5:

$$\begin{aligned} &\frac{2}{3}\cdot\frac{1}{5.5}\int_0^1(13 - 10s)\,3s^4\,ds \\[4pt] &\quad = \frac23\cdot\frac{2.8}{5.5} = 0.339 \end{aligned}$$

The measured value 0.331 is smaller. So even more of the mass sits near the centre than the even fall says. This is one of the signs of a heavy core. The number alone does not say *how* the density rises. That it jumps at the edge of the core is known from the waves of earthquakes.

**Check.** ∫ (13 − 10s) · 3s⁴ ds = 39/5 − 30/6 = 7.8 − 5 = 2.8. ✓

**Answer:** (a) 5.5, since the outer layers are much larger. (b) See above. (c) 0.339. The real Earth has more mass near the centre.

</details>

**9.** A round glass with a radius of 10 cm and a rim 15 cm high holds water 12 cm deep. It stands in the middle of a potter's wheel. When it turns ω radians per second, the surface of the water becomes a bowl: z = c + ω²r²/(2g), with g = 9.81 m/s².

- (a) Use the volume to find c. Show that the edge rises by exactly as much as the middle sinks.
- (b) The wheel makes two turns a second. Does the water run over?
- (c) How fast may it turn?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A volume under a surface with r² over a disc.

(a) With k = ω²/(2g):

$$2\pi\int_0^R(c + kr^2)\,r\,dr = \pi R^2c + \frac{\pi kR^4}{2}$$

This must be πR² · H, where H is the depth at rest. So c = H − kR²/2. The middle sinks by kR²/2. The edge stands at c + kR² = H + kR²/2. It rises by the same amount.

(b) ω = 4π = 12.57 per second. kR² = 157.9 · 0.01/19.62 = 0.0805 m. So the edge rises by 4.0 cm, to 16.0 cm. That is more than 15. Yes, it runs over.

(c) kR²/2 = 0.03 m, so ω² = 0.03 · 4 · 9.81/0.01 = 117.7, and ω = 10.8 per second. That is 1.7 turns a second.

**Check.** The average of r² over a disc is R²/2 (Example 2(b)). So the average height is c + kR²/2 = H. ✓

**Answer:** (a) c = H − ω²R²/(4g). (b) Yes, the edge would be at 16.0 cm. (c) At most 1.7 turns a second.

</details>

**10.** A table gives the mean temperature for six bands of latitude, from south to north:

| Band | Mean in °C |
| --- | --- |
| 90° to 60° south | −25 |
| 60° to 30° south | 8 |
| 30° south to 0° | 25 |
| 0° to 30° north | 26 |
| 30° to 60° north | 9 |
| 60° to 90° north | −12 |

- (a) A program takes the mean of the six numbers. What does it get?
- (b) What share of the surface of the globe has each band?
- (c) What is the mean temperature of the surface? By how much is the program wrong, and in which direction?
- (d) The data come on a grid with one value for each degree of latitude and longitude. With what weight must each value be counted?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** An average over a sphere, with latitudes. The factor is the cosine of the latitude.

(a) 31/6 = 5.2 °C.

(b) A strip at the latitude β has an area in proportion to cos β dβ. From β₁ to β₂ that is sin β₂ − sin β₁, and the whole globe has 1 − (−1) = 2. So the band from 0° to 30° has 0.5/2 = 25 per cent. From 30° to 60°: (0.8660 − 0.5)/2 = 18.3 per cent. From 60° to 90°: (1 − 0.8660)/2 = 6.7 per cent.

(c) 0.067 · (−25 − 12) + 0.183 · (8 + 9) + 0.25 · (25 + 26) = −2.48 + 3.11 + 12.75 = 13.4 °C. The program is 8 degrees too cold. It gives the two polar caps as much weight as the tropics.

{% include figure.html name="cv-globe" caption="The six bands, seen from the side. Each is 30 degrees wide. The bands near the poles are small caps." %}

(d) With the cosine of its latitude, and at the end divide by the sum of all weights.

**Check.** The shares: 2 · (6.7 + 18.3 + 25) = 100. ✓

**Answer:** (a) 5.2. (b) 6.7, 18.3 and 25 per cent on each half of the globe. (c) 13.4 °C, the program is 8.2 degrees too low. (d) cos β.

</details>

### Stretch

**11.** Random points on a globe of radius 1. A game wants to spread stars evenly over the sky.

- (a) Show that the part of the surface between the heights z = a and z = b has the area 2π(b − a).
- (b) So how must the program choose z and the angle around the axis?
- (c) A colleague draws the latitude evenly between −90° and 90°. What share of the stars lies above 60° north? How large should it be?
- (d) Find φ (the angle from the pole) from a random number U between 0 and 1.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) On the sphere z = cos φ, so dz = −sin φ dφ. The area element sin φ dφ dθ is just dz dθ in size. Over the full turn: 2π dz. So the area between a and b is 2π(b − a). It does not matter where the slice lies. (Lesson 10.11 found the same with belts.)

(b) z evenly between −1 and 1, and θ evenly between 0 and 2π. Then the point is (√(1 − z²) cos θ, √(1 − z²) sin θ, z).

(c) The colleague puts 30/180 = 16.7 per cent of the stars there. It should be (1 − sin 60°)/2 = 6.7 per cent. The stars crowd together in two bright knots at the poles.

(d) z = 1 − 2U, so φ = arccos(1 − 2U).

**Check.** U = ½ gives φ = 90°, the equator. Half of the points lie above it. ✓

**Answer:** (b) z and θ evenly. (c) 16.7 instead of 6.7 per cent. (d) φ = arccos(1 − 2U).

</details>

**12.** A sum of squares, found with a change of letters. (This way was published by Beukers, Calabi and Kolk in 1993.) Look at

$$W = \int_0^1\int_0^1\frac{dx\,dy}{1 - x^2y^2}$$

- (a) Write 1/(1 − x²y²) as a geometric series and integrate term by term. Which sum is W?
- (b) Put x = sin u/cos v and y = sin v/cos u, with u and v positive and u + v < π/2. Show that the Jacobian determinant is 1 − x²y².
- (c) Show that x and y then lie between 0 and 1. Find W.
- (d) Conclude that 1 + 1/4 + 1/9 + 1/16 + ⋯ = π²/6.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 1/(1 − q) = 1 + q + q² + ⋯ with q = x²y². The term $$x^{2k}y^{2k}$$ is a product, and its integral is 1/(2k + 1)². All terms are positive, so the order of adding and integrating does not matter. So W = 1 + 1/9 + 1/25 + ⋯, the sum over the odd numbers.

(b) The derivatives:

$$\begin{aligned} \frac{\partial x}{\partial u} &= \frac{\cos u}{\cos v}, & \frac{\partial x}{\partial v} &= \frac{\sin u\sin v}{\cos^2v} \\[4pt] \frac{\partial y}{\partial u} &= \frac{\sin u\sin v}{\cos^2u}, & \frac{\partial y}{\partial v} &= \frac{\cos v}{\cos u} \end{aligned}$$

The product on the main diagonal is 1. The other one is sin² u sin² v/(cos² u cos² v) = x²y². So the determinant is 1 − x²y².

(c) u < π/2 − v, and the sine grows there, so sin u < sin(π/2 − v) = cos v. So x < 1, and in the same way y < 1. Backwards, each x and y between 0 and 1 belong to exactly one pair: put sin² v = y² cos² u into sin² u = x² cos² v, and you get sin² u = x²(1 − y²)/(1 − x²y²). This lies between 0 and 1, because x²(1 − y²) < 1 − x²y² only says x² < 1. So there is exactly one u, and in the same way one v. And sin u = x cos v < cos v puts the pair into the triangle.

The function and the factor cancel. So W is the area of the triangle u, v > 0, u + v < π/2. That is ½(π/2)² = π²/8.

(d) Let Q be the sum over all numbers. The even ones give ¼Q, since (2k)² = 4k². So Q = π²/8 + ¼Q, and Q = 4/3 · π²/8 = π²/6.

**Check.** 1 + 1/9 + 1/25 + 1/49 + 1/81 = 1.184, and π²/8 = 1.234. The rest of the terms are small and positive. ✓

**Answer:** (a) The sum of 1/(2k + 1)². (c) W = π²/8. (d) π²/6.

</details>

**13.** Balls in many dimensions. Let $$V_n$$ be the volume of the ball with radius 1 in n dimensions: all points with x₁² + ⋯ + xₙ² ≤ 1. So V₁ = 2, V₂ = π and V₃ = 4π/3.

- (a) A point's first two letters lie at the distance r from 0. How much room is left for the others? Use polar coordinates for these two, and show $$V_n = \tfrac{2\pi}{n}V_{n-2}$$.
- (b) Find V₄, V₆ and V₁₀.
- (c) What share of the cube around the ball does the ball fill, for n = 2, 3 and 10?
- (d) What share of the ball lies in its outermost tenth, with a distance above 0.9 from the centre? For n = 2, 3, 10 and 100.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The other n − 2 letters must have a sum of squares of at most 1 − r². That is a ball in n − 2 dimensions with the radius √(1 − r²), and its volume is $$V_{n-2}(1 - r^2)^{(n-2)/2}$$. Add over the disc of the first two:

$$\begin{aligned} V_n &= \int_0^{2\pi}\int_0^1V_{n-2}\,(1 - r^2)^{(n-2)/2}\,r\,dr\,d\theta \\[4pt] &= 2\pi V_{n-2}\cdot\tfrac12\int_0^1s^{(n-2)/2}\,ds = \frac{2\pi}{n}V_{n-2} \end{aligned}$$

with s = 1 − r².

(b) V₄ = (2π/4) · π = π²/2 = 4.93. V₆ = (2π/6) · V₄ = π³/6 = 5.17. V₈ = π⁴/24, and V₁₀ = π⁵/120 = 2.55.

(c) The cube has the side 2 and the volume 2ⁿ. π/4 = 79 per cent, π/6 = 52 per cent, and 2.55/1024 = 0.25 per cent. In ten dimensions nearly all of the cube is corners.

(d) The inner ball has 0.9ⁿ of the volume. So the peel holds 1 − 0.9ⁿ: 19, 27, 65 and 99.997 per cent.

*In many dimensions almost every point of a ball lies near its edge.* This matters to everybody who works with lists of a hundred numbers: the distances from the centre are all nearly the same, and "near" and "far" lose their sharpness.

**Check.** The rule with n = 3: (2π/3) · 2 = 4π/3. ✓

**Answer:** (b) 4.93, 5.17 and 2.55. (c) 79, 52 and 0.25 per cent. (d) 19, 27, 65 and 99.997 per cent.

</details>

## In a paper

Laurent Dinh, Jascha Sohl-Dickstein and Samy Bengio, "Density Estimation Using Real NVP", presented at the International Conference on Learning Representations in 2017. The paper of lesson 10.5 moved seeds along a line and asked for their new density. Here the seeds are pictures, and a picture with 32 by 32 points in three colours is a list of 3,072 numbers.

**The aim.** Pictures of bedrooms lie somewhere in the space of all lists, in a strange, bent, thin region. The authors look for a map f that carries this region to a simple round cloud, and that can be undone. Then you can do two things. To make a new picture, draw a random point of the cloud and go back. To judge a given picture, go there and look how dense the cloud is. For the second one they need this lesson, their formula (2):

$$p_X(x) = p_Z\big(f(x)\big)\,\left\lvert\det\left(\frac{\partial f(x)}{\partial x^T}\right)\right\rvert$$

Read it as a share. A small box around x holds as many pictures as its image holds points of the cloud. The image is $$\lvert\det J\rvert$$ times as large as the box. So the density at x is the density of the cloud times this factor.

**The obstacle.** The determinant of a table with 3,072 rows takes about 3,072³/3 multiplications (lesson 12.6), nearly 10 billion, for one picture and one step of the training.

**The idea.** One sentence holds the whole paper:

> this work exploits the simple observation that the determinant of a triangular matrix can be efficiently computed as the product of its diagonal terms.

So they choose a map with a triangular Jacobian. Split the list in two halves, x₁ and x₂. Leave the first half alone. Stretch and shift the second one, by amounts that depend on the first:

$$\begin{aligned} y_1 &= x_1 \\[4pt] y_2 &= x_2\cdot e^{s(x_1)} + t(x_1) \end{aligned}$$

They call this a coupling layer. In their notation the halves are x with the indices 1 to d and d + 1 to D. The functions s and t, for scale and translation, are large neural networks.

{% include figure.html name="cv-layer" caption="A coupling layer with one letter in each half. Every upright line stays where it is. It is only stretched and shifted as a whole." %}

**Work it.** Take one number in each half, $$s(x_1) = \tfrac12x_1$$ and $$t(x_1) = 1 - x_1^2$$.

- (a) Where does the point (2, 1) go? Go back from there. Do you have to undo s or t?
- (b) Write down the Jacobian matrix with letters. Which entry is ugly, and why does it not matter?
- (c) Let the cloud have the density $$\tfrac{1}{2\pi}e^{-(y_1^2 + y_2^2)/2}$$. (The next lesson finds the 2π.) What density does the point (2, 1) have in the space of the pictures?
- (d) With 1,536 numbers in each half, what does the determinant cost?
- (e) "Although coupling layers can be powerful, their forward transformation leaves some components unchanged." What do you do about it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) s = 1 and t = −3. So y = (2, e − 3) = (2, −0.282). Back: x₁ = y₁ = 2 is known at once. So s = 1 and t = −3 can be calculated again, forwards. Then x₂ = (y₂ + 3) · $$e^{-1}$$ = 1. Nothing had to be undone except one multiplication and one addition. That is why s and t may be as wild as you like.

(b)

$$J = \begin{pmatrix} 1 & 0 \\ \tfrac12x_2\,e^{x_1/2} - 2x_1 & e^{x_1/2} \end{pmatrix}$$

The lower left entry holds the derivatives of s and t. For networks nobody wants to write them down. In the determinant it is multiplied by the 0 above. So det J = $$e^{x_1/2}$$, here e.

(c) The cloud: 0.1592 · $$e^{-(4 + 0.079)/2}$$ = 0.0207. Times the factor 2.718: 0.0563. Whoever forgets the factor gets a "density" whose sum over the plane is not 1.

(d) The product of the numbers $$e^{s_j}$$ is e to the sum of the $$s_j$$. In the logarithm only the sum is left: 1,535 additions. No determinant is ever calculated.

(e) Put a second layer behind it that leaves the *other* half alone. Then every number has been moved. The determinant of the whole is the product of the two (lesson 12.8).

</details>

**What came out.** They measure how many bits per number one would need to store a new picture with the help of the model. Without any model it is 8. On one collection of small pictures they reach 3.49. The best model in their table needed 3.00, but it had to make its pictures one number after the other. This one makes all numbers at once.

**Read closely.** Two things to notice.

*The order of a product.* For two layers, first $$f_a$$, then $$f_b$$, formula (10) writes the Jacobian of the whole as $$\partial f_a/\partial x$$ times $$\partial f_b/\partial x$$, in this order. By lesson 13.5 it must be the other way round, since the map that comes first stands on the right. Try it with $$J_a$$ = (1, 0; 1, 1) and $$J_b$$ = (1, 1; 0, 1):

$$J_bJ_a = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}, \qquad J_aJ_b = \begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix}$$

These are different tables. But they have the same determinant, 1. The authors need only the determinant, so nothing in the paper breaks. *Whoever copies formula (10) for another purpose gets a wrong table.*

*What such a map cannot do.* The first figure of the paper shows points in the form of two separate half moons, and the learned map to one round cloud. Can that be exact? A smooth map that can be undone may bend, stretch and press together. It cannot tear. A path inside the round cloud goes over into a path between the moons that is nowhere interrupted. So a thin bridge must remain between them, and now and then a random point lands on it. That is a limit of the method and not of the training.

**Four things for a reader.** First, if a paper about densities contains a determinant, it is a factor of area. Second, ask what a design makes cheap. Here it is one number, and everything else was chosen for it. Third, test formulas with matrices on two tables that do not commute. Fourth, ask what a map can never do, however long one trains it.

## In code

Optional. Nothing later depends on it.

The function `factor` measures a Jacobian determinant by small steps, for any map. `over_box` adds over the image of a box. It never sees the region itself, only the box and the map.

```python
import math


def factor(change, u, v, h=1e-5):
    """The Jacobian determinant of a map at (u, v), by small steps."""
    x1, y1 = change(u + h, v)
    x2, y2 = change(u - h, v)
    x3, y3 = change(u, v + h)
    x4, y4 = change(u, v - h)
    a, c = (x1 - x2) / (2 * h), (y1 - y2) / (2 * h)
    b, d = (x3 - x4) / (2 * h), (y3 - y4) / (2 * h)
    return a * d - b * c


def over_box(f, change, us, vs, n=200):
    """Add f over the image of a box: value times size of the factor."""
    du, dv = (us[1] - us[0]) / n, (vs[1] - vs[0]) / n
    total = 0.0
    for i in range(n):
        for j in range(n):
            u, v = us[0] + (i + 0.5) * du, vs[0] + (j + 0.5) * dv
            total += f(*change(u, v)) * abs(factor(change, u, v))
    return total * du * dv


def polar(r, t):
    return r * math.cos(t), r * math.sin(t)


def slanted(u, v):
    return (u + v) / 2, (u - v) / 2


def curved(u, v):
    return math.sqrt(u / v), math.sqrt(u * v)


def layer(x, s, t):
    """Keep the first number, change the second one."""
    return x[0], x[1] * math.exp(s(x[0])) + t(x[0])


def undo(y, s, t):
    return y[0], (y[1] - t(y[0])) * math.exp(-s(y[0]))


if __name__ == "__main__":
    print("factors by small steps")
    print(f"  polar   at (3, 1): {factor(polar, 3, 1):8.4f}   by hand 3")
    print(f"  slanted at (0, 0): {factor(slanted, 0, 0):8.4f}   by hand -1/2")
    print(f"  curved  at (2, 4): {factor(curved, 2, 4):8.4f}   by hand 1/8")

    turn = (0, 2 * math.pi)
    lamp = lambda x, y: 80 / (x * x + y * y + 0.64) ** 1.5
    one = lambda x, y: 1
    print("light on the table  ", end="")
    print(f"{over_box(lamp, polar, (0, 0.6), turn):8.3f}", end="")
    print(f"   by hand {40 * math.pi:.3f}")
    print("square on its tip   ", end="")
    print(f"{over_box(one, slanted, (-1, 1), (-1, 1)):8.3f}   by hand 2")
    print("between the curves  ", end="")
    print(f"{over_box(one, curved, (1, 3), (1, 4)):8.3f}", end="")
    print(f"   by hand {math.log(4):.3f}")

    s, t = lambda a: a * math.log(2), lambda a: 3 - a * a
    x = (1.0, 2.0)
    y = layer(x, s, t)
    size = factor(lambda a, b: layer((a, b), s, t), *x)
    print("one layer:", x, "to", tuple(round(v, 6) for v in y), end="")
    back = tuple(round(v, 6) for v in undo(y, s, t))
    print(f"  factor {size:.4f}  back", back)
```

It prints:

```text
factors by small steps
  polar   at (3, 1):   3.0000   by hand 3
  slanted at (0, 0):  -0.5000   by hand -1/2
  curved  at (2, 4):   0.1250   by hand 1/8
light on the table   125.664   by hand 125.664
square on its tip      2.000   by hand 2
between the curves     1.386   by hand 1.386
one layer: (1.0, 2.0) to (1.0, 6.0)  factor 2.0000  back (1.0, 2.0)
```

**Your turn.** Test Example 3 and Problem 11 with 100,000 random places: how many lie in the inner half of the lake's radius, and how many stars lie above 60° north, with the wrong rule and with the right one?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
import random

random.seed(5)
n = 100000
wrong = [400 * random.random() for _ in range(n)]
right = [400 * math.sqrt(random.random()) for _ in range(n)]
for name, places in (("r = 400 U", wrong), ("r = 400 sqrt(U)", right)):
    inner = sum(r < 200 for r in places) / n
    print(f"{name:16s} within 200 m: {inner:.3f}   share of the area 0.250")
high = math.sin(math.radians(60))
even = sum(math.sin(math.pi * (random.random() - 0.5)) > high for _ in range(n))
flat = sum(2 * random.random() - 1 > high for _ in range(n))
print(f"above 60 degrees: latitude even {even / n:.3f}, z even {flat / n:.3f}")
```

```text
r = 400 U        within 200 m: 0.502   share of the area 0.250
r = 400 sqrt(U)  within 200 m: 0.250   share of the area 0.250
above 60 degrees: latitude even 0.165, z even 0.069
```

</details>
