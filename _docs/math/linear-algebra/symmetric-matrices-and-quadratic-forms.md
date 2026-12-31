---
title: "Symmetric Matrices and Quadratic Forms"
description: "A floor lamp with two joints passes the test of each joint and falls over in the first night. You learn to see the whole surface behind a formula with squares: bowl, hill, saddle or gutter, and in which directions it bends most and least. With that you find the longest way across a search area, see why a steel angle gives way diagonally, and know when a cautious step-by-step search for the best setting stops at the wrong place. In the paper a learning machine gets stuck on saddles, and a well-known method runs straight into them."
level: Advanced
time: 4 h
math: true
prereqs:
  - /math/linear-algebra/eigenvalues-and-eigenvectors/
  - /math/linear-algebra/change-of-basis/
  - /math/linear-algebra/orthogonality-and-least-squares/
next:
  - /math/linear-algebra/the-singular-value-decomposition/
---

## The problem

A designer has built a floor lamp from two rods. The lower one stands on the base, the upper one stands on the lower one. In each of the two joints sits a spring that pulls the rod upright again. The weights of the rods and of the shade pull the other way.

Before the lamp is sold, a tester pushes it:

- One hand holds the upper rod upright the whole time. The other hand tilts the lower rod by a small angle and lets it go. It swings back.
- Now one hand holds the lower rod the whole time, and the upper one is tilted and let go. It swings back as well.

Both joints pass. In the first night, in the shop window, the lamp falls over. Nobody has touched it.

For small angles, the energy of a lamp like this is always a sum of squares and a product. With x for the lean of the lower rod and y for that of the upper rod, in degrees and in suitable units, it is here

$$E = 7x^2 - 8xy + y^2$$

Where E is positive, you must put in work to bring the lamp there. Where E is negative, the lamp gives energy away. It goes there by itself. Only if E is positive for *every* lean does a free lamp come back from each small push.

**Why did the tester not see it? In which direction does the lamp fall? And how do you test so that nothing can hide?**

A sum like this, in which each term has the degree two, is called a **quadratic form**. It describes springs and stresses, errors and risks, and the shape of every smooth valley near its deepest point. So the question is not only about lamps.

## Building the idea

### Step 1: Look in all directions

The tester has put in x = 1, y = 0 and got E = 7. Then x = 0, y = 1, and E = 1. Both are positive. Now put in other mixtures:

| lean (x, y) | E |
| --- | --- |
| (1, 0) | 7 |
| (0, 1) | 1 |
| (1, 1) | 7 − 8 + 1 = 0 |
| (1, 2) | 7 − 16 + 4 = −5 |
| (1, −1) | 7 + 8 + 1 = 16 |

*There it is.* If the lower rod leans by one degree and the upper one by two, in the same direction, the energy is −5. This is just how a lamp falls: it folds.

Do you have to try all sizes too? No. Lean twice as far, (2, 4), and every term is four times as large: E = −20. **The sign depends only on the direction.** So it is enough to walk once around a circle.

{% include figure.html name="qf-round" caption="The energy on a walk around the circle of all directions. The tester has looked at two places only. Between them it goes below zero." %}

The guilty term is −8xy, the **mixed term**. On the two axes it is 0, so whoever tests each joint alone never sees it. *A test of each part by itself says nothing about what the parts do together.*

### Step 2: A table for the form

The mixed term is the trouble. Could you choose other directions in which there is none? For this, write the form with a matrix. Put 7 and 1 on the diagonal, and share the −8 fairly between the two other places:

$$E = \begin{pmatrix} x & y \end{pmatrix}\begin{pmatrix} 7 & -4 \\ -4 & 1 \end{pmatrix}\begin{pmatrix} x \\ y \end{pmatrix} = \mathbf x^{\mathsf T}A\,\mathbf x$$

Multiply out: 7x² − 4xy − 4yx + y² ✓. You could also have written −8 and 0 or −5 and −3. The form would be the same. But only with equal halves is the table equal to its own transpose, $$A^{\mathsf T} = A$$. Such a matrix is called a **symmetric matrix**. There is exactly one for each form. *So always share the mixed term in halves.* The reason comes at once: symmetric tables have a gift that the others lack.

### Step 3: Turn the axes until the mixed term is gone

Look for the eigenvectors, as in lesson 12.11. Trace 8, determinant 7 − 16 = −9:

$$\lambda = 9 \quad\text{and}\quad \lambda = -1$$

*For 9:* the first row of A − 9I is (−2, −4), so the arrow is (2, −1). *For −1:* the first row is (8, −4), so the arrow is (1, 2).

Now look at the two arrows: 2 · 1 − 1 · 2 = 0. **They stand at right angles.** That is the gift. In lesson 12.11 you proved it for symmetric tables with different eigenvalues, and now it pays.

So take these two as new axes. Turn the paper, nothing is bent or slanted. Let u be the address along (2, −1) and v the address along (1, 2), both measured with arrows of length 1:

$$u = \frac{2x - y}{\sqrt5} \qquad v = \frac{x + 2y}{\sqrt5}$$

In these axes A only stretches: u by 9, v by −1. The arrow with the address (u, v) becomes the one with the address (9u, −v). The form is the dot product of the two, and in a net of unit arrows at right angles you calculate a dot product as always: u · 9u + v · (−v). So

$$E = 9u^2 - v^2$$

*The mixed term is gone.* Now everybody sees what is going on. Along u the energy rises steeply. Along v it falls. *Test:* the lean (1, 2) has u = 0 and v = 5/√5 = √5, so E = −5 ✓. The lean (1, 0) has u = 2/√5 and v = 1/√5, so E = 36/5 − 1/5 = 7 ✓.

{% include figure.html name="qf-turn" caption="Lines of equal energy of the lamp. In the old axes they seem to lie crooked. In the axes u and v they lie straight. Along u it goes up, along v it goes down." %}

This works for every symmetric matrix of any size (proof below):

> **Every symmetric matrix has a net of eigenvectors that stand at right angles, and all its eigenvalues are real.**

This is called the **spectral theorem**. Write the eigenvectors, of length 1, as the columns of Q. Then Q is an orthogonal matrix, its inverse is its transpose (lesson 12.10), and

$$\begin{aligned} &A = QDQ^{\mathsf T} \\[4pt] &\mathbf x^{\mathsf T}A\,\mathbf x = \lambda_1u_1^2 + \lambda_2u_2^2 + \dots \end{aligned}$$

There is a second way to write the same thing. The projection onto the line of a unit arrow $$\mathbf q$$ is the table $$\mathbf q\mathbf q^{\mathsf T}$$ (lesson 12.13). So A is a sum of shadows, each with its own weight:

$$A = \lambda_1\mathbf q_1\mathbf q_1^{\mathsf T} + \lambda_2\mathbf q_2\mathbf q_2^{\mathsf T} + \dots$$

*Take this apart, change the weights as you like, and put it together again.* In this way you get powers, roots and inverses of A without any other calculation (Problem 2).

### Step 4: Bowl, hill, saddle, gutter

With $$\lambda_1u^2 + \lambda_2v^2$$ there are only a few possible landscapes, and the signs decide which.

- **Both positive: a bowl.** The form is above 0 everywhere except at the point 0. It is called **positive definite**. A ball in it comes to rest in the middle. The lines of equal height are ellipses.
- **Both negative: a hill.** *Negative definite.* The same upside down.
- **One of each: a saddle.** The form is called **indefinite**. Up in one direction, down in the other. The lines of equal height are hyperbolas, and two straight lines at the height 0.
- **One is 0: a gutter.** Along one direction nothing changes at all. If the other is positive, the form is never negative. It is called **positive semidefinite**. (If both are 0, the table is 0 and everything is flat.)

{% include figure.html name="qf-shapes" caption="The four landscapes, seen from above as lines of equal height. Solid lines lie above zero, dashed ones below." %}

The lamp stands on a saddle. *It is an equilibrium, but one on which nothing can stay.*

**How narrow is the bowl?** Take the line of the height 1. On the first axis $$\lambda_1u^2 = 1$$, so $$u = 1/\sqrt{\lambda_1}$$. **The half-axes of the ellipse are 1 over the root of the eigenvalues.** *A large eigenvalue means steep, and steep means that you are soon at the height 1. So the large eigenvalue belongs to the short axis.* This is mixed up more often than anything else here.

**What is the steepest direction?** Take only arrows of length 1, so $$u^2 + v^2 = 1$$. Then $$\lambda_1u^2 + \lambda_2v^2$$ is a weighted mean of the two eigenvalues. It can never be larger than the largest or smaller than the smallest:

$$\lambda_{\min}\,\lvert\mathbf x\rvert^2 \le \mathbf x^{\mathsf T}A\,\mathbf x \le \lambda_{\max}\,\lvert\mathbf x\rvert^2$$

And both ends are reached, along the eigenvectors. *So the eigenvalues are the answer to the question of the lamp.* The tester wanted to know the worst that can happen. It is the smallest eigenvalue, −1, and the direction is its arrow. The numbers 7 and 1 of the two tests lie somewhere between −1 and 9. They have to, and they say nothing about the ends.

### Step 5: Two quick tests

Often you only want to know whether it is a bowl. For that you need no eigenvalues.

**With two letters.** The determinant is the product of the eigenvalues. If it is negative, the signs are different: a saddle. If it is positive, they agree, and the corner a tells you which sign it is. For the table with the rows (a, b) and (b, c):

> **Positive definite exactly when a > 0 and ac > b².**

For the lamp: 7 · 1 = 7 < 16. A saddle. *The mixed term may be there, but not too large.* It must stay below what the two others can hold together.

**With more letters: complete the squares.** You know this from lesson 1.8. Do it for one letter after the other:

$$\begin{aligned} 7x^2 - 8xy + y^2 &= 7\big(x - \tfrac47y\big)^2 - \tfrac{16}7y^2 + y^2 \\ &= 7\big(x - \tfrac47y\big)^2 - \tfrac97y^2 \end{aligned}$$

A sum of squares with the numbers 7 and −9/7 in front. The minus shows the saddle. Now bring the table to staircase form, as in lesson 12.6: the second row plus 4/7 of the first gives (0, 1 − 16/7) = (0, −9/7). *The pivots are the same numbers.* So the staircase completes the squares for you, for any number of letters:

> **A symmetric matrix is positive definite exactly when the staircase, without swapping rows, shows only positive pivots.**

The pivots are not the eigenvalues. Here they are 7 and −1.29 in place of 9 and −1. But the *signs* agree in number: as many positive pivots as positive eigenvalues, and as many negative ones. (This holds as long as no pivot on the way is 0. With two letters the determinant shows it. For more letters it is called Sylvester's law, and below we prove only the most important case, the bowl.) That is all that you need for the shape.

**For free: $$A^{\mathsf T}\!A$$.** Every table of this kind gives a form that is never negative, because

$$\mathbf x^{\mathsf T}A^{\mathsf T}\!A\,\mathbf x = \lvert A\mathbf x\rvert^2$$

So every sum of squared errors from lesson 12.13 is a bowl or, if the columns are dependent, a gutter. *Least squares never has a saddle.* That is one reason why everybody likes it. And the largest value of this form on the circle tells how much A can stretch an arrow. Lesson 12.15 begins there.

### Step 6: Every smooth landscape is a form near a flat place

You are at a place where a landscape is flat, a top, a bottom, or something else. Lesson 11.4 says for one letter: near there the function is its height plus ½ times the second derivative times the square of the way. With two letters it is the same. The second derivative becomes a table H, and near the flat place

$$f \approx \text{height} + \tfrac12\,\mathbf x^{\mathsf T}H\,\mathbf x$$

H is symmetric. In Stage 13 it gets its name, the Hessian, and you learn to calculate it. But you can already read it.

**One knob at a time.** A baker looks for the best bread. There are two knobs, temperature and time. The guests give points, and near the present setting it is (the baker does not know this)

$$\text{points} = 90 - 3x^2 + 8xy - 3y^2$$

The baker turns up the temperature by one step: 87 points. Down: 87. Back, and now the time: 87 in both directions. "Every change makes it worse. I have found the best setting." But hotter *and* longer at the same time gives 90 − 3 + 8 − 3 = **92 points**. *The baker stands on a* **saddle point** *and takes it for a summit.* The table with the rows (−3, 4) and (4, −3) has the eigenvalues 1 and −7, and the arrow for the 1 is (1, 1).

If you search by changing one thing at a time, you walk only along the axes. Whenever two things influence each other, you must also try them together.

**How a search crawls.** In lesson 9.3 a machine learned two numbers, and its error was a valley with the second derivatives 8, 6, 6, 8. The sum and the difference of the two numbers ran by themselves, one with 14 and one with 2. *Those were the eigenvalues, and the sum and the difference were the eigenvectors (1, 1) and (1, −1).* Now you can do this for any valley. If you always go k times the slope downhill, the part along each eigenvector is multiplied by 1 − kλ in every step. So the largest eigenvalue limits k (below 2/λ), and the smallest one decides how long you need. Their ratio, 7 here, is again called the condition number. With a ratio of 1,000 the valley is a gorge, and you bounce from wall to wall while you hardly move along the river.

Now bend a landscape yourself. Try to hide a saddle behind two good tests.

{% include viz.html type="function-plot" family="landscape" caption="Lines of equal height for ax² + 2bxy + cy². Solid lines are above zero, dashed ones below. The two arrows are the own directions. Keep a and c positive and make b larger, until the bowl tears open." %}

## Where the formula comes from

**Only one symmetric table.** On the diagonal stand the numbers of x² and y². The two places beside it must add up to the number of xy, and in a symmetric table they are equal. So each is half of it.

**The spectral theorem.** Lesson 12.11 proved that eigenvectors for different eigenvalues stand at right angles. But are there always enough of them? The proof is a walk over a sphere.

*Find the first one.* Look at all arrows of length 1. Somewhere on this sphere the form $$\mathbf x^{\mathsf T}A\mathbf x$$ has its largest value. Call the arrow $$\mathbf q$$ and the value λ. Take any arrow $$\mathbf w$$ of length 1 at a right angle to $$\mathbf q$$ and walk along the great circle from $$\mathbf q$$ towards it: $$\mathbf q\cos t + \mathbf w\sin t$$. The form on this walk is

$$\begin{aligned} \lambda\cos^2 t &+ 2\,(\mathbf w\cdot A\mathbf q)\sin t\cos t \\ &+ (\mathbf w\cdot A\mathbf w)\sin^2 t \end{aligned}$$

(Here the symmetry was used: $$\mathbf q\cdot A\mathbf w = \mathbf w\cdot A\mathbf q$$.) At t = 0 it has its largest value, so its derivative there is 0. The derivative is $$2\,\mathbf w\cdot A\mathbf q$$. So $$A\mathbf q$$ stands at right angles to *every* arrow that stands at right angles to $$\mathbf q$$. Then it can only point along $$\mathbf q$$ itself: $$A\mathbf q = \lambda\mathbf q$$. *At the highest point of the sphere sits an eigenvector.*

*Then go on.* If $$\mathbf w$$ stands at a right angle to $$\mathbf q$$, so does $$A\mathbf w$$, since $$\mathbf q\cdot A\mathbf w = A\mathbf q\cdot\mathbf w = \lambda\,\mathbf q\cdot\mathbf w = 0$$. So A leaves everything at right angles to $$\mathbf q$$ among itself. Look for the largest value there, and you find the second eigenvector, at a right angle to the first. After n steps the net is complete. All eigenvalues are values of the form, so they are real.

(That a largest value exists needs a word. The sphere is closed and bounded, and the form is continuous. Lesson 8.9 had this theorem for a stretch of the number line, and it holds here too.)

**Why the pivots decide.** Completing the squares writes the form as

$$p_1(x + \dots)^2 + p_2(y + \dots)^2 + \dots$$

where each bracket holds only its own letter and later ones. If all p are positive, the form is never negative, and 0 only if every bracket is 0. The last bracket is just the last letter, so it is 0, then the one before it, and so on: only at $$\mathbf 0$$. If some p is 0 or negative, take the first such p. Choose the later letters 0, its own letter 1, and those before it so that their brackets vanish. There the form has the value p, so it is not positive definite.

**The far-out test of lesson 5.12, now with a proof.** The curve is Ax² + Bxy + Cy² + Dx + Ey + F = 0. Its table has the rows (A, B/2) and (B/2, C). The determinant is AC − B²/4, so

$$B^2 - 4AC = -4\det = -4\,\lambda_1\lambda_2$$

Turn the axes. The curve becomes $$\lambda_1u^2 + \lambda_2v^2$$ plus terms with u, v and a number.

- *Same signs, B² − 4AC < 0.* Complete both squares. That moves the centre and leaves $$\lambda_1u^2 + \lambda_2v^2 = K$$. It is an ellipse, or for the wrong K a single point or nothing.
- *Different signs, B² − 4AC > 0.* The same steps give a hyperbola, or for K = 0 two crossing lines.
- *One of them 0, B² − 4AC = 0.* Only one square is there. If the other letter still appears in the first degree, it is a parabola. If not, you get two parallel lines, one line, or nothing.

A view from far away has become a proof. And because the determinant does not change when you turn the axes, the test gives the same answer to everybody, however they hold the paper.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Three questions carry you through. Where is the mixed term? Share it in halves. In which directions does the table only stretch? They stand at right angles, and there the form is λ₁u² + λ₂v². What do the signs say? Two pluses are a bowl. If you have forgotten a rule, take x² + y² and x² − y² and look what it says there.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The kayak in the fog

A kayak with a broken paddle drifts in the fog. The coast guard has calculated wind and current, and the computer reports the region in which the boat is with a chance of about 95 per cent. In kilometres, x to the east and y to the north, from the most likely point:

$$5x^2 + 4xy + 8y^2 \le 36$$

A helicopter shall fly over it in straight, parallel lines.

**Asked.** What does this region look like? In which direction should the lines run? How large is it, and how far does it reach to the east?

**Plan.** Share the mixed term, find the eigenvalues and arrows, read off the half-axes.

**Work.** The table has the rows (5, 2) and (2, 8). Trace 13, determinant 36: λ = 9 and λ = 4. Both are positive, so the region is an ellipse.

*For 4:* the first row of A − 4I is (1, 2), so the arrow is (2, −1). *For 9:* the first row is (−4, 2), so the arrow is (1, 2). Right angle: 2 − 2 = 0 ✓.

In the axes u along (2, −1) and v along (1, 2) the region is

$$4u^2 + 9v^2 \le 36$$

On the u axis 4u² = 36, so u = 3. On the v axis 9v² = 36, so v = 2. *The region is 6 kilometres long and 4 wide. The long axis belongs to the small eigenvalue.* It points 2 to the east for 1 to the south.

*The lines* run along the long axis, so that the helicopter has to turn as rarely as possible.

*The area* of an ellipse is π times both half-axes (lesson 10.11): 6π = 18.8 square kilometres. In general it is π · 36/√(4 · 9), and 4 · 9 is the determinant. So you do not even need the eigenvalues for it.

*To the east.* Here a trap waits. Put y = 0: 5x² = 36, so x = 2.68. *But this is only the way from the centre straight to the east.* The easternmost point lies a little to the south. How do you find it? Complete the square in y:

$$8\big(y + \tfrac14x\big)^2 + \big(5 - \tfrac12\big)x^2 \le 36$$

The bracket is 0 at best. Then 4.5x² = 36, so x = √8 = **2.83** kilometres.

{% include figure.html name="qf-kayak" caption="The search area. The long axis runs to the south-east. The easternmost point lies lower than the centre." %}

**Close.** *Check:* the end of the long axis is 3 · (2, −1)/√5 = (2.683, −1.342). Put in: 5 · 7.2 + 4 · (−3.6) + 8 · 1.8 = 36 − 14.4 + 14.4 = 36 ✓.

*Take home the difference between the cut and the shadow.* "How far to the east, if I do not go north or south?" gives 2.68. "How far to the east at all?" gives 2.83. Without a mixed term, so with an ellipse that lies straight along the axes, they are the same. With a slim, slanted one they can be ten times apart. In statistics both are called "the uncertainty of x", and people mix them up all the time. The first holds only if you know y exactly.

### Example 2: Your move. Which spring saves the lamp?

Back to the lamp. Its energy consists of three parts:

$$E = p\,x^2 + h\,(y - x)^2 - 3y^2$$

The number p says how strongly the lower rod is held: its spring, minus what the weights pull. The number h is the spring in the upper joint, which feels only the *difference* of the two angles. The last term is the weight of the upper rod with its shade. At present p = 3 and h = 4.

- (a) Show that this gives the form of the opening.
- (b) The designer orders a spring twice as strong for the upper joint, h = 8. "That is where it folds." Does it help? Calculate the determinant for p = 3 and *any* h.
- (c) Leave h = 4. From which p on is the lamp stable?
- (d) What does the lamp do exactly at this p? In which direction?
- (e) The designer takes p = 20 to be safe. The tests of the single joints now give 24 and 1. How large is the smallest resistance really, and in which direction?
- (f) Could the lamp also be saved with p = 3 and a rod without any joint in the middle? What does that say about (b)?

<details class="check" markdown="1">
<summary>Part (a): the form</summary>

3x² + 4(y² − 2xy + x²) − 3y² = 7x² − 8xy + y² ✓.

</details>

<details class="check" markdown="1">
<summary>Part (b): a stronger spring in the upper joint</summary>

In general the form is (p + h)x² − 2h xy + (h − 3)y². The determinant is

$$\begin{aligned} &(p + h)(h - 3) - h^2 \\ &\quad = ph - 3p - 3h \end{aligned}$$

For p = 3 this is 3h − 9 − 3h = −9. *Always −9, whatever h is.* The lamp stands on a saddle, with the weakest spring and with the strongest in the world. The designer's money is wasted.

With h = 8 the two single tests are better than before, 11 and 5. *So the tester would be even more satisfied, and the lamp would still fall.*

</details>

<details class="check" markdown="1">
<summary>Part (c): the lower spring</summary>

With h = 4 the determinant is 4p − 12 − 3p = p − 12. The corner p + 4 is positive. So the lamp is stable for **p > 12**, four times as much as now. The help must come from the *lower* joint.

</details>

<details class="check" markdown="1">
<summary>Part (d): exactly at the limit</summary>

For p = 12: 16x² − 8xy + y² = (4x − y)². *A gutter.* Along the direction (1, 4) the energy is 0. If the upper rod leans four times as far as the lower one, no force acts at all. The lamp stays wherever you put it on this line, and a breath of air decides.

The limit case always looks like this: one eigenvalue passes through 0, and its arrow tells you how the thing is going to fail. Engineers look for this arrow before they build.

</details>

<details class="check" markdown="1">
<summary>Part (e): the smallest resistance</summary>

The table has the rows (24, −4) and (−4, 1). Trace 25, determinant 8:

$$\lambda = \frac{25 \pm \sqrt{625 - 32}}2 = 24.68 \ \text{and}\ 0.32$$

The smallest resistance is 0.32, only a third of the smaller single test. For the arrow: (24 − 0.32)x = 4y, so y = 5.9x. *The lamp now comes back, but slowly and with a long swing, when it folds in this direction.* With p = 20 in place of 12 you feel safe. In the weakest direction that has brought only 0.32.

</details>

<details class="check" markdown="1">
<summary>Part (f): one stiff rod</summary>

Without the joint, y = x always. Then E = 3x² − 3x² = 0. The lamp would stay where you put it, and not come back. *An infinitely strong upper spring is just this stiff rod.* So with p = 3 even the best joint only reaches the limit and never gets beyond. The problem was in the foot all the time and showed itself in the middle.

For p > 3 there is hope: the determinant h(p − 3) − 3p is positive for h > 3p/(p − 3). With p = 6, for example, h must be above 6.

</details>

### Example 3: Off the usual path. The knot that cannot be welded

An artist wants a climbing sculpture for a playground. Its knots each join four straight tubes. For the looks, the angle between any two tubes of a knot shall be 115°. The drawing goes to a workshop.

**The wrong turn.** The welder is careful and tests the drawing before cutting. *Two tubes at 115°:* no problem. *Three tubes, each two at 115°:* the largest angle that three directions can have with each other is 120°, as in a flat star. 115° is less, so it works, and a small model of wire confirms it. *Any three of the four are fine.* "Then four are fine as well." The tubes are cut. The first three are welded. The fourth fits nowhere.

**What went wrong.** All pairs were tested and all triples, but not the four together. Take arrows of length 1 along the tubes. All their dot products are c = cos 115° = −0.4226. Now look at the sum of all four arrows. Its squared length is a sum of 16 dot products, four of an arrow with itself and twelve of two different ones:

$$\begin{aligned} \lvert\mathbf a + \mathbf b + \mathbf c + \mathbf d\rvert^2 &= 4 + 12\cdot(-0.4226) \\ &= -1.07 \end{aligned}$$

*A squared length cannot be negative.* So there are no such arrows, neither in space nor in a space with a hundred directions. For three arrows the same sum is 3 + 6 · (−0.4226) = 0.46. That is why nobody noticed.

**How to notice.** Write all dot products into a table:

$$G = \begin{pmatrix} 1 & c & c & c \\ c & 1 & c & c \\ c & c & 1 & c \\ c & c & c & 1 \end{pmatrix}$$

If the arrows are the columns of B, then $$G = B^{\mathsf T}\!B$$, and such a table is always positive semidefinite (Step 5). So *whenever somebody hands you a table of dot products, cosines or correlations, check its smallest eigenvalue.* If it is negative, no things exist that have these numbers. It happens often when each number was estimated by itself.

**The right way.** Find the eigenvalues of G. The arrow (1, 1, 1, 1) becomes (1 + 3c) times itself. An arrow with the sum 0, such as (1, −1, 0, 0), becomes (1 − c) times itself, and there are three independent ones of that kind. So:

$$\lambda = 1 + 3c \quad\text{and three times}\quad \lambda = 1 - c$$

The first is not negative as long as c ≥ −1/3. The angle with the cosine −1/3 is **109.5°**. More is impossible.

*And less, say 100°?* Then all eigenvalues are positive, 0.479 and three times 1.174. There are four arrows with these dot products. (Take $$B = \sqrt D\,Q^{\mathsf T}$$. Then $$B^{\mathsf T}\!B = QDQ^{\mathsf T} = G$$.) *But they are independent, since G has the rank 4. So they need a space with four directions.* On a playground there are only three. For three directions one eigenvalue must be exactly 0. So the only angle for four tubes in a knot is 109.5°, the angle of the methane molecule from lesson 12.2.

**Close.** The workshop could have saved the tubes with one line: 4 + 12c. *Pairs do not guarantee triples, and triples do not guarantee the whole.* It is the lesson of the lamp once more, one floor higher up. The test of the whole is the smallest eigenvalue, or the staircase. For G with c = −0.4226 it gives the pivots 1, 0.821, 0.381 and −2.46. The first three pass, and the fourth gives the alarm.

## What people get wrong

**Sharing the mixed term wrongly.** From 5x² + 4xy + 8y² somebody makes a table with 4 beside the diagonal. That belongs to 8xy. *How to notice:* put (1, 1) into the form and add up all entries of the table. Both must give the same, here 17.

**Reading the eigenvalues off an unsymmetric table.** The rows (5, 4) and (0, 8) give the same form, but have the eigenvalues 5 and 8 in place of 4 and 9, and the arrows are not at right angles. *How to notice:* compare the table with its transpose before you calculate anything.

**Giving the long axis to the large eigenvalue.** It is the other way round. *How to notice:* put a point into the form. If you can walk far without reaching the edge, it rises slowly there, so the eigenvalue is small.

**Believing positive numbers.** All four entries of the rows (1, 2) and (2, 1) are positive, and still (1, −1) gives 1 − 4 + 1 = −2. *How to notice:* compare ac with b². The entries themselves say nothing, apart from one thing: a zero or a minus *on the diagonal* means at once that it is not positive definite.

**Asking only for the determinant.** Two minuses make a plus. The hill −x² − y² has the determinant 1. With four letters the determinant can be positive although two directions go down. *How to notice:* look at all pivots, not at their product.

**Changing one thing at a time.** The baker, the tester, and everybody who optimises a setting with one knob after the other. *How to notice:* two knobs influence each other if the effect of the one depends on where the other stands. Then try the four corners too, and not only the cross.

**Taking a flat place for a goal.** Slope 0 only says that the place is flat. It may be a top, a bottom or a saddle, and in a landscape with many letters and no special order it is nearly always a saddle (see the paper below). *How to notice:* go a little way in several directions, also slanted ones, and look whether you come higher and lower.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Forms and tables.

- (a) Write the symmetric table of 3x² + 10xy + 3y².
- (b) Write the symmetric table of x² − y² + 2z² + 4xz − 6yz.
- (c) Which form belongs to the matrix with the rows (1, 7) and (−1, 2)? Which *symmetric* matrix has the same form?
- (d) Somebody calculates the eigenvalues of the unsymmetric matrix in (c) and finds complex numbers. "So this form turns." What do you say?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Rows (3, 5) and (5, 3).

(b) The numbers beside the diagonal are half of those in the form:

$$\begin{pmatrix} 1 & 0 & 2 \\ 0 & -1 & -3 \\ 2 & -3 & 2 \end{pmatrix}$$

(c) x² + 7xy − xy + 2y² = x² + 6xy + 2y². The symmetric matrix has the rows (1, 3) and (3, 2). *You get it by taking the mean of the matrix and its transpose,* $$\tfrac12(M + M^{\mathsf T})$$.

(d) A form cannot turn anything. It gives a number, a height. The eigenvalues of M tell what the *machine* M does. For the *form* only the symmetric table counts. Its determinant is 2 − 9 = −7, so it is a saddle.

**Check.** (b) At (1, 1, 1) the form gives 1 − 1 + 2 + 4 − 6 = 0. All entries of the table: 1 − 1 + 2 + 2 · (0 + 2 − 3) = 0 ✓.

**Answer:** (a) Rows (3, 5), (5, 3). (b) As above. (c) x² + 6xy + 2y², rows (1, 3), (3, 2). (d) The eigenvalues of an unsymmetric matrix say nothing about its form.

</details>

**2.** Let A have the rows (2, −2) and (−2, 5).

- (a) Write A as $$\lambda_1P_1 + \lambda_2P_2$$, where the P are the projections onto the two own directions.
- (b) Use (a) to write down $$A^{-1}$$ and $$A^3$$.
- (c) Find a symmetric S with S² = A. (You may leave roots in it.) Is there more than one?
- (d) Let B = A − 3I. Make a table $$\lvert B\rvert$$ from B by taking each eigenvalue without its sign. (You will need it for the paper.)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Trace 7, determinant 6: λ = 1 and λ = 6. The arrows are (2, 1) and (1, −2), at right angles ✓. The projections are the table of the products of the entries, divided by the squared length 5:

$$P_1 = \tfrac15\begin{pmatrix} 4 & 2 \\ 2 & 1 \end{pmatrix} \quad P_2 = \tfrac15\begin{pmatrix} 1 & -2 \\ -2 & 4 \end{pmatrix}$$

A = P₁ + 6P₂.

(b) *Just change the weights.* The inverse is P₁ + P₂/6, with the rows (24 + 1, 12 − 2)/30 and (12 − 2, 6 + 4)/30, so

$$A^{-1} = \tfrac16\begin{pmatrix} 5 & 2 \\ 2 & 2 \end{pmatrix} \qquad A^3 = \begin{pmatrix} 44 & -86 \\ -86 & 173 \end{pmatrix}$$

(For A³ it is P₁ + 216P₂.)

(c) S = P₁ + √6 · P₂. You may also take −1 or −√6, so there are four. Only one of them is positive definite.

(d) B has the eigenvalues −2 and 3 in the same directions. $$\lvert B\rvert$$ = 2P₁ + 3P₂, with the rows (11, −2)/5 and (−2, 14)/5.

**Check.** (a) First entry: (4 + 6)/5 = 2 ✓. Beside it: (2 − 12)/5 = −2 ✓. Last: (1 + 24)/5 = 5 ✓. (b) The determinant of A³ is 44 · 173 − 86² = 7612 − 7396 = 216 = 6³ ✓.

**Answer:** (a) A = P₁ + 6P₂. (b) As above. (c) P₁ + √6 · P₂, one of four. (d) Rows (2.2, −0.4), (−0.4, 2.8).

</details>

**3.** Bowl, hill, saddle or gutter? Decide as quickly as possible.

- (a) 2x² + 2xy + 2y²
- (b) x² + 6xy + 9y²
- (c) −x² + 4xy − 5y²
- (d) xy
- (e) 4x² + 4xy − y²
- (f) x² + y² + z² − 2xz

<details class="check" markdown="1">
<summary>Solution</summary>

(a) **Bowl.** a = 2 > 0, and 2 · 2 > 1².

(b) **Gutter.** It is (x + 3y)². Along (3, −1) nothing changes. (1 · 9 = 3².)

(c) **Hill.** The corner is −1 < 0, and the determinant 5 − 4 = 1 is positive, so both signs are minus.

(d) **Saddle.** The table has 0 on the diagonal and ½ beside it. The determinant is −¼. *With a 0 on the diagonal and a mixed term it is always a saddle.*

(e) **Saddle.** No calculation: x² has a plus and y² a minus. Along the axes it already goes up and down.

(f) **Gutter.** It is (x − z)² + y². Along (1, 0, 1) nothing changes. In the two other directions it goes up.

**Check.** (c) −(x − 2y)² − y² = −x² + 4xy − 4y² − y² ✓, two minuses.

**Answer:** (a) bowl, (b) gutter, (c) hill, (d) saddle, (e) saddle, (f) gutter.

</details>

**4.** True or false? All matrices here are symmetric. Give a reason or a counterexample.

- (a) If A is positive definite, all numbers on its diagonal are positive.
- (b) If all entries of A are positive, A is positive definite.
- (c) If A and B are positive definite, so is A + B.
- (d) If A and B are symmetric, so is AB.
- (e) If det A > 0, A is a bowl or a hill.
- (f) The largest eigenvalue is at least as large as the largest number on the diagonal.
- (g) If you add 5 to every number on the diagonal, every eigenvalue grows by 5.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *True.* Put in (1, 0, …, 0). The form gives the first number of the diagonal, and it must be positive. The same for the others.

(b) *False.* Rows (1, 2), (2, 1): the arrow (1, −1) gives −2.

(c) *True.* $$\mathbf x^{\mathsf T}(A + B)\mathbf x$$ is the sum of two positive numbers. (With eigenvalues you would have trouble to see it.)

(d) *False.* The transpose of AB is BA. Take A with the rows (1, 0), (0, 2) and B with (0, 1), (1, 0). AB has the rows (0, 1), (2, 0).

(e) *True for two letters, false in general.* For x² − y² − z² the determinant is +1, and it goes up in one direction and down in two.

(f) *True.* The number on the diagonal is the value of the form for an arrow of length 1. No such value is larger than the largest eigenvalue. *So the diagonal gives you a first estimate for free.*

(g) *True.* (A + 5I)**q** = λ**q** + 5**q**. The arrows stay the same. (That is what the k does in the ridge regression of lesson 12.13: it lifts every valley.)

**Check.** (f) For the lamp: 7 ≤ 9 ✓. And the smallest, −1, is at most 1 ✓.

**Answer:** True: (a), (c), (f), (g), and (e) only for two letters. False: (b), (d), and (e) in general.

</details>

**5.** The curve 2x² + 4xy − y² = 24.

- (a) What kind of curve is it? Use two different tests.
- (b) Turn the axes. Where are the points nearest to the centre?
- (c) Now let the curve be 2x² + 4xy + cy² = 24. For which c is it an ellipse? What happens exactly at the limit?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *The far-out test of lesson 5.12:* B² − 4AC = 16 + 8 = 24 > 0, a hyperbola. *The table:* rows (2, 2) and (2, −1), determinant −6 < 0, different signs, a hyperbola ✓.

(b) Trace 1, determinant −6: λ = 3 with the arrow (2, 1), and λ = −2 with the arrow (1, −2). So 3u² − 2v² = 24. The nearest points have v = 0: u² = 8, u = ±2.83. In the old axes ±√8 · (2, 1)/√5 = ±(2.53, 1.26).

(c) The determinant is 2c − 4. It is positive for **c > 2**, and then with the corner 2 > 0 it is an ellipse. For c = 2 the left side is 2(x + y)². The curve is x + y = ±√12, *two parallel lines*. If c grows slowly towards 2 and beyond, the two branches of the hyperbola stretch, become two straight lines, and then close far away to a very long ellipse.

**Check.** (b) 2 · 6.4 + 4 · 3.2 − 1.6 = 12.8 + 12.8 − 1.6 = 24 ✓.

**Answer:** (a) A hyperbola. (b) ±(2.53, 1.26). (c) For c > 2. At c = 2 two parallel lines.

</details>

### In the wild

**6.** *Why the shelf post gives way diagonally.* A post is made of angle steel: two flat legs in the shape of an L. How strongly a bar resists bending in the direction **n** (length 1) depends on the form $$\mathbf n^{\mathsf T}I\,\mathbf n$$. For a common size, with legs of 100 millimetres, the tables give, in cm⁴,

$$I = \begin{pmatrix} 177 & -104 \\ -104 & 177 \end{pmatrix}$$

The axes are parallel to the legs.

- (a) A builder looks up the resistance along both legs in the table and finds 177 each time. What is the smallest resistance, and in which direction?
- (b) The post is pushed exactly along one leg, with the force **f** = (0, −1). The bending is a multiple of $$I^{-1}\mathbf f$$. In which direction does the post really move?
- (c) Why does the minus sign beside the diagonal make sense? The entry there is the sum of x · y over all pieces of the steel, measured from the centre of gravity.
- (d) Two such bars are screwed back to back, one the mirror image of the other, so that the entries beside the diagonal cancel. What does that change?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Equal numbers on the diagonal, so the arrows are (1, −1) with 177 + 104 = 281 and (1, 1) with 177 − 104 = **73**. The post is weakest along the diagonal between the legs. *There it has only 41 per cent of the strength that the two numbers promise.* If it is loaded too heavily from above, it does not give way along one of the legs, but diagonally.

{% include figure.html name="qf-angle" caption="The L from above. The resistance is 177 along each leg. Along the diagonal it is only 73, and across it 281." %}

(b) The inverse has the rows (177, 104) and (104, 177), divided by the determinant. So $$I^{-1}\mathbf f$$ points along (−104, −177). For every 177 down it moves 104 to the side. *It moves not only in the direction in which you push.* That happens with every direction which is not an eigenvector. And along the leg it gives way more easily than the 177 promises. The determinant is 20,513, so it moves by 177/20,513 for each unit of force, as if the resistance were 116. The 177 holds only if a guide stops the movement to the side. *That is again the difference between the cut and the shadow in Example 1.*

(c) One leg lies along x: its far pieces have a large positive x and a small negative y. The other lies along y, with a large positive y and a small negative x. So nearly everywhere the product x · y is negative.

(d) The table of the pair has 0 beside the diagonal. So the legs are now own directions, and no weak diagonal is left. The table of each bar alone would add up to the rows (354, 0) and (0, 354). (Screwed together firmly, the pair is much stronger still across the common face, since in this direction the pieces lie farther from the common centre. Along the face nothing is gained, so the smallest resistance stays at 354.) For the price of a second bar you do not get twice the smallest resistance, but 354/73, nearly *five* times.

**Check.** (a) The trace 354 = 281 + 73 ✓.

**Answer:** (a) 73, along (1, 1). (b) Along (104, 177), so also sideways. (c) Most pieces have x and y with different signs. (d) No weak diagonal is left. The smallest resistance is nearly five times as large.

</details>

**7.** *How a phone finds a corner.* To join two photos into one, a phone looks for small places that it can recognise again. For a patch of the picture it takes at each pixel the slope of the brightness, g = (to the right, downwards). If you shift the patch by a small step **v**, the brightness of each pixel changes by about g · **v**, and the sum of the squares is

$$\begin{aligned} &E(\mathbf v) = \sum(\mathbf g\cdot\mathbf v)^2 = \mathbf v^{\mathsf T}M\,\mathbf v \\[4pt] &\text{with}\quad M = \sum\mathbf g\,\mathbf g^{\mathsf T} \end{aligned}$$

Three patches with four pixels each:

- *wall:* all slopes (0, 0)
- *edge of a roof:* (1, 2), (2, 4), (2, 4), (1, 2)
- *chimney:* (3, 1), (3, 1), (−1, 2), (−1, 2)

The landscape E tells the phone what it can do with the patch.

- (a) Calculate M and its eigenvalues for each.
- (b) What does each landscape E say about recognising the patch again?
- (c) Roots are slow. Many programs calculate det M − 0.05 · (trace M)² instead. What does it give here, and why does it work?
- (d) A trainee takes only the trace, "the total strength of the slopes". What goes wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *Wall:* M = 0, both eigenvalues 0. *Edge:* squares 1 + 4 + 4 + 1 = 10, products 2 + 8 + 8 + 2 = 20, squares 4 + 16 + 16 + 4 = 40. Rows (10, 20), (20, 40), eigenvalues 0 and 50. *Chimney:* 9 + 9 + 1 + 1 = 20, then 3 + 3 − 2 − 2 = 2, then 1 + 1 + 4 + 4 = 10. Rows (20, 2), (2, 10). Trace 30, determinant 196, eigenvalues 15 ± √29 = 20.4 and 9.6.

(b) *Wall: flat.* You can shift it as you like and nothing changes. You will never find it again. *Edge: a gutter.* Along (2, −1), so along the edge, nothing changes. You know at which height of the roof you are, but not at which place along it. *Chimney: a bowl.* Each shift changes the picture. This patch can be found again exactly.

*A corner is a place where the smallest eigenvalue is large.*

(c) Wall 0. Edge: 0 − 0.05 · 2500 = −125. Chimney: 196 − 0.05 · 900 = 151. The determinant is large only if *both* eigenvalues are, and the trace subtracts something if one of them dominates. So: about 0 means flat, clearly negative an edge, clearly positive a corner. Without a single root.

(d) Edge 50, chimney 30. The trainee's phone would take the edge for the best place, and the panorama would slide along the roof.

**Check.** (a) Edge: (10, 20) · (2, −1) = 0 ✓.

**Answer:** (a) 0 and 0, then 50 and 0, then 20.4 and 9.6. (b) Not at all, only across the edge, exactly. (c) 0, −125, 151. (d) The edge would win.

</details>

**8.** *Ice cream and soup.* A stand can sell ice cream or soup, or divide its space. On average both bring in the same. But the takings go up and down. On four typical days they lie away from the mean by (in units of 100 euros, with the whole space for one product):

| day | hot | mild | cool | cold |
| --- | --- | --- | --- | --- |
| ice cream | 3 | 1 | −1 | −3 |
| soup | −2 | 1 | −1 | 2 |

The share x goes to ice cream, y = 1 − x to soup.

- (a) Show that the mean square of the deviation is 5x² − 5xy + 2.5y². Is it a bowl?
- (b) How large is the typical deviation, the root of this, for ice cream only and for soup only?
- (c) Find the best division, and its typical deviation.
- (d) At the best point calculate Ax for the table A of the form. What do you notice? Explain it.
- (e) The neighbour sells ice cream and lemonade. There the mixed term is +5xy, the rest is the same. What should the neighbour do?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) On each day the deviation is x · (ice) + y · (soup). Mean of the squares: (9 + 1 + 1 + 9)/4 = 5 for x², (4 + 1 + 1 + 4)/4 = 2.5 for y², and 2 · (−6 + 1 + 1 − 6)/4 = −5 for xy. The table has the rows (5, −2.5) and (−2.5, 2.5). 5 · 2.5 = 12.5 > 6.25, so it is a bowl.

(b) √5 = 2.24, so 224 euros. √2.5 = 1.58, so 158 euros.

(c) Put in y = 1 − x: 5x² − 5x + 5x² + 2.5 − 5x + 2.5x² = 12.5x² − 10x + 2.5. The lowest point is at x = 10/25 = **0.4**. There it is 2 − 4 + 2.5 = 0.5, and the root is 0.71, so **71 euros**. *Less than half of what the calmer product alone has.* The two pull against each other, and most of it cancels.

(d) A(0.4, 0.6) = (2 − 1.5, −1 + 1.5) = (0.5, 0.5). *Both entries are equal.* This is no accident. The only allowed walk is along (1, −1): more of the one, less of the other. At the lowest point the slope along it is 0. The slope is twice (1, −1) · Ax. So both entries must agree. In words: at the best division a little more ice cream adds just as much unrest as a little more soup. If it did not, you would exchange some.

(e) 5x² + 5x(1 − x) + 2.5(1 − x)² = 2.5x² + 2.5. The smallest value is at x = 0: only lemonade. Both products need the same sun. *Mixing helps only if the parts do not swing together too closely.* (With +2xy in place of +5xy it would still help a little: 5.5x² − 3x + 2.5 is lowest at x = 0.27, with 2.09 in place of 2.5.) Whoever owns ten shops in the same street has not divided the risk.

**Check.** (c) The four days with 0.4 and 0.6: 0, 1, −1, 0. Mean square 2/4 = 0.5 ✓.

**Answer:** (b) 224 and 158 euros. (c) 40 per cent ice cream, 71 euros. (d) Both entries are 0.5. (e) Only lemonade.

</details>

**9.** *Three wagons on a track.* Three equal wagons stand in a row on a straight track, coupled with two springs. If they are moved by x, y and z, the springs hold the energy (y − x)² + (z − y)², in suitable units.

- (a) Write the table K.
- (b) Guess the eigenvectors: the row can move as a whole, the ends can swing against each other, or the middle can swing against both ends. Test your guesses and find the eigenvalues. Are they at right angles?
- (c) What landscape is it, and what does that mean on the track?
- (d) The frequency of a swing is a constant times the root of the eigenvalue. How do the two swings compare?
- (e) Now the first wagon is tied to a buffer with an equal spring. This adds x². Test with the staircase whether the train now always returns.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Multiply out: x² − 2xy + 2y² − 2yz + z².

$$K = \begin{pmatrix} 1 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 1 \end{pmatrix}$$

(b) (1, 1, 1) becomes (0, 0, 0): λ = 0. (1, 0, −1) becomes (1, 0, −1): λ = 1. (1, −2, 1) becomes (3, −6, 3): λ = 3. The dot products: 1 + 0 − 1 = 0, then 1 − 2 + 1 = 0, then 1 + 0 − 1 = 0 ✓.

(c) A gutter. Along (1, 1, 1) nothing holds the train: it can roll away as a whole, and no spring notices. *An eigenvalue 0 in a table of stiffness is always a free movement.* (Lesson 12.9 would call it the null space.)

(d) √3 to √1. The swing with the middle against the ends is 1.73 times as fast. It is stiffer, because each spring is stretched by both of its ends.

(e) The corner is now 2. Staircase: pivot 2. Row 2 plus half of row 1: 2 − ½ = 3/2. Row 3 plus 2/3 of row 2: 1 − 2/3 = 1/3. *All three are positive, so it is a bowl.* One single spring at the end is enough to hold the whole train. But the last pivot is small: the third wagon is held only through all the others.

**Check.** (b) The trace 1 + 2 + 1 = 4 = 0 + 1 + 3 ✓. (e) The determinant 2 · 3/2 · 1/3 = 1.

**Answer:** (b) 0, 1 and 3, at right angles. (c) A gutter, the train can roll. (d) 1 to 1.73. (e) Pivots 2, 3/2, 1/3, so yes.

</details>

**10.** *How sure is the place of the bat?* In Problem 7 of lesson 12.13 three students heard a bat, and the best point was (4.15, 3.2). The table was

$$A^{\mathsf T}\!A = \begin{pmatrix} 1.36 & 0.48 \\ 0.48 & 1.64 \end{pmatrix}$$

- (a) If you move away from the best point by **d**, the sum of the squared errors grows by $$\mathbf d^{\mathsf T}A^{\mathsf T}\!A\,\mathbf d$$. Why?
- (b) Find the eigenvalues and arrows.
- (c) Each student's line is typically wrong by σ = 20 metres. Show that the best point is then typically wrong by σ/√λ along each own direction. How large is that in both directions? Why does this make sense with the third line, 0.6x + 0.8y = 5.3?
- (d) A fourth student arrives. Where should they stand, or rather: which line should they measure, so that the place becomes equally sure in all directions?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) By Pythagoras: the new error is the old one, which stands at right angles to all columns, and −A**d**, which is a mixture of columns. So the sum grows by $$\lvert A\mathbf d\rvert^2$$ ✓.

(b) Trace 3, determinant 2.2304 − 0.2304 = 2: λ = 1 and λ = 2. For 1: the first row (0.36, 0.48) gives the arrow (4, −3). For 2: (−0.64, 0.48) gives (3, 4).

(c) Let **q** be an own direction, of length 1. The mistake of the solution is $$(A^{\mathsf T}\!A)^{-1}A^{\mathsf T}$$ times the errors. Its part along **q** is

$$\tfrac1\lambda\,\mathbf q\cdot A^{\mathsf T}(\text{errors}) = \tfrac1\lambda\,(A\mathbf q)\cdot(\text{errors})$$

The arrow A**q** has the squared length λ. Independent errors add in squares, so the typical size is $$\tfrac1\lambda\sqrt\lambda\,\sigma = \sigma/\sqrt\lambda$$.

Along (4, −3): 20 metres. Along (3, 4): 20/√2 = 14 metres. *The third line measures just the distance along (3, 4),* since (0.6, 0.8) is this direction. So there you have more information.

(d) One that measures along (4, −3), so a line of the kind 0.8x − 0.6y = …. It adds 0.64, −0.48 and 0.36, and the table becomes (2, 0) and (0, 2). *Now every direction is an own direction, with λ = 2, and the place is sure to 14 metres all around.* A new measurement helps most in the direction of the smallest eigenvalue.

**Check.** (d) 1.36 + 0.64 = 2 ✓, 0.48 − 0.48 = 0 ✓, 1.64 + 0.36 = 2 ✓.

**Answer:** (b) 1 along (4, −3), 2 along (3, 4). (c) 20 and 14 metres. (d) A line that measures along (4, −3).

</details>

### Stretch

**11.** *The circle behind the eigenvalues.* Take the arrow **n** = (cos θ, sin θ) and the form ax² + 2bxy + cy².

- (a) Show that its value is M + R cos(2θ − φ), where M is the mean of a and c, and $$R = \sqrt{\big(\tfrac{a - c}2\big)^2 + b^2}$$. What is φ?
- (b) Conclude without any determinant: the largest and the smallest value are M ± R, and they lie 90° apart.
- (c) A patch of three strain gauges is glued onto a machine part. They measure the stretch at 0°, 45° and 90°: 300, 340 and 60 millionths. It must not be stretched by more than 350. The inspector sees three numbers below 350 and lets it pass. What do you say?
- (d) What is the sum of the values in two directions at right angles? Why does it not depend on the choice?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) With cos²θ = (1 + cos 2θ)/2, sin²θ = (1 − cos 2θ)/2 and 2 sin θ cos θ = sin 2θ (lesson 6.8) the value is

$$\frac{a + c}2 + \frac{a - c}2\cos2\theta + b\sin2\theta$$

A cosine and a sine of the same angle are one wave (lesson 6.11): the size is R, and φ is the angle of the arrow ((a − c)/2, b).

(b) A cosine runs from −1 to 1, so the value runs from M − R to M + R. Between the top and the bottom 2θ grows by 180°, so θ by **90°**. *There are your right angles again.* The 2 in 2θ is there because an arrow and its opposite give the same value.

(c) a = 300, c = 60, so M = 180 and (a − c)/2 = 120. At 45° the value is M + b = 340, so b = 160. Then R = √(120² + 160²) = 200. *The largest stretch is 380, at φ/2 = 26.6°, and the smallest is −20.* The part must not pass. None of the three gauges looked in the worst direction. But three together are enough to calculate it, because a form with two letters has just three numbers.

(d) M + R cos(…) and M − R cos(…) add up to 2M = a + c. That is the trace. *It does not change when you turn the axes* (lesson 12.10).

{% include figure.html name="qf-gauge" caption="The stretch in all directions. The three gauges at 0°, 45° and 90° all lie below the limit. The top of the wave at 26.6° does not." %}

**Check.** Example 1: M = 6.5, R = √(1.5² + 2²) = 2.5, so 9 and 4 ✓.

**Answer:** (a) φ is the angle of ((a − c)/2, b). (c) 380 at 26.6°, it must not pass. (d) a + c.

</details>

**12.** *Two forms at once.* Two masses hang on springs. The energy of the springs has the table K with the rows (5, −4) and (−4, 8), and the masses are 1 and 4, so the energy of the movement has the table M with 1 and 4 on the diagonal. A swing is an arrow with

$$K\mathbf x = \lambda M\mathbf x$$

- (a) Put $$\mathbf y = (x_1, 2x_2)$$. Show that this becomes an ordinary symmetric problem $$S\mathbf y = \lambda\mathbf y$$.
- (b) Find both λ and both arrows **x**.
- (c) The two arrows are not at right angles. What holds instead?
- (d) For which direction is the quotient $$\tfrac{\mathbf x^{\mathsf T}K\mathbf x}{\mathbf x^{\mathsf T}M\mathbf x}$$ smallest?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) M is the square of N, the diagonal table with 1 and 2. With **y** = N**x** the equation becomes $$KN^{-1}\mathbf y = \lambda N\mathbf y$$. Multiply by $$N^{-1}$$ from the left:

$$S = N^{-1}KN^{-1} = \begin{pmatrix} 5 & -2 \\ -2 & 2 \end{pmatrix}$$

Dividing on *both* sides keeps the symmetry. (With $$M^{-1}K$$ it would be lost.)

(b) Trace 7, determinant 6: λ = 1 with **y** = (1, 2), and λ = 6 with **y** = (2, −1). Back with x₂ = y₂/2: **x** = (1, 1) and **x** = (2, −½), that is (4, −1).

*In the slow swing both masses move together, in the fast one against each other, and the heavy one moves only a quarter as far.*

(c) (1, 1) · (4, −1) = 3, not 0. But the **y** are at right angles, and $$\mathbf y\cdot\mathbf y' = \mathbf x^{\mathsf T}M\mathbf x'$$. Test: 1 · 1 · 4 + 4 · 1 · (−1) = 0 ✓. *They are at right angles if you measure with the masses.*

(d) In **y** the quotient is $$\mathbf y^{\mathsf T}S\mathbf y/\lvert\mathbf y\rvert^2$$. Its smallest value is the smallest eigenvalue, 1, for **x** = (1, 1).

This is how the best ellipse through measured points was found in the paper of lesson 5.12: one form for the errors, one for the condition. (There the second table has eigenvalues of both signs. So you cannot take its root, and the authors needed an argument of their own.) And a method that separates groups of points as clearly as possible, the discriminant analysis, is the same calculation once more.

**Check.** K(4, −1) = (24, −24), and 6 · M(4, −1) = 6 · (4, −4) ✓.

**Answer:** (a) S has the rows (5, −2), (−2, 2). (b) 1 for (1, 1), 6 for (4, −1). (c) $$\mathbf x^{\mathsf T}M\mathbf x' = 0$$. (d) For (1, 1).

</details>

**13.** *The root of a table.* Let

$$G = \begin{pmatrix} 4 & 2 & -2 \\ 2 & 10 & 2 \\ -2 & 2 & 3 \end{pmatrix}$$

- (a) Find an upper triangle R with positive numbers on the diagonal and $$R^{\mathsf T}\!R = G$$. Go row by row.
- (b) What do the columns of R have to do with Example 3?
- (c) Replace the 3 in the corner by s. How small may s become? Which arrow has the value 0 at the limit?
- (d) How do you see from R that G is positive definite? How is R related to the pivots?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The first column of R is (r, 0, 0) with r² = 4, so r = 2. The first row of G is 2 times the first row of R: (4, 2, −2)/2 = (2, 1, −1). Second diagonal entry: 10 = 1 + r², so r = 3. Then 2 = 1 · (−1) + 3 · t, so t = 1. Last: 3 = 1 + 1 + r², so r = 1.

$$R = \begin{pmatrix} 2 & 1 & -1 \\ 0 & 3 & 1 \\ 0 & 0 & 1 \end{pmatrix}$$

(b) They are three arrows whose dot products are just the numbers in G. *So whenever R can be found, there are arrows for this table.* R fails exactly when there are none, or when they are dependent.

(c) The last step says s = 2 + r², so **s > 2**. At s = 2 the last entry is 0, and R**x** = **0** has a solution other than **0**: from the second row z = −3y, from the first 2x = −y + z. With y = −1: z = 3 and x = 2, so (2, −1, 3).

(d) $$\mathbf x^{\mathsf T}G\mathbf x = \lvert R\mathbf x\rvert^2$$, and R has no 0 on its diagonal, so only **0** goes to **0**. Written out, this is

$$\begin{aligned} &(2x + y - z)^2 + (3y + z)^2 + z^2 \\ &= 4\big(x + \tfrac12y - \tfrac12z\big)^2 + 9\big(y + \tfrac13z\big)^2 + z^2 \end{aligned}$$

*R has completed the squares.* So the pivots of G are the squares of the diagonal: 4, 9, 1.

This is the **Cholesky factorisation**. It needs half the work of the staircase, and it is the quickest test for a bowl: *just try to take the root. If a negative number or a 0 appears under a root, it is none.* It is also used the other way round. If you take independent random numbers and multiply them by $$R^{\mathsf T}$$, you get random numbers that swing together just as G says. Simulations of prices and of the weather do that all the time.

**Check.** (c) With s = 2: (4, 2, −2) · (2, −1, 3) = 8 − 2 − 6 = 0, (2, 10, 2) gives 4 − 10 + 6 = 0, (−2, 2, 2) gives −4 − 2 + 6 = 0 ✓.

**Answer:** (a) As above. (c) s > 2, the arrow (2, −1, 3). (d) The diagonal of R, squared, gives the pivots 4, 9 and 1.

</details>

## In a paper

Yann Dauphin, Razvan Pascanu, Caglar Gulcehre, Kyunghyun Cho, Surya Ganguli and Yoshua Bengio, "Identifying and attacking the saddle point problem in high-dimensional non-convex optimization", arXiv 1406.2572, 2014.

A learning machine looks for the deepest place in a landscape with thousands or millions of directions. Often the search stops, and nothing gets better for a long time. For decades people said: "It is stuck in a hollow that is not the deepest." The authors say: no, it is mostly a saddle. And one of the most famous search methods is drawn to saddles.

Near a flat place θ*, they write (their equation 1)

$$f(\theta^* + \Delta\theta) = f(\theta^*) + \tfrac12\sum_i\lambda_i\,\Delta\mathbf v_i^2$$

You know every part of it. The λ are the eigenvalues of the table of second derivatives, H. The Δv are the addresses along its eigenvectors. It is your $$\lambda_1u^2 + \lambda_2v^2$$, with ½ in front. *They have turned the axes until no mixed term is left.* From then on each direction can be looked at by itself.

**Four ways to take a step.** The slope along the direction i is λᵢ times Δvᵢ. (The derivative of ½λv² is λv.) So, with v for the place on this axis:

| method | step | v is multiplied by |
| --- | --- | --- |
| downhill | −ηλv | 1 − ηλ |
| Newton | −v | 0 |
| damped Newton | −λv/(λ + α) | α/(λ + α) |
| theirs | $$-\lambda v/\lvert\lambda\rvert$$ | $$1 - \lambda/\lvert\lambda\rvert$$ |

*Downhill* always goes the right way, but by tiny steps where λ is small. The size of the steps is set by η. *Newton* divides the slope by λ. (It is Newton's method of lesson 9.16, applied to the slope, in order to find a place where it is 0.) In a bowl this is wonderful: one step, and you are at the bottom. But if λ is negative, dividing by it changes the direction. You go uphill.

> Since it also moves towards θ\* along eigen-directions with positive eigenvalue, the saddle point θ\* becomes an attractor for the Newton method

*That is the third column: Newton's factor is 0 in every direction.* From everywhere it jumps right onto the saddle and stays there, since the slope is 0.

*Damped Newton* adds α to every eigenvalue, as in the ridge regression of lesson 12.13. For the direction to be right everywhere, α must be larger than the most negative eigenvalue is deep.

Their own proposal is simple: divide by the size of λ and leave its sign out.

> This achieves the same optimal rescaling as the Newton method, while preserving the sign of the gradient, thereby turning saddle points into repellers, not attractors, of the learning dynamics.

**Count along.** Take three directions with λ = 10, −2 and −0.02. The search has come very near to the saddle, 0.001 away in each direction. Take η = 0.1 (more than 0.2 would be too much for λ = 10) and α = 2.5.

| factor per step | λ = 10 | λ = −2 | λ = −0.02 |
| --- | --- | --- | --- |
| downhill | 0 | 1.2 | 1.002 |
| Newton | 0 | 0 | 0 |
| damped | 0.2 | 5 | 1.008 |
| theirs | 0 | 2 | 2 |

How many steps until the third direction has grown from 0.001 to 1? Downhill: ln 1000/ln 1.002 = **3,457**. Damped: about 860. Theirs: 2¹⁰ = 1024, so **10**. *Such weak slopes are what looks like a plateau from outside.* The search has not arrived. It crawls.

{% include figure.html name="qf-steps" caption="The same start on the saddle, three methods. Newton jumps into the middle and stays. Downhill first slides towards the middle and then creeps away. The new method doubles its distance in every step." %}

**Work it.** (a) Take the lamp, E = 7x² − 8xy + y², and start at (1, 1). Its table of second derivatives H is twice the table A, and the slopes are H**x** = (6, −6). Where does one step lead, downhill with η = 0.05, with Newton, and with the new method? Compare the heights. (b) Build the table $$\lvert H\rvert$$ from the two projections. Check that the step of the new method is −$$\lvert H\rvert^{-1}$$ times the slopes. (c) To justify the method, the paper needs this lemma:

> Let **A** be a nonsingular square matrix in ℝⁿ × ℝⁿ, and **x** ∈ ℝⁿ be some vector. Then it holds that $$\lvert\mathbf x^{\mathsf T}\mathbf A\mathbf x\rvert \le \mathbf x^{\mathsf T}\lvert\mathbf A\rvert\mathbf x$$, where $$\lvert\mathbf A\rvert$$ is the matrix obtained by taking the absolute value of each of the eigenvalues of **A**.

Prove it for a symmetric A. Then test it with the rows (1, 10) and (0, −1) and **x** = (1, 1). (d) The paper says that the eigenvalues of a random symmetric table are positive or negative with the chance ½ each. If they were independent like coins, a table with two letters would be a bowl with the chance ¼. Let M = (a + c)/2, D = (a − c)/2 and b be three independent random numbers of the same bell shape. Use Problem 11 to find the true chance.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *Downhill:* (1, 1) − 0.05 · (6, −6) = (0.7, 1.3). Height 3.43 − 7.28 + 1.69 = −2.16. *Newton:* (0, 0), height 0. *New:* in the net of the eigenvectors (1, 1) is $$\tfrac15(2, -1) + \tfrac35(1, 2)$$. The first part gets the factor 0, the second the factor 2: (1.2, 2.4), height −5 · 1.44 = −7.2. Before the step the height was 0. *Newton has gained nothing at all, and it will never move again.*

(b) H has the eigenvalues 18 and −2, so $$\lvert H\rvert$$ = 18P₁ + 2P₂:

$$\begin{aligned} \lvert H\rvert &= \tfrac{18}5\begin{pmatrix} 4 & -2 \\ -2 & 1 \end{pmatrix} + \tfrac25\begin{pmatrix} 1 & 2 \\ 2 & 4 \end{pmatrix} \\[4pt] &= \begin{pmatrix} 14.8 & -6.4 \\ -6.4 & 5.2 \end{pmatrix} \end{aligned}$$

Determinant 36. The inverse times (6, −6): (5.2 · 6 − 6.4 · 6, 6.4 · 6 − 14.8 · 6)/36 = (−0.2, −1.4). With the minus sign the step is (0.2, 1.4), and (1, 1) becomes (1.2, 2.4) ✓.

(c) In the net of the eigenvectors the left side is $$\lvert\lambda_1u_1^2 + \lambda_2u_2^2 + \dots\rvert$$. A sum is at most as large as the sum of the sizes: $$\lvert\lambda_1\rvert u_1^2 + \lvert\lambda_2\rvert u_2^2 + \dots$$. That is the right side ✓.

*The test:* the eigenvalues are 1 and −1. Without their signs both are 1, so $$\lvert A\rvert$$ = I and the right side is 2. The left side is 1 + 10 − 1 = 10. **10 ≤ 2 is false.** *Without symmetry the lemma can fail,* and the word is missing. The proof in the appendix uses that the shadows on the eigenvectors add up to **x**, and that is so only at right angles. For the method itself there is no harm, because a table of second derivatives is symmetric.

(d) It is a bowl if the smaller eigenvalue M − R is positive, so if M > √(D² + b²). Look at (D, b, M) as a point in space. *Three independent numbers of the same bell shape have no favourite direction.* (The bell is $$e^{-x^2/2}$$, up to the width. The product of three such bells is $$e^{-(D^2 + b^2 + M^2)/2}$$, and there only the distance from 0 counts.) The condition says that the point lies in a cone around the M axis with the opening angle of 45° to each side. So you need the share of the sphere that lies in this cone. By lesson 10.11 the share of a cap is its thickness divided by the diameter, here (1 − cos 45°)/2:

$$\frac{1 - 0.7071}2 = 0.146$$

That is clearly less than ¼. *Eigenvalues are not coins. They push each other apart,* since for two equal ones D and b would both have to be 0.

</details>

**What came out.** With small networks, where everything could be calculated exactly, the authors looked for flat places. They found what they had expected: the higher the error, the more directions go downhill. The hollows that are really hollows lie nearly all at the bottom. With a deep network their method took over where the simple search had stalled, and reached an error of 0.57, where the best value before was 0.69.

**Read closely.** Look at the sentence that carries the title:

> As N grows it becomes exponentially unlikely to randomly pick all eigenvalues to be positive or negative, and therefore most critical points are saddle points.

You have checked it for N = 2, and the truth is even more extreme than the coins (see the program). But notice what it is about: *random* landscapes. A sum of squared errors with a straight model, as in lesson 12.13, has as many directions as you like and never a saddle. So for a network this must be *measured*, and the authors did so.

Second, "it can escape saddle points" has a condition. If you stand exactly on the line from which everything rolls into the middle, the part along the downhill direction is 0, and twice 0 is 0. In practice a little noise is enough.

Third, a picture in the appendix shows the "monkey saddle", x³ − 3xy², with room for two legs and a tail. The caption says that it has "a 0 eigenvalue". In fact at the point 0 *all* second derivatives are 0, so both eigenvalues are. There the quadratic form is blind. *If an eigenvalue is 0, the form does not decide what the landscape does in this direction. Higher terms do.*

**Four things for a reader.** First, if a paper says "without loss of generality let H be diagonal", it has turned the axes. That is allowed only for symmetric tables and for steps that turn along with them. Second, for every method ask for the factor in each own direction, for a large, a small and a negative eigenvalue. This little table says more than ten pages. Third, "steps" are not "seconds". One step of the new method needs all second derivatives, and with a million letters that is a million times a million numbers. Fourth, for each lemma look at which property the proof uses, and whether the lemma names it.

## In code

Optional. Nothing later depends on it.

The function `own` finds eigenvalues and arrows with the circle of Problem 11. Then the program tests the three lamps of Example 2, and it lets four methods walk on the energy of the first lamp.

```python
import math


def own(a, b, c):
    """Eigenvalues and unit arrows of the rows (a, b), (b, c)."""
    middle, half = (a + c) / 2, (a - c) / 2
    r, t = math.hypot(half, b), math.atan2(b, half) / 2
    large = (middle + r, (math.cos(t), math.sin(t)))
    small = (middle - r, (-math.sin(t), math.cos(t)))
    return large, small


def walk(factor, table, x, steps):
    """Each part along an eigenvector is multiplied by factor(value)."""
    for _ in range(steps):
        new = [0.0, 0.0]
        for value, q in own(*table):
            part = factor(value) * (x[0] * q[0] + x[1] * q[1])
            new = [new[0] + part * q[0], new[1] + part * q[1]]
        x = new
    return x


def lamp(x, y):
    return 7 * x * x - 8 * x * y + y * y


RULES = {
    "gradient": lambda v: 1 - 0.05 * v,
    "Newton": lambda v: 0.0,
    "damped, 3": lambda v: 1 - v / (v + 3),
    "saddle-free": lambda v: 1 - v / abs(v),
}

if __name__ == "__main__":
    print("lamp:   p  smallest  arrow")
    for p in (3, 12, 20):
        value, (x, y) = own(p + 4, -4, 1)[1]
        print(f"{p:9d} {value + 0.0:9.2f}  (1, {y / x:.2f})")
    print("height after n steps from (1, 1)")
    print("n            " + "".join(f"{n:10d}" for n in (1, 2, 3, 5)))
    for name, factor in RULES.items():
        row = [lamp(*walk(factor, (14, -8, 2), (1, 1), n))
               for n in (1, 2, 3, 5)]
        print(f"{name:13s}" + "".join(f"{v + 0.0:10.1f}" for v in row))
```

It prints:

```text
lamp:   p  smallest  arrow
        3     -1.00  (1, 2.00)
       12      0.00  (1, 4.00)
       20      0.32  (1, 5.92)
height after n steps from (1, 1)
n                     1         2         3         5
gradient           -2.2      -2.6      -3.2      -4.7
Newton              0.0       0.0       0.0       0.0
damped, 3         -16.2    -145.8   -1312.2 -106288.2
saddle-free        -7.2     -28.8    -115.2   -1843.2
```

Newton stands on the saddle and does not notice. The downhill search gains 2.2 in its first step, because the steep part nearly disappears at once. After that only the falling part is left, it grows by a tenth in each step, and the search creeps. With α = 3 the damped method is the fastest here. But that is luck: there is only one negative eigenvalue, and α was chosen to fit it.

**Your turn.** How often is a random symmetric table a bowl? Fill a table with random numbers, add its transpose, and test with the staircase. Do it 100,000 times for each size from 1 to 5, and compare with coins.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
import random


def bowl(m):
    """Positive definite? The staircase must show only positive pivots."""
    m = [row[:] for row in m]
    for i in range(len(m)):
        if m[i][i] <= 0:
            return False
        for r in range(i + 1, len(m)):
            f = m[r][i] / m[i][i]
            m[r] = [x - f * y for x, y in zip(m[r], m[i])]
    return True


rng = random.Random(3)
print("n   coins   share of bowls")
for n in range(1, 6):
    tries, hits = 100000, 0
    for _ in range(tries):
        w = [[rng.gauss(0, 1) for _ in range(n)] for _ in range(n)]
        hits += bowl([[w[i][j] + w[j][i] for j in range(n)]
                      for i in range(n)])
    print(f"{n} {0.5 ** n:7.4f} {hits / tries:10.4f}")
```

```text
n   coins   share of bowls
1  0.5000     0.5012
2  0.2500     0.1465
3  0.1250     0.0253
4  0.0625     0.0024
5  0.0312     0.0001
```

For two letters the 0.146 of the cone appears. With five letters it is one table in ten thousand, while coins would give one in 32. In a landscape without any order you would have to search for a very long time until you found a real hollow.

</details>
