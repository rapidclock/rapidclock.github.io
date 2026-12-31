---
title: "The Inverse"
description: "Can a matrix be undone, once and for all? You build the machine that runs another machine backwards, find it with the staircase, and get the short rule for two by two. You learn which matrices have no inverse and what they have thrown away, why the order turns round when you undo two steps, when you should not calculate an inverse at all, and why an inverse with large numbers turns a whisper of noise into a roar. In the paper a secret code is built on inverses, and you break it with one word."
level: Advanced
time: 4 h
math: true
prereqs:
  - /math/linear-algebra/solving-linear-systems/
  - /math/functions/inverse-functions/
next:
  - /math/linear-algebra/determinants/
---

## The problem

Somebody sings and plays the guitar, and two microphones record it. The first stands in front of the mouth, the second in front of the guitar. But sound does not keep to its microphone. The first one hears the voice in full and the guitar at half strength. The second hears the guitar in full and the voice at 0.4 of its strength:

$$\begin{aligned} m_1 &= v + 0.5\,g \\ m_2 &= 0.4\,v + g \end{aligned}$$

Afterwards the voice turns out a little too loud. If you make the first track quieter, you make a part of the guitar quieter as well. What you would like to have is the voice alone and the guitar alone.

For one moment that is a small system of equations. If the microphones show 8 and 6.4, you solve it as in lesson 12.6 and find v = 6 and g = 4. But a recording has 44,100 such moments *in every second*. The numbers 0.5 and 0.4 are the same each time, and only the right side changes.

**Can you undo the mixing itself, once, instead of solving a system for every moment? And are there microphones from which nobody can ever get the voice back?**

(One thing is left out here. Sound needs time, so it reaches the two microphones not quite at the same moment. With microphones close to each other this is a small error.)

## Building the idea

### Step 1: A machine that brings everything back

The mixing is a machine M. It takes (v, g) and gives out $$(m_1, m_2)$$. We are looking for a machine that takes $$(m_1, m_2)$$ and gives back (v, g), for *every* voice and *every* guitar. "First M, then the other one" must change nothing at all. And the machine that changes nothing is the identity I.

> **The inverse of A is the matrix $$A^{-1}$$ with $$A^{-1}A = I$$ and $$AA^{-1} = I$$.**

You know the idea from functions (lesson 3.5): ln undoes $$e^x$$. The small −1 is not a power in the sense of "one divided by". There is no division by a matrix. It is a name for the machine that runs backwards, the **inverse matrix**. (For numbers the two are the same: 5 times 1/5 is 1.)

With it, $$A\mathbf x = \mathbf b$$ is solved in one line. Apply $$A^{-1}$$ on the left of both sides:

$$\mathbf x = A^{-1}\mathbf b$$

### Step 2: Find it column by column

How do you find the table of a machine? Ask where the standard basis lands (lesson 12.4). What does $$M^{-1}$$ make of (1, 0)? It gives the voice and guitar with which *only the first microphone* shows 1, and the second shows nothing. That is a system of equations: $$M\mathbf x = \mathbf e_1$$. And the second column solves $$M\mathbf x = \mathbf e_2$$.

These are two systems with the same matrix, so do them at the same time. Write both right sides next to each other. Together they are I:

$$\left(\begin{array}{cc:cc} 1 & 0.5 & 1 & 0 \\ 0.4 & 1 & 0 & 1 \end{array}\right)$$

Go down the stairs. Row 2 minus 0.4 times row 1:

$$\left(\begin{array}{cc:cc} 1 & 0.5 & 1 & 0 \\ 0 & 0.8 & -0.4 & 1 \end{array}\right)$$

Now do not read off the unknowns, but go on making zeros *upwards* too. Divide row 2 by 0.8. Then take 0.5 times row 2 away from row 1:

$$\left(\begin{array}{cc:cc} 1 & 0 & 1.25 & -0.625 \\ 0 & 1 & -0.5 & 1.25 \end{array}\right)$$

On the left stands I. So each row now says directly what an unknown is, and on the right stand the two solutions, as columns. *That is the inverse:*

$$M^{-1} = \begin{pmatrix} 1.25 & -0.625 \\ -0.5 & 1.25 \end{pmatrix}$$

> **[A, I] becomes [I, A⁻¹].**

Try it with 8 and 6.4: v = 10 − 4 = 6 and g = −4 + 8 = 4 ✓. From now on each moment costs four multiplications.

*Read the first row as a recipe:* "Take the first track a little louder, and take away 0.625 of the second." The minus takes the guitar out of the voice. You can do this at every mixing desk. You turn a track upside down and add a part of it.

{% include figure.html name="iv-mics" caption="One moment of the recording. The numbers at the lines say how strongly something goes on. What M has mixed, the inverse separates again." %}

### Step 3: Two by two, by heart

For two by two there is a rule that is worth remembering. **Swap the two numbers on the diagonal, change the sign of the two others, and divide by ad − bc:**

$$\begin{pmatrix} a & b \\ c & d \end{pmatrix}^{-1} = \frac{1}{ad - bc}\begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$$

For M it is ad − bc = 1 − 0.2 = 0.8, and 1/0.8 = 1.25 ✓. The number ad − bc is the determinant that you met in lesson 1.7. There it decided whether two lines cross. It is the same question: if it is 0, you would have to divide by 0, and there is no inverse.

### Step 4: What cannot be undone

Put both microphones in the same place. Then both hear the voice in full and the guitar at half strength:

$$\begin{pmatrix} 1 & 0.5 \\ 1 & 0.5 \end{pmatrix}$$

Now no trick in the world will help. *Different inputs give the same output.* Voice 6 and guitar 4 sound at both microphones like voice 7 and guitar 2. When you hear 8, you cannot know which it was. A machine can only be undone if it never gives the same output for two different inputs.

{% include figure.html name="iv-lost" caption="Both microphones in one place. A whole line of songs is heard as one point. From the point there is no way back to the right place on the line." %}

There is a quick way to see this. If $$A\mathbf x = A\mathbf y$$, then $$A(\mathbf x - \mathbf y) = \mathbf 0$$. So the question is whether A turns something other than $$\mathbf 0$$ into $$\mathbf 0$$. Here it does: (1, −2). The same thing happened to the blurred row of points in lesson 12.4. The pattern 1, −1, 0, 1, −1 became completely invisible.

For a square matrix all of the following say the same. *If one is true, all are:*

- A has an inverse.
- $$A\mathbf x = \mathbf 0$$ only has the solution $$\mathbf 0$$. (Nothing gets lost.)
- $$A\mathbf x = \mathbf b$$ has a solution for every $$\mathbf b$$. (Everything can be reached.)
- The staircase has a pivot in every column.

A matrix with an inverse is called **invertible**. One without is called **singular**. This also answers a question that was left open in lesson 12.5. *From AB = AC you may conclude B = C exactly when nothing gets lost in A*, that is, for a square A, when it is invertible. Then you apply $$A^{-1}$$ on the left. "Cancelling" is nothing else.

And a matrix that is not square has no inverse. From three numbers to two, something gets lost. From two to three, not everything can be reached.

### Step 5: Undo two steps

In the morning you put on first the socks and then the shoes. In the evening you do not take off the socks first. *Whoever undoes something begins with the last step:*

$$(BA)^{-1} = A^{-1}B^{-1}$$

BA means: first A, then B. To undo it, B must go first. (You have seen the same turning round with the transpose.)

Many inverses can be written down without any calculation, if you know what the machine does:

| the machine | its inverse |
| --- | --- |
| turn by α | turn by −α, the same as the transpose |
| mirror | the same mirror |
| diag(2, 5) | diag(1/2, 1/5) |
| shift by (3, 7) | shift by (−3, −7) |
| add 4 times row 1 to row 2 | take 4 times row 1 from row 2 |

*Always ask first what the machine does.* Only calculate if you do not know.

### Step 6: Do you need it at all?

In books $$\mathbf x = A^{-1}\mathbf b$$ looks like an instruction. For a computer it is a bad one. To find $$A^{-1}$$ you solve n systems instead of one. That costs about n³ multiplications, three times as much as the staircase alone, and there are more rounding errors on the way. *If you have one right side, solve the system and forget the inverse.* If you have many, keep L and U (lesson 12.6). And if the matrix is large and nearly empty, its inverse is usually full. For a railway line with a million points you would need a million times a million numbers in place of three million.

What is it good for, then? *For small matrices that are used again and again,* like the one with the microphones. *For formulas:* you can write down what you mean and transform it. And *for understanding*. The number in row i and column k of $$A^{-1}$$ answers a good question: "How much more of input i do I need, if I want one unit more of output k and everything else as it was?" You will use this reading in Example 1.

### Step 7: Almost singular

The microphones are 5 centimetres apart. The first hears voice and guitar with 1 and 0.9, the second with 0.9 and 1. The determinant is 1 − 0.81 = 0.19. That is not 0, so there is an inverse:

$$\begin{pmatrix} 5.26 & -4.74 \\ -4.74 & 5.26 \end{pmatrix}$$

Look at the size of the numbers. The voice is now the *difference of two huge things*. Each microphone also has a hiss of its own, say up to 0.1. In the voice this becomes up to 5.26 · 0.1 + 4.74 · 0.1 = 1.0. The hiss may be ten times as loud as before. *Mathematically everything is all right, and the result is useless.*

> **Large numbers in the inverse mean: small errors at the output become large errors at the input.**

So there is no sharp line between "can be undone" and "cannot". There is a slope, and the size of the numbers in $$A^{-1}$$ tells you where you stand on it. (Compare them with one over the numbers in A. The inverse of diag(0.001, 0.001) is diag(1000, 1000), and nothing about it is dangerous. It only has other units.) The remedy is not a better formula but a better place for the microphones.

{% include viz.html type="function-plot" family="undo" caption="On the left what the microphones show. The small disc says how exactly they show it. On the right what may have been sung and played. Let both microphones hear more and more of the other side, and watch how the disc is drawn out." %}

## Where the formula comes from

**Why the two halves of [A, I] do it.** Each column on the right is one system $$A\mathbf x = \mathbf e_k$$. The moves change all right sides at the same time and lose no solution. When I stands on the left, the system reads $$I\mathbf x = \dots$$, so the right column is the solution. If the staircase gets stuck, some column has no pivot. Then $$A\mathbf x = \mathbf 0$$ has a solution other than 0, and there can be no inverse.

**Why one side is enough.** The matrix X that we have found satisfies AX = I, because each of its columns solves its system. Is XA = I as well? Look at A(XA) = (AX)A = A = A · I. Both XA and I are turned into the same thing by A. And nothing gets lost in A, because every $$\mathbf b$$ is reached: $$A(X\mathbf b) = \mathbf b$$. (That the one follows from the other is shown below, under "The four sentences".) So column by column XA = I. This works for every square X with AX = I, not only for the one from the staircase. For *square* matrices you therefore need to check only one of the two products. For others that is wrong (Problem 11).

**There is only one.** Let X and Y both be inverses of A. Then X = X(AY) = (XA)Y = Y. It is again the free choice of the brackets that does the work.

**The four sentences.** Let A be square, n by n. If there is a pivot in each of the n columns, there is also one in each of the n rows, so no row 0 = c can appear. Then every $$\mathbf b$$ has a solution, exactly one, and for $$\mathbf b = \mathbf 0$$ it is $$\mathbf 0$$. And the inverse can be built as above. If some column has no pivot, there is a free unknown, so $$A\mathbf x = \mathbf 0$$ has other solutions. And some row has no pivot either. It becomes a row of zeros, and by going back through the moves you find a right side $$\mathbf b$$ for which it says 0 = 1. So all four are false together. *This is only so because there are as many rows as columns.*

**Two by two.** Multiply out:

$$\begin{aligned} &\begin{pmatrix} a & b \\ c & d \end{pmatrix}\begin{pmatrix} d & -b \\ -c & a \end{pmatrix} \\[4pt] &= \begin{pmatrix} ad - bc & 0 \\ 0 & ad - bc \end{pmatrix} \end{aligned}$$

If ad − bc is not 0, divide by it, and there is the inverse. If it is 0, the second matrix is turned into 0 by the first, although (unless all four numbers are 0) it is not 0 itself. So something gets lost, and there is no inverse. The rule has both directions.

**Inverse of a product, inverse of a transpose.** Try it out, that is proof enough:

$$\begin{aligned} (A^{-1}B^{-1})(BA) &= A^{-1}(B^{-1}B)A \\ &= A^{-1}A = I \end{aligned}$$

And if you transpose $$A^{-1}A = I$$, you get $$A^{\mathsf T}(A^{-1})^{\mathsf T} = I$$. So the inverse of the transpose is the transpose of the inverse. It is written $$A^{-\mathsf T}$$.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** The inverse is the machine that runs backwards. Its columns answer the question "which input gives only this one output?". Write I next to A and make I out of A. If that fails, A has lost something, and then nobody can bring it back. To undo two steps, begin with the last one. And look at the size of the numbers: it tells you how loud the errors will become.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: A card for the greenhouse

In a greenhouse the plants get their food with the water. There are three barrels with stock solutions. A litre of the first contains 2 grams of nitrogen and 1 gram of potassium. A litre of the second contains 1 gram of nitrogen and 1 gram of phosphorus. A litre of the third contains 1 gram of phosphorus and 1 gram of potassium. Each kind of plant and each week needs another mixture. The gardener would like a card on the wall with which anyone can work out the litres.

**Asked.** A table that turns grams (nitrogen, phosphorus, potassium) into litres of the three barrels.

**Plan.** The barrels are the columns of a matrix A, which turns litres into grams. The card is $$A^{-1}$$. Write [A, I] and make I out of A.

**Work.**

$$\left(\begin{array}{ccc:ccc} 2 & 1 & 0 & 1 & 0 & 0 \\ 0 & 1 & 1 & 0 & 1 & 0 \\ 1 & 0 & 1 & 0 & 0 & 1 \end{array}\right)$$

*Swap rows 1 and 3,* so that a 1 stands at the top. Then take twice row 1 from row 3:

$$\left(\begin{array}{ccc:ccc} 1 & 0 & 1 & 0 & 0 & 1 \\ 0 & 1 & 1 & 0 & 1 & 0 \\ 0 & 1 & -2 & 1 & 0 & -2 \end{array}\right)$$

*Take row 2 from row 3:* (0, 0, −3) and (1, −1, −2). *Divide by −3:*

$$\left(\begin{array}{ccc:ccc} 1 & 0 & 1 & 0 & 0 & 1 \\ 0 & 1 & 1 & 0 & 1 & 0 \\ 0 & 0 & 1 & -\tfrac13 & \tfrac13 & \tfrac23 \end{array}\right)$$

*Now upwards.* Take row 3 from row 2 and from row 1. On the right you then have

$$A^{-1} = \frac13\begin{pmatrix} 1 & -1 & 1 \\ 1 & 2 & -2 \\ -1 & 1 & 2 \end{pmatrix}$$

**Close.** *Check one product:* row 1 of $$A^{-1}$$ times the columns of A gives (2 + 1, −1 + 1, −1 + 1)/3 = (1, 0, 0) ✓. The other two rows work in the same way.

*Use the card.* Tomatoes need 11 grams of nitrogen, 8 of phosphorus and 9 of potassium: (11 − 8 + 9)/3 = 4 litres, (11 + 16 − 18)/3 = 3 litres, (−11 + 8 + 18)/3 = 5 litres. Test: nitrogen 8 + 3 = 11 ✓, phosphorus 3 + 5 = 8 ✓, potassium 4 + 5 = 9 ✓.

*Read a column.* The first one is (1, 1, −1)/3. It says: for *one more gram of nitrogen, and nothing else changed,* take a third of a litre more from barrel 1 and barrel 2 and a third of a litre less from barrel 3. No single barrel can do that.

*And a warning.* For (12, 3, 3) the card says 4, 4 and −1 litres. The inverse does not know that barrels cannot give less than nothing. This mixture is not possible with these barrels.

### Example 2: Your move. An island that feeds its own machines

On a small island there are two plants. One makes electricity, the other makes fresh water out of the sea. Each needs the other. For each unit of electricity the first plant itself uses up 0.1 units of electricity and 0.2 units of water for cooling. For each unit of water the second uses 0.5 units of electricity and no water.

The people on the island need 40 units of electricity and 24 units of water a day. How much must the plants produce?

- (a) Write the needs of the plants as a matrix A. If the plants produce $$\mathbf x$$, what do they use up themselves? Write down the equation for $$\mathbf x$$ with the demand $$\mathbf d$$ of the people.
- (b) Find $$(I - A)^{-1}$$ and the production.
- (c) What do the numbers in the first column of $$(I - A)^{-1}$$ mean?
- (d) A new hotel needs 4 more units of water a day. How much more must be produced? Read it from the inverse, as in (c).
- (e) Another way to think: to deliver $$\mathbf d$$, you need $$A\mathbf d$$ more for the plants, and for that again $$A(A\mathbf d)$$, and so on. Add up I + A + A² and compare.
- (f) Older plants would need more: 0.6 units of electricity for each unit of electricity, 0.8 of water for each unit of electricity, and 0.9 of electricity for each unit of water. What does the inverse say now?

<details class="check" markdown="1">
<summary>Part (a): the equation</summary>

Columns are plants, rows are what is used:

$$A = \begin{pmatrix} 0.1 & 0.5 \\ 0.2 & 0 \end{pmatrix}$$

The plants use up $$A\mathbf x$$. What is left goes to the people: $$\mathbf x - A\mathbf x = \mathbf d$$, so $$(I - A)\,\mathbf x = \mathbf d$$. *It is I − A and not 1 − A.* A number cannot be taken from a table.

</details>

<details class="check" markdown="1">
<summary>Part (b): the production</summary>

$$I - A = \begin{pmatrix} 0.9 & -0.5 \\ -0.2 & 1 \end{pmatrix}$$

ad − bc = 0.9 − 0.1 = 0.8. Swap, change signs, divide:

$$(I - A)^{-1} = \begin{pmatrix} 1.25 & 0.625 \\ 0.25 & 1.125 \end{pmatrix}$$

Production: 50 + 15 = 65 units of electricity and 10 + 27 = 37 units of water.

*Check:* the plants use 6.5 + 18.5 = 25 of electricity and 13 of water. 65 − 25 = 40 ✓, 37 − 13 = 24 ✓.

</details>

<details class="check" markdown="1">
<summary>Part (c): the first column</summary>

For *one* more unit of electricity for the people, the first plant must make 1.25 units and the second 0.25 units of water. The additional quarter goes into the plants themselves.

</details>

<details class="check" markdown="1">
<summary>Part (d): the hotel</summary>

Four times the second column: 2.5 units of electricity and 4.5 units of water. *The hotel only wanted water, and it also needs electricity.* Such tables, with several hundred branches of industry in place of two, are made for whole countries. Then you can see what more bread means for steel.

</details>

<details class="check" markdown="1">
<summary>Part (e): round by round</summary>

$$A^2 = \begin{pmatrix} 0.11 & 0.05 \\ 0.02 & 0.10 \end{pmatrix}$$

$$I + A + A^2 = \begin{pmatrix} 1.21 & 0.55 \\ 0.22 & 1.10 \end{pmatrix}$$

After two rounds you are near 1.25, 0.625, 0.25, 1.125. It is the geometric series of lesson 5.4, with a matrix in place of the ratio. There $$1 + q + q^2 + \dots = \frac{1}{1 - q}$$, and here it is $$(I - A)^{-1}$$. (Problem 12 shows why.)

</details>

<details class="check" markdown="1">
<summary>Part (f): the old plants</summary>

$$I - A = \begin{pmatrix} 0.4 & -0.9 \\ -0.8 & 1 \end{pmatrix}$$

ad − bc = 0.4 − 0.72 = −0.32. The inverse exists:

$$(I - A)^{-1} = \begin{pmatrix} -3.125 & -2.8125 \\ -2.5 & -1.25 \end{pmatrix}$$

All numbers are negative. For any demand you would have to produce *less than nothing*. That means: these plants use up more than they make. Each round of (e) needs more than the round before, and the sum never ends. *The inverse exists, and it still says "impossible".* You have to read it.

</details>

### Example 3: Off the usual path. The hill that was too dark

In a computer game light falls from above. How bright a surface looks depends on the angle between the light and the **normal vector** of the surface, the arrow that stands at right angles on it (lesson 12.3). A designer has a hill with a ramp that rises 1 metre for 2 metres forwards. The direction of the ramp is (2, 1), and its normal vector is (−1, 2). The hill is too steep, so they stretch everything to three times the length: S = diag(3, 1).

**The wrong turn.** "All arrows are stretched by S", thinks the program. The ramp gets the direction S(2, 1) = (6, 1). The normal vector gets S(−1, 2) = (−3, 2). But the hill looks wrong. It has become *flatter*, so it should be brighter under the light from above, and it has become darker.

**What went wrong.** Test it with the dot product. (6, 1) · (−3, 2) = −18 + 2 = −16. That is not 0. *The arrow no longer stands at right angles on the ramp.* A stretch keeps lines straight, but it does not keep right angles.

What is a normal vector for? It is a *question* to the directions: "Is your dot product with me 0?" The answer must stay the same when the directions are stretched. If $$\mathbf x$$ becomes $$S\mathbf x$$, then we look for a new $$\mathbf n'$$ with

$$\mathbf n'\cdot(S\mathbf x) = \mathbf n\cdot\mathbf x$$

By lesson 12.5 the left side is $$(S^{\mathsf T}\mathbf n')\cdot\mathbf x$$. So $$S^{\mathsf T}\mathbf n' = \mathbf n$$, and

$$\mathbf n' = (S^{\mathsf T})^{-1}\,\mathbf n$$

**How to notice.** The test with the dot product costs one line. But think of *when* it fails. If S is a turn, the inverse is the transpose, so $$(S^{\mathsf T})^{-1} = S$$, and the wrong program is right. If S stretches equally in all directions, only the length is wrong. So the mistake sleeps through all tests with turned and enlarged hills, and it wakes up with the first hill that is stretched in one direction only. *Test with a matrix that is neither a turn nor a plain enlargement.*

**The right way.** S is diagonal, so its transpose is S itself, and the inverse is diag(1/3, 1). The new normal vector is (−1/3, 2), or (−1, 6). Test: (6, 1) · (−1, 6) = −6 + 6 = 0 ✓. It points more steeply upwards than before, as it should on a flatter hill, and the ramp becomes brighter.

*There is something to take away here.* Lists of three numbers may look alike and still be different things. Directions are carried by S. Questions to directions, such as normal vectors, prices, or the rows of a matrix, are carried by $$(S^{\mathsf T})^{-1}$$. In the workshop of lesson 12.5 amounts and prices ran in opposite directions for the same reason.

{% include figure.html name="iv-ramp" caption="The hill before and after the stretch. The dashed arrow was stretched like everything else, and it leans. The other one was found with the inverse of the transpose." %}

## What people get wrong

**They undo two steps in the order in which they were done.** *How to notice:* write $$(BA)^{-1}BA$$ next to each other. The two matrices that touch must cancel each other.

**They put the inverse on the wrong side.** From AX = B follows $$X = A^{-1}B$$, and from XA = B follows $$X = BA^{-1}$$. *How to notice:* apply the inverse to *both* sides of the equation, on the side where A stands.

**They invert number by number.** The inverse of a table is not the table of the 1/a. That is only true for diagonal matrices. *How to notice:* multiply by A once.

**They think that an inverse exists because the computer has given one.** *How to notice:* numbers like $$10^{16}$$, or numbers much larger than one over the numbers in A.

**They write 1/A or B/A.** It is not clear on which side the inverse should stand, and the two sides give different results. *How to notice:* a fraction with a matrix below the line.

**They calculate the inverse in order to solve one system.** *How to notice:* the inverse appears only once in your program, and right behind it stands a single list.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Find the inverses, if there are any:

$$A = \begin{pmatrix} 3 & 1 \\ 5 & 2 \end{pmatrix}$$

$$B = \begin{pmatrix} 2 & 4 \\ 1 & 2 \end{pmatrix}$$

$$C = \begin{pmatrix} 4 & 3 \\ 2 & 1 \end{pmatrix}$$

- (a) Work out all three.
- (b) Solve $$A\mathbf x = (4, 7)$$ and $$A\mathbf x = (1, 0)$$ with the inverse.
- (c) For the one without an inverse: find two different inputs with the same output.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A: ad − bc = 6 − 5 = 1. So only swap and change signs:

$$A^{-1} = \begin{pmatrix} 2 & -1 \\ -5 & 3 \end{pmatrix}$$

B: 4 − 4 = 0, no inverse. C: 4 − 6 = −2.

$$C^{-1} = \begin{pmatrix} -0.5 & 1.5 \\ 1 & -2 \end{pmatrix}$$

(b) (8 − 7, −20 + 21) = (1, 1). And (1, 0) gives the first column, (2, −5).

(c) B turns (2, −1) into 0. So (0, 0) and (2, −1) have the same output, and also (1, 1) and (3, 0): both give (6, 3).

**Check.** 3 · 1 + 1 = 4 ✓, 5 + 2 = 7 ✓. For C: 4 · (−0.5) + 3 · 1 = 1 ✓ and 2 · 1.5 − 2 = 1 ✓.

**Answer:** (a) See above; B has none. (b) (1, 1) and (2, −5). (c) For example (1, 1) and (3, 0).

</details>

**2.** Write down the inverses *without calculating*. First say what each machine does.

- (a) $$\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$$
- (b) $$\begin{pmatrix} 1 & 3 \\ 0 & 1 \end{pmatrix}$$
- (c) $$\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$$
- (d) $$\begin{pmatrix} 4 & 0 \\ 0 & -2 \end{pmatrix}$$
- (e) $$\begin{pmatrix} 1 & 0 & 5 \\ 0 & 1 & -2 \\ 0 & 0 & 1 \end{pmatrix}$$
- (f) $$\begin{pmatrix} 3 & -4 \\ 4 & 3 \end{pmatrix}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A quarter turn. Undo: a quarter turn with the clock, $$\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$$.

(b) A slant: three times y is added to x. Undo: take it away, $$\begin{pmatrix} 1 & -3 \\ 0 & 1 \end{pmatrix}$$.

(c) x and y are swapped, a mirror on y = x. It is its own inverse.

(d) 4 times wide, 2 times high and upside down. Undo: diag(1/4, −1/2).

(e) A shift by (5, −2). Undo: $$\begin{pmatrix} 1 & 0 & -5 \\ 0 & 1 & 2 \\ 0 & 0 & 1 \end{pmatrix}$$.

(f) The columns are both 5 long and orthogonal: a turn, and a stretch by 5. Undo: turn back (the transpose, divided by 5, is the turning back) and shrink by 5. Together the transpose divided by 25: $$\begin{pmatrix} 0.12 & 0.16 \\ -0.16 & 0.12 \end{pmatrix}$$.

**Check.** (f): first row times first column, 3 · 0.12 + 4 · 0.16 = 0.36 + 0.64 = 1 ✓.

**Answer:** (a) the transpose, (b) with −3, (c) itself, (d) diag(1/4, −1/2), (e) shift by (−5, 2), (f) the transpose over 25.

</details>

**3.** True or false for square matrices? Give a reason or a counterexample.

- (a) $$(A + B)^{-1} = A^{-1} + B^{-1}$$
- (b) If A³ = 0, then A has no inverse.
- (c) If A² = A + I, then $$A^{-1} = A - I$$.
- (d) If BA has an inverse, then A has one, and so has B.
- (e) If all numbers in A are whole numbers and A has an inverse, then all numbers in $$A^{-1}$$ are whole.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *False.* A = B = I: on the left ½I, on the right 2I. It is already false for numbers.

(b) *True.* If there were an inverse, apply it three times to A³ = 0, and you get I = 0. That is false.

(c) *True.* A² − A = I, so A(A − I) = I. For square matrices one side is enough. (The Fibonacci machine of lesson 12.5 is such a matrix.)

(d) *True.* If $$A\mathbf x = \mathbf 0$$, then $$BA\mathbf x = \mathbf 0$$, so $$\mathbf x = \mathbf 0$$. Nothing gets lost in A, so A has an inverse. And then $$B = (BA)A^{-1}$$ is a product of two invertible matrices. *What one machine has lost, a later one cannot bring back.*

(e) *False.* C of Problem 1. By the short rule you have to divide by ad − bc. It is true for two by two if this is 1 or −1.

**Check.** (c) with the Fibonacci machine, rows (1, 1) and (1, 0): G − I has the rows (0, 1) and (1, −1), and G(G − I) has the rows (1, 0) and (0, 1) ✓.

**Answer:** (a) false, (b) true, (c) true, (d) true, (e) false.

</details>

**4.** In lesson 12.6 three weighing slips led to the matrix

$$A = \begin{pmatrix} 1 & 2 & 1 \\ 2 & 5 & 3 \\ 1 & 4 & 4 \end{pmatrix}$$

and to the weights 25, 18 and 14 kilograms.

- (a) Find $$A^{-1}$$.
- (b) The third slip should have said 154 instead of 153. How do the three weights change? Answer with one column.
- (c) The scale only shows half kilograms, so each number may be wrong by up to 0.25 kilograms. By how much can the weight of the sack be wrong in the worst case?
- (d) What do you say to somebody who writes "sack: 25.0 kilograms"?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The same moves as in lesson 12.6, now with I beside it. After going down:

$$\left(\begin{array}{ccc:ccc} 1 & 2 & 1 & 1 & 0 & 0 \\ 0 & 1 & 1 & -2 & 1 & 0 \\ 0 & 0 & 1 & 3 & -2 & 1 \end{array}\right)$$

And after going up:

$$A^{-1} = \begin{pmatrix} 8 & -4 & 1 \\ -5 & 3 & -1 \\ 3 & -2 & 1 \end{pmatrix}$$

(b) The third column: the sack 1 kilogram heavier, the box 1 lighter, the bucket 1 heavier. (26, 17, 15).

(c) The sack is 8 times slip 1 minus 4 times slip 2 plus slip 3. In the worst case all errors pull in the same direction: (8 + 4 + 1) · 0.25 = 3.25 kilograms.

(d) That the last digit is not known, and not even the one before. Between 21.75 and 28.25 kilograms everything is possible. Although the numbers in A are small and harmless, the inverse has large ones. *You see the danger only in the inverse.* Whoever wants to know the sack better should put ten sacks *alone* on the scale.

**Check.** 8 · 75 − 4 · 182 + 153 = 600 − 728 + 153 = 25 ✓.

**Answer:** (a) See above. (b) (+1, −1, +1). (c) 3.25 kg. (d) Say "between 21.75 and 28.25".

</details>

**5.** *Which side?* A, B and C are square matrices with an inverse.

- (a) Solve for X: AX = B. XA = B. AXB = C. AX + X = B. (In the last one assume that the inverse you need exists.)
- (b) A student solves XA = B for the matrices below and writes $$X = A^{-1}B$$. What do they get, what would be right, and how could they have noticed?

$$A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$$

$$B = \begin{pmatrix} 1 & 0 \\ 2 & 1 \end{pmatrix}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$X = A^{-1}B$$. $$X = BA^{-1}$$. $$X = A^{-1}CB^{-1}$$. And AX + X = (A + I)X, so $$X = (A + I)^{-1}B$$. (Not A + 1.)

(b) $$A^{-1}$$ takes the slant back:

$$A^{-1} = \begin{pmatrix} 1 & -1 \\ 0 & 1 \end{pmatrix}$$

The student gets

$$A^{-1}B = \begin{pmatrix} -1 & -1 \\ 2 & 1 \end{pmatrix}$$

Right is

$$BA^{-1} = \begin{pmatrix} 1 & -1 \\ 2 & -1 \end{pmatrix}$$

One product would have shown it. The student's X times A has the rows (−1, −2) and (2, 3), and that is not B.

**Check.** The right one times A: rows (1, 1 − 1) = (1, 0) and (2, 2 − 1) = (2, 1) ✓.

**Answer:** (a) $$A^{-1}B$$, $$BA^{-1}$$, $$A^{-1}CB^{-1}$$, $$(A + I)^{-1}B$$. (b) The inverse is on the wrong side; multiply X by A as a test.

</details>

### In the wild

**6.** *From the picture back to the field.* A camera on a mast films a sports field from straight above. A point that lies x metres to the east and y metres to the north of a corner flag appears in the picture at

$$\mathbf p = \begin{pmatrix} 6 & 8 \\ 8 & -6 \end{pmatrix}\begin{pmatrix} x \\ y \end{pmatrix} + \begin{pmatrix} 50 \\ 400 \end{pmatrix}$$

(in pixels, to the right and *downwards*, as in all pictures).

- (a) Where in the picture is a player who stands at (10, 20)?
- (b) Work out A² for this matrix A, and read off the inverse.
- (c) The program finds the ball at the pixel (370, 310). Where on the field is it?
- (d) A programmer writes "field = $$A^{-1}\mathbf p$$ − (50, 400)". What comes out for the ball, and what is wrong?
- (e) The program finds the ball only to within 3 pixels. How exactly do you know its place on the field?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) (60 + 160 + 50, 80 − 120 + 400) = (270, 360).

(b) A² has the diagonal 36 + 64 = 100 and beside it 48 − 48 = 0. So A² = 100 I, and A · (A/100) = I. The inverse is A/100: a mirror with a stretch by 10. (It is a mirror because in pictures one counts downwards.)

(c) *First* take the shift away: (320, −90). *Then* A/100: (1920 − 720)/100 = 12 and (2560 + 540)/100 = 31. The ball is at (12, 31).

(d) $$A^{-1}\mathbf p$$ is (2220 + 2480, 2960 − 1860)/100 = (47, 11). Minus (50, 400) that is (−3, −389), almost 400 metres outside the field. "First A, then shift" is undone by "first shift back, then $$A^{-1}$$". The shift is also in pixels, and it cannot be taken from metres. *The units would have shown it.*

(e) A stretches everything by the same factor of 10. So 3 pixels are 0.3 metres, in every direction.

**Check.** Put (12, 31) in: 72 + 248 + 50 = 370 ✓, 96 − 186 + 400 = 310 ✓.

**Answer:** (a) (270, 360). (b) A² = 100 I, so the inverse is A/100. (c) (12, 31). (d) (−3, −389); the shift must be undone first. (e) To 0.3 m.

</details>

**7.** *A circular reference.* The profit of a small company before bonus and tax is P. The manager gets a bonus: 10 per cent of what is left of P when *only the tax* has been taken away. The tax is 40 per cent of what is left of P when *only the bonus* has been taken away. The spreadsheet says: "Circular reference."

- (a) Write two equations for the bonus B and the tax T, and bring them into the form of a matrix times (B, T).
- (b) Find the inverse, and B and T for every P.
- (c) How much is it for P = 160,000?
- (d) Another way: begin with T = 0, work out B, from it T, from it B again, and so on. How many rounds do you need until nothing changes by more than 1? Why does it go so fast?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) B = 0.1(P − T) and T = 0.4(P − B), so B + 0.1T = 0.1P and 0.4B + T = 0.4P:

$$\begin{pmatrix} 1 & 0.1 \\ 0.4 & 1 \end{pmatrix}\begin{pmatrix} B \\ T \end{pmatrix} = \begin{pmatrix} 0.1P \\ 0.4P \end{pmatrix}$$

(b) ad − bc = 0.96:

$$\frac{1}{0.96}\begin{pmatrix} 1 & -0.1 \\ -0.4 & 1 \end{pmatrix}$$

B = (0.1 − 0.04)P/0.96 = 0.0625P and T = (0.4 − 0.04)P/0.96 = 0.375P.

(c) 10,000 bonus and 60,000 tax.

(d) T = 0, then B = 16,000, T = 57,600, B = 10,240, T = 59,904, B = 10,009.60, T = 59,996.16, B = 10,000.38, T = 59,999.85, B = 10,000.02. In each round the error is multiplied by 0.1 · 0.4 = 0.04. After four rounds nothing changes by more than 1 any more. *A circle in a table is not a mistake. It is a system of equations.*

**Check.** 10 per cent of 160,000 − 60,000 is 10,000 ✓. 40 per cent of 160,000 − 10,000 is 60,000 ✓.

**Answer:** (b) B = 0.0625P, T = 0.375P. (c) 10,000 and 60,000. (d) About four rounds; each multiplies the error by 0.04.

</details>

**8.** *Two dyes in one glass.* A drink contains a red and an orange dye. A device sends light of one colour through it and shows how much of it is swallowed. These numbers simply add up: concentration of the red dye times its strength, plus the same for the orange one. The strengths at four kinds of light (named by their wavelength in nanometres) are:

| light | red | orange |
| --- | --- | --- |
| 480 | 0.20 | 0.60 |
| 500 | 0.70 | 0.69 |
| 510 | 0.80 | 0.70 |
| 540 | 0.60 | 0.10 |

The device is right to within 0.01.

- (a) A student chooses 500 and 510, "because the signal is strongest there". Set up the matrix, with 510 in the first row, and its inverse.
- (b) In truth both concentrations are 1. The device shows 1.51 at 510 and 1.39 at 500. (The first number is wrong by 0.01.) What does the student get?
- (c) Do the same with 480 and 540, where the device shows 0.81 and 0.70.
- (d) How do you choose two kinds of light, if you have a choice? Give a rule that you can explain without the word "determinant".

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Rows (0.80, 0.70) and (0.70, 0.69). ad − bc = 0.552 − 0.49 = 0.062:

$$\begin{pmatrix} 11.13 & -11.29 \\ -11.29 & 12.90 \end{pmatrix}$$

(b) With the exact fraction: red (0.69 · 1.51 − 0.70 · 1.39)/0.062 = 0.0689/0.062 = 1.11, orange (0.80 · 1.39 − 0.70 · 1.51)/0.062 = 0.055/0.062 = 0.89. An error of less than one per cent in the reading has become an error of eleven per cent.

(c) Rows (0.20, 0.60) and (0.60, 0.10), ad − bc = 0.02 − 0.36 = −0.34. Red: (0.10 · 0.81 − 0.60 · 0.70)/(−0.34) = (−0.339)/(−0.34) = 0.997. Orange: (0.20 · 0.70 − 0.60 · 0.81)/(−0.34) = (−0.346)/(−0.34) = 1.018. The same error in the reading, and now it is at most two per cent.

(d) Choose two kinds of light at which the dyes behave *as differently as possible*: one that mainly the first dye swallows, and one that mainly the second does. Strong signals are of no use if both dyes give the same ones. Then you measure the sum twice.

{% include figure.html name="iv-dyes" caption="Each arrow shows what one of the dyes alone would give. On the left the two arrows span almost nothing, and a tiny shift of the point changes the mixture a great deal. On the right they span a wide area." %}

**Check.** 0.2 + 0.6 = 0.80 and 0.6 + 0.1 = 0.70, so 0.81 is wrong by 0.01 ✓. 0.8 + 0.7 = 1.50 and 0.7 + 0.69 = 1.39 ✓.

**Answer:** (a) Numbers of 11 to 13 in the inverse. (b) 1.11 and 0.89. (c) 0.997 and 1.018. (d) Where the two differ most.

</details>

**9.** *Can a blurred photo be made sharp?* In lesson 12.4 a row of points was blurred: each new value is a third of the sum of a point and its neighbours. At the ends one neighbour is missing. For four points the matrix is

$$W = \frac13\begin{pmatrix} 1 & 1 & 0 & 0 \\ 1 & 1 & 1 & 0 \\ 0 & 1 & 1 & 1 \\ 0 & 0 & 1 & 1 \end{pmatrix}$$

- (a) Find the inverse. (Leave the 1/3 out first.)
- (b) The blurred row is (40, 60, 90, 50). What was the original?
- (c) The second number was read as 61 instead of 60. What does the original look like now?
- (d) For *five* points there is no inverse. Say why, without calculating.
- (e) In films a computer sharpens a blurred number plate until everybody can read it. What do you think of that?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) From row 2 minus row 1 follows $$x_3$$ at once, and from row 3 minus row 4 follows $$x_2$$. That is quicker than the staircase: $$x_3 = r_2 - r_1$$, $$x_2 = r_3 - r_4$$, $$x_1 = r_1 - x_2$$, $$x_4 = r_4 - x_3$$. With the factor 3:

$$W^{-1} = 3\begin{pmatrix} 1 & 0 & -1 & 1 \\ 0 & 0 & 1 & -1 \\ -1 & 1 & 0 & 0 \\ 1 & -1 & 0 & 1 \end{pmatrix}$$

(b) 3 · (40 − 90 + 50, 90 − 50, −40 + 60, 40 − 60 + 50) = (0, 120, 60, 90).

(c) The second column times 1, that is (0, 0, 3, −3): (0, 120, 63, 87). One unit of error in the blurred picture has become three in the sharp one, and with *opposite signs next to each other*. This is how over-sharpened photos look: grainy.

(d) The pattern 1, −1, 0, 1, −1 is blurred to 0. So an input other than 0 gives 0, and something is lost.

(e) What was lost cannot be calculated back. For a mild blur and a clean picture you can get something. But the noise grows too, and for a strong blur the numbers in the inverse become so large that only noise remains. A program that shows a sharp number plate all the same has *made it up* from other pictures.

**Check.** Blur (0, 120, 60, 90): 120/3 = 40 ✓, 180/3 = 60 ✓, 270/3 = 90 ✓, 150/3 = 50 ✓.

**Answer:** (b) (0, 120, 60, 90). (c) (0, 120, 63, 87). (d) Its invisible pattern. (e) Lost is lost.

</details>

**10.** *A lens is a matrix.* For a camera a ray of light is a list of two numbers: its height y above the axis, in millimetres, and its slope u. Over a distance d the ray rises by d · u, and the slope stays. In a thin lens the height stays, and the slope becomes u − y/f. The number f is called the focal length.

{% include figure.html name="iv-lens" caption="Three rays from the top of the flower. Each is bent a little differently in the lens, and all meet on the sensor." %}

- (a) Write the matrices D for the distance and L for the lens. What are their inverses, and what do they mean?
- (b) A flower is a millimetres in front of the lens, the sensor b millimetres behind it. Find the matrix of the whole way.
- (c) The picture is sharp when all rays that leave *one* point of the flower meet in *one* point of the sensor, whatever their slope. Which of the four numbers must be 0? What rule for a, b and f follows?
- (d) f = 50 and a = 300. How far behind the lens is the sensor, and how large is the picture of a flower 40 millimetres high?
- (e) A ray hits the sensor of (d) at the height −8 with the slope 0.02. Where did it come from, and in which direction did it leave?

<details class="check" markdown="1">
<summary>Solution</summary>

(a)

$$D = \begin{pmatrix} 1 & d \\ 0 & 1 \end{pmatrix}$$

$$L = \begin{pmatrix} 1 & 0 \\ -1/f & 1 \end{pmatrix}$$

The inverses have −d in place of d and +1/f in place of −1/f. In both cases ad − bc = 1. $$D^{-1}$$ follows the ray back over the distance d. $$L^{-1}$$ is a lens with the focal length −f: it spreads the rays exactly as much as L gathers them.

(b) First the distance a, then the lens, then the distance b. $$LD_a$$ has the rows (1, a) and (−1/f, 1 − a/f). Then $$D_b$$ adds b times the second row to the first:

$$\begin{pmatrix} 1 - \tfrac bf & a + b - \tfrac{ab}{f} \\[2pt] -\tfrac1f & 1 - \tfrac af \end{pmatrix}$$

(c) The height on the sensor is (1 − b/f) · y + (a + b − ab/f) · u. It must not depend on u, so the upper right number is 0: a + b = ab/f. Divide by ab: **1/a + 1/b = 1/f**. That is the lens equation of the physics books, and here it is one number of a matrix.

(d) 1/b = 1/50 − 1/300 = 5/300, so b = 60 millimetres. The upper left number is 1 − 60/50 = −0.2. The picture is 8 millimetres high and upside down.

(e) The matrix is now

$$\begin{pmatrix} -0.2 & 0 \\ -0.02 & -5 \end{pmatrix}$$

ad − bc = 1. The inverse has the rows (−5, 0) and (0.02, −0.2). So y = 40 and u = −0.16 − 0.004 = −0.164. The ray came from the top of the flower and went downwards.

**Check.** Forwards: −0.2 · 40 = −8 ✓, and −0.02 · 40 − 5 · (−0.164) = −0.8 + 0.82 = 0.02 ✓.

**Answer:** (c) The upper right one; 1/a + 1/b = 1/f. (d) 60 mm; 8 mm, upside down. (e) From the height 40 mm, with the slope −0.164.

</details>

### Stretch

**11.** *A one-sided inverse.* Two sources of sound are recorded with *three* microphones:

$$A = \begin{pmatrix} 1 & 0 \\ 0 & 1 \\ 1 & 1 \end{pmatrix}$$

- (a) Find a matrix B with BA = I. Find a second one.
- (b) Show that there is no matrix B with AB = I.
- (c) Check that this one works too:

$$B = \frac13\begin{pmatrix} 2 & -1 & 1 \\ -1 & 2 & 1 \end{pmatrix}$$

- (d) Each microphone has a noise of its own, up to 0.3. Compare the worst errors of the first source for the B of (c) and for the simplest one of (a). And if the three noises are independent, so that their squares add up as in the theorem of Pythagoras?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The simplest: take the first two microphones and ignore the third. The rows are (1, 0, 0) and (0, 1, 0). Or use the third in place of the first: source 1 is microphone 3 minus microphone 2. The rows are (0, −1, 1) and (0, 1, 0). *There is more than one, because there are more measurements than unknowns.*

(b) AB is a 3 × 3 matrix. If it were I, then $$A(B\mathbf b) = \mathbf b$$ for every $$\mathbf b$$, so every list of three could be put out by A. But A puts out only lists whose third number is the sum of the first two. (1, 1, 1) is not among them.

(c) Row 1 times the columns of A: (2 + 0 + 1)/3 = 1 and (0 − 1 + 1)/3 = 0 ✓. Row 2: (−1 + 1)/3 = 0 and (2 + 1)/3 = 1 ✓.

(d) *Worst case:* (2 + 1 + 1)/3 · 0.3 = 0.4 for (c), and 0.3 for the simple one. So the simple one is better? *Independent noises:* $$\tfrac13\sqrt{4 + 1 + 1} \cdot 0.3 = 0.816 \cdot 0.3 = 0.245$$ against 0.3. Now (c) is better. It uses all three measurements, and their errors partly cancel. Which one is "best" depends on what you want to protect yourself against. Lesson 12.13 shows where the matrix in (c) comes from.

**Check.** For the second matrix in (a): (0 + 0 + 1, −1 + 1) = (1, 0) ✓.

**Answer:** (a) For example rows (1, 0, 0), (0, 1, 0), and rows (0, −1, 1), (0, 1, 0). (b) A does not reach every list. (d) 0.4 against 0.3 in the worst case, 0.245 against 0.3 for independent noises.

</details>

**12.** *The geometric series with matrices.*

- (a) Multiply out: $$(I - A)(I + A + A^2 + \dots + A^n)$$.
- (b) What follows if the numbers in $$A^{n+1}$$ go to 0? And if $$A^{3} = 0$$?
- (c) A toy factory makes trains. A train consists of 3 wagons and 6 single wheels (for the engine). A wagon needs 4 wheels. Write the table A "what goes directly into one piece" with the order train, wagon, wheel. Why is A³ = 0?
- (d) A shop orders 10 trains, and in addition 5 single wagons and 20 single wheels. How many pieces of each kind must be made in total? Use (b).

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$I + A + \dots + A^n - A - A^2 - \dots - A^{n+1} = I - A^{n+1}$$. Everything in between cancels, as in lesson 5.4. It works because $$A\cdot A^k = A^{k+1}$$. No two matrices have to be swapped.

(b) Let $$A^{n+1}$$ go to 0. Then nothing gets lost in I − A: if $$\mathbf x = A\mathbf x$$, then also $$\mathbf x = A^{n+1}\mathbf x$$ for every n, and that goes to $$\mathbf 0$$, so $$\mathbf x = \mathbf 0$$. So I − A has an inverse. Apply it on the left to (a): $$I + A + \dots + A^n = (I - A)^{-1}(I - A^{n+1})$$. The right side goes to $$(I - A)^{-1}$$. So the sum settles, and this is its value. (That the terms go to 0 would not be enough by itself. Think of 1 + 1/2 + 1/3 + ….) If $$A^3 = 0$$, the sum ends by itself: $$(I - A)^{-1} = I + A + A^2$$, exactly.

(c) Columns: what a train, a wagon, a wheel needs.

$$A = \begin{pmatrix} 0 & 0 & 0 \\ 3 & 0 & 0 \\ 6 & 4 & 0 \end{pmatrix}$$

A² has only one number that is not 0, 4 · 3 = 12 at the lower left: a train contains 12 wheels by way of the wagons. A³ asks for parts of parts of parts. There are none, because a wheel has no parts.

(d)

$$I + A + A^2 = \begin{pmatrix} 1 & 0 & 0 \\ 3 & 1 & 0 \\ 18 & 4 & 1 \end{pmatrix}$$

Times (10, 5, 20): 10 trains, 30 + 5 = 35 wagons, 180 + 20 + 20 = 220 wheels.

**Check.** Wheels counted directly: 35 wagons need 140, 10 engines need 60, and 20 single ones: 220 ✓.

**Answer:** (a) $$I - A^{n+1}$$. (b) $$(I - A)^{-1}$$ is the sum. (c) A wheel has no parts. (d) 10, 35 and 220.

</details>

**13.** *A small change should cost little.* A is a large matrix, and its inverse is known. Now *one* number in A changes. Must everything be calculated again? In 1950 Sherman and Morrison published a rule for this. In today's form: for two columns $$\mathbf u$$ and $$\mathbf v$$

$$\bigl(A + \mathbf u\mathbf v^{\mathsf T}\bigr)^{-1} = A^{-1} - \frac{A^{-1}\mathbf u\,\mathbf v^{\mathsf T}A^{-1}}{1 + \mathbf v^{\mathsf T}A^{-1}\mathbf u}$$

- (a) What kind of thing is $$\mathbf u\mathbf v^{\mathsf T}$$, and what is $$\mathbf v^{\mathsf T}A^{-1}\mathbf u$$? With which $$\mathbf u$$ and $$\mathbf v$$ do you change only the number in row 1 and column 1, by 1?
- (b) Prove the rule by multiplying. (Call the number in the denominator 1 + s.)
- (c) In the greenhouse of Example 1 the first barrel now contains 3 grams of nitrogen per litre and not 2. Find the new card with the rule.
- (d) How many multiplications does the rule need, roughly, compared with a new inverse?
- (e) What does it mean if the denominator is 0?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A column times a row is a whole table (lesson 12.5), and $$\mathbf v^{\mathsf T}A^{-1}\mathbf u$$ is a single number. With $$\mathbf u = \mathbf v = \mathbf e_1$$ the table has a 1 at the upper left and otherwise 0.

(b) Multiply $$A + \mathbf u\mathbf v^{\mathsf T}$$ by the right side. A times the first term is I. A times the second is $$-\frac{\mathbf u\mathbf v^{\mathsf T}A^{-1}}{1 + s}$$. Then $$\mathbf u\mathbf v^{\mathsf T}$$ times the first is $$\mathbf u\mathbf v^{\mathsf T}A^{-1}$$. And $$\mathbf u\mathbf v^{\mathsf T}$$ times the second contains the number $$\mathbf v^{\mathsf T}A^{-1}\mathbf u = s$$ in the middle, so it is $$-\frac{s\,\mathbf u\mathbf v^{\mathsf T}A^{-1}}{1 + s}$$. Together:

$$I + \mathbf u\mathbf v^{\mathsf T}A^{-1}\left(1 - \frac{1}{1 + s} - \frac{s}{1 + s}\right) = I$$

(c) $$A^{-1}\mathbf e_1$$ is the first column, (1, 1, −1)/3. $$\mathbf e_1^{\mathsf T}A^{-1}$$ is the first row, (1, −1, 1)/3. s is the number at the upper left, 1/3, so the denominator is 4/3. The table to be taken away is column times row, over 9, divided by 4/3, so over 12:

$$\frac1{12}\begin{pmatrix} 1 & -1 & 1 \\ 1 & -1 & 1 \\ -1 & 1 & -1 \end{pmatrix}$$

And the old inverse is, over 12, the rows (4, −4, 4), (4, 8, −8), (−4, 4, 8). The difference:

$$\frac14\begin{pmatrix} 1 & -1 & 1 \\ 1 & 3 & -3 \\ -1 & 1 & 3 \end{pmatrix}$$

(d) $$A^{-1}\mathbf u$$, $$\mathbf v^{\mathsf T}A^{-1}$$ and the table from both: about 3n², compared with n³. For n = 1000 that is 300 times cheaper.

(e) Then the changed matrix has no inverse. Put $$A^{-1}\mathbf u$$ into it. Out comes $$\mathbf u + s\,\mathbf u = (1 + s)\,\mathbf u = \mathbf 0$$. And $$A^{-1}\mathbf u$$ is not $$\mathbf 0$$ itself, because then s would be 0 and not −1. So something gets lost. In the greenhouse this would happen if the number in barrel 1 changed by −3, because then 1 + s = 1 − 1 = 0. No barrel holds minus one gram, so the gardener need not worry.

**Check.** New first row times the new first column (3, 0, 1): (3 + 1)/4 = 1 ✓. Times (1, 1, 0): 0 ✓. Times (0, 1, 1): 0 ✓.

**Answer:** (a) A table; a number; $$\mathbf u = \mathbf v = \mathbf e_1$$. (c) The card above. (d) 3n² against n³. (e) The new matrix is singular.

</details>

## In a paper

Lester S. Hill, "Cryptography in an algebraic alphabet", The American Mathematical Monthly 36 (1929), pages 306 to 312.

For a long time secret writing was a matter of tables, discs and secret words. In seven pages this paper makes algebra out of it. The reason is a weakness of the old ciphers. If each letter is always replaced by the same other letter, you count letters. The most frequent sign is probably an e, and soon you can read everything. So one would like to replace *whole blocks* of letters at a time. But a table for all blocks of three letters has 17,576 entries. Nobody can carry it around.

Hill's idea: a block of letters is a list of numbers, and a *matrix* is a very short table for very many lists.

**Counting with 26 letters.** Give each letter a number from 0 to 25. After 25 comes 0 again, as 0 o'clock comes after 23. So whenever a number is 26 or more, you take away 26 until it is not. You can add and multiply in this way as usual, and nearly all rules stay as they are. Only with dividing you have to be careful. The author gives the name "primary" to the twelve letters with the numbers 1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25. Only these have a reciprocal. For example 3 · 9 = 27 = 1, so 9 is the reciprocal of 3. But no number makes 2 into 1, because 2 times anything is even, and it stays even when you take away 26.

**The cipher.** Sender and receiver agree on a matrix T. The message is cut into blocks of n letters. Each block $$\mathbf x$$ becomes $$\mathbf y = T\mathbf x$$. The receiver applies $$T^{-1}$$. In the words of the author:

> Given any pair of inverse normal transformations T and T**-1 in our bi-operational alphabet, we have a device which may be applied (1) to convert any message sequence of n letters into a corresponding cipher sequence of n letters, and (2) to convert the cipher sequence back into the message sequence from which it came.

"Normal" means here: the determinant of T is one of the twelve primary letters. That is our "invertible". In ordinary numbers it is enough that ad − bc is not 0, because you can divide by everything else. With 26 letters it must be a number that *has a reciprocal*.

**Work it.** (a) The author mixes up the alphabet before he numbers it. In his numbering m = 13, i = 18, s = 12, and the matrix is

$$T = \begin{pmatrix} 11 & 0 & 3 \\ 9 & 22 & 0 \\ 6 & 7 & 11 \end{pmatrix}$$

What does the block "mis" become? (In his list 23 is b, 19 is q, 24 is t.) (b) Now simpler, with a = 0, b = 1, up to z = 25, and with blocks of two. The key is

$$K = \begin{pmatrix} 5 & 2 \\ 3 & 7 \end{pmatrix}$$

Find $$K^{-1}$$ by the short rule. (The determinant is 29 = 3.) Then read the message "phsd". (c) You are the opponent. You do not know K. But you have caught "phsd", and you know that the message was "noon". Find K. (d) At the end of the paper stands this sentence:

> It should be remarked that a cipher of type C(n) in which n>4, although easy to use, is extraordinarily difficult to "break," offering very high resistance to the methods of cryptanalysis.

What do you think of it after (c)? How many known blocks would be enough for n = 5? (e) The author encrypts the word "Mississippi", with a k at the end to fill the last block: mis sis sip pik. Suppose the opponent knows this word. Why can they *not* do as in (c)?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Row by row:

$$\begin{aligned} 11\cdot 13 + 3\cdot 12 &= 179 = 23 \\ 9\cdot 13 + 22\cdot 18 &= 513 = 19 \\ 6\cdot 13 + 7\cdot 18 + 11\cdot 12 &= 336 = 24 \end{aligned}$$

(179 − 6 · 26 = 23, and so on.) That is "bqt", as in the paper.

(b) Swap, change signs, and in place of dividing by 3 multiply by its reciprocal 9:

$$9\begin{pmatrix} 7 & -2 \\ -3 & 5 \end{pmatrix} = \begin{pmatrix} 63 & -18 \\ -27 & 45 \end{pmatrix}$$

Take away or add 26 until all numbers lie between 0 and 25:

$$K^{-1} = \begin{pmatrix} 11 & 8 \\ 25 & 19 \end{pmatrix}$$

"ph" is (15, 7): 165 + 56 = 221 = 13 and 375 + 133 = 508 = 14, that is "no". "sd" is (18, 3): 198 + 24 = 222 = 14 and 450 + 57 = 507 = 13, that is "on". The message was "noon".

(c) Write the two known blocks as the columns of a matrix P, and the two cipher blocks as the columns of C. Then *C = KP*. This is an equation for K, with P on the right side of it, so $$K = CP^{-1}$$.

$$P = \begin{pmatrix} 13 & 14 \\ 14 & 13 \end{pmatrix}$$

$$C = \begin{pmatrix} 15 & 18 \\ 7 & 3 \end{pmatrix}$$

The word is a gift: 13² + 14² = 365 = 1, and 2 · 13 · 14 = 364 = 0. So P² = I, and P is its own inverse. Then K = CP:

$$\begin{aligned} 15\cdot 13 + 18\cdot 14 &= 447 = 5 \\ 15\cdot 14 + 18\cdot 13 &= 444 = 2 \\ 7\cdot 13 + 3\cdot 14 &= 133 = 3 \\ 7\cdot 14 + 3\cdot 13 &= 137 = 7 \end{aligned}$$

*One word has given away the key,* and with it all other messages.

(d) Against somebody with pencil and paper who only counts letters or blocks, the sentence is fair. For n = 5 there are almost twelve million blocks, and hardly one appears twice. But for somebody who knows a small piece of the message, the cipher is a *system of linear equations*. For n = 5 five blocks are enough, 25 letters, if the matrix P has an inverse. A longer key does not change much. In letters there are nearly always such pieces: a greeting, a date, a name. (And a computer does not even need that. *One row* of $$K^{-1}$$ alone gives every fifth letter of the message. There are only twelve million rows, so it tries them all, and looks where the letters are as frequent as in English.)

(e) Look at the second letter of the four blocks. It is always i, and i has the number 18. Take any three of the blocks as columns of P. The second row is then (18, 18, 18), all even. Whatever you multiply it by, it stays even, and it can never become a row of I. So P has no inverse. The opponent knows a lot about K, but not everything. They need at least one block with an odd number in the middle.

</details>

{% include figure.html name="iv-cipher" caption="The two ways through the same equation. The receiver knows the matrix and looks for the message. The opponent knows a piece of the message and looks for the matrix." %}

**Read closely.** Hill does not find the inverses with the staircase but with determinants. You could think that this is only an old habit. But with 26 letters it has a reason. Try the staircase with the rows (2, 13) and (13, 2). The determinant is 4 − 169 = −165 = 17, and 17 has a reciprocal, so there is an inverse. But the staircase as you know it is stuck at the first step, because neither 2 nor 13 has a reciprocal, and you may not divide. (There is a way round: take 6 times row 1 from row 2, and row 2 becomes (1, 2). But you have to find such a way each time, and the determinants need none.) *Our rule "the staircase finds a pivot whenever there is an inverse" needs numbers in which everything except 0 can be divided by.* The author sees this quite clearly. In his concluding remarks he proposes to leave out one letter, or to add a sign, so that there are 25 or 27 of them, and then one can make a system of numbers in which every division is possible. (With 25 it takes more than counting around a circle. With 29 signs simple counting would do, because 29 is a prime number.)

**What became of it.** Nobody who needs secrecy would use this cipher alone today, for the reason in (c). But the idea was not lost. The standard AES, which protects a large part of the traffic on the internet today, also mixes its data with an invertible matrix, four by four. And between the matrices it puts a step that is *not* linear. That is the lesson from (c): a chain of matrices is one matrix, however long it is (lesson 12.5).

**Four things for a reader.** First, "extraordinarily difficult to break" is a sentence about an *opponent*. Ask what this opponent knows. Second, an equation with matrices can be solved for each of its letters. Try all of them, not only the one the author has in mind. Third, "invertible" depends on the numbers you count with. Ask by what you may divide. Fourth, when an attack or a method fails for one example, look at whether the example is special. "Noon" works in one line, and "Mississippi" does not work at all.

## In code

Optional. Nothing later depends on it.

The program makes I out of A, with exact fractions, and prints the card for the greenhouse. Then it asks for rows of 2 to 9 points whether a blur can be undone, and how large the numbers in the inverse are.

```python
from fractions import Fraction


def times(A, B):
    return [[sum(x * y for x, y in zip(row, col)) for col in zip(*B)]
            for row in A]


def inverse(A):
    """Make I out of A; what stood beside it as I is then the inverse."""
    n = len(A)
    rows = [[Fraction(x) for x in row] + [Fraction(i == j) for j in range(n)]
            for i, row in enumerate(A)]
    for j in range(n):
        below = [i for i in range(j, n) if rows[i][j] != 0]
        if not below:
            return None                      # no pivot: A has lost something
        rows[j], rows[below[0]] = rows[below[0]], rows[j]
        rows[j] = [x / rows[j][j] for x in rows[j]]
        for i in range(n):
            if i != j:
                m = rows[i][j]
                rows[i] = [x - m * y for x, y in zip(rows[i], rows[j])]
    return [row[n:] for row in rows]


def blur(n):
    return [[Fraction(abs(i - j) <= 1, 3) for j in range(n)] for i in range(n)]


if __name__ == "__main__":
    barrels = [[2, 1, 0], [0, 1, 1], [1, 0, 1]]
    card = inverse(barrels)
    for row in card:
        print("  ".join(f"{str(x):>5}" for x in row))
    print("tomatoes:", *[row[0] for row in times(card, [[11], [8], [9]])])
    print()
    for n in range(2, 10):
        X = inverse(blur(n))
        if X is None:
            print(n, "points: none")
        else:
            worst = max(sum(abs(x) for x in row) for row in X)
            print(n, "points: an error of 1 can become", worst)
```

It prints:

```text
  1/3   -1/3    1/3
  1/3    2/3   -2/3
 -1/3    1/3    2/3
tomatoes: 4 3 5

2 points: none
3 points: an error of 1 can become 9
4 points: an error of 1 can become 9
5 points: none
6 points: an error of 1 can become 15
7 points: an error of 1 can become 15
8 points: none
9 points: an error of 1 can become 21
```

With 2, 5, 8 points and so on, something is lost. For the other lengths there is an inverse, but a wrong reading of size 1 can come back as 9, and in longer rows as 21. *With exact fractions "none" is really none.* With rounded numbers the program could find a pivot of $$10^{-17}$$ in its place and give you an inverse made of nothing.

**Your turn.** Build Hill's cipher for blocks of two letters with a = 0 to z = 25. Encrypt "noon", and find the key again from the word and its cipher. And count how many of the 456,976 tables of four numbers can be used as keys.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
from itertools import product


def key_inverse(K):
    (a, b), (c, d) = K
    r = pow(a * d - b * c, -1, 26)           # fails if there is no reciprocal
    return [[r * d % 26, -r * b % 26], [-r * c % 26, r * a % 26]]


def blocks(text):
    """The letters as numbers, two by two, as the columns of a table."""
    v = [ord(c) - ord("a") for c in text]
    return [v[0::2], v[1::2]]


def text(table):
    return "".join(chr(ord("a") + x) for col in zip(*table) for x in col)


def mod(A):
    return [[x % 26 for x in row] for row in A]


key = [[5, 2], [3, 7]]
cipher = text(mod(times(key, blocks("noon"))))
print("noon becomes", cipher)
print("back:", text(mod(times(key_inverse(key), blocks(cipher)))))
print("key found:", mod(times(blocks(cipher), key_inverse(blocks("noon")))))

good = sum((a * d - b * c) % 2 == 1 and (a * d - b * c) % 13 != 0
           for a, b, c, d in product(range(26), repeat=4))
print(good, "keys of", 26 ** 4, f"= {good / 26 ** 4:.1%}")
```

```text
noon becomes phsd
back: noon
key found: [[5, 2], [3, 7]]
157248 keys of 456976 = 34.4%
```

Only about a third of all tables can be used. The others have a determinant that is even or can be divided by 13, and they turn two different messages into the same cipher. You see this in advance, without trying a single message.

</details>
