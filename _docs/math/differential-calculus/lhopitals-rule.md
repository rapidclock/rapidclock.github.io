---
title: "L'Hôpital's Rule"
description: "A formula works for every value except one, and there it reads zero over zero. What belongs in the gap? The answer is a race: compare how fast the top and the bottom leave zero. You learn the rule and the reason for it, how to turn every other undecided form into a quotient, when the rule must not be used or says nothing, how to repair a formula that fails for one setting, and why a computer gets the wrong number close to the gap long before it stops."
level: Intermediate
time: 4 h
math: true
prereqs:
  - /math/limits-and-continuity/computing-limits/
  - /math/limits-and-continuity/orders-of-growth/
  - /math/differential-calculus/exponentials-and-logarithms/
  - /math/differential-calculus/the-mean-value-theorem/
next:
  - /math/differential-calculus/newtons-method/
---

## The problem

In 1952 Alan Hodgkin and Andrew Huxley described with formulas how a signal runs along a nerve. The wall of a nerve cell has gates in it, and a gate opens at a rate that depends on the voltage across the wall. For one kind of gate the rate, per thousandth of a second, is

$$r(v) = \frac{0.01\,(10 - v)}{e^{(10 - v)/10} - 1}$$

Here v is the number of millivolts by which the voltage has been raised above its value at rest. The formula is still in use, and every student of nerve cells programs it at some time.

One of them fills a table for a first test, with v in millivolts.

| v | 0 | 5 | 10 | 15 | 20 |
| --- | --- | --- | --- | --- | --- |
| rate | 0.0582 | 0.0771 | error | 0.1271 | 0.1582 |

At v = 10 the program stops: division by zero. The top is 0 as well. Nothing special happens to a nerve at 10 millivolts. It is the formula that stumbles.

Three friends offer a repair.

- **Ana:** "The top is 0. So the rate is 0 there. The gate stays shut."
- **Ben:** "Take the mean of the two neighbours. (0.0771 + 0.1271) ⁄ 2 = 0.1021."
- **Chen:** "Do not type 10. Type 9.999999999999998. That is so close that no one will ever see a difference." The program answers 0.08.

Three repairs and three numbers. Ana's number would make a cell that behaves normally at 9 millivolts and at 11 and is dead in between. Ben's number looks reasonable, but nobody can say how good it is. And Chen, who went closer than anybody, is 20 per cent wrong, as you will see.

{% include figure.html name="lh-nerve" caption="Left: the rate against the voltage, with a gap at 10 millivolts. The curve passes through the gap without noticing it. Right: what a computer gives for the same formula at distances from the gap that shrink by a factor of ten at each mark. The last values are wrong." %}

The curve in the picture leaves no doubt that some number belongs in the gap. Stage 8 taught you to find it with a table, or with a trick that suits the formula: cancel a factor, multiply by the partner, lead it back to a known limit. Every formula wanted its own trick.

You now have derivatives, and with them one question replaces all the tricks. **Both parts are 0 at the place. How fast does each of them leave it?**

## Building the idea

### Step 1: Two zeros, and how fast each is left

Take a quotient in which top and bottom are both 0 at the same place, for example

$$\frac{\sin 2x}{e^x - 1} \quad\text{at } x = 0$$

Draw the two curves separately. Both go through the origin. Now look at the origin through a magnifying glass, ten times, a hundred times. The microscope of lesson 9.1 told you what you will see: each curve becomes its own tangent line. The top has the slope 2 there and the bottom has the slope 1.

{% include figure.html name="lh-lens" caption="The top and the bottom of the quotient, seen with the naked eye, ten times enlarged and a hundred times enlarged. Under the glass both are straight lines through the origin, and one is twice as steep as the other. So one is twice as high as the other." %}

Two straight lines through the same point, one twice as steep as the other: at every distance from the point, one height is twice the other. So the quotient of the heights goes to 2.

Think of two runners who stand on the same line at the same moment. A moment later neither has gone far. But the one who set off twice as fast is twice as far away.

> **Two zeros, the simple case.** Let f(a) = 0 and g(a) = 0, let both have a derivative at a, and let g′(a) not be 0. Then
>
> $$\lim_{x \to a} \frac{f(x)}{g(x)} = \frac{f'(a)}{g'(a)}$$

The proof is one line. Since f(a) and g(a) are 0, nothing changes if you subtract them. Then divide the top and the bottom by x − a:

$$\frac{f(x)}{g(x)} = \frac{\dfrac{f(x) - f(a)}{x - a}}{\dfrac{g(x) - g(a)}{x - a}} \longrightarrow \frac{f'(a)}{g'(a)}$$

Top and bottom have become two difference quotients, and each goes to its derivative.

**The nerve.** The top is 0.01(10 − v), with the derivative −0.01. The bottom is $$e^{(10 - v)/10} - 1$$, with the derivative $$-\tfrac{1}{10}e^{(10 - v)/10}$$, which is −0.1 at v = 10. So the number that belongs in the gap is

$$\frac{-0.01}{-0.1} = 0.1$$

Exactly 0.1. Ana was wrong, Chen was wrong, and Ben was off by two per cent. (Step 7 says why Ben came near and why Chen did not.)

Here are four more quotients. In Stage 8 each of them would have needed its own idea.

| quotient | at | the two rates | limit |
| --- | --- | --- | --- |
| $$\dfrac{e^{2x} - 1}{\ln(1 + x)}$$ | 0 | 2 and 1 | 2 |
| $$\dfrac{\sqrt{9 + x} - 3}{x}$$ | 0 | $$\tfrac16$$ and 1 | $$\tfrac16$$ |
| $$\dfrac{x^3 - 8}{x^2 + x - 6}$$ | 2 | 12 and 5 | $$\tfrac{12}{5}$$ |
| $$\dfrac{\cos x}{x - \pi/2}$$ | $$\tfrac\pi2$$ | −1 and 1 | −1 |

Two remarks before you use this everywhere.

*Top and bottom are differentiated separately.* This is not the quotient rule. The quotient rule asks how fast a quotient changes. Here you ask how large it is, and you do it by comparing two rates.

*The sine must not be used to prove itself.* For $$\tfrac{\sin x}{x}$$ at 0 the rates are cos 0 = 1 and 1, and the limit is 1. That is right, and it is a good way to remember it. It is no proof. Lesson 9.7 found the derivative of the sine with the help of exactly this limit.

### Step 2: When both rates are 0 as well

Try $$\tfrac{1 - \cos x}{x^2}$$ at 0. Top and bottom are 0. The rates are sin x and 2x, and at 0 both of them are 0 too. Under the magnifying glass both curves are flat. The glass shows two lines on top of each other, and the race looks undecided.

But a rate is a function too, and you can ask for its rate. The rates start at 0 themselves, and the one that grows faster will win. So go one floor down:

$$\frac{1 - \cos x}{x^2} \quad\leftarrow\quad \frac{\sin x}{2x} \quad\leftarrow\quad \frac{\cos x}{2}$$

The last quotient has the limit $$\tfrac12$$. So the middle one has the limit $$\tfrac12$$, and so has the first. Read the chain from right to left: each limit is known because the one after it is known.

This uses more than the simple case, because the middle quotient is not taken at 0. It is taken near 0. The full rule says that this is allowed.

> **L'Hôpital's rule.** Let f and g have derivatives near a, though perhaps not at a itself, and let g′ not be 0 there. Suppose that, as x goes to a,
>
> - either f and g both go to 0,
> - or the size of g goes to ∞.
>
> If the quotient of the rates $$\tfrac{f'(x)}{g'(x)}$$ has a limit L, then $$\tfrac{f(x)}{g(x)}$$ has the same limit L.
>
> The place a may be ∞ or −∞. The approach may be from one side only. L may be ∞ or −∞.

The rule stands in the first textbook of the differential calculus, which the Marquis de L'Hôpital published in 1696. It was found by Johann Bernoulli, whom the Marquis paid for lessons and for his discoveries.

**Look at the form before every round.** This is the one habit that the rule demands. Take

$$\frac{e^x - 1}{x^2 + x} \quad\text{at } 0$$

The form is $$\tfrac00$$. The rates are $$e^x$$ and 2x + 1, and at 0 they are 1 and 1. The limit is 1, and you have finished. Somebody who is in the swing of it goes on, differentiates once more, gets $$\tfrac{e^x}{2}$$ and announces $$\tfrac12$$. But $$\tfrac{e^x}{2x + 1}$$ is not of the form $$\tfrac00$$. It has a value, and the rule does not apply to it.

**Counting the rounds.** x − sin x and x³ need three:

$$\begin{aligned} \frac{x - \sin x}{x^3} \;&\leftarrow\; \frac{1 - \cos x}{3x^2} \\[4pt] &\leftarrow\; \frac{\sin x}{6x} \;\leftarrow\; \frac{\cos x}{6} \end{aligned}$$

The limit is $$\tfrac16$$. In the language of lesson 8.6, $$x - \sin x \sim \tfrac{x^3}{6}$$. The number of rounds has a meaning. It says how flat a function is at its zero:

- one round if the first derivative is not 0 there: it leaves zero like a multiple of x,
- two rounds if the second is the first that is not 0: like a multiple of x²,
- three rounds: like a multiple of x³, and so on.

{% include figure.html name="lh-rounds" caption="Left: three functions that are 0 at 0 and leave it at different paces. Right: the same three on two logarithmic scales. The slope of each line is the number of rounds that it needs." %}

If the top needs more rounds than the bottom, it is the flatter one, and the quotient goes to 0. If the bottom needs more, the quotient passes every bound. Only if both need the same number does a number other than 0 come out. (Not every function has such a number. $$\sqrt x$$ leaves zero straight up, with no derivative there. And $$e^{-1/x}$$ leaves it to the right more slowly than every power of x, so no number of rounds is enough. Step 5 meets it again.)

{% include viz.html type="function-plot" family="lens" caption="Choose a pair and turn the magnification up. A pair with two different slopes shows its limit at once. For a pair with two flat curves nothing is left to see at first. Then turn up the second control, which stretches the height more than the width, until the curves come into view and stay there. The setting at which this happens is the number of rounds. (The numbers on the axes stay as they are. At a magnification of 100, the mark 2 stands for 0.02.)" %}

### Step 3: Races without an end

The rule has a second case: the bottom grows beyond every bound. Here the picture is not a start but a very long race.

A lorry has a lead of 2 kilometres and drives 90 kilometres an hour. A bus drives 60. How many times as far as the bus is the lorry?

| after | lorry | bus | quotient |
| --- | --- | --- | --- |
| 1 minute | 3.5 km | 1 km | 3.5 |
| 1 hour | 92 km | 60 km | 1.533 |
| 10 hours | 902 km | 600 km | 1.503 |

At first the lead dominates. In the long run it is forgotten, and the quotient of the distances goes to the quotient of the speeds, $$\tfrac{90}{60} = 1.5$$. If the speeds change, but their quotient settles, the same thing happens. Everything that was gained or lost early is a fixed number of kilometres, and in the end it is divided by a distance without bound.

{% include figure.html name="lh-lead" caption="Left: two distances against time, one of them with a lead. Right: their quotient. It begins far away from the quotient of the speeds and goes to it." %}

With this the ladder of lesson 8.6 can be climbed in a few lines.

*The logarithm against a root.* As x → ∞,

$$\frac{\ln x}{\sqrt x} \;\leftarrow\; \frac{1/x}{1/(2\sqrt x)} = \frac{2}{\sqrt x} \longrightarrow 0$$

*A power against an exponential.* As x → ∞,

$$\begin{aligned} \frac{x^3}{e^{x/10}} \;&\leftarrow\; \frac{30x^2}{e^{x/10}} \;\leftarrow\; \frac{600x}{e^{x/10}} \\[4pt] &\leftarrow\; \frac{6{,}000}{e^{x/10}} \longrightarrow 0 \end{aligned}$$

Each round takes one power of x away and leaves the exponential as it is. So no power can hold out against it, however high it is.

The limit does not say when. At x = 100 the quotient that we started with, $$\tfrac{x^3}{e^{x/10}}$$, still has the value $$\tfrac{1{,}000{,}000}{22{,}026} = 45.4$$. A statement about the long run is no statement about your range of x.

### Step 4: Every other form is a quotient in disguise

Lesson 8.4 warned you of ∞ − ∞ and 0 · ∞, and lesson 8.5 of $$1^\infty$$. The rule works on quotients only. So make one.

{% include figure.html name="lh-forms" caption="Seven undecided forms and the way from each of them to a quotient. For the three powers do not forget the way back at the end." %}

**A product, 0 · ∞.** Put one of the factors below the line, turned over. For x ln x as x goes to 0 from the right:

$$\begin{aligned} x \ln x = \frac{\ln x}{1/x} \;&\leftarrow\; \frac{1/x}{-1/x^2} \\[4pt] &= -x \longrightarrow 0 \end{aligned}$$

There are two ways to do it, and one of them can be useless. With the logarithm below the line, the rates of $$\tfrac{x}{1/\ln x}$$ lead to $$-x(\ln x)^2$$, which is worse than what you had. Leave on top the factor that a derivative makes simpler. A logarithm belongs on top.

**A difference, ∞ − ∞.** Bring it to one fraction. As x goes to 1:

$$\begin{aligned} \frac{1}{\ln x} - \frac{1}{x - 1} &= \frac{x - 1 - \ln x}{(x - 1)\ln x} \\[4pt] &\leftarrow\; \frac{1 - 1/x}{\ln x + 1 - 1/x} \end{aligned}$$

That is $$\tfrac00$$ again. Multiply the top and the bottom by x and go on:

$$\frac{x - 1}{x \ln x + x - 1} \;\leftarrow\; \frac{1}{\ln x + 2} \longrightarrow \frac12$$

If there is no common denominator to bring it to, take out the larger term: $$x - \ln x = x\left(1 - \tfrac{\ln x}{x}\right)$$, and the bracket goes to 1. So the difference goes to ∞.

**A power.** If the exponent and the base both move, take the logarithm. It turns the power into a product. For $$(1 + \sin 2x)^{1/x}$$ as x goes to 0, the form is $$1^\infty$$, and the logarithm is

$$\frac{\ln(1 + \sin 2x)}{x} \;\leftarrow\; \frac{2\cos 2x}{1 + \sin 2x} \longrightarrow 2$$

So the power itself goes to e² = 7.39. The last step is forgotten more often than any other: you found the limit of the *logarithm*.

In the same way $$x^x$$ goes to $$e^0 = 1$$ as x goes to 0 from the right, by the product above. And $$x^{1/x}$$ goes to 1 as x → ∞, because $$\tfrac{\ln x}{x}$$ goes to 0.

{% include figure.html name="lh-powers" caption="Three curves whose formulas say nothing at the edge. Left: x ln x and x to the power x near 0. Right: x to the power 1/x far out. It rises to 1.44 at e first." %}

**Seven forms and no more.** $$\tfrac00$$, $$\tfrac\infty\infty$$, 0 · ∞, ∞ − ∞, $$1^\infty$$, $$0^0$$ and $$\infty^0$$ are undecided. Other combinations look alike and are decided. A base near 0 with an exponent that goes to ∞ gives 0, because both of them pull downwards. A top near 0 over a bottom that goes to ∞ gives 0. A top near 5 over a bottom near 0 passes every bound. None of these three needs the rule, and on the last one it gives wrong results.

"Undecided" means that every result is possible. Take $$x^{c/\ln x}$$ as x goes to 0 from the right, for a fixed number c. The exponent goes to 0, so the form is $$0^0$$. But the logarithm of the expression is c, for every x. So the expression is the constant $$e^c$$. By choosing c you can make $$0^0$$ any positive number you like.

### Step 5: When the rule says nothing, or runs in circles

**No limit of the rates means no message.** A roof with solar cells feeds a battery. Its power rises and falls with the day. After t days the meter shows, in kilowatt hours,

$$E(t) = 12t + \tfrac{6}{\pi}\bigl(1 - \cos 2\pi t\bigr)$$

What does the roof bring per day in the long run? That is the limit of $$\tfrac{E(t)}{t}$$, of the form $$\tfrac\infty\infty$$. The rates are 1 and

$$E'(t) = 12 + 12\sin 2\pi t$$

This is the power. It swings between 0 and 24 every day, for ever, and has no limit. "So there is no average in the long run," says somebody with the rule in hand.

The rule did not say that. It says: *if* the quotient of the rates has a limit, *then* the quotient has the same one. It is silent about the other case. Divide by t yourself:

$$\frac{E(t)}{t} = 12 + \frac{6}{\pi} \cdot \frac{1 - \cos 2\pi t}{t} \longrightarrow 12$$

because the last top is never more than 2. The average settles, although the rate never does.

{% include figure.html name="lh-meter" caption="The power of the roof goes up and down every day and has no limit. The average since the start settles on 12." %}

**Circles.** As x → ∞,

$$\frac{x}{\sqrt{x^2 + 1}} \;\leftarrow\; \frac{\sqrt{x^2 + 1}}{x} \;\leftarrow\; \frac{x}{\sqrt{x^2 + 1}}$$

Two rounds, and you are back at the start. The rule is not wrong. It says that L, if it exists, satisfies $$L = \tfrac1L$$. But it finds nothing. Divide the top and the bottom by x, and the limit 1 is there without any calculus.

**Worse with every round.** For $$\tfrac{e^{-1/x}}{x}$$ as x goes to 0 from the right, the rates give $$\tfrac{e^{-1/x}}{x^2}$$, and the next round makes the power higher still. Rename: with $$t = \tfrac1x$$ the quotient is $$\tfrac{t}{e^t}$$ as t → ∞, and one round finishes it. The limit is 0.

So watch what a round does. If the new quotient is not simpler than the old one, stop, and do some algebra.

**Often there is a shorter way.** If you know how each factor leaves zero, put that in. In a product or a quotient, a factor may be replaced by its first term, as in Step 5 of lesson 8.6. For

$$\frac{(e^{3x} - 1)\sin^2 x}{x^2 \ln(1 + 2x)}$$

the factors behave like 3x, x², x² and 2x. The limit is $$\tfrac32$$, and nobody had to differentiate that product. In a *sum* this is not allowed. In x − sin x the first terms cancel, and what decides is the term after them.

### Step 6: A formula that fails for one setting

In the nerve the variable was the voltage. More often the letter that makes the trouble is a setting, which everybody treats as a constant.

The sum of n terms $$1 + s + s^2 + \dots + s^{n-1}$$ is $$\tfrac{1 - s^n}{1 - s}$$, except for s = 1. Keep n fixed, and let s be the variable. The rates with respect to s are $$-n s^{n-1}$$ and −1. At s = 1 their quotient is n. Of course: a sum of n ones.

You have met such holes before. The dealer's loan of lesson 8.2 had one at the interest rate 0. The tablet of Problem 9 in lesson 8.3 had one where the gut and the body work at the same speed. The robust loss that lesson 8.2 read about had two, and Problem 12 settles them.

> **A habit for reading formulas.** Whenever a formula divides by a difference of two settings, or by a setting itself, ask what happens when they are equal, or when it is 0. Usually the thing described has no trouble there, and only the formula has. Treat that setting as the variable, hold everything else fixed, and compare the two rates.

The special case often has a formula of a different kind. A quotient of exponentials turns into t times an exponential. A quotient of powers turns into a logarithm. Handbooks print the two formulas side by side, as if they had nothing to do with each other. Example 1 meets such a pair.

### Step 7: Close to the hole

You know now what to put into the program at v = 10. That does not end the trouble, as Chen found out. What goes wrong *near* the hole?

Write $$u = \tfrac{10 - v}{10}$$. Then the rate is $$0.1 \cdot q(u)$$ with

$$q(u) = \frac{u}{e^u - 1}$$

**Why Chen was wrong.** For v = 9.999999999999998 the number u is about 0.00000000000000018. So $$e^u$$ is about 1.00000000000000018. A computer keeps some sixteen digits. The numbers that it knows just above 1 come in steps of 0.00000000000000022, so it stores one step. Subtract 1, and the bottom is 0.00000000000000022 where it should be 0.00000000000000018. The top is right, the bottom is 25 per cent too large, and the quotient is 0.8.

In general the bottom carries a rounding error of about $$10^{-16}$$, and it is itself about as large as u. So the relative error of the quotient is about

$$\frac{10^{-16}}{\lvert u \rvert}$$

and it grows as you come closer. **The hole has a bad neighbourhood**, and Chen had walked right into the middle of it.

**What to use there.** Near the hole use a straight line: the limit, and the slope of q at the hole. The rule finds the slope too, because it is a limit like any other:

$$\frac{q(u) - 1}{u} = \frac{u + 1 - e^u}{u(e^u - 1)} \;\leftarrow\; \frac{1 - e^u}{e^u - 1 + u e^u}$$

That is $$\tfrac00$$ once more, and the next round gives

$$\frac{-e^u}{2e^u + u e^u} \longrightarrow -\frac12$$

So near the hole $$q(u) \approx 1 - \tfrac u2$$. The next term, found in the same way with more patience, is $$\tfrac{u^2}{12}$$. So the straight line is wrong by about $$\tfrac{u^2}{12}$$, and it becomes *better* as you come closer.

**Where to change over.** Far from the hole the formula is good and the line is bad. Close to it the line is good and the formula is bad. They are equally good where

$$\frac{10^{-16}}{u} = \frac{u^2}{12}$$

so $$u^3 = 1.2 \cdot 10^{-15}$$ and u is about 0.00001. Use the line for all $$\lvert u \rvert$$ below that, and nowhere is the result wrong by more than about one part in $$10^{11}$$.

{% include figure.html name="lh-zone" caption="The relative error of the formula and of the straight line, against the distance u from the hole. Both scales are logarithmic. The formula gets worse to the left, the line gets worse to the right, and the best place to change over is where they cross." %}

**And Ben?** His neighbours lie at u = 0.5 and u = −0.5. In the mean of $$1 - \tfrac u2 + \tfrac{u^2}{12}$$ over both, the middle term cancels. What is left is

$$0.1 \cdot \left(1 + \tfrac{0.25}{12}\right) = 0.1021$$

which is the number he found. His repair is wrong by $$\tfrac{u^2}{12}$$, two per cent. With the neighbours 9 and 11 it would have been wrong by less than a tenth of a per cent. It was the best of the three ideas, and now you can say how good it was.

## Where the formula comes from

**Where the easy argument stops.** For the general rule, f and g need not have a derivative at a itself. So work near a. If f(a) and g(a) are 0, the mean value theorem of lesson 9.14 gives

$$\frac{f(x)}{g(x)} = \frac{f(x) - f(a)}{g(x) - g(a)} = \frac{f'(c_1)}{g'(c_2)}$$

with two places between a and x. If c₁ and c₂ were the same place, we would have finished: that place is squeezed towards a, and f′ ⁄ g′ goes to L. But each function has its own place. For x³ and x² from 0 to x, the first is at $$\tfrac{x}{\sqrt 3}$$ and the second at $$\tfrac x2$$. A sharper theorem is needed, with one common place. Lesson 9.14 promised it, and here it is.

**One place for two functions.** Take t for the variable, and let a point move in the plane. At the time t it is at (g(t), f(t)). It moves sideways at the rate g′(t) and upwards at the rate f′(t), so its path has the slope $$\tfrac{f'(t)}{g'(t)}$$.

Now use the ruler of lesson 9.14 on the path. Join the start and the end by a straight line. Its slope is the change of f divided by the change of g. Push the ruler away from the line without turning it, until it is about to leave the path. There the path runs parallel to the line. That happens at **one** time c, for both functions together.

{% include figure.html name="lh-path" caption="Both functions in one picture: the value of g to the right, the value of f upwards, one point for each time. Where the ruler touches the path for the last time, the path has the slope of the straight line from start to end. One time c serves both functions." %}

> **Cauchy's mean value theorem.** Let f and g be continuous from a to b, with derivatives inside, and let g′ not be 0 inside. Then there is a place c strictly between a and b with
>
> $$\frac{f(b) - f(a)}{g(b) - g(a)} = \frac{f'(c)}{g'(c)}$$

*Proof.* Look at

$$\begin{aligned} h(t) = {} &\bigl(f(b) - f(a)\bigr)\,g(t) \\[4pt] & - \bigl(g(b) - g(a)\bigr)\,f(t) \end{aligned}$$

Put in t = a and t = b and multiply out. Both times the result is $$f(b)g(a) - f(a)g(b)$$. So h has the same value at both ends, and by Rolle's theorem h′(c) = 0 for some c inside:

$$\bigl(f(b) - f(a)\bigr)\,g'(c) = \bigl(g(b) - g(a)\bigr)\,f'(c)$$

It remains to divide. g′(c) is not 0 by assumption. And g(b) − g(a) is not 0 either: otherwise Rolle's theorem would give a place where g′ is 0. With g(t) = t the theorem is the old one.

**The rule for two zeros.** A limit at a does not look at a. So you may give both functions the value 0 at a, whatever they were there, and then both are continuous. Cauchy's theorem from a to x says

$$\frac{f(x)}{g(x)} = \frac{f'(c)}{g'(c)} \quad\text{with } c \text{ between } a \text{ and } x$$

Let x go to a. Then c has no choice. It is squeezed towards a, and the right side goes to L.

You also see why the rule is a one-way street. The theorem picks the places c, and nobody knows which. If f′ ⁄ g′ has a limit, the choice does not matter. If it swings, the picked places may all lie on one level of the swing, and then the quotient on the left has a limit all the same.

**The place at infinity.** For x → ∞ put $$x = \tfrac1t$$ and let t go to 0 from the right. By the chain rule both rates get the same factor $$-\tfrac{1}{t^2}$$, and it cancels. So the rule for ∞ is the rule for 0.

**The long race.** Let g go to ∞ and f′ ⁄ g′ to L. Pick a place b so far along that f′ ⁄ g′ is within a tolerance of L from there on. Everything up to b is the lead. For x beyond b, by Cauchy's theorem,

$$\frac{f(x) - f(b)}{g(x) - g(b)} = \frac{f'(c)}{g'(c)}$$

which is within the tolerance of L. Now put the lead back in:

$$\frac{f(x)}{g(x)} = \frac{f'(c)}{g'(c)}\left(1 - \frac{g(b)}{g(x)}\right) + \frac{f(b)}{g(x)}$$

Let x go on while b stays. g(x) passes every bound, so both leads, f(b) and g(b), are divided by something without bound. The bracket goes to 1 and the last term to 0. From some x on, the whole is within twice the tolerance of L. (If L is ∞, start with "above any bound that you name" in place of "within a tolerance of L". The rest of the argument stays as it is.)

Look at what was used. Nobody asked for f to go to ∞. The second case of the rule needs it only for g.

**What "g′ not 0" protects.** The condition looks like small print. Here is a pair that shows what happens without it. Otto Stolz found it in 1879:

$$\begin{aligned} f(x) &= x + \sin x \cos x \\[4pt] g(x) &= e^{\sin x} f(x) \end{aligned}$$

As x → ∞ both go to ∞. The quotient f ⁄ g is $$e^{-\sin x}$$, which swings between 0.37 and 2.72 and has no limit. The rates are

$$\begin{aligned} f'(x) &= 2\cos^2 x \\[4pt] g'(x) &= e^{\sin x}\cos x\,(2\cos x + f(x)) \end{aligned}$$

Somebody cancels cos x and finds

$$\frac{2\cos x}{e^{\sin x}\,(2\cos x + f(x))} \longrightarrow 0$$

since f goes to ∞. So the rule seems to say that the quotient goes to 0, and it does not. The fault is that g′ is 0 whenever cos x is, again and again, however far out you go. The cancelled factor was the place where the rule broke.

<div class="callout callout-tip" markdown="1">

**Rebuild, do not memorise.**

- The start of a race: under the glass both curves are straight lines through one point, so the heights compare like the slopes.
- The long race: a lead is a fixed number, and in the end it is divided by something without bound.
- One place for both: draw f against g as a path, and push a ruler away from the straight line between its ends.
- Every other form: turn it into a quotient. For a power take the logarithm, and at the end go back.
- Before every round say the form aloud. After every round ask whether it has become simpler.

</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Two formulas for one compressor

A workshop stores energy as compressed air. One cubic metre of air at a pressure of 100 kilopascals is squeezed into a tenth of that space. If it is done in a flash, the air keeps all the heat that the squeezing makes, gets very hot and pushes back hard. If it is done slowly in a cooled cylinder, the air stays as warm as the room. Between the two extremes engineers use a number n. It is 1.4 for the flash, 1 for the slow way, and something between for a real machine.

A handbook gives two formulas for the work that is done on the air:

$$\begin{aligned} W &= \frac{pV}{n - 1}\left(r^{\,n - 1} - 1\right) &&\text{for } n \neq 1 \\[4pt] W &= pV \ln r &&\text{for } n = 1 \end{aligned}$$

Here pV = 100 kilojoules, and r = 10 is the ratio of the volumes. A trainee asks: "How can a power turn into a logarithm? Has somebody measured that the slow way is something else altogether?"

**Asked.** (a) Do the two formulas belong together? (b) What does the slow way save? (c) A machine has n = 1.05. Is the logarithm good enough for it?

**Plan.** n = 1 is the setting for which the first formula reads $$\tfrac00$$. Hold p, V and r fixed, let n be the variable, and compare the two rates. For (c) find the slope at the hole with the same rule.

**Work.** (a) The top is $$pV(r^{\,n - 1} - 1)$$. Its rate with respect to n is $$pV\,r^{\,n - 1}\ln r$$, since n is in the exponent. The bottom is n − 1, with the rate 1. At n = 1 the quotient of the rates is

$$pV\,r^0 \ln r = pV \ln r$$

That is the second formula. There is one law, and its first form has a hole.

(b) Compare, in kilojoules:

| n | 1.4 | 1.2 | 1.1 | 1.05 | 1.01 | 1 |
| --- | --- | --- | --- | --- | --- | --- |
| W | 378.0 | 292.4 | 258.9 | 244.0 | 232.9 | 230.3 |

The slow way takes 230.3 kilojoules in place of 378.0. It saves 39 per cent. This is why large compressors work in several stages and cool the air between them.

(c) The slope of W at n = 1 is the limit of

$$\begin{aligned} & \frac{W(n) - pV\ln r}{n - 1} \\[4pt] &= pV \cdot \frac{r^{\,n - 1} - 1 - (n - 1)\ln r}{(n - 1)^2} \end{aligned}$$

The form is $$\tfrac00$$, and the rates are $$r^{\,n - 1}\ln r - \ln r$$ and 2(n − 1), again $$\tfrac00$$. The second round gives $$\tfrac{r^{\,n - 1}(\ln r)^2}{2}$$, so the slope is

$$pV \cdot \frac{(\ln r)^2}{2} = 100 \cdot \frac{5.302}{2} = 265 \text{ kJ}$$

for each 1 by which n grows. For n = 1.05 that adds 265 · 0.05 = 13.3 kilojoules, about 6 per cent. The logarithm alone is too low by that much. With the correction, 230.3 + 13.3 = 243.6, and the true value is 244.0.

{% include figure.html name="lh-press" caption="The work against n. The gap at n = 1 belongs to the first formula, and the value of the second formula fills it. The straight line has the slope that the rule gives." %}

**Close.** The table shows the values running into the hole without a jump: 258.9, 244.0, 232.9 and then 230.3. The trainee's puzzle has an answer that lesson 9.6 prepared. The logarithm is not a strange guest among the powers. It is what $$\tfrac{r^h - 1}{h}$$ becomes when h goes to 0. You find it wherever a law with a power has a special case that the power cannot express.

### Example 2: Your move. A car wash with room for four

A car wash has room for four cars: one under the brushes and three waiting. A driver who finds it full drives on. Cars come at random, and some take longer to wash than others. Let s be the *load*: the mean number of cars that arrive while one car is washed. The theory of queues gives the share of drivers who find the place full,

$$B(s) = \frac{s^4\,(1 - s)}{1 - s^5}$$

and the mean number of cars on the ground,

$$N(s) = \frac{s}{1 - s} - \frac{5s^5}{1 - s^5}$$

(Take both as given. Where they come from is a matter for Stage 14.) The owner's load is 1: on average one car arrives in the time in which one is washed. Neither formula has a value for that.

- (a) Find B for s = 0.5, and the limit of B as s goes to 1.
- (b) Explain the number in (a) without calculus. Which numbers of cars are possible, and how likely must they be?
- (c) Find the limit of N as s goes to 1. Name the form first.
- (d) What happens to B as s → ∞? And how many cars are then washed in the time of one wash? That number is s(1 − B).
- (e) The owner can pay for one more waiting place, or for brushes that are a fifth faster. Which loses fewer customers?

<details class="check" markdown="1">
<summary>Part (a): the share turned away</summary>

$$\begin{aligned} B(0.5) &= \frac{0.0625 \cdot 0.5}{1 - 0.03125} \\[4pt] &= \frac{0.03125}{0.96875} = 0.0323 \end{aligned}$$

At s = 1 top and bottom are 0. Write the top as $$s^4 - s^5$$. The rates are $$4s^3 - 5s^4$$ and $$-5s^4$$. At s = 1 they are −1 and −5, so

$$B \longrightarrow \frac{-1}{-5} = \frac15$$

At the load 1 a fifth of the drivers are turned away, although on average there is just enough time for everybody.

</details>

<details class="check" markdown="1">
<summary>Part (b): the same without calculus</summary>

Divide the top and the bottom of B by 1 − s. The bottom becomes a geometric sum:

$$B(s) = \frac{s^4}{1 + s + s^2 + s^3 + s^4}$$

This has no hole. It also tells a story. There can be 0, 1, 2, 3 or 4 cars on the ground, five possibilities, and their shares of the time are as 1 to s to s² to s³ to s⁴. At s = 1 all five are equally likely, and each has the share $$\tfrac15$$.

A hole often marks a case that is simpler than the others, not a harder one.

</details>

<details class="check" markdown="1">
<summary>Part (c): the mean number of cars</summary>

From the left, $$\tfrac{s}{1 - s}$$ goes to ∞, and so does $$\tfrac{5s^5}{1 - s^5}$$. The form is ∞ − ∞. Bring both to one fraction and multiply out the top:

$$\begin{aligned} N &= \frac{s(1 - s^5) - 5s^5(1 - s)}{(1 - s)(1 - s^5)} \\[4pt] &= \frac{s - 5s^5 + 4s^6}{1 - s - s^5 + s^6} \end{aligned}$$

At s = 1 the top is 1 − 5 + 4 = 0, and the bottom is 1 − 1 − 1 + 1 = 0. The rates:

$$\frac{1 - 25s^4 + 24s^5}{-1 - 5s^4 + 6s^5}$$

Again 0 and 0. The second round:

$$\frac{-100s^3 + 120s^4}{-20s^3 + 30s^4} \longrightarrow \frac{20}{10} = 2$$

So there are 2 cars on average. That fits part (b): if 0, 1, 2, 3 and 4 are equally likely, the mean is 2.

</details>

<details class="check" markdown="1">
<summary>Part (d): an endless crowd</summary>

$$B = \tfrac{s^4 - s^5}{1 - s^5}$$ has the form $$\tfrac\infty\infty$$ in size. You could use the rule five times. It is quicker to divide the top and the bottom by $$s^5$$:

$$B = \frac{1/s - 1}{1/s^5 - 1} \longrightarrow \frac{-1}{-1} = 1$$

Nearly everybody is turned away. The number washed is s(1 − B), which has the form ∞ · 0. Work out the bracket first:

$$1 - B = \frac{1 - s^4}{1 - s^5}$$

$$s(1 - B) = \frac{s - s^5}{1 - s^5} \longrightarrow 1$$

One car in the time of one wash: the brushes never stand still. The form ∞ · 0 has come out as 1, and it had to.

</details>

<details class="check" markdown="1">
<summary>Part (e): a place or faster brushes</summary>

With five places on the ground there are six possible numbers of cars, and at s = 1 the share turned away is $$\tfrac16 = 0.167$$.

With brushes that are a fifth faster, 1.2 cars are washed in the old time, so the load is $$s = \tfrac{1}{1.2} = 0.8333$$. Then $$s^4 = 0.4823$$ and $$s^5 = 0.4019$$, and

$$B = \frac{0.4823 \cdot 0.1667}{1 - 0.4019} = \frac{0.0804}{0.5981} = 0.134$$

The faster brushes are better: 13.4 per cent are lost in place of 16.7. Near the load 1 it pays to bring the load down. More room helps too, but slowly: with room for m cars the loss is $$\tfrac{1}{m + 1}$$, and you would need room for 19 cars to bring it down to 5 per cent.

</details>

**Close.** Look at how the hole behaved. In each of the parts (a) and (c) the special case was the easiest of all to understand, once somebody asked what it means. When a formula refuses a value, ask two questions: what does the rule give, and what does common sense say about that very case?

{% include figure.html name="lh-wash" caption="The share of drivers turned away against the load, for room for four cars. At the load 1 the first formula has a hole, at one fifth. The curve begins very flat and goes to 1." %}

### Example 3: Off the usual path. The heat pumps that failed

A maker gives five years of warranty on a heat pump. A manager looks at the pumps that were sold five years ago. Some of them failed within the five years, and those came back with a date. On average they had failed after 2.4 years. The manager writes to the board: "Our pumps last 2.4 years. We must act at once."

Suppose that a pump fails at a constant rate k per year, so that its mean life is $$\tfrac1k$$ years. Among the pumps that fail within the first T years, the mean age at failure is then

$$m = \frac1k - \frac{T}{e^{kT} - 1}$$

(Again this is given. Stage 10 has the tools to derive it.)

**The wrong turn.** The manager set $$\tfrac1k = 2.4$$. Put it into the formula with T = 5: kT = 2.083 and $$e^{2.083} = 8.03$$, so

$$m = 2.4 - \frac{5}{7.03} = 2.4 - 0.711 = 1.69$$

Pumps with a mean life of 2.4 years would come back after 1.69 years on average, and not after 2.4. So the pumps are better than that. How much better?

**How to notice.** Ask for the extreme case. If the pumps hardly ever fail, k goes to 0. What is the mean age of the few that do fail? Both terms of m pass every bound, so the form is ∞ − ∞. Write u = kT and bring them to one fraction:

$$m = T\left(\frac1u - \frac{1}{e^u - 1}\right) = T \cdot \frac{e^u - 1 - u}{u(e^u - 1)}$$

Two rounds:

$$\begin{aligned} \frac{e^u - 1 - u}{u(e^u - 1)} \;&\leftarrow\; \frac{e^u - 1}{e^u - 1 + u e^u} \\[4pt] &\leftarrow\; \frac{e^u}{2e^u + u e^u} \longrightarrow \frac12 \end{aligned}$$

So m goes to $$\tfrac T2$$, which is 2.5 years. **The best pumps in the world would come back after 2.5 years on average**, those few that come back at all. If failures are rare, they fall anywhere in the five years with equal chances, and the mean of that is the middle. A value of 2.4 is close to the best that is possible, and the manager read it as a catastrophe.

**The right way, first try.** Get the next term. Step 7 had $$\tfrac{u}{e^u - 1} \approx 1 - \tfrac u2 + \tfrac{u^2}{12}$$. Divide by u, and

$$\frac1u - \frac{1}{e^u - 1} \approx \frac12 - \frac{u}{12}$$

So $$m \approx 2.5 - \tfrac{5u}{12}$$. For m = 2.4 this gives $$u = \tfrac{12 \cdot 0.1}{5} = 0.24$$, so k = 0.048 per year and a mean life of $$\tfrac{1}{0.048} = 20.8$$ years.

**And now distrust that too.** Move the mean age a little and watch the life:

| mean age m | 2.3 | 2.4 | 2.45 | 2.5 |
| --- | --- | --- | --- | --- |
| mean life in years | 10.4 | 20.8 | 41.7 | without end |

A change of less than three weeks in m doubles the answer. If the manager has a hundred failed pumps, their mean age is itself uncertain by about 0.14 years, just by chance. (Stage 14 shows why.) So 2.4 is compatible with a life of ten years and with pumps that hardly ever fail. **The ages of the failed pumps contain next to nothing about how long pumps last.** Near the hole the function m(u) is nearly the constant $$\tfrac12$$, and a nearly constant function cannot be read backwards.

{% include figure.html name="lh-pumps" caption="The mean age of the pumps that failed within five years, against the mean life of all pumps. For long lives the curve is almost level just below 2.5. A band of 0.14 years around 2.4 leaves almost every long life possible." %}

**What to ask for instead.** The *share* of pumps that failed. It is $$1 - e^{-kT}$$, which for k = 0.048 would be 21 per cent, and for a mean life of 2.4 years 88 per cent. The two are impossible to confuse. The manager had that number on the desk the whole time, in the count of pumps that did not come back. It gives the rate k in the first five years. That the mean life is $$\tfrac1k$$ is still an assumption, because it takes the rate to be the same for ever. If the pumps begin to wear out in their tenth year, five years of records cannot show it.

**Close.** Test the approximation with u = 0.24: $$\tfrac{1}{0.24} - \tfrac{1}{e^{0.24} - 1} = 4.16667 - 3.68665 = 0.48002$$, times 5 is 2.400. ✓ The rule did two things here. It showed the ceiling of 2.5, which exposed the first mistake. And its next term showed how flat the approach to the ceiling is, which exposed the second.

## What people get wrong

1. **Using the rule on a form that is decided.** $$\tfrac{x^2 + 1}{x + 1}$$ at 0 is 1. The rates give $$\tfrac{2x}{1}$$, which is 0. *How to notice:* you did not write the form next to the quotient. Write $$\tfrac00$$ or $$\tfrac\infty\infty$$ before every round.

2. **One round too many.** The first round was right, and the second was used on a quotient that already had a value. *How to notice:* put the place into the new quotient before you differentiate it.

3. **The quotient rule.** The derivative of $$\tfrac fg$$ is not $$\tfrac{f'}{g'}$$, and it is not what is wanted here. *How to notice:* a square has appeared below the line.

4. **"The rates have no limit, so there is no limit."** The rule is silent then. *How to notice:* your conclusion contains the word "no". The rule never proves that a limit is missing. (An infinite limit of the rates is different. That does carry over.)

5. **Forgetting to go back from the logarithm.** The limit of the logarithm is 0, and the answer is given as 0 in place of 1. *How to notice:* you took a logarithm, and there is no "e to the" in your last line.

6. **The rule as a proof of its own foundation.** $$\tfrac{\sin x}{x}$$ and $$\tfrac{e^x - 1}{x}$$ are the limits from which the derivatives of the sine and of the exponential were found. *How to notice:* ask how you know the derivative that you have just used.

7. **Differentiating with respect to the wrong letter.** In a formula with settings, only the setting that moves is the variable. For $$\tfrac{r^h - 1}{h}$$ as h goes to 0, the rate of the top is $$r^h \ln r$$, and not $$h\,r^{h - 1}$$. *How to notice:* say aloud which letter goes to what.

8. **Trusting a machine close to the hole.** *How to notice:* two numbers that agree in nearly all digits are subtracted. Compare the value with a slightly larger distance. If it jumps about, you see rounding.

9. **Taking a limit for a statement about here.** $$\tfrac{x^3}{e^{x/10}}$$ goes to 0, and at x = 30 it is 1,344. *How to notice:* you have a definite x, and you quoted a limit.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Name the form first. Then find the limit, or say why there is none.

- (a) $$\dfrac{x^5 - 1}{x^3 - 1}$$ as x → 1
- (b) $$\dfrac{e^{4x} - 1}{\sin 2x}$$ as x → 0
- (c) $$\dfrac{\cos x}{x + 1}$$ as x → 0
- (d) $$\dfrac{\tan 3x}{\ln(1 + x)}$$ as x → 0
- (e) $$\dfrac{5^x - 2^x}{x}$$ as x → 0
- (f) $$\dfrac{1 - \cos x}{x + x^2}$$ as x → 0
- (g) $$\dfrac{e^x - 1}{x^2}$$ as x → 0

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\tfrac00$$. The rates are 5x⁴ and 3x², which are 5 and 3 at 1. The limit is $$\tfrac53$$.

(b) $$\tfrac00$$. The rates are $$4e^{4x}$$ and 2 cos 2x, which are 4 and 2 at 0. The limit is 2.

(c) No form at all: the top is 1 and the bottom is 1. The limit is 1. With the rule you would have found −sin 0 ⁄ 1 = 0, which is wrong.

(d) $$\tfrac00$$. The rate of tan 3x is $$3(1 + \tan^2 3x)$$, which is 3 at 0. The rate of the bottom is $$\tfrac{1}{1 + x}$$, which is 1. The limit is 3.

(e) $$\tfrac00$$. The rates are $$5^x \ln 5 - 2^x \ln 2$$ and 1. The limit is ln 5 − ln 2 = ln 2.5 = 0.916.

(f) $$\tfrac00$$. The rates are sin x and 1 + 2x, which are 0 and 1. The limit is 0. The top is flat at 0 and the bottom is not.

(g) $$\tfrac00$$. The rates are $$e^x$$ and 2x. Now the top goes to 1 and the bottom to 0. That is no longer an undecided form. Right of 0 the quotient is positive and passes every bound, left of 0 it is negative. There is no limit: ∞ from the right and −∞ from the left.

**Check.** One row of a table for (a) at x = 1.1: $$\tfrac{0.61051}{0.331} = 1.844$$, not far from 1.667 and on the way to it. ✓

**Answer:** (a) $$\tfrac53$$. (b) 2. (c) 1. (d) 3. (e) ln 2.5. (f) 0. (g) none.

</details>

**2.** Predict how many rounds each quotient needs. Then find the limit.

- (a) $$\dfrac{x - \ln(1 + x)}{x^2}$$ as x → 0
- (b) $$\dfrac{\tan x - x}{x^3}$$ as x → 0
- (c) $$\dfrac{\cosh x - \cos x}{x^2}$$ as x → 0
- (d) $$\dfrac{e^x - e^{-x} - 2x}{x - \sin x}$$ as x → 0

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Two rounds. The rates are $$1 - \tfrac{1}{1 + x}$$ and 2x, both 0 at 0. The second round gives $$\tfrac{1}{(1 + x)^2}$$ over 2. The limit is $$\tfrac12$$.

(b) Three rounds, or one round and a look. The first gives

$$\frac{(1 + \tan^2 x) - 1}{3x^2} = \frac13\left(\frac{\tan x}{x}\right)^2$$

and $$\tfrac{\tan x}{x}$$ goes to 1. The limit is $$\tfrac13$$. Look at every new quotient before you go on. Often a known limit is already in it.

(c) Two rounds. $$\tfrac{\sinh x + \sin x}{2x}$$, then $$\tfrac{\cosh x + \cos x}{2} \to 1$$.

(d) Three rounds. The top becomes $$e^x + e^{-x} - 2$$, then $$e^x - e^{-x}$$, then $$e^x + e^{-x}$$. The bottom becomes 1 − cos x, then sin x, then cos x. The limit is $$\tfrac21 = 2$$.

**Check.** (d) says that $$2\sinh x - 2x$$ is about twice x − sin x near 0. The first is about $$\tfrac{2x^3}{6}$$, the second about $$\tfrac{x^3}{6}$$. ✓ At x = 0.1 the quotient (b) is 0.3347 and the quotient (a) is 0.4690.

**Answer:** (a) two rounds, $$\tfrac12$$. (b) three rounds, or one and a known limit, $$\tfrac13$$. (c) two rounds, 1. (d) three rounds, 2.

</details>

**3.** Far out. Find each limit as x → ∞.

- (a) $$\dfrac{(\ln x)^2}{x}$$
- (b) $$\dfrac{e^x}{e^x + x}$$
- (c) $$\dfrac{\ln(1 + e^x)}{x}$$
- (d) $$\dfrac{x^2 + 3x}{2^x}$$
- (e) $$\dfrac{2x + \cos x}{x}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The rates are $$\tfrac{2\ln x}{x}$$ and 1. So look at $$\tfrac{2\ln x}{x}$$, again $$\tfrac\infty\infty$$, and the next round gives $$\tfrac2x \to 0$$. The limit is 0.

(b) The rates are $$e^x$$ and $$e^x + 1$$, then $$e^x$$ and $$e^x$$. The limit is 1. Dividing by $$e^x$$ is quicker: $$\tfrac{1}{1 + x e^{-x}}$$.

(c) The rates are $$\tfrac{e^x}{1 + e^x}$$ and 1. The limit is 1. For large x the function ln(1 + eˣ) runs along the line y = x. Lesson 9.13 met it under the name softplus.

(d) Two rounds: $$\tfrac{2x + 3}{2^x \ln 2}$$, then $$\tfrac{2}{2^x (\ln 2)^2} \to 0$$.

(e) The rates are 2 − sin x and 1. They have no limit, so the rule is silent. Divide by x: $$2 + \tfrac{\cos x}{x} \to 2$$.

**Check.** (a) at x = 1,000,000: $$\tfrac{13.8155^2}{1{,}000{,}000} = 0.00019$$. ✓

**Answer:** (a) 0. (b) 1. (c) 1. (d) 0. (e) 2, but not by the rule.

</details>

**4.** Turn each expression into a quotient, and find the limit.

- (a) $$x^2 \ln x$$ as x → 0 from the right
- (b) $$x \sin \tfrac3x$$ as x → ∞
- (c) $$\tfrac1x - \tfrac{1}{\sin x}$$ as x → 0
- (d) $$(\cos x)^{1/x^2}$$ as x → 0
- (e) $$(e^x + x)^{1/x}$$ as x → ∞

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 0 · ∞. The logarithm goes on top:

$$\frac{\ln x}{x^{-2}} \;\leftarrow\; \frac{1/x}{-2x^{-3}} = -\frac{x^2}{2} \longrightarrow 0$$

(b) ∞ · 0. Rename $$h = \tfrac3x$$. The expression is $$3 \cdot \tfrac{\sin h}{h}$$ with h → 0, and the limit is 3.

(c) ∞ − ∞ in size. One fraction, and two rounds:

$$\begin{aligned} \frac{\sin x - x}{x \sin x} \;&\leftarrow\; \frac{\cos x - 1}{\sin x + x\cos x} \\[4pt] &\leftarrow\; \frac{-\sin x}{2\cos x - x\sin x} \longrightarrow \frac02 = 0 \end{aligned}$$

(d) $$1^\infty$$. The logarithm is $$\tfrac{\ln \cos x}{x^2}$$, and

$$\frac{\ln \cos x}{x^2} \;\leftarrow\; \frac{-\tan x}{2x} \longrightarrow -\frac12$$

because $$\tfrac{\tan x}{x}$$ goes to 1. So the limit is $$e^{-1/2} = 0.6065$$.

(e) $$\infty^0$$. The logarithm is $$\tfrac{\ln(e^x + x)}{x}$$, with the rates $$\tfrac{e^x + 1}{e^x + x}$$ and 1. The first goes to 1. So the limit is $$e^1 = e$$.

**Check.** (d) with a calculator in radians at x = 0.01: $$0.99995^{10{,}000} = 0.6065$$. ✓

**Answer:** (a) 0. (b) 3. (c) 0. (d) $$e^{-1/2}$$. (e) e.

</details>

**5.** Six pieces of homework. Which of them are right? Find the mistake in each of the others, and the correct limit.

- (1) $$\dfrac{x^2 + 3}{x + 2} \leftarrow \dfrac{2x}{1} \to 0$$ as x → 0
- (2) $$\dfrac{\ln(1 + x)}{x^2 + 2x} \leftarrow \dfrac{1/(1 + x)}{2x + 2} \leftarrow \dfrac{-1/(1 + x)^2}{2} \to -\tfrac12$$ as x → 0
- (3) $$\sqrt x\,\ln x = \dfrac{\ln x}{x^{-1/2}} \leftarrow \dfrac{x^{-1}}{-\frac12 x^{-3/2}} = -2\sqrt x \to 0$$ as x → 0 from the right
- (4) "$$\left(1 + \tfrac2x\right)^{3x} \to 1$$ as x → ∞, because the base goes to 1."
- (5) $$\dfrac{\sin x}{x} \leftarrow \dfrac{x\cos x - \sin x}{x^2}$$ as x → 0
- (6) "$$\dfrac{x^2 \sin(1/x)}{x}$$ as x → 0: the rate of the top is $$2x \sin\tfrac1x - \cos\tfrac1x$$, which has no limit. So the quotient has none."

<details class="check" markdown="1">
<summary>Solution</summary>

(1) Wrong. There is no form: the top is 3 and the bottom 2. The limit is $$\tfrac32$$.

(2) Wrong. The first round is right, and it gives $$\tfrac{1}{2}$$ at x = 0. That is the limit. The second round was used on a quotient that already had a value.

(3) Right.

(4) Wrong. The form is $$1^\infty$$. The logarithm is $$3x\ln(1 + \tfrac2x)$$, and with $$h = \tfrac1x$$ it is $$\tfrac{3\ln(1 + 2h)}{h}$$, with the limit 6. So the power goes to e⁶ = 403.

(5) Wrong. This is the quotient rule, which gives the slope of the quotient and not its value. The rates are cos x and 1, and the limit is 1.

(6) Wrong conclusion. The rule is silent if the rates have no limit. For x ≠ 0 the quotient is $$x \sin\tfrac1x$$, which is never larger in size than x itself, and goes to 0.

**Check.** (4) at x = 1,000: $$1.002^{3{,}000} = 401$$, on the way to 403. ✓

**Answer:** only (3) is right. The others: $$\tfrac32$$, $$\tfrac12$$, e⁶, 1 and 0.

</details>

### In the wild

**6.** The big bell of a village church weighs two tonnes. Left to itself it swings there and back in 3.0 seconds, so its own pace is $$\omega_0 = \tfrac{2\pi}{3}$$ per second. A ringer pulls the rope in a steady rhythm of the pace ω. As long as friction does not matter, and starting from rest, the lower rim of the bell is after t seconds at the distance

$$x(t) = b \cdot \frac{\cos \omega t - \cos \omega_0 t}{\omega_0^2 - \omega^2}$$

from the middle, in metres. The number b says how hard the ringer pulls. For this one it is 0.02 metres per second squared. (Stage 15 derives the formula.)

- (a) The ringer pulls exactly in the rhythm of the bell. What does the formula become? Watch the letter.
- (b) How far does the bell swing out after one minute? How long does it take to reach half a metre?
- (c) A beginner pulls every 3.1 seconds. Show that the bell never swings out further than 15 centimetres, however long he pulls.
- (d) For every ω other than ω₀ the swing stays within a bound for ever. In the limit it grows without bound. How can both be true?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The form is $$\tfrac00$$, and the variable is ω. Hold t fixed. The rate of the top is −t sin ωt, and the rate of the bottom is −2ω. So

$$x(t) = \frac{b\,t \sin \omega_0 t}{2\omega_0}$$

Someone who differentiates with respect to t gets nonsense: t goes nowhere, ω does.

(b) The factor in front of the sine is $$\tfrac{b\,t}{2\omega_0}$$, and the sine reaches 1 once in every swing. After 60 seconds that is

$$\frac{0.02 \cdot 60}{2 \cdot 2.0944} = 0.286 \text{ m}$$

Half a metre needs $$t = \tfrac{0.5 \cdot 4.1888}{0.02} = 105$$ seconds, which is 35 pulls.

(c) The difference of two cosines is at most 2. With $$\omega = \tfrac{2\pi}{3.1} = 2.0268$$ the bottom is 4.3865 − 4.1081 = 0.2784. So the distance is at most

$$\frac{0.02 \cdot 2}{0.2784} = 0.144 \text{ m}$$

(d) The bound is $$\tfrac{2b}{\lvert \omega_0^2 - \omega^2 \rvert}$$. It is a fixed number for each ω, but it grows without end as ω comes closer to ω₀. The limit in (a) was taken for a fixed t. If you first let t run and then ω, you get a different answer than if you do it the other way round. Two limits may not be exchanged without a reason.

**Check.** Between the two rhythms the beginner falls behind by a tenth of a second for each pull. After 15 pulls he is half a swing late and works against the bell, and that stops the growth. ✓

**Answer:** (a) $$\tfrac{b t \sin \omega_0 t}{2\omega_0}$$. (b) 0.29 m, and 105 seconds. (c) At most 0.144 m. (d) The bound depends on ω and has no bound itself.

{% include figure.html name="lh-bell" caption="The bell with pulls in its own rhythm, and with pulls that come a tenth of a second late each time. In the first twenty seconds the two look alike." %}

</details>

**7.** A naturalist hangs a lamp in two gardens and counts the moths that come. In garden A there are six species: one makes up 75 per cent of the moths, and the other five have 5 per cent each. In garden B there are three species, with 40, 35 and 25 per cent. Which garden is more diverse? Ecologists use a formula with a dial q. With the shares p₁, p₂ and so on, the *number of effective species* is

$$D(q) = \bigl(p_1^q + p_2^q + \dots\bigr)^{1/(1 - q)}$$

- (a) What does D(0) count? Compute D(2) for both gardens.
- (b) For q = 1 the formula fails. Name the form, and find the limit. Compute it for both gardens.
- (c) Find the limit of D(q) as q → ∞. (Compare each term with the largest one.)
- (d) So which garden is more diverse?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Every share to the power 0 is 1, so D(0) is the number of species: 6 and 3. For q = 2 the exponent is −1:

- Garden A: 0.5625 + 5 · 0.0025 = 0.575, and D(2) = 1.74.
- Garden B: 0.16 + 0.1225 + 0.0625 = 0.345, and D(2) = 2.90.

(b) At q = 1 the sum of the shares is 1 and the exponent has a zero below the line. The form is $$1^\infty$$. Take the logarithm, with q as the variable:

$$\ln D(q) = \frac{\ln\bigl(p_1^q + p_2^q + \dots\bigr)}{1 - q}$$

The form is $$\tfrac00$$. The rate of $$p^q$$ is $$p^q \ln p$$. So the rate of the top is

$$\frac{p_1^q \ln p_1 + p_2^q \ln p_2 + \dots}{p_1^q + p_2^q + \dots}$$

and the rate of the bottom is −1. At q = 1 the quotient is

$$H = -(p_1 \ln p_1 + p_2 \ln p_2 + \dots)$$

This sum is called the **entropy** of the shares, after Claude Shannon. (It is the right side of Gibbs' inequality in Problem 12 of lesson 9.11, with a minus.) So $$D(1) = e^H$$.

- Garden A: H = 0.75 · 0.28768 + 0.25 · 2.99573 = 0.96469, and D(1) = 2.62.
- Garden B: H = 0.4 · 0.91629 + 0.35 · 1.04982 + 0.25 · 1.38629 = 1.08053, and D(1) = 2.95.

(c) Let P be the largest share. The sum lies between $$P^q$$ and $$S \cdot P^q$$, where S is the number of species. So the logarithm of the sum is q ln P plus something between 0 and ln S. Divide by 1 − q and let q go to ∞: the fixed part disappears, and $$\tfrac{q}{1 - q}$$ goes to −1. So $$\ln D \to -\ln P$$, and

$$D(q) \longrightarrow \frac1P$$

That is 1.33 for garden A and 2.5 for garden B.

(d) It depends on the dial. If every species counts the same, however rare it is, A wins with 6 to 3. If you ask how varied the moths are that you actually see, B wins, already at q = 1. A report that gives a single number without q has made a choice and hidden it.

**Check.** If all S shares are equal to $$\tfrac1S$$, every D(q) should be S. The sum is $$S \cdot S^{-q} = S^{1 - q}$$, and the power $$\tfrac{1}{1 - q}$$ of that is S. ✓

**Answer:** (a) The number of species; 1.74 and 2.90. (b) $$1^\infty$$, with the limit $$e^H$$: 2.62 and 2.95. (c) One divided by the largest share. (d) A for rare species, B for common ones.

{% include figure.html name="lh-moths" caption="The number of effective species against the dial q for the two gardens. The curves pass through the hole at q = 1 and cross a little before it, near 0.82." %}

</details>

**8.** Ada has 20 euros and wants 100. She plays roulette and stakes 1 euro on red each time, until she has 100 or nothing. Red wins with the chance $$\tfrac{18}{37}$$. Let s be the chance to lose a round divided by the chance to win it, here $$s = \tfrac{19}{18}$$. If somebody needs N units and has i of them, the chance to get there is

$$P = \frac{s^i - 1}{s^N - 1}$$

- (a) What is Ada's chance?
- (b) What would it be in a fair game, with s = 1?
- (c) Ada says: "The casino's advantage is tiny. My chance must be close to the fair one." What went wrong? Find the slope of P at s = 1 for i = 20 and N = 100, and test the straight line at $$s = \tfrac{19}{18}$$.
- (d) She may also stake all 20 euros at once, and go on in steps of 20. What is her chance then?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$s^{20} = 2.9486$$ and $$s^{100} = 222.90$$. So

$$P = \frac{1.9486}{221.90} = 0.0088$$

Less than one per cent.

(b) The form is $$\tfrac00$$ with the variable s. The rates are $$i s^{i - 1}$$ and $$N s^{N - 1}$$, so $$P \to \tfrac iN$$. For Ada that is 0.2. In a fair game her chance is the part of the goal that she already holds.

(c) Write s = 1 + h. For a small h, $$s^i - 1$$ is about $$ih + \tfrac{i(i - 1)}{2}h^2$$ (the second-order term of lesson 9.10, or the binomial theorem). So

$$P \approx \frac iN \cdot \frac{1 + \frac{i - 1}{2}h}{1 + \frac{N - 1}{2}h} \approx \frac iN\left(1 - \frac{N - i}{2}\,h\right)$$

The slope at s = 1 is $$-\tfrac iN \cdot \tfrac{N - i}{2} = -0.2 \cdot 40 = -8$$. At $$h = \tfrac1{18}$$ the straight line says 0.2 − 0.44, which is negative. So h is far too large for the line. What must be small is not h but 40h, and that is 2.2. The advantage of the casino is tiny in *one* round. It works in every round, and with stakes of 1 euro there are a great many rounds.

(d) Now the unit is 20 euros, i = 1 and N = 5. With $$s^5 = 1.3104$$,

$$P = \frac{0.05556}{0.3104} = 0.179$$

Nearly the fair chance. In a game that is against you, few large stakes are better than many small ones. (Best of all is not to play.)

**Check.** With s = 1.001 the full formula gives 0.1921, and the line gives 0.2 − 0.008 = 0.192. ✓ So close to the hole the line is good.

**Answer:** (a) 0.9 per cent. (b) 20 per cent. (c) The slope is −8 for each 1 of s; the line fails because 40h is not small. (d) 18 per cent.

</details>

**9.** How much heat does it take to warm a crystal by one degree? For a long time the answer was: 24.94 joules for every mole, whatever the crystal. Diamond did not obey. In 1907 Albert Einstein explained why, with the formula

$$C = 24.94 \cdot \frac{x^2 e^x}{(e^x - 1)^2} \qquad\text{with } x = \frac{\theta}{T}$$

Here T is the temperature in kelvin, counted from absolute zero, and θ belongs to the material. For diamond it is 1,320.

- (a) Show that the fraction is $$\left(\dfrac{y}{\sinh y}\right)^2$$ with $$y = \tfrac x2$$.
- (b) What does the formula say for very high temperatures, and for temperatures near 0? Name the forms.
- (c) Compute C for diamond at room temperature, 300 kelvin.
- (d) From which temperature on does diamond come within 5 per cent of the old rule? Find first how $$\sinh y$$ differs from y for small y.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Divide the top and the bottom by $$e^x$$. The bottom $$(e^x - 1)^2 e^{-x}$$ is $$(e^{x/2} - e^{-x/2})^2 = (2\sinh y)^2$$. The top is $$x^2 = 4y^2$$.

(b) High temperature: x and y go to 0, and $$\tfrac{y}{\sinh y}$$ has the form $$\tfrac00$$. The rates are 1 and cosh y, so it goes to 1. C goes to 24.94, the old rule.

Low temperature: y goes to ∞, the form is $$\tfrac\infty\infty$$, and the rates are 1 and cosh y, which goes to ∞. So the quotient and C go to 0. A very cold crystal takes up almost no heat.

(c) x = 4.4 and y = 2.2. $$\sinh 2.2 = 4.4571$$, so $$\left(\tfrac{2.2}{4.4571}\right)^2 = 0.2436$$, and C = 6.08 joules. That is a quarter of the old rule. Measurements give about 6.1. (One such agreement is no test yet, because the 1,320 was itself chosen to fit measurements on diamond. The test is that this one number serves for the whole curve, from the cold crystal to the glowing one.)

(d) Three rounds:

$$\begin{aligned} \frac{\sinh y - y}{y^3} \;&\leftarrow\; \frac{\cosh y - 1}{3y^2} \\[4pt] &\leftarrow\; \frac{\sinh y}{6y} \;\leftarrow\; \frac{\cosh y}{6} \longrightarrow \frac16 \end{aligned}$$

So $$\sinh y \approx y\left(1 + \tfrac{y^2}{6}\right)$$. The small shares of lesson 9.9 give

$$\left(\frac{y}{\sinh y}\right)^2 \approx 1 - \frac{y^2}{3}$$

That is 0.95 for $$y^2 = 0.15$$, so y = 0.387, x = 0.775, and $$T = \tfrac{1{,}320}{0.775} = 1{,}700$$ kelvin. Diamond would have to glow white before it obeyed the rule. For a soft and heavy metal such as lead θ is below 100, and the rule holds in every kitchen.

**Check.** The full formula at x = 0.775 gives 0.9514. ✓

**Answer:** (b) 24.94 and 0. (c) 6.08 joules. (d) From about 1,700 kelvin on.

{% include figure.html name="lh-diamond" caption="The heat that a mole of diamond takes up for one degree, against the temperature. The dashed line is the old rule. At room temperature diamond is far below it." %}

</details>

**10.** A tractor steers itself. Its computer knows the speed v and the turning rate ω, in radians per second, and works out where the tractor will be after t seconds, measured forwards and sideways:

$$X = \frac{v}{\omega}\sin \omega t \qquad Y = \frac{v}{\omega}\bigl(1 - \cos \omega t\bigr)$$

On the first straight furrow the program stops with an error.

- (a) What are X and Y for ω → 0?
- (b) Find the first term of Y for small ω. A sensor reports ω = 0.0002 although the tractor goes exactly straight, at 3 metres a second. How far off is the computed position after one minute?
- (c) A programmer writes: "if ω is smaller than 0.001, take ω = 0". What does that do to a tractor that really turns with ω = 0.0009 for a minute?
- (d) Suggest a way to compute X and Y that is right for every ω, also for the smallest.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The variable is ω. For X the rates are v t cos ωt and 1, and the limit is v t. For Y the rates are v t sin ωt and 1, and the limit is 0. The tractor goes straight on.

(b) $$\tfrac{Y}{\omega} = v \cdot \tfrac{1 - \cos \omega t}{\omega^2}$$. The rates are t sin ωt and 2ω, and a second round gives $$\tfrac{t^2 \cos \omega t}{2} \to \tfrac{t^2}{2}$$. So

$$Y \approx \frac{v\,\omega\,t^2}{2} = \frac{3 \cdot 0.0002 \cdot 3{,}600}{2} = 1.08 \text{ m}$$

An error in the turning rate that nobody would notice puts the tractor a metre into the next row after one minute. The error grows with the square of the time. That is why such a machine corrects itself by satellite.

(c) Y is then taken as 0. The truth is $$\tfrac{3 \cdot 0.0009 \cdot 3{,}600}{2} = 4.86$$ metres. The programmer has filled the hole and thrown away its surroundings. The limit is right at ω = 0 and nowhere else. Near 0 you need the next term as well.

(d) Put $$h = \tfrac{\omega t}{2}$$, and use $$1 - \cos 2h = 2\sin^2 h$$ and $$\sin 2h = 2 \sin h \cos h$$ (lesson 6.8):

$$\begin{aligned} X &= v t \cdot \frac{\sin h}{h}\cos h \\[4pt] Y &= v t \cdot \frac{\sin h}{h}\sin h \end{aligned}$$

No nearly equal numbers are subtracted any more. Only $$\tfrac{\sin h}{h}$$ is left to be guarded, and it needs its limit 1 at h = 0 alone, since a computer has the sine of a small number to all digits. The picture is as good as the formula: the tractor is at the end of a chord that points in the direction h.

**Check.** With ω = 0.0009 and t = 60: h = 0.027, sin h = 0.0269967, and $$Y = 180 \cdot 0.999878 \cdot 0.0269967 = 4.859$$. ✓

**Answer:** (a) X = v t, Y = 0. (b) About $$\tfrac{v\omega t^2}{2}$$; 1.08 m. (c) It misses 4.9 m sideways. (d) With $$\tfrac{\sin h}{h}$$, h = $$\tfrac{\omega t}{2}$$.

</details>

### Stretch

**11.** This is how the rule entered print, in Section IX of L'Hôpital's *Analyse des infiniment petits*. A curve is given by a fraction "dont le numérateur & le dénominateur deviennent chacun zero lorsque x = a": top and bottom each become zero when x = a. What is its height there? His two examples are, for a positive a,

$$y = \frac{\sqrt{2a^3x - x^4} - a\sqrt[3]{a^2x}}{a - \sqrt[4]{ax^3}}$$

$$y = \frac{a^2 - ax}{a - \sqrt{ax}}$$

- (a) Before you differentiate: y is a length, and so are x and a. What can the answer look like, and why may you put a = 1?
- (b) Find the first value.
- (c) Find the second one, first with the rule and then without it. L'Hôpital himself remarks that it can be solved "sans avoir besoin du calcul des différences", without any need of the calculus.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Every term on top is a length times a length or the root of a fourth power of a length, so the top is an area. The bottom is a length. So y is a length, and it can only depend on a. The answer must be a number times a. Measure all lengths in units of a, and a becomes 1. At the end multiply by a.

(b) With a = 1 the top is $$\sqrt{2x - x^4} - \sqrt[3]{x}$$ and the bottom is $$1 - x^{3/4}$$. At x = 1 both are 0. The rates are

$$\frac{2 - 4x^3}{2\sqrt{2x - x^4}} - \frac13 x^{-2/3} \quad\text{and}\quad -\frac34 x^{-1/4}$$

At x = 1 they are −1 − $$\tfrac13$$ = −$$\tfrac43$$ and −$$\tfrac34$$. The quotient is $$\tfrac43 \cdot \tfrac43 = \tfrac{16}{9}$$. So y = $$\tfrac{16}{9}a$$, and this is the number that the book gives.

(c) With a = 1: $$\tfrac{1 - x}{1 - \sqrt x}$$. The rates at 1 are −1 and −$$\tfrac12$$, and the quotient is 2. Without the rule: $$1 - x = (1 - \sqrt x)(1 + \sqrt x)$$, so the quotient is $$1 + \sqrt x$$, which is 2 at x = 1. So y = 2a.

**Check.** (b) at x = 1.001: the quotient is 1.7825, and at 0.999 it is 1.7730. Their mean is 1.7778, and $$\tfrac{16}{9} = 1.7778$$. ✓

**Answer:** (a) A number times a. (b) $$\tfrac{16}{9}a$$. (c) 2a, both ways.

</details>

**12.** Lesson 8.2 read a paper with a loss that has a dial α, and it found two holes by a table. With $$w = (x/c)^2$$ the formula is

$$L(\alpha) = \frac{\lvert \alpha - 2 \rvert}{\alpha}\left(\left(\frac{w}{\lvert \alpha - 2 \rvert} + 1\right)^{\alpha/2} - 1\right)$$

- (a) Prove that $$L \to \ln\left(\tfrac w2 + 1\right)$$ as α → 0. Which factors may be replaced by their limits at once?
- (b) Let α = 2 − b with a small positive b. Show that $$\left(\tfrac wb + 1\right)^{-b/2} \to 1$$, and conclude that $$L \to \tfrac w2$$.
- (c) Find the limit as α → −∞.
- (d) In the table of lesson 8.2, with w = 4, the average rate from 2 − b to 2 grew by about 2.3 whenever b became ten times smaller. Explain the number 2.3.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The factor $$\lvert \alpha - 2 \rvert$$ goes to 2 and is harmless. But it also stands in the base of the power, and there it moves together with α. Take the quotient as a whole. Let G(α) be the natural logarithm of $$\tfrac{w}{\lvert \alpha - 2 \rvert} + 1$$. It goes to $$G(0) = \ln(\tfrac w2 + 1)$$. The power is $$e^{\alpha G(\alpha)/2}$$, and

$$\frac{e^{\alpha G/2} - 1}{\alpha} = \frac{e^{\alpha G/2} - 1}{\alpha G/2} \cdot \frac{G}{2}$$

As α goes to 0, so does αG ⁄ 2, and the first factor has the known limit 1. So the product goes to $$\tfrac{G(0)}{2}$$, and times 2 that is G(0).

(b) The logarithm of the power is $$-\tfrac b2 \ln\left(\tfrac wb + 1\right)$$, of the form 0 · ∞. With $$t = \tfrac1b$$ it is $$-\tfrac{\ln(wt + 1)}{2t}$$, and the rates give $$-\tfrac{w}{2(wt + 1)} \to 0$$. So the power goes to 1. Now with α = 2 − b the exponent is $$1 - \tfrac b2$$, and

$$\begin{aligned} L &= \frac{b}{2 - b}\left(\left(\tfrac wb + 1\right)\left(\tfrac wb + 1\right)^{-b/2} - 1\right) \\[4pt] &= \frac{1}{2 - b}\left((w + b)\left(\tfrac wb + 1\right)^{-b/2} - b\right) \end{aligned}$$

which goes to $$\tfrac12(w \cdot 1 - 0) = \tfrac w2$$.

(c) Put $$m = \lvert \alpha - 2 \rvert$$, which goes to ∞. The factor in front goes to −1. The power has the form $$1^\infty$$, and its logarithm is

$$\begin{aligned} \frac\alpha2 \ln\left(1 + \frac wm\right) &= \frac{\alpha}{2m} \cdot m\ln\left(1 + \frac wm\right) \\[4pt] &\longrightarrow -\frac12 \cdot w \end{aligned}$$

So $$L \to -(e^{-w/2} - 1) = 1 - e^{-w/2}$$. An error of any size costs at most 1.

(d) In (b) the power is $$e^{-\frac b2 \ln(w/b + 1)}$$, which is about $$1 - \tfrac b2 \ln\tfrac wb$$ for small b. Put that in and keep the terms with b:

$$\begin{aligned} L &\approx \frac{w}{2 - b}\left(1 - \frac b2 \ln \frac wb\right) \\[4pt] &\approx \frac w2 + \frac{wb}{4} - \frac{wb}{4}\ln\frac wb \end{aligned}$$

The average rate from 2 − b to 2 is

$$\frac{L(2) - L(2 - b)}{b} \approx \frac w4\left(\ln \frac wb - 1\right)$$

For w = 4 that is $$\ln\tfrac4b - 1$$. If b becomes ten times smaller, it grows by ln 10 = 2.303. It never settles, so the loss has no slope with respect to α at the best-known place of its dial.

**Check.** For b = 0.001 the last formula gives 8.294 − 1 = 7.29, and the table of lesson 8.2 has 7.28. ✓

**Answer:** (a) $$\ln(\tfrac w2 + 1)$$. (b) $$\tfrac w2$$. (c) $$1 - e^{-w/2}$$. (d) It is ln 10, because the rate grows like $$\tfrac w4 \ln\tfrac1b$$.

</details>

**13.** The mean value theorem says that there is a place c between a and a + h with

$$f(a + h) - f(a) = h\,f'(c)$$

Write c = a + θh, so that θ says which part of the way c has gone. Lesson 9.14 insisted that c need not be the middle.

- (a) Find c and θ for f = ln x from 1 to 1 + h, for h = 0.1 and for h = 0.01. What do you suspect?
- (b) Prove it: if f″ is continuous and f″(a) is not 0, then θ goes to $$\tfrac12$$ as h goes to 0. (Subtract h f′(a) on both sides and divide by h².)
- (c) Where was "f″(a) is not 0" used? What happens for f = x³ from 0 to h?
- (d) An average speed is measured over a short time. As the speed of which moment should you note it down?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\ln(1 + h) = \tfrac hc$$, so $$c = \tfrac{h}{\ln(1 + h)}$$. For h = 0.1 that is $$\tfrac{0.1}{0.0953102} = 1.0492$$, so θ = 0.492. For h = 0.01 it is 1.0049917, so θ = 0.4992. It looks as if c goes to the middle.

(b) Subtract and divide:

$$\begin{aligned} & \frac{f(a + h) - f(a) - h f'(a)}{h^2} \\[4pt] &= \frac{f'(a + \theta h) - f'(a)}{h} \end{aligned}$$

*Left side.* The variable is h. The form is $$\tfrac00$$, and the rates are f′(a + h) − f′(a) and 2h. So the left side goes to

$$\lim_{h \to 0} \frac{f'(a + h) - f'(a)}{2h} = \frac{f''(a)}{2}$$

*Right side.* Multiply and divide by θ:

$$\theta \cdot \frac{f'(a + \theta h) - f'(a)}{\theta h}$$

θh goes to 0 with h, so the fraction goes to f″(a).

Both sides are equal. Divide by the fraction, which is not 0 for small h because its limit is not 0:

$$\theta \longrightarrow \frac{f''(a)/2}{f''(a)} = \frac12$$

(c) In the last division. For x³ the slope 3c² must be $$\tfrac{h^3}{h} = h^2$$, so $$c = \tfrac{h}{\sqrt 3}$$ and θ = 0.577 for every h. Here f″(0) = 0, and another number comes out.

(d) As the speed in the middle of the time. For a short stretch the average rate is the rate at the middle, up to an error that is small compared with h. Written down at the end of the stretch, every speed would be late by half a step. This is also why the symmetric quotient of lesson 9.1, with one step to each side, comes so much closer than the one-sided one.

**Check.** For x² the place is exactly the middle: $$\tfrac{(a + h)^2 - a^2}{h} = 2a + h = 2(a + \tfrac h2)$$. ✓

**Answer:** (a) θ = 0.492 and 0.4992. (c) θ = $$\tfrac{1}{\sqrt 3}$$. (d) The middle of the stretch.

</details>

## In a paper

Gonçalo M. Correia, Vlad Niculae and André F. T. Martins, "Adaptively Sparse Transformers", 2019. The quotations follow the second version of the preprint, of September 2019.

**The machine.** A network that reads text decides, for every word, how much attention to pay to each of the other words. The usual way to share out the attention is the softmax of lesson 4.2, which turns scores into positive shares with the sum 1. The authors do not like one thing about it: "it can never assign a weight of exactly zero". Every word gets a little, also the useless ones.

They use a family of rules with a dial α. For α = 1 it is the softmax. For α = 2 it gives exact zeros to words with low scores. In between it changes gradually. The new idea of the paper is that the network turns the dial itself, separately for each of its parts, while it learns. For this it needs a rate: how does the share p₁ of the first word change when α is turned?

**The formula with a hole.** Appendix C of the paper derives that rate. With the shares p₁, p₂ and so on that belong to the present α, it needs two more things. One is the entropy H of the shares, from Problem 7. The other is a second set of shares, which the paper calls "skewed":

$$\tilde p_1 = \frac{p_1^{\,2 - \alpha}}{p_1^{\,2 - \alpha} + p_2^{\,2 - \alpha} + \dots}$$

Then the rate is, as formula (31) of the paper has it,

$$\frac{dp_1}{d\alpha} = \frac{p_1 - \tilde p_1 - (\alpha - 1)\,K}{(\alpha - 1)^2}$$

$$\text{with } K = p_1 \ln p_1 + \tilde p_1 H$$

And at α = 1, at the softmax itself, where every network of this kind used to stand, it has no value. The paper says:

> When α → 1⁺, we have p̃(α) → p⋆, which leads to a 0/0 indetermination.
>
> To solve this indetermination, we will need to apply L'Hôpital's rule twice.

**Do it by hand.** Take two words with the shares 0.8 and 0.2. Then ln 0.8 = −0.223144, ln 0.2 = −1.609438, and H = 0.500402.

First a value near the hole, α = 1.1. The exponent 2 − α is 0.9:

$$\tilde p_1 = \frac{0.818052}{0.818052 + 0.234924} = 0.776895$$

The two parts of the formula, each divided by (α − 1)², are

$$\frac{0.8 - 0.776895}{0.01} = 2.3105$$

$$\frac{0.1 \cdot (-0.178515 + 0.388760)}{0.01} = 2.1025$$

and the rate is 2.3105 − 2.1025 = 0.2080.

Now the limit. With respect to α, the rate of $$p^{2 - \alpha}$$ is $$-p^{2 - \alpha}\ln p$$. The quotient rule and some patience give the first round, and after it the form is $$\tfrac00$$ again. The second round gives the paper's formula (38). Write M for the mean of the squared logarithms, with the shares as weights:

$$\frac{dp_1}{d\alpha} = \frac{p_1}{2}\bigl(M - (\ln p_1)^2\bigr)$$

For our two words M = 0.8 · 0.04979 + 0.2 · 2.59029 = 0.55789, and

$$\frac{dp_1}{d\alpha} = 0.4 \cdot (0.55789 - 0.04979) = 0.2032$$

The value 0.2080 at α = 1.1 was on its way there. Turn the dial from 1 to 1.1, and the first share grows by about 0.02. The larger share grows at the cost of the smaller one: attention becomes sharper.

**Is the result believable?** Two tests that need no calculus. The shares always have the sum 1, so all their rates together must be 0. Add up (38) over all words: $$\tfrac12(M \cdot 1 - M) = 0$$. ✓ And if all shares are equal, nothing should happen, because no word is ahead. Then every (ln p)² is M, and every rate is 0. ✓

**What moves, and what is held fixed?** The paper differentiates with respect to α as if p₁ and H were constants. But the shares belong to the present α. They move when α moves, and that is the very thing to be computed. Is the proof wrong?

It is not, and the reason is worth a minute. Hold the shares fixed at any numbers. For every such choice the formula goes to (38) with these numbers. But that alone is not enough, as Problem 6 (d) warned. With ε for α − 1, the quotient $$\tfrac{\varepsilon\,(p - 0.8)}{\varepsilon^2 + (p - 0.8)^2}$$ goes to 0 for every fixed p, and yet it is ½ all the way if p moves along with ε as p = 0.8 + ε. What saves the proof is that the formula settles *evenly*. Its distance from (38) is at most a multiple of α − 1, and one multiple serves for all shares near ours, because the next term is built from the logarithms of the shares, which stay bounded as long as no share comes near 0. So the distance goes to 0 also while the shares move. And the true shares settle as α goes to 1, so (38) settles with them. The numbers agree:

| α | 1.1 | 1.01 | 1.001 |
| --- | --- | --- | --- |
| shares held at 0.8 and 0.2 | 0.2080 | 0.2037 | 0.2033 |
| shares moving with α | 0.2208 | 0.2049 | 0.2034 |

Both rows go to 0.2032. The paper could have said it in one sentence.

**A slip to find.** Between the two rounds the paper splits the quotient into two parts, A and B. The first line of its formula (35) for A begins with the factor H and ends with the factor H. The second line is

$$A = \frac{H\,p_1 \ln p_1 + p_1 H^2}{2} = \frac{H\,p_1(\ln p_1 + H)}{2}$$

with one H in front of the bracket. In the limit the bracket of the first line, $$\ln p_1 - \sum \tilde p_j \ln p_j$$, goes to ln p₁ + H. So one of the two factors in the first line is too many. The second line and everything after it are right.

**What the paper does not say.** Its summary, formula (39), has two lines: the long formula "for α > 1" and the limit "for α = 1". Step 7 has taught you to be suspicious of that. Networks compute with about seven digits, not sixteen. Here is the long formula with seven digits, for our two words. (The program below makes the table.)

| α − 1 | exact | seven digits |
| --- | --- | --- |
| 0.1 | 0.2080 | 0.2080 |
| 0.01 | 0.2037 | 0.2038 |
| 0.001 | 0.2033 | 0.2017 |
| 0.0001 | 0.2032 | −1.0349 |
| 0.00001 | 0.2032 | −156.5781 |

Two numbers near 2,218 are subtracted at α − 1 = 0.0001, and what is left of seven digits is noise. At 0.00001 a program that uses the printed formula is told to turn the dial hard, in the wrong direction. (We tested the formula, and not the authors' own program, which may guard against this.) The limit is right at α = 1 and also useful near it. It should be used in a whole neighbourhood, up to about α = 1.01, and not at one point.

{% include figure.html name="lh-dial" caption="The rate of the first share against the distance from the hole, on a logarithmic scale. Exact values go quietly to 0.2032. With seven digits the long formula breaks out as soon as α is closer to 1 than about one thousandth." %}

**Work it.** An earlier paper by Ben Peters, Vlad Niculae and Martins, "Sparse Sequence-to-Sequence Models" of 2019, defines the family with a kind of entropy, for a share t:

$$\begin{aligned} h_\alpha(t) &= \frac{t - t^\alpha}{\alpha(\alpha - 1)} \quad\text{for } \alpha \neq 1 \\[4pt] h_1(t) &= -t\ln t \end{aligned}$$

It claims that the family is continuous at α = 1 for all t from 0 to 1, and proves it with the rule: "we are in an indeterminate case. We take the derivatives of f and g".

- (a) Carry the proof out.
- (b) Test it for t = 0.2 at α = 1.1.
- (c) For which t from 0 to 1 does the proof not work as it stands? Repair it.
- (d) How large is $$h_\alpha(t)$$ for α = 2, and what happens for α → ∞?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The variable is α. The top t − t^α has the rate −t^α ln t. The bottom α² − α has the rate 2α − 1. At α = 1 these are −t ln t and 1. So the limit is −t ln t.

(b) $$0.2^{1.1} = 0.170268$$, and

$$h_{1.1}(0.2) = \frac{0.029732}{0.11} = 0.2703$$

The limit is 0.2 · 1.609438 = 0.3219. At α = 1.01 the value is 0.3161, on the way.

(c) For t = 0 the logarithm does not exist, so neither does the rate. But there the top is 0 − 0 = 0 for every α > 1, so $$h_\alpha(0) = 0$$, and the limit is 0. It agrees with $$h_1$$ only if "0 · ln 0" is read as 0. That reading is a convention, and Step 4 gave the reason for it: t ln t goes to 0 as t goes to 0.

(d) For α = 2 it is $$\tfrac{t - t^2}{2}$$. For α → ∞ the top stays between 0 and 1 and the bottom passes every bound, so it goes to 0. That is no undecided form, and nothing needs to be differentiated.

**Check.** At t = 1 all of them are 0, as they should be: one certain word leaves no uncertainty. ✓

</details>

**Four things for a reader.**

- **"By continuity" and "in the limit" mark a hole.** Look for the setting, and work out the limit yourself. It takes two lines and shows you what the special case means.
- **Ask which letter moves.** In a formula with several letters, some of them may depend on the one that goes to its limit.
- **Test a derived formula with a sum and with a tie.** Rates of shares add up to 0, and equal things stay equal.
- **A formula in two lines, one for the general case and one for the special value, is right on paper.** In a program ask how many digits are left in the neighbourhood.

## In code

Optional. Nothing later depends on it.

The program goes to the hole of the nerve formula and compares three ways to compute the rate: the formula as printed, the straight line of Step 7, and a careful version. The careful version uses `expm1`, a function that is in every scientific library for exactly this purpose. It gives $$e^u - 1$$ with all its digits, because it never forms $$e^u$$.

```python
"""The opening rate of a nerve's gate, close to the hole at 10 millivolts."""
from math import exp, expm1


def plain(v):
    """The formula as it is printed: 0/0 at v = 10."""
    return 0.01 * (10 - v) / (exp((10 - v) / 10) - 1)


def careful(v):
    """expm1(u) is e^u - 1 without the lost digits. The limit fills the hole."""
    u = (10 - v) / 10
    return 0.1 if u == 0 else 0.1 * u / expm1(u)


def line(v):
    """Limit and slope at the hole, both from L'Hopital's rule."""
    u = (10 - v) / 10
    return 0.1 * (1 - u / 2)


def share(wrong, right):
    return abs(wrong - right) / right


if __name__ == "__main__":
    try:
        plain(10)
    except ZeroDivisionError as problem:
        print("plain(10):", problem)
    print("careful(10):", careful(10))
    print()
    print("distance   plain formula     wrong by   the line is wrong by")
    for k in range(0, 15, 2):
        v = 10 - 10.0 ** -k
        good = careful(v)
        print(f"{10.0 ** -k:8.0e}   {plain(v):.12f}   {share(plain(v), good):7.0e}"
              f"    {share(line(v), good):7.0e}")
    print()
    for v in (9.999999999999998, 10.000000000000002):
        print(f"plain({v!r}) = {plain(v):.3f}")
    print()
    for width in (1e-1, 1e-3, 1e-4, 1e-5, 1e-7):
        worst = 0
        for step in range(-5000, 5001):
            v = 10 + step * 1e-7 * (1 if step % 2 else 1000)
            u = abs(10 - v) / 10
            value = line(v) if u < width else plain(v)
            worst = max(worst, share(value, careful(v)))
        print(f"line for |u| below {width:.0e}: worst error {worst:.0e}")
```

```text
plain(10): float division by zero
careful(10): 0.1

distance   plain formula     wrong by   the line is wrong by
   1e+00   0.095083319448     1e-15      9e-04
   1e-02   0.099950008333     6e-14      8e-08
   1e-04   0.099999500002     7e-12      8e-12
   1e-06   0.099999994982     2e-10      8e-16
   1e-08   0.100000000000     5e-10      0e+00
   1e-10   0.100000000000     5e-12      0e+00
   1e-12   0.100088888889     9e-04      0e+00
   1e-14   0.096000000000     4e-02      0e+00

plain(9.999999999999998) = 0.080
plain(10.000000000000002) = 0.080

line for |u| below 1e-01: worst error 2e-04
line for |u| below 1e-03: worst error 8e-08
line for |u| below 1e-04: worst error 8e-10
line for |u| below 1e-05: worst error 1e-11
line for |u| below 1e-07: worst error 9e-10
```

Read the table from top to bottom. The straight line gains four digits in every line. The printed formula loses about two. Rounding is irregular, so now and then a line comes out better by luck, as the one for 10⁻¹⁰ does. The last block looks for the best place to change over, within half a millivolt of the hole. If the line is used for $$\lvert u \rvert$$ below 0.00001, the worst error is one part in 10¹¹. A wider zone lets the line be wrong, and a narrower one lets the formula be wrong.

Two lines in the middle are Chen's number and its neighbour on the other side. Both are 0.080.

**Your turn.** Write the long formula of the paper as a function that works with any number of digits, and make the table of the section above. Python computes with sixteen digits. To round a result to a 32-bit number, about seven digits, pack it with `struct` and unpack it again, after every single operation.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
from math import log
from struct import pack, unpack


def short(x):
    """Round to a 32-bit number, about seven digits."""
    return unpack("f", pack("f", x))[0]


def paper(p, a, r):
    """Formula (39) for the first of the weights p. r rounds every result."""
    a1 = r(r(a) - 1)
    p = [r(x) for x in p]
    h = [r(-x * r(log(x))) for x in p]
    q = [r(x ** r(1 - a1)) for x in p]
    q1 = r(q[0] / r(sum(q)))
    first = r(r(p[0] - q1) / r(a1 * a1))
    return r(first + r(r(h[0] - r(q1 * r(sum(h)))) / a1))


def limit(p):
    """The same at a = 1, by L'Hopital's rule applied twice."""
    mean = sum(x * log(x) ** 2 for x in p)
    return p[0] * (mean - log(p[0]) ** 2) / 2


weights = [0.8, 0.2]
print(f"limit at a = 1: {limit(weights):.4f}")
print("a - 1     16 digits      7 digits")
for k in range(1, 6):
    a = 1 + 10.0 ** -k
    print(f"{10.0 ** -k:.0e}  {paper(weights, a, float):10.4f}  "
          f"{paper(weights, a, short):12.4f}")
```

```text
limit at a = 1: 0.2032
a - 1     16 digits      7 digits
1e-01      0.2080        0.2080
1e-02      0.2037        0.2038
1e-03      0.2033        0.2017
1e-04      0.2032       -1.0349
1e-05      0.2032     -156.5781
```

With sixteen digits the formula is good down to a distance of a millionth or so. With seven it fails a thousand times earlier. The rounding error is divided by (α − 1)², so it grows a hundredfold for each line of the table.

</details>
