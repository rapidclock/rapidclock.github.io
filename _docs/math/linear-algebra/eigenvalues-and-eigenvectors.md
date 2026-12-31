---
title: "Eigenvalues and Eigenvectors"
description: "A T-shirt comes crooked out of the wash, and still there are two directions in which nothing got crooked. You learn to find such directions for any small matrix by hand, and to read from them what a machine really does: which chalk breaks in a spiral, why a wheel shakes its bearing, at which moment a loudspeaker begins to howl. You also learn what these numbers do not tell you, before you call off an alarm. In the paper one single number of a network decides whether a virus dies out."
level: Advanced
time: 4 h
math: true
prereqs:
  - /math/linear-algebra/change-of-basis/
  - /math/linear-algebra/determinants/
  - /math/linear-algebra/subspaces-basis-dimension-and-rank/
next:
  - /math/linear-algebra/diagonalisation-and-matrix-powers/
---

## The problem

You have bought a cheap T-shirt. After the first hot wash it hangs crooked. The seam that used to run down the side now runs to the front. This happens because the yarn was twisted when it was spun, and in hot water it tries to untwist.

You take an iron-on square of 10 by 10 centimetres that was put on before the wash, and measure it. The lower edge, once 10 centimetres to the right, now goes 8.8 to the right and 0.6 up. The left edge, once 10 centimetres up, now goes 1.6 to the right and 9.2 up. So for the cloth the wash was a machine:

$$A = \begin{pmatrix} 0.88 & 0.16 \\ 0.06 & 0.92 \end{pmatrix}$$

Vertical lines lean over by 10 degrees. Horizontal lines rise by 4. Lines under 45 degrees tilt too.

**A printer wants to put stripes on the next shirts, and asks: is there any direction in which the stripes will still run the same way after the wash?**

## Building the idea

### Step 1: Almost all arrows are pushed aside

Send a few arrows through the machine and compare the directions before and after.

| arrow | becomes | direction before | after |
| --- | --- | --- | --- |
| (1, 0) | (0.88, 0.06) | 0° | 3.9° |
| (1, 1) | (1.04, 0.98) | 45° | 43.3° |
| (0, 1) | (0.16, 0.92) | 90° | 80.1° |
| (−1, 1) | (−0.72, 0.86) | 135° | 129.9° |

The first arrow turns against the clock, the other three with the clock. Every arrow gets a new direction. But look at the first two rows once more. At 0° the arrow turns to the left, at 45° to the right. *Somewhere in between there must be an arrow that turns neither way.* Try (4, 3):

$$\begin{aligned} A\begin{pmatrix} 4 \\ 3 \end{pmatrix} &= \begin{pmatrix} 3.52 + 0.48 \\ 0.24 + 2.76 \end{pmatrix} \\[4pt] &= \begin{pmatrix} 4 \\ 3 \end{pmatrix} \end{aligned}$$

It comes out exactly as it went in. And there is a second one, (2, −1):

$$\begin{aligned} A\begin{pmatrix} 2 \\ -1 \end{pmatrix} &= \begin{pmatrix} 1.76 - 0.16 \\ 0.12 - 0.92 \end{pmatrix} \\[4pt] &= \begin{pmatrix} 1.6 \\ -0.8 \end{pmatrix} = 0.8\begin{pmatrix} 2 \\ -1 \end{pmatrix} \end{aligned}$$

It becomes shorter by a fifth. But it still points in the same direction.

{% include figure.html name="ev-ring" caption="Sixteen arrows before the wash (thin) and after it (thick). Twelve of them have turned. Four have stayed on their lines: along (4, 3), where nothing happens, and along (2, −1), where the cloth shrinks to 0.8." %}

So the printer gets an answer. *Stripes along (4, 3) or along (2, −1) keep their direction.* All others tilt.

Such an arrow has a name. "Eigen" is German and means "own":

> **An arrow v, not the zero arrow, is an eigenvector of A if A only stretches it: $$A\mathbf v = \lambda\mathbf v$$. The number λ is its eigenvalue.**

(λ is the Greek letter lambda.) It must be the same letter $$\mathbf v$$ on both sides. This is the whole idea. The matrix with its four entries acts on this arrow like a single number.

If $$\mathbf v$$ is an eigenvector, then so is $$2\mathbf v$$, and $$-\mathbf v$$, and every other multiple except 0. So what the machine really has is a *line*, and you may take any arrow on it.

### Step 2: Find the numbers first

Trying out arrows is not a method. But the definition leads to one. Write it so that everything stands on one side:

$$A\mathbf v - \lambda\mathbf v = 0$$

You may not simply write A − λ, since a table minus a number has no meaning. But $$\lambda\mathbf v$$ is the same as $$\lambda I\,\mathbf v$$. So

$$(A - \lambda I)\,\mathbf v = 0$$

Now read this sentence with lesson 12.9. *The machine $$A - \lambda I$$ turns an arrow that is not zero into zero.* So it loses something. And a square machine loses something exactly when its determinant is 0:

$$\det(A - \lambda I) = 0$$

In this equation $$\mathbf v$$ does not occur any more. *There is only one unknown left, λ.* That is the trick: first the numbers, then the arrows.

$$A - \lambda I$$ is easy to write down. You subtract λ from each number on the diagonal and leave the rest alone. For the shirt:

$$\begin{aligned} (0.88 - \lambda)(0.92 - \lambda) - 0.16\cdot 0.06 &= 0 \\ \lambda^2 - 1.8\lambda + 0.8 &= 0 \\ (\lambda - 1)(\lambda - 0.8) &= 0 \end{aligned}$$

So λ = 1 or λ = 0.8, and there are no others. For a 2 by 2 matrix this is always a quadratic, and you can write it down at once:

$$\lambda^2 - (a + d)\,\lambda + (ad - bc) = 0$$

*The number in the middle is the trace, and the last one is the determinant.* So the two eigenvalues have the trace as their sum and the determinant as their product. Use this as a test, or to guess them: which two numbers have the sum 1.8 and the product 0.8?

### Step 3: Then find the arrows

For each eigenvalue, look for what $$A - \lambda I$$ turns into 0. That is its null space, and you know how to find it.

*For λ = 1:*

$$A - I = \begin{pmatrix} -0.12 & 0.16 \\ 0.06 & -0.08 \end{pmatrix}$$

The first row says −0.12x + 0.16y = 0, so 3x = 4y. One solution is (4, 3). The second row says the same, only multiplied by −0.5. *This must be so.* If the two rows were not multiples of each other, then only (0, 0) would be left, and λ would be wrong. It is a free test in the middle of the calculation.

*For λ = 0.8:*

$$A - 0.8I = \begin{pmatrix} 0.08 & 0.16 \\ 0.06 & 0.12 \end{pmatrix}$$

Both rows say x + 2y = 0. One solution is (2, −1).

For a 2 by 2 matrix there is a shortcut. If a row of $$A - \lambda I$$ is (p, q), then (q, −p) is an eigenvector, because p · q − q · p = 0. (Unless the row is (0, 0). Then take the other one.)

### Step 4: The machine in its own net

Take the two eigenvectors as a net (lesson 12.10). In this net the machine has the simplest table there can be:

$$P^{-1}AP = \begin{pmatrix} 1 & 0 \\ 0 & 0.8 \end{pmatrix}$$

*In the last lesson somebody had to tell us in which direction the grain runs. Now you can find it yourself.* Each machine that has enough eigenvectors tells you the net in which it is simple.

Use it. The left edge of the square is (0, 10). In the new net:

$$(0, 10) = 2\cdot(4, 3) - 4\cdot(2, -1)$$

The wash leaves the first part alone and multiplies the second by 0.8: (8, 6) + 0.8 · (−8, 4) = (1.6, 9.2) ✓. Now you *see* why the seam goes to the front. It consists of a part that stays and a part that shrinks. And if every wash did the same again, the second part would become smaller and smaller, and the seam would turn more and more into the direction (4, 3). (Lesson 12.12 makes this into a method. A real shirt is kinder. The first wash does most of the damage.)

What an eigenvalue tells you:

| λ | what happens on this line |
| --- | --- |
| above 1 | everything gets longer |
| 1 | everything stays where it is |
| between 0 and 1 | everything shrinks |
| 0 | everything is lost |
| negative | everything also flips to the other side |

The fourth row connects two lessons: *0 is an eigenvalue exactly when the matrix is singular.* The eigenvectors for λ = 0 are the null space.

### Step 5: Machines that have too few

A quarter turn sends every arrow to another line. So it has no eigenvector. What does the calculation say?

$$\begin{aligned} A &= \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix} \\[4pt] \lambda^2 + 1 &= 0 \end{aligned}$$

There is no real solution. But there are two complex ones, i and −i. And you know from Stage 7 what i means: a quarter turn. *The quadratic does not fail. It answers that this machine turns.* In general, if a real 2 by 2 matrix has the complex eigenvalues $$r(\cos\theta \pm i\sin\theta)$$, then in a suitable net it is a turn by the angle θ together with a stretch by r.

There is a second kind. The slant

$$\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$$

gives $$(1 - \lambda)^2 = 0$$, so only λ = 1, twice. And $$A - I$$ has the row (0, 1), so y = 0. Only the arrows on the horizontal axis stay on their line. *One value, and only one direction.* There is no net in which this machine becomes diagonal. Such matrices are rare, because almost every small change makes the two equal numbers different. But in calculations they lie in wait, since the net is already very slanted when you come near to them. Example 3 is about this.

### Step 6: Larger tables

For a 3 by 3 matrix $$\det(A - \lambda I) = 0$$ is a cubic, for a 4 by 4 matrix it has the degree 4. So an n by n matrix has at most n eigenvalues, and with complex ones and repeated ones it has exactly n (lesson 7.10). Try these ideas before you multiply out:

- *Triangular tables:* if everything below the diagonal is 0, the eigenvalues stand on the diagonal.
- *Equal sums:* if every row has the same sum s, then (1, 1, …, 1) is an eigenvector with λ = s.
- *Blocks:* if a direction has nothing to do with the others, it is an eigenvector, and what is left is a smaller table.
- *Trace and determinant:* if you know all but one, the trace gives you the last. The determinant is the test.
- *Low rank:* if the rank is r, then 0 is an eigenvalue with n − r independent directions.

For large tables nobody solves the equation. It is too sensitive (lesson 7.1 shows a case in which two of three eigenvalues came out wrong), and from degree 5 on there is no formula with roots that works for every equation. Programs use methods that turn the net again and again until the table is nearly triangular. How the largest one can be found by simply repeating the machine stands in lesson 12.12.

Now turn an arrow yourself. Look for the places where the two arrows lie on one line.

{% include viz.html type="function-plot" family="stayers" caption="Turn the arrow and watch where the machine sends it. When both lie on one line, you have found an eigenvector. Some machines have two such lines, some have one, some have none." %}

## Where the formula comes from

**The equation.** An eigenvector for λ exists exactly when $$(A - \lambda I)\mathbf v = 0$$ has a solution other than 0. For a square matrix this is the same as "the columns are dependent", "the rank is less than n" and "the determinant is 0". All these are the same sentence (lessons 12.7 to 12.9). For 2 by 2:

$$\begin{aligned} &(a - \lambda)(d - \lambda) - bc \\ &\quad = \lambda^2 - (a + d)\lambda + (ad - bc) \end{aligned}$$

This expression is called the **characteristic polynomial** of A.

**Sum and product.** The polynomial has the zeros $$\lambda_1$$ and $$\lambda_2$$, so it is $$(\lambda - \lambda_1)(\lambda - \lambda_2)$$. Multiply out and compare: $$\lambda_1 + \lambda_2 = a + d$$ and $$\lambda_1\lambda_2 = ad - bc$$. For n by n the same is true with all n numbers, if you count repeated ones several times. The product you see at once by setting λ = 0 in $$\det(A - \lambda I)$$.

**The net does not matter.** The eigenvalues belong to the machine and not to its description, since "only stretched, by the factor 3" says nothing about coordinates. In formulas, if $$A\mathbf v = \lambda\mathbf v$$ then

$$\begin{aligned} (P^{-1}AP)(P^{-1}\mathbf v) &= P^{-1}A\mathbf v \\ &= \lambda\,P^{-1}\mathbf v \end{aligned}$$

The same λ, and the same arrow with its new address. So similar matrices have the same eigenvalues.

**Different eigenvalues give independent arrows.** Suppose that $$\mathbf v_1$$ and $$\mathbf v_2$$ have the eigenvalues $$\lambda_1 \ne \lambda_2$$, and that a mixture of them is 0:

$$c_1\mathbf v_1 + c_2\mathbf v_2 = 0$$

Do two things with this line. Send it through A, and also multiply it by $$\lambda_2$$:

$$\begin{aligned} c_1\lambda_1\mathbf v_1 + c_2\lambda_2\mathbf v_2 &= 0 \\ c_1\lambda_2\mathbf v_1 + c_2\lambda_2\mathbf v_2 &= 0 \end{aligned}$$

Subtract: $$c_1(\lambda_1 - \lambda_2)\mathbf v_1 = 0$$. The bracket is not 0 and $$\mathbf v_1$$ is not 0, so $$c_1 = 0$$, and then $$c_2 = 0$$ as well. With three and more arrows the same step removes one after the other. *So an n by n matrix with n different real eigenvalues has a complete net of eigenvectors.* If some are equal, it may have one or not. You must look.

**Arithmetic with eigenvalues.** If $$A\mathbf v = \lambda\mathbf v$$, then without any new calculation:

$$\begin{aligned} A^2\mathbf v &= A(\lambda\mathbf v) = \lambda^2\mathbf v \\ A^{-1}\mathbf v &= \tfrac{1}{\lambda}\mathbf v \\ (A + cI)\mathbf v &= (\lambda + c)\mathbf v \end{aligned}$$

The arrow stays the same, only the number changes. (For the inverse λ must not be 0.) The last line is worth more than it seems. In the paper below, a whole proof consists of it.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Look for arrows that the machine only stretches: $$A\mathbf v = \lambda\mathbf v$$. Bring everything to one side. Then $$A - \lambda I$$ kills an arrow, so its determinant is 0. This gives the numbers. Put each number back in, and the null space gives the arrows. Two tests cost nothing: the sum must be the trace, the product must be the determinant. And at the end send the arrow through A.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Why chalk breaks in a spiral

Take a piece of chalk and twist it, as if you wanted to wring out a towel. It breaks along a spiral that climbs at 45 degrees. Bend it, and it breaks straight across. Try it. It is worth a piece of chalk.

An engineer describes the forces inside a material with a matrix S. Imagine a small cut through the material, and let $$\mathbf n$$ be the arrow of length 1 that stands at right angles to the cut. Then $$S\mathbf n$$ is the force per area with which one side pulls at the other. If $$S\mathbf n$$ points in the same direction as $$\mathbf n$$, the cut is only pulled open or only pressed together. In all other directions the two sides also try to slide past each other.

The axle of a mixer is bent and twisted at the same time. At the most dangerous place, with the first axis along the axle and the second around it,

$$S = \begin{pmatrix} 80 & 30 \\ 30 & 0 \end{pmatrix} \text{ newtons per mm}^2$$

The 80 comes from bending, the 30 from twisting.

**Asked.** In which directions is the material only pulled or only pressed, and how strongly? In which direction will a crack run?

**Plan.** "$$S\mathbf n$$ in the same direction as $$\mathbf n$$" means eigenvector. First the numbers with trace and determinant, then the arrows. A brittle material tears where it is pulled most, and the crack runs at right angles to the pull.

**Work.** Trace 80, determinant 0 − 900 = −900:

$$\begin{aligned} \lambda^2 - 80\lambda - 900 &= 0 \\ (\lambda - 90)(\lambda + 10) &= 0 \end{aligned}$$

*For λ = 90:* the first row of S − 90I is (−10, 30), so −10x + 30y = 0 and x = 3y. The arrow is (3, 1).

*For λ = −10:* the first row of S + 10I is (90, 30), so y = −3x. The arrow is (1, −3).

So along (3, 1), that is 18.4 degrees away from the axis of the axle, the material is pulled with 90 newtons per square millimetre. That is *more* than the 80 of bending alone. At right angles to it, it is pressed with 10. A crack would run along (1, −3), at right angles to the greatest pull.

{% include figure.html name="ev-chalk" caption="On the left the axle with its two special directions: the pull of 90 along (3, 1), the pressure of 10 across it, and a crack at right angles to the pull. On the right chalk that is only twisted: pulled along 45°, it breaks along the other 45°, and this makes the spiral." %}

**Close.** *Send the arrows through:* $$S(3, 1) = (270, 90) = 90\cdot(3, 1)$$ ✓ and $$S(1, -3) = (-10, 30) = -10\cdot(1, -3)$$ ✓. The two arrows stand at right angles: 3 − 3 = 0. Is that by chance? No. It happens whenever the table is symmetric. Problem 11 proves it.

*And the chalk?* If it is only twisted, the table has the rows (0, t) and (t, 0). Trace 0, determinant −t². So λ = t and λ = −t, with the arrows (1, 1) and (1, −1). It is pulled along 45 degrees with the full strength t, and it tears at right angles to that, which is again under 45 degrees. Around a round piece of chalk such a line becomes a spiral. *Nobody pulled at the chalk in this direction. The pull was hidden in the twist, and the eigenvector finds it.*

### Example 2: Your move. The wheel that shakes its bearing

A mechanic builds a flat wheel for a machine. Four equal small weights sit on a cross. In addition there is a slanted bar with a weight at each end, at (1, 2) and at (−1, −2). The wheel is in balance: it stays still in every position. But when it turns about the x-axis, the bearings begin to shake.

How a body resists turning is described by a matrix, the **inertia matrix**. For this wheel it is

$$J = \begin{pmatrix} 5 & -2 & 0 \\ -2 & 2 & 0 \\ 0 & 0 & 7 \end{pmatrix}$$

If the body turns about the axis $$\boldsymbol\omega$$, then $$J\boldsymbol\omega$$ is its "swing" (physicists say angular momentum). A body runs quietly only if its swing points along the axis. If it does not, the swing goes round with the body, and the bearing must drag it round all the time.

- (a) The wheel turns about the x-axis. In which direction does its swing point?
- (b) One axis on which the wheel runs quietly can be seen without any calculation. Which one? Find all three eigenvalues.
- (c) Find the other two axes. What do you notice about them?
- (d) Is it by chance that 5 + 2 = 7?
- (e) A body that is thrown into the air turns steadily about the axis with the smallest eigenvalue and about the one with the largest. About the middle one it tumbles. Which axis is that here?

<details class="check" markdown="1">
<summary>Part (a): turning about the x-axis</summary>

$$J(1, 0, 0) = (5, -2, 0)$$. That is not a multiple of (1, 0, 0). It points 21.8 degrees away from the axis. The bearing has to drag this swing round with every turn, and it feels a force that changes its direction all the time. *Balanced at rest does not mean quiet when turning.* This is why a garage lets a wheel turn when it is balanced.

</details>

<details class="check" markdown="1">
<summary>Part (b): the three numbers</summary>

The third row and the third column have only the 7. So (0, 0, 1) is an eigenvector with λ = 7: turning in its own plane, like the wheel of a car. What is left is the block with the rows (5, −2) and (−2, 2). Trace 7, determinant 10 − 4 = 6:

$$\lambda^2 - 7\lambda + 6 = (\lambda - 1)(\lambda - 6)$$

So the eigenvalues are 1, 6 and 7. The test with the trace: 1 + 6 + 7 = 14 = 5 + 2 + 7 ✓.

</details>

<details class="check" markdown="1">
<summary>Part (c): the other two axes</summary>

*For λ = 1:* the first row of the block minus 1 is (4, −2), so y = 2x. The arrow is (1, 2, 0). *This is the slanted bar itself.* If the wheel turns about the bar, the two outer weights lie on the axis and offer no resistance. That is why the number is so small.

*For λ = 6:* the first row is (−1, −2), so x = −2y. The arrow is (2, −1, 0), at right angles to the bar.

All three axes stand at right angles to each other. J is symmetric, as in Example 1.

{% include figure.html name="ev-wheel" caption="The flat wheel from above, with its six weights. It runs quietly about the bar and about the line at right angles to it, and also about the axis that comes out of the page. About the x-axis it shakes." %}

</details>

<details class="check" markdown="1">
<summary>Part (d): a flat body</summary>

No. The resistance about an axis is the mass times the square of the distance from this axis. For a weight at (x, y) in the plane, the square of the distance is y² from the x-axis, x² from the y-axis, and x² + y² from the z-axis. So for each weight, and therefore for the whole flat body, the third number is the sum of the first two. It is Pythagoras. And 1 + 6 = 7 holds for the same reason.

</details>

<details class="check" markdown="1">
<summary>Part (e): what tumbles</summary>

The middle eigenvalue is 6, with the axis (2, −1, 0). You can see the effect with a book that is held shut by a rubber band. Throw it so that it turns about its longest axis, or like a frisbee, and it turns steadily. Throw it about the third axis, end over end, and it makes half a twist on the way, however carefully you throw. (Why it is the middle one is a question for differential equations, Stage 15.)

</details>

### Example 3: Off the usual path. The all-clear that came too soon

A firm has a large hall and a small team that visits it every day. An illness goes round. Per week one infected person in the hall infects on average 0.8 others in the hall. In the team it is 0.5 others of the team. But the team shakes hands all day long: one infected person of the team infects 5 people in the hall. (Everybody is ill for one week. The hall infects nobody in the team.) At the start there are 10 infected people, all in the team.

$$\begin{pmatrix} \text{hall} \\ \text{team} \end{pmatrix}_{\text{next}} = \begin{pmatrix} 0.8 & 5 \\ 0 & 0.5 \end{pmatrix}\begin{pmatrix} \text{hall} \\ \text{team} \end{pmatrix}$$

**The wrong turn.** An expert calculates: the table is triangular, so the eigenvalues are 0.8 and 0.5. "Both are below 1. The illness dies out by itself. In the worst case it falls by a fifth each week. So there will be 10, then at most 8, then 6.4 cases. Nobody needs to do anything."

After one week there are 55 cases. After two weeks 67.5.

**What went wrong.** The eigenvalues are right, and the illness does die out. But "each part shrinks to 0.8 or 0.5" holds for the *parts in the net of the eigenvectors*. Look at this net. For 0.8 the arrow is (1, 0). For 0.5 the row is (0.3, 5), so the arrow is (5, −0.3). *These two arrows point almost in the same direction.* Between them there are only 3.4 degrees. If you want to reach (0, 10) in such a net, you need huge amounts that nearly cancel each other:

$$(0, 10) = \tfrac{500}{3}\cdot(1, 0) - \tfrac{100}{3}\cdot(5, -0.3)$$

In the hall this is 500/3 − 500/3 = 0, so 166.7 cases against 166.7. Now a week passes. The first part becomes 0.8 · 500/3 = 133.3, but the second part shrinks faster, to 0.5 · 500/3 = 83.3. The two no longer cancel, and 50 cases appear. *Nothing grew. Two large shrinking numbers got out of step.*

{% include figure.html name="ev-branch" caption="Cases in the hall, week by week, as points. The two curves are the two parts. Both begin at 166.7, and one falls with the factor 0.8, the other with 0.5. Their difference first rises to 65." %}

**How to notice.** Two questions must be asked, not one. *Where does it end?* The eigenvalues tell you that. *What happens on the way?* Look at the angle between the eigenvectors. If they stand at right angles, the *length* of the arrow can only fall: then its square is the sum of the squares of the parts, and if every part shrinks, so does the length. (The length, and not the number of cases. Let one person infect each of four others with the chance 0.4, and let each of the four infect that person with the same chance. Then (1, 0, 0, 0, 0) becomes (0, 0.4, 0.4, 0.4, 0.4). The table is symmetric, with the eigenvalues ±0.8 and 0. The length falls from 1 to 0.8, but the 1 case has become 1.6.) If they lie close together, be warned. A large number far away from the diagonal, like the 5 here, is the sign you see first.

**The right way.** Calculate the first steps by hand before you give the all-clear:

$$\begin{aligned} (0, 10) &\to (50, 5) \to (65, 2.5) \\ &\to (64.5, 1.25) \\ &\to (57.85, 0.625) \to \dots \end{aligned}$$

Only after 13 weeks are there fewer than 10 cases again. And you see what helps: not the hall and its 0.8, but the 5. If the team washes its hands and the 5 becomes 0.5, the hall never gets above 6.5 cases. *The eigenvalues do not even notice this. They are still 0.8 and 0.5.*

The same trap lies in every chain in which one stage strengthens the next: amplifiers, pumps, layers of a neural network. "All eigenvalues are below 1 in size" promises peace at the end, and not on the way.

## What people get wrong

**Accepting (0, 0) as an eigenvector.** A · 0 = λ · 0 is true for every λ and says nothing. *How to notice:* if your equations leave only (0, 0), your λ is wrong. The two rows of $$A - \lambda I$$ must be multiples of each other. The *number* 0, however, is allowed as an eigenvalue.

**Looking for "the" eigenvector.** Your result is (4, 3), the program says (0.8, 0.6), and your neighbour has (−4, −3). All three are right. *How to notice:* divide one by the other, entry by entry. If the same number comes out each time, it is the same line.

**Taking the eigenvectors for the directions of the greatest and the smallest stretch.** For symmetric tables this is right. Otherwise it is not. The slant with the rows (1, 1), (0, 1) stretches its only eigenvector by 1, but it makes (0, 1) longer by the factor √2. The shirt too shrinks a little more in another direction than in (2, −1). *How to notice:* are the eigenvectors at right angles? If not, the question for the greatest stretch belongs to lesson 12.15.

**Adding eigenvalues of different tables.** The eigenvalues of A + B are in general *not* the sums. The two tables have different eigenvectors. *How to notice:* the rule works only if both stretch the same arrow. So it is safe for A + cI and for A², because there it is the same A.

**Forgetting that a negative eigenvalue flips.** λ = −1 does not mean "stays where it is". Do it twice, and the arrow is back. *How to notice:* a quantity that jumps from plus to minus with every step has a negative eigenvalue behind it.

**Trusting the last digits.** For the slant above, replace the 0 at the lower left by 0.0001. The equation becomes $$(1 - \lambda)^2 = 0.0001$$, and the eigenvalues jump from 1 and 1 to 0.99 and 1.01. An error in the fourth decimal has become an error in the second. *How to notice:* two eigenvalues that are nearly equal, together with eigenvectors that are nearly parallel. For symmetric tables this cannot happen.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Find the eigenvalues and one eigenvector for each. Test with trace and determinant.

- (a) rows (4, 1) and (2, 3)
- (b) rows (1, 4) and (1, 1)
- (c) rows (3, 1) and (0, 2)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Trace 7, determinant 10: $$\lambda^2 - 7\lambda + 10 = (\lambda - 5)(\lambda - 2)$$. For 5 the first row becomes (−1, 1), so (1, 1). For 2 it becomes (2, 1), so (1, −2).

(b) Trace 2, determinant −3: $$\lambda^2 - 2\lambda - 3 = (\lambda - 3)(\lambda + 1)$$. For 3 the first row becomes (−2, 4), so (2, 1). For −1 it becomes (2, 4), so (2, −1).

(c) Triangular, so 3 and 2 stand on the diagonal. For 3 the first row becomes (0, 1), so y = 0 and the arrow is (1, 0). For 2 it becomes (1, 1), so (1, −1).

**Check.** Send the arrows through. (a) (1, 1) → (5, 5) and (1, −2) → (2, −4). (b) (2, 1) → (6, 3) and (2, −1) → (−2, 1). (c) (1, 0) → (3, 0) and (1, −1) → (2, −2) ✓.

**Answer:** (a) 5 with (1, 1), 2 with (1, −2). (b) 3 with (2, 1), −1 with (2, −1). (c) 3 with (1, 0), 2 with (1, −1).

</details>

**2.** Name all real eigenvalues and describe the eigenvectors, *without calculating*. Think of what the machine does.

- (a) the mirror at a line through 0
- (b) the shadow that falls straight onto a line through 0
- (c) a turn by 30 degrees
- (d) "everything twice as large"
- (e) a half turn
- (f) the 3 by 3 table in which every entry is 1

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Arrows on the mirror stay: 1. Arrows at right angles to it are turned around: −1.

(b) Arrows on the line stay: 1. Arrows at right angles to it have no shadow: 0.

(c) Every arrow comes to another line. No real eigenvalue. (The complex ones are cos 30° ± i sin 30°.)

(d) *Every* arrow is an eigenvector, with 2.

(e) Every arrow is turned around. All are eigenvectors, with −1.

(f) The output is always (s, s, s), where s is the sum of the input. So (1, 1, 1) becomes (3, 3, 3): 3. And all arrows with the sum 0 are lost: 0, with a whole plane of eigenvectors.

**Check.** The traces: for (a) in a suitable net 1 − 1 = 0, for (b) 1 + 0 = 1, for (f) 3 + 0 + 0 = 3, and the table has three ones on its diagonal ✓.

**Answer:** (a) 1 and −1. (b) 1 and 0. (c) None. (d) 2, all arrows. (e) −1, all arrows. (f) 3 with (1, 1, 1), and 0 with the plane x + y + z = 0.

</details>

**3.** Three beads sit at equal distances on a stretched string. The forces on them belong to the table

$$\begin{pmatrix} 2 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 2 \end{pmatrix}$$

- (a) Which of these are eigenvectors: (1, 1, 1), (1, 0, −1), (1, √2, 1)? With which eigenvalues?
- (b) Find the third eigenvalue without solving a cubic equation.
- (c) Test everything with the determinant.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) (1, 1, 1) becomes (1, 0, 1). No. (1, 0, −1) becomes (2, 0, −2). Yes, with 2. (1, √2, 1) becomes (2 − √2, 2√2 − 2, 2 − √2). Divide: 2 − √2 = 0.586 in the first place, and in the second (2√2 − 2)/√2 = 2 − √2 as well. Yes, with 2 − √2.

(b) The trace is 6. So the third is 6 − 2 − (2 − √2) = 2 + √2 = 3.414. (Its eigenvector is (1, −√2, 1).)

(c) Product: 2 · (2 − √2)(2 + √2) = 2 · (4 − 2) = 4. Determinant: 2 · (4 − 1) − (−1) · (−2) = 6 − 2 = 4 ✓.

*These are the three pure ways in which the string can swing.* All beads to the same side is the lowest note. The two outer ones against each other, with the middle one at rest, is the next. And then the zigzag.

**Check.** (1, −√2, 1) becomes (2 + √2, −2√2 − 2, 2 + √2), and that is (2 + √2) times the arrow ✓.

**Answer:** (a) (1, 0, −1) with 2, and (1, √2, 1) with 2 − √2. (b) 2 + √2.

</details>

**4.** A has the eigenvalues 3 and −2, with the eigenvectors $$\mathbf v$$ and $$\mathbf w$$.

- (a) What are the eigenvalues and eigenvectors of A², of 2A, of A + 5I and of $$A^{-1}$$?
- (b) What does $$A^2 - A - 6I$$ do to $$\mathbf v$$ and to $$\mathbf w$$? And to every other arrow in the plane?
- (c) The table on its side, $$A^{\mathsf T}$$, has the same eigenvalues as A. Why? Does it have the same eigenvectors? Test it with Problem 1 (a).

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Always the same arrows $$\mathbf v$$ and $$\mathbf w$$. A²: 9 and 4. 2A: 6 and −4. A + 5I: 8 and 3. $$A^{-1}$$: 1/3 and −1/2.

(b) $$\mathbf v$$ is multiplied by 9 − 3 − 6 = 0, and $$\mathbf w$$ by 4 + 2 − 6 = 0. Both vanish. And every arrow of the plane is a mixture of the two, so it vanishes as well. *$$A^2 - A - 6I$$ is the zero matrix.* A satisfies its own equation $$\lambda^2 - \lambda - 6 = 0$$.

(c) $$\det(A^{\mathsf T} - \lambda I) = \det((A - \lambda I)^{\mathsf T}) = \det(A - \lambda I)$$, because a table and the same table on its side have the same determinant. So the equation is the same. The arrows are not: the table with the rows (4, 2), (1, 3) sends (2, 1) to (10, 5) and (1, −1) to (2, −2). So for 5 it is (2, 1) and not (1, 1).

**Check.** For (b), take a table with the trace 1 and the determinant −6, for example the rows (1, 6), (1, 0). Its square has the rows (7, 6), (1, 6). Subtract the table and 6I: (7 − 1 − 6, 6 − 6), (1 − 1, 6 − 0 − 6). All are 0 ✓.

**Answer:** (a) 9, 4; 6, −4; 8, 3; 1/3, −1/2, always with v and w. (b) It is the zero matrix. (c) The same values, but in general other arrows.

</details>

**5.** Read from the eigenvalues what the machine does.

- (a) rows (1, −1) and (1, 1)
- (b) rows (3, −2) and (4, −1)
- (c) rows (1, 3) and (0, 1)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Trace 2, determinant 2: $$\lambda^2 - 2\lambda + 2 = 0$$, so $$\lambda = 1 \pm i$$. The size is √2 and the angle 45°. The machine turns by 45 degrees and stretches by √2. Here you can see it in the table directly.

(b) Trace 2, determinant −3 + 8 = 5: $$\lambda^2 - 2\lambda + 5 = 0$$, so $$\lambda = 1 \pm 2i$$. The size is √5 = 2.24, the angle 63.4°. In the usual net the table does not look like a turn. But in a suitable slanted net it is one, by 63.4 degrees, with a stretch by √5. No arrow stays on its line.

(c) $$(1 - \lambda)^2 = 0$$, so 1, twice. Only y = 0 remains, so only (1, 0) and its multiples. It is a slant. You find no complete net of eigenvectors.

**Check.** The determinant is the factor for areas. A turn with the stretch √5 makes areas 5 times as large ✓. For (a): (√2)² = 2 ✓.

**Answer:** (a) 1 ± i: 45° and √2. (b) 1 ± 2i: 63.4° and √5 in a slanted net. (c) 1 twice, but only one direction.

</details>

### In the wild

**6.** A house has two floors of equal mass m on columns of equal stiffness k. In an earthquake the ground shakes from side to side. If $$x_1$$ and $$x_2$$ are the displacements of the lower and the upper floor, then

$$\begin{pmatrix} x_1'' \\ x_2'' \end{pmatrix} = -\frac{k}{m}\begin{pmatrix} 2 & -1 \\ -1 & 1 \end{pmatrix}\begin{pmatrix} x_1 \\ x_2 \end{pmatrix}$$

For this house k/m = 400 per second².

- (a) Find the eigenvalues and eigenvectors of the table. (The golden ratio will appear.)
- (b) In an eigenvector both floors swing with the same ω, and $$\omega^2 = 400\,\lambda$$. Which two frequencies does the house have, in swings per second?
- (c) What does the house look like in each of the two movements?
- (d) The ground shakes with 2 swings per second. Why is this bad news? Would a softer or a stiffer house be better?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Trace 3, determinant 1: $$\lambda^2 - 3\lambda + 1 = 0$$, so $$\lambda = (3 \pm \sqrt5)/2$$, which is 0.382 and 2.618. The first row of the table minus λ is (2 − λ, −1), so the arrow is (1, 2 − λ): (1, 1.618) for the small one and (1, −0.618) for the large one.

(b) ω = √(400 · 0.382) = 12.36 and √(400 · 2.618) = 32.36 per second. Divide by 2π: 1.97 and 5.15 swings per second.

(c) In the slow movement both floors go to the same side, and the upper one goes 1.6 times as far. The house sways like a tree. In the fast one they go to opposite sides: it snakes.

{% include figure.html name="ev-house" caption="The two pure movements of the house. On the left both floors go to the same side, 1.97 times per second. On the right they go to opposite sides, 5.15 times per second." %}

(d) 2 is almost exactly 1.97. The ground pushes in the rhythm of the house, and each push adds to the swing, as with a child on a swing. A stiffer house has higher frequencies, a softer one lower ones. Both can help, *as long as you know with which frequency the ground there shakes*. Rock shakes fast, deep soft ground slowly. So on soft ground a stiffer house is usually the better choice, and on rock a softer one.

**Check.** Sum 0.382 + 2.618 = 3 ✓, product 1.000 ✓. The arrows stand at right angles: 1 − 1.618 · 0.618 = 0 ✓.

**Answer:** (a) 0.382 with (1, 1.618), 2.618 with (1, −0.618). (b) 1.97 and 5.15 per second. (c) Swaying and snaking. (d) Resonance. Change the stiffness so that both numbers move away from 2.

</details>

**7.** You want to weigh three things against each other when you buy a used car: price, consumption and boot space. It is hard to give weights directly. It is easier to compare in pairs. Someone says: "Price is twice as important as consumption and 6 times as important as space, and consumption is 3 times as important as space."

$$M = \begin{pmatrix} 1 & 2 & 6 \\ \tfrac12 & 1 & 3 \\ \tfrac16 & \tfrac13 & 1 \end{pmatrix}$$

- (a) Show that the weights (6, 3, 1) are an eigenvector. What is the eigenvalue? What are the other two?
- (b) Another person says 2, 4 and 3: price over consumption 2, price over space 4, consumption over space 3. Why does this not fit together?
- (c) Show that (2, 1.1447, 0.4368) is nearly an eigenvector of this second table, and find the eigenvalue.
- (d) People who use this method call a judgement "consistent" if the largest eigenvalue is close to 3. Why does this make sense?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Row 1: 6 + 2 · 3 + 6 · 1 = 18. Row 2: 3 + 3 + 3 = 9. Row 3: 1 + 1 + 1 = 3. So (18, 9, 3) = 3 · (6, 3, 1): the eigenvalue is 3. All rows are multiples of (1, 2, 6), so the rank is 1, and the other two eigenvalues are 0. The weights in per cent: 60, 30, 10.

(b) If price counts twice as much as consumption, and consumption three times as much as space, then price must count 6 times as much as space, and not 4.

(c) The second table has the rows (1, 2, 4), (1/2, 1, 3), (1/4, 1/3, 1). Row 1: 2 + 2.2894 + 1.7472 = 6.0366. Row 2: 1 + 1.1447 + 1.3104 = 3.4551. Row 3: 0.5 + 0.3816 + 0.4368 = 1.3184. Divide by the arrow: 3.018 each time. So the weights are 2, 1.14 and 0.44, which is 56, 32 and 12 per cent. *A fair compromise between judgements that contradict each other a little.*

(d) If the judgements fit together, each entry is a quotient of weights, $$w_i/w_j$$. Then row i times $$\mathbf w$$ is $$w_i + w_i + w_i = 3w_i$$, and the eigenvalue is exactly 3. If they contradict each other, it is above 3. (That it can never be below 3 follows from x + 1/x ≥ 2, lesson 5.10.) So λ − 3 measures the contradiction.

**Check.** The entries on the diagonal are 1, so the trace is 3 in both tables. In the first one 3 + 0 + 0 = 3 ✓.

**Answer:** (a) 3, and 0 twice. (b) 2 · 3 = 6, not 4. (c) 3.018. (d) Exactly 3 if everything fits, more if not.

</details>

**8.** In a hut hangs an old wooden board, thickly painted. You want to know which way the grain runs under the paint, since you must saw *along* it. A photograph of the new board exists. On it a painted square of 100 by 100 millimetres has straight edges. Today the lower edge goes (91, 3) and the left edge (3, 99).

- (a) Write the matrix, and find the direction of the grain and the shrinking. (Wood does not shrink along the grain.)
- (b) Why does the direction of the greatest *visible* change, the lower edge, not give the grain?
- (c) You measure again and read 90 in place of 91. What do you find now? Which of your two results from (a) is more reliable?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The matrix has the rows (0.91, 0.03) and (0.03, 0.99). Trace 1.90, determinant 0.9009 − 0.0009 = 0.90. So λ = 1 and λ = 0.9. For λ = 1 the first row becomes (−0.09, 0.03), so y = 3x: the grain runs along (1, 3), at 71.6 degrees. Across it the board has shrunk by 10 per cent.

(b) The lower edge has lost 9 millimetres, almost everything, because it lies almost across the grain. But it is not exactly across. The 3 millimetres sideways tell you by how much you are off. *If the grain ran exactly along the left edge, both corners would have stayed right angles.*

(c) Rows (0.90, 0.03) and (0.03, 0.99): trace 1.89, and the determinant is 0.891 − 0.0009 = 0.8901. Then

$$\begin{aligned} \lambda &= \tfrac12\bigl(1.89 \pm \sqrt{3.5721 - 3.5604}\bigr) \\ &= \tfrac12(1.89 \pm 0.1082) \end{aligned}$$

so 0.999 and 0.891. For 0.999 the first row is (−0.099, 0.03), so y = 3.3x, or 73.2 degrees. The angle has changed by 1.6 degrees and the shrinking from 10 to 10.9 per cent. So the direction is the more reliable of the two results. An error of 1.6 degrees does no harm when you saw, but the shrinking is off by almost a tenth of its value. *And that the first value is again nearly 1 is a sign that wood really behaves like this.* If it were 0.95, your measurement or your picture of the wood would be wrong.

**Check.** (1, 3) → (0.91 + 0.09, 0.03 + 2.97) = (1, 3) ✓, and (3, −1) → (2.70, −0.90) = 0.9 · (3, −1) ✓.

**Answer:** (a) Along (1, 3), 71.6°, with 10 per cent across. (b) It is not exactly across the grain. (c) 73.2° and 10.9 per cent. The direction is more reliable.

</details>

**9.** In lesson 12.6 (Problem 8) four points inside a block of concrete each got the mean of their neighbours, again and again, and the error of the first point halved in each round. Now you can explain it. The errors of the four points (upper left, upper right, lower left, lower right) follow

$$M = \frac14\begin{pmatrix} 0 & 1 & 1 & 0 \\ 1 & 0 & 0 & 1 \\ 1 & 0 & 0 & 1 \\ 0 & 1 & 1 & 0 \end{pmatrix}$$

- (a) Why do the *errors* follow M, while the fixed temperatures of the sides no longer occur?
- (b) Send (1, 1, 1, 1), (1, −1, −1, 1), (1, 0, 0, −1) and (0, 1, −1, 0) through M. What are the eigenvalues?
- (c) The first guess was 0 everywhere, so the errors were −42.5, −47.5, −22.5 and −27.5. Write this in the net of the eigenvectors. What happens in round 1, and what in every later one?
- (d) For n × n points the largest eigenvalue is cos(π/(n + 1)). (Test it with n = 2.) How many rounds halve the error for 1000 × 1000 points?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The true temperatures satisfy the rule "mean of the neighbours" exactly. If you subtract this from the same rule for the guess, the temperatures of the sides cancel. What remains is: the new error is the mean of the old errors of the neighbours, and on the sides the error is 0.

(b) (1, 1, 1, 1) becomes half of itself: 1/2. (1, −1, −1, 1) becomes minus half of itself: −1/2. The other two become 0. So the eigenvalues are 1/2, −1/2, 0 and 0. The sum is 0, like the trace ✓.

(c) All four arrows stand at right angles to each other. So each amount is a dot product divided by the square of the length. For (1, 1, 1, 1): −140/4 = −35. For (1, −1, −1, 1): (−42.5 + 47.5 + 22.5 − 27.5)/4 = 0. For (1, 0, 0, −1): (−42.5 + 27.5)/2 = −7.5. For (0, 1, −1, 0): (−47.5 + 22.5)/2 = −12.5.

In round 1 the last two parts vanish completely. What is left is −35/2 = −17.5 for all four points. From then on every round halves it. *Here the uneven part of the error is gone at once, and the smooth part is stubborn.*

(d) n = 2: cos 60° = 1/2 ✓. For n = 1000: cos(π/1001) = 0.999995. The number of rounds is ln 2 divided by −ln(0.999995075), which is about 141,000. Most uneven errors vanish quickly. (Only a chessboard pattern, like (1, −1, −1, 1), is as stubborn as the smooth one, but a small trick removes it: move each point only part of the way.) A wide smooth error hardly moves. Good programs therefore first repair the smooth part on a coarse net of points, where it is not smooth any more.

**Check.** −35 · (1, 1, 1, 1) − 7.5 · (1, 0, 0, −1) − 12.5 · (0, 1, −1, 0) = (−42.5, −47.5, −22.5, −27.5) ✓.

**Answer:** (b) 1/2, −1/2, 0, 0. (c) −35, 0, −7.5, −12.5. After round 1 all errors are −17.5, then they halve. (d) About 141,000.

</details>

**10.** Two microphones and two loudspeakers stand in a hall. What a loudspeaker plays comes back into the microphones, weaker. Then it is amplified and played again. If g is the amplification, one round is g times the table

$$G = \begin{pmatrix} 0.5 & 0.2 \\ 0.3 & 0.4 \end{pmatrix}$$

(Column j: how much of loudspeaker j arrives at the two microphones. We take the worst case, in which the sound always arrives in step.)

- (a) From which g on does the system begin to howl?
- (b) In which mixture of the two loudspeakers does the howling come?
- (c) The singer at microphone 1 needs g = 1. How far can you turn up the second microphone alone before it howls?
- (d) Somebody says: "Loudspeaker 1 gives back 0.5 to its own microphone, so I can amplify by up to 2." Where is the mistake?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Both rows have the sum 0.7, so (1, 1) is an eigenvector with 0.7. The trace is 0.9, so the other one is 0.2. A sound that goes round is multiplied by g · 0.7 each time. It grows as soon as this is above 1, so from g = 1/0.7 = 1.43 on.

(b) In (1, 1): both loudspeakers equally loud. Whatever noise starts it, the part along (1, 1) grows and the rest dies away.

(c) Now the second row is multiplied by m, and the first one stays. The table has the rows (0.5, 0.2) and (0.3m, 0.4m). At the limit an eigenvalue is exactly 1, so det(table − I) = 0:

$$\begin{aligned} (0.5 - 1)(0.4m - 1) - 0.06m &= 0 \\ 0.5 - 0.26m &= 0 \end{aligned}$$

This gives m = 1.92. (The other eigenvalue is then small, 0.27, so this is really the first moment.)

(d) They looked at one entry only. The sound also takes the way through the other loudspeaker and back. *What counts is the round trip of the whole, and that is the eigenvalue.* With g = 1.9 their system would have howled long ago.

**Check.** For (c) with m = 1.92: trace 0.5 + 0.769 = 1.269 = 1 + 0.269, and the determinant is 0.14 · 1.923 = 0.269 = 1 · 0.269 ✓.

**Answer:** (a) 1.43. (b) Both equally. (c) Up to 1.92. (d) The way through the other loudspeaker is missing.

</details>

### Stretch

**11.** A symmetric 2 by 2 matrix has the rows (a, b) and (b, d).

- (a) Prove that both eigenvalues are always real.
- (b) When are they equal?
- (c) Prove that eigenvectors for two different eigenvalues stand at right angles. Your proof should work for every size. (Hint: calculate $$\mathbf v\cdot A\mathbf w$$ in two ways.)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The equation is $$\lambda^2 - (a + d)\lambda + ad - b^2 = 0$$. Under the root stands

$$\begin{aligned} &(a + d)^2 - 4(ad - b^2) \\ &\quad = a^2 - 2ad + d^2 + 4b^2 \\ &\quad = (a - d)^2 + 4b^2 \end{aligned}$$

A sum of squares is never negative. So the root is real.

(b) Only if both squares are 0: a = d and b = 0. Then the matrix is a · I, and every arrow is an eigenvector. *So a symmetric 2 by 2 matrix always has a complete net of eigenvectors.* The slant, with one direction only, cannot happen.

(c) For a symmetric A you may move it from one side of the dot product to the other: $$\mathbf v\cdot A\mathbf w = \mathbf v^{\mathsf T}A\mathbf w = (A^{\mathsf T}\mathbf v)^{\mathsf T}\mathbf w = A\mathbf v\cdot\mathbf w$$. Let $$A\mathbf v = \lambda\mathbf v$$ and $$A\mathbf w = \mu\mathbf w$$. The left side is $$\mu\,(\mathbf v\cdot\mathbf w)$$, the right side is $$\lambda\,(\mathbf v\cdot\mathbf w)$$. So

$$(\lambda - \mu)(\mathbf v\cdot\mathbf w) = 0$$

The first bracket is not 0. So the dot product is.

**Check.** Example 1: (3, 1) · (1, −3) = 0. Problem 3: (1, 0, −1) · (1, √2, 1) = 0 ✓. And the shirt, which is not symmetric: (4, 3) · (2, −1) = 5, not 0, as it may be.

**Answer:** (a) $$(a - d)^2 + 4b^2 \ge 0$$. (b) Only for a · I. (c) $$(\lambda - \mu)(\mathbf v\cdot\mathbf w) = 0$$.

</details>

**12.** At the start of a football match the ball lies on the centre spot. After the first half it lies there again, turned in some way by all the kicks. Show: *there are two points on the ball that are exactly where they were before.* (Leonhard Euler found this in the 18th century, without a football.)

- (a) All kicks together are one turn R of space, with $$R^{\mathsf T}R = I$$ and det R = 1. What does the claim say about the eigenvalues of R?
- (b) Show that $$\det(R - I) = \det(I - R^{\mathsf T})$$. (Hint: $$R - I = R\,(I - R^{\mathsf T})$$.)
- (c) Conclude that det(R − I) is equal to its own negative, for 3 by 3 matrices.
- (d) Why does the proof fail in the plane? And what about four dimensions?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A point that stays is an arrow with $$R\mathbf v = \mathbf v$$, so an eigenvector for λ = 1. With $$\mathbf v$$ also $$-\mathbf v$$ stays, the point on the other side of the ball. So the claim is: *every turn of space has the eigenvalue 1.*

(b) $$R(I - R^{\mathsf T}) = R - RR^{\mathsf T} = R - I$$, since $$RR^{\mathsf T} = I$$ too. The determinant of a product is the product, and det R = 1:

$$\det(R - I) = 1\cdot\det(I - R^{\mathsf T})$$

(c) A table on its side has the same determinant, so $$\det(I - R^{\mathsf T}) = \det(I - R)$$. And I − R is −1 times R − I. If you multiply all three columns by −1, the determinant is multiplied by (−1)³ = −1. Together:

$$\det(R - I) = -\det(R - I)$$

Only 0 is its own negative. So R − I is singular, and 1 is an eigenvalue.

(d) In the plane (−1)² = +1, and the last line says only "is equal to itself". There are indeed turns of the plane without a fixed arrow. In four dimensions it is the same, (−1)⁴ = +1: there you can turn in two planes at once, and no arrow stays. *The axis of a turn is a gift of odd dimensions.*

**Check.** In lesson 12.10 (Problem 12) a turn by 90 degrees had the eigenvector (1, 2, 2) with λ = 1, and the matrix B had (1, 1, 1) ✓.

**Answer:** det(R − I) = −det(R − I) = 0, so λ = 1 is an eigenvalue, and its line meets the ball in two points.

</details>

**13.** A network is written as a table A: $$a_{ij} = 1$$ if i and j are connected, otherwise 0. (Nobody is connected to themselves.)

- (a) Why does A² count the ways with two steps, and what stands on its diagonal?
- (b) The trace of $$A^k$$ is the sum of the k-th powers of all eigenvalues. Why? (Use that A is symmetric and so has a complete net of eigenvectors.)
- (c) Show: the sum of the squares of all eigenvalues is twice the number of connections. And the sum of the cubes is six times the number of triangles.
- (d) Four friends all know each other. Find the eigenvalues, and test both sentences.
- (e) In a star, one centre is connected to d others and there are no further connections. Find all eigenvalues.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The entry (i, j) of A² is the sum of $$a_{im}a_{mj}$$ over all m. Each m that is connected to both gives 1. On the diagonal stands the number of ways "there and back", so the number of neighbours of i.

(b) In the net of the eigenvectors A is a diagonal table D, and $$A^k = PD^kP^{-1}$$. The trace does not depend on the net, so it is the trace of $$D^k$$.

(c) The trace of A² is the sum of all numbers of neighbours, and each connection is counted there at both ends. The trace of A³ counts round trips with three steps. Each triangle gives six of them: three places to start, two directions.

(d) Every row has the sum 3, so (1, 1, 1, 1) has λ = 3. The table is "all ones" minus I. Arrows with the sum 0 are killed by "all ones", so they have λ = −1, and there are three independent ones. Eigenvalues 3, −1, −1, −1. Squares: 9 + 3 = 12 = 2 · 6 connections ✓. Cubes: 27 − 3 = 24 = 6 · 4 triangles ✓.

(e) A turns "a at the centre, b at each end" into "db at the centre, a at each end". For an eigenvector db = λa and a = λb, so λ² = d. This gives √d and −√d. All other eigenvalues are 0, because the table has only two different kinds of rows, and so the rank is 2.

**Check.** Squares for the star: d + d = 2d, and there are d connections ✓. Cubes: 0, and a star has no triangles ✓.

*Large networks are searched for triangles in this way*, because the few largest eigenvalues give nearly the whole sum of the cubes.

**Answer:** (c) Traces of A² and A³. (d) 3 and three times −1. (e) √d, −√d, and otherwise 0.

</details>

## In a paper

Yang Wang, Deepayan Chakrabarti, Chenxi Wang and Christos Faloutsos, "Epidemic Spreading in Real Networks: An Eigenvalue Viewpoint", presented at the Symposium on Reliable Distributed Systems in 2003. The quotations below come from the longer version that the authors put online.

A computer virus spreads through a network. In each time step an infected computer passes it on to each neighbour with the probability β, and it is cured with the probability δ. Before this paper people calculated with the *average* number of neighbours ⟨k⟩, as if all computers were equally well connected. But real networks have a few computers with hundreds of connections and thousands with one or two. The authors ask in the first lines of their summary:

> How will a virus propagate in a real network? Does an epidemic threshold exist for a finite power-law graph, or any finite graph?

(The **epidemic threshold** is the border between "dies out" and "stays".) Their answer is one sentence long. Write the network as a table A of zeros and ones, as in Problem 13. Then

> the epidemic threshold for a network is closely related to the largest eigenvalue of its adjacency matrix

(**Adjacency matrix** is the name of this table. "Adjacent" means neighbouring.)

**Rebuild it.** Let $$p_i$$ be the probability that computer i is infected. As long as these numbers are small, one step looks like this: from the old infection the part 1 − δ is left, and from each infected neighbour comes β.

$$p_i^{\text{new}} = (1 - \delta)\,p_i + \beta\sum_{j\ \text{next to}\ i} p_j$$

The sum over the neighbours is row i of A times $$\mathbf p$$. So for all computers together

$$\mathbf p^{\text{new}} = \bigl((1 - \delta)I + \beta A\bigr)\,\mathbf p$$

This is equation (13) of the paper. The authors call the bracket S. Now you need its eigenvalues, and you have the rule already: $$\beta A$$ multiplies them by β, and $$(1 - \delta)I$$ adds 1 − δ. The arrows stay. *The appendix of the paper proves exactly this, in three lines.* So S has the largest eigenvalue $$1 - \delta + \beta\lambda_1$$, and the virus dies out if it is below 1:

$$\beta\lambda_1 < \delta \quad\text{or}\quad \frac{\beta}{\delta} < \frac{1}{\lambda_1}$$

A whole network with thousands of connections, and all that counts is $$\lambda_1$$. (A is symmetric here, so the *length* of $$\mathbf p$$ falls from the first step on. The *number* of infected computers, the sum of the entries, can still rise for a while. Take a star with 99 ends, β = 0.016 and δ = 0.17, and let only the centre be infected. The largest eigenvalue is 0.989, and still 1 case becomes 0.83 + 99 · 0.016 = 2.4 in one step, and more than 4 after six steps. Only then does it fall.)

{% include figure.html name="ev-nets" caption="Two small networks with the same largest eigenvalue 2. In the star the average computer has only 1.6 connections, in the ring 2. The star is just as dangerous, because of its centre." %}

**Count along.** Take the star of the paper: one centre and 99 others. By Problem 13 the largest eigenvalue is √99 = 9.95. With β = 0.016 the critical cure rate is δ = 0.016 · 9.95 = 0.159. The paper says "approximately 0.16" ✓. What did the older rule say, which uses the average? The star has 99 connections, so 198 ends for 100 computers, and ⟨k⟩ = 1.98. The older rule gives δ = 0.016 · 1.98 = 0.032. *With δ = 0.1 it would have given the all-clear, and in the model the virus would have stayed for ever:* not in all computers, but always in some.

**Work it.** (a) Show that a ring of five computers has $$\lambda_1 = 2$$, and that a star with four ends has it too. (b) β = 0.11 and δ = 0.2. Does the virus die out in these two networks? What does the rule with the average say in each case? (c) Derive the equation above from the exact chance that computer i is spared by all its neighbours. In which direction is the simplified equation wrong? Can you still trust the all-clear? (d) The paper writes about its star, with β = 0.016:

> For δ < 0.16, there is no epidemic.

Is this right?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) In the ring every row has the sum 2, so (1, 1, 1, 1, 1) has the eigenvalue 2. None can be larger: take the largest entry of an eigenvector. After the machine it is a sum of only two entries, so it is at most twice as large. In the star, (2, 1, 1, 1, 1) becomes (4, 2, 2, 2, 2), so 2 is an eigenvalue. By Problem 13 (e) the others are −2 and 0, so none is larger.

(b) The largest eigenvalue of S is 1 − 0.2 + 0.11 · 2 = 1.02 in both. The virus stays. The rule with the average says for the ring: 0.11 · 2 = 0.22 > 0.2, it stays, which is right. For the star: 0.11 · 1.6 = 0.176 < 0.2, it dies out. That is wrong. *When all have the same number of neighbours, the average is enough. As soon as they differ, it is too optimistic.*

(c) The chance to be spared by all neighbours is the product of the $$(1 - \beta p_j)$$. The authors use $$(1 - a)(1 - b) \approx 1 - a - b$$. The missing part ab is positive, so in truth more computers are spared than in the simplified equation. The simplified equation *overestimates* the virus. If it dies out even there, it dies out in the exact equation as well. So you can trust the all-clear. (The authors do not mention this. They only say "approximation".) In the other direction it is less clear: if the simplified numbers grow without end, the true ones cannot, because they never go above 1.

(d) No, it is the other way round. A small δ means a slow cure. The virus dies out for δ *above* 0.16. Two lines later the paper itself says that for δ < 0.16 the number becomes stable, so the virus stays. A slip of the pen, and it stands exactly at the sentence that a hurried reader would copy.

</details>

**What came out.** The authors tried it on a map of the Internet with 10,900 nodes. Its largest eigenvalue is 58.7, although a node has fewer than six connections on average. With β = 0.001 the border should be at δ = 0.0587. In the simulation the virus stayed at δ = 0.05, and at 0.07 it had disappeared after about 600 steps.

**Read closely.** One sentence of the paper goes a step too far:

> It is easily shown that, in a homogeneous or random network, the largest eigenvalue of the adjacency matrix is ⟨k⟩.

If all nodes have exactly k neighbours, it is true, and you have just shown it. In a *random* network the numbers of neighbours differ. Then the largest eigenvalue is always larger than the average. A random network like the one in their third figure, built for this lesson with 1,000 nodes and ⟨k⟩ = 3.98, has the largest eigenvalue 5.2, a third more. With 20.5 neighbours on average it is 21.4, and there the sentence is nearly right. *"Easily shown" is a place at which you should take up your pencil.*

**Four things for a reader.** First, when a paper about a network speaks of "the largest eigenvalue", read it as "how well do the well connected ones hang together". Second, look for the step in which something is made linear, here (1 − a)(1 − b), and ask in which direction it errs. Third, an eigenvalue below 1 gives an all-clear for the end. For the way there, calculate the first steps. A symmetric table only promises that the length falls, and not that the number of cases does. Fourth, test every "smaller than" with an extreme case. If nobody is ever cured, δ = 0, can the virus then die out?

## In code

Optional. Nothing later depends on it.

The program finds the largest eigenvalue of a network by repeating the machine. It adds I first, so that the eigenvalue −λ of a star does not disturb. Then it lets the exact equation (6) of the paper run on the star with 100 computers.

```python
import math


def times(a, x):
    return [sum(p * q for p, q in zip(row, x)) for row in a]


def star(ends):
    """One centre, connected to every end, and nothing else."""
    n = ends + 1
    return [[int((i == 0) != (j == 0)) for j in range(n)] for i in range(n)]


def ring(n):
    near = (1, n - 1)
    return [[int((i - j) % n in near) for j in range(n)] for i in range(n)]


def largest(a, rounds=500):
    """The largest eigenvalue of a network: repeat A + I, watch the growth."""
    x = [1.0] * len(a)
    for _ in range(rounds):
        y = [p + q for p, q in zip(times(a, x), x)]
        size = math.sqrt(sum(v * v for v in y))
        x = [v / size for v in y]
    return sum(p * q for p, q in zip(times(a, x), x))


def spread(a, beta, delta, steps):
    """Equation (6) of the paper: the expected number of infected computers."""
    linked = [[j for j, v in enumerate(row) if v] for row in a]
    p = [1.0] * len(a)
    for _ in range(steps):
        spared = [math.prod(1 - beta * p[j] for j in near) for near in linked]
        p = [1 - ((1 - q) * z + delta * q * z + delta * q * (1 - z) / 2)
             for q, z in zip(p, spared)]
    return sum(p)


if __name__ == "__main__":
    big = star(99)
    print(f"star of 100: largest eigenvalue {largest(big):.3f}")
    print("critical delta for beta = 0.016:", round(0.016 * largest(big), 3))
    for delta in (0.08, 0.12, 0.16, 0.20, 0.24):
        after = [spread(big, 0.016, delta, t) for t in (10, 100, 500)]
        print(f"delta {delta:.2f}  infected after 10, 100, 500 steps:",
              *(f"{v:6.2f}" for v in after))
    for name, a in (("star of 5", star(4)), ("ring of 5", ring(5))):
        links = sum(map(sum, a)) / len(a)
        print(f"{name}: average links {links:.1f}, eigenvalue {largest(a):.3f}")
```

It prints:

```text
star of 100: largest eigenvalue 9.950
critical delta for beta = 0.016: 0.159
delta 0.08  infected after 10, 100, 500 steps:  47.48  13.18  13.12
delta 0.12  infected after 10, 100, 500 steps:  32.44   5.65   5.47
delta 0.16  infected after 10, 100, 500 steps:  22.03   1.27   0.21
delta 0.20  infected after 10, 100, 500 steps:  14.86   0.08   0.00
delta 0.24  infected after 10, 100, 500 steps:   9.93   0.00   0.00
star of 5: average links 1.6, eigenvalue 2.000
ring of 5: average links 2.0, eigenvalue 2.000
```

For δ = 0.08 and 0.12 the virus stays, for 0.20 and 0.24 it is gone after 500 steps. At the border, 0.16, it dies out, but extremely slowly. This too stands in the paper.

**Your turn.** Eight computers are connected like this: AB, AC, AD, BC, CD, DE, EF, EG, EH. You have one licence for a protection program that takes a computer out of the spreading. Which one should get it? Guess first. Then remove each one in turn and calculate the largest eigenvalue of what is left.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
NAMES = "ABCDEFGH"
LINKS = "AB AC AD BC CD DE EF EG EH".split()


def table(names, links):
    both = links + [link[::-1] for link in links]
    return [[int(i + j in both) for j in names] for i in names]


print(f"all eight: {largest(table(NAMES, LINKS)):.3f}")
for gone in NAMES:
    rest = NAMES.replace(gone, "")
    count = sum(gone in link for link in LINKS)
    value = largest(table(rest, LINKS))
    print(f"without {gone} ({count} links): {value:.3f}")
```

```text
all eight: 2.703
without A (3 links): 2.101
without B (2 links): 2.369
without C (3 links): 2.101
without D (3 links): 2.000
without E (4 links): 2.562
without F (1 links): 2.675
without G (1 links): 2.675
without H (1 links): 2.675
```

E has the most connections, four. But three of them are dead ends. If you protect E, the eigenvalue falls only from 2.70 to 2.56. The best choice is D, with three connections, because D holds the dense part together: 2.00. *Counting connections is not enough. The eigenvalue asks how well your neighbours are connected, and their neighbours too.*

</details>
