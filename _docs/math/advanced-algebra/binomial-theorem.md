---
title: "The Binomial Theorem"
description: "What you get when you multiply out a power of a sum. You learn why the numbers in front of the terms are the counts of the last lesson, to write an expansion without multiplying anything, to build and read Pascal's triangle, to pick one term out of an expansion, and to judge how many terms matter when one part of the sum is small."
level: Intermediate
time: 150 min
math: true
prereqs:
  - /math/advanced-algebra/counting/
  - /math/advanced-algebra/induction/
  - /math/algebra-refresher/expressions/
next:
  - /math/advanced-algebra/polynomials-in-depth/
---

## The problem

A firm builds water tanks in the shape of a cube. The standard tank has an inner side of 2 m, so it holds $$2^3 = 8$$ cubic metres, which is 8,000 litres. A customer wants the same tank with every side 10% longer and asks how much more it will hold.

Two answers come up in the sales office.

- "Everything is 10% bigger, so it holds 10% more: 8.8 cubic metres."
- "It grows by 10% in three directions, so it holds 30% more: 10.4 cubic metres."

Nobody has to guess. The new side is 2.2 m, and

$$2.2^3 = 10.648$$

The tank holds 33.1% more. The first answer is far off. The second is close, but it is 248 litres short, and it cannot say where they went. With a longer chain of growth the same reasoning fails badly. Money at 5% a year for 12 years does not grow by $$12 \cdot 5\% = 60\%$$. It grows by 79.6%.

Look at the growth factors themselves:

$$1.1^2 = 1.21 \qquad 1.1^3 = 1.331 \qquad 1.1^4 = 1.4641$$

The digits 1, 2, 1 and 1, 3, 3, 1 and 1, 4, 6, 4, 1 are too regular to be chance. The 3 in 1.331 is the "30%" of the second answer. The digits behind it are what that answer left out.

Each of these numbers is a power of a sum, since $$1.1^3 = (1 + 0.1)^3$$. So one question stands behind all of them.

**What do you get when you multiply out $$(a + b)^n$$, and how much of it matters when b is small next to a?**

## Building the idea

### Step 1: Two brackets make an area, three make a volume

Lesson 1.3 multiplied out the square of a sum:

$$\begin{aligned} (a + b)^2 &= (a + b)(a + b) \\[4pt] &= a^2 + ab + ba + b^2 \\[4pt] &= a^2 + 2ab + b^2 \end{aligned}$$

A picture shows every term. Take a square with side $$a + b$$. One cut across and one cut down split it into four parts.

{% include figure.html name="bin-square" caption="The square of a sum is four areas. The two rectangles are the term 2ab." %}

The picture also shows the most common mistake in algebra. $$(a + b)^2$$ is not $$a^2 + b^2$$. That leaves out the two rectangles.

Now the cube. Take a cube with side $$a + b$$ and cut it three times, once for each direction. Every cut splits one side into a piece of length a and a piece of length b. The cube falls into $$2 \cdot 2 \cdot 2 = 8$$ blocks. Each block has three sides, and each side is a or b.

{% include figure.html name="bin-cube" caption="The eight blocks of a cube with side a + b, sorted by shape. The last row gives their volumes for the tank, in cubic metres." %}

- One block has the sides a, a, a. It is the old cube, with the volume $$a^3$$.
- Three blocks have the sides a, a, b. They are flat slabs that lie on three faces of the old cube. Each has the volume $$a^2b$$.
- Three blocks have the sides a, b, b. They are thin rods that lie along three of its edges. Each has the volume $$ab^2$$.
- One block has the sides b, b, b. It is the small cube that fills the corner, with the volume $$b^3$$.

$$(a + b)^3 = a^3 + 3a^2b + 3ab^2 + b^3$$

Algebra agrees. Multiply the square by one more bracket:

$$\begin{aligned} &(a + b)(a^2 + 2ab + b^2) \\[4pt] &\quad = a^3 + 2a^2b + ab^2 + a^2b + 2ab^2 + b^3 \\[4pt] &\quad = a^3 + 3a^2b + 3ab^2 + b^3 \end{aligned}$$

For the tank, $$a = 2$$ and $$b = 0.2$$:

$$\begin{aligned} 2.2^3 &= 8 + 3 \cdot 4 \cdot 0.2 + 3 \cdot 2 \cdot 0.04 + 0.008 \\[4pt] &= 8 + 2.4 + 0.24 + 0.008 = 10.648 \end{aligned}$$

Now every litre has a place. The old tank is the 8. The three slabs are the 2.4, and they are the "30% more" of the second answer. The 248 litres that it lost are the three rods and the corner: $$0.24 + 0.008 = 0.248$$ cubic metres. Divide everything by 8, and the digits from the start appear: $$1 + 0.3 + 0.03 + 0.001 = 1.331$$. The digits 1, 3, 3, 1 count blocks.

For the fourth power there is no picture, since space has only three directions. To go on, the numbers 1, 3, 3, 1 need a reason that does not lean on a picture.

### Step 2: Take one letter from each bracket

Multiply out three brackets, but do not tidy up. Keep the letters in the order of the brackets they came from:

$$\begin{aligned} (a + b)(a + b)(a + b) &= aaa + aab + aba \\[4pt] &\quad {} + abb + baa + bab \\[4pt] &\quad {} + bba + bbb \end{aligned}$$

Every product on the right is made in the same way: take one letter from the first bracket, one from the second and one from the third, and multiply them. There are two choices in each of three stages, so by the product rule of lesson 5.7 there are $$2 \cdot 2 \cdot 2 = 8$$ products. Multiplying out is nothing but making every such choice once.

{% include figure.html name="bin-pick" caption="Multiplying out three brackets makes eight products. Products with the same number of b are equal, and counting them gives the numbers in front." %}

Now tidy up. The order of the factors does not change a product, so $$aab = aba = baa = a^2b$$. Only the number of letters b matters. That turns "which number stands in front of $$a^2b$$?" into a counting question: how many of the eight products have exactly one b? Choose the one bracket that gives the b. There are $$\binom{3}{1} = 3$$ ways. In the same way $$\binom{3}{2} = 3$$ products have two letters b, $$\binom{3}{0} = 1$$ has none and $$\binom{3}{3} = 1$$ has three.

These are the blocks of the cube again. A block is a choice of a or b for each of the three directions.

Nothing in the argument needs the number three. Take n brackets.

- A product takes one letter from each bracket. There are $$2^n$$ products.
- A product with k letters b has $$n - k$$ letters a. It equals $$a^{n-k}b^k$$.
- The number of such products is the number of ways to choose the k brackets that give b. Order does not matter and no bracket is taken twice, so by lesson 5.7 it is $$\binom{n}{k}$$.

So the coefficient of $$a^{n-k}b^k$$ is $$\binom{n}{k}$$. An expression with two terms, such as $$a + b$$, is called a **binomial**. That is why the numbers $$\binom{n}{k}$$ are called **binomial coefficients**.

Try it on the fourth power, where no picture helps. The numbers $$\binom{4}{0}$$ to $$\binom{4}{4}$$ are 1, 4, 6, 4, 1:

$$(a + b)^4 = a^4 + 4a^3b + 6a^2b^2 + 4ab^3 + b^4$$

With $$a = 1$$ and $$b = 0.1$$ this reads $$1 + 0.4 + 0.06 + 0.004 + 0.0001 = 1.4641$$, the number from the start.

### Step 3: The theorem, and how to write an expansion fast

> **The binomial theorem.** For every whole number $$n \ge 0$$ and all numbers a and b,
>
> $$(a + b)^n = \sum_{k=0}^{n} \binom{n}{k}\, a^{n-k}\, b^k$$
>
> Written out:
>
> $$\begin{aligned} (a + b)^n &= a^n + n\,a^{n-1}b + \binom{n}{2}a^{n-2}b^2 \\[4pt] &\quad {} + \cdots + n\,a\,b^{n-1} + b^n \end{aligned}$$

The right side is called the **expansion** of $$(a + b)^n$$. In it a power with the exponent 0 stands for "no factor of this kind", so it counts as 1, also when a or b is 0. Read the formula for what it says about the terms.

- There are $$n + 1$$ terms, numbered by k from 0 to n. The numbering starts at 0, so the term with $$k = 2$$ is the third term.
- The power of a falls from n to 0 while the power of b rises from 0 to n. In every term the two powers add up to n.
- The coefficients read the same from the left and from the right, since $$\binom{n}{k} = \binom{n}{n-k}$$. They begin 1, n and they end n, 1.

That is enough to write an expansion without multiplying anything. Take $$(a + b)^5$$.

1. Write the letters: $$a^5,\ a^4b,\ a^3b^2,\ a^2b^3,\ ab^4,\ b^5$$.
2. Write the first half of the coefficients: 1, then 5, then $$\binom{5}{2} = \tfrac{5 \cdot 4}{2} = 10$$.
3. Mirror them: 10, 5, 1.

$$\begin{aligned} (a + b)^5 &= a^5 + 5a^4b + 10a^3b^2 + 10a^2b^3 \\[4pt] &\quad {} + 5ab^4 + b^5 \end{aligned}$$

Three checks cost a few seconds, and each one catches a different slip.

- **Count the terms.** There must be $$n + 1$$ of them, here 6.
- **Add the powers** in each term. They must give n, here 5.
- **Set $$a = b = 1$$.** The left side becomes $$2^n$$, so the coefficients must add up to $$2^n$$. Here $$1 + 5 + 10 + 10 + 5 + 1 = 32 = 2^5$$.

The third check is a habit for the whole track. An equation such as $$3x + 2 = 11$$ holds for one x only. An expansion claims more: both sides are equal for every value of the letters. So put in easy values and look.

One more look at the powers of 1.1. The fifth power is

$$\begin{aligned} 1.1^5 &= 1 + 0.5 + 0.1 + 0.01 + 0.0005 \\[4pt] &\quad {} + 0.00001 \\[4pt] &= 1.61051 \end{aligned}$$

Its digits do not show 1, 5, 10, 10, 5, 1, because a 10 does not fit into one decimal place and carries over into the next. The pattern in the digits of $$1.1^n$$ ends at $$n = 4$$. The pattern in the coefficients never ends.

### Step 4: Pascal's triangle

Write the coefficients of $$(a + b)^0$$, $$(a + b)^1$$, $$(a + b)^2$$ and so on in rows, one under the other.

{% include figure.html name="bin-pascal" caption="Pascal's triangle. Row n holds the coefficients of the nth power of a + b." %}

The triangle can be built without a single factorial. Every row begins and ends with 1, and every other number is **the sum of the two numbers above it**. This is Pascal's rule, which problem 13 of lesson 5.7 proved by counting:

$$\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}$$

Multiplying out shows the rule from another side. $$(a + b)^6$$ is $$(a + b)^5$$ times one more bracket. A term with $$a^4b^2$$ can arise in two ways only: from $$5a^4b$$ times the b of the new bracket, or from $$10a^3b^2$$ times its a. So its coefficient is $$5 + 10 = 15$$.

What to read in the triangle:

- **Rows and places are counted from 0.** Row 5 is the row that begins 1, 5. The number $$\binom{5}{2}$$ stands in row 5 at place 2, which is the third number: 10.
- **Each row reads the same in both directions.**
- **The numbers of row n add up to $$2^n$$.** Lesson 5.7 found this by counting subsets, and the check with $$a = b = 1$$ has just found it again.
- **The second number of row n is n.** The third numbers 1, 3, 6, 10, 15, 21 are the triangular numbers of lesson 5.3, since $$\binom{n}{2} = \tfrac{n(n-1)}{2}$$.
- **The largest numbers stand in the middle of a row**, and they grow fast from row to row.

Use the triangle when n is small and you want a whole row. Use the formula when you want one coefficient of a high power: $$\binom{60}{2} = \tfrac{60 \cdot 59}{2} = 1770$$ needs no 60 rows.

The triangle carries the name of Blaise Pascal, who wrote a treatise on it in 1654. It is centuries older. Al-Karaji, who worked in Baghdad, described it around the year 1000, and in China it is named after Yang Hui, who wrote about it in the 13th century.

### Step 5: Anything can stand in the brackets

The letters a and b are places to fill. A number can go there, a multiple of x, something with a minus sign, a fraction. The theorem does not care. The safe way is to put each filling into brackets of its own, to expand, and only then to simplify.

Take $$(2x - 3)^4$$. Here $$a = 2x$$ and $$b = -3$$, and row 4 of the triangle is 1, 4, 6, 4, 1.

$$\begin{aligned} (2x - 3)^4 &= (2x)^4 + 4\,(2x)^3(-3) \\[4pt] &\quad {} + 6\,(2x)^2(-3)^2 + 4\,(2x)(-3)^3 \\[4pt] &\quad {} + (-3)^4 \\[4pt] &= 16x^4 - 96x^3 + 216x^2 - 216x \\[4pt] &\quad {} + 81 \end{aligned}$$

The second term, for instance, is $$4 \cdot 8x^3 \cdot (-3) = -96x^3$$. Two things go wrong here more often than anything else.

- **The power belongs to the whole of a.** $$(2x)^3 = 8x^3$$, not $$2x^3$$.
- **The sign belongs to b.** $$(-3)^k$$ is negative when k is odd and positive when k is even. So in a power of a difference the signs take turns: plus, minus, plus, minus.

**Check** with values of x for which the left side is easy. For $$x = 1$$ the left side is $$(2 - 3)^4 = 1$$, and the right side is $$16 - 96 + 216 - 216 + 81 = 1$$. For $$x = 2$$ the left side is $$(4 - 3)^4 = 1$$ again, and the right side is $$256 - 768 + 864 - 432 + 81 = 1$$.

Notice that the coefficients 16, −96, 216, −216, 81 are not the same from both ends. Only the binomial coefficients 1, 4, 6, 4, 1 inside them are.

Often you need one term and not the whole expansion. The theorem gives every term by one formula, the **general term**:

$$\binom{n}{k}\, a^{n-k}\, b^k$$

What is the coefficient of $$x^3$$ in $$(2x - 3)^5$$? The general term is $$\binom{5}{k}(2x)^{5-k}(-3)^k$$. The power of x in it is $$5 - k$$, and that is 3 when $$k = 2$$. So the term is

$$\binom{5}{2}(2x)^3(-3)^2 = 10 \cdot 8x^3 \cdot 9 = 720x^3$$

The coefficient is 720, and five of the six terms were never written down.

### Step 6: When b is small, a few terms are enough

Every power of a sum can be brought into one standard form. Take the larger part out of the bracket:

$$(a + b)^n = a^n \left(1 + \frac{b}{a}\right)^n$$

For the tank, $$2.2^3 = 2^3 \cdot 1.1^3$$. So it is enough to understand $$(1 + x)^n$$, where x is the change as a share of what was there. With $$a = 1$$ and $$b = x$$ the theorem reads

$$(1 + x)^n = 1 + nx + \binom{n}{2}x^2 + \binom{n}{3}x^3 + \cdots + x^n$$

When x is small, $$x^2$$ is much smaller and $$x^3$$ is smaller still. For $$x = 0.01$$ they are 0.0001 and 0.000001. So the terms at the front carry almost the whole value. The expansion sorts a power by importance.

A fund pays 5% a year. What does one dollar grow to in 12 years? The factor is $$1.05^{12}$$. Row 12 of the triangle begins 1, 12, 66, 220, 495, so

$$\begin{aligned} 1.05^{12} &= 1 + 12\,(0.05) + 66\,(0.05)^2 \\[4pt] &\quad {} + 220\,(0.05)^3 + 495\,(0.05)^4 + \cdots \\[4pt] &= 1 + 0.6 + 0.165 + 0.0275 \\[4pt] &\quad {} + 0.0031 + \cdots \end{aligned}$$

These five terms add up to 1.7956. The eight terms that were left out add less than 0.0003, and the full value is 1.79586.

Every term has a meaning. Think of the 12 brackets $$(1 + 0.05)$$ as the 12 years. From each bracket a product takes either the 1 or the 0.05.

- **1** takes the 1 from every bracket. It is the dollar itself.
- **0.6** is the 12 products that take 0.05 once. Each is one year's interest on the dollar. Together they are simple interest, the "12 times 5%".
- **0.165** is the 66 products that take 0.05 twice, one for each pair of years. The product for year 3 and year 8 is $$0.05 \cdot 0.05$$: the interest of year 3 earns interest in year 8. This term is the interest on interest.
- **0.0275** is interest on interest on interest, once for each of the 220 triples of years.

{% include figure.html name="bin-terms" caption="The factor 1.05 to the power 12, term by term. The quick rule '12 times 5%' stops after the second part." %}

So the quick rule of the sales office has a name and an error. It keeps the first two terms:

$$(1 + x)^n \approx 1 + nx$$

The first term that it throws away is $$\binom{n}{2}x^2 = \tfrac{n(n-1)}{2}x^2$$, which is a little less than $$\tfrac{(nx)^2}{2}$$. As long as this is small, it is the rough size of the error, because the terms behind it are smaller still. If it comes out near 1 or above, it says only that the shortcut has failed: for a rise the true error is then larger. Notice what it depends on. It is not x alone. It is **n times x**.

| n | x | n · x | 1 + nx | with the third term | true value |
| --- | --- | --- | --- | --- | --- |
| 5 | 0.01 | 0.05 | 1.05 | 1.0510 | 1.05101 |
| 25 | 0.002 | 0.05 | 1.05 | 1.0512 | 1.05122 |
| 10 | 0.01 | 0.1 | 1.1 | 1.1045 | 1.10462 |
| 12 | 0.05 | 0.6 | 1.6 | 1.765 | 1.79586 |
| 30 | 0.05 | 1.5 | 2.5 | 3.5875 | 4.32194 |

Read the table from the top. With $$nx = 0.05$$ the shortcut is off by 0.001, and the two rows with the same nx give almost the same value. With $$nx = 0.1$$ it is off by 0.005. With $$nx = 0.6$$ it is off by 0.2, which is the fund. With $$nx = 1.5$$ it is useless, and even three terms are far off.

{% include figure.html name="bin-shortcut" caption="The twelfth power of 1 + x with two terms, with three terms and in full. All three agree near x = 0 and drift apart as x grows." %}

<div class="callout callout-warn" markdown="1">

**Small x is not enough. The product nx must be small.** Before you use $$1 + nx$$, work out nx. Then judge the error by $$\tfrac{(nx)^2}{2}$$. If that is too large for your purpose, take the third term as well, or drop the shortcut and compute the power in full with the logarithms of lesson 4.5.

</div>

Where the shortcut holds, it turns powers into mental arithmetic. It works for a fall as well as for a rise, since x may be negative:

$$\begin{aligned} 0.99^{10} &= (1 - 0.01)^{10} \\[4pt] &\approx 1 - 0.1 + 45\,(0.0001) \\[4pt] &= 0.9045 \end{aligned}$$

The true value is 0.90438. Papers have their own words for this. They keep $$1 + nx$$ and say "to first order in x". They keep the term with $$x^2$$ as well and say "to second order".

### Step 7: Put numbers in, get identities out

The theorem holds for all a and b. So every choice of a and b gives a true statement about the binomial coefficients, with no further work.

**Put $$a = 1$$ and $$b = 1$$.**

$$\binom{n}{0} + \binom{n}{1} + \binom{n}{2} + \cdots + \binom{n}{n} = 2^n$$

Lesson 5.7 needed a counting argument for this. Here it is one line.

**Put $$a = 1$$ and $$b = -1$$.** The left side is $$0^n$$, which is 0 for $$n \ge 1$$:

$$\binom{n}{0} - \binom{n}{1} + \binom{n}{2} - \binom{n}{3} + \cdots \pm \binom{n}{n} = 0$$

In row 6 this reads $$1 - 6 + 15 - 20 + 15 - 6 + 1 = 0$$. Move the terms with a minus to the other side and read the result as a count: a set has as many subsets with an even number of members as with an odd number. In the language of bit words, exactly half of all words of n bits have an even number of ones. Codes that detect errors use this: one extra bit can always make the number of ones even.

**Put $$a = 1$$ and $$b = 2$$.**

$$\sum_{k=0}^{n} \binom{n}{k}\, 2^k = 3^n$$

In row 4 this reads $$1 + 4 \cdot 2 + 6 \cdot 4 + 4 \cdot 8 + 16 = 81 = 3^4$$.

**Put $$a = \tfrac12$$ and $$b = \tfrac12$$.** The left side is $$1^n = 1$$, and every term is a binomial coefficient divided by $$2^n$$:

$$\sum_{k=0}^{n} \frac{1}{2^n} \binom{n}{k} = 1$$

There are $$2^n$$ sequences of n coin flips, and $$\binom{n}{k}$$ of them have exactly k heads: choose the flips that show heads. So each term is the share of the sequences with k heads, and the shares add up to 1, as the shares of a whole must.

{% include figure.html name="bin-heads" caption="Row 10 of the triangle as a picture: the number of sequences of ten flips with k heads." %}

Of the 1,024 sequences of ten flips, 252 have exactly five heads. That is 24.6%. "Half heads" is the most common result, and still it comes up only one time in four. Stage 14 builds a whole theory of chance on these numbers.

The method matters more than any of the four results. **When a formula holds for all values of a letter, choose values that make one side easy.**

### Step 8: Each coefficient from the one before

Divide a coefficient by its left neighbour. Nearly everything cancels:

$$\begin{aligned} \frac{\binom{n}{k+1}}{\binom{n}{k}} &= \frac{n!}{(k+1)!\,(n-k-1)!} \cdot \frac{k!\,(n-k)!}{n!} \\[4pt] &= \frac{n-k}{k+1} \end{aligned}$$

So a row can be built from left to right, with no row above it and no factorial. Start with 1. Multiply by $$\tfrac{n}{1}$$, then by $$\tfrac{n-1}{2}$$, then by $$\tfrac{n-2}{3}$$, and so on: the top counts down from n while the bottom counts up from 1. For row 10:

$$\begin{aligned} &1 \;\xrightarrow{\times \frac{10}{1}}\; 10 \;\xrightarrow{\times \frac{9}{2}}\; 45 \;\xrightarrow{\times \frac{8}{3}}\; 120 \\[4pt] &\quad \xrightarrow{\times \frac{7}{4}}\; 210 \;\xrightarrow{\times \frac{6}{5}}\; 252 \;\xrightarrow{\times \frac{5}{6}}\; 210 \end{aligned}$$

This is a recurrence in the sense of lesson 5.6, with the rule $$c_{k+1} = c_k \cdot \tfrac{n-k}{k+1}$$ and the start $$c_0 = 1$$. It explains the shape of every row.

- While $$n - k$$ is larger than $$k + 1$$, the multiplier is larger than 1 and the numbers rise. Past the middle it is smaller than 1 and they fall. For an odd n it is exactly 1 once, and the two numbers in the middle are equal, as in 1, 5, 10, 10, 5, 1.
- At $$k = n$$ the multiplier is $$\tfrac{0}{n+1} = 0$$. Every number after that is 0. The row ends by itself.

In the expansion of $$(1 + x)^n$$ each step also brings one more factor x. So a term is the term before it times $$\tfrac{n-k}{k+1}\,x$$, and the first of these multipliers is nx. That is the reason behind the warning of Step 6. If nx is well below 1, the terms shrink from the start. If nx is above 1, the terms grow before they shrink, and cutting the sum off early throws the largest part away.

Two later stages start from this lesson. Stage 9 needs the first two terms of $$(x + h)^n = x^n + n\,x^{n-1}h + \cdots$$ for a very small h. They are where the rule for the slope of a power comes from. Stage 11 asks what the recurrence does when n is a fraction such as $$\tfrac12$$. The multiplier $$\tfrac{n-k}{k+1}$$ is then never 0, so the row never ends. Isaac Newton asked that question, and his own account of it is the paper of this lesson.

## Why it works

The theorem is a counting result written in algebra. To multiply out n brackets is to take one letter from each bracket in every possible way. To collect like terms is to count how many of these ways give the same product. The product $$a^{n-k}b^k$$ arises once for each choice of the k brackets that give b, and lesson 5.7 counted those choices: $$\binom{n}{k}$$. That argument is a complete proof.

There is a second proof, by the induction of lesson 5.5. It shows why the triangle is built by addition.

> **Claim.** $$(a + b)^n = \sum_{k=0}^{n} \binom{n}{k}\, a^{n-k}\, b^k$$ for every whole number $$n \ge 0$$.
>
> **Base case.** For $$n = 0$$ both sides are 1.
>
> **Step.** Assume the claim for n. Then $$(a + b)^{n+1} = (a + b) \cdot (a + b)^n$$. Look for the terms with $$a^{n+1-k}b^k$$ in this product, for a k from 1 to n. There are two. One is the a of the new bracket times $$\binom{n}{k}a^{n-k}b^k$$. The other is the b of the new bracket times $$\binom{n}{k-1}a^{n-k+1}b^{k-1}$$. Together the coefficient is
>
> $$\binom{n}{k} + \binom{n}{k-1} = \binom{n+1}{k}$$
>
> by Pascal's rule. The terms $$a^{n+1}$$ and $$b^{n+1}$$ arise once each, and $$\binom{n+1}{0} = \binom{n+1}{n+1} = 1$$. So the claim holds for $$n + 1$$. ∎

Why are a few terms enough when nx is small? Write the coefficient as a product: $$\binom{n}{k} = \tfrac{n\,(n-1) \cdots (n-k+1)}{k!}$$. Its top has k factors, none larger than n, so it is at most $$n^k$$. For $$x \ge 0$$ that gives

$$\binom{n}{k}\, x^k \le \frac{(nx)^k}{k!}$$

Term number k is at most $$\tfrac{(nx)^k}{k!}$$. With $$nx = 0.1$$ these bounds are 0.1, then 0.005, then 0.00017: each term is a small fraction of the one before. With $$nx = 2$$ they are 2, 2, 1.33, 0.67: nothing is small until the factorial below has outgrown the power above.

<div class="callout callout-tip" markdown="1">

**Rebuild, do not memorise.** If the theorem slips away, write $$(a + b)(a + b)(a + b)$$ and ask in how many ways the product $$a^2b$$ can arise. That one question brings back the whole formula. If a coefficient slips away, add two numbers of the row above, or run the multipliers $$\tfrac{n}{1}, \tfrac{n-1}{2}, \tfrac{n-2}{3}$$. If the error of the shortcut slips away, it is the third term.

</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: A tube that has grown narrower

A machine feeds syrup into bottles through a thin steel tube. For a thick liquid that flows slowly and smoothly through a narrow tube, the volume that passes each second is proportional to the fourth power of the inner radius, as long as the pressure stays the same. This is the law of Hagen and Poiseuille. Over the years a deposit has formed on the wall of the tube, and the inner radius is now 3% smaller than when the tube was new.

(a) By what percentage has the flow fallen? (b) The operator reckons: "3% narrower, so 3% less flow." A colleague says: "The opening is an area, so 6% less." Who is closer? (c) At what loss of radius is the flow down to one half?

**Asked.** The factor $$(1 - 0.03)^4$$ as a percentage change, a judgment on two quick answers, and the x for which $$(1 - x)^4 = 0.5$$.

**Plan.** Expand with row 4 and $$b = -0.03$$. Compare the terms with the quick answers. In (c) the change is not small, so the shortcut is not to be trusted: solve with a root.

**Work.** (a) Row 4 is 1, 4, 6, 4, 1, and the signs take turns:

$$\begin{aligned} (1 - 0.03)^4 &= 1 - 4\,(0.03) + 6\,(0.03)^2 \\[4pt] &\quad {} - 4\,(0.03)^3 + (0.03)^4 \\[4pt] &= 1 - 0.12 + 0.0054 \\[4pt] &\quad {} - 0.000108 + 0.00000081 \\[4pt] &= 0.88529281 \end{aligned}$$

The flow is 88.53% of what it was. It has fallen by 11.47%.

(b) Both quick answers are far too small. The right shortcut is $$1 + nx = 1 - 4\,(0.03) = 0.88$$, a fall of 12%. The power is 4, not 1 and not 2. Here nx is $$-0.12$$, and the estimate of the error is $$\tfrac{0.12^2}{2} = 0.0072$$. The true gap is 0.0053. For a decision about maintenance, "about 12% less" is all that is needed.

The signs take turns and every term is smaller than the one before, so each step goes back over a part of the last one. That is why the sums of the first two, three and four terms land on both sides of the true value: 0.88 is below it, 0.8854 is above it, 0.885292 is below it again. The true value lies between any two neighbours. So you can see how good an early stop is without knowing the answer.

(c) Solve $$(1 - x)^4 = 0.5$$. A fourth root is a square root taken twice (lesson 1.2):

$$\begin{aligned} &1 - x = \sqrt{\sqrt{0.5}} = \sqrt{0.70711} = 0.8409 \\[4pt] &x = 0.1591 \end{aligned}$$

A loss of 15.9% of the radius halves the flow. The shortcut would have said $$1 - 4x = 0.5$$, so $$x = 12.5\%$$. That is well off, because nx is now $$-0.5$$, which is not small. At a loss of 12.5% the flow is still $$0.875^4 = 0.586$$ of the old flow.

**Close.** Check (a) by squaring twice: $$0.97^2 = 0.9409$$ and $$0.9409^2 = 0.88529281$$. Check (c) in the same way: $$0.8409^2 = 0.7071$$ and $$0.7071^2 = 0.5000$$.

**Answer:** (a) The flow has fallen by 11.5%. (b) Neither. The quick rule for a fourth power is four times the change: 12%. (c) At a loss of about 15.9% of the radius.

A small change in a quantity is multiplied by the power that the quantity stands under. That is the first thing to look for in any formula with a power in it.

### Example 2: One term out of many

In later stages you will often need a single term of an expansion: the term without x, or the term with a certain power. The skill is to find it without writing the rest.

Take $$\left(2x - \tfrac{1}{x^2}\right)^6$$. (a) Write the general term and simplify it. (b) Find the term without x. (c) Find the coefficient of $$x^3$$. (d) Is there a term with $$x^2$$?

**Asked.** The general term, and three single terms of an expansion that has seven.

**Plan.** Write the general term with $$a = 2x$$ and $$b = -\tfrac{1}{x^2}$$. Collect the number, the sign and the power of x separately. Then choose k so that the power of x is the one that is wanted.

**Work.**

<details class="check" markdown="1">
<summary>Your move: (a) the general term, with all powers of x collected into one. Then open.</summary>

$$\begin{aligned} \binom{6}{k}(2x)^{6-k}\left(-\frac{1}{x^2}\right)^k &= \binom{6}{k}\, 2^{6-k}\, (-1)^k\, x^{6-k}\, x^{-2k} \\[4pt] &= \binom{6}{k}\, 2^{6-k}\, (-1)^k\, x^{6-3k} \end{aligned}$$

Both a and b carry x. The power of x in the term is $$6 - k$$ from a and $$-2k$$ from b, together $$6 - 3k$$. Powers of the same base add (lesson 1.2).

</details>

<details class="check" markdown="1">
<summary>Your move: (b) and (c). Solve for k first. Then open.</summary>

(b) No x means the power 0. From $$6 - 3k = 0$$ comes $$k = 2$$. The term is $$\binom{6}{2} \cdot 2^4 \cdot (+1) = 15 \cdot 16 = 240$$.

(c) From $$6 - 3k = 3$$ comes $$k = 1$$. The term is $$\binom{6}{1} \cdot 2^5 \cdot (-1) \cdot x^3 = -192x^3$$. The coefficient is $$-192$$.

</details>

<details class="check" markdown="1">
<summary>Your move: (d). Then open.</summary>

$$6 - 3k = 2$$ gives $$k = \tfrac43$$, which is not a whole number. No term has $$x^2$$. The powers that occur are $$6 - 3k$$ for k from 0 to 6: they are 6, 3, 0, −3, −6, −9 and −12.

</details>

**Close.** Check all seven coefficients at once with $$x = 1$$. The left side is $$(2 - 1)^6 = 1$$. The coefficients $$\binom{6}{k}\,2^{6-k}\,(-1)^k$$ are 64, −192, 240, −160, 60, −12 and 1, and $$64 - 192 + 240 - 160 + 60 - 12 + 1 = 1$$.

**Answer:** (a) $$\binom{6}{k}\,2^{6-k}\,(-1)^k\,x^{6-3k}$$. (b) 240. (c) −192. (d) No.

### Example 3: Off the happy path. Sixty months at 3%

The traffic through a firm's data centre has grown by about 3% a month for years, and nothing suggests that it will stop. A planner must order capacity that lasts five years. The note reads: "60 months at 3% is 180% growth. Traffic will be 2.8 times today's. I order capacity for 3 times, which leaves a margin."

Is the note right? If it is not, what is the factor, and how long will the order last?

Here is the plan. Work it before you open the solution.

**Asked.** The value of $$1.03^{60}$$, a judgment on the estimate 2.8, and the month in which the traffic passes 3 times today's.

**Plan.** Name what the planner did in the words of this lesson. Work out nx. Write the first terms of the expansion and see whether they shrink. Then compute the power with a tool that does not need nx to be small, and find the month with a logarithm (lesson 4.5).

<details class="check" markdown="1">
<summary>Solution</summary>

**Work.** The planner used $$(1 + x)^n \approx 1 + nx$$ with $$n = 60$$ and $$x = 0.03$$. Here $$nx = 1.8$$. That is not small. The estimate of the error, $$\tfrac{(nx)^2}{2} = 1.62$$, is almost as large as the growth that the note counts.

The first terms, with $$\binom{60}{2} = 1770$$ and $$\binom{60}{3} = 34{,}220$$:

$$\begin{aligned} 1.03^{60} &= 1 + 1.8 + 1.593 + 0.924 + 0.395 \\[4pt] &\quad {} + 0.133 + 0.036 + \cdots \end{aligned}$$

The third term alone is 1.593, almost as large as the second. These seven terms add up to 5.88, and the terms that follow bring the sum to 5.89.

{% include figure.html name="bin-traffic" caption="The terms of two expansions. Left, they shrink from the start, and two or three are enough. Right, the largest terms come after the first, and an early stop loses most of the value." %}

A power like this is a job for logarithms:

$$\begin{aligned} &60 \ln 1.03 = 60 \cdot 0.029559 = 1.7735 \\[4pt] &1.03^{60} = e^{1.7735} = 5.89 \end{aligned}$$

The traffic will be about 5.9 times today's, twice what the note says. Capacity for 3 times today's traffic is used up when $$1.03^n = 3$$:

$$n = \frac{\ln 3}{\ln 1.03} = \frac{1.0986}{0.029559} = 37.2$$

**The wrong turn.** The note treated growth on top of growth as nothing. Over 60 months at 3% it is most of the result: simple growth adds 1.8, and growth on growth adds another 3.1.

*How to notice:* work out nx before you use $$1 + nx$$. Or ask for the doubling time. $$1.03^{24} = 2.03$$, so the traffic doubles in two years. In five years it doubles two and a half times, and two doublings alone make it 4 times as large. An estimate of 2.8 cannot be right.

**Check.** By doublings: one doubling takes $$\tfrac{\ln 2}{\ln 1.03} = 23.45$$ months, so 60 months are 2.56 doublings, and $$2^{2.56} = 5.9$$.

**Answer:** The note is wrong. The traffic will be about 5.9 times today's, not 2.8 times, and capacity for 3 times will be used up after about 37 months, a little over three years.

</details>

## What people get wrong

- **$$(a + b)^n = a^n + b^n$$.** This drops every term in the middle, and for small b it drops the most important one after the first. *How to notice:* put $$a = b = 1$$. The left side is $$2^n$$, the right side is 2.
- **The power or the sign is not carried through the whole of a or b.** $$(2x)^3$$ becomes $$2x^3$$, or $$(-3)^3$$ becomes 27. *How to notice:* write a and b in brackets before you simplify, and test the result with $$x = 1$$.
- **Counting the terms from 1.** The term with $$b^2$$ has $$k = 2$$, but it is the third term. *How to notice:* say "the term with k equal to" and not "the kth term". When a problem asks for "the fourth term", it means $$k = 3$$.
- **Reading the wrong row of the triangle.** *How to notice:* the second number of the row must be the power itself. The row for a fifth power begins 1, 5.
- **Choosing k from the power of a alone when b carries x as well.** *How to notice:* collect the power of x in the general term first, as in Example 2, and only then solve for k.
- **Using $$1 + nx$$ because x is small.** Sixty steps of 3% are not 180%. *How to notice:* work out nx and the size of the next term, $$\tfrac{(nx)^2}{2}$$. If nx is near 1 or above it, the shortcut has no meaning.
- **Expecting the coefficients of every expansion to be symmetric.** In $$(2x - 3)^4$$ they are 16, −96, 216, −216, 81. *How to notice:* only $$\binom{n}{k}$$ is symmetric. The powers of the numbers inside a and b are not.

## Your turn

Thirteen problems. Each solution is folded. Work the problem first, then open it.

### Warm-up

**1.** Expand, and check each result with one value of the letters. (a) $$(x + 2)^4$$ (b) $$(1 - x)^5$$ (c) $$(2a + b)^3$$ (d) $$\left(x + \tfrac{1}{x}\right)^4$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Row 4 is 1, 4, 6, 4, 1, with $$a = x$$ and $$b = 2$$:

$$\begin{aligned} &x^4 + 4x^3 \cdot 2 + 6x^2 \cdot 4 + 4x \cdot 8 + 16 \\[4pt] &\quad = x^4 + 8x^3 + 24x^2 + 32x + 16 \end{aligned}$$

(b) Row 5 is 1, 5, 10, 10, 5, 1, and the signs take turns because $$b = -x$$:

$$1 - 5x + 10x^2 - 10x^3 + 5x^4 - x^5$$

(c) Row 3 with $$a = 2a$$ in brackets:

$$\begin{aligned} &(2a)^3 + 3\,(2a)^2\,b + 3\,(2a)\,b^2 + b^3 \\[4pt] &\quad = 8a^3 + 12a^2b + 6ab^2 + b^3 \end{aligned}$$

(d) Row 4 with $$b = \tfrac{1}{x}$$. Each step to the right loses one x from a and one more through b, so the power of x falls by 2:

$$\begin{aligned} &x^4 + 4x^3 \cdot \frac{1}{x} + 6x^2 \cdot \frac{1}{x^2} + 4x \cdot \frac{1}{x^3} + \frac{1}{x^4} \\[4pt] &\quad = x^4 + 4x^2 + 6 + \frac{4}{x^2} + \frac{1}{x^4} \end{aligned}$$

**Check.** (a) With $$x = 1$$: $$3^4 = 81$$ and $$1 + 8 + 24 + 32 + 16 = 81$$. (b) With $$x = 1$$: $$0^5 = 0$$ and $$1 - 5 + 10 - 10 + 5 - 1 = 0$$. (c) With $$a = b = 1$$: $$3^3 = 27$$ and $$8 + 12 + 6 + 1 = 27$$. (d) With $$x = 1$$: $$2^4 = 16$$ and $$1 + 4 + 6 + 4 + 1 = 16$$.

**Answer:** (a) $$x^4 + 8x^3 + 24x^2 + 32x + 16$$. (b) $$1 - 5x + 10x^2 - 10x^3 + 5x^4 - x^5$$. (c) $$8a^3 + 12a^2b + 6ab^2 + b^3$$. (d) $$x^4 + 4x^2 + 6 + \tfrac{4}{x^2} + \tfrac{1}{x^4}$$.

</details>

**2.** Row 5 of Pascal's triangle is 1, 5, 10, 10, 5, 1. (a) Write rows 6, 7 and 8 by addition, without looking at the figure. (b) Read off $$\binom{8}{3}$$ and $$\binom{7}{4}$$. (c) The numbers of one row add up to 4,096. Which row is it? (d) A row begins 1, 12, 66. Find its fourth number with the multipliers of Step 8.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Each inner number is the sum of the two above it.

- Row 6: 1, 6, 15, 20, 15, 6, 1
- Row 7: 1, 7, 21, 35, 35, 21, 7, 1
- Row 8: 1, 8, 28, 56, 70, 56, 28, 8, 1

(b) Places are counted from 0. $$\binom{8}{3}$$ is the fourth number of row 8: 56. $$\binom{7}{4}$$ is the fifth number of row 7: 35.

(c) Row n adds up to $$2^n$$, and $$4096 = 2^{12}$$. It is row 12.

(d) The second number is 12, so this is row 12. The multipliers are $$\tfrac{12}{1}$$, $$\tfrac{11}{2}$$, $$\tfrac{10}{3}$$. The fourth number is $$66 \cdot \tfrac{10}{3} = 220$$.

**Check.** (a) The rows must add up to 64, 128 and 256. Row 8: $$2\,(1 + 8 + 28 + 56) + 70 = 256$$. (d) By the formula, $$\binom{12}{3} = \tfrac{12 \cdot 11 \cdot 10}{6} = 220$$.

**Answer:** (a) See above. (b) 56 and 35. (c) Row 12. (d) 220.

</details>

**3.** Find each coefficient without writing the whole expansion. (a) The coefficient of $$x^3$$ in $$(x + 2)^7$$. (b) The coefficient of $$a^2b^6$$ in $$(a + b)^8$$. (c) The term without x in $$\left(x + \tfrac{1}{x}\right)^6$$. (d) The coefficient of $$x^5$$ in $$(3 - x)^7$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The general term is $$\binom{7}{k}\,x^{7-k}\,2^k$$. The power of x is 3 when $$k = 4$$: $$\binom{7}{4} \cdot 2^4 = 35 \cdot 16 = 560$$.

(b) Here $$k = 6$$: $$\binom{8}{6} = \binom{8}{2} = 28$$.

(c) The general term is $$\binom{6}{k}\,x^{6-k}\,x^{-k} = \binom{6}{k}\,x^{6-2k}$$. The power is 0 when $$k = 3$$: $$\binom{6}{3} = 20$$.

(d) The general term is $$\binom{7}{k}\,3^{7-k}\,(-x)^k$$. The power of x is 5 when $$k = 5$$: $$\binom{7}{5} \cdot 3^2 \cdot (-1)^5 = 21 \cdot 9 \cdot (-1) = -189$$.

**Check.** Count (a) and (d) as in Step 2. For (a), choose the 3 brackets out of 7 that give x: 35 ways, and each such product carries $$2^4 = 16$$ from the other four brackets. For (d), choose the 5 brackets that give $$-x$$: 21 ways, and each product carries $$(-1)^5 \cdot 3^2 = -9$$. In (c), 20 is the middle number of row 6.

**Answer:** (a) 560. (b) 28. (c) 20. (d) −189.

</details>

**4.** Find the mistakes. A student expands $$(3x - 2)^3$$ like this:

$$\begin{aligned} &(3x)^3 + 3\,(3x)^2(-2) + 3\,(3x)(-2)^2 \\[4pt] &\quad {} + (-2)^3 \\[4pt] &\quad = 27x^3 - 18x^2 + 12x - 8 \end{aligned}$$

The left side of this line is right. (a) Show with one value of x that the result is wrong. (b) There are two slips. Find them. (c) Give the right expansion and check it.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Put $$x = 1$$. Then $$(3 - 2)^3 = 1$$, but $$27 - 18 + 12 - 8 = 13$$.

(b) In the second term the square was not carried to the 3: $$(3x)^2 = 9x^2$$, not $$3x^2$$. The term is $$3 \cdot 9x^2 \cdot (-2) = -54x^2$$. In the third term the binomial coefficient was lost: $$3 \cdot 3x \cdot 4 = 36x$$, not $$3x \cdot 4 = 12x$$.

(c) $$(3x - 2)^3 = 27x^3 - 54x^2 + 36x - 8$$.

**Check.** With $$x = 1$$: $$27 - 54 + 36 - 8 = 1$$. With $$x = \tfrac23$$ the bracket is 0, and $$27 \cdot \tfrac{8}{27} - 54 \cdot \tfrac49 + 36 \cdot \tfrac23 - 8 = 8 - 24 + 24 - 8 = 0$$. A test with $$x = 0$$ would have found nothing: both versions give −8. Use a value that brings every term into play.

**Answer:** (a) At $$x = 1$$ the left side is 1 and the result is 13. (b) $$(3x)^2$$ was taken as $$3x^2$$, and the coefficient 3 of the third term was lost. (c) $$27x^3 - 54x^2 + 36x - 8$$.

</details>

**5.** Powers near a round number, without a calculator. (a) Find $$11^3$$ and $$11^4$$ as powers of $$10 + 1$$. (b) Find $$11^5$$. Why are its digits not 1, 5, 10, 10, 5, 1? (c) Find $$101^3$$ and $$101^4$$. (d) Find $$99^3$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) With $$a = 10$$ and $$b = 1$$ every power of b is 1, so the terms are the binomial coefficients times powers of ten.

$$11^3 = 1000 + 3 \cdot 100 + 3 \cdot 10 + 1 = 1331$$

$$11^4 = 10{,}000 + 4000 + 600 + 40 + 1 = 14{,}641$$

(b) $$11^5 = 100{,}000 + 5 \cdot 10{,}000 + 10 \cdot 1000 + 10 \cdot 100 + 5 \cdot 10 + 1 = 161{,}051$$

The two coefficients 10 do not fit into one place each. They carry over into the place to their left: $$10 \cdot 1000$$ is one more ten thousand, and $$10 \cdot 100$$ is one more thousand.

(c) With $$a = 100$$ every coefficient has two places to itself.

$$101^3 = 1{,}000{,}000 + 30{,}000 + 300 + 1 = 1{,}030{,}301$$

$$\begin{aligned} 101^4 &= 100{,}000{,}000 + 4{,}000{,}000 + 60{,}000 \\[4pt] &\quad {} + 400 + 1 \\[4pt] &= 104{,}060{,}401 \end{aligned}$$

Read in pairs of digits, these are 1, 03, 03, 01 and 1, 04, 06, 04, 01.

(d) $$99^3 = (100 - 1)^3 = 1{,}000{,}000 - 30{,}000 + 300 - 1 = 970{,}299$$

**Check.** $$11^3 = 121 \cdot 11 = 1210 + 121 = 1331$$. For (d): $$99^2 = 9801$$ and $$9801 \cdot 99 = 980{,}100 - 9801 = 970{,}299$$.

**Answer:** (a) 1,331 and 14,641. (b) 161,051. The coefficients 10 carry over. (c) 1,030,301 and 104,060,401. (d) 970,299.

</details>

### In the wild

**6.** A block of aluminium is heated until each of its edges is 0.12% longer. For aluminium that takes a rise of about 50 °C. (a) By what percentage has the area of a face grown, and by what percentage the volume? Give the exact values. (b) Handbooks give a rule: "An area grows twice as fast as a length, and a volume three times as fast." How far off is the rule here? (c) A cube of foam swells until each edge is 20% longer. Does the rule give its new volume?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) An area goes with the square of a length and a volume with its cube. With $$x = 0.0012$$:

$$\begin{aligned} 1.0012^2 &= 1 + 2\,(0.0012) + 0.0012^2 \\[4pt] &= 1 + 0.0024 + 0.00000144 = 1.00240144 \end{aligned}$$

$$\begin{aligned} 1.0012^3 &= 1 + 3\,(0.0012) + 3\,(0.0012)^2 \\[4pt] &\quad {} + 0.0012^3 \\[4pt] &= 1 + 0.0036 + 0.00000432 \\[4pt] &\quad {} + 0.000000001728 \end{aligned}$$

The second sum is 1.003604321728. The area grows by 0.240144% and the volume by 0.360432%.

(b) The rule is $$1 + nx$$ with $$n = 2$$ and $$n = 3$$. It gives 0.24% and 0.36%. It misses 0.00014 and 0.00043 of a percentage point. Here nx is 0.0036 at most, and the error $$\tfrac{(nx)^2}{2}$$ is a few millionths. No workshop can measure the difference. The rule is as good as exact.

(c) Now $$x = 0.2$$ and $$nx = 0.6$$. The rule says 60% more volume. The true factor is $$1.2^3 = 1 + 0.6 + 0.12 + 0.008 = 1.728$$, which is 72.8% more. The rule is a rule for small changes, and a handbook that gives it should say so.

**Check.** (a) Multiply the square by one more factor: $$1.00240144 \cdot 1.0012 = 1.00240144 + 0.001202881728 = 1.003604321728$$.

**Answer:** (a) 0.240144% and about 0.3604%. (b) By less than a thousandth of a percentage point. (c) No: it says 60%, and the volume grows by 72.8%.

</details>

**7.** A credit card charges interest of 1.5% a month on what is owed, and the folder calls this "18% a year". (a) Find the true yearly rate from the first four terms of an expansion. (b) A savings account pays 0.25% a month, and the bank calls it "3% a year". Find the true yearly rate. (c) The monthly rate of the card is 6 times that of the account. The gap between the named rate and the true rate is more than 36 times as large. Why?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Twelve months multiply what is owed by $$1.015^{12}$$. Row 12 begins 1, 12, 66, 220:

$$\begin{aligned} 1.015^{12} &\approx 1 + 12\,(0.015) + 66\,(0.015)^2 \\[4pt] &\quad {} + 220\,(0.015)^3 \\[4pt] &= 1 + 0.18 + 0.01485 + 0.00074 \\[4pt] &= 1.19559 \end{aligned}$$

The next term is $$495 \cdot 0.015^4 = 0.000025$$, and it brings the sum to 1.19562. The true yearly rate is 19.56%.

(b) In the same way:

$$\begin{aligned} 1.0025^{12} &\approx 1 + 12\,(0.0025) + 66\,(0.0025)^2 \\[4pt] &\quad {} + 220\,(0.0025)^3 \\[4pt] &= 1 + 0.03 + 0.0004125 \\[4pt] &\quad {} + 0.0000034 \\[4pt] &= 1.030416 \end{aligned}$$

The true yearly rate is 3.04%.

(c) The named rate is the term nx. The gap is everything behind it, and almost all of that is the third term, $$66x^2$$. It goes with the square of x. When x is 6 times as large, $$x^2$$ is 36 times as large: $$\tfrac{0.01485}{0.0004125} = 36$$. The later terms go with $$x^3$$ and $$x^4$$ and grow faster still, which pushes the ratio of the gaps a little above 36.

**Check.** (a) By squaring: $$1.015^2 = 1.030225$$, $$1.015^4 = 1.061364$$, $$1.015^{12} = 1.061364^3 = 1.19562$$. The gaps are $$0.19562 - 0.18 = 0.01562$$ and $$0.030416 - 0.03 = 0.000416$$, and $$\tfrac{0.01562}{0.000416} = 37.5$$.

**Answer:** (a) 19.56% a year. (b) 3.04% a year. (c) The gap is mainly the term $$66x^2$$, which grows with the square of the monthly rate.

</details>

**8.** A test has ten questions, each with the answer "true" or "false". Someone who knows nothing ticks at random. (a) How many different answer sheets are there, and how many of them have exactly 5 right answers? (b) What share of the sheets has 4, 5 or 6 right answers? (c) The pass mark is 8 right answers. What share of the sheets passes? (d) A longer test has 20 questions and the pass mark 16, which is the same 80%. What share of the sheets passes now?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Two choices for each of ten questions: $$2^{10} = 1024$$ sheets. A sheet with exactly 5 right answers is a choice of the 5 questions that are right: $$\binom{10}{5} = 252$$.

(b) Row 10 is 1, 10, 45, 120, 210, 252, 210, 120, 45, 10, 1. The sheets with 4, 5 or 6 right answers number $$210 + 252 + 210 = 672$$. That is $$\tfrac{672}{1024} = 65.6\%$$.

(c) $$\binom{10}{8} + \binom{10}{9} + \binom{10}{10} = 45 + 10 + 1 = 56$$ sheets, which is $$\tfrac{56}{1024} = 5.5\%$$.

(d) Use the symmetry of the row, so that only small numbers are needed:

$$\begin{aligned} &\binom{20}{16} + \binom{20}{17} + \binom{20}{18} + \binom{20}{19} + \binom{20}{20} \\[4pt] &\qquad = 4845 + 1140 + 190 + 20 + 1 = 6196 \end{aligned}$$

There are $$2^{20} = 1{,}048{,}576$$ sheets, so the share is $$\tfrac{6196}{1{,}048{,}576} = 0.59\%$$. The same pass mark in percent is about nine times as hard to reach by luck on the longer test.

When every sheet is equally likely, as it is for someone who ticks at random, these shares are the chances of the results. Stage 14 starts there.

**Check.** (a) Row 10 must add up to 1,024: $$2\,(1 + 10 + 45 + 120 + 210) + 252 = 772 + 252 = 1024$$. (d) $$\binom{20}{4} = 4845$$ is the number of samples from Example 1 of lesson 5.7.

**Answer:** (a) 1,024 sheets, 252 of them with exactly 5 right. (b) 65.6%. (c) 5.5%. (d) 0.59%.

</details>

**9.** A steel cube with an edge of 50 mm is plated: a layer of nickel 0.02 mm thick is put on every face. (a) How much nickel is needed, in cubic millimetres? Use the expansion of $$(50 + 0.04)^3$$. (b) The quick estimate is "surface times thickness". Which terms does it leave out, and what share of the nickel are they? (c) Say for each of the three terms where on the cube that nickel sits, and how many pieces of that kind there are.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) There is a layer on both ends of every edge, so the plated cube has an edge of $$50 + 2 \cdot 0.02 = 50.04$$ mm. The nickel is the plated cube minus the steel cube:

$$\begin{aligned} 50.04^3 - 50^3 &= 3 \cdot 50^2 \cdot 0.04 \\[4pt] &\quad {} + 3 \cdot 50 \cdot 0.04^2 + 0.04^3 \\[4pt] &= 300 + 0.24 + 0.000064 \\[4pt] &= 300.240064 \end{aligned}$$

(b) The surface is $$6 \cdot 50^2 = 15{,}000$$ square millimetres, and times 0.02 mm that is 300 cubic millimetres. This is the first term. The estimate leaves out $$0.24 + 0.000064 = 0.240064$$ cubic millimetres, which is 0.08% of the nickel.

(c) Write the layer as $$b = 2t$$ with $$t = 0.02$$.

- $$3a^2b = 6\,a^2 t$$: six plates of 50 by 50 by 0.02, one on each face. Each holds 50 cubic millimetres.
- $$3ab^2 = 12\,a\,t^2$$: twelve rods of 50 by 0.02 by 0.02, one along each edge, where two plates meet. Each holds 0.02.
- $$b^3 = 8\,t^3$$: eight tiny cubes with the side 0.02, one at each corner. Each holds 0.000008.

The binomial coefficients 1, 3, 3, 1 times the powers 1, 2, 4, 8 of the 2 give 1, 6, 12, 8: one body, six faces, twelve edges and eight corners. Together that is 27, which is the identity $$\sum \binom{3}{k}\,2^k = 3^3$$ of Step 7. Cut each edge into layer, body and layer, and the plated cube falls into $$3 \cdot 3 \cdot 3$$ blocks.

**Check.** Directly: $$50.04^2 = 2504.0016$$, and $$2504.0016 \cdot 50.04 = 125{,}200.08 + 100.160064 = 125{,}300.240064$$. Minus $$50^3 = 125{,}000$$ leaves 300.240064.

**Answer:** (a) 300.24 cubic millimetres. (b) It leaves out the second and third terms, 0.08% of the nickel. (c) Six plates on the faces, twelve rods along the edges, eight small cubes at the corners.

</details>

**10.** Trust the shortcut? For each case work out nx and decide whether $$1 + nx$$ gives the factor to within 1%. Then find the factor. (a) A price rises by 0.5% a month for 12 months. (b) A deposit earns 5% a year for 40 years. (c) A battery loses 0.1% of its capacity with every charge. How much is left after 250 charges? (d) "The number of users grew by a small percentage every day for a year."

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$nx = 12 \cdot 0.005 = 0.06$$, and $$\tfrac{(nx)^2}{2} = 0.0018$$. Trust it. The shortcut gives 1.06. With the third term, $$1.06 + 66 \cdot 0.000025 = 1.06165$$, and the full value is 1.06168. The shortcut is off by 0.16%.

(b) $$nx = 40 \cdot 0.05 = 2$$. Do not trust it. The shortcut says 3. With logarithms, $$40 \ln 1.05 = 40 \cdot 0.04879 = 1.9516$$ and $$e^{1.9516} = 7.04$$. The deposit grows to 7 times its size, not 3 times.

(c) $$nx = 250 \cdot (-0.001) = -0.25$$, and $$\tfrac{(nx)^2}{2} = 0.031$$, which is 4% of the result. That is too much for 1%. Take the third term:

$$\begin{aligned} 0.999^{250} &\approx 1 - 0.25 + \binom{250}{2}(0.001)^2 \\[4pt] &= 0.75 + 31{,}125 \cdot 0.000001 = 0.7811 \end{aligned}$$

The full value is 0.7787. The shortcut 0.75 is 3.7% too low. Three terms are 0.3% too high, which is good enough. About 78% of the capacity is left.

(d) It cannot be decided. The number of steps is known, $$n = 365$$, but "small" is not a number. With 0.01% a day, $$nx = 0.0365$$ and the shortcut is fine: 1.0365 against a true 1.0372. With 0.5% a day, $$nx = 1.8$$ and the shortcut is useless: 2.8 against a true 6.2. The daily percentage is what is missing.

**Check.** (c) With logarithms: $$250 \ln 0.999 = 250 \cdot (-0.0010005) = -0.25013$$ and $$e^{-0.25013} = 0.7787$$. (d) $$365 \ln 1.005 = 1.8205$$ and $$e^{1.8205} = 6.17$$.

**Answer:** (a) Yes: 1.0617, and the shortcut gives 1.06. (b) No: 7.04, not 3. (c) No: 0.779, and three terms give 0.781. (d) It cannot be decided without the daily rate.

</details>

### Stretch

**11.** Identities. (a) Step 7 found $$\sum_{k=0}^{n} \binom{n}{k}\,2^k = 3^n$$ from the theorem. Find it again by counting in two ways: n letters are sorted into three trays marked "in", "out" and "hold". (b) Find $$\sum_{k=0}^{n} \binom{n}{k}\,3^k$$ and $$\sum_{k=0}^{n} \binom{n}{k}\,(-2)^k$$, and check both for $$n = 3$$. (c) Problem 13 of lesson 5.7 showed that $$k\binom{n}{k} = n\binom{n-1}{k-1}$$. Use it to show that $$\sum_{k=0}^{n} k\binom{n}{k} = n \cdot 2^{n-1}$$. What does this say about the average number of heads in n coin flips? (d) The largest number of row 2n is the middle one, $$\binom{2n}{n}$$. Show that $$\tfrac{4^n}{2n+1} \le \binom{2n}{n} \le 4^n$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) First count: every letter goes into one of three trays, so there are $$3^n$$ ways. Second count: sort the ways by the number k of letters that do not go on hold. Choose those k letters in $$\binom{n}{k}$$ ways, and send each of them to "in" or to "out" in $$2^k$$ ways. The other letters go on hold. Every way of sorting is made exactly once, for exactly one k. So $$\sum \binom{n}{k}\,2^k = 3^n$$.

(b) Put $$a = 1$$ with $$b = 3$$, and $$a = 1$$ with $$b = -2$$:

$$\sum_{k=0}^{n} \binom{n}{k}\,3^k = 4^n \qquad \sum_{k=0}^{n} \binom{n}{k}\,(-2)^k = (-1)^n$$

For $$n = 3$$: $$1 + 9 + 27 + 27 = 64 = 4^3$$ and $$1 - 6 + 12 - 8 = -1$$.

(c) The term with $$k = 0$$ is 0. For the others replace $$k\binom{n}{k}$$ by $$n\binom{n-1}{k-1}$$ and take the n out of the sum:

$$\sum_{k=1}^{n} k\binom{n}{k} = n \sum_{k=1}^{n} \binom{n-1}{k-1} = n \cdot 2^{n-1}$$

The last sum runs through the whole of row $$n - 1$$, which adds up to $$2^{n-1}$$. The left side counts all heads in all $$2^n$$ sequences of n flips: a sequence with k heads adds k, and there are $$\binom{n}{k}$$ such sequences. So the average number of heads in a sequence is $$\tfrac{n \cdot 2^{n-1}}{2^n} = \tfrac{n}{2}$$. Half of the flips, as everyone expects, and here it is proved.

(d) Row 2n adds up to $$2^{2n} = 4^n$$. One number of a sum of positive numbers is at most the sum, which gives $$\binom{2n}{n} \le 4^n$$. The row has $$2n + 1$$ numbers, and the largest of them is at least their average, $$\tfrac{4^n}{2n+1}$$.

**Check.** (c) For $$n = 4$$: $$0 + 4 + 12 + 12 + 4 = 32 = 4 \cdot 2^3$$. (d) For $$n = 5$$: $$\tfrac{1024}{11} = 93.1 \le 252 \le 1024$$.

**Answer:** (a) See above. (b) $$4^n$$ and $$(-1)^n$$. (c) The average number of heads is $$\tfrac{n}{2}$$. (d) See above.

</details>

**12.** How fast does a power change? Lesson 3.2 measured the average rate of change of a function between two inputs: the change of the output divided by the change of the input. (a) For $$f(x) = x^3$$, expand $$(x + h)^3$$ and simplify $$\tfrac{(x + h)^3 - x^3}{h}$$. (b) Evaluate the result at $$x = 2$$ for $$h = 0.1$$, 0.01 and 0.001. Which number do the values approach? (c) Do the same for $$f(x) = x^n$$ with any whole number $$n \ge 1$$. Which term of the result has no h in it? (d) For $$f(x) = x^5$$, find the average rate of change from 1 to 1.01 exactly.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$(x + h)^3 = x^3 + 3x^2h + 3xh^2 + h^3$$. The $$x^3$$ cancels, and every term that is left has a factor h:

$$\begin{aligned} \frac{(x + h)^3 - x^3}{h} &= \frac{3x^2h + 3xh^2 + h^3}{h} \\[4pt] &= 3x^2 + 3xh + h^2 \end{aligned}$$

(b) At $$x = 2$$ this is $$12 + 6h + h^2$$: 12.61, then 12.0601, then 12.006001. The values approach 12, which is $$3x^2$$ at $$x = 2$$.

(c) By the theorem, with $$a = x$$ and $$b = h$$:

$$(x + h)^n - x^n = n\,x^{n-1}h + \binom{n}{2}x^{n-2}h^2 + \cdots + h^n$$

Divide by h:

$$\frac{(x + h)^n - x^n}{h} = n\,x^{n-1} + \binom{n}{2}x^{n-2}h + \cdots + h^{n-1}$$

Only the first term, $$n\,x^{n-1}$$, has no h. All the others carry at least one factor h and shrink away as h does.

(d) With $$n = 5$$, $$x = 1$$ and $$h = 0.01$$ the result of (c) is

$$\begin{aligned} &5 + 10h + 10h^2 + 5h^3 + h^4 \\[4pt] &\quad = 5 + 0.1 + 0.001 + 0.000005 \\[4pt] &\quad {} + 0.00000001 \\[4pt] &\quad = 5.10100501 \end{aligned}$$

Stage 9 gives the number $$n\,x^{n-1}$$ a name, the derivative of $$x^n$$, and builds on this very calculation. You have just found its most used rule.

**Check.** (b) Directly for $$h = 0.1$$: $$\tfrac{2.1^3 - 8}{0.1} = \tfrac{9.261 - 8}{0.1} = 12.61$$. (d) By the pattern of problem 5, $$101^5 = 10{,}510{,}100{,}501$$. So $$1.01^5 = 1.0510100501$$ and $$\tfrac{1.01^5 - 1}{0.01} = 5.10100501$$.

**Answer:** (a) $$3x^2 + 3xh + h^2$$. (b) 12.61, 12.0601, 12.006001. They approach 12. (c) The term $$n\,x^{n-1}$$. (d) 5.10100501.

</details>

**13.** A number between 2 and 3. Lesson 4.2 met the numbers $$\left(1 + \tfrac{1}{n}\right)^n$$ as the balance of an account whose interest is paid in n parts. (a) Expand with the theorem and show that the first two terms are 1 and 1 for every n. (b) Show that term number k is at most $$\tfrac{1}{k!}$$. (c) Show that $$\tfrac{1}{k!} \le \tfrac{1}{2^{k-1}}$$ for $$k \ge 1$$. (d) Conclude with the geometric series of lesson 5.4 that $$2 \le \left(1 + \tfrac{1}{n}\right)^n < 3$$ for every n.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) With $$a = 1$$ and $$b = \tfrac{1}{n}$$, term number k is $$\binom{n}{k}\,\tfrac{1}{n^k}$$. For $$k = 0$$ it is 1. For $$k = 1$$ it is $$n \cdot \tfrac{1}{n} = 1$$.

(b) Write the coefficient as a product and give each of its k factors one of the k factors n below:

$$\begin{aligned} \binom{n}{k}\frac{1}{n^k} &= \frac{n\,(n-1) \cdots (n-k+1)}{k!\; n^k} \\[4pt] &= \frac{1}{k!} \cdot \frac{n}{n} \cdot \frac{n-1}{n} \cdots \frac{n-k+1}{n} \le \frac{1}{k!} \end{aligned}$$

Every fraction behind $$\tfrac{1}{k!}$$ is at most 1.

(c) $$k! = 2 \cdot 3 \cdots k$$ has $$k - 1$$ factors, and each is at least 2. So $$k! \ge 2^{k-1}$$, and the reciprocals compare the other way round.

(d) All terms are positive, so the sum is at least its first two terms: $$1 + 1 = 2$$. For the upper bound use (b) and (c) on the terms from $$k = 1$$ on:

$$\begin{aligned} &\left(1 + \frac{1}{n}\right)^n \\[4pt] &\quad \le 1 + \left(1 + \frac12 + \frac14 + \cdots + \frac{1}{2^{n-1}}\right) \\[4pt] &\quad < 1 + 2 = 3 \end{aligned}$$

The bracket is the start of a geometric series with the sum 2, and a start of it stays below 2.

**Check.** For $$n = 10$$ the terms are 1, 1, 0.45, 0.12, 0.021 and so on, each below its bound 1, 1, 0.5, 0.167, 0.042, and the sum is 2.594. For $$n = 1000$$ the sum is 2.717.

As n grows, the fractions in (b) come close to 1 and term number k comes close to $$\tfrac{1}{k!}$$. That points to $$e = 1 + 1 + \tfrac12 + \tfrac16 + \tfrac{1}{24} + \cdots$$, whose first six terms give 2.717. Stage 11 makes this exact.

**Answer:** See the solution. Every one of these powers lies between 2 and 3, so the number e of lesson 4.2, which they close in on, cannot be above 3. It is not 3 either: the bound for $$k = 3$$ is $$\tfrac16$$ and not $$\tfrac14$$, so all the powers stay below $$3 - \tfrac{1}{12}$$.

</details>

## In a paper

Isaac Newton, two letters to Henry Oldenburg, written for Leibniz, of 13 June and 24 October 1676. English translation by Eva M. Sanford in D. E. Smith, A Source Book in Mathematics, McGraw-Hill, 1929, pages 224 to 228.

Leibniz had asked about Newton's work with infinite series. In the second letter Newton tells how it began, "towards the beginning of my study of Mathematics". He had read John Wallis on the areas under the curves $$(1 - x^2)^{0/2}$$, $$(1 - x^2)^{1/2}$$, $$(1 - x^2)^{2/2}$$, $$(1 - x^2)^{3/2}$$ and so on. Every second one of these has a whole power and can be multiplied out, so its area was known. Newton wanted the curves in between, the first of which is the circle, and he studied the numbers that the known ones gave:

> Moreover, in the alternate Areas given, these were the figures of the powers of the eleventh number, namely, $$11^0$$, $$11^1$$, $$11^2$$, $$11^3$$, $$11^4$$. That is, first 1, then 1, 1, thirdly 1, 2, 1, fourth, 1, 3, 3, 1, fifth 1, 4, 6, 4, 1, &c. Therefore, I sought a method of deriving the remaining elements in these Series, having given the two first figures. I found that when the second figure m was supplied, the rest would be produced by continuous multiplication of the terms of this Series: $$\tfrac{m-0}{1} \times \tfrac{m-1}{2} \times \tfrac{m-2}{3} \times \tfrac{m-3}{4} \times \tfrac{m-4}{5}$$ &c. For Example: Let (second term) $$m = 4$$, then the third term will be $$4 \times \tfrac{m-1}{2}$$, that is 6; and $$6 \times \tfrac{m-2}{3}$$, that is 4, the fourth; and $$4 \times \tfrac{m-3}{4}$$, that is 1, the fifth; and $$1 \times \tfrac{m-4}{5}$$, that is 0, the sixth at which the series ended in this case.

Then he puts $$m = \tfrac12$$ into the same rule, although half a bracket means nothing, and gets a series that does not end. The first letter states the general result for a power $$\tfrac{m}{n}$$ of a sum $$P + PQ$$, and says of that power:

> This may be a Whole Number or (so to speak) a Broken Number; a positive number or a negative one.

**Read it with this lesson.**

- "The figures of the powers of the eleventh number" are the digits of the powers of 11. Newton saw in them what the opening of this lesson saw in the powers of 1.1.
- "The second figure m" is the second number of a row. It is the power itself, as Step 4 noted.
- "Continuous multiplication" means that each term is the one before it times the next fraction. This is the recurrence of Step 8, with the multiplier $$\tfrac{m-k}{k+1}$$.
- "A Broken Number" is a fraction. The word fraction itself comes from the Latin for "broken".
- In the first letter Newton writes $$P + PQ$$ for the sum. That is $$P\,(1 + Q)$$: the larger part is taken out of the bracket, as at the start of Step 6.
- Newton gives a rule and tests it. He gives no proof, and for a fraction m the counting proof of Step 2 has nothing to count. A proof for fractions came much later and belongs to Stage 11.

<details class="check" markdown="1">
<summary>Work it: check Newton's numbers, run his rule and test where it leads. Then open.</summary>

(a) Check the "figures" for $$11^0$$ to $$11^4$$. Does the pattern go on to $$11^5$$? (b) Run the rule for $$m = 5$$ and $$m = 6$$ until it gives 0. (c) Show that the fraction that takes term number k to the next one, $$\tfrac{m-k}{k+1}$$, is the multiplier of Step 8. Why does the series end when m is a whole number? (d) Run the rule for $$m = \tfrac12$$ and find the first five numbers. Why does this series never end? (e) Test the result on a square root that you know: $$\sqrt{1.21} = 1.1$$, so use $$x = 0.21$$. (f) Newton tested by squaring. Multiply $$1 + \tfrac{x}{2} - \tfrac{x^2}{8}$$ by itself. (g) Try $$x = 3$$, where $$\sqrt{1 + 3} = 2$$. What happens, and what does it say about the rule?

**Asked.** A check of the quoted numbers, three runs of a recurrence, two tests of the series for a square root, and the limits of the rule.

**Plan.** Use the recurrence $$c_{k+1} = c_k \cdot \tfrac{m-k}{k+1}$$ with $$c_0 = 1$$. For the tests, the coefficients belong to $$(1 + x)^m$$: the series is $$c_0 + c_1 x + c_2 x^2 + \cdots$$.

**Work.** (a) $$11^0 = 1$$, $$11^1 = 11$$, $$11^2 = 121$$, $$11^3 = 1331$$ and $$11^4 = 14{,}641$$. The figures are the rows 1, then 1, 1, then 1, 2, 1, then 1, 3, 3, 1, then 1, 4, 6, 4, 1, as Newton says. It stops there: $$11^5 = 161{,}051$$, because the coefficients 10 carry over (problem 5). Newton lists the powers up to the fourth and no further.

(b) For $$m = 5$$ the fractions are $$\tfrac51, \tfrac42, \tfrac33, \tfrac24, \tfrac15, \tfrac06$$, and the numbers are 1, 5, 10, 10, 5, 1, 0. For $$m = 6$$ the fractions are $$\tfrac61, \tfrac52, \tfrac43, \tfrac34, \tfrac25, \tfrac16, \tfrac07$$, and the numbers are 1, 6, 15, 20, 15, 6, 1, 0. These are rows 5 and 6 of the triangle.

(c) Step 8 found $$\binom{n}{k+1} = \binom{n}{k} \cdot \tfrac{n-k}{k+1}$$, which is Newton's fraction with n written for m. When m is a whole number, the fraction for $$k = m$$ has $$m - m = 0$$ on top. That term is 0, and so is every term after it, since each is a multiple of the one before.

(d) The fractions are $$\tfrac{1/2}{1} = \tfrac12$$, then $$\tfrac{1/2 - 1}{2} = -\tfrac14$$, then $$\tfrac{1/2 - 2}{3} = -\tfrac12$$, then $$\tfrac{1/2 - 3}{4} = -\tfrac58$$. The numbers begin with $$c_0 = 1$$ and $$c_1 = \tfrac12$$, and they go on:

$$\begin{aligned} c_2 &= \frac12 \cdot \left(-\frac14\right) = -\frac18 \\[4pt] c_3 &= -\frac18 \cdot \left(-\frac12\right) = \frac{1}{16} \\[4pt] c_4 &= \frac{1}{16} \cdot \left(-\frac58\right) = -\frac{5}{128} \end{aligned}$$

The top of a fraction is $$\tfrac12 - k$$ with a whole number k. That is never 0, so no term is ever 0.

(e) With $$x = 0.21$$ the rule says

$$\begin{aligned} \sqrt{1.21} &\approx 1 + \frac{0.21}{2} - \frac{0.21^2}{8} + \frac{0.21^3}{16} \\[4pt] &\qquad {} - \frac{5 \cdot 0.21^4}{128} \\[4pt] &= 1 + 0.105 - 0.0055125 \\[4pt] &\qquad {} + 0.0005788 - 0.0000760 \end{aligned}$$

The sums of the first two, three, four and five terms are 1.105, 1.0994875, 1.1000663 and 1.0999903. They close in on 1.1 from both sides.

(f) Multiply every term by every term and collect the powers of x:

$$\begin{aligned} \left(1 + \frac{x}{2} - \frac{x^2}{8}\right)^2 &= 1 + x + \left(\frac14 - \frac14\right)x^2 \\[4pt] &\quad {} - \frac{x^3}{8} + \frac{x^4}{64} \\[4pt] &= 1 + x - \frac{x^3}{8} + \frac{x^4}{64} \end{aligned}$$

The square is $$1 + x$$ up to terms with $$x^3$$ and beyond. Take one more term of the series, $$+\tfrac{x^3}{16}$$, and it adds $$2 \cdot \tfrac{x^3}{16} = \tfrac{x^3}{8}$$ to the square, which removes the term with $$x^3$$. This is what Newton reports of his own test: he multiplied his series for $$(1 - x^2)^{1/2}$$ by itself, "and $$1 - xx$$ resulted, the remaining terms vanishing into infinity by the continuance of the series".

(g) With $$x = 3$$ the terms are $$1$$, $$1.5$$, $$-1.125$$, $$1.6875$$, $$-3.164$$ and $$6.645$$. They grow, and the sums jump further and further away from 2. The rule gives a true square root only when the terms shrink, and that needs x to be smaller than 1 in size. For a whole m the sum ends, so the question never comes up. For a fraction m it decides everything.

**Check.** (e) $$1.1^2 = 1.21$$, and the five-term sum squared is $$1.0999903^2 = 1.20998$$. (f) With $$x = 0.21$$ the left side is $$1.0994875^2 = 1.208873$$. The right side is $$1.21 - 0.0011576 + 0.0000304 = 1.208873$$ as well.

**Answer:** (a) The figures are right up to $$11^4$$, and the pattern stops at $$11^5 = 161{,}051$$. (b) 1, 5, 10, 10, 5, 1, 0 and 1, 6, 15, 20, 15, 6, 1, 0. (c) It is the same multiplier, and it is 0 at $$k = m$$. (d) $$1,\ \tfrac12,\ -\tfrac18,\ \tfrac{1}{16},\ -\tfrac{5}{128}$$. (e) The sums 1.105, 1.09949, 1.10007, 1.09999 close in on 1.1. (f) $$1 + x - \tfrac{x^3}{8} + \tfrac{x^4}{64}$$. (g) The terms grow and the sums do not settle. The rule needs x between −1 and 1.

</details>

## In code

Optional. Nothing later depends on it.

The program builds Pascal's triangle by addition, expands a power of $$px + q$$, and runs Newton's rule with exact fractions.

```python
from fractions import Fraction
from math import comb


def pascal(last):
    """Rows 0 to last of Pascal's triangle, built by addition."""
    rows, row = [], [1]
    for _ in range(last + 1):
        rows.append(row)
        inner = [row[i] + row[i + 1] for i in range(len(row) - 1)]
        row = [1] + inner + [1]
    return rows


def expand(p, q, n):
    """Coefficients of (p x + q)^n, from the highest power down."""
    return [comb(n, k) * p ** (n - k) * q**k for k in range(n + 1)]


def newton(m, count):
    """The first coefficients of (1 + x)^m, each from the one before."""
    out, c = [], Fraction(1)
    for k in range(count):
        out.append(c)
        c = c * (m - k) / (k + 1)
    return out


if __name__ == "__main__":
    for row in pascal(6):
        print(*row)
    print(pascal(10)[10] == [comb(10, k) for k in range(11)])
    print(expand(2, -3, 4))
    print(*newton(Fraction(4), 7))
    print(*newton(Fraction(1, 2), 6))
```

```text
1
1 1
1 2 1
1 3 3 1
1 4 6 4 1
1 5 10 10 5 1
1 6 15 20 15 6 1
True
[16, -96, 216, -216, 81]
1 4 6 4 1 0 0
1 1/2 -1/8 1/16 -5/128 7/256
```

The line `True` says that row 10 built by addition equals row 10 from the formula. The next line is the expansion of $$(2x - 3)^4$$ from Step 5. The last two lines are Newton's rule for $$m = 4$$, where it ends, and for $$m = \tfrac12$$, where it does not.

**Task.** Write a function `partial(m, x, count)` that adds the first `count` terms of $$(1 + x)^m$$ with the coefficients from `newton`. Use it to print the sums for $$\sqrt{1.21}$$ with 2 to 6 terms. Then find how many terms of $$1.03^{60}$$ are needed to come within 1% of the true value.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def partial(m, x, count):
    """The sum of the first count terms of (1 + x)^m."""
    coefficients = newton(Fraction(m), count)
    return float(sum(c * Fraction(x) ** k for k, c in enumerate(coefficients)))


for count in range(2, 7):
    print(count, round(partial(Fraction(1, 2), Fraction(21, 100), count), 6))

true = 1.03**60
count = 1
while abs(partial(60, Fraction(3, 100), count) / true - 1) > 0.01:
    count += 1
print(count, round(partial(60, Fraction(3, 100), count), 4), round(true, 4))
```

```text
2 1.105
3 1.099487
4 1.100066
5 1.09999
6 1.100002
6 5.8446 5.8916
```

Two terms of the square root are already within half a percent, because here $$nx = \tfrac12 \cdot 0.21$$ is small. The power $$1.03^{60}$$ of Example 3 needs six terms to come within 1%, because there $$nx = 1.8$$.

</details>
