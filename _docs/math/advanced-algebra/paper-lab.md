---
title: "Paper Lab 5: A Code and a Rule. Hamming 1950 and May 1976"
description: "Richard Hamming counted how many check digits it takes to point at one wrong digit, and built the code that needs no more. Robert May took the simplest rule with a square in it and listed what it can do. You rebuild Hamming's tables and bounds, watch his code turn a double error into a wrong symbol, derive May's thresholds 3 and 1 + √6 by dividing a polynomial, and rebuild his table of cycles by counting."
kind: practice
level: Intermediate
time: 6 h
math: true
prereqs:
  - /math/advanced-algebra/mixed-practice/
next:
  - /math/trigonometry/
---

The first paper lab rebuilt numbers, the second an argument, the third a fit, and the fourth read plots. This one rebuilds tables. Each of the two papers settles its question by counting. Richard Hamming counts how many different things a row of check digits can say, and from that count he gets the shortest code that can repair one wrong digit. Robert May counts the values that a simple rule can return to after k steps, and from that count he gets a table of all its cycles.

Every tool is from this stage: the counting of [lesson 5.7](/math/advanced-algebra/counting/), the triangle inequality of [lesson 5.10](/math/advanced-algebra/inequalities-as-tools/), the fixed point and the gap of [lesson 5.6](/math/advanced-algebra/recurrences/), the division by a known factor of [lesson 5.9](/math/advanced-algebra/polynomials-in-depth/), and the geometric series of [lesson 5.4](/math/advanced-algebra/infinite-geometric-series/).

The lab is long, because it holds two papers. Hamming's is Parts 1 to 6 and makes a good first sitting. May's is Parts 7 to 12.

## The papers

- Richard W. Hamming, "Error Detecting and Error Correcting Codes", The Bell System Technical Journal, volume 29, number 2, April 1950, pages 147 to 160.
- Robert M. May, "Simple mathematical models with very complicated dynamics", Nature, volume 261, 10 June 1976, pages 459 to 467.

Hamming's paper has fourteen small pages and five tables. May's is a review article of nine pages with six figures and four tables. A sentence in quotation marks, or a quoted block, is the author's own. Everything else is this page's wording, and the figures on this page are drawn for this page from the papers' formulas.

A few terms need a translation.

- A **binary digit** is a 0 or a 1. Hamming's **code symbol** is a row of n binary digits that is sent or stored as one unit. Today it is called a code word. A **position** is a place in the row, counted from the left, starting at 1.
- A whole number **in binary** is written with powers of 2 in place of powers of 10. So 5 = 4 + 1 is written 101, and 6 = 4 + 2 is written 110. The digit on the far right counts ones, the next counts twos, the next fours.
- A **parity check** over some positions asks whether the number of 1's in those positions is even.
- May's **first-order difference equation** is the recurrence of lesson 5.6: a rule that gives the next value from this one. His **45° line** is the diagonal of the staircase picture in that lesson.
- A **cycle of period k** is a set of k values that the rule visits in turn, for ever. A fixed point is a cycle of period 1.

## The question

Both papers ask what a very simple thing can do, and both answer with a count.

Hamming's simple thing is a row of 0's and 1's with a few extra digits. How many extra digits does it take to find a wrong digit and put it right? What happens when two are wrong? Is there a code that does better?

May's simple thing is the rule "multiply by a, and by what is left to 1". For which a does the population it describes settle? What does it do when it does not settle? How many different rhythms can it fall into?

The lab asks of every table: where does each entry come from, and can you get it yourself?

## Part 1: One check digit

Hamming worked at Bell Telephone Laboratories, among computers built from relays. His paper opens with the difference between a telephone exchange and a computer:

> In a digital computer, on the other hand, a single failure usually means the complete failure, in the sense that if it is detected no more computing can be done until the failure is located and corrected, while if it escapes detection then it invalidates all subsequent operations of the machine.

The machines of the time could detect a failure and stop. Hamming wanted the next step. He fixes his terms first:

> Systematic codes may be defined as codes in which each code symbol has exactly n binary digits, where m digits are associated with the information while the other k = n − m digits are used for error detection and correction. This produces a redundancy R defined as the ratio of the number of binary digits used to the minimum number necessary to convey the same information, that is, R = n/m.

The simplest such code has one extra digit:

> In the first n − 1 positions we put n − 1 digits of information. In the n-th position we place either 0 or 1, so that the entire n positions have an even number of 1's.

**1.** Take n = 8, so seven digits of information and one check digit.

- (a) Add the check digit to `1011001` and to `0100110`.
- (b) Three symbols arrive: `11010110`, `10011001` and `01100101`. Which of them are certainly wrong? What do you know about the others?
- (c) How many of the 256 rows of eight digits are code symbols?
- (d) Work out the redundancy R for n = 8, n = 32 and n = 1000, and write R as 1 plus something.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) `1011001` has four 1's, an even number, so the check digit is 0: `10110010`. `0100110` has three, so the check digit is 1: `01001101`.

(b) `11010110` has five 1's. That is odd, so it is certainly wrong. The other two have four 1's each and pass. Passing does not mean right. One flipped digit always turns an even count into an odd one, so one error is always caught. Two flipped digits turn it back to even. A symbol that passes has no error, or two, or four, or six, or eight.

(c) The seven information digits can be chosen freely, in $$2^7 = 128$$ ways, and the eighth is then fixed. So 128 of the 256 rows are code symbols: half of them.

(d) With one check digit, $$m = n - 1$$:

$$R = \frac{n}{n - 1} = 1 + \frac{1}{n - 1}$$

That gives $$\frac{8}{7} = 1.143$$, $$\frac{32}{31} = 1.032$$ and $$\frac{1000}{999} = 1.001$$. The longer the symbol, the cheaper the check.

**Answer:** (a) `10110010` and `01001101`. (b) Only `11010110` is certainly wrong. (c) 128. (d) 1.143, 1.032 and 1.001.

</details>

The last line of that solution invites a long symbol. Hamming warns against it at once:

> It might appear that to gain a low redundancy we should let n become very large. However, by increasing n, the probability of at least one error in a symbol increases; and the risk of a double error, which would pass undetected, also increases. For example, if p ≪ 1 is the probability of any error, then for n so large as 1/p, the probability of a correct symbol is approximately 1/e = 0.3679 ..., while a double error has probability 1/2e = 0.1839 ....

Two numbers without a derivation. You have the tools for both. The number e and the limit behind it are from [lesson 4.2](/math/exponentials-and-logarithms/the-number-e/), and the count of the places where two errors can sit is a binomial coefficient.

**2.** Suppose each digit arrives wrong with the chance p = 0.01, whatever happens to the other digits, and a symbol has n = 100 digits. That is Hamming's case "n so large as 1/p".

- (a) What is the chance that all 100 digits arrive right?
- (b) What is the chance that exactly one digit is wrong? That exactly two are wrong?
- (c) Compare with Hamming's 0.3679 and 0.1839, and show where the two numbers come from when n grows.
- (d) Of 1,000 symbols sent, about how many arrive wrong? About how many of those pass the parity check?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Each digit arrives right with the chance 0.99, and all 100 must: $$0.99^{100} = 0.3660$$.

(b) One wrong digit: it can sit in any of 100 positions, and for each position the chance is $$0.01 \cdot 0.99^{99}$$. Together $$100 \cdot 0.01 \cdot 0.99^{99} = 0.99^{99} = 0.3697$$.

Two wrong digits: the two positions can be chosen in $$\binom{100}{2} = 4950$$ ways, and for each choice the chance is $$0.01^2 \cdot 0.99^{98}$$:

$$4950 \cdot 0.0001 \cdot 0.99^{98} = 0.495 \cdot 0.3735 = 0.1849$$

(c) The values 0.3660 and 0.1849 are close to Hamming's 0.3679 and 0.1839. His numbers are the limits. With $$p = \frac{1}{n}$$ the chance of no error is $$\left(1 - \frac{1}{n}\right)^n$$, and lesson 4.2 showed that it tends to $$\frac{1}{e} = 0.3679$$. The chance of exactly two errors is

$$\begin{aligned} &\binom{n}{2} \cdot \frac{1}{n^2} \cdot \left(1 - \frac{1}{n}\right)^{n-2} \\[4pt] &\quad = \frac{1}{2} \cdot \frac{n - 1}{n} \cdot \left(1 - \frac{1}{n}\right)^{n-2} \\[4pt] &\quad = \frac{1}{2}\left(1 - \frac{1}{n}\right)^{n-1} \end{aligned}$$

and that tends to $$\frac{1}{2e} = 0.1839$$. The same calculation for one error gives $$\left(1 - \frac{1}{n}\right)^{n-1}$$, which also tends to $$\frac{1}{e}$$.

(d) About 366 arrive right, so about 634 arrive wrong. About 370 of them have one error and are caught. About 185 have two errors and pass. Four errors pass as well, with the chance $$\binom{100}{4} \cdot 0.01^4 \cdot 0.99^{96} = 0.0149$$, so about 15 more. Roughly 200 of the 634 wrong symbols pass the check: almost a third.

**Check.** The chances of 0, 1 and 2 errors add up to $$0.3660 + 0.3697 + 0.1849 = 0.9206$$. The rest, 0.0794, is the chance of three or more errors, and it must be positive and small. It is.

**Answer:** (a) 0.3660. (b) 0.3697 and 0.1849. (c) The limits are 1/e and 1/(2e). (d) About 634 wrong, of which about 200 pass.

</details>

So one check digit on a long symbol is cheap and weak. The price of a low redundancy is a symbol so long that double errors are common.

## Part 2: How many checks it takes to point

A parity check that fails says "something is wrong". Hamming wants to know where, because a binary digit whose position is known to be wrong is repaired by flipping it. He uses k parity checks, each over some of the positions, and reads their results as one binary number, the **checking number**: a 0 for each check that holds and a 1 for each check that fails.

> We shall require that this checking number give the position of any single error, with the zero value meaning no error in the symbol. Thus the check number must describe m + k + 1 different things, so that
>
> $$2^k \ge m + k + 1$$
>
> is a condition on k.

From this one inequality he gets his Table I, which lists for each length n the largest number m of information digits.

**3.** Rebuild Table I.

- (a) Where do the $$2^k$$ and the $$m + k + 1$$ come from?
- (b) Show that the condition is the same as $$2^m \le \dfrac{2^n}{n + 1}$$, which is the form the paper uses for the table.
- (c) Fill in m and k for n = 1 to 16.
- (d) Work out the redundancy $$R = \frac{n}{m}$$ for n = 7, 15, 31, 63 and 127.
- (e) A computer stores 64 digits of information in each unit of memory. How many check digits does it take to correct one wrong digit?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Each of the k checks holds or fails. By Step 8 of lesson 5.7, k yes-or-no answers make $$2^k$$ different checking numbers. And there are $$m + k + 1$$ things to tell apart: the wrong digit can be any of the m information digits or any of the k check digits, which can fail like any other digit, and one more message is needed for "nothing is wrong". Different things need different checking numbers.

(b) With $$n = m + k$$ the condition reads $$2^k \ge n + 1$$. Multiply both sides by $$2^m$$, which is positive: $$2^m \cdot 2^k = 2^n \ge 2^m\,(n + 1)$$. Divide by $$n + 1$$.

(c) For each n, k is the smallest number with $$2^k \ge n + 1$$, and $$m = n - k$$.

| n | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| m | 0 | 0 | 1 | 1 | 2 | 3 | 4 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 11 |
| k | 1 | 2 | 2 | 3 | 3 | 3 | 3 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 4 | 5 |

Every entry agrees with the paper's Table I. Look at n = 7 and n = 8, and at n = 15 and n = 16. There the symbol grows by a digit and carries no more information, because the new digit is needed as a check.

(d) The lengths 7, 15, 31, 63 and 127 are each one less than a power of 2, so $$2^k = n + 1$$ exactly, with k = 3, 4, 5, 6 and 7.

| n | 7 | 15 | 31 | 63 | 127 |
| --- | --- | --- | --- | --- | --- |
| m | 4 | 11 | 26 | 57 | 120 |
| R | 1.75 | 1.364 | 1.192 | 1.105 | 1.058 |

The redundancy falls towards 1, because k grows only like the logarithm of n.

(e) With m = 64, six checks are not enough: $$2^6 = 64$$ is less than $$64 + 6 + 1 = 71$$. Seven are: $$2^7 = 128 \ge 64 + 7 + 1 = 72$$. So 7 check digits, and a symbol of 71 digits.

**Answer:** (c) The table above, equal to the paper's. (d) 1.75, 1.364, 1.192, 1.105 and 1.058. (e) 7 check digits.

</details>

## Part 3: Which digits each check covers

The inequality says how many checks are needed. It does not say which positions each check should cover. Hamming gets that from the requirement itself. The checking number is to be the position of the error, written in binary. So an error in position 5, which is 101 in binary, must make the first and the third check fail and leave the second alone. In his words, "any position which has a 1 on the right of its binary representation must cause the first check to fail".

That fixes everything. The first check covers the positions whose binary form ends in 1: 1, 3, 5, 7 and so on. The second covers the positions with a 1 as second digit from the right: 2, 3, 6, 7 and so on. The third covers 4, 5, 6, 7 and so on. This is his Table II.

{% include figure.html name="lab5-checks" caption="The three checks of the code with seven positions. A check covers the positions whose number, written in binary, has a 1 in the place of that check. Positions 1, 2 and 4 each lie in one check only." %}

One choice is left: which positions hold the information, and which hold the check digits.

> The choice of the positions 1, 2, 4, 8, ... for check positions, as given in the following table, has the advantage of making the setting of the check positions independent of each other.

For seven positions that leaves 3, 5, 6 and 7 for the information. Hamming writes the numbers 0 to 15 into these four positions in binary, sets the three check digits, and prints the sixteen symbols as his Table III.

| Value | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 1 | 1 | 0 | 1 | 0 | 0 | 1 |
| 2 | 0 | 1 | 0 | 1 | 0 | 1 | 0 |
| 3 | 1 | 0 | 0 | 0 | 0 | 1 | 1 |
| 4 | 1 | 0 | 0 | 1 | 1 | 0 | 0 |
| 5 | 0 | 1 | 0 | 0 | 1 | 0 | 1 |
| 6 | 1 | 1 | 0 | 0 | 1 | 1 | 0 |
| 7 | 0 | 0 | 0 | 1 | 1 | 1 | 1 |
| 8 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |
| 9 | 0 | 0 | 1 | 1 | 0 | 0 | 1 |
| 10 | 1 | 0 | 1 | 1 | 0 | 1 | 0 |
| 11 | 0 | 1 | 1 | 0 | 0 | 1 | 1 |
| 12 | 0 | 1 | 1 | 1 | 1 | 0 | 0 |
| 13 | 1 | 0 | 1 | 0 | 1 | 0 | 1 |
| 14 | 0 | 0 | 1 | 0 | 1 | 1 | 0 |
| 15 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |

**4.** Rebuild three rows of Table III, and the reason for the check positions.

- (a) Build the symbols for the values 5, 9 and 12 yourself. Write the value in binary into positions 3, 5, 6 and 7, then set positions 1, 2 and 4 so that each check has an even number of 1's.
- (b) Why are 1, 2 and 4 the convenient check positions? What would go wrong with 3, 5 and 6?
- (c) With k checks, how many positions lie in exactly one check, in exactly two, and so on? Add them up for k = 3 and for k = 4, and compare with Table I.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Call the digit in position j simply $$d_j$$. The three checks say that $$d_1 + d_3 + d_5 + d_7$$, $$d_2 + d_3 + d_6 + d_7$$ and $$d_4 + d_5 + d_6 + d_7$$ are even.

- 5 is 0101, so $$d_3, d_5, d_6, d_7 = 0, 1, 0, 1$$. First check: $$d_3 + d_5 + d_7 = 2$$, even, so $$d_1 = 0$$. Second: $$d_3 + d_6 + d_7 = 1$$, so $$d_2 = 1$$. Third: $$d_5 + d_6 + d_7 = 2$$, so $$d_4 = 0$$. The symbol is `0100101`.
- 9 is 1001, so $$d_3, d_5, d_6, d_7 = 1, 0, 0, 1$$. The sums are 2, 2 and 1, so $$d_1 = 0$$, $$d_2 = 0$$, $$d_4 = 1$$. The symbol is `0011001`.
- 12 is 1100, so $$d_3, d_5, d_6, d_7 = 1, 1, 0, 0$$. The sums are 2, 1 and 1, so $$d_1 = 0$$, $$d_2 = 1$$, $$d_4 = 1$$. The symbol is `0111100`.

All three agree with the rows of Table III.

(b) Position 1 is 001 in binary, position 2 is 010 and position 4 is 100. Each has a single 1, so each lies in one check only, and each check holds exactly one of them. So every check has its own digit to set, and no setting disturbs another check. The positions 3, 5 and 6 each lie in two checks. Setting one of them to satisfy one check would change another check, so the three conditions would have to be solved together. And for half of the values they have no solution. Put 1, 0, 0, 0 into the positions 1, 2, 4 and 7. Then the first check wants different digits in 3 and 5, the second equal digits in 3 and 6, and the third equal digits in 5 and 6. No choice does all three.

(c) A position is named by k binary digits, not all 0, and it lies in the checks where its digits are 1. The positions that lie in exactly j checks are those with exactly j digits equal to 1, and there are $$\binom{k}{j}$$ of them. For k = 3: $$3 + 3 + 1 = 7$$ positions, of which the 3 with a single 1 are check positions and 4 are left for information. For k = 4: $$4 + 6 + 4 + 1 = 15$$ positions, 4 for checks and 11 for information. These are the rows n = 7 and n = 15 of Table I. The sum is $$2^k - 1$$ each time, because it is all rows of k digits but the row of 0's.

**Answer:** (a) `0100101`, `0011001` and `0111100`, as in the paper. (c) 7 = 3 + 4 and 15 = 4 + 11.

</details>

Now the other direction. Hamming shows it on one example. He takes the symbol for 12, `0111100`, and changes the fifth digit, which gives `0111000`. The first check, over positions 1, 3, 5 and 7, finds one 1, an odd number, and fails. The second, over 2, 3, 6 and 7, finds two and holds. The third, over 4, 5, 6 and 7, finds one and fails. Written from right to left as he prescribes, the results are 1, 0, 1:

> This sequence of 0's and 1's regarded as a binary number is the number 5; hence the error is in the fifth position.

**5.** Four symbols arrive. At most one digit of each is wrong. For each one, find the checking number, repair the symbol and read the value that was sent.

- (a) `0011011`
- (b) `0000101`
- (c) `0010110`
- (d) `1000010`
- (e) Why does the checking number come out as the position of the error, whatever was sent?

<details class="check" markdown="1">
<summary>Solution</summary>

For each symbol, count the 1's in positions 1, 3, 5, 7, then in 2, 3, 6, 7, then in 4, 5, 6, 7. An odd count is a failed check and gives a 1. The first check gives the right-hand digit of the checking number.

| Symbol | Counts | Checking number | Wrong position | Repaired | Value |
| --- | --- | --- | --- | --- | --- |
| `0011011` | 2, 3, 3 | 110 | 6 | `0011001` | 9 |
| `0000101` | 2, 1, 2 | 010 | 2 | `0100101` | 5 |
| `0010110` | 2, 2, 2 | 000 | none | `0010110` | 14 |
| `1000010` | 1, 1, 1 | 111 | 7 | `1000011` | 3 |

In (b) the wrong digit is a check digit. The information digits in positions 3, 5, 6 and 7 were right all along, and the code has repaired a digit that nobody will read. It has to: it cannot know beforehand where the error is.

(e) Before the error, every check holds. Flipping the digit in position j changes the count of 1's by one in every check that covers j and in no other check. So exactly the checks that cover j fail. By the way the checks were chosen, those are the checks at the places where the binary form of j has a 1. So the failed checks spell j in binary. Nothing in this argument uses the values of the digits.

**Answer:** (a) Position 6, value 9. (b) Position 2, value 5. (c) No error, value 14. (d) Position 7, value 3.

</details>

## Part 4: Nothing left over

After Table III the paper has two short sentences:

> Thus a seven-position single error correcting code admits of 16 code symbols. There are, of course, 2⁷ − 16 = 112 meaningless symbols.

The 112 are not waste. Each of them is needed.

{% include figure.html name="lab5-spheres" caption="All 128 rows of seven digits, sorted. Each column holds one code symbol, at the top, and under it the seven rows that differ from it in one position." %}

**6.** Count the rows of seven digits.

- (a) Why are there 16 code symbols, and 112 other rows?
- (b) How many rows differ from a given code symbol in exactly one position? How many such rows are there for all 16 code symbols together, if no row is counted twice?
- (c) Could a row be one flip away from two different code symbols? Use problem 5.
- (d) What do (b) and (c) say about the 112 "meaningless" rows?
- (e) The count of (d) leaves nothing over. For which other lengths n can that happen?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Four information digits can be chosen in $$2^4 = 16$$ ways, and the check digits follow. All rows of seven digits number $$2^7 = 128$$, and $$128 - 16 = 112$$.

(b) Seven, one for each position that can be flipped. For 16 code symbols that makes $$16 \cdot 7 = 112$$.

(c) No. Suppose a row were one flip away from two code symbols. The receiver's rule in problem 5 gives one answer for one row: it computes one checking number and flips one position. If the row came from the first symbol with one error, the rule must return the first symbol, and if it came from the second, the second. It cannot return both. So the seven neighbours of one code symbol and the seven neighbours of another never overlap. And no neighbour is itself a code symbol, because its checking number is not 0.

(d) The $$16 \cdot 7 = 112$$ neighbours are all different and none is a code symbol, and there are exactly 112 rows that are not code symbols. So every one of the 112 is a code symbol with a single error, and it belongs to exactly one code symbol. In numbers: $$16 \cdot (1 + 7) = 128$$. The code symbols and their neighbours fill all rows of seven digits and no row is left over.

(e) Each code symbol claims itself and its n neighbours, $$n + 1$$ rows. There are $$2^m$$ code symbols and $$2^n$$ rows, so nothing is left over when $$2^m\,(n + 1) = 2^n$$, which means $$n + 1 = 2^k$$. That happens for n = 3, 7, 15, 31 and so on. For every other length the inequality of problem 3 is strict, and some rows are more than one flip away from every code symbol.

**Answer:** (b) 7 each, 112 in all. (d) Every row is a code symbol or exactly one flip from exactly one code symbol: 16 · 8 = 128. (e) For n one less than a power of 2.

</details>

A code that fills the space in this way has a price, and the paper does not show it in an example. The next problem does.

**7.** Off the happy path. The symbol for 12, `0111100`, is sent, and on the way two digits are flipped: the third and the fifth.

- (a) Which row arrives? Apply the three checks as the receiver would.
- (b) What does the receiver deliver? In how many positions does the "repaired" symbol differ from the one that was sent?
- (c) Do the same for the symbol for 9, `0011001`, with the first and second digit flipped.
- (d) Find the rule: which position does the receiver flip when positions i and j are wrong?
- (e) Can the receiver notice that two digits were wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) `0101000` arrives. Positions 1, 3, 5, 7 hold no 1: the first check holds. Positions 2, 3, 6, 7 hold one: the second fails. Positions 4, 5, 6, 7 hold one: the third fails. The checking number is 110, which is 6.

(b) The receiver flips position 6 and gets `0101010`. That is a row of Table III, the symbol for the value 2. So the receiver delivers 2 where 12 was sent, and nothing warns it. The delivered symbol differs from the sent one in three positions: 3 and 5 from the noise, and 6 from the "repair".

(c) `1111001` arrives. The counts are 3, 3 and 2, so the checking number is 011, which is 3. The receiver flips position 3 and gets `1101001`, the symbol for 1. Here both errors were in check positions. The information arrived intact, and the repair destroyed it.

(d) An error in position i makes the checks at the 1's of i fail. A second error in position j changes the same kind of checks for j. A check that both errors touch is changed twice and holds again. So the checking number has a 1 where exactly one of i and j has a 1. For 3 and 5, that is 011 and 101, giving 110 = 6. For 1 and 2, that is 001 and 010, giving 011 = 3.

This number is never 0, because i and j differ somewhere. It is never i or j either, because that would need the other one to be 0. So the receiver always flips a third position.

(e) No. Problem 6 showed that every row is a code symbol or one flip from a code symbol. A row with two errors is therefore also a row with one error of some other symbol, and it looks exactly like that. The code has no rows left over with which it could say "I do not know".

**The wrong turn.** "Single error correcting" is read as "corrects errors". It promises one thing: if at most one digit is wrong, the symbol is repaired. With two wrong digits it does harm, because it adds a third and reports success.

*How to notice:* you cannot notice it inside this code. You can only know how often two errors happen, as in problem 2, and decide whether the code is good enough. Or you add one more digit, which is the next part.

**Answer:** (b) The value 2 is delivered where 12 was sent, three positions wrong. (c) 1 is delivered where 9 was sent. (d) The position whose binary form has a 1 exactly where those of i and j differ. (e) No.

</details>

## Part 5: One more digit

Hamming's repair is the check digit of Part 1, put on top of the code of Part 3:

> To this code we add one more position for checking all the previous positions, using an even parity check.

He then goes through the cases.

> 1. No errors. All parity checks, including the last, are satisfied.
> 2. Single error. The last parity check fails in all such situations whether the error be in the information, the original check positions, or the last check position. The original checking number gives the position of the error, where now the zero value means the last check position.
> 3. Two errors. In all such situations the last parity check is satisfied, and the checking number indicates some kind of error.

For the code with seven positions the new digit is an eighth column of Table III. The paper prints it as Table IV: a column of sixteen digits and nothing else.

**8.** Rebuild Table IV and use it.

- (a) Work out the eighth digit for each of the sixteen symbols of Table III.
- (b) Five rows of eight digits arrive. Decide for each one: no error, one error and where, or two errors. `10110100`, `00111110`, `01010000`, `10011000`, `00101011`.
- (c) A sixth row is `10000101`. Decide in the same way. Then learn that the symbol for 2 was sent and that three digits were flipped. What happened?
- (d) What does the code with eight positions cost, and what does it buy?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The eighth digit makes the number of 1's in the whole row even. So it is 0 where the row of Table III has an even number of 1's and 1 where it has an odd number. The rows for 0 to 15 hold 0, 4, 3, 3, 3, 3, 4, 4, 3, 3, 4, 4, 4, 4, 3 and 7 ones. So the column reads

$$0,\ 0,\ 1,\ 1,\ 1,\ 1,\ 0,\ 0,\ 1,\ 1,\ 0,\ 0,\ 0,\ 0,\ 1,\ 1$$

which is the paper's Table IV, digit for digit.

(b) For each row, work out the checking number from the first seven digits as before, and count the 1's of all eight digits for the last check.

| Row | Checking number | Last check | Verdict |
| --- | --- | --- | --- |
| `10110100` | 0 | holds | no error, value 10 |
| `00111110` | 3 | fails | one error, in position 3. Repaired: `00011110`, value 7 |
| `01010000` | 6 | holds | two errors. Not repaired |
| `10011000` | 0 | fails | one error, in position 8 itself. Value 4 |
| `00101011` | 1 | holds | two errors. Not repaired |

The third row is the double error of problem 7 with its eighth digit. The code with seven positions turned it into a 2. This code stops and reports.

(c) The checking number of `1000010` is 7, and the whole row holds three 1's, so the last check fails. The verdict is "one error, in position 7". The repair gives `10000111`, which is the symbol for 3 with its eighth digit. But 2 was sent: `01010101`, with the digits 1, 2 and 4 flipped. Three errors look like one, and the receiver delivers a wrong value without a warning.

(d) It costs one digit: the redundancy rises from $$\frac{7}{4} = 1.75$$ to $$\frac{8}{4} = 2$$. It buys the honest answer "I do not know" for every double error. It does not buy safety against three.

**Answer:** (a) 0, 0, 1, 1, 1, 1, 0, 0, 1, 1, 0, 0, 0, 0, 1, 1. (b) None, one in position 3, two, one in position 8, two. (c) Three errors pass as one.

</details>

## Part 6: Distance, and a bound that is too high

The second half of the paper explains why the codes of the first half work, and whether better ones exist. Its tool is a picture. A row of n binary digits is a corner of a cube in n dimensions, and

> we define the distance D(x, y) between two points x and y as the number of coordinates for which x and y are different. This is the same as the least number of edges which must be traversed in going from x to y.

Hamming notes that this distance obeys the triangle inequality of lesson 5.10, $$D(x, y) + D(y, z) \ge D(x, z)$$, and gives an example on the ordinary cube: the four corners 001, 010, 100 and 111.

{% include figure.html name="lab5-cube" caption="The eight rows of three digits as corners of a cube. An edge joins two rows that differ in one position. The four marked corners are Hamming's example." %}

Everything a code can do is then read from one number, the smallest distance between two of its code points. This is his Table V.

| Minimum distance | Meaning |
| --- | --- |
| 1 | uniqueness |
| 2 | single error detection |
| 3 | single error correction |
| 4 | single error correction plus double error detection |
| 5 | double error correction |

**9.** Work with the distance.

- (a) Find the distance between each two of the four corners 001, 010, 100 and 111. How many pairs are there? Which row of Table V do the four corners belong to?
- (b) In Table III, find the distances between the symbols for 12 and 2, for 12 and 0, and for 2 and 0. Check the triangle inequality on them.
- (c) Why does the triangle inequality hold for this distance?
- (d) Prove the row "3" of Table V: if any two code points are at least 3 apart, a single error is always repaired correctly by going to the nearest code point.
- (e) Prove the row "4": with a minimum distance of 4, a double error is never taken for a single one.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Four corners make $$\binom{4}{2} = 6$$ pairs. 001 and 010 differ in the last two positions, 001 and 100 in the first and the last, 010 and 100 in the first two. Each of the three differs from 111 in the two positions where it has a 0. All six distances are 2. That is the row "single error detection". The four corners are the rows of three digits with an odd number of 1's: a parity check, with odd in place of even.

(b) `0111100` and `0101010` differ in positions 3, 5 and 6: distance 3. `0111100` has four 1's, so its distance from `0000000` is 4. `0101010` has three, so its distance from `0000000` is 3. The triangle inequality says that each distance is at most the sum of the other two: $$4 \le 3 + 3$$, $$3 \le 4 + 3$$, $$3 \le 3 + 4$$. All hold.

(c) Look at one position. If x and z differ there, then y differs there from x or from z, because y cannot agree with both. So every position that counts for $$D(x, z)$$ counts for $$D(x, y)$$ or for $$D(y, z)$$. Adding over the positions gives $$D(x, z) \le D(x, y) + D(y, z)$$.

(d) Let x be the code point that was sent and r the row that arrives after one error, so $$D(x, r) = 1$$. Let y be any other code point. The triangle inequality for x, r and y says $$D(x, y) \le D(x, r) + D(r, y)$$, so

$$D(r, y) \ge D(x, y) - D(x, r) \ge 3 - 1 = 2$$

Every other code point is at least 2 away from r, and x is 1 away. So x is the nearest code point, and it is the only one that near.

(e) Now let r arrive after two errors, $$D(x, r) = 2$$. For any other code point y, $$D(r, y) \ge 4 - 2 = 2$$. So no code point at all is at distance 1 from r, and none is at distance 0. A receiver that repairs only rows at distance 1 from a code point leaves r alone and reports it.

**Answer:** (a) 6 pairs, all at distance 2: single error detection. (b) 3, 4 and 3.

</details>

The argument of (d) is the one that lesson 5.10 found in a paper on clustering: a point that is close to one centre cannot be close to another centre that is far from the first. Hamming used it fifty-three years earlier.

With the picture, the count of problem 3 becomes a count of points. Around each code point of a single error correcting code he draws a "sphere" of radius 1: the point and everything at distance 1.

> Each sphere has a center point and n points on its surface, a total of n + 1 points. Thus the space of 2ⁿ points can have at most
>
> $$\frac{2^n}{n + 1}$$
>
> spheres.

The spheres must not overlap, for the reason of problem 6(c). For double error correction the minimum distance is 5 and the spheres have radius 2. The paper counts their points with binomial coefficients and adds a warning:

> This bound is too high. For example, in the case of n = 7, we find that m = 2 so that there should be a code with four code points. The maximum possible, as can be easily found by trial and error, is two.

**10.** Check the bounds.

- (a) For n = 4 the paper says that a single error correcting code has "at most two code symbols". Get that from the bound.
- (b) How many points does a sphere of radius 2 hold when n = 7? Which number of code points does the bound allow? Where does the paper's "m = 2" come from?
- (c) Prove without trial and error that three rows of seven digits cannot all be 5 apart. Add up the three distances, position by position.
- (d) From which length n on does your argument of (c) allow three such rows? Find three.
- (e) Do the count of (b) for n = 23 and spheres of radius 3.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\frac{2^4}{4 + 1} = 3.2$$. The number of code symbols of a systematic code is a power of 2, and the largest power of 2 below 3.2 is 2. Table I says the same: n = 4 gives m = 1. For a code that is not systematic the bound alone would still allow three symbols. The argument of (c) rules them out: three rows that are all 3 apart would need distances with the sum 9, and with four positions the sum is at most 8.

(b) The centre, the 7 rows at distance 1 and the $$\binom{7}{2} = 21$$ rows at distance 2: $$1 + 7 + 21 = 29$$ points. The bound is $$\frac{128}{29} = 4.41$$. The largest power of 2 below it is $$4 = 2^2$$. That is the paper's m = 2, a code with four code points.

(c) Take three rows x, y and z, and look at one position. The three digits there are all equal, or two are equal and one differs. In the first case the position adds nothing to any of the three distances. In the second it adds 1 to two of them and nothing to the third. So each position adds 0 or 2 to the sum of the three distances, and

$$D(x, y) + D(y, z) + D(x, z) \le 2n = 14$$

Three rows that are all 5 apart would need a sum of at least 15. So there are at most two code points, for example `0000000` and `1111100`. The bound promised four.

(d) The argument needs $$2n \ge 15$$, so n = 8 is the first length that it allows. And three rows exist there: `00000000`, `11111000` and `00011111`. The first two are 5 apart, the first and third are 5 apart, and the second and third differ in positions 1, 2, 3, 6, 7 and 8, which is 6.

(e) The sphere holds

$$\begin{aligned} &1 + 23 + \binom{23}{2} + \binom{23}{3} \\[4pt] &\quad = 1 + 23 + 253 + 1771 = 2048 = 2^{11} \end{aligned}$$

points. That is a power of 2, so $$\frac{2^{23}}{2^{11}} = 2^{12}$$ comes out whole, and a code that fills the space with nothing left over is at least not ruled out by counting.

**Answer:** (a) 3.2, so two. (b) 29 points, a bound of 4.41, so four. (c) The three distances add up to at most 14. (d) From n = 8. (e) 2048, a power of 2.

</details>

A bound says what cannot be beaten. It does not promise that it can be reached. For radius 1 and n = 7 it is reached exactly, which is problem 6. For radius 2 and n = 7 it is off by a factor of two. The paper states this plainly, and that is why it can be trusted where it claims that its own codes are the best possible.

The count in (e) is not in the paper. Its last sentence points to the place where it belongs:

> The only previous work in the field of error correction that has appeared in print, so far as the author is aware, is that of M. J. E. Golay.

## Part 7: May's rule

Robert May was trained as a physicist and worked on the ecology of insects whose generations do not overlap: this summer's population is produced by last summer's and by nothing else. His review begins with its conclusion:

> Such equations, even though simple and deterministic, can exhibit a surprising array of dynamical behaviour, from stable points, to a bifurcating hierarchy of stable cycles, to apparently random fluctuations.

The rule he studies gives the population $$N_{t+1}$$ of the next generation from the population $$N_t$$ of this one. It is his equation (2):

$$N_{t+1} = N_t\,(a - b\,N_t)$$

While the population is thin, it is multiplied by a in each generation. The term with b takes more away the more crowded it gets. May then changes the unit in which the population is counted and arrives at his equation (3):

$$X_{t+1} = a\,X_t\,(1 - X_t)$$

> In this form, which is illustrated in Fig. 1, it is arguably the simplest nonlinear difference equation.

It is the rule of lesson 5.6 with a square in it, and that is the only difference. He adds three facts about it without working them out: the hump of the rule is highest at one half and has the height a/4, "all trajectories are attracted to X = 0 if a < 1", and "if X ever exceeds unity, subsequent iterations diverge towards −∞".

**11.** Work them out.

- (a) May writes $$X = \frac{bN}{a}$$. Show that this turns equation (2) into equation (3).
- (b) Show that $$a\,X\,(1 - X)$$ is never larger than $$\frac{a}{4}$$, and say where it reaches that value. Which values of a keep a population that starts between 0 and 1 between 0 and 1 for ever?
- (c) Show that for a below 1 the population dies out, from any start between 0 and 1.
- (d) Take a = 4.2 and start at 0.5. Work out four steps.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Solve for N: $$N = \frac{a}{b}\,X$$. Put it into equation (2) on both sides:

$$\frac{a}{b}\,X_{t+1} = \frac{a}{b}\,X_t\left(a - b \cdot \frac{a}{b}\,X_t\right) = \frac{a}{b}\,X_t \cdot a\,(1 - X_t)$$

Divide by $$\frac{a}{b}$$, and equation (3) is left. The b has gone into the unit: X = 1 is the population $$\frac{a}{b}$$, at which equation (2) gives nothing at all for the next generation.

(b) Complete the square, as in lesson 1.8:

$$a\,X\,(1 - X) = a\left[\frac{1}{4} - \left(X - \frac{1}{2}\right)^2\right]$$

The square is never negative, so the value is at most $$\frac{a}{4}$$, and it equals that for $$X = \frac{1}{2}$$. For X between 0 and 1 the next value is not negative. It stays at or below 1 exactly when $$\frac{a}{4} \le 1$$. So a may be at most 4.

(c) For X between 0 and 1 the factor $$1 - X$$ is below 1, so $$X_{t+1} < a\,X_t$$. Step after step that gives $$X_t < a^t\,X_0$$. With a below 1 the right side is a geometric sequence that tends to 0, and the population is squeezed between it and 0.

(d) $$X_1 = 4.2 \cdot 0.5 \cdot 0.5 = 1.05$$, above 1. Then $$1 - X_1$$ is negative: $$X_2 = 4.2 \cdot 1.05 \cdot (-0.05) = -0.2205$$. From there every step makes it worse: $$X_3 = 4.2 \cdot (-0.2205) \cdot 1.2205 = -1.1303$$ and $$X_4 = 4.2 \cdot (-1.1303) \cdot 2.1303 = -10.113$$.

**Answer:** (b) At most a/4, reached at X = 1/2, so a must not be above 4. (d) 1.05, −0.2205, −1.1303, −10.113.

</details>

So the rule is of interest for a between 1 and 4. The review ends with a request, and this lab takes it literally:

> I would therefore urge that people be introduced to, say, equation (3) early in their mathematical education. This equation can be studied phenomenologically by iterating it on a calculator, or even by hand.

**12.** Iterate equation (3) with a calculator.

- (a) Start at $$X_0 = 0.5$$ and work out six steps for each of a = 2.707, a = 3.2, a = 3.5 and a = 3.9. Keep four decimals.
- (b) Say in words what each population does.
- (c) Now take a = 3.9 and two starts that differ by a thousandth, 0.3 and 0.301. Compare the two populations after 4, 8, 12 and 15 steps. Do the same with a = 2.707 after 12 steps.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Each entry is a times the entry on its left times 1 minus that entry.

| a | X₀ | X₁ | X₂ | X₃ | X₄ | X₅ | X₆ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2.707 | 0.5 | 0.6767 | 0.5922 | 0.6537 | 0.6128 | 0.6423 | 0.6219 |
| 3.2 | 0.5 | 0.8 | 0.512 | 0.7995 | 0.5129 | 0.7995 | 0.5130 |
| 3.5 | 0.5 | 0.875 | 0.3828 | 0.8269 | 0.5009 | 0.8750 | 0.3828 |
| 3.9 | 0.5 | 0.975 | 0.0951 | 0.3355 | 0.8695 | 0.4426 | 0.9622 |

(b) With a = 2.707 the values jump from one side of about 0.63 to the other and close in on it. With a = 3.2 they settle into two values that take turns, 0.5130 and 0.7995. With a = 3.5 they settle into four values that take turns: 0.8750, 0.3828, 0.8269, 0.5009. With a = 3.9 no pattern shows.

(c) With a = 3.9:

| Step | 0 | 4 | 8 | 12 | 15 |
| --- | --- | --- | --- | --- | --- |
| Start 0.3 | 0.3 | 0.1811 | 0.5791 | 0.9479 | 0.9306 |
| Start 0.301 | 0.301 | 0.1729 | 0.4769 | 0.8980 | 0.3649 |
| Difference | 0.001 | 0.008 | 0.102 | 0.050 | 0.566 |

After 15 steps the two populations have nothing to do with each other. One is near its largest possible value and the other is at about a third. With a = 2.707 both starts give 0.6317 after 12 steps: there the difference is forgotten.

Your last digits for a = 3.9 may differ from these. That is the same effect: a rounding in the fourth decimal is a different start.

**Answer:** (b) One value, two values in turn, four values in turn, no pattern. (c) The difference grows from 0.001 to 0.566 in 15 steps.

</details>

{% include figure.html name="lab5-orbits" caption="Thirty steps of the rule from the start 0.5, for the four values of a in problem 12." %}

Part (c) is what May means by this passage of his section on applications:

> arbitrarily close initial conditions can lead to trajectories which, after a sufficiently long time, diverge widely. This means that, even if we have a simple model in which all the parameters are determined exactly, long term prediction is nevertheless impossible.

The rest of the lab explains the first three rows of the table of problem 12 by algebra, and then counts what can happen in the fourth.

## Part 8: The value that stays put

A value that the rule sends to itself is a fixed point (lesson 5.6). May finds it for equation (3) and states when it attracts:

> In equation (3), for example, this slope is λ⁽¹⁾ = 2 − a: the equilibrium point is therefore stable, and attracts all trajectories originating in the interval 0 < X < 1, if and only if 1 < a < 3.

His "slope" is the steepness of the curve of the rule at the fixed point. For a straight rule, lesson 5.6 showed that the slope r is the factor by which the gap to the fixed point is multiplied in each step, and that the fixed point attracts when r lies between −1 and 1. A curve has a different steepness at every point, and the tool that measures it belongs to Stage 9. You do not need it here. The move of lesson 5.6 is enough: measure from the fixed point.

{% include figure.html name="lab5-map" caption="The rule for the two values of a in May's first figure, with the diagonal. Each curve crosses the diagonal at its fixed point. The dashed line shows how steep the curve is there." %}

**13.** Rebuild the 2 − a.

- (a) Find the fixed points of equation (3). Work out the one that is not 0 for a = 2.707 and for a = 3.414, the two values of May's first figure.
- (b) Call the fixed point X\*. Write $$X_t = X^* + g$$, where g is the gap, and work out the gap after one step.
- (c) For which a does a small gap shrink?
- (d) Take the row a = 2.707 of problem 12. Work out the gaps to X\* and the ratio of each gap to the one before. Compare with your result of (b).
- (e) What do the two values of a in May's figure have in common?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$X = a\,X\,(1 - X)$$ holds for $$X = 0$$. For any other X, divide by X: $$1 = a\,(1 - X)$$, so

$$X^* = 1 - \frac{1}{a}$$

For a = 2.707 that is 0.6306, and for a = 3.414 it is 0.7071.

(b) Put $$X^* + g$$ into the rule and multiply out:

$$\begin{aligned} &a\,(X^* + g)(1 - X^* - g) \\[4pt] &\quad = a\,X^*(1 - X^*) + a\,(1 - 2X^*)\,g - a\,g^2 \end{aligned}$$

The first term is X\* itself, because X\* is a fixed point. And $$a\,(1 - 2X^*) = a - 2a\left(1 - \frac{1}{a}\right) = 2 - a$$. So the gap after one step is

$$g' = (2 - a)\,g - a\,g^2$$

For a small gap, the square is much smaller still, and the gap is multiplied by about $$2 - a$$. That is May's λ⁽¹⁾.

(c) When $$2 - a$$ lies between −1 and 1, which means $$1 < a < 3$$. For a between 2 and 3 the factor is negative: the population jumps from one side of X\* to the other while it closes in, as the row a = 2.707 does.

(d) With X\* = 0.6306:

| Step | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Gap | −0.1306 | 0.0462 | −0.0384 | 0.0232 | −0.0178 | 0.0117 | −0.0087 |
| Ratio | | −0.35 | −0.83 | −0.60 | −0.77 | −0.66 | −0.74 |

The ratios swing around $$2 - a = -0.707$$ and close in on it. They are not equal to it because of the term $$-a\,g^2$$, which always pushes down. Take the gap 0.0462. The formula of (b) gives

$$\begin{aligned} &-0.707 \cdot 0.0462 - 2.707 \cdot 0.0462^2 \\[4pt] &\quad = -0.03266 - 0.00578 = -0.0384 \end{aligned}$$

which is the next gap in the table.

(e) $$2.707 = 2 + \frac{1}{\sqrt 2}$$ and $$3.414 = 2 + \sqrt 2$$. So the factors are $$-\frac{1}{\sqrt 2} = -0.707$$ and $$-\sqrt 2 = -1.414$$: one just inside the range from −1 to 1 and one just outside, and each the inverse of the other. Their squares are $$\frac{1}{2}$$ and 2, which Part 9 will need.

**Check.** A start at the other fixed point, X = 0, stays at 0, so its gap must stay the same from step to step. That start has the gap $$g = -X^*$$, and the formula of (b) must return −X\* again. With $$a\,X^* = a - 1$$:

$$\begin{aligned} &(2 - a)(-X^*) - a\,X^{*2} \\[4pt] &\quad = -X^*\,(2 - a + a\,X^*) \\[4pt] &\quad = -X^*\,(2 - a + a - 1) = -X^* \end{aligned}$$

It does.

**Answer:** (a) X\* = 1 − 1/a: 0.6306 and 0.7071. (b) The new gap is (2 − a) g − a g². (c) For 1 < a < 3.

</details>

## Part 9: Two values that take turns

May asks: "What happens next? What happens, for example, for a > 3 in equation (3)?" Problem 12 has shown it for a = 3.2: two values in turn. He finds them by looking two generations ahead. A value that returns after two steps is a solution of

$$X = F(F(X)) \qquad\text{with}\qquad F(X) = a\,X\,(1 - X)$$

and he remarks:

> Clearly the equilibrium point X\* of equation (5) is a solution of equation (9); the basic fixed point of period 1 is a degenerate case of a period 2 solution.

For lesson 5.9 this remark is a gift. The equation has the degree 4. Two of its solutions are known, 0 and X\*. So two factors can be divided out, and what is left is a quadratic.

{% include figure.html name="lab5-f2" caption="Two steps of the rule as one curve, for the two values of a in May's second and third figure. Not counting the crossing at 0, the curve on the left crosses the diagonal once and the curve on the right three times." %}

**14.** Find the two values.

- (a) Write $$F(F(X)) - X$$ as X times a polynomial of degree 3.
- (b) That polynomial has the zero $$X^* = \frac{a - 1}{a}$$, so it has the factor $$a\,X - a + 1$$. Divide it out.
- (c) Solve the quadratic that is left. For which a does it have solutions?
- (d) Work out the two values for a = 3.2 and for a = 3.5, and check each pair with the rule.
- (e) For a = 3.5, problem 12 found four values in turn and not the two of (d). Is that a contradiction?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Write $$u = a\,X\,(1 - X)$$. Then $$F(F(X)) = a\,u\,(1 - u)$$, and $$1 - u = 1 - a\,X + a\,X^2$$. So

$$\begin{aligned} &F(F(X)) - X \\[4pt] &\quad = X\left[a^2\,(1 - X)(1 - a\,X + a\,X^2) - 1\right] \end{aligned}$$

Multiply the bracket out and collect the powers of X:

$$-a^3\,X^3 + 2a^3\,X^2 - a^2\,(a + 1)\,X + a^2 - 1$$

(b) The quotient must start with $$-a^2 X^2$$, so that the leading terms agree, and it must end with $$-(a + 1)$$, so that the constants agree: $$(1 - a) \cdot (-(a + 1)) = a^2 - 1$$. The middle coefficient follows from the term with $$X^2$$. The result is

$$\begin{aligned} &-a^3\,X^3 + 2a^3\,X^2 - a^2\,(a + 1)\,X + a^2 - 1 \\[4pt] &\quad = (a\,X - a + 1) \\[4pt] &\qquad \cdot \left(-a^2\,X^2 + a\,(a + 1)\,X - (a + 1)\right) \end{aligned}$$

Multiply the right side out to confirm it. So besides 0 and X\*, the values that return after two steps are the solutions of

$$a^2\,X^2 - a\,(a + 1)\,X + (a + 1) = 0$$

(c) By the formula for the quadratic, after cancelling a:

$$X = \frac{(a + 1) \pm \sqrt{(a + 1)(a - 3)}}{2a}$$

Under the root stands $$(a + 1)(a - 3)$$, which is negative for a below 3. So there are no such values for a below 3. At a = 3 the two solutions fall together at $$\frac{4}{6} = \frac{2}{3}$$, which is X\* itself. Above 3 there are two. The pair is born at exactly the a where the fixed point stops attracting.

(d) For a = 3.2 the root is $$\sqrt{4.2 \cdot 0.2} = \sqrt{0.84} = 0.9165$$, and the values are $$\frac{4.2 \pm 0.9165}{6.4}$$: 0.5130 and 0.7995. These are the two values that problem 12 settled into. For a = 3.5 the root is $$\sqrt{4.5 \cdot 0.5} = 1.5$$, and the values are $$\frac{4.5 \pm 1.5}{7}$$: exactly $$\frac{3}{7}$$ and $$\frac{6}{7}$$.

Check with the rule:

$$\begin{aligned} &3.5 \cdot \frac{3}{7} \cdot \frac{4}{7} = \frac{42}{49} = \frac{6}{7} \\[4pt] &\text{and}\quad 3.5 \cdot \frac{6}{7} \cdot \frac{1}{7} = \frac{21}{49} = \frac{3}{7} \end{aligned}$$

(e) No. The pair $$\frac{3}{7}$$, $$\frac{6}{7}$$ exists for a = 3.5: a population that starts exactly on it stays on it. But a population that starts beside it moves away. Existing and attracting are two questions, as the callout in lesson 5.6 said of fixed points. The second question is the next problem.

**Answer:** (c) $$X = \frac{(a + 1) \pm \sqrt{(a + 1)(a - 3)}}{2a}$$, for a of 3 or more. (d) 0.5130 and 0.7995, then 3/7 and 6/7.

</details>

For the second question, May uses what he calls "a simple, but crucial, observation": the slope of the curve of two steps, taken at X\*, "is the square of the corresponding slope of F(X)". In the language of the gap this is plain. Each step multiplies a small gap by $$2 - a$$, so two steps multiply it by $$(2 - a)^2$$.

**15.** When do the two values attract?

- (a) Take any value p, not only a fixed point, and a population at $$p + g$$. Show that after one step it lies at $$F(p) + a\,(1 - 2p)\,g - a\,g^2$$. So near p, one step multiplies a small gap by $$a\,(1 - 2p)$$.
- (b) Work out $$(2 - a)^2$$ for the two values of a in May's figures, 2.707 and 3.414. What do the numbers say about X\*?
- (c) Let p and q be the two values of problem 14. A small gap beside p is multiplied by $$a\,(1 - 2p)$$ in one step and by $$a\,(1 - 2q)$$ in the next. Work out the product of the two factors as a formula in a alone. Use the sum and the product of the zeros of the quadratic.
- (d) Work the product out for a = 3, 3.2, 3.414 and 3.5.
- (e) For which a do the two values attract?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Multiply out, as in problem 13:

$$\begin{aligned} a\,(p + g)(1 - p - g) &= a\,p\,(1 - p) \\[4pt] &\quad {} + a\,(1 - 2p)\,g \\[4pt] &\quad {} - a\,g^2 \end{aligned}$$

The first term is $$F(p)$$. Nothing in this used that p is a fixed point.

(b) $$(-0.707)^2 = 0.5$$ and $$(-1.414)^2 = 2.0$$. For a = 2.707 a gap beside X\* is halved every two steps. For a = 3.414 it is doubled every two steps, so X\* repels. These are the two cases of May's second and third figure: a curve that crosses the diagonal less steeply than the diagonal itself, and one that crosses it more steeply and must therefore cross it twice more.

(c) The product is

$$a^2\,(1 - 2p)(1 - 2q) = a^2\left[1 - 2\,(p + q) + 4\,p\,q\right]$$

By lesson 5.9 the quadratic $$a^2 X^2 - a\,(a + 1)\,X + (a + 1)$$ has zeros with the sum $$p + q = \frac{a + 1}{a}$$ and the product $$p\,q = \frac{a + 1}{a^2}$$. So

$$a^2 - 2a\,(a + 1) + 4\,(a + 1) = 4 + 2a - a^2$$

You never need p and q themselves.

(d)

| a | 3 | 3.2 | 3.414 | 3.5 |
| --- | --- | --- | --- | --- |
| 4 + 2a − a² | 1 | 0.16 | −0.83 | −1.25 |

For a = 3.2 a gap beside the pair shrinks to 16% in two steps, which is why the row of problem 12 settled within six steps. For a = 3.5 it grows by a quarter in two steps, with a change of sign. So the pair $$\frac{3}{7}$$, $$\frac{6}{7}$$ repels, and that settles problem 14(e).

(e) The product must lie between −1 and 1. It is 1 at a = 3 and falls as a grows. It reaches 0 where $$a^2 - 2a - 4 = 0$$, at $$a = 1 + \sqrt 5 = 3.236$$, and it reaches −1 where $$a^2 - 2a - 5 = 0$$:

$$a = 1 + \sqrt 6 = 3.449$$

So the two values attract for a between 3 and 3.449.

**Check.** At a = 3 the pair is born out of X\*, and there the factor of two steps beside X\* is $$(2 - 3)^2 = 1$$. The formula gives $$4 + 6 - 9 = 1$$ as well.

**Answer:** (c) The product is 4 + 2a − a². (e) For a between 3 and 1 + √6 = 3.449.

</details>

The paper does not print the number 3.449. It describes its place in words, and the words fit what you found:

> this stability-determining slope has the value λ = +1 at the birth of the 2-point cycle, and then decreases through zero towards λ = −1 as the hump in F(X) continues to steepen. Beyond this point the period 2 points will in turn become unstable, and bifurcate to give an initially stable cycle of period 4.

## Part 10: Where the doublings pile up

What happened to the fixed point at a = 3 happens to the pair at a = 3.449: it stops attracting, and at that moment a set of four values is born that does. Then the four give way to eight, the eight to sixteen, and so on. May calls these sets the harmonics of the fixed point and says where the sequence ends:

> Although this process produces an infinite sequence of cycles with periods 2ⁿ (n → ∞), the "window" of parameter values wherein any one cycle is stable progressively diminishes, so that the entire process is a convergent one, being bounded above by some critical parameter value.

For equation (3) he gives that value as 3.5700, without a derivation. He gives no value between 3.0000 and 3.5700.

{% include figure.html name="lab5-fork" caption="The values that the population settles into, against a. One value up to a = 3, two up to 3.449, then four, then eight. The dashed lines are the fixed point and the pair after they have stopped attracting." %}

**16.** You have two of the values of a at which the number of values doubles: 3 and 3.4495. For this page the next two were computed with a program in the same way, as the a at which the factor of a whole round of the cycle reaches −1. The four values give way to eight at a = 3.5441, and the eight to sixteen at a = 3.5644.

- (a) Work out the widths of the three windows between these four numbers, and the ratio of each width to the next.
- (b) Suppose that from here on every window is the one before divided by the last ratio you found. Where do the doublings pile up? Compare with May's 3.5700.
- (c) About how wide is the window in which 64 values take turns? Could you find it by trying values of a on a calculator?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The windows are $$3.4495 - 3 = 0.4495$$, $$3.5441 - 3.4495 = 0.0946$$ and $$3.5644 - 3.5441 = 0.0203$$. The ratios are $$\frac{0.4495}{0.0946} = 4.75$$ and $$\frac{0.0946}{0.0203} = 4.66$$.

(b) The windows after 3.5441 are then 0.0203, $$\frac{0.0203}{4.66}$$, $$\frac{0.0203}{4.66^2}$$ and so on: a geometric series with the ratio $$\frac{1}{4.66} = 0.2146$$. By lesson 5.4 its sum is

$$\frac{0.0203}{1 - 0.2146} = \frac{0.0203}{0.7854} = 0.0258$$

So the doublings pile up at about $$3.5441 + 0.0258 = 3.5699$$. May's value is 3.5700. Infinitely many doublings fit into a stretch of a that is 0.57 wide, because their windows shrink like a geometric sequence.

(c) The window for 16 values is the last one of (a) divided by 4.66, about 0.0044. For 32 values it is about 0.0009, and for 64 values about 0.0002. To land in it you must choose a to four decimals, between about 3.5697 and 3.5699, and then wait a long time until the population has settled, because near the edges of a window the gap shrinks very slowly. By trying values you would not find it.

**Answer:** (a) 0.4495, 0.0946 and 0.0203, with the ratios 4.75 and 4.66. (b) At about 3.5699, against 3.5700 in the paper. (c) About 0.0002.

</details>

## Part 11: The table of cycles, by counting

Beyond 3.57 the doublings are used up, and row a = 3.9 of problem 12 shows what the rule does there. May does not try to follow single populations any more. He counts instead. His question: how many values can there be that return after k steps?

> If the function F(X) is sufficiently steeply humped, as it will be once the parameter values are sufficiently large, each successive iteration doubles the number of humps, so that F⁽ᵏ⁾(X) has 2ᵏ⁻¹ humps. For large enough parameter values, all these hills and valleys will intersect the 45° line, producing 2ᵏ fixed points of period k.

You have seen the start of it. One step is a curve with one hump, and it crosses the diagonal twice: at 0 and at X\*. Two steps are a curve with two humps, and for a above 3 it crosses four times: at 0, at X\*, and at the pair of problem 14. So the first row of his Table 2 is the powers of 2. The other five rows he gets from the first by sorting, and the text explains the sorting on one example:

> For example, there eventually are 2⁶ = 64 points with period 6. These include the two points of period 1, the period 2 "harmonic" cycle, and the stable and unstable pair of triplets of points with period 3, for a total of 10 points whose basic period is a submultiple of 6; this leaves 54 points whose basic period is 6.

A value that returns after 2 steps also returns after 4 and after 6. May calls such a value a **degenerate** point of period 6. Its **basic** period is 2.

| Row | In the paper's words | k = 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Possible total number of points with period k | 2 | 4 | 8 | 16 | 32 | 64 |
| 2 | Possible total number of points with non-degenerate period k | 2 | 2 | 6 | 12 | 30 | 54 |
| 3 | Total number of cycles of period k, including those which are degenerate and/or harmonics and/or never locally stable | 2 | 3 | 4 | 6 | 8 | 14 |
| 4 | Total number of non-degenerate cycles (including harmonics and unstable cycles) | 2 | 1 | 2 | 3 | 6 | 9 |

The printed table runs to k = 12 and has two more rows, which are the next problem.

**17.** Rebuild rows 2, 3 and 4 up to k = 12.

- (a) Follow the example in the text for k = 6. Which basic periods can a point have that returns after 6 steps, and how does the 10 come about?
- (b) Write the rule for row 2 as a formula with a sum, and fill in the row for k = 7 to 12.
- (c) How does row 4 follow from row 2? Why must the division come out whole? Fill in k = 7 to 12.
- (d) How does row 3 follow from row 4? Fill in k = 7 to 12.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A point that returns after 6 steps has a basic period that divides 6: 1, 2, 3 or 6. The points with the basic periods 1, 2 and 3 are the entries of row 2 for those k: 2, 2 and 6, together 10. So $$64 - 10 = 54$$ points have the basic period 6.

(b) Write $$P(k)$$ for the entry of row 2. Each of the $$2^k$$ points of row 1 has exactly one basic period, and that period divides k. So

$$P(k) = 2^k - \sum_{d \text{ divides } k,\ d < k} P(d)$$

For a prime number k the only smaller divisor is 1, so $$P(k) = 2^k - 2$$: 126 for k = 7 and 2,046 for k = 11. The others:

- $$P(8) = 256 - P(1) - P(2) - P(4) = 256 - 2 - 2 - 12 = 240$$
- $$P(9) = 512 - P(1) - P(3) = 512 - 2 - 6 = 504$$
- $$P(10) = 1024 - 2 - 2 - 30 = 990$$, taking away P(1), P(2) and P(5)
- $$P(12) = 4096 - 2 - 2 - 6 - 12 - 54 = 4020$$

(c) A cycle with the basic period k consists of exactly k points, and every such point lies on exactly one cycle. So row 4 is row 2 divided by k, and the division has to come out whole. It does: $$\frac{126}{7} = 18$$, $$\frac{240}{8} = 30$$, $$\frac{504}{9} = 56$$, $$\frac{990}{10} = 99$$, $$\frac{2046}{11} = 186$$, $$\frac{4020}{12} = 335$$.

(d) Row 3 counts all cycles that a point of period k can lie on, the degenerate ones included. So it is the sum of row 4 over all divisors of k, k itself included. For k = 12 the divisors are 1, 2, 3, 4, 6 and 12: $$2 + 1 + 2 + 3 + 9 + 335 = 352$$.

| k | 7 | 8 | 9 | 10 | 11 | 12 |
| --- | --- | --- | --- | --- | --- | --- |
| Row 1 | 128 | 256 | 512 | 1,024 | 2,048 | 4,096 |
| Row 2 | 126 | 240 | 504 | 990 | 2,046 | 4,020 |
| Row 3 | 20 | 36 | 60 | 108 | 188 | 352 |
| Row 4 | 18 | 30 | 56 | 99 | 186 | 335 |

Every entry agrees with the printed table.

**Check.** The division of (c) is a real test. Had one entry of row 2 been wrong by 1, it would not have been divisible by k. And row 2 adds back up: for k = 12, $$2 + 2 + 6 + 12 + 54 + 4020 = 4096$$.

**Answer:** Row 2: 126, 240, 504, 990, 2,046, 4,020. Row 4: 18, 30, 56, 99, 186, 335. Row 3: 20, 36, 60, 108, 188, 352.

</details>

Rows 5 and 6 count the cycles that can attract. For them May uses the two ways in which a cycle can be born. You have met one of them in Parts 9 and 10. A cycle that attracts stops attracting, and at that moment a cycle of twice its period is born that does. He calls the new cycle a **harmonic** of the old one. The other way is new:

> Truly new cycles of period k arise in pairs (one stable, one unstable) as the hills and valleys of higher iterates of F(X) move, respectively, up and down to intercept the 45° line

A hump of the curve of k steps that rises until it touches the diagonal, and then cuts it, makes two new crossings at once. One of the two cycles attracts at first. Its twin never does.

| Row | In the paper's words | k = 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| 5 | Total number of non-degenerate, stable cycles (including harmonics) | 1 | 1 | 1 | 2 |
| 6 | Total number of non-degenerate, stable cycles whose basic period is k (that is, excluding harmonics) | 1 | – | 1 | 1 |

**18.** Rebuild rows 5 and 6 up to k = 12.

- (a) Every cycle of row 4 is of one of three kinds: a harmonic, a cycle of a pair that attracts at first, or its twin. Turn that into a rule that gives row 6 and row 5 from row 4.
- (b) Explain the four printed columns with your rule, the dash included.
- (c) Fill in both rows for k = 5 to 12.
- (d) The text says about period 6: "reading from the foot of the column for period 6 in Table 2, we get the numbers 4, 5, 9, 14". Check it.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Write $$C(k)$$ for row 4, $$S(k)$$ for row 5 and $$B(k)$$ for row 6. A harmonic of period k is born from a cycle of period $$\frac{k}{2}$$ that attracted, and every such cycle gives exactly one. So the number of harmonics of period k is $$S\!\left(\frac{k}{2}\right)$$ when k is even, and 0 when k is odd. The other cycles of row 4 come in pairs, of which one attracts at first:

$$\begin{aligned} &B(k) = \frac{C(k) - S(k/2)}{2} \\[4pt] &\text{and}\quad S(k) = B(k) + S\!\left(\frac{k}{2}\right) \end{aligned}$$

with the term $$S\!\left(\frac{k}{2}\right)$$ left out for odd k. The rule needs a start: for k = 1 and a above 1 there is one fixed point that can attract, X\*, so $$S(1) = B(1) = 1$$.

(b) k = 2: $$C(2) = 1$$, and that one cycle is the harmonic of X\*, the pair of problem 14. Nothing is left for new pairs, so $$B(2) = 0$$, the dash, and $$S(2) = 1$$. k = 3: $$C(3) = 2$$, an odd period, so one pair: $$B(3) = S(3) = 1$$. k = 4: $$C(4) = 3$$. One is the harmonic of the cycle of period 2, and the other two are a pair: $$B(4) = 1$$ and $$S(4) = 2$$.

(c)

| k | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Row 4 | 6 | 9 | 18 | 30 | 56 | 99 | 186 | 335 |
| Harmonics | 0 | 1 | 0 | 2 | 0 | 3 | 0 | 5 |
| Row 6 | 3 | 4 | 9 | 14 | 28 | 48 | 93 | 165 |
| Row 5 | 3 | 5 | 9 | 16 | 28 | 51 | 93 | 170 |

For example k = 12: the harmonics are $$S(6) = 5$$, so $$B(12) = \frac{335 - 5}{2} = 165$$ and $$S(12) = 170$$. Every entry agrees with the printed table.

(d) The column for k = 6 reads, from the foot: row 6 is 4, row 5 is 5, row 4 is 9, row 3 is 14. The text has it right, and its account of the 54 points fits too: one harmonic and four pairs are $$1 + 8 = 9$$ cycles of 6 points each.

**Check.** The rule would break if $$C(k) - S\!\left(\frac{k}{2}\right)$$ were ever odd, because half a pair does not exist. It is even in all twelve columns.

**Answer:** Row 6: 3, 4, 9, 14, 28, 48, 93, 165. Row 5: 3, 5, 9, 16, 28, 51, 93, 170.

</details>

So the whole of Table 2 follows from its first row by counting. No value of a and no formula for F went into it. That is why the first four rows hold for every rule with one hump that is steep enough. Rows 5 and 6 need one thing more: that of each new pair one cycle attracts at first. For a smooth hump May takes that as given. For a rule with a spike, such as the one in problem 20, he points out that both cycles of a pair can repel from the start, and then no cycle attracts at all.

## Part 12: Windows

Row 6 counts the cycles that can attract and are not harmonics: 1, 0, 1, 1, 3, 4 for the periods 1 to 6. May's Table 3 lists these ten cycles for equation (3), each with the stretch of a in which it or one of its harmonics attracts.

| Period | Appears at a = | Stops attracting at | Its harmonics end at | Width |
| --- | --- | --- | --- | --- |
| 1 | 1.0000 | 3.0000 | 3.5700 | 2.5700 |
| 3 | 3.8284 | 3.8415 | 3.8495 | 0.0211 |
| 4 | 3.9601 | 3.9608 | 3.9612 | 0.0011 |
| 5 (a) | 3.7382 | 3.7411 | 3.7430 | 0.0048 |
| 5 (b) | 3.9056 | 3.9061 | 3.9065 | 0.0009 |
| 5 (c) | 3.99026 | 3.99030 | 3.99032 | 0.00006 |
| 6 (a) | 3.6265 | 3.6304 | 3.6327 | 0.0062 |
| 6 (b) | 3.937516 | 3.937596 | 3.937649 | 0.000133 |
| 6 (c) | 3.977760 | 3.977784 | 3.977800 | 0.000040 |
| 6 (d) | 3.997583 | 3.997585 | 3.997586 | 0.000003 |

The column headings are shortened here. The numbers are the paper's.

{% include figure.html name="lab5-windows" caption="The nine windows of Table 3 beyond 3.57, drawn to scale on the axis of a. The number over a window is the period. Four of the nine are too narrow to draw to scale and are shown as thin marks." %}

**19.** Read Table 3.

- (a) Recompute the last column.
- (b) The first row holds three numbers that you have derived in this lab. Which?
- (c) Put the nine cycles beyond 3.57 in the order in which they appear as a grows. The text claims that the cycles of periods 3, 5 and 6 "must appear in the order 6, 5, 3, 5, 6, 6, 5, 6". Does the table agree?
- (d) The paper gives the place where the cycle of period 3 appears as $$a = 1 + \sqrt 8$$. Compare with the table.
- (e) Which share of the stretch from 3.57 to 4 do the nine windows cover together?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The width is the fourth column minus the second. $$3.5700 - 1.0000 = 2.5700$$, $$3.8495 - 3.8284 = 0.0211$$, $$3.9612 - 3.9601 = 0.0011$$, and so on down to $$3.997586 - 3.997583 = 0.000003$$. All ten agree with the printed column.

(b) The 1.0000 is problem 11(c): below it the population dies out. The 3.0000 is problem 13. The 3.5700 is problem 16, where you got 3.5699.

(c) Sorted by the second column: 6 (a) at 3.6265, 5 (a) at 3.7382, 3 at 3.8284, 5 (b) at 3.9056, 6 (b) at 3.9375, 4 at 3.9601, 6 (c) at 3.9778, 5 (c) at 3.9903, 6 (d) at 3.9976. Leaving out the 4, the periods read 6, 5, 3, 5, 6, 6, 5, 6. The table agrees with the text.

(d) $$1 + \sqrt 8 = 1 + 2.8284 = 3.8284$$. It agrees.

(e) The nine widths add up to

$$\begin{aligned} &0.0211 + 0.0011 + 0.0048 + 0.0009 \\[4pt] &\quad {} + 0.00006 \\[4pt] &\quad {} + 0.0062 + 0.000133 + 0.000040 \\[4pt] &\quad {} + 0.000003 \\[4pt] &\quad = 0.0343 \end{aligned}$$

The stretch from 3.57 to 4 is 0.43 wide, so the share is $$\frac{0.0343}{0.43} = 0.080$$, about 8%. The window of period 3 alone is more than half of that.

**Answer:** (a) All ten widths agree. (c) 6, 5, 3, 5, 6, 4, 6, 5, 6, which is the paper's order with the 4 put in. (e) About 8%.

</details>

Here lies the point of the title of the paper. Row 6 of Table 2 adds up to 367 such cycles with periods up to 12 alone, and each has a window of its own. May states that for every a there is exactly one cycle that attracts, apart from single values of a between the windows, which together have no width. But the window of a cycle is, in his words, "extraordinarily narrow", and it takes very long to settle into. What anyone can observe is row a = 3.9 of problem 12.

On one point the paper has been overtaken. In 1981 Michael Jakobson proved that the values of a at which no cycle attracts are not rare exceptions. Taken together they do have a width. So a population at a = 3.9 may be on its way to a very long cycle, or to none at all, and the row of numbers cannot tell you which.

Table 1 of the paper lists five landmarks for four different rules. One of them is the value of a at which a cycle of odd period first appears. For equation (3) the table gives 3.6786, and for a rule made of two straight pieces, 1.4142. The text gives a recipe for this landmark, his equation (13). Take the largest value that the rule can produce, apply the rule to it twice, and the result must be the fixed point:

$$X^* = F(F(X_{\max}))$$

**20.** Test the recipe.

- (a) For equation (3), $$X_{\max} = \frac{a}{4}$$. Work out both sides of the recipe for a = 3.6, for a = 3.6786 and for a = 3.7.
- (b) The rule of two straight pieces is May's equation (14): $$X_{t+1} = a\,X_t$$ for $$X_t$$ below one half, and $$X_{t+1} = a\,(1 - X_t)$$ for $$X_t$$ above one half, with a between 1 and 2. Find its fixed point on the right-hand piece and its largest value.
- (c) Solve the recipe for this rule exactly. Compare with the 1.4142 of Table 1.
- (d) Stretch. Table 1 says that this rule has a cycle of period 3 from a = 1.6180 on. Look for three values in turn of which the first lies left of one half and the other two right of it.

<details class="check" markdown="1">
<summary>Solution</summary>

(a)

| a | X_max = a/4 | One step | Two steps | X\* = 1 − 1/a | Difference |
| --- | --- | --- | --- | --- | --- |
| 3.6 | 0.9 | 0.3240 | 0.7885 | 0.7222 | 0.0663 |
| 3.6786 | 0.91965 | 0.27183 | 0.72813 | 0.72816 | −0.00003 |
| 3.7 | 0.925 | 0.2567 | 0.7060 | 0.7297 | −0.0238 |

The difference changes its sign between 3.6 and 3.7, and at 3.6786 it is zero to four decimals. The table's value satisfies the recipe.

(b) On the right-hand piece $$X = a\,(1 - X)$$ gives $$X^* = \frac{a}{1 + a}$$, which is above one half for a above 1. The rule rises up to $$X = \frac{1}{2}$$ and falls after it, so its largest value is $$X_{\max} = \frac{a}{2}$$.

(c) $$\frac{a}{2}$$ is above one half, so the first step uses the right-hand piece: $$a\left(1 - \frac{a}{2}\right)$$. If that is below one half, the second step uses the left-hand piece: $$a^2\left(1 - \frac{a}{2}\right)$$. The recipe says

$$a^2\left(1 - \frac{a}{2}\right) = \frac{a}{1 + a}$$

Divide by a, multiply by $$2\,(1 + a)$$ and bring everything to one side:

$$\begin{aligned} &a\,(2 - a)(1 + a) = 2 \\[4pt] &\text{so}\quad a^3 - a^2 - 2a + 2 = 0 \end{aligned}$$

By lesson 5.9, try the whole numbers that divide 2. a = 1 is a zero. Dividing out gives $$(a - 1)(a^2 - 2) = 0$$, so

$$a = \sqrt 2 = 1.4142$$

That is the entry of Table 1. The assumption holds: $$\sqrt 2\left(1 - \frac{\sqrt 2}{2}\right) = \sqrt 2 - 1 = 0.414$$ is below one half.

(d) Start at x, left of one half. The steps give $$a\,x$$, then $$a\,(1 - a\,x)$$, then $$a\,(1 - a\,(1 - a\,x))$$, if the second and third value lie right of one half. Set the last one equal to x:

$$\begin{aligned} &a - a^2 + a^3 x = x \\[4pt] &\text{so}\quad x = \frac{a\,(a - 1)}{a^3 - 1} = \frac{a}{a^2 + a + 1} \end{aligned}$$

because $$a^3 - 1 = (a - 1)(a^2 + a + 1)$$. Now the conditions. The second value is $$\frac{a^2}{a^2 + a + 1}$$, and it is at least one half exactly when $$2a^2 \ge a^2 + a + 1$$:

$$a^2 - a - 1 \ge 0 \qquad\text{so}\qquad a \ge \frac{1 + \sqrt 5}{2} = 1.6180$$

The third value is $$\frac{a\,(a + 1)}{a^2 + a + 1}$$, which is above one half for every a above 1. So the three values exist from the golden ratio of lesson 5.6 on, as the table says. At that a they are 0.3090, 0.5 and 0.8090: the middle one sits exactly on the peak.

**Answer:** (a) The two sides agree at 3.6786 to four decimals. (c) a = √2. (d) From a = (1 + √5)/2 on.

</details>

One sentence of the paper is left. It is about the moment at which the cycle of period 3 first appears, and it counts the points of every period that exist at that moment:

> the total number of other points with periods k, Nₖ, which have appeared by this stage satisfy the Fibonacci series, Nₖ = 2, 4, 5, 8, 12, 19, 30, 48, 77, 124, 200, 323 for k = 1, 2, ..., 12

**21.** Test the sentence.

- (a) Do the twelve numbers obey the rule of the Fibonacci numbers, that each is the sum of the two before it?
- (b) Find the rule that they do obey.
- (c) Use the move of lesson 5.6 to turn your rule into the Fibonacci rule.
- (d) Find a formula for $$N_k$$ and test it for k = 12.
- (e) Compare $$N_{12}$$ with the entry for k = 12 in row 1 of Table 2. What does the comparison say?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) No. $$2 + 4 = 6$$, and the third number is 5. $$4 + 5 = 9$$, and the fourth is 8. $$5 + 8 = 13$$, and the fifth is 12.

(b) Each time the sum is too large by exactly 1. And so it goes on: $$8 + 12 - 1 = 19$$, $$12 + 19 - 1 = 30$$, up to $$124 + 200 - 1 = 323$$. The rule is

$$N_k = N_{k-1} + N_{k-2} - 1$$

(c) Look for the value that the rule leaves alone: $$N = N + N - 1$$ gives $$N = 1$$. Measure from there. With $$L_k = N_k - 1$$ the rule becomes $$L_k + 1 = (L_{k-1} + 1) + (L_{k-2} + 1) - 1$$, which is $$L_k = L_{k-1} + L_{k-2}$$. The numbers $$L_k$$ are 1, 3, 4, 7, 11, 18, 29, 47, 76, 123, 199, 322. They obey the Fibonacci rule, with the starts 1 and 3 in place of 1 and 1.

(d) By lesson 5.6, a rule of this kind is solved by powers of the two solutions of $$x^2 = x + 1$$: $$\varphi = \frac{1 + \sqrt 5}{2} = 1.618$$ and $$\psi = \frac{1 - \sqrt 5}{2} = -0.618$$. Their sum is 1 and the sum of their squares is 3, which are the two starts. So $$L_k = \varphi^k + \psi^k$$ and

$$N_k = \varphi^k + \psi^k + 1$$

For k = 12: $$\varphi^{12} = 321.997$$ and $$\psi^{12} = 0.003$$, so $$N_{12} = 322 + 1 = 323$$.

(e) Row 1 of Table 2 has 4,096 for k = 12. When the cycle of period 3 appears, 323 of these points exist: about 8%. The count at that moment grows by the factor 1.618 from one k to the next, and the final count by the factor 2.

**The wrong turn.** "Satisfy the Fibonacci series" is taken at its word, and the fifth entry is predicted as 13.

*How to notice:* test a named rule on the first three numbers before you use it. Here the sentence is loose by a constant 1, and the constant is the fixed point X = 0, which is counted in every $$N_k$$.

**Answer:** (a) No. (b) Each is the sum of the two before it, minus 1. (d) $$N_k = \varphi^k + \psi^k + 1$$. (e) 323 of 4,096, about 8%.

</details>

## What became of the two papers

Hamming's code was in print before his paper. Claude Shannon's "A Mathematical Theory of Communication" of 1948, the paper that lessons 4.3 and 4.4 read, gives the code with seven positions as an example and calls it "found by a method due to R. Hamming". The distance of Part 6 is today called the Hamming distance. The code of Part 5 went into computer memory. With 64 digits of information, problem 3(e) gives 7 check digits, the extra digit of Part 5 makes 8, and for decades memory modules for servers stored 72 digits for every 64.

The count of problem 10(e) is Golay's. His note of 1949, the one that Hamming's last sentence points to, has a code with 23 positions and 12 digits of information that repairs three errors and leaves nothing over. In the early 1970s Jacobus van Lint and Aimo Tietäväinen proved that the search ends there. Apart from trivial cases, a binary code that fills its space with nothing left over has the counts of one of Hamming's codes or of Golay's.

May's review made equation (3) the standard first example of what is now called chaos, a word that the paper takes from an article by Tien-Yien Li and James Yorke of 1975 with the title "Period Three Implies Chaos". Two years after the review, Mitchell Feigenbaum published what the ratios of problem 16 were pointing at. The ratios 4.75 and 4.66 close in on the number 4.6692..., and the same number comes out for every rule with a hump of this kind, whatever its formula. You found the first two steps towards it with a division and a quadratic.

May closed his paper with a sentence about more than insects:

> Not only in research, but also in the everyday world of politics and economics, we would all be better off if more people realised that simple nonlinear systems do not necessarily possess simple dynamical properties.

## What to take from this lab

- **A count can carry a whole paper.** Three checks have 8 outcomes, and 7 positions plus "no error" are 8 things to tell apart. A curve of k steps has $$2^k$$ crossings, and every row of May's Table 2 follows from that.
- **A bound says what cannot be beaten. It does not say what can be reached.** For seven positions and two errors the count allowed four code points, and the truth is two. Hamming wrote "This bound is too high" himself.
- **A promise has a condition.** "Single error correcting" turned 12 into 2 when two digits were wrong, and reported success. Ask of every method what it does outside its condition, and whether it can tell.
- **Existing and attracting are two questions.** The pair $$\frac{3}{7}$$, $$\frac{6}{7}$$ exists for a = 3.5, and no population goes there.
- **Measure from the fixed point.** The gap after one step was $$(2 - a)\,g - a\,g^2$$, by multiplying out. That gave May's "slope" and the range from 1 to 3 without any tool beyond lesson 5.6.
- **A known solution is a factor.** The equation of degree 4 fell to a quadratic because two of its solutions were known. The sum and the product of the zeros then gave $$4 + 2a - a^2$$ without solving anything.
- **Windows that shrink by a constant factor have a finite total.** Infinitely many doublings fit below 3.57.
- **Rebuild a table from its own first row.** Every entry of Hamming's Tables I and IV and of May's Table 2 came out. So did the rows of Table III that you built, and the widths and the order in May's Table 3. The places where his windows begin and end you took from him. One sentence did not come out: "the Fibonacci series" is off by 1.

## Read the original

Hamming's paper is fourteen pages, and after this lab you can read nearly all of it. Section 6 proves that no code that detects every single error, however it is built, can hold more than half of all rows, by cutting the cube in two again and again. Section 7 uses the words "matrix" and "rank", which belong to Stage 12. Section 9 ends with a code of six symbols with six positions. Check that its minimum distance is 3, and check the two parity checks that the paper names. All six symbols also pass a third check, over the positions 1, 3, 4 and 6. Find out why it brings nothing new, which is what the paper means by "no third one is independent of these two". (Which positions lie in exactly one of the two checks?)

May's review is nine pages. With this lab you can follow it up to the section "Fine structure of the chaotic regime", and Tables 1 to 4. For his equation (4), with $$e^{r(1 - X)}$$ in place of $$a\,(1 - X)$$, try the gap yourself: the fixed point is 1, and with $$e^x \approx 1 + x$$ from lesson 4.2 a small gap is multiplied by $$1 - r$$. That gives the 2.0000 in the second column of Table 1. The words "slope" and "tangent" get their exact meaning in Stage 9, and the paper's remarks on measure and on random processes belong to Stage 14.

## In code

Optional. Nothing later depends on it.

The seven-position code of Parts 3 and 4, and Table 2 of Part 11.

```python
"""Paper lab 5: Hamming's seven-position code and May's table of cycles."""
from itertools import product


def encode(value):
    """The code symbol of Table III for a value from 0 to 15."""
    d = [0] * 8  # d[1] to d[7] are the positions; d[0] is not used
    d[3], d[5], d[6], d[7] = [(value >> s) & 1 for s in (3, 2, 1, 0)]
    d[1] = (d[3] + d[5] + d[7]) % 2
    d[2] = (d[3] + d[6] + d[7]) % 2
    d[4] = (d[5] + d[6] + d[7]) % 2
    return d[1:]


def checking_number(row):
    """The position that the three checks point at, or 0."""
    d = [0, *row]
    first = (d[1] + d[3] + d[5] + d[7]) % 2
    second = (d[2] + d[3] + d[6] + d[7]) % 2
    third = (d[4] + d[5] + d[6] + d[7]) % 2
    return 4 * third + 2 * second + first


def repair(row):
    """Flip the digit that the checking number points at."""
    row = list(row)
    where = checking_number(row)
    if where:
        row[where - 1] ^= 1
    return row


def value(row):
    """The number in positions 3, 5, 6 and 7."""
    return 8 * row[2] + 4 * row[4] + 2 * row[5] + row[6]


def cycles(top):
    """Rows 2, 4, 5 and 6 of May's Table 2 for the periods 1 to top."""
    points, total, stable, basic = {}, {}, {1: 1}, {1: 1}
    for k in range(1, top + 1):
        smaller = sum(points[d] for d in range(1, k) if k % d == 0)
        points[k] = 2**k - smaller
        total[k] = points[k] // k
        if k > 1:
            harmonics = stable[k // 2] if k % 2 == 0 else 0
            basic[k] = (total[k] - harmonics) // 2
            stable[k] = basic[k] + harmonics
    return points, total, stable, basic


if __name__ == "__main__":
    code = [encode(v) for v in range(16)]
    print("symbol for 12:", "".join(map(str, code[12])))
    print("one error :", value(repair([0, 1, 1, 1, 0, 0, 0])))
    print("two errors:", value(repair([0, 1, 0, 1, 0, 0, 0])))
    rows = [list(r) for r in product((0, 1), repeat=7)]
    print("rows that repair to a code symbol:",
          sum(repair(r) in code for r in rows), "of", len(rows))
    for name, row in zip(("row 2", "row 4", "row 5", "row 6"), cycles(12)):
        print(name, *[row[k] for k in range(1, 13)])
```

```text
symbol for 12: 0111100
one error : 12
two errors: 2
rows that repair to a code symbol: 128 of 128
row 2 2 2 6 12 30 54 126 240 504 990 2046 4020
row 4 2 1 2 3 6 9 18 30 56 99 186 335
row 5 1 1 1 2 3 5 9 16 28 51 93 170
row 6 1 0 1 1 3 4 9 14 28 48 93 165
```

The line "128 of 128" is problem 6: every row of seven digits is repaired to some code symbol, whether that is the one that was sent or not.

**Your turn.** Write a function `settles(a)` that runs May's rule for 20,000 steps from 0.5 and then returns how many different values the next 64 steps take, rounded to four decimals. Print the result for a = 2.707, 3.2, 3.5, 3.55, 3.566 and 3.9, and compare with problem 16.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
"""Paper lab 5: how many values May's rule settles into."""


def settles(a, wait=20_000, look=64):
    """Run the rule, then count the different values it takes."""
    x = 0.5
    for _ in range(wait):
        x = a * x * (1 - x)
    seen = set()
    for _ in range(look):
        x = a * x * (1 - x)
        seen.add(round(x, 4))
    return len(seen)


if __name__ == "__main__":
    for a in (2.707, 3.2, 3.5, 3.55, 3.566, 3.9):
        print(a, settles(a))
```

```text
2.707 1
3.2 2
3.5 4
3.55 8
3.566 16
3.9 64
```

The values 3.55 and 3.566 lie in the windows of problem 16: between 3.5441 and 3.5644, and just above 3.5644. For 3.9 the count is 64 only because the function looks at 64 steps.

</details>
