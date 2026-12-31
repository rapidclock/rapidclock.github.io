---
title: "The Singular Value Decomposition"
description: "On one slab of slate lie three trilobites, one long and narrow, one short and broad, one slanted. Three species? No, one, and a mountain that has deformed the rock. You learn to split every matrix into a turn, a stretch and a turn, by hand for two letters, and to see in which direction it stretches most. With that you find what is essential in a table of sales, know how large an error can become, turn an old plan until it fits the ground, and see why a leg is strongest when it is nearly straight. The paper is the one from 1936 that made this famous."
level: Advanced
time: 4 h
math: true
prereqs:
  - /math/linear-algebra/symmetric-matrices-and-quadratic-forms/
  - /math/linear-algebra/subspaces-basis-dimension-and-rank/
  - /math/linear-algebra/orthogonality-and-least-squares/
next:
  - /math/linear-algebra/reading-matrix-formulas/
---

## The problem

A collector brings a slab of slate to a museum. Three trilobites lie on it, animals of an ancient sea. One is long and narrow. One is short and broad. The third is slanted, as if somebody had pushed its head to the side. "Three species on one slab," says the collector, and has already thought of three names.

The geologist shakes their head. The slab comes from a mountain range. When the mountains rose, the mud with the animals in it was squeezed and pulled for a long time, very slowly. From many traces in the rock the geologist knows what has happened to every small piece of it. A line of one centimetre to the east in the old mud is today the arrow (1.2, 1.1). One of one centimetre to the north is (0.4, 1.2). So the mountain has worked with the table

$$M = \begin{pmatrix} 1.2 & 0.4 \\ 1.1 & 1.2 \end{pmatrix}$$

Its determinant is 1.44 − 0.44 = 1. Not a square millimetre of area has been lost or gained. And yet the animals look so different.

{% include figure.html name="sv-shells" caption="The same animal, lying in three directions in the mud. Below, what the mountain has made of it." %}

This is no invented worry. In 2013 researchers measured some 900 trilobites from the mountains of central Poland. Two species that had been described there turned out to be one, and the deformed rock was part of the reason.

**How long can an animal become at most, and in which direction must it lie for that? Is there one whose shape stays straight, with its right angles? And what exactly has the mountain done?**

The determinant does not answer this. Neither do the eigenvectors, as you will see. The answer is the last great tool of this stage. It works for every matrix, square or not, with an inverse or without.

## Building the idea

### Step 1: Follow all directions

Take arrows of length 1 in the mud and look where they end up.

| in the mud | today | length today |
| --- | --- | --- |
| (1, 0) | (1.2, 1.1) | 1.63 |
| (0.8, 0.6) | (1.2, 1.6) | 2 |
| (0, 1) | (0.4, 1.2) | 1.26 |
| (−0.6, 0.8) | (−0.4, 0.3) | 0.5 |

All arrows of length 1 together form a circle. What becomes of a circle? You have seen it on the worn T-shirt and on the search area of the kayak: an ellipse. Here its longest half-axis is 2, and its shortest is 0.5. *An animal along (0.8, 0.6) has become twice as long. One along (−0.6, 0.8) is only half as long as it was.*

{% include figure.html name="sv-slate" caption="A circle in the mud and what it is today. The two arrows on the left stand at a right angle, and so do their pictures on the right." %}

Look at the two special arrows. In the mud they stand at a right angle: 0.8 · (−0.6) + 0.6 · 0.8 = 0. Today they are (1.2, 1.6) and (−0.4, 0.3), and 1.2 · (−0.4) + 1.6 · 0.3 = 0. **They still stand at a right angle.** That is not true of (1, 0) and (0, 1). Their pictures enclose only 29°.

### Step 2: One right angle always survives

Is that luck? Try it with any table of two rows and two columns. Take two arrows at a right angle, as on a cross of two sticks, and watch the angle between their pictures while you slowly turn the cross.

- At the start the sticks are (1, 0) and (0, 1). The pictures enclose 29°.
- After a quarter turn the sticks are (0, 1) and (−1, 0). These are the same lines, but one arrow has turned round. So the pictures enclose 180° − 29° = 151°.

*The angle has grown from 29° to 151° without a jump. So somewhere on the way it was exactly 90°.* (That is the intermediate value theorem of lesson 8.7.) If it starts above 90°, it falls instead. If it starts at 90°, you have already found it. (A table without an inverse wipes out one direction. Then this direction and the one across it are the pair.)

{% include figure.html name="sv-angle" caption="The angle between the two pictures while the cross turns. It must pass 90° somewhere. Here that happens at 36.9°, the direction (0.8, 0.6)." %}

> **Every matrix has a pair of directions at a right angle whose pictures also stand at a right angle.**

For a table with three columns there are three such directions, and so on. A geologist looks for just this. An animal on the slab whose middle line still stands at a right angle to the rear edge of its head was lying in one of the two special directions. All others are slanted.

### Step 3: Find the pair without trying

You are looking for the direction in which $$\lvert M\mathbf x\rvert$$ is largest. Its square is a quadratic form:

$$\lvert M\mathbf x\rvert^2 = (M\mathbf x)\cdot(M\mathbf x) = \mathbf x^{\mathsf T}M^{\mathsf T}\!M\,\mathbf x$$

And you know everything about those since lesson 12.14. The table $$M^{\mathsf T}\!M$$ is symmetric. Its eigenvectors stand at right angles, and on the circle the form has its largest value along the first one.

$$M^{\mathsf T}\!M = \begin{pmatrix} 2.65 & 1.8 \\ 1.8 & 1.6 \end{pmatrix}$$

Trace 4.25, determinant 1: the eigenvalues are 4 and ¼. *They are the squares of the stretches,* so the stretches are 2 and ½ ✓. For 4 the first row is (−1.35, 1.8), and the arrow is (4, 3) ✓.

*Why do the pictures stand at right angles too?* Let $$\mathbf v_1$$ and $$\mathbf v_2$$ be the two eigenvectors of $$M^{\mathsf T}\!M$$. Then

$$\begin{aligned} M\mathbf v_1\cdot M\mathbf v_2 &= \mathbf v_1\cdot(M^{\mathsf T}\!M\mathbf v_2) \\ &= \lambda_2\,\mathbf v_1\cdot\mathbf v_2 = 0 \end{aligned}$$

So one single table gives you the whole pair.

### Step 4: A turn, a stretch, a turn

Now give names to the parts. Take the two directions in the mud with length 1, $$\mathbf v_1$$ and $$\mathbf v_2$$. Their pictures have the lengths σ₁ and σ₂ and point along two arrows of length 1, $$\mathbf u_1$$ and $$\mathbf u_2$$:

$$M\mathbf v_1 = \sigma_1\mathbf u_1 \qquad M\mathbf v_2 = \sigma_2\mathbf u_2$$

The lengths σ ("sigma") are called the **singular values** of M. They are never negative, and you sort them, the largest first. On the slab:

| | in the mud **v** | stretch σ | today **u** |
| --- | --- | --- | --- |
| first | (0.8, 0.6) | 2 | (0.6, 0.8) |
| second | (−0.6, 0.8) | 0.5 | (−0.8, 0.6) |

Write the **v** as the columns of V, the **u** as the columns of U, and the σ on the diagonal of Σ. The two equations together say MV = UΣ. V is an orthogonal matrix, so its inverse is $$V^{\mathsf T}$$, and

$$M = U\,\Sigma\,V^{\mathsf T}$$

This is the **singular value decomposition**, in short **SVD**. Read it from right to left, as always:

1. $$V^{\mathsf T}$$ *turns* the slab until the special pair lies along the axes. Here by 36.9° clockwise.
2. Σ *stretches* along the axes, by 2 to the right and by ½ upwards. Nothing gets slanted in this step.
3. U *turns* again, here by 53.1° counterclockwise.

{% include figure.html name="sv-steps" caption="The mountain's work in three moves. First turn, then stretch along the axes, then turn again. The last picture is the same as M in one go." %}

*So everything that a table with two rows and two columns can do to a picture, you can do with a turntable and a rubber sheet that you pull straight.* Slanting, squeezing, pushing sideways: it is all a turn, a stretch and a turn. (One of the two turns may contain a mirror. That is so when the determinant is negative.)

Nobody was there to see how the slab was turned as a whole. But 2 and ½ do not depend on it. That is why geologists speak about these two numbers and hardly ever about M.

**The recipe for two letters:**

- Calculate $$M^{\mathsf T}\!M$$ and its eigenvalues. Their roots are the σ.
- Find the eigenvectors and give them the length 1. They are the **v**.
- Put each **v** into M and divide by its σ. That gives the **u**.

*Do not look for the **u** by themselves,* as eigenvectors of $$MM^{\mathsf T}$$. They are that too. But each eigenvector may also point the other way, and then the signs of the **u** and the **v** no longer fit together.

**Two questions that sound alike.** Eigenvectors answer: which direction stays *the same*? Singular directions answer: which *right angle* stays right? Here the eigenvalues are 1.86 and 0.54, and the largest stretch is 2. An animal along the eigenvector has grown by 86 per cent. That is a lot, but not the most. *Only for symmetric tables are the two questions the same.* There the σ are the sizes of the eigenvalues.

### Step 5: Every table, whatever its size

With m rows and n columns, nothing changes. $$M^{\mathsf T}\!M$$ is a symmetric table with n rows, its eigenvalues are never negative, and the recipe runs as before. V has n rows and columns, U has m, and Σ is as large as M, with the σ on its diagonal and zeros elsewhere. Some σ may be 0. A direction with σ = 0 is wiped out.

What you can read off:

- **The rank** is the number of σ that are not 0. The other **v** are a basis of the null space.
- **The determinant** of a square table is the product of the σ, up to the sign. Turns do not change an area.
- **The transpose** has the same σ, with **u** and **v** in exchanged roles.
- **A turn** has nothing but ones.

In lesson 12.9 the rank of a measured table was a sore point: a small error makes a 0 into a 0.003, and the rank jumps. Now you see *how much* of each direction comes through. A table with the singular values 270, 90 and 0.4 has rank 3 on paper. But if its numbers are only known to the nearest unit, it is a table with two directions and some dust.

### Step 6: Peel off layers

Put an arrow **x** into $$U\Sigma V^{\mathsf T}$$. First $$V^{\mathsf T}$$ makes a list of the shadows $$\mathbf v_1\cdot\mathbf x$$, $$\mathbf v_2\cdot\mathbf x$$ and so on. Then Σ multiplies each by its σ. Then U mixes its columns **u** with these amounts. The first part of the result is $$\sigma_1\mathbf u_1(\mathbf v_1\cdot\mathbf x) = \sigma_1\mathbf u_1\mathbf v_1^{\mathsf T}\mathbf x$$, and the others look the same. So the table is a sum, and each part is a column times a row (lesson 12.5):

$$M = \sigma_1\mathbf u_1\mathbf v_1^{\mathsf T} + \sigma_2\mathbf u_2\mathbf v_2^{\mathsf T} + \dots$$

Each part is a table of rank 1, a *layer*. The σ tells how strong it is. On the slab:

$$\begin{aligned} \begin{pmatrix} 1.2 & 0.4 \\ 1.1 & 1.2 \end{pmatrix} &= \begin{pmatrix} 0.96 & 0.72 \\ 1.28 & 0.96 \end{pmatrix} \\[4pt] &\quad + \begin{pmatrix} 0.24 & -0.32 \\ -0.18 & 0.24 \end{pmatrix} \end{aligned}$$

Now comes the use that has made this tool so famous. Leave out the weak layers. What remains is simpler. How good is it?

Measure a table like an arrow: square all entries, add, take the root. Write $$\lvert A\rvert$$ for this length. (It is called the **Frobenius norm**.) Turning changes no lengths, so only Σ counts:

$$\lvert A\rvert^2 = \sigma_1^2 + \sigma_2^2 + \dots$$

*Test:* the first layer above has the squares 0.9216 + 0.5184 + 1.6384 + 0.9216 = 4 = 2² ✓, and the second one 0.25 ✓.

> **Among all tables of rank r, the first r layers are the nearest to A. The distance is $$\sqrt{\sigma_{r+1}^2 + \sigma_{r+2}^2 + \dots}$$**

This is the theorem of Eckart and Young (proof below). You need not try out anything. *The table sorts its own content by importance.* If the σ fall quickly, a few layers say nearly everything: photos, ratings of films, measurements of a thousand sensors. If they fall slowly, nothing can be left out, and you know that too.

A warning at once. "Important" means only: large, when you square and add. Whether that is what *you* care about is another question (Example 3).

### Step 7: How large can an error become?

Lesson 12.7 found that large numbers in the inverse make small errors large. Now you can say how large. The inverse goes the way back:

$$M^{-1} = V\,\Sigma^{-1}U^{\mathsf T}$$

Turn back, divide by the σ, turn back. *An error along* $$\mathbf u_2$$ *is divided by the smallest σ.* On the slab that makes it twice as large. With σ = 0.001 it would be a thousand times as large.

In relation to the size of the numbers themselves, with Mx = b:

$$\frac{\lvert\text{error of }\mathbf x\rvert}{\lvert\mathbf x\rvert} \le \frac{\sigma_{\max}}{\sigma_{\min}}\cdot\frac{\lvert\text{error of }\mathbf b\rvert}{\lvert\mathbf b\rvert}$$

The factor in front is the **condition number** of the table. You know the word from lesson 9.9, where it said the same for a function of one letter. On the slab it is 4. With 10,000 you lose about four digits in the worst case. *That is a property of the question, not of your program.*

And how close is a table to one without an inverse? By the theorem of Step 6, the nearest table of smaller rank lies at the distance $$\sigma_{\min}$$. *This is the whole truth that lesson 12.8 has promised.* A small determinant is no danger in itself. The danger is a σ that is small in comparison with the errors of your numbers.

What do you do if a σ is hopelessly small? You leave out its layer in the inverse too. In this direction the data say nothing, and dividing by dust only makes noise. What you get is called the **pseudoinverse**. It is the sum of the layers $$\tfrac1{\sigma_i}\mathbf v_i\mathbf u_i^{\mathsf T}$$ over all σ that you keep, and every table has one, square or not. Multiply it by **b**, and you get the best fit that the kept layers allow, and among equally good ones the shortest. You met two of them already: the one-sided inverse in Problem 11 (c) of lesson 12.7, and the boat with four jets in lesson 12.13.

Now look for the surviving right angle yourself.

{% include viz.html type="function-plot" family="survivor" caption="On the left a cross of two sticks in a circle, on the right what the table with the rows (1, k) and (0, p) makes of it. Turn the cross until the right angle survives. Then change the table." %}

## Where the formula comes from

**It always exists.** Let A have m rows and n columns. $$A^{\mathsf T}\!A$$ is symmetric. By the spectral theorem it has n eigenvectors $$\mathbf v_1, \mathbf v_2, \dots$$ of length 1 at right angles. The eigenvalues are not negative, since $$\lambda_i = \lvert A\mathbf v_i\rvert^2$$. Set $$\sigma_i = \sqrt{\lambda_i}$$ and sort.

For $$\sigma_i > 0$$ set $$\mathbf u_i = A\mathbf v_i/\sigma_i$$. These arrows have length 1, and by Step 3 they stand at right angles. If there are fewer than m of them, fill up with any arrows at right angles. (Gram and Schmidt show how, lesson 12.13.) For $$\sigma_i = 0$$ we have $$\lvert A\mathbf v_i\rvert^2 = 0$$, so $$A\mathbf v_i = \mathbf 0$$. In all cases $$A\mathbf v_i = \sigma_i\mathbf u_i$$, so AV = UΣ, and multiplying by $$V^{\mathsf T}$$ from the right gives the formula.

*Is it the only one?* The σ are, because they are the roots of the eigenvalues. The arrows are unique up to a common sign of $$\mathbf u_i$$ and $$\mathbf v_i$$, as long as the σ are all different and not 0. If two are equal, as for a turn, every right-angled pair is as good as any other.

**The length of a table.** The square of the length of A is the sum over the squared lengths of its columns. Turning all columns with an orthogonal U does not change them. The same holds for the rows and V. So $$\lvert U\Sigma V^{\mathsf T}\rvert = \lvert\Sigma\rvert$$.

**The first r layers are the best.** Let B be any table of rank r. All its columns lie in a space with r directions. Let $$\mathbf w_1, \dots, \mathbf w_r$$ be a net of it with length 1 and right angles. Column by column the best that B can do is the shadow of the column of A on this space (lesson 12.13). By Pythagoras

$$\lvert A - B\rvert^2 \ge \lvert A\rvert^2 - (\text{squared shadows})$$

How large can the shadows be? The shadows of all columns of A on $$\mathbf w_j$$ are the entries of $$A^{\mathsf T}\mathbf w_j$$. Since $$A^{\mathsf T} = V\Sigma^{\mathsf T}U^{\mathsf T}$$, the sum of their squares is

$$\begin{aligned} \lvert A^{\mathsf T}\mathbf w_j\rvert^2 &= \sigma_1^2(\mathbf u_1\cdot\mathbf w_j)^2 \\ &\quad + \sigma_2^2(\mathbf u_2\cdot\mathbf w_j)^2 + \dots \end{aligned}$$

Add this up for all j. In front of $$\sigma_i^2$$ stands $$c_i = (\mathbf u_i\cdot\mathbf w_1)^2 + \dots + (\mathbf u_i\cdot\mathbf w_r)^2$$. That is the squared shadow of $$\mathbf u_i$$ on the space, so it is at most 1. And all c together make r, because each of the r arrows $$\mathbf w_j$$ has the length 1.

*So you have r units of weight to give away, at most one unit to each σ². What do you do?* You give one unit to each of the r largest. More than $$\sigma_1^2 + \dots + \sigma_r^2$$ is impossible, and therefore

$$\lvert A - B\rvert^2 \ge \sigma_{r+1}^2 + \sigma_{r+2}^2 + \dots$$

The first r layers reach exactly this.

**The bound for errors.** From **b** = M**x** follows $$\lvert\mathbf b\rvert \le \sigma_{\max}\lvert\mathbf x\rvert$$. An error **e** in **b** changes **x** by $$M^{-1}\mathbf e$$, which is at most $$\lvert\mathbf e\rvert/\sigma_{\min}$$ long. Divide the second by $$\lvert\mathbf x\rvert \ge \lvert\mathbf b\rvert/\sigma_{\max}$$, and the bound is there. It is reached if **x** lies along $$\mathbf v_1$$ and the error along $$\mathbf u_2$$ (with two letters). *So it is the worst case, not the usual one.*

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Draw a circle and an ellipse. The half-axes of the ellipse are the σ, their directions the **u**. The arrows on the circle that became these half-axes are the **v**. So M**v** = σ**u**, and everything else follows from this one line. If you do not know whether to take MᵀM or MMᵀ, ask which one can be multiplied with the arrows that you put in.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The pack of cards

Take a pack of cards and draw a circle on its long side with a pencil. Now push the pack slanted, so that each card slides a little further than the one below it. No card is turned, and none is stretched. The circle has become an ellipse. Push until the pack leans by 45°. For x along the cards and y upwards this is the slant

$$S = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$$

**Asked.** How long is the ellipse, how wide, and in which direction does it lie? Which pencil line of the circle has become its long axis? And where is the "turn, stretch, turn" in a movement in which nothing turns?

**Plan.** The recipe: $$S^{\mathsf T}\!S$$, eigenvalues, roots, arrows, put them in.

**Work.** *First a guess.* Most people say: the pack leans by 45°, so the long axis lies at 45°.

$$S^{\mathsf T}\!S = \begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix}\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix} = \begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix}$$

Trace 3, determinant 1:

$$\lambda = \frac{3 \pm \sqrt5}2 = 2.618 \ \text{and}\ 0.382$$

The roots are **σ₁ = 1.618** and **σ₂ = 0.618**. *You know these numbers.* They are the golden ratio and its reciprocal.

*The first arrow.* The first row of $$S^{\mathsf T}\!S - 2.618\,I$$ is (−1.618, 1). So $$\mathbf v_1$$ lies along (1, 1.618), at 58.3°. *The second* stands at a right angle to it: (−1.618, 1).

*Put them in.*

$$\begin{aligned} S\begin{pmatrix} 1 \\ 1.618 \end{pmatrix} &= \begin{pmatrix} 2.618 \\ 1.618 \end{pmatrix} \\[4pt] S\begin{pmatrix} -1.618 \\ 1 \end{pmatrix} &= \begin{pmatrix} -0.618 \\ 1 \end{pmatrix} \end{aligned}$$

The first one is 1.618 · (1.618, 1). So $$\mathbf u_1$$ lies along (1.618, 1), at **31.7°**. *The long axis lies much flatter than 45°.* The pencil line that has become the long axis stood at 58.3° before. It was steep, and the push has tipped it over and pulled it.

*Where is the turn?* $$V^{\mathsf T}$$ turns by 58.3° clockwise, U by 31.7° counterclockwise. Both together: a turn by **26.6° clockwise**. *It is hidden in every slant.* A matchstick that lies in slowly shearing honey really does turn round, although every layer of the honey only slides straight ahead.

{% include figure.html name="sv-cards" caption="The side of the pack before and after. The long axis of the ellipse lies at 31.7°, flatter than the edge of the pack at 45°." %}

**Close.** *Check:* σ₁ · σ₂ = 1.618 · 0.618 = 1 = det S ✓. The arrows on the right: 2.618 · (−0.618) + 1.618 · 1 = 0 ✓.

*And if you push further?* For a shift by k per unit of height, the same calculation gives σ₁ − σ₂ = k and σ₁σ₂ = 1. With k = 10: σ₁ = 10.1 and σ₂ = 0.099, and the long axis lies at 5.7°. So the ellipse becomes a thin, nearly level streak. In rock where two parts of the crust have slid past each other, the soft grains often look like that. (Hard ones stay round and roll.)

### Example 2: Your move. Three kiosks

Someone owns three kiosks: a mountain hut, one at the station, one at the beach. Each sells flip-flops, bottles of water and gloves. This many pieces go in an average week:

| | flip-flops | water | gloves |
| --- | --- | --- | --- |
| hut | 22 | 76 | 74 |
| station | 98 | 134 | 76 |
| beach | 161 | 98 | 22 |

Nine numbers. How many ideas are in them?

- (a) Somebody says: "The first arrow **v** is (2, 2, 1)." Put it into the table. Which arrow comes out, and what is σ₁?
- (b) Build the first layer. What does it say in words? How far is it from the whole table?
- (c) The second arrow is (−2, 1, 2). Find σ₂, the arrow **u** and the layer. What does this layer say?
- (d) The third arrow must stand at right angles to both. Find it and σ₃. What would you do with this layer?
- (e) A new kiosk opens at a lake. In its first week it sells 80 flip-flops and 50 bottles of water. How many gloves should the owner order for each week? When would this advice be worthless?
- (f) The table has nine numbers. How many do you need for two layers? And for 1,000 kiosks with 500 goods each?

<details class="check" markdown="1">
<summary>Part (a): the first arrow</summary>

22 · 2 + 76 · 2 + 74 = 270. Then 196 + 268 + 76 = 540, and 322 + 196 + 22 = 540. So (270, 540, 540) = 270 · (1, 2, 2) comes out.

The arrow that went in has the length 3, the one that came out has 270 · 3 = 810. So **σ₁ = 270**, with $$\mathbf v_1$$ = (2, 2, 1)/3 and $$\mathbf u_1$$ = (1, 2, 2)/3.

*Is it really a singular pair?* You must also come back. The transpose times (1, 2, 2) is (22 + 196 + 322, 76 + 268 + 196, 74 + 152 + 44) = (540, 540, 270) = 270 · (2, 2, 1) ✓.

</details>

<details class="check" markdown="1">
<summary>Part (b): the first layer</summary>

270 · (1, 2, 2)/3 times (2, 2, 1)/3 is 30 times the table of products:

$$\begin{pmatrix} 60 & 60 & 30 \\ 120 & 120 & 60 \\ 120 & 120 & 60 \end{pmatrix}$$

*In words: busy place times popular thing.* The arrow **u** says how much goes on at each kiosk: 1, 2, 2. The arrow **v** says how well each thing sells: 2, 2, 1. All rows have the same mixture. This is what the table would look like if the places differed only in size.

The squares of all nine numbers of the table add up to 81,081. The layer has 270² = 72,900 of them, so 90 per cent. The distance is √(81,081 − 72,900) = 90.4 pieces, spread over nine places. For the hut the layer is useless: 60 flip-flops in the mountains.

</details>

<details class="check" markdown="1">
<summary>Part (c): the second layer</summary>

The table times (−2, 1, 2): −44 + 76 + 148 = 180, then −196 + 134 + 152 = 90, then −322 + 98 + 44 = −180. That is 90 · (2, 1, −2), so **σ₂ = 90** and $$\mathbf u_2$$ = (2, 1, −2)/3. The layer is 10 times the products:

$$\begin{pmatrix} -40 & 20 & 40 \\ -20 & 10 & 20 \\ 40 & -20 & -40 \end{pmatrix}$$

*In words: cold against warm.* Along **v** the gloves have a plus and the flip-flops a minus. Along **u** the hut has a plus and the beach a minus. Plus times plus gives more gloves in the hut, minus times minus gives more flip-flops at the beach. *Nobody has told the calculation anything about the weather.*

You could change all signs of **u** and **v** together, and the layer would be the same. So do not read anything into the plus itself.

</details>

<details class="check" markdown="1">
<summary>Part (d): the third layer</summary>

The arrow at right angles to (2, 2, 1) and (−2, 1, 2) is (1, −2, 2). (The cross product gives (3, −6, 6).) The table times it is (18, −18, 9), so **σ₃ = 9**.

The two layers together are

$$\begin{pmatrix} 20 & 80 & 70 \\ 100 & 130 & 80 \\ 160 & 100 & 20 \end{pmatrix}$$

This is the nearest table of rank 2. Its distance is just σ₃ = 9, so about 9/√9 = 3 pieces per place. From week to week the sales surely change by more than that, so for the next order it makes no difference. *Leave the third layer out.* Whether it is only chance, you cannot tell from this table. It holds averages, and in an average chance is smaller than in a single week. Calculate the table once from the even weeks and once from the odd ones. A layer that comes out the same both times is real, even if it is small.

</details>

<details class="check" markdown="1">
<summary>Part (e): the kiosk at the lake</summary>

If the new kiosk is ruled by the same two ideas, its row is a mixture a(2, 2, 1) + b(−2, 1, 2). From the first two numbers:

$$\begin{aligned} 2a - 2b &= 80 \\ 2a + b &= 50 \end{aligned}$$

Subtract: 3b = −30, so b = −10 and a = 30. Then the gloves are a + 2b = 30 − 20 = **10**.

*That is how a shop guesses what you like, although it knows only a few things that you have bought.* With 500 goods in place of three you would use least squares.

The advice is worthless if the lake is a place of its own kind. Perhaps there is a skating rink. *Two numbers always fit two unknowns, so nothing warns you.* Only a third number would test the model.

</details>

<details class="check" markdown="1">
<summary>Part (f): does it pay?</summary>

One layer needs a **u**, a **v** and a σ: 3 + 3 + 1 = 7 numbers. Two layers need 14. (If you multiply each σ into its **u**, 12 are enough.) *That is more than nine.* For such a small table you save nothing. You only understand it better.

With 1,000 kiosks and 500 goods, two layers need 2 · (1000 + 500 + 1) = 3,002 numbers in place of 500,000.

</details>

### Example 3: Off the usual path. The fat and the thin trout

A trout farmer measures four fish and writes down how far each is from the average:

| fish | length in cm | weight in 10 g |
| --- | --- | --- |
| A | 3 | 4 |
| B | −2 | −1 |
| C | −3 | 0 |
| D | 2 | −3 |

"Two numbers per fish are a nuisance. I want one. The computer shall find out what matters most."

**The wrong turn.** The farm's computer keeps the weight in grams: 40, −10, 0, −30. It calculates

$$A^{\mathsf T}\!A = \begin{pmatrix} 26 & 80 \\ 80 & 2600 \end{pmatrix}$$

The eigenvalues are 2602.5 and 23.5. *The first layer holds 99.1 per cent of everything.* Its arrow is (0.03, 1), so practically the weight alone. The program reports: "One number is enough. The rest is noise." From then on the farmer only weighs. Two weeks later fish D is dead, and it was not the only one.

**What went wrong.** Look at D again: longer than the average and yet far too light. This fish was starving. All of that stood in the second layer, which has been thrown away with 0.9 per cent.

And now the strange thing. The farmer's child has measured in millimetres and in kilograms. The first column is 30, −20, −30, 20, the second 0.04, −0.01, 0, −0.03. The same calculation, the same fish. This time the first layer holds 99.9999 per cent, and it is practically the *length* alone. *Which of the two "matters most"? Whichever has been written with the larger numbers.*

The reason lies in the word "length". The SVD squares entries and adds them up. Who adds the square of a gram to the square of a centimetre has already decided how much a gram counts, without noticing it. *Right angles and lengths of arrows only have a meaning if all entries are of the same kind.*

**How to notice.** Change a unit and calculate again. If the "main direction" jumps, it was made by the unit. A second sign: the first arrow points nearly exactly along one column, just the one with the big numbers.

**The right way.** Bring the columns to a common measure first. Two are usual. Divide each column by its typical *error*, if you want to know what is more than noise. Or divide it by its typical *spread*, if all columns shall count the same. In centimetres and units of 10 g both columns happen to have the same sum of squares, 26. So take the table as it stands above:

$$A^{\mathsf T}\!A = \begin{pmatrix} 26 & 8 \\ 8 & 26 \end{pmatrix}$$

Eigenvalues 34 and 18, arrows (1, 1) and (1, −1). *Now the first number per fish is "large altogether", and the second is "long for its weight".* The second one is not weak at all, with 18 of 52. For the four fish it is, up to the factor √2: −1, −1, −3 and **5**. Fish D jumps out at once.

{% include figure.html name="sv-trout" caption="The same four fish twice. On the left in centimetres and grams, on the right with both columns brought to the same spread. The line is the direction of the first layer." %}

**Close.** *A caution for the right way too.* With two columns of equal spread the arrows are always (1, 1) and (1, −1), whatever has been measured. (Any symmetric table with equal numbers on the diagonal has them.) So here the arrows are no discovery. Only the sizes 34 and 18 are.

And before all this, one more step that is forgotten just as often: *subtract the average of each column first.* Otherwise the first layer only says "trout are about 30 centimetres long", since the distance from zero is larger than all differences. With the average taken off, the method has a name of its own: **principal component analysis**.

## What people get wrong

**Taking eigenvalues for singular values.** The slant S has only the eigenvalue 1 and still makes a line longer by 1.618. *How to notice:* is the table symmetric? If not, calculate $$A^{\mathsf T}\!A$$. For a table that is not square there are no eigenvalues at all.

**Finding U and V separately.** Two correct lists of eigenvectors, and the product is wrong, because one arrow points the other way. *How to notice:* multiply out one entry of $$U\Sigma V^{\mathsf T}$$. *The cure:* get **u** from A**v**/σ.

**Forgetting the root.** The eigenvalues of $$A^{\mathsf T}\!A$$ are the squares. *How to notice:* no σ can be larger than the length $$\lvert A\rvert$$ of the whole table, and the largest is at least as large as every single entry.

**Reading V in place of its transpose.** The arrows **v** are the *columns* of V. In $$V^{\mathsf T}$$, which most programs print, they are the *rows*. *How to notice:* put the first row into A. The result must have the length σ₁.

**Giving a layer a name too quickly.** "Layer 2 is the taste for adventure." The arrows stand at right angles because the method wants it so, not because the causes do. In the kiosks it went well, but a third idea that is not at a right angle to the two others would have been spread over several layers. *How to notice:* leave out a few rows and calculate again. If the arrow turns a lot, or if its σ is close to the next one, do not name it.

**Fearing a condition number that only comes from the units.** Metres in one column and nanometres in the other give an enormous one. *How to notice:* scale the columns to similar size first. What is left after that is the real trouble.

**Expecting few layers for every simple picture.** A straight line across a photo, parallel to its edge, is one layer. The same line on the diagonal needs all of them (Problem 8). *How to notice:* look at the list of the σ before you cut. If it falls slowly, the method does not fit.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Read off the singular values. You need no calculation, only a picture of what the table does.

- (a) Rows (3, 0), (0, −2)
- (b) Rows (0, −2), (5, 0)
- (c) A turn by 20°
- (d) Rows (1, 1), (1, 1)
- (e) Rows (0, 0, 4), (0, 1, 0)
- (f) A single column (3, 4)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) **3 and 2.** The minus only mirrors. It moves into one of the turns. A singular value is never negative.

(b) **5 and 2.** The axes are exchanged and one is mirrored. The circle becomes an ellipse with the half-axes 5 and 2.

(c) **1 and 1.** A turn changes no length.

(d) **2 and 0.** (1, 1)/√2 becomes (2, 2)/√2, twice as long. (1, −1) disappears.

(e) **4 and 1.** The first letter is wiped out, so in the third direction of the input there is a 0 as well.

(f) **5.** The input is a single number, and it becomes an arrow five times as long.

**Check.** (a), (b) and (d): the squares of all entries are 9 + 4 = 13, 25 + 4 = 29 and 4. The squares of the σ give the same ✓.

**Answer:** (a) 3, 2. (b) 5, 2. (c) 1, 1. (d) 2, 0. (e) 4, 1. (f) 5.

</details>

**2.** Let A have the rows (6, −2) and (7, 6).

- (a) Find the full decomposition by hand.
- (b) Check it with the determinant and with the sum of all squares.
- (c) Calculate the eigenvalues of A too. Is there a direction that stays the same? Is there a right angle that survives?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$A^{\mathsf T}\!A$$ has the rows (85, 30) and (30, 40). Trace 125, determinant 2500: λ = 100 and 25, so **σ = 10 and 5**.

*For 100:* the first row (−15, 30) gives (2, 1). *For 25:* (−1, 2).

Put in: A(2, 1) = (10, 20) = 10 · (1, 2) and A(−1, 2) = (−10, 5) = 5 · (−2, 1). With length 1:

$$A = \tfrac1{\sqrt5}\begin{pmatrix} 1 & -2 \\ 2 & 1 \end{pmatrix}\begin{pmatrix} 10 & 0 \\ 0 & 5 \end{pmatrix}\tfrac1{\sqrt5}\begin{pmatrix} 2 & 1 \\ -1 & 2 \end{pmatrix}$$

(b) Determinant 36 + 14 = 50 = 10 · 5 ✓. Squares 36 + 4 + 49 + 36 = 125 = 100 + 25 ✓.

(c) λ² − 12λ + 50 = 0 gives 6 ± √−14. *No direction stays the same*: this table turns every arrow. But the pair (2, 1), (−1, 2) is still at a right angle afterwards. **A surviving right angle always exists, a direction that stays the same does not.** That is why the singular value decomposition works for every table.

**Check.** The product of the first row of U with ΣVᵀ: (10 · 2 + 2 · 5)/5 = 6 ✓.

**Answer:** (a) σ = 10, 5, **v** along (2, 1), (−1, 2), **u** along (1, 2), (−2, 1). (c) No real eigenvector, but a surviving right angle.

</details>

**3.** Let A have the rows (3, 0) and (4, 5).

- (a) Find σ₁ and σ₂, exactly.
- (b) Find the nearest table of rank 1 and its distance.
- (c) A friend says: "Simpler. I leave three numbers as they are and change only the 0 into 3.75. Then the rows are (3, 3.75) and (4, 5), and that is rank 1 too." How far is that table away?
- (d) In your table all four numbers are wrong, in the friend's only one. Whose is better?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$A^{\mathsf T}\!A$$ has the rows (25, 20) and (20, 25), so λ = 45 and 5, σ₁ = √45 = 6.71 and σ₂ = √5 = 2.24. The arrows are (1, 1) and (1, −1).

(b) A(1, 1) = (3, 9), so **u** lies along (1, 3). The layer is a multiple of the products of (1, 3) and (1, 1). Which multiple? A(1, 1) must be (3, 9), and the layer makes (2, 6) of it, so 1.5:

$$\begin{pmatrix} 1.5 & 1.5 \\ 4.5 & 4.5 \end{pmatrix}$$

The distance is σ₂ = √5 = **2.24**.

(c) 3.75. That is much farther.

(d) That depends on what an error costs. *The theorem counts squares and treats all entries alike.* If many small errors are fine and a large one is not, yours is better. If three of the numbers are exact and only one was a guess, the friend is right, and the theorem answers the wrong question. For such cases there are other methods.

**Check.** (b) The differences are 1.5, −1.5, −0.5, 0.5. Squares: 2.25 + 2.25 + 0.25 + 0.25 = 5 ✓.

**Answer:** (a) √45 and √5. (b) As above, 2.24. (c) 3.75. (d) Yours in the sum of squares.

</details>

**4.** True or false? Give a reason or a counterexample. All tables are square.

- (a) A and its transpose have the same singular values.
- (b) The singular values of A² are the squares of those of A.
- (c) If A has an inverse, the singular values of $$A^{-1}$$ are the reciprocals.
- (d) If all singular values are 1, A keeps all lengths.
- (e) The largest singular value of A + B is at most the largest one of A plus the largest one of B.
- (f) Every eigenvalue has a size of at most σ₁.
- (g) Two tables with the same singular values are similar.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *True.* $$A^{\mathsf T} = V\Sigma^{\mathsf T}U^{\mathsf T}$$ is already such a decomposition.

(b) *False.* The rows (0, 1), (0, 0) have σ = 1 and 0, but A² = 0. The second turn of the first machine does not fit the first turn of the second one.

(c) *True.* $$A^{-1} = V\Sigma^{-1}U^{\mathsf T}$$. The order is reversed: the smallest σ gives the largest one of the inverse.

(d) *True.* Σ = I, so A = $$UV^{\mathsf T}$$, a turn, perhaps with a mirror.

(e) *True.* σ₁ is the greatest length that comes out of an arrow of length 1. And $$\lvert(A + B)\mathbf x\rvert \le \lvert A\mathbf x\rvert + \lvert B\mathbf x\rvert$$.

(f) *True.* For a real eigenvalue: an eigenvector of length 1 becomes $$\lvert\lambda\rvert$$ long, and nothing becomes longer than σ₁. (For complex ones the same proof works with complex arrows.)

(g) *False.* I and a turn by 90° both have the singular values 1 and 1. But I is similar only to itself.

**Check.** (f) The slab: 1.86 ≤ 2 ✓. Problem 2: the size of 6 ± √−14 is √50 = 7.07 ≤ 10 ✓.

**Answer:** True: (a), (c), (d), (e), (f). False: (b), (g).

</details>

**5.** A lamp shop has three switches and two lamps. The first and the second switch feed lamp 1, the second and the third feed lamp 2, each with as many watts as it is turned up. So A has the rows (1, 1, 0) and (0, 1, 1).

- (a) Which of $$A^{\mathsf T}\!A$$ and $$AA^{\mathsf T}$$ is easier? Find the σ and all arrows **v**, also the one for σ = 0.
- (b) Which change of the switches does nobody notice?
- (c) Lamp 1 shall get 3 watts and lamp 2 none. (A switch may also be turned below zero.) Find the solution with the smallest squares, with the layers.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$AA^{\mathsf T}$$ is smaller, with the rows (2, 1), (1, 2): λ = 3 and 1, so σ = √3 and 1, with **u** along (1, 1) and (1, −1). Now go backwards: **v** = $$A^{\mathsf T}\mathbf u/\sigma$$. So $$\mathbf v_1$$ lies along (1, 2, 1) and $$\mathbf v_2$$ along (1, 0, −1). The third stands at a right angle to both: (1, −1, 1), with σ = 0.

(b) Just that: (1, −1, 1). Turn the outer two up and the middle one down by the same amount.

(c) Take **b** = (3, 0) apart: 1.5 · (1, 1) + 1.5 · (1, −1). *Go back layer by layer.* A(1, 2, 1) = (3, 3), so for 1.5 · (1, 1) you need ½ · (1, 2, 1). A(1, 0, −1) = (1, −1), so for the other part 1.5 · (1, 0, −1). Together **(2, 1, −1)**.

No part along (1, −1, 1) is in it. It would cost squares and bring nothing. That is the pseudoinverse at work.

**Check.** 2 + 1 = 3 ✓, 1 − 1 = 0 ✓. And (2, 1, −1) · (1, −1, 1) = 2 − 1 − 1 = 0 ✓.

**Answer:** (a) √3, 1 and 0, arrows (1, 2, 1), (1, 0, −1), (1, −1, 1). (b) (1, −1, 1). (c) (2, 1, −1).

</details>

### In the wild

**6.** *Why a leg is strongest when it is nearly straight.* Thigh and shank are equally long. Take this as the unit. The foot stands exactly below the hip, and the thigh leans forward by the angle β. If the hip joint turns with the speed ω₁ and the knee with ω₂, the foot moves, seen from the hip, with the speed

$$\begin{aligned} \begin{pmatrix} v_x \\ v_y \end{pmatrix} &= J\begin{pmatrix} \omega_1 \\ \omega_2 \end{pmatrix} \\[4pt] J &= \begin{pmatrix} 2\cos\beta & \cos\beta \\ 0 & -\sin\beta \end{pmatrix} \end{aligned}$$

(Each joint moves the foot at a right angle to the line from the joint to the foot, and faster the longer this line is.)

- (a) A deep squat, β = 60°. Find the singular values.
- (b) Nearly straight, β = 10°. Find them again. In which direction does the foot move easily, in which hardly at all?
- (c) The muscles turn the two joints with the torques τ₁ and τ₂ (force times lever, lesson 12.3), and the foot pushes with the force **F**. Power is force times speed at the foot, and torque times turning speed at a joint. It must be the same on both sides: **F** · **v** = **τ** · **ω** for every movement. Show that **τ** = $$J^{\mathsf T}\mathbf F$$. What follows for the direction with the small σ?
- (d) The foot must push straight down with the force F, to hold a load. How large is the torque in the knee, in the squat and nearly straight? Why does nobody jump with straight legs?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) J has the rows (1, 0.5) and (0, −0.866). $$J^{\mathsf T}\!J$$ has the rows (1, 0.5) and (0.5, 1): λ = 1.5 and 0.5, so **σ = 1.22 and 0.71**. The foot is about equally quick in all directions.

(b) J has the rows (1.970, 0.985) and (0, −0.174). $$J^{\mathsf T}\!J$$ has the rows (3.879, 1.940) and (1.940, 1). Trace 4.879, determinant 0.117, so λ = 4.855 and 0.0241, **σ = 2.20 and 0.155**. The fast direction is nearly level, forwards and backwards. Up and down the foot hardly moves, however fast the joints turn.

(c) **F** · J**ω** = $$J^{\mathsf T}\mathbf F$$ · **ω**, and that for every **ω**. So **τ** = $$J^{\mathsf T}\mathbf F$$. The transpose has the same σ with exchanged arrows. A force along $$\mathbf u_2$$ costs the joints only σ₂ times as much. *Where the foot is slow, it is strong. Where it is fast, it is weak.* You always pay for the one with the other, as with every gear.

(d) **F** = (0, −F) gives $$J^{\mathsf T}\mathbf F$$ = (0, F sin β). So the knee needs 0.87 F in the squat and only 0.17 F nearly straight, *five times less*. That is why movers carry a wardrobe with nearly straight legs, and why it is so hard to get up from the floor with it. But for a jump you need speed downwards, and the straight leg has only 0.155 of it.

{% include figure.html name="sv-leg" caption="The leg in a deep squat and nearly straight. The ellipse shows how fast the foot can move in each direction. The flatter it is, the greater the force that it can carry across." %}

**Check.** (a) The determinant: 1 · 0.866 = 0.866 = 1.2247 · 0.7071 ✓.

**Answer:** (a) 1.22 and 0.71. (b) 2.20 and 0.155, fast forwards, slow up and down. (c) The slow direction is the strong one. (d) 0.87 F and 0.17 F.

</details>

**7.** *How much bone?* A hospital measures how much bone lies in the path of an X-ray, to find out early whether the bones grow thin. One picture cannot tell bone from flesh. So the machine takes two, with soft and with hard X-rays. Each gives a number that adds up (the logarithm of the weakening). For b grams of bone and s grams of soft tissue per square centimetre, with rounded values from a table of physics:

$$\begin{pmatrix} \text{soft rays} \\ \text{hard rays} \end{pmatrix} = \begin{pmatrix} 0.67 & 0.27 \\ 0.22 & 0.18 \end{pmatrix}\begin{pmatrix} b \\ s \end{pmatrix}$$

- (a) A patient has b = 1 and s = 20. What do the two pictures show?
- (b) Find both σ and their ratio.
- (c) The first number is too large by 0.02, the second too small by 0.02. How large is this error in per cent of the pictures, and how wrong are b and s?
- (d) Which arrow **v** belongs to the small σ? What does it mean in words?
- (e) The makers think about moving the two kinds of rays closer together. The table then has the rows (0.31, 0.20) and (0.22, 0.18). Good idea?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 0.67 + 5.4 = **6.07** and 0.22 + 3.6 = **3.82**.

(b) $$A^{\mathsf T}\!A$$ has the rows (0.4973, 0.2205) and (0.2205, 0.1053). Trace 0.6026, determinant 0.0612² = 0.003745: λ = 0.5963 and 0.00628, so σ = 0.772 and 0.079. The ratio is about **10**.

(c) The inverse is

$$\frac1{0.0612}\begin{pmatrix} 0.18 & -0.27 \\ -0.22 & 0.67 \end{pmatrix}$$

The error of b is (0.18 · 0.02 + 0.27 · 0.02)/0.0612 = **0.147**. The error of s is −(0.22 + 0.67) · 0.02/0.0612 = −0.29. *The pictures are wrong by 0.3 and 0.5 per cent, and the bone by 15 per cent.*

How can that be more than ten times as much? The bound of Step 7 is about the arrow (b, s) as a whole, and this is 20 long. An error of 0.33 is 1.6 per cent of it. But all patients want to know only about the small part b.

(d) The first row of $$A^{\mathsf T}\!A - 0.0063\,I$$ is (0.491, 0.2205), so **v** lies along (0.41, −0.91). *In words: more bone and about twice as much less flesh nearly hide each other.* With 0.41 grams more bone and 0.91 grams less flesh the pictures change by only 0.08 altogether. A step of the same length along the other arrow changes them by 0.77. In this direction the machine is nearly blind.

(e) No. The determinant is 0.0558 − 0.044 = 0.0118, only a fifth. All squares add up to 0.0961 + 0.04 + 0.0484 + 0.0324 = 0.217, so σ₁ is about 0.465 and σ₂ about 0.025. *Three times smaller, so three times larger errors.* The more alike two questions are, the less you learn from the second.

**Check.** (b) 0.772 · 0.079 = 0.061 ✓.

**Answer:** (a) 6.07 and 3.82. (b) 0.772 and 0.079. (c) 0.3 to 0.5 per cent, and 15 per cent for b. (d) (0.41, −0.91). (e) No, the errors would be three times as large.

</details>

**8.** *Pictures out of layers.* A grey photo is a table of brightness values. It can be stored as a sum of k layers.

- (a) A photo has 3,000 rows and 2,000 columns. How many numbers do 50 layers need, and what share is that?
- (b) What rank do these pictures have: a flag with level stripes, a chessboard (0 and 1), a white diagonal line one pixel wide on black?
- (c) How well can you store the diagonal line of a picture with 100 rows and columns with 50 layers?
- (d) In many photos the σ fall roughly like 1/k. How large is the distance after 50 layers, relative to the whole photo? (Use $$\sum1/k^2 = \pi^2/6$$ and an integral for the rest.)
- (e) Nobody stores photos like that. JPEG cuts the picture into small squares first. Can you guess why this helps?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 50 · (3000 + 2000 + 1) = 250,050 numbers in place of 6,000,000: **4.2 per cent**.

(b) *Level stripes: 1.* All columns are the same. *Chessboard: 2.* There are only two different rows, and neither is a multiple of the other. *Diagonal: full rank.* It is the table I.

(c) All 100 singular values are 1. After 50 layers the rest has the length √50 = 7.1, the whole has √100 = 10. *The distance is still 71 per cent of the whole length*, although you have used more numbers than the picture has. (In dots: 50 of the 100 can be there, and the other 50 are missing. That is half of the squares, and the root of ½ is 0.71.) The SVD looks for things that run along rows and columns. Everything slanted is hard for it.

(d) The rest of the sum after 50 is close to $$\int_{50.5}^\infty\tfrac{dx}{x^2} = 0.0198$$. Compared with 1.645 that is 1.2 per cent of the squares. The root is **11 per cent** of the length. That is a quick but blurred preview. For each further halving of the error you need four times as many layers.

(e) In a small square hardly anything happens. Sky, wall, one edge: a few layers are enough, or a few fixed patterns. *A complicated whole can consist of simple parts.*

**Check.** (a) 250,050/6,000,000 = 0.0417 ✓.

**Answer:** (a) 4.2 per cent. (b) 1, 2, full. (c) Badly: the distance is 71 per cent of the length of the whole table. (d) 11 per cent. (e) Small pieces are simple.

</details>

**9.** *The plan without a north arrow.* In an archive lies an old plan of a castle ruin. Three corner stones can still be found in the meadow. Take the mean of the three as the origin, on the plan and in the meadow. Then the plan has, in metres, the points (5, 0), (−5, 5), (0, −5). In the meadow, with x to the east, they lie at (4.2, 2.9), (−7.1, 1.3), (2.9, −4.2). You look for the turn R that brings the plan as close as possible to the meadow, in the sum of squares.

- (a) Show that you must make the sum of all $$\mathbf q_i\cdot R\mathbf p_i$$ as large as possible, with **p** from the plan and **q** from the meadow.
- (b) Let H be the sum of the tables $$\mathbf p_i\mathbf q_i^{\mathsf T}$$. Calculate H. Show for a turn by φ that the sum in (a) is $$(H_{11} + H_{22})\cos\varphi + (H_{12} - H_{21})\sin\varphi$$. Find φ.
- (c) In general the answer is $$R = VU^{\mathsf T}$$, if $$H = U\Sigma V^{\mathsf T}$$. Why? (It is enough to look at the diagonal of a suitable product.)
- (d) Somebody has scanned the plan from the back, so all x have the wrong sign. The formula in (c) still gives a perfect result. Why is that dangerous? How do you notice?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\lvert\mathbf q - R\mathbf p\rvert^2 = \lvert\mathbf q\rvert^2 + \lvert\mathbf p\rvert^2 - 2\,\mathbf q\cdot R\mathbf p$$, because R keeps lengths. Only the last part depends on R.

(b) First column: 5 · 4.2 + 5 · 7.1 = 56.5 and −5 · 7.1 − 5 · 2.9 = −50. Second: 5 · 2.9 − 5 · 1.3 = 8 and 5 · 1.3 + 5 · 4.2 = 27.5.

$$H = \begin{pmatrix} 56.5 & 8 \\ -50 & 27.5 \end{pmatrix}$$

With R**p** = (cos φ · p₁ − sin φ · p₂, sin φ · p₁ + cos φ · p₂) the dot product with **q** is cos φ · (p₁q₁ + p₂q₂) + sin φ · (p₁q₂ − p₂q₁). Add up over the three stones, and the formula is there: 84 cos φ + 58 sin φ. It is largest in the direction of the arrow (84, 58): tan φ = 58/84, so **φ = 34.6°**, counterclockwise.

(c) The sum in (a) is the sum of the diagonal of RH. (Take one stone. On the diagonal of $$R\mathbf p\,\mathbf q^{\mathsf T}$$ stand the products of R**p** and **q** place by place, so their sum is **q** · R**p**. And RH is the sum of these tables over the stones.) That of $$RU\Sigma V^{\mathsf T}$$ is the same as that of $$V^{\mathsf T}RU\,\Sigma$$. *Moving a factor to the other end does not change the sum of the diagonal, as lesson 12.16 will show.* Now $$V^{\mathsf T}RU$$ is an orthogonal matrix, so its entries are at most 1. So the sum is at most σ₁ + σ₂. It gets there if the product is I, that is for $$R = VU^{\mathsf T}$$.

(d) The best orthogonal matrix is then a *mirror*. It undoes the mistake of the scan, so each point that is sent through R even lands where it belongs. But you asked for a turn, and the program only reports that everything fits. *Nobody learns that the scan is the wrong way round.* Whoever now reads an angle off R, or lays the printed plan on the meadow and turns it, starts to dig in the wrong place. *How to notice:* det R = −1 in place of 1. You must look at the determinant every time. If only turns are allowed, the best sum is σ₁ − σ₂, and here the misfit rises from 0.04 to 102 square metres. That is a clear sign that something is wrong with the plan.

**Check.** The largest value √(84² + 58²) = 102.08. All squares: 100 + 104.2 − 2 · 102.08 = 0.04, so about 12 centimetres per stone ✓.

**Answer:** (b) 34.6°. (c) The diagonal is largest for the product I. (d) It finds a mirror, det R = −1.

</details>

**10.** *Two conversations on one frequency.* A router has two antennas, and so has a laptop. What the second one receives is a mixture. Echoes from walls and furniture make it, and it can be measured. Here

$$H = \begin{pmatrix} 8 & -1 \\ 11 & 8 \end{pmatrix}$$

The router puts an arrow **x** on its antennas, and the laptop receives H**x**.

- (a) Each antenna sends its own message, **x** = (a, b). What does the first antenna of the laptop hear if a = 1 and b = 1, and what if a = 1 and b = −1? What is unpleasant about that?
- (b) Find the decomposition of H.
- (c) Now the router sends $$\mathbf x = a\mathbf v_1 + b\mathbf v_2$$, and the laptop takes the shadows of what it receives on $$\mathbf u_1$$ and $$\mathbf u_2$$. What comes out?
- (d) In each reading there is noise of the size 1. How clearly does each message arrive? Which of the two would you use for the more important data?
- (e) Outdoors, far away and without any walls, all four paths have nearly the same strength, and H is close to rank 1. What does that mean for the second conversation?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 8 − 1 = 7 and 8 + 1 = 9. *Each antenna hears both messages at once.* You have to separate them with a calculation, and this can make the noise larger.

(b) $$H^{\mathsf T}\!H$$ has the rows (185, 80), (80, 65). Trace 250, determinant 75² = 5625: λ = 225 and 25, so **σ = 15 and 5**. The arrows **v** are (2, 1) and (−1, 2), divided by √5. H(2, 1) = (15, 30) and H(−1, 2) = (−10, 5), so the **u** are (1, 2) and (−2, 1), divided by √5.

(c) H**x** = 15a$$\mathbf u_1$$ + 5b$$\mathbf u_2$$. The shadows are **15a and 5b**. *Each message arrives alone, as if it had a wire of its own.* No calculation for separating is needed, since the right angles have survived.

(d) 15 to 1 and 5 to 1. The turns do not change the noise. The strong path takes the more important data, or more data.

(e) Then σ₂ is nearly 0. The second conversation is lost in the noise, whatever you do. *The echoes, which used to be a nuisance, are what makes the second path.* Without walls the two antennas of the laptop hear practically the same thing.

This is really how it works. Modern Wi-Fi and mobile phones measure H many times a second and send along the **v**.

**Check.** (b) det H = 64 + 11 = 75 = 15 · 5 ✓.

**Answer:** (b) 15 and 5. (c) 15a and 5b, separated. (d) 15 to 1 and 5 to 1. (e) There is no second path.

</details>

### Stretch

**11.** *A pure stretch and one turn.* Every square table is also a product M = RS with *one* turn R (perhaps with a mirror) and a symmetric table S that stretches along right-angled directions and nowhere turns them round.

- (a) Get R and S from U, Σ and V.
- (b) Calculate both for the slab of the opening.
- (c) For two letters there is a short way, if the determinant of M is positive. Then R is a real turn, by an angle φ. S = $$R^{\mathsf T}M$$ must be symmetric. For M with the rows (a, b), (c, d) show that tan φ = (c − b)/(a + d).
- (d) Test it on the pack of cards.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Put $$V^{\mathsf T}V = I$$ in the middle: $$M = U\Sigma V^{\mathsf T} = (UV^{\mathsf T})(V\Sigma V^{\mathsf T})$$. So **R** = $$UV^{\mathsf T}$$ and **S** = $$V\Sigma V^{\mathsf T}$$.

(b) S is 2 times the projection on (0.8, 0.6) plus ½ times the one on (−0.6, 0.8):

$$\begin{aligned} S &= \begin{pmatrix} 1.28 + 0.18 & 0.96 - 0.24 \\ 0.96 - 0.24 & 0.72 + 0.32 \end{pmatrix} \\[4pt] &= \begin{pmatrix} 1.46 & 0.72 \\ 0.72 & 1.04 \end{pmatrix} \end{aligned}$$

R turns from (0.8, 0.6) to (0.6, 0.8), so by 53.13° − 36.87° = **16.26°**.

(c) With R**e**₁ = (cos φ, sin φ) and R**e**₂ = (−sin φ, cos φ) the table $$R^{\mathsf T}M$$ has b cos φ + d sin φ at the top right and −a sin φ + c cos φ at the bottom left. They are equal if (a + d) sin φ = (c − b) cos φ ✓. *Two angles have this tangent, half a turn apart.* Take the one for which (cos φ, sin φ) points the same way as (a + d, c − b). The other one gives −S, and that turns every arrow of S round.

(d) tan φ = (0 − 1)/(1 + 1) = −½, so −26.6° ✓. *That is the hidden turn of Example 1.*

For the slab: (1.1 − 0.4)/2.4 = 0.2917 ✓, which is 16.26°. This is also the best turn to a given table: R is the orthogonal matrix nearest to M. In films this is used to blend one position of an object into another, turning and stretching by themselves.

**Check.** (b) S² must be $$M^{\mathsf T}\!M$$: 1.46² + 0.72² = 2.1316 + 0.5184 = 2.65 ✓.

**Answer:** (a) $$UV^{\mathsf T}$$ and $$V\Sigma V^{\mathsf T}$$. (b) 16.26°, S as above. (d) −26.6°.

</details>

**12.** *Determinant 1, and still nearly blind.* Let A have ones on the diagonal, −1 everywhere above it and 0 below. For n = 5:

$$A = \begin{pmatrix} 1 & -1 & -1 & -1 & -1 \\ 0 & 1 & -1 & -1 & -1 \\ 0 & 0 & 1 & -1 & -1 \\ 0 & 0 & 0 & 1 & -1 \\ 0 & 0 & 0 & 0 & 1 \end{pmatrix}$$

- (a) What is the determinant? What are the eigenvalues? Do they give any alarm?
- (b) Put in **x** = (8, 4, 2, 1, 1). What does that tell you about the smallest σ?
- (c) What is the corresponding **x** for n = 30, and what do you conclude?
- (d) Change a *single* zero, the one at the bottom left, so that A has no inverse any more. By how much must you change it for n = 5, and for n = 30?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The determinant is **1**, and all eigenvalues are 1. No alarm.

(b) The first row gives 8 − 4 − 2 − 1 − 1 = 0, the next ones 0, 0, 0, and the last one 1. So an arrow of the length √(64 + 16 + 4 + 1 + 1) = √86 = 9.27 shrinks to the length 1. *The smallest σ is the greatest shrinking, so it is at most 1/9.27 = 0.108.* (Really it is 0.093.)

(c) (2²⁸, 2²⁷, …, 2, 1, 1). It is more than 268 million long and becomes (0, …, 0, 1). So the smallest σ is **below 4 · 10⁻⁹**. An error in the ninth digit of **b** can change **x** completely. *With the determinant 1 and nothing but the numbers 0, 1 and −1.*

(d) With the entry t at the bottom left the last row gives 8t + 1. For **t = −1/8** it is 0, and A**x** = **0** has a solution other than **0**. For n = 30: t = −2⁻²⁸, about −3.7 · 10⁻⁹. *The table is that close to one without an inverse, and you do not see it.*

So never judge by the determinant, nor by the eigenvalues of an unsymmetric table. Ask for the smallest σ.

**Check.** (d) First row with **x** from (b) is still 0, and −1/8 · 8 + 1 = 0 ✓.

**Answer:** (a) 1, and only ones. (b) At most 0.108. (c) Below 4 · 10⁻⁹. (d) By −1/8, and by about −3.7 · 10⁻⁹.

</details>

**13.** *The wall in the laser scan.* A robot measures points of a wall from above. Four of them, already with their mean as the origin, in decimetres: (−3, −2), (−2, 0), (2, 0), (3, 2). Where is the wall? Each point has errors in *both* directions, not only in y.

- (a) For a line through the origin with the unit arrow **n** across it, show that the sum of the squared distances is $$\lvert A\mathbf n\rvert^2$$, where the points are the rows of A. Which **n** is best?
- (b) Find the line and the remaining sum of squares.
- (c) Compare with the lines of lesson 12.13: the least squares of the errors in y, and the ones of the errors in x.
- (d) Why does the recipe of 12.13 fail completely if the robot turns, so that the wall runs from south to north?
- (e) Why does the best line pass through the mean at all?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The distance of a point **p** from the line is the size of its shadow on **n**, so $$\lvert\mathbf p\cdot\mathbf n\rvert$$. These are the entries of A**n**. So you look for the arrow that A shrinks most: **n** = $$\mathbf v_2$$, *the last singular direction, not the first*. The line itself runs along $$\mathbf v_1$$.

(b) $$A^{\mathsf T}\!A$$ has the rows (26, 12), (12, 8). Trace 34, determinant 64: λ = 32 and 2. For 32: (−6, 12) gives (2, 1). So **y = x/2**, and the sum of the squared distances is **2**.

(c) Errors in y only: slope 12/26 = 0.46. Errors in x only: x = (12/8)y, so the slope is 8/12 = 0.67. *The line of the wall lies between them.* Each of the two others trusts one coordinate blindly.

(d) Then all x are nearly 0, and y = wx has no useful w. A slope cannot describe a vertical line. An arrow **n** has no such trouble. It also gives the same wall after every turn of the robot, and the recipe with the errors in y does not.

(e) Take a line with the unit arrow **n** across it, shifted by c. Its points are those with **x** · **n** = c. The sum of (**p** · **n** − c)² is smallest if c is the mean of the shadows. And that is the shadow of the mean. So the mean lies on the line.

This is called *total least squares*. It fits walls and floors in rooms, tracks of particles, and planes through clouds of points. But it stands on the assumption that the errors are equally large in both directions. If x is a time and y a temperature, "at a right angle" means nothing (Example 3).

**Check.** (b) Distances from the line with **n** = (1, −2)/√5: 1/√5, −2/√5, 2/√5, −1/√5. Squares: (1 + 4 + 4 + 1)/5 = 2 ✓.

**Answer:** (a) $$\mathbf v_2$$. (b) y = x/2, sum 2. (c) 0.46 and 0.67. (d) There is no slope. (e) The shift that is best is the mean of the shadows.

</details>

## In a paper

Carl Eckart and Gale Young, "The Approximation of One Matrix by Another of Lower Rank", Psychometrika 1 (3), 1936, pages 211 to 218.

In the first year of a new journal for the measurement of the mind, two authors from Chicago solve a problem of the psychologists. N people have done n tests. The results are a table. The psychologists believe that behind the many tests stand only a few abilities. So the table should nearly be one of low rank. But which one?

**The question.** They measure tables as you did in Step 6:

> The positive number *l*, defined by *l*² = (α, α) may be called the length of the matrix α

with the "scalar product" (α, β) = $$\sum_{ij}\alpha_{ij}\beta_{ij}$$, that is, multiply place by place and add up. The task is then to find the matrix β of rank r that is nearest to the given α, and they add at once what this means:

> This amounts to requiring a least-squares solution of the approximation problem, every element of the given matrix being given equal weight.

*The last ten words are the small print of the whole method.* The trout farmer has not read them.

**The translation.** Their letters differ from those of today.

| in the paper | here |
| --- | --- |
| α (n rows, N columns) | A |
| $$\alpha = u'\lambda U$$ | $$A = U\Sigma V^{\mathsf T}$$ |
| λ, "multipliers" | σ, singular values |
| $$u'$$, and $$U$$ | $$U$$, and $$V^{\mathsf T}$$ |
| "characteristic values" | eigenvalues |

Watch out for the letter U. In the paper it stands on the right. And the arrows are the *rows* of u and U.

**The answer.**

> The procedure of finding β may be summarized: (1.) express α in the canonic form of Eq. (12.1); (2.) replace all but r of the diagonal elements of λ by zeros, beginning with the smallest and continuing in order of increasing magnitude.

Then they say that the solution is unique unless $$\lambda_r = \lambda_{r+1}$$, and that the square of the distance is $$\sum\lambda_i^2$$ over those that you have thrown away. Next comes a bound:

> if *l* is the length of α, the smallest upper bound for x is $$l(1 - r/R)^{1/2}$$.

(x is the distance, R the rank of α.) It says how badly the best table of rank r can do at worst.

**Count along.** Take the three kiosks: α has the length √81,081 = 284.7 and the rank R = 3.

| r | real distance | their bound |
| --- | --- | --- |
| 1 | 90.4 | 284.7 · √(2/3) = 232.5 |
| 2 | 9 | 284.7 · √(1/3) = 164.4 |

The bound holds, but it is far away. It would be reached if all three multipliers were equal. *So you can use it as a measure:* the further below the bound you are, the more order there is in the table. But be careful with small tables. Chance numbers around 0 come close to the bound only in a long table, say with 10 columns and 1,000 rows. With three rows and three columns they reach on average only about 60 per cent of it for r = 1, and 24 per cent for r = 2. So compare with chance numbers in a table of the same shape before you speak of order. (The kiosks have 39 and 5 per cent.)

**Work it.** (a) Prove the bound. When exactly is it reached? (b) A little later the authors write that if β is the best approximation to α, then ββ′ is also the best approximation (of the same rank) to αα′, and: "This is not surprising, but requires proof; the proof is readily supplied from the foregoing results." Supply it. (c) To find the minimum, they change u and U by tiny amounts and demand that the distance does not change to first order. This leads them to all the tables that you get by keeping *any* r multipliers. How many are there for the kiosks with r = 1, and how far away is each? What kind of places are the others: hollows, summits or saddles? (d) About eigenvalues and multipliers the paper says: "for a general square matrix, there is no simple relation between the two". You know at least two relations. Which?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Sort $$\lambda_1 \ge \dots \ge \lambda_R$$. The mean of the squares of the R − r smallest ones is at most the mean of all R squares, $$l^2/R$$. So $$x^2 \le (R - r)\,l^2/R = l^2(1 - r/R)$$ ✓. It is reached exactly when all multipliers that are not 0 are equal.

(b) $$\alpha\alpha' = u'\lambda\lambda'u$$. The multipliers of αα′ are the squares $$\lambda_i^2$$, with the same arrows on both sides. *Squares of numbers that are not negative keep their order.* So the r largest of αα′ belong to the r largest of α. Let μ be λ with zeros in place of all but the r largest, so $$\beta = u'\mu U$$. If you keep just these in αα′, you get $$u'\mu\mu'u = \beta\beta'$$ ✓.

(c) Three. If you keep 270, the distance is 90.4. If you keep 90, it is √(270² + 9²) = 270.1. If you keep 9, it is √(270² + 90²) = 284.6. The two others are **saddles**. Turn the layer of 90 a little towards that of 270: the distance falls. Make its σ a little larger or smaller: the distance grows. So up in one direction and down in another. *"An obvious solution", the paper says, and takes the largest. That is right. But the equations alone would not have told you.* You must compare the candidates.

(d) *The product:* the product of all multipliers is the size of the determinant, and so is that of the eigenvalues. *The size:* no eigenvalue is larger than the largest multiplier (Problem 4). So for the slab 1.86 · 0.54 = 1 = 2 · 0.5, and 1.86 ≤ 2. There is no formula that gives the ones from the others, and that is what the authors mean.

</details>

**What came out.** The theorem carries their names, and today it stands behind the compression of data, the search in texts and the recommendation of films. A later historian of the subject, G. W. Stewart, showed in 1993 that Erhard Schmidt had proved it already in 1907, for functions in place of tables. He writes that Eckart and Young "rediscovered" it, and that the name is not correct. The decomposition itself goes back to Beltrami (1873) and Jordan (1874).

**Read closely.** The second half of the paper asks whether the arrows found are *real* abilities. The authors are careful. The formula $$\beta_{pi} = \sum_\varrho u_{\varrho p}\lambda_\varrho U_{\varrho i}$$ says: result = (what test p demands) times (what person i has), summed over the abilities. That sounds right. But they see that the multipliers in the middle belong neither to the tests nor to the people:

> The appearance of the multipliers in Eq. (19) does not correspond to the accepted postulates of factor theory, and their interpretation is thus not immediate.

They suggest a test. Take two groups of people and calculate separately. If the same **u** come out both times, there may be something real behind them. *That is still the best advice for everybody who wants to give a layer a name.*

And one thing they mention only at the end: the results are not measured from the average of the group, but from a common zero. So the first layer of such a table is mostly "everybody can do something". You know this trap from Example 3.

**Four things for a reader.** First, look for the small print about weights: "equal weight" is a decision. Second, if U, V, u and λ appear, write down before you read on which one stands on the left, and whether the arrows are rows or columns. Third, "obvious" and "readily supplied" are requests to you. Both are fair here, and both take five lines. Fourth, a theorem says that a table is the nearest one. It never says that the parts of this table exist.

## In code

Optional. Nothing later depends on it.

You can find the decomposition without any eigenvalues, straight from Step 2: take two columns, turn the cross until their pictures stand at a right angle, take the next two columns, and go round until all right angles hold. The idea goes back to Jacobi, and good programs still use it when they need the small σ exactly.

```python
import math


def svd(rows):
    """Jacobi: turn pairs of columns until all stand at right angles."""
    a = [list(map(float, c)) for c in zip(*rows)]          # columns of A
    n = len(a)
    v = [[float(i == j) for j in range(n)] for i in range(n)]
    dot = lambda p, q: sum(x * y for x, y in zip(p, q))
    for _ in range(60):
        rest = 0.0
        for i in range(n):
            for j in range(i + 1, n):
                g, d = dot(a[i], a[j]), dot(a[i], a[i]) - dot(a[j], a[j])
                rest = max(rest, abs(g))
                t = math.atan2(2 * g, d) / 2
                c, s = math.cos(t), math.sin(t)
                for m in (a, v):
                    p, q = m[i], m[j]
                    m[i] = [c * x + s * y for x, y in zip(p, q)]
                    m[j] = [c * y - s * x for x, y in zip(p, q)]
        if rest < 1e-13:
            break
    parts = []
    for col, right in zip(a, v):
        sigma = math.sqrt(dot(col, col))
        left = [x / sigma for x in col] if sigma > 1e-12 else col
        parts.append((sigma, left, right))
    return sorted(parts, key=lambda p: -p[0])


def layers(parts, k):
    """The sum of the first k layers."""
    m, n = len(parts[0][1]), len(parts[0][2])
    return [[sum(s * u[i] * v[j] for s, u, v in parts[:k])
             for j in range(n)] for i in range(m)]


if __name__ == "__main__":
    slab = [[1.2, 0.4], [1.1, 1.2]]
    kiosks = [[22, 76, 74], [98, 134, 76], [161, 98, 22]]
    blind = [[(i == j) - (i < j) for j in range(12)] for i in range(12)]
    for name, table in (("slab", slab), ("kiosks", kiosks)):
        parts = svd(table)
        print(name, " ".join(f"{s:.4f}" for s, _, _ in parts))
        for k in range(1, len(parts)):
            near = layers(parts, k)
            far = math.sqrt(sum((x - y) ** 2 for p, q in zip(table, near)
                                for x, y in zip(p, q)))
            print(f"  {k} layer(s), distance {far:.4f}")
    print(f"problem 12, n = 12: smallest {svd(blind)[-1][0]:.6f}")
```

It prints:

```text
slab 2.0000 0.5000
  1 layer(s), distance 0.5000
kiosks 270.0000 90.0000 9.0000
  1 layer(s), distance 90.4489
  2 layer(s), distance 9.0000
problem 12, n = 12: smallest 0.000732
```

The kiosks come out as you found them by hand. The last line shows the table of Problem 12 with 12 rows: determinant 1, and the smallest σ is already below one thousandth.

**Your turn.** Draw a picture with letters, turn it into a table of zeros and ones, and look at it with 1, 2, 4 layers. Print a # wherever the sum of the layers is above ½. How many layers does a ring need until you recognise it? And a slanted stroke?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
N = 13
ring = [[int(4.2 < math.hypot(x - 6, y - 6) < 6.6) for x in range(N)]
        for y in range(N)]
stroke = [[int(abs(x - y) < 1) for x in range(N)] for y in range(N)]
for name, picture in (("ring", ring), ("stroke", stroke)):
    parts = svd(picture)
    print(name, " ".join(f"{s:.1f}" for s, _, _ in parts))
    views = [layers(parts, k) for k in (1, 2, 4, N)]
    print("   ".join(f"{k:<13}" for k in ("1", "2", "4", "all")).rstrip())
    for row in range(N):
        print("   ".join("".join("#" if x > 0.5 else "." for x in v[row])
                         for v in views))
```

```text
ring 6.7 4.6 3.0 1.5 1.0 0.6 0.0 0.0 0.0 0.0 0.0 0.0 0.0
1               2               4               all
.............   ....#####....   ....#####....   ....#####....
.####...####.   ..#########..   ..#########..   ..#########..
.####...####.   .####...####.   .####...####.   .####...####.
.####...####.   .###.....###.   .###.....###.   .###.....###.
.###.....###.   ###.......###   ###.......###   ###.......###
.............   ##.........##   ##.........##   ##.........##
.............   ##.........##   ##.........##   ##.........##
.............   ##.........##   ##.........##   ##.........##
.###.....###.   ###.......###   ###.......###   ###.......###
.####...####.   .###.....###.   .###.....###.   .###.....###.
.####...####.   .####...####.   .####...####.   .####...####.
.####...####.   ..#########..   ..#########..   ..#########..
.............   ....#####....   ....#####....   ....#####....
stroke 1.0 1.0 1.0 1.0 1.0 1.0 1.0 1.0 1.0 1.0 1.0 1.0 1.0
1               2               4               all
#............   #............   #............   #............
.............   .#...........   .#...........   .#...........
.............   .............   ..#..........   ..#..........
.............   .............   ...#.........   ...#.........
.............   .............   .............   ....#........
.............   .............   .............   .....#.......
.............   .............   .............   ......#......
.............   .............   .............   .......#.....
.............   .............   .............   ........#....
.............   .............   .............   .........#...
.............   .............   .............   ..........#..
.............   .............   .............   ...........#.
.............   .............   .............   ............#
```

With two layers the ring is there, although its table has the rank 6. Many of its rows are alike, and the weaker layers only repair small errors that the # at ½ hides anyway. The slanted stroke has 13 equal σ. Each layer brings one more dot of it, and no layer is more important than another. (Which dot comes first is chance.)

</details>
