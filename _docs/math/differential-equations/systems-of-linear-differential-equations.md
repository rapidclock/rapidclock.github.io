---
title: "Systems of Linear Differential Equations"
description: "One injection puts a patient to sleep, and seven minutes later they wake up, with four fifths of the drug still in the body. Two stores that feed each other make one law with a matrix. You look for mixtures that keep their proportions, because each of them fades by itself, and you build every other start out of them. Then you find out why the third injection lasts more than five times as long as the first, when a hospital should milk its technetium cow, and how a hundred extra orders in a shop become three hundred in the factory although every eigenvalue says that things calm down. The paper asks how a computer should work out e to the power of a matrix, and finds that nineteen ways are all a little dubious."
level: Beginner
time: 5 h
math: true
prereqs:
  - /math/differential-equations/second-order-linear-equations/
  - /math/linear-algebra/diagonalisation-and-matrix-powers/
  - /math/series-and-approximation/the-series-everyone-uses/
next:
  - /math/differential-equations/the-phase-plane-and-stability/
---

## The problem

A patient gets an injection of a sleeping drug before a short operation. Half a minute later they are asleep. After seven minutes they open their eyes.

"Then the body breaks the drug down very quickly," says a student. So they measure it. When the patient wakes, **four fifths of the drug are still in the body.**

The doctor gives a second dose of the same size. This time the patient sleeps for 15 minutes. After the third dose they sleep for 39.

Where was the drug when the patient woke up? And why does the same dose last longer and longer? Whoever gives the third injection "by the clock of the first" makes a dangerous mistake. In the early years of these drugs it was made.

{% include figure.html name="sy-doses" caption="The drug in blood and brain, in per cent of one dose. Each time it falls below the dashed line the patient wakes and gets the next dose." %}

## Building the idea

### Step 1: Two stores, one law

The drug is in two places. The first store is the blood, together with the brain, for the blood reaches the brain at once. Call the amount there x, in per cent of a dose. The patient sleeps while x is above 30. The second store is the muscles, with the amount y. They take up the drug slowly, but there is a lot of muscle.

In each minute

- 16 per cent of x go from the blood into the muscles,
- 5 per cent of y come back from the muscles,
- 5 per cent of x are broken down in the liver.

(The numbers are rounded, so that we can calculate. Real drugs need at least one more store, the fat. This is a model to think with, and not a table for doses.)

Now write down what each store gains and loses:

$$\begin{aligned} x' &= -0.21\,x + 0.05\,y \\[4pt] y' &= \phantom{-}0.16\,x - 0.05\,y \end{aligned}$$

This is a **system of differential equations**, two of the first order. Neither can be solved alone. To know x one must know y, and to know y one must know x. *They hold hands.*

A matrix says it in one line. With **x** for the pair (x, y),

$$\mathbf x' = A\,\mathbf x \qquad A = \begin{pmatrix} -0.21 & 0.05 \\ 0.16 & -0.05 \end{pmatrix}$$

Read it by columns: the first column says what becomes of the drug *in the blood*. It loses 0.21, and 0.16 of that turns up in the muscles. The rest, 0.05, has left the body. The second column adds up to 0. What leaves the muscles arrives in the blood.

For one store the law x′ = ax has the solution $$e^{at}$$. *What is the solution when a is a matrix?*

### Step 2: A mixture that keeps its proportions

Try it. Put 50 into the blood and 50 into the muscles. Then x′ = −10.5 + 2.5 = −8, and y′ = 8 − 2.5 = 5.5. The blood loses, the muscles gain. After a minute the mixture looks different, and the law has to be asked again.

Now try 20 in the blood and 80 in the muscles:

$$\begin{aligned} x' &= -4.2 + 4 = -0.2 \\[4pt] y' &= \phantom{-}3.2 - 4 = -0.8 \end{aligned}$$

Look at this. The blood loses 0.2 of 20, and the muscles lose 0.8 of 80. *Both lose exactly 1 per cent.* So after a minute the mixture is still 1 to 4, only a little less of it. And then the same holds again, and again. The whole thing fades like one single store:

$$\begin{pmatrix} x \\ y \end{pmatrix} = \begin{pmatrix} 20 \\ 80 \end{pmatrix} e^{-0.01t}$$

For this mixture the matrix does nothing but multiply by −0.01. You know such arrows from lesson 12.11. They are the **eigenvectors** of A, and the number is the eigenvalue. So

> If A**v** = λ**v**, then $$\mathbf x = \mathbf v\,e^{\lambda t}$$ solves **x**′ = A**x**.

*Check.* The derivative is $$\lambda\mathbf v\,e^{\lambda t}$$, and A times the solution is $$A\mathbf v\,e^{\lambda t}$$, which is the same. This is the trial of lesson 15.3 again: "try $$e^{st}$$". There it asked for a number s. Here it asks for a number *and a direction*.

Is there a second one? The trace of A is −0.26, and the determinant is 0.0105 − 0.008 = 0.0025. So λ² + 0.26λ + 0.0025 = 0, and this is (λ + 0.01)(λ + 0.25). The other eigenvalue is −0.25. Its eigenvector has −0.21x + 0.05y = −0.25x, so 0.05y = −0.04x:

$$\begin{aligned} \lambda &= -0.25: \quad \begin{pmatrix} 5 \\ -4 \end{pmatrix} \\[6pt] \lambda &= -0.01: \quad \begin{pmatrix} 1 \\ 4 \end{pmatrix} \end{aligned}$$

What does −4 in the muscles mean? No amount can be negative. It is not an amount but a *shift*: 5 too much in the blood, 4 too little in the muscles. Such an unequal state evens out, by 25 per cent a minute.

So the body has two own motions, a quick one and a slow one. *The quick one is the moving, the slow one is the breaking down.*

### Step 3: Every start is made of these mixtures

After the injection there is 100 in the blood and nothing in the muscles. That is no eigenvector. But the law is linear, so we may split the start into parts that we can handle:

$$\begin{pmatrix} 100 \\ 0 \end{pmatrix} = c_1\begin{pmatrix} 5 \\ -4 \end{pmatrix} + c_2\begin{pmatrix} 1 \\ 4 \end{pmatrix}$$

The second line says c₁ = c₂. The first then says 6c₁ = 100, so both are 16.67. Now let each part fade in its own way:

$$\begin{aligned} x &= 83.3\,e^{-0.25t} + 16.7\,e^{-0.01t} \\[4pt] y &= 66.7\,e^{-0.01t} - 66.7\,e^{-0.25t} \end{aligned}$$

| minutes | blood | muscles | in the body |
| --- | --- | --- | --- |
| 0 | 100 | 0 | 100 |
| 2 | 66.9 | 24.9 | 91.8 |
| 5 | 39.7 | 44.3 | 84.0 |
| 7 | 30.0 | 50.6 | 80.6 |
| 10 | 21.9 | 54.9 | 76.8 |
| 30 | 12.4 | 49.4 | 61.7 |
| 60 | 9.1 | 36.6 | 45.7 |

At 7 minutes the blood is at 30, and the patient wakes. 81 per cent of the dose are still in the body. *The drug is not gone. It has moved house.* It sits in the muscles, where it does not make anybody sleep.

This was a real quarrel in medicine. Up to the 1950s people thought that the fat takes the drug out of the blood. In 1960 Henry Price and others measured and calculated that it is mainly the lean tissue. The fat gets too little blood to be so quick.

### Step 4: The path on the map

Do not draw x and y against the time. Draw them *against each other*. Then a state is a point, and its story is a path. Through the origin go two straight lines, one for each eigenvector.

{% include figure.html name="sy-map" caption="Each point is a state of the body. The two straight lines are the mixtures that keep their proportions. All other paths run along the quick direction first, and then along the slow line. The dots on the thick path are one minute apart." %}

A start on one of the lines stays on it. Every other path first runs parallel to the *quick* line, and when that part has faded, it creeps home along the *slow* line. *What is quick is forgotten first. In the end everything looks like the slow mixture.*

Now you can see what the second injection does. It moves the point by 100 to the right. But it starts from (30, 51) and not from (0, 0). The new point is (130, 51). The same splitting gives

$$x = 97.8\,e^{-0.25t} + 32.2\,e^{-0.01t}$$

The quick part is about as large as before. But the *slow* part is now 32.2, and it alone is above 30 for 7 minutes. So one has to wait until the whole is below, and this takes 15 minutes. After the third dose the slow part is 44.4. It needs 39 minutes to fall to 30.

*The first dose ends by moving. The third one can only end by breaking down*, because the muscles are full. That is the whole riddle. Two clocks were in the body from the beginning, one of four minutes and one of a hundred. The first dose showed only the quick one.

{% include viz.html type="function-plot" family="sleeper" caption="Left, the state on the map, with the slow line and the limit for sleep. Right, the blood (thick) and the muscles (thin) over 150 minutes." %}

*Try it:* move the time from 0 to 30 with one dose and watch the bend in the path. Then choose five doses, each given on waking, and move the time to the end. The last two sleeps are equally long. Why do they not go on growing? Now choose the drip. It holds the blood at 40, and you see how much the pump must give at each moment.

### Step 5: When the numbers are complex

Two stores that only pass things on never swing. But sometimes the second number *works against* the first. A driver who is too close to the car in front slows down, and slowing down makes the gap larger. (Example 1 calculates with it.) There the matrix can have complex eigenvalues.

Nothing new is needed. Suppose λ = a + iω with the complex eigenvector **v**. Then $$\mathbf v\,e^{\lambda t}$$ is a solution, only a complex one. A has real entries. So the real part of this solution and its imaginary part are solutions too, each by itself. (Put **u** + i**w** into the law and compare the real parts.) The factor $$e^{at}$$ makes it shrink or grow, and $$e^{i\omega t}$$ makes it turn. On the map this is a **spiral**:

{% include figure.html name="sy-four" caption="Four matrices, four maps. Two negative eigenvalues; one negative and one positive; a complex pair that shrinks; an imaginary pair." %}

And there is an old acquaintance here. Take any swing, y″ + cy′ + ky = 0. Its state is place *and* speed. With v = y′

$$\begin{pmatrix} y \\ v \end{pmatrix}' = \begin{pmatrix} 0 & 1 \\ -k & -c \end{pmatrix}\begin{pmatrix} y \\ v \end{pmatrix}$$

The first line only says what v means. The second is the law. The characteristic polynomial of this matrix is λ² + cλ + k. *It is the one of lesson 15.3.* So every linear equation of the second order is a system of two equations of the first order, and one of the tenth order is a system of ten. Computers know only this form.

### Step 6: One matrix for all starts

With one store, $$e^{at}$$ turns *every* start into its state at the time t. Is there such a thing here?

There is. The map from the start to the state after t minutes is linear, so it is a matrix. Its first column is what becomes of 1 in the blood, its second column what becomes of 1 in the muscles. It is called the **matrix exponential** and written $$e^{At}$$:

$$\mathbf x(t) = e^{At}\,\mathbf x(0)$$

For the body, after 7 minutes, it is

$$e^{7A} = \begin{pmatrix} 0.300 & 0.158 \\ 0.506 & 0.806 \end{pmatrix}$$

The name is no joke. It is really the series for e with a matrix in it (lesson 11.5):

$$e^{At} = I + At + \frac{(At)^2}{2!} + \frac{(At)^3}{3!} + \dots$$

*Check.* Differentiate term by term. Each term gives A times the one before, exactly as with a number. So the derivative is $$A\,e^{At}$$, and at t = 0 it is I.

Nobody adds up this series by hand. With n independent eigenvectors in the columns of P there is a shorter way, the way of lesson 12.12:

$$e^{At} = P\begin{pmatrix} e^{\lambda_1t} & 0 \\ 0 & e^{\lambda_2t} \end{pmatrix}P^{-1}$$

Translate the start into mixtures, let each mixture do its own thing, translate back. This is Step 3 in one line.

Two warnings. $$e^{At}$$ is *not* the matrix in which each entry of At has been put into e. And $$e^{A+B}$$ is in general *not* $$e^Ae^B$$. The proof for numbers changes the order of factors, and matrices do not like that. It is right if AB = BA. (One says that A and B *commute*.) In particular A commutes with itself, so $$e^{A(s+t)} = e^{As}e^{At}$$: to wait 3 minutes and then 4 is to wait 7.

### Step 7: Too few directions, and a push from outside

**Too few directions.** Some matrices do not have enough eigenvectors. Two equal followers in a row are the simplest case:

$$A = \begin{pmatrix} -1 & 0 \\ 1 & -1 \end{pmatrix}$$

The only eigenvalue is −1, and only (0, 1) belongs to it. Split off the part that is easy: A = −I + N. Here N has a single 1 below the diagonal, and N² = 0. The matrix I commutes with every matrix, so

$$e^{At} = e^{-t}\,e^{Nt} = e^{-t}\begin{pmatrix} 1 & 0 \\ t & 1 \end{pmatrix}$$

The series for $$e^{Nt}$$ stops after two terms. There is the factor t again that lesson 15.3 found for a double root. *It comes whenever two own motions have become one.*

**A steady push.** If something constant comes in, the law is **x**′ = A**x** + **b**. As with one store, look for the state at rest first: A**x** = −**b**. Then the distance from this state obeys the law without **b**. (If A has the eigenvalue 0, there may be no such state. Problem 8 shows what happens then.) For a push that changes with time, the formula of lesson 15.2 holds with $$e^{A(t-u)}$$ in it.

## Where the formula comes from

**Untangling.** Put the eigenvectors side by side into a matrix P. Instead of x and y use the amounts z of the mixtures, **x** = P**z**. Then

$$\mathbf z' = P^{-1}\mathbf x' = P^{-1}A\,P\,\mathbf z = D\,\mathbf z$$

D is diagonal. So the equations no longer hold hands. Each z obeys its own law, z′ = λz. *Coupled equations are simple equations in a bad net.*

**The series.** Does it always converge? Let m be a number so large that A makes no arrow longer than m times. Then A² makes none longer than m² times, and so on. So the terms are smaller than those of $$e^{mt}$$, and that series converges for every t. So it works for every square matrix, also when eigenvectors are missing. And since the terms are so small, one may differentiate them one by one.

**Nothing else can happen.** Let **x**(t) be *any* solution with the start **x**(0). Look at $$e^{-At}\,\mathbf x(t)$$. By the product rule its derivative is

$$-A\,e^{-At}\,\mathbf x + e^{-At}A\,\mathbf x = 0$$

because A commutes with its own powers, and so with its own series. So it does not change, and at t = 0 it was **x**(0). Multiply by $$e^{At}$$, and **x**(t) = $$e^{At}\mathbf x(0)$$. *There is exactly one future for each start.* It is the trick of lesson 15.2, with a matrix as the factor.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Look for a mixture that keeps its proportions. The law then only multiplies it, and it fades like a single store. Split the start into such mixtures, let each go its way, and add up. All of this together, for every start at once, is e to the matrix.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Coming up behind a lorry

You drive on a country road and come up behind a lorry. You want to stay 40 metres behind it. At the moment when the gap *is* 40 metres, you are still 6 metres per second faster than the lorry.

Let x be the gap minus the wanted gap, in metres, and u how much faster you are than the lorry. The gap shrinks by u each second. And your foot does two things: it brakes when the gap is too small, and it brakes when you are faster than the lorry:

$$x' = -u \qquad u' = 0.1\,x - 0.2\,u$$

How close do you come? Does the thing settle?

**Asked.** The motion from the start (0, 6), and the smallest gap.

**Plan.** Find the own motions. If they are complex, take the real and the imaginary part, and fit the start.

**Work.** The matrix has the rows (0, −1) and (0.1, −0.2). Trace −0.2, determinant 0.1:

$$\lambda^2 + 0.2\lambda + 0.1 = 0 \qquad \lambda = -0.1 \pm 0.3i$$

*Read it before you go on.* The real part is negative, so it settles. The imaginary part is not zero, so it swings on the way.

For λ = −0.1 + 0.3i the first line says −u = λx. With x = 1 the eigenvector is (1, 0.1 − 0.3i). Multiply by $$e^{\lambda t} = e^{-0.1t}(\cos 0.3t + i\sin 0.3t)$$ and sort. The imaginary part is

$$e^{-0.1t}\begin{pmatrix} \sin 0.3t \\ 0.1\sin 0.3t - 0.3\cos 0.3t \end{pmatrix}$$

At t = 0 this is (0, −0.3). You need (0, 6). So take it −20 times, and nothing of the real part:

$$\begin{aligned} x &= -20\,e^{-0.1t}\sin 0.3t \\[4pt] u &= e^{-0.1t}\,(6\cos 0.3t - 2\sin 0.3t) \end{aligned}$$

You are closest when u = 0, for up to then you are the faster one. This means tan 0.3t = 3, so 0.3t = 1.249 and t = 4.16 seconds. There sin 0.3t = 0.949 and $$e^{-0.416} = 0.660$$, so x = −12.5.

{% include figure.html name="sy-lorry" caption="The gap behind the lorry. The dashed curve belongs to a driver who looks only at the gap." %}

*The gap falls to 27.5 metres.* Half a turn later, at 14.6 seconds, it is too large by 4.4 metres. After that you hardly notice anything.

**Close.** What does the second number in the law do? Suppose somebody looks *only at the gap*, u′ = 0.1x. Then the trace is 0 and λ = ±0.316i. The gap swings by 19 metres to each side, for ever. Many beginners drive like that. *Whoever looks only at the place swings. Whoever also looks at the speed comes to rest.*

### Example 2: Your move. The cow in the cellar of the hospital

Many scans in a hospital use technetium-99m. Its half-life is only 6 hours, so it cannot be kept in stock. What the hospital buys is molybdenum-99, with a half-life of 66 hours. It decays into technetium. When some is needed, it is washed out with salt water, and the molybdenum stays in the glass. People call this thing "the cow", and the washing "milking".

Let M and T be the numbers of atoms, t in hours. (We act as if every molybdenum atom became technetium-99m. In truth it is about seven out of eight.) With λ₁ = ln 2/66 = 0.0105 and λ₂ = ln 2/6 = 0.1155

$$M' = -\lambda_1 M \qquad T' = \lambda_1 M - \lambda_2 T$$

Milking takes away all of T. So each time it starts again at T = 0.

- (a) Write down the matrix. Why can you read off its eigenvalues without any calculation?
- (b) Find the eigenvectors and show that $$T = 0.1\,M_0\,(e^{-\lambda_1t} - e^{-\lambda_2t})$$.
- (c) How long after a milking is most technetium in the cow?
- (d) What counts for a scan is the number of decays in a second, λ₂T. Compare it with λ₁M₀, the activity of the molybdenum at the last milking. How much is it at the best moment? How much three hours after a milking, when an urgent case comes in?
- (e) After a few days without milking, which of the two is the more active one, mother or daughter?

<details class="check" markdown="1">
<summary>Part (a): the matrix</summary>

The rows are (−λ₁, 0) and (λ₁, −λ₂). Above the diagonal is a zero: the technetium does nothing to the molybdenum. For such a triangle det(A − λI) is the product of the diagonal, so the eigenvalues are −λ₁ and −λ₂. *Whoever only passes on in one direction keeps the clocks of the single stores.*

</details>

<details class="check" markdown="1">
<summary>Part (b): the technetium</summary>

For −λ₂ the eigenvector is (0, 1): technetium alone, without a mother, simply fades. For −λ₁ take M = 1. Then −λ₁T = λ₁ − λ₂T, so T = λ₁/(λ₂ − λ₁). Since λ₂ is eleven times λ₁, this is 1/10. The eigenvector is (1, 0.1).

The start is (M₀, 0) = M₀(1, 0.1) − 0.1M₀(0, 1). So $$T = 0.1M_0e^{-\lambda_1t} - 0.1M_0e^{-\lambda_2t}$$.

</details>

<details class="check" markdown="1">
<summary>Part (c): the best moment</summary>

T′ = 0 needs $$\lambda_1e^{-\lambda_1t} = \lambda_2e^{-\lambda_2t}$$, so $$e^{(\lambda_2-\lambda_1)t} = 11$$, and t = ln 11/0.1050 = 22.8 hours.

*This is almost exactly a day.* Whoever milks each morning at the same time gets the most. No one planned this. It is a gift of the two half-lives, and one of the reasons why the cow is so handy.

</details>

<details class="check" markdown="1">
<summary>Part (d): how much there is</summary>

The activity is λ₂T = 1.1 · λ₁M₀ · $$(e^{-\lambda_1t} - e^{-\lambda_2t})$$. At 22.8 hours the two powers are 0.787 and 0.072, so it is 1.1 · 0.715 = 0.787 of λ₁M₀.

The same number, 0.787, came up twice. This is no accident. At the highest point T′ = 0, so as much technetium decays as is born. *At this moment mother and daughter are equally active.*

After 3 hours the powers are 0.969 and 0.707, so 1.1 · 0.262 = 0.288. This is 37 per cent of the best value. The urgent case can be helped, and the next morning there is a little less.

</details>

<details class="check" markdown="1">
<summary>Part (e): mother and daughter later on</summary>

The quick part has gone. Then T = 0.1 M, and λ₂T = 0.1 · 11 · λ₁M = 1.1 · λ₁M. *The daughter is more active than her mother, by 10 per cent.* How can this be? The technetium of now was born some hours ago, when there was more molybdenum. The daughter runs behind (lesson 15.2), and behind something that falls means above it.

</details>

**Answer:** (a) −λ₁ and −λ₂, for the matrix is a triangle. (b) as given. (c) After 22.8 hours. (d) 0.787 of λ₁M₀, and 0.288 after three hours. (e) The daughter, by 10 per cent.

{% include figure.html name="sy-cow" caption="The cow is milked every morning. The activity of the technetium meets that of the molybdenum just when the next milking is due." %}

### Example 3: Off the usual path. A hundred orders become three hundred

A shop gets its goods from a wholesaler, the wholesaler from a central store, the central store from a factory, and the factory from a supplier. One week the shop orders 100 boxes more than usual, and then it goes back to normal, with a time constant of one week.

Each of the others sees only the orders of the one below. If more is ordered there, it orders *twice* as much more: once to pass it on, and once to have a larger stock, in case it goes on like this. And each comes back to normal in about a week, too. With x₀ for the extra orders of the shop and x₁ to x₄ for the others,

$$x_0' = -x_0 \qquad x_k' = 2x_{k-1} - x_k$$

**Asked.** Does the disturbance calm down? How large does it get?

**The wrong turn.** "The matrix is a triangle, with −1 all along the diagonal. So all five eigenvalues are −1. Everything fades with a time constant of one week. The 100 boxes are the most that anybody will ever see."

**What went wrong.** The eigenvalues are right, and in the end everything does fade. But write A = −I + N, where N has the 2s below the diagonal. As in Step 7, $$e^{At} = e^{-t}(I + tN + \frac{t^2N^2}{2} + \dots)$$. Each N moves the disturbance one place further and doubles it. So

$$x_k = 100\,\frac{(2t)^k}{k!}\,e^{-t}$$

The highest point of this is at t = k weeks:

| who | highest in week | extra orders |
| --- | --- | --- |
| shop | 0 | 100 |
| wholesaler | 1 | 74 |
| central store | 2 | 108 |
| factory | 3 | 179 |
| supplier | 4 | 313 |

{% include figure.html name="sy-whip" caption="The extra orders of the five. The eigenvalues are all the same, and all say that things calm down. They do, but only after a wave has run up the chain." %}

Three hundred, out of one hundred. The supplier hires people, builds a second line, and a month later nobody orders anything. This really happens. When Procter & Gamble looked at its nappies in the 1990s, the babies used them quite steadily, and the orders to the suppliers swung wildly. The firm called it the **bullwhip effect**: a small movement of the hand, and the far end cracks.

**How to notice.** Eigenvalues tell you how it *ends*. What happens on the way is in the eigenvectors. Here all five eigenvalues have only *one* direction together. That is the extreme case, but it is enough that eigenvectors are nearly parallel. Then a harmless start has to be written as a difference of two large pieces, and when one of them fades, the other one shows. As an alarm: *large entries on one side of the diagonal, small ones on the other*. With a symmetric matrix the eigenvectors stand at right angles, and there is no hump.

**The right way.** Ask for the largest value of $$e^{At}$$ over all times, and not only for the eigenvalues. And change what makes the hump. If each only passed on what it gets (1 in place of 2), then $$x_k = 100\,t^ke^{-t}/k!$$ never exceeds 100. Or let everybody see the numbers of the shop itself: $$x_k' = 2x_0 - x_k$$. Then all four have $$200\,t\,e^{-t}$$, and that is 74 at most, though everyone still orders double. *The wave needs two things: each orders more than it sees, and each sees only its neighbour. Take away one of them, and the wave is gone.*

**Close.** Example 1 has the same thing in it. In a long row of cars each driver looks at the car in front. Each one may drive in a stable way, and still a light tap on a brake can become a full stop far behind.

## What people get wrong

**Putting each entry into e.** Whoever does this gets $$e^0 = 1$$ in every place at t = 0. But at t = 0 nothing has happened yet, so the matrix must be I, with zeros beside the diagonal. *How to notice:* put t = 0. Only a diagonal matrix may be treated entry by entry, and only on its diagonal.

**Reading one entry as if it were alone.** "The blood loses 21 per cent a minute. So half is gone after 3.3 minutes, and three quarters after 6.6." The first is nearly right (it is 3.6). The second is wrong: a quarter is left after 8.6 minutes, and after 30 minutes 12 per cent and not 0.2. *How to notice:* a number on the diagonal tells how it begins, when the other stores are empty. What comes back is in the other column.

**Taking the slow eigenvalue as unimportant because it is small.** It is the other way round. The part with the smallest rate is the one that stays. *How to notice:* put rates into times. 0.25 per minute is 4 minutes. 0.01 is 100 minutes.

**Mixing up rows and columns.** The entry in row 1 and column 2 says what store 2 does *to* store 1. *How to notice:* if nothing leaves the system except in one place, each other column must add up to 0. Not each row.

**Being afraid of a negative number in an eigenvector.** (5, −4) does not mean that there are −4 boxes. It is a difference from the slow mixture. *How to notice:* add all parts at t = 0. The sum must be the real start, and that has no negative amounts.

**Adding exponents of different matrices.** $$e^{A}e^{B} = e^{A+B}$$ is only safe when AB = BA. *How to notice:* ask whether the order of the two things would matter in life. First air the room and then heat it, or first heat it and then air it?

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Solve **x**′ = A**x** for these matrices and starts.

- (a) rows (1, 2) and (2, 1), start (3, 1)
- (b) rows (0, 1) and (−4, 0), start (1, 0)
- (c) rows (−3, 1) and (0, −3), start (2, 5)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The eigenvalues are 3 with (1, 1) and −1 with (1, −1). And (3, 1) = 2(1, 1) + 1(1, −1). So $$x = 2e^{3t} + e^{-t}$$ and $$y = 2e^{3t} - e^{-t}$$.

(b) The first line says y = x′. The second says x″ = −4x. With x = 1 and x′ = 0 at the start this is x = cos 2t, y = −2 sin 2t.

(c) −3 twice, with one direction only. A = −3I + N with N having the rows (0, 1) and (0, 0). $$e^{At} = e^{-3t}(I + tN)$$, so $$x = (2 + 5t)\,e^{-3t}$$ and $$y = 5e^{-3t}$$.

**Check.** At t = 0, (a) must start with x′ = 3 + 2 · 1 = 5. And 6 − 1 = 5. In (c), x′ = −6 + 5 = −1, and 5 − 3 · 2 = −1.

**Answer:** (a) $$(2e^{3t} + e^{-t},\ 2e^{3t} - e^{-t})$$. (b) (cos 2t, −2 sin 2t). (c) $$((2 + 5t)e^{-3t},\ 5e^{-3t})$$.

</details>

**2.** Four maps and five matrices. Which matrix belongs to which map? One is left over.

{% include figure.html name="sy-match" caption="Four maps. The arrow heads show which way the time runs." %}

- (a) rows (−1, 0) and (0, −3)
- (b) rows (0, 1) and (1, 0)
- (c) rows (0, −2) and (2, 0)
- (d) rows (−1, 2) and (−2, −1)
- (e) rows (−3, 0) and (0, −1)

<details class="check" markdown="1">
<summary>Solution</summary>

A quick test: the *first column* is the velocity at the point (1, 0).

(a) Two real eigenvalues, −1 along x and −3 along y. The up and down goes first, then everything creeps in along the horizontal axis. Map R.

(b) The eigenvalues are 1 with (1, 1) and −1 with (1, −1). In along one line, out along the other. Map Q.

(c) λ = ±2i, circles. At (1, 0) the velocity is (0, 2), upwards, so it turns against the clock. Map S.

(d) λ = −1 ± 2i, a spiral inwards. At (1, 0) the velocity is (−1, −2), downwards, so it turns with the clock. Map P.

(e) Like (a) with the axes exchanged. Everything comes in along the *vertical* axis. No map shows this.

**Check.** In R the paths touch the horizontal axis at the end. The slow direction is always the one that is touched.

**Answer:** (a) R, (b) Q, (c) S, (d) P, (e) is left over.

</details>

**3.** Write as a system of the first order, with a matrix.

- (a) y″ + 5y′ + 6y = 0. Check the eigenvalues with lesson 15.3.
- (b) y‴ − 2y′ + y = 0
- (c) Two equal masses between three equal springs: x″ = −2x + y and y″ = x − 2y. How large is the matrix? Now find the frequencies *without* it, by trying a fixed pattern times cos ωt.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) With v = y′ the rows are (0, 1) and (−6, −5). Trace −5, determinant 6, so λ² + 5λ + 6 = 0 and λ = −2 or −3. These are the roots of s² + 5s + 6.

(b) The state is (y, y′, y″). The rows are (0, 1, 0), (0, 0, 1) and (−1, 2, 0), for y‴ = −y + 2y′.

(c) The state is (x, y, x′, y′), so the matrix is 4 by 4. But try (x, y) = **v** cos ωt. The second derivative gives the factor −ω². So −ω² must be an eigenvalue of the small matrix with the rows (−2, 1) and (1, −2). These are −1 with (1, 1) and −3 with (1, −1). So ω = 1 when both swing together, and ω = 1.73 when they swing against each other.

**Check.** Together, the spring in the middle does nothing, so each mass feels only one spring of strength 1. Against each other, the middle spring is stretched twice, and each mass feels 1 + 2 = 3.

**Answer:** (a) rows (0, 1) and (−6, −5), λ = −2 and −3. (b) rows (0, 1, 0), (0, 0, 1), (−1, 2, 0). (c) 4 by 4; ω = 1 and √3.

</details>

**4.** Find $$e^{At}$$.

- (a) rows (2, 0) and (0, −1)
- (b) rows (0, 1) and (0, 0)
- (c) rows (0, −1) and (1, 0). Use the series and A² = −I.
- (d) rows (2, 1) and (0, 2)
- (e) What is $$e^{A\pi}$$ in (c)? Which famous formula is this?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Diagonal: rows $$(e^{2t}, 0)$$ and $$(0, e^{-t})$$.

(b) A² = 0. The series stops: I + At, with the rows (1, t) and (0, 1).

(c) The powers are A, −I, −A, I, and so on. The even ones give I · cos t, the odd ones A · sin t. The rows are (cos t, −sin t) and (sin t, cos t). *It is the rotation by the angle t.*

(d) A = 2I + N with the N of (b). So $$e^{2t}$$ times the rows (1, t) and (0, 1).

(e) A half turn, so −I. It is $$e^{i\pi} = -1$$. The matrix A does to arrows what i does to complex numbers.

**Check.** At t = 0 all of them give I. And the derivative at 0 gives A: in (c) the derivative of cos t is 0 there, and that of −sin t is −1.

**Answer:** (a) rows $$(e^{2t}, 0)$$, $$(0, e^{-t})$$. (b) rows (1, t), (0, 1). (c) rows (cos t, −sin t), (sin t, cos t). (d) $$e^{2t}$$ times rows (1, t), (0, 1). (e) −I; $$e^{i\pi} = -1$$.

</details>

**5.** True or false? Give a reason or an example against it. All matrices are real.

- (a) If one of the eigenvalues is 0, there are states away from the origin that never change.
- (b) For some matrices $$e^A$$ has no inverse.
- (c) If an eigenvalue comes twice, a factor t appears in the solutions.
- (d) If all entries of A are negative, everything dies out.
- (e) Two different paths on the map of **x**′ = A**x** can cross.
- (f) If a path runs through a point and comes back to it later, it goes round for ever.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) True. If A**v** = 0, then the velocity at **v** is zero. The whole line through **v** is at rest.

(b) False. $$e^{-A}$$ is the inverse, for A and −A may be exchanged, and $$e^{A}e^{-A} = e^0 = I$$. *One can always run the film backwards.*

(c) False. A = −I has −1 twice and two directions. All paths are straight, with no t.

(d) False. The rows (−1, −2) and (−2, −1) have the eigenvalue 1 with (1, −1). A difference between the two grows. Each hurts the other more than itself.

(e) False. The state decides the velocity. At a crossing there would be two futures for one state.

(f) True. From the same state the same must follow again. That is a closed path.

**Check.** For (d): from the start (1, −1) the first line gives x′ = −1 + 2 = +1. It grows.

**Answer:** (a) true, (b) false, (c) false, (d) false, (e) false, (f) true.

</details>

### In the wild

**6.** *A drip that must get slower.* Take the patient of this lesson. For an operation the blood is to be held at 40, from the first minute to the last. One first injection of 40 brings it there at once. After that a pump gives the drug, u per minute.

- (a) The blood stays at 40. What becomes of the muscles, which start at 0?
- (b) How much must the pump give at the time t?
- (c) Work it out for 0, 10, 20, 40 minutes and for a very long time. In 1988 a paper gave anaesthetists a simple rule for the drug propofol: after the first injection 10 milligrams an hour per kilogram for ten minutes, then 8 for ten minutes, then 6. What does this rule imitate?
- (d) The pump is stopped after 10 minutes, or after 2 hours. How long does it take until the patient wakes, at 30? In which of the two cases does it help to know the state of the muscles?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** One store is *held*. So the system falls apart, and only one follower is left.

(a) y′ = 0.16 · 40 − 0.05y = 6.4 − 0.05y. The level is 128, the time constant 20 minutes: $$y = 128\,(1 - e^{-0.05t})$$.

(b) The blood must not change: 0 = −0.21 · 40 + 0.05y + u. So $$u = 8.4 - 0.05y = 2 + 6.4\,e^{-0.05t}$$.

(c) 8.4, then 5.88, 4.35, 2.87, and in the end 2. The rule 10, 8, 6 does the same in three steps. *At first the pump has to fill the muscles, later only to replace what the liver breaks down.* (That is the 2: 5 per cent of 40.)

(d) After 10 minutes the muscles hold 50.4. The splitting of (40, 50.4) gives $$x = 22.8e^{-0.25t} + 17.2e^{-0.01t}$$, and this falls to 30 after about 2.2 minutes. After 2 hours they hold 127.7, and $$x = 6.7e^{-0.25t} + 33.3e^{-0.01t}$$. It takes 11.6 minutes. The blood was the same in both cases. *The state is not only what you can measure.* After the short operation it matters little. After the long one it decides.

**Check.** At the stop x must be 40: 22.8 + 17.2 = 40 and 6.7 + 33.3 = 40.

**Answer:** (a) $$y = 128(1 - e^{-0.05t})$$. (b) $$u = 2 + 6.4e^{-0.05t}$$. (c) 8.4, 5.9, 4.4, 2.9, 2. It fills the muscles first. (d) About 2.2 and 11.6 minutes.

</details>

**7.** *Five minutes wide open, or two hours tilted?* Outside it is 4 °C, in the room 20 °C, air and walls alike. The air is light, the walls are heavy: they can hold 50 times as much heat. With the window closed, per minute,

$$\begin{aligned} T' &= 0.2\,(W - T) \\[4pt] W' &= 0.004\,(T - W) \end{aligned}$$

The heating is off, and what goes out through the walls is left aside.

- (a) Find the eigenvalues and eigenvectors. What does each of them mean? Which mixture of T and W does not change?
- (b) Somebody opens the window wide for five minutes. Afterwards all the air is at 6.7 °C, the walls are at 19.8 °C. The window is closed. How warm is the air after 10 minutes?
- (c) Somebody else leaves the window tilted for two hours. Afterwards the air is at 8.8 °C and the walls at 16.1 °C. The window is closed. How warm is it after 10 minutes, and how warm does it get at all without heating?
- (d) The air was exchanged in both cases. What was really lost in the second one?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A small quick store and a large slow one. The small one forgets at once, the large one remembers.

(a) Trace −0.204, determinant 0.2 · 0.004 − 0.2 · 0.004 = 0. So λ = 0 with (1, 1): air and walls equally warm, nothing happens. And λ = −0.204 with (50, −1): the difference evens out, with a time constant of 4.9 minutes, and the air has to move 50 times as far as the walls. The heat T + 50W stays the same.

(b) The common temperature in the end is (6.7 + 50 · 19.8)/51 = 19.54. The air is 12.84 below it. After 10 minutes 13 per cent of this are left, for $$e^{-2.04} = 0.130$$. So 19.54 − 1.67 = 17.9 °C.

(c) (8.8 + 50 · 16.1)/51 = 15.96. The air is 7.16 below, so after 10 minutes 15.96 − 0.93 = 15.0 °C. And it never gets warmer than 16.0.

(d) *The heat of the walls.* The air alone is cheap. It holds one part in 51 of the heat. The walls need hours to give theirs away, and hours of heating to get it back. This is why one should open the window wide and briefly in winter.

**Check.** For (50, −1): 0.2 · (−1 − 50) = −10.2, and −0.204 · 50 = −10.2.

**Answer:** (a) 0 with (1, 1), −0.204 with (50, −1); T + 50W stays. (b) About 17.9 °C. (c) About 15.0 °C, and at most 16.0. (d) The heat of the walls.

</details>

**8.** *Two filling stations.* Two filling stations stand opposite each other. Each wants to be 2 cents cheaper than the other. Each morning the owner looks across the road and moves the price about half of the way:

$$p' = \tfrac12\,(q - 2 - p) \qquad q' = \tfrac12\,(p - 2 - q)$$

On the first day p = 186 and q = 180 cents a litre. The fuel itself costs them 160.

- (a) Find the matrix, its eigenvalues and eigenvectors.
- (b) Look for prices at which both are content. What goes wrong?
- (c) Solve it. (*Hint:* look at p + q and at p − q.) After how many days do they sell without any profit?
- (d) Now the second owner is content with being 2 cents *dearer*, for there is a café. Then the 2 in the second equation has a plus. Where do the prices end?
- (e) In (c) the solution has a term with t in it, and yet the matrix has two different eigenvalues. Where does the t come from?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The eigenvalue 0 means that something is held by nobody. Here it is the common height of both prices.

(a) The rows are (−½, ½) and (½, −½). Eigenvalue 0 with (1, 1) and −1 with (1, −1).

(b) p = q − 2 and q = p − 2 would give p = p − 4. There are no such prices. *The wishes contradict each other.*

(c) Adding: (p + q)′ = −2. Subtracting: (p − q)′ = −(p − q). So p + q = 366 − 2t and $$p - q = 6e^{-t}$$:

$$p = 183 - t + 3e^{-t} \qquad q = 183 - t - 3e^{-t}$$

After a few days the prices are equal, and both fall by one cent a day. The 160 are reached after 23 days. The quarrel about the difference is settled within a week. The common fall is what ruins them.

(d) Now (p + q)′ = 0, so the sum stays at 366. And (p − q)′ = −(p − q) − 2 leads to p − q = −2. They end at 182 and 184. *This time the end depends on the start*, for along the line p = q − 2 every state is at rest.

(e) From the push. The constant (−1, −1) points exactly along the eigenvector with the eigenvalue 0. Nothing holds it there, so it adds up day by day. It is the resonance of lesson 15.4, with the frequency 0: a push in step with an own motion.

**Check.** On the first day p′ = ½(180 − 2 − 186) = −4, and the formula gives −1 − 3 = −4.

**Answer:** (a) 0 with (1, 1), −1 with (1, −1). (b) There are none. (c) $$p, q = 183 - t \pm 3e^{-t}$$; after 23 days. (d) p = 182, q = 184. (e) From a push along the direction that nothing holds.

</details>

**9.** *Three basins in a ring.* In a water garden lie three equal basins. A pump moves water in a circle, from the first to the second, from there to the third and back to the first. In each minute a tenth of each basin moves on. By mistake 900 grams of a dye fall into the first basin.

- (a) Write down the law for the amounts a, b, c.
- (b) Try the pattern (1, w, w²), where w³ = 1. Which λ belongs to it? Which three eigenvalues do you get?
- (c) Show that $$a = 300 + 600\,e^{-0.15t}\cos(0.0866t)$$.
- (d) The gardener thinks: "The first basin starts too dark and comes down to 300 from above." Is this right?
- (e) After what time is each basin surely within 3 grams of 300?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Nobody works against anybody here. But the water goes round, and what goes round can swing.

(a) a′ = 0.1(c − a), b′ = 0.1(a − b), c′ = 0.1(b − c).

(b) In the first line c/a = w², and this is 1/w. So λ = 0.1(1/w − 1). The second line gives 0.1(1 − w)/w, the same. The three roots of unity are 1 and −0.5 ± 0.866i, so λ = 0 and λ = −0.15 ± 0.0866i.

(c) The start (900, 0, 0) is 300 times the sum of the three patterns, for 1 + w + w² = 0 for the two complex ones. In the first basin each pattern has a 1. So $$a = 300(1 + e^{\lambda t} + e^{\bar\lambda t})$$, and the last two together are $$2e^{-0.15t}\cos 0.0866t$$.

(d) No. The cosine is negative from 18.1 minutes on. The lowest value is 292, at 24.2 minutes. *It overshoots a little.* The clear water of the third basin, which has not seen the dye yet, comes round to the first.

(e) The difference from 300 is at most $$600e^{-0.15t}$$. This is 3 for t = ln 200/0.15 = 35.3 minutes.

**Check.** All three together must always have 900. The eigenvalue 0 says so, and in the other two patterns 1 + w + w² = 0.

**Answer:** (a) each basin gets a tenth of its neighbour and loses a tenth. (b) λ = 0.1(1/w − 1): 0 and −0.15 ± 0.0866i. (c) as given. (d) No, it falls to 292 first. (e) After 35.3 minutes.

</details>

**10.** *A scooter that stands on two wheels.* You stand on a board between two wheels. Without a motor you fall over: for small tilts the angle obeys θ″ = 12θ, in seconds. The motor can drive the wheels under you. This takes away as much as you like: θ″ = 12θ − Kθ − Cθ′. A sensor measures the tilt θ, a second one the speed θ′.

- (a) Write this as a system. What happens without the motor? How fast does a small tilt double?
- (b) An engineer uses only the tilt: K = 37, C = 0. What does the rider feel?
- (c) Now K = 37 and C = 10. The rider starts with a tilt of 3 degrees, at rest. How much is left after one second?
- (d) For which K and C does the scooter bring everybody back?
- (e) In the workshop somebody plugs in the second sensor the wrong way round, so that C = −10. What happens?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A state (place, speed), and a device that changes one row of the matrix. *To control a system is to choose its eigenvalues.*

(a) The rows are (0, 1) and (12 − K, −C). Without the motor λ² = 12, so λ = ±3.46. Once you are falling, the growing part is all that counts, and it doubles every ln 2/3.46 = 0.20 seconds. No human is quick enough for long.

(b) λ² = −25. The rider rocks to and fro for ever, with a period of 1.26 seconds. In truth the motor is a little late, and then the rocking even grows.

(c) λ² + 10λ + 25 = 0, so −5 twice. $$\theta = 3(1 + 5t)e^{-5t}$$, and after one second 18 · 0.00674 = 0.12 degrees.

(d) The trace is −C and the determinant is K − 12. Both parts must die out: C > 0 and K > 12. The motor must be stronger than the weight, *and* it must brake the speed.

(e) λ = +5 twice. The motor helps every movement along. You are thrown off, more quickly than without a motor.

**Check.** In (c), θ′ at the start: the derivative of (1 + 5t)$$e^{-5t}$$ is −25t$$e^{-5t}$$, which is 0 at t = 0.

**Answer:** (a) rows (0, 1), (12 − K, −C); it doubles every 0.20 s. (b) Rocking without end, period 1.26 s. (c) 0.12 degrees. (d) K > 12 and C > 0. (e) It throws you off.

</details>

### Stretch

**11.** *One after the other instead of both at once.* Let A have the rows (0, 1) and (0, 0), and B the rows (0, 0) and (1, 0).

- (a) Work out $$e^Ae^B$$ and $$e^Be^A$$.
- (b) (A + B)² = I. Find $$e^{A+B}$$ from the series.
- (c) Weather programs treat the wind first and then the rain, one after the other, though in truth both happen at once. Split the hour into two halves: work out $$(e^{A/2}e^{B/2})^2$$. Is it better than (a)?
- (d) Now take half of A, all of B, and the other half of A: $$e^{A/2}e^Be^{A/2}$$. Compare. Why is this so much better at nearly no cost?
- (e) Show with the series that for a short time h the first error of $$e^{Ah}e^{Bh}$$ is h²(AB − BA)/2.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A² = 0 and B² = 0, so $$e^A = I + A$$ and $$e^B = I + B$$. The product $$e^Ae^B$$ has the rows (2, 1) and (1, 1), the other order (1, 1) and (1, 2).

(b) The even powers are I, the odd ones A + B. So I cosh 1 + (A + B) sinh 1, with the rows (1.543, 1.175) and (1.175, 1.543).

(c) One half step has the rows (1.25, 0.5) and (0.5, 1). Its square has (1.813, 1.125) and (1.125, 1.25). The error in the first corner falls from 0.46 to 0.27. Better, for twice the work.

(d) The rows are (1.5, 1.25) and (1, 1.5). The first corner is wrong by only 0.04. (Look at all four entries before you praise it. The worst one is the lower left, 1 instead of 1.175. So the largest error falls from 0.54 in (a) to 0.29 in (c) and to 0.18 here.) What A does too early in the first half it does too late in the second. *The mistakes of the order cancel, for it reads the same from both sides.* And in a long row of steps two halves of A next to each other make a whole one. So it costs only one half step more in all.

(e) $$e^{Ah}e^{Bh} = I + (A + B)h + (\tfrac{A^2}{2} + AB + \tfrac{B^2}{2})h^2 + \dots$$ But $$e^{(A+B)h}$$ has ½(A + B)² = ½(A² + AB + BA + B²) in this place. The difference is ½(AB − BA)h².

**Check.** With h = 1, AB − BA has the rows (1, 0) and (0, −1), so the rule expects an error of about +0.5 and −0.5 on the diagonal. In (a) it is 2 − 1.543 = 0.46 and 1 − 1.543 = −0.54.

**Answer:** (a) rows (2, 1), (1, 1) and rows (1, 1), (1, 2). (b) rows (1.543, 1.175), (1.175, 1.543). (c) Rows (1.813, 1.125), (1.125, 1.25); the error is about halved. (d) Rows (1.5, 1.25), (1, 1.5); wrong by 0.04 in the first corner and by 0.18 at most. (e) as shown.

</details>

**12.** *How a cloud of starts shrinks.* Mark a small patch of starting states on the map and let time run. Every point of the patch follows its path.

- (a) For a matrix with independent eigenvectors show that $$\det e^{At} = e^{(\lambda_1 + \lambda_2)t}$$. So the area changes at the rate of the trace.
- (b) For the patient of this lesson: a patch with the area 100. How large is it after 10 minutes?
- (c) When does the area stay the same for ever? Name a system of lesson 15.3 with this property.
- (d) The area never becomes exactly 0. So nothing is lost, and from the state at 60 minutes one can calculate the start. A doctor wants to do that. The value for the blood is measured with an error of 0.1. What becomes of this error?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\det(Pe^{Dt}P^{-1}) = \det P \cdot \det e^{Dt} \cdot \det P^{-1} = e^{\lambda_1t}e^{\lambda_2t}$$, for det P and det P⁻¹ cancel. And λ₁ + λ₂ is the trace (lesson 12.11). It is true for all matrices, for each one can be approached by such as have independent eigenvectors.

(b) The trace is −0.26. $$100 \cdot e^{-2.6} = 7.4$$. The patch is crushed onto the slow line.

(c) If the trace is 0. A swing without friction has the rows (0, 1) and (−k, 0). With friction the trace is −c. *Friction eats area.*

(d) Backwards the quick part grows by $$e^{0.25 \cdot 60} = e^{15}$$, which is about 3.3 million. An error of 0.1 in the blood has 4 · 0.1/24 = 0.0167 of the quick mixture, which counts five times, so 0.083. It becomes 270,000, where the dose was 100. *In principle one can calculate back. In practice the early history is gone.*

**Check.** Forwards the same factor makes the error of a start vanish. What makes the future certain makes the past uncertain.

**Answer:** (a) as shown. (b) 7.4. (c) If the trace is 0, as for a swing without friction. (d) It grows to about 270,000 and is useless.

</details>

**13.** *When does a hump begin?* Both eigenvalues of A are negative. Nevertheless the arrow **x** may grow for a while.

- (a) Show that the derivative of $$\lvert \mathbf{x}\rvert^2$$ is $$\mathbf x^{\mathsf T}(A + A^{\mathsf T})\,\mathbf x$$.
- (b) So no arrow ever grows if a certain symmetric matrix has no positive eigenvalue. Which one?
- (c) Take the rows (−1, α) and (0, −2). From which α on is there a start that grows at first?
- (d) For α = 10 follow the start (0, 1). How long is the arrow at its longest, roughly?
- (e) What can you say when A itself is symmetric?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\lvert \mathbf{x}\rvert^2$$ = $$\mathbf x^{\mathsf T}\mathbf x$$. By the product rule the derivative is $$(A\mathbf x)^{\mathsf T}\mathbf x + \mathbf x^{\mathsf T}A\mathbf x = \mathbf x^{\mathsf T}A^{\mathsf T}\mathbf x + \mathbf x^{\mathsf T}A\mathbf x$$.

(b) H = ½(A + Aᵀ). The derivative of $$\lvert \mathbf{x}\rvert^2$$ is 2$$\mathbf x^{\mathsf T}H\mathbf x$$, and this is at most twice the largest eigenvalue of H times $$\lvert \mathbf{x}\rvert^2$$ (lesson 12.14).

(c) H has the rows (−1, α/2) and (α/2, −2). The trace is negative, so there is a positive eigenvalue exactly when the determinant is negative: 2 − α²/4 < 0, so α > √8 = 2.83. (For negative α the same with $$\lvert α\rvert$$.)

(d) $$y = e^{-2t}$$ and $$x = 10(e^{-t} - e^{-2t})$$. x is largest at t = ln 2 = 0.69, and there x = 2.5 and y = 0.25. So about 2.5 times the start.

(e) Then H = A. If the eigenvalues are negative, *every arrow gets shorter from the first moment on.* No hump is possible.

**Check.** In (d) the first moment: x′ = 10 and y′ = −2 from (0, 1). The length begins to change by the part along the arrow, −2. It even falls at first, for (0, 1) is not the worst start. The worst one lies about halfway between the axes.

**Answer:** (a) as shown. (b) ½(A + Aᵀ). (c) From $$\lvert α\rvert$$ > 2.83 on. (d) About 2.5. (e) There is no hump.

</details>

## In a paper

Cleve Moler and Charles Van Loan, "Nineteen Dubious Ways to Compute the Exponential of a Matrix, Twenty-Five Years Later", *SIAM Review* 45, number 1 (2003). The first version is from 1978. At the same time the first MATLAB was being written, by Moler.

**The task.** The formula $$\mathbf x(t) = e^{tA}\mathbf x_0$$ is short. But how does a machine work it out? The authors went through what people had proposed: series, small steps, eigenvectors, polynomials, Laplace transforms, splitting. Their verdict stands in the summary: "… some of the methods are preferable to others, but that none are completely satisfactory."

**The idea.** A formula can be right and still be a bad recipe. The authors ask of each method what it does with a computer that keeps only a certain number of digits. They choose examples that make it look as bad as possible. *You learn a method by the cases that break it.*

Method 1 is the definition: add up the series until nothing changes any more. About it they say that it "… is known to be unsatisfactory even in the scalar case". So start with one number.

**Count along.** Take $$e^{-5}$$ and four significant digits, as on a cheap calculator. The terms are

| k | term | k | term |
| --- | --- | --- | --- |
| 0 | 1.000 | 6 | 21.70 |
| 1 | −5.000 | 7 | −15.50 |
| 2 | 12.50 | 8 | 9.688 |
| 3 | −20.83 | 9 | −5.382 |
| 4 | 26.04 | 10 | 2.691 |
| 5 | −26.04 | 11 | −1.223 |

{% include figure.html name="sy-terms" caption="The terms of the series, up and down, and what is left when they have cancelled." %}

and so on, down to nothing. The sum of all of them is 0.00999. The true value is 0.00674. *It is wrong by half, although each term is right to four digits.*

**Work it.** (a) How large can the rounding error of a single term like 26.04 be? Compare it with the result. (b) Find $$e^{-5}$$ from the same series in a better way, with the same four digits. (c) Would more terms help?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Up to 0.005. That is nearly as large as the whole result. The terms are thousands of times larger than what is left when they have cancelled. *Whoever wants to weigh the captain by weighing the ship with and without him needs a very good scale.*

(b) Work out $$e^{5}$$, where all terms are positive. Nothing cancels, and the sum is 148.4. Then $$1/148.4 = 0.00674$$, and these three digits are right. (With four digits it is 0.006739 in place of 0.006738, so only the last one is off by 1.)

(c) No. The later terms are tiny. The damage was done by the large ones.

</details>

**Now the matrix.** The paper takes the rows (−49, 24) and (−64, 31). The computer, an IBM 370, was told to use its short numbers, with about six digits. The series stopped after 59 terms, and the answer was

$$\begin{pmatrix} -22.25880 & -1.432766 \\ -61.49931 & -3.474280 \end{pmatrix} \quad\text{in place of}$$

$$\begin{pmatrix} -0.735759 & 0.551819 \\ -1.471518 & 1.103638 \end{pmatrix}$$

"The computed approximation even has the wrong sign in two components."

**Work it.** (a) Find the eigenvalues and eigenvectors of this matrix. (b) Get the true answer by hand. (c) The authors say that A¹⁶/16! and A¹⁷/17! have entries between 10⁶ and 10⁷, with opposite signs. Check it. How large is then the rounding error with six digits?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Trace −18, determinant −49 · 31 + 24 · 64 = 17. So λ² + 18λ + 17 = 0: λ = −1 and −17. For −1: −48x + 24y = 0, so (1, 2). For −17: −32x + 24y = 0, so (3, 4).

(b) P has the columns (1, 2) and (3, 4), with the determinant −2. The inverse has the rows (−2, 1.5) and (1, −0.5). $$e^{-17}$$ is 0.00000004, so leave it out. What remains is $$e^{-1}$$ times the column (1, 2) times the row (−2, 1.5):

$$\begin{aligned} &0.367879\begin{pmatrix} -2 & 1.5 \\ -4 & 3 \end{pmatrix} \\[6pt] &\quad = \begin{pmatrix} -0.735759 & 0.551819 \\ -1.471518 & 1.103638 \end{pmatrix} \end{aligned}$$

(c) The part with −17 is 17¹⁶/16! times the column (3, 4) times the row (1, −0.5). And 17¹⁶/16! is 2.33 million. So the entries are 7.0, −3.5, 9.3 and −4.7 million. The next power has the factor −17/17 = −1: the same numbers with the opposite sign. They cancel completely. But six digits of 9.3 million mean an error of several units. *The answer is about 1, and the error is many times larger.* So the printed answer consists of rounding errors.

</details>

**The way out.** Method 3 is called scaling and squaring. $$e^{A} = (e^{A/32})^{32}$$. For the small matrix A/32 a few terms are enough, and none of them is large. Then square five times.

**Work it.** Find $$e^{-17}$$ in this way with four digits. The true value is $$4.140 \cdot 10^{-8}$$.

<details class="check" markdown="1">
<summary>Solution</summary>

17/32 = 0.5313. The terms are 1 − 0.5313 + 0.1411 − 0.0250 + 0.0033 − 0.0004 = 0.5877 (with more digits 0.5879). Square 0.5877 five times: 0.3454, 0.1193, 0.01423, 0.0002025, $$4.101 \cdot 10^{-8}$$. *This is wrong by 1 per cent*, with a pencil, where the plain series would have terms of 2 million.

Where does the 1 per cent come from? The 0.5877 was wrong by only 3 parts in 10,000. But each squaring doubles a relative error (lesson 9.9), and five squarings make it 32 times as large. That is the price of this way. So one halves as often as the series needs it, and not more often.

</details>

**What came out.** This method, in a more careful form, is what MATLAB uses to this day under the name `expm`, and many other programs too. In the later edition the authors count twenty methods. The new one, for very large matrices, never writes $$e^{tA}$$ down at all. It only finds what it does to the one start that somebody asks about.

**Read closely.** Three things.

First, the authors say what the example is for: "Of course, this example was constructed to make the method look bad. But it is important to understand the source of the error." *A paper that says so openly can be trusted more, and not less.*

Second, a claim that you can test. With long numbers of 16 digits, they write, the result would be accurate "… to about nine decimal places". The largest entries are near 10⁷, and sixteen digits below that is 10⁻⁹. When we ran the series with 16 digits, the largest error was 0.000000006. So it is eight or nine places. And here is the other side of it: *seven of the sixteen digits are gone, and the computer does not say so.*

Third, eigenvalues in the left half are not the whole story. The authors show the size of $$e^{tA}$$ for a Boeing 767, whose flutter a program had made just stable, by choosing four numbers in the controller. All eigenvalues have negative real parts. And yet the curve climbs to almost 100,000 before it falls: "… initial transients are greatly magnified before they eventually die out." *It is the chain of orders of Example 3, in the sky.*

**Four things for a reader.**

1. When a paper writes $$e^{At}$$, read "the map from the state now to the state t later". You need no more in most places.
2. Ask with each "stable": are only the eigenvalues meant, or also what happens on the way?
3. Look for the largest number that appears *on the way* to a result. It sets the error, and not the size of the result.
4. A list of methods with a word like "dubious" in the title is a gift. It shows where the ice is thin.

## In code

Optional. Nothing later depends on it.

The program has both ways, the plain series and the one by halving and squaring, each with as many digits as you like. First it gives the patient five doses. Then it repeats the paper's experiment.

```python
import math


def times(A, B):
    """The product of two square matrices, given as lists of rows."""
    n = range(len(A))
    return [[sum(A[i][k] * B[k][j] for k in n) for j in n] for i in n]


def scaled(A, factor):
    return [[factor * entry for entry in row] for row in A]


def cut(value, digits):
    """Keep only so many digits, as a small computer does."""
    return float(f"{value:.{digits - 1}e}") if digits else value


def series(A, digits=None, terms=120):
    """I + A + A^2/2! + ... added up term by term, as in the definition."""
    n = range(len(A))
    term = [[float(i == j) for j in n] for i in n]
    total = [row[:] for row in term]
    for k in range(1, terms + 1):
        term = [[cut(v / k, digits) for v in row] for row in times(term, A)]
        total = [[cut(total[i][j] + term[i][j], digits) for j in n]
                 for i in n]
    return total


def exponential(A, digits=None):
    """Make A small by halving, use the series, then square again."""
    largest = max(sum(abs(v) for v in row) for row in A)
    halvings = max(0, math.ceil(math.log2(largest)) + 1) if largest else 0
    E = series(scaled(A, 0.5 ** halvings), digits, terms=14)
    for _ in range(halvings):
        E = [[cut(v, digits) for v in row] for row in times(E, E)]
    return E


def move(E, state):
    return [sum(e * s for e, s in zip(row, state)) for row in E]


BODY = [[-0.21, 0.05], [0.16, -0.05]]   # blood and muscles, per minute

if __name__ == "__main__":
    print("each dose is given at the moment of waking")
    second = exponential(scaled(BODY, 1 / 60))
    state = [0.0, 0.0]
    for dose in range(1, 6):
        state[0] += 100
        seconds = 0
        while state[0] > 30:
            state = move(second, state)
            seconds += 1
        print(f"  dose {dose}: sleeps {seconds / 60:5.1f} min,"
              f" then {state[1]:6.1f} in the muscles")

    dubious = [[-49, 24], [-64, 31]]
    print("the matrix of the paper, upper row of the answer")
    for digits in (6, 8, 12, None):
        plain = series(dubious, digits)[0]
        better = exponential(dubious, digits)[0]
        name = f"{digits} digits" if digits else "all digits"
        print(f"  {name:10}  series {plain[0]:11.6f} {plain[1]:11.6f}"
              f"   halving {better[0]:9.6f} {better[1]:9.6f}")
```

It prints:

```text
each dose is given at the moment of waking
  dose 1: sleeps   7.0 min, then   50.6 in the muscles
  dose 2: sleeps  15.0 min, then  109.0 in the muscles
  dose 3: sleeps  39.2 min, then  120.0 in the muscles
  dose 4: sleeps  44.2 min, then  120.0 in the muscles
  dose 5: sleeps  44.2 min, then  120.0 in the muscles
the matrix of the paper, upper row of the answer
  6 digits    series   -5.314350    5.465300   halving -0.734454  0.550818
  8 digits    series   -0.908836    0.724131   halving -0.735802  0.551852
  12 digits   series   -0.735755    0.551813   halving -0.735759  0.551819
  all digits  series   -0.735759    0.551819   halving -0.735759  0.551819
```

From the fourth dose on each sleep is equally long. In 44 minutes the body breaks down just as much as one dose brings in. And look at the lower part: with six digits the series gives nonsense, though not the same nonsense as in the paper, for another machine rounds in other places. The way by halving is wrong by 2 parts in 1,000 with six digits, and right in every printed digit with twelve.

**Your turn.** Go back to the chain of orders. Build the matrix for any number of links and any factor, and find the peak of the last link. For which factors does a longer chain make the wave larger, and for which smaller?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def chain(links, factor):
    """Each link orders 'factor' times what the one before it orders."""
    return [[-1.0 if i == j else float(factor) if i == j + 1 else 0.0
             for j in range(links)] for i in range(links)]


for factor in (1, 1.5, 2):
    peaks = []
    for links in (3, 5, 7):
        step = exponential(scaled(chain(links, factor), 0.05))
        state = [100.0] + [0.0] * (links - 1)
        best = 0.0
        for _ in range(300):
            best = max(best, state[-1])
            state = move(step, state)
        peaks.append(best)
    text = "  ".join(f"{p:6.0f}" for p in peaks)
    print(f"factor {factor:3}: peak of link 3, 5, 7: {text}")
```

It prints:

```text
factor   1: peak of link 3, 5, 7:     27      20      16
factor 1.5: peak of link 3, 5, 7:     61      99     183
factor   2: peak of link 3, 5, 7:    108     313    1028
```

With the factor 1 each link softens the wave. With 1.5 it grows from link to link, and with 2 it explodes. The eigenvalues are −1 in all nine cases. *They cannot tell a harmless chain from a dangerous one.*

And in general? Put a factor f in place of the 2 in Example 3. After k steps up the chain the peak is

$$100\,\frac{(fk)^k}{k!}\,e^{-k} \approx 100\,\frac{f^k}{\sqrt{2\pi k}}$$

by Stirling's formula (lesson 11.8). So with *every* factor above 1 the wave grows in the end, if the chain is long enough. With 1.1 it first gets smaller, down to 28 at the sixth link. At the 21st link it is 60, and at the 41st it is 285. Three links are not enough to see this. Only with a factor of 1 or less is every longer chain calmer.

</details>
