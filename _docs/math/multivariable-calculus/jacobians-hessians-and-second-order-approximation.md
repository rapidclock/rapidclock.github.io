---
title: "Jacobians, Hessians and Second-Order Approximation"
description: "A drawing machine hangs its pen on two strings, and a level line of 40 centimetres comes out with a belly. You put all rates of several results into one table, the Jacobian, read it by rows and by columns, turn it round and multiply two of them, which is the whole chain rule. Then you put all second derivatives of one result into another table, the Hessian, and learn what a function does beyond its slope. With them you see why a bird that stands still in the picture is the one that hits the drone, build a curved roof from straight boards, and explain why faces at the edge of a photo look broad. In the paper, a table with a million million entries is used without ever being written down."
level: Advanced
time: 4 h
math: true
prereqs:
  - /math/multivariable-calculus/chain-rule-in-several-variables/
  - /math/linear-algebra/symmetric-matrices-and-quadratic-forms/
next:
  - /math/multivariable-calculus/implicit-and-inverse-functions/
---

## The problem

An artist draws large pictures on walls and has built a machine for it. Two motors hang at the top of the wall, 125 centimetres apart. Each winds a string in or out. The two strings are tied together, and at the knot hangs the pen. Nothing else is needed: whoever knows the two lengths knows where the pen is.

The first test is a level line of 40 centimetres, 120 centimetres below the motors. It begins 50 centimetres to the right of the left motor and ends at 90. The program calculates the lengths of the strings at both ends:

| | left string | right string |
| --- | --- | --- |
| start | 130.0 cm | 141.5 cm |
| end | 150.0 cm | 125.0 cm |

Then both motors run evenly from the first number to the second. Both ends are exactly right. But the line has a belly. In the middle it hangs more than a centimetre too low.

**What must each motor do for a small step of the pen? What does the pen do if only one motor turns? Where does the belly come from, how large is it, and how does one get rid of it?**

{% include figure.html name="mj-wall" caption="The machine. The motors hang at the upper corners, and the pen hangs at the knot. The arrows at the knot show in which direction each string gets longer fastest." %}

## Building the idea

### Step 1: All rates in one table

Measure x from the left motor to the right and y downwards, in centimetres. By Pythagoras the strings have the lengths

$$a = \sqrt{x^2 + y^2}, \qquad b = \sqrt{(125 - x)^2 + y^2}$$

Two numbers go in, two come out. So there are four partial derivatives. For the left string, ∂a/∂x = x/a and ∂a/∂y = y/a. For the right one, ∂b/∂x = −(125 − x)/b and ∂b/∂y = y/b. Take the end of the line, x = 90 and y = 120, with a = 150 and b = 125, and put the four into a table. *One row for each result, one column for each letter that can move:*

$$J = \begin{pmatrix} \dfrac{\partial a}{\partial x} & \dfrac{\partial a}{\partial y} \\[8pt] \dfrac{\partial b}{\partial x} & \dfrac{\partial b}{\partial y} \end{pmatrix} = \begin{pmatrix} 0.6 & 0.8 \\ -0.28 & 0.96 \end{pmatrix}$$

This is the **Jacobian matrix**, or simply the Jacobian. It has two ways to be read.

*By columns: what does one letter do to all results?* Move the pen one centimetre to the right. That is the first column. The left motor gives out 0.6 centimetres, the right motor takes in 0.28.

*By rows: what does one result care about?* The first row is the gradient of a. It is an arrow of length 1, and it points along the string, away from the motor. In this direction the string gets longer fastest.

For any small step both columns work together, and that is a matrix times an arrow:

$$\begin{pmatrix} da \\ db \end{pmatrix} = J \begin{pmatrix} dx \\ dy \end{pmatrix}$$

*Near one point, every differentiable map is a matrix.* The Jacobian says which.

### Step 2: Backwards

The motors ask the opposite question. If the lengths change by da and db, where does the pen go? Solve the two equations, or use the inverse matrix (lesson 12.7). The determinant is 0.6 · 0.96 + 0.28 · 0.8 = 0.8, and

$$\begin{aligned} J^{-1} &= \frac{1}{0.8}\begin{pmatrix} 0.96 & -0.8 \\ 0.28 & 0.6 \end{pmatrix} \\[4pt] &= \begin{pmatrix} 1.2 & -1 \\ 0.35 & 0.75 \end{pmatrix} \end{aligned}$$

If only the left motor gives out one centimetre, the pen moves 1.2 centimetres to the right and 0.35 down. That is a way of 1.25 centimetres, along a circle around the right motor.

The four entries of this table are the rates ∂x/∂a, ∂x/∂b, ∂y/∂a and ∂y/∂b. So *the Jacobian of the way back is the inverse of the Jacobian*. Notice that ∂x/∂a = 1.2 is not 1 : 0.6. In Example 3 you see why.

What does the determinant say? In lesson 12.8 it was the factor for areas. A tiny square of pen positions becomes a tiny parallelogram of string lengths, with 0.8 times the area. When the determinant is near 0, the way back is in danger. Put the pen 5 centimetres below the line between the motors, in the middle. There the two strings are almost one straight line, the determinant is 0.16, and if each motor gives out one single centimetre, the pen drops by 7. (That is the exact value, from Pythagoras. J⁻¹ says 12.5. So close to the top even one centimetre is no small step any more. Step 4 comes back to this.) *A small mistake of the motors becomes a large mistake of the picture.* So such machines never draw close to the top.

{% include figure.html name="mj-net" caption="Circles around the left motor and around the right one, 10 centimetres of string from one to the next. Further down, the cells are nearly square. Close to the line between the motors they are long and thin." %}

### Step 3: The chain rule is a matrix product

Let the pen move with the velocity (x′, y′). Then the strings run at the speeds J · (x′, y′). Written out, that is a′ = $$a_{x}$$ x′ + $$a_{y}$$ y′, the chain rule of the last lesson.

Now suppose that x and y depend on two other letters, u and v, with their own Jacobian K. Then the Jacobian of the lengths by u and v is

$$\begin{pmatrix} a_u & a_v \\ b_u & b_v \end{pmatrix} = \begin{pmatrix} a_x & a_y \\ b_x & b_y \end{pmatrix} \begin{pmatrix} x_u & x_v \\ y_u & y_v \end{pmatrix}$$

Test one entry: $$a_{u}$$ = $$a_{x}$$ $$x_{u}$$ + $$a_{y}$$ $$y_{u}$$, two roads from u to a. *The Jacobian of one map after another is the product of the two Jacobians*, with the later map on the left. All chain rules of the last lesson are this one line. A velocity is a Jacobian with a single column. A gradient is a Jacobian with a single row.

If you go there and back, the product of both Jacobians must be the identity. This is once more why the way back has the inverse.

And the "walk back" of the last lesson has a second meaning now. For a single result L at the end of many steps, the last Jacobian is a row. Multiply from the left, and there is always a row times a matrix, never a matrix times a matrix. You counted in lesson 12.5 how much that saves.

### Step 4: What the Jacobian leaves out

A matrix is good for a *small* step. How small? Go from (90, 120) to the left by h centimetres. The Jacobian says that the left string gets shorter by 0.6h. Compare this with the truth, √((90 − h)² + 120²) − 150:

| h | truth | by J | error |
| --- | --- | --- | --- |
| 40 | −20.00 | −24.00 | 4.00 |
| 20 | −11.08 | −12.00 | 0.92 |
| 10 | −5.778 | −6.000 | 0.222 |
| 5 | −2.946 | −3.000 | 0.054 |

*Half the step, a quarter of the error.* So what is missing grows with the square of the step. It belongs to the second derivatives.

### Step 5: All second derivatives in one table

One result, for example a, has a gradient with two entries. Each entry depends on x and y again. So there are four second derivatives:

$$H = \begin{pmatrix} f_{xx} & f_{xy} \\ f_{yx} & f_{yy} \end{pmatrix}$$

This is the **Hessian matrix** of f. It is the Jacobian of the gradient. If the second derivatives are continuous, $$f_{xy}$$ = $$f_{yx}$$ (lesson 13.2), and so *the Hessian is symmetric*. For the left string,

$$\begin{aligned} H &= \frac{1}{a^3}\begin{pmatrix} y^2 & -xy \\ -xy & x^2 \end{pmatrix} \\[4pt] &= \frac{1}{150}\begin{pmatrix} 0.64 & -0.48 \\ -0.48 & 0.36 \end{pmatrix} \end{aligned}$$

at (90, 120). And here is the **second-order approximation**. For a step **d** from the point **p**,

$$f(\mathbf p + \mathbf d) \approx f(\mathbf p) + \nabla f \cdot \mathbf d + \tfrac12\,\mathbf d^{\mathsf T} H\,\mathbf d$$

Height, slope, bend. With **d** = (h, k) the last part is ½($$f_{xx}$$ h² + 2$$f_{xy}$$ hk + $$f_{yy}$$ k²), a quadratic form as in lesson 12.14. The mixed derivative counts twice, once for each of its two places in the table.

For the step (−40, 0) the last part is ½ · (0.64/150) · 1,600 = 3.41. So the string gets shorter by 24 − 3.41 = 20.59, and the truth is 20.00. For the other steps:

| h | truth | second order | error |
| --- | --- | --- | --- |
| 40 | −20.00 | −20.59 | 0.59 |
| 20 | −11.076 | −11.147 | 0.071 |
| 10 | −5.7779 | −5.7867 | 0.0087 |

Now half the step brings an eighth of the error. What is still missing grows with the cube.

### Step 6: What the bend looks like

In lesson 13.3 you asked for the *slope* in a direction. Now ask for the *bend* in a direction. For an arrow **u** of length 1 the second derivative along it is **u**ᵀH**u**. Take two directions for the string:

- Along the string, **u** = (0.6, 0.8): H**u** = (0, 0). No bend. Pull the pen straight away from the motor, and the length grows evenly.
- Across it, **u** = (0.8, −0.6): **u**ᵀH**u** = 1/150. The string gets longer by ½ · s²/150 when the pen goes sideways by s.

These two directions are the eigenvectors of H, and 0 and 1/150 are the eigenvalues. So the rule for every string, rope and distance is: **a sideways step s makes the length r greater by about s²/(2r)**. With 10 centimetres sideways at 150 centimetres that is a third of a centimetre. *Sideways costs nearly nothing, as long as it is small.*

{% include figure.html name="mj-side" caption="A step sideways, at a right angle to the string. The arc shows the old length. What sticks out is about s²/(2r)." %}

### Step 7: The belly

Now explain the line. Call its length L. Halfway in time, each motor has given its string the *mean* of the two end lengths. What would be right? By the second-order approximation from the middle of the line, half the line to the left and half to the right,

$$\begin{aligned} \text{mean of the ends} &\approx a_{\text{middle}} + \tfrac12\,a_{xx}\left(\tfrac L2\right)^2 \\[4pt] &= a_{\text{middle}} + \frac{L^2}{8}\,a_{xx} \end{aligned}$$

The slopes to the left and to the right cancel. The bend does not. In the middle, at (70, 120), $$a_{xx}$$ = 120²/138.9³ = 0.00537, and for the right string it is 120²/132.0³ = 0.00626. With L²/8 = 200, the left string is too long by 1.07 centimetres and the right one by 1.25. *Both* are too long, so the pen hangs too low. The inverse Jacobian at this point turns the two numbers into a way for the pen: 0.13 to the left and 1.32 down. That is the belly.

And the cure stands in the formula. The belly grows with L². *Cut the line into n pieces, and calculate the lengths at each cut. Then the belly is smaller by n².* With 4 pieces it is 0.9 millimetres in the worst piece, with 10 pieces 0.14, much thinner than the pen. (That is a little more than 13.2 : 16 and 13.2 : 100, because not all pieces bend equally.) Every machine of this kind does it.

{% include viz.html type="function-plot" family="strings" %}

Double the number of pieces, and watch the largest error. It falls by about four each time. Then draw a long line close to the motors. There a piece bends so strongly that second order is not enough, and it takes a few doublings before the rule of four sets in.

## Where the formula comes from

**The second-order formula.** Walk from **p** in the direction **d** and look only at what you meet: g(t) = f(**p** + t**d**). This is a function of one letter, and you know its approximation from lesson 11.4:

$$g(1) \approx g(0) + g'(0) + \tfrac12\,g''(0)$$

So find the two derivatives. By the chain rule, with **d** = (h, k),

$$g'(t) = h\,f_x + k\,f_y$$

Both rates are taken at the point **p** + t**d**. They depend on t again, over x and over y. Use the chain rule once more on each:

$$\begin{aligned} g''(t) &= h\,(h\,f_{xx} + k\,f_{xy}) \\[2pt] &\quad + k\,(h\,f_{yx} + k\,f_{yy}) \\[4pt] &= h^2f_{xx} + 2hk\,f_{xy} + k^2f_{yy} \end{aligned}$$

At t = 0 that is **d**ᵀH**d**. Put g(1) = f(**p** + **d**), g(0) = f(**p**) and g′(0) = ∇f · **d** in, and the formula is there. With more letters there are more terms and no new thought.

**How good is it?** By lesson 11.7 the error is at most a sixth of the largest third derivative of g on the way. Each third derivative of g contains three factors from **d**. So the error is at most a constant times the *cube* of the length of the step, if the third derivatives of f are bounded near **p**. For the first-order formula it is the square. That is what the two tables have shown.

**The inverse.** Go from the pen to the strings and back. The result is the pen where it was, and the Jacobian of "nothing happens" is the identity. By the chain rule it is also (Jacobian of the way back) · J. So this product is the identity, and the first factor is J⁻¹. *This needs that a way back exists and is differentiable.* When it does is the question of the next lesson.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Jacobian: a row for each result, a column for each letter that moves, and in each place the rate. J times a step must give the change of the results. So move one letter alone: what happens to all results must stand in one column. Hessian: walk along a line, differentiate twice with the chain rule, and see which four numbers appear. Height, slope times step, half of the bend times step times step.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The bird that stands still in the picture

A drone flies over a bay and films straight ahead. The picture works like a pinhole camera: a thing that is X metres to the right, Y metres up and Z metres ahead appears at the place

$$u = \frac XZ, \qquad v = \frac YZ$$

of the picture. Ahead is a gull, at (2, 1, 10). Seen from the drone it moves with the velocity (−1, −0.5, −5) metres per second.

**Asked.** How does the gull move in the picture? Which movements can the camera not see at all? Is there a danger?

**Plan.** Three letters go in, two results come out, so J has two rows and three columns. The velocity in the picture is J times the velocity in space. What the camera cannot see is the null space of J (lesson 12.9).

**Work.** The rates: $$u_{X}$$ = 1/Z, $$u_{Y}$$ = 0, $$u_{Z}$$ = −X/Z². For v: 0, 1/Z, −Y/Z². At (2, 1, 10):

$$J = \begin{pmatrix} 0.1 & 0 & -0.02 \\ 0 & 0.1 & -0.01 \end{pmatrix}$$

Now the velocity:

$$\begin{aligned} u' &= 0.1 \cdot (-1) + (-0.02)\cdot(-5) = 0 \\[4pt] v' &= 0.1 \cdot (-0.5) + (-0.01)\cdot(-5) = 0 \end{aligned}$$

In the picture the gull does not move at all.

The null space: 0.1·X′ = 0.02·Z′ and 0.1·Y′ = 0.01·Z′. So (X′, Y′, Z′) is a multiple of (2, 1, 10). That is the direction of the line from the camera to the gull. Everything that moves on this line, towards the camera or away from it, stays at its place in the picture.

**Close.** The velocity is −0.5 times (2, 1, 10). So the gull comes straight at the camera, and in two seconds it is there. *What stands still in the picture and gets larger is what hits you.* Sailors have the same rule for ships: if the direction to the other ship does not change while it comes nearer, you are on the way to a collision. Compare a gull with the velocity (−1, 0, −5). Then v′ = 0.05. It climbs slowly in the picture, and in two seconds it is at (0, 1, 0), one metre above the drone.

### Example 2: Your move. Tired and in a hurry

A car goes at v = 20 metres per second. The driver needs t = 1 second to react, and then the car brakes with 8 metres per second squared. The way until it stands is

$$s(v, t) = v\,t + \frac{v^2}{16}$$

On another evening the driver is late and tired: 24 metres per second, and 1.5 seconds. Do each part before you open it.

- (a) Find the gradient and the Hessian of s at (20, 1).
- (b) How much longer does the way get by the first-order formula?
- (c) And by the second-order formula? Name what each of the parts means.
- (d) Compare with the exact value. Why does it come out so well?

<details class="check" markdown="1">
<summary>Part (a): the two tables</summary>

$$s_{v}$$ = t + v/8 = 3.5 and $$s_{t}$$ = v = 20.

$$s_{vv}$$ = 1/8, $$s_{vt}$$ = 1, $$s_{tt}$$ = 0. So

$$H = \begin{pmatrix} 0.125 & 1 \\ 1 & 0 \end{pmatrix}$$

</details>

<details class="check" markdown="1">
<summary>Part (b): first order</summary>

**d** = (4, 0.5). ∇s · **d** = 3.5 · 4 + 20 · 0.5 = 14 + 10 = 24 metres more than the 45 metres of the first evening.

</details>

<details class="check" markdown="1">
<summary>Part (c): second order</summary>

½(0.125 · 16 + 2 · 1 · 4 · 0.5 + 0) = ½(2 + 4) = 3 metres. So 27 metres more.

14 metres because the car is faster, 10 because the driver reacts later. 1 metre more because the braking way does not grow evenly with the speed, but faster and faster. And 2 metres because of *both together*: during the extra half second the car also goes 4 metres per second faster.

</details>

<details class="check" markdown="1">
<summary>Part (d): exact</summary>

s(24, 1.5) = 36 + 36 = 72, and 45 + 27 = 72. It fits exactly. The formula for s has only products of two letters. Its second derivatives are the same everywhere, and all third derivatives are 0. *For a function of degree 2 the second-order formula is no approximation.*

**Check.** The interplay alone: 4 metres per second more for 0.5 seconds more, 4 · 0.5 = 2.

</details>

### Example 3: Off the usual path. One metre to the right

A telescopic loader lifts a crate to a balcony. Its arm turns about a joint, and it can be made longer and shorter. With the length r of the arm and its angle θ above the ground, the crate is at

$$x = r\cos\theta, \qquad y = r\sin\theta$$

Now r = 20 metres and θ = 60°. The crate hangs at the right height, but it must go one metre further to the right.

**Asked.** What must the arm do?

**The wrong turn.** "∂x/∂r = cos 60° = 0.5. One metre more of arm gives half a metre to the right. So for one metre to the right I need 1 : 0.5 = 2 metres more of arm."

The driver does it. The crate goes one metre to the right. It also goes up by 2 · sin 60° = 1.73 metres, and knocks against the balcony above.

**What went wrong.** ∂x/∂r says how x changes with r *while θ is held*. The question was how r must change with x *while y is held*. These are two different partial derivatives. They hold different things still, and so they are not each other's reciprocal. The reciprocal rule belongs to functions of one letter, where there is nothing else to hold.

**How to notice.** Whenever you want to turn a partial derivative over, say both sentences in full, with "while … is held". If the held letters differ, you need the whole table. A second test: follow *all* results, not only the one you want.

**The right way.** The Jacobian of (x, y) by (r, θ), at our point:

$$\begin{aligned} J &= \begin{pmatrix} \cos\theta & -r\sin\theta \\ \sin\theta & r\cos\theta \end{pmatrix} \\[4pt] &= \begin{pmatrix} 0.5 & -17.32 \\ 0.866 & 10 \end{pmatrix} \end{aligned}$$

Its determinant is r = 20. The inverse:

$$\begin{aligned} J^{-1} &= \frac{1}{20}\begin{pmatrix} 10 & 17.32 \\ -0.866 & 0.5 \end{pmatrix} \\[4pt] &= \begin{pmatrix} 0.5 & 0.866 \\ -0.0433 & 0.025 \end{pmatrix} \end{aligned}$$

One metre to the right, nothing up: that is the first column. The arm must get *half* a metre longer, and turn down by 0.0433 radians, 2.5 degrees.

{% include figure.html name="mj-loader" caption="The upper end of the arm. Left: two metres more of arm, with the angle held. The crate gets to the right place, and much too high. Right: half a metre more of arm while it turns down." %}

**Close.** Test it: r = 20.5 and θ = 57.52° give x = 11.01 and y = 17.29. The height was 17.32. The 3 centimetres that are missing are the second-order part. And look at the numbers: ∂x/∂r is 0.5 and ∂r/∂x is 0.5 as well. Their product is 0.25, not 1.

## What people get wrong

- **The table on its side.** Somebody writes the results in columns and the letters in rows. *How to notice:* multiply the sizes. J times a step must have as many entries as there are results. If the table is square, the sizes say nothing. Then move one letter alone, and read off what happens to all results: these numbers must stand in one *column*. Some books and many programs do use the other way round on purpose. So look for a sentence such as "denominator layout" before you copy a formula.
- **Turning one entry over.** ∂r/∂x is not 1 divided by ∂x/∂r. *How to notice:* name what is held on each side. Turn over the whole table, never a single entry.
- **Forgetting the ½, or counting the mixed derivative once.** *How to notice:* test the formula on f = xy with the step (h, k). The second-order part must be hk. With one mistake it is hk/2 or 2hk.
- **The product in the wrong order.** *How to notice:* the first map stands on the right, next to the step it works on. If both tables are square, the sizes do not warn you.
- **A Jacobian from another place.** It belongs to one point. *How to notice:* after a large step, calculate it again. The table in Step 4 shows how fast it gets old.
- **Trusting the second order far away.** It is better than the first *near* the point. Far away it can be worse. *How to notice:* halve the step. If the error falls by much less than eight, you are outside the region in which the formula is good. (If it falls by more, so much the better. In Problem 3 (b) it is 16, because there are no terms of degree 3.)

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Write down the Jacobian. How many rows and columns does it have?

- (a) (x²y, x + y³) at (2, 1)
- (b) (xyz, x + y + z) at (1, 2, 3)
- (c) the path (t², t³, 2t) at t = 1
- (d) the single function x² − 3y at (5, 1)
- (e) the machine **x** → A**x** with a fixed table A

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Rows (2xy, x²) = (4, 4) and (1, 3y²) = (1, 3). Two by two.

(b) Rows (yz, xz, xy) = (6, 3, 2) and (1, 1, 1). Two rows, three columns.

(c) One letter, three results: one column with 2, 3, 2.

(d) One result, two letters: one row (10, −3). It is the gradient, lying down.

(e) A itself, at every point. A linear machine is its own best linear approximation.

**Check.** For (a), the step (0.01, 0): x²y goes from 4 to 4.0401, and x + y³ from 3 to 3.01. The first column says 0.04 and 0.01. ✓

**Answer:** (a) (4, 4), (1, 3). (b) (6, 3, 2), (1, 1, 1). (c) A column 2, 3, 2. (d) The row (10, −3). (e) A.

</details>

**2.** Find the Hessian.

- (a) x³ + xy² at (1, 2)
- (b) $$e^{xy}$$ at (0, 0)
- (c) x² − 4xy + 5y²
- (d) x²y + z² at (1, 2, 3)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$f_{xx}$$ = 6x = 6, $$f_{xy}$$ = 2y = 4, $$f_{yy}$$ = 2x = 2. Rows (6, 4) and (4, 2).

(b) $$f_{x}$$ = y$$e^{xy}$$, so $$f_{xx}$$ = y²$$e^{xy}$$ = 0, and $$f_{xy}$$ = (1 + xy)$$e^{xy}$$ = 1. $$f_{yy}$$ = 0. Rows (0, 1) and (1, 0).

(c) Rows (2, −4) and (−4, 10), everywhere.

(d) Three letters: $$f_{xx}$$ = 2y = 4, $$f_{xy}$$ = 2x = 2, $$f_{zz}$$ = 2, and the others are 0. Rows (4, 2, 0), (2, 0, 0), (0, 0, 2).

**Check.** (c): ½ · **d**ᵀH**d** must give the form back: ½(2h² − 8hk + 10k²) = h² − 4hk + 5k². ✓

**Answer:** (a) (6, 4), (4, 2). (b) (0, 1), (1, 0). (c) (2, −4), (−4, 10). (d) (4, 2, 0), (2, 0, 0), (0, 0, 2).

</details>

**3.** Find the second-order approximation near (0, 0). Then test it at (0.1, 0.2).

- (a) √(1 + x + y)
- (b) cos x · cos y
- (c) 1/((1 − x)(1 − y))

<details class="check" markdown="1">
<summary>Solution</summary>

You can calculate all six derivatives. It is quicker to use the series of lesson 11.5 and to keep everything up to degree 2.

(a) With s = x + y: 1 + ½s − ⅛s² = 1 + ½(x + y) − ⅛(x + y)². At s = 0.3: 1 + 0.15 − 0.01125 = 1.13875. The truth is √1.3 = 1.14018.

(b) (1 − ½x²)(1 − ½y²) ≈ 1 − ½(x² + y²). At our point 0.975. The truth is 0.97517.

(c) (1 + x + x²)(1 + y + y²) ≈ 1 + x + y + x² + xy + y². At our point 1 + 0.3 + 0.01 + 0.02 + 0.04 = 1.37. The truth is 1/0.72 = 1.3889.

**Check.** In (c) the Hessian must be (2, 1), (1, 2), since ½(2x² + 2xy + 2y²) = x² + xy + y². And $$f_{xy}$$ = 1/((1 − x)²(1 − y)²) is 1 at the origin. ✓

**Answer:** (a) 1 + ½(x + y) − ⅛(x + y)². (b) 1 − ½(x² + y²). (c) 1 + x + y + x² + xy + y².

</details>

**4.** First (u, v) → (x, y) = (u + v, uv), then (x, y) → (p, q) = (x², xy). Take u = 1 and v = 2.

- (a) Find both Jacobians at the right points, and multiply them in the right order.
- (b) Write p and q directly with u and v, and check.
- (c) What do the determinants do?
- (d) What comes out in the wrong order?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At (u, v) = (1, 2) the first has the rows (1, 1) and (v, u) = (2, 1). It leads to x = 3 and y = 2. There the second has the rows (2x, 0) = (6, 0) and (y, x) = (2, 3). Second times first:

$$\begin{pmatrix} 6 & 0 \\ 2 & 3 \end{pmatrix}\begin{pmatrix} 1 & 1 \\ 2 & 1 \end{pmatrix} = \begin{pmatrix} 6 & 6 \\ 8 & 5 \end{pmatrix}$$

(b) p = (u + v)², so $$p_{u}$$ = $$p_{v}$$ = 2 · 3 = 6. q = u²v + uv², so $$q_{u}$$ = 2uv + v² = 8 and $$q_{v}$$ = u² + 2uv = 5. ✓

(c) 18 · (−1) = −18, and 6 · 5 − 6 · 8 = −18. They multiply.

(d) Rows (8, 3) and (14, 3). It is wrong, although all sizes fit.

**Check.** The determinant of the wrong product is 24 − 42 = −18 too. So the determinant does not show the mistake.

**Answer:** (a) (6, 6), (8, 5). (b) The same. (c) They multiply: −18. (d) (8, 3), (14, 3), wrong.

</details>

**5.** True or false?

- (a) A map from three letters to two results has a Jacobian with three rows.
- (b) Every two by two Jacobian is symmetric.
- (c) If the first-order formula is wrong by 0.01 for a small step, it is wrong by about 0.005 for half the step.
- (d) If the Hessian of f is 0 everywhere, f is a plane.
- (e) If the determinant of a Jacobian is 0 at a point, then some small step from there changes the results by nothing, to first order.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) False. A row for each result: two rows, three columns.

(b) False. The pen has 0.8 and −0.28. What is always symmetric is the Jacobian of a *gradient*, if the second derivatives are continuous. The two lengths of the strings are not the gradient of anything.

(c) False. About 0.0025, a quarter.

(d) True. Then $$f_{x}$$ and $$f_{y}$$ do not change along any line, so they are constants, and f = c + ax + by.

(e) True. Then J has a null space with more than the arrow 0 in it (lesson 12.9).

**Check.** (e): (x, y) → (x², y) at x = 0. A step to the side changes x² only to second order. ✓

**Answer:** (a) False. (b) False. (c) False. (d) True. (e) True.

</details>

### In the wild

**6.** A hut has a kitchen and a bedroom, each with an oven that has a dial. On a cold day the guests try it out. The dial in the kitchen one notch up: after an hour it is 0.9 degrees warmer in the kitchen and 0.2 in the bedroom. The dial in the bedroom one notch up: 0.3 degrees in the kitchen, 0.4 in the bedroom.

- (a) Write the Jacobian. What did each experiment measure, a row or a column?
- (b) The kitchen should be one degree warmer and the bedroom should stay as it is. What must be done with the dials?
- (c) The door between the rooms is closed. Which entries change most, and in which direction?
- (d) Someone wants to make the kitchen 15 degrees warmer in this way. What do you say?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Rows: kitchen (0.9, 0.3), bedroom (0.2, 0.4). Each experiment moved one letter and looked at all results. So it measured a *column*.

(b) The determinant is 0.36 − 0.06 = 0.30. The first column of the inverse is (0.4, −0.2) : 0.3 = (1.33, −0.67). Turn the kitchen up by one notch and a third, and the bedroom *down* by two thirds of a notch.

(c) The two that lead across, 0.3 and 0.2, go towards 0. Each oven keeps its warmth in its own room, so 0.9 and 0.4 grow. In the limit each dial has its own room, and the table is diagonal.

(d) That would be 20 notches up and 10 down. The Jacobian was measured with one notch. No oven goes on like that, and a dial ends at 0.

**Check.** (b): kitchen 0.9 · 1.33 − 0.3 · 0.67 = 1.00, bedroom 0.2 · 1.33 − 0.4 · 0.67 = 0.00. ✓

**Answer:** (a) (0.9, 0.3), (0.2, 0.4), columns. (b) +1.33 and −0.67. (c) 0.3 and 0.2 go to 0. (d) Much too far for a first-order formula.

</details>

**7.** *Broad faces.* In a group photo the people at the edge look strangely broad. A simple lens draws a point that is seen at the angle α from the middle at the distance r = tan α from the centre of the picture.

- (a) A small face at the angle α is a little disc on the sphere around the camera. Radially, outwards from the centre, it is stretched by dr/dα. Find this factor.
- (b) Around the centre, a circle of the angle α has the length 2π sin α on the sphere and 2π tan α in the picture. Find this factor.
- (c) Write the Jacobian from (radial, around) on the sphere to (radial, around) in the picture. How many times as long as wide is a round face at 25°, and at 45°?
- (d) By which factor is its area larger than in the middle?
- (e) Where should you stand in the group?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 1/cos²α.

(b) tan α / sin α = 1/cos α.

(c) The two directions do not mix, so J is diagonal with 1/cos²α and 1/cos α. The ratio is 1/cos α. At 25° it is 1.10, at 45° it is 1.41. The faces are drawn out *away from the middle*. At the left and right edge that is broad, in the corners it is slanted.

(d) The determinant 1/cos³α: 1.34 at 25° and 2.83 at 45°.

(e) In the middle. Or ask for the photo to be taken from further away, so that all angles are small.

**Check.** At α = 0 both factors are 1. ✓

**Answer:** (a) 1/cos²α. (b) 1/cos α. (c) 1.10 and 1.41 times. (d) 1/cos³α: 1.34 and 2.83. (e) In the middle, or further away.

</details>

**8.** An open-air pool counts its guests g and what each spends, s. On ten sunny days there are 120 guests a day, and each spends 9 euros. On ten cloudy days there are 80, and each spends 7.

- (a) What are the mean of g and the mean of s? Multiply them.
- (b) What are the mean takings a day?
- (c) Explain the difference with the second-order formula for f = g · s, around the means.
- (d) Another pool gives a discount on the busy days: 120 guests with 7 euros and 80 with 9. What are the mean takings now?
- (e) A colleague says: "The mean of the products is the product of the means." When is that right for f = g · s?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 100 and 8. The product is 800.

(b) (120 · 9 + 80 · 7)/2 = (1,080 + 560)/2 = 820.

(c) The deviations are (20, 1) and (−20, −1). The first-order parts cancel in the mean. The Hessian has only the mixed entry 1, so the second-order part is dg · ds = 20 · 1 on both kinds of days. Its mean is 20. That is the difference, exactly, because f has degree 2.

(d) Now dg · ds = −20 on all days: 780. Check: (840 + 720)/2 = 780. ✓

(e) When the mean of dg · ds is 0, that is, when more guests do not go together with more or with less spending.

**Check.** For f = x² the same thought gives: the mean of the squares is larger than the square of the mean, by the mean of the squared deviations.

**Answer:** (a) 100, 8, 800. (b) 820. (c) The mixed derivative times the mean of dg · ds. (d) 780. (e) When the mean of dg · ds is 0.

</details>

**9.** *A curved roof from straight boards.* The roof of a pavilion stands over a square floor of 12 by 12 metres, with the origin in the middle. Its height above the lowest beam is z = 3 + xy/12.

- (a) How high are the four corners?
- (b) Find the Hessian. How strong is the bend in the direction (1, 1)/√2, and in the direction (1, −1)/√2? What does it mean that the signs differ?
- (c) In which directions is the bend 0?
- (d) Show that a straight board can lie on this roof along its whole length. How many boards go through one point?
- (e) It rains. In which direction does the water run at the point (3, 6)?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At (6, 6) and (−6, −6): 3 + 3 = 6 metres. At (6, −6) and (−6, 6): 0.

(b) Rows (0, 1/12) and (1/12, 0). For **u** = (1, 1)/√2 the bend is 2 · ½ · 1/12 = 1/12 per metre. For (1, −1)/√2 it is −1/12. Along one diagonal the roof is a valley, along the other an arch. It is a saddle.

(c) **u**ᵀH**u** = 2u₁u₂/12. It is 0 for u₁ = 0 or u₂ = 0, along the two axes.

(d) Hold y still. Then z = 3 + (y/12) · x is a *straight line* in x, exactly and not only to second order. The same with x held. So through each point go two boards, one in each direction. There is no third one: by (c) the roof bends in every other direction, and a straight board does not bend. Such roofs are built with straight timber or straight steel and look like a sail in the wind.

(e) Downhill, along −∇z = −(y/12, x/12) = −(0.5, 0.25). It runs towards the side of smaller x, twice as fast as towards smaller y.

{% include figure.html name="mj-roof" caption="The roof. Every line drawn on it is straight, and still the roof is curved: a valley along one diagonal, an arch along the other." %}

**Check.** (b): along x = y = t/√2 the height is 3 + t²/24, with the second derivative 1/12. ✓

**Answer:** (a) 6, 0, 6, 0. (b) 1/12 and −1/12, a saddle. (c) Along the axes. (d) z is linear in x and in y; two. (e) Along (−2, −1).

</details>

**10.** *Better than your neighbours?* At a weather station it is 14.0 degrees. One kilometre to the east, north, west and south there are 15.2, 14.4, 13.4 and 14.2 degrees.

- (a) Use the second-order formula for the four neighbours at the distance h. Show that *mean of the four − centre* ≈ (h²/4)($$f_{xx}$$ + $$f_{yy}$$).
- (b) How large is $$f_{xx}$$ + $$f_{yy}$$ here?
- (c) Can you find $$f_{xx}$$ and $$f_{yy}$$ one by one? And $$f_{xy}$$?
- (d) Someone else turns the cross of the four neighbours by 45°. Would their mean tell something different? (Use the trace, lesson 12.10.)
- (e) In lesson 13.2 the temperature in the ground changed by the rule: rate = constant · second derivative. In two directions it is constant · ($$f_{xx}$$ + $$f_{yy}$$). Say in words what this rule does.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) East and west: $$f \pm h f_x + \tfrac12h^2f_{xx}$$. North and south: $$f \pm h f_y + \tfrac12h^2f_{yy}$$. In the sum the slopes cancel: $$4f + h^2f_{xx} + h^2f_{yy}$$. Divide by 4, and subtract f.

(b) The mean is 57.2 : 4 = 14.3. So 0.3 = (1/4)($$f_{xx}$$ + $$f_{yy}$$), and the sum is 1.2 degrees per square kilometre.

(c) East, centre, west: 15.2 − 28 + 13.4 = 0.6 = $$f_{xx}$$. North, centre, south: 14.4 − 28 + 14.2 = 0.6 = $$f_{yy}$$. For $$f_{xy}$$ one needs the four corners between them, as in lesson 13.2.

(d) No, not to this order. The sum $$f_{xx}$$ + $$f_{yy}$$ is the trace of H, and the trace stays the same when the axes turn.

(e) A place that is colder than the mean of its neighbours gets warmer, and one that is warmer gets colder. Everything goes towards the mean of its surroundings.

**Check.** For f = x² + y² the four neighbours of the origin have h² each, so the mean is h². And (h²/4) · (2 + 2) = h². ✓

**Answer:** (a) The slopes cancel. (b) 1.2 per km². (c) 0.6 and 0.6; not $$f_{xy}$$. (d) No. (e) Each place moves towards the mean of its neighbours.

</details>

### Stretch

**11.** Many programs fit a model by making a sum of squares small: E = ½(r₁² + r₂² + …), where each deviation r depends on the unknown letters. Let J be the Jacobian of the deviations.

- (a) Show that ∇E = Jᵀ**r**.
- (b) Show that the Hessian of E is JᵀJ + r₁H₁ + r₂H₂ + …, where H₁ is the Hessian of r₁, and so on.
- (c) The Gauss-Newton method leaves out all terms after JᵀJ. When is that harmless?
- (d) What does one gain? (Think of **d**ᵀJᵀJ**d**.)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) By the chain rule, the derivative of ½r₁² by a letter w is r₁ · ∂r₁/∂w. Sum over all deviations: that is a column of J times **r**. So the column of all derivatives is Jᵀ**r**.

(b) Differentiate r₁ · ∂r₁/∂w once more by a letter z. The product rule gives ∂r₁/∂z · ∂r₁/∂w, which are the entries of JᵀJ after summing, and r₁ · ∂²r₁/∂z∂w.

(c) When the deviations are small near the solution, or when the r are nearly linear in the letters. For a straight-line fit all H₁, H₂, … are 0, and nothing is left out.

(d) Second derivatives need not be calculated at all. And **d**ᵀJᵀJ**d** is the square of the length of J**d**, so it is never negative. The approximate Hessian is always a bowl or a gutter, never a saddle.

**Check.** One letter, r = w² − 4: E = ½(w² − 4)², E″ = 6w² − 8. The formula: (2w)² + (w² − 4) · 2 = 6w² − 8. ✓ At w = 2 the second part is 0.

**Answer:** (a) and (b) By chain and product rule. (c) For small deviations or nearly linear ones. (d) No second derivatives, and never a saddle.

</details>

**12.** *Newton's method for two equations.* Look for a point with x² + y² = 5 and xy = 2.

- (a) Write F = (x² + y² − 5, xy − 2). Replace F near a point by its first-order formula, set that to 0, and find the rule for the next point.
- (b) Do one step from (2.1, 1.1).
- (c) Which exact solution is near? How many correct digits did the step bring?
- (d) From which starting points does the step fail? What do the two curves look like there?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) F(**p**) + J**d** = 0, so **d** = −J⁻¹F(**p**). In one dimension this is −f/f′, the rule of lesson 9.16.

(b) F = (4.41 + 1.21 − 5, 2.31 − 2) = (0.62, 0.31). J has the rows (2x, 2y) = (4.2, 2.2) and (y, x) = (1.1, 2.1), with the determinant 8.82 − 2.42 = 6.40.

$$\begin{aligned} \mathbf d &= -\frac{1}{6.4}\begin{pmatrix} 2.1 & -2.2 \\ -1.1 & 4.2 \end{pmatrix}\begin{pmatrix} 0.62 \\ 0.31 \end{pmatrix} \\[4pt] &= -\begin{pmatrix} 0.0969 \\ 0.0969 \end{pmatrix} \end{aligned}$$

The next point is (2.0031, 1.0031).

(c) (2, 1). The error was 0.1 and is now 0.003. The next step would bring it to a few millionths.

(d) Where the determinant 2x² − 2y² is 0, for x = y and x = −y. There the circle and the hyperbola that go through the point have the same direction. Both equations then speak about the same direction only, and nothing says how far to go along the curves.

**Check.** Add and subtract the equations: (x + y)² = 9 and (x − y)² = 1. So x + y = 3, x − y = 1 is one of the solutions: (2, 1). ✓

**Answer:** (a) **d** = −J⁻¹F. (b) (2.0031, 1.0031). (c) (2, 1); from 0.1 to 0.003. (d) On the lines x = y and x = −y, where the curves touch or run side by side.

</details>

**13.** In lesson 7.11 the function z² was a map of the plane: z = x + iy goes to (x² − y²) + 2xy·i.

- (a) Write its Jacobian. What does this table do to a small arrow?
- (b) Compare with the number 2z.
- (c) Do the same for the mirror z → x − iy. Why is there no complex number that does the job of its Jacobian?
- (d) Let a map have the results p(x, y) and q(x, y). Which two equations must the partial derivatives satisfy, so that the Jacobian is a turn with a stretch?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Rows (2x, −2y) and (2y, 2x). This is the table of a turn with a stretch (lesson 12.4): the columns have the same length 2√(x² + y²), stand at a right angle, and nothing is mirrored.

(b) Multiplying by 2z = 2x + 2y·i does exactly this to every arrow. So the derivative 2z and the table J are two ways of writing the same thing.

(c) Rows (1, 0) and (0, −1). Its determinant is −1, it mirrors. Multiplying by a complex number turns and stretches and never mirrors.

(d) The table must have the form (a, −b), (b, a). So $$p_{x}$$ = $$q_{y}$$ and $$p_{y}$$ = −$$q_{x}$$.

**Check.** For z²: $$p_{x}$$ = 2x = $$q_{y}$$, and $$p_{y}$$ = −2y = −$$q_{x}$$. ✓ For the mirror $$p_{x}$$ = 1 and $$q_{y}$$ = −1. ✗

**Answer:** (a) (2x, −2y), (2y, 2x): it turns and stretches. (b) The same as multiplying by 2z. (c) It mirrors. (d) $$p_{x}$$ = $$q_{y}$$ and $$p_{y}$$ = −$$q_{x}$$. (You meet these two again in Stage 18.)

</details>

## In a paper

Barak A. Pearlmutter, "Fast Exact Multiplication by the Hessian", Neural Computation 6 (1994), pages 147 to 160.

Two letters give a Hessian with four entries. A neural network has n weights, and its error E depends on all of them. With a million weights the gradient has a million entries. At 4 bytes each that is 4 megabytes. The Hessian has a million million entries, 4 terabytes. The paper begins there:

> Just storing the Hessian **H** (the matrix of second derivatives $$\partial^2E/\partial w_i\partial w_j$$ of the error E with respect to each pair of weights) of a large neural network is difficult. Since a common use of a large matrix like **H** is to compute its product with various vectors, we derive a technique that directly calculates **Hv**, where **v** is an arbitrary vector.

**The idea.** The gradient is a map: weights go in, just as many numbers come out. Its Jacobian is H. And a Jacobian times an arrow has a simple meaning. It says how the results change when you walk in the direction of the arrow. So

$$H\mathbf v \approx \frac{\nabla E(\mathbf w + r\,\mathbf v) - \nabla E(\mathbf w)}{r}$$

for a small number r. Calculate the gradient twice, subtract, divide. H itself appears nowhere.

**The trouble.** A small r is needed, because the formula is only of first order. But a computer keeps a limited number of digits:

> But as r becomes small, large numbers are added to tiny ones in **w** + r**v**, causing a loss of precision of **v**.

And then two nearly equal gradients are subtracted, and most of their digits cancel.

**The cure.** Do not take small steps. Take the *derivative* by r at r = 0, by rules. The author writes this operation as $$\mathcal R$$. It is the slope in the direction **v** of lesson 13.3, without dividing by the length of **v**. It obeys the rules for sums and products and the chain rule, and for the weights themselves

$$\mathcal R\{\mathbf w\} = \mathbf v$$

So take the program that calculates the gradient, and apply the rules to each of its lines.

**Count along.** The smallest network with two layers has two weights, the input 1 and the output y = w₁w₂. The output should be 3, so E = ½(w₁w₂ − 3)². We stand at **w** = (2, 1) and want H times **v** = (1, −1).

| line | value | its rate by the rules | rate |
| --- | --- | --- | --- |
| y = w₁w₂ | 2 | v₁w₂ + w₁v₂ | −1 |
| e = y − 3 | −1 | the rate of y | −1 |
| E₁ = e · w₂ | −1 | −1 · 1 + (−1)(−1) | 0 |
| E₂ = e · w₁ | −2 | −1 · 2 + (−1) · 1 | −3 |

The second column is the gradient, (−1, −2). The last one is H**v** = (0, −3). Now the long way: E₁₁ = w₂² = 1, E₂₂ = w₁² = 4, and E₁₂ = 2w₁w₂ − 3 = 1. So

$$H\mathbf v = \begin{pmatrix} 1 & 1 \\ 1 & 4 \end{pmatrix}\begin{pmatrix} 1 \\ -1 \end{pmatrix} = \begin{pmatrix} 0 \\ -3 \end{pmatrix}$$

And the approximation, on a calculator that keeps six digits:

| r | (gradient there − gradient here) : r |
| --- | --- |
| 0.1 | (0.01, −3.31) |
| 0.001 | (0.001, −3.00) |
| 0.000001 | (1, 0) |

With r = 0.1 the step is too large. With a millionth, 2.000001 is rounded to 2.00000. The step is lost before the calculation starts, and the result is nonsense.

{% include figure.html name="mj-digits" caption="The error of the approximation against the step r, on a machine with about sixteen digits. Both axes go in powers of ten. To the right the step is too large, to the left the digits run out." %}

**Work it.** (a) Use the table to find H times (0, 1). Which part of H is that? (b) From **w** = (2, 1), walk in the direction **v** = (1, 1). The slope along the way is about **v** · ∇E + µ **v**ᵀH**v** after the step µ**v**. For which µ is it 0? Where do you arrive, and how large is E there? (c) Multiply (1, 1) by H three times. What do you learn from the ratios? (d) How many numbers does your computer have to keep for (c), with a million weights?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The rate of y is w₁ · 1 = 2, and so is the rate of e. E₁: 2 · 1 + (−1) · 1 = 1. E₂: 2 · 2 + (−1) · 0 = 4. The result (1, 4) is the second column of H.

(b) **v** · ∇E = −3. H**v** = (2, 5), so **v**ᵀH**v** = 7. −3 + 7µ = 0 gives µ = 0.43. We arrive at (2.43, 1.43), where y = 3.47. E has fallen from 0.5 to 0.11. It would be 0 at y = 3. We went a bit too far, since E is not of degree 2.

(c) (2, 5), then (7, 22), then (29, 95). The second entries grow by the factors 5, 4.4 and 4.32. They approach the largest eigenvalue, (5 + √13)/2 = 4.303. That is the power iteration of lesson 12.12, and the table H was never needed.

(d) A few times a million: the weights, the arrow, the gradient and the rates. Not a million million.

</details>

**What came out.** The author lists what one can do with this: find the largest eigenvalues, choose the length of a step, solve equations with H. In all of these the matrix is only a machine that takes an arrow and gives an arrow. Today the programs for neural networks have this product as a ready function. In lesson 13.9 the largest eigenvalue decides how far gradient descent may step, and it is measured in just this way.

**Read closely.** The abstract says that the result "takes about as much computation, and is about as local, as a gradient evaluation". Count our example. The gradient needs 3 multiplications. The rates need 2 for each product, so 6 more. "About as much" means *up to a fixed factor*, two or three, however large n is. A footnote adds that the time also grows with the number p of examples, when the error is a sum over examples. And "exact" means: no step r. The usual rounding of the computer is still there.

**Four things for a reader.**

- When a paper contains a gigantic matrix, ask whether anybody needs its entries, or only its products with arrows.
- A difference divided by a small step has two enemies. A large step bends, a small step drowns in rounding.
- "Costs about the same" hides a factor. Count one small case.
- The Hessian is the Jacobian of the gradient. Many formulas that look new are this sentence.

## In code

Optional. Nothing later depends on it.

A number that carries its rate with it is called a dual number. The program teaches it the rules for sums, products and roots. Then any formula calculates its own Jacobian, one column in each run.

```python
import math


class Dual:
    """A number and its rate: how fast it changes along a chosen direction."""

    def __init__(self, value, rate=0.0):
        self.value, self.rate = value, rate

    def __add__(self, other):
        other = dual(other)
        return Dual(self.value + other.value, self.rate + other.rate)

    def __sub__(self, other):
        return self + dual(other) * -1.0

    def __mul__(self, other):
        other = dual(other)
        rate = self.rate * other.value + self.value * other.rate
        return Dual(self.value * other.value, rate)


def dual(x):
    return x if isinstance(x, Dual) else Dual(x)


def root(x):
    r = math.sqrt(x.value)
    return Dual(r, x.rate / (2 * r))


def push(f, point, direction):
    """The Jacobian of f at the point, times the direction, in one run."""
    results = f(*[Dual(p, d) for p, d in zip(point, direction)])
    return [r.rate for r in results]


def jacobian(f, point):
    """One run for each letter gives one column; then turn the table."""
    n = len(point)
    columns = [push(f, point, [float(i == j) for j in range(n)])
               for i in range(n)]
    return [list(row) for row in zip(*columns)]


def strings(x, y):
    """The two lengths of the drawing machine, motors 125 cm apart."""
    return [root(x * x + y * y), root((x - 125.0) * (x - 125.0) + y * y)]


def gradient(w1, w2):
    """The gradient of E = (w1 w2 - 3)^2 / 2, as in the paper section."""
    e = w1 * w2 - 3.0
    return [e * w2, e * w1]


if __name__ == "__main__":
    print("the drawing machine at (90, 120):")
    for row in jacobian(strings, (90.0, 120.0)):
        print("  " + " ".join(f"{v:8.4f}" for v in row))
    print("H times (1, -1):", push(gradient, (2.0, 1.0), (1.0, -1.0)))
    print("the whole H    :", jacobian(gradient, (2.0, 1.0)))
```

It prints:

```text
the drawing machine at (90, 120):
    0.6000   0.8000
   -0.2800   0.9600
H times (1, -1): [0.0, -3.0]
the whole H    : [[1.0, 1.0], [1.0, 4.0]]
```

The first table is the one from Step 1. The function `gradient` was written to give a gradient. Fed with dual numbers, it gives H times an arrow, and nobody had to write a formula for H.

**Your turn.** (a) The motors have given the strings the lengths 140 and 133.25486. Find the pen with Newton's method for two equations, as in Problem 12, starting from (90, 120). (b) Find the largest eigenvalue of H at (2, 1), and use `push` only.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def find_pen(a, b, x, y, rounds):
    """Newton's method: which place of the pen has the lengths a and b?"""
    for k in range(rounds):
        now = [r.value for r in strings(Dual(x), Dual(y))]
        (p, q), (r, s) = jacobian(strings, (x, y))
        da, db, det = a - now[0], b - now[1], p * s - q * r
        x += (s * da - q * db) / det
        y += (p * db - r * da) / det
        print(f"round {k + 1}: x = {x:.6f}, y = {y:.6f}")


find_pen(140.0, 133.25486, 90.0, 120.0, 4)

v = [1.0, 0.0]
for _ in range(12):
    w = push(gradient, (2.0, 1.0), v)
    size = math.hypot(*w)
    v = [c / size for c in w]
print(f"largest eigenvalue {size:.6f}, exact {(5 + 13 ** 0.5) / 2:.6f}")
```

It prints:

```text
round 1: x = 69.745140, y = 122.691145
round 2: x = 69.874274, y = 121.318633
round 3: x = 69.872569, y = 121.317040
round 4: x = 69.872569, y = 121.317040
largest eigenvalue 4.302776, exact 4.302776
```

The pen hangs 121.32 centimetres below the motors instead of 120, so 1.32 too low. That is the belly from the beginning, and this time without a formula for the way back.

</details>
