---
title: "Change of Basis"
description: "A square board dries and is no longer square, a printer draws leaning circles, and a robot runs away from the screw that it is looking at. Each time the numbers look mysterious only because somebody has laid the net in the wrong direction. You learn to translate vectors and machines from one net into another, in the right direction, to see what no net can change, and why no crystal has a fivefold pattern. In the paper a language model is turned so that it can be stored with tiny numbers."
level: Beginner
time: 4 h
math: true
prereqs:
  - /math/linear-algebra/subspaces-basis-dimension-and-rank/
  - /math/linear-algebra/the-inverse/
  - /math/linear-algebra/dot-product-length-and-projection/
next:
  - /math/linear-algebra/eigenvalues-and-eigenvectors/
---

## The problem

A carpenter's apprentice needs a square shelf, 100 by 100 centimetres. In the yard lies a wide board of fresh beech. The apprentice saws the square out of it, slanted, because that way there is less waste. The grain of the wood now runs across the square: 4 to the right and 3 up.

Fresh wood is wet. While it dries, it shrinks. *Along* the grain practically nothing happens. *Across* the grain this board loses 5 per cent.

Half a year later the shelf does not fit any more. That it has become smaller was to be expected. But the corners are wrong too. They are no longer right angles, although nobody has touched the board.

**How long are the edges now, and how crooked are the corners? And why is it so hard to say this about the edges, when for the grain it takes only one sentence?**

## Building the idea

### Step 1: One board, two nets

"Along the grain nothing, across it 5 per cent." This is a complete description of the machine, and a very simple one. But it speaks the language of the grain. The apprentice thinks in the language of the edges: to the right, and up.

So lay two nets over the board. The first is the usual one, with (1, 0) and (0, 1). The second follows the grain. Its arrows are

$$\mathbf u = \begin{pmatrix} 0.8 \\ 0.6 \end{pmatrix}, \quad \mathbf v = \begin{pmatrix} -0.6 \\ 0.8 \end{pmatrix}$$

$$\mathbf u$$ points along the grain, $$\mathbf v$$ across it. Both have the length 1, and between them there is a right angle.

Now look at one point, the lower right corner of the board. In the net of the edges its address is (100, 0). And in the net of the grain? The arrows stand at right angles, so each amount is a dot product (lesson 12.2):

$$\begin{aligned} (100, 0)\cdot\mathbf u &= 80 \\ (100, 0)\cdot\mathbf v &= -60 \end{aligned}$$

The address is (80, −60): 80 along the grain, then 60 against $$\mathbf v$$. *It is the same corner.* Nothing has moved. Only the numbers have changed, because somebody else is counting.

{% include figure.html name="cb-board" caption="The board with its grain, and two ways to the lower right corner: 100 along the edge, or 80 along the grain and 60 back across it. The dashed outline is the board after drying, with the shrinking drawn three times as large." %}

### Step 2: The dictionary, and its two directions

Write the arrows of the new net as columns, *in the old language*:

$$P = \begin{pmatrix} 0.8 & -0.6 \\ 0.6 & 0.8 \end{pmatrix}$$

What does this matrix do? Its output is a mixture of the columns. If somebody says "80 along the grain and −60 across", then P mixes 80 times $$\mathbf u$$ and −60 times $$\mathbf v$$, and out comes (100, 0). So:

> **The columns of P are the new arrows, written in the old language. P translates new addresses into old ones. $$P^{-1}$$ translates old addresses into new ones:**
>
> $$\begin{aligned} \mathbf x &= P\,\mathbf x' \\ \mathbf x' &= P^{-1}\mathbf x \end{aligned}$$

(The stroke marks the new address. It has nothing to do with a derivative.)

Most people expect it to be the other way round. *"P is made from the new arrows, so it must lead to the new address."* No. This is the mistake that is made most often in this subject, and there is a picture against it. Think of rulers. If you change from centimetres to metres, the new arrow is 100 times as *long*. And the numbers become 100 times as *small*. A table 150 centimetres long is 1.5 metres long. *When the arrows grow, the numbers shrink.* So the numbers need the inverse.

A test takes five seconds. The new address of $$\mathbf u$$ itself must be (1, 0). Put (1, 0) into your matrix. If $$\mathbf u$$ comes out in old numbers, it translates from new to old.

### Step 3: Translate, act, translate back

In the language of the grain the drying is the simplest machine you can think of. It leaves the first number alone and makes the second one a little smaller:

$$D = \begin{pmatrix} 1 & 0 \\ 0 & 0.95 \end{pmatrix}$$

We want the machine A that does the same in the language of the edges. Send a point through in three steps. *Translate* it into the language of the grain, with $$P^{-1}$$. Let it *dry* there, with D. *Translate it back*, with P. As always, the first step stands on the right:

$$A = P\,D\,P^{-1}$$

{% include figure.html name="cb-route" caption="Two ways from the fresh board to the dry one. The direct way at the top is hard to see. The way round has three steps, and each of them is easy." %}

The inverse of P is a turn back by the same angle, so $$P^{-1}$$ has the rows (0.8, 0.6) and (−0.6, 0.8). Multiply:

$$\begin{aligned} A &= \begin{pmatrix} 0.8 & -0.57 \\ 0.6 & 0.76 \end{pmatrix}\begin{pmatrix} 0.8 & 0.6 \\ -0.6 & 0.8 \end{pmatrix} \\[4pt] &= \begin{pmatrix} 0.982 & 0.024 \\ 0.024 & 0.968 \end{pmatrix} \end{aligned}$$

These four numbers are what the carpenter sees at the edges. The lower edge was (100, 0) and is now (98.2, 2.4). The left edge was (0, 100) and is now (2.4, 96.8). They have the lengths 98.23 and 96.83. The lower edge climbs by 1.4 degrees, and the left edge leans to the right by 1.4 degrees. So the lower left corner has only 87.2 degrees left. The four numbers in A look as if somebody had thrown dice. But behind them stands one short sentence about the grain.

*That is the whole reason for changing the net: a machine that is complicated in one language can be simple in another.*

### Step 4: Read a machine in another net

It also goes the other way. If you know A in the old net, you get its table in the new one. This is the formula of the **change of basis**:

$$A' = P^{-1}A\,P$$

Read from the right: a new address comes in, P makes an old one of it, A acts, and $$P^{-1}$$ translates the answer. You need not always multiply. You know what the columns of a table are: the places where the arrows of the net land. That is still true.

> **Column 1 of A′ is the new address of the place where the first new arrow lands.** So send each new arrow through A, and ask how it is written in the new net.

For the board: $$\mathbf u$$ stays where it is, and $$\mathbf u$$ has the address (1, 0). $$\mathbf v$$ becomes 0.95 $$\mathbf v$$, with the address (0, 0.95). These are the columns of D.

Two matrices A and A′ that belong together in this way are called **similar**. *They are the same machine, described in two languages.*

### Step 5: What no net can change

If two people describe the same machine in different nets, all their numbers may be different. How can they find out that they are talking about the same thing? There must be something that belongs to the machine and not to the net.

**The determinant.** The factor for areas does not depend on how you write addresses. In numbers: 1 · 0.95 = 0.95 for D. And for A: 0.982 · 0.968 − 0.024² = 0.95 ✓. The board has lost 5 per cent of its area, whoever is counting.

**The sum of the diagonal.** For D it is 1 + 0.95 = 1.95, for A it is 0.982 + 0.968 = 1.95 ✓. This sum is called the **trace** of the matrix. That it stays the same is less obvious. The reason comes below.

**The rank**, and with it the dimension of what gets lost.

**Everything that is said without coordinates.** "It is a turn by 90 degrees." "Done twice, it changes nothing." "This vector stays where it is."

What *can* change is each single entry, and also whether there are zeros or whether the table looks symmetric. *An entry of a matrix says something about the machine and the net together.*

And one more thing becomes easy. Do the same thing several times:

$$(P D P^{-1})(P D P^{-1}) = P\,D^2 P^{-1}$$

In the middle $$P^{-1}P = I$$ has vanished. Translate once, do everything over there, and translate back once. If the board were to shrink in the same way three times, you would only need 0.95³ = 0.857. Lesson 12.12 lives on this.

### Step 6: Good nets and slanted nets

The net of the grain was especially comfortable. A list of vectors with length 1 and right angles between all of them is called **orthonormal**. Put them as columns into P. Then $$P^{\mathsf T}P$$ is the table of all their dot products (lesson 12.5), with ones on the diagonal and zeros elsewhere. So

$$P^{\mathsf T}P = I \quad\text{and}\quad P^{-1} = P^{\mathsf T}$$

*The inverse costs nothing. You only lay the table on its side.* A square matrix like this is called an **orthogonal matrix**. (The name is unlucky. "Orthonormal" would be better, because right angles alone are not enough.) Turns and mirrors are of this kind. In such a net you may calculate lengths and angles as you always do, because

$$\begin{aligned} (P\mathbf x')\cdot(P\mathbf y') &= \mathbf x'^{\mathsf T}P^{\mathsf T}P\,\mathbf y' \\ &= \mathbf x'\cdot\mathbf y' \end{aligned}$$

In a *slanted* net this is not so. The way (a, b) has the length $$\sqrt{a^2 + b^2}$$ only if the arrows have length 1 and stand at right angles. Otherwise you must take the table $$G = P^{\mathsf T}P$$ along:

$$\text{length}^2 = \mathbf x'^{\mathsf T} G\,\mathbf x'$$

G contains the lengths and angles of the arrows. In Example 1 you will need this for a honeycomb. *So before you use Pythagoras or a dot product in somebody else's coordinates, ask whether their net has right angles and equal units.*

You can now turn the grain yourself. Watch the four numbers, and watch the two numbers that do not take part.

{% include viz.html type="function-plot" family="board" caption="Turn the grain of the board and let it shrink. The four entries change with every degree. The trace and the determinant depend only on the shrinking." %}

## Where the formula comes from

**The dictionary.** Let the new arrows be $$\mathbf u$$ and $$\mathbf v$$, written in the old net. "New address (a, b)" means the point $$a\mathbf u + b\mathbf v$$. A mixture of columns is a matrix times a vector, so this is P times (a, b). There is nothing more to prove. That $$P^{-1}$$ exists follows because $$\mathbf u$$ and $$\mathbf v$$ are a basis: the columns are independent, and P is square (lesson 12.9).

**The machine.** Let $$\mathbf y = A\mathbf x$$ in old addresses. Replace $$\mathbf x$$ by $$P\mathbf x'$$ and $$\mathbf y$$ by $$P\mathbf y'$$. Then $$P\mathbf y' = AP\mathbf x'$$, so $$\mathbf y' = P^{-1}AP\,\mathbf x'$$. The table in the new net is $$P^{-1}AP$$, and no other can be right, because a machine has only one table in each net.

**From a net to a third one.** If P belongs to one net and Q to another, both written in the old language, then P leads from the first net to the old one, and $$Q^{-1}$$ from there to the second: $$Q^{-1}P$$. You always go through a language that both know.

**Input and output may have different nets.** If a machine turns kilometres into litres, there is one net for the inputs, P, and another one for the outputs, Q. The same thought gives $$A' = Q^{-1}AP$$. The rule $$P^{-1}AP$$ is the special case in which inputs and outputs live in the same space and use the same net.

**The determinant stays.** The determinant of a product is the product of the determinants (lesson 12.8), so

$$\begin{aligned} \det(P^{-1}AP) &= \frac{1}{\det P}\cdot\det A\cdot\det P \\ &= \det A \end{aligned}$$

**The trace stays.** Take any two square matrices B and C of the same size. The first number on the diagonal of BC is row 1 of B times column 1 of C, and so on. All together the trace of BC is the sum of all products $$b_{ij}c_{ji}$$, over all i and j. For CB you get the sum of all $$c_{ji}b_{ij}$$, and those are the same products in another order. So BC and CB have the same trace, although they are different matrices. Now take $$B = P^{-1}$$ and C = AP:

$$\begin{aligned} \operatorname{tr}(P^{-1}\cdot AP) &= \operatorname{tr}(AP\cdot P^{-1}) \\ &= \operatorname{tr}(A) \end{aligned}$$

**The rank stays.** P and $$P^{-1}$$ lose nothing. So exactly as much gets lost on the long way as in A itself.

**But the reverse is not true.** If trace, determinant and rank agree, it *may* be the same machine, but it need not be. The matrix I does nothing at all, in every net: $$P^{-1}IP = I$$. A slant with the columns (1, 0) and (1, 1) also has the trace 2, the determinant 1 and the rank 2. And it is certainly not "nothing". *Different numbers prove that two machines are different. Equal numbers do not prove that they are the same.*

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Write the new arrows as columns, in the old language. This matrix P turns new addresses into old ones. (Test it with (1, 0).) Everything else is walking: to let a machine work in another language, translate there, act, and translate back, and write the first step on the right. If you are not sure about the direction, send one arrow through whose way you know.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The honeycomb map

In a computer game the map consists of hexagons, like a honeycomb. From each cell it is one step to the right neighbour, $$\mathbf u = (1, 0)$$, and one step to the neighbour at the upper right, $$\mathbf v = (0.5, 0.866)$$. (The exact number is √3/2.) Every cell has an address of two whole numbers in this slanted net. The castle stands at (0, 0) and a ship at (3, 2).

**Asked.** How far is it from the castle to the ship in a straight line? And where is the ship after the player has turned the map around the castle by a sixth of a full turn, against the clock?

**Plan.** The net is slanted, so Pythagoras does not work with the addresses. Take the table G of the dot products along. For the turn, do not translate at all. Ask only where the two arrows of the net land, and read off their new addresses.

**Work.** *The distance.* $$\mathbf u\cdot\mathbf u = 1$$, $$\mathbf v\cdot\mathbf v = 1$$, and $$\mathbf u\cdot\mathbf v = 0.5$$:

$$\begin{aligned} \text{length}^2 &= \begin{pmatrix} a & b \end{pmatrix}\begin{pmatrix} 1 & 0.5 \\ 0.5 & 1 \end{pmatrix}\begin{pmatrix} a \\ b \end{pmatrix} \\[4pt] &= a^2 + ab + b^2 \end{aligned}$$

For (3, 2) this is 9 + 6 + 4 = 19, so the distance is 4.36. Pythagoras would have said √13 = 3.61.

*The turn.* A sixth of a turn is 60 degrees. $$\mathbf u$$ lands on $$\mathbf v$$, with the address (0, 1). And $$\mathbf v$$ lands on the next neighbour, the one at the upper left. How do you get there? One step to the upper right and one to the left: $$\mathbf v - \mathbf u$$, with the address (−1, 1). These are the columns:

$$R' = \begin{pmatrix} 0 & -1 \\ 1 & 1 \end{pmatrix}$$

The ship: $$R'(3, 2) = (-2, 5)$$.

{% include figure.html name="cb-honey" caption="The honeycomb with its slanted net. A sixth of a turn carries the first arrow to the second, and the second to a cell with the address (−1, 1). The ship goes from (3, 2) to (−2, 5)." %}

**Close.** *Test the length:* 4 − 10 + 25 = 19 ✓. A turn must not change it.

*Compare with the usual language.* There the same turn is a table with cos 60° and sin 60°:

$$R = \begin{pmatrix} 0.5 & -0.866 \\ 0.866 & 0.5 \end{pmatrix}$$

The trace is 1 in both, and the determinant is 1 in both ✓. But in the net of the honeycomb there are only *whole numbers*. The computer can turn the map a million times without a single rounding error. In the usual net the ship would slowly drift away from its cell. *The right net is the one in which the task looks simple, and not the one with the most right angles.*

### Example 2: Your move. The printer that draws leaning circles

In many printers for plastic parts the head is not moved by one motor for x and one for y. Two motors pull on two long belts, and both belts act together. If motor 1 pulls its belt by 1 millimetre, the head moves by (0.5, 0.5). If motor 2 does it, the head moves by (0.5, −0.5).

One day the circles come out as ellipses that lean to one side. The owner measures and is at a loss: *both* x and y seem to be wrong, and they even disturb each other.

- (a) Write down P for the net of the motors. What must each motor do to move the head 10 millimetres to the right? And 10 millimetres up?
- (b) Belt 1 is worn. Of every millimetre that is ordered, only 0.98 arrive. Write the fault as a matrix, in the language of the motors and in the language of the head.
- (c) What becomes of a square with the edge 100 millimetres? Find the edges and both diagonals. And what becomes of a circle?
- (d) The owner tells the program to enlarge all x and all y by the factor 1/0.99. Does that help?
- (e) A friend has the same kind of printer. Measured at the head, its fault is the matrix below. What is wrong with it?

$$\begin{pmatrix} 1.005 & 0.015 \\ 0.015 & 1.005 \end{pmatrix}$$

<details class="check" markdown="1">
<summary>Part (a): the net of the motors</summary>

The arrows of the net are the two movements of the head:

$$\begin{aligned} P &= \begin{pmatrix} 0.5 & 0.5 \\ 0.5 & -0.5 \end{pmatrix} \\[4pt] P^{-1} &= \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix} \end{aligned}$$

P turns motor numbers into head numbers. We need the other direction. $$P^{-1}(10, 0) = (10, 10)$$: *to go to the right, both motors pull by 10.* $$P^{-1}(0, 10) = (10, -10)$$: to go up, motor 1 pulls and motor 2 gives way.

(The arrows of this net stand at right angles, but they do not have the length 1. So $$P^{-1}$$ is *not* the same as $$P^{\mathsf T}$$.)

</details>

<details class="check" markdown="1">
<summary>Part (b): the fault in two languages</summary>

For the motors it is diag(0.98, 1). For the head:

$$\begin{aligned} A &= P\begin{pmatrix} 0.98 & 0 \\ 0 & 1 \end{pmatrix}P^{-1} \\[4pt] &= \begin{pmatrix} 0.49 & 0.5 \\ 0.49 & -0.5 \end{pmatrix}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix} \\[4pt] &= \begin{pmatrix} 0.99 & -0.01 \\ -0.01 & 0.99 \end{pmatrix} \end{aligned}$$

One worn belt, and at the head four numbers are wrong. Trace: 1.98 in both ✓. Determinant: 0.98, and 0.9801 − 0.0001 = 0.98 ✓.

</details>

<details class="check" markdown="1">
<summary>Part (c): the square and the circle</summary>

The edges become (99, −1) and (−1, 99). Both have the length √(9,801 + 1) = 99.0. The diagonals become (98, 98) and (−100, 100), with the lengths 138.6 and 141.4. *All edges are equal, and still it is no square.* The angle between the two edges at the first corner is 91.2 degrees.

A circle with the radius 50 is pulled in only along the direction (1, 1). It becomes an ellipse with the half axes 49 and 50, and it leans by 45 degrees.

If you check only the edges of a test square, you find "both 1 per cent too short" and look in the wrong place. *Measure the diagonals.*

</details>

<details class="check" markdown="1">
<summary>Part (d): the remedy of the owner</summary>

No. Multiplying by a number is the same in every net. For the motors the result is diag(0.98/0.99, 1/0.99) = diag(0.99, 1.01). Now one direction is 1 per cent too short and the other 1 per cent too long. The edges are right, and the circle leans as much as before.

What helps is to enlarge the *first motor number* by 1/0.98. You must repair a fault in the net in which it lives.

</details>

<details class="check" markdown="1">
<summary>Part (e): the friend's printer</summary>

Send the arrows of the motor net through. $$(0.5, 0.5)$$ becomes $$(0.51, 0.51)$$, which is 1.02 times the arrow. $$(0.5, -0.5)$$ becomes $$(0.495, -0.495)$$, which is 0.99 times the arrow. So

$$A' = \begin{pmatrix} 1.02 & 0 \\ 0 & 0.99 \end{pmatrix}$$

*Motor 1 pulls 2 per cent too far, and motor 2 pulls 1 per cent too little.* Trace: 2.01 in both ✓.

</details>

### Example 3: Off the usual path. The robot that runs away

A robot is to put screws into holes. On its hand sits a camera. For lack of space the camera is mounted at an angle. "One centimetre to the right in the picture" is (0.6, 0.8) for the hand, and "one centimetre up in the picture" is (−0.8, 0.6). The camera reports: the hole is at (5, 0), so 5 centimetres to the right in the picture. By how much must the hand move?

**The wrong turn.** A trainee writes the arrows of the camera as columns of P. "I have camera numbers and want hand numbers. P is made of the camera, so P leads to the camera, and I need the inverse." The inverse is the table on its side, so the trainee sends the hand to

$$\begin{pmatrix} 0.6 & 0.8 \\ -0.8 & 0.6 \end{pmatrix}\begin{pmatrix} 5 \\ 0 \end{pmatrix} = \begin{pmatrix} 3 \\ -4 \end{pmatrix}$$

The robot moves. Now the hole is 8 centimetres away instead of 5. It looks again, moves again, and is 12.8 centimetres away. The robot is running away from its hole. The trainee lets it take steps of half the size, so that it is more careful. It still runs away, only more slowly.

**What went wrong.** The hole is at 5 times (0.6, 0.8) = (3, 4). The columns of P are the camera's arrows *in hand numbers*, and so P leads from the camera *to the hand*. With the inverse the turn goes in the wrong direction. The error is not 53 degrees but twice that, 106. Whoever walks in a direction that is more than 90 degrees wrong gets further away from the goal with every step, even with a small one.

**How to notice.** This mistake has a nasty property: *if the camera is mounted nearly straight, it hides.* At 10 degrees the error is 20 degrees, and the robot arrives all the same, in a slight curve, because it looks again after each step. In the workshop everything worked. Only on the new machine, with 53 degrees, did it come to light. So do not test whether it "works roughly". Test the *direction*, with a vector whose way you know. The camera says (1, 0). The answer must be (0.6, 0.8), because that is how the camera is mounted. The trainee's table gives (0.6, −0.8). One look is enough.

{% include figure.html name="cb-robot" caption="The way of the hand with the wrong table: the first two steps lead away from the hole. The right step goes there at once." %}

**The right way.**

$$P\begin{pmatrix} 5 \\ 0 \end{pmatrix} = \begin{pmatrix} 0.6 & -0.8 \\ 0.8 & 0.6 \end{pmatrix}\begin{pmatrix} 5 \\ 0 \end{pmatrix} = \begin{pmatrix} 3 \\ 4 \end{pmatrix}$$

One step, and the hand is there. *Give your matrices names that say the direction*, for example "hand from camera". Then hand from camera times camera from picture fits together like dominoes, and hand from camera times hand from wrist looks wrong at once.

## What people get wrong

**Translating in the wrong direction.** P has the new arrows as columns and leads from new addresses to old ones. *How to notice:* put in (1, 0). Out must come the first new arrow, in old numbers.

**Writing the machine as $$PAP^{-1}$$ when it should be $$P^{-1}AP$$.** Both look plausible, and both have the right trace and determinant, so these tests do not help here. *How to notice:* send one arrow of the new net through. If you know that it is only stretched, the new table must have a column with a single number in it.

**Taking the table on its side for the inverse in every net.** $$P^{-1} = P^{\mathsf T}$$ holds only if the columns have length 1 and stand at right angles. *How to notice:* calculate $$P^{\mathsf T}P$$. If it is not I, you must really invert.

**Using Pythagoras in a slanted net.** The address (3, 2) in the honeycomb is not √13 away. *How to notice:* draw the two arrows of the net, and measure from the tip of the second to the tip of the first. This way has the address (1, −1), so Pythagoras says √2. In the honeycomb the ruler says 1. Only if the ruler says √2 and both arrows have the length 1 may you trust Pythagoras.

**Comparing two tables entry by entry.** Two laboratories measure the same thing and get completely different matrices. That may be all right. *How to notice:* first compare trace and determinant. If they differ by more than the errors of measurement, somebody has made a mistake, or somebody has used one net for the inputs and another one for the outputs (Problem 2). If they agree, ask for the nets.

**Turning the net where the net matters.** "It does not depend on the basis" is true for turning, stretching, projecting. It is *not* true for a step that treats each entry separately: rounding the entries, taking the largest entry, replacing negative entries by 0. *How to notice:* does the rule speak of the *entries*? Then it belongs to one net. In the paper below, a whole method lives on this.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** A net has the arrows $$\mathbf u = (3, 1)$$ and $$\mathbf v = (1, 2)$$.

- (a) A point has the address (2, −1) in this net. Where is it in the usual one?
- (b) A point lies at (4, −7) in the usual net. What is its address in the new one?
- (c) And the address of (1, 0)?
- (d) Somebody says: "The point (5, 0) has the new address (15, 5)." What did they do? Show in one line, without the inverse, that it cannot be right.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 2 · (3, 1) − (1, 2) = (5, 0).

(b) We need the inverse. The determinant is 3 · 2 − 1 · 1 = 5:

$$\frac15\begin{pmatrix} 2 & -1 \\ -1 & 3 \end{pmatrix}\begin{pmatrix} 4 \\ -7 \end{pmatrix} = \begin{pmatrix} 3 \\ -5 \end{pmatrix}$$

(c) The first column of the inverse: (0.4, −0.2).

(d) They multiplied by P, and so translated in the wrong direction. One line shows it: 15 of the first arrow and 5 of the second are 15 · (3, 1) + 5 · (1, 2) = (50, 25), and that is far away from (5, 0). The arrows are longer than 1, so larger numbers are suspicious. (But no more than that. In a net with two long arrows that are nearly parallel, such as (3, 1) and (3, 2), the point (0, 1) has the address (−1, 1).)

**Check.** For (b): 3 · (3, 1) − 5 · (1, 2) = (4, −7) ✓. For (d), the true answer is in part (a): (2, −1).

**Answer:** (a) (5, 0). (b) (3, −5). (c) (0.4, −0.2). (d) They used P in place of its inverse.

</details>

**2.** A delivery firm has a small table. One hour in town brings a van 24 kilometres and costs 3 litres. One hour on the motorway brings it 90 kilometres and costs 6 litres.

- (a) Write the table as a matrix A. The inputs are the hours (town, motorway), the outputs are (kilometres, litres).
- (b) The office wants to type in *minutes* and read *kilometres and euros*. A litre costs 1.60 euros. Write down the nets P (inputs) and Q (outputs), and the new table.
- (c) Test it with 30 minutes in town and 60 minutes on the motorway.
- (d) A colleague compares the traces of the two tables, finds 30 and 0.56, and says that one of them must be wrong. What do you answer?

<details class="check" markdown="1">
<summary>Solution</summary>

(a)

$$A = \begin{pmatrix} 24 & 90 \\ 3 & 6 \end{pmatrix}$$

(b) The new arrow "one minute" is 1/60 of the old one, for both inputs. So $$P = \tfrac{1}{60}I$$. The new arrow "one euro" is 1/1.60 = 0.625 litres. So Q = diag(1, 0.625), and its inverse is diag(1, 1.60).

$$Q^{-1}AP = \begin{pmatrix} 0.4 & 1.5 \\ 0.08 & 0.16 \end{pmatrix}$$

(c) 0.4 · 30 + 1.5 · 60 = 102 kilometres, and 0.08 · 30 + 0.16 · 60 = 12 euros.

(d) The trace stays the same only if inputs and outputs live in the same net, and both change together. Here the inputs are times and the outputs are kilometres and litres. The sum 24 + 6 adds kilometres per hour to litres per hour. It has no meaning, and so nothing protects it.

**Check.** The old way: half an hour and one hour give 12 + 90 = 102 kilometres and 1.5 + 6 = 7.5 litres, and 7.5 · 1.60 = 12 ✓.

**Answer:** (b) P = I/60, Q = diag(1, 0.625), the new table has the rows (0.4, 1.5) and (0.08, 0.16). (c) 102 km, 12 euros. (d) Trace is protected only for a machine from a space into itself, with one net.

</details>

**3.** A machine has the table

$$A = \begin{pmatrix} 7 & -2 \\ 4 & 1 \end{pmatrix}$$

- (a) Send $$\mathbf u = (1, 2)$$ and $$\mathbf v = (1, 1)$$ through A. What do you notice?
- (b) Write down the table of the machine in the net $$\mathbf u, \mathbf v$$, without multiplying three matrices. Then test it with the trace and the determinant.
- (c) What happens to (1, 0) if it goes through the machine three times? Use the new net.
- (d) What is the table if you take the arrows in the other order, $$\mathbf v$$ first?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A(1, 2) = (3, 6) and A(1, 1) = (5, 5). Both keep their direction. The first is stretched by 3, the second by 5.

(b) $$\mathbf u$$ lands on 3 times $$\mathbf u$$, with the address (3, 0), and $$\mathbf v$$ on the address (0, 5). So the table is diag(3, 5). Trace: 3 + 5 = 8 = 7 + 1 ✓. Determinant: 15 = 7 + 8 ✓.

(c) (1, 0) = −(1, 2) + 2 · (1, 1), so its address is (−1, 2). Three times through: the first number times 3³ = 27, the second times 5³ = 125, which gives (−27, 250). Back: −27 · (1, 2) + 250 · (1, 1) = (223, 196).

(d) diag(5, 3). The same machine once more.

**Check.** Step by step in the old net: (1, 0), (7, 4), (41, 32), (223, 196) ✓.

**Answer:** (b) diag(3, 5). (c) (223, 196). (d) diag(5, 3).

</details>

**4.** Can the two tables belong to the same machine, seen in two nets? If yes, name a net for the first table in which it turns into the second. If no, say why not.

- (a) rows (1, 2), (3, 4) and rows (2, 1), (0, 3)
- (b) rows (1, 2), (3, 4) and rows (4, 3), (2, 1)
- (c) rows (2, 1), (0, 2) and rows (2, 0), (0, 2)
- (d) rows (0.5, 0.5), (0.5, 0.5) and rows (1, 0), (0, 0)
- (e) rows (2, 1), (0, 3) and rows (3, 0), (0, 2)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *No.* The traces are both 5, but the determinants are −2 and 6.

(b) *Yes.* Only the order of the arrows has changed: take (0, 1) first and then (1, 0). This swaps both the rows and the columns.

(c) *No*, although trace (4), determinant (4) and rank (2) agree. The second table is 2I, "make everything twice as large". That machine has the table 2I in *every* net, since $$P^{-1}\,2I\,P = 2I$$. The first one is another machine: it sends (0, 1) to (1, 2).

(d) *Yes.* The first table casts a shadow on the line through (1, 1), the second a shadow on the first axis. Take the net (1, 1), (1, −1). The first arrow stays, address (1, 0). The second becomes 0, address (0, 0).

(e) *Yes.* Trace 5 and determinant 6 agree, so it is worth looking. We need a first arrow that is stretched by 3 and a second one stretched by 2. (1, 0) goes to (2, 0): stretched by 2. (1, 1) goes to (3, 3): stretched by 3. So take the net (1, 1), (1, 0).

**Check.** For (e): P has the columns (1, 1) and (1, 0). The first table times P has the columns (3, 3) and (2, 0), and P times diag(3, 2) also ✓.

**Answer:** (a) no. (b) yes, axes swapped. (c) no. (d) yes, net (1, 1), (1, −1). (e) yes, net (1, 1), (1, 0).

</details>

**5.** Three arrows in space:

$$\begin{aligned} \mathbf u &= \tfrac13(1, 2, 2) \\ \mathbf v &= \tfrac13(2, 1, -2) \\ \mathbf w &= \tfrac13(2, -2, 1) \end{aligned}$$

- (a) Show that they are an orthonormal net.
- (b) Find the address of (9, 3, −6) in this net. How many equations did you have to solve?
- (c) Test your answer with the length.
- (d) The determinant of the matrix with these columns is −1. What does that mean, and how do you repair it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Lengths: 1 + 4 + 4 = 9 each time, and √9/3 = 1. Dot products, each divided by 9: 2 + 2 − 4 = 0, 2 − 4 + 2 = 0, 4 − 2 − 2 = 0. Six numbers, and all is shown.

(b) No equation at all. The inverse is the table on its side, so each number is a dot product:

$$\begin{aligned} (9 + 6 - 12)/3 &= 1 \\ (18 + 3 + 12)/3 &= 11 \\ (18 - 6 - 6)/3 &= 2 \end{aligned}$$

The address is (1, 11, 2).

(c) 81 + 9 + 36 = 126, and 1 + 121 + 4 = 126 ✓. In an orthonormal net you may use Pythagoras as always.

(d) The absolute value is 1, because an orthonormal net changes no volume. The minus sign says that this net is a left hand where the usual one is a right hand (lesson 12.8). To repair it, swap two of the arrows, or turn one of them around.

**Check.** Build the point again: (1, 2, 2)/3 + 11 · (2, 1, −2)/3 + 2 · (2, −2, 1)/3 = (27, 9, −18)/3 = (9, 3, −6) ✓.

**Answer:** (b) (1, 11, 2), without solving anything. (d) The net is mirrored. Swap two arrows.

</details>

### In the wild

**6.** Many music players have a knob called "wide". Inside, the player translates the two channels, left L and right R, into two others: the *middle* M = (L + R)/2 and the *side* S = (L − R)/2. The knob multiplies S by a number k. Then the player translates back.

- (a) Write the way back, from (M, S) to (L, R), as a matrix P. What do its two arrows mean?
- (b) Find the table of the knob for (L, R) at k = 1.5.
- (c) A guitar was recorded only on the left. What do the two loudspeakers play now? And what happens to a singer who stands exactly in the middle?
- (d) Somebody listens in the kitchen, on a small radio with one loudspeaker that plays (L + R)/2. What does this person notice of the knob?
- (e) What do you hear at k = 0, and what at k = −1?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) L = M + S and R = M − S, so

$$P = \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$$

The first arrow (1, 1) is "both the same", the second (1, −1) is "equally strong, but opposite".

(b) In the net (M, S) the knob is diag(1, 1.5). In the net (L, R):

$$\begin{aligned} &\begin{pmatrix} 1 & 1.5 \\ 1 & -1.5 \end{pmatrix}\begin{pmatrix} 0.5 & 0.5 \\ 0.5 & -0.5 \end{pmatrix} \\[4pt] &\quad = \begin{pmatrix} 1.25 & -0.25 \\ -0.25 & 1.25 \end{pmatrix} \end{aligned}$$

(c) The guitar (1, 0) becomes (1.25, −0.25). It gets louder on the left, and on the right it now sounds quietly *upside down*: when one cone moves forward, the other one moves back. This makes the guitar seem to stand outside the loudspeakers. The singer (1, 1) stays (1, 1).

(d) Nothing at all. The small radio plays M, and the knob does not touch M. *You can see this in the net (M, S) without any arithmetic.*

(e) At k = 0 only the middle is left. Both loudspeakers play the same. At k = −1 the table has the rows (0, 1) and (1, 0): left and right are swapped.

**Check.** Trace: 1 + 1.5 = 2.5 = 1.25 + 1.25 ✓. Determinant: 1.5 = 1.5625 − 0.0625 ✓.

**Answer:** (b) Rows (1.25, −0.25) and (−0.25, 1.25). (c) (1.25, −0.25), and the singer stays. (d) Nothing. (e) Both channels equal, and left and right swapped.

</details>

**7.** A tank under a filling station leaks. The ground consists of thin layers of sand and clay. Along the layers the water runs ten times as easily as across them. The layers do not lie flat: they fall to the right, in the direction (0.8, −0.6). The water is pushed exactly to the right, because the groundwater stands higher on the left.

(The flow is a matrix times the push. In the net of the layers this matrix is diag(10, 1).)

- (a) Find the matrix K in the usual net (to the right, up).
- (b) In which direction does the polluted water run? How deep below the tank would you look for it, 100 metres to the right?
- (c) An office drills its test wells to the right of the tank, at the depth of the tank, and reports: "Nothing found, all clean." What do you say?
- (d) In which directions would the push and the flow be parallel?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The net: along the layers (0.8, −0.6), across them (0.6, 0.8). It is orthonormal, so the inverse is the table on its side:

$$\begin{aligned} K &= \begin{pmatrix} 8 & 0.6 \\ -6 & 0.8 \end{pmatrix}\begin{pmatrix} 0.8 & -0.6 \\ 0.6 & 0.8 \end{pmatrix} \\[4pt] &= \begin{pmatrix} 6.76 & -4.32 \\ -4.32 & 4.24 \end{pmatrix} \end{aligned}$$

(b) The push (1, 0) gives the first column, the flow (6.76, −4.32). That is a direction of 32.6 degrees *downwards*. After 100 metres the water is 100 · 4.32/6.76 = 63.9 metres deeper than the tank.

(c) The office has thought: "The push goes to the right, so the water goes to the right." In layered ground this is false. The layers fall by 36.9 degrees, and the water runs down by 32.6. So it follows the layers almost completely, and the push hardly at all. The wells stand above the dirt. "Nothing found" was to be expected, and it proves nothing.

(d) Along the layers and across them. There the matrix only multiplies, by 10 or by 1. In all other directions the flow bends towards the layers.

{% include figure.html name="cb-water" caption="The push goes to the right. The water runs more easily along the layers, and so it goes down to the right, under the test wells." %}

**Check.** Trace: 11 = 6.76 + 4.24 ✓. Determinant: 6.76 · 4.24 − 4.32² = 28.66 − 18.66 = 10 ✓.

**Answer:** (a) Rows (6.76, −4.32) and (−4.32, 4.24). (b) 32.6° downwards, 64 metres deeper. (c) They drilled in the wrong place. (d) Along and across the layers.

</details>

**8.** The camera of a phone gives each point three numbers: red R, green G, blue B. Before a picture is stored as a JPEG file, it is translated into another net: the brightness Y and two colour numbers b and r. The way *back* is, with rounded numbers of the standard,

$$\begin{aligned} R &= Y + 1.402\,r \\ G &= Y - 0.344\,b - 0.714\,r \\ B &= Y + 1.772\,b \end{aligned}$$

And the brightness is Y = 0.299 R + 0.587 G + 0.114 B.

- (a) What are the three arrows of the new net, in the language (R, G, B)? What do points with b = r = 0 look like?
- (b) Find the new address of a yellow flower, (R, G, B) = (200, 190, 60). You do not need to invert a matrix.
- (c) By mistake r becomes 10 too large. By how much do R, G and B change? And the brightness?
- (d) The eye sees fine detail in brightness, but only coarse detail in colour. So for each square of 2 by 2 points most cameras store four values of Y, but only one b and one r. How much is saved? Why can you not do the same with R, G and B?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Read the columns. Y has the arrow (1, 1, 1), b has (0, −0.344, 1.772), and r has (1.402, −0.714, 0). Points with b = r = 0 have R = G = B: they are grey, from black to white. *The first arrow is the whole black-and-white picture.*

(b) Y = 0.299 · 200 + 0.587 · 190 + 0.114 · 60 = 59.8 + 111.53 + 6.84 = 178.17. Then solve the first and the last line:

$$\begin{aligned} r &= (200 - 178.17)/1.402 = 15.57 \\ b &= (60 - 178.17)/1.772 = -66.69 \end{aligned}$$

Bright, a little to the red side, and far away from blue. That is what we call yellow.

(c) Red rises by 14.02, green falls by 7.14, blue stays. The brightness changes by 0.299 · 14.02 − 0.587 · 7.14 = 4.19 − 4.19 = 0. *The net is built so that the two colour arrows do not touch the brightness at all.*

(d) In place of 4 · 3 = 12 numbers you store 4 + 1 + 1 = 6. Half is saved before the real packing begins. In the net (R, G, B) each number carries brightness. If you store G only once for four points, you lose fine detail in 59 per cent of the brightness, and the picture becomes blurred. *First you must separate what the eye sees sharply from what it does not. That is a change of basis.*

**Check.** The green of the flower: 178.17 + 0.344 · 66.69 − 0.714 · 15.57 = 178.17 + 22.94 − 11.12 = 189.99, so 190 up to rounding ✓.

**Answer:** (a) (1, 1, 1), (0, −0.344, 1.772), (1.402, −0.714, 0), and grey. (b) (178.17, −66.69, 15.57). (c) +14.02, −7.14, 0, and the brightness stays. (d) Half.

</details>

**9.** A coil of copper wire has 50.0 ohms at 20 °C. Copper resists more when it is warm. One data sheet writes this around 20 degrees, with the coefficient 0.00393:

$$\text{ohms} = 50.0\,\bigl(1 + 0.00393\,(t - 20)\bigr)$$

Another data sheet writes "coefficient 0.00427" and means the same copper.

- (a) A formula of this kind has two numbers. In the net with the arrows "1" and "t − 20", the coil has the address (50, 0.1965). Find its address in the net "1" and "t".
- (b) Write the translation as a matrix.
- (c) Where does 0.00427 come from? Does one of the sheets contain a mistake?
- (d) A motor runs hot. Its coil now has 61.8 ohms. How hot is it? A technician takes 0.00427 from the second sheet and puts it into the formula of the first one. How large is the error, and in which direction?
- (e) A sensor gives $$3 + 0.5(t - 20) + 0.01(t - 20)^2$$. Write it in powers of t, with a 3 by 3 matrix.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 50 + 0.1965(t − 20) = 50 − 3.93 + 0.1965t. The address is (46.07, 0.1965).

(b) The columns are the arrows of the first net, written in the second one. "1" is (1, 0). "t − 20" is (−20, 1).

$$\begin{pmatrix} 1 & -20 \\ 0 & 1 \end{pmatrix}\begin{pmatrix} 50 \\ 0.1965 \end{pmatrix} = \begin{pmatrix} 46.07 \\ 0.1965 \end{pmatrix}$$

(c) The second sheet starts at 0 °C. There the coil has 46.07 ohms, and 0.1965/46.07 = 0.00427. Both sheets are right. *The rise per degree is the same, 0.1965 ohms. But each sheet divides it by the resistance at its own starting temperature.* So the coefficient is not a property of copper alone. It belongs to copper *and* to the net.

(d) 61.8/50 = 1.236, and 0.236/0.00393 = 60.1. So the coil has 80.1 °C. The technician finds 0.236/0.00427 = 55.3, so 75.3 °C. That is 5 degrees too cold, and this is the dangerous direction: the insulation ages faster than they believe.

(e) "$$(t - 20)^2$$" is 400 − 40t + t², with the address (400, −40, 1):

$$\begin{pmatrix} 1 & -20 & 400 \\ 0 & 1 & -40 \\ 0 & 0 & 1 \end{pmatrix}\begin{pmatrix} 3 \\ 0.5 \\ 0.01 \end{pmatrix} = \begin{pmatrix} -3 \\ 0.1 \\ 0.01 \end{pmatrix}$$

So it is $$-3 + 0.1t + 0.01t^2$$.

**Check.** At t = 20 the sensor must give 3: −3 + 2 + 4 = 3 ✓. For the coil at 20 degrees: 46.07 + 3.93 = 50 ✓.

**Answer:** (a) (46.07, 0.1965). (c) Another starting point, no mistake. (d) 80.1 °C. The mixture gives 75.3 °C, 5 degrees too low. (e) $$-3 + 0.1t + 0.01t^2$$.

</details>

**10.** Two equal swings hang side by side on the same beam. The beam gives way a little, so the two disturb each other, as if a weak rubber band ran from one to the other. Let $$x_1$$ and $$x_2$$ be how far they are away from rest. Their accelerations are

$$\begin{pmatrix} x_1'' \\ x_2'' \end{pmatrix} = -\begin{pmatrix} 4.3 & -0.3 \\ -0.3 & 4.3 \end{pmatrix}\begin{pmatrix} x_1 \\ x_2 \end{pmatrix}$$

(times in seconds; here the two strokes are derivatives, and not new addresses). A child sits on each swing. One of them is pulled back 40 centimetres and let go. The other sits still.

- (a) Each equation contains both unknowns. Use the net (1, 1), (1, −1). What becomes of the matrix, and what do the two arrows mean?
- (b) $$x'' = -\omega^2 x$$ describes a swing that goes back and forth as $$\cos(\omega t)$$ (lesson 9.7). Find ω for both arrows.
- (c) Write the start in the new net, let each part swing for itself, and translate back.
- (d) After how many seconds does the first swing stand almost still for a moment? Where is the movement then?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Send the arrows through. (1, 1) becomes (4, 4). (1, −1) becomes (4.6, −4.6). So the table is diag(4, 4.6). (The net stands still, so P consists of fixed numbers. That is why the accelerations are translated with the same P as the places.) The first arrow is "both swing together": the rubber band is never stretched. The second is "both swing against each other": the band pulls as well, and so everything is faster. *In this net the two unknowns no longer disturb each other.*

(b) ω = √4 = 2 and ω = √4.6 = 2.145 per second.

(c) The start (40, 0) is 20 · (1, 1) + 20 · (1, −1), so the address is (20, 20). Each number swings for itself:

$$\begin{aligned} x_1 &= 20\cos 2t + 20\cos 2.145t \\ x_2 &= 20\cos 2t - 20\cos 2.145t \end{aligned}$$

(d) The first swing stands still when the two waves cancel each other, so when the second is ahead by half a turn: 0.145t = π, which gives t = 21.7 seconds. At this time the second swing makes its full 40 centimetres. *The whole movement has wandered over.* Then it comes back.

{% include figure.html name="cb-swings" caption="The first swing (top) hands its movement over to the second (bottom), and after 43 seconds it has it back." %}

This is the beat of lesson 6.11. There two tones were added. Here nobody has added anything on purpose. The tones appear because we have chosen the net in which they exist one by one.

**Check.** At t = 0: 20 + 20 = 40 and 20 − 20 = 0 ✓. Trace: 4 + 4.6 = 8.6 = 4.3 + 4.3 ✓.

**Answer:** (a) diag(4, 4.6), together and against each other. (b) 2 and 2.145 per second. (c) 20 cos 2t ± 20 cos 2.145t. (d) After 21.7 seconds. The other child has it.

</details>

### Stretch

**11.** Wallpapers and crystals repeat. There are two arrows $$\mathbf u$$ and $$\mathbf v$$, so that the shifts which carry the pattern onto itself are exactly the mixtures $$m\mathbf u + n\mathbf v$$ with *whole* numbers m and n. Many patterns can also be turned: by a quarter turn, a honeycomb by a sixth. Nobody has ever found a repeating pattern that you can turn by a fifth. Prove that there can be none.

- (a) Suppose that a turn by the angle θ carries the pattern onto itself. Why does it carry every shift of the pattern to another shift of the pattern?
- (b) What can you say about the table of the turn in the net $$\mathbf u, \mathbf v$$? And about its trace?
- (c) What is the trace of the same turn in the usual net? Put both together, and list all angles that are possible.
- (d) Why is a fifth of a turn impossible? An eighth?
- (e) A starfish and many flowers have five equal arms. Why is this no contradiction?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Turn the pattern back, shift it, turn it forward again. Each of the three steps carries the pattern onto itself, so all three together do so too. And all three together are again a shift, in the turned direction. So the turned arrow is a shift of the pattern.

(b) $$\mathbf u$$ lands on a shift of the pattern, and those have whole addresses. So column 1 consists of whole numbers. The same holds for $$\mathbf v$$. *The table has four whole numbers, and so its trace is a whole number.*

(c) In the usual net the table has cos θ twice on its diagonal. The trace is 2 cos θ. The trace does not depend on the net. So **2 cos θ must be a whole number**, and because of −1 ≤ cos θ ≤ 1 only five values are left (turns the other way round, such as −60° or 300°, belong to the same rows):

| 2 cos θ | θ | the turn goes into 360° |
| --- | --- | --- |
| 2 | 0° | – |
| 1 | 60° | 6 times |
| 0 | 90° | 4 times |
| −1 | 120° | 3 times |
| −2 | 180° | 2 times |

(d) For a fifth, θ = 72° and 2 cos 72° = 0.618. For an eighth, 2 cos 45° = 1.414. Neither is a whole number. (Two fifths, 144°, give −1.618. That does not help either.)

(e) A starfish does not repeat. It has no shifts at all, so there is no net of whole numbers. A single figure can be turned by any part of a circle. Only *repeating and turning together* are so choosy.

**Check.** The honeycomb of Example 1: the table has the rows (0, −1) and (1, 1), whole numbers, trace 1 ✓.

*A story belongs to this.* In 1982 Dan Shechtman saw a sharp pattern of points with tenfold symmetry in an alloy of aluminium and manganese. According to this proof a crystal cannot do that. Many colleagues did not believe it for years. But the proof was right, and so was the measurement: the alloy is orderly *without repeating*. In 2011 Shechtman received the Nobel Prize in Chemistry. *A proof tells you exactly which assumption has to be given up.*

**Answer:** The trace is a whole number and equals 2 cos θ. Only 1, 2, 3, 4 and 6 steps to a full turn are possible, not 5 and not 8.

</details>

**12.** A satellite is to be turned by 90 degrees about the slanted axis (1, 2, 2), against the clock when you look from the tip of the axis back to the satellite. The computer needs a 3 by 3 matrix for this.

- (a) In which net is the turn easy? Take (1, 2, 2)/3 and (2, 1, −2)/3 as the first two arrows, and find the third one with the cross product.
- (b) Write down the turn in this net, and then in the usual one.
- (c) Test the result with the axis and with the trace.
- (d) Show: a turn by the angle θ about any axis has the trace 1 + 2 cos θ. Then find angle and axis of the turn with the table

$$B = \frac13\begin{pmatrix} 2 & -1 & 2 \\ 2 & 2 & -1 \\ -1 & 2 & 2 \end{pmatrix}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The third arrow is the cross product of the first two:

$$\tfrac19(-6, 6, -3) = \tfrac13(-2, 2, -1)$$

It is the arrow $$\mathbf w$$ of Problem 5, turned around. In this way the net is a right hand, and "against the clock" keeps its meaning.

(b) The first arrow stays. The second goes to the third, and the third to minus the second:

$$D = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 0 & -1 \\ 0 & 1 & 0 \end{pmatrix}$$

The net is orthonormal, so $$A = PDP^{\mathsf T}$$. PD has the columns (1, 2, 2)/3, (−2, 2, −1)/3 and (−2, −1, 2)/3, and

$$A = \frac19\begin{pmatrix} 1 & -4 & 8 \\ 8 & 4 & 1 \\ -4 & 7 & 4 \end{pmatrix}$$

(c) A(1, 2, 2) = (1 − 8 + 16, 8 + 8 + 2, −4 + 14 + 8)/9 = (9, 18, 18)/9 = (1, 2, 2) ✓. The axis stays where it is. The trace is (1 + 4 + 4)/9 = 1. In D it is 1 + 0 + 0 = 1 ✓.

(d) Take the axis as the first arrow and complete it to an orthonormal net. In this net the turn has 1, cos θ, cos θ on its diagonal. The trace is 1 + 2 cos θ there, and so in every net. *You can read the angle of any turn in space from three numbers.*

For B the trace is 6/3 = 2, so 2 cos θ = 1 and θ = 60°. The axis is the arrow that stays. In every row of B the sum is 3/3 = 1, so (1, 1, 1) stays.

(That B is a turn at all you see from its columns: length 1, right angles, and determinant +1. The trace alone does not prove it. And the trace does not say in which sense the turn goes, since cos(−θ) = cos θ.)

**Check.** The first column of A has the length √(1 + 64 + 16)/9 = 1 ✓, and columns 1 and 2 give −4 + 32 − 28 = 0 ✓.

**Answer:** (b) A is the matrix above. (d) 60 degrees about (1, 1, 1).

</details>

**13.** Glass looks the same in all directions. Wood does not. What does this mean for the tables?

- (a) Show that the machine cI, "everything times c", has the same table in *every* net.
- (b) Now let A have the entries a, b (first row) and c, d (second row), and let its table be the same in every net. Take the net (1, 0), (0, 2). What follows for b and c?
- (c) Now take the net (1, 0), (1, 1). What follows for a and d? What have you proved?
- (d) A more modest wish: the table shall be the same only in all nets that come from the usual one by a *turn*. Take a quarter turn. What form must A have? Do all machines of this form satisfy the wish? Where have you seen them before?
- (e) Somebody measures how a plate conducts heat, and finds the table with the rows (3, 1), (1, 3). "Both numbers on the diagonal are equal, so the material is the same in all directions." Is that right?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$P^{-1}(cI)P = c\,P^{-1}P = cI$$.

(b) With P = diag(1, 2) the new table has the rows (a, 2b) and (c/2, d). It is to be the same as before, so 2b = b and c/2 = c. Both are 0.

(c) Now A is diag(a, d). (1, 0) goes to a times itself, with the address (a, 0). (1, 1) goes to (a, d) = (a − d)(1, 0) + d(1, 1), with the address (a − d, d). For the table to stay, a − d must be 0. So A = aI. *Only the machine "everything times one number" has no preferred net.*

(d) Take the net (0, 1), (−1, 0). A sends the first arrow to (b, d) and the second to (−a, −c). Written in the net, these are (d, −b) and (−c, a). So the new table has the rows (d, −c) and (−b, a). It is to be A, so d = a and c = −b:

$$\begin{pmatrix} a & b \\ -b & a \end{pmatrix}$$

These are the machines that turn and stretch, the complex numbers of lesson 7.4. And *all* of them satisfy the wish. Complex multiplication does not care about the order, so turning, then A, then turning back is A again.

(e) No. Take the net (1, 1), (1, −1). (1, 1) goes to (4, 4), and (1, −1) to (2, −2). The table there is diag(4, 2). In one slanted direction the plate conducts twice as well as in the other. *Equal numbers on the diagonal say nothing, as long as the other two are not 0.*

**Check.** For (e): trace 6 = 4 + 2 ✓, determinant 8 = 9 − 1 ✓. And diag(4, 2) is not a multiple of I, as it should be.

**Answer:** (b) b = c = 0. (c) a = d, only cI. (d) Turn and stretch, rows (a, b), (−b, a). (e) No. It is diag(4, 2) in the net (1, 1), (1, −1).

</details>

## In a paper

Saleh Ashkboos and eight co-authors, "QuaRot: Outlier-Free 4-Bit Inference in Rotated LLMs", presented at the conference NeurIPS in 2024.

A large language model consists of billions of numbers, and each usually takes 16 bits. With 4 bits it would fit into a much smaller computer. But 4 bits can only tell 16 different values apart. So the numbers of a list are rounded very coarsely: the largest one gets the value 7 (or −7), and all the others must be content with whole steps in between.

For the numbers that run through the model this goes wrong, and the authors say why:

> quantizing the activations is hard as they have large outlier elements

(*Quantizing* means rounding to few steps. *Activations* are the lists of numbers that travel from layer to layer.) If one number in the list is 20 times as large as the rest, it sets the step for all. The small ones are all rounded to 0 and are lost.

**The idea.** An outlier is a large *entry*. And entries belong to the net, not to the vector. So take another net:

> QuaRot rotates LLMs in a way that removes outliers from the hidden state without changing the output, making quantization easier.

Which net? The authors take one that spreads every single entry evenly over all places. For two numbers it is, up to the length, the net of the stereo from Problem 6: sum and difference. For four numbers:

$$H = \frac12\begin{pmatrix} 1 & 1 & 1 & 1 \\ 1 & -1 & 1 & -1 \\ 1 & 1 & -1 & -1 \\ 1 & -1 & -1 & 1 \end{pmatrix}$$

A matrix like this is called a **Hadamard matrix**. The columns have length 1 and stand at right angles, so H is an orthogonal matrix. It is also its own table on its side, so HH = I: *turning twice brings everything back.*

**Count along.** Take the list $$\mathbf x = (21, 1, -1, 1)$$. The largest number is 21, so one step is 21/7 = 3. The small ones are a third of a step, and are rounded to 0. What is left is (21, 0, 0, 0). The error has the length √3 = 1.73.

Now turn first: $$H\mathbf x = (11, 9, 11, 11)$$. No outlier any more. One step is 11/7 = 1.57. The three elevens are exactly 7 steps. The 9 is 5.73 steps, is rounded to 6, and becomes 9.43. The error is 0.43. Turn back, and you have (21.21, 0.79, −0.79, 0.79). The error is still 0.43, because a turn does not change a length. *Four times better, with exactly the same number of bits.*

{% include figure.html name="cb-quarot" caption="The same vector in two nets, with the 4-bit steps as thin lines. On the left the outlier sets the step, and the small entries vanish. On the right all entries are about equal, and every one of them finds a step close by." %}

And why does the model not notice anything? The next layer calculates dot products $$\mathbf w\cdot\mathbf x$$ with its fixed weights. If you turn the weights as well, once and for all, before the start, then $$(H\mathbf w)\cdot(H\mathbf x) = \mathbf w\cdot\mathbf x$$. It costs nothing while the model runs. The turn has been multiplied into the table.

**Work it.** (a) Do the same with $$\mathbf x = (20, 1, -2, 3)$$: find both errors. (b) Find a list of four numbers that gets an outlier *because* it is turned. The authors therefore change some signs before turning, by chance. Does that spoil the right angles? (c) In the model there is also a step that replaces every negative entry by 0. Take the list (1, −1) and turn it with the 2 by 2 matrix. Show that you may not simply leave the turn in place here. (d) An orthogonal matrix has $$QQ^{\mathsf T} = I$$. The paper continues: "A Hadamard matrix is an orthogonal matrix with entries drawing from {+1,−1}." What is wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) One step is 20/7 = 2.857. The list becomes 7, 0, −1 and 1 steps, so (20, 0, −2.857, 2.857), with the error √(1² + 0.857² + 0.143²) = 1.32. Turned: (11, 7, 10, 12), one step is 12/7 = 1.714, and this gives 6, 4, 6 and 7 steps, so (10.29, 6.86, 10.29, 12). The error is √(0.714² + 0.143² + 0.286²) = 0.78.

(b) Since HH = I, you can read the example backwards: (11, 9, 11, 11) turns into (21, 1, −1, 1). A turn can also *make* an outlier, if the list happens to look like a column of H. Such lists are rare, but in a model they need not be. With random signs, for instance (11, −9, 11, 11), the turn gives (12, 10, −10, 10), and all is well. The signs are a diagonal matrix with ±1. It mirrors some axes, so it is orthogonal, and a product of orthogonal matrices is orthogonal.

(c) $$\tfrac{1}{\sqrt2}(1 + (-1), 1 - (-1)) = (0, \sqrt2)$$. No entry is negative, so the step changes nothing, and turning back gives (1, −1). But the right answer is (1, 0). *A step that looks at the single entries belongs to its net.* So the authors must turn back before it, and turn once more after it.

(d) With entries of ±1 each column has the length √n, not 1. Then $$HH^{\mathsf T} = nI$$. The matrix needs the factor 1/√n. In their formula for the 2 by 2 matrix the authors have it, and their program must have it too, otherwise everything would become larger with every layer. Only the sentence is inaccurate.

</details>

**What came out.** The quality is measured with a number called perplexity. The lower, the better. For three sizes of the model Llama 2 the authors report:

| | small | middle | large |
| --- | --- | --- | --- |
| 16 bits | 5.47 | 4.88 | 3.32 |
| 4 bits, random turn | 7.45 | 5.84 | 4.07 |
| 4 bits, Hadamard | 6.10 | 5.40 | 3.79 |

Four methods without a turn stand beside it in the paper, and for the small model they reach between 6.03 and 83.12. With 6.03 the best of them is even a little better here than the Hadamard turn with 6.10. But it keeps 128 entries of each list in higher precision, and so it does not get by with 4 bits alone. So even a turn by chance is not bad. But the Hadamard turn is better. A reason lies near: it spreads a single large entry *perfectly* evenly, while a turn by chance gives it larger and smaller shares. The authors do not say this. They only report the numbers.

**Read closely.** First, the direction. In one section the first tables of a block are multiplied by Q and the last by $$Q^{\mathsf T}$$. In the next section it is the other way round. Both are right, because it only matters that the two belong together: what goes in must come out again. But if you want to rebuild it, choose *one* section and stay with it. This is the mistake of Example 3, and in a model with 80 layers you do not see the robot running away.

Second, a slip. The turn for all heads of a layer consists of two parts, one inside each head, of the size $$d_h$$, and one across the heads, of the size $$n_h$$ (the number of heads). After the first part is done,

> it remains to apply (Hdh ⊗ I) to Wout

But the part across the heads has the size $$n_h$$, as the formula just above it says and also the next line. You need not understand the sign ⊗ to find this. *Compare the sizes.* It is the same check as with dominoes.

**Four things for a reader.** First, if a paper "rotates" something, ask what happens to the length (nothing) and where the turn is undone. Second, ask which steps look at single entries. There the net matters. Third, look for the factor 1/√n in front of every matrix of ±1. Fourth, "P" and "Pᵀ" are often swapped between two papers, because one writes its vectors as columns and the other as rows. Test with one vector before you believe a formula.

## In code

Optional. Nothing later depends on it.

The program translates machines from one net into another, with exact fractions. It repeats the board, the friend's printer and the honeycomb.

```python
from fractions import Fraction


def on_its_side(rows):
    return [list(column) for column in zip(*rows)]


def times(a, b):
    columns = on_its_side(b)
    return [[sum(x * y for x, y in zip(r, c)) for c in columns] for r in a]


def inverse(rows):
    n = len(rows)
    work = [[Fraction(x) for x in row] + [Fraction(i == j) for j in range(n)]
            for i, row in enumerate(rows)]
    for c in range(n):
        i = next(i for i in range(c, n) if work[i][c] != 0)
        work[c], work[i] = work[i], work[c]
        work[c] = [x / work[c][c] for x in work[c]]
        for k in range(n):
            if k != c:
                f = work[k][c]
                work[k] = [x - f * y for x, y in zip(work[k], work[c])]
    return [row[n:] for row in work]


def in_net(machine, arrows):
    """The table of a machine in the net with these arrows."""
    p = on_its_side(arrows)
    return times(inverse(p), times(machine, p))


def from_net(table, arrows):
    """The other way: from the table in the net to the usual table."""
    p = on_its_side(arrows)
    return times(p, times(table, inverse(p)))


def trace(rows):
    return sum(rows[i][i] for i in range(len(rows)))


def show(rows):
    return "   ".join(" ".join(f"{float(x):7.3f}" for x in r) for r in rows)


if __name__ == "__main__":
    tenth = Fraction(1, 10)
    along, across = [8 * tenth, 6 * tenth], [-6 * tenth, 8 * tenth]
    board = from_net([[1, 0], [0, Fraction(95, 100)]], [along, across])
    print("board, edges   ", show(board), "  trace", float(trace(board)))
    grain = in_net(board, [along, across])
    print("board, grain   ", show(grain), "  trace", float(trace(grain)))
    fault = [[1.005, 0.015], [0.015, 1.005]]
    fault = [[Fraction(str(x)) for x in row] for row in fault]
    half = Fraction(1, 2)
    print("printer, motors", show(in_net(fault, [[half, half], [half, -half]])))
    six = [[0, -1], [1, 1]]
    turned = [[1, 0], [0, 1]]
    for step in range(1, 7):
        turned = times(six, turned)
        print("honeycomb, turn", step, turned)
```

It prints:

```text
board, edges      0.982   0.024     0.024   0.968   trace 1.95
board, grain      1.000   0.000     0.000   0.950   trace 1.95
printer, motors   1.020   0.000     0.000   0.990
honeycomb, turn 1 [[0, -1], [1, 1]]
honeycomb, turn 2 [[-1, -1], [1, 0]]
honeycomb, turn 3 [[-1, 0], [0, -1]]
honeycomb, turn 4 [[0, 1], [-1, -1]]
honeycomb, turn 5 [[1, 1], [-1, 0]]
honeycomb, turn 6 [[1, 0], [0, 1]]
```

After six turns the honeycomb is back at the start, exactly. There was nothing to round.

**Your turn.** Rebuild the experiment of the paper. Take lists of 64 random numbers, and make one of them 30. Round to 4 bits, once directly and once after a Hadamard turn with random signs, and compare the average error. Then do it without the outlier. (The turn needs no matrix: take sums and differences of neighbours, then of neighbours at distance 2, then 4, and so on, and divide by √64 at the end.)

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
import math
import random


def rounded(numbers):
    """4 bits: seven steps up and seven down, the largest gets the 7."""
    step = max(abs(x) for x in numbers) / 7
    return [round(x / step) * step for x in numbers]


def turn(numbers):
    """The Hadamard turn: sums and differences, again and again."""
    x, gap = list(numbers), 1
    while gap < len(x):
        for i in range(len(x)):
            if i & gap == 0:
                x[i], x[i + gap] = x[i] + x[i + gap], x[i] - x[i + gap]
        gap *= 2
    return [v / math.sqrt(len(x)) for v in x]


def error(numbers):
    return math.dist(numbers, rounded(numbers))


random.seed(12)
for outlier in (30, 0):
    plain = flat = 0
    for _ in range(1000):
        x = [random.gauss(0, 1) for _ in range(64)]
        if outlier:
            x[random.randrange(64)] = outlier
        signs = [random.choice((1, -1)) for _ in x]
        plain += error(x) / 1000
        flat += error(turn([s * v for s, v in zip(signs, x)])) / 1000
    print(f"outlier {outlier:2}: error {plain:.2f} as it is, {flat:.2f} turned")
one = [1.0] + [0.0] * 63
spread = [round(v, 3) for v in turn(one)]
print("one alone becomes", spread[:3], "... and back", turn(turn(one))[:3])
```

```text
outlier 30: error 7.51 as it is, 1.98 turned
outlier  0: error 0.85 as it is, 0.85 turned
one alone becomes [0.125, 0.125, 0.125] ... and back [1.0, 0.0, 0.0]
```

With an outlier the error falls to about a quarter. Without one the turn neither helps nor harms. It does not make numbers more exact. It only takes away the advantage of the one that shouts.

</details>
