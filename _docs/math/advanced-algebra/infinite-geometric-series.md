---
title: "Infinite Geometric Series"
description: "What it means to add up infinitely many numbers, and when such a sum has a value. You learn to test whether a geometric series settles, to find its sum in two ways, to say how many terms it takes to come within a given distance of it, to turn a repeating decimal into a fraction, to explain why 0.999... is 1, and to spot a formula that is used where there is no sum."
level: Intermediate
time: 120 min
math: true
prereqs:
  - /math/advanced-algebra/sums-worth-knowing/
  - /math/exponentials-and-logarithms/exponential-and-logarithmic-equations/
next:
  - /math/advanced-algebra/induction/
---

## The problem

Aluminium can be melted down and made into new cans again and again. Suppose that in some country 70% of all cans come back to the factory, and the rest is lost.

A factory buys new aluminium for 1,000 cans. The cans are sold and emptied, 700 of them come back, and they are made into 700 new cans. Of those, 490 come back, and so on, round after round, without an end.

How many cans does the aluminium of the first 1,000 make in all?

"The rounds never end, and every round makes more cans. So there is no limit." That is the first thought, and it sounds safe. Lesson 5.3 even seems to back it: the terms of the harmonic sum shrink to nothing, and still the sum passes every bound.

The factory's engineer says: 3,333 cans, near enough. She is right. (Count the cans as amounts of aluminium, so that a third of a can makes sense.)

So some sums without an end pass every bound, and others stay under a ceiling and even have a definite value.

**When does a sum of infinitely many terms have a value, and how do you find it?**

## Building the idea

### Step 1: What adding without an end can mean

Nobody can carry out infinitely many additions. So "the sum of infinitely many terms" needs a meaning that can be checked with a finite amount of work. Here is the one that mathematics has settled on. Add the first term, then the first two, then the first three, and watch the running totals.

| Rounds | Cans made so far |
| --- | --- |
| 1 | 1,000 |
| 2 | 1,700 |
| 3 | 2,190 |
| 4 | 2,533 |
| 5 | 2,773.1 |
| 10 | 3,239.2 |
| 20 | 3,330.7 |
| 30 | 3,333.3 |
| 40 | 3,333.3 |

The totals grow with every round, but by less and less, and they crowd together below 3,333.4.

Some words. A sum with no last term, $$a_1 + a_2 + a_3 + \dots$$, is called a **series**. Its running totals $$S_1, S_2, S_3, \dots$$ are its **partial sums**. If the partial sums come as close as you like to one number S and stay there, the series **converges**, and S is called its **sum**:

$$\sum_{k=1}^{\infty} a_k = S$$

If there is no such number, the series **diverges**. It has no sum.

"As close as you like" has an exact meaning. Name any distance, however small. From some n on, every partial sum is within that distance of S. In the table, the totals are within 100 of the engineer's number from round 10 on, within 3 from round 20 on, and within 0.1 from round 30 on.

The sign ∞ on top of the sum sign is not a number that k reaches. The whole line is short for a statement about the partial sums, and each partial sum is an ordinary sum.

### Step 2: The partial sums of a geometric series

The rounds of the cans are a geometric sequence: 1,000, then times 0.7 each time. For such a sequence the partial sums have a formula. Lesson 5.2 derived it, and lesson 5.3 derived it again.

$$S_n = a + ar + ar^2 + \dots + ar^{n-1} = \frac{a\,(1 - r^n)}{1 - r}$$

The number of terms, n, appears in one place only: in $$r^n$$. So everything turns on what $$r^n$$ does as n grows.

For r = 0.7 the powers are 0.7, 0.49, 0.343, …, then $$0.7^{10} \approx 0.028$$ and $$0.7^{20} \approx 0.0008$$. Each one is 70% of the one before. They get below any distance that you name, and lesson 4.5 tells you at which n. So the partial sums come as close as you like to the formula without the $$r^n$$:

$$\sum_{k=0}^{\infty} a r^k = a + ar + ar^2 + \dots = \frac{a}{1-r}$$

For the cans: $$\tfrac{1000}{1 - 0.7} = \tfrac{1000}{0.3} \approx 3{,}333.3$$. The engineer was right.

The same formula tells you what is still missing after n terms.

$$S - S_n = \frac{a}{1-r} - \frac{a\,(1 - r^n)}{1-r} = \frac{a\,r^n}{1-r} = S \cdot r^n$$

After n terms, the share $$r^n$$ of the whole sum is still to come. After three rounds that is $$0.7^3 = 34.3\%$$ of 3,333.3 cans, which is 1,143.3 cans. And indeed 3,333.3 − 2,190 = 1,143.3.

{% include figure.html name="inf-cans" caption="The rounds fill the bar from the left. Each block is 0.7 times the one before, and what is missing is always 0.7 times what was missing a round earlier." %}

### Step 3: The whole contains a copy of itself

The formula is short. There is a reason behind it that is shorter, and you can see it in the cans.

Call the number of all cans that are ever made T. Every one of them was either made of the new aluminium, and those are 1,000, or it was made of a can that came back. The cans that come back are 70% of all the cans ever made. So

$$\begin{aligned} &T = 1000 + 0.7\,T \\[4pt] &\text{so}\quad 0.3\,T = 1000 \\[4pt] &\text{so}\quad T = \frac{1000}{0.3} \end{aligned}$$

Read the middle equation as a balance. Of every can ever made, 30% is lost. In the end all the aluminium of the first 1,000 cans is lost. So 30% of T is 1,000.

The same works for every geometric series. Take the first term off and look at the rest:

$$\begin{aligned} &S = a + \underbrace{ar + ar^2 + ar^3 + \dots}_{r\,(a + ar + ar^2 + \dots)} = a + r\,S \\[4pt] &\text{so}\quad S = \frac{a}{1-r} \end{aligned}$$

The series without its first term is the whole series times r. A thing that contains a scaled copy of itself can be found from one equation.

This shortcut has a weak point. It takes for granted that there is a number S to talk about. Step 5 shows what happens when there is none.

### Step 4: A picture for the ratio one half

Take a square of area 1. Colour half of it. Colour half of what is left, then half of what is left again.

{% include figure.html name="inf-square" caption="Each piece is half of the part that was still empty. After n pieces the empty part is the n-th power of one half." %}

$$\frac12 + \frac14 + \frac18 + \frac1{16} + \dots = \frac{1/2}{1 - 1/2} = 1$$

The picture shows both halves of the idea of a sum. The pieces never reach outside the square, so the partial sums never pass 1. And no spot of the square stays empty for ever: whatever small area you name, the empty corner gets smaller than that. A number that the partial sums never pass and from which they do not stay away is their sum.

### Step 5: When there is no sum

A positive ratio below 1 is the kind case. Here are all the others, each with a = 1.

{% include figure.html name="inf-cases" caption="The first eight partial sums of 1 + r + r² + … for five ratios. Only a ratio between −1 and 1 lets them settle." %}

- **r = 1.** The series is 1 + 1 + 1 + …, and the partial sums are 1, 2, 3, 4. They pass every bound.
- **r above 1.** The terms themselves grow. With r = 1.5 the partial sums are 1, 2.5, 4.75, 8.125.
- **r = −1.** The series is 1 − 1 + 1 − 1 + …, and the partial sums are 1, 0, 1, 0. They stay bounded, but they never come close to one number and stay there.
- **r below −1.** The partial sums swing from side to side, wider every time.
- **r between −1 and 0.** With r = −0.5 the series is $$1 - \tfrac12 + \tfrac14 - \tfrac18 + \dots$$ and the partial sums are 1, 0.5, 0.75, 0.625, 0.6875. They hop from one side to the other of a number, and each hop is half as long as the one before. The number is $$\tfrac{1}{1 - (-0.5)} = \tfrac{1}{1.5} = \tfrac23$$.

In the formula for $$S_n$$ all of this is one fact: $$r^n$$ shrinks to nothing exactly when r lies between −1 and 1.

$$\sum_{k=0}^{\infty} a r^k = \frac{a}{1-r} \qquad\text{if } -1 < r < 1$$

In every other case there is no sum, unless a is 0.

The condition is often written $$\lvert r \rvert < 1$$, with the absolute value of lesson 1.5.

<div class="callout callout-warn" markdown="1">
**The formula answers even when there is no sum.** Take 1 + 2 + 4 + 8 + … The formula gives $$\tfrac{1}{1-2} = -1$$, and the shortcut of Step 3 agrees: $$S = 1 + 2S$$ has the solution $$S = -1$$. A sum of positive numbers cannot be negative. The algebra is not wrong. It says: if there is a number S, then it is −1. There is none. Test the ratio before you use the formula, every time.
</div>

For a geometric series, "the terms shrink to nothing" and "the series has a sum" are the same condition. For other series they are not. The terms of the harmonic series shrink to nothing, and it has no sum. So the test of this lesson is a test for geometric series only. Check first that the ratio of neighbouring terms is the same all along.

### Step 6: How many terms until it is close

In practice nobody waits for infinitely many rounds. The useful question is: after how many terms is the partial sum close enough? The gap of Step 2 answers it. After n terms the share $$r^n$$ is missing, in size $$\lvert r \rvert^n$$ if r is negative.

How many rounds until the cans are within one can of the final 3,333.3? The gap must be below 1:

$$\begin{aligned} &3{,}333.3 \cdot 0.7^{\,n} < 1 \\[4pt] &\text{so}\quad n > \frac{\ln(1/3{,}333.3)}{\ln 0.7} \approx 22.7 \end{aligned}$$

After 23 rounds the rest is less than one can. "Without an end" is 23 rounds for every practical purpose.

How fast a series settles depends on how far the size of the ratio, $$\lvert r \rvert$$, is from 1. With r = 0.5, ten terms leave a thousandth. With r = 0.99, a hundred terms still leave $$0.99^{100} \approx 37\%$$, and it takes 459 terms to get the gap below 1%.

A rule of thumb covers both, for a positive ratio. The number $$\tfrac{1}{1-r}$$ does two jobs. It is the factor between the first term and the sum. And it is the number of terms after which less than 37% is missing. After five times as many terms, less than 1% is missing. For r = 0.99 that says 100 terms and 500 terms. The 37% is the number $$\tfrac1e$$ of lesson 4.2. Write m for $$\tfrac{1}{1-r}$$. Then $$r = 1 - \tfrac1m$$, and after m terms the share $$\left(1 - \tfrac1m\right)^m$$ is missing, which is close to $$\tfrac1e$$ for a large m and never above it. After 5m terms it is about $$\tfrac{1}{e^5}$$, less than 1%.

### Step 7: Decimals that never end

A decimal with endless digits is a series. You have used such series since school without the name.

$$0.333\ldots = \frac{3}{10} + \frac{3}{100} + \frac{3}{1000} + \dots$$

This is geometric with $$a = \tfrac{3}{10}$$ and $$r = \tfrac{1}{10}$$. Its sum is $$\tfrac{3/10}{9/10} = \tfrac39 = \tfrac13$$.

A block of two digits that repeats is a series with the ratio $$\tfrac{1}{100}$$:

$$\begin{aligned} 0.272727\ldots &= \frac{27}{100} + \frac{27}{100^2} + \dots \\[4pt] &= \frac{27/100}{99/100} = \frac{27}{99} = \frac{3}{11} \end{aligned}$$

Check with a division: 3 ÷ 11 = 0.2727…

If the decimal has a start that does not repeat, split it off. It is a first term that does not belong to the pattern.

$$\begin{aligned} 0.1666\ldots &= \frac{1}{10} + \left(\frac{6}{100} + \frac{6}{1000} + \dots\right) \\[4pt] &= \frac{1}{10} + \frac{6/100}{9/10} = \frac{1}{10} + \frac{1}{15} = \frac16 \end{aligned}$$

So every decimal that repeats is a fraction of whole numbers. The other way round holds as well: when you divide one whole number by another, only finitely many remainders are possible, so at some point a remainder comes back, and from there on the digits repeat. The repeating decimals, with the ending ones among them, are exactly the rational numbers. The decimal of $$\sqrt2$$, which lesson 2.7 proved to be no fraction, never repeats.

### Step 8: Why 0.999… is 1

Put the endless nines into the formula: $$a = \tfrac{9}{10}$$ and $$r = \tfrac{1}{10}$$.

$$0.999\ldots = \frac{9/10}{1 - 1/10} = \frac{9/10}{9/10} = 1$$

Exactly 1, and not "almost 1". Many people feel that this cannot be right, that 0.999… must be a tiny bit short. The feeling deserves an answer, because it comes from a real observation.

The observation is that 0.9, 0.99, 0.999 and every further partial sum is less than 1. That is true. But 0.999… with endless nines is none of the partial sums. By Step 1 it is the number that the partial sums close in on. The partial sum with n nines is short of 1 by $$\tfrac{1}{10^n}$$.

{% include figure.html name="inf-nines" caption="Each further nine closes nine tenths of the gap that was left. The picture looks the same at every scale." %}

Suppose that 0.999… were less than 1, by some positive amount d. Every partial sum is below 0.999…, so every partial sum would be short of 1 by more than d. But the gaps $$\tfrac{1}{10^n}$$ get below every positive number, d included. That is a contradiction, in the sense of lesson 2.7. So there is no positive d. The two numbers do not differ.

Two shorter ways to the same place. You accept that $$\tfrac13 = 0.333\ldots$$ Multiply both sides by 3. And: between two different numbers lies their mean. Try to write down the decimal of a number between 0.999… and 1.

What this shows is a fact about writing, and it says nothing strange about numbers. The decimal system has two spellings for some numbers, as fractions have many: $$\tfrac12 = \tfrac24$$. Every ending decimal except 0 has a second spelling with nines: 1 = 0.999…, 0.5 = 0.4999…, 2.37 = 2.36999…

## Why it works

The sum of a series is a definition (lesson 2.5). Nobody found out what infinitely many additions give, because there is no such act. People agreed on a meaning: the number that the partial sums close in on, if there is one. It is a good meaning for three reasons. It can be checked, because each partial sum is a finite sum. It agrees with what everyone expects in cases like the square. And it keeps the rules of lesson 5.1 for series that converge: a factor may be taken out, and two such series may be added term by term.

With that meaning, the shortcut of Step 3 can be made honest. For the partial sums the following is exact, for every n:

$$S_{n+1} = a + r\,S_n$$

In the cans: the total after the next round is the 1,000 first cans plus 70% of the total so far. If the partial sums settle on a number S, then both $$S_{n+1}$$ and $$S_n$$ come as close to S as you like, and the equation becomes $$S = a + rS$$. If they do not settle, the equation $$S = a + rS$$ still has a solution for every r except 1, but the partial sums do not settle on it. That is the −1 of the warning in Step 5.

Why does a geometric series get a whole lesson? Because it is the rare series whose partial sums have a formula, so that everything can be seen: whether it settles, on what, and how fast. For most series there is no such formula. Stage 11 decides about them by comparing them with a geometric series, as you compared a sum with a telescoping one in problem 12 of lesson 5.3.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Is it $$\tfrac{a}{1-r}$$ or $$\tfrac{a}{r-1}$$ or $$\tfrac{1}{1-r}$$? Write $$S = a + ar + ar^2 + \dots$$, see that everything after the a is r times S, and solve $$S = a + rS$$. Then test it on the square: $$a = \tfrac12$$ and $$r = \tfrac12$$ must give 1. And look at r first.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: A scholarship for ever

A donor wants to fund a scholarship of 12,000 dollars, to be paid at the end of every year, for ever. The foundation's bank pays 4% interest a year.

(a) How much must she give today? (b) What would 50 years of the scholarship cost? How much does "for ever" add?

**Asked.** An amount today that pays for infinitely many payments.

**Plan.** Take one payment at a time. To have 12,000 dollars in k years, the foundation must set aside $$\tfrac{12{,}000}{1.04^k}$$ today, because the money grows by the factor 1.04 every year (lesson 4.1, run backwards). Add these amounts over all k. Find the first term and the ratio, test the ratio, and use the formula. For (b) use the gap of Step 2.

**Work.**

(a) The amounts for the payments in 1, 2, 3, … years are

$$\begin{aligned} &\frac{12{,}000}{1.04} + \frac{12{,}000}{1.04^2} + \frac{12{,}000}{1.04^3} + \dots \\[4pt] &\quad \approx 11{,}538 + 11{,}095 + 10{,}668 + \dots \end{aligned}$$

The first term is $$a = \tfrac{12{,}000}{1.04}$$, and the ratio is $$r = \tfrac{1}{1.04} \approx 0.9615$$. It lies between −1 and 1, so the series has a sum.

$$\begin{aligned} S &= \frac{12{,}000/1.04}{1 - 1/1.04} = \frac{12{,}000/1.04}{0.04/1.04} \\[4pt] &\quad = \frac{12{,}000}{0.04} \\[4pt] &= 300{,}000 \end{aligned}$$

(b) After 50 terms the share $$r^{50} = \tfrac{1}{1.04^{50}} \approx 0.1407$$ of the sum is still missing. So 50 years cost

$$300{,}000 \cdot (1 - 0.1407) \approx 257{,}786$$

"For ever" adds 42,214 dollars to that.

**Close.** There is a second route to (a), and it uses no series. A fund of 300,000 dollars earns $$0.04 \cdot 300{,}000 = 12{,}000$$ dollars of interest a year. Pay the interest out as the scholarship, and the 300,000 are still there the next year, and every year after it. The two routes agree.

Why is the price of "for ever" so low? Because a payment far in the future costs almost nothing today. The scholarship of year 100 costs $$\tfrac{12{,}000}{1.04^{100}} \approx 238$$ dollars now. The terms shrink by a fixed factor, and that is why infinitely many of them have a finite total.

**Answer:** (a) 300,000 dollars. (b) About 257,786 dollars for 50 years. All the years after the fiftieth, without an end, add 42,214 dollars, about 14% of the whole.

### Example 2: The runner who can never be caught

About 450 BC the Greek philosopher Zeno argued that a fast runner can never overtake a slow one who has a head start. "When the fast one reaches the place where the slow one was, the slow one has moved on. When the fast one reaches that place, the slow one has moved on again. This goes on without an end, and nobody can complete infinitely many stages."

A cyclist rides at 8 metres a second. A jogger runs at 3 metres a second and is 100 metres ahead.

(a) How long do the stages of Zeno's argument take? Add them all. (b) When and where does the cyclist catch up? (c) What is wrong with the argument?

**Asked.** The total of infinitely many times, and what it means.

**Plan.** Follow the argument stage by stage with numbers. Look for a fixed ratio between one stage and the next. Test the ratio and add. Then solve the problem directly, with one equation, and compare.

**Work.**

<details class="check" markdown="1">
<summary>Your move: how long do the first and the second stage take? What is the ratio between them? Then open.</summary>

Stage 1: the cyclist rides the 100 metres to the place where the jogger was. That takes $$\tfrac{100}{8} = 12.5$$ seconds. In that time the jogger moves $$3 \cdot 12.5 = 37.5$$ metres.

Stage 2: the cyclist rides those 37.5 metres, in $$\tfrac{37.5}{8} = 4.6875$$ seconds. The jogger moves another $$3 \cdot 4.6875 \approx 14.06$$ metres.

In every stage the jogger covers $$\tfrac38$$ of what the cyclist covers. So each stage is $$\tfrac38$$ of the one before, in metres and in seconds: $$r = 0.375$$.

</details>

<details class="check" markdown="1">
<summary>Your move: add all the stage times. Add all the stage lengths as well. Then open.</summary>

The ratio 0.375 lies between −1 and 1, so both series have a sum.

$$\begin{aligned} &12.5 + 4.69 + 1.76 + \dots = \frac{12.5}{1 - 0.375} \\[4pt] &\quad = \frac{12.5}{0.625} = 20 \text{ seconds} \end{aligned}$$

$$100 + 37.5 + 14.06 + \dots = \frac{100}{0.625} = 160 \text{ metres}$$

{% include figure.html name="inf-chase" caption="The stages of the argument are the steps of a staircase between the two lines. The steps shrink by the factor 3/8 and close in on the point where the lines cross." %}

</details>

**Close.** (b) Directly: after t seconds the cyclist is at $$8t$$ metres and the jogger at $$100 + 3t$$.

$$8t = 100 + 3t \qquad\text{so}\qquad t = 20$$

The cyclist catches up after 20 seconds, 160 metres from the start. Both numbers are the sums of the series.

(c) The argument is right that there are infinitely many stages. It is wrong that infinitely many stages need an endless time. The stage times form a geometric series, and all of them together take 20 seconds. The stages describe what happens before the 20 seconds are over, cut into finer and finer slices. That there are infinitely many slices is a property of the description. The ride itself takes 20 seconds, and in the twenty-first the cyclist is ahead.

**Answer:** (a) 12.5 s, 4.69 s, 1.76 s, …, with the ratio 0.375 and the sum 20 seconds. (b) After 20 seconds, at 160 metres. (c) Infinitely many stages can fit into a finite time when they shrink by a fixed factor.

### Example 3: Off the happy path. The ball that never stops bouncing

A ball is dropped from 2 metres onto a hard floor. After each bounce it rises to 75% of the height that it fell from. Problem 24 of the Stage 4 practice found that this model has no last bounce.

Then how far does the ball travel in all? A solution reads: "The heights are geometric with a = 2 and r = 0.75. The total is $$\tfrac{2}{1 - 0.75} = 8$$ metres."

Is that right? And for how long does the ball bounce? Use that a fall from the height h, in metres, takes $$\sqrt{h/4.9}$$ seconds (the falling stone of lesson 5.2), and that the way up takes as long as the way down.

Here is the plan. Work it before you open the solution.

**Plan.** Before any formula, list the legs of the journey one by one: down, up, down, up. See which legs repeat a pattern, and from which leg on. Sum the pattern, and add what does not belong to it.

<details class="check" markdown="1">
<summary>Solution</summary>

**The wrong turn.** $$\tfrac{2}{1 - 0.75}$$ is the sum 2 + 1.5 + 1.125 + …: every height once. The ball travels the first height once, on the way down. It travels every later height twice, up and down.

*How to notice:* add the first legs by hand. Down 2, up 1.5, down 1.5, up 1.125, down 1.125, up 0.84, down 0.84. After three bounces that is 8.94 metres, more than the "total" of 8.

**The distance.** The first fall stays outside the pattern. The bounces are a geometric series with the first term $$2 \cdot 1.5 = 3$$ and the ratio 0.75.

$$\begin{aligned} &2 + 2\,(1.5 + 1.125 + \dots) \\[4pt] &\quad = 2 + 2 \cdot \frac{1.5}{1 - 0.75} = 2 + 12 \\[4pt] &\quad = 14 \text{ metres} \end{aligned}$$

**The time.** The first fall takes $$\sqrt{2/4.9} \approx 0.639$$ seconds. Bounce k reaches the height $$2 \cdot 0.75^k$$, and its way up and down takes

$$2\sqrt{\frac{2 \cdot 0.75^k}{4.9}} = 2 \cdot 0.639 \cdot \left(\sqrt{0.75}\right)^k$$

The times are geometric too, with the ratio $$\sqrt{0.75} \approx 0.866$$. That lies between −1 and 1, so the times have a sum.

$$\begin{aligned} &0.639 + 2 \cdot 0.639 \cdot \frac{0.866}{1 - 0.866} \\[4pt] &\quad \approx 0.639 \cdot (1 + 12.93) \approx 8.90 \text{ seconds} \end{aligned}$$

{% include figure.html name="inf-ball" caption="Every bounce is lower and shorter than the one before. Infinitely many of them fit in before 8.9 seconds." %}

**Check.** A second route to the distance: count every height twice and take the first one off once. $$2 \cdot 8 - 2 = 14$$ metres. For the time, the first fall and two bounces take 0.639 + 1.107 + 0.958 = 2.70 seconds, well inside 8.90.

**Answer:** the solution is wrong. The ball travels 14 metres, and it bounces for about 8.9 seconds. Both statements about the model are true together: there is no last bounce, and there is a last moment. A real ball comes to rest a little earlier, because very small bounces no longer follow the 75% rule. A sum formula belongs to a list of terms. Write the list first, and leave outside the series whatever does not fit its pattern.

</details>

## What people get wrong

- **The formula is used without a look at the ratio.** For 1 + 2 + 4 + … it gives −1, and for the dividends of problem 9 that grow by 9% it gives a price of −500 dollars. *How to notice:* say the ratio aloud before you write the fraction. If it is not between −1 and 1, there is no sum to find.
- **"Infinitely many terms, so the sum is infinite."** *How to notice:* work out five partial sums and look at how much each one adds.
- **"The terms shrink to nothing, so there is a sum."** True for a geometric series, false in general: the harmonic series. *How to notice:* test whether the ratio of neighbouring terms is the same all along.
- **A term that does not fit the pattern is put into the series,** such as the first fall of the ball, or the sum is taken from k = 0 when the series starts at k = 1. *How to notice:* write out the first three terms. The a of the formula is the first term that is really there.
- **The sign of the ratio is lost.** $$1 - \tfrac13 + \tfrac19 - \dots$$ has the ratio $$-\tfrac13$$ and the sum $$\tfrac{1}{1 + 1/3} = \tfrac34$$, and not $$\tfrac32$$. *How to notice:* the partial sums 1, 0.67, 0.78 must lie around the answer.
- **A partial sum with many terms is taken for the sum.** With a ratio near 1, a hundred terms can be far away. *How to notice:* work out $$r^n$$. It is the share that is still missing.
- **"0.999… is a little less than 1."** *How to notice:* ask for the difference as a number.

## Your turn

Thirteen problems. Each solution is folded. Work the problem first, then open it.

### Warm-up

**1.** For each series, give the ratio. Say whether the series has a sum, and find the sum if it has one.

(a) $$8 + 4 + 2 + 1 + \dots$$ (b) $$1 - \tfrac13 + \tfrac19 - \tfrac1{27} + \dots$$ (c) $$3 + 3.3 + 3.63 + \dots$$ (d) $$5 - 5 + 5 - 5 + \dots$$ (e) $$\sum_{k=1}^{\infty} \left(\tfrac23\right)^k$$ (f) $$\sum_{k=0}^{\infty} 5 \cdot (-0.2)^k$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$r = \tfrac12$$. Sum: $$\tfrac{8}{1 - 1/2} = 16$$.

(b) $$r = -\tfrac13$$. Sum: $$\tfrac{1}{1 + 1/3} = \tfrac34$$.

(c) $$r = 1.1$$. The ratio is above 1: no sum.

(d) $$r = -1$$. The partial sums are 5, 0, 5, 0: no sum.

(e) $$r = \tfrac23$$. The series starts at k = 1, so its first term is $$\tfrac23$$ and not 1. Sum: $$\tfrac{2/3}{1 - 2/3} = 2$$.

(f) $$r = -0.2$$ and the first term is 5. Sum: $$\tfrac{5}{1.2} = \tfrac{25}{6} \approx 4.17$$.

**Check.** Partial sums must lie near the answers. (a): 8, 12, 14, 15. (b): 1, 0.67, 0.78, 0.74. (e): 0.67, 1.11, 1.41, 1.60. (f): 5, 4, 4.2, 4.16.

**Answer:** (a) 16. (b) $$\tfrac34$$. (c) No sum. (d) No sum. (e) 2. (f) $$\tfrac{25}{6}$$.

</details>

**2.** Run the formula backwards.

(a) The first term is 6 and the sum is 15. Find r. (b) The sum is 10 and $$r = -0.5$$. Find the first term. (c) The first term is 4 and the sum is 3. Find r. (d) The first term is 4 and the sum is 1.5. Find r.

<details class="check" markdown="1">
<summary>Solution</summary>

From $$S = \tfrac{a}{1-r}$$ follows $$1 - r = \tfrac{a}{S}$$.

(a) $$1 - r = \tfrac{6}{15} = 0.4$$, so $$r = 0.6$$.

(b) $$a = S\,(1 - r) = 10 \cdot 1.5 = 15$$.

(c) $$1 - r = \tfrac43$$, so $$r = -\tfrac13$$. A sum that is smaller than the first term needs a negative ratio.

(d) $$1 - r = \tfrac{4}{1.5} = \tfrac83$$, so $$r = -\tfrac53$$. That is not between −1 and 1. A series with this ratio has no sum, so no geometric series has the first term 4 and the sum 1.5.

**Check.** (c): the partial sums of $$4 - \tfrac43 + \tfrac49 - \dots$$ are 4, 2.67, 3.11, 2.96. For (d) there is a general reason: with r above −1, $$1 - r$$ is below 2, so the sum of a series with a positive first term a is always more than $$\tfrac{a}{2}$$. Here that is 2.

**Answer:** (a) 0.6. (b) 15. (c) $$-\tfrac13$$. (d) There is no such series.

</details>

**3.** Write each decimal as a fraction in lowest terms.

(a) 0.777… (b) 0.454545… (c) 0.1232323…, where 23 repeats (d) 2.4999… (e) 0.142857142857…

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$a = \tfrac{7}{10}$$, $$r = \tfrac{1}{10}$$: $$\tfrac{7/10}{9/10} = \tfrac79$$.

(b) $$a = \tfrac{45}{100}$$, $$r = \tfrac{1}{100}$$: $$\tfrac{45}{99} = \tfrac{5}{11}$$.

(c) Split off the 0.1. The rest is $$\tfrac{23}{1000} + \tfrac{23}{100{,}000} + \dots$$ with $$r = \tfrac{1}{100}$$: $$\tfrac{23/1000}{99/100} = \tfrac{23}{990}$$. Together: $$\tfrac{99}{990} + \tfrac{23}{990} = \tfrac{122}{990} = \tfrac{61}{495}$$.

(d) Split off the 2.4. The rest is $$\tfrac{9}{100} + \tfrac{9}{1000} + \dots = \tfrac{9/100}{9/10} = \tfrac{1}{10}$$. Together: 2.5, which is $$\tfrac52$$.

(e) The block has six digits: $$a = \tfrac{142857}{10^6}$$ and $$r = \tfrac{1}{10^6}$$. The sum is $$\tfrac{142857}{999999}$$. Since $$7 \cdot 142857 = 999999$$, that is $$\tfrac17$$.

**Check.** Divide: 7 ÷ 9 = 0.777…, 5 ÷ 11 = 0.4545…, 61 ÷ 495 = 0.12323…, 1 ÷ 7 = 0.142857… And (d) is the two spellings of Step 8.

**Answer:** (a) $$\tfrac79$$. (b) $$\tfrac{5}{11}$$. (c) $$\tfrac{61}{495}$$. (d) $$\tfrac52$$. (e) $$\tfrac17$$.

</details>

**4.** How many terms does it take?

(a) $$\tfrac12 + \tfrac14 + \tfrac18 + \dots$$: until the partial sum is within 0.001 of the sum. (b) $$100 + 90 + 81 + \dots$$: until the partial sum is within 1 of the sum. (c) $$1 + 0.999 + 0.999^2 + \dots$$: until 99% of the sum is reached.

<details class="check" markdown="1">
<summary>Solution</summary>

After n terms the share $$r^n$$ of the sum is missing.

(a) The sum is 1, so the gap is $$0.5^n$$. $$0.5^9 \approx 0.00195$$ and $$0.5^{10} \approx 0.00098$$: 10 terms.

(b) The sum is $$\tfrac{100}{0.1} = 1{,}000$$, and the gap is $$1{,}000 \cdot 0.9^n$$. It is below 1 when

$$0.9^n < 0.001 \qquad\text{so}\qquad n > \frac{\ln 0.001}{\ln 0.9} \approx 65.6$$

That takes 66 terms.

(c) 99% is reached when the missing share is below 1%: $$0.999^n < 0.01$$, so $$n > \tfrac{\ln 0.01}{\ln 0.999} \approx 4{,}602.9$$. That takes 4,603 terms.

**Check.** (b): $$1{,}000 \cdot 0.9^{65} \approx 1.06$$ and $$1{,}000 \cdot 0.9^{66} \approx 0.96$$. (c) against the rule of thumb of Step 6: $$\tfrac{1}{1-r} = 1{,}000$$, and five times that is 5,000 terms for "less than 1% missing". The exact count, 4,603, is a little less, as the rule promises.

**Answer:** (a) 10 terms. (b) 66 terms. (c) 4,603 terms.

</details>

**5.** In these series the ratio contains a letter. For which x does each series have a sum, and what is the sum?

(a) $$1 + x + x^2 + x^3 + \dots$$ (b) $$1 + 2x + 4x^2 + 8x^3 + \dots$$ (c) $$\sum_{k=0}^{\infty} (x - 3)^k$$ (d) Use (a) with three terms to estimate $$\tfrac{1}{0.98}$$ without a calculator. How large is the error?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The ratio is x. The series has a sum for $$-1 < x < 1$$, and the sum is $$\tfrac{1}{1-x}$$.

(b) The ratio is 2x. It must lie between −1 and 1, so $$-\tfrac12 < x < \tfrac12$$. The sum is $$\tfrac{1}{1 - 2x}$$.

(c) The ratio is $$x - 3$$. From $$-1 < x - 3 < 1$$ follows $$2 < x < 4$$. The sum is $$\tfrac{1}{1 - (x - 3)} = \tfrac{1}{4 - x}$$.

(d) $$\tfrac{1}{0.98} = \tfrac{1}{1 - 0.02}$$, so x = 0.02, and the first three terms are $$1 + 0.02 + 0.0004 = 1.0204$$. What is missing is the share $$x^3$$ of the sum: about $$0.02^3 = 0.000008$$. The true value is 1.020408…

**Check.** (b) with x = 0.25: the series is $$1 + 0.5 + 0.25 + \dots = 2$$, and $$\tfrac{1}{1 - 0.5} = 2$$. (c) with x = 3.5: the same series, and $$\tfrac{1}{4 - 3.5} = 2$$.

**Answer:** (a) $$\tfrac{1}{1-x}$$ for x between −1 and 1. (b) $$\tfrac{1}{1-2x}$$ for x between −0.5 and 0.5. (c) $$\tfrac{1}{4-x}$$ for x between 2 and 4. (d) 1.0204, off by 0.000008. Read from right to left, (a) says that $$\tfrac{1}{1-x}$$ is about $$1 + x$$ for a small x, a shortcut that papers use all the time. Stage 11 builds on this series.

</details>

### In the wild

**6.** A government pays out 1,000 million dollars in grants to households. Suppose that of every dollar that anyone receives, 80 cents are spent inside the country and so become somebody else's income. Of that income 80% is spent again, and so on.

(a) How much income does the grant create in all, the grant itself included? (b) And if 90 cents of every dollar are spent again? (c) In case (a), after how many rounds is 95% of the total reached? (d) What does the model say if every dollar is spent again in full?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The incomes of the rounds are 1,000, 800, 640, …, in millions: geometric with r = 0.8.

$$\frac{1{,}000}{1 - 0.8} = 5{,}000 \text{ million dollars}$$

(b) $$\tfrac{1{,}000}{1 - 0.9} = 10{,}000$$ million dollars.

(c) After n rounds the share $$0.8^n$$ is missing. It is below 5% when $$n > \tfrac{\ln 0.05}{\ln 0.8} \approx 13.4$$: after 14 rounds.

(d) Then r = 1, the series is 1,000 + 1,000 + 1,000 + …, and it has no sum. The model does not say "infinite income". It says nothing about a total, because the question has no answer. With r = 1 the useful question is a different one: how much income per month, which depends on how long a round takes.

**Check.** (a) by the balance of Step 3: of the total income T, 20% leaves the cycle, and in the end the whole grant has left it. So $$0.2\,T = 1{,}000$$. (c): $$0.8^{13} \approx 0.055$$ and $$0.8^{14} \approx 0.044$$.

**Answer:** (a) 5,000 million dollars. (b) 10,000 million. (c) After 14 rounds. (d) No total exists. Economists call $$\tfrac{1}{1-r}$$ the multiplier. Between r = 0.8 and r = 0.9 it doubles, so the result is only as good as the estimate of r.

</details>

**7.** Ann and Ben take turns throwing a die, and Ann begins. Whoever throws the first six wins.

(a) What is the chance that Ann wins with her first throw? With her second? With her third? (b) What is the chance that Ann wins? (c) What is the chance that Ben wins? What do the two chances add up to, and what does that say about a game that never ends? (d) Find Ann's chance again with one equation, in the way of Step 3.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) First throw: $$\tfrac16$$. For her second throw to win, Ann and Ben must both miss first: $$\tfrac56 \cdot \tfrac56 \cdot \tfrac16 = \tfrac{25}{216}$$. For her third, four misses come first: $$\left(\tfrac56\right)^4 \cdot \tfrac16 = \tfrac{625}{7776}$$.

(b) The chances form a geometric series with $$a = \tfrac16$$ and $$r = \tfrac{25}{36}$$.

$$\frac{1/6}{1 - 25/36} = \frac{1/6}{11/36} = \frac{6}{11} \approx 0.545$$

(c) Ben's series starts with one miss of Ann's: $$a = \tfrac56 \cdot \tfrac16 = \tfrac{5}{36}$$, with the same ratio. His chance is $$\tfrac{5/36}{11/36} = \tfrac{5}{11}$$. The two add up to 1, so nothing is left for a game without a winner. Such a game would need a miss on every throw, and the chance of n misses in a row is $$\left(\tfrac56\right)^n$$, which shrinks to nothing.

(d) Either Ann wins at once, or both miss and the game starts again with Ann in the same position. Call her chance p.

$$\begin{aligned} &p = \frac16 + \frac{25}{36}\,p \\[4pt] &\text{so}\quad \frac{11}{36}\,p = \frac16 \\[4pt] &\text{so}\quad p = \frac{6}{11} \end{aligned}$$

**Check.** After Ann's first miss, Ben is in the position that Ann was in at the start. So his chance must be $$\tfrac56$$ of hers: $$\tfrac56 \cdot \tfrac{6}{11} = \tfrac{5}{11}$$.

**Answer:** (a) $$\tfrac16$$, $$\tfrac{25}{216}$$, $$\tfrac{625}{7776}$$. (b) $$\tfrac{6}{11}$$. (c) $$\tfrac{5}{11}$$. Together 1: the game ends with certainty. (d) $$p = \tfrac16 + \tfrac{25}{36}\,p$$. To go first is worth about 9 points in a hundred.

</details>

**8.** A pane of glass lets 92% of the light through and sends 8% back. Nothing is absorbed. A window has two such panes, one behind the other.

{% include figure.html name="inf-panes" caption="Light between two panes. Each time it meets a pane, 92% goes through and 8% turns back." %}

(a) Which share of the light passes both panes directly? (b) Some light turns back at the second pane, turns again at the first, and then passes the second. Which share is that? What is the ratio between this ray and the direct one? (c) Which share of the light passes the window in all? (d) Which share is sent back in all? Check your answers against each other. (e) How good is the direct ray alone as an estimate of (c)?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$0.92 \cdot 0.92 = 0.8464$$.

(b) Through pane 1, back at pane 2, back at pane 1, through pane 2: $$0.92 \cdot 0.08 \cdot 0.08 \cdot 0.92 \approx 0.0054$$. That is the direct ray times $$0.08^2 = 0.0064$$. Every further ray makes one more trip to and fro between the panes and is 0.0064 times the one before.

(c) $$\frac{0.8464}{1 - 0.0064} = \frac{0.8464}{0.9936} \approx 0.8519$$

(d) The first pane sends back 0.08 at once. Light that turns at the second pane and then passes the first has the share $$0.92 \cdot 0.08 \cdot 0.92 \approx 0.0677$$, and each further ray of this kind is again 0.0064 times the one before.

$$0.08 + \frac{0.0677}{0.9936} \approx 0.08 + 0.0681 = 0.1481$$

(e) The direct ray gives 0.8464 where the truth is 0.8519. It is short by 0.55% of the light, because the ratio is so small. The second ray closes almost all of that gap.

**Check.** Nothing is absorbed, so what passes and what is sent back must add up to all the light: 0.8519 + 0.1481 = 1. There is an exact form as well. Since $$1 - 0.08^2 = (1 - 0.08)(1 + 0.08)$$, the share that passes is $$\tfrac{0.92^2}{0.92 \cdot 1.08} = \tfrac{0.92}{1.08} = \tfrac{23}{27}$$.

**Answer:** (a) 84.64%. (b) About 0.54%, with the ratio 0.0064. (c) About 85.2%. (d) About 14.8%. (e) It is short by 0.55% of the light. With a small ratio, the first term or the first two are the whole story. Much of physics is done with the first two terms of a series that nobody adds up.

</details>

**9.** An analyst values a share by what its future dividends are worth today. Next year's dividend will be 5 dollars. She assumes that the dividend then grows by 3% a year, for ever, and she counts a dollar that is paid in k years as $$\tfrac{1}{1.08^k}$$ dollars today.

(a) What is the share worth by this model? (b) And if the dividend grows by 6% a year? (c) And if it grows by 8%, or by 9%? (d) Which of her assumptions needs the most care?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The dividends are 5, then $$5 \cdot 1.03$$, then $$5 \cdot 1.03^2$$. Today they are worth

$$\frac{5}{1.08} + \frac{5 \cdot 1.03}{1.08^2} + \frac{5 \cdot 1.03^2}{1.08^3} + \dots$$

The first term is $$\tfrac{5}{1.08}$$ and the ratio is $$\tfrac{1.03}{1.08} \approx 0.954$$, which is below 1.

$$\begin{aligned} \frac{5/1.08}{1 - 1.03/1.08} &= \frac{5}{1.08 - 1.03} \\[4pt] &= \frac{5}{0.05} \\[4pt] &= 100 \text{ dollars} \end{aligned}$$

(b) The ratio is $$\tfrac{1.06}{1.08} \approx 0.981$$, still below 1. The value is $$\tfrac{5}{1.08 - 1.06} = 250$$ dollars.

(c) With 8% the ratio is 1. Every term is 4.63 dollars, and the series has no sum. With 9% the ratio is above 1, the terms grow, and there is no sum either. The formula would say $$\tfrac{5}{1.08 - 1.09} = -500$$ dollars, which means nothing.

(d) The growth rate. The value is $$\tfrac{5}{0.08 - g}$$ for a growth rate g, and that fraction changes fast when g comes near 0.08: 100 dollars for 3%, 250 for 6%, 500 for 7%, and no value at all from 8% on.

**Check.** (a) term by term: 4.63 + 4.42 + 4.21 + …, each 0.954 times the one before. After 100 terms the share $$0.954^{100} \approx 0.9\%$$ is still missing, so the first century of dividends carries about 99 of the 100 dollars.

**Answer:** (a) 100 dollars. (b) 250 dollars. (c) No value: the series has no sum. (d) The growth rate. When the ratio of a series is close to 1, a small change in it changes the sum by a large factor, and a value that rests on such a series deserves little trust.

</details>

**10.** A computer writes numbers in binary. After the point, the places stand for $$\tfrac12, \tfrac14, \tfrac18, \tfrac1{16}$$ and so on.

(a) Which number is the binary 0.1111…, with endless ones? (b) Show that the binary 0.0001100110011…, in which the block 0011 repeats after the first 0, is one tenth. (c) A computer keeps 53 binary digits of a number. What does (b) mean for the way it stores 0.1? (d) Which fractions have a binary expansion that ends?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\tfrac12 + \tfrac14 + \tfrac18 + \dots = 1$$. It is the 0.999… of the binary system: a second spelling of 1.

(b) The first digit after the point is 0. The first block 0011 fills the places for $$\tfrac14, \tfrac18, \tfrac1{16}, \tfrac1{32}$$ and is worth $$\tfrac1{16} + \tfrac1{32} = \tfrac{3}{32}$$. Every further block lies four places to the right and is worth $$\tfrac1{16}$$ of the one before.

$$\frac{3/32}{1 - 1/16} = \frac{3}{32} \cdot \frac{16}{15} = \frac{1}{10}$$

(c) One tenth needs infinitely many binary digits. The computer stops after 53 digits, counted from the first 1, and rounds the last of them. So it stores a number that is close to 0.1 and not equal to it, here a tiny bit too large. In the same way 0.2 is rounded up and 0.3 is rounded down, and the small errors show: on most computers 0.1 + 0.2 comes out as 0.30000000000000004.

(d) An expansion that ends after n places is a whole number divided by $$2^n$$. So exactly the fractions whose denominator, in lowest terms, is a power of 2: $$\tfrac12$$, $$\tfrac38$$, $$\tfrac{5}{16}$$. One tenth has the factor 5 in its denominator.

**Check.** (b) with partial sums: $$\tfrac{3}{32} \approx 0.0938$$, then $$\tfrac{3}{32} + \tfrac{3}{512} \approx 0.0996$$, then 0.09998. They close in on 0.1 from below, and each step closes fifteen sixteenths of the gap.

**Answer:** (a) 1. (b) $$\tfrac{3/32}{15/16} = \tfrac{1}{10}$$. (c) A computer cannot store 0.1 exactly. (d) Those whose denominator is a power of 2. The same holds in the decimal system with the factors 2 and 5, which is why $$\tfrac13$$ never ends there.

</details>

### Stretch

**11.** Find the mistake. Two "proofs":

"Let $$S = 1 + 2 + 4 + 8 + \dots$$ Then $$S = 1 + 2\,(1 + 2 + 4 + \dots) = 1 + 2S$$, so $$S = -1$$."

"Let $$G = 1 - 1 + 1 - 1 + \dots$$ Then $$G = 1 - (1 - 1 + 1 - \dots) = 1 - G$$, so $$G = \tfrac12$$."

(a) Write down the first six partial sums of each series. (b) Which line of each proof is the mistake? (c) The same steps with $$H = 1 + \tfrac12 + \tfrac14 + \dots$$ give $$H = 1 + \tfrac12 H$$ and $$H = 2$$, which is right. Why are the steps allowed here?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) For S: 1, 3, 7, 15, 31, 63. For G: 1, 0, 1, 0, 1, 0.

(b) The first line, in both proofs: "Let S =" and "Let G =". These words give a name to the sum of the series. The partial sums of the first series pass every bound, and those of the second jump between 1 and 0 for ever. Neither series has a sum, so the names stand for nothing. Every later line is correct algebra about a number that does not exist.

(c) For H the ratio is $$\tfrac12$$, and the partial sums 1, 1.5, 1.75, 1.875 settle. So there is a number H, and it may be given a name. Then "Why it works" applies: the partial sums obey $$H_{n+1} = 1 + \tfrac12 H_n$$ exactly, and since both sides settle, the sum obeys $$H = 1 + \tfrac12 H$$.

**Check.** The results give the mistake away. A sum of positive whole numbers cannot be −1. And a sum of whole numbers whose partial sums are all 0 or 1 cannot be $$\tfrac12$$ in the sense of Step 1, because no partial sum ever comes closer to $$\tfrac12$$ than $$\tfrac12$$.

**Answer:** (a) 1, 3, 7, 15, 31, 63 and 1, 0, 1, 0, 1, 0. (b) The first line of each proof: it assumes that the series has a sum. (c) Because the series converges, which the ratio shows before any algebra. The equation $$S = a + rS$$ finds the sum only if there is one.

</details>

**12.** Start with a triangle with three equal sides of length 1. In each step, do this to every side of the figure: cut it into three equal parts, and put a small triangle with three equal sides on the middle part, pointing outwards.

{% include figure.html name="inf-koch" caption="The start and the first three steps. Each step puts a small triangle on the middle third of every side." %}

(a) How many sides does the figure have after n steps, and how long is each? What is its perimeter? After how many steps is the perimeter above 100? (b) Call the area of the first triangle 1. A triangle with sides one third as long has one ninth of the area. How much area does step 1 add? Step 2? Step n? (c) What does the area come to if the steps go on without an end? (d) Put (a) and (c) side by side. What do they say about measuring the length of a coast?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Each step turns one side into four, each a third as long. After n steps there are $$3 \cdot 4^n$$ sides of the length $$\tfrac{1}{3^n}$$, and the perimeter is

$$3 \cdot 4^n \cdot \frac{1}{3^n} = 3 \cdot \left(\frac43\right)^n$$

This is geometric with the ratio $$\tfrac43$$, above 1: 3, 4, 5.33, 7.11, and it passes every bound. It is above 100 when $$\left(\tfrac43\right)^n > \tfrac{100}{3}$$, so $$n > \tfrac{\ln(100/3)}{\ln(4/3)} \approx 12.2$$: after 13 steps.

(b) Step 1 puts a triangle on each of the 3 sides, with sides of $$\tfrac13$$ and the area $$\tfrac19$$: it adds $$\tfrac39 = \tfrac13$$. Step 2 puts a triangle on each of the 12 sides, each with the area $$\tfrac{1}{81}$$: it adds $$\tfrac{12}{81} = \tfrac{4}{27}$$. Step n puts triangles on the $$3 \cdot 4^{n-1}$$ sides of the figure before it, each with the area $$\tfrac{1}{9^n}$$:

$$3 \cdot 4^{n-1} \cdot \frac{1}{9^n} = \frac13 \cdot \left(\frac49\right)^{n-1}$$

(c) The added areas are geometric with the first term $$\tfrac13$$ and the ratio $$\tfrac49$$, which is below 1.

$$1 + \frac{1/3}{1 - 4/9} = 1 + \frac13 \cdot \frac95 = \frac85$$

(d) The figure never grows beyond 1.6 times the first triangle, and the line around it becomes longer than any length you name. For a coast that means: the area of an island is a definite number, but the length of its shore depends on how fine the ruler is. The finer you measure, the more bays and points you follow, and the longer the result.

**Check.** The areas after 1, 2 and 3 steps are $$1.333$$, $$1.481$$ and $$1.547$$, and after 10 steps 1.5998. They close in on 1.6 from below. In the figure, every shape fits into the same circle, while its outline gets more ragged.

**Answer:** (a) $$3 \cdot 4^n$$ sides of the length $$3^{-n}$$. The perimeter is $$3 \cdot (4/3)^n$$, above 100 after 13 steps, and without a bound. (b) $$\tfrac13$$, $$\tfrac{4}{27}$$, and $$\tfrac13 \left(\tfrac49\right)^{n-1}$$. (c) $$\tfrac85$$ of the first triangle. (d) A finite area can have a boundary without a finite length. The limit figure is called the Koch snowflake, after Helge von Koch, who described the curve in 1904.

</details>

**13.** How many throws of a die does it take on average until the first six? The chance that the first six comes with throw k is $$\left(\tfrac56\right)^{k-1} \cdot \tfrac16$$: first $$k - 1$$ misses, then a six. The average is each k times its chance, added over all k:

$$\frac16 \sum_{k=1}^{\infty} k \left(\frac56\right)^{k-1}$$

This series is not geometric, because of the factor k. The trick of lesson 5.2 still works.

(a) Let $$T_n = 1 + 2x + 3x^2 + \dots + n\,x^{n-1}$$. Multiply by x, subtract, and show that $$(1 - x)\,T_n = 1 + x + x^2 + \dots + x^{n-1} - n\,x^n$$. (b) For x between −1 and 1, the term $$n\,x^n$$ shrinks to nothing as n grows. Take that as given, and test it for $$x = \tfrac56$$ with n = 10, 50 and 100. Then find the sum of the whole series $$1 + 2x + 3x^2 + \dots$$ (c) Find the average number of throws. (d) A machine part fails on any given day with a chance of 2%. How many days does it last on average? (e) How likely is it that the first six takes more than six throws?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Write the two sums under each other, shifted by one place.

$$\begin{aligned} T_n &= 1 + 2x + 3x^2 + \dots + n\,x^{n-1} \\[4pt] x\,T_n &= \phantom{1 + {}} x + 2x^2 + \dots + (n-1)\,x^{n-1} + n\,x^n \end{aligned}$$

Subtract. In every column the numbers in front differ by 1.

$$(1 - x)\,T_n = 1 + x + x^2 + \dots + x^{n-1} - n\,x^n$$

(b) For $$x = \tfrac56$$: $$10 \cdot \left(\tfrac56\right)^{10} \approx 1.6$$, then $$50 \cdot \left(\tfrac56\right)^{50} \approx 0.0055$$, then $$100 \cdot \left(\tfrac56\right)^{100} \approx 0.0000012$$. The power shrinks much faster than n grows. So for large n the last term drops out, and what is left on the right is a geometric series with the sum $$\tfrac{1}{1-x}$$.

$$\begin{aligned} &(1 - x)\,T = \frac{1}{1 - x} \\[4pt] &\text{so}\quad \sum_{k=1}^{\infty} k\,x^{k-1} = \frac{1}{(1-x)^2} \end{aligned}$$

(c) With $$x = \tfrac56$$: $$\tfrac{1}{(1/6)^2} = 36$$, and the average is $$\tfrac16 \cdot 36 = 6$$ throws.

(d) The same sum with a chance p in place of $$\tfrac16$$: the average is $$p \cdot \tfrac{1}{p^2} = \tfrac1p$$. For p = 0.02 that is 50 days.

(e) More than six throws means six misses in a row: $$\left(\tfrac56\right)^6 \approx 0.335$$. In about two cases out of three the six comes within six throws. The average of 6 is held up by the rare long waits.

**Check.** Add the first terms of (c) by machine or by hand: the first six terms give 1.98, the first twenty give 5.32, and the first hundred give 5.999999. For (a), try n = 2: $$(1 - x)(1 + 2x) = 1 + x - 2x^2$$, as the formula says.

**Answer:** (a) As shown. (b) $$\tfrac{1}{(1-x)^2}$$. (c) 6 throws. (d) 50 days. (e) About 33.5%. Something that happens with the chance p each time takes $$\tfrac1p$$ tries on average. The series behind that rule is the geometric series with one more factor, and it gives in to the same trick, used once more.

</details>

## In a paper

In 2013 a group at DeepMind Technologies published "Playing Atari with Deep Reinforcement Learning" (V. Mnih, K. Kavukcuoglu, D. Silver, A. Graves, I. Antonoglou, D. Wierstra and M. Riedmiller, a workshop paper that is on arXiv). One program learned to play seven video games of the Atari 2600 console. It was given the picture on the screen, the score, a signal at the end of a game and the list of possible actions, and nothing else. At every step it chooses an action and receives a reward r, the change of the score. What exactly should such a program try to make large? The paper says:

> The goal of the agent is to interact with the emulator by selecting actions in a way that maximises future rewards. We make the standard assumption that future rewards are discounted by a factor of γ per time-step, and define the future discounted return at time t as $$R_t = \sum_{t'=t}^{T} \gamma^{\,t'-t}\, r_{t'}$$, where T is the time-step at which the game terminates.

And about the rewards, in the section on the experiments:

> Since the scale of scores varies greatly from game to game, we fixed all positive rewards to be 1 and all negative rewards to be −1, leaving 0 rewards unchanged.

Read it with this lesson.

- **$$t'$$** is the index of the sum. It runs over the time steps from now, t, to the end of the game, T. The exponent $$t' - t$$ counts the steps from now: 0 for the reward of this step, 1 for the next one.
- **"discounted by a factor of γ per time-step"** says that the weights of the rewards are 1, γ, γ², …: a geometric sequence. The Greek letter γ, gamma, is its ratio, a number between 0 and 1 that the authors choose. This paper does not state the value that was used. Values such as 0.99 are common, and the exercise takes 0.99.
- **T is finite.** The paper assumes that every game ends after a finite number of steps. So $$R_t$$ is an ordinary sum, and a partial sum of a series. But T can be very large, and it differs from game to game. A bound that comes from the whole series holds for every T at once.
- It is the scholarship of Example 1 again, with rewards in the place of payments and γ in the place of $$\tfrac{1}{1.04}$$.

{% include figure.html name="inf-discount" caption="The weight that a reward gets, by how many steps ahead it lies. With the factor 0.99 the program looks some hundreds of steps ahead. With 0.9 it looks a few dozen." %}

<details class="check" markdown="1">
<summary>Work it: (a) Write out the return for a game that ends three steps from now. (b) With the rewards fixed to −1, 0 and 1, between which bounds does the return lie, however long the game is? Give them for γ = 0.99. (c) How much does a reward count that lies 50 steps ahead? 500 steps ahead? After how many steps does a reward count less than 1%? The program chooses an action on every fourth picture, and the console shows 60 pictures a second. How many seconds is that? (d) Answer (b) and (c) for γ = 0.9. (e) What goes wrong with γ = 1 in a game that never ends? Then open.</summary>

(a) With T = t + 3 the index takes four values.

$$R_t = r_t + \gamma\,r_{t+1} + \gamma^2\,r_{t+2} + \gamma^3\,r_{t+3}$$

(b) The return is largest if every reward is 1. Then it is a partial sum of $$1 + \gamma + \gamma^2 + \dots$$, and every partial sum of a series with positive terms is below the sum of the series.

$$R_t \le 1 + \gamma + \gamma^2 + \dots = \frac{1}{1 - \gamma}$$

In the same way it is never below $$-\tfrac{1}{1-\gamma}$$. For γ = 0.99 the return lies between −100 and 100, for a game of ten steps and for a game of ten million.

(c) $$0.99^{50} \approx 0.605$$ and $$0.99^{500} \approx 0.0066$$. A reward counts less than 1% when

$$0.99^n < 0.01 \qquad\text{so}\qquad n > \frac{\ln 0.01}{\ln 0.99} \approx 458.2$$

From step 459 on. The program acts 15 times a second, so 459 steps are about 31 seconds of play. What lies further ahead than half a minute hardly counts.

(d) For γ = 0.9 the bounds are −10 and 10. A reward counts less than 1% from $$\tfrac{\ln 0.01}{\ln 0.9} \approx 43.7$$ on, so from step 44, which is 3 seconds of play. This program would be short-sighted: a reward 50 steps ahead counts 0.5%.

(e) With γ = 1 the weights are all 1, and the return of a game without an end is $$r_t + r_{t+1} + r_{t+2} + \dots$$ With a reward of 1 at every step that series has no sum, and two ways of playing that both collect rewards for ever cannot be compared. The discount is what makes "the total of all future rewards" a number.

The number $$\tfrac{1}{1-\gamma}$$ does its two jobs of Step 6 here. It is the largest return, 100. And it is the rough number of steps over which the program plans, as you can see in the figure: after 100 steps the weight is down to 0.37. Papers call it the horizon of the discount.

</details>

## In code

Optional. Nothing later depends on it.

Partial sums, the sum, and the number of terms until a given share is missing.

```python
from fractions import Fraction


def partial_sums(a, r, n):
    """The first n partial sums of a + ar + ar^2 + ..."""
    total, term, found = 0, a, []
    for _ in range(n):
        total += term
        term *= r
        found.append(total)
    return found


def geometric_sum(a, r):
    """The sum of the whole series, or None if there is none."""
    if not -1 < r < 1:
        return None
    return a / (1 - r)


def terms_needed(r, share):
    """The number of terms after which less than share is missing."""
    n = 0
    while abs(r) ** n >= share:
        n += 1
    return n


if __name__ == "__main__":
    print([round(s, 1) for s in partial_sums(1000, 0.7, 6)])
    print(round(geometric_sum(1000, 0.7), 1), geometric_sum(1, 2))
    print(terms_needed(0.7, 1 / 3333.3), terms_needed(0.99, 0.01))
    print(geometric_sum(Fraction(27, 100), Fraction(1, 100)))
    print(geometric_sum(Fraction(9, 10), Fraction(1, 10)))
    print(0.1 + 0.2, 0.1 + 0.2 == 0.3)
```

```text
[1000, 1700.0, 2190.0, 2533.0, 2773.1, 2941.2]
3333.3 None
23 459
3/11
1
0.30000000000000004 False
```

The first two lines are the cans. The function tests the ratio before it divides, and for 1 + 2 + 4 + … it answers `None` where the bare formula would answer −1. The third line gives the 23 rounds of Step 6 and the 459 steps of the paper. The next two are 0.2727… and 0.999… as exact fractions. The last line is problem 10: the computer's 0.1 and 0.2 are series that were rounded at a last digit, both upwards, and their sum is not the computer's 0.3.

**Task.** Write `repeating(start, block)`, which returns the fraction for the decimal that begins 0.`start` and then repeats `block` for ever. Both are given as strings of digits, and `start` may be empty. Try it on the decimals of Step 7 and of problem 3.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def repeating(start, block):
    """The fraction 0.<start><block><block>..., from its digits."""
    shift = 10 ** len(start)
    head = Fraction(int(start), shift) if start else Fraction(0)
    first = Fraction(int(block), shift * 10 ** len(block))
    return head + geometric_sum(first, Fraction(1, 10 ** len(block)))


if __name__ == "__main__":
    print(repeating("", "3"), repeating("", "27"), repeating("1", "6"))
    print(repeating("1", "23"), repeating("", "142857"), repeating("4", "9"))
```

```text
1/3 3/11 1/6
61/495 1/7 1/2
```

The function does what Step 7 does by hand: it splits off the start, takes the first block as the first term, and uses the ratio that belongs to the length of the block. The last call is 0.4999…, the second spelling of one half.

</details>
