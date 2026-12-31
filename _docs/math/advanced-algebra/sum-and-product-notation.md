---
title: "Sum and Product Notation"
description: "How to calculate with a sum that you cannot write out. You learn to write a sum with the sign Σ, to take a factor out of it, to split it, to peel a term off, to shift its index, and to add a table by rows or by columns, also when its rows have different lengths. The sign Π does the same for products."
level: Intermediate
time: 120 min
math: true
prereqs:
  - /math/reading-and-reasoning/reading-a-formula-aloud/
  - /math/exponentials-and-logarithms/laws-of-logarithms/
next:
  - /math/advanced-algebra/arithmetic-and-geometric-sequences/
---

## The problem

A small temperature logger sits in a cold store for medicines. It has almost no memory, so it does not keep its readings. It keeps three numbers and updates them with every reading: how many readings there were, their total, and the total of their squares. After one day with a reading every hour it shows this.

| Readings | Total | Total of the squares |
| --- | --- | --- |
| 24 | 108.0 | 498.72 |

The inspector wants two things: the mean temperature, and the standard deviation, which says how far the readings spread around the mean. Lesson 2.1 took its formula apart:

$$s = \sqrt{\frac{1}{n-1}\sum_{i=1}^{n}\left(x_i - \bar{x}\right)^2}$$

The mean is easy: $$\bar{x} = \tfrac{108.0}{24} = 4.5$$ degrees. The spread looks impossible. Lesson 2.1 said that a sum sign is a loop, and this loop says: take each reading, subtract the mean, square, add. The readings are gone. Even while they were arriving, the logger could not have run the loop, because the loop needs the mean before it starts, and the mean is known only after the last reading.

Yet the three numbers are enough. To see it you have to stop running the loop and start calculating with the sum itself, as one object, without ever seeing a single term.

**How do you calculate with a sum whose terms you cannot write out?**

## Building the idea

### Step 1: Three dots are not a rule

How do you write down a sum of 24 terms, or of n terms? The usual way is three dots.

$$2 + 4 + 8 + \dots \qquad \text{(ten terms)}$$

What is the fourth term? Most people say 16, because each term seems to be double the one before. But the rule $$k^2 - k + 2$$ also starts 2, 4, 8, and it goes on 14, 22, 32. Ten terms of the first kind add up to 2,046. Ten terms of the second kind add up to 350. The dots ask the reader to guess the rule. The sum sign states it:

$$\sum_{k=1}^{10} 2^k = 2{,}046 \qquad\qquad \sum_{k=1}^{10}\left(k^2 - k + 2\right) = 350$$

Here are the parts of the sign again, with their names.

{% include figure.html name="sum-anatomy" caption="The index starts at the value below the sign, goes up in steps of 1, and stops after the value above the sign. For each value the term is worked out, and the results are added." %}

The letter k is the **index**. The 1 is the **lower limit**, the 5 is the **upper limit**, and $$3k - 2$$ is the **term**. Many books call the term the summand. You read it: "the sum, for k from 1 to 5, of 3k minus 2".

Three facts about these parts carry the rest of the lesson.

**The index is a dummy.** The sum in the figure is 35, a number with no k in it. So the letter can be changed to j or i or m, as long as the new letter is not in use for something else. And the question "what is k?" has no answer once the sum is finished.

**Every other letter stands still.** A letter in the term that is not the index keeps one value through the whole loop. In $$\sum_{i=1}^{n}(x_i - \bar{x})^2$$ the i moves. The n and the $$\bar{x}$$ do not. As far as this sum is concerned, they are constants. Step 3 depends on seeing that.

**The number of terms is last minus first, plus 1.** From 1 to 5 there are 5 terms. From 0 to n there are $$n + 1$$. From 7 to 31 there are 25, not 24. The extra 1 is the fence post: a fence of 10 sections needs 11 posts. If you are unsure, test the count on a tiny case: from 3 to 4 there are two terms, and $$4 - 3 + 1 = 2$$.

The limits need not be numbers. Most often the upper limit is n. Sometimes the index does not count at all and runs through a set, which is then written below the sign: $$\sum_{k \in S} a_k$$ adds one term for every member of S (sets are in lesson 2.2). And when the range is clear, papers leave the limits out: $$\sum_i x_i$$, or even $$\sum x_i$$, means "over every i there is".

### Step 2: Writing a sum with the sign

Reading turns the sign into terms. Writing goes the other way, and it is harder, because you have to find the rule. Four moves do it.

1. **Number the terms** with k = 1, 2, 3 and so on. Start at 0 when that makes the rule simpler.
2. **Find the term as a formula in k.** Look at what changes from one term to the next and at what stays.
3. **Find the last value of k.** Set your formula equal to the last term and solve for k.
4. **Check** the first term, the second term and the last term by putting the numbers in.

Take $$7 + 11 + 15 + \dots + 83$$. The terms go up in steps of 4, so the term is 4k plus something, and with k = 1 it must be 7: the term is $$4k + 3$$. The last value: $$4k + 3 = 83$$ gives $$k = 20$$.

$$7 + 11 + 15 + \dots + 83 = \sum_{k=1}^{20}(4k + 3)$$

Check: k = 1 gives 7, k = 2 gives 11, k = 20 gives 83.

A few building blocks cover most sums that you will meet.

| Pattern | Term, with k from 1 | Term, with k from 0 |
| --- | --- | --- |
| Even numbers 2, 4, 6 | $$2k$$ | $$2k + 2$$ |
| Odd numbers 1, 3, 5 | $$2k - 1$$ | $$2k + 1$$ |
| Start at a, steps of d | $$a + (k-1)d$$ | $$a + kd$$ |
| Powers 1, r, r² | $$r^{\,k-1}$$ | $$r^{\,k}$$ |
| Signs plus, minus, plus | $$(-1)^{k+1}$$ | $$(-1)^{k}$$ |
| Signs minus, plus, minus | $$(-1)^{k}$$ | $$(-1)^{k+1}$$ |

The last two rows work because an even power of minus 1 is plus 1 and an odd power is minus 1. Here they are at work, on $$1 - \tfrac{1}{3} + \tfrac{1}{5} - \tfrac{1}{7} + \dots - \tfrac{1}{99}$$. The denominators are the odd numbers, $$2k - 1$$ with k from 1. The first sign is a plus, so the sign is $$(-1)^{k+1}$$. The last value: $$2k - 1 = 99$$ gives $$k = 50$$.

$$1 - \frac{1}{3} + \frac{1}{5} - \dots - \frac{1}{99} = \sum_{k=1}^{50}\frac{(-1)^{k+1}}{2k-1}$$

Check the last term: k = 50 gives the sign $$(-1)^{51}$$, a minus, over 99.

There is more than one right answer. The first sum is also $$\sum_{k=0}^{19}(4k + 7)$$. Step 5 shows how to get from one form to the other.

### Step 3: Three rules, and two that do not exist

The rules for calculating with a sum are rules of ordinary addition, used many times in a row.

**Rule 1: a constant factor comes out.**

$$\sum_{k=1}^{n} c\,a_k = c\sum_{k=1}^{n} a_k$$

Written out for three terms it is the bracket rule of Stage 1: $$c\,a_1 + c\,a_2 + c\,a_3 = c\,(a_1 + a_2 + a_3)$$. "Constant" means: it does not contain the index. It may contain n, or $$\bar{x}$$, or anything else.

**Rule 2: a sum of terms splits.**

$$\sum_{k=1}^{n}\left(a_k + b_k\right) = \sum_{k=1}^{n} a_k + \sum_{k=1}^{n} b_k$$

Written out: $$(a_1 + b_1) + (a_2 + b_2) + (a_3 + b_3)$$ holds the same six numbers as $$(a_1 + a_2 + a_3) + (b_1 + b_2 + b_3)$$, in another order. The same holds with a minus.

**Rule 3: a constant term is counted.**

$$\sum_{k=1}^{n} c = n\,c$$

Written out: $$c + c + \dots + c$$, n times. This is the rule that people forget, because the term has no k in it and the eye expects the sum to do something with k. It does: it counts. In particular $$\sum_{k=1}^{n} 1 = n$$. When the sum does not start at 1, multiply by the number of terms: $$\sum_{k=m}^{n} c = (n - m + 1)\,c$$.

Now the two rules that people use and that do not exist.

**A sum of products is not the product of the sums.** Take $$a = (1, 2)$$ and $$b = (3, 4)$$. Then $$\sum a_k b_k = 1\cdot 3 + 2\cdot 4 = 11$$, and $$\left(\sum a_k\right)\left(\sum b_k\right) = 3 \cdot 7 = 21$$. The product of the two sums also holds the cross terms $$1 \cdot 4$$ and $$2 \cdot 3$$. Step 6 comes back to it.

**A sum of squares is not the square of the sum.** For 1 and 2: $$1 + 4 = 5$$, and $$3^2 = 9$$.

With the three rules the logger's problem falls. Expand the square inside the sum, as in lesson 1.3, and then use the rules one at a time.

$$\begin{aligned} \sum_{i=1}^{n}\left(x_i - \bar{x}\right)^2 &= \sum_{i=1}^{n}\left(x_i^2 - 2\bar{x}\,x_i + \bar{x}^2\right) \\[4pt] &= \sum_{i=1}^{n} x_i^2 \;-\; \sum_{i=1}^{n} 2\bar{x}\,x_i \;+\; \sum_{i=1}^{n}\bar{x}^2 \\[4pt] &= \sum_{i=1}^{n} x_i^2 \;-\; 2\bar{x}\sum_{i=1}^{n} x_i \;+\; n\,\bar{x}^2 \end{aligned}$$

The second line is rule 2. The third line is rule 1 for the middle sum, where $$2\bar{x}$$ is a constant, and rule 3 for the last sum, where the whole term is a constant. One more fact is needed. The mean is the total divided by n, so the total is n times the mean: $$\sum x_i = n\,\bar{x}$$. Put that into the middle.

$$\sum_{i=1}^{n} x_i^2 - 2\bar{x}\cdot n\,\bar{x} + n\,\bar{x}^2 = \sum_{i=1}^{n} x_i^2 - n\,\bar{x}^2$$

So

$$\sum_{i=1}^{n}\left(x_i - \bar{x}\right)^2 = \sum_{i=1}^{n} x_i^2 - n\,\bar{x}^2$$

The right-hand side needs the total of the squares, the number of readings and the mean. The logger has all three.

$$498.72 - 24 \cdot 4.5^2 = 498.72 - 486 = 12.72$$

$$s = \sqrt{\frac{12.72}{23}} \approx \sqrt{0.5530} \approx 0.744$$

The standard deviation is about 0.74 degrees. Not one reading was used. That is what it means to calculate with a sum.

<div class="callout callout-warn" markdown="1">
**A warning for later.** The right-hand side subtracts two numbers that are close to each other, 498.72 and 486. When the readings are large and their spread is small, the two numbers agree in almost every digit, and the little that is left over is at the mercy of rounding. Problem 9 shows how badly that can go, and how the rules of this lesson repair it.
</div>

### Step 4: Cutting a sum, and peeling off a term

A sum can be cut in two at any place.

$$\sum_{k=1}^{n} a_k = \sum_{k=1}^{m} a_k + \sum_{k=m+1}^{n} a_k$$

The second part starts at $$m + 1$$, not at m. Otherwise the term $$a_m$$ is counted twice.

Read backwards, the cut turns a sum that does not start at 1 into the difference of two sums that do:

$$\sum_{k=5}^{20} a_k = \sum_{k=1}^{20} a_k - \sum_{k=1}^{4} a_k$$

The 4 is where the mistake waits. The terms to be removed are those before the fifth, and they end at 4. Check by counting: 20 terms minus 4 terms leaves 16, and from 5 to 20 there are $$20 - 5 + 1 = 16$$.

The cut that is used most takes off the last term alone.

$$\sum_{k=1}^{n+1} a_k = \sum_{k=1}^{n} a_k + a_{n+1}$$

This line is how every running total works: the new total is the old total plus the new term. It is also what proof by induction stands on, in lesson 5.5.

The logger does exactly this. Suppose a 25th reading arrives, and it is 6.1 degrees, because someone left the door open.

| | Before | After |
| --- | --- | --- |
| Readings | 24 | 25 |
| Total | 108.0 | 108.0 + 6.1 = 114.1 |
| Total of the squares | 498.72 | 498.72 + 37.21 = 535.93 |

The new mean is $$\tfrac{114.1}{25} = 4.564$$. The new spread:

$$\begin{aligned} 535.93 - 25 \cdot 4.564^2 &= 535.93 - 520.7524 \\[4pt] &= 15.1776 \end{aligned}$$

$$s = \sqrt{\frac{15.1776}{24}} \approx 0.795$$

One warm reading has raised the standard deviation from 0.744 to 0.795 degrees, and the 24 old readings were not needed to find that out.

What does the logger show before the first reading? A total of 0. That is a convention, and the peeling rule forces it. With $$n = 0$$ the rule reads

$$\sum_{k=1}^{1} a_k = \sum_{k=1}^{0} a_k + a_1$$

The left-hand side is $$a_1$$. So the sum on the right, which has no terms, must be 0. A sum whose upper limit is below its lower limit is called an **empty sum**, and it is 0: $$\sum_{k=5}^{4} a_k = 0$$.

### Step 5: Shifting the index

Write out $$\sum_{k=3}^{7}(k-2)^2$$: it is $$1 + 4 + 9 + 16 + 25$$. Write out $$\sum_{j=1}^{5} j^2$$: it is the same five numbers. The two sums differ only in how their terms are numbered.

{% include figure.html name="sum-shift" caption="One row of terms and two ways of numbering it. Going from the upper numbering to the lower one is a substitution: j = k − 2." %}

Going from one numbering to the other is a substitution, $$j = k - 2$$, which is the same as $$k = j + 2$$. It has to be made in three places.

1. **In the term.** $$(k - 2)^2$$ becomes $$j^2$$.
2. **In the lower limit.** $$k = 3$$ becomes $$j = 1$$.
3. **In the upper limit.** $$k = 7$$ becomes $$j = 5$$.

Forget one of the three and you have a different sum. The check takes ten seconds: work out the first term and the last term before and after, and count the terms. Here the first is 1, the last is 25, and there are five terms both times.

Because the index is a dummy, you may now rename j back to k and write $$\sum_{k=1}^{5} k^2$$. People do both moves in one and say "replace k by k + 2". The term and the limits then move in opposite directions: where the term has $$k - 2$$ it gets k, which is 2 more, and both limits go down by 2. This is the pattern of lesson 3.3, where the graph of $$f(x - 2)$$ lies 2 to the right of the graph of f.

What is a shift good for? It makes two sums line up, so that they can be combined. Take

$$\sum_{k=1}^{4}(k+1)^2 - \sum_{k=1}^{4} k^2$$

Shift the first sum with $$j = k + 1$$. It becomes $$\sum_{j=2}^{5} j^2$$. Now both are sums of squares, and they overlap from 2 to 4.

$$\begin{aligned} &\left(2^2 + 3^2 + 4^2 + 5^2\right) - \left(1^2 + 2^2 + 3^2 + 4^2\right) \\[4pt] &\quad = 5^2 - 1^2 = 24 \end{aligned}$$

Everything in the middle cancels. Lesson 5.3 turns this into a method.

An index can also run backwards. Put $$j = n + 1 - k$$. When k goes from 1 up to n, j goes from n down to 1, and the sum holds the same terms, last one first:

$$\sum_{k=1}^{n} a_k = \sum_{j=1}^{n} a_{\,n+1-j}$$

For example $$\sum_{k=1}^{12}(13 - k) = 12 + 11 + \dots + 1$$ is the same as $$\sum_{j=1}^{12} j = 1 + 2 + \dots + 12$$. A sum does not care about the order of its terms, so the smaller limit is written below again.

### Step 6: A table has two totals

A table of numbers needs two indices: $$a_{ij}$$ is the entry in row i and column j. The row comes first.

{% include figure.html name="sum-table" caption="Add each row and then the row totals, or add each column and then the column totals. Both ways add the same twelve numbers." %}

Adding by rows is a sum of sums, a **double sum**:

$$\sum_{i=1}^{3}\left(\sum_{j=1}^{4} a_{ij}\right) = 10 + 9 + 13 = 32$$

A double sum is read from the inside out. The inner sum is carried out first, for one fixed value of the outer index. Its result may depend on the outer index, as 10, 9 and 13 do, and it no longer contains the inner one. The brackets are usually left out.

Adding by columns swaps the two signs:

$$\sum_{j=1}^{4}\sum_{i=1}^{3} a_{ij} = 7 + 9 + 6 + 10 = 32$$

Both are 32, because both add the same twelve numbers. So when the limits are fixed numbers, the two signs may change places:

$$\sum_{i=1}^{m}\sum_{j=1}^{n} a_{ij} = \sum_{j=1}^{n}\sum_{i=1}^{m} a_{ij}$$

Bookkeepers use this as a check and call it cross-footing: add the table both ways, and if the two totals differ, there is a mistake in the addition.

Inside the inner sum, the outer index is a constant, by the second fact of Step 1. That settles the question that Step 3 left open. What is the product of two sums?

$$\begin{aligned} \left(\sum_{i=1}^{m} a_i\right)\left(\sum_{j=1}^{n} b_j\right) &= \sum_{i=1}^{m} a_i\left(\sum_{j=1}^{n} b_j\right) \\[4pt] &= \sum_{i=1}^{m}\sum_{j=1}^{n} a_i\,b_j \end{aligned}$$

The first step is rule 1 read backwards for the outer sum: the second bracket is a constant and goes inside. The second step is rule 1 for the inner sum: $$a_i$$ is a constant there and goes inside. So the product of two sums is a double sum over every pair: every a times every b, a whole table of $$m \cdot n$$ products. The single sum $$\sum a_k b_k$$ holds only the products with equal indices, which is the diagonal of that table. And the two sums must have different index letters before they are multiplied, because each index needs to run on its own.

### Step 7: When a limit depends on the outer index

Often the rows of the table have different lengths:

$$\sum_{i=1}^{6}\sum_{j=1}^{i} a_{ij}$$

Row 1 has one term, row 2 has two, and row 6 has six. The terms fill a triangle, and there are $$1 + 2 + \dots + 6 = 21$$ of them.

{% include figure.html name="sum-triangle" caption="The same 21 terms, collected by rows on the left and by columns on the right. The limits of the inner sum are read off the picture." %}

Now the two signs cannot simply change places. $$\sum_{j=1}^{i}\sum_{i=1}^{6}$$ is not a number: its outer limit contains i, and i exists only inside the inner sum. The rule is that **a limit may contain only letters that are fixed further out**.

To swap the order, find the new limits. Four moves do it.

1. **Write all the limits as one chain of inequalities:** $$1 \le j \le i \le 6$$.
2. **The new outer index runs over everything the chain allows it:** j from 1 to 6.
3. **The new inner index runs between its neighbours in the chain,** with the outer one held fixed: $$j \le i \le 6$$, so i from j to 6.
4. **Check by counting:** column 1 has 6 terms, column 2 has 5, down to column 6 with 1. That is 21 again.

$$\sum_{i=1}^{6}\sum_{j=1}^{i} a_{ij} = \sum_{j=1}^{6}\sum_{i=j}^{6} a_{ij}$$

Why take the trouble? Because one order is often far easier than the other. If the term does not depend on the inner index, the inner sum is rule 3: a count times a constant. Example 3 below turns 21 additions into 6 products that way.

### Step 8: The product sign

Everything so far has a twin for multiplication. The sign is a capital pi, the Greek P, for "product":

$$\prod_{k=1}^{4} k = 1 \cdot 2 \cdot 3 \cdot 4 = 24$$

The index, the limits and the term work as before. The product of the whole numbers from 1 to n has its own name, n factorial, and its own sign: $$n! = \prod_{k=1}^{n} k$$. Lesson 5.7 is built on it. A product sign also appears wherever growth factors follow each other, as in Stage 4. A price that rises by 10%, falls by 5% and rises by 20% has been multiplied by $$1.10 \cdot 0.95 \cdot 1.20 = 1.254$$.

The rules change where multiplying differs from adding.

| | Sum | Product |
| --- | --- | --- |
| Nothing to combine | the empty sum is 0 | the empty product is 1 |
| A constant, n times | $$\sum_{k=1}^{n} c = n\,c$$ | $$\prod_{k=1}^{n} c = c^{\,n}$$ |
| A constant factor | $$\sum c\,a_k = c\sum a_k$$ | $$\prod c\,a_k = c^{\,n}\prod a_k$$ |
| Two kinds of term | $$\sum (a_k + b_k) = \sum a_k + \sum b_k$$ | $$\prod a_k b_k = \prod a_k \cdot \prod b_k$$ |

The empty product is 1 for the reason that the empty sum is 0. A running product has to start at the number that changes nothing when you multiply by it. This is also why $$0! = 1$$. In the third row the constant comes out once for every factor, so it comes out as $$c^{\,n}$$. And one zero among the factors makes the whole product zero, whatever the others are.

A logarithm turns a product into a sum (lesson 4.4), so it turns one sign into the other:

$$\log\left(\prod_{k=1}^{n} a_k\right) = \sum_{k=1}^{n}\log a_k \qquad \text{for positive } a_k$$

This bridge is in daily use. A product of ten thousand probabilities is usually a number so small that a calculator and a computer both show 0. The sum of their logarithms is an ordinary number. That is why papers in statistics and machine learning add log-probabilities where you would expect them to multiply probabilities. Problem 10 does it.

## Why it works

Every rule in this lesson is one of three laws of ordinary arithmetic, applied to n numbers where Stage 1 applied it to two or three.

| Law | For two or three numbers | What it becomes |
| --- | --- | --- |
| Order does not matter | $$a + b = b + a$$ | splitting a sum of terms, running an index backwards, adding a table by columns |
| Grouping does not matter | $$(a + b) + c = a + (b + c)$$ | cutting a sum, peeling off a term, the inner sum of a double sum |
| A factor goes into a bracket | $$c\,(a + b) = c\,a + c\,b$$ | taking a constant factor out, the product of two sums |

Rule 3 is counting, and a shift of the index is a new set of labels on the same terms. So the sum sign adds no new mathematics. It is bookkeeping. Its value is that the bookkeeping is the same for a million terms as for three, and that it can be done on terms that nobody has seen.

The table also says where the rules end. They are laws for finitely many numbers. A sum with infinitely many terms is a different kind of object, and for some of those the order does matter. Lesson 5.4 opens that subject, and Stage 11 is about nothing else.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** When you are not sure whether a rule exists, write the sum out for n = 2 or n = 3 and look. Two terms are enough to see that a sum of products is not a product of sums. After a shift, work out the first and the last term before and after. After a swap of two signs, draw the dots and count them. Each of these takes less time than remembering.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: A sold-out evening

An open-air theatre has 12 rows. Row k, counted from the stage, has $$18 + 4k$$ seats, and a seat in row k costs $$30 - k$$ dollars.

(a) Write the number of seats and the takings of a sold-out evening with the sum sign. (b) Compute both. (c) What does a seat cost on average?

**Asked.** Two totals over the rows, and their quotient.

**Plan.** Each total is a sum over k from 1 to 12. Multiply out the term, split the sum with rule 2, take the constants out with rule 1, and count with rule 3. What is left are the two sums $$\sum k$$ and $$\sum k^2$$ from 1 to 12, and those are added once by hand.

**Work.**

(a) The seats: $$S = \sum_{k=1}^{12}(18 + 4k)$$. A row brings in its seats times its price, so the takings are $$T = \sum_{k=1}^{12}(18 + 4k)(30 - k)$$.

(b) The two sums that everything will be reduced to:

$$\sum_{k=1}^{12} k = 1 + 2 + \dots + 12 = 78$$

$$\sum_{k=1}^{12} k^2 = 1 + 4 + 9 + \dots + 144 = 650$$

The seats:

$$\begin{aligned} S &= \sum_{k=1}^{12} 18 + 4\sum_{k=1}^{12} k = 12 \cdot 18 + 4 \cdot 78 \\[4pt] &= 216 + 312 = 528 \end{aligned}$$

For the takings, multiply out the term first: $$(18 + 4k)(30 - k) = 540 - 18k + 120k - 4k^2 = 540 + 102k - 4k^2$$.

$$\begin{aligned} T &= \sum_{k=1}^{12} 540 + 102\sum_{k=1}^{12} k - 4\sum_{k=1}^{12} k^2 \\[4pt] &= 6{,}480 + 7{,}956 - 2{,}600 \\[4pt] &= 11{,}836 \end{aligned}$$

(c) $$\tfrac{11{,}836}{528} \approx 22.42$$ dollars.

**Close.** Check the multiplied-out term against the original at both ends. Row 1: 22 seats at 29 dollars is 638, and $$540 + 102 - 4 = 638$$. Row 12: 66 seats at 18 dollars is 1,188, and $$540 + 1{,}224 - 576 = 1{,}188$$. The average price must lie between 18 and 29, and it does. It lies below the middle of the price list, which is 23.50, and that is right as well: the cheap rows at the back are the long ones.

**Answer:** 528 seats, takings of 11,836 dollars, and about 22.42 dollars a seat. Notice what the rules did. A sum whose terms were products of two brackets became three numbers, 12, 78 and 650, with fixed factors in front. Lesson 5.3 gives formulas for those sums, and then the same method works for a theatre with any number of rows.

### Example 2: Cars per household

A survey asked 200 households how many cars they have.

| Cars, x | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| Households, $$f_x$$ | 38 | 92 | 54 | 13 | 3 |

(a) Write the mean number of cars with sums over x, and compute it. (b) The spread around the mean is now $$\sum_{x=0}^{4} f_x\,(x - \bar{x})^2$$, because each value of x occurs $$f_x$$ times. Show that it equals $$\sum f_x\,x^2 - n\,\bar{x}^2$$, where n is the number of households. (c) Compute the standard deviation, with $$n - 1$$ under the bar as in the opening problem.

**Asked.** A mean, a proof that a shortcut holds for counted data, and a spread.

**Plan.** The index now runs over the values 0 to 4, not over the 200 households. The total number of cars is each value times how often it occurs. For (b), follow Step 3 line by line and watch what replaces "the total is n times the mean".

**Work.**

<details class="check" markdown="1">
<summary>Your move: write the number of households and the number of cars as sums over x. Compute the mean. Then open.</summary>

$$n = \sum_{x=0}^{4} f_x = 38 + 92 + 54 + 13 + 3 = 200$$

$$\begin{aligned} \sum_{x=0}^{4} x\,f_x &= 0 \cdot 38 + 1 \cdot 92 + 2 \cdot 54 + 3 \cdot 13 \\[4pt] &\quad {} + 4 \cdot 3 \\[4pt] &= 251 \end{aligned}$$

$$\bar{x} = \frac{\sum x\,f_x}{\sum f_x} = \frac{251}{200} = 1.255$$

The index starts at 0. The term for $$x = 0$$ adds nothing to the cars, and its 38 households still count in n.

</details>

<details class="check" markdown="1">
<summary>Your move: expand the square under the sum and use the three rules. Which letters are constants? Then open.</summary>

The index is x. The mean $$\bar{x}$$ does not change with it and is a constant. The $$f_x$$ does change with it and has to stay inside.

$$\begin{aligned} &\sum f_x\,(x - \bar{x})^2 = \sum f_x\left(x^2 - 2\bar{x}\,x + \bar{x}^2\right) \\[4pt] &\quad = \sum f_x\,x^2 \;-\; 2\bar{x}\sum f_x\,x \;+\; \bar{x}^2\sum f_x \end{aligned}$$

From the first move, $$\sum f_x\,x = n\,\bar{x}$$ and $$\sum f_x = n$$.

$$\sum f_x\,x^2 - 2\bar{x}\cdot n\,\bar{x} + \bar{x}^2 \cdot n = \sum f_x\,x^2 - n\,\bar{x}^2$$

In the last sum the constant $$\bar{x}^2$$ came out by rule 1 and left $$\sum f_x$$ behind. For counted data, that is what rule 3 turns into: the count is the sum of the frequencies.

</details>

<details class="check" markdown="1">
<summary>Your move: compute the sum of f times x squared, then the spread and s. Then open.</summary>

$$\begin{aligned} \sum f_x\,x^2 &= 0 + 92 \cdot 1 + 54 \cdot 4 + 13 \cdot 9 + 3 \cdot 16 \\[4pt] &= 92 + 216 + 117 + 48 = 473 \end{aligned}$$

$$473 - 200 \cdot 1.255^2 = 473 - 315.005 = 157.995$$

$$s = \sqrt{\frac{157.995}{199}} \approx \sqrt{0.7939} \approx 0.891$$

</details>

**Close.** The shortcut can be checked against the long way, because here the data are small enough: $$38 \cdot 1.255^2 + 92 \cdot 0.255^2 + 54 \cdot 0.745^2 + 13 \cdot 1.745^2 + 3 \cdot 2.745^2$$ is $$59.851 + 5.982 + 29.971 + 39.585 + 22.605 = 157.99$$, the same up to the rounding of the five parts.

**Answer:** the mean is 1.255 cars for each household, and the standard deviation is about 0.89 cars.

### Example 3: Off the happy path. The savings plan that should have paid 90 dollars

You pay 500 dollars into an account at the start of every month, six times. At the end of each month the account pays simple interest on every deposit that is in it: the month's rate times 500 dollars. The rates of the six months were 0.4%, 0.4%, 0.5%, 0.5%, 0.6% and 0.6%, so one deposit earned $$e_j$$ = 2, 2, 2.50, 2.50, 3 and 3 dollars in the months j = 1 to 6.

Before the statement arrives you estimate: the six months pay $$2 + 2 + 2.5 + 2.5 + 3 + 3 = 15$$ dollars on a deposit, and there are six deposits, so the interest is 90 dollars. The statement says 56.50.

Write the interest as a double sum, find out who is right, and compute it in both orders.

Here is the plan. Work it before you open the solution.

**Plan.** Number the deposits with i and the months with j. Write the interest as a sum over the deposits, and inside it a sum over the months in which that deposit earns. Pin the inner limits down by asking about one deposit: in which months is deposit i in the account? Then swap the order with the four moves of Step 7.

<details class="check" markdown="1">
<summary>Solution</summary>

**The wrong turn.** The estimate is this double sum:

$$\sum_{i=1}^{6}\sum_{j=1}^{6} e_j = 6 \cdot 15 = 90$$

Its inner limits do not depend on i. It lets every deposit earn in every month, including the months before the deposit was made.

*How to notice:* test the sum on its most extreme term. The sixth deposit is paid in at the start of month 6. It earns in one month, 3 dollars, and the estimate gives it 15.

**The right sum.** Deposit i is in the account in the months i to 6.

$$\text{interest} = \sum_{i=1}^{6}\sum_{j=i}^{6} e_j$$

By rows, deposit after deposit:

| Deposit i | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| Earns in months | 1 to 6 | 2 to 6 | 3 to 6 | 4 to 6 | 5 to 6 | 6 |
| Dollars | 15 | 13 | 11 | 8.50 | 6 | 3 |

$$15 + 13 + 11 + 8.5 + 6 + 3 = 56.5$$

**The other order.** The chain of inequalities is $$1 \le i \le j \le 6$$. The new outer index j runs from 1 to 6. The new inner index i runs between its neighbours, from 1 to j.

$$\sum_{i=1}^{6}\sum_{j=i}^{6} e_j = \sum_{j=1}^{6}\sum_{i=1}^{j} e_j = \sum_{j=1}^{6} j\,e_j$$

The last step is rule 3. The term $$e_j$$ does not contain the inner index i, so the inner sum is the number of its terms, j, times $$e_j$$. In words: in month j there are j deposits in the account, and each of them earns $$e_j$$.

$$\begin{aligned} \sum_{j=1}^{6} j\,e_j &= 1 \cdot 2 + 2 \cdot 2 + 3 \cdot 2.5 + 4 \cdot 2.5 \\[4pt] &\quad {} + 5 \cdot 3 + 6 \cdot 3 \\[4pt] &= 2 + 4 + 7.5 + 10 + 15 + 18 \\[4pt] &= 56.5 \end{aligned}$$

{% include figure.html name="sum-deposits" caption="Each filled box is one deposit earning in one month. The estimate of 90 dollars filled all 36 boxes. Only 21 are filled." %}

**Check.** Both orders give 56.50, and they were computed from different numbers: six row totals in one case, six products in the other.

**Answer:** the statement is right, the interest is 56.50 dollars. The second order is also the cheaper one: 6 products where the first order needed 21 additions. For a plan that runs 30 years, the first order adds 64,980 numbers and the second multiplies 360 times.

</details>

## What people get wrong

- **"The sum of a constant is the constant."** $$\sum_{k=1}^{n} c$$ is $$n\,c$$. *How to notice:* write it out for n = 3. The sum counts, even when the term ignores the index.
- **"The sum of the products is the product of the sums."** *How to notice:* count the products. $$\sum a_k b_k$$ has n of them, and $$\left(\sum a_k\right)\left(\sum b_k\right)$$ has n times n.
- **"From 5 to 20 there are 15 terms."** There are 16. *How to notice:* last minus first plus 1, and test the count on "from 5 to 6".
- **"The sum from 5 to 20 is the sum to 20 minus the sum to 5."** That removes the fifth term as well. *How to notice:* count the terms on both sides, 16 against 15.
- **The term is shifted and the limits are not.** Or the limits are moved in the same direction as the term. *How to notice:* compute the first and the last term before and after the shift.
- **One letter for two indices.** $$\left(\sum_k a_k\right)\left(\sum_k b_k\right)$$ is rewritten as $$\sum_k a_k b_k$$, because the two k look like the same k. *How to notice:* before two sums meet, give each its own letter.
- **Two signs are swapped although a limit depends on an index.** *How to notice:* read each limit and ask whether every letter in it is fixed further out. If not, write the chain of inequalities.
- **"A product with no factors is 0."** It is 1. *How to notice:* peel the last factor off a product with one factor, and see what must remain.

## Your turn

Thirteen problems. Each solution is folded. Work the problem first, then open it.

### Warm-up

**1.** Write out the terms and compute.

(a) $$\sum_{k=1}^{5}(4k - 1)$$ (b) $$\sum_{j=0}^{4} 2^j$$ (c) $$\sum_{i=2}^{5}\frac{1}{i}$$ (d) $$\sum_{k=1}^{6}(-1)^k\,k$$ (e) $$\sum_{k=3}^{7} 5$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$3 + 7 + 11 + 15 + 19 = 55$$

(b) $$1 + 2 + 4 + 8 + 16 = 31$$. The index starts at 0, and $$2^0 = 1$$.

(c) $$\tfrac{1}{2} + \tfrac{1}{3} + \tfrac{1}{4} + \tfrac{1}{5} = \tfrac{30 + 20 + 15 + 12}{60} = \tfrac{77}{60} \approx 1.283$$

(d) $$-1 + 2 - 3 + 4 - 5 + 6 = 3$$. Each pair adds 1, and there are three pairs.

(e) The term has no k. The sum counts: from 3 to 7 there are $$7 - 3 + 1 = 5$$ terms, so it is $$5 \cdot 5 = 25$$.

**Check.** In (a) the terms go up by 4, as the 4k says they must. In (b) the result is one less than the next power, $$2^5 = 32$$. Lesson 5.2 shows why that always happens.

**Answer:** 55, 31, 77/60, 3 and 25.

</details>

**2.** Write each sum with the sum sign, and say how many terms it has.

(a) $$5 + 10 + 15 + \dots + 100$$ (b) $$7 + 9 + 11 + \dots + 99$$ (c) $$\tfrac{1}{2} - \tfrac{1}{4} + \tfrac{1}{8} - \dots - \tfrac{1}{1024}$$ (d) $$x + \tfrac{x^2}{2} + \tfrac{x^3}{3} + \dots + \tfrac{x^n}{n}$$

<details class="check" markdown="1">
<summary>Solution</summary>

Use the four moves of Step 2 each time: number the terms, find the term, find the last value, check.

(a) Multiples of 5: the term is 5k. The last: $$5k = 100$$ gives $$k = 20$$.

$$\sum_{k=1}^{20} 5k \qquad \text{20 terms}$$

(b) Odd numbers in steps of 2, starting at 7: the term is $$2k + 5$$ with k from 1. The last: $$2k + 5 = 99$$ gives $$k = 47$$.

$$\sum_{k=1}^{47}(2k + 5) \qquad \text{47 terms}$$

With the term $$2k - 1$$ from the table, the same sum is $$\sum_{k=4}^{50}(2k - 1)$$, and $$50 - 4 + 1 = 47$$ again.

(c) The denominators are powers of 2, and $$1024 = 2^{10}$$. The first sign is a plus.

$$\sum_{k=1}^{10}\frac{(-1)^{k+1}}{2^k} \qquad \text{10 terms}$$

(d) The power and the denominator are both k.

$$\sum_{k=1}^{n}\frac{x^k}{k} \qquad n \text{ terms}$$

Here x is not the index. It keeps one value through the whole sum.

**Check.** (a) k = 1 gives 5 and k = 20 gives 100. (b) k = 1 gives 7 and k = 47 gives 99. (c) k = 1 gives $$+\tfrac{1}{2}$$, k = 2 gives $$-\tfrac{1}{4}$$, and k = 10 gives $$(-1)^{11}$$, a minus, over 1024. (d) k = 1 gives x and k = n gives $$\tfrac{x^n}{n}$$.

**Answer:** as above, with 20, 47, 10 and n terms. Other forms are right as well, as long as they give the same terms. The first term, the last term and the count are a quick test: if one of them differs, the form is wrong. If all three agree, look at a term in the middle too, because Step 1 showed two rules that agree at the start and then part.

</details>

**3.** You are told only this: $$\sum_{k=1}^{20} a_k = 50$$ and $$\sum_{k=1}^{20} b_k = -12$$. Find each of the following, or say that it cannot be found.

(a) $$\sum_{k=1}^{20}(3a_k - 2b_k + 4)$$ (b) $$\sum_{k=1}^{21} a_k$$, if $$a_{21} = 3$$ (c) $$\sum_{k=2}^{20} a_k$$, if $$a_1 = 7$$ (d) $$\sum_{k=1}^{20} a_k b_k$$ (e) $$\sum_{k=1}^{20}(a_k - 2.5)$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Rules 2, 1 and 3:

$$\begin{aligned} &3\sum a_k - 2\sum b_k + \sum 4 \\[4pt] &\quad = 3 \cdot 50 - 2 \cdot (-12) + 20 \cdot 4 \\[4pt] &\quad = 150 + 24 + 80 = 254 \end{aligned}$$

(b) Peel off the last term backwards: $$50 + 3 = 53$$.

(c) Cut off the first term: $$50 - 7 = 43$$.

(d) It cannot be found. The two totals do not fix the sum of the products. A short pair of lists shows it. Take $$a = (1, 2)$$ and $$b = (3, 4)$$: the sum of the products is $$3 + 8 = 11$$. Now swap the two entries of a, to $$(2, 1)$$. Both totals are as before, and the sum of the products is $$6 + 4 = 10$$.

(e) $$\sum a_k - \sum 2.5 = 50 - 20 \cdot 2.5 = 0$$.

**Check.** In (a), the 4 was counted 20 times. A result of 178 would mean that it was counted once. In (e) the 2.5 is the mean of the $$a_k$$, because $$\tfrac{50}{20} = 2.5$$. The result says that the distances from the mean add up to zero, and that is true for every list: $$\sum(x_i - \bar{x}) = n\bar{x} - n\bar{x} = 0$$.

**Answer:** 254, 53, 43, cannot be found, 0.

</details>

**4.** Shift and cut.

(a) Rewrite $$\sum_{k=3}^{12}(k-2)^2$$ so that the index starts at 1. Then compute it.

(b) Rewrite $$\sum_{k=0}^{9}(k+1)\,3^k$$ with the new index $$j = k + 1$$.

(c) You know that $$\sum_{k=1}^{20} k = 210$$. Find $$\sum_{k=5}^{20} k$$.

(d) Rewrite $$\sum_{k=1}^{9}(10-k)^2$$ with the index running backwards, and compute it with the help of (a).

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Put $$j = k - 2$$. The term becomes $$j^2$$, the lower limit $$3 - 2 = 1$$, the upper limit $$12 - 2 = 10$$.

$$\begin{aligned} \sum_{j=1}^{10} j^2 &= 1 + 4 + 9 + 16 + 25 + 36 + 49 \\[4pt] &\quad {} + 64 + 81 + 100 \\[4pt] &= 385 \end{aligned}$$

(b) With $$k = j - 1$$ the term becomes $$j \cdot 3^{\,j-1}$$. The limits: k = 0 gives j = 1, and k = 9 gives j = 10.

$$\sum_{j=1}^{10} j\,3^{\,j-1}$$

(c) The terms to remove are those from 1 to 4, and $$1 + 2 + 3 + 4 = 10$$.

$$\sum_{k=5}^{20} k = 210 - 10 = 200$$

(d) Put $$j = 10 - k$$. When k runs from 1 to 9, j runs from 9 down to 1, and the term is $$j^2$$.

$$\sum_{k=1}^{9}(10-k)^2 = \sum_{j=1}^{9} j^2 = 385 - 100 = 285$$

The last step peels the tenth term, 100, off the sum of (a).

**Check.** (a) First term before: $$(3-2)^2 = 1$$. After: 1. Last term before: $$(12-2)^2 = 100$$. After: 100. Ten terms both times. (b) First term before: $$1 \cdot 3^0 = 1$$, after: $$1 \cdot 3^0 = 1$$. Last term before: $$10 \cdot 3^9$$, after: $$10 \cdot 3^9$$. (c) From 5 to 20 there are 16 terms with a mean of 12.5, the middle of 5 and 20, and $$16 \cdot 12.5 = 200$$. (d) Written out, the sum is $$81 + 64 + \dots + 1$$.

**Answer:** (a) 385. (b) $$\sum_{j=1}^{10} j\,3^{\,j-1}$$. (c) 200. (d) 285.

</details>

**5.** Products.

(a) Compute $$\prod_{k=1}^{5} k$$. (b) Compute $$\prod_{k=1}^{4}\left(1 + \tfrac{1}{k}\right)$$. (c) You know that $$\prod_{k=1}^{3} a_k = 30$$. Find $$\prod_{k=1}^{3} 2a_k$$. (d) Compare $$\sum_{k=1}^{10} 2$$ and $$\prod_{k=1}^{10} 2$$. (e) What is $$\prod_{k=1}^{0} a_k$$?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$1 \cdot 2 \cdot 3 \cdot 4 \cdot 5 = 120$$. This is 5 factorial.

(b) Write each factor as one fraction: $$1 + \tfrac{1}{k} = \tfrac{k+1}{k}$$.

$$\frac{2}{1} \cdot \frac{3}{2} \cdot \frac{4}{3} \cdot \frac{5}{4} = 5$$

Each numerator cancels the next denominator. Only the last numerator and the first denominator are left.

(c) The 2 comes out once for each of the three factors: $$2^3 \cdot 30 = 240$$.

(d) The sum is $$10 \cdot 2 = 20$$. The product is $$2^{10} = 1{,}024$$.

(e) An empty product: 1.

**Check.** (c) Try it with numbers. The factors 2, 3 and 5 have the product 30. Doubled, they are 4, 6 and 10, with the product 240. The answer 60 would mean that the 2 came out once only. (b) With five factors the same cancelling gives 6, and with n factors $$n + 1$$.

**Answer:** 120, 5, 240, 20 against 1,024, and 1.

</details>

### In the wild

**6.** Three loads lie on a plank. Their positions are measured from the left end of the plank, whose own mass is left out.

| Mass in kg, $$m_i$$ | 4 | 10 | 6 |
| --- | --- | --- | --- |
| Position in m, $$x_i$$ | 0.2 | 0.5 | 1.4 |

The plank balances on a support at $$\bar{x} = \dfrac{\sum m_i\,x_i}{\sum m_i}$$.

(a) Where is the balance point? (b) A fourth load is to be placed at 2.0 m, so that the balance point moves to 1.0 m. How heavy must it be? (c) Someone measures all positions from a mark that lies 0.3 m to the left of the plank's end, so every $$x_i$$ is larger by 0.3. Show with the rules, without the numbers, what happens to $$\bar{x}$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\sum m_i x_i = 4 \cdot 0.2 + 10 \cdot 0.5 + 6 \cdot 1.4 = 0.8 + 5 + 8.4 = 14.2$$ and $$\sum m_i = 20$$.

$$\bar{x} = \frac{14.2}{20} = 0.71 \text{ m}$$

(b) A fourth load m at 2.0 m adds one term to each sum. Peel it off:

$$\begin{aligned} &\frac{14.2 + 2.0\,m}{20 + m} = 1.0 \\[4pt] &\text{so}\quad 14.2 + 2m = 20 + m \end{aligned}$$

$$m = 5.8 \text{ kg}$$

(c) Replace each $$x_i$$ by $$x_i + 0.3$$, split with rule 2 and take the constant out with rule 1.

$$\frac{\sum m_i\,(x_i + 0.3)}{\sum m_i} = \frac{\sum m_i\,x_i + 0.3\sum m_i}{\sum m_i} = \bar{x} + 0.3$$

The balance point moves by 0.3 as well. It is a place on the plank, and it does not depend on where the tape measure starts.

**Check.** (a) 0.71 m lies between the outer loads at 0.2 and 1.4, and nearer to the heavy load at 0.5. (b) With 5.8 kg: $$\tfrac{14.2 + 11.6}{25.8} = \tfrac{25.8}{25.8} = 1$$. (c) With the numbers: the positions 0.5, 0.8 and 1.7 give $$\tfrac{2 + 8 + 10.2}{20} = 1.01 = 0.71 + 0.3$$.

**Answer:** (a) at 0.71 m. (b) 5.8 kg. (c) $$\bar{x}$$ grows by 0.3, so the point on the plank is the same.

</details>

**7.** A bakery forecasts how many loaves it will sell. Five days:

| Day | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| Sold, $$y_i$$ | 210 | 340 | 185 | 420 | 265 |
| Forecast, $$p_i$$ | 200 | 355 | 190 | 380 | 270 |

The error of a day is $$e_i = y_i - p_i$$. A common measure of a forecast is the root of the mean squared error:

$$\text{RMSE} = \sqrt{\frac{1}{n}\sum_{i=1}^{n} e_i^2}$$

(a) Compute it. (b) A colleague says: "The errors add up to 25. Squared, that is 625. Divided by 5 it is 125, and the root is 11.2." Find the mistake. (c) Which share of $$\sum e_i^2$$ comes from day 4? What does that tell you about this measure?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The errors are 10, −15, −5, 40 and −5. Their squares are 100, 225, 25, 1,600 and 25.

$$\sum e_i^2 = 1{,}975 \qquad \frac{1{,}975}{5} = 395 \qquad \sqrt{395} \approx 19.9$$

(b) The colleague computed $$\left(\sum e_i\right)^2$$ in place of $$\sum e_i^2$$. The square of the sum is not the sum of the squares. Here it is worse than a wrong number: in $$\sum e_i$$ the errors of opposite sign cancel before anything is squared. A forecast that is 100 too high on one day and 100 too low on the next would get an error of 0.

*How to notice:* the reach of the sum sign. In the formula, the square sits on $$e_i$$, inside the sum.

(c) $$\tfrac{1{,}600}{1{,}975} \approx 81\%$$. One day out of five carries four fifths of the sum. Squaring gives large errors a large weight: an error four times as big counts sixteen times. The mean of the sizes of the errors, $$\tfrac{10 + 15 + 5 + 40 + 5}{5} = 15$$, is smaller than 19.9 for that reason.

**Check.** The RMSE must lie between the smallest and the largest size of an error, 5 and 40. Both 19.9 and 11.2 do, so this check cannot tell them apart. The reach of the sum sign can.

**Answer:** (a) about 19.9 loaves. (b) The square was taken outside the sum. (c) 81%, so this measure is driven by the worst days.

</details>

**8.** A company has three branches and prints their sales for the four quarters, in thousands of dollars, with totals.

| | Q1 | Q2 | Q3 | Q4 | Total |
| --- | --- | --- | --- | --- | --- |
| North | 12 | 15 | 11 | 18 | 56 |
| East | 8 | 9 | 14 | 10 | 41 |
| South | 20 | 17 | 19 | 22 | 78 |
| Total | 40 | 41 | 44 | 52 | |

(a) Add the three row totals, and add the four column totals. What follows? (b) Can you tell from the seven printed totals alone which of them is wrong? (c) Find the wrong one. (d) Write the grand total as a double sum in both orders.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Row totals: $$56 + 41 + 78 = 175$$. Column totals: $$40 + 41 + 44 + 52 = 177$$. Both are the sum of the same twelve numbers and would have to be equal. So at least one printed total is wrong.

(b) It cannot be decided from the totals. A row total that is 2 too small explains the difference as well as a column total that is 2 too large, and so do several errors together. The cross-check finds that there is a mistake. It does not find where.

(c) Go back to the twelve entries. The rows: $$12 + 15 + 11 + 18 = 56$$, $$8 + 9 + 14 + 10 = 41$$ and $$20 + 17 + 19 + 22 = 78$$. All three are right. The columns: 40, 41, 44, and $$18 + 10 + 22 = 50$$. The total of Q4 is printed as 52 and is 50.

(d) With $$a_{ij}$$ for branch i in quarter j:

$$\sum_{i=1}^{3}\sum_{j=1}^{4} a_{ij} = \sum_{j=1}^{4}\sum_{i=1}^{3} a_{ij} = 175$$

**Check.** With 50 in place of 52 the column totals add up to 175, like the row totals.

**Answer:** (a) 175 against 177, so there is a mistake. (b) No. (c) The Q4 total should be 50. (d) 175 in both orders. One more caution: two totals that agree are not proof either. If one row total were 2 too large and another 2 too small, both ways of adding would still give 175.

</details>

**9.** This is the warning of Step 3. A second logger records air pressure in hectopascals. After ten readings it shows

| Readings | Total | Total of the squares |
| --- | --- | --- |
| 10 | 10,132.0 | 10,265,745.94 |

(a) Compute the mean, then $$\sum(x_i - \bar{x})^2$$ with the shortcut of Step 3, then s. Keep every digit until the end.

(b) A colleague rounds the mean to 1,013, "because the gauge shows whole hectopascals anyway", and gets a standard deviation of about 21 hPa. All ten readings lay between 1,012 and 1,014. Reproduce the colleague's number and find the mistake.

(c) A cheap logger stores its totals with 7 significant figures, which is about what a common number format of small processors holds. It has therefore stored the total of the squares as 10,265,750. Which s does that give, if everything after that is computed exactly?

(d) The repair: the logger subtracts 1,000 from every reading before it adds anything. With $$y_i = x_i - 1{,}000$$ it then shows the total 132.0 and the total of the squares 1,745.94. Show with the rules that $$\sum(y_i - \bar{y})^2 = \sum(x_i - \bar{x})^2$$. Compute s from the new numbers, and say why 7 significant figures are now enough.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\bar{x} = \tfrac{10{,}132.0}{10} = 1{,}013.2$$ and $$\bar{x}^2 = 1{,}026{,}574.24$$.

$$\begin{aligned} &10{,}265{,}745.94 - 10 \cdot 1{,}026{,}574.24 \\[4pt] &\quad = 10{,}265{,}745.94 - 10{,}265{,}742.40 \\[4pt] &\quad = 3.54 \end{aligned}$$

$$s = \sqrt{\frac{3.54}{9}} \approx \sqrt{0.3933} \approx 0.627 \text{ hPa}$$

(b) With 1,013 as the mean: $$10 \cdot 1{,}013^2 = 10{,}261{,}690$$.

$$\begin{aligned} &10{,}265{,}745.94 - 10{,}261{,}690 = 4{,}055.94 \\[4pt] &s = \sqrt{\frac{4{,}055.94}{9}} \approx 21.2 \end{aligned}$$

The mistake is rounding before a subtraction of two numbers that are nearly equal. The two numbers in (a) agree in their first seven digits, and the answer lives in what comes after. Changing the mean by 0.2, which is 0.02% of it, changes the second number by 4,052, more than a thousand times the answer.

*How to notice:* a standard deviation cannot be larger than the whole range of the data. Readings between 1,012 and 1,014 cannot spread by 21.

(c) $$10{,}265{,}750 - 10{,}265{,}742.4 = 7.6$$, so $$s = \sqrt{\tfrac{7.6}{9}} \approx 0.919$$ hPa. That is 47% too large, and nothing on the display warns of it.

(d) First the mean. By rules 2 and 3, $$\sum y_i = \sum x_i - 1{,}000\,n$$. Divide by n: $$\bar{y} = \bar{x} - 1{,}000$$. Then each term:

$$y_i - \bar{y} = (x_i - 1{,}000) - (\bar{x} - 1{,}000) = x_i - \bar{x}$$

The two sums have the same terms, one by one, so they are equal. Moving all readings by the same amount moves the mean with them and leaves every distance from the mean as it was. Now the numbers:

$$\begin{aligned} &\bar{y} = 13.2 \\[4pt] &1{,}745.94 - 10 \cdot 13.2^2 = 1{,}745.94 - 1{,}742.4 \\[4pt] &\quad = 3.54 \end{aligned}$$

$$s = \sqrt{\frac{3.54}{9}} \approx 0.627$$

The two numbers that are subtracted now agree in their first three digits only. Of 7 significant figures, 4 are left for the answer. Before the repair, the two numbers agreed in seven digits, and none were left.

**Check.** The result 3.54 can be confirmed from readings that fit the display. The ten values 1,012.1, 1,013.4, 1,014.0, 1,012.8, 1,013.9, 1,012.5, 1,013.1, 1,013.6, 1,012.9 and 1,013.7 have the total 10,132.0. Their distances from 1,013.2 are −1.1, 0.2, 0.8, −0.4, 0.7, −0.7, −0.1, 0.4, −0.3 and 0.5, with the squares 1.21, 0.04, 0.64, 0.16, 0.49, 0.49, 0.01, 0.16, 0.09 and 0.25, which add up to 3.54.

**Answer:** (a) 1,013.2 hPa, 3.54 and $$s \approx 0.63$$ hPa. (b) 21.2, from rounding the mean before the subtraction. (c) 0.92 hPa. (d) The spread does not change when every reading is moved by the same amount, and with small numbers the subtraction keeps enough digits. Keep this pattern in mind: when a formula subtracts two large numbers that are nearly equal, change the formula before you trust the result.

</details>

**10.** A production line tests each circuit board at five stations in a row. Of the boards that reach a station, these shares pass it:

| Station | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| Share that passes, $$p_k$$ | 0.9 | 0.8 | 0.95 | 0.5 | 0.7 |

(a) Write the share of all boards that pass every station with a product sign, and compute it. (b) Compute it again as a sum of logarithms to the base 10. (c) Which station contributes most to the loss, and which share of the sum in (b) is its part? (d) A language model gives every one of the 10,000 words of a text the probability 0.9. The probability of the whole text is the product. Find it.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Shares that follow each other multiply, as in lesson 1.1.

$$\prod_{k=1}^{5} p_k = 0.9 \cdot 0.8 \cdot 0.95 \cdot 0.5 \cdot 0.7 = 0.2394$$

(b) The logarithm of a product is the sum of the logarithms.

$$\begin{aligned} \sum_{k=1}^{5}\log p_k &= -0.0458 - 0.0969 - 0.0223 \\[4pt] &\quad {} - 0.3010 - 0.1549 \\[4pt] &= -0.6209 \end{aligned}$$

$$10^{-0.6209} \approx 0.2394$$

(c) Station 4. Its term is −0.3010 of −0.6209, which is 48% of the sum. In the product it is hard to say how much one factor "contributes". In the sum of the logarithms it is a share like any other.

(d) The product is $$0.9^{10{,}000}$$. Its logarithm is a sum of 10,000 equal terms, and rule 3 counts them:

$$\sum_{k=1}^{10{,}000}\log 0.9 = 10{,}000 \cdot (-0.045757) = -457.57$$

So the product is $$10^{-457.57} = 10^{0.43} \cdot 10^{-458} \approx 2.7 \cdot 10^{-458}$$. This is far below the smallest number that a pocket calculator can show, about $$10^{-99}$$, and below what the usual number format of a computer can hold, about $$10^{-323}$$. The sum of the logarithms, −457.57, is an ordinary number.

**Check.** (a) Step by step: 0.9 times 0.8 is 0.72, times 0.95 is 0.684, times 0.5 is 0.342, times 0.7 is 0.2394. The result must be smaller than the smallest factor, 0.5, and it is. (b) agrees with (a) to four figures.

**Answer:** (a) 0.2394, so about 24% of the boards pass. (b) −0.6209, which gives 0.2394 again. (c) Station 4, with 48% of the sum. (d) About $$2.7 \cdot 10^{-458}$$, a number that is worked with only through its logarithm.

</details>

### Stretch

**11.** Eight teams play a tournament. Number them 1 to 8.

(a) Every team plays every other team once. A game is a pair of teams i and j with $$i < j$$. Write the number of games as a double sum of the term 1, and compute it.

(b) Swap the order of the two sums and compute it again. One of the inner sums is empty. Which one?

(c) In a league, every team plays every other team twice, once at home and once away. Show with a square table of all pairs (i, j) that the number of games is $$8 \cdot 8 - 8$$, and that it is twice the answer of (a).

(d) Use the picture of (c) to find a formula for the number of games among n teams who meet once. Use it for 20 teams.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) For team i, the partners with a larger number are $$j = i + 1$$ to 8.

$$\begin{aligned} \sum_{i=1}^{8}\sum_{j=i+1}^{8} 1 &= \sum_{i=1}^{8}(8 - i) \\[4pt] &= 7 + 6 + 5 + 4 + 3 + 2 + 1 \\[4pt] &\quad {} + 0 \\[4pt] &= 28 \end{aligned}$$

The inner sum is rule 3: from $$i + 1$$ to 8 there are $$8 - (i + 1) + 1 = 8 - i$$ terms.

(b) The chain is $$1 \le i < j \le 8$$. The outer index j runs from 1 to 8. The inner index i runs from 1 to $$j - 1$$, because it must stay below j.

$$\sum_{j=1}^{8}\sum_{i=1}^{j-1} 1 = \sum_{j=1}^{8}(j - 1) = 0 + 1 + 2 + \dots + 7 = 28$$

For $$j = 1$$ the inner sum runs from 1 to 0. It is empty and adds 0: team 1 has no partner with a smaller number. The empty sum does its work here without any special case.

(c) The square table has a box for every pair (i, j), with i as the home team: $$8 \cdot 8 = 64$$ boxes. The 8 boxes on the diagonal have $$i = j$$ and are no games. That leaves $$64 - 8 = 56$$ games. The boxes above the diagonal have $$j > i$$. They are the pairs of (a), 28 of them. The boxes below it have $$j < i$$. Swapping i and j turns each of them into one box above the diagonal, so there are 28 of those as well.

{% include figure.html name="sum-square" caption="All pairs of eight teams. The square is the diagonal plus two triangles of the same size: 64 = 8 + 28 + 28." %}

(d) For n teams, the square has $$n^2$$ boxes, and the diagonal has n. With T for the number of boxes in one triangle:

$$n^2 = n + 2T \qquad\text{so}\qquad T = \frac{n^2 - n}{2} = \frac{n(n-1)}{2}$$

For 20 teams: $$\tfrac{20 \cdot 19}{2} = 190$$ games.

**Check.** The formula gives $$\tfrac{8 \cdot 7}{2} = 28$$ for eight teams, as counted twice above. For two teams it gives 1, and for one team 0.

**Answer:** (a) and (b) 28 games. (c) 56 games, twice 28. (d) $$\tfrac{n(n-1)}{2}$$, which is 190 for 20 teams. You have just found a formula for $$1 + 2 + \dots + (n-1)$$ without adding anything: a double sum, a picture and a count.

</details>

**12.** Let $$S = \sum_{k=1}^{100} k$$.

(a) Write S again with the index running backwards. (b) Add the two forms of S, term by term, and use rules 2 and 3. (c) Do the same for $$\sum_{k=1}^{n} k$$. (d) Use the result and a cut to find $$51 + 52 + \dots + 100$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) With $$j = 101 - k$$, as in Step 5, and j renamed to k afterwards:

$$S = \sum_{k=1}^{100}(101 - k)$$

(b) Both sums run from 1 to 100, so rule 2, read backwards, joins them into one.

$$\begin{aligned} 2S &= \sum_{k=1}^{100} k + \sum_{k=1}^{100}(101 - k) \\[4pt] &= \sum_{k=1}^{100}\left(k + 101 - k\right) = \sum_{k=1}^{100} 101 \\[4pt] &= 100 \cdot 101 \end{aligned}$$

So $$S = \tfrac{10{,}100}{2} = 5{,}050$$. In words: write the numbers forwards and, below them, backwards. Each column adds up to 101, and there are 100 columns.

(c) The reversed form is $$\sum_{k=1}^{n}(n + 1 - k)$$. Each column adds up to $$n + 1$$, and there are n columns:

$$2S = n\,(n+1) \qquad\text{so}\qquad \sum_{k=1}^{n} k = \frac{n\,(n+1)}{2}$$

(d) Cut the sum at 50.

$$\begin{aligned} \sum_{k=51}^{100} k &= \sum_{k=1}^{100} k - \sum_{k=1}^{50} k = 5{,}050 - \frac{50 \cdot 51}{2} \\[4pt] &= 5{,}050 - 1{,}275 = 3{,}775 \end{aligned}$$

**Check.** The formula gives 78 for n = 12, the sum that Example 1 added by hand, and 210 for n = 20, the sum given in problem 4. With $$n - 1$$ in place of n it gives $$\tfrac{(n-1)\,n}{2}$$, the triangle of problem 11. For (d): 50 numbers with a mean of 75.5, the middle of 51 and 100, and $$50 \cdot 75.5 = 3{,}775$$.

**Answer:** (b) 5,050. (c) $$\tfrac{n(n+1)}{2}$$. (d) 3,775. Lesson 5.2 comes back to this trick and uses it on every sum whose terms go up in equal steps.

</details>

**13.** The square of a sum, and the rule that does not exist.

(a) Write $$\left(\sum_{i=1}^{3} a_i\right)^2$$ as a double sum. How many terms does it have? (b) Sort the terms into those with $$i = j$$, those with $$i < j$$ and those with $$i > j$$, and write the square of the sum with their help. (c) Check your result for $$a = (1, 2, 3)$$. (d) Each of the lists $$b = (0, 0, 5)$$, $$b = (5, 0, 0)$$ and $$b = (1, 2, 2)$$ has the total 5. Compute $$\sum a_i b_i$$ for each, with the a of (c). What do the three results say about finding $$\sum a_i b_i$$ from the two totals?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The square is a product of two sums, and each needs its own index, as at the end of Step 6.

$$\left(\sum_{i=1}^{3} a_i\right)^2 = \left(\sum_{i=1}^{3} a_i\right)\left(\sum_{j=1}^{3} a_j\right) = \sum_{i=1}^{3}\sum_{j=1}^{3} a_i\,a_j$$

It has $$3 \cdot 3 = 9$$ terms.

(b) The three terms with $$i = j$$ are the squares $$a_i^2$$. A term with $$i > j$$ equals the term with the two indices swapped, because $$a_i a_j = a_j a_i$$. So the terms below the diagonal repeat those above it, as in problem 11.

$$\left(\sum_{i=1}^{3} a_i\right)^2 = \sum_{i=1}^{3} a_i^2 + 2\sum_{i<j} a_i\,a_j$$

The last sum runs over the three pairs (1, 2), (1, 3) and (2, 3). For two numbers this is the formula of lesson 1.3, $$(a_1 + a_2)^2 = a_1^2 + a_2^2 + 2a_1a_2$$.

(c) The left side: $$(1 + 2 + 3)^2 = 36$$. The right side: $$1 + 4 + 9 = 14$$, and the pairs give $$1 \cdot 2 + 1 \cdot 3 + 2 \cdot 3 = 11$$. So $$14 + 2 \cdot 11 = 36$$.

(d) $$b = (0, 0, 5)$$ gives $$3 \cdot 5 = 15$$. $$b = (5, 0, 0)$$ gives $$1 \cdot 5 = 5$$. $$b = (1, 2, 2)$$ gives $$1 + 4 + 6 = 11$$. The product of the totals is $$6 \cdot 5 = 30$$ every time. So the "rule" is wrong for all three lists. More than that: the same two totals go with three different values of $$\sum a_i b_i$$, so no rule at all can compute it from the totals. It needs to know which a meets which b.

**Check.** The count of terms in (b): 3 on the diagonal and 3 pairs counted twice make 9.

**Answer:** (a) 9 terms. (b) The sum of the squares plus twice the sum over all pairs. (c) 36 on both sides. (d) 15, 5 and 11 against 30. The sum of products cannot be found from the two totals. Lesson 5.10 shows what can be said about it all the same: a limit that it never exceeds.

</details>

## In a paper

In 1998 two doctoral students described the search engine that they had built at Stanford. The paper is S. Brin and L. Page, "The anatomy of a large-scale hypertextual Web search engine" (Computer Networks and ISDN Systems, volume 30, 1998). The number that ordered its results is defined in one paragraph:

> We assume page A has pages T1...Tn which point to it (i.e., are citations). The parameter d is a damping factor which can be set between 0 and 1. We usually set d to 0.85. There are more details about d in the next section. Also C(A) is defined as the number of links going out of page A. The PageRank of a page A is given as follows:
>
> PR(A) = (1-d) + d (PR(T1)/C(T1) + ... + PR(Tn)/C(Tn))
>
> Note that the PageRanks form a probability distribution over Web pages, so the sum of all Web pages' PageRanks will be one.

Read it with this lesson.

- **"T1...Tn"** and the dots in the formula are a sum that was written before this lesson. The index counts the pages that point to A. Its upper limit n is not one number for the whole Web: every page A has its own.
- **"C(A)"** is a function of a page: it counts the links that leave it. In the formula it stands below $$\text{PR}(T_i)$$. A page hands out its PageRank in equal parts to the pages that it points to.
- **"PR"** stands on both sides. The formula does not compute a PageRank from known numbers. It is an equation, one for every page, and all of them have to hold together: a system, as in lesson 1.7.
- **"the sum of all Web pages' PageRanks will be one"** is a claim about a sum over all pages. A claim can be checked.

{% include figure.html name="sum-pagerank" caption="A Web of three pages for the exercise. An arrow is a link." %}

<details class="check" markdown="1">
<summary>Work it: (a) Write the formula with a sum sign. (b) For the three pages of the figure, write the formula for each page with d = 0.85, and solve the three equations. (c) Add the three PageRanks. Does the last sentence of the quotation hold? (d) Add the formula over all N pages of any Web in which every page has a link going out, swap the order of the double sum, and find what the total must be. What would have to stand in place of (1 − d) for the total to be one? Then open.</summary>

(a) With i for the index:

$$\text{PR}(A) = (1 - d) + d\sum_{i=1}^{n}\frac{\text{PR}(T_i)}{C(T_i)}$$

(b) Write a, b and c for the three PageRanks. Only C points to A, and C has one link. Only A points to B, and A has two links. A and B point to C.

$$a = 0.15 + 0.85\,c \qquad\qquad b = 0.15 + 0.85 \cdot \frac{a}{2}$$

$$c = 0.15 + 0.85\left(\frac{a}{2} + b\right)$$

Substitute, as in lesson 1.7. The second equation is $$b = 0.15 + 0.425\,a$$. Put it into the third:

$$\begin{aligned} c &= 0.15 + 0.425\,a + 0.85\,(0.15 + 0.425\,a) \\[4pt] &= 0.2775 + 0.78625\,a \end{aligned}$$

Put that into the first:

$$\begin{aligned} a &= 0.15 + 0.85\,(0.2775 + 0.78625\,a) \\[4pt] &= 0.385875 + 0.6683125\,a \end{aligned}$$

$$\begin{aligned} &a = \frac{0.385875}{0.3316875} \approx 1.1634 \\[4pt] &b \approx 0.6444 \\[4pt] &c \approx 1.1922 \end{aligned}$$

A check on the first equation: $$0.15 + 0.85 \cdot 1.1922 = 1.1634$$. Page C comes first, because two pages point to it. Page A is close behind, because C has only one link and does not divide what it hands on. Page B gets only half of what A hands on.

(c) $$1.1634 + 0.6444 + 1.1922 = 3.0000$$. The total is not one. It is three, the number of pages.

(d) Write $$T \to A$$ for "T has a link to A", and S for the total of all PageRanks. Add the formula over all pages A.

$$S = \sum_{A}(1 - d) + d\sum_{A}\;\sum_{T \to A}\frac{\text{PR}(T)}{C(T)}$$

The first sum is rule 3: N pages, so $$N(1 - d)$$. The double sum has one term for every link of the Web, and the links are grouped by the page at which they arrive. Group them by the page that they leave:

$$\begin{aligned} \sum_{A}\;\sum_{T \to A}\frac{\text{PR}(T)}{C(T)} &= \sum_{T}\;\sum_{A \text{ with } T \to A}\frac{\text{PR}(T)}{C(T)} \\[4pt] &= \sum_{T} C(T) \cdot \frac{\text{PR}(T)}{C(T)} \\[4pt] &= \sum_{T}\text{PR}(T) = S \end{aligned}$$

After the swap the term does not contain the inner index A. The inner sum is therefore the number of its terms times the term, and the number of its terms is the number of links that leave T, which is C(T). It cancels. So

$$\begin{aligned} &S = N(1 - d) + d\,S \\[4pt] &\text{so}\quad S\,(1 - d) = N\,(1 - d) \end{aligned}$$

$$S = N$$

With the formula as printed, the PageRanks add up to the number of pages, for every such Web and every d below 1. For the total to be one, the first term has to be $$\tfrac{1 - d}{N}$$: then $$S = (1 - d) + d\,S$$, and $$S = 1$$. Textbooks today usually write it that way.

Does anything in the paper depend on this? The two versions differ by the factor N in every PageRank: with 0.05 in place of 0.15 the three pages get 0.388, 0.215 and 0.397. Their order is the same, and a search engine uses the order. What does not hold for the printed formula is the sentence about the probability distribution. It took one swap of a double sum to see it.

One condition was needed: every page has a link going out. A page without one hands nothing on, the cancelling of C(T) fails for it, and the total comes out below N.

</details>

## In code

Optional. Nothing later depends on it.

A sum sign is a loop that starts at 0, and a product sign is a loop that starts at 1.

```python
import math


def total(term, first, last):
    """The sum of term(k) for k from first to last. No terms: 0."""
    result = 0
    for k in range(first, last + 1):
        result += term(k)
    return result


def product(term, first, last):
    """The product of term(k) for k from first to last. No factors: 1."""
    result = 1
    for k in range(first, last + 1):
        result *= term(k)
    return result


EARNS = [2, 2, 2.5, 2.5, 3, 3]  # e_1 to e_6 of Example 3


def by_deposit():
    """Deposit i earns in the months i to 6."""
    return total(lambda i: total(lambda j: EARNS[j - 1], i, 6), 1, 6)


def by_month():
    """In month j there are j deposits in the account."""
    return total(lambda j: j * EARNS[j - 1], 1, 6)


if __name__ == "__main__":
    print(total(lambda k: 2**k, 1, 10), total(lambda k: k * k - k + 2, 1, 10))
    print(total(lambda k: (18 + 4 * k) * (30 - k), 1, 12))
    print(total(lambda k: k, 5, 4), product(lambda k: k, 5, 4))
    print(by_deposit(), by_month())
    print(product(lambda k: k, 1, 5), product(lambda k: 0.9, 1, 10000))
    print(round(total(lambda k: math.log10(0.9), 1, 10000), 2))
```

```text
2046 350
11836
0 1
56.5 56.5
120 2.5e-323
-457.57
```

The first line is Step 1 and the second is Example 1. The third line shows the empty sum and the empty product: the loops do not run at all, and what comes back is the starting value. The fourth line is Example 3 in both orders. The fifth line shows the product of problem 10 going wrong. The true value is $$2.7 \cdot 10^{-458}$$. The computer prints `2.5e-323`, which is the floor of its number format and too large by 135 powers of ten. The sum of the logarithms in the last line is right.

**Task.** The paper says that PageRank "can be calculated using a simple iterative algorithm". Write `pagerank(links, first)`: give every page the value 1, then apply the formula to all pages, again and again, a hundred times. `first` is the term in front, 0.15 as printed. Run it on the three pages of the figure, print the PageRanks and their total, and then do the same with 0.05.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
LINKS = {"A": ["B", "C"], "B": ["C"], "C": ["A"]}


def pagerank(links, first, d=0.85, rounds=100):
    """Apply the paper's formula again and again, starting from 1."""
    rank = {page: 1.0 for page in links}
    for _ in range(rounds):
        new = {}
        for page in links:
            pointing = [t for t in links if page in links[t]]
            share = total(
                lambda i: rank[pointing[i]] / len(links[pointing[i]]),
                0, len(pointing) - 1)
            new[page] = first + d * share
        rank = new
    return rank


if __name__ == "__main__":
    for first in (0.15, 0.05):
        rank = pagerank(LINKS, first)
        shown = {page: round(r, 3) for page, r in rank.items()}
        print(shown, round(total(lambda i: list(rank.values())[i], 0, 2), 3))
```

```text
{'A': 1.163, 'B': 0.644, 'C': 1.192} 3.0
{'A': 0.388, 'B': 0.215, 'C': 0.397} 1.0
```

The loop reaches the numbers that the exercise found by solving the three equations, and the totals are 3 and 1, as the swap of the double sum said they must be. `links[t]` is the list of pages that t points to, so its length is C(t).

</details>
