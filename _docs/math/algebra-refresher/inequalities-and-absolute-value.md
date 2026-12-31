---
title: "Inequalities and Absolute Value"
description: "How to solve a statement with 'less than' in it, why multiplying by a negative number turns the sign round, how 'and' differs from 'or', and how absolute value turns 'within a tolerance' into one short line. Afterwards you can solve, draw and test any linear inequality, and you know the one situation where the method needs a second look."
level: Beginner
time: 90 min
math: true
prereqs:
  - /math/algebra-refresher/equations-and-formulas/
next:
  - /math/algebra-refresher/lines/
---

## The problem

You have 500 in an account and take out 35 every week. During which weeks is there still more than 150 in it?

After w weeks the balance is $$500 - 35w$$, and it should be more than 150:

$$500 - 35w > 150$$

That looks like an equation with a different sign in the middle, so solve it like one. Subtract 500 from both sides, then divide by −35:

```text
500 − 35w > 150
     −35w > −350
        w > 10          ?
```

"The balance is above 150 only after week 10." That cannot be right. The money is going *down*. Check week 12: $$500 - 35 \times 12 = 80$$, which is not more than 150. Check week 2: $$500 - 70 = 430$$, which is, and week 2 is not "more than 10".

Every step would have been correct for an equation. One of them is not correct here, and the method broke without any warning. Only the check against the story showed it.

**Which moves does "less than" survive, and which turn it round?**

## Building the idea

### Step 1: An inequality is true for a whole stretch of numbers

$$x < 10$$ reads "x is less than 10". An **inequality** compares two expressions with one of four signs:

| Sign | Read as | 10 itself? |
| --- | --- | --- |
| $$x < 10$$ | x is less than 10 | not included |
| $$x \le 10$$ | x is at most 10 | included |
| $$x > 10$$ | x is greater than 10 | not included |
| $$x \ge 10$$ | x is at least 10 | included |

The sign points at the smaller side: the small end of < is next to the small number.

An equation like $$3x + 2 = 11$$ has one solution, a single point on the number line. An inequality usually has infinitely many: a whole stretch of the line.

{% include figure.html name="inequalities-rays" caption="A hollow circle means that the end point is not a solution. A filled circle means that it is." %}

Whether the end point belongs matters more than it looks. "Fewer than 10 items" and "at most 10 items" differ by one item at the till, and by one in every loop a programmer writes.

### Step 2: Adding and subtracting keep the order

Take two numbers on the line, 2 and 5. Add 4 to each: 6 and 9. Subtract 10 from each: −8 and −5. Both points slide the same distance in the same direction, so the one on the left stays on the left.

**Adding or subtracting the same number on both sides keeps an inequality true.** So far, inequalities behave exactly like equations.

### Step 3: Multiplying by a negative number turns the order round

Multiply 2 and 5 by 3: 6 and 15. The points move apart, but the left one stays left. Multiplying by a **positive** number keeps the order.

Now multiply 2 and 5 by −1.

{% include figure.html name="inequalities-mirror" caption="Multiplying by −1 reflects the number line in zero, and a mirror swaps left and right." %}

2 becomes −2, and 5 becomes −5. The number line has been reflected in zero. What was further right is now further left: $$2 < 5$$, but $$-2 > -5$$. A debt of 5 is worse than a debt of 2.

**Multiplying or dividing both sides by a negative number reverses the inequality sign.**

That is what went wrong with the account. The step "divide by −35" must turn the sign:

$$-35w > -350 \quad\text{becomes}\quad w < 10$$

The balance is above 150 in the weeks before week 10, which is what the story says. At week 10 itself it is exactly 150, and "more than 150" does not include that.

There is a way to avoid the flip altogether: move terms so that the coefficient of the unknown is positive. From $$500 - 35w > 150$$, add 35w to both sides and subtract 150:

$$350 > 35w \quad\text{so}\quad 10 > w$$

Reading $$10 > w$$ from right to left gives $$w < 10$$. The same answer, and no negative divisor in sight.

### Step 4: Two conditions: "and" or "or"

A room should be warmer than 18 degrees **and** at most 24. Both conditions must hold, so the solutions are the overlap. The two can be written as one chain:

$$18 < T \le 24$$

A machine part is rejected if it is shorter than 99 mm **or** longer than 101 mm. One of the conditions is enough, so the solutions are both stretches together. This cannot be written as a chain, because no number is below 99 and above 101 at once. It stays as two statements joined by "or":

$$L < 99 \quad\text{or}\quad L > 101$$

{% include figure.html name="inequalities-and-or" caption="'And' keeps the numbers where both conditions hold. 'Or' keeps the numbers where at least one does." %}

A chain is two inequalities that share their middle. As long as the unknown stands only in the middle, both can be solved in one go, doing each move to all **three** parts:

$$\begin{aligned} -3 &\le 2x + 1 < 7 && \\ -4 &\le 2x < 6 && \text{subtract 1 from all three parts} \\ -2 &\le x < 3 && \text{divide all three parts by 2} \end{aligned}$$

### Step 5: Absolute value is a distance

How far is −3 from zero? Three steps. How far is 3 from zero? Also three. The **absolute value** of a number, written with two bars, is its distance from zero:

$$\lvert {-3} \rvert = 3 \qquad \lvert 3 \rvert = 3 \qquad \lvert 0 \rvert = 0$$

A distance is never negative, so an absolute value is never negative.

The useful version has a subtraction inside. $$\lvert a - b \rvert$$ is the **distance between a and b**:

$$\lvert 7 - 4 \rvert = 3 \qquad \lvert 4 - 7 \rvert = \lvert {-3} \rvert = 3$$

The distance from 4 to 7 is the same as from 7 to 4, and the bars take care of that. From now on, read $$\lvert x - 4 \rvert$$ aloud as "the distance from x to 4". That reading turns every problem on this page into a picture.

### Step 6: "Within" and "outside"

A rod should be 250 mm long, give or take 0.5 mm. In words: the distance between its length L and 250 is at most 0.5.

$$\lvert L - 250 \rvert \le 0.5$$

On the number line, those are all points within 0.5 of 250: from 249.5 to 250.5. So the one statement with bars is the same as a chain:

$$\lvert L - 250 \rvert \le 0.5 \quad\text{means}\quad 249.5 \le L \le 250.5$$

{% include figure.html name="inequalities-distance" caption="The same centre and the same radius. 'At most 3 away' is one stretch in the middle. 'At least 3 away' is everything outside it." %}

The three cases, with centre c and a positive radius r:

| Statement | In words | Solutions |
| --- | --- | --- |
| $$\lvert x - c \rvert = r$$ | exactly r away from c | $$x = c - r$$ or $$x = c + r$$ |
| $$\lvert x - c \rvert \le r$$ | within r of c | $$c - r \le x \le c + r$$ |
| $$\lvert x - c \rvert \ge r$$ | at least r away from c | $$x \le c - r$$ or $$x \ge c + r$$ |

"Within" is an **and**. "Outside" is an **or**. If you can say the statement as a sentence about distance, you never have to memorise which is which.

The same sentence handles the odd cases. $$\lvert x \rvert < -2$$ asks for a distance below −2. No distance is negative, so there is no solution. $$\lvert x \rvert > -2$$ asks for a distance above −2. Every distance is, so every number is a solution.

## Why it works

Everything follows from one definition: **a < b means that b − a is positive.**

**Adding.** Compare $$a + c$$ with $$b + c$$. Their difference is $$(b + c) - (a + c) = b - a$$, the same positive number as before. The order is kept.

**Multiplying.** Compare $$ca$$ with $$cb$$. Their difference is $$cb - ca = c(b - a)$$, which is c times a positive number.

- If c is positive, the product is positive: $$ca < cb$$. The order is kept.
- If c is negative, the product is negative: $$ca > cb$$. The order is reversed.
- If c is zero, the product is zero: $$ca = cb$$. The inequality has been destroyed.

So the flip is not a rule that somebody decided on. It is what the sign of a product does.

**The danger that follows from it.** If you multiply both sides by an expression with a letter in it, you may not know whether it is positive or negative, and then you do not know whether to flip. Example 3 is about exactly this.

**Absolute value, without the picture.** For calculating, the distance from zero is

$$\lvert x \rvert = \begin{cases} x & \text{if } x \ge 0 \\ -x & \text{if } x < 0 \end{cases}$$

The brace means: look at the conditions on the right, find the one that is true for your x, and use that line only. The second line confuses people: "how can $$-x$$ be positive?" When x is negative, $$-x$$ is its opposite, and the opposite of a negative number is positive. For $$x = -3$$: $$-x = 3$$.

**The triangle inequality.** One more fact about distances, used in nearly every proof about errors and limits later in this track:

$$\lvert a + b \rvert \le \lvert a \rvert + \lvert b \rvert$$

If a and b have the same sign, or one of them is 0, the two sides are equal: $$\lvert 3 + 5 \rvert = 8 = 3 + 5$$. If they have opposite signs, they cancel in part or completely, and the left side is smaller: $$\lvert 3 + (-5) \rvert = 2$$, but $$3 + 5 = 8$$. In words: errors can cancel, but they can never add up to more than the sum of their sizes.

<div class="callout callout-tip" markdown="1">
**The check for an inequality has three parts.** Test the **end point** in the original (the two sides should be equal there). Test **one number inside** your solution (it should make the original true). Test **one number outside** (it should make it false). A forgotten flip fails the second and third test at once.

If the number line falls into more than two stretches, as with an absolute value or with a letter in a denominator, test one number in **every** stretch. In Example 3 the wrong answer x > 2 passes with x = 1 and fails with x = −1.
</div>

## Worked by hand

### Example 1: Solve, draw, test

Solve $$7 - 3x \le 2(x - 4)$$.

**Asked.** All x that make the left side at most as large as the right side.

**Plan.** Expand, then collect the x terms on the side where their coefficient ends up positive, so that no flip is needed.

**Work.**

$$\begin{aligned} 7 - 3x &\le 2x - 8 && \text{expand} \\ 7 &\le 5x - 8 && \text{add } 3x \text{ to both sides} \\ 15 &\le 5x && \text{add 8 to both sides} \\ 3 &\le x && \text{divide both sides by 5, which is positive} \end{aligned}$$

So $$x \ge 3$$: the number 3 and everything to the right of it.

**Close.** The three tests, in the original. End point, x = 3: $$7 - 9 = -2$$ and $$2 \times (-1) = -2$$. Equal, as it should be. Inside, x = 4: $$7 - 12 = -5$$ and $$2 \times 0 = 0$$, and $$-5 \le 0$$ is true. Outside, x = 0: $$7$$ and $$-8$$, and $$7 \le -8$$ is false. All three agree: $$x \ge 3$$.

### Example 2: A tolerance, in two languages

A thermostat keeps a room within 1.5 degrees of 21 °C. (a) Write that as one statement with absolute value, and as a chain. (b) The display shows Fahrenheit, $$F = 1.8\,C + 32$$. Between which readings does it stay?

**Asked.** A statement about C, then a range of values of F.

<details class="check" markdown="1">
<summary>Your move: write (a) both ways, then open.</summary>

"Within 1.5 of 21" is a distance of at most 1.5:

$$\lvert C - 21 \rvert \le 1.5 \quad\text{which means}\quad 19.5 \le C \le 22.5$$

</details>

<details class="check" markdown="1">
<summary>Your move: turn the chain for C into a chain for F. Which moves, and does any of them flip the signs? Then open.</summary>

Build $$1.8\,C + 32$$ in the middle, doing each move to all three parts. Multiply by 1.8, which is positive, so nothing flips:

$$35.1 \le 1.8\,C \le 40.5$$

Add 32:

$$67.1 \le F \le 72.5$$

</details>

**Close.** Check the end points with the formula: $$1.8 \times 19.5 + 32 = 67.1$$ and $$1.8 \times 22.5 + 32 = 72.5$$. And the centre: 21 °C is 69.8 °F, which is midway between 67.1 and 72.5. In Fahrenheit the statement reads $$\lvert F - 69.8 \rvert \le 2.7$$: the centre was converted by the formula, and the radius was only multiplied by 1.8, because a *difference* of temperatures does not feel the +32.

### Example 3: When you do not know the sign of what you multiply by

Solve $$\dfrac{6}{x} < 3$$.

The obvious route: multiply both sides by x to get $$6 < 3x$$, so $$x > 2$$. Before you accept that, test a number that the answer rules out. Take x = −1: $$\frac{6}{-1} = -6$$, and $$-6 < 3$$ is true. So −1 is a solution, and "x > 2" has missed it.

Here is the plan. Work it before you open the solution.

**Plan.** Multiplying by x keeps the sign if x is positive and reverses it if x is negative. We do not know which. So do not guess: split into two cases, one for each sign, and solve each. (x = 0 is out from the start, since 6 cannot be divided by 0.)

<details class="check" markdown="1">
<summary>Solution</summary>

**Case 1: x is positive.** Multiplying by x keeps the sign:

$$6 < 3x \quad\text{so}\quad x > 2$$

Both conditions must hold, "x is positive" and "x > 2". Together: $$x > 2$$.

**Case 2: x is negative.** Multiplying by x reverses the sign:

$$6 > 3x \quad\text{so}\quad x < 2$$

Both must hold, "x is negative" and "x < 2". Together: $$x < 0$$. Every negative number is a solution.

**All solutions:** $$x < 0$$ or $$x > 2$$.

**Close.** Test each region. x = −1: $$-6 < 3$$, true. x = 1: $$6 < 3$$, false. x = 3: $$2 < 3$$, true. The end point x = 2 gives $$3 < 3$$, false, and it is rightly excluded. Now it also makes sense as a picture: $$\frac{6}{x}$$ is negative whenever x is negative, and a negative number is always below 3.

The obvious route found only Case 1. It was not wrong in what it did. It was wrong in what it silently assumed.

</details>

## What people get wrong

- **Not flipping when dividing by a negative.** $$-2x < 6$$ gives $$x > -3$$, not $$x < -3$$. *How to notice:* test x = 0. It satisfies the original ($$0 < 6$$), so it must be in the answer.
- **Flipping when there is no reason to.** The sign turns only when you multiply or divide **both sides by a negative number**. A negative number on the other side is no reason: $$2x > -6$$ gives $$x > -3$$. Subtracting is no reason either.
- **"$$\lvert x - 3 \rvert < 5$$ means $$x - 3 < 5$$."** That forgets the other side: x = −100 would pass. Within 5 of 3 means $$-5 < x - 3 < 5$$.
- **"$$\lvert a + b \rvert = \lvert a \rvert + \lvert b \rvert$$."** Only when a and b have the same sign, or one of them is 0. $$\lvert 3 + (-5) \rvert = 2$$.
- **"$$\lvert {-x} \rvert = x$$" or "$$\lvert x \rvert = x$$".** Both fail for negative x. $$\lvert x \rvert$$ is x or −x, whichever is not negative.
- **Writing an "or" as a chain.** "$$x < -1$$ or $$x > 3$$" is not "$$-1 > x > 3$$". The chain claims $$-1 > 3$$.
- **Multiplying both sides by a letter.** See Example 3. If its sign is unknown, split into cases.
- **Losing the end point.** < or ≤ is decided by the story ("more than" or "at least"), and it has to be carried through every line.

## Your turn

Close each one with the tests: every end point, and one number in every stretch between and beyond them.

### Warm-up

**1.** Solve $$4x - 7 < 2x + 5$$, and describe the solutions on the number line.

<details class="check" markdown="1">
<summary>Solution</summary>

Subtract 2x: $$2x - 7 < 5$$. Add 7: $$2x < 12$$. Divide by 2, which is positive: $$x < 6$$.

On the line: a hollow circle at 6, and everything to its left.

**Check.** End point 6: $$17$$ and $$17$$, equal. Inside, 0: $$-7 < 5$$, true. Outside, 10: $$33 < 25$$, false.

**Answer:** $$x < 6$$

</details>

**2.** Solve $$-3(x - 2) \ge 12$$.

<details class="check" markdown="1">
<summary>Solution</summary>

Expand: $$-3x + 6 \ge 12$$. Subtract 6: $$-3x \ge 6$$. Divide by −3 and **turn the sign**: $$x \le -2$$.

Or without a flip: divide the original by 3 to get $$-(x - 2) \ge 4$$, so $$-x + 2 \ge 4$$, add x and subtract 4: $$-2 \ge x$$.

**Check.** End point −2: $$-3 \times (-4) = 12$$, equal. Inside, −5: $$-3 \times (-7) = 21 \ge 12$$, true. Outside, 0: $$6 \ge 12$$, false.

**Answer:** $$x \le -2$$

</details>

**3.** Solve $$-5 < 3 - 2x \le 9$$.

<details class="check" markdown="1">
<summary>Solution</summary>

Do each move to all three parts. Subtract 3:

$$-8 < -2x \le 6$$

Divide by −2. **Both** signs turn:

$$4 > x \ge -3$$

Read from the right, in the usual order: $$-3 \le x < 4$$. Notice that the ≤ stays with the −3 and the < with the 4.

**Check.** x = −3: $$3 + 6 = 9$$, and $$9 \le 9$$ holds, so −3 is included. x = 4: $$3 - 8 = -5$$, and $$-5 < -5$$ fails, so 4 is excluded. Inside, 0: $$-5 < 3 \le 9$$, true.

**Answer:** $$-3 \le x < 4$$

</details>

**4.** Work out $$\lvert {-7} \rvert + \lvert 3 - 8 \rvert - \lvert {-2} \rvert \times \lvert 4 \rvert$$.

<details class="check" markdown="1">
<summary>Solution</summary>

Each pair of bars first, as if it were a bracket: $$\lvert {-7} \rvert = 7$$, $$\lvert 3 - 8 \rvert = \lvert {-5} \rvert = 5$$, $$\lvert {-2} \rvert = 2$$, $$\lvert 4 \rvert = 4$$.

$$7 + 5 - 2 \times 4 = 12 - 8 = 4$$

**Check.** With distances: −7 is 7 from zero, 3 and 8 are 5 apart, and 2 × 4 = 8. So $$7 + 5 - 8 = 4$$. The slip to avoid is $$\lvert 3 - 8 \rvert = \lvert 3 \rvert - \lvert 8 \rvert = -5$$. Bars do not spread over a subtraction, and an absolute value can never come out negative.

**Answer:** 4

</details>

**5.** Solve: (a) $$\lvert x - 4 \rvert = 6$$   (b) $$\lvert 2x + 1 \rvert \le 7$$   (c) $$\lvert x + 2 \rvert > 5$$

<details class="check" markdown="1">
<summary>Solution</summary>

Say each one as a sentence about distance.

**(a)** x is exactly 6 away from 4: $$x = 4 - 6 = -2$$ or $$x = 4 + 6 = 10$$.

**(b)** $$2x + 1$$ is within 7 of zero: $$-7 \le 2x + 1 \le 7$$. Subtract 1: $$-8 \le 2x \le 6$$. Divide by 2: $$-4 \le x \le 3$$.

**(c)** $$x + 2$$ is $$x - (-2)$$, so this says: x is more than 5 away from −2. That is $$x < -7$$ or $$x > 3$$.

**Check.** (a) $$\lvert {-2} - 4 \rvert = 6$$ and $$\lvert 10 - 4 \rvert = 6$$. (b) end points: $$\lvert {-8} + 1 \rvert = 7$$ and $$\lvert 6 + 1 \rvert = 7$$. Inside, 0: $$1 \le 7$$. (c) inside, 10: $$12 > 5$$, true. Outside, 0: $$2 > 5$$, false.

**Answer:** (a) $$x = -2$$ or $$x = 10$$, (b) $$-4 \le x \le 3$$, (c) $$x < -7$$ or $$x > 3$$

</details>

### In the wild

**6.** A taxi costs 3.50 to start and 1.80 per kilometre. You have 40. How far can you go?

<details class="check" markdown="1">
<summary>Solution</summary>

**Asked.** The distances k, in km, for which the fare is at most 40.

**Work.**

$$\begin{aligned} &3.50 + 1.80k \le 40 \\[4pt] &1.80k \le 36.50 \\[4pt] &k \le 20.27\ldots \end{aligned}$$

**Close.** At k = 20.27 the fare is $$3.50 + 36.49 = 39.99$$. At 21 km it would be 41.30, which is too much. In practice you round **down**, whatever the rounding rule from school says: 20.3 km would cost more than you have.

**Answer:** at most about 20.2 km

</details>

**7.** To keep a scholarship you need an average of at least 85 over four exams, each marked out of 100. (a) You have 88, 79 and 91. What do you need on the fourth? (b) A friend has 70, 75 and 80. What does your friend need?

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** $$\dfrac{88 + 79 + 91 + x}{4} \ge 85$$. Multiply by 4: $$258 + x \ge 340$$, so $$x \ge 82$$.

**(b)** $$\dfrac{70 + 75 + 80 + x}{4} \ge 85$$ gives $$225 + x \ge 340$$, so $$x \ge 115$$.

**Close.** The algebra in (b) is correct, and the answer is still "it cannot be done". The inequality does not know that an exam is marked out of 100. That condition, $$x \le 100$$, is part of the problem too, and $$x \ge 115$$ **and** $$x \le 100$$ have no number in common. Always ask which values the unknown is allowed to take in the real situation.

**Check.** (a) with 82: $$\frac{340}{4} = 85$$ exactly.

**Answer:** (a) at least 82, (b) it is impossible: the friend would need 115 out of 100

</details>

**8.** A bolt must have a diameter of 8.00 mm, with a tolerance of 0.05 mm either way. (a) Write the condition with absolute value. (b) Four bolts measure 7.96, 8.04, 8.06 and 7.949 mm. Which pass?

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** The distance between the diameter d and 8.00 is at most 0.05:

$$\lvert d - 8.00 \rvert \le 0.05 \quad\text{which is}\quad 7.95 \le d \le 8.05$$

**(b)** Work out each distance from 8.00.

| d | $$\lvert d - 8.00 \rvert$$ | passes? |
| --- | --- | --- |
| 7.96 | 0.04 | yes |
| 8.04 | 0.04 | yes |
| 8.06 | 0.06 | no |
| 7.949 | 0.051 | no |

**Check.** The last one is the instructive one. It rounds to 7.95, which would pass. The actual value is outside by a thousandth of a millimetre. Compare before you round.

**Answer:** (a) $$\lvert d - 8.00 \rvert \le 0.05$$, (b) the first two pass

</details>

**9.** A liquid at 90 °C cools by 4 degrees every minute. It can be poured into the mould once it is below 50 °C, and it must be poured before it falls to 30 °C, where it starts to set. During which minutes can it be poured?

<details class="check" markdown="1">
<summary>Solution</summary>

**Asked.** The times t, in minutes, at which the temperature is below 50 **and** above 30.

**Work.** After t minutes the temperature is $$90 - 4t$$.

$$\begin{aligned} 30 &< 90 - 4t < 50 && \\ -60 &< -4t < -40 && \text{subtract 90 from all three parts} \\ 15 &> t > 10 && \text{divide by } -4 \text{, and turn both signs} \end{aligned}$$

**Close.** At t = 10 the liquid is at exactly 50 °C, and at t = 15 at exactly 30 °C. In between, say at t = 12, it is at 42 °C, which is inside the range. At t = 5 it is at 70 °C: too hot, and rightly not in the answer. A forgotten flip would have given "t < 10 and t > 15", which no number satisfies, and that impossibility is itself a warning sign.

**Answer:** between minute 10 and minute 15

</details>

**10.** A scale is accurate to within 2% of the true weight. It shows 68.0 kg. Between which values does the true weight lie?

<details class="check" markdown="1">
<summary>Solution</summary>

**Asked.** The range of the true weight w. Percent of what? Of the *true* weight, which is the unknown.

**Work.** The reading is at least 98% and at most 102% of w:

$$0.98\,w \le 68.0 \le 1.02\,w$$

These are two conditions, and each one is solved for w. From the left, $$w \le \dfrac{68.0}{0.98} \approx 69.39$$. From the right, $$w \ge \dfrac{68.0}{1.02} \approx 66.67$$.

**Check.** If w = 66.67, a reading 2% too high is $$66.67 \times 1.02 = 68.0$$. If w = 69.39, a reading 2% too low is $$69.39 \times 0.98 = 68.0$$.

**The wrong turn.** "68 plus and minus 2% of 68" gives 66.64 to 69.36. That takes 2% of the reading. The difference is small here and grows quickly with the percentage: it is the [undo-a-percentage](/math/algebra-refresher/fractions-ratios-percentages/) trap from the first lesson.

**Answer:** between about 66.67 kg and 69.39 kg

</details>

### Stretch

**11.** Find the first line that is wrong, and say how a single test number would have shown that something was wrong.

$$\begin{aligned} 5 - x &> 2x - 4 && \text{(1)} \\ -x - 2x &> -4 - 5 && \text{(2)} \\ -3x &> -9 && \text{(3)} \\ x &> 3 && \text{(4)} \end{aligned}$$

<details class="check" markdown="1">
<summary>Solution</summary>

Lines (2) and (3) are fine: they subtract 2x and 5 from both sides and collect. Line (4) divides by −3 and does not turn the sign. It should read $$x < 3$$.

**The test.** Take x = 0, which line (4) rules out. In line (1): $$5 > -4$$. True. So 0 is a solution, and an answer that excludes it is wrong. A test with x = 10, which line (4) allows, shows the same from the other side: $$-5 > 16$$ is false.

**Answer:** line (4). Correct: $$x < 3$$

</details>

**12.** Solve $$\dfrac{4}{x - 1} \ge 2$$.

<details class="check" markdown="1">
<summary>Solution</summary>

The sign of $$x - 1$$ is unknown, so split into cases. ($$x = 1$$ is excluded: it would divide by zero.)

**Case 1: $$x - 1$$ is positive, so $$x > 1$$.** Multiplying keeps the sign:

$$4 \ge 2(x - 1) = 2x - 2 \quad\text{so}\quad 6 \ge 2x \quad\text{so}\quad x \le 3$$

Together with $$x > 1$$: $$1 < x \le 3$$.

**Case 2: $$x - 1$$ is negative, so $$x < 1$$.** Multiplying turns the sign:

$$4 \le 2x - 2 \quad\text{so}\quad x \ge 3$$

Together with $$x < 1$$: impossible. This case gives nothing. (It makes sense: with $$x < 1$$ the fraction is negative, and no negative number is at least 2.)

**Check.** x = 3: $$\frac{4}{2} = 2$$, and $$2 \ge 2$$ holds, so 3 is included. x = 2: $$4 \ge 2$$, true. x = 5: $$1 \ge 2$$, false. x = 0: $$-4 \ge 2$$, false.

**Answer:** $$1 < x \le 3$$

</details>

**13.** Two shops stand on a straight road, at kilometre 1 and at kilometre 5. A van at kilometre x has to visit both, and $$\lvert x - 1 \rvert + \lvert x - 5 \rvert$$ is the sum of its distances to them. For which x is this sum (a) equal to 4, (b) equal to 10, (c) equal to 2? Think about distances before you calculate anything.

<details class="check" markdown="1">
<summary>Solution</summary>

The shops are 4 km apart.

**(a)** If the van stands anywhere **between** the shops, the two distances add up to the whole gap, which is 4. If it stands outside, it is further than 4 from the far shop alone. So the sum is 4 exactly for $$1 \le x \le 5$$: not one solution, but a whole stretch.

**(b)** The van must be outside. Each kilometre further out adds 1 to *both* distances, so 2 to the sum. To get from 4 up to 10 takes 3 km beyond a shop: $$x = 5 + 3 = 8$$ or $$x = 1 - 3 = -2$$.

**(c)** Never. By (a), the sum is at least 4 wherever the van stands.

**Check.** (a) x = 2: $$1 + 3 = 4$$. (b) x = 8: $$7 + 3 = 10$$, and x = −2: $$3 + 7 = 10$$.

**By calculation,** for those who want it: for $$x \ge 5$$ both bars can be dropped, $$(x - 1) + (x - 5) = 2x - 6$$, which is 10 at x = 8. For $$x \le 1$$ both contents are negative, $$(1 - x) + (5 - x) = 6 - 2x$$, which is 10 at x = −2. In between, $$(x - 1) + (5 - x) = 4$$, with no x left.

A depot that should be as close as possible to both shops in total can stand anywhere between them. With three shops in a row the best place is the middle shop. This is the idea behind the *median*, which Stage 14 returns to.

**Answer:** (a) every x with $$1 \le x \le 5$$, (b) $$x = -2$$ or $$x = 8$$, (c) no x

</details>

## In a paper

Programs that find objects in photos must be told how wrong a predicted box is. A widely used paper defines the penalty for an error x like this:

> $$\text{smooth}_{L_1}(x) = \begin{cases} 0.5\,x^2 & \text{if } \lvert x \rvert < 1 \\ \lvert x \rvert - 0.5 & \text{otherwise} \end{cases}$$
>
> Ross Girshick, *Fast R-CNN*, 2015, equation (3)

Everything on this page is in that one line. The inequality $$\lvert x \rvert < 1$$ is a condition, and it chooses which of two rules applies. Read with the distance picture: "if the error is within 1 of zero".

- **Small errors, $$-1 < x < 1$$:** the penalty is $$0.5x^2$$. For x = 0.5 that is 0.125.
- **Large errors, $$x \le -1$$ or $$x \ge 1$$:** the penalty is $$\lvert x \rvert - 0.5$$. For x = 3 that is 2.5, and for x = −3 also 2.5, because of the bars.

Why two rules? Compare with squaring everywhere: $$0.5 \times 3^2 = 4.5$$, and for an error of 10 it would be 50 against 9.5. The square punishes large errors enormously, so a single wild measurement would dominate everything. The second rule grows only in step with the error. The paper says so in the sentence that follows the definition: the function is less sensitive to outliers.

And why the −0.5? Check the border. At $$\lvert x \rvert = 1$$ the first rule gives 0.5 and the second gives $$1 - 0.5 = 0.5$$. The two pieces meet, so the penalty does not jump when an error crosses 1. A function made of pieces that are joined like this is the subject of a lesson in Stage 3. The idea is older than the paper: the statistician Peter Huber introduced such a penalty in 1964, with an adjustable border in place of 1.

## In code

Optional. A computer cannot solve an inequality by algebra without a library, but it can test your solution against the original on thousands of numbers.

```python
def agree(original, solution, lo=-20.0, hi=20.0, step=0.125) -> bool:
    """Do the original statement and your solution say the same at every test point?"""
    x = lo
    while x <= hi:
        try:
            if original(x) != solution(x):
                print("  they disagree at x =", x)
                return False
        except ZeroDivisionError:
            pass                      # the original has no value here
        x += step
    return True


def main() -> None:
    print("500 - 35w > 150  vs  w > 10:")
    print(" ", agree(lambda w: 500 - 35 * w > 150, lambda w: w > 10))
    print("500 - 35w > 150  vs  w < 10:",
          agree(lambda w: 500 - 35 * w > 150, lambda w: w < 10))
    print("6/x < 3  vs  x > 2:")
    print(" ", agree(lambda x: 6 / x < 3, lambda x: x > 2))
    print("6/x < 3  vs  x < 0 or x > 2:",
          agree(lambda x: 6 / x < 3, lambda x: x < 0 or x > 2))
    print("|x - 4| <= 3  vs  1 <= x <= 7:",
          agree(lambda x: abs(x - 4) <= 3, lambda x: 1 <= x <= 7))


if __name__ == "__main__":
    main()
```

The first and third comparisons print a point of disagreement and `False`. The others print `True`. Python writes absolute value as `abs(...)` and allows chains like `1 <= x <= 7`. Use `agree` on your answers to problems 3, 5 and 12.
