---
title: "Stage 5 Mixed Practice"
description: "Twenty-four problems from the whole stage on advanced algebra, in no order and without labels, each with a complete solution. You practise seeing what kind of problem is in front of you: a sum that collapses or one that needs a formula, a term or a total, a rule that settles or one that runs away, a way of counting, a bound, a split fraction or a curve."
kind: practice
level: Intermediate
time: 3 h
math: true
prereqs:
  - /math/advanced-algebra/conic-sections/
next:
  - /math/advanced-algebra/paper-lab/
---

In the lessons of this stage the title told you which tool to take. A lesson on counting asks you to count. At work, a question arrives as a budget, a loop in a program, a map or a line in a report, and nothing says whether it wants a sum, a recurrence, a binomial coefficient or a bound. Seeing that is a skill of its own, and it is trained only by problems that do not announce their kind.

This page has twenty-four problems from all twelve lessons, in no order. Some also need the algebra of Stage 1 and the logarithms of Stage 4.

## How to work

The four moves stay the same, in writing:

1. **Asked.** What exactly is wanted: one term or a total, a count, a formula, a proof, a bound, a curve, a decision?
2. **Plan.** What kind of thing is this? Something added up, something repeated by a rule, something counted, something to be bounded, a fraction to split, a curve to read? Then the finer question of that kind. For a sum: does it collapse, or is it arithmetic or geometric? For a rule: does it settle or run away? For a count: does the order matter, and may a thing be taken again?
3. **Work.** One line per step.
4. **Close.** Test with a small case that you can count or add by hand, ask whether the size is believable, and write the answer as a sentence.

Every solution opens with a line called **Recognise it**. It says what in the wording gives the kind of problem away. Read it even where you were right.

The problems are not tidy. Some answers are "never", "nothing" or "that cannot be decided", and six ask you to find somebody else's mistake.

Do them in two sittings of twelve.

## Problems 1 to 12

**1.** A band has 9 songs ready. How many possibilities are there in each case?

- (a) A set list for a short concert: 4 different songs, in the order in which they are played.
- (b) The 4 songs that go on a record. Only which songs counts.
- (c) Each of the 9 songs either gets a video or does not.
- (d) An encore of 3 songs, one after the other. The audience may call for a song that was already played in the encore.
- (e) A fan buys 3 singles and may buy the same song more than once. Only what is in the bag counts.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Five counts over the same 9 things. Two questions sort them: does the order matter, and may a thing be taken again? Part (c) is a third kind: a yes or no for every song.

(a) Order matters, no song twice: $$9 \cdot 8 \cdot 7 \cdot 6 = 3024$$.

(b) Order does not matter, no song twice: $$\binom{9}{4} = \frac{9 \cdot 8 \cdot 7 \cdot 6}{4 \cdot 3 \cdot 2 \cdot 1} = 126$$.

(c) Two choices for each of 9 songs: $$2^9 = 512$$, and that includes the case of no video at all.

(d) Order matters, and a song may come again: $$9^3 = 729$$.

(e) Order does not matter, and a song may come again. By lesson 5.7 that is $$\binom{9 + 3 - 1}{3} = \binom{11}{3} = 165$$.

**Check.** (a) must be (b) times the number of orders of 4 songs: $$126 \cdot 24 = 3024$$. For (e), count by cases. Three different songs: $$\binom{9}{3} = 84$$. One song twice and another once: $$9 \cdot 8 = 72$$. One song three times: 9. Together $$84 + 72 + 9 = 165$$.

**Answer:** (a) 3,024. (b) 126. (c) 512. (d) 729. (e) 165.

</details>

**2.** A city has 32,000 street trees. Each year it loses 10% of the trees it has, and it plants 2,000 new ones.

- (a) How many trees does it have after one year?
- (b) Where does the number settle in the long run?
- (c) After how many years is it within 500 of that number?
- (d) The council wants 30,000 trees in the long run and cannot change the loss. How many must it plant each year?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "A percentage of what is there, plus a fixed amount, every year" is a rule for the next value from the last one: a recurrence, $$T_{n+1} = 0.9\,T_n + 2000$$. The factor 0.9 is below 1, so the number settles, at the value that the rule leaves unchanged.

(a) $$0.9 \cdot 32{,}000 + 2000 = 30{,}800$$.

(b) The value that stays put obeys $$T = 0.9\,T + 2000$$, so $$0.1\,T = 2000$$ and $$T = 20{,}000$$. There the yearly loss, 10% of 20,000, equals the planting.

(c) The gap to 20,000 is 12,000 at the start and is multiplied by 0.9 each year: $$12{,}000 \cdot 0.9^n \le 500$$ means $$0.9^n \le \frac{1}{24}$$, so

$$n \ge \frac{\ln 24}{\ln (1/0.9)} = \frac{3.178}{0.1054} = 30.2$$

After 31 years.

(d) In the long run the loss equals the planting: 10% of 30,000 is 3,000 trees a year.

**Check.** The formula $$T_n = 20{,}000 + 12{,}000 \cdot 0.9^n$$ gives 30,800 for $$n = 1$$, as in (a). It gives 20,509 for $$n = 30$$ and 20,458 for $$n = 31$$, so 31 is the first year within 500.

**Answer:** (a) 30,800. (b) 20,000. (c) After 31 years. (d) 3,000 a year.

</details>

**3.** What does the equation $$x^2 + 4y^2 - 6x + 8y + F = 0$$ describe for $$F = 9$$, for $$F = 13$$ and for $$F = 14$$?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Squares of x and y with the same sign and different coefficients: the ellipse family. But the family is not yet the curve. The constant decides, and it shows only after the squares are completed.

$$\begin{aligned} & (x - 3)^2 - 9 + 4\,(y + 1)^2 - 4 + F = 0 \\[4pt] & \text{so}\quad (x - 3)^2 + 4\,(y + 1)^2 = 13 - F \end{aligned}$$

- $$F = 9$$: the right side is 4. Divide by 4: $$\frac{(x - 3)^2}{4} + (y + 1)^2 = 1$$. An ellipse with the centre (3, −1) and the half axes 2 along x and 1 along y.
- $$F = 13$$: the right side is 0. Only the point (3, −1).
- $$F = 14$$: the right side is −1. A sum of squares is never negative, so there is no point at all.

**Check.** For $$F = 9$$ the right end of the ellipse is (5, −1). In the equation as given: $$25 + 4 - 30 - 8 + 9 = 0$$.

**Answer:** An ellipse with the centre (3, −1) and the half axes 2 and 1, then the single point (3, −1), then nothing.

</details>

**4.** Without a calculator.

- (a) $$1.02^5$$ to five decimals.
- (b) The coefficient of $$x^3$$ in $$(2x - 3)^5$$.
- (c) The term without x in $$\left(x^2 + \frac{1}{x}\right)^6$$.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A power of a sum of two things, three times: the binomial theorem. In (a) one of the two is small, so a few terms are enough. In (b) and (c) only one term of the expansion is wanted, so find its place and leave the rest alone.

(a) $$(1 + 0.02)^5 = 1 + 5 \cdot 0.02 + 10 \cdot 0.02^2 + 10 \cdot 0.02^3 + \dots$$

$$= 1 + 0.1 + 0.004 + 0.00008 + \dots = 1.10408$$

The next term is $$5 \cdot 0.02^4 = 0.0000008$$, too small to change the fifth decimal.

(b) The term with $$x^3$$ takes $$2x$$ from three brackets and −3 from two: $$\binom{5}{3}\,(2x)^3\,(-3)^2 = 10 \cdot 8 \cdot 9\;x^3$$. The coefficient is 720.

(c) The term that takes $$\frac{1}{x}$$ from k brackets is $$\binom{6}{k}\,(x^2)^{6-k}\,x^{-k} = \binom{6}{k}\,x^{12 - 3k}$$. It has no x when $$12 - 3k = 0$$, so $$k = 4$$, and the term is $$\binom{6}{4} = 15$$.

**Check.** (a) The true value is 1.1040808. (b) The sign: −3 is taken an even number of times, so the coefficient is positive. (c) With $$k = 4$$ the powers are $$(x^2)^2 \cdot x^{-4} = 1$$.

**Answer:** (a) 1.10408. (b) 720. (c) 15.

</details>

**5.** A tower clock strikes the hours: once at 1 o'clock, twice at 2 o'clock, and so on up to twelve times at 12 o'clock, by day and by night. It also strikes once at half past every hour. How many strokes does it make in 24 hours?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The numbers 1, 2, 3 up to 12 rise by the same step: an arithmetic sequence, and the question asks for a total, not for a term. The half hours are a plain count beside it.

The hours of one round of the dial: pair the ends, $$1 + 12$$, $$2 + 11$$ and so on. Six pairs of 13 make 78. The dial goes round twice in 24 hours: $$2 \cdot 78 = 156$$. "Half past" comes 24 times a day, with one stroke each.

$$156 + 24 = 180$$

**Check.** The formula for the sum gives the same: $$\frac{12 \cdot 13}{2} = 78$$. And the size is sensible: the average hour brings 6.5 strokes, and $$24 \cdot 6.5 = 156$$.

**Answer:** 180 strokes.

</details>

**6.** Find the mistake. Somebody claims: "$$n! > 2^n$$ for every whole number $$n \ge 1$$", and proves it like this.

> *Base case.* $$4! = 24$$ and $$2^4 = 16$$, and $$24 > 16$$.
>
> *Step.* Suppose $$n! > 2^n$$. Then $$(n + 1)! = (n + 1) \cdot n! > (n + 1) \cdot 2^n \ge 2 \cdot 2^n = 2^{n+1}$$.
>
> *So* the claim holds for every $$n \ge 1$$.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A proof by induction with a base case that is not 1. The first thing to compare is where the chain starts and where the claim starts.

The step is sound: $$n + 1 \ge 2$$ for every $$n \ge 1$$. The base case is sound too. But the chain of dominoes starts at 4, so the proof shows the claim for $$n \ge 4$$ and says nothing about 1, 2 and 3. And there the claim is false:

| n | n! | 2ⁿ |
| --- | --- | --- |
| 1 | 1 | 2 |
| 2 | 2 | 4 |
| 3 | 6 | 8 |
| 4 | 24 | 16 |

The mistake is the last line, which claims more than the base case supports. Note what the sound step does for $$n = 3$$: it says "if $$3! > 2^3$$, then $$4! > 2^4$$". That sentence is true, and it proves nothing, because its "if" is false. A step alone never proves a claim.

**Check.** The repaired statement is "$$n! > 2^n$$ for every $$n \ge 4$$", and the next case fits: $$5! = 120 > 32$$.

**Answer:** The proof starts at 4 but the claim starts at 1. The claim is false for 1, 2 and 3 and proved for $$n \ge 4$$.

</details>

**7.** For the polynomial $$p(x) = 2x^3 - 3x^2 - 11x + 6$$:

- (a) Find all zeros.
- (b) Write p as a product of factors of the first degree.
- (c) What is the remainder when p is divided by $$x - 1$$?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A polynomial with whole-number coefficients and the word "all zeros": list the few fractions that can be zeros, test, and divide a found factor out. Part (c) asks for a remainder on division by $$x - c$$, and that is just the value $$p(c)$$.

(a) A zero that is a fraction has a top that divides 6 and a bottom that divides 2: $$\pm 1, \pm 2, \pm 3, \pm 6, \pm\frac{1}{2}, \pm\frac{3}{2}$$. Test: $$p(1) = -6$$, $$p(-1) = 12$$, $$p(2) = -12$$, and $$p(-2) = -16 - 12 + 22 + 6 = 0$$. Divide by $$x + 2$$ with the short scheme:

| | 2 | −3 | −11 | 6 |
| --- | --- | --- | --- | --- |
| −2 | | −4 | 14 | −6 |
| | 2 | −7 | 3 | 0 |

The quotient is $$2x^2 - 7x + 3 = (2x - 1)(x - 3)$$. The zeros are −2, $$\frac{1}{2}$$ and 3.

(b) $$p(x) = (x + 2)(2x - 1)(x - 3)$$.

(c) The remainder is $$p(1) = 2 - 3 - 11 + 6 = -6$$.

**Check.** The coefficients know the zeros. Their sum must be $$-\frac{-3}{2} = \frac{3}{2}$$: $$-2 + \frac{1}{2} + 3 = \frac{3}{2}$$. Their product must be $$-\frac{6}{2} = -3$$: $$-2 \cdot \frac{1}{2} \cdot 3 = -3$$.

**Answer:** (a) −2, $$\frac{1}{2}$$ and 3. (b) $$(x + 2)(2x - 1)(x - 3)$$. (c) −6.

</details>

**8.** A playground swing is pulled back and let go. Its first swing covers 3.0 m. Every later swing covers 94% of the one before.

- (a) How far does the seat travel altogether, if the rule holds for ever?
- (b) After how many swings has it covered 90% of that distance?
- (c) Somebody says: "It never quite stops, so the distance grows without limit." What is wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Every one is 94% of the one before" is a constant factor: a geometric sequence. "Altogether, for ever" asks for the sum of all its terms, an infinite geometric series with the ratio 0.94.

(a) The ratio is below 1 in size, so the series has a sum. It is the first term over 1 minus the ratio: $$\frac{3.0}{0.06} = 50$$ m.

(b) After n swings the distance is $$50\,(1 - 0.94^n)$$. It reaches 45 m when $$0.94^n \le 0.1$$:

$$n \ge \frac{\ln 0.1}{\ln 0.94} = \frac{-2.3026}{-0.0619} = 37.2$$

After 38 swings.

(c) Endlessly many terms do not make an endless sum. Here each term is a fixed share of the one before, and all the terms after the n-th one together are only $$50 \cdot 0.94^n$$. The distance comes as close to 50 m as you like and never passes it.

**Check.** $$0.94^{37} = 0.1013$$, not yet below 0.1, and $$0.94^{38} = 0.0952$$. The first two swings give $$3.0 + 2.82 = 5.82$$, and the formula gives $$50\,(1 - 0.8836) = 5.82$$.

**Answer:** (a) 50 m. (b) After 38 swings. (c) A sum of endlessly many terms can be finite: this one never passes 50 m.

</details>

**9.** A floor is measured as 12.0 m by 5.0 m. Each length may be off by up to 0.1 m in either direction.

- (a) Find the largest and the smallest area that the floor can have.
- (b) Get a bound for the error of the area 60 square metres without multiplying out the extreme cases, by slipping in a middle term.
- (c) Somebody says: "Each length is off by at most 0.1, so the area is off by at most $$0.1 \cdot 0.1 = 0.01$$ square metres." What is wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two measured numbers with error bars and a product of them. The question is not "what is the area" but "how far off can it be": a bound. For the error of a product, the tool is the middle term of lesson 5.10.

(a) Largest: $$12.1 \cdot 5.1 = 61.71$$. Smallest: $$11.9 \cdot 4.9 = 58.31$$.

(b) Call the true lengths a and b. Slip in the term $$12\,b$$:

$$ab - 60 = (a - 12)\,b + 12\,(b - 5)$$

By the triangle inequality, with $$b \le 5.1$$:

$$\lvert ab - 60 \rvert \le 0.1 \cdot 5.1 + 12 \cdot 0.1 = 0.51 + 1.2 = 1.71$$

(c) The error of a product is not the product of the errors. Each error is multiplied by the other length: $$0.1 \cdot 5$$ and $$0.1 \cdot 12$$, together 1.7. The product of the two errors, 0.01, is only the small part on top. The true bound, 1.71, is 171 times the claimed one.

**Check.** The bound of (b) is reached: $$61.71 - 60 = 1.71$$. On the other side the error is a little smaller, $$60 - 58.31 = 1.69$$, because there the small part works the other way.

**Answer:** (a) Between 58.31 and 61.71 square metres. (b) At most 1.71 square metres. (c) The errors must each be multiplied by the other length, which gives about 1.7, not 0.01.

</details>

**10.** Split into simple fractions.

- (a) $$\dfrac{3x + 11}{x^2 - x - 6}$$
- (b) $$\dfrac{x^2 + 1}{x^2 - x}$$
- (c) Use (a) to say, without a calculator, roughly what the first fraction is at $$x = 3.01$$.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A fraction of two polynomials to be taken apart: partial fractions. Before anything else, compare the degrees. In (b) the top is as high as the bottom, so a division comes first.

(a) The bottom is $$(x - 3)(x + 2)$$. Cover up and put in the zeros: $$A = \frac{3 \cdot 3 + 11}{3 + 2} = 4$$ and $$B = \frac{3 \cdot (-2) + 11}{-2 - 3} = -1$$.

$$\frac{3x + 11}{x^2 - x - 6} = \frac{4}{x - 3} - \frac{1}{x + 2}$$

(b) Top-heavy. $$x^2 + 1 = 1 \cdot (x^2 - x) + (x + 1)$$, so the fraction is $$1 + \frac{x + 1}{x\,(x - 1)}$$. Cover up: over x the number is $$\frac{0 + 1}{0 - 1} = -1$$, over $$x - 1$$ it is $$\frac{1 + 1}{1} = 2$$.

$$\frac{x^2 + 1}{x^2 - x} = 1 - \frac{1}{x} + \frac{2}{x - 1}$$

(c) Near 3 the piece $$\frac{4}{x - 3}$$ rules: a pole of the strength 4. At 3.01 it is $$\frac{4}{0.01} = 400$$, and the other piece is about $$-\frac{1}{5} = -0.2$$. Roughly 399.8.

**Check.** (a) At $$x = 1$$: the fraction is $$\frac{14}{-6} = -\frac{7}{3}$$, and the pieces give $$-2 - \frac{1}{3} = -\frac{7}{3}$$. (b) At $$x = 2$$: the fraction is $$\frac{5}{2}$$, and the pieces give $$1 - \frac{1}{2} + 2 = \frac{5}{2}$$. (c) Directly: $$\frac{20.03}{0.01 \cdot 5.01} = 399.8$$.

**Answer:** (a) $$\frac{4}{x - 3} - \frac{1}{x + 2}$$. (b) $$1 - \frac{1}{x} + \frac{2}{x - 1}$$. (c) About 399.8.

</details>

**11.** The board for the game of Go is ruled into 18 by 18 small squares. How many squares of all sizes can be found on it, with their sides along the lines?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Of all sizes" means one count for each size, added up. Count the places of one size, see that the counts are square numbers, and the total is a sum of squares, which has a formula.

A square with the side s fits in $$19 - s$$ places from left to right and in as many from top to bottom: $$(19 - s)^2$$ places. For $$s = 1$$ that is $$18^2$$, for $$s = 18$$ it is $$1^2$$. So the total is

$$1^2 + 2^2 + \dots + 18^2 = \frac{18 \cdot 19 \cdot 37}{6} = 2109$$

**Check.** Try the method on a board of 2 by 2, where you can count: 4 small squares and 1 large one, 5 in all. The formula gives $$\frac{2 \cdot 3 \cdot 5}{6} = 5$$. And the size: the small squares alone are 324, so a total a few times larger is believable.

**Answer:** 2,109 squares.

</details>

**12.** Work out, and find the mistake in (c).

- (a) $$\displaystyle\sum_{k=3}^{10} (2k - 5)$$
- (b) $$\displaystyle\sum_{i=1}^{4} \sum_{j=1}^{i} j$$
- (c) Somebody writes: $$\displaystyle\sum_{k=1}^{4} k^2 = \left(\sum_{k=1}^{4} k\right)^2 = 10^2 = 100$$.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Sums written with the sign. Read each one out as a loop before you calculate: where the index starts, where it stops, what is added. In (b) the inner limit depends on the outer index. In (c) a rule is used that does not exist.

(a) The index runs from 3 to 10: that is 8 terms. Split the sum: $$2 \sum k - 5 \cdot 8$$. The sum of the whole numbers from 3 to 10 is $$55 - 3 = 52$$. So the result is $$104 - 40 = 64$$.

(b) The inner sum for $$i = 1, 2, 3, 4$$ is 1, 3, 6, 10. The total is 20.

(c) The sum of the squares is $$1 + 4 + 9 + 16 = 30$$, not 100. A sum of products is not the product of the sums. The square of $$1 + 2 + 3 + 4$$ holds every product $$j \cdot k$$, also those of two different numbers, and the sum of the squares holds only the four with $$j = k$$.

**Check.** (a) As an arithmetic sequence: the first term is 1, the last is 15, and there are 8 terms: $$\frac{8 \cdot (1 + 15)}{2} = 64$$. (c) The formula of lesson 5.3 gives $$\frac{4 \cdot 5 \cdot 9}{6} = 30$$.

**Answer:** (a) 64. (b) 20. (c) The sum is 30. The square of a sum is not the sum of the squares.

</details>

## Problems 13 to 24

**13.** A season ticket costs 960 in the first year. The price rises by 3% every year.

- (a) What does the ticket cost in the tenth year?
- (b) What do ten years of tickets cost together?
- (c) Somebody works out the price in the tenth year as $$960 \cdot 1.03^{10} = 1290.16$$. What went wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Rises by 3% every year" is a constant factor, 1.03: a geometric sequence. Part (a) asks for a term and part (b) for a total, and the two need different formulas. Part (c) is the question "which n?".

(a) The first year has had no rise, the tenth year has had nine: $$960 \cdot 1.03^9 = 960 \cdot 1.30477 = 1252.58$$.

(b) The sum of the first ten terms:

$$\begin{aligned} 960 \cdot \frac{1.03^{10} - 1}{0.03} &= 960 \cdot \frac{0.343916}{0.03} \\[4pt] &= 960 \cdot 11.4639 \\[4pt] &= 11{,}005.32 \end{aligned}$$

(c) The exponent counts the rises, not the years. With the exponent 10 you get the price in the eleventh year.

**Check.** Without any rise, ten years would cost 9,600. With the tenth-year price in every year they would cost 12,526. The total must lie between the two, and it does. And the term from the total: the sum of eleven years minus the sum of ten years is the price in year 11, $$960 \cdot 1.03^{10}$$.

**Answer:** (a) 1,252.58. (b) 11,005.32. (c) Year 10 needs the exponent 9. The value 1,290.16 is the price in year 11.

</details>

**14.** How many are there?

- (a) Codes of 4 letters from the 26 letters of the alphabet that hold at least one of the vowels A, E, I, O, U. Letters may come more than once.
- (b) Different ways to write the six letters of the word PEPPER in a row.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** (a) "At least one" is the signal to count the opposite and subtract. Counting the cases with one, two, three and four vowels would be long. (b) Six things in a row, some of which look alike: count all orders and divide by the orders that cannot be told apart.

(a) All codes: $$26^4 = 456{,}976$$. Codes without any vowel use only the 21 other letters: $$21^4 = 194{,}481$$. With at least one vowel:

$$456{,}976 - 194{,}481 = 262{,}495$$

(b) Six letters have $$6! = 720$$ orders. The three P's can be swapped among themselves in $$3! = 6$$ ways and the two E's in 2 ways without any visible change: $$\frac{720}{6 \cdot 2} = 60$$.

**Check.** (a) More than half of all codes hold a vowel, $$\frac{262{,}495}{456{,}976} = 0.574$$. That is believable: a code without vowels must avoid them four times in a row, with the chance $$\left(\frac{21}{26}\right)^4 = 0.426$$. (b) A second way: choose the 3 places of the P's, $$\binom{6}{3} = 20$$, then the 2 places of the E's among the 3 that are left, 3 ways. The R takes the last place. $$20 \cdot 3 = 60$$.

**Answer:** (a) 262,495. (b) 60.

</details>

**15.** Name each set of points and give its equation.

- (a) The points that are as far from the point (0, 4) as from the x-axis.
- (b) The points whose distances to (−3, 0) and (3, 0) add up to 10.
- (c) The points whose distances to (−3, 0) and (3, 0) differ by 10.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Each set is given by a rule about distances, and the three rules are the definitions of the three conics: equal distance to a point and a line, a constant sum, a constant difference. In (c), compare the constant with the distance of the two points before you write anything.

(a) A parabola with the focus (0, 4) and the x-axis as directrix. The condition $$\sqrt{x^2 + (y - 4)^2} = y$$, squared, gives $$x^2 - 8y + 16 = 0$$:

$$x^2 = 8\,(y - 2)$$

The vertex is (0, 2), halfway between focus and directrix, and $$4p = 8$$ gives $$p = 2$$.

(b) An ellipse with the foci (−3, 0) and (3, 0). The sum is the long axis: $$2a = 10$$, so $$a = 5$$. With $$c = 3$$, $$b = \sqrt{25 - 9} = 4$$.

$$\frac{x^2}{25} + \frac{y^2}{16} = 1$$

(c) Nothing. The two points are 6 apart, and the distances from any point to them can differ by 6 at most. A difference of 10 is impossible.

**Check.** (a) The point (4, 4) obeys $$16 = 8 \cdot 2$$. It is 4 from the focus and 4 above the x-axis. (b) The point (0, 4) is 5 from each focus, and $$5 + 5 = 10$$. (c) Had you gone on, $$b^2 = c^2 - a^2 = 9 - 25$$ would have come out negative, which is the alarm.

**Answer:** (a) The parabola $$x^2 = 8\,(y - 2)$$. (b) The ellipse $$\frac{x^2}{25} + \frac{y^2}{16} = 1$$. (c) No points at all.

</details>

**16.** A credit card has a balance of 1,000. At the end of each month, 2% interest is added, and then the owner pays a fixed amount.

- (a) She pays 15 a month. After how many months is the debt gone?
- (b) She pays 25 a month. After how many months is the debt gone, and what has she paid in all?
- (c) Which payment keeps the balance exactly where it is?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Multiplied by a factor, then a fixed amount taken off, every month" is a recurrence, $$B_{n+1} = 1.02\,B_n - P$$. This time the factor is above 1, so the value that stays put does not attract, it repels. Everything depends on which side of it the balance starts.

(c) first, because it is the key. The balance stays put when the payment equals the interest: $$0.02 \cdot 1000 = 20$$.

(a) Never. With $$P = 15$$ the value that stays put is $$\frac{15}{0.02} = 750$$, and the balance starts above it. The gap, 250, is multiplied by 1.02 every month: $$B_n = 750 + 250 \cdot 1.02^n$$. The debt grows: 1,005, then 1,010.10, and 1,067.06 after a year.

(b) With $$P = 25$$ the value that stays put is 1,250, and the balance starts 250 below it. The gap grows downwards: $$B_n = 1250 - 250 \cdot 1.02^n$$. It reaches 0 when $$1.02^n = 5$$:

$$n = \frac{\ln 5}{\ln 1.02} = \frac{1.6094}{0.0198} = 81.3$$

After 81 payments a balance of 6.76 is left, which grows to 6.90 and is cleared in month 82. She has paid $$81 \cdot 25 + 6.90 = 2031.90$$, about twice the debt.

**Check.** (a) Month 1: $$1000 \cdot 1.02 - 15 = 1005$$. Month 2: $$1005 \cdot 1.02 - 15 = 1010.10$$. (b) Month 1: $$1020 - 25 = 995$$, and the formula gives $$1250 - 255 = 995$$.

**Answer:** (a) Never: the debt grows. (b) After 82 months, nearly seven years, and she has paid about 2,032. (c) 20 a month.

</details>

**17.** Find a formula for $$\displaystyle\sum_{k=2}^{n} \frac{1}{k^2 - 1}$$. What is the sum for $$n = 10$$, and which number does it come close to as n grows?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A sum of fractions with a bottom that factors, $$k^2 - 1 = (k - 1)(k + 1)$$. Split each term into two simple fractions and the sum collapses. The two factors are 2 apart, so two terms survive at each end.

$$\frac{1}{(k - 1)(k + 1)} = \frac{1}{2}\left(\frac{1}{k - 1} - \frac{1}{k + 1}\right)$$

Write the brackets out for $$k = 2, 3, 4, \dots$$: $$\left(1 - \frac{1}{3}\right)$$, $$\left(\frac{1}{2} - \frac{1}{4}\right)$$, $$\left(\frac{1}{3} - \frac{1}{5}\right)$$ and so on. Each subtracted fraction returns as an added one two brackets later. What is left is

$$\sum_{k=2}^{n} \frac{1}{k^2 - 1} = \frac{1}{2}\left(1 + \frac{1}{2} - \frac{1}{n} - \frac{1}{n + 1}\right)$$

For $$n = 10$$: $$\frac{1}{2}\left(\frac{3}{2} - \frac{1}{10} - \frac{1}{11}\right) = \frac{36}{55} = 0.6545$$. As n grows, the last two fractions die away and the sum comes close to $$\frac{3}{4}$$.

**Check.** For $$n = 2$$ the sum is its first term, $$\frac{1}{3}$$, and the formula gives $$\frac{1}{2}\left(\frac{3}{2} - \frac{1}{2} - \frac{1}{3}\right) = \frac{1}{3}$$. For $$n = 3$$: $$\frac{1}{3} + \frac{1}{8} = \frac{11}{24}$$, and the formula gives $$\frac{1}{2}\left(\frac{3}{2} - \frac{1}{3} - \frac{1}{4}\right) = \frac{11}{24}$$.

**Answer:** $$\frac{1}{2}\left(\frac{3}{2} - \frac{1}{n} - \frac{1}{n + 1}\right)$$. For $$n = 10$$ it is $$\frac{36}{55}$$, and it comes close to $$\frac{3}{4}$$.

</details>

**18.** Town B lies 12 km from town A, and town C lies 7 km from town B, both as the crow flies.

- (a) What can the distance from A to C be?
- (b) When is it largest, and when smallest?
- (c) Is C farther from A than B is?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Three points and two of the three distances. Nothing fixes the third one, but the triangle inequality bounds it from both sides. The question wants a range, not a number.

(a) From above: $$AC \le AB + BC = 19$$. From below: $$AC \ge AB - BC = 5$$. So no other distance can occur. And each distance between 5 km and 19 km does occur: C lies somewhere on the circle of 7 km around B, and when it walks round half of that circle, from the point nearest to A to the point farthest from A, its distance from A runs through all the values from 5 to 19.

(b) It is 19 km when B lies on the straight way from A to C. It is 5 km when C lies on the straight way from A to B.

(c) That cannot be decided. C is farther from A than B is when AC is more than 12 km, and the range from 5 to 19 allows both.

**Check.** Two cases for (c). C beyond B on the line through A and B: 19 km, farther than B. C between A and B on that line: 5 km, nearer than B.

**Answer:** (a) Between 5 km and 19 km. (b) Largest with B between A and C on one line, smallest with C between A and B. (c) It cannot be decided.

</details>

**19.** Prove that for every whole number $$n \ge 1$$

$$\begin{aligned} &1 \cdot 2 + 2 \cdot 3 + 3 \cdot 4 + \dots + n\,(n + 1) \\[4pt] &\quad = \frac{n\,(n + 1)(n + 2)}{3} \end{aligned}$$

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A formula claimed for every whole number, with a left side that grows by one term from n to $$n + 1$$. That is the shape that induction is made for: the step only has to add one term.

*Base case.* For $$n = 1$$ the left side is $$1 \cdot 2 = 2$$ and the right side is $$\frac{1 \cdot 2 \cdot 3}{3} = 2$$.

*Step.* Suppose the formula holds for some n. For $$n + 1$$ the left side has one more term, $$(n + 1)(n + 2)$$:

$$\begin{aligned} &\frac{n\,(n + 1)(n + 2)}{3} + (n + 1)(n + 2) \\[4pt] &\quad = (n + 1)(n + 2)\left(\frac{n}{3} + 1\right) \\[4pt] &\quad = \frac{(n + 1)(n + 2)(n + 3)}{3} \end{aligned}$$

That is the right side with $$n + 1$$ in place of n. So the formula holds for every $$n \ge 1$$. ∎

**Check.** A case that the proof did not use: for $$n = 3$$, $$2 + 6 + 12 = 20$$ and $$\frac{3 \cdot 4 \cdot 5}{3} = 20$$. And a second way without induction: each term is $$k^2 + k$$, so the sum is $$\frac{n\,(n + 1)(2n + 1)}{6} + \frac{n\,(n + 1)}{2} = \frac{n\,(n + 1)(2n + 4)}{6}$$, the same.

**Answer:** Proved by induction: the base case $$n = 1$$ gives 2 on both sides, and the step adds the term $$(n + 1)(n + 2)$$.

</details>

**20.** A program compares the entries of a list of n items. Its two loops are: for i from 1 to n, and inside that, for j from i to n, one comparison.

- (a) How many comparisons does it make for $$n = 1000$$?
- (b) How does the number grow when n is doubled?
- (c) A second program looks at every set of three different items once. How many sets is that for $$n = 1000$$, and what is the leading term?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A loop inside a loop is a double sum, and here the inner limit depends on the outer index. Write the sum down before you count. In (c), "every set of three" is a count in which order does not matter.

(a) For a given i the inner loop runs $$n - i + 1$$ times. For i from 1 to n these counts are $$n, n - 1, \dots, 1$$:

$$\begin{aligned} \sum_{i=1}^{n} (n - i + 1) &= \frac{n\,(n + 1)}{2} \\[4pt] &= \frac{1000 \cdot 1001}{2} \\[4pt] &= 500{,}500 \end{aligned}$$

(b) The leading term is $$\frac{n^2}{2}$$. Doubling n makes it about four times as large. For $$n = 2000$$ the count is 2,001,000, which is 3.998 times 500,500.

(c) $$\binom{1000}{3} = \frac{1000 \cdot 999 \cdot 998}{6} = 166{,}167{,}000$$. The leading term is $$\frac{n^3}{6}$$, here 166,666,667. It is 0.3% too large, and doubling n makes the count about eight times as large.

**Check.** A small case by hand, $$n = 3$$: the pairs (i, j) are (1, 1), (1, 2), (1, 3), (2, 2), (2, 3), (3, 3). Six, and $$\frac{3 \cdot 4}{2} = 6$$.

**Answer:** (a) 500,500. (b) About four times. (c) 166,167,000, with the leading term $$\frac{n^3}{6}$$.

</details>

**21.** Take $$p(x) = x^3 + k\,x^2 - 4x + 4$$.

- (a) For which k is $$x - 2$$ a factor of p?
- (b) With that k, write p as a product of factors of the first degree.
- (c) Without dividing: what is the remainder of $$x^{50} - 3x + 1$$ on division by $$x - 1$$, and on division by $$x + 1$$?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Is a factor" and "remainder" for a divisor $$x - c$$: the remainder is the value at c, and the factor is there exactly when that value is 0. No long division is needed.

(a) $$p(2) = 8 + 4k - 8 + 4 = 4k + 4$$. It is 0 for $$k = -1$$.

(b) Group the terms in pairs:

$$\begin{aligned} p(x) &= x^3 - x^2 - 4x + 4 = x^2\,(x - 1) - 4\,(x - 1) \\[4pt] &= (x - 1)(x^2 - 4) = (x - 1)(x - 2)(x + 2) \end{aligned}$$

(c) On division by $$x - 1$$ the remainder is the value at 1: $$1 - 3 + 1 = -1$$. On division by $$x + 1$$ it is the value at −1: $$1 + 3 + 1 = 5$$.

**Check.** (b) The zeros 1, 2 and −2 must add up to minus the coefficient of $$x^2$$: $$1 + 2 - 2 = 1 = -(-1)$$. Their product must be minus the constant: $$1 \cdot 2 \cdot (-2) = -4$$.

**Answer:** (a) $$k = -1$$. (b) $$(x - 1)(x - 2)(x + 2)$$. (c) −1 and 5.

</details>

**22.** Without a calculator: is $$1.01^{100}$$ larger than 2? Is it larger than 3?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A power of 1 plus something small: the binomial theorem. The question is not "what is it" but "on which side of 2 and of 3 does it lie": two bounds. A few terms give a bound from below. For a bound from above, every term needs a ceiling.

**Larger than 2.** All terms of the expansion are positive, so the first three are a bound from below:

$$\begin{aligned} 1.01^{100} &> 1 + 100 \cdot 0.01 + \binom{100}{2} \cdot 0.01^2 \\[4pt] &= 1 + 1 + 0.495 \\[4pt] &= 2.495 \end{aligned}$$

Yes.

**Larger than 3.** The term number k is $$\binom{100}{k} \cdot \frac{1}{100^k}$$. The top of the binomial coefficient is a product of k numbers that are each at most 100, so the term is at most $$\frac{1}{k!}$$. And $$k!$$ is a product of $$k - 1$$ factors that are each at least 2, so $$\frac{1}{k!} \le \frac{1}{2^{k-1}}$$. Then

$$\begin{aligned} 1.01^{100} &\le 1 + \left(1 + \frac{1}{2} + \frac{1}{4} + \dots + \frac{1}{2^{99}}\right) \\[4pt] &< 1 + 2 \\[4pt] &= 3 \end{aligned}$$

because the endless geometric series $$1 + \frac{1}{2} + \frac{1}{4} + \dots$$ has the sum 2, and the bracket is only a part of it. No.

**Check.** The true value is 2.7048. It is close to the number e of lesson 4.2, as it should be: $$1.01^{100}$$ is $$\left(1 + \frac{1}{n}\right)^n$$ with $$n = 100$$.

**Answer:** It is larger than 2 and smaller than 3.

</details>

**23.** A sequence starts with $$a_0 = 2$$ and $$a_1 = 1$$, and from then on $$a_n = a_{n-1} + 6\,a_{n-2}$$.

- (a) Find $$a_2$$ to $$a_5$$.
- (b) Find a formula for $$a_n$$.
- (c) Roughly, by which factor does the sequence grow from one term to the next, far out?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A rule that looks two steps back, with constant numbers in front. Such rules are solved by trying $$x^n$$, which turns the rule into a quadratic equation.

(a) $$a_2 = 1 + 12 = 13$$, $$a_3 = 13 + 6 = 19$$, $$a_4 = 19 + 78 = 97$$, $$a_5 = 97 + 114 = 211$$.

(b) Try $$a_n = x^n$$: $$x^2 = x + 6$$, so $$x = 3$$ or $$x = -2$$. Every mix $$A \cdot 3^n + B \cdot (-2)^n$$ obeys the rule. The two starting values fix the mix: $$A + B = 2$$ and $$3A - 2B = 1$$, so $$A = 1$$ and $$B = 1$$.

$$a_n = 3^n + (-2)^n$$

(c) Far out, $$3^n$$ outweighs $$(-2)^n$$, so each term is about 3 times the one before. The other part changes its sign at every step, which is why the early terms jump about: the ratios of neighbours are 0.5, 13, 1.46, 5.1, 2.18.

**Check.** The formula for $$n = 5$$: $$243 - 32 = 211$$, as in (a). And for $$n = 4$$: $$81 + 16 = 97$$.

**Answer:** (a) 13, 19, 97, 211. (b) $$a_n = 3^n + (-2)^n$$. (c) By about 3.

</details>

**24.** Find the mistake. A committee of 4 is to be chosen from 6 women and 5 men, and it must have at least one woman. Somebody counts:

> "First choose the woman who makes sure of the condition: 6 ways. Then choose any 3 of the 10 people who are left: 120 ways. Together $$6 \cdot 120 = 720$$ committees."

Then answer a second question. How many committees have at least one woman and at least one man?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "At least one" again, so the safe way is to count the opposite. And a quick test of size shows that 720 cannot be right: there are only $$\binom{11}{4} = 330$$ committees of 4 from 11 people, with or without women.

**The right count.** All committees minus those with men only:

$$\binom{11}{4} - \binom{5}{4} = 330 - 5 = 325$$

**The mistake.** The method counts ordered pairs, a "first woman" and three others, and not committees. A committee with two women is counted twice, once with each of them as the "first woman". One with three women is counted three times, one with four women four times.

**At least one of each.** Now there are two ways to fail: men only, $$\binom{5}{4} = 5$$ committees, and women only, $$\binom{6}{4} = 15$$ committees. No committee fails in both ways, so nothing is taken away twice: $$330 - 5 - 15 = 310$$. The faulty plan would be even worse here. "One woman, one man, then any 2 of the other 9" gives $$6 \cdot 5 \cdot 36 = 1080$$.

**Check.** Count by the number of women. One woman: $$6 \cdot \binom{5}{3} = 60$$. Two: $$\binom{6}{2} \cdot \binom{5}{2} = 150$$. Three: $$\binom{6}{3} \cdot 5 = 100$$. Four: $$\binom{6}{4} = 15$$. Together 325. Without the last case, which has no man, it is 310. And the faulty count is explained to the last committee: $$60 \cdot 1 + 150 \cdot 2 + 100 \cdot 3 + 15 \cdot 4 = 720$$.

**Answer:** 325 committees. The method counts a committee once for each woman in it. With at least one woman and at least one man there are 310.

</details>

## After the twenty-four

Mark each problem: the answer agrees, and you could defend every step. Then sort your misses.

- **You took the wrong way of counting.** Order or no order, again or not again, at least one (problems 1, 14 and 24). Read the "Recognise it" lines of the misses again, and do those problems afresh in a week. Steps 2 to 8 of [lesson 5.7](/math/advanced-algebra/counting/) are the place to read again: Step 2 for "at least one", Steps 3 to 7 for order and repeats, Step 8 for a yes or no for every thing.
- **You gave a term for a total, or took the wrong n.** Problems 5, 13 and 20. Step 8 of [lesson 5.2](/math/advanced-algebra/arithmetic-and-geometric-sequences/) is the place to read again.
- **You did not ask whether a rule settles or runs away.** Problems 2, 8 and 16 look alike and end differently, because a factor is below 1 in two of them and above 1 in the third.
- **You stopped at the family, the formula or the proof and did not take the last look.** A constant that turns an ellipse into nothing (problem 3), a base case that does not reach the claim (problem 6), a difference that cannot be (problem 15), a count larger than everything there is to count (problem 24).
- **You answered with a number where the honest answer is a range or "it cannot be decided".** Problems 9, 18 and 22.

<details class="check" markdown="1">
<summary>Which lessons each problem draws on</summary>

| Problems | Lesson |
| --- | --- |
| 12, 20 | [Sum and Product Notation](/math/advanced-algebra/sum-and-product-notation/) |
| 5, 13 | [Arithmetic and Geometric Sequences](/math/advanced-algebra/arithmetic-and-geometric-sequences/) |
| 11, 17, 19, 20 | [Sums Worth Knowing](/math/advanced-algebra/sums-worth-knowing/) |
| 8, 22 | [Infinite Geometric Series](/math/advanced-algebra/infinite-geometric-series/) |
| 6, 19 | [Induction](/math/advanced-algebra/induction/) |
| 2, 16, 23 | [Recurrences](/math/advanced-algebra/recurrences/) |
| 1, 14, 20, 24 | [Counting](/math/advanced-algebra/counting/) |
| 4, 22 | [The Binomial Theorem](/math/advanced-algebra/binomial-theorem/) |
| 7, 21 | [Polynomials in Depth](/math/advanced-algebra/polynomials-in-depth/) |
| 9, 18, 22 | [Inequalities as Tools](/math/advanced-algebra/inequalities-as-tools/) |
| 10, 17 | [Partial Fractions](/math/advanced-algebra/partial-fractions/) |
| 3, 15 | [Conic Sections](/math/advanced-algebra/conic-sections/) |

Several problems appear more than once, because they need two or three lessons at once.

</details>

With 19 or more right you are ready for the [paper lab](/math/advanced-algebra/paper-lab/) of this stage.
