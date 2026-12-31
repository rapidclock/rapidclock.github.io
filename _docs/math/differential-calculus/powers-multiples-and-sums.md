---
title: "Powers, Multiples and Sums"
description: "Three rules differentiate every polynomial at sight, and with negative exponents and roots a good deal more. A sum is differentiated term by term, which is why the best value of a sum sits where the rates of its terms cancel. A bird that must cross an ocean on one load of fat shows what that is worth."
level: Intermediate
time: 3 h
math: true
prereqs:
  - /math/differential-calculus/the-derivative-as-a-function/
  - /math/algebra-refresher/powers-roots-scientific-notation/
  - /math/advanced-algebra/binomial-theorem/
  - /math/exponentials-and-logarithms/power-laws-and-scaling/
next:
  - /math/differential-calculus/products-and-quotients/
---

## The problem

Every autumn bar-tailed godwits leave the mudflats of Alaska and fly to New Zealand. The route is about 11,000 kilometres of open Pacific. The birds cannot rest on the water and cannot feed on the way. Whatever fat a bird carries at take-off has to last.

So how fast should she fly?

A simple model of her flight has two costs. Staying up costs power, and it costs less the faster she flies: a fast wing meets more air in each second and has to push each part of it down less hard. Pushing through the air costs power as well, and that cost grows steeply with the speed. For a bird of her size the model gives the power in watts at a speed of v metres a second as

$$P(v) = \frac{81}{v} + 0.0016\,v^3$$

A student of biology is asked for her best speed and answers at once: "Where flying is cheapest. The lowest point of P." He fills in a table.

| speed in m/s | power in watts |
| --- | --- |
| 8 | 10.94 |
| 10 | 9.70 |
| 11.4 | 9.48 |
| 12 | 9.51 |
| 14 | 10.18 |
| 15 | 10.80 |
| 18 | 13.83 |

"About 11.4 metres a second. Nine and a half watts."

His arithmetic is right. A godwit that took his advice would come down in the sea about 1,500 kilometres short of New Zealand.

The lowest power is the least energy for each second in the air. It is the right speed for a bird that wants to stay up for as long as possible. A bird that has to reach a coast on a fixed store of fat needs the least energy for each metre, and that is a different function. Watts are joules a second. Divide them by metres a second and you have joules a metre:

$$E(v) = \frac{P(v)}{v} = \frac{81}{v^2} + 0.0016\,v^2$$

| speed in m/s | joules a metre |
| --- | --- |
| 10 | 0.970 |
| 11.4 | 0.831 |
| 12 | 0.793 |
| 14 | 0.727 |
| 15 | 0.720 |
| 16 | 0.726 |
| 18 | 0.768 |

The lowest value is near 15 metres a second. At 11.4 she pays 0.831 joules for a metre that could be had for 0.720, which is 15 per cent more. The fat that carries her 11,000 kilometres at 15 metres a second carries her 9,530 kilometres at 11.4. And 11,000 kilometres at 15 metres a second take eight and a half days, which is the kind of time in which satellite tags have followed such birds across.

{% include figure.html name="pow-godwit" caption="Left, the power that flying costs at each speed. Right, the energy that each metre costs. The two curves have their lowest points at different speeds, and the bird that crosses an ocean needs the right-hand one." %}

Like the trainee in the control room of lesson 9.1, the student calculated correctly with the wrong quantity. Which quantity has to be small, the cost for each second or the cost for each metre, is the first question, and no calculation answers it.

The second question is where the lowest points are, and here both tables are clumsy. Each took a calculator and patience, and each brackets its lowest point only as closely as its rows are spaced. The questions that matter are still open. Where exactly are the two speeds? One is about a third higher than the other. Is that a fact about this bird, or about every flyer? And what happens to the best speed when she has burnt half her fat and is lighter?

All of these are questions about the place where a derivative is zero. Lesson 9.2 showed that a valley of a function is a zero of its derivative. For functions like P and E, sums of multiples of powers, the derivative can be written down at sight, with three rules that this lesson is about:

$$\begin{aligned} &P'(v) = -\frac{81}{v^2} + 0.0048\,v^2 \\[4pt] &E'(v) = -\frac{162}{v^3} + 0.0032\,v \end{aligned}$$

Each of them is zero at one speed, and both speeds come out without a table.

## Building the idea

### Step 1: Three rules

Lesson 9.1 found a handful of derivatives from the definition, each with a trick of its own: x² gives 2x, x³ gives 3x², $$\tfrac1x$$ gives $$-\tfrac{1}{x^2}$$, and $$\sqrt{x}$$ gives $$\tfrac{1}{2\sqrt{x}}$$. It also found, in its section on where the formulas come from, what a whole power does in general. Lesson 9.2 added that a constant in front stays in front, and that an added constant disappears. Put in order, this is a small machine.

> **The power rule.** For a whole number n, 1 or more,
>
> $$\frac{d}{dx}\,x^n = n\,x^{n-1}$$
>
> **The multiple rule.** A constant factor stays:
>
> $$\frac{d}{dx}\bigl(c \cdot f(x)\bigr) = c \cdot f'(x)$$
>
> **The sum rule.** A sum is differentiated term by term:
>
> $$\frac{d}{dx}\bigl(f(x) + g(x)\bigr) = f'(x) + g'(x)$$

Two small cases complete the power rule. A constant has the derivative 0, because its graph is level. And x itself has the derivative 1, which is the rule with n = 1, since x⁰ = 1.

A difference needs no rule of its own. f − g is f + (−1) · g, so its derivative is $$f' - g'$$.

With these, every polynomial is differentiated as fast as it can be read. Take

$$p(x) = 4x^3 - 5x^2 + 7x - 2$$

Go through it term by term. In 4x³ the factor 4 stays, and x³ gives 3x²: together 12x². In 5x² the 5 stays and x² gives 2x: 10x. The term 7x gives 7. The constant gives 0.

$$p'(x) = 12x^2 - 10x + 7$$

The recipe for one term is: bring the exponent down as a factor, and lower the exponent by one.

Check a result like this with one difference quotient. It takes half a minute and catches nearly every slip. At x = 1 the formula says $$p'(1) = 12 - 10 + 7 = 9$$. And p(1) = 4, p(1.001) = 4.009007, so the quotient with the step 0.001 is 9.007. ✓

### Step 2: Why sums and multiples behave

The sum rule says something that everyone uses without calling it a rule. If one tap fills a tank at 3 litres a minute and a second one at 2, the tank fills at 5. If rent rises by 40 euros a year and wages by 900, the costs rise by 940. Rates add, because changes add: over any step, the change of f + g is the change of f plus the change of g. Divide by the step, and the difference quotient of the sum is the sum of the two difference quotients. Let the step go to 0, and the limit law for sums from lesson 8.3 finishes it.

The multiple rule is the change of unit from lesson 9.2. If f is a length in metres and 100 · f the same length in centimetres, every change is 100 times as large, and so is every rate.

Together the two rules say that differentiating gets on with sums and with constant factors:

$$\frac{d}{dx}\bigl(a \cdot f(x) + b \cdot g(x)\bigr) = a \cdot f'(x) + b \cdot g'(x)$$

Mathematics has a word for an operation that behaves like this. It is called linear, and the property is called **linearity**. When a paper differentiates a long sum and writes "by linearity", it means these two rules and nothing more.

The practical gain is that a sum can be taken apart. Each term is differentiated alone, as if the others were not there. And when each term of the function is an effect of its own, each term of the derivative is the rate of that effect. Look at the godwit's power with that in mind.

$$P'(v) = \underbrace{-\frac{81}{v^2}}_{\text{staying up}} + \underbrace{0.0048\,v^2}_{\text{pushing through}}$$

The first term is negative: flying faster makes staying up cheaper. The second is positive: flying faster makes the drag dearer. At low speed the first term is the larger, and a little more speed saves more than it costs. At high speed it is the other way round. The lowest point is where the two rates are equal and opposite, so that a little more speed saves exactly what it costs.

{% include figure.html name="pow-terms" caption="The power for staying up falls with the speed, the power for pushing through the air rises, and their sum has a valley. At the bottom of the valley the falling curve and the rising curve are equally steep, one downwards and one upwards." %}

This holds for every best value of a sum that lies inside the allowed range, as long as each term has a derivative there. (Edges and corners wait for lesson 9.11.) It is how such places are recognised in practice: at the best point, the last small step gains on one term what it loses on the others. An engineer who says that a design is "balanced" at its optimum means that. Notice what is balanced. It is the rates of the two costs and not the costs themselves: at 11.4 metres a second staying up costs 7.1 watts and the drag 2.4.

Linearity has an edge, and it is worth seeing it early. It covers sums and constant factors. It says nothing about products of two functions, and the natural guess, that the derivative of a product is the product of the derivatives, is false. Step 7 and Example 3 come back to this.

### Step 3: The power rule, and what it says about per cents

Why does xⁿ give $$n\,x^{n-1}$$? Lesson 9.1 gave two proofs. The shorter one is worth carrying in the head. Write (x + h)ⁿ as n brackets multiplied together:

$$(x + h)^n = (x + h)(x + h) \cdots (x + h)$$

Multiplying out means picking x or h from each bracket, in every possible way. Pick x from all of them: xⁿ. Pick h from exactly one bracket and x from the others: that can be done in n ways, and each gives $$x^{n-1}h$$. Every other choice picks h at least twice and carries h².

$$\begin{aligned} (x + h)^n &= x^n + n\,x^{n-1}\,h \\[4pt] &\quad {} + (\text{terms with } h^2 \text{ or more}) \end{aligned}$$

Subtract xⁿ, divide by h, and let h go to 0. What remains is $$n\,x^{n-1}$$. The factor n counts the brackets that could have supplied the one h.

Lesson 9.1 showed the picture for n = 2: a square of side x that grows by h gains two strips, each x long. A cube that grows by h gains three slabs, each of the area x². A power xⁿ grows on n sides at once.

**The per cent rule.** Divide the power rule by the function itself:

$$\frac{n\,x^{n-1}}{x^n} = \frac{n}{x}$$

Read this with the third reading of lesson 9.1, the derivative as a factor for small changes. A small change Δx of the input changes y = xⁿ by about $$n\,x^{n-1} \cdot \Delta x$$. Compared with y itself that is

$$\frac{\Delta y}{y} \approx n \cdot \frac{\Delta x}{x}$$

A change of 1 per cent in x is a change of about n per cent in xⁿ. Lessons 4.6 and 5.8 met this rule and used it. Here it turns out to be the power rule, written for relative changes. It is the most useful single thing to know about a formula with a power in it:

- The area of a circle goes with r². A radius measured 1 per cent too large gives an area 2 per cent too large.
- The power that the godwit spends on drag goes with v³. Flying 1 per cent faster costs 3 per cent more of it.
- The weight that a shelf carries before it sags by a given amount goes with the cube of its thickness. A board 1 per cent thicker carries 3 per cent more.

{% include figure.html name="pow-fan" caption="The powers x, x², x³ and x⁴ near the point (1, 1), with their tangent lines there. All four pass through that point, with the slopes 1, 2, 3 and 4. The exponent is the slope at 1." %}

The rule is for small changes. For 1 per cent it is nearly exact: 1.01³ = 1.0303. For 10 per cent the cube gives 33.1 per cent and the rule 30. For a doubling the rule says "300 per cent more" and the truth is 700. Lesson 5.8 gave the test: the rule is good while n times the relative change is small.

### Step 4: Negative exponents and roots

The four derivatives of lesson 9.1 included two that are not whole powers, and written as powers they obey the same rule:

$$\begin{aligned} \frac1x = x^{-1} \;&\longrightarrow\; -\frac{1}{x^2} = (-1)\,x^{-2} \\[4pt] \sqrt{x} = x^{1/2} \;&\longrightarrow\; \frac{1}{2\sqrt{x}} = \tfrac12\,x^{-1/2} \end{aligned}$$

In both, the exponent has come down as a factor and has been lowered by one. That is no accident.

> For every exponent r, whole or not, positive or negative, and for positive x,
>
> $$\frac{d}{dx}\,x^r = r\,x^{r-1}$$

This lesson proves it for negative whole numbers and for the roots $$x^{1/n}$$, in the section on where the formulas come from. The other fractions follow in lesson 9.5. An exponent that is no fraction, such as $$\sqrt2$$, needs the logarithm and waits for lesson 9.6. You may use the rule for every exponent from now on.

It turns a whole family of functions into routine, on one condition: write them as powers first. The working has three moves. Rewrite as a power, apply the rule, and write the result back in the form that you started with.

| function | as a power | derivative | written back |
| --- | --- | --- | --- |
| $$\tfrac{5}{x^3}$$ | $$5x^{-3}$$ | $$-15x^{-4}$$ | $$-\tfrac{15}{x^4}$$ |
| $$\tfrac{1}{\sqrt{x}}$$ | $$x^{-1/2}$$ | $$-\tfrac12 x^{-3/2}$$ | $$-\tfrac{1}{2x\sqrt{x}}$$ |
| $$x^2\sqrt{x}$$ | $$x^{5/2}$$ | $$\tfrac52 x^{3/2}$$ | $$\tfrac52\,x\sqrt{x}$$ |
| $$\sqrt[3]{x}$$ | $$x^{1/3}$$ | $$\tfrac13 x^{-2/3}$$ | $$\tfrac{1}{3\sqrt[3]{x^2}}$$ |
| $$\tfrac{x^2 + 2}{x}$$ | $$x + 2x^{-1}$$ | $$1 - 2x^{-2}$$ | $$1 - \tfrac{2}{x^2}$$ |

Three things go wrong here more often than anywhere else in the lesson.

- **Lowering a negative exponent.** One less than −3 is −4, and not −2. A negative power becomes more negative: $$\tfrac{1}{x^3}$$ has a derivative with x⁴ in the bottom. The curve $$\tfrac{1}{x^3}$$ is steeper than it is high near 0, so the bottom must have grown.
- **The sign.** The exponent comes down with its sign. Every negative power of a positive x falls, so its derivative must be negative.
- **A constant in the bottom.** $$\tfrac{1}{2x^2}$$ is $$\tfrac12 x^{-2}$$ and not $$2x^{-2}$$. The 2 was dividing, and it goes on dividing.

Now the godwit can be finished. Written with powers, $$E(v) = 81\,v^{-2} + 0.0016\,v^2$$, and term by term

$$E'(v) = -162\,v^{-3} + 0.0032\,v = -\frac{162}{v^3} + 0.0032\,v$$

It is zero when the two terms cancel:

$$\begin{aligned} &0.0032\,v = \frac{162}{v^3} \\[4pt] &\Longrightarrow\quad v^4 = \frac{162}{0.0032} = 50625 \\[4pt] &\Longrightarrow\quad v = 15 \end{aligned}$$

because the square root of 50,625 is 225, and the square root of 225 is 15. Is it a valley? Use the sign, as in lesson 9.2. At 14 the derivative is −0.0590 + 0.0448 = −0.0142, so E is still falling. At 16 it is −0.0396 + 0.0512 = +0.0116, so E is rising. It falls, is level at 15 and rises: the lowest point. Its value is $$E(15) = \tfrac{81}{225} + 0.0016 \cdot 225 = 0.36 + 0.36 = 0.72$$ joules a metre.

The student's speed comes out the same way. $$P'(v) = -81\,v^{-2} + 0.0048\,v^2$$ is zero when $$v^4 = \tfrac{81}{0.0048} = 16875$$, at v = 11.40.

At the best speed for distance the two parts of E are equal, 0.36 and 0.36. At the best speed for time in the air the two parts of P are 7.11 and 2.37 watts, three to one. Both facts follow from the exponents and would be the same for any other numbers in place of 81 and 0.0016. Step 6 shows why.

### Step 5: A polynomial as a whole

Differentiate a polynomial and look at what has happened to it as a whole.

**The degree drops by one.** Every term loses one from its exponent, so a polynomial of degree n has a derivative of degree n − 1. Go on differentiating and the polynomial is used up:

$$\begin{aligned} &4x^3 - 5x^2 + 7x - 2 \;\to\; 12x^2 - 10x \\[4pt] &\quad {} + 7 \;\to\; 24x - 10 \;\to\; 24 \;\to\; 0 \end{aligned}$$

After n + 1 steps nothing is left. No other kind of function does this, and lesson 9.10 and Stage 11 will use it.

**The constant term vanishes.** That is the forgetting of lesson 9.2, seen in a formula: the constant moves the graph up and down and has no effect on any slope.

**The coefficient of x is the slope at 0.** Put x = 0 into the derivative and every term dies except the constant one: $$p'(0) = 7$$ here. So the two lowest terms of a polynomial, −2 + 7x, are its tangent line at 0. Near 0 a polynomial looks like its last two terms, and the higher powers are the correction.

**Hilltops and valleys are zeros of a polynomial of lower degree.** Lesson 3.6 stated without a reason that a polynomial of degree n has at most n − 1 turning points. Here is the reason. At a hilltop or in a valley the tangent line is level, so the derivative is zero there. The derivative is a polynomial of degree n − 1, and lesson 3.6 showed that such a polynomial has at most n − 1 zeros.

So the search for the level places of a polynomial is the solving of an equation that is one degree lower. For a cubic that is a quadratic, and lesson 1.8 solves it. Take

$$\begin{aligned} q(x) &= 2x^3 - 3x^2 - 12x + 5 \\[4pt] q'(x) &= 6x^2 - 6x - 12 = 6\,(x - 2)(x + 1) \end{aligned}$$

The derivative is zero at −1 and at 2. It is positive left of −1, negative between, and positive right of 2. So q rises to a hilltop at −1, where q(−1) = 12, falls to a valley at 2, where q(2) = −15, and rises again. The whole shape of the cubic has been read off a quadratic.

A level place need not exist. The polynomial p of Step 1 has the derivative 12x² − 10x + 7, whose discriminant 100 − 336 is negative. It is never zero, and it is positive at 0, so it is positive everywhere: p rises all the way.

{% include viz.html type="function-plot" family="termwise" caption="A cubic, drawn thick, and its derivative, drawn thin. Change one coefficient at a time. Watch which coefficient moves the thick curve without changing the thin one, and how far c has to be raised before the hilltop and the valley of the cubic merge and disappear." %}

### Step 6: Which letter is the variable

A formula from physics or from a paper has several letters in it, and a derivative is always taken with respect to one of them. The others are held fixed for the moment, and a letter that is held fixed is a constant, whatever it is called.

The energy of a moving car is $$E = \tfrac12 m v^2$$, with the mass m and the speed v. Two different questions can be asked of it.

$$\frac{dE}{dv} = m\,v \qquad\qquad \frac{dE}{dm} = \tfrac12 v^2$$

In the first, m is a constant factor and v² gives 2v. In the second, $$\tfrac12 v^2$$ is the constant factor and m gives 1. The first says how the energy answers to more speed, and the second how it answers to more load. In the language of per cents: 1 per cent more speed is 2 per cent more energy, and 1 per cent more load is 1 per cent more.

This is where the notation of Leibniz earns its place. $$E'$$ does not say which question was asked. $$\tfrac{dE}{dv}$$ does.

A few consequences are worth saying aloud.

- **A number that looks complicated is still a constant.** $$\tfrac{d}{dx}\,\pi^2 = 0$$, and not 2π. There is no x in π².
- **A letter that does not depend on the variable is a constant.** $$\tfrac{d}{dx}\,(a^3 + a\,x^2) = 2a\,x$$. The same expression differentiated with respect to a gives 3a² + x².
- **When in doubt, ask what is being varied.** A derivative answers "what happens to this if I change that, and leave everything else alone?" The sentence names the variable.

Now the godwit in letters. Write the model as $$P(v) = \tfrac{A}{v} + B\,v^3$$, where A measures the cost of staying up and B the cost of drag. With respect to v both are constants:

$$\begin{aligned} P'(v) &= -\frac{A}{v^2} + 3B\,v^2 = 0 \;\Longrightarrow\; v^4 = \frac{A}{3B} \\[4pt] E'(v) &= -\frac{2A}{v^3} + 2B\,v = 0 \;\Longrightarrow\; v^4 = \frac{A}{B} \end{aligned}$$

Divide one by the other, and A and B cancel. The fourth power of the ratio of the two speeds is 3:

$$\frac{v_{\text{distance}}}{v_{\text{time}}} = \sqrt[4]{3} = 1.316$$

That answers the question of the opening. The best speed for distance is 32 per cent above the best speed for staying up, for every flyer that this model describes, a godwit, a goose or a small aircraft. A table could never have shown that. It shows one bird at a time.

The letters answer the last question too. The cost of staying up grows with the square of the weight that has to be held up. A godwit that has burnt a fifth of her take-off weight has an A that is 0.8² = 0.64 times the old one. Her best speed goes with the fourth root of A, so it falls by the factor $$\sqrt[4]{0.64} = 0.894$$: from 15 to 13.4 metres a second. She should slow down as she gets lighter, and by how much is now a formula and not a guess.

### Step 7: Where the three rules stop

The rules are so quick that the hand applies them to things they do not cover. Four cases come up all the time, and each can be caught with the same test.

**A product.** x² · x³ is x⁵, with the derivative 5x⁴. The product of the two derivatives is 2x · 3x² = 6x³. That is a different function. The derivative of a product is not the product of the derivatives. When a product can be multiplied out, do so, and differentiate the sum. Lesson 9.4 gives the rule for when it cannot.

**A power of a bracket.** (x² + 1)³ is not a power of x. Treating the bracket as if it were x gives 3(x² + 1)², and that is wrong. Multiplied out,

$$\begin{aligned} &(x^2 + 1)^3 = x^6 + 3x^4 + 3x^2 + 1 \; \\[4pt] &\quad \longrightarrow\; 6x^5 + 12x^3 + 6x = 6x\,(x^2 + 1)^2 \end{aligned}$$

The guess misses a factor 2x, which is the derivative of the inside. Lesson 9.2 met the simplest case of that factor, the k in $$k \cdot f'(kx + c)$$: for (2x + 1)³ it gives 2 · 3(2x + 1)² = 6(2x + 1)². Lesson 9.5 gives the rule for every inside.

**The variable in the exponent.** 2ˣ is not a power of x. It is a power of 2. The power rule would give $$x \cdot 2^{x-1}$$, which is 0 at x = 0. But 2ˣ is rising at 0: a problem of lesson 8.2 found that its difference quotient there goes to 0.693. The power rule is for a fixed exponent and a moving base. A moving exponent is the business of lesson 9.6.

**A quotient.** $$\tfrac{x^2 + 2}{x}$$ could be divided out in Step 4, because the bottom was a single power. $$\tfrac{x}{x^2 + 1}$$ cannot, and the derivative of a quotient is not the quotient of the derivatives. Lesson 9.4 again.

**The test.** For each of these, and for any derivative that you are unsure of, compute one difference quotient with a small step and compare. For (x² + 1)³ at x = 1: the value is 8, and at 1.001 it is 8.024036. The quotient is 24.04. The wrong formula gives 3 · 2² = 12 and the right one 6 · 1 · 2² = 24. A calculator settles in ten seconds what an argument about rules may not.

## Where the formula comes from

Lesson 9.1 worked with sums and multiples informally. Here they are made official, the power rule is recalled, and it is carried to negative exponents and to roots. All of it rests on the definition of the derivative and the limit laws of lesson 8.3.

**The sum rule.** Let f and g both have a derivative at x. The difference quotient of f + g at x is

$$\begin{aligned} & \frac{\bigl(f(x+h) + g(x+h)\bigr) - \bigl(f(x) + g(x)\bigr)}{h} \\[4pt] & \qquad = \frac{f(x+h) - f(x)}{h} + \frac{g(x+h) - g(x)}{h} \end{aligned}$$

Nothing was done but to sort the top into the change of f and the change of g. As h goes to 0, the first fraction goes to $$f'(x)$$ and the second to $$g'(x)$$. By the limit law for sums, the left side goes to $$f'(x) + g'(x)$$.

The rule holds for three terms or for thirty, by using it again and again. It needs both derivatives to exist. A sum can have a derivative where its parts have none: $$\lvert x \rvert + (-\lvert x \rvert)$$ is the function 0, which is as smooth as a function can be, and neither part has a derivative at 0. The rule says nothing about such a place, because its condition fails there.

**The multiple rule.** The difference quotient of c · f is

$$\frac{c \cdot f(x+h) - c \cdot f(x)}{h} = c \cdot \frac{f(x+h) - f(x)}{h}$$

and by the limit law for a constant multiple it goes to $$c \cdot f'(x)$$.

**Whole powers.** The binomial theorem of lesson 5.8 gives all of (x + h)ⁿ at once:

$$(x+h)^n = x^n + n\,x^{n-1}h + \binom{n}{2}x^{n-2}h^2 + \dots + h^n$$

Subtract xⁿ and divide by h:

$$\frac{(x+h)^n - x^n}{h} = n\,x^{n-1} + \binom{n}{2}x^{n-2}h + \dots + h^{n-1}$$

On the right stand n terms. Every one after the first still carries a factor h and goes to 0. There is a fixed number of them, so their sum goes to 0 as well, and the limit is $$n\,x^{n-1}$$. This is the proof of lesson 9.1 with x in place of a. It holds for every x, positive, negative or 0.

**Negative whole powers.** Take $$f(x) = \tfrac{1}{x^n}$$ for a whole number n and an x that is not 0. Put the two fractions of the difference quotient over a common bottom, the second of the four moves of lesson 9.1:

$$\begin{aligned} \frac{1}{h}\left(\frac{1}{(x+h)^n} - \frac{1}{x^n}\right) &= \frac{x^n - (x+h)^n}{h \cdot (x+h)^n\,x^n} \\[4pt] &= -\,\frac{(x+h)^n - x^n}{h} \\[4pt] &\quad \cdot \frac{1}{(x+h)^n\,x^n} \end{aligned}$$

The first factor is the difference quotient of xⁿ, and it goes to $$n\,x^{n-1}$$. In the second, (x + h)ⁿ goes to xⁿ, so the factor goes to $$\tfrac{1}{x^{2n}}$$. By the product law

$$\frac{d}{dx}\,\frac{1}{x^n} = -\,\frac{n\,x^{n-1}}{x^{2n}} = -\,n\,x^{-n-1}$$

That is the power rule with the exponent −n: the exponent came down, and −n − 1 is one less than −n. A check with numbers, for n = 3 at x = 2: the formula gives $$-\tfrac{3}{16} = -0.1875$$. The quotient with the step 0.001 is $$\tfrac{2.001^{-3} - 2^{-3}}{0.001} = -0.1873$$. ✓

**Roots.** Take $$f(x) = \sqrt[n]{x}$$ for a positive x. Write $$u = \sqrt[n]{x+h}$$ and $$w = \sqrt[n]{x}$$, so that uⁿ = x + h and wⁿ = x. Then h = uⁿ − wⁿ, and the difference quotient is

$$\frac{u - w}{u^n - w^n}$$

The bottom has the factor u − w. A problem of lesson 5.9 took it out, and lesson 9.1 used the result for its second proof of the power rule:

$$\begin{aligned} &u^n - w^n = (u - w) \\[4pt] &\quad \cdot \bigl(u^{n-1} + u^{n-2}w + \dots + u\,w^{n-2} + w^{n-1}\bigr) \end{aligned}$$

Cancel u − w, which is not 0 while h is not 0:

$$\frac{u - w}{u^n - w^n} = \frac{1}{u^{n-1} + u^{n-2}w + \dots + w^{n-1}}$$

For n = 2 this is the move with the partner from lesson 9.1, $$\tfrac{1}{\sqrt{x+h} + \sqrt{x}}$$. Now let h go to 0. Does u go to w? The same formula says so. All n terms of the bracket are positive, and the last is $$w^{n-1}$$, so the bracket is larger than $$w^{n-1}$$, and

$$\lvert u - w \rvert = \frac{\lvert h \rvert}{u^{n-1} + \dots + w^{n-1}} < \frac{\lvert h \rvert}{w^{n-1}}$$

The right side goes to 0 with h, and it squeezes u − w to 0. So u goes to w, every one of the n terms of the bracket goes to $$w^{n-1}$$, and

$$\frac{d}{dx}\,\sqrt[n]{x} = \frac{1}{n\,w^{n-1}} = \frac1n\,x^{-\frac{n-1}{n}} = \frac1n\,x^{\frac1n - 1}$$

Again the exponent came down and was lowered by one. A check for the cube root at 8: the formula gives $$\tfrac13 \cdot 8^{-2/3} = \tfrac{1}{12} = 0.08333$$. The quotient with the step 0.03 is $$\tfrac{\sqrt[3]{8.03} - 2}{0.03} = 0.08323$$. ✓

**What is still owed.** Exponents such as $$\tfrac32$$ or −0.4 are roots of powers, and lesson 9.5 handles them in one line. An exponent such as $$\sqrt2$$ or π is no root of any whole power, and it waits for lesson 9.6. The result is the same in all cases, and you may use it.

**Why the terms of a best sum stand in a fixed ratio.** Take a sum of a falling and a rising power, $$S(v) = A\,v^{-a} + B\,v^{b}$$, with positive numbers A, B, a and b. Its derivative is zero where

$$a\,A\,v^{-a-1} = b\,B\,v^{b-1}$$

Multiply both sides by v. On the left stands a times the first term of S, on the right b times the second:

$$a \cdot \bigl(A\,v^{-a}\bigr) = b \cdot \bigl(B\,v^{b}\bigr)$$

So at the best point the two terms stand in the ratio b to a, whatever A and B are. For the godwit's power, a = 1 and b = 3: staying up costs three times as much as drag. For her energy a metre, a = 2 and b = 2: the two parts are equal. The exponents fix the shares, and the constants fix only the place.

**Rebuild, do not memorise.** If the power rule is gone from your head, write (x + h)(x + h)(x + h) and count the ways of taking a single h: three, each with x². If the sign for $$\tfrac1x$$ is gone, think of the curve: it falls. If you doubt any derivative at all, take a calculator and one small step. And if you are unsure whether a rule applies, ask whether the thing in front of you is a sum of constants times powers of the variable. If it is not, make it one, or wait for the next lessons.

## Worked by hand

### Example 1: A shelf that sags

**Asked.** A pine board 18 millimetres thick lies on two supports 0.8 metres apart and is filled from end to end with books, 25 kilograms of them. The theory of bending gives the sag y in millimetres at the distance x metres from the left support:

$$y(x) = 13.14\,\bigl(x^4 - 1.6\,x^3 + 0.512\,x\bigr)$$

(a) How steeply does the board slope at each place, and at the supports? (b) Where is the sag largest, and how large? (c) The owner accepts a sag of one part in 400 of the span, which the eye does not notice. Is the shelf good enough? What if the supports are moved to 1 metre apart and the longer board is filled with books in the same way? (For a span of L metres, with the same kind of board and the same load on each metre, the theory puts 2L in place of 1.6 and L³ in place of 0.512. The 13.14 stays.)

**Plan.** The slope of the board is the derivative of y, and y is a polynomial, so the three rules do it. The largest sag is at a level place, so look for the zeros of the derivative, and check that the place found lies on the board and is a largest value. For (c), keep the letters long enough to see how the sag depends on the span.

**Work.** (a) Term by term, with the factor 13.14 kept in front:

$$y'(x) = 13.14\,\bigl(4x^3 - 4.8\,x^2 + 0.512\bigr)$$

The sag is in millimetres and x in metres, so the unit of the derivative is millimetres for each metre along the board. At the left support, x = 0, only the constant term is left: 13.14 · 0.512 = 6.73 millimetres a metre. As a ratio of two lengths that is 0.00673, and the angle with that tangent is 0.39 degrees. A marble laid on the end of the shelf rolls towards the middle. The books do not visibly lean.

| x in m | y in mm | slope in mm/m |
| --- | --- | --- |
| 0 | 0 | 6.73 |
| 0.2 | 1.20 | 4.63 |
| 0.4 | 1.68 | 0 |
| 0.6 | 1.20 | −4.63 |
| 0.8 | 0 | −6.73 |

Check one entry before trusting the rest. The symmetric quotient of lesson 9.1 at 0.2, with y(0.201) = 1.202984 and y(0.199) = 1.193733, is $$\tfrac{0.009251}{0.002} = 4.63$$. ✓

(b) The table suggests the middle. To be sure, and to know that there is no second place, solve $$y'(x) = 0$$. The bracket is a cubic, and the table has handed over one zero, x = 0.4. Lesson 5.9 says that the factor x − 0.4 then divides it:

$$\begin{aligned} &4x^3 - 4.8\,x^2 + 0.512 \\[4pt] &\quad = (x - 0.4)\,\bigl(4x^2 - 3.2\,x - 1.28\bigr) \end{aligned}$$

Multiply out to check: 4x³ − 3.2x² − 1.28x − 1.6x² + 1.28x + 0.512, and the terms with x cancel. ✓ The quadratic factor is zero at

$$x = \frac{3.2 \pm \sqrt{10.24 + 20.48}}{8} = \frac{3.2 \pm 5.543}{8}$$

which is 1.093 or −0.293. Neither lies between 0 and 0.8. The formula has no idea where the board ends. It describes a curve that goes on to the left and to the right, and two of its three level places belong to a board that is not there.

On the board the slope is positive from 0 to 0.4 and negative from 0.4 to 0.8. The sag grows up to the middle and shrinks after it, so the middle has the largest sag:

$$\begin{aligned} y(0.4) &= 13.14\,(0.0256 - 0.1024 + 0.2048) \\[4pt] &= 13.14 \cdot 0.128 \\[4pt] &= 1.68 \text{ mm} \end{aligned}$$

(c) One part in 400 of 800 millimetres is 2 millimetres. The shelf sags 1.68 and passes.

For the longer span the formula has to be known in letters. With the span L it is $$y = k\,(x^4 - 2L\,x^3 + L^3 x)$$, where k = 13.14 depends on the wood, the cross-section of the board and the weight of the books on each metre, and not on L. (Put L = 0.8 and the numbers above come back.) At the middle,

$$y\!\left(\tfrac{L}{2}\right) = k\left(\tfrac{L^4}{16} - \tfrac{2L^4}{8} + \tfrac{L^4}{2}\right) = \tfrac{5}{16}\,k\,L^4$$

The largest sag goes with the fourth power of the span. From 0.8 to 1 metre the span grows by the factor 1.25, and the sag by 1.25⁴ = 2.44. Directly, with L = 1, it is $$\tfrac{5}{16} \cdot 13.14 = 4.11$$ millimetres. The limit is now 2.5. The shelf fails, and not narrowly.

**Close.** The per cent rule of Step 3 would have said: 25 per cent more span, four times 25, so 100 per cent more sag, 3.4 millimetres. The truth is 144 per cent more. The rule is for small changes and 25 per cent is not small when the exponent is 4. For a board that the joiner cut 1 centimetre too long it is excellent: 1.25 per cent more span, 5 per cent more sag by the rule, and 1.0125⁴ = 1.0509 in truth.

What would save the long shelf? The constant k goes with the inverse cube of the thickness. A board of 22 millimetres in place of 18 changes the sag by the factor $$\left(\tfrac{18}{22}\right)^3 = 0.548$$, to 2.25 millimetres, and the shelf passes again. Four millimetres of wood undo most of what 20 centimetres of span did. Whoever knows the two exponents, 4 and −3, knows where to spend the money.

**Answer:** (a) $$y' = 13.14\,(4x^3 - 4.8x^2 + 0.512)$$ millimetres a metre, which is 6.73 at the left support, −6.73 at the right one and 0 in the middle. (b) In the middle, 1.68 millimetres. (c) Yes at 0.8 metres. At 1 metre the sag is 4.11 millimetres against an allowed 2.5, and the shelf fails.

{% include figure.html name="pow-shelf" caption="Above, the loaded shelf, with the sag drawn 60 times too large. Below, its slope at each place. The slope is largest at the supports and passes through zero in the middle, where the sag is largest." %}

### Example 2: Your move. A thermometer made of platinum

The standard industrial thermometer is a coil of platinum wire whose resistance is read by a meter. At 0 °C the coil has exactly 100 ohms. Between 0 and 850 °C its resistance at the temperature T is

$$\begin{aligned} &R(T) = 100\,\bigl(1 + 0.0039083\,T \\[4pt] &\qquad {} - 0.0000005775\,T^2\bigr) \text{ ohms} \end{aligned}$$

(a) Find $$\tfrac{dR}{dT}$$. Give its unit and its values at 0, 100 and 400 °C.

(b) The meter resolves 0.01 ohm. What is the smallest step of temperature that the instrument can see at 0 °C, and at 400 °C?

(c) A cheap converter treats the coil as a straight line: it assumes 0.385 ohms for each degree, starting from 100 ohms at 0 °C. What does it show when the coil is really at 100 °C, and at 400 °C? Explain the second answer with the derivative.

(d) A coil from the factory has 100.04 ohms at 0 °C in place of 100, and by the formula all its resistances are too large by the same factor. The meter believes the formula with 100. What is the error in the temperature at 0 °C and at 400 °C?

Work each part before you open it.

<details class="check" markdown="1"><summary>Parts (a) and (b): the derivative and what the meter can see</summary>

(a) Multiply the 100 into the bracket, or leave it in front. Either way, term by term:

$$\begin{aligned} &\frac{dR}{dT} \\[4pt] &\quad = 100\,\bigl(0.0039083 - 2 \cdot 0.0000005775\,T\bigr) \\[4pt] &\quad = 0.39083 - 0.0001155\,T \end{aligned}$$

The unit is ohms for each degree. The values:

| T in °C | dR/dT |
| --- | --- |
| 0 | 0.39083 |
| 100 | 0.37928 |
| 400 | 0.34463 |

The derivative falls as the coil gets hotter. A degree at 400 °C moves the resistance by 12 per cent less than a degree at 0 °C.

(b) This is the factor reading of lesson 9.1, used backwards. A small change of temperature ΔT changes the resistance by about $$\tfrac{dR}{dT} \cdot \Delta T$$. The meter sees a change of 0.01 ohm or more, so the smallest visible step is

$$\Delta T = \frac{0.01}{dR/dT}$$

At 0 °C that is $$\tfrac{0.01}{0.39083} = 0.0256$$ degrees, and at 400 °C it is $$\tfrac{0.01}{0.34463} = 0.0290$$ degrees. The instrument is a little blinder when hot. Wherever the derivative of a sensor's curve is small, the sensor sees badly.

</details>

<details class="check" markdown="1"><summary>Parts (c) and (d): the straight line, and a coil that is slightly off</summary>

(c) First the true resistances, from the formula:

$$\begin{aligned} R(100) &= 100\,(1 + 0.39083 - 0.005775) = 138.51 \\[4pt] R(400) &= 100\,(1 + 1.56332 - 0.0924) = 247.09 \end{aligned}$$

The converter turns a resistance into $$\tfrac{R - 100}{0.385}$$ degrees. At a true 100 °C it shows $$\tfrac{38.51}{0.385} = 100.0$$. At a true 400 °C it shows $$\tfrac{147.09}{0.385} = 382.1$$. It reads 18 degrees too low.

Why is it right at 100 and so wrong at 400? The number 0.385 is the average slope of the curve between 0 and 100 °C: $$\tfrac{138.51 - 100}{100}$$. A line with the average slope of a stretch hits both ends of that stretch, so the converter is exact at 0 and at 100. Beyond 100 the derivative keeps falling, down to 0.345 at 400 °C. Each degree up there adds fewer ohms than the converter assumes, and the converter turns the missing ohms into missing degrees.

The true curve has the slope 0.385 at one temperature only: 0.39083 − 0.0001155 T = 0.385 gives T = 50.5 °C, in the middle of the stretch. Between 0 and 100 the converter is never off by much. It was built for that stretch, and its maker knew.

(d) The factor is $$\tfrac{100.04}{100} = 1.0004$$. Every resistance is too large by 0.04 per cent of itself. At 0 °C that is 0.04 ohms, and the meter turns it into

$$\Delta T = \frac{0.04}{0.39083} = 0.10 \text{ degrees}$$

At 400 °C the resistance 247.09 is too large by 0.0004 · 247.09 = 0.099 ohms, and

$$\Delta T = \frac{0.099}{0.34463} = 0.29 \text{ degrees}$$

The same fault of the same coil is almost three times as large at 400 °C. Two things work together: the error in ohms grows with the resistance, and the derivative that turns ohms back into degrees shrinks.

**Check.** For (a), one difference quotient: R(101) = 138.8847 and R(100) = 138.5055, a difference of 0.3792 for one degree, against 0.37928 at 100 and 0.37916 at 101. ✓

**Answer:** (a) $$\tfrac{dR}{dT} = 0.39083 - 0.0001155\,T$$ ohms a degree: 0.39083, 0.37928 and 0.34463. (b) 0.0256 degrees at 0 °C and 0.0290 degrees at 400 °C. (c) 100.0 °C and 382.1 °C, which is 18 degrees too low, because the slope at 400 °C is 0.345 and not 0.385. (d) 0.10 degrees at 0 °C and 0.29 degrees at 400 °C.

</details>

### Example 3: Off the usual path. Two rates multiplied

**Asked.** A bus company sells 16 thousand rides a day at 2 euros. It plans to raise the fare by 20 cents every year, and it expects to lose 800 rides a day with each rise. At what rate do its daily takings change at the start, and how do they go on?

**The wrong turn.** An analyst writes the two quantities as functions of the time t in years: the fare p(t) = 2 + 0.2t in euros, and the rides n(t) = 16 − 0.8t in thousands a day. The takings are the product, R = p · n. He differentiates each factor, which the rules of this lesson do at sight, and multiplies:

$$p'(t) \cdot n'(t) = 0.2 \cdot (-0.8) = -0.16$$

"The takings fall by 160 euros a day in each year. The plan loses money from the first day."

There are three warnings, and any one of them would have been enough.

The unit. $$p'$$ is in euros for each year, and $$n'$$ in thousand rides a day for each year. Their product is in thousand euros a day for each year squared. A rate of change of the takings must be in thousand euros a day for each year. The analyst's number is not a rate of the takings at all.

The size. In the first year the fare goes up by a tenth and the rides go down by a twentieth. A tenth more on each ride, with a twentieth of the rides lost, cannot be a loss.

The table. Three lines of arithmetic show the takings rising.

| year | fare | rides | takings |
| --- | --- | --- | --- |
| 0 | 2.00 | 16.0 | 32.00 |
| 1 | 2.20 | 15.2 | 33.44 |
| 2 | 2.40 | 14.4 | 34.56 |

**Plan.** The three rules cover sums of powers, and a product of two brackets is not one yet. Multiply out first. Then differentiate term by term.

**Work.**

$$\begin{aligned} R(t) &= (2 + 0.2t)(16 - 0.8t) \\[4pt] &= 32 - 1.6t + 3.2t - 0.16t^2 \\[4pt] &= 32 + 1.6t - 0.16t^2 \end{aligned}$$

$$R'(t) = 1.6 - 0.32t$$

At the start the takings rise at the rate of 1.6 thousand euros a day for each year. The table agrees: 1.44 in the first year, a little less than 1.6, because the rate is already falling. The rate is zero at t = 5, when the fare is 3 euros and the takings are R(5) = 32 + 8 − 4 = 36 thousand euros a day. After that each further rise loses money.

**Close.** Look at where the 1.6 came from. In the multiplying out it was 3.2 − 1.6, and each of the two has a meaning.

- 3.2 is 16 · 0.2: all 16 thousand rides pay 20 cents more. That is $$n \cdot p'$$.
- −1.6 is 2 · (−0.8): 800 rides are lost, and each would have paid 2 euros. That is $$p \cdot n'$$.

The takings are the area of a rectangle with the sides p and n. When one side grows and the other shrinks, the rectangle gains one strip and loses another. Those two strips are the rate. And the analyst's −0.16 is in the formula too, as the coefficient of t². It is the small corner where the two changes overlap, and it matters only for the way the rate itself changes. He kept the corner and threw away both strips. It is the square of lesson 9.1 again, with two different sides, and lesson 9.4 makes a rule of it.

The figure shows the first year. A full strip on top would be 16 by 0.2, which is 3.2. The strip at the side is 2 by 0.8, which is 1.6. The corner, 0.8 by 0.2 = 0.16, has to come off the top strip, because the riders who left do not pay the higher fare either. And 3.2 − 1.6 − 0.16 = 1.44, the change in the table.

*How to notice:* multiply the units of what you computed. A rate of a product has the unit of the product over the unit of the variable. If a time unit appears squared in the bottom, two rates were multiplied that should have been added with weights. And when two derivatives have been multiplied, test the answer against a table of three values before you say it aloud.

**Answer:** The takings rise at first, by 1.6 thousand euros a day for each year. The rate is $$R'(t) = 1.6 - 0.32t$$. The takings peak after 5 years at 36 thousand euros a day, with a fare of 3 euros, and fall after that.

{% include figure.html name="pow-fare" caption="The daily takings as a rectangle, rides by fare. In the first year the rectangle gains a strip on top and loses a strip at the side. The small dashed corner, 0.8 by 0.2, is the product of the two changes, and it belongs to neither rectangle." %}

## What people get wrong

- **"Bring the exponent down" works on anything with an exponent.** It works when the base moves and the exponent is fixed, as in x⁵. For 2ˣ the exponent moves, and the rule gives nonsense: $$x \cdot 2^{x-1}$$ is 0 at x = 0, where 2ˣ is plainly rising. *How to notice:* ask where the variable sits. If it sits upstairs, this lesson's rule is the wrong tool, and lesson 9.6 has the right one.
- **The derivative of π² is 2π.** π² is a number, 9.8696, and the graph of a number is a level line. The same goes for e³, for $$\sqrt7$$ and for a³ when a is not the variable. *How to notice:* before differentiating a term, look for the variable in it. If there is none, the derivative is 0.
- **The derivative of a product is the product of the derivatives.** It is not, and for a quotient neither. x · x has the derivative 2x, and 1 · 1 is 1. *How to notice:* the unit of the result is wrong, as in Example 3. When a product can be multiplied out, do so. When a quotient has a single power in the bottom, divide through.
- **One less than −3 is −2.** It is −4. Negative powers become more negative when they are differentiated, and a root $$x^{1/2}$$ becomes $$x^{-1/2}$$, which is one less and not one half less. *How to notice:* near 0 the curve $$\tfrac{1}{x^3}$$ gets steep faster than it gets high. Its derivative must have a higher power in the bottom, not a lower one.
- **The constant in the bottom comes up with the power.** $$\tfrac{1}{2x^2}$$ is $$\tfrac12\,x^{-2}$$. Written as $$2x^{-2}$$ it is four times too large. *How to notice:* put in x = 1 before and after rewriting. The value must be the same, here one half.
- **A sum is lowest where its terms are equal.** It is lowest where the rates of its terms cancel. For the godwit's energy the two terms happen to be equal at the best speed. For her power they stand three to one. *How to notice:* look at the exponents. The terms are equal at the best point only when the falling and the rising power have the same exponent, apart from the sign.
- **The per cent rule works for any change.** "n per cent for each per cent" is the tangent line, and it is good while n times the change is a small part of 100 per cent. A doubling of the wind is not a small change: the power in it rises by 700 per cent and not by 300. *How to notice:* compute the exact factor, here 2³, whenever the change is more than a few per cent.
- **A zero of the derivative is the place that was looked for.** It is a level place, which may be a lowest point, a highest point or neither, and it may lie outside the range that the problem allows, as two of the three did for the shelf. *How to notice:* check the sign of the derivative on both sides, and check that the place lies where the thing exists.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Differentiate at sight. Write nothing but the answer, and then test one of your answers with a difference quotient.

- (a) x⁷
- (b) 3x⁴ − 2x + 9
- (c) $$\tfrac12 x^6 - \tfrac15 x^5 + x$$
- (d) $$\tfrac{6}{x^2}$$
- (e) $$4\sqrt{x}$$
- (f) $$x^3 - \tfrac{1}{x^3}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 7x⁶.

(b) 12x³ − 2. The 9 leaves nothing behind.

(c) $$3x^5 - x^4 + 1$$. The fractions were chosen to cancel against the exponents: $$\tfrac12 \cdot 6 = 3$$ and $$\tfrac15 \cdot 5 = 1$$.

(d) $$6x^{-2}$$ gives $$-12x^{-3} = -\tfrac{12}{x^3}$$. The exponent −2 came down and became −3.

(e) $$4x^{1/2}$$ gives $$2x^{-1/2} = \tfrac{2}{\sqrt{x}}$$.

(f) $$x^3 - x^{-3}$$ gives $$3x^2 + 3x^{-4} = 3x^2 + \tfrac{3}{x^4}$$. The two minus signs, one in front of the term and one from the exponent, make a plus. That is right: $$-\tfrac{1}{x^3}$$ rises for positive x, from very negative values towards 0.

**Check.** For (c) at x = 2 the formula gives 96 − 16 + 1 = 81. The function has the value 32 − 6.4 + 2 = 27.6 at 2 and 27.608101 at 2.0001, so the quotient is 81.01. ✓

**Answer:** (a) 7x⁶. (b) 12x³ − 2. (c) $$3x^5 - x^4 + 1$$. (d) $$-\tfrac{12}{x^3}$$. (e) $$\tfrac{2}{\sqrt{x}}$$. (f) $$3x^2 + \tfrac{3}{x^4}$$.

</details>

**2.** None of these is a sum of powers as it stands. Rewrite each as one, differentiate, and write the result back in a form like the one you were given.

- (a) (2x − 3)²
- (b) x(x² + 4)
- (c) $$\tfrac{x^4 + 3x^2 - 2}{x^2}$$
- (d) $$\sqrt{x}\,(x - 1)$$
- (e) $$\tfrac{x + 1}{\sqrt{x}}$$
- (f) $$\tfrac{1}{4x^3}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 4x² − 12x + 9 gives 8x − 12. In the form of the question that is 4(2x − 3). Step 7 said that 2(2x − 3) alone would be wrong, by the factor 2 that is the derivative of the inside.

(b) x³ + 4x gives 3x² + 4.

(c) Divide each term of the top by x²: $$x^2 + 3 - 2x^{-2}$$. That gives $$2x + 4x^{-3} = 2x + \tfrac{4}{x^3}$$.

(d) $$x^{1/2} \cdot x = x^{3/2}$$, so the function is $$x^{3/2} - x^{1/2}$$. That gives $$\tfrac32 x^{1/2} - \tfrac12 x^{-1/2} = \tfrac32\sqrt{x} - \tfrac{1}{2\sqrt{x}}$$.

(e) $$x \cdot x^{-1/2} + x^{-1/2} = x^{1/2} + x^{-1/2}$$. That gives $$\tfrac12 x^{-1/2} - \tfrac12 x^{-3/2} = \tfrac{1}{2\sqrt{x}} - \tfrac{1}{2x\sqrt{x}}$$.

(f) $$\tfrac14 x^{-3}$$ gives $$-\tfrac34 x^{-4} = -\tfrac{3}{4x^4}$$. The 4 was in the bottom and stays there.

**Check.** For (c) at x = 2: 4 + 0.5 = 4.5. The function is $$\tfrac{16 + 12 - 2}{4} = 6.5$$ at 2, and 6.50045 at 2.0001, so the quotient is 4.5. ✓ For (d) at x = 4: 3 − 0.25 = 2.75, and the quotient with the step 0.0001 is 2.75002. ✓

**Answer:** (a) 8x − 12. (b) 3x² + 4. (c) $$2x + \tfrac{4}{x^3}$$. (d) $$\tfrac32\sqrt{x} - \tfrac{1}{2\sqrt{x}}$$. (e) $$\tfrac{1}{2\sqrt{x}} - \tfrac{1}{2x\sqrt{x}}$$. (f) $$-\tfrac{3}{4x^4}$$.

</details>

**3.** Let f(x) = x³ − 3x² − 9x + 7.

- (a) Find the places where the graph is level, with their heights. Which is a hilltop and which a valley?
- (b) Give the equation of the tangent line at x = 1.
- (c) At which places does the graph rise with the slope 15?
- (d) Where between the hilltop and the valley does the graph fall most steeply? How does that place lie between the two?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$f'(x) = 3x^2 - 6x - 9 = 3\,(x^2 - 2x - 3) = 3\,(x - 3)(x + 1)$$. The derivative is zero at −1 and at 3. It is positive left of −1, where both brackets are negative. It is negative between −1 and 3, and positive right of 3. So f rises to a hilltop at −1, falls to a valley at 3 and rises again. The heights are f(−1) = −1 − 3 + 9 + 7 = 12 and f(3) = 27 − 27 − 27 + 7 = −20.

(b) f(1) = 1 − 3 − 9 + 7 = −4 and $$f'(1) = 3 - 6 - 9 = -12$$. The tangent line is y = −4 − 12(x − 1), which is y = −12x + 8.

(c) Solve $$3x^2 - 6x - 9 = 15$$: x² − 2x − 8 = 0, so (x − 4)(x + 2) = 0. The places are −2 and 4, one on each rising part. The points are (−2, 5) and (4, −13).

(d) The steepest fall is where $$f'$$ is lowest. The derivative is a parabola that opens upwards, and its lowest point lies midway between its zeros, at x = 1, with the value −12. So the graph falls most steeply at the point (1, −4) of part (b), exactly half-way between the hilltop and the valley. That holds for every cubic with a hilltop and a valley, because its derivative is always a parabola, and a parabola is symmetric about its lowest or highest point.

{% include figure.html name="pow-cubic" caption="The cubic with its hilltop at −1, its valley at 3, and the tangent line at 1, where it falls most steeply. Below it, the derivative: a parabola with zeros at −1 and 3 and its lowest point half-way between them." %}

**Check.** f(1.001) = 1.003003 − 3.006003 − 9.009 + 7 = −4.012000, so the quotient at 1 is −12.00. ✓ The heights of (a) and of the middle: 12, −4 and −20. The middle point lies half-way in height as well, another sign of the symmetry.

**Answer:** (a) Hilltop at (−1, 12), valley at (3, −20). (b) y = −12x + 8. (c) At x = −2 and x = 4. (d) At x = 1, exactly midway, with the slope −12.

</details>

**4.** In each formula, differentiate with respect to the letter named, and say in a sentence what the result tells you.

- (a) The volume of a tin, V = πr²h. Find $$\tfrac{dV}{dr}$$ and $$\tfrac{dV}{dh}$$. For a tin with r = 4 cm and h = 10 cm: which adds more volume, one more millimetre of radius or one more millimetre of height, and by what factor?
- (b) The distance covered from a starting speed u with a steady acceleration a, $$s = u\,t + \tfrac12 a\,t^2$$. Find $$\tfrac{ds}{dt}$$, $$\tfrac{ds}{du}$$ and $$\tfrac{ds}{da}$$.
- (c) The pull between two masses, $$F = \tfrac{G\,M\,m}{r^2}$$. Find $$\tfrac{dF}{dr}$$ and write it with F itself.
- (d) The time of one swing of a mass m on a spring of stiffness k, $$T = 2\pi\sqrt{\tfrac{m}{k}}$$. Find $$\tfrac{dT}{dm}$$ and $$\tfrac{dT}{dk}$$, each written with T itself.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) With respect to r, the factor πh is constant: $$\tfrac{dV}{dr} = 2\pi r h$$. With respect to h, the factor πr² is constant: $$\tfrac{dV}{dh} = \pi r^2$$. For the tin: $$\tfrac{dV}{dr} = 2\pi \cdot 4 \cdot 10 = 251.3$$ cubic centimetres for each centimetre of radius, and $$\tfrac{dV}{dh} = 16\pi = 50.3$$ for each centimetre of height. A millimetre is a tenth of that: 25.1 against 5.0 cubic centimetres. The millimetre of radius is worth five times as much. The ratio of the two derivatives is $$\tfrac{2h}{r}$$, which is 5 here.

Both results are areas. 2πrh is the wall of the tin, and πr² its lid. A little more radius puts a thin layer on the wall, and a little more height puts a thin layer on the lid.

(b) $$\tfrac{ds}{dt} = u + a\,t$$, the speed at the time t. $$\tfrac{ds}{du} = t$$: each extra metre a second at the start is worth t more metres after t seconds. $$\tfrac{ds}{da} = \tfrac12 t^2$$: the worth of extra acceleration grows with the square of the time for which it has acted.

(c) $$F = G\,M\,m\,r^{-2}$$, so $$\tfrac{dF}{dr} = -2\,G\,M\,m\,r^{-3} = -\tfrac{2F}{r}$$. Divide by F: the relative change of the pull is −2 times the relative change of the distance. One per cent farther away, 2 per cent weaker.

(d) Write $$T = 2\pi\,k^{-1/2}\,m^{1/2}$$. With respect to m:

$$\frac{dT}{dm} = 2\pi\,k^{-1/2} \cdot \tfrac12 m^{-1/2} = \frac{T}{2m}$$

With respect to k:

$$\frac{dT}{dk} = 2\pi\,m^{1/2} \cdot \left(-\tfrac12\right) k^{-3/2} = -\frac{T}{2k}$$

One per cent more mass makes the swing half a per cent slower. A spring that is 1 per cent stiffer makes it half a per cent quicker.

**Check.** For (a) with numbers. One millimetre more radius: π · 4.1² · 10 − π · 4² · 10 = π · 8.1 = 25.4 cubic centimetres, against 25.1 from the derivative. The small gap is the corner, the term with the square of the step. One millimetre more height: π · 16 · 0.1 = 5.03, exactly as predicted, because V is a straight line in h.

**Answer:** (a) $$\tfrac{dV}{dr} = 2\pi r h$$ and $$\tfrac{dV}{dh} = \pi r^2$$. A millimetre of radius adds 25.1 cubic centimetres and a millimetre of height 5.0, a factor of 5. (b) u + at, then t, then $$\tfrac12 t^2$$. (c) $$-\tfrac{2F}{r}$$. (d) $$\tfrac{T}{2m}$$ and $$-\tfrac{T}{2k}$$.

</details>

**5.** A student hands in six derivatives. For each, decide whether it is right. If it is wrong, say which rule was misused, and give the right derivative if this lesson can.

- (a) $$\tfrac{d}{dx}\,(3x)^2 = 6x$$
- (b) $$\tfrac{d}{dx}\,\tfrac{5}{x^2} = \tfrac{5}{2x}$$
- (c) $$\tfrac{d}{dx}\,(x^3 + \pi^3) = 3x^2 + 3\pi^2$$
- (d) $$\tfrac{d}{dx}\,3^x = x \cdot 3^{x-1}$$
- (e) $$\tfrac{d}{dx}\,(x^2 + 3)(x - 1) = 2x \cdot 1 = 2x$$
- (f) $$\tfrac{d}{dx}\,\sqrt{9x} = \tfrac{3}{2\sqrt{x}}$$

<details class="check" markdown="1">
<summary>Solution</summary>

A test first, the same for all six: the difference quotient at x = 1 with the step 0.001, against what the student's formula gives at 1.

| line | quotient | student |
| --- | --- | --- |
| (a) | 18.01 | 6 |
| (b) | −9.99 | 2.5 |
| (c) | 3.003 | 32.6 |
| (d) | 3.30 | 1 |
| (e) | 4.002 | 2 |
| (f) | 1.4996 | 1.5 |

Five are wrong, and (f) is right. Now the reasons.

(a) The power rule was used on a bracket as if it were x. (3x)² = 9x², and the derivative is 18x. The missing factor 3 is the derivative of the inside.

(b) The derivative of the bottom was put in the bottom. $$5x^{-2}$$ gives $$-10x^{-3} = -\tfrac{10}{x^3}$$. Even the sign of the student's answer is wrong: $$\tfrac{5}{x^2}$$ falls for positive x.

(c) π³ is a number, and its derivative is 0. The right answer is 3x².

(d) The power rule was used with the variable in the exponent. 3ˣ is not a power of x. This lesson cannot give its derivative. The quotient says that at 1 it is near 3.30, and lesson 9.6 will find the formula.

(e) The derivatives of the two factors were multiplied. Multiply out first: x³ − x² + 3x − 3 gives 3x² − 2x + 3, which is 4 at x = 1.

(f) $$\sqrt{9x} = 3\sqrt{x} = 3x^{1/2}$$, and the derivative is $$\tfrac32 x^{-1/2} = \tfrac{3}{2\sqrt{x}}$$. Right. A set of exercises in which every line is wrong would be easier than real work, where most lines are right and you have to find the one that is not.

**Check.** The quotients, written out for (a) and (b): $$\tfrac{3.003^2 - 9}{0.001} = \tfrac{0.018009}{0.001} = 18.01$$, and $$\tfrac{5/1.001^2 - 5}{0.001} = \tfrac{-0.009985}{0.001} = -9.99$$. The right formulas give 18 and −10. ✓

**Answer:** (a) Wrong: 18x. (b) Wrong: $$-\tfrac{10}{x^3}$$. (c) Wrong: 3x². (d) Wrong, and not a case for the power rule at all. (e) Wrong: 3x² − 2x + 3. (f) Right.

</details>

### In the wild

**6.** A search engine keeps, for every word, a sorted list of the numbers of the documents that contain the word. A list is stored so that it can only be read forwards. To find out whether one document is in a list of n = 1,000,000 entries, the engine should not have to read up to a million of them. So every b-th entry carries a skip pointer that leads b entries ahead. A search follows skip pointers as long as they do not overshoot, and then walks single steps, at most b of them. In the worst case that takes about

$$C(b) = \frac{n}{b} + b$$

steps.

- (a) Treat b as a variable that can take every positive value. Find $$\tfrac{dC}{db}$$, the best b and the cost there.
- (b) One engineer sets b = 500 by mistake, and another sets b = 2,000. How much worse is each than the best? Explain with the derivative why a mistake by a factor of 2 costs so little.
- (c) Following a skip pointer turns out to cost 5 times as much as a single step, because the pointer leads to a part of the list that is not in fast memory. The cost is now $$\tfrac{5n}{b} + b$$. Find the new best b and its cost. What does b = 1,000 cost now?
- (d) At the best b, in (a) and in (c), compare the two terms of the cost. For the godwit's power the two terms stood three to one. Why not here?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$C(b) = n\,b^{-1} + b$$, so

$$\frac{dC}{db} = -\frac{n}{b^2} + 1$$

It is zero when b² = n, at $$b = \sqrt{n} = 1000$$. For smaller b the derivative is negative and for larger b positive, so this is the lowest point. The cost there is 1,000 + 1,000 = 2,000 steps in place of up to a million.

(b) C(500) = 2,000 + 500 = 2,500 and C(2,000) = 500 + 2,000 = 2,500. Each is 25 per cent worse than the best, for a setting that is wrong by a factor of 2.

The reason is the level tangent. At the best b the derivative is 0, so a small error in b changes the cost by nearly nothing: the change of the cost is the derivative times the error, and the derivative is zero. Only the bend of the curve costs anything, and it takes a large error for the bend to be felt. A factor of 2 is such a large error, and there the two terms finish the explanation. At the best b they are equal. A setting that is wrong by a factor of 2 halves one of them and doubles the other, so 1 + 1 becomes 0.5 + 2, which is 2.5 in place of 2. A setting of b = 1,024, convenient for a computer, costs 2,000.6.

Far from the best value it is different. At b = 250 the derivative is $$-\tfrac{1000000}{62500} + 1 = -15$$: each entry added to the block saves 15 steps. There the setting matters a great deal.

{% include figure.html name="pow-skip" caption="The worst-case cost of a search against the distance b between skip pointers. The bottom of the curve is wide and flat: between 500 and 2,000 the cost stays within a quarter of the best." %}

(c) $$\tfrac{dC}{db} = -\tfrac{5n}{b^2} + 1 = 0$$ gives $$b = \sqrt{5n} = \sqrt{5{,}000{,}000} = 2236$$. The cost is $$\tfrac{5{,}000{,}000}{2236} + 2236 = 2236 + 2236 = 4472$$ single steps. With b = 1,000 the cost would be 5,000 + 1,000 = 6,000, which is 34 per cent more. Dearer skips call for fewer of them.

(d) In both cases the two terms are equal at the best b: 1,000 and 1,000, then 2,236 and 2,236. The section on where the formulas come from showed that the terms $$A\,v^{-a}$$ and $$B\,v^{b}$$ stand in the ratio b to a at the best point. Here the exponents are −1 and 1, so the ratio is 1 to 1. For the godwit's power they were −1 and 3.

**Check.** One step to each side of 1,000: C(999) = 1,001.001 + 999 = 2,000.001 and C(1,001) = 999.001 + 1,001 = 2,000.001. Both are above 2,000, and by a thousandth of a step, which shows how flat the bottom is. ✓

**Answer:** (a) $$\tfrac{dC}{db} = 1 - \tfrac{n}{b^2}$$; best b = 1,000, cost 2,000. (b) 2,500 each, 25 per cent worse; at the best point the derivative is zero, so small errors in b cost almost nothing. (c) b = 2,236, cost 4,472; b = 1,000 would cost 6,000. (d) Equal in both cases, because the exponents are −1 and 1.

</details>

**7.** Two argon atoms at the distance r from each other have the energy

$$U(r) = 4\varepsilon\left[\left(\frac{\sigma}{r}\right)^{12} - \left(\frac{\sigma}{r}\right)^{6}\right]$$

with ε = 0.0104 electronvolts and σ = 0.340 nanometres. The first term is the push of two atoms that are too close, and the second the weak pull between atoms at a distance. The force between them is $$F = -\tfrac{dU}{dr}$$. A positive F pushes the atoms apart.

- (a) Write U as a sum of two powers of r, and find F(r).
- (b) At r = σ the energy is 0. Is the force 0 there?
- (c) At what distance is the force 0? What is the energy there?
- (d) At what distance is the pull strongest, and how strong is it? What happens to a pair that is pulled apart with a larger force?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The letters ε and σ are constants. $$U(r) = 4\varepsilon\sigma^{12}\,r^{-12} - 4\varepsilon\sigma^{6}\,r^{-6}$$, and term by term

$$\frac{dU}{dr} = -48\,\varepsilon\sigma^{12}\,r^{-13} + 24\,\varepsilon\sigma^{6}\,r^{-7}$$

The force is the negative of that. It is easiest to use with the powers of $$\tfrac{\sigma}{r}$$ put back:

$$F(r) = \frac{24\,\varepsilon}{r}\left[\,2\left(\frac{\sigma}{r}\right)^{12} - \left(\frac{\sigma}{r}\right)^{6}\right]$$

(b) No. At r = σ both powers are 1, the bracket is 2 − 1 = 1, and

$$\begin{aligned} F(\sigma) &= \frac{24 \cdot 0.0104}{0.340} \\[4pt] &= 0.734 \text{ electronvolts a nanometre} \end{aligned}$$

The atoms are pushed apart, hard. A zero of the energy is a place where its graph crosses the axis. The force asks for the slope of the graph, and the graph crosses the axis steeply. Value and slope are different questions, here as in lesson 9.2.

(c) The bracket is zero when $$2\left(\tfrac{\sigma}{r}\right)^{12} = \left(\tfrac{\sigma}{r}\right)^{6}$$. Divide by the sixth power, which is not 0: $$\left(\tfrac{\sigma}{r}\right)^{6} = \tfrac12$$, so r⁶ = 2σ⁶ and

$$r_0 = \sqrt[6]{2}\,\sigma = 1.1225 \cdot 0.340 = 0.382 \text{ nanometres}$$

There the sixth power is $$\tfrac12$$ and the twelfth $$\tfrac14$$, and $$U = 4\varepsilon\left(\tfrac14 - \tfrac12\right) = -\varepsilon = -0.0104$$ electronvolts. For smaller r the force is positive and for larger r negative: the atoms are pushed back to r₀ from both sides. That is a valley of the energy, and the pair rests in it. It takes the energy ε to pull the two apart for good.

At r₀ the two terms of U are ε and −2ε. They are not equal in size. Their rates are: the exponents are 12 and 6, and 12 · ε = 6 · 2ε.

(d) The pull is strongest where F is lowest, at a level place of F. Differentiate the force, written as a sum of powers:

$$\begin{aligned} F(r) &= 48\,\varepsilon\sigma^{12}\,r^{-13} - 24\,\varepsilon\sigma^{6}\,r^{-7} \\[4pt] F'(r) &= -624\,\varepsilon\sigma^{12}\,r^{-14} + 168\,\varepsilon\sigma^{6}\,r^{-8} \end{aligned}$$

$$\begin{aligned} F'(r) = 0 \;&\Longrightarrow\; r^6 = \frac{624}{168}\,\sigma^6 = \frac{26}{7}\,\sigma^6 \\[4pt] &\Longrightarrow\; r = 1.2445\,\sigma = 0.423 \text{ nanometres} \end{aligned}$$

There $$\left(\tfrac{\sigma}{r}\right)^6 = \tfrac{7}{26} = 0.2692$$ and the twelfth power is 0.0725, so

$$\begin{aligned} F &= \frac{24 \cdot 0.0104}{0.423}\,\bigl(2 \cdot 0.0725 - 0.2692\bigr) \\[4pt] &= 0.590 \cdot (-0.1242) \\[4pt] &= -0.0733 \text{ electronvolts a nanometre} \end{aligned}$$

That is the strongest pull that the pair can answer with, about 12 piconewtons. Pulled apart with less, the atoms settle at a distance between 0.382 and 0.423 nanometres, where their pull balances the outside force. Pulled with more, no distance balances it, and the pair comes apart.

{% include figure.html name="pow-argon" caption="Above, the energy of two argon atoms against their distance. Below, the force. The force is zero at the bottom of the valley of the energy, not where the energy crosses zero, and the pull is strongest a little farther out." %}

**Check.** The slope of U at 0.40 nanometres by a difference quotient: U(0.4001) − U(0.4000), divided by 0.0001, is 0.0579. The formula for F gives $$\tfrac{0.2496}{0.40}\,(2 \cdot 0.14224 - 0.37715) = -0.0578$$, and F is the negative of the slope. ✓ The measured spacing of neighbouring atoms in solid argon lies between 0.37 and 0.39 nanometres, depending on the temperature.

**Answer:** (a) $$F(r) = \tfrac{24\varepsilon}{r}\left[2\left(\tfrac{\sigma}{r}\right)^{12} - \left(\tfrac{\sigma}{r}\right)^{6}\right]$$. (b) No: 0.734 electronvolts a nanometre, pushing apart. (c) At $$r_0 = \sqrt[6]{2}\,\sigma = 0.382$$ nanometres, where U = −0.0104 electronvolts. (d) At 0.423 nanometres, with 0.0733 electronvolts a nanometre; a larger force separates the pair.

</details>

**8.** The power that a glowing furnace radiates goes with the fourth power of its temperature T in kelvin. An instrument outside measures the radiation P that comes through a window and computes the temperature as $$T = c\,P^{1/4}$$, with a constant c that was set when the window was clean. The furnace is at 1,500 kelvin.

- (a) Find $$\tfrac{dT}{dP}$$ and write it with T and P. The window now absorbs 2 per cent of the radiation. By how many kelvin is the reading off?
- (b) Later the window is covered with soot and lets only half the radiation through. What does the per cent rule say about the reading, and what is true?
- (c) The other direction: the heat that the furnace loses by radiation goes with T⁴. The operator runs it 15 kelvin hotter than needed. By what per cent does that loss rise?
- (d) One law, P goes with T⁴, makes the instrument forgiving and the fuel bill unforgiving. Say why in two sentences.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\tfrac{dT}{dP} = \tfrac14\,c\,P^{-3/4}$$. Since $$c\,P^{1/4}$$ is T, this is $$\tfrac{T}{4P}$$. For a small change, ΔT is about $$\tfrac{T}{4P} \cdot \Delta P$$, or

$$\frac{\Delta T}{T} \approx \frac14 \cdot \frac{\Delta P}{P}$$

A loss of 2 per cent of the radiation lowers the reading by half a per cent: 0.005 · 1,500 = 7.5 kelvin too low.

(b) The rule would say: 50 per cent less radiation, a quarter of that, 12.5 per cent, so 187.5 kelvin too low. The truth: the reading is multiplied by $$0.5^{1/4} = 0.8409$$ and shows 1,261 kelvin, which is 239 kelvin too low. A halving is not a small change, and here the rule errs on the comfortable side.

(c) 15 kelvin is 1 per cent of 1,500. With the exponent 4 the loss rises by about 4 per cent. Exactly: 1.01⁴ = 1.0406.

(d) From temperature to power the exponent is 4, and a relative change is multiplied by 4. From power back to temperature the exponent is $$\tfrac14$$, and a relative change is divided by 4. The two functions undo each other, and so do their factors.

**Check.** For (a) exactly: $$0.98^{1/4} = 0.99496$$, and 1,500 · (1 − 0.99496) = 7.56 kelvin, against 7.5 from the rule. ✓

**Answer:** (a) $$\tfrac{dT}{dP} = \tfrac{T}{4P}$$; the reading is 7.5 kelvin too low. (b) The rule says 187.5 kelvin too low, and the truth is 239 kelvin. (c) By 4 per cent. (d) The exponent 4 multiplies relative changes by 4 on the way from T to P, and the exponent one quarter divides them by 4 on the way back.

</details>

**9.** A load cell turns a weight into a voltage, and the voltage should be proportional to the load: y = w · x, with x in kilograms and y in millivolts. Three test loads give

| load x | 1 | 2 | 4 |
| --- | --- | --- | --- |
| reading y | 3.0 | 3.6 | 8.4 |

No single w fits all three, because the readings are noisy. The method of least squares takes the w for which the sum of the squared misses is smallest:

$$S(w) = (3.0 - w)^2 + (3.6 - 2w)^2 + (8.4 - 4w)^2$$

- (a) Write S(w) as a quadratic in w, and find the best w and the smallest S.
- (b) A colleague takes the three ratios of reading to load and averages them. What w does she get, and what is S for it?
- (c) Do part (a) in letters, for the loads x₁ to xₙ and the readings y₁ to yₙ. Which letters are constants? Give the formula for the best w.
- (d) The two recipes give different answers. Is one of them wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Multiply out the three squares:

$$\begin{aligned} S(w) &= (9 - 6w + w^2) + (12.96 - 14.4w + 4w^2) \\[4pt] & \qquad + (70.56 - 67.2w + 16w^2) \\[4pt] &= 92.52 - 87.6\,w + 21\,w^2 \end{aligned}$$

$$\begin{aligned} &S'(w) = -87.6 + 42\,w = 0 \\[4pt] &\Longrightarrow\quad w = \frac{87.6}{42} = 2.086 \end{aligned}$$

The derivative is negative below that and positive above, so it is the lowest point. The smallest value is $$S = 92.52 - \tfrac{87.6^2}{84} = 92.52 - 91.354 = 1.166$$. (The lowest point of c + bw + aw² is $$c - \tfrac{b^2}{4a}$$, from completing the square in lesson 1.8.)

(b) The ratios are 3.0, 1.8 and 2.1, and their average is 2.3. For it, S(2.3) = 92.52 − 201.48 + 111.09 = 2.13. Her sum of squared misses is nearly twice the smallest possible.

(c) The data are constants: every x and every y is a number that was measured and no longer moves. The only variable is w.

$$\begin{aligned} S(w) &= \sum (y_i - w\,x_i)^2 \\[4pt] &= \sum y_i^2 - 2w \sum x_i y_i + w^2 \sum x_i^2 \end{aligned}$$

The three sums are numbers. By the three rules,

$$\begin{aligned} &S'(w) = -2\sum x_i y_i + 2w \sum x_i^2 = 0 \\[4pt] &\Longrightarrow\quad w = \frac{\sum x_i y_i}{\sum x_i^2} \end{aligned}$$

For the three loads: $$\sum x_i y_i = 3.0 + 7.2 + 33.6 = 43.8$$ and $$\sum x_i^2 = 1 + 4 + 16 = 21$$, and $$\tfrac{43.8}{21} = 2.086$$ again.

(d) Neither is wrong as arithmetic. They answer different questions. Least squares counts a miss of one millivolt the same at every load. In its formula each reading enters multiplied by its load, so the heavy loads have the largest say. The average of the ratios gives every test the same say, and the 1 kilogram test, with its ratio of 3.0, pulls the answer up.

Which is better depends on the noise. If every reading is off by about the same number of millivolts, as with electrical noise, then the ratio at the smallest load is the least reliable of the three, and least squares is the better choice. If the noise grows in proportion to the load, the average of the ratios is reasonable. The derivative finds the best value of the function that it is given. It cannot say which function to give it. That was the student's trouble with the godwit as well.

**Check.** Exactly, the best w is $$\tfrac{87.6}{42} = \tfrac{73}{35}$$. The three misses are then $$3 - \tfrac{73}{35} = \tfrac{32}{35}$$, $$3.6 - \tfrac{146}{35} = -\tfrac{20}{35}$$ and $$8.4 - \tfrac{292}{35} = \tfrac{2}{35}$$. The condition $$S'(w) = 0$$ says that the misses, each multiplied by its load, add up to zero: 32 − 2 · 20 + 4 · 2 = 0, in thirty-fifths. ✓

**Answer:** (a) S(w) = 92.52 − 87.6w + 21w², best w = 2.086, smallest S = 1.166. (b) w = 2.3 with S = 2.13. (c) The data are constants and w is the variable: $$w = \tfrac{\sum x_i y_i}{\sum x_i^2}$$. (d) No. They are best for different measures of the miss, and the noise decides which measure fits.

</details>

**10.** A camera runs on a cable along the side line of a football pitch. From the moment at which it passes the halfway line, its position for the next 5 seconds is

$$s(t) = 0.5\,t^3 - 4.5\,t^2 + 12\,t$$

metres beyond the line, with t in seconds.

- (a) Find the velocity. When is the camera at rest?
- (b) When does it move backwards, and what is its highest backward speed?
- (c) Where is it after 5 seconds, and how far has it travelled in those 5 seconds?
- (d) A report says: "average speed 2 metres a second". Is that right?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$v(t) = s'(t) = 1.5\,t^2 - 9\,t + 12 = 1.5\,(t^2 - 6t + 8) = 1.5\,(t - 2)(t - 4)$$. The camera is at rest at t = 2 and at t = 4.

(b) The velocity is negative between 2 and 4 seconds, where one bracket is positive and the other negative. The velocity is a parabola that opens upwards, lowest midway between its zeros, at t = 3: v(3) = 13.5 − 27 + 12 = −1.5. The highest backward speed is 1.5 metres a second.

(c) s(5) = 62.5 − 112.5 + 60 = 10: it is 10 metres beyond the line. For the distance travelled, the path has to be cut at the turning points, the zeros of the velocity.

| t | 0 | 2 | 4 | 5 |
| --- | --- | --- | --- | --- |
| s(t) | 0 | 10 | 8 | 10 |

It runs 10 metres forwards, 2 metres back and 2 metres forwards again: 14 metres.

(d) It depends on what "speed" means, and the report mixes two things. The change of position divided by the time is $$\tfrac{10}{5} = 2$$ metres a second: the average velocity. The distance travelled divided by the time is $$\tfrac{14}{5} = 2.8$$ metres a second: the average speed. A motor that has to be cooled, or a cable that wears, cares about the 14 metres. The difference s(5) − s(0) hides every stretch that was run twice.

{% include figure.html name="pow-cam" caption="The position of the camera against time. It runs forwards to 10 metres, back to 8 and forwards again to 10. The two turning points are the places where the tangent line is level, at 2 and at 4 seconds." %}

**Check.** At t = 1: s(1) = 8 and s(1.001) = 8.0044970, so the quotient is 4.497, and v(1) = 1.5 − 9 + 12 = 4.5. ✓

**Answer:** (a) $$v(t) = 1.5\,(t - 2)(t - 4)$$; at rest at 2 and at 4 seconds. (b) Between 2 and 4 seconds, with at most 1.5 metres a second, at t = 3. (c) 10 metres beyond the line, after travelling 14 metres. (d) Only as an average velocity. The average speed is 2.8 metres a second.

</details>

### Stretch

**11.** A zero of a polynomial at which the graph touches the axis without crossing has a factor that appears at least twice. This problem ties such zeros to the derivative.

- (a) Let p(x) = (x − r)² · q(x) with a polynomial q. Show from the definition of the derivative that $$p'(r) = 0$$.
- (b) Now the other way. Let p be a polynomial with p(r) = 0 and $$p'(r) = 0$$. Show that (x − r)² divides p.
- (c) Does x³ − 3x + 2 have a double zero? Factor it completely.
- (d) The tangent line to the curve y = x³ at the place a, with a ≠ 0, meets the curve at one more point. Find it.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) p(r) = 0, because of the factor (x − r)². The difference quotient at r is

$$\frac{p(r + h) - p(r)}{h} = \frac{h^2 \cdot q(r + h)}{h} = h \cdot q(r + h)$$

As h goes to 0, q(r + h) goes to q(r), because a polynomial is continuous, and h goes to 0. The product goes to 0. So $$p'(r) = 0$$.

(b) Since p(r) = 0, the factor theorem of lesson 5.9 gives p(x) = (x − r) · g(x) with a polynomial g. The difference quotient of p at r, written with x = r + h, is

$$\frac{p(x) - p(r)}{x - r} = \frac{(x - r)\,g(x)}{x - r} = g(x)$$

and it goes to g(r) as x goes to r. So $$p'(r) = g(r)$$. This is worth a sentence of its own: the slope of a polynomial at one of its zeros is the value, at that zero, of what is left when the factor has been divided out. Now if $$p'(r) = 0$$, then g(r) = 0, and by the factor theorem again g(x) = (x − r) · q(x). Together, p(x) = (x − r)² · q(x).

(c) By (a) and (b), a double zero is a common zero of p and $$p'$$. Here $$p'(x) = 3x^2 - 3$$, with the zeros 1 and −1. Test them in p: p(1) = 1 − 3 + 2 = 0 and p(−1) = −1 + 3 + 2 = 4. So 1 is a double zero and −1 is no zero at all. Divide by (x − 1)² = x² − 2x + 1: the other factor must be x + 2, because the leading coefficient is 1 and the constant term is 2.

$$x^3 - 3x + 2 = (x - 1)^2\,(x + 2)$$

The graph touches the axis at 1 and crosses it at −2.

(d) The tangent line at a is y = a³ + 3a²(x − a) = 3a²x − 2a³. The curve and the line meet where their difference is zero:

$$d(x) = x^3 - 3a^2x + 2a^3 = 0$$

At a, the curve and its tangent line have the same value and the same slope. So d(a) = 0 and $$d'(a) = 3a^2 - 3a^2 = 0$$, and by (b) the factor (x − a)² divides d. A cubic with the leading coefficient 1 then has the form (x − a)²(x − c). Compare the constant terms: −a²c = 2a³, so c = −2a.

$$x^3 - 3a^2x + 2a^3 = (x - a)^2\,(x + 2a)$$

The second point is at x = −2a, where y = −8a³. With a = 1 this is the polynomial of part (c). The slope of the curve there is 3 · 4a² = 12a², four times the slope at a.

A line is tangent to the curve where the difference has a zero of multiplicity 2 or more. With the multiplicity 2 the curve stays on one side of the line near that place. With 3 it crosses the line and is tangent to it all the same: that is y = x³ at the place 0, where the point −2a falls together with a. It is the reason why part (d) asked for a ≠ 0. That is how a computer program decides whether a line is tangent to a curve: it looks for a zero that the difference and its derivative share.

**Check.** For a = 1 the tangent line is y = 3x − 2. At x = −2 it gives −8, and (−2)³ = −8. ✓ Multiplying out (c): (x² − 2x + 1)(x + 2) = x³ + 2x² − 2x² − 4x + x + 2 = x³ − 3x + 2. ✓

**Answer:** (a) The quotient at r is h · q(r + h), which goes to 0. (b) p = (x − r)g with $$g(r) = p'(r) = 0$$, so g has the factor x − r as well. (c) Yes, at 1: (x − 1)²(x + 2). (d) The point (−2a, −8a³).

</details>

**12.** Let p(x) = 2 − 5x + 4x² + x³. Differentiate $$p'$$ again and call the result $$p''$$, and once more for $$p'''$$.

- (a) Compute p(0), $$p'(0)$$, $$p''(0)$$ and $$p'''(0)$$, and compare them with the four coefficients. State the rule that you see, and explain it.
- (b) The same polynomial can be written in powers of x − 1, as c₀ + c₁(x − 1) + c₂(x − 1)² + c₃(x − 1)³. Find the four numbers with derivatives at 1.
- (c) Estimate p(1.1) with the first two terms of (b), then with three, and compare with the exact value.
- (d) Why is the form of (b) the better one for somebody who needs p near 1?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$p'(x) = -5 + 8x + 3x^2$$, then $$p''(x) = 8 + 6x$$, then $$p'''(x) = 6$$. At 0 the values are 2, −5, 8 and 6. The coefficients are 2, −5, 4 and 1.

$$\begin{aligned} &a_0 = p(0) \\[4pt] &a_1 = p'(0) \\[4pt] &a_2 = \frac{p''(0)}{2} \\[4pt] &a_3 = \frac{p'''(0)}{6} \end{aligned}$$

The rule: the coefficient of xᵏ is the k-th derivative at 0, divided by k · (k − 1) · … · 1, which lesson 5.7 wrote as k!. The reason: differentiate xᵏ once and it is $$k\,x^{k-1}$$, twice and it is $$k(k-1)\,x^{k-2}$$, and after k times it is the number k!. By then every lower power has been differentiated away. Every higher power still carries a factor x, which is 0 at the place 0. So the k-th derivative at 0 sees one term only.

(b) Lesson 9.2 showed that a shift along the x-axis shifts the derivative with it. So (x − 1)ᵏ has the derivative $$k\,(x - 1)^{k-1}$$, and the argument of (a) works at 1 as it did at 0: $$c_k$$ is the k-th derivative of p at 1, divided by k!.

$$\begin{aligned} &p(1) = 2 \\[4pt] &p'(1) = -5 + 8 + 3 = 6 \\[4pt] &p''(1) = 14 \\[4pt] &p'''(1) = 6 \end{aligned}$$

$$p(x) = 2 + 6\,(x - 1) + 7\,(x - 1)^2 + (x - 1)^3$$

(c) At 1.1 the bracket is 0.1. Two terms: 2 + 0.6 = 2.6. Three terms: 2.6 + 0.07 = 2.67. All four: 2.67 + 0.001 = 2.671, and that is exact, because (b) is the same polynomial.

(d) Near 1 the bracket x − 1 is small, and its powers shrink fast: 0.1, 0.01, 0.001. Each term is a correction to the ones before it and smaller than they are. The first is the value, the first two are the tangent line, and the rest say by how much the tangent line is off. In powers of x the four terms at 1.1 are 2, −5.5, 4.84 and 1.331. They are all large, and they nearly cancel. Nothing about them says which may be dropped.

Stage 11 writes functions that are not polynomials in this form, with terms that go on for ever. The coefficients are found exactly as here.

**Check.** Multiply (b) out. (x − 1)³ = x³ − 3x² + 3x − 1, and 7(x − 1)² = 7x² − 14x + 7, and 6(x − 1) = 6x − 6. With the 2, the sum is x³ + 4x² − 5x + 2. ✓ Directly: p(1.1) = 2 − 5.5 + 4.84 + 1.331 = 2.671. ✓

**Answer:** (a) 2, −5, 8 and 6; the coefficient of xᵏ is the k-th derivative at 0 divided by k!. (b) p(x) = 2 + 6(x − 1) + 7(x − 1)² + (x − 1)³. (c) 2.6, then 2.67, against the exact 2.671. (d) Its terms get smaller one after the other near 1, so it can be cut off where the accuracy is enough.

</details>

**13.** The model of the opening left out the power that the body of a bird needs whether it flies fast or slowly, for the heart, the other organs and for keeping warm. Take 3 watts for that:

$$P(v) = \frac{81}{v} + 0.0016\,v^3 + 3$$

- (a) Does the speed of least power change?
- (b) Find the energy for each metre, E(v), and its derivative. Show that the best speed for distance now solves 0.0032v⁴ − 3v − 162 = 0.
- (c) Nothing in this lesson solves that equation by a formula. Show that it has exactly one positive solution, and find it to one decimal place.
- (d) By how much do the 3 watts change the best speed, and the days for 11,000 kilometres? Explain in words why a cost that runs by the clock raises the best speed.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) No. The derivative of the constant 3 is 0, so $$P'$$ is the same function as before, with the same zero at 11.40 metres a second. A constant lifts the whole curve and moves no valley sideways.

(b) Divide by v. The constant does not stay a constant:

$$\begin{aligned} &E(v) = \frac{81}{v^2} + 0.0016\,v^2 + \frac{3}{v} \\[4pt] &E'(v) = -\frac{162}{v^3} + 0.0032\,v - \frac{3}{v^2} \end{aligned}$$

Set this to zero and multiply by v³, which is positive: −162 + 0.0032v⁴ − 3v = 0.

(c) Write F(v) = 0.0032v⁴ − 3v − 162. First, how many positive zeros? $$F'(v) = 0.0128\,v^3 - 3$$ is zero where v³ = 234.4, at v = 6.17. Below that F falls and above it F rises. At 0 it has the value −162. So F is negative all the way from 0 to 6.17, and from there on it rises, and a rising function passes each height at most once. There is at most one positive zero. And there is one, by the intermediate value theorem of lesson 8.7, because F is continuous and

| v | 15 | 16 | 17 |
| --- | --- | --- | --- |
| F(v) | −45.0 | −0.28 | 54.3 |

The zero lies between 16 and 17, and close to 16. Halve as in lesson 8.7, or look closer near 16: F(16.1) = 4.71 and F(16.05) = 2.20. Both are positive, so the zero lies between 16.00 and 16.05. To one decimal place it is 16.0.

The sign of $$E'$$ is the sign of F, because $$E' = \tfrac{F}{v^3}$$. It is negative below the zero and positive above. So this is the lowest point of E.

(d) The best speed rises from 15 to 16.0 metres a second. The flight takes $$\tfrac{11{,}000{,}000}{16 \cdot 86{,}400} = 7.96$$ days in place of 8.49.

The 3 watts are paid for every second in the air, whatever the speed. Each metre carries $$\tfrac3v$$ joules of them, and that share falls when she flies faster. In the derivative the term is $$-\tfrac{3}{v^2}$$, negative at every speed: it always speaks for more speed. At the old best speed the other two rates cancelled, and this one tips the balance. Ships with a crew on wages, lorries with a driver paid by the hour and airliners with leased engines are run faster than their fuel alone would suggest, for the same reason.

The gain is small, because the bottom is flat: E(15) = 0.36 + 0.36 + 0.20 = 0.920 and E(16) = 0.316 + 0.410 + 0.188 = 0.914 joules a metre.

**Check.** Put v = 16 into $$E'$$: −0.03955 + 0.05120 − 0.01172 = −0.00007. That is as good as zero, and just negative, as it should be a little below the true zero. ✓ Lesson 9.16 will find such a zero in three or four steps, to as many places as you like.

**Answer:** (a) No, it stays at 11.40 metres a second. (b) $$E(v) = \tfrac{81}{v^2} + 0.0016v^2 + \tfrac3v$$ and $$E'(v) = -\tfrac{162}{v^3} + 0.0032v - \tfrac{3}{v^2}$$. (c) F falls until 6.17 and rises after it, starting from −162, so it has one positive zero: v = 16.0. (d) From 15 to 16.0 metres a second, and from 8.49 to 7.96 days. A cost for each second is spread over more metres at a higher speed.

</details>

## In a paper

B. Widrow and M. E. Hoff, "Adaptive Switching Circuits", 1960 IRE WESCON Convention Record, Part 4, pages 96 to 104.

In 1960 Bernard Widrow and his student Ted Hoff, at Stanford, described a machine that sets its own knobs. It had a row of adjustable gains, it was shown examples, and after each one it changed the gains a little so as to be less wrong. The device, which they named Adaline, is an ancestor of every neural network that is trained today, and the argument of the paper is the argument of this lesson: the error is a sum of multiples of powers of the adjustments, so its derivative can be written down, and the derivative says which way to turn each knob.

**The error is a quadratic.** They begin with a simpler machine, a predictor. A signal arrives as a row of numbers, f(1), f(2), f(3) and so on, one at each tick of a clock. The predictor guesses the number at the tick m from the two numbers before it, as h₁ times the last one plus h₂ times the one before that. The two adjustments h₁ and h₂ are the knobs. The miss at the tick m is

$$\varepsilon(m) = f(m) - h_1\,f(m-1) - h_2\,f(m-2)$$

A good predictor has small misses on the average. Positive and negative misses must not cancel, so they square the miss before averaging. The result is the paper's equation (1), given here in the paper's order and with one subscript put right, of which more below:

$$\begin{aligned} \overline{\varepsilon^2} = {} & \varphi(0)\,h_1^2 + \varphi(0)\,h_2^2 - 2\varphi(1)\,h_1 \\[4pt] & - 2\varphi(2)\,h_2 + 2\varphi(1)\,h_1h_2 + \varphi(0) \end{aligned}$$

The bar means the average over all ticks. The paper writes $$\varphi_{ff}(j)$$ for what is called φ(j) here: the average of the product of the signal with itself j ticks earlier. φ(0) is the average of the squares, φ(1) says how much a number resembles its neighbour, and φ(2) how much it resembles the next but one. They are measured from the signal, and for the predictor they are constants.

You can rebuild equation (1). Square the three-term miss: three squares and three double products. Average each. The squares f(m)², f(m − 1)² and f(m − 2)² all have the average φ(0), which gives φ(0) · (1 + h₁² + h₂²). The product f(m) · f(m − 1) has the average φ(1) and comes with −2h₁. The product f(m) · f(m − 2) has the average φ(2) and comes with −2h₂. And f(m − 1) · f(m − 2) are neighbours again, with φ(1) and the factor +2h₁h₂. Every term of (1) is accounted for. The averaging went through the sum term by term and left the constant factors alone: it is linear, as differentiating is.

Rebuilding pays at once. In the printed record the second term of (1) reads φ(0)h₁², the same as the first, so that h₁² appears twice and h₂² not at all. Your own derivation says h₂², and so does the fact that nothing in the set-up prefers one knob to the other. It reads like a slip of the typewriter, and the sentences around the equation treat both knobs alike. A reader who copies an equation inherits its misprints. A reader who rebuilds it finds them.

Then comes the sentence on which the paper rests:

> The mean square error is a parabolic function of the predictor adjustments h₁ and h₂, and, in general, can easily be shown to be a quadratic function of such adjustments, regardless of how many there are.

**One knob, by hand.** Take a signal with φ(0) = 4, φ(1) = 3 and φ(2) = 1.5, and switch the second knob off, h₂ = 0. Equation (1) becomes a function of one variable:

$$\overline{\varepsilon^2}(h_1) = 4h_1^2 - 6h_1 + 4 \qquad\qquad \frac{d\,\overline{\varepsilon^2}}{dh_1} = 8h_1 - 6$$

The derivative is zero at h₁ = 0.75, negative before and positive after. The best predictor with one knob guesses three quarters of the last number, and its mean square error is 4 · 0.5625 − 4.5 + 4 = 1.75. With no predictor at all, h₁ = 0, it is 4.

**Two knobs.** The paper says why the general case is harder:

> The problem of adjusting the h's is not trivial, because their effects upon performance interact.

The interaction is the term 2φ(1)h₁h₂, the only one in which both knobs appear. And it says what to do:

> The optimum n-impulse predictor can be derived analytically by setting the partial derivatives of $$\overline{\varepsilon^2}$$ of equation (1) equal to zero.

A partial derivative is Step 6: differentiate with respect to one letter and hold the other fixed. With the numbers, equation (1) reads 4h₁² + 4h₂² − 6h₁ − 3h₂ + 6h₁h₂ + 4.

$$\begin{aligned} \text{with respect to } h_1: \quad & 8h_1 - 6 + 6h_2 = 0 \\[4pt] \text{with respect to } h_2: \quad & 8h_2 - 3 + 6h_1 = 0 \end{aligned}$$

In the first, the term 6h₁h₂ is the constant 6h₂ times h₁. In the second, it is the constant 6h₁ times h₂. The result is two linear equations in two unknowns, 8h₁ + 6h₂ = 6 and 6h₁ + 8h₂ = 3, and lesson 1.7 solves them. Four times the first minus three times the second is 14h₁ = 15:

$$h_1 = \tfrac{15}{14} = 1.071 \qquad h_2 = \tfrac{3 - 6h_1}{8} = -0.429$$

Put back into (1), the mean square error is 1.429, down from 1.75. Look at what happened to the first knob. Alone, its best setting was 0.75. With the second knob in play it is 1.07. That is what "interact" means: the best setting of one knob depends on where the other one stands, and the knobs cannot be set one after the other. However many knobs there are, the equations stay linear, because the derivative of a quadratic is of degree one. Stage 12 is about solving such systems, and Stage 13 about partial derivatives.

**Searching in place of solving.** A machine with knobs cannot solve equations. It can try a setting and read the error off a meter. The authors say how the best setting can be found in that way:

> This could be done manually by having a human operator read the meter and set the adjustment, or it could be done automatically by making use of any one of several iterative gradient methods for surface-searching, as devised by numerical analysts.

The gradient is the name for the partial derivatives of a function, taken together. Stage 13 is its home. They go on:

> Many of the commonly used gradient methods search surfaces for stationary points by making changes in the independent variables (starting with an initial guess) in proportion to measured partial derivatives to obtain the next guess, and so forth.

Their example has one variable. It is the paper's equations (2), (3) and (4):

$$\begin{aligned} &y = a\,(x - b)^2 + c \\[4pt] &\frac{dy}{dx} = 2a\,(x - b) \\[4pt] &\frac{d^2y}{dx^2} = 2a \end{aligned}$$

Check (3) with the three rules. Multiplied out, y = ax² − 2abx + ab² + c. With respect to x the letters a, b and c are constants, so the derivative is 2ax − 2ab = 2a(x − b). ✓ Equation (4) differentiates once more, and 2ax − 2ab gives 2a. The symbol on its left is the notation of Leibniz for the derivative of the derivative.

The search changes x by k times the derivative, with a fixed number k:

$$x_{\text{new}} = x + k \cdot 2a\,(x - b)$$

Subtract b on both sides, and the right side has the factor x − b:

$$x_{\text{new}} - b = (1 + 2ak)\,(x - b)$$

The lowest point is at b. So the distance from the lowest point is multiplied by the same number, 1 + 2ak, at every step. The distances form a geometric sequence, as in lesson 5.2. That is the paper's next claim, and with it the two numbers that it gives without a derivation:

> These methods give rise to geometric (exponential) decays in the independent variables as they approach a stationary point for second-degree or quadratic surfaces.

And a few lines further on, after the equations:

> The iterative process is stable when −1/a<k<0, and transients decay completely in one step when k = −1/2a.

Read the last expression as −1 over 2a. Both numbers follow from the factor. A geometric sequence dies away when its factor lies between −1 and 1. For a positive a, the condition −1 < 1 + 2ak < 1 is −2 < 2ak < 0, which is $$-\tfrac1a < k < 0$$. And the factor is exactly 0 when $$k = -\tfrac{1}{2a}$$. Then the first step lands on b.

For the one-knob predictor, 4h² − 6h + 4 = 4(h − 0.75)² + 1.75, so a = 4 and b = 0.75. The search is stable for k between −0.25 and 0, and it finishes in one step with k = −0.125. From the start h = 0:

| k | factor | h after 1, 2, 3, 4 steps |
| --- | --- | --- |
| −0.05 | 0.6 | 0.3, 0.48, 0.588, 0.653 |
| −0.125 | 0 | 0.75, 0.75, 0.75, 0.75 |
| −0.2 | −0.6 | 1.2, 0.48, 0.912, 0.653 |
| −0.3 | −1.4 | 1.8, −0.72, 2.808, −2.131 |

{% include figure.html name="pow-descent" caption="Three searches on the error curve of the one-knob predictor, all from h = 0. With a small k the steps creep towards the lowest point from one side. With a larger k they jump across it and close in from both sides. With too large a k each jump lands farther away than the one before." %}

Three remarks carry this into the present.

First, the sign. The authors add k times the derivative and need a negative k. Today the same step is written x − η · (derivative) with a positive η, the learning rate. A step against the derivative goes downhill: where the curve rises, x is reduced. On a hilltop, where a is negative, the same step runs away from the level place and not towards it, which is what a search for a lowest point should do.

Second, the limit. "The learning rate was too high and training diverged" is the fourth row of the table. The limit depends on a, on how sharply the curve bends, and equation (4) says that the bend is measured by the second derivative. A sharply bent valley needs small steps.

Third, the one-step value. $$-\tfrac{1}{2a}$$ is −1 divided by the second derivative. Dividing a step by the second derivative is the method of Newton, and lesson 9.16 takes it up.

The last sentence to read is about the word "measured":

> "Noise" in the measurements of the mean square error surface due to small sample size causes noisy derivative measurements.

The machine has no formula for its error. Equation (1) is what its meter would read after averaging over a very long stretch of the signal. In practice it averages over a few examples, and the derivative that it gets from them is the true one plus chance. The search then staggers downhill and does not walk. The training of a neural network on small batches of examples works in the same way and has the same trouble.

## In code

Optional. Nothing later depends on it.

The program runs the search of the paper on the error of the one-knob predictor, with five values of k. It prints the factor 1 + 8k next to each run. It also finds the slope at one place as the machine of 1960 had to, by trying a little to each side.

```python
"""Searching a parabola for its lowest point, after Widrow and Hoff (1960)."""


def error(h):
    """Mean square error of the predictor with one adjustment h."""
    return 4 * h * h - 6 * h + 4


def slope(h):
    """The derivative of the error, by the three rules."""
    return 8 * h - 6


def measured_slope(h, d=0.01):
    """The slope as a machine finds it: try a little to each side."""
    return (error(h + d) - error(h - d)) / (2 * d)


def search(k, steps=6, start=0.0):
    """Change h in proportion to the slope: h <- h + k * slope(h)."""
    h = start
    path = [h]
    for _ in range(steps):
        h = h + k * slope(h)
        path.append(h)
    return path


if __name__ == "__main__":
    print(f"best h by the formula: 0.75   error there: {error(0.75):.2f}")
    print(f"slope at 0: formula {slope(0.0):.3f}, "
          f"measured {measured_slope(0.0):.3f}")
    print()
    print("     k factor   h after 0, 1, 2, ... steps")
    for k in (-0.05, -0.125, -0.2, -0.25, -0.3):
        path = search(k)
        row = "".join(f"{h:7.3f}" for h in path)
        print(f"{k:6.3f} {1 + 8 * k:6.2f} {row}")
```

```text
best h by the formula: 0.75   error there: 1.75
slope at 0: formula -6.000, measured -6.000

     k factor   h after 0, 1, 2, ... steps
-0.050   0.60   0.000  0.300  0.480  0.588  0.653  0.692  0.715
-0.125   0.00   0.000  0.750  0.750  0.750  0.750  0.750  0.750
-0.200  -0.60   0.000  1.200  0.480  0.912  0.653  0.808  0.715
-0.250  -1.00   0.000  1.500  0.000  1.500  0.000  1.500  0.000
-0.300  -1.40   0.000  1.800 -0.720  2.808 -2.131  4.784 -4.897
```

The five rows are the five ways such a search can go with a negative k: creeping, done in one step, jumping from side to side while closing in, jumping for ever between the same two places, and running away. The measured slope agrees with the formula to all printed places. For a parabola the symmetric quotient of lesson 9.1 is exact, whatever the step.

**Your turn.** Give the predictor its second knob. Write the error of equation (1) with φ(0) = 4, φ(1) = 3 and φ(2) = 1.5 as a function of h₁ and h₂, write its two partial derivatives, and change both knobs at every step by k times their own derivative, starting from 0 and 0. Try k = −0.02, −0.1, −0.14 and −0.15, with 10, 40 and 160 steps. Which runs reach the best setting found by hand, 1.0714 and −0.4286? In one variable the best k finished in one step. Is there such a k here?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.


def error2(h1, h2):
    """Mean square error with two adjustments: equation (1)."""
    return (4 * h1 * h1 + 4 * h2 * h2 - 6 * h1 - 3 * h2
            + 6 * h1 * h2 + 4)


def slopes2(h1, h2):
    """Two derivatives: one letter moves while the other is held."""
    return 8 * h1 + 6 * h2 - 6, 8 * h2 + 6 * h1 - 3


def search2(k, steps):
    """Change both adjustments at once, each by k times its slope."""
    h1 = h2 = 0.0
    for _ in range(steps):
        g1, g2 = slopes2(h1, h2)
        h1, h2 = h1 + k * g1, h2 + k * g2
    return h1, h2


print("     k steps       h1       h2    error")
for k in (-0.02, -0.1, -0.14, -0.15):
    for steps in (10, 40, 160):
        h1, h2 = search2(k, steps)
        if abs(h1) > 100:
            print(f"{k:6.2f} {steps:5d}   runs away")
            continue
        print(f"{k:6.2f} {steps:5d} {h1:8.4f} {h2:8.4f} "
              f"{error2(h1, h2):8.4f}")
```

```text
     k steps       h1       h2    error
 -0.02    10   0.5608   0.0580   1.9279
 -0.02    40   0.9249  -0.2820   1.4715
 -0.02   160   1.0703  -0.4275   1.4286
 -0.10    10   0.9909  -0.3481   1.4415
 -0.10    40   1.0713  -0.4285   1.4286
 -0.10   160   1.0714  -0.4286   1.4286
 -0.14    10   0.8297  -0.6142   2.0695
 -0.14    40   1.0086  -0.4914   1.4838
 -0.14   160   1.0710  -0.4290   1.4286
 -0.15    10   0.2165  -1.2411  11.1603
 -0.15    40 -13.4762 -14.9762 2964.2932
 -0.15   160   runs away
```

With k = −0.02 the search is safe and slow: after 160 steps it is still off in the third decimal. With k = −0.1 it is right to three decimal places after 40 steps. With k = −0.14 it is slower again, and with k = −0.15 it runs away. No k finishes in one step.

Paper and pencil can say why. Add the two partial derivatives, and subtract them:

$$\begin{aligned} &(8h_1 + 6h_2 - 6) + (8h_2 + 6h_1 - 3) \\[4pt] &\quad = 14\,(h_1 + h_2) - 9 \\[4pt] &(8h_1 + 6h_2 - 6) - (8h_2 + 6h_1 - 3) \\[4pt] &\quad = 2\,(h_1 - h_2) - 3 \end{aligned}$$

So the sum u = h₁ + h₂ and the difference w = h₁ − h₂ each follow a search of their own, and the two do not interact:

$$\begin{aligned} &u_{\text{new}} = u + k\,(14u - 9) \\[4pt] &w_{\text{new}} = w + k\,(2w - 3) \end{aligned}$$

The sum heads for $$\tfrac{9}{14}$$ with the factor 1 + 14k, and the difference heads for 1.5 with the factor 1 + 2k. (Half the sum of the two targets is 1.0714 and half their difference is −0.4286, as found by hand.) The error surface is a valley that is steep in one direction, with the 14, and shallow in the other, with the 2. One k has to serve both. The factors:

| k | for the sum | for the difference |
| --- | --- | --- |
| −0.02 | 0.72 | 0.96 |
| −0.1 | −0.4 | 0.8 |
| −0.14 | −0.96 | 0.72 |
| −0.15 | −1.1 | 0.7 |

The steep direction sets the limit: 1 + 14k must stay above −1, so k must stay above $$-\tfrac17 = -0.143$$. The shallow direction sets the pace: at k = −0.02 its factor is 0.96, and 0.96¹⁶⁰ is still 0.0015. The best single k makes the two factors equal in size, −(1 + 14k) = 1 + 2k, which gives k = −0.125 and the factor 0.75 for both. Even then each step removes only a quarter of the distance.

The ratio of the steep to the shallow, 14 to 2, decides how slow the search must be. Much of the craft of training large models is about this ratio: about rescaling the knobs so that the valley becomes rounder, or giving each direction a step of its own. Stage 12 finds such directions for any quadratic, and they will not always be a sum and a difference.

</details>
