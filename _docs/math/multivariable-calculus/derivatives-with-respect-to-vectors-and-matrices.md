---
title: "Derivatives with Respect to Vectors and Matrices"
description: "Two suitcases on a scale, three readings that contradict each other, and the question what they weigh. With two unknowns you can find the slope letter by letter. With a million you cannot, and you do not have to. You learn to move a whole arrow or a whole table at once and to read the gradient off one line. So you get the normal equations in three lines, train a network with two layers by hand, find the right colours for a camera, and check any gradient with two evaluations. The paper is a famous method that takes pictures and sounds apart, and its proof has a gap that you can find with a single zero."
level: Beginner
time: 4 h
math: true
prereqs:
  - /math/multivariable-calculus/chain-rule-in-several-variables/
  - /math/multivariable-calculus/convexity-and-gradient-descent/
  - /math/linear-algebra/reading-matrix-formulas/
next:
  - /math/multivariable-calculus/double-and-triple-integrals/
---

## The problem

Two suitcases stand beside an old bathroom scale. The first one alone shows 15 kg. The second one shows 13. Then somebody puts both on together, and the scale shows 31.

That does not fit: 15 + 13 is 28. The scale makes errors, a little here and a little there. Which weights fit *best*? A fair answer is: those a and b for which the sum of the squared gaps is smallest.

$$E = (a - 15)^2 + (b - 13)^2 + (a + b - 31)^2$$

With two letters this is quickly done. Take ∂E/∂a, take ∂E/∂b, and set both to 0. But at an airport there are a thousand suitcases and ten thousand weighings. In a language model there are billions of numbers, and each of them has its own partial derivative. Nobody writes them down one by one. In the papers there is a single short line instead:

$$\nabla E = 2X^{\mathsf T}(X\mathbf w - \mathbf y)$$

**How do you find such a line? How do you see at once that it cannot be wrong, or that it must be? And what is a derivative "with respect to a matrix"?**

## Building the idea

### Step 1: Move the whole arrow at once

Until now you have let one letter move while the others waited. Now let *all* letters move a little at the same time. The place **w** goes to **w** + **h**, where **h** is a small arrow. How much does f change?

By lesson 13.2 it is, to first order, the sum of all partial derivatives times their own small changes:

$$f(\mathbf w + \mathbf h) = f(\mathbf w) + \nabla f\cdot\mathbf h + \text{small terms}$$

Usually you use this line from left to right: you know the gradient and predict the change. Now read it backwards. *Work out the change for any* **h***, throw away what is of second order, and write what remains as "something · **h**". This something is the gradient.*

**Example, a straight function.** f(**w**) = **a** · **w**. Then f(**w** + **h**) − f(**w**) = **a** · **h**. So ∇f = **a**. No letter was looked at singly.

**Example, the squared length.** f(**w**) = **w** · **w**. Multiply out:

$$\begin{aligned} &(\mathbf w + \mathbf h)\cdot(\mathbf w + \mathbf h) \\[4pt] &\quad = \mathbf w\cdot\mathbf w + 2\mathbf w\cdot\mathbf h + \mathbf h\cdot\mathbf h \end{aligned}$$

The last term is of second order. So ∇f = 2**w**. It looks like the derivative of x², and that is no accident.

People who do this often write d**w** instead of **h** and df for the change to first order. Then the two examples read df = **a** · d**w** and df = 2**w** · d**w**.

### Step 2: The shape is half of the answer

*The gradient has the shape of what you differentiate by.* If **w** is a column with 1,000 numbers, the gradient is a column with 1,000 numbers. If W is a table with 3 rows and 5 columns, its gradient has 3 rows and 5 columns, because each entry has one partial derivative.

This rules out most mistakes. For the suitcases, X is the table of the weighings:

$$X = \begin{pmatrix} 1 & 0 \\ 0 & 1 \\ 1 & 1 \end{pmatrix}, \qquad \mathbf y = \begin{pmatrix} 15 \\ 13 \\ 31 \end{pmatrix}$$

X is 3 by 2, **w** has 2 numbers, and the gaps X**w** − **y** are 3 numbers. The gradient must have 2. From 3 numbers you get to 2 only with the table Xᵀ, which is 2 by 3. So something like Xᵀ(X**w** − **y**) must stand there. The shape does not tell you the factor in front, and Example 3 shows a mistake that the shape does not notice.

{% include figure.html name="dm-shapes" caption="The shapes in the gradient of the squared error, for many weighings and few suitcases. Neighbouring sides must be equally long, and the result must be as tall as w." %}

**A warning about papers.** Some authors write the derivative of a number by a column as a *row*. Then the formulas look transposed: 2(X**w** − **y**)ᵀX. Both are right in their own system. It pays to find out on the first page which one is used. In this course the gradient always has the shape of the letter.

### Step 3: A quadratic form

f(**x**) = **x**ᵀA**x**. Here **x** stands in two places, and both move:

$$\begin{aligned} f(\mathbf x + \mathbf h) - f(\mathbf x) &\approx \mathbf h^{\mathsf T}A\mathbf x + \mathbf x^{\mathsf T}A\mathbf h \\[4pt] &= (A\mathbf x)\cdot\mathbf h + (A^{\mathsf T}\mathbf x)\cdot\mathbf h \end{aligned}$$

In the second term A has changed sides: **x** · A**h** = Aᵀ**x** · **h**. *A matrix may walk over to the other side of a dot product if it is transposed on the way.* This one move does nearly all the work of this lesson. So

$$\nabla(\mathbf x^{\mathsf T}A\mathbf x) = (A + A^{\mathsf T})\,\mathbf x$$

If A is symmetric, this is 2A**x**, just as x² gives 2x. If it is not, 2A**x** is wrong, and Example 3 is about this mistake.

### Step 4: The squared error

Now the suitcases, with any number of them. Give the gaps a name of their own, **r** = X**w** − **y**. Go in two steps, by the chain rule:

- **w** moves by **h**, so **r** moves by X**h**.
- **r** · **r** changes by 2**r** · (change of **r**) = 2**r** · X**h**.

Let X walk over: 2**r** · X**h** = 2Xᵀ**r** · **h**. Read off:

$$\nabla E = 2X^{\mathsf T}(X\mathbf w - \mathbf y)$$

And what does it *say*? X**w** goes from the letters to the weighings: what would the scale show? Xᵀ goes back, from the gaps to the letters. *Each letter collects the gaps of all weighings in which it took part.* If a suitcase was in many weighings for which X**w** forecasts more than the scale showed, the gaps are positive, and a step downhill makes its weight smaller.

{% include figure.html name="dm-back" caption="Forwards: the weights go into the weighings in which they took part. Backwards: each gap goes to all suitcases of its weighing. The table for the way back is the transposed one." %}

At the best place the gradient is 0:

$$X^{\mathsf T}X\,\mathbf w = X^{\mathsf T}\mathbf y$$

These are the normal equations of lesson 12.13. There they came from a right angle: the gaps stand at right angles to all columns. Here the same thing is called "the gradient is zero". The Hessian is 2XᵀX. It has no negative eigenvalue, since **h**ᵀXᵀX**h** is the squared length of X**h**. So E is convex, and the flat place is the best one of all.

{% include viz.html type="function-plot" family="pulls" %}

Move the letters until all pulls are 0. The gaps do not vanish. They only pull against each other.

### Step 5: When the letter is a table

Let f depend on a whole matrix W. To first order the change is again the sum over all entries: partial derivative times small change. For two tables of the same shape, write

$$\langle A, B\rangle = \sum_{i,j}a_{ij}b_{ij} = \operatorname{tr}(A^{\mathsf T}B)$$

This is the dot product, only for tables (lesson 12.16 had it as a trace). So the plan stays the same: *write the change as* ⟨something, H⟩, *and the something is the gradient.* For the walking there are two rules, one for each side:

$$\begin{aligned} \langle A,\, BH\rangle &= \langle B^{\mathsf T}A,\, H\rangle \\[4pt] \langle A,\, HC\rangle &= \langle AC^{\mathsf T},\, H\rangle \end{aligned}$$

What stands on the left of H goes to the left, what stands on the right goes to the right, and both are transposed.

**Example.** A table W is to turn each input column of X into the output column of Y, so f(W) = $$\lvert WX-Y\rvert^2$$, the sum of the squares of all entries. With R = WX − Y the change is 2⟨R, HX⟩ = 2⟨RXᵀ, H⟩. So

$$\nabla f = 2\,(WX - Y)\,X^{\mathsf T}$$

For a single input **x** and a single output **y** this is $$2\,\mathbf{r}\mathbf{x}^{\mathsf T}$$, a column times a row: *gap times input.* Such a table of derivatives, in the shape of the letter it belongs to, is called a **matrix gradient**. The entry in row i and column j is what output i missed times what input j sent. If an input was 0, its weights learn nothing from this case.

{% include figure.html name="dm-outer" caption="Two outputs missed by −4 and −2, and three inputs sent 1, 0 and 3. Each cell of the gradient is its gap times its input. The factor 2 is left out." %}

### Step 6: Through several layers

In lesson 13.4 you walked back through a map of dependence, once, and got all derivatives. With matrices this is the same walk, and the formula is short. Take two layers:

$$\mathbf s = W_1\mathbf x, \qquad \mathbf h = \varphi(\mathbf s), \qquad \mathbf z = W_2\mathbf h$$

φ works on each number by itself. At the end there is a number E(**z**), and you know its gradient **d** = ∂E/∂**z**. Now go back. Each layer does two things: it gives its own table a gradient, *gap times input,* and it passes the gap on to the layer before it with its transposed table.

$$\begin{aligned} \nabla_{W_2} &= \mathbf d\,\mathbf h^{\mathsf T} \\[4pt] \mathbf d_1 &= (W_2^{\mathsf T}\mathbf d)\circ\varphi'(\mathbf s) \\[4pt] \nabla_{W_1} &= \mathbf d_1\,\mathbf x^{\mathsf T} \end{aligned}$$

The small circle means: multiply number by number, because φ also works number by number.

Why are the three lines right? Read them off as before. (Here **h** is the middle layer, so let a small step be called **e**.) If W₂ moves by a small table H, then **z** moves by H**h**, and E by **d** · H**h** = ⟨$$\mathbf{d}\mathbf{h}^{\mathsf T}$$, H⟩. That is the first line. If **s** moves by **e**, then **h** moves by φ′(**s**) ∘ **e**, and E by **d** · W₂(φ′(**s**) ∘ **e**). W₂ walks over, and this is (W₂ᵀ**d**) · (φ′(**s**) ∘ **e**), a sum of products of three numbers. In each product φ′ may just as well stand with the first number. What is then in front of **e** is **d**₁. The third line is the first one again, one layer earlier.

That is back-propagation, the subject of the paper lab of Stage 9, in three lines. For a hundred layers there are a hundred times the last two lines.

{% include figure.html name="dm-net" caption="Above: forwards through two layers. Below: the gap goes back, and each table gets its gradient on the way." %}

### Step 7: Check it with two numbers

There is a test for every gradient, and it costs a minute. Choose a place and a direction **h** by chance. Calculate

$$\frac{f(\mathbf w + t\mathbf h) - f(\mathbf w - t\mathbf h)}{2t} \quad\text{and}\quad \nabla f\cdot\mathbf h$$

With t about a hundred-thousandth, the two should agree in many digits. If they do not, the formula is wrong. This one comparison tests *all* entries together, because an error in any of them would show for nearly every direction. Whoever writes programs with gradients does this before anything else.

## Where the formula comes from

**Why may you read off the gradient?** Suppose you have found the change once as **g** · **h** and once as **k** · **h**, for all small **h**. Both are right up to terms of second order. So (**g** − **k**) · **h** is itself of second order for all **h**, also for **h** = t(**g** − **k**) with a small number t. But there it is t times the squared length of **g** − **k**, and that is of *first* order in t, unless this length is 0. So **g** = **k**. *There is only one gradient,* and however you have found it, it is the right one. This is the reason why the shortcuts are allowed.

**Why does a matrix change sides transposed?** In letters:

$$\begin{aligned} \mathbf x\cdot A\mathbf h &= \sum_{i,j}x_i\,a_{ij}\,h_j \\[4pt] &= \sum_j\Big(\sum_i a_{ij}x_i\Big)h_j = (A^{\mathsf T}\mathbf x)\cdot\mathbf h \end{aligned}$$

The same double sum, added in another order. The two rules for tables are this line, once for each column of H or for each row.

**The product rule holds,** if you keep the order: the change of XY is (dX)Y + X(dY). Multiply out (X + dX)(Y + dY), and leave out what is small twice.

**The inverse.** From this follows a formula that has no simple counterpart in letters. X⁻¹X = I does not change when X moves. So (dX⁻¹)X + X⁻¹dX = 0, and

$$d(X^{-1}) = -X^{-1}\,(dX)\,X^{-1}$$

For numbers this is the old −dx/x². For tables the small change stands *between* the two inverses.

**The logarithm of the determinant.** By lesson 12.8, det is the factor by which areas grow. Near I, a small table T changes it by the sum of its diagonal: det(I + T) ≈ 1 + tr T, since all other products contain at least two small factors. Now det(X + dX) = det X · det(I + X⁻¹dX), and so

$$\begin{aligned} d\,\ln\lvert\det X\rvert &= \operatorname{tr}(X^{-1}\,dX) \\[4pt] \nabla\ln\lvert\det X\rvert &= (X^{-1})^{\mathsf T} \end{aligned}$$

For a number: the derivative of ln x is 1/x. You will need this line for bell curves in many dimensions.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Move everything a little, multiply out, and keep what is small once. Then bring the small change to the end of a dot product, and let each matrix that is in the way walk over, transposed. What is left in front is the gradient. Its shape must be the shape of the letter.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Two suitcases, three readings

**Asked.** The scale showed 15, 13 and 31. In which direction would you change the first guess (15, 13), and by how much for the best weights? How large may the steps be if a program does it by gradient descent?

**Plan.** Take the gradient from Step 4 at (15, 13). Then set it to zero and solve. The bends for the step come from the Hessian 2XᵀX.

**Work.** At (15, 13) the forecast X**w** is (15, 13, 28). The gaps **r** = X**w** − **y** are (0, 0, −3). Send them back:

$$X^{\mathsf T}\mathbf r = \begin{pmatrix} 1 & 0 & 1 \\ 0 & 1 & 1 \end{pmatrix}\begin{pmatrix} 0 \\ 0 \\ -3 \end{pmatrix} = \begin{pmatrix} -3 \\ -3 \end{pmatrix}$$

The gradient is (−6, −6). So both weights have to go up, and by the same amount. The third weighing alone pulls at them.

For the best place you need XᵀX and Xᵀ**y**:

$$\begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}\begin{pmatrix} a \\ b \end{pmatrix} = \begin{pmatrix} 46 \\ 44 \end{pmatrix}$$

Look at what stands there. The 2 says that each suitcase was on the scale twice, the 1 that they were on together once. 46 = 15 + 31 is the sum of all readings with the first suitcase. The solution is a = 16, b = 14.

The gaps are now 16 − 15 = 1, 14 − 13 = 1 and 30 − 31 = −1. The three kilograms of contradiction are shared equally by the three weighings. And the pulls: 1 − 1 = 0 for each suitcase. ✓

The Hessian is (4, 2; 2, 4), with the bends 6 and 2. By lesson 13.9 the step k has to be below 2/6 = ⅓, and k = ¼ is the best one. From (15, 13): (16.5, 14.5), (15.75, 13.75), (16.13, 14.13), and so on, half as far away each time.

**Close.** Nothing in this calculation depended on there being two suitcases. With a thousand, XᵀX has a thousand rows. On its diagonal it counts how often each one was weighed, and beside it how often two were weighed together. *And if a suitcase was never on the scale, its row is zero, and no formula can tell you its weight.*

### Example 2: Your move. Five gradients

Find each gradient by moving the letter a little. Check the shape before you open the part.

- (a) f(**x**) = ½**x**ᵀA**x** − **b** · **x** with a symmetric A. Where is it flat?
- (b) f(**x**) = $$\lvert \mathbf{x}\rvert$$, the length itself, not squared. Where is there no gradient?
- (c) f(**w**) = $$\lvert X\mathbf{w}-\mathbf{y}\rvert^2$$ + λ$$\lvert \mathbf{w}-\mathbf{g}\rvert^2$$, where **g** is a guess from before. Find the equation for the best **w**. Take the suitcases with the guess (14, 14) and λ = 1.
- (d) f(X) = **a**ᵀX**b**, where the letter is the table X.
- (e) f(**x**) = **x**ᵀA**x** divided by $$\mathbf{x}^{\mathsf T}\mathbf{x}$$, with a symmetric A. Where is it flat?

<details class="check" markdown="1">
<summary>Part (a): half a form minus something straight</summary>

The change is ½ · 2A**x** · **h** − **b** · **h**. So ∇f = A**x** − **b**. It is flat where A**x** = **b**. *So a system of equations with a symmetric A can be read as a landscape.* If all eigenvalues of A are positive, it is convex, and you can solve the system by walking downhill. Big systems are really solved like this.

</details>

<details class="check" markdown="1">
<summary>Part (b): the length</summary>

The length is the root of **x** · **x**. By the chain rule the change is 2**x** · **h** divided by $$2\lvert\mathbf{x}\rvert$$. So ∇f = $$\mathbf{x}/\lvert\mathbf{x}\rvert$$, the arrow of length 1 in the direction of **x**. That is the slope of a cone: 1 everywhere, straight outwards. At the origin there is none.

</details>

<details class="check" markdown="1">
<summary>Part (c): a guess that pulls</summary>

∇f = 2Xᵀ(X**w** − **y**) + 2λ(**w** − **g**). Set to zero and sort:

$$(X^{\mathsf T}X + \lambda I)\,\mathbf w = X^{\mathsf T}\mathbf y + \lambda\,\mathbf g$$

With numbers: (3, 1; 1, 3) times **w** is (46 + 14, 44 + 14) = (60, 58). So a = (180 − 58)/8 = 15.25 and b = (174 − 60)/8 = 14.25. The guess counts like one more weighing of each suitcase. For a suitcase that was never on the scale, the guess is what remains, and the equation can always be solved. With **g** = **0** this is called *ridge regression*.

</details>

<details class="check" markdown="1">
<summary>Part (d): a table between two arrows</summary>

The change is **a**ᵀH**b**, the sum of all aᵢ hᵢⱼ bⱼ. The number beside hᵢⱼ is aᵢbⱼ. So the gradient is the table $$\mathbf{a}\mathbf{b}^{\mathsf T}$$, a column times a row. Its shape is that of X. ✓

</details>

<details class="check" markdown="1">
<summary>Part (e): a quotient</summary>

Write q for the value of the quotient at **x**, so that **x**ᵀA**x** = q · $$\mathbf{x}^{\mathsf T}\mathbf{x}$$. By the quotient rule

$$\nabla f = \frac{2A\mathbf x - 2q\,\mathbf x}{\mathbf x^{\mathsf T}\mathbf x}$$

It is flat exactly where A**x** = q**x**. *The flat places are the eigenvectors, and the values there are the eigenvalues.* In lesson 13.8 this came with a multiplier. Here nothing is held fixed: the division takes care of the length.

</details>

### Example 3: Off the usual path. The formula that has the right shape

Two shops influence each other's sales. A model for the costs of a week is f(**x**) = **x**ᵀA**x** with

$$A = \begin{pmatrix} 1 & 4 \\ 0 & 1 \end{pmatrix}$$

A program needs the gradient at **x** = (1, 1).

**The wrong turn.** "The derivative of **x**ᵀA**x** is 2A**x**, as in every table of formulas. A**x** = (5, 1), so the gradient is (10, 2). It has two numbers. The shape is right."

**What went wrong.** 2A**x** holds for *symmetric* A. In the table of formulas this stands in small print, if at all. Write f out: x² + 4xy + y². The partial derivatives are 2x + 4y and 4x + 2y. At (1, 1) both are 6.

**How to notice.** Not by the shape. Step 7 finds it at once: f(1.1, 1) = 1.21 + 4.4 + 1 = 6.61 and f(1, 1) = 6, so the first partial derivative is about 6.1 and surely not 10. By symmetry, f(1, 1.1) is 6.61 as well. A gradient of (10, 2) is impossible for a function that treats both letters alike.

**The right way.** (A + Aᵀ)**x** with A + Aᵀ = (2, 4; 4, 2) gives (6, 6). ✓

**Close.** Only the *symmetric part* ½(A + Aᵀ) has any influence on **x**ᵀA**x**. The table (1, 2; 2, 1) gives the same f. So before you use a formula from a list, ask what it assumed. And when a program gives strange results although all shapes fit, think of a transposed matrix that is square: *a square table keeps its shape when it is transposed, and that is where mistakes hide.*

## What people get wrong

**Looking up formulas without their conditions.** Lists of matrix derivatives are useful, but some lines hold only for a symmetric matrix, and some lists use the other layout throughout. *How to notice:* the list writes a gradient as a row, or it says "for symmetric A" somewhere at the top.

**Dividing by a matrix.** From XᵀX**w** = Xᵀ**y** one must not cancel Xᵀ. Then X**w** = **y** would be left, and that has no solution. *How to notice:* the matrix that you want to cancel has no inverse. It is not square, or its determinant is 0.

**Changing the order.** Numbers may be exchanged, matrices not. The change of X² is (dX)X + X(dX), and not 2X dX. *How to notice:* a formula looks exactly like the one for numbers although several matrices meet.

**Forgetting that a letter stands in two places.** In **x**ᵀA**x** both move. *How to notice:* the factor 2 is missing.

**Multiplying with "∘" where a matrix product belongs, or the reverse.** *How to notice:* check the shapes for two different sizes, say 3 and 5. For squares everything fits by chance.

**Believing the program.** A search with a wrong gradient often gets better all the same, only slowly or to a wrong place. *How to notice:* you do not notice, unless you make the test of Step 7.

**Choosing the test step too small.** With t = 10⁻¹⁴ the difference of two nearly equal numbers is all rounding error. *How to notice:* the disagreement grows when t gets smaller.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** X is a table with 5 rows and 3 columns, **y** has 5 numbers and **w** has 3.

- (a) Which of these can be the gradient of $$\lvert X\mathbf{w}-\mathbf{y}\rvert^2$$ by shape? 2X(X**w** − **y**), 2Xᵀ(X**w** − **y**), 2(X**w** − **y**)Xᵀ, 2(X**w** − **y**)ᵀX
- (b) One of the others appears in some books. Which one, and why is it not a mistake there?
- (c) W is a table with 2 rows and 3 columns, **x** has 3 numbers and **r** has 2. Which shape does $$\mathbf{r}\mathbf{x}^{\mathsf T}$$ have? And $$\mathbf{x}\mathbf{r}^{\mathsf T}$$?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) X**w** − **y** has 5 numbers. The first: X can only be applied to 3 numbers, and here it gets 5. Impossible. The second: 3 by 5 times 5 gives 3 numbers. Right. The third: a column 5 by 1 times 3 by 5: impossible. The fourth: 1 by 5 times 5 by 3 gives a *row* with 3 numbers.

(b) The fourth. Where the derivative of a number is written as a row, this is the same gradient, only lying down.

(c) $$\mathbf{r}\mathbf{x}^{\mathsf T}$$ is 2 by 3, the shape of W. $$\mathbf{x}\mathbf{r}^{\mathsf T}$$ is 3 by 2.

**Check.** The transposed fourth one is 2Xᵀ(X**w** − **y**), the second. ✓

**Answer:** (a) Only the second, and the fourth as a row. (b) The fourth, in the row layout. (c) 2 by 3 and 3 by 2.

</details>

**2.** Let A = (2, 1; 1, 3) and **b** = (5, 5), and f(**x**) = ½**x**ᵀA**x** − **b** · **x**.

- (a) Find ∇f at (1, 2).
- (b) Where is f flat? Is it the lowest place?
- (c) Compare f at (1, 2) and at the flat place.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A**x** = (4, 7), minus **b** gives (−1, 2).

(b) A**x** = **b**: 2x + y = 5 and x + 3y = 5 give x = 2, y = 1. A has the determinant 5 and a positive diagonal, so f is convex, and the flat place is the lowest one.

(c) f(1, 2) = ½(1 · 4 + 2 · 7) − 15 = 9 − 15 = −6. f(2, 1) = ½(2 · 5 + 1 · 5) − 15 = 7.5 − 15 = −7.5.

**Check.** The difference must be ½**e**ᵀA**e** with **e** = (−1, 1): ½(2 − 2 + 3) = 1.5. ✓

**Answer:** (a) (−1, 2). (b) At (2, 1), the lowest place. (c) −6 against −7.5.

</details>

**3.** Let **a** = (1, 2), **b** = (3, −1), and let f(X) = **a**ᵀX**b** for tables X with 2 rows and 2 columns.

- (a) Write the gradient as a table.
- (b) The entry in row 2, column 1 of X is raised by 0.1. How much does f change? Is this exact?
- (c) What is the gradient of g(X) = the trace of X? And of h(X) = $$\lvert X\rvert^2$$, the sum of the squares of all entries?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\mathbf{a}\mathbf{b}^{\mathsf T}$$ = (3, −1; 6, −2).

(b) By 6 · 0.1 = 0.6. This is exact, because f is straight in X.

(c) The trace adds the diagonal entries, each with the factor 1, and leaves out the others. So its gradient is I. For the sum of the squares it is 2X.

**Check.** ⟨I, H⟩ is the sum of the diagonal of H, the change of the trace. ✓

**Answer:** (a) (3, −1; 6, −2). (b) 0.6, exact. (c) I and 2X.

</details>

**4.** A program has a gradient for f(**w**) = $$\lvert X\mathbf{w}-\mathbf{y}\rvert^2$$ with the three weighings of the lesson. At **w** = (15, 13) it says (−3, −3).

- (a) f(15.01, 13) = 8.9402 and f(14.99, 13) = 9.0602. What does the test say about the first number?
- (b) What is the mistake, most probably? Would a search with this gradient still find the best place?
- (c) A second program gives (−6, −6) at this place, but at (16, 13) it gives (−4, −4). The right value there is (−2, −4). Why was one test not enough?
- (d) For another function, the test gave these errors: 5 · 10⁻⁵ for t = 0.01, 6 · 10⁻¹¹ for t = 10⁻⁵, 7 · 10⁻⁷ for t = 10⁻¹⁰. Explain the three.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) (8.9402 − 9.0602)/0.02 = −6. So −3 is wrong by a factor of 2.

(b) The 2 has been forgotten. The direction is right, and the zeros are the same. So a search still works, with steps half as long. For the plain error this does no harm. But if another term is added with its correct factor, such as λ$$\lvert \mathbf{w}\rvert^2$$, the balance is wrong, and nobody notices.

(c) At one place, a wrong formula can be right by chance. At (15, 13) the gaps are (0, 0, −3), and the first two weighings contribute nothing. A mistake in their part cannot show. *Test at a place chosen by chance, where nothing is zero.*

(d) For t = 0.01 the bend of the function still disturbs: this error goes with t². For t = 10⁻⁵ it is tiny. For t = 10⁻¹⁰ the two values of f agree in nearly all digits, and what the computer has rounded away is divided by a very small number.

**Check.** At (16, 13) the gaps are (1, 0, −2), so Xᵀ**r** = (−1, −2), and twice that is (−2, −4). ✓

**Answer:** (a) It should be −6. (b) A missing 2. The search still arrives. (c) At that place two of the gaps are 0. (d) First the bend, then a good value, then rounding errors.

</details>

**5.** True or false? Give a reason or a counterexample.

- (a) If f is a number and W is a table with 4 rows and 7 columns, the gradient has 28 entries.
- (b) The gradient of $$\lvert A\mathbf{x}\rvert^2$$ is 2A**x**.
- (c) If the gradient of $$\lvert X\mathbf{w}-\mathbf{y}\rvert^2$$ is zero, then X**w** = **y**.
- (d) ⟨A, B⟩ = ⟨B, A⟩, and ⟨AC, B⟩ = ⟨A, BCᵀ⟩.
- (e) The Hessian of $$\lvert X\mathbf{w}-\mathbf{y}\rvert^2$$ depends on **y**.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) True: one partial derivative for each entry.

(b) False. It is 2AᵀA**x**. The shape shows it if A is not square.

(c) False. For the suitcases the gradient is zero at (16, 14), and the gaps are 1, 1 and −1. The gradient is zero when the gaps are at right angles to all columns of X.

(d) True. The first is clear, since numbers may be exchanged. In the second, C walks over, transposed.

(e) False. It is 2XᵀX. The readings decide where the valley lies, not what it looks like.

**Check.** (b) with a number: the derivative of (ax)² is 2a²x, not 2ax. ✓

**Answer:** (a) True. (b) False. (c) False. (d) True. (e) False.

</details>

### In the wild

**6.** The scale of the lesson is better for heavy loads: with both suitcases on it, the usual error is only half as large. So this weighing should count more.

- (a) Lesson 13.8 found the right weights for instruments with different errors. How much must the third gap count?
- (b) Let D be the diagonal table of these weights, and E = (X**w** − **y**)ᵀD(X**w** − **y**). Find the gradient and the normal equations.
- (c) Solve for the suitcases.
- (d) Where do the 3 kg of contradiction go now?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The weights go like 1/σ². Half the error gives four times the weight: 1, 1 and 4.

(b) With **r** = X**w** − **y** the change is 2(D**r**) · X**h**, because D is symmetric. So ∇E = 2XᵀD**r**, and XᵀDX**w** = XᵀD**y**.

(c) XᵀDX = (5, 4; 4, 5). XᵀD**y** = (15 + 124, 13 + 124) = (139, 137). So a = (5 · 139 − 4 · 137)/9 = 147/9 = 16.33 and b = (5 · 137 − 4 · 139)/9 = 129/9 = 14.33.

(d) The gaps are 1.33, 1.33 and −0.33. The good weighing gives way by a quarter of what the others do.

**Check.** Pull on the first suitcase: 1.33 − 4 · 0.33 = 0 ✓.

**Answer:** (a) 1, 1 and 4. (b) XᵀDX**w** = XᵀD**y**. (c) 16.33 and 14.33 kg. (d) 1.33, 1.33 and −0.33.

</details>

**7.** A cheap camera sees colours wrongly. To correct it, you photograph test patches whose true values are known. (Here with two colour channels, so that it stays short.) The columns of S are what the camera saw, the columns of T are the true values:

$$\begin{aligned} S &= \begin{pmatrix} 1 & 0 & 1 \\ 0 & 1 & 1 \end{pmatrix} \\[4pt] T &= \begin{pmatrix} 1.5 & 0.3 & 2.1 \\ 0.1 & 1.0 & 0.8 \end{pmatrix} \end{aligned}$$

- (a) Look for a table M with MS ≈ T. Find the gradient of $$\lvert MS-T\rvert^2$$ and the equation for the best M.
- (b) Calculate M.
- (c) What does the camera do wrongly? Read it off M.
- (d) Why does one take 24 patches and not just 2?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) By Step 5 the gradient is 2(MS − T)Sᵀ. Set to zero: M(SSᵀ) = TSᵀ, so M = TSᵀ(SSᵀ)⁻¹.

(b) SSᵀ = (2, 1; 1, 2), with the inverse ⅓(2, −1; −1, 2). TSᵀ = (3.6, 2.4; 0.9, 1.8). Then

$$\begin{aligned} M &= \tfrac13\begin{pmatrix} 7.2 - 2.4 & -3.6 + 4.8 \\ 1.8 - 1.8 & -0.9 + 3.6 \end{pmatrix} \\[4pt] &= \begin{pmatrix} 1.6 & 0.4 \\ 0 & 0.9 \end{pmatrix} \end{aligned}$$

(c) Read M row by row. True first colour = 1.6 · (first channel) + 0.4 · (second channel). So the first channel is far too weak, and where there is light of the second colour it shows still less than it should. The second patch is an example: the camera saw nothing in the first channel, and M puts 0.4 there. True second colour = 0.9 · (second channel). So the second channel is a little too strong, and the 0 beside the 0.9 says that the first colour does not disturb it.

(d) With 2 patches, M would fit exactly, together with all errors of these two photographs. With more patches the errors are shared, and the gaps show how good the correction is. And one sees whether a table is enough at all, or whether the camera is not straight.

**Check.** The gaps of M: M · (1, 0) = (1.6, 0) against (1.5, 0.1), M · (0, 1) = (0.4, 0.9) against (0.3, 1.0), M · (1, 1) = (2.0, 0.9) against (2.1, 0.8). In each row the gaps are 0.1, 0.1, −0.1 and −0.1, −0.1, 0.1: at right angles to both rows of S. ✓

**Answer:** (a) M = TSᵀ(SSᵀ)⁻¹. (b) (1.6, 0.4; 0, 0.9). (c) The first channel is too weak, and light of the second colour makes it read lower still. The second is a little too strong. (d) To share the errors and to see them.

</details>

**8.** A network with two layers. The input is **x** = (1, 2), the tables are

$$W_1 = \begin{pmatrix} 1 & 0 \\ -1 & 1 \end{pmatrix}, \qquad W_2 = \begin{pmatrix} 2 & 1 \end{pmatrix}$$

φ keeps positive numbers and turns negative ones into 0. The output should be 5, and the error is E = ½(z − 5)².

- (a) Go forwards: **s**, **h**, z and E.
- (b) Go back: the gap d, the gradient for W₂, then **d**₁ and the gradient for W₁.
- (c) Make one step with k = 0.05 and go forwards again.
- (d) What would change in (b) if the second row of W₁ were (−3, 1)?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) **s** = (1, −1 + 2) = (1, 1). **h** = (1, 1). z = 2 + 1 = 3. E = ½ · 4 = 2.

(b) d = z − 5 = −2. ∇ for W₂ is d · **h**ᵀ = (−2, −2). Then W₂ᵀd = (−4, −2), times φ′ = (1, 1): **d**₁ = (−4, −2). ∇ for W₁ is $$\mathbf{d}_1\mathbf{x}^{\mathsf T}$$ = (−4, −8; −2, −4).

(c) W₂ becomes (2.1, 1.1), W₁ becomes (1.2, 0.4; −0.9, 1.2). **s** = (2.0, 1.5), z = 4.2 + 1.65 = 5.85, E = ½ · 0.85² = 0.36. Much better, and a little too far.

(d) **s** = (1, −1), so **h** = (1, 0), z = 2 and d = −3. The gradient for W₂ is (−3, 0), **d**₁ is (−6, 0), and the gradient for W₁ has the rows (−6, −12) and (0, 0). The second unit is off. Then its φ′ is 0, and the whole second row of the gradient for W₁ is 0. And the second entry for W₂ is 0 too, since h₂ = 0. This unit learns nothing from this case. If that is so for all cases, it is dead, and it will never recover.

**Check.** Raise the entry 0 of W₁ (row 1, column 2) to 0.01: s₁ = 1.02, z = 3.04, E = ½ · 1.96² = 1.9208. The change is −0.0792, about −8 · 0.01. ✓

**Answer:** (a) (1, 1), (1, 1), 3 and 2. (b) −2; (−2, −2); (−4, −2); (−4, −8; −2, −4). (c) z = 5.85, E = 0.36. (d) The second row of the gradient for W₁ is 0.

</details>

**9.** A program sorts letters into three trays. For each tray it calculates a score, **s** = W**x**, and turns the scores into shares by the softmax: pᵢ is e to the power sᵢ, divided by the sum of all three. The error is E = −ln p of the right tray.

- (a) Write E with the scores, and find ∂E/∂**s**. (Use lesson 13.9, Problem 11.)
- (b) Let **s** = (2, 1, 0), and let the second tray be right. Calculate **p** and the gradient.
- (c) What is the gradient for the table W?
- (d) Why do the three numbers in (b) have the sum 0? What does this say about the scores?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) If the tray c is right, E = −$$s_{c}$$ + ln(sum of all powers). The gradient of the second part is **p**, the softmax itself. So ∂E/∂**s** = **p** − **t**, where **t** has a 1 at the right tray and 0 elsewhere. *Share minus truth.*

(b) The powers are 7.389, 2.718 and 1, sum 11.107. **p** = (0.665, 0.245, 0.090). Minus (0, 1, 0): (0.665, −0.755, 0.090).

(c) (**p** − **t**)**x**ᵀ, gap times input, as always.

(d) Both **p** and **t** have the sum 1. If all scores are raised by the same number, the shares do not change, and neither does E. So the derivative in the direction (1, 1, 1) must be 0, and that is the sum of the three.

**Check.** E = −ln 0.2447 = 1.408. If s₂ rises by 0.01, E should fall by about 0.0076. With s₂ = 1.01 the powers are 7.389, 2.7456 and 1: share 0.24658, E = 1.4001, 0.0075 less. ✓

**Answer:** (a) **p** − **t**. (b) (0.665, −0.755, 0.090). (c) (**p** − **t**)**x**ᵀ. (d) Raising all scores together changes nothing.

</details>

**10.** In a search for the best **w**, the step k has to be below 2 divided by the largest bend (lesson 13.9).

- (a) Show: for E = $$\lvert X\mathbf{w}-\mathbf{y}\rvert^2$$ this means k < 1/σ², where σ is the largest singular value of X.
- (b) Calculate the limit for the suitcases.
- (c) Somebody takes the *mean* of the squared gaps and not the sum, for n weighings. How does the limit change? Why do programs mostly use the mean?
- (d) At the airport ten thousand weighings have been made, always with 5 of the thousand suitcases at once. Somebody enters all weights in grams and not in kilograms. What happens to X, to the limit, and to the steps?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The Hessian is 2XᵀX. The eigenvalues of XᵀX are the squares of the singular values. So the largest bend is 2σ², and 2/(2σ²) = 1/σ².

(b) XᵀX = (2, 1; 1, 2) has the eigenvalues 3 and 1. So k < ⅓.

(c) The mean divides E and all bends by n, so the limit is n times as large. With the sum, more data mean larger bends, and a step that worked well for 100 cases can explode for 1,000, where the bends are about ten times as large. With the mean the bends stay about the same when more data of the same kind come in.

(d) X contains only zeros and ones: "was on the scale or not". It does not change, and neither do the bends and the limit. The weights and the readings are 1,000 times as large, and so are the gaps, the gradient and the steps. Everything fits. *It would be different if a column of X itself were in other units.*

**Check.** Example 1 found the bends 6 and 2 of 2XᵀX, and 2/6 = ⅓. ✓

**Answer:** (a) The largest bend is 2σ². (b) k < ⅓. (c) It is n times as large. (d) The limit stays the same.

</details>

### Stretch

**11.** The system A**x** = **b** with A = (2, 1; 1, 1) and **b** = (3, 2) has the solution (1, 1). But the entry 2 has been measured, and it could also be 2.01.

- (a) Find A⁻¹.
- (b) Use d(A⁻¹) = −A⁻¹(dA)A⁻¹ to show: d**x** = −A⁻¹(dA)**x**.
- (c) Estimate how the solution changes. Compare with the exact solution for 2.01.
- (d) Which entry of A, raised by the same small amount, changes the solution most? What is the reason?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) det A = 1, so A⁻¹ = (1, −1; −1, 2).

(b) **x** = A⁻¹**b**. So d**x** = −A⁻¹(dA)A⁻¹**b** = −A⁻¹(dA)**x**. In words: the wrong entry makes a wrong right side (dA)**x**, and the inverse carries this mistake over to the solution.

(c) (dA)**x** = (0.01, 0). d**x** = −(0.01, −0.01) = (−0.01, 0.01). The exact solution of 2.01x + y = 3 and x + y = 2 is x = 1/1.01 = 0.9901 and y = 1.0099. The estimate gives 0.99 and 1.01.

(d) Raising an entry of the first row by t gives the wrong side (t, 0), since both x and y are 1. The result is −t times the first column of A⁻¹, (1, −1), with the length 1.41t. For an entry of the second row it is −t times the second column, (−1, 2), with the length 2.24t. So the second row is the more delicate one, both of its entries equally. The columns of the inverse say how strongly each *equation* acts on the solution.

**Check.** 2.01 · 0.9901 + 1.0099 = 3.0000 ✓.

**Answer:** (a) (1, −1; −1, 2). (c) (0.99, 1.01), exactly (0.9901, 1.0099). (d) An entry of the second row, because the second column of the inverse is longer.

</details>

**12.** When you fit a bell curve in several dimensions to data, this function appears, with a symmetric table S that you look for and a symmetric table C that comes from the data (both with positive eigenvalues):

$$f(S) = \ln\det S - \operatorname{tr}(SC)$$

- (a) Find the gradient and the flat place.
- (b) What does this say for tables with one row and one column? Check with ordinary calculus that it is a highest place.
- (c) C = (2, 1; 1, 2). Find S and the value of f there.
- (d) Show that f does not grow for ever if S becomes large: put S = tI, with t > 0.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) d ln det S = tr(S⁻¹dS), and the change of tr(SC) is tr((dS)C) = tr(C dS). Together tr((S⁻¹ − C) dS). So the gradient is S⁻¹ − C (both are symmetric), and the flat place is S = C⁻¹. *The best S is the inverse of what the data say.*

(b) f(s) = ln s − cs, with f′ = 1/s − c = 0 at s = 1/c. f″ = −1/s² is negative, so it is the highest place.

(c) S = C⁻¹ = ⅓(2, −1; −1, 2). det S = 1/3, and tr(SC) = tr I = 2. So f = −ln 3 − 2 = −3.10.

(d) f(tI) = ln t² − t · tr C = 2 ln t − 4t. The straight term wins for large t, and for t → 0 the logarithm goes to minus infinity. The highest value is at t = ½: −1.39 − 2 = −3.39, less than −3.10. ✓

**Check.** For S = C⁻¹ the gradient is C − C = 0. ✓

**Answer:** (a) S⁻¹ − C, flat at S = C⁻¹. (b) s = 1/c, a highest place. (c) ⅓(2, −1; −1, 2), f = −3.10. (d) At most −3.39 on this line.

</details>

**13.** The best table of low rank. V is a table, and you look for a column **u** and a row **v**ᵀ so that f = $$\lvert \mathbf{u}\mathbf{v}^{\mathsf T}-V\rvert^2$$ is as small as possible. (Lesson 12.15 solved this with the singular values.)

- (a) Find the gradient by **u** while **v** waits, and the other way round.
- (b) Set both to zero. Show that **u** is an eigenvector of VVᵀ.
- (c) V = (3, 0; 0, 1). Find all flat places apart from **u** = **v** = **0**, and the value of f there.
- (d) f is convex in **u** alone and in **v** alone. Is it convex in both together? What follows for a search?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Let R = $$\mathbf{u}\mathbf{v}^{\mathsf T}$$ − V. If **u** moves by **h**, the change is 2⟨R, $$\mathbf{h}\mathbf{v}^{\mathsf T}$$⟩ = 2(R**v**) · **h**. So the gradient by **u** is 2R**v** = 2($$\lvert \mathbf{v}\rvert^2$$**u** − V**v**). In the same way, by **v**: 2Rᵀ**u** = 2($$\lvert \mathbf{u}\rvert^2$$**v** − Vᵀ**u**).

(b) V**v** = $$\lvert \mathbf{v}\rvert^2$$**u** and Vᵀ**u** = $$\lvert \mathbf{u}\rvert^2$$**v**. Put the second into the first: VVᵀ**u** = $$\lvert \mathbf{u}\rvert^2$$ V**v** = $$\lvert \mathbf{u}\rvert^2 \lvert \mathbf{v}\rvert^2$$ **u**. So **u** is an eigenvector if it is not **0**, with the eigenvalue $$\lvert \mathbf{u}\rvert^2 \lvert \mathbf{v}\rvert^2$$.

(c) If one of **u** and **v** is **0**, the two equations of (b) say that V or Vᵀ sends the other one to **0**. V has an inverse, so the other one is **0** too. In all other cases **u** is an eigenvector of VVᵀ, which has the rows (9, 0) and (0, 1). So **u** lies on one of the two axes, and **v** = Vᵀ**u**/$$\lvert \mathbf{u}\rvert^2$$ lies on the same one. *First:* **u** and **v** along (1, 0), with $$\mathbf{u}\mathbf{v}^{\mathsf T}$$ = (3, 0; 0, 0) and f = 1. *Second:* along (0, 1), with $$\mathbf{u}\mathbf{v}^{\mathsf T}$$ = (0, 0; 0, 1) and f = 9. The first is the best one. The second is flat, too, but it is not a hollow: mix a little of (1, 0) into both, and f falls. It is a saddle.

(d) No. If **u**, **v** is a best place, so is −**u**, −**v**, and in the middle, at **0**, f is $$\lvert V\rvert^2$$ = 10, more than both. So there are several best places and saddles between them, and the start decides to which one a search goes. In this problem all hollows are equally deep (lesson 13.7, the paper), but in general one may not count on that.

**Check.** At the first place: V**v** with **u** = (3, 0), **v** = (1, 0) is (3, 0) = 1 · **u** ✓. Vᵀ**u** = (9, 0) = 9 · **v** ✓.

**Answer:** (a) 2($$\lvert \mathbf{v}\rvert^2$$**u** − V**v**) and 2($$\lvert \mathbf{u}\rvert^2$$**v** − Vᵀ**u**). (c) Rank-1 tables (3, 0; 0, 0) with f = 1 and (0, 0; 0, 1) with f = 9. (d) Not convex. The start decides.

</details>

## In a paper

Daniel D. Lee and H. Sebastian Seung, "Algorithms for Non-negative Matrix Factorization", Advances in Neural Information Processing Systems 13, 2001, pages 556 to 562. It has become one of the most used methods for taking things apart: pictures of faces into parts of faces, a recording into its instruments, a pile of texts into subjects.

**The problem.** Each column of the table V is one observation, for example the strengths of all pitches in one moment of a recording. Look for two tables W and H so that V ≈ WH, *with no negative number in either*.

> each data vector v is approximated by a linear combination of the columns of W, weighted by the components of h.

A column of W is then an ingredient, such as the sound of one instrument, and a column of H says how much of each there is at this moment. The ingredients may only be added. An instrument cannot play minus two.

**The rule.** The measure is the squared error $$\lvert V-WH\rvert^2$$. Their Theorem 1 says that it does not grow under this rule:

$$H_{a\mu} \leftarrow H_{a\mu}\,\frac{(W^{\mathsf T}V)_{a\mu}}{(W^{\mathsf T}WH)_{a\mu}}$$

and in the same way for W. Every entry is multiplied by a fraction. No step size, no subtraction. Where does it come from?

**Work it.** Find the gradient of $$\lvert V-WH\rvert^2$$ by H, while W waits. Then write one step of gradient descent in which *each entry has a step size of its own*, η, and put in the paper's choice, half of H divided by WᵀWH (entry by entry).

<details class="check" markdown="1">
<summary>Solution</summary>

By Step 5 with W on the left: the gradient is 2Wᵀ(WH − V) = 2WᵀWH − 2WᵀV. For one entry write p for the number in WᵀWH and q for the number in WᵀV. A step is

$$h - \eta\,(2p - 2q), \qquad \eta = \frac{h}{2p}$$

This gives h − h + h · q/p = h · q/p, the rule. (The paper leaves the 2 out of its formula (6), and takes h/p. It is the same.)

*So it is gradient descent, with a step chosen so that the subtraction cancels.* If p > q, the sound is too loud here, the fraction is less than 1, and h shrinks. If all numbers are positive at the start, none can become negative.

</details>

**Count along.** Two bells, three pitches. The first bell sounds in the pitches 1 and 2, the second one in 2 and 3:

$$W = \begin{pmatrix} 1 & 0 \\ 1 & 1 \\ 0 & 1 \end{pmatrix}, \qquad \mathbf v = \begin{pmatrix} 3 \\ 5 \\ 1 \end{pmatrix}$$

How loud was each bell? Start with **h** = (1, 1) and make one step.

<details class="check" markdown="1">
<summary>Solution</summary>

Wᵀ**v** = (3 + 5, 5 + 1) = (8, 6). W**h** = (1, 2, 1), and Wᵀ of it is (3, 3). So **h** becomes (8/3, 6/3) = (2.67, 2).

The error was 2² + 3² + 0² = 13. Now W**h** = (2.67, 4.67, 2), and the error is 0.11 + 0.11 + 1 = 1.22. A big step in the right direction, and nobody had to choose a step size.

The best place, from the normal equations, is (3.33, 1.33) with the error 0.33. The next steps are (2.91, 1.80), (3.05, 1.66), (3.15, 1.56), with the errors 0.73, 0.52, 0.42. It comes nearer, and more and more slowly.

</details>

**The proof** is worth reading. They lay a simpler bowl over the landscape that touches it at the present place and lies above it everywhere else. The lowest place of the bowl is found exactly, and there the landscape is at least as low. So the error cannot grow. The bowl is a quadratic form, and "lies above" means that a certain table has no negative eigenvalue (lesson 12.14).

**What came out.** The error never grows. That is proved. Now look at what else is claimed.

**Read closely.** Theorem 1 goes on:

> The Euclidean distance is invariant under these updates if and only if W and H are at a stationary point of the distance.

"Stationary point" is our flat place. And in the discussion:

> application of the update rules in Eqs. (4) and (5) are guaranteed to find at least locally optimal solutions of Problems 1 and 2, respectively.

**Work it.** Take the two bells again, but start with **h** = (0, 1). Only **h** moves here, and W waits.

- (a) Make two steps. Where does it stay?
- (b) Is this a flat place? Calculate the gradient there. What would it cost or bring to let the first bell sound a little?
- (c) What do you say about the two sentences?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 0 times any fraction is 0. The first entry never comes back. The second: Wᵀ**v** = (8, 6) as before. W**h** = (0, 1, 1), and Wᵀ of it is (1, 2). So h₂ = 1 · 6/2 = 3. At (0, 3): W**h** = (0, 3, 3), Wᵀ of it (3, 6), and h₂ = 3 · 6/6 = 3. It stays at (0, 3).

(b) The gradient is 2 · (3 − 8, 6 − 6) = (−10, 0). It is *not* flat. Making the first bell a little louder would lower the error by 10 for each unit. The error here is 3² + 2² + 2² = 17, against 0.33 at the best place. By lesson 13.8, too: the limit h₁ ≥ 0 pinches with a price of −10, and a negative price says that this limit should not pinch.

(c) The "only if" in the first sentence can fail as soon as an entry is 0: nothing moves, and the place need not be flat. The second sentence does not follow from the proof. "The error never grows" does not mean "it arrives at the lowest place nearby". It could stay somewhere else, and here it does.

{% include figure.html name="dm-bells" caption="The error for all loudnesses of the two bells. From (1, 1) the steps go to the lowest place. From (0, 1) they never leave the axis and end at (0, 3)." %}

This was noticed later and discussed in several papers. In practice one starts with positive numbers, and replaces a number that comes near 0 by a very small positive one.

</details>

**Four things for a reader.** When a rule looks like magic, derive the gradient and look for the step size in it. Separate "never gets worse" from "arrives". Put a zero into every rule that multiplies. And see how much of the paper you could check with a table of three rows and two columns.

## In code

Optional. Nothing later depends on it.

The program tests gradients with two evaluations each (Step 7). For each formula it goes to a place and in a direction chosen by chance, and compares the difference quotient with ∇f · **h**. One of the formulas is the wrong one of Example 3.

```python
"""Test a gradient with two evaluations of the function."""
import random


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def times(A, x):
    return [dot(row, x) for row in A]


def turned(A):
    return [list(col) for col in zip(*A)]


X, y = [[1, 0], [0, 1], [1, 1]], [15, 13, 31]
A = [[1, 4], [0, 1]]


def gaps(w):
    return [p - q for p, q in zip(times(X, w), y)]


def network(w):
    """W1 is w[0:4] row by row, W2 is w[4:6], the input is (1, 2)."""
    s = [w[0] + 2 * w[1], w[2] + 2 * w[3]]
    h = [max(v, 0) for v in s]
    return s, h, dot(w[4:], h) - 5


def back(w):
    s, h, d = network(w)
    d1 = [d * w[4 + i] * (s[i] > 0) for i in (0, 1)]
    return [d1[0], 2 * d1[0], d1[1], 2 * d1[1], d * h[0], d * h[1]]


TESTS = {
    "squared error": (
        lambda w: dot(gaps(w), gaps(w)),
        lambda w: [2 * g for g in times(turned(X), gaps(w))],
        2,
    ),
    "form, A + A'": (
        lambda x: dot(x, times(A, x)),
        lambda x: [p + q for p, q in zip(times(A, x), times(turned(A), x))],
        2,
    ),
    "form, 2A": (
        lambda x: dot(x, times(A, x)),
        lambda x: [2 * p for p in times(A, x)],
        2,
    ),
    "network": (lambda w: network(w)[2] ** 2 / 2, back, 6),
}


def test(f, grad, n, t=1e-5):
    w = [random.uniform(0, 2) for _ in range(n)]
    h = [random.uniform(-1, 1) for _ in range(n)]
    up = f([a + t * b for a, b in zip(w, h)])
    down = f([a - t * b for a, b in zip(w, h)])
    return (up - down) / (2 * t), dot(grad(w), h)


def main():
    random.seed(4)
    print("formula          two values     gradient")
    for name, (f, grad, n) in TESTS.items():
        a, b = test(f, grad, n)
        word = "ok" if abs(a - b) < 1e-5 * (1 + abs(b)) else "WRONG"
        print(f"{name:<14}{a:13.5f}{b:13.5f}   {word}")


if __name__ == "__main__":
    main()
```

It prints:

```text
formula          two values     gradient
squared error      78.15075     78.15075   ok
form, A + A'        4.19298      4.19298   ok
form, 2A           -2.77569      0.08854   WRONG
network             7.27132      7.27132   ok
```

The third line gives the mistake away. All the others agree in all digits shown, also the network, whose gradient has six numbers in two tables. One comparison has tested them all.

**Your turn.** Let the rule of the paper run for the two bells, from (1, 1) and from (0, 1). Print **h** and the error.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
W, v = [[1, 0], [1, 1], [0, 1]], [3, 5, 1]


def step(h):
    q = times(turned(W), v)
    p = times(turned(W), times(W, h))
    return [a * b / c for a, b, c in zip(h, q, p)]


for h in ([1, 1], [0, 1]):
    print("start", h)
    for n in range(41):
        if n in (0, 1, 2, 5, 10, 40):
            r = [a - b for a, b in zip(times(W, h), v)]
            print(f"{n:4}   {h[0]:.4f}  {h[1]:.4f}   error {dot(r, r):7.4f}")
        h = step(h)
```

It adds:

```text
start [1, 1]
   0   1.0000  1.0000   error 13.0000
   1   2.6667  2.0000   error  1.2222
   2   2.9091  1.8000   error  0.7329
   5   3.2044  1.4948   error  0.3771
  10   3.3105  1.3635   error  0.3348
  40   3.3333  1.3333   error  0.3333
start [0, 1]
   0   0.0000  1.0000   error 25.0000
   1   0.0000  3.0000   error 17.0000
   2   0.0000  3.0000   error 17.0000
   5   0.0000  3.0000   error 17.0000
  10   0.0000  3.0000   error 17.0000
  40   0.0000  3.0000   error 17.0000
```

From (1, 1) the error goes to one third. From (0, 1) it stops at 17 after a single step and stays there.

</details>
