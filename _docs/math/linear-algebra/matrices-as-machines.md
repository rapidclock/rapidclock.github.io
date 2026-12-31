---
title: "Matrices as Machines"
description: "A sign maker types four numbers, and all letters lean, turn or flip. What do the four numbers mean? They say where two arrows land, and everything else follows. You learn to read a table of numbers as a machine that moves space, to write such a table for a machine that you can only test, and to notice when a machine is not of this kind. The paper lets a neural network turn its head."
level: Advanced
time: 4 h
math: true
prereqs:
  - /math/linear-algebra/lines-planes-and-the-cross-product/
next:
  - /math/linear-algebra/matrix-multiplication/
---

## The problem

A sign maker cuts letters from vinyl and sticks them on shop windows. A baker wants the name of the shop in letters that lean to the right, like italics. The letters go on the *inside* of the glass, so that the rain does not get at them. People read them from outside.

The program of the cutting machine has a field with the name "transform". For a new letter it shows four numbers:

> 1  0  0  1

There is no manual. So the sign maker tries things out with an F and writes down what happens:

| typed | what the letter does |
| --- | --- |
| 2 0 0 1 | twice as wide |
| 1 0 0 2 | twice as tall |
| 1 0.2 0 1 | climbs like a ramp |
| 1 0 0.2 1 | leans to the right |
| −1 0 0 1 | flips, left and right change places |

{% include figure.html name="mm-window" caption="What people must see from the street, and what the machine must cut, seen from inside the shop. Which four numbers make the right letter from an ordinary F?" %}

"Leaning needs 0.2 in the third place, and flipping needs −1 in the first," thinks the sign maker, and types −1 0 0.2 1. The letters are cut, they are stuck on the glass, and from the street they lean *to the left*.

You can go on trying. There are only four numbers. But the same field turns up elsewhere with nine numbers, with twelve, or with a million, and then nobody finds anything by trying. **What do the four numbers say?**

## Building the idea

### Step 1: Follow two arrows

Do not look at the whole letter. Look at two arrows only: one step to the right, (1, 0), and one step up, (0, 1). They have names. In this stage they are called $$\mathbf e_1$$ and $$\mathbf e_2$$, and together they are the **standard basis**. In space there are three of them, and for a list of n numbers there are n: each has a single 1 and otherwise only 0.

Now go through the experiments again and ask where these two arrows land.

| typed | $$\mathbf e_1$$ lands at | $$\mathbf e_2$$ lands at |
| --- | --- | --- |
| 1 0 0 1 | (1, 0) | (0, 1) |
| 2 0 0 1 | (2, 0) | (0, 1) |
| 1 0.2 0 1 | (1, 0.2) | (0, 1) |
| 1 0 0.2 1 | (1, 0) | (0.2, 1) |
| −1 0 0 1 | (−1, 0) | (0, 1) |

You see it at once. *The first two numbers are the place where $$\mathbf e_1$$ lands. The last two are the place where $$\mathbf e_2$$ lands.* That is the whole manual.

Now the baker's letters. From outside, one step up must become a step up that leans to the right. Seen from inside, right and left are swapped. So $$\mathbf e_2$$ must go to (−0.2, 1), and $$\mathbf e_1$$ must go to (−1, 0). Type **−1 0 −0.2 1**. The sign maker's mistake was to add two recipes. The question is always the same, and it is simpler: *where shall the two arrows land?*

### Step 2: Everything else follows

But is it enough to know what happens to two arrows? A letter has many corners. Take the upper right corner of the F, at (3, 5). You get there with 3 steps to the right and 5 steps up:

$$\begin{pmatrix} 3 \\ 5 \end{pmatrix} = 3\,\mathbf e_1 + 5\,\mathbf e_2$$

And the machine is well-behaved. If you put in a mixture, it puts out the *same* mixture of the outputs. Three times where $$\mathbf e_1$$ lands plus five times where $$\mathbf e_2$$ lands:

$$3\begin{pmatrix} -1 \\ 0 \end{pmatrix} + 5\begin{pmatrix} -0.2 \\ 1 \end{pmatrix} = \begin{pmatrix} -4 \\ 5 \end{pmatrix}$$

{% include figure.html name="mm-grid" caption="The machine takes the square net to a slanted net. The corner is three steps along the first arrow and five along the second, before and after." %}

Look at the net in the picture. Equal squares become equal parallelograms. Straight lines stay straight, parallel lines stay parallel, the middle stays the middle, and 0 stays where it is. *The address stays the same, only the net is new.*

This good behaviour has a name. A machine f that takes in vectors and puts out vectors is **linear** if it obeys two rules, for all vectors and all numbers c:

$$\begin{aligned} f(\mathbf u + \mathbf v) &= f(\mathbf u) + f(\mathbf v) \\ f(c\,\mathbf u) &= c\,f(\mathbf u) \end{aligned}$$

In words: *it does not matter whether you mix first and then use the machine, or use the machine first and then mix.* Such a machine is also called a **linear map**. You have met many. Doubling a recipe is one, taking a shadow is one (lesson 12.2), and differentiating is one (lesson 9.3).

### Step 3: The table and its two readings

Now write the landing places next to each other as *columns*:

$$A = \begin{pmatrix} -1 & -0.2 \\ 0 & 1 \end{pmatrix}$$

Such a table is a **matrix** (two of them are two *matrices*). The machine for the input $$\mathbf x$$ is written $$A\mathbf x$$, and you work it out like this:

$$A\mathbf x = x_1\,(\text{column 1}) + x_2\,(\text{column 2})$$

> **The columns of a matrix are the places where the standard basis lands. The output is a mixture of the columns, and the input says how much of each.**

That is the *column reading*. There is a second one. Work out only the first number of the output for the corner (3, 5): it is −1 · 3 + (−0.2) · 5. That is the first *row* of the table, times the input, number by number, and added up. It is a dot product:

$$A\mathbf x = \begin{pmatrix} (\text{row 1})\cdot\mathbf x \\ (\text{row 2})\cdot\mathbf x \end{pmatrix}$$

That is the *row reading*. Both give the same numbers, because they are the same four products, sorted differently. Which one do you need? That depends on the question.

- *What does this one input do to everything?* Look at its column.
- *Where does this one output come from?* Look at its row.

People who work with matrices switch between the two many times a day. Practise both. With the row reading you calculate faster, and with the column reading you understand.

The number in row i and column j is called $$a_{ij}$$, first the row, then the column. It says how much of input j gets into output i.

*One warning about the field of the cutting machine.* It wanted the four numbers column by column. Other programs want them row by row. If you mix this up, the letter climbs instead of leaning. So before you trust such a field, type 1 0 0.2 1 and look.

### Step 4: Read a machine at sight

Two columns are two arrows. Draw them, and you see what the machine does.

{% include figure.html name="mm-gallery" caption="Six machines and what they do to the same F. The two arrows are the two columns." %}

- **Stretch.** Each arrow keeps its direction and changes its length. So the first column has a number only at the top, and the second only at the bottom. The places from the upper left to the lower right are called the **diagonal** of the matrix. A stretch has numbers on the diagonal and 0 everywhere else.
- **Lean.** One arrow stays, and the other tips over. In books this is called a *shear*.
- **Mirror.** The way from the first arrow to the second now goes *with* the clock, and not against it as before. The letter can no longer be read.
- **Turn.** Both arrows turn by the same angle θ. The first one lands at (cos θ, sin θ), by the unit circle. The second one stands a quarter turn further on, at (−sin θ, cos θ):

$$R = \begin{pmatrix} \cos\theta & -\sin\theta \\ \sin\theta & \cos\theta \end{pmatrix}$$

- **Turn and stretch.** The columns are (a, b) and (−b, a), still at right angles and equally long. You know this machine well. It is multiplying by the complex number a + bi (lesson 7.4).
- **Flatten.** Both columns point along one line. Then every mixture of them lies on this line too. The whole letter is pressed onto it, and nobody can get the letter back.

The machine that does nothing also has a name. Its columns are $$\mathbf e_1$$ and $$\mathbf e_2$$ themselves. It is the **identity matrix** I, and $$I\mathbf x = \mathbf x$$. This is what the field showed at the start.

The turn is the table that the paper lab of Stage 6 promised. There, one clock of a position code went from (s, c) to a new pair, with the four multipliers cos ωk, sin ωk, −sin ωk and cos ωk. Written as a table, that is a turn by the angle ωk. (It goes with the clock, because the lab wrote the sine first.) The table in the paper RoFormer of Stage 7 is made of such turns, one for each pair.

*A trap on every screen.* In mathematics the second number goes up. In most picture files and programs it goes *down*, because the first line of a picture is the top one. Then the same matrix R turns the picture *with* the clock. Nothing is wrong with your formula. The page is upside down.

### Step 5: Not only pictures, and not only squares

A matrix need not move a plane. It takes in a list and gives out a list, and the two may have different lengths. A matrix with m rows and n columns is called an m × n matrix. **It takes in n numbers and gives out m.** One column for each input, one row for each output.

{% include figure.html name="mm-size" caption="A 2 by 3 matrix eats three numbers and gives back two. The column says how much one input counts, the row says how one output is made." %}

*Three sacks, three nutrients.* In lesson 12.1 a keeper mixed a ration from pellets, grain and "Complete". Put the three bags side by side:

$$\begin{pmatrix} 10 & 4 & 12 \\ 4 & 2 & 5 \\ 2 & 14 & 9 \end{pmatrix}\begin{pmatrix} 3 \\ 3 \\ 0 \end{pmatrix} = \begin{pmatrix} 42 \\ 18 \\ 48 \end{pmatrix}$$

What goes in is the number of scoops, and what comes out is protein, fat and carbohydrates. A column is a sack. A row is a nutrient: the first one gives the protein. So the question of that lesson, "can this ration be mixed?", now reads: *does the machine ever put out this list?* Lesson 12.6 is about it.

*Space on paper.* How did the figures of lesson 12.3 get onto a flat page? By a machine that takes in three numbers and puts out two. You only have to decide where the three edges of a box are drawn. For the picture of the sun sail this was

$$P = \begin{pmatrix} 0.92 & -0.45 & 0 \\ -0.10 & -0.42 & 1 \end{pmatrix}$$

One metre along the wall is drawn to the right and a little down, one metre into the garden to the left and down, and one metre upwards straight up. Hook C at (2, 4, 2.25) then lands at

$$2\begin{pmatrix} 0.92 \\ -0.10 \end{pmatrix} + 4\begin{pmatrix} -0.45 \\ -0.42 \end{pmatrix} + 2.25\begin{pmatrix} 0 \\ 1 \end{pmatrix}$$

That is (0.04, 0.37), so almost at the foot of the wall under hook A. Look at the first figure of that lesson. It is so.

*A single row* is a machine that turns a list into one number, a dot product. A shopping bill is one. *Two columns with three numbers each* take a flat sheet and lay it into space, at a slant. That is the span of two vectors.

If the sizes do not fit, there is no answer. A machine with three slots cannot take two numbers. This is not a nuisance, it is a free check. If you want to work out something and the sizes do not fit, then you have mixed up rows and columns or inputs and outputs.

### Step 6: Machines that are not of this kind

Most machines are not linear. The two rules are strict, and some very harmless things break them.

| machine | what breaks |
| --- | --- |
| (x, y) to (x + 5, y) | 0 does not stay at 0 |
| (x, y) to (xy, y) | twice the input gives 4 times xy |
| x to its size, $$\lvert x\rvert$$ | 1 and −1 add to 0, the sizes to 2 |
| cut off everything above 255 | 200 + 200 gives 255 |

*Three quick tests.* Put in 0: does 0 come out? Put in twice as much: does twice as much come out? Put in a sum: does the sum come out? One failure is enough, and the machine is not linear. But passing is no proof. The size $$\lvert x\rvert$$ passes the first two tests, as long as you only double. It fails with −1, and with sums. If you have the *formula*, you can see the answer: a machine is linear exactly if every output is a sum of fixed multiples of the inputs, with no extra number, no product of two inputs, no power, no "if".

*A trap in the language.* In Stage 1 the graph of y = 2x + 5 was a straight line, and many books call that a "linear function". In the sense of this stage it is **not** linear, because 0 goes to 5. Twice the input does not give twice the output. A taxi ride with a basic fee is the everyday example. Papers say **affine** for "a matrix plus a shift".

*And a trick that saves the matter.* A shift is so useful that nobody wants to do without it. So you give the machine one more input that is always 1:

$$\begin{pmatrix} 1 & 0 & 5 \\ 0 & 1 & 2 \end{pmatrix}\begin{pmatrix} x \\ y \\ 1 \end{pmatrix} = \begin{pmatrix} x + 5 \\ y + 2 \end{pmatrix}$$

The third column is the shift. For this reason the "transform" fields of web pages and drawing programs have six numbers and not four. The last two are where the point 0 lands.

### Step 7: Get the matrix from tests

You will often meet a machine of which you have no formula: a scanner, a sensor, a program that somebody else wrote. If it is linear, you can find out *everything* about it with a few tests. Put in $$\mathbf e_1$$ and write down what comes out. That is column 1. Put in $$\mathbf e_2$$, and that is column 2. With n inputs you need n tests. Then test the table itself: put in 0, and put in one more list that is far away from the others. If the table predicts the output wrongly, the machine is not linear. If it predicts it rightly, that is a good sign, but no proof. (Example 3 shows a test that passes for the wrong reason.)

If you cannot put in exactly these arrows, take others and calculate back. Suppose that (2, 0) lands at (6, 2) and (1, 1) lands at (4, 5). Then $$\mathbf e_1$$ lands at half of the first, (3, 1). And $$\mathbf e_2 = (1, 1) - \mathbf e_1$$ lands at (4, 5) − (3, 1) = (1, 4). Done: all that a linear machine needs is mixing.

Try it. Set the two arrows with the four sliders. Can you make the baker's letter? Can you make a turn? What do you have to do so that the letter disappears into a line?

{% include viz.html type="function-plot" family="letter" caption="You choose where the two arrows land, and the F follows. The grey letter is the original." %}

## Where the formula comes from

**Every linear machine is a matrix.** Let f be linear with n inputs. Any input is a mixture of the standard basis, and the amounts are its own components:

$$\mathbf x = x_1\mathbf e_1 + x_2\mathbf e_2 + \dots + x_n\mathbf e_n$$

Apply f. By the first rule the sum may be taken apart, and by the second one the numbers may move to the front:

$$f(\mathbf x) = x_1 f(\mathbf e_1) + x_2 f(\mathbf e_2) + \dots + x_n f(\mathbf e_n)$$

On the right only the n lists $$f(\mathbf e_1), \dots, f(\mathbf e_n)$$ belong to the machine. Write them side by side as columns, call the table A, and the line says $$f(\mathbf x) = A\mathbf x$$. *That is the reason why matrices exist.* Nobody invented the rule for calculating with them out of a love of tables. If mixing first or mixing last makes no difference, there is no other possibility.

**Every matrix is a linear machine.** That is the other direction, and it needs its own reason. Look at one output. It is a dot product of a fixed row $$\mathbf r$$ with the input, and by lesson 12.2

$$\begin{aligned} \mathbf r\cdot(\mathbf u + \mathbf v) &= \mathbf r\cdot\mathbf u + \mathbf r\cdot\mathbf v \\ \mathbf r\cdot(c\,\mathbf u) &= c\,(\mathbf r\cdot\mathbf u) \end{aligned}$$

So each output obeys the two rules, and therefore the whole list does.

**A shadow is a machine.** Lesson 12.2 took the projection of $$\mathbf x$$ onto a direction $$\mathbf w$$:

$$\frac{\mathbf w\cdot\mathbf x}{\lvert\mathbf w\rvert^2}\,\mathbf w$$

It obeys both rules, so it must be a matrix. Which one? Do what Step 7 says. The dot product $$\mathbf w\cdot\mathbf e_1$$ is just $$w_1$$. So column 1 is $$w_1\mathbf w$$, divided by $$\lvert\mathbf w\rvert^2$$, and so on. For the borehole of that lesson, $$\mathbf w = (2, 1, -2)$$ with $$\lvert\mathbf w\rvert^2 = 9$$:

$$P = \frac19\begin{pmatrix} 4 & 2 & -4 \\ 2 & 1 & -2 \\ -4 & -2 & 4 \end{pmatrix}$$

All columns are multiples of $$\mathbf w$$, as they must be: everything lands on one line. In row i and column j stands $$w_iw_j$$. It is a table of all products of $$\mathbf w$$ with itself, a times table. Papers write it $$\mathbf w\mathbf w^{\mathsf T}$$. The raised T is read "transpose". It lays a column down on its side, so that it becomes a row. A column times a row gives a whole table. The other way round, a row times a column gives a single number, the dot product: $$\mathbf w^{\mathsf T}\mathbf x = \mathbf w\cdot\mathbf x$$. That was the $$y_j^T x$$ in the paper of lesson 8.8.

And now you can read the paper of lesson 12.2. The rest, what remains when the shadow is taken away, is

$$\mathbf x - P\mathbf x = (I - P)\,\mathbf x$$

There the matrix was called $$M_{\mathbf w}$$, and it was written $$I - \frac{\mathbf w\mathbf w^{\mathsf T}}{\lVert\mathbf w\rVert^2}$$. In words: do nothing, and then take away the shadow. Two matrices of the same size are added or subtracted number by number, because that is what happens to their outputs.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** You need one sentence: a machine that respects mixing is known when you know where the standard basis lands. Write the landing places as columns. The rule for A times x is this sentence in symbols. A turn, a mirror, a shadow, a drawing of space: ask twice or three times "where does this arrow go?", and the matrix stands there.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The crooked scan

A tailor scans old sewing patterns. A pattern is a large sheet with lines, along which the cloth is cut. On each sheet a test square is printed in the lower left corner, with sides of 10 centimetres. This scanner pulled the sheet in crookedly. In the file the lower left corner of the square is at (0, 0), its right corner at (9.8, 0.4), its upper corner at (−0.5, 10), and the corner opposite at (9.3, 10.4).

**Asked.** Where in the file is a point (x, y) of the sheet? In the file there is a mark for the sleeve at (23.7, 17). Where is it on the sheet?

**Plan.** The corner 0 stays at 0, and the scanner treats all parts of the sheet alike. So try a matrix. The square gives the two columns. The fourth corner is the test. For the way back, two equations with two unknowns.

**Work.** *The columns.* The arrow (10, 0) lands at (9.8, 0.4), so $$\mathbf e_1$$ lands at a tenth of it. In the same way for $$\mathbf e_2$$:

$$A = \begin{pmatrix} 0.98 & -0.05 \\ 0.04 & 1.00 \end{pmatrix}$$

*The test.* If the scanner is linear, the opposite corner must be at the sum of the two others: (9.8 − 0.5, 0.4 + 10) = (9.3, 10.4) ✓. It is.

*The way back.* We look for the input that gives (23.7, 17):

$$\begin{aligned} 0.98x - 0.05y &= 23.7 \\ 0.04x + 1.00y &= 17 \end{aligned}$$

From the second line y = 17 − 0.04x. Put it in: 0.98x − 0.85 + 0.002x = 23.7, so 0.982x = 24.55 and x = 25. Then y = 16.

**Close.** The mark is at (25, 16) on the sheet. *Check forwards:* 25 · (0.98, 0.04) + 16 · (−0.05, 1) = (24.5 − 0.8, 1 + 16) = (23.7, 17) ✓.

*Now read the machine.* Column 1 has the length 0.981 and points 2.3° upwards. Column 2 has the length 1.001 and is tipped to the left by 2.9°. So it is nearly a turn by 2 to 3 degrees, plus a loss of 2 per cent in one direction. That fits a sheet that went in at a slant and slipped a little.

*What if nobody had noticed?* The distance from the corner to the mark is $$\sqrt{25^2 + 16^2} = 29.7$$ centimetres on the sheet and $$\sqrt{23.7^2 + 17^2} = 29.2$$ in the file. The sleeve would be half a centimetre short. That is why the square is printed there.

{% include figure.html name="mm-scan" caption="The sheet and its scan, drawn with a larger slant than the real one. The test square gives both columns, and its fourth corner is the test." %}

### Example 2: Your move. Four microphones and two loudspeakers

A band plays into four microphones: voice, guitar, piano, drum. A mixing desk makes two signals from them, one for the left and one for the right loudspeaker. The voice goes to both with 0.7. The guitar goes to the left with 0.9 and to the right with 0.3. The piano goes to the left with 0.2 and to the right with 0.8. The drum goes to both with 0.5. At each instant every microphone delivers a number, which can be negative.

- (a) Write the desk as a matrix. How many numbers go in, and how many come out?
- (b) At one instant the microphones deliver (2, −1, 3, 4). What do the loudspeakers get?
- (c) What does column 3 say, in words? What does row 1 say?
- (d) A karaoke machine takes the left signal minus the right one. Write this as a matrix with one row and four inputs. What is left of the music?
- (e) Somebody has only the finished two signals and wants the four microphones back. Find two different inputs of the desk that give the same output. What follows?

<details class="check" markdown="1">
<summary>Part (a): the matrix</summary>

One column for each microphone, one row for each loudspeaker:

$$M = \begin{pmatrix} 0.7 & 0.9 & 0.2 & 0.5 \\ 0.7 & 0.3 & 0.8 & 0.5 \end{pmatrix}$$

It is a 2 × 4 matrix. Four numbers go in, two come out. The text gave the numbers microphone by microphone, so it gave the *columns*. If you had written them down as rows, you would have a machine with two inputs and four outputs, which nobody has built here.

</details>

<details class="check" markdown="1">
<summary>Part (b): one instant</summary>

With rows:

$$\begin{aligned} \text{left} &= 1.4 - 0.9 + 0.6 + 2.0 = 3.1 \\ \text{right} &= 1.4 - 0.3 + 2.4 + 2.0 = 5.5 \end{aligned}$$

In a digital desk this happens 48,000 times a second, with the same eight numbers each time.

</details>

<details class="check" markdown="1">
<summary>Part (c): two readings</summary>

*Column 3* is the fate of the piano: 0.2 to the left, 0.8 to the right. So you hear it on the right side. *Row 1* is the recipe of the left loudspeaker: much guitar, a good deal of voice, some drum, a little piano.

The sound engineer who moves an instrument to another place on the stage changes a column. If the left loudspeaker rattles, the technician looks at a row.

</details>

<details class="check" markdown="1">
<summary>Part (d): karaoke</summary>

Take row 1 minus row 2:

$$\begin{pmatrix} 0 & 0.6 & -0.6 & 0 \end{pmatrix}$$

The voice is gone, and guitar and piano remain, at 0.6. *But the drum is gone too.* The trick removes everything that sits exactly in the middle, and it does not know what a voice is. (The minus sign at the piano is a swing in the opposite direction. The ear does not notice it.)

*When does the trick fail?* On many recordings the voice has an echo, and the echo is not the same on both sides. Then the voice disappears and its echo stays, like a ghost.

</details>

<details class="check" markdown="1">
<summary>Part (e): the way back</summary>

Look for an input that gives silence. Voice and drum both sit in the middle, so let them cancel: 0.7 · 5 − 0.5 · 7 = 0. The input (5, 0, 0, −7) gives (0, 0).

Then you can add it to any other input, and the output does not change. By (b), the inputs (2, −1, 3, 4) and (7, −1, 3, −3) both give (3.1, 5.5). *So nobody can find the four microphones from the two signals alone*, not with any calculation. The information is not hidden, it is gone.

And yet there are programs that take the voice out of a finished song. They know something more: what voices and drums usually sound like. They do not calculate back. They guess, and they guess well.

</details>

{% include figure.html name="mm-desk" caption="The desk as a machine. Each microphone is one column, and its arrow shows how much goes to the left and how much to the right. Voice and drum point in the same direction." %}

### Example 3: Off the usual path. The test in the middle that passed

A workshop engraves name plates with a laser. The plate is never clamped in exactly straight. So the operator burns two small test crosses and measures them. All lengths are in millimetres. The cross that was sent to (100, 0) is found at (103, 4). The one sent to (0, 100) is found at (−1, 102).

**The wrong turn.** "That gives me the two columns, a hundredth of each," says the operator:

$$W = \begin{pmatrix} 1.03 & -0.01 \\ 0.04 & 1.02 \end{pmatrix}$$

And because careful people test, a third cross goes to the middle, to (50, 50). The matrix says (51, 53). The ruler says (51, 53). Perfect. So the operator uses W for the whole job. The next plate is larger and has a line of text at (200, 200). It should come out at (204, 212). It is at (195, 203), nine millimetres off in both directions.

**What went wrong.** Nobody asked where the point 0 lands. It lands at (3, 3): the plate is not only turned, it is also *shifted*. So the machine is a matrix plus a shift, and the shift $$\mathbf s = (3, 3)$$ was hidden in both columns.

Then why did the test pass? The matrix W makes from the input (x, y) the sum of x/100 of the first cross and y/100 of the second. In each of them there is one shift. So the prediction contains the shift x/100 + y/100 times, and the truth contains it once. In the middle, at (50, 50), that is ½ + ½ = 1 time. *Just there the mistake cancels.* It cancels on the whole line through the two crosses. At (200, 200) the shift is counted 4 times, three times too often, and that makes 3 · 3 = 9 millimetres.

**How to notice.** Always test 0. If 0 does not stay at 0, the machine is no matrix. And do not place the test between the points that you have used already. Place it far outside, and not on the line through two of them. There a mistake grows. (At (300, −200) the operator would have found nothing again.) A test that stands where the data are tests hardly anything.

**The right way.** Three crosses: at 0, at (100, 0) and at (0, 100). Subtract the first from the two others: (103, 4) − (3, 3) = (100, 1) and (−1, 102) − (3, 3) = (−4, 99). So

$$\text{place} = \begin{pmatrix} 1.00 & -0.04 \\ 0.01 & 0.99 \end{pmatrix}\begin{pmatrix} x \\ y \end{pmatrix} + \begin{pmatrix} 3 \\ 3 \end{pmatrix}$$

For (200, 200) that is (192, 200) + (3, 3) = (195, 203) ✓. (Look at the columns as in Step 4. A plate that is only turned would give (a, b) and (−b, a). Here the first arrow is tipped by 0.6° and the second by 2.3°. So the laser itself also draws a little slanted. The three crosses catch this too.) A fourth cross somewhere far out is the test. Or write it as *one* matrix with three columns, with the input (x, y, 1), as in Step 6. Then three unknown columns need three tests, and nobody can forget one.

{% include figure.html name="mm-laser" caption="How far the operator's matrix is off, drawn four times too large. On the line through the two test crosses there is no mistake. Away from it the mistake grows." %}

## What people get wrong

**They read four numbers in the wrong order.** Some programs list a matrix column by column, others row by row. *How to notice:* put in $$\mathbf e_1$$. What comes out must be the first *column*. If it is the first row, the order is swapped.

**They call y = mx + b linear and then calculate as with a matrix.** *How to notice:* a basic fee, a zero offset, a shift, anything that is there even if the input is 0. Subtract it first, or give it a column of its own.

**They swap the sizes.** A 2 × 3 matrix has two rows and takes in *three* numbers. *How to notice:* the number of columns must be the length of the input. Say the sentence "one column for each input" while you write.

**They multiply place by place.** From the matrix with the columns (2, 1) and (3, 5) and the input (4, 7) they make a new table with four numbers. *How to notice:* a machine for vectors gives out a vector. If you still have a table in your hand, you have forgotten to add up.

**They turn in the wrong direction on a screen.** *How to notice:* put in a small angle and look. If the second number of your picture goes downwards, turn your sign of θ around.

**They read a table "from, to" as a matrix.** In many tables the row says *from where* and the column *to where*. For the machine "how many arrive" that is the wrong way round. *How to notice:* a column has to say what happens to *one* input. If things only move about and none gets lost, each column must add up to 1. (Problem 9.)

**They trust one test.** *How to notice:* ask yourself which mistake this test could have shown. In Example 3 the test in the middle could never show a shift.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Let

$$A = \begin{pmatrix} 2 & -1 \\ 0 & 3 \\ 1 & 1 \end{pmatrix}$$

$$B = \begin{pmatrix} 1 & 0 & 2 \\ -1 & 1 & 0 \end{pmatrix}$$

and $$\mathbf x = (4, -1)$$, $$\mathbf y = (2, 1, -3)$$.

- (a) Which of $$A\mathbf x$$, $$A\mathbf y$$, $$B\mathbf x$$, $$B\mathbf y$$ make sense?
- (b) Work out $$A\mathbf x$$ twice: as a mixture of columns, and row by row.
- (c) Work out $$B\mathbf y$$.
- (d) The output of A shall be (0, 3, 1.5). Which input does that? Find it without long calculation. (Try to see the first line as a condition.)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A has two columns, so it takes in two numbers: $$A\mathbf x$$. B has three columns: $$B\mathbf y$$. The other two do not exist.

(b) *Columns:* 4 · (2, 0, 1) − 1 · (−1, 3, 1) = (8 + 1, −3, 4 − 1) = (9, −3, 3). *Rows:* 2 · 4 + (−1)(−1) = 9, then 0 · 4 + 3 · (−1) = −3, then 4 − 1 = 3 ✓.

(c) Rows: 2 + 0 − 6 = −4 and −2 + 1 + 0 = −1. So (−4, −1).

(d) The second output is 3 times the second input, so $$x_2 = 1$$. The first output is 0, so $$2x_1 = x_2$$ and $$x_1 = 0.5$$. The third: 0.5 + 1 = 1.5 ✓. It fits, and that is luck. With two inputs you cannot hit three numbers at will.

**Check.** The column reading and the row reading of (b) agree.

**Answer:** (a) $$A\mathbf x$$ and $$B\mathbf y$$. (b) (9, −3, 3). (c) (−4, −1). (d) (0.5, 1).

</details>

**2.** Write down the matrix. Ask each time where the standard basis lands.

- (a) A letter shall become twice as wide and half as tall.
- (b) Right and up change places: (x, y) becomes (y, x).
- (c) A quarter turn *with* the clock.
- (d) A letter that is 5 units tall shall lean to the left, so that its top moves by 1 unit.
- (e) Everything falls straight down onto the x axis.
- (f) Half a turn.
- (g) Three numbers go in. Out come their sum and their average.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\mathbf e_1$$ to (2, 0) and $$\mathbf e_2$$ to (0, 0.5).

$$\begin{pmatrix} 2 & 0 \\ 0 & 0.5 \end{pmatrix}$$

(b) (1, 0) becomes (0, 1), and (0, 1) becomes (1, 0). This is a mirror on the line y = x.

$$\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$$

(c) An arrow to the right turns down, to (0, −1). An arrow upwards turns to the right, to (1, 0).

$$\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$$

Look how close (b) and (c) are. One sign makes a mirror into a turn.

(d) Five steps up move by 1 to the left, so one step up moves by 0.2.

$$\begin{pmatrix} 1 & -0.2 \\ 0 & 1 \end{pmatrix}$$

(e) (0, 1) falls onto (0, 0).

$$\begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$$

(f) Both arrows point the opposite way. This is −I.

$$\begin{pmatrix} -1 & 0 \\ 0 & -1 \end{pmatrix}$$

(g) Three inputs, two outputs, so 2 × 3. Here the rows are easier: the first adds, the second averages.

$$\begin{pmatrix} 1 & 1 & 1 \\ \tfrac13 & \tfrac13 & \tfrac13 \end{pmatrix}$$

**Check.** Send one more point through. For (c): (2, 1) becomes (1, −2). Both have the length √5, and the dot product 2 − 2 = 0 says that there is a right angle between them ✓. For (g): (3, 6, 9) gives (18, 6) ✓.

**Answer:** the seven matrices above.

</details>

**3.** What do these machines do to a letter? Say it in one sentence each.

- (a) $$\begin{pmatrix} 0.6 & -0.8 \\ 0.8 & 0.6 \end{pmatrix}$$
- (b) $$\begin{pmatrix} 0.6 & 0.8 \\ 0.8 & -0.6 \end{pmatrix}$$
- (c) $$\begin{pmatrix} 1 & 1 \\ -1 & 1 \end{pmatrix}$$
- (d) $$\begin{pmatrix} 2 & 4 \\ 1 & 2 \end{pmatrix}$$
- (e) $$\begin{pmatrix} 3 & 0 \\ 0 & -1 \end{pmatrix}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The columns are (0.6, 0.8) and (−0.8, 0.6). Both have length 1, and they stand at right angles. The second one is a quarter turn *further on* than the first. So it is a turn. The angle has the cosine 0.6 and the sine 0.8, which is 53.1° against the clock.

(b) The first column is the same. The second one is now (0.8, −0.6), a quarter turn *back*. So it is a mirror. Which line stays in place? The direction to the right goes to 53.1°, so the mirror stands half way, at 26.6°. That is the direction (2, 1). Test: 2 · (0.6, 0.8) + (0.8, −0.6) = (2, 1) ✓.

(c) The columns are (1, −1) and (1, 1), at right angles, both of length √2. The first arrow points 45° downwards. So it turns by 45° with the clock and makes everything 1.41 times as large.

(d) (4, 2) is twice (2, 1). Both arrows lie on one line, and the letter is flattened onto it. Different points land on the same spot: (2, 0) and (0, 1) both land at (4, 2).

(e) Three times as wide, and upside down. (Up and down change places. That is a mirror, not a turn: the letter cannot be read even if you stand on your head.)

**Check.** In (a) and (b) test the length of one more point that needs both columns. (3, 4) has the length 5. In (a) it goes to (−1.4, 4.8), and 1.96 + 23.04 = 25. In (b) it goes to (5, 0). The length is 5 each time ✓.

**Answer:** (a) turn by 53.1° against the clock; (b) mirror on the line through (2, 1); (c) turn by 45° with the clock and stretch by √2; (d) flatten onto the direction (2, 1); (e) stretch by 3 to the side and flip up and down.

</details>

**4.** Each of these programs takes in a list of five numbers and gives out a list. Which are linear? For those that are, say what the matrix looks like. For the others, give an input that proves it.

- (a) It reverses the order.
- (b) It sorts the numbers by size, the largest first.
- (c) It gives out the running total: the first number, the sum of the first two, and so on.
- (d) It subtracts the average from every number.
- (e) It divides every number by the sum of all of them.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *Linear.* Every output is one of the inputs. The matrix has a 1 on the line from the upper right to the lower left, and otherwise 0.

(b) *Not linear.* It passes the test with 0 and the test with twice as much. But take two inputs: (1, 0, 0, 0, 0) and (0, 1, 0, 0, 0). Both come out as (1, 0, 0, 0, 0), and the sum of these outputs is (2, 0, 0, 0, 0). The sum of the inputs is (1, 1, 0, 0, 0), and it comes out unchanged. That is not the same. *In the program there is an "if": which one is larger?*

(c) *Linear.* Row 1 is (1, 0, 0, 0, 0), row 2 is (1, 1, 0, 0, 0), and so on. The matrix has 1 on the diagonal and below it, and 0 above.

(d) *Linear*, although it does not look like it. The average is one fifth of each input, added up. So output 1 is ⅘ of input 1 minus ⅕ of each other. The matrix has ⅘ on the diagonal and −⅕ everywhere else. (It is I minus a shadow, the shadow on the list of ones. Lesson 12.2, Problem 3.)

(e) *Not linear.* Twice the input gives the *same* output and not twice as much: (1, 1, 1, 1, 1) gives five times 0.2, and (2, 2, 2, 2, 2) does so too. And for a sum of 0 it gives nothing at all.

**Check.** For (d) with (10, 0, 0, 0, 0): the average is 2, and the output is (8, −2, −2, −2, −2). That is ten times column 1 ✓.

**Answer:** (a), (c) and (d) are linear, (b) and (e) are not.

</details>

**5.** A linear machine takes in two numbers and gives out two. In a test, (1, 1) gave (3, 1) and (1, −1) gave (1, 5).

- (a) What will (4, 2) give? Do it without the matrix.
- (b) Find the matrix.
- (c) Suppose that the two tests had been (1, 1) with the output (3, 1), and (2, 2) with the output (6, 2). What do you know then? Give two different matrices that fit.
- (d) And if (2, 2) had given (6, 3)?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Mix the input from the two tests: s + t = 4 and s − t = 2, so s = 3 and t = 1. The output is the same mixture: 3 · (3, 1) + (1, 5) = (10, 8).

(b) $$\mathbf e_1$$ is half the sum of the two inputs, so it lands at half the sum of the outputs: (2, 3). $$\mathbf e_2$$ is half the difference: (1, −2).

$$\begin{pmatrix} 2 & 1 \\ 3 & -2 \end{pmatrix}$$

(c) The second test brings nothing new. A linear machine *must* double the output if you double the input. You know only that the two columns add up to (3, 1). The first column could be all of it, and the second one 0:

$$\begin{pmatrix} 3 & 0 \\ 1 & 0 \end{pmatrix}$$

Or the other way round, or anything between and beyond:

$$\begin{pmatrix} 0 & 3 \\ 0 & 1 \end{pmatrix}$$

Two tests are enough only if neither input is a multiple of the other. (An input in the opposite direction, such as (−1, −1), brings nothing new either.)

(d) Then the machine is not linear, or somebody has measured badly.

**Check.** The matrix of (b) on (4, 2): 8 + 2 = 10 and 12 − 4 = 8 ✓.

**Answer:** (a) (10, 8). (b) Columns (2, 3) and (1, −2). (c) Only that the columns add up to (3, 1). (d) The machine is not linear, or the test is wrong.

</details>

### In the wild

**6.** *Old brown photographs.* On a screen each point of a picture has three numbers, for red, green and blue light, from 0 to 255. Many photo programs have a "sepia" button that makes a picture look a hundred years old. A widespread recipe is

$$\begin{pmatrix} 0.393 & 0.769 & 0.189 \\ 0.349 & 0.686 & 0.168 \\ 0.272 & 0.534 & 0.131 \end{pmatrix}$$

- (a) What becomes of a medium grey (100, 100, 100)?
- (b) Which of the three input colours counts most? Where do you see it?
- (c) Send a red (200, 60, 30) and a blue (30, 60, 200) through. In both results divide the first number by the second and the second by the third. What do you find? How can you see it in the columns?
- (d) Results above 255 are cut off at 255. What becomes of white (255, 255, 255)? From which grey on does the program stop being linear?
- (e) How do you repair the recipe so that white does not get cut off?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) With three equal inputs you get the sums of the rows times 100: (135.1, 120.3, 93.7). More red than green, more green than blue: a brown.

(b) Green. Its column, the second one, has the largest numbers. (The eye judges brightness mostly by green, too.)

(c) Red gives (130.4, 116.0, 90.4), and blue gives (95.7, 85.2, 66.4). The quotients are 1.12 and 1.28 both times. *So both become the same brown, once lighter and once darker.* The columns show the reason. In each of them the first number is 1.12 times the second, and the second is 1.28 times the third. All three arrows point almost in the same direction. So the machine presses the whole space of colours onto one line. That is exactly how an old photograph works: it knows only light and dark.

(d) White gives (344.5, 306.8, 238.9), and after the cut (255, 255, 239). That is not brown at all, it is a pale yellow. The first row adds up to 1.351, so the trouble starts at 255/1.351 = 188.7. Above a grey of 188 the program is no longer a matrix. Bright clouds lose their brown, and all differences among them get smaller.

(e) Multiply the whole matrix by 1/1.351 = 0.740. Then white becomes (255, 227, 177), the lightest brown, and no grey is cut off. The picture gets darker, but it keeps its colour everywhere.

**Check.** No other input can now give more than 255 either: all numbers of the matrix are positive, so the largest output belongs to the largest inputs.

**Answer:** (a) (135.1, 120.3, 93.7). (b) Green, column 2. (c) The quotients agree, because the columns are almost parallel. (d) (255, 255, 239); from 189 on. (e) Multiply all nine numbers by 0.740.

</details>

**7.** *A shelf on paper.* A carpenter draws furniture like this: widths to the right, heights upwards, both in true length. What goes to the back is drawn to the upper right, and one centimetre of depth becomes 0.4 to the right and 0.3 upwards. Let x be the width, y the depth and z the height.

- (a) Write the matrix. How long is a depth of 40 centimetres on paper?
- (b) The shelf is 80 wide, 40 deep and 180 high. Where on paper is its rear upper right corner?
- (c) Which points in space land on the same spot of the paper as the point 0? Give a direction.
- (d) A screw is in the front at (30, 0, 50). Inside the shelf, 40 centimetres further back, there is a hole that seems to be at exactly the same place on paper. Where is it?
- (e) What does this mean for somebody who has only the drawing?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Three inputs, two outputs. The columns are the drawn edges:

$$\begin{pmatrix} 1 & 0.4 & 0 \\ 0 & 0.3 & 1 \end{pmatrix}$$

Column 2 has the length √(0.16 + 0.09) = 0.5. So 40 centimetres become 20.

(b) 80 · (1, 0) + 40 · (0.4, 0.3) + 180 · (0, 1) = (96, 192).

(c) x + 0.4y = 0 and 0.3y + z = 0. Choose y = 10. Then x = −4 and z = −3. The direction is (−4, 10, −3). *This is the direction in which you look.* Everything on such a line is seen as one point.

(d) Go along this direction until y = 40, that is 4 times: (30 − 16, 40, 50 − 12) = (14, 40, 38).

(e) From the drawing alone nobody can say how far back a point is. The reader adds this knowledge: "this will be a right angle, this will be the front". Drawings of impossible things live from it. Each corner is drawn correctly, and the eye fills in a depth that does not fit together. For the same reason a workshop drawing has at least two views.

**Check.** (d): 14 + 0.4 · 40 = 30 ✓ and 0.3 · 40 + 38 = 50 ✓.

**Answer:** (a) The columns are (1, 0), (0.4, 0.3), (0, 1), and the depth becomes 20 cm. (b) (96, 192). (c) All multiples of (−4, 10, −3). (d) (14, 40, 38). (e) The depth is lost.

{% include figure.html name="mm-shelf" caption="The shelf as the carpenter draws it. The screw in front and the hole at the back lie on one line of sight, so they are one point on paper." %}

</details>

**8.** *A robot that can go sideways.* Some robots stand on three wheels at the corners of a triangle. On the rim of each wheel there are little rollers, so that it can also slide sideways without resistance. The robot shall move with the speed $$v_1$$ to the right and $$v_2$$ forwards, in metres per second, and shall turn with w radians per second against the clock. Then the rims must run with these speeds:

$$\begin{pmatrix} s_1 \\ s_2 \\ s_3 \end{pmatrix} = \begin{pmatrix} -1 & 0 & 0.2 \\ 0.5 & -0.866 & 0.2 \\ 0.5 & 0.866 & 0.2 \end{pmatrix}\begin{pmatrix} v_1 \\ v_2 \\ w \end{pmatrix}$$

- (a) What must the wheels do so that the robot moves forwards with 1 m/s? What does wheel 1 do meanwhile? What must they do to turn on the spot?
- (b) What does the number 0.2 mean? What do the first two numbers of a row mean?
- (c) All three rims run with 0.3 m/s. How does the robot move?
- (d) The three columns are orthogonal to each other. Test it. Then use lesson 12.2 to find $$v_1$$, $$v_2$$ and w from the wheels, without solving equations.
- (e) The robot is to go to the right with 1 m/s, but the motor of wheel 1 is dead and the wheel stands still. The two others run as ordered. What does the robot do?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *Forwards* is the input (0, 1, 0), so the answer is column 2: (0, −0.866, 0.866). Wheel 1 stands still and slides along on its rollers. *Turning* is column 3: all three rims run equally fast, with 0.2 m/s for each radian per second.

(b) 0.2 metres is the distance of each wheel from the middle: speed on a circle is radius times angular speed (lesson 6.1). The first two numbers of a row are a unit vector, the direction in which this wheel drives. Row 1 is (−1, 0): wheel 1 drives to the left. So a row says: *take the shadow of the motion on my direction, and add my share of the turning.*

(c) (0.3, 0.3, 0.3) is 1.5 times column 3. The robot turns on the spot with 1.5 radians per second, about 86° per second.

(d) Column 1 · column 2 = −0.433 + 0.433 = 0. Column 1 · column 3 = −0.2 + 0.1 + 0.1 = 0. Column 2 · column 3 = 0 ✓. In a net with right angles each amount can be read off by itself, as a dot product with the column divided by its squared length. The squared lengths are 1.5, 1.5 and 0.12:

$$\begin{aligned} v_1 &= \frac{-s_1 + 0.5s_2 + 0.5s_3}{1.5} \\[4pt] v_2 &= \frac{0.866\,(s_3 - s_2)}{1.5} \\[4pt] w &= \frac{0.2\,(s_1 + s_2 + s_3)}{0.12} \end{aligned}$$

(e) Ordered is column 1, (−1, 0.5, 0.5). What the wheels do is (0, 0.5, 0.5). Put this into (d): $$v_1 = 0.5/1.5 = 0.33$$, $$v_2 = 0$$ and w = 0.2/0.12 = 1.67. *The robot creeps to the right at a third of the speed and spins at the same time*, with about 95° per second. Seen from outside, it goes in a small circle with the radius speed by angular speed, 0.33/1.67 = 0.2 metres. That is just the distance to wheel 1: the robot swings around its dead wheel. One dead motor does not take away one third of the motion. It makes another motion.

**Check.** Send (0.333, 0, 1.667) through the matrix: −0.333 + 0.333 = 0 ✓ and 0.167 + 0.333 = 0.5 ✓.

**Answer:** (a) (0, −0.866, 0.866); wheel 1 slides; for turning all equally fast. (b) The distance from the middle in metres; the direction of the wheel. (c) It turns on the spot with 1.5 rad/s. (d) The three formulas. (e) It moves to the right with 0.33 m/s and spins with 1.67 rad/s.

{% include figure.html name="mm-wheels" caption="The robot from above. Each row of the matrix is one wheel: the direction in which it drives, and its distance from the middle." %}

</details>

**9.** *Find the mistake.* At three metro stations you can borrow an umbrella and give it back at any of the three. The company counts for a year and makes this table.

| borrowed at | back at A | back at B | back at C |
| --- | --- | --- | --- |
| A | 0.7 | 0.2 | 0.1 |
| B | 0.3 | 0.5 | 0.2 |
| C | 0.2 | 0.2 | 0.6 |

On a rainy day 50 umbrellas are borrowed at A, 30 at B and 20 at C. A trainee multiplies the table, as it stands, by (50, 30, 20) and orders the vans accordingly.

- (a) What does the trainee get? How can you see at once that it is wrong?
- (b) Find the right matrix and the right numbers.
- (c) What do the columns of the right matrix add up to, and why?
- (d) The trainee's calculation is not nonsense. It is the answer to another question. Suppose that (50, 30, 20) is the waiting time in seconds at the return machines of A, B and C. What does the first number then mean?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Row by row: 35 + 6 + 2 = 43, 15 + 15 + 4 = 34, 10 + 6 + 12 = 28. Together that is 105 umbrellas. But only 100 were borrowed. Five umbrellas out of nothing.

(b) A machine has one column for each input. The input is "borrowed at A", so column 1 must say where the umbrellas of A end up. That is the first *row* of the table. So lay the table on its side:

$$\begin{pmatrix} 0.7 & 0.3 & 0.2 \\ 0.2 & 0.5 & 0.2 \\ 0.1 & 0.2 & 0.6 \end{pmatrix}\begin{pmatrix} 50 \\ 30 \\ 20 \end{pmatrix} = \begin{pmatrix} 48 \\ 29 \\ 23 \end{pmatrix}$$

(c) To 1. Each umbrella from A ends somewhere, and the shares of all its destinations make a whole. That is why the total stays the same: 48 + 29 + 23 = 100 ✓.

(d) Row 1 of the table times the waiting times is 0.7 · 50 + 0.2 · 30 + 0.1 · 20 = 43. That is an *average*: somebody who borrows at A waits 43 seconds on average when giving it back. So the same table gives two machines. Lying on its side it carries *amounts* forward, from the start to the destination. As it stands it carries *values* back, from the destination to the start. Lesson 12.5 has a name for this pair.

**Check.** (a) and (b) give different totals, and only one of them can be 100. But be careful: a right total alone proves nothing. With 40 borrowed at each station the trainee would get 40, 40, 40 and a total of 120, which is correct, and still not the right numbers.

**Answer:** (a) (43, 34, 28), and five umbrellas too many. (b) (48, 29, 23). (c) To 1, since no umbrella gets lost. (d) The average waiting time of somebody who borrows at A.

</details>

**10.** *Can you sharpen a blurred photo?* A shaky hand mixes each point of a picture with its neighbours. Take a picture with only one line of five points. The new value of each point is the average of three: the point itself and its two neighbours. Outside the picture everything is black, 0.

- (a) Write the matrix.
- (b) What becomes of a single bright point, (0, 0, 90, 0, 0)? What becomes of an edge, (90, 90, 0, 0, 0)?
- (c) Send (60, 60, 60, 60, 60) and (90, 30, 60, 90, 30) through.
- (d) Take the difference of the two inputs of (c). What does the machine do with it? What does this say about sharpening?
- (e) Is it the same with a line of four points? Look for an input that gives (0, 0, 0, 0).

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Row 1 has no left neighbour, and row 5 has no right one:

$$\frac13\begin{pmatrix} 1 & 1 & 0 & 0 & 0 \\ 1 & 1 & 1 & 0 & 0 \\ 0 & 1 & 1 & 1 & 0 \\ 0 & 0 & 1 & 1 & 1 \\ 0 & 0 & 0 & 1 & 1 \end{pmatrix}$$

(b) The bright point is 90 times column 3: (0, 30, 30, 30, 0), a smear. The edge becomes (60, 60, 30, 0, 0), a soft step.

(c) The even line gives (40, 60, 60, 60, 40). The other one: 120/3 = 40, 180/3 = 60, 180/3 = 60, 180/3 = 60, 120/3 = 40. *The same.* A flat grey and a lively pattern look exactly alike after the blur.

(d) The difference is (30, −30, 0, 30, −30). By linearity it must give the difference of the outputs, and that is 0. Test: 30 − 30 = 0, then 30 − 30 + 0 = 0, −30 + 0 + 30 = 0, and so on ✓. *This pattern is invisible for the machine.* You may add any multiple of it to a picture, and the blurred picture stays the same. So no program can tell from the blurred line what the sharp one was. What a sharpening program shows you there, it has invented.

(e) Let the input be (a, b, c, d). Row 1: a + b = 0. Row 2: a + b + c = 0, so c = 0. Row 4: c + d = 0, so d = 0. Row 3: b + c + d = 0, so b = 0, and then a = 0. Only black gives black. *With four points nothing gets lost*, and the blur can be undone. Whether a machine loses something cannot be guessed from its purpose. You must look at the numbers.

**Check.** In (c) the sums before and after differ: 300 goes in, and 260 comes out. The missing 40 have been smeared out over the edge. In the even line 60/3 = 20 are lost on each side, in the other one 90/3 = 30 on the left and 30/3 = 10 on the right ✓.

**Answer:** (a) The matrix above. (b) (0, 30, 30, 30, 0) and (60, 60, 30, 0, 0). (c) Both give (40, 60, 60, 60, 40). (d) It gives 0, so sharpening has no unique answer. (e) No, with four points only 0 gives 0.

</details>

### Stretch

**11.** *Differentiating is a matrix.* (This problem needs Stage 9.) Describe a function by a list of numbers, and then see what the derivative does with the list.

- (a) The list (a, b, c, d) stands for $$a + bx + cx^2 + dx^3$$. Which list belongs to the derivative? Write the matrix. Test it with $$5 - 2x + 4x^3$$.
- (b) What does this machine flatten? Which outputs are impossible?
- (c) The list (A, B) stands for $$A\cos x + B\sin x$$. Write the matrix of the derivative. What does it do, as a motion of the plane? Why must the fourth derivative be the function itself?
- (d) Now (A, B) stands for $$e^{2x}(A\cos 3x + B\sin 3x)$$. Find the matrix. Use it to find an antiderivative of $$e^{2x}\cos 3x$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The derivative is $$b + 2cx + 3dx^2$$, so the list is (b, 2c, 3d, 0). The columns are the derivatives of 1, x, x² and x³:

$$\begin{pmatrix} 0 & 1 & 0 & 0 \\ 0 & 0 & 2 & 0 \\ 0 & 0 & 0 & 3 \\ 0 & 0 & 0 & 0 \end{pmatrix}$$

The test: (5, −2, 0, 4) becomes (−2, 0, 12, 0), that is $$-2 + 12x^2$$ ✓. It works because the derivative goes through sums and constant factors (lesson 9.3). That is the same as "linear".

(b) Column 1 is 0. All constants are sent to 0, and that is the "+ C" of lesson 10.4. The last row is 0. So no output contains x³: to get one, you would need an $$x^4$$ in the input.

(c) The derivative is $$B\cos x - A\sin x$$, so (A, B) becomes (B, −A):

$$\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$$

That is a quarter turn with the clock (Problem 2). Four quarter turns are a full turn, so the fourth derivative brings back the function. And two quarter turns are half a turn, −I: the second derivative is minus the function.

(d) By the product rule the derivative is $$e^{2x}$$ times

$$\begin{aligned} & (2A + 3B)\cos 3x \\ & + (2B - 3A)\sin 3x \end{aligned}$$

So the matrix is

$$\begin{pmatrix} 2 & 3 \\ -3 & 2 \end{pmatrix}$$

a turn with a stretch. We look for the function whose derivative has the list (1, 0): 2A + 3B = 1 and −3A + 2B = 0. The second gives B = 1.5A. Put it in: 6.5A = 1, so A = 2/13 and B = 3/13. An antiderivative is

$$\tfrac{1}{13}\,e^{2x}\,(2\cos 3x + 3\sin 3x)$$

By parts you would need two rounds and a trick (lesson 10.6). Here it is two equations.

**Check.** Differentiate the result at x = 0: (1/13)(2 · 2 + 3 · 3) = 1, and $$e^0\cos 0 = 1$$ ✓.

**Answer:** (a) The matrix with 1, 2, 3 above the diagonal. (b) The constants; everything with x³. (c) A quarter turn with the clock, and four of them make a full turn. (d) Columns (2, −3) and (3, 2); $$\tfrac{1}{13}e^{2x}(2\cos 3x + 3\sin 3x)$$.

</details>

**12.** *The mirrors of a laser show.* A mirror stands along a line through 0 that makes the angle θ with the x axis.

- (a) Where do $$\mathbf e_1$$ and $$\mathbf e_2$$ land? Write the matrix.
- (b) Derive the same matrix in another way. The mirror image of $$\mathbf x$$ lies as far behind the line as $$\mathbf x$$ lies before it. Let P be the projection onto the line. Express the mirror by P.
- (c) A beam runs in the direction (1, 0) and hits the mirror, which stands at 25°. In which direction does it go on? The mirror is turned by 1°. By how much does the beam turn? How far does the spot move on a wall 20 metres away that the beam hits at a right angle?
- (d) A matrix has columns of length 1 at right angles to each other. How do you see at one glance whether it is a turn or a mirror?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\mathbf e_1$$ lies at the angle 0, that is θ below the mirror. Its image is θ above it, at 2θ: (cos 2θ, sin 2θ). $$\mathbf e_2$$ lies at 90°. Its image is at 2θ − 90°, and that is (sin 2θ, −cos 2θ). So

$$\begin{pmatrix} \cos 2\theta & \sin 2\theta \\ \sin 2\theta & -\cos 2\theta \end{pmatrix}$$

(b) From $$\mathbf x$$ to its foot $$P\mathbf x$$ on the line, and then the same way again: $$\mathbf x + 2(P\mathbf x - \mathbf x) = 2P\mathbf x - \mathbf x$$. So the mirror is **2P − I**. With the unit vector (cos θ, sin θ) the projection has the entries cos²θ, cos θ sin θ and sin²θ, and

$$\begin{aligned} 2\cos^2\theta - 1 &= \cos 2\theta \\ 2\cos\theta\sin\theta &= \sin 2\theta \\ 2\sin^2\theta - 1 &= -\cos 2\theta \end{aligned}$$

These are the double angles of lesson 6.8. You have just proved them with a mirror.

(c) The beam leaves in the direction (cos 50°, sin 50°). If the mirror turns by 1°, the beam turns by 2°. On the wall that is 20 · tan 2° = 0.70 metres. A tiny motion of a mirror makes a large motion of the spot. That is how such a show draws pictures, and it is also why the mirrors must not shake.

(d) In a turn the two numbers on the diagonal are equal, and the two others are opposite. In a mirror it is the other way round: the diagonal has opposite numbers, and the two others are equal.

**Check.** Take θ = 45°: cos 90° = 0 and sin 90° = 1. The matrix swaps x and y, as in Problem 2(b) ✓. And twice through the same mirror brings everything back: column 1 becomes cos 2θ · (cos 2θ, sin 2θ) + sin 2θ · (sin 2θ, −cos 2θ) = (1, 0) ✓.

**Answer:** (a) The matrix above. (b) 2P − I. (c) At 50°; by 2°; 0.70 m. (d) Equal numbers on the diagonal mean a turn, opposite ones a mirror. (If both are 0, look at the two others.)

</details>

**13.** *Why railway lines meet in a photo.* A camera sits at 0 and looks along the z axis. It draws the point (x, y, z), with z > 0, at the place (x/z, y/z) of the picture.

- (a) Is this machine linear? Test it with (0, 1.5, 3) and with twice this point.
- (b) A rail starts at (1, −1.2, 1) and runs in the direction (0, 0, 1). Where does it run in the picture? The other rail starts at (−1, −1.2, 1). Where do they meet?
- (c) Show that all lines in space with the same direction $$(d_1, d_2, d_3)$$, $$d_3 > 0$$, run towards the same point of the picture. Where is it?
- (d) In the ceiling of a corridor there are lamps at (0, 1.5, 3), (0, 1.5, 6) and (0, 1.5, 9). Which rule of linear machines do you see broken in the picture?
- (e) The camera now hangs at a height of 1.6, at (0, 1.6, 0). Write a matrix that takes in (x, y, z, 1) and gives out three numbers, so that the picture is again "the first by the third, the second by the third". Where does a sign at (0.5, 2.2, 8) appear?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) (0, 1.5, 3) is drawn at (0, 0.5). Twice the point, (0, 3, 6), is drawn at (0, 0.5) too. A linear machine would have to give (0, 1). So it is not linear. (Every output must be a sum of *fixed* multiples of the inputs. Here x is multiplied by 1/z, and that is not fixed: it depends on another input.) *A lamp that is twice as large and twice as far away looks the same.* That is why nobody can tell from one photo how large a thing is.

(b) The point (1, −1.2, z) is drawn at (1/z, −1.2/z). All these points lie on the straight line "second = −1.2 times first". For large z both numbers go to 0. The other rail is drawn at (−1/z, −1.2/z), and it also runs to (0, 0). There they meet, in the picture. In space they never do.

(c) A point of such a line is $$(p_1 + td_1,\; p_2 + td_2,\; p_3 + td_3)$$. Divide by the third number, and then divide above and below by t:

$$\frac{p_1 + td_1}{p_3 + td_3} = \frac{p_1/t + d_1}{p_3/t + d_3} \to \frac{d_1}{d_3}$$

In the same way the second goes to $$d_2/d_3$$. The start has dropped out. Every direction has its own *vanishing point*, at $$(d_1/d_3, d_2/d_3)$$. Painters in Italy have used it since the fifteenth century.

(d) The lamps are drawn at the heights 0.5, 0.25 and 0.167. The middle lamp hangs exactly half way in space. In the picture the middle of the two outer ones is 0.333, not 0.25. *A linear machine keeps the middle.* This one does not, and so equal distances get smaller and smaller.

(e) First shift the height by −1.6, then hand over all three numbers:

$$\begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 1 & 0 & -1.6 \\ 0 & 0 & 1 & 0 \end{pmatrix}$$

The sign becomes (0.5, 0.6, 8), and it is drawn at (0.0625, 0.075). Most computer games that show a world in space do it like this. *Everything is a matrix except the last step, one division.*

**Check.** For the sign: 0.0625 · 8 = 0.5 ✓ and 0.075 · 8 = 0.6 ✓. In (c) a direction parallel to the picture, with $$d_3 = 0$$, has no vanishing point. Such lines stay parallel ✓.

**Answer:** (a) No, both are drawn at (0, 0.5). (b) On straight lines to (0, 0). (c) At $$(d_1/d_3, d_2/d_3)$$. (d) The middle does not stay the middle. (e) The matrix above; at (0.0625, 0.075).

</details>

## In a paper

Max Jaderberg, Karen Simonyan, Andrew Zisserman and Koray Kavukcuoglu, "Spatial Transformer Networks", Advances in Neural Information Processing Systems 28 (2015).

A program shall read house numbers from photos. The digits stand large or small, in a corner, tilted. A person turns the head and looks more closely. The network of this paper does the same: one part of it looks at the picture and puts out *six numbers*, and another part uses them to cut out a piece, turn it upright and enlarge it. Nobody tells the network which six numbers are right. It learns them because they help it to read.

> A desirable property of a system which is able to reason about images is to disentangle object pose and part deformation from texture and shape.

The six numbers are a matrix with two rows and three columns, a plane machine with a shift, as in Step 6. This is equation (1) of the paper:

$$\begin{pmatrix} x^s \\ y^s \end{pmatrix} = \begin{pmatrix} \theta_{11} & \theta_{12} & \theta_{13} \\ \theta_{21} & \theta_{22} & \theta_{23} \end{pmatrix}\begin{pmatrix} x^t \\ y^t \\ 1 \end{pmatrix}$$

The letters s and t mean *source* and *target*. The source is the photo, and the target is the new, upright picture. Both pictures are measured from −1 to 1, in width and in height, so 0 is the middle.

**Look at the direction.** You would expect a machine that takes a point of the photo and says where it goes. It is the other way round. The machine takes a place of the *new* picture and says where to *fetch* it:

> each output pixel is computed by applying a sampling kernel centered at a particular location in the input feature map

Why? Try the first way with a letter made of points and enlarge it by a quarter. There are more places than points, so some places stay empty. (If you make the letter smaller, you get the opposite trouble: two points arrive at one place.) If each place of the new picture fetches its value, none can stay empty.

{% include figure.html name="mm-holes" caption="A letter turned by 30 degrees and enlarged by a quarter. Pushing each point forward leaves holes. Letting each new place fetch its value leaves none." %}

If the place to fetch from lies between four points of the photo, the network mixes the four, by the distance. (That is the "sampling kernel".) So a small change of the six numbers makes a small change of the picture. Only for this reason can the network learn them, with the derivatives of Stage 9.

**The simplest case** has only three numbers, equation (2) of the paper:

$$\begin{pmatrix} s & 0 & t_x \\ 0 & s & t_y \end{pmatrix}$$

This is a square window. Its middle is at $$(t_x, t_y)$$ and its half width is s. For telling birds apart, the authors used two or four such windows with fixed s = 0.5. One of them learned by itself to look for the head.

**Work it.** (a) A window has s = 0.5 and the middle (0.4, −0.3). Which part of the photo is fetched? For which $$t_x$$ does a window stay inside the photo? (b) The birds are fetched into pictures of 224 × 224 points. How many points wide is the window if the photo has 448 points? If it has 224? What do you conclude? (c) A digit in the photo is tilted by 30° to the left. (Let y go upwards.) The new picture shall show it upright, in the same size. Which matrix must the network put out? Is it a turn to the right? (d) The paper says that the machine can cut out a part "because if the transformation is a contraction (i.e. the determinant of the left 2 × 2 sub-matrix has magnitude less than unity) then the mapped regular grid will lie in a parallelogram of area less than the range" of the photo. The determinant is the area number of lesson 12.3, here $$\theta_{11}\theta_{22} - \theta_{21}\theta_{12}$$. Test the word "contraction" with the columns (2.4, 0) and (0, 0.25) and no shift. (e) Find a condition on the six numbers that really guarantees that nothing is fetched from outside the photo. (f) A photo is 128 points wide and 64 high, and the new picture has the same size. The network puts out the matrix of a turn by 90°. What happens to a round clock face?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) x runs from 0.4 − 0.5 = −0.1 to 0.9, and y from −0.8 to 0.2. The window lies inside. In general $$\lvert t_x\rvert + s \le 1$$, so here $$t_x$$ must lie between −0.5 and 0.5, and the same for $$t_y$$.

(b) The window has half the width of the photo: 224 of 448 points, or 112 of 224. In the first case each new place gets a point of its own. In the second case 112 points are spread over 224 places. The picture gets larger, and it shows nothing new. That is why the authors say that the larger photos are "better suited for sampling small-scale crops". Enlarging does not make information.

(c) Ask where the two arrows are fetched. "Up" in the new picture must be fetched from where the digit has its top in the photo. That is tilted 30° to the left: (−0.5, 0.866). "Right" is fetched from (0.866, 0.5). So

$$\begin{pmatrix} 0.866 & -0.5 & 0 \\ 0.5 & 0.866 & 0 \end{pmatrix}$$

This is a turn to the *left* by 30°, although the digit turns to the *right* on its way into the new picture. The machine goes from the new picture to the photo, so it does the opposite. If you read such numbers in a program and do not know its direction, you will turn everything the wrong way.

(d) The area factor is 2.4 · 0.25 = 0.6, and that is smaller than 1. But the place (1, 0) is fetched from (2.4, 0), far outside. The word does not fit: a contraction brings *all* points closer together, and this machine pulls them apart sideways. A small area says only that the piece is small, not that it lies inside. What the sentence says about the area is right. The "i.e." is not.

(e) Look at one row: $$x^s = \theta_{11}x^t + \theta_{12}y^t + \theta_{13}$$. Both inputs lie between −1 and 1. The largest value comes if each input is 1 or −1 with the matching sign, so at a corner. It is $$\lvert\theta_{11}\rvert + \lvert\theta_{12}\rvert + \theta_{13}$$. The smallest value has minus signs at the first two. So the condition is

$$\lvert\theta_{11}\rvert + \lvert\theta_{12}\rvert + \lvert\theta_{13}\rvert \le 1$$

and the same for the second row. It is enough, and it is also necessary, because each corner is really used. With $$\theta_{12} = 0$$ it is the condition of (a). For the turn in (c) the sum is 1.37. So the corners are fetched from outside the photo.

(f) "1" means 64 points in width, but only 32 points in height. The turn sends (1, 0) to (0, 1). So what is 64 points long in the new picture is fetched from 32 points of the photo, and it gets twice as wide. The other direction goes from 32 to 64 and gets half as high. The clock face becomes an ellipse, 4 times as wide as it is high. *With such coordinates a turn is only a turn if the picture is square.* The digit pictures and the bird windows of the paper are square, so nothing happens there. In your own program it will.

</details>

**A slip of the pen.** Four times the text refers to the machine for the plane as "(10)", for example: "The transform defined in (10) allows cropping, translation, rotation, scale, and skew to be applied to the input feature map, and requires only 6 parameters". But (10) is the machine for *space* in the appendix, with three rows and four columns, and that has 12 numbers. Equation (1) is meant. You can see it without looking anything up: count the numbers of the matrix.

**Four things for a reader.** First, if a paper says "affine", expect a matrix with one extra column. Second, ask for the direction: does the matrix go from the old to the new, or from the new to the old? Third, ask for the units of the axes, before you call something a turn. Fourth, count: rows times columns must give the number of values that the text promises.

## In code

Optional. Nothing later depends on it.

The program turns a letter by 30 degrees and enlarges it by a quarter, in both ways of the paper: it pushes every point forward, and it lets every new place fetch its value. For the fetching it needs the machine that goes back, a turn by −30° that makes everything smaller.

```python
"""Turn a letter: push every point forward, or fetch every point."""
import math

SIZE = 13
F = ["#######", "#######", "##.....", "##.....", "#####..",
     "#####..", "##.....", "##.....", "##.....", "##....."]


def apply(matrix, x):
    """Row reading: one dot product for each output."""
    return [sum(a * t for a, t in zip(row, x)) for row in matrix]


def turn(degrees, stretch=1.0):
    c = stretch * math.cos(math.radians(degrees))
    s = stretch * math.sin(math.radians(degrees))
    return [[c, -s], [s, c]]


def picture():
    """The letter as a set of points, with 0 in the middle, y upwards."""
    return {(i - 3, 5 - j) for j, line in enumerate(F)
            for i, sign in enumerate(line) if sign == "#"}


def push(points, matrix):
    """Send each point to where the matrix takes it, and round."""
    return {tuple(round(t) for t in apply(matrix, p)) for p in points}


def fetch(points, back):
    """For each place of the new picture: where does it come from?"""
    half = SIZE // 2
    grid = [(x, y) for x in range(-half, half + 1)
            for y in range(-half, half + 1)]
    return {q for q in grid
            if tuple(round(t) for t in apply(back, q)) in points}


def show(*pictures):
    half = SIZE // 2
    for y in range(half, -half - 1, -1):
        print("  ".join("".join("#" if (x, y) in p else "."
                                for x in range(-half, half + 1))
                        for p in pictures))


if __name__ == "__main__":
    letter = picture()
    pushed = push(letter, turn(30, 1.25))
    fetched = fetch(letter, turn(-30, 1 / 1.25))
    print("the letter     pushed         fetched")
    show(letter, pushed, fetched)
    print(f"points: {len(letter)}, {len(pushed)}, {len(fetched)};"
          f" expected about {len(letter) * 1.25 ** 2:.0f}")
```

```text
the letter     pushed         fetched
.............  ....#.##.....  ...#####.....
...#######...  ..##.#.......  .#####.......
...#######...  ###.#........  #####........
...##........  .#...........  ###..........
...##........  #.#...#......  ###...##.....
...#####.....  .#.#.#.#.....  .#######.....
...#####.....  ..###.#......  .#######.....
...##........  ..#.##.......  ..####.......
...##........  ...##........  ...##........
...##........  ...#.#.......  ...###.......
...##........  ....#.#......  ....###......
.............  .....#.......  ....###......
.............  .....##......  .....##......
points: 36, 36, 54; expected about 56
```

In the middle picture the letter has become a sieve. It has as many points as before, but they would have to cover an area that is 1.56 times as large. On the right there is no hole. (The 54 points are not exactly 56, because the edge is rounded.)

**Your turn.** Write a function that gets *any* machine for lists of n numbers and finds its matrix as in Step 7. Then let it test with 1,000 random inputs whether this matrix predicts the machine. Try it with the programs of Problem 4, with "add 5" and with "cut off everything above 255". One of the answers will be wrong. Which one, and why?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
import random


def matrix_of(machine, n):
    """Feed it the standard basis. The outputs are the columns."""
    columns = [machine([float(i == j) for i in range(n)])
               for j in range(n)]
    return [list(row) for row in zip(*columns)]


def looks_linear(machine, n, trials=1000):
    """Does the matrix predict the machine for random inputs?"""
    matrix = matrix_of(machine, n)
    for _ in range(trials):
        x = [random.uniform(-10, 10) for _ in range(n)]
        for a, b in zip(machine(x), apply(matrix, x)):
            if abs(a - b) > 1e-6:
                return False
    return True


def running(x):
    return [sum(x[:k + 1]) for k in range(len(x))]


random.seed(4)
machines = {
    "reverse": lambda x: x[::-1],
    "sort": lambda x: sorted(x, reverse=True),
    "running total": running,
    "minus the average": lambda x: [t - sum(x) / len(x) for t in x],
    "divide by the sum": lambda x: [t / sum(x) for t in x],
    "add 5": lambda x: [t + 5 for t in x],
    "cut off at 255": lambda x: [min(t, 255) for t in x],
}
for name, machine in machines.items():
    print(f"{name:20}{looks_linear(machine, 5)}")
```

```text
reverse             True
sort                False
running total       True
minus the average   True
divide by the sum   False
add 5               False
cut off at 255      True
```

"Cut off at 255" is not linear, and the test says that it is. All random inputs lie between −10 and 10, and there nothing is ever cut off. *A test can only find what it touches.* Choose the inputs from −1,000 to 1,000, and the answer becomes False. The same thing happens with real sensors: in the laboratory they are linear, and outside, in the heat, they are not.

</details>
