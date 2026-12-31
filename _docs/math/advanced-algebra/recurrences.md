---
title: "Recurrences"
description: "How to get from a rule for the next term to a formula for any term. You learn to unroll a rule of the kind 'multiply and add', to find its fixed point and measure from there, to say whether a sequence settles or runs away and how long it takes, to handle an added amount that changes and rules that halve a problem, and to solve a rule that looks two steps back."
level: Intermediate
time: 150 min
math: true
prereqs:
  - /math/advanced-algebra/induction/
  - /math/advanced-algebra/arithmetic-and-geometric-sequences/
  - /math/exponentials-and-logarithms/exponential-and-logarithmic-equations/
next:
  - /math/advanced-algebra/counting/
---

## The problem

A bank lends 200,000 dollars. Every month it adds 0.5% interest to what is still owed, and then the borrower pays 1,200 dollars. Write $$B_n$$ for the balance after n months.

$$B_0 = 200{,}000 \qquad B_{n+1} = 1.005\,B_n - 1200$$

Lesson 2.1 read a line like this aloud. Now the question is where it leads. How long does it take to pay off the loan?

The rule gives the balance month by month.

| Month | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| Balance in dollars | 200,000 | 199,800 | 199,599 | 199,397 |

Here are two quick guesses. "At 1,200 a month, 200,000 dollars take about 167 months, which is 14 years." That forgets the interest. "The balance falls by about 200 a month, so it takes 1,000 months, which is 83 years." That forgets that the fall speeds up. The true answer is 360 months, 30 years, and neither guess is anywhere near it.

You could run the rule 360 times, and a spreadsheet does that in a moment. But then come the next questions. What payment clears the loan in 20 years? What happens with 1,000 dollars a month? Each one needs a new run and some trial and error. A formula for $$B_n$$ answers all of them at once.

**How do you get from a rule for the next term to a formula for any term?**

## Building the idea

### Step 1: A rule, a start and a formula

A rule that makes each term of a sequence from the term before it is called a **recurrence**. Lesson 5.2 called it a step rule. Together with a starting value, the **initial value**, it fixes the whole sequence. A formula that gives term n directly, without the terms before it, is called a **closed form**.

Lesson 5.2 found the closed form for two recurrences.

| Recurrence | Closed form | Name |
| --- | --- | --- |
| $$a_{n+1} = a_n + d$$ | $$a_n = a_0 + n\,d$$ | arithmetic |
| $$a_{n+1} = r\,a_n$$ | $$a_n = a_0\,r^n$$ | geometric |

One thing is different from lesson 5.2. There a sequence began with $$a_1$$. In this lesson it begins with $$a_0$$, so that $$a_n$$ is the value after n steps, and the exponent in the closed form is n and not $$n - 1$$.

The loan does both things at once. It multiplies by 1.005 and it adds −1200. The general rule of this kind is

$$a_{n+1} = r\,a_n + d$$

Call it "multiply and add". Its full name is a linear recurrence of first order: "first order" because it looks one step back, and "linear" because the next term, drawn against this term, is a straight line. It is one of the most common rules there is. Loans and savings follow it, and so do the medicine of lesson 5.2 with $$r = 0.6$$ and $$d = 200$$, a cup that cools, a stock of fish with a yearly catch, and the averages that programs keep of their measurements.

### Step 2: Unroll it

Apply the rule a few times, and do not work the numbers out. Keep r and d as letters, and watch the shape.

$$\begin{aligned} a_1 &= r\,a_0 + d \\[4pt] a_2 &= r\,(r\,a_0 + d) + d = r^2 a_0 + r\,d + d \\[4pt] a_3 &= r\,(r^2 a_0 + r\,d + d) + d = r^3 a_0 + r^2 d + r\,d + d \end{aligned}$$

The start has been multiplied by r once in every step. Each d has been multiplied by r once for every step since it came in. So after n steps

$$a_n = r^n a_0 + d\,(1 + r + r^2 + \dots + r^{n-1})$$

The bracket is a geometric sum, and lesson 5.2 gave its value: $$\tfrac{r^n - 1}{r - 1}$$ for $$r \ne 1$$.

$$a_n = r^n a_0 + d\,\frac{r^n - 1}{r - 1}$$

For the loan, $$r = 1.005$$ and $$d = -1200$$, so $$\tfrac{d}{r - 1} = -240{,}000$$.

$$\begin{aligned} B_n &= 200{,}000 \cdot 1.005^n - 240{,}000\,(1.005^n - 1) \\[4pt] &= 240{,}000 - 40{,}000 \cdot 1.005^n \end{aligned}$$

Test it. For $$n = 1$$ it gives $$240{,}000 - 40{,}200 = 199{,}800$$. For $$n = 2$$, with $$1.005^2 = 1.010025$$, it gives $$240{,}000 - 40{,}401 = 199{,}599$$. Both agree with the table.

The words "so after n steps" covered a pattern that was read off three lines. Lesson 5.5 said what such a pattern is worth: it is a guess. The same lesson gave the cure.

> **Claim.** If $$a_{n+1} = r\,a_n + d$$ with $$r \ne 1$$, then $$a_n = r^n a_0 + d\,\tfrac{r^n - 1}{r - 1}$$ for every $$n \ge 0$$.
>
> **Proof**, by induction on n.
>
> *Base case.* For $$n = 0$$ the formula gives $$a_0 + d \cdot 0 = a_0$$.
>
> *Step.* Assume the formula for k. The rule makes the next term, and the hypothesis goes in for $$a_k$$:
>
> $$\begin{aligned} a_{k+1} = r\,a_k + d &= r^{k+1} a_0 + d\,\frac{r^{k+1} - r}{r - 1} \\[4pt] &\quad {} + d\,\frac{r - 1}{r - 1} \\[4pt] &= r^{k+1} a_0 + d\,\frac{r^{k+1} - 1}{r - 1} \end{aligned}$$
>
> That is the formula for $$k + 1$$. ∎

Unroll to find the formula, and use induction to be sure of it. The two work as a pair throughout this lesson. The proof is short for a reason: the recurrence itself is the step from k to $$k + 1$$.

### Step 3: The value that stays put

The formula for the loan contains the number 240,000. What is it?

Ask a different question. Is there a balance that the rule leaves unchanged?

$$\begin{aligned} &B = 1.005\,B - 1200 \\[4pt] &\text{so}\quad 0.005\,B = 1200 \\[4pt] &\text{so}\quad B = 240{,}000 \end{aligned}$$

With 240,000 dollars owed, a month's interest is exactly 1,200 dollars. The payment covers the interest and nothing else, and the balance never moves.

A value that a rule sends to itself is called a **fixed point** of the rule. For "multiply and add" it is the solution of $$a^* = r\,a^* + d$$:

$$a^* = \frac{d}{1 - r} \qquad (r \ne 1)$$

Now comes the move that carries the whole lesson. Write the rule, write the equation of the fixed point under it, and subtract.

$$\begin{aligned} a_{n+1} &= r\,a_n + d \\[4pt] a^* &= r\,a^* + d \\[4pt] a_{n+1} - a^* &= r\,(a_n - a^*) \end{aligned}$$

The d is gone. The gap between a term and the fixed point is multiplied by r in every step. So the gaps are a geometric sequence, and lesson 5.2 gives term n at once: $$a_n - a^* = r^n\,(a_0 - a^*)$$.

$$a_n = a^* + r^n\,(a_0 - a^*)$$

{% include figure.html name="rec-gap" caption="Measured from the fixed point, the rule only multiplies. Here r is one half, and every step halves the gap." %}

This is the formula of Step 2 in a better order. Put $$\tfrac{d}{r-1} = -a^*$$ into it, and it becomes $$r^n a_0 - a^*(r^n - 1)$$, which is the same thing. The new form is the one to keep, because it says something:

**Measure from the fixed point, and "multiply and add" becomes "multiply".**

For the loan the fixed point is 240,000, and the balance starts 40,000 below it. The gap grows by 0.5% every month. That is the whole story of the loan, in one line: $$B_n = 240{,}000 - 40{,}000 \cdot 1.005^n$$.

{% include figure.html name="rec-loan" caption="The balance of the loan. The gap to the level of 240,000 grows by the same percentage every month, so the balance falls slowly for years and fast at the end." %}

### Step 4: How long it takes

The loan is paid off when the gap has grown from 40,000 to 240,000.

$$\begin{aligned} &40{,}000 \cdot 1.005^n = 240{,}000 \\[4pt] &\text{so}\quad 1.005^n = 6 \\[4pt] &\quad \text{so}\qquad n = \frac{\ln 6}{\ln 1.005} \approx 359.2 \end{aligned}$$

The last step is lesson 4.5. So after 359 payments a small rest is left, and payment 360 is the last one. The formula gives the rest: $$B_{359} \approx 295.51$$ dollars. With a month's interest the last payment is 296.99 dollars. In all the borrower pays $$359 \cdot 1200 + 296.99 = 431{,}096.99$$ dollars for a loan of 200,000.

The picture shows why both guesses failed. A gap that grows by a fixed percentage grows slowly while it is small. After 10 years the borrower still owes 167,224 dollars, and after 20 years 107,592 dollars, more than half. The last ten years do the rest.

The formula answers the other questions too. A payment of P dollars has the fixed point $$\tfrac{P}{0.005} = 200\,P$$, and the loan is paid off when $$1.005^n$$ equals the fixed point divided by the gap at the start.

| Payment | Fixed point | Gap at the start | Paid off after |
| --- | --- | --- | --- |
| 990 | 198,000 | 2,000 above | never: the balance grows |
| 1,000 | 200,000 | none | never: the balance stays where it is |
| 1,100 | 220,000 | 20,000 below | 481 months, 40 years |
| 1,200 | 240,000 | 40,000 below | 360 months, 30 years |
| 1,500 | 300,000 | 100,000 below | 221 months, 18.4 years |
| 2,000 | 400,000 | 200,000 below | 139 months, 11.6 years |

One hundred dollars more a month, 1,200 in place of 1,100, saves ten years. And the first month's interest, 1,000 dollars, is the dividing line. A payment below it never pays the loan off.

### Step 5: Settle or run away

The gap of the loan grows because r is greater than 1. Now take a rule with r below 1.

A streaming service wins 2,000 new subscribers every month. Every month 5% of its subscribers cancel. With $$S_n$$ for the number of subscribers after n months:

$$S_{n+1} = 0.95\,S_n + 2000$$

The fixed point: $$S = 0.95\,S + 2000$$ gives $$S^* = \tfrac{2000}{0.05} = 40{,}000$$. With 40,000 subscribers, the 5% who leave are exactly the 2,000 who come.

The gap is multiplied by 0.95 every month, so it shrinks: $$S_n = 40{,}000 + 0.95^n\,(S_0 - 40{,}000)$$. A service that starts with 10,000 subscribers goes to 11,500, then 12,925, then 14,279. A service that starts with 70,000, perhaps after buying a rival, goes to 68,500, then 67,075. Both head for 40,000.

{% include figure.html name="rec-subs" caption="Two starting values and one rule. The gap to 40,000 shrinks by 5% every month, from whichever side it starts." %}

The start is forgotten, and the rule alone decides where the sequence ends. That has a practical meaning. Advertising that brings a one-time jump in subscribers changes the start, and its effect fades by 5% a month. To raise the level for good, the service has to change the rule: more new subscribers a month, or fewer who cancel.

So the factor r decides what happens in the long run.

| The factor r | The gap $$r^n (a_0 - a^*)$$ | The sequence |
| --- | --- | --- |
| between 0 and 1 | shrinks and keeps its sign | closes in on $$a^*$$ from one side |
| between −1 and 0 | shrinks and changes sign every step | closes in on $$a^*$$, hopping across it |
| greater than 1 | grows and keeps its sign | runs away from $$a^*$$ |
| less than −1 | grows and changes sign every step | runs away, hopping |
| −1 | keeps its size and changes sign | flips between two values for ever |
| 1 | there is no fixed point, unless d = 0 | arithmetic: a steady climb or fall |

{% include figure.html name="rec-cases" caption="The first eight terms for five factors r. Whether the terms close in on the fixed point depends on r alone, and not on d or on the start." %}

A fixed point that nearby sequences close in on is called **stable**. That is the case when r lies between −1 and 1. A fixed point that they move away from is called **unstable**. The 40,000 subscribers are a stable fixed point. The 240,000 dollars of the loan are an unstable one: a balance a little below it falls faster and faster, and a balance a little above it grows faster and faster.

<div class="callout callout-warn" markdown="1">

**A fixed point is where a sequence can rest. It is where the sequence ends up only if r lies between −1 and 1.** Solving $$x = r\,x + d$$ finds the fixed point for any r. Whether the sequence goes there is a second question, and r answers it. Example 3 shows what it costs to skip the second question.

</div>

There is a picture that shows all of this at once. Draw the rule as a function: across goes this term, and up goes the next term. For "multiply and add" that is the straight line $$y = r\,x + d$$ with the slope r (lesson 1.6). Draw the diagonal $$y = x$$ as well. Where the two cross, the next term equals this term: that is the fixed point.

Now start on the horizontal axis at $$a_0$$. Go up to the line of the rule. The height is $$a_1$$. Go across to the diagonal, which turns that height into a position on the horizontal axis. Go up or down to the rule again: the height is $$a_2$$. And so on.

{% include figure.html name="rec-cobweb" caption="The staircase between the rule and the diagonal. A rule that is flatter than the diagonal pulls the steps in. A rule that is steeper pushes them out." %}

The paper lab of this stage uses the same staircase for a rule that is a curve and not a straight line.

### Step 6: When the added amount changes

So far the added amount d was the same in every step. Often it is not. There are two cases.

**The factor is 1, and the added amount changes:** $$a_{n+1} = a_n + f(n)$$. Unrolling gives a sum:

$$a_n = a_0 + f(0) + f(1) + \dots + f(n - 1)$$

Lesson 5.3 is the toolbox for such sums. The lines of lesson 5.5 were a case of it: line number $$n + 1$$ adds $$n + 1$$ regions, so $$R_{n+1} = R_n + (n + 1)$$ with $$R_0 = 1$$, and $$R_n = 1 + (1 + 2 + \dots + n) = 1 + \tfrac{n(n+1)}{2}$$.

**The factor is not 1, and the added amount changes:** $$a_{n+1} = r\,a_n + f(n)$$. Here is a trick that turns this case into the first one. Divide the rule by $$r^{n+1}$$.

$$\frac{a_{n+1}}{r^{n+1}} = \frac{a_n}{r^n} + \frac{f(n)}{r^{n+1}}$$

Write $$b_n$$ for $$\tfrac{a_n}{r^n}$$. Then the rule reads $$b_{n+1} = b_n + \tfrac{f(n)}{r^{n+1}}$$, and that is the first case. Measure every term in units of $$r^n$$, and the multiplying disappears.

An example. A saver pays into an account at the end of every year. The first payment is 2,000 dollars, and every payment is 3% larger than the one before, as her salary grows. The account pays 5% interest a year. With $$S_n$$ for the balance straight after payment number n:

$$S_0 = 0 \qquad S_{n+1} = 1.05\,S_n + 2000 \cdot 1.03^n$$

Divide by $$1.05^{n+1}$$ and write $$b_n = \tfrac{S_n}{1.05^n}$$ and $$q = \tfrac{1.03}{1.05}$$.

$$b_{n+1} = b_n + \frac{2000}{1.05}\,q^n$$

Now $$b_n$$ is a geometric sum (lesson 5.2), and $$1 - q = \tfrac{0.02}{1.05}$$:

$$\begin{aligned} b_n &= \frac{2000}{1.05}\,(1 + q + \dots + q^{n-1}) \\[4pt] &= \frac{2000}{1.05} \cdot \frac{1 - q^n}{1 - q} \\[4pt] &= 100{,}000\,(1 - q^n) \end{aligned}$$

Multiply by $$1.05^n$$ to come back to dollars. Since $$1.05^n q^n = 1.03^n$$:

$$S_n = 100{,}000\,(1.05^n - 1.03^n)$$

Test it. For $$n = 1$$ it gives $$100{,}000 \cdot 0.02 = 2{,}000$$. For $$n = 2$$ it gives $$100{,}000\,(1.1025 - 1.0609) = 4{,}160$$, and the rule gives $$1.05 \cdot 2000 + 2060 = 4{,}160$$. After 30 payments the balance is $$100{,}000\,(4.32194 - 2.42726) = 189{,}468$$ dollars.

The same steps with letters give a formula that covers every added amount of the kind $$c\,s^n$$:

$$\begin{aligned} &\text{if}\quad a_{n+1} = r\,a_n + c\,s^n \\[4pt] &\text{with}\quad r \ne s, \\[4pt] &\text{then}\quad a_n = r^n a_0 + c\,\frac{r^n - s^n}{r - s} \end{aligned}$$

With $$s = 1$$ it is the formula of Step 2. For $$r = s$$ it would divide by zero. That case is easier: divide the rule by $$r^{n+1}$$ as before, and the added amount becomes the same number $$\tfrac cr$$ in every step, so $$\tfrac{a_n}{r^n}$$ climbs evenly. The sorting method of Step 7 is of this kind.

### Step 7: Rules that halve the problem

Many methods solve a problem by cutting it in half. Their cost then follows a rule in which $$\tfrac n2$$ stands where $$n - 1$$ stood before.

The halving search of lesson 5.5 makes one comparison and goes on with a list half as long. If $$C(n)$$ is the number of comparisons for n names, then $$C(n) = C\!\left(\tfrac n2\right) + 1$$.

A well-known way of sorting works like this. Cut the list in halves, sort each half in the same way, and merge the two sorted halves into one sorted list. Merging takes at most n comparisons, because each comparison puts one name in its final place. Count the full n every time, so that the result is never too low. If $$T(n)$$ is this count for n names, then

$$T(n) = 2\,T\!\left(\tfrac n2\right) + n \qquad T(1) = 0$$

These are not rules for "the next term". But let n be a power of 2, $$n = 2^m$$, and number the terms by m: write $$t_m$$ for $$T(2^m)$$. Half of $$2^m$$ is $$2^{m-1}$$, so "half the size" becomes "the term before".

The search: $$c_m = c_{m-1} + 1$$, so $$c_m = c_0 + m$$. Since $$m = \log_2 n$$, the search takes $$C(1) + \log_2 n$$ comparisons.

The sorting: $$t_m = 2\,t_{m-1} + 2^m$$. The factor is 2 and the added amount changes, so divide by $$2^m$$, as in Step 6.

$$\frac{t_m}{2^m} = \frac{t_{m-1}}{2^{m-1}} + 1$$

In units of $$2^m$$ the sequence climbs by 1 in every step, from $$t_0 = 0$$. So $$\tfrac{t_m}{2^m} = m$$, and

$$t_m = m \cdot 2^m \qquad\text{which is}\qquad T(n) = n \log_2 n$$

{% include figure.html name="rec-tree" caption="The same count as a picture. Every row of the tree needs n comparisons for its merging, and halving n down to 1 makes log₂ n rows." %}

For $$n = 2^{20} = 1{,}048{,}576$$ names this is at most $$20 \cdot 1{,}048{,}576 \approx 21$$ million comparisons. Sorting by insertion, in the worst case of lesson 5.3, needs $$\tfrac{n(n-1)}{2} \approx 5.5 \times 10^{11}$$ moves. That is about 26,000 times as many.

The step from n to m is a change of variable, like the logarithmic scale of lesson 4.7. It turns "halve" into "go one step back", and then the tools of this lesson apply.

### Step 8: Rules that look two steps back

In how many ways can you climb n stairs, if every stride takes one stair or two? Call the number $$W_n$$. One stair can be climbed in 1 way. Two stairs can be climbed in 2 ways: two short strides, or one long one.

For n stairs, look at the last stride. If it was short, the $$n - 1$$ stairs before it were climbed in one of $$W_{n-1}$$ ways. If it was long, the $$n - 2$$ stairs before it were climbed in one of $$W_{n-2}$$ ways.

$$W_n = W_{n-1} + W_{n-2}$$

{% include figure.html name="rec-stairs" caption="The five ways to climb four stairs, sorted by the last stride." %}

So the numbers run 1, 2, 3, 5, 8, 13, 21, and each is the sum of the two before it. They are the **Fibonacci numbers**, named after Leonardo of Pisa, called Fibonacci, who met them in 1202 in a puzzle about rabbits. The usual numbering starts two places earlier:

$$F_0 = 0 \qquad F_1 = 1 \qquad F_{n+2} = F_{n+1} + F_n$$

| n | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $$F_n$$ | 0 | 1 | 1 | 2 | 3 | 5 | 8 | 13 | 21 | 34 | 55 |

The stairs are $$W_n = F_{n+1}$$.

Unrolling shows no pattern here. A different idea helps. The sequences that kept their shape under the rules of this lesson were geometric. So try one: is there a number x for which $$a_n = x^n$$ obeys the rule?

$$x^{n+2} = x^{n+1} + x^n \qquad\text{divide by } x^n\text{:}\qquad x^2 = x + 1$$

This is a quadratic equation, and lesson 1.8 solves it:

$$\begin{aligned} &x = \frac{1 \pm \sqrt5}{2} \\[4pt] &\text{that is}\quad \varphi \approx 1.618 \quad\text{and}\quad \psi \approx -0.618 \end{aligned}$$

So $$\varphi^n$$ obeys the rule, and so does $$\psi^n$$. Neither has the right start. But this rule only adds earlier terms, and nothing of its own. So if two sequences obey it, you can add their two lines, $$a_{n+2} = a_{n+1} + a_n$$ and $$b_{n+2} = b_{n+1} + b_n$$, and the sum of the sequences obeys it too. In the same way you can multiply a line by any number. (With an added amount d this fails: the sum of two sequences would need 2d.) So every sequence $$A\,\varphi^n + B\,\psi^n$$ obeys it, and the two numbers A and B are free to fit the two starting values.

$$\begin{aligned} &F_0 = 0: \quad A + B = 0 \\[4pt] &F_1 = 1: \quad A\,\varphi + B\,\psi = 1 \end{aligned}$$

The first gives $$B = -A$$. Then the second reads $$A\,(\varphi - \psi) = 1$$, and $$\varphi - \psi = \sqrt5$$. So $$A = \tfrac{1}{\sqrt5}$$.

$$F_n = \frac{\varphi^n - \psi^n}{\sqrt5}$$

A formula full of $$\sqrt5$$ gives a whole number every time. Test it for $$n = 10$$: $$\tfrac{\varphi^{10}}{\sqrt5} \approx 55.0036$$ and $$\tfrac{\psi^{10}}{\sqrt5} \approx 0.0036$$, and the difference is 55.

Since $$\psi$$ lies between −1 and 1, its powers die away. Even at n = 0, where it is largest, the part $$\tfrac{\psi^n}{\sqrt5}$$ is only $$\tfrac{1}{\sqrt5} \approx 0.447$$, less than one half. So for every n $$F_n$$ is the whole number nearest to $$\tfrac{\varphi^n}{\sqrt5}$$, and in the long run each Fibonacci number is about 1.618 times the one before. The number $$\varphi$$ is called the golden ratio. Problem 11 proves the formula by strong induction.

The method was: try $$x^n$$, solve the equation for x, combine the solutions, fit the starting values. It works for every rule $$a_{n+2} = p\,a_{n+1} + q\,a_n$$ whose quadratic equation has two different solutions. Stage 15 uses the same idea, with $$e^{\lambda t}$$ in place of $$x^n$$, to solve the equations of things that swing.

## Why it works

Why does "multiply and add" always come down to a geometric sequence?

Take two sequences that obey the same rule $$a_{n+1} = r\,a_n + d$$ from different starts, and subtract one from the other, term by term. The difference obeys $$u_{n+1} = r\,u_n$$, because the d cancels. So any two solutions of the rule differ by a geometric sequence. One solution is easy to find: the sequence that sits at the fixed point for ever. So every solution is the fixed point plus a geometric sequence, and that is the formula of Step 3. It also shows why the starting value matters only through its gap to the fixed point.

"One solution of the full rule, plus every solution of the rule without the added amount": this shape is one of the most used in mathematics. Step 8 leaned on the same linearity when it added $$\varphi^n$$ and $$\psi^n$$. It comes back for systems of equations in Stage 12 and for differential equations in Stage 15.

A recurrence is a function that is used again and again (lesson 3.4): with $$f(x) = r\,x + d$$, the terms are $$a_1 = f(a_0)$$, $$a_2 = f(f(a_0))$$ and so on. A fixed point is a solution of $$f(x) = x$$. The staircase picture works for any function f. The closed forms of this lesson need f to be a straight line. For a curve, the fixed points and the picture are still there, and the formula is not. Problem 12 is such a case.

And the pair "unroll, then induct" has a reason too. Unrolling shows a pattern, and a pattern is a guess. Induction turns it into a fact, and here it does so in two lines, because the recurrence is already the step from k to $$k + 1$$.

<div class="callout callout-tip" markdown="1">

**Rebuild, do not memorise.** Find the value that the rule leaves alone: solve $$x = r\,x + d$$. Measure from there. The gap is multiplied by r in every step, so $$a_n = a^* + r^n (a_0 - a^*)$$. The long-run value, whether the sequence goes there, and how long it takes are all read off this one line.

</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The payment for a given term

The borrower of the opening wants to be free of the loan in 20 years and not in 30. The loan is 200,000 dollars at 0.5% a month, and 20 years are 240 payments.

(a) What must the monthly payment be? (b) What does the shorter term save?

**Asked.** The payment P for which the balance after 240 months is zero. Then the totals paid over 20 years and over 30 years.

**Plan.** Leave P as a letter. The rule is $$B_{n+1} = 1.005\,B_n - P$$. Find its fixed point, write the closed form with the gap, set $$B_{240} = 0$$, and solve for P.

**Work.**

(a) The fixed point: $$B = 1.005\,B - P$$ gives $$B^* = \tfrac{P}{0.005} = 200\,P$$. The closed form:

$$B_n = 200\,P + 1.005^n\,(200{,}000 - 200\,P)$$

With $$1.005^{240} \approx 3.3102$$, the condition $$B_{240} = 0$$ reads

$$200\,P + 3.3102\,(200{,}000 - 200\,P) = 0$$

Collect the terms with P: $$\;200\,P\,(3.3102 - 1) = 3.3102 \cdot 200{,}000$$.

$$P = \frac{3.3102 \cdot 1000}{2.3102} \approx 1{,}432.86$$

(b) Over 20 years the borrower pays $$240 \cdot 1{,}432.86 \approx 343{,}886$$ dollars. Over 30 years it was 431,097 dollars (Step 4). The shorter term saves about 87,200 dollars. It costs 232.86 dollars more a month.

**Close.** Three checks.

The payment has to be above 1,000 dollars, the first month's interest. It is.

The gap: the fixed point is $$200 \cdot 1{,}432.86 = 286{,}572$$, so the loan starts 86,572 below it. After 240 months the gap is $$3.3102 \cdot 86{,}572 \approx 286{,}572$$. The gap has reached the fixed point, and the balance is zero.

The same steps with letters, for a loan L, a monthly rate i and N payments, give

$$P = \frac{i\,L\,(1 + i)^N}{(1 + i)^N - 1}$$

This is the formula that banks use. For a very large N the fraction $$\tfrac{(1+i)^N}{(1+i)^N - 1}$$ is close to 1, and P is close to $$i\,L$$: a loan that runs for ever pays only its interest. That is the scholarship of lesson 5.4, seen from the other side.

**Answer:** (a) 1,432.86 dollars a month. (b) About 343,900 dollars in all, against 431,100 dollars over 30 years: a saving of about 87,200 dollars.

### Example 2: A lake, in two phases

A factory lets 6 tonnes of a pollutant into a lake every year. The river that flows through the lake carries away 20% of what is in the lake each year. The lake was clean when the factory opened. After 10 years the factory is closed.

(a) How much of the pollutant was in the lake when the factory closed, and where was the amount heading? (b) The lake counts as clean below 3 tonnes. How many years after the closing is that?

**Asked.** The amount after 10 years, the long-run amount if the factory had stayed, and the number of years of the second phase.

**Plan.** Two phases mean two rules. Solve the first rule from a clean lake. Its value after 10 years is the start of the second phase. Solve the second rule, and find the first year in which it is below 3.

**Work.**

<details class="check" markdown="1">
<summary>Your move: write the rule for the years with the factory, and find its fixed point and its closed form. Then open.</summary>

Write $$P_n$$ for the tonnes in the lake after n years. In a year 80% of the old amount stays, and 6 tonnes come in.

$$P_0 = 0 \qquad P_{n+1} = 0.8\,P_n + 6$$

The fixed point: $$P = 0.8\,P + 6$$ gives $$P^* = \tfrac{6}{0.2} = 30$$. The lake starts 30 below it.

$$P_n = 30 - 30 \cdot 0.8^n$$

The first years: 6, then 10.8, then 14.64, as the rule gives them.

</details>

<details class="check" markdown="1">
<summary>Your move: answer (a). Then open.</summary>

$$0.8^{10} \approx 0.1074$$, so $$P_{10} = 30\,(1 - 0.1074) \approx 26.78$$ tonnes.

The factor 0.8 lies between 0 and 1, so the fixed point is stable. The amount was heading for 30 tonnes, from below, and it would never have passed them. At 30 tonnes the river carries away exactly the 6 tonnes that come in.

</details>

<details class="check" markdown="1">
<summary>Your move: write the rule for the years after the closing and answer (b). Then open.</summary>

Nothing comes in any more. Count the years afresh from the closing, with $$Q_m$$ for the amount m years after it.

$$\begin{aligned} &Q_0 = 26.78 \\[4pt] &Q_{m+1} = 0.8\,Q_m \\[4pt] &\text{so}\quad Q_m = 26.78 \cdot 0.8^m \end{aligned}$$

The new fixed point is 0. The amount is below 3 tonnes when

$$\begin{aligned} &0.8^m < \frac{3}{26.78} \approx 0.1120 \\[4pt] &\text{so}\quad m > \frac{\ln 0.1120}{\ln 0.8} \approx 9.81 \end{aligned}$$

Dividing by $$\ln 0.8$$ turns the inequality round, because that logarithm is negative. So it takes 10 years.

</details>

{% include figure.html name="rec-lake" caption="Two rules, one after the other. The value at the end of the first phase is the start of the second." %}

**Close.** Check the two years on each side: $$Q_9 = 26.78 \cdot 0.8^9 \approx 3.59$$ is still above 3, and $$Q_{10} \approx 2.88$$ is below.

It took 10 years to fill the lake and 10 years to clean it. That is no accident. In both phases the gap to the fixed point shrinks by the same factor 0.8 a year, and each phase had to bring the gap down to about a tenth.

One more thing can be read off the first formula. If the factory had run for 20 years, the lake would have held $$30\,(1 - 0.8^{20}) \approx 29.65$$ tonnes, hardly more than after 10. Most of the damage is done early.

**Answer:** (a) About 26.8 tonnes, heading for 30 tonnes. (b) 10 years after the closing.

### Example 3: Off the happy path. The catch that looked safe

The fish in a bay increase by 20% a year when they are left alone. A fishing co-operative takes a fixed catch of 100 tonnes at the end of every year. With $$S_n$$ for the stock in tonnes after n years:

$$S_{n+1} = 1.2\,S_n - 100$$

The manager reasons: "The fixed point is 500 tonnes. We have 480 tonnes in the bay now. That is close to 500, so the stock will settle at 500, as the subscribers of Step 5 settled at 40,000. Our catch is safe."

Is the manager right? Say what happens to a stock of 480, of 500 and of 520 tonnes.

Here is the plan. Work it before you open the solution.

**Asked.** Whether the stock goes to 500 tonnes, and what it does from each of the three starts.

**Plan.** Check the fixed point. Then look at r, which says what the gap does. Write the closed form, and follow the three starts. If a stock shrinks, find out when it is gone.

<details class="check" markdown="1">
<summary>Solution</summary>

**Work.** The fixed point: $$S = 1.2\,S - 100$$ gives $$S^* = \tfrac{100}{0.2} = 500$$. That part is right. With 500 tonnes in the bay, a year's increase of 20% is exactly the catch.

The factor is $$r = 1.2$$. It is greater than 1, so the gap grows by 20% a year. The fixed point is unstable.

$$S_n = 500 + 1.2^n\,(S_0 - 500)$$

From 500 tonnes the stock stays at 500.

From 520 tonnes the gap of 20 grows: 524, then 528.8, then 534.6. After 10 years the stock is 624 tonnes, and after 20 years 1,267.

From 480 tonnes the gap of −20 grows as well: 476, then 471.2, then 465.4. After 10 years the stock is 376 tonnes. It is gone when the gap has reached 500:

$$\begin{aligned} &20 \cdot 1.2^n = 500 \\[4pt] &\text{so}\quad 1.2^n = 25 \\[4pt] &\text{so}\quad n = \frac{\ln 25}{\ln 1.2} \approx 17.7 \end{aligned}$$

In year 18 there is not enough left for the catch.

{% include figure.html name="rec-fish" caption="Three starts that differ by 4%. One stays level, one grows, and one is gone in year 18." %}

**The wrong turn.** Taking the fixed point for the place where the sequence ends up. The subscribers had $$r = 0.95$$, and their gap shrank. The fish have $$r = 1.2$$, and their gap grows.

*How to notice:* before you call a fixed point a long-run value, look at r. Or work out three terms and watch the gap: 20, then 24, then 28.8. A gap that grows is leaving.

**Check.** $$S_{17} = 500 - 20 \cdot 1.2^{17} \approx 56$$ tonnes, and the rule would then give $$1.2 \cdot 56 - 100$$, which is negative. So the stock fails in year 18.

The slow start is what makes the mistake dangerous. After 5 years the stock has gone from 480 to 450 tonnes, which looks like a small dip. The fall from 243 tonnes to nothing takes only the last four years.

The model has limits. A stock that grows from 520 without end is not real: a bay holds only so many fish. The falling branch needs no such correction, and it is the one that matters.

What would be safe? A catch of 100 tonnes is matched by the growth only when the stock is at least 500. A rule that takes a share of the stock, say 15% of what is there, gives $$S_{n+1} = 1.2 \cdot 0.85\,S_n = 1.02\,S_n$$. Under that rule the stock grows from every start, large or small. The edge is now in the share and not in the stock: $$1.2\,(1 - c)$$ is above 1 only when the share c is below one sixth. A share of 20% would let every stock shrink.

**Answer:** The manager's fixed point is right, and the conclusion is wrong. The fixed point is unstable. From 480 tonnes the stock shrinks, slowly at first, and it is gone in year 18. From 520 tonnes it would grow, and only a stock of exactly 500 stays level.

</details>

## What people get wrong

- **"The fixed point is where the sequence goes."** Only if r lies between −1 and 1. *How to notice:* look at r before anything else, or work out three terms and see whether the gap shrinks.
- **The exponent is off by one.** $$a_n = a^* + r^n (a_0 - a^*)$$ belongs to a sequence that starts at $$a_0$$. For a sequence that starts at $$a_1$$ the exponent is $$n - 1$$. *How to notice:* put the first index into your formula. It has to give the first term.
- **The numbers are worked out while unrolling.** Then 1.005 times 199,800 becomes 200,799, and no pattern can be seen. *How to notice:* if your third line shows no powers of r, start again with letters.
- **The formula for $$r \ne 1$$ is used for r = 1.** It divides by zero. *How to notice:* a rule that only adds has no fixed point. It is arithmetic, and its closed form is $$a_0 + n\,d$$.
- **An unrolled pattern is taken as proved.** *How to notice:* test the formula against the rule for n = 0, 1 and 2, and then prove it by induction. With the formula in hand the proof is two lines.
- **The order inside one step is mixed up.** "Add the interest, then pay" is $$1.005\,B - P$$. "Pay, then add the interest" is $$1.005\,(B - P)$$. They are different rules with different fixed points. *How to notice:* say in words what happens in one step, in order, before you write the rule.
- **A halving rule is unrolled in n.** In $$T(n) = 2\,T\!\left(\tfrac n2\right) + n$$ the term before n is not $$n - 1$$. *How to notice:* write $$n = 2^m$$ first, and give the sequence in m a name of its own.

## Your turn

Thirteen problems. Each solution is folded. Work the problem first, then open it.

### Warm-up

**1.** Find the closed form and the term $$a_{10}$$. (a) $$a_0 = 3$$ and $$a_{n+1} = 2a_n + 1$$. (b) $$a_0 = 10$$ and $$a_{n+1} = 0.5\,a_n + 4$$. (c) $$a_0 = 5$$ and $$a_{n+1} = a_n + 7$$. (d) $$a_0 = 1$$ and $$a_{n+1} = -a_n + 6$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Fixed point: $$x = 2x + 1$$ gives $$x = -1$$. The start is 4 above it. So $$a_n = -1 + 4 \cdot 2^n$$, and $$a_{10} = 4 \cdot 1024 - 1 = 4095$$.

(b) Fixed point: $$x = 0.5x + 4$$ gives $$x = 8$$. The start is 2 above it. So $$a_n = 8 + 2 \cdot 0.5^n$$, and $$a_{10} = 8 + \tfrac{2}{1024} \approx 8.002$$.

(c) The factor is 1, so there is no fixed point. The sequence is arithmetic: $$a_n = 5 + 7n$$, and $$a_{10} = 75$$.

(d) Fixed point: $$x = -x + 6$$ gives $$x = 3$$. The start is 2 below it. So $$a_n = 3 - 2 \cdot (-1)^n$$. The terms flip between 1 and 5, and $$a_{10} = 1$$.

**Check.** The first terms by the rule and by the formula: (a) 3, 7, 15, 31. (b) 10, 9, 8.5, 8.25. (c) 5, 12, 19. (d) 1, 5, 1, 5.

**Answer:** (a) $$4 \cdot 2^n - 1$$ and 4095. (b) $$8 + 2 \cdot 0.5^n$$ and about 8.002. (c) $$5 + 7n$$ and 75. (d) $$3 - 2\,(-1)^n$$ and 1.

</details>

**2.** For each rule give the fixed point, say whether it is stable, and describe what a sequence that starts at 100 does. (a) $$a_{n+1} = 0.9\,a_n + 5$$. (b) $$a_{n+1} = -0.5\,a_n + 6$$. (c) $$a_{n+1} = 1.1\,a_n - 20$$. (d) $$a_{n+1} = a_n - 3$$. (e) $$a_{n+1} = -a_n + 10$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$x = 0.9x + 5$$ gives 50. Stable, since r = 0.9. From 100 the terms fall towards 50 and stay above it: 95, 90.5, 86.45.

(b) $$x = -0.5x + 6$$ gives 4. Stable, since r = −0.5. The terms hop across 4 and close in: −44, 28, −8, 10, 1.

(c) $$x = 1.1x - 20$$ gives 200. Unstable, since r = 1.1. The start is 100 below the fixed point, and the gap grows by 10% a step: 90, 79, 66.9. The terms fall without end.

(d) The factor is 1 and d is not 0, so there is no fixed point. The terms fall by 3 every step: 97, 94, 91.

(e) $$x = -x + 10$$ gives 5. The factor is −1, so the gap keeps its size and changes its sign. The terms flip between 100 and −90 for ever. The fixed point is neither stable nor unstable in the sense of Step 5: the terms neither close in nor leave.

**Check.** (b) by the formula: $$4 + 96 \cdot (-0.5)^n$$ gives $$4 - 48 = -44$$, then $$4 + 24 = 28$$. (c) by the formula: $$200 - 100 \cdot 1.1^2 = 79$$.

**Answer:** (a) 50, stable, falls towards 50. (b) 4, stable, hops across and closes in. (c) 200, unstable, falls away. (d) No fixed point, a steady fall. (e) 5, and the terms flip between 100 and −90.

</details>

**3.** In a culture dish the number of cells triples every hour. At the end of each hour the laboratory takes two cells out for testing. The dish starts with 2 cells, so $$a_0 = 2$$ and $$a_{n+1} = 3a_n - 2$$.

(a) Work out the first five terms. (b) Find the closed form with the fixed point. (c) Prove it by induction. (d) How many cells are there after 12 hours? (e) What would happen in a dish that starts with 1 cell?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 2, 4, 10, 28, 82.

(b) $$x = 3x - 2$$ gives the fixed point 1. The start is 1 above it, and the gap triples every hour: $$a_n = 1 + 3^n$$.

(c) *Base case.* $$1 + 3^0 = 2 = a_0$$. *Step.* Assume $$a_k = 1 + 3^k$$. Then by the rule

$$a_{k+1} = 3\,(1 + 3^k) - 2 = 3 + 3^{k+1} - 2 = 1 + 3^{k+1}$$

(d) $$a_{12} = 1 + 3^{12} = 531{,}442$$.

(e) One cell becomes three, two are taken out, and one is left. The dish stays at 1 cell for ever: 1 is the fixed point. It is unstable, since r = 3. A dish with 2 cells runs away from it, as (a) shows.

**Check.** The formula for n = 4: $$1 + 81 = 82$$, as in (a).

**Answer:** (b) $$a_n = 3^n + 1$$. (d) 531,442 cells. (e) It stays at 1 cell. The same rule gives a dish that never grows and a dish with half a million cells after 12 hours, and one cell at the start makes the difference.

</details>

**4.** Find the mistake. A sequence starts with $$a_1 = 100$$ and follows $$a_{n+1} = 0.8\,a_n + 10$$. A student writes: "The fixed point is 50. The start is 50 above it. So $$a_n = 50 + 50 \cdot 0.8^n$$, and $$a_{10} \approx 55.37$$."

(a) Test the student's formula on the first term. (b) Correct it, and find $$a_{10}$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) For $$n = 1$$ the formula gives $$50 + 50 \cdot 0.8 = 90$$. The first term is 100. The formula gives every term one place too early: 90 is $$a_2$$.

(b) The fixed point and the gap are right. The mistake is the exponent. The sequence starts at $$a_1$$, so term n has taken $$n - 1$$ steps:

$$a_n = 50 + 50 \cdot 0.8^{\,n-1}$$

Then $$a_{10} = 50 + 50 \cdot 0.8^9 \approx 56.71$$.

*How to notice:* put the first index into the formula. It has to give the first term.

**Check.** $$a_1 = 50 + 50 \cdot 0.8^0 = 100$$, and $$a_2 = 50 + 40 = 90$$, which is $$0.8 \cdot 100 + 10$$.

**Answer:** The exponent must be $$n - 1$$, because the sequence starts at $$a_1$$. Then $$a_{10} \approx 56.71$$, and not 55.37.

</details>

### In the wild

**5.** A city runs a bike-sharing scheme. Every year 25% of the bikes are lost or broken beyond repair, and at the end of every year the city buys 300 new ones.

(a) Write the rule, and find the number of bikes that the scheme settles at. (b) The scheme starts with 2,000 bikes. After how many years is it within 100 bikes of the long-run number? (c) The council wants 2,000 bikes in the long run. How many must the city buy every year?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$F_{n+1} = 0.75\,F_n + 300$$. The fixed point: $$F = 0.75F + 300$$ gives $$F^* = \tfrac{300}{0.25} = 1200$$. It is stable, since r = 0.75.

(b) The start is 800 above the fixed point: $$F_n = 1200 + 800 \cdot 0.75^n$$. The gap is at most 100 when

$$\begin{aligned} &0.75^n \le \frac{100}{800} = 0.125 \\[4pt] &\text{so}\quad n \ge \frac{\ln 0.125}{\ln 0.75} \approx 7.23 \end{aligned}$$

So after 8 years.

(c) The fixed point has to be 2,000. From $$F^* = \tfrac{d}{0.25}$$: $$\;d = 0.25 \cdot 2000 = 500$$ bikes a year. In words: the city has to replace the 25% that a fleet of 2,000 loses.

**Check.** The first years from 2,000: 1,800, then 1,650, then 1,537.5. By the formula, $$F_8 = 1200 + 800 \cdot 0.75^8 \approx 1280$$, within 100, and $$F_7 \approx 1307$$, not yet.

**Answer:** (a) 1,200 bikes. (b) After 8 years. (c) 500 bikes a year. The 2,000 bikes at the start did not last: the long-run number depends on the rule, and not on the start.

</details>

**6.** A pensioner has 300,000 dollars in a fund that pays 0.3% a month. At the end of every month she takes out 2,000 dollars.

(a) Write the rule. Which problem of this lesson is it? (b) How long does the money last? (c) How much could she take out every month for ever? (d) How much can she take out every month if the money is to last exactly 25 years?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$A_{n+1} = 1.003\,A_n - 2000$$ with $$A_0 = 300{,}000$$. It is the loan of the opening with the roles changed: the fund "owes" her 300,000 dollars and pays it back at 2,000 a month.

(b) The fixed point is $$\tfrac{2000}{0.003} \approx 666{,}667$$. The start is 366,667 below it, and the gap grows by 0.3% a month. The money is gone when the gap equals the fixed point:

$$\begin{aligned} &1.003^n = \frac{666{,}667}{366{,}667} \approx 1.8182 \\[4pt] &\text{so}\quad n = \frac{\ln 1.8182}{\ln 1.003} \approx 199.6 \end{aligned}$$

That is 199 full withdrawals and a smaller last one: 200 months, or 16 years and 8 months.

(c) The withdrawal for which 300,000 is the fixed point: $$0.003 \cdot 300{,}000 = 900$$ dollars. She then takes out the interest only.

(d) The formula of Example 1 with $$L = 300{,}000$$, $$i = 0.003$$ and $$N = 300$$. With $$1.003^{300} \approx 2.4563$$:

$$P = \frac{0.003 \cdot 300{,}000 \cdot 2.4563}{1.4563} \approx 1{,}518$$

**Check.** The answers are in the right order: 900 dollars last for ever, 1,518 dollars last 25 years, and 2,000 dollars last less than 17 years. A larger withdrawal must give a shorter time.

**Answer:** (a) The rule of a loan. (b) 200 months. (c) 900 dollars. (d) About 1,518 dollars.

</details>

**7.** A computer on the internet keeps an estimate of how long a message takes to reach the other side and come back. After every new measurement m it updates the estimate s by the rule

$$s_{n+1} = \tfrac78\,s_n + \tfrac18\,m$$

This is the rule that the internet standard for TCP gives for this estimate, with the weight $$\tfrac18$$ (RFC 6298, 2011). Suppose the estimate was 100 milliseconds, and then the route changes, and every measurement from now on is 300 milliseconds.

(a) Find the fixed point. (b) Write the closed form and the first three estimates. (c) After how many measurements is the estimate within 10 milliseconds of 300? (d) Answer (c) for the weight $$\tfrac12$$, that is for $$s_{n+1} = \tfrac12\,s_n + \tfrac12\,m$$. What is the price of the faster rule?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$s = \tfrac78 s + \tfrac18 \cdot 300$$ gives $$\tfrac18 s = \tfrac18 \cdot 300$$, so the fixed point is 300. The estimate heads for the measured value, as an estimate should. It is stable, since $$r = \tfrac78$$.

(b) The start is 200 below the fixed point: $$s_n = 300 - 200 \cdot \left(\tfrac78\right)^n$$. The first three: 125, then 146.9, then 166.0.

(c) The gap is at most 10 when

$$\left(\tfrac78\right)^n \le 0.05 \qquad\text{so}\qquad n \ge \frac{\ln 0.05}{\ln 0.875} \approx 22.4$$

So after 23 measurements.

(d) Now $$s_n = 300 - 200 \cdot 0.5^n$$, and $$0.5^n \le 0.05$$ needs $$n \ge 4.32$$. So after 5 measurements.

The price: with the weight $$\tfrac12$$ a single odd measurement moves the estimate half of the way towards it. The estimate follows real changes quickly, and it follows chance just as quickly. The weight $$\tfrac18$$ moves it only an eighth of the way. A small weight gives a steady estimate that is slow to learn, and a large weight gives a quick one that is nervous.

**Check.** By the rule: $$\tfrac78 \cdot 100 + \tfrac18 \cdot 300 = 87.5 + 37.5 = 125$$. For (c): $$s_{22} \approx 289.4$$ and $$s_{23} \approx 290.7$$.

**Answer:** (a) 300 milliseconds. (b) $$s_n = 300 - 200\,(7/8)^n$$. (c) 23 measurements. (d) 5 measurements, at the price of an estimate that jumps with every odd measurement.

</details>

**8.** Each rule gives the cost of a method that halves its problem. Take $$T(1) = 1$$ and $$n = 2^m$$, and find the closed form in n. Then give $$T(1024)$$.

(a) $$T(n) = T\!\left(\tfrac n2\right) + n$$. (b) $$T(n) = 2\,T\!\left(\tfrac n2\right) + 1$$. (c) $$T(n) = 4\,T\!\left(\tfrac n2\right) + n$$. (d) $$T(n) = 3\,T\!\left(\tfrac n2\right) + n$$.

Rule (c) is what it costs to multiply two numbers of n digits by splitting each into halves and forming the four products of the halves. Rule (d) belongs to a trick that Anatoly Karatsuba found in 1960, which gets by with three products of halves. (e) What does the trick gain for numbers of 1,024 digits?

<details class="check" markdown="1">
<summary>Solution</summary>

Write $$t_m$$ for $$T(2^m)$$, so $$t_0 = 1$$.

(a) $$t_m = t_{m-1} + 2^m$$. Unrolling gives a sum: $$t_m = 1 + 2 + 4 + \dots + 2^m = 2^{m+1} - 1$$. So $$T(n) = 2n - 1$$, and $$T(1024) = 2047$$.

(b) $$t_m = 2\,t_{m-1} + 1$$. Fixed point: $$x = 2x + 1$$ gives −1. The start is 2 above it: $$t_m = -1 + 2 \cdot 2^m$$. So $$T(n) = 2n - 1$$ again, and $$T(1024) = 2047$$.

(c) $$t_m = 4\,t_{m-1} + 2^m$$. In the form of Step 6 this is $$t_{m+1} = 4\,t_m + 2 \cdot 2^m$$, with $$r = 4$$, $$s = 2$$ and $$c = 2$$:

$$t_m = 4^m + 2 \cdot \frac{4^m - 2^m}{4 - 2} = 2 \cdot 4^m - 2^m$$

Since $$4^m = n^2$$: $$\;T(n) = 2n^2 - n$$, and $$T(1024) = 2{,}096{,}128$$.

(d) The same with $$r = 3$$:

$$t_m = 3^m + 2 \cdot \frac{3^m - 2^m}{3 - 2} = 3^{m+1} - 2^{m+1}$$

Since $$3^m = n^{\log_2 3}$$ (lesson 4.6) and $$\log_2 3 \approx 1.585$$: $$\;T(n) = 3\,n^{1.585} - 2n$$, and $$T(1024) = 3^{11} - 2^{11} = 175{,}099$$.

(e) Splitting with four products costs about $$2n^2$$, which is no better than multiplying the school way. With three products the cost for 1,024 digits falls from 2,096,128 to 175,099, about a twelfth. One product fewer in every halving changes the exponent from 2 to 1.585.

**Check.** Small cases by the rules themselves, for n = 2 and n = 4. (a) $$1 + 2 = 3$$, then $$3 + 4 = 7$$. (b) 3, then 7. (c) $$4 + 2 = 6$$, then $$24 + 4 = 28$$. (d) $$3 + 2 = 5$$, then $$15 + 4 = 19$$. The formulas give the same.

**Answer:** (a) $$2n - 1$$, 2,047. (b) $$2n - 1$$, 2,047. (c) $$2n^2 - n$$, 2,096,128. (d) $$3n^{1.585} - 2n$$, 175,099. (e) About a twelfth of the cost.

</details>

**9.** A temperature sensor is carried from a cold store into a warm room. It shows 10.0 °C at once, 16.0 °C after one minute and 19.0 °C after two minutes. Assume that its readings follow a rule $$T_{n+1} = r\,T_n + d$$.

(a) Can you find r and d from the first two readings alone? (b) Find them from all three, and find the temperature of the room. (c) What should the sensor show after three minutes? (d) After how many minutes is the reading within 0.1 °C of the room's temperature?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) No. The two readings give one equation, $$16 = 10r + d$$, for two unknowns. It cannot be decided: $$r = 0.5$$ with $$d = 11$$ fits, and so does $$r = 0.8$$ with $$d = 8$$, and they lead to different rooms.

(b) The third reading gives a second equation, $$19 = 16r + d$$. Subtract the first from it: $$3 = 6r$$, so $$r = 0.5$$ and $$d = 16 - 5 = 11$$. The room's temperature is the fixed point: $$\tfrac{11}{1 - 0.5} = 22$$ °C. It is stable, so the readings go there.

A shortcut for r: the steps between readings are 6 and then 3, and the gap to the fixed point shrinks by the factor r, so the steps do too. $$r = \tfrac36$$.

(c) $$0.5 \cdot 19 + 11 = 20.5$$ °C.

(d) The start is 12 below the fixed point: $$T_n = 22 - 12 \cdot 0.5^n$$. The gap is at most 0.1 when $$0.5^n \le \tfrac{0.1}{12}$$, which means $$2^n \ge 120$$. Since $$2^6 = 64$$ and $$2^7 = 128$$, that is after 7 minutes.

**Check.** The formula gives 10, 16, 19 for n = 0, 1, 2. The other candidate of (a), $$r = 0.8$$ and $$d = 8$$, would give $$0.8 \cdot 16 + 8 = 20.8$$ as the third reading, and not 19.

**Answer:** (a) It cannot be decided. (b) $$r = 0.5$$, $$d = 11$$, and the room is at 22 °C. (c) 20.5 °C. (d) After 7 minutes. Three readings were enough to know the room's temperature five minutes before the sensor shows it.

</details>

**10.** A support team closes 20% of its open tickets every week. New tickets come in: 100 in the first week, and 5% more in every week that follows. With $$B_n$$ for the number of open tickets after n weeks:

$$B_0 = 0 \qquad B_{n+1} = 0.8\,B_n + 100 \cdot 1.05^n$$

(a) Work out $$B_1$$, $$B_2$$ and $$B_3$$. (b) Find the closed form. (c) In the long run, how does the number of open tickets compare with the number that comes in during the week that follows? (d) The manager wants the open tickets to stay below two weeks' worth of new tickets, counted as in (c). What share of the open tickets must the team close every week?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$B_1 = 100$$, then $$B_2 = 80 + 105 = 185$$, then $$B_3 = 148 + 110.25 = 258.25$$.

(b) The formula of Step 6 with $$r = 0.8$$, $$s = 1.05$$, $$c = 100$$ and $$B_0 = 0$$:

$$B_n = 100 \cdot \frac{0.8^n - 1.05^n}{0.8 - 1.05} = 400\,(1.05^n - 0.8^n)$$

(c) The power $$0.8^n$$ dies away, so $$B_n \approx 400 \cdot 1.05^n$$. The tickets that come in during the next week are $$100 \cdot 1.05^n$$. So the open tickets settle at about 4 weeks' worth of new tickets. The number itself has no fixed point: it grows by 5% a week for ever. Measured in weeks of new tickets, it has one.

(d) With a share c closed every week the factor is $$r = 1 - c$$, and the same steps give $$B_n \approx \tfrac{100 \cdot 1.05^n}{1.05 - r}$$. That is below two weeks' worth when

$$\begin{aligned} &\frac{1}{1.05 - (1 - c)} \le 2 \\[4pt] &\text{so}\quad 0.05 + c \ge 0.5 \\[4pt] &\text{so}\quad c \ge 0.45 \end{aligned}$$

**Check.** The formula for $$n = 3$$: $$400\,(1.157625 - 0.512) = 258.25$$, as in (a). For (c): after 20 weeks the formula gives 1,057 open tickets, and $$100 \cdot 1.05^{20} \approx 265$$ come in, a ratio of 3.98.

**Answer:** (b) $$B_n = 400\,(1.05^n - 0.8^n)$$. (c) About 4 weeks' worth of new tickets. (d) At least 45% of the open tickets every week.

</details>

### Stretch

**11.** The Fibonacci numbers are $$F_0 = 0$$, $$F_1 = 1$$ and $$F_{n+2} = F_{n+1} + F_n$$. Write $$\varphi = \tfrac{1 + \sqrt5}{2}$$ and $$\psi = \tfrac{1 - \sqrt5}{2}$$. Both are solutions of $$x^2 = x + 1$$.

(a) Prove by strong induction that $$F_n = \tfrac{\varphi^n - \psi^n}{\sqrt5}$$ for every $$n \ge 0$$. How many base cases do you need? (b) With a calculator, $$\varphi^{30} \approx 1{,}860{,}498$$. Find $$F_{30}$$. (c) In how many ways can you climb 29 stairs with strides of one or two stairs?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The rule reaches two back, so two base cases are needed (lesson 5.5).

*Base cases.* For $$n = 0$$: $$\tfrac{1 - 1}{\sqrt5} = 0$$. For $$n = 1$$: $$\tfrac{\varphi - \psi}{\sqrt5} = \tfrac{\sqrt5}{\sqrt5} = 1$$.

*Step.* Let $$k \ge 1$$, and assume the formula for every index from 0 to k. Then it holds for k and for $$k - 1$$, and by the rule

$$\begin{aligned} F_{k+1} = F_k + F_{k-1} &= \frac{\varphi^k + \varphi^{k-1} - \psi^k - \psi^{k-1}}{\sqrt5} \\[4pt] &= \frac{\varphi^{k-1}(\varphi + 1) - \psi^{k-1}(\psi + 1)}{\sqrt5} \end{aligned}$$

Now use what $$\varphi$$ and $$\psi$$ are: $$\varphi + 1 = \varphi^2$$ and $$\psi + 1 = \psi^2$$. So the top is $$\varphi^{k+1} - \psi^{k+1}$$, and that is the formula for $$k + 1$$.

(b) $$\tfrac{\varphi^{30}}{\sqrt5} \approx \tfrac{1{,}860{,}498}{2.236068} \approx 832{,}040.0$$. The other part, $$\tfrac{\psi^{30}}{\sqrt5}$$, is less than a millionth. So $$F_{30} = 832{,}040$$.

(c) $$W_{29} = F_{30} = 832{,}040$$ ways.

**Check.** The formula for $$n = 2$$: $$\varphi^2 - \psi^2 = (\varphi - \psi)(\varphi + \psi) = \sqrt5 \cdot 1$$, so $$F_2 = 1$$. And by the rule, the table of Step 8 goes on 55, 89, 144.

**Answer:** (a) Proved, with two base cases. (b) 832,040. (c) 832,040 ways.

</details>

**12.** Here is a rule for square roots that is called the Babylonian method. A clay tablet from Babylonia, written between 1800 and 1600 BC, gives $$\sqrt2$$ with an error of less than a millionth. Start with $$x_0 = 1$$ and take

$$x_{n+1} = \frac12 \left( x_n + \frac{2}{x_n} \right)$$

(a) Work out $$x_1$$, $$x_2$$ and $$x_3$$ as fractions and as decimals. (b) Find the fixed points of the rule. (c) Is this rule of the kind "multiply and add"? Which tools of this lesson still work for it, and which do not? (d) With $$\sqrt2 \approx 1.41421356$$, work out the gaps between $$x_n$$ and $$\sqrt2$$ for n = 0 to 3. Are they a geometric sequence?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$x_1 = \tfrac12 (1 + 2) = \tfrac32 = 1.5$$. Then $$x_2 = \tfrac12 \left(\tfrac32 + \tfrac43\right) = \tfrac{17}{12} \approx 1.416667$$. Then $$x_3 = \tfrac12 \left(\tfrac{17}{12} + \tfrac{24}{17}\right) = \tfrac{577}{408} \approx 1.414216$$.

(b) $$x = \tfrac12 \left(x + \tfrac2x\right)$$ gives $$2x = x + \tfrac2x$$, so $$x = \tfrac2x$$, so $$x^2 = 2$$. The fixed points are $$\sqrt2$$ and $$-\sqrt2$$.

(c) No. The term $$\tfrac{2}{x_n}$$ is not a multiple of $$x_n$$, and the rule, drawn as a function, is a curve. The idea of a fixed point works as before, and so does the staircase picture. The closed form $$a^* + r^n (a_0 - a^*)$$ does not: it came from subtracting two straight-line rules, and there is no fixed factor r here.

(d) The gaps are 0.4142, then 0.0858, then 0.00245, then 0.0000021. The quotients of neighbours are 0.21, 0.029 and 0.00087. A geometric sequence would have the same quotient every time. Here each gap is roughly the square of the one before, divided by about 2.8. So the number of correct decimal places about doubles with every step, which is far faster than any geometric sequence.

**Check.** $$\left(\tfrac{577}{408}\right)^2 = \tfrac{332{,}929}{166{,}464} \approx 2.000006$$. And $$0.0858^2 / 2.8 \approx 0.0026$$, close to the next gap of 0.00245.

**Answer:** (a) $$\tfrac32$$, $$\tfrac{17}{12}$$ and $$\tfrac{577}{408}$$. (b) $$\pm\sqrt2$$. (c) It is not "multiply and add". Fixed points and the staircase still work, and the closed form does not. (d) No: the gaps shrink much faster than geometrically. Lesson 2.7 showed that $$\sqrt2$$ is no fraction, so these fractions come closer and closer and never arrive.

</details>

**13.** Lesson 5.5 found that the Tower of Hanoi with $$k + 1$$ discs takes $$M_{k+1} = 2M_k + 1$$ moves, and then it guessed the formula.

(a) Solve this recurrence with the fixed point, starting from $$M_0 = 0$$. (b) Now change the puzzle: a disc may only move between neighbouring pegs, so never straight from the first peg to the third. Here is a plan for $$k + 1$$ discs. Move the k smaller discs to the third peg. Move the largest disc to the middle. Move the k smaller discs back to the first peg. Move the largest disc to the third peg. Move the k smaller discs to the third peg. Write the recurrence for the number of moves $$N_k$$ of this plan, and solve it. (c) Compare the two puzzles for 64 discs. (d) What does your calculation in (b) not show?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$x = 2x + 1$$ gives the fixed point −1. The start $$M_0 = 0$$ is 1 above it, and the gap doubles: $$M_n = -1 + 2^n$$. This is the formula of lesson 5.5, and no guess was needed.

(b) The plan moves the k smaller discs three times and the largest disc twice.

$$N_{k+1} = 3N_k + 2 \qquad N_0 = 0$$

The fixed point: $$x = 3x + 2$$ gives −1 again. The gap of 1 triples: $$N_n = 3^n - 1$$. The first values are 2, 8, 26.

(c) $$2^{64} - 1 \approx 1.84 \times 10^{19}$$ moves and $$3^{64} - 1 \approx 3.43 \times 10^{30}$$ moves. The second number is about $$1.9 \times 10^{11}$$ times the first.

(d) It counts the moves of one plan. It does not show that no shorter plan exists. That needs an argument of its own, like the one about the largest disc in lesson 5.5. Such an argument can be given, and the plan is in fact the shortest.

**Check.** One disc under the new rule: first peg to middle, middle to third peg. That is 2 moves, and $$3^1 - 1 = 2$$. By the recurrence, $$N_2 = 3 \cdot 2 + 2 = 8$$ and $$N_3 = 26$$.

**Answer:** (a) $$M_n = 2^n - 1$$. (b) $$N_{k+1} = 3N_k + 2$$ and $$N_n = 3^n - 1$$. (c) About $$3.43 \times 10^{30}$$ moves against $$1.84 \times 10^{19}$$. (d) That the plan is the best one.

</details>

## In a paper

Volker Strassen, "Gaussian Elimination is not Optimal", Numerische Mathematik, volume 13, 1969, pages 354 to 356.

Lesson 4.6 read the first paragraph of this paper and took its numbers on trust. The numbers come from two recurrences, and the paper proves them "by induction on k". With lessons 5.5 and 5.6 you can read the proof.

You need three facts about matrices and no more. A matrix of order n is a square table of numbers with n rows and n columns. The usual way to multiply two of them takes $$n^3$$ multiplications and $$n^2 (n - 1)$$ additions of numbers. And a matrix of order 2s can be cut into four blocks of order s, which can be handled much like four numbers.

{% include figure.html name="rec-strassen" caption="One step of the method works on blocks. It saves one product of blocks out of eight and pays for it with fourteen more additions of blocks." %}

The paper builds its method one size at a time:

> We define algorithms $$\alpha_{m,k}$$ which multiply matrices of order $$m2^k$$, by induction on k: $$\alpha_{m,0}$$ is the usual algorithm for matrix multiplication (requiring $$m^3$$ multiplications and $$m^2(m - 1)$$ additions). $$\alpha_{m,k}$$ already being known, define $$\alpha_{m,k+1}$$ as follows:

Then it cuts the two matrices A and B of order $$m2^{k+1}$$ into blocks $$A_{11}, A_{12}, A_{21}, A_{22}$$ and $$B_{11}, \dots, B_{22}$$ of order $$m2^k$$, and it computes seven products of blocks.

$$\begin{aligned} \mathrm{I} &= (A_{11} + A_{22})(B_{11} + B_{22}) & \mathrm{II} &= (A_{21} + A_{22})\,B_{11} \\[4pt] \mathrm{III} &= A_{11}\,(B_{12} - B_{22}) & \mathrm{IV} &= A_{22}\,(-B_{11} + B_{21}) \\[4pt] \mathrm{V} &= (A_{11} + A_{12})\,B_{22} & \mathrm{VI} &= (-A_{11} + A_{21})(B_{11} + B_{12}) \\[4pt] \mathrm{VII} &= (A_{12} - A_{22})(B_{21} + B_{22}) \end{aligned}$$

The four blocks of the product come from these:

$$\begin{aligned} C_{11} &= \mathrm{I} + \mathrm{IV} - \mathrm{V} + \mathrm{VII} & C_{21} &= \mathrm{II} + \mathrm{IV} \\[4pt] C_{12} &= \mathrm{III} + \mathrm{V} & C_{22} &= \mathrm{I} + \mathrm{III} - \mathrm{II} + \mathrm{VI} \end{aligned}$$

The seven products are made with $$\alpha_{m,k}$$, the method for the smaller size. And then the paper says:

> By induction on k one easily sees
>
> Fact 1. $$\alpha_{m,k}$$ computes the product of two matrices of order $$m2^k$$ with $$m^3 7^k$$ multiplications and $$(5 + m)\,m^2 7^k - 6\,(m2^k)^2$$ additions and subtractions of numbers.

**Read it with this lesson.**

- "Define … by induction on k" is a recursion. Its base case is the usual method for order m. Its step says how to multiply matrices of the next size once the method for this size is known.
- "One easily sees" covers two recurrences and their closed forms. Writing them down is the exercise below.
- An addition of two blocks of order $$m2^k$$ adds their numbers place by place. That takes $$(m2^k)^2$$ additions of numbers.

<details class="check" markdown="1">
<summary>Work it: (a) Count the additions and subtractions of blocks in the formulas above. (b) Write the recurrences for the numbers of multiplications and of additions that the method needs, with their starting values. (c) Solve the first one. (d) Prove the paper's formula for the additions by induction on k. (e) Find that formula yourself with Step 6. (f) Compare the method with the usual one for matrices of order 1,024, once with m = 1 and once with m = 16. Then open.</summary>

(a) Inside the seven products there are 10: two in I, one each in II, III, IV and V, two in VI and two in VII. The four blocks C take 8 more: three, one, one and three. Together 18.

(b) Write $$M_k$$ and $$A_k$$ for the numbers of multiplications and of additions of numbers that $$\alpha_{m,k}$$ needs. One step makes 7 products with the method below it, and it makes 18 additions of blocks of order $$m2^k$$, each of which costs $$(m2^k)^2 = m^2 4^k$$ additions of numbers.

$$\begin{aligned} M_{k+1} &= 7M_k & M_0 &= m^3 \\[4pt] A_{k+1} &= 7A_k + 18\,m^2 4^k & A_0 &= m^2(m - 1) \end{aligned}$$

(c) The first is geometric: $$M_k = m^3 7^k$$, as Fact 1 says.

(d) *Base case.* For $$k = 0$$ the formula gives $$(5 + m)\,m^2 - 6m^2 = m^2(m - 1)$$, which is $$A_0$$.

*Step.* Assume $$A_k = (5 + m)\,m^2 7^k - 6m^2 4^k$$. Then by the recurrence

$$\begin{aligned} A_{k+1} &= 7\,(5 + m)\,m^2 7^k - 42\,m^2 4^k + 18\,m^2 4^k \\[4pt] &= (5 + m)\,m^2 7^{k+1} - 24\,m^2 4^k \end{aligned}$$

and $$24 \cdot 4^k = 6 \cdot 4^{k+1}$$. That is the formula for $$k + 1$$.

(e) The recurrence has the form $$a_{n+1} = r\,a_n + c\,s^n$$ with $$r = 7$$, $$s = 4$$ and $$c = 18m^2$$.

$$\begin{aligned} A_k &= 7^k m^2 (m - 1) + 18m^2 \cdot \frac{7^k - 4^k}{7 - 4} \\[4pt] &= m^2 7^k\,(m - 1 + 6) - 6m^2 4^k \end{aligned}$$

That is $$(5 + m)\,m^2 7^k - 6\,(m2^k)^2$$, the formula of the paper.

(f) The usual method for order 1,024 takes $$1024^3 = 1{,}073{,}741{,}824$$ multiplications and $$1024^2 \cdot 1023 = 1{,}072{,}693{,}248$$ additions, together 2,146,435,072 operations.

With $$m = 1$$ and $$k = 10$$ the method halves all the way down to single numbers: $$7^{10} = 282{,}475{,}249$$ multiplications and $$6 \cdot 7^{10} - 6 \cdot 4^{10} = 1{,}688{,}560{,}038$$ additions, together 1,971,035,287. That is 92% of the usual count.

With $$m = 16$$ and $$k = 6$$ it halves six times and multiplies the blocks of order 16 in the usual way: $$16^3 \cdot 7^6 = 481{,}890{,}304$$ multiplications and $$21 \cdot 256 \cdot 7^6 - 6 \cdot 1024^2 = 626{,}189{,}568$$ additions, together 1,108,079,872. That is 52% of the usual count.

So it pays to stop halving early. For small blocks the 14 extra additions cost more than the one product that is saved. The paper does the same in its proof of the bound "less than $$4.7 \cdot n^{\log 7}$$", where it takes m between 16 and 32. For order 1,024 that bound is $$4.7 \cdot 7^{10} \approx 1{,}327{,}633{,}670$$, and the count with $$m = 16$$ lies below it, as it should.

**Check.** One step on numbers, $$m = 1$$ and $$k = 1$$: Fact 1 gives 7 multiplications and $$6 \cdot 7 - 6 \cdot 4 = 18$$ additions, which is the count of (a).

**Answer:** (a) 18. (b) $$M_{k+1} = 7M_k$$ and $$A_{k+1} = 7A_k + 18m^2 4^k$$. (c) $$m^3 7^k$$. (d) and (e) The formula of Fact 1. (f) 92% of the usual number of operations with m = 1, and 52% with m = 16.

</details>

## In code

Optional. Nothing later depends on it.

The program runs a rule of the kind "multiply and add" step by step, and it computes the same terms with the closed form. The third function answers "how long until".

```python
import math


def run(r, d, start, steps):
    """The terms a_0 to a_steps of the rule: multiply by r, add d."""
    terms = [start]
    for _ in range(steps):
        terms.append(r * terms[-1] + d)
    return terms


def closed(r, d, start, n):
    """Term n by the formula: the fixed point plus r^n times the gap."""
    fixed = d / (1 - r)
    return fixed + r**n * (start - fixed)


def steps_to(r, d, start, target):
    """The n at which the closed form reaches the target."""
    fixed = d / (1 - r)
    return math.log((target - fixed) / (start - fixed)) / math.log(r)


if __name__ == "__main__":
    loan = run(1.005, -1200, 200_000, 360)
    print([round(b) for b in loan[:4]])
    print(round(loan[240]), round(closed(1.005, -1200, 200_000, 240)))
    print(round(steps_to(1.005, -1200, 200_000, 0), 1))
    print(round(steps_to(0.95, 2000, 10_000, 30_000), 1))
```

```text
[200000, 199800, 199599, 199397]
107592 107592
359.2
21.4
```

The last line says that the streaming service of Step 5 passes 30,000 subscribers in month 22.

**Task.** Count the operations of Strassen's method with the two recurrences of the paper section, and check the result against Fact 1 for every m from 1 to 8 and every k from 0 to 8. Then print the total number of operations for order 1,024 with (m, k) = (1, 10), (16, 6) and (1024, 0).

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def strassen_counts(m, k):
    """Multiplications and additions of numbers, by the recurrences."""
    mult, add = m**3, m * m * (m - 1)
    for j in range(k):
        mult, add = 7 * mult, 7 * add + 18 * (m * 2**j) ** 2
    return mult, add


for m in range(1, 9):
    for k in range(9):
        fact_1 = (m**3 * 7**k, (5 + m) * m * m * 7**k - 6 * (m * 2**k) ** 2)
        assert strassen_counts(m, k) == fact_1
for m, k in [(1, 10), (16, 6), (1024, 0)]:
    print(m, k, sum(strassen_counts(m, k)))
```

```text
1 10 1971035287
16 6 1108079872
1024 0 2146435072
```

The loop checks 72 cases of Fact 1. That is evidence. The proof is part (d) of the paper section.

</details>
