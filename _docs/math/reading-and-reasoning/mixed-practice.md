---
title: "Stage 2 Mixed Practice"
description: "Twenty-four problems from the whole stage on reading and reasoning, in no order and without labels, each with a complete solution. You practise deciding what a sentence claims, whether it needs a proof or a counterexample, and which method fits."
kind: practice
level: Beginner
time: 3 h
math: true
prereqs:
  - /math/reading-and-reasoning/contradiction-and-contrapositive/
next:
  - /math/reading-and-reasoning/paper-lab/
---

In the lessons of this stage the page told you what to do with a statement: negate it, prove it directly, look for a counterexample. In a paper, or at work, a statement arrives without that label. You have to decide what it claims and what it needs.

This page has twenty-four problems from all seven lessons, in no order. Some also need the algebra of Stage 1.

## How to work

The four moves stay the same, in writing:

1. **Asked.** What exactly is claimed or wanted? Write an if-then with its quantifiers where there is one.
2. **Plan.** Which job is it: read, decide, refute, prove? If a proof: direct, by cases, by contrapositive, by contradiction?
3. **Work.** One line per step, with a reason for each.
4. **Close.** Test with numbers, test the edges, and write the answer as a sentence.

Every solution opens with a line called **Recognise it**. It says what in the wording gives the kind of problem away. Read it even where you were right.

The problems are not tidy. In some the right answer is "that does not follow" or "that cannot be decided", one contains data that cannot be true, and several ask you to judge somebody else's reasoning.

Do them in two sittings of twelve.

## Problems 1 to 12

**1.** A statistics manual gives this formula for a "test statistic":

$$z = \frac{\bar{x} - \mu_0}{\sigma / \sqrt{n}}$$

Here n is the number of measurements and $$\sigma$$ is their known spread. (a) Read the formula aloud, and say what the bar and the subscript 0 most likely mean. (b) Compute z for $$\bar{x} = 52.3$$, $$\mu_0 = 50$$, $$\sigma = 6$$ and $$n = 36$$. (c) The same mean is found with four times as many measurements. What happens to z?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A formula with decorations that you have not been told about. The job is to read it: name each symbol, then follow the order of the operations.

(a) "z equals x bar minus mu nought, divided by: sigma over the square root of n." A bar over a letter is a mean, so $$\bar{x}$$ is the mean of the measurements. A subscript 0 marks a fixed reference value: $$\mu_0$$ is the value that the mean is compared with. The formula measures how far the mean is from the reference, in units of $$\sigma / \sqrt{n}$$.

(b) The bottom first: $$\frac{6}{\sqrt{36}} = \frac{6}{6} = 1$$. Then $$z = \frac{52.3 - 50}{1} = 2.3$$.

(c) With $$n = 144$$ the bottom is $$\frac{6}{12} = 0.5$$, and $$z = \frac{2.3}{0.5} = 4.6$$. Four times the measurements doubles z, because n stands under a square root, in the bottom of the bottom.

**Check.** The units: $$\bar{x}$$, $$\mu_0$$ and $$\sigma$$ have the same unit, and $$\sqrt{n}$$ has none, so z is a pure number.

**Answer:** (b) $$z = 2.3$$. (c) z doubles, to 4.6.

</details>

**2.** A rental contract says: "If the rent is more than 10 days late, a fee is charged." Which of these follow from the sentence? (a) The rent was 3 days late, so no fee may be charged. (b) No fee was charged, so the rent was not more than 10 days late. (c) A fee was charged, so the rent was more than 10 days late. (d) Describe the one situation that would break the sentence.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** One if-then sentence, and conclusions drawn from it in several directions. Name each direction.

Write L for "more than 10 days late" and F for "a fee is charged". The sentence is "if L, then F".

(a) "If not L, then not F": the inverse. It does not follow. The sentence is silent about rent that is 3 days late.

(b) "If not F, then not L": the contrapositive. It follows.

(c) "If F, then L": the converse. It does not follow. A fee might be charged for another reason.

(d) L and not F: the rent is more than 10 days late and no fee is charged.

**Check.** A case for (c): a fee for a returned payment, with the rent on time. The sentence is kept, and (c) is false.

**Answer:** only (b) follows. A tenant who wants (a) needs a second sentence in the contract: "a fee is charged *only if* the rent is more than 10 days late".

</details>

**3.** A survey of 80 households reports: 55 own a bicycle, 48 own a car, and 15 own both. (a) Show that the report cannot be right. (b) If the 55 and the 48 are right, between which bounds must the number that own both lie?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Counts of two overlapping groups inside a total. That is the counting rule for two sets: $$\lvert A \cup B \rvert = \lvert A \rvert + \lvert B \rvert - \lvert A \cap B \rvert$$.

(a) By the rule, the households with a bicycle or a car number $$55 + 48 - 15 = 88$$. But there are only 80 households. A part cannot be larger than the whole.

(b) Call the number that own both b. The union has $$103 - b$$ households, and that is at most 80, so $$b \ge 23$$. And b cannot exceed the smaller group, so $$b \le 48$$.

**Check.** The two ends: $$b = 23$$ gives a union of exactly 80, so every household owns at least one. $$b = 48$$ means every car owner has a bicycle, and the union is 55.

**Answer:** (a) the union would be 88 out of 80. (b) Between 23 and 48 households.

</details>

**4.** A building has four locks and three keys. Key 1 opens locks A and B. Key 2 opens locks B, C and D. Key 3 opens locks A and D. Decide whether each statement is true, and write its negation in plain words. (a) For every lock there is a key that opens it. (b) There is a key that opens every lock.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "For every ... there is" against "there is ... for every": the same words in the other order. Check the first lock by lock, and the second key by key.

(a) Lock A: keys 1 and 3. Lock B: keys 1 and 2. Lock C: key 2. Lock D: keys 2 and 3. Every lock has a key. **True.** Negation: there is a lock that no key opens.

(b) Key 1 fails on C. Key 2 fails on A. Key 3 fails on B. No key opens everything. **False.** Negation: every key fails on at least one lock. That negation is true, and the three failures just listed prove it.

**Check.** (b) is the stronger statement: a master key would make (a) true at once. The other direction fails, as this building shows.

**Answer:** (a) true, (b) false.

</details>

**5.** A student writes: "For all real numbers a and b, $$\lvert a + b \rvert = \lvert a \rvert + \lvert b \rvert$$." (a) Settle the claim. (b) For which a and b does the equation hold?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A "for all" statement that looks like a rule. Hunt at the edges before believing it: here, numbers of opposite sign.

(a) $$a = 1$$, $$b = -1$$: the left side is $$\lvert 0 \rvert = 0$$, and the right side is $$1 + 1 = 2$$. The claim is false.

(b) If a and b are both at least 0, both sides are $$a + b$$. If both are at most 0, both sides are $$-(a + b)$$. If one is positive and the other negative, the sum on the left partly cancels, and the left side is smaller. So the equation holds exactly when a and b do not have opposite signs.

**Check.** $$a = -2$$, $$b = -5$$: $$\lvert -7 \rvert = 7 = 2 + 5$$. $$a = 3$$, $$b = -5$$: $$\lvert -2 \rvert = 2$$, and $$3 + 5 = 8$$.

**Answer:** (a) false, for example with 1 and −1. (b) Exactly when a and b do not have opposite signs. Zero goes with either sign. In general only $$\lvert a + b \rvert \le \lvert a \rvert + \lvert b \rvert$$ is true.

</details>

**6.** A text defines: "A set S of real numbers is *closed under addition* if for all x and y in S, the sum $$x + y$$ is in S." Which of these sets are closed under addition? (a) the even integers (b) the odd integers (c) $$\{0\}$$ (d) $$\{-1, 0, 1\}$$ (e) the positive real numbers (f) $$\varnothing$$

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A definition that you have never seen, with a "for all" inside. Test each set against the wording. Note that x and y may be the same element.

(a) Yes. $$2j + 2k = 2\,(j + k)$$ is even.

(b) No. $$1 + 1 = 2$$, and 2 is not odd.

(c) Yes. The only sum is $$0 + 0 = 0$$.

(d) No. $$1 + 1 = 2$$ is not in the set.

(e) Yes. The sum of two positive numbers is positive.

(f) Yes. A "for all" over an empty set is true: there is no pair that could fail.

**Check.** (b) and (d) each need only one failing pair, and it uses the same element twice. The definition says "for all x and y", and not "for all different x and y".

**Answer:** (a), (c), (e) and (f) are closed under addition. (b) and (d) are not.

</details>

**7.** (a) Prove: for every integer n, the difference $$(n + 1)^2 - n^2$$ is odd, and it is equal to the sum of n and $$n + 1$$. (b) Use it to get $$51^2$$ from $$50^2$$ without multiplying.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Prove: for every integer n" with an expression to compute. A direct proof: expand, and aim at the shape $$2 \times (\text{an integer}) + 1$$.

(a) Let n be an integer. Then

$$(n + 1)^2 - n^2 = n^2 + 2n + 1 - n^2 = 2n + 1$$

That is odd by the definition, since n is an integer. And $$2n + 1 = n + (n + 1)$$. ∎

(b) $$51^2 = 50^2 + (50 + 51) = 2500 + 101 = 2601$$.

**Check.** A small case: $$4^2 - 3^2 = 16 - 9 = 7 = 3 + 4$$.

**Answer:** (a) the difference is $$2n + 1$$. (b) $$51^2 = 2601$$.

</details>

**8.** A group walks 26 km in 5 hours. (a) Prove that there is one of the five hours in which the group covered at least 5.2 km. (b) Does it follow that in one of the five hours it covered exactly 5.2 km? (c) Does it follow that in one of the five hours it covered more than 5.2 km?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "There is at least one ..." about an unknown hour. Nothing to compute with, so suppose the opposite.

(a) Suppose, for a contradiction, that in each of the five hours the group covered less than 5.2 km. Then the total is less than $$5 \times 5.2 = 26$$ km. But the total is 26 km. Contradiction. ∎

(b) No. Hours of 6, 6, 6, 4 and 4 km add up to 26, and none is 5.2. (The question is about the five hours of the walk, counted from the start. For sixty minutes that may begin at any moment the answer is yes. At a steady pace within each hour, the sixty minutes that begin 2.4 hours after the start have $$3.6 + 1.6 = 5.2$$ km.)

(c) No. Five hours of exactly 5.2 km each add up to 26, and none is above 5.2.

**Check.** (a) on the example of (b): the hours with 6 km are at least 5.2.

**Answer:** (a) by contradiction, as above. (b) and (c) do not follow. "At least" is all that the total gives.

</details>

**9.** Put "necessary", "sufficient", "both" or "neither" in place of the question mark, and write the if-then sentence that you used.
(a) For an integer, being divisible by 4 is **?** for being even.
(b) For a real number x, $$x^2 > 0$$ is **?** for $$x > 0$$.
(c) For a rectangle, having four equal sides is **?** for being a square.
(d) For an integer, being odd is **?** for being prime.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The words "necessary" and "sufficient" are if-then sentences in disguise. "A is sufficient for B" is "if A, then B". "A is necessary for B" is "if B, then A".

(a) Sufficient. "If divisible by 4, then even" is true. Not necessary: 6 is even and not divisible by 4.

(b) Necessary. "If $$x > 0$$, then $$x^2 > 0$$" is true. Not sufficient: $$x = -3$$ has $$x^2 > 0$$ and is not positive.

(c) Both. A rectangle is a square exactly when its four sides are equal.

(d) Neither. Not sufficient: 9 is odd and not prime. Not necessary: 2 is prime and not odd.

**Check.** Each "not" above comes with a counterexample: 6, −3, 9 and 2.

**Answer:** sufficient, necessary, both, neither.

</details>

**10.** (a) Work out $$\displaystyle\sum_{k=1}^{4} \frac{1}{k\,(k + 1)}$$ as a fraction. (b) Work out the same sum up to 1, 2 and 3 as well, and guess a formula for the sum up to n. (c) Test your guess for $$n = 5$$. Is it now proved?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A sum sign: a loop. Write out the terms. Then a pattern, which is a conjecture until somebody proves it.

(a) The terms for $$k = 1, 2, 3, 4$$:

$$\frac{1}{2} + \frac{1}{6} + \frac{1}{12} + \frac{1}{20} = \frac{30 + 10 + 5 + 3}{60} = \frac{48}{60} = \frac{4}{5}$$

(b) Up to 1: $$\frac{1}{2}$$. Up to 2: $$\frac{1}{2} + \frac{1}{6} = \frac{2}{3}$$. Up to 3: $$\frac{2}{3} + \frac{1}{12} = \frac{3}{4}$$. Up to 4: $$\frac{4}{5}$$. The guess: the sum up to n is $$\frac{n}{n + 1}$$.

(c) The next term is $$\frac{1}{30}$$, and $$\frac{4}{5} + \frac{1}{30} = \frac{24 + 1}{30} = \frac{25}{30} = \frac{5}{6}$$. The guess holds. It is not proved: five cases say nothing about the sixth. Stage 5 proves it.

**Check.** A reason to believe the pattern, which is the idea of the proof: $$\frac{1}{k\,(k+1)} = \frac{1}{k} - \frac{1}{k + 1}$$. For $$k = 3$$: $$\frac{1}{3} - \frac{1}{4} = \frac{1}{12}$$.

**Answer:** (a) $$\frac{4}{5}$$. (b) $$\frac{n}{n + 1}$$, as a conjecture. (c) It gives $$\frac{5}{6}$$, which fits, and it is still a conjecture.

</details>

**11.** Prove: for every integer n, if $$n^2$$ is not divisible by 5, then n is not divisible by 5.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** An if-then with "not" in both parts. Turn it round: the contrapositive has no "not" at all.

*Contrapositive:* if n is divisible by 5, then $$n^2$$ is divisible by 5.

**Proof.** Let $$n = 5k$$ for an integer k. Then $$n^2 = 25k^2 = 5\,(5k^2)$$, and $$5k^2$$ is an integer. So 5 divides $$n^2$$. This proves the contrapositive, and so the statement. ∎

**Check.** $$n = 10$$: $$100 = 5 \times 20$$. And a case of the original: $$n = 7$$ has $$n^2 = 49$$, not divisible by 5, and 7 is not divisible by 5.

**Answer:** by contrapositive, in one line of algebra. A direct proof would have to start from "$$n^2$$ is not of the form $$5k$$", which gives nothing to compute with.

</details>

**12.** Four people try to refute four claims. Which refutations are valid?
(a) Claim: every multiple of 6 is a multiple of 3. Refutation: "9 is a multiple of 3 and not of 6."
(b) Claim: for every positive real number x, $$x + \frac{1}{x} \ge 2$$. Refutation: "$$x = -1$$ gives −2."
(c) Claim: the square of every real number is positive. Refutation: "$$0^2 = 0$$, and 0 is not positive."
(d) Claim: every prime number greater than 2 is odd. Refutation: "2 is prime and even."

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Counterexamples to judge. A counterexample must meet the assumptions of the claim and fail its conclusion. Check both for each.

(a) Not valid. The claim is "if multiple of 6, then multiple of 3". The number 9 is not a multiple of 6, so it does not meet the assumption. It is a counterexample to the converse.

(b) Not valid. −1 is not a positive number.

(c) Valid. 0 is a real number, and its square is not positive. The claim is false. It becomes true with "not negative" in place of "positive", or with "every real number except 0".

(d) Not valid. 2 is not greater than 2.

**Check.** The three claims that survived are in fact true: $$6k = 3\,(2k)$$. The second was proved in lesson 2.6. And an even number greater than 2 has the divisor 2 and so is not prime.

**Answer:** only (c) is a valid refutation.

</details>

## Problems 13 to 24

**13.** Let A be the set of real numbers x with $$\lvert x - 3 \rvert \le 2$$, and B the set of real numbers x with $$x^2 > 4$$. Write A, B, $$A \cap B$$ and $$A \cup B$$ as intervals or unions of intervals.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two conditions on one real number, joined by "and" and by "or". Solve each, draw both on one number line, and read off the overlap and the union. Watch the end points.

*A:* the distance from x to 3 is at most 2. So $$1 \le x \le 5$$, and $$A = [1, 5]$$.

*B:* $$x^2 > 4$$ means $$x > 2$$ or $$x < -2$$. So $$B = (-\infty, -2) \cup (2, \infty)$$.

*Both:* the part of $$[1, 5]$$ that lies above 2. The point 2 itself is not in B. So $$A \cap B = (2, 5]$$.

*At least one:* everything below −2, and everything from 1 on. So $$A \cup B = (-\infty, -2) \cup [1, \infty)$$.

**Check.** Test points: $$x = 2$$ is in A and not in B ($$4 > 4$$ is false), so it is not in the intersection and is in the union. $$x = 5$$ is in both. $$x = 0$$ is in neither. $$x = -3$$ is in B only.

**Answer:** $$A = [1, 5]$$, $$B = (-\infty, -2) \cup (2, \infty)$$, $$A \cap B = (2, 5]$$, $$A \cup B = (-\infty, -2) \cup [1, \infty)$$.

</details>

**14.** Write the negation of each sentence in plain words, without putting "it is not true that" in front.
(a) Every invoice over 500 was approved by two managers.
(b) Some student solved every problem.
(c) No reading was above 80 or below 20.
(d) If it rains, the match is cancelled.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Negations of sentences with "every", "some", "no", "or" and "if". Each has its own rule: "every" turns into "some ... not", "or" turns into "and", and an if-then is broken in exactly one way.

(a) Some invoice over 500 was not approved by two managers.

(b) Every student left at least one problem unsolved.

(c) Some reading was above 80 or below 20. (The sentence says "no reading was outside the range", and its negation is "some reading was outside".)

(d) It rains and the match is not cancelled.

**Check.** A sentence and its negation can never both be true, and never both be false. Test (b): in a class in which Ana solved everything, the sentence is true and the negation is false. In a class in which each student missed something, it is the other way round.

**Answer:** as above. The negation of (d) is not an if-then sentence.

</details>

**15.** A theorem: "Let a, b and c be real numbers with $$a \neq 0$$. If $$b^2 - 4ac > 0$$, then the equation $$ax^2 + bx + c = 0$$ has exactly two real solutions." For each equation, say whether the theorem applies and what it tells you. Then say what is actually the case.
(a) $$2x^2 - 3x - 5 = 0$$ (b) $$x^2 + 2x + 1 = 0$$ (c) $$0x^2 + 2x - 4 = 0$$ (d) $$x^2 + x + 1 = 0$$

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A theorem with two assumptions, and cases to run through it. List the assumptions, check each one, and stay silent where one fails.

(a) $$a = 2 \neq 0$$, and $$b^2 - 4ac = 9 + 40 = 49 > 0$$. The theorem applies: exactly two real solutions. They are $$x = \frac{3 \pm 7}{4}$$, so $$x = 2.5$$ and $$x = -1$$.

(b) $$b^2 - 4ac = 4 - 4 = 0$$, which is not greater than 0. The theorem is silent. In fact the equation is $$(x + 1)^2 = 0$$ and has one solution, $$x = -1$$.

(c) $$a = 0$$. The theorem is silent. In fact the equation is $$2x - 4 = 0$$, with the one solution $$x = 2$$.

(d) $$b^2 - 4ac = 1 - 4 = -3$$. The theorem is silent. In fact the equation has no real solution, since $$x^2 + x + 1 = \left(x + \frac{1}{2}\right)^2 + \frac{3}{4}$$ is never 0.

**Check.** (a): $$2 \times 6.25 - 7.5 - 5 = 0$$ and $$2 + 3 - 5 = 0$$.

**Answer:** the theorem applies only in (a). In (b), (c) and (d) it says nothing, and the facts about them come from other arguments.

</details>

**16.** (a) Prove that no perfect square ends in the digit 2, 3, 7 or 8. You may use that the last digit of a product depends only on the last digits of the factors. (b) Is 4,728,367 a perfect square? (c) Is 4,731,625 a perfect square?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A statement about last digits, for all whole numbers. There are only ten last digits, so a proof by cases that covers everything.

(a) The last digit of $$n^2$$ depends only on the last digit d of n. The ten cases:

| d | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $$d^2$$ | 0 | 1 | 4 | 9 | 16 | 25 | 36 | 49 | 64 | 81 |
| last digit | 0 | 1 | 4 | 9 | 6 | 5 | 6 | 9 | 4 | 1 |

The last digits that occur are 0, 1, 4, 5, 6 and 9. The digits 2, 3, 7 and 8 never occur. ∎

(b) It ends in 7. By (a) it is not a perfect square.

(c) It ends in 5, which is allowed. The theorem is silent, and another argument is needed. Which squares are near? A calculator gives $$\sqrt{4{,}731{,}625} \approx 2175.23$$, so test the whole numbers on either side: $$2175^2 = 4{,}730{,}625$$ and $$2176^2 = 4{,}734{,}976$$. The number 4,731,625 lies strictly between them. A whole number up to 2175 has a square that is too small, and one from 2176 on has a square that is too large. So it is not a perfect square.

**Check.** $$2175^2$$ by problem 7 in reverse: $$2176^2 - 2175^2 = 2175 + 2176 = 4351$$, and $$4{,}730{,}625 + 4351 = 4{,}734{,}976$$.

**Answer:** (b) no, by its last digit. (c) no, but the last digit could not tell you.

</details>

**17.** (a) Prove: between any two different rational numbers there is another rational number. (b) Is the same true with "integer" in place of "rational number"?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "For any two ... there is ...". To prove it, give a recipe that turns any two into a third, and check that the result has the properties claimed.

(a) Let a and b be rational numbers with $$a < b$$. Take $$m = \frac{a + b}{2}$$.

*It is rational:* a sum of two fractions is a fraction, and half of a fraction is a fraction.

*It lies between:* from $$a < b$$, add a on both sides: $$2a < a + b$$, so $$a < m$$. Add b on both sides: $$a + b < 2b$$, so $$m < b$$. ∎

(b) No. Between the integers 1 and 2 there is no integer. The recipe fails at the first check: $$\frac{1 + 2}{2} = 1.5$$ is not an integer.

**Check.** $$a = \frac{1}{3}$$, $$b = \frac{1}{2}$$: $$m = \frac{5}{12}$$. In twelfths: 4, 5 and 6.

**Answer:** (a) the mean of the two is rational and lies between them. (b) False, with 1 and 2 as a counterexample.

</details>

**18.** A drawer holds 10 black, 10 blue and 10 grey socks, loose. You take socks in the dark. (a) How many must you take to be sure of two of the same colour? (b) How many to be sure of two blue ones?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "To be sure" means: in every possible case, also the worst. Objects into boxes, and more objects than boxes.

(a) The boxes are the three colours. With 4 socks in 3 colours, some colour has at least two, by the pigeonhole principle. And 3 socks are not enough: they could be one of each colour. So 4.

(b) Think of the worst case: all 10 black and all 10 grey come first. That is 20 socks without two blue ones, and even 21 socks may contain only one blue. With 22 socks, at most 20 are not blue, so at least 2 are blue. So 22.

**The wrong turn** is to answer 4, or 11, by thinking of a likely draw. "To be sure" is a "for all" over every order in which the socks can come.

**Check.** Each answer has two halves, and both are needed: the number is enough (an argument for every case), and one fewer is not enough (one bad case).

**Answer:** (a) 4 socks. (b) 22 socks.

</details>

**19.** A lab manual says that the period T of a mass m swinging on a spring satisfies $$T \propto \sqrt{m}$$. With a mass of 0.2 kg the period is 0.9 s. Predict the period for (a) 0.8 kg and (b) 0.45 kg. (c) Which mass gives a period of 2.7 s?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The sign $$\propto$$: "is proportional to". The constant is not given and is not needed. Work with ratios.

$$T \propto \sqrt{m}$$ means that $$\frac{T_2}{T_1} = \sqrt{\frac{m_2}{m_1}}$$.

(a) The mass is 4 times as large, so the period is $$\sqrt{4} = 2$$ times as long: 1.8 s.

(b) $$\frac{0.45}{0.2} = 2.25$$, and $$\sqrt{2.25} = 1.5$$. The period is $$1.5 \times 0.9 = 1.35$$ s.

(c) The period is 3 times as long, so $$\sqrt{\frac{m_2}{m_1}} = 3$$ and the mass is 9 times as large: 1.8 kg.

**Check.** Size: more mass, slower swing, in all three. And (c) backwards: $$\sqrt{9} = 3$$, and $$3 \times 0.9 = 2.7$$.

**Answer:** (a) 1.8 s, (b) 1.35 s, (c) 1.8 kg.

</details>

**20.** A shop's rule: "Shipping is free if the order is over 50 and the address is domestic, or if the customer is a member." (a) Write the rule with the letters V (over 50), D (domestic) and M (member). (b) Decide for each customer whether shipping is free: Ana, order 80, abroad, no member. Ben, order 30, domestic, member. Chen, order 50, domestic, no member. (c) Write the exact condition under which shipping is **not** free.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A rule in words with "and", "or" and brackets that the words only hint at. Turn it into letters, then use De Morgan for the negation.

(a) Free $$= (V \text{ and } D) \text{ or } M$$.

(b) Ana: V true, D false, M false. $$(V \text{ and } D)$$ is false, M is false. Not free. Ben: M is true. Free. Chen: an order of exactly 50 is not *over* 50, so V is false, and M is false. Not free.

(c) The negation of "(V and D) or M" is "not (V and D), and not M", which is

$$(\text{not } V \text{ or not } D) \text{ and not } M$$

In words: the customer is no member, and the order is at most 50 or goes abroad.

**Check.** The three customers against (c): Ana is no member and her order goes abroad: not free. Ben is a member: (c) is false, so free. Chen is no member and the order is at most 50: not free. Both descriptions agree.

**Answer:** (b) Ana no, Ben yes, Chen no. (c) No member, and the order is at most 50 or not domestic.

</details>

**21.** Rational or irrational? Give a reason for each. You may use that $$\sqrt{2}$$ is irrational.
(a) $$\sqrt{16}$$ (b) $$\sqrt{2} \cdot \sqrt{8}$$ (c) $$3\sqrt{2}$$ (d) $$\sqrt{2} + (1 - \sqrt{2})$$ (e) $$\frac{\sqrt{2}}{2}$$

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Rational" is settled by showing a fraction. "Irrational" is a "there is no", which needs a proof by contradiction. A root sign in the question decides nothing.

(a) Rational: $$\sqrt{16} = 4 = \frac{4}{1}$$.

(b) Rational: $$\sqrt{2} \cdot \sqrt{8} = \sqrt{16} = 4$$.

(c) Irrational. Suppose $$3\sqrt{2} = r$$ with r rational. Then $$\sqrt{2} = \frac{r}{3}$$ would be rational. Contradiction.

(d) Rational: the roots cancel, and the value is 1.

(e) Irrational. Suppose $$\frac{\sqrt{2}}{2} = r$$ with r rational. Then $$\sqrt{2} = 2r$$ would be rational. Contradiction.

**Check.** (b) and (d) show that a product and a sum of irrational numbers can be rational. Decimals for (b): $$1.41421 \times 2.82843 \approx 4.0000$$.

**Answer:** (a), (b) and (d) are rational. (c) and (e) are irrational.

</details>

**22.** $$1 + 3 = 4$$, $$1 + 3 + 5 = 9$$, $$1 + 3 + 5 + 7 = 16$$. (a) State a conjecture about the sum of the first n odd numbers, and test it for $$n = 5$$ and $$n = 6$$. (b) The nth odd number is $$2n - 1$$. Use problem 7 to explain why the pattern can never break.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A pattern in a few cases: a conjecture. Then the question that turns a pattern into a proof: what carries one case to the next?

(a) Conjecture: the sum of the first n odd numbers is $$n^2$$. For $$n = 5$$: $$16 + 9 = 25 = 5^2$$. For $$n = 6$$: $$25 + 11 = 36 = 6^2$$.

(b) Problem 7, with $$n - 1$$ in place of n, says $$n^2 - (n - 1)^2 = 2\,(n - 1) + 1 = 2n - 1$$. So the step from one square to the next is exactly the nth odd number. If the sum of the first $$n - 1$$ odd numbers is $$(n - 1)^2$$, then adding the nth odd number gives $$(n - 1)^2 + (2n - 1) = n^2$$. The pattern starts right, with $$1 = 1^2$$, and each case hands it on to the next.

This is the link that the circle and its regions did not have. An argument of this kind, "it starts, and each case passes it on", is called induction. Stage 5 makes it a method.

**Check.** The step for $$n = 4$$: $$4^2 - 3^2 = 7$$, and 7 is the fourth odd number.

**Answer:** (a) the sum is $$n^2$$, and it gives 25 and 36. (b) Each square differs from the one before by the next odd number.

</details>

**23.** Let $$S = \{\, x \in \mathbb{Z} : x^2 < 20 \,\}$$ and $$T = \{\, 2k + 1 : k \in \mathbb{N}_0,\ k \le 4 \,\}$$. (a) List the elements of S and of T. (b) Find $$S \cap T$$ and $$T \setminus S$$. (c) How many elements has $$S \cup T$$?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Set-builder notation. Before the bar or colon: what kind of thing an element is. After it: the test. In T there is no test on the elements themselves: the expression in front is a recipe, and k runs through 0, 1, 2, 3, 4.

(a) $$4^2 = 16 < 20$$ and $$5^2 = 25$$, so $$S = \{-4, -3, -2, -1, 0, 1, 2, 3, 4\}$$, with 9 elements. And $$T = \{1, 3, 5, 7, 9\}$$, with 5 elements.

(b) $$S \cap T = \{1, 3\}$$. $$T \setminus S = \{5, 7, 9\}$$.

(c) $$\lvert S \cup T \rvert = 9 + 5 - 2 = 12$$.

**Check.** (c) by listing: the 9 elements of S and the 3 new ones 5, 7 and 9.

**Answer:** (b) $$\{1, 3\}$$ and $$\{5, 7, 9\}$$. (c) 12 elements.

</details>

**24.** Two phone plans. Plan A costs 30 a month and 0.10 for each unit used. Plan B costs 12 a month and 0.25 for each unit. A salesman says: "Plan A is cheaper." (a) Refute that as a statement about all customers. (b) Find a number N so that this is true: for every usage u greater than N, plan A is cheaper. (c) Write (b) with quantifiers.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A claim without a quantifier. Read as "for all", it needs one counterexample. Read as "from some point on", it needs an inequality solved.

(a) A customer who uses 0 units pays 30 on plan A and 12 on plan B. Plan A is not cheaper for everybody.

(b) Plan A is cheaper when

$$30 + 0.10\,u < 12 + 0.25\,u$$

Subtract 12 and $$0.10\,u$$: $$18 < 0.15\,u$$. Divide by 0.15, which is positive: $$u > 120$$. So $$N = 120$$ works, and so does every larger N.

(c) $$\exists N\ \ \forall u > N:\ \ 30 + 0.10\,u < 12 + 0.25\,u$$

**Check.** At $$u = 120$$ both plans cost 42. At $$u = 121$$: A costs 42.10 and B costs 42.25. At $$u = 100$$: A costs 40 and B costs 37.

**Answer:** (a) false for a customer with no usage. (b) $$N = 120$$. For more than 120 units a month, plan A is cheaper.

</details>

## After the twenty-four

Mark each problem: the answer agrees, and you could defend every step. Then sort your misses.

- **You did not see what kind of statement it was.** Read the "Recognise it" lines of the misses again, and do those problems afresh in a week.
- **You saw it and chose a method that did not fit.** Step 7 of [lesson 2.6](/math/reading-and-reasoning/direct-proof-and-counterexample/) and Step 7 of [lesson 2.7](/math/reading-and-reasoning/contradiction-and-contrapositive/) are the two tables to read again.
- **You drew a conclusion that does not follow.** Find which direction you used: the converse, the inverse, or a theorem whose assumption fails. Problems 2, 8, 15 and 16 are of that kind.

<details class="check" markdown="1">
<summary>Which lessons each problem draws on</summary>

| Problems | Lesson |
| --- | --- |
| 1, 10, 19 | [Reading a Formula Aloud](/math/reading-and-reasoning/reading-a-formula-aloud/) |
| 3, 6, 13, 23 | [Sets and Intervals](/math/reading-and-reasoning/sets-and-intervals/) |
| 2, 9, 14, 20 | [Statements](/math/reading-and-reasoning/statements/) |
| 4, 6, 14, 24 | [For All, There Exists](/math/reading-and-reasoning/quantifiers/) |
| 6, 10, 15, 22 | [Definitions, Theorems and Proofs](/math/reading-and-reasoning/definitions-theorems-proofs/) |
| 5, 7, 12, 16, 17 | [Direct Proof and Counterexample](/math/reading-and-reasoning/direct-proof-and-counterexample/) |
| 8, 11, 18, 21 | [Contradiction and Contrapositive](/math/reading-and-reasoning/contradiction-and-contrapositive/) |

Several problems appear twice, because they need two lessons at once.

</details>

With 19 or more right you are ready for the [paper lab](/math/reading-and-reasoning/paper-lab/), where two of the most famous proofs by contradiction are read line by line.
