---
title: "Matrix Multiplication"
description: "Two machines, one after the other, are again a machine. Its table follows from the two tables, and the strange rule of row times column turns out to be a sum over all routes. You learn why the order matters and the brackets do not, why the choice of brackets can still save a factor of a thousand, and what the raised T is for. The paper moves one pair of brackets in a neural network, and you find out how much of the promised speed really comes from that."
level: Advanced
time: 4 h
math: true
prereqs:
  - /math/linear-algebra/matrices-as-machines/
next:
  - /math/linear-algebra/solving-linear-systems/
---

## The problem

A small workshop makes chocolates and sells them in two boxes. On the wall hang two tables. The first one says what goes into one piece, in grams:

| in one piece | nougat | marzipan | truffle |
| --- | --- | --- | --- |
| cocoa | 4 | 3 | 6 |
| sugar | 3 | 4 | 2 |
| nuts | 3 | 5 | 0 |

The second one says how many pieces go into a box:

| in one box | small | large |
| --- | --- | --- |
| nougat | 4 | 6 |
| marzipan | 2 | 8 |
| truffle | 3 | 10 |

This morning a hotel has ordered 30 small and 20 large boxes. How much cocoa is needed? You go through the second table: 30 · 4 + 20 · 6 = 240 nougats, 220 marzipans, 290 truffles. Then through the first: 4 · 240 + 3 · 220 + 6 · 290 = 3,360 grams. Then the same for sugar and for nuts.

It takes ten minutes, and it is the same every morning. What the workshop would like is a *third* table: grams in one box. Then the pieces would no longer matter.

{% include figure.html name="mp-routes" caption="Cocoa gets into the small box on three routes, one through each kind of piece. How much is it in total?" %}

**Can you make this third table from the two others, once and for all?** And because people do such things in a hurry: can you put it together in the wrong way, and would you notice?

## Building the idea

### Step 1: Count the routes

How much cocoa is in one small box? Cocoa gets into it on three routes. In 4 nougats there are 4 grams each, in 2 marzipans 3 grams each, in 3 truffles 6 grams each:

$$4\cdot4 + 3\cdot2 + 6\cdot3 = 40 \text{ grams}$$

*Along a route you multiply, and over the routes you add.* The three numbers 4, 3, 6 are the **row** "cocoa" of the first table, and 4, 2, 3 are the **column** "small" of the second. So it is a dot product, a row times a column. Do that for each ingredient and each box:

| in one box | small | large |
| --- | --- | --- |
| cocoa | 40 | 108 |
| sugar | 26 | 70 |
| nuts | 22 | 58 |

There is the third table. Test it with the hotel: 30 · 40 + 20 · 108 = 3,360 grams of cocoa ✓.

### Step 2: Two machines, one after the other

Lesson 12.4 read a table as a machine. The second table is the machine A: boxes go in, pieces come out. The first table is the machine B: pieces go in, grams come out. If you put them one behind the other, the output of A goes straight into B:

$$\mathbf x \;\to\; A\mathbf x \;\to\; B(A\mathbf x)$$

Both machines respect mixing. So the two together do it as well, and by lesson 12.4 the whole thing *must* be a matrix again. It is called the **matrix product** and written BA:

$$(BA)\,\mathbf x = B\,(A\mathbf x)$$

> **BA is the machine that does first A and then B. You read it from right to left, because the input stands on the right.**

That is unusual, and it is the source of most mistakes. It is the same order as in g(f(x)), where f comes first too (lesson 3.4).

And how do you find its table? As always: ask where the standard basis lands. $$\mathbf e_1$$ is "one small box". A makes the first column of A from it, that is (4, 2, 3) pieces. B makes grams of them. So

> **Column k of BA is B times column k of A. And the number in row i and column k is row i of B times column k of A.**

$$(BA)_{ik} = b_{i1}a_{1k} + b_{i2}a_{2k} + \dots + b_{in}a_{nk}$$

Look at the middle index. It runs over all places where the route can pass, and at the end it is gone. Here these are the three kinds of pieces.

### Step 3: The domino rule

A takes in 2 numbers and gives out 3, so it is a 3 × 2 matrix. B is 3 × 3. In general:

$$(m \times n)\,(n \times p) = m \times p$$

*The inner numbers must agree, and they disappear.* The outer ones remain. If they do not agree, there is no product, and you have mixed something up.

But the size alone is not enough. Write on each table what goes in and what comes out, as on a domino:

$$\begin{aligned} B &: \;\text{grams} \leftarrow \text{pieces} \\ A &: \;\text{pieces} \leftarrow \text{boxes} \\ BA &: \;\text{grams} \leftarrow \text{boxes} \end{aligned}$$

Pieces touches pieces. *This check costs nothing, and it works even if all tables are square and every size fits.* (Example 3 shows what happens without it.)

### Step 4: The order matters

With numbers, 3 · 5 and 5 · 3 are the same. With machines there is no reason why they should be. First socks and then shoes is not first shoes and then socks.

Take the letter F and two machines. S makes everything twice as wide, and Q turns by a quarter against the clock:

$$S = \begin{pmatrix} 2 & 0 \\ 0 & 1 \end{pmatrix}$$

$$Q = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$$

*First wide, then turn* is QS. The letter is stretched along its own width and then laid on its side. *First turn, then wide* is SQ. The letter lies on its side already, and now it is stretched along its own height. Work it out, column by column:

$$QS = \begin{pmatrix} 0 & -1 \\ 2 & 0 \end{pmatrix}$$

$$SQ = \begin{pmatrix} 0 & -2 \\ 1 & 0 \end{pmatrix}$$

{% include figure.html name="mp-order" caption="The same two machines in both orders. Above, the letter is first made wide and then turned. Below, it is first turned and then made wide." %}

So in general **AB is not BA**. It may even be that only one of the two exists. The boxes cannot be fed with grams.

*But sometimes the order does not matter,* and it is good to know when. Two turns of the plane: 30° and then 50° is the same as 50° and then 30°. Two stretches along the same axes. A matrix with itself. The identity I with anything: AI = IA = A. In each of these cases there is a reason. If you see no reason, assume that the order matters.

### Step 5: The brackets do not matter, but they cost

Three machines in a row, first A, then B, then C. You may first put B and A together, or first C and B:

$$C(BA) = (CB)A$$

This needs no calculation. Both sides say "first A, then B, then C". There is nothing on the way that would know how you grouped them on paper. So you may leave the brackets out. *The order must stay, but the grouping is free.* This rule is called the **associative law**.

*The result is the same. The work is not.* To multiply an m × n matrix by an n × p matrix you need m · n · p multiplications: n for each of the m · p numbers. Now let A and B be 1000 × 1000, and let $$\mathbf x$$ be one column.

- (BA)$$\mathbf x$$ costs a thousand million for BA, and then a million more.
- B(A$$\mathbf x$$) costs a million and another million.

The second way is 500 times cheaper, with the same result. So if there is one input, carry it through the machines, from right to left. If there are millions of inputs, for example all points of a 3D model, it pays to multiply the machines first, once. (That is so here because BA is no larger than A or B. If the two meet in a narrow place, as in Problem 5, BA is larger than both together, and then it does not pay for any number of inputs.) *Before a long product, look for the narrow place.* The paper at the end of this lesson is about nothing else.

### Step 6: What you may no longer do

Letters that stand for matrices look like letters in school algebra, and most rules stay: A(B + C) = AB + AC, and numbers may move to the front. (Both only say that the machine A respects mixing.) But three habits break.

*You may not swap.* So $$(A + B)^2 = A^2 + AB + BA + B^2$$, and the two in the middle are not 2AB.

*A product can be 0 although no factor is 0.* Let the first machine drop everything onto the x axis, and let the second drop everything onto the y axis:

$$\begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix}\begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix} = \begin{pmatrix} 0 & 0 \\ 0 & 0 \end{pmatrix}$$

What the first one has left, the second one takes away. So the trick "a product is 0, so one factor is 0", with which you have solved equations since lesson 1.8, does not hold here.

*You may not cancel.* From AB = AC it does not follow that B = C. A may have thrown away exactly the difference. (When it cannot, lesson 12.7 will tell.)

### Step 7: The same table, read backwards

A new question for the workshop. Cocoa costs 3 cents a gram, sugar 0.2 cents, nuts 2 cents. What does a small box cost? You could take the grams: 40 · 3 + 26 · 0.2 + 22 · 2 = 169.2 cents.

But you can also go piece by piece. *What is one nougat worth?* It holds 4 grams of cocoa, 3 of sugar and 3 of nuts: 12 + 0.6 + 6 = 18.6 cents. That is the price list times a **column** of B. The marzipan costs 19.8 and the truffle 18.4. Then, with the columns of A, a small box: 4 · 18.6 + 2 · 19.8 + 3 · 18.4 = 169.2 cents ✓.

Do you see what happened? *Amounts run forwards: from boxes to pieces to grams. Prices run backwards: from grams to pieces to boxes.* And they run through the same tables, only that rows and columns have changed their roles. For this there is a sign. The **transpose** $$A^{\mathsf T}$$ is the table with its rows written as columns:

$$A = \begin{pmatrix} 4 & 6 \\ 2 & 8 \\ 3 & 10 \end{pmatrix}$$

$$A^{\mathsf T} = \begin{pmatrix} 4 & 2 & 3 \\ 6 & 8 & 10 \end{pmatrix}$$

With the price list $$\mathbf p = (3, 0.2, 2)$$ the prices of the pieces are $$B^{\mathsf T}\mathbf p$$, and the prices of the boxes are $$A^{\mathsf T}(B^{\mathsf T}\mathbf p)$$. The road back passes the machines in the opposite order, and so

$$(BA)^{\mathsf T} = A^{\mathsf T}B^{\mathsf T}$$

{% include figure.html name="mp-back" caption="Amounts run to the right through A and B. Prices run back to the left through the same tables, transposed." %}

Lesson 12.4 used the raised T for one column: $$\mathbf w^{\mathsf T}\mathbf x$$ is a dot product. That is the same T. A column is a matrix with one column, and its transpose has one row.

*This is how neural networks learn.* A network is a chain of machines. Forwards it carries inputs to an error. Backwards it carries the question "what is a small change here worth?" from the error to every single weight. That was equation (5) in the paper of lesson 9.5, and now you can read it:

$$\frac{\partial x_t}{\partial x_k} = \prod_{t \ge i > k} W_{rec}^{\mathsf T}\,\mathrm{diag}\bigl(\sigma'(x_{i-1})\bigr)$$

W is the table of weights, and with the raised T it is read backwards. **diag** takes a list and puts it on the diagonal of a square matrix, with 0 everywhere else. Such a matrix stretches each place by its own number. Here these are the slopes of the squashing function. One step *forwards* goes first through the squashing and then through the weights, so its matrix is W diag(σ′). The step *back* must pass the two in the opposite order, first the weights and then the slopes:

$$\bigl(W\,\mathrm{diag}(\sigma')\bigr)^{\mathsf T} = \mathrm{diag}(\sigma')\,W^{\mathsf T}$$

Now look at the printed formula once more. It has the T of the way back, but the order of the way forwards. With the rule of this step you have found a slip in a famous paper. No program would complain about it, because both tables are square. (Some papers write the derivatives as rows and need no T, others write them as columns and need it. But the T and the turned order always come together.)

Try the order with your own hands. Choose an angle and a stretch. When do both letters look the same?

{% include viz.html type="function-plot" family="order" caption="The same two machines in both orders. Left: first the stretch to the side, then the turn. Right: first the turn, then the stretch. The pale letters show the state in between." %}

## Where the formula comes from

**The product.** Let A take in p numbers and give out n, and let B take in n and give out m. The machine "first A, then B" is linear:

$$\begin{aligned} B(A(\mathbf u + \mathbf v)) &= B(A\mathbf u + A\mathbf v) \\ &= B(A\mathbf u) + B(A\mathbf v) \end{aligned}$$

and in the same way for multiples. By lesson 12.4 it is a matrix, and its column k is what it makes of $$\mathbf e_k$$. The machine A makes its own column $$\mathbf a_k$$ of it, and B makes $$B\mathbf a_k$$. Read this product by rows, and you have the formula of Step 2. *Nobody has chosen "row times column". It is the only table that does the job of both.*

**The brackets.** For each input $$\mathbf x$$ both C(BA) and (CB)A give $$C(B(A\mathbf x))$$. Two matrices that agree on every input agree on the standard basis, so all their columns are equal. If you write it out with sums, you add the same products $$c_{hi}b_{ij}a_{jk}$$ over all routes through i and j, once sorted by i and once by j. That is the swapping of two sums from lesson 5.1.

**The transpose of a product.** The number in row k and column i of $$(BA)^{\mathsf T}$$ is the number in row i and column k of BA, so it is row i of B times column k of A. But row i of B is column i of $$B^{\mathsf T}$$, and column k of A is row k of $$A^{\mathsf T}$$. So it is row k of $$A^{\mathsf T}$$ times column i of $$B^{\mathsf T}$$, and that is what stands in $$A^{\mathsf T}B^{\mathsf T}$$.

**What the transpose does.** Take a list $$\mathbf y$$ of values for the outputs of A. Then

$$\mathbf y\cdot(A\mathbf x) = (A^{\mathsf T}\mathbf y)\cdot\mathbf x$$

because both sides are $$\mathbf y^{\mathsf T}A\mathbf x$$, only with different brackets. In words: *you can value the outputs, or you can carry the values back and value the inputs. The total is the same.* For the workshop this is the bill of the hotel, worked out in two ways.

**Turns, and an old friend.** A turn by β and then a turn by α is a turn by α + β. So the product of the two matrices must be the matrix of the sum. Column 1 of the product is

$$\begin{pmatrix} \cos\alpha & -\sin\alpha \\ \sin\alpha & \cos\alpha \end{pmatrix}\begin{pmatrix} \cos\beta \\ \sin\beta \end{pmatrix}$$

and it must be (cos(α + β), sin(α + β)). Multiply out:

$$\begin{aligned} \cos(\alpha + \beta) &= \cos\alpha\cos\beta - \sin\alpha\sin\beta \\ \sin(\alpha + \beta) &= \sin\alpha\cos\beta + \cos\alpha\sin\beta \end{aligned}$$

Those are the angle sums of lesson 6.8. You will never have to look them up again.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** BA means "first A, then B". Ask where one input ends: go through A, then through B. Along a route multiply, over the routes add. From this you get the rule, the sizes, the reason why the order matters, and the reason why the brackets do not. The transpose is the same map walked backwards, so its order turns around.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Turn the table where it stands

A program for planning kitchens keeps every piece of furniture as a list of points, in centimetres from one corner of the room. A dining table, 120 by 80, has its middle at (200, 150). The user clicks on "turn by 90 degrees". The table must turn *about its own middle*, against the clock. But the matrix of a turn always turns about 0, the corner of the room.

**Asked.** One matrix that turns the table about its middle. Where does its corner (140, 110) go?

**Plan.** Three machines, one after the other: move the middle to 0, turn, move back. A shift is a matrix if the point is written as (x, y, 1) (lesson 12.4). The first machine stands on the right.

**Work.** *The three machines, in the order in which they work:*

$$T_1 = \begin{pmatrix} 1 & 0 & -200 \\ 0 & 1 & -150 \\ 0 & 0 & 1 \end{pmatrix}$$

$$R = \begin{pmatrix} 0 & -1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{pmatrix}$$

$$T_2 = \begin{pmatrix} 1 & 0 & 200 \\ 0 & 1 & 150 \\ 0 & 0 & 1 \end{pmatrix}$$

We need $$T_2RT_1$$. *First* $$RT_1$$, column by column. R turns the first two columns of $$T_1$$ into (0, 1, 0) and (−1, 0, 0). The third column (−200, −150, 1) becomes (150, −200, 1):

$$RT_1 = \begin{pmatrix} 0 & -1 & 150 \\ 1 & 0 & -200 \\ 0 & 0 & 1 \end{pmatrix}$$

*Then* $$T_2$$. It adds 200 and 150 to each point, and "point" means: a column with a 1 at the bottom. So only the third column changes:

$$T_2RT_1 = \begin{pmatrix} 0 & -1 & 350 \\ 1 & 0 & -50 \\ 0 & 0 & 1 \end{pmatrix}$$

*The corner:* (−110 + 350, 140 − 50) = (240, 90).

**Close.** *Check with the point that must not move:* (200, 150) goes to (−150 + 350, 200 − 50) = (200, 150) ✓. The opposite corner (260, 190) goes to (160, 210). So the table now reaches from 160 to 240 in one direction and from 90 to 210 in the other: 80 by 120 ✓.

*What do you see in the matrix?* The four numbers on the upper left are the plain turn, whatever the middle is. The middle sits only in the third column. A turn about any point is the same turn plus some shift.

*And in the wrong order?* $$T_1RT_2$$ moves the table away from the corner first, turns it about the corner, and moves it on. The corner (140, 110) ends up at (−460, 190), behind the wall. If furniture flies out of the room when it is turned, you know now what the programmer has done.

{% include figure.html name="mp-table" caption="Shift, turn, shift back. The middle of the table comes back to its place, and the table has turned about it." %}

### Example 2: Your move. In how many ways can you walk from hut to hut?

There are four mountain huts, A, B, C and D. A day's walk leads from A to B, from A to C, from B to C, and from C to D, and all of them can be walked in both directions. You sleep in a hut every night, and you walk every day.

- (a) Write a matrix M with one row and one column for each hut. A 1 stands where there is a day's walk, otherwise 0.
- (b) Work out M². What does the number in row A and column B count? What do the numbers on the diagonal count?
- (c) In how many ways can you get from C to D in exactly 2 days? And in exactly 3 days?
- (d) The number of walks in 3 days from A back to A is 2. Which are they?
- (e) A friend says: "M³ tells me how many different three-day tours there are from C to D." What must you tell your friend about them?

<details class="check" markdown="1">
<summary>Part (a): the matrix</summary>

$$M = \begin{pmatrix} 0 & 1 & 1 & 0 \\ 1 & 0 & 1 & 0 \\ 1 & 1 & 0 & 1 \\ 0 & 0 & 1 & 0 \end{pmatrix}$$

It is equal to its own transpose, because every path can be walked in both directions. Such matrices are called *symmetric*.

</details>

<details class="check" markdown="1">
<summary>Part (b): two days</summary>

$$M^2 = \begin{pmatrix} 2 & 1 & 1 & 1 \\ 1 & 2 & 1 & 1 \\ 1 & 1 & 3 & 0 \\ 1 & 1 & 0 & 1 \end{pmatrix}$$

Row A times column B asks for each hut in the middle: can I get from A to it, *and* from it to B? If both are 1, the product is 1, and otherwise it is 0. Then you add. So it counts the walks from A to B in two days. There is one, by way of C.

On the diagonal stand the walks out and back. From C there are three: one to each neighbour.

</details>

<details class="check" markdown="1">
<summary>Part (c): from C to D</summary>

In two days: 0. That is surprising, because D is so near. But from C you can walk in one day only to A, B or D, and from none of them can you get to D on the next day. You must walk *every* day.

In three days: row C of M² times column D of M. Column D has a single 1, in row C. So it is the number (C, C) of M², and that is 3.

</details>

<details class="check" markdown="1">
<summary>Part (d): the round trips</summary>

A, B, C, A and A, C, B, A. It is the same triangle, walked in the two directions. That is a well-known trick: the diagonal of M³ counts triangles. Each one is counted six times in all, twice at each of its corners. Here the diagonal is 2, 2, 2, 0, together 6. So there is one triangle ✓.

</details>

<details class="check" markdown="1">
<summary>Part (e): what the machine counts</summary>

The three walks are C, A, C, D and C, B, C, D and C, D, C, D. *All of them come through C twice, and the last one also through D.* The matrix counts walks, not tours. It has no memory of where you have been. That is not a fault. It is what "one machine after the other" means: the second day knows only where you are now.

If you want tours that never repeat a hut, the powers of M alone do not tell you. For three days you can still take the walks with a repetition away by hand, and here nothing is left. For long tours that question is really harder.

</details>

{% include figure.html name="mp-huts" caption="The four huts. A walk of two days is a route with one hut in the middle, and M² adds over all of them." %}

### Example 3: Off the usual path. Two square tables and no error message

A photo studio prints pictures. Two corrections are needed. The camera sees colours a little wrongly, and the matrix C puts that right. The printer prints colours a little wrongly, and the matrix P prepares the numbers for it. Each point of the picture is a list (red, green, blue).

$$C = \begin{pmatrix} 1.5 & -0.5 & 0 \\ -0.1 & 1.3 & -0.2 \\ 0 & -0.6 & 1.6 \end{pmatrix}$$

$$P = \begin{pmatrix} 1 & 0 & 0 \\ 0.3 & 0.7 & 0 \\ 0 & 0.2 & 0.8 \end{pmatrix}$$

**The wrong turn.** "First C, then P," thinks the programmer, and types C times P. There is no error message, because both tables are 3 by 3. The test follows. The studio photographs a grey card, the numbers are (100, 100, 100), and out comes (100, 100, 100). Grey stays grey. The program goes into service. A week later the customers complain that bricks look wrong.

**What went wrong.** First C, then P is **PC**. The first machine stands on the right, next to the input. The programmer has written the tables in the order in which one *speaks*.

And the grey card? In both tables each row adds up to 1. (That is how such tables are made, just so that grey stays grey.) So each of the two machines sends (100, 100, 100) to itself, and then it does not matter in which order they work. *The test could not find this mistake.* Take a brick, (120, 40, 30):

$$\begin{aligned} \text{first C:} &\quad (160,\; 34,\; 24) \\ \text{then P:} &\quad (160,\; 71.8,\; 26) \end{aligned}$$

The program did it the other way round:

$$\begin{aligned} \text{first P:} &\quad (120,\; 64,\; 32) \\ \text{then C:} &\quad (148,\; 64.8,\; 12.8) \end{aligned}$$

The brick has less red and only half the blue.

**How to notice.** The sizes cannot help you if everything is square. The dominoes can. C goes from "camera" to "true", and P goes from "true" to "printer":

$$(\text{printer} \leftarrow \text{true})(\text{true} \leftarrow \text{camera})$$

Only in this order does the same word touch. In CP, "camera" would touch "printer". Write such words into the names of your variables, for example `printer_from_true`, and the mistake can be *seen*. And test with an input that is not special: not 0 and not grey. (A single unit vector tests only a single column. All three together test everything.)

**The right way.** PC, worked out once:

$$PC = \begin{pmatrix} 1.5 & -0.5 & 0 \\ 0.38 & 0.76 & -0.14 \\ -0.02 & -0.22 & 1.24 \end{pmatrix}$$

*Check:* the rows add up to 1, 1 and 1 ✓. The brick: 0.38 · 120 + 0.76 · 40 − 0.14 · 30 = 71.8 ✓. (One more trap waits here. If the program cuts off everything outside 0 to 255 *between* the two steps, then the whole is no longer a matrix, and the two tables may not be put together. For bright colours that makes a difference.)

{% include figure.html name="mp-brick" caption="Grey survives both orders. A brick does not, and the test with grey could not show it." %}

## What people get wrong

**They write the machines in the order in which they speak.** "First A, then B" is BA. *How to notice:* put the input on the right and ask which machine it meets first.

**They multiply place by place.** That is a different operation. (Many programs have a sign for each of the two, and in some of them the plain star means "place by place".) *How to notice:* test it with the identity. With the matrix product, A times I must be A. Place by place, only the diagonal remains.

**They transpose until the sizes fit.** *How to notice:* a T must have a reason, and the reason is that something runs backwards, values and not amounts. If you write a T only because the program complained, stop, and write the words on the dominoes.

**They swap two matrices in the middle of a calculation, or cancel one.** *How to notice:* between two lines, check that every product has its factors in the same order as before. $$A^2B^2$$ is not $$(AB)^2$$, because (AB)² is ABAB.

**They forget to turn the order around when they transpose.** *How to notice:* with tables that are not square, $$B^{\mathsf T}A^{\mathsf T}$$ does not even exist, or it has the wrong size. With square tables no size warns you. Then work out one number away from the diagonal in both ways: row 1, column 2 of $$(BA)^{\mathsf T}$$ must be row 2, column 1 of BA.

**They multiply large matrices first, though only one column is asked.** *How to notice:* before a long product write the sizes under it, and look for the small numbers.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Let A and B be the square matrices below, and let C have two rows and three columns.

$$A = \begin{pmatrix} 1 & 2 \\ 3 & 0 \end{pmatrix}$$

$$B = \begin{pmatrix} 2 & -1 \\ 1 & 4 \end{pmatrix}$$

$$C = \begin{pmatrix} 1 & 0 & 2 \\ -1 & 3 & 1 \end{pmatrix}$$

- (a) Work out AB and BA.
- (b) Which of AC, CA, CC, $$C^{\mathsf T}A$$ and $$CC^{\mathsf T}$$ exist? What size do they have?
- (c) Work out AC.
- (d) Work out $$AB\mathbf x$$ for $$\mathbf x = (1, -1)$$ in the cheapest way, and check it with (a).

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Row 1 of A is (1, 2). Times the columns of B: 2 + 2 = 4 and −1 + 8 = 7. Row 2 is (3, 0): 6 and −3.

$$AB = \begin{pmatrix} 4 & 7 \\ 6 & -3 \end{pmatrix}$$

$$BA = \begin{pmatrix} -1 & 4 \\ 13 & 2 \end{pmatrix}$$

They have not a single number in common.

(b) AC: (2 × 2)(2 × 3), so it exists and is 2 × 3. CA: (2 × 3)(2 × 2), no. CC: (2 × 3)(2 × 3), no. $$C^{\mathsf T}A$$: (3 × 2)(2 × 2), so 3 × 2. $$CC^{\mathsf T}$$: (2 × 3)(3 × 2), so 2 × 2.

(c) Column by column, A times (1, −1), (0, 3) and (2, 1):

$$AC = \begin{pmatrix} -1 & 6 & 4 \\ 3 & 0 & 6 \end{pmatrix}$$

(d) From the right: $$B\mathbf x = (3, -3)$$, then $$A(3, -3) = (-3, 9)$$. With (a): 4 − 7 = −3 and 6 + 3 = 9 ✓.

**Check.** A free test for products: the sum of the diagonal is the same for AB and BA. Here 4 − 3 = 1 and −1 + 2 = 1 ✓. (Lesson 12.16 says why.)

**Answer:** (a), (c) see above. (b) AC (2 × 3), $$C^{\mathsf T}A$$ (3 × 2) and $$CC^{\mathsf T}$$ (2 × 2) exist. (d) (−3, 9).

</details>

**2.** Let Q be a quarter turn against the clock, and let K be the mirror that swaps up and down, (x, y) to (x, −y).

- (a) Find KQ and QK. What does each of them do, in one sentence?
- (b) What are K², Q² and Q⁴? Answer without calculating.
- (c) What is $$Q^{2027}$$?
- (d) Find a machine whose square is −I. And find one whose square is I, but which is neither I nor −I.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) KQ is first Q, then K. The arrow to the right goes up and then down: (0, −1). The arrow upwards goes to the left, and K leaves it there: (−1, 0).

$$KQ = \begin{pmatrix} 0 & -1 \\ -1 & 0 \end{pmatrix}$$

(x, y) becomes (−y, −x): a mirror on the falling diagonal y = −x. The other order:

$$QK = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$$

This is the mirror on the rising diagonal y = x. The two orders give two mirrors at right angles to each other.

(b) Two times through the same mirror: K² = I. Two quarter turns are half a turn: Q² = −I. Four make a full turn: Q⁴ = I.

(c) 2027 = 4 · 506 + 3. So it is Q³, a quarter turn *with* the clock:

$$\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$$

(d) Q itself, by (b). And K. With real numbers both would be impossible: no real number has the square −1, and only 1 and −1 have the square 1. Machines have more room. In Q you see the i of Stage 7 at work.

**Check.** The two results of (a) are different, so the order matters ✓.

**Answer:** (a) Mirrors on y = −x and on y = x. (b) I, −I, I. (c) A quarter turn with the clock. (d) For example Q and K.

</details>

**3.** True or false for square matrices? Give a reason or a counterexample.

- (a) If A² = 0, then A = 0.
- (b) (A + B)(A − B) = A² − B².
- (c) If column 2 of A is 0, then column 2 of BA is 0.
- (d) If row 2 of A is 0, then row 2 of BA is 0.
- (e) If A and B are diagonal matrices, then AB = BA.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *False.* Take the machine that sends $$\mathbf e_2$$ to $$\mathbf e_1$$ and $$\mathbf e_1$$ to 0:

$$\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$$

After the second time nothing is left. (You have met such a machine. The derivative of polynomials in lesson 12.4 becomes 0 if you repeat it often enough.)

(b) *False in general.* The left side is A² − AB + BA − B². It is right exactly if AB = BA.

(c) *True.* Column 2 of BA is B times column 2 of A, and B times 0 is 0.

(d) *False.* Row 2 of BA is row 2 of B times the columns of A, and there row 1 of A may well come in. With B = Q and A with a single 1 on the upper left, the 1 is turned into row 2. *Columns of BA belong to A's columns, and rows of BA belong to B's rows.* If row 2 of B were 0, it would be true.

(e) *True.* Both only stretch along the axes. The numbers on the diagonal are multiplied, and numbers may be swapped.

**Check.** For (b) take A = Q and B = K of Problem 2. There BA − AB = KQ − QK is not 0, so the two sides differ ✓.

**Answer:** (a) false, (b) false, (c) true, (d) false, (e) true.

</details>

**4.** Let

$$A = \begin{pmatrix} 1 & 0 \\ 2 & -1 \\ 2 & 1 \end{pmatrix}$$

- (a) Work out $$A^{\mathsf T}A$$ and $$AA^{\mathsf T}$$.
- (b) What do the numbers in $$A^{\mathsf T}A$$ say about the columns of A?
- (c) Both results are symmetric, that is, equal to their own transpose. Show that this is so for every A.
- (d) Let D = diag(2, 5). What do AD and $$DA^{\mathsf T}$$ do to A and to $$A^{\mathsf T}$$?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Row i of $$A^{\mathsf T}$$ is column i of A. So the numbers are the dot products of the columns:

$$A^{\mathsf T}A = \begin{pmatrix} 9 & 0 \\ 0 & 2 \end{pmatrix}$$

And $$AA^{\mathsf T}$$ holds the dot products of the rows:

$$AA^{\mathsf T} = \begin{pmatrix} 1 & 2 & 2 \\ 2 & 5 & 3 \\ 2 & 3 & 5 \end{pmatrix}$$

(b) On the diagonal are the squared lengths: the columns are 3 and √2 long. Beside it stands their dot product, 0: they are orthogonal. *One small table tells all lengths and all angles of the columns.* You will need it in lesson 12.13.

(c) Transpose a product: $$(A^{\mathsf T}A)^{\mathsf T} = A^{\mathsf T}(A^{\mathsf T})^{\mathsf T} = A^{\mathsf T}A$$. The other one in the same way.

(d) AD means: first D, then A. D makes 2 of $$\mathbf e_1$$ and 5 of $$\mathbf e_2$$, so the *columns* of A are multiplied by 2 and by 5. $$DA^{\mathsf T}$$ is its transpose: the *rows* of $$A^{\mathsf T}$$ are multiplied by 2 and by 5. A diagonal matrix on the right works on columns, and on the left it works on rows.

**Check.** The sum of the diagonal is 11 in both results of (a), the sum of all squares in A: 1 + 4 + 4 + 1 + 1 = 11 ✓.

**Answer:** (a) see above. (b) Lengths 3 and √2, right angle. (c) By $$(BA)^{\mathsf T} = A^{\mathsf T}B^{\mathsf T}$$. (d) Columns times 2 and 5; rows times 2 and 5.

</details>

**5.** Three machines work one after the other: A is 10 × 2000, B is 800 × 10, C is 5 × 800.

- (a) In which order do they work? What goes in, and what comes out?
- (b) How many multiplications does (CB)A cost, and how many C(BA)?
- (c) Now one single input $$\mathbf x$$ with 2000 numbers is to be sent through. What is the cheapest way?
- (d) Why is the one way in (b) so much better? Say it in one sentence without numbers.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) First A, then B, then C, so CBA: (5 × 800)(800 × 10)(10 × 2000). 2000 numbers go in, and 5 come out.

(b) CB costs 5 · 800 · 10 = 40,000 and gives a 5 × 10 matrix. Times A: 5 · 10 · 2000 = 100,000. Together 140,000. The other way: BA costs 800 · 10 · 2000 = 16 million and gives a table with 1.6 million numbers. Then C: 5 · 800 · 2000 = 8 million. Together 24 million, about 170 times as much.

(c) From the right: 10 · 2000 = 20,000, then 800 · 10 = 8,000, then 5 · 800 = 4,000. Together 32,000.

(d) Between A and B there are only 10 numbers, and whoever multiplies BA first opens this narrow place into a huge table.

**Check.** All ways give a 5 × 2000 matrix or 5 numbers ✓.

**Answer:** (a) CBA; 2000 in, 5 out. (b) 140,000 and 24,000,000. (c) From right to left, 32,000. (d) The narrow place should stay narrow as long as possible.

</details>

### In the wild

**6.** *Which valley is worth most?* The rain of four valleys runs into three streams, and the streams run into two lakes with power stations. The tables say which share of the water arrives.

| from valley | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| to stream S | 0.8 | 0.3 | 0 | 0.1 |
| to stream T | 0 | 0.6 | 0.5 | 0 |
| to stream U | 0.1 | 0 | 0.4 | 0.7 |

| from stream | S | T | U |
| --- | --- | --- | --- |
| to the upper lake | 0.9 | 0.5 | 0 |
| to the lower lake | 0 | 0.4 | 0.8 |

Each cubic metre in the upper lake gives 0.9 kilowatt hours, and in the lower lake 0.4.

- (a) Last month 100, 200, 50 and 120 thousand cubic metres of rain fell in the valleys. How much water has reached the lakes, and how much electricity does it give?
- (b) What is a cubic metre of rain worth in each of the valleys, in kilowatt hours? Do it with only two multiplications of a matrix by a list.
- (c) Check (a) with (b).
- (d) A village wants to take water from valley 1 or from valley 2, the same amount. Which one do you advise? What would you have to do to answer this *without* going backwards?
- (e) Why do the columns not add up to 1?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *Forwards.* The streams get 80 + 60 + 0 + 12 = 152, then 120 + 25 = 145, then 10 + 20 + 84 = 114. The lakes get 136.8 + 72.5 = 209.3 and 58 + 91.2 = 149.2 thousand cubic metres. Electricity: 209.3 · 0.9 + 149.2 · 0.4 = 248.05 thousand kilowatt hours.

(b) *Backwards,* with the tables transposed. The value of a cubic metre in each stream: S gives 0.9 · 0.9 = 0.81. T gives 0.5 · 0.9 + 0.4 · 0.4 = 0.61. U gives 0.8 · 0.4 = 0.32. Then in each valley:

$$\begin{aligned} \text{valley 1:} &\quad 0.648 + 0.032 = 0.680 \\ \text{valley 2:} &\quad 0.243 + 0.366 = 0.609 \\ \text{valley 3:} &\quad 0.305 + 0.128 = 0.433 \\ \text{valley 4:} &\quad 0.081 + 0.224 = 0.305 \end{aligned}$$

(c) 100 · 0.68 + 200 · 0.609 + 50 · 0.433 + 120 · 0.305 = 68 + 121.8 + 21.65 + 36.6 = 248.05 ✓.

(d) From valley 2: each cubic metre taken there costs only 0.609 kilowatt hours instead of 0.680. Without going backwards you would have to change the rain in one valley after the other and run the whole calculation forwards each time, four times for four valleys. With a million inputs that would be a million runs. Backwards it is *one*. This is the whole reason why networks are trained backwards.

(e) Some water evaporates or seeps away. A column that adds up to 0.9 says that a tenth is lost.

**Check.** No valley can be worth more than 0.9, the best lake ✓.

**Answer:** (a) 209.3 and 149.2 thousand cubic metres; 248,050 kWh. (b) 0.680, 0.609, 0.433, 0.305. (c) It agrees. (d) Valley 2. (e) Losses.

</details>

**7.** *The arm of an excavator.* The arm has two parts. The first is 5 metres long and is raised by the angle α from the ground. The second is 3 metres long, and it is bent by the angle β against the first one. Each part is a machine "go along the part, then turn with the joint before it":

$$M_1 = \begin{pmatrix} \cos\alpha & -\sin\alpha & 5\cos\alpha \\ \sin\alpha & \cos\alpha & 5\sin\alpha \\ 0 & 0 & 1 \end{pmatrix}$$

and $$M_2$$ in the same way with β and 3. The shovel is at $$M_1M_2\,(0, 0, 1)$$.

- (a) Show that $$M_1$$ is a turn times a shift. Which of the two comes first?
- (b) Find a formula for the place of the shovel.
- (c) Where is it for α = 60° and β = −90°?
- (d) How far is the shovel from the foot of the arm? On which of the angles does this depend?
- (e) The driver moves only the second joint. Which part of the calculation can the computer keep?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) First shift by (5, 0), then turn by α. The turn takes the shift (5, 0) to (5 cos α, 5 sin α), and that is column 3 ✓. In the other order, column 3 would be (5, 0), and the arm would lie on the ground.

(b) $$M_2(0, 0, 1)$$ is column 3 of $$M_2$$, that is (3 cos β, 3 sin β, 1). Then $$M_1$$ turns it by α and shifts it. A turn of the direction β by α gives the direction α + β:

$$\begin{aligned} x &= 5\cos\alpha + 3\cos(\alpha + \beta) \\ y &= 5\sin\alpha + 3\sin(\alpha + \beta) \end{aligned}$$

(c) α + β = −30°. So x = 2.5 + 2.598 = 5.10 and y = 4.330 − 1.5 = 2.83 metres.

(d) By the law of cosines (lesson 6.10), or by $$x^2 + y^2$$: the square of the distance is 25 + 9 + 30 cos β. Only β counts. For β = −90° it is √34 = 5.83 metres. The first joint only swings the whole arm.

(e) $$M_1$$ stays. Only $$M_2$$ is new. Robots with seven joints and the figures in computer films, with a bone for each part of the body, are calculated like this: one matrix for each joint, and all products along the chain are kept.

**Check.** 5.10² + 2.83² = 26.0 + 8.0 = 34 ✓.

**Answer:** (a) First the shift, then the turn. (b) The two formulas. (c) (5.10, 2.83). (d) $$\sqrt{34 + 30\cos\beta}$$; only on β; 5.83 m. (e) $$M_1$$.

{% include figure.html name="mp-arm" caption="Two parts, two machines. The second angle is measured against the first part, and so the angles add up." %}

</details>

**8.** *Turn a book.* Put a book on the table in front of you, with the front cover up, so that you can read the title. Let x point to the right, y away from you and z upwards. Machine X is a quarter turn about the x axis that takes y to z. Machine Z is a quarter turn about the z axis that takes x to y.

- (a) Do it with a real book: first X, then Z. Where does the front cover look? Start again and do first Z, then X. (The axes stay in the room and do not turn with the book.)
- (b) Write both matrices and work out ZX and XZ. Do they agree with the book?
- (c) What happens if you do "first X, then Z" three times in a row?
- (d) Now turn only by a small angle δ each time. Work out the number in row 1 and column 3 of ZX and of XZ. How large is the difference for δ = 1°? What does this mean for small corrections of a satellite?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) First X, then Z: the cover first looks towards you, and then to the right. First Z, then X: turning about the vertical axis leaves the cover up, and then X makes it look towards you. *The same two turns, and the book lies differently.*

(b) X sends $$\mathbf e_1$$ to itself, $$\mathbf e_2$$ to $$\mathbf e_3$$ and $$\mathbf e_3$$ to $$-\mathbf e_2$$. Z sends $$\mathbf e_1$$ to $$\mathbf e_2$$, $$\mathbf e_2$$ to $$-\mathbf e_1$$ and $$\mathbf e_3$$ to itself. Follow each arrow through both:

$$ZX = \begin{pmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix}$$

$$XZ = \begin{pmatrix} 0 & -1 & 0 \\ 0 & 0 & -1 \\ 1 & 0 & 0 \end{pmatrix}$$

The cover looks along $$\mathbf e_3$$, so column 3 tells where it ends: (1, 0, 0), to the right, and (0, −1, 0), towards you ✓.

(c) ZX sends x to y, y to z and z to x. After three times each arrow is back. The book lies as at the start.

(d) With the small angle, X sends $$\mathbf e_3$$ to (0, −sin δ, cos δ). Z turns this to (sin²δ, −sin δ cos δ, cos δ). So ZX has sin²δ there. In XZ, Z leaves $$\mathbf e_3$$ alone, and X puts nothing into the first place: 0. The difference is sin²δ, for 1° that is 0.0003. *The turns are of the size δ, and the quarrel about the order is only of the size δ².* So for small corrections the order hardly matters. If you turn a satellite by large angles, it matters very much.

**Check.** For δ = 90° the difference is 1, as in (b) ✓.

**Answer:** (a) To the right; towards you. (b) see above. (c) It lies as at the start. (d) sin²δ against 0, for 1° a difference of 0.0003.

</details>

**9.** *Find the mistake.* A student moves a 3D program to another library. The old one documents: "point times matrix, points are rows". There the whole movement is computed as `M = S * R`, and a point as `p * M`. In the new library points are columns, and it calculates $$M\mathbf p$$. The student copies the two matrices and the line `M = S * R`. Everything is turned the wrong way, and in the wrong order.

- (a) In the old library, which machine works first, S or R?
- (b) What must stand in the new program? Express it with the old matrices S and R.
- (c) Test it with the point (1, 2). In the old library let S = diag(3, 1), and let R have the rows (0, 1) and (−1, 0).
- (d) Papers on neural networks nearly always write one example per row. What does a layer look like there, if in this lesson it is $$W\mathbf x$$?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) In $$\mathbf p^{\mathsf T}SR$$ the point meets S first. So first S, then R. With rows you read from left to right, as you speak. That is why some people like it.

(b) Transpose everything: $$(\mathbf p^{\mathsf T}SR)^{\mathsf T} = R^{\mathsf T}S^{\mathsf T}\mathbf p$$. So the new program needs $$M = R^{\mathsf T}S^{\mathsf T}$$. *Two changes, not one:* each matrix is transposed, and the order is turned around. Whoever does only one of them has a program that is wrong in another way.

(c) *Old:* (1, 2) times S is (3, 2). Then times R: 3 · (0, 1) + 2 · (−1, 0) = (−2, 3). *New:* $$S^{\mathsf T}\mathbf p = (3, 2)$$, and $$R^{\mathsf T}$$ has the columns (0, 1) and (−1, 0), so it gives (−2, 3) ✓. *The student:* SR times the column (1, 2). SR has the rows (0, 3) and (−1, 0), so it gives (6, −1). Wrong.

(d) XW, with the examples in the rows of X and the weights on the right. The table W is then the transpose of ours. Two papers can mean the same network and write $$W\mathbf x$$ and XW. The sizes tell you which it is.

**Check.** The length of (3, 2) and of (−2, 3) is the same, as it must be if the second step is a turn ✓. For (6, −1) it is not.

**Answer:** (a) S. (b) $$R^{\mathsf T}S^{\mathsf T}$$. (c) (−2, 3) in both; the student gets (6, −1). (d) XW.

</details>

**10.** *Who comes with whom?* A bird club watches four feeding places for a day. A 1 says that the species was seen there.

| place | tit | blackbird | woodpecker |
| --- | --- | --- | --- |
| 1 | 1 | 1 | 0 |
| 2 | 1 | 0 | 0 |
| 3 | 1 | 1 | 1 |
| 4 | 0 | 1 | 1 |

Call this matrix T.

- (a) Work out $$T^{\mathsf T}T$$. What does it count, on the diagonal and beside it?
- (b) What does $$TT^{\mathsf T}$$ count? Work out only its first row.
- (c) "Where there is a woodpecker, there is a blackbird." "Where there is a blackbird, there is a woodpecker." What do the numbers say to these two sentences?
- (d) A shop makes the same table with customers in the rows and goods in the columns. What does it do with $$T^{\mathsf T}T$$? Which mistake would it be to conclude that one article makes people buy the other?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A row of $$T^{\mathsf T}$$ is a species, and so is a column of T. In the middle runs the place. A place counts if *both* species were there:

$$T^{\mathsf T}T = \begin{pmatrix} 3 & 2 & 1 \\ 2 & 3 & 2 \\ 1 & 2 & 2 \end{pmatrix}$$

On the diagonal: at how many places a species was seen. Beside it: at how many places two species were seen together.

(b) Now the species runs in the middle: how many species two places have in common. First row: place 1 with itself 2, with place 2 one (the tit), with place 3 two, with place 4 one. So (2, 1, 2, 1).

(c) There are woodpeckers at 2 places, and at both of them there are blackbirds: 2 of 2. The first sentence holds, as far as four places can tell. There are blackbirds at 3 places and woodpeckers at only 2 of them: the second sentence is false. *The number 2 for "together" is the same in both cases. What counts is what you divide it by.*

(d) "People who bought this also bought …" That is a row of $$T^{\mathsf T}T$$, sorted by size. But together is not because. Umbrellas and rubber boots are sold together because it rains. And an article that everybody buys, such as a shopping bag, stands high in every row, without any connection.

**Check.** The sum of the diagonal of $$T^{\mathsf T}T$$ is 8, the number of ones in the table ✓.

**Answer:** (a) The matrix above. (b) Common species of two places; (2, 1, 2, 1). (c) The first holds in the data (2 of 2), the second does not (2 of 3). (d) It suggests goods; together does not mean because.

</details>

### Stretch

**11.** *Why a reflector on a bicycle always shines back.* A mirror along the direction θ has the matrix of lesson 12.4, Problem 12:

$$S_\theta = \begin{pmatrix} \cos 2\theta & \sin 2\theta \\ \sin 2\theta & -\cos 2\theta \end{pmatrix}$$

- (a) Work out $$S_\theta S_\varphi$$, first the mirror φ and then the mirror θ. What kind of machine is it?
- (b) Two mirrors stand at right angles to each other. A ray hits one and then the other. In which direction does it leave? Does it matter how the pair of mirrors is turned?
- (c) In a periscope the two mirrors are parallel. What does (a) say?
- (d) In the viewfinder of some cameras light hits two mirrors with an angle of 45° between them. By how much is it turned? Why is it a good thing that the pair need not be mounted precisely?
- (e) Is $$S_\varphi S_\theta$$ the same as $$S_\theta S_\varphi$$?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The first number is cos 2θ cos 2φ + sin 2θ sin 2φ = cos(2θ − 2φ). Below it: sin 2θ cos 2φ − cos 2θ sin 2φ = sin(2θ − 2φ). The second column follows in the same way:

$$S_\theta S_\varphi = \begin{pmatrix} \cos\delta & -\sin\delta \\ \sin\delta & \cos\delta \end{pmatrix}$$

with δ = 2(θ − φ). *Two mirrors make a turn, by twice the angle between them.*

(b) θ − φ is 90° or −90°, so the turn is by 180°, and that is −I. The ray goes back in exactly the opposite direction. The matrix contains only the *difference* of the angles. So it does not matter how the pair is turned. A reflector works in space with three mirrors, each at right angles to the others, but the reason is the same. It shines back to the lamp from which the light came, even if the bicycle stands at a slant, as long as the light reaches all three mirrors.

(c) θ = φ, so δ = 0 and the product is I. The direction stays the same. The ray is only shifted, upwards out of the submarine.

(d) By 90°. If the pair as a whole is tilted a little, both angles change by the same amount and the difference stays. A single mirror would double each error (lesson 12.4).

(e) No. Then δ changes its sign, and the ray is turned in the other direction. There are two exceptions. For 90° between the mirrors it makes no difference, because a turn by 180° and one by −180° are the same. And for parallel mirrors both products are I.

**Check.** Take θ = φ in (a): it gives I, and twice through one mirror must give I ✓.

**Answer:** (a) A turn by 2(θ − φ). (b) Back where it came from; no. (c) The direction does not change. (d) By 90°; errors of the mounting cancel. (e) No, except at 90° and for parallel mirrors.

{% include figure.html name="mp-corner" caption="Two mirrors at right angles. The ray comes back parallel to itself, from whatever direction it arrives." %}

</details>

**12.** *Why networks need a kink.* A layer of a network takes a list $$\mathbf x$$ and gives out $$W\mathbf x + \mathbf b$$.

- (a) Put two such layers one behind the other, with $$W_1, \mathbf b_1$$ and $$W_2, \mathbf b_2$$. Show that the result is again one such layer. Which one?
- (b) What follows for a network with 100 layers of this kind?
- (c) Now put a kink between the layers: replace every negative number by 0. Take one input x, the first layer with the rows (1) and (−1), and the second layer (1, 1), without shifts. What does the network calculate, with the kink and without it?
- (d) Show that no single layer can calculate the result of (c).
- (e) Write the kink for a given input as a diagonal matrix. Why does this not contradict (d)?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$W_2(W_1\mathbf x + \mathbf b_1) + \mathbf b_2 = (W_2W_1)\,\mathbf x + (W_2\mathbf b_1 + \mathbf b_2)$$. One layer with the matrix $$W_2W_1$$ and the shift $$W_2\mathbf b_1 + \mathbf b_2$$.

(b) It can do exactly as much as a single layer, with a hundred times the work. Depth alone brings nothing.

(c) The first layer gives (x, −x). *Without the kink* the second adds: x − x = 0, for every x. *With the kink,* one of the two becomes 0 and the other stays: the sum is $$\lvert x\rvert$$.

(d) A single layer with one input and one output is wx + b, a straight line. The graph of $$\lvert x\rvert$$ has a corner. More precisely: at 0 it is 0, so b = 0; at 1 it is 1, so w = 1; but at −1 it would be −1.

(e) If x is positive, the kink is diag(1, 0), and if x is negative, it is diag(0, 1). For each input it *is* a matrix, but the matrix depends on the input. So the whole network is not one matrix but a patchwork: in each region of the inputs it is a different one, and at the borders they fit together. You met diag(σ′) in the chain of Step 7 for the same reason.

**Check.** (c) with x = −3: (−3, 3) becomes (0, 3), and the sum is 3 ✓.

**Answer:** (a) $$W_2W_1$$ and $$W_2\mathbf b_1 + \mathbf b_2$$. (b) It equals one layer. (c) $$\lvert x\rvert$$ with the kink, 0 without. (d) A line has no corner. (e) diag(1, 0) or diag(0, 1), depending on x.

</details>

**13.** *Fibonacci in eight steps.* The Fibonacci numbers of lesson 5.6 are 0, 1, 1, 2, 3, 5, 8, … with $$F_{n+1} = F_n + F_{n-1}$$.

- (a) Find the matrix that makes $$(F_{n+1}, F_n)$$ from $$(F_n, F_{n-1})$$. Call it G.
- (b) Show by induction that

$$G^n = \begin{pmatrix} F_{n+1} & F_n \\ F_n & F_{n-1} \end{pmatrix}$$

- (c) Work out G², G⁴ and G⁸ by squaring, and from them $$G^{12}$$. What is $$F_{12}$$?
- (d) How many matrix products do you need for $$G^{100}$$?
- (e) $$G^{2n} = G^nG^n$$. Read off a formula for $$F_{2n}$$ and one for $$F_{2n+1}$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The first output is the sum of both inputs, and the second one is the old first:

$$G = \begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}$$

(b) *Start:* for n = 1 the numbers are $$F_2 = 1$$, $$F_1 = 1$$, $$F_0 = 0$$ ✓. *Step:* G times the matrix for n makes from its first column $$(F_{n+1}, F_n)$$ the column $$(F_{n+1} + F_n,\; F_{n+1}) = (F_{n+2}, F_{n+1})$$, and from the second one $$(F_{n+1}, F_n)$$. That is the matrix for n + 1 ✓.

(c) G² has the numbers 2, 1, 1, 1. Then

$$G^4 = \begin{pmatrix} 5 & 3 \\ 3 & 2 \end{pmatrix}$$

$$G^8 = \begin{pmatrix} 34 & 21 \\ 21 & 13 \end{pmatrix}$$

$$G^{12} = G^8G^4$$. The number on the upper right is 34 · 3 + 21 · 2 = 144. So $$F_{12} = 144$$.

(d) 100 = 64 + 32 + 4. Six squarings bring you to $$G^{64}$$, and two more products put the three together. Eight instead of 99. This works because the brackets are free: $$G^{100}$$ may be grouped as you like.

(e) Upper right number of $$G^nG^n$$: $$F_{2n} = F_{n+1}F_n + F_nF_{n-1}$$. Upper left: $$F_{2n+1} = F_{n+1}^2 + F_n^2$$.

**Check.** (e) with n = 6: 8 · (13 + 5) = 144 ✓. And 13² + 8² = 233, which is $$F_{13}$$ ✓.

**Answer:** (a) The matrix above. (b) By induction. (c) 144. (d) 8. (e) $$F_{2n} = F_n(F_{n+1} + F_{n-1})$$ and $$F_{2n+1} = F_{n+1}^2 + F_n^2$$.

</details>

## In a paper

Angelos Katharopoulos, Apoorv Vyas, Nikolaos Pappas and François Fleuret, "Transformers are RNNs: Fast Autoregressive Transformers with Linear Attention", Proceedings of the 37th International Conference on Machine Learning, PMLR 119 (2020).

A language model or a program that paints pictures works through a long sequence: words, or the points of a picture. For each place it looks at the other places and takes something from them. That is called *attention*. For each of the N places there are three lists of numbers. The *query* says what this place is looking for. The *key* says what it has to offer. The *value* is what others get from it. All queries stand as rows in a matrix Q, all keys in K, all values in V. (One place per row: see Problem 9.)

Place i asks all places j. How well do its query and their key fit together? That is a number, a dot product. With these numbers as weights it takes an average of the values. In the paper the queries and keys first go through a function φ that makes all numbers positive. Then the sum over all places, for all queries at once, is

$$\bigl(\varphi(Q)\,\varphi(K)^{\mathsf T}\bigr)V$$

Look at the sizes. φ(Q) is N × C, $$\varphi(K)^{\mathsf T}$$ is C × N, and V is N × M. So the bracket is an N × N table: every place with every other. For a picture with 3,072 numbers that is more than nine million. And now comes the idea of the paper, its equation (6):

$$\begin{aligned} & \bigl(\varphi(Q)\,\varphi(K)^{\mathsf T}\bigr)V \\ &= \varphi(Q)\bigl(\varphi(K)^{\mathsf T}V\bigr) \end{aligned}$$

*The same result, with the brackets moved.* On the right stands a C × M table in the bracket, and N no longer appears in its size. The authors say it in one line:

> further simplify it by making use of the associative property of matrix multiplication

{% include figure.html name="mp-attention" caption="The same three tables with the brackets at the front and at the back. On the left a square with N rows and N columns is built, on the right only a small table." %}

**Why does not every network do this?** In the usual attention the numbers $$QK^{\mathsf T}$$ are not used as they are. First each one goes into an exponential function. This function stands *between* the two products, and then there is no bracket that could be moved. The associative law is about machines in a row, and here something else is in the way. So the authors replace the exponential by a product of two φ. That is a different attention, not the old one in a faster way. In their speech test it was worse: 8.08 per cent errors against 5.12.

**Work it.** Three places, C = 2 and M = 2, with these numbers:

$$\varphi(Q) = \begin{pmatrix} 1 & 1 \\ 2 & 0 \\ 0 & 1 \end{pmatrix}$$

$$\varphi(K) = \begin{pmatrix} 1 & 2 \\ 0 & 1 \\ 2 & 0 \end{pmatrix}$$

$$V = \begin{pmatrix} 1 & 0 \\ 0 & 2 \\ 3 & 1 \end{pmatrix}$$

(a) Work out the product in both ways. (b) The weights of a place must add up to 1, so each row of the result is divided by the sum of its row in $$\varphi(Q)\varphi(K)^{\mathsf T}$$. What does place 1 get? How can you find this sum without the large table? (c) A fourth place arrives, with the key (1, 1) and the value (2, 2). What must be calculated anew in $$S = \varphi(K)^{\mathsf T}V$$? (d) Count the multiplications of both ways for general N, C and M. Put in N = 784 and N = 3072 with C = M = 32. When is the old way cheaper? (e) The paper reports that its network paints 4,462 times as many pictures per second as the old one, for N = 3072. Does that come from the brackets? In the appendix, for one picture at a time on the same graphics card, there are these times in seconds: old network 300.1, old network that stores its keys and values 70.4, new network 61.3.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *The large table first:*

$$\varphi(Q)\varphi(K)^{\mathsf T} = \begin{pmatrix} 3 & 1 & 2 \\ 2 & 0 & 4 \\ 2 & 1 & 0 \end{pmatrix}$$

Times V: (3 + 6, 2 + 2) = (9, 4), then (2 + 12, 4) = (14, 4), then (2, 2). *The small table first:*

$$S = \varphi(K)^{\mathsf T}V = \begin{pmatrix} 7 & 2 \\ 2 & 2 \end{pmatrix}$$

Then (1, 1) times S is (9, 4), (2, 0) times S is (14, 4), and (0, 1) times S is (2, 2) ✓.

(b) The sum of row 1 is 6, so place 1 gets (9/6, 4/6) = (1.5, 0.67). The sum is $$\varphi(Q_1)$$ times the *sum of all keys*, (1, 1) · (3, 3) = 6. So one more list is enough, z = (3, 3).

(c) Only one small table is added, the key as a column times the value as a row:

$$\begin{pmatrix} 1 \\ 1 \end{pmatrix}\begin{pmatrix} 2 & 2 \end{pmatrix} = \begin{pmatrix} 2 & 2 \\ 2 & 2 \end{pmatrix}$$

S becomes the table with the rows (9, 4) and (4, 4), and z becomes (4, 4). *Everything that came before is held in S and z*, and their size does not grow. That is why the title says that such a network is an RNN, a machine with a fixed memory that is updated at each step.

(d) Large table first: N · C · N + N · N · M = N²(C + M). Small table first: C · N · M + N · C · M = 2NCM. For C = M = 32 the quotient is N/32: 24.5 for N = 784, and 96 for N = 3072. If N is smaller than 32, the old way is cheaper. "Linear" only means that the cost grows in proportion to N. It does not say who is faster for a short text.

(e) No. The brackets give a factor of 96, and only in one place of the calculation. The rest comes from two other things. The old network, as it was tested, forgets everything after each point and starts again. If it stores its keys and values, the time falls from 300.1 to 70.4 seconds. And the 4,462 was measured with many pictures at once. The new network needs so little memory that far more of them fit on the card. For a single picture the new network is 300.1/61.3 = 4.9 times as fast as the old one, and only 70.4/61.3 = 1.15 times as fast as the old one with a memory. (With a single picture the card is far from busy, as the authors say themselves. So 4.9 is not the whole truth either.) All of these numbers are honest, but they answer different questions. *Ask each time: faster than what, and doing what?*

</details>

**Two sentences to check.** The text of the appendix says that the new network is "almost 6.6× faster than softmax transformers for generating an image on CIFAR-10". The table it speaks of gives the times 300.1 and 61.3, and that is 4.9. And in the formulas for training, equation (13) of the paper multiplies the list $$\nabla_{\bar V_i}L$$ from the *left* by the transpose of a C × M table. This fits only if the list is a row. Equation (14) puts a T on the same list to make a row of it, so there it is a column. Both formulas are right if you read them with good will. If you type them as they stand, one of them stops with an error. The domino rule finds such a thing in ten seconds.

**Four things for a reader.** First, write the sizes under every product. Second, look for the narrow place: a small inner number is an invitation to move the brackets. Third, ask what stands between two matrices. A function that works number by number blocks the law. Fourth, "a column times a row" is a whole table. If you see a sum of such tables, you are looking at a matrix product that is built up one input at a time.

## In code

Optional. Nothing later depends on it.

The program multiplies matrices with exact whole numbers and counts the multiplications. It builds random tables for the attention of the paper and puts the brackets in both ways.

```python
"""Move the brackets: the same product, a different amount of work."""
import random

count = 0


def product(a, b):
    """Row times column, and count the multiplications."""
    global count
    assert len(a[0]) == len(b), "the inner sizes do not agree"
    count += len(a) * len(b) * len(b[0])
    columns = list(zip(*b))
    return [[sum(x * y for x, y in zip(row, column)) for column in columns]
            for row in a]


def transpose(a):
    return [list(row) for row in zip(*a)]


def table(rows, columns):
    return [[random.randint(0, 9) for _ in range(columns)]
            for _ in range(rows)]


def cost(work):
    """Do the work and return its result and its multiplications."""
    global count
    count = 0
    result = work()
    return result, count


if __name__ == "__main__":
    random.seed(12)
    c = m = 8
    print("   N   large table first   small table first   quotient")
    for n in (4, 8, 32, 128, 256):
        q, k, v = table(n, c), table(n, c), table(n, m)
        first, a = cost(lambda: product(product(q, transpose(k)), v))
        second, b = cost(lambda: product(q, product(transpose(k), v)))
        assert first == second
        print(f"{n:4}{a:20,}{b:20,}{a / b:11.1f}")
```

```text
   N   large table first   small table first   quotient
   4                 256                 512        0.5
   8               1,024               1,024        1.0
  32              16,384               4,096        4.0
 128             262,144              16,384       16.0
 256           1,048,576              32,768       32.0
```

The results agree to the last digit, because whole numbers are not rounded. With ordinary computer numbers the two ways differ in the last digits, and that is normal: addition is rounded each time, and the brackets change the order of the additions.

**Your turn.** For a long chain of matrices there are many ways to set the brackets. Write a function that finds the cheapest one. (Think of the *last* product: it splits the chain at one place. If you know the cheapest way for the left part and for the right part, you only have to try all places.) Test it with Problem 5.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
from functools import lru_cache


def cheapest(sizes):
    """sizes = (rows of the first, inner sizes ..., columns of the last)."""
    @lru_cache(maxsize=None)
    def best(i, j):
        """Cost and brackets for the matrices i to j - 1."""
        if j == i + 1:
            return 0, chr(ord("A") + i)
        ways = []
        for k in range(i + 1, j):
            left, right = best(i, k), best(k, j)
            last = sizes[i] * sizes[k] * sizes[j]
            ways.append((left[0] + right[0] + last,
                         f"({left[1]}{right[1]})"))
        return min(ways)
    return best(0, len(sizes) - 1)


def from_the_left(sizes):
    return sum(sizes[0] * sizes[k] * sizes[k + 1]
               for k in range(1, len(sizes) - 1))


for sizes in ((5, 800, 10, 2000), (5, 800, 10, 2000, 1),
              (60, 5, 90, 40, 8, 70, 3, 50, 20, 65, 30)):
    price, brackets = cheapest(sizes)
    print(f"{price:9,} {brackets}")
    print(f"{from_the_left(sizes):9,} from the left")
```

```text
  140,000 ((AB)C)
  140,000 from the left
   32,000 (A(B(CD)))
  150,000 from the left
   33,840 ((A(B(C(D(EF)))))(((GH)I)J))
  572,400 from the left
```

The letters stand for the tables in the order on paper, so A is here what Problem 5 called C. For ten matrices there are 4,862 ways to set the brackets, and the best one here is about seventeen times cheaper than going from left to right. The function does not try all of them. It remembers the best way for every piece of the chain, and there are only 55 pieces.

</details>
