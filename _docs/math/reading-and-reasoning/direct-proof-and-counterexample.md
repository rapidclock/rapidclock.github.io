---
title: "Direct Proof and Counterexample"
description: "How to settle a 'for all' statement for good: refute it with one counterexample, or prove it with an argument about an arbitrary case. You learn to hunt for counterexamples at the edges, to write a direct proof by unpacking definitions and aiming at a target line, to split into cases, and to tell which of the two jobs a statement needs."
level: Beginner
time: 120 min
math: true
prereqs:
  - /math/reading-and-reasoning/definitions-theorems-proofs/
next:
  - /math/reading-and-reasoning/contradiction-and-contrapositive/
---

## The problem

Mark some points on a circle. Join every point to every other point with a straight line. Into how many regions is the disc cut?

{% include figure.html name="proofs-circle-pattern" caption="One to five points on a circle, every pair joined. The number under each circle is the number of regions." %}

One point gives 1 region, two points give 2, three give 4, four give 8, and five give 16. Before you read on, say how many regions six points give.

Nearly everybody says 32. The number doubles each time, the pattern has held five times in a row, and the formula is obvious: n points give $$2^{n-1}$$ regions.

{% include figure.html name="proofs-circle-six" caption="Six points, every pair joined, and the regions numbered. Count them." %}

There are **31**. You can move the six points around the circle as you like: you will never get 32. (If you space them perfectly evenly, three lines meet in the middle and you get only 30.) There is a correct formula. It only looks like the powers of 2 at the start, and Stage 5 finds it.

The last lesson said that examples are not a proof. This is what that looks like from the inside: a pattern so clean that checking the next case feels like a waste of time. A statement about all cases has only two honest endings. Somebody finds one case in which it fails, and it is dead. Or somebody gives an argument that covers every case at once, and it is a theorem.

**How do you settle a "for all" statement, one way or the other, for good?**

## Building the idea

### Step 1: One counterexample is enough

A statement "for all x, P(x)" claims something about every x. Its negation is "there is an x for which P(x) is false" ([lesson 2.4](/math/reading-and-reasoning/quantifiers/)). So to refute it you need one such x, and nothing more. That x is called a **counterexample**.

Most theorems have the shape "for all x: if A(x), then B(x)". A counterexample to such a statement must do two things:

1. It **meets every assumption**: A is true for it.
2. It **fails the conclusion**: B is false for it.

A case in which the assumption fails is not a counterexample, whatever the conclusion does. The triangle on the globe was no counterexample to the theorem about the angles of a triangle in a plane.

> **Claim.** For all real numbers x, $$x^2 \ge x$$.

Try $$x = \frac{1}{2}$$. It is a real number, so the assumption is met. And $$\left(\frac{1}{2}\right)^2 = \frac{1}{4}$$, which is smaller than $$\frac{1}{2}$$. The conclusion fails. The claim is false, and no number of cases in which it holds (2, 3, 10, −5, ...) can rescue it.

In everyday speech one exception "proves the rule". In mathematics one exception destroys it. What you can do afterwards is repair the statement: add an assumption that shuts the counterexample out. "For all real numbers x with $$x \ge 1$$" would do it here.

### Step 2: Hunt before you prove

When you meet a "for all" statement and do not know whether it is true, spend two minutes trying to break it before you spend twenty trying to prove it. Counterexamples live at the edges, so look there first.

| Try | Because |
| --- | --- |
| 0 and 1 | multiplying by them, and powers of them, behave unlike other numbers |
| negative numbers | squares and inequalities change their behaviour |
| fractions between 0 and 1 | squaring makes them smaller, not larger |
| 2, among the primes | it is the only even one |
| two equal values | "two numbers" does not say "two different numbers" |
| the smallest case that is allowed | the pattern often starts later |
| a very large case | the pattern may break late, as with the circle |

If the hunt succeeds, you are done. If it fails, you have not proved anything, but you have learned *why* the cases work, and that is usually the idea of the proof.

### Step 3: A direct proof starts at the assumption and aims at a target

To prove "if A, then B" **directly**, you assume A and work forward to B. The method has four moves.

1. **Assume.** Write down A for an arbitrary object: "Let n be any ...".
2. **Unpack.** Replace each word in A by its definition. Words become equations with letters.
3. **Aim.** Write down what B means by *its* definition. That is the shape of your last line. Now you know where the algebra has to go.
4. **Compute and repack.** Work from the unpacked assumption to the target shape, and say that it is the definition of B.

The third move is the one that people leave out, and it is the one that makes proofs easy. A proof is not a walk in the fog. Its first line and its last line are fixed before you start.

> **Theorem.** The sum of two odd integers is even.

*Assume:* m and n are odd integers. *Unpack:* by the definition of odd there are integers j and k with $$m = 2j + 1$$ and $$n = 2k + 1$$. *Aim:* "m + n is even" means $$m + n = 2 \times (\text{an integer})$$. So the algebra has to end with a factor 2 in front.

> **Proof.** Let m and n be odd integers. Then there are integers j and k with $$m = 2j + 1$$ and $$n = 2k + 1$$. So
>
> $$\begin{aligned} m + n &= (2j + 1) + (2k + 1) \\[4pt] &= 2j + 2k + 2 \\[4pt] &= 2\,(j + k + 1) \end{aligned}$$
>
> Since j and k are integers, $$j + k + 1$$ is an integer. So $$m + n$$ is 2 times an integer, and by definition it is even. ∎

Five lines, and every one has its reason: assumption, definition, algebra, a fact about integers, definition.

### Step 4: A new letter for every new thing

The proof used two letters, j and k. That was not decoration. The definition of odd says "there is an integer k with $$n = 2k + 1$$". For m there is such an integer, and for n there is one too, and nothing says that they are the same.

If you write $$m = 2k + 1$$ and $$n = 2k + 1$$ with the same k, you have quietly assumed $$m = n$$. Your proof then covers 3 + 3 and 7 + 7 and says nothing about 3 + 7. Problem 4 shows a false statement being "proved" in exactly this way.

The rule: each time you unpack "there exists", give the thing a letter that is not yet in use.

### Step 5: Divisibility, the definition behind many proofs

> **Definition.** Let a and b be integers, with $$a \neq 0$$. We say that *a divides b*, or that *b is divisible by a*, or that *b is a multiple of a*, if there is an integer c with $$b = a \cdot c$$. In symbols: $$a \mid b$$.

So $$3 \mid 12$$, because $$12 = 3 \cdot 4$$. And $$5 \mid 12$$ is false: $$12 = 5c$$ has the solution $$c = 2.4$$, which is not an integer. Test the edges: $$7 \mid 0$$ is true, because $$0 = 7 \cdot 0$$. Every integer except 0 divides 0.

Do not confuse $$a \mid b$$ with $$\frac{b}{a}$$. The first is a statement, true or false. The second is a number.

The definition turns a sentence about dividing into an equation about multiplying, and equations are what algebra can work with.

> **Theorem.** Let a, b and c be integers, with a and b not 0. If a divides b, and b divides c, then a divides c.
>
> **Proof.** Assume $$a \mid b$$ and $$b \mid c$$. By the definition there are integers s and t with $$b = a s$$ and $$c = b t$$. Put the first into the second: $$c = (a s)\,t = a\,(s t)$$. The number $$st$$ is an integer. So c is a times an integer, which means $$a \mid c$$. ∎

The target was "$$c = a \times (\text{an integer})$$", and the proof is the shortest way there. With numbers: 4 divides 12, and 12 divides 600, so 4 divides 600 without any division.

### Step 6: Cases, when one argument does not fit all

Sometimes there is no single calculation that works for every object. Then split the objects into **cases**, and give an argument for each. The proof is complete only if the cases together cover everything.

One fact of arithmetic stands behind most proofs by cases, and we take it over without proof. **Division with remainder:** let d be a positive whole number. Then every integer n can be written as $$n = dk + r$$ with an integer k and a remainder r from 0 to $$d - 1$$, and in only one way. For $$d = 2$$ it says that every integer is even or odd, and never both. It holds for negative integers too: $$-7 = 2 \times (-4) + 1$$. And d divides n exactly when the remainder is 0.

> **Theorem.** For every integer n, the number $$n^2 + n$$ is even.
>
> **Proof.** Every integer is even or odd.
>
> *Case 1: n is even.* Then $$n = 2k$$ for an integer k, and $$n^2 + n = 4k^2 + 2k = 2\,(2k^2 + k)$$, which is even.
>
> *Case 2: n is odd.* Then $$n = 2k + 1$$ for an integer k, and
>
> $$
> \begin{aligned}
> n^2 + n &= (4k^2 + 4k + 1) + (2k + 1) \\[4pt]
> &= 4k^2 + 6k + 2 = 2\,(2k^2 + 3k + 1)
> \end{aligned}
> $$
>
> which is even. The two cases cover all integers, so the statement holds for all of them. ∎

Useful ways to split:

| Split | Covers |
| --- | --- |
| even, odd | all integers |
| remainder 0, 1 or 2 on division by 3: $$n = 3k$$, $$3k + 1$$ or $$3k + 2$$ | all integers |
| negative, zero, positive | all real numbers |
| $$x \ge 0$$ and $$x < 0$$ | all real numbers, and it removes an absolute value |
| last digit 0, 1, ..., 9 | all whole numbers |

One consequence is easy to miss. If there are only finitely many cases and you check **all** of them, that is a proof. If the answer depends on nothing but the last digit, as in Example 1 below, then checking the ten possible last digits settles it for every whole number. Checking the numbers up to a million settles nothing beyond a million. The difference is whether the cases cover everything.

### Step 7: Which job does the statement need?

| The statement | To prove it | To refute it |
| --- | --- | --- |
| for all x, P(x) | an argument for an arbitrary x | one counterexample |
| there is an x with P(x) | one example, checked | an argument that every x fails |
| if A, then B | assume A, derive B | one case with A true and B false |

The first two rows are mirror images. A "for all" is hard to prove and easy to refute. A "there is" is easy to prove and hard to refute. To prove "there are integers x and y with $$6x + 15y = 3$$" you write down $$x = -2$$, $$y = 1$$ and check: $$-12 + 15 = 3$$. Nobody can ask how you found them. To prove that there are *no* integers with $$6x + 15y = 1$$ you need a theorem about all pairs, and Example 2 has it.

## Why it works

Why may a proof with letters be trusted for numbers that nobody ever tried?

Because the proof is a recipe. Take the proof in Step 3 and feed it two actual odd numbers, say $$m = 7$$ and $$n = 11$$. The definition gives $$j = 3$$ and $$k = 5$$. Each line of the proof becomes a line of arithmetic:

$$
\begin{aligned}
7 + 11 &= (2 \cdot 3 + 1) + (2 \cdot 5 + 1) = 2 \cdot 3 + 2 \cdot 5 + 2 \\[4pt]
&= 2\,(3 + 5 + 1) = 2 \cdot 9
\end{aligned}
$$

It is a correct verification that 18 is even. Feed it 1,001 and 4,444,443 and it produces another correct verification, and so on for every pair. No line of the proof used anything about m and n except that they are odd, so no pair of odd numbers can make a line fail. The letters are placeholders. It is the idea of [lesson 1.3](/math/algebra-refresher/expressions/), where an expansion such as $$(a + b)^2 = a^2 + 2ab + b^2$$ holds for whatever numbers you put in.

Compare the circle. "1, 2, 4, 8, 16" is five verifications, and nothing connects them. No line says *why* a sixth point must double the count. There is no recipe, so there is nothing to feed the sixth case into. That is the test for any argument that claims to cover all cases: can you turn it into a calculation for a case that the author never looked at?

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** To refute: one case that meets the assumptions and fails the conclusion. To prove: assume, unpack the definitions, write down the target shape, compute to it, repack. If one calculation does not fit all, split into cases that cover everything. Hunt first, at the edges.
</div>

## Worked by hand

### Example 1: The last digit of a product

A cashier multiplies 4,187 by 2,963 and gets 12,406,081. A quick test: the last digits of the factors are 7 and 3, and $$7 \times 3 = 21$$, which ends in 1. The result ends in 1 as well. The test rests on a claim that deserves a proof.

> **Theorem.** For whole numbers m and n, the last digit of $$m \cdot n$$ is the last digit of the product of their last digits.

**Asked.** A proof for all whole numbers m and n, and then what the test can and cannot tell the cashier.

**Plan.** A direct proof. *Unpack:* "the last digit of m is r" means $$m = 10a + r$$, with a whole number a and a digit r from 0 to 9. For n take new letters: $$n = 10b + s$$. *Aim:* two whole numbers have the same last digit exactly when their difference is a multiple of 10. So the target is $$mn = 10 \times (\text{a whole number}) + rs$$.

**Work.** Let m and n be whole numbers, $$m = 10a + r$$ and $$n = 10b + s$$ as in the plan. Multiply out:

$$
\begin{aligned}
m n &= (10a + r)(10b + s) \\[4pt]
&= 100ab + 10as + 10br + rs \\[4pt]
&= 10\,(10ab + as + br) + rs
\end{aligned}
$$

The bracket is a whole number. So $$mn$$ and $$rs$$ differ by a multiple of 10, and they have the same last digit. ∎

**Close.** Feed the proof a small case: $$m = 23$$, $$n = 14$$, so $$a = 2$$, $$r = 3$$, $$b = 1$$, $$s = 4$$. The last line says $$23 \times 14 = 10 \times (20 + 8 + 3) + 12 = 322$$, and $$23 \times 14$$ is 322. Its last digit is 2, the last digit of $$3 \times 4 = 12$$.

Now the use. The theorem says: if the result is right, then its last digit matches. Read it as a contrapositive: **if the last digit does not match, the result is wrong.** A result of 12,406,083 would be certainly wrong. The converse is not a theorem: 12,416,081 also ends in 1, and it is wrong too. The test can convict a result. It can never clear one.

The cashier's result passes the test, and here it happens to be right: $$4{,}187 \times 2{,}963 = 12{,}406{,}081$$.

### Example 2: A total that cannot be

In a quiz every question is worth 6 points or 15 points. One team reports a total of 200 points, a second team 201, and a third team 9. Which reports can be true?

**Asked.** For each total: can it be written as $$6x + 15y$$, where x and y count the questions answered?

**Plan.** Look for something that every possible total has in common. Both 6 and 15 are multiples of 3, so try to prove that every total is. Then use the theorem on the three reports, and watch what it can decide.

<details class="check" markdown="1">
<summary>Your move: state the theorem with its target line, and prove it. Then open.</summary>

> **Theorem.** For all integers x and y, 3 divides $$6x + 15y$$.

The target is $$6x + 15y = 3 \times (\text{an integer})$$.

**Proof.** Let x and y be integers. Then $$6x + 15y = 3\,(2x + 5y)$$, and $$2x + 5y$$ is an integer. So $$3 \mid 6x + 15y$$. ∎

</details>

<details class="check" markdown="1">
<summary>Your move: the report of 200. Then open.</summary>

$$200 = 3 \times 66 + 2$$, so 200 is not divisible by 3. By the theorem every possible total is divisible by 3. So 200 is not a possible total. The contrapositive did the work: not divisible by 3, therefore not of the form $$6x + 15y$$.

No search through combinations was needed, and no search could have been as sure.

</details>

<details class="check" markdown="1">
<summary>Your move: the reports of 201 and of 9. Then open.</summary>

Both are divisible by 3: $$201 = 3 \times 67$$ and $$9 = 3 \times 3$$. The theorem says "if it is a total, then it is divisible by 3". Both numbers satisfy the then-part, and from that **nothing follows**. Each needs its own look.

*201.* An existence statement: find x and y. One question of 15 leaves 186, and $$186 = 6 \times 31$$. So $$x = 31$$, $$y = 1$$ works, and 201 is possible.

*9.* The possible totals, in order, are 0, 6, 12, 15, 18, 21, ... A total of 9 would need $$y = 0$$, because 15 is already too much, and then $$6x = 9$$ has no whole solution. So 9 is not possible, although it is divisible by 3.

</details>

**Close.** *Check 201:* $$6 \times 31 + 15 \times 1 = 186 + 15 = 201$$. *Check the proof on a case:* $$x = 4$$, $$y = 2$$ gives 54, and $$54 = 3 \times 18 = 3\,(2 \cdot 4 + 5 \cdot 2)$$.

200 is impossible, by the theorem. 201 is possible, by an example. 9 is impossible, by a separate argument. One theorem, three reports, and it decided only the one in which its conclusion failed.

### Example 3: Prove it. Or should you?

A problem in [lesson 1.3](/math/algebra-refresher/expressions/) showed that the sum of any three whole numbers in a row is divisible by 3. "In a row" has a name: such numbers are called **consecutive**. A student extends the result:

> **Claim.** The sum of any four consecutive integers is divisible by 4.

Settle the claim.

Here is the plan. Work it before you open the solution.

**Plan.** Step 2 first: test a case or two before you try to prove anything. Then call the first integer n, write the sum with letters, and see what the algebra says about every case.

<details class="check" markdown="1">
<summary>Solution</summary>

**Asked.** Whether the claim is true, with a proof or a counterexample. And if it is false: what is true instead?

**The hunt.** $$1 + 2 + 3 + 4 = 10$$, and 10 is not divisible by 4. That is four consecutive integers, so the assumption is met, and the conclusion fails. The claim is false, and that single line is the whole refutation.

**What is true instead.** Let n be any integer. The four consecutive integers that start at n add up to

$$\begin{aligned} &n + (n + 1) + (n + 2) + (n + 3) = 4n + 6 \\[4pt] &\quad = 4\,(n + 1) + 2 \end{aligned}$$

So the sum is always 2 more than a multiple of 4.

> **Theorem.** The sum of four consecutive integers is **never** divisible by 4. It always leaves the remainder 2.

The claim was not just false in one case. It is false in every case.

**The wrong turn** is to start a proof because the claim sounds right and resembles a true one. You write "let n be an integer", reach $$4n + 6$$, and then stare at it and try to find a factor 4 that is not there. Ten seconds with 1, 2, 3, 4 would have saved it. *How to notice:* when the algebra will not reach the target shape, stop pushing and test a number. A proof that will not close is often a counterexample trying to get your attention.

**Check.** Another case, with negative numbers: $$-2 + (-1) + 0 + 1 = -2$$, and $$-2 = 4 \times (-1) + 2$$. Remainder 2, as the theorem says. And why does three work? $$3n + 3 = 3\,(n + 1)$$. Five works too: $$5n + 10 = 5\,(n + 2)$$. Four does not, because 6 is not a multiple of 4.

**Answer:** the claim is false, with $$1 + 2 + 3 + 4 = 10$$ as a counterexample. The sum of four consecutive integers always leaves the remainder 2 on division by 4.

</details>

## What people get wrong

- **Examples offered as a proof.** "It works for 1, 2, 3 and 10" settles nothing. *How to notice:* ask whether your argument could be fed a case that you have not looked at.
- **One letter for two things.** $$m = 2k + 1$$ and $$n = 2k + 1$$ makes m and n equal. *How to notice:* count the "there is" statements that you unpacked, and count your letters.
- **Starting from the conclusion.** A "proof" that begins with what is to be shown and arrives at $$0 = 0$$ has proved the converse at best. *How to notice:* the first line of a direct proof is the assumption. Problem 10 shows the repair.
- **A counterexample that misses the assumptions.** $$x = -1$$ does not refute a statement about positive x.
- **Cases that do not cover everything.** "n positive" and "n negative" forgets 0.
- **Algebra without the last sentence.** $$2\,(j + k + 1)$$ is even only because $$j + k + 1$$ is an integer. Say it. The sentence that repacks into the definition is part of the proof.
- **A passed test taken as a proof of correctness.** The last-digit test, a divisibility test, a checksum: they can show that something is wrong and can never show that it is right.
- **Pushing on when the proof will not close.** Then it is time to hunt again.

## Your turn

Before each problem, decide which job it is: a counterexample, a proof, or a decision between the two.

### Warm-up

**1.** Each claim is false. Give a counterexample, and say at which edge you found it.
(a) Every prime number is odd.
(b) For all real numbers x, $$2x > x$$.
(c) For all integers a, b and c: if a divides $$bc$$, then a divides b or a divides c.
(d) For all real numbers x and y: if $$x < y$$, then $$x^2 < y^2$$.
(e) For all whole numbers $$n \ge 1$$, $$2^n > n^2$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 2 is prime and even. The edge: the smallest prime.

(b) $$x = 0$$ gives $$0 > 0$$, false. Any negative number works too: $$x = -1$$ gives $$-2 > -1$$, false. The edge: zero and the negatives.

(c) $$a = 4$$, $$b = 2$$, $$c = 2$$: 4 divides $$bc = 4$$, but 4 does not divide 2. The edge: two equal values, and an a that is not prime.

(d) $$x = -3$$, $$y = 2$$: $$-3 < 2$$ is true, and $$9 < 4$$ is false. The edge: a negative number.

(e) $$n = 2$$: $$4 > 4$$ is false. Also $$n = 3$$ ($$8 > 9$$) and $$n = 4$$ ($$16 > 16$$). The edge: small cases. The claim holds for $$n = 1$$ and for every $$n \ge 5$$, so a test with large numbers only would have missed it.

**Check.** Each example meets the assumptions of its claim: 2 is a prime, 0 is a real number, 4, 2 and 2 are integers, $$-3 < 2$$, and $$2 \ge 1$$.

**Answer:** for example (a) 2, (b) 0, (c) $$a = 4$$, $$b = c = 2$$, (d) $$x = -3$$, $$y = 2$$, (e) $$n = 2$$.

</details>

**2.** Prove: the sum of an even integer and an odd integer is odd. Write the target line first.

<details class="check" markdown="1">
<summary>Solution</summary>

*Target:* $$m + n = 2 \times (\text{an integer}) + 1$$.

**Proof.** Let m be an even integer and n an odd integer. By the definitions there are integers j and k with $$m = 2j$$ and $$n = 2k + 1$$. Then

$$m + n = 2j + 2k + 1 = 2\,(j + k) + 1$$

Since $$j + k$$ is an integer, $$m + n$$ is odd by the definition. ∎

**Check.** Feed it $$m = 10$$, $$n = 7$$: $$j = 5$$, $$k = 3$$, and $$2\,(5 + 3) + 1 = 17$$, which is $$10 + 7$$.

**Answer:** the proof above. Two letters, j and k, because m and n are two things.

</details>

**3.** Let a, b and c be integers with $$a \neq 0$$. Prove: (a) if a divides b, then a divides $$bc$$. (b) If a divides b and a divides c, then a divides $$b - c$$. (c) Use (b) to decide, without dividing, whether 7 divides 679.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *Target:* $$bc = a \times (\text{an integer})$$. Assume $$a \mid b$$. Then $$b = a s$$ for an integer s. So $$bc = (a s)\,c = a\,(s c)$$, and $$sc$$ is an integer. Hence $$a \mid bc$$. ∎

(b) *Target:* $$b - c = a \times (\text{an integer})$$. Assume $$a \mid b$$ and $$a \mid c$$. Then $$b = a s$$ and $$c = a t$$ for integers s and t. So $$b - c = a s - a t = a\,(s - t)$$, and $$s - t$$ is an integer. Hence $$a \mid b - c$$. ∎

(c) $$679 = 700 - 21$$. 7 divides 700, because $$700 = 7 \times 100$$. 7 divides 21, because $$21 = 7 \times 3$$. By (b), 7 divides $$700 - 21 = 679$$.

**Check.** The proof of (b) even gives the quotient: $$s - t = 100 - 3 = 97$$, and $$7 \times 97 = 679$$.

**Answer:** proofs as above. (c) Yes, $$679 = 7 \times 97$$.

</details>

**4.** Here is a claim with a "proof".

> **Claim.** The product of any two even integers is a perfect square.
>
> **"Proof."** Let m and n be even integers. By the definition of even, $$m = 2k$$ and $$n = 2k$$ for an integer k. Then $$mn = 4k^2 = (2k)^2$$, which is a perfect square. ∎

(a) Give a counterexample to the claim. (b) Which line is faulty? (c) What does the "proof" really prove? (d) Repair the letters, and say what true statement comes out.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$2 \times 4 = 8$$, and 8 is not a perfect square: $$2^2 = 4$$ and $$3^2 = 9$$.

(b) The second line. It uses the same letter k for m and for n, and so it assumes $$m = n$$.

(c) That the product of an even integer with itself is a perfect square. That is true, and it needs no proof: any number times itself is a square.

(d) With $$m = 2j$$ and $$n = 2k$$: $$mn = 4jk$$, and $$jk$$ is an integer. The true statement is: the product of two even integers is divisible by 4.

**Check.** $$2 \times 4 = 8 = 4 \times 2$$: divisible by 4, as (d) says, and not a square.

**Answer:** (a) 2 and 4. (b) One letter for two things. (d) The product of two even integers is divisible by 4.

</details>

**5.** Prove by cases: for every integer n, the number $$n^2 + 5n + 1$$ is odd.

<details class="check" markdown="1">
<summary>Solution</summary>

*Target in each case:* $$2 \times (\text{an integer}) + 1$$.

**Proof.** Every integer is even or odd.

*Case 1:* $$n = 2k$$. Then $$n^2 + 5n + 1 = 4k^2 + 10k + 1 = 2\,(2k^2 + 5k) + 1$$, which is odd.

*Case 2:* $$n = 2k + 1$$. Then

$$
\begin{aligned}
n^2 + 5n + 1 &= (4k^2 + 4k + 1) + (10k + 5) + 1 \\[4pt]
&= 4k^2 + 14k + 7 = 2\,(2k^2 + 7k + 3) + 1
\end{aligned}
$$

which is odd. The cases cover all integers. ∎

**Check.** $$n = 2$$ (case 1, $$k = 1$$): $$4 + 10 + 1 = 15 = 2 \times 7 + 1$$. $$n = 3$$ (case 2, $$k = 1$$): $$9 + 15 + 1 = 25 = 2 \times 12 + 1$$. And $$n = -1$$: $$1 - 5 + 1 = -3$$, odd.

**Answer:** the proof above, with the two cases even and odd.

</details>

**6.** Prove or refute. One of the four cannot be decided as it stands. Say what is missing.
(a) The sum of any five consecutive integers is divisible by 5.
(b) For every integer n: if $$n^2$$ is divisible by 4, then n is divisible by 4.
(c) For every integer n: if n is divisible by 4, then $$n^2$$ is divisible by 16.
(d) $$x^2 \ge x$$ for all x.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) True. Let n be the first of the five. The sum is $$n + (n+1) + (n+2) + (n+3) + (n+4) = 5n + 10 = 5\,(n + 2)$$, and $$n + 2$$ is an integer. ∎

(b) False. $$n = 2$$: $$n^2 = 4$$ is divisible by 4, and 2 is not. (Also 6, 10, 14.)

(c) True. Let $$n = 4k$$ for an integer k. Then $$n^2 = 16k^2$$, and $$k^2$$ is an integer. ∎

(d) Cannot be decided: the domain of x is missing. For real numbers it is false, by Step 1. For integers it is true, by cases. *Case $$x \le 0$$:* $$x^2 \ge 0 \ge x$$. *Case $$x \ge 1$$:* multiply $$x \ge 1$$ on both sides by the positive number x, and get $$x^2 \ge x$$. Every integer is in one of the two cases. ∎

**Check.** (a) $$3 + 4 + 5 + 6 + 7 = 25 = 5 \times 5$$, and the proof says $$5\,(3 + 2)$$. (c) $$n = 12$$: $$144 = 16 \times 9$$.

**Answer:** (a) true, (b) false with $$n = 2$$, (c) true, (d) depends on the domain: false over the real numbers, true over the integers.

</details>

### In the wild

**7.** A bookkeeper types a two-digit amount with its digits swapped: 47 in place of 74, for instance. (a) Prove that the error, the difference between the two numbers, is always divisible by 9. (b) At the end of a day the books are off by 63. If one swap of this kind is the cause, which pairs of digits can be involved? (c) On another day the books are off by 45. Does it follow that digits were swapped?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Let the digits be a (tens) and b (units), so that the right amount is $$10a + b$$ and the typed one is $$10b + a$$. *Target:* the difference is $$9 \times (\text{an integer})$$.

$$(10a + b) - (10b + a) = 9a - 9b = 9\,(a - b)$$

and $$a - b$$ is an integer. ∎

(b) $$9\,(a - b) = \pm 63$$ gives $$a - b = \pm 7$$. Two digits that differ by 7: 0 and 7, 1 and 8, 2 and 9. So the amounts 70 and 07, 81 and 18, or 92 and 29.

(c) No. The theorem says: if digits were swapped, then the error is divisible by 9. An error of 45 satisfies the then-part, and nothing follows from that. A forgotten entry of 45 gives the same error. The test tells a bookkeeper where to look first. It does not tell what happened.

**Check.** (a) on the example: $$74 - 47 = 27 = 9 \times 3$$, and $$a - b = 7 - 4 = 3$$. (b): $$81 - 18 = 63$$.

**Answer:** (a) the error is $$9\,(a - b)$$. (b) The digits differ by 7: 0 and 7, 1 and 8, or 2 and 9. (c) No: that would be the converse.

</details>

**8.** Let n be a three-digit number with the digits a, b and c, so $$n = 100a + 10b + c$$. Its digit sum is $$a + b + c$$. (a) Prove that n minus its digit sum is divisible by 9. (b) Prove: if the digit sum is divisible by 3, then n is divisible by 3. (c) Prove the converse of (b) as well. (d) Is 852 divisible by 3? Is 853?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$n - (a + b + c) = 99a + 9b = 9\,(11a + b)$$, and $$11a + b$$ is an integer. ∎

(b) Assume $$a + b + c = 3s$$ for an integer s. By (a), $$n = 9\,(11a + b) + (a + b + c) = 9\,(11a + b) + 3s = 3\,\big(3\,(11a + b) + s\big)$$. The bracket is an integer, so 3 divides n. ∎

(c) Assume $$n = 3t$$ for an integer t. By (a), $$a + b + c = n - 9\,(11a + b) = 3t - 9\,(11a + b) = 3\,\big(t - 3\,(11a + b)\big)$$. So 3 divides the digit sum. ∎

(d) 852: the digit sum is 15, divisible by 3. By (b), 852 is divisible by 3. 853: the digit sum is 16, not divisible by 3. Here (b) is silent, because its if-part fails. The contrapositive of (c) decides it: digit sum not divisible, so the number is not divisible.

**Check.** $$852 = 3 \times 284$$. And $$853 = 852 + 1$$ leaves the remainder 1.

**Answer:** (d) 852 is divisible by 3 and 853 is not. The rule "divisible by 3 exactly when the digit sum is" is two theorems, (b) and (c), and each needed its own proof.

</details>

**9.** A factory has two production lines. On line A, 2% of the parts are faulty. On line B, 6% are. A report says: "So 4% of the factory's parts are faulty." (a) Refute the report's reasoning with a counterexample. (b) Add one assumption under which the 4% is right, and prove it.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Suppose line A makes 900 parts and line B makes 100. Faulty parts: $$0.02 \times 900 + 0.06 \times 100 = 18 + 6 = 24$$ out of 1,000. That is 2.4%, and not 4%. The assumptions of the report are met (2% and 6%), and its conclusion fails.

(b) *Assumption:* both lines make the same number of parts, n each. *Target:* the faulty share is 0.04.

$$\frac{0.02\,n + 0.06\,n}{n + n} = \frac{0.08\,n}{2n} = 0.04$$

for every $$n > 0$$. ∎

**Check.** (b) with $$n = 500$$: $$10 + 30 = 40$$ faulty out of 1,000, which is 4%.

**Answer:** (a) for example 900 and 100 parts, which gives 2.4%. (b) With equal output the rate is 4%. When two rates differ, their mean is the overall rate only if the two groups are of equal size.

</details>

**10.** A textbook solution reads:

> **Claim.** For every positive real number x, $$x + \frac{1}{x} \ge 2$$.
>
> **"Proof."** $$x + \frac{1}{x} \ge 2$$. Multiply by x: $$x^2 + 1 \ge 2x$$. Subtract $$2x$$: $$x^2 - 2x + 1 \ge 0$$. That is $$(x - 1)^2 \ge 0$$, which is true. ∎

(a) What is wrong with it as a proof? (b) Write it correctly. (c) Where is the assumption "positive" used?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) It starts from the claim and derives something true. That shows "if the claim holds, then $$(x-1)^2 \ge 0$$", which is the wrong direction. A true statement can follow from a false one: from $$1 = -1$$ you get $$1 = 1$$ by squaring.

(b) Turn it round, and check that each step is allowed in the new direction.

**Proof.** Let x be a positive real number. A square is never negative, so $$(x - 1)^2 \ge 0$$. Multiply out: $$x^2 - 2x + 1 \ge 0$$. Add $$2x$$ to both sides: $$x^2 + 1 \ge 2x$$. Divide both sides by x. Since x is positive, the direction of the inequality stays: $$x + \frac{1}{x} \ge 2$$. ∎

(c) In the division by x. For a negative x the inequality would turn round, and indeed the claim is false there: $$x = -1$$ gives $$-2$$.

**Check.** $$x = 4$$: $$4 + 0.25 = 4.25 \ge 2$$. $$x = 1$$: exactly 2, which is why the claim says "at least" and not "greater than".

**Answer:** (a) it assumes what is to be shown. (b) Start from $$(x-1)^2 \ge 0$$ and work to the claim. (c) In the division by x.

</details>

### Stretch

**11.** Prove: for every integer n, the number $$n^2 + 1$$ is not divisible by 3. Use the three cases $$n = 3k$$, $$n = 3k + 1$$ and $$n = 3k + 2$$.

<details class="check" markdown="1">
<summary>Solution</summary>

*Target in each case:* $$n^2 + 1 = 3 \times (\text{an integer}) + r$$ with a remainder r of 1 or 2.

*Case $$n = 3k$$:* $$n^2 + 1 = 9k^2 + 1 = 3\,(3k^2) + 1$$. Remainder 1.

*Case $$n = 3k + 1$$:* $$n^2 + 1 = 9k^2 + 6k + 2 = 3\,(3k^2 + 2k) + 2$$. Remainder 2.

*Case $$n = 3k + 2$$:* $$n^2 + 1 = 9k^2 + 12k + 5 = 3\,(3k^2 + 4k + 1) + 2$$. Remainder 2.

Every integer falls into one of the three cases, and in none of them is the remainder 0. ∎

**Check.** $$n = 4, 5, 6$$: $$17 = 3 \times 5 + 2$$, $$26 = 3 \times 8 + 2$$, $$37 = 3 \times 12 + 1$$.

**Answer:** the remainders are 1, 2 and 2 in the three cases, and never 0.

</details>

**12.** (a) Prove: the square of every odd integer leaves the remainder 1 on division by 8. You may use the theorem of Step 6. (b) Use it to show, without a calculator, that 1,000,003 is not a perfect square.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *Target:* $$n^2 = 8 \times (\text{an integer}) + 1$$. Let n be odd, $$n = 2k + 1$$ for an integer k. Then

$$n^2 = 4k^2 + 4k + 1 = 4\,(k^2 + k) + 1$$

By the theorem of Step 6, $$k^2 + k$$ is even: $$k^2 + k = 2m$$ for an integer m. So $$n^2 = 8m + 1$$. ∎

(b) 1,000,003 is odd. If it were a perfect square, it would be the square of an odd integer, because the square of an even integer is even. By (a) it would then leave the remainder 1 on division by 8. But $$1{,}000{,}003 = 8 \times 125{,}000 + 3$$: the remainder is 3. So it is not a perfect square.

**Check.** (a) on cases: $$7^2 = 49 = 8 \times 6 + 1$$, $$11^2 = 121 = 8 \times 15 + 1$$, $$(-5)^2 = 25 = 8 \times 3 + 1$$.

**Answer:** (a) $$n^2 = 4\,(k^2 + k) + 1 = 8m + 1$$. (b) The remainder is 3 and not 1, so it is no square. A theorem that was proved earlier did the middle step: that is what a lemma is for.

</details>

**13.** The last lesson found by trial that $$n^2 + n + 41$$ is not prime for $$n = 40$$. (a) Find, by thinking and without trial, another n for which it is certainly not prime. (b) Let c be any whole number greater than 1. Show that $$n^2 + n + c$$ cannot be prime for every whole number $$n \ge 0$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Choose n so that every term has the factor 41: $$n = 41$$. Then $$41^2 + 41 + 41 = 41\,(41 + 1 + 1) = 41 \times 43$$, which is not prime.

(b) The same idea: take $$n = c$$. Then $$c^2 + c + c = c\,(c + 2)$$. Both factors are greater than 1, because $$c > 1$$. So the value is not prime. This is a counterexample that was built, not found, and it works for every c at once.

**Check.** $$41 \times 43 = 1763$$, and $$41^2 + 82 = 1681 + 82 = 1763$$.

**Answer:** (a) $$n = 41$$, which gives $$41 \times 43$$. (b) $$n = c$$ gives $$c\,(c + 2)$$.

</details>

## In a paper

> A direct search on the CDC 6600 yielded
>
> $$27^5 + 84^5 + 110^5 + 133^5 = 144^5$$
>
> as the smallest instance in which four fifth powers sum to a fifth power. This is a counterexample to a conjecture by Euler [1] that at least n nth powers are required to sum to an nth power, n > 2.

L. J. Lander and T. R. Parkin, "Counterexample to Euler's conjecture on sums of like powers", *Bulletin of the American Mathematical Society*, volume 72, 1966, page 1079. Those two sentences are the entire paper.

Read it with the tools of this lesson.

- **The claim that is attacked.** Leonhard Euler conjectured in 1769: for every whole number $$n > 2$$, if a sum of two or more positive nth powers is itself an nth power, then the sum has at least n terms. For $$n = 3$$ that says that two cubes never add up to a cube. It is a "for all" statement, about every n and every sum.
- **Why one line is enough.** A counterexample must meet the assumptions and fail the conclusion. Here $$n = 5$$, the sum of fifth powers is a fifth power, and it has 4 terms, which is fewer than 5. Nothing else is needed. The conjecture had stood for almost two hundred years.
- **"A direct search"** means that a program tried combinations. The CDC 6600 was the fastest computer of its time. A "for all" over infinitely many cases cannot be proved by search. It can be refuted by one.

You do not have to believe the line. Check it. First with the last digits. By Example 1 the last digit of a product depends only on the last digits of the factors, so the last digit of $$n^5$$ depends only on the last digit of n, and ten cases cover all whole numbers:

| last digit d of n | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $$d^5$$ | 0 | 1 | 32 | 243 | 1024 | 3125 | 7776 | 16807 | 32768 | 59049 |
| last digit of $$n^5$$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |

A fifth power always ends in the same digit as its base. That is a proof by cases, and it is complete. So the left side ends like $$7 + 4 + 0 + 3 = 14$$, in a 4, and the right side ends in the 4 of 144. The test is passed. As Example 1 said, that convicts nobody and clears nobody. The full check is long multiplication:

$$
\begin{aligned}
27^5 &= 14{,}348{,}907 \\[4pt]
84^5 &= 4{,}182{,}119{,}424 \\[4pt]
110^5 &= 16{,}105{,}100{,}000 \\[4pt]
133^5 &= 41{,}615{,}795{,}893 \\[4pt]
\text{sum} &= 61{,}917{,}364{,}224 = 144^5
\end{aligned}
$$

Do one of them yourself: $$110^5 = 11^5 \times 10^5$$, and $$11^5 = 161{,}051$$.

What the paper does not say is as instructive. It refutes the conjecture for $$n = 5$$ only. For $$n = 4$$ a counterexample was found in 1988: $$95{,}800^4 + 217{,}519^4 + 414{,}560^4 = 422{,}481^4$$. For $$n = 3$$ the conjecture is true. It is the case of cubes in Fermat's Last Theorem, and its proof goes back to Euler himself. For $$n = 6$$ and beyond, no counterexample and no proof were known when this page was written.

## In code

Optional. Nothing later depends on it.

The search of 1966, on today's hardware. It stores every sum of two fifth powers, and then looks for a fifth power minus two fifth powers among them.

```python
def search(limit):
    """Bases a <= b <= c <= d and e below limit with a^5 + b^5 + c^5 + d^5 = e^5."""
    pairs = {}
    for a in range(1, limit):
        for b in range(a, limit):
            pairs.setdefault(a**5 + b**5, (a, b))
    for e in range(1, limit):
        for c in range(1, e):
            for d in range(c, e):
                rest = e**5 - c**5 - d**5
                if rest in pairs and pairs[rest][1] <= c:
                    return pairs[rest] + (c, d, e)
    return None


if __name__ == "__main__":
    print(search(150))
```

It prints `(27, 84, 110, 133, 144)` in well under a second. Task: test the statement "$$n^5$$ and n end in the same digit" for every n below 10,000. Then say whether your test is a proof, and what would be.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
if __name__ == "__main__":
    print(all(n**5 % 10 == n % 10 for n in range(10_000)))
    print(all(d**5 % 10 == d for d in range(10)))
```

Both lines print `True`. The first is not a proof: it says nothing about 10,000 or beyond. The second is one, together with Example 1. The last digit of $$n^5$$ depends only on the last digit of n, there are ten possible last digits, and the line checks all ten. Ten cases that cover everything are worth more than ten thousand that do not.

</details>
