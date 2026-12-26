---
title: "Equations and Formulas"
description: "What it means to solve an equation, which moves keep it true and which destroy it, how to rearrange a formula for any of its letters, and how to turn a situation in words into an equation. Afterwards you can solve, check, and say what it means when an equation has no solution at all."
level: Beginner
time: 90 min
math: true
prereqs:
  - /math/algebra-refresher/expressions/
next:
  - /math/algebra-refresher/inequalities-and-absolute-value/
  - /math/algebra-refresher/lines/
---

## The problem

You make ceramic mugs. The workshop costs 2,400 a month, whether you make one mug or a thousand. Each mug costs 3.50 in clay and firing, and sells for 9.50. How many mugs must you sell in a month before you stop losing money?

The quick answer: each mug brings in 9.50, and $$2{,}400 \div 9.50$$ is about 253 mugs. Test it.

```text
253 mugs sold        income   253 × 9.50           =  2,403.50
                     costs    2,400 + 253 × 3.50   =  3,285.50
                     result                           −  882.00
```

A loss of 882. The quick answer forgot that every mug also costs something to make, so the costs moved while you were chasing them.

You could now try 300 mugs, then 350, and close in on the answer by trial and error. It works, slowly, and it never tells you whether there is one answer, several, or none. There is a better tool. Write down what must be **true** at the break-even point, with a letter for the number you do not know:

$$9.50\,n = 2{,}400 + 3.50\,n$$

**How do you get from a statement like this to the number that makes it true?**

## Building the idea

### Step 1: An equation is a question

An **equation** says that two expressions are equal. With a letter in it, it is neither true nor false until you choose a number for the letter.

| n | income $$9.50\,n$$ | costs $$2{,}400 + 3.50\,n$$ | equal? |
| --- | --- | --- | --- |
| 100 | 950 | 2,750 | no |
| 253 | 2,403.50 | 3,285.50 | no |
| 400 | 3,800 | 3,800 | yes |
| 500 | 4,750 | 4,150 | no |

A number that makes the equation true is a **solution**. To **solve** an equation is to find *all* of its solutions, and to be sure that there are no others. Here 400 is a solution. Whether it is the only one, the table cannot say.

Keep three words apart. An *expression*, like $$3x + 2$$, is a recipe: there is nothing to solve. An *equation*, like $$3x + 2 = 11$$, is a question: for which x? An *identity*, like $$2(x + 1) = 2x + 2$$, is an equation that is true for every x. It is a fact, and not a question.

### Step 2: A balance stays level if you treat both sides alike

Picture an equation as a balance. $$3x + 2 = 11$$ says: three boxes of unknown weight x and two unit weights on the left balance eleven unit weights on the right.

{% include figure.html name="equations-balance" caption="Whatever you do to one pan, do to the other, and the balance stays level. Two moves leave a single box alone on its pan." %}

Take two unit weights off **both** pans. The balance stays level: $$3x = 9$$. Now three boxes balance nine weights, so share both sides into three equal parts: $$x = 3$$.

That is the whole method. **Do the same thing to both sides**, and choose each move so that the unknown ends up alone. Written out:

$$\begin{aligned} 3x + 2 &= 11 && \\ 3x &= 9 && \text{subtract 2 from both sides} \\ x &= 3 && \text{divide both sides by 3} \end{aligned}$$

Each line is a new equation with the same solution as the line above. The last line is so simple that its solution can be read off.

### Step 3: Undo in reverse order

Which move first? Think about how the left side was built. Start with x. Multiply by 3. Add 2. To get back to x, undo those steps **last one first**: subtract 2, then divide by 3. In the morning you put on socks, then shoes. In the evening the shoes come off first.

Try this riddle: I think of a number, triple it and add 12, and get 45. What is my number?

{% include figure.html name="equations-undo" caption="An expression is a chain of operations on x. Solving walks the chain backwards, undoing each step with its opposite." %}

Walking backwards: 45 minus 12 is 33, and 33 divided by 3 is 11. The tempting wrong order divides first: 45 divided by 3 is 15, minus 12 is 3. Check both in the riddle. $$3 \times 11 + 12 = 45$$, which is right. $$3 \times 3 + 12 = 21$$, which is not.

### Step 4: The unknown on both sides

The mugs have n on both sides, so there is no single chain to walk back. First collect the unknown on one side, by the same rule as always: do the same to both sides.

$$\begin{aligned} 9.50\,n &= 2{,}400 + 3.50\,n && \\ 6\,n &= 2{,}400 && \text{subtract } 3.50\,n \text{ from both sides} \\ n &= 400 && \text{divide both sides by 6} \end{aligned}$$

Look at the middle line, because it means something. Each mug brings in 9.50 and costs 3.50, so each one leaves 6 to pay for the workshop. And $$2{,}400 \div 6 = 400$$. The algebra found the idea that the quick answer missed.

The solving also shows that 400 is the **only** solution. Every line has the same solutions as the line before, and the last line, $$n = 400$$, plainly has one.

### Step 5: Three ways it can end

Solve $$2(x + 1) = 2x + 5$$. Expand the left side: $$2x + 2 = 2x + 5$$. Subtract 2x from both sides:

$$2 = 5$$

The x has gone, and what is left is false. No mistake was made. The equation asked "for which x are these equal?", and the answer is: **for none**. Whatever x is, the left side is 2 more than 2x and the right side is 5 more.

Now solve $$2(x + 1) = 2x + 2$$. The same steps end in $$2 = 2$$: true, and no x in sight. This time **every** number is a solution. It was an identity all along.

An equation is **linear** when its letter occurs only on its own or multiplied by numbers: no $$x^2$$, no $$\frac{1}{x}$$, no $$\sqrt{x}$$. A linear equation ends in one of three ways:

| It ends in | Meaning | Example |
| --- | --- | --- |
| $$x = \text{a number}$$ | exactly one solution | $$3x + 2 = 11$$ |
| a false statement, like $$2 = 5$$ | no solution | $$2(x + 1) = 2x + 5$$ |
| a true statement, like $$2 = 2$$ | every number is a solution | $$2(x + 1) = 2x + 2$$ |

The second and third are not failures of the method. They are answers, and in a real problem they tell you something about the situation, as Example 3 will show.

### Step 6: A formula is an equation with several letters

The speed of a trip is the distance divided by the time:

$$v = \frac{d}{t}$$

This **formula** is ready to use if you know d and t and want v. But suppose you know the speed and the time and want the distance. Treat v and t as if they were known numbers, and solve for d with the usual moves. Multiply both sides by t:

$$d = v\,t$$

Now suppose you want the time. Start from $$d = vt$$ and divide both sides by v:

$$t = \frac{d}{v}$$

Three formulas, and only one to remember. This is called **rearranging** a formula, or solving it for a letter. The other letters come along for the ride. Nothing is new except that the "numbers" are letters too.

Another: Fahrenheit from Celsius is $$F = 1.8\,C + 32$$. To go the other way, undo in reverse order: subtract 32, then divide by 1.8.

$$C = \frac{F - 32}{1.8}$$

### Step 7: The one move that is never allowed

You may add or subtract anything on both sides. You may multiply or divide both sides by anything **except zero**.

Multiplying both sides by 0 turns every equation into $$0 = 0$$. It is true, and it has forgotten everything the equation knew. Dividing by 0 is not a number at all: "how many zeros fit into 5?" has no answer.

The trouble is that zero can hide inside a letter. Take $$x^2 = 3x$$. Dividing both sides by x gives $$x = 3$$, which is a solution. But $$x = 0$$ is also a solution of the original, since $$0 = 0$$, and the division threw it away. Dividing by x was dividing by zero in exactly the case that mattered.

**Before you divide by anything that contains a letter, ask: could this be zero?** If it could, treat that case separately.

## Why it works

A solution of $$A = B$$ is a number for which A and B are the same number. If two things are the same number, then adding c to each gives the same number again, and so does multiplying each by c. So every solution of the old equation is a solution of the new one.

That is half of what you need. The other half: the move must not let in *new* solutions. Adding c can be undone by subtracting c, so nothing is gained or lost. Multiplying by c can be undone by dividing by c, **provided c is not zero**. Moves that can be undone keep the set of solutions exactly as it was. That is why zero is the one forbidden multiplier: its move cannot be undone.

**Every linear equation at once.** Any equation of this kind can be brought to the form $$ax + b = cx + d$$. Subtract cx and b from both sides:

$$(a - c)\,x = d - b$$

- If $$a \neq c$$, divide by $$a - c$$: one solution, $$x = \dfrac{d - b}{a - c}$$.
- If $$a = c$$ and $$b \neq d$$, the equation reads $$0 = d - b$$, which is false: no solution.
- If $$a = c$$ and $$b = d$$, it reads $$0 = 0$$: every number is a solution.

These are the three endings of Step 5, and there are no others.

<div class="callout callout-tip" markdown="1">
**The check that catches almost everything.** Put your solution into the **original** equation, not into one of your own lines. If one of your lines is wrong, checking against a later line will happily confirm the wrong answer. For a problem in words, go one step further back and put the answer into the story.

One thing it cannot do. It tests the solutions that you found, and it is silent about one that you lost. In $$x^2 = 3x$$ the number 3 passes, and 0 is missing. Only the question of Step 7 finds that.
</div>

## Worked by hand

### Example 1: Brackets and the unknown on both sides

Solve $$5 - 2(3x - 4) = 4x - 7$$.

**Asked.** Every x that makes the two sides equal.

**Plan.** Expand the bracket, collect like terms on each side, then gather the x terms on one side and the numbers on the other.

**Work.**

$$\begin{aligned} 5 - 2(3x - 4) &= 4x - 7 && \\ 5 - 6x + 8 &= 4x - 7 && \text{expand: } -2 \times -4 = +8 \\ 13 - 6x &= 4x - 7 && \text{collect} \\ 13 &= 10x - 7 && \text{add } 6x \text{ to both sides} \\ 20 &= 10x && \text{add 7 to both sides} \\ x &= 2 && \text{divide both sides by 10} \end{aligned}$$

**Close.** Check in the original. Left: $$5 - 2(6 - 4) = 5 - 4 = 1$$. Right: $$8 - 7 = 1$$. Equal, so $$x = 2$$.

Adding 6x to both sides, instead of subtracting 4x, kept the coefficient of x positive. That is a free choice, and it removes a whole class of sign errors.

### Example 2: Rearranging before you calculate

Money lent at simple interest grows to $$A = P(1 + rt)$$, where P is the amount lent, r the yearly rate as a decimal, and t the time in years. How long does it take for 800 to grow to 1,000 at 5% a year?

**Asked.** The time t, in years.

<details class="check" markdown="1">
<summary>Your move: solve the formula for t, with letters only. Then open.</summary>

Undo in reverse order. The last thing done to build the right side was "times P", so divide both sides by P:

$$\frac{A}{P} = 1 + rt$$

Subtract 1, then divide by r:

$$t = \frac{\frac{A}{P} - 1}{r} = \frac{A - P}{P\,r}$$

The second form comes from writing $$\frac{A}{P} - 1$$ as $$\frac{A - P}{P}$$.

</details>

<details class="check" markdown="1">
<summary>Your move: put the numbers in, then open.</summary>

$$t = \frac{1{,}000 - 800}{800 \times 0.05} = \frac{200}{40} = 5$$

</details>

**Close.** Read the rearranged formula before you trust it. On top is the interest that must be earned, 200. Below is the interest earned per year, 5% of 800, which is 40. Interest needed, divided by interest per year: of course that is a number of years. Check in the original: $$800 \times (1 + 0.05 \times 5) = 800 \times 1.25 = 1{,}000$$. It takes 5 years.

Rearranging first and putting numbers in last has two advantages. The rearranged formula can be read and checked for sense. And it answers the next ten questions of the same kind without new algebra.

### Example 3: When the equation says "never"

A courier leaves the depot at 9:00 and rides at 15 km/h. A second courier leaves the same depot at 9:30 along the same road, at 20 km/h. (a) When and where does the second catch the first? (b) The fast bike is in the repair shop, and the second courier has to take one that also does 15 km/h. When does the second catch the first now?

No equation is given. Here is the plan. Work it before you open the solution.

**Plan.** Choose one clock for both riders. Write each rider's distance from the depot as an expression in that time. "Catches" means that the two distances are equal.

<details class="check" markdown="1">
<summary>Solution</summary>

**Asked.** A time of day, and a distance from the depot in km.

**Work.** Let t be the number of hours since 9:00. The first courier has ridden for t hours and is $$15t$$ km out. The second started half an hour later, so has ridden for $$t - 0.5$$ hours and is $$20(t - 0.5)$$ km out.

**(a)** They meet when the distances are equal:

$$\begin{aligned} 15t &= 20(t - 0.5) && \\ 15t &= 20t - 10 && \text{expand} \\ 10 &= 5t && \text{add 10, subtract } 15t \\ t &= 2 && \end{aligned}$$

Two hours after 9:00 is 11:00. The place: $$15 \times 2 = 30$$ km from the depot.

**Close (a).** Check with the second rider, who has been riding 1.5 hours: $$20 \times 1.5 = 30$$ km. The same point. Does it make sense? The first rider had a head start of 7.5 km, and the second gains 5 km every hour, so it takes 1.5 hours of riding to close the gap. Yes.

**(b)** Now both ride at 15 km/h:

$$\begin{aligned} 15t &= 15(t - 0.5) && \\ 15t &= 15t - 7.5 && \\ 0 &= -7.5 && \text{subtract } 15t \end{aligned}$$

False, for every t. There is no solution, and that *is* the answer: the second courier never catches the first. With equal speeds the gap of 7.5 km stays 7.5 km for ever. The algebra did not break. It reported, correctly, that what was asked for does not happen.

**The wrong turn** in this kind of problem is to give both riders the same t, as if they had started together. Then (a) reads $$15t = 20t$$, whose only solution is $$t = 0$$: "they meet at the depot at 9:00". Putting that into the story exposes it at once, because the second rider was not yet on the road at 9:00.

</details>

## What people get wrong

- **A move applied to one term only.** From $$\frac{x}{2} + 3 = 7$$ to $$x + 3 = 14$$: the left side was doubled only in its first term. Doubling a side doubles *everything* on it: $$x + 6 = 14$$. *How to notice:* the check. $$x = 11$$ gives 8.5, not 7.
- **"Take it to the other side and change the sign", used on a product.** From $$3x = 12$$ to $$x = 12 - 3$$. "Moving across" is a nickname for "do the opposite to both sides", and the opposite of multiplying is dividing.
- **Undoing in the wrong order.** From $$3x + 12 = 45$$ to $$x + 12 = 15$$. That divided one term by 3 and not the other. Either subtract 12 first, or divide *every* term by 3: $$x + 4 = 15$$.
- **Dividing by the unknown.** From $$x^2 = 3x$$ to $$x = 3$$, losing $$x = 0$$. *How to notice:* not by the check, since 3 passes it. Look for the moment at which you divided by a letter, and try zero for it.
- **Reading "0 = 0" as "x = 0", or "2 = 5" as a slip.** $$0 = 0$$ means every number works. $$2 = 5$$ means none does. $$x = 0$$ is a third thing: one solution, which happens to be zero.
- **Checking against your own second line.** The check belongs in the original equation, and for a word problem in the story.
- **Stopping at the number.** "t = 2" is not an answer to "when and where?". The last move is to answer the question that was asked, with units.

## Your turn

Check each solution in the original equation, or in the story.

### Warm-up

**1.** Solve $$7x - 5 = 3x + 19$$.

<details class="check" markdown="1">
<summary>Solution</summary>

Subtract 3x from both sides: $$4x - 5 = 19$$. Add 5: $$4x = 24$$. Divide by 4: $$x = 6$$.

**Check.** Left: $$42 - 5 = 37$$. Right: $$18 + 19 = 37$$.

**Answer:** $$x = 6$$

</details>

**2.** Solve $$3(2x - 1) - (x + 4) = 2(x + 4)$$.

<details class="check" markdown="1">
<summary>Solution</summary>

Expand all three brackets. The minus sign in front of the second reaches both of its terms.

$$6x - 3 - x - 4 = 2x + 8$$

Collect on the left: $$5x - 7 = 2x + 8$$. Subtract 2x and add 7: $$3x = 15$$, so $$x = 5$$.

**Check.** Left: $$3 \times 9 - 9 = 18$$. Right: $$2 \times 9 = 18$$.

**Answer:** $$x = 5$$

</details>

**3.** Solve $$\dfrac{x + 3}{4} - \dfrac{x - 1}{6} = 2$$.

<details class="check" markdown="1">
<summary>Solution</summary>

Clear the fractions first: multiply **every term** on both sides by 12, the smallest number that 4 and 6 both divide. Keep each numerator in a bracket.

$$3(x + 3) - 2(x - 1) = 24$$

Expand: $$3x + 9 - 2x + 2 = 24$$. Collect: $$x + 11 = 24$$, so $$x = 13$$.

**Check.** $$\frac{16}{4} - \frac{12}{6} = 4 - 2 = 2$$.

The two places to slip: forgetting to multiply the 2 on the right by 12, and writing $$-2x - 2$$ where $$-2 \times -1 = +2$$.

**Answer:** $$x = 13$$

</details>

**4.** How many solutions does each equation have? (a) $$4(x - 2) = 4x - 8$$   (b) $$4(x - 2) = 4x + 8$$   (c) $$4(x - 2) = 2x - 8$$

<details class="check" markdown="1">
<summary>Solution</summary>

Expand the left side each time: $$4x - 8$$.

**(a)** $$4x - 8 = 4x - 8$$. Subtracting 4x leaves $$-8 = -8$$, true. Every number is a solution.

**(b)** $$4x - 8 = 4x + 8$$. Subtracting 4x leaves $$-8 = 8$$, false. No solution.

**(c)** $$4x - 8 = 2x - 8$$. Subtract 2x and add 8: $$2x = 0$$, so $$x = 0$$. One solution, and it is zero.

**Check.** (c) with x = 0: $$4 \times (-2) = -8$$ and $$0 - 8 = -8$$. For (a), try any number, say 5: 12 and 12. For (b), any number gives sides that differ by 16.

**Answer:** (a) every number, (b) none, (c) exactly one, $$x = 0$$

</details>

**5.** Solve each formula for the letter named. (a) $$v = u + at$$, for t (the speed v after speeding up from u at the rate a for a time t).   (b) $$A = \tfrac{1}{2}(a + b)h$$, for b (the area of a four-sided figure with two parallel sides a and b, a distance h apart).   (c) $$E = \tfrac{1}{2}mv^2$$, for m (the energy of a mass m that moves at the speed v).

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** Subtract u, then divide by a: $$t = \dfrac{v - u}{a}$$.

**(b)** Multiply by 2 and divide by h: $$\dfrac{2A}{h} = a + b$$. Subtract a: $$b = \dfrac{2A}{h} - a$$.

**(c)** Multiply by 2 and divide by $$v^2$$: $$m = \dfrac{2E}{v^2}$$.

Each of the three divides by a letter, so ask the question of Step 7. (a) needs a ≠ 0: at a steady speed, no time can be read off the speed. (b) needs h ≠ 0. (c) needs v ≠ 0, because something that stands still has E = 0 whatever its mass is.

**Check.** Make up numbers and go round the circle. For (b): a = 3, b = 5, h = 4 give $$A = \frac{1}{2} \times 8 \times 4 = 16$$, and the rearranged formula gives $$b = \frac{32}{4} - 3 = 5$$.

**Answer:** (a) $$t = \frac{v - u}{a}$$, (b) $$b = \frac{2A}{h} - a$$, (c) $$m = \frac{2E}{v^2}$$

</details>

### In the wild

**6.** Fahrenheit and Celsius are linked by $$F = 1.8\,C + 32$$. (a) At what temperature do both thermometers show the same number? (b) At what Celsius temperature is the Fahrenheit number exactly double the Celsius number?

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** "The same number" means $$F = C$$. Put C in for F:

$$C = 1.8\,C + 32$$

Subtract 1.8C from both sides: $$-0.8\,C = 32$$, so $$C = -40$$.

**(b)** "Double" means $$F = 2C$$:

$$2C = 1.8\,C + 32$$

So $$0.2\,C = 32$$, and $$C = 160$$.

**Check.** (a) $$1.8 \times (-40) + 32 = -72 + 32 = -40$$. (b) $$1.8 \times 160 + 32 = 288 + 32 = 320$$, which is twice 160.

**Answer:** (a) at −40 degrees, (b) at 160 °C, which is 320 °F

</details>

**7.** One job offers a salary of 52,000 a year. Another pays 24 per hour, for 52 weeks a year. How many hours per week must you work in the second job to earn the same? If you would work 40 hours a week, which job pays more?

<details class="check" markdown="1">
<summary>Solution</summary>

**Asked.** Hours per week, call it h, for which the two yearly incomes are equal.

**Work.** The hourly job pays $$24 \times h \times 52 = 1{,}248\,h$$ a year.

$$1{,}248\,h = 52{,}000 \qquad h = \frac{52{,}000}{1{,}248} \approx 41.7$$

The answer is not a round number, and there is nothing wrong with that: it is 41 hours and 40 minutes. At 40 hours a week the hourly job pays $$1{,}248 \times 40 = 49{,}920$$, which is less than 52,000.

**Check.** $$1{,}248 \times 41.67 \approx 52{,}004$$. The small excess is the rounding.

**Answer:** about 41.7 hours a week. At 40 hours, the salary pays more, by 2,080 a year.

</details>

**8.** You scored 72, 85 and 78 on three tests. (a) What do you need on the fourth for an average of 80? (b) You then score 90 on the fourth. The final exam counts **double**. What do you need on the final for an overall average of 85?

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** The average of four scores is their sum divided by 4:

$$\frac{72 + 85 + 78 + x}{4} = 80$$

Multiply by 4: $$235 + x = 320$$, so $$x = 85$$.

**(b)** A score that counts double appears twice in the sum, and counts as two tests when dividing. Four ordinary tests and one double one make 6:

$$\frac{72 + 85 + 78 + 90 + 2x}{6} = 85$$

Multiply by 6: $$325 + 2x = 510$$, so $$2x = 185$$ and $$x = 92.5$$.

**Check.** (a) $$\frac{320}{4} = 80$$. (b) $$\frac{325 + 185}{6} = \frac{510}{6} = 85$$.

The usual slip in (b) is to divide by 5, the number of test papers. That counts the final once below and twice on top.

**Answer:** (a) 85, (b) 92.5

</details>

**9.** One pump fills a tank in 6 hours. A second pump fills it in 3 hours. How long do they need together?

<details class="check" markdown="1">
<summary>Solution</summary>

**Asked.** A time in hours. It must be less than 3, since the faster pump alone needs 3.

**Plan.** Times do not add. Rates do. Write how much of the tank each pump fills in one hour.

**Work.** The first fills $$\frac{1}{6}$$ of the tank per hour, the second $$\frac{1}{3}$$. Together, per hour:

$$\frac{1}{6} + \frac{1}{3} = \frac{1}{6} + \frac{2}{6} = \frac{1}{2}$$

Half a tank per hour. If the job takes t hours, then $$\frac{1}{2}\,t = 1$$, so $$t = 2$$.

**Check.** In 2 hours the first pump fills $$\frac{2}{6}$$ and the second $$\frac{2}{3}$$, which together is 1 tank. And 2 is less than 3, as it had to be. The tempting answers fail that test: adding the times gives 9 hours, and averaging them gives 4.5 hours, both *longer* than one pump alone.

**Answer:** 2 hours

</details>

**10.** A car that brakes steadily from speed v comes to rest after a distance $$d = \dfrac{v^2}{2a}$$, where a is the deceleration. A car at 25 m/s must be able to stop within 50 m. What deceleration does that take? Rearrange first.

<details class="check" markdown="1">
<summary>Solution</summary>

**Asked.** The deceleration a, in metres per second squared.

**Work.** Solve for a. Multiply both sides by $$2a$$, to get a out of the denominator: $$2a\,d = v^2$$. Divide by $$2d$$:

$$a = \frac{v^2}{2d} = \frac{25^2}{2 \times 50} = \frac{625}{100} = 6.25$$

**Check.** Put it back: $$\frac{625}{2 \times 6.25} = \frac{625}{12.5} = 50$$ m. Units: (m/s)² divided by m is m/s², as a deceleration must be. Size: gravity is about 9.8 m/s², and a hard stop on a dry road is somewhat below that. 6.25 is a hard but possible stop.

Multiplying by a was safe here, because a deceleration that stops a car is not zero.

**Answer:** 6.25 m/s²

</details>

### Stretch

**11.** Here is a "proof" that 2 = 1. Every line follows from the line before by a move from this page, except one. Which line, and what is wrong with it?

$$\begin{aligned} a &= b && \text{(1) suppose two numbers are equal} \\ a^2 &= ab && \text{(2) multiply both sides by } a \\ a^2 - b^2 &= ab - b^2 && \text{(3) subtract } b^2 \\ (a - b)(a + b) &= b(a - b) && \text{(4) factor both sides} \\ a + b &= b && \text{(5) divide both sides by } a - b \\ 2b &= b && \text{(6) because } a = b \\ 2 &= 1 && \text{(7) divide both sides by } b \end{aligned}$$

<details class="check" markdown="1">
<summary>Solution</summary>

Line (5). It divides both sides by $$a - b$$. But line (1) says $$a = b$$, so $$a - b$$ is zero. Line (4) is perfectly true: it says $$0 \times (a + b) = b \times 0$$, which is $$0 = 0$$. Dividing that by zero "proves" that the other factors are equal, which is how any two numbers can be "proved" equal.

Lines (2), (3), (4) and (6) are all correct. (Line (7) also divides by a letter. It is safe only if b is not zero, but the damage was done before.)

**How to notice** without spotting the division: put in numbers. Take a = b = 3. Line (4) reads $$0 \times 6 = 3 \times 0$$, true. Line (5) reads $$6 = 3$$, false. The first false line is the one to examine.

**Answer:** line (5), a division by zero in disguise

</details>

**12.** Solve $$y = \dfrac{x - 3}{x + 2}$$ for x. Which value of y can never occur?

<details class="check" markdown="1">
<summary>Solution</summary>

The letter we want appears twice, so the chain of Step 3 cannot simply be walked back. Use the method for "the unknown on both sides": get every x term together, then factor x out.

$$\begin{aligned} y(x + 2) &= x - 3 && \text{multiply both sides by } x + 2 \\ xy + 2y &= x - 3 && \text{expand} \\ xy - x &= -3 - 2y && \text{x terms left, the rest right} \\ x(y - 1) &= -(2y + 3) && \text{factor out } x \\ x &= \frac{2y + 3}{1 - y} && \text{divide by } y - 1 \text{, and tidy the signs} \end{aligned}$$

(Tidying: multiply the top and the bottom of $$\frac{-(2y + 3)}{y - 1}$$ by −1, and it is $$\frac{2y + 3}{1 - y}$$.) The last step divides by $$y - 1$$, so it is only allowed when $$y \neq 1$$. And $$y = 1$$ really is impossible: it would need $$x - 3 = x + 2$$, which is $$-3 = 2$$. No x gives $$y = 1$$.

**Check.** Take x = 1. The original gives $$y = \frac{-2}{3}$$. The result gives $$x = \dfrac{-\frac{4}{3} + 3}{1 + \frac{2}{3}} = \dfrac{5/3}{5/3} = 1$$. Round trip complete.

(The first move multiplied by $$x + 2$$, which is zero when $$x = -2$$. Multiplying by zero can let in a false solution, so look what happened there: for $$x = -2$$ the new line reads $$y \times 0 = -5$$, which is false. So −2 was not let in.)

**Answer:** $$x = \dfrac{2y + 3}{1 - y}$$, and y can never be 1

</details>

## In a paper

In 1905 Albert Einstein explained a puzzle about light knocking electrons out of metal. His explanation comes down to one linear equation. In today's letters:

> e V = h ν − W
>
> the photoelectric equation of Albert Einstein, *Über einen die Erzeugung und Verwandlung des Lichtes betreffenden heuristischen Gesichtspunkt*, Annalen der Physik, 1905, in modern notation

Read it as an energy budget for one electron. Light of frequency ν delivers energy in packets of size hν, where h is Planck's constant from the [lesson on powers](/math/algebra-refresher/powers-roots-scientific-notation/). The electron must pay a fixed fee W to leave the metal. What is left over, $$h\nu - W$$, is the energy it flies off with. That energy is measured by the voltage V that just manages to stop it, times the electron's charge e.

Now treat it as a formula and solve it for whatever you want to know. Physicists use a unit of energy, the electron-volt (eV), in which e is 1, and h is $$4.14 \times 10^{-15}$$ eV s.

**What voltage stops the electrons?** For sodium, W is about 2.28 eV. Violet light has $$\nu = 7.5 \times 10^{14}$$ per second, so $$h\nu = 4.14 \times 10^{-15} \times 7.5 \times 10^{14} \approx 3.10$$ eV, and $$V = 3.10 - 2.28 = 0.82$$ volts.

**Below which frequency does nothing come out?** The electrons barely escape when nothing is left over: $$h\nu - W = 0$$. Solve for ν:

$$\nu_0 = \frac{W}{h} = \frac{2.28}{4.14 \times 10^{-15}} \approx 5.5 \times 10^{14} \text{ per second}$$

That is green light. For red light, with a lower frequency, the equation gives a *negative* leftover energy, which no electron can have. Note the difference from Step 5: there the equation itself had no solution. Here it has one, and the world refuses it. You have to look out for both. Red light frees no electrons from sodium however bright the lamp is, and that was exactly the fact that the older theory of light could not explain. Eleven years later Robert Millikan measured V for several frequencies, solved the same equation for h, and confirmed Planck's value.

## In code

Optional. This function solves any equation of the form $$ax + b = cx + d$$ exactly, and reports which of the three endings it met.

```python
from fractions import Fraction as F


def solve_linear(a, b, c, d) -> str:
    """Solve a*x + b = c*x + d."""
    a, b, c, d = F(a), F(b), F(c), F(d)
    if a != c:
        return f"x = {(d - b) / (a - c)}"       # one solution
    return "every number" if b == d else "no solution"


def main() -> None:
    print("9.5n = 2400 + 3.5n:", solve_linear("9.5", 0, "3.5", 2400))
    print("3x + 2 = 11:", solve_linear(3, 2, 0, 11))
    print("2x + 2 = 2x + 5:", solve_linear(2, 2, 2, 5))
    print("2x + 2 = 2x + 2:", solve_linear(2, 2, 2, 2))
    print("15t = 20t - 10:", solve_linear(15, 0, 20, -10))


if __name__ == "__main__":
    main()
```

It prints `x = 400`, `x = 3`, `no solution`, `every number` and `x = 2`. The function is the paragraph "Every linear equation at once" from above, and nothing more. Bring problems 1, 2 and 4 into the form $$ax + b = cx + d$$ by hand and let it confirm your answers. The bringing-into-form is the part that takes skill.
