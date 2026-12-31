---
title: "Paper Lab 17: Fourier Analysis. Cooley and Tukey 1965, and Shannon 1949"
description: "Two short papers without which no phone would work. In 1965 James Cooley and John Tukey show in five pages how to turn a list into its waves with a hundredth of the work. In 1949 Claude Shannon asks how much can be said through a wire that hisses. His answer is a drawing of balls in a space with thousands of dimensions. You repeat both by hand, find a wrong digit that has stood in a famous table since 1965, repair a formula of Shannon's, and then put the two together in an old telephone line."
kind: practice
level: Advanced
time: 12 h
math: true
prereqs:
  - /math/fourier-analysis/mixed-practice/
next:
  - /math/complex-analysis/differentiating-a-complex-function/
---

A phone lies on the table and fetches a film out of the air. Two questions have to be answered for that, and each has its paper.

The first: the film arrives as hundreds of waves at once, and the phone must take them apart, again and again, without a pause. *How does one do so much arithmetic in no time?* The second: the air is full of noise. *How much can be understood at all, however clever the phone may be?*

The two papers never mention each other. One is about saving work. The other is about a limit that no work can shift. But they look at the same thing, a list of N numbers, and both of them see it as you have learned to see it in this stage. A list is one thing that can be described in two ways, by its values and by its waves. Shannon says it in one sentence that you will meet in Part 7: going from one description to the other is "essentially a rotation". Cooley and Tukey show how to turn cheaply. And in Part 12 you will see an old telephone wire that needs both.

Cooley and Tukey are Parts 1 to 6. Shannon is Parts 7 to 11. The two halves do not need each other, only Part 12 needs both. Take two sittings for each paper. You need a pocket calculator with a key for logarithms, and squared paper.

## The papers

- James W. Cooley and John W. Tukey, "An Algorithm for the Machine Calculation of Complex Fourier Series", Mathematics of Computation, volume 19, 1965, pages 297 to 301.
- Claude E. Shannon, "Communication in the Presence of Noise", Proceedings of the I.R.E., volume 37, January 1949, pages 10 to 21.

The first has four pages and a table. The second has twelve. You have already read its first theorem in [lesson 6.4](/math/trigonometry/sine-waves/), the one about 2W values in a second. Here we go on where that lesson stopped.

The letters of Cooley and Tukey:

- **N** is the number of values. **A(k)** are the given numbers, with k = 0, 1, …, N − 1, and **X(j)** are the wanted ones, with j = 0, 1, …, N − 1.
- **W** is the turn by one N-th of the circle, $$W = e^{2\pi i/N}$$.
- $$r_1, r_2, \dots, r_m$$ are the factors of N.
- **T** is the total number of operations.

The letters of Shannon:

- **W** is something else here, the width of the band in hertz. **T** is something else too, the time of the message in seconds. That is the price for reading two papers in one lab. In Parts 7 to 12, W and T are Shannon's.
- **P** is the mean power of the signal, and **N** the mean power of the noise. So here N is no longer a number of values.
- **C** is the capacity, in binary digits per second. **M** is the number of different messages.

## The question

*What did the machines do before 1965?* They could calculate Fourier series, and they did it by the formula. With 8,192 values that took the better part of an hour, on one of the fastest computers of the time. Every engineer knew the formula. Every engineer knew how long it took. Why did it take so long until somebody saw that nearly all of the work was done several times over?

*And what did engineers believe before 1949?* That noise forces a bargain. If you want fewer errors, you must speak more slowly, and if you want no errors, you must stop speaking. It sounds like common sense. Shannon proved that it is wrong, and he did it with codes that he did not know.

## Part 1: What is to be calculated

The first page of Cooley and Tukey gives the task in two lines. For j = 0, 1, …, N − 1 one wants

$$X(j)=\sum_{k=0}^{N-1}A(k)\,W^{jk} \tag{1}$$

$$W=e^{2\pi i/N} \tag{2}$$

Look at it twice. In [lesson 17.8](/math/fourier-analysis/the-discrete-and-the-fast-fourier-transform/) the hand of the clock turned the other way, with a minus in the exponent, because we asked a list of values for its waves. Here the numbers A(k) are "the given Fourier coefficients". The waves are known, and X(j) is the value at the place j. So (1) is the *way back*. For the work it makes no difference, as you will show at once.

Then they say how they count:

> A straightforward calculation using (1) would require $$N^2$$ operations where "operation" means, as it will throughout this note, a complex multiplication followed by a complex addition.

**1.** Four given waves: A(0) = 3, A(1) = 1, A(2) = 0, A(3) = 2.

- (a) What is W for N = 4? Calculate the four values X(0) to X(3) with (1).
- (b) The authors would book 16 operations for that. How many of your 16 multiplications were real ones, with a factor other than 1, −1, i and −i? What does this say about their unit?
- (c) Somebody has only a program for (1) and needs the opposite direction, $$A(k)=\tfrac1N\sum_j X(j)\,W^{-jk}$$. Let the program run on your list X, and divide by 4. What comes out? How do you get A from it?
- (d) Why does this work for every N?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) W is a quarter turn, **W = i**. So the factors for j = 1 are 1, i, −1, −i. For j = 2 they are 1, −1, 1, −1, and for j = 3 they are 1, −i, −1, i.

- X(0) = 3 + 1 + 0 + 2 = **6**
- X(1) = 3 + i − 0 − 2i = **3 − i**
- X(2) = 3 − 1 + 0 − 2 = **0**
- X(3) = 3 − i − 0 + 2i = **3 + i**

(b) **None.** With N = 4 the hand stands only at 12, 3, 6 and 9 o'clock, and multiplying by i only swaps two numbers and changes one sign. So "operation" is not a measure of time. It is a tally stroke, one for each term of a sum. This makes the counting easy, and it is fair as long as one compares like with like. But a program can be much better than its number of strokes, and in Part 5 you will see that in the authors' own table.

(c) The program gives

- 6 + (3 − i) + 0 + (3 + i) = 12
- 6 + i(3 − i) − 0 − i(3 + i) = 6 + 3i + 1 − 3i + 1 = 8
- 6 − (3 − i) + 0 − (3 + i) = 0
- 6 − i(3 − i) − 0 + i(3 + i) = 6 − 3i − 1 + 3i − 1 = 4

Divided by 4 that is 3, 2, 0, 1. The wanted list was 3, 1, 0, 2. So the first number is right, and **the others stand in the opposite order**. Read the list backwards from its second place on.

(d) Turning by +k steps instead of −k is the same as turning by −(N − k), because $$W^N=1$$. What the program puts into place k therefore belongs to place N − k. *One program serves for both directions.* That is why nobody in this field worries much about the sign in the exponent. But one has to know which sign a program uses, or a song runs backwards.

**Check.** The energy, as in lesson 17.8: the sum of the squares of the sizes of X is 36 + 10 + 0 + 10 = 56, and 4 times the sum for A is 4 · (9 + 1 + 0 + 4) = 56 ✓.

**Answer:** (a) W = i, and X = 6, 3 − i, 0, 3 + i; (b) none, so an "operation" is a tally stroke and no measure of time; (c) 3, 2, 0, 1, and one has to read it backwards from the second place on; (d) because a turn by −k steps is a turn by N − k steps

</details>

## Part 2: Two digits

Now the idea. Suppose that N is a product, N = r₁r₂. Then each number from 0 to N − 1 can be written with *two digits*, just as 47 is 4 tens and 7 ones. The authors write both numbers in this way, but with different bases:

$$\begin{aligned} j&=j_1r_1+j_0 \\[4pt] k&=k_1r_2+k_0 \end{aligned} \tag{3}$$

Here j₀ runs from 0 to r₁ − 1, and k₀ runs from 0 to r₂ − 1. Think of the given numbers as a tray with r₁ rows and r₂ columns. The digit k₁ says in which row a number lies, and k₀ in which column.

{% include figure.html name="lab17-digits" caption="N = 6 with r₁ = 2 and r₂ = 3. The six given numbers lie in two rows. First the two numbers of each column are combined, then the three of each row." %}

With this, $$W^{jk}$$ becomes $$W^{jk_1r_2}\,W^{jk_0}$$. And now comes the line on which the whole paper rests. It has the number (5), and the authors give no reason for it. They write "Since", and then

$$W^{jk_1r_2}=W^{j_0k_1r_2} \tag{5}$$

**2.** Fill the gap behind the word "Since".

- (a) Prove (5). Put (3) in for j and look for a whole turn.
- (b) Say in words what (5) means for the inner sum, the one over k₁.
- (c) The new list is $$A_1(j_0,k_0)=\sum_{k_1}A(k_1,k_0)\,W^{j_0k_1r_2}$$, their (6). How many numbers does it have, and how many operations does each one cost? Do the same for the second step, their (7), and derive (8): T = N(r₁ + r₂).
- (d) For N = 1,000 = 25 · 40 compare T with N².

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$jk_1r_2=(j_1r_1+j_0)\,k_1r_2=j_1k_1\,r_1r_2+j_0k_1r_2$$. The first part is j₁k₁ times N. And $$W^{N}=1$$, so it is a number of whole turns, and **whole turns are invisible**. What remains is $$W^{j_0k_1r_2}$$.

(b) The inner sum wants to know j only up to j₀, the last digit. *It is the same for all j with the same last digit.* So it has to be done only once for all of them. That is where the work was thrown away: the plain formula calculates each of these inner sums r₂ times.

(c) A₁ has one number for each pair (j₀, k₀), that is r₁ · r₂ = N numbers. Each is a sum of r₁ terms. That makes **N r₁** operations. In the second step there are N numbers X, each a sum of r₂ terms, **N r₂** operations. Together N(r₁ + r₂).

(d) 1,000 · (25 + 40) = **65,000** against 1,000,000. That is 15 times less, and nothing has been left out or rounded.

**Check.** The two extremes. With r₁ = 1 and r₂ = N nothing is split, and T = N(1 + N). That is N² and N strokes more, for a first step that does nothing ✓.

**Answer:** (a) the first part of the exponent is j₁k₁N, a number of whole turns; (b) the inner sum needs only the last digit of j, so it is done once and used r₂ times; (c) N numbers with r₁ operations each, then N numbers with r₂ operations each; (d) 65,000 against 1,000,000, about 15 times less

</details>

**3.** Do it once with N = 6 = 2 · 3, as in the picture. The given numbers are A = 1, 2, 3, 3, 2, 1. So the upper row of the tray holds 1, 2, 3 and the lower row 3, 2, 1. Now W is a sixth of a turn, $$W=\tfrac12+\tfrac{\sqrt3}{2}i$$.

- (a) First step. For each column, j₀ = 0 wants the sum of its two numbers, and j₀ = 1 wants their difference. Why the difference? Write down the six numbers $$A_1$$.
- (b) Second step: $$X(j)=\sum_{k_0}A_1(j_0,k_0)\,W^{jk_0}$$. Calculate all six. For which j do you need the upper row of A₁, for which the lower?
- (c) Three of the six values are 0. Two of them you could have seen in (a), without any calculation. How?
- (d) Compare the number of operations with N².

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The factor is $$W^{j_0k_1r_2}=W^{3j_0k_1}$$, and W³ is half a turn, −1. For j₀ = 1 the lower number therefore gets the factor −1.

| column k₀ | 0 | 1 | 2 |
| --- | --- | --- | --- |
| j₀ = 0, sum | 4 | 4 | 4 |
| j₀ = 1, difference | −2 | 0 | 2 |

(b) j = 2j₁ + j₀. So j₀ = 0 belongs to the even j, and they take the upper row. The odd ones take the lower row.

- X(0) = 4 + 4 + 4 = **12**
- X(2) = 4 + 4W² + 4W⁴ = **0**, and in the same way X(4) = 4 + 4W⁴ + 4W⁸ = **0**. Three equal arrows with a third of a turn between them cancel.
- X(1) = −2 + 0 + 2W² = −2 + 2(−½ + 0.866i) = **−3 + 1.732i**
- X(3) = −2 + 2W⁶ = −2 + 2 = **0**
- X(5) = −2 + 2W¹⁰ = −2 + 2W⁴ = **−3 − 1.732i**

(c) The upper row is 4, 4, 4. A list of three equal numbers holds only the wave 0. So all even j except 0 must vanish. In the given list this means A(k) + A(k + 3) = 4 for each k: *the second half fills up what the first half lacks.* It is the rule "second half upside down" of [lesson 17.1](/math/fourier-analysis/building-a-function-from-waves/), up to a constant. The third zero, X(3), is the alternating sum 1 − 2 + 3 − 3 + 2 − 1.

(d) 6 · (2 + 3) = **30** against 36. With six numbers there is hardly anything to gain. The gain grows with N.

**Check.** The squares: 144 + 12 + 12 = 168, and 6 · (1 + 4 + 9 + 9 + 4 + 1) = 6 · 28 = 168 ✓.

**Answer:** (a) W³ = −1; A₁ = 4, 4, 4 and −2, 0, 2; (b) X = 12, −3 + 1.732i, 0, 0, 0, −3 − 1.732i, the even j take the sums and the odd j the differences; (c) the three sums are equal, so the waves 2 and 4 are absent; (d) 30 against 36

</details>

You may have met this trick under another name. In lesson 17.8 two people looked in turn, Even and Odd. That is the case r₁ = N/2 and r₂ = 2. Cooley and Tukey allow any factors, and then they ask which ones are best.

## Part 3: Which factors? A wrong digit

What works once works again. The first step is itself a set of small transforms, and each can be split in the same way. If N = r₁r₂…$$r_{m}$$, then

$$T=N\,(r_1+r_2+\dots+r_m) \tag{9}$$

The product of the factors is fixed, and we want their sum to be small. For this the authors have one sentence:

> If $$r_j=s_jt_j$$ with $$s_j,t_j>1$$, then $$s_j+t_j<r_j$$ unless $$s_j=t_j=2$$, when $$s_j+t_j=r_j$$.

**4.** One sentence, and much follows from it.

- (a) Prove it. *Hint:* multiply out (s − 1)(t − 1).
- (b) What follows for the best way to split N? For which N does the whole idea bring nothing?
- (c) Calculate T for N = 1,024 with the factors 1,024 alone, with 32 · 32, with 4⁵ and with 2¹⁰.
- (d) On the first page they promise "less than $$2N\log_2N$$ operations". With factors of 2, formula (9) gives exactly 2N log₂ N, and not less. Is the word "less" wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) (s − 1)(t − 1) = st − s − t + 1. If s and t are whole numbers above 1, the left side is at least 1. So st − s − t ≥ 0, that is **s + t ≤ st**. Equality needs (s − 1)(t − 1) = 1, and for whole numbers that means s = t = 2.

(b) Each split makes the sum smaller, or leaves it as it is. So **split until only primes are left**, and it does not matter whether two factors 2 are joined to a 4. For a prime N there is nothing to split, and the method brings **nothing**. (There are other tricks for primes. They came later.)

(c) In units of N:

| factors | sum | T |
| --- | --- | --- |
| 1,024 | 1,024 | 1,048,576 |
| 32 · 32 | 64 | 65,536 |
| 4 · 4 · 4 · 4 · 4 | 20 | 20,480 |
| ten times 2 | 20 | 20,480 |

(d) No, but it needs a second thought. In a sum with two terms, the first one always has the factor $$W^0=1$$. So at least half of the counted multiplications are not there at all. The authors count them, because their unit is "a complex multiplication followed by a complex addition", but they know that a real program leaves them out. **2N log₂ N is a safe upper bound, and the truth lies below half of it.** For a promise on the first page this is the right side to err on.

**Check.** For (a), the smallest other case: 2 · 3 = 6 and 2 + 3 = 5 ✓. For (c): 1,024 · 20 = 2 · 1,024 · 10 ✓.

**Answer:** (a) (s − 1)(t − 1) ≥ 1 gives s + t ≤ st, and equality only for s = t = 2; (b) split down to the primes, and for a prime N there is no gain; (c) 1,048,576, then 65,536, 20,480 and 20,480; (d) it is right: half of the counted multiplications are by 1

</details>

If all factors are equal to r, there are $$\log_r N$$ of them, and $$T=rN\log_r N$$ operations. Compared with N log₂ N this is the ratio r/log₂ r. The authors print a small table on page 299:

| r | r/log₂ r, as printed |
| --- | --- |
| 2 | 2.00 |
| 3 | 1.88 |
| 4 | 2.00 |
| 5 | 2.15 |
| 6 | 2.31 |
| 7 | 2.49 |
| 8 | 2.67 |
| 9 | 2.82 |
| 10 | 3.01 |

And they say about it:

> The use of $$r_j=3$$ is formally most efficient, but the gain is only about 6% over the use of 2 or 4, which have other advantages. If necessary, the use of $$r_j$$ up to 10 can increase the number of computations by no more than 50%.

**5.** Take your calculator, and trust nobody. The key ln is enough, because log₂ r = ln r/ln 2.

- (a) Calculate the whole table yourself, with three digits after the point. Which of the printed values are wrong?
- (b) What do the wrong ones have in common? Set up a suspicion: *one* number was wrong, and it was used three times. Which number, and what value did it have? Get it from each of the three values, with the limits that rounding leaves.
- (c) How large is the gain with r = 3 really? Is "no more than 50%" right?
- (d) Would the mistake have changed anything that the authors did?
- (e) If r did not have to be a whole number, which r would be the best, and how good would it be?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 2.000, **1.893**, 2.000, 2.153, **2.321**, 2.493, 2.667, **2.839**, 3.010. So 1.88, 2.31 and 2.82 are wrong. Rounded they should be 1.89, 2.32 and 2.84.

(b) They belong to 3, 6 and 9, the ones with a factor of 3. For all three one needs log₂ 3, and for the others one does not. So look at which value of log₂ 3 would give the printed numbers:

| r | log₂ r is | log₂ 3 then lies between |
| --- | --- | --- |
| 3 | log₂ 3 | 3/1.885 and 3/1.875, that is 1.592 and 1.600 |
| 6 | 1 + log₂ 3 | 1.592 and 1.603 |
| 9 | 2 log₂ 3 | 1.593 and 1.599 |

All three agree. The true value is log₂ 3 = 1.585. **With 1.595 instead, all three printed numbers come out exactly**: 1.881, 2.312 and 2.821. One digit was misread or miswritten, a 9 in place of an 8. We cannot prove that it happened like this, but no other single slip explains three errors at once so well.

(c) 1.893/2 = 0.946, so with 3 one saves **5.4 %** of the operations. With their 1.88 it would be 6.0 %. Seen from the other side, 2 needs 5.7 % more than 3, and with 1.88 it would be 6.4 %. So "about 6%" survives, but only just. And 3.010/2 = 1.505: "no more than 50%" is exceeded by half a per cent. That one is only rounding.

(d) **No.** The conclusion was that 3 is hardly better than 2, and with the right number it is even less so. They took r = 2 because a machine that stores numbers in binary digits finds each place by looking at single bits, as we shall see. *A wrong digit in a table is harmless exactly when the argument does not lean on it.* This is worth checking each time, and it is the reason why one finds such slips mostly in places that nobody needs.

(e) Up to a constant the ratio is r/ln r. Its slope is $$\dfrac{\ln r-1}{(\ln r)^2}$$, and that is 0 for ln r = 1, so for **r = e = 2.718**. The ratio there is e · ln 2 = **1.884**. So 3 comes within half a per cent of the best that is thinkable, and 2 and 4 are equally far from it on both sides.

**Check.** Nine is three times three, so the ratio for 9 must be exactly 9/(2 · 1.585) = 1.5 times the one for 3: 1.5 · 1.893 = 2.839 ✓. The printed values pass this test too, 1.5 · 1.88 = 2.82. A test within a table does not find an error that all its entries share.

**Answer:** (a) 1.88, 2.31 and 2.82 should be 1.89, 2.32 and 2.84; (b) all three need log₂ 3, and with 1.595 in place of 1.585 the printed values come out; (c) 5.4 % fewer operations, and the 50 % are 50.5 %; (d) no, they chose r = 2 for other reasons; (e) r = e, with the ratio 1.884

</details>

## Part 4: Eight numbers by hand

For r = 2 the two digits become many digits, all of them 0 or 1. With N = 8 one writes k = 4k₂ + 2k₁ + k₀, and j in the same way. The binary digits of a number are the authors' way of finding a place in the store. In the first step the digit k₂ goes away, and j₀ takes its place. In the second step k₁ goes, and j₁ comes. In the third k₀ goes, and j₂ comes.

Their equation (20) says what happens to the numbers. It looks terrible, with its nine indices. But read it slowly, and it says only this:

> *Take two numbers whose places differ in one binary digit. Multiply the second by a turn. Then the sum goes to the first place, the difference to the second.*

{% include figure.html name="lab17-steps" caption="The three steps for N = 8. In step 1 the partners are 4 places apart, in step 2 they are 2 apart, in step 3 they are neighbours." %}

The turn depends on the digits of j that are already there. For N = 8, with $$W=e^{2\pi i/8}=0.7071\,(1+i)$$, there are only a few:

| step | pairs of places | turn |
| --- | --- | --- |
| 1 | 0–4, 1–5, 2–6, 3–7 | 1 |
| 2 | 0–2, 1–3 | 1 |
| 2 | 4–6, 5–7 | i |
| 3 | 0–1 | 1 |
| 3 | 2–3 | i |
| 3 | 4–5 | W |
| 3 | 6–7 | iW |

Here is a whole calculation. The given numbers are A = 4, 2, 1, 0, 0, 0, 1, 2. Go through it with a pencil, line by line, until each number is where you expect it.

| place | A | step 1 | step 2 | step 3 |
| --- | --- | --- | --- | --- |
| 0 | 4 | 4 | 6 | 10 |
| 1 | 2 | 2 | 4 | 2 |
| 2 | 1 | 2 | 2 | 2 |
| 3 | 0 | 2 | 0 | 2 |
| 4 | 0 | 4 | 4 | 6.83 |
| 5 | 0 | 2 | 2 − 2i | 1.17 |
| 6 | 1 | 0 | 4 | 1.17 |
| 7 | 2 | −2 | 2 + 2i | 6.83 |

One place in detail. In step 3 the places 4 and 5 hold 4 and 2 − 2i. The turn is W, and W(2 − 2i) = 0.7071 · 2 · (1 + i)(1 − i) = 0.7071 · 4 = 2.83. So the places get 4 + 2.83 = 6.83 and 4 − 2.83 = 1.17.

Now, where is X(3)? Not in place 3. In each step a digit of k was taken from the left, and a digit of j was put there, the lowest one first. So the digits of j stand in the store from back to front. A binary digit is a bit, and today this order is called **bit reversal**. The authors say it at the end of a sentence:

> … in such an order that the index of an X must have its binary bits put in reverse order to yield its index in the array $$A_m$$.

3 is 011 in binary. Backwards that is 110, and this is 6. In place 6 stands 1.17, so X(3) = 1.17. Read in this way, the store holds X = 10, 6.83, 2, 1.17, 2, 1.17, 2, 6.83.

You can see that this is right without any program. The given numbers say that there is a constant 4, the waves 1 and 7 with the size 2 each, and the waves 2 and 6 with the size 1 each. The waves 1 and 7 turn against each other, and together they are a cosine. So

$$X(j)=4+4\cos(45^\circ j)+2\cos(90^\circ j)$$

For j = 0 this is 10, for j = 1 it is 4 + 2.83 + 0, for j = 4 it is 4 − 4 + 2 = 2.

**6.** Your turn. The given numbers are simply A(k) = k, that is 0, 1, 2, 3, 4, 5, 6, 7.

- (a) Do the three steps in a table like the one above.
- (b) Put the results into the right order.
- (c) All given numbers are real. What does this say about X(1) and X(7)? In which places of the store do such partners stand?
- (d) Find two checks, and do them.
- (e) Now N = 16. In which place does X(3) stand at the end, and in which X(6)?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) In step 1 the partners differ by 4, so each difference is −4.

| place | A | step 1 | step 2 | step 3 |
| --- | --- | --- | --- | --- |
| 0 | 0 | 4 | 12 | 28 |
| 1 | 1 | 6 | 16 | −4 |
| 2 | 2 | 8 | −4 | −4 − 4i |
| 3 | 3 | 10 | −4 | −4 + 4i |
| 4 | 4 | −4 | −4 − 4i | −4 − 9.66i |
| 5 | 5 | −4 | −4 − 4i | −4 + 1.66i |
| 6 | 6 | −4 | −4 + 4i | −4 − 1.66i |
| 7 | 7 | −4 | −4 + 4i | −4 + 9.66i |

In step 2 the places 4 and 6 both hold −4, and the turn is i: −4 + i(−4) and −4 − i(−4). In step 3 the places 4 and 5 both hold −4 − 4i. The turn W gives 0.7071(1 + i)(−4)(1 + i) = −2.828 · 2i = −5.66i. So the results are −4 − 9.66i and −4 + 1.66i.

(b) The places 0, 4, 2, 6, 1, 5, 3, 7 hold X(0) to X(7):

- X(0) = **28**, X(4) = **−4**
- X(1) = **−4 − 9.66i**, X(7) = **−4 + 9.66i**
- X(2) = **−4 − 4i**, X(6) = **−4 + 4i**
- X(3) = **−4 − 1.66i**, X(5) = **−4 + 1.66i**

(c) They are mirror images: the same real part, and opposite imaginary parts. That is so for each pair X(j) and X(8 − j), because the turns by j and by −j steps are mirror images. In the store X(1) and X(7) stand in the places 4 and 7, X(2) and X(6) in 2 and 3, X(3) and X(5) in 6 and 5. Whoever has only real numbers can leave out half of the work.

(d) X(0) must be the plain sum, 0 + 1 + … + 7 = 28 ✓. The mean of all X must be A(0), since the turns cancel for all other k: 28 − 4 + 6 · (−4) = 0 in the real parts, and the imaginary parts cancel in pairs. So the mean is 0 = A(0) ✓. *Such checks cost one line and find most slips.*

(e) 3 is 0011, backwards 1100, which is **12**. And 6 is 0110, backwards 0110: X(6) stands in **place 6**, where it belongs.

**Check.** The squares: 784 + 16 + 2(16 + 93.3) + 2(16 + 16) + 2(16 + 2.7) = 1,120, and 8 · (0 + 1 + 4 + 9 + 16 + 25 + 36 + 49) = 8 · 140 = 1,120 ✓.

**Answer:** (a) see the table; (b) 28, −4 − 9.66i, −4 − 4i, −4 − 1.66i, −4, −4 + 1.66i, −4 + 4i, −4 + 9.66i; (c) they are mirror images, in the places 4 and 7; (d) X(0) is the sum of all A, and the mean of all X is A(0); (e) in place 12, and in place 6

</details>

## Part 5: In its own place, and the clock of 1965

> It can be seen in (20) that only the two storage locations with indices having 0 and 1 in the $$2^{m-l}$$ bit position are involved in the computation. Parallel computation is permitted since the operation described by (20) can be carried out with all values of $$j_0,\dots,j_{l-2}$$, and $$k_0,\dots,k_{m-l-1}$$ simultaneously.

Two sentences, and each of them made history. The first is about storage. Two numbers go in, two come out, and nobody else needs the old ones. So the new ones can be written over them. The whole calculation takes place in the list itself. The second one says that all pairs of a step can be worked at the same time, if one has enough workers. Today's graphics cards live on such sentences.

**7.** An IBM 7094 had a store of 32,768 numbers. A complex number takes two of them.

- (a) How many of its places does a list of $$2^{13}$$ complex numbers fill? How many does one of $$2^{14}$$ fill?
- (b) Suppose the program wrote each step into a new list, and used only two lists in turn. What would be the longest list then?
- (c) The table of the authors ends at $$2^{13}$$. Give a reason.
- (d) At the end the results stand in the wrong order. Can one put them into the right order without a second list?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 2 · 8,192 = 16,384 places, which is **half of the store**. The next list takes 2 · 16,384 = 32,768 places, **all of it**.

(b) Two lists of $$2^{13}$$ would fill everything, and there would be no room for the program itself. So only $$2^{12}$$ = **4,096** numbers. *The trick with the storage is worth one doubling.*

(c) With $$2^{14}$$ numbers the list fills the store to the last place, and the program and the turns have to stand somewhere too. So $$2^{13}$$ was **the longest list that fits**. This is our guess. The authors do not say so.

(d) Yes. Turning the digits round twice gives the old number again. So the places come in pairs, 1 and 4, 3 and 6, or they are their own partners, like 0, 2, 5 and 7. **One swaps the two numbers of each pair**, and that needs room for a single number.

**Check.** For N = 8: 001 and 100, 011 and 110 are the pairs, and 000, 010, 101, 111 read the same from both sides ✓.

**Answer:** (a) half of the store, and all of it; (b) 4,096 numbers; (c) a list of 2¹⁴ would leave no room for the program; (d) yes, by swapping pairs

</details>

The paper ends with a table that is easily overlooked. The program calculates sums in three dimensions, boxes with $$2^a\times2^b\times2^c$$ points. A box with a = 12, b = c = 0 is a plain list. The last column gives minutes:

| a, b, c | points | minutes |
| --- | --- | --- |
| 4, 4, 3 | 2,048 | .02 |
| 11, 0, 0 | 2,048 | .02 |
| 4, 4, 4 | 4,096 | .04 |
| 12, 0, 0 | 4,096 | .07 |
| 5, 4, 4 | 8,192 | .10 |
| 5, 5, 3 | 8,192 | .12 |
| 13, 0, 0 | 8,192 | .13 |

**8.** Seven numbers, and a lot can be read from them.

- (a) How many operations does (9) give for $$2^{13}$$ points with factors of 2? Does it matter whether they form a list or a box?
- (b) How long did one operation take, by the last line?
- (c) How long would the plain formula have taken for the same list, on the same machine?
- (d) The box with 4, 4, 4 takes hardly more than half the time of the list with the same number of points. By (a) that should not be. What do the operations hide? *Hint:* Problem 1 (b), and the table of turns in Part 4.
- (e) The time .04 can be anything between .035 and .045. How sure is the ratio in (d)?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) T = 2 · 8,192 · 13 = **212,992**. For a box one transforms along each side in turn, and the factors of all three sides are only strung together: 5 + 4 + 4 = 13 steps. So it does not matter.

(b) .13 minutes are 7.8 seconds. 7.8/212,992 = **37 millionths of a second**.

(c) 8,192² = 67,108,864 operations. With 37 millionths of a second each that makes 2,460 seconds, or **41 minutes** instead of 8 seconds. (Really it was still longer. In the fast way most of the counted multiplications are by 1 and cost nothing, as (d) will show. In the plain formula hardly any are.) The factor is N/(2 log₂ N) = 8,192/26 = 315. *From a tea break to a sip.*

{% include figure.html name="lab17-clock" caption="The seven times of the paper, and what the plain formula would have needed at the same speed. Both axes grow by factors." %}

(d) The turns. In a transform of 16 points most of them are 1, i, −1 or −i, and a program can do without a real multiplication there. In the later steps of a long list nearly each pair has a turn of its own. Count the pairs with a *real* turn. In the steps 1 and 2 there are none. In step 3 it is half of the pairs, as the table of Part 4 shows, in step 4 three quarters, in step 5 seven eighths, and so on. Each step has N/2 pairs. So a side with 4 steps needs (½ + ¾) · N/2 = 0.625 N multiplications, and three such sides need **1.875 N**. The list with 12 steps needs (½ + ¾ + … + 1,023/1,024) · N/2 = **4.5 N**. That is 2.4 times as many. Additions and bookkeeping are the same for both, and so the times differ by less than that.

(e) The ratio .07/.04 lies between .065/.045 = 1.4 and .075/.035 = 2.1. So the box is certainly faster, but **how much faster is known only roughly**. Two digits after the point look exact, and here they are one digit that counts.

**Check.** For (d) with N = 8: ½ of 4 pairs are 2 real multiplications. In the table of turns they are the pairs 4–5 and 6–7 ✓. Sum for the 12 steps: ten steps from 3 to 12, each 1 minus something, and what is missing is ½ + ¼ + … = 0.999. So 9.0 · N/2 = 4.5 N ✓.

**Answer:** (a) 212,992, for a list and for a box; (b) 37 millionths of a second; (c) 41 minutes, 315 times as long; (d) most turns in short transforms are 1, i, −1, −i: 1.875 N real multiplications against 4.5 N; (e) between 1.4 and 2.1

</details>

The boxes in this table have a story. Richard Garwin, a physicist, sat in a meeting of President Kennedy's advisers in 1963 and saw Tukey jotting down formulas with Fourier sums. He asked what Tukey knew about calculating them, and what he heard sent him to IBM, where he looked for somebody who would write the program. It was for the spins in a crystal of helium-3, he told Cooley, and a crystal has three dimensions. "Later, I found out", Cooley wrote in 1987, "that he was far more interested in improving the ability to do remote seismic monitoring of nuclear explosions". A treaty against bomb tests needed somebody who could tell a test from an earthquake, out of long records from far away. The last sentence under page 297 thanks Garwin "for his essential role in communication and encouragement". Now you know what stands behind it.

## Part 6: An equation solved with waves

On page 300 the authors give one example for the use of their method. It has the number (23) and is an equation with neighbours:

$$aX(j+1)+bX(j)+cX(j-1)=F(j)$$

The list F is given, and X is wanted. Each unknown hangs on its two neighbours, so one cannot simply solve line after line. But a wave has a neighbour that is easy to know. In the wave $$W^{jk}$$ the next value is $$W^{(j+1)k}=W^k\cdot W^{jk}$$, *the same value, turned by* $$W^k$$. So for one single wave the left side is only a multiplication, by $$aW^k+b+cW^{-k}$$. First take F apart into its waves B(k), then divide each one by its own number:

$$A(k)=\frac{B(k)}{aW^k+b+cW^{-k}} \tag{25}$$

and then put the waves together again. You know this plan from the whole stage. *Ask what happens to one single wave.*

**9.** Four rooms of a mountain hut lie in a ring round the stairs. In room 0 stands a stove. Let X(j) say how many degrees warmer room j is than the air outside. For each degree of difference a room gives 1 unit of heat to a neighbour, and 1 unit to the air outside. When nothing changes any more, each room gives away as much as it gets:

$$3X(j)-X(j+1)-X(j-1)=F(j)$$

The stove gives 30 units, so F = 30, 0, 0, 0.

- (a) Where does the 3 come from? What are a, b and c?
- (b) Take F apart: $$B(k)=\tfrac14\sum_j F(j)W^{-jk}$$.
- (c) Calculate the four numbers $$aW^k+b+cW^{-k}$$, then A(k), and then X.
- (d) Test X in the equation. And test it with one thought about the whole hut.
- (e) In room 3 the formula speaks of X(4), and in room 0 of X(−1). What do the authors assume without saying it? When would it be wrong?
- (f) Wrap up the hut so well that no heat gets out. Then 3 becomes 2. What goes wrong in (25), and what does it mean for the rooms?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Room j loses X(j) − X(j + 1) to one neighbour, X(j) − X(j − 1) to the other, and X(j) to the outside. Together 3X(j) minus the two neighbours. So **a = c = −1 and b = 3**.

(b) Only F(0) is not 0, and its factor is 1. So B(k) = 30/4 = **7.5 for each k**. One stove is a push at one place, and a push contains all waves equally strongly.

(c) With W = i the number is 3 − iᵏ − i⁻ᵏ = 3 − 2 cos(90° · k), that is **1, 3, 5, 3**. Then A = 7.5, 2.5, 1.5, 2.5. And X(j) = 7.5 + 2.5iʲ + 1.5(−1)ʲ + 2.5i⁻ʲ gives

- X(0) = 7.5 + 2.5 + 1.5 + 2.5 = **14**
- X(1) = 7.5 − 1.5 = **6**, and X(3) = **6** as well
- X(2) = 7.5 − 2.5 + 1.5 − 2.5 = **4**

(d) Room 0: 3 · 14 − 6 − 6 = 30 ✓. Room 1: 3 · 6 − 4 − 14 = 0 ✓. Room 2: 3 · 4 − 6 − 6 = 0 ✓. The whole hut: what goes from room to room cancels, so the 30 units must all go out, one per degree. 14 + 6 + 4 + 6 = 30 ✓.

(e) They assume **X(4) = X(0) and X(−1) = X(3)**, a ring. The waves $$W^{jk}$$ know nothing else, since they come back to their beginning after N steps. *The tail bites the head*, as in [lesson 17.6](/math/fourier-analysis/convolution/). For rooms in a row, with a wall at each end, it would be wrong. The paper does not mention it. An expert of 1965 may have found it too plain to say. A reader who wants to use (25) must know it.

(f) The numbers become 2 − 2 cos(90° · k) = 0, 2, 4, 2. For k = 0 one has to **divide by 0**. That is no bad luck in the arithmetic. If no heat gets out, and the stove goes on, then the hut gets warmer and warmer, and there is no state in which nothing changes. A solution exists only if all F together are 0, for example with a stove in one room and a block of ice in another. And then the mean temperature stays open, because 0 · A(0) = 0 is true for each A(0). *A denominator of 0 always has a story. Look for it.*

**Check.** The largest denominator, 5, belongs to k = 2, the wave that goes up and down from room to room. It is damped most, and that is what heat does: it evens out quick changes first ✓.

**Answer:** (a) one unit for each neighbour and one for the outside; a = c = −1, b = 3; (b) 7.5 each; (c) 1, 3, 5, 3; A = 7.5, 2.5, 1.5, 2.5; X = 14, 6, 4, 6; (d) 42 − 12 = 30, and all four together give 30 units to the outside; (e) that the list closes to a ring, which is wrong for a row; (f) division by 0 for k = 0: without a loss the hut warms up for ever

</details>

With four rooms this is a detour, and for a single row of rooms it stays one: there one can remove the unknowns one after the other, with a few operations for each. The method pays as soon as the rooms fill a surface or a building. Then each unknown has four or six neighbours, the clean order of the row is lost, and the waves still work, one direction after the other.

## Part 7: A signal is one point

We change the paper, and the letters with it. From now on W is a band in hertz, T a time in seconds, P a power, and N the power of the noise.

Shannon has just shown that a signal with no frequency above W is known completely from 2W values in each second. In T seconds these are 2TW numbers. And then he does something that sounds like a joke:

> A set of three numbers x₁, x₂, x₃, regardless of their source, can always be thought of as co-ordinates of a point in three-dimensional space. Similarly, the 2TW evenly spaced samples of a signal can be thought of as co-ordinates of a point in a space of 2TW dimensions.

So a song is a *point*. Another song is another point. An hour of television with a band of 5 million hertz is a point in a space with 36 thousand million dimensions. What is gained by this? He says it in one of the best sentences of the paper:

> Essentially, we have replaced a complex entity (say, a television signal) in a simple environment (the signal requires only a plane for its representation as f(t)) by a simple entity (a point) in a complex environment (2TW dimensional space).

Now all of [Stage 12](/math/linear-algebra/) can be used. The length of the arrow from the origin to the point says how strong the signal is. Shannon derives

$$d^2=2WE=2WTP \tag{12}$$

with the energy E and the mean power P. In words: *the square of the length is the number of values times the mean square of one value.* And the distance between two points says how different two signals are. That will be the important one, because noise moves the point, and the receiver has to guess where it was before.

**10.** A signal lasts 1 second and has no frequency above 2 hertz. So four values are enough. Take two of them: f = 3, 1, −1, 1 and g = 2, 1, 0, −1.

- (a) How long is the arrow of f? How large are E and P? (Voltage into a resistance of 1 ohm, as in the paper.)
- (b) How far are f and g apart?
- (c) Now four new axes. u₀ = ½(1, 1, 1, 1), u₁ = (1, 0, −1, 0)/√2, u₂ = (0, 1, 0, −1)/√2, u₃ = ½(1, −1, 1, −1). Show that they have the length 1 and stand at right angles to each other. Which waves are they?
- (d) Find the co-ordinates of f and g on the new axes. Do the length and the distance change?
- (e) A filter removes the wave u₃. What becomes of g, and how far are the two signals apart afterwards? Can a filter that only removes or weakens waves ever move two signals further apart?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) d² = 9 + 1 + 1 + 1 = 12, so **d = 3.46**. With 2W = 4 and T = 1: E = 12/4 = **3** and P = **3**. It is the mean of the four squares.

(b) The difference is 1, 0, −1, 2. d² = 1 + 0 + 1 + 4 = 6, so **2.45**.

(c) Lengths: ¼ · 4 = 1, ½ · 2 = 1, and so on. Products: u₀ · u₁ = (1 − 1)/(2√2) = 0, u₁ · u₂ = 0 because they never have a value in the same place, u₀ · u₃ = ¼(1 − 1 + 1 − 1) = 0, and the others go in the same way. They are the constant, **the cosine and the sine with one swing in the second, and the fastest wave with two swings**.

(d) Each co-ordinate is a product with the axis.

| | u₀ | u₁ | u₂ | u₃ |
| --- | --- | --- | --- | --- |
| f | 2 | 2.83 | 0 | 0 |
| g | 1 | 1.41 | 1.41 | 1 |

Length of f: 4 + 8 = **12** again. Distance: 1 + 2 + 2 + 1 = **6** again. Nothing has happened to the points. Only the axes have been turned. In Shannon's words the new co-ordinates "are obtained by what is essentially a rotation of the original co-ordinate system". And on the new axes one sees at once what f is: a constant 1 and a cosine with the height 2.

(e) g loses its last co-ordinate and becomes 1, 1.41, 1.41, 0. In values that is **1.5, 1.5, −0.5, −0.5**. The distance is now √(1 + 2 + 2) = **2.24** instead of 2.45. *A filter is a shadow*: it leaves out co-ordinates, and the squares that remain can only be fewer. So it can **never** move two signals apart. (A filter that makes a wave stronger can. With the factor 2 for u₃ the distance would be √(1 + 2 + 2 + 4) = 3. But it makes the noise in this wave stronger by the same factor, so the receiver gains nothing.) What a filter has removed, no cleverness brings back.

**Check.** ½(1, 1, 1, 1) + (1, 0, −1, 0) + (0, 1, 0, −1) = 1.5, 1.5, −0.5, −0.5 ✓. And g without its share ½(1, −1, 1, −1) is 2 − ½, 1 + ½, 0 − ½, −1 + ½ ✓.

**Answer:** (a) 3.46; E = 3, P = 3; (b) 2.45; (c) the constant, one cosine, one sine, and the fastest wave; (d) f = (2, 2.83, 0, 0) and g = (1, 1.41, 1.41, 1), length and distance stay as they were; (e) g becomes 1.5, 1.5, −0.5, −0.5, the distance falls to 2.24, and a filter that only removes or weakens waves never moves signals apart

</details>

Here is the place where the two papers touch. "What is essentially a rotation" is exactly the sum (1) of Cooley and Tukey, up to a factor. Shannon turns the axes in his head. They tell a machine how to do it.

**11.** A song lasts 3 minutes, and its band goes up to 20,000 hertz.

- (a) How many dimensions does its space have?
- (b) A machine does a thousand million operations a second. How long does it need for the rotation, by the plain formula and by Cooley and Tukey?
- (c) Shannon did not need any of this for his paper. Why not?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 2TW = 2 · 180 · 20,000 = **7.2 million**.

(b) Plain: (7.2 · 10⁶)² = 5.2 · 10¹³ operations, that is 52,000 seconds or **14 hours**. With 2N log₂ N and log₂ of 7.2 million = 22.8 it is 3.3 · 10⁸ operations, **a third of a second**.

(c) He asks what is *possible*, and for that it is enough that the rotation exists. Lengths and distances stay the same, so everything that he proves with the values is true for the waves as well. *Knowing that something can be done and doing it are two kinds of work.* The second one took sixteen years more.

**Check.** 5.2 · 10¹³/3.3 · 10⁸ = 158,000, and N/(2 log₂ N) = 7.2 · 10⁶/45.6 = 158,000 ✓.

**Answer:** (a) 7.2 million; (b) 14 hours against a third of a second; (c) he only needs that lengths and distances do not change

</details>

A space with many dimensions gives a freedom that a receiver would like to have: one can pack one number into several, or several into one. Shannon shows both. For the second he takes a trick of Cantor's. Two numbers x = .a₁a₂a₃… and y = .b₁b₂b₃… become one, by taking digits in turn:

$$z=.a_1b_1a_2b_2a_3b_3\dots \tag{15}$$

**12.** Try it, first without noise and then with it.

- (a) Put x = .3141 and y = .2718 into one number z. How does the receiver get them back?
- (b) z arrives a little wrong: .33000000 instead of .32999999. What does the receiver read for x?
- (c) "Thus there is a one-to-one correspondence between the points of a square and the points of a line", he writes. Take the point x = .2, y = .3. It has more than one z. Why?
- (d) Now the opposite way. A line of the length L goes back and forth through a square with the side 1, as in the picture, and the message is a place on the line. The noise moves the point by up to 0.01. How many strands can the line have, and how long is it? What is gained?
- (e) Then one day the noise is 0.012. What happens?

{% include figure.html name="lab17-line" caption="One number sent as two. A small noise only blurs the place on the line. A larger one jumps to the next strand, and then the message is far wrong." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) **z = .32174118**. The receiver takes the digits in turn: the first, third, fifth, seventh give 3141, the others 2718.

(b) The digits 3, 0, 0, 0 give **x = .3000**, and before it was .3999. An error of one hundred-millionth in z has become an error of a tenth in x. Such jumps lie everywhere on the line, between any two numbers, so the noise will find them. *Two numbers in one is possible without noise, and useless with it.*

(c) Because .2 can be written in two ways, as .2000… and as .1999… The first gives z = .23000…, the second z = .139090…. And .3 is also .2999…, which gives two more, .220909… and .129999…. All four z mean the same point. So one has to agree on one of the two ways, for example never an endless row of nines. Then each point has one z, but **some z belong to no point**. It is a gap that can be mended, and for Shannon's purpose it does not matter.

(d) If the strands are 0.02 apart, a push of at most 0.01 never brings the point nearer to a neighbour strand than to its own. That makes 50 strands with the length 1, so **L is about 50**. The message is a place on a line that is 50 times as long, and the noise is still 0.01. So the place is known **50 times more exactly** than if one had sent it on one line of length 1. The price is a second number for each message, a band that is twice as wide.

(e) At some places the receiver now takes the wrong strand. And the next strand means a message that may lie as far as 2 away on the line, 4 % of the whole. So the error does not grow by a fifth, **it jumps**. This is a **threshold effect**. Shannon says that this is no weakness of one clumsy design: "any system which attempts to use the capacities of a wider band to the full extent possible will suffer from a threshold effect when there is noise." You know it from digital television. The picture is perfect, then the weather gets a little worse, and there is no picture at all.

**Check.** For (d): 50 strands at a distance of 0.02 fill the side, 50 · 0.02 = 1 ✓.

**Answer:** (a) .32174118, take the digits in turn; (b) .3000 instead of .3999; (c) .2 is also .1999… and .3 is also .2999…, so the point has four z; (d) 50 strands, L ≈ 50, and the message is known 50 times more exactly; (e) now and then a wrong strand is taken, and the error jumps

</details>

## Part 8: Balls with very many dimensions

What does noise do to our point? Each of the 2TW values gets a small push of its own, by chance. Its mean square is N. So the point moves, and it can go in any direction. The question is how far.

In a plane one would say: usually near, sometimes far. In a space with thousands of dimensions something new happens, and the whole paper lives on it. Balls are different there. Before you can feel at home, you need two numbers.

**13.** The volume of a ball with radius r in n dimensions is a constant times rⁿ. (The constant is in Shannon's (20). It will not be needed, because it always cancels.)

- (a) Peel a ball. Which share of its volume lies in the outermost hundredth of the radius, for n = 2, 3, 100 and 1,000?
- (b) For n = 1,000, how thin is the skin that holds half of the volume?
- (c) You choose a point in such a ball by lot. How long is its arrow?
- (d) Why does this not contradict your eyes, which see that most of an orange is inside?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The inner part has the radius 0.99r and the share 0.99ⁿ. The skin has 1 − 0.99ⁿ: **2 %, 3 %, 63 %** and **99.996 %**.

{% include figure.html name="lab17-peel" caption="The share of a ball that lies in the outermost hundredth of its radius. The dots mark 3, 100 and 1,000 dimensions." %}

(b) We want qⁿ = ½ with n = 1,000. So q is the thousandth root of ½, 0.99931. The skin is **0.07 %** of the radius thick.

(c) **Practically as long as the radius.** Nearly all of the ball is skin. "The transmitted signal will lie very close to the surface", as Shannon says, "since in a high-dimensional sphere nearly all the volume is very close to the surface".

(d) An orange has n = 3, and its skin of a hundredth of the radius holds only 3 %. The eye is right in the cases that it has seen. In many dimensions there are simply so many directions in which one can be a little further out. *Do not trust pictures in many dimensions. Trust one formula, and put in n.*

**Check.** ln 0.99 = −0.01005. For n = 100 the inner share is $$e^{-1.005}$$ = 0.366, so the skin has 0.634 ✓.

**Answer:** (a) 2 %, 3 %, 63 %, 99.996 %; (b) 0.07 % of the radius; (c) nearly exactly r; (d) in three dimensions the skin holds only 3 %, the effect comes with n

</details>

**14.** Now the noise. Each of the n = 2TW values is pushed by a random amount x with the mean 0 and the mean square N, in a bell curve. The square of the way is the sum of all x².

- (a) What is its mean? What is its standard deviation? *You may use:* for the bell curve, x² has the variance 2N².
- (b) So the point moves by about √(nN). By how many per cent does this length scatter? *Hint:* if a square is wrong by 2 %, its root is wrong by 1 %.
- (c) Calculate this for n = 20, for a second of a telephone call with n = 6,000, and for the song with n = 7.2 million.
- (d) What does the cloud of all places look like where the point may end up?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The mean is **nN**. The variances add up, 2N² each, so the standard deviation is **N√(2n)**.

(b) The square scatters by N√(2n)/(nN) = √(2/n) of itself, the root by half of that: **1/√(2n)**.

(c) n = 20: **16 %**. n = 6,000: 1/√12,000 = **0.9 %**. n = 7.2 million: **0.026 %**.

(d) Not like a cloud that is thick in the middle. **Like the skin of a ball**, with the radius √(nN) and nearly no thickness. Shannon writes that "the perturbation will almost certainly be to some point near the surface of a sphere of radius √(2TWN) centered at the original signal point". And he finds a picture for it: the regions of the noise can be thought of "roughly as sharply defined billiard balls". *One push by chance is unforeseeable. The sum of six thousand squares is as good as known.* That is the law of large numbers of [lesson 14.10](/math/probability-and-statistics/the-law-of-large-numbers-and-the-central-limit-theorem/), and here it draws a sharp edge around chance.

**Check.** A point chosen by lot in a ball and a push by a bell curve in each value are two kinds of chance. In many dimensions both end on a skin, the first for want of room inside, the second because so many squares add up ✓.

**Answer:** (a) nN and N√(2n); (b) 1/√(2n); (c) 16 %, 0.9 %, 0.026 %; (d) a sharp skin with the radius √(nN)

</details>

**15.** On page 17 Shannon writes down how probable a push with the co-ordinates $$x_1,\dots,x_n$$ is. In the paper stands, with n = 1, 2, …, 2TW as the number of the value,

$$\begin{aligned} &\prod_{n=1}^{2TW}\frac{1}{\sqrt{2\pi 2TWN}}\,\exp-\frac{x_n^2}{2TWN} \\[8pt] &\quad=\frac{1}{(2\pi 2TWN)^{TW}}\,\exp\frac{-1}{2TW}\sum_1^{2TW} x_n^2 \end{aligned}$$

(He leaves out the brackets after exp. What follows belongs to the exponent.) A page earlier he said that each value has a bell curve with the standard deviation √N.

- (a) Write down the right formula for one value, and for all 2TW of them.
- (b) Test the printed factor for one value in three ways: with the units, with the total of all probabilities, and with the mean square. Which tests does it fail?
- (c) Does the second line follow from the first? One letter has got lost on the way. Which one, and which of your three tests notices it?
- (d) "Since this depends only on" the sum of all $$x_n^2$$, he goes on, "the probability of a given perturbation depends only on the distance from the original signal and not on the direction." Does this survive?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) For one value $$\dfrac{1}{\sqrt{2\pi N}}\,e^{-x^2/2N}$$, and for all of them the product, $$\dfrac{1}{(2\pi N)^{TW}}\,\exp\!\left(-\dfrac{1}{2N}\sum x_n^2\right)$$. The power TW is right, since it is half of 2TW.

(b) *Units.* TW is a pure number, and N has the unit of x². So x²/(2TWN) is a pure number, and the test is **passed**. That is the bad news: this error cannot be found with units. *Total.* A curve $$e^{-x^2/c}$$ has the area √(πc). With c = 2TWN this is √(2πTWN), and the printed factor in front is 1/√(4πTWN). The product is 1/√2 = 0.71, and it should be 1. **Failed.** *Mean square.* For $$e^{-x^2/c}$$ it is c/2, so TWN here. It should be N. **Failed**: by this formula each single value would be pushed the more, the longer the message lasts.

(c) No. In the first line each exponent has 2TWN under the bar, in the second only 2TW. **The N is lost.** Here the *units* do notice it: Σx²/(2TW) is a power and not a pure number, and nobody can say what e to the power of 3 watts is.

(d) **Yes.** He needs only that the x occur in no other way than through the sum of their squares, and that is so in the right formula as well. *The conclusion was right, and the formula that it was drawn from was wrong.* One often finds this in good papers. The author knew the truth from somewhere else, here from the picture of a round cloud, and copied the formula carelessly.

**Check.** The right factor: c = 2N gives the area √(2πN) ✓ and the mean square N ✓.

**Answer:** (a) $$(2\pi N)^{-TW}\exp\!\left(-\tfrac{1}{2N}\sum x_n^2\right)$$ for all values together; (b) the units pass, the total is 0.71 instead of 1, the mean square is TWN instead of N; (c) no, N is missing in the second exponent, and there the units notice it; (d) yes, only the sum of the squares matters

</details>

## Part 9: How many balls fit in?

Now comes the drawing on which our whole world of phones rests. All that may arrive has the mean power P + N at most, signal plus noise. So it lies in a large ball with the radius √(2TW(P + N)). Round each signal that may be sent there is a small ball of noise with the radius √(2TWN). If two small balls overlap, the receiver cannot tell which signal it was. So:

> How many different transmitted signals can be found which will be distinguishable? Certainly not more than the volume of the sphere of radius √(2TW(P + N)) divided by the volume of a sphere of radius √(2TWN) …

{% include figure.html name="lab17-balls" caption="Each dot is a signal that may be sent, with the ball of its noise around it. The large circle holds all that can arrive." %}

**16.** One division, and the most famous formula of the subject is there.

- (a) Divide the two volumes, and find the largest possible number M of signals. (It is his (21).)
- (b) M different signals carry log₂ M binary digits, and they take T seconds. Derive C = W log₂((P + N)/N), his (22). What has become of T?
- (c) A telephone line lets through 3,000 hertz, and the signal is 1,000 times as strong as the noise. How many binary digits a second are possible?
- (d) What brings more: twice the power, or twice the band? (A wider band collects twice as much noise.)
- (e) The dots in the picture do not fill the circle. So is (22) proved only as an upper bound? What is still missing for the theorem?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The constant cancels, and what remains is the ratio of the radii to the power 2TW:

$$M\le\left(\sqrt{\frac{P+N}{N}}\right)^{2TW}=\left(\frac{P+N}{N}\right)^{TW}$$

(b) log₂ M = TW log₂((P + N)/N). Divided by T it is **W log₂((P + N)/N)**. T has cancelled. Twice the time gives twice as many dimensions, and in each of them the same number of steps fit. *The ratio of the radii says how many steps can be told apart in one value, and 2W says how many values come in a second.*

(c) 3,000 · log₂ 1,001 = 3,000 · 9.967 = **29,900**. The modems for voice lines came to a stop at 33,600, after more than thirty years of hard work, and on lines that were a little better than this one. (The 56,000 on later boxes is no counterexample. It held only for the way to the house, and only because the provider at the other end was connected digitally. So a part of the noise did not arise at all.)

(d) Twice the power: 3,000 · log₂ 2,001 = 32,900, that is **10 % more**. Twice the band: 6,000 · log₂ 501 = 53,800, that is **80 % more**. *Power stands inside the logarithm, and the band in front of it.* As long as the signal is much stronger than the noise, one should buy band.

(e) Yes. The division shows that *no more* can fit. It does not show that so many really do fit, since balls leave gaps. In a plane the gaps take at least 9 %. In many dimensions nobody knows how well balls can be packed. So the other half is still missing: **a way to place nearly so many signals**. That is Part 10.

**Check.** With P = 0 one gets M = 1: a single signal, silence, and no information ✓.

**Answer:** (a) M is at most $$\left(\tfrac{P+N}{N}\right)^{TW}$$ for the time T; (b) C = W log₂((P + N)/N), and T cancels; (c) 29,900 per second; (d) twice the power brings 10 %, twice the band 80 %; (e) yes, it remains to be shown that so many signals can be placed

</details>

How well did the engineers of 1949 do? Shannon compares. One of their best systems was **pulse code modulation**, or PCM. In each value one sends one of b equal steps, for example b = 4 with the voltages −3, −1, 1 and 3. A step is misread when the noise is larger than half the distance. In Figure 6 he draws the points for b = 2, 3, 4, 5, 7 and 10, "adjusted to give one error in about 10⁵ binary digits", next to the curve of what is possible, and says about the gap:

> It amounts to about 8 db in power over most of the practical range.

A decibel (dB, he writes db) is a way to write ratios: ten times the ratio is 10 dB, a hundred times 20 dB, and in general 10 · log₁₀ of the ratio.

**17.** You are going to recalculate his figure with one line.

- (a) Let the steps be d apart. The noise has the standard deviation √N. On each side, the bell curve has the share 10⁻⁵ beyond 4.265 standard deviations. How large must d be?
- (b) Take b = 2, the voltages +d/2 and −d/2. Which ratio P/N is needed? How many binary digits per second and hertz are sent? Which P/N would be enough for this by Shannon's formula? Give the gap in dB.
- (c) For b equal steps, lying evenly around 0, the mean square is d²(b² − 1)/12. Test it with −3, −1, 1, 3. Then show that the gap is the same for each b.
- (d) A step in the middle can be misread to both sides. What does this change?
- (e) What are 8 dB worth, for the battery of a sender and for the distance that it reaches in the open?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Half the distance must be 4.265√N, so **d = 8.53√N**.

(b) P = (d/2)² = 18.19N, so **P/N = 18.2** or 12.6 dB. One of two steps is 1 binary digit for each value, and there are 2W values a second. So C/W = **2**. Shannon needs log₂(1 + P/N) = 2, that is **P/N = 3** or 4.8 dB. The gap is 12.6 − 4.8 = **7.8 dB**.

(c) Mean square of −3, −1, 1, 3: (9 + 1 + 1 + 9)/4 = 5, and with d = 2 and b = 4 the formula gives 4 · 15/12 = 5 ✓. So P/N = 8.53² · (b² − 1)/12 = 6.06 (b² − 1). The number of digits is log₂ b for each value and 2 log₂ b per second and hertz. For this Shannon needs 1 + P/N = b², so **P/N = b² − 1**. The bracket is the same in both. *The gap is the factor 6.06 = 4.265²/3 for each b, or 7.8 dB.* That is why his circles run side by side with the curve.

{% include figure.html name="lab17-gap" caption="The curve is what is possible. The circles are pulses with 2, 3, 4, 5, 7 and 10 steps. The way from circle to curve is always the same." %}

(d) For the middle steps the chance of an error is twice as large, so one needs a little more distance: at most 4.42 instead of 4.265, which moves the point by 0.3 dB. The gap grows to about 8.1 dB. So "**about 8**" is just the right word.

(e) A factor of 6.06 in power. The sender could work **with a sixth of the energy**. In the open the power falls with the square of the distance, so with the same energy it would reach **√6.06 = 2.5 times as far**. That is what lay on the table in 1949, and Shannon could not say how to pick it up.

**Check.** 10 log₁₀ 6.06 = 7.8 ✓. For b = 10: 6.06 · 99 = 600, that is 27.8 dB, and the ideal is 99, 20.0 dB ✓.

**Answer:** (a) 8.53√N; (b) 18.2, two digits, 3, and 7.8 dB; (c) P/N = 6.06(b² − 1) against b² − 1, so the gap never changes; (d) it grows to about 8.1 dB; (e) a sixth of the energy, or 2.5 times the distance

</details>

## Part 10: A code drawn by lot

We know that no more than $$\left(\tfrac{P+N}{N}\right)^{TW}$$ signals can be told apart. Can so many be placed? One would now begin to pack balls, very cleverly. Shannon does the opposite:

> It turns out, rather surprisingly, that it is possible to choose our M signal functions at random from the points inside the sphere of radius √(2TWP), and achieve the most that is possible.

So no plan at all. One throws M points into the ball, blindfold, and gives a copy of the list to sender and receiver. The receiver looks which point of the list is nearest to what has arrived. Whether this goes well depends on one thing only: does a *wrong* point lie as near as the right one? For that Shannon draws his Figure 5. Here it is, redrawn for P = 3N:

{% include figure.html name="lab17-triangle" caption="O is the origin, B the signal that was sent, A what arrives. The tinted lens holds all places from which A could have come as well." %}

**18.** All lengths in the picture have the common factor √(2TW), which is left out. So OB = √P, BA = √N and OA = √(P + N).

- (a) The noise can go in any direction. Why is the angle at B a right angle nevertheless? *Hint:* the product of two arrows with n random co-ordinates each is a sum of n terms with mixed signs. Compare it with the product of the lengths. How far from 90° is the angle for n = 6,000?
- (b) A wrong point is dangerous if it lies in the lens, nearer to A than √N and inside the ball. The lens fits into a ball with the radius h. Find h, by writing down the area of the triangle in two ways.
- (c) One wrong point is thrown into the ball with the radius √P. Show that the chance to hit the lens is below $$\left(\tfrac{N}{P+N}\right)^{TW}$$ then.
- (d) There are M points. How large is the chance of an error at most? Compare with (21).
- (e) The result holds for the *mean* over all codes that one could draw. How does he conclude from this that there is a good one? Does he tell us which?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Each term is a product of a signal value and a noise value, with the mean 0 and the mean square PN. The sum of n of them is about √(nPN) in size. The product of the lengths is √(nP) · √(nN) = n√(PN). So the cosine is about **1/√n**, and for n = 6,000 that is 0.013, an angle of **0.7° away from 90°**. *In many dimensions nearly every direction is at right angles to a given one.* There are so many directions, and only one of them is "along B". That is why the powers of signal and noise simply add up.

(b) Half times base times height: ½ √P · √N and ½ √(P + N) · h. So $$h=\sqrt{\dfrac{PN}{P+N}}$$, times √(2TW) with the common factor. In the picture, with P = 3N, h is exactly half of OB.

(c) The chance is the ratio of the volumes, and the constant cancels again. The lens is smaller than the ball around it, so the chance is below

$$\begin{aligned} \left(\frac{h}{\sqrt P}\right)^{2TW}&=\left(\sqrt{\frac{N}{P+N}}\right)^{2TW} \\[8pt] &=\left(\frac{N}{P+N}\right)^{TW} \end{aligned}$$

(d) At most M times as large, $$M\left(\tfrac{N}{P+N}\right)^{TW}$$ in all. (Chances of several mishaps add up at most.) This holds for noise of exactly its usual length, at exactly a right angle. The messages for which that fails come on top. By Problem 14 they become as rare as one likes when T grows, but for a short message they are the larger part. To keep this below a small number ε, take $$M=\varepsilon\left(\tfrac{P+N}{N}\right)^{TW}$$ points. That is the number in (21), only with the factor ε. *Counting from above, "no more can fit", and counting from below, "by lot so many fit", lead to the same number.* And the factor ε costs hardly anything: in log₂ M/T it is log₂ ε/T, and this goes to 0 when T grows.

(e) If the mean of the error over all codes is below ε, then not all of them can lie above it. So **at least one code is better than ε**. He proves that it exists, and he does not name it. It is the same trick as in [Paper Lab 14](/math/probability-and-statistics/paper-lab/), with the code of 1948.

**Check.** With P = 3N: h² = 3N²/(4N) = 0.75N and P = 3N, so (h/√P)² = ¼ = N/(P + N) ✓.

**Answer:** (a) the cosine is about 1/√n, which is 0.7° for n = 6,000; (b) h = √(PN/(P + N)), times √(2TW); (c) the ratio of the balls to the power 2TW; (d) below $$M\left(\tfrac{N}{P+N}\right)^{TW}$$ in all, which allows $$M=\varepsilon\left(\tfrac{P+N}{N}\right)^{TW}$$ points, the bound (21) except for ε; (e) if the mean is below ε, one code must be, but he does not say which

</details>

So the old bargain is dead. One need not speak more slowly to be understood better. One can stay at the same rate, as long as it lies below C, and make the errors as rare as one likes. What one has to pay is something else.

**19.** W = 3,000 hertz and P/N = 3.

- (a) How large is C?
- (b) One sends 5,400 binary digits a second and wants an error in at most one of a million messages. How long must a message be at least? Use the bound of Problem 18 (d), with $$M=2^{RT}$$ for the rate R. Then ask Problem 14 whether the noise of so short a message really has a sharp length.
- (c) How many signals does the list have on which the receiver looks for the nearest one? Compare with the number of atoms in the part of the universe that we can see, about 2²⁶⁶.
- (d) Do the same for 5,940 digits a second, 99 % of C.
- (e) At the end of the proof stands a strange remark: "We can also send *at* the rate C with arbitrarily small ε, since the extra binary digits need not be sent at all, but can be filled in at random at the receiver." How many of the digits are wrong if one sends 99 % and fills in the rest by tossing a coin?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) C = 3,000 · log₂ 4 = **6,000** digits a second.

(b) By the definition of C, $$\left(\tfrac{P+N}{N}\right)^{TW}=2^{CT}$$. So the bound is $$2^{RT}\cdot2^{-CT}=2^{-(C-R)T}$$, and it should be $$10^{-6}=2^{-19.93}$$ or less. With C − R = 600: T = 19.93/600 = **33 thousandths of a second**. *Now test the assumption.* In this time fall only n = 2TW = 199 values. By Problem 14 the sum of their squares scatters by √(2/199), that is 10 %. If the noise happens to be 21 % stronger than usual, the limit for this one message is 3,000 · log₂(1 + 3/1.21) = 5,400, and the message is lost. That is only two standard deviations, so it happens to about 2 messages in 100, and not to one in a million. So 33 milliseconds are a lower limit and no more. The full calculation, which counts the scatter, gives about ten times as much, a third of a second.

(c) RT = 5,400 · 0.0332 = 179 digits, so **M = 2¹⁷⁹** signals. No store can hold such a list, and no machine can go through it. It is less than the number of atoms, but it is no comfort.

(d) C − R = 60, so T = **0.33 seconds**, and RT = 1,973. The list has **2¹⁹⁷³** entries, far more than there are atoms. *The nearer to C, the longer the message, and each further digit doubles the list.* (Here too the bound is only a lower limit. The scatter falls like 1/√n, and it must now fit into a gap that is ten times smaller. So the true time is about a hundred times the true time in (b), more than half a minute.)

(e) 1 % of the digits is guessed, and half of the guesses are wrong. So **0.5 %** of all digits. It is legal, and a bit of a lawyer's trick: "arbitrarily small" is true if one takes 99.99 % instead of 99 %.

**Check.** In the bound the delay is ten times as long when the distance from C is ten times smaller ✓. The scatter makes it a hundred times.

**Answer:** (a) 6,000; (b) 33 ms by the bound, really about ten times as long, because the noise scatters; (c) 2¹⁷⁹; (d) 0.33 s and 2¹⁹⁷³ by the bound, really much longer; (e) 0.5 %

</details>

Here you see what kind of theorem this is. It is a promise without a recipe. The good codes are everywhere, one need only reach into the bag. But such a code has no order in it, and without order one can only compare with everything. For more than forty years people looked for codes that are as good as chance and still have so much order that a machine can read them.

## Part 11: Width, power and water

What if one may take as much band as one likes? The noise then grows with it, N = N₀W, with the noise N₀ in each hertz. You have worked this out already, in Problem 6 of [lesson 8.4](/math/limits-and-continuity/limits-at-infinity-and-infinite-limits/): the capacity does not grow without end. With W₀ = P/N₀, the band where the noise is as strong as the signal, it goes to log₂ e · W₀ = 1.443 W₀. This number is printed in Shannon's Figure 7. Now we turn it round, and out comes a law of nature about the price of one bit.

**20.** A sensor deep under a potato field sends its readings to a box on the barn. After the long way through wet earth P = 10⁻¹⁶ watts arrive. The warmth of the receiver itself makes a noise of N₀ = 4 · 10⁻²¹ watts in each hertz.

- (a) How large is W₀? How many digits a second can the sensor send with this band, and how many with an unlimited one?
- (b) Which energy arrives for each digit in the two cases?
- (c) Show that for *each* W the energy for a digit is above N₀ ln 2.
- (d) The sensor has to send 20,000 digits a day. How long must it be switched on at least, and what is the best way to save its battery: a wide band or a narrow one?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) W₀ = 10⁻¹⁶/(4 · 10⁻²¹) = **25,000 hertz**. With this band P/N = 1, so C = 25,000 · log₂ 2 = **25,000**. Without a limit 1.443 · 25,000 = **36,100**.

(b) Energy per digit = P/C: 10⁻¹⁶/25,000 = **4.0 · 10⁻²¹** joules, and 10⁻¹⁶/36,100 = **2.8 · 10⁻²¹** joules.

(c) C = W log₂(1 + P/(N₀W)). For each x > 0, ln(1 + x) < x, so C < W · P/(N₀W ln 2) = P/(N₀ ln 2). The width has cancelled. Therefore **P/C > N₀ ln 2**. *To say one yes or no costs at least 0.69 times the noise in one hertz.* No code and no band helps against it. In units of N₀ it is 0.693, or −1.6 dB, and every radio engineer knows this number by heart.

(d) At least 20,000/36,100 = 0.55 seconds a day. And the band should be **wide**. Then the energy per digit is as small as it can be. It sounds wrong, because a wide band lets in more noise. But the digits are spread more thinly too. Nearly all is reached with a few times W₀: at 5W₀ it is 1.315/1.443 = 91 %.

**Check.** The two energies differ by the factor 1.443 = 1/ln 2 ✓.

**Answer:** (a) 25,000 Hz; 25,000 and 36,100 per second; (b) 4.0 · 10⁻²¹ and 2.8 · 10⁻²¹ J; (c) ln(1 + x) < x, and W cancels; (d) 0.55 s, with a wide band

</details>

So far the noise was the same at all frequencies. In a real wire it is not. Then Shannon has one more idea, and it needs only one sentence: "We can divide the band into a large number of small bands, with N(f) approximately constant in each." Each small band is a wire of its own. How should the power be shared among them? He finds that N(f) + P(f) must be the same everywhere, or P(f) = 0. You met this in [lesson 13.8](/math/multivariable-calculus/constraints-and-lagrange-multipliers/) as *water-filling*: the noise is the floor of a basin, and the power is poured in like water.

**21.** Four bands, each 1 hertz wide. Their noise is 1, 2, 4 and 9. There is a power of 8 to share.

- (a) How high does the water stand? Which band stays dry? How is the power shared?
- (b) How many digits a second does that give in all? Compare with equal shares.
- (c) Explain without calculus why N + P must be equal in all the bands that are used. *Hint:* take a little power from one band and give it to another.
- (d) Now an opponent makes the noise. They have a total of 16, as before, and can share it as they like, and you may answer with the best shares. Shannon: the worst for you "turns out to be the white-noise case", 4 in each band. How much do you get then? Show that no other noise is worse. *Hint:* you can always answer with equal shares. The curve log₂(1 + 2/x) hangs like a chain.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) If all four were used, the level would be (8 + 16)/4 = 6, and that is below the floor 9 of the fourth band. So the fourth band stays dry. For three bands (8 + 7)/3 = **5**. The shares are **4, 3, 1, 0**.

{% include figure.html name="lab17-bands" caption="The noise of four bands as a floor, and 8 units of water on it. The number in the water is the power that the band gets." %}

(b) log₂ 5 + log₂ (5/2) + log₂ (5/4) = 2.32 + 1.32 + 0.32 = **3.97**. With 2 in each band: log₂ 3 + log₂ 2 + log₂ 1.5 + log₂ (11/9) = 1.58 + 1 + 0.58 + 0.29 = **3.46**.

(c) A little more power δ in a band raises N + P there from s to s + δ, and the digits by log₂(1 + δ/s). *What counts is the share by which the sum grows.* In a band with a small sum s the same δ brings more. So as long as two sums differ, one gains by moving power from the higher to the lower one. It stops when they are equal, or when there is nothing left to take away.

(d) Noise 4 everywhere, 2 of power each: 4 · log₂ 1.5 = **2.34**. For any other noise N₁ to N₄ with the total 16, answer with 2 in each band. You get the sum of the four values log₂(1 + 2/Nᵢ). A curve that hangs like a chain lies above its value at the mean: the mean of the four values is at least the value at the mean noise, 4. So the sum is **at least 2.34**, and with the best shares it can only be more. *A noise with a shape has valleys, and one can live in the valleys.* The worst that an opponent can do is to give you nothing to hold on to.

**Check.** The water: 4 + 3 + 1 = 8 ✓. The sums: 1 + 4 = 2 + 3 = 4 + 1 = 5 ✓. And log₂(1 + 2/x) has the second derivative 4(x + 1)/(x²(x + 2)² ln 2), which is above 0 ✓.

**Answer:** (a) level 5, the fourth band stays dry, shares 4, 3, 1, 0; (b) 3.97 against 3.46; (c) the same extra power brings most where the sum is smallest; (d) 2.34, and equal shares already give at least this against any noise with the total 16

</details>

## Part 12: Both papers in one telephone wire

Around the year 2000 the internet came to most houses over the old telephone wire, first with 30,000 and then suddenly with millions of digits a second. It was the same copper. What was new was that one used all of it. A voice needs 4,000 hertz. The wire lets through a million and more, but badly: the higher the frequency, the weaker the signal arrives, and in between radio stations can be heard. It is a basin with a very uneven floor.

The method is called ADSL, and it is Shannon's sentence word for word: divide the band into a large number of small bands. There are 256 of them, each 4,312.5 hertz wide. And to lay 256 waves on one another and to take them apart again, one needs a Fourier transform, 4,000 times in each second.

**22.** First Shannon's part.

- (a) How far up does the band go?
- (b) In one band the signal arrives 1,000 times as strong as the noise. In each of the 4,000 rounds a second it carries one complex number, that is two real ones. How many digits could it carry in a round at most?
- (c) A real device with simple steps needs 6 times the power of the ideal one (Problem 17). How many whole digits remain?
- (d) At most 15 digits per round are allowed for one band. Which P/N does the real device of (c) need for that?
- (e) On some evening 100 bands carry 10 digits each, 80 bands 6, and 50 bands 2. The rest lies under radio stations or is needed for the telephone. How fast is the connection?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 256 · 4,312.5 = **1,104,000 hertz**.

(b) Each real number carries at most ½ log₂(1 + P/N), so two of them log₂ 1,001 = **9.97**.

(c) log₂(1 + 1,000/6) = log₂ 167.7 = 7.39, so **7**.

(d) 1 + (P/N)/6 = 2¹⁵, so P/N = 6 · 32,767 = **197,000** or 53 dB. Only a short wire reaches this.

(e) 1,000 + 480 + 100 = 1,580 digits in a round, 4,000 rounds: **6.3 million digits a second**.

**Check.** 7 digits are 128 combinations of two values. With 6 times the power: 1 + 1,000/6 = 168, and 128 < 168 < 256 ✓.

**Answer:** (a) 1,104,000 Hz; (b) 9.97; (c) 7; (d) about 197,000, or 53 dB; (e) 6.3 million digits a second

</details>

**23.** Now the part of Cooley and Tukey.

- (a) By Shannon's first theorem, how many values a second does a band up to 1,104,000 hertz need? How many are that for one round?
- (b) The transform has 512 values. What are the other 40 good for? *Hint:* the echo on the wire, and the guard in [lesson 17.8](/math/fourier-analysis/the-discrete-and-the-fast-fourier-transform/).
- (c) How many operations a second does the device need, by the plain formula and by the fast one?
- (d) Suppose the chip in the box manages 100 million such operations a second. What follows?
- (e) Why does one not take 8 bands instead of 256? Then no fast transform would be needed.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 2 · 1,104,000 = **2,208,000**. Divided by 4,000 that is **552**.

(b) The wire has an echo, so each block smears into the next one. In between one sends **a guard**, a copy of the end of the block. The echo runs out in it, and what remains looks as if the block closed to a ring. (The real device takes 32 values for the guard, and saves the rest for one extra block in 69 that keeps both ends in step.) This is what the transform needs, and it is what you found missing in Problem 9 (e).

(c) Plain: 512² · 4,000 = **1,049 million**. Fast: 2 · 512 · 9 · 4,000 = **37 million**. (With real values and good programming still much less.)

(d) With the plain formula it is out of reach, by a factor of ten. With the fast one it takes **about a third of the chip**, and the rest is free for the errors. *Shannon's sentence of 1949 became a device only because of a paper of 1965.*

(e) "With N(f) approximately constant in each", says Shannon. In a band of 138,000 hertz the floor would be far from flat, a radio station in it would spoil an eighth of everything, and the echo would no longer be short compared with a round. **Narrow bands make a difficult wire into many easy ones.**

**Check.** 1,049/37 = 28.4, and N/(2 log₂ N) = 512/18 = 28.4 ✓.

**Answer:** (a) 2,208,000 a second, 552 a round; (b) as a guard against the echo; (c) 1,049 million against 37 million; (d) only the fast way fits into the device; (e) each band must be so narrow that noise and damping are even in it

</details>

**24.** At night a radio station on 900 kilohertz comes in strongly over the same wire.

- (a) Which band does it hit, if the bands are counted from 0 and band k has its middle at k · 4,312.5 hertz?
- (b) What does water-filling say about this band? What does it cost, if the band carried 10 digits a round?
- (c) Not only this band suffers, but some to its left and right as well. Why? You know the word for it from lesson 17.8.
- (d) The device measures the noise when it is switched on, and shares out its digits. It was switched on at noon. What happens in the evening? What would you change?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 900,000/4,312.5 = 208.7. It lies between two middles, nearest to **band 209**.

(b) The floor is higher than the water there, so the band **stays dry**. That costs 10 · 4,000 = **40,000 digits a second**, less than 1 % of the 6.3 million. *One loud voice in the hall silences one small group and not the whole hall.*

(c) **Leakage.** The station does not fit into the block with a whole number of turns, and so it shows in the neighbours as well. It does so with 1/d for the distance d in bands, and with a strong station that is enough to spoil a dozen of them.

(d) At noon the band was quiet, and it got its digits. In the evening the station comes, **and these digits are nearly all wrong**, in each round, while the other bands are fine. So the device should measure again and again, and move digits to other bands, or keep some bands a little below their limit. And the errors in a few bands should be spread over many messages, so that a code can repair them. Real devices do all of this. *A good plan is made for the noise that was measured, and the world does not hold still.*

**Check.** 209 · 4,312.5 = 901,300 and 208 · 4,312.5 = 897,000: the station lies 1,300 hertz from one and 3,000 from the other ✓.

**Answer:** (a) 209; (b) no power for this band, 40,000 digits a second lost; (c) leakage, since the station has no whole number of turns in the block; (d) the band is full of errors, so one has to measure again and shift the digits

</details>

**25.** At the end, lay the two papers side by side. Each has one famous formula: "less than 2N log₂ N operations", and "W log₂ (P + N)/N binary digits". Both are limits. But they are of a very different kind.

- (a) What would you have to show to beat the first? What to beat the second?
- (b) Which of the two could be better by tomorrow morning?
- (c) Both papers prove that something *exists*. Which one also hands it over?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The first says "so many are *enough*". Whoever finds a method with fewer operations has beaten it, and people have, by leaving out the turns that are 1 and by joining steps cleverly. The second says "more is *impossible*". To beat it one would have to find a mistake in the proof, or leave its assumptions: another noise, several aerials, a different question.

(b) **The first.** It is a method, and methods can be improved. Nobody has proved that one cannot do much better than N log N in general. The second has a proof for its ceiling. *An upper bound on work invites you. An upper bound on what is possible stops you.*

(c) **Cooley and Tukey** hand over the recipe, in equation (20), and it runs on each phone. **Shannon** hands over a certainty: that the search is worth while, and where it ends. It took people decades to find the codes. But without him they would not have known that there was something to look for, nor when they had arrived.

**Check.** Ask for each formula what a single example does to it. One faster program improves the first. One faster modem would refute the second ✓.

**Answer:** (a) for the first a better method, for the second an error in the proof or other assumptions; (b) the first; (c) Cooley and Tukey give the recipe, Shannon only the proof that there is one

</details>

## What became of the two papers

At IBM a mathematically trained patent lawyer sat in the seminar when the new method was first presented, and asked whether one could have a patent for it. Then a meeting decided that it should belong to everybody. How does one make sure of that? Two colleagues were asked to design a circuit for it, and Cooley was to write a paper that mentions the circuit. "My part of the strategy", he wrote later, "was to publish a paper with a footnote mentioning Winograd and Miller and their device." Look at the bottom of page 300. There it is, with an asterisk. So one of the most quoted papers of its century was also meant as the wrapping for a footnote.

It was not new either. When it had become famous, it turned out that others had done something of the kind before, more than once. In the end Herman Goldstine found it in a work of Gauss, written in Latin and printed only after his death. So the idea waited for more than 150 years, until there was a machine that needed it. Today it is in each phone, in each scanner of a hospital and in each program that plays or shows anything.

Shannon's formula stood there like a mountain that one could see from everywhere and that nobody could climb. In 1993 three engineers in France, Claude Berrou, Alain Glavieux and Punya Thitimajshima, came to a conference and claimed a code that needed only a little more power than Shannon's limit. Many said that there must be a mistake of 3 decibels in it. Within a year other laboratories had confirmed the result. The two ideas of that code would have pleased him: a long block, shuffled by a rule that looks like chance. An older code, which Robert Gallager had found in his thesis around 1960 and which had been too heavy for the machines of its time, was then taken out of the drawer. Codes of these kinds are at work whenever your phone fetches a film. They come within a decibel or so of the ceiling. None of them has gone through it.

## What to take from this lab

- **Look for the work that is done twice.** The whole of the fast transform comes from one line: the inner sum depends only on the last digit, so do it once.
- **Write a number with digits, and structure appears.** Rows and columns, places in a store, the order at the end: all of it is in the digits of j and k.
- **Calculate a printed table yourself.** Three wrong values in a row of nine had one common cause. A test within the table would never have found it.
- **Ask what a mistake would do to the argument.** Here a wrong digit changed nothing, and a wrong formula changed nothing, because the argument leaned on something else. That is good luck, and one has to check it each time.
- **A list of numbers is a point.** Then "how strong", "how different" and "what does a filter do" become lengths, distances and shadows.
- **In many dimensions chance becomes sharp.** All the volume is skin, all noise has the same length, all directions are at right angles. Do not trust your eyes there. Put in n.
- **One can prove that something exists without having it.** If the mean over all codes is good, one of them is good.
- **Ask which side a bound is on.** "So many are enough" can be improved. "More is impossible" cannot.

## Read the original

Cooley and Tukey: the paper is four pages long, and you now know each of its lines. Begin with page 298, where (5) to (13) stand. On page 299 correct the table with a pencil. Then take equation (20), and write under each index what it is for N = 8. It is the best exercise in reading indices that you will ever find. Finish with the two footnotes.

Shannon: read it from the beginning, all of it, it is worth an evening. Sections II and III are easy for you now. In section IV he asks what may be left out of a message because no ear or eye would notice, forty years before the first music files. Section VII is the heart. Correct the formula at the top of page 17, and draw Figure 5 yourself. Section XI is about messages that are not signals at all but texts, and leads back to Paper Lab 14.

## In code

Optional. Nothing later depends on it.

The program is the method of the paper with r = 2, in the places of the list itself. It prints the four columns of Part 4, checks the results against formula (1), counts the multiplications by a real turn, and prints the table of Part 3 with the right and with the wrong logarithm of 3.

```python
"""Cooley and Tukey's algorithm of 1965, in the places of the list itself."""
import cmath
import math


def direct(sizes):
    """Equation (1) of the paper as it stands: N times N operations."""
    count = len(sizes)
    w = cmath.exp(2j * cmath.pi / count)
    return [sum(a * w ** (j * k % count) for k, a in enumerate(sizes))
            for j in range(count)]


def reverse(place, bits):
    """The number whose binary digits stand in the opposite order."""
    return int(format(place, f"0{bits}b")[::-1], 2)


def fourier(sizes, watch=None):
    """The paper's method. Returns the values and the real multiplications."""
    a = [complex(v) for v in sizes]
    count = len(a)
    bits = count.bit_length() - 1
    if 2 ** bits != count:
        raise ValueError("the length must be a power of 2")
    needed = 0
    for step in range(1, bits + 1):
        apart = count >> step
        for start in range(0, count, 2 * apart):
            turn = reverse(start // (2 * apart), step - 1) * apart
            factor = cmath.exp(2j * cmath.pi * turn / count)
            if turn % (count // 4 or 1):
                needed += apart
            for one in range(start, start + apart):
                two = one + apart
                moved = a[two] * factor
                a[one], a[two] = a[one] + moved, a[one] - moved
        if watch:
            watch(step, a)
    return [a[reverse(j, bits)] for j in range(count)], needed


def short(v):
    """A complex number with one digit after the point."""
    re, im = round(v.real, 1) + 0.0, round(v.imag, 1) + 0.0
    return f"{re:g}" if im == 0 else f"{re:g}{im:+g}i"


def main():
    sizes = [4, 2, 1, 0, 0, 0, 1, 2]
    print("start ", *(f"{short(v):>7}" for v in sizes))
    values, _ = fourier(sizes, lambda step, a: print(
        f"step {step}", *(f"{short(v):>7}" for v in a)))
    print("values", *(f"{short(v):>7}" for v in values))

    print("\n    N    direct   2N log2 N   needed   largest difference")
    for bits in (3, 5, 7, 9):
        count = 2 ** bits
        sizes = [math.sin(k * k) + 1j * math.cos(3 * k) for k in range(count)]
        values, needed = fourier(sizes)
        gap = max(abs(u - v) for u, v in zip(values, direct(sizes)))
        print(f"{count:5}{count ** 2:10,}{2 * count * bits:12,}{needed:9,}"
              f"   {'below 1e-9' if gap < 1e-9 else gap}")

    print("\n  r   r/log2 r   with 1.595   the paper")
    paper = "2.00 1.88 2.00 2.15 2.31 2.49 2.67 2.82 3.01".split()
    for r, shown in zip(range(2, 11), paper):
        threes = {3: 1, 6: 1, 9: 2}.get(r, 0)
        wrong = threes * 1.595 + math.log2(r / 3 ** threes)
        print(f"{r:3}{r / math.log2(r):10.3f}{r / wrong:12.3f}{shown:>12}")


if __name__ == "__main__":
    main()
```

It prints:

```text
start        4       2       1       0       0       0       1       2
step 1       4       2       2       2       4       2       0      -2
step 2       6       4       2       0       4    2-2i       4    2+2i
step 3      10       2       2       2     6.8     1.2     1.2     6.8
values      10     6.8       2     1.2       2     1.2       2     6.8

    N    direct   2N log2 N   needed   largest difference
    8        64          48        2   below 1e-9
   32     1,024         320       34   below 1e-9
  128    16,384       1,792      258   below 1e-9
  512   262,144       9,216    1,538   below 1e-9

  r   r/log2 r   with 1.595   the paper
  2     2.000       2.000        2.00
  3     1.893       1.881        1.88
  4     2.000       2.000        2.00
  5     2.153       2.153        2.15
  6     2.321       2.312        2.31
  7     2.493       2.493        2.49
  8     2.667       2.667        2.67
  9     2.839       2.821        2.82
 10     3.010       3.010        3.01
```

Look at the column "needed". For 512 values there are 1,538 real multiplications, where the plain formula books 262,144. And in the last table the third column is the paper's, digit by digit.

**Your turn.** Test Shannon's most daring sentence. Draw codes by lot: 2ᵏ random points on a ball in n dimensions, with P = 3 and N = 1. Shannon allows 1 binary digit for each number. Try half a digit for each number, and then one and a half, with longer and longer messages. How often is the nearest point the wrong one?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
import random


def on_ball(length, radius):
    """A random point on the skin of a ball in `length` dimensions."""
    point = [random.gauss(0, 1) for _ in range(length)]
    size = math.sqrt(sum(v * v for v in point))
    return [radius * v / size for v in point]


def errors(length, bits, power, noise, codes=40, tries=25):
    """How often the nearest signal is a wrong one. Codes drawn by lot."""
    wrong = 0
    for _ in range(codes):
        code = [on_ball(length, math.sqrt(length * power))
                for _ in range(2 ** bits)]
        for _ in range(tries):
            sent = random.randrange(len(code))
            heard = [v + random.gauss(0, math.sqrt(noise)) for v in code[sent]]
            nearest = min(range(len(code)), key=lambda i: sum(
                (u - v) ** 2 for u, v in zip(code[i], heard)))
            wrong += nearest != sent
    return wrong / (codes * tries)


random.seed(1949)
print("power 3, noise 1: at most", math.log2(1 + 3) / 2, "bit per number")
print("numbers    half a bit each    one and a half bits each")
for length in (2, 4, 6, 8, 12, 16):
    row = f"{length:7}{errors(length, length // 2, 3, 1):16.0%}"
    if length <= 6:
        row += f"{errors(length, 3 * length // 2, 3, 1):22.0%}"
    print(row)
```

It prints:

```text
power 3, noise 1: at most 1.0 bit per number
numbers    half a bit each    one and a half bits each
      2             12%                   47%
      4             10%                   57%
      6              4%                   69%
      8              4%
     12              1%
     16              1%
```

On the left, below the capacity, the errors become rarer when the messages get longer, although the rate stays the same. That is the theorem, and nobody has designed these codes. On the right, above the capacity, longer messages make it worse. The numbers on the left scatter by about a per cent, since only 1,000 messages were sent. And look at the price: for 16 numbers the receiver already compares with 256 signals, for 60 numbers it would be a thousand million.

</details>
