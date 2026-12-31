---
title: "For All, There Exists"
description: "The two quantifiers that turn 'x > 3' into a claim: for all and there exists. You learn what it takes to prove and to refute each, how to negate them, why their order changes the meaning, and how to find the quantifiers that ordinary mathematical prose leaves out."
level: Beginner
time: 110 min
math: true
prereqs:
  - /math/reading-and-reasoning/statements/
next:
  - /math/reading-and-reasoning/definitions-theorems-proofs/
---

## The problem

A team runs four tests of its software every night, on three machines. This morning two engineers each summarise the night in one sentence.

- Ana: "Every test failed on some machine."
- Ben: "Some machine failed every test."

The manager hears the same bad news twice. Here is what happened in the night.

| | machine A | machine B | machine C |
| --- | --- | --- | --- |
| test 1 | failed | passed | passed |
| test 2 | passed | failed | passed |
| test 3 | passed | passed | failed |
| test 4 | failed | passed | passed |

Ana is right. Go through the tests: each one has a machine on which it failed. Ben is wrong. Go through the machines: A passed tests 2 and 3, B passed three tests, C passed three tests. No machine failed everything.

The two sentences use the same words, and they call for different repairs. If Ben were right, one machine would be broken, and you would replace it. Since Ana is right, the failures are scattered, and the fault is more likely in the software or in the tests.

The only difference between the sentences is the order of "every" and "some". Everyday speech is careless about this order, and listeners guess what is meant. Mathematics reads the words strictly in the order in which they stand.

**How do you say exactly whether a claim is about all things or about some thing, and why does the order of the two change the meaning?**

## Building the idea

### Step 1: A sentence with a gap

"$$x > 3$$" is not a statement. It is true for 5 and false for 1. It is a sentence with a gap, and it becomes true or false when the gap is filled. Write such a sentence as $$P(x)$$, read "P of x".

There are two ways to make a statement out of $$P(x)$$ without choosing one particular x. You can claim that it holds for **every** x, or that it holds for **at least one**. In both cases you must say where x comes from: a set D, called the **domain**. The same sentence can be true over one domain and false over another.

### Step 2: For all

$$\forall x \in D:\ P(x)$$

Read: "for all x in D, P of x". The sign $$\forall$$ is an A turned upside down, for "all". The statement claims that P holds for every single element of D, with no exception.

- $$\forall x \in \mathbb{R}:\ x^2 \ge 0$$ is true. No real number has a negative square.
- $$\forall x \in \mathbb{R}:\ x^2 > 0$$ is false. It fails for $$x = 0$$.

The second line shows how a "for all" dies. **One element for which P fails is enough.** Such an element is called a **counterexample**. To *prove* a "for all", examples are never enough when D is infinite: a million cases that work say nothing about the next one. That takes an argument, and [lesson 2.6](/math/reading-and-reasoning/direct-proof-and-counterexample/) shows how.

### Step 3: There exists

$$\exists x \in D:\ P(x)$$

Read: "there exists an x in D such that P of x", or "for some x in D". The sign $$\exists$$ is an E turned round, for "exists". The statement claims that at least one element of D makes P true. It does not say which, and it does not say that there is only one.

- $$\exists x \in \mathbb{Z}:\ x^2 = 9$$ is true. $$x = 3$$ does it. So does −3, and that does no harm.
- $$\exists x \in \mathbb{Z}:\ x^2 = 2$$ is false. No integer has the square 2.
- $$\exists x \in \mathbb{R}:\ x^2 = 2$$ is true. The domain decides.

An "exists" is proved by **one element that works**, called a **witness**. It is refuted only by showing that *every* element fails, which is a "for all" claim and needs an argument.

| | To prove it | To refute it |
| --- | --- | --- |
| for all x: P(x) | an argument that covers every x | one counterexample |
| there exists x: P(x) | one witness | an argument that covers every x |

If the domain is finite, the two signs are old friends. Over $$D = \{1, 2, 3\}$$,

$$\begin{aligned} \forall x \in D:\ P(x) \quad &\text{is} \quad P(1) \text{ and } P(2) \text{ and } P(3) \\[4pt] \exists x \in D:\ P(x) \quad &\text{is} \quad P(1) \text{ or } P(2) \text{ or } P(3) \end{aligned}$$

"For all" is a long "and". "There exists" is a long "or". When "exactly one" is meant, texts write $$\exists!$$ and say "there exists a unique x".

### Step 4: Saying no to "all" and to "some"

What is the opposite of "all swans are white"? Not "no swan is white". One black swan is enough to refute the first sentence, and it leaves most swans white.

$$\text{not } \big(\forall x:\ P(x)\big) \quad \text{is the same as} \quad \exists x:\ \text{not } P(x)$$

And the opposite of "some swan is green" is that every single swan fails to be green:

$$\text{not } \big(\exists x:\ P(x)\big) \quad \text{is the same as} \quad \forall x:\ \text{not } P(x)$$

**Negating swaps the two signs and negates what comes after them.** This is the rule of the last lesson again. A "for all" is a long "and", its negation is a long "or" of negated parts, and a long "or" is a "there exists".

### Step 5: Two signs, and their order

Back to the test report. Let $$F(t, m)$$ stand for "test t failed on machine m". The two engineers said:

$$\begin{aligned} &\text{Ana:} \quad \forall t\ \ \exists m:\ F(t, m) \\[4pt] &\text{Ben:} \quad \exists m\ \ \forall t:\ F(t, m) \end{aligned}$$

Read Ana's line from left to right: "for every test there is a machine such that the test failed on it". The machine comes *after* the test, so it may be a different machine for each test. In the table: **every row has a cross somewhere.**

Read Ben's line: "there is a machine such that for every test, the test failed on it". The machine comes *first*. It is one machine, fixed before any test is named, and it must serve for all of them. In the table: **one column is full of crosses.**

{% include figure.html name="quantifiers-grids" caption="Left: last night's report. Every row has a cross, each in whatever column it likes. Right: what the report would have to look like for Ben's sentence. One column is full." %}

The rule behind it: **what is introduced later may depend on everything that was introduced before it.** In "for all t there exists m", the m is chosen with t already known. In "there exists m for all t", the m is chosen blind.

Two signs of the same kind may change places. "For all x, for all y" and "for all y, for all x" both say "for every pair". "There is an x and there is a y" is the same as the other way round. Only a "for all" and a "there exists" must keep their order.

One direction always holds. If one column is full, then every row has a cross, namely in that column. So Ben's sentence would imply Ana's. The converse fails, as last night shows.

### Step 6: Read it as a game

A statement with several signs is easiest to judge as a game between you and a doubter. Go through the signs from left to right.

- At each $$\forall$$ the **doubter** picks the value, and picks the one that is worst for you.
- At each $$\exists$$ **you** pick the value, knowing everything that was picked before.
- At the end, the sentence after the colon is checked. If it is true, you win.

The statement is true exactly when you can win whatever the doubter does.

Take $$\forall x \in \mathbb{R}\ \ \exists y \in \mathbb{R}:\ x + y = 0$$. The doubter names x. You answer with $$y = -x$$. You win every time, so the statement is true.

Now swap the signs: $$\exists y \in \mathbb{R}\ \ \forall x \in \mathbb{R}:\ x + y = 0$$. You must name y first. Whatever you name, the doubter picks an x other than $$-y$$, and the sum is not 0. You lose, so the statement is false. It claims that one number y cancels every x, and there is no such number.

### Step 7: Saying no to a statement with two signs

Apply the rule of Step 4 once for each sign, from left to right. The "not" moves inwards, and each sign that it passes flips.

$$\begin{aligned} &\text{not } \big(\forall t\ \ \exists m:\ F(t, m)\big) && \\ &\exists t\ \ \text{not } \big(\exists m:\ F(t, m)\big) && \text{the first sign flips} \\ &\exists t\ \ \forall m:\ \text{not } F(t, m) && \text{the second sign flips} \end{aligned}$$

In words: the opposite of "every test failed on some machine" is "some test failed on no machine", that is, **some test passed on every machine**. In the table that would be a row without a cross.

So the negation itself is routine: flip every sign, keep the order, and negate the sentence at the end. The thinking comes afterwards, when you read the result back in plain words and check that it is what you meant.

One thing stays as it is: **the domain**. The negation of "for all $$x > 0$$, P(x)" is "there is an $$x > 0$$ without P(x)", and not "there is an $$x \le 0$$ ...". If all positive numbers are claimed to have a property, only a positive number can refute it.

### Step 8: The signs that are not written

Texts rarely write $$\forall$$ and $$\exists$$. They use words, and often they leave even the words out. Part of reading is to put them back.

| The text says | It means |
| --- | --- |
| $$(a + b)^2 = a^2 + 2ab + b^2$$ | for all numbers a and b |
| if n is divisible by 4, then n is even | for all whole numbers n: if n is divisible by 4, then n is even. Every if-then with a letter in it has a silent "for all" in front |
| the equation $$x^2 = 2$$ has a solution | there exists a real x with $$x^2 = 2$$ |
| $$x^2 \ge 0$$ for real x | for all x in $$\mathbb{R}$$. The sign can come at the end |
| for some $$k \in \mathbb{Z}$$ | there exists an integer k |
| f is **bounded** | there exists a number M such that for all x, $$\lvert f(x) \rvert \le M$$ |
| for **sufficiently large** n, ... | there exists a number N such that for all $$n \ge N$$, ... |
| for **arbitrarily large** n, ... | for every number N there exists an $$n \ge N$$ such that ... |

The last two rows differ only in the order of the signs, and they differ in meaning. "$$n^2 > 100n$$ for sufficiently large n" is true: from 101 on it always holds. "n is even for arbitrarily large n" is true: however far out you go, there is an even number beyond. But "n is even for sufficiently large n" is false: there is no point from which all numbers are even.

One word to distrust is "any". "If any number in the list is negative" means "some". "Any number squared is not negative" means "every". When you write, say "every" or "some". When you read "any", work out which is meant.

The other thing to distrust is a "for every" at the end of a sentence. "There is a number N with $$a_n < N$$ for all n" and "there is a lid for every pot" have the same shape, and they mean opposite orders: one N for all n, but a different lid for each pot. When a sign comes last, ask whether the thing that exists may change with it. When you write, put the words in the order that you mean.

## Why it works

**Why negation flips the signs.** To refute "all the elements have the property", you must produce an element without it. Producing an element is what "there exists" means. To refute "some element has the property", you must rule out the elements one by one, all of them. Ruling out all is what "for all" means. The two rules of Step 4 are these two sentences in symbols.

**Why "one for all" implies "for each, one".** Suppose $$\exists y\ \forall x:\ P(x, y)$$ is true, with the witness $$y_0$$. In the game for $$\forall x\ \exists y:\ P(x, y)$$, the doubter names an x, and you answer $$y_0$$ every time. You win every time. A strategy that ignores the doubter's move is still a strategy.

**Why the converse fails.** In the game for $$\forall x\ \exists y$$ you may answer differently for different x. Winning that way gives you a *rule* that turns each x into a y. It does not give you a single y. In the test report the rule was "test 1 fails on A, test 2 on B, test 3 on C, test 4 on A", and no single machine could replace it.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Read the signs from left to right as a game. At "for all" your opponent chooses, at "there exists" you choose, and whoever chooses later knows more. To negate, swap the roles of the two players.
</div>

## Worked by hand

### Example 1: Four statements over five numbers

Let x and y both come from $$D = \{1, 2, 3, 4, 5\}$$. Decide each statement.
(a) $$\forall x\ \exists y:\ x + y = 6$$ (b) $$\exists y\ \forall x:\ x + y = 6$$ (c) $$\exists x\ \forall y:\ xy \le 5$$ (d) $$\forall x\ \exists y:\ xy = 6$$

**Asked.** True or false, four times, each with its reason: a strategy, a witness or a counterexample.

**Plan.** Play the game. At "for all" think as the doubter and look for the worst value. At "there exists" look for a value that works, and remember that it may use what was chosen before it.

**Work.**

(a) The doubter names x. You answer $$y = 6 - x$$. For x from 1 to 5 that is 5, 4, 3, 2, 1, and each of these is in D. You always win: **true**.

(b) You must name y first. Then $$x + y = 6$$ must hold for all five x at once. But for a given y only one x fits, $$x = 6 - y$$. The doubter names another: **false**.

(c) You name x first, and it must keep $$xy \le 5$$ for every y up to 5. Try $$x = 1$$: the products are 1, 2, 3, 4, 5. All are at most 5. A witness: **true**.

(d) The doubter names x and wants to make $$xy = 6$$ impossible. For $$x = 1$$ you would need $$y = 6$$, which is not in D. A counterexample: **false**.

**Close.** Check each answer against the plain meaning. (a) says every number in D has a partner in D that completes it to 6. Yes: the pairs are 1 and 5, 2 and 4, 3 and 3. (b) says one number completes all five to 6. Absurd. (d) fails for 1, and also for 4 and for 5, as you can test. One failure would have been enough.

(a) and (b) are the same sentence with the signs swapped, and one is true and the other false. That is the opening problem in numbers.

### Example 2: Negating before deciding

Decide whether each statement is true. Write its negation first.
(a) Every real number has a real square root.
(b) There is a smallest positive real number.

**Asked.** For each: the statement in symbols, its negation in symbols and in words, and which of the two is true.

**Plan.** Put the signs back in. Negate by flipping each sign. Of a statement and its negation, exactly one is true, so attack whichever is easier.

<details class="check" markdown="1">
<summary>Your move: write (a) in symbols, negate it, and decide. Then open.</summary>

Statement: $$\forall x \in \mathbb{R}\ \ \exists y \in \mathbb{R}:\ y^2 = x$$

Negation: $$\exists x \in \mathbb{R}\ \ \forall y \in \mathbb{R}:\ y^2 \neq x$$. In words: some real number is not the square of any real number.

The negation is true. A witness is $$x = -1$$: every square is at least 0, so no y has $$y^2 = -1$$. So the statement is false.

</details>

<details class="check" markdown="1">
<summary>Your move: the same for (b). "Smallest" hides a "for all". Then open.</summary>

"x is the smallest positive real number" means: x is positive, and every positive y is at least x.

Statement: $$\exists x > 0\ \ \forall y > 0:\ x \le y$$

Negation: $$\forall x > 0\ \ \exists y > 0:\ y < x$$. In words: for every positive number there is a smaller positive number.

The negation is true. Play its game: the doubter names any positive x, and you answer $$y = \frac{x}{2}$$, which is positive and smaller. You always win. So the statement is false: there is no smallest positive real number.

</details>

**Close.** Both statements sounded plausible, and both are false. In both cases the negation was the easier side: for (a) it needed one witness, and for (b) one simple strategy. Writing the negation first is a habit worth having. It often shows which side can be settled with a single number.

### Example 3: "For large n", made exact

Two methods process n records. Method A needs $$50n + 600$$ steps. Method B needs $$n^2$$ steps. A report says: "Method A is faster." Is that true?

Here is the plan. Work it before you open the solution.

**Plan.** "A is faster" has a hidden sign in front of it. Try the candidates: for all n, for some n, for all sufficiently large n. Test small and large values of n first. Then find exactly where the comparison turns, with the algebra of [lesson 1.8](/math/algebra-refresher/quadratics/).

<details class="check" markdown="1">
<summary>Solution</summary>

**Asked.** The true statement that the report should have made, with its numbers.

**Work.** Test some values.

| n | A: $$50n + 600$$ | B: $$n^2$$ | faster |
| --- | --- | --- | --- |
| 10 | 1,100 | 100 | B |
| 40 | 2,600 | 1,600 | B |
| 60 | 3,600 | 3,600 | neither |
| 100 | 5,600 | 10,000 | A |

So "for all n, A is faster" is false, with $$n = 10$$ as a counterexample. "For all n, B is faster" is false too, with $$n = 100$$. "There exists an n for which A is faster" is true, and too weak to be of any use.

The table suggests the useful claim: from some point on, A is always faster.

$$\exists N\ \ \forall n \ge N:\ 50n + 600 < n^2$$

To prove an "exists", name a witness. Find where the two sides are equal:

$$\begin{aligned} n^2 - 50n - 600 = 0 \quad&\Leftrightarrow\quad (n - 60)(n + 10) = 0 \\[4pt] &\Leftrightarrow\quad n = 60 \text{ or } n = -10 \end{aligned}$$

For n above 60 both brackets are positive, so $$n^2 - 50n - 600 > 0$$, which says $$n^2 > 50n + 600$$. So $$N = 61$$ is a witness: for every n from 61 on, A is faster.

**Close.** Test both sides of the turning point. $$n = 61$$: A needs 3,650 and B needs 3,721. A is faster. $$n = 59$$: A needs 3,550 and B needs 3,481. B is faster. The witness is not unique: $$N = 100$$ or $$N = 1{,}000$$ would prove the same statement. A statement with "there exists N" asks for one N that works, and not for the best one.

**The wrong turn** is to test a few values on one side of 60 and to put "for all" in front of what you saw. Somebody who tries 10, 20 and 30 concludes that B is always faster. Somebody who tries 100 and 1,000 concludes that A is. *How to notice:* a comparison of two formulas can change direction. Find the crossing point before you claim anything about "all".

**Answer:** the report should say: "For 61 records or more, method A is faster. For fewer than 60, method B is faster, and at exactly 60 they are equal."

</details>

## What people get wrong

- **The order of the signs ignored.** "For every lock there is a key that opens it" and "there is one key that opens every lock" are different claims. The second describes a master key. Beware of "there is a key for every lock": in everyday English it can mean either. *How to notice:* ask whether the thing that exists may change when the other thing changes.
- **"None are" used as the opposite of "all are".** The opposite of "all pass" is "at least one fails". *How to notice:* a statement and its opposite can never both be false. "All pass" and "all fail" can.
- **The domain negated together with the rest.** The opposite of "every positive x has the property" is about a positive x, too. *How to notice:* the counterexample must be one of the things that the claim is about.
- **A "for all" taken as proved by examples.** A thousand cases are a thousand cases. *How to notice:* ask how many elements the domain has.
- **An "exists" taken as refuted by a failed search.** "I tried ten values and none worked" refutes nothing.
- **A witness that secretly depends on a later choice.** In $$\exists y\ \forall x$$, the y must be named before x is known. Writing "$$y = -x$$" there is cheating.
- **The domain forgotten.** $$\exists x:\ x^2 = 2$$ is false over the integers and true over the real numbers.
- **"All" taken to imply "some".** If the domain is empty, every "for all" over it is true and every "exists" is false. Problem 13 shows where that bites.
- **"Any" read without thought.** It can mean "every" or "some".

## Your turn

Read every statement as a game before you decide.

### Warm-up

**1.** True or false? Give a witness, a counterexample or a short reason.
(a) $$\forall x \in \mathbb{R}:\ x^2 \ge x$$ (b) $$\exists x \in \mathbb{Z}:\ 2x = 7$$ (c) $$\exists x \in \mathbb{Q}:\ 2x = 7$$ (d) $$\forall n \in \mathbb{N}:\ n^2 + n \text{ is even}$$ (e) $$\exists x \in \mathbb{R}:\ x^2 < x$$ (f) $$\forall x \in \mathbb{R}:\ \lvert x \rvert \ge x$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) False. Counterexample: $$x = \frac{1}{2}$$, whose square is $$\frac{1}{4}$$.

(b) False. $$2x$$ is even for every integer x, and 7 is odd.

(c) True. Witness: $$x = \frac{7}{2}$$.

(d) True. $$n^2 + n = n(n + 1)$$, a product of two whole numbers in a row. One of them is even.

(e) True. Witness: $$x = \frac{1}{2}$$ again.

(f) True. For $$x \ge 0$$ both sides are equal. For $$x < 0$$ the left side is positive and the right side negative.

**Check.** (a) and (e) are a statement and its negation: "for all x, $$x^2 \ge x$$" against "for some x, $$x^2 < x$$". Exactly one of them must be true, and that is so.

**Answer:** F, F, T, T, T, T.

</details>

**2.** Write the negation of each statement, in symbols or in plain words. Then say which is true, the statement or its negation.
(a) $$\forall x \in \mathbb{R}:\ x^2 \neq 2$$ (b) $$\exists n \in \mathbb{N}:\ n + 1 = n$$ (c) All prime numbers are odd. (d) Some triangle in the plane has two right angles.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Negation: $$\exists x \in \mathbb{R}:\ x^2 = 2$$. The negation is true, with the witness $$\sqrt{2}$$.

(b) Negation: $$\forall n \in \mathbb{N}:\ n + 1 \neq n$$. The negation is true: subtracting n from both sides of $$n + 1 = n$$ would give $$1 = 0$$.

(c) Negation: some prime number is even. The negation is true, with the witness 2.

(d) Negation: every triangle in the plane has at most one right angle. The negation is true: the three angles add up to 180°, and two right angles would leave nothing for the third.

**Answer:** in all four cases the negation is the true one.

</details>

**3.** True or false? All letters stand for real numbers.
(a) $$\forall x\ \exists y:\ x + y = 0$$ (b) $$\exists y\ \forall x:\ x + y = 0$$ (c) $$\exists x\ \forall y:\ xy = 0$$ (d) $$\forall x\ \exists y:\ xy = 1$$ (e) $$\forall x \neq 0\ \ \exists y:\ xy = 1$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) True. Strategy: answer every x with $$y = -x$$.

(b) False. No single y cancels every x.

(c) True. Witness: $$x = 0$$. Then $$xy = 0$$ whatever y is. Here one value does serve for all y.

(d) False. Counterexample: $$x = 0$$. No y gives $$0 \times y = 1$$.

(e) True. Strategy: answer every x other than 0 with $$y = \frac{1}{x}$$.

**Check.** (d) and (e) differ only in the domain of x. Taking the one bad element out of the domain turns a false statement into a true one.

**Answer:** T, F, T, F, T.

</details>

**4.** A tick in the grid means that the row and the column go together. Decide the four statements, where r runs over the rows and c over the columns.

| | c1 | c2 | c3 | c4 |
| --- | --- | --- | --- | --- |
| r1 | ✓ | | ✓ | |
| r2 | | ✓ | ✓ | |
| r3 | ✓ | ✓ | ✓ | |
| r4 | | | ✓ | |

(a) Every row r has a tick in some column c. (b) There is one column c that has a tick in every row r. (c) There is one row r that has a tick in every column c. (d) Every column c has a tick in some row r.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Every row has at least one tick: true.

(b) One column is full of ticks: c3. True.

(c) One row is full of ticks: no. Even r3 has no tick under c4. False.

(d) Every column has at least one tick: c4 has none. False.

**Check.** (b) implies (a), as it must: the full column c3 gives every row its tick. And (c) would imply (d), so with (d) false, (c) has to be false as well.

**Answer:** T, T, F, F.

</details>

**5.** Write each sentence with the two signs.
(a) Every positive real number has a positive square root.
(b) There is no largest integer.
(c) Between any two different real numbers there is another real number.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\forall x > 0\ \ \exists y > 0:\ y^2 = x$$

(b) "There is a largest integer" would be $$\exists n \in \mathbb{Z}\ \forall m \in \mathbb{Z}:\ m \le n$$. The sentence denies it, so flip the signs: $$\forall n \in \mathbb{Z}\ \ \exists m \in \mathbb{Z}:\ m > n$$. For every integer there is a larger one.

(c) $$\forall a \in \mathbb{R}\ \ \forall b \in \mathbb{R}:\ \big(a < b \ \Rightarrow\ \exists c \in \mathbb{R}:\ a < c < b\big)$$. Here "any" means "every". Of two different numbers one is the smaller. Call it a, and $$a < b$$ covers every pair.

**Check.** Play each game once. (b): the doubter names $$n = 1{,}000$$, and you answer 1,001. (c): the doubter names $$a = 1$$ and $$b = 1.1$$, and you answer the midpoint, 1.05.

**Answer:** as above. In (b) the word "no" turned an "exists, for all" into a "for all, exists".

</details>

**6.** Read this statement aloud, decide it, and then play it: $$\forall \varepsilon > 0\ \ \exists n \in \mathbb{N}:\ \frac{1}{n} < \varepsilon$$. Which n do you answer when the doubter names $$\varepsilon = 0.003$$? Which rule turns any $$\varepsilon$$ into an n?

<details class="check" markdown="1">
<summary>Solution</summary>

Aloud: "For every positive epsilon there is a natural number n such that one over n is less than epsilon." In plain words: the numbers $$\frac{1}{n}$$ get below any positive bound, however small.

It is true. $$\frac{1}{n} < \varepsilon$$ is the same as $$n > \frac{1}{\varepsilon}$$, because both sides are positive. So any whole number above $$\frac{1}{\varepsilon}$$ is a winning answer.

For $$\varepsilon = 0.003$$: $$\frac{1}{0.003} = 333.3...$$, so $$n = 334$$ works, and so does every larger n.

**Check.** $$\frac{1}{334} \approx 0.002994 < 0.003$$. And 333 would not do: $$\frac{1}{333} \approx 0.003003$$.

**Answer:** true. Answer with any whole number greater than $$\frac{1}{\varepsilon}$$, for example 334 when $$\varepsilon = 0.003$$. This sentence is the seed of the limits in Stage 8.

</details>

### In the wild

**7.** An airline serves the cities P, Q, R, S and T, and has two hubs, X and Y. Its direct flights are P to X, Q to X, R to Y, S to X, S to Y, and T to Y, each in both directions. (a) Is it true that every city has a direct flight to some hub? (b) Is it true that some hub has a direct flight to every city? (c) The airline advertises: "Between any two of our cities with at most one change." Which of (a) and (b) would guarantee that?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) True. P, Q and S reach X, and R and T reach Y.

(b) False. X has no flight to R or T. Y has no flight to P or Q.

(c) Statement (b) would guarantee it: if one hub reaches every city, change there. Statement (a) does not. P reaches only X, R reaches only Y, and there is no flight between X and Y. The shortest trip from P to R is P, X, S, Y, R, with three changes.

**Check.** The order of the signs. (a) is "for every city there is a hub". (b) is "there is one hub that reaches every city", the master key. (b) implies (a), and not the other way round.

**Answer:** (a) true, (b) false, (c) only (b) would guarantee it. The advertisement itself is false, and the trip from P to R is the counterexample. (That (b) is false would not be enough to show this: a promise can be kept for another reason.)

</details>

**8.** A company has three warehouses. W1 stocks bolts, nuts and washers. W2 stocks nuts, paint and brushes. W3 stocks bolts and paint. A manager claims: "For every order there is a warehouse that has every item of the order." Today's orders are: O1 bolts and nuts, O2 paint and brushes, O3 bolts and paint, O4 nuts, paint and bolts. (a) Write the claim with three signs. (b) Is it true for today's orders? (c) Write its negation in plain words.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\forall \text{ orders } o$$ $$\exists \text{ warehouses } w$$ $$\forall \text{ items } i \text{ of } o:$$ $$w \text{ stocks } i$$

(b) Play it. The doubter names an order, you name a warehouse, and the doubter then names an item of that order.

- O1, bolts and nuts: W1 has both.
- O2, paint and brushes: W2 has both.
- O3, bolts and paint: W3 has both.
- O4, nuts, paint and bolts: W1 lacks paint, W2 lacks bolts, W3 lacks nuts.

For O4 every warehouse you name loses to some item. The claim is false, and O4 is the counterexample.

(c) Flip all three signs: "There is an order such that every warehouse lacks at least one item of it."

**Check.** The negation, read on the data: the order is O4, and each of the three warehouses lacks one of its items. The negation is true, so the claim is false. They agree.

**Answer:** (b) false, because of order O4. (c) There is an order that no single warehouse can fill completely.

</details>

**9.** Put the missing signs back, and say whether each statement is then true.
(a) $$a^2 - b^2 = (a - b)(a + b)$$ (b) The equation $$x^3 = 5$$ has a real solution. (c) $$x^2 - 6x + 10 > 0$$ (d) The function $$f(x) = x^2$$ on the real numbers is not bounded.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\forall a \in \mathbb{R}\ \forall b \in \mathbb{R}:\ a^2 - b^2 = (a - b)(a + b)$$. True: expand the right side.

(b) $$\exists x \in \mathbb{R}:\ x^3 = 5$$. True. The witness is the cube root of 5, about 1.71.

(c) $$\forall x \in \mathbb{R}:\ x^2 - 6x + 10 > 0$$. True. Complete the square: $$x^2 - 6x + 10 = (x - 3)^2 + 1$$, which is at least 1.

(d) Bounded means $$\exists M\ \forall x:\ \lvert f(x) \rvert \le M$$. Not bounded is the negation: $$\forall M\ \ \exists x \in \mathbb{R}:\ x^2 > M$$. True. Strategy: whatever M the doubter names, answer with $$x = \lvert M \rvert + 1$$. Its square is at least $$\lvert M \rvert + 1$$, which is more than M.

**Check.** (d) with numbers: the doubter names $$M = 1{,}000{,}000$$, you answer $$x = 1{,}000{,}001$$, and $$x^2$$ is far above M.

**Answer:** all four are true once the signs are in place: "for all a and b", "there exists x", "for all x", and "for all M there exists x".

</details>

**10.** Find a number N such that $$2n^2 > 7n + 30$$ for all whole numbers $$n \ge N$$. Is your N the smallest that works?

<details class="check" markdown="1">
<summary>Solution</summary>

Bring everything to one side and factor.

$$2n^2 - 7n - 30 > 0 \quad\Leftrightarrow\quad (2n + 5)(n - 6) > 0$$

For positive n the first bracket is positive. So the product is positive exactly when $$n - 6 > 0$$, that is, for $$n > 6$$. The smallest whole number that works is 7, and from there on the inequality holds for every n.

**Check.** Expand: $$(2n + 5)(n - 6) = 2n^2 - 12n + 5n - 30 = 2n^2 - 7n - 30$$. Test both sides of the turning point. $$n = 7$$: $$98 > 79$$, true. $$n = 6$$: $$72 > 72$$, false, because the two sides are equal.

**Answer:** $$N = 7$$, and it is the smallest. Any larger N would also be a correct answer to "find an N".

</details>

### Stretch

**11.** Let x, y and z come from $$D = \{1, 2, 3, 4, 5\}$$. Decide each statement. For a true one give the strategy or the witness.
(a) $$\forall x\ \exists y:\ x + y \text{ is divisible by } 3$$ (b) $$\exists y\ \forall x:\ xy \text{ is even}$$ (c) $$\exists y\ \forall x:\ x + y \text{ is divisible by } 3$$ (d) $$\forall x\ \forall y\ \exists z:\ x + y + z \text{ is divisible by } 5$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) True. A strategy, as a table: answer 1 with 2, 2 with 1, 3 with 3, 4 with 2, 5 with 1. The sums are 3, 3, 6, 6, 6.

(b) True. Witness: $$y = 2$$. Every multiple of 2 is even. $$y = 4$$ works as well.

(c) False. A fixed y would have to make $$1 + y$$ and $$2 + y$$ both divisible by 3. Two numbers in a row are never both multiples of 3.

(d) True. Strategy: the doubter names x and y. Their sum leaves some remainder on division by 5. Answer with the z in D that completes it to the next multiple of 5. If the remainder is 0, answer 5. Since D holds 1 to 5, the needed z is always there.

**Check.** (d) on a case: $$x = 4$$, $$y = 4$$, sum 8, remainder 3. Answer $$z = 2$$, and $$4 + 4 + 2 = 10$$.

**Answer:** T, T, F, T.

</details>

**12.** Find the mistake. A student is asked to negate "for every student there is a book that the student has read", and writes: "for every student there is a book that the student has not read." (a) Give the correct negation. (b) Invent a class of two students and a shelf of two books for which the statement and the student's "negation" are both true. Why does that prove that it is not the negation?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Flip both signs and negate the end: "There is a student such that for every book, the student has not read it." In plain words: some student has read none of the books.

The student negated only the end of the sentence and left both signs as they were.

(b) Students Ann and Bo, books K and L. Ann has read K only, and Bo has read L only.

- "For every student there is a book that the student has read": true. Ann has K, Bo has L.
- "For every student there is a book that the student has not read": also true. Ann lacks L, Bo lacks K.

A statement and its negation can never both be true. These two are both true in this class, so the second is not the negation of the first.

**Check.** The correct negation on this class: has some student read none of the books? No. It is false, as the negation of a true statement must be.

**Answer:** (a) some student has read none of the books. (b) Any class in which each student has read some but not all of the books.

</details>

**13.** (a) "All the unicorns in my garden are pink." True or false? (b) "There is a pink unicorn in my garden." True or false? (c) A build system reports: "All 0 tests passed." Is the report true? Is it good news?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) True. To refute a "for all" you need a counterexample: a unicorn in my garden that is not pink. There is no unicorn in my garden at all, so there is no counterexample. A "for all" over an empty domain is always true. This is the false if-part of the last lesson: "for all things x: if x is a unicorn in my garden, then x is pink".

(b) False. An "exists" needs a witness, and the domain is empty.

(c) The report is true, by (a), and it is no news at all. A true "for all" tells you something only if you know that the domain is not empty. Here nothing was tested. A careful build system treats an empty test run as a failure for exactly this reason.

**Check.** The negations. Of (a): "some unicorn in my garden is not pink", which is false, so (a) is true. Of (b): "every unicorn in my garden is not pink", which is true by the same reasoning as (a), so (b) is false.

**Answer:** (a) true, (b) false, (c) true and worthless. "All" does not imply "some" unless the domain has at least one element.

</details>

## In a paper

> $$\begin{aligned} &f(n) = O\big(g(n)\big) \quad \text{means:} \\[4pt] &\exists\, C > 0\ \ \exists\, n_0\ \ \forall\, n \ge n_0:\ \ \lvert f(n) \rvert \le C\, g(n) \end{aligned}$$

In today's notation. The definition was fixed in this form for computer science by Donald Knuth in *Big Omicron and Big Omega and Big Theta*, SIGACT News, 1976, where he proposes to read O as "order at most". It is how every text on algorithms states that a method does not become too slow as its input grows, and this site's page on [counting the cost](/data-structures/foundations/cost/) uses it throughout.

The = in this line is not the = of [lesson 2.1](/math/reading-and-reasoning/reading-a-formula-aloud/). Read it as "is", as in "a square is a rectangle". It cannot be turned round. The definition gives the whole line a meaning, and none to $$O(g(n))$$ alone.

The line has three signs, and their order carries the meaning.

- $$\exists\, C$$: you choose a constant factor. It lets you ignore whether a step takes one microsecond or five.
- $$\exists\, n_0$$: you choose a starting point. It lets you ignore small inputs, where anything can happen.
- $$\forall\, n \ge n_0$$: then the doubter picks any n from there on, and the inequality must hold.

Both of your choices come **before** the doubter's. C and $$n_0$$ are two fixed numbers, and they must serve for all n. This is "sufficiently large n" from Step 8, with one more constant.

Rebuild a case by hand. Claim: $$5n + 20 = O(n)$$. Name the witnesses: $$C = 6$$ and $$n_0 = 20$$. Then check the "for all":

$$5n + 20 \le 6n \quad\Leftrightarrow\quad 20 \le n$$

It holds for every n from 20 on. Other witnesses do as well: $$C = 25$$ with $$n_0 = 1$$, since $$5n + 20 \le 25n$$ is the same as $$1 \le n$$.

And a case that fails. Claim: $$n^2 = O(n)$$. To refute a statement, prove its negation. Flip the three signs:

$$\forall\, C > 0\ \ \forall\, n_0\ \ \exists\, n \ge n_0:\ \ n^2 > C\,n$$

Now the doubter names C and $$n_0$$ first, and you answer with an n. Take any n that is at least $$n_0$$ and larger than C. Then $$n^2 = n \times n > C \times n$$. You win every time, so $$n^2$$ is not $$O(n)$$: no constant factor rescues a square against a straight line.

## In code

Optional. Nothing later depends on it.

Over a finite domain, Python's `all` is "for all" and `any` is "there exists". Nesting them gives the order of the signs.

```python
FAILED = {
    "test 1": {"A"},
    "test 2": {"B"},
    "test 3": {"C"},
    "test 4": {"A"},
}
MACHINES = ["A", "B", "C"]


def ana():
    """For every test there is a machine on which it failed."""
    return all(any(m in FAILED[t] for m in MACHINES) for t in FAILED)


def ben():
    """There is a machine on which every test failed."""
    return any(all(m in FAILED[t] for t in FAILED) for m in MACHINES)


if __name__ == "__main__":
    print(ana(), ben())
```

It prints `True False`. Task: write the negation of Ana's sentence as a function with the signs flipped, and check that it returns the opposite of `ana` for **every** possible night.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
from itertools import product

TESTS = ["test 1", "test 2", "test 3", "test 4"]
MACHINES = ["A", "B", "C"]


def ana(failed):
    """For every test there is a machine on which it failed."""
    return all(any((t, m) in failed for m in MACHINES) for t in TESTS)


def not_ana(failed):
    """There is a test that failed on no machine."""
    return any(all((t, m) not in failed for m in MACHINES) for t in TESTS)


if __name__ == "__main__":
    cells = list(product(TESTS, MACHINES))
    count = 0
    for crosses in product([True, False], repeat=len(cells)):
        failed = {cell for cell, cross in zip(cells, crosses) if cross}
        assert not_ana(failed) == (not ana(failed))
        count += 1
    print(count, "nights checked, no exception")
```

It prints `4096 nights checked, no exception`. The report has 12 cells, so there are $$2^{12} = 4096$$ possible nights. The domain is finite, and trying every element is a proof.

</details>
