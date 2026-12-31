---
title: "Systems of Linear Equations"
description: "How to find two unknowns from two conditions: as the crossing point of two lines, by substitution and by elimination. Why the methods are allowed, how to see in advance whether there is one solution, none or infinitely many, and why two equations are not always two pieces of information."
level: Beginner
time: 100 min
math: true
prereqs:
  - /math/algebra-refresher/lines/
next:
  - /math/algebra-refresher/quadratics/
---

## The problem

A café owner blends two coffees. Beans A cost 12 per kilogram, beans B cost 20 per kilogram. She wants 50 kg of a blend that costs her 15 per kilogram. How much of each does she need?

A first thought: 15 is closer to 12 than to 20, so more of A than of B. But how much more? Try 30 kg of A and 20 kg of B: that costs $$30 \times 12 + 20 \times 20 = 760$$, and 50 kg at 15 should cost 750. Close, but wrong. Try 32 and 18: 744. Too little now. Guessing will get there in the end, and it will have to start again from nothing when the price changes.

The trouble is that there are **two unknowns**. Write a for the kilograms of A and b for the kilograms of B. The total weight gives one equation:

$$a + b = 50$$

By itself it does not settle anything. $$(30, 20)$$ fits, and so do $$(32, 18)$$, $$(10, 40)$$ and endlessly many other pairs. One equation cannot pin down two numbers.

**How do you find the one pair of numbers that satisfies two conditions at the same time?**

## Building the idea

### Step 1: One equation in two unknowns is a whole line of solutions

Take $$a + b = 50$$ and plot every pair that fits, with a along the x-axis and b along the y-axis. Solved for b it reads $$b = -a + 50$$: a line with slope −1 and intercept 50, as in the [last lesson](/math/algebra-refresher/lines/). Every point of that line is a solution of the first condition, and no other point is.

The cost gives the second condition. a kilograms at 12 plus b kilograms at 20 must come to $$50 \times 15 = 750$$:

$$12a + 20b = 750$$

This is a line too. Two equations that are meant to hold together are called a **system**, and a **solution of the system** is a pair of numbers that satisfies both.

### Step 2: The solution is where the lines cross

A pair that satisfies both conditions must lie on both lines. Two lines that are not parallel have exactly one point in common.

{% include figure.html name="systems-blend" caption="Every point of the steeper line weighs 50 kg in total. Every point of the other line costs 750. Only the crossing point does both." %}

From the picture, the crossing is near $$a = 31$$, $$b = 19$$. A picture shows that there is exactly one answer and roughly where it is. It cannot give the exact value. For that there are two methods of calculation, and both rest on the same idea: **turn two equations with two unknowns into one equation with one unknown**, which you can already solve.

Before the methods, get a feeling for how two lines can lie.

{% include viz.html type="function-plot" family="two-lines" caption="Give both lines the same slope and watch the crossing point run away. Then give them the same intercept as well." %}

### Step 3: Substitution

The first equation is easy to solve for a:

$$a = 50 - b$$

This says: wherever a appears, $$50 - b$$ may stand in its place. Do that in the second equation:

$$\begin{aligned} 12(50 - b) + 20b &= 750 && \text{an equation in } b \text{ alone} \\ 600 - 12b + 20b &= 750 \\ 8b &= 150 \\ b &= 18.75 \end{aligned}$$

Then go back for the other unknown: $$a = 50 - 18.75 = 31.25$$.

Check in **both** original equations. Weight: $$31.25 + 18.75 = 50$$. Cost: $$12 \times 31.25 + 20 \times 18.75 = 375 + 375 = 750$$. The owner needs 31.25 kg of A and 18.75 kg of B.

**Substitution** suits a system in which one unknown is easy to isolate.

### Step 4: Elimination

Look at this system:

$$\begin{aligned} 3x + 2y &= 16 \\ 5x - 2y &= 8 \end{aligned}$$

Isolating either unknown would bring fractions. But the first equation has $$+2y$$ and the second has $$-2y$$. Add the two equations, left side to left side and right side to right side:

$$\begin{aligned} &(3x + 2y) + (5x - 2y) = 16 + 8 \\[4pt] &\text{so}\quad 8x = 24 \\[4pt] &\text{so}\quad x = 3 \end{aligned}$$

The y has gone: it has been **eliminated**. Put $$x = 3$$ into either equation: $$9 + 2y = 16$$, so $$y = 3.5$$.

Usually the coefficients do not match by themselves. Then you make them match, by multiplying each equation by a suitable number first:

$$\begin{aligned} 2x + 3y &= 12 && \text{times 4:} & 8x + 12y &= 48 \\ 5x - 4y &= 7 && \text{times 3:} & 15x - 12y &= 21 \end{aligned}$$

Now the y terms are $$+12y$$ and $$-12y$$. Adding gives $$23x = 69$$, so $$x = 3$$, and then $$6 + 3y = 12$$ gives $$y = 2$$.

There is a picture behind this. The equation $$x = 3$$ is itself a line, a vertical one, and it passes through the same crossing point. Elimination trades the two slanted lines for an upright one and a flat one, whose crossing point can simply be read off.

{% include figure.html name="systems-elimination" caption="The same crossing point, described by four lines. The two dashed ones, x = 3 and y = 2, are what elimination produces." %}

### Step 5: Three possible endings

Two lines in a plane can lie in three ways, and so a system of two linear equations has three possible endings.

{% include figure.html name="systems-three-endings" caption="Crossing lines: one solution. Parallel lines: none. The same line written twice: every point of it." %}

The algebra reports each ending in its own way, exactly as for [single equations](/math/algebra-refresher/equations-and-formulas/):

| The lines | What the algebra does | Solutions |
| --- | --- | --- |
| cross | gives one value for each unknown | exactly one pair |
| are parallel | both unknowns vanish, leaving a false line such as $$0 = 5$$ | none |
| are the same line | both unknowns vanish, leaving a true line such as $$0 = 0$$ | infinitely many |

For example, $$x + 2y = 4$$ and $$2x + 4y = 13$$. Twice the first is $$2x + 4y = 8$$. Subtract it from the second: $$0 = 5$$. No pair can make $$2x + 4y$$ equal to 8 and to 13 at once.

### Step 6: Three unknowns, the same idea once more

Three unknowns need three conditions. The plan does not change: eliminate one unknown to get a system of two equations in two unknowns, which you can solve.

$$\begin{aligned} x + y + z &= 6 && \text{(1)} \\ 2x - y + z &= 3 && \text{(2)} \\ x + 2y - z &= 2 && \text{(3)} \end{aligned}$$

The z terms are $$+z$$, $$+z$$ and $$-z$$. Add (1) and (3), then add (2) and (3). Both sums are free of z:

$$\begin{aligned} 2x + 3y &= 8 && \text{(1) + (3)} \\ 3x + y &= 5 && \text{(2) + (3)} \end{aligned}$$

From the second, $$y = 5 - 3x$$. In the first: $$2x + 15 - 9x = 8$$, so $$x = 1$$, then $$y = 2$$, and from (1), $$z = 3$$. Check all three: $$1 + 2 + 3 = 6$$, $$2 - 2 + 3 = 3$$, $$1 + 4 - 3 = 2$$.

Two things go wrong here. Eliminate the **same** unknown both times: if z goes from one pair and y from the other, you still have three unknowns. And let every equation take part: if (2) is never used, its condition is lost, and only the check in all three equations will tell you.

Systems with thousands of unknowns are solved in the same way, one elimination after another, by a computer. Stage 12 of this track organises that work.

## Why it works

**Why substitution is allowed.** The equation $$a = 50 - b$$ says that two expressions stand for the same number. Replacing a thing by its equal changes nothing, in any formula.

**Why you may add two equations.** Suppose $$A = B$$ and $$C = D$$. Add C to both sides of the first: $$A + C = B + C$$. But C and D are the same number, so on the right C may be replaced by D: $$A + C = B + D$$. Adding equations is the old rule "do the same to both sides" in disguise: you add the same *number* to both sides, written in two different ways.

**Why nothing is gained or lost.** Any pair that satisfies both original equations satisfies their sum. And the step can be undone: from the sum and one original, subtracting gives back the other. So the new system and the old one have exactly the same solutions.

**The general case, and the number that decides.** Solve the system with letters once, and every such system is solved:

$$\begin{aligned} ax + by &= e \\ cx + dy &= f \end{aligned}$$

Multiply the first by d and the second by b, then subtract, so that the y terms cancel:

$$adx - bcx = ed - bf \quad\text{so}\quad x = \frac{ed - bf}{ad - bc}$$

In the same way, eliminating x gives

$$y = \frac{af - ec}{ad - bc}$$

Both answers divide by the same number, $$ad - bc$$. If it is not zero, there is exactly one solution. If it is zero, the division is impossible, and the system has no solution or infinitely many. That fits the picture: the two lines have slopes $$-\frac{a}{b}$$ and $$-\frac{c}{d}$$, and these are equal exactly when $$ad = bc$$. (If b or d is 0, one of the lines is upright and has no slope. The test with $$ad - bc$$ still tells the truth: try it on $$x = 3$$ and $$x + y = 5$$.) And the two fractions really are a solution. Put them into $$ax + by$$, and the top becomes $$aed - abf + baf - bec = e(ad - bc)$$, so the result is e. The second equation works out in the same way.

The number $$ad - bc$$ is called the **determinant** of the system, and it returns in Stage 12.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Do not learn the two fractions by heart. Remember the idea, *make one unknown disappear*, and the one test worth carrying around: work out $$ad - bc$$ first. If it is zero, do not start solving. Ask instead whether the two equations contradict each other or say the same thing.
</div>

## Worked by hand

### Example 1: Two conditions from a story

A theatre sold 420 tickets for one evening and took 5,460. Adult tickets cost 16 and child tickets cost 9. How many of each were sold?

**Asked.** Two numbers: adult tickets a and child tickets c.

**Plan.** Two unknowns need two conditions. One is about the count of tickets, the other about money. The first is easy to solve for one unknown, so use substitution.

**Work.**

$$\begin{aligned} a + c &= 420 && \text{tickets} \\ 16a + 9c &= 5460 && \text{money} \end{aligned}$$

From the first, $$c = 420 - a$$. In the second:

$$\begin{aligned} 16a + 9(420 - a) &= 5460 \\ 16a + 3780 - 9a &= 5460 \\ 7a &= 1680 \\ a &= 240 \end{aligned}$$

Then $$c = 420 - 240 = 180$$.

**Close.** Both conditions: $$240 + 180 = 420$$, and $$16 \times 240 + 9 \times 180 = 3840 + 1620 = 5460$$. The answers are whole numbers and not negative, as numbers of tickets must be. 240 adult tickets and 180 child tickets were sold.

The line $$7a = 1680$$ can be read as a sentence. If all 420 tickets had been child tickets, the takings would have been 3,780. The missing 1,680 comes from adults, each of whom pays 7 more than a child.

### Example 2: A boat and a current

A boat needs 3 hours for 36 km against the current of a river, and 2 hours for the same 36 km on the way back. How fast is the boat in still water, and how fast is the current?

**Asked.** Two speeds in km/h: the boat's own speed b and the current's speed c.

**Plan.** Against the current the boat makes $$b - c$$ over the ground, and with it $$b + c$$. Each trip gives one of these speeds from distance over time.

<details class="check" markdown="1">
<summary>Your move: write the two equations. Then open.</summary>

Against the current: $$36 \div 3 = 12$$ km/h. With it: $$36 \div 2 = 18$$ km/h.

$$\begin{aligned} b - c &= 12 \\ b + c &= 18 \end{aligned}$$

</details>

<details class="check" markdown="1">
<summary>Your move: which method suits this system? Solve it. Then open.</summary>

The c terms are $$-c$$ and $$+c$$, so adding eliminates c at once:

$$2b = 30 \quad\text{so}\quad b = 15$$

Then $$15 + c = 18$$ gives $$c = 3$$.

</details>

**Close.** Against the current: $$15 - 3 = 12$$ km/h, and $$12 \times 3 = 36$$ km. With it: $$18 \times 2 = 36$$ km. The boat makes 15 km/h in still water, and the current runs at 3 km/h. Notice what adding did: the boat's speed is the average of the two ground speeds, and the current is half of their difference.

### Example 3: Two equations, but not two pieces of information

A stationery shop sells bundles. A bundle of 2 pens and 3 notebooks costs 13. A bundle of 4 pens and 6 notebooks costs 26. What does a pen cost?

Two unknowns, two equations: it looks like every other problem on this page.

$$\begin{aligned} 2p + 3n &= 13 \\ 4p + 6n &= 26 \end{aligned}$$

Here is the plan. Work it before you open the solution.

**Plan.** Before solving, apply the test from "Why it works": compute $$ad - bc$$. Then decide what the result means for the shop.

<details class="check" markdown="1">
<summary>Solution</summary>

$$ad - bc = 2 \times 6 - 3 \times 4 = 0$$

There is no single solution, so there is no point in hunting for one. Which of the other two endings is it? Twice the first equation is $$4p + 6n = 26$$, which *is* the second equation. Subtracting leaves $$0 = 0$$.

The second bundle is the first bundle twice, at twice the price. It tells you nothing that you did not know. There are two equations and only **one piece of information**, and one piece of information cannot fix two prices. A pen at 2 and a notebook at 3 fits. So does a pen at 5 and a notebook at 1, and a pen at 3.50 and a notebook at 2.

**The wrong turn** is to push on mechanically. Substituting $$p = \frac{13 - 3n}{2}$$ into the second equation gives $$26 - 6n + 6n = 26$$, that is $$26 = 26$$, and it is tempting to feel that something has been solved. Nothing has: every n satisfies that line.

**A small change, a different ending.** Suppose the large bundle costs 24, a discount for buying more. Then twice the first equation says 26 and the second says 24: $$0 = -2$$. Now no price list fits at all, which is the truth: with a discount there *is* no single price per pen.

**Close.** The price of a pen cannot be worked out from these two bundles. To find it you need a bundle with a different mix, for example 1 pen and 3 notebooks for 11. With the first bundle that gives $$p = 2$$ and $$n = 3$$. Check: $$4 + 9 = 13$$ and $$2 + 9 = 11$$.

</details>

## What people get wrong

- **Finding one unknown and stopping.** A solution of a system is a pair. *How to notice:* reread what was asked.
- **Checking in one equation only.** A wrong pair can satisfy one equation, because it may lie on that line. Only both together prove the answer.
- **Substituting back into the equation you started from.** If you solve the first equation for x and put the result into the *first* equation again, you always get a true line without unknowns, such as $$7 = 7$$ or $$0 = 0$$. It says nothing about the system. The result must go into the *other* equation. (Problem 11.)
- **Subtracting only part of an equation.** When you subtract one equation from another, every term changes sign, and the right side is subtracted too. *How to avoid:* multiply by −1 first and then add.
- **Multiplying only part of an equation.** "Times 4" applies to every term on both sides.
- **Reading $$0 = 0$$ as "x = 0".** It means that every point of the line is a solution.
- **Mixing percentages and amounts.** In a mixture, "10% of x litres" is $$0.10x$$, a quantity of the pure substance. The equation balances that quantity, not the percentages.

## Your turn

Check every answer in both equations.

### Warm-up

**1.** Solve by substitution: $$y = 2x - 1$$ and $$3x + 2y = 19$$.

<details class="check" markdown="1">
<summary>Solution</summary>

y is already isolated. Put $$2x - 1$$ in its place in the second equation:

$$\begin{aligned} &3x + 2(2x - 1) = 19 \\[4pt] &\text{so}\quad 7x - 2 = 19 \\[4pt] &\text{so}\quad x = 3 \end{aligned}$$

Then $$y = 2 \times 3 - 1 = 5$$.

**Check.** $$5 = 6 - 1$$, and $$9 + 10 = 19$$.

**Answer:** $$x = 3$$, $$y = 5$$

</details>

**2.** Solve by elimination: $$4x + 3y = 10$$ and $$2x - 3y = 14$$.

<details class="check" markdown="1">
<summary>Solution</summary>

The y terms are $$+3y$$ and $$-3y$$. Add the equations:

$$6x = 24 \quad\text{so}\quad x = 4$$

In the first: $$16 + 3y = 10$$, so $$y = -2$$.

**Check.** $$16 - 6 = 10$$, and $$8 + 6 = 14$$.

**Answer:** $$x = 4$$, $$y = -2$$

</details>

**3.** Solve: $$3x + 4y = 5$$ and $$5x + 6y = 7$$.

<details class="check" markdown="1">
<summary>Solution</summary>

Make the y terms match: the first times 3, the second times 2.

$$\begin{aligned} 9x + 12y &= 15 \\ 10x + 12y &= 14 \end{aligned}$$

Subtract the first from the second: $$x = -1$$. In the original first equation: $$-3 + 4y = 5$$, so $$y = 2$$.

**Check.** $$-3 + 8 = 5$$, and $$-5 + 12 = 7$$.

**Answer:** $$x = -1$$, $$y = 2$$

</details>

**4.** Without solving completely, say how many solutions each system has: (a) $$2x - y = 3$$ and $$4x - 2y = 6$$   (b) $$2x - y = 3$$ and $$4x - 2y = 10$$   (c) $$2x - y = 3$$ and $$x + 2y = 4$$

<details class="check" markdown="1">
<summary>Solution</summary>

Compute $$ad - bc$$ for each.

**(a)** $$2 \times (-2) - (-1) \times 4 = 0$$. Twice the first equation is exactly the second: the same line. Infinitely many solutions.

**(b)** Again 0. Twice the first gives $$4x - 2y = 6$$, but the second says 10: parallel lines. No solution.

**(c)** $$2 \times 2 - (-1) \times 1 = 5$$. Not zero: exactly one solution. (It is $$x = 2$$, $$y = 1$$.)

**Check.** For (c): $$4 - 1 = 3$$ and $$2 + 2 = 4$$.

**Answer:** (a) infinitely many, (b) none, (c) exactly one

</details>

**5.** Where do the lines $$y = 3x - 4$$ and $$y = -x + 8$$ cross?

<details class="check" markdown="1">
<summary>Solution</summary>

At the crossing point both give the same y, so set the right sides equal:

$$3x - 4 = -x + 8 \quad\text{so}\quad 4x = 12 \quad\text{so}\quad x = 3$$

Then $$y = 3 \times 3 - 4 = 5$$.

**Check.** The other line: $$-3 + 8 = 5$$.

**Answer:** at $$(3, 5)$$

</details>

### In the wild

**6.** A lab needs 600 mL of a 30% alcohol solution. On the shelf are a 10% solution and a 40% solution. (The percentages are by volume.) How much of each should be mixed?

<details class="check" markdown="1">
<summary>Solution</summary>

**Asked.** Two volumes in mL: x of the 10% solution and y of the 40% solution.

**Plan.** One condition for the total volume, one for the amount of alcohol. The alcohol in the final mixture is 30% of 600 mL, which is 180 mL.

**Work.**

$$\begin{aligned} x + y &= 600 \\ 0.10x + 0.40y &= 180 \end{aligned}$$

From the first, $$x = 600 - y$$:

$$\begin{aligned} &0.10(600 - y) + 0.40y = 180 \\[4pt] &\text{so}\quad 60 + 0.30y = 180 \\[4pt] &\text{so}\quad y = 400 \end{aligned}$$

and $$x = 200$$.

**Check.** Volume: $$200 + 400 = 600$$. Alcohol: $$20 + 160 = 180$$ mL, and $$180 \div 600 = 30\%$$. It makes sense too: 30% is twice as far from 10% as from 40%, so the mixture needs twice as much of the 40% solution.

**Answer:** 200 mL of the 10% solution and 400 mL of the 40% solution

</details>

**7.** Car hire A costs 45 per day plus 0.20 per kilometre. Car hire B costs 30 per day plus 0.35 per kilometre. For a hire of one day, when is A the cheaper one?

<details class="check" markdown="1">
<summary>Solution</summary>

**Work.** With k for the kilometres and C for the cost, each firm is a line:

$$C = 45 + 0.20k \qquad C = 30 + 0.35k$$

They cross where the costs are equal:

$$\begin{aligned} &45 + 0.20k = 30 + 0.35k \\[4pt] &\text{so}\quad 15 = 0.15k \\[4pt] &\text{so}\quad k = 100 \end{aligned}$$

At 100 km both cost 65. Which is cheaper beyond that? A has the smaller slope, so its cost grows more slowly: A is cheaper for more than 100 km.

**Check.** At 200 km: A costs 85, B costs 100. At 50 km: A costs 55, B costs 47.50. The order swaps at the crossing, as it should.

**Answer:** for more than 100 km in the day. Below that, B is cheaper

</details>

**8.** A book of problems written in China about 1,600 years ago, the *Sunzi Suanjing*, asks: pheasants (chickens will do) and rabbits are in one cage. There are 35 heads and 94 feet. How many of each?

<details class="check" markdown="1">
<summary>Solution</summary>

**Work.** With c chickens and r rabbits:

$$\begin{aligned} c + r &= 35 && \text{heads} \\ 2c + 4r &= 94 && \text{feet} \end{aligned}$$

Twice the first is $$2c + 2r = 70$$. Subtract it from the second: $$2r = 24$$, so $$r = 12$$ and $$c = 23$$.

**Check.** Heads: $$23 + 12 = 35$$. Feet: $$46 + 48 = 94$$.

The elimination can be told as a story. If all 35 animals were chickens there would be 70 feet. There are 24 more. Every rabbit brings 2 more feet than a chicken, so there are 12 rabbits. The old book has a different story. It halves the feet: 47. Now every bird counts once and every rabbit twice, while each animal has one head. So $$47 - 35 = 12$$ is the number of rabbits. That is an elimination too: half of the second equation, minus the first.

**Answer:** 23 chickens and 12 rabbits

</details>

**9.** For a certain product, buyers want $$q = 1200 - 40p$$ units when the price is p, and makers are willing to supply $$q = 60p - 300$$ units. (a) At which price do the two quantities agree, and how many units is that? (b) What happens at a price of 12?

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** Set the two expressions for q equal:

$$\begin{aligned} &1200 - 40p = 60p - 300 \\[4pt] &\text{so}\quad 1500 = 100p \\[4pt] &\text{so}\quad p = 15 \end{aligned}$$

Then $$q = 1200 - 600 = 600$$.

**(b)** At $$p = 12$$ buyers want $$1200 - 480 = 720$$ units, and makers supply $$720 - 300 = 420$$. There are 300 units too few: a shortage, which pushes the price up towards 15.

**Check.** Supply at $$p = 15$$: $$900 - 300 = 600$$. Both lines give 600.

**Answer:** (a) at a price of 15, with 600 units, (b) a shortage of 300 units

</details>

**10.** A phone records how long two charges took. From 20% to 80% with screen off: 40 minutes. The owner knows that the charger delivers a fixed number of percentage points per minute, and that using the phone drains a fixed number per minute. With the screen on, the same charge from 20% to 80% took 60 minutes. Find the charging rate and the drain rate.

<details class="check" markdown="1">
<summary>Solution</summary>

**Asked.** Two rates in percentage points per minute: the charger's rate g and the drain d.

**Plan.** Each run gains 60 points. With the screen off the net rate is g. With it on, the net rate is $$g - d$$.

**Work.**

$$\begin{aligned} 40g &= 60 \\ 60(g - d) &= 60 \end{aligned}$$

The first equation has only one unknown: $$g = 1.5$$. The second gives $$g - d = 1$$, so $$d = 0.5$$.

**Check.** Screen on: net $$1.5 - 0.5 = 1$$ point per minute, and 60 points take 60 minutes.

Not every system needs elimination. Look first: here one equation could be solved alone, and the other followed at once.

**Answer:** the charger adds 1.5 points per minute, and use drains 0.5 points per minute

</details>

### Stretch

**11.** Find the mistake.

"The system is $$x + 2y = 7$$ and $$3x - y = 7$$. From the first, $$x = 7 - 2y$$. Substituting: $$(7 - 2y) + 2y = 7$$, so $$7 = 7$$. This is always true, so the system has infinitely many solutions."

<details class="check" markdown="1">
<summary>Solution</summary>

The expression for x came from the first equation, and it was put back into the first equation. That always gives a true line without unknowns, for any system. It only says that the first equation agrees with itself. The second equation has not been used at all.

Put $$x = 7 - 2y$$ into the **second** equation:

$$3(7 - 2y) - y = 7 \quad\text{so}\quad 21 - 7y = 7 \quad\text{so}\quad y = 2$$

and $$x = 7 - 4 = 3$$.

**Check.** $$3 + 4 = 7$$ and $$9 - 2 = 7$$. The test in advance would have warned as well: $$ad - bc = 1 \times (-1) - 2 \times 3 = -7$$, which is not zero, so there is exactly one solution.

**Answer:** exactly one solution, $$x = 3$$ and $$y = 2$$

</details>

**12.** Two measurements lead to the system $$x + y = 10$$ and $$x + 1.01y = 10.1$$. (a) Solve it. (b) The second measurement is repeated and comes out as 10.2 in place of 10.1, a change of 1%. Solve again. (c) Explain with a picture in your head why so small a change does so much, and name the number that would have warned you.

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** Subtract the first equation from the second: $$0.01y = 0.1$$, so $$y = 10$$ and $$x = 0$$.

**(b)** Now $$0.01y = 0.2$$, so $$y = 20$$ and $$x = -10$$.

**(c)** The two lines have slopes −1 and $$-\frac{1}{1.01} \approx -0.99$$. They are almost parallel. Two almost parallel lines cross at a very flat angle, like the blades of nearly closed scissors, and moving one of them a hair's breadth sideways sends the crossing point a long way along the other.

The warning sign is $$ad - bc = 1 \times 1.01 - 1 \times 1 = 0.01$$: tiny compared with the coefficients, which are all about 1. The formulas for x and y divide by this number, and dividing by something tiny magnifies every error in the measurements, here a hundredfold.

**Check.** (a) $$0 + 10 = 10$$ and $$0 + 10.1 = 10.1$$. (b) $$-10 + 20 = 10$$ and $$-10 + 20.2 = 10.2$$.

Such a system is called *ill-conditioned*. Its solution is correct as mathematics and worthless as a measurement. In practice the cure is a second measurement of a different kind, one whose line crosses the first at a healthy angle.

**Answer:** (a) $$x = 0$$, $$y = 10$$, (b) $$x = -10$$, $$y = 20$$, (c) the lines are nearly parallel, and $$ad - bc = 0.01$$ shows it

</details>

**13.** Three numbers add up to 20. The second is twice the first. The third is 4 less than the sum of the other two. Find them.

<details class="check" markdown="1">
<summary>Solution</summary>

**Work.** Call them x, y and z.

$$\begin{aligned} x + y + z &= 20 \\ y &= 2x \\ z &= x + y - 4 \end{aligned}$$

Two of the equations are already solved for an unknown, so substitute. With $$y = 2x$$ the third becomes $$z = 3x - 4$$. Put both into the first:

$$\begin{aligned} &x + 2x + (3x - 4) = 20 \\[4pt] &\text{so}\quad 6x = 24 \\[4pt] &\text{so}\quad x = 4 \end{aligned}$$

Then $$y = 8$$ and $$z = 12 - 4 = 8$$.

**Check.** Sum: $$4 + 8 + 8 = 20$$. The second is twice the first: $$8 = 2 \times 4$$. The third: $$4 + 8 - 4 = 8$$.

**Answer:** 4, 8 and 8

</details>

**14.** Solve the system with three unknowns:

$$\begin{aligned} x + 2y + z &= 4 && \text{(1)} \\ 3x - y + 2z &= 15 && \text{(2)} \\ 2x + 3y - z &= -3 && \text{(3)} \end{aligned}$$

<details class="check" markdown="1">
<summary>Solution</summary>

**Plan.** Choose the unknown that is easiest to lose, and lose the same one twice. That is z, because it stands with +1 in (1) and with −1 in (3).

**Work.** Add (1) and (3). Then add (2) and twice (3):

$$\begin{aligned} 3x + 5y &= 1 && \text{(1) + (3)} \\ 7x + 5y &= 9 && \text{(2) + 2 × (3)} \end{aligned}$$

Both lines are free of z, and all three equations have taken part. Subtract the first line from the second: $$4x = 8$$, so $$x = 2$$. Then $$5y = 1 - 6$$ gives $$y = -1$$, and (1) gives $$z = 4 - 2 + 2 = 4$$.

**Check.** All three: $$2 - 2 + 4 = 4$$, then $$6 + 1 + 8 = 15$$, then $$4 - 3 - 4 = -3$$.

**Answer:** $$x = 2$$, $$y = -1$$, $$z = 4$$

</details>

## In a paper

In 1805 the French mathematician Adrien-Marie Legendre published a method for a problem that every experimenter has: the measurements do not lie exactly on a line, so which line fits them best? His answer, the **method of least squares**, is still the most used method of fitting in science and in machine learning. It takes the vertical distance from each point to the line, squares it, adds up the squares, and chooses the line for which this total is as small as possible. For a line $$y = a + bx$$ through n measured points it leads to two equations, known as the *normal equations*. In today's notation:

> $$\begin{aligned} n\,a + \Big(\sum x\Big)\,b &= \sum y \\ \Big(\sum x\Big)\,a + \Big(\sum x^2\Big)\,b &= \sum xy \end{aligned}$$
>
> after A.-M. Legendre, *Nouvelles méthodes pour la détermination des orbites des comètes*, 1805, appendix on the method of least squares

The sign $$\sum$$ is a capital Greek S and means "the sum of": $$\sum x$$ is the sum of all the x values, and $$\sum xy$$ is the sum of all the products x times y. (Stage 5 treats this notation properly.)

The first job when reading such a line is to ask: **which letters are the unknowns?** Here it is not x and y. Those are the measurements, and they are known. The unknowns are **a and b**, the intercept and the slope of the line you are looking for. Everything else is a number that you can work out from the data. So this is a system of two linear equations in two unknowns, in the form of this lesson.

Try it on three points: $$(1, 2)$$, $$(2, 3)$$ and $$(3, 5)$$.

| | sum |
| --- | --- |
| n | 3 |
| x values: 1, 2, 3 | 6 |
| y values: 2, 3, 5 | 10 |
| x² values: 1, 4, 9 | 14 |
| products xy: 2, 6, 15 | 23 |

The system is

$$\begin{aligned} 3a + 6b &= 10 \\ 6a + 14b &= 23 \end{aligned}$$

Twice the first is $$6a + 12b = 20$$. Subtracting it from the second leaves $$2b = 3$$, so $$b = 1.5$$, and then $$3a + 9 = 10$$ gives $$a = \frac{1}{3}$$. The best line is $$y = \frac{1}{3} + 1.5x$$. At x = 1, 2, 3 it gives about 1.83, 3.33 and 4.83, against the measured 2, 3 and 5: it passes through none of the points and close to all of them.

Why these two equations give the *best* line is not visible here. Lesson 12.13 shows it with nothing but a right angle. Their determinant warns in the usual way: $$3 \times 14 - 6 \times 6 = 6$$ is not zero. It would be zero if all the x values were the same, and then no line can be fitted, because all the points stand above one another.

## In code

Optional. The general solution from "Why it works", with exact fractions, and the three endings.

```python
from fractions import Fraction


def solve2(a, b, e, c, d, f):
    """Solve a*x + b*y = e and c*x + d*y = f. Returns (x, y), or "none", or "all"."""
    a, b, e, c, d, f = (Fraction(str(v)) for v in (a, b, e, c, d, f))
    det = a * d - b * c
    if det != 0:
        return (e * d - b * f) / det, (a * f - e * c) / det
    same_line = a * f == c * e and b * f == d * e
    return "all" if same_line else "none"


def main() -> None:
    print("blend:      ", solve2(1, 1, 50, 12, 20, 750))
    print("pens:       ", solve2(2, 3, 13, 4, 6, 26))
    print("discount:   ", solve2(2, 3, 13, 4, 6, 24))
    print("nearly flat:", solve2(1, 1, 10, 1, 1.01, 10.1), solve2(1, 1, 10, 1, 1.01, 10.2))

    points = [(1, 2), (2, 3), (3, 5)]
    n = len(points)
    sx = sum(x for x, _ in points)
    sy = sum(y for _, y in points)
    sxx = sum(x * x for x, _ in points)
    sxy = sum(x * y for x, y in points)
    a, b = solve2(n, sx, sy, sx, sxx, sxy)
    print("least squares: y =", a, "+", b, "x")


if __name__ == "__main__":
    main()
```

The blend comes out as `(Fraction(125, 4), Fraction(75, 4))`, which is 31.25 and 18.75. Add a fourth point, $$(4, 4)$$, to `points` and predict before you run it: will the slope of the best line go up or down?

<details class="check" markdown="1">
<summary>Answer</summary>

Down. The first three points climb from 2 to 5, and the new point at x = 4 lies well below where that trend would put it, so it pulls the right end of the line down. The program prints a slope of 4/5, where it was 3/2 before, and an intercept of 3/2.

</details>
