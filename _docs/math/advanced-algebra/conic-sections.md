---
title: "Conic Sections"
description: "How to read a curve from an equation of the second degree in x and y. You learn the circle, the ellipse, the parabola and the hyperbola from what their points have in common, to recognise each one from the signs in its equation, to find its centre and its axes by completing the square, and to notice when such an equation describes only a point, a pair of lines or nothing at all."
level: Intermediate
time: 150 min
math: true
prereqs:
  - /math/algebra-refresher/lines/
  - /math/algebra-refresher/quadratics/
  - /math/functions/transformations/
  - /math/advanced-algebra/inequalities-as-tools/
next:
  - /math/advanced-algebra/mixed-practice/
---

## The problem

Two lifeboat stations lie on a straight coast, 30 km apart. Station A has a fast boat that makes 50 km/h. Station B has an older boat that makes 25 km/h. A yacht in trouble calls. Which boat should go?

"The nearer one" is the first idea. Put A at the point (0, 0) and B at (30, 0), with the sea above the x-axis and all lengths in km, and try it on four yachts.

| Yacht at | km from A | km from B | Boat A needs | Boat B needs | First |
| --- | --- | --- | --- | --- | --- |
| (24, 10) | 26.0 | 11.7 | 31.2 min | 28.0 min | B |
| (30, 10) | 31.6 | 10.0 | 37.9 min | 24.0 min | B |
| (45, 5) | 45.3 | 15.8 | 54.3 min | 37.9 min | B |
| (20, 15) | 25.0 | 18.0 | 30.0 min | 43.3 min | A |

The last yacht is nearer to B, and still boat A is there 13 minutes earlier. So "the nearer one" is wrong, and "the half of the sea on B's side" is not B's zone.

The fair rule compares times. The slow boat is first when its distance divided by 25 is less than the other distance divided by 50, that is, when the yacht is more than twice as far from A as from B. The border of B's zone is made of the points that are exactly twice as far from A as from B:

$$\sqrt{x^2 + y^2} = 2\,\sqrt{(x - 30)^2 + y^2}$$

Square both sides, multiply out and collect:

$$\begin{aligned} &x^2 + y^2 = 4\,(x^2 - 60x + 900 + y^2) \\[4pt] &\text{so}\quad x^2 + y^2 - 80x + 1200 = 0 \end{aligned}$$

That is the border, exactly. And it says nothing at first sight. Is the border a closed curve or does it run out to sea for ever? Where does it lie, and how far does it reach? You could plot points one by one, and you would have to start again for every other pair of speeds.

**How do you read the shape, the place and the size of a curve from its equation?**

Equations like this one, with x and y squared and nothing higher, turn up wherever distances are compared: in orbits, mirrors, lenses, maps and in the fitting of shapes to data. The good news is that they can only produce a handful of shapes. This lesson is about those shapes and about one tool, completing the square, that reads them.

## Building the idea

Every curve in this lesson comes from the distance formula of lesson 1.6. The distance between the points $$(x_1, y_1)$$ and $$(x_2, y_2)$$ is

$$\sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$$

### Step 1: The circle, and what completing the square brings back

A circle is the set of all points that have the same distance r from one point, the centre. With the centre (h, k), the distance formula says it at once, and squaring removes the root:

$$(x - h)^2 + (y - k)^2 = r^2$$

In this form you can read everything. The circle with the centre (3, −2) and the radius 5 is

$$(x - 3)^2 + (y + 2)^2 = 25$$

Note the signs: the bracket $$(y + 2)$$ means $$y - (-2)$$, so the centre has $$y = -2$$. Now multiply the brackets out and collect:

$$x^2 + y^2 - 6x + 4y - 12 = 0$$

It is the same circle, but centre and radius are hidden. Completing the square, the tool of lesson 1.8, brings them back. It rests on one line:

> $$x^2 + Dx = \left(x + \frac{D}{2}\right)^2 - \frac{D^2}{4}$$
>
> Half the number in front of x goes into the bracket. Its square is taken away again.

Here $$x^2 - 6x = (x - 3)^2 - 9$$ and $$y^2 + 4y = (y + 2)^2 - 4$$. Put both in:

$$\begin{aligned} & (x - 3)^2 - 9 + (y + 2)^2 - 4 - 12 = 0 \\[4pt] & \text{so}\quad (x - 3)^2 + (y + 2)^2 = 25 \end{aligned}$$

Now the lifeboats. The border was $$x^2 + y^2 - 80x + 1200 = 0$$. There is no term in y alone, so only x needs the tool: $$x^2 - 80x = (x - 40)^2 - 1600$$.

$$\begin{aligned} &(x - 40)^2 - 1600 + y^2 + 1200 = 0 \\[4pt] &\text{so}\quad (x - 40)^2 + y^2 = 400 \end{aligned}$$

The border is a circle with the centre (40, 0) and the radius 20.

{% include figure.html name="conic-boats" caption="The slow boat from B is first inside a circle. Its centre is not at B. It lies 10 km beyond B, seen from A." %}

Read the result against the question. The zone of the slow boat is closed. It reaches along the coast from 20 km to 60 km, so 10 km towards A and 30 km away from A, and 20 km out to sea. Its area on the sea side is half a disc, $$\tfrac{1}{2}\,\pi \cdot 20^2 = 628$$ square kilometres. Everywhere else the fast boat goes, even far beyond B.

Check two points of the border by hand. The point (20, 0) is 20 km from A and 10 km from B. The point (40, 20) is $$\sqrt{2000} = 44.72$$ km from A and $$\sqrt{500} = 22.36$$ km from B. Both are twice as far from A.

**The right side decides.** Change only the constant of the first circle and complete the square again:

| Equation | After completing the square | What it is |
| --- | --- | --- |
| $$x^2 + y^2 - 6x + 4y - 12 = 0$$ | $$(x - 3)^2 + (y + 2)^2 = 25$$ | a circle with the radius 5 |
| $$x^2 + y^2 - 6x + 4y + 13 = 0$$ | $$(x - 3)^2 + (y + 2)^2 = 0$$ | the single point (3, −2) |
| $$x^2 + y^2 - 6x + 4y + 14 = 0$$ | $$(x - 3)^2 + (y + 2)^2 = -1$$ | no point at all |

A sum of two squares is never negative, and it is 0 only when both squares are 0. So an equation can look like a circle and describe one point, or nothing. You cannot see that before you complete the square.

### Step 2: The ellipse is a stretched circle

Take the circle with the radius 1 around the origin, $$X^2 + Y^2 = 1$$. Move every point 3 times as far from the y-axis and 2 times as far from the x-axis. The point (X, Y) lands at $$(x, y) = (3X, 2Y)$$.

{% include figure.html name="conic-stretch" caption="A circle, stretched by 3 across and by 2 upwards, becomes an ellipse. The point (0.6, 0.8) moves to (1.8, 1.6)." %}

Which equation do the new points obey? From $$x = 3X$$ and $$y = 2Y$$ you get $$X = \frac{x}{3}$$ and $$Y = \frac{y}{2}$$, and the old point was on the circle:

$$\left(\frac{x}{3}\right)^2 + \left(\frac{y}{2}\right)^2 = 1 \qquad\text{that is}\qquad \frac{x^2}{9} + \frac{y^2}{4} = 1$$

This is the rule of lesson 3.3 at work: replacing x by $$\frac{x}{3}$$ stretches a picture by the factor 3 in the x-direction. With any two positive stretch factors a and b:

> **The ellipse around the origin.** $$\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} = 1$$
>
> It crosses the x-axis at a and −a and the y-axis at b and −b. The numbers a and b are its **half axes**.

You can check the crossings without the picture. Put $$y = 0$$: then $$x^2 = a^2$$. Put $$x = 0$$: then $$y^2 = b^2$$.

The two lines that join opposite crossings through the centre have the lengths 2a and 2b. The longer one is the **long axis**, the other the **short axis**. Which is which depends only on which number is larger. The ellipse $$\frac{x^2}{4} + \frac{y^2}{25} = 1$$ stands upright: it reaches 2 to each side and 5 up and down.

An equation often arrives without the 1. Then divide by the right side. For $$4x^2 + 9y^2 = 36$$, divide by 36:

$$\frac{x^2}{9} + \frac{y^2}{4} = 1$$

It is the ellipse of the picture. Note the trap: the larger coefficient, 9, belongs to y, and y has the shorter half axis. A large coefficient squeezes.

The stretch gives the area for free. Think of the circle as filled with tiny squares. Stretching by a in one direction and by b in the other turns each square into a rectangle with ab times its area, so it multiplies every area by ab. And the circle of radius 1 has the area π.

> **Area of an ellipse.** $$\pi\,a\,b$$

For the ellipse above that is $$6\pi = 18.85$$. With $$a = b = r$$ it is the area $$\pi r^2$$ of a circle, as it must be. No formula of this kind exists for the length of the edge of an ellipse. That surprises most people who need it.

### Step 3: Two pins and a string

Gardeners lay out an oval bed without any equation. They put two pins into the ground, tie a string to both, pull it tight with a stick and walk around. The stick stays on a curve for which the two distances to the pins add up to the length of the string. Is that curve the stretched circle of Step 2?

It is, and the two special points of the ellipse show where the pins must go. Put the pins at (−c, 0) and (c, 0), and call the length of the string 2a.

{% include figure.html name="conic-string" caption="A string of length 6 tied to two pins. At the point P its parts are 4.79 and 1.21 long. At the top point they are 3 and 3." %}

- At the right end of the curve, (a, 0), the distances to the pins are $$a + c$$ and $$a - c$$. Their sum is 2a. So the string reaches exactly from −a to a: **the length of the string is the long axis**.
- At the top point, (0, b), both parts of the string have the same length, so each is a. Each closes a right triangle with the legs b and c.

> **The pins of an ellipse.** $$b^2 + c^2 = a^2$$, so $$c = \sqrt{a^2 - b^2}$$
>
> The two pin points are the **foci** of the ellipse, each one a **focus**. They lie on the long axis, at the distance c from the centre.

In this rule a is the longer half axis. When an ellipse stands upright, the pins stand one above the other, and the half axis along y takes the part of a. For $$\frac{x^2}{4} + \frac{y^2}{25} = 1$$ the pins are at the height $$\sqrt{25 - 4} = 4.58$$ above and below the centre. A negative number under the root tells you that you have swapped the two.

For $$a = 3$$ and $$b = 2$$ this gives $$c = \sqrt{5} = 2.236$$. Test an ordinary point. P = (2.4, 1.2) lies on the ellipse, because $$\frac{5.76}{9} + \frac{1.44}{4} = 0.64 + 0.36 = 1$$. Its distances to the pins are

$$\begin{aligned} & \sqrt{(2.4 + 2.236)^2 + 1.2^2} = 4.789 \\[4pt] & \sqrt{(2.4 - 2.236)^2 + 1.2^2} = 1.211 \end{aligned}$$

and their sum is 6.000. Two special points gave the rule, and one test supports it. The proof that it holds for every point is in "Why it works".

How round is an ellipse? Move the pins together and it becomes a circle. Move them apart, towards the ends, and it becomes flat. The number that says it is the **eccentricity**

$$e = \frac{c}{a}$$

It is 0 for a circle and comes close to 1 for a very flat ellipse. The ellipse of the picture has $$e = \frac{2.236}{3} = 0.745$$. The orbit of the Earth around the Sun is an ellipse with the Sun at one focus, and its eccentricity is only 0.0167.

### Step 4: The parabola: as far from a point as from a line

Take one point F, the **focus**, and one line, the **directrix**. Collect all points that are as far from F as from the line. The distance to a line is measured straight across, at a right angle.

{% include figure.html name="conic-parabola" caption="Every point of the parabola is as far from the focus F as from the directrix. Here the focus is 1 above the lowest point and the directrix 1 below it." %}

Put the focus at (0, p) and let the directrix be the level line $$y = -p$$. A point (x, y) above that line has the distance $$y + p$$ from it. So the condition is

$$\sqrt{x^2 + (y - p)^2} = y + p$$

Square both sides and multiply out:

$$\begin{aligned} &x^2 + y^2 - 2py + p^2 = y^2 + 2py + p^2 \\[4pt] &\text{so}\quad x^2 = 4py \end{aligned}$$

> **The parabola with its lowest point at the origin.** $$x^2 = 4py$$, or $$y = \dfrac{x^2}{4p}$$
>
> The focus lies at the height p above the lowest point, the **vertex**. The directrix lies p below it.

This is the parabola $$y = ax^2$$ of lesson 1.8 with $$a = \frac{1}{4p}$$. So every such parabola has a focus, at the height $$p = \frac{1}{4a}$$. For $$y = x^2$$ it sits at the height $$\frac{1}{4}$$. A wide, shallow parabola has a small a and a focus far away.

The other three directions come from swapping signs and letters. $$x^2 = -4py$$ opens downwards. $$y^2 = 4px$$ opens to the right and $$y^2 = -4px$$ to the left. The variable that is not squared names the direction in which the parabola opens.

**The focus is where a dish collects.** A satellite dish is a parabola turned around its axis. A dish is 60 cm wide and 9 cm deep. Its rim point is (30, 9), and it must obey $$x^2 = 4py$$:

$$900 = 4p \cdot 9 \qquad\text{so}\qquad p = 25 \text{ cm}$$

The receiver belongs 25 cm above the lowest point of the dish, which is 16 cm above the rim. Two facts make that the right place. A ray that comes in parallel to the axis is turned by the dish exactly towards the focus. "Why it works" proves it. And all such rays have the same way to go. Follow a ray that starts at the height H, straight above a point (x, y) of the dish. It travels $$H - y$$ down to the dish and then the distance to the focus, which equals the distance to the directrix, $$y + p$$:

$$(H - y) + (y + p) = H + p$$

The y drops out. Every ray travels the same length, so waves that arrive together at the dish arrive together at the receiver.

### Step 5: The hyperbola: a constant difference

Two microphones stand 1,000 m apart at the edge of a quarry, A at (−500, 0) and B at (500, 0), in metres. A bang reaches B 1.5 seconds before it reaches A. Sound travels about 340 m in a second. So the bang happened

$$1.5 \cdot 340 = 510 \text{ m}$$

nearer to B than to A. Where? One such point lies between the microphones: (255, 0) is 755 m from A and 245 m from B. But there are many more. All points whose distances to two fixed points differ by the same amount form a **hyperbola**, and the two fixed points are its foci.

{% include figure.html name="conic-hyperbola" caption="All points that are 510 m nearer to B than to A lie on the solid curve. Far out it runs along a straight line. The dashed curve on the left holds the points that are 510 m nearer to A." %}

Call the constant difference 2a and put the foci at (−c, 0) and (c, 0). The same algebra as for the ellipse, shown in "Why it works", gives:

> **The hyperbola around the origin.** $$\dfrac{x^2}{a^2} - \dfrac{y^2}{b^2} = 1$$ with $$b^2 = c^2 - a^2$$
>
> It crosses the x-axis at a and −a, its two **vertices**. It never meets the y-axis. It has two separate branches.

Check the crossing: at (a, 0) the distances to the foci are $$c + a$$ and $$c - a$$, and their difference is 2a. And it cannot meet the y-axis, because every point there is equally far from both foci. In the equation you see the same: $$x = 0$$ would need $$-\frac{y^2}{b^2} = 1$$.

For the quarry, $$a = 255$$ and $$c = 500$$:

$$b^2 = 500^2 - 255^2 = 184{,}975 \qquad\text{so}\qquad b = 430.1$$

$$\frac{x^2}{255^2} - \frac{y^2}{430.1^2} = 1$$

The bang was nearer to B, so only the right branch counts.

**Far out a hyperbola is nearly straight.** Solve the equation for y:

$$y = \pm\,\frac{b}{a}\,x\,\sqrt{1 - \frac{a^2}{x^2}}$$

For large x the root is nearly 1, so the curve runs close to the two lines $$y = \pm\frac{b}{a}\,x$$. Does the gap really close? A factor near 1 does not settle it, because it is multiplied by a large x. So measure the gap between the upper line and the right branch. Multiply and divide it by the sum $$x + \sqrt{x^2 - a^2}$$, as in lesson 1.9:

$$\begin{aligned} \frac{b}{a}\left(x - \sqrt{x^2 - a^2}\right) &= \frac{b}{a} \cdot \frac{a^2}{x + \sqrt{x^2 - a^2}} \\[4pt] &= \frac{a\,b}{x + \sqrt{x^2 - a^2}} \end{aligned}$$

The bottom grows without bound, so the gap shrinks to 0. For the quarry it is 28 m at $$x = 2000$$. The two lines are the **asymptotes** of the hyperbola, a word you know from lesson 3.7. For the quarry their slopes are $$\pm\frac{430.1}{255} = \pm 1.69$$. The picture shows a simple way to draw them: a box that reaches a to each side of the centre and b up and down. The asymptotes are its diagonals, and a corner of the box is as far from the centre as a focus, because $$a^2 + b^2 = c^2$$.

This is why two microphones give a direction and not a place. A source far away lies near one of the two lines, and the pair cannot say how far out. A third microphone gives a second hyperbola, and the place is where the two cross. (Two such branches can cross twice. Then both points fit all the times, and a fourth microphone or common sense must decide.) Networks that locate lightning strokes work this way, and so did the radio navigation of ships before satellites: their sea charts were printed with families of hyperbolas.

A hyperbola can also open up and down. Then y has the plus sign:

$$\frac{y^2}{a^2} - \frac{x^2}{b^2} = 1$$

The term with the plus sign names the axis that the curve crosses, and a always belongs to that term, whether it is the larger number or not.

### Step 6: Recognise the family from the signs

Circle, ellipse, parabola and hyperbola are the **conic sections**, in short conics. Step 8 explains the name. Shifted to any place, each of them has an equation of the form

$$A x^2 + C y^2 + D x + E y + F = 0$$

and the two numbers in front of the squares tell you the family before you calculate anything.

| A and C | Family | Example |
| --- | --- | --- |
| equal | circle | $$x^2 + y^2 - 80x + 1200 = 0$$ |
| same sign, not equal | ellipse | $$4x^2 + 9y^2 - 16x + 54y + 61 = 0$$ |
| one of them is 0 | parabola | $$y^2 - 8x - 6y + 1 = 0$$ |
| opposite signs | hyperbola | $$9x^2 - 16y^2 + 54x + 64y - 127 = 0$$ |

Why do the signs decide? Look far out, where x and y are large. There the squares outweigh everything else, as the highest power did in lesson 3.6. So the curve can only run off in a direction in which the two square terms cancel or nearly cancel, so that $$Ax^2 + Cy^2$$ stays small compared with $$x^2 + y^2$$.

- **Same sign.** $$Ax^2 + Cy^2$$ grows without bound in every direction. No point of the curve can be far away. The curve is closed: an ellipse or a circle.
- **Opposite signs.** $$Ax^2 + Cy^2 = 0$$ along two directions, $$y = \pm\sqrt{-A/C}\;x$$. The curve runs off along both: a hyperbola, and these are the slopes of its asymptotes. For $$\frac{x^2}{a^2} - \frac{y^2}{b^2}$$ the root is $$\frac{b}{a}$$, as in Step 5.
- **One square missing.** Only one direction is left, the direction of the axis that has no square: a parabola.

The table names a family, not yet a curve. Step 1 showed that the constant can turn a circle into a point or into nothing. The same can happen in every family, and Step 7 shows how to see it.

One term is missing in the form above: a product xy. An equation with such a term describes a curve of the same families that is turned against the axes. Step 8 comes back to it.

### Step 7: Complete the square: centre, axes, and what the right side decides

Take the ellipse of the table:

$$4x^2 + 9y^2 - 16x + 54y + 61 = 0$$

**1. Group** the terms of each variable and take its coefficient out of the group:

$$4\,(x^2 - 4x) + 9\,(y^2 + 6y) = -61$$

**2. Complete** each square inside its bracket:

$$4\,\bigl[(x - 2)^2 - 4\bigr] + 9\,\bigl[(y + 3)^2 - 9\bigr] = -61$$

**3. Clear** the brackets. The numbers that come out carry the factor of their bracket: $$4 \cdot 4 = 16$$ and $$9 \cdot 9 = 81$$, not 4 and 9.

$$4\,(x - 2)^2 + 9\,(y + 3)^2 = -61 + 16 + 81 = 36$$

**4. Divide** by the right side, so that it becomes 1:

$$\frac{(x - 2)^2}{9} + \frac{(y + 3)^2}{4} = 1$$

**5. Read.** It is the ellipse of Step 2 with $$x - 2$$ in place of x and $$y + 3$$ in place of y. By lesson 3.3 that is a shift: 2 to the right and 3 down. So the centre is (2, −3), the half axes are 3 along x and 2 along y, and $$c = \sqrt{9 - 4} = 2.236$$.

{% include figure.html name="conic-centre" caption="The ellipse of Step 7. Completing the square found its centre, and the two numbers under the squares gave its half axes." %}

**6. Check** with a point that is easy to find. The right end is (5, −3). In the equation as it was given:

$$\begin{aligned} &4 \cdot 25 + 9 \cdot 9 - 16 \cdot 5 + 54 \cdot (-3) + 61 \\[4pt] &\quad = 100 + 81 - 80 - 162 + 61 = 0 \end{aligned}$$

The check takes a minute and catches nearly every slip of moves 1 to 4.

**The right side decides, in every family.** After move 3 the equation reads

$$A\,(x - h)^2 + C\,(y - k)^2 = R$$

What it describes depends on R.

| Family by the signs | Right side R | What the equation describes |
| --- | --- | --- |
| ellipse or circle | same sign as A and C | an ellipse or a circle |
| ellipse or circle | 0 | one point, the centre |
| ellipse or circle | the other sign | nothing |
| hyperbola | not 0 | a hyperbola. The sign of R decides whether it opens left and right or up and down |
| hyperbola | 0 | two straight lines that cross at the centre |
| parabola | | a parabola, if the variable without a square is present. If it is missing, two parallel lines, one line or nothing |

Two of these in numbers. With the constant 97 in place of 61, the ellipse above becomes $$4\,(x - 2)^2 + 9\,(y + 3)^2 = 0$$: only the point (2, −3). And the hyperbola of the table with the constant 17 in place of −127 becomes

$$\begin{aligned} &9\,(x + 3)^2 - 16\,(y - 2)^2 = 0 \\[4pt] &\text{so}\quad 3\,(x + 3) = \pm 4\,(y - 2) \end{aligned}$$

which is a pair of lines through (−3, 2). A hyperbola whose right side shrinks to 0 collapses onto its own asymptotes.

### Step 8: Slices of a cone, turned curves, and what each curve is good for

**The name.** Greek geometers found these curves as cuts of a cone more than 2,300 years ago, and about 2,200 years ago Apollonius of Perga got them all from one double cone. Take a double cone, two cones tip to tip, and cut it with a flat blade. The angle of the cut decides the curve.

{% include figure.html name="conic-cone" caption="A double cone seen from the side, cut four ways. Only the steepest cut goes through both halves, which is why the hyperbola has two branches." %}

The picture also explains the special cases of Step 7. A cut exactly through the tip gives one point, or two crossing lines, or one line.

**A turned curve.** With a term in xy the general equation is

$$A x^2 + B x y + C y^2 + D x + E y + F = 0$$

The far-out view of Step 6 still works. Go far out along a line $$y = mx$$. The terms of the second degree become $$x^2\,(A + Bm + Cm^2)$$, and the curve can follow this direction only if

$$C m^2 + B m + A = 0$$

This is a quadratic equation for the slope m. Lesson 1.8 counts its solutions with the discriminant, which is here $$B^2 - 4AC$$.

> **The far-out test.** For $$A x^2 + B x y + C y^2 + \dots = 0$$:
>
> - $$B^2 - 4AC < 0$$: no direction leads far away. Ellipse family.
> - $$B^2 - 4AC = 0$$: one direction. Parabola family.
> - $$B^2 - 4AC > 0$$: two directions. Hyperbola family.

Without an xy term, $$B = 0$$ and the test asks for the sign of $$-4AC$$. It is negative exactly when A and C have the same sign, so the test agrees with the table of Step 6. And the curve $$xy = 1$$, the graph of $$y = \frac{1}{x}$$ from lesson 3.7, has $$A = C = 0$$ and $$B = 1$$: the test gives 1, a hyperbola. Its asymptotes are the two axes. A direction straight up has no slope m. To cover it, swap the roles of x and y. The argument here is a view from far away, not a full proof. Stage 12 turns the axes and proves it. Problem 13 turns a curve by hand in the one case that needs no new tools.

**What each curve does.** Each conic is defined by a rule about distances, and each rule is the reason for a use.

| Curve | Its rule | What that is good for |
| --- | --- | --- |
| circle | same distance from one point | wheels, and every zone "within r of a place" |
| ellipse | the two distances to the foci add up to a constant | whatever leaves one focus and bounces off the curve arrives at the other, all of it at the same time: reflectors, rooms that carry a whisper. Planets and moons run on ellipses |
| parabola | as far from the focus as from a line | parallel rays meet in the focus: dishes, telescope mirrors, solar cookers. Run backwards: headlights |
| hyperbola | the two distances to the foci differ by a constant | finding a source from the difference of two arrival times. Paths of bodies that fly past the Sun once |

## Why it works

**From the string to the equation.** A point (x, y) is on the string curve of Step 3 when its distances to the pins (−c, 0) and (c, 0) add up to 2a:

$$\sqrt{(x + c)^2 + y^2} + \sqrt{(x - c)^2 + y^2} = 2a$$

Two roots cannot be squared away at once. Move one to the right side and square:

$$\begin{aligned} (x + c)^2 + y^2 &= 4a^2 - 4a\,\sqrt{(x - c)^2 + y^2} \\[4pt] &\quad {} + (x - c)^2 + y^2 \end{aligned}$$

Multiply the brackets out. The terms $$x^2$$, $$y^2$$ and $$c^2$$ appear on both sides and drop out. What is left is $$4cx = 4a^2 - 4a\sqrt{\dots}$$, or

$$a\,\sqrt{(x - c)^2 + y^2} = a^2 - cx$$

Square once more and collect:

$$\begin{aligned} & a^2 x^2 - 2a^2 c x + a^2 c^2 + a^2 y^2 = a^4 - 2a^2 c x + c^2 x^2 \\[4pt] & \text{so}\quad (a^2 - c^2)\,x^2 + a^2 y^2 = a^2\,(a^2 - c^2) \end{aligned}$$

Write $$b^2$$ for $$a^2 - c^2$$, which is positive because the string is longer than the distance of the pins. Then divide by $$a^2 b^2$$:

$$\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1 \qquad ∎$$

The line before the second squaring is worth a look of its own. Divided by a, it says that the distance from a point of the ellipse to the focus (c, 0) is $$a - \frac{c}{a}\,x = a - e\,x$$. It depends on x alone, and in the simplest way. For the point (2.4, 1.2) of Step 3 that is $$3 - 0.7454 \cdot 2.4 = 1.211$$, as measured there.

**And the way back.** So far every point of the string curve obeys the equation. Does every point of the ellipse lie on the string curve? Squaring is a one-way step, so this needs a look of its own. Take any point of the ellipse and put $$y^2 = b^2\left(1 - \frac{x^2}{a^2}\right)$$ into the two distances, with $$c = e\,a$$ and $$b^2 = a^2\,(1 - e^2)$$. Both turn into perfect squares:

$$\begin{aligned} &(x - c)^2 + y^2 = (a - e\,x)^2 \\[4pt] &\text{and}\quad (x + c)^2 + y^2 = (a + e\,x)^2 \end{aligned}$$

On the ellipse x lies between −a and a, and e is less than 1, so both brackets are positive. The two distances are $$a - e\,x$$ and $$a + e\,x$$, and their sum is 2a. The two curves are the same.

**The hyperbola comes out of the same lines.** Start with a difference of the two roots in place of the sum. After the first squaring, the only trace of the change is the sign in front of the root that is left. The second squaring removes that sign too, and you arrive at the very same line:

$$(a^2 - c^2)\,x^2 + a^2 y^2 = a^2\,(a^2 - c^2)$$

The only change is that now $$a < c$$, because a difference of two distances is smaller than the distance between the foci. So $$a^2 - c^2$$ is negative. Write $$-b^2$$ for it, divide by $$-a^2 b^2$$, and the result is $$\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1$$.

Keep this in mind: **the algebra cannot tell a sum from a difference.** Squaring forgets signs. What separates ellipse and hyperbola is only whether a is larger or smaller than c. Example 3 shows what happens when nobody looks.

**Why a parabola sends every ray to its focus.** Take a point P on the parabola, and let D be the point straight below it on the directrix. By the rule of the parabola, P is as far from F as from D.

{% include figure.html name="conic-tangent" caption="The line through P that has F and D at equal distances on its two sides touches the parabola at P and nowhere else. It turns a ray from above towards F." %}

Draw the line through P and through M, the middle of F and D. P is as far from F as from D, and so is M. The line through two such points lies exactly between F and D, like a mirror between them, so every point of it is as far from F as from D. Now take any point Q of the line other than P. The point of the directrix straight below Q is not D but another point, E, and the straight way down is the shortest way to a line. So

$$\text{distance from Q to the directrix} < QD = QF$$

Q is nearer to the directrix than to the focus. It lies outside the parabola, on the side of the directrix. So the line has exactly one point on the parabola, P, and stays outside everywhere else: it touches the parabola at P. A curved mirror acts at each point like the line that touches it there.

The triangle F, P, D has two equal sides, and the line PM cuts it into two mirror halves. So the line makes the same angle with PF as with PD. Now let a ray come straight down to P, along the upright line through D. Above P it makes the same angle with the touching line as the stretch PD makes below P, because the two are parts of one straight line. That is also the angle of PF. A mirror sends a ray off at the angle at which it arrived, so the ray leaves along PF. One point is left over: at the lowest point of the dish P and M are the same point. There the ray runs down the axis, meets the dish at a right angle and comes straight back through F. So every ray parallel to the axis goes through the focus. ∎

**Why completing the square finds the centre.** Shifting a curve by h to the right and k upwards replaces x by $$x - h$$ and y by $$y - k$$. Multiply out one such square:

$$A\,(x - h)^2 = A x^2 - 2Ah\,x + A h^2$$

The shift creates a term in x and changes the constant. It never changes A. So when neither A nor C is 0, the numbers D and E of the general form come from the shift alone, with $$h = -\frac{D}{2A}$$ and $$k = -\frac{E}{2C}$$. (In a parabola one of them does more. In $$y^2 - 8x - 6y + 1 = 0$$ the −8 is −4p.) The numbers A and C carry the shape. That is why the signs of A and C alone name the family, and why the constant, which the shift has changed, must be worked out before you can say more.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Three sentences hold the lesson. An ellipse keeps the sum of two distances fixed, a hyperbola keeps their difference fixed, and a parabola keeps the distance to a point equal to the distance to a line. When you are unsure of a formula, test it on a special point. The top of the ellipse gives $$b^2 + c^2 = a^2$$. The corner of the box gives $$a^2 + b^2 = c^2$$ for the hyperbola. The rim of a dish gives its p. And every equation in general form gives up its secrets to the same five moves: group, complete, clear, divide, read.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: An oval table top

A carpenter wants to cut an oval table top, 180 cm long and 120 cm wide, from one board. She will draw the outline with two pins and a string.

**Asked.** Where the pins go, how long the string must be, the area of the top, and how exactly the pins must be placed if the width may be wrong by at most 1 cm.

**Plan.** The half axes are half the length and half the width. The string is the long axis. The pins follow from $$b^2 + c^2 = a^2$$. For the last question, move a pin by 1 cm and see what the width does.

**Work.** The half axes are $$a = 90$$ and $$b = 60$$.

$$c = \sqrt{90^2 - 60^2} = \sqrt{4500} = 67.08 \text{ cm}$$

The pins go on the long centre line, 67.1 cm to each side of the middle. That is 134.2 cm apart and 22.9 cm in from each end. The string has 180 cm between its two knots.

The area is

$$\pi \cdot 90 \cdot 60 = 16{,}965 \text{ cm}^2$$

which is 1.70 square metres.

Now the pins. Suppose each one sits 1 cm too far out, so $$c = 68.08$$. The string is still 180 cm, so a stays 90 and b changes:

$$b = \sqrt{90^2 - 68.08^2} = \sqrt{3465.1} = 58.9 \text{ cm}$$

The top would be 117.7 cm wide, 2.3 cm too narrow. With each pin 1 cm too far in, $$c = 66.08$$ gives $$b = \sqrt{3733.4} = 61.1$$ and a width of 122.2 cm. An error of 1 cm at the pins becomes more than 2 cm in the width. For a width between 119 and 121 cm, b must lie between 59.5 and 60.5:

$$\begin{aligned} &c = \sqrt{8100 - 59.5^2} = 67.53 \\[4pt] &\text{and}\quad c = \sqrt{8100 - 60.5^2} = 66.63 \end{aligned}$$

So each pin must be right to about 4 mm.

**Close.** Check the pins with the top point of the outline. There each half of the string is the long side of a right triangle with the legs 60 and 67.08: $$60^2 + 67.08^2 = 8099.7$$, and $$90^2 = 8100$$. Check the size of the area: a rectangle of 180 by 120 has 21,600 square centimetres, and the oval must be smaller, by the factor $$\frac{\pi}{4} = 0.785$$.

**Answer:** Pins 67.1 cm to each side of the middle, 180 cm of string between the knots, an area of 1.70 square metres. The length of the top depends only on the string. The width depends on the pins, which must be right to about 4 mm.

### Example 2: The five moves on a hyperbola

Take the curve

$$9x^2 - 16y^2 + 54x + 64y - 127 = 0$$

**Asked.** What it is, its centre, its vertices and foci, and its asymptotes.

**Plan.** The moves of Step 7, in their order, and a check at the end.

**Work.**

<details class="check" markdown="1">
<summary>Your move: name the family from the signs alone. Then open.</summary>

The squares have the coefficients 9 and −16, with opposite signs. It is the hyperbola family. Whether it is a real hyperbola or a pair of lines, the right side will tell.

</details>

<details class="check" markdown="1">
<summary>Your move: group the terms and take the coefficients out. Then open.</summary>

$$9\,(x^2 + 6x) - 16\,(y^2 - 4y) = 127$$

Watch the second bracket. The factor in front is −16, so the term $$+64y$$ becomes $$-4y$$ inside. Multiply back to be sure: $$-16 \cdot (-4y) = +64y$$.

</details>

<details class="check" markdown="1">
<summary>Your move: complete both squares and clear the brackets. Then open.</summary>

$$9\,\bigl[(x + 3)^2 - 9\bigr] - 16\,\bigl[(y - 2)^2 - 4\bigr] = 127$$

Clearing the brackets gives $$9 \cdot (-9) = -81$$ and $$-16 \cdot (-4) = +64$$ on the left:

$$\begin{aligned} & 9\,(x + 3)^2 - 81 - 16\,(y - 2)^2 + 64 = 127 \\[4pt] & \text{so}\quad 9\,(x + 3)^2 - 16\,(y - 2)^2 = 144 \end{aligned}$$

The right side is not 0. It is a real hyperbola.

</details>

<details class="check" markdown="1">
<summary>Your move: divide by the right side and read the curve. Then open.</summary>

$$\frac{(x + 3)^2}{16} - \frac{(y - 2)^2}{9} = 1$$

The centre is (−3, 2). The term with x has the plus sign, so the curve opens to the left and to the right, with $$a = 4$$ and $$b = 3$$. Then $$c = \sqrt{16 + 9} = 5$$.

- Vertices: 4 to each side of the centre, (−7, 2) and (1, 2).
- Foci: 5 to each side of the centre, (−8, 2) and (2, 2).
- Asymptotes: through the centre with the slopes $$\pm\frac{3}{4}$$, so $$y - 2 = \pm\frac{3}{4}\,(x + 3)$$.

</details>

<details class="check" markdown="1">
<summary>Your move: check with a vertex in the equation as it was given. Then open.</summary>

The vertex (1, 2):

$$\begin{aligned} &9 \cdot 1 - 16 \cdot 4 + 54 \cdot 1 + 64 \cdot 2 - 127 \\[4pt] &\quad = 9 - 64 + 54 + 128 - 127 = 0 \end{aligned}$$

It fits. A point of the curve that is not on its axis makes a second check. For $$x = 5$$ the standard form gives $$\frac{64}{16} - \frac{(y - 2)^2}{9} = 1$$, so $$(y - 2)^2 = 27$$ and $$y = 7.196$$. The asymptote is at $$2 + \frac{3}{4} \cdot 8 = 8$$ there. The curve runs a little below it, as it should.

</details>

**Close.** The family came from the signs, the place from completing the square, the size from the division, and the direction from the term with the plus sign.

**Answer:** A hyperbola with the centre (−3, 2) that opens left and right. Vertices (−7, 2) and (1, 2), foci (−8, 2) and (2, 2), asymptotes $$y - 2 = \pm\frac{3}{4}\,(x + 3)$$.

### Example 3: A time difference that cannot be

Off the happy path. The two microphones of Step 5 stand at A = (−500, 0) and B = (500, 0), in metres. The next day the log shows a bang that reached B 3.3 seconds before A. An assistant is asked on which curve the source lies.

Here is the plan. Work it before you open the solution.

**Asked.** The curve on which the source of the bang lies, or whatever else the reading tells.

**Plan.** Turn the time into a difference of distances, 2a, with 340 m per second. The foci are the microphones, so $$c = 500$$. Find $$b^2 = c^2 - a^2$$ and write the hyperbola down. Before trusting it, compare 2a with the distance between the microphones.

<details class="check" markdown="1">
<summary>Solution</summary>

**Work.** The difference of the distances is $$3.3 \cdot 340 = 1122$$ m, so $$a = 561$$. Then

$$b^2 = 500^2 - 561^2 = 250{,}000 - 314{,}721 = -64{,}721$$

A square that is negative.

**The wrong turn.** The assistant puts the number in as it is:

$$\begin{aligned} &\frac{x^2}{561^2} - \frac{y^2}{-64{,}721} = 1 \\[4pt] &\text{that is}\quad \frac{x^2}{561^2} + \frac{y^2}{254.4^2} = 1 \end{aligned}$$

That is the equation of an ellipse, 1,122 m long and 509 m wide, around both microphones. It looks like a result, and the report says: "the source lies on this ellipse".

Test one of its points. The right end, (561, 0), is 1,061 m from A and 61 m from B. The difference is 1,000 m, not 1,122. The sum is 1,122. And so it is for every point of that ellipse: it is the string curve of Step 3 with the microphones as pins and a string of 1,122 m. The algebra has quietly changed the question from a difference to a sum, because squaring cannot tell the two apart.

What is true is simpler. No point is 1,122 m nearer to B than to A when A and B are only 1,000 m apart. That is the triangle inequality from below of lesson 5.10: for every point P,

$$\lvert PA - PB \rvert \le AB = 1000$$

The largest time difference that the two microphones can ever show is $$\frac{1000}{340} = 2.94$$ seconds. The reading of 3.3 s is impossible by at least 0.36 s. So the reading is wrong, or an assumption is. The clocks of the two microphones may not run in step. The two microphones may have logged different sounds, such as an echo or a second bang. The speed of sound alone does not explain it: it would have to be below $$\frac{1000}{3.3} = 303$$ m per second, and sound is that slow only in air colder than −40 °C.

*How to notice:* compare 2a with the distance between the foci before you write any equation. A hyperbola needs $$a < c$$ and an ellipse needs $$a > c$$. A negative $$b^2$$ is an alarm. It is never a sign to be moved to the other side.

**Check.** Look at the border case. A difference of exactly 1,000 m is possible, but only on the straight line through A and B, beyond B. There the way to A is the way to B plus the whole distance between the two. A reading of 2.94 s would say "on that line, beyond B", and anything above it says "check the equipment".

**Answer:** There is no such curve. The reading is impossible by at least 0.36 s. The right report is that the measurement is faulty, with the three things to check: the clocks, the matching of the sounds, and the distance between the microphones, on which the limit of 2.94 s rests.

</details>

## What people get wrong

- **Calling it an ellipse because the signs are equal.** The signs name a family. The curve may be a single point or nothing. *How to notice:* complete the square and look at the sign of the right side before you say anything about size.
- **Forgetting the factor when the square is completed.** In $$9\,[(x + 3)^2 - 9]$$ the number that comes out is 81, not 9, and with a factor of −16 the sign flips as well. *How to notice:* put one point of your result, a vertex or an end of an axis, into the equation as it was given.
- **Reading the half axes from the coefficients.** In $$4x^2 + 9y^2 = 36$$ the half axes are 3 along x and 2 along y, not 2 and 3 and not 4 and 9. *How to notice:* divide until the right side is 1, or put $$y = 0$$ and solve for x.
- **Giving a to the larger number in a hyperbola.** In $$\frac{y^2}{4} - \frac{x^2}{9} = 1$$ the curve crosses the y-axis at 2 and −2, so $$a = 2$$, though 9 is larger. *How to notice:* put the other variable equal to 0. The axis that gives a solution is the one the curve crosses.
- **Mixing up the two rules for c.** For the ellipse $$c^2 = a^2 - b^2$$, for the hyperbola $$c^2 = a^2 + b^2$$. *How to notice:* the foci of an ellipse lie inside it, so $$c < a$$. The foci of a hyperbola lie beyond its vertices, so $$c > a$$.
- **Taking 4p for p.** In $$x^2 = 12y$$ the focus is at the height 3, not 12. *How to notice:* take one point of the curve, here (6, 3), and compare its distance to your focus with its distance to your directrix.
- **Reading the centre with the wrong sign.** $$(x + 3)^2$$ belongs to a centre with $$x = -3$$. *How to notice:* the centre makes both brackets 0.
- **Thinking of a hyperbola as two parabolas.** A parabola gets steeper for ever and has no asymptotes. A branch of a hyperbola straightens out. *How to notice:* far from the centre, the slope of a hyperbola settles at $$\pm\frac{b}{a}$$.

## Your turn

Thirteen problems. Each solution is folded. Work the problem first, then open it.

### Warm-up

**1.** Name the family of each equation from its coefficients alone. Then complete the square and say what the equation really describes.

- (a) $$3x^2 + 3y^2 - 12x + 5 = 0$$
- (b) $$2x^2 - 5y^2 + 4x - 1 = 0$$
- (c) $$y^2 + 6y - 2x + 1 = 0$$
- (d) $$x^2 + 4y^2 + 2x - 8y + 1 = 0$$
- (e) $$x^2 - 6x + 5 = 0$$
- (f) $$-2x^2 - 2y^2 + 8y + 10 = 0$$

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** Equal coefficients: circle family. $$3\,(x - 2)^2 + 3y^2 = 12 - 5 = 7$$. The right side is positive, so it is a circle, with the centre (2, 0) and $$r^2 = \frac{7}{3}$$.

**(b)** Opposite signs: hyperbola family. $$2\,(x + 1)^2 - 5y^2 = 1 + 2 = 3$$. Not 0, so a real hyperbola, with the centre (−1, 0), open to the left and right.

**(c)** Only y is squared, and x is present: a parabola. $$(y + 3)^2 = 2x + 8 = 2\,(x + 4)$$. Vertex (−4, −3), open to the right.

**(d)** Same sign, not equal: ellipse family. $$(x + 1)^2 + 4\,(y - 1)^2 = -1 + 1 + 4 = 4$$. Positive, so an ellipse with the centre (−1, 1) and the half axes 2 and 1.

**(e)** Only x is squared, which points to the parabola family. But y is missing altogether. $$x^2 - 6x + 5 = (x - 1)(x - 5) = 0$$ holds for $$x = 1$$ and for $$x = 5$$, whatever y is. Two upright parallel lines.

**(f)** Equal coefficients, both −2: circle family. Divide by −2: $$x^2 + y^2 - 4y - 5 = 0$$, so $$x^2 + (y - 2)^2 = 9$$. A circle with the centre (0, 2) and the radius 3.

**Check.** For (d), the right end of the ellipse is (1, 1): $$1 + 4 + 2 - 8 + 1 = 0$$. For (f), the top of the circle is (0, 5): $$-50 + 40 + 10 = 0$$.

**Answer:** (a) circle, (b) hyperbola, (c) parabola, (d) ellipse, (e) two parallel lines, (f) circle. The signs gave the family each time, and only (e) turned out to be something else.

</details>

**2.** Complete the square and say what each equation describes.

- (a) $$x^2 + y^2 + 4x - 10y + 4 = 0$$
- (b) $$2x^2 + 2y^2 - 4x + 12y + 20 = 0$$
- (c) $$x^2 + y^2 - 2x + 2y + 5 = 0$$
- (d) Does the point (2, 1) lie inside the curve of (a), on it or outside?

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** $$(x + 2)^2 - 4 + (y - 5)^2 - 25 + 4 = 0$$, so $$(x + 2)^2 + (y - 5)^2 = 25$$. A circle with the centre (−2, 5) and the radius 5.

**(b)** Divide by 2 first: $$x^2 + y^2 - 2x + 6y + 10 = 0$$. Then $$(x - 1)^2 + (y + 3)^2 = 1 + 9 - 10 = 0$$. Only the point (1, −3).

**(c)** $$(x - 1)^2 + (y + 1)^2 = 1 + 1 - 5 = -3$$. No point at all.

**(d)** The square of the distance from (2, 1) to the centre (−2, 5) is $$4^2 + 4^2 = 32$$. That is more than 25, so the point lies outside, at the distance 5.66 from the centre.

**Check.** For (a), the point (3, 5) should be on the circle, 5 to the right of the centre: $$9 + 25 + 12 - 50 + 4 = 0$$. For (d) there is a shortcut worth knowing. Put (2, 1) into the left side of (a) as given: $$4 + 1 + 8 - 10 + 4 = 7$$. That is $$32 - 25$$. The left side is negative inside the circle, 0 on it and positive outside.

**Answer:** (a) a circle, centre (−2, 5), radius 5. (b) the point (1, −3). (c) nothing. (d) outside.

</details>

**3.** For the curve $$25x^2 + 9y^2 + 50x - 36y - 164 = 0$$ find the centre, the half axes, the four ends of the axes, the foci, the eccentricity and the area.

<details class="check" markdown="1">
<summary>Solution</summary>

Group and take the coefficients out: $$25\,(x^2 + 2x) + 9\,(y^2 - 4y) = 164$$.

Complete and clear: $$25\,(x + 1)^2 - 25 + 9\,(y - 2)^2 - 36 = 164$$, so

$$\begin{aligned} &25\,(x + 1)^2 + 9\,(y - 2)^2 = 225 \\[4pt] &\text{and}\quad \frac{(x + 1)^2}{9} + \frac{(y - 2)^2}{25} = 1 \end{aligned}$$

The centre is (−1, 2). The larger number, 25, stands under the y-bracket, so the ellipse stands upright: the half axes are 5 along y and 3 along x.

- Ends: (−1, 7) and (−1, −3) on the long axis, (2, 2) and (−4, 2) on the short one.
- $$c = \sqrt{25 - 9} = 4$$. The foci lie on the long axis, 4 above and below the centre: (−1, 6) and (−1, −2).
- Eccentricity: $$e = \frac{4}{5} = 0.8$$.
- Area: $$\pi \cdot 5 \cdot 3 = 47.1$$.

**Check.** The end (2, 2) in the equation as given: $$100 + 36 + 100 - 72 - 164 = 0$$. And the string test at the same point: its distances to the two foci are both $$\sqrt{3^2 + 4^2} = 5$$, and their sum is 10, the long axis.

**Answer:** Centre (−1, 2), half axes 3 along x and 5 along y, foci (−1, 6) and (−1, −2), eccentricity 0.8, area 47.1.

</details>

**4.** Find the vertex, the direction, the focus and the directrix of each parabola.

- (a) $$y^2 - 8x - 6y + 1 = 0$$
- (b) $$x^2 + 4x + 6y - 8 = 0$$
- (c) $$y = 0.02\,x^2$$

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** Complete the square in y: $$(y - 3)^2 - 9 - 8x + 1 = 0$$, so $$(y - 3)^2 = 8\,(x + 1)$$. The vertex is (−1, 3). The variable without a square is x and the right side grows with x, so the parabola opens to the right. $$4p = 8$$ gives $$p = 2$$: the focus is (1, 3) and the directrix is the line $$x = -3$$.

**(b)** $$(x + 2)^2 - 4 + 6y - 8 = 0$$, so $$(x + 2)^2 = -6\,(y - 2)$$. The vertex is (−2, 2). The minus sign means that it opens downwards. $$4p = 6$$ gives $$p = 1.5$$: the focus is (−2, 0.5) and the directrix is the line $$y = 3.5$$.

**(c)** $$x^2 = 50y$$, so $$4p = 50$$ and $$p = 12.5$$. The vertex is the origin, the parabola opens upwards, the focus is (0, 12.5) and the directrix is $$y = -12.5$$.

**Check.** Test one point of each against the rule "as far from the focus as from the directrix". (a) The point (1, 7): 4 from the focus (1, 3) and 4 from the line $$x = -3$$. (b) The point (4, −4): $$\sqrt{6^2 + 4.5^2} = 7.5$$ from the focus and $$3.5 + 4 = 7.5$$ from the line. (c) The point (50, 50): $$\sqrt{50^2 + 37.5^2} = 62.5$$ from the focus and 62.5 from the line.

**Answer:** (a) vertex (−1, 3), opens right, focus (1, 3), directrix $$x = -3$$. (b) vertex (−2, 2), opens down, focus (−2, 0.5), directrix $$y = 3.5$$. (c) vertex (0, 0), opens up, focus (0, 12.5), directrix $$y = -12.5$$.

</details>

**5.** Find the mistakes. For the curve $$4x^2 - y^2 - 8x - 6y - 9 = 0$$ somebody writes:

> $$4\,(x^2 - 2x) - (y^2 + 6y) = 9$$
>
> $$4\,(x - 1)^2 - (y + 3)^2 = 9 + 1 + 9 = 19$$
>
> "A hyperbola with the centre (1, −3). Divided by 19: $$a^2 = 4.75$$, so the vertices are (−1.18, −3) and (3.18, −3)."

There are two mistakes in one line. Find both, and give the right curve.

<details class="check" markdown="1">
<summary>Solution</summary>

The first line is right. The mistakes are in what the completed squares add.

- $$x^2 - 2x = (x - 1)^2 - 1$$, and this stands inside a bracket with the factor 4. So the left side loses 4, not 1, and 4 must be added on the right.
- $$y^2 + 6y = (y + 3)^2 - 9$$, inside a bracket with the factor −1. So the left side gains 9, and 9 must be taken away on the right, not added.

Done properly:

$$\begin{aligned} &4\,(x - 1)^2 - 4 - (y + 3)^2 + 9 = 9 \\[4pt] &\text{so}\quad 4\,(x - 1)^2 - (y + 3)^2 = 4 \end{aligned}$$

$$(x - 1)^2 - \frac{(y + 3)^2}{4} = 1$$

A hyperbola with the centre (1, −3), open to the left and right, with $$a = 1$$ and $$b = 2$$. The vertices are (0, −3) and (2, −3), and the asymptotes have the slopes ±2. The centre in the faulty solution was right, because the mistakes only touched the constant.

**Check.** The check of Step 7 finds the fault at once. The claimed vertex (3.18, −3) in the equation as given:

$$4 \cdot 3.18^2 - 9 - 8 \cdot 3.18 + 18 - 9 = 15.0$$

Not 0. The vertex (2, −3): $$16 - 9 - 16 + 18 - 9 = 0$$.

**Answer:** The 1 should be 4, and the second 9 should be subtracted. The curve is $$(x - 1)^2 - \frac{(y + 3)^2}{4} = 1$$ with the vertices (0, −3) and (2, −3).

</details>

### In the wild

**6.** A solar cooker is a mirror in the shape of a parabola turned around its axis. It is 1.2 m wide and 0.3 m deep.

- (a) How high above the lowest point of the mirror must the pot hang?
- (b) The cook wants the pot lower, 0.2 m above the lowest point, with a mirror of the same width. How deep must the new mirror be?
- (c) A mirror in the shape of a long trough for a solar power plant is 5.8 m wide. Its pipe runs 1.7 m above the lowest line of the trough. How deep is the trough?

<details class="check" markdown="1">
<summary>Solution</summary>

Put the lowest point at the origin. The mirror is $$x^2 = 4py$$, and the pot or the pipe belongs at the focus, p above the lowest point. A mirror of the width w and the depth d has the rim point $$\left(\frac{w}{2}, d\right)$$:

$$\begin{aligned} &\frac{w^2}{4} = 4pd \\[4pt] &\text{so}\quad p = \frac{w^2}{16\,d} \\[4pt] &\text{and}\quad d = \frac{w^2}{16\,p} \end{aligned}$$

**(a)** $$p = \frac{1.2^2}{16 \cdot 0.3} = \frac{1.44}{4.8} = 0.3$$ m. The pot hangs exactly level with the rim.

**(b)** $$d = \frac{1.44}{16 \cdot 0.2} = 0.45$$ m. A lower focus needs a deeper mirror, and now the pot hangs well inside it.

**(c)** $$d = \frac{5.8^2}{16 \cdot 1.7} = \frac{33.64}{27.2} = 1.24$$ m.

**Check.** For (a), test the rim point (0.6, 0.3) against the rule of the parabola. Its distance to the focus (0, 0.3) is 0.6. Its distance to the directrix $$y = -0.3$$ is 0.6. For the sizes: the focus lies level with the rim exactly when the depth equals p, and then $$w = 4p$$, as in (a).

**Answer:** (a) 0.3 m, level with the rim. (b) 0.45 m deep. (c) 1.24 m deep.

</details>

**7.** A planet or a comet runs on an ellipse with the Sun at one focus. For the Earth, half the long axis is $$a = 149.598$$ million km and the eccentricity is $$e = 0.0167$$ (NASA Earth fact sheet).

- (a) How far is the Sun from the centre of the orbit? What are the smallest and the largest distance between Earth and Sun?
- (b) Find the short half axis b. On a drawing of the orbit that is 30 cm long, how much shorter is the short half axis than the long one, and how far from the centre is the Sun?
- (c) Halley's comet, in rounded values for its visit of 1986, has $$a = 17.83$$ and $$e = 0.967$$, where the unit is the mean distance between Earth and Sun. Find its smallest and largest distance from the Sun and its short half axis.

<details class="check" markdown="1">
<summary>Solution</summary>

From $$e = \frac{c}{a}$$ the Sun is $$c = e\,a$$ from the centre. The nearest point of the orbit is the end of the long axis on the Sun's side, at the distance $$a - c$$. The farthest is the other end, at $$a + c$$. And $$b = \sqrt{a^2 - c^2} = a\,\sqrt{1 - e^2}$$.

**(a)** $$c = 0.0167 \cdot 149.598 = 2.498$$ million km. Smallest distance: $$149.598 - 2.498 = 147.100$$ million km. Largest: $$149.598 + 2.498 = 152.096$$ million km.

**(b)** The short half axis, in million km:

$$\begin{aligned} b &= 149.598 \cdot \sqrt{1 - 0.0167^2} \\[4pt] &= 149.598 \cdot 0.99986 \\[4pt] &= 149.577 \end{aligned}$$

That is only 0.021 million km less than a. On a drawing 30 cm long, with $$a = 15$$ cm, the short half axis is shorter by $$15 \cdot 0.00014 = 0.002$$ cm, far less than the width of a pencil line. The Sun sits $$15 \cdot 0.0167 = 0.25$$ cm from the centre. So the orbit of the Earth is a circle to the eye, but a circle with the Sun 2.5 mm off its centre.

**(c)** Smallest distance: $$a\,(1 - e) = 17.83 \cdot 0.033 = 0.59$$. Largest: $$17.83 \cdot 1.967 = 35.07$$. Short half axis: $$17.83 \cdot \sqrt{1 - 0.967^2} = 17.83 \cdot 0.2548 = 4.54$$. The comet comes closer to the Sun than the Earth ever does and then goes out 35 times as far. Its orbit is nearly four times as long as it is wide.

**Check.** Smallest plus largest distance must be the long axis. Earth: $$147.100 + 152.096 = 299.196 = 2 \cdot 149.598$$. Comet: $$0.59 + 35.07 = 35.66 = 2 \cdot 17.83$$. The fact sheet itself lists 147.095 and 152.100 million km. The difference in the fifth digit comes from the rounded eccentricity.

**Answer:** (a) 2.498 million km off centre. Between 147.100 and 152.096 million km. (b) $$b = 149.577$$ million km. On the drawing the half axes differ by 0.002 cm and the Sun is 0.25 cm off centre. (c) Between 0.59 and 35.07, with the short half axis 4.54.

</details>

**8.** A machine that breaks kidney stones without surgery makes a sharp pressure wave with a spark under water. The spark sits at one focus of a metal bowl whose inner wall is part of an ellipse turned around its long axis. The patient is placed so that the stone lies at the other focus. Published measurements of an early machine of this kind, the Dornier HM3, give the half axes 138 mm and 77.5 mm.

- (a) How far from the spark must the stone be?
- (b) How long is the way of the wave from the spark to the wall and on to the stone? Does it depend on where the wave meets the wall?
- (c) Sound travels about 1,500 m per second in water. How long does the reflected wave need, and how much earlier does the part arrive that goes straight from the spark to the stone?
- (d) Why would a bowl in the shape of a parabola not do?

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** The distance from the centre to a focus, in mm:

$$\begin{aligned} c &= \sqrt{138^2 - 77.5^2} = \sqrt{19{,}044 - 6006.25} \\[4pt] &= \sqrt{13{,}037.75} = 114.2 \end{aligned}$$

The foci are $$2c = 228.4$$ mm apart. That is where the stone must be.

**(b)** For every point of an ellipse the two distances to the foci add up to the long axis. So each reflected part of the wave travels $$2a = 276$$ mm, wherever it meets the wall.

**(c)** $$\frac{0.276}{1500} = 0.000184$$ seconds, which is 184 millionths of a second. The direct part needs $$\frac{0.2284}{1500} = 0.000152$$ seconds, so it arrives 32 millionths of a second earlier. It is weak, because it spreads in all directions. The reflected parts are strong because of (b): they left together, they travelled the same length, so they all arrive at the same moment at the same point.

**(d)** A parabola has one focus. It would turn the wave into a parallel beam. Only the ellipse brings what leaves one point together again at a second point.

**Check.** The study that gives the half axes also gives the half distance of the foci as 114 mm, which agrees with (a). The size of (c) is sensible: 276 mm at 1.5 mm per millionth of a second is 184 millionths.

**Answer:** (a) 228.4 mm. (b) 276 mm for every path. (c) 184 millionths of a second, and the direct part is 32 millionths earlier. (d) A parabola has no second focus.

</details>

**9.** A road goes through an arch in the shape of the upper half of an ellipse. The arch is 10 m wide at the road and 4 m high in the middle. A truck is 2.6 m wide and 3.4 m high.

- (a) Does the truck pass if it drives exactly in the middle of the road?
- (b) Does it pass in its own lane, with its inner side 0.4 m from the middle line?
- (c) How far from the middle line may its outer side be at most?

<details class="check" markdown="1">
<summary>Solution</summary>

Put the origin on the road in the middle of the arch. The arch is the upper half of

$$\begin{aligned} &\frac{x^2}{25} + \frac{y^2}{16} = 1 \\[4pt] &\text{so its height at x is}\quad y = 4\,\sqrt{1 - \frac{x^2}{25}} \end{aligned}$$

The truck has a flat top, so its upper corners decide. The corner farther from the middle is the critical one, because the arch is lower there.

**(a)** The corners are at $$x = \pm 1.3$$. The height of the arch there, in metres:

$$4\,\sqrt{1 - \frac{1.69}{25}} = 4 \cdot 0.9656 = 3.86$$

The truck passes, with 0.46 m to spare.

**(b)** The outer side is at $$x = 0.4 + 2.6 = 3.0$$. The height of the arch there, in metres:

$$4\,\sqrt{1 - \frac{9}{25}} = 4 \cdot 0.8 = 3.2$$

The truck is 3.4 m high. It hits the arch.

**(c)** Solve the equation for x at the height 3.4:

$$x = 5\,\sqrt{1 - \frac{3.4^2}{16}} = 5\,\sqrt{0.2775} = 2.63 \text{ m}$$

The outer side may be at most 2.63 m from the middle. The truck is 2.6 m wide, so its inner side must stay within 3 cm of the middle line, or cross it.

{% include figure.html name="conic-arch" caption="The same truck under the same arch. The middle of an arch is much kinder than its sides." %}

**Check.** The point (3, 3.2) must be on the ellipse: $$\frac{9}{25} + \frac{10.24}{16} = 0.36 + 0.64 = 1$$. And (c) lies between the cases (a) and (b), as it must: 1.3 passes, 3.0 does not.

**Answer:** (a) Yes, with 0.46 m to spare. (b) No, the arch is only 3.2 m high there. (c) 2.63 m, so the truck must drive along the middle line.

</details>

**10.** Two quarries sell the same gravel. Quarry A lies at (−20, 0) and quarry B at (20, 0), in km. A tonne costs 10 dollars at A and 16 dollars at B. Trucking costs 0.50 dollars per tonne and kilometre from either quarry, and the trucks can drive straight in every direction.

- (a) On which curve does a tonne cost the same from both quarries? Give its equation. Which side of it buys from B?
- (b) A building site lies at (30, 40). Which quarry is cheaper, and by how much per tonne?
- (c) Quarry B raises its price to 32 dollars. What does the border look like now?

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** With the distances $$d_A$$ and $$d_B$$ to the quarries, the costs are equal when

$$\begin{aligned} &10 + 0.5\,d_A = 16 + 0.5\,d_B \\[4pt] &\text{so}\quad d_A - d_B = 12 \end{aligned}$$

A constant difference of distances: a hyperbola with the quarries as foci. $$2a = 12$$ gives $$a = 6$$. With $$c = 20$$, $$b^2 = 400 - 36 = 364$$ and $$b = 19.08$$.

$$\frac{x^2}{36} - \frac{y^2}{364} = 1$$

Only the right branch is the border, because its points are nearer to B. The customers on B's side of it, around B, buy from B. Far away the border runs along lines with the slopes $$\pm\frac{19.08}{6} = \pm 3.18$$, so the market of B is a wedge that opens away from A.

**(b)** $$d_A = \sqrt{50^2 + 40^2} = 64.03$$ km and $$d_B = \sqrt{10^2 + 40^2} = 41.23$$ km. From A a tonne costs $$10 + 32.02 = 42.02$$ dollars, from B $$16 + 20.62 = 36.62$$ dollars. B is cheaper by 5.40 dollars.

**(c)** Now equal cost needs $$d_A - d_B = \frac{32 - 10}{0.5} = 44$$ km. The quarries are only 40 km apart, and a difference of two distances can never be larger than that. There is no border. Even at B's own gate the gravel of A is cheaper: $$10 + 0.5 \cdot 40 = 30$$ dollars against 32. Quarry B sells nothing anywhere. This is the check of Example 3, and here it has a plain meaning.

**Check.** The vertex of the branch, (6, 0), is 26 km from A and 14 km from B: $$10 + 13 = 23$$ and $$16 + 7 = 23$$ dollars. For (b), the site should lie on B's side: $$\frac{900}{36} - \frac{1600}{364} = 25 - 4.4 = 20.6$$, which is more than 1, so the site lies beyond the branch, around B.

**Answer:** (a) The right branch of $$\frac{x^2}{36} - \frac{y^2}{364} = 1$$, and the side around B buys from B. (b) B, by 5.40 dollars per tonne. (c) No border at all: A is cheaper everywhere.

</details>

The economist Frank Fetter described these borders in 1924 as the law of market areas. With equal trucking costs and unequal prices the border is a hyperbola. With equal prices and unequal trucking costs it is a circle, like the border of the two lifeboats.

### Stretch

**11.** A report gives a curve as $$2x^2 + 5y^2 - 16x + 10y + F = 0$$, but the last number is smudged.

- (a) What can be said about the curve without F, and what cannot be decided?
- (b) For which values of F is it an ellipse, a single point, nothing?
- (c) A second page says that the curve goes through the point (1, −1). Find F and the half axes.

<details class="check" markdown="1">
<summary>Solution</summary>

Complete the squares with F left as a letter:

$$\begin{aligned} & 2\,(x - 4)^2 - 32 + 5\,(y + 1)^2 - 5 + F = 0 \\[4pt] & \text{so}\quad 2\,(x - 4)^2 + 5\,(y + 1)^2 = 37 - F \end{aligned}$$

**(a)** The family is the ellipse family. If the curve exists, its centre is (4, −1), whatever F is, and its long axis runs along x. Its shape is fixed too: the half axes are $$\sqrt{\frac{37 - F}{2}}$$ and $$\sqrt{\frac{37 - F}{5}}$$, and their ratio is $$\sqrt{\frac{5}{2}} = 1.58$$ for every F. What cannot be decided is the size, and whether there is a curve at all.

**(b)** For $$F < 37$$ an ellipse. For $$F = 37$$ the single point (4, −1). For $$F > 37$$ nothing.

**(c)** Put (1, −1) in: $$2 \cdot 9 + 5 \cdot 0 = 18 = 37 - F$$, so $$F = 19$$. Then

$$\frac{(x - 4)^2}{9} + \frac{(y + 1)^2}{3.6} = 1$$

with the half axes 3 and $$\sqrt{3.6} = 1.90$$. The point (1, −1) is the left end of the long axis.

**Check.** The point in the equation as given, with $$F = 19$$: $$2 + 5 - 16 - 10 + 19 = 0$$. The ratio of the half axes: $$\frac{3}{1.90} = 1.58$$.

**Answer:** (a) Centre (4, −1), long axis along x, ratio of the half axes 1.58. The size cannot be decided. (b) Ellipse for $$F < 37$$, point for $$F = 37$$, nothing for $$F > 37$$. (c) $$F = 19$$, half axes 3 and 1.90.

</details>

**12.** The opening problem with letters. A lies at (0, 0) and B at (d, 0). Boat A is k times as fast as boat B, with $$k > 1$$.

- (a) Show that the border of B's zone, the set of the points that are k times as far from A as from B, is a circle. Find its centre and its radius.
- (b) Check your formulas with the opening problem.
- (c) What does the border become for $$k = 1$$?
- (d) Station B gets a new boat that makes 40 km/h. Boat A still makes 50 km/h and the stations are 30 km apart. How far does B's zone reach along the coast now?

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** The condition is $$\sqrt{x^2 + y^2} = k\,\sqrt{(x - d)^2 + y^2}$$. Square and collect:

$$(k^2 - 1)\,x^2 + (k^2 - 1)\,y^2 - 2k^2 d\,x + k^2 d^2 = 0$$

The two squares have the same coefficient: the circle family. Divide by $$k^2 - 1$$, which is allowed because $$k > 1$$, and complete the square in x:

$$\begin{aligned} \left(x - \frac{k^2 d}{k^2 - 1}\right)^2 + y^2 &= \frac{k^4 d^2}{(k^2 - 1)^2} \\[4pt] &\quad {} - \frac{k^2 d^2}{k^2 - 1} \\[4pt] &= \frac{k^2 d^2}{(k^2 - 1)^2} \end{aligned}$$

The right side is positive. So the border is a circle with

$$\text{centre } \left(\frac{k^2 d}{k^2 - 1},\ 0\right) \qquad\text{and radius}\qquad \frac{k\,d}{k^2 - 1}$$

**(b)** With $$k = 2$$ and $$d = 30$$: centre at $$\frac{4 \cdot 30}{3} = 40$$ and radius $$\frac{2 \cdot 30}{3} = 20$$, as in Step 1.

**(c)** For $$k = 1$$ the squares drop out of the collected equation. What is left is $$-2d\,x + d^2 = 0$$, so $$x = \frac{d}{2}$$: the upright line halfway between the stations. With equal boats, "the nearer one" is the right rule. In the formulas of (a), centre and radius grow without bound as k comes down to 1. The circle becomes so large that its near side looks like a straight line.

**(d)** $$k = \frac{50}{40} = 1.25$$, so $$k^2 = 1.5625$$. Centre at $$\frac{1.5625 \cdot 30}{0.5625} = 83.3$$ km and radius $$\frac{1.25 \cdot 30}{0.5625} = 66.7$$ km. The zone reaches from 16.7 km to 150 km along the coast. Before, it reached from 20 km to 60 km.

**Check.** For (d), the near end of the zone, (16.67, 0), is 16.67 km from A and 13.33 km from B, and $$\frac{16.67}{13.33} = 1.25$$. The far end, (150, 0), is 150 km from A and 120 km from B, and $$\frac{150}{120} = 1.25$$.

**Answer:** (a) A circle with the centre $$\left(\frac{k^2 d}{k^2 - 1}, 0\right)$$ and the radius $$\frac{k\,d}{k^2 - 1}$$. (c) The line $$x = \frac{d}{2}$$. (d) From 16.7 km to 150 km.

</details>

**13.** A curve with an xy term is turned against the axes. In one case you can turn it back with nothing new: put $$u = x + y$$ and $$v = x - y$$.

- (a) Show that $$u^2 + v^2 = 2x^2 + 2y^2$$ and $$u^2 - v^2 = 4xy$$.
- (b) Write the curve $$xy = 1$$ in u and v. What is it?
- (c) Write the curve $$x^2 + xy + y^2 = 3$$ in u and v. What is it? Find the four ends of its axes as points (x, y) and their distances from the centre.
- (d) Apply the far-out test of Step 8 to (b), to (c) and to $$x^2 - 2xy + y^2 - x - y = 0$$.

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** $$u^2 = x^2 + 2xy + y^2$$ and $$v^2 = x^2 - 2xy + y^2$$. Add them: $$2x^2 + 2y^2$$. Subtract them: $$4xy$$.

**(b)** $$xy = 1$$ becomes $$u^2 - v^2 = 4$$, or $$\frac{u^2}{4} - \frac{v^2}{4} = 1$$. A hyperbola in u and v. Its vertices are at $$u = \pm 2$$, $$v = 0$$, which are the points (1, 1) and (−1, −1). Its asymptotes $$v = \pm u$$ are the lines $$y = 0$$ and $$x = 0$$: the two axes, as lesson 3.7 found for $$y = \frac{1}{x}$$.

**(c)** With (a), $$x^2 + y^2 = \frac{u^2 + v^2}{2}$$ and $$xy = \frac{u^2 - v^2}{4}$$. So

$$\begin{aligned} & \frac{u^2 + v^2}{2} + \frac{u^2 - v^2}{4} = 3 \\[4pt] & \text{so}\quad 3u^2 + v^2 = 12 \quad\text{and}\quad \frac{u^2}{4} + \frac{v^2}{12} = 1 \end{aligned}$$

An ellipse. Its ends in u and v are $$(\pm 2, 0)$$ and $$(0, \pm\sqrt{12})$$. Go back with $$x = \frac{u + v}{2}$$ and $$y = \frac{u - v}{2}$$:

- $$u = \pm 2$$, $$v = 0$$: the points (1, 1) and (−1, −1), at the distance $$\sqrt{2} = 1.41$$ from the centre.
- $$u = 0$$, $$v = \pm 3.46$$: the points (1.73, −1.73) and (−1.73, 1.73), at the distance $$\sqrt{6} = 2.45$$ from the centre.

The long axis lies along the line $$y = -x$$. The distances are not 2 and 3.46, because u and v do not measure true lengths. The point (1, 1) has $$u = 2$$ but lies only 1.41 from the origin. Every length comes out too large by the factor $$\sqrt{2}$$.

{% include figure.html name="conic-turned" caption="The ellipse of part (c). Its axes lie along the two diagonals, so the new letters u and v untangle it." %}

**(d)** For $$xy = 1$$: $$B^2 - 4AC = 1 - 0 = 1$$, positive, hyperbola. For $$x^2 + xy + y^2 = 3$$: $$1 - 4 = -3$$, negative, ellipse. Both agree with (b) and (c). For the third curve: $$(-2)^2 - 4 \cdot 1 \cdot 1 = 0$$, the parabola family. In u and v it reads $$v^2 = u$$, since $$x^2 - 2xy + y^2 = (x - y)^2$$. A parabola that opens along the diagonal $$y = x$$.

**Check.** The ends in the equation of (c): for (1, 1), $$1 + 1 + 1 = 3$$. For (1.73, −1.73), $$3 - 3 + 3 = 3$$. The distances: $$\sqrt{1.73^2 + 1.73^2} = 2.45$$.

**Answer:** (b) The hyperbola $$\frac{u^2}{4} - \frac{v^2}{4} = 1$$ with the vertices (1, 1) and (−1, −1). (c) An ellipse with the half axes 1.41 along $$y = x$$ and 2.45 along $$y = -x$$. (d) The test gives 1, −3 and 0: hyperbola, ellipse, parabola.

</details>

## In a paper

Andrew Fitzgibbon, Maurizio Pilu and Robert Fisher, "Direct Least Squares Fitting of Ellipses", Department of Artificial Intelligence, University of Edinburgh, 1996. A later version appeared in IEEE Transactions on Pattern Analysis and Machine Intelligence in 1999. The passages are quoted from the version of January 1996.

A camera sees a round thing, a wheel or a pupil or the rim of a cup, as an ellipse. So programs that look at pictures must often find the ellipse that fits best to a cloud of edge points. The methods before this paper fitted a general conic, and with noisy points or with only a piece of the outline, the paper says, "they often yield unbounded fits to hyperbolae". The paper shows how to make the answer an ellipse every time, without a search. Its starting point is the general equation of this lesson:

> Let us represent a general conic by an implicit second order polynomial:
>
> $$\begin{aligned} F(\mathbf{a}; \mathbf{x}) &= \mathbf{a} \cdot \mathbf{x} \\[4pt] &= ax^2 + bxy + cy^2 + dx + ey \\[4pt] &\quad {} + f \\[4pt] &= 0 \end{aligned}$$

The six coefficients are collected in a list $$\mathbf{a} = [a\ b\ c\ d\ e\ f]$$. A fit must choose them, and there is one freedom too many:

> recognizing that any multiple of a solution a represents the same conic, the parameter vector a is constrained in some way.

Then comes the step that the paper is known for:

> The appropriate constraint is well known, namely that the discriminant $$b^2 - 4ac$$ be negative.

A little later:

> in this case we have the freedom to arbitrarily scale the parameters so we may simply incorporate the scaling into the constraint and impose the equality constraint $$4ac - b^2 = 1$$.

**Read it with this lesson.**

- **The letters.** The paper's a, b, c, d, e, f are the A, B, C, D, E, F of Step 8. They are not half axes. Papers on conics use both habits, so look at the equation before you read a letter.
- **"Any multiple represents the same conic."** Multiply an equation by 5 and exactly the same points solve it. So six numbers describe a conic, but only their ratios count.
- **"Unbounded fits to hyperbolae."** Bounded and unbounded are the far-out view of Step 6. An ellipse is closed. A hyperbola runs off, and a program that wanted the outline of a wheel cannot use it.
- **"The discriminant be negative."** This is the far-out test of Step 8, quoted as well known.
- **Why an equation in place of an inequality.** Multiply all six coefficients by k and $$4ac - b^2$$ is multiplied by $$k^2$$. Its sign cannot change. So every ellipse has a multiple with $$4ac - b^2 = 1$$, and no hyperbola and no parabola has one. Demanding the equation lets in the ellipse family and keeps the other two out, and an equation is far easier to work with than an inequality. (The family still holds the single point and the "nothing" of Step 7. The test cannot see them.)

How the best coefficients are then found needs the linear algebra of Stage 12. Everything up to that point is yours now.

<details class="check" markdown="1">
<summary>Work it: put the ellipse of Step 7 into the paper's form and test four of its statements. Then open.</summary>

**Asked.** For the curve $$4x^2 + 9y^2 - 16x + 54y + 61 = 0$$ of Step 7:

- (a) the paper's list of coefficients, and the discriminant,
- (b) the multiple of the list that obeys $$4ac - b^2 = 1$$,
- (c) the value of F at the centre (2, −3), at the end (5, −3) and at the point (6, −3), and whether F deserves the name "distance".

And two side remarks of the paper:

- (d) It says of an older method, which demands $$a + c = 1$$, that it does not force an ellipse, since "the hyperbola $$3x^2 - 2y^2 = 0$$ satisfies the constraint". Check that, and say what this curve really is.
- (e) It reports a trick by Haralick: replace a, b, c by $$p^2$$, $$2pq$$ and $$q^2 + r^2$$, so that the discriminant becomes $$-4p^2r^2$$, "which is guaranteed negative". Check the algebra.

**Plan.** (a) Read the coefficients off. (b) Scale by k and solve for k. (c) Put the points in. (d) and (e) Use Step 7 and plain algebra.

**Work.**

(a) The list is $$[4,\ 0,\ 9,\ -16,\ 54,\ 61]$$. The discriminant is $$0^2 - 4 \cdot 4 \cdot 9 = -144$$. Negative: the ellipse family, as the signs said in Step 6.

(b) For the list times k, $$4ac - b^2 = 144\,k^2$$. It is 1 for $$k = \frac{1}{12}$$. The list becomes

$$\left[\tfrac{1}{3},\ 0,\ \tfrac{3}{4},\ -\tfrac{4}{3},\ \tfrac{9}{2},\ \tfrac{61}{12}\right]$$

and it describes the same ellipse.

(c) With the first list: at (2, −3), $$F = 16 + 81 - 32 - 162 + 61 = -36$$. At (5, −3), $$F = 0$$, because the point is on the curve. At (6, −3), $$F = 144 + 81 - 96 - 162 + 61 = 28$$. With the scaled list the three values are −3, 0 and 2.33. So F is 0 on the curve, negative inside and positive outside, which is useful. But it is not a length. The point (6, −3) lies 1 from the curve and the centre lies 2 from it, and F says 28 and −36, or 2.33 and −3, depending on the multiple. The paper calls F the "algebraic distance" and puts the words in quotation marks, with good reason.

(d) $$a + c = 3 - 2 = 1$$, so the constraint holds, and the discriminant is $$0 - 4 \cdot 3 \cdot (-2) = 24$$, positive: the hyperbola family. But the right side is 0. By Step 7 the curve is a pair of lines, $$y = \pm\sqrt{1.5}\;x = \pm 1.22\,x$$, a hyperbola that has collapsed onto its asymptotes. The paper's point survives all the same: $$3x^2 - 2y^2 = 1$$ is a real hyperbola with the same a and c.

(e) $$b^2 - 4ac = 4p^2q^2 - 4p^2\,(q^2 + r^2) = -4p^2r^2$$. The algebra is right. The result is never positive. It is negative unless p or r is 0, so "guaranteed negative" needs that small print.

**Check.** For (b): $$4 \cdot \frac{1}{3} \cdot \frac{3}{4} - 0 = 1$$. For (c): the scaled values are the first ones divided by 12, and $$\frac{28}{12} = 2.33$$.

**Answer:** (a) $$[4, 0, 9, -16, 54, 61]$$ with the discriminant −144. (b) The list divided by 12. (c) −36, 0 and 28: a sign that tells inside from outside, not a length. (d) The constraint holds, and the curve is a pair of crossing lines. (e) Correct, as long as p and r are not 0.

</details>

## In code

Optional. Nothing later depends on it.

The program does the moves of Step 7 with numbers. It takes the five coefficients of an equation without an xy term, completes the squares, looks at the right side and says what the equation describes.

```python
"""Read a curve A x^2 + C y^2 + D x + E y + F = 0 from its five numbers."""

from math import sqrt


def read(A, C, D, E, F):
    """Complete the square and say what the equation describes."""
    if A == 0 and C == 0:
        return "no square at all: a line, if anything"
    if A == 0 or C == 0:
        return one_square(A, C, D, E, F)
    h, k = -D / (2 * A), -E / (2 * C)
    right = A * h * h + C * k * k - F  # A (x - h)^2 + C (y - k)^2 = right
    centre = f"centre ({h:g}, {k:g})"
    if A * C > 0:
        if right == 0:
            return f"one point, ({h:g}, {k:g})"
        if right / A < 0:
            return "no points at all"
        along_x, along_y = sqrt(right / A), sqrt(right / C)
        if A == C:
            return f"circle, {centre}, radius {along_x:.4g}"
        return (f"ellipse, {centre}, "
                f"half axes {along_x:.4g} (x) and {along_y:.4g} (y)")
    if right == 0:
        slope = sqrt(-A / C)
        return f"two lines through ({h:g}, {k:g}), slopes +-{slope:.4g}"
    if right / A > 0:
        a, b, way = sqrt(right / A), sqrt(-right / C), "left and right"
    else:
        a, b, way = sqrt(right / C), sqrt(-right / A), "up and down"
    return f"hyperbola, {centre}, {way}, a = {a:.4g}, b = {b:.4g}"


def one_square(A, C, D, E, F):
    """Only one variable is squared: a parabola, or lines."""
    if C == 0:  # A x^2 + D x + E y + F = 0
        square, other, name = (A, D), E, "x"
    else:  # C y^2 + E y + D x + F = 0
        square, other, name = (C, E), D, "y"
    if other == 0:
        return f"an equation in {name} alone: lines or nothing"
    m = -square[1] / (2 * square[0])  # the squared variable at the vertex
    n = (square[0] * m * m - F) / other  # the other variable at the vertex
    p = -other / (4 * square[0])
    vertex = (m, n) if name == "x" else (n, m)
    if name == "x":
        way = "up" if p > 0 else "down"
    else:
        way = "right" if p > 0 else "left"
    return (f"parabola, vertex ({vertex[0]:g}, {vertex[1]:g}), "
            f"opens {way}, p = {abs(p):g}")


if __name__ == "__main__":
    curves = [
        ("lifeboats", (1, 1, -80, 0, 1200)),
        ("Step 7", (4, 9, -16, 54, 61)),
        ("constant 97", (4, 9, -16, 54, 97)),
        ("constant 100", (4, 9, -16, 54, 100)),
        ("Example 2", (9, -16, 54, 64, -127)),
        ("up and down", (4, -9, 16, 18, 43)),
        ("two lines", (9, -16, 54, 64, 17)),
        ("parabola", (0, 1, -8, -6, 1)),
        ("no y at all", (1, 0, -6, 0, 5)),
    ]
    for name, numbers in curves:
        print(f"{name:>12}: {read(*numbers)}")
```

```text
   lifeboats: circle, centre (40, 0), radius 20
      Step 7: ellipse, centre (2, -3), half axes 3 (x) and 2 (y)
 constant 97: one point, (2, -3)
constant 100: no points at all
   Example 2: hyperbola, centre (-3, 2), left and right, a = 4, b = 3
 up and down: hyperbola, centre (-2, 1), up and down, a = 2, b = 3
   two lines: two lines through (-3, 2), slopes +-0.75
    parabola: parabola, vertex (-1, 3), opens right, p = 2
 no y at all: an equation in x alone: lines or nothing
```

Every line can be checked against the lesson: the border of the lifeboats, the ellipse of Step 7 and its two spoiled versions, Example 2, a hyperbola that opens up and down, the pair of lines of Step 7, the parabola of problem 4 and the lines of problem 1.

**Task.** Add a function `family(A, B, C)` that applies the far-out test of Step 8 to an equation with an xy term. Try it on the three curves of problem 13, on the ellipse of Step 7 and on the curve $$3x^2 - 2y^2 = 0$$ from the paper.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def family(A, B, C):
    """Family of A x^2 + B xy + C y^2 + ... = 0 by the far-out test."""
    test = B * B - 4 * A * C
    if test < 0:
        return f"{test:g}: no direction to far away, ellipse family"
    if test == 0:
        return f"{test:g}: one direction to far away, parabola family"
    return f"{test:g}: two directions to far away, hyperbola family"


for name, numbers in [("x^2 + xy + y^2 = 3", (1, 1, 1)),
                      ("xy = 1", (0, 1, 0)),
                      ("(x - y)^2 = x + y", (1, -2, 1)),
                      ("Step 7", (4, 0, 9)),
                      ("3x^2 - 2y^2 = 0", (3, 0, -2))]:
    print(f"{name:>18}: {family(*numbers)}")
```

```text
x^2 + xy + y^2 = 3: -3: no direction to far away, ellipse family
            xy = 1: 1: two directions to far away, hyperbola family
 (x - y)^2 = x + y: 0: one direction to far away, parabola family
            Step 7: -144: no direction to far away, ellipse family
   3x^2 - 2y^2 = 0: 24: two directions to far away, hyperbola family
```

The last line shows the limit of the test. It names the family from the squares alone. That the curve is only a pair of lines is decided by the rest of the equation, and `read` finds it.

</details>
