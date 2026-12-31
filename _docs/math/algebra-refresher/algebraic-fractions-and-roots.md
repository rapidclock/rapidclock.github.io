---
title: "Algebraic Fractions and Roots"
description: "How to simplify, add and solve fractions that have letters in them, how to work with square roots, and why two steps in this lesson, multiplying by an expression and squaring, can invent solutions that are not there. Afterwards you can handle an unknown in a denominator or under a root, and you check every candidate as part of the method."
level: Beginner
time: 110 min
math: true
prereqs:
  - /math/algebra-refresher/fractions-ratios-percentages/
  - /math/algebra-refresher/quadratics/
next:
  - /math/algebra-refresher/units-estimates-and-checks/
---

## The problem

You drive 120 km to a town at 40 km/h, because of roadworks, and the same 120 km back at 60 km/h. What was your average speed for the whole trip?

Nearly everyone says 50. It is the number halfway between 40 and 60, and it is wrong.

Average speed is the total distance over the total time. The way out takes $$120 \div 40 = 3$$ hours. The way back takes $$120 \div 60 = 2$$ hours. So

$$\text{average speed} = \frac{240 \text{ km}}{5 \text{ h}} = 48 \text{ km/h}$$

{% include figure.html name="fractions-average-speed" caption="The two halves are equal in distance and unequal in time. You spend three of the five hours at the slower speed, so the average lies nearer to 40." %}

The speed sits in the *denominator* of the time, $$t = \dfrac{d}{v}$$, and quantities in a denominator do not average in the simple way. To see what they do instead, and to answer questions such as "how fast must I drive back to average 60?", you need to calculate with fractions that contain letters.

**How do you add, simplify and solve fractions when the unknown is below the line, or under a root?**

## Building the idea

### Step 1: The same rules as for numbers, and one thing that may not be cancelled

A fraction with letters in it, such as $$\dfrac{x^2 - 9}{x^2 + 3x}$$, is an **algebraic fraction**. The letters stand for numbers, so every rule from the [lesson on fractions](/math/algebra-refresher/fractions-ratios-percentages/) still holds. In particular, a fraction keeps its value when top and bottom are divided by the same number. That is **cancelling**, and it needs a common **factor**: something that the whole top and the whole bottom are multiplied by.

So factor first, then cancel:

$$\frac{x^2 - 9}{x^2 + 3x} = \frac{(x - 3)(x + 3)}{x\,(x + 3)} = \frac{x - 3}{x}$$

What may *not* be cancelled is a **term**, a piece that is added:

$$\frac{x + 3}{x + 5} \ \text{is not}\ \frac{3}{5}$$

Test it with a number, as always. For $$x = 1$$ the left side is $$\frac{4}{6}$$, about 0.67, and $$\frac{3}{5}$$ is 0.6. With plain numbers nobody would do it: $$\frac{1 + 3}{1 + 5}$$ is clearly not $$\frac{3}{5}$$.

One more thing comes with every algebraic fraction. Its denominator must not be zero. The fraction above has no value for $$x = 0$$ and for $$x = -3$$. These are its **excluded values**. The simplified form $$\frac{x - 3}{x}$$ has lost sight of −3, so note the excluded values *before* you cancel.

### Step 2: Multiplying and dividing

Top times top, bottom times bottom. To divide, multiply by the fraction turned upside down. (When you divide, watch one more thing. The top of the second fraction ends up below the line, so it must not be zero either.) Cancel before you multiply out, because it saves work:

$$\frac{x}{x + 1} \times \frac{x^2 - 1}{x^2} = \frac{x\,(x - 1)(x + 1)}{(x + 1)\,x^2} = \frac{x - 1}{x}$$

### Step 3: Adding and subtracting

As with numbers: the pieces must be of the same size first. Bring both fractions to a **common denominator**, then add the tops.

Take the trip from the start with letters: a distance d at speed a, and the same distance back at speed b. The total time is

$$\frac{d}{a} + \frac{d}{b} = \frac{d\,b}{a\,b} + \frac{d\,a}{a\,b} = \frac{d\,(a + b)}{ab}$$

The average speed is the total distance $$2d$$ over this time. Dividing by a fraction means multiplying by its reciprocal:

$$\text{average speed} = 2d \times \frac{ab}{d\,(a + b)} = \frac{2ab}{a + b}$$

The distance d has cancelled: the result is the same for 120 km and for 5 km. With 40 and 60 it gives $$\dfrac{2 \times 40 \times 60}{100} = 48$$, as before. This kind of average, for rates over equal distances, is called the **harmonic mean**. Unless the two speeds are equal, it lies below the halfway point, because more time is spent at the lower speed. The further apart the speeds are, the further below: at 10 and 90 km/h it is 18, not 50.

### Step 4: An unknown in the denominator

Now the question from the start: after 120 km at 40 km/h, how fast must you drive back so that the average for the whole trip is 60?

$$\frac{2 \times 40 \times v}{40 + v} = 60$$

The unknown is below the line. The way out is to **multiply both sides by the denominator**, which removes the fraction:

$$\begin{aligned} 80v &= 60\,(40 + v) \\ 80v &= 2400 + 60v \\ 20v &= 2400 \\ v &= 120 \end{aligned}$$

You would have to drive back at 120 km/h. Check with times: 3 hours out, 1 hour back, 240 km in 4 hours is 60 km/h.

There is a catch in "multiply both sides by the denominator". If the denominator is zero for some value of the unknown, you have multiplied both sides by zero there, and [that is the move that proves 1 = 2](/math/algebra-refresher/equations-and-formulas/). The step can produce candidates that are not solutions. The remedy has two parts: write down the excluded values before you start, and discard any candidate that is one of them.

### Step 5: Square roots

$$\sqrt{a}$$ means the number that is **not negative** and whose square is a. So $$\sqrt{9}$$ is 3, and only 3, even though −3 also has the square 9. (The equation $$x^2 = 9$$ has two solutions. The symbol $$\sqrt{9}$$ names one of them.)

Roots get on well with multiplication and division, as long as a and b are not negative (and b is not 0 when it stands below the line):

$$\sqrt{ab} = \sqrt{a}\,\sqrt{b} \qquad \sqrt{\frac{a}{b}} = \frac{\sqrt{a}}{\sqrt{b}}$$

That lets you pull square factors out of a root:

$$\begin{aligned} &\sqrt{50} = \sqrt{25 \times 2} = 5\sqrt{2} \\[4pt] &\sqrt{12} + \sqrt{27} = 2\sqrt{3} + 3\sqrt{3} = 5\sqrt{3} \end{aligned}$$

Roots do **not** get on with addition:

$$\begin{aligned} &\sqrt{9 + 16} = \sqrt{25} = 5 \\[4pt] &\text{but}\quad \sqrt{9} + \sqrt{16} = 3 + 4 = 7 \end{aligned}$$

And one that catches experienced people: $$\sqrt{x^2}$$ is not x. For $$x = -3$$ it is $$\sqrt{9} = 3$$. The root of a square is the [absolute value](/math/algebra-refresher/inequalities-and-absolute-value/): $$\sqrt{x^2} = \lvert x \rvert$$.

A root in a denominator can be moved to the top, which is called **rationalising**. It pays when results are added or compared: $$\frac{1}{\sqrt{2}} + \frac{\sqrt{2}}{2}$$ does not look like $$\sqrt{2}$$, until both are written with 2 below the line. Multiply top and bottom by the same root:

$$\frac{1}{\sqrt{2}} = \frac{1}{\sqrt{2}} \times \frac{\sqrt{2}}{\sqrt{2}} = \frac{\sqrt{2}}{2}$$

When the denominator is a sum or difference with a root, use the third pattern from the [lesson on expressions](/math/algebra-refresher/expressions/), $$(p - q)(p + q) = p^2 - q^2$$, which makes the root disappear:

$$\frac{1}{\sqrt{5} - 2} = \frac{1}{\sqrt{5} - 2} \times \frac{\sqrt{5} + 2}{\sqrt{5} + 2} = \frac{\sqrt{5} + 2}{5 - 4} = \sqrt{5} + 2$$

### Step 6: An unknown under a root

To free an unknown from a square root, square both sides:

$$\sqrt{2x + 1} = 5 \quad\text{so}\quad 2x + 1 = 25 \quad\text{so}\quad x = 12$$

Check: $$\sqrt{25} = 5$$. Fine.

But squaring has the same kind of catch as multiplying by a denominator, and Example 3 shows it in full. If two numbers are equal, their squares are equal. The reverse is false: 3 and −3 have equal squares and are not equal. So squaring can let in a candidate for which the two sides were *opposite* numbers, not equal ones.

<div class="callout callout-warn" markdown="1">
**Two steps in this lesson cannot be undone:** multiplying both sides by an expression that might be zero, and squaring both sides. After either of them, a candidate is only a candidate. It becomes a solution when it has passed the check in the **original** equation. Here the check is not good manners. It is part of the method.
</div>

## Why it works

**Cancelling.** $$\dfrac{ac}{bc} = \dfrac{a}{b}$$ because multiplying top and bottom by the same number c does not change a fraction, as the bar pictures of the first lesson showed. That argument needs c as a factor of the *whole* top and the *whole* bottom. In $$\frac{x + 3}{x + 5}$$ the x is not a factor of either.

**The product rule for roots.** Take a and b that are not negative, so that both roots exist. Is $$\sqrt{a}\,\sqrt{b}$$ really the root of ab? Square it:

$$\left(\sqrt{a}\,\sqrt{b}\right)^2 = \sqrt{a}^{\,2}\,\sqrt{b}^{\,2} = ab$$

It is not negative, and its square is ab. That is the definition of $$\sqrt{ab}$$. The same test shows why there is no such rule for sums: $$(\sqrt{a} + \sqrt{b})^2 = a + 2\sqrt{ab} + b$$, which has the extra middle term and so is not $$a + b$$.

**Why multiplying through can invent a solution.** Suppose an equation has the denominator $$x - 3$$. At $$x = 3$$ the original equation says nothing, because its fractions have no value. Multiplying by $$x - 3$$ and cancelling removes the denominator, and now both sides do have a value at $$x = 3$$. They may well be equal there. The smallest example is $$\frac{x}{x - 3} = \frac{3}{x - 3}$$. It becomes $$x = 3$$. The new equation is true at a place where the old one did not even exist.

**Why squaring can invent a solution.** The equation $$A = B$$ becomes $$A^2 = B^2$$. Bring everything to one side and factor:

$$\begin{aligned} &A^2 - B^2 = 0 \\[4pt] &\text{so}\quad (A - B)(A + B) = 0 \\[4pt] &\text{so}\quad A = B \ \text{or}\ A = -B \end{aligned}$$

The squared equation is the original **and** its mirror image $$A = -B$$, joined together. Its solutions are those of both, and only a check can tell them apart.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Whenever you are unsure whether a rule for fractions or roots is true, try it on small numbers: $$\frac{1}{2 + 2}$$ against $$\frac{1}{2} + \frac{1}{2}$$, or $$\sqrt{9 + 16}$$ against $$3 + 4$$. A rule that fails for numbers is not a rule. It takes ten seconds.
</div>

## Worked by hand

### Example 1: Subtracting two fractions

Write $$\dfrac{3}{x - 2} - \dfrac{2}{x + 1}$$ as a single fraction.

**Asked.** One fraction with the same value for every allowed x.

**Plan.** The denominators have no common factor, so the common denominator is their product. Excluded values first.

**Work.** Excluded: $$x = 2$$ and $$x = -1$$.

$$\begin{aligned} \frac{3}{x - 2} - \frac{2}{x + 1} &= \frac{3(x + 1)}{(x - 2)(x + 1)} - \frac{2(x - 2)}{(x - 2)(x + 1)} \\ &= \frac{3x + 3 - (2x - 4)}{(x - 2)(x + 1)} \\ &= \frac{x + 7}{(x - 2)(x + 1)} \end{aligned}$$

The line in the middle is where slips happen: the minus sign belongs to the *whole* second top, so $$-(2x - 4)$$ becomes $$-2x + 4$$.

**Close.** Test with a number that is not excluded, say $$x = 3$$. Original: $$\frac{3}{1} - \frac{2}{4} = 2.5$$. Result: $$\frac{10}{1 \times 4} = 2.5$$. They agree. The denominator is left in factored form on purpose: it shows the excluded values at a glance.

### Example 2: One hour less

A cyclist rides 60 km to the coast. On the way back she rides 5 km/h faster and needs 1 hour less. How fast did she ride on the way out?

**Asked.** The speed v on the way out, in km/h.

**Plan.** Time is distance over speed. The time out, minus the time back, is 1 hour. That gives an equation with v in two denominators. Multiply through by both, then solve what remains.

<details class="check" markdown="1">
<summary>Your move: write the equation and its excluded values. Then open.</summary>

$$\frac{60}{v} - \frac{60}{v + 5} = 1$$

Excluded: $$v = 0$$ and $$v = -5$$.

</details>

<details class="check" markdown="1">
<summary>Your move: multiply through by the common denominator. Which kind of equation appears? Then open.</summary>

Multiply every term by $$v(v + 5)$$:

$$\begin{aligned} 60(v + 5) - 60v &= v(v + 5) \\ 300 &= v^2 + 5v \\ v^2 + 5v - 300 &= 0 \end{aligned}$$

A quadratic. Note that the 1 on the right was multiplied too.

</details>

<details class="check" markdown="1">
<summary>Your move: solve it, and decide which candidates survive. Then open.</summary>

Two numbers with product −300 and sum 5: 20 and −15.

$$(v + 20)(v - 15) = 0 \quad\text{so}\quad v = 15 \ \text{or}\ v = -20$$

Neither is an excluded value, so both solve the equation. But a speed of −20 km/h is not a ride to the coast. $$v = 15$$.

</details>

**Close.** Out: $$60 \div 15 = 4$$ hours. Back at 20 km/h: 3 hours. One hour less. She rode out at 15 km/h.

### Example 3: A solution that is not one

Solve $$\sqrt{x + 3} = x - 3$$.

Here is the plan. Work it before you open the solution.

**Plan.** Square both sides to remove the root, solve the quadratic that appears, and then check each candidate in the original equation.

<details class="check" markdown="1">
<summary>Solution</summary>

$$\begin{aligned} x + 3 &= (x - 3)^2 \\ x + 3 &= x^2 - 6x + 9 \\ 0 &= x^2 - 7x + 6 \\ 0 &= (x - 1)(x - 6) \end{aligned}$$

Candidates: $$x = 1$$ and $$x = 6$$. Every step was done correctly. Now the check in the original.

$$x = 6$$: left $$\sqrt{9} = 3$$, right $$6 - 3 = 3$$. Equal. A solution.

$$x = 1$$: left $$\sqrt{4} = 2$$, right $$1 - 3 = -2$$. **Not equal.** The two sides are opposite numbers. Their squares agree, 4 and 4, which is why squaring let this candidate through.

{% include figure.html name="fractions-extraneous" caption="The root is the upper curve only, and the line meets it once, at x = 6. Squaring adds the lower, dashed branch, and the line meets that at x = 1." %}

**The wrong turn** is to stop after the quadratic and report "x = 1 or x = 6". No slip in the algebra would be to blame, and no amount of care with the algebra prevents it. Only the check does. A candidate like $$x = 1$$ is called an **extraneous solution**: it comes from the method and not from the problem.

There was a warning available before any calculation. The left side is a square root and so is never negative. The right side, $$x - 3$$, must then be at least 0, so any solution has $$x \ge 3$$. That rules out 1 on sight.

**Close.** The equation has exactly one solution, $$x = 6$$.

</details>

## What people get wrong

- **Cancelling terms.** $$\dfrac{x + 3}{x + 5}$$ is not $$\dfrac{3}{5}$$, and $$\dfrac{x^2 + x}{x}$$ is not $$x^2$$. (It is $$x + 1$$: factor the top as $$x(x + 1)$$ first.) *How to notice:* try $$x = 1$$.
- **"$$\dfrac{1}{a + b} = \dfrac{1}{a} + \dfrac{1}{b}$$."** With $$a = b = 1$$: $$\frac{1}{2}$$ against 2.
- **"$$\sqrt{a + b} = \sqrt{a} + \sqrt{b}$$."** $$\sqrt{9 + 16}$$ is 5, not 7. The same slip hides in $$\sqrt{x^2 + 9} = x + 3$$.
- **"$$\sqrt{x^2} = x$$."** It is $$\lvert x \rvert$$. For negative x the two differ.
- **A lost minus sign when subtracting a fraction.** The minus applies to the whole numerator: $$-(2x - 4) = -2x + 4$$.
- **Multiplying only some terms by the common denominator.** Every term on both sides is multiplied, including a lone number such as the 1 in Example 2.
- **Averaging rates as if they were amounts.** Speeds over equal distances, prices per litre for equal sums of money, rates of work: the plain average is wrong whenever the quantity sits in a denominator. *How to notice:* go back to totals, total distance over total time.
- **Reporting candidates without the check.** After multiplying by a denominator or squaring, see the warning box above.

## Your turn

State the excluded values where there are any, and check every candidate in the original equation.

### Warm-up

**1.** Simplify, and give the excluded values: (a) $$\dfrac{6x^2}{9x}$$   (b) $$\dfrac{x^2 - 16}{x^2 + 4x}$$   (c) $$\dfrac{x^2 + 5x + 6}{x^2 - 4}$$

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** Common factor $$3x$$: $$\dfrac{6x^2}{9x} = \dfrac{2x}{3}$$. Excluded: $$x = 0$$.

**(b)** $$\dfrac{(x - 4)(x + 4)}{x(x + 4)} = \dfrac{x - 4}{x}$$. Excluded: $$x = 0$$ and $$x = -4$$.

**(c)** $$\dfrac{(x + 2)(x + 3)}{(x - 2)(x + 2)} = \dfrac{x + 3}{x - 2}$$. Excluded: $$x = 2$$ and $$x = -2$$.

**Check.** With $$x = 1$$: (a) $$\frac{6}{9} = \frac{2}{3}$$. (b) $$\frac{-15}{5} = -3 = \frac{-3}{1}$$. (c) $$\frac{12}{-3} = -4 = \frac{4}{-1}$$.

**Answer:** (a) $$\frac{2x}{3}$$ without x = 0, (b) $$\frac{x - 4}{x}$$ without 0 and −4, (c) $$\frac{x + 3}{x - 2}$$ without 2 and −2

</details>

**2.** Work out and simplify: (a) $$\dfrac{x + 2}{x^2} \times \dfrac{3x}{x^2 - 4}$$   (b) $$\dfrac{x - 2}{6} \div \dfrac{x^2 - 4}{3}$$

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** $$\dfrac{3x\,(x + 2)}{x^2\,(x - 2)(x + 2)} = \dfrac{3}{x(x - 2)}$$. Excluded: 0, 2 and −2.

**(b)** Turn the second fraction over and multiply:

$$\frac{x - 2}{6} \times \frac{3}{(x - 2)(x + 2)} = \frac{3}{6\,(x + 2)} = \frac{1}{2(x + 2)}$$

Excluded: 2 and −2, because the divisor would be zero there. No letter stands below a line in the problem, and the result hides the 2.

**Check.** With $$x = 3$$: (a) $$\frac{5}{9} \times \frac{9}{5} = 1$$, and $$\frac{3}{3 \times 1} = 1$$. (b) $$\frac{1}{6} \div \frac{5}{3} = \frac{1}{10}$$, and $$\frac{1}{2 \times 5} = \frac{1}{10}$$.

**Answer:** (a) $$\frac{3}{x(x - 2)}$$, (b) $$\frac{1}{2(x + 2)}$$

</details>

**3.** Write as a single fraction: (a) $$\dfrac{2}{x} + \dfrac{3}{x + 1}$$   (b) $$\dfrac{1}{x - 1} - \dfrac{1}{x + 1}$$

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** $$\dfrac{2(x + 1) + 3x}{x(x + 1)} = \dfrac{5x + 2}{x(x + 1)}$$

**(b)** $$\dfrac{(x + 1) - (x - 1)}{(x - 1)(x + 1)} = \dfrac{2}{x^2 - 1}$$

Excluded: (a) 0 and −1, (b) 1 and −1.

**Check.** With $$x = 2$$: (a) $$1 + 1 = 2$$, and $$\frac{12}{6} = 2$$. (b) $$1 - \frac{1}{3} = \frac{2}{3}$$, and $$\frac{2}{3}$$.

**Answer:** (a) $$\frac{5x + 2}{x(x + 1)}$$, (b) $$\frac{2}{x^2 - 1}$$

</details>

**4.** Simplify: (a) $$\sqrt{72}$$   (b) $$\sqrt{75} - \sqrt{12}$$   (c) $$\dfrac{6}{\sqrt{3}}$$   (d) $$\dfrac{4}{\sqrt{7} - \sqrt{3}}$$

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** $$\sqrt{36 \times 2} = 6\sqrt{2}$$

**(b)** $$5\sqrt{3} - 2\sqrt{3} = 3\sqrt{3}$$

**(c)** $$\dfrac{6}{\sqrt{3}} \times \dfrac{\sqrt{3}}{\sqrt{3}} = \dfrac{6\sqrt{3}}{3} = 2\sqrt{3}$$

**(d)** $$\dfrac{4(\sqrt{7} + \sqrt{3})}{(\sqrt{7} - \sqrt{3})(\sqrt{7} + \sqrt{3})} = \dfrac{4(\sqrt{7} + \sqrt{3})}{7 - 3} = \sqrt{7} + \sqrt{3}$$

**Check.** With a calculator: (a) 8.485 both ways. (b) $$8.660 - 3.464 = 5.196 = 3 \times 1.732$$. (c) $$6 \div 1.732 = 3.464 = 2 \times 1.732$$. (d) $$4 \div 0.9137 = 4.378$$, and $$2.646 + 1.732 = 4.378$$.

**Answer:** (a) $$6\sqrt{2}$$, (b) $$3\sqrt{3}$$, (c) $$2\sqrt{3}$$, (d) $$\sqrt{7} + \sqrt{3}$$

</details>

**5.** Solve: (a) $$\dfrac{3}{x} + \dfrac{1}{2} = 2$$   (b) $$\sqrt{3x - 2} = 4$$   (c) $$\sqrt{x - 1} = -3$$

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** $$\dfrac{3}{x} = \dfrac{3}{2}$$, so $$x = 2$$. (Excluded: 0.)

**(b)** Square: $$3x - 2 = 16$$, so $$x = 6$$.

**(c)** A square root is never negative, so it can never equal −3: no solution. Squaring blindly would give $$x - 1 = 9$$ and the candidate $$x = 10$$, which fails the check: $$\sqrt{9} = 3$$, not −3.

**Check.** (a) $$\frac{3}{2} + \frac{1}{2} = 2$$. (b) $$\sqrt{18 - 2} = \sqrt{16} = 4$$.

**Answer:** (a) $$x = 2$$, (b) $$x = 6$$, (c) no solution

</details>

### In the wild

**6.** A runner wants to finish a race at an average speed of 12 km/h. A cramp slows her down, and she covers the first half of the distance at only 6 km/h. How fast must she run the second half?

<details class="check" markdown="1">
<summary>Solution</summary>

**Asked.** The speed v for the second half that brings the average for the whole race to 12 km/h.

**Work.** With the formula for two equal distances:

$$\begin{aligned} &\frac{2 \times 6 \times v}{6 + v} = 12 \\[4pt] &\text{so}\quad 12v = 72 + 12v \\[4pt] &\text{so}\quad 0 = 72 \end{aligned}$$

A false line without the unknown: there is no solution. No speed is fast enough.

**Why.** Go back to totals, with a race of 12 km to have numbers. At 12 km/h the whole race should take 1 hour. The first 6 km at 6 km/h have taken 1 hour. All of the time is gone, and half of the distance is still ahead.

**Check.** Even at 60 km/h the second half takes 0.1 h: 12 km in 1.1 h is about 10.9 km/h. The average creeps towards 12 and never arrives.

**Answer:** it is impossible, at any speed

</details>

**7.** Two resistors side by side in a circuit (in parallel) act like a single resistor R with $$\dfrac{1}{R} = \dfrac{1}{R_1} + \dfrac{1}{R_2}$$. (a) Write R as a single fraction in $$R_1$$ and $$R_2$$. (b) One resistor has 6 ohms, and together they should act like 4 ohms. What must the other be?

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** Add the fractions on the right, then turn both sides over:

$$\frac{1}{R} = \frac{R_2 + R_1}{R_1 R_2} \quad\text{so}\quad R = \frac{R_1 R_2}{R_1 + R_2}$$

Turning over is allowed here because both sides are single fractions. It would be the slip from the list above to turn over each term of a sum separately.

**(b)** $$\dfrac{1}{R_2} = \dfrac{1}{4} - \dfrac{1}{6} = \dfrac{3}{12} - \dfrac{2}{12} = \dfrac{1}{12}$$, so $$R_2 = 12$$ ohms.

**Check.** With the formula from (a): $$\dfrac{6 \times 12}{6 + 12} = \dfrac{72}{18} = 4$$.

**Answer:** (a) $$R = \dfrac{R_1 R_2}{R_1 + R_2}$$, (b) 12 ohms

</details>

**8.** From a height of h metres above the sea, the horizon is about $$d = 3.57\sqrt{h}$$ kilometres away. (a) How far can a person see whose eyes are 1.7 m above the water? (b) How high must a lookout be to see a ship 30 km away? (c) By what factor must the height grow to double the distance?

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** $$3.57 \times \sqrt{1.7} \approx 3.57 \times 1.3038 \approx 4.65$$ km.

**(b)** Solve for h. Divide by 3.57, then square:

$$\sqrt{h} = \frac{30}{3.57} \approx 8.403 \quad\text{so}\quad h \approx 70.6 \text{ m}$$

**(c)** For twice the distance, $$\sqrt{h}$$ must double, so h must grow by the factor $$2^2 = 4$$.

**Check.** (b) back in the formula: $$3.57 \times \sqrt{70.6} \approx 30.0$$. Squaring was safe here: both sides were positive, so no extra solution could enter. (c) with numbers: four times 1.7 m is 6.8 m, and $$3.57 \times \sqrt{6.8} \approx 9.31$$, which is twice 4.65.

**Answer:** (a) about 4.65 km, (b) about 70.6 m, (c) four times the height

</details>

**9.** A group of friends rents a boat for 360 and plans to split the cost equally. Two of them drop out, and each of the others has to pay 6 more. How many were in the group at first?

<details class="check" markdown="1">
<summary>Solution</summary>

**Asked.** The original number of friends, n.

**Work.** The share afterwards, minus the share before, is 6. Excluded: $$n = 0$$ and $$n = 2$$.

$$\frac{360}{n - 2} - \frac{360}{n} = 6$$

Multiply every term by $$n(n - 2)$$:

$$\begin{aligned} 360n - 360(n - 2) &= 6n(n - 2) \\ 720 &= 6n^2 - 12n \\ n^2 - 2n - 120 &= 0 \\ (n - 12)(n + 10) &= 0 \end{aligned}$$

$$n = 12$$, since a group cannot have −10 people.

**Check.** 12 friends pay 30 each. 10 friends pay 36 each. The difference is 6.

**Answer:** 12 friends

</details>

**10.** A flask holds 200 mL of a 30% sugar solution. How much water must be added to bring it down to 12%?

<details class="check" markdown="1">
<summary>Solution</summary>

**Work.** The sugar does not change: 30% of 200 mL is 60. Only the total grows, to $$200 + w$$.

$$
\begin{aligned}
\frac{60}{200 + w} &= 0.12 \\
60 &= 0.12\,(200 + w) \\
200 + w &= 500 \\
w &= 300
\end{aligned}
$$

**Check.** $$60 \div 500 = 0.12$$. It also makes sense: 12% is 30% divided by 2.5, so the total volume must be 2.5 times as large, and $$200 \times 2.5 = 500$$.

**Answer:** 300 mL of water

</details>

### Stretch

**11.** Find the mistake.

"Solve $$\dfrac{x}{x - 3} = \dfrac{3}{x - 3} + 2$$. Multiply by $$x - 3$$: $$x = 3 + 2(x - 3)$$, so $$x = 2x - 3$$, so $$x = 3$$."

<details class="check" markdown="1">
<summary>Solution</summary>

The algebra is right, and the answer is wrong. $$x = 3$$ is the excluded value: it makes the denominator $$x - 3$$ zero, and the original equation has no meaning there. The multiplication by $$x - 3$$ was a multiplication by zero at exactly this point.

The only candidate is not allowed, so the equation has **no solution**.

**How to notice.** Write "excluded: 3" before the first step, and compare at the end. Or check in the original: the left side becomes $$\frac{3}{0}$$.

A second way to see it: move the fraction over. $$\dfrac{x}{x - 3} - \dfrac{3}{x - 3} = \dfrac{x - 3}{x - 3} = 1$$ for every allowed x. So the equation claims $$1 = 2$$.

**Answer:** no solution

</details>

**12.** (a) Show that $$\sqrt{n + 1} - \sqrt{n} = \dfrac{1}{\sqrt{n + 1} + \sqrt{n}}$$. (b) Use it to estimate $$\sqrt{10001} - 100$$ without a calculator. (c) What does it say about the gaps between the square roots of neighbouring whole numbers?

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** Multiply and divide by the sum, so that the third pattern removes the roots:

$$\begin{aligned} &\left(\sqrt{n + 1} - \sqrt{n}\right) \times \frac{\sqrt{n + 1} + \sqrt{n}}{\sqrt{n + 1} + \sqrt{n}} \\[4pt] &\quad = \frac{(n + 1) - n}{\sqrt{n + 1} + \sqrt{n}} = \frac{1}{\sqrt{n + 1} + \sqrt{n}} \end{aligned}$$

**(b)** With $$n = 10000$$: $$\sqrt{10001} - 100 = \dfrac{1}{\sqrt{10001} + 100}$$. The root is just above 100, so the denominator is just above 200, and the difference is just below $$\dfrac{1}{200} = 0.005$$.

**(c)** The gap is one over the sum of the two roots, and that sum grows with n. So the square roots of neighbouring numbers crowd closer and closer together: about 0.41 between 1 and 2, about 0.05 between 100 and 101, about 0.005 here.

**Check.** A calculator gives $$\sqrt{10001} = 100.0049999$$, so the difference is 0.0049999.

This is rationalising run backwards, and it has a practical use. A computer that subtracts 100 from 100.0049999 throws away most of its digits. The form on the right adds, and loses nothing. It is the same cure as for the small root at the end of the [lesson on quadratics](/math/algebra-refresher/quadratics/).

**Answer:** (b) just under 0.005, (c) the gaps shrink, roughly like $$\frac{1}{2\sqrt{n}}$$

</details>

**13.** Two equal distances are covered at the speeds a and b, both positive. Show that the average speed $$\dfrac{2ab}{a + b}$$ is never greater than the halfway speed $$\dfrac{a + b}{2}$$, and say when the two are equal.

<details class="check" markdown="1">
<summary>Solution</summary>

**Plan.** To compare two quantities, look at their difference and show that it is never negative.

**Work.** Common denominator $$2(a + b)$$:

$$\begin{aligned} \frac{a + b}{2} - \frac{2ab}{a + b} &= \frac{(a + b)^2 - 4ab}{2(a + b)} \\[4pt] &= \frac{a^2 - 2ab + b^2}{2(a + b)} \\[4pt] &= \frac{(a - b)^2}{2(a + b)} \end{aligned}$$

The top is a square, so it is never negative. The bottom is positive because both speeds are. So the difference is never negative: the halfway speed is at least as large as the true average.

The difference is zero exactly when $$(a - b)^2 = 0$$, which means $$a = b$$: when you drive at the same speed both ways.

**Check.** With 40 and 60: $$50 - 48 = 2$$, and the formula gives $$\dfrac{20^2}{2 \times 100} = 2$$.

**Answer:** the difference is $$\dfrac{(a - b)^2}{2(a + b)}$$, which is zero only for $$a = b$$ and positive otherwise

</details>

## In a paper

In 1905 Albert Einstein published the paper that introduced special relativity. One expression in it appears wherever a moving clock or a moving ruler is compared with one at rest. In the paper, with v for the speed of the moving thing and V for the speed of light:

> $$\beta = \dfrac{1}{\sqrt{1 - \left(\dfrac{v}{V}\right)^2}}$$
>
> A. Einstein, *Zur Elektrodynamik bewegter Körper*, Annalen der Physik 17, 1905, §3

Today it is called the *Lorentz factor* and written $$\gamma$$, with c for the speed of light. It is an algebraic fraction with a root in its denominator, and this lesson is enough to read it completely. What matters is the ratio $$\frac{v}{V}$$, the speed as a fraction of the speed of light.

- **At rest,** $$v = 0$$: $$\dfrac{1}{\sqrt{1 - 0}} = 1$$. A factor of 1 changes nothing.
- **At 60% of the speed of light:** $$\dfrac{1}{\sqrt{1 - 0.36}} = \dfrac{1}{\sqrt{0.64}} = \dfrac{1}{0.8} = 1.25$$. A clock moving that fast is seen to run slow by this factor: while it ticks off 1 hour, 1 hour and 15 minutes pass for the observer.
- **At 99%:** $$\dfrac{1}{\sqrt{1 - 0.9801}} \approx 7.09$$.

{% include figure.html name="fractions-lorentz" caption="The factor stays close to 1 for most of the way and rises without limit as the speed approaches that of light." %}

Now the excluded values, which here are physics. At $$v = V$$ the root is $$\sqrt{0}$$ and the fraction divides by zero. Beyond it, the root would be of a negative number. The formula has no value at the speed of light and none above it, and that is how the theory says that nothing with mass reaches that speed.

The formula can also be solved for the speed. At what speed is the factor 2?

$$
\begin{aligned}
\frac{1}{\sqrt{1 - \left(\frac{v}{V}\right)^2}} &= 2 \\[4pt]
\sqrt{1 - \left(\tfrac{v}{V}\right)^2} &= \frac{1}{2} \\[4pt]
1 - \left(\tfrac{v}{V}\right)^2 &= \frac{1}{4} \\[4pt]
\left(\tfrac{v}{V}\right)^2 &= \frac{3}{4} \\[4pt]
\frac{v}{V} &= \frac{\sqrt{3}}{2} \approx 0.866
\end{aligned}
$$

The negative root is dropped, since v is a speed. Check: $$1 - 0.75 = 0.25$$, its root is 0.5, and one over that is 2. Clocks run at half speed at about 87% of the speed of light.

For everyday speeds the ratio is tiny and the factor is 1 to many decimal places, which is why nobody noticed before 1905. It is not always negligible, though. A navigation satellite moves at about 3.9 km/s, a ratio of about 0.000013, and the factor differs from 1 by about 8 parts in 100 billion. Over a day that is 7 millionths of a second, and the satellite's clock is corrected for it, because an error of that size in the timing would put your position off by about two kilometres. (A second effect, from gravity, works in the opposite direction and is larger. Both are corrected.)

## In code

Optional. A check for candidates, and the factor from the paper.

```python
import math


def survivors(left, right, candidates):
    """The candidates that really solve left(x) = right(x). The others are extraneous."""
    good = []
    for x in candidates:
        try:
            if math.isclose(left(x), right(x), abs_tol=1e-9):
                good.append(x)
        except (ZeroDivisionError, ValueError):
            pass          # the original equation has no value here
    return good


def lorentz(ratio: float) -> float:
    """The factor for a speed given as a fraction of the speed of light."""
    return 1 / math.sqrt(1 - ratio**2)


def main() -> None:
    print("Example 3: ", survivors(lambda x: math.sqrt(x + 3), lambda x: x - 3, [1, 6]))
    print("Problem 11:", survivors(lambda x: x / (x - 3), lambda x: 3 / (x - 3) + 2, [3]))
    print("Problem 5c:", survivors(lambda x: math.sqrt(x - 1), lambda x: -3, [10]))
    for ratio in (0.0, 0.1, 0.6, 0.866, 0.99, 0.999):
        print(f"  v/c = {ratio:5.3f}   factor = {lorentz(ratio):7.3f}")
    satellite = 3874 / 299_792_458
    print("satellite, seconds lost per day:", (lorentz(satellite) - 1) * 86_400)


if __name__ == "__main__":
    main()
```

The first three lines print `[6]`, `[]` and `[]`. The last line prints about `7.2e-06`. What does `lorentz(1.0)` do, and `lorentz(1.5)`? Predict, then try.

<details class="check" markdown="1">
<summary>Answer</summary>

`lorentz(1.0)` raises `ZeroDivisionError`, and `lorentz(1.5)` raises `ValueError`, because `math.sqrt` refuses a negative number. These are the two excluded cases of the formula, reported by the machine. A program that uses a formula must decide what to do at its excluded values, exactly as you must on paper.

</details>
