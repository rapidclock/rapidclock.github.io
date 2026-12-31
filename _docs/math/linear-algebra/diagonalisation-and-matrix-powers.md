---
title: "Diagonalisation and Matrix Powers"
description: "Hired scooters roll down into the lower town, and nobody wants to ride them up again. Where do they stand in a month? You learn to do a machine a thousand times in one line, to say where a chain of steps settles and how fast, and to notice when it never settles or only seems to. With the same tool you solve rules that look two steps back, find the largest eigenvalue by mere repetition, and see through a medicine that leaves the blood quickly but not the body. In the paper a random walk is made as forgetful as possible."
level: Advanced
time: 4 h
math: true
prereqs:
  - /math/linear-algebra/eigenvalues-and-eigenvectors/
  - /math/linear-algebra/change-of-basis/
  - /math/advanced-algebra/recurrences/
next:
  - /math/linear-algebra/orthogonality-and-least-squares/
---

## The problem

A town lies on a slope. A company puts out 800 scooters for hire, and you may leave them wherever you like. Rolling down to the river is fun. Riding up again is work. So the counts of every morning say:

- Of the scooters in the upper town, 30 per cent stand in the lower town the next morning.
- Of the scooters in the lower town, 10 per cent stand in the upper town the next morning.

As a table, with "from" on top and "to" at the side:

$$A = \begin{pmatrix} 0.7 & 0.1 \\ 0.3 & 0.9 \end{pmatrix}$$

On the first day all 800 stand in the upper town.

**How many will be up there in a month? Would another start change that? And how many must a van bring up every night, so that 300 stand there each morning?**

You could multiply by A thirty times. In this lesson you do all thirty steps at once. And you see what the future looks like before you have calculated any of it.

## Building the idea

### Step 1: Day after day

Begin with patience. Write the scooters as (upper town, lower town) and multiply.

| day | all start up | all start down |
| --- | --- | --- |
| 0 | (800, 0) | (0, 800) |
| 1 | (560, 240) | (80, 720) |
| 2 | (416, 384) | (128, 672) |
| 3 | (329.6, 470.4) | (156.8, 643.2) |
| 4 | (277.8, 522.2) | (174.1, 625.9) |
| 5 | (246.7, 553.3) | (184.4, 615.6) |

(No scooter comes in tenths. These numbers are averages. A real morning lies a little beside them.)

Both starts run towards the same place, one from above and one from below. It looks like (200, 600). *Test it:* 0.7 · 200 + 0.1 · 600 = 200 ✓. This distribution reproduces itself.

Now measure the distance to 200 in the left column: 600, 360, 216, 129.6, 77.8. Each is 0.6 times the one before. In the right column the distances are 200, 120, 72, 43.2, and again the factor is 0.6.

{% include figure.html name="dp-days" caption="Scooters in the upper town for three different starts. All three curves run to 200, and each morning only 0.6 of the distance is left." %}

So the whole table with its four numbers seems to do something very simple. *But 0.6 does not stand in it anywhere.* Where does it come from?

### Step 2: One part stays, one part shrinks

You know from lesson 12.11 how to ask a machine for its own directions. The trace is 1.6 and the determinant 0.63 − 0.03 = 0.6. Two numbers with the sum 1.6 and the product 0.6:

$$\lambda = 1 \quad\text{and}\quad \lambda = 0.6$$

*For 1:* the first row of A − I is (−0.3, 0.1), so the arrow is (1, 3). *For 0.6:* the first row is (0.1, 0.1), so the arrow is (1, −1).

There is the 0.6. Now split the start into these two arrows:

$$(800, 0) = 200\cdot(1, 3) + 600\cdot(1, -1)$$

One day leaves the first part as it is and multiplies the second by 0.6. The next day does the same again. After k days:

$$200\cdot(1, 3) + 0.6^k\cdot 600\cdot(1, -1)$$

In the upper town there are therefore

$$200 + 600\cdot 0.6^k$$

scooters. That is the whole future in one line. For k = 5 it gives 200 + 600 · 0.07776 = 246.7 ✓. For k = 30 it gives 200.0001. *In a month 200 scooters stand up there.*

{% include figure.html name="dp-split" caption="The total is always 800, so the state moves on one line. The arrow to (200, 600) stays. The rest, along (1, −1), shrinks to 0.6 of its length every day." %}

Look at what the two arrows *mean*. The first one, (1, 3), is a distribution. All 800 scooters are in it. The second, (1, −1), has the sum 0. It is no distribution at all. It says how many are too many above and therefore missing below. *A different start only changes the second part.* With all scooters at the bottom it is (0, 800) = 200 · (1, 3) − 200 · (1, −1). So the start is forgotten, whatever it was.

**The van.** Each night it brings s scooters up. That adds s · (1, −1), and it touches only the second part. If c is the coefficient of the second arrow, then each day

$$c_{\text{new}} = 0.6\,c + s$$

This is "multiply and add" from lesson 5.6. It comes to rest at c = s/(1 − 0.6) = 2.5s. For 300 scooters in the upper town you need c = 100, so s = 40. *Test it:* 0.7 · 300 + 0.1 · 500 + 40 = 210 + 50 + 40 = 300 ✓.

The van must carry 40 a night, and not 100. Each scooter that it brings up stays for a while, so on average it counts two and a half times.

### Step 3: Into the net, stretch, and back

Now for any machine. Put the eigenvectors side by side as the columns of P, and the eigenvalues, *in the same order*, on the diagonal of D. By lesson 12.10

$$A = PDP^{-1}$$

Read it from right to left: translate into the own net, stretch along each direction, translate back. Do it twice:

$$\begin{aligned} A^2 &= PD\,\underbrace{P^{-1}P}_{I}\,DP^{-1} \\ &= PD^2P^{-1} \end{aligned}$$

In the middle, the way back and the way there cancel. With k factors they cancel k − 1 times:

> **If $$A = PDP^{-1}$$ with a diagonal D, then $$A^k = PD^kP^{-1}$$.**

And $$D^k$$ is easy. You only take the power of each number on the diagonal. Finding P and D is called **diagonalisation**, and a matrix for which it works is **diagonalisable**.

For the scooters:

$$P = \begin{pmatrix} 1 & 1 \\ 3 & -1 \end{pmatrix} \qquad P^{-1} = \tfrac14\begin{pmatrix} 1 & 1 \\ 3 & -1 \end{pmatrix}$$

Write q for $$0.6^k$$. Multiply out:

$$A^k = \tfrac14\begin{pmatrix} 1 + 3q & 1 - q \\ 3 - 3q & 3 + q \end{pmatrix}$$

Test it at both ends. For k = 1, q = 0.6: the first column is (2.8, 1.2)/4 = (0.7, 0.3) ✓. For large k, q disappears:

$$A^k \to \begin{pmatrix} \tfrac14 & \tfrac14 \\[2pt] \tfrac34 & \tfrac34 \end{pmatrix}$$

*Both columns have become equal.* The columns say where a scooter ends up that started in the upper or in the lower town. So this table no longer knows where anything came from.

{% include figure.html name="dp-three" caption="Above: the machine A, step after step. Below: once into the net of the eigenvectors, there k steps at once, and once back." %}

The formula also holds for k = −1 and gives the inverse, if no eigenvalue is 0. With k = ½ it gives a machine that you must use twice to get A (Problem 1).

**When it does not work.** You need n independent eigenvectors, one for each column of P. A machine with n different eigenvalues always has them. The slant of lesson 12.11 has only one direction. Look at its powers:

$$\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}^k = \begin{pmatrix} 1 & k \\ 0 & 1 \end{pmatrix}$$

There is a k that is not in the exponent. Nothing of the kind $$\lambda^k$$ behaves like that. *So a growth in equal steps is the sign of a missing eigenvector.*

### Step 4: Where it settles, how fast, and when not

The scooters are an example of a **Markov chain**. Each scooter is in one of a few states, and where it goes next depends only on where it is now. The table of the chances is the **transition matrix**. Here each *column* has the sum 1, since every scooter must be somewhere the next morning. (Many books and most papers write "from" at the side. Then each *row* has the sum 1. Look before you calculate.) A distribution that reproduces itself is a **steady state**. It is an eigenvector with λ = 1, divided by the sum of its entries.

**Steady does not mean still.** With (200, 600), 0.3 · 200 = 60 scooters go down every night, and 0.1 · 600 = 60 come up. The two streams are equal. For two places this gives you the steady state in one line, without any eigenvector: *the shares are in the ratio 0.1 to 0.3.*

**How fast.** That is decided by the eigenvalue that is the largest *in size* after the 1. (So −0.9 counts more than 0.5.) After k days $$0.6^k$$ of the distance is left. One hundredth is left when $$0.6^k = 0.01$$, so k = ln 0.01 / ln 0.6 = 9.02. After ten days the start is as good as forgotten. With 0.99 in place of 0.6 it would take 459 days.

**Why just 0.6?** Look at the two rows of the table. Wherever a scooter stood, it has *at least* the chance 0.1 to be up tomorrow and *at least* 0.3 to be down. Take this common part out:

- With the chance 0.4 the scooter is placed anew, a quarter of the time up and three quarters of the time down. *Nobody asks where it was.*
- With the chance 0.6 it stays where it is.

Test: up there it stays up with 0.6 + 0.4 · ¼ = 0.7 ✓, and from below it comes up with 0.4 · ¼ = 0.1 ✓. It is the same table. Now you see what the second eigenvalue is: *the share that has not yet been shuffled.* (For two places this is exact, up to the sign. For more places the share that is left over is only an upper limit for the size of the second eigenvalue. The proof below shows why.) After k days a scooter has the chance $$0.6^k$$ of never having been placed anew. All the others have forgotten where they began.

{% include figure.html name="dp-forget" caption="Each column of the table, cut into two. The lower part is the same for both: placed anew, whatever was before. Only the upper part, 0.6, remembers." %}

**When it never settles.** There are two ways.

- *Another eigenvalue of size 1.* If every scooter changes the town every day, the table has the rows (0, 1) and (1, 0) and the eigenvalue −1. From (800, 0) you get (0, 800), then (800, 0), for ever. Such a part flips and does not shrink. (With three towns in a ring, everything goes round in three days. Then the numbers are complex, again of size 1.)
- *The eigenvalue 1 more than once.* If a river without a bridge divides the town, each side settles by itself. There are two eigenvectors for 1, and how many scooters end up on which side depends on the start for all time.

A simple test excludes both. *If some power of the table has no zero in it, then the chain settles, and there is only one place where it can.* The proof stands below.

### Step 5: The largest one wins

Outside such chains, an eigenvalue may also be larger than 1. The rule stays the same: each part is multiplied by its own number. So after many steps one part drowns all the others. It is the one with the largest eigenvalue in size, if the start contains any of it.

This is a method. Take any arrow and repeat the machine. With the rows (3, 1) and (2, 2), and the start (1, 0):

$$\begin{aligned} (1, 0) &\to (3, 2) \to (11, 10) \\ &\to (43, 42) \to (171, 170) \end{aligned}$$

The direction runs to (1, 1). And the growth from step to step, 43/11 = 3.91 and 171/43 = 3.98, runs to 4. Without any equation you have found an eigenvector and its eigenvalue: (3 + 1, 2 + 2) = 4 · (1, 1) ✓. The second eigenvalue is 1, so in each step the error becomes four times smaller. This is called **power iteration**. For tables with a million rows, methods of this kind are often the only way. In general the error shrinks with the ratio of the second largest eigenvalue to the largest. If the two are almost equal in size, it crawls.

**Adding up all powers.** Example 2 of lesson 12.7 had an island whose power plant and water plant feed each other, and there the sum I + A + A² + … gave $$(I - A)^{-1}$$. When may you do this? In the own net the question falls apart into single numbers: 1 + λ + λ² + … That is the geometric series, and it has the value 1/(1 − λ) if λ lies between −1 and 1 (lesson 5.4). For complex λ its size must be below 1. So:

> **I + A + A² + … has a value exactly when every eigenvalue of A is smaller than 1 in size. Then the sum is $$(I - A)^{-1}$$.**

(This is also true for machines without a complete net.) The new plants of the island have the eigenvalues 0.37 and −0.27. Their sum has a value. The old plants had the table with the rows (0.6, 0.9) and (0.8, 0). Trace 0.6, determinant −0.72, so 1.2 and −0.6. *One eigenvalue is above 1. Each round of supplies needs more supplies than the last.* The inverse of I − A exists all the same, and it was full of negative numbers. Now you know why it was worthless.

### Step 6: A rule that looks two steps back

A drummer fills a bar of n beats. A short stroke takes one beat, and there are 2 kinds of it. A long stroke takes two beats, and there are 3 kinds. How many different bars of 16 beats are there?

Look at the last stroke. If it was short, n − 1 beats were filled before it, and there are 2 kinds. If it was long, n − 2 beats were filled, and there are 3 kinds:

$$a_n = 2a_{n-1} + 3a_{n-2}$$

with $$a_0 = 1$$ (the empty bar) and $$a_1 = 2$$. Lesson 5.6 solved such a rule by trying $$x^n$$. Why does that work? A machine sees only one state at a time. So *let the state hold two numbers*, the last one and the one before it:

$$\begin{pmatrix} a_n \\ a_{n-1} \end{pmatrix} = \begin{pmatrix} 2 & 3 \\ 1 & 0 \end{pmatrix}\begin{pmatrix} a_{n-1} \\ a_{n-2} \end{pmatrix}$$

The first row is the rule. The second row only says "the last one becomes the one before it". Trace 2, determinant −3, so the eigenvalues are 3 and −1. The second row also gives the arrows at once: they are (λ, 1), so (3, 1) and (−1, 1). *And there are the powers of lesson 5.6.* An eigenvector (λ, 1) means that each number is λ times the one before.

The start is $$(a_1, a_0)$$ = (2, 1) = ¾ · (3, 1) + ¼ · (−1, 1). So

$$a_n = \tfrac34\cdot 3^n + \tfrac14\cdot(-1)^n$$

*Test:* $$a_2$$ = 6.75 + 0.25 = 7, and the rule says 2 · 2 + 3 · 1 = 7 ✓. For 16 beats you get 32,285,041 bars. The drummer will not get bored.

Each rule that goes back m steps becomes an m by m table in this way. And if two eigenvalues are equal, an arrow is missing, and terms like $$n\lambda^n$$ appear (Problem 4).

Now play with the town yourself. Change how many go down and up, and look for settings where nothing settles.

{% include viz.html type="function-plot" family="settle" caption="The share of the scooters in the upper town, day by day, for two opposite starts. Try to make them agree after a single day. Then try to make them never agree." %}

## Where the formula comes from

**Why $$A = PDP^{-1}$$.** Let P have the columns $$\mathbf v_1, \dots, \mathbf v_n$$. A table times a table works column by column (lesson 12.5). So AP has the columns $$A\mathbf v_1, \dots, A\mathbf v_n$$. And PD has the columns $$\lambda_1\mathbf v_1, \dots, \lambda_n\mathbf v_n$$, because a diagonal matrix on the right stretches the columns. Therefore

$$AP = PD$$

says nothing else than $$A\mathbf v_j = \lambda_j\mathbf v_j$$ for every j. Now multiply by $$P^{-1}$$ from the right. This is possible exactly when the columns are independent. You can also read it backwards: if anybody shows you $$A = PDP^{-1}$$ with a diagonal D, then the columns of P *must* be eigenvectors. *So a matrix is diagonalisable exactly when it has n independent eigenvectors.*

**Why a chain settles.** Let the entries of A be chances, so none is negative and every column has the sum 1. Three facts lead to the goal.

*1. The total stays.* Every column hands on all that it gets. So $$A\mathbf x$$ has the same sum as $$\mathbf x$$. If $$A\mathbf v = \lambda\mathbf v$$ with λ ≠ 1, then the sum s of $$\mathbf v$$ obeys s = λs, and so s = 0. That is why (1, −1) had the sum 0.

*2. There is an eigenvector for 1.* On its side, the table has rows with the sum 1, so there (1, 1, …, 1) is an eigenvector with λ = 1. A table and the same table on its side have the same eigenvalues, because they have the same determinants (lesson 12.8).

*3. Differences shrink.* From each row take the smallest number that stands in it. Let m be the sum of these smallest numbers. (For the scooters 0.1 + 0.3 = 0.4.) Now cut A in two: a table M that has these smallest numbers in *every* column, and the rest A − M. Take an arrow $$\mathbf v$$ with the sum 0. Then $$M\mathbf v = 0$$, because each row of M has equal entries and multiplies the sum. So

$$A\mathbf v = (A - M)\,\mathbf v$$

In A − M there is nothing negative, and every column has the sum 1 − m. So of each entry of $$\mathbf v$$ only the part 1 − m is handed on. Add up the sizes of all entries. (Where plus and minus meet, it can only become less.) *The total size of $$A\mathbf v$$ is at most 1 − m times the total size of $$\mathbf v$$.*

Now put them together, for m > 0. By 2 there is an eigenvector for 1. Its sum cannot be 0, or it would shrink by 3. So divide it by its sum and call it $$\mathbf p$$. Take any start $$\mathbf x$$ with the sum 1. The difference $$\mathbf x - \mathbf p$$ has the sum 0, and it shrinks at least by the factor 1 − m in every step. So $$A^k\mathbf x$$ runs to $$\mathbf p$$, from every start. There can be only one such $$\mathbf p$$, and it has no negative entry, since $$A^k\mathbf x$$ never has one.

If A has zeros, but the power $$A^r$$ has none, use the same proof for $$A^r$$. In between, by the same argument with m = 0, nothing can grow. *And we never needed a complete net.*

**How far is it still?** If the distance shrinks by the factor λ in each step, then after the last change d there still come dλ, dλ², dλ³ and so on. Together:

$$\text{still to come} = d\cdot\frac{\lambda}{1 - \lambda}$$

For λ = 0.6 that is 1.5 times the last change. For λ = 0.99 it is 99 times the last change. *A small last step does not mean that you have arrived.* Example 3 pays for this.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Split the start into arrows that the machine only stretches. Each part then has its own number, and k steps are the k-th power of this number. That is all: $$A^k = PD^kP^{-1}$$ says "into the net, stretch k times, back". The largest number wins in the end. The second largest tells you how long you must wait. In a table of chances the largest is 1. If no other has the size 1, what remains is the steady state.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Seventeen toads and a worried ranger

In an old gravel pit the yellow-bellied toad has died out. In autumn, 17 grown females are set free there. (Only females are counted. We assume that there are enough males.) From other places these numbers are known for the time from one autumn to the next:

- For each grown female there are 2 young females in the next autumn.
- Of the young, 30 per cent survive and are then grown.
- Of the grown ones, 70 per cent survive.

After the first year the ranger counts and is alarmed. Of the 17 grown toads only 12 are left.

**Asked.** Will the toads make it? How many are there after ten years? Is the ranger right to worry?

**Plan.** Write one year as a machine for (young, grown). Find its eigenvalues and split the start.

**Work.** One year:

$$\begin{pmatrix} \text{young} \\ \text{grown} \end{pmatrix}_{\text{next}} = \begin{pmatrix} 0 & 2 \\ 0.3 & 0.7 \end{pmatrix}\begin{pmatrix} \text{young} \\ \text{grown} \end{pmatrix}$$

Trace 0.7, determinant −0.6:

$$\begin{aligned} \lambda^2 - 0.7\lambda - 0.6 &= 0 \\ (\lambda - 1.2)(\lambda + 0.5) &= 0 \end{aligned}$$

*For 1.2:* the second row says 0.3y − 0.5g = 0, so the arrow is (5, 3). *For −0.5:* it says 0.3y + 1.2g = 0, so the arrow is (4, −1).

The start is (0, 17) = 4 · (5, 3) − 5 · (4, −1). So after k years

$$\begin{aligned} \text{young} &= 20\cdot 1.2^k - 20\cdot(-0.5)^k \\ \text{grown} &= 12\cdot 1.2^k + 5\cdot(-0.5)^k \end{aligned}$$

| year | young | grown |
| --- | --- | --- |
| 0 | 0 | 17 |
| 1 | 34 | 11.9 |
| 2 | 23.8 | 18.5 |
| 3 | 37.1 | 20.1 |
| 4 | 40.2 | 25.2 |
| 10 | 123.8 | 74.3 |

{% include figure.html name="dp-toads" caption="Grown toads by year. The dashed curve is the part that grows by a fifth each year. The other part flips from side to side and is hardly there after five years." %}

**Close.** *Check one step:* 0.3 · 34 + 0.7 · 11.9 = 10.2 + 8.33 = 18.53 ✓.

*So the ranger need not worry.* In the long run the number is multiplied by 1.2 each year. It doubles in 3.8 years. The fall in the first year is the second part, the one with −0.5. It is there because the start was unnatural: 17 grown toads and not a single young one. In a steadily growing population there are 5 young for 3 grown. *Whoever judges the project by its first year judges the start, and not the pit.*

*And when should the ranger worry?* Put λ = 1 into the equation, with s in place of 0.3: 1 − 0.7 − 2s = 0, so s = 0.15. If only 15 per cent of the young survive, the number just holds, and with fewer it falls. The project depends on toads as large as a fingernail, and nobody counts them.

*What the model leaves out:* a pit has room for only so many, so the 1.2 cannot last. And 17 is a small number. One dry summer at the beginning can end everything, even though the average is good. Both make the truth worse than the formula.

### Example 2: Your move. A medicine with two homes

A patient gets 700 milligrams of a medicine into a vein. The medicine is in the blood, but it also moves into the tissue and comes back. In one hour

- of what is in the blood, 50 per cent stay there, 30 per cent go into the tissue, and the kidneys remove 20 per cent,
- of what is in the tissue, 60 per cent stay there and 40 per cent go back into the blood.

Only the blood can be measured.

- (a) Write the table for (blood, tissue). What do the sums of its two columns tell you? Find the eigenvalues and the arrows.
- (b) How much is in the blood after k hours?
- (c) After one hour a nurse measures 350 milligrams in the blood. "It halves every hour. After six hours it is as good as gone." How long does it really take, later on, until the amount halves?
- (d) The patient gets 700 milligrams every six hours, for days. How much is in the blood right after a dose, once this has settled? What would the nurse expect?

<details class="check" markdown="1">
<summary>Part (a): the table and its arrows</summary>

$$A = \begin{pmatrix} 0.5 & 0.4 \\ 0.3 & 0.6 \end{pmatrix}$$

The first column has the sum 0.8. The missing 0.2 are what the kidneys remove. The second has the sum 1: nothing leaves the body from the tissue directly.

Trace 1.1, determinant 0.30 − 0.12 = 0.18. So λ = 0.9 and λ = 0.2.

*For 0.9:* the first row is (−0.4, 0.4), so the arrow is (1, 1). *For 0.2:* it is (0.3, 0.4), so the arrow is (4, −3).

*Test:* A(1, 1) = (0.9, 0.9) ✓ and A(4, −3) = (0.8, −0.6) = 0.2 · (4, −3) ✓.

</details>

<details class="check" markdown="1">
<summary>Part (b): the blood after k hours</summary>

(700, 0) = 300 · (1, 1) + 100 · (4, −3). Test: 300 + 400 = 700 and 300 − 300 = 0 ✓. So

$$\text{blood} = 300\cdot 0.9^k + 400\cdot 0.2^k$$

After one hour that is 270 + 80 = 350 ✓. After two hours 243 + 16 = 259, after three 218.7 + 3.2 = 221.9.

</details>

<details class="check" markdown="1">
<summary>Part (c): two speeds</summary>

The part with 0.2 is gone after three hours. *Most of it was not removed from the body. It moved into the tissue.* You can read this from 100 · (4, −3): the blood loses 400 milligrams, the tissue gains 300, and only 100 have left through the kidneys. From then on only the part with 0.9 is left. It halves in ln 0.5 / ln 0.9 = 6.6 hours, and not in one. After six hours there are still 159 milligrams in the blood, and as much again in the tissue. The nurse expects 700/64 = 11.

{% include figure.html name="dp-drug" caption="The amount in the blood on a scale where equal factors are equal steps. First it falls steeply, then along a straight line. Only this line shows how fast the body gets rid of the medicine." %}

</details>

<details class="check" markdown="1">
<summary>Part (d): a dose every six hours</summary>

Call the state right after a dose $$\mathbf x$$. Six hours later it is $$A^6\mathbf x$$, and then a new dose is added. Settled means that the same comes out: $$\mathbf x = A^6\mathbf x + (700, 0)$$. In the own net each direction goes its own way. If p and q are the two coefficients:

$$\begin{aligned} p &= 0.9^6 p + 300 \\ q &= 0.2^6 q + 100 \end{aligned}$$

With $$0.9^6 = 0.5314$$ this gives p = 300/0.4686 = 640.2, and q is 100.0. In the blood there are p + 4q = 640 + 400 = 1,040 milligrams right after a dose, and p = 640.2 · 0.5314 = 340 just before it.

The nurse calculates with 1/64 left over from each dose and expects 700/(1 − 1/64) = 711. *The truth is 46 per cent higher.* If the medicine becomes dangerous at 900, this mistake makes the patient ill, and only after several doses.

What you have done is the sum of Step 5: $$I + A^6 + A^{12} + \dots$$, applied to one dose. It has a value because 0.9 and 0.2 are below 1.

</details>

### Example 3: Off the usual path. Four tanks that seemed to be mixed

In a cellar four equal wine tanks stand in a row, joined by pipes. By mistake somebody has put all the sulphite, 1,000 grams for the whole wine, into tank 1. A pump is to even it out. In one hour tank 1 and tank 2 exchange 40 per cent of their wine, and so do tanks 3 and 4. The valve between 2 and 3 is stuck. Only 9 per cent get through there.

$$T = \begin{pmatrix} 0.6 & 0.4 & 0 & 0 \\ 0.4 & 0.51 & 0.09 & 0 \\ 0 & 0.09 & 0.51 & 0.4 \\ 0 & 0 & 0.4 & 0.6 \end{pmatrix}$$

**The wrong turn.** The cellar hand measures at tank 1, which stands next to the door. The readings are 1,000, 600, 520, 490, 469, 451 and so on. After nine hours it is 394, after ten hours 382. "Only 3 per cent less than an hour ago. It has settled. I can switch off the pump."

At this moment the tanks hold 382, 356, 144 and 118 grams. Tank 1 has more than three times as much as tank 4.

**What went wrong.** "It changes only a little" was taken for "it has arrived". Look for the eigenvalues. The row of tanks is the same from both ends, so look for arrows with the shape (u, v, v, u) and (u, v, −v, −u). For the second kind, the row of tank 2 gives 0.4u + 0.51v − 0.09v. So only a small table is left:

$$\begin{pmatrix} 0.6 & 0.4 \\ 0.4 & 0.42 \end{pmatrix}$$

Trace 1.02, determinant 0.092: the eigenvalues are 0.92 and 0.1. The first kind gives 1 and 0.2 in the same way. *So there are two quick parts, 0.1 and 0.2, and a slow one, 0.92.* The quick ones mix tank 1 with tank 2 and tank 3 with tank 4. After three hours they are done, and the readings become calm. But now the slow part begins, the one through the stuck valve. It loses only 8 per cent of its size in an hour.

{% include figure.html name="dp-tanks" caption="The four tanks, hour by hour. The two pairs are quickly at one with themselves. The pairs come together only slowly. The vertical line is the moment when the pump was to be switched off. (Tank 1 begins at 1,000, above the picture.)" %}

**How to notice.** Three ways, each of them cheap.

- *Compare the last two changes.* From 406.47 to 393.95 to 382.44 the changes are 12.52 and 11.51. Their ratio is 0.92, and this is the eigenvalue. So there are still 11.51 · 0.92/0.08 = 132 grams to come. The end is near 250, and not near 382.
- *Ask what must come out.* The table is symmetric, so its rows have the sum 1 as well, and the steady state is "equal in all tanks": 250. Besides, four tanks with 382 grams each would hold more than was put in.
- *Measure at the far end,* and not where it is convenient.

**The right way.** First say what "mixed" means: no tank is more than 10 per cent away from 250, so at most 25 grams. The slow arrow is (5, 4, −4, −5), from −0.32u + 0.4v = 0. The table is symmetric, so all arrows stand at right angles, and the coefficient is a shadow (lesson 12.2): 1,000 · 5 / (25 + 16 + 16 + 25) = 61.0. In tank 1 the slow part is therefore 305 · 0.92ᵏ:

$$\begin{aligned} 305\cdot 0.92^k &\le 25 \\ k &\ge \frac{\ln(305/25)}{-\ln 0.92} = 30.0 \end{aligned}$$

Thirty hours, and not ten. And if somebody first repairs the valve, so that 40 per cent get through there too, the slow number becomes 0.766, and it takes eleven hours. *A stronger pump at the first pipe would help almost nothing. The narrowest place decides.*

The same happens in programs. "Stop when the result changes by less than 0.001" is a popular rule. With λ = 0.999 the error can still be 1 at that moment.

## What people get wrong

**Taking powers entry by entry.** $$A^2$$ does not contain the squares of the entries. For a diagonal matrix this is right. For others it is in general wrong. *How to notice:* for a table of chances the columns must keep the sum 1. The squares of 0.7 and 0.3 have the sum 0.58.

**Swapping P and its inverse.** $$P^{-1}DP$$ is a different machine. *How to notice:* test the formula with k = 1 before you use it with k = 30. It must give A.

**Putting eigenvalues and arrows in a different order.** Column 1 of P belongs to the first number of D. *How to notice:* again k = 1.

**Mixing up rows and columns in a table of chances.** If the rows have the sum 1, the steady state is not among the eigenvectors that you find in the usual way. You must turn the table on its side first. *How to notice:* your "steady state" is (1, 1, 1). For such a table this arrow always comes out, whatever the chances are. (It is also the steady state only if the columns have the sum 1 as well. In a symmetric table they always do.)

**Thinking that λ = 1 means "it settles".** Every table of chances has the eigenvalue 1. The question is what the *others* do. *How to notice:* ask for the second largest in size, and do not forget the negative ones.

**Forgetting to scale.** (1, 3) is an eigenvector and not yet a distribution. *How to notice:* the entries must have the sum 1, or the sum of all the scooters.

**Reading the largest eigenvalue as the next step.** It tells you about the long run. In the first years of the toads and in the first hours of the medicine the smaller ones had the say. *How to notice:* write down all coefficients, and not only the first.

**Trusting the table more than the world.** The whole calculation says: the chances are the same every day, and only the present place counts. On a rainy Sunday nobody rides. A scooter with an empty battery stays where it is, however often you multiply. *How to notice:* count again after a week, and compare with $$A^7$$ and not with A.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Let A have the rows (5, −3) and (2, 0).

- (a) Find P, D and $$P^{-1}$$.
- (b) Calculate $$A^5$$ without multiplying A by itself.
- (c) Put k = −1 into your formula. Compare with the short rule for the inverse.
- (d) Now let C have the rows (19, −15) and (10, −6). Find a matrix B with $$B^2 = C$$. Can you find a second one that is not just −B?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Trace 5, determinant 6: λ = 3 and λ = 2. For 3 the first row is (2, −3), so (3, 2). For 2 it is (3, −3), so (1, 1).

$$P = \begin{pmatrix} 3 & 1 \\ 2 & 1 \end{pmatrix} \quad P^{-1} = \begin{pmatrix} 1 & -1 \\ -2 & 3 \end{pmatrix}$$

(b) With u for $$3^k$$ and w for $$2^k$$:

$$A^k = \begin{pmatrix} 3u - 2w & -3u + 3w \\ 2u - 2w & -2u + 3w \end{pmatrix}$$

For k = 5, u = 243 and w = 32:

$$A^5 = \begin{pmatrix} 665 & -633 \\ 422 & -390 \end{pmatrix}$$

(c) u = 1/3 and w = 1/2 give the rows (0, 1/2) and (−1/3, 5/6). The short rule: swap, change signs, divide by 6. That gives the rows (0, 3)/6 and (−2, 5)/6. The same ✓.

(d) Trace 13, determinant 36, so 9 and 4. The arrows are (3, 2) and (1, 1) again. *So take the roots of the eigenvalues,* 3 and 2, in the same net. This is A itself, so B = A. If you take 3 and −2 instead, you get a second one:

$$\begin{pmatrix} 13 & -15 \\ 10 & -12 \end{pmatrix}$$

With both signs free there are four roots.

**Check.** (b) The trace of $$A^5$$ must be 243 + 32 = 275, and 665 − 390 = 275 ✓. (d) First row of the second root times itself: 169 − 150 = 19 and −195 + 180 = −15 ✓.

**Answer:** (a) As above. (b) Rows (665, −633), (422, −390). (c) Rows (0, 1/2), (−1/3, 5/6). (d) A itself, and the matrix with the rows (13, −15), (10, −12).

</details>

**2.** Six machines are repeated again and again. Only their eigenvalues are known. What becomes of an arrow that you pick at random? Say also how fast.

- (a) 1 and 0.3
- (b) 0.9 and −0.95
- (c) 1.02 and 0.5
- (d) 1 and −1
- (e) 0.6 + 0.8i and 0.6 − 0.8i
- (f) only 1, and only one direction belongs to it

<details class="check" markdown="1">
<summary>Solution</summary>

(a) It settles at a multiple of the first arrow. In each step only 0.3 of the distance is left. After four steps that is less than 1 per cent.

(b) It goes to 0, flipping from side to side. The larger one *in size* is −0.95, so this one rules at the end. It halves in ln 0.5 / ln 0.95 = 13.5 steps.

(c) It grows by 2 per cent in each step, in the direction of the first arrow. It doubles in 35 steps. The other part is soon gone.

(d) It jumps to and fro between two places for ever. After two steps everything is as it was.

(e) The size is √(0.36 + 0.64) = 1. So it neither grows nor shrinks. In a suitable net it turns by 53.1 degrees in each step, on and on.

(f) This is the slant. The tip of the arrow moves on by the *same* step each time, along the only direction. So in the long run the arrow grows evenly, and not by a factor.

**Check.** (a) $$0.3^4 = 0.0081$$ ✓. (c) $$1.02^{35} = 2.0$$ ✓.

**Answer:** (a) Settles quickly. (b) Dies out while flipping, half-life 13.5 steps. (c) Grows, doubles in 35 steps. (d) Period 2. (e) Turns for ever. (f) Grows evenly.

</details>

**3.** Find the steady state.

- (a) Two places. With the chance a you leave the first one, with the chance b you leave the second. (Neither is 0.) What is the second eigenvalue?
- (b) Three places, with the columns (0.8, 0.1, 0.1), (0.2, 0.7, 0.1), (0.1, 0.3, 0.6).
- (c) Someone says for (b): "It is a third each, since every column has the sum 1." How do you see in one line that this is wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The streams must be equal: a · first = b · second. So the shares are in the ratio b to a, that is b/(a + b) and a/(a + b). The trace is 2 − a − b, and one eigenvalue is 1. So the other is 1 − a − b.

(b) Solve (A − I)x = 0. The first row: −0.2x + 0.2y + 0.1z = 0, so z = 2x − 2y. The second: 0.1x − 0.3y + 0.3z = 0. Put z in: 0.7x = 0.9y. Take x = 9, y = 7, then z = 4. The sum is 20, so the shares are 0.45, 0.35 and 0.20.

(c) Send (1, 1, 1) through: the first row gives 0.8 + 0.2 + 0.1 = 1.1, and not 1. "All equal" is steady exactly when the *rows* have the sum 1.

**Check.** (b) The third row, which was not used: 0.1 · 9 + 0.1 · 7 + 0.6 · 4 = 0.9 + 0.7 + 2.4 = 4 ✓.

**Answer:** (a) b/(a + b) and a/(a + b); 1 − a − b. (b) 45, 35 and 20 per cent. (c) The first row has the sum 1.1.

</details>

**4.** Find a formula for the n-th number.

- (a) $$x_{n+1} = x_n + 6x_{n-1}$$ with $$x_0 = 0$$ and $$x_1 = 5$$
- (b) $$x_{n+1} = 4x_n - 4x_{n-1}$$ with $$x_0 = 1$$ and $$x_1 = 6$$
- (c) $$x_{n+1} = x_n - x_{n-1}$$ with $$x_0 = 0$$ and $$x_1 = 1$$. What is $$x_{100}$$?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The table has the rows (1, 6) and (1, 0). Trace 1, determinant −6: 3 and −2. So $$x_n = c\cdot 3^n + e\cdot(-2)^n$$. From c + e = 0 and 3c − 2e = 5 comes c = 1 and e = −1.

(b) Trace 4, determinant 4: only 2, twice. The arrow is (2, 1), and there is no second one. *So $$2^n$$ alone is not enough. A factor that grows evenly is missing:* $$x_n = (c + en)\,2^n$$. From c = 1 and 2(1 + e) = 6 comes e = 2.

(c) Trace 1, determinant 1: $$\lambda = \tfrac12 \pm \tfrac{\sqrt3}{2}i$$. The size is 1 and the angle 60 degrees. So the machine turns, and after six steps everything is back. The numbers are 0, 1, 1, 0, −1, −1, and then 0, 1 again. 100 = 6 · 16 + 4, so $$x_{100} = x_4 = -1$$.

**Check.** (a) $$x_2$$ = 9 − 4 = 5, and the rule gives 5 + 0 = 5 ✓. (b) $$x_2$$ = 5 · 4 = 20, and the rule gives 24 − 4 = 20 ✓. $$x_3$$ = 7 · 8 = 56, and 80 − 24 = 56 ✓.

**Answer:** (a) $$3^n - (-2)^n$$. (b) $$(1 + 2n)\,2^n$$. (c) Period 6, $$x_{100} = -1$$.

</details>

**5.** True or false? Give a reason or an example against it.

- (a) If A is diagonalisable, then so is A².
- (b) If A² is diagonalisable, then so is A.
- (c) Two matrices with the same eigenvalues are similar.
- (d) If $$A^k$$ runs to 0, then every eigenvalue is smaller than 1 in size.
- (e) If every eigenvalue is smaller than 1 in size, then each step makes every arrow shorter.
- (f) If all powers of a table of chances contain a zero, then the chain does not settle.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) True. $$A^2 = PD^2P^{-1}$$, with the same P.

(b) False. Take the rows (0, 1) and (0, 0). Its square is the zero matrix, which is diagonal. But A itself has only the eigenvalue 0 and only one direction for it.

(c) False. I and the slant both have only the eigenvalue 1. But I is similar only to itself, since $$PIP^{-1} = I$$.

(d) True. For an eigenvector, $$A^k\mathbf v = \lambda^k\mathbf v$$ must go to 0, and so must $$\lambda^k$$.

(e) False. Example 3 of lesson 12.11: with 0.8 and 0.5, 10 cases became 55. Only at the end does everything shrink.

(f) False. Take two places, and from the second you go to the first with the chance ½, but never back. The columns are (1, 0) and (½, ½). The zero stays in every power. Yet everybody ends up in the first place. *The test with the zeros is a promise when it works. When it does not work, it says nothing.*

**Check.** (f) The eigenvalues are 1 and ½, so the second part dies out ✓.

**Answer:** (a) True. (b) False. (c) False. (d) True. (e) False. (f) False.

</details>

### In the wild

**6.** A drone sends one picture per second to a rescue team. The radio link has good and bad seconds. In good seconds every picture arrives. In bad ones half of the pictures are lost. After a good second the next one is bad with the chance 0.01. After a bad second the next one is good with the chance 0.09.

- (a) Which share of all pictures is lost in the long run?
- (b) Somebody calculates with this share as if each picture were lost independently of the others. How likely are two losses in a row by this calculation, and how likely really?
- (c) A picture was lost. If the drone sends it again in the next second, how likely is it lost once more? And if it waits ten seconds?
- (d) How long must it wait until the chance of a loss is at most 7.5 per cent?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) By Problem 3 the share of bad seconds is 0.01/0.10 = 0.1. Half of their pictures are lost: 5 per cent. The second eigenvalue is 1 − 0.10 = 0.9.

(b) Independent: 0.05 · 0.05 = 0.0025. Really: the first second is bad (0.1), its picture is lost (0.5), the next second is bad again (0.91), and its picture is lost too (0.5). Together 0.0228. *That is nine times as much.* Losses come in clusters.

(c) If a picture was lost, this second was bad for sure. The chance that it is still bad k seconds later is

$$0.1 + 0.9\cdot 0.9^k$$

(the steady state plus what is left of the difference). For k = 1 that is 0.91, so 45.5 per cent for a new loss. For k = 10 it is 0.414, so 20.7 per cent.

(d) At most 7.5 per cent loss means at most 0.15 for a bad second. So $$0.9\cdot 0.9^k \le 0.05$$, and k ≥ ln 18 / (−ln 0.9) = 27.4. After 28 seconds.

*So sending the same picture twice in a row helps little. Sending the second copy half a minute later helps a lot.* Radio and mobile phones do exactly this: they scatter the pieces of a message over time, so that one bad moment does not hit all copies.

**Check.** (c) k = 0 gives 1, as it must. For large k it gives 0.1 ✓.

**Answer:** (a) 5 per cent. (b) 0.25 per cent against 2.3 per cent. (c) 45.5 and 20.7 per cent. (d) 28 seconds.

</details>

**7.** A county has 1,300 kilometres of road, each good, worn or bad. Every year 20 per cent of the good road becomes worn. Two plans are on the table.

*Plan A:* do nothing until a road is bad. Of the worn road, 30 per cent becomes bad each year. Of the bad road, 60 per cent is rebuilt each year, for 200,000 dollars per kilometre, and is then good.

*Plan B:* in addition, 40 per cent of the worn road gets a thin new surface each year, for 50,000 dollars per kilometre, and is then good. Only 20 per cent of the worn road becomes bad. Bad road is rebuilt as in plan A.

- (a) How are the roads distributed in the long run under each plan? Use the streams.
- (b) What does each plan cost per year in the long run?
- (c) The county has lived with plan A for a long time and changes to plan B. What does the first year cost?
- (d) For plan B the size of the other two eigenvalues is √0.12. How long until less than 5 per cent of the change is still to come?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *Plan A:* everything goes round in one circle, so the three streams are equal: 0.2G = 0.3W = 0.6B. So G : W : B = 3 : 2 : 1, that is 650, 433 and 217 kilometres.

*Plan B:* worn road leaves with 0.4 + 0.2, so 0.2G = 0.6W. Bad road: 0.2W = 0.6B. So G : W : B = 9 : 3 : 1, that is 900, 300 and 100 kilometres.

(b) *Plan A:* 216.7 · 0.6 = 130 kilometres rebuilt, 26 million dollars. *Plan B:* 300 · 0.4 = 120 kilometres for 6 million and 100 · 0.6 = 60 kilometres for 12 million, together 18 million. Better roads for less money.

(c) At the change, 433 kilometres are worn and 217 are bad. 433.3 · 0.4 · 50,000 = 8.7 million, and in addition the 26 million as before. *The first year costs 34.7 million, a third more than the plan that was given up.* The next year costs 26.9 million, and only then does plan B become cheaper.

(d) √0.12 = 0.346. After two years 0.346² = 0.12 of the difference is left, after three years 0.346³ = 0.04. So the change is over after about three years. *Whoever judges after one year goes back to plan A.*

**Check.** (a) Plan B, the stream into "good": 0.4 · 300 + 0.6 · 100 = 180, and out of it: 0.2 · 900 = 180 ✓.

**Answer:** (a) A: 650, 433, 217 km. B: 900, 300, 100 km. (b) 26 and 18 million dollars. (c) 34.7 million. (d) About three years.

</details>

**8.** In table tennis the score is 10 to 10. Now whoever is two points ahead wins. You win each point with the chance 0.6, whatever happened before.

- (a) As long as the game goes on, there are three states: level, you ahead, you behind. Write the table Q of the chances between them. Two of its columns do not have the sum 1. What does the missing part mean?
- (b) Find the eigenvalues of Q. Why does the game end with certainty?
- (c) The sum I + Q + Q² + … counts something. What? Find its first column.
- (d) How many points are played on average? With which chance do you win?
- (e) How likely is it that more than 20 further points are needed?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) From "level" you get ahead with 0.6 and behind with 0.4. From "ahead" the score is level again with 0.4, otherwise you have won. From "behind" it is level with 0.6, otherwise you have lost.

$$Q = \begin{pmatrix} 0 & 0.4 & 0.6 \\ 0.6 & 0 & 0 \\ 0.4 & 0 & 0 \end{pmatrix}$$

What is missing in a column is the chance that the game is over after this point: 0.4 for losing from "behind", 0.6 for winning from "ahead".

(b) For an eigenvector (u, v, w): λv = 0.6u and λw = 0.4u, and λu = 0.4v + 0.6w. Multiply the last by λ: λ²u = 0.24u + 0.24u. So λ = ±√0.48 = ±0.693, and the third is 0, because the trace is 0. All are smaller than 1 in size. So $$Q^k$$ runs to 0: the chance that the game still goes on dies out.

(c) Entry (i, j) of $$Q^k$$ is the chance to be in state i after k points, if you began in j. The sum over all k is the *average number of visits* to state i. For the first column solve (I − Q)x = (1, 0, 0): ahead = 0.6 · level, behind = 0.4 · level, and level = 1 + 0.4 · ahead + 0.6 · behind = 1 + 0.48 · level. So level = 1/0.52 = 1.923, ahead = 1.154, behind = 0.769.

(d) At each visit one point is played. So 1.923 + 1.154 + 0.769 = 3.85 points on average. You win from "ahead" with 0.6: 1.154 · 0.6 = 0.69.

(e) Level again after two points has the chance 0.48. Ten times in a row: $$0.48^{10} = 0.00065$$, once in 1,540 games.

**Check.** The chance of losing is 0.769 · 0.4 = 0.31, and 0.69 + 0.31 = 1 ✓.

**Answer:** (a) As above; the missing part ends the game. (b) 0.693, −0.693 and 0. (c) Average numbers of visits: 1.92, 1.15, 0.77. (d) 3.85 points, 69 per cent. (e) 0.065 per cent.

</details>

**9.** Back to the T-shirt of lesson 12.11. One wash has the rows (0.88, 0.16) and (0.06, 0.92), with the arrows (4, 3) for 1 and (2, −1) for 0.8. Assume that every wash does the same.

- (a) The seam runs along (0, 1). In which direction does it run after k washes?
- (b) By how many degrees is it turned after 1, 5 and 10 washes? Where does it end?
- (c) After how many washes is it less than 5 degrees away from this end?
- (d) The hem runs along (1, 0), at right angles to the seam. What happens to it? What is the angle between seam and hem after 10 washes?
- (e) With power iteration you want to find *both* eigenvectors, so you start with two different arrows. What does (d) tell you about this plan?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) (0, 1) = 0.2 · (4, 3) − 0.4 · (2, −1). So after k washes, with q for $$0.8^k$$, it is (0.8 − 0.8q, 0.6 + 0.4q).

(b) The angle from the vertical has the tangent (0.8 − 0.8q)/(0.6 + 0.4q). For k = 1: 0.16/0.92, so 9.9 degrees, as in lesson 12.11. For k = 5, q = 0.328: 36.3 degrees. For k = 10: 48.0 degrees. In the end the tangent is 0.8/0.6 and the angle 53.1 degrees. That is the direction (4, 3).

(c) It must be more than 48.1 degrees. After 10 washes it is 48.0, after 11 it is 49.1. So after 11.

(d) (1, 0) = 0.1 · (4, 3) + 0.3 · (2, −1). *It too runs to (4, 3).* After 10 washes the hem has turned up by 30.0 degrees and the seam has come down to 42.0. Between them there are only 12.0 degrees left of the 90.

(e) It fails. *Every* start that contains anything of the strongest arrow runs to it. Only a start exactly along (2, −1) would not, and to choose it you would have to know the answer. If you want the second one, you must take away the part along the first arrow after each step. With arrows at right angles that is a shadow (lesson 12.2), and lesson 12.13 makes a method of it.

**Check.** (d) The area between them must shrink with the determinant 0.8 per wash: $$0.8^{10} = 0.107$$. The two arrows are 0.536 and 0.961 long, and 0.536 · 0.961 · sin 12.0° = 0.107 ✓.

**Answer:** (a) (0.8 − 0.8q, 0.6 + 0.4q). (b) 9.9, 36.3 and 48.0 degrees; 53.1. (c) 11. (d) It runs to the same line; 12.0 degrees. (e) Both starts give the same arrow.

</details>

**10.** In a laser, light runs to and fro between two curved mirrors. It runs through the glowing gas hundreds of times before it leaves. So the question is whether a ray that lies a little beside the middle stays inside.

Describe a ray by its height h above the middle (in millimetres) and its slope s (in millimetres per metre). Both mirrors bend a ray like a lens: at the height h the slope becomes smaller by 2h/R. The mirrors are L metres apart, and R is the radius of their curve.

- (a) Write one pass as a matrix M: first the way L, then the mirror. Show that its determinant is 1.
- (b) Let R = 1 and L = 0.5. Find the eigenvalues. After how many passes is every ray back where it was?
- (c) Let R = 1 and L = 2.5. A ray starts at the height 0.1 mm with the slope 0. Find the eigenvalues, and estimate the growth in 10 passes.
- (d) For which distances L does the light stay inside?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) After the way the height is h + Ls and the slope still s. Then the mirror takes 2(h + Ls)/R from the slope:

$$M = \begin{pmatrix} 1 & L \\ -\tfrac{2}{R} & 1 - \tfrac{2L}{R} \end{pmatrix}$$

Determinant: 1 − 2L/R + 2L/R = 1.

(b) M has the rows (1, 0.5) and (−2, 0). Trace 1, determinant 1: $$\lambda = \tfrac12 \pm \tfrac{\sqrt3}{2}i$$. This is a turn by 60 degrees (as in Problem 4). After six passes $$\lambda^6 = 1$$, so $$M^6 = I$$. Every ray repeats itself.

(c) Rows (1, 2.5) and (−2, −4). Trace −3, determinant 1: λ = (−3 ± √5)/2, that is −2.618 and −0.382. The larger one in size rules: $$2.618^{10}$$ is about 15,000. The start 0.1 is not an eigenvector, but it contains a part of the strong one. Multiplied out step by step, the height is −0.4 mm after two passes, −2.9 after four, and −935 mm after ten. *The ray has left the laser long before.*

{% include figure.html name="dp-laser" caption="Two mirrors with the same curve and different distances. On the left the ray stays near the middle for ever. On the right it is thrown further out at each mirror." %}

(d) The product of the eigenvalues is 1. If the trace lies between −2 and 2, the eigenvalues are complex, and both have the size 1: the ray only turns. If the trace is larger than 2 in size, both are real, and one of them is larger than 1 in size: the ray runs away. The trace is 2 − 2L/R. It is always below 2, and it is above −2 as long as L < 2R. *So the mirrors may be at most two radii apart.* At exactly 2R the eigenvalue is −1 twice with only one arrow. Then the ray still runs away, but in equal steps.

**Check.** (b) $$M^2$$ has the rows (0, 0.5) and (−2, −1). $$M^3 = M^2M$$ has the rows (−1, 0) and (0, −1), so it is −I, and $$M^6 = I$$ ✓.

**Answer:** (a) As above. (b) $$\tfrac12 \pm \tfrac{\sqrt3}{2}i$$; six passes. (c) −2.618 and −0.382; about 15,000 times as far, up to a fixed factor. (d) For 0 < L < 2R.

</details>

### Stretch

**11.** *Reading a machine from its numbers.* Let A be a 2 by 2 matrix with the trace t and the determinant d.

- (a) Show by multiplying out that $$A^2 = tA - dI$$.
- (b) Follow any number $$x_k$$ that such a machine shows from step to step, for example the first entry of the state. Show that $$x_{k+2} = t\,x_{k+1} - d\,x_k$$. Test it with the scooters.
- (c) A doctor has only the blood values 700, 350, 259 and 221.9, hour by hour. Nothing is known about the table. Find both eigenvalues.
- (d) Another doctor begins only after five hours and reads 177.3, 159.5, 143.5 and 129.1. What comes out? The true values are 177.28, 159.46, 143.49 and 129.14. What has gone wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) With the entries a, b in the first row and c, e in the second, t = a + e and d = ae − bc.

$$A^2 = \begin{pmatrix} a^2 + bc & b(a + e) \\ c(a + e) & bc + e^2 \end{pmatrix}$$

And tA has the entries a² + ae, b(a + e), c(a + e) and ae + e². On the diagonal it is too large by ae − bc = d, and elsewhere it agrees. So $$A^2 = tA - dI$$.

(b) Apply this to the state after k steps: $$A^2\mathbf x_k = tA\mathbf x_k - d\,\mathbf x_k$$. That is $$\mathbf x_{k+2} = t\,\mathbf x_{k+1} - d\,\mathbf x_k$$, and it holds for each entry. *So each machine with two states obeys a rule that looks two steps back.* It is Step 6 the other way round. For the scooters t = 1.6 and d = 0.6: 1.6 · 560 − 0.6 · 800 = 896 − 480 = 416 ✓.

(c) Two equations: 259 = 350t − 700d and 221.9 = 259t − 350d. Take the second twice and subtract the first: 184.8 = 168t, so t = 1.1. Then d = (385 − 259)/700 = 0.18. The solutions of λ² − 1.1λ + 0.18 = 0 are 0.9 and 0.2. *The kidneys and the tissue, from four drops of blood.*

(d) 143.5 = 159.5t − 177.3d and 129.1 = 143.5t − 159.5d. This gives t = 0.51 and d = −0.35, so 0.90 and −0.39. The large number is right, the small one is nonsense. After five hours only $$0.2^5 = 0.0003$$ of the quick part is left. That is less than the rounding. *What has died out cannot be measured any more.* In the language of lesson 12.6 the two equations are nearly the same, and the determinant is only 2.3, a difference of two products of about 25,440.

**Check.** (c) 0.9 + 0.2 = 1.1 and 0.9 · 0.2 = 0.18 ✓.

**Answer:** (a) and (b) as shown. (c) 0.9 and 0.2. (d) 0.90 and −0.39. The quick part was already gone, so the second number is invented by the rounding.

</details>

**12.** A frog sits on one of n lily pads that lie in a ring. At each step it jumps to the left or to the right neighbour, each with the chance ½.

- (a) Let n = 4. Follow the chances from a fixed start for some steps. Do they settle?
- (b) Let $$w = \cos\tfrac{360^\circ}{n} + i\sin\tfrac{360^\circ}{n}$$ and j a whole number. Show that the list with the entry $$w^{jm}$$ at pad m is an eigenvector. Which eigenvalue does it have?
- (c) For which n does the chain settle?
- (d) The frog becomes lazy. With the chance ½ it stays where it is, otherwise it jumps as before. What are the eigenvalues now?
- (e) How many steps does the lazy frog need on 12 pads until the slowest part has fallen to one hundredth? And on 24 pads?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) From (1, 0, 0, 0) you get (0, ½, 0, ½), then (½, 0, ½, 0), then (0, ½, 0, ½) again. It never settles. After an even number of jumps the frog is always on a pad of the same kind as the start.

(b) The new entry at pad m is the average of the two neighbours:

$$\tfrac12\bigl(w^{j(m-1)} + w^{j(m+1)}\bigr) = \tfrac12\bigl(w^{-j} + w^{j}\bigr)\,w^{jm}$$

*The bracket does not depend on m.* And ½(w⁻ʲ + wʲ) is the cosine of the angle j · 360°/n (lesson 7.7). So the eigenvalues are cos(j · 360°/n) for j = 0, 1, …, n − 1. The list closes round the ring without a jump, since $$w^n = 1$$. And there are no other eigenvalues, because the n lists are a complete net. Multiply the list for j, entry by entry, by the list for −l, and add up round the ring. You get the sum of all $$w^{(j-l)m}$$. For j ≠ l these are roots of 1, spread evenly over the circle, and their sum is 0 (lesson 7.6). For j = l the sum is n. So if a mixture of the lists is 0, this test picks out one amount after the other, and each is 0.

{% include figure.html name="dp-ring" caption="The eigenvalues for the frog on 12 pads. Put 12 points evenly on a circle. Their shadows on the horizontal axis are the numbers. On the left −1 is among them: this frog never settles. For the lazy frog on the right the circle is half as large, and all shadows lie between 0 and 1." %}

(c) For n = 4 the numbers are 1, 0, −1, 0. The −1 appears whenever n is even, with j = n/2. For odd n no point lies at 180°, so only the 1 has the size 1, and the chain settles.

(d) ½I + ½A has the same arrows and the eigenvalues ½ + ½ cos(j · 360°/n). None of them is negative any more, so the lazy frog settles on every ring. *Being lazy costs time and saves the result.*

(e) The slowest part has j = 1. For n = 12: ½ + ½ cos 30° = 0.933, and ln 0.01 / ln 0.933 = 66.4, so 67 steps. For n = 24: ½ + ½ cos 15° = 0.98296, and ln 0.01 / ln 0.98296 = 268. *Twice as many pads, four times as many steps.* For small angles ½ + ½ cos θ is about 1 − θ²/4 (lesson 6.14), and θ is halved. This is how anything spreads that wanders about at random: twice as far takes four times as long.

**Check.** (b) For n = 4 the sum of the eigenvalues is 1 + 0 − 1 + 0 = 0, and the diagonal of the table has only zeros ✓.

**Answer:** (a) No, it jumps to and fro. (b) cos(j · 360°/n). (c) For odd n. (d) ½ + ½ cos(j · 360°/n). (e) 67 and about 268.

</details>

**13.** *Two dogs and the arrow of time.* Two dogs lie side by side. Together they have n fleas. Every second one flea, picked at random from all of them, jumps to the other dog. (Paul and Tatiana Ehrenfest invented this model in 1907 to explain heat and gases. In their paper numbered balls hop between two urns. The fleas came later.) At the start all fleas sit on dog A.

- (a) Let m be the average number of fleas on dog A. Find the rule for the next second and a formula for all time. Take n = 50. How many are there after a minute?
- (b) Let n = 4. The state is the number of fleas on dog A, from 0 to 4. Show that the chances 1, 4, 6, 4, 1, divided by 16, are steady. Compare the streams between neighbouring states.
- (c) The table of (b) has the eigenvalue −1. How can you see this without any calculation?
- (d) In the long run, for which share of the time are all n fleas on dog A? So how long is the average wait from one such moment to the next, for n = 4 and for n = 50?
- (e) Each single jump could just as well happen backwards. Why do we nevertheless never see that the fleas gather on one dog?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) With the chance m/n the flea sits on A and leaves, otherwise it comes. So the new average is m − m/n + (1 − m/n) = (1 − 2/n)m + 1. It comes to rest at n/2, and the distance shrinks by the factor 1 − 2/n:

$$m_k = \tfrac n2 + \tfrac n2\left(1 - \tfrac2n\right)^k$$

For n = 50 and k = 60: 25 + 25 · $$0.96^{60}$$ = 25 + 25 · 0.0864 = 27.2.

(b) From k fleas to k + 1: one of the 4 − k others must jump. From k + 1 back to k: one of the k + 1. The streams, in sixteenths:

- between 0 and 1: 1 · 4/4 = 1 and 4 · 1/4 = 1
- between 1 and 2: 4 · 3/4 = 3 and 6 · 2/4 = 3
- between 2 and 3: 6 · 2/4 = 3 and 4 · 3/4 = 3
- between 3 and 4: 4 · 1/4 = 1 and 1 · 4/4 = 1

Each pair is in balance, so nothing changes. *These are the binomial numbers of lesson 5.8. In the long run it is as if each flea had tossed a coin.*

(c) At each jump the number changes by exactly 1. So it is even, odd, even, odd, for ever. Something that flips with every step has an eigenvalue −1. (So the chances at a single moment never settle. But averaged over two neighbouring seconds they do.)

(d) The share is $$1/2^n$$. If something fills the share $$1/2^n$$ of all seconds, then it happens once in $$2^n$$ seconds on average. For n = 4 that is 16 seconds. For n = 50 it is $$1.13\cdot 10^{15}$$ seconds, about 36 million years.

(e) Because there are so few states with all fleas on one side and so many with about half on each. Going there is not forbidden. It is only so rare that nobody lives to see it. *The single jump knows no direction of time. The crowd does.* And a bottle of air holds not 50 but some $$10^{22}$$ fleas.

**Check.** (a) k = 0 gives n, as it must. k = 1 gives n/2 + n/2 − 1 = n − 1: the first flea certainly leaves A ✓.

**Answer:** (a) $$\tfrac n2 + \tfrac n2(1 - \tfrac2n)^k$$; 27.2. (b) Shown. (c) Even and odd alternate. (d) $$1/2^n$$; 16 seconds and about 36 million years. (e) Rare, and not forbidden.

</details>

## In a paper

Stephen Boyd, Persi Diaconis and Lin Xiao, "Fastest Mixing Markov Chain on a Graph", *SIAM Review*, volume 46, 2004.

Many calculations in statistics and physics need a random example out of a gigantic set: a random table, a random arrangement of molecules. Nobody can write down the whole set. So people wander about in it at random, from one example to a neighbouring one, until the start is forgotten. The question is: *how long must you walk?* And this paper asks one question more: *with which chances should you take each step, so that it goes as fast as possible?*

Think of a network of n places. On each connection you may write a chance. It holds in both directions. What is left at a place is the chance to stay there. So the table P is symmetric, and its rows and columns have the sum 1. The steady state is therefore 1/n everywhere. In the paper the state is a row, $$\pi(t)^{\mathsf T} = \pi(0)^{\mathsf T}P^t$$. For a symmetric table this is the same as your $$A^k\mathbf x$$.

The authors arrange the eigenvalues by size, take the largest one after the 1, without its sign, and call it the SLEM, the "second largest eigenvalue modulus". ("Modulus" is another word for size.) They write μ for it.

> The smaller the SLEM, the faster the Markov chain converges to its equilibrium distribution.

From this they make a time. After t steps about $$\mu^t$$ of the difference is left. It has fallen by the factor e when $$\mu^t = 1/e$$, so

$$\tau = \frac{1}{\ln(1/\mu)}$$

They call τ the **mixing time**. For the scooters, μ = 0.6 gives τ = 1.96 days.

**Rebuild it.** Take their second example. Place 1 is connected with 2, and 2, 3 and 4 form a triangle. The simplest rule says: look for the place with the most connections, here 3 at place 2, and write 1/3 on every connection.

$$P = \tfrac13\begin{pmatrix} 2 & 1 & 0 & 0 \\ 1 & 0 & 1 & 1 \\ 0 & 1 & 1 & 1 \\ 0 & 1 & 1 & 1 \end{pmatrix}$$

You can find the eigenvalues without a polynomial. (1, 1, 1, 1) has the 1. The places 3 and 4 are alike, so try (0, 0, 1, −1): it becomes 0. Try (2, 0, −1, −1): the first row gives 4/3, the second 0, the third −2/3. That is 2/3 times the arrow. The last one comes from the trace: 4/3 − 1 − 0 − 2/3 = −1/3. So μ = 2/3.

*And this arrow tells you why it is slow.* It says "too many at 1, too few at 3 and 4". All that must be evened out has to pass through place 2.

**Count along.** With μ = 2/3 the mixing time is 1/ln 1.5 = 2.47 steps. The paper gives an upper limit for the distance from the even distribution after t steps: at most $$\tfrac12\sqrt n\,\mu^t$$. When is it certainly below 0.01? Here $$\tfrac12\sqrt4 = 1$$, so $$(2/3)^t \le 0.01$$, and t ≥ ln 100 / ln 1.5 = 11.4. After 12 steps.

{% include figure.html name="dp-graphs" caption="The second example of the paper. On the left every connection has 1/3. On the right are the best chances. At each place stands the chance to stay. More traffic between 1 and 2, less in the triangle." %}

**Work it.** The table of the paper gives this as the best choice:

$$P^\star = \tfrac1{11}\begin{pmatrix} 6 & 5 & 0 & 0 \\ 5 & 0 & 3 & 3 \\ 0 & 3 & 4 & 4 \\ 0 & 3 & 4 & 4 \end{pmatrix}$$

(a) Show that (5, 1, −3, −3) and (2, −4, 1, 1) are eigenvectors, and find all eigenvalues. What is μ? (b) How much faster is it? Compare τ, and the number of steps for 0.01. (c) The paper says that the best choice is not the only one: the lower right block may also have the entries 3, 5 and 5, 3, "Any convex combination of these two sub-blocks would also provide an optimal chain." (A convex combination is a mixture whose amounts are not negative and have the sum 1, so everything in between.) In general let the connection between 3 and 4 have the chance d. For which d does μ stay the same? (d) Third example of the paper: the places 1 and 3 are each connected with 2, 4 and 5. The simple rule gives 2/3 again. The best choice has 2/7 on each connection. Find its eigenvalues with (0, 1, 0, −1, 0), (0, 1, 0, 0, −1), (1, 0, −1, 0, 0) and the trace.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Without the factor 1/11: (5, 1, −3, −3) becomes (35, 7, −21, −21), that is 7 times the arrow. (2, −4, 1, 1) becomes (−8, 16, −4, −4), that is −4 times. And (0, 0, 1, −1) becomes 0. So the eigenvalues are 1, 7/11, 0 and −4/11, and μ = 7/11 = 0.636. The trace: 14/11 = 1 + 7/11 + 0 − 4/11 ✓.

(b) τ = 1/ln(11/7) = 2.21 in place of 2.47. That is 10 per cent less. For 0.01 you need ln 100 / ln(11/7) = 10.2, so 11 steps in place of 12. *The best possible choice saves one step.*

(c) The arrows (1, 1, 1, 1), (5, 1, −3, −3) and (2, −4, 1, 1) have equal entries at 3 and 4. So d does not matter for them: what goes from 3 to 4 comes back. Only (0, 0, 1, −1) notices it. Place 3 stays with 8/11 − d and gets d from place 4, so its eigenvalue is 8/11 − 2d. It must lie between −7/11 and 7/11. So d may be anything from 1/22 to 15/22. *The paper names d = 4/11 and 5/11, and everything in between. The range is in fact much wider. On this connection you can do almost what you like.* The narrow place is elsewhere.

(d) At 1 and 3 the chance to stay is 1/7, at the others 3/7. Without the factor 1/7: (0, 1, 0, −1, 0) becomes 3 times itself, and so does (0, 1, 0, 0, −1). (1, 0, −1, 0, 0) becomes itself. The trace is 11/7, so the last one is 11/7 − 1 − 3/7 − 3/7 − 1/7 = −3/7. So μ = 3/7 and τ = 1/ln(7/3) = 1.18. *That is less than half of 2.47.* Here the simple rule was really bad.

</details>

**What came out.** The authors show that the search for the best table is a problem with a single valley and no false ones, so that a computer can solve it with certainty for about a thousand connections. One of their examples comes from statistics: all 3 by 3 tables of whole numbers whose rows have the sums 3, 4, 5 and whose columns have the sums 3, 3, 6. (To judge whether a table from a survey is unusual, you compare it with random tables that have the same sums.) There are 79 of them, with 359 connections. The SLEM is 0.931 for the simple rule, 0.880 for a cleverer one, and 0.796 for the best. In mixing times that is 14.0, 7.8 and 4.4 steps. The first two you can calculate yourself below.

**Read closely.** Three things do not stand in the headline.

*"Fastest" is meant for the long run and for the worst start.* Begin at place 2 of the second example. After two steps the simple table is 0.083 away from the even distribution, and the "fastest" one 0.105. After ten steps it is 0.00001 against 0.0015. From the second step on the simple one is always the better one. How can that be? Its slow arrow (2, 0, −1, −1) has a 0 at place 2. A walk that starts there contains nothing of it. *An eigenvalue counts only if the start contains its arrow.*

*The cleverer rule is not always better than the simple one.* In the fourth example of the paper the simple rule gives 1/4, and this is the best possible. The cleverer rule, named after Metropolis and Hastings, gives 7/12. The number stands in the table, and the text does not mention it.

*And to improve the walk, you must know the whole network.* For the walk among tables the authors say so themselves:

> While the maximum-degree chain seems to be the only practical method that can be implemented to carry out uniform sampling on a set of contingency tables, it is of academic interest to compare its mixing rate with that of the Metropolis–Hastings chain and the FMMC.

("Maximum-degree chain" is the simple rule, and FMMC is the title of the paper in short.)

**Four things for a reader.** First, look whether the state is a row or a column, and which sums are 1. Second, translate every "second eigenvalue" into a number of steps. The step from 0.93 to 0.88 looks small and halves the waiting time. Third, ask what the slowest arrow looks like. It shows you the narrow place. Fourth, ask for "fastest" and "best": for which start, and after how long?

## In code

Optional. Nothing later depends on it.

The program finds the second largest eigenvalue by power iteration. It takes the average away in each step, so that the 1 cannot win. Then it searches through many choices for the second example of the paper, with equal chances on the connections 2–3 and 2–4.

```python
"""How fast does a random walk on a small graph forget its start?"""
import math


def table(n, weights):
    """Weights on the edges. What is left at a point is staying there."""
    P = [[0.0] * n for _ in range(n)]
    for (i, j), w in weights.items():
        P[i - 1][j - 1] = P[j - 1][i - 1] = w
    for i in range(n):
        P[i][i] = 1 - sum(P[i])
    return P


def step(P, x):
    return [sum(p * v for p, v in zip(row, x)) for row in P]


def slem(P, rounds=400):
    """The second largest eigenvalue in size, by power iteration."""
    n = len(P)
    x = [math.sin(1 + 2.5 * k) for k in range(n)]
    for _ in range(rounds):
        mean = sum(x) / n
        x = step(P, [v - mean for v in x])
        size = math.sqrt(sum(v * v for v in x))
        x = [v / size for v in x]
    # two steps at once, so that a minus sign does no harm
    return math.sqrt(sum(a * b for a, b in zip(x, step(P, step(P, x)))))


def distance(P, start, steps):
    """Half the sum of all differences from the even distribution."""
    n = len(P)
    x = [1.0 if k == start - 1 else 0.0 for k in range(n)]
    for _ in range(steps):
        x = step(P, x)
    return sum(abs(v - 1 / n) for v in x) / 2


def graph_b(a, b, d):
    return table(4, {(1, 2): a, (2, 3): b, (2, 4): b, (3, 4): d})


if __name__ == "__main__":
    simple = graph_b(1 / 3, 1 / 3, 1 / 3)
    paper = graph_b(5 / 11, 3 / 11, 4 / 11)
    print("graph (b)      slem   mixing time")
    for name, P in (("simple", simple), ("paper", paper)):
        m = slem(P)
        print(f"{name:12s} {m:.4f} {1 / math.log(1 / m):9.2f}")

    best, where = 2.0, []
    for a in range(1, 22):
        for b in range(1, (22 - a) // 2 + 1):
            for d in range(0, 22 - b + 1):
                m = slem(graph_b(a / 22, b / 22, d / 22), 150)
                if m < best - 1e-6:
                    best, where = m, []
                if m < best + 1e-6:
                    where.append((a, b, d))
    print(f"\nbest of all weights in steps of 1/22: {best:.4f}")
    print("edge 1-2:", sorted({a for a, _, _ in where}), "/ 22")
    print("edges 2-3 and 2-4:", sorted({b for _, b, _ in where}), "/ 22")
    print("edge 3-4:", min(where)[2], "to", max(where)[2], "/ 22")

    print("\ndistance from the even distribution")
    print("steps   from 1: simple  paper    from 2: simple  paper")
    for t in (1, 2, 3, 5, 10):
        row = [distance(P, s, t) for s in (1, 2) for P in (simple, paper)]
        print("{:4d}{:17.4f}{:8.4f}{:18.4f}{:8.4f}".format(t, *row))
```

It prints:

```text
graph (b)      slem   mixing time
simple       0.6667      2.47
paper        0.6364      2.21

best of all weights in steps of 1/22: 0.6364
edge 1-2: [10] / 22
edges 2-3 and 2-4: [6] / 22
edge 3-4: 1 to 15 / 22

distance from the even distribution
steps   from 1: simple  paper    from 2: simple  paper
   1           0.5000  0.5000            0.2500  0.2500
   2           0.3056  0.2541            0.0833  0.1054
   3           0.2037  0.1844            0.0278  0.0468
   5           0.0885  0.0723            0.0031  0.0142
  10           0.0116  0.0074            0.0000  0.0015
```

The search finds 10/22 = 5/11 and 6/22 = 3/11, as in the paper. And it finds the wide range for the last connection from Work it (c).

**Your turn.** Rebuild the example with the tables. Make a list of all 3 by 3 tables with the row sums 3, 4, 5 and the column sums 3, 3, 6. Two tables are neighbours if you get from one to the other like this: pick two rows and two columns, add 1 in two opposite corners and take away 1 in the other two. How many tables and connections are there? Then find the mixing time for the simple rule and for the rule of Metropolis and Hastings: 1 divided by the larger number of neighbours of the two ends.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
from itertools import combinations, permutations


def all_tables(rows, cols):
    """All 3 by 3 tables of whole numbers from 0 up with these sums."""
    found = []
    for a in range(rows[0] + 1):
        for b in range(rows[0] - a + 1):
            for c in range(rows[1] + 1):
                for d in range(rows[1] - c + 1):
                    top = (a, b, rows[0] - a - b)
                    mid = (c, d, rows[1] - c - d)
                    low = tuple(s - p - q for s, p, q in zip(cols, top, mid))
                    if min(low) >= 0:
                        found.append((top, mid, low))
    return found


def neighbours(t):
    for i, j in permutations(range(3), 2):
        for k, m in combinations(range(3), 2):
            new = [list(row) for row in t]
            new[i][k] += 1
            new[i][m] -= 1
            new[j][k] -= 1
            new[j][m] += 1
            if min(min(row) for row in new) >= 0:
                yield tuple(tuple(row) for row in new)


tables = all_tables((3, 4, 5), (3, 3, 6))
number = {t: k for k, t in enumerate(tables, 1)}
edges = {(number[t], number[u]) for t in tables for u in neighbours(t)
         if number[t] < number[u]}
degree = {k: sum(k in e for e in edges) for k in number.values()}
print(len(tables), "tables,", len(edges), "edges, degrees from",
      min(degree.values()), "to", max(degree.values()))
top = max(degree.values())
for name, w in (("simple", {e: 1 / top for e in edges}),
                ("Metropolis", {e: 1 / max(degree[e[0]], degree[e[1]])
                                for e in edges})):
    m = slem(table(len(tables), w))
    print(f"{name:12s} {m:.3f}   mixing time {1 / math.log(1 / m):.1f}")
```

```text
79 tables, 359 edges, degrees from 4 to 18
simple       0.931   mixing time 14.0
Metropolis   0.880   mixing time 7.8
```

All four numbers of the paper come out: 79, 359, 0.931 and 0.880. A walk of 14 steps for only 79 tables does not sound like a gain. But for larger tables their number explodes, and the walk still works, because at each step it only needs the table in front of it.

</details>
