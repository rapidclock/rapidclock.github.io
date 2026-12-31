---
title: "Subspaces, Basis, Dimension and Rank"
description: "A stool with three legs never rocks, and a cooker with four nearly always does. The reason is a number, and you can count it. You learn to find everything a matrix can produce, everything it silently loses, and the one number that ties both together. It tells you how many measurements are really different, how many springs feed five wells, and which two colours look alike to somebody else. In the paper a model with 175 billion numbers is changed with two thin tables."
level: Beginner
time: 4 h
math: true
prereqs:
  - /math/linear-algebra/solving-linear-systems/
  - /math/linear-algebra/the-inverse/
next:
  - /math/linear-algebra/change-of-basis/
---

## The problem

You have moved, and the new cooker stands in the kitchen on four screw feet. It rocks. Clack, whenever somebody stirs. You turn the front left foot out a little. Now it rocks even more. You turn the front right foot out, and the rocking gets less, until it stops. But now the fried egg slides to the edge of the pan.

So you do it properly. With a long spirit level and a ruler you measure how high the floor is under each foot, counted from the lowest one: front left 0, front right 2, back right 9, back left 4 millimetres.

In the corner stands an old stool with three legs. You put it wherever you like. The floor is just as crooked there, and the stool never rocks.

**Why does a cooker with four feet nearly always rock, and a stool with three never? Can you see from the four numbers which foot must be turned, and by how much, before you lie down on the floor again?**

## Building the idea

### Step 1: Three movements for four feet

A cooker is stiff. Forget the floor for a moment and hold it in the air. How can you hold it? You can lift it as a whole. You can hold the right side higher than the left. And you can hold the back higher than the front. That is all. (Shifting and turning it on the spot does not change any height.)

Let x be the height of the front left corner, y how much higher the right side is, and z how much higher the back is. Then the four corners, in a round, have the heights

$$\begin{pmatrix} h_1 \\ h_2 \\ h_3 \\ h_4 \end{pmatrix} = x\begin{pmatrix} 1 \\ 1 \\ 1 \\ 1 \end{pmatrix} + y\begin{pmatrix} 0 \\ 1 \\ 1 \\ 0 \end{pmatrix} + z\begin{pmatrix} 0 \\ 0 \\ 1 \\ 1 \end{pmatrix}$$

Corner 1 is front left, 2 front right, 3 back right, 4 back left. *Three handles, four corners.* If all four feet are to stand on the floor at once, this mixture must become (0, 2, 9, 4). Try it. The first line says x = 0. The second says y = 2. The fourth says z = 4. Now all three handles are used up, and the third line comes out as 0 + 2 + 4 = 6. But the floor there is at 9.

Three handles can fulfil three wishes. The fourth corner is no longer free. Its height follows from the others:

$$h_1 + h_3 = h_2 + h_4$$

You can also see this without calculating. Draw the two diagonals of the cooker. They cross in the middle, and each of them says how high the middle is: halfway between its two ends. Both must say the same.

{% include figure.html name="rk-cooker" caption="The cooker on its floor, with the heights drawn much too large. It rests on the diagonal from 1 to 3. The other diagonal is lower, and there it can tip to one side or the other." %}

On this floor 0 + 9 = 9, but 2 + 4 = 6. The difference is 3 millimetres. The cooker rests on the higher diagonal, on feet 1 and 3, and tips between 2 and 4. If foot 2 touches the floor, foot 4 hangs in the air by exactly these 3 millimetres.

And now you know what to do. *Screw out one foot of the lower diagonal by 3 millimetres*, foot 2 or foot 4. Foot 1 belongs to the higher diagonal, so turning it out made things worse.

The stool has three handles and three legs. For any three heights you find x, then y, then z. Nothing is left over that could go wrong. *It cannot rock.* That is why the stands of cameras have three legs.

### Step 2: A set that you cannot leave by mixing

Look at the set of all lists of heights that the cooker can take in the air. If you add two of them, you get another one: do both movements. If you multiply one by a number, you also get another one. You can mix as much as you like, and you never get out.

> A **subspace** is a set of vectors that is not empty and has this property: the sum of any two members is a member, and so is every multiple of a member.

Every subspace contains $$\mathbf 0$$, because 0 times a member is a member. In the plane there are only three kinds: the point $$\mathbf 0$$ alone, a line through $$\mathbf 0$$, and the whole plane. In space there are four: the point $$\mathbf 0$$, the lines and the planes through $$\mathbf 0$$, and the whole space.

{% include figure.html name="rk-sets" caption="One subspace and three sets that are none. On the line that misses 0, a sum of two members lies outside. From the quarter you get out with the factor −1, and from the two lines with a sum." %}

You can write down a subspace in two languages:

- *With a recipe:* "all mixtures of these three columns". That is a span (lesson 12.1). It *produces* members.
- *With conditions:* "all h with $$h_1 - h_2 + h_3 - h_4 = 0$$". It *checks* members. The right side must be 0. With 3 instead of 0 the sum of two members would give 6.

Many tasks consist in changing from one language to the other. For the set of all outputs of a machine there is a name of its own:

> The **column space** of A is the set of all outputs $$A\mathbf x$$. It is everything that you can mix from the columns.

The question "does $$A\mathbf x = \mathbf b$$ have a solution?" now reads: does $$\mathbf b$$ lie in the column space of A? For the cooker the answer for b = (0, 2, 9, 4) is no. For (0, 2, 6, 4) it is yes.

### Step 3: What nobody notices

Now somebody builds a stool with three legs *in one line*, along the front edge: left, middle, right. It has the same three handles. The heights of its feet are

$$\begin{pmatrix} 1 & 0 & 0 \\ 1 & 0.5 & 0 \\ 1 & 1 & 0 \end{pmatrix}\begin{pmatrix} x \\ y \\ z \end{pmatrix}$$

The third column is zero. You can tip this stool backwards as far as you like, and its three feet do not notice. It falls over. In the language of the machine: the input (0, 0, 1) gives $$\mathbf 0$$.

You have met such inputs already. For the row of five points in lesson 12.4 it was the invisible pattern 1, −1, 0, 1, −1. For the streets around the market in lesson 12.6 it was the car that drives round and round without passing a counter.

> The **null space** of A is the set of all inputs with $$A\mathbf x = \mathbf 0$$. It is everything that the machine silently loses.

It is a subspace too: if $$\mathbf x$$ and $$\mathbf y$$ are lost, then so is every mixture of them. $$\mathbf 0$$ is always in it. If there is *nothing else* in it, the machine loses nothing, and different inputs give different outputs (lesson 12.7). And if $$\mathbf p$$ is one solution of $$A\mathbf x = \mathbf b$$, then all solutions are $$\mathbf p$$ plus the null space (lesson 12.6).

*The column space lives among the outputs, the null space among the inputs.* The first says what you can get, the second what you cannot know. In papers you will also meet the names *range* or *image* for the column space, and *kernel* for the null space.

### Step 4: Enough, and none too many

The heights of the cooker are a set with infinitely many members. Three columns were enough to describe it. You could have taken others, for example "front side up", "back side up" and "right side up". You could also have taken five, but then two would have been superfluous. Two are never enough.

> A **basis** of a subspace is a list of vectors from it that is *enough* (every member is a mixture of them) and has *none too many* (they are linearly independent).

With a basis each member has exactly one address (lesson 12.1). There are many bases for the same subspace. But they all have *the same number* of vectors. This is not obvious, and the proof comes below. The number belongs to the subspace itself:

> The **dimension** of a subspace is the number of vectors in each of its bases. It is the number of free decisions that you have in it.

A line has the dimension 1, a plane 2, $$\mathbb R^n$$ has n. The set that contains only $$\mathbf 0$$ has the dimension 0. Be careful: the lists of heights have *four* entries, and their set has the dimension *three*. The entries say how much you must write down. The dimension says how much you may choose.

The dimension saves a lot of work. In a subspace of dimension d

- more than d vectors are always dependent,
- fewer than d vectors never reach everything,
- d independent vectors always reach everything, so you need not check it.

So lesson 12.1 was right: with fewer than n scoops you never fill $$\mathbb R^n$$, and with more than n at least one is superfluous.

### Step 5: Read everything from the stairs

At the factory the cookers stand on a lifting table with one post under each corner. The panel has five buttons: *all up*, *right side up*, *back side up*, *front side up*, *left side up*. Each press moves the corners concerned by one millimetre. A switch turns the direction round, and then a press counts as −1: "all up" becomes "all down". What can this panel do, and what is superfluous?

One column for each button, one row for each corner:

$$A = \begin{pmatrix} 1 & 0 & 0 & 1 & 1 \\ 1 & 1 & 0 & 1 & 0 \\ 1 & 1 & 1 & 0 & 0 \\ 1 & 0 & 1 & 0 & 1 \end{pmatrix}$$

Go down the stairs as in lesson 12.6. Take row 1 from all others, then row 2 from row 3, then row 3 from row 4:

$$\begin{pmatrix} 1 & 0 & 0 & 1 & 1 \\ 0 & 1 & 0 & 0 & -1 \\ 0 & 0 & 1 & -1 & 0 \\ 0 & 0 & 0 & 0 & 0 \end{pmatrix}$$

Here there are zeros above the pivots too, and each pivot is 1. If that does not happen by itself, clean up as in lesson 12.7: divide each row by its pivot, and clear the column above. Such a table is called the **reduced staircase form**. Now read.

**Which buttons are enough?** The pivots stand in columns 1, 2 and 3. So columns 1, 2 and 3 *of the original table* are a basis of the column space: all, right, back.

**What about the others?** Column 4 of the staircase is (1, 0, −1, 0). It says: once column 1, minus once column 3. So "front side up" is "all up" minus "back side up". That is true. Column 5 says that "left" is "all" minus "right". The moves on the rows have changed the columns, but not *what the columns have to do with one another*. For "column 4 is column 1 minus column 3" means that the input (1, 0, −1, −1, 0) gives $$\mathbf 0$$, and the moves neither lose nor add a solution of $$A\mathbf x = \mathbf 0$$. This is why the staircase may tell you the numbers of the pivot columns, but the columns themselves you must take from A.

**What is lost?** Columns 4 and 5 have no pivot, so $$x_4$$ and $$x_5$$ are free. Set one of them to 1 and the other to 0, and calculate the rest from the rows:

$$\begin{pmatrix} -1 \\ 0 \\ 1 \\ 1 \\ 0 \end{pmatrix}, \quad \begin{pmatrix} -1 \\ 1 \\ 0 \\ 0 \\ 1 \end{pmatrix}$$

These two are a basis of the null space. The first says: back side up, front side up, everything down. You press three buttons, and nothing has happened. *There is one such vector for each free unknown*, and no more are needed.

**What can never come out?** Send the letters $$h_1$$ to $$h_4$$ along on the right side. In the last row you then get $$0 = -h_1 + h_2 - h_3 + h_4$$. For every row of zeros there is one condition. Here it is the old one with the diagonals. This is good, because a table that broke it would twist the cooker.

### Step 6: One number holds it together

The number of pivots is the most important number of a matrix.

> The **rank** of A is the number of its pivots. It is the dimension of the column space: the number of really different things that the machine can do.

Let A have m rows and n columns, and the rank r. Each column either has a pivot or belongs to a free unknown. So

$$\begin{aligned} n &= r + (n - r) \\ \text{inputs} &= \text{gets through} + \text{gets lost} \end{aligned}$$

For the panel: 5 = 3 + 2. This is the **rank theorem**. (Books also call it the rank–nullity theorem, and the *nullity* is n − r.) It looks like nothing, and it is used again and again, because one of the three numbers is often easy to see and the others are not.

| | number | for the panel |
| --- | --- | --- |
| inputs | n | 5 |
| really different outputs (rank) | r | 3 |
| free unknowns: what gets lost | n − r | 2 |
| conditions that every output obeys | m − r | 1 |

{% include figure.html name="rk-counts" caption="The two accounts of the panel. The rank stands in both. What is left of the inputs gets lost, and what is left of the outputs is not free." %}

With the rank you can answer the two great questions about $$A\mathbf x = \mathbf b$$:

- *Is there a solution for every b?* Exactly when r = m. Then no row of zeros is left.
- *Is there at most one solution?* Exactly when r = n. Then nothing is lost.

For a square matrix m = n, so both happen together. "The rank is n" is one more sentence for the list of lessons 12.7 and 12.8.

**Conditions cost dimensions.** Each equation with 0 on the right takes away one dimension, if it is not already a mixture of the others. One equation in space leaves a plane, two leave a line. In $$\mathbb R^n$$ two independent equations leave n − 2 dimensions, as you saw in lesson 12.3.

Now play with the cooker. You have the three handles and one screw.

{% include viz.html type="function-plot" family="wobble" caption="The cooker in the air, over the crooked floor. Bring all four feet to the floor with the three handles. It will not work until you turn the screw." %}

## Where the formula comes from

Everything in this lesson hangs on one sentence.

**The counting theorem.** *If r vectors are enough to mix a subspace, then any r + 1 vectors in it are dependent.*

*Proof.* Let B be the matrix with the r vectors as columns. Take r + 1 vectors from the subspace, as columns of a matrix W. Each of them is a mixture of the columns of B. Write the amounts below one another as a column of a table C. Then W = BC, and C has r rows and r + 1 columns. In lesson 12.6 you saw that a machine that puts out fewer numbers than it takes in always hides something: there is an $$\mathbf x$$ other than $$\mathbf 0$$ with $$C\mathbf x = \mathbf 0$$. Then

$$W\mathbf x = B(C\mathbf x) = B\,\mathbf 0 = \mathbf 0$$

So a mixture of the r + 1 vectors, with amounts that are not all 0, is $$\mathbf 0$$. They are dependent.

**All bases have the same number of vectors.** Let one basis have r vectors and another one s. The first is enough, and the second is independent, so s cannot be larger than r. Exchange the roles, and r cannot be larger than s.

**And there always is one.** Take a member of the subspace other than $$\mathbf 0$$. Then take one that is no mixture of the first, then one that is no mixture of these two, and so on. The list stays independent. In $$\mathbb R^n$$ you must stop after n vectors at the latest, because of the counting theorem. And when no new member can be found, the list is enough.

**The three savings from Step 4.** More than d are dependent: that is the theorem. If fewer than d were enough, then the d vectors of a basis would be dependent, and they are not. And if d independent vectors did *not* reach some member, you could add it to the list and would have d + 1 independent ones. That is impossible.

**At most n directions with right angles.** Let some vectors be orthogonal to each other, none of them $$\mathbf 0$$. Suppose a mixture $$c_1\mathbf u_1 + c_2\mathbf u_2 + \dots$$ is $$\mathbf 0$$. Take the dot product with $$\mathbf u_1$$. All terms but one vanish, and $$c_1\,\mathbf u_1\cdot\mathbf u_1 = 0$$ remains, so $$c_1 = 0$$. The others go in the same way. *Vectors with right angles between them are independent*, so in $$\mathbb R^n$$ there are at most n of them. Lesson 12.2 needed this for the satellites.

**A table is two thin tables.** For the panel, put the three pivot columns into a matrix C, and the three rows of the reduced staircase that are not zero into a matrix R. Then

$$\begin{aligned} CR &= \begin{pmatrix} 1 & 0 & 0 \\ 1 & 1 & 0 \\ 1 & 1 & 1 \\ 1 & 0 & 1 \end{pmatrix} \\[4pt] &\quad\cdot\begin{pmatrix} 1 & 0 & 0 & 1 & 1 \\ 0 & 1 & 0 & 0 & -1 \\ 0 & 0 & 1 & -1 & 0 \end{pmatrix} = A \end{aligned}$$

Column 4 of the product is once column 1 minus once column 3 of C, exactly what the staircase said about "front". It works for every matrix: *a matrix of rank r is a product of two tables, with r columns and with r rows.* Everything has to squeeze through the narrow place in the middle. And the other way round: a product through a narrow place of width r has at most the rank r, because all its columns are mixtures of the r columns on the left.

**Rows and columns have the same rank.** This is one of the most surprising facts about tables. Look at A = CR once more, now row by row. Each row of A is a mixture of the r rows of R. So the *rows* of A have at most the dimension r, which came from the columns. Now lay the table on its side, and the same argument says that the dimension of the columns is at most that of the rows. So they are equal. In a table with a million rows and 20 columns at most 20 rows are independent. All the others are mixtures of them.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Ask of every machine two questions: what can come out, and what gets lost? Go down the stairs and count the pivots. That is the rank. Pivot columns of the original table: a basis for what comes out. One vector for each free unknown: a basis for what gets lost. One condition for each row of zeros. And if you forget all that, think of the stool: three handles serve three legs, and the fourth leg must take what it gets.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: A football in a bath of water

How strongly does the air brake a flying football? A maker of balls wants to know the force F. It depends on four things: the density ρ of the air, the speed v, the diameter D, and the viscosity μ, which says how thick and sticky the air is. Suppose you try ten values of each. That makes 10 · 10 · 10 · 10 = 10,000 measurements, a year of work in a wind tunnel. The maker has a small ball, 5.5 centimetres wide, and a channel with running water.

**Asked.** How many series of measurements are really needed? And can the small ball in the water say anything about the football?

**Plan.** Nature knows no metres and no kilograms. A law about these five quantities must be just as true in feet and pounds. So it must be possible to write it with combinations *that have no unit at all*. Look for all of them. A combination is a product of powers:

$$\rho^{x_1}\, v^{x_2}\, D^{x_3}\, F^{x_4}\, \mu^{x_5}$$

With each factor the exponents of kilogram, metre and second add up, times the power. That is a matrix, with one row for each unit. "No unit is left" means that the output is $$\mathbf 0$$. So the question is for the *null space*.

**Work.** The units are: ρ in kg/m³, v in m/s, D in m, F in kg · m/s², and μ in kg/(m · s). Each column is one quantity:

$$\begin{pmatrix} 1 & 0 & 0 & 1 & 1 \\ -3 & 1 & 1 & 1 & -1 \\ 0 & -1 & 0 & -2 & -1 \end{pmatrix}$$

(The rows are kg, m, s.) *Why this order?* The free unknowns will be the last columns. So put the two quantities there that you would like to have alone, F and μ.

*Down the stairs.* Three times row 1 to row 2, then row 2 to row 3:

$$\begin{pmatrix} 1 & 0 & 0 & 1 & 1 \\ 0 & 1 & 1 & 4 & 2 \\ 0 & 0 & 1 & 2 & 1 \end{pmatrix}$$

There are three pivots, so the rank is 3. Five inputs minus three: *two combinations*, and all others are made from them.

*First one:* $$x_4 = 1$$, $$x_5 = 0$$. Then $$x_3 = -2$$, $$x_2 = -4 + 2 = -2$$ and $$x_1 = -1$$. *Second one:* $$x_4 = 0$$, $$x_5 = 1$$. Then $$x_3 = -1$$, $$x_2 = -2 + 1 = -1$$, $$x_1 = -1$$. Written out:

$$\frac{F}{\rho v^2 D^2} \quad\text{and}\quad \frac{\mu}{\rho v D}$$

**Close.** The law can only say how the first of these numbers depends on the second. *Instead of 10,000 measurements you need one series, a single curve.* That such a law always takes this form was shown in general by Edgar Buckingham in 1914. You may meet the second number upside down. It is then called the **Reynolds number**, ρvD/μ, and it stands in nearly every paper about flowing air or water.

*And the small ball?* Make its second number equal to that of the football. Then the first numbers are equal too. The football has D = 0.22 m and v = 25 m/s. For air ρ = 1.2 and μ = 0.000018, for water ρ = 1,000 and μ = 0.001.

- Football: ρvD/μ = 1.2 · 25 · 0.22/0.000018 = 366,667.
- Small ball in water: 1,000 · v · 0.055/0.001 = 55,000 v. So v must be 6.67 m/s.

In the channel the force on the small ball is 10.2 newtons. There ρv²D² = 1,000 · 6.67² · 0.055² = 134.4, and for the football it is 1.2 · 25² · 0.22² = 36.3. So on the football

$$F = 36.3\cdot\frac{10.2}{134.4} = 2.75$$

newtons, about two thirds of its own weight. *Check the units:* ρv²D² has kg/m³ · m²/s² · m² = kg · m/s² ✓.

A warning belongs to it. The method knows only the quantities on your list. If something important is missing, for example how rough the surface is, it will not tell you.

### Example 2: Your move. Keep your fingertip still

Lay your right arm on the table, bent, and put a fingertip on a crumb. Now move your elbow, but leave the fingertip where it is. It works. Why?

Seen from above, the arm has three hinges: shoulder, elbow and wrist. If one hinge turns by a small angle, the fingertip moves *at right angles* to the line from this hinge to the fingertip, by the angle times the distance. A right angle turns (a, b) into (−b, a). So each hinge has its own arrow.

In decimetres the shoulder is at (0, 0), the elbow at (3, 0), the wrist at (1, 2) and the fingertip at (0, 4). Let a, b and c be the speeds with which shoulder, elbow and wrist turn, in radians per second, against the clock.

{% include figure.html name="rk-arm" caption="The arm from above. The dashed arm shows another position with the fingertip on the same spot." %}

- (a) Find the matrix that turns (a, b, c) into the velocity of the fingertip. What is its rank, and what does that say?
- (b) Find the null space. What does the arm do?
- (c) Now stretch the arm out straight: elbow (0, 3), wrist (0, 5.8), fingertip (0, 8). Find the rank, the column space and the dimension of the null space. What can the fingertip not do?
- (d) Back to the bent arm. You hold a pen, and the hand must not change its direction, so a + b + c = 0. How much freedom is left? The fingertip is to move to the right with 1 dm/s. What must the hinges do?
- (e) A whole human arm has seven hinges, and a hand in space has six freedoms: three for its place and three for its direction. Lay your palm flat on the table and hold it still. What does the rank theorem say about your elbow? Try it.

<details class="check" markdown="1">
<summary>Part (a): the matrix and its rank</summary>

From the shoulder to the fingertip it is (0, 4), and a right angle makes (−4, 0). From the elbow it is (−3, 4), which gives (−4, −3). From the wrist it is (−1, 2), which gives (−2, −1). So

$$A = \begin{pmatrix} -4 & -4 & -2 \\ 0 & -3 & -1 \end{pmatrix}$$

The table already is a staircase. The pivots stand in columns 1 and 2, so the rank is 2. That is as many as there are rows: *the fingertip can start in every direction.*

</details>

<details class="check" markdown="1">
<summary>Part (b): what gets lost</summary>

3 − 2 = 1, so there is one direction in the null space. The free unknown is c. To avoid fractions take c = −6. Row 2: −3b + 6 = 0, so b = 2. Row 1: −4a − 8 + 12 = 0, so a = 1.

All multiples of (1, 2, −6). *While the shoulder turns by 1 degree, the elbow turns by 2 and the wrist by 6 backwards, and the fingertip stays.* The dashed arm in the picture has moved like this. (The three numbers hold for this position. As the arm moves, they change slowly.)

</details>

<details class="check" markdown="1">
<summary>Part (c): the straight arm</summary>

The three arrows are (−8, 0), (−5, 0) and (−2.2, 0). All lie on one line. The rank is 1, the column space consists of the multiples of (1, 0), and the null space has the dimension 3 − 1 = 2.

*A straight arm can move its fingertip only sideways.* It cannot begin to move outwards, which is clear, and not inwards either, whatever speeds the hinges have. First it has to bend. Builders of robots fear such positions. Shortly before them, the hinges must turn very fast to move the hand a little along the arm.

There is a good side too. The direction that the hinges cannot *move* is also the direction in which they need not *push*. A force along the arm goes straight through all hinges. That is why you push a car with straight arms.

</details>

<details class="check" markdown="1">
<summary>Part (d): with a pen</summary>

The condition is a third row, (1, 1, 1). The old null space was spanned by (1, 2, −6), and 1 + 2 − 6 = −3 is not 0. So nothing is left of it. The rank is 3, and *there is no freedom any more*. For each wish there is exactly one answer.

To the right with 1: −4a − 4b − 2c = 1, −3b − c = 0, a + b + c = 0. The second gives c = −3b, the third a = 2b. In the first: −8b − 4b + 6b = −6b = 1, so b = −1/6, a = −1/3 and c = 1/2.

*All three hinges must work at the same time, each with its own speed.* A straight line is hard for a child who is learning to write.

</details>

<details class="check" markdown="1">
<summary>Part (e): your elbow</summary>

The matrix has 7 columns and 6 rows. Its rank is at most 6. So the null space has at least the dimension 7 − 6 = 1. *Whatever position you choose, at least one movement of the arm does not move the hand.* You see it at once: the elbow swings up and down, and the palm stays flat on the table. You need this freedom to reach around things.

</details>

### Example 3: Off the usual path. Seven measurements for five unknowns

In a village there are five iron bolts in the walls of old houses, A to E. A trainee is to find their heights above the sea. With a level on a tripod you can measure how much higher one bolt is than another. The trainee does this for seven pairs, in metres:

| from | to | difference |
| --- | --- | --- |
| A | B | +3.20 |
| B | C | +1.45 |
| A | C | +4.65 |
| C | D | −2.10 |
| D | E | +5.05 |
| C | E | +2.95 |
| A | D | +2.65 |

**The wrong turn.** "Five unknowns and seven equations. That is two more than I need, so it must work." The program answers that the system cannot be solved in this form. The trainee thinks that there is not enough data yet, and goes out again to measure the three missing pairs, B to D, B to E and A to E.

**What went wrong.** Lift the whole village by 100 metres. Does one of the seven numbers change? No. In the language of the matrix: each row has one −1 and one +1, so the input (1, 1, 1, 1, 1) gives $$\mathbf 0$$. The null space contains this vector, *whichever pairs you measure*. So the rank is at most 4. Three more differences will not change that, and neither will three hundred. The equations are not too few. They are all of the same kind.

**How to notice.** Do not count equations. Ask: *what could I change without a single instrument noticing it?* That is the question for the null space, and you can ask it before you calculate anything. If you find such a change, you need another *kind* of measurement. The same thing lies in wait wherever only differences are measured: voltages, clocks that are compared with each other, the ratings of chess players.

**The right way.** *First the missing kind.* One height must come from outside. On bolt A there is an old plate of the land survey: 212.40 metres. That is a new row, (1, 0, 0, 0, 0), and it does not give 0 for (1, 1, 1, 1, 1). Now the rank is 5: when A is fixed, the measured pairs give B, C and D, and then E, so nothing is lost any more. (This needs a chain of measured pairs from A to each bolt. Look at the picture.)

*Then the surplus.* The seven differences alone lose the lifting of the village and nothing else. So they have the rank 5 − 1 = 4, and they must obey 7 − 4 = 3 conditions. They are of no use for the heights, but they are a gift all the same: *three checks for nothing*. Which ones? Whoever walks in a circle ends up at the same height.

{% include figure.html name="rk-heights" caption="Five bolts, seven measured differences and three circles. An arrow against the direction of the circle counts with a minus." %}

- A to B to C and back: 3.20 + 1.45 − 4.65 = 0 ✓
- A to C to D and back: 4.65 − 2.10 − 2.65 = −0.10 ✗
- C to D to E and back: −2.10 + 5.05 − 2.95 = 0 ✓

One circle does not close. If only one number is wrong, which one is it? A to C also belongs to the first circle, which is fine. C to D also belongs to the third. *So it is A to D.* The trainee goes back once, not three times, and reads 2.55. It was a slip of the pen.

Now the heights: A 212.40, B 215.60, C 217.05, D 214.95, E 220.00.

Not every mistake can be found in this way. If the *first* circle had failed, A to B and B to C would both have been suspects, because neither of them belongs to another circle. *The rank tells you how many checks you have. The picture tells you what they can find.*

## What people get wrong

**Taking the pivot columns from the staircase.** The staircase says *which* columns are a basis, and not what they look like. In the panel of the lifting table the first three columns of the staircase have a 0 in the last row. Their mixtures never move corner 4. *How to notice:* take one column of A and try to mix it from your basis. If that fails, you have copied from the wrong table.

**Counting equations or columns instead of the rank.** Seven equations can be worth four, and five buttons can be worth three. *How to notice:* look for a row or column that is a mixture of others, or for a change that no output would show.

**Confusing the number of entries with the dimension.** "The vectors have four entries, so their space has four dimensions." The heights of the cooker have four entries and three free decisions. *How to notice:* ask how many of the entries you may choose before the others are fixed.

**Calling every set of solutions a subspace.** The solutions of $$A\mathbf x = \mathbf b$$ form a subspace only if $$\mathbf b = \mathbf 0$$. Otherwise the set is a shifted one: one solution plus the null space. *How to notice:* put in $$\mathbf 0$$. If it is not a member, the set is no subspace.

**Speaking of "the" basis.** Your neighbour has solved the same task, and the vectors look different. Both can be right. Only the *number* must agree. *How to notice:* try to mix each vector of your neighbour's list from yours. If all of them work, and the numbers are equal, both lists describe the same subspace.

**Looking for the rank of measured numbers.** With exact numbers a row of zeros is 0. With measured ones it is 0.003, and the program reports full rank. *How to notice:* change the last digit of each number a little and watch the smallest pivot. If it jumps by about its own size, say from 0.003 to −0.002, it is not a fact but noise. (The rank itself does not warn you. It stays full all the time.) Lesson 12.6 showed what such a false pivot does, and lesson 12.15 has the right question: how *large* is what comes through?

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Which of these sets are subspaces of space? Give the dimension if yes, and a counterexample if no.

- (a) All (x, y, z) with x + y + z = 0.
- (b) All (x, y, z) with x + y + z = 1.
- (c) All (x, y, z) with x ≥ 0.
- (d) All (x, y, z) with xy = 0.
- (e) All multiples of (2, −1, 3).
- (f) All (x, y, z) whose entries are whole numbers.
- (g) All (x, y, z) with x² + y² = 0.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Yes. One equation with 0 on the right, so the dimension is 3 − 1 = 2, a plane. (b) No: $$\mathbf 0$$ is not in it.

(c) No. (1, 0, 0) is in it, and −1 times that is not. (d) No. (1, 0, 0) and (0, 1, 0) are in it, and their sum (1, 1, 0) is not. These are two planes that cross.

(e) Yes, a line, dimension 1. (f) No. Sums are fine, but half of (1, 0, 0) is not in it. *You must test both, sums and multiples.*

(g) Yes! A sum of squares is 0 only if both are 0, so x = y = 0, and z is free. That is a line, dimension 1. *Do not judge a set by how its description looks. Ask which vectors are in it.*

**Check.** For (a): (1, −1, 0) and (0, 1, −1) are independent, and both sums of the entries are 0 ✓.

**Answer:** Yes: (a) with 2, (e) with 1, (g) with 1. No: (b), (c), (d), (f).

</details>

**2.** Read everything from this table:

$$A = \begin{pmatrix} 1 & 2 & 2 & 1 \\ 2 & 4 & 1 & 5 \\ 3 & 6 & 0 & 9 \end{pmatrix}$$

- (a) Find the rank and a basis of the column space.
- (b) Find a basis of the null space.
- (c) Which condition must b satisfy so that $$A\mathbf x = \mathbf b$$ has a solution?
- (d) Find all solutions for b = (5, 4, 3).

<details class="check" markdown="1">
<summary>Solution</summary>

Take 2 times row 1 from row 2, and 3 times row 1 from row 3. That gives (0, 0, −3, 3) and (0, 0, −6, 6). Then row 3 becomes zero. Clean up:

$$\begin{pmatrix} 1 & 2 & 0 & 3 \\ 0 & 0 & 1 & -1 \\ 0 & 0 & 0 & 0 \end{pmatrix}$$

(a) Pivots in columns 1 and 3. The rank is 2, and a basis is (1, 2, 3), (2, 1, 0), taken *from A*.

(b) $$x_2$$ and $$x_4$$ are free. $$x_2 = 1$$, $$x_4 = 0$$ gives (−2, 1, 0, 0). $$x_2 = 0$$, $$x_4 = 1$$ gives (−3, 0, 1, 1).

(c) With letters on the right: $$b_2 - 2b_1$$ and $$b_3 - 3b_1$$, and then $$b_3 - 3b_1 - 2(b_2 - 2b_1) = b_1 - 2b_2 + b_3$$. This must be 0.

(d) 5 − 8 + 3 = 0, so it works. With the pivot columns alone: $$x_1 + 2x_3 = 5$$ and $$2x_1 + x_3 = 4$$ give $$x_1 = 1$$ and $$x_3 = 2$$. All solutions:

$$\begin{pmatrix} 1 \\ 0 \\ 2 \\ 0 \end{pmatrix} + s\begin{pmatrix} -2 \\ 1 \\ 0 \\ 0 \end{pmatrix} + t\begin{pmatrix} -3 \\ 0 \\ 1 \\ 1 \end{pmatrix}$$

**Check.** Column 4 should be 3 times column 1 minus column 3: (3 − 2, 6 − 1, 9 − 0) = (1, 5, 9) ✓. For (d): (1 + 4, 2 + 2, 3 + 0) = (5, 4, 3) ✓.

**Answer:** (a) 2, with (1, 2, 3) and (2, 1, 0). (b) (−2, 1, 0, 0) and (−3, 0, 1, 1). (c) $$b_1 - 2b_2 + b_3 = 0$$. (d) The family above.

</details>

**3.** *Only by counting.* No matrix is given here, and none is needed.

- (a) A has 6 rows and 9 columns, and its rank is 4. What is the dimension of the null space? How many conditions must an output satisfy?
- (b) A has 5 rows and 8 columns. Can $$A\mathbf x = \mathbf 0$$ have only the solution $$\mathbf 0$$?
- (c) A has 8 rows and 5 columns, and its null space contains only $$\mathbf 0$$. Is there a solution of $$A\mathbf x = \mathbf b$$ for every b?
- (d) A has 6 rows and 6 columns. For *one* certain b there is exactly one solution. What about all other b?
- (e) Two planes through $$\mathbf 0$$ in space: what do they share at least? And two planes through $$\mathbf 0$$ in $$\mathbb R^4$$?
- (f) A is 7 × 7 and has the rank 7. B is 7 × 4 and has the rank 2. What is the rank of AB?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 9 − 4 = 5, and 6 − 4 = 2 conditions.

(b) No. The rank is at most 5, so at least 8 − 5 = 3 dimensions are lost.

(c) No. The rank is 5 − 0 = 5. There are 8 − 5 = 3 conditions, and most b do not meet them. If there is a solution, it is the only one.

(d) Exactly one solution means that the null space contains only $$\mathbf 0$$. So the rank is 6, and that is also the number of rows. *There is exactly one solution for every b.* For a square matrix one single case decides about all.

(e) In space each plane is one equation. Two equations for three unknowns leave at least 3 − 2 = 1 dimension: they share at least a line. In $$\mathbb R^4$$ a plane needs *two* equations. Together there are four equations for four unknowns, and it may be that only $$\mathbf 0$$ is left. For example, all (x, y, 0, 0) and all (0, 0, z, w) are two planes that meet in a single point. In our space you cannot imagine that, but you can count it.

(f) 2. The matrix A loses nothing. So $$AB\mathbf x = \mathbf 0$$ happens exactly when $$B\mathbf x = \mathbf 0$$. The null spaces are the same, and 4 − (4 − 2) = 2.

**Check.** (a): 4 + 5 = 9 ✓ and 4 + 2 = 6 ✓.

**Answer:** (a) 5, and 2 conditions. (b) No. (c) No. (d) One solution each. (e) At least a line; in $$\mathbb R^4$$ perhaps only a point. (f) 2.

</details>

**4.** Four vectors with four entries are given:

$$\begin{pmatrix} 1 \\ 2 \\ 0 \\ 1 \end{pmatrix},\; \begin{pmatrix} 2 \\ 1 \\ 3 \\ 0 \end{pmatrix},\; \begin{pmatrix} 3 \\ 3 \\ 3 \\ 1 \end{pmatrix},\; \begin{pmatrix} 1 \\ -1 \\ 3 \\ -1 \end{pmatrix}$$

- (a) What dimension does their span have? Look closely before you calculate.
- (b) Describe the span with conditions.
- (c) Is (4, 5, 3, 2) in it? Is (1, 0, 0, 0)?
- (d) Add vectors to your basis until it is a basis of $$\mathbb R^4$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The third is the first plus the second, and the fourth is the second minus the first. The first two are not multiples of each other. So the dimension is 2.

(b) A member is a times the first plus b times the second: (a + 2b, 2a + b, 3b, a). The last two entries tell you a and b directly. Call the member w. Then $$a = w_4$$, $$b = w_3/3$$, and the first two entries are no longer free:

$$\begin{aligned} 3w_1 &= 2w_3 + 3w_4 \\ 3w_2 &= w_3 + 6w_4 \end{aligned}$$

Two conditions, 4 − 2 = 2 ✓.

(c) For (4, 5, 3, 2): 12 = 6 + 6 ✓ and 15 = 3 + 12 ✓. Yes, with a = 2 and b = 1. For (1, 0, 0, 0): 3 = 0 is false. No.

(d) Two more are needed. Take vectors that break the conditions, for example (1, 0, 0, 0) and (0, 1, 0, 0). Test: in a mixture that gives $$\mathbf 0$$, the last two entries force a = b = 0, and then the other two amounts are 0 as well. Four independent vectors in $$\mathbb R^4$$ are a basis, and you need not check anything else.

**Check.** 2 · (1, 2, 0, 1) + (2, 1, 3, 0) = (4, 5, 3, 2) ✓.

**Answer:** (a) 2. (b) $$3w_1 = 2w_3 + 3w_4$$ and $$3w_2 = w_3 + 6w_4$$. (c) Yes, no. (d) For example with (1, 0, 0, 0) and (0, 1, 0, 0).

</details>

**5.** Say the rank without writing down a staircase.

- (a) A multiplication table: 5 rows, 5 columns, and in row i and column j stands i · j.
- (b) A page of a calendar, only the numbers: 1 to 7 in the first row, 8 to 14 in the second, 15 to 21, 22 to 28.
- (c) A chessboard, 8 × 8, with 1 for light and 0 for dark.
- (d) $$\begin{pmatrix} 4 & 1 & 8 \\ 0 & 0 & 5 \\ 0 & 0 & 2 \end{pmatrix}$$
- (e) $$\begin{pmatrix} 1 & t \\ t & 4 \end{pmatrix}$$, depending on t.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 1. Each row is a multiple of the first.

(b) 2. Each row is the first one plus a multiple of (1, 1, 1, 1, 1, 1, 1): 7 more, 14 more, 21 more. So all rows are mixtures of two, and the first two are not multiples of each other.

(c) 2. There are only two different rows, and they alternate.

(d) 2. The last two rows are multiples of each other, (0, 0, 5) and (0, 0, 2). *Do not count the numbers on the diagonal that are not 0.* Here this gives 2 as well, but by luck. For the rows (0, 1) and (0, 0) it gives 0, and the rank is 1. You can trust the diagonal of a triangle only if there is no 0 on it.

(e) The rank falls if the rows are multiples of each other, so if the determinant 4 − t² is 0: for t = 2 and t = −2 it is 1. For all other t it is 2. It is never 0, because the 1 is always there.

**Check.** (b) with the numbers: row 3 minus row 2 is the same as row 2 minus row 1, so row 3 is 2 times row 2 minus row 1: 2 · 8 − 1 = 15 ✓.

**Answer:** (a) 1. (b) 2. (c) 2. (d) 2. (e) 2, but 1 for t = 2 and t = −2.

</details>

### In the wild

**6.** *Is this blurred picture real?* In lesson 12.4 a shaky hand blurred a row of five points. Each new value is the average of the point and its two neighbours, and outside the picture everything is black, 0. The original values lie between 0 and 100.

- (a) Find the rank of this machine, and the condition that every blurred row satisfies. (Take row 1 from row 2, and row 5 from row 4.)
- (b) Two blurred rows are sent in as evidence: (40, 62, 55, 58, 36) and (30, 50, 70, 60, 30). One of them cannot come from this camera. Which?
- (c) Find all originals for the other one. Is there a point that you know for certain?
- (d) Another camera program repeats the point at the edge, instead of black. Is anything lost now?
- (e) Back to black edges. For which lengths of the row is something lost?

<details class="check" markdown="1">
<summary>Solution</summary>

Call the original (a, b, c, d, e) and three times the blurred values $$y_1$$ to $$y_5$$.

(a) $$y_1 = a + b$$ and $$y_2 = a + b + c$$, so $$y_2 - y_1 = c$$. On the other side $$y_4 - y_5 = c$$ too. So each blurred row satisfies

$$y_2 - y_1 = y_4 - y_5$$

The null space consists of the multiples of (1, −1, 0, 1, −1), as you found in lesson 12.4. It has the dimension 1. So the rank is 4, and there is exactly 5 − 4 = 1 condition. This is it.

(b) First row: 62 − 40 = 22 and 58 − 36 = 22 ✓. Second row: 50 − 30 = 20 and 60 − 30 = 30 ✗. *The second row cannot have been made by this blur.* (Measured values carry small errors. A difference of 10 is not small.)

(c) c = 3 · 22 = 66. a + b = 120, d + e = 108, and b + c + d = 165 gives b + d = 99. With b = t:

$$(120 - t,\; t,\; 66,\; 99 - t,\; 9 + t)$$

*The point in the middle is certain: 66.* The invisible pattern has a 0 there. For the others there are limits, because all values lie between 0 and 100. 120 − t ≤ 100 gives t ≥ 20, and 9 + t ≤ 100 gives t ≤ 91. So t lies between 20 and 91, and that is still a lot.

(d) The first row is now 2a + b, the last one d + 2e. Look for an input that gives $$\mathbf 0$$. With a = t: b = −2t, then c = −a − b = t, d = −b − c = t, e = −c − d = −2t. The last row says d + 2e = t − 4t = −3t = 0, so t = 0. Nothing is lost. *A different treatment of the edge, and the blur can be undone.*

(e) Start with a. Row 1 gives b = −a, row 2 gives 0, then a again, −a, 0, and so on. The pattern repeats after three steps. The last row says that the *next* number, outside the picture, would be 0. That happens if the length is 2, 5, 8, 11 and so on: the length plus 1 must be divisible by 3.

**Check.** (c) with t = 20: (100, 20, 66, 79, 29). The averages are 40, 62, 55, 58, 36 ✓.

**Answer:** (a) 4, and $$y_2 - y_1 = y_4 - y_5$$. (b) The second. (c) The family above with t from 20 to 91; the middle point is 66. (d) No. (e) 2, 5, 8, 11, …

</details>

**7.** *The water ball.* In a space station water does not fall, it floats as a ball. If you poke it, it wobbles. How often per second? The frequency f could depend on the radius R (m), on the density ρ (kg/m³) and on the surface tension σ (kg/s²), which holds the ball together like a skin. f has the unit 1/s.

- (a) Set up the matrix with the columns σ, ρ, R, f, and find the null space.
- (b) What does the law look like?
- (c) In a film a ball of water with the radius 3.0 cm wobbles 11 times in 15 seconds. For water ρ = 1,000 and σ = 0.072. Find the constant.
- (d) How fast does a raindrop with the radius 1.5 mm wobble?
- (e) A star is a ball too. It is not held together by a skin, but by its own gravity. So take the constant of gravity G, with the unit m³/(kg · s²), instead of σ. What do you notice?
- (f) What can this method not tell you?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The rows are kg, m, s:

$$\begin{pmatrix} 1 & 1 & 0 & 0 \\ 0 & -3 & 1 & 0 \\ -2 & 0 & 0 & -1 \end{pmatrix}$$

The rank is 3 (columns 2, 3 and 4 alone already are independent), so 4 − 3 = 1 dimension. Take f with the exponent 1. Row 3: −2 · (exponent of σ) = 1, so it is −1/2. Row 1: ρ has 1/2. Row 2: R has 3/2. The null space consists of the multiples of (−1/2, 1/2, 3/2, 1).

(b) There is only one number without a unit, and nothing else on which it could depend. *So it is a constant:*

$$f\,\sqrt{\frac{\rho R^3}{\sigma}} = C, \qquad f = C\sqrt{\frac{\sigma}{\rho R^3}}$$

A ball with four times the radius wobbles eight times as slowly.

(c) f = 11/15 = 0.733. And ρR³/σ = 1,000 · 0.000027/0.072 = 0.375, with the root 0.6124. So C = 0.733 · 0.6124 = 0.449.

(d) ρR³/σ = 1,000 · 3.375 · 10⁻⁹/0.072 = 0.00004688, with the root 0.006847. f = 0.449/0.006847 = 65.6. *About 66 times per second.* One look at a floating ball, and you know something about rain.

(e) Now the column for G is (−1, 3, −2). Exponent 1 for f gives −1/2 for G. Row 1: 1/2 + (exponent of ρ) = 0, so −1/2 for ρ. Row 2: −3/2 + 3/2 + (exponent of R) = 0, so *0 for R*. The law is $$f = C\sqrt{G\rho}$$. *The size does not matter.* A small and a large star of the same kind and the same density swing equally fast. From the pulse of a star you can read its density.

(f) It does not give the constant C. For that you need one measurement or a real theory. (Lord Rayleigh calculated it in 1879: √8/(2π) = 0.450.) And it does not tell you whether your list is complete. On Earth a drop is also pulled and dented by its weight, and then g belongs on the list, and one number without a unit becomes two.

**Check.** Units in (b): σ/(ρR³) has kg/s² divided by kg, which is 1/s² ✓.

**Answer:** (a) (−1/2, 1/2, 3/2, 1). (b) $$f = C\sqrt{\sigma/(\rho R^3)}$$. (c) 0.449. (d) 66 per second. (e) The radius drops out. (f) The constant, and what is missing from the list.

</details>

**8.** *How many springs feed five wells?* A village in the hills has five wells. A laboratory has measured what is dissolved in the water, in milligrams per litre:

| well | calcium | sodium | chloride | sulphate |
| --- | --- | --- | --- | --- |
| 1 | 80 | 30 | 50 | 45 |
| 2 | 60 | 50 | 80 | 50 |
| 3 | 40 | 70 | 110 | 55 |
| 4 | 92 | 18 | 32 | 42 |
| 5 | 70 | 52 | 65 | 72.5 |

Suppose that the water of each well is a mixture from a few springs under the ground, and that nothing is added or lost on the way.

- (a) Find the rank of the table for wells 1 to 4. (Take well 1 from the others.) What does it say about the number of springs?
- (b) Can you find out what the water of the springs contains? Give limits.
- (c) Does well 5 fit in? What do you suspect? (In sodium sulphate there are 2.09 grams of sulphate for each gram of sodium. Many washing powders contain it.)
- (d) Another laboratory measures again, with small errors. A program now says "rank 4" for wells 1 to 4. Were there four springs after all?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Well 2 minus well 1 is (−20, 20, 30, 5). Well 3 minus well 1 is twice that. Well 4 minus well 1 is (12, −12, −18, −3), which is −0.6 times it. So all four are

$$(80, 30, 50, 45) + t\,(-20, 20, 30, 5)$$

with t = 0, 1, 2 and −0.6. The rank is 2. If there were only one spring, all wells would contain the same water. In general, mixtures of r springs have at most the rank r. *So there are at least two springs, and two are enough to explain all four.*

(b) Not exactly. The two springs form a basis, and there are many bases. But the wells are mixtures, so they lie *between* the springs: one spring has a t of at most −0.6, the other one of at least 2. And no concentration can be negative. Sodium 30 + 20t ≥ 0 gives t ≥ −1.5, calcium 80 − 20t ≥ 0 gives t ≤ 4. So one spring lies between (110, 0, 5, 37.5) and well 4, and the other between well 3 and (0, 110, 170, 65).

{% include figure.html name="rk-wells" caption="Calcium and sodium only. Wells 1 to 4 lie on one line. The springs must lie on the two dashed ends of it. Well 5 is not on the line." %}

(c) Calcium 70 would need t = 0.5. Then sodium would be 40, chloride 65 and sulphate 47.5. Chloride fits. But there are 12 milligrams too much sodium and 25 too much sulphate. With all five wells the rank is 3: *a third source.* And 25/12 = 2.08. That is just the mixture in sodium sulphate. Somebody should look for a leaking drain near well 5.

(d) No. With measured numbers every small error makes a new pivot, and nearly every table has full rank. The right question is not "is it exactly 0?", but "is it larger than the errors of measurement?" If the numbers of a table with two springs come within the errors of all measured values, there is no reason to believe in a third one. Lesson 12.15 shows how to find the best such table.

**Check.** Well 4 with t = −0.6: 80 + 12 = 92 ✓, 30 − 12 = 18 ✓, 50 − 18 = 32 ✓, 45 − 3 = 42 ✓.

**Answer:** (a) 2, so at least two springs. (b) Only limits: one between (110, 0, 5, 37.5) and well 4, one between well 3 and (0, 110, 170, 65). (c) No, a third source, probably washing water. (d) No, that is noise.

</details>

**9.** *Which two colours look the same?* In the eye there are three kinds of cells for colours, called L, M and S cones. A point on a screen has a red, a green and a blue lamp, with the amounts of light r, g and b, each from 0 to 1. The three kinds of cones answer with

$$\begin{pmatrix} 17.9 & 43.5 & 4.1 \\ 3.5 & 27.2 & 3.9 \\ 0.03 & 0.18 & 1.47 \end{pmatrix}\begin{pmatrix} r \\ g \\ b \end{pmatrix}$$

- (a) What does it mean for our seeing that this matrix has the rank 3?
- (b) About one man in a hundred has no M cones. Which matrix describes his eye? Find its null space. (Set g = −1.)
- (c) A machine shows a green point (0.10, 0.60, 0.20) when everything is in order. Give another colour that looks exactly the same to this man.
- (d) How should you choose the colours for "in order" and "fault"?
- (e) Real light does not consist of three numbers. For each colour of the rainbow there is an amount, let us say 300 numbers. What does the rank theorem say about *your* eye, whoever you are? And why is this lucky for the makers of screens?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The null space contains only $$\mathbf 0$$. *Two different settings of the lamps always look different*, at least in theory, if the difference is large enough.

(b) Row 2 is missing. Two rows, three columns: at least one dimension is lost. With g = −1:

$$\begin{aligned} 17.9\,r + 4.1\,b &= 43.5 \\ 0.03\,r + 1.47\,b &= 0.18 \end{aligned}$$

That gives r = 2.41 and b = 0.07. The null space consists of the multiples of (2.41, −1, 0.07). *More red and less green, in this proportion, and he sees no change at all.*

(c) Add a multiple, for example 0.3 times the vector: (0.10 + 0.72, 0.60 − 0.30, 0.20 + 0.02) = (0.82, 0.30, 0.22). That is a strong orange. For him it is the same as the green.

{% include figure.html name="rk-vision" caption="How strongly the three kinds of cones answer to the two colours. Each pair of bars is drawn to its own scale. Without the middle pair there is no difference." %}

(d) The *difference* of the two colours must not lie near the null space. Change something that he can see too: the blue, or the brightness. Orange and blue is a good pair. And best of all, do not rely on colour alone. Add a sign or a word.

(e) A matrix with 3 rows and 300 columns. The rank is at most 3, so *at least 297 dimensions are lost.* Different lights that look the same exist for every human being. We are all colour-blind, only to a different degree. And this is why screens work at all: three lamps are enough to imitate the look of a lemon, although its light is a completely different one.

**Check.** L for the green point: 1.79 + 26.1 + 0.82 = 28.7. For the orange one: 14.7 + 13.05 + 0.9 = 28.6 ✓ (rounded). S: 0.405 against 0.402 ✓. M: 17.5 against 11.9, a clear difference for everybody else.

**Answer:** (a) No two settings look alike. (b) Rows 1 and 3, with the multiples of (2.41, −1, 0.07). (c) For example (0.82, 0.30, 0.22). (d) The difference must be far from the null space. (e) At least 297 dimensions are lost, so three lamps can imitate many lights.

</details>

**10.** *Find the mistake.* A swimming pool keeps a table with one row for each day: adults, children, guests, takings in euros. Adults pay 9 euros and children 4.

| adults | children | guests | takings |
| --- | --- | --- | --- |
| 120 | 60 | 180 | 1,320 |
| 80 | 100 | 180 | 1,120 |
| 200 | 90 | 290 | 2,160 |
| 150 | 30 | 180 | 1,470 |

To save space, only the columns that are really needed are to be kept. A trainee brings the table to reduced staircase form, finds pivots in columns 1 and 2, keeps the first two columns of the *staircase*, and deletes the rest. "Look how small it is now. Nearly only zeros."

- (a) What is the rank, and how can you see it without calculating?
- (b) What has the trainee destroyed? What should have been kept?
- (c) A colleague says: "The rank is 2, so you may keep any two columns you like." Is that right here?
- (d) Next year adults and children pay the same, 7 euros. Is it still right?
- (e) For a forecast the pool adds three more columns: one with a 1 for each day, one with a 1 for sunny days, and one with a 1 for days that are not sunny. The program protests. Why?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) guests = adults + children, and takings = 9 · adults + 4 · children. So two columns are mixtures of the first two, which are not multiples of each other. The rank is 2.

(b) The first two columns of the staircase are (1, 0, 0, 0) and (0, 1, 0, 0). They are the same for *every* table with two pivots at these places. All days are lost. The staircase says which columns to keep: 1 and 2 of the *original*. The other two follow with the rule above. (The trainee could have kept these: the two *rows* of the staircase that are not zero, (1, 0, 1, 9) and (0, 1, 1, 4). They are the recipe for the missing columns.)

(c) Here it is. In "adults and children" the four columns are (1, 0), (0, 1), (1, 1) and (9, 4). No two of them are multiples of each other, so each pair is a basis. From guests and takings you get the adults back, for example: (takings − 4 · guests)/5.

(d) No. Then takings = 7 · guests. Whoever keeps only these two columns has kept one, and cannot find out how many children were there. *"Any two" is not in the rank. You must look at the pair.*

(e) Sunny plus not sunny is the column with only ones. One of the three is a mixture of the other two. The program is looking for the amount of each column, and there is a whole family of answers (lesson 12.6). Leave out one of them. Which one does not matter for the forecast, only for what the numbers mean.

**Check.** (c) with day 1: (1,320 − 720)/5 = 120 ✓.

**Answer:** (a) 2. (b) All the days; keep columns 1 and 2 of the original. (c) Yes, here each pair works. (d) No, guests and takings no longer suffice. (e) The three new columns are dependent.

</details>

### Stretch

**11.** *Lamps, and an old debt.* Five lamps stand in a row, each with a button. A button switches its own lamp and the lamps next to it: on becomes off, and off becomes on. At the beginning all are off.

Calculate with 0 and 1 only, and with the rule 1 + 1 = 0, because pressing twice is the same as not pressing. All moves of the staircase work as before. (Only the sentence about right angles does not: here (1, 1) is orthogonal to itself.)

- (a) Write the matrix. Which combination of buttons does nothing?
- (b) How many of the 32 patterns can you reach?
- (c) How can you see at once whether a pattern can be reached?
- (d) Switch on the middle lamp and no other.
- (e) In the paper lab of Stage 5 there was a code with six positions. Hamming names two checks, over the positions 1, 2, 5, 6 and over 2, 3, 4, 5: in each of them the number of ones must be even. He writes that "no third one is independent of these two". But all symbols also pass a check over the positions 1, 3, 4 and 6. Explain. How many rows of six digits pass all the checks?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) It is the blur of Problem 6 without the third:

$$\begin{pmatrix} 1 & 1 & 0 & 0 & 0 \\ 1 & 1 & 1 & 0 & 0 \\ 0 & 1 & 1 & 1 & 0 \\ 0 & 0 & 1 & 1 & 1 \\ 0 & 0 & 0 & 1 & 1 \end{pmatrix}$$

Look for $$\mathbf 0$$. Rows 1 and 2 give $$x_3 = 0$$ and $$x_2 = x_1$$ (because 1 + 1 = 0, minus is the same as plus). Row 3 gives $$x_4 = x_2$$, row 5 $$x_5 = x_4$$. So either nothing or (1, 1, 0, 1, 1): *buttons 1, 2, 4 and 5 together do nothing.*

(b) One free unknown, so the rank is 4. With each basis vector you have two choices, take it or leave it. That makes 2⁴ = 16 patterns, *half of all.*

(c) As in Problem 6: row 1 + row 2 = row 4 + row 5. With 1 + 1 = 0 this says: $$y_1 + y_2 + y_4 + y_5 = 0$$. *The number of lamps that are on among 1, 2, 4 and 5 must be even.* The middle lamp does not matter.

(d) Among the four outer ones none is on, so it is possible. Rows 1 and 2: $$x_3 = 0$$. Row 3: $$x_2 + x_4 = 1$$. Take $$x_4 = 1$$, then $$x_2 = 0$$, $$x_1 = 0$$, $$x_5 = 1$$. *Buttons 4 and 5.* The other solution is that one plus the null space: buttons 1 and 2.

(e) Write the checks as rows and add the first two:

$$\begin{aligned} &(1, 1, 0, 0, 1, 1) + (0, 1, 1, 1, 1, 0) \\ &= (1, 0, 1, 1, 0, 1) \end{aligned}$$

That is the third one, over 1, 3, 4 and 6. If two sums are even, then their sum is even too. So the third check is always passed when the first two are, and it catches no error that the others do not catch. The table of the three checks has the rank 2. The rows that pass form a null space of dimension 6 − 2 = 4, so there are 2⁴ = 16. (Hamming's code uses only six of them. That is why it can still repair errors.)

**Check.** (d) Button 4 switches 3, 4, 5, and button 5 switches 4, 5. Lamps 4 and 5 are switched twice, lamp 3 once ✓.

**Answer:** (a) 1, 2, 4 and 5 together. (b) 16. (c) An even number among lamps 1, 2, 4, 5. (d) Buttons 4 and 5, or 1 and 2. (e) The third check is the sum of the two others; 16 rows.

</details>

**12.** *Magic squares.* In a magic square of three rows and three columns the three rows, the three columns and the two diagonals all have the same sum. Here any numbers are allowed, also fractions, negative ones and equal ones.

- (a) Why do the magic squares form a subspace of the space of all squares with nine entries?
- (b) Show that the number in the middle is a third of the sum. (Add the middle row, the middle column and the two diagonals.)
- (c) Let c be the middle, a the upper left corner, and b the number next to it in the first row. Fill in the rest. What is the dimension?
- (d) Which square do you get for c = 5, a = 2, b = 7?
- (e) "All eight sums are equal" makes seven equations. What is their rank? What does that say?
- (f) What is the dimension if the diagonals do not matter?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) If you add two magic squares place by place, all their sums add up, and they are again equal to one another. If you multiply by a number, all sums are multiplied by it. And a square of nine entries is only a list of nine numbers, written in a different way.

(b) Let s be the sum. The four lines together make 4s. They cover each of the nine places once, and the middle three times more. All nine together make 3s, because there are three rows. So 4s = 3s + 3c, and c = s/3.

(c) The sum is 3c. Fill in one place after the other, each time in a line in which only one number is missing:

$$\begin{array}{ccc} a & b & 3c-a-b \\ 4c-2a-b & c & 2a+b-2c \\ a+b-c & 2c-b & 2c-a \end{array}$$

(The corners at the bottom from the diagonals, the middle at the bottom from the middle column, the two at the sides from the left and the right column.) Everything is fixed after three choices, and every choice gives a magic square, because the middle row and the bottom row fit as well. *The dimension is 3.*

(d) 2, 7, 6 in the first row, 9, 5, 1 in the second, 4, 3, 8 in the third. This is the famous old one with the numbers 1 to 9.

(e) Nine unknowns, 3 of them free, so the rank is 6. *One of the seven equations is superfluous.* This has a simple reason: the three rows together are the same nine numbers as the three columns together. If all rows and two of the columns have the sum s, the third column has it too.

(f) Choose the four numbers in the upper left corner and the sum s. Then the third column and the third row follow, and everything fits. The dimension is 5.

**Check.** (c), right column: (3c − a − b) + (2a + b − 2c) + (2c − a) = 3c ✓. (e) for (f): six sums, five equations, one superfluous, 9 − 4 = 5 ✓.

**Answer:** (b) c = s/3. (c) The square above, dimension 3. (d) 2, 7, 6; 9, 5, 1; 4, 3, 8. (e) 6, so one equation is superfluous. (f) 5.

</details>

**13.** *A sequence is a vector too.* A vector is a list of numbers. Why should the list end? Take all endless sequences $$a_0, a_1, a_2, \dots$$ with the rule

$$a_{n+2} = a_{n+1} + 6a_n$$

- (a) Show that they form a subspace: add two of them, and multiply one by a number.
- (b) The lists are endless. What dimension does this subspace have nevertheless?
- (c) Look for members of the form 1, q, q², q³ and so on. Do they form a basis?
- (d) Find a formula for the sequence that begins with 1, 8. Calculate $$a_5$$ with it and with the rule.
- (e) Is the same true for the rule $$a_{n+2} = a_{n+1} + 6a_n + 12$$? What can you still do?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) If a and b obey the rule, then

$$\begin{aligned} a_{n+2} + b_{n+2} &= (a_{n+1} + b_{n+1}) \\ &\quad + 6\,(a_n + b_n) \end{aligned}$$

So the sum obeys it too. With a factor k in front of everything it is the same.

(b) You may choose $$a_0$$ and $$a_1$$. After that everything is fixed. *Two free decisions: the dimension is 2.* More exactly: take the sequence that begins with 1, 0 and the one that begins with 0, 1. Each member is $$a_0$$ times the first plus $$a_1$$ times the second, because both sides begin with the same two numbers and obey the same rule. And the two are independent.

(c) $$q^{n+2} = q^{n+1} + 6q^n$$. For q other than 0, divide by $$q^n$$: q² = q + 6, so q = 3 or q = −2. The two sequences 1, 3, 9, … and 1, −2, 4, … are not multiples of each other. *Two independent ones in a space of dimension 2 are a basis.* You need not show that they are enough.

(d) $$a_n = p\cdot 3^n + r\cdot(-2)^n$$ with p + r = 1 and 3p − 2r = 8. That gives p = 2 and r = −1:

$$a_n = 2\cdot 3^n - (-2)^n$$

$$a_5 = 486 + 32 = 518$$. With the rule: 1, 8, 14, 62, 146, 518 ✓.

(e) No. The sequence 0, 0, 0, … does not obey it, and the sum of two solutions would have the added number 24. But "one solution plus the null space" still works, as in lesson 5.6: a constant sequence c with c = c + 6c + 12 gives c = −2. So all solutions are −2 plus the sequences from above. *This is always the same thought, for equations, sequences and, in Stage 15, for movements.*

**Check.** The formula at n = 0 and n = 1: 2 − 1 = 1 ✓ and 6 + 2 = 8 ✓. In (e): −2 = −2 − 12 + 12 ✓.

**Answer:** (b) 2. (c) Yes, with q = 3 and q = −2. (d) $$a_n = 2\cdot 3^n - (-2)^n$$, $$a_5 = 518$$. (e) It is not a subspace, but it is −2 plus the subspace.

</details>

## In a paper

Edward Hu and seven co-authors, "LoRA: Low-Rank Adaptation of Large Language Models". It appeared in 2021 and was presented at the conference ICLR in 2022.

A large language model has been trained at great cost. Now it is to learn a special task, for example to answer in the style of a certain company. In the usual way *all* its numbers are trained a little further, and then all of them are saved again. For the model GPT-3 those are 175 billion numbers, 350 gigabytes for each task.

**The idea.** A weight matrix $$W_0$$ in the model has d rows and k columns. After the training it is $$W_0 + \Delta W$$. (Δ stands for "change".) The authors write:

> The weight matrices in these layers typically have full-rank.

And then:

> we hypothesize the updates to the weights also have a low "intrinsic rank" during adaptation.

So the matrix itself is not simple. The *change* is. You know what a matrix of low rank looks like: two thin tables with a narrow place in the middle. So $$W_0$$ is left alone, and only the two thin tables are trained:

$$\Delta W = BA$$

B has d rows and r columns, A has r rows and k columns, "and the rank r ≪ min(d, k)". The sign ≪ means "much smaller than", and min(d, k) is the smaller of the two numbers. No matrix of this shape can have a larger rank.

{% include figure.html name="rk-lora" caption="The change is as large as the matrix itself, but it is made from two thin tables. Only these are trained and saved. In the drawing r is 4 of 48. In the paper it is 4 of 12,288." %}

**Count along.** In GPT-3 the matrices concerned have 12,288 rows and as many columns. With r = 4, B and A together have 2 · 12,288 · 4 = 98,304 numbers, instead of 12,288² = 150,994,944. That is a factor of 1,536. The authors change two matrices in each of 96 layers, so 192 times 98,304, which is 18.9 million. They write "18M (roughly 35MB if stored in FP16)", where FP16 means two bytes for each number. So the two tables of all 192 matrices take 37.7 million bytes. If you count a megabyte as 1,048,576 bytes, that is 36 ✓. And 175 billion divided by 18.9 million is about 9,300. The paper says "10,000 times", rounded.

**Work it.** Take a small case, d = k = 3 and r = 1:

$$B = \begin{pmatrix} 2 \\ -1 \\ 0 \end{pmatrix}, \quad A = \begin{pmatrix} 1 & 0 & 3 \end{pmatrix}$$

(a) Calculate ΔW. For which inputs does this layer still give exactly what it gave before the training? (b) Find another pair B, A with the same ΔW. How many of the six numbers are really free? (c) Somebody adds the changes for two tasks, one with the rank 4 and one with the rank 8. How large can the rank of the sum be? (d) What do you save with r = 3?

<details class="check" markdown="1">
<summary>Solution</summary>

(a)

$$\Delta W = \begin{pmatrix} 2 & 0 & 6 \\ -1 & 0 & -3 \\ 0 & 0 & 0 \end{pmatrix}$$

All inputs with $$A\mathbf x = 0$$ stay untouched, so $$x_1 + 3x_3 = 0$$. That is a plane, dimension 3 − 1 = 2. In the large model it is 12,288 − 4 = 12,284 dimensions. *The layer reacts differently only to four features of its input.* Which four, the training decides.

(b) Double B and halve A, for example. The product stays the same. You may choose this factor freely, and it changes nothing. So of the 3 + 3 numbers only 5 are really free. In general you may put any invertible r × r matrix M in between, because $$(BM)(M^{-1}A) = BA$$. So r² of the r(d + k) numbers bring nothing new. For r = 4 those are 16 of 98,304, and nobody cares.

(c) At most 4 + 8 = 12. Put the two tables B side by side and the two tables A one below the other. The sum is again a product, through a place of width 12. It can also be less, for instance if one change undoes the other.

(d) Nothing. B and A together have 18 numbers, and the matrix itself has 9. *Thin tables are worth it only as long as they are thin:* for a square matrix r must be smaller than d/2.

</details>

**What came out.** For a certain test the authors tried r = 1, 2, 4, 8 and 64 and changed two kinds of matrices, called $$W_q$$ and $$W_v$$. The answers were right in 73.4, 73.3, 73.7, 73.8 and 73.5 per cent of the cases, with a scatter of about 0.5. Full training of all 175 billion numbers gave 73.8. *A rank of 1 was enough.* This was a surprise, and not a theorem. The authors write in a footnote that they "do not expect a small r to work for every task or dataset". Their example is a task in a language that the model has never seen.

**Read closely.** Two sentences deserve a second look. The first is the caption of Table 5. The amount of numbers is always the same there, but it is spread over different matrices:

| changed | r | first test | second test |
| --- | --- | --- | --- |
| $$W_q$$ and $$W_v$$ | 4 | 73.7 | 91.3 |
| all four kinds | 2 | 73.7 | 91.7 |

> Adapting both Wq and Wv gives the best performance overall.

The table says something else. All four kinds with r = 2 are equally good in the first test and better in the second, by 0.4, and the scatter there is only 0.1. *It is better to change more matrices with a smaller rank*, at least in these numbers.

The second sentence is about how much the method can do at most:

> we roughly recover the expressiveness of full fine-tuning by setting the LoRA rank r to the rank of the pre-trained weight matrices.

But the rank of a change has nothing to do with the rank of what is being changed. Take $$W_0 = \mathrm{diag}(1, 0)$$, with the rank 1, and suppose that the best result were diag(2, 1). Then ΔW = diag(1, 1) has the rank 2, and with r = 1 you never get there. What you need for "everything" is min(d, k). For matrices of full rank the two numbers are the same, and the authors have said that theirs typically are. So nothing goes wrong here. The sentence only gives the wrong reason.

**Four things for a reader.** First, where "low-rank" stands, look for the two thin tables and for the width of the narrow place. Second, ask *what* has the low rank: the matrix, its change, or its error. Third, count the numbers yourself, r(d + k) against d · k. Fourth, read a table before you read its caption. (How the method is used in practice stands in [Fine-tuning and LoRA](/ai/llms/fine-tuning-and-lora/) in the AI track.)

## In code

Optional. Nothing later depends on it.

The program reads everything from a matrix that this lesson has taught: the rank, a basis for what comes out, a basis for what gets lost, the conditions, and the two thin tables. It calculates with exact fractions.

```python
from fractions import Fraction


def stairs(rows):
    """The reduced staircase, and the columns in which the pivots stand."""
    rows = [[Fraction(x) for x in row] for row in rows]
    pivots = []
    for column in range(len(rows[0])):
        top = len(pivots)
        found = [i for i in range(top, len(rows)) if rows[i][column] != 0]
        if not found:
            continue
        i = found[0]
        rows[top], rows[i] = rows[i], rows[top]
        p = rows[top][column]
        rows[top] = [x / p for x in rows[top]]
        for k, row in enumerate(rows):
            if k != top and row[column] != 0:
                f = row[column]
                rows[k] = [x - f * y for x, y in zip(row, rows[top])]
        pivots.append(column)
    return rows, pivots


def on_its_side(rows):
    return [list(column) for column in zip(*rows)]


def lost(rows):
    """A basis of the null space: one vector for each free unknown."""
    table, pivots = stairs(rows)
    basis = []
    for free in range(len(rows[0])):
        if free in pivots:
            continue
        x = [Fraction(0)] * len(rows[0])
        x[free] = Fraction(1)
        for row, p in zip(table, pivots):
            x[p] = -row[free]
        basis.append(x)
    return basis


def two_thin_tables(rows):
    table, pivots = stairs(rows)
    return [[row[p] for p in pivots] for row in rows], table[: len(pivots)]


def times(left, right):
    columns = on_its_side(right)
    return [[sum(a * b for a, b in zip(r, c)) for c in columns] for r in left]


def text(vector):
    return "(" + ", ".join(str(x) for x in vector) + ")"


if __name__ == "__main__":
    panel = [
        [1, 0, 0, 1, 1],
        [1, 1, 0, 1, 0],
        [1, 1, 1, 0, 0],
        [1, 0, 1, 0, 1],
    ]
    ball = [[1, 0, 0, 1, 1], [-3, 1, 1, 1, -1], [0, -1, 0, -2, -1]]
    pairs = ["AB", "BC", "AC", "CD", "DE", "CE", "AD"]
    bolts = [[(b == q) - (b == p) for b in "ABCDE"] for p, q in pairs]
    cases = {"lifting table": panel, "football": ball, "bolts": bolts}
    for name, rows in cases.items():
        thin, short = two_thin_tables(rows)
        assert times(thin, short) == rows
        m, n, r = len(rows), len(rows[0]), len(short)
        print(f"{name}: {m} rows, {n} columns, rank {r}")
        print("  enough are columns", *(p + 1 for p in stairs(rows)[1]))
        for x in lost(rows):
            print("  gets lost: ", text(x))
        for y in lost(on_its_side(rows)):
            print("  condition: ", text(y))
        print(f"  {n} = {r} + {n - r} and {m} = {r} + {m - r}")
```

It prints:

```text
lifting table: 4 rows, 5 columns, rank 3
  enough are columns 1 2 3
  gets lost:  (-1, 0, 1, 1, 0)
  gets lost:  (-1, 1, 0, 0, 1)
  condition:  (-1, 1, -1, 1)
  5 = 3 + 2 and 4 = 3 + 1
football: 3 rows, 5 columns, rank 3
  enough are columns 1 2 3
  gets lost:  (-1, -2, -2, 1, 0)
  gets lost:  (-1, -1, -1, 0, 1)
  5 = 3 + 2 and 3 = 3 + 0
bolts: 7 rows, 5 columns, rank 4
  enough are columns 1 2 3 4
  gets lost:  (1, 1, 1, 1, 1)
  condition:  (-1, -1, 1, 0, 0, 0, 0)
  condition:  (0, 0, 0, -1, -1, 1, 0)
  condition:  (-1, -1, 0, -1, 0, 0, 1)
  5 = 4 + 1 and 7 = 4 + 3
```

The conditions are found with a trick. A condition y has the dot product 0 with every column of A. So it lies in the null space of the table on its side.

**Your turn.** Go back to the lamps of Problem 11. Let the row have n lamps. Calculate with 1 + 1 = 0 and find out for n = 1 to 9 how many buttons are really different, and which share of all patterns you can reach. For which n can you reach everything?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def different(rows):
    """The rank with 1 + 1 = 0. Each row is a list of zeros and ones."""
    rows, rank = [row[:] for row in rows], 0
    for column in range(len(rows[0])):
        found = [r for r in rows if r[column] == 1]
        if found:
            pivot, rank = found[0], rank + 1
            rows.remove(pivot)
            rows = [
                [(x + y) % 2 for x, y in zip(r, pivot)] if r[column] else r
                for r in rows
            ]
            if not rows:
                break
    return rank


for n in range(1, 10):
    lamps = [[int(abs(i - j) <= 1) for j in range(n)] for i in range(n)]
    r = different(lamps)
    share = Fraction(2**r, 2**n)
    print(f"n = {n}: {r} different buttons, reachable {share}")
```

```text
n = 1: 1 different buttons, reachable 1
n = 2: 1 different buttons, reachable 1/2
n = 3: 3 different buttons, reachable 1
n = 4: 4 different buttons, reachable 1
n = 5: 4 different buttons, reachable 1/2
n = 6: 6 different buttons, reachable 1
n = 7: 7 different buttons, reachable 1
n = 8: 7 different buttons, reachable 1/2
n = 9: 9 different buttons, reachable 1
```

For n = 2, 5 and 8 one button is superfluous, and only half of the patterns can be reached. It is the same rule as for the blurred row in Problem 6: n + 1 must be divisible by 3.

</details>
