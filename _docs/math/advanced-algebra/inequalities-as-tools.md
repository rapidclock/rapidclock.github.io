---
title: "Inequalities as Tools"
description: "How to say something certain about a quantity that you cannot or need not work out exactly. You learn to bound an expression from above and from below, to add up errors with the triangle inequality, to find a least cost or a largest size with the inequality of the means and no calculus, to use the Cauchy-Schwarz inequality for sums of products, and to judge from the case of equality whether a bound can be reached."
level: Intermediate
time: 150 min
math: true
prereqs:
  - /math/algebra-refresher/inequalities-and-absolute-value/
  - /math/algebra-refresher/quadratics/
  - /math/advanced-algebra/sum-and-product-notation/
  - /math/advanced-algebra/arithmetic-and-geometric-sequences/
next:
  - /math/advanced-algebra/partial-fractions/
---

## The problem

A workshop tests an electric heater before it goes on sale. The voltmeter shows 230 V and is accurate to within 2 V. The ammeter shows 6.5 A and is accurate to within 0.1 A. The power is voltage times current:

$$P = U \cdot I = 230 \cdot 6.5 = 1495 \ \text{W}$$

The label has to state the power and how far off that figure can be. How large can the error of the 1495 W be at most?

Two quick answers come up.

- "The errors are 2 and 0.1. This is a product, so multiply them: 0.2 W."
- "Add them: 2.1 W."

Both are far too small. Take the worst case, 232 V and 6.6 A. Then the power is $$232 \cdot 6.6 = 1531.2$$ W, which is 36.2 W above the label.

Trying the worst case worked here because there were only two numbers. A formula with ten measured numbers has $$2^{10} = 1024$$ corners to try, and it is not even clear that the worst case sits in a corner. A method is needed.

Notice also what kind of question this is. There is no exact answer to find. The true power is not known, and it stays unknown. What can be found is a limit that the truth surely does not pass. Until now, nearly every question in this track was "what is it?". From here on, more and more questions are "how large can it be at most, and how small at least?". Outside a textbook that is the more common question, because measured numbers have errors, sums have too many terms, and the future is not known. In many papers the sign ≤ does as much of the work as the sign =.

**When you cannot know a quantity exactly, what can you still say about it for certain?**

Three inequalities do most of this work in all of mathematics: the triangle inequality, the inequality of the means, and the Cauchy-Schwarz inequality. Lessons 1.5 and 5.2 stated the first two without proof. This lesson proves all three. More important, it shows how they are used.

## Building the idea

### Step 1: A bound gives up exactness and buys certainty

An **upper bound** for a quantity is a number that the quantity surely does not exceed. A **lower bound** is a number that it surely does not fall below. The two together box the quantity in. For the heater, the two extreme cases give

$$1459.2 \le P \le 1531.2$$

A bound does not have to be the best possible one. "The heater draws less than 2000 W" is a true upper bound as well, and for choosing a fuse it is good enough. A bound that can actually be reached is called **sharp**. A crude bound that is easy to get often serves better than a sharp one that is hard to get. Part of the skill is to judge how much care the purpose deserves.

Bounds are worked with by a few rules. They all come from lesson 1.5.

- **Sums.** Upper bounds add. If $$a \le A$$ and $$b \le B$$, then $$a + b \le A + B$$. Lower bounds add in the same way.
- **Products of positive numbers.** If $$0 \le a \le A$$ and $$0 \le b \le B$$, then $$ab \le AB$$.
- **Differences.** A difference $$a - b$$ is large when a is large and b is small. An upper bound for it needs an upper bound for a and a lower bound for b.
- **Fractions of positive numbers.** A fraction grows when its top grows or its bottom shrinks. For an upper bound: top up, bottom down. For a lower bound: top down, bottom up.

The last rule is the one that trips people up. Try it on $$f(x) = \dfrac{3x + 2}{x^2 + 1}$$ for x between 1 and 2. The top lies between 5 and 8. The bottom lies between 2 and 5. So

$$\frac{5}{5} \le f(x) \le \frac{8}{2} \qquad\text{that is}\qquad 1 \le f(x) \le 4$$

Now the true values: $$f(1) = 2.5$$ and $$f(2) = 1.6$$, and in between the function stays between these two. The bounds 1 and 4 are true, but they are loose. The reason is that the largest top occurs at $$x = 2$$ and the smallest bottom at $$x = 1$$, and x cannot be both. That is typical. A bound that is built piece by piece assumes that everything goes wrong at the same time. It is safe. It is not always sharp.

If a sharper bound is needed, cut the range into pieces. For x between 1 and 1.5, the top is at most 6.5 and the bottom at least 2, so $$f(x) \le 3.25$$. For x between 1.5 and 2, the top is at most 8 and the bottom at least 3.25, so $$f(x) \le \frac{8}{3.25}$$, which is below 2.47. On the whole range $$f(x) \le 3.25$$, which is better than 4.

### Step 2: The triangle inequality: sizes add at most

Lesson 1.5 read $$\lvert x \rvert$$ as the distance of x from zero, the size of x without its sign. It also stated this fact:

> **Triangle inequality.** For all numbers a and b,
>
> $$\lvert a + b \rvert \le \lvert a \rvert + \lvert b \rvert$$
>
> The two sides are equal exactly when a and b have the same sign or one of them is 0.

Think of it as a walk. You stand at a and take a step of the size of b. If the step leads away from zero, the sizes add. If it leads towards zero, they cancel in part.

{% include figure.html name="ineq-step" caption="Standing at 5, a step of size 3 ends at 8 or at 2. The size of the sum is at most the sum of the sizes, and at least their difference." %}

The proof takes two lines. Every number lies between its size taken negative and its size: $$-\lvert a \rvert \le a \le \lvert a \rvert$$, and the same holds for b. Add the two chains:

$$-(\lvert a \rvert + \lvert b \rvert) \le a + b \le \lvert a \rvert + \lvert b \rvert$$

A number between $$-c$$ and c has a size of at most c. That is the statement. ∎

Used again and again, it holds for any number of terms, and with the sum sign of lesson 5.1 it reads

$$\left\lvert \sum_{k=1}^{n} a_k \right\rvert \le \sum_{k=1}^{n} \lvert a_k \rvert$$

In words: **errors can cancel, but together they are never larger than the sum of their sizes.**

Here is a use. A till adds 1,000 prices, and each was rounded to the nearest cent. Every rounded price is off by at most half a cent. The error of the total is the sum of the 1,000 single errors, so it is at most $$1000 \cdot 0.005 = 5$$ dollars. In practice the errors cancel to a large part, and Stage 14 shows that the total is typically off by less than 10 cents. But 5 dollars is the figure that can be guaranteed.

And a difference? $$a - b$$ is $$a + (-b)$$, and $$-b$$ has the same size as b. So $$\lvert a - b \rvert \le \lvert a \rvert + \lvert b \rvert$$ as well. **Errors add even when the numbers are subtracted.** Step 4 shows why that matters.

### Step 3: Slip in a middle term

The error of a product is not a sum of errors. One move turns it into one.

Write the true voltage as $$230 + \Delta U$$ and the true current as $$6.5 + \Delta I$$. The sign Δ is the capital delta of lesson 2.1, where it meant "the change in". Here the change is an error: ΔU, read "delta U", is the true voltage minus the measured one. All that is known is $$\lvert \Delta U \rvert \le 2$$ and $$\lvert \Delta I \rvert \le 0.1$$. Multiply out:

$$\begin{aligned} &(230 + \Delta U)(6.5 + \Delta I) \\[4pt] &\quad = 1495 + 230 \cdot \Delta I + 6.5 \cdot \Delta U \\[4pt] &\quad {} + \Delta U \cdot \Delta I \end{aligned}$$

The error of the power is everything after the 1495. It is a sum of three terms, and for a sum there is the triangle inequality:

$$\begin{aligned} \lvert \text{error} \rvert &\le 230 \cdot 0.1 + 6.5 \cdot 2 + 2 \cdot 0.1 \\[4pt] &= 23 + 13 + 0.2 \\[4pt] &= 36.2 \end{aligned}$$

{% include figure.html name="ineq-label" caption="The product as an area. The errors add two strips and a small corner to the rectangle: 23 W, 13 W and 0.2 W. The strips are far larger than the errors themselves, because each error is multiplied by the other quantity." %}

The picture shows what the two quick answers missed. The errors are not multiplied with each other, and they are not simply added. **Each error is multiplied by the other quantity.** For measured values a and b with the errors Δa and Δb:

$$\begin{aligned} &\lvert (a + \Delta a)(b + \Delta b) - ab \rvert \\[4pt] &\quad \le \lvert a \rvert\,\lvert \Delta b \rvert + \lvert b \rvert\,\lvert \Delta a \rvert + \lvert \Delta a \rvert\,\lvert \Delta b \rvert \end{aligned}$$

The last term is the product of two small numbers and is usually dropped. Divide what is left by $$\lvert ab \rvert$$ and you get a rule that engineers use every day: **in a product, the relative errors add.** Here $$\frac{2}{230} = 0.87\%$$ and $$\frac{0.1}{6.5} = 1.54\%$$. Together that is 2.41%, and 2.41% of 1495 W is 36.0 W.

The same calculation is often written with a term slipped into the middle. For true values $$a'$$ and $$b'$$:

$$\begin{aligned} a'b' - ab &= a'b' - a'b + a'b - ab \\[4pt] &= a'\,(b' - b) + b\,(a' - a) \end{aligned}$$

The term $$a'b$$ is subtracted and added again. Nothing has changed, but now each part holds one error only. This move, add and subtract something in the middle and then use the triangle inequality, is the most used move in the proofs about limits in Stage 8.

### Step 4: The triangle inequality from below

How small can the size of a sum be? Look at the walk again. From a, a step of the size of b cannot bring you closer to zero than $$\lvert a \rvert - \lvert b \rvert$$.

> **From below.** For all numbers a and b,
>
> $$\lvert a + b \rvert \ge \lvert a \rvert - \lvert b \rvert \qquad\text{and}\qquad \lvert a - b \rvert \ge \lvert a \rvert - \lvert b \rvert$$

The proof is the middle-term move once more. Write $$a = (a + b) + (-b)$$. The triangle inequality gives $$\lvert a \rvert \le \lvert a + b \rvert + \lvert b \rvert$$. Bring $$\lvert b \rvert$$ to the other side. For the second form, put $$-b$$ in the place of b. ∎

This form answers three kinds of question.

**A large term cannot be cancelled by small ones.** Lesson 5.9 looked for the zeros of $$x^3 - 2x - 5$$. Where can there be none? Take any x with $$\lvert x \rvert \ge 3$$. Then $$\lvert x \rvert^3 = \lvert x \rvert \cdot \lvert x \rvert^2 \ge 9\,\lvert x \rvert$$, and

$$\begin{aligned} \lvert x^3 - 2x - 5 \rvert &\ge \lvert x \rvert^3 - 2\,\lvert x \rvert - 5 \\[4pt] &\ge 9\,\lvert x \rvert - 2\,\lvert x \rvert - 5 \\[4pt] &\quad = 7\,\lvert x \rvert - 5 \\[4pt] &\ge 16 \end{aligned}$$

The polynomial is at least 16 away from zero there. All its zeros lie between −3 and 3, and the search of lesson 5.9 can stop at these limits. Lesson 3.6 said that the leading term wins far out. Now you can say from where on.

**A denominator kept away from zero.** To bound a fraction from above, you need its bottom from below. For $$\lvert x \rvert \le 0.5$$, the bottom of $$\frac{1}{3 + x}$$ satisfies $$\lvert 3 + x \rvert \ge 3 - 0.5 = 2.5$$. So the fraction is at most $$\frac{1}{2.5} = 0.4$$.

**A difference of nearly equal numbers.** Two lengths are measured as 10.0 and 9.8, each to within 0.1. Their difference is 0.2, and by Step 2 its error can be as large as $$0.1 + 0.1 = 0.2$$. The true difference is somewhere between 0 and 0.4. Each length is known to 1%, and their difference is not known at all. This loss is called **cancellation**. It is the most common way in which a calculation with measured numbers loses its accuracy, and the bound warns you before the measurement is made.

### Step 5: The inequality of the two means

Lesson 5.2 met two means of positive numbers. The arithmetic mean belongs to amounts that are added, the geometric mean to factors that are multiplied. It said that the geometric mean is never the larger one. For two numbers:

> **Inequality of the means.** For all numbers $$a \ge 0$$ and $$b \ge 0$$,
>
> $$\sqrt{ab} \le \frac{a + b}{2}$$
>
> The two sides are equal exactly when $$a = b$$.

The proof rests on one fact: a square is never negative.

$$\begin{aligned} &\left(\sqrt{a} - \sqrt{b}\right)^2 \ge 0 \\[4pt] &\Longrightarrow\quad a - 2\sqrt{ab} + b \ge 0 \\[4pt] &\Longrightarrow\quad \sqrt{ab} \le \frac{a + b}{2} \end{aligned}$$

The square is 0 only when $$\sqrt{a} = \sqrt{b}$$. ∎

A picture shows the same thing. Put the lengths $$a = 9$$ and $$b = 4$$ end to end and draw a half circle over the whole line.

{% include figure.html name="ineq-semicircle" caption="The two means of 9 and 4 in one picture. The radius is the arithmetic mean, 6.5. The height over the point where the two lengths meet is the geometric mean, 6. A height inside a half circle is never longer than the radius." %}

The radius is half of 13, which is the arithmetic mean. The point where the lengths meet lies $$6.5 - 4 = 2.5$$ from the centre. By Pythagoras, the height over it is $$\sqrt{6.5^2 - 2.5^2} = \sqrt{36} = 6$$, and that is $$\sqrt{9 \cdot 4}$$. In general the height is $$\sqrt{\left(\tfrac{a+b}{2}\right)^2 - \left(\tfrac{a-b}{2}\right)^2} = \sqrt{ab}$$. It reaches the radius only when the meeting point is the centre: when $$a = b$$.

The inequality can be read in two directions, and both are used all the time.

- **A fixed sum: the product is largest when the numbers are equal.** $$ab \le \left(\frac{a+b}{2}\right)^2$$. A rectangle that is fenced with 40 m has sides with $$a + b = 20$$, so its area is at most 100 square metres. The square reaches it.
- **A fixed product: the sum is least when the numbers are equal.** $$a + b \ge 2\sqrt{ab}$$. A rectangle of 100 square metres needs at least 40 m of fence.

Two results follow at once. For every $$x > 0$$, $$x + \frac{1}{x} \ge 2$$, with equality at $$x = 1$$. And a cost with one part that grows with x and one part that shrinks,

$$px + \frac{q}{x} \ge 2\sqrt{pq} \qquad\text{for } x > 0 \text{ and positive } p, q$$

has its least value where the two parts are equal: $$px = \frac{q}{x}$$. Example 3 is of this kind.

### Step 6: More numbers, and the art of splitting

The inequality holds for any number of positive numbers.

> For positive numbers $$a_1, a_2, \dots, a_n$$,
>
> $$\sqrt[n]{a_1 a_2 \cdots a_n} \le \frac{a_1 + a_2 + \dots + a_n}{n}$$
>
> The two sides are equal exactly when all the numbers are equal.

For three numbers it reads $$a + b + c \ge 3\sqrt[3]{abc}$$. Problem 11 proves the cases of four and of three numbers.

To find a least value with it, the right side has to be a plain number. So the product under the root must not contain the variable. Often it does at first, and then the terms have to be split.

Find the least value of $$x^2 + \frac{16}{x}$$ for $$x > 0$$. Used directly, the inequality gives $$2\sqrt{x^2 \cdot \frac{16}{x}} = 8\sqrt{x}$$. That still contains x and says nothing about a least value. Now split the second term into two halves:

$$x^2 + \frac{8}{x} + \frac{8}{x} \ge 3\sqrt[3]{x^2 \cdot \frac{8}{x} \cdot \frac{8}{x}} = 3\sqrt[3]{64} = 12$$

The powers of x cancel under the root, and the bound is a number. Equality needs all three terms to be equal: $$x^2 = \frac{8}{x}$$, so $$x^3 = 8$$ and $$x = 2$$. Indeed $$2^2 + \frac{16}{2} = 12$$. The least value is 12, and it is taken at $$x = 2$$.

The method in four moves:

1. **Write** the quantity as a sum of positive terms.
2. **Split** terms until the product of all terms contains no variable. A term with $$x^2$$ needs two terms with $$\frac{1}{x}$$.
3. **Apply** the inequality. The result is a lower bound that is a number.
4. **Check equality.** All terms must be equal, and the x that makes them equal must be allowed. If it is, the bound is the least value. If it is not, the bound is only a bound.

The fourth move is the one that gets forgotten. Example 3 shows what happens then.

### Step 7: Cauchy-Schwarz: a sum of products

The third inequality is about two lists of numbers that are multiplied pair by pair and added.

> **Cauchy-Schwarz inequality.** For all real numbers $$a_1, \dots, a_n$$ and $$b_1, \dots, b_n$$,
>
> $$\left(\sum_{k=1}^{n} a_k b_k\right)^2 \le \left(\sum_{k=1}^{n} a_k^2\right) \left(\sum_{k=1}^{n} b_k^2\right)$$
>
> The two sides are equal exactly when the lists are proportional: one list is a fixed multiple of the other.

For two pairs it says $$(a_1b_1 + a_2b_2)^2 \le (a_1^2 + a_2^2)(b_1^2 + b_2^2)$$, and that can be checked by multiplying out. The right side minus the left side is

$$a_1^2b_2^2 + a_2^2b_1^2 - 2a_1b_1a_2b_2 = (a_1b_2 - a_2b_1)^2 \ge 0$$

It is a square again. It is 0 exactly when $$a_1b_2 = a_2b_1$$, which says that the two pairs have the same ratio. The section "Why it works" proves the inequality for any n.

What does it say? With the two sums of squares given, a sum of products is largest when the lists are lined up in proportion: large with large and small with small, in the same ratio throughout. Any mismatch wastes something.

Two uses show its range.

**The mean of the squares is at least the square of the mean.** Take every $$b_k = 1$$. Then

$$(a_1 + a_2 + \dots + a_n)^2 \le n\,(a_1^2 + a_2^2 + \dots + a_n^2)$$

Divide by $$n^2$$: the square of the mean is at most the mean of the squares, and the two are equal only when all the numbers are equal. For the numbers 2 and 6, the mean is 4 and its square is 16. The squares are 4 and 36, and their mean is 20. Problem 9 uses this for a cable that gets hot.

**The largest value of a sum on a circle.** A point $$(x, y)$$ moves on the circle $$x^2 + y^2 = 25$$. How large can $$3x + 4y$$ become?

$$\begin{aligned} &(3x + 4y)^2 \le (3^2 + 4^2)(x^2 + y^2) = 25 \cdot 25 \\[4pt] &\Longrightarrow\quad 3x + 4y \le 25 \end{aligned}$$

Equality needs $$(x, y)$$ to be proportional to $$(3, 4)$$, and on the circle that is the point $$(3, 4)$$ itself: $$9 + 16 = 25$$.

{% include figure.html name="ineq-circle" caption="Each line holds the points with one value of 3x + 4y. The line for 25 just touches the circle, in the point (3, 4). A larger value misses the circle." %}

Stage 12 reads the left side as a product of two arrows and the right side as the product of their squared lengths. Stage 14 uses the inequality to show that a correlation lies between −1 and 1.

### Step 8: Distances in the plane, and which tool when

The name "triangle inequality" comes from geometry. In a triangle, each side is shorter than the other two together. The direct way from P to R is never longer than the way through a third point Q:

$$d(P, R) \le d(P, Q) + d(Q, R)$$

Here $$d(P, Q)$$ is the distance of lesson 1.6, the root of run squared plus rise squared.

{% include figure.html name="ineq-plane" caption="From P to Q is 10 and from Q to R is 5. The direct way from P to R is 11.2, which is less than 15." %}

For numbers on a line the distance between a and c is $$\lvert a - c \rvert$$, and the statement $$\lvert a - c \rvert \le \lvert a - b \rvert + \lvert b - c \rvert$$ is Step 2 with the middle term b slipped in. In the plane it needs a proof, and Cauchy-Schwarz gives it. Call the run and the rise from P to Q $$a_1$$ and $$a_2$$, and those from Q to R $$b_1$$ and $$b_2$$. From P to R the run is $$a_1 + b_1$$ and the rise is $$a_2 + b_2$$. So

$$\begin{aligned} d(P, R)^2 &= (a_1 + b_1)^2 + (a_2 + b_2)^2 \\[4pt] &= (a_1^2 + a_2^2) + 2\,(a_1b_1 + a_2b_2) + (b_1^2 + b_2^2) \end{aligned}$$

The first bracket is $$d(P, Q)^2$$ and the last is $$d(Q, R)^2$$. By Cauchy-Schwarz the middle bracket is at most $$d(P, Q) \cdot d(Q, R)$$. So

$$\begin{aligned} d(P, R)^2 &\le d(P, Q)^2 + 2\,d(P, Q)\,d(Q, R) \\[4pt] &\quad {} + d(Q, R)^2 \\[4pt] &= \big(d(P, Q) + d(Q, R)\big)^2 \end{aligned}$$

Take the root on both sides. ∎ The proof does not care how many coordinates a point has. With 3 or with 1,000 of them there are more terms in each sum and nothing else changes. The paper at the end of this lesson relies on that.

Which of the three tools fits a problem? Look at what you have.

| You have | You want | The tool |
| --- | --- | --- |
| a sum of terms whose signs you do not know | an upper bound for its size | the triangle inequality |
| a large term and small ones that might cancel it | a lower bound for the size | the triangle inequality from below |
| positive quantities with a fixed product or a fixed sum | a least sum or a largest product | the inequality of the means |
| a sum of products | an upper bound from two sums of squares | Cauchy-Schwarz |

And put one question to every bound: **can equality occur?** If it can, and you can say where, the bound is sharp. If it cannot, the bound is still true, but the truth lies further in.

## Why it works

**Two small facts carry all three.** The first: a square is never negative. For the means it is $$(\sqrt{a} - \sqrt{b})^2 \ge 0$$, and for Cauchy-Schwarz with two pairs it is $$(a_1b_2 - a_2b_1)^2 \ge 0$$. In both the square is 0 exactly in the case of equality. The second fact: no number is larger than its size. That carries the triangle inequality: $$(\lvert a \rvert + \lvert b \rvert)^2 - (a + b)^2 = 2\,(\lvert ab \rvert - ab) \ge 0$$. The two sides are equal exactly when $$ab = \lvert ab \rvert$$, so when ab is not negative: a and b have the same sign, or one of them is 0.

**Cauchy-Schwarz for n pairs.** Take any number t and form the sum of squares

$$\begin{aligned} S(t) &= \sum_{k=1}^{n} (a_k t - b_k)^2 \\[4pt] &= \left(\sum a_k^2\right) t^2 - 2 \left(\sum a_k b_k\right) t \\[4pt] &\quad {} + \sum b_k^2 \end{aligned}$$

Call the three sums A, B and C, so that $$S(t) = At^2 - 2Bt + C$$. This is a quadratic in t, and as a sum of squares it is never negative. A quadratic that is never negative has at most one zero, so by lesson 1.8 its discriminant is not positive: $$4B^2 - 4AC \le 0$$. That is $$B^2 \le AC$$, the inequality. (If A is 0, all the $$a_k$$ are 0 and both sides are 0.) Equality means that the discriminant is 0. Then $$S(t) = 0$$ for one t, so every $$a_k t - b_k$$ is 0: the lists are proportional. ∎

**The means for more than two numbers.** Use the case of two numbers twice:

$$\begin{aligned} \frac{a + b + c + d}{4} &= \frac{1}{2}\left(\frac{a + b}{2} + \frac{c + d}{2}\right) \\[4pt] &\ge \frac{\sqrt{ab} + \sqrt{cd}}{2} \\[4pt] &\ge \sqrt{\sqrt{ab}\,\sqrt{cd}} = \sqrt[4]{abcd} \end{aligned}$$

In the same way four gives eight, and eight gives sixteen. A second trick fills the gaps between the powers of 2, and problem 11 carries it out for three numbers. Augustin-Louis Cauchy gave this proof in his textbook of 1821, the book in which the inequality of Step 7 was first printed.

**Why a bound built from pieces is loose.** It takes the worst case of every piece, and the worst cases need not occur together. The bound is sharp only when they can.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** The triangle inequality says that no number is larger than its size, and the other two say that some square is not negative. Triangle: add the chains $$-\lvert a \rvert \le a \le \lvert a \rvert$$ and $$-\lvert b \rvert \le b \le \lvert b \rvert$$. Means: multiply out $$(\sqrt{a} - \sqrt{b})^2$$. Cauchy-Schwarz: the sum of the squares $$(a_k t - b_k)^2$$ cannot be negative, so its discriminant cannot be positive. For the error of a product, multiply out $$(a + \Delta a)(b + \Delta b)$$. And ask of every bound whether equality can occur.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: A claim about fuel

The maker of a car claims that it uses less than 7.0 litres of fuel per 100 km. A driver wants to test that. She fills the tank, drives 412 km and fills up again with 28.6 litres. Her odometer is good to within 2 km. The amount of fuel is good to within 0.5 litres, because a tank is never filled to exactly the same level twice.

**Asked.** An upper and a lower bound for the consumption in litres per 100 km, and whether the claim is settled.

**Plan.** The consumption is $$c = \frac{100 \cdot F}{D}$$, with the fuel F in litres and the distance D in km. It is a fraction of positive numbers. For the upper bound take the top up and the bottom down. For the lower bound do the opposite.

**Work.** The measured values give $$c = \frac{100 \cdot 28.6}{412} = 6.94$$. The bounds:

$$\begin{aligned} &\frac{100 \cdot 28.1}{414} \le c \le \frac{100 \cdot 29.1}{410} \\[4pt] &\text{that is}\quad 6.78 \le c \le 7.10 \end{aligned}$$

A bound is always rounded outwards, the lower one down and the upper one up. The left fraction is 6.787. The usual rounding would make it 6.79, and that promises too much: a car that uses 6.788 fits the measurements.

The value 7.0 lies inside this stretch. The true consumption may be below it or above it. From this trip the claim cannot be decided.

Which measurement is to blame? The relative errors are $$\frac{0.5}{28.6} = 1.75\%$$ for the fuel and $$\frac{2}{412} = 0.49\%$$ for the distance. As in a product, they add in a quotient: 2.24% of 6.94 is 0.16, and $$6.94 \pm 0.16$$ is nearly the stretch found above. Most of it comes from the fuel.

So the test needs more fuel with the same error. Over four tanks the driver covers 1,650 km and fills in 114.2 litres in all. Only the first and the last filling are uncertain, so the errors are still 2 km and 0.5 litres:

$$\begin{aligned} &\frac{100 \cdot 113.7}{1652} \le c \le \frac{100 \cdot 114.7}{1648} \\[4pt] &\text{that is}\quad 6.88 \le c \le 6.96 \end{aligned}$$

Now the whole stretch lies below 7.0.

**Close.** Check the bounds against the measured value: $$6.78 < 6.94 < 7.10$$, and for the long trip $$6.88 < 6.92 < 6.96$$. ✓ Check the direction: the upper bound used the larger amount of fuel and the shorter distance. ✓

**Answer:** one tank gives between 6.78 and 7.10 litres per 100 km, and the claim stays open. Four tanks give between 6.88 and 6.96, and the claim holds.

### Example 2: The least steel for a basin

A farm wants an open basin for rainwater with a square base. It has to hold 32 cubic metres. It has a bottom and four walls and no lid, and it is welded from steel plate. Plate is paid for by area.

**Asked.** The side x of the base and the height h, in metres, that need the least plate, and that area.

**Plan.** Write the area with x alone. Split it into positive terms whose product contains no x. Apply the inequality of the means, and check the case of equality.

**Work.**

<details class="check" markdown="1">
<summary>Your move: write the area of the plate as an expression in x alone. Then open.</summary>

The volume is $$x^2h = 32$$, so $$h = \frac{32}{x^2}$$. The plate is the bottom and four walls:

$$x^2 + 4xh = x^2 + 4x \cdot \frac{32}{x^2} = x^2 + \frac{128}{x}$$

</details>

<details class="check" markdown="1">
<summary>Your move: split the terms so that their product contains no x. Then open.</summary>

The term $$x^2$$ needs two terms with $$\frac{1}{x}$$. Halve the second term: $$x^2 + \frac{64}{x} + \frac{64}{x}$$. The product is $$x^2 \cdot \frac{64}{x} \cdot \frac{64}{x} = 4096$$.

</details>

<details class="check" markdown="1">
<summary>Your move: apply the inequality for three numbers. Then open.</summary>

$$x^2 + \frac{64}{x} + \frac{64}{x} \ge 3\sqrt[3]{4096} = 3 \cdot 16 = 48$$

No basin of this kind needs less than 48 square metres of plate.

</details>

<details class="check" markdown="1">
<summary>Your move: find the case of equality and decide whether it is allowed. Then open.</summary>

Equality needs $$x^2 = \frac{64}{x}$$, so $$x^3 = 64$$ and $$x = 4$$. Then $$h = \frac{32}{16} = 2$$. Both are positive lengths, so this basin can be built, and the bound is reached.

</details>

**Close.** Check the value: at $$x = 4$$ the plate is $$16 + 32 = 48$$. ✓ Check two neighbours: $$x = 3$$ needs $$9 + 42.7 = 51.7$$ and $$x = 6$$ needs $$36 + 21.3 = 57.3$$. Both are more. ✓

{% include figure.html name="ineq-tank" caption="The plate that the basin needs, against the side of its base. The curve touches the bound of 48 square metres at one point only, at x = 4." %}

The case of equality also describes the best shape. The three equal terms are the bottom, one pair of opposite walls, and the other pair: 16 square metres each. And the height is half the side.

**Answer:** a base of 4 m by 4 m and a height of 2 m, with 48 square metres of plate.

### Example 3: The best size of an order

Off the happy path. A shop sells 2,400 units of an article in a year, at an even pace. Placing an order costs 50 dollars, whatever its size. Keeping a unit in stock costs 6 dollars a year, and with orders of q units the stock holds $$\frac{q}{2}$$ units on average. The supplier accepts only orders of at least 300 units. Which order size gives the least cost in a year?

Here is the plan. Work it before you open the solution.

**Asked.** The order size q with the least yearly cost, and that cost.

**Plan.** The shop places $$\frac{2400}{q}$$ orders a year. So the cost in a year is

$$C(q) = \frac{2400}{q} \cdot 50 + 6 \cdot \frac{q}{2} = \frac{120{,}000}{q} + 3q$$

Bound it from below with the inequality of the means. Then check the case of equality against the supplier's rule.

<details class="check" markdown="1">
<summary>Solution</summary>

**Work.** The two terms are positive and their product is a number:

$$\begin{aligned} \frac{120{,}000}{q} + 3q &\ge 2\sqrt{\frac{120{,}000}{q} \cdot 3q} \\[4pt] &= 2\sqrt{360{,}000} \\[4pt] &= 1200 \end{aligned}$$

Equality needs $$\frac{120{,}000}{q} = 3q$$, so $$q^2 = 40{,}000$$ and $$q = 200$$.

**The wrong turn.** "The least cost is 1,200 dollars a year." The bound is true: no order size costs less. But the cost of 1,200 dollars is reached only with orders of 200 units, and the supplier does not accept those. Among the allowed sizes, 1,200 dollars never occurs.

*How to notice:* a bound is the least value only if the case of equality is allowed. Work out where equality holds, and hold it against every condition of the problem.

So what is the least cost for $$q \ge 300$$? The inequality has nothing more to say. Compare two sizes $$q_1 < q_2$$ directly:

$$\begin{aligned} C(q_2) - C(q_1) &= 3\,(q_2 - q_1) - 120{,}000 \left(\frac{1}{q_1} - \frac{1}{q_2}\right) \\[4pt] &= (q_2 - q_1) \left(3 - \frac{120{,}000}{q_1 q_2}\right) \end{aligned}$$

For sizes of 300 and more, $$q_1 q_2$$ is above 40,000 and the second bracket is positive. So beyond 200, a larger order always costs more. The best allowed size is the smallest allowed size, 300.

$$C(300) = \frac{120{,}000}{300} + 3 \cdot 300 = 400 + 900 = 1300$$

**Check.** A few values confirm the picture.

| Order size q | 200 | 250 | 300 | 400 |
| --- | --- | --- | --- | --- |
| Placing orders | 600 | 480 | 400 | 300 |
| Storage | 600 | 750 | 900 | 1200 |
| Cost in dollars a year | 1200 | 1230 | 1300 | 1500 |

{% include figure.html name="ineq-order" caption="The yearly cost against the order size. The lowest point lies at 200 units, where the two parts of the cost are equal. The supplier's rule shuts that point out, and the best allowed size is 300 units." %}

The table shows two more things. At the lowest point the two parts of the cost are equal, 600 dollars each. That is the case of equality, and it is a rule of thumb in itself. And near the lowest point the cost changes little: an order that is 25% too large costs only 2.5% more.

**Answer:** orders of 300 units, eight times a year, for 1,300 dollars a year. Without the supplier's rule it would be 200 units and 1,200 dollars. The rule costs the shop 100 dollars a year.

</details>

## What people get wrong

- **Multiplying or squaring bounds when the numbers can be negative.** From $$-3 \le a \le 2$$ someone concludes $$a^2 \le 4$$. But $$a = -3$$ gives 9. *How to notice:* the rule for products asks for numbers that are not negative. If a sign is not known, bound the size first: $$\lvert a \rvert \le 3$$, so $$a^2 \le 9$$.
- **Making the bottom of a fraction larger for an upper bound.** "The top is at most 8 and the bottom is at most 5, so the fraction is at most 1.6." A larger bottom makes a fraction smaller. *How to notice:* say the rule aloud: top up, bottom down. Then test the bound with one true value.
- **Subtracting two upper bounds.** From $$a \le 5$$ and $$b \le 3$$ nothing follows for $$a - b$$, because b can be far below 3. *How to notice:* a difference needs an upper bound for the first number and a lower bound for the second.
- **Letting errors subtract because the numbers are subtracted.** The error of $$a - b$$ can be as large as the two errors together. *How to notice:* picture the worst case, a too large and b too small.
- **Writing $$\lvert a - b \rvert \le \lvert a \rvert - \lvert b \rvert$$.** The sign points the wrong way. *How to notice:* try $$a = 1$$ and $$b = 3$$. The left side is 2 and the right side is −2.
- **Using the inequality of the means on negative numbers.** $$x + \frac{1}{x} \ge 2$$ holds for positive x only. At $$x = -1$$ the sum is −2. *How to notice:* check that every term is positive before the first step.
- **Accepting a bound that still contains the variable.** $$x^2 + \frac{16}{x} \ge 8\sqrt{x}$$ is true and tells you nothing about a least value. *How to notice:* the right side must be a number. If it is not, split the terms in another way.
- **Taking a bound for the least value without looking at equality.** That is the wrong turn of Example 3. *How to notice:* find the case of equality and ask whether the problem allows it.
- **Taking a guaranteed bound for a typical value.** The total of 1,000 rounded prices can be off by 5 dollars and is usually off by cents. *How to notice:* ask which of the two was wanted, a guarantee or an estimate. They are different questions.

## Your turn

Thirteen problems. Each solution is folded. Work the problem first, then open it.

### Warm-up

**1.** Bound each expression from above and from below, using the rules of Step 1 and the triangle inequality. Say whether your bounds are reached.

- (a) $$\lvert 3x - 7 \rvert$$ for all x with $$\lvert x - 2 \rvert \le 0.1$$
- (b) $$\dfrac{2x + 5}{x^2 + 3}$$ for $$0 \le x \le 2$$
- (c) $$\lvert 2x - 3y + 1 \rvert$$ from above, for $$\lvert x \rvert \le 2$$ and $$\lvert y \rvert \le 3$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Bring in what is known, the distance of x from 2: $$3x - 7 = 3\,(x - 2) - 1$$. The first part has a size of at most 0.3 and the second part has the size 1. From above: $$\lvert 3x - 7 \rvert \le 0.3 + 1 = 1.3$$. From below: $$\lvert 3x - 7 \rvert \ge 1 - 0.3 = 0.7$$. Both are reached: $$x = 1.9$$ gives −1.3 and $$x = 2.1$$ gives −0.7.

(b) The top lies between 5 and 9, the bottom between 3 and 7. Upper bound: top up, bottom down, $$\frac{9}{3} = 3$$. Lower bound: top down, bottom up, $$\frac{5}{7}$$. Neither is reached. The largest top needs $$x = 2$$ and the smallest bottom needs $$x = 0$$. True values for comparison: 1.67 at 0, 1.75 at 1 and 1.29 at 2.

(c) $$\lvert 2x - 3y + 1 \rvert \le 2\,\lvert x \rvert + 3\,\lvert y \rvert + 1 \le 4 + 9 + 1 = 14$$. It is reached where all three terms have the same sign and full size: $$x = 2$$ and $$y = -3$$ give $$4 + 9 + 1 = 14$$.

**Check.** In (a) the two end values $$x = 1.9$$ and $$x = 2.1$$ give sizes of 1.3 and 0.7, and $$x = 2$$ gives 1, which lies between. ✓ In (b) the three true values lie between 0.71 and 3. ✓

**Answer:** (a) between 0.7 and 1.3, both reached. (b) between $$\frac{5}{7}$$ and 3, neither reached. (c) at most 14, reached at $$x = 2$$, $$y = -3$$.

</details>

**2.** Which of these statements hold for all real numbers a, b and c? Give a reason for each true one and numbers that break each false one.

- (a) $$\lvert a - b \rvert \le \lvert a \rvert + \lvert b \rvert$$
- (b) $$\lvert a + b \rvert \ge \lvert a \rvert + \lvert b \rvert$$
- (c) $$\lvert a - b \rvert \ge \lvert b \rvert - \lvert a \rvert$$
- (d) $$\lvert a + b + c \rvert \le \lvert a \rvert + \lvert b \rvert + \lvert c \rvert$$
- (e) $$\lvert ab \rvert \le \lvert a \rvert + \lvert b \rvert$$
- (f) For which a and b is $$\lvert a - b \rvert$$ equal to $$\lvert a \rvert + \lvert b \rvert$$?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) True. It is the triangle inequality for a and $$-b$$, and $$-b$$ has the same size as b.

(b) False. $$a = 1$$ and $$b = -1$$ give $$0 \ge 2$$. The sign points the wrong way. Only for numbers of the same sign are the two sides equal.

(c) True. It is the inequality from below with the roles of a and b exchanged, because $$\lvert a - b \rvert = \lvert b - a \rvert$$.

(d) True. Use the triangle inequality twice: first on $$(a + b)$$ and c, then on a and b.

(e) False. $$a = b = 3$$ give $$9 \le 6$$. The triangle inequality is about sums. A product can be far larger than the sum of the sizes.

(f) Equality in the triangle inequality for a and $$-b$$ needs a and $$-b$$ to have the same sign, or one of them to be 0. So a and b have opposite signs, or one of them is 0. Then the distance between them is the sum of their distances from zero, because zero lies between them.

**Check.** Test (c) with $$a = 5$$, $$b = -2$$: the left side is 7 and the right side is −3. ✓ Test (f) with $$a = 5$$, $$b = -2$$: $$\lvert 7 \rvert = 5 + 2$$. ✓

**Answer:** (a), (c) and (d) are true. (b) and (e) are false. (f) Exactly when a and b have opposite signs or one of them is 0.

</details>

**3.** Use the inequality of the means. Say where equality holds.

- (a) Find the least value of $$x + \dfrac{9}{x}$$ for $$x > 0$$.
- (b) A rectangle has a perimeter of 36 cm. How large can its area be?
- (c) Two positive numbers have the product 36. How small can their sum be?
- (d) Show that $$x^2 + \dfrac{16}{x^2} \ge 8$$ for every $$x \ne 0$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Both terms are positive, and their product is 9. So $$x + \frac{9}{x} \ge 2\sqrt{9} = 6$$. Equality needs $$x = \frac{9}{x}$$, so $$x = 3$$.

(b) The sides a and b have the sum 18. A fixed sum: $$ab \le \left(\frac{18}{2}\right)^2 = 81$$. Equality needs $$a = b = 9$$, a square.

(c) A fixed product: $$x + y \ge 2\sqrt{36} = 12$$, with equality at $$x = y = 6$$.

(d) For $$x \ne 0$$ both $$x^2$$ and $$\frac{16}{x^2}$$ are positive, also when x itself is negative. Their product is 16, so the sum is at least $$2\sqrt{16} = 8$$. Equality needs $$x^2 = \frac{16}{x^2}$$, so $$x^4 = 16$$: at $$x = 2$$ and at $$x = -2$$.

**Check.** (a) At $$x = 3$$: $$3 + 3 = 6$$. At $$x = 2$$: $$2 + 4.5 = 6.5$$, which is more. ✓ (b) A rectangle of 10 by 8 has the area 80, which is less than 81. ✓

**Answer:** (a) 6, at $$x = 3$$. (b) 81 square centimetres, for the square with side 9 cm. (c) 12, for 6 and 6. (d) Shown, with equality at $$x = 2$$ and $$x = -2$$.

</details>

**4.** Use the Cauchy-Schwarz inequality.

- (a) Check it by calculation for the lists 1, 2, 3 and 4, 5, 6.
- (b) A point $$(x, y)$$ lies on the circle $$x^2 + y^2 = 1$$. Find the largest and the least value of $$5x + 12y$$, and the points where they are taken.
- (c) Show that $$(a + b + c)^2 \le 3\,(a^2 + b^2 + c^2)$$ for all real numbers.
- (d) Four numbers have the sum 20. How small can the sum of their squares be?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The sum of the products is $$4 + 10 + 18 = 32$$, and $$32^2 = 1024$$. The sums of the squares are $$1 + 4 + 9 = 14$$ and $$16 + 25 + 36 = 77$$, and $$14 \cdot 77 = 1078$$. Indeed $$1024 \le 1078$$. The two sides are not equal, because the lists are not proportional.

(b) $$(5x + 12y)^2 \le (5^2 + 12^2)(x^2 + y^2) = 169 \cdot 1$$. So $$5x + 12y$$ lies between −13 and 13. Equality needs $$(x, y)$$ to be a multiple of $$(5, 12)$$. On the circle these are $$\left(\frac{5}{13}, \frac{12}{13}\right)$$ with the value 13, and the opposite point with the value −13.

(c) Take the lists a, b, c and 1, 1, 1. The sum of the products is $$a + b + c$$, and the sums of the squares are $$a^2 + b^2 + c^2$$ and 3.

(d) With the lists $$a_1, \dots, a_4$$ and 1, 1, 1, 1: $$20^2 \le 4\,(a_1^2 + a_2^2 + a_3^2 + a_4^2)$$. So the sum of the squares is at least 100. Equality needs the numbers to be proportional to 1, 1, 1, 1, so all equal: 5, 5, 5, 5.

**Check.** (b) $$5 \cdot \frac{5}{13} + 12 \cdot \frac{12}{13} = \frac{169}{13} = 13$$, and $$\frac{25 + 144}{169} = 1$$. ✓ (d) The numbers 2, 4, 6, 8 have the sum 20 and the squares 4, 16, 36, 64 with the sum 120, which is more than 100. ✓

**Answer:** (a) 1024 against 1078. (b) Largest value 13 at $$\left(\frac{5}{13}, \frac{12}{13}\right)$$, least value −13 at $$\left(-\frac{5}{13}, -\frac{12}{13}\right)$$. (c) Shown. (d) 100, for four numbers 5.

</details>

**5.** Find the mistake. A student looks for the least value of $$x + \dfrac{4}{x^2}$$ for $$x > 0$$ and writes:

> By the inequality of the means, $$x + \frac{4}{x^2} \ge 2\sqrt{x \cdot \frac{4}{x^2}} = \frac{4}{\sqrt{x}}$$. For $$x = 4$$ the right side is 2. So the least value is 2.

Say what is wrong, and find the least value.

<details class="check" markdown="1">
<summary>Solution</summary>

The inequality in the first line is true. Two things are wrong after it.

The bound $$\frac{4}{\sqrt{x}}$$ still contains x. It is a different number for every x, and for large x it is close to 0. A bound of this kind says nothing about a least value. And the choice $$x = 4$$ has no reason behind it. At $$x = 4$$ the expression itself is $$4 + \frac{4}{16} = 4.25$$, not 2.

Split the terms so that the product is free of x. The term $$\frac{4}{x^2}$$ needs two terms with x:

$$\frac{x}{2} + \frac{x}{2} + \frac{4}{x^2} \ge 3\sqrt[3]{\frac{x}{2} \cdot \frac{x}{2} \cdot \frac{4}{x^2}} = 3\sqrt[3]{1} = 3$$

Equality needs $$\frac{x}{2} = \frac{4}{x^2}$$, so $$x^3 = 8$$ and $$x = 2$$. That is allowed.

**Check.** At $$x = 2$$: $$2 + \frac{4}{4} = 3$$. At $$x = 1$$ the value is 5, and at $$x = 3$$ it is 3.44. Both are more. ✓

**Answer:** the bound still contained x, so it was no bound for the least value. The least value is 3, at $$x = 2$$.

</details>

### In the wild

**6.** A sports watch stores every lap time rounded to the nearest 0.1 s. A runner has 250 laps on it.

- (a) By how much can the sum of the 250 stored times differ from the true total at most?
- (b) By how much can the mean of the stored times differ from the true mean lap time at most?
- (c) Two runners have stored means of 71.42 s and 71.50 s, each over 250 laps. Was the first runner faster on average?
- (d) Answer (c) again for a watch that stores the times to 0.01 s.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Each stored time is off by at most 0.05 s. By the triangle inequality the total is off by at most $$250 \cdot 0.05 = 12.5$$ s.

(b) The mean is the total divided by 250, so its error is at most $$\frac{12.5}{250} = 0.05$$ s. Taking a mean does not make the guaranteed error smaller. It stays as large as for one lap.

(c) The first true mean lies between 71.37 and 71.47. The second lies between 71.45 and 71.55. The two stretches overlap. Or with errors: the difference of the stored means is 0.08 s, and its error can be $$0.05 + 0.05 = 0.10$$ s. The true difference lies between −0.02 and 0.18. From these data it cannot be decided.

(d) Now each mean is off by at most 0.005 s, and the difference by at most 0.01 s. The true difference lies between 0.07 and 0.09 s. The first runner was faster.

**Check.** The stretch in (c) contains 0, the stretch in (d) does not. ✓

A remark on (c). Rounding errors usually cancel to a large part, and then the stored means are far better than the guarantee. But they do not have to. A runner who needs 71.449 s for every lap is stored with 71.4 every time, and the error of 0.049 s never cancels. Whoever gives a guarantee has to count with that runner.

**Answer:** (a) 12.5 s. (b) 0.05 s. (c) It cannot be decided. (d) Yes, by between 0.07 and 0.09 s a lap.

</details>

**7.** A laboratory finds the water in a soil sample by drying. The dish with the moist sample weighs 152.3 g, and after drying it weighs 151.8 g. The balance is good to within 0.2 g.

- (a) Between which limits does the mass of the water lie? How large is the relative error of each weighing, and how large is the relative error of the result?
- (b) Two ways to improve the measurement are proposed: a balance that is good to within 0.02 g, or a sample ten times as large on the old balance, which loses about 5 g of water. Compare them.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The difference is $$152.3 - 151.8 = 0.5$$ g. Errors add in a difference, so it is off by at most 0.4 g. The water weighs between 0.1 g and 0.9 g. Each weighing has a relative error of $$\frac{0.2}{152} = 0.13\%$$. The result has a relative error of up to $$\frac{0.4}{0.5} = 80\%$$. Two readings that are good to about a part in a thousand give a result that may be off by four fifths. That is cancellation.

(b) The better balance: $$0.5 \pm 0.04$$ g, a relative error of 8%. The larger sample: $$5.0 \pm 0.4$$ g, also 8%. Both improve the result ten times. The first makes the error smaller, the second makes the difference larger. What counts is the ratio of the two.

**Check.** Worst cases for (a): $$152.5 - 151.6 = 0.9$$ and $$152.1 - 152.0 = 0.1$$. ✓

**Answer:** (a) between 0.1 g and 0.9 g: each weighing is good to 0.13%, the result only to 80%. (b) Both bring the relative error down to 8%.

</details>

**8.** A food can in the shape of a cylinder has to hold 1 litre, which is 1,000 cubic centimetres. The sheet metal for the wall, the bottom and the lid costs the same per area.

- (a) Find the radius and the height that need the least sheet metal, and that area. The volume of a cylinder is $$\pi r^2 h$$, and its surface is $$2\pi r^2 + 2\pi r h$$.
- (b) A slim can with a radius of 4 cm holds the same. How much more sheet metal does it need?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) From $$\pi r^2 h = 1000$$ follows $$h = \frac{1000}{\pi r^2}$$. The surface with r alone:

$$A = 2\pi r^2 + 2\pi r \cdot \frac{1000}{\pi r^2} = 2\pi r^2 + \frac{2000}{r}$$

The term with $$r^2$$ needs two terms with $$\frac{1}{r}$$. Split the second term into two halves:

$$\begin{aligned} &2\pi r^2 + \frac{1000}{r} + \frac{1000}{r} \\[4pt] &\quad \ge 3\sqrt[3]{2\pi r^2 \cdot \frac{1000}{r} \cdot \frac{1000}{r}} = 3\sqrt[3]{2\pi \cdot 10^6} \\[4pt] &\quad = 553.6 \end{aligned}$$

Equality needs $$2\pi r^2 = \frac{1000}{r}$$, so $$r^3 = \frac{500}{\pi} = 159.15$$ and $$r = 5.42$$ cm. Then $$h = \frac{1000}{\pi \cdot 5.42^2} = 10.84$$ cm. The height is twice the radius: the best can is as tall as it is wide.

(b) With $$r = 4$$: $$h = \frac{1000}{16\pi} = 19.89$$ cm and $$A = 2\pi \cdot 16 + \frac{2000}{4} = 100.5 + 500 = 600.5$$ square centimetres. That is $$\frac{600.5}{553.6} = 1.085$$ times the least area, 8.5% more.

**Check.** At $$r = 5.42$$ the three terms are $$2\pi \cdot 5.42^2 = 184.6$$, and twice $$\frac{1000}{5.42} = 184.5$$. They are equal up to rounding, and their sum is 553.6. ✓ At $$r = 6$$ the area is $$226.2 + 333.3 = 559.5$$, which is more. ✓

Real cans are often slimmer than this. The reason is not an error in the mathematics. The model assumed the same cost per area everywhere. In a real can the lid and the bottom are thicker than the wall, and they are stamped from sheet with waste between the circles. A model answers the question that was put to it.

**Answer:** (a) radius 5.42 cm and height 10.84 cm, with 553.6 square centimetres. (b) 600.5 square centimetres, 8.5% more.

</details>

**9.** A cable with the resistance R gives off the heat $$R \cdot I^2$$ each second when the current I flows through it. The heat is lost energy.

- (a) A cable carries 2 A for half of the time and 6 A for the other half. Compare its loss with that of a steady current of 4 A, which moves the same charge.
- (b) Do the same for 1 A, 4 A and 7 A, each for a third of the time.
- (c) Which fact from Step 7 says that a steady current always gives the least loss?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The mean of the squares is $$\frac{4 + 36}{2} = 20$$, so the mean loss is $$20R$$. The steady current gives $$4^2 R = 16R$$. The uneven load loses $$\frac{20}{16} = 1.25$$ times as much, 25% more.

(b) The mean of the squares is $$\frac{1 + 16 + 49}{3} = 22$$. Against 16 that is 1.375 times as much, 37.5% more.

(c) The mean of the squares is at least the square of the mean, and the two are equal only when all the numbers are equal. The mean of the current is fixed by the charge that has to be moved. So the mean loss is least when the current is the same at all times.

**Check.** In both cases the mean current is 4 A: $$\frac{2 + 6}{2} = 4$$ and $$\frac{1 + 4 + 7}{3} = 4$$. ✓

This is one reason why power companies try to even out the load over the day.

**Answer:** (a) 25% more. (b) 37.5% more. (c) The mean of the squares is at least the square of the mean, with equality only for equal numbers.

</details>

**10.** An accident is reported 12 km from ambulance station A. The dispatcher knows the distances between the stations: B, C and D lie 40 km, 20 km and 26 km from A. All distances are measured in a straight line. She does not know the distances from the accident to B, C and D.

Is A surely the nearest station? Answer for B, C and D one by one.

<details class="check" markdown="1">
<summary>Solution</summary>

Use the triangle inequality from below, for distances. The way from A to B is at most the way from A to the accident plus the way from the accident to B. So the accident is at least $$40 - 12 = 28$$ km from B. That is more than 12 km. B is surely farther away than A.

For D: at least $$26 - 12 = 14$$ km, which is more than 12 km. D is surely farther away.

For C: at least $$20 - 12 = 8$$ km. That is less than 12, so the bound decides nothing. The accident can be as near as 8 km to C, if it lies on the straight way from A to C. It can be as far as $$20 + 12 = 32$$ km, if it lies on the other side of A. It cannot be decided from these data, and the distance to C has to be found.

A short rule covers all three: a station can be ruled out when it lies at least twice as far from A as the accident does, here 24 km. B and D pass that test, C does not.

**Check.** If the accident lies on the way from A to C, it is 12 km from A and 8 km from C, and C is nearer. If it lies on the opposite side, it is 32 km from C. Both cases fit the data. ✓

**Answer:** B and D are surely farther away than A. For C it cannot be decided: the accident is between 8 km and 32 km from C.

</details>

### Stretch

**11.** The section "Why it works" proved the inequality of the means for four numbers.

- (a) Get the case of three numbers from it. Take positive numbers a, b and c, call their arithmetic mean m, and use the four numbers a, b, c and m.
- (b) An airline accepts a bag if its length, width and height add up to at most 158 cm. How large can the volume of such a bag be? Compare with a suitcase of 78 cm by 50 cm by 30 cm.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) With $$m = \frac{a + b + c}{3}$$, the sum of the four numbers is $$3m + m = 4m$$, so their arithmetic mean is m again. The case of four numbers says

$$\begin{aligned} m \ge \sqrt[4]{abc \cdot m} \quad &\Longrightarrow\quad m^4 \ge abc \cdot m \\[4pt] &\Longrightarrow\quad m^3 \ge abc \\[4pt] &\quad \Longrightarrow\quad m \ge \sqrt[3]{abc} \end{aligned}$$

Equality needs all four numbers to be equal, so $$a = b = c$$. The trick is to fill the empty place with the mean itself. It changes nothing in the mean. In the same way the case of eight numbers gives the cases of seven, six and five.

(b) For the sides a, b and c: $$abc \le \left(\frac{a + b + c}{3}\right)^3 \le \left(\frac{158}{3}\right)^3 = 146{,}086$$ cubic centimetres, about 146 litres. Equality needs a cube with a side of 52.7 cm. The suitcase has $$78 \cdot 50 \cdot 30 = 117{,}000$$ cubic centimetres, which is 117 litres, and $$78 + 50 + 30 = 158$$. It holds 80% of what the rule allows at most.

**Check.** Test (a) with 1, 2 and 4: the arithmetic mean is 2.33 and the geometric mean is $$\sqrt[3]{8} = 2$$. ✓

**Answer:** (a) shown. (b) At most 146 litres, for a cube with a side of 52.7 cm. The suitcase holds 117 litres.

</details>

**12.** Three uses of the Cauchy-Schwarz inequality.

- (a) Show that $$(a_1 + a_2 + \dots + a_n) \left(\dfrac{1}{a_1} + \dfrac{1}{a_2} + \dots + \dfrac{1}{a_n}\right) \ge n^2$$ for positive numbers.
- (b) A van drives to a customer at 40 km/h and the same way back at 60 km/h. Find its average speed for the whole trip. Then use (a) to show that such an average is never above the arithmetic mean of the two speeds.
- (c) Find the least value of $$x^2 + y^2 + z^2$$ for numbers with $$x + 2y + 3z = 14$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Take the lists $$\sqrt{a_k}$$ and $$\frac{1}{\sqrt{a_k}}$$. Each product of a pair is 1, so the sum of the products is n. The sums of the squares are $$\sum a_k$$ and $$\sum \frac{1}{a_k}$$. Cauchy-Schwarz gives $$n^2 \le \left(\sum a_k\right)\left(\sum \frac{1}{a_k}\right)$$. Equality needs proportional lists, which means that all $$a_k$$ are equal.

(b) Call the one-way distance d. The time is $$\frac{d}{40} + \frac{d}{60}$$ and the distance is $$2d$$:

$$\begin{aligned} \text{average speed} &= \frac{2d}{\frac{d}{40} + \frac{d}{60}} = \frac{2}{\frac{1}{40} + \frac{1}{60}} \\[4pt] &\quad = \frac{2}{\frac{5}{120}} \\[4pt] &= 48 \ \text{km/h} \end{aligned}$$

It is not 50, because the van spends more time at the lower speed. In general, for speeds v and w, part (a) with $$n = 2$$ says $$(v + w)\left(\frac{1}{v} + \frac{1}{w}\right) \ge 4$$. Divide by $$2\left(\frac{1}{v} + \frac{1}{w}\right)$$:

$$\frac{2}{\frac{1}{v} + \frac{1}{w}} \le \frac{v + w}{2}$$

The average over equal distances is at most the arithmetic mean, and equal to it only for equal speeds.

(c) Take the lists 1, 2, 3 and x, y, z: $$14^2 \le (1 + 4 + 9)(x^2 + y^2 + z^2)$$, so $$x^2 + y^2 + z^2 \ge \frac{196}{14} = 14$$. Equality needs $$(x, y, z)$$ to be a multiple of $$(1, 2, 3)$$. The multiple t with $$t + 4t + 9t = 14$$ is $$t = 1$$. So the least value is taken at $$(1, 2, 3)$$.

**Check.** (a) For 1, 2 and 4: $$7 \cdot 1.75 = 12.25 \ge 9$$. ✓ (b) With $$d = 120$$ km: 3 hours out, 2 hours back, 240 km in 5 hours, 48 km/h. ✓ (c) The point $$(14, 0, 0)$$ also fits the condition and gives 196, far more than 14. ✓

**Answer:** (a) shown. (b) 48 km/h. (c) 14, at $$(1, 2, 3)$$.

</details>

**13.** Lesson 4.2 met the numbers $$\left(1 + \frac{1}{n}\right)^n$$: 2, 2.25, 2.37, 2.44 and so on. Lesson 5.8 showed that they stay between 2 and 3. Show now that each one is larger than the one before:

$$\left(1 + \frac{1}{n}\right)^n < \left(1 + \frac{1}{n + 1}\right)^{n + 1}$$

Apply the inequality of the means to $$n + 1$$ numbers: n copies of $$1 + \frac{1}{n}$$ and the number 1.

<details class="check" markdown="1">
<summary>Solution</summary>

The sum of the $$n + 1$$ numbers is $$n\left(1 + \frac{1}{n}\right) + 1 = n + 2$$. So their arithmetic mean is

$$\frac{n + 2}{n + 1} = 1 + \frac{1}{n + 1}$$

Their product is $$\left(1 + \frac{1}{n}\right)^n \cdot 1$$. The inequality of the means says

$$\sqrt[n+1]{\left(1 + \frac{1}{n}\right)^n} \le 1 + \frac{1}{n + 1}$$

The numbers are not all equal, because 1 differs from $$1 + \frac{1}{n}$$. So the two sides are not equal. Raise both sides to the power $$n + 1$$, and the claim stands. ∎

**Check.** For $$n = 2$$: three numbers 1.5, 1.5 and 1. Their arithmetic mean is $$\frac{4}{3}$$ and their product is 2.25. The claim says $$2.25 < \left(\frac{4}{3}\right)^3 = 2.370$$. ✓

So the numbers climb all the time and never pass 3. Stage 8 shows that such a sequence must settle on one number. Here that number is e.

**Answer:** shown: the mean of n copies of $$1 + \frac{1}{n}$$ and one 1 is $$1 + \frac{1}{n + 1}$$, and the product is at most the mean raised to the power $$n + 1$$.

</details>

## In a paper

Charles Elkan, "Using the Triangle Inequality to Accelerate k-Means", Proceedings of the Twentieth International Conference on Machine Learning (ICML-2003), 2003.

A common task with data is to sort n points into k groups, so that each point sits with the points that are near it. The standard method is called k-means. Each group has a centre. The method repeats two moves: give every point to its nearest centre, then move every centre to the mean of its points. It stops when no point changes its group. To find the nearest centre of a point, the plain method works out the distance to all k centres. For 100,000 points and 100 centres that is 10 million distances in every round. The points can have hundreds of coordinates, so a distance is not cheap.

The paper opens with what it will do:

> The k-means algorithm is by far the most widely used method for discovering clusters in data. We show how to accelerate it dramatically, while still always computing exactly the same result as the standard algorithm. The accelerated algorithm avoids unnecessary distance calculations by applying the triangle inequality in two different ways, and by keeping track of lower and upper bounds for distances between points and centers.

Its Section 2 states the tool and the two facts that the whole method rests on:

> Our approach to accelerating k-means is based on the triangle inequality: for any three points x, y, and z, d(x, z) ≤ d(x, y) + d(y, z). This is the only "black box" property that all distance metrics d possess.
>
> The difficulty is that the triangle inequality gives upper bounds, but we need lower bounds to avoid calculations. Let x be a point and let b and c be centers; we need to know that d(x, c) ≥ d(x, b) in order to avoid calculating the actual value of d(x, c).
>
> Lemma 1: Let x be a point and let b and c be centers. If d(b, c) ≥ 2d(x, b) then d(x, c) ≥ d(x, b).
>
> Lemma 2: Let x be a point and let b and c be centers. Then d(x, c) ≥ max{0, d(x, b) − d(b, c)}.

**Read it with this lesson.**

- "For any three points x, y, and z, d(x, z) ≤ d(x, y) + d(y, z)" is the triangle inequality of Step 8. The paper calls it a black box because nothing else about the distance is used. So the method works for points with 2 coordinates and with 1,000.
- "Gives upper bounds, but we need lower bounds" is the turn of Step 4. The same inequality, solved for another term, bounds a distance from below.
- A lemma is a small theorem that serves a larger one. Lemma 1 is the short rule of problem 10: a centre that lies at least twice as far from b as the point does cannot be nearer than b.
- "Exactly the same result" is what a bound buys and an estimate does not. A distance is skipped only when the bound proves that it cannot matter. Nothing is skipped because it is merely likely not to matter.
- "Lower and upper bounds" are kept for every point from round to round. Lemma 2 says how a lower bound survives when a centre moves.

<details class="check" markdown="1">
<summary>Work it: prove the two lemmas, use them, and rebuild a row of the paper's results table. Then open.</summary>

**Asked.**

- (a) Prove Lemma 1 from the triangle inequality.
- (b) A point x is 5 away from its centre c. Three other centres lie 12, 9 and 30 away from c. Which of the three distances from x must be worked out?
- (c) Prove Lemma 2. Then use it: a point is known to be at least 20 away from a centre, and this centre now moves by 3. What is known after the move?
- (d) The paper's Table 2 reports a data set named "birch" with 100,000 points in the plane. The method needed 17 rounds for 3 centres, 38 rounds for 20 centres and 56 rounds for 100 centres. The fast method worked out 449,500, then 1,085,000, then 1,597,000 distances in all. Work out the number of distances of the plain method and the speedup, the plain number divided by the fast number.
- (e) For 100 centres, how many distances does the fast method work out for one point in one round, on average?

**Plan.** For the lemmas, write the triangle inequality for the way from b to c through x, or from x to b through c, and solve for the distance that is wanted. For the table, the plain method needs n times k distances in every round.

**Work.**

(a) The way from b to c is at most the way through x:

$$\begin{aligned} &d(b, c) \le d(b, x) + d(x, c) \\[4pt] &\Longrightarrow\quad d(x, c) \ge d(b, c) - d(x, b) \end{aligned}$$

Now use what the lemma assumes, $$d(b, c) \ge 2\,d(x, b)$$:

$$d(x, c) \ge 2\,d(x, b) - d(x, b) = d(x, b)$$

So c is not nearer to x than b is. ∎ The paper's own proof takes the same two steps.

(b) Twice the distance to its own centre is 10. The centre at 12 passes the test of Lemma 1, because $$12 \ge 10$$. The point is at least $$12 - 5 = 7$$ away from it, and the distance need not be worked out. The centre at 30 passes as well: at least 25 away. The centre at 9 fails, because $$9 < 10$$. The point may be as near as $$9 - 5 = 4$$ to it, which is less than 5. This one distance has to be worked out.

{% include figure.html name="ineq-kmeans" caption="The point x is 5 away from its centre c. For another centre, draw a circle round c with half the distance to that centre as its radius. If x lies inside, the other centre cannot be nearer. That holds for the centre 12 away and fails for the centre 9 away." %}

(c) The way from x to b is at most the way through c: $$d(x, b) \le d(x, c) + d(c, b)$$. So $$d(x, c) \ge d(x, b) - d(b, c)$$. A distance is never negative either. Together that is the lemma. ∎ For the moving centre, read b as the old place and c as the new place of the centre. The point is at least $$20 - 3 = 17$$ away from the new place. So after every round each lower bound is lowered by the distance that its centre has moved, and it is still a true lower bound. No distance has to be worked out for that.

(d) The plain method needs $$n \cdot k$$ distances in each round.

| Centres k | 3 | 20 | 100 |
| --- | --- | --- | --- |
| Rounds | 17 | 38 | 56 |
| Plain: 100,000 · k · rounds | 5,100,000 | 76,000,000 | 560,000,000 |
| Fast, from the paper | 449,500 | 1,085,000 | 1,597,000 |
| Speedup | 11.3 | 70.0 | 351 |

The paper prints 5.100e+06, 7.600e+07 and 5.600e+08 for the plain method, and the speedups 11.3, 70.0 and 351. All six numbers come out.

(e) In 56 rounds the 100,000 points are looked at 5,600,000 times. $$\frac{1{,}597{,}000}{5{,}600{,}000} = 0.29$$. On average the fast method works out less than a third of a distance where the plain method works out 100. A number below 1 is possible because the method also keeps an upper bound for the distance from a point to its own centre. Often the two kinds of bound settle a point with no distance worked out at all.

**Check.** For (b), test the bound with a point in the worst place, on the straight way from c to the centre at 12: it is 5 from c and 7 from the other centre, and 7 is not less than 5. ✓ For (d), $$\frac{5{,}100{,}000}{449{,}500} = 11.35$$, which the paper rounds to 11.3. ✓

**Answer:** (b) only the distance to the centre at 9. (c) at least 17. (d) 5.1 million, 76 million and 560 million distances, with speedups of 11.3, 70.0 and 351. (e) about 0.29 distances for a point in a round, instead of 100.

</details>

The saving grows with the number of centres. With more centres, most of them are far from any given point, and a far centre is ruled out by one comparison of two numbers that are already known.

## In code

Optional. Nothing later depends on it.

The program does two things. First it hunts for numbers that break a claimed inequality. A claim that survives 10,000 random trials is not proved by that. A claim that fails once is finished. Then it gives 5,000 points to the nearest of 20 centres, once the plain way and once with Lemma 1, and counts the distances that each way works out.

```python
import math
import random


def counterexample(claim, trials, low=-10.0, high=10.0, size=2):
    """Try a claim on random numbers. Return numbers for which it fails."""
    for _ in range(trials):
        numbers = [round(random.uniform(low, high), 2) for _ in range(size)]
        if not claim(*numbers):
            return numbers
    return None


def le(x, y):
    """x <= y, with room for the rounding of the machine."""
    return x <= y + 1e-9


def dist(p, q):
    return math.hypot(p[0] - q[0], p[1] - q[1])


def nearest_plain(points, centres):
    """The nearest centre of every point. Works out every distance."""
    count, result = 0, []
    for p in points:
        best, best_d = 0, dist(p, centres[0])
        for j in range(1, len(centres)):
            d = dist(p, centres[j])
            if d < best_d:
                best, best_d = j, d
        count += len(centres)
        result.append(best)
    return result, count


def nearest_fast(points, centres):
    """The same result. Skips a centre that Lemma 1 rules out."""
    k = len(centres)
    between = [[dist(a, b) for b in centres] for a in centres]
    count, result = k * (k - 1) // 2, []
    for p in points:
        best, best_d = 0, dist(p, centres[0])
        count += 1
        for j in range(1, k):
            if between[best][j] >= 2 * best_d:
                continue
            d = dist(p, centres[j])
            count += 1
            if d < best_d:
                best, best_d = j, d
        result.append(best)
    return result, count


def cloud(centres, per_centre, spread):
    """Points scattered round each centre."""
    return [
        (random.gauss(x, spread), random.gauss(y, spread))
        for x, y in centres
        for _ in range(per_centre)
    ]


if __name__ == "__main__":
    random.seed(5)
    claims = {
        "|a + b| <= |a| + |b|": lambda a, b: le(abs(a + b), abs(a) + abs(b)),
        "|a - b| <= |a| - |b|": lambda a, b: le(abs(a - b), abs(a) - abs(b)),
        "|a - b| >= |a| - |b|": lambda a, b: le(abs(a) - abs(b), abs(a - b)),
        "sqrt(ab) <= (a+b)/2": lambda a, b: le(math.sqrt(a * b), (a + b) / 2),
    }
    for name, claim in claims.items():
        low = 0.0 if "sqrt" in name else -10.0
        print(name.ljust(22), counterexample(claim, 10000, low))

    centres = [(random.random(), random.random()) for _ in range(20)]
    points = cloud(centres, 250, 0.02)
    plain, n_plain = nearest_plain(points, centres)
    fast, n_fast = nearest_fast(points, centres)
    print("points", len(points), "| centres", len(centres))
    print("plain", n_plain, "| fast", n_fast, "| same result:", plain == fast)
    print("saved:", round(100 * (1 - n_fast / n_plain)), "%")
```

```text
|a + b| <= |a| + |b|   None
|a - b| <= |a| - |b|   [3.59, 5.19]
|a - b| >= |a| - |b|   None
sqrt(ab) <= (a+b)/2    None
points 5000 | centres 20
plain 100000 | fast 30403 | same result: True
saved: 70 %
```

The second claim is the wrong way round, and the hunt finds numbers that break it: for 3.59 and 5.19 the left side is 1.6 and the right side is −1.6. The fast search starts with the 190 distances between the centres, which are part of its count. It then skips most centres and still gives every point the same centre as the plain search.

**Task.** The points above lie in tight clouds round the centres. Place 20 centres and 5,000 points evenly over the square instead, and count again. Does the rule save more or less? Say why before you run it.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
random.seed(5)
centres = [(random.random(), random.random()) for _ in range(20)]
even = [(random.random(), random.random()) for _ in range(5000)]
plain, n_plain = nearest_plain(even, centres)
fast, n_fast = nearest_fast(even, centres)
print("plain", n_plain, "| fast", n_fast, "| same result:", plain == fast)
print("saved:", round(100 * (1 - n_fast / n_plain)), "%")
```

```text
plain 100000 | fast 37351 | same result: True
saved: 63 %
```

It saves less. Lemma 1 rules a centre out when it lies at least twice as far from the point's own centre as the point does. A point in a tight cloud is close to its own centre, so nearly every other centre passes that test. A point that lies between two centres is far from its own centre, and then the neighbours cannot be ruled out. The result is the same in both cases. Only the amount of work differs, and it depends on the data.

</details>
