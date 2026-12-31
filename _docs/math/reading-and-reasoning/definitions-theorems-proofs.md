---
title: "Definitions, Theorems and Proofs"
description: "What the three kinds of sentences in a mathematical text are, and how to read each: test a definition on examples and edge cases, find every assumption of a theorem before you use it, and follow a proof line by line with a reason for each line. Afterwards 'Theorem 2' and 'it follows that' no longer stop you."
level: Beginner
time: 110 min
math: true
prereqs:
  - /math/reading-and-reasoning/quantifiers/
next:
  - /math/reading-and-reasoning/direct-proof-and-counterexample/
---

## The problem

Everybody learns at school that the three angles of a triangle add up to 180°. It is one of the oldest theorems there is, and it has a proof that leaves no doubt.

Now take a globe. Start at the North Pole and go straight south along a line of longitude until you reach the equator. Turn left by a right angle and follow the equator a quarter of the way round the Earth. Turn left by a right angle again and go straight north. You are back at the Pole, and the two lines of longitude that you used meet there at a right angle, because they are a quarter of a full turn apart.

{% include figure.html name="proofs-sphere-triangle" caption="A triangle on a globe with three sides that are as straight as a side on a globe can be, and three right angles." %}

That is a triangle with three straight sides and three right angles. Its angles add up to **270°**, and not to 180°.

A theorem with a proof, and a triangle that breaks it. The quick conclusions are both wrong. The theorem is not false: its proof is sound. The triangle is not a trick: ships and aircraft follow such sides every day. What went wrong is the reading. The theorem does not say "the angles of a triangle add up to 180°". It says: "**if** a triangle lies in a plane, **then** its angles add up to 180°." The globe is not a plane, the if-part is false, and the theorem promised nothing.

Half of a mathematical text is formulas. The other half is sentences marked "Definition", "Theorem" and "Proof", and each kind has to be read in its own way.

**How do you read a mathematical text so that you know exactly what is claimed, under which conditions, and why you may believe it?**

## Building the idea

### Step 1: A definition is an agreement about a word

A **definition** gives a name to a property. It is not true or false. It is an agreement between the author and you about what a word will mean from here on.

> **Definition.** An integer n is called *even* if there is an integer k with $$n = 2k$$. It is called *odd* if there is an integer k with $$n = 2k + 1$$.

After this, "even" means exactly this and nothing else: not "can be shared fairly", not "ends in 0, 2, 4, 6 or 8". Those may turn out to be consequences. The definition is the test.

Everyday words are fuzzy at the edges, and definitions are not. Is 0 even? People argue about it. The definition does not: $$0 = 2 \times 0$$, and 0 is an integer, so 0 is even. Is −6 even? $$-6 = 2 \times (-3)$$: yes.

One oddity of language: in a definition, "if" means "if and only if". "n is called even if $$n = 2k$$" also tells you that a number without such a k is *not* called even. This is the only place in mathematics where "if" is read in both directions.

### Step 2: Read a definition by testing it

A new definition is understood when you can sort things with it. So do that at once, before you read on.

1. Find an **example**: something that passes.
2. Find a **non-example**: something that fails, and see which part of the definition it breaks.
3. Try the **edge cases**: 0, 1, negative numbers, the empty set, the smallest thing that the definition allows.

> **Definition.** A whole number greater than 1 is called *prime* if its only positive divisors are 1 and itself.

Example: 7. Non-example: 6, because 2 divides it. Edge case: 1. Its only positive divisor is 1, which is "1 and itself". But the definition starts with "greater than 1", so 1 is not prime. That clause looks like a detail. Problem 11 shows that it was put there on purpose, and what would break without it.

A definition is a choice, and authors choose so that the theorems that follow come out simple. Different authors sometimes choose differently, as with the question of [lesson 2.2](/math/reading-and-reasoning/sets-and-intervals/), whether 0 is a natural number. That is why you read the definitions of every text, even for words that you think you know.

### Step 3: A theorem is a statement with a proof

A **theorem** is a statement that has been proved. Almost every theorem has the shape

$$\text{if (assumptions), then (conclusion)}$$

even when the words "if" and "then" are missing. Your first job with any theorem is to find the two parts.

> **Theorem.** Let n be an integer. If $$n^2$$ is even, then n is even.

The assumptions are: n is an integer, and its square is even. The conclusion: n is even. Notice that one assumption stands outside the "if": the sentence that starts with "Let". Assumptions hide in several places.

| Where an assumption hides | Example | The assumption |
| --- | --- | --- |
| in a "Let" sentence | Let n be an integer | n is an integer |
| in an adjective | every *positive* number x has ... | $$x > 0$$ |
| in the kind of object | in a *right* triangle ... | one angle is 90° |
| in the heading of the chapter | "Plane geometry" | everything lies in a plane |
| in a "for all" | for all real $$x \neq 0$$ | x is real, and not 0 |

The last-but-one row is the globe. The assumption "in a plane" was stated once, at the start of the book, and every theorem after it relies on it silently.

Texts use several words for proved statements. They differ in rank, and not in truth.

| Word | What it is |
| --- | --- |
| theorem | a proved statement, usually an important one |
| proposition | a proved statement of less weight |
| lemma | a proved statement that is a stepping stone to a theorem |
| corollary | a statement that follows quickly from a theorem just proved |
| conjecture | a statement that somebody believes and **nobody has proved** |
| axiom, postulate | a statement that is accepted as a starting point, without proof |

A conjecture can have overwhelming evidence and still not be a theorem. "Every even number greater than 2 is the sum of two primes" has been checked by computer for every even number up to $$4 \times 10^{18}$$. It is still called Goldbach's *conjecture*, because a check of many cases is not an argument for all of them.

### Step 4: Why examples are not a proof

Compute $$n^2 + n + 41$$ for $$n = 0, 1, 2, 3, \dots$$

$$41,\ 43,\ 47,\ 53,\ 61,\ 71,\ 83,\ 97,\ 113,\ 131,\ \dots$$

Every one of these is a prime number. Keep going: the formula gives a prime for every n from 0 to 39. Forty cases in a row, without an exception. Then comes $$n = 40$$:

$$40^2 + 40 + 41 = 1681 = 41 \times 41$$

Not a prime. The statement "$$n^2 + n + 41$$ is prime for every whole number $$n \ge 0$$" is false, and forty confirming cases did nothing to make it true.

This is the difference between mathematics and the experimental sciences. A "for all" over infinitely many cases cannot be proved by trying cases, however many. It can be *refuted* by one case. To be *established* it needs something else.

### Step 5: A proof is a chain in which every link has a reason

A **proof** is a list of statements that ends with the conclusion of the theorem. Each statement in the list must be one of these:

- an assumption of the theorem,
- a definition, unpacked or applied,
- an axiom, or a statement that was proved earlier,
- or a consequence of earlier lines of the list, by a step of logic or of algebra.

Nothing else is allowed. In particular "it is obvious", "the picture shows it" and "it worked in all my examples" are not reasons.

Here is a complete one. The theorem is short, and so is the proof, but look at its shape.

> **Theorem.** If an integer n is even, then $$n^2$$ is even.
>
> **Proof.** Let n be an even integer. By the definition of even, there is an integer k with $$n = 2k$$. Then $$n^2 = (2k)^2 = 4k^2 = 2 \times (2k^2)$$. The number $$2k^2$$ is an integer. So $$n^2$$ is 2 times an integer, and by the definition of even, $$n^2$$ is even. ∎

Line by line: the assumption; the definition, unpacked; algebra; a fact about integers; the definition, applied the other way. The small square at the end means "the proof is finished". Older texts write QED there.

The proof never says which even number n is. The letter n stands for any of them, and the argument uses nothing about n except that it is even. That is how a finite text covers infinitely many cases, and it is the answer to Step 4.

### Step 6: Using a theorem is a checklist

A theorem is a promise: if the assumptions hold, the conclusion holds. To use it:

1. List every assumption, including the hidden ones.
2. Check each one for your case.
3. If all hold, the conclusion is yours, with no further work.
4. If one fails, **the theorem says nothing**. The conclusion may still be true for your case, or it may be false. You have learned nothing either way.

The fourth point is the lesson on if-then again: a false if-part leaves the then-part open. The triangle on the globe did not refute the theorem, and the theorem did not refute the triangle.

### Step 7: The words that steer a proof

A proof is written in a small, fixed vocabulary. Each word tells you what kind of line follows.

| Words | What they announce |
| --- | --- |
| let x be ..., take any x | x is an arbitrary element. What follows holds for all of them |
| suppose, assume | a statement that is taken as true from here on, usually the if-part |
| by definition | a definition is unpacked or applied |
| since, because, as | the reason for the next claim comes first |
| then, so, hence, thus, therefore, it follows that | the next line is a consequence of what came before |
| there exists, we can choose | a thing is produced, and a name is given to it |
| without loss of generality | only one of several similar cases is treated, because the others go the same way |
| ∎, QED | the conclusion has been reached |

When a text says "it follows that" and you do not see why, the trouble is seldom with you. The author has skipped lines. Your job is to find the missing links: which earlier line, which definition, which theorem is being used? Reading a proof with a pencil means writing those reasons into the margin.

## Why it works

The theorem about the angles of a triangle is worth proving here, because the proof shows exactly where the assumption "in a plane" is used.

> **Theorem.** If a triangle lies in a plane, then its three angles add up to 180°.

{% include figure.html name="proofs-triangle-parallel" caption="The line through C parallel to AB. The angle at A appears again at C, on the left of the triangle, and the angle at B appears again on the right." %}

**Proof.** Let ABC be a triangle in a plane, with the angles $$\alpha$$ at A, $$\beta$$ at B and $$\gamma$$ at C.

1. Draw the line through C that is parallel to the side AB. *Reason: in a plane, through a point that is not on a line, there is exactly one parallel to that line.*
2. The side AC crosses the two parallel lines. The angle that it makes with the new line at C, on the left, is equal to $$\alpha$$. *Reason: when a line crosses two parallels, the alternate angles are equal. These are the two angles between the parallels, at different crossings and on opposite sides of the crossing line. It is a theorem about parallels, proved earlier in any geometry book.*
3. In the same way the side BC makes an angle equal to $$\beta$$ with the new line at C, on the right. *Same reason.*
4. At C, three angles lie side by side along the new line: the copy of $$\alpha$$, then $$\gamma$$, then the copy of $$\beta$$. Together they fill one side of a straight line. *Reason: AB is parallel to the new line, so A and B lie on the same side of it. On that side the sides CA and CB cut the straight angle at C into these three angles.*
5. A straight angle is 180°. So $$\alpha + \gamma + \beta = 180°$$. ∎

Every line has its reason, and the reason for line 1 is a statement about parallels in a plane. Now go back to the globe. The straightest possible lines on a globe are great circles, such as the equator and the lines of longitude. Any two great circles meet. **There are no parallels on a globe.** The proof cannot take its first step there, and so its conclusion is not available.

This is what a proof gives you that a list of examples never can: you see *which* assumption carries the conclusion, and so you know at which line the argument stops when the assumption goes away.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** A definition is a test: run it on an example, a non-example and the edge cases. A theorem is a promise with conditions: list the conditions before you use it. A proof is a chain: each line needs a reason, and the first line without one is where to look.
</div>

## Worked by hand

### Example 1: Meeting a definition for the first time

A text begins like this.

> **Definition.** A positive whole number n is called *perfect* if the sum of its positive divisors other than n itself is equal to n.

Which of the numbers 6, 12, 28, 1 and 7 are perfect?

**Asked.** For each of five numbers: perfect or not, decided by the definition and by nothing else.

**Plan.** The definition is a test with three steps: list the positive divisors, leave out the number itself, add the rest. Compare the sum with the number. The numbers 1 and 7 are the edge cases: the smallest allowed number, and a prime.

**Work.**

| n | positive divisors other than n | their sum | perfect? |
| --- | --- | --- | --- |
| 6 | 1, 2, 3 | 6 | yes |
| 12 | 1, 2, 3, 4, 6 | 16 | no: the sum is too large |
| 28 | 1, 2, 4, 7, 14 | 28 | yes |
| 1 | none | 0 | no |
| 7 | 1 | 1 | no |

For $$n = 1$$ the list is empty: the only positive divisor of 1 is 1 itself, and it is left out. A sum of nothing is 0, and 0 is not 1.

**Close.** Check the two that passed by multiplying the divisor pairs back: $$6 = 1 \times 6 = 2 \times 3$$, and $$28 = 1 \times 28 = 2 \times 14 = 4 \times 7$$. No divisor is missing.

6 and 28 are perfect. 12, 1 and 7 are not.

The row for 7 shows more than one case. A prime p has only one divisor other than itself, namely 1, and 1 is not p. So **no prime number is perfect**. That is a small theorem, and the sentence before it is its proof: it used the definition of prime, the definition of perfect, and nothing about which prime p is. Testing a definition on edge cases often hands you the first theorems for free.

### Example 2: Which theorem did you just use?

Two theorems about a triangle with sides a, b and c, where c is the longest side.

> **Theorem A (Pythagoras).** If the angle opposite c is a right angle, then $$a^2 + b^2 = c^2$$.
>
> **Theorem B (the converse of A).** If $$a^2 + b^2 = c^2$$, then the angle opposite c is a right angle.

Both are true, and each has its own proof. A builder checks two corners of a foundation. At each corner she marks a point 2.4 m along one wall and a point 3.2 m along the other, and measures the distance between the marks. At the first corner it is 4.0 m. At the second it is 4.1 m. Which corners are square?

**Asked.** For each corner: is the angle a right angle, and which theorem says so?

**Plan.** The marks and the corner form a triangle with $$a = 2.4$$, $$b = 3.2$$, and c the measured distance. Compute $$a^2 + b^2$$ and compare it with $$c^2$$. Then look for the theorem, or the contrapositive of a theorem, whose if-part is what you found.

<details class="check" markdown="1">
<summary>Your move: the first corner. Compute, conclude, and name the theorem. Then open.</summary>

$$\begin{aligned} &a^2 + b^2 = 2.4^2 + 3.2^2 = 5.76 + 10.24 \\[4pt] &\quad = 16.00, \\[4pt] &c^2 = 4.0^2 = 16.00 \end{aligned}$$

They are equal. "$$a^2 + b^2 = c^2$$" is the if-part of **Theorem B**, so its then-part follows: the angle is a right angle.

Theorem A is of no use here. Its if-part is "the angle is a right angle", and that is what the builder wants to find out.

</details>

<details class="check" markdown="1">
<summary>Your move: the second corner. Then open.</summary>

$$a^2 + b^2 = 16.00, \qquad c^2 = 4.1^2 = 16.81$$

They are not equal. Which theorem starts from "not equal"? The contrapositive of **Theorem A**: "if $$a^2 + b^2 \neq c^2$$, then the angle opposite c is not a right angle". So the second corner is not square.

Theorem B is of no use here. From "its if-part is false" nothing follows.

</details>

**Close.** *Size:* the second distance is too long, so the corner is opened too far: more than 90°. *The numbers:* 2.4, 3.2 and 4.0 are 0.8 times 3, 4 and 5, and $$9 + 16 = 25$$. Builders have used the 3-4-5 triangle to lay out right angles for thousands of years. *The assumption:* Theorem B wants exact equality, and a tape gives a rounded number. The corner is square as exactly as the 4.0 m was measured. A real builder reads the tape to the millimetre here.

The first corner is square, by Theorem B. The second is not, by the contrapositive of Theorem A. Most people say "by Pythagoras" in both cases. Only one of the two used Pythagoras, and it was the one in which the corner failed.

### Example 3: A proof with a broken link

Here is a "proof" that 2 equals 1. Each line seems to follow from the one before.

> Let a and b be numbers with $$a = b$$, and not zero.
>
> 1. $$a = b$$
> 2. $$a^2 = ab$$
> 3. $$a^2 - b^2 = ab - b^2$$
> 4. $$(a - b)(a + b) = b\,(a - b)$$
> 5. $$a + b = b$$
> 6. $$2b = b$$
> 7. $$2 = 1$$

The conclusion is false, so some line has no valid reason. Find it.

Here is the plan. Work it before you open the solution.

**Plan.** Two methods, and it is worth doing both. First: write next to each line the rule that produced it, and the conditions under which that rule may be used. Second: put actual numbers in, for instance $$a = b = 3$$, and find the first line that is false.

<details class="check" markdown="1">
<summary>Solution</summary>

**Asked.** The number of the faulty line, and the condition that it breaks.

**The reasons.**

| Line | Rule used | Condition of the rule |
| --- | --- | --- |
| 1 | the assumption | none |
| 2 | multiply both sides by a | none |
| 3 | subtract $$b^2$$ from both sides | none |
| 4 | factor both sides | none: true for all numbers |
| 5 | divide both sides by $$a - b$$ | **the divisor must not be 0** |
| 6 | replace a by b, using line 1 | none |
| 7 | divide both sides by b | b must not be 0, which was assumed |

Line 5 divides by $$a - b$$. But $$a = b$$, so $$a - b = 0$$. The rule "divide both sides by the same number" has a condition, stated in [lesson 1.4](/math/algebra-refresher/equations-and-formulas/), and here the condition fails. Line 5 has no reason.

**The numbers.** With $$a = b = 3$$:

| Line | With numbers | True? |
| --- | --- | --- |
| 1 | $$3 = 3$$ | yes |
| 2 | $$9 = 9$$ | yes |
| 3 | $$0 = 0$$ | yes |
| 4 | $$0 \times 6 = 3 \times 0$$ | yes |
| 5 | $$6 = 3$$ | **no** |

Lines 1 to 4 are true, and line 5 is false. So the step from 4 to 5 is the broken one. Line 4 says $$0 = 0$$ in a complicated way. It is true, and it has forgotten everything.

**The wrong turn** is to hunt for a slip in the algebra. There is none: every expansion and every factoring is correct. The fault is in a *condition*, and conditions are invisible in the formulas. They are in the rules behind the formulas. *How to notice:* when a derivation ends in nonsense, put numbers in. The first false line comes right after the faulty step.

**Answer:** line 5. It divides by $$a - b$$, which is zero.

</details>

## What people get wrong

- **A theorem used without its assumptions.** "The angles add up to 180°", on a globe. *How to notice:* write the theorem as "if ..., then ..." before you use it, and tick off each condition.
- **A failed assumption taken as proof that the conclusion fails.** If the conditions do not hold, the theorem is silent. The conclusion may be true anyway.
- **Examples taken for a proof.** Forty cases, or $$4 \times 10^{18}$$, do not make a "for all". *How to notice:* ask what would stop the next case from failing.
- **The everyday meaning of a word used in place of its definition.** "Even", "prime", "between", "continuous", "random" all have exact meanings that differ at the edges from daily speech.
- **A theorem confused with its converse.** Pythagoras and its converse are two theorems. Example 2 shows how often the wrong one is named.
- **A conjecture quoted as a fact.** "It is known that ..." should make you ask: proved, or only believed?
- **"It is obvious" accepted as a reason.** In a proof, a line is justified or it is not. Many famous errors were hidden behind the word "clearly".
- **A proof read without a pencil.** Following a proof means supplying the reason for each line yourself. Reading it like a story gives a feeling of understanding and nothing more.

## Your turn

Before each problem, say which sentence in it is the definition or the theorem.

### Warm-up

**1.** Use the definition of Step 1. For each number say whether it is even, odd, or neither, and give the k that proves it.
(a) 0 (b) −7 (c) $$10^6 + 1$$ (d) $$\frac{1}{2}$$ (e) −10

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Even: $$0 = 2 \times 0$$, with $$k = 0$$.

(b) Odd: $$-7 = 2 \times (-4) + 1$$, with $$k = -4$$. Not $$k = -3$$, which gives −5.

(c) Odd: $$10^6 + 1 = 2 \times 500{,}000 + 1$$, with $$k = 500{,}000$$.

(d) Neither. The definition speaks about integers, and $$\frac{1}{2}$$ is not one. The words "even" and "odd" do not apply to it.

(e) Even: $$-10 = 2 \times (-5)$$, with $$k = -5$$.

**Check.** (b): $$2 \times (-4) + 1 = -8 + 1 = -7$$.

**Answer:** even, odd, odd, neither, even.

</details>

**2.** A text defines: "A positive whole number is called *squarefree* if no square number greater than 1 divides it." Which of these are squarefree: 10, 12, 30, 49, 1, 97?

<details class="check" markdown="1">
<summary>Solution</summary>

The square numbers greater than 1 are 4, 9, 16, 25, 36, 49, and so on. Test each number against those that are small enough to divide it.

- $$10 = 2 \times 5$$: not divisible by 4 or 9. Squarefree.
- $$12 = 4 \times 3$$: divisible by 4. Not squarefree.
- $$30 = 2 \times 3 \times 5$$: not divisible by 4, 9 or 25. Squarefree.
- $$49 = 7^2$$: divisible by 49. Not squarefree.
- 1: no square greater than 1 divides 1. Squarefree. This is the edge case, and the definition settles it.
- 97 is prime: its only divisors are 1 and 97, and neither is a square greater than 1. Squarefree.

**Check.** A number is squarefree exactly when no prime appears twice in its factorisation. That fits: 12 has the prime 2 twice and 49 has 7 twice, and the others have no repeat.

**Answer:** 10, 30, 1 and 97 are squarefree. 12 and 49 are not.

</details>

**3.** Write each theorem as "if (all assumptions), then (conclusion)".
(a) The product of two odd integers is odd.
(b) Let n be an integer. If $$n^2$$ is even, then n is even.
(c) For positive real numbers a and b, $$\frac{a}{b} + \frac{b}{a} \ge 2$$.
Then test (c) with $$a = 1$$, $$b = -1$$. What does the result tell you?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) If m and n are integers, and m is odd, and n is odd, then mn is odd.

(b) If n is an integer and $$n^2$$ is even, then n is even.

(c) If a and b are real numbers, and $$a > 0$$, and $$b > 0$$, then $$\frac{a}{b} + \frac{b}{a} \ge 2$$.

With $$a = 1$$ and $$b = -1$$: $$\frac{1}{-1} + \frac{-1}{1} = -2$$, and $$-2 \ge 2$$ is false. This does not refute the theorem, because the assumption $$b > 0$$ does not hold. It does show that the word "positive" is needed: without it the statement would be false.

**Check.** (c) with numbers that meet the assumptions: $$a = 2$$, $$b = 3$$ gives $$\frac{2}{3} + \frac{3}{2} = \frac{13}{6} \approx 2.17$$, which is at least 2.

**Answer:** as above. The test in (c) lies outside the assumptions, so the theorem is not touched by it.

</details>

**4.** Is each sentence a definition, a theorem, a conjecture or an axiom?
(a) A triangle with two sides of equal length is called isosceles.
(b) In an isosceles triangle, the angles opposite the equal sides are equal.
(c) Every even whole number greater than 2 is the sum of two primes.
(d) There are infinitely many primes p for which $$p + 2$$ is also prime.
(e) There are infinitely many prime numbers.
(f) Through any two different points there is exactly one straight line.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A definition. It introduces the word "isosceles".

(b) A theorem. It claims something about the triangles that (a) named, and it has a proof.

(c) A conjecture, Goldbach's. Checked for a huge range of numbers, and not proved.

(d) A conjecture, the twin prime conjecture. Pairs such as 11 and 13, or 29 and 31, keep turning up, and nobody has proved that they never stop.

(e) A theorem. It was proved more than two thousand years ago, and [lesson 2.7](/math/reading-and-reasoning/contradiction-and-contrapositive/) gives the proof.

(f) An axiom of plane geometry. It is accepted as a starting point.

**Answer:** definition, theorem, conjecture, conjecture, theorem, axiom.

</details>

**5.** Somebody claims: "If n is a prime number, then $$2^n - 1$$ is a prime number." Test the claim for $$n = 2, 3, 5, 7$$ and 11. What do you conclude?

<details class="check" markdown="1">
<summary>Solution</summary>

| n | $$2^n - 1$$ | prime? |
| --- | --- | --- |
| 2 | 3 | yes |
| 3 | 7 | yes |
| 5 | 31 | yes |
| 7 | 127 | yes |
| 11 | 2047 | no: $$2047 = 23 \times 89$$ |

Four cases agree, and the fifth is a counterexample. The claim is false.

**Check.** $$23 \times 89 = 23 \times 90 - 23 = 2070 - 23 = 2047$$.

**Answer:** the claim is false, with $$n = 11$$ as a counterexample. Four confirming cases were not a proof that it holds for all primes.

</details>

**6.** A theorem: "If a and b are positive real numbers with $$a < b$$, then $$a^2 < b^2$$." For each pair, say whether the theorem applies, and what you know about $$a^2 < b^2$$.
(a) $$a = 3$$, $$b = 5$$ (b) $$a = -5$$, $$b = 3$$ (c) $$a = -2$$, $$b = 3$$ (d) $$a = 0.5$$, $$b = 0.6$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Both positive, and $$3 < 5$$. The theorem applies: $$9 < 25$$.

(b) a is not positive. The theorem does not apply and says nothing. Computing directly: $$25 < 9$$ is false.

(c) a is not positive. The theorem does not apply and says nothing. Computing directly: $$4 < 9$$ is true.

(d) Both positive, and $$0.5 < 0.6$$. The theorem applies: $$0.25 < 0.36$$.

(b) and (c) are the point of the problem. In both, an assumption fails. In one the conclusion is false, in the other it is true. A theorem whose assumptions fail leaves the conclusion open.

**Answer:** it applies in (a) and (d). In (b) and (c) it is silent, and the conclusion is false in (b) and true in (c).

</details>

### In the wild

**7.** The documentation of a search function says: "If the list is sorted in increasing order, the function returns the position of the target, or 'absent' if the target is not in the list." The function works like this: look at the middle element (in a list of even length, the left one of the two middle elements). If it is the target, stop. If the target is larger, repeat with the part to the right of it. If smaller, repeat with the part to the left. If the part is empty, answer "absent". Run it on the list 3, 9, 4, 12, 7 with (a) the target 4, (b) the target 9. Did the function break its promise?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The middle element of 3, 9, 4, 12, 7 is 4. It is the target. The function answers: position 3.

(b) The middle element is 4. The target 9 is larger, so continue with the part to the right: 12, 7. Its middle element, the left of two, is 12. The target 9 is smaller, so continue with the part to the left of 12 inside that part. It is empty. The function answers "absent", although 9 is in the list, at position 2.

The function did not break its promise. The promise is an if-then, and its if-part, "the list is sorted", is false for 3, 9, 4, 12, 7. Then anything may happen: a right answer by luck, as in (a), or a wrong one, as in (b).

**Check.** Sort the list and run (b) again: 3, 4, 7, 9, 12. Middle 7, target larger, right part 9, 12. Middle 9: found. With the assumption met, the promise is kept.

**Answer:** (a) found, at position 3. (b) "absent", which is wrong. The documentation is a theorem with an assumption, and checking the assumption is the caller's job.

</details>

**8.** Two theorems of plane geometry: "A quadrilateral whose opposite sides are equal in pairs is a parallelogram", and "A parallelogram whose diagonals are equal is a rectangle." (a) A carpenter measures a door frame: the sides are 80.0, 200.0, 80.0 and 200.0 cm in order, and both diagonals are 215.4 cm. Is the frame a rectangle? (b) A second frame has both diagonals equal as well, but its sides are 80.0, 200.0, 80.0 and 190.0 cm. Do the theorems tell you whether it is a rectangle?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Opposite sides are equal in pairs, 80.0 with 80.0 and 200.0 with 200.0. By the first theorem the frame is a parallelogram. Its diagonals are equal. So the second theorem applies, and the frame is a rectangle.

(b) The opposite sides 200.0 and 190.0 are not equal. The if-part of the first theorem fails, so it does not tell you that the frame is a parallelogram, and then the second theorem cannot be used either. The theorems are silent. In fact the frame cannot be a rectangle, by another theorem: a rectangle has equal opposite sides. Equal diagonals alone prove nothing: a table top that is wider at the front than at the back, with two equal slanted sides, has equal diagonals as well.

**Check.** (a) with Pythagoras: in a rectangle of 80 by 200 the diagonal is $$\sqrt{80^2 + 200^2} = \sqrt{46{,}400} \approx 215.4$$ cm. The measurement fits.

**Answer:** (a) yes, by the two theorems used one after the other. (b) No conclusion from the two theorems. A third one settles it: in a rectangle opposite sides are equal, so by its contrapositive this frame is not a rectangle.

</details>

**9.** A corollary is a statement that follows quickly from a theorem. From "the angles of a triangle in a plane add up to 180°", derive: (a) the sum of the angles of a four-sided figure in a plane whose corners all point outwards, (b) the same for a five-sided figure, (c) a formula for n sides.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Draw one diagonal. It cuts the figure into two triangles, and the angles of the figure are exactly the angles of the two triangles put together. So the sum is $$2 \times 180° = 360°$$.

(b) From one corner, draw the two diagonals to the corners that are not its neighbours. They cut the figure into three triangles: $$3 \times 180° = 540°$$.

(c) From one corner, diagonals go to all corners except itself and its two neighbours: $$n - 3$$ diagonals, which make $$n - 2$$ triangles. The sum is $$(n - 2) \times 180°$$.

**Check.** The formula on known cases: $$n = 3$$ gives 180°, the theorem itself. $$n = 4$$ gives 360°, and a rectangle has four angles of 90°.

**Answer:** (a) 360°, (b) 540°, (c) $$(n - 2) \times 180°$$. Each inherits the assumption "in a plane" from the theorem.

</details>

### Stretch

**10.** Find the line without a valid reason in this "proof" that 4 equals 5.

> 1. $$-20 = -20$$
> 2. $$16 - 36 = 25 - 45$$
> 3. $$16 - 36 + \frac{81}{4} = 25 - 45 + \frac{81}{4}$$
> 4. $$\left(4 - \frac{9}{2}\right)^2 = \left(5 - \frac{9}{2}\right)^2$$
> 5. $$4 - \frac{9}{2} = 5 - \frac{9}{2}$$
> 6. $$4 = 5$$

<details class="check" markdown="1">
<summary>Solution</summary>

Put the numbers in, line by line.

| Line | Value of each side | True? |
| --- | --- | --- |
| 1 | −20 and −20 | yes |
| 2 | −20 and −20 | yes |
| 3 | $$\frac{1}{4}$$ and $$\frac{1}{4}$$ | yes |
| 4 | $$\left(-\frac{1}{2}\right)^2$$ and $$\left(\frac{1}{2}\right)^2$$, both $$\frac{1}{4}$$ | yes |
| 5 | $$-\frac{1}{2}$$ and $$\frac{1}{2}$$ | **no** |

The step from 4 to 5 is broken. It goes from "$$x^2 = y^2$$" to "$$x = y$$". That arrow does not exist: from equal squares it follows only that $$x = y$$ or $$x = -y$$. Here the second case holds. This is the one-way step of [lesson 2.3](/math/reading-and-reasoning/statements/), used backwards.

**Check.** Line 4 is correct algebra: $$\left(4 - \frac{9}{2}\right)^2 = 16 - 36 + \frac{81}{4}$$, by the formula for the square of a difference.

**Answer:** line 5. Equal squares do not imply equal numbers.

</details>

**11.** A theorem, in words: "Every whole number greater than 1 can be written as a product of primes in exactly one way, apart from the order of the factors." (a) Write 12 as a product of primes. (b) Suppose the definition of "prime" did not say "greater than 1", so that 1 counted as a prime. Write 12 as a product of "primes" in three different ways. (c) What does this tell you about the definition?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$12 = 2 \times 2 \times 3$$. Any other order of these three factors counts as the same way.

(b) $$12 = 2 \times 2 \times 3 = 1 \times 2 \times 2 \times 3 = 1 \times 1 \times 2 \times 2 \times 3$$, and so on without end. With 1 as a prime, no number would have only one factorisation.

(c) With 1 as a prime, the theorem would be false as stated. It would have to say "... apart from the order, and apart from factors of 1", and so would many theorems after it. Excluding 1 once, in the definition, is cheaper than excluding it in every theorem. Definitions are chosen so that the theorems come out simple.

**Answer:** (a) $$2 \times 2 \times 3$$. (c) The clause "greater than 1" is there to keep the theorem on unique factorisation true and short.

</details>

**12.** Each of these "rules" from Stage 1 has a hidden assumption. State it, and give numbers outside the assumption for which the rule fails.
(a) $$\frac{x}{x} = 1$$ (b) $$\sqrt{x^2} = x$$ (c) if $$a < b$$, then $$\frac{1}{a} > \frac{1}{b}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Assumption: $$x \neq 0$$. For $$x = 0$$ the left side is $$\frac{0}{0}$$, which is not a number.

(b) Assumption: $$x \ge 0$$. For $$x = -3$$: $$\sqrt{(-3)^2} = \sqrt{9} = 3$$, and that is not −3. The rule without an assumption is $$\sqrt{x^2} = \lvert x \rvert$$.

(c) Assumption: a and b are both positive, or both negative. For $$a = -2$$, $$b = 3$$: $$-2 < 3$$ holds, but $$\frac{1}{-2} = -0.5$$ is not greater than $$\frac{1}{3}$$.

**Check.** (c) inside the assumption: $$a = 2$$, $$b = 3$$ gives $$\frac{1}{2} > \frac{1}{3}$$, true. Both negative, $$a = -3$$, $$b = -2$$: $$-\frac{1}{3} > -\frac{1}{2}$$, also true.

**Answer:** (a) $$x \neq 0$$, (b) $$x \ge 0$$, (c) a and b have the same sign.

</details>

**13.** Decide each question from the given definition alone.
(a) "A rectangle is a four-sided figure with four right angles." Is a square a rectangle?
(b) "An integer n is a multiple of 5 if $$n = 5k$$ for some integer k." Is 0 a multiple of 5?
(c) "A set A is a subset of B if every element of A is an element of B." Is $$\varnothing$$ a subset of $$\varnothing$$?
(d) "A whole number greater than 1 is called composite if it is not prime." Is 1 composite?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Yes. A square has four sides and four right angles. The definition does not ask for sides of different length.

(b) Yes. $$0 = 5 \times 0$$, with $$k = 0$$. Zero is a multiple of every integer.

(c) Yes. "Every element of $$\varnothing$$ is in $$\varnothing$$" is a "for all" over an empty domain, and that is always true.

(d) No. The definition speaks only about whole numbers greater than 1, so it does not apply to 1. With the definition of prime from Step 2, the number 1 is neither prime nor composite.

**Answer:** yes, yes, yes, no.

</details>

## In a paper

> In any triangle, if one of the sides is produced, the exterior angle is equal to the two interior and opposite angles taken together, and the three interior angles of the triangle are equal to two right angles.

Euclid, *Elements*, Book I, Proposition 32, written about 300 BC, here in today's words. The *Elements* is the oldest surviving book in the form of this lesson: definitions first, then a handful of postulates, then several hundred propositions, each with its proof, and each proof meant to use only what came before.

Read the sentence as you would read a theorem in a new paper.

- **The assumption** is "in any triangle". The plane is not mentioned. It is in Euclid's postulates, at the start of the book.
- **"Produced"** means extended beyond a corner. The angle between the extension and the next side is the **exterior angle**.
- **There are two conclusions.** The exterior angle equals the sum of the two angles at the other corners. And the three interior angles make "two right angles". Euclid had no degrees, so he measured in right angles. Two of them are 180°.

Rebuild it on a case. A triangle has angles of 50° and 60° at A and B. Then the angle at C is $$180° - 50° - 60° = 70°$$, and the exterior angle at C is $$180° - 70° = 110°$$, which is $$50° + 60°$$, as the first conclusion says.

Euclid's proof draws a parallel, just as the proof above does. For that he needs his fifth postulate, the one about parallels. For two thousand years mathematicians tried to prove this postulate from the other four, because it seemed too complicated to be a starting point. Around 1830 János Bolyai and Nikolai Lobachevsky worked out a geometry in which the fifth postulate is false, and they met no contradiction. In 1868 Eugenio Beltrami proved that none can turn up, unless plane geometry has one too. So the fifth postulate cannot be proved from the other four. In that geometry the angles of a triangle add up to less than two right angles. The globe at the top of this page shows a similar effect, with a sum that is too large, in a form that is easy to picture. The theorem was never in danger. It is exactly as true as its assumptions.

## In code

Optional. Nothing later depends on it.

A program cannot prove a "for all" over infinitely many numbers. It can hunt for a counterexample.

```python
def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def first_failure(formula, limit=1000):
    """The first n from 0 on for which formula(n) is not prime, or None."""
    for n in range(limit):
        if not is_prime(formula(n)):
            return n
    return None


if __name__ == "__main__":
    n = first_failure(lambda n: n * n + n + 41)
    print(n, n * n + n + 41)
```

It prints `40 1681`. Task: Pierre de Fermat believed that $$2^{2^n} + 1$$ is prime for every $$n \ge 0$$. Find the first n for which it is not, and a factor.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
def smallest_factor(n):
    d = 2
    while d * d <= n:
        if n % d == 0:
            return d
        d += 1
    return n


if __name__ == "__main__":
    for n in range(6):
        number = 2 ** (2**n) + 1
        print(n, number, smallest_factor(number))
```

The values for n from 0 to 4 are 3, 5, 17, 257 and 65537, all prime. For $$n = 5$$ it prints `5 4294967297 641`: the number is $$641 \times 6{,}700{,}417$$. Leonhard Euler found this factor by hand in 1732. Five cases had agreed with Fermat, and the sixth did not.

</details>
