---
title: "Polynomial Functions"
description: "A polynomial's formula tells you nearly everything about its graph before you plot a single point: where it is zero, how it meets the axis there, where it is positive, and where it goes for large x. You learn to read all of that off, to sketch from it, to build a polynomial from its zeros, and to see why a polynomial is a poor tool for forecasts."
level: Beginner
time: 120 min
math: true
prereqs:
  - /math/functions/inverse-functions/
next:
  - /math/functions/rational-functions/
---

## The problem

A parcel service takes any box for which the length plus the girth is at most 300 cm. The girth is the distance once round the box at its thickest place. You want to send as much as possible in one parcel, and your boxes have a square end.

Call the side of the square s, in centimetres. The girth is then $$4s$$, and the largest length that is still allowed is $$300 - 4s$$. The volume is the area of the end times the length:

$$V(s) = s^2\,(300 - 4s)$$

Which box holds the most? Three guesses come to mind. A long thin box, with $$s = 10$$, has a length of 260 cm but holds only 26 litres. A short fat one, with $$s = 70$$, holds 98 litres. A cube, with $$s = 60$$, holds 216. And a box with $$s = 50$$, twice as long as it is wide, holds 250 litres: more than the cube.

{% include figure.html name="poly-parcel" caption="The box and its volume. The curve starts flat, has one hill, and comes down steeply. All three facts can be read off the formula without plotting anything." %}

Trying numbers found a good box, but it cannot tell you what the curve does between the numbers you tried. The formula can. It says that the volume is zero at $$s = 0$$ and at $$s = 75$$, that it is positive between them, and even that the curve starts flat at the left end and comes down at an angle at the right end. V is a **polynomial**, and polynomials are the functions whose shape can be read off their formula most completely.

**What does the formula of a polynomial tell you about its graph: where it is zero, how it meets the axis there, where it is positive, and what it does far out?**

## Building the idea

### Step 1: What a polynomial is

A **polynomial** is a sum of terms, each of which is a number times a power of x with a whole-number exponent, 0 or more:

$$f(x) = a_n x^n + a_{n-1}\,x^{n-1} + \dots + a_1 x + a_0$$

Three words go with it. The **degree** is the highest power that occurs, n. The **leading coefficient** is the number in front of that power, $$a_n$$. The **constant term** is $$a_0$$, which is also the value $$f(0)$$. You know the small degrees already: degree 1 is a line, and degree 2 is a quadratic. Degree 3 is called a cubic, and degree 4 a quartic.

Not polynomials: $$\frac{1}{x}$$, $$\sqrt{x}$$ and $$2^x$$. The first two are powers of x with the exponents −1 and $$\frac{1}{2}$$, and in the third the x sits in the exponent.

A polynomial can be written in two ways, and each shows what the other hides.

$$V(s) = -4s^3 + 300s^2 \qquad\qquad V(s) = 4s^2\,(75 - s)$$

The **expanded form** on the left shows the degree, 3, the leading coefficient, −4, and the constant term, 0. The **factored form** on the right shows where the function is zero: at $$s = 0$$ and at $$s = 75$$. Most of this lesson is about reading the two forms.

Why do polynomials matter so much? They need only adding and multiplying, the two operations that a computer does directly and very fast. Many of the other functions that a machine evaluates are replaced by a polynomial first.

### Step 2: The building blocks are the powers of x

{% include figure.html name="poly-powers" caption="Even powers on the left, odd powers on the right. Every one of them passes through (1, 1)." %}

- **Even powers,** $$x^2, x^4, x^6$$, give the same output for x and for −x. They are even functions in the sense of [lesson 3.3](/math/functions/transformations/), and both ends of the graph point up.
- **Odd powers,** $$x, x^3, x^5$$, change their sign with x. They are odd functions: the left end points down and the right end up.
- **A higher power is flatter near 0 and steeper far out.** Between −1 and 1, multiplying again makes a number smaller: $$0.5^2 = 0.25$$, but $$0.5^6 \approx 0.016$$. Beyond 1 it makes the number larger: $$2^2 = 4$$, but $$2^6 = 64$$.

The last point is the reason for the next step.

### Step 3: Far out, the leading term decides

Take $$f(x) = x^3 - 6x^2 - 40x$$ and compare it with its leading term alone.

| x | 10 | 100 | 1,000 | −100 |
| --- | --- | --- | --- | --- |
| $$f(x)$$ | 0 | 936,000 | 993,960,000 | −1,056,000 |
| $$x^3$$ | 1,000 | 1,000,000 | 1,000,000,000 | −1,000,000 |
| $$f(x) \div x^3$$ | 0 | 0.936 | 0.994 | 1.056 |

For large x, in either direction, the whole polynomial is nearly its leading term. The other terms are still large numbers. They just do not count beside $$x^3$$.

{% include figure.html name="poly-leading" caption="The same two functions in two windows. Close up, the lower terms shape the graph. From far away, only the leading term can be seen." %}

The reason is one line of algebra. Take the leading term out as a factor:

$$f(x) = x^3 \left(1 - \frac{6}{x} - \frac{40}{x^2}\right)$$

When x is large, the two fractions in the bracket are tiny, and the bracket is close to 1.

So the two ends of every polynomial are those of its leading term $$a\,x^n$$, and there are only four cases.

{% include figure.html name="poly-ends" caption="The four ways in which a polynomial can leave the picture. The degree decides whether the ends agree, and the sign of the leading coefficient a decides which way the right end goes." %}

| | $$a > 0$$ | $$a < 0$$ |
| --- | --- | --- |
| degree even | both ends up | both ends down |
| degree odd | left end down, right end up | left end up, right end down |

Papers write this as "$$f(x) \to \infty$$ as $$x \to \infty$$", read "f of x goes to infinity as x goes to infinity", and Stage 8 makes it precise.

One caution, and the table shows it. At $$x = 10$$ the leading term has not won yet: f is 0 there, and $$x^3$$ is 1,000. How large "large" has to be depends on the polynomial.

### Step 4: Zeros and factors are the same information

A **zero** of f is an input r with $$f(r) = 0$$. The word **root** means the same. On the graph, the zeros are the places where the curve meets the x-axis.

In factored form the zeros can be read off, because a product is 0 exactly when one of its factors is 0, as in [lesson 1.8](/math/algebra-refresher/quadratics/). $$V(s) = 4s^2\,(75 - s)$$ is zero when $$s = 0$$ or when $$s = 75$$, and nowhere else.

It also works the other way round, and this is one of the most useful facts about polynomials.

> **The factor theorem.** If $$f(r) = 0$$, then $$(x - r)$$ is a factor of f: there is a polynomial q, of a degree one lower, with $$f(x) = (x - r) \cdot q(x)$$.

"Why it works" gives the reason. Two consequences follow at once.

- **A zero at r and a factor $$(x - r)$$ are the same information.** Watch the sign: the factor $$(x + 4)$$ belongs to the zero −4.
- **A polynomial of degree n has at most n zeros.** Each zero splits off one factor and lowers the degree of what is left by one. After n zeros nothing but a number is left.

To factor a polynomial, use what Stage 1 gave you. Take out a common factor first, and then treat what is left:

$$\begin{aligned} x^3 - 6x^2 - 40x &= x\,(x^2 - 6x - 40) \\[4pt] &= x\,(x - 10)(x + 4) \end{aligned}$$

The zeros are −4, 0 and 10. Some factors give no zero at all: $$x^2 + 1$$ is at least 1 for every real x. Such a factor stays as it is.

### Step 5: Between two zeros the sign cannot change

The graph of a polynomial is one unbroken curve without corners. (Stage 8 proves that it cannot jump.) To get from above the axis to below it, such a curve has to pass through the axis, and that happens only at a zero.

So the zeros cut the number line into pieces, and **on each piece the polynomial keeps one sign**. One test value on each piece settles it. For $$f(x) = x\,(x - 10)(x + 4)$$:

| Piece | $$x < -4$$ | $$-4 < x < 0$$ | $$0 < x < 10$$ | $$x > 10$$ |
| --- | --- | --- | --- | --- |
| Test value | $$f(-5) = -75$$ | $$f(-1) = 33$$ | $$f(1) = -45$$ | $$f(11) = 165$$ |
| Sign | − | + | − | + |

This table is called a **sign chart**. You do not even need the values: at $$x = -5$$ all three factors are negative, and a product of three negative numbers is negative.

A sign chart solves inequalities, too. The table says that $$x^3 - 6x^2 - 40x > 0$$ exactly on $$(-4, 0) \cup (10, \infty)$$, in the notation of [lesson 2.2](/math/reading-and-reasoning/sets-and-intervals/).

### Step 6: Multiplicity, or how the graph meets the axis

In $$V(s) = 4s^2\,(75 - s)$$ the factor s occurs twice. The zero at 0 has the **multiplicity** 2, and it is called a double zero. The zero at 75 has the multiplicity 1 and is called a simple zero. The multiplicity decides how the curve behaves at the zero.

{% include figure.html name="poly-multiplicity" caption="The three ways of meeting the axis. An odd multiplicity changes the sign, and an even one does not." %}

| Multiplicity | At the zero, the graph |
| --- | --- |
| 1 | crosses the axis at an angle |
| 2 | touches the axis and turns back, without changing sign |
| 3 | flattens out on the axis, and then crosses |
| even | touches |
| odd | crosses |

The reason is worth having, because it is a way of thinking that you will use again and again: **near one place, replace everything that hardly changes by a constant.** Near $$s = 0$$ the factor $$(75 - s)$$ is close to 75, so

$$V(s) = 4s^2\,(75 - s) \approx 300\,s^2 \qquad \text{for small } s$$

Near its double zero the cubic looks like a parabola that sits on the axis. That is the flat start of the curve in the first figure, and it has a practical meaning: a thin box holds next to nothing. For $$s = 5$$ the parabola says 7,500 cm³, and the true value is 7,000.

Near $$s = 75$$ it is the factor $$4s^2$$ that hardly changes. It is close to $$4 \times 75^2 = 22{,}500$$, so $$V(s) \approx 22{,}500\,(75 - s)$$: a steep line that goes straight through the axis.

In the language of lesson 3.3: near a zero of multiplicity k, the graph looks like a shifted and stretched copy of the power $$x^k$$, and the closer you go, the better it fits.

### Step 7: A sketch in five moves

Everything is now in place to sketch a polynomial from its factored form.

1. **Zeros,** each with its multiplicity.
2. **Both ends,** from the degree and the sign of the leading coefficient.
3. **The value at 0,** which is where the graph meets the y-axis.
4. **The signs** on the pieces between the zeros.
5. **Join up** with a smooth curve: cross or touch at each zero as its multiplicity says.

Example 1 carries the five moves out. Here, try them in the graph below. Put two of the three zeros on top of each other and watch the crossing turn into a touching. Then change the sign of a.

{% include viz.html type="function-plot" family="polynomial" caption="Move the three zeros and the number in front. The zeros stay where the factors put them. The number in front stretches the graph and, when it changes sign, turns it upside down." %}

**What the sketch does not tell you.** Between two neighbouring zeros the curve has to turn round at least once, so there is a hill or a valley. The sketch does not say exactly where it is or how high. Those **turning points** are found with the tools of Stage 9. Until then a table of a few values gets as close as you need: for the parcel, the sketch promises one hill between 0 and 75, and the marked points in the first figure find it near $$s = 50$$. One fact helps in checking a sketch: a polynomial of degree n has at most $$n - 1$$ turning points. (Stage 9 will show why.)

**Is 50 exactly the best side?** Once you have a good guess, Step 6 can test it. Suppose that no box holds more than 250,000 cm³. Then the difference $$250{,}000 - V(s)$$ never goes below 0, and at $$s = 50$$ it is 0. So its graph *touches* the axis there, and it must have a double zero at 50. Look for the factor $$(s - 50)^2$$:

$$\begin{aligned} 250{,}000 - V(s) &= 4s^3 - 300s^2 + 250{,}000 \\[4pt] &= 4\,(s - 50)^2\,(s + 25) \end{aligned}$$

(The 4 comes from the leading term, and the 25 from the constant term: $$4 \times 2{,}500 \times 25 = 250{,}000$$. Multiply out to check the rest.) For a side $$s > 0$$ nothing on the right is negative. So no box holds more than 250 litres, and only $$s = 50$$ reaches it: a box of 50 by 50 by 100 cm. That is the answer to the question at the top of this page.

### Step 8: From the zeros back to a formula

Often the direction is the opposite one. You know where a quantity must be zero, and you need a formula.

By the factor theorem, every polynomial with the zeros $$r_1, r_2, \dots$$ contains the factors $$(x - r_1)(x - r_2)\cdots$$. The simplest such polynomial is

$$f(x) = a\,(x - r_1)(x - r_2)\cdots$$

with one number a still free. One more known point fixes it.

Find the quadratic with the zeros −2 and 5 that passes through $$(0, 20)$$. It is $$f(x) = a\,(x + 2)(x - 5)$$, and $$f(0) = a \times 2 \times (-5) = -10a$$ has to be 20. So $$a = -2$$, and $$f(x) = -2\,(x + 2)(x - 5)$$.

Keep in mind what this takes for granted. The zeros alone do not fix the multiplicities, and they say nothing about factors like $$x^2 + 1$$ that have no zero. "The polynomial with these zeros" always means: the one of the lowest degree. Problem 10 shows what happens when that is forgotten.

## Why it works

**Why the leading term wins.** Write $$f(x) = a_n x^n \left(1 + \dfrac{a_{n-1}}{a_n\,x} + \dots + \dfrac{a_0}{a_n\,x^n}\right)$$. Every fraction in the bracket has a fixed number on top and a power of x below. However large the number on top is, a large enough x makes the fraction as small as you like. So the bracket comes as close to 1 as you like, and f behaves like $$a_n x^n$$.

**Why a zero gives a factor.** For every whole number $$k \ge 1$$, the difference $$x^k - r^k$$ contains the factor $$(x - r)$$:

$$\begin{aligned} x^2 - r^2 &= (x - r)(x + r) \\[4pt] x^3 - r^3 &= (x - r)(x^2 + xr + r^2) \\[4pt] & \text{and so on} \end{aligned}$$

(Multiply the right sides out: all the middle terms cancel in pairs.) Now take any polynomial f and form $$f(x) - f(r)$$. The constant terms cancel, and what is left is a sum of terms $$a_k\,(x^k - r^k)$$. Each of them contains the factor $$(x - r)$$, so the whole sum does:

$$f(x) - f(r) = (x - r) \cdot q(x)$$

If r is a zero, then $$f(r) = 0$$, and the line reads $$f(x) = (x - r) \cdot q(x)$$. That is the factor theorem. Lesson 5.9 turns the argument into a method for finding q.

**Why there are at most n zeros.** The first zero r splits off a factor and leaves q, of a degree one lower. Now take another zero s of f. Then $$0 = f(s) = (s - r) \cdot q(s)$$, and $$s - r$$ is not 0, so $$q(s) = 0$$. All the other zeros of f are zeros of q, and the next one splits off its factor from q in the same way. A polynomial of degree n can lose a degree n times at most.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** The expanded form shows the two ends: for large x only the leading term counts. The factored form shows the zeros, and a zero is the same thing as a factor. Between zeros the sign is fixed, so one test value per piece is enough. At a zero, count how often its factor occurs: odd crosses, even touches. If you forget why, replace the other factors by constants and look at what is left.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: A sketch from the formula

Sketch the graph of $$f(x) = -\frac{1}{4}\,(x + 3)(x - 1)^2\,(x - 4)$$.

**Asked.** A sketch that shows the zeros, the way the graph meets the axis at each, the two ends, the value at 0 and the signs.

**Plan.** The five moves of Step 7, in order.

**Work.**

*1. Zeros.* −3 with the multiplicity 1: crosses. 1 with the multiplicity 2: touches. 4 with the multiplicity 1: crosses.

*2. Ends.* The degree is $$1 + 2 + 1 = 4$$. The leading term is $$-\frac{1}{4} \cdot x \cdot x^2 \cdot x = -\frac{1}{4}x^4$$. Even degree, negative leading coefficient: both ends go down.

*3. Value at 0.* $$f(0) = -\frac{1}{4} \times 3 \times (-1)^2 \times (-4) = 3$$.

*4. Signs.* Four pieces, one test value each.

| Piece | $$x < -3$$ | $$-3 < x < 1$$ | $$1 < x < 4$$ | $$x > 4$$ |
| --- | --- | --- | --- | --- |
| Test value | $$f(-4) = -50$$ | $$f(0) = 3$$ | $$f(2) = 2.5$$ | $$f(5) = -32$$ |
| Sign | − | + | + | − |

*5. Join up.* From below on the left, up through −3, over a hill, down to touch the axis at 1 without going below it, over a second hill, down through 4, and away downwards.

{% include figure.html name="poly-sketch" caption="The sketch. The two hills are known to exist, but their exact tops are not: they wait for Stage 9." %}

**Close.** *Do the moves agree with each other?* The sign chart has the sign changing at −3 and at 4, and not at 1. That is what the multiplicities said: cross, touch, cross. The ends are negative on both sides, as move 2 said. Each move checks the others, and a disagreement means a mistake. *Turning points:* the sketch has three, a hill, the touching point at 1, and a second hill. A polynomial of degree 4 can have at most three.

*How high are the hills?* A few more values: $$f(-2) = 13.5$$, $$f(-1) = 10$$ and $$f(3) = 6$$. The left hill is about 13.5 high and lies near −2. The right one is about 6 high and lies near 3.

The graph crosses the axis at −3 and at 4, touches it from above at 1, passes through $$(0, 3)$$, and goes down at both ends. It is positive exactly on $$(-3, 1) \cup (1, 4)$$.

### Example 2: A beam under load

A beam 4 m long is fixed in a wall at its left end and rests on a post at its right end. It carries an evenly spread load. The theory of bending gives its shape. At the distance x metres from the wall, the beam lies

$$d(x) = -0.2\,x^2\,(4 - x)(6 - x)$$

millimetres above its unloaded position. A negative value means that it sags.

(a) What are the degree and the leading coefficient of d? (b) What are the zeros with their multiplicities, and what does each one say about the beam? (c) What is the sign of d between the wall and the post? (d) Roughly where does the beam sag most, and by how much? (e) The formula has a third zero and two ends. What do they mean?

{% include figure.html name="poly-beam" caption="The beam, with the sag drawn about 80 times too deep. The way it meets the line at each end is the multiplicity of the zero there." %}

**Asked.** Two numbers, the zeros with a reading in the situation, a sign, an estimate, and a judgement about the domain.

**Plan.** Read the formula as in Step 7. For (d) the sketch promises a valley between the zeros, and a table finds it. Throughout, keep in mind that the beam only exists for $$0 \le x \le 4$$.

<details class="check" markdown="1">
<summary>Your move: the degree and the leading coefficient, (a). Then open.</summary>

Multiply the highest powers of the factors: $$-0.2 \cdot x^2 \cdot (-x) \cdot (-x) = -0.2\,x^4$$. The degree is 4 and the leading coefficient is −0.2. The two minus signs from $$(4 - x)$$ and $$(6 - x)$$ cancel each other, and the one in front remains.

</details>

<details class="check" markdown="1">
<summary>Your move: the zeros and what they say, (b). Then open.</summary>

*$$x = 0$$, a double zero.* The graph touches the zero line and leaves it flat. That is the wall: the beam is held fast there, so it cannot sink and it cannot tilt.

*$$x = 4$$, a simple zero.* The graph meets the zero line at an angle. That is the post: the beam cannot sink there, but nothing stops it from tilting.

*$$x = 6$$, a simple zero.* It lies beyond the end of the beam. See (e).

The engineer who wrote the formula put the double zero in on purpose. "Held fast" and "resting" are two different multiplicities.

</details>

<details class="check" markdown="1">
<summary>Your move: the sign, (c). Then open.</summary>

For $$0 < x < 4$$: $$x^2$$ is positive, $$(4 - x)$$ is positive, and $$(6 - x)$$ is positive. The product of the three is positive, and the factor −0.2 makes it negative. The beam lies below its unloaded position along its whole length, and no part of it rises above it.

</details>

<details class="check" markdown="1">
<summary>Your move: where it sags most, (d). Then open.</summary>

| x | 1 | 2 | 2.3 | 2.5 | 3 |
| --- | --- | --- | --- | --- | --- |
| $$d(x)$$ | −3.0 | −6.4 | −6.65 | −6.56 | −5.4 |

The deepest point lies near 2.3 m from the wall, and the sag there is about 6.7 mm. It is not in the middle of the beam. The wall holds its end flat and stiffens it, so the deepest point moves towards the post, where the beam is free to tilt.

</details>

<details class="check" markdown="1">
<summary>Your move: the third zero and the ends, (e). Then open.</summary>

Nothing. The formula describes the beam, and the beam ends at $$x = 4$$. The zero at 6 and the two ends that go down for ever, with $$d(7) = -29.4$$ and worse beyond, belong to the polynomial and not to the beam. The domain in the situation is $$[0, 4]$$.

</details>

**Close.** *Values at the ends:* $$d(0) = 0$$ and $$d(4) = -0.2 \times 16 \times 0 \times 2 = 0$$, as a beam that is held at both ends demands. *Size:* a few millimetres of sag on a beam of 4 m is what one expects of a floor beam. A result in metres would have meant a slip in the units.

d has the degree 4 and the leading coefficient −0.2. The double zero at 0 is the fixed end, the simple zero at 4 is the post, and the zero at 6 has no meaning. The beam sags everywhere between its ends, most of all about 2.3 m from the wall, by about 6.7 mm.

### Example 3: The forecast that ran away

A town of 3,000 people opens a library. At the opening, and at the end of each of the first three years, the librarian counts the members: 1,000, then 1,400, 1,600 and 1,700. An analyst gives the four counts to a program that "fits a curve", and the program returns

$$p(t) = \frac{1}{6}\,t^3 - \frac{3}{2}\,t^2 + \frac{16}{3}\,t + 10$$

for the members in hundreds, t years after the opening. The curve passes exactly through all four counts. With it the analyst forecasts the tenth year, and the council is asked to pay for a larger building.

(a) Check that the curve fits. (b) What does it forecast for year 10? (c) Should the council believe it?

Here is the plan. Work it before you open the solution.

**Plan.** Put in $$t = 0, 1, 2, 3$$, and then $$t = 10$$. Then judge the forecast with what this lesson says about the far behaviour of a polynomial, and compare it with what the counts themselves are doing.

<details class="check" markdown="1">
<summary>Solution</summary>

*(a)* $$p(0) = 10$$. $$p(1) = \frac{1}{6} - \frac{3}{2} + \frac{16}{3} + 10 = 14$$. $$p(2) = \frac{8}{6} - 6 + \frac{32}{3} + 10 = 16$$. $$p(3) = 4.5 - 13.5 + 16 + 10 = 17$$. The fit is exact.

*(b)* $$p(10) = 166.67 - 150 + 53.33 + 10 = 80$$. The forecast is 8,000 members.

*(c)* No.

**The wrong turn.** "The curve goes through every count, so it describes the library." A perfect fit says something about the four years that were counted. It says nothing about the years that were not.

*How to notice:* three checks, and any one of them is enough.

1. **Sense.** 8,000 members in a town of 3,000 people. The curve passes the whole population, 30 hundreds, in year 7: $$p(7) = 31$$.
2. **The far behaviour.** Every polynomial that is not constant runs off without bound, because its leading term takes over. Here that term is $$\frac{1}{6}t^3$$, and at $$t = 10$$ it alone contributes 166.67. The forecast is made of the leading term, and the number in front of it hangs on trifles. If only 50 more members had come in year 3, 1,750 in place of 1,700, the curve through the four counts would forecast 14,000 members, and not 8,000.
3. **What the counts do.** The yearly gains are 400, 200 and 100. They halve. The gains of the curve after year 3 are 100, 200, 400 and 700: it turns round and speeds up. Nothing in the counts points that way.

{% include figure.html name="poly-forecast" caption="Inside the four counts the cubic is a fair summary. Outside them its leading term takes over, and it leaves the town behind." %}

**What to do instead.** Between the counts the curve can be used: $$p(1.5) \approx 15.2$$ is a sensible estimate for the middle of the second year. Beyond the counts, choose a kind of function whose far behaviour fits the situation. A membership levels off. If the gains go on halving, the count climbs through 1,750 and 1,775 towards 1,800 and never passes it. Functions that level off are the subject of the next lesson and of Stage 4.

**Check.** The same curve run backwards gives $$p(-3) = -4.5 - 13.5 - 16 + 10 = -24$$: minus 2,400 members three years before the opening. A polynomial is as wrong before the data as after them.

**Answer:** the curve fits the four counts exactly and forecasts 8,000 members for year 10, in a town of 3,000. The council should not believe it. The counts point to a membership that levels off at about 1,800.

</details>

Filling in between measured points is called interpolating, and going beyond them extrapolating. A polynomial is a good tool for the first and a dangerous one for the second, for the reason that Step 3 gave: far out, it forgets everything except its leading term.

## What people get wrong

- **Reading the zero off a factor with the wrong sign.** The factor $$(x + 3)$$ is zero at −3. *How to notice:* put your zero into the factor and see whether 0 comes out.
- **Finding the leading coefficient without the signs inside the factors.** $$(2 - x)(x + 1)$$ has the leading coefficient −1. *How to notice:* multiply only the x-terms of the factors: $$(-x)(x) = -x^2$$.
- **Counting factors instead of adding multiplicities.** $$(x - 1)^2\,(x + 2)$$ has the degree 3, not 2. *How to notice:* add the exponents of the factors.
- **Drawing a crossing at a double zero.** *How to notice:* the sign chart shows the same sign on both sides.
- **Thinking that a polynomial of degree n has exactly n zeros.** It has at most n. $$x^2 + 1$$ has none. *How to notice:* look for factors that cannot be zero.
- **Dividing an equation by x.** From $$x^3 = 4x$$ the division gives $$x^2 = 4$$, and the solution $$x = 0$$ is lost. *How to notice:* never divide by something that can be 0. Bring everything to one side and factor: $$x\,(x - 2)(x + 2) = 0$$.
- **Trusting the leading term too early.** *How to notice:* compare the leading term with the next one at the x you care about, as in problem 2.
- **Forecasting with a fitted polynomial.** *How to notice:* put in a far value and ask whether the answer is possible at all.

## Your turn

Thirteen problems. For every sketch, make the five moves and see that they agree with each other.

### Warm-up

**1.** Which of these are polynomials? For each polynomial give the degree, the leading coefficient and the constant term. (a) $$4x^3 - x + 7$$ (b) $$5 - 2x^4 + x^2$$ (c) $$\dfrac{3}{x} + x^2$$ (d) $$(x - 1)(x + 2)^2$$ (e) $$\sqrt{x} + 1$$ (f) 7 (g) $$x\,(3 - 2x)^2\,(x + 1)$$ (h) $$2^x + x^2$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Yes. Degree 3, leading coefficient 4, constant term 7.

(b) Yes. The highest power decides, wherever it stands: degree 4, leading coefficient −2, constant term 5.

(c) No. $$\frac{3}{x}$$ is a power of x with the exponent −1.

(d) Yes. Degree $$1 + 2 = 3$$. The leading term is $$x \cdot x^2 = x^3$$: leading coefficient 1. The constant term is the value at 0: $$(-1) \times 2^2 = -4$$.

(e) No. A root is the power $$\frac{1}{2}$$.

(f) Yes. A constant is a polynomial of degree 0. Its leading coefficient and its constant term are both 7.

(g) Yes. Degree $$1 + 2 + 1 = 4$$. The leading term is $$x \cdot (-2x)^2 \cdot x = 4x^4$$: leading coefficient 4. The value at 0 is 0.

(h) No. In $$2^x$$ the x is in the exponent.

**Check.** (d) expanded: $$(x - 1)(x^2 + 4x + 4) = x^3 + 3x^2 - 4$$. Degree 3, leading coefficient 1, constant term −4.

**Answer:** polynomials are (a), (b), (d), (f) and (g). (a) 3, 4, 7. (b) 4, −2, 5. (d) 3, 1, −4. (f) 0, 7, 7. (g) 4, 4, 0

</details>

**2.** Say what each end of the graph does. (a) $$-x^3 + 100x^2$$ (b) $$0.01x^4 - 500x$$ (c) $$(2 - x)(x + 1)(x + 5)$$ (d) $$-3x^2\,(x - 1)^4$$ (e) $$x^5 - x^6$$ (f) In (b), from about which positive x on is the leading term larger than the other term?

<details class="check" markdown="1">
<summary>Solution</summary>

Only the leading term counts.

(a) $$-x^3$$: odd degree, negative. Left end up, right end down.

(b) $$0.01x^4$$: even degree, positive. Both ends up.

(c) The x-terms of the factors give $$(-x)(x)(x) = -x^3$$. Left end up, right end down.

(d) $$-3x^2 \cdot x^4 = -3x^6$$: even degree, negative. Both ends down.

(e) The highest power is $$-x^6$$, although it is written second. Both ends down.

(f) $$0.01x^4 > 500x$$ means, after dividing by the positive number $$0.01x$$, that $$x^3 > 50{,}000$$. So $$x > \sqrt[3]{50{,}000} \approx 36.8$$.

**Check.** (b) at $$x = 10$$: $$100 - 5{,}000 = -4{,}900$$, far below the axis, although the right end "goes up". At $$x = 100$$: $$1{,}000{,}000 - 50{,}000 = 950{,}000$$. The leading term wins in the end, but (f) shows that the end can be a long way out.

**Answer:** (a) left up, right down, (b) both up, (c) left up, right down, (d) both down, (e) both down, (f) from about $$x = 37$$

</details>

**3.** Find the zeros with their multiplicities, and say whether the graph crosses or touches the axis at each. (a) $$(x - 2)(x + 5)^3$$ (b) $$x^2\,(x - 3)$$ (c) $$(x^2 - 4)(x - 2)$$ (d) $$x^3 - 9x$$ (e) $$(x^2 + 1)(x - 1)$$ (f) $$x^4 - 5x^2 + 4$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 2, simple: crosses. −5, multiplicity 3: flattens out and crosses.

(b) 0, double: touches. 3, simple: crosses.

(c) Factor first: $$x^2 - 4 = (x - 2)(x + 2)$$, so the polynomial is $$(x - 2)^2\,(x + 2)$$. The zero 2 is double: touches. −2 is simple: crosses.

(d) $$x^3 - 9x = x\,(x^2 - 9) = x\,(x - 3)(x + 3)$$. The zeros −3, 0 and 3 are all simple: the graph crosses three times.

(e) $$x^2 + 1$$ is never 0. The only zero is 1, simple: crosses.

(f) Read it as a quadratic in $$x^2$$: $$(x^2 - 1)(x^2 - 4) = (x - 1)(x + 1)(x - 2)(x + 2)$$. Four simple zeros, −2, −1, 1 and 2: the graph crosses four times.

**Check.** The multiplicities can add up to at most the degree. (a) $$1 + 3 = 4$$. (c) $$2 + 1 = 3$$. (e) 1, with the degree 3: the missing two belong to the factor without zeros. (f) with a number: $$2^4 - 5 \times 4 + 4 = 0$$.

**Answer:** (a) 2 crosses, −5 crosses flat, (b) 0 touches, 3 crosses, (c) 2 touches, −2 crosses, (d) −3, 0 and 3 cross, (e) 1 crosses, (f) −2, −1, 1 and 2 cross

</details>

**4.** (a) Sketch the graph of $$f(x) = \frac{1}{2}\,(x + 2)^2\,(x - 3)$$ with the five moves. (b) Between which two zeros is there a valley? Use the values of f at 0, 1, 1.5 and 2 to say roughly where its lowest point is.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *Zeros:* −2, double: touches. 3, simple: crosses. *Ends:* the leading term is $$\frac{1}{2}x^3$$: left end down, right end up. *Value at 0:* $$\frac{1}{2} \times 4 \times (-3) = -6$$. *Signs:* $$(x + 2)^2$$ is never negative, so the sign is that of $$(x - 3)$$: negative for $$x < 3$$, except at the zero −2, and positive for $$x > 3$$. *Join up:* from below, up to touch the axis at −2, down again through $$(0, -6)$$ into a valley, up through 3.

{% include figure.html name="poly-sketch-4" caption="The sketch for problem 4." %}

(b) Between −2 and 3 the graph leaves the axis downwards and has to come back, so it has a valley there.

| x | 0 | 1 | 1.5 | 2 |
| --- | --- | --- | --- | --- |
| $$f(x)$$ | −6 | −9 | −9.19 | −8 |

The lowest point lies between 1 and 2, near 1.5 or a little to the left of it, because f is lower at 1 than at 2. It is about −9.2 deep.

**Check.** The sketch has two turning points: the touching point at −2, which is a hill of height 0, and the valley. A cubic can have at most two. The sign does not change at −2 and changes at 3, as the multiplicities demand.

**Answer:** (a) touches at −2, crosses at 3, passes through $$(0, -6)$$, left end down and right end up, (b) between −2 and 3, with the lowest point near $$x = 1.4$$ at about −9.2

</details>

**5.** The four graphs A to D all have the zeros −2, 0 and 2. Match them with the four formulas, and say how you know.

{% include figure.html name="poly-match" caption="Four polynomials with the same three zeros." %}

$$\begin{aligned} \text{(1) } & \tfrac{1}{2}\,x\,(x - 2)(x + 2) & \qquad \text{(2) } & -\tfrac{1}{2}\,x\,(x - 2)(x + 2) \\[4pt] \text{(3) } & \tfrac{1}{2}\,x^2\,(x - 2)(x + 2) & \qquad \text{(4) } & -\tfrac{1}{2}\,x^2\,(x - 2)(x + 2) \end{aligned}$$

<details class="check" markdown="1">
<summary>Solution</summary>

Two questions sort them. *Does the graph cross or touch at 0?* In (1) and (2) the zero 0 is simple, in (3) and (4) it is double. B and D cross at 0, A and C touch. *What does the right end do?* It goes up for a positive leading coefficient and down for a negative one.

- (1): degree 3, positive. Crosses at 0, right end up: **B**.
- (2): degree 3, negative. Crosses at 0, right end down: **D**.
- (3): degree 4, positive. Touches at 0, both ends up: **C**.
- (4): degree 4, negative. Touches at 0, both ends down: **A**.

**Check.** One value: at $$x = 1$$, formula (3) gives $$\frac{1}{2} \times 1 \times (-1) \times 3 = -1.5$$, and graph C is below the axis there. Formula (1) gives −1.5 as well, and B is below the axis at 1, too.

**Answer:** (1) B, (2) D, (3) C, (4) A

</details>

**6.** The figure shows the graph of a polynomial f of the lowest possible degree.

{% include figure.html name="poly-find" caption="The graph for problem 6. It meets the axis at −1 and at 2, and it passes through (0, 2)." %}

(a) Find a formula for f. (b) Find $$f(3)$$ and $$f(-2)$$. (c) Why can f not be $$a\,(x + 1)(x - 2)$$?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The graph crosses at −1: a zero of odd multiplicity, and the lowest is 1. It touches at 2: a zero of even multiplicity, and the lowest is 2. So $$f(x) = a\,(x + 1)(x - 2)^2$$. The point $$(0, 2)$$ fixes a: $$f(0) = a \times 1 \times 4 = 4a = 2$$, so $$a = \frac{1}{2}$$.

$$f(x) = \tfrac{1}{2}\,(x + 1)(x - 2)^2$$

(b) $$f(3) = \frac{1}{2} \times 4 \times 1 = 2$$ and $$f(-2) = \frac{1}{2} \times (-1) \times 16 = -8$$.

(c) That quadratic would cross the axis at 2 and change its sign there. The graph in the figure is above the axis on both sides of 2.

**Check.** The ends: the degree is 3 and a is positive, so the left end goes down and the right end up, as in the figure. And the value $$f(-2) = -8$$ lies below the picture, which fits the steep fall on the left.

**Answer:** (a) $$f(x) = \frac{1}{2}\,(x + 1)(x - 2)^2$$, (b) 2 and −8, (c) a simple zero at 2 would be a crossing, and the graph touches

</details>

### In the wild

**7.** A tank has the shape of a ball with the radius 1 m, so it is 2 m high. When the liquid in it stands h metres deep, its volume in cubic metres is

$$V(h) = \frac{\pi}{3}\,h^2\,(3 - h)$$

(a) Give the degree, the leading coefficient and the zeros with their multiplicities. (b) What is the domain in the situation? (c) Find the volume for the depths 0.5, 1, 1.5 and 2, and each as a fraction of the full tank. (d) A gauge shows the depth. It reads a quarter of the height. How full is the tank? What in the formula is responsible? (e) What does the formula say for $$h = 3$$ and for $$h = 4$$?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The leading term is $$\frac{\pi}{3} \cdot h^2 \cdot (-h) = -\frac{\pi}{3}h^3$$: degree 3, leading coefficient $$-\frac{\pi}{3}$$. Zeros: 0, double, and 3, simple.

(b) The depth runs from empty to full: $$0 \le h \le 2$$.

(c) The full tank is $$V(2) = \frac{\pi}{3} \times 4 \times 1 = \frac{4\pi}{3} \approx 4.19$$ m³. As a fraction of that, $$\dfrac{V(h)}{V(2)} = \dfrac{h^2\,(3 - h)}{4}$$.

| h | 0.5 | 1 | 1.5 | 2 |
| --- | --- | --- | --- | --- |
| $$V(h)$$ in m³ | 0.65 | 2.09 | 3.53 | 4.19 |
| Fraction of full | 15.6% | 50% | 84.4% | 100% |

(d) A quarter of the height is $$h = 0.5$$, and the tank is only 15.6% full. The double zero at $$h = 0$$ is responsible. Near the bottom the volume behaves like $$\pi h^2$$, a parabola that sits flat on the axis: the first centimetres of depth lie in the narrow bottom of the ball and hold very little.

(e) $$V(3) = 0$$ and $$V(4) = \frac{\pi}{3} \times 16 \times (-1) \approx -16.8$$. An empty tank at a depth of 3 m, and a negative volume at 4 m. Both depths lie outside the domain, and the formula means nothing there.

**Check.** Half the depth is half the volume: $$V(1) = \frac{2\pi}{3}$$, half of $$\frac{4\pi}{3}$$, as the symmetry of a ball demands. And 15.6% and 84.4% add up to 100%: the top quarter is as empty as the bottom quarter is full.

**Answer:** (a) degree 3, leading coefficient $$-\frac{\pi}{3}$$, zeros 0 (double) and 3 (simple), (b) $$0 \le h \le 2$$, (c) 0.65, 2.09, 3.53 and 4.19 m³, (d) 15.6% full, because of the double zero at the bottom, (e) 0 and about −16.8: outside the domain, no meaning

</details>

**8.** Two programs solve the same task for an input of size n. Program A needs $$2n^2 + 300n$$ steps, and program B needs $$0.01n^3$$ steps. (a) Which is faster for $$n = 100$$, and which for $$n = 1{,}000$$? (b) Write the difference "steps of B minus steps of A" in factored form. (c) Make a sign chart for $$n > 0$$. For which sizes is each program the faster one? (d) A colleague says: "A has the bigger numbers in it, so A is slower." What is wrong with that?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$n = 100$$: A needs $$20{,}000 + 30{,}000 = 50{,}000$$ steps, and B needs $$0.01 \times 1{,}000{,}000 = 10{,}000$$. B is faster. $$n = 1{,}000$$: A needs $$2{,}000{,}000 + 300{,}000 = 2{,}300{,}000$$, and B needs 10,000,000. A is faster.

(b) $$0.01n^3 - 2n^2 - 300n = 0.01\,n\,(n^2 - 200n - 30{,}000) = 0.01\,n\,(n - 300)(n + 100)$$

(c) The zeros are −100, 0 and 300, and only 300 is positive. For $$0 < n < 300$$ the factor $$(n - 300)$$ is negative and the other two are positive: the difference is negative, so B needs fewer steps. For $$n > 300$$ all three factors are positive: B needs more steps, and A is faster. At $$n = 300$$ they are level.

(d) The size of the coefficients decides for small n. For large n only the degree counts: a polynomial of degree 3 overtakes every polynomial of degree 2 sooner or later, whatever the numbers in front. Here "later" is $$n = 300$$.

**Check.** At $$n = 300$$: A needs $$180{,}000 + 90{,}000 = 270{,}000$$, and B needs $$0.01 \times 27{,}000{,}000 = 270{,}000$$. And the quadratic in (b): $$(n - 300)(n + 100) = n^2 - 200n - 30{,}000$$.

**Answer:** (a) B for 100, A for 1,000, (b) $$0.01\,n\,(n - 300)(n + 100)$$, (c) B is faster below $$n = 300$$ and A above it, (d) for large inputs the degree decides, and not the size of the coefficients

</details>

**9.** A landscape designer shapes a mound of earth for a playground. It is 6 m long. At its left end it has to rise out of the ground smoothly, without a kink, so that small children can run up. At its right end it stops at a wall, and a kink does not matter there. At 4 m from the left end it has to be 2 m high. She uses a polynomial of the lowest degree that can do this. (a) Which form does it have, and why? (b) Find the number in front. (c) How high is the mound at 1, 2, 3 and 5 m? (d) Is 2 m the highest point? Look at 3.5 m and 4.5 m. (e) Her assistant proposes $$a\,x\,(6 - x)^2$$ instead. What would change?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The height is 0 at $$x = 0$$ and at $$x = 6$$. "Without a kink" at 0 means that the graph touches the ground there: a double zero. At 6 a simple zero is enough. So $$h(x) = a\,x^2\,(6 - x)$$.

(b) $$h(4) = a \times 16 \times 2 = 32a = 2$$, so $$a = \frac{1}{16}$$.

(c) $$h(1) = \frac{5}{16} \approx 0.31$$ m. $$h(2) = \frac{4 \times 4}{16} = 1$$ m. $$h(3) = \frac{9 \times 3}{16} \approx 1.69$$ m. $$h(5) = \frac{25}{16} \approx 1.56$$ m.

(d) $$h(3.5) = \frac{12.25 \times 2.5}{16} \approx 1.91$$ and $$h(4.5) = \frac{20.25 \times 1.5}{16} \approx 1.90$$. Both are below 2, so the top is at 4 m or very close to it. To be certain, do as with the parcel in Step 7 and look for a double zero at 4: $$2 - h(x) = \frac{x^3 - 6x^2 + 32}{16} = \frac{(x - 4)^2\,(x + 2)}{16}$$. On the mound this is never negative, so no point is higher than 2 m, and only $$x = 4$$ is as high.

(e) The double zero would move to the wall and the simple zero to the start. The mound would begin with a kink, at an angle to the ground, and would run out flat against the wall: the mirror image of what was ordered.

**Check.** The sign: for $$0 < x < 6$$ both $$x^2$$ and $$(6 - x)$$ are positive, so the mound is above the ground along its whole length. The first metre gains only 31 cm and the second 69 cm: that slow start is the double zero.

**Answer:** (a) $$h(x) = a\,x^2\,(6 - x)$$: a double zero for the smooth start, a simple zero at the wall, (b) $$a = \frac{1}{16}$$, (c) about 0.31, 1, 1.69 and 1.56 m, (d) yes, exactly at 4 m, (e) the kink and the smooth end would change places

</details>

**10.** A polynomial f has exactly two zeros, −1 and 3, and $$f(0) = -6$$. (a) Find $$f(5)$$, if f has the degree 2. (b) Find $$f(5)$$, if f has the degree 3 and its graph touches the axis at −1. (c) Somebody asks for $$f(5)$$ without saying anything about the degree. What do you answer? Give a third possible value.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$f(x) = a\,(x + 1)(x - 3)$$ with $$f(0) = -3a = -6$$: $$a = 2$$. So $$f(5) = 2 \times 6 \times 2 = 24$$.

(b) $$f(x) = a\,(x + 1)^2\,(x - 3)$$ with $$f(0) = -3a = -6$$: again $$a = 2$$. So $$f(5) = 2 \times 36 \times 2 = 144$$.

(c) It cannot be decided. The zeros do not fix their multiplicities, and they say nothing about factors that have no zero. A third polynomial with exactly these zeros and this value at 0 is $$2\,(x + 1)(x - 3)(x^2 + 1)$$: its value at 0 is $$2 \times 1 \times (-3) \times 1 = -6$$, and at 5 it is $$24 \times 26 = 624$$.

**Check.** All three polynomials are zero at −1 and at 3 and nowhere else, and all three give −6 at 0. They agree on everything that was given and disagree about the question.

**Answer:** (a) 24, (b) 144, (c) it cannot be decided without the degree: 24, 144 and 624 are all possible

</details>

### Stretch

**11.** Use the fact that the graph of a polynomial is an unbroken curve. (a) Explain why every polynomial of odd degree has at least one zero. (b) Give a polynomial of degree 4 without any zero, and one of degree 4 with exactly one zero. (c) Can a cubic have exactly two different zeros? Can it have none?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) For an odd degree the two ends go opposite ways: one goes down without bound and the other up. So far out on one side the polynomial is negative, and far out on the other side it is positive. An unbroken curve that is below the axis at one place and above it at another has to meet the axis somewhere in between.

(b) No zero: $$x^4 + 1$$, which is at least 1 everywhere. Exactly one zero: $$x^4$$, with the zero 0 of multiplicity 4. Another: $$(x - 1)^2\,(x^2 + 1)$$.

(c) Two different zeros: yes, when one of them is double. $$(x - 1)^2\,(x + 2)$$ has exactly the zeros 1 and −2. None: no, by (a), because 3 is odd.

**Check.** (a) on an example where no zero can be seen at once: $$x^3 + x + 1$$ is −1 at $$x = -1$$ and 1 at $$x = 0$$, so it has a zero between −1 and 0.

**Answer:** (a) the ends lie on opposite sides of the axis, and an unbroken curve must cross it, (b) $$x^4 + 1$$, and $$x^4$$, (c) two: yes, for example $$(x - 1)^2\,(x + 2)$$. None: no

</details>

**12.** A polynomial of degree n has at most $$n - 1$$ turning points. (a) A graph of a polynomial shows 4 turning points. What is the lowest degree that it can have? (b) Show that a polynomial of odd degree has an even number of turning points, and that a polynomial of even degree, 2 or more, has an odd number. (c) How many turning points can a cubic have, and how many a quartic? Give a cubic for each possible number.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$n - 1 \ge 4$$, so the degree is at least 5.

(b) At a turning point the graph changes between rising and falling. Walk along the graph from far left to far right and count these changes.

*Odd degree, positive leading coefficient.* Far left the graph comes up from below: it is rising. Far right it goes up: it is rising. It starts and ends in the same state, so it has changed an even number of times. With a negative leading coefficient it falls at both ends, and the count is even again.

*Even degree, positive leading coefficient.* Far left the graph comes down from above: it is falling. Far right it is rising. It starts and ends in different states, so it has changed an odd number of times. A negative leading coefficient swaps the two states, and the count stays odd.

(c) A cubic: at most 2, and an even number, so 0 or 2. A quartic: at most 3, and an odd number, so 1 or 3. A cubic with none is $$x^3$$, which rises everywhere. A cubic with two is $$x^3 - 3x$$: it is 2 at $$x = -1$$, 0 at $$x = 0$$ and −2 at $$x = 1$$, so it rises, falls and rises again.

**Check.** Example 1 was a quartic with three turning points, and problem 4 a cubic with two. A sketch of a cubic with exactly one hill and no valley must be wrong: one of its ends points the wrong way.

**Answer:** (a) 5, (b) the two ends are in the same state for an odd degree and in different states for an even one, (c) a cubic 0 or 2, a quartic 1 or 3. Examples: $$x^3$$ and $$x^3 - 3x$$

</details>

**13.** (a) Find the quadratic p with $$p(1) = 0$$, $$p(3) = 0$$ and $$p(0) = 6$$. (b) Find the quadratic q with $$q(0) = 0$$, $$q(3) = 0$$ and $$q(1) = 4$$, and the quadratic r with $$r(0) = 0$$, $$r(1) = 0$$ and $$r(3) = 12$$. (c) Use p, q and r to build the quadratic that passes through $$(0, 5)$$, $$(1, 3)$$ and $$(3, 11)$$, and expand it. (d) Why is it the only quadratic through these three points?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Zeros 1 and 3: $$p(x) = a\,(x - 1)(x - 3)$$, and $$p(0) = 3a = 6$$ gives $$a = 2$$. So $$p(x) = 2\,(x - 1)(x - 3)$$.

(b) $$q(x) = a\,x\,(x - 3)$$ with $$q(1) = -2a = 4$$: $$q(x) = -2\,x\,(x - 3)$$. And $$r(x) = a\,x\,(x - 1)$$ with $$r(3) = 6a = 12$$: $$r(x) = 2\,x\,(x - 1)$$.

(c) Each of the three is "switched on" at one of the places 0, 1, 3 and zero at the other two. So scale each to the value that is wanted at its own place, and add:

$$f(x) = \frac{5}{6}\,p(x) + \frac{3}{4}\,q(x) + \frac{11}{12}\,r(x)$$

At $$x = 0$$ only p is not zero, and it gives $$\frac{5}{6} \times 6 = 5$$. At 1 only q, giving $$\frac{3}{4} \times 4 = 3$$. At 3 only r, giving $$\frac{11}{12} \times 12 = 11$$. Expanded:

$$\begin{aligned} f(x) &= \frac{5}{3}\,(x^2 - 4x + 3) - \frac{3}{2}\,(x^2 - 3x) \\[4pt] &\quad {} + \frac{11}{6}\,(x^2 - x) \\[4pt] &= 2x^2 - 4x + 5 \end{aligned}$$

(d) Suppose that g is another quadratic through the three points. Then $$f - g$$ is a polynomial of degree 2 at most, and it is zero at 0, at 1 and at 3. A polynomial of degree 2 or less with three zeros would break "at most n zeros", unless it is 0 everywhere. So $$f - g = 0$$, and g is f.

**Check.** $$f(0) = 5$$. $$f(1) = 2 - 4 + 5 = 3$$. $$f(3) = 18 - 12 + 5 = 11$$.

**Answer:** (a) $$2\,(x - 1)(x - 3)$$, (b) $$-2\,x\,(x - 3)$$ and $$2\,x\,(x - 1)$$, (c) $$f(x) = 2x^2 - 4x + 5$$, (d) two different ones would differ by a quadratic with three zeros, which cannot be

</details>

## In a paper

> ... divide data D into n pieces in such a way that D is easily reconstructable from any k pieces, but even complete knowledge of k − 1 pieces reveals absolutely no information about D.

Adi Shamir, "How to Share a Secret", *Communications of the ACM*, 1979, from the first sentence of the abstract. The paper is two pages long, and its method guards secret keys in many systems today. Think of the code of a safe that five managers share so that any three of them can open it together, and no two of them can.

The method is problem 13. In the paper's notation: to share the secret D so that k pieces are needed, choose a polynomial of degree $$k - 1$$

$$q(x) = a_0 + a_1 x + \dots + a_{k-1}\,x^{k-1} \qquad \text{with } a_0 = D$$

and with the other coefficients picked at random. The pieces are the values $$D_1 = q(1)$$, $$D_2 = q(2)$$, up to $$D_n = q(n)$$. The secret is the constant term, which is the value $$q(0)$$.

Rebuild it by hand, with $$k = 3$$ and the secret $$D = 7$$. Choose $$q(x) = 7 + 3x + 2x^2$$, and hand out five pieces:

| Piece number x | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| $$q(x)$$ | 12 | 21 | 34 | 51 | 72 |

**Three pieces give the secret.** Take the pieces 1, 2 and 3. By problem 13(d) exactly one quadratic passes through three points, so it must be q, and you could find all of it as in 13(c). You only need its value at 0. Build the three quadratics that are 1 at one of the places 1, 2, 3 and 0 at the other two, and put in $$x = 0$$:

$$\begin{aligned} &\frac{(0 - 2)(0 - 3)}{(1 - 2)(1 - 3)} = 3 \\[4pt] &\frac{(0 - 1)(0 - 3)}{(2 - 1)(2 - 3)} = -3 \\[4pt] &\frac{(0 - 1)(0 - 2)}{(3 - 1)(3 - 2)} = 1 \end{aligned}$$

Scale each by its piece and add: $$3 \times 12 - 3 \times 21 + 1 \times 34 = 7$$. The secret is out.

**Two pieces give nothing.** Take the pieces 1 and 2 only. Every quadratic through $$(1, 12)$$ and $$(2, 21)$$ can be written as $$12 + 9\,(x - 1) + c\,(x - 1)(x - 2)$$ with some number c. Its value at 0 is $$12 - 9 + 2c = 3 + 2c$$. By choosing c you can make that any number you like. So for every possible secret there is a quadratic that fits the two pieces, and the two managers have learned nothing.

The whole paper stands on the sentence "a polynomial of degree n has at most n zeros", which is what made the quadratic through three points unique. One detail differs in the paper: it does its arithmetic with remainders on division by a prime number, as the RSA paper of the last lesson did. With ordinary whole numbers "no information" would not be exactly true. If the two managers above know that all the coefficients are whole numbers, then c is one too, and $$3 + 2c$$ is always odd. They have learned that the secret is odd. The arithmetic with remainders closes this gap.

## In code

Optional. Nothing later depends on it.

A polynomial is stored as the list of its coefficients. To find its value, a program does not compute the powers one by one. It uses a rearrangement that needs only one multiplication per coefficient, named after William Horner:

$$\begin{aligned} &-4s^3 + 300s^2 + 0s + 0 \\[4pt] &\quad = \big((-4s + 300)\,s + 0\big)\,s + 0 \end{aligned}$$

```python
def horner(coefficients, x):
    """The value at x. The coefficients run from the highest power down."""
    value = 0
    for c in coefficients:
        value = value * x + c
    return value


def expand(a, zeros):
    """The coefficients of a(x - r1)(x - r2)..., from the highest power down."""
    coefficients = [a]
    for r in zeros:
        longer = coefficients + [0]
        for i, c in enumerate(coefficients):
            longer[i + 1] -= r * c
        coefficients = longer
    return coefficients


if __name__ == "__main__":
    parcel = [-4, 300, 0, 0]
    print([horner(parcel, s) for s in (10, 25, 40, 50, 60, 70, 75)])
    quartic = expand(-0.25, [-3, 1, 1, 4])
    print(quartic)
    print([horner(quartic, x) for x in (-4, -2, 0, 2, 3, 5)])
```

It prints `[26000, 125000, 224000, 250000, 216000, 98000, 0]`, then `[-0.25, 0.75, 2.25, -5.75, 3.0]`, then `[-50.0, 13.5, 3.0, 2.5, 6.0, -32.0]`: the volumes of the parcel in cm³, the expanded form of Example 1, which is $$-\frac{1}{4}x^4 + \frac{3}{4}x^3 + \frac{9}{4}x^2 - \frac{23}{4}x + 3$$, and the test values of its sign chart.

Task: write `secret(pieces)`, which takes a list of pairs $$(x, q(x))$$ and returns the value at 0 of the polynomial of the lowest degree through them, as "In a paper" did by hand. Try it with three pieces, with three other pieces, and with two pieces only.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
from fractions import Fraction


def secret(pieces):
    """The value at 0 of the lowest-degree polynomial through the pieces (x, y)."""
    total = Fraction(0)
    for i, (xi, yi) in enumerate(pieces):
        weight = Fraction(1)
        for j, (xj, _) in enumerate(pieces):
            if j != i:
                weight *= Fraction(0 - xj, xi - xj)
        total += weight * yi
    return total


if __name__ == "__main__":
    print(secret([(1, 12), (2, 21), (3, 34)]))
    print(secret([(2, 21), (4, 51), (5, 72)]))
    print(secret([(1, 12), (2, 21)]))
```

It prints

```text
7
7
3
```

Any three pieces give 7. Two pieces give 3, which is the value at 0 of the *line* through them. It is a perfectly good number and it is wrong, and nothing in the output says so. That is the design: with too few pieces you do not get an error, you get a secret that is as likely as any other.

</details>
