---
title: "Limits at Infinity and Infinite Limits"
description: "Infinity is not a number, and yet formulas say exact things about what happens far out and about values that pass every bound. You learn what a limit at infinity and an infinite limit mean, how to find them by dividing by the dominant term and by checking signs one side at a time, which calculations with the symbol ∞ are safe and which hide any answer you like, and how to find horizontal, vertical and slant asymptotes. On the way you find the speed at which a thrown body never comes back, count the ratings that a restaurant needs for five stars, see why a heat pump likes lukewarm water, and read what a paper on neural networks means by a temperature that approaches zero."
level: Intermediate
time: 150 min
math: true
prereqs:
  - /math/limits-and-continuity/computing-limits/
  - /math/functions/rational-functions/
  - /math/exponentials-and-logarithms/the-number-e/
next:
  - /math/limits-and-continuity/limits-of-sequences/
---

## The problem

Lesson 5.11 lifted a probe of 1 kg from the ground to the height h and found the energy that the lift takes. With the radius of the Earth, 6,371 km, and the weight of the kilogram on the ground, 9.81 N, the formula in megajoules is

$$W(h) = \frac{62.5\,h}{6371 + h} \qquad (h \text{ in kilometres})$$

Problem 7 of that lesson noticed that the cost comes close to 62.5 MJ as h grows. That is the energy in about two litres of petrol.

Now do not carry the kilogram. Throw it. Give it all its energy at the start, as speed, straight up, and leave the air aside. A body of 1 kg with the speed v has the energy $$\tfrac12 v^2$$. With v in kilometres per second that number is in megajoules, because 1 km/s is 1,000 m/s and $$\tfrac12 \cdot 1000^2$$ joules is half a megajoule. The body climbs until all of this energy is spent on the lift:

$$\frac{v^2}{2} = \frac{62.5\,h}{6371 + h}$$

Solve for h. Multiply both sides by $$2\,(6371 + h)$$ to get $$v^2\,(6371 + h) = 125\,h$$, collect the terms with h on one side, and divide:

$$h(v) = \frac{6371\,v^2}{125 - v^2}$$

| speed at the start | top of the flight | speed at the start | top of the flight |
| --- | --- | --- | --- |
| 2 km/s | 211 km | 11 km/s | 192,723 km |
| 5 km/s | 1,593 km | 11.1 km/s | 438,531 km |
| 8 km/s | 6,684 km | 11.15 km/s | 1,169,090 km |
| 10 km/s | 25,484 km | 11.17 km/s | 3,439,648 km |

"What goes up must come down", people say, and the left half of the table agrees. A faster throw turns round higher, and that seems to be all. On this view nothing ever gets away, and to go infinitely far you would need an infinite speed.

The right half tells a different story. From 10 to 11 km/s the top rises by 167,000 km. The next tenth of a kilometre per second adds 246,000 km, more than the first 11 km/s achieved together, and carries the kilogram past the distance of the Moon, 384,400 km. At $$v = \sqrt{125} = 11.18$$ km/s the bottom of the fraction is zero, and the formula gives no height at all. For 11.2 km/s it gives −1,816,314 km, a top that lies below the ground.

So what happens to a kilogram that is thrown at 11.18 km/s? "It reaches the height infinity" is not an answer. Infinity is not a height. It is not a number at all, and if you try to put it into W(h) you get "infinity over infinity", which means nothing. And yet both formulas plainly say something about very great heights. One says that the cost of going higher levels off at 62.5. The other says that the top of the flight runs away when the speed comes near 11.18.

There is a puzzle inside the first statement as well. The way out is endless, and the pull of the Earth fades with the height but is never zero. An endless way against a pull that is almost nothing: why is the cost not endless, and why is it not almost nothing?

{% include figure.html name="inf-work" caption="The energy to lift 1 kg to the height h. The straight line is the school formula, 9.81 megajoules for every 1,000 km. The true cost bends away from it and creeps towards a level." %}

**What exactly does a formula say about "infinitely far" and about "beyond every bound", when infinity is not a number that can be put in? And which calculations with the symbol ∞ can be trusted?**

## Building the idea

### Step 1: Far out, the values settle

Start with the cost of the lift and take the height further and further out.

| height h | W(h) in MJ | missing to 62.5 |
| --- | --- | --- |
| 400 km, the space station | 3.69 | 58.81 |
| 35,786 km, television satellites | 53.05 | 9.45 |
| 384,400 km, the Moon's distance | 61.48 | 1.02 |
| 1,500,000 km | 62.24 | 0.26 |
| 100,000,000 km | 62.496 | 0.004 |

No height gives 62.5, because $$\tfrac{h}{6371 + h}$$ is less than 1 for every h. But the gap in the last column can be made as small as you like, and once it is that small it stays that small for all greater heights. This is the same idea as in lesson 8.2, with one change. There the input came near a place. Here it moves far out.

We write

$$\lim_{x \to \infty} f(x) = L$$

and say that L is the **limit at infinity** of f, when f(x) is as near to L as you like for all x that are large enough. For the lift, $$\lim_{h \to \infty} W(h) = 62.5$$. In the same way $$\lim_{x \to -\infty} f(x) = L$$ speaks about all x far enough to the left on the number line.

Read $$x \to \infty$$ as "x grows beyond every bound". Nothing arrives anywhere, and the symbol ∞ is never put into the formula. The whole statement is about ordinary numbers: large inputs and the values that belong to them.

**The first fact.** $$\tfrac{1}{x}$$ goes to 0 as $$x \to \infty$$. If you want it within 0.001 of zero, every x above 1,000 will do, and for any other tolerance there is such a distance too. The same holds for $$\tfrac{1}{x^2}$$, for $$\tfrac{1}{\sqrt{x}}$$, and for any fixed number over any positive power of x. It also holds for $$x \to -\infty$$ wherever the power is defined.

**The method.** The limit laws of lesson 8.3 hold word for word when $$x \to a$$ is replaced by $$x \to \infty$$ or by $$x \to -\infty$$. (The section "Where the formula comes from" shows that this needs no new proof.) They need limits that are numbers, though, and in W(h) the top and the bottom both grow beyond every bound. So first divide the top and the bottom by the **dominant term** of the bottom, the term there that outgrows all the others. For W that term is h:

$$W(h) = \frac{62.5\,h}{6371 + h} = \frac{62.5}{\dfrac{6371}{h} + 1} \longrightarrow \frac{62.5}{0 + 1} = 62.5$$

After the division every piece has a number as its limit, the bottom's limit is not zero, and the quotient law does the rest.

Lesson 3.7 compared the degrees of the top and the bottom of a rational function and promised that Stage 8 would make its sentences exact. Here are its three cases again, each divided by the highest power of the bottom.

$$\begin{aligned} &\frac{2x^2 + 3x}{5x^2 - 1} = \frac{2 + \dfrac{3}{x}}{5 - \dfrac{1}{x^2}} \longrightarrow \frac{2}{5} \\[4pt] &\frac{3x + 1}{x^2 + 4} = \frac{\dfrac{3}{x} + \dfrac{1}{x^2}}{1 + \dfrac{4}{x^2}} \longrightarrow \frac{0}{1} = 0 \end{aligned}$$

$$\begin{aligned} &\frac{x^2 + 1}{x + 2} = \frac{x + \dfrac{1}{x}}{1 + \dfrac{2}{x}} \\[4pt] &\text{the top passes every bound,} \\[4pt] &\text{the bottom goes to 1} \end{aligned}$$

In the first the degrees are equal and the limit is the quotient of the leading numbers. In the second the bottom has the higher degree and the limit is 0. In the third the top has the higher degree, and no number is the limit. Step 2 gives that case a name.

When $$\lim_{x \to \infty} f(x) = L$$ or $$\lim_{x \to -\infty} f(x) = L$$, the line $$y = L$$ is a **horizontal asymptote** of the graph. The level 62.5 in the picture above is one.

The ceiling in the lab of Stage 1 was a limit at infinity too. A job of 100 units, 40 of which must run in order, takes $$40 + \tfrac{60}{N}$$ units on N processors. As $$N \to \infty$$ the time goes to 40, and the speedup $$\tfrac{100}{40 + 60/N}$$ goes to 2.5.

**How far is far enough?** A limit at infinity is a promise with a price list: for each tolerance, a distance. Reading the price is often the useful part. Split the lift as lesson 5.11 did:

$$W(h) = 62.5 - \frac{62.5 \cdot 6371}{6371 + h}$$

The second term is the gap, and as a share of 62.5 it is $$\tfrac{6371}{6371 + h}$$. It is below 1% when $$6371 + h > 637{,}100$$, so when $$h > 630{,}729$$ km. That is 99 times the radius of the Earth, and it is the last column in the table of the saturation curve in lesson 3.7. For a tenth of a percent the height must be 999 radii. Every further nine in "99.9%" costs ten times the distance.

Two things that the definition does **not** say.

It does not say that the level is never reached. The constant function $$f(x) = 5$$ has the limit 5 at infinity and equals it everywhere. And $$\tfrac{\sin x}{x}$$, which Step 3 shows to have the limit 0, crosses the level 0 again and again. "Never reaches it" is true of the lift, and it is no part of what a limit is.

It also says nothing about moderate inputs. A limit at infinity is a statement about the far end only, and many real systems never get that far. Example 2 meets one.

### Step 2: Near a place, the values pass every bound

Now the second formula. Come to the speed 11.18 from below, as the opening table does: the top of the flight is 192,723 km, then 438,531 km, then more than a million, then more than three million. These values do not settle. They do something just as definite: they pass every bound.

We write

$$\lim_{x \to a^-} f(x) = \infty$$

when f(x) is above any number you care to name, for all x near enough to a on its left. This is an **infinite limit**. With $$-\infty$$ in place of ∞ the values are below any number you name. With $$a^+$$ the inputs come from the right, and without a sign at the a the statement holds on both sides.

Be careful with the word "limit" here. In lesson 8.2 a limit was a number, and "no bound" was one of the three ways in which a limit fails. That has not changed. An infinite limit is that failure, reported with more detail: the values do not just misbehave, they all go up together. So for $$\tfrac{1}{x^2}$$ at 0, both "there is no limit" and "the limit is ∞" are correct, and the second says more. What you may not say is "the limit exists".

If at least one of the two one-sided limits at a is ∞ or −∞, the line $$x = a$$ is a **vertical asymptote** of the graph.

**A number over zero.** Lesson 8.3 left this case for now. Suppose that the top of a fraction has a limit that is a number other than 0 and the bottom has the limit 0. Then the quotient passes every bound in size, and only its sign is open. Three checks settle it.

1. The top: its limit is a number c that is not 0. Note its sign.
2. The bottom: find its sign just to the left of a, and just to the right of a. (If it changes sign again and again however near you come, as $$x \sin\tfrac{1}{x}$$ does at 0, there is no infinite limit on that side, only "no bound".)
3. On each side the sign of the quotient is the sign of c times the sign of the bottom there.

For $$\tfrac{1}{x - 2}$$ at 2, the top is 1. The bottom is positive to the right of 2 and negative to the left. So the limit from the right is ∞ and the limit from the left is −∞. For $$\tfrac{x + 1}{(x - 3)^2}$$ at 3, the top goes to 4 and the bottom is a square, positive on both sides. Both one-sided limits are ∞, and so $$\lim_{x \to 3} \tfrac{x + 1}{(x - 3)^2} = \infty$$.

For the throw, the top $$6371\,v^2$$ goes to $$6371 \cdot 125 = 796{,}375$$, a positive number. The bottom $$125 - v^2$$ is positive for speeds below 11.18 and negative above. So

$$\begin{aligned} &\lim_{v \to \sqrt{125}^{\,-}} h(v) = \infty \\[4pt] &\text{and}\quad \lim_{v \to \sqrt{125}^{\,+}} h(v) = -\infty \end{aligned}$$

If the top goes to 0 as well, the form is $$\tfrac{0}{0}$$ and you are back in lesson 8.3: factor first. The result may be a hole, as in Step 5 of lesson 3.7, or still an infinite limit, as for $$\tfrac{x - 2}{(x - 2)^2} = \tfrac{1}{x - 2}$$.

**What this says about the throw.** Name any height, as large as you like, even a light year. There is a speed below $$\sqrt{125}$$ km/s at which the kilogram turns round above it. (Here the root matters. The rounded value 11.18 is a little smaller, and the formula still gives it a top, at 105 million km.) That is the meaning of the limit from the left.

The limit says nothing about the speed 11.18 itself, because a limit never looks at the place. For that, go back to the energy. A kilogram with $$\tfrac12 v^2 \geq 62.5$$ carries at least as much energy as any lift costs, since $$W(h) < 62.5$$ for every h. So at every height it has some energy left over. It is still moving upwards there, and it never turns round. The speed $$\sqrt{125} = 11.18$$ km/s is called the **escape speed**. It is a perfectly finite speed, and so the answer to "can you throw something so hard that it never comes back" is yes. (For the real Earth add the air, the turning of the planet and the pull of the Sun and the Moon. The number 11.2 km/s that books give is this one.)

The negative heights beyond 11.18 are the formula's way of saying that the equation "all energy is spent at the height h" has no solution above the ground. And the limit from the right, −∞, is correct mathematics with no meaning for the flight. Which side of an asymptote your system lives on is something that you must know from outside the formula.

{% include figure.html name="inf-height" caption="The top of the flight against the speed at the start. Near 11.18 km/s the curve passes every height. To the right of the dashed line the flight has no top." %}

**Two pictures of one fact.** The speed that reaches exactly the height h is $$v(h) = \sqrt{2\,W(h)}$$, and it goes to $$\sqrt{125}$$ as $$h \to \infty$$: a horizontal asymptote. The function h(v) asks the same question backwards, so it is the inverse function, and lesson 3.5 showed that the graph of an inverse is the mirror image in the line $$y = x$$. The mirror turns a horizontal asymptote into a vertical one. This is worth remembering as a rule of thumb: whenever a result climbs towards a level that it never reaches, the cause must grow beyond every bound as the result comes near the level.

### Step 3: The building blocks, far out

For limits at a place, lesson 8.3 could say "limit equals value" for all the usual functions. Far out there is no value to take, so the behaviour of each building block must be known.

| function | as x → ∞ | as x → −∞ |
| --- | --- | --- |
| $$x^2,\ x^4,\ \dots$$ | ∞ | ∞ |
| $$x,\ x^3,\ \dots$$ | ∞ | −∞ |
| $$e^x$$ | ∞ | 0 |
| $$e^{-x}$$ | 0 | ∞ |
| $$\ln x$$ | ∞ | not defined there |
| $$\arctan x$$ | $$\tfrac{\pi}{2}$$ | $$-\tfrac{\pi}{2}$$ |
| $$\sin x,\ \cos x$$ | no limit | no limit |

Each entry has a short reason.

- $$e^x$$ is above the bound M as soon as $$x > \ln M$$, because the function rises and the logarithm undoes it. To the left, $$e^x = \tfrac{1}{e^{-x}}$$ is one over something that passes every bound.
- $$\ln x$$ is above M as soon as $$x > e^M$$. So it does pass every bound, but slowly: to get above 100, x must pass $$e^{100}$$, a number with 44 digits. At the other end of its domain, $$\lim_{x \to 0^+} \ln x = -\infty$$, and the y-axis is a vertical asymptote.
- $$\arctan x$$ is the angle between $$-\tfrac{\pi}{2}$$ and $$\tfrac{\pi}{2}$$ whose tangent is x (lesson 6.6). As the slope x grows beyond every bound, the angle closes in on a quarter turn and never gets there.
- $$\sin x$$ keeps visiting 1 and −1, however far out you go. This is the third way to fail from lesson 8.2, no rest.

A product can settle although one factor does not. For $$x > 0$$,

$$-\frac{1}{x} \leq \frac{\sin x}{x} \leq \frac{1}{x}$$

and both walls go to 0. The squeeze theorem of lesson 8.3 works at infinity as it does at a place, so $$\lim_{x \to \infty} \tfrac{\sin x}{x} = 0$$. It is "zero times bounded is zero" again.

{% include figure.html name="inf-blocks" caption="Six building blocks, far to the right. Two pass every bound, three settle at a level, and the sine does neither." %}

**Chains.** When one function sits inside another, ask the inside where it goes, and then ask the outside what it does there. Take $$e^{-1/\tau}$$ as $$\tau \to 0^+$$. The inside, $$-\tfrac{1}{\tau}$$, is a negative number over a positive zero, so it goes to −∞. The outside, $$e^u$$, goes to 0 as $$u \to -\infty$$. So the chain goes to 0. This is the renaming of lesson 8.3, with a new variable that is now allowed to run off to infinity.

The same formula can behave in two ways at one place. For $$e^{1/x}$$ at 0: from the right the inside goes to ∞ and the chain passes every bound. From the left the inside goes to −∞ and the chain goes quietly to 0. And $$\arctan\tfrac{1}{x}$$ goes to $$\tfrac{\pi}{2}$$ from the right and to $$-\tfrac{\pi}{2}$$ from the left: a jump, built from two functions that have none.

**Which term dominates depends on the end.** Take $$\tfrac{3e^x + 2}{e^x + 5}$$. Far to the right $$e^x$$ outgrows the constants, so divide by it:

$$\frac{3e^x + 2}{e^x + 5} = \frac{3 + 2e^{-x}}{1 + 5e^{-x}} \longrightarrow \frac{3}{1} = 3 \qquad (x \to \infty)$$

Far to the left $$e^x$$ goes to 0 and the constants are what is left. No division is needed: the limit is $$\tfrac{0 + 2}{0 + 5} = \tfrac{2}{5}$$.

### Step 4: Two ends, two answers

The last example had one limit on the right and another on the left. Functions with a root do the same, and there it is easy to miss. Take

$$f(x) = \frac{x}{\sqrt{x^2 + 1}}$$

Far to the right x is positive and $$x = \sqrt{x^2}$$. Put the x under the root:

$$f(x) = \sqrt{\frac{x^2}{x^2 + 1}} = \frac{1}{\sqrt{1 + \dfrac{1}{x^2}}} \longrightarrow 1 \qquad (x \to \infty)$$

Far to the left x is negative, and lesson 1.9 warned that the root of a square is the absolute value: $$\sqrt{x^2} = -x$$ there. So $$x = -\sqrt{x^2}$$, and the same steps give

$$f(x) = -\sqrt{\frac{x^2}{x^2 + 1}} \longrightarrow -1 \qquad (x \to -\infty)$$

A number confirms it: $$f(-1000) = -0.9999995$$. The graph has two horizontal asymptotes, one for each end.

{% include figure.html name="inf-two" caption="One formula, two horizontal asymptotes. Far to the right the values settle at 1 and far to the left at −1." %}

So the limit at −∞ is always a question of its own. Expect two answers when the formula holds a root, an absolute value, an exponential or an arctangent. A rational function is tamer: if it has a horizontal asymptote at one end, it has the same one at the other, because the division by the highest power does not care about the sign of x.

### Step 5: What may be computed with ∞, and what may not

People write lines like "∞ + ∞ = ∞". Such a line is shorthand for a statement about limits: if f and g both pass every bound, then so does their sum. It is not arithmetic, because ∞ is not a number. Some of these lines are true statements and safe to use.

| shorthand | what it says |
| --- | --- |
| ∞ + ∞ = ∞ | f → ∞ and g → ∞: then f + g → ∞ |
| ∞ + c = ∞ | f → ∞ and g → c: then f + g → ∞ |
| ∞ · ∞ = ∞ | f → ∞ and g → ∞: then f · g → ∞ |
| c · ∞ = ∞ for c > 0 | f → ∞ and g → c > 0: then f · g → ∞, and for c < 0 it is −∞ |
| c / ∞ = 0 | f → ∞ and g → c: then g / f → 0 |
| c / 0⁺ = ∞ for c > 0 | g → c > 0 and f → 0 through positive values: then g / f → ∞ |

Other lines are not statements at all, because the outcome depends on which functions stand behind the symbols: **∞ − ∞**, **0 · ∞** and **∞ / ∞**. Together with $$\tfrac{0}{0}$$ they are the indeterminate forms of lesson 8.3. (Lesson 8.5 adds one more, "1 to the power ∞".) Here is "∞ − ∞" five times, each as $$x \to \infty$$.

| difference | both parts | the difference goes to |
| --- | --- | --- |
| $$(x + 5) - x$$ | → ∞ | 5 |
| $$x^2 - x$$ | → ∞ | ∞ |
| $$x - x^2$$ | → ∞ | −∞ |
| $$\sqrt{x^2 + x} - x$$ | → ∞ | $$\tfrac12$$ |
| $$(x + \sin x) - x$$ | → ∞ | nothing |

The fourth line needs the partner of the root from lessons 1.9 and 8.3. Multiply and divide by $$\sqrt{x^2 + x} + x$$, and then divide the top and the bottom by x:

$$\begin{aligned} &\sqrt{x^2 + x} - x = \frac{(x^2 + x) - x^2}{\sqrt{x^2 + x} + x} \\[4pt] &\quad = \frac{x}{\sqrt{x^2 + x} + x} = \frac{1}{\sqrt{1 + \dfrac{1}{x}} + 1} \\[4pt] &\quad \longrightarrow \frac{1}{2} \end{aligned}$$

"0 · ∞" is no better: $$x \cdot \tfrac{1}{x}$$ goes to 1, $$x^2 \cdot \tfrac{1}{x}$$ passes every bound, and $$x \cdot \tfrac{1}{x^2}$$ goes to 0. The puzzle of the opening is of this kind. "An endless way times a pull that fades to nothing" has no value as a form. The answer 62.5 comes from how fast this particular pull fades, with the square of the distance from the centre of the Earth. A pull that faded only with the distance itself would make the cost endless.

Lesson 8.2 promised to show how wrong calculating with ∞ can go. Here are four calculations that people really write.

- "The difference $$\sqrt{x^2 + x} - x$$ goes to ∞ − ∞ = 0." It goes to $$\tfrac12$$.
- "The fraction $$\tfrac{2x + 1}{x}$$ goes to ∞ / ∞ = 1." It goes to 2.
- "The pull goes to 0, so the endless lift costs 0 · ∞ = 0." It costs 62.5 MJ.
- "The fraction $$\tfrac{1}{x}$$ at 0 is 1 / 0 = ∞." From the left it goes to −∞. The line in the table above asks for a bottom that stays positive.

Each of them used a limit law on limits that are not numbers, or treated ∞ as if it were one.

A machine does not protect you here. Type $$\sqrt{x^2 + x} - x$$ into a computer with 16 digits and go far out:

| x | 10⁴ | 10⁸ | 10¹² | 10¹⁶ | 10¹⁷ |
| --- | --- | --- | --- | --- | --- |
| the computer says | 0.4999875 | 0.5 | 0.5 | 2.0 | 0.0 |

The values settle on 0.5, and then they fall apart. Beside $$x^2 = 10^{34}$$ the 16 digits have no room left for x, so the machine subtracts two numbers that it holds as equal. It is the cancellation of lesson 8.3, and it makes the machine itself say "∞ − ∞ = 0". Lesson 8.2 said of a table near a place: not too near. For a table far out the rule is: not too far.

So here is a routine for every limit in which an ∞ appears.

1. Say which end or which side is asked for. The other one is a separate question.
2. Note what each piece does there: it goes to a number, to 0, to ∞, to −∞, or nowhere.
3. If the form is one of the safe lines, read off the answer. If not, rewrite first: divide by the dominant term, use the partner of a root, take a common denominator, factor, or rename.
4. For an infinite limit, find the sign on each side.
5. Test one input far out, but not too far, and ask how far is far enough for your purpose.

### Step 6: Asymptotes of every kind

An asymptote is a line that the graph comes closer and closer to. There are three kinds, and each is defined by a limit.

- **Horizontal**, $$y = L$$: the limit of f at ∞ or at −∞ is L.
- **Vertical**, $$x = a$$: a one-sided limit of f at a is ∞ or −∞.
- **Slant**, $$y = mx + b$$ with $$m \neq 0$$: the gap $$f(x) - (mx + b)$$ goes to 0 at ∞ or at −∞.

A **slant asymptote** appears when a function grows like a straight line. The simplest case is $$\tfrac{x^2 + 1}{x} = x + \tfrac{1}{x}$$. The gap to the line $$y = x$$ is $$\tfrac{1}{x}$$, which goes to 0. For any rational function whose top has a degree one higher than its bottom, the polynomial division of lesson 5.9 produces the line:

$$\frac{2x^2 + 3x - 1}{x - 1} = 2x + 5 + \frac{4}{x - 1}$$

The last term goes to 0 at both ends, so $$y = 2x + 5$$ is a slant asymptote. (Multiply back to check: $$(x - 1)(2x + 5) = 2x^2 + 3x - 5$$, and 4 more is the top.)

With a root, a tempting shortcut fails. Take $$f(x) = \sqrt{x^2 + 6x}$$. The argument goes: "For large x the 6x hardly matters beside the x², so f(x) is nearly $$\sqrt{x^2} = x$$, and the asymptote is $$y = x$$." Test it: $$f(1000) = \sqrt{1{,}006{,}000} = 1002.996$$. That is 3 above the line, and it stays so. With the partner of the root, the gap is

$$\begin{aligned} &\sqrt{x^2 + 6x} - x = \frac{6x}{\sqrt{x^2 + 6x} + x} \\[4pt] &\quad = \frac{6}{\sqrt{1 + \dfrac{6}{x}} + 1} \\[4pt] &\quad \longrightarrow 3 \end{aligned}$$

The gap must go to 0, and it goes to 3. So the curve runs alongside the line $$y = x$$ at a distance and the true asymptote is $$y = x + 3$$:

$$\begin{aligned} \sqrt{x^2 + 6x} - (x + 3) &= \frac{(x^2 + 6x) - (x + 3)^2}{\sqrt{x^2 + 6x} + x + 3} \\[4pt] &= \frac{-9}{\sqrt{x^2 + 6x} + x + 3} \longrightarrow 0 \end{aligned}$$

The shortcut dropped a term that is small compared with x² and then looked at a difference of two large, nearly equal things. That is "∞ − ∞" once more. **Dropping a small term is safe in a quotient and unsafe in a difference.** It is true that $$\tfrac{f(x)}{x}$$ goes to 1, and false that $$f(x) - x$$ goes to 0. Lesson 8.6 gives the first relation a symbol of its own.

On the left the same curve has another asymptote. It is defined for $$x \leq -6$$, and there $$x + 3$$ is negative while the root is positive, so the root is close to $$-(x + 3)$$. The line is $$y = -x - 3$$, and the proof is the same step with the other partner. You have met this curve: squaring $$y = \sqrt{x^2 + 6x}$$ gives $$(x + 3)^2 - y^2 = 9$$, a hyperbola of lesson 5.12, and these are its two asymptotes.

{% include figure.html name="inf-slant" caption="The curve of the root of x² + 6x with its two slant asymptotes. On each side the gap closes, and the curve never touches the line." %}

**May a graph cross its asymptote?** A horizontal or a slant one, yes, as often as it likes. $$\tfrac{\sin x}{x}$$ crosses its asymptote $$y = 0$$ at every multiple of π. What the definition demands is that the gap goes to 0 far out. A vertical asymptote is different: a rational function is not defined at the place, so its graph cannot be on the line. But a function in pieces can have a value there. Set $$g(x) = \tfrac{1}{x}$$ for $$x \neq 0$$ and $$g(0) = 0$$, and the graph has a point on its own vertical asymptote.

## Where the formula comes from

**Four sentences, one pattern.** Lesson 8.3 wrote the limit at a place as a sentence about tolerances. The limits of this lesson are the same sentence with one or both halves exchanged. "Near enough to a" becomes "far enough out", and "within any tolerance of L" becomes "above any bound".

| statement | someone names | you must find |
| --- | --- | --- |
| $$\lim_{x \to a} f(x) = L$$ | a tolerance | a nearness: within it, f(x) is within the tolerance of L |
| $$\lim_{x \to \infty} f(x) = L$$ | a tolerance | a distance: beyond it, f(x) is within the tolerance of L |
| $$\lim_{x \to a} f(x) = \infty$$ | a bound | a nearness: within it, f(x) is above the bound |
| $$\lim_{x \to \infty} f(x) = \infty$$ | a bound | a distance: beyond it, f(x) is above the bound |

In the first and third line the place a itself is left out, as always. Not one of the four sentences contains the symbol ∞. It appears only in the shorthand on the left.

**Why 1/x goes to 0.** Someone names a tolerance t. Take the distance $$\tfrac{1}{t}$$. For every $$x > \tfrac{1}{t}$$ we have $$0 < \tfrac{1}{x} < t$$. That is all.

**Why the limit laws need no new proof.** Set $$u = \tfrac{1}{x}$$. Then x is large and positive exactly when u is small and positive: "x is beyond the distance D" and "u is between 0 and $$\tfrac{1}{D}$$" are the same statement. So

$$\lim_{x \to \infty} f(x) = \lim_{u \to 0^+} f\!\left(\frac{1}{u}\right)$$

in the sense that both sides are the same sentence in two spellings. Every law that holds for a limit from the right at a place therefore holds at infinity: the sum, the product, the quotient and the squeeze. For the lift, $$h = \tfrac{1}{u}$$ gives

$$W = \frac{62.5 \cdot \dfrac{1}{u}}{6371 + \dfrac{1}{u}} = \frac{62.5}{6371\,u + 1}$$

which is a rational function of u that has a value at $$u = 0$$, namely 62.5. Dividing by the dominant term is this change of variable in disguise.

**The rule of the degrees.** Let the top be a polynomial with the leading term $$a\,x^n$$ and the bottom one with the leading term $$b\,x^m$$. Take the leading power out of each:

$$\frac{a\,x^n + \dots}{b\,x^m + \dots} = x^{\,n - m} \cdot \frac{a + (\text{terms with } \tfrac{1}{x},\ \tfrac{1}{x^2},\ \dots)}{b + (\text{terms with } \tfrac{1}{x},\ \tfrac{1}{x^2},\ \dots)}$$

The fraction on the right goes to $$\tfrac{a}{b}$$, a number that is not 0. Everything now depends on the power in front. If $$n = m$$, it is 1 and the limit is $$\tfrac{a}{b}$$. If $$n < m$$, it goes to 0, and 0 times a number is 0. If $$n > m$$, it passes every bound, and by the safe line "c · ∞" the quotient passes every bound in size. Its sign comes from $$\tfrac{a}{b}$$ and, at the left end, from whether $$n - m$$ is odd.

**One over large is small, and back.** Suppose $$f \to \infty$$. Someone names a tolerance t. Use $$\tfrac{1}{t}$$ as a bound: near enough, or far enough out, $$f > \tfrac{1}{t}$$, and then $$0 < \tfrac{1}{f} < t$$. So $$\tfrac{1}{f} \to 0$$.

Now the other way. Suppose $$f \to 0$$ **through positive values**. Someone names a bound M. Use $$\tfrac{1}{M}$$ as a tolerance: near enough, $$0 < f < \tfrac{1}{M}$$, and then $$\tfrac{1}{f} > M$$. So $$\tfrac{1}{f} \to \infty$$. Without the words in bold the step fails, because then $$\tfrac{1}{f}$$ is negative whenever f is. These two short proofs are all the truth that there is in "1/∞ = 0" and "1/0 = ∞".

**A safe line, proved.** Take "∞ + c = ∞": suppose $$f \to \infty$$ and $$g \to c$$. Someone names a bound M. Far enough out, g is within 1 of c, so $$g > c - 1$$. Also far enough out, $$f > M - c + 1$$, because that is a bound like any other. Go far enough for both. Then $$f + g > M$$. The pattern is that of the sum law in lesson 8.3: two demands, each met from some point on, and you go to the later point.

For "∞ − ∞" no such proof can be written. Knowing that f and g are both above any bound says nothing about which of them is ahead, or by how much. The table of Step 5 shows that every outcome occurs.

**Why the sine has no limit at infinity.** Suppose it had one, L. Take the tolerance $$\tfrac12$$. Beyond some distance, every value of the sine would be within $$\tfrac12$$ of L. But beyond every distance there is an x with $$\sin x = 1$$ and another with $$\sin x = -1$$. Then 1 and −1 would both be within $$\tfrac12$$ of L, and so within 1 of each other. They are 2 apart. So there is no such L. The values do not pass every bound either, since they stay between −1 and 1. The sine has neither kind of limit.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** A limit at infinity is a limit at $$0^+$$ after the change $$u = \tfrac{1}{x}$$, so nothing in lesson 8.3 has to be learned again. An infinite limit is the statement that one over the function goes to 0 with a fixed sign. And every ∞ in a calculation is shorthand for a sentence about bounds. When you are not sure whether a line with ∞ is allowed, write out the sentence and see whether you could prove it.
</div>

## Worked by hand

### Example 1: The last half star

**Asked.** A restaurant has 40 ratings with an average of 3.2 stars. A new owner retrains the kitchen. Suppose that from now on every guest gives 5 stars. The app shows the average rounded to one decimal place. Where is the average heading? After how many new ratings does the app show 4.5, and after how many 5.0?

**Plan.** Write the average as a function of the number n of new ratings. Find its limit by dividing by the dominant term. Then split off the limit, so that the gap stands alone, and solve "the gap is small enough" for n.

**Work.** The 40 old ratings hold $$40 \cdot 3.2 = 128$$ stars. After n new ones the average is

$$A(n) = \frac{128 + 5n}{40 + n} = \frac{\dfrac{128}{n} + 5}{\dfrac{40}{n} + 1} \longrightarrow \frac{0 + 5}{0 + 1} = 5$$

So the average is heading for 5. For the price, write the top as $$5\,(40 + n) - 72$$:

$$A(n) = 5 - \frac{72}{40 + n}$$

The 72 is the debt of the past: 40 ratings, each 1.8 stars short of five. New ratings never pay it off. They only spread it over more and more ratings.

The app shows 4.5 as soon as the average is 4.45 or more:

$$\begin{aligned} &\frac{72}{40 + n} \leq 0.55 \\[4pt] &\text{so}\quad 40 + n \geq \frac{72}{0.55} = 130.9 \\[4pt] &\text{so}\quad n \geq 91 \end{aligned}$$

It shows 5.0 as soon as the average is 4.95 or more:

$$\begin{aligned} &\frac{72}{40 + n} \leq 0.05 \\[4pt] &\text{so}\quad 40 + n \geq \frac{72}{0.05} = 1440 \\[4pt] &\text{so}\quad n \geq 1400 \end{aligned}$$

{% include figure.html name="inf-rating" caption="The average after n ratings of five stars. The gap to 5 is the old debt of 72 stars, spread over all the ratings." %}

**Close.** Check the edges. $$A(91) = \tfrac{583}{131} = 4.4504$$, shown as 4.5, and $$A(90) = \tfrac{578}{130} = 4.4462$$, shown as 4.4. $$A(1400) = \tfrac{7128}{1440} = 4.95$$. ✓

The average itself never reaches 5, because the gap is positive for every n. The display does reach it, since rounding forgives the last 0.05. Now read the price list. From 3.2 to a shown 4.5 takes 91 perfect ratings. The last half star takes 1,309 more. And the debt grows with the history: a restaurant with 400 old ratings at 3.2 owes 720 stars and needs $$\tfrac{720}{0.55} - 400 = 909.1$$, so 910 perfect ratings for a shown 4.5, and 14,000 for a shown 5.0. The limit says where the average is heading. The formula for the gap says what the journey costs.

**Answer:** The average tends to 5. The app shows 4.5 after 91 new ratings and 5.0 after 1,400.

### Example 2: Your move. A heat pump and two levels

A heat pump takes heat from the air outside and delivers it to the water of a heating system. Physics sets a ceiling on how much heat it can deliver for one unit of electricity:

$$C = \frac{T_h}{T_h - T_c}$$

Here $$T_h$$ is the temperature of the heating water and $$T_c$$ that of the outside air, both in kelvin, which is degrees Celsius plus 273.15. Take a winter day with 0 °C outside, and let θ be the temperature of the heating water in degrees Celsius. Then $$T_c = 273.15$$ and $$T_h = \theta + 273.15$$, so

$$C(\theta) = \frac{\theta + 273.15}{\theta}$$

**Asked.** (a) The ceiling for a floor heating that runs at 35 °C and for old radiators that need 55 °C. (b) What happens as $$\theta \to 0^+$$, and what it means. (c) What happens as $$\theta \to \infty$$, what it means, and how hot the water would have to be for the ceiling to be within 10% of that level. (d) Real machines reach about half the ceiling. A house needs 10,000 kWh of heat in a year. How much electricity is that at 35 °C and at 55 °C?

**Plan.** Put the numbers in for (a). For (b), check the top, the bottom and the sign. For (c), divide by the dominant term, then split off the limit to get the price list. For (d), halve the ceilings and divide.

Try each part before you open it.

<details class="check" markdown="1">
<summary>Part (a): the two ceilings</summary>

$$\begin{aligned} &C(35) = \frac{308.15}{35} = 8.80 \\[4pt] &C(55) = \frac{328.15}{55} = 5.97 \end{aligned}$$

At best, one unit of electricity delivers 8.8 units of heat to a floor heating and 6.0 units to the radiators.

</details>

<details class="check" markdown="1">
<summary>Part (b): the water barely warmer than the air</summary>

The top goes to 273.15, a positive number. The bottom goes to 0, and for $$\theta > 0$$ it is positive. So

$$\lim_{\theta \to 0^+} C(\theta) = \infty$$

and the line $$\theta = 0$$ is a vertical asymptote. In words: to lift heat by a very small step in temperature costs almost no work for each unit of heat. No heating runs there, because water that is as cold as the air outside heats no house. But the asymptote explains the rule that every installer knows: run the water as cool as the house allows.

From the other side, $$\theta \to 0^-$$, the formula goes to −∞. There the water is colder than the air and the machine is not heating anything. That side has no meaning for the question.

</details>

<details class="check" markdown="1">
<summary>Part (c): very hot water</summary>

Divide the top and the bottom by θ, or simply split the fraction:

$$C(\theta) = 1 + \frac{273.15}{\theta} \longrightarrow 1 \qquad (\theta \to \infty)$$

The level 1 is a horizontal asymptote. It means that for very hot water nearly all the delivered heat is the electricity itself, as in a plain electric heater, which delivers exactly one unit for one unit.

The ceiling is within 10% of 1 when $$\tfrac{273.15}{\theta} < 0.1$$, so when $$\theta > 2731.5$$ °C. No heating system comes anywhere near. In the range that matters, from 30 to 70 °C, the ceiling falls from 10.1 to 4.9, and the horizontal asymptote says nothing useful about it.

</details>

<details class="check" markdown="1">
<summary>Part (d): the electricity bill</summary>

Half of the ceilings is 4.40 at 35 °C and 2.98 at 55 °C. So the house needs

$$\begin{aligned} &\frac{10{,}000}{4.40} = 2273 \text{ kWh} \\[4pt] &\text{or}\quad \frac{10{,}000}{2.98} = 3356 \text{ kWh} \end{aligned}$$

of electricity. The cooler water saves 1,083 kWh a year, which is 32%.

</details>

{% include figure.html name="inf-pump" caption="The ceiling for a heat pump at 0 °C outside. Near the left edge it passes every bound. Far to the right it would settle at 1, at temperatures that no heating system uses." %}

**Close.** A check on (a) with the split form of (c): $$1 + \tfrac{273.15}{35} = 1 + 7.80 = 8.80$$. ✓ This function has two asymptotes, and they are not equally interesting. The system lives near the vertical one, and that one drives the engineering. The horizontal one lies beyond 2,700 °C and is never visited. Finding an asymptote is half the work. The other half is to ask where your inputs are.

**Answer:** (a) 8.80 and 5.97. (b) The ceiling passes every bound, a vertical asymptote at θ = 0. (c) It tends to 1, the plain electric heater, and it is within 10% of 1 only above 2,731.5 °C. (d) About 2,273 kWh against 3,356 kWh.

### Example 3: Off the usual path. The horn, long before and long after

**Asked.** Lesson 8.2 gave the pitch of a train's horn at a microphone d metres beside the track, t seconds after the train has passed:

$$\begin{aligned} &f(t) = \frac{700 \cdot 343}{343 + 25\,s(t)} \\[4pt] &\text{with}\quad s(t) = \frac{25t}{\sqrt{d^2 + (25t)^2}} \end{aligned}$$

Take the microphone 10 m beside the track. Which pitch does it hear long before the train arrives, and which long after? That is, find the limits of f as $$t \to -\infty$$ and as $$t \to \infty$$.

**Plan.** Find the limits of s(t) by dividing by the dominant term, 25t. Then put them into f, which is a quotient whose bottom stays away from zero.

**The wrong turn.** Divide the top and the bottom of s by 25t, and take the 25t under the root as its square:

$$s(t) = \frac{1}{\sqrt{\dfrac{100}{(25t)^2} + 1}} \longrightarrow \frac{1}{\sqrt{0 + 1}} = 1$$

Nothing in this line depends on the sign of t, so it seems to hold at both ends. Then the pitch tends to $$\tfrac{700 \cdot 343}{343 + 25} = 652.4$$ Hz long before and long after.

Two things should stop you. Everyone knows that a horn sounds higher while it comes closer, and this result has it lower than its true 700 Hz at both ends. And the formula for s itself disagrees: for negative t its top is negative and its bottom is positive, so s is negative there and cannot be heading for 1.

The mistake is the step of Step 4. "Take 25t under the root as its square" uses $$25t = \sqrt{(25t)^2}$$, and that is true only when t is not negative. For negative t it is $$25t = -\sqrt{(25t)^2}$$.

**Work.** For $$t > 0$$ the line above is correct: $$s(t) \to 1$$ as $$t \to \infty$$. For $$t < 0$$ the minus sign stays in front:

$$s(t) = -\frac{1}{\sqrt{\dfrac{100}{(25t)^2} + 1}} \longrightarrow -1 \qquad (t \to -\infty)$$

In both cases the bottom of f tends to a number that is not 0, so the quotient law gives

$$\begin{aligned} &\lim_{t \to -\infty} f(t) = \frac{700 \cdot 343}{343 - 25} = 755.0 \\[4pt] &\lim_{t \to \infty} f(t) = \frac{700 \cdot 343}{343 + 25} = 652.4 \end{aligned}$$

Here is the pitch in hertz at some moments, with t in seconds.

| t in s | −100 | −10 | −3 | −1 | 0 | 1 | 3 | 10 | 100 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Hz | 755.03 | 754.98 | 754.51 | 750.81 | 700 | 655.63 | 652.83 | 652.48 | 652.45 |

{% include figure.html name="inf-horn" caption="The pitch at a microphone 10 m beside the track. Long before the passing it settles at one level and long after at another." %}

**Close.** The two limits are old friends. They are the two pitches that the microphone between the rails heard in lesson 8.2, at every moment before and at every moment after. That makes sense: when the train is far away, 10 m to the side are nothing against the distance along the track, and the train comes almost straight at the microphone or runs almost straight away from it. The jump of the idealised microphone has come back as the difference between two horizontal asymptotes.

How far is far enough? One second after the passing, the pitch is still 3.2 Hz above its final value. After three seconds it is 0.4 Hz above.

*How to notice the wrong turn:* put one negative number into the original formula. $$s(-100)$$ is negative on sight. Whenever you move a variable into or out of a root, and the limit is at −∞, the sign has to go with it.

**Answer:** 755.0 Hz long before and 652.4 Hz long after.

## What people get wrong

- **Calculating with ∞ as if it were a number.** "∞ − ∞ = 0", "∞ / ∞ = 1" and "0 · ∞ = 0" have all been written with confidence, and each can hide any answer. *How to notice:* you wrote the symbol ∞ next to a minus sign, under a fraction bar or beside a zero. Go back to the functions and rewrite them first.
- **"One over zero is infinity."** It is a statement about one side at a time, and it needs the sign of the bottom. $$\tfrac{1}{x}$$ at 0 goes to ∞ from the right and to −∞ from the left. *How to notice:* your answer has no sentence about left and right.
- **Assuming that the left end copies the right end.** With a root, an absolute value, an exponential or an arctangent the two ends can differ, and $$\sqrt{x^2}$$ is −x for negative x. *How to notice:* you tested no negative input. Put in −1000.
- **Dropping a small term inside a difference.** $$\sqrt{x^2 + 6x}$$ is "nearly x", and still it stays 3 away from x. *How to notice:* after the dropping, two large and nearly equal things are subtracted or compared. Test with x = 1000.
- **Adding "and never reaches it" to the definition.** A limit at infinity asks that the values stay near L far out. They may equal L or cross it. In the same way a graph may cross a horizontal or a slant asymptote. *How to notice:* test your sentence on the constant function 5 and on $$\tfrac{\sin x}{x}$$.
- **Reading a limit from the shape.** "It rises all the time, so it passes every bound": the cost of the lift rises all the time and stays below 62.5. "It tends to a level, so it gets flat" and "it gets flatter and flatter, so it tends to a level" are both wrong too, and Problem 12 shows it. *How to notice:* the word "so" between a statement about direction or steepness and a statement about a limit.
- **Going too far out with a machine.** Beyond a certain size the digits run out, and the computer subtracts numbers that it holds as equal. *How to notice:* the values in your table settle and then switch to 0 or to a round number. Believe the algebra.
- **Calling an infinite limit a limit that exists**, and then using a limit law on it. The laws of lesson 8.3 need limits that are numbers. *How to notice:* a law is applied in a line where one of the limits is ∞.
- **Trusting an asymptote where the model does not hold, or caring about one that the system never visits.** The throw has no meaning to the right of 11.18 km/s, and the heat pump never sees its level 1. *How to notice:* ask which inputs really occur, and whether the formula was made for them.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Find the limits.

- (a) $$\lim_{x \to \infty} \dfrac{4x^2 - 3x}{2x^2 + 7}$$
- (b) $$\lim_{x \to -\infty} \dfrac{5x + 1}{x^2 - 4}$$
- (c) $$\lim_{x \to \infty} \dfrac{2x - 1}{\sqrt{x^2 + 3}}$$
- (d) $$\lim_{x \to -\infty} \dfrac{2x - 1}{\sqrt{x^2 + 3}}$$
- (e) $$\lim_{x \to \infty} \dfrac{5e^x + 2}{e^x + 4}$$
- (f) $$\lim_{x \to -\infty} \dfrac{5e^x + 2}{e^x + 4}$$
- (g) $$\lim_{x \to \infty} \left(\sqrt{x^2 + 4x} - x\right)$$
- (h) $$\lim_{x \to \infty} \dfrac{\cos x}{\sqrt{x}}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Divide the top and the bottom by x²: $$\dfrac{4 - \frac{3}{x}}{2 + \frac{7}{x^2}} \to \dfrac{4}{2} = 2$$.

(b) Divide by x² again: $$\dfrac{\frac{5}{x} + \frac{1}{x^2}}{1 - \frac{4}{x^2}} \to \dfrac{0}{1} = 0$$.

(c) Here x is positive, so $$x = \sqrt{x^2}$$. Divide the top by x and the root by $$\sqrt{x^2}$$: $$\dfrac{2 - \frac{1}{x}}{\sqrt{1 + \frac{3}{x^2}}} \to 2$$.

(d) Now x is negative, so $$x = -\sqrt{x^2}$$. Dividing the bottom by x leaves a minus sign in front of the root: $$\dfrac{2 - \frac{1}{x}}{-\sqrt{1 + \frac{3}{x^2}}} \to -2$$.

(e) The dominant term is $$e^x$$: $$\dfrac{5 + 2e^{-x}}{1 + 4e^{-x}} \to 5$$.

(f) At this end $$e^x \to 0$$, so the limit is $$\dfrac{0 + 2}{0 + 4} = \dfrac12$$.

(g) The form is ∞ − ∞. With the partner of the root, $$\dfrac{4x}{\sqrt{x^2 + 4x} + x} = \dfrac{4}{\sqrt{1 + \frac{4}{x}} + 1} \to \dfrac{4}{2} = 2$$.

(h) The cosine stays between −1 and 1, so $$-\dfrac{1}{\sqrt{x}} \leq \dfrac{\cos x}{\sqrt{x}} \leq \dfrac{1}{\sqrt{x}}$$. Both walls go to 0, and the squeeze theorem gives 0.

**Check.** At $$x = 100$$ the values are (a) 1.984, (c) 1.990, (g) 1.980, and at $$x = -100$$ (d) gives −2.010. For (f), $$x = -20$$ gives 0.5000.

**Answer:** (a) 2. (b) 0. (c) 2. (d) −2. (e) 5. (f) $$\tfrac12$$. (g) 2. (h) 0.

</details>

**2.** For each function, find the limit from the left and the limit from the right at the place that is named. Say whether the graph has a vertical asymptote there.

- (a) $$\dfrac{x + 1}{x - 3}$$ at 3
- (b) $$\dfrac{5}{(x + 2)^2}$$ at −2
- (c) $$\dfrac{x^2 - 4}{(x - 2)^2}$$ at 2
- (d) $$\dfrac{x^2 - 4}{x - 2}$$ at 2
- (e) $$e^{1/x}$$ at 0
- (f) $$\dfrac{1}{x} - \dfrac{1}{x^2}$$ at 0
- (g) $$\tan x$$ at $$\tfrac{\pi}{2}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The top goes to 4. The bottom is negative on the left of 3 and positive on the right. From the left −∞, from the right ∞. An asymptote.

(b) The top is 5 and the bottom is a square, positive on both sides. Both limits are ∞. An asymptote.

(c) The form is $$\tfrac00$$, so factor first: for $$x \neq 2$$ the fraction is $$\dfrac{(x - 2)(x + 2)}{(x - 2)^2} = \dfrac{x + 2}{x - 2}$$. Now the top goes to 4 and the bottom changes sign. From the left −∞, from the right ∞. An asymptote.

(d) Again $$\tfrac00$$, and for $$x \neq 2$$ the fraction is $$x + 2$$. Both limits are 4. The graph has a hole at (2, 4) and no asymptote.

(e) From the right the inside $$\tfrac{1}{x}$$ goes to ∞, and so does the chain. From the left the inside goes to −∞ and the chain goes to 0. One infinite one-sided limit is enough: an asymptote.

(f) From the right this is ∞ − ∞, which decides nothing. Take a common denominator: $$\dfrac{x - 1}{x^2}$$. The top goes to −1 and the bottom is positive on both sides. Both limits are −∞. An asymptote.

(g) $$\tan x = \dfrac{\sin x}{\cos x}$$. The top goes to 1. The cosine is positive just below $$\tfrac{\pi}{2}$$ and negative just above. From the left ∞, from the right −∞. An asymptote.

**Check.** (a) at 2.99 and 3.01: $$\tfrac{3.99}{-0.01} = -399$$ and $$\tfrac{4.01}{0.01} = 401$$. (e) $$e^{10} = 22{,}026$$ and $$e^{-10} = 0.000045$$. (f) at 0.01: $$100 - 10{,}000 = -9900$$, and at −0.01: $$-100 - 10{,}000 = -10{,}100$$.

**Answer:** (a) −∞ and ∞. (b) ∞ and ∞. (c) −∞ and ∞. (d) 4 and 4, a hole. (e) 0 and ∞. (f) −∞ and −∞. (g) ∞ and −∞. All but (d) have a vertical asymptote.

</details>

**3.** As $$x \to \infty$$, the functions f and g go to ∞, the function k goes to 0 through positive values, and the function c goes to 3. For each expression, give its limit, or say that it cannot be decided from this information. In that case give two choices of the functions that lead to different results.

- (a) $$f + g$$
- (b) $$f - g$$
- (c) $$f \cdot k$$
- (d) $$\dfrac{c}{f}$$
- (e) $$\dfrac{f}{g}$$
- (f) $$c - f$$
- (g) $$\dfrac{k}{f}$$
- (h) $$\dfrac{f}{k}$$
- (i) $$c \cdot k$$
- (j) $$\dfrac{f + c}{f}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) ∞. Both are above any bound, and so is the sum.

(b) Cannot be decided. With $$f = x + 5$$ and $$g = x$$ the difference goes to 5. With $$f = 2x$$ and $$g = x$$ it goes to ∞.

(c) Cannot be decided. With $$f = x$$ and $$k = \tfrac{1}{x}$$ the product goes to 1. With $$f = x^2$$ and $$k = \tfrac{1}{x}$$ it goes to ∞.

(d) 0. A number over something that passes every bound.

(e) Cannot be decided. $$\tfrac{2x}{x}$$ goes to 2, and $$\tfrac{x^2}{x}$$ goes to ∞.

(f) −∞. This is "c − ∞", and only one of the two parts is unbounded.

(g) 0. It is $$k \cdot \tfrac{1}{f}$$, and both factors go to 0. A zero and an ∞ appear, but not in a dangerous position.

(h) ∞. It is $$f \cdot \tfrac{1}{k}$$, and $$\tfrac{1}{k}$$ goes to ∞ because k goes to 0 through positive values. Both factors pass every bound.

(i) 0. Both limits are numbers, and the product law gives $$3 \cdot 0$$.

(j) 1. The form is ∞ / ∞, but this one can be rewritten whatever f is: $$\dfrac{f + c}{f} = 1 + \dfrac{c}{f}$$, and by (d) the second part goes to 0.

**Check.** Try $$f = x^2$$, $$g = x$$, $$k = \tfrac{1}{x}$$, $$c = 3$$ at $$x = 1000$$: (d) 0.000003, (g) 0.000000001, (h) 1,000,000,000, (j) 1.000003.

**Answer:** (a) ∞. (b) Cannot be decided. (c) Cannot be decided. (d) 0. (e) Cannot be decided. (f) −∞. (g) 0. (h) ∞. (i) 0. (j) 1.

</details>

**4.** True or false? Give a reason or an example each time.

- (a) A graph can cross its horizontal asymptote.
- (b) A function can have three horizontal asymptotes.
- (c) A function can have infinitely many vertical asymptotes.
- (d) If the line $$x = 2$$ is a vertical asymptote of f, then f has no value at 2.
- (e) If the bottom of a rational function is 0 at 1, then $$x = 1$$ is a vertical asymptote.
- (f) If $$\lim_{x \to \infty} f(x) = 5$$, then f(x) is between 4.9 and 5.1 for all x that are large enough.
- (g) If $$\lim_{x \to \infty} f(x) = 5$$, then f(x) is below 5 for all x that are large enough.
- (h) A function that rises on the whole number line can have two horizontal asymptotes.
- (i) A rational function can have the asymptote $$y = 1$$ on the right and $$y = -1$$ on the left.
- (j) If f(x) goes to ∞ as $$x \to \infty$$, then its graph has no horizontal asymptote.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) True. $$\tfrac{\sin x}{x}$$ crosses $$y = 0$$ at every multiple of π.

(b) False. A horizontal asymptote belongs to the limit at ∞ or to the limit at −∞, and a limit, if there is one, is a single number. (Lesson 8.2 proved that at a place, and the same proof works far out.) So there are at most two.

(c) True. The tangent has one at every odd multiple of $$\tfrac{\pi}{2}$$.

(d) False. Take $$f(x) = \tfrac{1}{x - 2}$$ for $$x \neq 2$$ and $$f(2) = 7$$. The limits at 2 do not look at the value there.

(e) False. $$\tfrac{x^2 - 1}{x - 1}$$ equals $$x + 1$$ away from 1. It has a hole at (1, 2).

(f) True. This is the definition with the tolerance 0.1.

(g) False. $$5 + \tfrac{1}{x}$$ comes down to 5 from above, and $$5 + \tfrac{\sin x}{x}$$ is above and below in turns.

(h) True. The arctangent rises everywhere and has the asymptotes $$y = \tfrac{\pi}{2}$$ and $$y = -\tfrac{\pi}{2}$$.

(i) False. If a rational function has a number as its limit at one end, the top's degree is at most the bottom's, and the division by the highest power gives the same number at the other end.

(j) False. The left end is a separate question. $$e^x$$ goes to ∞ on the right and has the asymptote $$y = 0$$ on the left.

**Check.** Count the possible horizontal asymptotes in (b), (h) and (i): never more than one for each end.

**Answer:** True: (a), (c), (f), (h). False: (b), (d), (e), (g), (i), (j).

</details>

### In the wild

**5.** A hash table keeps its records in m slots. To look up a key, the program computes a starting slot from the key and walks on from there, slot by slot and round the end of the table to its beginning, until it finds the key or an empty slot. An empty slot means that the key is not in the table. Let α be the share of the slots that are filled. For a large table, a search for a key that is not there inspects on average

$$U(\alpha) = \frac12\left(1 + \frac{1}{(1 - \alpha)^2}\right)$$

slots. (The result is Donald Knuth's, from the 1960s.)

- (a) Find U for α = 0.5, 0.75, 0.9 and 0.99.
- (b) Find the limits of U as $$\alpha \to 0^+$$ and as $$\alpha \to 1^-$$. Say what each one means.
- (c) A library wants such a search to inspect at most 10 slots on average. Up to which α may the table fill before it has to be enlarged?
- (d) A table with 1,000 slots holds 999 records. What does the formula say? Why can that not be right? What does the search really do, and how many slots does it inspect on average?
- (e) And if all 1,000 slots are filled?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$U(0.5) = \tfrac12\,(1 + 4) = 2.5$$. $$U(0.75) = \tfrac12\,(1 + 16) = 8.5$$. $$U(0.9) = \tfrac12\,(1 + 100) = 50.5$$. $$U(0.99) = \tfrac12\,(1 + 10{,}000) = 5000.5$$.

(b) As $$\alpha \to 0^+$$, the bottom goes to 1 and U goes to $$\tfrac12\,(1 + 1) = 1$$. In a nearly empty table the first slot is almost always empty, and one look is enough. As $$\alpha \to 1^-$$, the bottom $$(1 - \alpha)^2$$ goes to 0 through positive values, so the fraction and U go to ∞. The line $$\alpha = 1$$ is a vertical asymptote. Only its left side means anything, since a table cannot be more than full.

(c) $$\tfrac12\left(1 + \tfrac{1}{(1 - \alpha)^2}\right) \leq 10$$ means $$\tfrac{1}{(1 - \alpha)^2} \leq 19$$, so $$1 - \alpha \geq \tfrac{1}{\sqrt{19}} = 0.2294$$ and $$\alpha \leq 0.7706$$. The table may be about 77% full. Libraries do enlarge their tables well before they are full, and the asymptote is the reason.

(d) With $$\alpha = 0.999$$ the formula says $$\tfrac12\,(1 + 1{,}000{,}000) = 500{,}000.5$$ slots. The table has only 1,000, and no search can inspect more slots than there are.

What really happens: the search walks from its starting slot to the one empty slot. Nothing in the method prefers one slot to another, so the empty slot is equally likely to be 0, 1, 2 and so on up to 999 steps ahead. The search inspects between 1 and 1,000 slots, on average $$\tfrac{1 + 1000}{2} = 500.5$$. The formula is wrong by a factor of a thousand.

The reason is in the words "for a large table". The formula is itself a limit: it describes a table that grows beyond every size while α is held fixed. Near α = 1 it counts on runs of filled slots that are longer than this table. Two limits are in play here, the size and the fill, and the formula takes the size first. For a table of 1,000 slots it must fail at the latest where it predicts more than 1,000 inspections: $$\tfrac{1}{(1 - \alpha)^2} > 1999$$, so $$1 - \alpha < 0.0224$$, which is fewer than 23 empty slots.

(e) Then there is no empty slot, and a search for a missing key never meets its stop sign. A careless program walks round the table for ever. That is what the ∞ of (b) looks like in practice: a program that hangs. A careful program counts its steps and stops after 1,000.

**Check.** For (c): $$0.2294^2 = 0.05262$$ and $$\tfrac{1}{0.05262} = 19.0$$, so $$U = \tfrac12 \cdot 20.0 = 10.0$$. ✓ For (a), the values rise ever faster as α comes near 1, as an asymptote demands.

**Answer:** (a) 2.5, 8.5, 50.5 and 5,000.5 slots. (b) 1 and ∞. (c) Up to about 77%. (d) The formula says 500,000.5, and the truth is 500.5: the formula holds for large tables with α not too close to 1. (e) The search never ends unless the program counts its steps.

</details>

**6.** A space probe sends data to the Earth. Its signal arrives with the power S, and the receiver adds noise with the power N₀ for each hertz of bandwidth that it listens to. A formula of Claude Shannon from 1949, from the paper that lesson 6.4 read, gives the greatest rate at which data can be sent without errors over a bandwidth of B hertz:

$$\begin{aligned} &C(B) = B \log_2\!\left(1 + \frac{a}{B}\right) \text{ bits per second,} \\[4pt] &\text{with}\quad a = \frac{S}{N_0} \end{aligned}$$

For a weak signal take $$a = 1000$$ Hz. The engineers can make B as large as they like.

- (a) Find C for B = 100, 1,000, 10,000, 100,000 and 1,000,000 Hz.
- (b) Which form does C have as $$B \to \infty$$? What would "0 · ∞ = ∞" predict, and what "0 · ∞ = 0"?
- (c) Rename $$u = \tfrac{a}{B}$$ and write C with u. Which form is it now, and where does u go?
- (d) Lesson 8.3 showed in its paper section that $$\tfrac{\ln(1 + u)}{u} \to 1$$ as $$u \to 0$$. Use it to find the limit of C.
- (e) Say in two sentences what the result means for the engineers.

<details class="check" markdown="1">
<summary>Solution</summary>

(a)

| B in Hz | 100 | 1,000 | 10,000 | 100,000 | 1,000,000 |
| --- | --- | --- | --- | --- | --- |
| $$\log_2\left(1 + \tfrac{a}{B}\right)$$ | 3.4594 | 1 | 0.137504 | 0.014355 | 0.001442 |
| C in bits per second | 345.9 | 1,000 | 1,375.0 | 1,435.5 | 1,442.0 |

(b) B goes to ∞. The inside of the logarithm goes to 1, so the logarithm goes to 0. The form is ∞ · 0. One camp says that unlimited bandwidth gives an unlimited rate. The other says that each hertz carries next to nothing, so in the end nothing arrives. The table says that both are wrong: the rate levels off near 1,442.

(c) $$B = \tfrac{a}{u}$$, so

$$C = \frac{a}{u}\,\log_2(1 + u) = a \cdot \frac{\log_2(1 + u)}{u}$$

As $$B \to \infty$$, u goes to 0 from the right, and the form is $$\tfrac00$$.

(d) By the change of base of lesson 4.4, $$\log_2(1 + u) = \tfrac{\ln(1 + u)}{\ln 2}$$. So

$$\begin{aligned} &C = \frac{a}{\ln 2} \cdot \frac{\ln(1 + u)}{u} \\[4pt] &\quad \longrightarrow \frac{a}{\ln 2} = 1.4427\,a \\[4pt] &\quad = 1442.7 \text{ bits per second} \end{aligned}$$

(e) Bandwidth alone cannot buy more than 1.44 bits per second for each unit of $$\tfrac{S}{N_0}$$. Beyond a few times a, more bandwidth adds almost nothing, and the only ways to send faster are a stronger signal or a quieter receiver.

**Check.** The last value of the table, 1,442.0, is within 0.05% of the limit. At $$B = a$$ the rate is already $$\tfrac{1000}{1442.7} = 69\%$$ of the ceiling, and at $$B = 10a$$ it is 95%.

**Answer:** (a) 345.9, 1,000, 1,375.0, 1,435.5 and 1,442.0 bits per second. (b) ∞ · 0. (c) $$a \cdot \tfrac{\log_2(1 + u)}{u}$$ as $$u \to 0^+$$, the form $$\tfrac00$$. (d) $$\tfrac{a}{\ln 2}$$, about 1,443 bits per second. (e) The power limits the rate, and the bandwidth cannot make up for it.

</details>

**7.** Find the mistake. Three students are asked for $$\lim_{x \to \infty} \left(\sqrt{x^2 + 8x} - x\right)$$, and all three answer 0.

> The first: "The root goes to ∞ and x goes to ∞, and ∞ − ∞ = 0."
>
> The second: "For large x the 8x hardly matters beside x². So the root is practically $$\sqrt{x^2} = x$$, and x − x = 0."
>
> The third: "I typed it into the computer with $$x = 10^{17}$$, and it printed 0.0."

Say what is wrong with each argument, and find the limit.

<details class="check" markdown="1">
<summary>Solution</summary>

The first treats ∞ as a number. "∞ − ∞" is an indeterminate form, and the table in Step 5 shows that it can hide anything.

The second drops a small term inside a difference. It is true that the root divided by x goes to 1. But the question is about the root minus x, and two large quantities whose quotient is nearly 1 can still differ by a fixed amount.

The third went too far out. The root is about $$10^{17} + 4$$, a number with eighteen digits. The machine keeps about sixteen, so it stores the root as $$10^{17}$$, and then it subtracts $$10^{17}$$ from $$10^{17}$$. At moderate sizes the same computer gives 3.923 for x = 100 and 3.9992 for x = 10,000.

The limit, with the partner of the root:

$$\begin{aligned} &\sqrt{x^2 + 8x} - x = \frac{8x}{\sqrt{x^2 + 8x} + x} \\[4pt] &\quad = \frac{8}{\sqrt{1 + \dfrac{8}{x}} + 1} \\[4pt] &\quad \longrightarrow \frac{8}{2} = 4 \end{aligned}$$

**Check.** Complete the square: $$x^2 + 8x = (x + 4)^2 - 16$$. So the root is a little below $$x + 4$$, and the difference a little below 4. By hand for x = 100: $$\sqrt{10{,}800} = 103.923$$. ✓

**Answer:** The limit is 4. The first argument calculates with ∞, the second drops a term inside a difference, and the third trusts a machine beyond its digits.

</details>

**8.** A unit in a neural network squeezes its input into the range between −1 and 1. Two functions that are used for this are

$$s(x) = \frac{x}{1 + \lvert x \rvert} \qquad\text{and}\qquad \tanh x = \frac{e^x - e^{-x}}{e^x + e^{-x}}$$

The second is the hyperbolic tangent of lesson 7.8.

- (a) Find the limits of both at ∞ and at −∞.
- (b) For $$x > 0$$, write the gap between each function and the level 1 as simply as you can.
- (c) From which x on is each function within 1% of its level?
- (d) Two inputs, 5 and 10, arrive. How far apart are the two outputs, for each function? What does that mean for a network that has to tell large inputs apart?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) For $$x > 0$$, $$s(x) = \dfrac{x}{1 + x} = \dfrac{1}{\frac{1}{x} + 1} \to 1$$. For $$x < 0$$ the absolute value is −x, and $$s(x) = \dfrac{x}{1 - x} = \dfrac{1}{\frac{1}{x} - 1} \to -1$$.

For tanh divide by the dominant term. On the right that is $$e^x$$: $$\dfrac{1 - e^{-2x}}{1 + e^{-2x}} \to 1$$. On the left it is $$e^{-x}$$: $$\dfrac{e^{2x} - 1}{e^{2x} + 1} \to \dfrac{0 - 1}{0 + 1} = -1$$.

(b) $$1 - s(x) = \dfrac{1 + x - x}{1 + x} = \dfrac{1}{1 + x}$$, and

$$\begin{aligned} 1 - \tanh x &= \frac{(e^x + e^{-x}) - (e^x - e^{-x})}{e^x + e^{-x}} \\[4pt] &= \frac{2e^{-x}}{e^x + e^{-x}} \\[4pt] &= \frac{2}{e^{2x} + 1} \end{aligned}$$

(c) $$\dfrac{1}{1 + x} \leq 0.01$$ for $$x \geq 99$$. And $$\dfrac{2}{e^{2x} + 1} \leq 0.01$$ when $$e^{2x} \geq 199$$, so for $$x \geq \tfrac12 \ln 199 = 2.647$$.

(d) $$s(5) = 0.8333$$ and $$s(10) = 0.9091$$: they are 0.0758 apart. $$\tanh 5 = 0.99990920$$ and $$\tanh 10 = 0.99999999588$$: they are 0.0000908 apart. To the hyperbolic tangent the inputs 5 and 10 are nearly the same thing, and one says that the unit has saturated. The other function still tells them apart clearly.

Both functions have the same two asymptotes. An asymptote says where the values are heading and nothing about how fast. One gap shrinks like $$\tfrac{1}{x}$$, the other like $$e^{-2x}$$, and that difference decides how the unit behaves. Lesson 8.6 compares such speeds.

**Check.** $$s(99) = \tfrac{99}{100} = 0.99$$. ✓ For tanh, lesson 7.8 found the same 2.647 for a falling body that reaches 99% of its final speed.

**Answer:** (a) Both go to 1 on the right and to −1 on the left. (b) $$\tfrac{1}{1 + x}$$ and $$\tfrac{2}{e^{2x} + 1}$$. (c) From 99 and from 2.647. (d) 0.0758 apart against 0.0000908 apart: the hyperbolic tangent has saturated.

</details>

**9.** For one mole of a gas the school formula gives the pressure $$p = \tfrac{RT}{V}$$ in the volume V. In 1873 Johannes van der Waals corrected it for the size of the molecules and for their pull on each other:

$$p(V) = \frac{RT}{V - b} - \frac{a}{V^2}$$

For carbon dioxide at 300 K, $$RT = 24.94$$ litre·bar, and a common table gives $$a = 3.64$$ litre²·bar and $$b = 0.0427$$ litres. With V in litres, p comes out in bar.

- (a) Compare the two formulas at V = 25, 1 and 0.1 litres.
- (b) Find $$\lim_{V \to b^+} p(V)$$ for the corrected formula. What does b stand for?
- (c) Both formulas give $$p \to 0$$ as $$V \to \infty$$. Find the limit of the product $$p \cdot V$$ for the corrected formula. What does it say about a thin gas?
- (d) The corrected formula also has values between 0 and b. Compute p(0.04) and comment.

<details class="check" markdown="1">
<summary>Solution</summary>

(a)

| V in litres | 25 | 1 | 0.1 |
| --- | --- | --- | --- |
| school formula, bar | 0.998 | 24.94 | 249.4 |
| corrected formula, bar | 0.993 | 22.41 | 71.3 |

For example $$p(1) = \tfrac{24.94}{0.9573} - 3.64 = 26.05 - 3.64 = 22.41$$, and $$p(0.1) = \tfrac{24.94}{0.0573} - \tfrac{3.64}{0.01} = 435.3 - 364 = 71.3$$. For a thin gas the two agree. For a dense gas they are far apart.

(b) In the first term the top is 24.94 and the bottom $$V - b$$ goes to 0 through positive values, so the term goes to ∞. The second term goes to $$\tfrac{3.64}{0.0427^2} = 1996$$, a number. "∞ − c" is a safe line:

$$\lim_{V \to b^+} p(V) = \infty$$

The line $$V = b$$ is a vertical asymptote. So b is the room that the molecules deny to each other. In this formula no pressure, however great, presses the mole into less. That is a limit of the model and not of nature: the molecules themselves fill only about a quarter of b, and a mole of dry ice takes only 0.028 litres.

(c) $$p \cdot V$$ has the form 0 · ∞, so rewrite it:

$$\begin{aligned} &p\,V = \frac{RT \cdot V}{V - b} - \frac{a}{V} = \frac{RT}{1 - \dfrac{b}{V}} - \frac{a}{V} \\[4pt] &\quad \longrightarrow \frac{RT}{1 - 0} - 0 = RT \end{aligned}$$

A gas that is thin enough obeys the school formula $$p\,V = RT$$, whatever its a and b. At 25 litres the product is 24.84, which is 0.4% below RT. At 1 litre it is 22.41, which is 10% below.

(d) $$p(0.04) = \tfrac{24.94}{-0.0027} - \tfrac{3.64}{0.0016} = -9237 - 2275 = -11{,}512$$ bar. A negative pressure of eleven thousand bar is nonsense. The volume 0.04 lies on the wrong side of the asymptote, and the formula was never meant for it. (Real carbon dioxide can be as dense as that, but then it is a liquid or a solid and not a gas.)

**Check.** For (a) at 25 litres: $$\tfrac{24.94}{24.9573} - \tfrac{3.64}{625} = 0.9993 - 0.0058 = 0.9935$$. ✓ For (c), $$0.9935 \cdot 25 = 24.84$$. ✓

**Answer:** (a) 0.998, 24.94 and 249.4 bar against 0.993, 22.41 and 71.3 bar. (b) ∞: b is the room that the molecules deny to each other, and the formula allows no smaller volume. (c) RT = 24.94: a thin gas follows the school formula. (d) −11,512 bar, a value from the wrong side of the asymptote.

</details>

**10.** Lesson 5.6 met the Babylonian rule for square roots (Problem 12 there). Use it on a number whose root is known, so that you can watch the rule at work. For $$\sqrt{4}$$ the rule turns a guess x into the next guess

$$g(x) = \frac12\left(x + \frac{4}{x}\right)$$

- (a) Find all the asymptotes of g.
- (b) A bad first guess: 1000. Use the slant asymptote to predict the next guesses, and estimate how many steps it takes to come near 2. Then compute them.
- (c) A worse first guess: 0.001. What does the vertical asymptote do with it?
- (d) The rule breaks down at 0. Is there a guess from which it lands exactly on 0?

{% include figure.html name="inf-babylon" caption="The next guess against the guess. Far out the curve follows the line y = x/2, and near zero it shoots up. Where it meets the line y = x, the guess no longer changes." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Write $$g(x) = \tfrac{x}{2} + \tfrac{2}{x}$$. As $$x \to 0^+$$ the second term goes to ∞ and the first to 0, so g goes to ∞. From the left it goes to −∞. The line $$x = 0$$ is a vertical asymptote. Far out, $$g(x) - \tfrac{x}{2} = \tfrac{2}{x}$$ goes to 0 at both ends, so $$y = \tfrac{x}{2}$$ is a slant asymptote. There is no horizontal one.

(b) Far out the curve is close to $$y = \tfrac{x}{2}$$, so each step roughly halves the guess: 1000, 500, 250, 125, and so on. To get from 1000 down to the neighbourhood of 2 takes about $$\log_2 500 \approx 9$$ halvings. The last steps will not be clean halvings, because near 2 the curve has left its asymptote: at x = 2 the second term $$\tfrac{2}{x}$$ is as large as the first.

| step | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| guess | 500.002 | 250.005 | 125.0105 | 62.5212 | 31.2926 | 15.7102 |

| step | 7 | 8 | 9 | 10 | 11 | 12 |
| --- | --- | --- | --- | --- | --- | --- |
| guess | 7.9824 | 4.2418 | 2.5924 | 2.0677 | 2.0011 | 2.0000 |

Twelve steps, and the first eight of them are little more than halving. The famous speed of the rule shows only in the last four.

(c) $$g(0.001) = 0.0005 + 2000 = 2000.0005$$. Near the vertical asymptote g is close to $$\tfrac{2}{x}$$, so a guess that is 2,000 times too small becomes one that is 1,000 times too large. From there the halving starts as in (b). A guess that is far too small costs about as much as one that is far too large.

(d) $$g(x) = 0$$ would need $$\tfrac{x}{2} = -\tfrac{2}{x}$$, so $$x^2 = -4$$. No real number does that. The rule never produces a 0 from a guess that is not 0, and a positive guess always gives a positive next guess.

**Check.** The gap to the slant asymptote at 1000 is $$500.002 - 500 = 0.002 = \tfrac{2}{1000}$$. ✓ And 2 is a guess that no longer changes: $$g(2) = \tfrac12\,(2 + 2) = 2$$. ✓

**Answer:** (a) The vertical asymptote x = 0 and the slant asymptote y = x/2. (b) Eight steps of little more than halving and then four fast ones, twelve in all. (c) It is thrown out to 2000.0005, and then the halving starts. (d) No.

</details>

### Stretch

**11.** Prove each statement from the sentences in "Where the formula comes from".

- (a) $$\lim_{x \to \infty} \dfrac{1}{\sqrt{x}} = 0$$.
- (b) If $$f(x) \geq g(x)$$ for all large x and $$g \to \infty$$, then $$f \to \infty$$. Use this to settle $$x + \sin x$$ and $$x^2 - 100x$$ as $$x \to \infty$$.
- (c) If $$f \to \infty$$ and g stays between −K and K, then $$f + g \to \infty$$. Why is there no such rule for the product $$f \cdot g$$?
- (d) Someone says: "If f goes to ∞, then from some point on f only rises." Show that this is false.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Someone names a tolerance t. Take the distance $$\tfrac{1}{t^2}$$. For $$x > \tfrac{1}{t^2}$$ we have $$\sqrt{x} > \tfrac{1}{t}$$, so $$0 < \tfrac{1}{\sqrt{x}} < t$$. ∎

(b) Someone names a bound M. Beyond some distance $$g(x) > M$$, because $$g \to \infty$$. Beyond some distance $$f(x) \geq g(x)$$. Beyond the larger of the two, $$f(x) \geq g(x) > M$$. ∎

It is a squeeze with one wall. For the first function, $$x + \sin x \geq x - 1$$, and $$x - 1 \to \infty$$. For the second, which has the form ∞ − ∞, write $$x^2 - 100x = x\,(x - 100)$$. For $$x \geq 101$$ the second factor is at least 1, so the product is at least x, and $$x \to \infty$$. Both go to ∞.

(c) Someone names a bound M. Beyond some distance $$f(x) > M + K$$. Since $$g(x) \geq -K$$ everywhere, $$f(x) + g(x) > M$$ there. ∎

For the product the same idea fails, because g may be 0 or negative again and again. $$x \cdot \sin x$$ is 0 at every multiple of π and is larger than any bound in between, in both directions. It has no limit of either kind. (If g stays above some positive number, the product does go to ∞.)

(d) Take $$f(x) = x + 2\sin x$$. By (c) it goes to ∞. But it falls again and again: $$f\left(\tfrac{\pi}{2}\right) = 1.571 + 2 = 3.571$$ and $$f\left(\tfrac{3\pi}{2}\right) = 4.712 - 2 = 2.712$$, and the same happens after every further full turn. "Above every bound in the end" does not require rising.

**Check.** In (a), try the tolerance 0.01: the distance is 10,000, and indeed $$\tfrac{1}{\sqrt{10{,}000}} = 0.01$$ is the edge. In (b), $$101^2 - 100 \cdot 101 = 101$$. ✓

**Answer:** (a) The distance $$\tfrac{1}{t^2}$$ works. (b) Both functions go to ∞. (c) Proved for the sum. For the product, $$x \sin x$$ is a counterexample. (d) $$x + 2\sin x$$ goes to ∞ and keeps falling in between.

</details>

**12.** "It tends to a level" and "it gets flat" sound like the same thing. They are not.

- (a) Let $$f(x) = \dfrac{\sin(x^2)}{x}$$. Show that $$f(x) \to 0$$ as $$x \to \infty$$.
- (b) For a whole number k, let $$x_1 = \sqrt{\tfrac{\pi}{2} + 2\pi k}$$, where $$\sin(x^2) = 1$$, and $$x_2 = \sqrt{\tfrac{3\pi}{2} + 2\pi k}$$, where $$\sin(x^2) = -1$$. Compute the slope of the line from the point of the graph at x₁ to the point at x₂, for k = 1, 10 and 100. What does it tend to as $$k \to \infty$$?
- (c) Let $$g(x) = \ln x$$. Show that its average rate over the stretch from x to x + 1 goes to 0 as $$x \to \infty$$, although g itself passes every bound.
- (d) Someone watches a quantity during a long computation and says: "The curve has flattened out, so the value has settled." Someone else says: "The value has settled, so from now on nothing changes fast." What do (b) and (c) say to them?

{% include figure.html name="inf-flat" caption="The function of part (a) between its walls. The walls close in on zero, and the curve between them stays as steep as ever." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) For $$x > 0$$, $$-\tfrac{1}{x} \leq \tfrac{\sin(x^2)}{x} \leq \tfrac{1}{x}$$, and both walls go to 0. The squeeze theorem gives 0. The line $$y = 0$$ is a horizontal asymptote.

(b) The two points are $$\left(x_1, \tfrac{1}{x_1}\right)$$ and $$\left(x_2, -\tfrac{1}{x_2}\right)$$.

| k | x₁ | x₂ | value at x₁ | value at x₂ | slope |
| --- | --- | --- | --- | --- | --- |
| 1 | 2.80250 | 3.31596 | 0.35682 | −0.30157 | −1.282 |
| 10 | 8.02513 | 8.21853 | 0.12461 | −0.12168 | −1.273 |
| 100 | 25.09760 | 25.16011 | 0.03984 | −0.03975 | −1.273 |

For k = 1 the slope is $$\tfrac{-0.30157 - 0.35682}{3.31596 - 2.80250} = \tfrac{-0.65839}{0.51346} = -1.282$$.

For the limit, the run is $$x_2 - x_1 = \dfrac{x_2^2 - x_1^2}{x_2 + x_1} = \dfrac{\pi}{x_1 + x_2}$$, and the rise is $$-\dfrac{1}{x_2} - \dfrac{1}{x_1} = -\dfrac{x_1 + x_2}{x_1 x_2}$$. So

$$\begin{aligned} &\text{slope} = -\frac{(x_1 + x_2)^2}{\pi\,x_1 x_2} \\[4pt] &\quad = -\frac{1}{\pi}\left(\frac{x_1}{x_2} + 2 + \frac{x_2}{x_1}\right) \\[4pt] &\quad \longrightarrow -\frac{4}{\pi} = -1.273 \end{aligned}$$

because $$\tfrac{x_2}{x_1} = \sqrt{\tfrac{3\pi/2 + 2\pi k}{\pi/2 + 2\pi k}}$$ goes to 1 as $$k \to \infty$$ (divide by k under the root). The values of f die away, and the graph keeps falling and climbing with a steepness of about 1.27 for ever. The swings get smaller, and they also get narrower at the same pace.

(c) The average rate is $$\dfrac{\ln(x + 1) - \ln x}{1} = \ln\!\left(1 + \dfrac{1}{x}\right)$$. The inside goes to 1, and the logarithm has its value as its limit, so the rate goes to $$\ln 1 = 0$$. For x = 1, 10, 100 and 1,000 it is 0.693, 0.0953, 0.00995 and 0.0009995. And still $$\ln x \to \infty$$, as Step 3 showed.

(d) To the first: flat is not settled. The logarithm flattens for ever and passes every bound. A curve that looks level may still be creeping, without any ceiling. To the second: settled is not calm. The function of (a) settles at 0 and stays as steep as it ever was. Neither statement follows from the other. To show that values settle you need an argument about the values themselves, such as two walls that meet. Stage 9 takes up steepness as a subject of its own.

**Check.** For k = 10: $$\tfrac{-0.12168 - 0.12461}{8.21853 - 8.02513} = \tfrac{-0.24629}{0.19340} = -1.273$$. ✓ And $$\tfrac{4}{\pi} = 1.2732$$. ✓

**Answer:** (a) 0, by the squeeze. (b) −1.282, −1.273, −1.273, tending to $$-\tfrac{4}{\pi}$$. (c) The rate $$\ln\left(1 + \tfrac{1}{x}\right)$$ goes to 0 while ln x goes to ∞. (d) Flat does not mean settled, and settled does not mean calm.

</details>

**13.** A recipe for slant asymptotes.

- (a) Suppose that $$f(x) - (mx + b) \to 0$$ as $$x \to \infty$$. Show that then $$\tfrac{f(x)}{x} \to m$$ and $$f(x) - mx \to b$$. So if there is a slant asymptote, these two limits find it, in this order.
- (b) Use the recipe on $$f(x) = \dfrac{2x^3 + x^2 + 5}{x^2 + 1}$$, and confirm the result by division.
- (c) Use it on $$f(x) = \sqrt{4x^2 + 12x}$$ as $$x \to \infty$$ and as $$x \to -\infty$$.
- (d) Try it on $$x + \sqrt{x}$$ and on $$x + \sin x$$. What goes wrong, and what do the two graphs do?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Call the gap $$d(x) = f(x) - (mx + b)$$, so that $$d(x) \to 0$$. Then

$$\begin{aligned} \frac{f(x)}{x} &= m + \frac{b}{x} + \frac{d(x)}{x} \longrightarrow m + 0 + 0 \\[4pt] f(x) - mx &= b + d(x) \longrightarrow b \end{aligned}$$

(b) $$\dfrac{f(x)}{x} = \dfrac{2x^3 + x^2 + 5}{x^3 + x} \to 2$$, by the degrees. So $$m = 2$$. Then

$$\begin{aligned} &f(x) - 2x = \frac{2x^3 + x^2 + 5 - 2x\,(x^2 + 1)}{x^2 + 1} \\[4pt] &\quad = \frac{x^2 - 2x + 5}{x^2 + 1} \\[4pt] &\quad \longrightarrow 1 \end{aligned}$$

So $$b = 1$$ and the asymptote is $$y = 2x + 1$$. By division: $$(2x + 1)(x^2 + 1) = 2x^3 + x^2 + 2x + 1$$, and the top is that plus $$-2x + 4$$. So $$f(x) = 2x + 1 + \dfrac{-2x + 4}{x^2 + 1}$$, and the last term goes to 0. ✓

(c) For $$x \to \infty$$: $$\dfrac{f(x)}{x} = \sqrt{4 + \dfrac{12}{x}} \to 2$$. Then, with the partner,

$$\begin{aligned} &\sqrt{4x^2 + 12x} - 2x = \frac{12x}{\sqrt{4x^2 + 12x} + 2x} \\[4pt] &\quad = \frac{12}{\sqrt{4 + \dfrac{12}{x}} + 2} \\[4pt] &\quad \longrightarrow \frac{12}{4} = 3 \end{aligned}$$

The asymptote on the right is $$y = 2x + 3$$.

For $$x \to -\infty$$, x is negative, so $$\dfrac{f(x)}{x} = -\sqrt{4 + \dfrac{12}{x}} \to -2$$. Then

$$\begin{aligned} f(x) - (-2x) &= \sqrt{4x^2 + 12x} + 2x \\[4pt] &= \frac{12x}{\sqrt{4x^2 + 12x} - 2x} \\[4pt] &= \frac{12}{\dfrac{f(x)}{x} - 2} \\[4pt] &\quad \longrightarrow \frac{12}{-2 - 2} = -3 \end{aligned}$$

The asymptote on the left is $$y = -2x - 3$$.

(d) For $$x + \sqrt{x}$$: $$\dfrac{f(x)}{x} = 1 + \dfrac{1}{\sqrt{x}} \to 1$$, but $$f(x) - x = \sqrt{x} \to \infty$$. There is no b. The graph grows like the line $$y = x$$ and at the same time drifts away from every line with the slope 1.

For $$x + \sin x$$: again $$m = 1$$, and $$f(x) - x = \sin x$$ has no limit. The graph weaves round the line $$y = x$$ for ever, and the gap never dies away.

Neither graph has a slant asymptote. The first limit alone gives only a direction. Both limits must be numbers.

**Check.** For (c): $$f(100) = \sqrt{41{,}200} = 202.978$$ against $$2 \cdot 100 + 3 = 203$$, and $$f(-100) = \sqrt{38{,}800} = 196.977$$ against $$200 - 3 = 197$$. ✓ For (b): $$f(100) = 200.980$$ against 201. ✓

**Answer:** (a) Shown. (b) y = 2x + 1. (c) y = 2x + 3 on the right and y = −2x − 3 on the left. (d) No asymptote in either case: for the first the gap grows, for the second it has no limit.

</details>

## In a paper

Eric Jang, Shixiang Gu and Ben Poole, "Categorical Reparameterization with Gumbel-Softmax", International Conference on Learning Representations (ICLR), 2017.

A neural network often has to choose one of k options: the next word, one of ten digits, left or right. A choice can be written as a list with a single 1 and zeros elsewhere, which is called a one-hot list. Training a network means nudging its numbers a little and watching how the result changes. A hard choice gives that method nothing to work with. Nudge a score a little and the choice stays what it was, until at a tie it jumps to another option. The paper replaces the jump by a smooth function with a dial τ, which it calls the temperature, and it says what happens when the dial is turned towards zero.

Lesson 4.2 met this function, the softmax with a temperature, in a paper by Hinton, Vinyals and Dean, and ran it at four temperatures. With this lesson both ends of the dial can be worked out exactly.

The paper first recalls how an exact random choice can be made: add a random number $$g_i$$ to the logarithm of each option's probability $$\pi_i$$, and take the option with the largest sum. Then comes its formula (2) for the smooth version. The output for option i is

$$\begin{aligned} &y_i = \frac{\exp\big((\log(\pi_i) + g_i)/\tau\big)}{\sum_{j=1}^{k} \exp\big((\log(\pi_j) + g_j)/\tau\big)} \\[4pt] &\text{for } i = 1, \dots, k \end{aligned}$$

Here exp(x) is another way of writing $$e^x$$ and log is the natural logarithm. For one sample, the probabilities and the random numbers are fixed. So call $$a_i = \log(\pi_i) + g_i$$ the score of option i, and the formula becomes

$$y_i = \frac{e^{a_i/\tau}}{e^{a_1/\tau} + e^{a_2/\tau} + \dots + e^{a_k/\tau}}$$

About this function the paper says:

> As the softmax temperature τ approaches 0, samples from the Gumbel-Softmax distribution become one-hot and the Gumbel-Softmax distribution becomes identical to the categorical distribution p(z).

And under its first figure:

> At higher temperatures, Gumbel-Softmax samples are no longer one-hot, and become uniform as τ → ∞.

**Do it by hand.** Take three options with the scores 2, 1 and 0.5. At τ = 1 the three powers are $$e^2 = 7.389$$, $$e^1 = 2.718$$ and $$e^{0.5} = 1.649$$. Their sum is 11.756, and the outputs are 0.6285, 0.2312 and 0.1402. Here is the same for other temperatures.

| τ | 100 | 10 | 1 | 0.5 | 0.2 | 0.1 |
| --- | --- | --- | --- | --- | --- | --- |
| y₁ | 0.3361 | 0.3616 | 0.6285 | 0.8438 | 0.9928 | 0.99995 |
| y₂ | 0.3328 | 0.3272 | 0.2312 | 0.1142 | 0.0067 | 0.00005 |
| y₃ | 0.3311 | 0.3112 | 0.1402 | 0.0420 | 0.0005 | 0.00000 |

*The right end, τ → ∞.* Every exponent $$\tfrac{a_i}{\tau}$$ goes to 0, and the exponential function has its value as its limit there, $$e^0 = 1$$. So each output goes to $$\tfrac{1}{1 + 1 + 1} = \tfrac13$$, whatever the scores are. That is "become uniform".

*The left end, τ → 0⁺.* A temperature is positive, so only the limit from the right is asked for. Every exponent goes to ∞, and so do the top and the bottom: the form is ∞ / ∞. Divide the top and the bottom by the dominant term. That is the power of the largest score, $$e^{2/\tau}$$:

$$y_1 = \frac{1}{B} \qquad y_2 = \frac{e^{-1/\tau}}{B} \qquad y_3 = \frac{e^{-1.5/\tau}}{B}$$

with the same bottom $$B = 1 + e^{-1/\tau} + e^{-1.5/\tau}$$ in all three.

The numbers −1 and −1.5 are the amounts by which the other scores trail the leader. By the chain of Step 3, $$e^{-1/\tau}$$ and $$e^{-1.5/\tau}$$ go to 0 as $$\tau \to 0^+$$, and the bottom B goes to 1. So

$$\begin{aligned} &y_1 \to \frac{1}{1 + 0 + 0} = 1 \\[4pt] &y_2 \to \frac{0}{1} = 0 \\[4pt] &y_3 \to \frac{0}{1} = 0 \end{aligned}$$

The limit is the one-hot list (1, 0, 0), with the 1 at the largest score. That is exactly the option that the exact random choice takes. The same steps work for any scores with a single leader, and this proves the paper's first sentence.

{% include figure.html name="inf-softmax" caption="The three outputs for the scores 2, 1 and 0.5 against the temperature, on a scale where each step is a factor of 10. To the right they run together at one third. To the left the largest score takes everything." %}

**Read the claims closely.**

*"Become one-hot."* For every temperature above 0, each output is a positive number divided by a larger one. So each output lies strictly between 0 and 1, and no sample is ever one-hot. At τ = 0 itself the formula has no value at all. "Become" is the language of a limit, which never looks at the place. The authors say so themselves further on:

> While Gumbel-Softmax samples are differentiable, they are not identical to samples from the corresponding categorical distribution for non-zero temperature.

*A tie.* Take the scores 2, 2 and 0.5. After the division by $$e^{2/\tau}$$ the first two outputs are both $$\tfrac{1}{2 + e^{-1.5/\tau}}$$, and they go to $$\tfrac12$$. The limit is $$\left(\tfrac12, \tfrac12, 0\right)$$, which is not one-hot. The paper's sentence is silent about ties, and it can afford to be: the scores contain random real numbers, and two of them are exactly equal with probability zero. Near-ties, however, are the heart of the next point.

*The trade-off.* The paper goes on:

> For learning, there is a tradeoff between small temperatures, where samples are close to one-hot but the variance of the gradients is large, and large temperatures, where samples are smooth but the variance of the gradients is small

A gradient is, for now, the rate at which an output changes when a score is nudged. Stage 13 defines it. Take two options, and let d be the lead of the first score over the second. Dividing by the power of the second score gives $$y_1 = \tfrac{1}{1 + e^{-d/\tau}}$$. Here is the average rate of $$y_1$$, in the sense of lesson 8.1, over a short stretch of d round a tie and round a lead of 1.

| τ | 1 | 0.5 | 0.1 | 0.01 |
| --- | --- | --- | --- | --- |
| rate at a tie | 0.25 | 0.50 | 2.50 | 25.0 |
| rate at a lead of 1 | 0.1966 | 0.2100 | 0.00045 | 0.00000 |

At a tie the rate grows like $$\tfrac{1}{4\tau}$$ and passes every bound as $$\tau \to 0^+$$. Away from a tie it goes to 0. So at a small temperature almost every nudge has no effect at all, and the rare one near a tie has an enormous effect. A training method that follows these rates is pushed violently or not at all. That is what "the variance of the gradients is large" means. At a large temperature the rates are mild everywhere, but the outputs are far from a choice. The limit that makes the samples right makes the rates useless.

The second row hides a form of its own. For a small τ, what is missing from $$y_1$$ to 1 is nearly $$e^{-d/\tau}$$. A tiny step h in d multiplies that by $$e^{-h/\tau}$$, and by the limit $$\tfrac{e^u - 1}{u} \to 1$$ that lesson 8.3 used, with $$u = -\tfrac{h}{\tau}$$, this takes away the share $$\tfrac{h}{\tau}$$ of it. So the rate at a lead of 1 behaves like $$\tfrac{1}{\tau} \cdot e^{-1/\tau}$$, which is ∞ · 0. The table says that it goes to 0: the exponential wins against the power. Lesson 8.6 proves that it always does.

*The schedule.* The paper goes on: "In practice, we start at a high temperature and anneal to a small but non-zero temperature." Its experiments use

$$\tau = \max\left(0.5,\ \exp(-r\,t)\right)$$

where t counts the steps of the training and r is $$10^{-5}$$ or $$10^{-4}$$. Without the max, $$e^{-rt}$$ goes to 0 as $$t \to \infty$$ and never gets there. With it, the temperature is exactly 0.5 for every $$t \geq \tfrac{\ln 2}{r}$$, which is after about 69,300 steps for the smaller r and after about 6,900 for the larger. So the schedule has the limit 0.5 at infinity, and it reaches it. The authors stop short of the limit of their own method on purpose. At the limit the method is exact, and at the limit it cannot be trained. So one works near the limit and not at it, and has to decide how near. That decision is the "how far is far enough" of Step 1.

<details class="check" markdown="1">
<summary>Work it: Two options have the scores 3 and 1. (a) Find the first output at τ = 1 and at the paper's floor, τ = 0.5. (b) Below which temperature is it within 1% of its limit? (c) What is the first output at τ = 0.5 if the lead is only 1?</summary>

(a) The lead is 2, so $$y_1 = \tfrac{1}{1 + e^{-2/\tau}}$$. At τ = 1 that is $$\tfrac{1}{1 + e^{-2}} = 0.8808$$, and at τ = 0.5 it is $$\tfrac{1}{1 + e^{-4}} = 0.9820$$.

(b) The limit is 1. $$y_1 \geq 0.99$$ means $$e^{-2/\tau} \leq \tfrac{1}{99}$$, so $$\tfrac{2}{\tau} \geq \ln 99 = 4.595$$ and $$\tau \leq 0.435$$.

(c) With the lead 1 the exponent at τ = 0.5 is −2, and $$y_1 = 0.8808$$.

So "close to one-hot" has a price list too. The temperature must be below the lead divided by 4.6. At the floor of 0.5, a sample whose two best scores are 1 apart gives the leader 88% and is a long way from a choice.

</details>

## In code

Optional. Nothing later depends on it.

The program computes the table of the paper section in two ways. `softmax_plain` is the formula as it stands. `softmax_safe` first subtracts the largest score from all the scores. That is the division of the top and the bottom by the dominant term, the step that found the limit by hand.

```python
import math


def softmax_plain(scores, tau):
    """The formula as it stands: powers of e, divided by their sum."""
    powers = [math.exp(a / tau) for a in scores]
    total = sum(powers)
    return [p / total for p in powers]


def softmax_safe(scores, tau):
    """The same, after dividing top and bottom by the dominant term."""
    top = max(scores)
    powers = [math.exp((a - top) / tau) for a in scores]
    total = sum(powers)
    return [p / total for p in powers]


def show(values):
    return "  ".join(f"{v:.5f}" for v in values)


if __name__ == "__main__":
    scores = [2.0, 1.0, 0.5]
    print("  tau   outputs for the scores 2, 1 and 0.5")
    for tau in (100, 10, 1, 0.5, 0.2, 0.1):
        print(f"{tau:5}   {show(softmax_safe(scores, tau))}")
    print()
    for tau in (0.01, 0.001):
        try:
            plain = show(softmax_plain(scores, tau))
        except OverflowError:
            plain = f"error, e to the power {2 / tau:.0f} is too large"
        print(f"tau = {tau}")
        print("  plain:", plain)
        print("  safe: ", show(softmax_safe(scores, tau)))
    print()
    print("a tie, the scores 2, 2 and 0.5 at tau = 0.05:")
    print("  ", show(softmax_safe([2.0, 2.0, 0.5], 0.05)))
```

```text
  tau   outputs for the scores 2, 1 and 0.5
  100   0.33612  0.33277  0.33111
   10   0.36159  0.32718  0.31123
    1   0.62853  0.23122  0.14024
  0.5   0.84379  0.11420  0.04201
  0.2   0.99276  0.00669  0.00055
  0.1   0.99995  0.00005  0.00000

tau = 0.01
  plain: 1.00000  0.00000  0.00000
  safe:  1.00000  0.00000  0.00000
tau = 0.001
  plain: error, e to the power 2000 is too large
  safe:  1.00000  0.00000  0.00000

a tie, the scores 2, 2 and 0.5 at tau = 0.05:
   0.50000  0.50000  0.00000
```

At τ = 0.01 the two functions agree. At τ = 0.001 the plain formula asks for $$e^{2000}$$, which is larger than the largest number that the machine can hold, about $$1.8 \cdot 10^{308}$$, and it stops with an error. The top and the bottom both went "to ∞" inside the machine, and ∞ / ∞ cannot be computed. The safe version never sees a large number. All its exponents are 0 or negative, so every power lies between 0 and 1, and the bottom is at least 1. Rewriting before computing is what the routine of Step 5 asks for, and it serves a machine as well as a person. The last line is the tie of the paper section.

**Your turn.** Measure the two rows of the table under "The trade-off". For two options with the scores d and 0, compute the average rate of the first output from d − 0.0001 to d + 0.0001, at a tie and at a lead of 1, for τ = 1, 0.5, 0.1 and 0.01. Print $$\tfrac{1}{4\tau}$$ beside the rate at a tie.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def first_output(lead, tau):
    """The first of two outputs when its score is ahead by `lead`."""
    return softmax_safe([lead, 0.0], tau)[0]


def rate(lead, tau, h=0.0001):
    """Average rate of the first output from lead - h to lead + h."""
    high = first_output(lead + h, tau)
    low = first_output(lead - h, tau)
    return (high - low) / (2 * h)


print("  tau   at a tie   1/(4 tau)   at a lead of 1")
for tau in (1, 0.5, 0.1, 0.01):
    tie = rate(0, tau)
    print(f"{tau:5}   {tie:8.4f}   {1 / (4 * tau):9.4f}   {rate(1, tau):.6f}")
```

```text
  tau   at a tie   1/(4 tau)   at a lead of 1
    1     0.2500      0.2500   0.196612
  0.5     0.5000      0.5000   0.209987
  0.1     2.5000      2.5000   0.000454
 0.01    24.9998     25.0000   0.000000
```

The first two columns agree to four digits or better, and the last column dies away much faster than the first one grows.

</details>
