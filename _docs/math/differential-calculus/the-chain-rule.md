---
title: "The Chain Rule"
description: "When one quantity depends on a second and the second on a third, the rates multiply along the chain, and each rate has to be taken at the place where its link is working. Two oaks and their rings show the idea, a routine turns it into a method for any formula inside a formula, and a copy of a copy shows what long chains do."
level: Intermediate
time: 3 h
math: true
prereqs:
  - /math/differential-calculus/products-and-quotients/
  - /math/differential-calculus/powers-multiples-and-sums/
  - /math/differential-calculus/the-derivative-at-a-point/
  - /math/functions/composing-functions/
next:
  - /math/differential-calculus/exponentials-and-logarithms/
---

## The problem

Two oaks stand in the same wood. A trainee forester has drilled a thin core out of each trunk and counted and measured the rings.

| | young oak | old oak |
| --- | --- | --- |
| radius of the trunk | 120 mm | 600 mm |
| width of the last ring | 4 mm | 1 mm |

"The old one has almost stopped growing," says the trainee. "Its rings are a quarter as wide. Fell it and give the young one the light."

"Which of the two put on more wood last year?" asks the forester.

A ring is not a width. It is a band of wood that runs once round the trunk, and the band of the old oak is five times as long. Unroll both rings into strips.

| | young oak | old oak |
| --- | --- | --- |
| length of the ring | 754 mm | 3,770 mm |
| width of the ring | 4 mm | 1 mm |
| area of the ring | 2,966 mm² | 3,767 mm² |

The old oak added 27 per cent more cross-section than the young one, with a ring a quarter as wide. Its trunk is also taller, so in wood the gap is wider still. The trainee judged the tree by the wrong number.

{% include figure.html name="ch-rings" caption="The last ring of each oak, unrolled into a strip. The ring of the old oak is a quarter as wide and five times as long. Both strips are drawn to the same scales, and the long thin one has the larger area." %}

Look at what the forester's question asks for. The cross-section A of a trunk depends on its radius: $$A = \pi r^2$$. The radius depends on the time, and nobody has a formula for that. There is only the record in the rings: this year the radius of the young oak grew at 4 millimetres a year, and that of the old oak at 1. The question is about the rate of A against the time, in square millimetres a year. That is the rate of a chain of two links:

$$\text{time} \;\longrightarrow\; \text{radius} \;\longrightarrow\; \text{cross-section}$$

Neither link answers alone. The ring record gives millimetres a year. Geometry gives the other rate, how much area one more millimetre of radius brings: by lesson 9.3 the derivative of πr² is 2πr, in square millimetres for each millimetre. It is the length of the ring, which is why unrolling worked. The units say what to do with the two rates:

$$\frac{\text{mm}^2}{\text{mm}} \cdot \frac{\text{mm}}{\text{year}} = \frac{\text{mm}^2}{\text{year}}$$

For the young oak that is 754 · 4 = 3,016 square millimetres a year, and for the old one 3,770 · 1 = 3,770.

Two things in this small calculation are the whole lesson.

**The rates multiply.** A year turns into millimetres of radius, and each of those millimetres turns into square millimetres of wood.

**Each rate is taken at the place where its link is working.** The factor 2πr is not one number. It is 754 for a trunk of radius 120 and 3,770 for a trunk of radius 600. The rate of the second link depends on where the first link has brought the tree.

The products 3,016 and 3,770 are rates. The areas in the table are what a whole year really added, 2,966 and 3,767, and they are a little smaller. A step of 4 millimetres is not very small, and the strip was measured along its outer edge. The difference for the young oak is π · 4², about 50 square millimetres: the small corner of lesson 9.1's square, bent round.

The forester's sum needed no formula for the growth of an oak. But formulas have chains inside them too. Lesson 9.3 tried to differentiate (x² + 1)³ by treating the bracket like an x, and the guess missed a factor. Lesson 9.4 had to say that $$\sqrt{x^2 + 1}$$ was out of reach. Both are a function inside a function: first x² + 1, then a power or a root of the result. This lesson gives the one rule for all such chains, of any length. It is the rule of the two oaks: multiply the rates, each at its own place.

## Building the idea

### Step 1: Two links, two factors

Lesson 9.1 read a derivative in three ways, and the third was a factor for small changes: near a place a, a function multiplies a small change of its input by about $$f'(a)$$.

Put two functions in a row. The inner one, g, takes x to u. The outer one, f, takes u to y. Now move x by a small step Δx and follow the change through.

- The inner link turns Δx into a change of u: about $$g'(x) \cdot \Delta x$$.
- The outer link receives that change of u. It does not know where it came from. It multiplies it by its own factor at the place where it is working, and that place is u: about $$f'(u) \cdot \Delta u$$.

Together:

$$\Delta y \approx f'(u) \cdot g'(x) \cdot \Delta x$$

Two magnifying glasses in a row magnify by the product of their powers. The chain has the rate $$f'(u) \cdot g'(x)$$, where u is the value that g delivers.

**Numbers.** Take the chain that defeated the guess in lesson 9.3, $$y = (x^2 + 1)^3$$, at x = 1. The inner function is $$u = x^2 + 1$$ and the outer one is $$y = u^3$$. At x = 1 the inner function delivers u = 2.

- The inner rate at x = 1 is 2x = 2.
- The outer rate at u = 2 is 3u² = 12.

The product is 24. Lesson 9.3 multiplied the bracket out and found the derivative $$6x\,(x^2 + 1)^2$$, which is 6 · 4 = 24 at x = 1. ✓

Watch it happen with real steps. For a step h of x, let Δu be the change of the inner value and Δy the change of the result.

| h | Δu ÷ h | Δy ÷ Δu | Δy ÷ h |
| --- | --- | --- | --- |
| 0.1 | 2.1 | 13.3041 | 27.9386 |
| 0.01 | 2.01 | 12.1210 | 24.3632 |
| 0.001 | 2.001 | 12.0120 | 24.0360 |

In every row the last number is the product of the two before it. That is no approximation. It is how fractions work: Δy over h is Δy over Δu times Δu over h, because Δu cancels. The second column settles on 2, the third on 12, and so the last one has to settle on 24.

{% include figure.html name="ch-relay" caption="The chain as a relay. On the left the inner function turns a step of x into a step of u, enlarged by its slope 2 at x = 1. That step of u is handed to the outer function on the right, which enlarges it by its slope 12 at u = 2. The outer curve is used at 2, the value that was handed over, and not at 1." %}

**The wrong place.** The outer rate 3u² was taken at u = 2. Taking it at 1, because "we are at x = 1", gives 3 · 2 = 6, and the table shows no 6 anywhere. The outer function never sees x. It sees what the inner function hands over.

**The first guess.** The guess of lesson 9.3, 3(x² + 1)², is the outer rate at the right place, 12, and nothing else. It forgot that the bracket itself moves twice as fast as x. The missing factor 2x is the inner rate.

### Step 2: The rule, in two notations

> **The chain rule.** If g is differentiable at x, and f is differentiable at the number g(x), then the chain is differentiable at x, and
>
> $$\bigl(f(g(x))\bigr)' = f'(g(x)) \cdot g'(x)$$

In words: the derivative of the outer function, taken at the inner function, times the derivative of the inner function.

The second notation gives each stage its own letter. With u = g(x) and y = f(u):

$$\frac{dy}{dx} = \frac{dy}{du} \cdot \frac{du}{dx}$$

It looks as if du cancelled. Lesson 9.2 warned that $$\tfrac{dy}{dx}$$ is one symbol and not a fraction, and promised that this lesson would show why it so often behaves like one. The table in Step 1 is the reason. Before the limit, all three are real fractions, and the middle quantity Δu really cancels. The chain rule says that this survives the limit. Leibniz's notation makes this true rule look like a rule of fractions, and that is a large part of why it has lasted.

The notation has one weakness. It does not show where each derivative is taken. $$\tfrac{du}{dx}$$ is taken at x, and $$\tfrac{dy}{du}$$ is taken at the u that belongs to this x. When it matters, write the place next to the symbol.

**The units check the rule.** A derivative has the unit of the output for each unit of the input. Along a chain the unit in the middle cancels, exactly like the du.

- The oaks: square millimetres a year are square millimetres for each millimetre, times millimetres a year.
- In lesson 9.2 a cyclist gained 1,200 metres of height an hour on a road that rose 67.5 metres in each kilometre, and so she rode at 17.8 kilometres an hour. That page wrote metres an hour as metres a kilometre times kilometres an hour, and called it a line of units. It is this rule, for the chain time, place on the road, height. There it was used backwards, to find one factor from the product: 1,200 ÷ 67.5 = 17.8.
- In lesson 3.4 a balloon rose at 5 metres a second, the air cooled by 0.0065 degrees for each metre, and the speed of sound changed by 0.6 metres a second for each degree. The three slopes multiplied to −0.0195. All three links were straight lines, so each had one slope everywhere. The chain rule is the same statement for curves, with each slope taken at the right place.

With three links the rule has three factors, and with n links it has n:

$$\frac{dy}{dx} = \frac{dy}{dv} \cdot \frac{dv}{du} \cdot \frac{du}{dx}$$

### Step 3: Formulas, one layer at a time

To use the rule on a formula, you have to see the chain in it. Lesson 3.4 gave the question for that: if I computed this for a number, what would I do last? The last operation is the outer function, and everything before it is the inner one. Then three moves:

1. Give the inside a name, u, and write down its derivative u′.
2. Differentiate the outside as if u were a plain variable. Leave the inside in it untouched.
3. Multiply the two.

**A power of a bracket.** In $$(x^2 + 1)^3$$ the cube is done last. The inside is u = x² + 1 with u′ = 2x, and the outside is u³ with the derivative 3u².

$$\bigl((x^2 + 1)^3\bigr)' = 3\,(x^2 + 1)^2 \cdot 2x = 6x\,(x^2 + 1)^2$$

That is the result of lesson 9.3, without multiplying anything out. For $$(x^2 + 1)^{30}$$ the same three moves give $$60x\,(x^2 + 1)^{29}$$, and multiplying out is no longer an option.

**A root of a bracket.** In $$\sqrt{x^2 + 1}$$ the root is done last. The outside $$\sqrt{u}$$ has the derivative $$\tfrac{1}{2\sqrt{u}}$$, and the inside has 2x.

$$\Bigl(\sqrt{x^2 + 1}\Bigr)' = \frac{1}{2\sqrt{x^2 + 1}} \cdot 2x = \frac{x}{\sqrt{x^2 + 1}}$$

At x = 0.75 the root is $$\sqrt{1.5625} = 1.25$$ and the slope is 0.75 ÷ 1.25 = 0.6. A difference quotient with the step 0.001 gives 0.60026. ✓ This is the function that lesson 9.4 could not reach.

**A bracket in the bottom.** Write $$\tfrac{1}{(3x + 2)^4}$$ as $$(3x + 2)^{-4}$$. The outside is $$u^{-4}$$ and the inside 3x + 2.

$$\bigl((3x + 2)^{-4}\bigr)' = -4\,(3x + 2)^{-5} \cdot 3 = -\frac{12}{(3x + 2)^5}$$

**Three older rules are this one.** The chain rule has been met three times already, in special cases.

- An inside that is a straight line: lesson 9.2 found that f(kx + c) has the derivative $$k \cdot f'(kx + c)$$. The inside kx + c has the rate k.
- A whole power of a bracket: lesson 9.4 proved $$(u^n)' = n\,u^{n-1} \cdot u'$$ and said that the factor at the end was the rate of the inside.
- One over a bracket: the reciprocal rule of lesson 9.4, $$\bigl(\tfrac1v\bigr)' = -\tfrac{v'}{v^2}$$, is the outside $$\tfrac1u$$ with its derivative $$-\tfrac{1}{u^2}$$, times the rate of the inside.

So the quotient rule is no separate rule either. A quotient is the product $$u \cdot v^{-1}$$, and the product rule with the chain rule gives its derivative. From here on, three rules do all the combining: the sum rule with its multiples, the product rule, and the chain rule. Everything else is a short list of basic functions, which so far holds the powers and which lessons 9.6 and 9.7 will extend.

**The power rule for every fraction.** Lesson 9.3 proved the power rule for whole exponents and for single roots $$x^{1/n}$$, and it owed the rest. An exponent such as $$\tfrac32$$ is a root followed by a power, and that is a chain: $$x^{3/2} = \bigl(\sqrt{x}\bigr)^3$$.

$$\Bigl(\bigl(\sqrt{x}\bigr)^3\Bigr)' = 3\,\bigl(\sqrt{x}\bigr)^2 \cdot \frac{1}{2\sqrt{x}} = \frac32\,\sqrt{x}$$

The exponent has come down as a factor and has dropped by one, as the power rule says. The same line works for every fraction $$\tfrac{p}{q}$$, positive or negative, and for positive x:

$$\Bigl(\bigl(x^{1/q}\bigr)^p\Bigr)' = p\,\bigl(x^{1/q}\bigr)^{p-1} \cdot \frac1q\,x^{\frac1q - 1} = \frac{p}{q}\,x^{\frac{p}{q} - 1}$$

So $$x^{-0.4}$$, which is $$x^{-2/5}$$, has the derivative $$-0.4\,x^{-1.4}$$, and that debt is paid. Exponents that are no fractions, such as $$\sqrt2$$ or π, still wait for lesson 9.6.

### Step 4: Longer chains and mixed expressions

**More than two links.** The inside of a chain can be a chain itself. Then the rule is used again on the inside, and again, until a plain x is reached. Take

$$y = \sqrt{1 + (2x + 1)^3}$$

Computing it for a number takes four operations: double and add 1, cube, add 1, take the root. So the chain has four links, and its derivative has four factors. Peel from the outside.

$$\begin{aligned} y' &= \frac{1}{2\sqrt{1 + (2x + 1)^3}} \cdot 1 \cdot 3\,(2x + 1)^2 \cdot 2 \\[4pt] &= \frac{3\,(2x + 1)^2}{\sqrt{1 + (2x + 1)^3}} \end{aligned}$$

For a number, go the other way: run the value forwards through the chain, note what arrives at each link, and take each rate there. At x = 0.5:

| link | arrives | rate there | leaves |
| --- | --- | --- | --- |
| double, add 1 | 0.5 | 2 | 2 |
| cube | 2 | 3 · 2² = 12 | 8 |
| add 1 | 8 | 1 | 9 |
| root | 9 | 1 ÷ (2 · 3) = ⅙ | 3 |

The product of the rates is 2 · 12 · 1 · ⅙ = 4, and the formula gives 3 · 4 ÷ 3 = 4 as well. A difference quotient with the step 0.001 gives 4.0013. ✓

{% include figure.html name="ch-layers" caption="Four links in a row. Above each link stands the value that arrives at it, and below it the rate of that link at that value. The rate of the whole chain is the product of the four." %}

Count the links before you start, and count the factors when you finish. A chain of n links has n factors, and the commonest slip is to stop one layer early.

**A product or a quotient with a chain inside.** The question "what would I do last?" also says which rule comes first. In $$x\,(2x + 1)^4$$ the last operation is the multiplication, so the product rule leads, and the chain rule is needed inside it for the second factor:

$$\begin{aligned} \bigl(x\,(2x + 1)^4\bigr)' &= 1 \cdot (2x + 1)^4 \\[4pt] &\quad {} + x \cdot 4\,(2x + 1)^3 \cdot 2 \\[4pt] &= (2x + 1)^3\,(10x + 1) \end{aligned}$$

In $$\tfrac{x}{\sqrt{x^2 + 1}}$$ the last operation is the division. Write it as a product with a negative power, and let the product rule lead:

$$\begin{aligned} &\Bigl(x\,(x^2 + 1)^{-1/2}\Bigr)' \\[4pt] &\quad = (x^2 + 1)^{-1/2} \\[4pt] &\quad {} + x \cdot \bigl(-\tfrac12\bigr)(x^2 + 1)^{-3/2} \cdot 2x \end{aligned}$$

Take out the factor $$(x^2 + 1)^{-3/2}$$. What is left is (x² + 1) − x² = 1:

$$\left(\frac{x}{\sqrt{x^2 + 1}}\right)' = \frac{1}{(x^2 + 1)^{3/2}}$$

This function will come back several times in this lesson. It rises from −1 to 1 and is steepest at 0, where its slope is 1.

**The same link again and again.** A chain can use one function several times. The paper of lesson 9.1 took the rule v → 4v(1 − v) three times in a row, starting from 0.2, and needed the derivative of the result. Written out, three rounds are a polynomial of degree 8, and the paper printed its derivative as a formula with four products. The chain rule needs three numbers. One round has the rate 4 − 8v. Run the value forwards and take that rate at each value that arrives.

| round | arrives | rate there | leaves |
| --- | --- | --- | --- |
| 1 | 0.2 | 2.4 | 0.64 |
| 2 | 0.64 | −1.12 | 0.9216 |
| 3 | 0.9216 | −3.3728 | 0.28901376 |

$$2.4 \cdot (-1.12) \cdot (-3.3728) = 9.0660864$$

That is the number of the paper, digit for digit. It also explains the rule that the paper used, and that lesson 9.4's program followed without being told: carry a pair (v, dv) from round to round and turn it into (4v(1 − v), 4dv − 8v·dv). The second entry is (4 − 8v) · dv: the rate so far, times the rate of the next link at the value that has just arrived. A rate may be handed on from one round to the next because that is all the chain rule asks for.

{% include figure.html name="ch-logistic" caption="Three rounds of the rule v → 4v(1 − v), starting at 0.2. The value lands at three places on the same curve, and the curve has a different slope at each. The derivative of the three rounds together is the product of these three slopes." %}

### Step 5: Per cents multiply too

Lesson 9.4 called a rate divided by the size of the thing a relative rate, and found that relative rates add for a product. Along a chain something just as simple happens.

Ask of each link: if its input grows by 1 per cent, by how many per cent does its output grow? For a power law $$y = c\,u^p$$ the answer is p, by the per cent rule of lesson 9.3. Economists call this number the **elasticity** of y against u, and engineers call it a sensitivity. It is the relative change of the output divided by the relative change of the input:

$$\frac{dy}{du} \cdot \frac{u}{y}$$

For a chain, multiply the chain rule by $$\tfrac{x}{y}$$ and put a u on top and one below:

$$\frac{dy}{dx} \cdot \frac{x}{y} = \left(\frac{dy}{du} \cdot \frac{u}{y}\right) \cdot \left(\frac{du}{dx} \cdot \frac{x}{u}\right)$$

> The elasticity of a chain is the product of the elasticities of its links.

If 1 per cent more x gives $$p$$ per cent more u, and 1 per cent more u gives $$q$$ per cent more y, then 1 per cent more x gives $$p \cdot q$$ per cent more y.

**The oaks, in kilograms.** Foresters estimate the mass of a tree above the ground from the diameter D of its trunk, with rules that they fit to felled and weighed trees. They have the shape of a power law, and for this page take

$$M = 0.1\,D^{2.5}$$

with D in centimetres and M in kilograms. The exponent is $$\tfrac52$$, and Step 3 has made the power rule good for it: the elasticity is 2.5. One per cent more diameter is 2.5 per cent more tree.

| | young oak | old oak |
| --- | --- | --- |
| diameter | 24 cm | 120 cm |
| mass by the rule | 282 kg | 15,774 kg |
| the diameter grows by | 0.8 cm a year | 0.2 cm a year |
| that is | 3.33 per cent a year | 0.167 per cent a year |
| so the mass grows by | 8.33 per cent a year | 0.417 per cent a year |
| which is | 23.5 kg a year | 65.7 kg a year |

The last line can also be had from the plain chain rule: $$\tfrac{dM}{dD} = 0.25\,D^{1.5}$$ is 29.4 kilograms for each centimetre at D = 24 and 328.6 at D = 120, and 29.4 · 0.8 = 23.5 and 328.6 · 0.2 = 65.7.

In per cent the young oak grows twenty times as fast as the old one. In kilograms the old oak puts on almost three times as much. Both sentences are true, and they answer different questions. "Which tree grows faster?" has no answer until somebody says whether the relative or the absolute rate is meant. The same holds for a small firm and a large one, and for a new drug and an established one.

{% include figure.html name="ch-percent" caption="The growth of the two oaks in one year, measured twice. In per cent of its own mass the young oak is far ahead. In kilograms the old oak is. A report that says only which one grows faster has left out the unit." %}

**A chain of three.** A rower's boat needs a power that goes with the cube of its speed, so the speed goes with the power to the exponent ⅓. The time for a race goes with one over the speed, exponent −1. The chain from power to time has the elasticity ⅓ · (−1) = −⅓: a rower who puts out 3 per cent more power is about 1 per cent faster. On a race of 400 seconds that is 4 seconds.

Like every per cent rule, this is the tangent line, and it is for small changes. Ten per cent more power does not give 3.33 per cent less time. It gives the factor $$1.1^{-1/3} = 0.9687$$, which is 3.13 per cent.

### Step 6: What a chain inherits from its links

The derivative of a chain is a product, and a product can be read without being computed.

**The sign.** A chain rises where an even number of its links fall, and falls where an odd number do. More braking is less speed, less speed is a longer journey: two falling links, and the chain from braking to journey time rises.

**One level link makes the whole chain level.** If any factor is 0, the product is 0. So a chain is level wherever the inside is level, however steep the outside is. And it is level wherever the outside is level at the value that arrives. Both sentences need two links that have a rate there. In $$\sqrt{x^2}$$ the inside is level at x = 0, but the root has no derivative at the value 0 that arrives, and the chain is $$\lvert x \rvert$$, with a corner.

The function $$\sqrt{x^2 - 4x + 13}$$ shows the first case. Its derivative is

$$\frac{2x - 4}{2\sqrt{x^2 - 4x + 13}}$$

The root in the bottom is never 0, so the derivative is 0 exactly where the inside is level, at x = 2. The root has its lowest value, 3, where the bracket has its lowest value, 9. This is a trick worth keeping: to find where a distance is smallest, find where its square is smallest. The square has no root in it, and the place is the same. Lessons 9.11 and 9.12 will use it constantly.

The function $$(x^2 - 1)^2$$ shows the second case. Its derivative is $$2\,(x^2 - 1) \cdot 2x$$. It is 0 at x = 0, where the inside is level, and also at x = 1 and x = −1, where the inside passes through 0 and the outside u² is level. The outside has given the chain two level places that the inside does not have.

{% include figure.html name="ch-inherit" caption="On the left a root of a parabola: the chain is level exactly where the parabola inside is, at x = 2. On the right the square of a parabola: it is level where the parabola inside is level, and also where the parabola passes through 0, because the outer square is level there." %}

**A flat link deadens the chain.** If one link has a rate close to 0 at its working place, changes of the input hardly reach the output, however lively the other links are. A measuring instrument that works on the flat part of its curve has this problem, and so has the unit of a network that lesson 9.2 looked at: a unit whose function is flat at the input that it receives passes nothing on. The chain rule is the reason, and the reading at the end of this lesson is about it.

**A long chain is rarely moderate.** With n links the derivative is a product of n rates. Suppose that all of them are near 0.9. Each link passes on nine tenths of a change, which sounds harmless. Fifty links pass on

$$0.9^{50} = 0.0052$$

half a per cent. And if all rates are near 1.1, fifty links enlarge a change by the factor $$1.1^{50} = 117$$. This is the growth by a fixed factor of lesson 4.1, with links in the place of years. A long chain passes changes on in good measure only if its rates are extremely close to 1 in size, or if those above 1 make up for those below it. They have to do so by multiplication: 1.25 makes up for 0.8, but 1.5 does not make up for 0.5, since the product of the two is 0.75. Otherwise it is numb to its input, or it is so jumpy that the smallest change of the input throws the output about.

{% include figure.html name="ch-long" caption="The rate of a chain of equal links, against the number of links, on a scale where each mark is ten times the one below. With a rate of 1.1 in each link the product has passed 100 after 50 links. With 0.9 it has fallen to half a per cent." %}

{% include viz.html type="function-plot" family="layers" caption="A chain of equal links. Each link is the curve w · x ÷ √(1 + x²), which Step 4 differentiated, and the picture shows the whole chain of n links. Choose a start x and read off the slopes that the value meets on its way. Their product is the slope of the chain at x. Make the chain longer and watch it go flat almost everywhere, and steep in one narrow place." %}

### Step 7: Where the rule stops

The chain rule needs two things: the inner function has a derivative at x, and the outer function has a derivative at the value that arrives. When one of them fails, the rule says nothing. That is not the same as saying that the chain has no derivative.

**A corner in the outer function.** The absolute value has a corner at 0. In $$\lvert x^2 - 1 \rvert$$ the inside arrives at 0 when x = 1, and it arrives there moving, with the rate 2. The chain has a corner at x = 1: its slope is −2 from the left and 2 from the right. The same happens at x = −1.

{% include figure.html name="ch-corner" caption="The curve of the absolute value of x² − 1. Where the inside passes through 0 with a slope that is not 0, the corner of the absolute value becomes a corner of the chain." %}

**The rule is silent, and the chain is smooth.** In $$\lvert x^2 \rvert$$ the inside also arrives at the corner, at x = 0. But the chain is simply x², as smooth as a function can be. And $$\bigl(\sqrt[3]{x}\bigr)^3$$ is x itself, although the cube root has a vertical tangent at 0 and no derivative there. In such places go back to the definition, or simplify the chain first. A failed condition is a reason to look more closely. It is not an answer.

**A notation that hides the place.** $$f'(g(x))$$ means: differentiate f first, and then put g(x) in. It is the outer rate at the inner value, one of the two factors. $$\bigl(f(g(x))\bigr)'$$ means: put g(x) in first, and differentiate the result. It is the derivative of the chain, both factors. The two differ by the factor $$g'(x)$$, and that factor is exactly what gets forgotten.

**Two roads to the result.** In $$x\,(2x + 1)^4$$ the variable reaches the result on two roads: directly, as the first factor, and through the bracket. Step 4 handled that with the product rule, which has one term for each road. The chain rule alone covers one road. In an applied problem the second road is easy to overlook: the takings of a shop depend on the price directly, and also through the number of customers that the price leaves. Stage 13 writes the chain rule for any number of roads.

**Large steps.** Like every derivative, the product of the rates describes small changes. For a large change of x the inner value moves far, the outer rate is no longer the one at the starting place, and the per cents of Step 5 no longer multiply exactly.

## Where the formula comes from

Let g be differentiable at x, write u = g(x), and let f be differentiable at u. For a step h of x, write Δu for the change of the inner value, g(x + h) − g(x), and Δy for the change of the chain, f(u + Δu) − f(u). The claim is that $$\tfrac{\Delta y}{h}$$ goes to $$f'(u) \cdot g'(x)$$ as h goes to 0.

**The quick argument.** Step 1 did it with numbers. For every step with Δu not 0,

$$\frac{\Delta y}{h} = \frac{\Delta y}{\Delta u} \cdot \frac{\Delta u}{h}$$

The second factor goes to $$g'(x)$$. For the first, note that a differentiable function is continuous, which lesson 9.1 proved. So Δu goes to 0 as h does, and $$\tfrac{\Delta y}{\Delta u}$$ is a difference quotient of f at u with a step that goes to 0. It goes to $$f'(u)$$. By the product law of lesson 8.3 the whole goes to $$f'(u) \cdot g'(x)$$.

**The hole in it.** The argument divides by Δu, so it needs Δu not to be 0. If $$g'(x)$$ is not 0, that is safe: $$\tfrac{\Delta u}{h}$$ is close to a number that is not 0 once h is small, so Δu is not 0 either. The trouble is the case $$g'(x) = 0$$. Then Δu may be 0 for steps as small as you like.

The plainest example is a constant inner function. Its Δu is 0 for every step, the quick argument divides 0 by 0 in every line, and still the chain is a constant with the derivative 0, exactly as the rule says. Lesson 9.1 met a subtler one: the function $$x^2 \sin\tfrac{\pi}{x}$$, with the value 0 at 0. It has the derivative 0 at 0, and it returns to 0 at x = 1, ½, ⅓ and so on. For each of these steps Δu is 0.

So the quick argument proves the rule wherever the inner rate is not 0, and leaves a gap exactly where the inner function is level. A proof that divides by something has to say why that something is not 0. This is the place to look when you read one.

**The repair.** Avoid the division. For a step k of u that is not 0, let E(k) be the gap between the difference quotient of f and its limit:

$$\begin{aligned} &E(k) = \frac{f(u + k) - f(u)}{k} - f'(u) \\[4pt] &\text{and}\quad E(0) = 0 \end{aligned}$$

That f is differentiable at u says precisely that E(k) goes to 0 as k goes to 0. With the value 0 at 0, the function E is continuous there. Now solve for the change of f:

$$f(u + k) - f(u) = \bigl(f'(u) + E(k)\bigr) \cdot k$$

This holds for every k, and for k = 0 as well, where both sides are 0. It is the tangent line with its error, the form in which lesson 9.1 showed that the error vanishes faster than the step. Put k = Δu and divide by h, which is not 0:

$$\frac{\Delta y}{h} = \bigl(f'(u) + E(\Delta u)\bigr) \cdot \frac{\Delta u}{h}$$

Nothing was divided by Δu. As h goes to 0, the last factor goes to $$g'(x)$$. And Δu goes to 0, so E(Δu) goes to E(0) = 0: a continuous function of a continuous function, as in lesson 8.7. The right side goes to $$\bigl(f'(u) + 0\bigr) \cdot g'(x)$$. That is the chain rule, with no case left out.

**Chains of any length.** A chain of three links is an outer link after a chain of two. The rule gives the outer rate times the rate of the two-link chain, and the rule again splits that into two factors. By induction, as in lesson 5.5, a chain of n links has the product of n rates as its derivative, each taken at the value that arrives at its link.

**A power of a bracket, for every fraction.** Step 3 showed that $$x^r$$ has the derivative $$r\,x^{r-1}$$ for every fraction r and positive x. With that as the outer function,

$$(u^r)' = r\,u^{r-1} \cdot u'$$

for every fraction r, wherever u is positive and differentiable. Lesson 9.4 had this for whole exponents only.

**Rebuild, do not memorise.** Think of two magnifying glasses, or of the oak. The rates multiply, the unit in the middle cancels, and the outer rate is taken at the value that the inner function hands over. If you are ever unsure whether a factor belongs, compute one difference quotient of the whole chain and compare.

## Worked by hand

### Example 1: The pitch of a passing siren

**Asked.** You stand 20 metres from a long straight road. An ambulance passes at a steady 25 metres a second, which is 90 kilometres an hour, and its siren sounds at 700 hertz.

- (a) How fast does the distance between you and the ambulance change 4 seconds and 1 second before it is level with you, at that moment, and 1 second and 4 seconds after it?
- (b) Sound travels at 340 metres a second. A source whose distance from the listener changes at the rate d′ is heard at the frequency $$700 \cdot \tfrac{340}{340 + d'}$$. What do you hear at those five moments?
- (c) The pitch slides from high to low. The slide has no sharp beginning or end, so ask: about how long does most of it take? What would be different 5 metres from the road, or 80?

**Plan.** Start the clock when the ambulance is level with you. Its place along the road is then x = 25t, negative before and positive after. The distance d is the hypotenuse of a right triangle with the sides 20 and x. That makes d a chain: the time gives the place 25t, the place gives 400 + x², and the root of that is the distance. Differentiate it with the chain rule, put the times in, and then read the formula. Ignore the fraction of a second that the sound needs to reach you.

**Work.** (a) The distance is

$$d(t) = \sqrt{400 + (25t)^2} = \sqrt{400 + 625\,t^2}$$

The outside is a root and the inside is 400 + 625t² with the derivative 1,250t.

$$d'(t) = \frac{1}{2\sqrt{400 + 625\,t^2}} \cdot 1{,}250\,t = \frac{625\,t}{\sqrt{400 + 625\,t^2}}$$

The unit is right: 625 is a speed squared, so the top is in square metres a second and the bottom in metres.

| t in s | x in m | d in m | d′ in m/s | heard, Hz |
| --- | --- | --- | --- | --- |
| −4 | −100 | 101.98 | −24.51 | 754 |
| −1 | −25 | 32.02 | −19.52 | 743 |
| 0 | 0 | 20.00 | 0 | 700 |
| 1 | 25 | 32.02 | 19.52 | 662 |
| 4 | 100 | 101.98 | 24.51 | 653 |

A check at t = 1: the distances at 0.999 and 1.001 seconds are 31.996103 and 32.035147 metres. Their difference, divided by 0.002, is 19.52. ✓

(b) The last column comes from the formula in the question. Four seconds before the pass, d′ is −24.51, the bottom is 340 − 24.51 = 315.49, and the pitch is 700 · 340 ÷ 315.49 = 754 hertz. Four seconds after it the bottom is 364.51 and the pitch is 653 hertz. At the moment of passing you hear the true 700.

(c) Write the result with x = 25t:

$$d' = 25 \cdot \frac{x}{\sqrt{400 + x^2}} = 25 \cdot \frac{x}{d}$$

The fraction $$\tfrac{x}{d}$$ is the adjacent side over the hypotenuse in the triangle, the cosine of the angle between the road and your line of sight, from lesson 6.2. So d′ is the part of the ambulance's speed that points along the line of sight.

- Far away the line of sight lies almost along the road, the fraction is close to −1 or 1, and the distance changes at almost the full 25 metres a second.
- Level with you, the line of sight is at right angles to the road and no part of the speed points at you. For an instant the distance stands still. Step 6 says the same without geometry: the inside 400 + 625t² has its lowest point at t = 0, and a level link makes the chain level.

Divide top and bottom of the fraction by 20 and call $$\tfrac{x}{20}$$ by the name z. Then $$d' = 25 \cdot \tfrac{z}{\sqrt{1 + z^2}}$$: the curve of Step 4 that rises from −1 to 1, stretched. At z = −1 and z = 1 it stands at 71 per cent of its full height. Those are the places x = −20 and x = 20, and the ambulance needs 1.6 seconds from one to the other. In those 1.6 seconds d′ goes from −17.68 to 17.68 and the pitch falls from 738 to 665 hertz, which is most of the slide.

The width of the slide is set by z, the place along the road measured in distances from the road. Five metres from the road the same stretch of z takes 0.4 seconds, and the pitch seems to drop at once. Eighty metres away it takes 6.4 seconds, and the pitch glides. The top and the bottom of the slide are the same in all three cases. Its length tells you how far away the road is.

{% include figure.html name="ch-siren" caption="Above, the road, the listener and the line of sight at five moments. Below, the rate at which the distance changes, for listeners 5, 20 and 80 metres from the road. All three curves run from −25 to 25. The nearer the listener, the more suddenly the curve crosses." %}

**Close.** The formula was checked three ways: by its unit, by one difference quotient, and by its values far away, where it has to give the full speed. Then it was read, and the reading said more than the table. A radar gun at the side of a road measures d′ and not the speed, so it reads a little low, by the same fraction $$\tfrac{x}{d}$$: 2 per cent low at 100 metres for a gun 20 metres off the road. And a satellite that passes overhead sends a radio tone that slides in just this way. The first satellite navigation system, Transit, found a ship's position from the shape of that slide.

**Answer:** (a) −24.5, −19.5, 0, 19.5 and 24.5 metres a second. (b) 754, 743, 700, 662 and 653 hertz. (c) Most of the slide takes 1.6 seconds at 20 metres from the road, 0.4 seconds at 5 metres and 6.4 seconds at 80 metres.

### Example 2: Your move. A car at full power

An electric car with its driver has a mass of 2,000 kilograms. Except when the car is slow, its motor can put 150 kilowatts into the motion, and that number is the same at every speed. The energy of motion of a mass m at the speed v is

$$E = \tfrac12\,m\,v^2$$

in joules, with m in kilograms and v in metres a second. Power is the rate at which energy arrives, and a watt is a joule a second. Leave out the resistance of the air and of the tyres.

- (a) The speed is some function v(t) of the time, and nobody has given you its formula. Differentiate E with respect to the time all the same.
- (b) All 150 kilowatts go into the motion. Find the acceleration at 50, 100 and 150 kilometres an hour. Why can your formula not hold near v = 0?
- (c) By Newton's law the force on the car is its mass times its acceleration. Write the result of (a) with the force in it. What does it say about the pull of a motor of fixed power?
- (d) The car brakes at 8 metres a second in each second from 144 kilometres an hour. At what rate do the brakes take energy out of the motion at the start, and at half that speed? Compare with the motor.

Work each part before you open it.

<details class="check" markdown="1">
<summary>Parts (a) and (b): the rate of the energy, and the acceleration</summary>

(a) E is a chain: the time gives the speed, and the speed gives the energy. The outer function $$\tfrac12 m v^2$$ has the derivative mv with respect to v. The inner function is v(t), and its derivative is the acceleration v′.

$$\frac{dE}{dt} = \frac{dE}{dv} \cdot \frac{dv}{dt} = m\,v \cdot v'$$

The v′ stays in the result as a symbol. The chain rule does not need a formula for the inside. It needs its rate, exactly as with the oaks.

(b) With all the power in the motion, $$m\,v\,v' = 150{,}000$$, so

$$v' = \frac{150{,}000}{2{,}000 \cdot v} = \frac{75}{v}$$

| speed | in m/s | acceleration |
| --- | --- | --- |
| 50 km/h | 13.89 | 5.40 m/s² |
| 100 km/h | 27.78 | 2.70 m/s² |
| 150 km/h | 41.67 | 1.80 m/s² |

Three times the speed, a third of the acceleration. The unit works out: watts are kilograms times metres squared over seconds cubed, and divided by kilograms and by metres a second that leaves metres a second squared.

Near v = 0 the formula gives accelerations without limit: 75 metres a second squared at 1 metre a second. No tyre can pass that on. On a dry road the grip ends near 8 metres a second squared, and 75 ÷ v is below 8 only above 9.4 metres a second, which is 34 kilometres an hour. Below that speed the grip sets the acceleration, and above it the power does.

</details>

<details class="check" markdown="1">
<summary>Parts (c) and (d): force times speed, and the brakes</summary>

(c) The product m · v′ is the force F. So

$$\frac{dE}{dt} = F \cdot v$$

Power is force times speed. A motor of fixed power P pulls with the force $$\tfrac{P}{v}$$, which fades as the speed rises. The same car that leaps away from a junction labours when it overtakes on a motorway, with the same 150 kilowatts. The rule holds for anything that delivers power: a cyclist who puts out 200 watts pushes with 100 newtons at 2 metres a second on a steep hill, and with 20 newtons at 10 metres a second on the flat.

(d) Now v′ = −8. At 144 kilometres an hour the speed is 40 metres a second.

$$\frac{dE}{dt} = 2{,}000 \cdot 40 \cdot (-8) = -640{,}000 \text{ watts}$$

The brakes take out 640 kilowatts, more than four times what the motor can put in. At 20 metres a second it is 320 kilowatts. An electric car can run its motor as a generator and send some of this back into the battery, but hardly more than the motor's own 150 kilowatts. The rest becomes heat in the brakes, and at a steady deceleration they work hardest at the very start.

**Check.** One second after the start of the braking the speed is 32 metres a second. The energy has gone from $$\tfrac12 \cdot 2{,}000 \cdot 40^2 = 1{,}600{,}000$$ joules to $$\tfrac12 \cdot 2{,}000 \cdot 32^2 = 1{,}024{,}000$$: a loss of 576,000 joules in one second. The rate at the start of that second was 640,000 watts and at its end 2,000 · 32 · 8 = 512,000, and 576,000 lies midway between them. ✓

{% include figure.html name="ch-power" caption="On the left the acceleration that 150 kilowatts can give a car of 2,000 kilograms. Below 34 kilometres an hour the grip of the tyres is the limit, and above it the curve 75 ÷ v. On the right the power that the brakes take out at a deceleration of 8 metres a second squared, against the power of the motor." %}

</details>

**Answer:** (a) $$\tfrac{dE}{dt} = m\,v\,v'$$. (b) 5.40, 2.70 and 1.80 metres a second squared; near v = 0 the tyres' grip is the limit. (c) Power is force times speed, so the pull is P ÷ v. (d) 640 kilowatts at the start and 320 at half the speed, against 150 for the motor.

### Example 3: Off the usual path. A copy of a copy of a copy

**Asked.** An office copier makes its copies a little harder than the original: light tones come out lighter and dark tones darker, so that text looks crisp. If x is the brightness of a patch on the original, from 0 for black to 1 for white, the copy shows the brightness

$$s(x) = 3x^2 - 2x^3$$

A dark photograph has two neighbouring patches with the brightness 0.30 and 0.31. The photograph is copied, the copy is copied, and that copy is copied again. Is the difference between the two patches larger or smaller on the third copy, and by what factor?

**The wrong turn.** "One copy multiplies a small difference by $$s'(x) = 6x - 6x^2$$. At 0.3 that is 1.26. Three copies multiply by 1.26 three times, and 1.26³ is 2.0. The detail comes out twice as strong."

This multiplies rates, as the chain rule says. But it takes all three at 0.3, and only the first copier works there. The second one receives what the first one hands over.

**Plan.** Run the brightness forwards through the three copies, take the rate of each copy at the value that arrives, and multiply. Then test the result on the two patches themselves.

**Work.** The rate of one copy is $$s'(x) = 6x\,(1 - x)$$.

| copy | arrives | rate there | leaves |
| --- | --- | --- | --- |
| 1 | 0.3 | 1.26 | 0.216 |
| 2 | 0.216 | 1.0161 | 0.1198 |
| 3 | 0.1198 | 0.6327 | 0.0396 |

$$1.26 \cdot 1.0161 \cdot 0.6327 = 0.81$$

A small difference at 0.3 comes out of the third copy smaller, with the factor 0.81. The test with the lighter patch and the darker one:

| | lighter | darker | difference |
| --- | --- | --- | --- |
| original | 0.31 | 0.30 | 0.01 |
| copy 1 | 0.22872 | 0.21600 | 0.01272 |
| copy 2 | 0.13301 | 0.11981 | 0.01320 |
| copy 3 | 0.04837 | 0.03963 | 0.00874 |

The detail grows on the first copy, barely grows on the second, and has shrunk on the third. Its factor after three copies is 0.87, close to the 0.81 of the derivative. They are not equal because a hundredth is not a very small step on this curve. For patches at 0.300 and 0.301 the factor is 0.816.

**Close.** The wrong turn was wrong by a factor of two and a half, and wrong about the direction. Each copy makes the dark patch darker, and so moves it to a part of the curve that is flatter. The later copies work where the curve is nearly level, and there they pass almost nothing on. Two more copies and the difference is under a hundredth of what it was.

At the brightness 0.5 the story is the opposite. The copier leaves a mid grey as it is, since s(0.5) = 0.5, so every copy works at the same place, and there the rates really are all the same: 1.5³ = 3.375. Patches at 0.50 and 0.51 are 0.0337 apart on the third copy. The same machine pulls the middle greys apart and crushes the dark ones and the light ones. That is why a copy of a copy of a copy ends as black and white with nothing in between.

Raising a single rate to a power is right only where the value does not move from link to link. Lesson 5.6 called such a place a fixed point.

*How to notice:* the units cannot warn you here, because every link takes a brightness and gives a brightness. Write the value that arrives next to every rate. And test the result on two real neighbours, which costs a few lines and settles it.

{% include figure.html name="ch-copies" caption="On the left the curve of one copy, and the way of a dark patch through three copies. At each landing the curve is flatter than at the one before. On the right the factor by which a small difference has been multiplied after each copy: for a patch at 0.3 it rises and then collapses, and the wrong turn's power of 1.26 goes the other way." %}

**Answer:** Smaller. A small difference at 0.3 is multiplied by 1.26 · 1.0161 · 0.6327 = 0.81 in three copies, and the two patches end 0.0087 apart, where the wrong turn expected 0.02.

## What people get wrong

- **The derivative of the outside is the derivative of the chain.** It is one of the two factors. $$3\,(x^2 + 1)^2$$ is the rate of the cube at the right place, and it ignores that the bracket itself moves 2x times as fast as x. *How to notice:* if the inside is anything but a plain x, a second factor has to appear. At x = 1 a difference quotient of (x² + 1)³ gives 24 and the half-finished answer gives 12.
- **The outer rate is taken at x.** It is taken at the value that the inner function hands over. For $$f(g(x))$$ the factor is $$f'(g(x))$$ and not $$f'(x)$$. *How to notice:* write a small table of what arrives at each link and take each rate from its own row. If all your rates were taken at the same number, and the links change that number, something is wrong.
- **The inside is differentiated where it stands.** $$(x^2 + 1)^4$$ does not become $$4\,(2x)^3$$. In the outer factor the inside stays exactly as it was, and its derivative appears once, as a factor of its own: $$4\,(x^2 + 1)^3 \cdot 2x$$. *How to notice:* the original inside must still be visible in your answer.
- **Every bracket means the chain rule first.** In $$x\,(2x + 1)^4$$ the last operation is a multiplication, so the product rule leads and the chain rule works inside it. *How to notice:* ask what you would do last when computing a value. That operation names the first rule.
- **One extra factor is always enough.** A chain of four links has four factors. Stopping after the first inside is the commonest slip in long expressions. *How to notice:* count the operations that it takes to compute a value, and count the factors of your answer.
- **dy over du times du over dx is cancelling, and nothing more.** It is a good memory aid, and the units really do cancel. But it hides where each rate is taken, and it does not carry over to second derivatives: Problem 13 finds a v² that no cancelling would predict. *How to notice:* write the place next to each symbol when numbers are put in.
- **A rate that was measured at one working point holds at another.** A sensitivity or an elasticity is a rate, and it belongs to the place where it was measured. A link that passed changes on well last year can be nearly flat where it works today. *How to notice:* ask at what value of its input the number was measured, and compare with the value that arrives now.
- **Per cents multiply along a chain for changes of any size.** They multiply for rates, which means for small changes. Ten per cent more power for the rower is 3.1 per cent less time and not 3.3. *How to notice:* when a change is more than a few per cent, push the two values through the chain themselves.
- **A long chain behaves like one of its links.** Fifty links that each pass on 90 per cent pass on half a per cent together. *How to notice:* multiply. A product of many factors that all lie a little below 1 is small, and one of many that all lie a little above 1 is large. Only factors on both sides of 1 can make up for each other.
- **Where a link has no derivative, the chain has none.** The rule is silent there, and the chain can be perfectly smooth: $$\lvert x^2 \rvert$$ is x². *How to notice:* simplify first, or go back to the difference quotient.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Differentiate. Name the inside first.

- (a) $$(2x + 5)^7$$
- (b) $$(x^2 - 3x)^4$$
- (c) $$\sqrt{4x + 1}$$
- (d) $$\dfrac{1}{(x^2 + 1)^3}$$
- (e) $$\sqrt[3]{x^2 + 7}$$
- (f) $$\left(\dfrac{x - 1}{x + 1}\right)^3$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The inside is 2x + 5 with the rate 2, and the outside is u⁷:

$$7\,(2x + 5)^6 \cdot 2 = 14\,(2x + 5)^6$$

(b) The inside is x² − 3x with the rate 2x − 3:

$$4\,(x^2 - 3x)^3\,(2x - 3)$$

(c) The inside is 4x + 1 with the rate 4, and the outside is a root:

$$\frac{1}{2\sqrt{4x + 1}} \cdot 4 = \frac{2}{\sqrt{4x + 1}}$$

(d) Write it as $$(x^2 + 1)^{-3}$$. The inside has the rate 2x:

$$-3\,(x^2 + 1)^{-4} \cdot 2x = -\frac{6x}{(x^2 + 1)^4}$$

(e) Write it as $$(x^2 + 7)^{1/3}$$:

$$\frac13\,(x^2 + 7)^{-2/3} \cdot 2x = \frac{2x}{3\,(x^2 + 7)^{2/3}}$$

(f) The inside is a quotient. By the quotient rule its rate is

$$\frac{(x + 1) - (x - 1)}{(x + 1)^2} = \frac{2}{(x + 1)^2}$$

and the outside is u³:

$$3\left(\frac{x - 1}{x + 1}\right)^2 \cdot \frac{2}{(x + 1)^2} = \frac{6\,(x - 1)^2}{(x + 1)^4}$$

**Check.** For (e) at x = 1: the inside is 8, and $$8^{2/3} = 4$$, so the formula gives $$\tfrac{2}{12} = 0.1667$$. The cube root of 1.001² + 7 is 2.00016674, which is 0.00016674 above 2. Divided by 0.001 that is 0.1667. ✓

**Answer:** (a) $$14\,(2x + 5)^6$$. (b) $$4\,(x^2 - 3x)^3\,(2x - 3)$$. (c) $$\tfrac{2}{\sqrt{4x + 1}}$$. (d) $$-\tfrac{6x}{(x^2 + 1)^4}$$. (e) $$\tfrac{2x}{3\,(x^2 + 7)^{2/3}}$$. (f) $$\tfrac{6\,(x - 1)^2}{(x + 1)^4}$$.

</details>

**2.** For each function, say what is done last when a value is computed. Then differentiate.

- (a) $$x^2\,(3x - 1)^5$$
- (b) $$\sqrt{1 + \sqrt{x}}$$
- (c) $$\bigl((x^2 + 1)^3 + 1\bigr)^2$$
- (d) $$x\,\sqrt{4 - x^2}$$
- (e) $$(3x - 2)^4\,(x + 1)^3$$
- (f) $$\left(\dfrac{x}{x + 1}\right)^2$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Last comes a multiplication, so the product rule leads:

$$\begin{aligned} &2x\,(3x - 1)^5 + x^2 \cdot 5\,(3x - 1)^4 \cdot 3 \\[4pt] &\quad = x\,(3x - 1)^4\,\bigl(2\,(3x - 1) + 15x\bigr) \\[4pt] &\quad = x\,(3x - 1)^4\,(21x - 2) \end{aligned}$$

(b) Last comes the outer root. The inside is $$1 + \sqrt{x}$$ with the rate $$\tfrac{1}{2\sqrt{x}}$$:

$$\frac{1}{2\sqrt{1 + \sqrt{x}}} \cdot \frac{1}{2\sqrt{x}} = \frac{1}{4\,\sqrt{x}\,\sqrt{1 + \sqrt{x}}}$$

(c) Last comes the square. Its inside is (x² + 1)³ + 1, which holds a chain of its own. Four links, four factors:

$$\begin{aligned} &2\,\bigl((x^2 + 1)^3 + 1\bigr) \cdot 1 \cdot 3\,(x^2 + 1)^2 \cdot 2x \\[4pt] &\quad = 12x\,(x^2 + 1)^2\,\bigl((x^2 + 1)^3 + 1\bigr) \end{aligned}$$

(d) Last comes a multiplication. The root has the inside 4 − x² with the rate −2x:

$$\begin{aligned} &\sqrt{4 - x^2} + x \cdot \frac{-2x}{2\sqrt{4 - x^2}} = \frac{(4 - x^2) - x^2}{\sqrt{4 - x^2}} \\[4pt] &\quad = \frac{4 - 2x^2}{\sqrt{4 - x^2}} \end{aligned}$$

(e) Last comes a multiplication, and both factors are chains:

$$4\,(3x - 2)^3 \cdot 3 \cdot (x + 1)^3 + (3x - 2)^4 \cdot 3\,(x + 1)^2$$

Take out $$3\,(3x - 2)^3\,(x + 1)^2$$. What is left is 4(x + 1) + (3x − 2) = 7x + 2:

$$3\,(3x - 2)^3\,(x + 1)^2\,(7x + 2)$$

(f) Last comes the square. The inside is a quotient with the rate $$\tfrac{(x + 1) - x}{(x + 1)^2} = \tfrac{1}{(x + 1)^2}$$:

$$2 \cdot \frac{x}{x + 1} \cdot \frac{1}{(x + 1)^2} = \frac{2x}{(x + 1)^3}$$

**Check.** For (c) at x = 1, run the value forwards. Square and add 1: 1 arrives, the rate is 2, and 2 leaves. Cube: 2 arrives, the rate is 12, and 8 leaves. Add 1: the rate is 1, and 9 leaves. Square: 9 arrives, the rate is 18. The product is 2 · 12 · 1 · 18 = 432, and the formula gives 12 · 4 · 9 = 432. ✓ For (b) at x = 9 the formula gives $$\tfrac{1}{4 \cdot 3 \cdot 2} = 0.04167$$, and the function goes from 2 to 2.00004167 between 9 and 9.001. ✓

**Answer:** (a) $$x\,(3x - 1)^4\,(21x - 2)$$. (b) $$\tfrac{1}{4\sqrt{x}\,\sqrt{1 + \sqrt{x}}}$$. (c) $$12x\,(x^2 + 1)^2\,\bigl((x^2 + 1)^3 + 1\bigr)$$. (d) $$\tfrac{4 - 2x^2}{\sqrt{4 - x^2}}$$. (e) $$3\,(3x - 2)^3\,(x + 1)^2\,(7x + 2)$$. (f) $$\tfrac{2x}{(x + 1)^3}$$.

</details>

**3.** Two functions f and g are known only through this table.

| x | f(x) | f′(x) | g(x) | g′(x) |
| --- | --- | --- | --- | --- |
| 1 | 3 | −2 | 2 | 5 |
| 2 | 1 | 4 | 3 | −1 |
| 3 | 2 | 0.5 | 1 | 3 |

Find the derivative of each chain at the place named.

- (a) $$f(g(x))$$ at x = 1
- (b) $$g(f(x))$$ at x = 1
- (c) $$f(f(x))$$ at x = 2
- (d) $$g(g(g(x)))$$ at x = 1
- (e) $$\bigl(f(x)\bigr)^2$$ at x = 3
- (f) $$\sqrt{g(x)}$$ at x = 2

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The inner function g takes 1 to 2. The outer rate is taken there: $$f'(2) \cdot g'(1) = 4 \cdot 5 = 20$$.

(b) Now f is the inner function, and it takes 1 to 3: $$g'(3) \cdot f'(1) = 3 \cdot (-2) = -6$$. The order matters: the two chains of the same two functions have the rates 20 and −6 at the same place.

(c) f takes 2 to 1: $$f'(1) \cdot f'(2) = (-2) \cdot 4 = -8$$.

(d) The value runs 1, 2, 3: g takes 1 to 2 and 2 to 3. The three rates are taken at 1, 2 and 3:

$$g'(1) \cdot g'(2) \cdot g'(3) = 5 \cdot (-1) \cdot 3 = -15$$

(e) The outside is u² with the rate 2u, and u = f(3) = 2: $$2 \cdot 2 \cdot f'(3) = 4 \cdot 0.5 = 2$$.

(f) The outside is a root, and u = g(2) = 3: $$\tfrac{1}{2\sqrt3} \cdot g'(2) = -\tfrac{1}{2\sqrt3} = -0.289$$.

**Check.** There is nothing to compare with, since the functions have no formulas. So check the reading of the table instead: in every part, the outer rate must come from the row that the inner value points to. In (a) the tempting $$f'(1) \cdot g'(1) = -10$$ takes both rates from the first row, and it has even the wrong sign.

**Answer:** (a) 20. (b) −6. (c) −8. (d) −15. (e) 2. (f) −0.289.

</details>

**4.** The power rule for every fraction.

- (a) Write $$x^{5/2}$$ as a power of a root and differentiate it with the chain rule. Compare with the power rule, and find the value at x = 4.
- (b) Differentiate $$x^{-2/5}$$ and find the value at x = 32.
- (c) The forester's rule of Step 5 is $$M = 0.1\,D^{2.5}$$. Find $$\tfrac{dM}{dD}$$ at D = 24. Use it to estimate how much heavier a tree of 25 centimetres is, and compare with the rule itself.
- (d) Differentiate $$(x^2 + 1)^{3/2}$$ and find the value at x = 0.75.
- (e) Suppose you knew only that the cube root $$w(x) = \sqrt[3]{x}$$ has a derivative, and not what it is. Differentiate both sides of $$\bigl(w(x)\bigr)^3 = x$$ and solve for w′. What goes wrong at x = 0?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$x^{5/2} = \bigl(\sqrt{x}\bigr)^5$$. The inside is the root, with the rate $$\tfrac{1}{2\sqrt{x}}$$:

$$5\,\bigl(\sqrt{x}\bigr)^4 \cdot \frac{1}{2\sqrt{x}} = \frac52\,\bigl(\sqrt{x}\bigr)^3 = \frac52\,x^{3/2}$$

The power rule says the same: the exponent comes down and drops by one. At x = 4 the root is 2, and the value is $$\tfrac52 \cdot 8 = 20$$.

(b) $$-\tfrac25\,x^{-7/5}$$. At x = 32 the fifth root is 2, so $$32^{-7/5} = 2^{-7} = \tfrac{1}{128}$$, and the value is $$-\tfrac{0.4}{128} = -0.003125$$.

(c) $$\tfrac{dM}{dD} = 0.25\,D^{1.5}$$. At D = 24: $$24^{1.5} = 24 \cdot \sqrt{24} = 117.58$$, so the rate is 29.39 kilograms for each centimetre. A tree that is one centimetre thicker should be about 29.4 kilograms heavier. The rule itself gives M(24) = 282.18 and M(25) = 0.1 · 3,125 = 312.50, a difference of 30.32. The estimate is a little low because the curve gets steeper on the way, and a centimetre is not a very small step.

(d) The inside is x² + 1 with the rate 2x:

$$\frac32\,(x^2 + 1)^{1/2} \cdot 2x = 3x\,\sqrt{x^2 + 1}$$

At x = 0.75 the root is 1.25, and the value is 3 · 0.75 · 1.25 = 2.8125.

(e) The left side is a chain with the outside u³ and the inside w. The right side has the derivative 1:

$$3\,w^2 \cdot w' = 1 \qquad\text{so}\qquad w' = \frac{1}{3\,w^2} = \frac13\,x^{-2/3}$$

That is the power rule for the exponent ⅓, found without any limit. At x = 0 the equation reads 3 · 0 · w′ = 1, which no number w′ satisfies. So the assumption fails there: the cube root has no derivative at 0. Lesson 9.1 saw the reason, a vertical tangent.

**Check.** For (d): $$(0.751^2 + 1)^{3/2}$$ minus $$(0.749^2 + 1)^{3/2}$$, divided by 0.002, is 2.8125. ✓

**Answer:** (a) $$\tfrac52\,x^{3/2}$$, which is 20 at x = 4. (b) $$-\tfrac25\,x^{-7/5}$$, which is −0.003125 at x = 32. (c) 29.39 kilograms for each centimetre; the estimate is 29.4 kilograms and the rule gives 30.32. (d) $$3x\,\sqrt{x^2 + 1}$$, which is 2.8125. (e) $$w' = \tfrac13\,x^{-2/3}$$; at 0 the equation has no solution, and the cube root has no derivative there.

</details>

**5.** Six derivatives were handed in. Which are right? Repair the others, and say what went wrong in each.

- (a) $$(3x + 1)^5$$ was given the derivative $$5\,(3x + 1)^4$$.
- (b) $$\sqrt{x^2 + 9}$$ was given $$\tfrac{x}{\sqrt{x^2 + 9}}$$.
- (c) $$(x^2 + 1)^4$$ was given $$4\,(2x)^3$$.
- (d) $$\tfrac{1}{(2x - 1)^2}$$ was given $$-\tfrac{4}{(2x - 1)^3}$$.
- (e) For $$f(u) = u^2$$ and $$g(x) = x^3 + 2$$, the derivative of $$f(g(x))$$ at x = 1 was given as $$f'(1) \cdot g'(1) = 2 \cdot 3 = 6$$.
- (f) $$x\,(x + 1)^3$$ was given $$3x\,(x + 1)^2$$.

<details class="check" markdown="1">
<summary>Solution</summary>

A difference quotient with the step 0.001 tests each one.

(a) Wrong. At x = 0 the answer says 5. But 1.003⁵ = 1.015090, and the quotient is 15.09. The inner rate 3 is missing: $$15\,(3x + 1)^4$$.

(b) Right. At x = 4 it says 0.8, and $$\sqrt{4.001^2 + 9} = 5.000800$$, a quotient of 0.800.

(c) Wrong. At x = 1 the answer says 32. But 2.002001⁴ = 16.064128, and the quotient is 64.13. The inside was differentiated where it stood. It has to stay, and its rate comes as a separate factor: $$4\,(x^2 + 1)^3 \cdot 2x = 8x\,(x^2 + 1)^3$$, which is 64 at x = 1.

(d) Right. The function is $$(2x - 1)^{-2}$$, and $$-2\,(2x - 1)^{-3} \cdot 2$$ is the answer given. At x = 1 it says −4, and $$\tfrac{1}{1.002^2} = 0.996012$$, a quotient of −3.99.

(e) Wrong. The outer rate was taken at x = 1. The inner function hands over g(1) = 3, and $$f'(3) = 6$$. The derivative is 6 · 3 = 18. The chain is (x³ + 2)², and at 1.001 it has the value 9.018027, a quotient of 18.03.

(f) Wrong. Last comes a multiplication, so the product rule leads, and its first term was left out: $$(x + 1)^3 + 3x\,(x + 1)^2 = (x + 1)^2\,(4x + 1)$$. At x = 1 that is 20, where the answer given says 12. The function has the value 8.020018 at 1.001, a quotient of 20.02.

**Check.** The two right ones were tested as hard as the four wrong ones. A test that is only run on answers you already distrust proves little.

**Answer:** (b) and (d) are right. (a) $$15\,(3x + 1)^4$$: the inner rate was missing. (c) $$8x\,(x^2 + 1)^3$$: the inside was differentiated in place. (e) 18: the outer rate was taken at the wrong place. (f) $$(x + 1)^2\,(4x + 1)$$: the product rule was skipped.

</details>

### In the wild

**6.** A bond pays 1,000 euros in ten years and nothing before. If the interest rate in the market is r a year, written as a number, so 0.03 for 3 per cent, the bond is worth

$$P(r) = \frac{1{,}000}{(1 + r)^{10}}$$

euros today.

- (a) What is the bond worth at 3 per cent?
- (b) Find $$P'(r)$$. By how many euros, and by how many per cent of its value, does the price change when the interest rate rises from 3 per cent by one percentage point? Use the derivative.
- (c) Compute the exact prices at 4 per cent and at 2 per cent, and compare.
- (d) Do (b) and the first half of (c) again for a bond that pays in thirty years. What does the comparison say about lending for a long time?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 1.03¹⁰ = 1.343916, so P = 744.09 euros.

(b) Write the price as $$1{,}000\,(1 + r)^{-10}$$. The inside 1 + r has the rate 1:

$$P'(r) = -10{,}000\,(1 + r)^{-11} = -\frac{10}{1 + r} \cdot P(r)$$

At r = 0.03 that is $$-\tfrac{10}{1.03} \cdot 744.09 = -7{,}224$$ euros for each unit of r. A percentage point is 0.01 of a unit, so the price falls by about 72.24 euros. As a share of the price, the rate is $$-\tfrac{10}{1.03} = -9.71$$ for each unit: 9.71 per cent of the value for each percentage point.

(c) At 4 per cent: 1.04¹⁰ = 1.480244, and P = 675.56. The price has fallen by 68.53 euros, which is 9.21 per cent. At 2 per cent: 1.02¹⁰ = 1.218994, and P = 820.35. The price has risen by 76.26 euros, which is 10.25 per cent.

The derivative said 72.24 in both directions. It is the tangent line, and the curve bends upwards away from it: the true loss is smaller than the tangent says, and the true gain is larger. A whole percentage point is not a small step here.

(d) With the exponent 30 the same steps give $$P' = -\tfrac{30}{1 + r} \cdot P$$. At 3 per cent the bond is worth $$\tfrac{1{,}000}{2.427262} = 411.99$$ euros, and the rate is $$-\tfrac{30}{1.03} = -29.1$$ per cent of the value for each percentage point, about 120 euros. The exact price at 4 per cent is $$\tfrac{1{,}000}{3.243398} = 308.32$$, a fall of 25.2 per cent.

A rise of one point in the interest rate takes about a tenth off the ten-year bond and about a quarter off the thirty-year bond. The number $$\tfrac{n}{1 + r}$$, the years to the payment divided by 1 + r, is what the trade calls the modified duration of such a bond: the per cent that it loses for each point of interest. Whoever lends for a long time at a fixed rate carries this risk.

**Check.** The relative rate can be had without the price. By Step 5 the chain has the elasticity −10 against its inside 1 + r, and a step of 0.01 is 0.971 per cent of the inside, which stands at 1.03. Ten times that is 9.71 per cent. ✓

**Answer:** (a) 744.09 euros. (b) $$P' = -\tfrac{10}{1 + r}\,P$$: about 72.24 euros, or 9.71 per cent, for one point. (c) 675.56 and 820.35: a fall of 9.21 per cent and a rise of 10.25, because the curve bends away from its tangent. (d) 29.1 per cent for each point by the derivative, 25.2 per cent exactly. The longer the bond, the harder a rise of the interest rate hits it.

</details>

**7.** A unit of a network multiplies its input x by a weight w and puts the result through a function. Take the function L of lesson 9.2: L(z) = z for z at or above 0, and L(z) = 0.1z for z below 0. Its derivative is 1 for positive z and 0.1 for negative z. The unit receives the input x = 2 and gives the output y = L(w · x). The output should have been 3, and the error is measured by

$$E = (y - 3)^2$$

- (a) Write E as a chain of links that starts at w, and find its derivative with respect to w.
- (b) Let w = 1. Find y, E and the derivative. Then correct the weight as the search of lesson 9.3 would: subtract 0.1 times the derivative. What is the error now?
- (c) Do the same for w = −1. The error is ten times as large as in (b). Is the correction larger too?
- (d) Replace L by the function R of lesson 9.2, which is 0 for every negative z. What is the correction at w = −1?
- (e) Two units in a row give $$y = L\bigl(w_2 \cdot L(w_1 \cdot x)\bigr)$$. Take x = 2, $$w_1 = 1$$ and $$w_2 = -0.5$$, with the same target 3. Find the derivative of E with respect to $$w_1$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Three links lead from w to E: z = 2w, then y = L(z), then E = (y − 3)². Their rates are 2, then L′(z), then 2(y − 3).

$$\frac{dE}{dw} = 2\,(y - 3) \cdot L'(z) \cdot 2$$

(b) z = 2, which is positive, so y = 2 and L′ = 1. The error is (2 − 3)² = 1, and

$$\frac{dE}{dw} = 2 \cdot (-1) \cdot 1 \cdot 2 = -4$$

The corrected weight is 1 − 0.1 · (−4) = 1.4. Then y = 2.8 and E = 0.04.

(c) z = −2, which is negative, so y = −0.2 and L′ = 0.1. The error is (−3.2)² = 10.24, and

$$\frac{dE}{dw} = 2 \cdot (-3.2) \cdot 0.1 \cdot 2 = -1.28$$

The corrected weight is −1 + 0.128 = −0.872, and the error is still 10.08. The output is more than three times as far from its target as in (b), and the correction is about a third of what it was there. The unit works on the flat side of its function, and the flat link lets little through.

(d) R′(−2) = 0. The derivative is 0, and so is the correction, for this weight and for every weight nearby. With this input the unit cannot learn at all. Lesson 9.2 asked what happens to such a unit, and this is the reason.

(e) Run the value forwards and note the rate of each link.

| link | arrives | rate there | leaves |
| --- | --- | --- | --- |
| times x | $$w_1 = 1$$ | 2 | 2 |
| L | 2 | 1 | 2 |
| times $$w_2$$ | 2 | −0.5 | −1 |
| L | −1 | 0.1 | −0.1 |
| error | −0.1 | −6.2 | 9.61 |

The last rate is 2(y − 3) with y = −0.1, which is 2 · (−3.1).

$$\frac{dE}{dw_1} = 2 \cdot 1 \cdot (-0.5) \cdot 0.1 \cdot (-6.2) = 0.62$$

The pattern of all the parts: the correction of a weight is the product of how wrong the output is, the input that the weight multiplied, and the rates of all the links between that weight and the output. Each unit on the way contributes the derivative of its function at the input that it has just received. Lesson 9.2 said so and promised the reason, and the reason is the chain rule.

**Check.** For (e), with $$w_1 = 1.001$$ the values are 2.002, 2.002, −1.001 and −0.1001, and the error is (−3.1001)² = 9.61062. It rose by 0.00062 for a step of 0.001. ✓

**Answer:** (a) $$\tfrac{dE}{dw} = 4\,(y - 3) \cdot L'(2w)$$. (b) y = 2, E = 1, derivative −4; the new weight 1.4 has the error 0.04. (c) y = −0.2, E = 10.24, derivative −1.28; the new weight is −0.872 and the error still 10.08. (d) 0: the unit cannot learn from this input. (e) 0.62.

</details>

**8.** An anaesthetic runs into a patient's vein through a drip. Its concentration in the blood, in milligrams a litre, t hours after the start is

$$C(t) = \frac{8\,t}{t + 2}$$

The effect of the drug, as a share of the strongest effect that it can have, depends on the concentration:

$$E(C) = \frac{C^2}{C^2 + 16}$$

- (a) Find the two rates $$C'(t)$$ and $$E'(C)$$.
- (b) How fast is the effect rising half an hour, 2 hours and 14 hours after the start? Make a table with the concentration, both rates and their product.
- (c) The concentration rises fastest at the very start. How fast does the effect rise at t = 0? Explain. Then decide from a few values whether the effect rises fastest nearer to a quarter of an hour, half an hour or one hour.
- (d) An assistant remembers one number from a lecture, "the effect changes by 0.125 for each milligram a litre", and uses it at t = 14 hours. By what factor is the result wrong, and why?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Both are quotients.

$$C'(t) = \frac{8\,(t + 2) - 8t}{(t + 2)^2} = \frac{16}{(t + 2)^2}$$

$$E'(C) = \frac{2C\,(C^2 + 16) - C^2 \cdot 2C}{(C^2 + 16)^2} = \frac{32\,C}{(C^2 + 16)^2}$$

(b) The effect is a chain: the time gives the concentration, and the concentration gives the effect. Its rate is E′ at the concentration of that moment, times C′. In the table E′ is taken at the C of its row, and the last column is the product, the rate of the effect.

| t | C | C′ | E′ | product |
| --- | --- | --- | --- | --- |
| 0.5 | 1.6 | 2.56 | 0.1486 | 0.380 |
| 2 | 4 | 1 | 0.125 | 0.125 |
| 14 | 7 | 0.0625 | 0.0530 | 0.0033 |

The unit of the last column is shares of the full effect for each hour. After half an hour the effect is rising by 38 points of a hundred in an hour, and after 14 hours by a third of a point.

(c) At t = 0 the concentration is 0, and E′(0) = 0. The rate of the effect is 0 · 4 = 0, although the concentration is rising at its fastest, 4 milligrams a litre an hour. The outer link is level at the value that arrives, and a level link makes the chain level. The drug needs some concentration before the body answers at all.

A few more values of the product: 0.319 at a quarter of an hour, 0.380 at half an hour, 0.343 at three quarters, 0.284 at one hour. The effect rises fastest near half an hour. At the start the outer link is too flat, and later both links flatten.

(d) 0.125 is E′ at C = 4, the concentration at which the effect is half of its maximum. At t = 14 the concentration is 7, and E′(7) = 0.0530. The assistant's product is 0.125 · 0.0625 = 0.0078, and the right one is 0.0033. The result is 2.4 times too large, because the outer rate was taken at a place where the chain is not working.

**Check.** Put C(t) into E. With top and bottom multiplied by (t + 2)²:

$$E = \frac{64\,t^2}{64\,t^2 + 16\,(t + 2)^2} = \frac{4\,t^2}{5t^2 + 4t + 4}$$

The quotient rule gives the top $$8t\,(5t^2 + 4t + 4) - 4t^2\,(10t + 4) = 16t^2 + 32t$$, so the rate of the effect is

$$\frac{16\,t\,(t + 2)}{(5t^2 + 4t + 4)^2}$$

At t = 2 that is $$\tfrac{16 \cdot 2 \cdot 4}{32^2} = 0.125$$. ✓ The chain rule reached the same number without this formula.

**Answer:** (a) $$C' = \tfrac{16}{(t + 2)^2}$$ and $$E' = \tfrac{32\,C}{(C^2 + 16)^2}$$. (b) 0.380, 0.125 and 0.0033 of the full effect an hour. (c) 0, because the outer link is level at C = 0; the effect rises fastest near half an hour. (d) 2.4 times too large: the rate 0.125 belongs to C = 4 and not to C = 7.

</details>

**9.** A camera drone needs the power $$P = \tfrac{620}{\sqrt{\rho}}$$ watts to hover, where ρ is the density of the air in kilograms for each cubic metre. Its battery holds 100 watt-hours, so it can hover for $$T = \tfrac{6{,}000}{P}$$ minutes. The standard atmosphere has these densities, with the height in metres:

| height | 0 | 1,000 | 2,000 | 3,000 | 4,000 |
| --- | --- | --- | --- | --- | --- |
| ρ | 1.225 | 1.112 | 1.007 | 0.909 | 0.819 |

- (a) Find the power and the hover time at sea level and at 2,000 metres.
- (b) Find the rate of P against ρ at 2,000 metres, from the formula.
- (c) Find the rate of ρ against the height at 2,000 metres, from the table.
- (d) How many watts more does each 100 metres of height cost near 2,000 metres? Check against the table.
- (e) Answer (d) once more in per cents, and add the hover time as a third link.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At sea level $$\sqrt{1.225} = 1.1068$$, so P = 560.2 watts and T = 10.71 minutes. At 2,000 metres $$\sqrt{1.007} = 1.0035$$, so P = 617.8 watts and T = 9.71 minutes.

(b) $$P = 620\,\rho^{-1/2}$$, so

$$\frac{dP}{d\rho} = -310\,\rho^{-3/2}$$

At ρ = 1.007, $$\rho^{3/2} = 1.007 \cdot 1.0035 = 1.0105$$, and the rate is −306.8 watts for each kilogram per cubic metre.

(c) The table has no formula, so take the symmetric quotient of lesson 9.1 from the neighbours of 2,000:

$$\frac{0.909 - 1.112}{2{,}000} = -0.0001015$$

kilograms per cubic metre for each metre of height.

(d) The chain is height, density, power:

$$\begin{aligned} \frac{dP}{dh} &= (-306.8) \cdot (-0.0001015) \\[4pt] &= 0.0311 \text{ watts for each metre} \end{aligned}$$

That is 3.1 watts for each 100 metres. The table agrees: the powers at 1,000 and 3,000 metres are 587.9 and 650.3 watts, and their difference divided by 2,000 is 0.0312.

(e) Near 2,000 metres the density falls by $$\tfrac{0.0001015}{1.007}$$ of itself for each metre, which is 1.008 per cent for each 100 metres. The power goes with ρ to the exponent −½, so its elasticity is −½: the power rises by 0.504 per cent for each 100 metres. The hover time goes with one over the power, elasticity −1: it falls by 0.504 per cent, which is 0.049 minutes or about 3 seconds, for each 100 metres.

$$(-1.008) \cdot \bigl(-\tfrac12\bigr) \cdot (-1) = -0.504$$

**Check.** 0.504 per cent of 617.8 watts is 3.11 watts, the number of part (d). ✓

**Answer:** (a) 560.2 watts and 10.71 minutes; 617.8 watts and 9.71 minutes. (b) −306.8 watts for each kilogram per cubic metre. (c) −0.0001015 kilograms per cubic metre for each metre. (d) 3.1 watts for each 100 metres. (e) The density falls by 1.008 per cent, the power rises by 0.504 per cent and the hover time falls by 0.504 per cent, about 3 seconds, for each 100 metres.

</details>

**10.** An online shop pays for advertising. If it spends $$a$$ euros on advertising each day, it gets $$400\,\sqrt{a}$$ visitors a day. Three visitors in a hundred place an order, and an order leaves 25 euros after all other costs.

- (a) Write the chain from the advertising money to the daily margin, with the unit of each rate. What does one more euro of advertising bring when the shop spends 10,000 euros a day?
- (b) And when it spends 40,000?
- (c) Which spending leaves the most money after the advertising has been paid? How much?
- (d) At that spending the agency reports: "Each euro of advertising brings 2.67 visitors, worth 2 euros. Spend more." What has the agency computed?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Money, visitors, orders, margin:

$$\frac{\text{visitors}}{\text{euro}} \cdot \frac{\text{orders}}{\text{visitor}} \cdot \frac{\text{euros}}{\text{order}} = \frac{\text{euros of margin}}{\text{euro of advertising}}$$

The first rate is the derivative of $$400\sqrt{a}$$, which is $$\tfrac{200}{\sqrt{a}}$$. The other two links are straight lines with the rates 0.03 and 25. The chain has the rate

$$\frac{200}{\sqrt{a}} \cdot 0.03 \cdot 25 = \frac{150}{\sqrt{a}}$$

At a = 10,000 the root is 100: one more euro brings 2 visitors, 0.06 orders and 1.50 euros of margin. It pays.

(b) At a = 40,000 the root is 200: one more euro brings 1 visitor and 0.75 euros. The last euros cost more than they bring.

(c) What is left is the margin minus the advertising. It grows as long as one more euro brings more than one euro, and the best spending is where the rate is exactly 1:

$$\frac{150}{\sqrt{a}} = 1 \qquad \sqrt{a} = 150 \qquad a = 22{,}500$$

Then there are 60,000 visitors and 1,800 orders, the margin is 45,000 euros, and 22,500 euros are left. At 10,000 and at 40,000 euros of advertising, 20,000 are left.

(d) 60,000 visitors for 22,500 euros are 2.67 visitors for each euro. That is the average over all the money. The rate, what the next euro brings, is $$\tfrac{200}{150} = 1.33$$ visitors, worth exactly 1 euro. For a square-root law the rate is always half the average, because the exponent is ½. The agency has made the mistake of lesson 9.1's opening: it has answered a question about the next euro with a number about all of them.

**Check.** One euro more than 22,500: $$400\sqrt{22{,}501} = 60{,}001.33$$ visitors, 1.33 more. ✓

**Answer:** (a) $$\tfrac{150}{\sqrt{a}}$$ euros of margin for each euro: 1.50 at 10,000. (b) 0.75 at 40,000. (c) 22,500 euros a day, which leaves 22,500. (d) The average, 2.67 visitors for each euro. The rate is 1.33, half of it.

</details>

### Stretch

**11.** Running a function backwards. Suppose that g undoes f on some interval: g(f(x)) = x for every x in it. Suppose also that both functions are differentiable.

- (a) Differentiate both sides of g(f(x)) = x. What does the result say about the slopes of a function and of the function that undoes it?
- (b) The function $$f(x) = x^3 + x$$ rises everywhere, so it takes no value twice. It has no break, and it runs from as far down to as far up as you like, so by lesson 8.7 it takes every value. So it takes every value exactly once, and some function g undoes it. There is no handy formula for g. Find $$g'(2)$$ and $$g'(10)$$ all the same.
- (c) Use $$g'(2)$$ to estimate the solution of x³ + x = 2.1, and test your estimate.
- (d) Take f(x) = x³, which the cube root undoes. Get the derivative of the cube root from (a). What happens at 0?
- (e) An instrument shows the reading y = f(x) for a quantity x, and the reading can be off by 0.01. How far off can the quantity be, read back from the instrument, at a place where $$f'$$ is 5? And where it is 0.02? What does that say about using an instrument on the flat part of its curve?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The left side is a chain, and the right side has the derivative 1:

$$g'(f(x)) \cdot f'(x) = 1 \qquad\text{so}\qquad g'(f(x)) = \frac{1}{f'(x)}$$

The slope of the undoing function, at the value y = f(x), is one over the slope of f at x. If f turns a small step of x into a step five times as large, then g must turn that step back into a fifth of it.

(b) The rule needs the x that belongs to each value. f(1) = 2 and f(2) = 10. With $$f'(x) = 3x^2 + 1$$:

$$g'(2) = \frac{1}{f'(1)} = \frac14 \qquad g'(10) = \frac{1}{f'(2)} = \frac{1}{13}$$

Note where each rate is taken: g′ at the value 2 needs f′ at the place 1.

(c) The solution is g(2.1). Near 2, the function g changes by about a quarter of the change of its input: g(2.1) is about 1 + 0.25 · 0.1 = 1.025. Test: 1.025³ + 1.025 = 2.1019. The estimate is right to three digits, and the true solution, 1.0245, is a little smaller.

(d) With f(x) = x³ and y = x³, part (a) gives

$$g'(y) = \frac{1}{3x^2} = \frac{1}{3\,y^{2/3}}$$

because $$x = y^{1/3}$$. That is the power rule for the exponent ⅓. At y = 0 the slope of the cube is 0, and one over 0 is no number: the cube root has a vertical tangent there. Where a function is level, the function that undoes it is infinitely steep.

(e) Reading back is the undoing function, with the slope $$\tfrac{1}{f'}$$. Where $$f' = 5$$, an error of 0.01 in the reading is an error of 0.002 in the quantity. Where $$f' = 0.02$$, it is 0.5: fifty times the error of the reading. On the flat part of its curve an instrument turns small errors of the reading into large errors of the result. A gauge should be used where its curve is steep.

{% include figure.html name="ch-inverse" caption="The curve of x³ + x and the curve of the function that undoes it. Each is the mirror image of the other in the dashed line. A mirror swaps rise and run, so where one curve has the slope 4, the other has the slope ¼ at the mirrored point." %}

**Check.** For (b), the solutions of x³ + x = 10 and of x³ + x = 10.5 are 2 and 2.0378. The undoing function rose by 0.0378 for a step of 0.5, which is 0.076 for each unit, and $$\tfrac{1}{13} = 0.077$$. ✓

**Answer:** (a) $$g'(f(x)) = \tfrac{1}{f'(x)}$$: the slopes are reciprocals, each at its own place. (b) ¼ and $$\tfrac{1}{13}$$. (c) About 1.025; the true solution is 1.0245. (d) $$\tfrac13\,y^{-2/3}$$, and no derivative at 0. (e) 0.002 and 0.5: on the flat part of its curve an instrument magnifies the errors of the reading.

Lesson 9.7 uses the rule of part (a) to differentiate the inverse functions of the sine and the tangent.

</details>

**12.** One link, many times. Paper lab 5 followed the rule $$f(x) = a\,x\,(1 - x)$$ round after round, for several values of the number a.

- (a) The rule has a fixed point $$x^*$$ that is not 0: a value with $$f(x^*) = x^*$$. Find it, and find the slope $$f'(x^*)$$.
- (b) What is the derivative of n rounds of f at $$x^*$$? Why is every factor the same?
- (c) Take a = 2.8, and start 0.01 above the fixed point. What does (b) predict for the gap to the fixed point after 1, 2 and 5 rounds? Compare with the true values: the start 0.652857 leads to 0.634577, 0.649289, 0.637596, 0.646989 and 0.639504.
- (d) Do the same for a = 3.3, where the start 0.706970 leads to 0.683639, 0.713713, 0.674279 and 0.724769.
- (e) For which a does the fixed point pull nearby starts in?
- (f) The copier of Example 3 has the fixed points 0, 0.5 and 1. Find the slope at each. What does a slope of 0 do to a small gap? Follow a patch of the brightness 0.04 through two copies.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$a\,x\,(1 - x) = x$$ with x not 0 means a(1 − x) = 1, so

$$x^* = 1 - \frac1a$$

The rule is ax − ax², with the derivative a − 2ax. At the fixed point:

$$f'(x^*) = a - 2a\left(1 - \frac1a\right) = a - 2a + 2 = 2 - a$$

(b) The derivative of n rounds is the product of n slopes, each taken at the value that arrives. A value that starts at the fixed point stays there, so every round works at the same place $$x^*$$, and every factor is 2 − a:

$$(2 - a)^n$$

(c) For a = 2.8 the fixed point is $$1 - \tfrac{1}{2.8} = 0.642857$$ and the slope there is −0.8. A small gap is multiplied by about −0.8 in each round: it changes sides and shrinks.

| round | predicted gap | true gap |
| --- | --- | --- |
| 1 | −0.0080 | −0.0083 |
| 2 | 0.0064 | 0.0064 |
| 5 | −0.0033 | −0.0034 |

The prediction for round 5 is 0.01 · (−0.8)⁵ = −0.0033.

(d) For a = 3.3 the fixed point is 0.696970 and the slope is −1.3. The gap changes sides and grows: the rule predicts −0.0130, 0.0169, −0.0220 and 0.0286, and the true gaps are −0.0133, 0.0167, −0.0227 and 0.0278. The fixed point is still there, but nothing that starts beside it stays beside it.

(e) A small gap shrinks when the slope is between −1 and 1:

$$-1 < 2 - a < 1 \qquad\text{which is}\qquad 1 < a < 3$$

At a = 3 the slope is exactly −1, and this reading decides nothing. Apart from that border, this is the statement of the paper that lab 5 read: the slope at the fixed point is 2 − a, and the point is stable for a between 1 and 3. The lab got its 2 − a by writing out what one round does to a gap. With a derivative it is one line.

(f) $$s'(x) = 6x\,(1 - x)$$ is 0 at the fixed points 0 and 1, and 1.5 at 0.5. The middle grey pushes its neighbours away by half as much again in each copy. Black and white pull theirs in, and with a slope of 0 the pull is stronger than any fixed factor. Near 0 the curve is almost 3x², so a gap of 0.04 becomes about 3 · 0.04² = 0.0048, and that becomes about 0.00007. The true values are 0.00467 and 0.000065. The number of zeros after the point doubles with each copy.

**Check.** The fixed point of (c): 2.8 · 0.642857 · 0.357143 = 0.642857. ✓ And the gaps of (c) shrink by the factors −0.83, −0.78, −0.82, −0.79 and −0.81 from round to round, which wander around −0.8 as the value swings from side to side.

**Answer:** (a) $$x^* = 1 - \tfrac1a$$, with the slope 2 − a. (b) $$(2 - a)^n$$, because the value never leaves the fixed point. (c) −0.0080, 0.0064 and −0.0033, close to the true gaps. (d) The gap grows by the factor −1.3 in each round. (e) For a between 1 and 3. (f) 0, 1.5 and 0: a slope of 0 squares a small gap, here 0.04, then 0.0047, then 0.000065.

The factor reading is a statement about small gaps. That every start near enough to such a fixed point really ends in it needs one more tool, and lesson 9.14 brings it.

</details>

**13.** The chain rule twice. A speed bump is 2 metres long and 10 centimetres high. With x in metres from its middle, its profile is

$$H(x) = 0.1\,(1 - x^2)^2$$

for x between −1 and 1, in metres, and the road is flat outside. A car crosses it at a steady speed v, so that x = vt.

- (a) The height of a wheel as a function of the time is y(t) = H(vt). Find y′(t), and say what it means.
- (b) Differentiate once more. What is the acceleration y″(t) of the wheel up or down?
- (c) Find H′ and H″. What are the values of H″ at the top of the bump and at its foot?
- (d) Find the acceleration of the wheel at the top and at the foot for 9, 18 and 36 kilometres an hour. Gravity is 9.81 metres a second squared.
- (e) Why does a bump slow traffic down, when at walking pace nobody feels it?
- (f) A driver who brakes on the bump does not have x = vt. Show that for any way of driving x(t), the acceleration of the wheel is $$H''(x) \cdot x'^{\,2} + H'(x) \cdot x''$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The inside vt has the rate v:

$$y'(t) = H'(vt) \cdot v$$

The wheel rises at the slope of the bump times the speed along the road: metres up for each metre along, times metres along for each second.

(b) v is a constant factor, and $$H'(vt)$$ is again a chain with the inside vt:

$$y''(t) = H''(vt) \cdot v \cdot v = H''(vt) \cdot v^2$$

The inner rate has come in twice, once with each differentiation.

(c) The inside 1 − x² has the rate −2x:

$$H'(x) = 0.1 \cdot 2\,(1 - x^2) \cdot (-2x) = -0.4x + 0.4x^3$$

$$H''(x) = -0.4 + 1.2\,x^2$$

At the top, x = 0, it is −0.4 for each metre. At the foot, x = 1 or −1, it is 0.8 for each metre, seen from the side of the bump. H′ is 0 at all three places, so the bump joins the road without a kink. But on the flat road H″ is 0, so at the foot H″ jumps from 0 to 0.8, and the push on the wheel comes at once.

(d) The speeds are 2.5, 5 and 10 metres a second, with the squares 6.25, 25 and 100.

| speed | at the foot | at the top |
| --- | --- | --- |
| 9 km/h | 5 m/s² | −2.5 m/s² |
| 18 km/h | 20 m/s² | −10 m/s² |
| 36 km/h | 80 m/s² | −40 m/s² |

At 9 kilometres an hour the wheel is pushed up at the foot with half of gravity, and dips at the top with a quarter of it. At 18 it is pushed up with twice gravity, and at the top the road falls away as fast as a dropped stone: a cart without springs would press on it with almost nothing. At 36 the push at the foot is eight times gravity, and at the top the road falls away four times as fast as a dropped stone: a cart without springs would leave the ground. In a car the springs push the wheels down after the road and take the worst of the blow at the foot, and the people in the car get the rest.

(e) Because of the v². The slope of the bump is the same for everybody, and the upward speed of the wheel goes with v. But the acceleration, which is what throws a car about, goes with the square: half the speed is a quarter of the jolt. Between walking pace and 36 kilometres an hour lies a factor of about fifty.

(f) Now the inside is some function x(t). The first derivative is $$y' = H'(x) \cdot x'$$, a product of two factors that both depend on the time. The product rule leads, and the first factor is a chain:

$$\begin{aligned} y'' &= \bigl(H''(x) \cdot x'\bigr) \cdot x' + H'(x) \cdot x'' \\[4pt] &= H''(x) \cdot x'^{\,2} + H'(x) \cdot x'' \end{aligned}$$

The first term is the bend of the road times the speed squared. The second is the slope of the road times the acceleration along it: braking on an upward slope pulls the wheel down a little. With x = vt the second term is 0, and (b) is left.

{% include figure.html name="ch-bump" caption="Above, the profile of the bump, with the height drawn larger than life. Below, the bend H″ along it. It is positive at both feet, where the road turns upwards and pushes the wheel up, and negative over the top, where the road falls away. Times the square of the speed it is the acceleration of the wheel." %}

**Check.** At 5 metres a second the wheel is 0.05 metres before the top, on it, and 0.05 metres past it at the times −0.01, 0 and 0.01 seconds. Its heights are 0.0995006, 0.1 and 0.0995006 metres. The two steps are 0.0004994 up and 0.0004994 down. As speeds that is 0.04994 metres a second upwards and then 0.04994 downwards, a change of −0.09988 in one hundredth of a second, which is −9.99 metres a second squared. The table says −10. ✓

**Answer:** (a) $$y' = v \cdot H'(vt)$$, the slope times the speed. (b) $$y'' = v^2 \cdot H''(vt)$$. (c) $$H' = -0.4x + 0.4x^3$$ and $$H'' = -0.4 + 1.2x^2$$: −0.4 at the top and 0.8 at the foot. (d) At the foot 5, 20 and 80 metres a second squared, and at the top −2.5, −10 and −40. (e) The jolt goes with the square of the speed. (f) $$y'' = H''(x)\,x'^{\,2} + H'(x)\,x''$$, by the product rule with a chain inside.

</details>

## In a paper

A network that reads a sentence takes one word at a time. It keeps a state, which is meant to hold what matters of the words so far, and at every word it makes the new state from the old one by the same rule. After fifty words the state is the end of a chain of fifty links. To train such a network one must know how the end of the chain depends on what happened near its beginning, and that is a derivative through all fifty links.

Why such networks are hard to train on long sentences was worked out in the early 1990s, by Sepp Hochreiter in a thesis of 1991 and by Yoshua Bengio, Patrice Simard and Paolo Frasconi in a paper of 1994. In 2013 Razvan Pascanu, Tomas Mikolov and Bengio gave a short and clear account of the reason in "On the difficulty of training Recurrent Neural Networks", together with a remedy for half of the trouble that is in general use today. The heart of the paper is Step 6 of this lesson: a long chain is rarely moderate.

**The model.** The paper's equation (2) is the rule for one step:

$$x_t = W_{rec}\,\sigma(x_{t-1}) + W_{in}\,u_t + b$$

Here $$x_t$$ is the state after step t and $$u_t$$ is the input at that step. The capital letters are tables of weights, because a real network has many units and each has its own state. Tables of numbers are the subject of Stage 12. With a single unit every table is one number, and the paper studies that case too, without input, as its equation (8):

$$x_t = w\,\sigma(x_{t-1}) + b$$

σ is a squashing function, a curve that is steep in the middle and flat at both ends. One link takes the old state, squashes it, multiplies by the weight w and adds b. In the quotations below, indices and exponents that the paper typesets are written on the line, as x_t and w^t.

**The trouble, in the paper's words.** The derivatives of the error with respect to all the weights, taken together, are called the gradient. Its norm is its size, and for one number that is the absolute value.

> "the exploding gradients problem refers to the large increase in the norm of the gradient during training. Such events are caused by the explosion of the long term components, which can grow exponentially more then short term ones. The vanishing gradients problem refers to the opposite behaviour, when long term components go exponentially fast to norm 0, making it impossible for the model to learn correlation between temporally distant events."

A long term component is the part of the derivative that runs through many steps. The paper then says where the trouble sits. The state at step t depends on the state at an earlier step k through its equation (5):

$$\frac{\partial x_t}{\partial x_k} = \prod_{t \ge i > k} \frac{\partial x_i}{\partial x_{i-1}} = \prod_{t \ge i > k} W_{rec}^{T}\,\mathrm{diag}\bigl(\sigma'(x_{i-1})\bigr)$$

The sign Π is the product sign of Stage 5. The first equals sign is the chain rule for a chain of t − k links: one factor for each link. The second one writes the factor out for tables. The raised T and the word diag say how the tables are to be arranged. Lesson 12.5 explains them, and finds a slip in their order. With one unit there is nothing to arrange, and the factor is a number that this lesson can find. The link is $$x_i = w\,\sigma(x_{i-1}) + b$$, so its rate is

$$\frac{\partial x_i}{\partial x_{i-1}} = w\,\sigma'(x_{i-1})$$

the weight times the slope of the squashing function at the value that arrives. The paper says itself that the tables add nothing to the idea:

> "In the same way a product of t − k real numbers can shrink to zero or explode to infinity, so does this product of matrices (along some direction v)."

**Two conditions.** The paper then states when each of the two happens.

> "It is sufficient for the largest eigenvalue λ1 of the recurrent weight matrix to be smaller than 1 for long term components to vanish (as t → ∞) and necessary for it to be larger than 1 for gradients to explode."

That sentence is for a σ that changes nothing. For a real squashing function the paper puts a number γ on its greatest slope and replaces the 1 by 1 ÷ γ: "For tanh we have γ = 1 while for sigmoid we have γ = 1/4." For a single unit the largest eigenvalue of the table is the weight w itself, and the proof takes two lines.

- Every factor is $$w\,\sigma'$$, and its size is at most $$\lvert w \rvert \cdot \gamma$$. If that is below 1, a product of n factors is at most the n-th power of a number below 1, and it goes to 0. So $$\lvert w \rvert < 1 \div \gamma$$ is sufficient for vanishing.
- If $$\lvert w \rvert \cdot \gamma$$ is at most 1, no factor is larger than 1 and no product is. So an explosion needs $$\lvert w \rvert > 1 \div \gamma$$. The condition is necessary.

The two words are from Stage 2, and they do not say the same thing. "Necessary" does not promise that a weight above 1 ÷ γ will explode. The next two calculations show how much room that leaves.

**A unit to work by hand.** The paper's squashing functions are the subject of lessons 9.6 and 9.7. Step 4 of this lesson has differentiated a curve of the same kind:

$$s(x) = \frac{x}{\sqrt{1 + x^2}} \qquad\qquad s'(x) = \frac{1}{(1 + x^2)^{3/2}}$$

Its greatest slope is 1, at x = 0, so γ = 1 as for tanh. Take the weight w = 2 and b = 0. The weight is above 1, and the necessary condition for an explosion is met. Start at $$x_0 = 0.5$$. The first link has the rate $$2 \div 1.25^{3/2} = 2 \div 1.3975 = 1.4311$$, and it delivers $$2 \cdot 0.5 \div \sqrt{1.25} = 1 \div 1.11803 = 0.8944$$. So it goes on:

| step | arrives | rate there | leaves | product |
| --- | --- | --- | --- | --- |
| 1 | 0.5000 | 1.4311 | 0.8944 | 1.431 |
| 2 | 0.8944 | 0.8282 | 1.3333 | 1.185 |
| 3 | 1.3333 | 0.4320 | 1.6000 | 0.512 |
| 4 | 1.6000 | 0.2978 | 1.6960 | 0.152 |
| 5 | 1.6960 | 0.2621 | 1.7228 | 0.040 |

After ten steps the product is 0.00004, and after fifty it is $$3 \cdot 10^{-29}$$. The weight is 2, and the derivative vanishes all the same.

The table shows why. The state runs to a fixed point. The equation x = 2 s(x) holds at x = 0, and it holds where $$\sqrt{1 + x^2} = 2$$, which is at $$x = \sqrt{3} = 1.7321$$ and at −√3. At √3 the squashing function is nearly flat, and the rate of the link is $$2 \div 4^{3/2} = 0.25$$. Once the state has arrived, every further link multiplies the product by a quarter. The paper says the same about its own model: when these factors go to zero, "it means that x_t does not depend on x_k", and the model is "close to convergence towards some attractor (which it would reach from anywhere in the neighbourhood of x_k)". An attractor is what lesson 5.6 called a stable fixed point. A state that has settled no longer shows where it started. For a network that is meant to remember the beginning of a sentence, a vanishing derivative and a lost memory are one and the same fact.

**The same unit, another start.** Now start the same chain at $$x_0 = 0.001$$.

| steps | state | product of the rates |
| --- | --- | --- |
| 2 | 0.004 | 4.00 |
| 4 | 0.016 | 16.0 |
| 6 | 0.064 | 63.9 |
| 8 | 0.253 | 248 |
| 10 | 0.881 | 653 |
| 12 | 1.595 | 242 |
| 14 | 1.722 | 19.0 |
| 16 | 1.731 | 1.21 |
| 20 | 1.732 | 0.0047 |

Near 0 the squashing function has the slope 1 and each link has the rate 2. The state doubles, the product doubles, and after ten steps a change of the start is enlarged 653 times. Then the state reaches the flat part and settles at √3, and the product falls by a factor of 4 with every step.

The start −0.001 does the same with the opposite sign and settles at −√3. Two starts that are 0.002 apart end 3.46 apart. Exactly at 0 the state stays at 0, every rate is 2, and the product after n steps is $$2^n$$: about 1,000 after ten steps and about $$10^{15}$$ after fifty. So this one chain does both things that the paper names. Almost everywhere its derivative has vanished, and at one place it has exploded. Seen as a function of its start, the long chain is two plateaus with a wall between them.

{% include figure.html name="ch-unit" caption="The unit with the weight 2. On the left the product of the rates against the number of steps, for two starts, on a scale where each mark is ten times the one below: from 0.5 it sinks at once, from 0.001 it doubles ten times and then sinks as well. On the right the state after 3, 6 and 12 steps against the start. The longer the chain, the flatter the two plateaus and the steeper the wall between them." %}

The paper describes the same picture in general. It divides the states into "basins of attraction, one for each attractor", which here are the positive starts and the negative ones, and it says: "Crossing boundaries between basins of attraction is a local event, and it is sufficient for the gradients to explode." Its figure of the error of a single unit shows what it calls "high curvature walls".

**The linear case, as the paper does it.** To see how violent a wall is, the paper makes its unit as simple as possible: no squashing and b = 0. Then every link multiplies by w.

> "x_t = x0 w^t from which it follows that ∂x_t/∂w = t x0 w^(t−1) and ∂²x_t/∂w² = t(t − 1)x0 w^(t−2), implying that when the first derivative explodes, so does the second derivative."

The first derivative is the power rule of lesson 9.3, with w as the variable. It has a factor t that the product of equation (5) did not have, because the question has changed. The weight is used in every one of the t links, so a change of the weight reaches the end on t roads, and each road contributes $$x_0\,w^{t-1}$$. That is the product rule for t equal factors from lesson 9.4. The second derivative is the derivative of the derivative, the subject of lesson 9.10. It measures how fast the slope itself changes.

Put in the paper's own numbers, $$x_0 = 0.5$$ and t = 50. The columns are the state after 50 steps and its first and second derivative with respect to w.

| w | state | first | second |
| --- | --- | --- | --- |
| 0.9 | 0.0026 | 0.143 | 7.8 |
| 1.1 | 58.7 | 2,668 | 118,800 |

For w = 1.1 the first derivative is $$50 \cdot 0.5 \cdot 1.1^{49} = 25 \cdot 106.72 = 2{,}668$$. Read as a factor, it says that 0.01 more weight moves the end by 26.7. Test it: with w = 1.11 the state after 50 steps is 92.28, and with 1.1 it is 58.70. The true change is 33.6. The tangent line is a quarter off for a step of one hundredth. Only for a step of 0.001 does it come close, 2.67 against the true 2.73. That is what the huge second derivative means: the slope is valid only for a hair's breadth around the place where it was taken.

**The remedy.** A search such as the one in lesson 9.3 corrects a weight by a small multiple of the derivative. With a derivative of 2,668 and the multiple 0.01 the correction is 26.7. The weight lands at a place that has nothing to do with the one where the slope was measured, and the search has thrown away what it had learned. The paper's Algorithm 1 is three lines against this. With θ for all the weights together, ĝ for the gradient and ‖ĝ‖ for its norm, it reads:

$$\begin{aligned} \hat g &\leftarrow \frac{\partial E}{\partial \theta} \\[4pt] \text{if } \lVert \hat g \rVert \ge \text{threshold:} \quad \hat g &\leftarrow \frac{\text{threshold}}{\lVert \hat g \rVert}\,\hat g \end{aligned}$$

For one number: if the derivative is larger in size than the threshold, replace it by the threshold and keep its sign. With many weights all the derivatives are divided by the same number, so the direction of the correction stays and only its length is cut. The calculation above says why this is reasonable. At a wall the size of the derivative is true only for a hair's breadth. Its sign is still worth having.

The method is called gradient clipping, and nearly every program that trains a large network today has a line for it. It does nothing for the other half of the trouble. A derivative that has vanished cannot be scaled up again, because the product has lost the information. For that half the paper points to an older idea, units "which are linear and have a recurrent connection to itself which is fixed to 1": a link whose rate is exactly 1, so that a product of many of them stays what it was.

**What a reader of papers takes from this.** Three things.

First, for a single unit the equation with the product sign is this lesson's rule and nothing more. With many units the tables also add up the many roads of Step 7, but the idea, one factor for each link, is the same. When a paper states a result for tables of numbers, work it for one number first. The authors did.

Second, read "necessary" and "sufficient" as the two different claims that they are, and try a case between them. The unit with the weight 2 meets the necessary condition for an explosion, and in the long run its derivative vanishes from every start but one. Only at exactly 0 does it explode, and close to 0 it grows for a while first. A reader who took the condition for a prediction would have been wrong almost everywhere.

Third, the factor in every link is the weight times the slope of the unit's function at the input that the unit has just received. That is the debt of lesson 9.2, which said that a unit is corrected in proportion to that slope and left the reason open. The reason is the chain rule: the slope is one factor of the product, and where it is 0 the product is 0. Problem 7 met the same fact in a single unit.

## In code

Optional. Nothing later depends on it.

The whole lesson fits into one small function. `chain` runs a value through a list of links, and at every link it notes the rate at the value that arrives. The derivative of the chain is the product of the notes.

```python
"""A chain of links: the value runs forwards, the rates are multiplied."""


def chain(links, x):
    """Run x through the links. Return the values and the rates on the way."""
    values, rates = [x], []
    for f, df in links:
        rates.append(df(values[-1]))  # the rate at the value that arrives
        values.append(f(values[-1]))
    return values, rates


def product(numbers):
    result = 1.0
    for number in numbers:
        result *= number
    return result


def logistic(v):
    return 4 * v * (1 - v)


def d_logistic(v):
    return 4 - 8 * v


def copy(x):
    """The curve of the copier in Example 3."""
    return x * x * (3 - 2 * x)


def d_copy(x):
    return 6 * x * (1 - x)


if __name__ == "__main__":
    rounds = [(logistic, d_logistic)] * 3
    values, rates = chain(rounds, 0.2)
    print("three rounds of 4v(1 - v), starting at 0.2")
    for n in range(3):
        print(f"  arrives {values[n]:.8f}   rate there {rates[n]:8.4f}")
    print(f"  leaves  {values[3]:.8f}   product    {product(rates):.7f}")
    h = 1e-6
    up, _ = chain(rounds, 0.2 + h)
    down, _ = chain(rounds, 0.2 - h)
    quotient = (up[3] - down[3]) / (2 * h)
    print(f"  symmetric quotient, h = 1e-6:      {quotient:.7f}")
    print()
    print("        patch 0.30         patch 0.45         patch 0.50")
    print("copies  chain    power     chain    power     chain    power")
    for n in range(1, 7):
        row = f"{n:4d} "
        for start in (0.30, 0.45, 0.50):
            _, rates = chain([(copy, d_copy)] * n, start)
            row += f"{product(rates):8.4f} {d_copy(start) ** n:8.4f}  "
        print(row.rstrip())
```

```text
three rounds of 4v(1 - v), starting at 0.2
  arrives 0.20000000   rate there   2.4000
  arrives 0.64000000   rate there  -1.1200
  arrives 0.92160000   rate there  -3.3728
  leaves  0.28901376   product    9.0660864
  symmetric quotient, h = 1e-6:      9.0660864

        patch 0.30         patch 0.45         patch 0.50
copies  chain    power     chain    power     chain    power
   1   1.2600   1.2600    1.4850   1.4850    1.5000   1.5000
   2   1.2802   1.5876    2.1777   2.2052    2.2500   2.2500
   3   0.8101   2.0004    3.1047   3.2748    3.3750   3.3750
   4   0.1850   2.5205    4.1550   4.8630    5.0625   5.0625
   5   0.0051   3.1758    4.8273   7.2216    7.5938   7.5938
   6   0.0000   4.0015    4.0990  10.7240   11.3906  11.3906
```

The first block is the chain of Step 4: three rounds of v → 4v(1 − v), with the rates 2.4, −1.12 and −3.3728. Their product agrees with a symmetric difference quotient to every digit shown.

The second block is the copier of Example 3. For three patches of grey it prints the true factor by which a small difference of tone is passed on, and beside it the wrong turn of that example: the rate of the first copy, raised to the number of copies. For the patch 0.30 the two part at the second copy. After three copies the chain passes on 0.81 of a difference where the power promises 2.00, and after six copies it passes on nothing that four decimals can show. For the patch 0.45 the two stay together a little longer and then part as well. Only for 0.50 are they equal in every row. Mid-grey is a fixed point of the curve, so every copy works at the same place, and "the rate to the n-th power" is right. Of all the greys it is the only one. Pure black and pure white are the other two fixed points, with the rate 0.

**Your turn.** The rule v → 4v(1 − v) is the standard example of a rule whose results cannot be forecast for long. Measure how long. Take the two starts 0.2 and 0.2 + 10⁻¹⁰. For 5, 10, 15 and so on up to 45 rounds print the size of the product of the rates, the gap between the two results that the product predicts, and the true gap. How long does the prediction hold, and what does a forecast of ten more rounds cost?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def gap_table(start, shift, last):
    one_round = [(logistic, d_logistic)]
    print("rounds   product of rates   predicted gap    true gap")
    for n in range(5, last + 1, 5):
        values, rates = chain(one_round * n, start)
        other, _ = chain(one_round * n, start + shift)
        size = abs(product(rates))
        gap = abs(other[-1] - values[-1])
        print(f"{n:5d}   {size:16.3e}   {size * shift:13.3e}   {gap:9.3e}")


gap_table(0.2, 1e-10, 45)
```

```text
rounds   product of rates   predicted gap    true gap
    5          3.941e+01       3.941e-09   3.941e-09
   10          9.086e+02       9.086e-08   9.086e-08
   15          5.129e+03       5.129e-07   5.130e-07
   20          1.007e+06       1.007e-04   1.007e-04
   25          9.723e+06       9.723e-04   9.552e-04
   30          1.253e+09       1.253e-01   1.173e-01
   35          3.097e+10       3.097e+00   3.118e-01
   40          8.168e+11       8.168e+01   7.039e-01
   45          4.391e+13       4.391e+03   1.811e-01
```

For 20 rounds the predicted gap and the true one agree to four digits. At 25 rounds they differ by 2 per cent, and at 30 the gap is a tenth of the whole stretch. After that the product promises gaps of 3, of 80 and of 4,000 between two numbers that both lie between 0 and 1. The product of the rates is the derivative, and it is exact as that. As a forecast of a gap it is a tangent line, and it ends when the gap is no longer small. This is the "large steps" of Step 7.

The size of the product grows by a factor of about 2 in each round on the average: after 45 rounds it is $$4.4 \cdot 10^{13}$$, and $$2^{45}$$ is $$3.5 \cdot 10^{13}$$. So each round doubles a small gap, and a gap of 10⁻¹⁰ needs about 33 doublings to become as large as the numbers themselves. That is where the table breaks down.

For a forecast this is a hard price list. Ten more rounds need a start that is known $$2^{10}$$ times better, about a thousand times. Each further digit of accuracy at the start buys little more than three rounds.

</details>
