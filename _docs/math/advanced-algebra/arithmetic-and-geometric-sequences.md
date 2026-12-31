---
title: "Arithmetic and Geometric Sequences"
description: "Lists of numbers that change by a fixed step or by a fixed factor, and how to add them up without adding. You learn to find any term, to derive and use both sum formulas, to run them backwards for the number of terms, to take the right kind of mean, and to tell a term from a total."
level: Intermediate
time: 120 min
math: true
prereqs:
  - /math/advanced-algebra/sum-and-product-notation/
  - /math/exponentials-and-logarithms/exponential-and-logarithmic-equations/
next:
  - /math/advanced-algebra/sums-worth-knowing/
---

## The problem

A patient is to take a tablet with 200 milligrams of a drug every 8 hours. In 8 hours the body removes 40% of whatever amount of the drug is in it. Above 600 mg in the body the drug becomes harmful.

Is it safe to take the tablets for a month, 90 of them?

Two quick answers come to mind, and both are wrong.

"The tablets add up: 90 times 200 is 18,000 mg." This forgets that the body removes the drug.

"After 8 hours, 60% of a tablet is left, 120 mg. The next tablet makes it 320 mg, and there it stays." This forgets what is left of the tablets before.

Look at the moment right after the third tablet. The third tablet is all there: 200 mg. Of the second, 60% is left: 120 mg. Of the first, 60% of 60% is left: 72 mg. Together 392 mg. Right after the tenth tablet there are ten such leftovers, and after the ninetieth there are ninety. Each leftover is 0.6 times the one before it. The amount in the body is a sum of ninety numbers that follow a rule.

**How do you add up a long list of numbers that follow a rule, without adding them one by one?**

## Building the idea

### Step 1: A list with a rule

A **sequence** is a list of numbers in a fixed order:

$$a_1,\; a_2,\; a_3,\; \dots$$

The number $$a_n$$, read "a sub n", is the n-th **term**, and n is its position. Seen from Stage 3, a sequence is a function whose inputs are the whole numbers 1, 2, 3 and so on: $$a_n$$ is $$f(n)$$ in other clothes.

The rule of a sequence can be stated in two ways.

- A **step rule** says where to start and how to get from one term to the next: $$a_1 = 7$$ and $$a_{n+1} = a_n + 4$$. Books call it a recursive definition.
- A **position rule** gives the term from its position: $$a_n = 4n + 3$$. Books call it an explicit formula, or a closed form.

Both describe 7, 11, 15, 19 and so on. A step rule is usually what the situation hands you: "each month 2 dollars more", "every 8 hours 40% is removed". A position rule is what you need for calculating, because the step rule makes you walk: to reach the 500th term you must pass the 499 before it. Getting from a step rule to a position rule is a theme of this whole stage, and lesson 5.6 is about nothing else.

This lesson treats the two simplest step rules: add the same number every time, and multiply by the same number every time.

{% include figure.html name="seq-two-kinds" caption="The same step every time puts the terms on a straight line. The same factor every time puts them on an exponential curve." %}

### Step 2: Arithmetic sequences

A sequence is **arithmetic** when each term is the term before it plus a fixed number d, the **common difference**:

$$a_{n+1} = a_n + d$$

The difference may be negative: 100, 93, 86, 79 has $$d = -7$$.

To get from the first term to the n-th you take $$n - 1$$ steps, not n. It is the fence post of lesson 5.1 again: n posts, $$n - 1$$ gaps. So the position rule is

$$a_n = a_1 + (n-1)\,d$$

Test it on $$n = 1$$: no steps, and it gives $$a_1$$. Multiplied out it is $$a_n = d\,n + (a_1 - d)$$, a line with the slope d (lesson 1.6). An arithmetic sequence is a straight line that is looked at only above the whole numbers. That gives the test for a list of numbers: it is arithmetic when the differences of neighbours are all equal, as in lesson 3.9.

The same counting of steps works between any two terms:

$$a_n = a_m + (n - m)\,d$$

For example, an arithmetic sequence has $$a_5 = 23$$ and $$a_{12} = 51$$. From the 5th term to the 12th there are 7 steps, and they add 28. So $$d = 4$$. Going back 4 steps from the 5th term: $$a_1 = 23 - 4 \cdot 4 = 7$$. And the hundredth term is $$a_{100} = 7 + 99 \cdot 4 = 403$$.

### Step 3: The sum of an arithmetic sequence. Pair the ends

A driller charges 90 dollars for the first metre of a well and 6 dollars more for every further metre, because deep metres are harder. What does a well of 80 metres cost?

The prices are arithmetic with $$a_1 = 90$$ and $$d = 6$$. The last metre costs $$a_{80} = 90 + 79 \cdot 6 = 564$$ dollars. The cost of the well is the sum

$$S = 90 + 96 + 102 + \dots + 558 + 564$$

Problem 12 of lesson 5.1 added the numbers from 1 to 100 by writing the sum a second time, backwards, below itself. The same works here.

$$\begin{aligned} S &= \;\;90 + \;\;96 + 102 + \dots + 558 + 564 \\ S &= 564 + 558 + 552 + \dots + \;\;96 + \;\;90 \end{aligned}$$

Every column adds up to 654. Going to the right, the upper number gains 6 and the lower number loses 6, so the column total cannot change. There are 80 columns.

$$2S = 80 \cdot 654 \qquad\text{so}\qquad S = \frac{80 \cdot 654}{2} = 26{,}160$$

The well costs 26,160 dollars. Nothing in this depended on the numbers. For any arithmetic sequence, the k-th term from the front is $$a_1 + (k-1)d$$ and the k-th term from the back is $$a_n - (k-1)d$$. Their sum is $$a_1 + a_n$$, for every k. So

$$S_n = a_1 + a_2 + \dots + a_n = \frac{n\,(a_1 + a_n)}{2}$$

{% include figure.html name="seq-staircase" caption="A staircase and the same staircase upside down fill a rectangle. The rectangle has n columns, and each is as high as the first and the last term together." %}

Say the formula as a sentence: **the sum is the number of terms times the mean of the first and the last term.** The mean of the first and the last is therefore the mean of all the terms. A metre of the well costs $$\tfrac{90 + 564}{2} = 327$$ dollars on average.

When the last term is not known, put $$a_n = a_1 + (n-1)d$$ into the formula:

$$S_n = \frac{n}{2}\,\bigl(2a_1 + (n-1)\,d\bigr)$$

One sum of this kind is worth knowing by sight. The odd numbers 1, 3, 5 and so on are arithmetic, and the n-th is $$2n - 1$$. Their sum is

$$1 + 3 + 5 + \dots + (2n - 1) = \frac{n\,(1 + 2n - 1)}{2} = n^2$$

{% include figure.html name="seq-odd-square" caption="The sum of the first n odd numbers is n squared. Each odd number is the next layer around the square." %}

### Step 4: Geometric sequences

A sequence is **geometric** when each term is the term before it times a fixed number r, the **common ratio**:

$$a_{n+1} = r\,a_n$$

Again there are $$n - 1$$ steps from the first term to the n-th, and each step is a multiplication by r:

$$a_n = a_1\,r^{\,n-1}$$

This is an exponential function of n (Stage 4), looked at only above the whole numbers. The test for a list: it is geometric when the ratios of neighbours are all equal. The ratio decides how the sequence behaves. The table takes a positive first term.

| Ratio | The terms | Example |
| --- | --- | --- |
| $$r > 1$$ | grow, faster and faster | 3, 6, 12, 24 |
| $$r = 1$$ | are all equal | 5, 5, 5, 5 |
| $$0 < r < 1$$ | shrink towards 0 and never reach it | 200, 120, 72, 43.2 |
| $$r < 0$$ | change their sign at every step | 5, −10, 20, −40 |

Two terms fix a geometric sequence as well, with one catch. Take $$a_3 = 18$$ and $$a_6 = 486$$. Three steps multiply by $$\tfrac{486}{18} = 27$$, so $$r^3 = 27$$ and $$r = 3$$. Going back two steps: $$a_1 = \tfrac{18}{9} = 2$$. The tenth term is $$a_{10} = 2 \cdot 3^9 = 39{,}366$$.

The catch: an even number of steps leaves the sign of r open. From $$a_2 = 12$$ and $$a_4 = 48$$ you get $$r^2 = 4$$, and that is true of $$r = 2$$ and of $$r = -2$$. Both give an honest geometric sequence: 6, 12, 24, 48, and −6, 12, −24, 48.

The third row of the table is the drug. What is left of one tablet after k periods of 8 hours is $$200 \cdot 0.6^{\,k}$$: 200, 120, 72, 43.2 and so on, a geometric sequence with $$r = 0.6$$.

### Step 5: The sum of a geometric sequence. Multiply and subtract

Pairing the ends does not work for a geometric sequence. For 200, 120, 72, 43.2 the outer pair adds up to 243.2 and the inner pair to 192.

A different copy of the sum is needed, and the step rule says which. Multiplying a geometric sequence by r turns every term into the next one. So r times the sum is the same sum, moved one place along.

{% include figure.html name="seq-geo-shift" caption="Multiplied by r, the sum slides one place to the right. Subtracting removes every term that has a partner." %}

Write a for the first term, and take n terms.

$$\begin{aligned} S &= a + ar + ar^2 + \dots + ar^{\,n-1} \\ r\,S &= \phantom{a + {}} ar + ar^2 + \dots + ar^{\,n-1} + ar^{\,n} \end{aligned}$$

Subtract the second line from the first. Everything cancels except the first term of S and the last term of rS:

$$\begin{aligned} &S - r\,S = a - ar^{\,n} \\[4pt] &\text{so}\quad S\,(1 - r) = a\,(1 - r^{\,n}) \end{aligned}$$

$$\begin{aligned} &S_n = a + ar + \dots + ar^{\,n-1} = \frac{a\,(1 - r^{\,n})}{1 - r} \\[4pt] &(r \ne 1) \end{aligned}$$

Four remarks on this formula.

- **The exponent is the number of terms.** The last term has the exponent $$n - 1$$, and the formula has n. The shifted copy reached one place further.
- **For $$r = 1$$ it fails,** because it divides by zero. Then all terms are equal, and the sum is $$n\,a$$ by rule 3 of lesson 5.1.
- **For $$r > 1$$ both brackets are negative.** Multiply top and bottom by −1 and use $$\tfrac{a\,(r^{\,n} - 1)}{r - 1}$$. It is the same formula.
- **Test it on a small case.** $$1 + 2 + 4 + 8$$ has $$a = 1$$, $$r = 2$$, $$n = 4$$: $$\tfrac{2^4 - 1}{2 - 1} = 15$$. In general $$1 + 2 + \dots + 2^{\,n-1} = 2^{\,n} - 1$$: the sum of the powers of 2 is one less than the next power, as problem 1 of lesson 5.1 found.

Now the tablets. Right after tablet number n, the body holds all of the newest tablet, 0.6 of the one before, and so on, down to $$0.6^{\,n-1}$$ of the first. That is a geometric sum with $$a = 200$$, $$r = 0.6$$ and n terms.

$$A_n = \frac{200\,(1 - 0.6^{\,n})}{1 - 0.6} = 500\,(1 - 0.6^{\,n})$$

| Right after tablet | 1 | 2 | 3 | 5 | 10 | 90 |
| --- | --- | --- | --- | --- | --- | --- |
| mg in the body | 200 | 320 | 392 | 461.1 | 497.0 | 500.0 |

The value for 90 tablets is not quite 500. It falls short by $$500 \cdot 0.6^{90}$$, which is about $$5 \cdot 10^{-18}$$ mg. And that settles the question for every n at once. The power $$0.6^{\,n}$$ is positive, so the bracket is below 1 and $$A_n$$ is below 500. The level never reaches 500 mg, and it stays well away from 600. The tablets are safe for a month, and for a year.

{% include figure.html name="seq-dose" caption="The level climbs with the first tablets and then swings between two limits. Each peak is a geometric sum with one more term." %}

Just before the next tablet, 60% of $$A_n$$ is left, and that comes closer and closer to 300 mg. In the long run the level swings between 300 and 500.

The 500 can be checked without any formula. When the level has stopped climbing, the body must remove in 8 hours exactly what one tablet brings. It removes 40% of the peak, so 40% of the peak is 200 mg, and the peak is 500 mg.

### Step 6: Running the formulas backwards

Each sum formula ties four quantities together: the first term, the step or the ratio, the number of terms, and the sum. Any three of them give the fourth. The interesting case is an unknown n.

**In an arithmetic sum, n sits in a quadratic equation** (lesson 1.8). How deep can the driller go for 10,000 dollars?

$$\begin{aligned} &\frac{n}{2}\,\bigl(2 \cdot 90 + 6\,(n-1)\bigr) = 10{,}000 \\[4pt] &\text{so}\quad 3n^2 + 87n - 10{,}000 = 0 \end{aligned}$$

$$\begin{aligned} n &= \frac{-87 + \sqrt{87^2 + 12 \cdot 10{,}000}}{6} \\[4pt] &= \frac{-87 + \sqrt{127{,}569}}{6} \end{aligned}$$

$$n \approx \frac{-87 + 357.17}{6} \approx 45.03$$

The other root is negative and counts no metres. A number of metres is whole, so round down to 45 and check: $$S_{45} = \tfrac{45}{2}(180 + 264) = 9{,}990$$ dollars. The 46th metre would bring the bill to 10,350.

**In a geometric sum, n sits in an exponent** (lesson 4.5). After which tablet is the level above 450 mg?

$$500\,(1 - 0.6^{\,n}) > 450 \qquad\text{so}\qquad 0.6^{\,n} < 0.1$$

$$n > \frac{\ln 0.1}{\ln 0.6} \approx 4.51$$

The inequality turned round in the last step, because $$\ln 0.6$$ is negative. So it is the fifth tablet. Check: $$A_4 = 435.2$$ and $$A_5 = 461.1$$.

In both cases the answer of the algebra is not a whole number, and the answer to the question is. Round in the direction that the question asks for, and check the two neighbours.

### Step 7: The term in the middle. Two kinds of mean

Take three neighbours a, b, c in an arithmetic sequence. The two steps are equal: $$b - a = c - b$$. Solve for b:

$$b = \frac{a + c}{2}$$

The middle term is the **arithmetic mean** of its neighbours. Now three neighbours in a geometric sequence. The two ratios are equal: $$\tfrac{b}{a} = \tfrac{c}{b}$$, so $$b^2 = ac$$. For positive terms

$$b = \sqrt{a\,c}$$

The middle term is the **geometric mean** of its neighbours. The name is old: $$\sqrt{ac}$$ is the side of the square that has the same area as a rectangle with the sides a and c, and finding that square was a problem of geometry.

Which mean is the right one for a set of numbers? The one that matches how the numbers act together. Amounts that are added call for the arithmetic mean. Factors that are multiplied call for the geometric mean.

A fund gains 50% in one year and loses 50% in the next. The arithmetic mean of the two factors, 1.5 and 0.5, is 1, as if nothing had happened. But 1,000 dollars became 1,500 and then 750. The geometric mean is $$\sqrt{1.5 \cdot 0.5} = \sqrt{0.75} \approx 0.866$$. That is the factor which, used in both years, gives the same result: $$1{,}000 \cdot 0.866^2 = 750$$. On average the fund lost 13.4% a year.

For n factors, the geometric mean is the n-th root of their product, $$\sqrt[n]{\prod a_k}$$, with the product sign of lesson 5.1. For positive numbers it is never larger than the arithmetic mean, and it is equal only when all the numbers are equal. Lesson 5.10 proves that.

### Step 8: Term or total, and which n?

The formulas are short. The mistakes happen before them, in three decisions.

**Is the sequence of this kind at all?** Check the differences or the ratios on at least three terms. Two terms fit both kinds, and many others. And a real sequence keeps its rule only as long as its cause lasts. The driller's price list ends where the rock begins.

**Is the question about a term or about a total?** "What does the 80th metre cost?" is answered by 564 dollars. "What does a well of 80 metres cost?" is answered by 26,160. Everyday language blurs the two: "in year 10", "by year 10", "after 10 years", "over 10 years". Decide which one is meant before you write anything.

**Which n?** Count the terms as in lesson 5.1, last minus first plus 1. And ask whether the first term has had no step or one step. A balance "after n years" has been multiplied n times. The n-th term of a list that starts with today's balance has been multiplied $$n - 1$$ times.

Here are the two kinds side by side.

| | Arithmetic | Geometric |
| --- | --- | --- |
| Step rule | $$a_{n+1} = a_n + d$$ | $$a_{n+1} = r\,a_n$$ |
| Position rule | $$a_n = a_1 + (n-1)\,d$$ | $$a_n = a_1\,r^{\,n-1}$$ |
| Test | equal differences | equal ratios |
| Graph | points on a line | points on an exponential curve |
| Sum of n terms | $$\dfrac{n\,(a_1 + a_n)}{2}$$ | $$\dfrac{a_1\,(1 - r^{\,n})}{1 - r}$$ |
| Middle of three | $$\dfrac{a + c}{2}$$ | $$\sqrt{a\,c}$$ |

## Why it works

Both sum formulas come from one move: let the sum meet a copy of itself, arranged so that the awkward part disappears.

For an arithmetic sum the copy is the sum backwards. A term and its partner from the other end differ from the first and the last by the same number of steps, in opposite directions, so what one has gained the other has lost. Every pair is the same, and a sum of equal terms is a count.

For a geometric sum the copy is the sum times r. The step rule says that this is the same list one place further on, so all the inner terms meet their equals and cancel. Two terms are left over.

Neither move needs more than the rules of lesson 5.1: the order of the terms does not matter, and a factor may be taken into a sum.

The two kinds of sequence are closer than they look. Take the logarithm of a geometric sequence with positive terms:

$$\log a_n = \log a_1 + (n-1)\,\log r$$

That is an arithmetic sequence with the first term $$\log a_1$$ and the step $$\log r$$. It is the reason why an exponential is a straight line on a log axis (lesson 4.7). It also explains the two means: the logarithm of the geometric mean of some numbers is the arithmetic mean of their logarithms.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Each derivation is three lines. If you are not sure whether the exponent is n or n − 1, or whether the sum has n or n + 1 terms, do not search your memory. Write the sum with three terms and derive the formula, or test the formula you remember on n = 1, where it must give the first term, and on n = 2.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: How much paper is left on the roll?

A roll of paper for a receipt printer has an empty core with a radius of 2 cm. The full roll has a radius of 6 cm, and the paper is 0.1 mm thick.

(a) How long is the paper? (b) A used roll has a radius of 4.5 cm. Which share of the paper is left?

**Asked.** A length, as the total of the lengths of all turns, and the same for a part of the roll.

**Plan.** Each turn is nearly a circle, and a circle with the radius R has the length $$2\pi R$$. Measure the radius to the middle of the paper: a turn is a little shorter on its inner face and a little longer on its outer face, and the middle is the fair value between the two. From one turn to the next the radius grows by the thickness of the paper, so the lengths of the turns grow by a fixed step: they are arithmetic. Count the turns, find the first and the last length, and use "number of terms times the mean of the first and the last".

**Work.**

(a) The paper fills the radii from 2 cm to 6 cm, which is 4 cm, and one turn is 0.01 cm thick: 400 turns.

The middle of the first turn has the radius 2.005 cm, and its length is $$2\pi \cdot 2.005 \approx 12.598$$ cm. Each turn has a radius that is 0.01 cm larger, so the step is $$d = 2\pi \cdot 0.01 \approx 0.0628$$ cm. The middle of the last turn has the radius 5.995 cm, and its length is $$2\pi \cdot 5.995 \approx 37.668$$ cm.

$$\begin{aligned} S_{400} &= \frac{400\,(12.598 + 37.668)}{2} \\[4pt] &= 400 \cdot 25.133 \\[4pt] &\approx 10{,}053 \text{ cm} \end{aligned}$$

{% include figure.html name="seq-roll" caption="The turns laid out flat. Their lengths grow by the same step, so the mean length is the mean of the shortest and the longest." %}

(b) Between the radii 2 cm and 4.5 cm there are $$\tfrac{2.5}{0.01} = 250$$ turns. The first is 12.598 cm long as before, and the last has the radius 4.495 cm and the length $$2\pi \cdot 4.495 \approx 28.243$$ cm.

$$\begin{aligned} &S_{250} = \frac{250\,(12.598 + 28.243)}{2} \approx 5{,}105 \text{ cm} \\[4pt] &\frac{5{,}105}{10{,}053} \approx 51\% \end{aligned}$$

**Close.** There is a second route to (a), and it shares nothing with the first. Seen from the side, the paper covers a ring with the area $$\pi\,(6^2 - 2^2) \approx 100.53$$ square centimetres. Rolled out, the same paper is a strip 0.01 cm thick, and its side has the area length times 0.01. So the length is $$\tfrac{100.53}{0.01} = 10{,}053$$ cm. The two routes agree. In (b), the paper that is left fills 2.5 cm of the 4 cm between core and rim, which is 62.5%, and yet it is only 51% of the length. That is right as well: the turns that are gone were the long ones.

**Answer:** (a) about 100.5 m. (b) About 51 m, which is 51% of the paper.

### Example 2: A savings plan

You pay 300 dollars into an account at the start of every month, for 10 years. The account pays 0.4% interest a month on everything that is in it. How much is in the account at the end of the tenth year?

**Asked.** A total of 120 deposits, each of which has grown for a different time.

**Plan.** Follow one deposit. A deposit that has been in the account for k months has been multiplied by 1.004 k times. The last deposit has had 1 month, and the first has had 120. Listed from the last deposit to the first, the values are a geometric sequence. Find its first term, its ratio and its number of terms, and use the sum formula.

**Work.**

<details class="check" markdown="1">
<summary>Your move: what is the last deposit worth at the end? And the first one? Then open.</summary>

The last deposit earns interest once: $$300 \cdot 1.004 = 301.20$$ dollars.

The first deposit earns interest 120 times: $$300 \cdot 1.004^{120}$$. With $$1.004^{120} = e^{120\,\ln 1.004} \approx e^{0.47904} \approx 1.61453$$ it is worth 484.36 dollars.

</details>

<details class="check" markdown="1">
<summary>Your move: write the total as a sum. Name a, r and n. Then open.</summary>

$$\begin{aligned} S &= 300 \cdot 1.004 + 300 \cdot 1.004^2 + \dots \\[4pt] &\quad {} + 300 \cdot 1.004^{120} \end{aligned}$$

The first term is $$a = 301.20$$. Each term is 1.004 times the one before, so $$r = 1.004$$. The exponents run from 1 to 120, so there are $$n = 120$$ terms.

</details>

<details class="check" markdown="1">
<summary>Your move: compute the sum. Then open.</summary>

The ratio is above 1, so use the form with $$r^{\,n} - 1$$ on top.

$$\begin{aligned} S &= \frac{301.20\,(1.004^{120} - 1)}{1.004 - 1} = \frac{301.20 \cdot 0.61453}{0.004} \\[4pt] &= 301.20 \cdot 153.632 \approx 46{,}274 \end{aligned}$$

</details>

**Close.** Two bounds hold the answer in. You paid in $$120 \cdot 300 = 36{,}000$$ dollars, and the total must be more than that. If all 36,000 had been in the account from the first day, they would have grown to $$36{,}000 \cdot 1.61453 \approx 58{,}123$$, and the total must be less than that. It lies between the two, and nearer to the lower one, because a deposit was in the account for only half of the ten years on average.

**Answer:** about 46,274 dollars, of which 36,000 were paid in and about 10,274 are interest.

### Example 3: Off the happy path. The hall that should have lasted 27 years

The archive of a research institute used 1 petabyte of storage in its first year. In every year since, it has used twice as much as in the year before. Four years have passed, and a new hall with room for 100 petabytes has just been opened.

At the planning meeting the manager says: "In four years we have used 15 petabytes. So 100 petabytes will last about 27 years." The engineer says: "No. This year alone we used 8. It will last twelve and a half years."

Who is right? When is the hall full?

Here is the plan. Work it before you open the solution.

**Plan.** The use of a year is a term of a geometric sequence. The use up to a year is a sum. Write both with n, and find the n at which the total since the opening reaches 100.

<details class="check" markdown="1">
<summary>Solution</summary>

**The wrong turns.** The manager divides: 15 petabytes in 4 years is 3.75 a year, and $$\tfrac{100}{3.75} \approx 26.7$$ years. The engineer divides as well: $$\tfrac{100}{8} = 12.5$$ years. Both let the future use be the same every year. The manager takes the mean of the past for it, and the engineer takes the last term. Each has replaced a geometric sequence by a constant one, and neither has asked what the step rule does next.

*How to notice:* test the claim on the very next year. The rule says that year 5 uses 16 petabytes. That is more than the 15 of all four years so far.

**The sequence and its sum.** The use in year k is $$a_k = 2^{\,k-1}$$: 1, 2, 4, 8. The total after n years is a geometric sum with $$a = 1$$ and $$r = 2$$:

$$S_n = \frac{2^{\,n} - 1}{2 - 1} = 2^{\,n} - 1$$

Check: $$S_4 = 15$$. The hall is full when the total has grown by 100, to 115.

$$\begin{aligned} &2^{\,n} - 1 = 115 \\[4pt] &\text{so}\quad n = \log_2 116 = \frac{\ln 116}{\ln 2} \approx 6.86 \end{aligned}$$

The total passes 115 during year 7. Year by year: year 5 uses 16, year 6 uses 32, and that is 48 of the 100. Year 7 needs 64, and only 52 are left.

{% include figure.html name="seq-storage" caption="With a doubling, every year uses more than all the years before it together. The total of the past is always one less than the use of the present year." %}

**Check.** $$S_6 = 63$$ and $$S_7 = 127$$, and 115 lies between them.

**Answer:** neither is right. The hall is full in the third year after its opening, less than three years from now. With a doubling, the past total says almost nothing about the future: the grey bar of the figure, all of history, is always shorter than the present year. Problem 13 shows what is left of this for slower growth.

</details>

## What people get wrong

- **"The n-th term is the first term plus n steps."** It is $$n - 1$$ steps, and $$n - 1$$ factors r in a geometric sequence. *How to notice:* put in n = 1. The formula must give the first term.
- **A term is given where a total was asked,** or the other way round. *How to notice:* read the question again for the words "in", "after", "over" and "altogether", and say in a sentence what your number counts.
- **The number of terms is taken from the last exponent.** $$1 + 2 + 4 + \dots + 2^{10}$$ has 11 terms. *How to notice:* last minus first plus 1, with the exponents as the index.
- **"It starts 3, 6, so it doubles."** Two terms fit an arithmetic sequence, a geometric one and many others. *How to notice:* ask for a third term and test differences and ratios.
- **"It loses 40% each time, so after three times it is gone."** A fixed percentage is a factor, and a geometric sequence with positive terms never reaches zero. *How to notice:* work out two steps by hand.
- **Growth rates are averaged with the arithmetic mean.** *How to notice:* apply your average factor to all the periods and compare with the true end value.
- **"r squared is 4, so r is 2."** *How to notice:* count the steps between the two given terms. If the count is even, there are two ratios.
- **The past total is used to predict a growing sequence.** *How to notice:* compute the next term by the step rule and set it beside the total so far.

## Your turn

Thirteen problems. Each solution is folded. Work the problem first, then open it.

### Warm-up

**1.** For each list, say whether it is arithmetic, geometric or neither. Give d or r, and the term that is asked for.

(a) 7, 11, 15, 19, … the 20th term (b) 3, 6, 12, 24, … the 10th term (c) 100, 93, 86, 79, … the 20th term (d) 81, 27, 9, 3, … the 10th term (e) 1, 4, 9, 16, … the 20th term (f) 5, −10, 20, −40, … the 10th term

<details class="check" markdown="1">
<summary>Solution</summary>

Test the differences first and then the ratios.

(a) Differences 4, 4, 4: arithmetic with $$d = 4$$. $$a_{20} = 7 + 19 \cdot 4 = 83$$.

(b) Ratios 2, 2, 2: geometric with $$r = 2$$. $$a_{10} = 3 \cdot 2^9 = 1{,}536$$.

(c) Differences −7, −7, −7: arithmetic with $$d = -7$$. $$a_{20} = 100 - 19 \cdot 7 = -33$$.

(d) Ratios $$\tfrac{1}{3}$$: geometric with $$r = \tfrac{1}{3}$$. $$a_{10} = \tfrac{81}{3^9} = \tfrac{3^4}{3^9} = \tfrac{1}{243}$$.

(e) Differences 3, 5, 7 and ratios 4, 2.25, 1.78: neither. The terms are the squares, and $$a_{20} = 400$$.

(f) Ratios −2: geometric with $$r = -2$$. $$a_{10} = 5 \cdot (-2)^9 = -2{,}560$$.

**Check.** The number of steps is one less than the position each time: 19 steps to the 20th term and 9 factors to the 10th. In (f) the terms at even positions are negative, and the tenth is.

**Answer:** (a) 83. (b) 1,536. (c) −33. (d) 1/243. (e) neither, and 400. (f) −2,560.

</details>

**2.** Two terms are given.

(a) An arithmetic sequence has $$a_4 = 10$$ and $$a_{10} = 34$$. Find d, $$a_1$$ and $$a_{50}$$. (b) A geometric sequence has $$a_2 = 6$$ and $$a_5 = 162$$. Find r, $$a_1$$ and $$a_8$$. (c) A geometric sequence has $$a_2 = 12$$ and $$a_4 = 48$$. Find $$a_5$$ and $$a_6$$, or say that they cannot be found.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Six steps add 24, so $$d = 4$$. Three steps back from the 4th term: $$a_1 = 10 - 12 = -2$$. Then $$a_{50} = -2 + 49 \cdot 4 = 194$$.

(b) Three steps multiply by $$\tfrac{162}{6} = 27$$, so $$r = 3$$. One step back: $$a_1 = 2$$. Then $$a_8 = 2 \cdot 3^7 = 4{,}374$$.

(c) Two steps multiply by 4, so $$r^2 = 4$$, and r is 2 or −2. The fifth term is one step after the fourth: $$48 \cdot 2 = 96$$ or $$48 \cdot (-2) = -96$$. It cannot be decided which. The sixth term is two steps after the fourth: $$48 \cdot r^2 = 48 \cdot 4 = 192$$ in both cases.

**Check.** (a) $$a_{10} = -2 + 9 \cdot 4 = 34$$. (b) $$a_5 = 2 \cdot 3^4 = 162$$. (c) The two sequences are 6, 12, 24, 48, 96, 192 and −6, 12, −24, 48, −96, 192. They agree at every even position.

**Answer:** (a) $$d = 4$$, $$a_1 = -2$$, $$a_{50} = 194$$. (b) $$r = 3$$, $$a_1 = 2$$, $$a_8 = 4{,}374$$. (c) $$a_5$$ is 96 or −96 and cannot be decided. $$a_6 = 192$$.

</details>

**3.** Arithmetic sums.

(a) $$7 + 11 + 15 + \dots + 83$$ (b) The sum of the first 50 odd numbers. (c) $$100 + 93 + 86 + \dots$$, as long as the terms are positive. (d) $$\sum_{k=10}^{40}(3k + 2)$$

<details class="check" markdown="1">
<summary>Solution</summary>

Each time: count the terms, find the first and the last, and multiply the count by their mean.

(a) From problem 1, 83 is the 20th term. $$S = \tfrac{20\,(7 + 83)}{2} = 900$$.

(b) $$50^2 = 2{,}500$$, by the formula for the odd numbers.

(c) The terms are $$100 - 7(n-1)$$. This is positive as long as $$7(n-1) < 100$$, so $$n - 1 \le 14$$ and $$n \le 15$$. The last positive term is $$a_{15} = 2$$. $$S = \tfrac{15\,(100 + 2)}{2} = 765$$.

(d) The number of terms is $$40 - 10 + 1 = 31$$. The first is $$3 \cdot 10 + 2 = 32$$, and the last is $$3 \cdot 40 + 2 = 122$$. $$S = \tfrac{31\,(32 + 122)}{2} = 31 \cdot 77 = 2{,}387$$.

**Check.** (b) by the general formula: the 50th odd number is 99, and $$\tfrac{50\,(1 + 99)}{2} = 2{,}500$$. (c) The next term would be −5, so stopping at 15 terms is right. (d) The mean term, 77, is the term in the middle, at $$k = 25$$: $$3 \cdot 25 + 2 = 77$$.

**Answer:** 900, 2,500, 765 and 2,387.

</details>

**4.** Geometric sums.

(a) $$3 + 6 + 12 + \dots$$, ten terms. (b) $$81 + 27 + 9 + \dots$$, eight terms. (c) $$5 - 10 + 20 - \dots$$, nine terms. (d) $$\sum_{k=0}^{n} 2^k$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$a = 3$$, $$r = 2$$, $$n = 10$$: $$\tfrac{3\,(2^{10} - 1)}{2 - 1} = 3 \cdot 1{,}023 = 3{,}069$$.

(b) $$a = 81$$, $$r = \tfrac{1}{3}$$, $$n = 8$$:

$$\frac{81\,\left(1 - \tfrac{1}{3^8}\right)}{1 - \tfrac{1}{3}} = \frac{3}{2} \cdot 81 \cdot \frac{6{,}560}{6{,}561} = \frac{3{,}280}{27} \approx 121.48$$

(c) $$a = 5$$, $$r = -2$$, $$n = 9$$. Watch the signs: $$(-2)^9 = -512$$, and $$1 - r = 3$$.

$$\frac{5\,(1 - (-512))}{3} = \frac{5 \cdot 513}{3} = 855$$

(d) The index runs from 0 to n, so there are $$n + 1$$ terms, with $$a = 1$$ and $$r = 2$$:

$$\sum_{k=0}^{n} 2^k = \frac{2^{\,n+1} - 1}{2 - 1} = 2^{\,n+1} - 1$$

**Check.** (b) by hand: $$81 + 27 + 9 + 3 + 1 = 121$$, and $$\tfrac{1}{3} + \tfrac{1}{9} + \tfrac{1}{27} = \tfrac{13}{27} \approx 0.48$$. (c) The terms are 5, −10, 20, −40, 80, −160, 320, −640, 1,280. The positive ones add up to 1,705, the negative ones to −850, and $$1{,}705 - 850 = 855$$. (d) For $$n = 2$$: $$1 + 2 + 4 = 7 = 2^3 - 1$$.

**Answer:** (a) 3,069. (b) 3,280/27, about 121.48. (c) 855. (d) $$2^{\,n+1} - 1$$.

</details>

**5.** Means.

(a) Put three numbers between 10 and 30, so that the five numbers are arithmetic. (b) Put three positive numbers between 2 and 162, so that the five numbers are geometric. (c) Find the arithmetic mean and the geometric mean of 4 and 9. (d) A price rises by 20% in one year and by 80% in the next. By what percentage did it rise in a year, on average?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) From the first to the fifth number there are 4 steps, and they add 20: $$d = 5$$. The numbers are 15, 20 and 25.

(b) Four steps multiply by 81: $$r^4 = 81$$, and the positive ratio is 3. The numbers are 6, 18 and 54.

(c) $$\tfrac{4 + 9}{2} = 6.5$$ and $$\sqrt{4 \cdot 9} = 6$$.

(d) The factors are 1.2 and 1.8. They are multiplied, so the geometric mean is the right one: $$\sqrt{1.2 \cdot 1.8} = \sqrt{2.16} \approx 1.470$$. The price rose by 47.0% a year on average, not by 50%.

**Check.** (a) The middle number, 20, is the mean of 10 and 30. (b) The middle number, 18, is $$\sqrt{2 \cdot 162} = \sqrt{324}$$. (c) The geometric mean is the smaller one, as Step 7 said. (d) Two years at 47.0%: $$1.470^2 \approx 2.16$$, which is $$1.2 \cdot 1.8$$. Two years at 50% would give 2.25.

**Answer:** (a) 15, 20, 25. (b) 6, 18, 54. (c) 6.5 and 6. (d) About 47.0%.

</details>

### In the wild

**6.** A stone is dropped into a mine shaft. It falls 4.9 m in the first second, 14.7 m in the second, 24.5 m in the third and 34.3 m in the fourth.

(a) Which kind of sequence is this? Give the distance in the n-th second. (b) Find the total distance after n seconds. (c) The stone hits the bottom after exactly 5 seconds. How deep is the shaft, and which share of the depth did the stone cover in the last second? (d) Divide the four distances by the first one. Which numbers appear, and what do the totals become?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The differences are 9.8, 9.8 and 9.8: arithmetic with $$a_1 = 4.9$$ and $$d = 9.8$$.

$$a_n = 4.9 + 9.8\,(n-1) = 9.8\,n - 4.9$$

(b) Number of terms times the mean of the first and the last:

$$S_n = \frac{n\,(4.9 + 9.8\,n - 4.9)}{2} = 4.9\,n^2$$

(c) $$S_5 = 4.9 \cdot 25 = 122.5$$ m. The fifth second covers $$a_5 = 49 - 4.9 = 44.1$$ m, which is $$\tfrac{44.1}{122.5} = 36\%$$ of the depth, in one fifth of the time.

(d) $$4.9 : 14.7 : 24.5 : 34.3 = 1 : 3 : 5 : 7$$, the odd numbers. The totals are then $$1 : 4 : 9 : 16$$, the squares, as in the figure of Step 3. Galileo published this pattern in 1638.

**Check.** The four given distances add up to 78.4 m, and $$4.9 \cdot 4^2 = 78.4$$. A question about "the fifth second" asks for a term, and a question about "after 5 seconds" asks for a total. Here both were needed.

**Answer:** (a) Arithmetic, $$9.8\,n - 4.9$$ metres. (b) $$4.9\,n^2$$ metres. (c) 122.5 m deep, and 36% of it in the last second. (d) The odd numbers, and the totals are the squares.

</details>

**7.** A knockout tournament starts with 128 players. In every round the players are paired, and the loser of each match is out.

(a) How many matches are there in each round, and how many rounds? (b) Find the total number of matches with the sum formula. (c) Find it again without any formula, by asking what a match does. (d) How many matches does a knockout tournament with 100 players need, if players without a partner go through to the next round?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 64 matches, then 32, 16, 8, 4, 2 and 1. That is a geometric sequence with $$a = 64$$ and $$r = \tfrac{1}{2}$$, and it has 7 terms: 7 rounds.

(b)

$$S_7 = \frac{64\,\left(1 - \tfrac{1}{2^7}\right)}{1 - \tfrac{1}{2}} = 128 \cdot \frac{127}{128} = 127$$

(c) Every match sends exactly one player out. At the end 127 of the 128 players are out. So there were 127 matches.

(d) The rounds are no longer a geometric sequence: 100 players give 50 matches, then 25, then 12 with one player waiting, and so on. The formula of (b) does not apply. The argument of (c) does: 99 players have to go out, so there are 99 matches.

**Check.** (b) and (c) agree. For (d), round by round: 100 players play 50 matches. 50 play 25. Of 25, one waits and 24 play 12, which leaves 13. Of 13, one waits and 12 play 6, which leaves 7. Then 3 matches leave 4, then 2 matches, then 1. $$50 + 25 + 12 + 6 + 3 + 2 + 1 = 99$$.

**Answer:** (a) 64, 32, 16, 8, 4, 2, 1 in 7 rounds. (b) and (c) 127. (d) 99. A formula covers the cases it was derived for. An argument about what each step does can reach further.

</details>

**8.** A drug is given every 12 hours. Between two doses the body removes 30% of the amount in it. The drug works above 20 mg in the body and is harmful above 50 mg.

(a) Each dose is D milligrams. Show that right after the n-th dose the body holds $$\tfrac{D\,(1 - 0.7^{\,n})}{0.3}$$ mg. (b) In the long run, between which two values does the level swing? For which doses D does this long-run swing stay between 20 and 50 mg? (c) Take D = 12 mg. After which dose is the peak above 95% of its long-run value? (d) Doctors sometimes give a larger first dose. How large must it be, with D = 12 afterwards, so that the peak is at its long-run value from the start?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The body keeps 70% from one dose to the next. Right after the n-th dose it holds the newest dose and what is left of the others: $$D + 0.7D + \dots + 0.7^{\,n-1}D$$. That is a geometric sum with $$a = D$$, $$r = 0.7$$ and n terms.

$$\frac{D\,(1 - 0.7^{\,n})}{1 - 0.7} = \frac{D\,(1 - 0.7^{\,n})}{0.3}$$

(b) The power $$0.7^{\,n}$$ shrinks towards 0, so the peaks climb towards $$\tfrac{D}{0.3}$$ and stay below it. Just before a dose, 70% of the peak is left, so the low points climb towards $$\tfrac{0.7\,D}{0.3}$$. The two conditions:

$$\begin{aligned} &\frac{D}{0.3} \le 50 \;\text{ gives }\; D \le 15 \\[4pt] &\frac{0.7\,D}{0.3} > 20 \;\text{ gives }\; D > 8.57 \end{aligned}$$

Any dose above 8.57 mg and up to 15 mg will do in the long run.

(c) The peak after n doses is the share $$1 - 0.7^{\,n}$$ of its long-run value.

$$\begin{aligned} &1 - 0.7^{\,n} > 0.95 \\[4pt] &\text{so}\quad 0.7^{\,n} < 0.05 \\[4pt] &\text{so}\quad n > \frac{\ln 0.05}{\ln 0.7} \approx 8.4 \end{aligned}$$

So it is the ninth dose, which is taken 96 hours after the first.

(d) With D = 12 the long-run peak is $$\tfrac{12}{0.3} = 40$$ mg. Give 40 mg first. After 12 hours 28 mg are left, and the next 12 mg bring the level back to 40. It stays there.

**Check.** (b) With D = 12 the band is 28 to 40 mg, inside 20 to 50. As in Step 5, the long-run peak can be had without the formula: the body must remove one dose between two doses, so 30% of the peak is D. (c) $$1 - 0.7^8 \approx 0.942$$ and $$1 - 0.7^9 \approx 0.960$$. (d) is the balance of (b) again: $$0.7 \cdot 40 + 12 = 40$$.

**Answer:** (b) Between $$\tfrac{0.7D}{0.3}$$ and $$\tfrac{D}{0.3}$$. Doses above 8.57 mg and up to 15 mg. (c) The ninth dose, after four days. (d) 40 mg. Note what is not covered: during the first days the low points are below 20 mg unless the first dose is larger, which is the reason for (d).

</details>

**9.** Find the mistake in each of the three calculations, and give the right result.

(a) "A gym costs 30 dollars in the first month, and the price rises by 2 dollars every month. Month 24 costs 30 + 24 · 2 = 78 dollars, so two years cost 24 · (30 + 78) / 2 = 1,296 dollars."

(b) "1,000 dollars earn 5% a year. At the start of the tenth year the account holds 1,000 · 1.05¹⁰ = 1,628.89 dollars."

(c) "1 + 2 + 4 + … + 2¹⁰ = 2¹⁰ − 1 = 1,023."

<details class="check" markdown="1">
<summary>Solution</summary>

All three count the steps wrongly.

(a) From month 1 to month 24 there are 23 rises. Month 24 costs $$30 + 23 \cdot 2 = 76$$ dollars, and two years cost $$\tfrac{24\,(30 + 76)}{2} = 1{,}272$$ dollars.

(b) At the start of the tenth year, nine years have passed. The account holds $$1{,}000 \cdot 1.05^9 \approx 1{,}551.33$$ dollars. The number given, 1,628.89, is right for the end of the tenth year.

(c) The exponents run from 0 to 10, so there are 11 terms: $$\tfrac{2^{11} - 1}{2 - 1} = 2{,}047$$.

*How to notice:* (a) Put n = 1 into the rule "30 + n · 2". It gives 32 for the first month, which costs 30. (b) Ask what the account holds at the start of the first year: 1,000, with the exponent 0. (c) The sum must be larger than its last term, and 1,023 is smaller than $$2^{10} = 1{,}024$$.

**Check.** (a) by the second form of the formula: $$\tfrac{24}{2}(2 \cdot 30 + 23 \cdot 2) = 12 \cdot 106 = 1{,}272$$.

**Answer:** (a) 76 and 1,272 dollars. (b) 1,551.33 dollars. (c) 2,047.

</details>

**10.** A new service had 3,000 users in its first month and 6,000 in its second.

(a) Forecast month 12, once with an arithmetic sequence and once with a geometric one. Which forecast do the two numbers support? (b) Month 3 brings 10,500 users. Test both kinds. (c) What can be said about month 12 now?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Arithmetic: $$d = 3{,}000$$, so $$a_{12} = 3{,}000 + 11 \cdot 3{,}000 = 36{,}000$$. Geometric: $$r = 2$$, so $$a_{12} = 3{,}000 \cdot 2^{11} = 6{,}144{,}000$$. It cannot be decided. Two terms fit both kinds exactly, and the forecasts differ by a factor of about 170.

(b) Differences: 3,000 and 4,500. They are not equal, so the sequence is not arithmetic. Ratios: 2 and 1.75. They are not equal, so it is not geometric.

(c) Not much, and it is better to say so. The differences are growing, which is faster than arithmetic. The ratios are falling, which is slower than a doubling. If both tendencies went on, month 12 would lie somewhere between 36,000 and 6,144,000. A range that wide is no forecast. Three points do not fix a rule, and more months are needed.

**Check.** The two forecasts of (a) agree on months 1 and 2, as they must: 3,000 and 6,000 in both.

**Answer:** (a) 36,000 or 6,144,000, and the data cannot decide. (b) Neither kind. (c) Only that the growth lies between the two kinds so far. Whoever shows a forecast from two points has chosen the rule, not found it.

</details>

### Stretch

**11.** The arithmetic sum, by the rules of lesson 5.1.

(a) Write the sum of the first n terms of an arithmetic sequence with the sum sign, and show with the rules that it equals $$n\,a_1 + d \cdot \tfrac{n(n-1)}{2}$$. You may use $$\sum_{k=1}^{n}(k-1) = \tfrac{n(n-1)}{2}$$ from problem 11 of lesson 5.1. (b) Show that this is the formula of Step 3. (c) The totals of a sequence are $$S_n = 3n^2 + 5n$$. Find the sequence. Of which kind is it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Split the sum with rule 2, count with rule 3, and take d out with rule 1.

$$\begin{aligned} \sum_{k=1}^{n}\bigl(a_1 + (k-1)\,d\bigr) &= \sum_{k=1}^{n} a_1 \\[4pt] &\quad {} + d\sum_{k=1}^{n}(k-1) \\[4pt] &= n\,a_1 + d \cdot \frac{n\,(n-1)}{2} \end{aligned}$$

(b) Take $$\tfrac{n}{2}$$ out:

$$\begin{aligned} n\,a_1 + \frac{n\,(n-1)\,d}{2} &= \frac{n}{2}\,\bigl(2a_1 + (n-1)\,d\bigr) \\[4pt] &= \frac{n}{2}\,\bigl(a_1 + a_n\bigr) \end{aligned}$$

The last step uses $$a_1 + (n-1)d = a_n$$.

(c) Peel off the last term, as in Step 4 of lesson 5.1: $$a_n = S_n - S_{n-1}$$.

$$\begin{aligned} a_n &= 3n^2 + 5n - 3(n-1)^2 - 5(n-1) \\[4pt] &= 3n^2 + 5n - 3n^2 + 6n - 3 - 5n + 5 = 6n + 2 \end{aligned}$$

For $$n = 1$$ this uses $$S_0$$, the total of no terms, which must be 0. The formula gives 0, because it has no constant term. With $$3n^2 + 5n + 1$$ the first term would be 9 and would not fit the others.

The terms are 8, 14, 20 and so on: arithmetic with $$a_1 = 8$$ and $$d = 6$$.

**Check.** (a) With $$a_1 = 7$$, $$d = 4$$ and $$n = 10$$: $$70 + 4 \cdot 45 = 250$$, and by Step 3, $$\tfrac{10\,(7 + 43)}{2} = 250$$. (c) $$S_1 = 8$$ and $$S_2 = 22 = 8 + 14$$.

**Answer:** (c) $$a_n = 6n + 2$$, an arithmetic sequence. This goes both ways: the totals of an arithmetic sequence are a quadratic in n without a constant term, and every such quadratic is the list of totals of an arithmetic sequence.

</details>

**12.** Products, and what a logarithm does to a geometric sequence.

(a) A geometric sequence has positive terms. Show that the logarithms of its terms are an arithmetic sequence. (b) Show that the product of its first n terms is $$a_1^{\,n}\,r^{\,n(n-1)/2}$$. (c) Compute $$1 \cdot 2 \cdot 4 \cdot \dots \cdot 2^9$$ as a power of 2. (d) Show that the geometric mean of the first n terms is $$\sqrt{a_1\,a_n}$$, and check it on (c).

<details class="check" markdown="1">
<summary>Solution</summary>

(a) By the laws of lesson 4.4:

$$\log a_n = \log\left(a_1\,r^{\,n-1}\right) = \log a_1 + (n-1)\,\log r$$

This is the position rule of an arithmetic sequence with the first term $$\log a_1$$ and the step $$\log r$$.

(b) With the product sign and its rules from lesson 5.1: the constant $$a_1$$ comes out n times, and powers of r are multiplied by adding their exponents.

$$\prod_{k=1}^{n} a_1\,r^{\,k-1} = a_1^{\,n}\; r^{\,0 + 1 + 2 + \dots + (n-1)} = a_1^{\,n}\,r^{\,n(n-1)/2}$$

The exponent of r is an arithmetic sum: n terms, the first is 0 and the last is $$n - 1$$.

(c) Here $$a_1 = 1$$, $$r = 2$$ and $$n = 10$$: $$2^{\,10 \cdot 9/2} = 2^{45}$$.

(d) The geometric mean is the n-th root of the product.

$$\begin{aligned} \left(a_1^{\,n}\,r^{\,n(n-1)/2}\right)^{1/n} &= a_1\,r^{\,(n-1)/2} \\[4pt] &= \sqrt{a_1^2\,r^{\,n-1}} \\[4pt] &= \sqrt{a_1 \cdot a_1 r^{\,n-1}} \\[4pt] &= \sqrt{a_1\,a_n} \end{aligned}$$

For (c): $$\left(2^{45}\right)^{1/10} = 2^{4.5} \approx 22.6$$, and $$\sqrt{1 \cdot 512} \approx 22.6$$.

**Check.** (c) by adding the exponents directly: $$0 + 1 + \dots + 9 = 45$$.

**Answer:** (c) $$2^{45}$$. (d) is the twin of a fact about arithmetic sequences: there the arithmetic mean of all terms is the arithmetic mean of the first and the last. Here the geometric mean of all terms is the geometric mean of the first and the last. The logarithm of (a) turns one statement into the other.

</details>

**13.** How much does the past weigh? A quantity grows by the factor r every year, with $$r > 1$$, and its yearly amounts are $$a_1, a_2, \dots$$

(a) Show that the total of the first n years is $$S_n = \tfrac{a_{n+1} - a_1}{r - 1}$$. (b) What does this say for $$r = 2$$? (c) A country's use of electricity grows by 7% a year. Compare the total of all years so far with next year's use. (d) With 7% a year, compare the use of the next ten years with the total of all years so far.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Start from the sum formula in the form for $$r > 1$$ and note that $$a_1 r^{\,n} = a_{n+1}$$.

$$S_n = \frac{a_1\,(r^{\,n} - 1)}{r - 1} = \frac{a_1 r^{\,n} - a_1}{r - 1} = \frac{a_{n+1} - a_1}{r - 1}$$

(b) For $$r = 2$$ the denominator is 1: $$S_n = a_{n+1} - a_1$$. The total of all years so far is less than next year's amount alone. That is Example 3.

(c) $$r - 1 = 0.07$$, so $$S_n = \tfrac{a_{n+1} - a_1}{0.07}$$. This is a little less than $$\tfrac{a_{n+1}}{0.07} \approx 14.3\,a_{n+1}$$. All the years so far together used at most about 14 times what next year will use, however many years there were.

(d) The next ten years are a geometric sum with the first term $$a_{n+1}$$ and ten terms.

$$\frac{a_{n+1}\,(1.07^{10} - 1)}{0.07} = \frac{a_{n+1} \cdot 0.967}{0.07} \approx 13.8\,a_{n+1}$$

By (c), the whole past is at most $$14.3\,a_{n+1}$$. The next ten years use nearly as much as all the years before them together: at least 96.7% of it.

**Check.** (a) on Example 3: $$S_4 = \tfrac{a_5 - a_1}{2 - 1} = 16 - 1 = 15$$. (d) is no accident: $$1.07^{10} \approx 1.967$$, so ten years are almost one doubling, and in one doubling time a growing quantity uses about as much as in all the time before.

**Answer:** (b) Each year exceeds the whole past. (c) The past is at most about 14.3 times next year's use. (d) About 13.8 against at most 14.3 times next year's use. Under steady growth the recent years always dominate the total, and the general rule is that the whole past weighs about $$\tfrac{1}{r - 1}$$ times the next year.

</details>

## In a paper

In 1798 Thomas Malthus published "An Essay on the Principle of Population" in London. Charles Darwin and Alfred Russel Wallace both named it as a source of their idea of natural selection. Its argument rests on two sequences, and Malthus names their kinds in the words of his time:

> Population, when unchecked, increases in a geometrical ratio. Subsistence increases only in an arithmetical ratio. A slight acquaintance with numbers will shew the immensity of the first power in comparison of the second.

He takes his step from the United States of his day, where "the population has been found to double itself in twenty-five years". For food he allows an increase, every twenty-five years, "by a quantity of subsistence equal to what it at present produces", and calls that rule "certainly far beyond the truth". Then come the numbers:

> Taking the population of the world at any number, a thousand millions, for instance, the human species would increase in the ratio of -- 1, 2, 4, 8, 16, 32, 64, 128, 256, 512, etc. and subsistence as -- 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, etc. In two centuries and a quarter, the population would be to the means of subsistence as 512 to 10: in three centuries as 4096 to 13, and in two thousand years the difference would be almost incalculable, though the produce in that time would have increased to an immense extent.

Read it with this lesson.

- **"a geometrical ratio"** is a geometric sequence, here with $$r = 2$$ for every 25 years. **"an arithmetical ratio"** is an arithmetic sequence, here with a step of one unit, today's produce, for every 25 years. Older books say geometric and arithmetic progression.
- **Both lists begin with the present.** The number at position k has had $$k - 1$$ steps. It is the fence post once more.
- **"when unchecked"** is a condition. The first sentence does not say that the population will double. It says what the step rule would do if nothing stopped it.
- **"A slight acquaintance with numbers"** is what you now have.

<details class="check" markdown="1">
<summary>Work it: (a) Write a position rule for each list, with n for the number of 25-year periods that have passed. Check "512 to 10" and "4096 to 13". (b) "In two thousand years the difference would be almost incalculable." Calculate it. (c) For Great Britain, Malthus starts both lists at 7 millions and writes that after a century there would be "a population of seventy-seven millions totally unprovided for". Rebuild that number. (d) Two centuries and a quarter after 1798 is 2023. The United Nations estimated that the world's population passed 8 thousand million in November 2022. Compare with both lists. Then open.</summary>

(a) After n periods the population is $$2^{\,n}$$ and the food is $$1 + n$$, both in units of the present.

Two centuries and a quarter are $$\tfrac{225}{25} = 9$$ periods: $$2^9 = 512$$ and $$1 + 9 = 10$$. Three centuries are 12 periods: $$2^{12} = 4{,}096$$ and $$1 + 12 = 13$$. Both pairs are as printed.

(b) Two thousand years are 80 periods. The population would be $$2^{80} \approx 1.2 \cdot 10^{24}$$ units and the food 81 units. With a unit of a thousand million people that is $$1.2 \cdot 10^{33}$$ people. The land of the Earth measures about $$1.5 \cdot 10^{14}$$ square metres, so there would be about $$8 \cdot 10^{18}$$ people on every square metre. The number is calculable, and it is absurd, which is his point: an unchecked doubling cannot go on, so something must check it.

(c) The population in millions, every 25 years: 7, 14, 28, 56, 112. The food, in millions of people that it supports: 7, 14, 21, 28, 35. After a century, $$112 - 35 = 77$$ millions are without food. The number is as printed.

(d) The population went from about one thousand million to eight: a factor of $$8 = 2^3$$. That is three doublings in two centuries and a quarter, one every 75 years on average, where the first list has nine doublings and says 512. The second list says 10 after nine periods: food for ten thousand million people. Eight thousand million were alive in 2023, so food for at least 8 units was being produced. The list that Malthus called far beyond the truth turned out to be about right, and the population stayed below it.

So the arithmetic of the passage is exact, and you have just checked all of it. What the passage cannot tell you is whether the world follows a step rule for 225 years. The first list came with its condition, "when unchecked", and that condition did not hold. A sequence in a paper is a model: check its numbers with the formulas of this lesson, and check its step rule against the world.

</details>

## In code

Optional. Nothing later depends on it.

The two sum formulas beside the loops that they replace, and the tablets by their step rule.

```python
def arithmetic_sum(first, step, n):
    """The sum of n terms that start at first and go up by step."""
    last = first + (n - 1) * step
    return n * (first + last) / 2


def geometric_sum(first, ratio, n):
    """The sum of n terms that start at first, each ratio times the last."""
    if ratio == 1:
        return n * first
    return first * (1 - ratio**n) / (1 - ratio)


def levels(dose, keep, n):
    """The amount right after each of n doses, found by the step rule."""
    amount, found = 0, []
    for _ in range(n):
        amount = amount * keep + dose
        found.append(round(amount, 2))
    return found


if __name__ == "__main__":
    print(arithmetic_sum(90, 6, 80), sum(90 + 6 * k for k in range(80)))
    print(round(geometric_sum(301.2, 1.004, 120), 2))
    print(levels(200, 0.6, 6))
    print([round(geometric_sum(200, 0.6, n), 2) for n in range(1, 7)])
    print(geometric_sum(1, 2, 7), geometric_sum(5, 1, 4))
```

```text
26160.0 26160
46273.95
[200.0, 320.0, 392.0, 435.2, 461.12, 476.67]
[200.0, 320.0, 392.0, 435.2, 461.12, 476.67]
127.0 20
```

The first line is the well, by the formula and by a loop over 80 metres. The second is the savings plan of Example 2. The third and fourth lines are the tablets, once by walking the step rule "keep 60%, add 200" and once by the sum formula. They agree, and that is the link to lesson 5.6: a step rule of this shape has a geometric sum as its position rule. The last line shows the matches of problem 7 and the case r = 1, which needs its own branch.

**Task.** Write `kind(terms)`, which says whether a list of numbers is arithmetic, geometric, both or neither. Try it on the six lists of problem 1, on a constant list, and on the two and the three months of problem 10.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def kind(terms, tolerance=1e-9):
    """Arithmetic, geometric, both or neither."""
    pairs = list(zip(terms, terms[1:]))
    steps = [b - a for a, b in pairs]
    found = []
    if max(steps) - min(steps) <= tolerance:
        found.append("arithmetic")
    if all(term != 0 for term in terms):
        ratios = [b / a for a, b in pairs]
        if max(ratios) - min(ratios) <= tolerance:
            found.append("geometric")
    return " and ".join(found) or "neither"


LISTS = [[7, 11, 15, 19], [3, 6, 12, 24], [100, 93, 86, 79], [81, 27, 9, 3],
         [1, 4, 9, 16], [5, -10, 20, -40], [5, 5, 5, 5], [3000, 6000],
         [3000, 6000, 10500]]


if __name__ == "__main__":
    for terms in LISTS:
        print(terms, kind(terms))
```

```text
[7, 11, 15, 19] arithmetic
[3, 6, 12, 24] geometric
[100, 93, 86, 79] arithmetic
[81, 27, 9, 3] geometric
[1, 4, 9, 16] neither
[5, -10, 20, -40] geometric
[5, 5, 5, 5] arithmetic and geometric
[3000, 6000] arithmetic and geometric
[3000, 6000, 10500] neither
```

A constant list is both kinds, with d = 0 and r = 1. A list of two numbers is both kinds as well, which is problem 10 in one line of output: the program cannot find a rule in two points, and neither can anyone else.

</details>
