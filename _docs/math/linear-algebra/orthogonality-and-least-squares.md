---
title: "Orthogonality and Least Squares"
description: "Two hedgehogs on one kitchen scale, three weighings, and the numbers contradict each other. What do the animals weigh? You learn to find the best answer when no answer fits: drop a right angle. The same idea puts a line through measurements, makes slanted nets right-angled, takes a mother's heartbeat out of the recording of an unborn child, and steers a robot under the ice. And you learn when a fit with tiny errors is still wrong. In the paper two authors make the best answer worse on purpose."
level: Beginner
time: 4 h
math: true
prereqs:
  - /math/linear-algebra/dot-product-length-and-projection/
  - /math/linear-algebra/the-inverse/
  - /math/linear-algebra/subspaces-basis-dimension-and-rank/
next:
  - /math/linear-algebra/symmetric-matrices-and-quadratic-forms/
---

## The problem

In autumn somebody brings two young hedgehogs to the wildlife station where the badger of lesson 12.1 got well. The station has a simple rule: only from 530 grams on may a hedgehog go to sleep for the winter. The smaller ones are fed.

The keeper puts the two on a kitchen scale. Hedgehogs do not sit still, so the display jumps. To be safe, the keeper weighs three times:

- the small one alone: 520 grams,
- the large one alone: 810 grams,
- both together: 1,390 grams.

But 520 + 810 = 1,330. There are 60 grams that belong to nobody.

**What does the small hedgehog weigh? And may it go to sleep?**

If you believe the first weighing, it is 520 grams, and it must stay awake. If you believe the other two, it is 1,390 − 810 = 580 grams, and it may sleep. In the language of lesson 12.6 the system has no solution. *That is no reason to give up. It is the normal case.* Whoever measures more often than necessary gets contradictions, and it would be foolish to measure less because of that.

In this lesson you learn how to get the best out of too many measurements.

## Building the idea

### Step 1: The nearest result that is possible

Write a and b for the true weights. If the scale were perfect, the three weighings would show

$$a\begin{pmatrix} 1 \\ 0 \\ 1 \end{pmatrix} + b\begin{pmatrix} 0 \\ 1 \\ 1 \end{pmatrix} = \begin{pmatrix} a \\ b \\ a + b \end{pmatrix}$$

Now look at this as a picture. A list of three weighings is a point in space. The *possible* results, those with a third number that is the sum of the first two, form a plane through 0. It is spanned by the two columns. The keeper's result (520, 810, 1390) does not lie in it. It hangs a little above the plane.

{% include figure.html name="ls-plane" caption="All results without contradiction lie in a plane. The measured point hangs above it. The best guess is the point of the plane straight below." %}

The jumping of the display has pushed the point out of the plane. Nobody knows in which direction, and no weighing deserves more trust than another. (If one did, you would have to give it more weight. Problem 8 does that.) *Then the most reasonable guess is the nearest point of the plane.* You know from lesson 12.2 how to recognise it: the way there stands at a right angle to the plane.

At a right angle to a plane means: at a right angle to *both* columns. So take the errors, measured minus possible,

$$\mathbf e = \begin{pmatrix} 520 - a \\ 810 - b \\ 1390 - a - b \end{pmatrix}$$

and demand that their dot product with each column is 0:

$$\begin{aligned} (520 - a) + (1390 - a - b) &= 0 \\ (810 - b) + (1390 - a - b) &= 0 \end{aligned}$$

Sort the letters:

$$\begin{aligned} 2a + b &= 1910 \\ a + 2b &= 2200 \end{aligned}$$

*Three equations that contradict each other have become two that do not.* Twice the first minus the second gives 3a = 1620. So a = 540 and b = 830.

The small hedgehog weighs about **540 grams**. It may go to sleep.

Look at the errors: 520 − 540 = −20, then 810 − 830 = −20, and 1390 − 1370 = +20. *The 60 grams have been shared fairly among the three weighings.*

**Does 540 make sense?** There are two ways to the small hedgehog. The direct one says 520. The detour over the other two weighings says 580. The mean would be 550. But the detour uses *two* jumping displays, so it is less reliable, and it gets less weight: (2 · 520 + 580)/3 = 540. You did not have to think of that. The right angle did it for you.

**What exactly is "nearest"?** The distance in space is the root of the sum of the squared errors. So the foot of the right angle makes the *sum of the squares* as small as possible. Here it is 400 + 400 + 400 = 1200. If you simply believe the two single weighings, the errors are 0, 0 and 60, and the sum is 3600. That is why the method is called **least squares**.

### Step 2: One equation for all cases

Nothing in this needed the number three. Let A be a table with n rows, one for each measurement, and with one column for each unknown. The measured list is $$\mathbf b$$. The errors are $$\mathbf b - A\mathbf x$$. They must stand at right angles to every column of A. The dot products with all columns at once are nothing other than a multiplication by $$A^{\mathsf T}$$ (lesson 12.5):

$$A^{\mathsf T}(\mathbf b - A\mathbf x) = \mathbf 0$$

Multiply out:

> **$$A^{\mathsf T}\!A\,\mathbf x = A^{\mathsf T}\mathbf b$$**

These are the **normal equations**. "Normal" is meant as in the normal vector of lesson 12.3: at a right angle. There are as many equations as unknowns, no matter how many measurements you have. A thousand weighings of two hedgehogs still give two equations.

What stands in them? In $$A^{\mathsf T}\!A$$ are the dot products of the columns with each other, so all their lengths and angles. In $$A^{\mathsf T}\mathbf b$$ are the dot products of the columns with the measurements. For the hedgehogs:

$$A^{\mathsf T}\!A = \begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix} \qquad A^{\mathsf T}\mathbf b = \begin{pmatrix} 1910 \\ 2200 \end{pmatrix}$$

If the columns are independent, $$A^{\mathsf T}\!A$$ has an inverse (proof below). Then

$$\mathbf x = (A^{\mathsf T}\!A)^{-1}A^{\mathsf T}\,\mathbf b$$

For the hedgehogs the matrix in front of $$\mathbf b$$ is

$$\frac13\begin{pmatrix} 2 & -1 & 1 \\ -1 & 2 & 1 \end{pmatrix}$$

You have seen it before. In Problem 11 of lesson 12.7 it fell from the sky, as the best of many one-sided inverses for three microphones. Now you know where it comes from. And its first row is the sentence from above: twice the direct weighing, minus the second, plus the third, all divided by 3.

You need no inverse for a single case. Set up $$A^{\mathsf T}\!A$$ and $$A^{\mathsf T}\mathbf b$$ and solve. And there is a **test that always works**: multiply your errors by each column and add up. Every sum must be 0. If one is not, you have made a mistake. If all are, your answer is the best one, no matter how you found it.

### Step 3: A line through points

You ride an electric bicycle. The display shows how full the battery is:

| after | 0 km | 10 km | 20 km | 30 km | 40 km |
| --- | --- | --- | --- | --- | --- |
| battery | 100 % | 86 % | 75 % | 61 % | 48 % |

How far will you get? If the loss is even, then battery = c + m · t, where t counts tens of kilometres. No straight line goes through all five points. So there are five equations for two unknowns:

$$A = \begin{pmatrix} 1 & 0 \\ 1 & 1 \\ 1 & 2 \\ 1 & 3 \\ 1 & 4 \end{pmatrix} \qquad \mathbf b = \begin{pmatrix} 100 \\ 86 \\ 75 \\ 61 \\ 48 \end{pmatrix}$$

*Take care here, for there are two pictures.* On paper you see five points and a line. In the picture of Step 1 the whole ride is *one* point in a space with five directions, and all possible lines together form a plane in it. The unknowns are c and m. The kilometres are known. They stand in the table A.

The dot products: 1 · 1 gives 5. Column 1 with column 2 gives 0 + 1 + 2 + 3 + 4 = 10. Column 2 with itself gives 30. The measurements add up to 370, and 86 + 150 + 183 + 192 = 611. So

$$\begin{aligned} 5c + 10m &= 370 \\ 10c + 30m &= 611 \end{aligned}$$

Twice the first from the second: 10m = −129. So m = −12.9 and c = 74 + 25.8 = 99.8. The battery loses 1.29 per cent for each kilometre, and it will be empty after 99.8/12.9 = 7.74 tens, that is **after 77 kilometres**.

{% include figure.html name="ls-bike" caption="Five readings and the best line. The short bars are the errors, drawn ten times too long. Those above and those below cancel." %}

These are the two equations of Legendre from the paper in lesson 1.7. There they had to be believed. Now you have built them.

*The test:* the errors are 0.2, −0.9, 1.0, −0.1 and −0.2. Their sum is 0. That is the column of ones. And 0 − 0.9 + 2.0 − 0.3 − 0.8 = 0. That is the column of the kilometres. ✓

Say in words what these two sums mean. The first: *the line lies neither too high nor too low.* The second: *the errors do not lean to one side.* If the errors were mostly negative on the left and positive on the right, you should turn the line, down on the left and up on the right. (Our line falls, so it would become flatter.)

**The unknowns must stand there simply. The rest is free.** "Linear" means that the unknowns are only multiplied by known numbers and added. The columns may hold what they like: squares, sines, logarithms. A parabola c + mt + kt² has three columns, and a sound has two for each tone, a cosine and a sine. All of these are the same calculation.

### Step 4: Right angles make everything easy

Count the kilometres from the middle of the ride: −2, −1, 0, 1, 2. Now the two columns are at a right angle, because this column has the sum 0. Then $$A^{\mathsf T}\!A$$ is diagonal, with 5 and 10, and *each unknown has an equation of its own*:

$$\begin{aligned} \text{height} &= \tfrac{370}{5} = 74 \\ \text{slope} &= \tfrac{-200 - 86 + 61 + 96}{10} = -12.9 \end{aligned}$$

(The height is now the one in the middle of the ride, at 20 kilometres.) That is two lines of mental arithmetic. (And you see something for every best line: *it goes through the middle of the points*, through mean x and mean y.)

The rule is that of lesson 12.2. In a net with right angles, each address is simply a shadow:

$$x_i = \frac{\mathbf a_i\cdot\mathbf b}{\mathbf a_i\cdot\mathbf a_i}$$

And if another column at a right angle comes in, the old results stay as they are. With slanted columns, as a rule, every number changes.

**So make the columns right-angled.** You just did it. You took the column (0, 1, 2, 3, 4) and subtracted its shadow on (1, 1, 1, 1, 1), which is the mean, 2. It works in general:

- Keep the first column: $$\mathbf q_1 = \mathbf a_1$$.
- Take the second and subtract its shadow on $$\mathbf q_1$$. What is left stands at a right angle to $$\mathbf q_1$$.
- Take the third and subtract its shadows on $$\mathbf q_1$$ and on $$\mathbf q_2$$. And so on.

$$\mathbf q_2 = \mathbf a_2 - \frac{\mathbf a_2\cdot\mathbf q_1}{\mathbf q_1\cdot\mathbf q_1}\,\mathbf q_1$$

This is the **Gram–Schmidt** method. Nothing is lost, because you only subtract what is already there: the new arrows span the same as the old ones. If you also divide each by its length, you have an orthonormal basis (lesson 12.10).

{% include figure.html name="ls-gram" caption="Left: two slanted arrows. Right: the second arrow without its shadow on the first. Both pairs span the same plane, but now there is a right angle." %}

For the hedgehogs: $$\mathbf a_2\cdot\mathbf a_1 = 1$$ and $$\mathbf a_1\cdot\mathbf a_1 = 2$$, so

$$\mathbf q_2 = \begin{pmatrix} 0 \\ 1 \\ 1 \end{pmatrix} - \frac12\begin{pmatrix} 1 \\ 0 \\ 1 \end{pmatrix} = \begin{pmatrix} -\tfrac12 \\[2pt] 1 \\[2pt] \tfrac12 \end{pmatrix}$$

The shadow of the measurements on it: (−260 + 810 + 695)/1.5 = 1245/1.5 = **830**. *That is already the weight of the large hedgehog.* It is no accident:

> **The number in front of a column is the shadow of the measurements on what this column has of its own, after everything that the other columns can do has been taken away.**

Remember this sentence. It explains why numbers go wild when two columns are nearly parallel. Then a column has hardly anything of its own, you divide by a tiny number, and every small error is blown up. The paper of this lesson is about nothing else.

**For computers.** If you write down in a table R how the old columns are made of the new ones (of length 1), you get A = QR with an upper triangle R. Then $$A^{\mathsf T}\!A = R^{\mathsf T}Q^{\mathsf T}QR = R^{\mathsf T}R$$, because $$Q^{\mathsf T}Q = I$$, and $$A^{\mathsf T}\mathbf b = R^{\mathsf T}Q^{\mathsf T}\mathbf b$$. If the columns are independent, $$R^{\mathsf T}$$ has an inverse and drops out on both sides. The normal equations shrink to $$R\mathbf x = Q^{\mathsf T}\mathbf b$$, and you solve them from the bottom up. Good programs do it like this and do not form $$A^{\mathsf T}\!A$$. If two columns differ only by $$10^{-8}$$, then in $$A^{\mathsf T}\!A$$ the difference has the size $$10^{-16}$$, and there the 16 digits of the machine come to an end.

**And a debt is paid.** Power iteration (lesson 12.12) finds only the strongest eigenvector. If the eigenvectors stand at right angles, subtract the shadow on the first one after every step. Then the second strongest wins. Tables that are equal to their transpose always have such eigenvectors at right angles, and lesson 12.14 says why.

### Step 5: The shadow as a machine, and what is left for checking

Put both steps together. First $$\mathbf x = (A^{\mathsf T}\!A)^{-1}A^{\mathsf T}\mathbf b$$, then the nearest point $$A\mathbf x$$. It is one machine:

$$P = A(A^{\mathsf T}\!A)^{-1}A^{\mathsf T}$$

It takes any point and drops it onto the plane. It is called a **projection matrix**. For the hedgehogs:

$$P = \frac13\begin{pmatrix} 2 & -1 & 1 \\ -1 & 2 & 1 \\ 1 & 1 & 2 \end{pmatrix}$$

Test: the first row makes (1040 − 810 + 1390)/3 = 540 from the measurements ✓.

You recognise such a machine by two properties. $$P^2 = P$$: *whoever already lies on the floor falls no further.* And $$P^{\mathsf T} = P$$: it drops at a *right angle*, and not at a slant (Problem 3). Our formula has both. In P² one $$A^{\mathsf T}\!A$$ in the middle cancels one inverse, and if you transpose the product, the same product comes out.

Why does the transpose speak about right angles? Take any arrow $$P\mathbf c$$ on the floor and the way up from the foot, $$\mathbf b - P\mathbf b$$. With both properties their dot product is

$$\begin{aligned} (P\mathbf c)^{\mathsf T}(\mathbf b - P\mathbf b) &= \mathbf c^{\mathsf T}P(\mathbf b - P\mathbf b) \\ &= \mathbf c^{\mathsf T}(P\mathbf b - P^2\mathbf b) = 0 \end{aligned}$$

What are its eigenvalues? Arrows in the plane stay as they are: 1. Arrows at right angles to it disappear: 0. So the trace, the sum of the eigenvalues, counts the dimension of the plane. Here it is 2/3 + 2/3 + 2/3 = 2 ✓.

**That is a count of information.** Three weighings came in. Two were used up for the two unknowns. One is left over for checking. In general n − r measurements are left over, where r is the number of independent columns.

This lets you find out *how good your measurements are*, although you do not know the truth. The errors do not show the full noise, since a part of it was swallowed by the fit. On average only n − r of n shares are left (proof below). So divide the sum of the squares by n − r, and not by n:

$$s = \sqrt{\frac{\text{sum of squared errors}}{n - r}}$$

For the scale: $$\sqrt{1200/1}$$, about 35 grams. For the battery: $$\sqrt{1.90/3}$$ = 0.8 per cent. One spare measurement is of course a very poor judge. Three are better, and thirty are good.

*And if nothing is left over?* With as many independent columns as measurements all errors are 0. Then the fit looks perfect, and you know nothing at all about its quality. **An error of 0 is not a compliment. It is a missing test.**

### Step 6: What "best" does not mean

The method finds the best answer *within the columns that you gave it*, and "best" is measured in *squares*. Both can deceive you.

**One bad number.** Someone writes 16 instead of 61 for the battery at 30 km. The best line becomes 99.8 − 17.4t, and the battery seems to last for only 57 kilometres. A square makes a large error huge: one of 45 counts as much as 2,025 errors of 1. So the line does everything to please the one wrong point. If you minimise the sum of the *sizes* of the errors instead, you get 100 − 13t, and the slip hardly matters. *How to notice:* look at the errors. They are 0.2, 3.6, 10, −31.6 and 17.8. One of them sticks out. Then do not simply cross it out. Look in the notes first.

{% include figure.html name="ls-slip" caption="Two digits swapped at 30 km. The solid line has the least squares. The dashed line has the least sum of sizes and stays with the four good points." %}

**The wrong columns.** Go back to the hedgehogs. Suppose the scale always shows c grams too much or too little, even when nobody moves. Then the three weighings are a + c, b + c and a + b + c. That is a third column, (1, 1, 1). Now there are three equations for three unknowns: the third minus the first gives b = 870, then c = −60 and a = 580. *This also explains everything, and without any error.* The scale would then show 60 grams too little each time.

Which story is right? The three numbers cannot say it. No calculation can. But you can put one more thing on paper: what does the empty scale show? *Such a weighing costs ten seconds and is worth more than all of this lesson.*

**More columns always fit better.** Each new column gives the method one more way to make the errors smaller. Even a column with random numbers does it. So a smaller error is no proof of a better idea (Problem 10).

**Outside is another country.** The line for the battery was tested between 0 and 40 kilometres. That it still holds at 77 is a hope. Example 3 shows how expensive such a hope can be.

Now find the best line by hand. Watch the squares, and watch the two sums.

{% include viz.html type="function-plot" family="fitline" caption="Five points and your line. Each square has an error as its side. Make their total area as small as you can. Then look at the two sums: at the best line both are 0. At last pull the point on the right down and see how far the best line follows it." %}

## Where the formula comes from

**Why the foot is nearest.** Let $$\mathbf p = A\mathbf x$$ be the point at which the error $$\mathbf b - \mathbf p$$ stands at right angles to all columns, and let $$\mathbf q$$ be any other mixture of the columns. The way from $$\mathbf q$$ to $$\mathbf b$$ goes first to $$\mathbf p$$ and then up:

$$\mathbf b - \mathbf q = (\mathbf p - \mathbf q) + (\mathbf b - \mathbf p)$$

The first part is a mixture of the columns, so it stands at a right angle to the second. By the theorem of Pythagoras

$$\lvert\mathbf b - \mathbf q\rvert^2 = \lvert\mathbf p - \mathbf q\rvert^2 + \lvert\mathbf b - \mathbf p\rvert^2$$

The last term is fixed. The first is 0 only for $$\mathbf q = \mathbf p$$. So every other point is farther away. *These are the same three lines as in lesson 12.2, and they hold for a line, for a plane and for any span.* In Stage 13 you will find the same equations once more with calculus.

**Is there always a foot?** Yes. Make the columns right-angled with Gram–Schmidt. (If a column has nothing of its own, it becomes $$\mathbf 0$$, and you leave it out.) Then the sum of the shadows on $$\mathbf q_1, \mathbf q_2, \dots$$ is such a point: take the dot product of $$\mathbf b$$ minus this sum with $$\mathbf q_1$$. Only one shadow does not vanish, and it takes away exactly $$\mathbf b\cdot\mathbf q_1$$. So the normal equations have a solution for *every* $$\mathbf b$$, even when $$A\mathbf x = \mathbf b$$ has none.

**When is there only one $$\mathbf x$$?** There is always only one nearest *point*. But there may be several mixtures that lead to it. Claim: $$A^{\mathsf T}\!A$$ is invertible exactly when the columns of A are independent. Suppose $$A^{\mathsf T}\!A\mathbf x = \mathbf 0$$. Take the dot product with $$\mathbf x$$:

$$\mathbf x^{\mathsf T}A^{\mathsf T}\!A\,\mathbf x = (A\mathbf x)\cdot(A\mathbf x) = \lvert A\mathbf x\rvert^2 = 0$$

A length of 0 means $$A\mathbf x = \mathbf 0$$. So $$A^{\mathsf T}\!A$$ and A send exactly the same arrows to $$\mathbf 0$$. If the columns are independent, that is only $$\mathbf x = \mathbf 0$$, and a square matrix with this property is invertible (lesson 12.9). If they are dependent, there is an $$\mathbf x \ne \mathbf 0$$ with $$A\mathbf x = \mathbf 0$$, and then $$A^{\mathsf T}\!A$$ has no inverse either.

**Why a number belongs to what a column has of its own.** Let $$\mathbf q$$ be the last column minus its foot in the span of the others. Write the nearest point as a mixture of all columns, with the number x in front of the last one. Take the dot product with $$\mathbf q$$. All other columns vanish. The last column gives $$\mathbf q\cdot\mathbf q$$, since its foot also stands at a right angle to $$\mathbf q$$. The error $$\mathbf b - \mathbf p$$ is at right angles to all columns, so also to $$\mathbf q$$. What remains is $$\mathbf q\cdot\mathbf b = x\,(\mathbf q\cdot\mathbf q)$$. And any column can be put last.

**Why n − r.** Suppose the noise in the n measurements is independent, has the mean 0 and the average square σ². Measure it along any direction $$\mathbf u$$ of length 1. Independent errors add in squares (lesson 9.9: the mixed products cancel on average), so the average square of this shadow is $$(u_1^2 + \dots + u_n^2)\,\sigma^2 = \sigma^2$$. *Noise is equally strong in every direction.* Now lay an orthonormal net into the space, with r arrows in the span of the columns and n − r at right angles to it. What falls along the r arrows is taken by the fit for a real change. What falls along the n − r others stays as an error. So the sum of the squared errors is on average (n − r) σ².

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Draw a floor, a point above it, and the straight way down. Write beside it: "the error stands at a right angle to every column". In symbols this is Aᵀ(b − Ax) = 0, and everything else follows by multiplying out. If you ever doubt whether it is AᵀA or AAᵀ, count: the result must have as many rows as there are unknowns.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The badger gets an almost perfect meal

Back to the badger of lesson 12.1. It must eat 48 grams of protein, 20 grams of fat and 50 grams of carbohydrates a day. One scoop from the first sack holds (10, 4, 2) grams, one from the second (4, 2, 14). The third sack brings nothing new. The reachable meals form a plane, and (48, 20, 50) does not lie in it. The keeper asked whether "almost" is good enough.

**Asked.** Which mixture comes nearest to the plan? How far is it away? And is "nearest" really what the badger needs?

**Plan.** Set up the normal equations. Solve. Look at the errors and test them.

**Work.** The dot products of the columns: 100 + 16 + 4 = 120, then 40 + 8 + 28 = 76, then 16 + 4 + 196 = 216. With the plan: 480 + 80 + 100 = 660 and 192 + 40 + 700 = 932. So

$$\begin{aligned} 120x + 76y &= 660 \\ 76x + 216y &= 932 \end{aligned}$$

The determinant is 25,920 − 5,776 = 20,144. By Cramer's rule (lesson 12.8)

$$\begin{aligned} x &= \frac{660\cdot216 - 76\cdot932}{20144} = \frac{71728}{20144} = 3.561 \\[4pt] y &= \frac{120\cdot932 - 76\cdot660}{20144} = \frac{61680}{20144} = 3.062 \end{aligned}$$

That makes 47.86 grams of protein, 20.37 of fat and 49.99 of carbohydrates. The errors, plan minus meal, are 0.145, −0.367 and 0.011 grams.

*Test:* first column: 1.45 − 1.468 + 0.022 = 0.004. Second column: 0.58 − 0.734 + 0.154 = 0. Both are 0 up to rounding ✓.

*How far away?* The root of 0.0210 + 0.1347 + 0.0001 is 0.395 grams. There is a quicker way. The normal vector of the plane is (13, −33, 1) (cross product, divided by 4). The plan has the shadow (624 − 660 + 50)/√1259 = 14/35.48 = 0.395 on it ✓. *When only one direction is left over, the error is the shadow on this direction, and you need no normal equations at all.*

**Close.** The keeper can mix 3½ scoops from the first sack and 3 from the second and forget about the rest. No scoop is as accurate as our calculation.

*But is "nearest" the right question?* We have added squared grams of protein to squared grams of fat, as if they were the same thing. Suppose somebody writes the fat in *milligrams*. Then the second row is multiplied by 1,000, and an error in the fat counts a million times as much. Now the method does everything for the fat: it hits the 20 grams almost exactly and pays with the protein, which falls to 46.93. *The badger loses a gram of protein because someone chose another unit.*

So before you add squares, make the rows comparable. One honest way is to divide each row by its target. Then all errors are shares: x = 3.523, y = 3.065, and the errors are at most 1.1 per cent each. Another way is to divide each row by the accuracy of its measurement (Problem 8). *There is no way that suits everything. But choosing none is also a choice, and usually an accidental one.*

### Example 2: Your move. A nurse whose nights are days

A nurse has worked nights for three weeks and sleeps in the daytime, badly. Does the inner clock go along with it by now? The temperature of the body shows it. It rises and falls once in 24 hours by a few tenths of a degree. In people who sleep at night it is highest in the late afternoon and lowest in the early morning. On a free day the nurse measures every four hours:

| time | 0 h | 4 h | 8 h | 12 h | 16 h | 20 h |
| --- | --- | --- | --- | --- | --- | --- |
| °C | 36.6 | 36.2 | 36.4 | 36.9 | 37.3 | 37.4 |

Use the model T = m + a cos θ + b sin θ. Here θ goes once around in 24 hours, so 4 hours are 60°.

- (a) Write the three columns of A. Show that they stand at right angles to each other. What are their squared lengths?
- (b) Find m, a and b without solving a system of equations.
- (c) How strong is the rise and fall, and at what time is the temperature highest? Has the inner clock moved?
- (d) Calculate the errors and test them against the columns.
- (e) On another day the nurse falls asleep and misses the reading at 20 h. The five others are the same. Which of your short cuts no longer work? Set up the normal equations.
- (f) The solution of (e) is m = 36.756, a = −0.161, b = −0.529, and its five errors are at most 0.022. The six errors of (d) are up to 0.13. Is the fit in (e) better?

<details class="check" markdown="1">
<summary>Part (a): the columns</summary>

| θ | ones | cos θ | sin θ |
| --- | --- | --- | --- |
| 0° | 1 | 1 | 0 |
| 60° | 1 | 0.5 | 0.866 |
| 120° | 1 | −0.5 | 0.866 |
| 180° | 1 | −1 | 0 |
| 240° | 1 | −0.5 | −0.866 |
| 300° | 1 | 0.5 | −0.866 |

The cosines add up to 0, and so do the sines. Those are the dot products with the column of ones. Cosine with sine: 0 + 0.433 − 0.433 + 0 + 0.433 − 0.433 = 0. So all three are at right angles.

Squared lengths: 6 for the ones. For the cosines 1 + ¼ + ¼ + 1 + ¼ + ¼ = 3. For the sines 4 · ¾ = 3.

*This is no luck.* Six arrows evenly spread around a circle add up to 0 (lesson 7.6). Measure at even distances over a full turn, and waves are right-angled by themselves. Stage 17 rests on that.

</details>

<details class="check" markdown="1">
<summary>Part (b): three shadows</summary>

m = (36.6 + 36.2 + 36.4 + 36.9 + 37.3 + 37.4)/6 = 220.8/6 = 36.8.

a = (36.6 + 18.1 − 18.2 − 36.9 − 18.65 + 18.7)/3 = −0.35/3 = −0.117.

b = 0.866 · (36.2 + 36.4 − 37.3 − 37.4)/3 = 0.866 · (−2.1)/3 = −0.606.

</details>

<details class="check" markdown="1">
<summary>Part (c): the inner clock</summary>

As in lesson 6.11, a and b are the two sides of an arrow. Its length is $$\sqrt{0.117^2 + 0.606^2} = 0.617$$. So the temperature goes up and down by 0.62 degrees around 36.8.

Both are negative, so the arrow points into the third quarter. The angle is 180° + arctan(0.606/0.117) = 180° + 79.1° = 259.1°. In hours that is 259.1/15 = 17.3, so about a quarter past five in the afternoon. The lowest point is twelve hours earlier, at a quarter past five in the morning.

*The clock has not moved at all.* The body still lives by day. When the nurse wants to sleep at noon, the temperature is rising. That explains the bad sleep. (One day with six readings is not much. A second day would tell how far you can trust this.)

{% include figure.html name="ls-clock" caption="Six readings and the best wave of 24 hours. The top is at a quarter past five in the afternoon, as in somebody who sleeps at night." %}

</details>

<details class="check" markdown="1">
<summary>Part (d): the errors</summary>

The model gives 36.68, 36.22, 36.33, 36.92, 37.38 and 37.27. The errors are −0.083, −0.017, 0.067, −0.017, −0.083 and 0.133.

With the ones: the sum is 0 ✓. With the cosines: −0.083 − 0.0085 − 0.0335 + 0.017 + 0.0415 + 0.0665 = 0 ✓. With the sines: 0.866 · (−0.017 + 0.067 + 0.083 − 0.133) = 0 ✓.

</details>

<details class="check" markdown="1">
<summary>Part (e): one reading is missing</summary>

*None of the short cuts is left.* The circle has a gap. The five cosines now add up to −0.5, and the five sines to 0.866. The mean of the five readings is no longer m, because the warm evening is missing.

$$A^{\mathsf T}\!A = \begin{pmatrix} 5 & -0.5 & 0.866 \\ -0.5 & 2.75 & 0.433 \\ 0.866 & 0.433 & 2.25 \end{pmatrix}$$

(Cosine squared: 3 − ¼. Sine squared: 3 − ¾. Cosine with sine: 0 minus the missing −0.433.) The right side is (183.4, −19.05, 30.57).

It is still possible, only more work. *A plan of measurement with right angles is a gift, and a single gap takes it away.* If you may choose when to measure, choose right angles.

</details>

<details class="check" markdown="1">
<summary>Part (f): a better fit?</summary>

No. Five readings, three unknowns: only two are left for checking, in place of three. With few spare readings the errors are small by themselves.

You can test it, because you know what the sixth reading would have been. The model of (e) says for 20 h: 36.756 − 0.081 + 0.458 = 37.13. Measured were 37.4. *So it misses a reading that it has not seen by 0.27 degrees, twelve times its largest error on those that it has seen.* Whoever wants to know how good a model is must ask it something it has not been told.

The hour of the peak, by the way, moves only from 17.3 to 16.9. The answer to the nurse's question stays the same.

</details>

### Example 3: Off the usual path. A hay dryer and 97 per cent

A farmer dries hay with a large fan. The fan can turn at different speeds, and the farmer has written down how much power it takes. The speed is counted in hundreds of turns a minute, the power in watts:

| speed | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- |
| power | 45 | 71 | 106 | 158 | 224 |

The hay is wet, and rain is coming. Can the fan run at full speed, 1,200 turns? The solar panels on the roof deliver 600 watts.

**The wrong turn.** A line through the points. The mean speed is 6, the mean power 604/5 = 120.8. Counted from the middle, the slope is (−90 − 71 + 158 + 448)/10 = 44.5. So

$$\text{power} = 120.8 + 44.5\,(n - 6)$$

The quality looks splendid. Around their mean the powers have the sum of squares 20,479. Around the line only 676 is left. *The line explains 97 per cent of the variation.* At n = 12 it says 120.8 + 267 = 388 watts. Far below 600. The farmer turns the knob up, and after a few seconds everything stops. The fan wanted 710 watts.

**What went wrong.** The calculation is correct. The *columns* are wrong. A fan at double speed moves twice as much air, and it gives each portion of it twice the speed, so four times the energy (½mv²). Together that is *eight* times the power. The curve bends, and a line cannot bend. Between 4 and 8 the difference is small. At 12 it is everything.

*And 97 per cent?* This number compares the line with the poorest of all models, "the power is always the same". Whatever rises will be explained quite well by any rising line. The number says that the power depends on the speed. It does not say that it does so along a line.

**How to notice.** Look at the errors, in order:

| n | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- |
| error (W) | 13.2 | −5.3 | −14.8 | −7.3 | 14.2 |

*Plus, minus, minus, minus, plus.* That is a bowl. Accidental errors seldom have a shape. **If you can see a pattern in the errors, ask which column is missing.** This takes ten seconds and catches more mistakes than any percentage. (It is an alarm and not a proof. With only five points, chance alone draws a bowl or a hill about one time in seven. So look for a reason as well, or measure more points.)

A second alarm: at n = 0 the line gives −146 watts. A fan that stands still would supply electricity.

**The right way.** Ask first what the thing does, and then choose the columns. The electronics take a fixed amount, and the air takes a share that grows with n³. So the columns are 1 and u, where u = n³/100 is 0.64, 1.25, 2.16, 3.43 and 5.12. The sums: Σu = 12.6, Σu² = 44.617, the powers 604, and Σu · power = 2035.33.

$$\begin{aligned} 5p + 12.6q &= 604 \\ 12.6p + 44.617q &= 2035.33 \end{aligned}$$

The determinant is 223.085 − 158.76 = 64.325. So q = (10176.65 − 7610.4)/64.325 = 39.90 and p = (604 − 12.6 · 39.895)/5 = 20.3.

The errors are now −0.8, 0.9, −0.4, 0.9 and −0.5 watts. They are as small as the last digit of the meter, and there is no pattern. At n = 12, u is 17.28, and the power is 20.3 + 39.9 · 17.28 = **710 watts**. With 600 watts the fan reaches u = 580/39.9 = 14.5, so n = 11.3. *At 1,100 turns the hay gets dry.*

{% include figure.html name="ls-fan" caption="Five measurements. The line and the curve both seem to fit between 4 and 8. At 12 they are 320 watts apart, and the panels give only 600." %}

*And if you do not know the reason?* You might try a parabola. It fits very well: 89.4 − 38.6n + 6.93n², with errors of at most 1.6 watts. At n = 12 it says 623 watts. That is better than the line and still 87 watts too little. *Small errors inside say little about the outside.* Only the reason with the air carries you there, and even it only as long as nothing new happens. So a careful farmer turns the knob up slowly and reads the meter at 900 and at 1,000 turns.

## What people get wrong

**Taking the shadows on slanted columns as the answer.** For the hedgehogs the shadows on the two columns are 1910/2 = 955 and 2200/2 = 1100 grams. That is nonsense, because each column also collects what belongs to the other. *How to notice:* look at $$A^{\mathsf T}\!A$$. Only if everything beside the diagonal is 0 may you take each shadow alone.

**Throwing measurements away until the system is square.** Two weighings, two unknowns, no contradiction, and the keeper is content. But the contradiction was the only thing that could show how good the scale is. *How to notice:* all errors are exactly 0.

**Trusting the percentage.** "97 per cent explained" stood beside a line that was wrong by 320 watts. *How to notice:* you have a number for the quality and have not yet looked at a drawing of the errors.

**Reading one number by itself when columns are nearly parallel.** You explain the price of flats by the floor area and by the number of rooms. Both grow together. Then the area may get far too large a number and the rooms a *negative* one, and next year it is the other way round. The predictions may be good all the same. *How to notice:* one measurement more or less makes the numbers jump, while the predictions hardly move. The paper below shows what you can do.

**Adding things that cannot be added.** Grams and milligrams, metres and degrees in one sum of squares. The row with the largest numbers wins. *How to notice:* change a unit in your head. If the best answer changes, you must decide about weights.

**Believing that the errors contain all the errors.** Weigh one hedgehog ten times on a scale that always shows 60 grams too little. The ten errors are tiny, and the answer is 60 grams wrong. If all your measurements share a mistake that looks like one of the columns, it disappears into the answer without a trace. *How to notice:* you do not notice it in the errors. Measure something whose value you know.

**Crossing out points because they disturb.** Whoever deletes everything that does not fit the line will prove any line. *How to notice:* ask whether you would have looked for a mistake in this point if it had fitted well. Delete only with a reason that has nothing to do with the line, and write down that you did.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** The columns (1, 1, 1) and (1, 0, −1) span a plane. The point is **b** = (7, 1, −2).

- (a) Find the nearest point of the plane without solving a system. Why is that possible here?
- (b) Test your result.
- (c) How far is **b** from the plane? Find it a second time with the direction (1, −2, 1).

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The dot product of the two columns is 1 + 0 − 1 = 0. *They stand at right angles, so each number is a shadow.* First column: (7 + 1 − 2)/3 = 2. Second column: (7 + 2)/2 = 4.5. The nearest point is 2 · (1, 1, 1) + 4.5 · (1, 0, −1) = (6.5, 2, −2.5).

(b) The errors are (0.5, −1, 0.5). With the first column: 0.5 − 1 + 0.5 = 0 ✓. With the second: 0.5 + 0 − 0.5 = 0 ✓.

(c) The length of the error is $$\sqrt{0.25 + 1 + 0.25} = \sqrt{1.5} = 1.22$$. The direction (1, −2, 1) stands at right angles to both columns. The shadow of **b** on it is (7 − 2 − 2)/6 = 0.5 times (1, −2, 1), that is (0.5, −1, 0.5). *This is the error itself.* What the plane cannot reach lies along the one direction that is left.

**Check.** The nearest point and the error add up to (7, 1, −2) ✓.

**Answer:** (a) (6.5, 2, −2.5). (c) 1.22.

</details>

**2.** Four measurements at t = 0, 1, 2, 3 give 1, 2, 2, 5. You want to try a line and then a parabola.

- (a) Make the columns (1, 1, 1, 1), (0, 1, 2, 3) and (0, 1, 4, 9) right-angled. Multiply by a suitable number wherever you get fractions.
- (b) Find the best line and the best parabola from three shadows.
- (c) Give the errors of both. By how much has the sum of squares fallen, and could you have known it beforehand?
- (d) Read the errors of the parabola from both ends. They are the same numbers with opposite signs. Why must they be so, whatever the four measurements are?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\mathbf q_1$$ = (1, 1, 1, 1). The mean of (0, 1, 2, 3) is 1.5, so (−1.5, −0.5, 0.5, 1.5), and doubled $$\mathbf q_2$$ = (−3, −1, 1, 3).

The third: its mean is 3.5, which leaves (−3.5, −2.5, 0.5, 5.5). The shadow on $$\mathbf q_2$$ is (10.5 + 2.5 + 0.5 + 16.5)/20 = 1.5. Subtract 1.5 · (−3, −1, 1, 3): $$\mathbf q_3$$ = (1, −1, −1, 1).

(b) The three shadows of (1, 2, 2, 5): 10/4 = 2.5, then (−3 − 2 + 2 + 15)/20 = 0.6, then (1 − 2 − 2 + 5)/4 = 0.5.

*Line:* 2.5 · $$\mathbf q_1$$ + 0.6 · $$\mathbf q_2$$ = (0.7, 1.9, 3.1, 4.3). *Parabola:* add 0.5 · $$\mathbf q_3$$ and get (1.2, 1.4, 2.6, 4.8). The first two numbers did not have to be calculated again.

(c) Line: (0.3, 0.1, −1.1, 0.7), with the sum of squares 0.09 + 0.01 + 1.21 + 0.49 = 1.8. Parabola: (−0.2, 0.6, −0.6, 0.2), with 0.8. It has fallen by 1. *Known beforehand:* the new part is 0.5 · $$\mathbf q_3$$, and its squared length is 0.25 · 4 = 1. By Pythagoras exactly this disappears from the error.

(d) Four measurements, three columns: only one direction is left over. It stands at right angles to all three columns and is (−1, 3, −3, 1). So the error *must* be a multiple of it, here 0.2 times. *With one spare measurement the errors have only one possible shape, and it tells you nothing about a pattern.*

**Check.** (−1, 3, −3, 1) with (0, 1, 4, 9): 3 − 12 + 9 = 0 ✓.

**Answer:** (a) (1, 1, 1, 1), (−3, −1, 1, 3), (1, −1, −1, 1). (b) At the four times: line 0.7, 1.9, 3.1, 4.3, parabola 1.2, 1.4, 2.6, 4.8. (c) From 1.8 to 0.8, by the squared length of the new part.

</details>

**3.** Six machines. Which of them drop every point at a right angle onto a line, onto a plane, or onto something else? What do the others do?

- (a) Rows (0.2, 0.4) and (0.4, 0.8)
- (b) Rows (1, 1) and (0, 0)
- (c) Rows (0, 1) and (1, 0)
- (d) Rows (2, −1, −1)/3, (−1, 2, −1)/3 and (−1, −1, 2)/3
- (e) The matrix I
- (f) I − P, if P is such a machine

<details class="check" markdown="1">
<summary>Solution</summary>

Test both: does the square equal the matrix, and is it equal to its transpose?

(a) *Yes, onto a line.* The first entry of the square is 0.04 + 0.16 = 0.2 ✓, and the others fit too. The trace is 1, so it is a line. The columns are multiples of (1, 2). That is the line.

(b) *No.* The square is the matrix itself: whoever lies on the floor stays there. But it is not equal to its transpose. The point (0, 1) goes to (1, 0), and the way there, (1, −1), is not at a right angle to the floor (1, 0). *It is a shadow in slanting light.*

(c) *No.* It is symmetric, but its square is I. It exchanges the two numbers, so it is a mirror. A mirror goes to the floor and just as far down on the other side.

(d) *Yes, onto a plane.* The trace is 3 · 2/3 = 2. Every row has the sum 0, so (1, 1, 1) becomes **0**. The machine subtracts the mean from a list of three. It drops onto the plane of all lists with the sum 0.

(e) *Yes,* onto the whole space. Everything already lies on the floor.

(f) *Yes.* (I − P)² = I − 2P + P² = I − 2P + P = I − P ✓, and the transpose is right too. It gives the errors. It drops onto everything that stands at a right angle to the floor of P.

**Check.** (d) First row times first column: (4 + 1 + 1)/9 = 2/3 ✓.

**Answer:** Right-angled shadows: (a) onto the line through (1, 2), (d) onto the plane x + y + z = 0, (e) onto everything, (f) onto what is left over. (b) is a slanted shadow, (c) a mirror.

</details>

**4.** In Example 2 of lesson 12.6 four one-way streets ran around a market. One day the counters said: 200 cars in at A, 140 out at B, 150 in at C, 230 out at D. So 20 cars had left that never came, and the system had no solution. Now find the best one. The columns of A are (1, −1, 0, 0), (0, 1, −1, 0), (0, 0, 1, −1), (−1, 0, 0, 1), and **b** = (200, −140, 150, −230).

- (a) What do all four columns have in common? Which direction can they never reach?
- (b) Find the nearest possible counts from this alone.
- (c) What do the normal equations look like here? How many solutions do they have, and what does that mean for the streets?
- (d) Each counter is corrected by the same number of cars. When would that be unwise?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Each column has the sum 0: a car that leaves one corner arrives at another. So each stands at right angles to (1, 1, 1, 1). This one direction can never be reached.

(b) Take away the shadow on it. The sum of **b** is −20, so the shadow is −20/4 = −5 times (1, 1, 1, 1). The nearest possible list is **b** plus 5: (205, −135, 155, −225). In words: 205 in, 135 out, 155 in, 225 out. Together 360 in and 360 out ✓.

(c) Each column has two entries, so its squared length is 2. Two streets that meet at a corner have the dot product −1, two opposite ones 0:

$$\begin{aligned} 2x_1 - x_2 - x_4 &= 340 \\ -x_1 + 2x_2 - x_3 &= -290 \\ -x_2 + 2x_3 - x_4 &= 380 \\ -x_1 - x_3 + 2x_4 &= -430 \end{aligned}$$

If you add up all four, 0 = 0 is left, so one of them is superfluous. The rank is 3 and not 4, and $$A^{\mathsf T}\!A$$ has no inverse. The equations have infinitely many solutions, all with the *same* counts at the corners. They differ by the number of cars that drive in circles: (205 + s, 70 + s, 225 + s, s). *What the counters cannot see, no method can calculate.*

(d) If the counters are not equally good, or if one of them is broken. The method spreads every contradiction evenly, also when one single device is to blame. It cannot find the guilty one, because there is only one spare equation. Then the only thing that helps is to look at the devices.

**Check.** (c) At B: 70 − 205 = −135 ✓. At C: 225 − 70 = 155 ✓. At D: 0 − 225 = −225 ✓.

**Answer:** (b) 205 in, 135 out, 155 in, 225 out. (c) Infinitely many solutions, differing by cars that go in circles.

</details>

**5.** True or false? Give a reason or a counterexample.

- (a) In a least squares fit the errors always add up to 0.
- (b) If A has independent columns and as many rows as columns, all errors are 0.
- (c) An additional column can never make the sum of squares larger.
- (d) If you write the kilometres in metres, the predictions of the best line stay the same.
- (e) If all errors are at right angles to all columns, the fit is the best one, even if somebody has guessed it.
- (f) If $$A^{\mathsf T}\!A$$ is invertible, A is invertible.
- (g) Twice as many measurements, all of the same kind, make the errors half as large.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *False.* It is true if (1, …, 1) is one of the columns or can be mixed from them. Fit the points (1, 1) and (2, 3) with y = wx: w = 7/5, and the errors are −0.4 and 0.2.

(b) *True.* Then A is invertible, and $$A\mathbf x = \mathbf b$$ has an exact solution. It says nothing about the quality.

(c) *True.* You may always put the number 0 in front of the new column. Then you have the old fit. The best one is at least as good.

(d) *True.* The column is multiplied by 1,000, the slope divided by 1,000. The span is the same, so the nearest point is the same.

(e) *True.* The three lines with Pythagoras need only the right angles. They do not ask where the numbers come from.

(f) *False.* A does not even have to be square. With the hedgehogs $$A^{\mathsf T}\!A$$ is invertible and A is 3 × 2.

(g) *False.* The single errors stay as large as the noise is. What becomes more accurate is the *answer*, and not to one half but to one over the root of 2, if the measurements are independent. (With a mean you see it directly: independent errors add in squares.)

**Check.** (a) The best w: (1 · 1 + 2 · 3)/(1 + 4) = 7/5 ✓, and −0.4 · 1 + 0.2 · 2 = 0 ✓. The errors are at right angles to the column, but their sum is −0.2.

**Answer:** True: (b), (c), (d), (e). False: (a), (f), (g).

</details>

### In the wild

**6.** *A small heart beside a large one.* A doctor wants to see the heartbeat of an unborn child. An electrode on the mother's belly picks it up, but the mother's heart is much stronger there. A second electrode sits on her chest and hears only her. Eight moments, in small units:

| moment | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| chest | 0 | 6 | −6 | 0 | 0 | 6 | −6 | 0 |
| belly | 1 | 3 | −3 | 1 | 0 | 3 | −2 | 0 |

- (a) How often does the mother's heart beat, and can you see the child in the belly row?
- (b) Subtract from the belly row the shadow on the chest row. At which moments does the child's heart beat?
- (c) In truth the belly row is the child (1, 0, 0, 1, 0, 0, 1, 0) plus *half* of the chest row. Your number was not quite ½. Why not? What helps?
- (d) By mistake the second electrode is placed too low, so that it also picks up 0.4 times the child. What does the method do now?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The mother's beats are at 2 and 6, one every four moments. In the belly row they are the largest numbers. The small 1 at the moments 1 and 4 may be the child or a disturbance. A third beat is there too, but it hides: at moment 7 there is −2, where −3 stood at moment 3. *A beat that falls together with one of the mother's cannot be seen directly.*

(b) Belly with chest: 18 + 18 + 18 + 12 = 66. Chest with itself: 4 · 36 = 144. The number is 66/144 = 0.458. Subtract 0.458 times the chest row, that is 2.75 from each 6:

(1, 0.25, −0.25, 1, 0, 0.25, 0.75, 0)

The child's heart beats at 1, 4 and 7, one beat every three moments, so faster than the mother's.

{% include figure.html name="ls-heart" caption="Above the belly, in the middle the chest, below the belly without the shadow of the chest. The small beats at 1, 4 and 7 come out." %}

(c) The number would be exactly ½ if the child's row stood at a right angle to the mother's. But at moment 7 the small beat falls on the −6 of the mother. The dot product is −6, and −6/144 = −0.042 is just the difference. *The method thinks that everything that looks like the mother is the mother.* What helps is a longer recording. The child's next beat, at moment 10, falls on a +6, and after 12 moments the dot product is 0 and the number exactly ½. Since the two hearts beat at different rates, they meet in every position, and the pluses and minuses cancel.

(d) The chest row is now (0.4, 6, −6, 0.4, 0, 6, −5.6, 0). Belly with it: 0.4 + 18 + 18 + 0.4 + 18 + 11.2 = 66. With itself: 139.68. The number is 0.4725. What is left: (0.81, 0.16, −0.16, 0.81, 0, 0.16, 0.65, 0). *Of every beat of the child 0.4725 · 0.4 = 0.19 has been subtracted together with the mother, about a fifth.* The method removes everything that the second electrode knows. So it must know only what you want to get rid of. If you listen to the noise at a place where the signal also arrives, you delete the signal.

**Check.** (b) The rest with the chest row: 1.5 + 1.5 + 1.5 − 4.5 = 0 ✓.

**Answer:** (b) At 1, 4 and 7. (c) The two rows are not at right angles over such a short time. (d) It takes about a fifth of the child away.

</details>

**7.** *Three students and a bat.* A bat carries a transmitter. Three students stand in the dark with antennas, and each gives the line on which the signal comes in. In a map with units of 100 metres the lines are

$$x = 4 \qquad y = 3 \qquad 0.6x + 0.8y = 5.3$$

The three lines do not meet in one point. They form a small triangle.

- (a) Find the point with the smallest sum of squares. Why can you calculate with these equations as they stand, and what would be different with 6x + 8y = 53?
- (b) How far is this point from each line? What do you notice when you compare with the numbers 0.6, 0.8 and 1?
- (c) The first student says: "The bat is somewhere in the triangle." Suppose each line is shifted a little to one side or the other, both equally likely, and the three independently. How likely is it that the bat really is in the triangle?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Rows (1, 0), (0, 1), (0.6, 0.8), right side (4, 3, 5.3). The normal equations:

$$\begin{aligned} 1.36x + 0.48y &= 7.18 \\ 0.48x + 1.64y &= 7.24 \end{aligned}$$

The determinant is 2.2304 − 0.2304 = 2. So x = (11.7752 − 3.4752)/2 = 4.15 and y = (9.8464 − 3.4464)/2 = 3.2.

Each row has the length 1. That is why the error in each equation is the *distance* from the line (lesson 12.3). With 6x + 8y = 53 the third error would be ten times the distance, and the third student would count a hundred times as much as the others.

(b) The errors: 4 − 4.15 = −0.15, then 3 − 3.2 = −0.2, then 5.3 − 2.49 − 2.56 = 0.25. So 15, 20 and 25 metres. That is ¼ of 0.6, 0.8 and 1. *It has to be so:* one spare measurement leaves one direction. At right angles to both columns stands (0.6, 0.8, −1), and the error is its multiple by −0.25.

(c) Only **one in four**. Take any point and its three errors. The sum 0.6 · (first) + 0.8 · (second) − (third) is −0.5 for every point of the map. Inside the triangle the three parts of this sum have the same sign. At the best point they are −0.09, −0.16 and −0.25. If you cross a side, one part changes its sign.

Now take the true place of the bat. Its three errors are the shifts of the three lines. Each has a plus or a minus, as with three coins. There are 8 combinations, and in only 2 of them all three parts have the same sign. So the chance is 2/8. *In three nights out of four the bat is outside the triangle.* The triangle shows how much the lines contradict each other. It does not enclose the truth.

{% include figure.html name="ls-bat" caption="Three lines and the best point. It lies in the triangle. The bat itself does so in only one case out of four." %}

**Check.** (a) 1.36 · 4.15 + 0.48 · 3.2 = 5.644 + 1.536 = 7.18 ✓.

**Answer:** (a) (4.15, 3.2). (b) 15, 20 and 25 metres, in the ratio 0.6 : 0.8 : 1. (c) One quarter.

</details>

**8.** *Under the ice.* A diving robot has no satellite signal under the ice. From the turns of its propellers it calculates that the wall in front is 53 metres away, with a typical error of 1.5 metres. Its sonar says 50 metres, with a typical error of 0.5 metres.

- (a) Divide each equation by its typical error, so that both rows count fairly. Find the best distance.
- (b) How large is the typical error of the result? Independent errors add in squares.
- (c) Show that the result can be written as "old value plus K times the surprise", and find K. What happens to K if the sonar is very good, and if it is very bad?
- (d) A second sonar, with an error of 1 metre, says 51. Combine all three at once. Then combine it with the result of (a) and (b) only. What do you notice?
- (e) In water near freezing point sound travels at about 1,440 metres a second. Both sonars are set to 1,500. What does your calculation make of it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The equations are x/1.5 = 53/1.5 and x/0.5 = 50/0.5. There is one column, (1/1.5, 1/0.5). The normal equation:

$$\Big(\frac1{2.25} + \frac1{0.25}\Big)x = \frac{53}{2.25} + \frac{50}{0.25}$$

4.444x = 223.56, so x = 50.3 metres. The weights are 1 over the *square* of the error, so 0.444 to 4, that is 10 per cent and 90 per cent.

(b) The result is 0.1 · 53 + 0.9 · 50. Its squared error is 0.01 · 2.25 + 0.81 · 0.25 = 0.225, so the error is 0.47 metres. *Better than the better one of the two.* Even a poor instrument helps, if you give it its proper weight. (And 0.225 = 1/4.444. The weights simply add up.)

(c) 50.3 = 53 + 0.9 · (50 − 53), so K = 0.9. In general K = 2.25/(2.25 + 0.25), the old squared error divided by the sum of both. With a very good sonar K goes to 1, and the robot believes the sonar. With a very bad one K goes to 0, and it stays with its old opinion. *This is the heart of the Kalman filter, with which almost every aircraft, telephone and spacecraft finds its position.*

(d) All at once: (0.444 · 53 + 4 · 50 + 1 · 51)/5.444 = 274.56/5.444 = 50.43. Step by step: (4.444 · 50.3 + 51)/5.444 = 50.43. The same. *The old measurements may be forgotten.* The result and its error hold all that matters. So a small computer can keep going for hours.

(e) Both sonars say 4 per cent too much, so about 2 metres. Your formula knows nothing of that. It assumes that the errors are independent and reports ±0.43 metres, although it is wrong by about 2. *The more such readings you combine, the surer the robot becomes of the wrong place.* Averages remove errors that differ. They do not remove an error that all share.

**Check.** (b) Without weights the mean 51.5 has the squared error (2.25 + 0.25)/4 = 0.625, so 0.79 metres. That would be worse than the sonar alone.

**Answer:** (a) 50.3 m. (b) 0.47 m. (c) K = 0.9. (d) 50.43 m both ways. (e) It is about 2 m too far and does not notice.

</details>

**9.** *Did the mirror help?* A town counts the accidents at five difficult corners:

| corner | A | B | C | D | E |
| --- | --- | --- | --- | --- | --- |
| first year | 4 | 5 | 6 | 7 | 8 |
| second year | 4 | 7 | 6 | 5 | 8 |

Nothing was changed at these corners.

- (a) Find the best line that predicts the second year from the first.
- (b) What does it predict for a corner with 8 accidents? And for one with 4?
- (c) Now find the best line that calculates the *first* year from the second. Is it the same line?
- (d) In another street a corner had 11 accidents. The town put up a mirror, and in the next year there were 9. The mayor speaks of a success. What do you say?
- (e) How could the town find out whether mirrors help?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Both means are 6. Counted from there: x = (−2, −1, 0, 1, 2) and y = (−2, 1, 0, −1, 2). The slope is (4 − 1 + 0 − 1 + 4)/10 = 0.6. So: second year = 6 + 0.6 · (first year − 6).

(b) For 8: 7.2. For 4: 4.8. *The worst corners are expected to get better and the best ones to get worse, though nobody has done anything.*

The number of accidents is partly the corner and partly luck. Whoever stands at the top has usually had bad luck as well. The corner stays, the luck does not come back.

(c) Now y is the column: the slope is again 6/10 = 0.6, so first year = 6 + 0.6 · (second year − 6). In the same picture that is a line with the slope 1/0.6 = 1.67. *Not the same line.* The first makes the errors in the second year small, the second those in the first year. "Best" always means: best for predicting *this*. And it also works backwards: a corner that was bad in the second year was on average less bad before. Time has nothing to do with it.

{% include figure.html name="ls-corner" caption="Five corners and two best lines. The flat one predicts the second year from the first, the steep one the first year from the second." %}

(d) Without a mirror you would have expected 6 + 0.6 · 5 = 9. Exactly that has happened. *There is no sign that the mirror did anything.* (There is also no sign that it did not. One corner is not enough, and 11 lies outside the measured range.)

(e) List all bad corners and draw lots: half of them get a mirror. Then compare the two groups. Both have the same tendency back to the middle, so the difference is the mirror.

This happens wherever something is done just when it is at its worst: with medicines, with tutoring, with a new coach. Francis Galton described it in 1886 for the heights of parents and children and called it "regression towards mediocrity". The name "regression" has stuck to the fitting of lines ever since.

**Check.** (a) The errors are −0.8, 1.6, 0, −1.6 and 0.8, with the sum 0 ✓ and with x: 1.6 − 1.6 − 1.6 + 1.6 = 0 ✓.

**Answer:** (a) 6 + 0.6(x − 6). (b) 7.2 and 4.8. (c) Slope 0.6 the other way round, a different line. (d) 9 was to be expected anyway. (e) With a group without mirrors, chosen by lot.

</details>

**10.** *The app without errors.* The makers of an app for electric bicycles have a new formula for the battery of Step 3. It has five columns, up to t⁴, with t in tens of kilometres:

$$100 - 20t + \tfrac{109}{12}t^2 - \tfrac72t^3 + \tfrac5{12}t^4$$

They write: "Our formula has *no* errors. The old line was wrong by up to one per cent."

- (a) Test the formula at t = 1 and t = 2.
- (b) What does it say after 50 and after 60 kilometres?
- (c) Why is it no merit that it hits all five points?
- (d) A fair test: hide the last reading, fit with the other four, and predict it. Do this for a line, and for the curve of the third degree that goes through all four points. (For the curve use differences: the third differences of such a curve are constant.)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) t = 1: 100 − 20 + 9.083 − 3.5 + 0.417 = 86 ✓. t = 2: 100 − 40 + 36.333 − 28 + 6.667 = 75 ✓.

(b) t = 5: 100 − 100 + 227.083 − 437.5 + 260.417 = 50 per cent. That is *more* than after 40 kilometres. t = 6: 100 − 120 + 327 − 756 + 540 = 91 per cent. The battery charges itself while you ride.

(c) Five independent columns and five readings: such a formula hits *any* five numbers, even invented ones. Nothing is left over for checking. It has learned the jumping of the display by heart.

(d) *Line:* t = 0, 1, 2, 3 with 100, 86, 75, 61. The mean is 80.5, and the slope is (−150 − 43 + 37.5 + 91.5)/5 = −12.8. For t = 4: 80.5 − 12.8 · 2.5 = 48.5. Measured: 48. Wrong by half a per cent.

*Curve:* the differences of 100, 86, 75, 61 are −14, −11, −14. The second ones are 3, −3. The third is −6. Continue with −6: the second becomes −9, the first −23, the value 61 − 23 = 38. Wrong by ten per cent.

*The curve without errors predicts twenty times worse than the line with errors.* A model must be judged by numbers that it has not seen. In machine learning this is called **overfitting**, and hiding data is the first rule of the trade.

{% include figure.html name="ls-app" caption="The line and the formula with five columns. Between 0 and 40 kilometres the formula hits every point. After that it charges the battery." %}

**Check.** (d) For a curve of the third degree the fourth difference is 0, with the numbers 1, 4, 6, 4, 1 and changing signs: 38 − 4 · 61 + 6 · 75 − 4 · 86 + 100 = 0 ✓.

**Answer:** (b) 50 and 91 per cent. (c) It would hit any five numbers. (d) The line predicts 48.5, the curve 38, measured were 48.

</details>

### Stretch

**11.** *Right angles between functions.* For functions between −1 and 1, take as dot product the integral of the product:

$$\langle f, g\rangle = \int_{-1}^{1} f(x)\,g(x)\,dx$$

It behaves like the dot product of lists in all rules that we have used. So everything from this lesson holds.

- (a) Show that 1 and x stand at right angles, but 1 and x² do not.
- (b) Make x² right-angled to both.
- (c) Find the parabola that is nearest to the function $$\lvert x\rvert$$ in this sense.
- (d) Where is it worst, and by how much? Why could a Taylor polynomial around 0 not do this at all?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\int_{-1}^1 x\,dx = 0$$ ✓. But $$\int_{-1}^1 x^2\,dx = \tfrac23$$.

(b) The shadow on 1 is $$\tfrac23$$ divided by $$\langle 1, 1\rangle = 2$$, that is ⅓. The shadow on x is 0, because x³ is odd. So take **x² − ⅓**.

(c) Three shadows. *On 1:* $$\int_{-1}^1\lvert x\rvert\,dx = 1$$, divided by 2: ½. *On x:* 0, because $$x\lvert x\rvert$$ is odd. *On x² − ⅓:*

$$\begin{aligned} 2\int_0^1 x\big(x^2 - \tfrac13\big)\,dx &= 2\big(\tfrac14 - \tfrac16\big) = \tfrac16 \\[4pt] \int_{-1}^1\big(x^2 - \tfrac13\big)^2dx &= 2\big(\tfrac15 - \tfrac29 + \tfrac19\big) = \tfrac8{45} \end{aligned}$$

The quotient is 45/48 = 15/16. The parabola is

$$\tfrac12 + \tfrac{15}{16}\big(x^2 - \tfrac13\big) = \tfrac3{16} + \tfrac{15}{16}x^2$$

(d) At 0 it says 3/16 = 0.19 in place of 0. At the ends it says 18/16 in place of 1, so 0.125 too much. In between it lies below, by at most 0.08 at x = 8/15. So it is worst at 0.

A Taylor polynomial needs the derivatives at one point, and at 0 this function has none. *Taylor looks at one point through a microscope. Least squares looks at the whole stretch from afar.* With sines and cosines in place of powers this becomes Stage 17.

{% include figure.html name="ls-abs" caption="The corner and the parabola that is nearest to it over the whole stretch." %}

**Check.** The error must be at a right angle to 1: the mean of the parabola is 3/16 + 15/48 = 9/48 + 15/48 = ½, the same as that of the corner ✓.

**Answer:** (b) x² − ⅓. (c) 3/16 + (15/16)x². (d) At 0, by 3/16.

</details>

**12.** *Which point pulls hardest?* Let $$h_i$$ be the i-th number on the diagonal of $$P = A(A^{\mathsf T}\!A)^{-1}A^{\mathsf T}$$.

- (a) Show: if you change the i-th measurement by 1, the line at this place moves by $$h_i$$.
- (b) For the ride of Step 3, use right-angled columns and show that $$h_i = \tfrac15 + \tfrac{(t_i - 2)^2}{10}$$. Which point pulls hardest? What is the sum of all $$h_i$$?
- (c) Leave out point i and fit again. Show that the new line misses it by $$\tfrac{e_i}{1 - h_i}$$, where $$e_i$$ is the old error. *Hint:* replace the measurement by what the new line says there. What does the best line do then?
- (d) Calculate these five numbers for the battery. Compare with Problem 10. In Example 2, all $$h_i$$ are ½. Compare with part (f) there.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The points of the line are $$P\mathbf b$$. If only $$b_i$$ grows by 1, the i-th column of P is added. Its i-th number is $$h_i$$.

(b) Let $$\mathbf q_1$$ and $$\mathbf q_2$$ be the right-angled columns with the squared lengths 5 and 10. The shadow on the first is $$\tfrac15\mathbf q_1\mathbf q_1^{\mathsf T}\mathbf b$$, that on the second $$\tfrac1{10}\mathbf q_2\mathbf q_2^{\mathsf T}\mathbf b$$. So P is the sum of the two tables $$\tfrac15\mathbf q_1\mathbf q_1^{\mathsf T}$$ and $$\tfrac1{10}\mathbf q_2\mathbf q_2^{\mathsf T}$$. On the diagonal stand the squares of the entries, divided by 5 and by 10.

That gives 0.6, 0.3, 0.2, 0.3, 0.6. *The points at the ends pull hardest,* as on a long lever. If the last reading is wrong by 1, the line there goes along by 0.6 and hides most of the mistake. The sum is 2: the trace of P, the number of columns.

(c) We need $$h_i < 1$$. (If $$h_i = 1$$, the line goes exactly through point i whatever is measured there, and without this point it is not fixed at all.) Let z be what the new line (without point i) says at place i. Now put z in as the i-th measurement and fit all n points. The new line has the error 0 there, and with the others it was already the best. So it is still the best. From the old measurement to z the i-th entry has changed by $$z - b_i$$. By (a) the line at place i has therefore moved from $$b_i - e_i$$ by $$h_i(z - b_i)$$, and it has arrived at z:

$$b_i - e_i + h_i(z - b_i) = z$$

Sort: $$-e_i = (1 - h_i)(z - b_i)$$, so $$b_i - z = \tfrac{e_i}{1 - h_i}$$. *You can test a model at all n points without fitting it even once more.*

(d) 0.2/0.4 = 0.5, −0.9/0.7 = −1.29, 1.0/0.8 = 1.25, −0.1/0.7 = −0.14 and −0.2/0.4 = −0.5. The last one is what you found in Problem 10 with much more work ✓. In Example 2: 0.133/(1 − ½) = 0.27 ✓. That was the miss for the reading at 20 h.

**Check.** (b) For the hedgehogs the diagonal is 2/3, 2/3, 2/3, with the sum 2 ✓.

**Answer:** (b) 0.6, 0.3, 0.2, 0.3, 0.6, with the sum 2. (d) 0.5, −1.29, 1.25, −0.14, −0.5.

</details>

**13.** *Too few equations.* Now it is the other way round: more unknowns than equations, so infinitely many solutions. A rescue boat has four electric jets in a row at the stern, all pushing forward, at −2, −1, 1 and 2 metres from the middle. The boat needs a total thrust of 40 and, to turn, a moment (thrust times distance) of 20. The heat in the motors grows with the square of the thrust, so the sum of the squares should be as small as possible.

- (a) Write down the two equations. What is the sum of squares if only the two outer jets work?
- (b) Let **x** be a solution that stands at right angles to all solutions of $$A\mathbf x = \mathbf 0$$. Show that it is the shortest of all solutions.
- (c) Explain why such an **x** is a mixture of the *rows* of A, so $$\mathbf x = A^{\mathsf T}\mathbf y$$, and find it.
- (d) The jet at +2 breaks down. What should the others do now? What do you notice?
- (e) When is this calculation useless for the boat?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Thrust: $$x_1 + x_2 + x_3 + x_4 = 40$$. Moment: $$-2x_1 - x_2 + x_3 + 2x_4 = 20$$. With the outer two only: 15 and 25, and the sum of squares is 225 + 625 = 850.

(b) Every other solution is **x** + **n** with $$A\mathbf n = \mathbf 0$$ (lesson 12.6). Since **n** stands at a right angle to **x**, Pythagoras says $$\lvert\mathbf x + \mathbf n\rvert^2 = \lvert\mathbf x\rvert^2 + \lvert\mathbf n\rvert^2$$. That is at least $$\lvert\mathbf x\rvert^2$$.

(c) $$A\mathbf n = \mathbf 0$$ says that **n** stands at right angles to every row. So every mixture of rows stands at right angles to every **n**. If you find a solution among these mixtures, it is the **x** of (b). There is no other one: the difference of two such solutions would be an **n** that stands at a right angle to itself, and that is only **0**. So look for it there. Put $$\mathbf x = A^{\mathsf T}\mathbf y$$ into the equations: $$AA^{\mathsf T}\mathbf y = \mathbf b$$. Here the two rows are at right angles, with the squared lengths 4 and 10:

$$4y_1 = 40 \qquad 10y_2 = 20$$

So **x** = 10 · (1, 1, 1, 1) + 2 · (−2, −1, 1, 2) = **(6, 8, 12, 14)**. The sum of squares is 36 + 64 + 144 + 196 = 440, about half of 850. *Everybody helps, and those with the longer lever help a little more.*

(d) The rows are (1, 1, 1) and (−2, −1, 1). Now they are no longer at right angles: $$AA^{\mathsf T}$$ has the rows (3, −2) and (−2, 6). From 3u − 2v = 40 and −2u + 6v = 20 follow u = 20 and v = 10. So **x** = 20 · (1, 1, 1) + 10 · (−2, −1, 1) = **(0, 10, 30)**. The jet at −2 is told to stop, and that at +1 must do three quarters of the work. The sum of squares is 1,000. *One jet less, and the motors get 2.3 times as hot.*

(e) If a number comes out negative, or larger than the jet can do. Least squares knows no limits. With a moment of 34 the broken boat would need −4 from the jet at −2. That jet cannot push backwards. Then you must fix it at 0 and calculate again with the others, or use another method.

**Check.** (c) 6 + 8 + 12 + 14 = 40 ✓ and −12 − 8 + 12 + 28 = 20 ✓. (d) 0 + 10 + 30 = 40 ✓ and −10 + 30 = 20 ✓.

**Answer:** (a) 850. (c) (6, 8, 12, 14), sum of squares 440. (d) (0, 10, 30), sum of squares 1,000. (e) As soon as a jet would have to pull or to do more than it can.

</details>

## In a paper

Arthur E. Hoerl and Robert W. Kennard, "Ridge Regression: Biased Estimation for Nonorthogonal Problems", *Technometrics*, volume 12, 1970.

The authors worked with chemical plants. There one measures many things at once, temperature, pressure, flow, and asks how each of them changes the product. But in a plant all of this rises and falls together. The columns are nearly parallel, and least squares gives numbers that make no sense. Their abstract begins:

> In multiple regression it is shown that parameter estimates based on minimum residual sum of squares have a high probability of being unsatisfactory, if not incorrect, if the prediction vectors are not orthogonal.

You can translate every word. "Parameter estimates based on minimum residual sum of squares" is your **x** from the normal equations. The "prediction vectors" are the columns. In the paper the table is called X, the measurements Y, the unknown truth β. The best answer is $$\hat\beta$$, and the raised T is a stroke:

$$\hat\beta = (X'X)^{-1}X'Y$$

All columns are brought to the length 1. So X′X holds the cosines between them.

**How far from the truth?** Suppose Y = Xβ + noise, where each entry of the noise is independent with the average square σ². The authors ask for the average squared distance between $$\hat\beta$$ and β and find

$$\frac{\sigma^2}{\lambda_1} + \frac{\sigma^2}{\lambda_2} + \dots$$

Here the λ are the eigenvalues of X′X. For two columns with the cosine 0.98 they are 1.98 and 0.02. So the sum is (0.505 + 50) σ². With right-angled columns it would be 2σ².

You can check this with the sentence from Step 4. What does one column have of its own? A part of the length $$\sqrt{1 - 0.98^2} = 0.199$$. The noise is divided by it, so its square by 0.0396. That is 25.25 for each column, and 50.5 for both ✓.

**The proposal.** Add a small number k to each entry on the diagonal:

$$\hat\beta^* = (X'X + kI)^{-1}X'Y$$

They call it **ridge regression**. It is not the best fit any more. The errors become *larger*. That is meant by "biased" in the title.

**Rebuild it.** Where does this formula come from? You need only one trick. Hang more rows below your table, one for each unknown: $$\sqrt k\cdot\beta_1 = 0$$, then $$\sqrt k\cdot\beta_2 = 0$$. *These are invented measurements. They all say: "this number is 0".* Now do ordinary least squares. The sum of squares is

$$\lvert Y - X\beta\rvert^2 + k\,\lvert\beta\rvert^2$$

and in the normal equations each new row adds just k to one place of the diagonal. The right side stays as it is. That is the formula. So k says how strongly you believe, before any measurement, that the numbers are small.

**Count along.** This small example is ours, not the paper's. Two columns with the cosine 0.98, and X′Y = (0.97, 0.91). Both columns go along with Y nearly equally well. Split into the eigenvectors:

$$\begin{pmatrix} 0.97 \\ 0.91 \end{pmatrix} = 0.94\begin{pmatrix} 1 \\ 1 \end{pmatrix} + 0.03\begin{pmatrix} 1 \\ -1 \end{pmatrix}$$

The inverse divides the first part by 1.98 and the second by 0.02. That gives 0.475 and 1.5, so

$$\hat\beta = (1.97,\ -1.03)$$

*The second number is negative, although the second column goes along with Y.* The tiny part 0.03 has become the largest thing in the answer. With k = 0.1 you divide by 2.08 and by 0.12: 0.452 and 0.25, so $$\hat\beta^* = (0.70, 0.20)$$. The large eigenvalue hardly notices k. The small one is tamed.

{% include figure.html name="ls-ridge" caption="The two numbers against k, called the ridge trace in the paper. At k = 0 they stand far apart and change quickly. Then they calm down. At last both sink slowly towards 0." %}

**Work it.** (a) One measurement was slightly different, and X′Y is (0.97, 0.93). What happens to $$\hat\beta$$, and what to $$\hat\beta^*$$ with k = 0.1? (b) Show that along an eigenvector with the eigenvalue λ the average squared distance from the truth is

$$\frac{\lambda\sigma^2 + k^2\alpha^2}{(\lambda + k)^2}$$

where α is the part of the true β along this eigenvector (of length 1). (c) Let σ = 0.1. The truth is β = (0.5, 0.5). Calculate the average squared distance for k = 0 and for k = 0.1. (d) The same for the truth (1, −0.5). (e) The paper proves that there is always a k > 0 that is better than k = 0, and that every k below σ²/α² (with the largest α) is good enough. How large may k be in (d)? What do you need to know for that?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Now the parts are 0.95 and 0.02. Least squares: 0.480 ± 1, so (1.48, −0.52). Ridge: 0.457 ± 0.167, so (0.62, 0.29). *A change of 0.02 moves $$\hat\beta$$ by 0.5 and $$\hat\beta^*$$ by less than 0.1.*

(b) Let **v** be the eigenvector. The part of X′Y along **v** is **v** · X′Xβ + **v** · X′(noise). The first is λα. The second is the dot product of X**v** with the noise. The squared length of X**v** is **v** · X′X**v** = λ, so this part has the average square λσ². Now divide by λ + k. The distance from α is

$$\frac{\lambda\alpha + \text{noise}}{\lambda + k} - \alpha = \frac{\text{noise} - k\alpha}{\lambda + k}$$

The noise has the mean 0, so the squares add. That is the formula. *The first part is the trembling, and k makes it smaller. The second is the mistake that you make on purpose, and k makes it larger.*

(c) Along (1, 1) the truth has α² = 0.5, along (1, −1) it has 0. For k = 0: 0.01/1.98 + 0.01/0.02 = 0.505. For k = 0.1: (0.0198 + 0.005)/4.326 + 0.0002/0.0144 = 0.0057 + 0.0139 = 0.0196. *Twenty-six times smaller.*

(d) α² = 0.125 along (1, 1), and 1.5²/2 = 1.125 along (1, −1). For k = 0 it stays at 0.505. For k = 0.1: (0.0198 + 0.00125)/4.326 + (0.0002 + 0.01125)/0.0144 = 0.0049 + 0.7951 = 0.800. *Now ridge makes it worse.*

(e) k < 0.01/1.125 = 0.0089. In (c) k may go up to 0.02 with certainty, and in fact 0.1 is excellent. To know the limit you need σ and α. *But α is a part of the truth that you are looking for.*

</details>

**What came out.** The theorem says that something better than "the best" always exists. This is no contradiction. $$\hat\beta$$ is best at hitting the *measurements*. The *truth* is another target, and near it a little stubbornness helps. Today the same k sits in nearly every learning machine, under the name "weight decay".

**Read closely.** On the question of how to find k, the paper says two things. On page 63:

> it would appear to be impossible to choose a value of k ≠ 0 and thus achieve a smaller mean square error without being able to assign an upper bound to β′β

And on page 64, about the lack of an automatic rule:

> However, this is no drawback to its use because with any given set of data it is not difficult to select a $$\hat\beta^*$$ that is better than $$\hat\beta$$.

The first sentence is what you have calculated in (d) and (e): without knowing something about the size of β there is no safe k. The second is a hope from experience. The authors look at the curves and take the k at which they have calmed down. In our example the curves do that near 0.1, whether the truth is (0.5, 0.5) or (1, −0.5). *The drawing cannot tell you in which of the two cases you are.*

There is also a slip. On page 59 the authors say that $$\hat\beta^*$$ makes this function as small as possible:

$$(Y - XB)'(Y - XB) + \tfrac1k\,(B'B - R^2)$$

Compare with your extra rows. The number in front of B′B is what lands on the diagonal. So with 1/k you would get $$X'X + \tfrac1kI$$. It must be k. *A quick test shows it without any algebra:* for k = 0 plain least squares should come out. But 1/k becomes infinitely large there, and that would press all numbers down to 0. (Higher up on the same page, 1/k stands in another function, in front of the *other* term. There it is right.)

**Four things for a reader.** First, ask how long the columns are and what the cosines between them are. If one is above 0.95, do not read the single numbers. Second, if a paper reports numbers with a k, a λ or a "weight decay", ask how it was chosen, and whether the test data had a say in it. Third, "better" needs a target: nearer to the measurements, to the truth, or to the next measurement? Fourth, if you change the unit of a column, plain least squares predicts the same as before. With k that is no longer so. That is why the columns must first be brought to the same length.

## In code

Optional. Nothing later depends on it.

The function `fit` solves the normal equations by the staircase, with an optional k. Then the program tests the two cases of the paper with 20,000 noisy trials each.

```python
import random


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def fit(columns, b, k=0.0):
    """Solve (A^T A + k I) x = A^T b by the staircase."""
    n = len(columns)
    m = [[dot(p, q) for q in columns] + [dot(p, b)] for p in columns]
    for i in range(n):
        m[i][i] += k
    for i in range(n):
        for r in range(i + 1, n):
            f = m[r][i] / m[i][i]
            m[r] = [x - f * y for x, y in zip(m[r], m[i])]
    x = [0.0] * n
    for i in reversed(range(n)):
        rest = m[i][n] - sum(m[i][j] * x[j] for j in range(i + 1, n))
        x[i] = rest / m[i][i]
    return x


def mix(columns, x):
    return [dot(x, row) for row in zip(*columns)]


def miss(true, k, tries=20000):
    """Average squared distance between the fit and the truth."""
    rng, total = random.Random(5), 0.0
    for _ in range(tries):
        b = [v + rng.gauss(0, 0.1) for v in mix(A, true)]
        total += sum((p - q) ** 2 for p, q in zip(fit(A, b, k), true))
    return total / tries


a1 = [0.5, -0.5, 0.5, -0.5]
new = [0.5, 0.5, -0.5, -0.5]
A = [a1, [0.98 * p + 0.199 * q for p, q in zip(a1, new)]]

if __name__ == "__main__":
    pair = [[1, 0, 1], [0, 1, 1]]
    print("hedgehogs", [round(v, 6) for v in fit(pair, [520, 810, 1390])])
    way = [[1] * 5, [0, 10, 20, 30, 40]]
    c, m = fit(way, [100, 86, 75, 61, 48])
    print(f"battery   {c:.1f} {m:.2f}   empty at {-c / m:.1f} km")
    print("    k   truth (0.5, 0.5)   truth (1, -0.5)")
    for k in (0, 0.005, 0.02, 0.1, 0.5):
        p, q = miss((0.5, 0.5), k), miss((1, -0.5), k)
        print(f"{k:5.3f} {p:12.3f} {q:18.3f}")
```

It prints:

```text
hedgehogs [540.0, 830.0]
battery   99.8 -1.29   empty at 77.4 km
    k   truth (0.5, 0.5)   truth (1, -0.5)
0.000        0.501              0.501
0.005        0.323              0.366
0.020        0.129              0.408
0.100        0.019              0.799
0.500        0.024              1.049
```

For k = 0.1 you calculated 0.0196 and 0.800. The trials come very near. In the left column a larger k is better for a long time. In the right column a small k helps too, 0.005 more than 0.02. (With the formula of (b) the gain ends a little above k = 0.03. The limit 0.0089 of (e) is the one that is *certain*, not the last one that helps.) At 0.1 it already does harm.

**Your turn.** Can the data choose k themselves? Take 20 measurements with two nearly parallel columns. For each k in a list, leave out one row at a time, predict it from the others, and add up the squares. Take the k with the smallest sum. Repeat this 2,000 times for both truths. Does the chosen k beat k = 0?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def outside(A, b, k):
    """Sum of squares when each row is predicted from the others."""
    total = 0.0
    for i in range(len(b)):
        part = [c[:i] + c[i + 1:] for c in A]
        x = fit(part, b[:i] + b[i + 1:], k)
        total += (b[i] - sum(v * c[i] for v, c in zip(x, A))) ** 2
    return total


def distance(x, true):
    return sum((p - q) ** 2 for p, q in zip(x, true))


rng = random.Random(8)
common = [rng.gauss(0, 1) for _ in range(20)]
raw = [[c + rng.gauss(0, 0.15) for c in common] for _ in range(2)]
long = [[v / dot(c, c) ** 0.5 for v in c] for c in raw]
print(f"cosine of the two columns: {dot(*long):.3f}")
ks = [0, 0.005, 0.02, 0.1, 0.5]
for true in ((0.5, 0.5), (1, -0.5)):
    plain, own, count = 0.0, 0.0, dict.fromkeys(ks, 0)
    for _ in range(2000):
        b = [v + rng.gauss(0, 0.1) for v in mix(long, true)]
        k = min(ks, key=lambda k: outside(long, b, k))
        count[k] += 1
        plain += distance(fit(long, b), true) / 2000
        own += distance(fit(long, b, k), true) / 2000
    print(f"truth {true}: k = 0 {plain:.3f}, chosen k {own:.3f}")
    print("   how often each k was chosen:", *count.values())
```

```text
cosine of the two columns: 0.981
truth (0.5, 0.5): k = 0 0.523, chosen k 0.210
   how often each k was chosen: 38 223 589 1150 0
truth (1, -0.5): k = 0 0.533, chosen k 0.636
   how often each k was chosen: 273 633 331 642 121
```

For the truth (0.5, 0.5) the chosen k makes the squared distance less than half as large. For (1, −0.5) it makes it *larger*. So the sentence "it is not difficult to select a $$\hat\beta^*$$ that is better" is true for many cases, but not for every one. Leaving out rows looks for good *predictions*, and for these it hardly matters how the effect is divided between two parallel columns. Whoever wants the numbers themselves needs better measurements: some in which one column rises and the other does not.

</details>
