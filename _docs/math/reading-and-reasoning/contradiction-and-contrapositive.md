---
title: "Contradiction and Contrapositive"
description: "Two indirect ways to prove a statement: turn 'if A then B' round into 'if not B then not A', or assume that the statement is false and show that this leads to something impossible. You prove that the square root of 2 is no fraction and that the primes never end, and you learn when each method fits and how each one goes wrong."
level: Beginner
time: 120 min
math: true
prereqs:
  - /math/reading-and-reasoning/direct-proof-and-counterexample/
next:
  - /math/reading-and-reasoning/mixed-practice/
---

## The problem

A square has sides of 1 metre. Its diagonal is $$\sqrt{2}$$ metres long, by Pythagoras. A workshop wants that length as a fraction of whole numbers, because fractions are what its rulers and gear wheels can make. People have looked for good ones for nearly four thousand years.

| Fraction | As a decimal | Its square | Top squared | Twice the bottom squared |
| --- | --- | --- | --- | --- |
| $$\frac{7}{5}$$ | 1.4 | 1.96 | 49 | 50 |
| $$\frac{17}{12}$$ | 1.41666... | 2.00694... | 289 | 288 |
| $$\frac{99}{70}$$ | 1.4142857... | 2.000204... | 9,801 | 9,800 |
| $$\frac{577}{408}$$ | 1.4142156... | 2.000006... | 332,929 | 332,928 |

A fraction $$\frac{p}{q}$$ is exactly $$\sqrt{2}$$ when $$p^2 = 2q^2$$: when the last two columns agree. Each of these fractions misses by exactly 1. The fraction $$\frac{99}{70}$$ is already closer to the diagonal than a tenth of a millimetre. Surely some fraction with larger numbers hits it exactly?

A computer can try. It finds no hit with a denominator up to 100,000, and none however long you let it run. But the last two lessons were clear about what that is worth: nothing. A search can never show that there is *no* fraction.

A direct proof does not get started either. Its first move is "assume A and unpack it". Here the claim is "there is no fraction whose square is 2". There is no object to unpack, and no equation to compute with. The claim is about something that is absent.

**How do you prove that something does not exist, or cannot happen, when there is nothing to compute with?**

## Building the idea

### Step 1: The contrapositive, the same promise from the other side

[Lesson 2.3](/math/reading-and-reasoning/statements/) showed that "if A, then B" and "if not B, then not A" are true in exactly the same cases. The second is the **contrapositive** of the first. So to prove the first, you may prove the second: assume *not B*, and work directly to *not A*.

This helps whenever "not B" gives you more to compute with than A does.

> **Theorem.** Let n be an integer. If $$n^2$$ is even, then n is even.

Try it directly. Assume $$n^2 = 2k$$. Then $$n = \sqrt{2k}$$ or $$n = -\sqrt{2k}$$, and there the algebra stops: nothing says that this root is twice an integer. Now turn it round.

> *Contrapositive.* If n is not even, then $$n^2$$ is not even. In other words: if n is odd, then $$n^2$$ is odd. (For integers, "not even" and "odd" say the same. That is the division with remainder of [lesson 2.6](/math/reading-and-reasoning/direct-proof-and-counterexample/), with $$d = 2$$.)
>
> **Proof.** Let n be odd, $$n = 2k + 1$$ for an integer k. Then $$n^2 = 4k^2 + 4k + 1 = 2\,(2k^2 + 2k) + 1$$, which is odd. This proves the contrapositive, and so the theorem. ∎

Squaring is easy and taking roots is hard. The contrapositive let the proof run in the easy direction.

Be careful to turn round *and* negate. "If not A, then not B" is a different statement, and proving it proves nothing about the original.

### Step 2: Contradiction, the method of the alibi

A detective reasons: "Suppose the suspect was in the shop at nine o'clock. A camera shows him at ten past nine at a station 200 kilometres away. Nobody travels that far in ten minutes. So he was not in the shop."

The detective did not look into the shop. He assumed the opposite of what he wanted to show, followed its consequences, and ran into something impossible. That is a **proof by contradiction**.

To prove a statement S:

1. **Suppose S is false.** Write down the negation of S exactly.
2. **Derive.** Work forward from that supposition with correct steps.
3. **Collide.** Arrive at something impossible: a statement together with its own negation, or a clash with a known fact, or with the supposition itself.
4. **Conclude.** The supposition cannot be true. So S is true.

{% include figure.html name="proofs-contradiction-shape" caption="The shape of a proof by contradiction. The steps are correct, the end is impossible, so the start must be false." %}

A small one first.

> **Theorem.** There is no largest integer.
>
> **Proof.** Suppose, for a contradiction, that there is a largest integer, and call it N. Then $$N + 1$$ is an integer too, and $$N + 1 > N$$. So N is not the largest integer. That contradicts the supposition. Hence there is no largest integer. ∎

Look at what the supposition did. The claim "there is no largest integer" gave nothing to compute with. Its negation "there is one" hands you an object, N, with a property. Now there is something to unpack. That is the answer to the question at the top of this page: **when the claim gives you nothing, its negation gives you something.**

### Step 3: The three methods side by side

For a statement "if A, then B":

| Method | You assume | You must reach |
| --- | --- | --- |
| direct | A | B |
| contrapositive | not B | not A |
| contradiction | A, and also not B | anything impossible |

A proof by contradiction has the most to work with, two assumptions, and the vaguest target. That makes it powerful, and it makes it risky: "anything impossible" is also what you reach when you make a slip in the algebra. A contradiction that comes from your own mistake proves nothing. So check the steps of such a proof with more care than any other.

The first line decides everything, and it is the skill of the lessons on statements and on quantifiers: negate exactly.

| Claim | "Suppose, for a contradiction, that ..." |
| --- | --- |
| there is no x with P(x) | there is an x with P(x) |
| for all x, P(x) | there is an x for which P(x) fails |
| $$\sqrt{2}$$ is irrational | $$\sqrt{2}$$ is rational |
| if A, then B | A holds and B fails |
| there are infinitely many | there are only finitely many, and here is the full list |

### Step 4: The square root of 2 is not a fraction

> **Definition.** A real number is *rational* if it can be written as $$\frac{p}{q}$$ with integers p and q, $$q \neq 0$$. A real number that is not rational is *irrational*.

"Irrational" is defined by a "not". That is the mark of a claim for which contradiction is the natural method.

One fact about fractions is needed. Every fraction can be written **in lowest terms**: with a top and a bottom that have no common factor greater than 1. Cancel common factors until none is left. The numbers get smaller each time, so this ends.

> **Theorem.** $$\sqrt{2}$$ is irrational.
>
> **Proof.** Suppose, for a contradiction, that $$\sqrt{2}$$ is rational. Then $$\sqrt{2} = \frac{p}{q}$$ for integers p and q, and we may take the fraction in lowest terms.
>
> 1. Square both sides and multiply by $$q^2$$: $$p^2 = 2q^2$$.
> 2. So $$p^2$$ is even. By the theorem of Step 1, p is even: $$p = 2r$$ for an integer r.
> 3. Put that in: $$(2r)^2 = 2q^2$$, so $$4r^2 = 2q^2$$, so $$q^2 = 2r^2$$.
> 4. So $$q^2$$ is even, and by the same theorem q is even.
> 5. Now p and q are both even. They have the common factor 2.
>
> That contradicts "in lowest terms". So $$\sqrt{2}$$ is not rational. ∎

Go back to the table at the top. The last two columns can never agree, for any fraction whatever. The misses by 1 are not near successes on the way to a hit. They are the best that is possible: $$p^2$$ and $$2q^2$$ are whole numbers, and two whole numbers that are not equal differ by at least 1. The workshop will always have to round.

Notice where the contradiction landed: on "lowest terms", an assumption that looked like a matter of tidiness. Without it, line 5 would be no contradiction at all. In a proof by contradiction, look at every assumption in the first lines and ask what it is for. Each is used somewhere, and often one of them is what the end collides with.

### Step 5: The primes never end

Two facts are needed. Both are small theorems.

- *Every whole number greater than 1 has a prime divisor.* Take its smallest divisor greater than 1. That divisor is prime: if it had a divisor of its own between 1 and itself, that one would divide the number too, and it would be smaller.
- *If d divides a and d divides b, then d divides $$a - b$$.* This is problem 3 of the last lesson.

> **Theorem.** There are infinitely many prime numbers.
>
> **Proof.** Suppose, for a contradiction, that there are only finitely many, and let $$p_1, p_2, \dots, p_k$$ be the complete list. Multiply them all and add 1:
>
> $$N = p_1 \cdot p_2 \cdots p_k + 1$$
>
> N is greater than 1, so it has a prime divisor p. The list is complete, so p is on it. Then p divides the product $$p_1 \cdot p_2 \cdots p_k$$. It also divides N. So p divides their difference, which is 1. But no prime divides 1. That is a contradiction, and so the primes cannot be listed completely. ∎

Try the recipe on a list: 2, 3, 5 gives $$N = 31$$, a prime that is not on the list. The list 2, 3, 5, 7, 11, 13 gives $$N = 30{,}031 = 59 \times 509$$. That N is **not** prime, and the proof never said it would be. It said that N has a prime divisor that is missing from the list, and here there are two, 59 and 509.

The proof is about 2,300 years old. Euclid's own statement of it, in the *Elements*, Book IX, Proposition 20, does not use the word "infinite":

> Prime numbers are more than any assigned multitude of prime numbers.

"Assigned multitude" is a finite list that somebody hands you. Whatever list it is, the recipe finds a prime outside it.

### Step 6: Too many for the boxes

One conclusion turns up so often that it has a name.

> **Theorem (the pigeonhole principle).** If more than n objects are put into n boxes, then some box holds at least two objects.
>
> **Proof.** Suppose, for a contradiction, that every box holds at most one object. Then the n boxes together hold at most n objects. But there are more than n. Contradiction. ∎

A close relative deals with averages.

> **Theorem.** If n real numbers have the mean m, then at least one of them is at least m, and at least one of them is at most m.
>
> **Proof of the first part.** Suppose that every one of the numbers is less than m. Then their sum is less than $$n \cdot m$$. But the sum is exactly $$n \cdot m$$, because that is what "mean" says. Contradiction. The second part goes the same way. ∎

Both theorems tell you that something exists, and neither tells you where. You learn that some box is crowded, and not which one. That is typical of proofs by contradiction, and it is the price of the method.

### Step 7: Which method, and when

| The claim looks like | Try first |
| --- | --- |
| if (equations or definitions), then (an equation of a known shape) | direct |
| "if $$n^2$$ is ..., then n is ...", or a conclusion with "or" in it | contrapositive |
| there is no ..., it is impossible to ..., never | contradiction |
| ... is irrational, ... is infinite | contradiction |
| at least one ..., some ... must | contradiction, or the pigeonhole principle |

If a direct proof is in sight, prefer it. It tells you more, and a slip in it does not pass as a result. If you find that your proof by contradiction never uses the supposition "not B" except in the very last line, it was a direct proof in disguise. Rewrite it as one.

## Why it works

Why does an impossible ending prove anything about the beginning?

Because correct steps carry truth forward. That was the content of [lesson 2.3](/math/reading-and-reasoning/statements/): if A is true, and "if A, then B" holds, then B is true. A chain of such steps that starts from true statements can only reach true statements. So when a chain reaches a false one, it did not start from true statements only. Every link is checked, and every assumption but one is known to be true. The one that is left, the supposition, must be the false one.

And a statement is true or false, with nothing in between. "The supposition *not S* is false" is the same as "S is true".

The same idea, seen as a promise: you have proved "if not S, then (something false)". A promise with a false then-part can only be kept when its if-part is false as well. So *not S* is false.

The contrapositive needs even less. "If A, then B" forbids one thing only: A true together with B false. "If not B, then not A" forbids exactly the same thing. They are one statement in two wordings.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Contrapositive: negate both parts and swap them, then prove that directly. Contradiction: write down the exact negation of the claim, follow it with careful steps until it collides with something, and say what it collided with. When a claim gives you nothing to compute with, its negation will.
</div>

## Worked by hand

### Example 1: At least one wet day

A weather station records the rainfall of each of the 7 days of a week. A rule of thumb says: "If the week's total is more than 70 mm, then on at least one day more than 10 mm fell." Prove the rule.

**Asked.** A proof for any seven readings, and a clear statement of what the rule can and cannot tell.

**Plan.** The conclusion says "at least one day ...". That is a "there is" statement about an unknown day, and it gives nothing to compute with. Its negation is a "for all" statement about every day, which is seven inequalities. So use the contrapositive.

**Work.** Call the readings $$r_1, r_2, \dots, r_7$$, in millimetres.

*The statement:* if $$r_1 + \dots + r_7 > 70$$, then there is a day i with $$r_i > 10$$.

*The contrapositive:* if $$r_i \le 10$$ for every day i, then $$r_1 + \dots + r_7 \le 70$$.

The negation of "there is a day with more than 10" is "every day has at most 10". Not "less than 10": a day with exactly 10 mm is not a day with more than 10.

**Proof of the contrapositive.** Assume $$r_i \le 10$$ for all seven days. Add the seven inequalities:

$$r_1 + r_2 + \dots + r_7 \le 10 + 10 + \dots + 10 = 70$$

So the total is at most 70. ∎

**Close.** *Test the boundary:* seven days of exactly 10 mm give a total of exactly 70. That is not more than 70, and no day has more than 10. The rule holds, just. With "at least 70" in place of "more than 70" it would be false, and this case would be the counterexample. *Test a case:* a week with 0, 0, 3, 41, 22, 6, 4 has the total 76, and a day with 41.

The rule is proved. It says that a wet day exists, and it does not say which. And its converse is false: the week 0, 0, 0, 30, 0, 0, 0 has a day above 10 and a total of only 30.

### Example 2: The square root of 3

Prove that $$\sqrt{3}$$ is irrational.

**Asked.** A proof that no fraction of integers has the square 3.

**Plan.** Copy the shape of the proof for $$\sqrt{2}$$, and check every step again, because 3 is not 2. The proof for 2 used the theorem "if $$p^2$$ is even, then p is even". Here the matching statement is needed for 3, and it needs its own proof.

<details class="check" markdown="1">
<summary>Your move: write the first line of the proof and the equation that it leads to. Then open.</summary>

Suppose, for a contradiction, that $$\sqrt{3}$$ is rational: $$\sqrt{3} = \frac{p}{q}$$ with integers p and q, in lowest terms. Squaring and multiplying by $$q^2$$ gives

$$p^2 = 3q^2$$

So $$p^2$$ is divisible by 3. The next step needs: then p is divisible by 3.

</details>

<details class="check" markdown="1">
<summary>Your move: prove the lemma "if p² is divisible by 3, then p is divisible by 3". Which method? Then open.</summary>

By contrapositive: if p is **not** divisible by 3, then $$p^2$$ is not divisible by 3. An integer that is not divisible by 3 leaves the remainder 1 or 2, so there are two cases.

*Case $$p = 3k + 1$$:* $$p^2 = 9k^2 + 6k + 1 = 3\,(3k^2 + 2k) + 1$$. Remainder 1.

*Case $$p = 3k + 2$$:* $$p^2 = 9k^2 + 12k + 4 = 3\,(3k^2 + 4k + 1) + 1$$. Remainder 1.

In both cases $$p^2$$ is not divisible by 3. ∎

</details>

<details class="check" markdown="1">
<summary>Your move: finish the proof. Then open.</summary>

By the lemma, p is divisible by 3: $$p = 3r$$ for an integer r. Put that into $$p^2 = 3q^2$$:

$$9r^2 = 3q^2, \quad\text{so}\quad q^2 = 3r^2$$

So $$q^2$$ is divisible by 3, and by the lemma again, q is divisible by 3. Now p and q have the common factor 3. That contradicts "in lowest terms". So $$\sqrt{3}$$ is irrational. ∎

</details>

**Close.** *Check the lemma with numbers:* $$4^2 = 16 = 3 \times 5 + 1$$ and $$5^2 = 25 = 3 \times 8 + 1$$: remainder 1 both times. $$6^2 = 36$$ is divisible by 3, and so is 6. *Check that every assumption was used:* "integers" in the lemma, "lowest terms" in the last line.

$$\sqrt{3}$$ is irrational. The shape of the proof was borrowed. The lemma had to be earned.

### Example 3: The same proof for the square root of 4

A student has understood the pattern and writes:

> **Claim.** $$\sqrt{4}$$ is irrational.
>
> **"Proof."** Suppose $$\sqrt{4} = \frac{p}{q}$$ in lowest terms. Then $$p^2 = 4q^2$$. So $$p^2$$ is divisible by 4, hence p is divisible by 4: $$p = 4r$$. Then $$16r^2 = 4q^2$$, so $$q^2 = 4r^2$$, so q is divisible by 4 as well. That contradicts lowest terms. ∎

But $$\sqrt{4} = 2 = \frac{2}{1}$$. The claim is false, so the "proof" has a faulty line. Find it.

Here is the plan. Work it before you open the solution.

**Plan.** Two methods again. First: every "so" and "hence" is a small theorem. Write each one out as "if ..., then ..." and test it. Second: the claim is known to be false, and you even know the fraction, $$\frac{2}{1}$$. Feed $$p = 2$$, $$q = 1$$ into the lines and find the first one that is false.

<details class="check" markdown="1">
<summary>Solution</summary>

**Asked.** The first line without a valid reason, and what is true in its place.

**The small theorems.** "$$p^2 = 4q^2$$, so $$p^2$$ is divisible by 4": true, by the definition. "$$p^2$$ is divisible by 4, hence p is divisible by 4": this is the statement "if $$p^2$$ is divisible by 4, then p is divisible by 4". It is **false**: $$p = 2$$ gives $$p^2 = 4$$, divisible by 4, and 2 is not. It was problem 6 (b) of the last lesson.

**The numbers.** With $$p = 2$$, $$q = 1$$:

| Line | With numbers | True? |
| --- | --- | --- |
| $$\sqrt{4} = \frac{p}{q}$$ in lowest terms | $$2 = \frac{2}{1}$$ | yes |
| $$p^2 = 4q^2$$ | $$4 = 4$$ | yes |
| $$p^2$$ is divisible by 4 | 4 is divisible by 4 | yes |
| p is divisible by 4 | 2 is divisible by 4 | **no** |

The same line, found both ways.

**What is true instead.** From "$$p^2$$ is divisible by 4" it follows only that $$p^2$$ is even, and so that p is even: $$p = 2r$$. Then $$4r^2 = 4q^2$$, so $$r^2 = q^2$$. That is no contradiction. It says $$p = 2q$$ for positive numbers, and in lowest terms that is $$\frac{2}{1}$$. The honest version of the argument does not prove that $$\sqrt{4}$$ is irrational. It computes $$\sqrt{4}$$.

**The wrong turn** is to treat a proof as a form in which you replace 2 by 4. The lemma "if $$p^2$$ is divisible by m, then p is divisible by m" is true for $$m = 2$$ and $$m = 3$$, and false for $$m = 4$$. *How to notice:* run your proof on a case in which you know the claim is false. If it "works" there too, it is wrong somewhere, and the numbers will show you where.

**Answer:** the line "hence p is divisible by 4". The statement behind it is false, with $$p = 2$$ as a counterexample.

</details>

## What people get wrong

- **The supposition is not the exact negation.** The negation of "at least one is more than 10" is "all are at most 10". The negation of "for all" is "there is one for which not". *How to notice:* write the claim with its quantifiers before you negate it.
- **The inverse proved in place of the contrapositive.** "If not A, then not B" is not the same as "if A, then B". *How to notice:* the contrapositive starts from *not B*.
- **A slip that looks like a contradiction.** An error can lead somewhere impossible just as well. *How to notice:* put numbers into the lines, as in Example 3, or run the proof on a case where the claim is false.
- **"N is prime" in Euclid's proof.** N has a prime divisor outside the list. N itself may be composite, as 30,031 is.
- **A contradiction with nothing.** The last line must say what collides with what: "p and q are both even, but the fraction was in lowest terms".
- **A proof template applied without its lemma.** Each "so" is a statement that must be true for the numbers in front of you.
- **"I searched and found none" given as a proof that there is none.**
- **Contradiction used where a direct proof was at hand.** It makes the proof longer and hides what was actually shown.

## Your turn

Before each problem, write down the exact first line of the proof: what is assumed?

### Warm-up

**1.** Write the contrapositive of each statement. All letters stand for positive real numbers in (b) and (c), and for integers in (a) and (d).
(a) If $$n^2$$ is odd, then n is odd.
(b) If $$xy > 100$$, then $$x > 10$$ or $$y > 10$$.
(c) If $$a + b \ge 2$$, then $$a \ge 1$$ or $$b \ge 1$$.
(d) If $$mn$$ is even, then m is even or n is even.

<details class="check" markdown="1">
<summary>Solution</summary>

Negate both parts and swap them. The negation of "P or Q" is "not P and not Q" ([lesson 2.3](/math/reading-and-reasoning/statements/)).

(a) If n is even, then $$n^2$$ is even.

(b) If $$x \le 10$$ and $$y \le 10$$, then $$xy \le 100$$.

(c) If $$a < 1$$ and $$b < 1$$, then $$a + b < 2$$.

(d) If m is odd and n is odd, then $$mn$$ is odd.

Each contrapositive starts from simple facts about the single numbers and reaches a fact about the combination. That is the direction in which calculation runs.

**Check.** (b) with a case: $$x = 8$$, $$y = 10$$ gives $$xy = 80 \le 100$$. The negation of "$$> 10$$" is "$$\le 10$$", and $$y = 10$$ tests exactly that.

**Answer:** as above.

</details>

**2.** Prove by contrapositive: for every integer n, if $$3n + 2$$ is even, then n is even.

<details class="check" markdown="1">
<summary>Solution</summary>

*Contrapositive:* if n is odd, then $$3n + 2$$ is odd.

**Proof.** Let n be odd, $$n = 2k + 1$$ for an integer k. Then

$$3n + 2 = 6k + 3 + 2 = 6k + 5 = 2\,(3k + 2) + 1$$

and $$3k + 2$$ is an integer. So $$3n + 2$$ is odd. ∎

**Check.** $$n = 5$$: $$3 \times 5 + 2 = 17$$, odd, and the proof says $$2\,(3 \times 2 + 2) + 1 = 17$$ with $$k = 2$$.

**Answer:** the proof above. The obvious direct start, solving $$3n + 2 = 2k$$ for n, asks for a division by 3 and gets stuck. (A direct proof exists, but it needs an idea: $$n = (3n + 2) - 2\,(n + 1)$$ is a difference of two even numbers.) The contrapositive needs no idea.

</details>

**3.** Write only the first line, "Suppose, for a contradiction, that ...", for a proof of each claim.
(a) There is no largest even integer.
(b) $$\sqrt{5}$$ is irrational.
(c) For every positive real number x, $$x + \frac{1}{x} \ge 2$$.
(d) The equation $$x^2 = 4y + 3$$ has no solution in integers.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Suppose that there is a largest even integer, N.

(b) Suppose that $$\sqrt{5} = \frac{p}{q}$$ for integers p and q, in lowest terms.

(c) Suppose that there is a positive real number x with $$x + \frac{1}{x} < 2$$.

(d) Suppose that there are integers x and y with $$x^2 = 4y + 3$$.

In every case the negation hands you an object with a name: N, the fraction, the number x, the pair x and y. The claims themselves offered none.

**Answer:** as above. In (c), the negation of "for every x: at least 2" is "there is an x: less than 2".

</details>

**4.** (a) Prove that there is no smallest positive rational number. (b) There *is* a smallest positive integer, namely 1. At which line does your proof fail if you try it for integers?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Suppose, for a contradiction, that there is a smallest positive rational number, q. Then $$\frac{q}{2}$$ is positive. It is rational: if $$q = \frac{a}{b}$$ with integers a and b, then $$\frac{q}{2} = \frac{a}{2b}$$. And it is smaller than q. So q is not the smallest positive rational number. Contradiction. ∎

(b) At the line "$$\frac{q}{2}$$ is rational". For integers it would have to read "$$\frac{q}{2}$$ is an integer", and for $$q = 1$$ that is false: $$\frac{1}{2}$$ is not an integer.

**Check.** A case: for $$q = \frac{1}{1000}$$ the proof produces $$\frac{1}{2000}$$, which is positive, rational and smaller.

**Answer:** (a) the proof above. (b) Halving does not stay inside the integers.

</details>

**5.** (a) Prove: if a is rational and b is irrational, then $$a + b$$ is irrational. (b) Is the sum of two irrational numbers always irrational?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Suppose, for a contradiction, that a is rational, b is irrational, and $$a + b$$ is rational. Write $$a = \frac{p}{q}$$ and $$a + b = \frac{s}{t}$$ with integers p, q, s and t, where q and t are not 0. Then

$$b = (a + b) - a = \frac{s}{t} - \frac{p}{q} = \frac{sq - pt}{tq}$$

The top and the bottom are integers, and the bottom is not 0. So b is rational. That contradicts "b is irrational". ∎

(b) No. $$\sqrt{2}$$ and $$-\sqrt{2}$$ are both irrational, and their sum is 0, which is rational. One counterexample settles it.

**Check.** (a) explains a familiar fact: $$1 + \sqrt{2} = 2.41421...$$ is irrational, because 1 is rational and $$\sqrt{2}$$ is not.

**Answer:** (a) the proof above. (b) No: $$\sqrt{2} + (-\sqrt{2}) = 0$$.

</details>

**6.** Here is a claim with a "proof".

> **Claim.** There are no whole numbers x and y with $$x^2 - y^2 = 12$$.
>
> **"Proof."** Suppose there are. Then $$(x - y)(x + y) = 12$$. The ways to write 12 as a product of two whole numbers are $$1 \times 12$$ and $$3 \times 4$$. In each, one factor is odd and one is even. But $$x - y$$ and $$x + y$$ differ by $$2y$$, an even number, so they are both even or both odd. Contradiction. ∎

(a) Find a counterexample to the claim. (b) Which line is faulty? (c) Use the same idea, correctly, to prove that $$x^2 - y^2 = 10$$ has no solution in whole numbers.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$4^2 - 2^2 = 16 - 4 = 12$$.

(b) The list of products is incomplete. It leaves out $$2 \times 6$$, in which both factors are even. That is the pair of the counterexample: $$x - y = 2$$ and $$x + y = 6$$. The contradiction came from a missing case, not from the supposition.

(c) Suppose, for a contradiction, that there are whole numbers x and y with $$x^2 - y^2 = 10$$. Then $$(x - y)(x + y) = 10$$. The two factors differ by $$2y$$, so they are both even or both odd.

*Both odd:* then their product is odd. But 10 is even.

*Both even:* then their product is divisible by 4. But 10 is not.

Both cases are impossible. Contradiction. ∎

**Check.** (c) by listing, which is complete this time: $$10 = 1 \times 10 = 2 \times 5$$, and each pair has one odd and one even factor.

**Answer:** (a) $$x = 4$$, $$y = 2$$. (b) The case $$2 \times 6$$ is missing. (c) The proof above.

</details>

### In the wild

**7.** (a) A school has 400 pupils. Prove that at least two of them have their birthday on the same day of the year. (b) A program stores 10,000 records in a table with 8,192 slots. Each record is sent to one slot. Must two records land in the same slot? (c) Another school has 300 pupils. What does the pigeonhole principle say about shared birthdays there?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The boxes are the days of the year, at most 366. The objects are the 400 pupils. Since $$400 > 366$$, the pigeonhole principle gives a day with at least two pupils. Written out: suppose every day is the birthday of at most one pupil. Then there are at most 366 pupils. But there are 400. Contradiction. ∎

(b) Yes. The boxes are the 8,192 slots and the objects are the 10,000 records, and $$10{,}000 > 8{,}192$$. This holds for every way of choosing the slots, however clever. That is why every [hash table](/data-structures/hashing/hash-table/) needs a plan for two records in one slot.

(c) Nothing. $$300 \le 366$$, so the if-part of the principle fails, and it is silent. A shared birthday is still possible, and in fact very likely. But that is a question of probability, and not something that this theorem decides.

**Check.** (b) with the theorem on means: the mean number of records per slot is $$\frac{10{,}000}{8{,}192} \approx 1.22$$. Some slot holds at least that many, and a whole number that is at least 1.22 is at least 2.

**Answer:** (a) 400 is more than 366. (b) Yes, always. (c) The principle does not apply.

</details>

**8.** The 12 monthly electricity bills of a household have a mean of 84.50. (a) An auditor's note says: "Every month was below 80." Show that this cannot be. (b) Which of these follow from the mean alone? (i) Some month was at least 84.50. (ii) Some month was above 84.50. (iii) Some month was at most 84.50.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The total is $$12 \times 84.50 = 1014$$. Suppose every month was below 80. Then the total is below $$12 \times 80 = 960$$. But it is 1014. Contradiction.

(b) (i) follows, by the theorem on means in Step 6. (iii) follows in the same way. (ii) does not follow: if every month was exactly 84.50, the mean is 84.50 and no month is above it. That case is a counterexample to "the mean alone gives (ii)".

**Check.** A second case for (ii), with unequal months: eleven bills of 84 and one of 90 give $$11 \times 84 + 90 = 1014$$. Here one month is above 84.50. So (ii) can be true. It is just not forced.

**Answer:** (a) the total would be below 960, and it is 1014. (b) (i) and (iii) follow, (ii) does not.

</details>

**9.** An office wants to connect its 9 computers with cables so that every computer is connected directly to exactly 3 others. Each cable joins two computers, and no two computers are joined by more than one cable. (a) Prove that this is impossible. (b) Does your proof show that it is possible with 10 computers? Find a layout or explain why not. *Hint for (a):* every cable has two ends. Count the ends.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Suppose, for a contradiction, that there is such a layout. Count the cable ends. Each of the 9 computers has 3, so there are $$9 \times 3 = 27$$ ends. Each cable has exactly 2 ends, so the number of ends is 2 times the number of cables, an even number. But 27 is odd. Contradiction. ∎

(b) The proof shows nothing for 10. There the count is $$10 \times 3 = 30$$ ends, which is even, so this particular obstacle is gone. That does not prove that a layout exists. An existence statement needs an example: put 5 computers in an inner ring and 5 in an outer ring, connect each one to its 2 neighbours in its own ring, and to its partner in the other ring. Every computer has 3 connections, and there are $$5 + 5 + 5 = 15$$ cables.

**Check.** (b): 15 cables have 30 ends, and $$10 \times 3 = 30$$.

**Answer:** (a) 27 cable ends cannot be twice a whole number. (b) Possible, by the two-ring layout with 15 cables. The proof in (a) could not have told you that.

</details>

**10.** Run the recipe of Euclid's proof, "multiply the list and add 1", on each list. Give N and its prime factors. (a) 2, 3 (b) 2, 3, 5, 7 (c) 3, 5 (d) 2, 7. Then say what the proof promises about N, and what it does not.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$N = 2 \times 3 + 1 = 7$$, a prime.

(b) $$N = 2 \times 3 \times 5 \times 7 + 1 = 211$$, a prime. (It has no divisor among 2, 3, 5, 7, 11 and 13, and $$17^2 = 289$$ is more than 211.)

(c) $$N = 3 \times 5 + 1 = 16 = 2^4$$. Its only prime factor is 2.

(d) $$N = 2 \times 7 + 1 = 15 = 3 \times 5$$.

The proof promises: every prime factor of N is missing from the list. In (c) that is 2, and in (d) it is 3 and 5. It does not promise that N is prime, and it does not promise that the new prime is larger than those on the list: in (c) the new prime, 2, is smaller than both.

**Check.** In each case N leaves the remainder 1 when divided by any number on the list: 16 divided by 3 is 5 remainder 1, and 16 divided by 5 is 3 remainder 1.

**Answer:** 7, 211, 16 and 15. N always has a prime factor outside the list. N need not be prime.

</details>

### Stretch

**11.** Find the flaw.

> **Claim.** 1 is the largest positive integer.
>
> **"Proof."** Let N be the largest positive integer. Suppose, for a contradiction, that $$N \neq 1$$. Then $$N \ge 2$$, so $$N^2 > N$$. But $$N^2$$ is a positive integer, and it is larger than N. That contradicts the choice of N. So $$N = 1$$. ∎

<details class="check" markdown="1">
<summary>Solution</summary>

Every step after the first sentence is correct. The first sentence, "Let N be the largest positive integer", assumes that such an N exists. Nothing justifies that.

What the argument really proves is an if-then: **if** there is a largest positive integer, **then** it is 1. That statement is true. Its if-part is false, so it promises nothing.

It can even be put to use. 1 is not the largest positive integer, because $$2 > 1$$. The then-part is false, so by the contrapositive the if-part is false: there is no largest positive integer. The "proof" of a false claim, read correctly, is a proof of a true one.

**Check.** Which line fails with a number? None can be tested, because there is no N to put in. That is itself the signal: "let x be the ..." needs a reason why there is one.

**Answer:** the proof assumes without reason that a largest positive integer exists.

</details>

**12.** A chessboard has 64 squares. A domino covers exactly two squares that share a side. Cut off two opposite corners of the board. (a) Prove that the remaining 62 squares cannot be covered by 31 dominoes. (b) Now cut off one white and one black square instead. Does your argument show that the rest can be covered?

{% include figure.html name="proofs-chessboard" caption="A chessboard without two opposite corners, and one domino. Whichever way a domino lies, it covers one dark and one light square." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Two opposite corners have the same colour. Say both are light. Then the cut board has 32 dark squares and 30 light ones.

Suppose, for a contradiction, that 31 dominoes cover it. Two squares that share a side have different colours, so each domino covers 1 dark and 1 light square. The 31 dominoes then cover 31 dark and 31 light squares. But the board has 32 dark and 30 light. Contradiction. ∎

(b) No. With one square of each colour removed there are 31 dark and 31 light squares, and the count no longer objects. That removes one obstacle. It is not a proof that a covering exists, since there might be another obstacle. (As it happens, a covering always exists in that case. It takes a different argument, found by Ralph Gomory.)

**Check.** $$32 + 30 = 62 = 2 \times 31$$. The number of squares fits. Only the colours do not, and no amount of trial would have shown why every attempt fails.

**Answer:** (a) each domino takes one square of each colour, and the board has 32 of one and 30 of the other. (b) The argument is silent.

</details>

**13.** Prove that $$\sqrt{2} + \sqrt{3}$$ is irrational. You may use that $$\sqrt{2}$$ is irrational. Hint: call the sum r, move $$\sqrt{2}$$ to the other side, and square.

<details class="check" markdown="1">
<summary>Solution</summary>

Suppose, for a contradiction, that $$r = \sqrt{2} + \sqrt{3}$$ is rational. Then $$r - \sqrt{2} = \sqrt{3}$$. Square both sides:

$$r^2 - 2r\sqrt{2} + 2 = 3$$

Solve for $$\sqrt{2}$$. The number r is not 0, because it is greater than 1, so dividing by $$2r$$ is allowed:

$$\sqrt{2} = \frac{r^2 - 1}{2r}$$

If r is rational, then so are $$r^2 - 1$$ and $$2r$$, and so is their quotient: sums, products and quotients of fractions are fractions. So $$\sqrt{2}$$ would be rational. That contradicts the theorem of Step 4. ∎

**Check.** The formula with decimals: $$r \approx 3.14626$$, so $$r^2 \approx 9.89898$$, and $$\frac{8.89898}{6.29253} \approx 1.41421$$. That is $$\sqrt{2}$$, so the algebra is right.

**Answer:** if the sum were rational, $$\sqrt{2} = \frac{r^2 - 1}{2r}$$ would be rational too.

</details>

## In a paper

Aristotle, in the *Prior Analytics* (about 350 BC), explains what it means to prove something "per impossibile", through the impossible. As his example he gives the proof

> that the diagonal of the square is incommensurate with the side, because odd numbers are equal to evens if it is supposed to be commensurate.

Book I, chapter 23, in the translation of A. J. Jenkinson. The line is one clause long, and it contains the whole proof of Step 4. Read it piece by piece.

- **"The diagonal of the square ... with the side"**: the ratio of the two lengths, which is $$\sqrt{2}$$.
- **"Commensurate"**: measurable by a common unit. Two lengths are commensurate if some small length fits a whole number of times into both: p times into one, q times into the other. Then their ratio is $$\frac{p}{q}$$. So "incommensurate" is the Greek way to say that the ratio is irrational.
- **"If it is supposed to be commensurate"**: the first line of a proof by contradiction. Suppose $$\sqrt{2} = \frac{p}{q}$$.
- **"Odd numbers are equal to evens"**: the collision. In lowest terms, p and q are not both even. The proof shows that p is even, so q must be odd. Then it shows that q is even. One number would be odd and even at once.

Aristotle does not explain the proof. He mentions it in passing, as an example that his readers know. So in the fourth century BC this was already the standard example of the method.

Papers today use the same form and announce it with the same kind of phrase: "Suppose, for the sake of contradiction, that ..." or "Assume to the contrary that ...". When you meet it, do three things. Write down what exactly is supposed. Watch for the line that says "a contradiction", and find the two statements that collide. Then check whether every assumption from the first lines was used. The [paper lab](/math/reading-and-reasoning/paper-lab/) of this stage reads two famous proofs of this kind, by Georg Cantor and by Alan Turing.

## In code

Optional. Nothing later depends on it.

The search that cannot succeed, and the near misses from the top of the page.

```python
import math


def near_misses(limit):
    """Fractions p/q with q below limit and p^2 one away from 2 q^2."""
    found = []
    for q in range(1, limit):
        p = math.isqrt(2 * q * q)
        for top in (p, p + 1):
            if abs(top * top - 2 * q * q) == 1:
                found.append((top, q))
    return found


if __name__ == "__main__":
    print(any(math.isqrt(2 * q * q) ** 2 == 2 * q * q for q in range(1, 100_000)))
    print(near_misses(1000))
```

It prints `False`, and then the list
`[(1, 1), (3, 2), (7, 5), (17, 12), (41, 29), (99, 70), (239, 169), (577, 408), (1393, 985)]`.

Task: each pair in the list comes from the one before it by a simple rule. Find the rule, and prove that it always turns a miss by 1 into a miss by 1.

<details class="check" markdown="1">
<summary>Solution</summary>

The rule: from $$(p, q)$$ go to $$(p + 2q,\ p + q)$$. For example $$(7, 5)$$ gives $$(17, 12)$$.

A direct proof. *Target:* the new miss is the old miss with the opposite sign.

$$
\begin{aligned}
(p + 2q)^2 - 2\,(p + q)^2 &= p^2 + 4pq + 4q^2 - 2p^2 - 4pq - 2q^2 \\[4pt]
&= -\,(p^2 - 2q^2)
\end{aligned}
$$

So if $$p^2 - 2q^2$$ is 1 or −1, the next pair gives −1 or 1. The misses alternate in sign and never grow, while q does. Divide by $$q^2$$: the square of the fraction differs from 2 by only $$\frac{1}{q^2}$$. That is why the fractions come closer and closer to $$\sqrt{2}$$, from above and from below in turn, and by Step 4 none of them ever arrives.

```python
if __name__ == "__main__":
    p, q = 1, 1
    for _ in range(8):
        p, q = p + 2 * q, p + q
        print(p, q, p * p - 2 * q * q)
```

</details>
