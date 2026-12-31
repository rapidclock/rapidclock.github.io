---
title: "Solving Ax = b"
description: "A machine has put out a list. What went in? You learn to answer this in an orderly way that also works for a thousand unknowns: make zeros from the top down, then read off the answer from the bottom up. You learn to see from the last lines whether there is one answer, none, or a whole family, what you may still say when the data are not enough, and why a computer can give you an answer that passes every check and is still worthless. In the paper a file is rebuilt from any drops of a fountain."
level: Advanced
time: 4 h
math: true
prereqs:
  - /math/linear-algebra/matrix-multiplication/
  - /math/algebra-refresher/systems-of-linear-equations/
next:
  - /math/linear-algebra/the-inverse/
---

## The problem

A tiler has three kinds of things in the van: sacks of plaster, boxes of tiles and buckets of glue. Nobody has written down what they weigh. But there are three slips from the platform scale of the builders' yard:

| slip | sacks | boxes | buckets | kilograms |
| --- | --- | --- | --- | --- |
| 1 | 1 | 2 | 1 | 75 |
| 2 | 2 | 5 | 3 | 182 |
| 3 | 1 | 4 | 4 | 153 |

How heavy is a sack, a box, a bucket?

In lesson 1.7 you solved such things by looking for a convenient combination. With three slips that still works. With thirty you would walk in circles. You would combine rows, use one twice and forget another, and at the end find that 0 = 0.

And there is a second worry. A colleague has the same first two slips, but the third one says: 1 sack, 3 boxes, 2 buckets, 107 kilograms. Another colleague has the same as that, only with 110 kilograms at the end. *All three do the same calculation, and it ends in three completely different ways.*

**Is there a way of solving that needs no cleverness and never walks in circles? And if the slips are not enough: what can you still say?**

## Building the idea

### Step 1: One question in three languages

Write the slips as a matrix A, the unknown weights as a list $$\mathbf x$$ and the results as a list $$\mathbf b$$:

$$\begin{pmatrix} 1 & 2 & 1 \\ 2 & 5 & 3 \\ 1 & 4 & 4 \end{pmatrix}\begin{pmatrix} x \\ y \\ z \end{pmatrix} = \begin{pmatrix} 75 \\ 182 \\ 153 \end{pmatrix}$$

Now you can read the question in three ways, and each of them will be useful.

*As a machine* (lesson 12.4): A turns weights into results. It has put out $$\mathbf b$$. What went in?

*By rows* (lesson 12.3): each slip is one condition, and x + 2y + z = 75 is a plane in space. Is there a point that lies on all three planes?

*By columns* (lesson 12.1): can you mix the list $$\mathbf b$$ from the three columns? And with which amounts?

{% include figure.html name="ls-planes" caption="Three planes. They can meet in one point, they can share a whole line, or each two can meet somewhere, but never all three together." %}

### Step 2: Three moves that lose nothing

You want to change the system into a simpler one *with the same solutions*. Three moves do that:

- swap two rows,
- multiply a row by a number that is not 0,
- add a multiple of one row to another row.

Why do they lose nothing? Whoever satisfies the old rows satisfies the new ones too, because equals are added to equals. And each move can be *undone* by a move of the same kind: swap back, divide, subtract again. So whoever satisfies the new rows also satisfies the old ones. **Both directions are needed.** Multiplying a row by 0 goes in one direction only, and you never get the row back.

The letters do nothing in all of this. So leave them out, and write only the numbers, with a line in place of the equals signs:

$$\left(\begin{array}{ccc:c} 1 & 2 & 1 & 75 \\ 2 & 5 & 3 & 182 \\ 1 & 4 & 4 & 153 \end{array}\right)$$

This is called the **augmented matrix**. Each row is still an equation.

### Step 3: Down the stairs

Here is the plan that needs no cleverness. *Use the first row to clear the first column below it. Then do not touch that row again. Use the second row to clear the second column below it. And so on.*

Row 2 begins with 2. Take 2 times row 1 away from it. Row 3 begins with 1. Take row 1 away from it once:

$$\left(\begin{array}{ccc:c} 1 & 2 & 1 & 75 \\ 0 & 1 & 1 & 32 \\ 0 & 2 & 3 & 78 \end{array}\right)$$

The sacks are gone from the last two rows. What is left is a smaller problem with two unknowns. Take 2 times row 2 away from row 3:

$$\left(\begin{array}{ccc:c} 1 & 2 & 1 & 75 \\ 0 & 1 & 1 & 32 \\ 0 & 0 & 1 & 14 \end{array}\right)$$

*You cannot walk in circles here,* because each column that has been cleared stays clear: the rows below it have 0 there, and any mixture of zeros is 0.

The numbers with which you clear a column, here 1, 1, 1, are called the **pivots**. They sit like the edges of a staircase, and everything below the stairs is 0. This is the **staircase form**. (Textbooks call it the *row echelon form*.) The whole method is called **Gaussian elimination**. It is much older than Gauss. A Chinese book of calculating, the Nine Chapters, does it with counting rods about two thousand years ago.

### Step 4: Up again

Read the rows from the bottom. The last one says z = 14. The one above says y + z = 32, so y = 18. The first says x + 2y + z = 75, so x = 75 − 36 − 14 = 25. *A sack weighs 25 kilograms, a box 18, a bucket 14.*

Check with the slips, not with the staircase: 2 · 25 + 5 · 18 + 3 · 14 = 50 + 90 + 42 = 182 ✓, and 25 + 72 + 56 = 153 ✓.

{% include figure.html name="ls-stairs" caption="Down the stairs you make zeros, and up the stairs you find the unknowns, one on each step." %}

### Step 5: Three endings

Now the first colleague, with the slip 1, 3, 2 and 107 kilograms. The first two rows are as before. Row 3 minus row 1 is (0, 1, 1) and 32. And that is row 2 once more:

$$\left(\begin{array}{ccc:c} 1 & 2 & 1 & 75 \\ 0 & 1 & 1 & 32 \\ 0 & 0 & 0 & 0 \end{array}\right)$$

0 = 0. That is not a mistake. It says: *the third slip brings nothing new.* It was slip 2 minus slip 1, and you would have known it without the scale.

The second colleague has 110 instead of 107, and gets as the last row

$$0x + 0y + 0z = 3$$

*No weights in the world do that.* The slips contradict each other. Perhaps somebody had a foot on the scale.

So you can see the ending from the staircase, and it is the same for every system:

- **A row with zeros on the left and a number other than 0 on the right:** no solution.
- **No such row, and each column on the left has a pivot:** exactly one solution.
- **No such row, and some column has no pivot:** infinitely many.

Look at what is *not* in this list: "a row 0 = 0". It says only that one equation was superfluous. With five equations for three unknowns you can have two such rows and still have exactly one solution.

### Step 6: A whole family of solutions

What can the first colleague say? Column 3 has no pivot. So no row tells z, and z is a **free unknown**. Give it any value, and the rest follows: y = 32 − z and x = 75 − 2(32 − z) − z = 11 + z. Write the list and sort it:

$$\begin{pmatrix} x \\ y \\ z \end{pmatrix} = \begin{pmatrix} 11 \\ 32 \\ 0 \end{pmatrix} + z\begin{pmatrix} 1 \\ -1 \\ 1 \end{pmatrix}$$

That is a line in space (lesson 12.3). It has two parts, and each of them means something. The first list is *one* solution. The second is a *change that the scale does not notice*: make each sack 1 kilogram heavier, each box 1 kilogram lighter and each bucket 1 kilogram heavier. Then no slip changes: 1 − 2 + 1 = 0, and 2 − 5 + 3 = 0, and 1 − 3 + 2 = 0. In signs, $$A\mathbf v = \mathbf 0$$.

> **All solutions of Ax = b: one solution, plus every solution of Ax = 0.**

You know this sentence. It is how lesson 5.6 solved a rule with an added amount. A system with zeros on the right, $$A\mathbf x = \mathbf 0$$, is called a **homogeneous system**. It always has the solution $$\mathbf 0$$. The question is only whether it has others.

*And now the useful part.* "Infinitely many solutions" does not mean "we know nothing". The weights cannot be negative, so z lies between 0 and 32, the sack weighs between 11 and 43 kilograms, and the box at most 32. More than that: what do a sack *and* a box weigh together? x + y = 11 + z + 32 − z = 43. The z is gone. **Some questions have an answer although the unknowns have none.** Those are the questions that do not feel the change (1, −1, 1). If the van must only be loaded with sacks and boxes in pairs, the colleague needs no fourth slip.

### Step 7: Big systems, and small pivots

For a computer the plan is made. How much work is it? To clear below the first pivot you change about n rows with n numbers each, then n − 1 rows with n − 1 numbers, and so on. Together that is about

$$\frac{n^3}{3} \text{ multiplications}$$

For three unknowns that is a handful, and for a thousand about 330 million. A laptop does that in a fraction of a second. For a million unknowns it would be $$3\cdot10^{17}$$, and then you need other ideas (Problem 8).

*One thing can stop you:* the number that should be the pivot is 0. Then swap with a row further down that has something in this column. If there is none, the column has no pivot, and you go on to the next column with the same row.

*And one thing is worse, because it does not stop you.* The number is not 0 but tiny. In exact arithmetic that does not matter. But a computer rounds, and dividing by a tiny number makes the rounding errors huge. So every good program looks through the column and takes the *largest* number as its pivot, even if nothing forces it to swap. (Only the size counts, not the sign: −17 is a better pivot than −3.) In Problem 12 you calculate with three digits like a very small computer, and you will see what happens without this rule.

What does a move look like in the plane, where a row is a line? Take away more and more of row 1 from row 2, and watch.

{% include viz.html type="function-plot" family="hinge" caption="Row 1 stays. From row 2 you take away m times row 1. The new line turns about the crossing point, as if it were on a hinge. When it lies flat, x has gone, and you can read y. Then make the two lines parallel and try again." %}

## Where the formula comes from

**Same solutions, before and after.** Let $$\mathbf x$$ satisfy all rows of a system. If you replace row j by "row j plus m times row i", the new row holds for $$\mathbf x$$ as well: left sides and right sides have been added in the same way. Conversely, let $$\mathbf x$$ satisfy the new system. Row i is still in it, unchanged. So you may take m times row i away again from the new row j, and that is the old row j. For this argument row i must *still be there*. If you change row i and row j in one stroke, each with the old version of the other, it breaks down (Problem 9).

**Every system reaches the staircase.** Look at the first column that is not all 0. Bring a row with a number other than 0 there to the top. Clear everything below. Now forget the top row and do the same with the rest, which has one row less. After at most as many rounds as there are rows, you are finished.

**Why the three endings are the only ones.** If there is a row 0 = c with c ≠ 0, nothing can satisfy it. If there is none, choose any values for the free unknowns. Then go up the staircase. In each row that is not 0 = 0, the pivot stands in front of exactly one unknown, and all the others in that row are already known. So you get this unknown by one division, and there is exactly one value for it. If there are no free unknowns, nothing was chosen, and the solution is the only one. If there is at least one, each choice gives another solution, and there are infinitely many. *Two solutions, or seven, is impossible.*

**One plus all homogeneous.** Let $$A\mathbf p = \mathbf b$$. If $$A\mathbf v = \mathbf 0$$, then $$A(\mathbf p + \mathbf v) = \mathbf b + \mathbf 0 = \mathbf b$$, so $$\mathbf p + \mathbf v$$ is a solution. And if $$\mathbf q$$ is any solution, then $$A(\mathbf q - \mathbf p) = \mathbf b - \mathbf b = \mathbf 0$$. So $$\mathbf q$$ is $$\mathbf p$$ plus a solution of the homogeneous system. Both directions together: that is all of them, and nothing else.

**More unknowns than equations.** Each row has at most one pivot. If there are more columns than rows, some column has none. So $$A\mathbf x = \mathbf 0$$ then has a free unknown, and with it a solution other than $$\mathbf 0$$. *A machine that puts out fewer numbers than it takes in always hides something.* (This does not say that $$A\mathbf x = \mathbf b$$ has a solution. The rows may contradict each other all the same.)

**The work.** In round k there are n − k rows below the pivot. For each of them you need one division and n − k multiplications on the left. Together, with the sum of the squares of lesson 5.3:

$$\begin{aligned} \sum_{k=1}^{n-1} (n-k)^2 &= \frac{(n-1)\,n\,(2n-1)}{6} \\ &\approx \frac{n^3}{3} \end{aligned}$$

The divisions, the right side and the way up need only about n² each. For large n they hardly count.

**Elimination is a product.** Write down the numbers you used on the way: 2 times row 1 from row 2, 1 times row 1 from row 3, 2 times row 2 from row 3. Put them where the zeros have appeared, with ones on the diagonal, and multiply this table by the staircase:

$$\begin{aligned} &\begin{pmatrix} 1 & 0 & 0 \\ 2 & 1 & 0 \\ 1 & 2 & 1 \end{pmatrix}\begin{pmatrix} 1 & 2 & 1 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{pmatrix} \\[4pt] &= \begin{pmatrix} 1 & 2 & 1 \\ 2 & 5 & 3 \\ 1 & 4 & 4 \end{pmatrix} \end{aligned}$$

That is A again. Row 3 says: once row 1, plus twice row 2, plus the new row 3. It is only the way back, written as a matrix. This is called the **LU decomposition**, L for *lower* and U for *upper*. (If you have swapped rows on the way, the product is A with its rows in the new order. That is why programs also hand you a list with this order. Put each new right side into the same order.) It is useful when new results come in with the same matrix, for example a new weighing every day. The expensive part, n³/3, is done once. Each new right side costs only about n². *When a program offers you a "factorisation" for a system, this is what it means.*

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Clear the first column with the first row, then leave that row alone and do the same with the rest. Each move can be undone, so no solution is lost and none is added. At the bottom you see the ending: 0 = 5 means none, a column without a pivot means a free unknown, and otherwise there is one. All solutions are one of them plus everything that A turns into 0.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Two batteries and a fridge

In an old camper van two batteries are connected side by side, and together they feed a fridge. One is new: 12.5 volts, and the resistance inside it is 0.1 ohm. The other is old: 11.6 volts and 0.2 ohm. The fridge has 4 ohms. The owner thinks: "Two batteries, so the fridge will run twice as long."

**Asked.** What currents flow, $$I_1$$ out of the new battery, $$I_2$$ out of the old one, and $$I_3$$ through the fridge?

**Plan.** There are three rules. *Nothing gets lost at a branch:* what comes out of the two batteries goes through the fridge. *Along each loop the voltage of the battery is used up:* resistance times current, added up. That gives three equations for three unknowns. Then the staircase.

**Work.** The rules, written down:

$$\begin{aligned} I_1 + I_2 - I_3 &= 0 \\ 0.1\,I_1 + 4\,I_3 &= 12.5 \\ 0.2\,I_2 + 4\,I_3 &= 11.6 \end{aligned}$$

*First make it pretty.* Multiplying a row by a number other than 0 is allowed. Row 2 times 10, row 3 times 5:

$$\left(\begin{array}{ccc:c} 1 & 1 & -1 & 0 \\ 1 & 0 & 40 & 125 \\ 0 & 1 & 20 & 58 \end{array}\right)$$

*Column 1.* Take row 1 away from row 2. Row 3 already has a 0 there.

$$\left(\begin{array}{ccc:c} 1 & 1 & -1 & 0 \\ 0 & -1 & 41 & 125 \\ 0 & 1 & 20 & 58 \end{array}\right)$$

*Column 2.* Add row 2 to row 3:

$$\left(\begin{array}{ccc:c} 1 & 1 & -1 & 0 \\ 0 & -1 & 41 & 125 \\ 0 & 0 & 61 & 183 \end{array}\right)$$

*Up again.* $$I_3 = 183/61 = 3$$. Then $$-I_2 + 123 = 125$$, so $$I_2 = -2$$. Then $$I_1 = 3 + 2 = 5$$.

**Close.** The new battery delivers 5 amperes, the fridge takes 3, and through the old battery flow **minus 2**. *A negative solution is not a mistake in the calculation.* It says that the arrow was drawn the wrong way round: the current flows *into* the old battery. The new battery feeds the fridge and charges the old one at the same time.

*Check in the original rules:* 5 − 2 − 3 = 0 ✓. 0.5 + 12 = 12.5 ✓. −0.4 + 12 = 11.6 ✓.

So the owner has it backwards. As long as the voltages are so different, the old battery is a burden and not a help. (Our model leaves out that the voltage of a battery changes while it is being charged. After some hours the two will be closer together.) *Notice that you did not need to know the direction beforehand. You draw the arrows as you like, and the signs put it right.*

{% include figure.html name="ls-circuit" caption="Two batteries and a fridge. The arrows show how the unknowns were chosen. The solution says that one of them points the wrong way." %}

### Example 2: Your move. The streets around the market

Four one-way streets run around a market square, always in the same direction: from A to B, from B to C, from C to D, and from D back to A. At each corner there is also a road to or from outside, and there the town has counting devices. In one hour 200 cars come in at A, 120 leave at B, 150 come in at C, and 230 leave at D. Nobody parks. The council wants to know how many cars drive through each of the four streets, because one of them is to become a street for playing.

Let $$x_1$$ be the number from A to B, $$x_2$$ from B to C, $$x_3$$ from C to D and $$x_4$$ from D to A.

- (a) Write down one equation for each corner, and the augmented matrix.
- (b) Bring it to staircase form. How many solutions are there?
- (c) Write all solutions as one list plus a multiple of another. What does the second list mean on the street?
- (d) The number of cars cannot be negative. What do you know for certain? Which street should become the street for playing, and what happens then to the others?
- (e) How many more counting devices are needed, and where?
- (f) One day the device at B says 140 instead of 120. What does the staircase say now, and what do you do?

<details class="check" markdown="1">
<summary>Part (a): the equations</summary>

At each corner: what drives away minus what arrives is what has come in.

$$\left(\begin{array}{cccc:c} 1 & 0 & 0 & -1 & 200 \\ -1 & 1 & 0 & 0 & -120 \\ 0 & -1 & 1 & 0 & 150 \\ 0 & 0 & -1 & 1 & -230 \end{array}\right)$$

</details>

<details class="check" markdown="1">
<summary>Part (b): the staircase</summary>

Add row 1 to row 2, then the new row 2 to row 3, then the new row 3 to row 4:

$$\left(\begin{array}{cccc:c} 1 & 0 & 0 & -1 & 200 \\ 0 & 1 & 0 & -1 & 80 \\ 0 & 0 & 1 & -1 & 230 \\ 0 & 0 & 0 & 0 & 0 \end{array}\right)$$

The last row says 0 = 0, and column 4 has no pivot. There are infinitely many solutions. The fourth corner has brought nothing new: what comes in must go out, and that is already in the other three.

</details>

<details class="check" markdown="1">
<summary>Part (c): the family</summary>

With $$x_4 = t$$:

$$\mathbf x = \begin{pmatrix} 200 \\ 80 \\ 230 \\ 0 \end{pmatrix} + t\begin{pmatrix} 1 \\ 1 \\ 1 \\ 1 \end{pmatrix}$$

The second list is a car that *drives round and round* the market looking for a place to park. It passes each of the four streets once per round and no counting device at all. The devices can never see it.

</details>

<details class="check" markdown="1">
<summary>Part (d): what is certain</summary>

$$x_4 = t$$ is not negative, so there are *at least* 200, 80, 230 and 0 cars. And the *differences* are certain: street 3 always carries 150 more than street 2.

Street 4, from D to A, is the only one that nobody needs. If you close it, then t = 0, and the others carry exactly 200, 80 and 230. Every other street would cut somebody off. (We assume that nobody changes their way because of it.)

</details>

<details class="check" markdown="1">
<summary>Part (e): one more device</summary>

One, in any of the four streets. There is one free unknown, and each of the four contains t. A fifth device at a road outside would be useless.

</details>

<details class="check" markdown="1">
<summary>Part (f): a contradiction</summary>

The right side of row 2 becomes 60 after the first step, then row 3 becomes 210, and the last row says 0 = −20. *No solution.* 20 cars have left that never came.

That is no reason to give up. Real counts nearly always contradict each other a little. Nobody solves such a system exactly. You look for the numbers that fit *best*, and how to do that is shown in lesson 12.13. But first ask whether a device is broken. A superfluous equation is the only thing that could show you this mistake, and so it was not so superfluous.

</details>

{% include figure.html name="ls-streets" caption="The four streets round the market. The counting devices stand at the four roads outside." %}

### Example 3: Off the usual path. An answer that passes the check and is worthless

A pottery wants to imitate the glaze of an old jug. A laboratory has analysed it: 56 per cent silica, 24 per cent alumina, 20 per cent flux. On the shelf are three powders, and their labels say:

| per cent | powder 1 | powder 2 | powder 3 |
| --- | --- | --- | --- |
| silica | 70 | 40 | 60 |
| alumina | 20 | 30 | 23 |
| flux | 10 | 30 | 17 |

How much of each powder makes 1 kilogram of the glaze?

**The wrong turn.** Three equations, three unknowns. The computer needs no time at all: x = −0.8, y = −0.2, z = 2. The potter checks: silica −56 − 8 + 120 = 56 ✓, alumina −16 − 6 + 46 = 24 ✓, flux −8 − 6 + 34 = 20 ✓. It is all correct. "Take 2 kilograms of powder 3 and remove 0.8 kilograms of powder 1." How?

A colleague says: "The laboratory is never exact to the last digit. Try 54, 26, 20." The computer: x = 1.8, y = 1.2, z = −2. Everything is upside down.

**What went wrong.** Do the staircase by hand. Divide all rows by 10 and take the row for flux first, because it has the 1:

$$\left(\begin{array}{ccc:c} 1 & 3 & 1.7 & 2 \\ 2 & 3 & 2.3 & 2.4 \\ 7 & 4 & 6 & 5.6 \end{array}\right)$$

Clear column 1:

$$\left(\begin{array}{ccc:c} 1 & 3 & 1.7 & 2 \\ 0 & -3 & -1.1 & -1.6 \\ 0 & -17 & -5.9 & -8.4 \end{array}\right)$$

Now take 17/3 of row 2 away from row 3. In column 3 you get −5.9 + 6.2333 = 0.3333, and on the right −8.4 + 9.0667 = 0.6667. So z = 2, as the computer said.

Look at the pivot 0.3333. It is the *difference of two numbers near 6*. These come from labels that were rounded to whole per cents. If the label of powder 3 says 23, it may be anything from 22.5 to 23.5. In fact somebody at the factory has made powder 3 from two parts of powder 1 and one part of powder 2. That has (60, 23.33, 16.67) per cent, and the label rounds this. With the exact numbers the pivot is 0. *The whole pivot is made of rounding.* And the result was divided by it.

**How to notice.** *First:* the amounts are large and have different signs, although only 1 kilogram is wanted. One amount is twice as large as the whole mixture, and the others have to take half of it away again. *Second:* a pivot is much smaller than the numbers from whose difference it came. *Third,* and this is the surest test: change the inputs, one after the other, each by as much as you do not know it, and calculate again. If the answer jumps for even one of them, it was never an answer. (Go through all of them. With 40.5 instead of 40 for the silica of powder 2 you get (−0.8, −0.2, 2.0), and all looks calm. With 23.5 instead of 23 for the alumina of powder 3 you get (−8.3, −4.1, 13.3).) The check with the original equations cannot show you that. It says that the calculation is right, not that the question was a good one.

**The right way.** Powder 3 is nothing new. So use only powders 1 and 2, with the shares s and 1 − s:

$$\begin{pmatrix} 40 + 30s \\ 30 - 10s \\ 30 - 20s \end{pmatrix}$$

For 56 per cent silica you need s = 16/30 = 0.533. Then there are 24.7 per cent alumina and 19.3 per cent flux. That is within one per cent of what the laboratory measured. *530 grams of powder 1 and 470 grams of powder 2.* And if the difference in alumina should matter, no calculation will help. Then the pottery needs a fourth powder that really is different.

{% include figure.html name="ls-glaze" caption="Each powder as a point. The three lie almost on one line. To reach a point beside that line, you would have to go far out in both directions." %}

## What people get wrong

**They change two rows at once.** *How to notice:* in each round there is one row that stays as it is. If no row has stayed, you may have lost one.

**They put the numbers in the wrong columns.** An equation without y still has a column for y, with a 0 in it. *How to notice:* write the names of the unknowns above the columns once.

**They read 0 = 0 as "infinitely many".** *How to notice:* do not count the rows of zeros. Look for a column without a pivot.

**They stop at "no unique solution".** *How to notice:* you have written nothing about what is certain. Write down the family. Then ask which question you really have, and whether the free part changes its answer.

**They trust the check.** The check finds mistakes in the calculation, not in the data. *How to notice:* change the inputs a little, one after the other, and look at the output each time.

**They think that a computer would give an error message.** Often a pivot that should be 0 comes out as 0.00000000000000006 because of rounding, and the program goes on. *How to notice:* if the equations contradict each other, you get results with 15 digits before the point. If they agree, nothing looks wrong. For the rows (0.1, 0.2, 0.3), (0.4, 0.5, 0.6), (0.7, 0.8, 0.9) with 0.6, 1.5, 2.4 on the right a common program answers (1.44, 0.11, 1.44). But (1, 1, 1) is a solution too, and so is a whole line. So look at the *pivots* and not only at the results. A pivot that is $$10^{-16}$$ times as large as the numbers you began with is a zero.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Bring each system to staircase form. Then give all solutions.

- (a) x − y + 2z = 3, 2x + y + z = 9, 3x + 3y − z = 16
- (b) x − y + 2z = 3, 2x + y + z = 9, 3x + 3y = 15
- (c) x − y + 2z = 3, 2x + y + z = 9, 3x + 3y = 17
- (d) 2y + z = 7, x + y + z = 6, 3x + y − z = 2

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Row 2 minus twice row 1, and row 3 minus three times row 1. Then row 3 minus twice row 2:

$$\left(\begin{array}{ccc:c} 1 & -1 & 2 & 3 \\ 0 & 3 & -3 & 3 \\ 0 & 0 & -1 & 1 \end{array}\right)$$

So z = −1, then 3y + 3 = 3 gives y = 0, then x = 3 + 0 + 2 = 5.

(b) The first two rows are the same. Row 3 becomes (0, 6, −6) and 6, and minus twice row 2 it is 0 = 0. Column 3 has no pivot, so z is free: 3y = 3 + 3z gives y = 1 + z, and x = 3 + y − 2z = 4 − z.

$$\begin{pmatrix} x \\ y \\ z \end{pmatrix} = \begin{pmatrix} 4 \\ 1 \\ 0 \end{pmatrix} + z\begin{pmatrix} -1 \\ 1 \\ 1 \end{pmatrix}$$

(c) Now the last row says 0 = 2. No solution.

(d) The first number is 0. Swap the first two rows. Then row 3 minus three times the new row 1 is (0, −2, −4) and −16. Add row 2 to it: −3z = −9, so z = 3. Then 2y = 4, y = 2, and x = 1.

**Check.** (b) with z = 1 gives (3, 2, 1): 3 − 2 + 2 = 3 ✓, 6 + 2 + 1 = 9 ✓, 9 + 6 = 15 ✓.

**Answer:** (a) (5, 0, −1). (b) (4 − z, 1 + z, z) for every z. (c) none. (d) (1, 2, 3).

</details>

**2.** These systems are in staircase form already. How many solutions does each have? Give all of them.

- (a) $$\left(\begin{array}{ccc:c} 1 & 2 & 0 & 4 \\ 0 & 0 & 1 & 3 \\ 0 & 0 & 0 & 0 \end{array}\right)$$
- (b) $$\left(\begin{array}{ccc:c} 1 & 2 & 0 & 4 \\ 0 & 0 & 1 & 3 \\ 0 & 0 & 0 & 1 \end{array}\right)$$
- (c) $$\left(\begin{array}{cc:c} 2 & 1 & 8 \\ 0 & 3 & 6 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{array}\right)$$
- (d) $$\left(\begin{array}{cccc:c} 1 & 0 & 2 & -1 & 5 \\ 0 & 1 & -3 & 4 & 1 \end{array}\right)$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Pivots in columns 1 and 3. Column 2 has none, so y is free: x = 4 − 2y, z = 3. It is not always the *last* unknown that is free.

(b) The last row says 0 = 1. None.

(c) Both columns have a pivot: y = 2, then 2x = 6, x = 3. Exactly one, *in spite of two rows of zeros*. Four conditions for two unknowns, and two of them were superfluous.

(d) Columns 3 and 4 have no pivot. Call the unknowns x, y, z, w. Then x = 5 − 2z + w and y = 1 + 3z − 4w, with z and w free. That is a family with two free numbers, a plane in a space of four dimensions.

**Check.** (d) with z = 1, w = 1: x = 4, y = 0. Row 1: 4 + 2 − 1 = 5 ✓. Row 2: 0 − 3 + 4 = 1 ✓.

**Answer:** (a) (4 − 2y, y, 3), infinitely many. (b) none. (c) one, (3, 2). (d) (5 − 2z + w, 1 + 3z − 4w, z, w), infinitely many.

</details>

**3.** In this system k and m are fixed numbers that you do not know yet:

$$\begin{aligned} x + y + z &= 2 \\ x + 2y + 3z &= 5 \\ x + 3y + kz &= m \end{aligned}$$

- (a) For which k and m is there exactly one solution, none, or infinitely many?
- (b) Give the solutions for k = 5 and m = 8.
- (c) Give the solution for k = 6 and m = 9. And for k = 5.01 and m = 8.03. What do you notice?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Take row 1 away from the two others: (0, 1, 2) and 3, then (0, 2, k − 1) and m − 2. Take twice row 2 away from row 3: (0, 0, k − 5) and m − 8.

If k is not 5, there is a pivot, and exactly one solution. If k = 5, the last row says 0 = m − 8. For m = 8 there are infinitely many solutions, otherwise none.

(b) z is free, y = 3 − 2z, x = 2 − y − z = −1 + z.

(c) k = 6, m = 9: z = 1, y = 1, x = 0. And k = 5.01, m = 8.03: 0.01z = 0.03, so z = 3, y = −3, x = 2. The second system differs from the one in (b) by only a few hundredths, and still it picks out one definite point of the line. With m = 8.02 it would have been z = 2, and with m = 7.97 it would have been z = −3. *Near k = 5 the solution hangs on the last digits.* If k and m come from measurements, you have the case of Example 3.

**Check.** (2, −3, 3) in the third equation: 2 − 9 + 15.03 = 8.03 ✓.

**Answer:** (a) One if k ≠ 5, none if k = 5 and m ≠ 8, infinitely many if k = 5 and m = 8. (b) (−1 + z, 3 − 2z, z). (c) (0, 1, 1) and (2, −3, 3).

</details>

**4.** True or false? Give a reason or a counterexample.

- (a) Three equations with four unknowns always have infinitely many solutions.
- (b) Four equations with three unknowns never have a solution.
- (c) If $$\mathbf p$$ and $$\mathbf q$$ are solutions of $$A\mathbf x = \mathbf b$$, then so is the point half way between them.
- (d) If $$\mathbf p$$ and $$\mathbf q$$ are solutions of $$A\mathbf x = \mathbf b$$, then so is $$\mathbf p + \mathbf q$$.
- (e) If $$A\mathbf x = \mathbf b$$ has exactly one solution for one list $$\mathbf b$$, then it has at most one for every other list.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *False.* They may contradict each other: x + y + z + w = 1 and x + y + z + w = 2, and any third equation. What is true: they never have *exactly one*.

(b) *False.* See Problem 2 (c). If the additional equations follow from the others, they do no harm.

(c) *True.* $$A\,\tfrac12(\mathbf p + \mathbf q) = \tfrac12(\mathbf b + \mathbf b) = \mathbf b$$. In fact the whole line through both consists of solutions. That is why there cannot be exactly two.

(d) *False,* unless $$\mathbf b = \mathbf 0$$. A($$\mathbf p + \mathbf q$$) is $$2\mathbf b$$. The solutions of a homogeneous system may be added, and the others may not.

(e) *True.* All solutions are one solution plus those of $$A\mathbf x = \mathbf 0$$. If for one $$\mathbf b$$ there is only one, then $$A\mathbf x = \mathbf 0$$ has only the solution $$\mathbf 0$$. This does not depend on $$\mathbf b$$. For another list there may still be none at all.

**Check.** For (e): the matrix with the rows (1, 0), (0, 1), (0, 0). For (2, 3, 0) there is one solution, for (2, 3, 1) none, and never more than one ✓.

**Answer:** (a) false, (b) false, (c) true, (d) false, (e) true.

</details>

**5.** A machine with two inputs and three outputs:

$$A = \begin{pmatrix} 1 & 2 \\ 3 & 1 \\ 1 & -3 \end{pmatrix}$$

- (a) Can it put out (4, 7, −1)? Can it put out (1, 1, 1)?
- (b) Which condition must a list $$(b_1, b_2, b_3)$$ satisfy so that the machine can put it out? Do the elimination with letters.
- (c) What does the set of all lists it can put out look like in space?

<details class="check" markdown="1">
<summary>Solution</summary>

(b) If you do this part first, (a) is free. Row 2 minus three times row 1, and row 3 minus row 1:

$$\left(\begin{array}{cc:c} 1 & 2 & b_1 \\ 0 & -5 & b_2 - 3b_1 \\ 0 & -5 & b_3 - b_1 \end{array}\right)$$

Row 3 minus row 2: 0 = $$b_3 - b_1 - b_2 + 3b_1$$. So the condition is $$2b_1 - b_2 + b_3 = 0$$.

(a) (4, 7, −1): 8 − 7 − 1 = 0, yes. Then −5y = 7 − 12 gives y = 1, and x = 2. (1, 1, 1): 2 − 1 + 1 = 2, no.

(c) $$2b_1 - b_2 + b_3 = 0$$ is a plane through 0, with the normal vector (2, −1, 1). It is the net of the two columns (lesson 12.1). Two inputs cannot fill a space of three dimensions.

**Check.** The normal vector must be orthogonal to both columns: 2 − 3 + 1 = 0 ✓ and 4 − 1 − 3 = 0 ✓.

**Answer:** (a) Yes, with the input (2, 1). No. (b) $$2b_1 - b_2 + b_3 = 0$$. (c) A plane through 0.

</details>

### In the wild

**6.** *A rocket engine.* Some spacecraft burn hydrazine, N₂H₄, with dinitrogen tetroxide, N₂O₄. The two catch fire as soon as they touch, and what comes out is nitrogen, N₂, and water, H₂O. No atom may be lost:

a N₂H₄ + b N₂O₄ gives c N₂ + d H₂O

- (a) Write one equation for nitrogen, one for hydrogen and one for oxygen. Why is it clear, before you calculate, that there is more than one solution?
- (b) Find all solutions, and the smallest one in whole numbers.
- (c) A molecule of hydrazine has the mass 32.05, and one of dinitrogen tetroxide has 92.01 (in the units of chemists). How many kilograms of N₂O₄ belong to 100 kilograms of hydrazine?
- (d) A student writes a fourth equation, "the masses on both sides are equal". What does it do to the staircase?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Nitrogen: 2a + 2b = 2c. Hydrogen: 4a = 2d. Oxygen: 4b = d. Three equations for four unknowns, all with 0 on the right, so there is a free unknown. That makes sense. If a recipe is right, so is the double recipe.

(b) With the columns a, b, c, d and everything on the left:

$$\left(\begin{array}{cccc:c} 2 & 2 & -2 & 0 & 0 \\ 4 & 0 & 0 & -2 & 0 \\ 0 & 4 & 0 & -1 & 0 \end{array}\right)$$

Row 2 minus twice row 1: (0, −4, 4, −2). Row 3 plus this row: (0, 0, 4, −3). So d is free, c = 3d/4, then −4b = −4c + 2d = −3d + 2d, so b = d/4, and a = c − b = d/2. With d = 4: (2, 1, 3, 4).

2 N₂H₄ + N₂O₄ gives 3 N₂ + 4 H₂O.

(c) To 2 · 32.05 = 64.10 belong 92.01. So 100 kilograms need 100 · 92.01/64.10 = 143.5 kilograms.

(d) It becomes 0 = 0. The mass of a molecule is the sum of the masses of its atoms, so this equation is a mixture of the three others. It brings nothing new, but it is a good check.

**Check.** Nitrogen: 4 + 2 = 6 ✓. Hydrogen: 8 = 8 ✓. Oxygen: 4 = 4 ✓.

**Answer:** (a) 2a + 2b = 2c, 4a = 2d, 4b = d. (b) Every multiple of (2, 1, 3, 4). (c) 143.5 kg. (d) A row 0 = 0.

</details>

**7.** *Why a scanner turns around the patient.* In a CT scanner X-rays pass through the body, and for each ray the device measures how much it was weakened. That is the sum of what the pieces of tissue on its way have contributed. Take a tiny body with only four pieces, a and b in the upper row, c and d in the lower one. The four rays along the rows and columns give a + b = 7, c + d = 9, a + c = 6, b + d = 10.

- (a) Find all solutions. Which pattern of changes do these four rays never see?
- (b) No piece can have a negative value. What do you know for certain?
- (c) The device turns by 45°, and a ray through a and d gives 5. What now? Would a ray through b and c have done as well?
- (d) A body with 3 × 3 pieces is measured along its three rows and three columns. How many free unknowns are left at least? Give an invisible pattern.
- (e) What does this mean for a real picture with 512 × 512 points?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) From row to row: b = 7 − a, c = 6 − a, d = 9 − c = 3 + a, and b + d = 10 says 10 = 10. So one unknown is free. With a = t the solutions are (t, 7 − t, 6 − t, 3 + t). The invisible pattern is (1, −1, −1, 1): plus on one diagonal, minus on the other. Each ray meets one plus and one minus.

(b) t lies between 0 and 6. And d − a = 3 for certain, as well as b − c = 1.

(c) a + d = 2t + 3 = 5, so t = 1: a = 1, b = 6, c = 5, d = 4. A ray through b and c gives 13 − 2t. It contains t as well, so it would have done just as well. A second ray along a row would be useless.

(d) There are 6 rays, but the three rows together give the same sum as the three columns. So at most 5 of them are new. There are 9 unknowns, and so at least 9 − 5 = 4 are free. An invisible pattern: the one from (a) in a corner, and 0 everywhere else.

(e) 262,144 unknowns. So the device needs measurements in very many directions, and that is why it turns. With too few directions there are patterns that the scanner cannot see, or that it invents.

**Check.** 1 + 6 = 7 ✓, 5 + 4 = 9 ✓, 1 + 5 = 6 ✓, 6 + 4 = 10 ✓, 1 + 4 = 5 ✓.

**Answer:** (a) (t, 7 − t, 6 − t, 3 + t); the pattern (1, −1, −1, 1). (b) t from 0 to 6; d − a = 3 and b − c = 1. (c) (1, 6, 5, 4); yes. (d) At least 4. (e) Many directions are needed.

{% include figure.html name="ls-scan" caption="Four rays along rows and columns do not see the chequered pattern. A ray at 45 degrees does." %}

</details>

**8.** *Heat in a block of concrete.* A square block lies below a furnace. Its upper side is at 80 °C, the left at 20 °C, the right at 40 °C, and the lower side stands in ice water at 0 °C. After some time nothing changes any more, and then each point inside has the mean temperature of its four neighbours. Take only four points inside, $$T_1$$ and $$T_2$$ in the upper row and $$T_3$$ and $$T_4$$ in the lower one.

- (a) Write the four equations.
- (b) Solve them. (Look first: what happens if you add the equations for $$T_1$$ and $$T_4$$?)
- (c) Another way: guess 0 everywhere and replace each temperature by the mean of its neighbours, always all four at once. Do it three times. How does the error of $$T_1$$ change?
- (d) After how many rounds are all errors below 0.01 °C?
- (e) An engineer takes 1000 × 1000 points. Why is the plain staircase a bad idea there, and why does the method of (c) still work?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$T_1$$ has the neighbours above (80), left (20), $$T_2$$ and $$T_3$$. And so on:

$$\begin{aligned} 4T_1 - T_2 - T_3 &= 100 \\ 4T_2 - T_1 - T_4 &= 120 \\ 4T_3 - T_1 - T_4 &= 20 \\ 4T_4 - T_2 - T_3 &= 40 \end{aligned}$$

(b) Let s = $$T_1 + T_4$$ and u = $$T_2 + T_3$$. Adding the first and the last: 4s − 2u = 140. Adding the two in the middle: 4u − 2s = 140. So s = u = 70. Then $$T_1 = 170/4 = 42.5$$, $$T_2 = 190/4 = 47.5$$, $$T_3 = 90/4 = 22.5$$, $$T_4 = 110/4 = 27.5$$. *Seeing a structure first saves more than any method.*

(c) From (0, 0, 0, 0):

$$\begin{aligned} \text{round 1:} &\quad 25,\; 30,\; 5,\; 10 \\ \text{round 2:} &\quad 33.75,\; 38.75,\; 13.75,\; 18.75 \\ \text{round 3:} &\quad 38.125,\; 43.125,\; 18.125,\; 23.125 \end{aligned}$$

$$T_1$$ is too low by 17.5, then 8.75, then 4.375. The error halves each time.

(d) After round k it is $$17.5/2^{k-1}$$, for all four points. It is below 0.01 when $$2^{k-1}$$ is above 1750, so k − 1 = 11 and k = 12.

(e) A million unknowns, and the matrix has $$10^{12}$$ places. But only five in each row are not 0. Elimination fills in many of the zeros. The method of (c) never changes the matrix. A round costs only about four million small operations. (For so many points it needs very many rounds, because heat moves only one point per round. Good programs combine both ideas.)

**Check.** The mean of the four corners of the calculation: 42.5 + 47.5 + 22.5 + 27.5 = 140, a mean of 35. The mean of the four sides is also 35 ✓.

**Answer:** (b) 42.5, 47.5, 22.5 and 27.5 °C. (c) The error halves. (d) 12. (e) The matrix is almost empty, and the method of (c) leaves it so.

{% include figure.html name="ls-slab" caption="The block with the temperatures of its sides and the four points inside." %}

</details>

**9.** *Find the mistake.* A programmer wants to make elimination faster. The rows shall be changed *at the same time*, each on its own processor, and each with the old values of the others. For the system x + y = 5 and x − y = 1 the program does this: "row 1 becomes row 1 plus row 2, and row 2 becomes row 2 plus row 1." It reports: "infinitely many solutions, x = 3 and y is free."

- (a) What is the correct solution? How does the wrong report come about?
- (b) Which of these steps are allowed? For each allowed one say how to undo it. *First:* row 2 becomes row 1 minus row 2. *Second:* row 2 becomes twice row 2 minus three times row 1. *Third:* row 1 becomes row 1 minus row 2, and at the same time row 2 becomes row 2 minus row 1. *Fourth:* row 2 is multiplied by (k − 1), where k is a number you do not know.
- (c) What may really be done at the same time in elimination?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) (3, 2). The program makes 2x = 6 out of row 1, and 2x = 6 out of row 2 as well. Two different conditions have become the same one twice. *One of them is lost,* and nothing on the screen shows it. The solution (3, 2) is still among those reported, but many wrong ones have come in.

(b) *First:* allowed. It is "multiply by −1, then add row 1". Undo: do the same once more. *Second:* allowed, "times 2, then minus three times row 1". Undo: add three times row 1, then halve. *Third:* not allowed. The two new rows are negatives of each other, and again a condition is lost. *Fourth:* allowed only if k is not 1. For k = 1 the row becomes 0 = 0. You must treat this case separately, and people forget it.

(c) In each round *one* row stays, the one with the pivot. All rows below it can be changed at the same time, because each of them needs only itself and the pivot row. That is what fast programs do.

**Check.** (3, 2): 5 ✓ and 1 ✓. And (3, 7) satisfies the report, but 3 + 7 is not 5 ✓.

**Answer:** (a) (3, 2); both rows became the same. (b) First and second yes, third no, fourth only for k ≠ 1. (c) All rows below the pivot row.

</details>

**10.** *A colour the lamp cannot make.* A stage lamp mixes red, green and blue light. A light meter with three sensors shows at full power (6, 3, 0) for red, (2, 7, 1) for green and (2, 1, 9) for blue. Light adds up. Each colour can be set from 0 to 1.

- (a) Which settings give (10, 11, 10)? And which give (5, 5.5, 5)? Answer without elimination.
- (b) The director wants a deep turquoise, (1.5, 6.75, 5.5). Find the settings with the staircase.
- (c) What does the result mean? What does the meter show if you do the nearest obvious thing?
- (d) The maker builds in a fourth kind of light, cyan. How many solutions are there then in general, and what is that good for?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) (10, 11, 10) is the sum of the three columns, so all at 1. The second is half of it, so all at 0.5.

(b) Row 1 divided by 2 is (3, 1, 1) and 0.75. Row 2 minus this: (0, 6, 0) and 6. *That was lucky:* g = 1 at once. Row 3: 1 + 9b = 5.5, so b = 0.5. Then 3r + 1 + 0.5 = 0.75, so r = −0.25.

(c) The system has exactly one solution, and it is useless: *minus* a quarter of red. No lamp takes light away. This colour cannot be made with these three. With red at 0 the meter shows (3, 7.5, 5.5): too much in the first sensor, so the colour is paler than wanted. The people who first measured how the eye mixes colours met the same thing. They helped themselves by adding red light to the *other* side, to the colour that was to be matched. That is what a minus means here.

(d) Four unknowns and three equations: if they do not contradict each other, one unknown is free. So for many colours there is a whole family of settings, and you may choose the one that needs the least power, or the one that spares the red diodes.

**Check.** −1.5 + 2 + 1 = 1.5 ✓, −0.75 + 7 + 0.5 = 6.75 ✓, 0 + 1 + 4.5 = 5.5 ✓.

**Answer:** (a) (1, 1, 1) and (0.5, 0.5, 0.5). (b) (−0.25, 1, 0.5). (c) The colour cannot be made; with red at 0 it is (3, 7.5, 5.5). (d) A family with one free number, to save power for example.

</details>

### Stretch

**11.** *How long does it take?* A computer does $$10^{10}$$ multiplications a second.

- (a) About how long does elimination take for n = 1,000, for n = 100,000 and for n = 1,000,000?
- (b) A bridge is calculated for 200 different loads, with the same matrix, n = 10,000. How long does it take if each load is done from the beginning, and how long with the LU decomposition of this lesson? Take n² multiplications for each load.
- (c) Along a railway line there are n points, and each equation contains only a point and its two neighbours. So in each row only three numbers next to each other are not 0. About how many multiplications does the staircase need now? (Assume that no swaps are needed.) What does this mean for n = 1,000,000?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$n^3/3$$ is $$3.3\cdot10^8$$, so 0.03 seconds. For n = 100,000 it is a million times as much, $$3.3\cdot10^{14}$$: 33,000 seconds, about 9 hours. For a million it is a thousand times that again: 33 million seconds, a little more than a year. *Ten times as many unknowns, a thousand times the work.*

(b) One elimination: $$3.3\cdot10^{11}$$ multiplications, 33 seconds. 200 times: 6,700 seconds, almost two hours. With L and U: 33 seconds once, and then 200 · $$10^8$$ = $$2\cdot10^{10}$$, that is 2 seconds. Together 35 seconds.

(c) Below each pivot only *one* row has something to be cleared. In it you need one division, one multiplication on the left and one on the right. On the way up there are one multiplication and one division per row. That is about 5n in all. For a million points: five million operations, less than a thousandth of a second. *Not the size of the matrix decides, but its pattern.*

**Check.** For (c) nothing outside the three numbers appears: the pivot row has a 0 where the row below has a 0 on the right of its three ✓.

**Answer:** (a) 0.03 s, about 9 hours, about a year. (b) Almost 2 hours against 35 seconds. (c) About 5n, for a million points less than a millisecond.

</details>

**12.** *A computer with three digits.* After each single operation this computer rounds to three significant digits. It is to solve 0.0004x + 1.2y = 2.4 and 1.5x + 1.4y = 5.8.

- (a) What does it get if it takes the first row as the pivot row?
- (b) And if it swaps the rows first?
- (c) What is the exact solution, roughly?
- (d) At which moment did (a) go wrong? No digit was calculated carelessly.
- (e) Somebody multiplies the first equation by 100,000. Now its first number is 40, and that is the largest in the column. Does the rule "take the largest pivot" still help?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The multiplier is 1.5/0.0004 = 3750. Then 1.4 − 3750 · 1.2 = 1.4 − 4500 = −4498.6, rounded −4500. And 5.8 − 3750 · 2.4 = 5.8 − 9000 = −8994.2, rounded −8990. So y = 8990/4500 = 2.00 (rounded). Then 0.0004x = 2.4 − 2.4 = 0, so x = 0.

(b) The multiplier is 0.0004/1.5 = 0.000267. Then 1.2 − 0.000374 = 1.20 and 2.4 − 0.00155 = 2.40. So y = 2.00, and 1.5x = 5.8 − 2.8 = 3, x = 2.00.

(c) About (2.0006, 1.9993). So (b) is right to three digits, and (a) has x completely wrong.

(d) At −4498.6. There 1.4 was swallowed almost whole, and in the same way 5.8 was damaged. *The second equation, with everything it knew about x, was drowned in a multiple of the first.* The tiny pivot is only the reason for the huge multiplier. Large multipliers are the sign.

(e) No. The multiplier is now small, 1.5/40 = 0.0375, but 0.0375 · 120,000 = 4500, and the same thing happens: y = 2.00 and x = 0. So a careful program compares a pivot with the largest number *in its own row*. The scale of an equation is arbitrary, and a good rule must not depend on it. But many common programs look only at the column. So choose the units yourself so that the largest numbers of all rows have about the same size, before you start.

**Check.** Put (0, 2) into the second equation: 2.8 instead of 5.8. The check finds this mistake, because this time the calculation was wrong, and not the data ✓.

**Answer:** (a) (0, 2). (b) (2, 2). (c) (2.0006, 1.9993). (d) When 1.4 and 5.8 were added to numbers in the thousands. (e) No.

</details>

**13.** *The electrician has made a mess.* In a corridor there are n lamps in a row, and under each one a switch. But each switch changes its own lamp *and* the lamps right next to it: on becomes off, and off becomes on. Count with 0 and 1 only, and let 1 + 1 = 0.

- (a) Why does it not matter in which order you press, and why is it useless to press a switch twice?
- (b) Three lamps, all on. Write the system for "all off" and solve it with the staircase. (Calculate with 1 + 1 = 0. Then minus is the same as plus.)
- (c) Three lamps: can you reach every pattern from every other?
- (d) Two lamps: which patterns can be switched off?
- (e) Five lamps: show that pressing 1, 2, 4 and 5 changes nothing. What follows for the number of solutions? Which patterns can be switched off?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) For each lamp only the *number* of changes counts, and of this only whether it is even or odd. So the presses simply add up, and two presses of one switch are 1 + 1 = 0.

(b) Let $$x_i$$ be 1 if you press switch i. Lamp 1 is changed by switches 1 and 2, lamp 2 by all three, lamp 3 by 2 and 3. Each lamp must be changed once:

$$\left(\begin{array}{ccc:c} 1 & 1 & 0 & 1 \\ 1 & 1 & 1 & 1 \\ 0 & 1 & 1 & 1 \end{array}\right)$$

Add row 1 to row 2: (0, 0, 1) and 0. Swap rows 2 and 3:

$$\left(\begin{array}{ccc:c} 1 & 1 & 0 & 1 \\ 0 & 1 & 1 & 1 \\ 0 & 0 & 1 & 0 \end{array}\right)$$

So $$x_3 = 0$$, $$x_2 = 1$$, $$x_1 = 0$$. Press only the one in the middle.

(c) Yes. Each column has a pivot and there is no row of zeros, so there is exactly one solution for each right side.

(d) Both switches change both lamps. So only "both on" and "both off" can be switched off. If one lamp is on, one will always be on.

(e) Lamp 1 is changed by 1 and 2, lamp 2 by 1 and 2, lamp 3 by 2 and 4, lamp 4 by 4 and 5, lamp 5 by 4 and 5. Each of them twice, so nothing changes. So (1, 1, 0, 1, 1) solves the homogeneous system. Is there another one? Lamp 1 stays as it is only if switches 1 and 2 are both pressed or both not. Then lamp 2 says that switch 3 is not pressed, lamp 3 says that 4 does the same as 2, and lamp 4 says that 5 does the same as 4. So switch 1 decides everything, and only one unknown is free. *Here a free unknown gives not infinitely many solutions but two,* because it can only be 0 or 1. There are 32 ways to press, and they come in pairs that do the same. So only 16 of the 32 patterns can be switched off.

Which ones? Count the lit lamps among 1, 2, 4 and 5. Every switch changes exactly two of these: switch 1 changes 1 and 2, switch 2 the same (and 3), switch 3 changes 2 and 4, switch 4 changes 4 and 5, and so does 5. So whether this number is even or odd never changes. It must be even. That is a half of all patterns, 16, so it is exactly those.

**Check.** (b): the middle switch changes all three ✓.

**Answer:** (b) Press the middle one. (c) Yes. (d) Both on or both off. (e) Two solutions or none; the number of lit lamps among 1, 2, 4 and 5 must be even.

</details>

## In a paper

David J. C. MacKay, "Fountain codes", IEE Proceedings: Communications 152 (2005), pages 1062 to 1068.

A film is sent to ten thousand homes at the same time, cut into K packets. Each home loses some packets, and each home loses others. If everybody asks for the missing ones again, the sender drowns in requests. In the example of the paper only one packet in a thousand is lost, and still almost every packet is missing in some home.

The paper describes another way. The sender does not send the packets themselves, but *mixtures*. For each new packet it throws a coin for each of the K pieces of the file, and adds up the pieces with heads. Adding means here: bit by bit, with 1 + 1 = 0, as with the lamps of Problem 13. In a formula, with the coins $$G_{kn}$$, each 0 or 1:

$$t_n = \sum_{k=1}^{K} s_k\,G_{kn}$$

The receiver knows which pieces went into each packet, because both sides use the same random numbers. So each packet that arrives is *one equation* for the unknown pieces $$s_1$$ to $$s_K$$. The author has a picture for this:

> The encoder of a fountain code is a metaphorical fountain that produces an endless supply of water drops

You hold a bucket under it. It does not matter which drops you catch and which you miss. As soon as there are enough, you solve a system of linear equations.

{% include figure.html name="ls-fountain" caption="A file of three pieces and four drops. Lines show which pieces are mixed in a drop. The numbers below are what the drops contain." %}

**How many drops are enough?** With fewer than K there is a free unknown. With exactly K it may work, but a drop can be a mixture of others and bring nothing new. The author works out the chance that K random drops are enough: 0.289, for every K larger than 10. "That's not great", he writes, "but it's promisingly close to 1." And with E drops more than K, the chance of *failing* is at most

$$\delta(E) \le 2^{-E}$$

There is no K in it. For a file with a hundred pieces or a million, ten extra drops are enough in 999 of 1,000 cases.

**Work it.** (a) The example of the figure is from the paper. A file has three pieces of one bit each. Four drops have arrived: $$t_1 = s_1 = 1$$, $$t_2 = s_1 + s_2 + s_3 = 0$$, $$t_3 = s_2 + s_3 = 1$$, $$t_4 = s_1 + s_2 = 1$$. Find the file. Which drop was superfluous? (b) The author then describes a decoder that needs no staircase. Look for a drop that contains only *one* piece. Then you know this piece. Take it out of all other drops, and look again. Try it with the three drops $$s_1 + s_2 = 1$$, $$s_2 + s_3 = 1$$, $$s_1 + s_2 + s_3 = 0$$. Then try the staircase. (c) Work out the chance that three random drops are enough for three pieces. (d) Show the bound $$2^{-E}$$. (Think of a pattern of changes that no drop notices.) How many extra drops do you need so that only one receiver in a million fails? (e) Suppose the sender sends plain pieces, picked at random, and no mixtures. By the paper you then need about $$K\ln(K/\delta)$$ of them to have all pieces with the chance 1 − δ. Compare for K = 10,000 and δ = 0.01.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$s_1 = 1$$. From $$t_4$$: $$s_2 = 1 + 1 = 0$$. From $$t_3$$: $$s_3 = 1 + 0 = 1$$. The file is 1, 0, 1. And $$t_2$$: 1 + 0 + 1 = 0 ✓. It is $$t_1 + t_3$$, so of these three any one would have been superfluous. But $$t_4$$ was needed. Without it, changing $$s_2$$ and $$s_3$$ together would go unnoticed.

(b) No drop contains only one piece. The quick decoder stops before it has begun. The staircase goes on:

$$\left(\begin{array}{ccc:c} 1 & 1 & 0 & 1 \\ 0 & 1 & 1 & 1 \\ 1 & 1 & 1 & 0 \end{array}\right)$$

Add row 1 to row 3: (0, 0, 1) and 1. So $$s_3 = 1$$, $$s_2 = 0$$, $$s_1 = 1$$. *The information was all there. The quick method could not get at it.* So its drops must be mixed in a special way, with many small mixtures and a few large ones, and it needs a few per cent more of them. In return it is much faster: about $$K\ln K$$ steps instead of $$K^3$$. Most of the paper is about this exchange.

(c) The first drop must not be empty: 7 of the 8 mixtures are good. The second must be neither empty nor equal to the first: 6 of 8. The third must be none of the mixtures of the first two, and there are 4 of these: 4 of 8. Together 7 · 6 · 4/512 = 0.328. For larger K more factors come in, but they are close to 1, and the product falls only to 0.289.

(d) All solutions are one solution plus a solution of the homogeneous system. So the receiver fails only if there is a pattern of changes, not all 0, that no drop notices. Take one such pattern. A random drop does not notice it if it contains an even number of the changed pieces. That happens with the chance 1/2, however many pieces are changed: throw the coin of one changed piece last, and this coin decides between even and odd. All K + E drops miss it with the chance $$2^{-(K+E)}$$. There are fewer than $$2^K$$ patterns. So the chance that *some* pattern stays unnoticed is less than

$$2^K\cdot 2^{-(K+E)} = 2^{-E}$$

For one in a million you need $$2^E$$ = 1,000,000, so E = 20.

(e) 10,000 · ln(1,000,000) = 138,000 plain pieces. Of the mixtures 10,007 are enough, because $$2^{-7}$$ is less than 0.01. *With plain pieces you wait at the end for the last missing one, and nearly every piece that comes is one you have. A mixture nearly always brings something new.*

</details>

**Read closely.** The summary says that the receiver can recover the file once he has "received any N packets, where N is just slightly greater than the original file-size K". Section 3 shows that this is not quite so. It is *nearly always* true, and the word for that is δ. A summary may say it like this. If you build something with it, take the version with δ. And next to the formula for $$t_n$$ the text speaks of the pieces "for which $$G_{nk}$$ is 1", while in the formula it is $$G_{kn}$$. Whoever programs from the text has the table transposed.

**Four things for a reader.** First, "random mixtures" in a paper means: each piece of data is an equation. Ask how many are really new. Second, when a method recovers something, look for the pattern it cannot see. That is the homogeneous system. Third, if a quick method stops, that does not mean that the information is missing. Fourth, everything in this lesson also works with 0 and 1 and the rule 1 + 1 = 0. You only need numbers with which you can add, multiply, and divide by everything except 0.

## In code

Optional. Nothing later depends on it.

The program builds the staircase with exact fractions, so that no pivot is made of rounding. It finds one solution and the free directions, and it tries the three weighing slips from the beginning of the lesson.

```python
"""The staircase, with exact fractions, and its three endings."""
from fractions import Fraction


def staircase(rows):
    """Return the staircase form and the columns that have a pivot."""
    m = [[Fraction(v) for v in row] for row in rows]
    top, pivots = 0, []
    for c in range(len(m[0]) - 1):
        found = [i for i in range(top, len(m)) if m[i][c] != 0]
        if not found:
            continue                       # no pivot: a free unknown
        i = found[0]
        m[top], m[i] = m[i], m[top]        # swap
        for i in range(top + 1, len(m)):
            k = m[i][c] / m[top][c]
            m[i] = [a - k * b for a, b in zip(m[i], m[top])]
        pivots.append(c)
        top += 1
    return m, pivots


def climb(m, pivots, free):
    """Go up the stairs, with given values for the free unknowns."""
    x = [Fraction(0)] * (len(m[0]) - 1)
    for c, value in free.items():
        x[c] = Fraction(value)
    for r in reversed(range(len(pivots))):
        c = pivots[r]
        known = sum(m[r][j] * x[j] for j in range(c + 1, len(x)))
        x[c] = (m[r][-1] - known) / m[r][c]
    return x


def solve(rows):
    """One solution and the free directions, or None."""
    m, pivots = staircase(rows)
    if any(row[-1] != 0 and not any(row[:-1]) for row in m):
        return None
    free = [c for c in range(len(rows[0]) - 1) if c not in pivots]
    one = climb(m, pivots, {c: 0 for c in free})
    ways = []
    for c in free:
        moved = climb(m, pivots, {d: int(d == c) for d in free})
        ways.append([a - b for a, b in zip(moved, one)])
    return one, ways


def text(v):
    return "(" + ", ".join(str(a) for a in v) + ")"


if __name__ == "__main__":
    slips = [[1, 2, 1, 75], [2, 5, 3, 182]]
    for third in ([1, 4, 4, 153], [1, 3, 2, 107], [1, 3, 2, 110]):
        result = solve(slips + [third])
        print("third slip", third)
        if result is None:
            print("   no solution")
        else:
            one, ways = result
            print("   one solution", text(one))
            for way in ways:
                print("   plus any multiple of", text(way))
```

```text
third slip [1, 4, 4, 153]
   one solution (25, 18, 14)
third slip [1, 3, 2, 107]
   one solution (11, 32, 0)
   plus any multiple of (1, -1, 1)
third slip [1, 3, 2, 110]
   no solution
```

The function `climb` is used twice. With all free unknowns at 0 it gives one solution. With one of them at 1 it gives another, and the difference is a free direction.

**Your turn.** Build a fountain. A drop is a random row of 50 bits, and the bits of a Python number can serve as such a row. Then `^` is the addition with 1 + 1 = 0. You need no right side: ask only how many drops it takes until each column has its pivot. Do it for many files, and compare with the bound of the paper.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
import random


def add(rows, packet):
    """Try to give a packet its place on the stairs. Bits are numbers."""
    while packet:
        step = packet.bit_length()
        if step not in rows:
            rows[step] = packet
            return True                    # it brings something new
        packet ^= rows[step]               # 1 + 1 = 0
    return False                           # it became 0 = 0


def drops_needed(k):
    rows, drops = {}, 0
    while len(rows) < k:
        drops += 1
        add(rows, random.getrandbits(k))
    return drops


random.seed(6)
k, files = 50, 20000
extra = [drops_needed(k) - k for _ in range(files)]
print("extra drops   share of files not yet complete   bound")
for e in range(0, 9, 2):
    late = sum(x > e for x in extra) / files
    print(f"{e:7}{late:25.4f}{2.0 ** -e:21.4f}")
print("average number of extra drops:", sum(extra) / files)
```

```text
extra drops   share of files not yet complete   bound
      0                   0.7106               1.0000
      2                   0.2294               0.2500
      4                   0.0629               0.0625
      6                   0.0152               0.0156
      8                   0.0038               0.0039
average number of extra drops: 1.6105
```

The function keeps one row for each step of the stairs. A new drop walks down: at each step that is taken already, the row standing there clears its first bit. Either it finds a free step, or it becomes 0 = 0. On average 1.6 extra drops are enough, for a file of any size. And without extra drops 71 of 100 receivers are not yet finished, just as the paper says: 1 − 0.289 = 0.711.

</details>
