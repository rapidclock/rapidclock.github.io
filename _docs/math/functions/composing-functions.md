---
title: "Composing Functions"
description: "Most quantities depend on other quantities through a chain of steps. You learn to build a chain f(g(x)) from tables, graphs and formulas, to see why the order of the links matters, to find the inputs on which a chain works at all, and to take a complicated formula apart into simple links."
level: Beginner
time: 110 min
math: true
prereqs:
  - /math/functions/transformations/
next:
  - /math/functions/inverse-functions/
---

## The problem

A shop has a sale: 25% off everything. A customer also holds a voucher: 20 off any purchase. She takes a coat that costs 80 to the till.

The cashier takes the voucher first and then the percentage:

$$80 - 20 = 60, \qquad 60 \times 0.75 = 45$$

The customer protests. She wants the percentage first and then the voucher:

$$80 \times 0.75 = 60, \qquad 60 - 20 = 40$$

Same coat, same sale, same voucher, and two prices. Neither of them has made a mistake in the arithmetic. They have built two different functions out of the same two parts.

{% include figure.html name="chain-till" caption="Two machines, connected in two orders. The same input comes out as 45 or as 40." %}

Almost nothing in science is computed in one step. The dose depends on the weight of the patient, and the effect depends on the dose. The area of a spill depends on its radius, and the radius depends on the time. A neural network is a chain of a hundred simple functions. Every one of these is built like the price at the till: the output of one function is the input of the next.

**How do you chain functions, why does the order matter, and what can go wrong where two links join?**

## Building the idea

### Step 1: The output of one is the input of the next

Give the two parts names. The voucher is the function $$v(p) = p - 20$$, and the sale is the function $$s(p) = 0.75\,p$$.

The cashier applies v first and puts the result into s. In symbols:

$$s(v(80)) = s(60) = 45$$

Read $$s(v(80))$$ from the inside out, exactly like nested brackets in arithmetic: first $$v(80)$$, and then s of whatever that is. The customer wants

$$v(s(80)) = v(60) = 40$$

Building a new function in this way is called **composing**. The function "first g, then f" is the **composition** of f and g, and its rule is

$$x \ \longmapsto\ f(g(x))$$

{% include figure.html name="chain-machines" caption="A chain of two links. Each arrow is a place where something can go wrong: what arrives must be an allowed input of the next machine." %}

In $$f(g(x))$$ the function g is the **inner** function and f is the **outer** one. The inner function acts first, although it is written second.

### Step 2: The order matters

Put a general price p through both chains.

$$\begin{aligned} \text{cashier: } & s(v(p)) = 0.75\,(p - 20) = 0.75\,p - 15 \\[4pt] \text{customer: } & v(s(p)) = 0.75\,p - 20 \end{aligned}$$

The two formulas differ by 5, for every price. And now the reason can be read off. In the cashier's order the percentage is applied to the voucher as well: the 20 is cut down to 15. In the customer's order the voucher comes after the cut and keeps its full value.

So composing is not like multiplying, where $$3 \times 4 = 4 \times 3$$. In general

$$f(g(x)) \neq g(f(x))$$

Some pairs of functions do give the same result in both orders. Two percentage changes do: 25% off and then 10% off is $$0.9 \times 0.75\,p$$, and the other order is $$0.75 \times 0.9\,p$$. Two vouchers do as well. But a factor and a shift do not, and you have to expect that order matters until you have checked that it does not.

### Step 3: The notation f ∘ g

Papers write the composition with a small circle:

$$(f \circ g)(x) = f(g(x))$$

Read $$f \circ g$$ as "f after g", or "f of g". The trap is the reading direction. We read from left to right, and the functions act from right to left: in $$f \circ g$$, the function on the **right** goes first. In a longer chain, $$f \circ g \circ h$$, the input meets h first, then g, then f.

The circle is not a multiplication sign. There are four ways to make a new function out of two, and they give four different results. With $$f(x) = x + 2$$ and $$g(x) = 3x$$, at the input 5:

| Written | Meaning | At $$x = 5$$ |
| --- | --- | --- |
| $$(f \circ g)(x)$$ | $$f(g(x)) = 3x + 2$$ | 17 |
| $$(g \circ f)(x)$$ | $$g(f(x)) = 3\,(x + 2)$$ | 21 |
| $$(f \cdot g)(x)$$ or $$(fg)(x)$$ | $$f(x) \cdot g(x) = (x + 2) \cdot 3x$$ | 105 |
| $$(f + g)(x)$$ | $$f(x) + g(x) = 4x + 2$$ | 22 |

In a product and in a sum, both functions get the same input x, side by side. In a composition, one of them gets what the other has made.

### Step 4: Chains without formulas

Composing needs no formula. It only needs a way to look up outputs. Take two functions that are given by tables.

| x | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| $$g(x)$$ | 3 | 1 | 4 | 6 |
| $$f(x)$$ | 5 | 8 | 2 | 9 |

To find $$f(g(1))$$: look up $$g(1) = 3$$, then look up $$f(3) = 2$$. So $$f(g(1)) = 2$$. In the other order: $$f(1) = 5$$, and $$g(5)$$ is not in the table. So $$g(f(1))$$ is not defined.

That is the first sight of a problem which Step 6 takes up: the inner function can hand over something that the outer function does not accept.

With two graphs it works in the same way. Go up from x to the graph of g and read off the height $$g(x)$$. Take that number as the new place on the horizontal axis of f, and read off the height there. Problem 6 practises it.

### Step 5: Chains of formulas

With formulas, composing is the "putting in" of [lesson 3.1](/math/functions/what-a-function-is/): replace every x of the outer formula by the whole inner formula, in brackets.

Take $$f(x) = x^2 + 1$$ and $$g(x) = 3x - 2$$.

$$
\begin{aligned}
f(g(x)) &= (3x - 2)^2 + 1 = 9x^2 - 12x + 5 \\[4pt]
g(f(x)) &= 3\,(x^2 + 1) - 2 = 3x^2 + 1
\end{aligned}
$$

Check both with one number, $$x = 2$$. The first: $$g(2) = 4$$ and $$f(4) = 17$$, and the formula gives $$36 - 24 + 5 = 17$$. The second: $$f(2) = 5$$ and $$g(5) = 13$$, and the formula gives $$12 + 1 = 13$$.

This check, one number sent through link by link, catches nearly every mistake in a composition. It costs half a minute.

### Step 6: Where a chain breaks: the domain

When is $$f(g(x))$$ defined? The input has to pass two gates.

1. x must be an allowed input of g.
2. $$g(x)$$ must be an allowed input of f.

The **domain of $$f \circ g$$** is the set of all x that pass both.

Take $$f(x) = \sqrt{x}$$ and $$g(x) = x - 3$$. The inner function accepts everything. The outer one accepts only numbers that are at least 0. So $$f(g(x)) = \sqrt{x - 3}$$ needs $$x - 3 \ge 0$$: the domain is $$[3, \infty)$$. At the till it is the same story. The shop will not hand money back, so the sale function accepts no negative prices, and the voucher accepts only a price of at least 20. For the cashier, who takes the voucher first, that means $$p \ge 20$$. For the customer the voucher meets the reduced price, so $$0.75\,p \ge 20$$ is needed, and that is $$p \ge 26.67$$. The other order has another gate.

The dangerous case is a chain that simplifies. Take $$f(x) = x^2$$ and $$g(x) = \sqrt{x}$$.

$$f(g(x)) = \left(\sqrt{x}\right)^2 = x$$

The simplified formula, x, accepts every number. The chain does not: $$g(-4)$$ does not exist, so $$f(g(-4))$$ does not exist either. The composition is "x, on the domain $$[0, \infty)$$". In the other order,

$$g(f(x)) = \sqrt{x^2} = \lvert x \rvert$$

which is defined everywhere and is *not* x: for $$x = -4$$ it gives 4.

So the rule is: **find the domain from the chain as it was built, before you simplify.** The simplified formula has forgotten the gates.

### Step 7: Taking a formula apart

So far you have built chains. The opposite skill matters just as much: seeing the chain inside a formula that somebody else wrote. Ask one question:

> If I computed this for a number, **what would I do last?**

The last operation is the outer function. Everything before it is the inner one.

| Formula | Done last | Outer | Inner |
| --- | --- | --- | --- |
| $$\sqrt{x^2 + 9}$$ | the root | $$\sqrt{u}$$ | $$u = x^2 + 9$$ |
| $$(3x - 7)^5$$ | the fifth power | $$u^5$$ | $$u = 3x - 7$$ |
| $$\dfrac{1}{x^2 + 1}$$ | the division | $$\dfrac{1}{u}$$ | $$u = x^2 + 1$$ |
| $$\lvert 2x - 1 \rvert + 6$$ | adding 6 | $$u + 6$$ | $$u = \lvert 2x - 1 \rvert$$ |

The letter u is a name for "the inner result". An inner function can be taken apart again. The last line is a chain of three links: $$x \mapsto 2x - 1$$, then the absolute value, then plus 6.

There is seldom only one way to cut. $$\sqrt{x^2 + 9}$$ is also "square, then $$\sqrt{u + 9}$$". Choose the cut that makes every link as simple as possible.

Why practise this? Because the rest of mathematics works link by link. Stage 9 finds the rate of change of a chain from the rates of its links. An equation such as $$(x^2 - 5)^2 = 16$$ is solved by peeling off the outer link first. And every program is written as a chain of small functions.

### Step 8: Three chains that you already know

**Transformations.** The moves of [lesson 3.3](/math/functions/transformations/) are compositions with lines. An inside change puts a line before f: $$f(x - 5)$$ is f after the shift $$x \mapsto x - 5$$. An outside change puts a line after f: $$0.6 \cdot f(x)$$ is the scaling $$y \mapsto 0.6\,y$$ after f. That was why inside changes came first and outside changes last.

**The link that does nothing.** The **identity function** is $$\mathrm{id}(x) = x$$. It hands every input through unchanged. Composing with it changes nothing: $$f \circ \mathrm{id} = f$$ and $$\mathrm{id} \circ f = f$$. It plays the part among functions which 1 plays in multiplication, and the next lesson needs it.

**A function with itself.** If the outputs of f are allowed inputs of f, the chain $$f(f(x))$$ makes sense. "25% off, and then another 25% off the reduced price" is $$s(s(p)) = 0.75 \times 0.75\,p = 0.5625\,p$$. That is 43.75% off, and not 50%. Applying a function again and again is called **iterating** it. Some papers write $$f^2$$ for $$f \circ f$$ and $$f^n$$ for n links. Others use $$f^2(x)$$ for the square $$\big(f(x)\big)^2$$. Which one is meant is said in the paper, and you have to look.

## Why it works

Two facts carry most of what you will do with chains.

**For two lines, the slopes multiply, and only the intercepts feel the order.** Take $$f(x) = m_1 x + c_1$$ and $$g(x) = m_2 x + c_2$$.

$$
\begin{aligned}
f(g(x)) &= m_1\,(m_2 x + c_2) + c_1 = m_1 m_2\,x + (m_1 c_2 + c_1) \\[4pt]
g(f(x)) &= m_2\,(m_1 x + c_1) + c_2 = m_1 m_2\,x + (m_2 c_1 + c_2)
\end{aligned}
$$

Both chains are lines with the slope $$m_1 m_2$$. That is the till again: both prices had the slope 0.75, and the intercepts were −15 and −20. It is also the first appearance of a rule that Stage 9 will prove for curves too, wherever each link has a rate: the rate of a chain is the product of the rates of its links.

**Chains need no brackets.** With three functions there are two ways to group: compose f and g first and put h inside, or compose g and h first and put the result into f. Both send x to the same place:

$$\begin{aligned} \big((f \circ g) \circ h\big)(x) &= (f \circ g)(h(x)) = f(g(h(x))) \\[4pt] \big(f \circ (g \circ h)\big)(x) &= f\big((g \circ h)(x)\big) = f(g(h(x))) \end{aligned}$$

So $$f \circ g \circ h$$ has one meaning only. You may group the links as you like. What you may not do is change their order.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** A chain is "do this, then that": the output of the inner function is the input of the outer one. Write it as $$f(g(x))$$ and work from the inside out. The order matters. An input must pass every gate on the way, so find the domain before you simplify. And send one number through, link by link, to check any formula you build.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Both orders, with their domains

Let $$f(x) = \dfrac{1}{x - 2}$$ and $$g(x) = \sqrt{x}$$. Find $$f \circ g$$ and $$g \circ f$$, each with its domain.

**Asked.** Two formulas and two domains.

**Plan.** Put the inner formula into the outer one, in brackets. For each chain, list the two gates of Step 6 before simplifying anything.

**Work.**

*$$f \circ g$$: first the root, then f.*

$$f(g(x)) = \frac{1}{\sqrt{x} - 2}$$

Gate 1, the root: $$x \ge 0$$. Gate 2, f accepts everything except 2: $$\sqrt{x} \neq 2$$, so $$x \neq 4$$. The domain is $$[0, 4) \cup (4, \infty)$$.

*$$g \circ f$$: first f, then the root.*

$$g(f(x)) = \sqrt{\frac{1}{x - 2}}$$

Gate 1, f: $$x \neq 2$$. Gate 2, the root wants $$\frac{1}{x - 2} \ge 0$$. A fraction with the top 1 is never 0, and it is positive exactly when its bottom is positive: $$x > 2$$. The domain is $$(2, \infty)$$.

**Close.** *One number through each chain.* $$x = 9$$ in the first: $$g(9) = 3$$, and $$f(3) = \frac{1}{3 - 2} = 1$$. The formula: $$\frac{1}{\sqrt{9} - 2} = 1$$. $$x = 6$$ in the second: $$f(6) = \frac{1}{4}$$, and $$g\!\left(\frac{1}{4}\right) = \frac{1}{2}$$. The formula: $$\sqrt{\frac{1}{4}} = \frac{1}{2}$$.

*One number at each closed gate.* $$x = 4$$ in the first: $$g(4) = 2$$, and f divides by $$2 - 2 = 0$$. Stopped at gate 2. $$x = 1$$ in the second: $$f(1) = -1$$, and the root of −1 does not exist. Stopped at gate 2. $$x = 1$$ in the *first* chain is fine: $$\frac{1}{1 - 2} = -1$$.

$$(f \circ g)(x) = \dfrac{1}{\sqrt{x} - 2}$$ on $$[0, 4) \cup (4, \infty)$$, and $$(g \circ f)(x) = \sqrt{\dfrac{1}{x - 2}}$$ on $$(2, \infty)$$. The same two parts give two functions that do not even live on the same set of inputs.

### Example 2: A balloon, and three links

A weather balloon is released at sea level and rises at a steady 5 metres per second. In the lower atmosphere the temperature falls with height, and the speed of sound depends on the temperature:

$$\begin{aligned} &h(t) = 5\,t \\[4pt] &T(h) = 15 - 0.0065\,h \\[4pt] &v(T) = 331 + 0.6\,T \end{aligned}$$

Here t is the time in seconds since the release, h the height in metres, T the temperature in °C, and v the speed of sound in metres per second. The formula for T holds up to a height of 11,000 m.

(a) Write the temperature around the balloon as a function of the time. (b) Write the speed of sound around the balloon as a function of the time, and find it 10 minutes after the release. (c) By how much does that speed change each second? Where does this number come from? (d) For which times does the chain hold?

{% include figure.html name="chain-balloon" caption="Three links. The unit that leaves one machine is the unit that the next one expects." %}

**Asked.** Two composed formulas, one value, one rate with its origin, and a domain.

**Plan.** Compose from the inside out: first $$T(h(t))$$, then v of that. Check the units at each joint. For the domain, carry the limit on h back to a limit on t.

<details class="check" markdown="1">
<summary>Your move: the temperature as a function of time, (a). Then open.</summary>

Put $$h = 5t$$ into T:

$$T(h(t)) = 15 - 0.0065 \times 5\,t = 15 - 0.0325\,t$$

*The joint:* h hands over metres, and T expects metres. The temperature falls by 0.0325 °C each second.

</details>

<details class="check" markdown="1">
<summary>Your move: the speed of sound as a function of time, and its value after 10 minutes, (b). Then open.</summary>

Put the result of (a) into v:

$$\begin{aligned} v(T(h(t))) &= 331 + 0.6\,(15 - 0.0325\,t) \\[4pt] &= 331 + 9 - 0.0195\,t \\[4pt] &= 340 - 0.0195\,t \end{aligned}$$

Ten minutes are 600 seconds: $$340 - 0.0195 \times 600 = 340 - 11.7 = 328.3$$ metres per second.

</details>

<details class="check" markdown="1">
<summary>Your move: the rate, and where it comes from, (c). Then open.</summary>

The chain is a line in t with the slope −0.0195. The speed of sound around the balloon falls by 0.0195 metres per second, every second.

The number is the product of the three slopes:

$$5 \times (-0.0065) \times 0.6 = -0.0195$$

And the units multiply along with them: metres per second, times °C per metre, times (metres per second) per °C. The metres and the °C cancel, and metres per second, per second, is left. Each link converts a change in its input into a change in its output, and a chain of links multiplies the conversions.

</details>

<details class="check" markdown="1">
<summary>Your move: the domain, (d). Then open.</summary>

Gate 1: the time since the release is not negative, $$t \ge 0$$. Gate 2: T accepts heights up to 11,000 m, so $$5t \le 11000$$, which is $$t \le 2200$$. The last link, v, accepts every temperature that T hands over here.

The chain holds for $$0 \le t \le 2200$$ seconds, a little under 37 minutes.

</details>

**Close.** *One number through the chain, link by link.* After 600 seconds: $$h = 3000$$ m. Then $$T = 15 - 19.5 = -4.5$$ °C. Then $$v = 331 + 0.6 \times (-4.5) = 331 - 2.7 = 328.3$$. It agrees with the composed formula. *Size:* at sea level the chain gives 340 metres per second, which is the speed of sound on a mild day.

$$T(h(t)) = 15 - 0.0325\,t$$ and $$v(T(h(t))) = 340 - 0.0195\,t$$, for $$0 \le t \le 2200$$. After 10 minutes the speed of sound around the balloon is 328.3 metres per second, and it falls by 0.0195 metres per second each second: the product of the rates of the three links.

### Example 3: The app that invented a fever

A clinic measures temperatures in °C, to one decimal place. Its rule is written in Fahrenheit: a reading of 100.4 °F or more counts as a fever. An app has to turn each reading into "fever" or "no fever". Two programmers write it.

- Version 1 converts the reading to Fahrenheit and compares it with 100.4.
- Version 2 first rounds the Celsius reading to a whole number, "to tidy it up, as on the old paper charts", then converts and compares.

A patient measures 37.6 °C. What does each version say? Which one is right? And for which readings do the two versions disagree?

Here is the plan. Work it before you open the solution.

**Plan.** Write each version as a chain of named functions. Send 37.6 through both, link by link. Then describe, for each version, the set of readings that it calls a fever, and compare the two sets.

<details class="check" markdown="1">
<summary>Solution</summary>

Three functions are in play.

$$\begin{aligned} C(c) &= 1.8\,c + 32 \\[4pt] R(c) &= c \text{ rounded to the nearest whole number} \\[4pt] D(f) &= \begin{cases} \text{fever} & \text{if } f \ge 100.4 \\ \text{no fever} & \text{otherwise} \end{cases} \end{aligned}$$

Version 1 is $$D \circ C$$. Version 2 is $$D \circ C \circ R$$.

{% include figure.html name="chain-fever" caption="The reading 37.6 °C, sent through both versions." %}

*Version 1:* $$C(37.6) = 99.68$$, and $$99.68 < 100.4$$: no fever.

*Version 2:* $$R(37.6) = 38$$, then $$C(38) = 100.4$$, and $$100.4 \ge 100.4$$: fever.

**The wrong turn.** "Rounding is only tidying. It does not change anything that matters, so it can go anywhere in the chain." Version 2 put it at the front.

*How to notice:* look at what each link does to the information. C can be undone: every Fahrenheit value comes from exactly one Celsius value. R cannot: 37.5, 37.6 and 38.4 all become 38, and afterwards nobody can tell them apart. A link that throws information away belongs as late in the chain as possible. And test any chain with a decision in it just below and just above the threshold.

**Which readings disagree?** The threshold 100.4 °F is exactly 38.0 °C, since $$1.8 \times 38 + 32 = 100.4$$.

- Version 1 says "fever" exactly when $$c \ge 38.0$$.
- Version 2 says "fever" exactly when $$R(c) \ge 38$$, and that is when $$c \ge 37.5$$.

They disagree for $$37.5 \le c < 38.0$$. The thermometer shows one decimal, so these are the five readings 37.5, 37.6, 37.7, 37.8 and 37.9. Version 2 reports a fever for all of them.

**Check.** One reading from each side. 37.4: version 2 rounds to 37 and converts to 98.6: no fever, in both versions. 38.2: version 1 gives 100.76, and version 2 rounds to 38 and gives 100.4: fever in both.

**Answer:** version 1 says no fever, and version 2 says fever. Version 1 is right: it applies the clinic's rule to the reading that was measured. The two disagree for the readings from 37.5 to 37.9 °C, where version 2 invents a fever.

</details>

The general lesson is about order again. $$C \circ R$$ and $$R \circ C$$ are different functions, and so are a chain with a rounding at the front and the same chain with the rounding at the end. Keep the full number through every link, and round once, at the very end, for the eye of the reader.

## What people get wrong

- **Reading $$f \circ g$$ from left to right.** The right-hand function acts first. *How to notice:* rewrite it as $$f(g(x))$$ and work from the innermost bracket outwards.
- **Taking $$f \circ g$$ for the product $$f \cdot g$$.** *How to notice:* in a product both functions get the same x. In a composition one gets the other's output. Try one number.
- **Expecting $$f(g(x)) = g(f(x))$$.** *How to notice:* compute both for one input before you swap two steps of anything: discounts, unit conversions, rounding.
- **Putting the inner formula in without brackets.** $$f(x) = x^2 + 1$$ with $$3x - 2$$ inside is $$(3x - 2)^2 + 1$$, and not $$3x - 2^2 + 1$$. *How to notice:* send one number through link by link, and compare.
- **Reading the domain off the simplified formula.** $$\left(\sqrt{x}\right)^2 = x$$ only where the root exists. *How to notice:* list the gates before you simplify.
- **Joining links whose units do not fit.** If the inner function delivers metres and the outer one expects seconds, the chain means nothing, whatever number comes out. *How to notice:* write the unit on every arrow, as in the balloon figure.
- **Reading $$f^2(x)$$ without looking.** It can be $$f(f(x))$$ or $$\big(f(x)\big)^2$$. *How to notice:* find the place where the paper defines it.
- **Rounding in the middle of a chain.** *How to notice:* ask of every link whether it can be undone. If it cannot, move it to the end.

## Your turn

Thirteen problems. After every composition, send one number through the chain link by link.

### Warm-up

**1.** Two functions are given by a table.

| x | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| $$f(x)$$ | 3 | 1 | 4 | 2 |
| $$g(x)$$ | 2 | 4 | 3 | 7 |

Find, or say that it is not defined: (a) $$f(g(1))$$ (b) $$g(f(1))$$ (c) $$f(f(2))$$ (d) $$g(g(3))$$ (e) $$(f \circ g)(4)$$ (f) $$(g \circ f)(4)$$

<details class="check" markdown="1">
<summary>Solution</summary>

Inner function first, each time.

(a) $$g(1) = 2$$, then $$f(2) = 1$$.

(b) $$f(1) = 3$$, then $$g(3) = 3$$.

(c) $$f(2) = 1$$, then $$f(1) = 3$$.

(d) $$g(3) = 3$$, then $$g(3) = 3$$ again.

(e) $$g(4) = 7$$, and the table of f has no entry for 7. Not defined.

(f) $$f(4) = 2$$, then $$g(2) = 4$$.

**Check.** (e) and (f) use the same two functions and the same input, and one exists while the other does not. In (e) the inner function hands over a 7, which the outer one does not accept.

**Answer:** (a) 1 (b) 3 (c) 3 (d) 3 (e) not defined (f) 4

</details>

**2.** Let $$f(x) = 2x + 3$$ and $$g(x) = x^2 - 1$$. (a) Find $$f(g(2))$$ and $$g(f(2))$$. (b) Find formulas for $$f(g(x))$$ and $$g(f(x))$$. (c) Find $$f(f(x))$$. (d) Is there any x for which $$f(g(x)) = g(f(x))$$?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$g(2) = 3$$ and $$f(3) = 9$$. $$f(2) = 7$$ and $$g(7) = 48$$.

(b) $$f(g(x)) = 2\,(x^2 - 1) + 3 = 2x^2 + 1$$, and $$g(f(x)) = (2x + 3)^2 - 1 = 4x^2 + 12x + 8$$.

(c) $$f(f(x)) = 2\,(2x + 3) + 3 = 4x + 9$$

(d) Set the two formulas of (b) equal:

$$2x^2 + 1 = 4x^2 + 12x + 8 \iff 2x^2 + 12x + 7 = 0$$

The quadratic formula gives $$x = \dfrac{-12 \pm \sqrt{144 - 56}}{4} = \dfrac{-12 \pm \sqrt{88}}{4}$$, so $$x \approx -0.65$$ or $$x \approx -5.35$$.

**Check.** The formulas of (b) at $$x = 2$$: $$8 + 1 = 9$$ and $$16 + 24 + 8 = 48$$, as in (a). For (d), at $$x = -0.655$$: $$2 \times 0.429 + 1 \approx 1.86$$, and $$4 \times 0.429 - 7.86 + 8 \approx 1.86$$.

**Answer:** (a) 9 and 48, (b) $$2x^2 + 1$$ and $$4x^2 + 12x + 8$$, (c) $$4x + 9$$, (d) yes, at $$x \approx -0.65$$ and $$x \approx -5.35$$. The two chains agree at two inputs and nowhere else, so they are different functions

</details>

**3.** Let $$f(x) = x^2$$ and $$g(x) = x + 3$$. Find the value of each at $$x = 2$$, and a formula for each: (a) $$f \circ g$$ (b) $$g \circ f$$ (c) $$f \cdot g$$ (d) $$f + g$$

<details class="check" markdown="1">
<summary>Solution</summary>

| | Formula | At $$x = 2$$ |
| --- | --- | --- |
| (a) $$f \circ g$$ | $$(x + 3)^2$$ | 25 |
| (b) $$g \circ f$$ | $$x^2 + 3$$ | 7 |
| (c) $$f \cdot g$$ | $$x^2\,(x + 3)$$ | 20 |
| (d) $$f + g$$ | $$x^2 + x + 3$$ | 9 |

**Check.** Link by link: (a) $$g(2) = 5$$, and $$f(5) = 25$$. (b) $$f(2) = 4$$, and $$g(4) = 7$$. For (c) and (d) both functions get the 2: $$f(2) = 4$$ and $$g(2) = 5$$, with the product 20 and the sum 9.

**Answer:** (a) $$(x + 3)^2$$, 25, (b) $$x^2 + 3$$, 7, (c) $$x^2\,(x + 3)$$, 20, (d) $$x^2 + x + 3$$, 9. Four different functions from the same two parts

</details>

**4.** Find $$f(g(x))$$ and $$g(f(x))$$ with their domains. (a) $$f(x) = \sqrt{x}$$, $$g(x) = 5 - x$$ (b) $$f(x) = \dfrac{1}{x}$$, $$g(x) = x^2 - 4$$ (c) $$f(x) = \sqrt{x}$$, $$g(x) = x^2$$ (d) $$f(x) = \dfrac{1}{x - 1}$$, $$g(x) = \dfrac{1}{x}$$. In (d), find only $$f(g(x))$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$f(g(x)) = \sqrt{5 - x}$$, which needs $$5 - x \ge 0$$: domain $$(-\infty, 5]$$. $$g(f(x)) = 5 - \sqrt{x}$$: domain $$[0, \infty)$$.

(b) $$f(g(x)) = \dfrac{1}{x^2 - 4}$$, which needs $$x^2 \neq 4$$: all real numbers except −2 and 2. $$g(f(x)) = \dfrac{1}{x^2} - 4$$: all real numbers except 0.

(c) $$f(g(x)) = \sqrt{x^2} = \lvert x \rvert$$, on all real numbers. $$g(f(x)) = \left(\sqrt{x}\right)^2 = x$$, on $$[0, \infty)$$ only.

(d) Gate 1: $$x \neq 0$$. Gate 2: $$\frac{1}{x} \neq 1$$, so $$x \neq 1$$. Now simplify, by multiplying top and bottom by x:

$$f(g(x)) = \frac{1}{\frac{1}{x} - 1} = \frac{x}{1 - x}$$

The domain is all real numbers except 0 and 1.

**Check.** (d) at $$x = 2$$: $$g(2) = \frac{1}{2}$$ and $$f\!\left(\frac{1}{2}\right) = \frac{1}{-\frac{1}{2}} = -2$$. The simplified formula: $$\frac{2}{1 - 2} = -2$$. And the gate that the simplified formula has forgotten: $$\frac{x}{1 - x}$$ gives 0 at $$x = 0$$, but the chain stops at $$g(0)$$.

**Answer:** (a) $$\sqrt{5 - x}$$ on $$(-\infty, 5]$$, and $$5 - \sqrt{x}$$ on $$[0, \infty)$$. (b) $$\frac{1}{x^2 - 4}$$ for $$x \neq \pm 2$$, and $$\frac{1}{x^2} - 4$$ for $$x \neq 0$$. (c) $$\lvert x \rvert$$ on all real numbers, and x on $$[0, \infty)$$. (d) $$\frac{x}{1 - x}$$ for $$x \neq 0$$ and $$x \neq 1$$

</details>

**5.** Take each formula apart into simple links, and name them from the inside out. (a) $$(3x - 7)^5$$ (b) $$\sqrt{x^2 + 9}$$ (c) $$\dfrac{1}{(x + 4)^2}$$ (d) $$\lvert 2x - 1 \rvert + 6$$ (e) $$\left(\sqrt{x} + 1\right)^3$$

<details class="check" markdown="1">
<summary>Solution</summary>

Ask each time what you would compute last. That is the outermost link.

(a) $$x \mapsto 3x - 7$$, then $$u \mapsto u^5$$.

(b) $$x \mapsto x^2 + 9$$, then $$u \mapsto \sqrt{u}$$.

(c) $$x \mapsto x + 4$$, then $$u \mapsto u^2$$, then $$w \mapsto \dfrac{1}{w}$$.

(d) $$x \mapsto 2x - 1$$, then $$u \mapsto \lvert u \rvert$$, then $$w \mapsto w + 6$$.

(e) $$x \mapsto \sqrt{x}$$, then $$u \mapsto u + 1$$, then $$w \mapsto w^3$$.

Other cuts are possible. In (b), "square, then $$\sqrt{u + 9}$$" is just as correct. What counts is that the links, composed in your order, give back the formula.

**Check.** Send $$x = 4$$ through (e): $$\sqrt{4} = 2$$, then 3, then 27. The formula: $$(2 + 1)^3 = 27$$. Send $$x = 0$$ through (c): 4, then 16, then $$\frac{1}{16}$$.

**Answer:** (a) a line, then a fifth power. (b) $$x^2 + 9$$, then a root. (c) plus 4, then a square, then "one over". (d) a line, then the absolute value, then plus 6. (e) a root, then plus 1, then a cube

</details>

**6.** The figure shows the graphs of two functions f and g.

{% include figure.html name="chain-graphs" caption="The graphs of f and g for problem 6. Both consist of straight pieces." %}

(a) Find $$f(g(-2))$$, $$g(f(-2))$$, $$f(g(0))$$ and $$g(f(4))$$. (b) Solve $$f(g(x)) = 0$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Read the inner function first, and take its height as the place on the other graph.

$$\begin{aligned} g(-2) &= 1, & f(1) &= 1 \\[4pt] f(-2) &= -2, & g(-2) &= 1 \\[4pt] g(0) &= 2, & f(2) &= 2 \\[4pt] f(4) &= 0, & g(0) &= 2 \end{aligned}$$

(b) Peel from the outside. $$f(\text{something}) = 0$$ exactly when the something is a zero of f. The zeros of f are −3, 0 and 4. So the question becomes: where is $$g(x)$$ equal to −3, to 0, or to 4?

- $$g(x) = -3$$: at $$x = -4$$, and on the last piece, which falls from $$(2, 0)$$ to $$(4, -4)$$ with the slope −2, at $$x = 3.5$$.
- $$g(x) = 0$$: on the first piece, which rises from $$(-4, -3)$$ with the slope 2, at $$x = -2.5$$. And at $$x = 2$$.
- $$g(x) = 4$$: never. The largest value of g is 2.

**Check.** One of the four: $$g(3.5) = 0 - 2 \times 1.5 = -3$$, and $$f(-3)$$ lies halfway between $$(-4, 2)$$ and $$(-2, -2)$$, at height 0.

**Answer:** (a) 1, 1, 2 and 2, (b) $$x = -4$$, $$x = -2.5$$, $$x = 2$$ or $$x = 3.5$$

</details>

### In the wild

**7.** Oil leaks from a tanker and spreads in a circle. After t hours the radius of the slick is $$r(t) = 50\sqrt{t}$$ metres. The area of a circle is $$A(r) = \pi r^2$$. (a) Write the area as a function of the time, and simplify. (b) Find the area after 4 hours in two ways. (c) When does the slick cover 20,000 m²? (d) Find the average rate of change of the radius and of the area between $$t = 1$$ and $$t = 9$$. What is remarkable?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$A(r(t)) = \pi\,\left(50\sqrt{t}\right)^2 = 2500\,\pi\,t$$ square metres, for $$t \ge 0$$.

(b) Link by link: $$r(4) = 50 \times 2 = 100$$ m, and $$A(100) = \pi \times 10000 \approx 31{,}416$$ m². With the composed formula: $$2500\,\pi \times 4 = 10000\,\pi$$, the same.

(c) $$2500\,\pi\,t = 20000$$ gives $$t = \dfrac{8}{\pi} \approx 2.55$$ hours, which is about 2 hours and 33 minutes.

(d) The radius: $$r(1) = 50$$ and $$r(9) = 150$$, so $$\frac{150 - 50}{9 - 1} = 12.5$$ metres per hour. The area: $$\frac{2500\,\pi \times 9 - 2500\,\pi \times 1}{8} = 2500\,\pi \approx 7{,}854$$ m² per hour.

What is remarkable: the area is a line in t. It grows by the same 7,854 m² in every hour, although the radius grows more and more slowly and the area formula is a square. The root in one link and the square in the other have cancelled each other.

**Check.** (c): at $$t = 2.55$$ the radius is $$50 \times \sqrt{2.55} \approx 79.8$$ m, and $$\pi \times 79.8^2 \approx 20{,}000$$. *Domain:* the composed formula would accept $$t = -1$$ and return a negative area. The chain stops at the root, and the situation starts at $$t = 0$$.

**Answer:** (a) $$A(r(t)) = 2500\,\pi\,t$$, (b) about 31,416 m², (c) after about 2.55 hours, (d) 12.5 metres per hour, and about 7,854 m² per hour. The area grows at a constant rate

</details>

**8.** Three things can happen to a price p at a till: a tax of 8% is added, $$T(p) = 1.08\,p$$. A loyalty discount of 15% is taken off, $$D(p) = 0.85\,p$$. A voucher takes 5 off, $$V(p) = p - 5$$. (a) Does the order of T and D matter? (b) Does the order of T and V matter? (c) All three are applied to an item that costs 100. Which order gives the lowest final price, and which the highest? Explain the result without listing all six orders.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) No. $$T(D(p)) = 1.08 \times 0.85\,p$$ and $$D(T(p)) = 0.85 \times 1.08\,p$$. Both are $$0.918\,p$$.

(b) Yes. $$T(V(p)) = 1.08\,(p - 5) = 1.08\,p - 5.40$$, and $$V(T(p)) = 1.08\,p - 5$$.

(c) Every order gives a price of the form $$0.918\,p - (\text{what the voucher is worth})$$. The voucher's 5 is multiplied by every factor that is applied *after* it. So:

- Lowest price: the voucher should be multiplied by the largest possible number. Only the tax makes it bigger. So D first, then V, then T: $$\big(0.85 \times 100 - 5\big) \times 1.08 = 80 \times 1.08 = 86.40$$.
- Highest price: only the discount makes the voucher smaller. So T first, then V, then D: $$\big(1.08 \times 100 - 5\big) \times 0.85 = 103 \times 0.85 = 87.55$$.

**Check.** The four other orders must lie in between. Voucher last: $$91.80 - 5 = 86.80$$. Voucher first: $$95 \times 0.918 = 87.21$$. Both do, and each of them stands for two orders, because T and D may be swapped.

**Answer:** (a) no, (b) yes, by 0.40, (c) lowest 86.40 with discount, voucher, tax. Highest 87.55 with tax, voucher, discount. The voucher is worth 5 times the factors that come after it

</details>

**9.** A print shop enlarges a poster by a scale factor s. The side of the square poster is then $$L(s) = 30\,s$$ centimetres, and a poster with the side L needs $$I(L) = 0.02\,L^2$$ millilitres of ink. (a) Write the ink as a function of the scale factor. (b) How much ink does $$s = 1.5$$ need? (c) The shop has 200 ml left. What is the largest scale factor that it can print? (d) What happens to the ink when the scale factor is doubled?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$I(L(s)) = 0.02\,(30\,s)^2 = 0.02 \times 900\,s^2 = 18\,s^2$$ millilitres.

(b) $$18 \times 1.5^2 = 18 \times 2.25 = 40.5$$ ml.

(c) $$18\,s^2 = 200$$ gives $$s^2 = 11.11$$ and $$s \approx 3.33$$. The negative root means nothing here.

(d) $$I(L(2s)) = 18\,(2s)^2 = 4 \times 18\,s^2$$. The ink is multiplied by 4.

**Check.** (b) link by link: $$L(1.5) = 45$$ cm, and $$0.02 \times 45^2 = 0.02 \times 2025 = 40.5$$. (c): $$L(3.33) \approx 100$$ cm, and $$0.02 \times 100^2 = 200$$. *Units:* s has none, L hands over centimetres, and I expects centimetres.

**Answer:** (a) $$18\,s^2$$ ml, (b) 40.5 ml, (c) about 3.33, (d) four times the ink: the first link doubles, and the second link squares the doubling

</details>

**10.** A program computes when a ball that is dropped from a roof 30 m high passes the height h. It uses two functions. The distance that the ball has fallen when it is at the height h is $$d(h) = 30 - h$$ metres. And a fall of d metres takes $$t(d) = \sqrt{\dfrac{d}{4.9}}$$ seconds. (a) Write the composed function. (b) What is its domain by the formula, and what is its domain in the situation? (c) One user types $$h = 35$$ and gets an error. Another types $$h = -10$$ and gets 2.86 seconds. Explain both results.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$t(d(h)) = \sqrt{\dfrac{30 - h}{4.9}}$$

(b) By the formula, the root needs $$30 - h \ge 0$$: $$h \le 30$$. In the situation the ball is between the roof and the ground: $$0 \le h \le 30$$.

(c) $$h = 35$$: the inner function hands over $$d = -5$$, a fall of minus 5 metres, and the root rejects it. The chain breaks at the joint, and that is correct: the ball is never 35 m up. $$h = -10$$: the inner function hands over $$d = 40$$, and $$\sqrt{40 \div 4.9} \approx 2.86$$. Nothing breaks, and the number means nothing: 10 m below the ground the ball has long stopped. It reached the ground after $$\sqrt{30 \div 4.9} \approx 2.47$$ seconds.

**Check.** At the two ends of the real domain: $$h = 30$$ gives $$t = 0$$, the moment of release. $$h = 0$$ gives 2.47 seconds, the moment of landing. Halfway down, $$h = 15$$, gives $$\sqrt{15 \div 4.9} \approx 1.75$$ seconds, more than half of 2.47: the ball is slower at first.

**Answer:** (a) $$\sqrt{\frac{30 - h}{4.9}}$$, (b) $$h \le 30$$ by the formula, $$0 \le h \le 30$$ in the situation, (c) 35 fails at the joint between the links. −10 passes every gate of the formula and still has no meaning. A formula can only guard the gates it knows about

</details>

### Stretch

**11.** A patient takes 3 mg of a medicine every morning. Over a day the body removes half of what is in it. So if the amount just after a dose is x, the amount just after the next dose is $$f(x) = 0.5\,x + 3$$. (a) Find formulas for $$f(f(x))$$ and $$f(f(f(x)))$$. (b) The patient starts with nothing. Find the amounts just after the first four doses. (c) Is there an amount that f leaves unchanged? What does it mean for the patient?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$f(f(x)) = 0.5\,(0.5\,x + 3) + 3 = 0.25\,x + 4.5$$. And $$f(f(f(x))) = 0.5\,(0.25\,x + 4.5) + 3 = 0.125\,x + 5.25$$.

(b) The first dose into an empty body gives 3. Then apply f again and again: $$f(3) = 4.5$$, $$f(4.5) = 5.25$$, $$f(5.25) = 5.625$$.

{% include figure.html name="chain-doses" caption="The amount just after each dose. Each step is half as long as the one before." %}

(c) Solve $$f(x) = x$$: $$0.5\,x + 3 = x$$ gives $$x = 6$$. With 6 mg in the body, the day removes 3 and the dose puts 3 back. That alone does not show that the patient ever gets near 6. For this, ask how far the next amount is from 6:

$$f(x) - 6 = 0.5\,x + 3 - 6 = 0.5\,(x - 6)$$

Every day halves the distance to 6 and keeps its sign. So the amounts climb towards 6 mg and never pass it: the patient's level settles there. (With a factor larger than 1, such as $$f(x) = 2x - 6$$, the distance would grow every time, and the level would run away from the same 6.)

**Check.** The formulas of (a) with $$x = 3$$, the amount after the first dose: $$0.25 \times 3 + 4.5 = 5.25$$, which is the amount after the third dose, and $$0.125 \times 3 + 5.25 = 5.625$$, the fourth. And $$f(6) = 3 + 3 = 6$$.

**Answer:** (a) $$0.25\,x + 4.5$$ and $$0.125\,x + 5.25$$, (b) 3, 4.5, 5.25 and 5.625 mg, (c) 6 mg. An input that a function sends to itself is called a **fixed point**. Here the repeated chain runs towards it

</details>

**12.** Prove each statement, for functions that are defined on all real numbers. (a) If f and g are both increasing, then $$f \circ g$$ is increasing. (b) If f and g are both decreasing, then $$f \circ g$$ is increasing. (c) If g is even, then $$f \circ g$$ is even, whatever f is.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Let $$a < b$$. Since g is increasing, $$g(a) < g(b)$$. These are two inputs of f in the right order, and f is increasing, so $$f(g(a)) < f(g(b))$$. That is the definition of "increasing" for $$f \circ g$$.

(b) Let $$a < b$$. Since g is decreasing, $$g(a) > g(b)$$: the order is turned round. Now f is decreasing and turns the order round once more: from $$g(b) < g(a)$$ it follows that $$f(g(b)) > f(g(a))$$. So $$f(g(a)) < f(g(b))$$, and $$f \circ g$$ is increasing.

(c) Let x be any real number. Since g is even, $$g(-x) = g(x)$$. Equal inputs give equal outputs, so $$f(g(-x)) = f(g(x))$$. That is the definition of "even" for $$f \circ g$$.

**Check.** With examples. (b): $$g(x) = -x$$ and $$f(x) = -2x$$ are both decreasing, and $$f(g(x)) = 2x$$ is increasing. (c): $$g(x) = x^2$$ and $$f(x) = 3x + 1$$ give $$3x^2 + 1$$, which is even, although f is not.

**Answer:** see above. Two turns of the order cancel, like two minus signs. And an even inner function forgets the sign of x before f ever sees it

</details>

**13.** Let $$f(x) = m_1 x + c_1$$ and $$g(x) = m_2 x + c_2$$. "Why it works" found both compositions. (a) Show that $$f \circ g = g \circ f$$ exactly when $$c_2\,(m_1 - 1) = c_1\,(m_2 - 1)$$. (b) Test the condition on the voucher and the sale of this lesson. (c) Find a line g, other than f itself and the identity, that can be swapped with $$f(x) = 2x - 3$$, and check it.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Both compositions have the slope $$m_1 m_2$$. So they are equal exactly when their intercepts are:

$$\begin{aligned} & m_1 c_2 + c_1 = m_2 c_1 + c_2 \\[4pt] \iff \ & m_1 c_2 - c_2 = m_2 c_1 - c_1 \\[4pt] \iff \ & c_2\,(m_1 - 1) = c_1\,(m_2 - 1) \end{aligned}$$

(b) The sale is $$s(p) = 0.75\,p$$: $$m_1 = 0.75$$, $$c_1 = 0$$. The voucher is $$v(p) = p - 20$$: $$m_2 = 1$$, $$c_2 = -20$$. Left side: $$-20 \times (0.75 - 1) = 5$$. Right side: $$0 \times 0 = 0$$. They differ, so the order matters. They differ by the 5 of Step 2.

(c) With $$m_1 = 2$$ and $$c_1 = -3$$ the condition is $$c_2\,(2 - 1) = -3\,(m_2 - 1)$$, so $$c_2 = 3 - 3\,m_2$$. Choose any slope, say $$m_2 = 5$$: then $$c_2 = -12$$, and $$g(x) = 5x - 12$$.

$$\begin{aligned} f(g(x)) &= 2\,(5x - 12) - 3 = 10x - 27 \\[4pt] g(f(x)) &= 5\,(2x - 3) - 12 = 10x - 27 \end{aligned}$$

**Check.** Both lines send 3 to itself: $$f(3) = 3$$ and $$g(3) = 3$$. That is no accident. The condition of (c), $$c_2 = 3 - 3\,m_2$$, says exactly that $$g(3) = 3\,m_2 + c_2 = 3$$.

**Answer:** (a) see above, (b) 5 against 0: not swappable, (c) for example $$g(x) = 5x - 12$$. Two lines that are not mere shifts can be swapped exactly when they have the same fixed point

</details>

## In a paper

> $$f(\boldsymbol{x}) = f^{(3)}\!\left(f^{(2)}\!\left(f^{(1)}(\boldsymbol{x})\right)\right)$$

Ian Goodfellow, Yoshua Bengio and Aaron Courville, *Deep Learning*, MIT Press, 2016, chapter 6, in the book's notation. It is the standard textbook of the field, and this line is its first example of what a neural network is: several functions, here three, connected in a chain. The book calls $$f^{(1)}$$ the first layer and $$f^{(2)}$$ the second, and the length of the chain the depth of the model. That is where the word "deep" comes from.

Read it with this lesson.

- **The brackets in the superscripts** are labels, as [lesson 2.1](/math/reading-and-reasoning/reading-a-formula-aloud/) warned: $$f^{(2)}$$ is "the second function", and not a square.
- **The order.** The input meets $$f^{(1)}$$ first, although it stands on the right. With the circle: $$f = f^{(3)} \circ f^{(2)} \circ f^{(1)}$$.
- **The bold x** is a list of numbers. Each layer takes a list and hands a list to the next. The joints must fit: the length of the list that leaves one layer must be the length that the next one expects.

Rebuild a small chain by hand. The same chapter contains a network with two inputs, which here is written out without the notation of lists. Its first layer makes two numbers out of the inputs $$x_1$$ and $$x_2$$, and its second layer makes one number out of those two:

$$\begin{aligned} &h_1 = \max(0,\ x_1 + x_2) \\[4pt] &h_2 = \max(0,\ x_1 + x_2 - 1) \\[4pt] &y = h_1 - 2\,h_2 \end{aligned}$$

Here $$\max(0, z)$$ is the larger of the numbers 0 and z: it lets a positive number through and turns a negative number into 0. Put the four possible pairs of zeros and ones through the chain.

| $$x_1$$ | $$x_2$$ | $$h_1$$ | $$h_2$$ | $$y = h_1 - 2\,h_2$$ |
| --- | --- | --- | --- | --- |
| 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 1 | 0 | 1 |
| 1 | 1 | 2 | 1 | 0 |

The output is 1 exactly when one of the two inputs is 1, and not both. That is the "exclusive or" of [lesson 2.3](/math/reading-and-reasoning/statements/). The book uses this example because no single line $$y = a\,x_1 + b\,x_2 + c$$ can produce these four outputs. (The first row forces $$c = 0$$, the second $$b = 1$$ and the third $$a = 1$$. Then the fourth output is 2, and not 0.) A chain of two simple layers can. The power does not sit in any one link. It comes from composing them.

## In code

Optional. Nothing later depends on it.

In a program, composing is the most natural thing there is: you call one function with the result of another. The composition can also be built as a function of its own.

```python
def compose(*links):
    """compose(f, g, h) is the function x -> f(g(h(x))): the last link acts first."""

    def chain(x):
        for link in reversed(links):
            x = link(x)
        return x

    return chain


def voucher(p):
    return p - 20


def sale(p):
    return 0.75 * p


if __name__ == "__main__":
    cashier = compose(sale, voucher)
    customer = compose(voucher, sale)
    print(cashier(80), customer(80))
    print([cashier(p) - customer(p) for p in (40, 50, 80, 300)])

    fever = lambda f: f >= 100.4
    convert = lambda c: 1.8 * c + 32
    print(compose(fever, convert)(37.6), compose(fever, convert, round)(37.6))
```

It prints `45.0 40.0`, then `[5.0, 5.0, 5.0, 5.0]`, then `False True`: the two prices at the till, their difference of 5 for every price, and the two versions of the fever app.

Task: write `iterate(f, x, n)`, which applies f to x again and again, n times, and returns the list of all the values on the way. Use it on the medicine of problem 11, starting from 0, for 12 doses. Then start from 20 instead of 0. What do the two runs have in common?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
def iterate(f, x, n):
    """The values x, f(x), f(f(x)), ... up to n applications of f."""
    values = [x]
    for _ in range(n):
        x = f(x)
        values.append(x)
    return values


def next_day(x):
    return 0.5 * x + 3


if __name__ == "__main__":
    print([round(v, 3) for v in iterate(next_day, 0, 12)])
    print([round(v, 3) for v in iterate(next_day, 20, 12)])
```

It prints

```text
[0, 3.0, 4.5, 5.25, 5.625, 5.812, 5.906, 5.953, 5.977, 5.988, 5.994, 5.997, 5.999]
[20, 13.0, 9.5, 7.75, 6.875, 6.438, 6.219, 6.109, 6.055, 6.027, 6.014, 6.007, 6.003]
```

Both runs head for 6, one from below and one from above. Wherever the patient starts, the level settles at the fixed point. The distance to 6 is halved by every dose, because $$f(x) - 6 = 0.5\,(x - 6)$$.

</details>
