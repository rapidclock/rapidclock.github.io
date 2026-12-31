---
title: "What a Function Is"
description: "A function is a rule that gives exactly one output for each allowed input. You learn to read and use the notation f(x), to move between the four faces of a function (words, table, graph, formula), to find its domain and range, and to tell when a formula, a table or a curve is not a function at all."
level: Beginner
time: 110 min
math: true
prereqs:
  - /math/algebra-refresher/quadratics/
next:
  - /math/functions/reading-a-graph/
---

## The problem

The leaflet of a painkiller has a table. It gives the concentration of the drug in the blood, in milligrams per litre, at some times after one tablet is swallowed.

| Time after the tablet (hours) | 0 | 1 | 2 | 3 | 4 | 6 | 8 | 12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Concentration (mg/L) | 0 | 5.6 | 8.0 | 8.4 | 7.7 | 5.5 | 3.6 | 1.4 |

Three people ask three questions.

- A nurse: "What is the concentration after 3 hours?" The table answers: 8.4 mg/L. One question, one answer.
- A pharmacist: "The drug works above 5.5 mg/L. When is the concentration 5.5?" The table says: at 6 hours. But it must also have been 5.5 a little before the first hour, on the way up. One question, two answers.
- A patient: "What is it after 24 hours?" The table has no column for 24. No answer.

{% include figure.html name="functions-leaflet" caption="The eight entries of the leaflet as points, joined by a faint line. Going up from a time, you meet one point. Going across from the concentration 5.5, you meet the entry at 6 hours, and the line once more just before 1 hour." %}

The same table, and three kinds of outcome. The reason is not the drug. In one direction, from time to concentration, the table behaves like a machine: put a time in, and exactly one concentration comes out. In the other direction it does not. And outside its eight times it says nothing at all.

Almost everything in the stages ahead is a statement about such machines. Before you can use one, three things must be clear: what goes in, what comes out, and whether each input really gives one output only.

**What exactly is a function, and what must you know about one before you may use it?**

## Building the idea

### Step 1: One input, exactly one output

A **function** is a rule that assigns to each allowed input exactly one output.

{% include figure.html name="functions-machine" caption="A function as a machine. Whatever goes in, one thing comes out, and the same input always gives the same output." %}

"Exactly one" has two halves. *At least one:* every allowed input gets an output. *At most one:* no input gets two. The leaflet passes both tests from time to concentration. From concentration to time the second fails. The blood had the concentration 5.5 twice, at 6 hours and at a moment before the first hour, so the input 5.5 would get two outputs. (The table lists only one of the two moments. It is a sample of what happens in the blood, and a sample can hide a second answer.)

Two different inputs may share an output. That is allowed, and it is why the pharmacist's question had two answers. What is forbidden is one input with two outputs.

The notation: a function gets a name, often f, g or h. If x is an input, the output is written $$f(x)$$, read "f of x".

| Written | Meaning |
| --- | --- |
| f | the rule, the whole machine |
| x | an input, also called the **argument** |
| $$f(x)$$ | the output for the input x, also called the **value** of f at x |
| $$f(3) = 8.4$$ | "the input 3 gives the output 8.4" |

The brackets do not mean multiplication. $$f(3)$$ is not "f times 3". After a function name, brackets always mean "put this in".

If c is the name of the leaflet's function, then $$c(3) = 8.4$$ and $$c(6) = 5.5$$, and $$c(24)$$ is not defined.

### Step 2: A function is not the same thing as a formula

The leaflet has no formula, and it is a perfectly good function. A function can show itself in four ways.

| Face | Example: the area of a square with side s | Good for |
| --- | --- | --- |
| words | "the side multiplied by itself" | saying what it means |
| table | s: 1, 2, 3, 4. Area: 1, 4, 9, 16 | exact values at a few inputs |
| graph | a curve through (1, 1), (2, 4), (3, 9), ... | seeing the whole behaviour at a glance |
| formula | $$A(s) = s^2$$ | computing any value, and doing algebra |

They are four descriptions of one thing. Much of the skill of this stage is moving from one face to another: reading values off a graph, building a formula from words, sketching a graph from a formula.

The letters are free. $$A(s) = s^2$$, $$f(x) = x^2$$ and $$g(t) = t^2$$ are the same rule: "square the input". The letter inside the brackets is a placeholder, and any other letter does the same job.

### Step 3: Putting something in means replacing every x

To find $$f(\text{something})$$, replace every x in the formula by that something, **in brackets**.

Take $$f(x) = x^2 - 3x$$.

$$
\begin{aligned}
f(4) &= (4)^2 - 3\,(4) = 16 - 12 = 4 \\[4pt]
f(-2) &= (-2)^2 - 3\,(-2) = 4 + 6 = 10 \\[4pt]
f(a + 1) &= (a + 1)^2 - 3\,(a + 1) = a^2 + 2a + 1 - 3a - 3 = a^2 - a - 2
\end{aligned}
$$

The brackets are what keep $$(-2)^2$$ from turning into $$-2^2$$, and $$-3\,(a + 1)$$ from turning into $$-3a + 1$$.

One temptation must be named at once. $$f(a + 1)$$ is **not** $$f(a) + f(1)$$. Test it: $$f(1) = -2$$, so $$f(a) + f(1) = a^2 - 3a - 2$$, which is something else than $$a^2 - a - 2$$. A function is a machine, and not a number that multiplies. Feeding it a sum is not the same as feeding it the parts and adding the results.

### Step 4: The domain, what may go in

The **domain** of a function is the set of its allowed inputs. A function is not fully given until its domain is. Two things limit it.

**The rule itself.** Some inputs break a formula.

| The formula contains | So the input must satisfy | Example |
| --- | --- | --- |
| a division | the bottom is not 0 | $$\frac{1}{x - 4}$$ needs $$x \neq 4$$ |
| a square root | what is under the root is at least 0 | $$\sqrt{2x + 6}$$ needs $$x \ge -3$$ |
| a root in the bottom | what is under the root is greater than 0 | $$\frac{1}{\sqrt{x}}$$ needs $$x > 0$$ |

**The situation.** The area formula $$A(s) = s^2$$ accepts $$s = -3$$ without complaint and returns 9. But no square has a side of −3. In the situation, the domain is $$s > 0$$. The formula does not know what it is a formula of. You do.

When a text gives a formula and no domain, the convention is: the domain is the set of all real numbers for which the formula works. That is called the **natural domain**. When the function describes a situation, the situation can make the domain smaller, never larger.

For the leaflet, the domain is the set of eight times $$\{0, 1, 2, 3, 4, 6, 8, 12\}$$. That is why the patient got no answer.

### Step 5: The range, what can come out

The **range** of a function is the set of all outputs that actually occur.

For the leaflet it is the set of the eight concentrations. For $$A(s) = s^2$$ with $$s > 0$$ it is all positive numbers. For $$f(x) = x^2$$ on all real numbers it is $$[0, \infty)$$: every number from 0 on is the square of something, and no negative number is.

Two ways to find a range:

- **From the graph:** the range is the shadow that the graph throws on the y-axis.
- **By solving:** y is in the range if the equation $$y = f(x)$$ has a solution x in the domain. For $$f(x) = \frac{1}{x}$$: $$y = \frac{1}{x}$$ gives $$x = \frac{1}{y}$$, which works for every y except 0. The range is all real numbers except 0.

The domain is chosen. The range is a consequence. Change the domain and the range follows.

### Step 6: The graph, and the vertical line test

The **graph** of f is the set of all points $$(x, f(x))$$, one for each x in the domain. The input is read on the horizontal axis, and the output on the vertical axis.

"Exactly one output for each input" has a picture. Above each x of the domain there is exactly one point of the graph. So:

> **The vertical line test.** A curve is the graph of a function of x exactly when no vertical line meets it more than once.

{% include figure.html name="functions-vertical-line" caption="Left: every vertical line meets the curve once, so the height is a function of x. Right: the line at x = 4 meets the curve at y = 2 and at y = −2. This curve is not the graph of a function of x." %}

The curve on the right is $$x = y^2$$. For the input $$x = 4$$ it offers two outputs, 2 and −2. It is still a useful curve. It is just not a function of x. Read the other way, with y as the input, it is one: each y gives exactly one x.

So "is it a function?" is not a complete question. The complete question names the input: is y a function **of x**? Is time a function **of concentration**?

### Step 7: How papers write it

A paper introduces a function with its sets:

$$f : A \to B$$

Read: "f is a function from A to B". A is the domain. B is a set in which the outputs lie, called the **codomain**. The range is the part of B that is really reached, and it may be smaller than B. For $$f : \mathbb{R} \to \mathbb{R}$$ with $$f(x) = x^2$$, the codomain is all of $$\mathbb{R}$$ and the range is only $$[0, \infty)$$.

The rule can be written with a barred arrow: $$x \mapsto x^2$$, read "x is sent to x squared".

Inputs and outputs need not be single numbers.

| Written | A function that takes | and returns |
| --- | --- | --- |
| $$f : \mathbb{R} \to \mathbb{R}$$ | a real number | a real number |
| $$f : \mathbb{R}^2 \to \mathbb{R}$$, $$f(x, y)$$ | a pair of numbers | a number |
| $$f : \mathbb{R}^n \to \mathbb{R}^m$$ | a list of n numbers | a list of m numbers |
| $$a : \mathbb{N} \to \mathbb{R}$$, written $$a_n$$ | a position 1, 2, 3, ... | a number: this is a sequence |
| length : words $$\to \mathbb{N}_0$$ | a word | its number of letters |

Many functions also carry **parameters**: numbers that are fixed while x varies, and that select one function out of a family. In $$f(x) = mx + b$$, x is the input, and m and b are parameters. Papers write $$f(x; m, b)$$ or $$f_\theta(x)$$ to keep the two kinds of letters apart: the input before the semicolon, the parameters after it or in the subscript.

### Step 8: When are two functions the same?

Two functions are **equal** if they have the same domain and give the same output for every input in it.

So $$f(x) = \frac{x^2 - 1}{x - 1}$$ and $$g(x) = x + 1$$ are **not** equal, although $$\frac{x^2 - 1}{x - 1} = \frac{(x - 1)(x + 1)}{x - 1}$$ cancels to $$x + 1$$. The cancelling is valid only for $$x \neq 1$$. The function g accepts 1 and returns 2. The function f does not accept 1. Where both are defined they agree, and their domains differ by one point. Example 3 shows that this one point can matter.

## Why it works

Why does the definition insist on *exactly one* output?

Because that is what lets you calculate with a function. If each input has one output, then

$$\text{if } a = b, \text{ then } f(a) = f(b)$$

Equal inputs give equal outputs. Every "do the same to both sides" of [lesson 1.4](/math/algebra-refresher/equations-and-formulas/) is this sentence with a particular f: add 5 to both sides (f is "add 5"), square both sides (f is "square"). With a rule that gave two outputs for one input, "do the same to both sides" would not even make sense: which of the two outputs on the left, and which on the right?

The converse is another matter. From $$f(a) = f(b)$$ you may **not** conclude $$a = b$$: two inputs may share an output. $$(-3)^2 = 3^2$$, and −3 is not 3. That is the one-way step that brought false solutions into equations in [lesson 2.3](/math/reading-and-reasoning/statements/), and it is the pharmacist's two answers. Functions for which the converse does hold are special, and [lesson 3.5](/math/functions/inverse-functions/) is about them.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** A function is a rule with one output for each allowed input. Before using one, ask three things: what may go in (the domain), what can come out (the range), and which way round you are reading it. To evaluate, replace every x, in brackets. A formula without its domain is half a function.
</div>

## Worked by hand

### Example 1: Putting things in

Let $$f(x) = x^2 - 3x$$. Find $$f(2x)$$, $$f(x + h)$$, and simplify $$\dfrac{f(x + h) - f(x)}{h}$$ for $$h \neq 0$$.

**Asked.** Three expressions. The last one is the change in the output, divided by the change h in the input.

**Plan.** Replace every x by the new input, in brackets. Then expand, with the tools of [lesson 1.3](/math/algebra-refresher/expressions/).

**Work.**

$$f(2x) = (2x)^2 - 3\,(2x) = 4x^2 - 6x$$

$$\begin{aligned} f(x + h) &= (x + h)^2 - 3\,(x + h) \\[4pt] &= x^2 + 2xh + h^2 - 3x - 3h \end{aligned}$$

For the quotient, subtract $$f(x) = x^2 - 3x$$ first. The terms without h cancel:

$$\begin{aligned} f(x + h) - f(x) &= 2xh + h^2 - 3h \\[4pt] &= h\,(2x + h - 3) \end{aligned}$$

Divide by h, which is allowed because $$h \neq 0$$:

$$\frac{f(x + h) - f(x)}{h} = 2x + h - 3$$

**Close.** *Check with numbers:* take $$x = 4$$ and $$h = 1$$. Directly: $$f(5) = 25 - 15 = 10$$ and $$f(4) = 4$$, so the quotient is $$\frac{10 - 4}{1} = 6$$. The formula: $$2 \times 4 + 1 - 3 = 6$$. *Check $$f(2x)$$:* at $$x = 1$$ it gives $$4 - 6 = -2$$, and $$f(2) = 4 - 6 = -2$$.

$$f(2x) = 4x^2 - 6x$$, and the quotient is $$2x + h - 3$$.

The quotient says how fast the output changes when the input moves from x to $$x + h$$. It is the central expression of Stage 8, where h is made smaller and smaller. The algebra is all here already.

### Example 2: From words to a function

Some friends rent a minibus for a day trip. The bus costs 240 in total, and the entrance to the park costs 15 a head. The bus has 8 seats. Write the cost per person as a function of the number of people, and give its domain and its range. Then decide: can the cost per person be exactly 75? Exactly 50?

**Asked.** A formula $$c(n)$$, the set of allowed n, the set of possible costs, and two yes-or-no questions about that set.

**Plan.** The input is the number of people, n. The bus is shared, and the entrance is not. The domain comes from the situation and not from the formula.

<details class="check" markdown="1">
<summary>Your move: the formula and its domain. Then open.</summary>

Each person pays a share $$\frac{240}{n}$$ of the bus, and 15 for the entrance:

$$c(n) = \frac{240}{n} + 15$$

The formula works for every real number except 0. The situation allows only whole numbers of people, at least 1 and at most 8. So the domain is $$\{1, 2, 3, 4, 5, 6, 7, 8\}$$.

</details>

<details class="check" markdown="1">
<summary>Your move: the range. Then open.</summary>

The domain has eight elements, so list the outputs.

| n | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $$c(n)$$ | 255 | 135 | 95 | 75 | 63 | 55 | 49.29 | 45 |

The range is the set of these eight numbers. (The value for 7 is $$\frac{240}{7} + 15 \approx 49.29$$.)

</details>

<details class="check" markdown="1">
<summary>Your move: 75, and 50. Then open.</summary>

75 is in the range: $$c(4) = 75$$.

50 is not. Solving $$\frac{240}{n} + 15 = 50$$ gives $$n = \frac{240}{35} \approx 6.86$$, and that is not in the domain. With 6 people each pays 55, with 7 each pays 49.29, and nothing in between can happen.

</details>

**Close.** *Size:* more people, lower cost per head, and never below 15, the entrance. The table agrees. *Check one value backwards:* 4 people pay $$4 \times 75 = 300 = 240 + 4 \times 15$$.

The function is $$c(n) = \frac{240}{n} + 15$$ on the domain 1 to 8. A cost of 75 is possible, and a cost of 50 is not. The graph of this function is eight separate points, and not a curve: there is no "6.86 people" between them.

### Example 3: The answer that simplifying invented

A stone is dropped from a high bridge. After t seconds it has fallen about $$d(t) = 5t^2$$ metres. Its average speed over the first t seconds is distance divided by time:

$$v(t) = \frac{5t^2}{t}$$

A student simplifies this to $$v(t) = 5t$$ and reports: "The average speed over the first 0 seconds is $$v(0) = 0$$ metres per second." Is that right?

Here is the plan. Work it before you open the solution.

**Plan.** Find the domain of v **before** simplifying. Then ask whether the simplified formula has the same domain, and whether the question about $$t = 0$$ means anything in the situation.

<details class="check" markdown="1">
<summary>Solution</summary>

**Asked.** Whether $$v(0)$$ exists, and what the simplified formula may be used for.

**The domain first.** $$v(t) = \frac{5t^2}{t}$$ has t in the bottom. It needs $$t \neq 0$$. In the situation t is a time after the start, so the domain is $$t > 0$$.

**The simplification.** For every t in the domain, $$\frac{5t^2}{t} = 5t$$, because cancelling t is dividing top and bottom by a number that is not 0. So

$$v(t) = 5t \quad \text{for } t > 0$$

The formula $$5t$$ on its own would accept $$t = 0$$. The function v does not. At $$t = 0$$ the original expression is $$\frac{0}{0}$$, which is not a number.

**The situation agrees.** An average speed is a distance divided by the time that it took. Over 0 seconds the stone falls 0 metres, and "0 metres in 0 seconds" does not describe any speed. The question has no answer. It was not a question about the stone at all.

**The wrong turn** is to simplify first and to read the domain off the simplified formula. Simplifying can only be trusted on the domain that the function had before. *How to notice:* put the input into the **original** formula. If that fails, the simplified formula has no right to answer.

**What can be said.** For small times the average speed is small: $$v(0.1) = 0.5$$ and $$v(0.01) = 0.05$$ metres per second. The values come as close to 0 as you like. "Comes close to" is a different statement from "is equal to at 0", and Stage 8 builds calculus on exactly that difference.

**Check.** A value inside the domain, both ways: $$v(2) = \frac{5 \times 4}{2} = 10$$, and $$5 \times 2 = 10$$.

**Answer:** no. $$v(0)$$ does not exist. $$v(t) = 5t$$ holds for $$t > 0$$ only.

</details>

## What people get wrong

- **$$f(x)$$ read as "f times x".** After a function name, brackets mean "put in". *How to notice:* is f a number, or a rule that was defined with an x?
- **$$f(a + b) = f(a) + f(b)$$.** True for $$f(x) = kx$$, and false for almost everything else. *How to notice:* test with $$a = b = 1$$.
- **Brackets left out when putting in.** $$f(-2)$$ for $$f(x) = x^2$$ is $$(-2)^2 = 4$$, and not $$-2^2 = -4$$.
- **"A function is a formula."** A table, a graph and a description in words are functions too, and one formula with two domains is two functions.
- **The domain read off the simplified formula.** Example 3. Find the domain first.
- **A formula trusted outside its situation.** A formula returns numbers for inputs that mean nothing: a negative side length, a time before the start.
- **Range confused with codomain.** $$f : \mathbb{R} \to \mathbb{R}$$ says where the outputs live. It does not say that every real number is an output.
- **"Two inputs with the same output: so it is not a function."** That is allowed. One input with two outputs is what is forbidden.

## Your turn

Before each problem, say what the input is and what the output is.

### Warm-up

**1.** Let $$g(t) = 3t^2 - 2t + 1$$. Find (a) $$g(0)$$ (b) $$g(-1)$$ (c) $$g\!\left(\tfrac{1}{2}\right)$$ (d) $$g(2a)$$ (e) $$g(a + h)$$.

<details class="check" markdown="1">
<summary>Solution</summary>

Replace every t, in brackets.

(a) $$g(0) = 0 - 0 + 1 = 1$$

(b) $$g(-1) = 3\,(-1)^2 - 2\,(-1) + 1 = 3 + 2 + 1 = 6$$

(c) $$g\!\left(\tfrac{1}{2}\right) = 3 \cdot \tfrac{1}{4} - 1 + 1 = \tfrac{3}{4}$$

(d) $$g(2a) = 3\,(2a)^2 - 2\,(2a) + 1 = 12a^2 - 4a + 1$$

(e) $$g(a + h) = 3\,(a + h)^2 - 2\,(a + h) + 1 = 3a^2 + 6ah + 3h^2 - 2a - 2h + 1$$

**Check.** (d) at $$a = 1$$: $$12 - 4 + 1 = 9$$, and $$g(2) = 12 - 4 + 1 = 9$$. (e) at $$a = 1$$, $$h = 1$$: $$3 + 6 + 3 - 2 - 2 + 1 = 9$$, also $$g(2)$$.

**Answer:** 1, 6, $$\frac{3}{4}$$, $$12a^2 - 4a + 1$$, and $$3a^2 + 6ah + 3h^2 - 2a - 2h + 1$$.

</details>

**2.** Each table lists pairs (input, output). Which tables are functions?
(a) (1, 4), (2, 4), (3, 4)
(b) (1, 4), (1, 5), (2, 6)
(c) (−2, 4), (2, 4), (0, 0)
(d) (5, 1), (6, 2), (5, 1)

<details class="check" markdown="1">
<summary>Solution</summary>

Look for an input that appears with two different outputs.

(a) A function. Three inputs share the output 4, which is allowed. It is a constant function.

(b) Not a function. The input 1 has the outputs 4 and 5.

(c) A function. −2 and 2 share an output.

(d) A function. The pair (5, 1) is written twice, but it is the same pair: the input 5 has only the output 1.

**Answer:** (a), (c) and (d) are functions. (b) is not.

</details>

**3.** Find the natural domain of each formula. Write it as an interval or a union of intervals.
(a) $$\dfrac{1}{x - 4}$$ (b) $$\sqrt{2x + 6}$$ (c) $$\dfrac{1}{\sqrt{x}}$$ (d) $$\dfrac{x + 1}{x^2 - 9}$$ (e) $$\sqrt{9 - x^2}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The bottom must not be 0: $$x \neq 4$$. Domain $$(-\infty, 4) \cup (4, \infty)$$.

(b) $$2x + 6 \ge 0$$, so $$x \ge -3$$. Domain $$[-3, \infty)$$.

(c) A root in the bottom: $$x > 0$$. Domain $$(0, \infty)$$.

(d) $$x^2 - 9 = 0$$ for $$x = 3$$ and $$x = -3$$. Domain $$(-\infty, -3) \cup (-3, 3) \cup (3, \infty)$$. The top plays no part: a top of 0 is fine.

(e) $$9 - x^2 \ge 0$$, so $$x^2 \le 9$$, so $$-3 \le x \le 3$$. Domain $$[-3, 3]$$.

**Check.** Test an end point and a point outside. (b) at −3: $$\sqrt{0} = 0$$, fine. At −4: $$\sqrt{-2}$$, not a real number. (e) at 3: $$\sqrt{0}$$, fine. At 4: $$\sqrt{-7}$$.

**Answer:** as above.

</details>

**4.** Find the range. (a) $$f(x) = x^2 + 3$$ on all real numbers (b) $$g(x) = 5 - \lvert x \rvert$$ on all real numbers (c) $$k(x) = 2x - 1$$ on the domain $$[0, 4]$$ (d) $$k(x) = 2x - 1$$ on the domain $$\{0, 1, 2\}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$x^2$$ takes every value from 0 on, so $$x^2 + 3$$ takes every value from 3 on. Range $$[3, \infty)$$.

(b) $$\lvert x \rvert$$ takes every value from 0 on, so $$5 - \lvert x \rvert$$ takes every value from 5 down. Range $$(-\infty, 5]$$.

(c) A line that rises. At the left end $$k(0) = -1$$, at the right end $$k(4) = 7$$, and every value in between is reached. Range $$[-1, 7]$$.

(d) Three inputs, three outputs: $$\{-1, 1, 3\}$$.

**Check.** (a) by solving: $$y = x^2 + 3$$ gives $$x^2 = y - 3$$, which has a solution exactly when $$y \ge 3$$.

**Answer:** $$[3, \infty)$$, $$(-\infty, 5]$$, $$[-1, 7]$$ and $$\{-1, 1, 3\}$$. (c) and (d) have the same formula and different ranges, because the domains differ.

</details>

**5.** Which of the four curves are graphs of a function of x?

{% include figure.html name="functions-which-graphs" caption="Four curves, A to D." %}

<details class="check" markdown="1">
<summary>Solution</summary>

Move a vertical line across each picture.

A: a wave. Every vertical line meets it once. A function.

B: a circle. A vertical line through the middle meets it twice. Not a function.

C: a V shape. Every vertical line meets it once, also at the corner. A function. A graph may have a corner.

D: a parabola lying on its side. Vertical lines to the right of its tip meet it twice. Not a function of x.

**Answer:** A and C are graphs of functions of x. B and D are not.

</details>

**6.** For each function, test whether $$f(a + b) = f(a) + f(b)$$ holds for all a and b. (a) $$f(x) = 3x$$ (b) $$f(x) = x^2 + 1$$ (c) $$f(x) = 3x + 2$$ (d) $$f(x) = \dfrac{1}{x}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$f(a + b) = 3\,(a + b) = 3a + 3b = f(a) + f(b)$$. It holds for all a and b. That is a proof, and not a test.

(b) $$a = b = 1$$: $$f(2) = 5$$, and $$f(1) + f(1) = 2 + 2 = 4$$. Fails.

(c) $$a = b = 1$$: $$f(2) = 8$$, and $$f(1) + f(1) = 5 + 5 = 10$$. Fails. The "+ 2" is counted twice on the right.

(d) $$a = b = 1$$: $$f(2) = \frac{1}{2}$$, and $$f(1) + f(1) = 2$$. Fails.

**Answer:** only (a). The rule "f of a sum is the sum of the f's" holds for $$f(x) = kx$$ and for almost nothing else. Even a straight line that does not pass through the origin breaks it.

</details>

### In the wild

**7.** A print shop charges 35 for setting up the machine and 0.12 for each leaflet. Leaflets are sold in packs of 100, and an order has at least 100 and at most 5,000 leaflets. (a) Write the cost as a function $$C(n)$$ of the number n of leaflets, with its domain. (b) Find the smallest and the largest value in the range. (c) What is $$C(250)$$? (d) A customer has 400 to spend. How many leaflets can she order?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$C(n) = 35 + 0.12\,n$$. The domain is $$\{100, 200, 300, \dots, 5000\}$$: fifty possible orders.

(b) The cost rises with n. Smallest: $$C(100) = 35 + 12 = 47$$. Largest: $$C(5000) = 35 + 600 = 635$$.

(c) Not defined. 250 is not in the domain: the shop does not sell half packs. The formula would say 65, but that is a price for an order that cannot be placed.

(d) $$35 + 0.12\,n \le 400$$ gives $$n \le \frac{365}{0.12} \approx 3041.7$$. The largest n in the domain that is not above this is 3,000.

**Check.** $$C(3000) = 35 + 360 = 395 \le 400$$, and $$C(3100) = 35 + 372 = 407 > 400$$.

**Answer:** (a) $$C(n) = 35 + 0.12\,n$$ for n = 100, 200, ..., 5000. (b) 47 and 635. (c) Not defined. (d) 3,000 leaflets, for 395.

</details>

**8.** A tide table gives the height h of the water in a harbour, in metres, at some times t in hours after midnight.

| t | 0 | 2 | 4 | 6 | 8 | 10 | 12 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| h | 1.2 | 2.6 | 3.9 | 4.1 | 2.9 | 1.5 | 1.1 |

(a) What is $$h(4)$$? (b) Solve $$h(t) = 2.9$$ as well as the table allows. (c) Think of the water in the harbour, and not only of the seven entries. Is the time t a function of the height h? (d) A ship needs at least 2.6 m of water. Between which times is it safe, as far as the table shows?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$h(4) = 3.9$$ m.

(b) The table shows $$h(8) = 2.9$$. The water was also at 2.9 m on the way up, between 2 and 4 o'clock, where it rose from 2.6 to 3.9. If it rose steadily, it reached 2.9 after $$\frac{2.9 - 2.6}{3.9 - 2.6} = \frac{0.3}{1.3} \approx 0.23$$ of those two hours: at about $$t \approx 2.5$$. That second answer is an estimate between two entries, and not an entry.

(c) No. By (b), the water has the height 2.9 at two times. One input with two outputs. If you tested only the seven entries, you found no height twice, and that is correct too: the bare table, read backwards, is a function. It does not show the second time, because nobody measured at that moment.

(d) The water is at 2.6 m at $$t = 2$$ and rising. On the way down it is 2.9 at $$t = 8$$ and 1.5 at $$t = 10$$, so it passes 2.6 between 8 and 10: with a steady fall after $$\frac{2.9 - 2.6}{2.9 - 1.5} = \frac{0.3}{1.4} \approx 0.21$$ of the two hours, at about $$t \approx 8.4$$. Safe from 2 o'clock to roughly 8:25.

**Check.** At the entries inside that window, $$t = 4$$, 6 and 8, the heights 3.9, 4.1 and 2.9 are all at least 2.6.

**Answer:** (a) 3.9 m. (b) $$t = 8$$, and about $$t \approx 2.5$$. (c) No. (d) From 2:00 to about 8:25, the second time being an estimate.

</details>

**9.** The body-mass index is a function of two variables: $$B(m, h) = \dfrac{m}{h^2}$$, with the mass m in kilograms and the height h in metres. (a) Find $$B(70, 1.75)$$. (b) For a person of height 1.75 m, B becomes a function of m alone. Write its formula. What kind of function is it? (c) At which mass does that person reach $$B = 25$$?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$B(70, 1.75) = \frac{70}{1.75^2} = \frac{70}{3.0625} \approx 22.9$$.

(b) With h fixed at 1.75: $$B(m) = \frac{m}{3.0625} \approx 0.3265\,m$$. A straight line through the origin. The height has become a parameter.

(c) $$\frac{m}{3.0625} = 25$$ gives $$m = 25 \times 3.0625 \approx 76.6$$ kg.

**Check.** (c) backwards: $$\frac{76.6}{3.0625} \approx 25.0$$. Units: kilograms divided by square metres, the unit of B.

**Answer:** (a) about 22.9. (b) $$B(m) \approx 0.3265\,m$$, a proportional function. (c) About 76.6 kg.

</details>

**10.** Are f and g the same function? (a) $$f(x) = \sqrt{x^2}$$ and $$g(x) = \lvert x \rvert$$ (b) $$f(x) = \dfrac{x^2 - 9}{x - 3}$$ and $$g(x) = x + 3$$ (c) $$f(x) = (\sqrt{x})^2$$ and $$g(x) = x$$ (d) $$f(t) = t^2 + 1$$ and $$g(x) = x^2 + 1$$

<details class="check" markdown="1">
<summary>Solution</summary>

Compare the domains first, and then the values.

(a) The same. Both accept every real number, and $$\sqrt{x^2} = \lvert x \rvert$$ for all of them ([lesson 1.5](/math/algebra-refresher/inequalities-and-absolute-value/)).

(b) Not the same. f does not accept 3, and g does. For every other x they agree.

(c) Not the same. f accepts only $$x \ge 0$$, because the root is taken first. g accepts every real number.

(d) The same. Both say "square the input and add 1", on all real numbers. The name of the placeholder does not matter.

**Check.** (c) at $$x = -4$$: $$g(-4) = -4$$, and $$f(-4)$$ would need $$\sqrt{-4}$$.

**Answer:** (a) and (d) are the same function. (b) and (c) are not, because the domains differ.

</details>

### Stretch

**11.** Let $$f(x) = \dfrac{1}{x}$$. (a) Simplify $$\dfrac{f(x + h) - f(x)}{h}$$ for $$h \neq 0$$. (b) Evaluate it for $$x = 2$$ and $$h = 0.1$$. (c) For positive x and h, is the result positive or negative, and what does the sign say about f?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Put the difference on a common bottom first:

$$\begin{aligned} f(x + h) - f(x) &= \frac{1}{x + h} - \frac{1}{x} \\[4pt] &= \frac{x - (x + h)}{x\,(x + h)} \\[4pt] &= \frac{-h}{x\,(x + h)} \end{aligned}$$

Divide by h:

$$\frac{f(x + h) - f(x)}{h} = \frac{-1}{x\,(x + h)}$$

(b) $$\frac{-1}{2 \times 2.1} = -\frac{1}{4.2} \approx -0.238$$.

(c) Negative, for positive x and h. A step to the right makes the output smaller: $$\frac{1}{x}$$ falls. The condition matters. From $$x = -1$$ with $$h = 2$$ the step jumps over 0, where f is not defined, and the quotient is $$\frac{-1}{(-1) \times 1} = 1$$, which is positive.

**Check.** (b) directly: $$f(2.1) \approx 0.47619$$ and $$f(2) = 0.5$$. The difference is −0.02381, and divided by 0.1 it is −0.2381.

**Answer:** (a) $$\dfrac{-1}{x\,(x + h)}$$. (b) About −0.238. (c) Negative: the function falls there.

</details>

**12.** A student has to find $$f(x + 2)$$ for $$f(x) = x^2 - 4x$$ and writes: "$$f(x + 2) = x^2 - 4x + 2$$." (a) What did the student do? (b) Find the correct result. (c) Give a value of x that exposes the mistake.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The student added 2 to the output. That is $$f(x) + 2$$. The task asks for 2 to be added to the input.

(b) Replace every x by $$(x + 2)$$:

$$\begin{aligned} f(x + 2) &= (x + 2)^2 - 4\,(x + 2) \\[4pt] &= x^2 + 4x + 4 - 4x - 8 \\[4pt] &= x^2 - 4 \end{aligned}$$

(c) $$x = 0$$: the true value is $$f(2) = 4 - 8 = -4$$. The student's formula gives $$0 - 0 + 2 = 2$$.

**Check.** The correct result at $$x = 1$$: $$1 - 4 = -3$$, and $$f(3) = 9 - 12 = -3$$.

**Answer:** (b) $$f(x + 2) = x^2 - 4$$. The student computed $$f(x) + 2$$.

</details>

**13.** In each case, is y a function of x? If something is missing to decide, say what.
(a) $$x = y^2$$
(b) $$y = x^3$$
(c) x is a person, and y is the mother who gave birth to x.
(d) x is a person, and y is a child of x.
(e) x is a real number, and y is an integer with $$y \le x$$.
(f) x is a real number, and y is the largest integer with $$y \le x$$.
(g) x is a town, and y is its postal code.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) No. $$x = 4$$ allows $$y = 2$$ and $$y = -2$$.

(b) Yes. Each x has one cube.

(c) Yes. Each person has exactly one.

(d) No. A person may have several children, or none: both halves of "exactly one" can fail.

(e) No. For $$x = 2.5$$ there are many: 2, 1, 0, −1, ...

(f) Yes. Among those integers one is the largest: for 2.5 it is 2, for −2.5 it is −3. This function is called the floor of x, and [lesson 3.8](/math/functions/functions-in-pieces/) is about it.

(g) It cannot be decided without knowing the country. Where each town has one code, yes. Where large towns have several codes, no. The question needs to say how codes are given out.

**Answer:** yes for (b), (c) and (f). No for (a), (d) and (e). (g) depends on information that is not given.

</details>

## In a paper

> $$\mathbf{y} = \mathcal{F}(\mathbf{x}, \{W_i\}) + \mathbf{x}$$

Kaiming He, Xiangyu Zhang, Shaoqing Ren and Jian Sun, "Deep Residual Learning for Image Recognition", 2015, equation (1), in the paper's notation. The paper introduced the "residual" building block that made very deep neural networks trainable.

Everything in the line is function notation.

- **$$\mathbf{x}$$ and $$\mathbf{y}$$** are the input and the output of one block. The bold letters say that each is a list of numbers and not a single one.
- **$$\mathcal{F}$$** is a function with two kinds of arguments. Before the comma stands the input $$\mathbf{x}$$. After it stands $$\{W_i\}$$, a set of weights: the parameters. Training changes the weights. Using the trained network changes only $$\mathbf{x}$$. It is the split of Step 7.
- **"$$+\ \mathbf{x}$$"** adds the input back to the output of $$\mathcal{F}$$. So the block as a whole is the function $$\mathbf{x} \mapsto \mathcal{F}(\mathbf{x}) + \mathbf{x}$$.

Rebuild it with single numbers. Suppose a block has one weight w and $$\mathcal{F}(x, w) = w \cdot x$$. Then the block computes

$$y = w x + x$$

With $$w = 0.5$$ and the input $$x = 4$$: $$y = 2 + 4 = 6$$. Now set $$w = 0$$: then $$y = 0 + x = x$$ for every input. The block hands its input through unchanged. It has become the **identity function**, $$x \mapsto x$$.

That is the point of the design. A block of this shape can do nothing at all simply by having all its weights at 0, and a block that does nothing cannot make a network worse. The name says what $$\mathcal{F}$$ has to learn: only the *residual*, the difference $$y - x$$ between what should come out and what went in.

## In code

Optional. Nothing later depends on it.

A table is a function with a finite domain, and a Python dictionary is a table. An input outside the domain is an error, as it should be.

```python
def is_function(pairs):
    """True if no input appears with two different outputs."""
    seen = {}
    for x, y in pairs:
        if x in seen and seen[x] != y:
            return False
        seen[x] = y
    return True


if __name__ == "__main__":
    leaflet = {0: 0, 1: 5.6, 2: 8.0, 3: 8.4, 4: 7.7, 6: 5.5, 8: 3.6, 12: 1.4}
    print(leaflet[3])
    print(24 in leaflet)
    print(is_function(leaflet.items()))
    print(is_function((c, t) for t, c in leaflet.items()))
    print(is_function([(5.6, 1), (5.5, 0.98), (5.5, 6)]))
```

It prints `8.4`, `False`, `True`, `True` and `False`. The fourth line is a surprise: read backwards, the eight entries of the table *are* a function, because no concentration appears twice among them. The fifth line adds the pharmacist's missing entry, and then the backward reading fails.

Task: write `domain_and_range(f, inputs)` that returns the inputs on which a Python function f works, and the set of its outputs there. Try it with `lambda x: 240 / x + 15` on the whole numbers from 0 to 8.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
def domain_and_range(f, inputs):
    domain, outputs = [], set()
    for x in inputs:
        try:
            y = f(x)
        except (ZeroDivisionError, ValueError):
            continue
        domain.append(x)
        outputs.add(round(y, 2))
    return domain, sorted(outputs)


if __name__ == "__main__":
    print(domain_and_range(lambda x: 240 / x + 15, range(0, 9)))
```

It prints `([1, 2, 3, 4, 5, 6, 7, 8], [45.0, 49.29, 55.0, 63.0, 75.0, 95.0, 135.0, 255.0])`: the domain and the range of Example 2. The input 0 is dropped, because the formula fails there.

A program can find where a formula breaks. It cannot know that 2.5 people make no sense. That half of the domain is still yours.

</details>
