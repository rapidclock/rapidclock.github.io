---
title: "Reading Matrix Formulas"
description: "Three gardeners swap plants, and somebody writes the results on a board as sums with small letters below. You learn to see from the letters alone what is multiplied with what, how large the result is, and whether two formulas say the same. With that you translate between sums and matrices in both directions, read traces and norms, use the short notation of the physicists, and take apart the formula behind today's language models. The paper is GloVe, and one of its extra steps turns out not to be extra at all."
level: Advanced
time: 4 h
math: true
prereqs:
  - /math/linear-algebra/matrix-multiplication/
  - /math/linear-algebra/the-singular-value-decomposition/
  - /math/advanced-algebra/sum-and-product-notation/
next:
  - /math/linear-algebra/mixed-practice/
---

## The problem

In spring three gardeners of a village swap young plants. Somebody writes down how many pots each has given to each:

| from / to | Kim | Lou | Noa |
| --- | --- | --- | --- |
| Kim | 0 | 2 | 1 |
| Lou | 3 | 0 | 4 |
| Noa | 1 | 0 | 0 |

A friend of formulas has been asked to evaluate this. The next day four sums stand on the board of the community hall:

$$\begin{aligned} &\sum_j a_{ij} & &\sum_i a_{ij} \\[4pt] &\sum_{i,j}a_{ij}a_{ji} & &\sum_{i,j}a_{ij}a_{ij} \end{aligned}$$

"What is that?" asks Kim. "All the same," says Lou. "Sums of a."

They are four quite different things. The first is a list: how much each has given. The second, beside it, is a list too: how much each has received. The third is a single number that says how much giving was returned. And the fourth is a number that hardly anybody at a plant swap would want to know.

Papers are full of such lines. In the same paper, two pages later, the same thing stands there without any letters, as $$A\mathbf 1$$ or $$\operatorname{tr}(A^2)$$, and nobody tells you that it is the same.

**How do you see from the letters alone what is multiplied with what? How large is the result? And how do you find out whether two formulas say the same?**

You have met all the mathematics already. This lesson is about reading.

## Building the idea

### Step 1: Two kinds of letters

Look at the first sum: $$\sum_j a_{ij}$$. It contains two small letters, and they play different roles.

- **j is used up.** You let it run over all three people and add. In the result there is no j any more. It is called a **summed index**. You could also call it k, and nothing would change.
- **i is left over.** For each i you get a number of its own. It is called a **free index**.

So write it out: for i = Kim you get 0 + 2 + 1 = 3, for Lou 7, for Noa 1. The result is a list with one place for each i.

> **The free letters tell the shape of the result. None: a number. One: a list. Two: a table.**

This is the first thing to do with any formula. *Before you calculate, before you even understand it: cross out the summed letters and count what is left.*

- $$\sum_i a_{ij}$$ leaves j: a list, one number for each receiver. (4, 2, 5).
- $$\sum_{i,j}a_{ij}a_{ji}$$ leaves nothing: a number. The product a₁₂ · a₂₁ says: Kim gave Lou 2 and got 3 back. Every pair appears twice, so 2 · (2 · 3 + 1 · 1 + 4 · 0) = 14.
- $$\sum_{i,j}a_{ij}a_{ij}$$ leaves nothing either. It is the sum of all squares: 4 + 1 + 9 + 16 + 1 = 31. *Only the order of two letters has changed, and it is a different question.*

**The second check costs nothing:** on both sides of an equals sign the free letters must be the same. $$y_i = \sum_j a_{ij}x_j$$ can be right. $$y_i = \sum_i a_{ij}x_j$$ is nonsense, since the left side asks for an i, and the right side has used it up.

### Step 2: From letters to matrices

Now the translation. The product of two matrices was defined in lesson 12.5: entry (i, j) of AB is

$$(AB)_{ij} = \sum_k a_{ik}b_{kj}$$

Look at the letters in their order: i **k k** j. *The two k stand next to each other.* The sum over neighbours is what a matrix product does, and it swallows the k. What remains is i j.

> **A letter that is summed and stands twice side by side disappears into a matrix product.**

If they do not stand side by side, turn a table round. $$(A^{\mathsf T})_{ki} = a_{ik}$$: *the transpose swaps the two letters.*

Take $$\sum_k a_{ki}b_{kj}$$. The order is k i k j. Swap the letters of the first: i k k j. So it is $$A^{\mathsf T}B$$.

Take $$\sum_j a_{ij}x_j$$. The order is i j j. A list has one letter. So it is A**x**, with the free letter i ✓.

Here is the dictionary. You need not learn it. Each line is made by pushing letters together.

| letters | matrices | in words |
| --- | --- | --- |
| $$\sum_i x_iy_i$$ | $$\mathbf x^{\mathsf T}\mathbf y$$ | dot product, a number |
| $$x_iy_j$$ | $$\mathbf x\mathbf y^{\mathsf T}$$ | all products, a table |
| $$\sum_j a_{ij}x_j$$ | $$A\mathbf x$$ | mixes the columns |
| $$\sum_i y_ia_{ij}$$ | $$A^{\mathsf T}\mathbf y$$ | mixes the rows |
| $$\sum_{i,j}y_ia_{ij}x_j$$ | $$\mathbf y^{\mathsf T}A\mathbf x$$ | a number |
| $$\sum_j a_{ij}$$ | $$A\mathbf 1$$ | sums of the rows |
| $$d_ia_{ij}$$ | $$\operatorname{diag}(\mathbf d)\,A$$ | row i times $$d_i$$ |
| $$a_{ij}d_j$$ | $$A\operatorname{diag}(\mathbf d)$$ | column j times $$d_j$$ |
| $$a_{ij}b_{ij}$$ | $$A \circ B$$ | place by place |

(**1** is the list of ones.) The last line is the **Hadamard product**. It has *no* sum: both letters are free on both sides. It is quite another thing than AB, and in programs both are often written with a star.

So two of the four sums on the board are already short: A**1** and $$A^{\mathsf T}\mathbf 1$$. The two others wait for Step 4.

{% include figure.html name="mf-routes" caption="Which numbers meet? The same two tables, three ways to place the letters. The marked row or column of A is multiplied with the marked row or column of B." %}

### Step 3: From matrices to letters

The other direction is purely mechanical. Give every factor two letters. Neighbours get the same letter where they touch, the outer letters are free, and all the inner ones are summed:

$$(ABC)_{ij} = \sum_{k,l}a_{ik}b_{kl}c_{lj}$$

For a transposed factor swap its two letters:

$$(A^{\mathsf T}BC^{\mathsf T})_{ij} = \sum_{k,l}a_{ki}b_{kl}c_{jl}$$

*Every letter has a story.* In the swap $$(A^2)_{ij} = \sum_k a_{ik}a_{kj}$$ asks: who gave to somebody who gave to j? The k is the person in the middle. If you read a formula and give every letter such a story, "over all persons k in the middle", you will seldom be lost.

Why bother with letters at all if the matrices are shorter? Because *with letters you work with plain numbers.* They may be swapped, bracketed and pulled out of sums as you like. $$a_{ik}b_{kj} = b_{kj}a_{ik}$$ is always true, although AB = BA is not. So if you are stuck in a proof with matrices, go to letters, sort, and come back.

### Step 4: The trace is a round trip

The sum of the diagonal, $$\operatorname{tr}A = \sum_i a_{ii}$$, uses the same letter twice in *one* factor. What is it good for? Take a product:

$$\operatorname{tr}(AB) = \sum_i(AB)_{ii} = \sum_{i,k}a_{ik}b_{ki}$$

Follow the letters: from i to k, and from k back to i. *A round trip.* So the third sum on the board is $$\operatorname{tr}(A^2)$$: pots that went out and pots that came back.

Now a picture that proves something. From three villages there are cycle paths to two lakes. $$a_{ik}$$ is the number of paths from village i to lake k. Other, downhill paths lead back: $$b_{ki}$$ from lake k to village i. How many round tours are there?

- Somebody who lives in the villages counts: start in village i, any lake, back to i. Then add over the villages. That is tr(AB), from a table with 3 rows.
- Somebody who lives at the lakes counts: start at lake k, any village, back to k. That is tr(BA), from a table with 2 rows.

*It is the same tours.* On a round trip it does not matter where you say that it starts. In the drawing below, 3 + 1 + 2 tours begin in the villages and 4 + 2 at the lakes, six in both cases.

> **tr(AB) = tr(BA), even if the two products have different sizes. In a longer product you may move the last factor to the front: tr(ABC) = tr(CAB) = tr(BCA).**

{% include figure.html name="mf-tours" caption="Three villages, two lakes, paths up and dashed paths down. The numbers say how many round tours begin at each place." %}

But only in a circle. tr(ABC) and tr(ACB) are tours through other stations, and they are different in general.

Three uses appear in nearly every paper:

- *A number is its own trace.* So $$\mathbf x^{\mathsf T}A\mathbf x = \operatorname{tr}(\mathbf x^{\mathsf T}A\mathbf x) = \operatorname{tr}(A\,\mathbf x\mathbf x^{\mathsf T})$$. The **x** have come together. If you now average over many **x**, you can pull the average inside.
- *The sum of all squares:* $$\sum_{i,j}a_{ij}a_{ij} = \operatorname{tr}(A^{\mathsf T}A)$$. That was the fourth sum on the board. More generally $$\operatorname{tr}(A^{\mathsf T}B) = \sum_{i,j}a_{ij}b_{ij}$$ is the dot product of two tables.
- *Change of net:* $$\operatorname{tr}(P^{-1}AP) = \operatorname{tr}(APP^{-1}) = \operatorname{tr}A$$. Lesson 12.10 needed a paragraph for that. Now it is one line. Take a full net of eigenvectors for P, and $$P^{-1}AP$$ is the table D with the eigenvalues on its diagonal (lesson 12.12). So the trace is also the sum of the eigenvalues.

### Step 5: Bars, single and double

Papers write lengths with double bars and hang a small sign on them. The sign decides.

| sign | how to calculate it | for (3, −4, 12) |
| --- | --- | --- |
| $$\lVert\mathbf x\rVert_2$$ | root of the sum of squares | 13 |
| $$\lVert\mathbf x\rVert_1$$ | sum of the sizes | 19 |
| $$\lVert\mathbf x\rVert_\infty$$ | the largest size | 12 |
| $$\lVert\mathbf x\rVert_W^2$$ | $$\mathbf x^{\mathsf T}W\mathbf x$$ | depends on W |

(In the last line W must be positive definite, lesson 12.14. Otherwise some arrow would have a "square" that is 0 or negative.) Without a sign it is nearly always the first. For matrices there are three that you must keep apart. With the singular values σ (lesson 12.15):

| sign | name | value |
| --- | --- | --- |
| $$\lVert A\rVert_F$$ | Frobenius norm | $$\sqrt{\sigma_1^2 + \sigma_2^2 + \dots}$$ |
| $$\lVert A\rVert_2$$ or $$\lVert A\rVert$$ | **spectral norm** | σ₁, the largest stretch |
| $$\lVert A\rVert_*$$ | **nuclear norm** | σ₁ + σ₂ + … |

*The trap:* a small 2 means the root of the squares for an arrow, but the largest stretch for a table. Two different things with the same sign.

What do they want to tell you? A 1 or a star under a sum that is made small usually means: "we want many zeros", in the list or among the σ. A 2 with a square means: "we want nothing large". An ∞ means: "the worst place counts".

*Why does the 1 make zeros?* Move a number from 0 to 0.01. Under the 1 this costs 0.01. Under the square it costs only 0.0001, a hundred times less. So with the square it nearly always pays to leave 0 a little. With the 1 it pays only if something else gains more than the price, and so many numbers stay exactly at 0.

### Step 6: The sums disappear

Einstein had to write a great many of these sums. In 1916, in his large paper on general relativity, he left out the Σ, with one rule:

> **A letter that appears twice in a product is summed. A letter that appears once is free.**

This is the **summation convention**. Then $$y_i = a_{ij}x_j$$ is the product A**x**, $$a_{ii}$$ is the trace, and $$a_{ij}b_{jk}c_{ki}$$ is tr(ABC). You will meet it in mechanics, in electricity and in the theory of relativity. (There the letters stand partly above and partly below. The rule is the same: one above and one below are summed.)

*Three times is forbidden.* $$w_ir_ir_i$$ has no meaning in this notation, since nobody knows which two belong together. If you want $$\sum_i w_ir_i^2$$, you must write the Σ, or use a diagonal matrix: $$\mathbf r^{\mathsf T}\operatorname{diag}(\mathbf w)\,\mathbf r$$.

*And three lines of the dictionary in Step 2 change their meaning.* There $$a_{ij}b_{ij}$$ was a table, place by place. With the convention it is a single number, the sum of all these products. And $$d_ia_{ij}$$ was row i times $$d_i$$. Now it is the list $$A^{\mathsf T}\mathbf d$$. So find out first whether a paper uses the convention. It usually says so in one sentence near the beginning.

Two helpers go with it.

*The* **Kronecker delta** $$\delta_{ij}$$ *is 1 if i = j, and 0 otherwise.* It is the matrix I in letters. In a sum it does one thing only: it renames a letter. $$\delta_{ij}x_j = x_i$$. So you can cross it out as soon as one of its letters is summed. And $$\delta_{ii}$$ is n, not 1.

*The sign symbol* $$\varepsilon_{ijk}$$ is 1 for (1, 2, 3), (2, 3, 1), (3, 1, 2), it is −1 for the three other orders, and 0 if two letters are equal. With it the cross product is $$(\mathbf a\times\mathbf b)_i = \varepsilon_{ijk}a_jb_k$$, and the determinant of three arrows is $$\varepsilon_{ijk}a_ib_jc_k$$.

### Step 7: A famous formula, taken apart

In the lab of Stage 6 you have met the paper "Attention Is All You Need". Its main formula is behind nearly every language model of today:

$$\operatorname{Attention}(Q, K, V) = \operatorname{softmax}\Big(\frac{QK^{\mathsf T}}{\sqrt{d_k}}\Big)V$$

*First the shapes.* The authors pack their "queries", "keys" and "values" as rows. So Q has n rows and $$d_k$$ columns, K has m rows and $$d_k$$ columns, V has m rows and d columns. Then $$QK^{\mathsf T}$$ is n by m, and the result n by d. *One row for each query.* Nothing else would fit.

*Then the letters.* Give each one a story: i is a query, j a key, c one of the $$d_k$$ features, a one of the d features of a value.

$$s_{ij} = \frac1{\sqrt{d_k}}\sum_c q_{ic}k_{jc} \qquad z_{ia} = \sum_j p_{ij}v_{ja}$$

In between stands "softmax", and here the formula keeps something from you. Softmax makes shares out of numbers: take e to the power of each and divide by the sum. *Over which letter do you sum?* The formula does not say. The words around it do: for each query, the weights over all keys make 1. So

$$p_{ij} = \frac{e^{s_{ij}}}{\sum_l e^{s_{il}}}$$

The sum runs over the second letter, along the row. Now read the whole thing aloud: *for each query i, compare it with every key j. Turn the results into shares. Mix the values with these shares.* That is all. Example 2 calculates it by hand.

Now try the letters yourself.

{% include viz.html type="function-plot" family="routes" caption="Two tables with three rows and columns. Choose a sum, and move the free letters i and j. The marked numbers meet, one pair for each k." %}

## Where the formula comes from

**Order does not matter in a sum over letters.** Everything in this lesson rests on two laws of school. *You may add in any order.* So $$\sum_i\sum_k = \sum_k\sum_i$$. (For finite tables always. For infinite sums lesson 11.1 has shown that care is needed.) *You may pull out what does not depend on the letter.* So $$\sum_j x_ia_{ij} = x_i\sum_j a_{ij}$$, but nothing with a j may leave the sum.

**The transpose of a product.** $$((AB)^{\mathsf T})_{ij} = (AB)_{ji} = \sum_k a_{jk}b_{ki}$$. Swap the two numbers, and turn both tables round: $$\sum_k(B^{\mathsf T})_{ik}(A^{\mathsf T})_{kj}$$. Now the k are neighbours, and it reads $$(B^{\mathsf T}\!A^{\mathsf T})_{ij}$$ ✓. *In letters you do not have to remember that the order is reversed. It happens by itself.*

**The trace of a product.** $$\operatorname{tr}(AB) = \sum_{i,k}a_{ik}b_{ki} = \sum_{k,i}b_{ki}a_{ik} = \operatorname{tr}(BA)$$ ✓. For three factors take BC as one of them.

**Two formulas are the same if their letters are.** Suppose you want to know whether $$\operatorname{tr}(A^{\mathsf T}BC)$$ and $$\sum_{i,j}a_{ij}(BC)_{ij}$$ agree. Write both in letters: $$\sum a_{ki}b_{kl}c_{li}$$ and $$\sum a_{ij}b_{il}c_{lj}$$. Rename in the second i to k and j to i. *They are the same sum.* Summed letters may be renamed freely, as long as no name is used twice. If no renaming helps, test with a small table of numbers. A single difference is enough to refute it.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Three questions to every formula. Which letters are free? They tell the shape. Which letters are summed, and where do they stand? Side by side they make a product, apart you need a transpose. What is the story of each letter? If you have forgotten a rule, write out a table with two rows and two columns. It never takes longer than a minute.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: All distances at once

Somebody studies a colony of swifts and has measured where the nests are on a wall, in metres. The nests are the rows of a table X:

$$X = \begin{pmatrix} 1 & 2 \\ 4 & 6 \\ -2 & 6 \end{pmatrix}$$

They need the squared distance between every two nests. A handbook says, without any explanation:

$$D = \mathbf r\mathbf 1^{\mathsf T} + \mathbf 1\mathbf r^{\mathsf T} - 2XX^{\mathsf T} \qquad r_i = \sum_a x_{ia}^2$$

**Asked.** Is that right? What does each part do? And can you trust it?

**Plan.** First the shapes. Then everything in letters. Then the numbers.

**Work.** *Shapes.* There are n nests with 2 numbers each. X is n by 2, so $$XX^{\mathsf T}$$ is n by n ✓. **r** is a list of n numbers and **1** too, so $$\mathbf r\mathbf 1^{\mathsf T}$$ is n by n ✓. The three parts may be added.

*Letters.* i and j are nests, a is a direction. What we want is

$$\begin{aligned} D_{ij} &= \sum_a(x_{ia} - x_{ja})^2 \\ &= \sum_a x_{ia}^2 + \sum_a x_{ja}^2 - 2\sum_a x_{ia}x_{ja} \end{aligned}$$

Now translate each part. The first is $$r_i$$. It has only an i, but we need a table. *A letter that is missing is filled up with ones:* $$r_i = r_i \cdot 1_j$$, and that is $$\mathbf r\mathbf 1^{\mathsf T}$$, a table with equal numbers in each row. The second is $$1_ir_j$$, so $$\mathbf 1\mathbf r^{\mathsf T}$$. In the third the order is i a j a. Swap the second factor, and the a are neighbours: $$XX^{\mathsf T}$$ ✓. *The handbook is right.*

*Numbers.* **r** = (1 + 4, 16 + 36, 4 + 36) = (5, 52, 40), and

$$XX^{\mathsf T} = \begin{pmatrix} 5 & 16 & 10 \\ 16 & 52 & 28 \\ 10 & 28 & 40 \end{pmatrix}$$

Nests 1 and 2: 5 + 52 − 32 = 25. Nests 1 and 3: 5 + 40 − 20 = 25. Nests 2 and 3: 52 + 40 − 56 = 36. So the distances are 5, 5 and 6 metres. The diagonal is 0 everywhere ✓.

**Close.** *Check directly:* from (4, 6) to (−2, 6) it is 6 ✓.

*Can you trust it?* As a formula, yes. In a computer, not always. Suppose the nests are not measured from the corner of the wall, but in the coordinates of the land survey, with numbers such as 5,200,000 metres. The squares are then about 27,000,000,000,000. A program that keeps only seven digits knows such a square to about a million, and you subtract two of them to get 25. *Nothing right remains.* Lesson 8.3 has shown this trap: the difference of two nearly equal numbers. *The cure:* subtract the mean of the nests first. Distances do not change if you shift everything, but the squares become small.

The formula on paper and the formula in the machine are two things. Matrix notation does not tell you which numbers are nearly equal.

### Example 2: Your move. Three holiday homes and two guests

An agency has three holiday homes and compares them with the wishes of its guests. Four features count: sea, quiet, garden, town. Each guest has a row in Q, each home a row in K:

$$\begin{aligned} Q &= \begin{pmatrix} 1 & 2 & 0 & 1 \\ 0 & 0 & 2 & 1 \end{pmatrix} \\[4pt] K &= \begin{pmatrix} 0 & 0 & 1 & 0 \\ 0 & 1 & 1 & 0 \\ 2 & 1 & 0 & 0 \end{pmatrix} \end{aligned}$$

The table V says for each home the price per night in euros and the minutes on foot to the beach: (60, 30), (90, 10), (120, 2). The agency wants to say to each guest: "You should reckon with about this price and this walk." It uses the attention formula of Step 7.

- (a) Write down the shapes, from $$QK^{\mathsf T}$$ to the result. What does the row and what does the column of each table stand for?
- (b) Calculate $$S = QK^{\mathsf T}/\sqrt4$$.
- (c) Turn each row into shares with softmax.
- (d) Calculate the result Z = PV. Read it.
- (e) A trainee applies softmax to the columns of S. How do you notice it without knowing the right result?
- (f) The agency sorts its homes in another order. K and V change. Does Z change? Prove it with letters.
- (g) Why the root of $$d_k$$? What would happen to the shares if all numbers in S were ten times as large?

<details class="check" markdown="1">
<summary>Part (a): the shapes</summary>

Q is 2 by 4 (guest, feature), K is 3 by 4 (home, feature), so $$QK^{\mathsf T}$$ is 2 by 3 (guest, home). V is 3 by 2 (home, fact). So Z is 2 by 2 (guest, fact). *The features and the homes are used up. Guests and facts are left over.*

</details>

<details class="check" markdown="1">
<summary>Part (b): the scores</summary>

Guest 1 with the three homes: 0, 2, 2 + 2 = 4. Guest 2: 2, 2, 0. Halve them:

$$S = \begin{pmatrix} 0 & 1 & 2 \\ 1 & 1 & 0 \end{pmatrix}$$

</details>

<details class="check" markdown="1">
<summary>Part (c): the shares</summary>

e⁰ = 1, e¹ = 2.718, e² = 7.389. Row 1 adds up to 11.107, row 2 to 6.437:

$$P = \begin{pmatrix} 0.090 & 0.245 & 0.665 \\ 0.422 & 0.422 & 0.155 \end{pmatrix}$$

Each row makes 1, up to the rounding ✓.

</details>

<details class="check" markdown="1">
<summary>Part (d): the result</summary>

Guest 1, price: 0.090 · 60 + 0.245 · 90 + 0.665 · 120 = 5.4 + 22.1 + 79.8 = 107 euros. Walk: 2.7 + 2.45 + 1.33 = 6.5 minutes. Guest 2: 25.3 + 38.0 + 18.6 = 82 euros and 12.7 + 4.2 + 0.3 = 17 minutes.

$$Z \approx \begin{pmatrix} 107 & 6.5 \\ 82 & 17 \end{pmatrix}$$

{% include figure.html name="mf-homes" caption="Price and walk of the three homes. The answer for each guest is a mixture, so it lies inside the triangle, nearest to the homes that suit them." %}

Guest 1 wants sea and quiet, and gets mostly the values of the third home. Guest 2 wants a garden, and gets mostly a mixture of the first two. *Each row of Z is a weighted mean of the rows of V.* So it can never lie outside of what the homes offer.

</details>

<details class="check" markdown="1">
<summary>Part (e): the wrong direction</summary>

Along the columns the shares of the first row are 0.27, 0.5 and 0.88. *They add up to 1.65.* Guest 1 would then have to pay 167 euros, more than the most expensive home costs. A mean that lies outside of all its values is no mean. The shapes do not warn you here, but this test does.

</details>

<details class="check" markdown="1">
<summary>Part (f): another order</summary>

$$z_{ia} = \sum_j p_{ij}v_{ja}$$. The letter j is summed. If you number the homes in another way, the same products are added in another order. The same holds for the sum over l below the fraction in $$p_{ij}$$. *So Z does not change.*

In a language model the "homes" are the words of a sentence. So the formula by itself does not know the order of the words. "Dog bites man" and "man bites dog" would be the same for it. That is why the position has to be added separately, with the rotating clocks of the lab in Stage 6.

</details>

<details class="check" markdown="1">
<summary>Part (g): why the root?</summary>

Ten times as large: row 1 is 0, 10, 20. The shares are then 0.000, 0.000 and 1.000. *One takes all.* The guest gets only the best home, and small changes of the wishes change nothing at all. Then there is no slope along which the model could learn.

A dot product of $$d_k$$ random numbers of size 1 has the typical size $$\sqrt{d_k}$$ (lesson 12.2, Problem 12). With 64 features that is 8. *Dividing by the root brings the scores back to the size 1.*

</details>

### Example 3: Off the usual path. The average of the averages

A bus company has three lines. The report says how many of their trips were late:

| line | trips | late |
| --- | --- | --- |
| night | 10 | 40 % |
| main | 200 | 10 % |
| ring | 90 | 10 % |

**The wrong turn.** "How many are late altogether? I take the average," says the new manager: (40 + 10 + 10)/3 = **20 per cent**. The local paper writes that every fifth bus is late. In a second meeting somebody wants to be careful and uses a formula. "The number of late buses is $$\sum_i n_ip_i$$. So I add up all trips, I add up all shares, multiply, and divide by 3 because there are three lines":

$$\frac13\sum_i n_i\cdot\sum_i p_i = \frac{300\cdot0.6}3 = 60$$

60 of 300 is 20 per cent again. "You see, it is confirmed."

**What went wrong.** Count it. Late were 0.4 · 10 = 4 night buses, 20 on the main line and 9 on the ring, together 33. That is **11 per cent**, about half.

{% include figure.html name="mf-buses" caption="Width: the trips of a line. Height: the share that was late. The late trips are the shaded area. The average of the three heights takes no notice of the widths." %}

The formula was right at first: $$\sum_i n_ip_i$$. *The letter i stands on both factors and ties them together:* these trips have this share. Then the sum was torn into two sums. In each of them there is an i, but they are two different ones, running independently. $$\sum_i n_i\cdot\sum_i p_i$$ really means $$\sum_i\sum_j n_ip_j$$: every line's trips with every line's share, nine products in place of three. The night bus has given its 40 per cent to all 300 trips.

And why did the two wrong ways confirm each other? *Because they are the same mistake twice.*

**How to notice.** Three signs. *A letter used by two sums at once.* As soon as you see $$\sum_i\dots\sum_i$$, rename one of them. Then you see what is really there. *A test with an extreme case:* let the night line have only one trip. The true share must then be nearly 10 per cent, the wrong formula says 20 still. *A share of what?* Before you average shares, ask how large the group behind each one is. If the groups differ, each share needs its group as a weight.

**The right way.** In letters and in matrices:

$$\text{share} = \frac{\sum_i n_ip_i}{\sum_i n_i} = \frac{\mathbf n^{\mathsf T}\mathbf p}{\mathbf n^{\mathsf T}\mathbf 1} = \frac{33}{300}$$

*A factor may be pulled out of a sum only if it does not contain the letter of the sum.* With two different letters tearing apart is allowed: $$\sum_i\sum_j a_ib_j = \sum_i a_i\cdot\sum_j b_j$$. With one letter it is not.

**Close.** When is the simple average right after all? If all $$n_i$$ are equal, or if the shares have nothing to do with the sizes of the groups. In general

$$\begin{aligned} &\frac13\sum_i n_ip_i - \bar n\,\bar p \\ &\quad = \frac13\sum_i(n_i - \bar n)(p_i - \bar p) \end{aligned}$$

with the means $$\bar n$$ and $$\bar p$$. *What is missing is the mean of the products of the deviations.* Here the left side is 11 − 20 = −9 late trips per line. It is negative, because the small line is the late one. In Stage 14 it gets the name *covariance*. And this mistake is made not only with buses: average marks of classes of different sizes, unemployment of districts, the reviews of a shop.

## What people get wrong

**Squaring a sum with one letter.** $$\big(\sum_i x_i\big)^2$$ becomes $$\sum_i x_i^2$$. For (1, 2) that is 9 against 5. *How to notice:* the square needs a second letter: $$\sum_i\sum_j x_ix_j$$. The mixed products i ≠ j are missing.

**Overlooking the transpose in a square table.** $$\sum_i x_ia_{ij}$$ is read as A**x**. With a square A the shapes fit, and no program complains. *How to notice:* write the letters in a row, i i j. The **x** stands on the left. Or test with a table that is not square, for example with 2 rows and 3 columns.

**Taking place by place for a product.** exp, log, a square, a bar: does the paper mean each entry or the whole matrix? $$\log X$$ in the paper below means each entry. $$e^A$$ in the theory of differential equations does not. *How to notice:* look for a sentence that says "elementwise". If there is none, put in a table with two rows and see which reading makes sense.

**Exchanging two neighbours in a trace.** tr(ABC) = tr(BCA) is right, tr(ABC) = tr(BAC) is wrong. *How to notice:* write the letters on a circle. You may turn the circle, but not swap two stones on it. (With only two factors both are the same. With three symmetric ones it is right as well, since the tour may then be run backwards.)

**Not asking what a row is.** Some papers put each person, word or point into a row, others into a column. Then $$X^{\mathsf T}X$$ and $$XX^{\mathsf T}$$ exchange their meaning: one compares features, the other compares people. *How to notice:* look for the shape in the text, such as "X ∈ ℝⁿˣᵈ". If none is given, find a product in which only one reading fits.

**Believing that equal traces mean equal tables.** $$\operatorname{tr}(AX) = \operatorname{tr}(BX)$$ for *one* X says little. If it holds for *all* X, then A = B. *How to notice:* look for the word "all". (Take for X a table with a single 1, and you pick out a single entry.)

**Confusing the two norms with a 2.** $$\lVert\mathbf x\rVert_2$$ is the root of the squares, $$\lVert A\rVert_2$$ is σ₁. *How to notice:* bold small letter or capital letter?

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** For each line: which letters are summed, which are free, and what shape has the result? Two of the lines are nonsense. Which?

- (a) $$\sum_{j,k}a_{ij}b_{jk}c_k$$
- (b) $$\sum_{i,j}a_{ij}x_ix_j$$
- (c) $$y_i = \sum_i a_{ij}$$
- (d) $$c_{jk} = \sum_i a_{ij}b_{ik}$$
- (e) $$y_j = \sum_i a_{ij}x_j$$
- (f) $$s = \sum_j a_{ij}b_j$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) j and k are summed, i is free: **a list**. (It is AB**c**.)

(b) Both are summed: **a number**. (It is $$\mathbf x^{\mathsf T}A\mathbf x$$.)

(c) **Nonsense.** The left side has a free i. On the right i is used up, and j is left over.

(d) i is summed, j and k are free on both sides: **a table**. (It is $$A^{\mathsf T}B$$.)

(e) i is summed, j is free on both sides: **a list**. *This one looks like A**x** and is something else.* $$x_j$$ does not depend on i, so it may be pulled out: the sum of column j times its own $$x_j$$.

(f) **Nonsense.** The left side promises a number, but on the right i is free. The result would be a list.

**Check.** (e) A = I and **x** = (5, 7): column sums are 1, so (5, 7). For A with the rows (1, 1), (1, 1) it is (10, 14), while A**x** = (12, 12) ✓ different.

**Answer:** (a) list, (b) number, (d) table, (e) list. Nonsense: (c) and (f).

</details>

**2.** Write with matrices, without any letters below.

- (a) $$\sum_k a_{ik}b_{jk}$$
- (b) $$\sum_k a_{ki}x_k$$
- (c) $$\sum_{j,k}x_ja_{kj}b_{ki}$$
- (d) $$\sum_k a_{ik}d_kb_{kj}$$
- (e) $$\sum_{i,j,k}a_{ij}b_{jk}c_{ik}$$
- (f) $$\sum_j a_{ij}b_{ij}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) i k j k. Swap the second: **$$AB^{\mathsf T}$$**.

(b) k i k. The **x** at the end must touch the k, so swap the letters of A: **$$A^{\mathsf T}\mathbf x$$**.

(c) The free letter is i, so start there: i k k j j is $$b_{ki}$$ swapped, then $$a_{kj}$$, then $$x_j$$. **$$B^{\mathsf T}A\mathbf x$$**. *The order in the formula was no help at all. The letters were.*

(d) k appears three times. The $$d_k$$ in the middle is a diagonal matrix: **$$A\operatorname{diag}(\mathbf d)\,B$$**.

(e) i j j k and then i k. Swap c: i j j k k i. A closed tour: **$$\operatorname{tr}(ABC^{\mathsf T})$$**.

(f) Only j is summed, i is free and stands on both. That is row i of A times row i of B: the diagonal of $$AB^{\mathsf T}$$, or (A ∘ B)**1**. *There is no way to write this as a simple product,* since i is not summed and yet stands twice.

**Check.** (f) With A = B = rows (1, 2), (3, 4) you get 5 and 25. $$AA^{\mathsf T}$$ has the diagonal 5, 25 ✓.

**Answer:** (a) $$AB^{\mathsf T}$$ (b) $$A^{\mathsf T}\mathbf x$$ (c) $$B^{\mathsf T}A\mathbf x$$ (d) $$A\operatorname{diag}(\mathbf d)B$$ (e) $$\operatorname{tr}(ABC^{\mathsf T})$$ (f) diagonal of $$AB^{\mathsf T}$$.

</details>

**3.** Now the other way. Write with letters.

- (a) Entry (i, j) of $$AB^{\mathsf T}C$$
- (b) $$\lVert A\mathbf x - \mathbf b\rVert^2$$
- (c) $$\operatorname{tr}(A^{\mathsf T}BA)$$
- (d) Entry i of $$\big(I - \tfrac1n\mathbf 1\mathbf 1^{\mathsf T}\big)\mathbf x$$. What does this matrix do?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\sum_{k,l}a_{ik}b_{lk}c_{lj}$$.

(b) $$\sum_i\big(\sum_j a_{ij}x_j - b_i\big)^2$$. *The outer letter i counts the measurements, the inner one j the unknowns.* If you multiply out the square, the inner sum needs a second letter: $$\sum_i\sum_j\sum_k a_{ij}x_ja_{ik}x_k - \dots$$

(c) $$\sum_{i,k,l}a_{ki}b_{kl}a_{li}$$.

(d) $$\sum_j\big(\delta_{ij} - \tfrac1n\big)x_j = x_i - \tfrac1n\sum_j x_j$$. It **subtracts the mean**. The δ renames j to i, and the $$\tfrac1n$$ makes the mean.

**Check.** (d) Twice subtracting the mean is the same as once, so the matrix must be its own square. $$\big(I - \tfrac1n\mathbf 1\mathbf 1^{\mathsf T}\big)^2 = I - \tfrac2n\mathbf 1\mathbf 1^{\mathsf T} + \tfrac1{n^2}\mathbf 1(\mathbf 1^{\mathsf T}\mathbf 1)\mathbf 1^{\mathsf T}$$, and $$\mathbf 1^{\mathsf T}\mathbf 1 = n$$ ✓.

**Answer:** As above. (d) It subtracts the mean.

</details>

**4.** True or false? All tables are square and of the same size. Give a reason or a counterexample.

- (a) tr(A + B) = tr A + tr B
- (b) tr(AB) = tr A · tr B
- (c) tr(ABC) = tr(CBA)
- (d) $$\mathbf x^{\mathsf T}A\mathbf y = \mathbf y^{\mathsf T}A^{\mathsf T}\mathbf x$$
- (e) $$\operatorname{tr}(A^{\mathsf T}A) = 0$$ only if A = 0
- (f) $$\operatorname{tr}(A^2) = 0$$ only if A = 0
- (g) If A is symmetric and B is skew ($$b_{ij} = -b_{ji}$$), then $$\sum_{i,j}a_{ij}b_{ij} = 0$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *True.* $$\sum_i(a_{ii} + b_{ii})$$ may be torn apart, since it is a sum and not a product.

(b) *False.* A = B = I with n = 2: 2 against 4.

(c) *False.* CBA is the same tour backwards, but with tables that lead forwards. Counterexample: A = rows (0, 1), (0, 0), B = rows (0, 0), (1, 0), C = rows (1, 0), (0, 0). AB = rows (1, 0), (0, 0), so tr(ABC) = 1. CB = 0, so tr(CBA) = 0.

(d) *True.* Both are $$\sum x_ia_{ij}y_j$$. A number is equal to its own transpose.

(e) *True.* It is the sum of the squares of all entries.

(f) *False.* A quarter turn has $$A^2 = -I$$ with the trace −2, so the sum can even be negative. The rows (0, 1), (0, 0) give 0.

(g) *True.* Swap the names of i and j: the sum S becomes $$\sum a_{ji}b_{ji} = \sum a_{ij}(-b_{ij}) = -S$$. So S = 0. *Renaming and comparing with yourself is one of the most used tricks in physics.*

**Check.** (g) A = rows (1, 2), (2, 5), B = rows (0, 3), (−3, 0): 6 − 6 = 0 ✓.

**Answer:** True: (a), (d), (e), (g). False: (b), (c), (f).

</details>

**5.** Norms.

- (a) Calculate the norms with 1, 2 and ∞ for (3, 0, −4) and for (3, 3, 3, 3).
- (b) Which of the three is always the largest, which the smallest? Why?
- (c) Let A have the rows (2, 2) and (−1, 1). Calculate the Frobenius norm, the spectral norm and the nuclear norm.
- (d) A paper says: "We minimise $$\lVert A\mathbf x - \mathbf b\rVert_2^2 + \mu\lVert\mathbf x\rVert_1$$." What do the authors want?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) (3, 0, −4): **7, 5, 4**. (3, 3, 3, 3): **12, 6, 3**.

(b) The 1 is the largest: the square of the sum of the sizes contains all squares *and* the mixed products. The ∞ is the smallest: the square of the largest entry is one of the squares. All three are equal if only one entry is not 0.

(c) $$A^{\mathsf T}\!A$$ has the rows (5, 3), (3, 5): λ = 8 and 2, so σ = 2.83 and 1.41. Frobenius √(8 + 2) = **3.16**, spectral **2.83**, nuclear **4.24**. *The same order as in (b), since these are the three norms of the list of the σ.*

(d) A good fit (first part) with **many numbers that are exactly 0** (second part). μ is the price: the larger it is, the more zeros there are, and the worse is the fit. With $$\lVert\mathbf x\rVert_2^2$$ it would be the ridge of lesson 12.13, which makes all numbers smaller but hardly ever exactly 0.

**Check.** (c) The squares of all entries: 4 + 4 + 1 + 1 = 10 ✓.

**Answer:** (a) 7, 5, 4 and 12, 6, 3. (b) 1-norm largest, ∞-norm smallest. (c) 3.16, 2.83, 4.24. (d) A good fit with many zeros.

</details>

### In the wild

**6.** *Who pecks whom?* Among hens there is a pecking order. For each pair one hen pecks the other, never the other way round. Somebody has watched five hens for a week. $$t_{ij} = 1$$ means: i pecks j. A pecks B, C and D. B pecks C, D and E. C pecks D and E. D pecks E. And E, the smallest, pecks A.

{% include figure.html name="mf-hens" caption="The pecking order of five hens. Each arrow points to the one that is pecked." %}

- (a) Write T. What is $$\sum_j t_{ij}$$, and what is $$t_{ij} + t_{ji}$$?
- (b) What does $$(T^2)_{ij}$$ count? What does $$\operatorname{tr}(T^3)$$ count?
- (c) A *circle* is three hens of which each pecks the next. How many are there? Use the trace.
- (d) There is a short way that needs only the scores $$s_i = \sum_j t_{ij}$$. Three hens form no circle exactly if one of them pecks the two others. Turn this into a formula and test it.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The rows are (0, 1, 1, 1, 0), (0, 0, 1, 1, 1), (0, 0, 0, 1, 1), (0, 0, 0, 0, 1), (1, 0, 0, 0, 0). The sums of the rows are the scores: **3, 3, 2, 1, 1**. And $$t_{ij} + t_{ji} = 1$$ for i ≠ j, since each pair is decided.

(b) $$\sum_k t_{ik}t_{kj}$$ counts the hens k with "i pecks k and k pecks j". $$\sum t_{ij}t_{jk}t_{ki}$$ counts closed tours of three steps. *Each circle is counted three times,* once for every hen where you may start.

(c) Each circle must contain E and A, since without the arrow from E to A everything runs downwards. From A back to E in two steps: over B, C or D. So there are **3** circles, and $$\operatorname{tr}(T^3)$$ = 9. (The first row of T² is (0, 0, 1, 2, 3). The last column of T has ones for B, C and D, and zero elsewhere. The entry (1, 5) of T² is 3, and the way back from E to A is 1.)

(d) There are $$\binom53 = 10$$ groups of three. In a group without a circle exactly one hen pecks the two others. Hen i can choose its two victims in $$\binom{s_i}2$$ ways. So

$$\text{circles} = \binom n3 - \sum_i\binom{s_i}2$$

Here 10 − (3 + 3 + 1 + 0 + 0) = **3** ✓.

*You do not even have to know who pecks whom, only how many each one pecks.* The same formula is used for judging people who compare things in pairs. "A is better than B, B better than C, C better than A": many circles mean that the judge cannot tell the things apart.

**Check.** The scores add up to 10, the number of pairs ✓.

**Answer:** (a) Scores 3, 3, 2, 1, 1. (b) Two-step pecking, closed tours of three. (c) 3 circles, trace 9. (d) $$\binom n3 - \sum\binom{s_i}2$$.

</details>

**7.** *A map from distances alone.* You have only the squared distances of the three nests of Example 1, not their places:

$$D = \begin{pmatrix} 0 & 25 & 25 \\ 25 & 0 & 36 \\ 25 & 36 & 0 \end{pmatrix}$$

- (a) Let H = $$I - \tfrac1n\mathbf 1\mathbf 1^{\mathsf T}$$ (Problem 3). Show that H**1** = **0**. What remains of $$D = \mathbf r\mathbf 1^{\mathsf T} + \mathbf 1\mathbf r^{\mathsf T} - 2XX^{\mathsf T}$$ in HDH?
- (b) Calculate $$B = -\tfrac12HDH$$. (From each entry subtract the mean of its row and the mean of its column, then add the mean of all.)
- (c) Test that (2, −1, −1) and (0, 1, −1) are eigenvectors of B. Find the eigenvalues.
- (d) Build places for the nests from this and draw the map. Why can it not agree with the map in Example 1, and what is right about it all the same?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) H**1** = **1** − $$\tfrac1n\mathbf 1(\mathbf 1^{\mathsf T}\mathbf 1)$$ = **1** − **1** = **0**. (Subtract the mean from equal numbers, and nothing is left.) So $$H\mathbf 1\mathbf r^{\mathsf T}H = 0$$ and $$H\mathbf r\mathbf 1^{\mathsf T}H = 0$$. What remains is $$-2HXX^{\mathsf T}H = -2(HX)(HX)^{\mathsf T}$$. *HX are the places, measured from their mean.*

(b) Means of the rows: 50/3, 61/3, 61/3. Mean of all: 172/9. For example the first entry: 0 − 100/3 + 172/9 = −128/9, times −½ is 64/9. All together

$$B = \tfrac19\begin{pmatrix} 64 & -32 & -32 \\ -32 & 97 & -65 \\ -32 & -65 & 97 \end{pmatrix}$$

(c) B(2, −1, −1) = (192, −96, −96)/9 = $$\tfrac{32}3$$ · (2, −1, −1) ✓. B(0, 1, −1) = (0, 162, −162)/9 = 18 · (0, 1, −1) ✓. The third eigenvalue is 0, along **1**.

(d) By (a), B is $$ZZ^{\mathsf T}$$, if the rows of Z are the places. So look for a table Z with $$ZZ^{\mathsf T} = B$$. *Any such Z will do,* because the distances follow from B alone: $$d_{ij} = b_{ii} + b_{jj} - 2b_{ij}$$. The spectral theorem says B = $$\lambda_1\mathbf q_1\mathbf q_1^{\mathsf T} + \lambda_2\mathbf q_2\mathbf q_2^{\mathsf T}$$. So take $$\sqrt{\lambda_1}\,\mathbf q_1$$ and $$\sqrt{\lambda_2}\,\mathbf q_2$$ as the two columns of Z. With λ = 18: √18 · (0, 1, −1)/√2 = (0, 3, −3). With 32/3: √(32/3) · (2, −1, −1)/√6 = $$\tfrac43$$ · (2, −1, −1).

The nests lie at **(0, 8/3), (3, −4/3), (−3, −4/3)**: a triangle with the base 6 and the height 4 ✓.

{% include figure.html name="mf-map" caption="Left the nests on the wall, right the map from the distances alone. It hangs upside down, but every distance is right." %}

*The map may be shifted, turned or mirrored.* Distances do not know where north is. But every distance is right. In this way you get maps from travel times, from the similarity of languages, or from judgements such as "these two cheeses taste alike". With more points the eigenvalues tell you something in addition. If only two of them are clearly above 0, all the points fit on a sheet of paper. (For three points this is no news. Three points always do.)

**Check.** From (0, 8/3) to (3, −4/3): 9 + 16 = 25 ✓.

**Answer:** (b) As above. (c) 32/3 and 18. (d) For example (0, 8/3), (3, −4/3), (−3, −4/3).

</details>

**8.** *Heat between rooms.* Kitchen (1), hall (2) and bedroom (3) lie in a row. The number $$a_{ij} = a_{ji}$$ says how much heat goes through the wall between i and j for each degree of difference: $$a_{12} = 2$$, $$a_{23} = 1$$, $$a_{13} = 0$$. It is 22, 18 and 12 degrees.

- (a) Room i gains $$g_i = \sum_j a_{ij}(x_j - x_i)$$. Calculate **g**.
- (b) Write this as **g** = −L**x**. What is L in letters (with δ), and in numbers?
- (c) Show with letters that $$\mathbf x^{\mathsf T}L\mathbf x = \tfrac12\sum_{i,j}a_{ij}(x_i - x_j)^2$$. Test it.
- (d) What do you read off from this about the eigenvalues of L? Which **x** gives 0, and what does that mean?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Kitchen: 2 · (18 − 22) = −8. Hall: 2 · (22 − 18) + 1 · (12 − 18) = 2. Bedroom: 18 − 12 = 6. **g = (−8, 2, 6)**. The sum is 0: no heat gets lost.

(b) $$g_i = \sum_j a_{ij}x_j - x_i\sum_j a_{ij}$$. With $$s_i = \sum_j a_{ij}$$ this is −L**x** for $$l_{ij} = s_i\delta_{ij} - a_{ij}$$:

$$L = \begin{pmatrix} 2 & -2 & 0 \\ -2 & 3 & -1 \\ 0 & -1 & 1 \end{pmatrix}$$

(c) Multiply out the right side: $$\tfrac12\sum a_{ij}x_i^2 + \tfrac12\sum a_{ij}x_j^2 - \sum a_{ij}x_ix_j$$. The first two are equal. (Swap the names of i and j, and use $$a_{ij} = a_{ji}$$.) Together they make $$\sum_i s_ix_i^2$$. That is $$\sum_{i,j}x_i(s_i\delta_{ij} - a_{ij})x_j$$ ✓.

*Numbers:* 2 · 4² + 1 · 6² = 68. And −**x** · **g** = 176 − 36 − 72 = 68 ✓.

(d) The form is a sum of squares with factors that are not negative. So no eigenvalue is negative. It is 0 only if rooms with a common wall are equally warm. All rooms are connected, so **x** is a multiple of **1**: *everywhere the same temperature, and then nothing flows.* If a door were walled up so that the house fell into two parts, there would be two independent solutions. *The number of the eigenvalues 0 counts the parts of a net.*

The matrix L is called the Laplace matrix of the net. In lesson 12.8 it counted the ways to clear the snow. It also appears in circuits, in water pipes, in opinions among friends, and in the cutting of large networks into groups.

**Check.** (b) Each row of L adds up to 0 ✓.

**Answer:** (a) (−8, 2, 6). (b) $$l_{ij} = s_i\delta_{ij} - a_{ij}$$. (d) None negative, 0 only for equal temperatures.

</details>

**9.** *How hard is it to turn a drone?* The resistance of a body against turning is a table. For heavy points with the masses $$m_p$$ at the places $$\mathbf x^{(p)}$$, measured from the centre of gravity, a textbook writes

$$I_{ij} = \sum_p m_p\big(x^{(p)}_kx^{(p)}_k\,\delta_{ij} - x^{(p)}_ix^{(p)}_j\big)$$

with the summation convention for k. A drone carries nearly all its weight in four batteries: 2 kilograms each at (1, 1, 0) and (−1, −1, 0), and 1 kilogram each at (0, 0, 2) and (0, 0, −2), in decimetres.

- (a) Which letters are free? What does p do, and why does it need a Σ? Write the formula with matrices, for one point.
- (b) Calculate I.
- (c) The resistance for turning about an axis **n** (length 1) is $$n_iI_{ij}n_j$$. Show that this is the sum of mass times squared distance from the axis.
- (d) About which axis does the drone turn most easily, about which is it hardest?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) i and j are free, so it is a 3 by 3 table. k is summed by the convention: $$x_kx_k = \lvert\mathbf x\rvert^2$$. The letter p counts the batteries. It appears three times, so the convention would not know what to do, and the Σ must be written. For one point: $$m\,(\lvert\mathbf x\rvert^2I - \mathbf x\mathbf x^{\mathsf T})$$.

(b) The two batteries of 2 kilograms have $$\lvert\mathbf x\rvert^2 = 2$$ and give the same, together 4 · (2I − table of (1, 1, 0)). The two others have 4, together 2 · (4I − table of (0, 0, 2)):

$$\begin{aligned} I &= \begin{pmatrix} 4 & -4 & 0 \\ -4 & 4 & 0 \\ 0 & 0 & 8 \end{pmatrix} + \begin{pmatrix} 8 & 0 & 0 \\ 0 & 8 & 0 \\ 0 & 0 & 0 \end{pmatrix} \\[4pt] &= \begin{pmatrix} 12 & -4 & 0 \\ -4 & 12 & 0 \\ 0 & 0 & 8 \end{pmatrix} \end{aligned}$$

(c) $$n_i\big(\lvert\mathbf x\rvert^2\delta_{ij} - x_ix_j\big)n_j = \lvert\mathbf x\rvert^2n_in_i - (n_ix_i)(x_jn_j) = \lvert\mathbf x\rvert^2 - (\mathbf n\cdot\mathbf x)^2$$. By Pythagoras this is the square of the distance from the axis ✓. *The δ has turned $$n_in_j$$ into $$n_in_i = 1$$.*

(d) The eigenvectors: (1, −1, 0) with 12 + 4 = **16**, (1, 1, 0) with **8**, and (0, 0, 1) with **8**. Hardest about (1, −1, 0), where all four batteries lie far away. Easiest about (1, 1, 0) and (0, 0, 1), and about every axis in the plane between them, since both have the same value.

**Check.** About (1, 1, 0): the two heavy ones lie on the axis, the others at the distance 2: 2 · 1 · 4 = 8 ✓.

**Answer:** (a) i, j free, k summed. (b) As above. (d) Easiest 8, hardest 16.

</details>

**10.** *Why a mast is glued slanted.* A mast is made of planks that must be joined end to end. If the pull in the wood is described by the table S, then on a cut with the unit arrow **n** across it the force per area is

$$t_i = s_{ij}n_j$$

The mast is pulled along the x axis with 39 newtons per square millimetre, so only $$s_{11} = 39$$ is not 0. In the same unit, the glue holds a sideways push of 8, but a direct pull of only 2.

{% include figure.html name="mf-scarf" caption="Two ways to join two planks. The arrow n stands across the cut." %}

- (a) Read the formula: letters, shapes, matrix form.
- (b) A straight butt joint has **n** = (1, 0). What must the glue stand?
- (c) Boat builders cut a long slant of 1 to 8. The arrow across it is **n** = (1, 8)/√65. Find **t**, its part straight across the joint, $$n_is_{ij}n_j$$, and its part along the joint.
- (d) Does the joint hold? For a slant of 1 to m, find formulas for both parts.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) j is summed, i is free: **t** = S**n**, a list. The table takes the direction of the cut and gives the force on it.

(b) **t** = (39, 0), all of it straight across. The glue breaks at a twentieth of that.

(c) **t** = (39/√65, 0) = (4.84, 0). Across: 39 · n₁n₁ = 39/65 = **0.6**. Along: $$\sqrt{\lvert\mathbf t\rvert^2 - 0.6^2} = \sqrt{23.4 - 0.36}$$ = **4.8**.

(d) Yes: 0.6 is less than 2, and 4.8 less than 8. For 1 to m the arrow is (1, m)/√(1 + m²), so

$$\text{across} = \frac{s_{11}}{1 + m^2} \qquad \text{along} = \frac{m\,s_{11}}{1 + m^2}$$

*The slant makes the glued area about m times larger and turns the pull into a sideways push, which glue can stand much better.* The dangerous part falls with the square of m. That is why the old rule of the boat builders is 1 to 8 or more.

**Check.** 8 · 39/65 = 4.8 ✓.

**Answer:** (b) 39 straight across. (c) 0.6 across and 4.8 along. (d) It holds. $$s_{11}/(1 + m^2)$$ and $$m\,s_{11}/(1 + m^2)$$.

</details>

### Stretch

**11.** *The same number for a thousandth of the price.* All tables have 1,000 rows and columns.

- (a) A program calculates $$s = \sum_{i,j,k}y_ia_{ij}b_{jk}x_k$$ just as it stands there, with three loops. How many multiplications does it need? Find a way with about two million.
- (b) $$\operatorname{tr}(ABC)$$: the straight way needs ABC. How do you save half?
- (c) $$\sum_{i,j}(\mathbf u_i\cdot\mathbf v_j)^2$$ for 1,000 arrows **u** and 1,000 arrows **v**, each with 10 entries. With letters show that this is $$\operatorname{tr}(U^{\mathsf T}U\,V^{\mathsf T}V)$$, if the arrows are the rows of U and V. What do you save?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 10⁹ terms with three multiplications each: **3 · 10⁹**. Better: the letter k stands only on b and x, so do this sum first. $$(B\mathbf x)_j$$ costs 10⁶. Then $$(A(B\mathbf x))_i$$ costs 10⁶, and the last sum over i only 1,000. *Together about 2 · 10⁶.*

(b) You need only the diagonal. AB costs 10⁹. After that $$\sum_{i,k}(AB)_{ik}c_{ki}$$ is a sum place by place: 10⁶. The second big product falls away.

(c) $$\sum_{i,j}\big(\sum_a u_{ia}v_{ja}\big)^2$$. The square needs two letters: $$\sum_{i,j,a,b}u_{ia}v_{ja}u_{ib}v_{jb}$$. Sort: $$\sum_{a,b}\big(\sum_i u_{ia}u_{ib}\big)\big(\sum_j v_{jb}v_{ja}\big)$$ ✓. The brackets are entries (a, b) of $$U^{\mathsf T}U$$ and (b, a) of $$V^{\mathsf T}V$$, two tables of 10 by 10.

Directly: 10⁶ dot products with 10 multiplications, so about 10⁷. This way: twice 1,000 · 100, so about **2 · 10⁵**. *Fifty times less, and the million numbers in between need never be stored.*

**Check.** (c) With one entry per arrow: $$\sum_{i,j}u_i^2v_j^2 = \sum u_i^2\cdot\sum v_j^2$$ ✓.

**Answer:** (a) 3 · 10⁹ against 2 · 10⁶. (b) Only AB, then place by place. (c) 2 · 10⁵ in place of 10⁷.

</details>

**12.** *A table of tables.* A photo X is blurred along the columns by a table A and along the rows by a table B: $$Y = AXB^{\mathsf T}$$.

- (a) Write $$y_{ij}$$ with letters.
- (b) If you stack the columns of X into one long list, there must be *one* large matrix that makes the stacked Y out of the stacked X. What stands in the place that connects $$y_{ij}$$ with $$x_{kl}$$?
- (c) This large matrix is written B ⊗ A: put the whole table $$b_{jl}A$$ in place of each number $$b_{jl}$$. Write it for A with the rows (1, 2), (0, 1) and B with the rows (3, 0), (1, 1).
- (d) A photo has 1,000 rows and columns. How many numbers does B ⊗ A have, and how many do A and B have?
- (e) If A**u** = α**u** and B**w** = β**w**, find an eigenvector of B ⊗ A.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$y_{ij} = \sum_{k,l}a_{ik}x_{kl}b_{jl}$$.

(b) The factor in front of $$x_{kl}$$: **$$a_{ik}b_{jl}$$**.

(c) The block at (j, l) is $$b_{jl}A$$:

$$B \otimes A = \begin{pmatrix} 3 & 6 & 0 & 0 \\ 0 & 3 & 0 & 0 \\ 1 & 2 & 1 & 2 \\ 0 & 1 & 0 & 1 \end{pmatrix}$$

(d) The photo has 10⁶ numbers, so B ⊗ A has **10¹²**. A and B have **2 · 10⁶**. *Nobody ever writes the large one down. It is there for thinking, not for calculating.*

(e) Take the picture $$X = \mathbf u\mathbf w^{\mathsf T}$$. Then $$Y = A\mathbf u\,(B\mathbf w)^{\mathsf T} = \alpha\beta\,\mathbf u\mathbf w^{\mathsf T}$$. So the stacked $$\mathbf u\mathbf w^{\mathsf T}$$ is an eigenvector with the eigenvalue **αβ**.

⊗ is called the **Kronecker product**. You have seen it in the paper of lesson 12.10. If you meet it, ask for the letters: it only says "both tables, all products".

**Check.** (c) X with the rows (1, 0), (0, 0), stacked (1, 0, 0, 0), gives the first column (3, 0, 1, 0). Directly: $$AXB^{\mathsf T}$$ has the entries $$a_{i1}b_{j1}$$: (3, 1), (0, 0), stacked (3, 0, 1, 0) ✓.

**Answer:** (b) $$a_{ik}b_{jl}$$. (c) As above. (d) 10¹² against 2 · 10⁶. (e) Stacked $$\mathbf u\mathbf w^{\mathsf T}$$, eigenvalue αβ.

</details>

**13.** *Three short proofs.*

- (a) In quantum mechanics one needs two "tables" with AB − BA = I (up to a factor). Show that no tables of finite size can do that.
- (b) Let P be a projection, so P² = P. Show that tr P is the number of directions onto which it projects.
- (c) For the sign symbol the following holds: $$\varepsilon_{ijk}\varepsilon_{ilm} = \delta_{jl}\delta_{km} - \delta_{jm}\delta_{kl}$$. Convince yourself, and derive $$\mathbf a\times(\mathbf b\times\mathbf c) = \mathbf b\,(\mathbf a\cdot\mathbf c) - \mathbf c\,(\mathbf a\cdot\mathbf b)$$ from it.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Take the trace: tr(AB) − tr(BA) = 0. But tr I = n. *0 = n is impossible.* So the "tables" of quantum mechanics must have infinitely many rows, and there the trace need not exist. One line has decided about the size of a whole theory.

(b) From P² = P it follows that each eigenvalue has λ² = λ, so it is 0 or 1. Each arrow is **x** = P**x** + (**x** − P**x**), an eigenvector for 1 plus one for 0. So there is a full net of eigenvectors, and the trace is the sum of the eigenvalues: as many ones as there are directions that are kept. (The projection matrix of lesson 12.13 had the trace 2 for a line fit with two columns ✓.)

(c) On the left i is summed. If j = k or l = m, both sides are 0. If j ≠ k, only one i is left that is different from both. Then l and m must be the other two numbers, that is, the pair (l, m) is (j, k) or (k, j). In the first case both signs are equal, product +1. In the second they are opposite, −1. The right side says just this ✓.

Now $$\big(\mathbf a\times(\mathbf b\times\mathbf c)\big)_k = \varepsilon_{kij}a_i\varepsilon_{jlm}b_lc_m$$. Turn the circle in the first sign, so that j stands in front as in the second: $$\varepsilon_{jki}\varepsilon_{jlm} = \delta_{kl}\delta_{im} - \delta_{km}\delta_{il}$$. So

$$\begin{aligned} &(\delta_{kl}\delta_{im} - \delta_{km}\delta_{il})\,a_ib_lc_m \\ &\quad = b_k\,(a_ic_i) - c_k\,(a_ib_i) \end{aligned}$$

*Each δ renames one letter, and nothing else has to be thought about.* ✓

**Check.** (c) **a** = (1, 0, 0), **b** = (1, 0, 0), **c** = (0, 1, 0): **b** × **c** = (0, 0, 1), and **a** × that = (0, −1, 0). Right side: **b** · 0 − **c** · 1 = (0, −1, 0) ✓.

**Answer:** (a) 0 = n is impossible. (b) The eigenvalues are 0 and 1, and the trace counts the ones. (c) As above.

</details>

## In a paper

Jeffrey Pennington, Richard Socher, Christopher D. Manning, "GloVe: Global Vectors for Word Representation", Proceedings of EMNLP 2014, pages 1532 to 1543.

A computer reads six billion words and counts: how often does the word j stand near the word i? From this table of counts it is to find an arrow for each word, so that the arrows say something about the meaning. The authors want to find out which formula one *must* take for that. Their way leads through sums, a product, a logarithm and two extra numbers for each word. Every step can be followed with the tools of this lesson.

**The letters and their stories.** This is the whole notation:

> Let the matrix of word-word co-occurrence counts be denoted by X, whose entries $$X_{ij}$$ tabulate the number of times word j occurs in the context of word i.

- $$X_i = \sum_kX_{ik}$$ is the sum of a row: how many neighbours the word i has had altogether. *One letter means row sum, two letters mean entry.* The same capital letter is used for both.
- $$P_{ij} = X_{ij}/X_i$$ is a share: of all neighbours of i, how many are j?
- $$w_i$$ is the arrow for word i, with d numbers. $$\tilde w_k$$ is a second arrow, for word k when it plays the part of the neighbour. *The letter i does not pick out a number from the arrow. It picks out the arrow.*

**The idea.** A single share says little. Compare two:

| neighbour k | near ice | near steam | ratio |
| --- | --- | --- | --- |
| solid | 1.9 · 10⁻⁴ | 2.2 · 10⁻⁵ | 8.9 |
| gas | 6.6 · 10⁻⁵ | 7.8 · 10⁻⁴ | 0.085 |
| water | 3.0 · 10⁻³ | 2.2 · 10⁻³ | 1.36 |
| fashion | 1.7 · 10⁻⁵ | 1.8 · 10⁻⁵ | 0.96 |

*Only the ratio separates the words that matter from those that do not.* So the authors demand that the difference of two arrows gives the ratio:

$$F\big((w_i - w_j)^{\mathsf T}\tilde w_k\big) = \frac{P_{ik}}{P_{jk}} \qquad (3)$$

A difference shall become a quotient. You know which functions do that (lesson 4.1). They say it in the language of algebra:

> First, we require that F be a homomorphism between the groups (R, +) and (R>0, ×)

In plain words: F(a + b) = F(a) · F(b), so F(a − b) = F(a)/F(b). They take F = exp and arrive at

$$w_i^{\mathsf T}\tilde w_k = \log P_{ik} = \log X_{ik} - \log X_i \qquad (6)$$

**Count along.** Take the logarithm of the ratios. For solid: ln 8.9 = 2.19. For gas: ln 0.085 = −2.47. For water: 0.31, for fashion: −0.04. *These are the four dot products of one single arrow,* $$w_{\text{ice}} - w_{\text{steam}}$$, with the arrows of the four neighbours. It points towards *solid*, away from *gas*, and stands nearly at right angles to *fashion*.

{% include figure.html name="mf-ice" caption="The logarithm of the ratio for four neighbours. One arrow, from steam to ice, must have these dot products with their arrows." %}

**The last step.** The formula is not even-handed. For the counting it makes no difference which of two words is called "word" and which "neighbour": if j is near i, then i is near j. The authors put it like this:

> the distinction between a word and a context word is arbitrary and that we are free to exchange the two roles

But in (6) $$\log X_i$$ is there and no $$\log X_k$$. Their repair:

> However, this term is independent of k so it can be absorbed into a bias $$b_i$$ for $$w_i$$. Finally, adding an additional bias $$\tilde b_k$$ for $$\tilde w_k$$ restores the symmetry

$$w_i^{\mathsf T}\tilde w_k + b_i + \tilde b_k = \log X_{ik} \qquad (7)$$

This cannot be fulfilled for all pairs, and for pairs that never occur, the logarithm does not exist. So they minimise a weighted sum of squares, in which rare pairs count little and missing pairs not at all:

$$\begin{aligned} J = \sum_{i,j}f(X_{ij})\big(&w_i^{\mathsf T}\tilde w_j + b_i + \tilde b_j \\ &- \log X_{ij}\big)^2 \qquad (8) \end{aligned}$$

**Work it.** (a) Write (7) for all words at once, with matrices. If each arrow has d numbers, what rank can the left side have at most? (b) To compare with other methods they start from $$-\sum\log Q_{ij}$$, where the sum runs over all places in the text. They turn it into $$-\sum_{i,j}X_{ij}\log Q_{ij}$$ and then into $$-\sum_iX_i\sum_jP_{ij}\log Q_{ij}$$. Which law of sums is used in each step? (c) Let M be any invertible matrix. Replace W by WM and $$\tilde W$$ by $$\tilde W(M^{-1})^{\mathsf T}$$. What changes in (7)? What does this mean for "the seventh number in the arrow of *ice*"? (d) Lesson 12.15 finds the best table of low rank with singular values. Why does that not solve (8)? (e) Put F = exp into (3). Is (6) the only solution?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Pack the arrows as rows into W and $$\tilde W$$. Then $$w_i^{\mathsf T}\tilde w_k$$ is entry (i, k) of $$W\tilde W^{\mathsf T}$$. $$b_i$$ has no k, so fill up with ones: $$\mathbf b\mathbf 1^{\mathsf T}$$. So

$$W\tilde W^{\mathsf T} + \mathbf b\mathbf 1^{\mathsf T} + \mathbf 1\tilde{\mathbf b}^{\mathsf T} = \log X$$

*The logarithm is meant place by place.* The rank is at most **d + 2**. With 400,000 words and d = 300 a huge table shall be nearly of rank 302.

(b) First step: equal terms are counted. The pair (i, j) occurs $$X_{ij}$$ times. *You may add in any order.* Second step: $$X_{ij} = X_iP_{ij}$$, and $$X_i$$ does not depend on j. *You may pull it out of the sum over j,* but not out of the one over i.

(c) $$WM\big(\tilde W(M^{-1})^{\mathsf T}\big)^{\mathsf T} = WMM^{-1}\tilde W^{\mathsf T} = W\tilde W^{\mathsf T}$$. **Nothing changes.** So the single number means nothing. With another M something else would stand in its place, and J would be the same. Only dot products between the two kinds of arrows are fixed.

(d) Eckart and Young give "every element equal weight". Here each place has its own weight $$f(X_{ij})$$. And many places have the weight 0 and no value at all. *A weight that sits on two letters cannot be packed into a matrix product.* (If it were $$r_ic_j$$, it could: with a diagonal matrix on the left and one on the right.)

(e) No. $$e^{w_i\cdot\tilde w_k}/e^{w_j\cdot\tilde w_k} = P_{ik}/P_{jk}$$ for all i and j. Sort by i and j:

$$\frac{e^{w_i\cdot\tilde w_k}}{P_{ik}} = \frac{e^{w_j\cdot\tilde w_k}}{P_{jk}}$$

The left side has only i and k, the right side only j and k. So it depends on neither i nor j. *But it may depend on k.* Call it $$c_k$$: $$w_i^{\mathsf T}\tilde w_k = \log P_{ik} + \log c_k$$, with any positive $$c_k$$. The paper has silently taken $$c_k = 1$$.

</details>

**What came out.** The arrows solve three quarters of the puzzles of the kind "king is to queen as man is to …", at that time the best value. The abstract calls it a "performance of 75% on a recent word analogy task". The recipe needs only the places of the table that are not 0. By the authors' count this saves a great deal:

> even just the zero entries account for 75–95% of the data in X

**Read closely.** Two places reward a look at the letters.

*The bias that was there from the start.* Part (e) shows it: the demand (3) leaves a number free for each neighbour k. If you carry it along, then

$$w_i^{\mathsf T}\tilde w_k + \log X_i - \log c_k = \log X_{ik}$$

That is already (7), with $$b_i = \log X_i$$ and $$\tilde b_k = -\log c_k$$. Nothing has to be added "to restore the symmetry". *The formula was even-handed as long as nobody had crossed out the* $$c_k$$. The result of the paper is right, and even better founded than its authors say.

*Two sets of arrows, the same up to chance?* When the table is symmetric, the paper says, the two tables "are equivalent and differ only as a result of their random initializations". At the end it adds the two. Test it with letters. Write (7) for the pairs (i, i), (j, j), (i, j) and (j, i), add the first two and subtract the others. All the biases fall away:

$$\begin{aligned} &(w_i - w_j)^{\mathsf T}(\tilde w_i - \tilde w_j) \\ &\quad = \log\frac{X_{ii}X_{jj}}{X_{ij}X_{ji}} \end{aligned}$$

If the two sets were the same, the left side would be a square and never negative. But take two words that stand near each other more often than near themselves, perhaps "salt" and "pepper". The fraction is below 1, the logarithm negative. *Then the two differences must point in rather opposite directions,* as far as (7) is fulfilled for these four pairs, and no chance is to blame. (The counts for salt and pepper are a guess here, not looked up. But one pair of this kind is enough for the argument.) The roles are equal, so you may exchange the two sets as a whole. But they are not two tries at the same thing.

**Four things for a reader.**

- *Give each letter a story before you read on.* Here i is a word, k a neighbour, and nothing is an entry of an arrow.
- *Watch for log, exp and f:* place by place, or for the whole matrix?
- *"Is solved by" is not "has only the solution".* Ask which letters the free constant may depend on.
- *What leaves the formula unchanged has no meaning of its own.* Here it is a whole matrix M.

## In code

Optional. Nothing later depends on it.

Letters tell a machine what to do as well. The program reads a rule such as "ik,kj->ij": the letters of the factors, separated by commas, and behind the arrow the free letters. It finds the summed ones by itself, runs over all of them, and adds the products. Large libraries for calculating with tables offer the same thing under the name *einsum*, in memory of the summation convention.

```python
from itertools import product


def total(rule, *tables):
    """Add up the products that the letters of the rule describe."""
    left, free = rule.split("->")
    factors = left.split(",")
    size = {}
    for letters, table in zip(factors, tables):
        for letter in letters:
            if size.setdefault(letter, len(table)) != len(table):
                raise ValueError("sizes do not fit at the letter " + letter)
            table = table[0]
    result = {}
    names = sorted(size)
    for values in product(*(range(size[name]) for name in names)):
        at = dict(zip(names, values))
        term = 1
        for letters, table in zip(factors, tables):
            for letter in letters:
                table = table[at[letter]]
            term *= table
        place = tuple(at[letter] for letter in free)
        result[place] = result.get(place, 0) + term
    return [result[place] for place in sorted(result)]


if __name__ == "__main__":
    A = [[0, 2, 1], [3, 0, 4], [1, 0, 0]]
    print("given:           ", total("ij->i", A))
    print("received:        ", total("ij->j", A))
    print("there and back:  ", total("ij,ji->", A, A))
    print("sum of squares:  ", total("ij,ij->", A, A))
    print("A times A:       ", total("ik,kj->ij", A, A))
    print("rows with rows:  ", total("ik,jk->ij", A, A))
    B = [[1, 1, 0], [0, 2, 0], [5, 0, 1]]
    C = [[1, 0, 2], [0, 1, 1], [3, 0, 0]]
    print("tr(ABC):         ", total("ij,jk,ki->", A, B, C))
    print("tr(ACB):         ", total("ij,jk,ki->", A, C, B))
```

It prints:

```text
given:            [3, 7, 1]
received:         [4, 2, 5]
there and back:   [14]
sum of squares:   [31]
A times A:        [7, 0, 8, 4, 6, 3, 0, 2, 1]
rows with rows:   [5, 4, 0, 4, 25, 3, 0, 3, 1]
tr(ABC):          [14]
tr(ACB):          [30]
```

The last two lines are the trace of a product of three, and of the same three in another order.

**Your turn.** Write a function `same(rule1, rule2, count)` that tests whether two rules for three tables agree. It should try them on random tables of whole numbers and say "different" as soon as it finds a difference. Test tr(ABC) against tr(CAB), against tr(ACB), and against tr(CBA) for symmetric tables. What does the answer "no difference found" prove?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
import random


def table(symmetric=False):
    rows = [[random.randint(-3, 3) for _ in range(3)] for _ in range(3)]
    if symmetric:
        for i in range(3):
            for j in range(i):
                rows[i][j] = rows[j][i]
    return rows


def same(rule1, rule2, count=50, symmetric=False):
    for n in range(1, count + 1):
        three = [table(symmetric) for _ in range(3)]
        if total(rule1, *three) != total(rule2, *three):
            return "different, seen at table " + str(n)
    return "no difference found"


random.seed(4)
print("tr(ABC), tr(CAB):", same("ij,jk,ki->", "jk,ki,ij->"))
print("tr(ABC), tr(ACB):", same("ij,jk,ki->", "ij,ki,jk->"))
print("symmetric, tr(ABC), tr(CBA):")
print("                 ", same("ij,jk,ki->", "ki,jk,ij->", 50, True))
```

It prints:

```text
tr(ABC), tr(CAB): no difference found
tr(ABC), tr(ACB): different, seen at table 1
symmetric, tr(ABC), tr(CBA):
                  no difference found
```

The second line is a proof: one difference is enough. The first is none, strictly speaking. But two different sums of products are two different polynomials in the entries, and these agree only on very few tables. *If fifty random tables show no difference, there is hardly any doubt left. The proof with letters then takes a minute.*

</details>
