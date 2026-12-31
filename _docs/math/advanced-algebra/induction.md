---
title: "Induction"
description: "How to prove a statement for every whole number at once. You learn why checked cases are not a proof, how a first case and a step carry a statement through all the whole numbers, how to write such a proof for sums, inequalities, divisibility and things you can draw, when to lean on all the earlier cases, and how to find the flaw in an induction that proves something false."
level: Intermediate
time: 150 min
math: true
prereqs:
  - /math/advanced-algebra/sums-worth-knowing/
  - /math/reading-and-reasoning/direct-proof-and-counterexample/
  - /math/reading-and-reasoning/contradiction-and-contrapositive/
next:
  - /math/advanced-algebra/recurrences/
---

## The problem

Every whole number from 2 on is a product of primes. Count the prime factors with repeats: $$12 = 2 \cdot 2 \cdot 3$$ has three, and $$10 = 2 \cdot 5$$ has two. The number 1 has none, so its count is 0. Now sort the whole numbers by whether that count is odd or even.

| Number | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Prime factors | 0 | 1 | 1 | 2 | 1 | 2 | 1 | 3 | 2 | 2 |
| The count is | even | odd | odd | even | odd | even | odd | odd | even | even |

In 1919 the mathematician George Pólya noticed a pattern. Stop at any number from 2 on, and look at all the numbers up to it. The "odd" ones are never in the minority. Up to 10 it is 5 against 5. Up to 100 it is 51 against 49. Up to 1,000 it is 507 against 493. Up to a million it is 500,265 against 499,735.

People checked the pattern by hand and later by machine, and it held every time. It is false. In 1958 C. B. Haselgrove proved that somewhere the "even" numbers must be ahead, without being able to say where. In 1980 Minoru Tanaka found the first such place: 906,150,257. For every number from 2 to 906,150,256 the pattern holds, and then it breaks.

Stage 2 showed patterns that broke after five cases (the regions of a circle in lesson 2.6) and after forty (the formula $$n^2 + n + 41$$ in lesson 2.5). This one broke after more than 906 million.

Now take another pattern.

$$\begin{aligned} &1 = 1 \\[4pt] &1 + 3 = 4 \\[4pt] &1 + 3 + 5 = 9 \\[4pt] &1 + 3 + 5 + 7 = 16 \end{aligned}$$

The sum of the first n odd numbers seems to be $$n^2$$. Nobody doubts this one, and no machine will ever find a place where it breaks. But a search cannot be the reason. Every search stops somewhere, and Pólya's pattern would have passed any search that stopped before 906 million.

**How can you be sure of a statement for every whole number, when you can only ever check some of them?**

## Building the idea

### Step 1: Checked cases are evidence, not proof

A statement about every whole number is a "for all" statement. Lesson 2.6 gave the rule for such statements: one counterexample refutes it, and no number of confirming cases proves it. The table shows how far confirming cases can run before the first failure.

| Pattern | Holds for | First failure |
| --- | --- | --- |
| n points on a circle cut the disc into $$2^{n-1}$$ regions | n from 1 to 5 | n = 6: 31 regions, not 32 |
| $$2^{2^n} + 1$$ is prime | n from 0 to 4 | n = 5 |
| $$n^2 + n + 41$$ is prime | n from 0 to 39 | n = 40: the value is $$41^2$$ |
| Pólya's pattern | 2 to 906,150,256 | 906,150,257 |

Checked cases are still worth a lot. They are how a pattern is found, and they catch a wrong formula quickly. They cannot be the last word. For that you need one argument that covers every n.

Sometimes plain algebra with a letter does it. Lesson 2.6 proved that the sum of two odd numbers is even by writing them as $$2j + 1$$ and $$2k + 1$$. But many statements about n do not open up that way, because they are about things that are built one piece at a time. A sum of n terms is a sum of $$n - 1$$ terms and one more. A tower of n discs is a tower of $$n - 1$$ discs on top of a larger one. For such statements there is a method of proof that follows the building, piece by piece.

### Step 2: The dominoes

Stand dominoes in a row, as many as you like. To be sure that every one of them falls, you need two facts and no more.

1. The first domino falls.
2. Whenever a domino falls, it knocks over the next one.

Neither fact is enough alone. If nobody pushes the first domino, nothing happens. If one gap in the row is too wide, the falling stops there. With both facts, every domino falls, however long the row is.

{% include figure.html name="ind-dominoes" caption="Two facts make the whole row fall: the first one falls, and each one that falls knocks over the next. Below, the same with statements in place of dominoes." %}

Now put statements in place of the dominoes. Let $$P(n)$$ be a statement about the whole number n, such as "the sum of the first n odd numbers is $$n^2$$". Lesson 2.4 wrote $$P(x)$$ for a sentence with a gap. This is the same thing, with whole numbers going into the gap. So $$P(1), P(2), P(3), \dots$$ is a row of statements, and each of them is true or false.

- The **base case**: $$P(1)$$ is true.
- The **step**: for every $$k \ge 1$$, if $$P(k)$$ is true, then $$P(k + 1)$$ is true.

If both are proved, then $$P(n)$$ is true for every whole number $$n \ge 1$$. A proof of this kind is a **proof by induction**. Inside the step, the assumption "$$P(k)$$ is true" has a name of its own: the **induction hypothesis**.

The step is a single argument with a letter k in it. It covers the step from 1 to 2, from 2 to 3 and from 906,150,256 to 906,150,257, all at once. That is what the checked cases never had.

### Step 3: The first proof, written out in full

> **Claim.** For every whole number $$n \ge 1$$: $$\;1 + 3 + 5 + \dots + (2n - 1) = n^2$$.

Here $$P(n)$$ is the equation itself. Its last term, $$2n - 1$$, is the n-th odd number.

> **Proof**, by induction on n.
>
> *Base case.* For $$n = 1$$ the left side is 1, and the right side is $$1^2 = 1$$. So $$P(1)$$ holds.
>
> *Step.* Let $$k \ge 1$$, and assume $$P(k)$$:
>
> $$1 + 3 + 5 + \dots + (2k - 1) = k^2$$
>
> The aim is $$P(k + 1)$$, which has one more term on the left and $$k + 1$$ in place of k on the right:
>
> $$1 + 3 + \dots + (2k - 1) + (2k + 1) = (k + 1)^2$$
>
> Start from the left side of the aim. Its first k terms are the left side of $$P(k)$$, so the hypothesis replaces them by $$k^2$$:
>
> $$\begin{aligned} &\underbrace{1 + 3 + \dots + (2k - 1)}_{k^2,\ \text{by the hypothesis}} + \,(2k + 1) \\[4pt] &\quad = k^2 + 2k + 1 = (k + 1)^2 \end{aligned}$$
>
> This is the right side of $$P(k + 1)$$. So $$P(k + 1)$$ holds.
>
> By induction, $$P(n)$$ holds for every $$n \ge 1$$. ∎

Look at what each part did.

**The statement.** Before anything else, the proof said what $$P(n)$$ is and for which n it is claimed.

**The base case** used real numbers: $$1 = 1$$. It is short, and it is never optional. Problem 5 shows a faultless step for a formula that is wrong for every n.

**The step** did three things. It wrote down the hypothesis $$P(k)$$. It wrote down the aim $$P(k + 1)$$, which is $$P(n)$$ with $$k + 1$$ put in place of n everywhere. Then it began on one side of the aim and worked to the other side, and at one marked place it used the hypothesis. That place is the heart of every induction:

**Find case k inside case k + 1.**

Here case k was the first k terms of the longer sum.

"Is assuming $$P(k)$$ not the same as assuming what we want to prove?" This worry stops many people, so take it slowly. The step does not say that $$P(k)$$ is true. It proves an "if … then" statement (lesson 2.3): if the k-th domino falls, then the next one falls too. You can check that two dominoes stand close enough to each other without pushing either of them. Only the base case pushes.

You have done this before, without the name. The step test of lesson 5.3 checked a formula for a sum by its first value and by the step from $$n - 1$$ to n. That test was a proof by induction.

### Step 4: Why two facts reach every number

Take any number, say $$n = 5$$. The base case gives $$P(1)$$. The step with $$k = 1$$ turns $$P(1)$$ into $$P(2)$$. With $$k = 2$$ it gives $$P(3)$$, with $$k = 3$$ it gives $$P(4)$$, and with $$k = 4$$ it gives $$P(5)$$. Four uses of the step, and $$P(5)$$ is proved.

For $$n = 1{,}000{,}000$$ it takes 999,999 uses of the step. Nobody writes them out, and nobody has to, because each one is the same argument. Every whole number is reached after a finite number of uses. There is no step "to infinity", and none is needed: the claim is about each single n, and each single n is finitely far from 1.

Here is a second way to see it, and it will be the tool for hunting errors. Suppose that $$P(n)$$ were false for some n. Then there is a smallest such n. Call it m. It cannot be 1, because of the base case. So $$m - 1$$ is a whole number that is at least 1, and $$P(m - 1)$$ is true, because m was the smallest failure. The step with $$k = m - 1$$ then makes $$P(m)$$ true. But $$P(m)$$ was false. That is a contradiction (lesson 2.7), so there is no failure at all.

Keep the second view in mind. When an "induction" proves something false, the statement has a smallest case where it fails, and the error sits in the step that leads into that case.

### Step 5: An inequality, and a base case that is not 1

Compare $$2^n$$ with $$n^2$$.

| n | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| $$2^n$$ | 2 | 4 | 8 | 16 | 32 | 64 |
| $$n^2$$ | 1 | 4 | 9 | 16 | 25 | 36 |
| $$2^n > n^2$$ | yes | no | no | no | yes | yes |

The power is ahead at 1, then it is not for a while, and from 5 on it seems to stay ahead. A base case does not have to be 1. Push the fifth domino, and every domino from the fifth on falls.

> **Claim.** For every whole number $$n \ge 5$$: $$\;2^n > n^2$$.
>
> **Proof**, by induction on n.
>
> *Base case.* For $$n = 5$$: $$\;2^5 = 32 > 25 = 5^2$$.
>
> *Step.* Let $$k \ge 5$$, and assume $$2^k > k^2$$. The aim is $$2^{k+1} > (k + 1)^2$$. Split one factor 2 off the power, and use the hypothesis:
>
> $$2^{k+1} = 2 \cdot 2^k > 2k^2$$
>
> It remains to show that $$2k^2 \ge (k + 1)^2$$. Take the difference:
>
> $$2k^2 - (k + 1)^2 = k^2 - 2k - 1 = (k - 1)^2 - 2$$
>
> Since $$k \ge 5$$, the square $$(k - 1)^2$$ is at least 16, so the difference is positive. Together: $$2^{k+1} > 2k^2 \ge (k + 1)^2$$. ∎

A step for an inequality usually has this shape. The hypothesis carries you to something, here $$2k^2$$, that is not yet the aim. A second and simpler inequality bridges the rest. That second inequality is the place where a condition on k shows up.

Look at that condition again. $$(k - 1)^2 - 2 > 0$$ holds for every $$k \ge 3$$. So the step is a valid argument from $$k = 3$$ on, and "if $$2^3 > 3^2$$, then $$2^4 > 4^2$$" is a correct "if … then" statement. Yet $$2^4 > 4^2$$ is false, since both sides are 16. This is no contradiction. $$2^3 > 3^2$$ is false too, and an "if … then" statement with a false "if" part says nothing about its "then" part (lesson 2.3). Dominoes 3 and 4 stand close enough to each other. Nobody pushed them.

{% include figure.html name="ind-powers" caption="The power 2ⁿ and the square n². The step of the proof works from 3 on, but the first case that is true and stays true is 5." %}

So two things have to fit together: the base case $$n_0$$, and the values of k for which the step works. The step must work for every $$k \ge n_0$$. The conclusion then holds for every $$n \ge n_0$$, and it says nothing about smaller n.

### Step 6: Divisibility

The numbers $$4^n - 1$$ begin 3, 15, 63, 255. Each is a multiple of 3. Lesson 2.6 gave the definition that a proof needs: a number is divisible by 3 when it equals $$3m$$ for some integer m.

> **Claim.** For every whole number $$n \ge 1$$, the number $$4^n - 1$$ is divisible by 3.
>
> **Proof**, by induction on n.
>
> *Base case.* $$4^1 - 1 = 3 = 3 \cdot 1$$.
>
> *Step.* Let $$k \ge 1$$, and assume that $$4^k - 1 = 3m$$ for some integer m. Then $$4^k = 3m + 1$$. Split one factor 4 off the next power, and put this in:
>
> $$\begin{aligned} 4^{k+1} - 1 &= 4 \cdot 4^k - 1 = 4\,(3m + 1) - 1 \\[4pt] &= 12m + 3 = 3\,(4m + 1) \end{aligned}$$
>
> Since $$4m + 1$$ is an integer, $$4^{k+1} - 1$$ is divisible by 3. ∎

Where was case k inside case $$k + 1$$? A power $$4^{k+1}$$ is $$4 \cdot 4^k$$. Split off one factor, and the old power appears. Then the hypothesis, read as $$4^k = 3m + 1$$, can be put in.

That is three kinds of statement so far, and the same search each time.

| The statement is about | Case k sits inside case k + 1 as |
| --- | --- |
| a sum of n terms | the first k terms |
| a power $$a^n$$ | the factor $$a^k$$ in $$a^{k+1} = a \cdot a^k$$ |
| n things that are drawn or built | what is left when one thing is taken away |

The third row comes next.

### Step 7: Induction on things you can draw

Draw n straight lines in the plane, each one endless in both directions. Let no two of them be parallel, and let no three pass through one point. Into how many regions do they cut the plane?

| Lines | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| Regions | 1 | 2 | 4 | 7 | 11 |

After Step 1 you will not guess powers of 2 from "1, 2, 4". Look at the steps of the sequence instead: 1, 2, 3, 4. Line number n seems to add n regions. If that is so, n lines make $$1 + (1 + 2 + \dots + n)$$ regions, and by lesson 5.3 that is $$1 + \tfrac{n(n+1)}{2}$$.

> **Claim.** Let $$n \ge 0$$. Any n lines in the plane, no two parallel and no three through one point, cut the plane into $$1 + \tfrac{n(n+1)}{2}$$ regions.
>
> **Proof**, by induction on n.
>
> *Base case.* With no line the plane is one region, and the formula gives $$1 + 0 = 1$$.
>
> *Step.* Let $$k \ge 0$$, and assume the claim for every arrangement of k such lines. Take any arrangement of $$k + 1$$ such lines, and pick one of the lines. Call it L.
>
> Without L, k lines remain. No two of them are parallel, and no three pass through one point. By the hypothesis they cut the plane into $$1 + \tfrac{k(k+1)}{2}$$ regions.
>
> Now put L back. It crosses each of the other k lines exactly once, because no two lines are parallel. The k crossing points are all different, because no three lines pass through one point. So k points cut L into $$k + 1$$ pieces. Each piece runs through one of the old regions and cuts it in two. So L adds $$k + 1$$ regions:
>
> $$1 + \frac{k(k+1)}{2} + (k + 1) = 1 + \frac{(k+1)(k+2)}{2}$$
>
> This is the formula with $$k + 1$$ in place of n. ∎

{% include figure.html name="ind-lines" caption="The step from 3 lines to 4. The new line is cut into 4 pieces by the 3 old lines, and each piece cuts one old region in two." %}

Take two things from this proof.

First, $$P(k)$$ was a statement about every arrangement of k lines, and the step needed that. It had no say in which k lines were left over when L was taken away.

Second, the direction. The step began with an arbitrary arrangement of $$k + 1$$ lines and took one line away. It did not begin with k lines and add one. For lines the two come to the same thing. In general they do not. The step has to cover every object of size $$k + 1$$, and the way to be sure of that is to start with such an object and make it smaller.

### Step 8: When the case before is not the one you need

A post office has stamps of 3 cents and of 5 cents, as many as you want. Which amounts can you put on a letter exactly? You can make 3, 5, 6, 8, 9, 10 and 11. You cannot make 1, 2, 4 or 7. From 8 on there seems to be no gap.

There is a natural reason. If you can make an amount, you can make the amount that is 3 cents higher: add a 3-cent stamp. So the amount n leans on the amount $$n - 3$$, and not on $$n - 1$$. Each domino is knocked over by the one three places before it.

{% include figure.html name="ind-stamps" caption="Every amount from 11 on is an amount three lower with one more 3-cent stamp. The first three amounts have nothing to lean on and are made by hand." %}

The induction of Step 2 offers only $$P(k)$$ in the step. **Strong induction** offers more: in the step you may assume $$P(j)$$ for every j from the base case up to k, and you prove $$P(k + 1)$$. It is allowed for the same reason as before. When the chain reaches $$k + 1$$, every earlier case has already been proved, so each of them may be used.

> **Claim.** Every amount of $$n \ge 8$$ cents can be made from stamps of 3 cents and 5 cents.
>
> **Proof**, by strong induction on n.
>
> *Base cases.* $$8 = 3 + 5$$, $$\;9 = 3 + 3 + 3$$ and $$10 = 5 + 5$$.
>
> *Step.* Let $$k \ge 10$$, and assume that every amount from 8 to k can be made. The amount $$k + 1$$ is at least 11. So the amount $$(k + 1) - 3 = k - 2$$ is at least 8, and it is at most k. By the hypothesis it can be made. One more 3-cent stamp makes $$k + 1$$. ∎

Why three base cases? Because the step reaches three places back. For the amounts 11, 12 and 13 it lands on 8, 9 and 10, and those have to stand on their own. With 8 as the only base case, the step for 10 would lean on 7, and 7 cannot be made.

**A step that reaches back by r needs r base cases.**

The two forms side by side:

| | Ordinary induction | Strong induction |
| --- | --- | --- |
| Base | $$P(n_0)$$ | $$P(n_0)$$, and more cases if the step reaches further back |
| The step assumes | $$P(k)$$ | all of $$P(n_0), \dots, P(k)$$ |
| The step proves | $$P(k + 1)$$ | $$P(k + 1)$$ |
| It fits when | case k + 1 is built from case k | case k + 1 is built from earlier cases, and not always from the last one |

## Why it works

Why is this a proof and not a trick? Because of what the whole numbers from 1 on are. They are exactly the numbers that you reach from 1 by adding 1 again and again. None of them is left out, and nothing else is among them. (From 0, or from 5, it is the same with another starting number.) Induction follows that construction. The base case is the starting number, and the step is "add 1". A statement that holds at the start and survives every "add 1" holds wherever "add 1" can take you, and that is everywhere.

This shows the limit of the method too. It needs a first case and a "next". The real numbers have no next number after 0.5, so there is no induction over all real x. Example 1 below has a real x in it, and the induction there runs over n while x stands still.

Three things that induction is not.

**It is not a large number of checks.** The step is one argument, and its letter k stands for every number at once. That is why it reaches further than any search.

**It is not circular.** The step proves "if $$P(k)$$, then $$P(k + 1)$$". It never claims $$P(k)$$.

**It does not find the statement.** You need the formula before you can prove it. It comes from small cases, from the methods of lesson 5.3 or from a good guess. Induction then tells you whether the guess is right. And when the guess is wrong, the step often shows what the right one must be, as the lines of Step 7 did: the step said "add k + 1", and the formula followed.

Induction is also the reason why loops and recursion in programs can be trusted. A function that calls itself on a smaller input is an induction that runs. The input that it answers directly is the base case, and "the call on the smaller input returns the right answer" is the hypothesis. A loop that keeps some fact true on every pass keeps it true after any number of passes. The section "In a paper" reads the 1969 paper that turned this into a short set of rules for proving programs correct.

<div class="callout callout-tip" markdown="1">

**Rebuild, do not memorise.** A proof by induction is a row of dominoes. Say what the n-th statement is. Push the first one, with real numbers. Then show that each one knocks over the next: write case k, write case k + 1, find case k inside case k + 1, and mark the place where you use it. Last, check that the step works for every k from the base case on. Everything else in this lesson is a way of finding case k inside case k + 1.

</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: A rule of thumb for small losses

A long fibre-optic link is made of pieces that are joined by welded connectors. Each connector lets 99.5% of the light through and loses 0.5%. The installers have a rule of thumb: "n connectors lose at most n times 0.5%." So 20 connectors lose at most 10%.

Is the rule safe for every n, or does it only happen to work for small numbers?

After n connectors the share of the light that gets through is $$0.995^n = (1 - 0.005)^n$$. The rule says that this is at least $$1 - 0.005\,n$$. Here is the general statement behind it. It is called **Bernoulli's inequality**: for every whole number $$n \ge 1$$ and every real number $$x \ge -1$$,

$$(1 + x)^n \ge 1 + nx$$

**Asked.** A proof for every $$n \ge 1$$ and every $$x \ge -1$$. Then the numbers for 20 connectors.

**Plan.** There are two letters. Induction needs a "next", so it runs over n. The number x is fixed from the first line to the last: any real number that is at least −1. Case k sits inside case $$k + 1$$ as a factor: $$(1 + x)^{k+1} = (1 + x)^k\,(1 + x)$$. The hypothesis is an inequality, so it will be multiplied by $$1 + x$$. Multiplying an inequality by a number keeps its direction only when the number is not negative (lesson 1.5). Watch that place.

**Work.**

*Base case.* For $$n = 1$$ both sides are $$1 + x$$. They are equal, so "≥" holds.

*Step.* Let $$k \ge 1$$, and assume $$(1 + x)^k \ge 1 + kx$$. Multiply both sides by $$1 + x$$. Since $$x \ge -1$$, this factor is not negative, and the direction stays:

$$\begin{aligned} (1 + x)^{k+1} &\ge (1 + kx)(1 + x) \\[4pt] &= 1 + (k + 1)\,x + kx^2 \end{aligned}$$

The last term, $$kx^2$$, is a square times a positive number, so it is not negative. Leaving it out can only make the right side smaller:

$$(1 + x)^{k+1} \ge 1 + (k + 1)\,x$$

That is case $$k + 1$$. By induction the inequality holds for every $$n \ge 1$$.

*The connectors.* With $$x = -0.005$$ and $$n = 20$$ the inequality promises at least $$1 - 20 \cdot 0.005 = 0.9$$. The true value is $$0.995^{20} \approx 0.9046$$.

**Close.** Three checks.

A number on the growing side: with $$x = 0.05$$ and $$n = 10$$, $$\;1.05^{10} \approx 1.6289$$, and $$1 + 10 \cdot 0.05 = 1.5$$. Money at 5% compound interest is never behind money at 5% simple interest.

The term that was left out: for $$n = 2$$ the two sides differ by exactly $$x^2$$. Indeed $$0.995^2 = 0.990025$$ and $$1 - 2 \cdot 0.005 = 0.99$$, and the difference is $$0.000025 = 0.005^2$$.

Is the condition $$x \ge -1$$ needed? Try $$x = -3$$ and $$n = 5$$. The left side is $$(-2)^5 = -32$$, and the right side is $$1 + 5 \cdot (-3) = -14$$. The inequality is false. The proof breaks at the watched place: $$1 + x = -2$$ is negative, and multiplying by it turns the inequality round.

**Answer:** The rule is safe for every n. After n connectors at least the share $$1 - 0.005\,n$$ of the light gets through. For 20 connectors that guarantees 90%, and in fact 90.46% gets through.

### Example 2: The Tower of Hanoi

Three pegs stand in a row. On the first there is a tower of n discs, all of different sizes, with the largest at the bottom. The task is to move the whole tower to the third peg. You may move one disc at a time, only the top disc of a peg, and you may never put a larger disc on a smaller one.

The French mathematician Édouard Lucas brought the puzzle out in 1883. Its leaflet told a legend: in a temple, priests are moving a tower of 64 golden discs, and when they finish, the world ends.

(a) What is the smallest number of moves for n discs? Prove it. (b) How long do the priests need at one move a second?

**Asked.** A formula for the least number of moves, call it $$M(n)$$, with a proof, and its value for $$n = 64$$ in years.

**Plan.** Find a guess from small cases. Then find case k inside case $$k + 1$$ by thinking about the largest disc: what must be true at the moment when it moves? Last, prove the guess by induction.

**Work.**

<details class="check" markdown="1">
<summary>Your move: find M(1), M(2) and M(3) by trying, and guess a formula. Then open.</summary>

$$M(1) = 1$$. For two discs: the small disc goes to the spare peg, the large disc goes across, the small disc goes on top. So $$M(2) = 3$$. Three discs take 7 moves.

The numbers 1, 3, 7 are each twice the one before, plus 1. Each is also 1 below a power of 2. The guess: $$M(n) = 2^n - 1$$.

</details>

<details class="check" markdown="1">
<summary>Your move: explain why a tower of k + 1 discs takes exactly 2 M(k) + 1 moves. Think about the moments when the largest disc moves. Then open.</summary>

The largest disc has to move at least once, because it must end on another peg. Look at any move of the largest disc. It can be lifted only when nothing lies on it. It can be put down only on an empty peg, because every other disc is smaller. So the largest disc needs two pegs for itself, the one it leaves and the one it goes to. At that moment all k smaller discs are on the one peg that remains, as one tower of k discs.

Before the first move of the largest disc, the k smaller discs had to get from the start peg to another peg. The largest disc was in nobody's way, since every disc may lie on it. So this was the puzzle with k discs, and it took at least $$M(k)$$ moves. After the last move of the largest disc, the k smaller discs stand on another peg and have to get on top of it. That takes at least $$M(k)$$ moves again. With at least one move of the largest disc itself, the total is at least $$2M(k) + 1$$.

That number is also enough, by the plan in the figure. So $$M(k + 1) = 2M(k) + 1$$.

</details>

{% include figure.html name="ind-hanoi" caption="The plan for k + 1 discs uses the plan for k discs twice, with one move of the largest disc in between." %}

<details class="check" markdown="1">
<summary>Your move: prove M(n) = 2ⁿ − 1 by induction. Then open.</summary>

$$P(n)$$ is the statement $$M(n) = 2^n - 1$$.

*Base case.* One disc takes one move, and $$2^1 - 1 = 1$$.

*Step.* Let $$k \ge 1$$, and assume $$M(k) = 2^k - 1$$. By the last fold, and then by the hypothesis:

$$\begin{aligned} M(k + 1) &= 2M(k) + 1 \\[4pt] &= 2\,(2^k - 1) + 1 \\[4pt] &= 2^{k+1} - 1 \end{aligned}$$

That is $$P(k + 1)$$. By induction, $$M(n) = 2^n - 1$$ for every $$n \ge 1$$.

</details>

<details class="check" markdown="1">
<summary>Your move: work out the time for 64 discs at one move a second. Then open.</summary>

$$2^{64} - 1 = 18{,}446{,}744{,}073{,}709{,}551{,}615$$ moves, about $$1.845 \times 10^{19}$$. A year of 365.25 days has 31,557,600 seconds.

$$\frac{1.845 \times 10^{19}}{3.156 \times 10^{7}} \approx 5.845 \times 10^{11} \text{ years}$$

That is 584.5 thousand million years. The universe is about 13.8 thousand million years old, so the priests need about 42 times its present age.

</details>

**Close.** Check the formula against the plan for three discs: $$3 + 1 + 3 = 7 = 2^3 - 1$$. Check the size of $$2^{64}$$ with $$2^{10} \approx 10^3$$: $$\;2^{64} = 2^4 \cdot (2^{10})^6 \approx 16 \times 10^{18}$$, which is the right order of magnitude.

Induction was at work twice here. It proved the formula. And it was already inside the plan: "move the k smaller discs" is an instruction that only makes sense because the method for k discs is known. The method is a recursion, and the proof is the induction that goes with it.

**Answer:** (a) $$2^n - 1$$ moves, and no fewer. (b) About 584.5 thousand million years, around 42 times the present age of the universe.

### Example 3: Off the happy path. All horses have the same colour

Here is a claim and a "proof".

> **Claim.** In every group of n horses, all the horses have the same colour.
>
> **"Proof"**, by induction on n.
>
> *Base case.* In a group of one horse, all the horses have the same colour.
>
> *Step.* Let $$k \ge 1$$, and assume the claim for every group of k horses. Take any group of $$k + 1$$ horses and stand them in a row. The first k horses are a group of k horses, so they all have one colour. The last k horses are a group of k horses too, so they all have one colour. The two groups overlap, so it is the same colour, and all $$k + 1$$ horses have it. ∎

The claim is false. A white horse and a black horse are a group of two. So the proof contains an error. To say "the result is absurd" does not find it. Find the one sentence that is false, and say for which k it is false.

Here is the plan. Work it before you open the solution.

**Asked.** The false sentence of the proof, and the values of k for which it is false.

**Plan.** Use the second view of Step 4. Find the smallest n for which the claim fails. The error must sit in the step that leads into that case. Run the step with that k, with actual horses, one sentence at a time.

<details class="check" markdown="1">
<summary>Solution</summary>

**Work.** $$P(1)$$ is true, and $$P(2)$$ is false. So the smallest failure is 2, and the step from $$k = 1$$ to $$k + 1 = 2$$ must be wrong. Take two horses, A and B, and read the step with $$k = 1$$.

"The first k horses all have one colour." The first 1 horse is A. True.

"The last k horses all have one colour." The last 1 horse is B. True.

"The two groups overlap." The groups are {A} and {B}. They share no horse. **This sentence is false.**

For $$k \ge 2$$ the sentence is true: the horses from the second to the k-th are in both groups. So the step is a valid argument for every $$k \ge 2$$, and it fails for $$k = 1$$ only.

{% include figure.html name="ind-horses" caption="With five horses the two groups share three horses. With two horses they share none." %}

**The wrong turn.** Looking for the error in the base case, or in the words "assume the claim for every group of k horses". Both are in order. The base case is true, and assuming $$P(k)$$ is what every induction does. A second wrong turn is to test the step with five horses, as most pictures do. With five horses it works.

*How to notice:* a step has to hold for every k from the base case on. So try it at the smallest k, where there is the least room. Pictures are drawn for a comfortable k, and errors live at the edge.

**Check.** If $$P(2)$$ were true, would the rest follow? Yes. If any two horses had the same colour, then all horses would. So the step from 2 on is sound, and the whole false conclusion comes from one missing link, between 1 and 2. That agrees with the world: $$P(1)$$ is true and $$P(2)$$ is false.

Compare Step 5. There the step worked from $$k = 3$$ on, but the first case that could serve as a base was 5. Here the base case is 1, but the step works only from $$k = 2$$ on. The lesson is the same in both: the base case and the range of the step have to meet.

**Answer:** The sentence "the two groups overlap" is false for $$k = 1$$, and only for $$k = 1$$. The step from one horse to two fails, so nothing beyond the base case is proved.

</details>

## What people get wrong

- **"It holds in every case that I tried, so it is true."** *How to notice:* ask what stops the next case from being different. If you have no argument, you have a guess. The circle broke at the sixth case, and Pólya's pattern at case 906,150,257.
- **The step starts from the aim.** Someone writes $$P(k + 1)$$ down as if it were known and transforms both sides until something true such as $$0 = 0$$ appears. That shows that the aim leads to a truth, and false statements can do that too. *How to notice:* your step must start from one side of $$P(k + 1)$$, or from $$P(k)$$, and arrive at the other side. The hypothesis is $$P(k)$$, never $$P(k + 1)$$.
- **"The base case is a formality."** A step can be faultless for a formula that is wrong for every n, as in problem 5. *How to notice:* do the base case first, with real numbers.
- **"The step is proved, so it holds from the base case on."** A step often needs k to be large enough: $$k \ge 2$$ for the horses, $$k \ge 3$$ in Step 5. *How to notice:* after writing the step, ask what you used about k, and run the step at the smallest k that the base case hands it.
- **Too few base cases.** A step that leans on $$P(k - 2)$$ has nothing to lean on in the case straight after the base. *How to notice:* list the cases that the step leans on, and check for the smallest k that each of them is a base case or later.
- **The hypothesis is never used.** If your step proves $$P(k + 1)$$ without $$P(k)$$, then either you have found a direct proof, which is fine, or the step has a hole. *How to notice:* mark the line where the hypothesis goes in. If you cannot find it, read the step again.

## Your turn

Thirteen problems. Each solution is folded. Work the problem first, then open it.

### Warm-up

**1.** Prove by induction, in the full form of Step 3: for every whole number $$n \ge 1$$,

$$1 + 4 + 7 + \dots + (3n - 2) = \frac{n\,(3n - 1)}{2}$$

<details class="check" markdown="1">
<summary>Solution</summary>

$$P(n)$$ is the equation, claimed for every $$n \ge 1$$.

*Base case.* For $$n = 1$$ the left side is 1, and the right side is $$\tfrac{1 \cdot 2}{2} = 1$$.

*Step.* Let $$k \ge 1$$, and assume $$1 + 4 + \dots + (3k - 2) = \tfrac{k(3k - 1)}{2}$$. The next term is $$3(k + 1) - 2 = 3k + 1$$. The aim is that the sum up to $$3k + 1$$ equals $$\tfrac{(k + 1)(3k + 2)}{2}$$. Start from the left side of the aim, and replace its first k terms by the hypothesis:

$$\begin{aligned} &\frac{k(3k - 1)}{2} + (3k + 1) = \frac{3k^2 - k + 6k + 2}{2} \\[4pt] &\quad = \frac{3k^2 + 5k + 2}{2} = \frac{(k + 1)(3k + 2)}{2} \end{aligned}$$

Since $$3k + 2 = 3(k + 1) - 1$$, this is the right side of $$P(k + 1)$$. By induction the formula holds for every $$n \ge 1$$.

**Check.** For $$n = 4$$: $$\;1 + 4 + 7 + 10 = 22$$, and $$\tfrac{4 \cdot 11}{2} = 22$$. The factoring: $$(k + 1)(3k + 2) = 3k^2 + 2k + 3k + 2$$.

**Answer:** Proved. The hypothesis went in where the first k terms were replaced by $$\tfrac{k(3k-1)}{2}$$.

</details>

**2.** Prove for every whole number $$n \ge 1$$: (a) $$5^n - 1$$ is divisible by 4. (b) $$n^3 + 2n$$ is divisible by 3. (c) $$7^n - 2^n$$ is divisible by 5.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *Base case.* $$5 - 1 = 4 = 4 \cdot 1$$. *Step.* Assume $$5^k - 1 = 4m$$ for an integer m, so $$5^k = 4m + 1$$. Then

$$\begin{aligned} 5^{k+1} - 1 &= 5\,(4m + 1) - 1 \\[4pt] &= 20m + 4 \\[4pt] &= 4\,(5m + 1) \end{aligned}$$

(b) *Base case.* $$1 + 2 = 3$$. *Step.* Assume $$k^3 + 2k = 3m$$ for an integer m. Multiply out the next case, and collect the old expression:

$$\begin{aligned} (k + 1)^3 + 2(k + 1) &= (k^3 + 2k) + 3k^2 \\[4pt] &\quad {} + 3k + 3 \\[4pt] &= 3\,(m + k^2 + k + 1) \end{aligned}$$

(c) *Base case.* $$7 - 2 = 5$$. *Step.* Assume $$7^k - 2^k = 5m$$ for an integer m. In $$7^{k+1} - 2^{k+1} = 7 \cdot 7^k - 2 \cdot 2^k$$ the old expression does not appear by itself. Take away $$7 \cdot 2^k$$ and add it again:

$$\begin{aligned} &7 \cdot 7^k - 7 \cdot 2^k + 7 \cdot 2^k - 2 \cdot 2^k \\[4pt] &\quad = 7\,(7^k - 2^k) + 5 \cdot 2^k = 5\,(7m + 2^k) \end{aligned}$$

The way of (a) works here too. Read the hypothesis as $$7^k = 5m + 2^k$$ and put it in: $$7\,(5m + 2^k) - 2 \cdot 2^k = 35m + 5 \cdot 2^k$$. That is the same number. Why add and take away just $$7 \cdot 2^k$$? The hypothesis is about $$7^k - 2^k$$, and there are seven of the $$7^k$$. So each of the seven needs its own $$2^k$$ to go with it.

In each part the bracket at the end is an integer, so the next case is divisible as claimed.

**Check.** (a) $$5^3 - 1 = 124 = 4 \cdot 31$$. (b) $$4^3 + 8 = 72 = 3 \cdot 24$$. (c) $$7^3 - 2^3 = 335 = 5 \cdot 67$$.

**Answer:** All three are proved. Each step made the old expression appear inside the new one. In (c) you can put the hypothesis in as in (a), or take a term away and add it again.

</details>

**3.** (a) Prove that $$2^n \ge n + 1$$ for every whole number $$n \ge 0$$. (b) For which whole numbers $$n \ge 1$$ is $$3^n > n^3$$? Find out with a table, prove what you find, and say which cases your induction covers and which it does not.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *Base case.* For $$n = 0$$: $$\;2^0 = 1 \ge 0 + 1$$. *Step.* Let $$k \ge 0$$, and assume $$2^k \ge k + 1$$. Then

$$2^{k+1} = 2 \cdot 2^k \ge 2\,(k + 1) = 2k + 2 \ge k + 2$$

The last step holds because $$k \ge 0$$. And $$k + 2 = (k + 1) + 1$$, which is the aim.

(b) The table:

| n | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| $$3^n$$ | 3 | 9 | 27 | 81 | 243 |
| $$n^3$$ | 1 | 8 | 27 | 64 | 125 |

It is true for 1 and 2, false for 3, where both sides are 27, and true for 4 and 5. The claim to prove: $$3^n > n^3$$ for every $$n \ge 4$$.

*Base case.* $$3^4 = 81 > 64 = 4^3$$.

*Step.* Let $$k \ge 4$$, and assume $$3^k > k^3$$. Then $$3^{k+1} = 3 \cdot 3^k > 3k^3$$. It remains to show that $$3k^3 \ge (k + 1)^3$$. Multiply out: $$(k + 1)^3 = k^3 + 3k^2 + 3k + 1$$. For $$k \ge 3$$ each of the last two pieces is at most $$k^3$$:

$$\begin{aligned} &3k^2 \le k \cdot k^2 = k^3 \\[4pt] &\text{and}\quad 3k + 1 \le 4k \le k^2 \cdot k = k^3 \end{aligned}$$

So $$(k + 1)^3 \le 3k^3 < 3^{k+1}$$.

The induction covers every $$n \ge 4$$. The cases 1 and 2 are settled by the table, and not by the induction. The step is valid from $$k = 3$$ on, as in Step 5, but $$P(3)$$ is false, so it cannot serve as a base.

**Check.** $$3^6 = 729 > 216 = 6^3$$. For (a): $$2^5 = 32 \ge 6$$.

**Answer:** (a) Proved. (b) $$3^n > n^3$$ holds for $$n = 1$$, for $$n = 2$$ and for every $$n \ge 4$$. It fails only for $$n = 3$$.

</details>

**4.** Somebody has proved the step for a statement $$P(n)$$: for every $$k \ge 1$$, if $$P(k)$$ then $$P(k + 1)$$. There is no base case. For each question, answer "certainly true", "certainly false" or "cannot be decided".

(a) It is known that $$P(7)$$ is true. What about $$P(100)$$? What about $$P(3)$$?

(b) Forget (a). It is known that $$P(20)$$ is false. What about $$P(12)$$? What about $$P(25)$$?

(c) What would you conclude if you were told that $$P(7)$$ is true and that $$P(20)$$ is false?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$P(100)$$ is certainly true: start at 7 and use the step 93 times. $$P(3)$$ cannot be decided. The chain runs upward only, and nothing reaches from 7 down to 3.

(b) $$P(12)$$ is certainly false. If it were true, eight uses of the step would make $$P(20)$$ true, and it is not. This is the step read as a contrapositive (lesson 2.7): if $$P(k + 1)$$ is false, then $$P(k)$$ is false. $$P(25)$$ cannot be decided.

(c) The two facts contradict each other, because $$P(7)$$ forces $$P(20)$$. So one of the two is wrong, or the proof of the step has an error.

**Check.** Two statements that fit the facts of (a) and differ on $$P(3)$$. Let $$P(n)$$ be "$$n \ge 5$$": the step holds, $$P(7)$$ is true and $$P(3)$$ is false. Let $$P(n)$$ be "$$n \ge 1$$": the step holds, $$P(7)$$ is true and $$P(3)$$ is true. So $$P(3)$$ really is open.

**Answer:** (a) $$P(100)$$ is certainly true, and $$P(3)$$ cannot be decided. (b) $$P(12)$$ is certainly false, and $$P(25)$$ cannot be decided. (c) The information is inconsistent. Truth travels up the chain, and falsehood travels down.

</details>

**5.** Find the mistake. A student writes:

> Claim: $$2 + 4 + 6 + \dots + 2n = n^2 + n + 1$$ for every $$n \ge 1$$.
>
> Proof. Assume it holds for k. Then
>
> $$\begin{aligned} &2 + 4 + \dots + 2k + 2(k + 1) \\[4pt] &\quad = (k^2 + k + 1) + (2k + 2) \\[4pt] &\quad = k^2 + 3k + 3 \\[4pt] &\quad = (k + 1)^2 + (k + 1) + 1 \end{aligned}$$
>
> That is the claim for $$k + 1$$. ∎

(a) Check the algebra of the step. (b) Test the claim for n = 1, 2 and 3. (c) What is missing? What is the true formula? What does the student's step really prove?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$(k + 1)^2 + (k + 1) + 1 = k^2 + 2k + 1 + k + 1 + 1 = k^2 + 3k + 3$$. The algebra is right, and the step is a valid argument.

(b) For $$n = 1$$ the sum is 2 and the formula gives 3. For $$n = 2$$: 6 and 7. For $$n = 3$$: 12 and 13. The formula is 1 too large every time.

(c) The base case is missing, and it fails: $$2 \ne 3$$. The true formula is $$n^2 + n$$, which is twice the sum $$1 + 2 + \dots + n$$ of lesson 5.3.

The step proves this: if the formula were right for one k, it would be right for every later k. It was never right, and the step hands the error of 1 from each case to the next. In fact the same step works for $$n^2 + n + c$$ with any constant c, because the c is simply carried along. The step fixes the formula up to a constant, and the base case picks the constant.

*How to notice:* do the base case first, with numbers. It takes one line, and here it would have ended the matter.

**Check.** The step with c: $$\;(k^2 + k + c) + (2k + 2) = (k + 1)^2 + (k + 1) + c$$. Both sides are $$k^2 + 3k + 2 + c$$. And $$n^2 + n$$ for $$n = 3$$ gives 12.

**Answer:** The step is correct, but there is no base case, and the claim is false for every n. The true sum is $$n^2 + n$$.

</details>

### In the wild

**6.** A round pizza is cut with n straight cuts, each from edge to edge.

(a) Show that n cuts make at most $$\tfrac{n(n+1)}{2} + 1$$ pieces. Adapt the proof of Step 7, and say what changes. (b) How many cuts do you need for at least 100 pieces? (c) One caterer says: "7 cuts gave me 30 pieces." Another says: "7 cuts gave me 20 pieces." Which of them can be right, and what does the number tell you about the cuts?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$P(n)$$: any n cuts make at most $$\tfrac{n(n+1)}{2} + 1$$ pieces.

*Base case.* No cut leaves 1 piece, and the formula gives 1.

*Step.* Let $$k \ge 0$$, and assume $$P(k)$$. Take any $$k + 1$$ cuts, and take one of them away. Call it L. By the hypothesis the other k cuts make at most $$\tfrac{k(k+1)}{2} + 1$$ pieces. Now put L back. It crosses each of the other k cuts at most once inside the pizza. So there are at most k crossing points on L, and they cut L into at most $$k + 1$$ parts. Each part cuts one old piece in two. So L adds at most $$k + 1$$ pieces, and

$$\frac{k(k+1)}{2} + 1 + (k + 1) = \frac{(k+1)(k+2)}{2} + 1$$

What changes: "exactly" becomes "at most" in three places. Two cuts may miss each other inside the pizza, and three cuts may meet in one point. Both make fewer parts of L. The largest number is reached when every two cuts cross inside the pizza and no three cross in one point.

(b) $$\tfrac{n(n+1)}{2} + 1 \ge 100$$ means $$n(n + 1) \ge 198$$. Now $$13 \cdot 14 = 182$$ is too small and $$14 \cdot 15 = 210$$ is enough. Thirteen cuts make at most 92 pieces, and fourteen can make 106.

(c) Seven cuts make at most $$\tfrac{7 \cdot 8}{2} + 1 = 29$$ pieces. So 30 is impossible. 20 is possible. It tells you that not every pair of cuts crossed in a point of its own inside the pizza.

**Check.** Three cuts: at most $$\tfrac{3 \cdot 4}{2} + 1 = 7$$ pieces, which you can confirm on paper in a minute. Three cuts through the centre give only 6.

**Answer:** (a) Proved. (b) 14 cuts. (c) The first caterer miscounted, because 29 is the most. The second can be right, with some cuts that did not cross or with several crossing in one point.

</details>

**7.** A bar of chocolate has 4 rows of 6 squares. You break a piece along one of its lines into two pieces. Then you pick up any piece and break it, and so on, until there are 24 single squares. You never break two pieces at once.

(a) Take a small bar of 2 rows of 3 squares and count the breaks for two different orders of breaking. (b) Prove by strong induction that a piece of n squares always takes exactly $$n - 1$$ breaks, whatever the order. (c) How many breaks does the large bar take? (d) Find a proof of (b) in two sentences, without induction.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) First order: break the bar into its two rows (1 break), then each row of 3 into squares (2 breaks each). That is $$1 + 2 + 2 = 5$$. Second order: break off the columns (2 breaks give three pieces of 2 squares), then each piece in two (3 breaks). That is $$2 + 3 = 5$$ again.

(b) $$P(n)$$: every piece of n squares takes exactly $$n - 1$$ breaks, whatever the order.

*Base case.* A single square takes 0 breaks, and $$1 - 1 = 0$$.

*Step.* Let $$k \ge 1$$, and assume $$P(j)$$ for every j from 1 to k. Take a piece of $$k + 1$$ squares. The first break makes two pieces, with a and b squares, where $$a + b = k + 1$$. Both a and b are at least 1, so both are at most k. By the hypothesis the two pieces take $$a - 1$$ and $$b - 1$$ breaks, whatever the order. With the first break:

$$1 + (a - 1) + (b - 1) = a + b - 1 = k$$

That is $$(k + 1) - 1$$. Strong induction is needed because a and b can be any sizes from 1 to k. The step cannot count on the case k alone.

(c) $$24 - 1 = 23$$ breaks.

(d) Every break turns one piece into two, so it raises the number of pieces by exactly 1. The number of pieces goes from 1 to n, so there are $$n - 1$$ breaks.

**Check.** The small bar has 6 squares, and both orders took $$6 - 1 = 5$$ breaks.

**Answer:** (b) Proved. (c) 23 breaks, in any order. (d) Count the pieces: each break adds one. Induction is not always the shortest proof. The same count shows that a knockout tournament with n players has $$n - 1$$ matches, because each match removes one player.

</details>

**8.** You look for a name in a sorted list. Compare it with the middle entry. Either that is the name, or you know which side it must be on, and you go on with that side alone. Let $$P(m)$$ be the statement: in a sorted list of at most $$2^m - 1$$ names, at most m comparisons find the name or show that it is not there.

(a) Prove $$P(m)$$ for every $$m \ge 1$$ by induction on m. (b) How many comparisons are enough for a million names, and for a thousand million? (c) Lesson 4.3 said that halving a list of N names takes about $$\log_2 N$$ steps. How does that fit with (b)?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *Base case.* For $$m = 1$$ the list has at most $$2^1 - 1 = 1$$ name. One comparison settles it.

*Step.* Let $$k \ge 1$$, and assume $$P(k)$$. Take a sorted list of N names with $$N \le 2^{k+1} - 1$$. Compare with the middle entry: 1 comparison. If that is not the name, $$N - 1 \le 2^{k+1} - 2$$ names are left, split between the two sides as evenly as can be. The larger side has at most half of $$2^{k+1} - 2$$, and that is $$2^k - 1$$. The side you go on with is a sorted list of at most $$2^k - 1$$ names, so by the hypothesis at most k more comparisons are enough. Together that is at most $$k + 1$$.

(b) $$2^{20} - 1 = 1{,}048{,}575$$ is at least a million, so 20 comparisons are enough. $$2^{30} - 1 = 1{,}073{,}741{,}823$$ is at least a thousand million, so 30 are enough.

(c) m comparisons are enough when $$2^m - 1 \ge N$$, which means $$m \ge \log_2 (N + 1)$$. For a million names $$\log_2 1{,}000{,}001 \approx 19.93$$, and the next whole number is 20.

**Check.** A list of 3 names, $$m = 2$$: the middle one, then one of the others. Two comparisons. And $$2^{19} - 1 = 524{,}287$$ is less than a million, so the proof promises nothing for 19.

**Answer:** (a) Proved. (b) 20 and 30. (c) The count is $$\log_2 (N + 1)$$ rounded up. Note the words "at most" in $$P(m)$$. They were chosen so that the hypothesis fits a half of any size. Choosing the statement well is part of the proof.

</details>

**9.** A hardware shop sells a certain bolt only in packs of 4 and in packs of 5.

(a) Which numbers of bolts from 1 to 20 can you buy exactly? (b) Prove that you can buy every number from 12 on. How many base cases do you need, and why? (c) Does your proof show that you cannot buy exactly 11?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) You can buy 4, 5, 8, 9, 10 and every number from 12 to 20. You cannot buy 1, 2, 3, 6, 7 or 11.

(b) $$P(n)$$: n bolts can be bought exactly. The idea for the step: n bolts are $$n - 4$$ bolts and one more pack of 4. The step reaches back by 4, so it needs 4 base cases.

*Base cases.* $$12 = 4 + 4 + 4$$, $$\;13 = 4 + 4 + 5$$, $$\;14 = 4 + 5 + 5$$, $$\;15 = 5 + 5 + 5$$.

*Step.* Let $$k \ge 15$$, and assume $$P(j)$$ for every j from 12 to k. Then $$k + 1 \ge 16$$, so $$(k + 1) - 4 = k - 3$$ is at least 12 and at most k. By the hypothesis $$k - 3$$ bolts can be bought. One more pack of 4 makes $$k + 1$$.

(c) No. The induction proves what can be done, from 12 on. That 11 cannot be done needs its own argument, and here a short search does it. Use no pack of 5, or one, or two. That leaves 11, 6 or 1 bolts for the packs of 4, and none of these is a multiple of 4.

**Check.** The base cases use 0, 1, 2 and 3 packs of 5. Test a larger number through the step: $$23 \to 19 \to 15$$, so $$23 = 5 + 5 + 5 + 4 + 4$$.

**Answer:** (a) All numbers except 1, 2, 3, 6, 7 and 11. (b) Proved, with four base cases, because the step reaches four back. (c) No. A proof that something is possible from some point on says nothing about the cases before that point.

</details>

**10.** A surveyor measures a plot of land with 7 straight sides. All its corners point outward. At each corner she measures the angle inside the plot.

(a) Prove by induction: the inside angles of a polygon with $$n \ge 3$$ corners, all pointing outward, add up to $$(n - 2) \cdot 180°$$. Take as known that the angles of a triangle add up to 180°. (b) Six of her angles are 135.0°, 120.5°, 141.0°, 118.5°, 132.5° and 124.0°. What should the seventh be? (c) She measures the seventh as 129.3°. What does that tell her, and what does it not tell her?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$P(n)$$: in every polygon with n corners, all pointing outward, the inside angles add up to $$(n - 2) \cdot 180°$$.

*Base case.* A triangle: $$(3 - 2) \cdot 180° = 180°$$, which is the known fact.

*Step.* Let $$k \ge 3$$, and assume $$P(k)$$. Take any such polygon with $$k + 1$$ corners. Pick a corner B, and call its two neighbours A and C. Cut along the straight line from A to C. It runs inside the polygon, because all the corners point outward. The cut takes off the triangle ABC, and it leaves a polygon with k corners, all pointing outward.

{% include figure.html name="ind-polygon" caption="A cut between two corners that have one corner between them takes off a triangle and leaves a polygon with one corner fewer." %}

The angle at B belongs to the triangle. The angles at A and at C are each split between the triangle and the smaller polygon. All other angles belong to the smaller polygon. So the angles of the large polygon are the angles of the two parts together:

$$(k - 2) \cdot 180° + 180° = \big((k + 1) - 2\big) \cdot 180°$$

(b) The seven angles should add up to $$(7 - 2) \cdot 180° = 900°$$. The six add up to 771.5°. So the seventh should be $$900° - 771.5° = 128.5°$$.

(c) Her seven angles add up to 900.8°. The sum is 0.8° too large, so there is measuring error of 0.8° in total. It does not tell her which angle is off, or whether one angle carries all of it. The seventh angle is as likely to be right as any other. And 0.8° is only what is left after errors up and errors down have cancelled. One angle may be 2° too large and another 1.2° too small. So even a sum of exactly 900° would not prove that every angle is right. It would only fail to show an error.

**Check.** A square: four right angles make 360°, and $$(4 - 2) \cdot 180° = 360°$$. The six angles: $$135 + 120.5 + 141 = 396.5$$, and $$118.5 + 132.5 + 124 = 375$$, together 771.5.

**Answer:** (a) Proved. (b) 128.5°. (c) The errors do not cancel, and 0.8° is left over. Where the errors sit, and how large each one is, cannot be decided from the sum.

</details>

### Stretch

**11.** Find the mistake.

> Claim: for every number $$a \ne 0$$ and every whole number $$n \ge 0$$, $$\;a^n = 1$$.
>
> Proof, by strong induction on n. Base case: $$a^0 = 1$$. Step: assume $$a^j = 1$$ for every j from 0 to k. Then
>
> $$a^{k+1} = \frac{a^k \cdot a^k}{a^{k-1}} = \frac{1 \cdot 1}{1} = 1$$
>
> So $$a^n = 1$$ for every n. ∎

The claim is false: $$2^1 = 2$$. (a) Is the first equals sign in the step right? (b) Find the smallest case that fails and the k of the step that leads into it. Which case does that step lean on? (c) How many base cases would this step need? What does the argument prove once it has them?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Yes. By the laws of powers (lesson 1.2) the exponents give $$k + k - (k - 1) = k + 1$$.

(b) The smallest failing case is $$n = 1$$, and the step that leads into it has $$k = 0$$. With $$k = 0$$ the step reads

$$a^1 = \frac{a^0 \cdot a^0}{a^{-1}}$$

It leans on $$a^{-1}$$, the case $$j = -1$$. The hypothesis covers j from 0 to k only. Nothing was assumed about $$a^{-1}$$, and it is $$\tfrac1a$$, which is 1 only when $$a = 1$$. For $$k \ge 1$$ the step leans on the cases k and $$k - 1$$, and both are covered. So the step is valid for every $$k \ge 1$$ and fails for $$k = 0$$ only.

(c) The step reaches back by two, to the case $$k - 1$$. So it needs two base cases, $$n = 0$$ and $$n = 1$$. The second says $$a^1 = 1$$, and that holds only for $$a = 1$$. With both base cases the argument proves that every power of 1 is 1.

*How to notice:* list the cases that the step leans on, here k and $$k - 1$$, and check them at the smallest k. This is the horses of Example 3 in a strong induction.

**Check.** With $$a = 2$$ and $$k = 1$$ the step itself is fine as an "if … then": if $$2^0 = 1$$ and $$2^1 = 1$$, then $$2^2 = \tfrac{1 \cdot 1}{1} = 1$$. Its "if" part is false, so it proves nothing about $$2^2$$.

**Answer:** The step for $$k = 0$$ uses $$a^{-1}$$, which the hypothesis does not cover. With the two base cases that the step needs, the argument only proves that all powers of 1 are 1.

</details>

**12.** Lesson 2.6 began with points on a circle. Join every pair of n points by a straight line, with no three lines through one point inside the circle. The regions came out as 1, 2, 4, 8, 16 and then 31. Now settle the matter. Write $$R(n)$$ for the number of regions.

{% include figure.html name="ind-circle" caption="Four, five and six points on a circle, every pair joined. The count doubles up to five points and then stops doubling." %}

(a) Add a new point to n points. Number the old points 1 to n in order round the circle, starting beside the new point. Show that the line from the new point to old point i crosses $$(i - 1)(n - i)$$ old lines, and that it adds $$(i - 1)(n - i) + 1$$ regions. (b) Add up over i with the formulas of lesson 5.3, and show that the new point adds $$n + \tfrac{n(n-1)(n-2)}{6}$$ regions. Test this against 1, 2, 4, 8, 16, 31. (c) Prove by induction that

$$R(n) = 1 + \frac{n(n-1)}{2} + \frac{n(n-1)(n-2)(n-3)}{24}$$

(d) Why did the count look like doubling? What is $$R(10)$$?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The new line runs from the new point to old point i. On one side of it lie the old points 1 to $$i - 1$$, and on the other side the old points $$i + 1$$ to n. An old line crosses the new line inside the circle exactly when it has one end on each side. There are $$(i - 1)(n - i)$$ such lines: choose the end on one side and the end on the other. The other new lines all start at the new point, so they do not cross this one inside the circle.

The crossing points are all different, because no three lines pass through one point. So they cut the new line into $$(i - 1)(n - i) + 1$$ parts, and each part cuts one region in two.

(b) Add over i from 1 to n. The ones add up to n. In the rest, write $$j = i - 1$$, which runs from 0 to $$n - 1$$:

$$\sum_{j=0}^{n-1} j\,(n - 1 - j) = (n - 1) \sum_{j=0}^{n-1} j \;-\; \sum_{j=0}^{n-1} j^2$$

With the sums of lesson 5.3, taken up to $$n - 1$$:

$$\begin{aligned} &(n - 1) \cdot \frac{(n-1)\,n}{2} - \frac{(n-1)\,n\,(2n-1)}{6} \\[4pt] &\quad = \frac{n(n-1)}{6}\,\big(3(n - 1) - (2n - 1)\big) \\[4pt] &\quad = \frac{n(n-1)(n-2)}{6} \end{aligned}$$

So the new point adds $$n + \tfrac{n(n-1)(n-2)}{6}$$ regions. For n = 1 to 5 that is 1, 2, 4, 8 and 15. Starting from $$R(1) = 1$$ the totals are 2, 4, 8, 16 and 31, as counted.

(c) *Base case.* One point, no line, one region. The formula gives $$1 + 0 + 0 = 1$$.

*Step.* Let $$k \ge 1$$, and assume the formula for every arrangement of k points. Take any arrangement of $$k + 1$$ points, and take one point away with its lines. The hypothesis gives $$R(k)$$ for the rest, and by (b) the point that comes back adds $$k + \tfrac{k(k-1)(k-2)}{6}$$. Compare this with what the formula must grow by from k to $$k + 1$$. Its second term grows by

$$\begin{aligned} &\frac{(k+1)\,k}{2} - \frac{k\,(k-1)}{2} \\[4pt] &\quad = \frac{k}{2}\,\big((k + 1) - (k - 1)\big) = k \end{aligned}$$

and its third term grows by

$$\begin{aligned} &\frac{k(k-1)(k-2)}{24}\,\big((k + 1) - (k - 3)\big) \\[4pt] &\quad = \frac{k(k-1)(k-2)}{6} \end{aligned}$$

The two amounts are the same. So the formula holds for $$k + 1$$ points.

(d) For n from 1 to 4 the new point adds 1, 2, 4 and 8 regions, and that happens to be the number of regions that were already there. So the count doubles four times. The fifth point adds 15, and not 16. $$R(10) = 1 + 45 + 210 = 256$$. That is a power of 2 once more, but it is $$2^8$$, only half of the $$2^9$$ that doubling would give.

**Check.** $$R(6) = 1 + 15 + 15 = 31$$ and $$R(7) = 1 + 21 + 35 = 57$$. From 6 points to 7 the formula of (b) adds $$6 + 20 = 26$$, and $$31 + 26 = 57$$.

**Answer:** (c) Proved. (d) The added amount equals the old total for the first four steps only. $$R(10) = 256$$. The cases gave the wrong formula, and the step, taken seriously, gave the right one.

</details>

**13.** A board has $$2^n$$ rows of $$2^n$$ squares, and one square has been removed. The pieces to cover it with are L-shaped: three squares round a corner.

(a) Prove by induction on n that the board can be covered exactly, with no overlap and nothing sticking out, wherever the removed square was. (b) How many pieces does it take? Which fact of Step 6 follows from that without any algebra? How many pieces for 8 rows of 8? (c) A friend wants to prove less: "the board with one of its four middle squares removed can be covered". Why does the induction not go through for this weaker claim by itself?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$P(n)$$: every board of $$2^n$$ by $$2^n$$ squares with any one square removed can be covered.

*Base case.* A board of 2 by 2 without one square is one L-shaped piece.

*Step.* Let $$k \ge 1$$, and assume $$P(k)$$. Take a board of $$2^{k+1}$$ by $$2^{k+1}$$ with one square removed. Cut it into four quarters, each $$2^k$$ by $$2^k$$. The removed square lies in one of them. Put one piece at the centre of the board so that it covers one square in each of the other three quarters: the three squares that meet at the centre. Now every quarter is a board of $$2^k$$ by $$2^k$$ with exactly one square that needs no covering. By the hypothesis each quarter can be covered.

{% include figure.html name="ind-ltile" caption="The step for a board of 8 by 8. One piece at the centre leaves four boards of 4 by 4, each with one square taken care of." %}

(b) There are $$4^n - 1$$ squares to cover, and each piece covers 3. So it takes $$\tfrac{4^n - 1}{3}$$ pieces. Since the covering exists, that is a whole number: $$4^n - 1$$ is divisible by 3. For 8 by 8: $$\tfrac{63}{3} = 21$$ pieces.

(c) In the step, three of the quarters lack a corner square, and the fourth lacks whichever square was removed. The weaker hypothesis speaks only about middle squares, so it says nothing about these quarters. The stronger claim, "any square", is the one that can be proved, because it gives the step a stronger hypothesis to use.

**Check.** A board of 4 by 4: one piece at the centre and one in each quarter make 5, and $$\tfrac{16 - 1}{3} = 5$$. The count by the step: $$1 + 4 \cdot \tfrac{4^k - 1}{3} = \tfrac{4^{k+1} - 1}{3}$$.

**Answer:** (a) Proved. (b) $$\tfrac{4^n - 1}{3}$$ pieces, 21 for 8 by 8, and so $$4^n - 1$$ is divisible by 3. (c) A weaker claim gives a weaker hypothesis. When a step fails because the hypothesis says too little, try to prove more.

</details>

## In a paper

C. A. R. Hoare, "An Axiomatic Basis for Computer Programming", Communications of the ACM, volume 12, number 10, October 1969.

The paper sets out axioms and rules with which properties of a program can be proved, in the way theorems are proved in mathematics. It describes what programmers did at the time:

> At present, the method which a programmer uses to convince himself of the correctness of his program is to try it out in particular cases and to modify it if the results produced do not correspond to his intentions. After he has found a reasonably wide variety of example cases on which the program seems to work, he believes that it will always work.

That is Step 1 of this lesson, said about programs. The paper proposes to prove programs instead, with a small set of rules. Its rule for a loop "while B do S", which repeats the statement S as long as the condition B is true, is introduced like this:

> Suppose P to be an assertion which is always true on completion of S, provided that it is also true on initiation. Then obviously P will still be true after any number of iterations of the statement S (even no iterations). Furthermore, it is known that the controlling condition B is false when the iteration finally terminates.

**Read it with this lesson.**

- "True on completion of S, provided that it is also true on initiation" is the step: if P holds before one pass of the loop, it holds after that pass.
- "Even no iterations" is the base case. After zero passes P is true because it was true before the loop began. The rule takes that as given, so in a proof you have to show it.
- "Obviously" stands for the induction itself. It runs over the number of passes.
- An assertion P of this kind is called a loop invariant today.

The paper's example is a program that divides x by y by taking y away again and again. In the paper's notation, where ":=" gives a variable a new value:

> ((r := x; q := 0); while y ≤ r do (r := r − y; q := 1 + q))

The paper says about it: "when it terminates, we can recover the numerator x by adding to the remainder r the product of the divisor y and the quotient q (i.e. x = r + y × q). Furthermore, the remainder is less than the divisor." All variables stand for whole numbers that are not negative.

The paper is also plain about what such a proof leaves open:

> Another deficiency in the axioms and rules quoted above is that they give no basis for a proof that a program successfully terminates.

<details class="check" markdown="1">
<summary>Work it: (a) Run the program by hand for x = 17 and y = 5. (b) Prove by induction on the number of passes that x = r + y × q holds after every pass. (c) Why is r less than y at the end? (d) What happens for y = 0, and what does the proof of (b) say then? Then open.</summary>

(a) Write the pair (r, q) after each pass.

| Passes | r | q | $$r + 5q$$ | Is $$5 \le r$$? |
| --- | --- | --- | --- | --- |
| 0 | 17 | 0 | 17 | yes |
| 1 | 12 | 1 | 17 | yes |
| 2 | 7 | 2 | 17 | yes |
| 3 | 2 | 3 | 17 | no, stop |

The quotient is 3 and the remainder is 2.

(b) $$P(n)$$: after n passes, $$x = r + y\,q$$.

*Base case.* After 0 passes $$r = x$$ and $$q = 0$$, so $$r + y\,q = x + 0 = x$$.

*Step.* Assume that $$x = r + y\,q$$ holds after k passes, and that the loop makes one more pass. The pass replaces r by $$r - y$$ and q by $$q + 1$$. For the new values:

$$\begin{aligned} (r - y) + y\,(q + 1) &= r - y + y\,q + y \\[4pt] &= r + y\,q \\[4pt] &= x \end{aligned}$$

So the equation holds after $$k + 1$$ passes. By induction it holds after any number of passes.

(c) The loop goes on while $$y \le r$$. When it has stopped, that condition is false, so $$r < y$$. This is the paper's "the controlling condition B is false when the iteration finally terminates".

(d) For $$y = 0$$ the condition $$0 \le r$$ is always true, and a pass changes r by nothing. The loop never stops. The proof of (b) is still correct: $$x = r + 0 \cdot q$$ holds after every pass, for ever. An invariant says what is true if and when the loop stops. That the loop stops needs an argument of its own. For $$y \ge 1$$ it is short: each pass lowers r by at least 1, and r never goes below 0, because a pass happens only when $$y \le r$$. So there are at most x passes.

**Check.** $$17 = 2 + 5 \cdot 3$$, and $$2 < 5$$.

**Answer:** (a) Quotient 3, remainder 2. (b) Proved, by induction on the number of passes. (c) Because the loop stopped. (d) For $$y = 0$$ the loop runs for ever while the invariant stays true. The induction proves that the answer is right if the program stops, and not that it stops.

</details>

## In code

Optional. Nothing later depends on it.

The first function is the paper's program, with the invariant checked before the loop and after every pass. The second is the plan for the Tower of Hanoi from Example 2. It calls itself for a tower that is one disc smaller, and it answers a tower of no discs directly.

```python
def divide(x, y):
    """Quotient and remainder by repeated subtraction (Hoare 1969)."""
    r, q = x, 0
    assert x == r + y * q        # the base case: true after no passes
    while y <= r:
        r, q = r - y, q + 1
        assert x == r + y * q    # the step: still true after this pass
    return q, r


def hanoi(n, start="A", spare="B", goal="C"):
    """The moves that take a tower of n discs from start to goal."""
    if n == 0:
        return []
    return (hanoi(n - 1, start, goal, spare)
            + [(start, goal)]
            + hanoi(n - 1, spare, start, goal))


if __name__ == "__main__":
    print(divide(17, 5))
    print(hanoi(2))
    for n in range(1, 11):
        assert len(hanoi(n)) == 2 ** n - 1
    print(len(hanoi(10)))
```

```text
(3, 2)
[('A', 'B'), ('A', 'C'), ('B', 'C')]
1023
```

The loop over n checks ten cases of $$M(n) = 2^n - 1$$. After this lesson you know what that is worth: it is evidence, and the proof is in Example 2.

**Task.** Write a function `pay(n)` that returns how many 3-cent stamps and how many 5-cent stamps make n cents, for any $$n \ge 8$$. Let it follow the proof of Step 8: three base cases, and otherwise one more 3-cent stamp on top of `pay(n - 3)`. Test it for every amount from 8 to 199.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def pay(n):
    """How many 3-cent and 5-cent stamps make n cents, for n >= 8."""
    base = {8: (1, 1), 9: (3, 0), 10: (0, 2)}
    if n in base:
        return base[n]
    threes, fives = pay(n - 3)
    return threes + 1, fives


for n in range(8, 200):
    threes, fives = pay(n)
    assert 3 * threes + 5 * fives == n
print(pay(47))
```

```text
(14, 1)
```

The function is the proof, line for line. The dictionary holds the base cases, and the call `pay(n - 3)` is the induction hypothesis. Take one base case out of the dictionary and the function fails for a third of all amounts, because the calls run past 8 without landing.

</details>
