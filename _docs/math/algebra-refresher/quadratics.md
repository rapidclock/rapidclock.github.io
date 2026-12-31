---
title: "Quadratics"
description: "How to solve an equation in which the unknown appears squared: by taking roots, by factoring, by completing the square, and with the formula that completing the square produces. What the discriminant tells you before you solve, how the graph of a quadratic shows its solutions and its best value, and how to decide which of two solutions the situation allows."
level: Beginner
time: 110 min
math: true
prereqs:
  - /math/algebra-refresher/expressions/
  - /math/algebra-refresher/lines/
next:
  - /math/algebra-refresher/algebraic-fractions-and-roots/
---

## The problem

In the [lesson on lines](/math/algebra-refresher/lines/) a straight line failed to predict the stopping distance of a car. The table from the Highway Code is matched much better by a formula with a square in it. With v for the speed in miles per hour and d for the stopping distance in metres:

$$d = 0.3\,v + 0.015\,v^2$$

The first part is the distance covered while the driver reacts. The second is the braking itself, and it grows with the square of the speed. At 70 mph the formula gives $$21 + 73.5 = 94.5$$ metres, against 96 in the table.

Now turn the question round. An obstacle appears 60 metres ahead. **What is the highest speed from which the car can still stop in time?**

$$0.3\,v + 0.015\,v^2 = 60$$

Try the method for equations: undo the operations one by one until v stands alone. Subtract $$0.3v$$ and divide by 0.015, then take the square root:

$$v^2 = 4000 - 20v \quad\text{so}\quad v = \sqrt{4000 - 20v}$$

The v on the left is alone, and there is still a v on the right. Undoing cannot work here, because the unknown appears **twice**, once squared and once plain, and no single operation undoes both.

**How do you solve an equation in which the unknown appears squared and plain at the same time?**

## Building the idea

An equation that can be brought to the form $$ax^2 + bx + c = 0$$, with a not zero, is a **quadratic equation**. The name comes from *quadratus*, Latin for square.

### Step 1: A square alone can be undone, in two ways

Start with the easy case, in which the unknown appears only once.

$$x^2 = 9$$

Which numbers have the square 9? Both 3 and −3, since $$(-3)(-3) = 9$$. A positive number has **two** square roots, and an equation must report both:

$$\begin{aligned} &x = 3 \quad\text{or}\quad x = -3 \\[4pt] &\text{written together as}\quad x = \pm 3 \end{aligned}$$

The same works for anything that is squared as a whole:

$$\begin{aligned} &(x - 2)^2 = 9 \\[4pt] &\text{so}\quad x - 2 = \pm 3 \\[4pt] &\text{so}\quad x = 5 \ \text{or}\ x = -1 \end{aligned}$$

And two warnings from the start. $$x^2 = 7$$ has the solutions $$\pm\sqrt{7} \approx \pm 2.646$$, which are not whole numbers and are perfectly good solutions. $$x^2 = -4$$ has no solution among the numbers you know, because no number of the number line has a negative square. (Stage 7 of this track invents new numbers for exactly this case.)

### Step 2: A product that is zero

Here is a second easy case. If two numbers multiply to zero, at least one of them is zero. No other number has this property: a product can be 12 in many ways, but it can be 0 in only one.

$$\begin{aligned} &(x - 2)(x - 5) = 0 \\[4pt] &\text{so}\quad x - 2 = 0 \ \text{or}\ x - 5 = 0 \\[4pt] &\text{so}\quad x = 2 \ \text{or}\ x = 5 \end{aligned}$$

So a quadratic that can be [factored](/math/algebra-refresher/expressions/) is solved at once. To solve $$x^2 - 7x + 10 = 0$$, look for two numbers with product 10 and sum −7. They are −2 and −5:

$$x^2 - 7x + 10 = (x - 2)(x - 5) = 0$$

Factoring is the fastest method when it works. It works when the solutions are simple numbers, and the stopping distance will not be so kind.

### Step 3: Completing the square

The method that always works turns the hard case, "squared and plain", into the easy case of Step 1. It is very old: scribes in Babylonia used it more than 3,500 years ago. Around the year 820, in Baghdad, the scholar al-Khwarizmi explained it with a picture, on this example, in the book that gave algebra its name:

$$x^2 + 10x = 39$$

Read the left side as an area: a square of side x, and a rectangle of 10 by x. Cut the rectangle into two strips of 5 by x and lay them along two sides of the square.

{% include figure.html name="quadratics-complete-square" caption="The square and the two strips have the area 39. One corner is missing, a small square of 5 by 5. Filling it in completes a large square of side x + 5." %}

The shape is a large square with one corner missing. The missing corner is 5 by 5, so its area is 25. Add 25 to both sides:

$$\begin{aligned} x^2 + 10x + 25 &= 39 + 25 \\ (x + 5)^2 &= 64 && \text{now it is the easy case} \\ x + 5 &= \pm 8 \\ x &= 3 \ \text{or}\ x = -13 \end{aligned}$$

Check: $$3^2 + 10 \times 3 = 39$$, and $$(-13)^2 + 10 \times (-13) = 169 - 130 = 39$$. A side of length −13 cannot be drawn, and al-Khwarizmi gave only the 3. The picture showed which number to add. The algebra behind it, $$(x + 5)^2 = x^2 + 10x + 25$$, holds for every number, so it finds both.

The recipe, in words: **halve the number in front of x, square it, and add that to both sides.** The left side is then a perfect square, because $$(x + h)^2 = x^2 + 2hx + h^2$$ has exactly this shape.

This needs a plain $$x^2$$ at the front. If there is a number before it, divide both sides by that number first: $$2x^2 + 4x + 1 = 0$$ becomes $$x^2 + 2x = -\frac{1}{2}$$, and then half of 2, squared, is 1.

### Step 4: The formula

Completing the square is the same sequence of steps every time. So do it once with letters in place of the numbers, and keep the result. For

$$ax^2 + bx + c = 0$$

the result, derived in full [further down](#where-the-formula-comes-from), is the **quadratic formula**:

$$x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$$

Now the car. Bring the equation into the standard form, with zero on one side, and make the numbers friendlier by dividing everything by 0.015:

$$\begin{aligned} &0.015v^2 + 0.3v - 60 = 0 \\[4pt] &\text{becomes}\quad v^2 + 20v - 4000 = 0 \end{aligned}$$

So $$a = 1$$, $$b = 20$$, $$c = -4000$$:

$$
\begin{aligned}
v &= \frac{-20 \pm \sqrt{20^2 - 4 \times 1 \times (-4000)}}{2} \\[4pt]
&= \frac{-20 \pm \sqrt{16400}}{2} \approx \frac{-20 \pm 128.06}{2}
\end{aligned}
$$

That gives $$v \approx 54.0$$ or $$v \approx -74.0$$. A speed of −74 mph means nothing here, so only the first remains. Check it in the original: $$0.3 \times 54 + 0.015 \times 54^2 = 16.2 + 43.7 = 59.9$$ metres. At about 54 mph the car just stops in time, and at any lower speed it stops earlier.

### Step 5: What the number under the root tells you

The expression under the square root, $$b^2 - 4ac$$, is called the **discriminant**. It decides how many solutions there are, before you compute any of them.

| Discriminant | The root | Solutions |
| --- | --- | --- |
| positive | is a positive number, and ± gives two values | two |
| zero | is 0, and ± changes nothing | one |
| negative | does not exist on the number line | none |

For the car it was 16,400: two solutions, of which the situation allowed one.

### Step 6: The picture: a parabola

Plot $$y = x^2 - 2x - 3$$. The graph of a quadratic is a curve called a **parabola**.

{% include figure.html name="quadratics-parabola" caption="The solutions of x² − 2x − 3 = 0 are the places where the curve crosses the x-axis. The turning point lies exactly midway between them." %}

Everything from the algebra can be seen in it.

- The **solutions** of $$x^2 - 2x - 3 = 0$$ are where the curve meets the x-axis, at −1 and 3. They are also called the **roots** or **zeros**.
- The curve is a mirror image of itself. The mirror line, its **axis**, is at $$x = -\dfrac{b}{2a}$$, midway between the roots. Here that is $$x = 1$$.
- The turning point, the **vertex**, lies on the axis. Here it is $$(1, -4)$$: the least value that y ever takes is −4.
- If a is positive the parabola opens upwards and the vertex is the lowest point. If a is negative it opens downwards and the vertex is the highest point.

{% include figure.html name="quadratics-discriminant" caption="Two crossings, one touch, no contact: the three cases of the discriminant." %}

Move the sliders, and predict first. What does c do to the curve? What happens to the two roots as you raise c, and at which value do they merge?

{% include viz.html type="function-plot" family="quadratic" caption="The panel shows the discriminant. Watch it pass through zero at the moment when the curve lifts off the x-axis." %}

Completing the square gives one more way to write a quadratic, the **vertex form**:

$$y = a(x - h)^2 + k$$

Here $$(h, k)$$ is the vertex, readable at a glance. To get there, complete the square inside the expression. There is no other side to add to, so what you add you take away again at once:

$$\begin{aligned} x^2 - 2x - 3 &= (x^2 - 2x + 1) - 1 - 3 \\[4pt] &= (x - 1)^2 - 4 \end{aligned}$$

If there is a number in front of $$x^2$$, take it out of the first two terms first: $$2x^2 - 12x + 5 = 2(x^2 - 6x) + 5 = 2\big((x - 3)^2 - 9\big) + 5 = 2(x - 3)^2 - 13$$.

Back to the first example. The square $$(x - 1)^2$$ is never negative and is zero only at $$x = 1$$, so y is never below −4. That is how you find the best value of a quadratic, the largest or the smallest, without any graph.

{% include viz.html type="function-plot" family="vertex" caption="h slides the parabola sideways and k lifts it. a decides how narrow it is and which way it opens. The dashed curve is y = x²." %}

## Where the formula comes from

Complete the square for $$ax^2 + bx + c = 0$$, with a not zero. Each line is one of the steps from al-Khwarizmi's example.

$$
\begin{aligned}
ax^2 + bx + c &= 0 \\[4pt]
x^2 + \frac{b}{a}x &= -\frac{c}{a} && \text{divide by } a \text{, move } c \\[4pt]
x^2 + \frac{b}{a}x + \frac{b^2}{4a^2} &= \frac{b^2}{4a^2} - \frac{c}{a} && \text{add } \left(\tfrac{b}{2a}\right)^2 \\[4pt]
\left(x + \frac{b}{2a}\right)^2 &= \frac{b^2 - 4ac}{4a^2} && \text{a square, one fraction} \\[4pt]
x + \frac{b}{2a} &= \pm\frac{\sqrt{b^2 - 4ac}}{2a} && \text{the easy case} \\[4pt]
x &= \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}
\end{aligned}
$$

In the third line, what is added is the square of half of $$\frac{b}{a}$$. In the fourth, the left side has become a perfect square and the right side a single fraction. In the fifth, the root of $$4a^2$$ is 2a or −2a, depending on the sign of a. The ± in front covers both.

Three things can be read off this derivation.

**The discriminant.** In the fourth line, the left side is a square and so is never negative. The right side has the positive number $$4a^2$$ below, so its sign is the sign of $$b^2 - 4ac$$. If that is negative, a square would have to be negative: no solution.

**The axis and the vertex.** The two solutions are $$-\frac{b}{2a}$$ plus and minus the same amount, so the middle between them is $$x = -\frac{b}{2a}$$. The vertex form shows that the whole curve is a mirror image, even where there are no solutions. In $$y = a(x - h)^2 + k$$ with $$h = -\frac{b}{2a}$$, a step of 3 to the right of h and a step of 3 to the left both make the square 9, so they give the same y.

**Sum and product of the solutions.** Add the two solutions and the roots cancel: $$x_1 + x_2 = -\dfrac{b}{a}$$. Multiply them, using $$(p + q)(p - q) = p^2 - q^2$$:

$$x_1 x_2 = \frac{b^2 - (b^2 - 4ac)}{4a^2} = \frac{c}{a}$$

These two facts make a quick check for any pair of solutions, and several problems below use it.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** If you forget the formula, complete the square with the numbers of your equation. It takes four lines. The formula is nothing more than those four lines done once for everybody.
</div>

## Worked by hand

### Example 1: The formula, and a check that needs no substitution

Solve $$2x^2 - 7x + 3 = 0$$.

**Asked.** All x that make the left side zero.

**Plan.** It is in standard form. Read off a, b and c, compute the discriminant first, then the formula.

**Work.** $$a = 2$$, $$b = -7$$, $$c = 3$$.

$$b^2 - 4ac = (-7)^2 - 4 \times 2 \times 3 = 49 - 24 = 25$$

Positive, so two solutions. And 25 is a perfect square, so they will be simple.

$$x = \frac{-(-7) \pm \sqrt{25}}{2 \times 2} = \frac{7 \pm 5}{4} \quad\text{so}\quad x = 3 \ \text{or}\ x = \tfrac{1}{2}$$

**Close.** The sum of the solutions should be $$-\frac{b}{a} = \frac{7}{2}$$, and $$3 + \frac{1}{2} = \frac{7}{2}$$. Their product should be $$\frac{c}{a} = \frac{3}{2}$$, and $$3 \times \frac{1}{2} = \frac{3}{2}$$. Both agree. The solutions are 3 and $$\frac{1}{2}$$.

The two places where slips happen are both in the line with the formula: $$-b$$ is *plus* 7 here because b is −7, and the *whole* top is divided by $$2a$$.

### Example 2: A ball in the air

A ball is thrown straight up from a height of 2 m at 15 m/s. Its height after t seconds is

$$h = 2 + 15t - 5t^2$$

in metres. (a) When does it land? (b) How high does it get, and when?

**Asked.** For (a), the time t at which h is 0. For (b), the vertex.

**Plan.** (a) is a quadratic equation. (b) needs no equation at all: the highest point is on the axis, at $$t = -\frac{b}{2a}$$.

<details class="check" markdown="1">
<summary>Your move: bring (a) into standard form with a positive first coefficient, and read off a, b, c. Then open.</summary>

$$2 + 15t - 5t^2 = 0$$. Multiply by −1 and order the terms:

$$5t^2 - 15t - 2 = 0 \qquad a = 5,\ b = -15,\ c = -2$$

</details>

<details class="check" markdown="1">
<summary>Your move: solve it, and decide what to do with the two solutions. Then open.</summary>

$$\begin{aligned} &b^2 - 4ac = 225 + 40 = 265 \\[4pt] &t = \frac{15 \pm \sqrt{265}}{10} \approx \frac{15 \pm 16.28}{10} \end{aligned}$$

So $$t \approx 3.13$$ or $$t \approx -0.13$$. The second lies before the throw. The formula describes a ball that was already flying then, which this one was not. Only $$t \approx 3.13$$ s belongs to the story.

</details>

<details class="check" markdown="1">
<summary>Your move: find (b). Then open.</summary>

In the original form, $$h = -5t^2 + 15t + 2$$, the axis is at

$$t = -\frac{15}{2 \times (-5)} = 1.5$$

and the height there is $$2 + 15 \times 1.5 - 5 \times 1.5^2 = 2 + 22.5 - 11.25 = 13.25$$ m.

</details>

**Close.** Does it hang together? The ball rises for 1.5 s and then falls for about 1.63 s. The fall takes a little longer than the rise because it ends 2 m lower than the throw began. That fits. The ball reaches 13.25 m after 1.5 s and lands after about 3.13 s.

### Example 3: When the answer is "it cannot be done"

A farmer has 100 m of fence for a rectangular paddock. (a) Which side lengths give an area of 600 m²? (b) And an area of 700 m²?

Here is the plan. Work both parts before you open the solution.

**Plan.** Nothing here is in the form $$ax^2 + bx + c = 0$$ yet. The perimeter is 100, so the two different sides add up to 50. Call one side x. The other is $$50 - x$$, and the area is $$x(50 - x)$$. Set that equal to the area wanted and see what the discriminant says.

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** $$x(50 - x) = 600$$. Expand and bring everything to one side:

$$50x - x^2 = 600 \quad\text{so}\quad x^2 - 50x + 600 = 0$$

Two numbers with product 600 and sum −50: −20 and −30.

$$(x - 20)(x - 30) = 0 \quad\text{so}\quad x = 20 \ \text{or}\ x = 30$$

Two solutions, and this time both are sensible. But look at what they mean: if one side is 20, the other is $$50 - 20 = 30$$. If one side is 30, the other is 20. The two solutions describe **the same paddock**, named from its two sides. Check: $$20 \times 30 = 600$$ and $$2 \times (20 + 30) = 100$$.

**(b)** $$x(50 - x) = 700$$ becomes $$x^2 - 50x + 700 = 0$$.

$$b^2 - 4ac = 2500 - 2800 = -300$$

Negative. There is no solution, and that *is* the answer: no rectangle with 100 m of fence encloses 700 m².

**The wrong turn** would be to suspect an error in the calculation and try again. A negative discriminant is not a failure of the method. It is the method reporting that what you asked for does not exist.

So what is the most that the fence can enclose? Write the area in vertex form:

$$\begin{aligned} x(50 - x) &= -x^2 + 50x \\[4pt] &= -(x^2 - 50x + 625) + 625 \\[4pt] &= 625 - (x - 25)^2 \end{aligned}$$

The square $$(x - 25)^2$$ is never negative, so the area is never more than 625 m², and it is exactly 625 when $$x = 25$$: a square paddock of 25 by 25.

{% include figure.html name="quadratics-fence" caption="The area for every possible side length. The height 600 is reached twice, the height 625 once, and the height 700 never." %}

**Close.** (a) 20 m by 30 m. (b) Impossible: the largest possible area is 625 m², with a square of side 25 m.

</details>

## What people get wrong

- **Forgetting the second root.** $$x^2 = 9$$ has the solutions 3 **and** −3. *How to notice:* a quadratic with a positive discriminant always has two.
- **Dividing by x.** From $$x^2 = 5x$$, dividing by x gives $$x = 5$$ and silently loses $$x = 0$$. Dividing by an expression that could be zero is the forbidden move from the [lesson on equations](/math/algebra-refresher/equations-and-formulas/). Bring everything to one side and factor: $$x(x - 5) = 0$$.
- **Using the zero-product rule without a zero.** From $$(x - 1)(x + 2) = 4$$ it does *not* follow that $$x - 1 = 4$$ or $$x + 2 = 4$$. A product can be 4 in endlessly many ways. (Problem 11.)
- **"$$(x + 3)^2 = x^2 + 9$$."** The middle term is missing: $$x^2 + 6x + 9$$. *How to notice:* try $$x = 1$$: 16 against 10.
- **Reading a, b, c before the equation is in standard form.** In $$x^2 = 3x + 4$$, c is not 4. First write $$x^2 - 3x - 4 = 0$$.
- **Sign slips in the formula.** If b is negative, $$-b$$ is positive. If c is negative, $$-4ac$$ is added. *How to notice:* check with the sum and the product of the solutions.
- **Dividing only the root by 2a.** The whole numerator, $$-b \pm \sqrt{\dots}$$, stands over $$2a$$.
- **Keeping a solution that the story forbids, or throwing one away out of habit.** A negative time or length usually has to go. But sometimes both solutions are real answers, as with the paddock. Decide each time.

## Your turn

After solving, check with the sum $$-\frac{b}{a}$$ and the product $$\frac{c}{a}$$, or by substituting.

### Warm-up

**1.** Solve: (a) $$x^2 = 49$$   (b) $$(x - 3)^2 = 16$$   (c) $$x^2 + 5 = 1$$

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** $$x = \pm 7$$.

**(b)** $$x - 3 = \pm 4$$, so $$x = 7$$ or $$x = -1$$.

**(c)** $$x^2 = -4$$. No number on the number line has a negative square: no solution.

**Check.** (b) $$(7 - 3)^2 = 16$$ and $$(-1 - 3)^2 = 16$$.

**Answer:** (a) 7 and −7, (b) 7 and −1, (c) no solution

</details>

**2.** Solve by factoring: (a) $$x^2 - 7x + 10 = 0$$   (b) $$x^2 + 4x - 21 = 0$$   (c) $$3x^2 = 12x$$

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** Product 10, sum −7: −2 and −5. $$(x - 2)(x - 5) = 0$$, so $$x = 2$$ or $$x = 5$$.

**(b)** Product −21, sum 4: 7 and −3. $$(x + 7)(x - 3) = 0$$, so $$x = -7$$ or $$x = 3$$.

**(c)** Do not divide by x. Bring everything to one side: $$3x^2 - 12x = 0$$, so $$3x(x - 4) = 0$$, so $$x = 0$$ or $$x = 4$$.

**Check.** (b) sum $$-7 + 3 = -4 = -\frac{b}{a}$$, product $$-21 = \frac{c}{a}$$. (c) $$3 \times 16 = 48 = 12 \times 4$$, and $$0 = 0$$.

**Answer:** (a) 2 and 5, (b) −7 and 3, (c) 0 and 4

</details>

**3.** Solve by completing the square: (a) $$x^2 + 8x - 9 = 0$$   (b) $$x^2 - 6x + 2 = 0$$

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** Move the constant: $$x^2 + 8x = 9$$. Half of 8 is 4, and its square is 16:

$$\begin{aligned} &x^2 + 8x + 16 = 25 \\[4pt] &\text{so}\quad (x + 4)^2 = 25 \\[4pt] &\text{so}\quad x + 4 = \pm 5 \end{aligned}$$

$$x = 1$$ or $$x = -9$$.

**(b)** $$x^2 - 6x = -2$$. Half of −6 is −3, and its square is 9:

$$\begin{aligned} &x^2 - 6x + 9 = 7 \\[4pt] &\text{so}\quad (x - 3)^2 = 7 \\[4pt] &\text{so}\quad x = 3 \pm \sqrt{7} \end{aligned}$$

As decimals, about 5.646 and 0.354.

**Check.** (a) sum $$1 - 9 = -8$$, product $$-9$$. (b) sum $$(3 + \sqrt{7}) + (3 - \sqrt{7}) = 6$$, product $$9 - 7 = 2$$.

**Answer:** (a) 1 and −9, (b) $$3 + \sqrt{7}$$ and $$3 - \sqrt{7}$$

</details>

**4.** Solve with the formula: (a) $$3x^2 - 5x - 2 = 0$$   (b) $$2x^2 + 4x + 1 = 0$$

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** $$a = 3$$, $$b = -5$$, $$c = -2$$. Discriminant: $$25 + 24 = 49$$.

$$x = \frac{5 \pm 7}{6} \quad\text{so}\quad x = 2 \ \text{or}\ x = -\tfrac{1}{3}$$

**(b)** $$a = 2$$, $$b = 4$$, $$c = 1$$. Discriminant: $$16 - 8 = 8$$.

$$x = \frac{-4 \pm \sqrt{8}}{4} = \frac{-4 \pm 2\sqrt{2}}{4} = -1 \pm \frac{\sqrt{2}}{2}$$

As decimals, about −0.293 and −1.707.

**Check.** (a) sum $$2 - \frac{1}{3} = \frac{5}{3}$$, product $$-\frac{2}{3}$$. (b) sum $$-2 = -\frac{4}{2}$$, product $$1 - \frac{2}{4} = \frac{1}{2}$$.

**Answer:** (a) 2 and $$-\frac{1}{3}$$, (b) $$-1 + \frac{\sqrt{2}}{2}$$ and $$-1 - \frac{\sqrt{2}}{2}$$

</details>

**5.** Without solving, say how many solutions each equation has: (a) $$x^2 - 6x + 9 = 0$$   (b) $$2x^2 + 3x + 5 = 0$$   (c) $$x^2 - x - 1 = 0$$

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** $$36 - 36 = 0$$: one solution. (The left side is $$(x - 3)^2$$, and the solution is 3.)

**(b)** $$9 - 40 = -31$$: none.

**(c)** $$1 + 4 = 5$$: two.

**Check.** For (b), the vertex form shows it too: the parabola opens upwards and its lowest point is above the axis.

**Answer:** (a) one, (b) none, (c) two

</details>

### In the wild

**6.** A photo of 20 cm by 30 cm is to get a frame of the same width w all round. The frame should have the same area as the photo. How wide must it be? (In the [lesson on expressions](/math/algebra-refresher/expressions/) the area of such a frame came out as $$100w + 4w^2$$.)

<details class="check" markdown="1">
<summary>Solution</summary>

**Asked.** The width w in cm for which the frame's area equals the photo's area, $$20 \times 30 = 600$$ cm².

**Work.**

$$4w^2 + 100w = 600 \quad\text{so}\quad w^2 + 25w - 150 = 0$$

Product −150, sum 25: 30 and −5. $$(w + 30)(w - 5) = 0$$, so $$w = 5$$ or $$w = -30$$.

A width cannot be negative: $$w = 5$$.

**Check.** With the frame the whole is 30 by 40, which is 1,200 cm². Minus the photo, 600: the frame has 600 cm², the same as the photo.

**Answer:** 5 cm

</details>

**7.** A cinema sells 300 tickets a night at a price of 10. Experience says that every increase of 0.50 loses 10 customers. Which price brings in the most money, and how much?

<details class="check" markdown="1">
<summary>Solution</summary>

**Asked.** The price with the greatest takings. That is the vertex of a quadratic, so no equation needs solving.

**Work.** Let n be the number of increases of 0.50. The price is $$10 + 0.5n$$, and the number of tickets is $$300 - 10n$$.

$$\begin{aligned} \text{takings} &= (10 + 0.5n)(300 - 10n) \\[4pt] &= 3000 + 50n - 5n^2 \end{aligned}$$

In the order $$-5n^2 + 50n + 3000$$: $$a = -5$$, $$b = 50$$. The parabola opens downwards, and its highest point is at

$$n = -\frac{50}{2 \times (-5)} = 5$$

The price is $$10 + 2.50 = 12.50$$, with $$300 - 50 = 250$$ tickets and takings of $$12.50 \times 250 = 3{,}125$$.

**Check.** One step to either side should be worse. $$n = 4$$: $$12 \times 260 = 3{,}120$$. $$n = 6$$: $$13 \times 240 = 3{,}120$$. Both are lower, and equal to each other, as the mirror symmetry demands.

**Answer:** a price of 12.50, with takings of 3,125

</details>

**8.** A ladder 5 m long leans against a wall. Its top is 1 m higher above the ground than its foot is away from the wall. How high does it reach?

<details class="check" markdown="1">
<summary>Solution</summary>

**Asked.** The height of the top. Ladder, wall and ground form a right-angled triangle, with the ladder as the long side.

**Work.** Let x be the distance of the foot from the wall. The top is at $$x + 1$$. By the theorem of Pythagoras:

$$\begin{aligned} x^2 + (x + 1)^2 &= 25 \\ 2x^2 + 2x + 1 &= 25 \\ x^2 + x - 12 &= 0 \\ (x + 4)(x - 3) &= 0 \end{aligned}$$

$$x = 3$$, since a distance of −4 is not possible. The top is at $$3 + 1 = 4$$ m.

**Check.** $$3^2 + 4^2 = 9 + 16 = 25 = 5^2$$.

**Answer:** 4 m up the wall, with its foot 3 m away

</details>

**9.** A sum of 1,000 grows to 1,102.50 in two years at a fixed yearly interest rate, with the interest added once a year. What is the rate?

<details class="check" markdown="1">
<summary>Solution</summary>

**Work.** Each year multiplies the sum by $$1 + r$$. Two years:

$$1000(1 + r)^2 = 1102.50 \quad\text{so}\quad (1 + r)^2 = 1.1025$$

This is the easy case, a square alone:

$$1 + r = \pm 1.05 \quad\text{so}\quad r = 0.05 \ \text{or}\ r = -2.05$$

A rate of −205% would turn the money negative in the first year. The rate is 5%.

**Check.** $$1000 \times 1.05 = 1050$$, and $$1050 \times 1.05 = 1102.50$$.

There was no need to expand the square and reach for the formula. Always look first whether the unknown appears only once.

**Answer:** 5% a year

</details>

**10.** The product of two consecutive odd numbers is 323. Find them.

<details class="check" markdown="1">
<summary>Solution</summary>

**Work.** Call the smaller one n. The next odd number is $$n + 2$$.

$$n(n + 2) = 323 \quad\text{so}\quad n^2 + 2n = 323$$

Complete the square: add 1.

$$\begin{aligned} &(n + 1)^2 = 324 \\[4pt] &\text{so}\quad n + 1 = \pm 18 \\[4pt] &\text{so}\quad n = 17 \ \text{or}\ n = -19 \end{aligned}$$

Both are odd numbers, and nothing in the question rules out negative ones. $$n = 17$$ gives 17 and 19. $$n = -19$$ gives −19 and −17.

**Check.** $$17 \times 19 = 323$$ and $$(-19) \times (-17) = 323$$.

**Answer:** 17 and 19, or −19 and −17

</details>

### Stretch

**11.** Find the mistake. Then explain why checking the answers would have caught only half of it.

"Solve $$(x - 1)(x + 2) = 4$$. Either $$x - 1 = 4$$ or $$x + 2 = 4$$. So $$x = 5$$ or $$x = 2$$."

<details class="check" markdown="1">
<summary>Solution</summary>

The zero-product rule needs a zero. A product equal to 4 says nothing about either factor alone. Expand and bring everything to one side:

$$\begin{aligned} &x^2 + x - 2 = 4 \\[4pt] &\text{so}\quad x^2 + x - 6 = 0 \\[4pt] &\text{so}\quad (x + 3)(x - 2) = 0 \end{aligned}$$

The solutions are $$x = 2$$ and $$x = -3$$.

**The check.** $$x = 5$$: $$4 \times 7 = 28$$, not 4. Caught. $$x = 2$$: $$1 \times 4 = 4$$. It passes, by luck, because 1 and 4 happen to multiply to 4. And nothing in a check of the two candidates points to the missing solution, −3.

A check can show that a candidate is wrong. It cannot show that the list of candidates is complete. For that the method itself must be sound. Here a count would have helped: this quadratic has discriminant $$1 + 24 = 25$$, so there must be two solutions, and after throwing out 5 only one was left.

**Answer:** the solutions are 2 and −3

</details>

**12.** For which values of k does $$x^2 + kx + 9 = 0$$ have (a) exactly one solution, (b) no solution, (c) two solutions?

<details class="check" markdown="1">
<summary>Solution</summary>

The discriminant is $$k^2 - 4 \times 1 \times 9 = k^2 - 36$$.

**(a)** One solution when it is zero: $$k^2 = 36$$, so $$k = 6$$ or $$k = -6$$.

**(b)** None when $$k^2 < 36$$. In the language of the [lesson on inequalities](/math/algebra-refresher/inequalities-and-absolute-value/), k is less than 6 away from zero: $$-6 < k < 6$$.

**(c)** Two when $$k^2 > 36$$: $$k < -6$$ or $$k > 6$$.

**Check.** $$k = 6$$: $$x^2 + 6x + 9 = (x + 3)^2$$, one solution. $$k = 0$$: $$x^2 = -9$$, none. $$k = 10$$: $$(x + 1)(x + 9) = 0$$, two.

**Answer:** (a) $$k = \pm 6$$, (b) $$-6 < k < 6$$, (c) $$k < -6$$ or $$k > 6$$

</details>

**13.** A rectangle has the short side 1 and the long side x. When a square of side 1 is cut off one end, the piece that remains has the same shape as the original: its long side over its short side is the same ratio. Find x.

<details class="check" markdown="1">
<summary>Solution</summary>

**Asked.** The long side x, with $$x > 1$$.

**Plan.** After the cut, the remaining piece measures 1 by $$x - 1$$. If x were 2 or more, that piece would have the long side $$x - 1$$ and the short side 1, with the ratio $$x - 1$$, and that is never equal to x. So x is less than 2, the long side is 1 and the short side is $$x - 1$$. "The same shape" means the same ratio of long to short.

**Work.**

$$\begin{aligned} &\frac{x}{1} = \frac{1}{x - 1} \\[4pt] &\text{so}\quad x(x - 1) = 1 \\[4pt] &\text{so}\quad x^2 - x - 1 = 0 \end{aligned}$$

$$x = \frac{1 \pm \sqrt{1 + 4}}{2} = \frac{1 \pm \sqrt{5}}{2}$$

About 1.618 or −0.618. A length is positive: $$x = \dfrac{1 + \sqrt{5}}{2} \approx 1.618$$.

**Check.** The remaining piece is 1 by 0.618, and $$1 \div 0.618 \approx 1.618$$. The same ratio. And 1.618 is between 1 and 2, as the plan assumed.

This number is the *golden ratio*. Its defining equation says $$x^2 = x + 1$$: squaring it is the same as adding 1.

**Answer:** $$x = \dfrac{1 + \sqrt{5}}{2} \approx 1.618$$

</details>

## In a paper

In 1908 biologists were arguing about a claim: if a trait is *dominant*, must it spread through a population until three quarters of all people have it? The mathematician G. H. Hardy settled the matter in a letter of one and a half pages. Every person carries two copies of a gene, each of them either A or a, so there are three kinds of people: AA, Aa and aa. Hardy begins:

> Suppose that Aa is a pair of Mendelian characters, A being dominant, and that in any given generation the numbers of pure dominants (AA), heterozygotes (Aa), and pure recessives (aa) are as p : 2q : r.
>
> G. H. Hardy, *Mendelian Proportions in a Mixed Population*, Science 28, 1908

He then states that, with random mating, the numbers in the next generation are as

$$(p + q)^2 \ :\ 2(p + q)(q + r) \ :\ (q + r)^2$$

You can see why by counting gene copies. The p people with AA carry two copies of A each, and the 2q people with Aa carry one each: together $$2p + 2q$$ copies of A, and in the same way $$2q + 2r$$ copies of a. So the copies A and a are in the ratio $$(p + q) : (q + r)$$. A child gets one copy from each parent, so the pairs AA, Aa and aa come up like the terms of the square of $$(p + q) + (q + r)$$.

and that the proportions stay the same from one generation to the next exactly when $$q^2 = pr$$.

You can now test the heart of his argument yourself. Call the three new numbers $$p_1 = (p + q)^2$$, $$2q_1 = 2(p + q)(q + r)$$ and $$r_1 = (q + r)^2$$. Does the new generation satisfy the condition, $$q_1^2 = p_1 r_1$$?

$$q_1^2 = (p + q)^2 (q + r)^2 \qquad p_1 r_1 = (p + q)^2 (q + r)^2$$

They are equal, for *any* p, q and r. So whatever the mixture is at the start, after one generation of random mating it is stable and stays as it is. Dominant traits do not take over. That is the whole result, known today as the Hardy-Weinberg law, and it rests on the rule for squaring a sum.

Today it is written with the shares of the two gene copies, p for A and q for a, where $$p + q = 1$$. The three kinds of people then have the shares $$p^2$$, $$2pq$$ and $$q^2$$, which is the expansion of $$(p + q)^2 = 1$$. Here is how it is used. About 1 newborn in 2,500 of northern European descent has cystic fibrosis, which appears only in people of kind aa. So

$$q^2 = \frac{1}{2500} \quad\text{so}\quad q = \frac{1}{50} = 0.02 \qquad p = 0.98$$

The equation is the easy case of this lesson, and the negative root is thrown out because a share cannot be negative. The *carriers*, people of kind Aa who are healthy, have the share

$$2pq = 2 \times 0.98 \times 0.02 = 0.0392$$

That is almost 4%: about 1 person in 25 carries the gene, roughly a hundred times as many as have the illness. A quadratic turned one number that can be counted in a hospital into another that cannot be seen at all.

## In code

Optional. The formula as a function that reports the three cases, and the check with sum and product.

```python
import math


def solve_quadratic(a: float, b: float, c: float) -> list[float]:
    """The real solutions of a*x^2 + b*x + c = 0, smallest first."""
    if a == 0:
        raise ValueError("not a quadratic: a is 0")
    disc = b * b - 4 * a * c
    if disc < 0:
        return []
    if disc == 0:
        return [-b / (2 * a)]
    root = math.sqrt(disc)
    return sorted([(-b - root) / (2 * a), (-b + root) / (2 * a)])


def main() -> None:
    cases = {
        "stopping in 60 m": (0.015, 0.3, -60),
        "al-Khwarizmi": (1, 10, -39),
        "ball lands": (-5, 15, 2),
        "paddock of 600": (1, -50, 600),
        "paddock of 700": (1, -50, 700),
        "one solution": (1, -6, 9),
    }
    for name, (a, b, c) in cases.items():
        xs = solve_quadratic(a, b, c)
        print(f"{name:18} {[round(x, 3) for x in xs]}")
        if len(xs) == 2:
            assert math.isclose(xs[0] + xs[1], -b / a) and math.isclose(xs[0] * xs[1], c / a)


if __name__ == "__main__":
    main()
```

The first line of output is `[-74.031, 54.031]`, the two speeds from Step 4. Now solve $$x^2 - 1000000x + 1 = 0$$ with it. The smaller solution should be very close to 0.000001. Multiply the two results: what should the product be, and what do you get?

<details class="check" markdown="1">
<summary>What happens, and why</summary>

The product should be $$\frac{c}{a} = 1$$. The program's two results multiply to about 1.0000076, wrong from the sixth decimal on, and the smaller root comes out as about 0.00000100000761.

The cause is the subtraction $$-b - \sqrt{\dots}$$, here 1,000,000 minus 999,999.999998. Two nearly equal numbers are subtracted, their leading digits cancel, and only the last few uncertain digits of the computer's arithmetic remain. The cure uses this lesson: compute the *large* root with the formula, where the two parts are added, and get the small one from the product, $$x_1 = \dfrac{c}{a\,x_2}$$. Formulas that are equal on paper are not always equally good in a machine.

</details>
