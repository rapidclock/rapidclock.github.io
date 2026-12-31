---
title: "Continuity and the Intermediate Value Theorem"
description: "A function is continuous where its limit is its value, and that plain sentence decides whether a small error stays small, whether an equation has a solution, and whether a search by halving can be trusted. You learn to test a place for a break, to name the kind of break and repair the one kind that can be repaired, to find every break of a formula from a short list of suspects, to state the intermediate value theorem with its fine print, and to trap a solution by halving with a guaranteed error. On the way a program finds a solution that is none, the square root of 2 is at last shown to exist, and two opposite places on the equator turn out to be equally warm."
level: Intermediate
time: 3 h
math: true
prereqs:
  - /math/limits-and-continuity/limits-of-sequences/
  - /math/limits-and-continuity/computing-limits/
  - /math/limits-and-continuity/limits-at-infinity-and-infinite-limits/
  - /math/functions/functions-in-pieces/
  - /math/advanced-algebra/polynomials-in-depth/
next:
  - /math/limits-and-continuity/the-exact-definition/
---

## The problem

A steel post stands in a workshop. Its foot is cast into the floor, and its top is held sideways by a beam. Load such a post from above and at first nothing happens. Then, at one particular load, it bows out sideways and gives way. Engineers say that it buckles. Leonhard Euler worked out that load in the eighteenth century. For a post that is held like this one it is

$$P = x^2 \cdot \frac{E\,I}{L^2}$$

where L is the length of the post, the product $$E\,I$$ measures how stiff it is against bending, and x is the smallest positive solution of the equation

$$\tan x = x$$

with x in radians. For this post $$\tfrac{E\,I}{L^2}$$ is 7.8 kilonewtons. A kilonewton is about the weight of 100 kilograms. The post has to carry 60 kilonewtons, so everything hangs on x.

No formula solves $$\tan x = x$$. The engineer does what lesson 5.9 taught for polynomials. She moves everything to one side, $$f(x) = \tan x - x$$, looks for a change of sign, and halves. Her program first tries whole numbers.

| x | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| tan x − x | 0.557 | −4.185 | −3.143 | −2.842 | −8.381 |

There is one change of sign, between 1 and 2. The program halves that stretch forty times and reports x = 1.570796326795. The engineer computes

$$P = 1.5708^2 \cdot 7.8 = 19.2 \text{ kilonewtons}$$

and writes that the post is far too weak and must be replaced. A colleague looks the case up in a handbook. It gives $$x^2 = 20.19$$ and a buckling load of 157 kilonewtons. The post is strong enough two and a half times over.

The program's x is not a solution at all. Put it into f, and the value is not 0. With all the digits that the program keeps, it is about $$3.5 \cdot 10^{12}$$. (With the twelve decimals printed here it is about $$-9.7 \cdot 10^{12}$$. The last digit decides on which side of the break you stand.) The number 1.5707963… is familiar: it is $$\tfrac{\pi}{2}$$, where the tangent has no value. Just to the left of it, tan x climbs beyond every bound. Just to the right, it comes up from below every bound. The values of f changed their sign by leaping from one side of zero to the other. They were never zero on the way.

And the true solution, x = 4.4934, lies between 4 and 5, where the table shows the same sign at both ends. In that stretch f crosses zero at 4.4934 and leaps back at $$\tfrac{3\pi}{2} = 4.7124$$. There are two changes of sign between 4 and 5, and the table saw neither.

{% include figure.html name="con-column" caption="The function tan x − x. The dots are the five values of the table. Between 1 and 2 the sign changes at a break, where there is no zero. Between 4 and 5 there is a zero and a break, and the signs at the two ends agree." %}

The rule "a change of sign traps a zero" was safe in lesson 5.9, because the graph of a polynomial is one unbroken curve. That lesson said so in one sentence and promised that Stage 8 would say what "unbroken" means and prove the rule. The engineer's function is broken at $$\tfrac{\pi}{2}$$, and the rule broke with it.

The same question stands behind much more than the search for zeros. Can a small error in a measurement cause a large error in the result? Does an equation have a solution at all, before you spend an hour computing one? When a quantity is adjusted step by step, such as a dose, a price or the settings of a learning machine, does a small step always cause a small change? Each of these asks one thing about a function: whether it has breaks, where they are, and of what kind.

**What exactly does it mean that a function has no break? How do you find the breaks of a function from its formula? And what does a stretch without breaks guarantee?**

## Building the idea

### Step 1: Continuous at a place

Lesson 8.2 kept two questions apart at every place a. What do the neighbours point to? That is the limit. And what is there? That is the value. It warned against mixing them up, and added that very often the two answers are equal, and that the functions for which they are always equal would get a name. Here is the name.

> A function f is **continuous** at a place a if $$\displaystyle\lim_{x \to a} f(x) = f(a)$$.

The one line makes three demands.

1. f has a value at a. The place belongs to the domain.
2. f has a limit at a, and the limit is a number.
3. The two are equal.

If one of the three fails at a place where f has values close by, f has a break at a. The usual word in books and papers is **discontinuity**, and they say that f is discontinuous at a.

In words: what the neighbours announce is what you find. That is why, for a continuous function, a limit can be found by simply putting the number in. Lesson 8.3 did this for polynomials and for the root, and every time it rested on continuity.

There is a second way to write the same thing, and it is the one that matters most in practice. Write x as a + h. Then "x goes to a" becomes "h goes to 0", and the definition reads

$$f(a + h) - f(a) \longrightarrow 0 \quad \text{as } h \to 0$$

A small change of the input causes a small change of the output. More exactly: the change of the output can be made as small as you like by keeping the change of the input small enough. So a continuous function forgives small errors. A measurement is never exact, a computer rounds, a machine is never set quite right. Where the function is continuous, a small enough fault in the input does little harm. At a break even the smallest fault can do real harm: as much as the jump is high, and at an infinite break any amount.

Watch this on the engineer's function at two places. Near the true solution, x = 4.4934, change the input by a thousandth and then by less.

| change of x | 0.001 | 0.0001 | 0.00001 |
| --- | --- | --- | --- |
| change of tan x − x | 0.0203 | 0.0020 | 0.0002 |

The changes of the output shrink with the changes of the input. Now stand at $$\tfrac{\pi}{2}$$ and step the same distances to the left and to the right.

| distance from π/2 | 0.001 | 0.0001 | 0.00001 |
| --- | --- | --- | --- |
| value on the left | 998 | 9,998 | 99,998 |
| value on the right | −1,002 | −10,002 | −100,002 |

Two inputs that differ by two hundred-thousandths give outputs that differ by two hundred thousand. Coming closer makes it worse.

Three remarks complete the definition.

**One side at a time.** If only the limit from the left equals the value, f is continuous from the left at a, and in the same way from the right. A function is continuous at a exactly when it is continuous from both sides.

**On an interval.** A function is continuous on an interval if it is continuous at every place of the interval. At an end that belongs to the interval, only the side that lies inside is asked. The root $$\sqrt{x}$$ is continuous on $$[0, \infty)$$: at 0 the limit from the right is 0, which is the value, and there is no left side to ask about.

**Continuous is not smooth.** The absolute value $$\lvert x \rvert$$ has a corner at 0, and it is continuous there, because the limit from both sides is 0 and so is the value. Lesson 3.8 called such a corner a kink. A kink is a break in the direction of a graph, and Stage 9 deals with it. Continuity asks only that the height does not break.

Testing a joint of a function in pieces takes three numbers: the limit from the left, the limit from the right and the value. Take

$$f(x) = x^2 \text{ for } x \le 2, \qquad f(x) = 6 - x \text{ for } x > 2$$

From the left the limit is 4, from the right it is 6 − 2 = 4, and the value is 4. All three agree, so f is continuous at 2. Change the second piece to 7 − x, and the limit from the right is 5. The limit at 2 no longer exists, and f has a break there.

### Step 2: The kinds of break

Lesson 8.2 found three ways in which a limit can fail to exist: two different numbers from the two sides, no bound, and no rest. Together with the case that the limit exists and the value does not match, that makes four kinds of break. Here they are, from the most harmless to the least.

**A hole, or a point out of place.** The limit exists. But f has no value at a, or it has one that differs from the limit. Books call this a **removable discontinuity**, and the name says what to do: remove it, by declaring the limit to be the value.

- $$\tfrac{x^2 - 9}{x - 3}$$ has no value at 3 and the limit 6 (lesson 8.3). Give it the value 6 there, and the result is the function x + 3, continuous everywhere.
- $$\tfrac{\sin x}{x}$$ has no value at 0 and the limit 1. With the value 1 at 0 it is continuous everywhere. Engineers use this repaired function so often that it has a name of its own, sinc.
- The loan formula of lesson 8.2 has no value at the interest rate 0 and the limit 250 there. With that value it is continuous at 0, and the sum agrees with common sense: 12,000 in 48 payments of 250.

A hole looks harmless on paper and is a trap in a program. At the hole the formula asks the machine for 0 divided by 0, and the machine answers with an error or with a "not a number". Careful programs repair the hole by hand: if x is 0, return 1. And close to a hole, many formulas subtract nearly equal numbers, which is the cancellation of lesson 8.3. (The loan formula does. $$\tfrac{\sin x}{x}$$ does not, and it needs help only at 0 itself.) Problem 6 runs into both.

**A jump.** The limits from the left and from the right both exist, and they are different numbers. Books call this a **jump discontinuity**. The difference, right minus left, is the size of the jump. No choice of a value at a repairs a jump, because one value cannot equal two different limits.

- Rounding to a whole number jumps by 1 at every number that ends in .5.
- The horn of lesson 8.2, heard between the rails, falls from 755.0 hertz to 652.4 hertz at the moment the train passes: a jump of −102.6 hertz.
- Prices in slabs, switches, and every rule of the form "if the reading is above the limit, then" jump.

**An infinite break.** At least one of the two one-sided limits is ∞ or −∞. This is the vertical asymptote of lesson 8.4, and at a zero of the bottom of a fraction lesson 5.11 called the place a pole. The tangent at $$\tfrac{\pi}{2}$$ goes to ∞ from the left and to −∞ from the right. $$\tfrac{1}{x^2}$$ at 0 goes to ∞ from both sides. Nothing repairs it.

**No rest.** $$\sin\tfrac1x$$ near 0 swings between −1 and 1 for ever and settles on nothing, from either side (lesson 8.2). This kind is rare in applications and common in examples that test a claim.

{% include figure.html name="con-breaks" caption="Four kinds of break at a place a. A hollow dot marks a point that does not belong to the graph, a filled dot the value. In the first picture the value stands apart from the place that the curve points to." %}

To name a break, compute the two one-sided limits with the tools of lessons 8.2 to 8.4, and read the kind off this table.

| the limits from the left and from the right | kind of break | repair |
| --- | --- | --- |
| the same number L, and the value is missing or is not L | a hole, or a point out of place | give it the value L |
| two different numbers | a jump | none |
| ∞ or −∞ on at least one side | an infinite break | none |
| on at least one side nothing at all, not even ∞ or −∞ | no rest | none |

If the two limits are the same number L and the value is L as well, there is no break.

### Step 3: Where breaks can hide

Nobody tests every place of a function. There are rules that say where a break is impossible, and they leave only a few suspects.

The rules come straight from the limit laws of lesson 8.3. If f and g are continuous at a, then so are

$$\begin{aligned} &f + g, \qquad f - g, \qquad c \cdot f, \qquad f \cdot g, \\[4pt] &\text{and } \frac{f}{g} \text{ if } g(a) \ne 0 \end{aligned}$$

For example, the sum law says that the limit of f + g at a is the sum of the two limits. For continuous f and g these limits are f(a) and g(a), so the limit of the sum is its value. The other laws go the same way.

One more rule covers putting one function inside another. **A continuous function of a continuous function is continuous.** If g is continuous at a, and f is continuous at the number g(a), then $$f(g(x))$$ is continuous at a. A small change of x changes g(x) a little, and a small change of g(x) changes f a little.

Now the building blocks. The function x and the constants are continuous everywhere. So, by the sum and product rules, is every polynomial, which is the proof that lesson 3.6 promised: a polynomial cannot jump. A rational function is continuous wherever its bottom is not 0. And each of the functions

$$\sqrt{x}, \qquad e^x, \qquad \ln x, \qquad \sin x, \qquad \cos x$$

is continuous at every place of its domain. "Where the formula comes from" proves it for each one. The result is a statement that saves a great deal of work.

> A function that is built from these blocks by one formula, by adding, multiplying, dividing and putting one function inside another, is continuous at every place where the formula has a value.

So the breaks of a function can only sit in a few kinds of place, and those are the suspects.

1. **Zeros of a bottom.** Wherever something is divided by an expression that can be 0. The tangent is $$\tfrac{\sin x}{\cos x}$$, so its suspects are the zeros of the cosine.
2. **Ends of a domain.** Where a logarithm would take 0 or a negative number, or a root a negative number.
3. **Joints.** Where a function in pieces changes from one formula to the next.
4. **Functions that decide.** Rounding, the whole-number part, the sign, "which of the two is larger", "the position of the largest entry", every if-then rule. Their output is a choice, and a choice can flip.

A suspect is not yet guilty. The joint at 2 in Step 1 was a suspect, and the function was continuous there. Each suspect gets the test with the three numbers.

Apply the list to the engineer's function, $$\tan x - x = \tfrac{\sin x}{\cos x} - x$$. One formula, one bottom. The suspects are the zeros of the cosine: $$\tfrac{\pi}{2} = 1.5708$$, $$\tfrac{3\pi}{2} = 4.7124$$ and so on. Between two neighbouring suspects the function is continuous. Her change of sign lay between 1 and 2, with a suspect in the middle. A look at the list, which takes less time than the program took to run, would have warned her.

**A word that authors use in two ways.** The function $$\tfrac1x$$ is continuous at every place of its domain, since it is a quotient of continuous functions and its bottom is not 0 there. In this sense $$\tfrac1x$$ is a continuous function, and so is the tangent. The place 0 is not in the domain, so demand 1 of the definition fails before the question can be asked. Some books therefore say "$$\tfrac1x$$ is continuous", meaning on its domain. Others say "$$\tfrac1x$$ is discontinuous at 0". Both describe the same graph, with the same infinite break. What matters is what you do with the word. Every theorem of this lesson asks for a function that is continuous on a whole interval, and an interval that contains 0 is not inside the domain of $$\tfrac1x$$.

**Limits pass through continuous functions.** The rule for a function inside a function has a second reading. If the inside has the limit b, and f is continuous at b, then

$$\lim f(g(x)) = f\!\left(\lim g(x)\right)$$

The limit may be pulled inside f. So $$\ln\tfrac{\sin x}{x}$$ goes to ln 1 = 0 as x goes to 0, and $$\sqrt{4 + \tfrac1n}$$ goes to $$\sqrt4 = 2$$. Lesson 8.5 did this when it turned the limit of $$n \ln\!\left(1 + \tfrac{x}{n}\right)$$ into the limit of $$\left(1 + \tfrac{x}{n}\right)^n$$: it pulled a limit through the exponential.

At a break of f the rule can fail. Take the whole-number part, written $$\lfloor x \rfloor$$: the largest whole number that is not above x. The numbers $$2 - \tfrac1n$$ go to 2. Their whole-number parts are all 1, so they go to 1. But $$\lfloor 2 \rfloor = 2$$. Pulling the limit inside would give the wrong answer.

**A picture is not a proof.** "A graph that can be drawn without lifting the pen" is a good way to remember what continuous on an interval means. It is a poor test. A plotting program computes a few hundred points and joins neighbours by straight lines. At a pole it draws a steep line from the top of the screen to the bottom, which is no part of the graph. A narrow break between two of its points it does not show at all, and lesson 8.2 met a coarse table that showed a jump where there was none. The picture suggests where to look. The list of suspects decides.

### Step 4: The intermediate value theorem

Now the promise of lesson 5.9 can be kept, and for far more than polynomials.

> **Intermediate value theorem.** Let f be continuous on the closed interval $$[a, b]$$, and let k be any number between f(a) and f(b). Then there is at least one c in the interval with $$f(c) = k$$.

A continuous function cannot skip a value. If it is at 3 here and at 8 there, it is at 5 somewhere in between, and at 7.21, and at every other number between 3 and 8. With k = 0 the theorem is the rule of lesson 5.9: if f(a) and f(b) have opposite signs, then f has a zero between a and b. The proof is in Step 5, because the proof is also a method.

{% include figure.html name="con-ivt" caption="On the left the function is continuous from a to b, and it meets the level k, here three times. On the right one jump is enough to carry the graph over the level without touching it." %}

Read the theorem the way lesson 2.5 taught for every theorem: what does it ask for, and what does it give?

**What it asks for.**

- *Continuous at every place of the interval, the ends included.* One break is enough to make it void. The tangent's infinite break did it to the engineer. A jump does it in Example 3. Even a single point out of place can: the function that equals x everywhere except at 1, where its value is 3, takes every value between 0 and 2 on $$[0, 2]$$ except the value 1.
- *An interval.* The function must have a value at every number between a and b. A domain in two parts will not do.
- *The real numbers.* Among the fractions alone the theorem is false, as lesson 5.9 remarked: $$x^2 - 2$$ is negative at 1 and positive at 2, and no fraction makes it 0. Lesson 8.9 says which property of the real numbers is at work.

**What it gives.** A place c with f(c) = k exists. That is all. The theorem does not say where c is. It does not say how many such places there are. And two statements that sound like it are false.

- *"No change of sign, so no zero."* False. $$(x - 1)(x - 2)$$ is positive at 0 and at 3 and has two zeros between them. $$(x - 1)^2$$ is positive at 0 and at 2 and has a zero between them. A change of sign proves a zero. Equal signs prove nothing.
- *"A change of sign, so exactly one zero."* False. There may be three, or five.

To get "exactly one", add a second argument. Lesson 3.2 called a function increasing if a larger input always gives a larger output. Such a function cannot take the same value twice. So for a continuous, increasing function the theorem gives "at least one" and the increase gives "at most one", and together they give exactly one. The same holds for a decreasing function.

Three old debts can be paid at once.

**The square root of 2 exists.** Lesson 2.7 proved that no fraction has the square 2. It took for granted that some number has. The function $$x^2$$ is continuous on $$[1, 2]$$, and 2 lies between its values 1 and 4 at the ends. So there is a c between 1 and 2 with $$c^2 = 2$$. Since $$x^2$$ is increasing for positive x, there is only one. The same argument gives every positive number exactly one positive n-th root. And it gives every positive number y a logarithm: $$e^x$$ is continuous and increasing, it is below y far to the left and above y far to the right (lesson 8.4), so exactly one x has $$e^x = y$$. Lesson 4.3 called that x "the exponent that is needed" and trusted that there was one.

**A polynomial of odd degree has a zero.** Far to the right and far to the left its dominant term decides the sign (lesson 8.4), and for an odd degree the two signs are opposite. A polynomial is continuous everywhere. So it has a zero in between. Lesson 5.9 used this, and now it is proved.

**Kepler's equation has a solution.** Lesson 8.5 computed the solution of $$E = M + e \sin E$$ step by step and took for granted that there is one. There is exactly one, for every M and every e between 0 and 1. The proof takes four lines and stands in "Where the formula comes from".

### Step 5: Halving, where the proof is the method

Why is the theorem true? Take the case that matters most: f is continuous on $$[a, b]$$, negative at a and positive at b.

Look at the middle, $$m = \tfrac{a + b}{2}$$. If f(m) = 0, a zero is found. If f(m) is positive, the sign changes between a and m. If it is negative, the sign changes between m and b. Keep that half and throw the other away. The new interval is half as long, and f is still negative at its left end and positive at its right end.

Do it again, and again. The intervals lie inside one another, and their lengths go to 0. The left ends form a rising sequence that never passes b. By the theorem of lesson 8.5 such a sequence converges, to a number c. The right ends are the left ends plus a length that goes to 0, so they converge to the same c.

Now continuity does its work. The left ends go to c, so the values of f at the left ends go to f(c). All those values are negative, so their limit f(c) is at most 0. The values at the right ends go to f(c) as well, and they are all positive, so f(c) is at least 0. A number that is at most 0 and at least 0 is 0.

That is the whole proof, and "Where the formula comes from" only adds the details. It is also a recipe that a calculator can follow, and it has been one since lesson 5.9. Its usual name is **bisection**.

1. Find a and b at which f has opposite signs. Check the suspects: f must be continuous on all of $$[a, b]$$.
2. Compute f at the middle m. Keep the half at whose ends the signs differ.
3. Repeat until the interval is short enough. Report its middle.

The strength of the recipe is that its error is known before it starts. After n halvings the interval has the length $$\tfrac{b - a}{2^n}$$, and the zero lies in it. If you report the middle, you are wrong by at most half of that.

$$\text{error after } n \text{ halvings} \;\le\; \frac{b - a}{2^{\,n+1}}$$

Ten halvings divide the length by 1,024, which is three decimal places. Each further decimal place costs $$\log_2 10 = 3.32$$ halvings. In the words of lesson 8.6 this is linear convergence with the factor $$\tfrac12$$: slow, and steady. The count of steps does not depend on the function at all. Faster methods exist, and lesson 9.16 builds the most famous of them. But the fast methods can fail when they are used alone, and bisection cannot, as long as its one condition holds. The standard root finders of numerical libraries are built around it: they try a fast step, and when the step lands outside the current interval they halve.

**The post, done properly.** First the suspects: $$\tfrac{\pi}{2}$$ and $$\tfrac{3\pi}{2}$$. Where can the smallest positive solution of tan x = x be?

- Between 0 and $$\tfrac{\pi}{2}$$ there is none. Lesson 6.14 proved that tan x is larger than x there.
- From $$\tfrac{\pi}{2}$$ to π there is none. The tangent has no value at $$\tfrac{\pi}{2}$$, and after that it is negative or 0 while x is positive.
- Between π and $$\tfrac{3\pi}{2}$$ the function $$f(x) = \tan x - x$$ is continuous. At π it is −π. At 4.7 it is 76.0. So it has a zero between π and 4.7. "Where the formula comes from" shows that f is increasing there, so it is the only one.

Halve from 4 to 4.7, where f is −2.842 and 76.0.

| halving | middle | f there | zero lies between |
| --- | --- | --- | --- |
| 1 | 4.35 | −1.712 | 4.35 and 4.7 |
| 2 | 4.525 | 0.749 | 4.35 and 4.525 |
| 3 | 4.4375 | −0.892 | 4.4375 and 4.525 |
| 4 | 4.48125 | −0.232 | 4.48125 and 4.525 |
| 5 | 4.503125 | 0.206 | 4.48125 and 4.503125 |
| 10 | 4.492871 | −0.011 | 4.492871 and 4.493555 |
| 20 | 4.4934098 | 0.00001 | 4.4934092 and 4.4934098 |

After 20 halvings the middle of the interval is 4.4934095, and the error is at most $$\tfrac{0.7}{2^{21}}$$, about 0.0000003. So x = 4.49341, $$x^2 = 20.1907$$, and

$$P = 20.1907 \cdot 7.8 = 157.5 \text{ kilonewtons}$$

The handbook was right.

**How to notice a zero that is none.** Bisection never checks continuity. Give it a change of sign across a break, and it runs just as smoothly and closes in on the break. But the two cases can be told apart by one look at the values of f at the ends of the interval.

| halvings | 5 | 10 | 20 | 40 |
| --- | --- | --- | --- | --- |
| f at the two ends, between 4 and 4.7 | −0.23 and 0.21 | −0.011 and 0.003 | −0.000006 and 0.000007 | below 0.00000000001 in size |
| f at the two ends, between 1 and 2 | 119 and −45 | 2,065 and −2,031 | 3.2 million and −1.6 million | more than a million million in size |

At a zero of a continuous function the values at both ends shrink towards 0, because both ends go to c and f(c) = 0. At an infinite break they grow. At a jump they settle on two different numbers. **Always put the answer back into the function.** One line of the program would have saved the post.

Bisection has more ways to mislead, and each has a sign by which to notice it.

- **A zero that hides.** A table of signs misses two zeros between neighbouring test points, and it misses a zero at which the graph only touches the axis. Lesson 5.9 warned of both. *How to notice:* you know from the problem that a solution must exist, and the table shows no change of sign. Test more closely, or use the list of suspects and what you know about the function to say where the solution must be.
- **Several zeros in one interval.** Bisection finds one of them, and which one depends on where the middles happen to fall. If the problem asks for the smallest, as the post did, that takes an argument, not a program.
- **The limits of the machine.** Near 4.5 a computer's numbers are about $$9 \cdot 10^{-16}$$ apart. An interval cannot become shorter than that, and a program that waits for it never stops. And very close to the zero, the computed value of f is rounding noise (lesson 8.3), and its sign means nothing. *How to notice:* the middle is equal to one of the ends. Ask for 12 digits, not for 17.
- **Stopping by the wrong measure.** "The interval is short" and "the value of f is small" are different tests. For a steep function a short interval can still hold large values. For a flat one a tiny value can sit far from the zero. Say which of the two the task needs.

### Step 6: Proving that something exists

The theorem has a use that surprises at first: it proves that something exists when no formula is in sight. The trick is to invent the right function.

Here is a claim. At this moment there are two places on the equator, exactly opposite each other, with exactly the same temperature.

Let T(x) be the temperature at the place of the equator with the longitude x, in degrees. Temperature changes gradually from place to place, so take T to be continuous. And going once round brings you back: T(x + 360) = T(x). Now invent the function

$$g(x) = T(x) - T(x + 180)$$

the temperature here minus the temperature on the opposite side. It is continuous, as a difference of continuous functions. Compare g at 0 and at 180.

$$\begin{aligned} g(180) &= T(180) - T(360) \\[4pt] &= T(180) - T(0) \\[4pt] &= -g(0) \end{aligned}$$

If g(0) is 0, the places at 0 and 180 are equally warm. If not, g(0) and g(180) have opposite signs, and the theorem gives a c between 0 and 180 with g(c) = 0. That is $$T(c) = T(c + 180)$$.

{% include figure.html name="con-equator" caption="Above, a temperature along the equator. Below, the difference between each place and the place opposite. The second half of the lower curve is the first half turned upside down, so the curve must pass through 0." %}

Nothing in the argument is special to temperature. It holds for air pressure, for height above sea level, for anything that varies continuously round a closed loop. And it shows the nature of such a proof: it tells you that the two places exist and gives no hint where they are.

The recipe behind it serves again and again.

1. Turn "two things are equal" into "a difference is zero".
2. Find two places where the difference has opposite signs. A symmetry often provides them.
3. Check that the difference is continuous.
4. Let the theorem do the rest.

Step 3 of the recipe is where the model has to be honest. Temperature as a physical quantity is continuous along the equator. The reading of a thermometer that shows whole degrees is not, and for it the argument proves nothing.

Problems 10, 11 and 13 use the recipe. Lesson 8.9 adds the second great theorem about continuous functions on a closed interval, which lesson 7.10 already borrowed in a version for the plane: such a function reaches a largest and a smallest value. And lesson 8.8 goes back to the words that this lesson, like the four before it, has used without weighing them: "as small as you like" and "small enough".

## Where the formula comes from

Step 3 claimed a set of rules and a set of building blocks, Step 4 a theorem. Here are the reasons, each built from results of the last four lessons.

**The picture behind the definition.** "The change of the output can be made as small as you like by keeping the change of the input small enough" is a sentence about two tolerances, and it helps to see them. Somebody draws a band around the value f(a), as narrow as they please. Continuity at a means that you can answer with a window around a such that the whole piece of the graph over the window stays inside the band. For a narrower band you may need a narrower window, and you can always find one.

{% include figure.html name="con-window" caption="On the left the function is continuous at a: for the band that was asked for, a window is found. On the right the function jumps at a. For a band that is narrower than the jump, every window, however narrow, contains points whose values lie outside the band." %}

**A continuous function of a continuous function.** Let g be continuous at a, and let f be continuous at the number b = g(a). Somebody names a band around $$f(b)$$. Because f is continuous at b, there is a window around b in which f stays inside that band. Now treat this window as a band for g. Because g is continuous at a, there is a window around a in which g stays inside it. For every x in that last window, g(x) lies in the window around b, and so f(g(x)) lies in the band that was asked for. This works for every band, so $$f(g(x))$$ is continuous at a. Lesson 8.8 writes the argument in symbols.

**The building blocks.** Problem 12 of lesson 8.3 proved that the root and the sine have their value as their limit at every place of their domains. That is continuity. The other blocks follow from these and from two results of lesson 8.5.

- *The cosine.* $$\cos x = \sin\!\left(\tfrac{\pi}{2} - x\right)$$ is the sine of a continuous function, so it is continuous. The tangent is the quotient of sine and cosine and is continuous wherever the cosine is not 0.
- *The exponential.* First at 0. The cage of lesson 8.5 says $$e < \left(1 + \tfrac1n\right)^{n+1}$$. Take the root of order n + 1 on both sides: $$e^{1/(n+1)} < 1 + \tfrac1n$$. The exponential rises, so every h between 0 and $$\tfrac{1}{n+1}$$ has $$1 < e^h < 1 + \tfrac1n$$. As h goes to 0 from the right, n can be taken as large as you like, so $$e^h$$ goes to 1. From the left it does so too, because $$e^{-h} = \tfrac{1}{e^h}$$. (The limit of $$\tfrac{e^h - 1}{h}$$ from lesson 8.5 would be shorter, but it may not be used here: its proof renamed $$u = e^h - 1$$ and took for granted that u goes to 0.) Then $$e^{a + h} - e^a = e^a \left(e^h - 1\right)$$ goes to 0 as well, for every a.
- *The logarithm.* Lesson 8.5 showed that $$\tfrac{\ln(1 + u)}{u}$$ goes to 1 as u goes to 0, so $$\ln(1 + u)$$ goes to 0. For a positive number a, $$\ln(a + h) - \ln a = \ln\!\left(1 + \tfrac{h}{a}\right)$$, and that goes to 0 as h goes to 0.
- *Powers with any exponent.* For positive x, $$x^p = e^{\,p \ln x}$$ (lesson 4.4): an exponential of a multiple of a logarithm.

Lesson 8.3 asked you to take the exponential and the logarithm "from their graphs for now". That debt is paid.

**The intermediate value theorem.** Let f be continuous on $$[a, b]$$ and let $$f(a) < k < f(b)$$. Put $$F(x) = f(x) - k$$. Then F is continuous on the interval, F(a) is negative and F(b) is positive, and a zero of F is a place where f takes the value k.

Build intervals $$[a_n, b_n]$$ by halving. Start with $$a_0 = a$$ and $$b_0 = b$$. At each step let m be the middle of the current interval. If F(m) = 0, the proof is finished. If F(m) is negative, m becomes the new left end. If F(m) is positive, m becomes the new right end. Three things are then true at every step.

$$\begin{gathered} F(a_n) < 0 < F(b_n), \qquad b_n - a_n = \frac{b - a}{2^n} \\[4pt] a \le a_n \le a_{n+1} \le b_{n+1} \le b_n \le b \end{gathered}$$

The left ends rise and never pass b. By the monotone convergence theorem of lesson 8.5 they converge, to a number c. Limits keep "at most" (lesson 8.5), so c lies in $$[a, b]$$. The right ends are $$b_n = a_n + \tfrac{b - a}{2^n}$$, a sum of a sequence that goes to c and one that goes to 0. So they go to c too.

Now F is continuous at c. Name any band around F(c). There is a window around c in which F stays inside the band. Since the $$a_n$$ go to c, they lie in that window from some index on, and from then on the numbers $$F(a_n)$$ lie in the band. That is the meaning of "$$F(a_n)$$ goes to F(c)". In the same way $$F(b_n)$$ goes to F(c).

Every $$F(a_n)$$ is negative, so the limit F(c) is at most 0. Every $$F(b_n)$$ is positive, so F(c) is at least 0. Hence F(c) = 0, which is $$f(c) = k$$.

If instead $$f(a) > k > f(b)$$, apply what was just proved to the function −f and the number −k.

It is worth asking where each demand of the theorem went in.

- *Continuity* was used at one place only, at c. But nobody knows beforehand where c will be. So it has to hold everywhere in the interval.
- *The interval* was used when the middle m was put into F. Every middle must belong to the domain.
- *The real numbers* were used in one sentence: a rising sequence that is bounded converges. Among the fractions that sentence is false. Halve for $$x^2 - 2$$ between 1 and 2, and the left ends are 1, 1.25, 1.375, 1.40625 and so on. They are fractions, they rise, they stay below 2, and no fraction is their limit. Lesson 8.5 stated the theorem about rising sequences and left its proof to lesson 8.9. So the intermediate value theorem stands on the same ground, and lesson 8.9 lays it.

**Kepler's equation has exactly one solution.** Write the equation of lesson 8.5 as $$f(E) = M$$ with $$f(E) = E - e \sin E$$. The function f is continuous everywhere. Since the sine lies between −1 and 1,

$$\begin{aligned} f(M - e) &= M - e - e \sin(M - e) \le M \\[4pt] f(M + e) &= M + e - e \sin(M + e) \ge M \end{aligned}$$

So M lies between the values of f at M − e and at M + e, and the theorem gives an E between those two places with f(E) = M. That is "at least one". For "at most one", take two places u < v and use the fact from lesson 8.3 that $$\sin v - \sin u \le v - u$$.

$$\begin{aligned} f(v) - f(u) &= (v - u) - e\,(\sin v - \sin u) \\[4pt] &\ge (v - u) - e\,(v - u) \\[4pt] &= (1 - e)(v - u) > 0 \end{aligned}$$

because e is below 1. So f is increasing, and it takes the value M only once. For every M and every e from 0 up to, but not including, 1 there is exactly one solution, and it lies within e of M. Problem 5 of lesson 8.5 took for granted that there is a solution. Its inequality gives "at most one" by another route: two solutions would be apart by at most e times their own distance, and with e below 1 that is possible only for the distance 0.

**The post has one solution between π and 3π/2.** Take two places u < v between π and $$\tfrac{3\pi}{2}$$. The formula of lesson 6.8 for the tangent of a difference, solved for the difference of the tangents, reads

$$\tan v - \tan u = \tan(v - u) \cdot (1 + \tan u \tan v)$$

Both tangents are positive on this stretch, so the bracket is larger than 1. And v − u lies between 0 and $$\tfrac{\pi}{2}$$, where the tangent is larger than its angle (lesson 6.14). So $$\tan v - \tan u > v - u$$, which says $$\tan v - v > \tan u - u$$. The function tan x − x is increasing between π and $$\tfrac{3\pi}{2}$$, and it has only one zero there.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Continuous at a: the limit is the value. For the theorem, halve and keep the half where the sign changes. The ends close in on one number c. The values at the left ends are negative and go to f(c), the values at the right ends are positive and go to f(c), so f(c) can only be 0. If you can say which of these sentences needs "continuous" and which needs "real numbers", you own the theorem.
</div>

## Worked by hand

### Example 1: Three planets and three kinds of break

**Asked.** How hard does a planet pull on one kilogram at the distance r from its centre? Three models of a planet with the radius R = 6,371 kilometres and the pull $$g_0 = 9.81$$ newtons per kilogram at its surface give three different functions.

- (a) A ball of the same density throughout: $$g(r) = g_0 \cdot \tfrac{r}{R}$$ for $$r \le R$$ and $$g(r) = g_0 \cdot \tfrac{R^2}{r^2}$$ for $$r \ge R$$. Is g continuous at the surface? What is the pull 3 kilometres down a mine and 3 kilometres up a mountain?
- (b) A hollow planet with all its mass in a thin shell: $$g(r) = 0$$ for $$r < R$$ and $$g(r) = g_0 \cdot \tfrac{R^2}{r^2}$$ for $$r > R$$. What happens at the shell?
- (c) All the mass in one point at the centre: $$g(r) = g_0 \cdot \tfrac{R^2}{r^2}$$ for every r above 0. What happens at the centre?

**Plan.** Each formula by itself is built from the continuous blocks, and r = 0 is the only zero of a bottom. So the suspects are the joint at r = R and the place r = 0. At a suspect, compute the limit from the left, the limit from the right and the value, and read the kind of break off the table of Step 2.

**Work.** (a) At the surface, from the left:

$$\lim_{r \to R^-} g_0 \cdot \frac{r}{R} = g_0 \cdot \frac{R}{R} = 9.81$$

From the right:

$$\lim_{r \to R^+} g_0 \cdot \frac{R^2}{r^2} = g_0 \cdot \frac{R^2}{R^2} = 9.81$$

Both pieces include r = R, and both give the value 9.81 there. The three numbers agree, so g is continuous at the surface. In the mine, r = 6,368:

$$g = 9.81 \cdot \frac{6368}{6371} = 9.8054$$

On the mountain, r = 6,374:

$$g = 9.81 \cdot \left(\frac{6371}{6374}\right)^2 = 9.81 \cdot 0.999059 = 9.8008$$

Both are below 9.81. The graph climbs to the surface and falls after it, with a kink at the top.

(b) From the left the limit is 0. From the right it is 9.81, as in (a). The two limits are different numbers, so the pull has a jump of 9.81 at the shell. No value at r = R can repair it.

(c) As r goes to 0 from the right, the bottom $$r^2$$ goes to 0 through positive numbers and the top stays at $$g_0 R^2$$. This is "a number over zero" of lesson 8.4, and the limit is ∞. The pull has an infinite break at the centre.

{% include figure.html name="con-gravity" caption="The pull on one kilogram for the three models. Outside the planet the three curves are the same. Inside, the solid ball gives a straight line, the shell gives nothing, and the single point gives a curve that leaves the picture." %}

**Close.** One and the same pull outside, and three different behaviours inside: continuous with a kink, a jump, an infinite break. The kind of break is a property of the model. Two remarks on the models themselves.

A jump in physics is usually a steep continuous stretch seen from far away. Give the shell a thickness of 10 kilometres, and the pull climbs from 0 to 9.81 within those 10 kilometres, steeply and without a break. The thinner the shell, the steeper the climb, and the jump is what is left when the thickness is ignored. The same holds for the infinite break: no real body is a point, and model (c) is only ever used outside the body.

And model (a) fails the mine. The Earth is not of one density. Its iron core is far denser than its crust, and on the way down the true pull grows a little, to about 10.7 newtons per kilogram at the edge of the core, 2,900 kilometres down, before it falls to 0 at the centre. The joint at the surface stays continuous. It is the left piece of the formula that changes.

**Answer:** (a) continuous at the surface, with a kink; 9.8054 in the mine and 9.8008 on the mountain. (b) A jump of 9.81. (c) An infinite break.

### Example 2: Your move. The colour of a hot body

A hot body glows, and the hotter it is, the shorter the wavelength at which it glows most strongly: a stove element is dull red, a lamp filament yellow-white. Max Planck's law of 1900 gives the strength of the glow at every wavelength. Its peak lies at the wavelength λ for which the number $$x = \tfrac{h c}{\lambda\,k\,T}$$ solves

$$x = 5\left(1 - e^{-x}\right)$$

Here T is the temperature in kelvins, and $$\tfrac{h c}{k} = 0.014388$$ metre-kelvins is a constant of nature. Stage 9 shows how a peak leads to such an equation. Your task is to solve it and to use the solution.

**Asked.** (a) Write the equation as g(x) = 0 and list the suspects of g. (b) Find a zero by looking, and say why it is useless. Then find an interval of length 1 that holds another one. (c) How many halvings guarantee an error below 0.0005? (d) Carry out the first five. (e) The zero is x = 4.9651. At which wavelength does the Sun glow most strongly, at 5,772 kelvins? A lamp filament at 2,700 kelvins? Human skin at 310 kelvins? (f) Is 4.9651 the only positive solution?

Work each part before you open it.

<details class="check" markdown="1">
<summary>Parts (a) and (b): the function and where to look</summary>

(a) $$g(x) = x - 5 + 5e^{-x}$$. It is built from x, a constant and an exponential, with no bottom, no logarithm, no root and no joint. There are no suspects. g is continuous everywhere.

(b) $$g(0) = 0 - 5 + 5 = 0$$. So x = 0 solves the equation. It is useless, because $$x = \tfrac{hc}{\lambda k T}$$ is 0 for no wavelength and no temperature. The peak needs a positive solution. A table:

| x | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| g(x) | −2.161 | −2.323 | −1.751 | −0.908 | 0.034 |

The sign changes between 4 and 5, and g is continuous there. So g has a zero between 4 and 5.

A program that is given the interval from 0 to 5 would be in trouble before it starts: g(0) is 0, which is no sign at all. Some programs stop there and report 0, the solution that means nothing.

</details>

<details class="check" markdown="1">
<summary>Parts (c) and (d): halving</summary>

(c) The interval has the length 1. After n halvings the middle is wrong by at most $$\tfrac{1}{2^{\,n+1}}$$. That is below 0.0005 when $$2^{\,n+1}$$ is above 2,000. Since $$2^{10} = 1024$$ and $$2^{11} = 2048$$, the answer is n + 1 = 11: ten halvings.

(d)

| halving | middle | g there | zero lies between |
| --- | --- | --- | --- |
| 1 | 4.5 | −0.444 | 4.5 and 5 |
| 2 | 4.75 | −0.207 | 4.75 and 5 |
| 3 | 4.875 | −0.087 | 4.875 and 5 |
| 4 | 4.9375 | −0.027 | 4.9375 and 5 |
| 5 | 4.96875 | 0.004 | 4.9375 and 4.96875 |

After five halvings the middle is 4.953, with an error of at most 0.016. The values of g at the two ends, −0.027 and 0.004, are shrinking towards 0, as they should at a true zero.

</details>

<details class="check" markdown="1">
<summary>Part (e): three glowing bodies</summary>

Solve $$x = \tfrac{hc}{\lambda k T}$$ for the wavelength:

$$\lambda = \frac{hc}{k} \cdot \frac{1}{x\,T} = \frac{0.014388}{4.9651 \cdot T} = \frac{0.0028978}{T} \text{ metres}$$

For the Sun, $$\tfrac{0.0028978}{5772} = 5.02 \cdot 10^{-7}$$ metres, which is 502 nanometres: green light, in the middle of what the eye can see. For the filament, $$\tfrac{0.0028978}{2700} = 1.073 \cdot 10^{-6}$$ metres, 1,073 nanometres. That is beyond the red end of the visible range, which lies near 700 nanometres. Most of the glow of a filament lamp is heat that nobody sees, and that is why such lamps waste so much power. For skin, $$\tfrac{0.0028978}{310} = 9.35 \cdot 10^{-6}$$ metres, about 9 micrometres. Cameras that see in the dark are built for wavelengths around that value.

The rule "peak wavelength times temperature is 0.0028978" is Wien's displacement law. Its constant is nothing but the solution of an equation that has no formula.

</details>

<details class="check" markdown="1">
<summary>Part (f): only one</summary>

The theorem says "at least one". For "only one", compare g at two places u < v, both at least 0.

$$g(v) - g(u) = (v - u) - 5e^{-u}\left(1 - e^{-(v - u)}\right)$$

Lesson 8.6 proved $$e^t \ge 1 + t$$ for every t. With −t in place of t this gives $$1 - e^{-t} \le t$$. So the last bracket is at most v − u, and

$$g(v) - g(u) \ge (v - u)\left(1 - 5e^{-u}\right)$$

The bracket is positive as soon as $$e^{u}$$ is above 5, that is for u above ln 5 = 1.609. So g is increasing from 1.609 on, and it has at most one zero there. That is the zero 4.9651.

Between 0 and 1.609 there is none. Multiply $$e^t \ge 1 + t$$ by $$e^{-t}$$ to get $$1 - e^{-t} \ge t\,e^{-t}$$. Then

$$\begin{aligned} g(v) - g(u) &\le (v - u) \\[4pt] &\quad {} - 5e^{-u} (v - u)\,e^{-(v - u)} \\[4pt] &= (v - u)\left(1 - 5e^{-v}\right) \end{aligned}$$

which is negative as long as v is below 1.609. So g is decreasing from 0 to 1.609. It starts at g(0) = 0 and goes down, and it is negative on that whole stretch. The table agrees: g(1) = −2.161.

So the equation has exactly two solutions that are not negative, 0 and 4.9651, and only the second has a meaning.

</details>

{% include figure.html name="con-wien" caption="The function g of the example. It leaves 0, dips and comes back up through the axis between 4 and 5. The zero at the left end is a solution of the equation and not of the problem." %}

**Close.** The equation had a solution in plain sight, and it was the wrong one. A program does not know which zero you want. Before you hand over an interval, look at what the ends are, and choose them so that only the zero you need lies between them.

**Answer:** (a) $$g(x) = x - 5 + 5e^{-x}$$, no suspects. (b) x = 0, which matches no wavelength; another zero lies between 4 and 5. (c) Ten. (d) Between 4.9375 and 4.96875 after five. (e) 502 nanometres, 1,073 nanometres, 9.35 micrometres. (f) Yes.

### Example 3: Off the usual path. A break-even point that is not there

A small brewery sells beer in kegs. Each litre brings in 1.50 after the cost of what goes into it. Rent, wages and the loan cost 9,000 a month. The malt supplier pays back 2,000 for every month in which the brewery orders enough malt for at least 5,000 litres. The owner wants the break-even point for the bank: the number of litres a month at which the profit is exactly 0.

Her spreadsheet has a tool that looks for an input at which a cell becomes 0. She gives it the range from 4,000 to 6,000 litres. It reports 5,000. She writes to the bank: "We break even at 5,000 litres a month. Every litre beyond that earns us 1.50."

**Asked.** Is 5,000 litres the break-even point? If not, what is true?

**The wrong turn.** The tool did what bisection does. The profit at 4,000 litres is 1.5 · 4000 − 9000 = −3,000, and at 6,000 litres it is 1.5 · 6000 − 9000 + 2000 = 2,000. The signs differ, so it halved and closed in on the place where the sign flips. The owner took that place for a zero. Nobody put 5,000 back into the profit.

**Plan.** Write the profit as a function in pieces. Find the suspects. At each suspect compute the three numbers. Then look for zeros piece by piece.

**Work.** With q for the litres in a month, the profit is

$$\begin{aligned} &p(q) = 1.5\,q - 9000 \text{ for } q < 5000, \\[4pt] &p(q) = 1.5\,q - 7000 \text{ for } q \ge 5000 \end{aligned}$$

Each piece is a straight line. The only suspect is the joint at 5,000. From the left the limit is 1.5 · 5000 − 9000 = −1,500. From the right the limit is 1.5 · 5000 − 7000 = 500, and that is also the value. The profit jumps by 2,000, from a loss to a gain.

Is there a zero in one of the pieces? The first line is 0 at q = 6,000, and 6,000 is not below 5,000. The second line is 0 at q = 4,666.7, and that is not at least 5,000. Neither zero belongs to its piece. **The profit is never 0.** It takes no value at all from −1,500 up to, but not including, 500. A continuous function could not skip those values. This one jumps over them.

{% include figure.html name="con-brewery" caption="The profit of the brewery against the litres sold in a month. Each piece is aimed at a zero that lies in the territory of the other piece. At 5,000 litres the profit jumps across the axis." %}

**Close.** What the owner can truthfully tell the bank is this: "Below 5,000 litres a month we lose at least 1,500. From 5,000 litres on we gain at least 500." That is a sharper statement than a break-even point, and a more worrying one. With a true break-even point, a month that misses the mark by ten litres costs 15. Here a month with 4,990 litres ends at −1,515, and a month with 5,000 at 500. Ten litres are worth 2,015.

The tool was not useless. It found the place where the sign of the profit flips, and it would have found that place for any function that is negative on one side of some point and positive on the other. Bisection does not need continuity to find a flip. Finding the first faulty version of a program among a thousand, the smallest dose that has an effect, or the load at which a part fails are all searches for a flip in a yes-or-no answer, and halving serves them all. It is the halving search of lesson 4.3. Continuity is needed for one thing only: to call the flip a zero.

*How to notice:* put the answer back, on both sides. At 4,999.9 litres the profit is −1,500.15, and at 5,000 it is 500. At a zero of a continuous function these two numbers would both be close to 0.

**Answer:** No. The profit jumps from −1,500 to 500 at 5,000 litres and is never 0. The brewery loses money below 5,000 litres a month and earns money from 5,000 on.

## What people get wrong

- **Testing only the value.** "The function has a value at 2, so it is continuous at 2." A function in pieces has a value everywhere, and it can jump at every joint. *How to notice:* you computed one number. Continuity at a joint takes three: the limit from the left, the limit from the right and the value.

- **Reading a change of sign as a zero without checking for breaks.** The engineer's tangent and the brewery's profit both change sign and are never 0. *How to notice:* put the answer back into the function. And look at the values at the two ends as the interval shrinks: at a true zero they shrink too.

- **Reading equal signs as "no zero".** Two zeros between the test points, or a zero where the graph only touches the axis, leave the signs at the ends equal. *How to notice:* the problem tells you that a solution must exist, or the values in your table come close to 0 and turn back. Test more closely there.

- **Hearing "exactly one" or "here" in the theorem.** It says that at least one place exists. It gives no count and no position. *How to notice:* you wrote "the solution". Ask what rules out a second one. An increasing or decreasing function does. A change of sign does not.

- **Repairing a jump.** Putting the value "in the middle" at a jump, or treating a jump like a hole, repairs nothing: the limits from the two sides still differ. *How to notice:* compute both one-sided limits before you choose a value. Only if they are the same number is there something to repair.

- **Using "continuous" for $$\tfrac1x$$ without saying where.** $$\tfrac1x$$ is continuous on its domain, and it is not continuous on any interval that contains 0, because it has no value there. Both sentences are true. *How to notice:* a theorem is about to be used. Ask: continuous on which interval, and does that interval lie inside the domain?

- **Trusting the picture.** A plotting program joins its sample points. It draws a line across a pole and across a jump, and it steps over a narrow break. *How to notice:* a nearly vertical stroke in a plot. Check the list of suspects for that place before you believe the stroke.

- **Pulling a limit through a function that decides.** Rounding, the whole-number part and "the position of the largest entry" have jumps. The limit of the rounded values need not be the rounded limit. *How to notice:* the limit of the inside lands exactly on a place where the outer function flips, such as a number ending in .5 for rounding or a tie for the largest entry.

- **Taking a kink for a break, or continuity for smoothness.** $$\lvert x \rvert$$ is continuous at 0. A continuous function may have corners, as many as it likes. *How to notice:* you are arguing from the direction of the graph. Continuity is about its height.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Each function has a break at the place named. Say which kind it is. If it can be repaired, give the value that repairs it.

- (a) $$\tfrac{x^2 - 5x + 6}{x - 2}$$ at 2
- (b) $$\tfrac{\lvert x - 2 \rvert}{x - 2}$$ at 2
- (c) $$\tfrac{1}{(x - 1)^2}$$ at 1
- (d) $$\tfrac{1 - \cos x}{x^2}$$ at 0
- (e) $$x \sin\tfrac1x$$ at 0
- (f) $$\cos\tfrac1x$$ at 0
- (g) rounding to the nearest whole number, with halves going up, at 2.5
- (h) $$e^{-1/x}$$ at 0
- (i) $$\tfrac{\sqrt{x} - 3}{x - 9}$$ at 9

<details class="check" markdown="1">
<summary>Solution</summary>

In every part, find the limit from the left and the limit from the right, and use the table of Step 2.

(a) The top is $$(x - 2)(x - 3)$$. Away from 2 the function equals x − 3, so both limits are −1. A hole, repaired by the value −1.

(b) For x above 2 the fraction is 1, for x below 2 it is −1. The limits are −1 from the left and 1 from the right: a jump of 2.

(c) The bottom goes to 0 through positive numbers from both sides and the top is 1. Both limits are ∞: an infinite break.

(d) Lesson 8.3 found the limit $$\tfrac12$$. A hole, repaired by the value $$\tfrac12$$.

(e) $$\left\lvert x \sin\tfrac1x \right\rvert \le \lvert x \rvert$$, and the squeeze of lesson 8.3 gives the limit 0. A hole, repaired by the value 0.

(f) As x goes to 0, $$\tfrac1x$$ passes every bound and the cosine keeps swinging between −1 and 1. There is no limit from either side: no rest.

(g) Numbers just below 2.5 are rounded to 2, and 2.5 and the numbers just above it are rounded to 3. A jump of 1.

(h) From the right, $$-\tfrac1x$$ goes to −∞ and $$e^{-1/x}$$ goes to 0. From the left, $$-\tfrac1x$$ goes to ∞ and $$e^{-1/x}$$ goes to ∞. One side is enough: an infinite break. The two sides of one place can behave quite differently.

(i) Multiply top and bottom by the partner $$\sqrt{x} + 3$$ (lesson 8.3). The top becomes x − 9, and the function equals $$\tfrac{1}{\sqrt{x} + 3}$$ away from 9. Both limits are $$\tfrac16$$. A hole, repaired by the value $$\tfrac16$$.

**Check.** (a) At x = 2.01 the formula gives $$\tfrac{4.0401 - 10.05 + 6}{0.01} = \tfrac{-0.0099}{0.01} = -0.99$$. (i) At x = 9.01, $$\tfrac{3.001666 - 3}{0.01} = 0.1666$$, close to $$\tfrac16 = 0.1667$$.

**Answer:** (a) hole, value −1. (b) jump of 2. (c) infinite. (d) hole, value $$\tfrac12$$. (e) hole, value 0. (f) no rest. (g) jump of 1. (h) infinite, from the left only. (i) hole, value $$\tfrac16$$.

</details>

**2.** Make the pieces meet.

- (a) Find the numbers a and b for which this function is continuous everywhere: $$f(x) = a\,x + 3$$ for x < 1, $$f(x) = x^2 + b$$ for $$1 \le x \le 3$$, and $$f(x) = 15 - a\,x$$ for x > 3.
- (b) $$g(x) = \tfrac{x^3 - 8}{x - 2}$$ for $$x \ne 2$$, and g(2) = c. For which c is g continuous at 2?
- (c) $$h(x) = \tfrac{x - 2}{\lvert x - 2 \rvert}$$ for $$x \ne 2$$, and h(2) = c. For which c is h continuous at 2?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Each piece is a polynomial, so the only suspects are the joints.

At 1: the limit from the left is a + 3. The limit from the right, and the value, is 1 + b. So a + 3 = 1 + b, which is b = a + 2.

At 3: the limit from the left, and the value, is 9 + b. The limit from the right is 15 − 3a. So 9 + b = 15 − 3a.

Put b = a + 2 into the second equation: 11 + a = 15 − 3a, so 4a = 4 and a = 1. Then b = 3.

(b) Since 2 is a zero of $$x^3 - 8$$, the factor x − 2 can be divided out (lesson 5.9): $$x^3 - 8 = (x - 2)(x^2 + 2x + 4)$$. Away from 2 the function is $$x^2 + 2x + 4$$, and its limit at 2 is 4 + 4 + 4 = 12. So c = 12.

(c) For no c. The limit from the left is −1 and the limit from the right is 1. One value cannot equal both.

**Check.** (a) With a = 1 and b = 3: at 1 the pieces give 1 + 3 = 4 and 1 + 3 = 4. At 3 they give 9 + 3 = 12 and 15 − 3 = 12. (b) At x = 2.1: $$\tfrac{9.261 - 8}{0.1} = 12.61$$, and $$2.1^2 + 4.2 + 4 = 12.61$$.

**Answer:** (a) a = 1 and b = 3. (b) c = 12. (c) No c works.

</details>

**3.** List the suspects of each function, and say where the function is continuous.

- (a) $$\sqrt{9 - x^2}$$
- (b) $$\ln(x^2 - 4)$$
- (c) $$\tfrac{x + 1}{x^2 - x - 6}$$
- (d) $$\tfrac{x + 2}{x^2 - x - 6}$$
- (e) $$\tan 2x$$
- (f) $$\tfrac{1}{e^x - 2}$$
- (g) $$\lfloor x^2 \rfloor$$, the whole-number part of $$x^2$$
- (h) $$\lvert x^2 - 1 \rvert$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The root needs $$9 - x^2 \ge 0$$, so the domain is $$[-3, 3]$$. The function is a root of a polynomial, continuous on the whole domain. At the two ends only the side inside the domain is asked.

(b) The logarithm needs $$x^2 - 4 > 0$$: x below −2 or above 2. On those two stretches it is continuous. At −2 and at 2 the inside goes to 0 from above and the logarithm goes to −∞: infinite breaks at the ends of the domain.

(c) The bottom is $$(x - 3)(x + 2)$$, with the zeros 3 and −2. The top is 4 at 3 and −1 at −2, so at both places a number that is not 0 stands over 0: infinite breaks. Continuous everywhere else.

(d) Same bottom. At 3 the top is 5: an infinite break. At −2 the top is 0 as well. Away from −2 the function equals $$\tfrac{1}{x - 3}$$, and its limit at −2 is $$-\tfrac15$$: a hole. Continuous everywhere except at −2 and 3. The two suspects of one formula turned out to be of different kinds.

(e) $$\tan 2x$$ has breaks where $$\cos 2x = 0$$: at $$2x = \tfrac{\pi}{2} + k\pi$$, so at $$x = \tfrac{\pi}{4} + k \cdot \tfrac{\pi}{2}$$ for every whole number k. Infinite breaks. Continuous everywhere else.

(f) The bottom is 0 where $$e^x = 2$$, at x = ln 2 = 0.693. An infinite break. Continuous everywhere else.

(g) A function that decides. The whole-number part jumps wherever its input passes a whole number from below. $$x^2$$ reaches the whole number n at $$x = \pm\sqrt{n}$$. So there are jumps at ±1, $$\pm\sqrt2$$, $$\pm\sqrt3$$, ±2 and so on. At 0 there is none: near 0, $$x^2$$ lies between 0 and 1 on both sides, and its whole-number part is 0. The inside touches the whole number 0 and does not cross it.

(h) The absolute value of a polynomial: a continuous function of a continuous function. Continuous everywhere, with kinks at −1 and 1.

**Check.** (d) At x = −1.99: $$\tfrac{0.01}{3.9601 + 1.99 - 6} = \tfrac{0.01}{-0.0499} = -0.2004$$, close to $$-\tfrac15$$. (g) At x = 0.9 and at x = −0.9 the value is $$\lfloor 0.81 \rfloor = 0$$. At x = 1.1 it is $$\lfloor 1.21 \rfloor = 1$$.

**Answer:** (a) on $$[-3, 3]$$. (b) for x < −2 and for x > 2. (c) everywhere except −2 and 3. (d) everywhere except −2, a hole, and 3. (e) everywhere except $$\tfrac{\pi}{4} + k \cdot \tfrac{\pi}{2}$$. (f) everywhere except ln 2. (g) everywhere except at $$\pm\sqrt{n}$$ for n = 1, 2, 3 and so on. (h) everywhere.

</details>

**4.** The equation $$e^{-x} = x$$ has no formula for its solution.

- (a) Show that it has exactly one solution, and that the solution lies between 0 and 1.
- (b) Halve until both ends of the interval round to the same number with two decimals. How many halvings did it take, and what is the solution to two decimals?
- (c) How many halvings from the interval $$[0, 1]$$ guarantee an error below one millionth?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Put $$f(x) = x - e^{-x}$$. It has no suspects and is continuous everywhere. $$f(0) = -1$$ and $$f(1) = 1 - 0.368 = 0.632$$. The sign changes, so there is a zero between 0 and 1.

Only one: as x grows, x grows and $$e^{-x}$$ shrinks, so $$x - e^{-x}$$ grows. f is increasing and cannot be 0 twice.

(b)

| halving | middle | f there | zero lies between |
| --- | --- | --- | --- |
| 1 | 0.5 | −0.107 | 0.5 and 1 |
| 2 | 0.75 | 0.278 | 0.5 and 0.75 |
| 3 | 0.625 | 0.090 | 0.5 and 0.625 |
| 4 | 0.5625 | −0.007 | 0.5625 and 0.625 |
| 5 | 0.59375 | 0.041 | 0.5625 and 0.59375 |
| 6 | 0.578125 | 0.017 | 0.5625 and 0.578125 |
| 7 | 0.5703125 | 0.005 | 0.5625 and 0.5703125 |
| 8 | 0.56640625 | −0.001 | 0.56640625 and 0.5703125 |

After seven halvings the ends are 0.5625 and 0.5703, which round to 0.56 and 0.57. The answer to two decimals is still open. After the eighth they are 0.5664 and 0.5703, and both round to 0.57.

(c) The error of the middle after n halvings is at most $$\tfrac{1}{2^{\,n+1}}$$. It is below $$10^{-6}$$ when $$2^{\,n+1}$$ is above a million. $$2^{19} = 524{,}288$$ and $$2^{20} = 1{,}048{,}576$$, so n + 1 = 20.

**Check.** The solution is 0.567143. $$e^{-0.567143} = 0.567143$$.

**Answer:** (a) $$f(x) = x - e^{-x}$$ is continuous and increasing, negative at 0 and positive at 1. (b) Eight halvings; 0.57. (c) 19.

</details>

### In the wild

**5.** A kilogram of ice is taken out of a freezer at −20 °C and heated. Warming a kilogram of ice by one degree takes 2.1 kilojoules. Melting it at 0 °C takes 334 kilojoules, and during the melting the temperature stays at 0 °C. Warming a kilogram of water by one degree takes 4.19 kilojoules.

- (a) Let Q(T) be the heat that has gone in when the kilogram has reached the temperature T, for T between −20 and 40 but not T = 0. Write Q as a function in pieces. What kind of break does it have at 0?
- (b) Now the other way round. Let T(Q) be the temperature after the heat Q has gone in, for Q from 0 to 500 kilojoules. Write it in pieces. Is it continuous?
- (c) A thermometer in the pot shows exactly 0 °C. How much heat has gone in?
- (d) A sensor is good to half a degree either way. It reads −0.3 °C in one pot and 20.0 °C in another. How uncertain is the heat that has gone in, in each pot?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Below 0 the ice has been warmed from −20 to T: $$Q(T) = 2.1\,(T + 20)$$. Above 0 it has been warmed to 0, which takes 2.1 · 20 = 42, then melted, then warmed as water: $$Q(T) = 42 + 334 + 4.19\,T = 376 + 4.19\,T$$.

At 0 the limit from the left is 42 and the limit from the right is 376. A jump of 334 kilojoules, the heat of melting.

(b) For Q up to 42 the ice warms: $$T = \tfrac{Q}{2.1} - 20$$. From 42 to 376 it melts: T = 0. Above 376 the water warms: $$T = \tfrac{Q - 376}{4.19}$$.

The joints: at Q = 42 the first piece gives $$\tfrac{42}{2.1} - 20 = 0$$ and the second gives 0. At Q = 376 the second gives 0 and the third gives $$\tfrac{0}{4.19} = 0$$. Both joints meet. T(Q) is continuous everywhere, with two kinks and a flat stretch between them.

(c) It cannot be decided. Any amount from 42 to 376 kilojoules gives the reading 0 °C. The reading says that the pot holds ice, water or a mixture of both at the melting point, and nothing about how far the melting has gone.

(d) First pot: the true temperature lies between −0.8 and 0.2. At −0.8 the heat is 2.1 · 19.2 = 40.32. At 0.2 it is 376 + 4.19 · 0.2 = 376.84. The heat is uncertain by 336.5 kilojoules, more than the whole heat of melting.

Second pot: between 19.5 and 20.5 the heat runs from 376 + 4.19 · 19.5 = 457.705 to 376 + 4.19 · 20.5 = 461.895, a spread of 4.19 kilojoules.

The same sensor, with the same error, is eighty times worse in the first pot. Its reading straddles a jump of Q.

**Check.** The two descriptions fit together: a jump of the one function is a flat stretch of the other. Q(T) leaps over the values from 42 to 376 at T = 0, and T(Q) stays at 0 for exactly those values.

{% include figure.html name="con-melt" caption="The same kilogram, read in two directions. On the left the heat that has gone in, against the temperature: it jumps at the melting point. On the right the temperature against the heat: it is continuous and stays flat while the ice melts." %}

**Answer:** (a) $$Q = 2.1\,(T + 20)$$ below 0 and $$Q = 376 + 4.19\,T$$ above; a jump of 334 at 0. (b) $$T = \tfrac{Q}{2.1} - 20$$, then 0, then $$\tfrac{Q - 376}{4.19}$$; continuous. (c) Cannot be decided: between 42 and 376 kilojoules. (d) By 336.5 kilojoules in the first pot and by 4.19 in the second.

</details>

**6.** The car dealer of lesson 8.2 lends 12,000 over 48 months. At the monthly interest rate r the monthly payment is

$$A(r) = \frac{12000\,r}{1 - (1 + r)^{-48}}$$

and lesson 8.2 found that A(r) goes to 250 as r goes to 0. A second dealer asks for 48 payments of 280. A customer wants to know what monthly rate that is, and writes a program that halves the interval from r = 0 to r = 0.01.

- (a) The program stops with an error at its first step. Why? Repair the function.
- (b) Show that the repaired function takes the value 280 somewhere between 0 and 0.01. Use A(0.01) = 316.01.
- (c) Carry out six halvings with these values: A(0.005) = 281.82, A(0.0025) = 265.61, A(0.00375) = 273.64, A(0.004375) = 277.71, A(0.0046875) = 279.76, A(0.00484375) = 280.79. Between which rates does the answer lie?
- (d) A friend avoids the error in another way: she starts the interval at $$r = 10^{-15}$$ in place of 0. Her computer says that the payment there is about 225. That cannot be right, since every payment must be above 250. What happened?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At r = 0 the formula is 0 divided by 1 − 1 = 0. The function has a hole there, and the machine refuses to divide by zero. The limit exists and is 250, so the hole can be repaired: define A(0) = 250. In the program that is one line, "if r is 0, return 250". The repaired function is continuous at 0. Everywhere else on the interval it is a quotient of continuous functions whose bottom is not 0.

(b) The repaired A is continuous on $$[0, 0.01]$$, with A(0) = 250 and A(0.01) = 316.01. The number 280 lies between them, so by the intermediate value theorem there is a rate in the interval at which the payment is 280.

(c)

| halving | middle | A there | compared with 280 | answer lies between |
| --- | --- | --- | --- | --- |
| 1 | 0.005 | 281.82 | above | 0 and 0.005 |
| 2 | 0.0025 | 265.61 | below | 0.0025 and 0.005 |
| 3 | 0.00375 | 273.64 | below | 0.00375 and 0.005 |
| 4 | 0.004375 | 277.71 | below | 0.004375 and 0.005 |
| 5 | 0.0046875 | 279.76 | below | 0.0046875 and 0.005 |
| 6 | 0.00484375 | 280.79 | above | 0.0046875 and 0.00484375 |

The rate lies between 0.469% and 0.484% a month. The program, carried on, gives 0.4724% a month, which is 5.67% a year when multiplied by 12.

(d) Cancellation, as in lesson 8.3. A computer keeps about 16 digits. The number $$1 + 10^{-15}$$ is stored with its last digit rounded, as $$1 + 1.11 \cdot 10^{-15}$$. Next to 1 that error is nothing. But the bottom $$1 - (1 + r)^{-48}$$ is a difference of two numbers that agree in nearly all their digits. The subtraction takes the 1 away, and the error of the last digit is now 11% of what is left. The bottom is too large by the factor 1.11, and the payment comes out as $$\tfrac{250}{1.11} = 225$$.

So the hole at r = 0 is surrounded by a zone in which the formula is right on paper and wrong in the machine. Stepping just beside the hole does not help. A careful program uses a stand-in for very small rates. One that works is $$250 + 6125\,r$$. (For n payments the number is the payment without interest times $$\tfrac{n+1}{2}$$, here 250 · 24.5. Stage 9 shows how such a line is found.) At r = 0.000001 it gives 250.006125, and the formula, which is still accurate there, gives 250.0061.

**Check.** (c) The middle of the last interval is 0.004766, and the program's 0.004724 lies in the interval. At that rate the formula gives A = 280.00.

**Answer:** (a) 0 divided by 0 at r = 0; set A(0) = 250. (b) 280 lies between A(0) = 250 and A(0.01) = 316.01, and A is continuous. (c) Between 0.0046875 and 0.00484375. (d) Cancellation in the bottom of the fraction.

</details>

**7.** Find the mistake in each argument.

- (a) "Let $$f(x) = e^x - 3x$$. Then f(0) = 1 and f(2) = 1.39. Both are positive, so the equation $$e^x = 3x$$ has no solution between 0 and 2."
- (b) "The function $$g(x) = \tfrac{x^2 + 1}{x^2 - 2}$$ is given by one formula, so it is continuous. g(1) = −2 and g(2) = 2.5. By the intermediate value theorem, g has a zero between 1 and 2."
- (c) "h is continuous on $$[0, 4]$$, with h(0) = −1 and h(4) = 3. So h has exactly one zero. Since 0 is a quarter of the way from −1 to 3, the zero is a quarter of the way from 0 to 4, at x = 1."
- (d) "The numbers $$x_n = 3 - \tfrac1n$$ go to 3. So their whole-number parts $$\lfloor x_n \rfloor$$ go to $$\lfloor 3 \rfloor = 3$$."

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Equal signs at the ends prove nothing. In the middle, f(1) = e − 3 = −0.28. So the sign changes between 0 and 1 and again between 1 and 2, and since f is continuous the equation has at least two solutions between 0 and 2. They are 0.619 and 1.512.

(b) "One formula" gives continuity only where the formula has a value. The bottom is 0 at $$\sqrt2 = 1.414$$, which lies between 1 and 2. The function has an infinite break there, and the theorem does not apply. In fact g has no zero anywhere: a fraction is 0 only where its top is, and $$x^2 + 1$$ is never 0.

(c) Two mistakes. The theorem gives at least one zero, not exactly one. And it does not say where. Placing the zero a quarter of the way along assumes that the graph is a straight line. A function with $$h(x) = -1$$ on $$[0, 3]$$ and a steep climb at the end fits the data and has its zero between 3 and 4.

(d) The whole-number part has a jump at 3, and a limit may not be pulled through a function at a break. Every $$x_n$$ lies between 2 and 3, so every $$\lfloor x_n \rfloor$$ is 2, and the limit is 2.

**Check.** (a) $$e^{0.619} = 1.857$$ and 3 · 0.619 = 1.857. (d) $$x_{10} = 2.9$$, with the whole-number part 2.

**Answer:** (a) Equal signs do not rule out zeros; there are two. (b) g has an infinite break at $$\sqrt2$$, and no zero. (c) "At least one", and no position. (d) The limit is 2, because the whole-number part jumps at 3.

</details>

**8.** Halley's comet has the eccentricity e = 0.967. Lesson 8.5 solved Kepler's equation $$E = M + e \sin E$$ by the rule $$E_{n+1} = M + e \sin E_n$$, and found that the rule can be slow. Take M = 0.05, a moment shortly after the comet's closest approach to the Sun.

- (a) Put $$f(E) = E - e \sin E - M$$. Show that f has a zero between M and M + e. Use sin 0.05 = 0.04998 and sin 1.017 = 0.8505.
- (b) How many halvings of that interval guarantee an error below $$10^{-6}$$?
- (c) A program counts the steps that the rule of lesson 8.5 needs for the same accuracy: 207 steps for M = 0.01, 68 steps for M = 0.05, and 12 steps for M = 1. How many halvings does bisection need in each of the three cases?
- (d) Problem 5 of lesson 8.5 showed that one step of the rule multiplies the error by about $$e \cos E^*$$, where $$E^*$$ is the solution. The solutions are 0.2377, 0.5797 and 1.9114. Compute the three factors, and compare each with the factor of bisection. Which method would you build into a program that has to work for every comet at every moment?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) f is continuous everywhere: no bottom, no joint. At the left end, $$f(M) = M - e \sin M - M = -0.967 \cdot 0.04998 = -0.0483$$. At the right end, $$f(M + e) = e - e \sin(M + e) = 0.967\,(1 - 0.8505) = 0.1446$$. The signs differ, so f has a zero between 0.05 and 1.017.

(b) The interval has the length e = 0.967. The error after n halvings is at most $$\tfrac{0.967}{2^{\,n+1}}$$, which is below $$10^{-6}$$ when $$2^{\,n+1}$$ is above 967,000. $$2^{19} = 524{,}288$$ is too small and $$2^{20} = 1{,}048{,}576$$ is enough. So n = 19.

(c) 19 every time. For every M the interval from M to M + e has the same length, and nothing else enters the count.

(d) The factors are 0.967 · cos 0.2377 = 0.940, 0.967 · cos 0.5797 = 0.809 and 0.967 · cos 1.9114 = −0.323. Bisection has the factor 0.5 in every case.

For M = 0.01 and M = 0.05 the rule's factor is closer to 1 than 0.5 is, and the rule is slower: 207 and 68 steps against 19. For M = 1 the factor has the size 0.323, smaller than 0.5, and the rule is faster: 12 steps against 19.

For a program that must never fail, bisection is the safe choice: 19 steps, always. A better program tries the faster method and falls back on halving whenever the fast step does not shrink the interval by at least half. Lesson 9.16 supplies a method that is far faster than both when it works.

**Check.** (b) $$\tfrac{0.967}{2^{20}} = 9.2 \cdot 10^{-7}$$, just below $$10^{-6}$$. (d) The rule's step counts fit its factors: $$0.809^{68} = 5.5 \cdot 10^{-7}$$.

**Answer:** (a) f(0.05) = −0.0483 and f(1.017) = 0.1446, and f is continuous. (b) 19. (c) 19, 19 and 19. (d) 0.940, 0.809 and −0.323 against 0.5; bisection, or a fast method that falls back on bisection.

</details>

**9.** A weather station records the direction from which the wind blows as a number of degrees from 0 to 360, measured clockwise from north. Five readings within ten minutes are 350°, 355°, 5°, 10° and 20°. The station's program reports their mean.

- (a) What does the program report? From where does the wind blow in truth?
- (b) The direction of the wind changes gradually. Explain, with the word "continuous", what goes wrong.
- (c) Repair the mean for these five readings by writing each direction as a number between −180 and 180.
- (d) A repair that works for any readings: replace each direction θ by its arrow of length 1, with the north part cos θ and the east part sin θ, take the mean of the arrows, and report the direction of the mean arrow. Do it for the five readings. Use cos 350° = 0.9848, cos 355° = 0.9962, cos 5° = 0.9962, cos 10° = 0.9848, cos 20° = 0.9397, and sin 350° = −0.1736, sin 355° = −0.0872, sin 5° = 0.0872, sin 10° = 0.1736, sin 20° = 0.3420.
- (e) Two readings are 0° and 179°. Then 0° and 181°. What does the method of (d) report in each case? Is that a fault of the method?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\tfrac{350 + 355 + 5 + 10 + 20}{5} = \tfrac{740}{5} = 148$$. The program reports 148°, a wind from the south-east. All five readings lie within 20° of north. The wind blows from the north.

(b) The direction itself is a point on a circle, and it changes continuously. The number that stands for it does not: as the wind turns through north, the number jumps from just below 360 to just above 0. The function "direction to number" has a jump of 360 at north. The mean is computed from the numbers, and two directions that are close together, such as 355° and 5°, have numbers that are far apart.

(c) Write 350° as −10° and 355° as −5°. Then the mean is $$\tfrac{-10 - 5 + 5 + 10 + 20}{5} = \tfrac{20}{5} = 4$$: a wind from 4°, just east of north. This moves the jump of the numbering from north to south, where none of these readings is. It fails in the same way for winds from the south.

(d) The north parts add up to 0.9848 + 0.9962 + 0.9962 + 0.9848 + 0.9397 = 4.9017. The east parts add up to −0.1736 − 0.0872 + 0.0872 + 0.1736 + 0.3420 = 0.3420. The mean arrow has the north part 0.9803 and the east part 0.0684. Its direction is the angle whose tangent is $$\tfrac{0.0684}{0.9803} = 0.0698$$, which is 4.0°. The cosine and the sine are continuous all the way round, so nearby directions get nearby arrows, wherever they point.

(e) For 0° and 179° the arrows are (1, 0) and (−0.99985, 0.01745), north part first. The mean arrow is (0.00008, 0.00873). It points almost exactly east: 89.5°. For 0° and 181° the mean arrow is (0.00008, −0.00873), pointing almost exactly west: 270.5°.

A change of 2° in one reading swings the answer by 181°. That is a break, and this time it is no fault of the method. Winds from the north and from the south have no mean direction, and near that case every answer is fragile. The mean arrow says so: its length is 0.0087, where five agreeing readings gave 0.98. A good program reports that length along with the direction.

**Check.** (d) The arrow method agrees with the repaired mean of (c): 4.0° against 4°. They need not agree exactly, and for readings that are spread more widely they differ.

**Answer:** (a) 148°; the wind is from the north. (b) The number for a direction jumps by 360 at north. (c) 4°. (d) 4.0°. (e) 89.5° and 270.5°: opposite winds have no mean direction, and the short mean arrow shows it.

</details>

**10.** A walker leaves a car park at the altitude 600 metres at 8:00 and reaches a hut at 1,900 metres at 16:00. Next morning she leaves the hut at 8:00, takes a different path down and is back at the car park at 14:00. Neither path goes below the car park or above the hut.

- (a) Show that there is a time of day between 8:00 and 14:00 at which she was at exactly the same altitude on both days.
- (b) On the way up she rested at 1,200 metres from 11:00 to 12:00. A friend concludes: "Then the time of (a) lies in that hour." Does it?
- (c) On the second day she rides a cable car for part of the way down. Does the argument of (a) survive?
- (d) Suppose that she had stayed in the hut and set out only at 17:00 on the second day. Does the argument of (a) still work with the two walks? Is there still a time of day at which she was at the same altitude on both days?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Let u(t) be her altitude at the time t on the first day, and d(t) on the second, for t from 8 to 14. Both are continuous, because a walker does not leap from one altitude to another. Invent the difference $$g(t) = u(t) - d(t)$$, which is continuous as well.

At 8:00, g = 600 − 1900 = −1,300. At 14:00, d is 600, and u is at least 600, since the path never goes below the car park. So g(14) is at least 0. If it is 0, the time is 14:00. If it is positive, g changes sign between 8 and 14, and there is a time at which g is 0. At that time u = d.

(b) It cannot be decided from what is given. The theorem says that the time exists and not where it is. If she walked down fast and was already below 1,200 metres at 11:00, then g is positive at 11:00, and the altitudes were equal before 11:00. If she was still above 1,200 metres at noon, g is negative at noon, and they were equal after noon. Her descent was at 1,200 metres at some moment, but whether that moment lies between 11:00 and 12:00 depends on the descent.

(c) Yes. A cable car changes the altitude quickly, and still continuously: it passes through every altitude between its two stations. The argument asks for continuity and for nothing else. It never used the speed.

(d) The argument fails. No time of day belongs to both walks, so the difference of the two walks is not defined anywhere. The recipe needs an interval on which both functions have values. And still there is such a time, for a simpler reason: from 16:00 to 17:00 she was in the hut on the first day and in the hut on the second. An argument that fails does not make the statement false.

**Check.** A sketch makes (a) plain: plot both altitudes against the time of day. One curve starts at the bottom and ends at the top or on the way there, the other starts at the top and ends at the bottom. They must cross.

**Answer:** (a) $$g = u - d$$ is continuous, −1,300 at 8:00 and at least 0 at 14:00. (b) Cannot be decided. (c) Yes. (d) The argument fails, and the time exists all the same: from 16:00 to 17:00 she was in the hut on both days.

</details>

### Stretch

**11.** A fixed point of a function f is a number x with f(x) = x (lesson 5.6).

- (a) Let f be continuous on $$[0, 1]$$, with all its values in $$[0, 1]$$. Prove that f has a fixed point.
- (b) The cosine has cos 0 = 1 and cos 1 = 0.5403, and it is decreasing between 0 and 1. Conclude that the equation cos x = x has a solution.
- (c) Show by three examples that none of the demands can be dropped: one function with a break, one on an interval that lacks an end, and one whose values leave the interval. None of the three may have a fixed point.
- (d) The theorem promises a fixed point. Does it promise that the rule $$x_{n+1} = f(x_n)$$ of lesson 5.6 finds it? Test your answer on f(x) = 1 − x, and on the lake of lesson 8.5, $$f(x) = 3.2\,x\,(1 - x)$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Follow the recipe of Step 6. "f(x) = x" becomes "g(x) = 0" with $$g(x) = f(x) - x$$, a difference of continuous functions. At 0, g(0) = f(0), which is at least 0 because the values of f lie in $$[0, 1]$$. At 1, g(1) = f(1) − 1, which is at most 0 for the same reason. If one of the two is 0, that end is a fixed point. If not, g(0) is positive and g(1) is negative, and g has a zero between them.

(b) On $$[0, 1]$$ the cosine is continuous and decreasing from 1 to 0.5403. So all its values there lie between 0.5403 and 1, inside $$[0, 1]$$. By (a) it has a fixed point. Lesson 6.9 computed it: 0.7391.

(c) A break: f(x) = 1 for $$x < \tfrac12$$ and f(x) = 0 for $$x \ge \tfrac12$$. Below $$\tfrac12$$ the value 1 is not x, and from $$\tfrac12$$ on the value 0 is not x.

An interval without an end: $$f(x) = \tfrac{x + 1}{2}$$ on the interval from 0 to 1 with 1 left out. It is continuous, and its values lie between $$\tfrac12$$ and 1, with 1 left out. The equation $$\tfrac{x + 1}{2} = x$$ has the one solution x = 1, which does not belong to the interval.

Values that leave: f(x) = x + 1 on $$[0, 1]$$. It is continuous, and x + 1 = x has no solution.

(d) No. Existence is one thing, and a method that finds the point is another.

For f(x) = 1 − x the fixed point is $$\tfrac12$$. Start the rule at 0.2: it gives 0.8, 0.2, 0.8 and so on for ever.

For the lake, $$3.2\,x\,(1 - x)$$ is continuous on $$[0, 1]$$, and its values lie between 0 and its largest value 3.2 · 0.25 = 0.8. The theorem gives a fixed point. There are two: 0, and $$1 - \tfrac{1}{3.2} = 0.6875$$. Lesson 8.5 showed that the shares of this lake never settle on either.

**Check.** (b) cos 0.7391 = 0.7391. (d) $$3.2 \cdot 0.6875 \cdot 0.3125 = 0.6875$$.

**Answer:** (a) $$g(x) = f(x) - x$$ is at least 0 at 0 and at most 0 at 1. (b) The cosine maps $$[0, 1]$$ into itself. (c) For example a step from 1 to 0, $$\tfrac{x + 1}{2}$$ without the end 1, and x + 1. (d) No: 1 − x and the lake both have fixed points that the rule does not reach.

</details>

**12.** Two functions that defeat the picture of the pen.

- (a) Let $$s(x) = \sin\tfrac1x$$ for $$x \ne 0$$ and s(0) = 0. Show that on every interval $$[0, w]$$, however short, s takes every value between −1 and 1. Is s continuous at 0? What does this say about the sentence "a function that skips no value is continuous"?
- (b) Let t(x) = x if x is a fraction, and t(x) = 0 if it is not. Show that t is continuous at 0. Show that it is not continuous at any other place. You may use that every interval contains fractions and numbers that are not fractions.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Let w be any positive number. Choose a whole number n so large that $$\tfrac{1}{2\pi n}$$ is below w. As x runs from $$\tfrac{1}{2\pi n + 2\pi}$$ up to $$\tfrac{1}{2\pi n}$$, the number $$\tfrac1x$$ runs down from $$2\pi n + 2\pi$$ to $$2\pi n$$, through one full period of the sine. On that stretch s is continuous, since its only suspect is 0. Its values there include 1 and −1. By the intermediate value theorem they include every number in between. So already this small piece of $$[0, w]$$ gives every value from −1 to 1.

s is not continuous at 0, because it has no limit there (lesson 8.2). The value s(0) = 0 changes nothing about that.

So the sentence is false. The theorem says: continuous, therefore no value skipped. The reverse does not hold. This function skips no value on any interval and has a break.

(b) At 0: for every x, $$\lvert t(x) \rvert \le \lvert x \rvert$$, since t(x) is either x or 0. As x goes to 0, both walls $$-\lvert x \rvert$$ and $$\lvert x \rvert$$ go to 0, so by the squeeze t(x) goes to 0. And t(0) = 0. The limit is the value.

At a place a that is not 0: every window around a contains fractions, where t is close to a, and numbers that are not fractions, where t is 0. Draw a band around t(a) that is narrower than half the size of a. If t(a) = a, the points with the value 0 lie outside the band. If t(a) = 0, the points with values near a lie outside it. No window keeps the graph inside the band. So t is not continuous at a.

**Check.** (a) With n = 1 the stretch runs from $$\tfrac{1}{4\pi} = 0.0796$$ to $$\tfrac{1}{2\pi} = 0.1592$$. At $$x = \tfrac{1}{2.5\pi} = 0.1273$$ the value is $$\sin 2.5\pi = 1$$, and at $$x = \tfrac{1}{3.5\pi} = 0.0909$$ it is $$\sin 3.5\pi = -1$$.

**Answer:** (a) Every period of $$\sin\tfrac1x$$ near 0 gives all values from −1 to 1. s has a break at 0, so "skips no value" does not imply "continuous". (b) $$\lvert t(x) \rvert \le \lvert x \rvert$$ gives continuity at 0. Elsewhere the values near a and the values 0 are mixed in every window.

</details>

**13.** A runner finishes a marathon, 42.195 kilometres, in exactly 3 hours. Let d(t) be the distance that she has covered after t hours. It is continuous, with d(0) = 0 and d(3) = 42.195.

- (a) Her average is 14.065 kilometres in an hour. Show that there is a stretch of exactly one hour, somewhere in the race, in which she covered exactly 14.065 kilometres.
- (b) Must there also be a stretch of exactly two hours in which she covered exactly 28.13 kilometres? Test your answer on the race $$d(t) = 14.065\,t + 1.5\left(\sin^2\tfrac{\pi t}{2} - \tfrac{t}{3}\right)$$.
- (c) What is the difference between one hour and two?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Invent the function $$g(t) = d(t + 1) - d(t) - 14.065$$ for t from 0 to 2: the distance covered in the hour that starts at t, minus the average. It is continuous. A zero of g is an hour of the kind asked for.

Add its values at 0, 1 and 2. The distances of the three hours add up to the whole race:

$$\begin{aligned} g(0) + g(1) + g(2) &= d(3) - d(0) \\[4pt] &\quad {} - 3 \cdot 14.065 \\[4pt] &= 42.195 - 42.195 \\[4pt] &= 0 \end{aligned}$$

Three numbers with the sum 0 are either all 0, or one of them is positive and another is negative. In the first case every one of the three hours will do. In the second, g changes sign between two of the places 0, 1 and 2, and it has a zero between them.

(b) No. Check the race that is given. $$d(0) = 0$$. At t = 3, $$\sin^2\tfrac{3\pi}{2} = 1$$, so $$d(3) = 42.195 + 1.5\,(1 - 1) = 42.195$$. It is a race of the right length.

Now a stretch of two hours. Raising t by 2 raises $$\tfrac{\pi t}{2}$$ by π, and $$\sin^2$$ has the period π. So the $$\sin^2$$ parts cancel:

$$\begin{aligned} d(t + 2) - d(t) &= 14.065 \cdot 2 + 1.5 \cdot \left(-\tfrac23\right) \\[4pt] &= 28.13 - 1 \\[4pt] &= 27.13 \end{aligned}$$

for every t. Every stretch of two hours in this race covers 27.13 kilometres, and none covers 28.13.

Is it a possible race? She must never run backwards. For two moments u < v the first part of d grows by 14.065 (v − u). The $$\sin^2$$ part changes by $$1.5\,(\sin a - \sin b)(\sin a + \sin b)$$ with $$a = \tfrac{\pi v}{2}$$ and $$b = \tfrac{\pi u}{2}$$. The first bracket has at most the size $$a - b = \tfrac{\pi}{2}(v - u)$$ (lesson 8.3) and the second at most the size 2. So this part falls by at most $$1.5\pi\,(v - u)$$, which is less than 4.713 (v − u). The last part falls by 0.5 (v − u). Together, $$d(v) - d(u) \ge (14.065 - 4.713 - 0.5)(v - u) = 8.852\,(v - u)$$, which is positive. She always moves forward.

(c) Three stretches of one hour, laid end to end, make up the race exactly. That is what forced their distances to add up to the total in (a), and so kept them from being all above the average or all below it. Stretches of two hours cannot be laid end to end to fill three hours, and nothing ties their distances to the total.

The same proof works for a half, a third, a quarter of any race and so on, and for nothing else: for every other length of stretch there is a race, built like the one in (b), that avoids the average on every stretch of that length.

**Check.** (b) In this race the hours that start at 0, 1 and 2 cover 15.065, 12.065 and 15.065 kilometres, which add up to 42.195. The first is above the average and the second below, so somewhere between them there is an hour with exactly 14.065, as (a) promised.

**Answer:** (a) $$g(t) = d(t + 1) - d(t) - 14.065$$ has $$g(0) + g(1) + g(2) = 0$$. (b) No: in the given race every stretch of two hours covers 27.13 kilometres. (c) One hour fits into three hours a whole number of times, and two hours do not.

</details>

## In a paper

Martin Arjovsky, Soumith Chintala and Léon Bottou, "Wasserstein GAN", 2017. The quotations follow the third version of the preprint, of December 2017.

The paper is about machines that learn to produce pictures that look like real ones. Such a machine has settings, thousands of numbers that the paper collects in the letter θ. For each choice of θ it produces pictures with certain frequencies, and the paper writes $$\mathbb{P}_\theta$$ for that pattern of frequencies, the machine's distribution. The real pictures have a pattern of their own, $$\mathbb{P}_r$$. Learning means changing θ in small steps so that $$\mathbb{P}_\theta$$ comes closer to $$\mathbb{P}_r$$. For that the machine needs one number that says how far apart the two are. It is called the loss, and at every step the machine moves θ a little in the direction in which the loss falls.

There are several ways to measure how far apart two distributions are, and the paper asks which one to use. Its answer rests on the word of this lesson. From the introduction:

> In order to optimize the parameter θ, it is of course desirable to define our model distribution $$\mathbb{P}_\theta$$ in a manner that makes the mapping $$\theta \mapsto \mathbb{P}_\theta$$ continuous. Continuity means that when a sequence of parameters $$\theta_t$$ converges to θ, the distributions $$\mathbb{P}_{\theta_t}$$ also converge to $$\mathbb{P}_\theta$$.

The second sentence is the definition of this lesson, said with sequences: when the inputs go to a place, the outputs go to the output of that place. The proof of the intermediate value theorem used continuity in exactly this form. A few lines on, the paper says what it wants the continuity for:

> If ρ is our notion of distance between two distributions, we would like to have a loss function $$\theta \mapsto \rho(\mathbb{P}_\theta, \mathbb{P}_r)$$ that is continuous, and this is equivalent to having the mapping $$\theta \mapsto \mathbb{P}_\theta$$ be continuous when using the distance between distributions ρ.

Then comes an example that is small enough to do by hand. The real distribution $$\mathbb{P}_0$$ puts its points on the vertical line through 0, at heights spread evenly between 0 and 1. The machine has a single setting θ and puts its points on the vertical line through θ, spread in the same way. It has learned perfectly when θ = 0. The paper compares four measures of distance: the Earth-Mover distance W, which is the one it proposes, the Jensen-Shannon divergence JS, the Kullback-Leibler divergence KL, and the total variation distance δ. It states their values without a calculation:

$$\begin{aligned} &W(\mathbb{P}_0, \mathbb{P}_\theta) = \lvert \theta \rvert \\[4pt] &JS(\mathbb{P}_0, \mathbb{P}_\theta) = \log 2 \text{ if } \theta \ne 0, \text{ and } 0 \text{ if } \theta = 0 \end{aligned}$$

and in the same way KL is +∞ if θ is not 0 and 0 if it is, and δ is 1 if θ is not 0 and 0 if it is. Its conclusion:

> Example 1 gives us a case where we can learn a probability distribution over a low dimensional manifold by doing gradient descent on the EM distance. This cannot be done with the other distances and divergences because the resulting loss function is not even continuous.

A theorem then makes the example general. Its first statement reads:

> If g is continuous in θ, so is $$W(\mathbb{P}_r, \mathbb{P}_\theta)$$.

Here g is the rule by which the machine turns its settings into pictures. The second statement is about slopes and belongs to Stage 9. The third reads:

> Statements 1-2 are false for the Jensen-Shannon divergence $$JS(\mathbb{P}_r, \mathbb{P}_\theta)$$ and all the KLs.

{% include figure.html name="con-loss" caption="The two losses of the paper's example as functions of the setting θ. The Earth-Mover distance falls steadily towards the goal at 0. The Jensen-Shannon divergence has the same value everywhere except at the goal itself." %}

**Do it by hand.** The heights play no part in the example, since both lines carry the same heights. So simplify: a distribution is a way to spread one unit of sand over places on a line. $$\mathbb{P}_0$$ is all the sand at the place 0, and $$\mathbb{P}_\theta$$ is all the sand at the place θ. Take θ different from 0.

*Earth-Mover.* This distance is the least work needed to turn one heap into the other, counting amount times distance. One unit has to go from θ to 0: $$W = 1 \cdot \lvert \theta \rvert = \lvert \theta \rvert$$.

*Total variation.* This is the largest difference between the shares that the two distributions give to one and the same set of places. Take the place 0 alone: $$\mathbb{P}_0$$ gives it the share 1, and $$\mathbb{P}_\theta$$ the share 0. The difference is 1, and no difference of shares can be larger. So δ = 1, however small θ is.

*Kullback-Leibler.* For sand at separate places, $$KL(P \,\Vert\, Q)$$ adds up, over the places where P has sand, the terms $$p \ln\tfrac{p}{q}$$, with p and q for the shares of P and Q at the place. $$\mathbb{P}_0$$ has its sand at 0, with p = 1, and there q = 0. The term asks for $$\ln\tfrac10$$. No number serves, and the paper writes +∞.

*Jensen-Shannon.* This one compares both distributions with their mixture M, which has half the sand at 0 and half at θ. At the place 0, $$\mathbb{P}_0$$ has p = 1 and M has $$q = \tfrac12$$:

$$KL(\mathbb{P}_0 \,\Vert\, M) = 1 \cdot \ln\frac{1}{1/2} = \ln 2 = 0.693$$

and $$KL(\mathbb{P}_\theta \,\Vert\, M) = \ln 2$$ in the same way. Now the two have to be combined, and here the paper does not agree with itself. Its definition, just before the example, reads $$JS = KL(\mathbb{P}_r \Vert \mathbb{P}_m) + KL(\mathbb{P}_g \Vert \mathbb{P}_m)$$, the plain sum. That gives 2 ln 2 = 1.386. The example says log 2, which is half of that. The usual definition of this divergence takes half of each term, and it gives ln 2. And in its section on experiments the paper itself calls log 2 "the highest value taken by the JS distance". So the definition has lost a factor $$\tfrac12$$ on the way to print. Does the conclusion depend on it? No. A loss that is 0 at the goal and 1.386 everywhere else has the same break as one that is 0 at the goal and 0.693 everywhere else.

Now name the breaks, with θ as the input. The Earth-Mover distance $$\lvert \theta \rvert$$ is continuous everywhere, with a kink at 0. JS and δ have a limit at 0, namely ln 2 and 1, and a value at 0 that differs from it, namely 0. That is the first row of the table of Step 2: a point out of place. But this is one that nobody may repair, because the value 0 at θ = 0 is the whole meaning of a distance: a thing has the distance 0 from itself. KL is not a number at all away from the goal.

And see what the machine sees. It stands at θ = 1 and tries θ = 0.9. Under JS the loss was 0.693 and is 0.693. Nothing has changed, and the machine has no reason to prefer 0.9 to 1.1. Under the Earth-Mover distance the loss falls from 1 to 0.9, and the machine knows which way to go. A loss whose only change sits in one point says nothing until the answer is already exactly right.

**Read the claims closely.**

*"Does not converge at all".* About the same example the paper says that when $$\theta_t$$ goes to 0, the sequence of distributions "converges to $$\mathbb{P}_0$$ under the EM distance, but does not converge at all under either the JS, KL, reverse KL, or TV divergences". As a sequence of numbers, the JS values are ln 2, ln 2, ln 2 and so on, and that sequence converges, to ln 2. What does not happen is that the distance to $$\mathbb{P}_0$$ goes to 0, and that is what the paper means by converging. When a paper says that something converges, ask which sequence, and to what.

*"This is equivalent".* The second quotation says that a continuous loss and a continuous machine are the same thing. One half is true for every distance on which a detour is never shorter, as for W: if a small change of θ moves the machine's distribution by a small distance, its distance to $$\mathbb{P}_r$$ changes by no more than that. The other half is false as it stands. Let all the real sand lie at 0, and let the machine put all its sand at −1 for θ < 0 and at 1 for θ ≥ 0. The Earth-Mover loss is 1 for every θ, a constant, and the machine leaps from −1 to 1. Two distributions can be equally far from the goal and far from each other. The sentence becomes true if the loss has to be continuous for every possible $$\mathbb{P}_r$$. What the paper needs is the half that holds.

*"Not even continuous".* The word "even" is exact. For learning in small steps one would like more than continuity: a slope, which says how far to step. Continuity is the least that can be asked, and three of the four candidates fail it.

*"A usable gradient everywhere".* The caption of the paper's first figure says that the EM plot "is continuous and provides a usable gradient everywhere". A gradient is the slope of the loss, the subject of Stages 9 and 13. The function $$\lvert \theta \rvert$$ has a kink at 0, and at a kink there is no slope. The theorem is worded with more care than the caption: its second statement promises a slope "almost everywhere". Here the one place without a slope is the goal itself, where no further step is needed. Continuous is not smooth, and a careful theorem says so.

*"False for the Jensen-Shannon divergence".* Statement 1 is an inheritance rule, of the same family as the rule of Step 3: the loss is continuous if the machine is. Statement 3 says that the rule fails for JS. To show that a general rule fails, one case is enough (lesson 2.4), and the paper's appendix names it: the counterexample is Example 1. The machine there is the rule that sends θ and a height z to the point (θ, z), which is as continuous as a rule can be, and still JS jumps.

*Is JS always discontinuous?* No, and the exercise below shows a family along which it is continuous. The claim is about machines that move their sand from place to place. JS, KL and δ compare the shares place by place and take no notice of how far apart two places are. The Earth-Mover distance measures exactly that. Read "the loss is not continuous" with its subject: the loss as a function of the settings, for this kind of machine.

<details class="check" markdown="1">
<summary>Work it: sand that changes its shares, not its place</summary>

Keep $$\mathbb{P}_0$$, all the sand at the place 0. Compare it with a different family: $$R_t$$ has the share 1 − t of the sand at the place 0 and the share t at the place 1, for t from 0 to 1. So $$R_0$$ is $$\mathbb{P}_0$$.

- (a) Find the Earth-Mover distance and the total variation distance between $$\mathbb{P}_0$$ and $$R_t$$.
- (b) Find $$JS(\mathbb{P}_0, R_t)$$ for t strictly between 0 and 1, with the usual halves: half of $$KL(\mathbb{P}_0 \Vert M)$$ plus half of $$KL(R_t \Vert M)$$, where the mixture M has the share $$1 - \tfrac{t}{2}$$ at 0 and $$\tfrac{t}{2}$$ at 1. Compute it for t = 0.1 and t = 0.5.
- (c) Is JS continuous at t = 0 along this family?
- (d) At t = 1 the formula of (b) contains a term that has no value. Which? Repair it, and compare the result with the paper's example.
- (e) Why does JS behave so differently along the two families?

**Solution.**

(a) To turn $$R_t$$ into $$\mathbb{P}_0$$, the share t has to be carried from 1 to 0, over the distance 1: W = t. For the total variation, the place 1 alone gets the share 0 from $$\mathbb{P}_0$$ and t from $$R_t$$, and no set of places does better: δ = t.

(b) $$\mathbb{P}_0$$ has its sand at 0, where M has the share $$1 - \tfrac{t}{2}$$:

$$KL(\mathbb{P}_0 \,\Vert\, M) = \ln\frac{1}{1 - t/2}$$

$$R_t$$ has sand at both places:

$$\begin{aligned} KL(R_t \,\Vert\, M) &= (1 - t) \ln\frac{1 - t}{1 - t/2} \\[4pt] &\quad {} + t \ln\frac{t}{t/2} \\[4pt] &= (1 - t) \ln\frac{1 - t}{1 - t/2} + t \ln 2 \end{aligned}$$

For t = 0.1: the first is $$\ln\tfrac{1}{0.95} = 0.05129$$, and the second is $$0.9 \ln\tfrac{0.9}{0.95} + 0.1 \ln 2 = -0.04866 + 0.06931 = 0.02065$$. Half of each: JS = 0.036.

For t = 0.5: $$\ln\tfrac{1}{0.75} = 0.28768$$ and $$0.5 \ln\tfrac{0.5}{0.75} + 0.5 \ln 2 = -0.20273 + 0.34657 = 0.14384$$. JS = 0.216.

(c) Yes. As t goes to 0, the first KL goes to ln 1 = 0, because the logarithm is continuous at 1. In the second, $$(1 - t) \ln\tfrac{1 - t}{1 - t/2}$$ goes to 1 · ln 1 = 0 and t ln 2 goes to 0. So JS goes to 0, and its value at t = 0 is 0, since the two distributions are then the same. The limit is the value.

(d) The term $$(1 - t) \ln\tfrac{1 - t}{1 - t/2}$$ asks for 0 · ln 0 at t = 1, and ln 0 has no value. The term has a hole there. Its limit: with x = 1 − t going to 0 from above, the term is $$x \ln x - x \ln\!\left(\tfrac{1 + x}{2}\right)$$. The second part goes to 0 · ln 0.5 = 0. The first, x ln x, is $$-\tfrac{\ln u}{u}$$ with $$u = \tfrac1x$$, and it goes to 0 because the logarithm loses against every power (lesson 8.6). At x = 0.001 it is −0.0069. So the hole is repaired by the value 0, which is what authors mean when they write "0 log 0 = 0". Then at t = 1

$$JS = \tfrac12 \ln\frac{1}{0.5} + \tfrac12 \left(0 + \ln 2\right) = \ln 2 = 0.693$$

which is the value of the paper's example. It has to be: $$R_1$$ is all the sand at one place away from 0.

(e) Along $$R_t$$ the sand stays at two fixed places and only the shares change. JS looks at shares, and shares that change a little change JS a little. Along the paper's family the shares at every place change from 1 to 0 at once, however small the move is. JS sees two heaps at different places, and it cannot tell a move of a millimetre from a move of a mile.

**Check.** (b) The values rise from 0 at t = 0 through 0.036 and 0.216 to 0.693 at t = 1, with no leap. (d) x ln x at x = 0.1, 0.01 and 0.001 is −0.230, −0.046 and −0.0069.

**Answer:** (a) W = t and δ = t. (b) 0.036 and 0.216. (c) Yes. (d) The term (1 − t) ln(1 − t), repaired by the value 0; then JS = ln 2, as in the paper. (e) JS compares shares place by place. It is continuous when shares change gradually, and it jumps when sand moves to a new place.

</details>

## In code

Optional. Nothing later depends on it.

Step 5 said: always put the answer back into the function. The program below builds that habit into bisection. After the halving it looks at the values of f at the two ends of the last interval. If both are tiny, it has found a zero. If they are huge, an infinite break. If they are neither, the function has leapt across zero. The limits it uses, a millionth and a million, are rough, and the test is meant to raise a flag and not to prove anything. It is run on the engineer's post, first with her interval and then with the right one.

```python
"""Halving, with a look at the two ends of the interval."""
import math


def halve(f, a, b, steps):
    """Halve [a, b] that many times. f(a) and f(b) must differ in sign."""
    fa = f(a)
    for _ in range(steps):
        m = (a + b) / 2
        fm = f(m)
        if fm == 0:
            return m, m
        if (fa < 0) == (fm < 0):
            a, fa = m, fm
        else:
            b = m
    return a, b


def verdict(f, a, b):
    """A rough guess at what the halving closed in on."""
    size = max(abs(f(a)), abs(f(b)))
    if size < 1e-6:
        return "a zero"
    if size > 1e6:
        return "an infinite break"
    return "a jump"


def post(x):
    return math.tan(x) - x


if __name__ == "__main__":
    for a, b in ((1.0, 2.0), (4.0, 4.7)):
        print(f"from {a} to {b}")
        for steps in (10, 20, 40):
            lo, hi = halve(post, a, b, steps)
            print(f"  {steps} halvings: x = {(lo + hi) / 2:.10f}"
                  f"   f at the ends: {post(lo):9.2g} and {post(hi):9.2g}")
        lo, hi = halve(post, a, b, 40)
        print(f"  the halving closed in on {verdict(post, lo, hi)}")
```

```text
from 1.0 to 2.0
  10 halvings: x = 1.5708007812   f at the ends:   2.1e+03 and    -2e+03
  20 halvings: x = 1.5707964897   f at the ends:   3.2e+06 and  -1.6e+06
  40 halvings: x = 1.5707963268   f at the ends:   1.3e+12 and  -6.1e+12
  the halving closed in on an infinite break
from 4.0 to 4.7
  10 halvings: x = 4.4932128906   f at the ends:    -0.011 and    0.0029
  20 halvings: x = 4.4934094906   f at the ends:  -6.1e-06 and   7.4e-06
  40 halvings: x = 4.4934094579   f at the ends:    -5e-12 and   7.9e-12
  the halving closed in on a zero
```

The first block is the story of the opening. The reported x looks as trustworthy as any other, and only the values at the ends give it away: they grow by a factor of a thousand with every ten halvings. In the second block they shrink by the same factor.

**Your turn.** Add the profit of the brewery and Wien's function g of Example 2. Let the program judge the profit between 4,000 and 6,000 litres, and g between 4 and 5. Then give it g with the interval from 0 to 5. What does it report, and why?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def profit(q):
    return 1.5 * q - (9000 if q < 5000 else 7000)


def wien(x):
    return x - 5 + 5 * math.exp(-x)


tasks = (("profit, 4,000 to 6,000", profit, 4000.0, 6000.0),
         ("Wien, 4 to 5", wien, 4.0, 5.0),
         ("Wien, 0 to 5", wien, 0.0, 5.0))
for name, f, a, b in tasks:
    lo, hi = halve(f, a, b, 40)
    print(f"{name}: x = {(lo + hi) / 2:.6f}")
    print(f"  f at the ends: {f(lo):.4g} and {f(hi):.4g},"
          f" {verdict(f, lo, hi)}")
```

```text
profit, 4,000 to 6,000: x = 5000.000000
  f at the ends: -1500 and 500, a jump
Wien, 4 to 5: x = 4.965114
  f at the ends: -8.189e-13 and 5.887e-14, a zero
Wien, 0 to 5: x = 0.000000
  f at the ends: 0 and -1.819e-11, a zero
```

The profit is flagged as a jump: the values at the ends stay at −1,500 and 500. Wien's function gives 4.965114 between 4 and 5.

With the interval from 0 to 5 the program reports x = 0. The value g(0) is exactly 0, which is not negative, so the program treats the left end as "not negative" and the middle, where g is negative, as the other side. It keeps the left half every time and closes in on 0. It has found a true zero of g, and it is the zero that means nothing. No test of the values at the ends can catch this, because nothing is wrong with the mathematics. The interval was chosen without looking at its ends.

</details>
