---
title: "Orders of Growth"
description: "Two quantities both grow without bound, and the question is which of them wins and by how much. You learn to compare by dividing, to rank logarithms, powers, exponentials and factorials on one ladder and to prove each rung, to tell three kinds of 'about' apart, to read and prove claims written with O, Ω, Θ, o and ~, and to use the same language for small quantities, where it says how fast an error shrinks. On the way a faster computer buys a delivery firm two more stops, one vote in a million turns out to decide far more often than one in a million, and the Sun pulls on the sea 179 times as hard as the Moon and still raises less than half the tide."
level: Intermediate
time: 3 h
math: true
prereqs:
  - /math/limits-and-continuity/limits-of-sequences/
  - /math/limits-and-continuity/limits-at-infinity-and-infinite-limits/
  - /math/reading-and-reasoning/quantifiers/
  - /math/exponentials-and-logarithms/laws-of-logarithms/
next:
  - /math/limits-and-continuity/continuity-and-the-intermediate-value-theorem/
---

## The problem

A delivery firm sends each van out with a list of addresses. The van leaves the depot, stops once at every address and comes back. The order of the stops is free, and a good order saves fuel and hours. The firm's programmer knows three ways to choose it.

- **Method A** tries every round trip and keeps the shortest. With n stops there are $$\tfrac{n!}{2}$$ of them: n! orders, and every round trip is counted twice, once in each direction.
- **Method B** is a cleverer way to find the shortest trip, published in 1962 by Michael Held and Richard Karp and, independently, by Richard Bellman. It needs about $$n^2 \cdot 2^n$$ steps.
- **Method C** always drives on to the nearest address that has not been visited. It needs about $$n^2$$ steps, and its trip is good but usually not the shortest.

The firm's computer checks a thousand million trips in a second, or does as many steps. In a test with 12 stops, method A answers in a quarter of a second. The manager writes a note.

> "Method A is simple and it is certain to find the best trip. It did 12 stops in a quarter of a second. Our vans make 25 stops, about twice as many, so it will need a good deal longer. To be on the safe side, order the machine that is a thousand times faster."

The programmer answers with a table.

| stops | trips for A | time for A | steps for B | time for B |
| --- | --- | --- | --- | --- |
| 10 | 1,814,400 | 0.002 s | 102,400 | 0.0001 s |
| 12 | 239,500,800 | 0.24 s | 589,824 | 0.0006 s |
| 15 | 6.5 · 10¹¹ | 11 minutes | 7,372,800 | 0.007 s |
| 20 | 1.2 · 10¹⁸ | 39 years | 4.2 · 10⁸ | 0.4 s |
| 25 | 7.8 · 10²⁴ | 246 million years | 2.1 · 10¹⁰ | 21 s |

Twice the stops do not take "a good deal longer". They take 246 million years. The machine that is a thousand times faster brings that down to 246,000 years. In the quarter of a second of the test it manages 14 stops instead of 12. And method B, which looks like the answer to everything, has a wall of its own a little further out: 40 stops take it 20 days, and 60 stops take 130,000 years.

{% include figure.html name="ord-race" caption="The time that each method needs on the firm's computer. The scale on the left multiplies by 1,000 at each mark, so a straight line on this picture is already an exponential. Method A leaves the page before 25 stops. Method C stays below a millionth of a second." %}

The manager made no mistake in arithmetic. The note measures the cost at one point and then thinks "twice the stops, somewhat more time". What decides the matter is how the cost grows, and that is a property of the whole formula and not of any one value.

The same judgement is made wherever quantities are compared in the long run. An engineer decides whether a finer grid is worth the computing time. A physicist drops a term "of higher order". A paper claims that its method "runs in O(n log n)", or that an error is "of order h²". A formula for n! is called "asymptotic". Every one of these sentences compares two quantities by their quotient, far out or close in, and each has an exact meaning that can be proved or refuted.

Lesson 8.4 compared a function with its dominant term and wrote, in words, that their quotient goes to 1. Lesson 2.4 met the sign O as an exercise in reading "there is" and "for all". Here they become a working language.

**When two quantities both grow without bound, or both shrink to nothing, what does it mean that one of them wins? How do you find out which from the formulas alone, and what exactly does a sentence like "about n² · 2ⁿ steps" claim?**

## Building the idea

### Step 1: Compare by dividing

Take two quantities that both pass every bound, and ask which is larger in the long run. The first idea is to subtract.

Compare $$n^2 + n$$ with $$n^2$$. The difference is n, and it passes every bound. Now compare $$2n$$ with n. The difference is n again. By their differences the two pairs look the same, and they are not. At n = 1,000 the first pair differs by a tenth of one per cent, and nobody would say that the two grow differently. In the second pair one quantity is twice the other for ever.

Division sees what subtraction misses.

$$\begin{aligned} &\frac{n^2 + n}{n^2} = 1 + \frac1n \longrightarrow 1 \\[4pt] &\frac{2n}{n} = 2 \\[4pt] &\frac{n^2}{n} = n \longrightarrow \infty \end{aligned}$$

So the rule of this lesson is: **to compare two growing quantities, form their quotient and ask for its limit**, with the tools of lessons 8.4 and 8.5. Three outcomes are clean, and each has a name and a sign.

| $$\tfrac{f}{g}$$ goes to | in words | written |
| --- | --- | --- |
| 0 | f is of smaller order than g | $$f = o(g)$$ or $$f \prec g$$ |
| a number c that is not 0 | f and g are of the same order | Step 4 |
| 1 | f and g are asymptotically equal | $$f \sim g$$ |
| ∞ | g is of smaller order than f | $$g = o(f)$$ or $$f \succ g$$ |

The sign in the first row is **little o**. $$f = o(g)$$ is read "f is little o of g" and means that the quotient of f by g goes to 0. Some authors write the same thing as $$f \prec g$$ and say that f grows more slowly than g.

The sign in the third row is the one that lesson 8.4 promised. Two quantities are **asymptotically equal**, written $$f \sim g$$ and read "f is asymptotic to g", if their quotient goes to 1. A polynomial is asymptotically equal to its dominant term: $$3n^2 + 5n + 20 \sim 3n^2$$. The root of lesson 8.4 is another case: $$\sqrt{x^2 + x} \sim x$$.

Try the rule on the delivery firm. Divide the steps of method B by the trips of method A.

| stops n | 5 | 8 | 10 | 12 | 15 | 20 |
| --- | --- | --- | --- | --- | --- | --- |
| B divided by A | 13.3 | 0.81 | 0.056 | 0.0025 | 0.000011 | 3.4 · 10⁻¹⁰ |

The quotient goes to 0, and Step 2 will prove it. So B is of smaller order than A. Look at the first column, though. For five stops method B needs 13 times as many steps as method A. "Of smaller order" is a statement about a limit. It says who is ahead from some point on, and nothing about where that point lies. Here it lies at 8 stops.

There is one more thing that the quotient says, and it is the reason why the order matters more than anything else in the long run. Suppose f is of smaller order than g, and somebody gives the method with cost g a machine that is K times faster. Its cost becomes g divided by K, and the quotient becomes K times what it was. K times something that goes to 0 still goes to 0. **A faster machine, tighter code or a smarter compiler changes a constant factor. No constant factor changes an order. Only a different method does.** The manager's thousand is a constant factor.

Two warnings before going on.

The quotient need not have a limit at all. Take $$f(n) = (2 + \sin n)\,n$$ and $$g(n) = n$$. The quotient is $$2 + \sin n$$, and lesson 8.5 showed that $$\sin n$$ wanders between −1 and 1 for ever. No row of the table applies. Step 4 has the language for such pairs.

And $$f \sim g$$ does not say that f and g come close to each other. It says that their difference becomes small *compared with them*: $$\tfrac{f - g}{g}$$ is the quotient minus 1, so it goes to 0. For $$n^2 + n$$ and $$n^2$$ the difference n grows, and it is still a vanishing share of $$n^2$$. Step 3 sorts this out.

### Step 2: The ladder

A handful of families turn up again and again: logarithms, powers, exponentials and factorials. One line puts them all in order, and most comparisons that you will ever need can be read off it.

$$1 \;\prec\; \ln n \;\prec\; n^a \;\prec\; n^b \;\prec\; c^n \;\prec\; d^n \;\prec\; n! \;\prec\; n^n$$

Here the exponents are positive with a below b, and the bases are above 1 with c below d. Rung by rung, in words:

- **Inside a family the larger exponent or the larger base wins.** $$\tfrac{n^b}{n^a} = n^{b-a}$$ passes every bound, and $$\tfrac{c^n}{d^n} = \left(\tfrac{c}{d}\right)^n$$ goes to 0 because the base is below 1 (lesson 8.5).
- **Every power of n beats every power of the logarithm.** $$(\ln n)^{k} = o(n^{a})$$ for every k and every positive a, however large the one and however small the other.
- **Every exponential beats every power.** $$n^k = o(c^n)$$ for every k and every base c above 1, however close to 1.
- **The factorial beats every exponential,** and $$n^n$$ beats the factorial.

"Where the formula comes from" proves these. The reason behind all of them can be seen without a proof. Ask what happens to each function when n goes up by one, and when n is doubled.

| function | from n to n + 1 | from n to 2n |
| --- | --- | --- |
| $$\ln n$$ | grows by about $$\tfrac1n$$ | grows by 0.69 |
| $$n^2$$ | is multiplied by $$\left(1 + \tfrac1n\right)^2$$ | is multiplied by 4 |
| $$2^n$$ | is multiplied by 2 | is squared |
| $$n!$$ | is multiplied by n + 1 | is more than squared |

A power is multiplied at each step by a factor that fades to 1. An exponential is multiplied by the same factor every time. A factorial is multiplied by a factor that itself grows. And the logarithm does not even get a factor: doubling n adds a fixed amount. **On this ladder, the higher rung is the one whose factor per step is larger in the long run.** That is the picture to keep. The proofs below turn it into arguments.

Here is the ladder in numbers.

| n | $$\log_2 n$$ | $$n \log_2 n$$ | $$n^2$$ | $$n^3$$ | $$2^n$$ | $$n!$$ |
| --- | --- | --- | --- | --- | --- | --- |
| 10 | 3.3 | 33 | 100 | 1,000 | 1,024 | 3.6 · 10⁶ |
| 100 | 6.6 | 664 | 10,000 | 10⁶ | 1.3 · 10³⁰ | 9.3 · 10¹⁵⁷ |
| 1,000 | 10.0 | 9,966 | 10⁶ | 10⁹ | 1.1 · 10³⁰¹ | 4.0 · 10²⁵⁶⁷ |

{% include figure.html name="ord-ladder" caption="The ladder up to n = 40. The scale on the left multiplies by 1,000 at each mark. On such a scale an exponential is a straight line, the powers bend over and flatten, and the factorial bends upward." %}

The table has $$\log_2 n$$ where the ladder has $$\ln n$$. For the order it makes no difference. By the change of base of lesson 4.4, $$\log_2 n = \tfrac{\ln n}{\ln 2} = 1.4427 \ln n$$, a constant multiple. This is why a paper can write "log n" without a base when only the order is meant.

**How late the long run can begin.** The ladder is a statement about limits, and a limit promises nothing about any particular n. Compare $$(\ln n)^3$$ with $$\sqrt{n}$$. The ladder says that the root wins.

| n | 10 | 1,000 | 10⁶ | 10⁷ | 10⁸ | 10¹⁰ |
| --- | --- | --- | --- | --- | --- | --- |
| $$(\ln n)^3$$ divided by $$\sqrt n$$ | 3.9 | 10.4 | 2.6 | 1.3 | 0.63 | 0.12 |

The root does win, from about 24 million on. From n = 4 up to there the "smaller" function is the larger one, at its worst by a factor of almost eleven.

{% include figure.html name="ord-late" caption="The quotient of the cube of the logarithm by the square root. The scale along the bottom multiplies by 10 at each mark. The quotient goes to 0, as the ladder says, but first it climbs to almost 11, and it falls below 1 only beyond 24 million." %}

It can be far worse. The exponential $$1.01^n$$ beats the power $$n^{100}$$, as every exponential beats every power. It does so from n = 117,309 on, where both are near $$10^{507}$$. And $$n^{0.01}$$ beats $$\ln n$$ only beyond $$10^{281}$$. The visible universe holds something like $$10^{80}$$ atoms.

**The ladder tells you who wins in the end. It does not tell you whether the end comes before your problem does.** For that you need the constants and one honest computation of the crossing point.

### Step 3: Three kinds of "about"

"For large n, f is about g." A sentence like this can make three different claims, each weaker than the one before, and a careful reader asks which one is meant.

**The difference goes to 0.** Then f and g end up as close together as you like. An example is $$\sqrt{n^2 + n}$$ and $$n + \tfrac12$$: at n = 10 they differ by 0.012, at n = 100 by 0.0012, at n = 1,000 by 0.00012.

**The quotient goes to 1.** This is $$f \sim g$$. The error becomes a vanishing share of the quantity, and it may still grow. The most used example in all of applied mathematics is **Stirling's formula**

$$n! \;\sim\; \sqrt{2\pi n}\,\left(\frac{n}{e}\right)^{n}$$

which Stage 11 proves. On the left stands a product of n factors. On the right stand one power and one root. Even for n = 1,000 a pocket calculator can handle them, through the logarithm: $$\log_{10}$$ of the right side is $$1000 \cdot \log_{10}\tfrac{1000}{e} + \tfrac12 \log_{10}(2000\pi) = 2567.6$$. (The power itself has too many digits for its display.)

| n | $$n!$$ | Stirling's formula | quotient | difference |
| --- | --- | --- | --- | --- |
| 5 | 120 | 118.02 | 1.0168 | 1.98 |
| 10 | 3,628,800 | 3,598,696 | 1.0084 | 30,104 |
| 20 | 2.4329 · 10¹⁸ | 2.4228 · 10¹⁸ | 1.0042 | 1.0 · 10¹⁶ |

The quotient goes to 1, and at n = 20 the formula is right to 0.4%. The difference at n = 20 is ten thousand million million. Both columns are true, and they answer different questions.

**Only the logarithms are asymptotically equal.** This is $$\ln f \sim \ln g$$, and it is what a sentence about a "rate of growth" or "the exponent" claims. Lesson 8.5 met it in Kelly's paper. The limit there said that $$\tfrac1N \log_2 \tfrac{V_N}{V_0}$$ goes to G, which for a G that is not 0 is the same as $$\log_2 \tfrac{V_N}{V_0} \sim G N$$. A capital of $$V_0 \cdot 2^{GN + \sqrt{N}}$$ satisfies that as well, and it is larger than $$V_0 \cdot 2^{GN}$$ by the factor $$2^{\sqrt N}$$, which passes every bound.

{% include figure.html name="ord-about" caption="Two true statements about Stirling's formula. On the left the quotient of n! by the formula settles on 1. On the right the difference of the two, on a scale that multiplies by a million at each mark, grows without end." %}

Each kind implies the next, as long as g itself passes every bound.

- If the difference goes to 0, then $$\tfrac{f}{g} - 1 = \tfrac{f - g}{g}$$ goes to 0 as well, so $$f \sim g$$.
- If $$f \sim g$$, then $$\ln f - \ln g = \ln \tfrac{f}{g}$$ goes to $$\ln 1 = 0$$. So the logarithms even come close to each other, and since $$\ln g$$ passes every bound, their quotient goes to 1.

Neither step can be turned round, and the examples above are the proof. Here they are side by side.

| f and g | difference | quotient | quotient of the logarithms |
| --- | --- | --- | --- |
| $$\sqrt{n^2 + n}$$ and $$n + \tfrac12$$ | goes to 0 | goes to 1 | goes to 1 |
| $$n!$$ and Stirling's formula | passes every bound | goes to 1 | goes to 1 |
| $$2^{n + \sqrt n}$$ and $$2^n$$ | passes every bound | passes every bound | goes to 1 |

Which kind do you need? It depends on what you do with the number next. If you go on to multiply or divide, a small relative error is what counts, and $$\sim$$ is enough. If you go on to subtract, you need the difference, and $$\sim$$ can leave you with nothing (Step 5). If you only want to know how many digits a number has, the logarithm is enough.

A third example belongs here because lesson 8.5 worked it out. The harmonic sum $$H_n = 1 + \tfrac12 + \dots + \tfrac1n$$ and $$\ln n$$ are asymptotically equal, and their difference goes to neither 0 nor ∞ but to the constant 0.5772. So the first kind of "about" fails and the second holds, slowly: the quotient is 1.27 at n = 10, 1.08 at n = 1,000 and still 1.04 at a million. **The sign ~ says that the quotient goes to 1. It never says how fast.**

### Step 4: Bounds with a constant: O, Ω and Θ

Often the quotient has no limit, or nobody knows it. The number of steps of a program depends on its input and not only on the size of the input. What can be proved is typically a bound, such as "never more than $$3n^2 + 5n$$ steps". Three signs speak about bounds. All three allow a constant factor, and all three look only at the long run.

- $$f = O(g)$$, **big O**: there are a constant C and an index N with $$f(n) \le C\,g(n)$$ for every n from N on. In words, f is at most of the order of g. It is an upper bound.
- $$f = \Omega(g)$$, **big Omega**: there are a positive constant c and an index N with $$f(n) \ge c\,g(n)$$ for every n from N on. f is at least of the order of g. It is a lower bound.
- $$f = \Theta(g)$$, **big Theta**: both at once. From some index on, f lies between c times g and C times g. f is exactly of the order of g.

(For quantities that can be negative, put sizes: $$\lvert f(n) \rvert \le C\,\lvert g(n) \rvert$$.)

The first is the definition of lesson 2.4. The pair that had no sign in Step 1 has one now: $$(2 + \sin n)\,n$$ lies between n and 3n, so it is $$\Theta(n)$$. Big Theta is "of the same order" without the demand that the quotient settles.

{% include figure.html name="ord-band" caption="The quantity (2 + sin n) · n against n. It never settles on a multiple of n, so no sign of Step 1 describes it. It stays between the lines n and 3n, and that is what Θ(n) says." %}

**To prove such a claim, name the witnesses.** Claim: $$3n^2 + 5n + 20 = \Theta(n^2)$$.

For the upper bound, be generous. For every n from 1 on, $$5n \le 5n^2$$ and $$20 \le 20n^2$$, so

$$3n^2 + 5n + 20 \;\le\; 3n^2 + 5n^2 + 20n^2 = 28\,n^2$$

The witnesses are C = 28 and N = 1. Sharper ones exist. With C = 4 the claim $$5n + 20 \le n^2$$ is needed, which holds from n = 8 on, so C = 4 and N = 8 serve as well. The definition asks for some pair of witnesses, and no prize is given for small ones.

For the lower bound, $$3n^2 + 5n + 20 \ge 3n^2$$ for every n, so c = 3 and N = 1.

**To refute a claim with O, show that the quotient has no ceiling.** $$f = O(g)$$ fails exactly when, for every C, there are n as large as you like with $$f(n) > C\,g(n)$$. Lesson 2.4 did this for $$n^2$$ against n.

**The limit test is the shortcut.** If the quotient of f by g has a limit L, everything can be read off.

| limit of $$\tfrac{f}{g}$$ | then |
| --- | --- |
| 0 | $$f = o(g)$$, so $$f = O(g)$$, and f is not $$\Omega(g)$$ |
| a positive number L | $$f = \Theta(g)$$, and $$f \sim L\,g$$ |
| ∞ | $$f = \Omega(g)$$, and f is not $$O(g)$$ |

The test works in one direction. If the quotient has no limit, the test is silent, and a bound may still hold, as it does for $$(2 + \sin n)\,n$$.

A way to keep the five signs apart is to think of the signs for numbers.

| sign | the quotient of f by g, in the long run | think of |
| --- | --- | --- |
| $$f = o(g)$$ | goes to 0 | f < g |
| $$f = O(g)$$ | stays below a ceiling | f ≤ g |
| $$f = \Theta(g)$$ | stays between two positive numbers | f = g |
| $$f = \Omega(g)$$ | stays above a positive floor | f ≥ g |
| $$f \sim g$$ | goes to 1 | f = g, constant included |

The last column is an aid, and it leaks in three places.

**First, O is a ceiling and not a measurement.** $$n = O(n^2)$$ is true. So are $$n = O(n^{10})$$ and $$n = O(2^n)$$. "This method is $$O(n^2)$$" does not say that the method is slow. It says that it is no slower than that. A statement that $$n^2$$ steps are really needed takes Ω or Θ. Many writers put O where they mean Θ, and a reader has to check which is meant: has the author shown a ceiling, or a ceiling and a floor?

**Second, the equals sign runs one way.** Lesson 2.4 said it: read "$$f = O(g)$$" as "f is at most of the order of g", the way "a square is a rectangle" is read. Nobody writes $$O(n^2) = n$$.

**Third, two numbers can always be compared, and two functions cannot.** There are pairs for which neither $$f = O(g)$$ nor $$g = O(f)$$ holds (problem 13).

And one thing must be settled before any sign is used: which quantity is f? "The number of steps for an input of size n" is not yet a function of n, because different inputs of the same size take different numbers of steps. One has to say "the most steps over all inputs of size n", which is the worst case, or "the average over all inputs". The delivery firm is lucky. Method A makes exactly $$\tfrac{n!}{2}$$ trips whatever the addresses are, so its cost is $$\Theta(n!)$$ and even $$\sim \tfrac12\,n!$$. For method B the phrase "about $$n^2 \cdot 2^n$$ steps" claims $$\Theta(n^2 \cdot 2^n)$$: the order, with the constant left open. The 21 seconds of the opening table are therefore right up to a factor that nobody has stated.

### Step 5: Calculating with orders

The signs obey a few rules, and with them a long formula shrinks to its order in one line.

**Constant factors drop out of O, Ω and Θ.** $$O(5n^2)$$ and $$O(n^2)$$ are the same claim, because the 5 goes into the constant C. They do not drop out of $$\sim$$: $$5n^2 \sim 5n^2$$, and $$5n^2$$ is not asymptotically equal to $$n^2$$.

**In a sum, the largest order wins.** If $$f_1 = O(g_1)$$ and $$f_2 = O(g_2)$$, then $$f_1 + f_2$$ is O of the larger of the two. So $$n^2 + 100n + 10^6 = \Theta(n^2)$$. For $$\sim$$ the rule reads: adding something of smaller order changes nothing, so $$f + h \sim f$$ whenever $$h = o(f)$$.

**Products multiply.** If $$f_1 = O(g_1)$$ and $$f_2 = O(g_2)$$, then $$f_1 f_2 = O(g_1 g_2)$$. A job that is done at most n times, and takes at most n steps each time, takes $$O(n^2)$$ steps. With $$\sim$$ the rule holds for products, quotients, fixed powers and roots: from $$f_1 \sim g_1$$ and $$f_2 \sim g_2$$ follow $$f_1 f_2 \sim g_1 g_2$$ and $$\tfrac{f_1}{f_2} \sim \tfrac{g_1}{g_2}$$.

**Bounds can be chained.** If $$f = O(g)$$ and $$g = O(h)$$, then $$f = O(h)$$.

Try them on $$T(n) = (3n^2 + 7n)(\log_2 n + 5) + 40\,n^2$$. The first bracket is $$\Theta(n^2)$$, the second is $$\Theta(\log n)$$, so their product is $$\Theta(n^2 \log n)$$. The last term is $$\Theta(n^2)$$, which is of smaller order. So $$T(n) = \Theta(n^2 \log n)$$, and more precisely $$T(n) \sim 3\,n^2 \log_2 n$$.

Now the unhappy paths. Each of them is a place where a rule that sounds right is wrong.

**Differences are not safe.** From $$f_1 \sim g_1$$ and $$f_2 \sim g_2$$ nothing follows about $$f_1 - f_2$$. Take $$n^2 + n \sim n^2$$ and $$n^2 \sim n^2$$. The true difference is n, and the difference of the right-hand sides is 0. Lesson 8.4 said it for limits: dropping a small term is safe in a quotient and unsafe in a difference. When two quantities of the same order are subtracted, their leading parts may cancel, and then the answer lives entirely in the parts that were dropped. Example 3 is such a case.

**Exponentials magnify.** From $$f \sim g$$ it does not follow that $$e^f \sim e^g$$. For $$n^2 + n$$ and $$n^2$$ the quotient of the exponentials is $$e^n$$. What is needed is that the difference f − g goes to 0, the first kind of "about". For bounds it is the same. In an exponent, a constant that is added is harmless, and a constant factor is not:

$$\begin{aligned} &2^{\,n + 1} = 2 \cdot 2^n = \Theta(2^n) \\[4pt] &\text{but}\quad 2^{\,2n} = 4^n \;\text{ is not } O(2^n) \end{aligned}$$

**Logarithms flatten.** If $$f = \Theta(g)$$ and both pass every bound, then $$\ln f$$ and $$\ln g$$ differ by at most a constant, so they are even asymptotically equal. That sounds like a gain, and it is a loss of information. $$\ln(n^{100}) = 100 \ln n$$ and $$\ln n$$ are of the same order, although $$n^{100}$$ and n are a hundred rungs apart. A statement about the logarithm of a quantity leaves a great deal open about the quantity. That is the third kind of "about" once more.

**A lower-order term can be the larger one for every n that matters.** $$4n^2 + 30\,n \log_2 n = \Theta(n^2)$$, and the second term is of smaller order. The two terms are equal where $$n = 7.5 \log_2 n$$, near n = 40. Below 40 the "negligible" term is the larger one.

Last, a way of writing that papers use all the time. An order sign may stand inside a formula, in place of a term that the author does not want to write out.

$$f(n) = n^2 + O(n)$$

means that $$f(n) - n^2 = O(n)$$: f is $$n^2$$ up to an error that is at most a multiple of n. This says more than $$f \sim n^2$$, and far more than $$f = O(n^2)$$. Each further term sharpens a statement. For the harmonic sum of lesson 8.5:

$$\begin{aligned} H_n &= O(\ln n) \\[4pt] H_n &\sim \ln n \\[4pt] H_n &= \ln n + O(1) \\[4pt] H_n &= \ln n + 0.5772\ldots + o(1) \end{aligned}$$

From top to bottom each line implies the one before. The sign $$o(1)$$ at the end stands for a quantity that is of smaller order than the constant 1, which is a quantity that goes to 0.

### Step 6: The same language for small quantities

Everything so far looked at n going to ∞. Papers use the same signs for a quantity h that goes to 0: a step size, a small angle, a speed as a fraction of the speed of light. The definitions are the same, with "for every h near enough to 0" in place of "for every n from N on".

One thing turns round. **Near 0 the higher power is the smaller one.** At h = 0.01, $$h^2$$ is 0.0001. The ladder stands on its head:

$$h^3 \;\prec\; h^2 \;\prec\; h \;\prec\; 1 \qquad\text{as } h \to 0$$

Below every power comes the quantity $$e^{-1/h}$$ for positive h. Lesson 8.4 saw in a table that $$\tfrac1h \cdot e^{-1/h}$$ goes to 0 and promised the proof. It is the rung "every exponential beats every power", read through the substitution $$t = \tfrac1h$$, and the next section gives it.

In this form the language states almost every approximation of physics and engineering. Each line below is an approximation together with a statement about its error, as h goes to 0.

| approximation | why it holds |
| --- | --- |
| $$\tfrac{1}{1 - h} = 1 + h + O(h^2)$$ | the error is exactly $$\tfrac{h^2}{1 - h}$$ |
| $$\sqrt{1 + h} = 1 + \tfrac{h}{2} + O(h^2)$$ | the partner of the root, lesson 8.3 |
| $$e^h = 1 + h + O(h^2)$$ | proved in the next section |
| $$\ln(1 + h) = h + O(h^2)$$ | the cage of lesson 8.5 |
| $$\sin h = h + O(h^3)$$ | the cage of lesson 6.14 |
| $$\cos h = 1 - \tfrac{h^2}{2} + O(h^4)$$ | from the line above, with $$\cos h = 1 - 2\sin^2\tfrac{h}{2}$$ |

The first two are cases of one rule, $$(1 + h)^a = 1 + a\,h + O(h^2)$$, with a = −1 and −h in place of h, and with a = ½. Lesson 4.6 used it as the rule for small changes, and Stage 9 proves it for every exponent a.

What does the error term buy? It says how the error scales. If the error is $$O(h^2)$$ and you halve h, the bound on the error falls to a quarter. If it is $$O(h)$$, it falls to a half. This can be measured: **compute the error for h, for half of h and for a quarter of h. If each halving divides the error by about $$2^p$$, the error is of the order $$h^p$$.**

Take the two ways of estimating a rate that lesson 8.1 met. The quantity is $$t^3$$ and the moment is t = 2, where the true rate is 12. The one-sided quotient uses the moments 2 and 2 + h. The symmetric quotient puts the moment in the middle and uses 2 − h and 2 + h.

$$\begin{aligned} &\frac{(2 + h)^3 - 8}{h} = 12 + 6h + h^2 \\[4pt] &\frac{(2 + h)^3 - (2 - h)^3}{2h} = 12 + h^2 \end{aligned}$$

The error of the first is $$6h + h^2$$, which is $$\Theta(h)$$. The error of the second is $$h^2$$. At h = 0.01 that is 0.0601 against 0.0001. Lesson 8.1 proved that the moment in the middle gives the exact speed when the speed changes evenly. For any other motion it is no longer exact, and it still helps, because its error is of a higher order.

**The speed of a sequence.** Lesson 8.5 asked whether a sequence converges. The same signs say how fast, and the ladder for the errors decides whether a method can be used at all. The table takes five orders that the error after n steps can have, and counts the steps that ten correct digits cost.

| order of the error | steps for 10 digits | met where |
| --- | --- | --- |
| $$\tfrac{1}{\ln n}$$ | a number with over 4 billion digits | no method that anybody uses |
| $$\tfrac1n$$ | 10¹⁰ | $$\left(1 + \tfrac1n\right)^n$$ for e, lesson 8.5 |
| $$\tfrac{1}{n^2}$$ | 100,000 | problem 10 |
| $$c^n$$ with c below 1, here $$c = \tfrac12$$ | 34 | the rule for Kepler's equation, lesson 8.5 |
| $$c^{\,2^n}$$ with c below 1, here c = 0.6 | 6 | the lake with the rate 2 and the two means, lesson 8.5 |

In the fourth row every step multiplies the error by a fixed factor, so every step adds the same number of correct digits. Books on numerical methods call this linear convergence, because the count of digits grows like a straight line. In the last row every step squares the error, so every step doubles the number of correct digits. This is quadratic convergence, and lesson 9.16 builds a method that has it.

{% include figure.html name="ord-speeds" caption="Correct digits against the number of steps for four kinds of sequence. An error of the order 1/n gains one digit each time n is multiplied by ten. A fixed factor per step gains digits along a straight line. Squaring the error doubles the digits at every step." %}

## Where the formula comes from

The middle of the ladder, where powers meet logarithms and exponentials, hangs on one inequality, and the inequality comes from lesson 8.5. The factorials at the top get an argument of their own.

**One inequality.** For every real number x,

$$e^x \ge 1 + x$$

Lesson 8.5 showed that $$e^x$$ is the limit of $$\left(1 + \tfrac{x}{n}\right)^n$$. Bernoulli's inequality (lesson 5.5) says $$(1 + u)^n \ge 1 + n\,u$$ for every u from −1 upward. Put $$u = \tfrac{x}{n}$$, which is at least −1 as soon as n is at least −x. Then every term from there on satisfies $$\left(1 + \tfrac{x}{n}\right)^n \ge 1 + x$$, and a limit keeps "at least".

{% include figure.html name="ord-tangent" caption="The exponential curve and the line 1 + x. They touch at x = 0, and everywhere else the curve lies above the line. The rungs between logarithms, powers and exponentials come from this picture." %}

**The exponential beats every power.** Let k be a whole number and x positive. Split the exponent into k + 1 equal parts and use the inequality on each part.

$$\begin{aligned} e^x &= \left(e^{x/(k+1)}\right)^{k+1} \\[4pt] &\ge \left(1 + \frac{x}{k+1}\right)^{k+1} \\[4pt] &> \left(\frac{x}{k+1}\right)^{k+1} \end{aligned}$$

Divide by $$x^k$$:

$$\frac{e^x}{x^k} > \frac{x}{(k+1)^{k+1}}$$

The right side passes every bound as x grows, so the left side does. That is $$x^k = o(e^x)$$. For k = 2 the line reads $$\tfrac{e^x}{x^2} > \tfrac{x}{27}$$. The trick is the split. One factor of the kind $$1 + x$$ only gives $$e^x > x$$. With k + 1 factors the exponential is at least a power of degree k + 1, which is one degree more than it has to beat.

An exponent a that is not a whole number changes nothing: for x above 1, $$x^a$$ is at most $$x^k$$ with any whole k above a. A base c above 1 changes nothing either. Since $$c^n = e^{n \ln c}$$, put $$t = n \ln c$$, which passes every bound together with n:

$$\frac{n^k}{c^n} = \frac{1}{(\ln c)^k} \cdot \frac{t^k}{e^t} \longrightarrow 0$$

**Every power beats the logarithm.** The logarithm is the exponential read backwards (lesson 4.3), so this rung is the last one seen in a mirror. Put $$x = e^t$$. As x passes every bound, so does $$t = \ln x$$, and for a positive exponent a

$$\frac{(\ln x)^k}{x^a} = \frac{t^k}{e^{a t}} = \frac{1}{a^k} \cdot \frac{s^k}{e^s} \longrightarrow 0 \qquad\text{with } s = a\,t$$

**Smaller than every power, near 0.** For positive h put $$t = \tfrac1h$$, which passes every bound as h goes to 0.

$$\frac{e^{-1/h}}{h^k} = t^k\,e^{-t} = \frac{t^k}{e^t} \longrightarrow 0$$

So $$e^{-1/h} = o(h^k)$$ for every k. With k = 1 this is the limit that lesson 8.4 found in a table: $$\tfrac1\tau\,e^{-1/\tau}$$ goes to 0 as τ goes to 0 from above. All three rungs are the same fact, looked at through three substitutions.

**The factorial beats every exponential.** Fix a base c and choose a whole number m that is at least 2c. For n above m,

$$\frac{c^n}{n!} = \frac{c^m}{m!} \cdot \frac{c}{m+1} \cdot \frac{c}{m+2} \cdots \frac{c}{n} \le \frac{c^m}{m!} \cdot \left(\frac12\right)^{n - m}$$

because each of the n − m later factors is below a half. The first factor is a fixed number and the second goes to 0. In the same way

$$\frac{n!}{n^n} = \frac1n \cdot \frac2n \cdots \frac{n}{n} \le \frac1n \longrightarrow 0$$

**The limit test.** Suppose the quotient of f by g goes to L. Lesson 8.5 put the meaning of that in one sentence: for every tolerance, the quotient stays within the tolerance of L from some index on. Take the tolerance 1. From some N on, $$\tfrac{f}{g} < L + 1$$, so $$f \le (L + 1)\,g$$. Those are witnesses, C = L + 1 and that N, and $$f = O(g)$$. If L is positive, take the tolerance $$\tfrac{L}{2}$$ as well. From some index on, $$\tfrac{f}{g} > \tfrac{L}{2}$$, and that is $$f = \Omega(g)$$ with $$c = \tfrac{L}{2}$$.

**The rules for sums and products.** Let $$f_1 \le C_1\,g_1$$ from $$N_1$$ on and $$f_2 \le C_2\,g_2$$ from $$N_2$$ on, all four functions positive. From the later of the two indices on, both hold, and

$$\begin{aligned} f_1 + f_2 &\le C_1 g_1 + C_2 g_2 \le (C_1 + C_2) \cdot \max(g_1, g_2) \\[4pt] f_1 f_2 &\le C_1 C_2 \cdot g_1 g_2 \end{aligned}$$

For $$\sim$$ the product rule is the product law for limits: the quotient of $$f_1 f_2$$ by $$g_1 g_2$$ is the product of two quotients that go to 1.

**One error term in full.** Step 6 claimed $$e^h = 1 + h + O(h^2)$$. The inequality gives $$e^h \ge 1 + h$$. Used at −h it gives $$e^{-h} \ge 1 - h$$, and for h below 1 both sides are positive, so $$e^h \le \tfrac{1}{1 - h}$$. Together:

$$0 \;\le\; e^h - 1 - h \;\le\; \frac{1}{1 - h} - 1 - h = \frac{h^2}{1 - h}$$

For h between $$-\tfrac12$$ and $$\tfrac12$$ the bottom is at least $$\tfrac12$$, so the error is at most $$2h^2$$. The witnesses are C = 2 and the interval. At h = 0.1 the true error is 0.00517 and the bound says 0.02.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** There is one move in this lesson: divide, and ask what the quotient does in the long run. If it goes to 0, to 1 or to ∞, you have o, ~ or the reverse. If it only stays between two positive numbers, you have Θ. If you know only a ceiling, you have O. The ladder is the inequality $$e^x \ge 1 + x$$ with the exponent split into parts, and the logarithm and the small quantities follow by substitution. The rules of Step 5 are what limits do to sums and products, and where limits make no promise, for differences and exponentials, the signs make none.
</div>

## Worked by hand

### Example 1: What a faster machine buys

The delivery firm has given up method A and plans its 25 stops with method B in 21 seconds. Now the supplier offers the machine that is a thousand times faster, and the manager wants to know what it would buy.

**Asked.** (a) A proof that the three costs $$n^2$$, $$n^2 \cdot 2^n$$ and $$\tfrac{n!}{2}$$ are in this order on the ladder. (b) Witnesses for $$n^2 \cdot 2^n = O\!\left(\tfrac{n!}{2}\right)$$. (c) The number of stops that each method can handle on the faster machine in the time it needs today: method C and method B for 25 stops, method A for the 15 stops that take it 11 minutes. (d) The rule behind the three answers.

**Plan.** For (a) form the two quotients. For (b) find a point from which the quotient falls. For (c) the faster machine allows 1,000 times the steps, so look for the largest n whose cost is at most 1,000 times today's.

**Work.**

(a) The first quotient is $$\tfrac{n^2}{n^2 \cdot 2^n} = \tfrac{1}{2^n}$$, which goes to 0. For the second, $$n^2 \le 2^n$$ from n = 4 on (16 against 16, and after that the right side doubles while the left grows by less). So

$$\frac{n^2 \cdot 2^n}{n!/2} \le \frac{2 \cdot 2^n \cdot 2^n}{n!} = 2 \cdot \frac{4^n}{n!} \longrightarrow 0$$

by the rung "the factorial beats every exponential".

(b) Call the quotient $$q_n$$. Step 1 computed $$q_8 = 0.81$$. From one n to the next the top is multiplied by $$2\left(\tfrac{n+1}{n}\right)^2$$ and the bottom by n + 1:

$$\frac{q_{n+1}}{q_n} = \frac{2\,(n + 1)}{n^2}$$

For n = 3 this is $$\tfrac89$$, and it falls as n grows. So the quotient falls from n = 3 on, and from n = 8 on it is below 1. The witnesses are C = 1 and N = 8. If you would rather have N = 1, you need a larger C. The quotient is 4, 16, 24, 21.3 and 13.3 for n = 1 to 5, and it falls after that, so C = 24 and N = 1 serve as well. A small C needs a late N, and an early N needs a large C.

(c) Method C. The cost may be 1,000 times $$25^2$$, so $$n \le 25 \cdot \sqrt{1000} = 790.6$$. That is 790 stops.

Method B. Compare the cost at n with the cost at 25: it is larger by the factor $$\left(\tfrac{n}{25}\right)^2 \cdot 2^{\,n - 25}$$.

$$\begin{aligned} &n = 34: \quad 1.8496 \cdot 512 = 947 \\[4pt] &n = 35: \quad 1.96 \cdot 1024 = 2007 \end{aligned}$$

So 34 stops, nine more than today.

Method A. Each further stop multiplies the number of trips by the new n. From 15 stops, two more multiply it by $$16 \cdot 17 = 272$$, and three more by $$16 \cdot 17 \cdot 18 = 4896$$. So 17 stops, two more.

(d) If the cost is a power $$n^k$$, a machine that is K times faster multiplies the reach by $$K^{1/k}$$. If the cost is an exponential $$c^n$$, the machine adds $$\log_c K$$ to the reach, and it adds the same amount whether the reach was 25 or 2,500. If the cost is a factorial, it adds about $$\tfrac{\ln K}{\ln n}$$, and so less and less.

**Close.** Check the direction with something more extreme. Suppose machines become a thousand times faster three times in a row, which is a factor of $$10^9$$. Method C then reaches $$25 \cdot \sqrt{10^9}$$, about 790,000 stops. Method B reaches 52, and method A reaches 22. Under a power law, speed multiplies what you can do. Under an exponential, each thousandfold adds the same nine or ten. Under a factorial it adds two or three here (17, 19, 22 stops), and only one once the tours are longer than about 32 stops. That is what the manager's note overlooked, and no table is needed to see it once the order is known.

### Example 2: Your move. One vote in a million

A town votes yes or no. There are 2n voters. Suppose that each of them is as likely to say yes as no, and that they decide independently of one another, as if each tossed a fair coin. A tie is the case in which one more voter would decide the matter. How likely is a tie?

Many people answer "one in a million" for a town of a million. Lesson 5.8 has the exact answer. There are $$2^{2n} = 4^n$$ equally likely ways for the town to vote, and $$\tbinom{2n}{n}$$ of them are ties:

$$P_n = \binom{2n}{n} \cdot \frac{1}{4^n} = \frac{(2n)!}{(n!)^2 \cdot 4^n}$$

For a million voters that is a quotient of numbers with hundreds of thousands of digits.

**Asked.** (a) A simple function that is asymptotically equal to $$\tbinom{2n}{n}$$, from Stirling's formula. (b) The same for $$P_n$$, tested at n = 5 and at n = 50, where $$\tbinom{100}{50} = 1.00891 \cdot 10^{29}$$ and $$2^{100} = 1.26765 \cdot 10^{30}$$. (c) The chance of a tie among a million voters. (d) The order of $$P_n$$, and which kind of "about" the result is. (e) The same chance if every voter says yes with the probability 0.51 instead of 0.5. Then each single way of voting that ends in a tie has the probability $$0.51^n \cdot 0.49^n$$, so $$P_n = \tbinom{2n}{n} \cdot (0.51 \cdot 0.49)^n$$. (Stage 14 proves this rule. Take it as given here.)

**Plan.** Products, quotients and fixed powers are safe for ~ (Step 5). For (e), collect everything that is raised to the power n.

Try each part before you open it.

<details class="check" markdown="1">
<summary>Part (a): the middle binomial coefficient</summary>

Stirling's formula for n!, and the same formula with 2n in place of n:

$$\begin{aligned} &n! \sim \sqrt{2\pi n}\,\left(\frac{n}{e}\right)^n \\[4pt] &(2n)! \sim \sqrt{4\pi n}\,\left(\frac{2n}{e}\right)^{2n} \end{aligned}$$

The second is allowed because the terms with even index are a subsequence, and a subsequence of a sequence that goes to 1 goes to 1 (lesson 8.5). Square the first and divide.

$$\binom{2n}{n} = \frac{(2n)!}{(n!)^2} \sim \frac{\sqrt{4\pi n}}{2\pi n} \cdot \frac{(2n/e)^{2n}}{(n/e)^{2n}} = \frac{1}{\sqrt{\pi n}} \cdot 2^{2n}$$

In the first fraction $$\sqrt{4\pi n} = 2\sqrt{\pi n}$$ and $$2\pi n = 2\sqrt{\pi n} \cdot \sqrt{\pi n}$$. In the second the powers of e cancel and $$\left(\tfrac{2n}{n}\right)^{2n} = 2^{2n}$$ remains. So

$$\binom{2n}{n} \sim \frac{4^n}{\sqrt{\pi n}}$$

</details>

<details class="check" markdown="1">
<summary>Part (b): the chance of a tie, and two tests</summary>

Divide by $$4^n$$:

$$P_n \sim \frac{1}{\sqrt{\pi n}}$$

For n = 5 the exact value is $$\tfrac{252}{1024} = 0.2461$$, and the formula gives $$\tfrac{1}{\sqrt{15.708}} = 0.2523$$. That is 2.5% too high.

For n = 50 the exact value is $$\tfrac{1.00891 \cdot 10^{29}}{1.26765 \cdot 10^{30}} = 0.07959$$, and the formula gives $$\tfrac{1}{\sqrt{157.08}} = 0.07979$$. That is 0.25% too high.

Ten times the n, a tenth of the relative error. The quotient is on its way to 1, and it looks as if the relative error were of the order $$\tfrac1n$$.

</details>

<details class="check" markdown="1">
<summary>Part (c): a million voters</summary>

With n = 500,000:

$$P_n \approx \frac{1}{\sqrt{\pi \cdot 500{,}000}} = \frac{1}{1253.3} = 0.000798$$

One chance in about 1,250, where the guess said one in a million. The guess is wrong by a factor of 800.

The reason can be seen in the formula. The guess assumes that the number of yes votes is spread evenly over all its million possible values. The formula says that it is spread over about $$\sqrt{\pi n}$$ values, a little more than a thousand, close to the middle.

</details>

<details class="check" markdown="1">
<summary>Part (d): the order, and the kind of "about"</summary>

$$P_n = \Theta\!\left(\tfrac{1}{\sqrt n}\right)$$. Four times the voters halve the chance of a tie, and a hundred times the voters divide it by ten. The chance falls, and it falls slowly.

The result is of the second kind: the quotient of $$P_n$$ by $$\tfrac{1}{\sqrt{\pi n}}$$ goes to 1. Both quantities go to 0 here, so their difference goes to 0 as well, and that says nothing: the difference of any two quantities that go to 0 goes to 0. For small quantities the statement with content is the one about the quotient.

</details>

<details class="check" markdown="1">
<summary>Part (e): the coin is not quite fair</summary>

$$\begin{aligned} P_n &= \binom{2n}{n} \cdot (0.51 \cdot 0.49)^n \\[4pt] &\sim \frac{4^n \cdot 0.2499^n}{\sqrt{\pi n}} \\[4pt] &= \frac{0.9996^n}{\sqrt{\pi n}} \end{aligned}$$

There is an exponential on top now, with a base below 1. For its size use $$\ln(1 + h) = h + O(h^2)$$ from Step 6: $$\ln 0.9996 \approx -0.0004$$, so

$$0.9996^{500{,}000} \approx e^{-0.0004 \cdot 500{,}000} = e^{-200} = 10^{-86.9}$$

Divide by 1253: the chance of a tie is about $$10^{-90}$$.

A shift from 50% to 51% takes the chance from one in 1,250 to one in a number with ninety zeros. With the fair coin the order was a power of n. With any other coin an exponential with a base below 1 stands in front of that power, and such an exponential is of smaller order than every power of $$\tfrac1n$$. That is the rung "every exponential beats every power", read for the reciprocals.

</details>

{% include figure.html name="ord-vote" caption="The chance of a tie against the number of voters, for four coins. Both scales multiply by a fixed factor at each mark, so a power law is a straight line. Only the fair coin gives one. Every other coin bends away downward, the sooner the less fair it is." %}

**Close.** The result of (c) is as good as its two assumptions, an exactly fair coin and independent voters, and (e) shows how much rests on the first. A formula that is asymptotically right for one value of a parameter can be wrong by 87 orders of magnitude for a neighbouring value. Before you use an asymptotic formula, ask what it assumes and move the assumption a little.

### Example 3: Off the usual path. The Sun pulls harder, and the Moon makes the tides

A body of the mass M pulls on each kilogram at the distance d with the force $$\tfrac{G\,M}{d^2}$$, where $$G = 6.674 \cdot 10^{-11}$$ in the units m³ per kg and s².

| | mass in kg | distance from the Earth |
| --- | --- | --- |
| Sun | 1.989 · 10³⁰ | 149,600,000 km |
| Moon | 7.342 · 10²² | 384,400 km |

The radius of the Earth is 6,371 km.

**Asked.** Which of the two raises the larger tide, and by what factor?

**Plan.** A first attempt compares the two pulls. It gives an answer that every harbour contradicts, and the reason is an order.

**Work.** The pulls on one kilogram at the centre of the Earth:

$$\text{Sun: } \frac{6.674 \cdot 10^{-11} \cdot 1.989 \cdot 10^{30}}{(1.496 \cdot 10^{11})^2} = 5.931 \cdot 10^{-3}$$

$$\text{Moon: } \frac{6.674 \cdot 10^{-11} \cdot 7.342 \cdot 10^{22}}{(3.844 \cdot 10^{8})^2} = 3.316 \cdot 10^{-5}$$

in newtons per kilogram. The Sun pulls 179 times as hard as the Moon. So the Sun should raise tides 179 times as high, and the Moon should hardly count.

It is the other way round. On nearly every coast the high water follows the Moon. On most it comes twice in 24 hours and 50 minutes, which is the time from one passage of the Moon to the next. (The shape of a sea basin can change the pattern. Parts of the Gulf of Mexico have one high water a day.)

**The wrong turn.** A pull does not raise a tide. The pull on the centre of the Earth makes the whole Earth fall towards the Sun, or the Moon, water and all. The sea rises because the water on the near side is a little closer than the centre and is pulled a little more. What counts is the *difference* between the pull at the surface and the pull at the centre. That is a difference of two almost equal quantities, and Step 5 warned about those: the leading parts cancel, and the answer lives in what is left.

Write the difference with $$x = \tfrac{r}{d}$$, the Earth's radius as a share of the distance.

$$\frac{G M}{(d - r)^2} - \frac{G M}{d^2} = \frac{G M}{d^2}\left[\frac{1}{(1 - x)^2} - 1\right]$$

The bracket can be worked out exactly:

$$\begin{aligned} &\frac{1}{(1 - x)^2} - 1 = \frac{1 - (1 - x)^2}{(1 - x)^2} = \frac{2x - x^2}{(1 - x)^2} \\[4pt] &\quad = 2x + O(x^2) \\[4pt] &\text{as } x \to 0 \end{aligned}$$

(The error is $$\tfrac{3x^2 - 2x^3}{(1 - x)^2}$$, which is at most $$4x^2$$ for small x.) The 1 has cancelled, and the leading term of what is left is 2x. So the pull that raises the tide is

$$\frac{G M}{d^2} \cdot \frac{2r}{d} = \frac{2\,G M\,r}{d^3}$$

up to a relative error of the order x. **The pull falls with the square of the distance, and the tide with the cube.**

Now the numbers. For the Moon x = 0.016574, and for the Sun x = 0.0000426.

$$\text{Moon: } 2 \cdot 3.316 \cdot 10^{-5} \cdot 0.016574 = 1.099 \cdot 10^{-6}$$

$$\text{Sun: } 2 \cdot 5.931 \cdot 10^{-3} \cdot 0.0000426 = 5.05 \cdot 10^{-7}$$

The Sun's tide is 0.46 of the Moon's. The Sun is 27 million times as heavy as the Moon and 389 times as far away. For the pull, the distance counts squared, $$389^2 = 151{,}000$$, and the Sun wins by the factor 179. For the tide, the distance counts cubed, and one more factor of 389 turns 179 into 0.46.

{% include figure.html name="ord-tide" caption="The Moon's pull at three points of the Earth, drawn far out of scale. The pull at the centre is what moves the Earth as a whole. Take it away from the other two, and what remains points away from the centre on both sides. Those two small remainders raise the two tides of a day." %}

**Close.** Three checks.

How good is the leading term? For the Moon the exact bracket is $$\tfrac{0.033148 - 0.000275}{0.967127} = 0.033990$$ against 2x = 0.033148, so the leading term is 2.5% too small. The error term predicted a relative error near $$\tfrac{3x^2}{2x} = 1.5\,x = 0.025$$. For the Sun the relative error is 0.006%.

Why two tides a day and not one? On the far side the water is farther away than the centre and is pulled less. The same calculation with d + r gives $$\tfrac{G M}{d^2} \cdot (2x - 3x^2 + \dots)$$, with the same leading term 2x. The far side is left behind by as much as the near side is pulled ahead, to leading order.

Does the 0.46 show anywhere? At new Moon and full Moon the two tides add, and at half Moon they work against each other. Tide tables show exactly this rhythm: the largest ranges just after new and full Moon, the smallest just after half Moon.

**Answer:** the Moon, by the factor $$\tfrac{1}{0.46} = 2.2$$, although the Sun pulls 179 times as hard.

## What people get wrong

- **Reading O as "about".** "The method is $$O(n^2)$$" is a ceiling. It is true of a method that takes n steps. *How to notice:* ask whether the author has shown a floor as well. If only an upper bound was proved, only an upper bound is known.
- **Judging growth at one value.** The manager measured 12 stops and reasoned about 25. A single value says nothing about how a cost grows. *How to notice:* ask what happens to the cost when the size doubles. If you cannot say, you do not yet know the order.
- **Trusting the ladder for small n.** The order says who wins in the end. $$(\ln n)^3$$ is larger than $$\sqrt n$$ up to 24 million, and $$4n^2$$ is smaller than $$30\,n\log_2 n$$ up to 40. *How to notice:* put in the constants and compute where the two cross. Then compare the crossing with the sizes you really have.
- **Subtracting two leading terms.** From $$f \sim g$$ and $$u \sim v$$ nothing follows about f − u. If the leading terms are equal, the difference is made of the terms that were dropped. *How to notice:* whenever two quantities of the same order are subtracted, keep one more term of each before you subtract.
- **Thinking that $$f \sim g$$ makes f − g small.** n! and Stirling's formula differ by $$10^{16}$$ at n = 20. *How to notice:* compute the difference for two values of n and see which way it goes.
- **Moving a constant through an exponential.** $$2^{n+1}$$ is of the order of $$2^n$$, and $$2^{2n}$$ is not. $$2^{\log_2 n} = n$$, and $$2^{\ln n} = n^{0.693}$$. In an exponent a constant factor changes the rung, and even the base of a logarithm matters. *How to notice:* rewrite the expression with one base and look at what has happened to the exponent.
- **Letting the hidden constant grow.** Every O hides one constant C, the same for all n. An argument that uses a new constant at each step has proved nothing (problem 7). *How to notice:* write the constant out by name and follow it through the argument.
- **Forgetting that the ladder turns over near 0.** As h goes to 0, $$h^3$$ is smaller than $$h^2$$, and an error of the order $$h^2$$ is better than one of the order h. *How to notice:* put in h = 0.1.
- **Reading a sign that another field uses differently.** Physicists write $$f \ll g$$ for "f is much smaller than g", often without any limit in mind. Number theorists write $$f \ll g$$ for $$f = O(g)$$. Some texts write $$f \approx g$$ or $$f \asymp g$$ for Θ. *How to notice:* look for the place where the paper defines its signs, and if there is none, test the claim on a term whose order you know.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Put these ten functions in the order of the ladder, the slowest first. Two of them are of the same order. Say which two.

$$\begin{gathered} n \ln n \qquad 1.1^n \qquad n^{1.5} \qquad (\ln n)^5 \qquad 2^{\log_2 n} \\[6pt] \sqrt{n} \qquad n! \qquad \ln(n^3) \qquad 3^{n/2} \qquad 100\,n \end{gathered}$$

<details class="check" markdown="1">
<summary>Solution</summary>

Three of the ten are in disguise. $$2^{\log_2 n} = n$$, because the power and the logarithm to the same base undo each other. $$\ln(n^3) = 3 \ln n$$. And $$3^{n/2} = \left(\sqrt3\right)^n = 1.732^n$$.

Now sort by family. Logarithms: $$3 \ln n$$, then $$(\ln n)^5$$, because their quotient is $$\tfrac13 (\ln n)^4$$. Powers, by exponent: $$n^{0.5}$$, then $$n$$ and $$100\,n$$ together, then $$n^{1.5}$$. The product $$n \ln n$$ lies above n, since their quotient is $$\ln n$$, and below $$n^{1.5}$$, since $$\tfrac{n \ln n}{n^{1.5}} = \tfrac{\ln n}{n^{0.5}}$$ goes to 0. Exponentials, by base: $$1.1^n$$, then $$1.732^n$$. The factorial is last.

$$\begin{aligned} & \ln(n^3) \prec (\ln n)^5 \prec \sqrt n \prec 2^{\log_2 n},\; 100\,n \\[4pt] & \prec n \ln n \prec n^{1.5} \prec 1.1^n \prec 3^{n/2} \prec n! \end{aligned}$$

**Check.** Put in n = 100, in the order of the answer: 13.8, 2,071, 10, 100 and 10,000, 461, 1,000, 13,781, $$7.2 \cdot 10^{23}$$, $$9.3 \cdot 10^{157}$$. The second value is out of line. At n = 100 the fifth power of the logarithm is larger than $$\sqrt n$$, n, $$n \ln n$$ and $$n^{1.5}$$, which all stand above it on the ladder. It falls behind $$n^{1.5}$$ near n = 380, behind $$n \ln n$$ near 5,500, behind n near 330,000, and behind $$\sqrt n$$ only near $$3 \cdot 10^{15}$$. The ladder is about the end, and the end is late here.

**Answer:** the order shown. $$2^{\log_2 n}$$ and $$100\,n$$ are of the same order: one is n and the other a hundred times n.

</details>

**2.** True or false? For a true statement give witnesses. For a false one say what the quotient does.

- (a) $$7n^2 + 3n + 10 = O(n^2)$$
- (b) $$n^3 = O(1000\,n^2)$$
- (c) $$2^{\,n+3} = \Theta(2^n)$$
- (d) $$3^n = O(2^n)$$
- (e) $$\log_2 n = \Theta(\log_{10} n)$$
- (f) $$n = O(n \ln n)$$, and the other way round: $$n \ln n = O(n)$$
- (g) $$n^{1.01} = O(n \ln n)$$
- (h) $$(n + 1)! = O(n!)$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) True. For n from 1 on, $$3n \le 3n^2$$ and $$10 \le 10n^2$$, so the sum is at most $$20\,n^2$$. Witnesses: C = 20, N = 1.

(b) False. The quotient $$\tfrac{n^3}{1000\,n^2} = \tfrac{n}{1000}$$ passes every bound. The 1000 delays the moment at which the cube is ahead, to n = 1000, and does not prevent it.

(c) True. $$2^{\,n+3} = 8 \cdot 2^n$$ exactly, so c = C = 8 and N = 1.

(d) False. The quotient is $$1.5^n$$, which passes every bound.

(e) True. By the change of base, $$\log_2 n = \tfrac{\log_{10} n}{\log_{10} 2} = 3.3219\,\log_{10} n$$. So c = C = 3.3219.

(f) The first is true: $$\ln n \ge 1$$ from n = 3 on, so $$n \le n \ln n$$ with C = 1 and N = 3. The second is false: the quotient $$\ln n$$ passes every bound.

(g) False. The quotient is $$\tfrac{n^{0.01}}{\ln n}$$, and every positive power beats the logarithm, so it passes every bound. No table will show it. Step 2 found that $$n^{0.01}$$ is the smaller of the two up to $$10^{281}$$.

(h) False. The quotient is n + 1.

**Check.** For (a), at n = 1: 20 against 20. At n = 10: 740 against 2,000. For (g), at n = 10⁶ the left side is 1.15 · 10⁶ and the right side 1.38 · 10⁷. The statement is false all the same.

**Answer:** (a) true, (b) false, (c) true, (d) false, (e) true, (f) true and false, (g) false, (h) false.

</details>

**3.** Is $$f \sim g$$? If not, are the two at least of the same order?

- (a) $$n^2 + 3n$$ and $$n^2$$
- (b) $$(n + 1)^2$$ and $$n^2$$
- (c) $$2^{\,n+1}$$ and $$2^n$$
- (d) $$(n + 1)!$$ and $$n!$$
- (e) $$\ln(n^2 + n)$$ and $$2 \ln n$$
- (f) $$\tbinom{n}{2}$$ and $$\tfrac{n^2}{2}$$
- (g) $$e^{\,n + 1/n}$$ and $$e^n$$
- (h) $$\sqrt{n^2 + n} - n$$ and the constant $$\tfrac12$$

<details class="check" markdown="1">
<summary>Solution</summary>

Form the quotient each time.

(a) $$1 + \tfrac3n \to 1$$. Yes.

(b) $$\left(1 + \tfrac1n\right)^2 \to 1$$. Yes.

(c) The quotient is 2 for every n. Not asymptotically equal, but of the same order.

(d) The quotient is n + 1. Neither.

(e) $$\ln(n^2 + n) = \ln\!\left(n^2\left(1 + \tfrac1n\right)\right) = 2 \ln n + \ln\!\left(1 + \tfrac1n\right)$$. Divided by $$2 \ln n$$ this is 1 plus something that goes to 0. Yes. Here even the difference goes to 0.

(f) $$\tbinom{n}{2} = \tfrac{n\,(n - 1)}{2}$$, and the quotient is $$1 - \tfrac1n \to 1$$. Yes.

(g) The quotient is $$e^{1/n} \to e^0 = 1$$. Yes. The exponents differ by $$\tfrac1n$$, which goes to 0, and that is what an exponential needs. Compare with (c), where the exponents differ by 1.

(h) Both parts of the left side are asymptotically equal to n, so the rules of Step 5 are silent. The partner of the root helps (lesson 8.4):

$$\begin{aligned} &\sqrt{n^2 + n} - n = \frac{n}{\sqrt{n^2 + n} + n} \\[4pt] &\quad = \frac{1}{\sqrt{1 + \frac1n} + 1} \\[4pt] &\quad \longrightarrow \frac12 \end{aligned}$$

A quantity with the limit $$\tfrac12$$ has the quotient 1 with $$\tfrac12$$. Yes.

**Check.** At n = 1000: (a) 1.003, (b) 1.002, (e) $$\tfrac{13.816510}{13.815511} = 1.00007$$, (f) 0.999, (g) 1.001, and for (h) the left side is 0.499875.

**Answer:** yes for (a), (b), (e), (f), (g) and (h). For (c) no, but Θ. For (d) no, and not Θ.

</details>

**4.** Small quantities. In all parts h goes to 0 through positive values.

- (a) Put in order, the smallest first: $$\sqrt h$$, h, $$h^2$$, $$h^3$$, $$e^{-1/h}$$, $$h \ln \tfrac1h$$.
- (b) Prove $$\sqrt{1 + h} = 1 + \tfrac{h}{2} + O(h^2)$$ and name the constant.
- (c) Use (b) on $$\sqrt{1.02}$$. Give the value and a bound for its error without a calculator, then compare.
- (d) Which is the better approximation of $$\tfrac{1}{1 + h}$$, $$1 - h$$ or $$1 - h + h^2$$? Give the order of each error.
- (e) Step 6 says $$\sin h = h + O(h^3)$$. Is $$\sin h = h + O(h^2)$$ true as well? And $$\sin h = h + O(h^4)$$? For the second question take as given that $$h - \sin h \sim \tfrac{h^3}{6}$$, which Stage 11 proves.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Near 0 the higher power is the smaller one, and $$e^{-1/h}$$ is below every power. The quotient of $$h \ln \tfrac1h$$ by h is $$\ln \tfrac1h$$, which passes every bound, so $$h \ln \tfrac1h$$ is larger than h. And it is smaller than $$\sqrt h$$, because the logarithm is beaten by every power: their quotient is $$\sqrt h \cdot \ln \tfrac1h$$, which is $$\tfrac{\ln t}{\sqrt t}$$ with $$t = \tfrac1h$$ and goes to 0.

$$e^{-1/h} \prec h^3 \prec h^2 \prec h \prec h \ln \tfrac1h \prec \sqrt h$$

(b) Write r for the root. The partner gives $$r - 1 = \tfrac{h}{r + 1}$$. Then

$$\begin{aligned} r - 1 - \frac{h}{2} &= \frac{h}{r + 1} - \frac{h}{2} \\[4pt] &= \frac{h\,(1 - r)}{2\,(r + 1)} \\[4pt] &= -\frac{h^2}{2\,(r + 1)^2} \end{aligned}$$

where the last step used $$1 - r = -\tfrac{h}{r + 1}$$ once more. Since r is not negative, $$(r + 1)^2 \ge 1$$, and the size of the error is at most $$\tfrac12 h^2$$. The constant is $$C = \tfrac12$$, for every h from −1 upward.

(c) h = 0.02, so $$\sqrt{1.02} \approx 1.01$$ with an error of at most $$\tfrac12 \cdot 0.0004 = 0.0002$$. The error is negative by (b), so the root lies between 1.0098 and 1.01. The calculator says 1.0099505.

(d) $$\tfrac{1}{1 + h} - (1 - h) = \tfrac{h^2}{1 + h}$$, of the order $$h^2$$. And $$\tfrac{1}{1 + h} - (1 - h + h^2) = -\tfrac{h^3}{1 + h}$$, of the order $$h^3$$. The second is better, and the smaller h is, the more it gains: its error is h times that of the first.

(e) The first is true and says less. For h below 1, $$h^3 \le h^2$$, so anything that is at most a multiple of $$h^3$$ is at most the same multiple of $$h^2$$. Near 0 a statement with a higher power in the O is the stronger one. The second is false: $$\tfrac{h - \sin h}{h^4} \sim \tfrac{1}{6h}$$, which passes every bound.

**Check.** (a) At h = 0.01 the six values are $$3.7 \cdot 10^{-44}$$, $$10^{-6}$$, $$10^{-4}$$, 0.01, 0.046 and 0.1. (d) At h = 0.1 the true value is 0.909091, and the two approximations 0.9 and 0.91 are off by 0.0091 and 0.0009.

**Answer:** (a) as shown. (b) $$C = \tfrac12$$. (c) 1.01, at most 0.0002 too large. (d) The second, with an error of the order $$h^3$$ against $$h^2$$. (e) True but weaker, and false.

</details>

### In the wild

**5.** A photo service names every uploaded picture with a random number of 32 bits. There are $$m = 2^{32} = 4{,}294{,}967{,}296$$ such names. A developer writes: "We store 100,000 pictures and have more than four thousand million names. The chance that two pictures get the same name is about 100,000 in 4.3 thousand million, one in 43,000."

- (a) How many pairs of pictures are there among n pictures? Give the exact count and a simple function asymptotically equal to it.
- (b) Each pair has the same name with the probability $$\tfrac1m$$. The expected number of clashing pairs is the number of pairs times $$\tfrac1m$$. Compute it for the service.
- (c) For which n is the expected number of clashes 1? Give the order in m, and the numbers for m = 365, $$2^{32}$$, $$2^{64}$$ and $$2^{122}$$.
- (d) The service wants to store a thousand times as many pictures at the same risk. How many more bits does a name need?
- (e) The probability that no two pictures clash is $$\left(1 - \tfrac1m\right)\left(1 - \tfrac2m\right) \cdots \left(1 - \tfrac{n-1}{m}\right)$$. Use $$\ln(1 - u) = -u + O(u^2)$$ to find it for the service, and for 23 people and their birthdays.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\tbinom{n}{2} = \tfrac{n\,(n - 1)}{2} \sim \tfrac{n^2}{2}$$ (problem 3). The number of pairs is of the order $$n^2$$. The developer counted pictures, and what can clash is a pair.

(b) $$\tfrac{100{,}000 \cdot 99{,}999}{2 \cdot 4{,}294{,}967{,}296} = 1.164$$. More than one clash is expected. The developer's figure was 0.0000233, too small by the factor 50,000.

(c) $$\tfrac{n^2}{2m} = 1$$ gives $$n = \sqrt{2m}$$. The order is $$\Theta(\sqrt m)$$: the number of items that a space of names can hold without a clash grows like the root of the space.

| m | 365 | $$2^{32}$$ | $$2^{64}$$ | $$2^{122}$$ |
| --- | --- | --- | --- | --- |
| $$\sqrt{2m}$$ | 27 | 92,682 | 6.1 · 10⁹ | 3.3 · 10¹⁸ |

(d) A thousand times the n needs a million times the m, because n goes with the root. $$2^{20} = 1{,}048{,}576$$, so 20 more bits. Each further bit multiplies the capacity by $$\sqrt2 = 1.41$$.

(e) Take the logarithm of the product and use the expansion on each factor.

$$\begin{aligned} \ln P &= \sum_{k=1}^{n-1} \ln\!\left(1 - \frac{k}{m}\right) \\[4pt] &= -\sum_{k=1}^{n-1} \frac{k}{m} + \text{error} \\[4pt] &= -\frac{n\,(n - 1)}{2m} + \text{error} \end{aligned}$$

The error is at most a multiple of $$\sum \tfrac{k^2}{m^2}$$, which is at most $$\tfrac{n^3}{3m^2}$$. (For u between 0 and $$\tfrac12$$ the multiple can be 1.)

For the service the main term is −1.164 and the error is below $$\tfrac{10^{15}}{3 \cdot 1.84 \cdot 10^{19}} = 0.00002$$. So $$P \approx e^{-1.164} = 0.312$$. With a probability of 69% at least two of the 100,000 pictures share a name.

For the birthdays n = 23 and m = 365. The main term is $$-\tfrac{253}{365} = -0.693$$, and the error is at most $$\tfrac{12{,}167}{399{,}675} = 0.030$$. So $$\ln P$$ lies between −0.723 and −0.693, and P between 0.485 and 0.500. With 23 people in a room the chance that two share a birthday is a little above a half.

**Check.** Multiplying out all the factors by machine gives 0.31219 for the service and 0.4927 for the birthdays. Both lie in the predicted ranges. The O-term told in advance that the first estimate would be good to four places and the second only to two.

**Answer:** (a) $$\tfrac{n\,(n-1)}{2} \sim \tfrac{n^2}{2}$$. (b) 1.164 clashes expected. (c) $$n = \sqrt{2m}$$: 27, 92,682, 6.1 · 10⁹ and 3.3 · 10¹⁸. (d) 20 bits. (e) 0.312 for the service, and about 0.49 for the birthdays.

</details>

**6.** A table in a paper. In "Attention Is All You Need" (Vaswani and seven co-authors, 2017), Table 1 compares kinds of layers for a sequence of n positions, each represented by d numbers.

| layer type | complexity per layer | sequential operations | maximum path length |
| --- | --- | --- | --- |
| self-attention | $$O(n^2 \cdot d)$$ | $$O(1)$$ | $$O(1)$$ |
| recurrent | $$O(n \cdot d^2)$$ | $$O(n)$$ | $$O(n)$$ |
| convolutional | $$O(k \cdot n \cdot d^2)$$ | $$O(1)$$ | $$O(\log_k(n))$$ |
| self-attention (restricted) | $$O(r \cdot n \cdot d)$$ | $$O(1)$$ | $$O(n/r)$$ |

The text below the table says:

> In terms of computational complexity, self-attention layers are faster than recurrent layers when the sequence length n is smaller than the representation dimensionality d

- (a) Divide the first entry of the first row by that of the second. What does the quotient say, and how does it lead to the quoted sentence?
- (b) The paper's base model has d = 512. Compute both entries for a sentence of n = 40 positions and for a document of n = 4,096 positions.
- (c) The entries are written with O. Read strictly, what do they allow, and what must be true in addition for the quoted sentence to follow?
- (d) What does $$O(1)$$ mean? And why does the third row keep the base k in $$O(\log_k(n))$$, when Step 2 said that the base of a logarithm does not matter for the order?
- (e) When n doubles, what happens to the cost per layer of the first row and of the last row? When is the restricted layer cheaper?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\tfrac{n^2 d}{n\,d^2} = \tfrac{n}{d}$$. If the two costs were exactly $$n^2 d$$ and $$n\,d^2$$, self-attention would be cheaper exactly when the quotient is below 1, which is n below d.

(b) For n = 40: $$1600 \cdot 512 = 819{,}200$$ against $$40 \cdot 262{,}144 = 10{,}485{,}760$$, a factor of 12.8 in favour of self-attention. For n = 4,096: $$8.6 \cdot 10^9$$ against $$1.07 \cdot 10^9$$, a factor of 8 against it. The factors are $$\tfrac{512}{40}$$ and $$\tfrac{4096}{512}$$, as (a) says.

(c) An O is a ceiling with an unnamed constant. Read strictly, the table allows a recurrent layer that costs far less than $$n\,d^2$$, and it allows the two hidden constants to differ by a factor of a hundred. For "faster when n is smaller than d" two more things are needed: both entries must be floors as well, so Θ, and the two constants must be about equal.

Do they hold here? A reader who knows the layers can count. A recurrent layer takes n steps and multiplies a table of d by d numbers with a list of d numbers at each step: $$n\,d^2$$, up to a small factor. Self-attention compares every position with every other, which is $$n^2$$ pairs, and each comparison multiplies d numbers pairwise: $$n^2 d$$, up to a small factor. For these two counts the authors mean Θ and write O, as is common, and the crossing "at n = d" is right as an order of magnitude.

But the attention layer that the paper describes does more than compare. Before and after the comparing it multiplies the list of every position with tables of d by d numbers, four times in all. That is about $$4\,n\,d^2$$ further multiplications, and the table does not mention them. The whole layer is of the order $$n^2 d + n\,d^2$$. For n below d the second term is the larger one, and then the two layers cost the same up to a constant. So the quoted sentence is right about the comparing alone. What attention really gains for short sentences stands in the next column: no step has to wait for another.

(d) $$O(1)$$ is "at most a constant": a quantity that stays below a fixed bound however large n gets. In the second column it says that the number of steps that must wait for one another does not grow with the length of the sequence.

In the third row k is not a fixed number. It is a parameter of the layer, like n and d, and the authors want the reader to see how the path length depends on it: $$\log_k n = \tfrac{\ln n}{\ln k}$$. A quantity that is kept inside an O is one that the author treats as variable. The first column does the same with k and r.

(e) The first row is multiplied by 4, the last by 2. The quotient of the two entries is $$\tfrac{r\,n\,d}{n^2 d} = \tfrac{r}{n}$$, so the restricted layer is cheaper when the neighbourhood r is smaller than the sequence. It pays with the last column: the path length rises from a constant to $$\tfrac{n}{r}$$.

**Check.** $$40^2 = 1600$$, $$512^2 = 262{,}144$$, $$4096^2 \cdot 512 = 8{,}589{,}934{,}592$$ and $$4096 \cdot 262{,}144 = 1{,}073{,}741{,}824$$. Their quotient is exactly 8.

**Answer:** (a) $$\tfrac{n}{d}$$, below 1 when n is below d. (b) 12.8 times cheaper at n = 40, 8 times dearer at n = 4,096. (c) Ceilings only. The sentence needs Θ and about equal constants. Both are roughly true for the comparing, and not for the whole layer, which also costs a multiple of $$n\,d^2$$. (d) Bounded by a constant, and k is a variable of the table. (e) Times 4 and times 2. Cheaper when r is below n.

</details>

**7.** Find the mistake in each argument, and say what is true.

- (a) "Claim: $$1 + 2 + \dots + n = O(n)$$. Proof by induction. For n = 1 the sum is 1, which is $$O(1)$$. If the sum up to n is $$O(n)$$, then the sum up to n + 1 is $$O(n) + (n + 1) = O(n) + O(n) = O(n)$$."
- (b) "$$n^2 + 5n \sim n^2$$ and $$n^2 - 3n \sim n^2$$. So their difference is asymptotically equal to $$n^2 - n^2 = 0$$: for large n the two are practically equal."
- (c) "Method X takes $$O(n^2)$$ steps and method Y takes $$O(n^3)$$ steps. So X is the faster one for large n."
- (d) "$$2 \log_2 n = O(\log_2 n)$$. Put both sides into the exponent of 2: $$2^{2 \log_2 n} = O\!\left(2^{\log_2 n}\right)$$. So $$n^2 = O(n)$$."

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Every O hides a constant, and the constant has to be the same for all n. Write it out. Suppose the sum up to n is at most $$C\,n$$. Then the sum up to n + 1 is at most $$C\,n + (n + 1)$$. For the step to close, this would have to be at most $$C\,(n + 1)$$, with the same C, and that asks for $$n + 1 \le C$$. It fails as soon as n reaches C. The "proof" quietly lets C grow by 1 at every step, and a constant that grows with n is not a constant. The truth: the sum is $$\tfrac{n\,(n+1)}{2} = \Theta(n^2)$$.

(b) A difference of two asymptotically equal quantities is not covered by any rule. The leading terms cancel, and the difference is made of what $$\sim$$ threw away: $$(n^2 + 5n) - (n^2 - 3n) = 8n$$, which passes every bound. And "asymptotically equal to 0" is not even a meaningful statement, since it would need a quotient with 0 below.

(c) Both statements are ceilings. Y may take only n steps on every input, and that would still be $$O(n^3)$$. To conclude that X is faster one needs a floor for Y, such as $$\Omega(n^3)$$, or Θ for both. (Even then the conclusion is about the long run, and the constants decide where it begins.)

(d) The first line is true. The step into the exponent is not allowed: a constant factor in an exponent becomes a power. $$2^{2 \log_2 n} = n^2$$ and $$2^{\log_2 n} = n$$, and the quotient is n. Step 5: exponentials magnify.

**Check.** (a) n = 100 gives 5,050, which is more than 50 times n. (b) At n = 1000 the two are 1,005,000 and 997,000. (d) At n = 1000 the two sides are 10⁶ and 10³.

**Answer:** (a) the constant grows with n; the sum is $$\Theta(n^2)$$. (b) Differences are not safe; the difference is 8n. (c) O is only a ceiling. (d) A constant factor may not be taken through an exponential.

</details>

**8.** Write π(x) for the number of primes up to x. (The letter is a name here and has nothing to do with the circle.) Counting gives

| x | 10³ | 10⁶ | 10⁹ |
| --- | --- | --- | --- |
| π(x) | 168 | 78,498 | 50,847,534 |

The prime number theorem, proved in 1896 by Jacques Hadamard and by Charles de la Vallée Poussin, says

$$\pi(x) \sim \frac{x}{\ln x}$$

- (a) Compute $$\tfrac{x}{\ln x}$$ for the three values of x, and the quotient and the difference of π(x) and it. Which kind of "about" is the theorem?
- (b) The quotients are of the form 1 + (something small). Compare the something with $$\tfrac{1}{\ln x}$$. If that pattern goes on, how large must x be before $$\tfrac{x}{\ln x}$$ is within 1% of π(x)?
- (c) Do the same as in (a) with $$\tfrac{x}{\ln x - 1}$$. Is this function asymptotically equal to π(x) as well? What does that say about the sign ~?
- (d) To make a key, an encryption program needs a prime of 300 digits. It tests random odd numbers of that size, one after the other. About how many must it expect to test?

<details class="check" markdown="1">
<summary>Solution</summary>

(a)

| x | 10³ | 10⁶ | 10⁹ |
| --- | --- | --- | --- |
| $$\tfrac{x}{\ln x}$$ | 144.8 | 72,382 | 48,254,942 |
| quotient | 1.161 | 1.084 | 1.054 |
| difference | 23 | 6,116 | 2,592,592 |

The quotient goes towards 1, and the difference grows. The theorem is of the second kind, and it says nothing about the difference.

(b) The excess over 1 is 0.161, 0.084, 0.054. And $$\tfrac{1}{\ln x}$$ is 0.145, 0.072, 0.048. The two are close: the relative error of the formula is itself about $$\tfrac{1}{\ln x}$$, and that goes to 0 very slowly. For 1% one needs $$\ln x \approx 100$$, so $$x \approx e^{100} \approx 10^{43}$$. No count of primes has come near that. The theorem is true, and the bare formula is still off by more than 1% wherever it has been compared with a count. It becomes good only for numbers as long as those of part (d): at $$10^{300}$$ the same pattern gives an error of $$\tfrac{1}{691}$$, about 0.15%.

(c)

| x | 10³ | 10⁶ | 10⁹ |
| --- | --- | --- | --- |
| $$\tfrac{x}{\ln x - 1}$$ | 169.3 | 78,030 | 50,701,542 |
| quotient | 0.9925 | 1.0060 | 1.0029 |

This is far better: within 1% everywhere. And it is asymptotically equal to π(x) too, because it is asymptotically equal to the first formula: $$\tfrac{x/(\ln x - 1)}{x/\ln x} = \tfrac{\ln x}{\ln x - 1}$$ goes to 1. So two different functions are both "the" asymptotic formula. **The sign ~ picks out a whole family of functions. Which member is a good approximation is a separate question, and ~ does not answer it.**

(d) Between x and 2x there are $$\pi(2x) - \pi(x)$$ primes. This is a difference of two quantities, so care is needed. By the theorem $$\pi(2x) \sim \tfrac{2x}{\ln(2x)} \sim \tfrac{2x}{\ln x}$$, since $$\ln(2x) = \ln x + \ln 2 \sim \ln x$$. So π(2x) is $$(2 + o(1)) \cdot \tfrac{x}{\ln x}$$ and π(x) is $$(1 + o(1)) \cdot \tfrac{x}{\ln x}$$, and the difference is $$(1 + o(1)) \cdot \tfrac{x}{\ln x}$$. The subtraction is safe here because the leading terms, 2 and 1 times the same thing, do not cancel.

So about one number in $$\ln x$$ near x is prime. For 300 digits, $$\ln(10^{300}) = 300 \cdot 2.3026 = 691$$. Among odd numbers the primes are twice as dense, one in 345. The program must expect about 345 tests.

**Check.** (b) $$e^{100}$$ is 10 to the power $$\tfrac{100}{2.3026} = 43.4$$. (d) Near 10⁶ the rule predicts one prime in $$\ln 10^6 = 13.8$$ numbers. The count from 10⁶ to 2 · 10⁶ is 70,435 primes, one in 14.2.

**Answer:** (a) quotients 1.161, 1.084, 1.054; the second kind. (b) About $$\tfrac{1}{\ln x}$$; beyond $$10^{43}$$. (c) Quotients 0.9925, 1.0060, 1.0029; also asymptotically equal. (d) About 345.

</details>

**9.** The step that is too small. A program estimates the rate of change of $$e^x$$ at x = 0, which is exactly 1, with the two quotients of Step 6:

$$\frac{e^h - 1}{h} \qquad\qquad \frac{e^h - e^{-h}}{2h}$$

It runs on a machine that keeps 16 significant digits. The table shows the size of the error of each quotient.

| h | one-sided | symmetric |
| --- | --- | --- |
| 10⁻¹ | 5.2 · 10⁻² | 1.7 · 10⁻³ |
| 10⁻² | 5.0 · 10⁻³ | 1.7 · 10⁻⁵ |
| 10⁻³ | 5.0 · 10⁻⁴ | 1.7 · 10⁻⁷ |
| 10⁻⁴ | 5.0 · 10⁻⁵ | 1.7 · 10⁻⁹ |
| 10⁻⁵ | 5.0 · 10⁻⁶ | 1.2 · 10⁻¹¹ |
| 10⁻⁶ | 5.0 · 10⁻⁷ | 2.7 · 10⁻¹¹ |
| 10⁻⁸ | 6.1 · 10⁻⁹ | 6.1 · 10⁻⁹ |
| 10⁻¹⁰ | 8.3 · 10⁻⁸ | 8.3 · 10⁻⁸ |
| 10⁻¹² | 8.9 · 10⁻⁵ | 3.3 · 10⁻⁵ |

- (a) Read the order of each error, as a power of h, off the first four rows. Give the constant as well.
- (b) Further down the errors grow again. Explain why, and give the order of this second kind of error in h. The machine stores every value with a relative error of up to about $$\varepsilon = 10^{-16}$$.
- (c) For the one-sided quotient the total error is at most about $$\tfrac{h}{2} + \tfrac{2\varepsilon}{h}$$. Find the h that makes this bound smallest, with the inequality of the two means (lesson 5.10). What is the order of the best error in ε?
- (d) For the symmetric quotient the bound is about $$\tfrac{h^2}{6} + \tfrac{\varepsilon}{h}$$. Find a good h by making the two terms equal, and explain why that cannot be off by more than a factor of 2. Give the order of the best error in ε.
- (e) A colleague sets $$h = 10^{-12}$$ "to be on the safe side". What happens?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) One-sided: each division of h by 10 divides the error by 10, and the error is half of h. So it is $$\Theta(h)$$, and $$\sim \tfrac{h}{2}$$. Symmetric: each division of h by 10 divides the error by 100, and at $$h = 10^{-2}$$ it is $$1.7 \cdot 10^{-5} = 0.17\,h^2$$. So it is $$\Theta(h^2)$$, and $$\sim \tfrac{h^2}{6}$$.

(b) The top of each quotient is a difference of two numbers near 1, each stored with an error of up to about ε. The difference can therefore be wrong by up to about 2ε, however small it is itself. Dividing by h makes that $$\tfrac{2\varepsilon}{h}$$ for the one-sided quotient and $$\tfrac{2\varepsilon}{2h} = \tfrac{\varepsilon}{h}$$ for the symmetric one. This error is of the order $$\tfrac1h$$: it *grows* as h shrinks. Lesson 8.2 gave the advice "not too near". Now the reason has an order.

(c) By the inequality of the two means, a sum of two positive numbers is at least twice the root of their product, with equality when the two are equal.

$$\frac{h}{2} + \frac{2\varepsilon}{h} \;\ge\; 2\sqrt{\frac{h}{2} \cdot \frac{2\varepsilon}{h}} = 2\sqrt{\varepsilon}$$

Equality holds when $$\tfrac{h}{2} = \tfrac{2\varepsilon}{h}$$, which is $$h = 2\sqrt{\varepsilon} = 2 \cdot 10^{-8}$$. The best bound is $$2\sqrt\varepsilon = 2 \cdot 10^{-8}$$. The best error is of the order $$\sqrt\varepsilon$$: of the 16 digits of the machine, the one-sided quotient can deliver about 8.

(d) Equal terms: $$\tfrac{h^2}{6} = \tfrac{\varepsilon}{h}$$ gives $$h^3 = 6\varepsilon$$, so $$h = (6 \cdot 10^{-16})^{1/3} = 8.4 \cdot 10^{-6}$$. The bound there is twice one term: $$2 \cdot \tfrac{(8.4 \cdot 10^{-6})^2}{6} = 2.4 \cdot 10^{-11}$$.

Why is that nearly the best? One term rises with h and the other falls. To the left of the balance point the falling term is larger than its value there, and to the right the rising term is. So for every h the sum is at least the common value of the two terms at the balance point. The sum at the balance point is twice that value. So the best possible sum lies between one and two times the common value, and the balance point is within a factor of 2 of the best.

The best error is of the order $$\varepsilon^{2/3}$$: about 11 of the 16 digits.

(e) At $$h = 10^{-12}$$ the errors are $$8.9 \cdot 10^{-5}$$ and $$3.3 \cdot 10^{-5}$$. Four digits are right, where h = 10⁻⁵ would have given eleven. With a step that is too small the rounding error is the whole error.

**Check.** The table has its smallest one-sided error at $$h = 10^{-8}$$ and its smallest symmetric error at $$h = 10^{-5}$$, where (c) and (d) put them. From $$h = 10^{-8}$$ down, where rounding rules, the errors in the table stay below the bounds, as they should: the bounds are for the worst case of the rounding. In the first row the one-sided error, 0.052, is a little above $$\tfrac{h}{2} = 0.05$$. That is the next term, about $$\tfrac{h^2}{6}$$, which the word "about" in (c) has left out.

**Answer:** (a) $$\sim \tfrac{h}{2}$$ and $$\sim \tfrac{h^2}{6}$$. (b) Rounding, of the order $$\tfrac{\varepsilon}{h}$$. (c) $$h = 2 \cdot 10^{-8}$$, best error of the order $$\sqrt\varepsilon$$. (d) $$h = 8.4 \cdot 10^{-6}$$, best error of the order $$\varepsilon^{2/3}$$. (e) Only four digits are right.

</details>

**10.** Three roads to π. Each table shows a sequence that converges to π = 3.14159265358979…

The first adds up $$4\left(1 - \tfrac13 + \tfrac15 - \tfrac17 + \dots\right)$$, a sum that Stage 11 explains.

| terms n | sum |
| --- | --- |
| 10 | 3.041840 |
| 100 | 3.131593 |
| 1,000 | 3.140593 |

The second is Archimedes' road. A regular polygon with n corners on a circle of radius 1 has half the perimeter $$n \sin\tfrac{\pi}{n}$$, and each step doubles n.

| corners n | half perimeter |
| --- | --- |
| 6 | 3.000000 |
| 12 | 3.105829 |
| 24 | 3.132629 |
| 48 | 3.139350 |
| 96 | 3.141032 |

The third uses the two means of lesson 8.5. Gauss knew it, and Eugene Salamin and Richard Brent each published it in 1976.

| steps | value |
| --- | --- |
| 1 | 3.140579250522 |
| 2 | 3.141592646214 |
| 3 | 3.14159265358979323828 |

- (a) Work out the errors. Give the order of the error of the first road in n, of the second in n, and say what one step does to the error on the third.
- (b) How much work is ten correct places after the point on each road?
- (c) Prove that the error of the second road is $$O\!\left(\tfrac{1}{n^2}\right)$$. You may use that $$0 \le x - \sin x \le x^3$$ for x between 0 and 1, which follows from the cage of lesson 6.14.
- (d) Archimedes did not count corners. He counted doublings: k doublings from the hexagon give $$n = 6 \cdot 2^k$$ corners. What is the order of the error in k? Is the second road slow or fast?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) First road: the errors are 0.0998, 0.0100 and 0.0010, which is $$\tfrac1n$$ almost exactly. Order $$\tfrac1n$$.

Second road: 0.141593, 0.035764, 0.008964, 0.002242, 0.000561. Each doubling of n divides the error by 4.0, so the order is $$\tfrac{1}{n^2}$$. The error times n² is 5.10, 5.15, 5.16, 5.17, 5.17: the error is asymptotically equal to $$\tfrac{5.17}{n^2}$$.

Third road: the errors are $$1.0 \cdot 10^{-3}$$, $$7.4 \cdot 10^{-9}$$ and $$1.8 \cdot 10^{-19}$$. Each is even smaller than the square of the one before, by a factor of about 140 and then 300. The number of correct digits a little more than doubles: 3, 8, 19.

(b) First road: $$\tfrac1n < 10^{-10}$$ needs ten thousand million terms. Second road: $$\tfrac{5.17}{n^2} < 10^{-10}$$ needs n above 227,000, which the doubling reaches at $$6 \cdot 2^{16} = 393{,}216$$ corners, after 16 doublings. Third road: three steps, with nine places to spare.

(c) Put $$x = \tfrac{\pi}{n}$$, which lies between 0 and 1 for n from 4 on. Then $$n = \tfrac{\pi}{x}$$ and

$$\pi - n \sin\frac{\pi}{n} = n\,(x - \sin x) \le n\,x^3 = \frac{\pi^3}{n^2}$$

and the left side is not negative. Witnesses: $$C = \pi^3 = 31$$ and N = 4. The true constant, 5.17, is $$\tfrac{\pi^3}{6}$$. The proof was generous by a factor of 6, and it proves the order all the same.

(d) With $$n = 6 \cdot 2^k$$ the error is of the order $$\tfrac{1}{36 \cdot 4^k}$$, that is $$\Theta\!\left(4^{-k}\right)$$. In k this is an exponential: every doubling multiplies the error by a quarter and adds 0.6 of a decimal digit. Counted in corners the road is slow, of the order $$\tfrac{1}{n^2}$$. Counted in doublings it is fast. Both are true. **An order means nothing until you say in what.** Archimedes got from one polygon to the next with one square root, by the half-angle formula of lesson 6.8, so for him the doubling was the unit of work.

**Check.** For (c) at n = 96: $$\tfrac{31}{96^2} = 0.0034$$, and the true error is 0.00056, below the bound. For (d): $$\log_{10} 4 = 0.602$$.

**Answer:** (a) $$\tfrac1n$$; $$\tfrac{1}{n^2}$$; the error is squared. (b) 10¹⁰ terms; 16 doublings; 3 steps. (c) $$C = \pi^3$$, N = 4. (d) $$\Theta(4^{-k})$$: slow in n, fast in k.

</details>

### Stretch

**11.** A rung between the rungs.

- (a) Prove $$n^{100} = O(2^n)$$ by naming witnesses. Use $$\ln(1 + u) \le u$$ from lesson 8.5.
- (b) Let $$q(n) = n^{\ln n}$$. Show that q grows faster than every power of n and more slowly than every exponential: $$n^k = o(q)$$ for every k, and $$q = o(c^n)$$ for every c above 1.
- (c) Show that the ladder has no first rung above the constants and no last rung: for every f that passes every bound there are a g and a G that pass every bound with $$g = o(f)$$ and $$f = o(G)$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$n^{100} \le 2^n$$ is the same as $$100 \log_2 n \le n$$, after taking the logarithm to base 2 on both sides. At n = 1000 the left side is $$100 \cdot 9.966 = 996.6$$, so it holds. Now let n grow by 1. The right side grows by 1. The left side grows by

$$100 \log_2\!\left(1 + \frac1n\right) = \frac{100}{\ln 2} \cdot \ln\!\left(1 + \frac1n\right) \le \frac{144.3}{n}$$

which is less than 1 for n from 145 on. So from n = 1000 on the right side gains more than the left at every step, and the inequality stays true. Witnesses: C = 1 and N = 1000.

(b) Write everything as a power of e: $$q(n) = e^{(\ln n)^2}$$, $$n^k = e^{k \ln n}$$ and $$c^n = e^{n \ln c}$$.

Against a power: $$\tfrac{n^k}{q(n)} = e^{(k - \ln n) \ln n}$$. As soon as $$\ln n \ge k + 1$$ the exponent is at most $$-\ln n$$, so the quotient is at most $$\tfrac1n$$ and goes to 0.

Against an exponential: $$\tfrac{q(n)}{c^n} = e^{(\ln n)^2 - n \ln c}$$. Every power beats every power of the logarithm, so $$\tfrac{(\ln n)^2}{n}$$ goes to 0, and from some index on $$(\ln n)^2 \le \tfrac12\,n \ln c$$. From there on the exponent is at most $$-\tfrac12\,n \ln c$$, which goes to −∞, and the quotient goes to 0.

(c) Take $$g = \ln f$$ and $$G = e^f$$. Both pass every bound when f does. Put x = f(n), which passes every bound. Then $$\tfrac{g}{f} = \tfrac{\ln x}{x}$$ goes to 0 because every power beats the logarithm, and $$\tfrac{f}{G} = \tfrac{x}{e^x}$$ goes to 0 because the exponential beats every power.

**Check.** (b) At n = 100: $$n^4 = 10^8$$, $$q = e^{21.2} = 1.6 \cdot 10^9$$ and $$2^n = 1.3 \cdot 10^{30}$$. At n = 10⁶: $$n^4 = 10^{24}$$, $$q = 10^{82.9}$$ and $$2^n = 10^{301{,}030}$$.

**Answer:** (a) C = 1, N = 1000. (b) Proved: q lies strictly between all powers and all exponentials. (c) $$\ln f$$ and $$e^f$$ serve.

</details>

**12.** The order of a sum. A sum of n terms has no dominant term to divide by. Two tricks find its order all the same.

- (a) Let $$S(n) = 1^p + 2^p + \dots + n^p$$ with a fixed p that is not negative. Show $$S(n) = \Theta(n^{p+1})$$. For the floor, look only at the upper half of the terms.
- (b) Show in the same way that $$\ln(n!) = \Theta(n \ln n)$$, without Stirling's formula.
- (c) Try the trick on the harmonic sum $$H_n$$ and say why it fails. Then group the terms between the powers of 2 and show $$H_n = \Theta(\log n)$$.
- (d) Find the order of $$1 + c + c^2 + \dots + c^n$$ for c above 1, for c = 1 and for c between 0 and 1.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Ceiling: each of the n terms is at most $$n^p$$, so $$S(n) \le n \cdot n^p = n^{p+1}$$. Floor: the terms with k at least $$\tfrac{n}{2}$$ number at least $$\tfrac{n}{2}$$, and each is at least $$\left(\tfrac{n}{2}\right)^p$$. So

$$S(n) \ge \frac{n}{2} \cdot \left(\frac{n}{2}\right)^p = \frac{n^{p+1}}{2^{p+1}}$$

Witnesses: $$c = 2^{-(p+1)}$$ and C = 1, from n = 1 on.

(b) $$\ln(n!) = \ln 1 + \ln 2 + \dots + \ln n$$. Ceiling: n terms, each at most $$\ln n$$. Floor: at least $$\tfrac{n}{2}$$ terms are at least $$\ln\tfrac{n}{2}$$, and $$\ln\tfrac{n}{2} \ge \tfrac12 \ln n$$ from n = 4 on, because that is the same as $$n \ge 4$$. So

$$\frac14\,n \ln n \;\le\; \ln(n!) \;\le\; n \ln n \qquad \text{for } n \ge 4$$

(c) The upper half of the terms of $$H_n$$ are each at least $$\tfrac1n$$, and there are about $$\tfrac{n}{2}$$ of them. That gives the floor $$\tfrac12$$, which is true and useless. The trick works when the largest terms carry the sum. Here the terms shrink, and no half carries it.

Group instead as lesson 5.4 did: 1, then $$\tfrac12$$ and $$\tfrac13$$, then $$\tfrac14$$ to $$\tfrac17$$, and so on. The group that starts at $$\tfrac{1}{2^j}$$ has $$2^j$$ terms, each above $$\tfrac{1}{2^{j+1}}$$ and at most $$\tfrac{1}{2^j}$$, so its sum lies between $$\tfrac12$$ and 1. For $$n = 2^m$$ there are m full groups and one last term:

$$\frac{m}{2} \;<\; H_n \;\le\; m + 1 \qquad \text{with } m = \log_2 n$$

For an n between $$2^m$$ and $$2^{m+1}$$ use that the sums rise: $$H_n$$ lies between $$\tfrac{m}{2}$$ and m + 2, while $$\log_2 n$$ lies between m and m + 1. So for every n from 2 on, $$\tfrac14 \log_2 n \le H_n \le 3 \log_2 n$$, and that is $$\Theta(\log n)$$. Every group weighs about the same, so the sum is of the order of the number of groups.

(d) By the formula for the geometric sum (lesson 5.2) the sum is $$\tfrac{c^{n+1} - 1}{c - 1}$$ when c is not 1.

For c above 1 it lies between $$c^n$$, its last term, and $$\tfrac{c}{c - 1} \cdot c^n$$. So it is $$\Theta(c^n)$$: the sum is of the order of its last term. For c = 1 it is n + 1, which is $$\Theta(n)$$. For c between 0 and 1 it lies between 1, its first term, and $$\tfrac{1}{1 - c}$$. So it is $$\Theta(1)$$.

**A sum of terms that grow by a fixed factor is of the order of its largest term. A sum of equal terms is their number times one of them.** Lesson 19.5 builds a whole method for the cost of programs on these three cases.

**Check.** (a) p = 1: the sum $$\tfrac{n\,(n+1)}{2}$$ lies between $$\tfrac{n^2}{4}$$ and $$n^2$$. (b) $$\ln(100!) = 363.7$$, between $$\tfrac14 \cdot 460.5 = 115.1$$ and 460.5. (c) $$H_{1024} = 7.51$$, between 5 and 11. (d) $$1 + 2 + \dots + 2^{10} = 2047$$, between 1024 and 2048.

**Answer:** (a) $$\Theta(n^{p+1})$$ with $$c = 2^{-(p+1)}$$, C = 1. (b) $$\tfrac14 n \ln n \le \ln(n!) \le n \ln n$$. (c) The upper half gives only $$\tfrac12$$; the groups give $$\Theta(\log n)$$. (d) $$\Theta(c^n)$$, $$\Theta(n)$$, $$\Theta(1)$$.

</details>

**13.** Where the signs end. Prove or refute each statement.

- (a) Let f(n) be n for even n and $$n^2$$ for odd n, and let $$g(n) = n^{1.5}$$. Then $$f = O(g)$$ or $$g = O(f)$$.
- (b) If $$f = \Theta(g)$$, then $$f \sim c\,g$$ for some constant c.
- (c) If $$f = O(g)$$ and f is not $$\Theta(g)$$, then $$f = o(g)$$.
- (d) If $$f = \Theta(g)$$, then $$g = \Theta(f)$$.
- (e) If $$f = o(g)$$, then f is not $$\Omega(g)$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) False. Along the even n the quotient of f by g is $$n^{-0.5}$$, which goes to 0. Along the odd n it is $$n^{0.5}$$, which passes every bound. So the quotient of f by g has no ceiling, and neither has the quotient of g by f. The two functions cannot be compared. With numbers one of $$a \le b$$ and $$b \le a$$ always holds. With orders it need not.

(b) False. $$f(n) = (2 + \sin n)\,n$$ and g(n) = n: the quotient stays between 1 and 3, and it has no limit, because $$\sin n$$ has none (lesson 8.5). So no c works.

(c) False. Let f(n) be n for even n and 1 for odd n, and g(n) = n. Then f is at most g, so $$f = O(g)$$. Along the odd n the quotient goes to 0, so there is no floor, and f is not $$\Theta(g)$$. Along the even n the quotient is 1, so it does not go to 0, and f is not $$o(g)$$. "A ceiling and no floor" is weaker than "of smaller order".

(d) True. From some index on, $$c\,g \le f \le C\,g$$ with positive c and C. Divide the right half by C and the left half by c: $$\tfrac1C\,f \le g \le \tfrac1c\,f$$. Those are witnesses for $$g = \Theta(f)$$.

(e) True. Suppose $$f \ge c\,g$$ from some index on, with a positive c. Then the quotient of f by g stays at or above c and cannot go to 0. That contradicts $$f = o(g)$$.

**Check.** (a) At n = 100 the quotient is 0.1, and at n = 101 it is 10.05. (c) At n = 100 the quotient is 1, and at n = 101 it is 0.0099.

**Answer:** (a) false, (b) false, (c) false, (d) true, (e) true.

</details>

## In a paper

Jack Edmonds, "Paths, Trees, and Flowers", Canadian Journal of Mathematics, volume 17, 1965, pages 449 to 467.

The paper solves a problem about pairing. Take a number of points, called vertices, and join some pairs of them by lines, called edges. Think of people, with an edge between two who are willing to share an office. A matching is a set of edges of which no two meet the same vertex: a way to fill offices so that nobody sits in two. The task is to find a matching with as many edges as possible. (Stage 19 works with such graphs. Nothing about them is needed here.)

Before Edmonds describes his method, he stops for a section that he calls "Digression". It has no formula in it. It is one of the two places where the idea of this lesson entered the study of algorithms (the other is a paper by Alan Cobham, printed in the same year): that a method should be judged by the order of its cost, and that the line that matters runs between the powers and the exponentials. The sign O was not yet in common use for this, and Θ did not exist. [The lab of this stage](/math/limits-and-continuity/paper-lab/) reads the paper of 1976 that settled what O, Ω and Θ mean. Edmonds has to say everything in words.

> There is an obvious finite algorithm, but that algorithm increases in difficulty exponentially with the size of the graph. It is by no means obvious whether or not there exists an algorithm whose difficulty increases only algebraically with the size of the graph.

"Algebraically" means like a power of the size. Today one says "polynomially". Then he makes the notion exact enough to argue with.

> Once a measure of problem-size is chosen, we can define $$F_A(N)$$ to be the least upper bound on the cost of applying algorithm A to problems of size N.

His next paragraph opens with the two sentences that this lesson has been preparing:

> When the measure of problem-size is reasonable and when the sizes assume values arbitrarily large, an asymptotic estimate of $$F_A(N)$$ (let us call it the order of difficulty of algorithm A) is theoretically important. It cannot be rigged by making the algorithm artificially difficult for smaller sizes.

And he says why it matters:

> For practical purposes the difference between algebraic and exponential order is often more crucial than the difference between finite and non-finite.

At the end of the section comes the claim for his own method:

> An upper bound on the order of difficulty of the matching algorithm is $$n^4$$, where n is the number of vertices in the graph.

The reason follows in five sentences. The method grows a number of trees inside the graph, "at most n". Each tree grows by branching "at most n times". Each branching may lead to a tracing back through "at most n" edges of the tree. Other work at these three levels "is majorized by the work already cited". And the work of finding and labelling the vertex at the other end of an edge "need not increase more than linearly with n".

**Do it by hand.**

*The obvious algorithm.* It tries every way of pairing the vertices. Count the ways for n vertices, n even, in the worst case that every two vertices are joined. The first vertex can take any of n − 1 partners. The first vertex that is still free can take any of n − 3. And so on: there are $$(n - 1)(n - 3) \cdots 3 \cdot 1$$ complete pairings.

| vertices n | 10 | 20 | 30 | 40 |
| --- | --- | --- | --- | --- |
| complete pairings | 945 | 654,729,075 | 6.2 · 10¹⁵ | 3.2 · 10²³ |
| $$n^4$$ | 10,000 | 160,000 | 810,000 | 2,560,000 |

On a machine that does a million steps in a second, which only the fastest machines of 1965 came near, forty vertices take 2.6 seconds at the cost $$n^4$$. The obvious algorithm takes ten thousand million years.

*The fourth power.* Edmonds' five sentences are the product rule of Step 5, used three times. At most n trees, times at most n branchings for each tree, times at most n steps back for each branching, times work for each step that is at most a multiple of n: $$n \cdot n \cdot n \cdot n$$. And "majorized by the work already cited" is the sum rule. Work of the same or a smaller order, added at some level, does not change the order of the whole.

*How fast is "exponentially"?* The count of pairings has $$\tfrac{n}{2}$$ factors. Use the trick of problem 12: at least $$\tfrac{n}{4}$$ of the factors are $$\tfrac{n}{2}$$ or more, and none is below 1. So the count is at least $$\left(\tfrac{n}{2}\right)^{n/4}$$, which is the n-th power of $$\left(\tfrac{n}{2}\right)^{1/4}$$. That base passes every bound, so the count outgrows $$c^n$$ for every c. On the ladder of Step 2 the obvious algorithm stands with the factorials, above every exponential.

**Read the claims closely.**

*"Exponentially" is used loosely.* The last computation shows it. Edmonds, like many authors after him, says "exponential" for everything above the powers. When a paper says that a cost is exponential, it may mean $$2^n$$, or $$n!$$, or $$2^{\sqrt n}$$. If the exact rung matters to you, look for the formula.

*"An upper bound on the order."* The claim is a ceiling: in today's signs, $$F(n) = O(n^4)$$. Edmonds does not say that his method ever takes $$n^4$$ steps. And for the problem, that many are not needed. Harold Gabow organised the same method in 1976 so that it needs $$O(n^3)$$ steps, and in 1980 Silvio Micali and Vijay Vazirani gave a method with $$O(\sqrt{n} \cdot m)$$ steps for a graph with m edges. Neither result contradicts the sentence of 1965. They are ceilings for other ways of doing the work. Even for one and the same method, a better argument can lower a ceiling, and it cannot refute the higher one.

*Which quantity is F?* The quotation defines it with care: the "least upper bound" of the cost over all problems of one size, which is the worst case. (The phrase "least upper bound" returns in lesson 8.9.) And the size has to be chosen first. Edmonds counts vertices. A graph with n vertices has at most $$\tfrac{n\,(n-1)}{2}$$ edges, so a cost that is bounded by a power of the number of edges is also bounded by a power of the number of vertices. For the other direction leave out the vertices that no edge meets, since no matching can use them. Every edge has two ends, so the vertices that remain are at most twice as many as the edges. For the line between powers and exponentials the choice does not matter. For the exponent it does.

*"It cannot be rigged."* This is the clause "from some N on" of the definitions in Step 4. Whatever a method does for the sizes below some bound changes a constant, and no order.

*"Often more crucial."* The weight lies on "often", and Edmonds says so himself in the next paragraph:

> It would be unfortunate for any rigid criterion to inhibit the practical development of algorithms which are either not known or known not to conform nicely to the criterion.

He names an example, the simplex method for planning problems, and asks how good it is. Seven years later Victor Klee and George Minty answered, in a paper called "How good is the simplex algorithm?". They built inputs on which it needs a number of steps that doubles with every further variable. It is used every day all the same, because inputs of that kind do not come up in practice. A worst case is a statement about the worst input, and yours may be kinder. In the other direction, a method with the cost $$n^{100}$$ is "good" by the criterion and useless. Step 2 found that $$1.01^n$$ stays below it up to n = 117,309.

*"Seemingly none better."* As another problem that had only exponential methods, Edmonds names the question whether two graphs are the same graph with the vertices renamed. For fifty years the best methods known stayed far above every power. In 2015 László Babai announced a method for it whose cost is of the kind of problem 11(b): above every power and below every exponential. The ladder has more rungs than the two that Edmonds drew his line between. Whether a power is enough for this problem is still not known.

<details class="check" markdown="1">
<summary>Work it: two ceilings and an hour of computing</summary>

A later article says: "Our version of the matching algorithm runs in $$O(n^3)$$ time. Edmonds' original runs in $$O(n^4)$$."

- (a) Read strictly, does the sentence say that the new version is faster?
- (b) Suppose the worst cases are in fact $$50\,n^3$$ and $$2\,n^4$$ steps. From which n on is the new version faster? Which one is faster for a graph of 20 vertices?
- (c) A machine does a million steps in a second. How large a graph can each version be sure to handle in an hour? And on a machine that is 1,000 times faster?
- (d) How far does the obvious algorithm get in the same hour, on each machine?

**Solution.**

(a) No. Both statements are ceilings. They would both be true if the two versions took exactly the same number of steps. The sentence becomes a comparison only if the $$n^4$$ of the original is also a floor, which the article would have to show.

(b) $$50\,n^3 < 2\,n^4$$ exactly when n is above 25. At n = 20 the new version needs 400,000 steps and the original 320,000: the original is faster. The better order wins from 26 vertices on.

(c) An hour is $$3.6 \cdot 10^9$$ steps.

$$\begin{aligned} &50\,n^3 \le 3.6 \cdot 10^9 \;\Rightarrow\; n \le 416 \\[4pt] &2\,n^4 \le 3.6 \cdot 10^9 \;\Rightarrow\; n \le 205 \end{aligned}$$

On the faster machine the budget is $$3.6 \cdot 10^{12}$$, and the reaches are 4,160 and 1,158. The machine multiplies the reach by $$1000^{1/3} = 10$$ for the cube and by $$1000^{1/4} = 5.6$$ for the fourth power, as Example 1 said: under a power, speed multiplies the reach.

(d) The pairings number $$6.5 \cdot 10^8$$ for 20 vertices and $$1.4 \cdot 10^{10}$$ for 22. So the obvious algorithm handles 20 vertices in the hour. On the faster machine: $$3.2 \cdot 10^{11}$$ for 24 vertices and $$7.9 \cdot 10^{12}$$ for 26, so it handles 24. A thousand times the speed buys four more vertices.

**Check.** $$416^3 \cdot 50 = 3.60 \cdot 10^9$$ and $$205^4 \cdot 2 = 3.53 \cdot 10^9$$, and both are within the budget, while $$206^4 \cdot 2 = 3.60 \cdot 10^9$$ is just over it.

**Answer:** (a) No. (b) From n = 26 on; the original, at n = 20. (c) 416 and 205 vertices, then 4,160 and 1,158. (d) 20 vertices, then 24.

</details>

## In code

Optional. Nothing later depends on it.

When a formula for the cost is not at hand, the order can be measured. The program below sorts lists of random numbers in two ways and counts the comparisons that each way makes. Sorting by insertion takes each item in turn and moves it back past the larger ones, as lesson 5.3 did with a hand of cards. Sorting by merging splits the list in two, sorts each half in the same way and merges the two sorted halves, which lesson 5.6 counted with a recurrence. This site's page on [merge sort](/algorithms/searching/merge-sort/) has more on it. The sizes double from row to row. The last two columns are the test of Step 6, turned towards large n: the quotient of each count by the one before, and the logarithm to base 2 of that quotient, which is the measured exponent.

```python
"""Measure an order of growth: count the comparisons of two sorting methods."""
import math
import random


def insertion_sort(items):
    """Sort a copy by insertion and return the number of comparisons."""
    a = list(items)
    count = 0
    for i in range(1, len(a)):
        x = a[i]
        j = i - 1
        while j >= 0:
            count += 1
            if a[j] <= x:
                break
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = x
    return count


def merge_sort(items):
    """Sort by merging. Return the sorted list and the comparisons."""
    if len(items) <= 1:
        return list(items), 0
    mid = len(items) // 2
    left, c1 = merge_sort(items[:mid])
    right, c2 = merge_sort(items[mid:])
    out, i, j, count = [], 0, 0, c1 + c2
    while i < len(left) and j < len(right):
        count += 1
        if left[i] <= right[j]:
            out.append(left[i])
            i += 1
        else:
            out.append(right[j])
            j += 1
    out += left[i:] + right[j:]
    return out, count


def table(name, counter, sizes, rng):
    """Print the counts, their quotients and the measured exponents."""
    print(name)
    print("      n   comparisons   quotient   exponent")
    last = None
    for n in sizes:
        data = [rng.random() for _ in range(n)]
        count = counter(data)
        if last is None:
            print(f"{n:7d} {count:13,d}")
        else:
            q = count / last
            print(f"{n:7d} {count:13,d} {q:10.2f} {math.log2(q):10.2f}")
        last = count


if __name__ == "__main__":
    rng = random.Random(1965)
    sizes = [250, 500, 1000, 2000, 4000]
    table("insertion", insertion_sort, sizes, rng)
    table("merging", lambda d: merge_sort(d)[1], sizes, rng)
```

```text
insertion
      n   comparisons   quotient   exponent
    250        15,382
    500        61,953       4.03       2.01
   1000       256,072       4.13       2.05
   2000     1,008,836       3.94       1.98
   4000     3,999,718       3.96       1.99
merging
      n   comparisons   quotient   exponent
    250         1,676
    500         3,857       2.30       1.20
   1000         8,712       2.26       1.18
   2000        19,415       2.23       1.16
   4000        42,770       2.20       1.14
```

For the insertion the count is multiplied by 4 at every doubling. The measured exponent is 2, and the cost is of the order $$n^2$$. The count itself is close to $$\tfrac{n^2}{4}$$.

For the merging the measured exponent lies between 1.14 and 1.20. It would be easy to write down "of the order $$n^{1.2}$$, or perhaps $$n^{1.15}$$" and to be wrong.

**Your turn.** Decide whether the cost of merging is a power of n. Print one more column: the count divided by n, and what each doubling adds to it. Go up to n = 16,000. Then say which of the two it is: a power such as $$n^{1.17}$$, or $$n \log_2 n$$.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
rng = random.Random(1965)
print("      n   comparisons   per item   added")
last = None
for n in [250, 500, 1000, 2000, 4000, 8000, 16000]:
    data = [rng.random() for _ in range(n)]
    count = merge_sort(data)[1]
    per = count / n
    gain = "" if last is None else f"{per - last:8.2f}"
    print(f"{n:7d} {count:13,d} {per:10.2f} {gain}".rstrip())
    last = per
```

```text
      n   comparisons   per item   added
    250         1,668       6.67
    500         3,862       7.72     1.05
   1000         8,721       8.72     1.00
   2000        19,405       9.70     0.98
   4000        42,840      10.71     1.01
   8000        93,622      11.70     0.99
  16000       203,299      12.71     1.00
```

Each doubling adds 1.00 to the comparisons per item, give or take a few hundredths. A quantity that grows by a fixed amount when n doubles is a logarithm to base 2, so the count per item is $$\log_2 n$$ minus a constant, and the cost is $$n \log_2 n$$ to leading order. If the cost were of the order $$n^{1.17}$$, the count per item would be of the order $$n^{0.17}$$, and every doubling would multiply it by $$2^{0.17} = 1.125$$. The additions would grow from row to row, from 0.83 at the top of this table to 1.5 at the bottom, and they do not.

The first table already held a hint. A power has the same measured exponent at every size, and here the exponent drifts: 1.20, 1.18, 1.16, 1.14. It is on its way down to 1, and it will take for ever to arrive. The measured exponent is not wrong. It is the steepness of the curve at the sizes that were measured, and nothing more. A measurement over one range of sizes can make an order likely or unlikely. It can neither prove one nor refute one, because an order speaks about all sizes from some point on. Here lesson 5.6 gives the proof: halving n down to 1 takes $$\log_2 n$$ rounds, with at most n comparisons in each.

</details>
