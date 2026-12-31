---
title: "Paper Lab 9: The Calculus of Differences. Leibniz 1684 and Back-Propagation 1986"
description: "In October 1684 Leibniz published the rules of differentiation in six and a half pages, without a proof and with a row of printer's and author's slips that you can find with a pocket calculator. In October 1986 Rumelhart, Hinton and Williams published four numbered formulas that are the same rules run backwards, and with them networks learned. You rebuild both: the definition of dx, the rules, the equation that nobody would multiply out, the law of refraction in three lines, then a network by hand, forwards and backwards. At the end you run the 1684 equation through the 1986 procedure, audit the paper's first figure and see what happens when its network is trained again."
kind: practice
level: Intermediate
time: 9 h
math: true
prereqs:
  - /math/differential-calculus/mixed-practice/
next:
  - /math/integral-calculus/adding-up-change/
---

This lab reads two papers that are 302 years apart. Both appeared in an October, and both answer the same question.

How do you find the rate of change of something that is too long to write down as one formula? In 1684 the long thing is an equation full of fractions and roots. In 1986 it is a network with hundreds of numbers inside. Both papers give the same answer. Do not write it down as one formula. Give every piece in the middle a name, find the rate of each small step, and pass the rates along.

The difference is the direction. Leibniz passes them along in the order in which the quantities are computed. Rumelhart, Hinton and Williams start at the end and go back. That turn is the whole invention of the second paper, and by the end of Part 8 you will know what it saves.

There is a second reason to read these two. The first paper is the birth certificate of this stage, and it is full of slips. A wrong line in the first definition, two words exchanged, a minus sign where a plus belongs. None of them did harm for long, because a calculus can be tested. You will find them with the tools of a reader: an easy case, a small step, a unit that does not fit.

Every tool is from this stage: the derivative as the slope of the tangent from [lesson 9.1](/math/differential-calculus/the-derivative-at-a-point/), products and quotients from [lesson 9.4](/math/differential-calculus/products-and-quotients/), the chain rule from [lesson 9.5](/math/differential-calculus/the-chain-rule/), equations between x and y from [lesson 9.8](/math/differential-calculus/implicit-differentiation-and-related-rates/), the differential in several letters from [lesson 9.9](/math/differential-calculus/linear-approximation-and-error-propagation/), the second derivative from [lesson 9.10](/math/differential-calculus/the-second-derivative/), and least values from [lesson 9.11](/math/differential-calculus/maxima-and-minima/) and [lesson 9.12](/math/differential-calculus/optimisation-from-words/).

The first paper is Parts 1 to 6 and makes two sittings, with a good place to stop after Part 3. The second paper is Parts 7 to 10 and makes two more, with a stop after Part 8.

## The papers

- G. G. L. (Gottfried Wilhelm Leibniz), "Nova methodus pro maximis et minimis, itemque tangentibus, quae nec fractas nec irrationales quantitates moratur, et singulare pro illis calculi genus", Acta Eruditorum, Leipzig, October 1684, pages 467 to 473. In English: "A new method for greatest and least values, and also for tangents, which is not stopped by fractional or irrational quantities, and a singular kind of calculus for them".
- David E. Rumelhart, Geoffrey E. Hinton and Ronald J. Williams, "Learning representations by back-propagating errors", Nature, volume 323, 9 October 1986, pages 533 to 536.

Leibniz wrote in Latin. His sentences are translated for this page from the print of 1684. A sentence in quotation marks, or a quoted block, is the authors' own: word for word for the second paper, and in this translation for the first. Everything else is this page's wording. The figures are drawn for this page. The numbers on which you try the rules are this page's too, except where the text says that a number stands in a paper.

The October issue of 1684 was printed more than once. For this page two scanned copies were read side by side, and they are not the same printing. Where they differ, the text says so.

Leibniz's page needs a small dictionary.

- The **axis** is the x axis, and it starts at A. An **ordinate** is the height of a curve above the axis at one place, and the **abscissa** x is the distance from A to its foot.
- A **colon** is a division: x : y is x divided by y. A bar over several letters is a bracket. **aequ.** is the equals sign.
- **xx** is x².
- **ddv** is the difference of the differences, in today's words the second differential.
- A **member** of an equation is a piece that is added or subtracted.

The authors of 1986 need less.

- A **unit** is one number of the network, its **state**. A **weight** is the number on a connection between two units.
- $$w_{ji}$$ is the weight on the connection **from** i **to** j. The order of the letters is the other way round from what most people expect.
- A **sweep** is one run through all examples.

## The question

Before 1684 there were methods for tangents. Fermat had one, and there were others by Hudde and Sluse. They worked on polynomials, and they were quick there. But when an equation had fractions or roots in it, the methods asked you to remove them first, by multiplying out and by squaring. Lesson 9.8 did that with small equations. With three different roots the result can fill a page. Leibniz puts the point into his title: a method that fractions and roots do not stop.

Around 1980 there was a rule for training a network whose inputs are connected directly to its outputs. For every weight one can say at once how the error depends on it. The authors write that learning becomes "more interesting but more difficult when we introduce hidden units whose actual or desired states are not specified by the task". A hidden unit sits in the middle. Nobody tells it what it should do. So how does the error at the far end depend on a weight in the middle?

Both questions ask for a derivative through a long chain. Part 5 answers the first one, and Part 8 the second.

## Part 1: What dx is

The paper starts without an introduction. It has a drawing with four curves, and it begins to name the lines in it:

> Let there be an axis AX and several curves, such as VV, WW, YY, ZZ, whose ordinates, perpendicular to the axis, VX, WX, YX, ZX, shall be called v, w, y, z in that order. And AX itself, the piece cut off on the axis, shall be called x. Let the tangents be VB, WC, YD, ZE, meeting the axis in the points B, C, D, E in that order. Now let some straight line, chosen at will, be called dx, and let the line which is to dx as v (or w, or y, or z) is to VB (or WC, or YD, or ZE) be called dv (or dw, or dy, or dz), or the difference of these v (or w, or y, or z).

That is the definition of dx and dv, the first in print. One curve is enough to follow it.

{% include figure.html name="lab9-tangent" caption="One of the four curves. V is the point of the curve, X its foot on the axis, and B the place where the tangent at V meets the axis. The line dx is chosen at will. The line dv then follows by a proportion." %}

The line from X to B is called the **subtangent** today. It is the shadow of the tangent on the axis. Leibniz has no name for it here.

**1.** Test the definition on a curve that you know: v = x²/4, at the place x = 4.

- (a) Find the slope of the tangent, the point B, and the two lengths XB and VB.
- (b) Take dx = 1. Compute dv by the proportion as it is printed, dv : dx = v : VB. Compute it once more with XB in the place of VB. Then let x grow from 4 to 4.01 and see by how much v grows. Which of the two deserves the name difference?
- (c) On the next page he writes: "If dv is infinite in comparison with dx, the tangent is perpendicular to the axis", and "If dv and dx are equal, the tangent makes half a right angle with the axis". Can the printed proportion give either of these?
- (d) Later he compares his dy with the lines of other authors, who use "a line such as DX, or another of this kind, but not the line dy, which is the fourth proportional to DX, XY, dx". The fourth proportional is the number that completes DX : XY = dx : dy. Which line does he use here?
- (e) The line dx is "chosen at will". Choose dx = 10. What is dv, and what does v really do on that stretch? What is infinitely small in this definition?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The derivative of x²/4 is x/2, so the slope at x = 4 is 2. The height is v = 4. The tangent has to come down 4 at the slope 2, so B lies 2 to the left of X, at x = 2, and XB = 2. The tangent itself is the long side of a right triangle:

$$VB = \sqrt{2^2 + 4^2} = \sqrt{20} = 4.472$$

(b) As printed: dv = 4/4.472 = 0.894. With XB: dv = 4/2 = 2.

At x = 4.01 the height is 16.0801/4 = 4.020025. It has grown by 0.020025 while x grew by 0.01, which is 2.0025 for each unit. The number 2 deserves the name. The number 0.894 does not.

(c) No. The line VB is the long side of the triangle with the corners V, X and B, and v is one of its short sides. So v : VB is always less than 1, and dv would always be less than dx. It could never be equal to dx, and never infinite in comparison with it. In the words of [lesson 6.2](/math/trigonometry/right-triangles/), v : VB is the sine of the angle at B, and v : XB is its tangent. At half a right angle the sine is 0.707 and the tangent is 1. His two sentences are true for the second and false for the first.

(d) DX is the shadow on the axis, for the curve YY. So here he uses the subtangent, and here the proportion is right. The definition on the first page has a slip: for VB, WC, YD, ZE read XB, XC, XD, XE. With that repair it says dv : dx = v : XB, which is the slope.

(e) With dx = 10, dv = 20. The curve itself goes from 4 at x = 4 to 49 at x = 14, a change of 45. So dv is not the change of v. It is the change along the tangent. That is the differential of lesson 9.9, dv = f′(x) dx, with dx of any size.

Nothing in this definition is infinitely small. It takes two finite lines and a proportion. The infinitely small comes in when he says what a tangent is, in Part 5, and when he says why the rules are true, in Part 2.

**Check.** For the straight line v = 2x the tangent is the line itself, B is at 0, and XB = x. Then v : XB = 2x : x = 2 at every place, which is the slope. The printed proportion gives $$2x : x\sqrt5 = 0.894$$, for a line that rises 2 for every 1.

**Answer:** (a) Slope 2, B at x = 2, XB = 2, VB = 4.472. (b) 0.894 as printed and 2 with the subtangent. The curve grows by 2.0025 for each unit, so 2 is right. (c) No, a sine stays below 1. (d) The subtangent DX. The first definition has a slip. (e) dv = 20, while the curve grows by 45. Nothing in it is infinitely small.

</details>

The slip stands in both copies. The translation of 1929 in Smith's *Source Book in Mathematics* keeps it as well, without a remark. A reader who only reads never sees it. One easy curve shows it in three lines.

## Part 2: Rules without proofs

Then come the rules, one after another.

> If a is a given constant quantity, da will be equal to 0, and d(ax) will be equal to a dx. [...] Addition and subtraction: if z − y + w + x is equal to v, then d(z − y + w + x), or dv, will be equal to dz − dy + dw + dx. Multiplication: d(xv) is equal to x dv + v dx.

He adds a warning that looks forward to the next stage: "It must also be noted that one cannot always go back from a differential equation, except with a certain caution, of which elsewhere."

There is no proof. Two pages later one sentence takes its place:

> The demonstration of all this will be easy for one who is versed in these matters and who considers this one thing, which has not been weighed enough until now: that dx, dy, dv, dw, dz can be taken as proportional to the differences of x, y, v, w, z, each in its own series, that is, to their momentary increments or decrements.

**2.** Supply the demonstration for the product.

- (a) Let x grow from 5 to 5.1 while v grows from 3 to 3.2. Compute the true change of xv, and compare it with x·(change of v) + v·(change of x). Do it again with steps of a tenth of that size: 5.01 and 3.02. What happens to what is left over?
- (b) Write the change of xv for steps Δx and Δv in letters. Say where the word "momentary" is needed.
- (c) A beginner writes d(xv) = dx · dv. Refute it in two ways. First take v constant. Then use the fact that dx is chosen at will: what happens to all the other d's when you choose dx twice as large?
- (d) Two different curves can have the same dv at every place. Which rule of the list shows it? What is the "certain caution" for going back?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The product goes from 15 to 5.1 · 3.2 = 16.32, a change of 1.32. The rule gives 5 · 0.2 + 3 · 0.1 = 1.3. Left over: 0.02.

With the small steps: 5.01 · 3.02 = 15.1302, a change of 0.1302. The rule gives 5 · 0.02 + 3 · 0.01 = 0.13. Left over: 0.0002. The steps became 10 times smaller, and the leftover became 100 times smaller.

(b) Multiply out:

$$\begin{aligned} (x + \Delta x)(v + \Delta v) - xv &= x\,\Delta v + v\,\Delta x \\ &\quad + \Delta x\,\Delta v \end{aligned}$$

The third piece is the leftover, 0.1 · 0.2 = 0.02 in (a). Divide by Δx:

$$\frac{\Delta(xv)}{\Delta x} = x\,\frac{\Delta v}{\Delta x} + v + \Delta v$$

Now let Δx go to 0. Then Δv goes to 0 as well, and the leftover is gone. For steps of any real size the three changes are not in the proportion of the three d's. They come into that proportion in the limit, and "momentary" is Leibniz's word for it. This is the proof of lesson 9.4.

(c) If v is a constant a, then dv = 0, and the beginner's rule gives d(ax) = 0. But d(ax) = a dx, and a line of slope a is not level.

The second way is quicker and works for any formula. If dx is taken twice as large, every dv, dy and dw becomes twice as large, because each is in a fixed proportion to dx. So both sides of a true rule must become twice as large. The product dx · dv becomes four times as large. A true rule has exactly one d in every member. Leibniz calls this the law of homogeneous quantities, and he uses it in Part 5.

(d) The first rule, da = 0. The curves v = x² and v = x² + 7 have the same dv = 2x dx at every place. Going back from dv = 2x dx you find x² and an unknown constant. The caution is to add it. Stage 10 will do so on every page.

**Check.** The rule for the product must agree with the rule for x²: d(x · x) = x dx + x dx = 2x dx. It does.

**Answer:** (a) 1.32 against 1.3, then 0.1302 against 0.13. The leftover falls with the square of the step. (b) The leftover is Δx · Δv. It disappears only in the limit. (c) A constant v would make the product constant, and the two sides would not double together. (d) da = 0. Going back leaves a constant open.

</details>

The rule for the quotient is printed with a double sign:

$$d\,\frac{v}{y} = \frac{\pm v\,dy \mp y\,dv}{yy}$$

You take the upper signs in both places or the lower signs in both places. Which? He explains it on the second page: if the quotient increases while x increases, the signs have to be read so that the fraction comes out positive, and if the quotient decreases, so that it comes out negative.

**3.** Is the double sign needed?

- (a) Let v = 6 and y = 3, and let both grow at the same rate: dv = 1, dy = 1. Does the quotient rise or fall? Test it with steps of 0.1. Which signs does his instruction choose?
- (b) The same with dv = 1 and dy = 0.2.
- (c) Show that the instruction chooses the same signs every time, whatever v, y, dv and dy are.
- (d) Somebody defends the double sign: Leibniz perhaps means sizes, with no sign of their own. Test that with v = 6 falling by 1 while y = 3 grows by 1.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The quotient starts at 6/3 = 2. With steps of 0.1 it is 6.1/3.1 = 1.9677. It falls. So the fraction has to come out negative. The upper signs give (6 · 1 − 3 · 1)/9 = 0.333. The lower signs give (−6 + 3)/9 = −0.333. The instruction chooses the lower ones. And the size is right: the quotient fell by 0.0323 in a step of 0.1, which is 0.323 for each unit.

(b) 6.1/3.02 = 2.0199. It rises, so the fraction has to be positive. The upper signs give (1.2 − 3)/9 = −0.2, the lower signs (−1.2 + 3)/9 = 0.2. The lower ones again.

(c) Lesson 9.4 derived the quotient rule with one sign, and that is the lower choice:

$$d\,\frac{v}{y} = \frac{y\,dv - v\,dy}{yy}$$

This fraction is positive when the quotient rises and negative when it falls, by itself, because dv and dy carry their own signs. So the lower signs already do what the instruction asks. The upper signs give the opposite of the right number. They are never chosen, except when the quotient stands still and both are 0.

(d) In sizes the changes are 1 and 1, and the two readings are +3/9 and −3/9, as in (a). The true rate is

$$\frac{3 \cdot (-1) - 6 \cdot 1}{9} = -1$$

Neither reading gives it. For sizes one would need a third choice, in which the two pieces are added. So the double sign does not even help there. Either each d has its sign, and then one formula is enough, or it has none, and then two are too few.

**Check.** (c) on the quotient of lesson 9.4 that everybody knows: v = 1, y = x. The lower signs give (x · 0 − 1 · dx)/xx = −dx/x². The upper signs would give a rising 1/x.

**Answer:** (a) It falls, and the lower signs are chosen. (b) It rises, and the lower signs are chosen. (c) The lower signs always, because dv and dy carry their own signs. (d) The true rate is −1, and neither reading gives it.

</details>

A sign for "I do not know yet" costs something. The large example of Part 5 has three double signs in it. That makes eight ways to read one line, and one of them is right.

## Part 3: What the signs tell about the shape

Next he reads the curve from the signs of dv and ddv. When the ordinates increase, dv is positive. When they decrease, it is negative.

> Neither happens in the middle, around M. There the v neither increase nor decrease but stand still, and so dv is equal to 0, where it does not matter whether the quantity is positive or negative, for +0 is equal to −0. And in that place v, namely the ordinate LM, is the greatest (or, if the curve turned its convexity to the axis, the least).

That is lesson 9.11 in one sentence. The next sentence is about the bend. A curve above the axis turns its **convexity** to the axis when it bulges downwards, like a hanging rope. It turns its **concavity** to the axis when it is hollow towards it, like an arch.

> If, while the ordinates v increase, their increments or differences dv increase too (that is, if for positive dv the ddv, the differences of the differences, are positive too, or for negative ones negative), the curve turns its concavity to the axis, otherwise its convexity.

In one of the two copies a reader has underlined these lines by hand and drawn a bracket in the margin.

**4.** Find out why. Take four curves above the axis at the place x = 1, with dx positive: v = x², $$v = \sqrt x$$, v = 10 − x² and v = 1/x.

- (a) Make a table: the sign of dv, the sign of ddv, and whether the curve bulges towards the axis (convex) or is hollow towards it (concave).
- (b) For which of the four is the printed sentence true?
- (c) The translator of 1929 exchanged the two words and wrote in a footnote: "In the original the words concavity and convexity are interchanged". For which of the four is the sentence true after the exchange?
- (d) Write a rule that is true for all four. Then say what is wrong with the thought "the increments grow".
- (e) For the place where the bend changes he needs an exception: concavity and convexity are exchanged where the increments turn from decreasing to increasing, "provided that the ordinates do not at that place turn from increasing to decreasing, or the other way round, for then the concavity or convexity would remain". List v = 10 − x² at x = −2, −1, 0, 1, 2 and the four increments. Which reading of "increments decrease" needs the exception, and which does not?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The second differentials come from the second derivatives 2, $$-\tfrac{1}{4x\sqrt x}$$, −2 and 2/x³.

| Curve | dv | ddv | Towards the axis |
| :--- | :---: | :---: | :--- |
| x² | + | + | convex |
| √x | + | − | concave |
| 10 − x² | − | − | concave |
| 1/x | − | + | convex |

{% include figure.html name="lab9-shapes" caption="The four curves near x = 1, each above its axis. Rising and falling makes two columns, the sign of ddv makes two rows. The upper row bulges towards the axis, the lower row is hollow towards it." %}

(b) "Both positive or both negative" holds for x² and for 10 − x². The print calls those two concave and the others convex. That is wrong for x², right for 10 − x², wrong for √x and right for 1/x. Two of four.

(c) After the exchange the sentence calls x² and 10 − x² convex and the other two concave. Now x² is right and 10 − x² is wrong, √x is right and 1/x is wrong. Two of four again. The exchange repairs the rising curves and spoils the falling ones.

(d) The sign of ddv alone decides. If ddv is positive, the curve bulges towards the axis. If it is negative, the curve is hollow towards it. The sign of dv has no part in it.

"The increments grow" is true for x², where they are 0.21, 0.23 and 0.25 in steps of 0.1. For 10 − x² they are −0.21, −0.23 and −0.25. The sizes are the same three numbers, and they grow too, because the curve falls faster and faster. But the first curve is a rope and the second an arch. A growing size of the increments tells you that the curve gets steeper. It does not tell you to which side it bends.

(e) The heights are 6, 9, 10, 9, 6. The increments are 3, 1, −1, −3.

As sizes they are 3, 1, 1, 3. They decrease and then increase, and by the main clause the bend should change at the top. It does not. So with sizes the exception is needed. With signs the increments go 3, 1, −1, −3, always down by 2, and nothing turns. With signs no exception is needed.

**Check.** The rule in (d) on a curve that is not in the table: $$v = e^{-x}$$ falls, and its second derivative is positive. So it must bulge towards the axis, and it does.

**Answer:** (a) See the table. (b) For 10 − x² and 1/x. (c) For x² and √x. (d) The sign of ddv alone. The size of the increments tells steepness and not the bend. (e) Increments 3, 1, −1, −3. Only the reading as sizes needs the exception.

</details>

So the famous misprint is more than a misprint. No exchange of two words can make the sentence true, because it asks for a comparison of two signs where one sign is enough. The correction of 1929 stopped at the first case that worked. Test a repair as you would test the original, on every kind of case.

> So a point of contrary flexure has its place where neither v nor dv is 0 and yet ddv is 0. Hence, too, the problem of contrary flexure has not two equal roots, as the problem of the greatest value has, but three.

The equal roots are an older language. A line that touches a curve meets it in two points that have become one. In lesson 9.1 and in [lesson 5.9](/math/advanced-algebra/polynomials-in-depth/) that was a double zero of the difference between curve and tangent.

**5.** Test both sentences.

- (a) Find the place where ddv = 0 for v = x³ − 3x² + 5x. Write the tangent there, subtract it from the curve, and find the three equal roots.
- (b) Look at v = x⁴ + x + 1 at x = 0. Are the three conditions met (v not 0, dv not 0, ddv = 0)? Does the bend change?
- (c) Look at v = x³ + 1 at x = 0. Does the bend change? What does his sentence say?
- (d) Write a sentence that is right in all three cases, once with ddv and once with equal roots.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The second derivative is 6x − 6, which is 0 at x = 1. There v = 3 and the slope is 3 − 6 + 5 = 2. The tangent is 3 + 2(x − 1) = 2x + 1. The difference is

$$x^3 - 3x^2 + 3x - 1 = (x - 1)^3$$

One root, 1, three times. The second derivative is negative before 1 and positive after it, so the bend does change. Both sentences hold.

(b) v = 1, the slope is 1, and the second derivative 12x² is 0 at 0. All three conditions are met. But 12x² is positive on both sides, so the curve bulges the same way before and after. There is no contrary flexure. The tangent is x + 1, and the difference is x⁴: four equal roots.

(c) The second derivative 6x changes its sign at 0, so the bend changes. But the slope 3x² is 0 there, and his sentence excludes the place, because it asks for a dv that is not 0. The difference to the tangent v = 1 is x³, with three equal roots.

(d) With ddv: the bend changes where ddv changes its sign. It must be 0 there, or not exist. Being 0 is not enough, and dv does not matter. This is what lesson 9.10 found. With roots: the curve crosses its own tangent at the point, and that happens when the number of equal roots is odd, 3 or 5 or more.

**Check.** An odd number of equal roots means that the difference changes its sign, as (x − 1)³ and x³ do. The curve is then below its tangent on one side and above it on the other, and that is a change of bend. With x⁴ the curve stays above.

**Answer:** (a) At x = 1, with the tangent 2x + 1 and the difference (x − 1)³. (b) All three conditions are met and the bend does not change. (c) The bend changes, and the sentence excludes it. (d) ddv changes its sign. The number of equal roots is odd and at least 3.

</details>

## Part 4: Powers and roots, and a test that sees nothing

The rules for powers and roots fill half a page. In today's writing:

$$\begin{aligned} d(x^a) &= a\,x^{a-1}\,dx \\[4pt] d\,\frac{1}{x^a} &= -\frac{a\,dx}{x^{a+1}} \\[4pt] d\,\sqrt[b]{x^a} &= \frac{a}{b}\,dx\,\sqrt[b]{x^{a-b}} \end{aligned}$$

He tests the third line at once, "for in this case a is 1 and b is 2", and gets $$d\sqrt y = \tfrac{dy}{2\sqrt y}$$. Then comes a fourth line, for one over a root. This is what stands in both copies:

$$d\,\frac{1}{\sqrt[b]{x^a}} = \frac{-b\,dx}{a\,\sqrt[b]{x^{b \cdot a}}}$$

The sign between b and a in the last exponent is a tiny mark, and in neither copy can you tell what it is.

After that he remarks that none of the last three lines was needed:

> The rule for the whole power would have been enough to settle the fractions as well as the roots. For the power becomes a fraction when the exponent is negative, and it turns into a root when the exponent is a fraction. But I preferred to draw these consequences myself rather than to leave them to be drawn by others.

**6.** The fourth line is wrong as it stands.

- (a) Test it with a = b = 1. What must the tiny mark be? Does the line pass?
- (b) Test it with a = 1, b = 2 at the place x = 4. Use a small step with a calculator to decide.
- (c) Derive the right line from the power rule, as he recommends.
- (d) Which pairs of values can never find this slip? His own test in the bracket used a = 1 and b = 2. Why did it not find it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) With a = b = 1 the left side is d(1/x) = −dx/x². The right side is −dx over x to the power "1 mark 1". That has to be x², so the mark is a plus. A minus would give x⁰ = 1. With the plus the line passes the test.

(b) With a = 1 and b = 2 the function is $$\tfrac{1}{\sqrt x}$$. At x = 4 it is 0.5, and at x = 4.01 it is 0.499376. The change is −0.000624 in a step of 0.01, so the rate is −0.0624.

The printed line gives

$$\frac{-2}{1 \cdot \sqrt{4^3}} = -\frac{2}{8} = -0.25$$

That is four times too much. The line is wrong.

(c) One over the b-th root of $$x^a$$ is $$x^{-a/b}$$. The power rule gives

$$-\frac{a}{b}\,x^{-a/b - 1}\,dx = -\frac{a}{b}\,x^{-(a+b)/b}\,dx$$

and that is

$$\frac{-a\,dx}{b\,\sqrt[b]{x^{a+b}}}$$

In the print the letters a and b in front have changed places. With a = 1, b = 2 and x = 4 the right line gives −1/(2 · 8) = −0.0625.

(d) Every pair with a = b. The slip exchanges a and b, and if they are equal nothing has changed. The test in (a) is one of these. His test in the bracket used unequal letters and would have found it. But it stands before the fourth line and was made for the third one.

**Check.** The factor in (b): the printed line has b/a = 2 where a/b = 1/2 belongs, so it is 4 times too large, and 4 · 0.0625 = 0.25.

**Answer:** (a) A plus, and the line passes. (b) −0.25 against the true −0.0625, so it fails. (c) $$-a\,dx$$ over $$b\,\sqrt[b]{x^{a+b}}$$. (d) Every pair with a = b. His own test was made on the line above.

</details>

Two habits come out of this. When you test a formula with numbers, give different letters different values, and avoid 0, 1 and 2, where too many wrong formulas agree with the right one. And after you change a formula, or add a line, test the new one. A test does not reach further than the line on which it was made.

## Part 5: The equation that nobody would multiply out

Now the calculus has its first public test. "Once this Algorithm of this calculus, which I call *differential*, is known", he writes, all tangents and greatest values can be had "without any need to remove fractions, irrationals or other bonds, which nevertheless had to be done by the methods published until now".

He takes an equation between x and y with two fractions, two roots and eight constants:

$$\begin{aligned} \frac{x}{y} &+ \frac{(a + bx)(c - xx)}{(ex + fxx)^2} \\[4pt] &+ ax\sqrt{gg + yy} + \frac{yy}{\sqrt{hh + lx + mxx}} = 0 \end{aligned}$$

"The way is sought to draw, from a given point Y, the line YD that touches the curve." Nobody would want to clear this of its roots and fractions. He does something else. He gives names to the pieces:

$$\begin{aligned} n &= a + bx & p &= c - xx \\ q &= ex + fxx & r &= gg + yy \\ s &= hh + lx + mxx \end{aligned}$$

Then the equation is short:

$$\frac{x}{y} + \frac{np}{qq} + ax\sqrt r + \frac{yy}{\sqrt s} = 0$$

Every piece can be differentiated by one rule. First do it with one of the four members alone.

**7.** The curve $$x\sqrt{9 + yy} = 10$$ passes through the point x = 2, y = 4.

- (a) Put r = 9 + yy. Write dr, then the differential of x√r, set it equal to 0, and find dx : dy at the point.
- (b) Do it once more in the old way: square the equation, so that the root is gone, and differentiate.
- (c) In both copies the differential of this member, with the constant a in front, reads "−ax dr : 2√r + a dx √r". What dx : dy would that give here? Decide with a step along the curve, from y = 4 to y = 4.1.
- (d) The subtangent is DX = y · (dx : dy). How long is it, and on which side of X does D lie?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) dr = 2y dy = 8 dy, and √r = √25 = 5. By the product rule and the rule for the root:

$$\begin{aligned} d(x\sqrt r) &= \sqrt r\,dx + x\,\frac{dr}{2\sqrt r} \\ &= 5\,dx + \frac{2 \cdot 8}{10}\,dy \\ &= 5\,dx + 1.6\,dy \end{aligned}$$

Set to 0: dx = −0.32 dy, so dx : dy = −0.32.

(b) xx(9 + yy) = 100. The differential is

$$2x(9 + yy)\,dx + 2xxy\,dy = 100\,dx + 32\,dy$$

which is 0 for dx : dy = −0.32. The same. For one root the old way is no harder. With four members and two roots each squaring brings new products of roots, and you have to go on.

(c) With the minus the line would be −1.6 dy + 5 dx = 0, so dx : dy = +0.32. That says x grows with y. On the curve, y = 4.1 needs

$$x = \frac{10}{\sqrt{9 + 16.81}} = \frac{10}{5.0804} = 1.9684$$

So x has fallen by 0.0316 while y grew by 0.1. The ratio is −0.316, close to −0.32. The minus is a slip. The product of two factors stays the same only if one falls while the other grows, and that alone settles the sign.

(d) DX = 4 · (−0.32) = −1.28. In Leibniz's drawing a positive subtangent runs from X towards A. This one is negative, so D lies on the other side, at x = 2 + 1.28 = 3.28.

{% include figure.html name="lab9-root" caption="The curve of Problem 7 with the tangent at (2, 4). It meets the axis at D, to the right of X, because the curve falls. The dashed line is what the printed minus sign would give. It crosses the curve." %}

**Check.** The slope is dy : dx = 1/(−0.32) = −3.125. From height 4 at the slope −3.125 the line reaches the axis after 4/3.125 = 1.28.

**Answer:** (a) dr = 8 dy, 5 dx + 1.6 dy = 0, dx : dy = −0.32. (b) The same. (c) +0.32, and the step along the curve gives −0.316, so the printed minus is wrong. (d) 1.28 long, with D at 3.28, on the far side from A.

</details>

Now the whole equation. Choose a = −2, b = 3, c = 8, e = 1, f = 1, g = 3, h = 1, l = 1 and m = 2, and take the point x = 1, y = 4.

**8.** Find the tangent by naming.

- (a) Compute n, p, q, r, s and show that the point lies on the curve.
- (b) Write dn, dp, dq, dr and ds, each as a number times dx or dy.
- (c) Write the differentials of the four members, and add them up.
- (d) Find dx : dy, the slope, and the subtangent DX.
- (e) Leibniz prints the result in letters. In the better one of the two copies, dx is to dy as

$$\pm \frac xy + \frac{axy}{\sqrt r} \;((\pm))\; \frac{2y}{\sqrt s}$$

is to

$$\begin{aligned} \mp\frac1y &\;(\pm)\; \frac{2np\,(e + 2fx)}{q^3} \;(\mp)\; \frac{-2nx + pb}{qq} \\[4pt] &+ a\sqrt r \;((\pm))\; \frac{yy\,(l + 2mx)}{2s\sqrt s} \end{aligned}$$

By Problem 3 the lower signs are the ones to take. Compute both halves with the numbers. One half agrees with (c). The other has three slips. Find them.

- (f) One of the three can be seen without any numbers. Think of x and y as lengths.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) n = −2 + 3 = 1, p = 8 − 1 = 7, q = 1 + 1 = 2, r = 9 + 16 = 25, s = 1 + 1 + 2 = 4. The members are

$$\begin{aligned} &\frac14 + \frac{1 \cdot 7}{4} - 2 \cdot 5 + \frac{16}{2} \\[4pt] &= 0.25 + 1.75 - 10 + 8 \end{aligned}$$

and that is 0.

(b) At x = 1 and y = 4:

$$\begin{aligned} dn &= b\,dx = 3\,dx \\ dp &= -2x\,dx = -2\,dx \\ dq &= (e + 2fx)\,dx = 3\,dx \\ dr &= 2y\,dy = 8\,dy \\ ds &= (l + 2mx)\,dx = 5\,dx \end{aligned}$$

(c) The first member is a quotient:

$$\begin{aligned} \frac{y\,dx - x\,dy}{yy} &= \frac{4\,dx - dy}{16} \\[4pt] &= 0.25\,dx - 0.0625\,dy \end{aligned}$$

The second is a quotient with a product on top. The rule gives

$$\begin{aligned} &\frac{q\,(n\,dp + p\,dn) - 2np\,dq}{q^3} \\ &= \frac{2(-2 + 21) - 14 \cdot 3}{8}\,dx = -0.5\,dx \end{aligned}$$

The third, as in Problem 7:

$$a\sqrt r\,dx + \frac{ax\,dr}{2\sqrt r} = -10\,dx - 1.6\,dy$$

The fourth:

$$\begin{aligned} \frac{4ys\,dy - yy\,ds}{2s\sqrt s} &= \frac{64\,dy - 80\,dx}{16} \\[4pt] &= 4\,dy - 5\,dx \end{aligned}$$

The sum has to be 0:

$$-15.25\,dx + 2.3375\,dy = 0$$

(d) dx : dy = 2.3375/15.25 = 0.1533. The slope is 15.25/2.3375 = 6.524. The subtangent is DX = 4 · 0.1533 = 0.613, on the side of A.

(e) Take − for ±, + for ∓, and the same with one and with two brackets around them. The second half is

$$0.25 - \frac{42}{8} + \frac{19}{4} - 10 - \frac{80}{16} = -15.25$$

That is the number in front of dx in (c). The second half is right.

The first half is

$$-0.25 - 1.6 - 4 = -5.85$$

To agree with (c) it should be the number in front of dy with its sign turned over, because that term goes to the other side of the equation: −2.3375 = 0.0625 + 1.6 − 4. Compare piece by piece.

- The last piece, −4, is right.
- The middle piece should be +1.6 and is −1.6. This is the minus of Problem 7. It has travelled from the differential into the result.
- The first piece should be +0.0625 and is −0.25. It has the wrong one of the two double signs, and it has x : y where x : yy belongs.

Three slips: ∓ for ±, yy for y, and a minus in front of axy : √r. With them the ratio would be −5.85 to −15.25, which is 0.384 and not 0.153.

(f) The number in front of dy is always a member divided by a length, for dy is a length and the product must be of the same kind as the member. From yy : √s comes 2y : √s, with one length less. From ax√r comes axy : √r, one less as well. So from x : y must come something with one length less than x : y, and that is x : yy. The printed x : y fails.

**Check.** At x = 1.001 the tangent predicts y = 4 + 0.001 · 6.524 = 4.0065. The four members there are 0.2498, 1.7495, −10.0204 and 8.0210. They add up to −0.0001. If you change x and leave y at 4, the sum is −0.0153, which is −15.25 · 0.001. So the step in y made up for the step in x.

**Answer:** (a) n = 1, p = 7, q = 2, r = 25, s = 4, sum 0. (b) 3 dx, −2 dx, 3 dx, 8 dy, 5 dx. (c) −15.25 dx + 2.3375 dy = 0. (d) dx : dy = 0.1533, slope 6.524, DX = 0.613. (e) The second half gives −15.25 and is right. In the first half the double sign of the first piece, its yy, and the sign of the second piece are wrong. (f) The piece x : y has one length too many.

</details>

The other printing has two more slips in the same formula: q where q³ belongs, and the same double sign at all six places. Between one printing and the next somebody repaired those, and left the three that you found.

The method stands above its misprints. Look at the order of the work in Problem 8. First all the values, from x and y up to the four members. Then all the d's, in the same order, each from the ones before it. No step was harder than a line of Part 2. However long an equation is, it is made of such steps. "However complicated the calculation is", he says, dx and dy are always found outside the roots and the denominators, and so their ratio can always be had.

One more sentence of this part belongs to the second paper. He wants to show that y need not even be given by a formula:

> In particular, if y were a transcendental quantity, for example the ordinate of a cycloid, and it entered into a calculation by means of which z, the ordinate of another curve, was determined, and dz was sought, [...] then dz would have to be determined through dy, and dy would be known, because the tangent of the cycloid is known.

Determine dz through dy, and take dy from wherever it is known. That is the chain rule. Leibniz does not list it among his rules. In his notation it is not a rule. It is what you do.

## Part 6: What it can do

"Now it is better to show the use in examples that are easier to grasp." He gives three.

The first is about light. Two points C and E lie on different sides of a line SS, which separates two media. The number h stands for "the density of the medium, as of water, on the side of C", and r for "the density of the medium, as of air, on the side of E". He looks for the point F on the line for which h · CF + r · FE is as small as possible, so that "the way from C to E through F is the easiest of all possible ones". And he adds that density is meant "with respect to the resistance which they make to the rays of light".

{% include figure.html name="lab9-light" caption="Leibniz's letters. C and E are given. P and Q are the feet of the perpendiculars from C and E on the line SS. F is sought between them. CP = c, EQ = e, PQ = p, QF = x, CF = f and EF = g." %}

With F at the distance x from Q he has $$f = \sqrt{cc + pp - 2px + xx} = \sqrt l$$ and $$g = \sqrt{ee + xx} = \sqrt m$$. The effort is ω = h√l + r√m, and "in the case of the least" dω is 0.

**9.** Follow him.

- (a) Write dω from ω = h√l + r√m, then dl and dm in terms of dx, and derive his result, h(p − x) : f = rx : g.
- (b) In print, the line reads: 0 is equal to −h dl : 2√l − r dm : 2√m, and dl is −2dx times (−p + x). Put them together. What would follow for x between 0 and p? Where is the slip?
- (c) To reach the law of refraction he then sets f and g equal, "because the same refraction remains in the point F, however long the line CF is taken". Explain why this is allowed, and what QF and FP then are. Which law comes out?
- (d) Take c = 4, e = 3, p = 7, h = 4 and r = 3. Show that x = 4 satisfies the condition, and compare ω at x = 3.9, 4 and 4.1.
- (e) He only asks for dω = 0. What else has to be said before "the least" is proved?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$d\omega = \tfrac{h\,dl}{2\sqrt l} + \tfrac{r\,dm}{2\sqrt m}$$. From l = cc + pp − 2px + xx follows dl = (−2p + 2x) dx = −2(p − x) dx, and dm = 2x dx. So dω = 0 says

$$-\frac{h(p - x)}{f} + \frac{rx}{g} = 0$$

which is his result.

(b) −2dx · (−p + x) is +2(p − x) dx. Then the line would say

$$0 = -\frac{h(p - x)}{f} - \frac{rx}{g}$$

For x between 0 and p both pieces on the right are negative, and their sum cannot be 0. There would be no best place at all. The slip is in dl: it is +2dx(−p + x), or −2dx(p − x), and the print has mixed the two forms. The minus signs in front of both terms of the first line do no harm, because a sum is 0 exactly when its negative is.

His result in (a) is right all the same. It does not follow from the line above it as printed. So the slip was made in the writing down and not in the thinking.

(c) The bend at F depends on the direction from which the light comes and not on how far away C is. So C may be moved along the line FC, and E along FE, until CF and EF have the same length. Then f and g cancel, and h(p − x) = rx. With equal long sides, FP and QF are the sines of the angles that the two rays make with the perpendicular at F, times that common length. So

$$h : r = x : (p - x) = QF : FP$$

"The sines of the angles of incidence and of refraction [...] will be inversely as r and h, the densities of the media". Read this with the formula beside it: FP : QF is r : h. The side of C has the density h, and its sine goes with the r of the other side. That is what "inversely" means here. It is the law of refraction of lesson 6.6. In the denser medium the sine is smaller, and the ray is closer to the perpendicular.

(d) At x = 4: $$f = \sqrt{16 + 9} = 5$$ and $$g = \sqrt{9 + 16} = 5$$. The condition reads 4 · 3/5 = 3 · 4/5. It holds, with 2.4 on both sides.

| x | f | g | ω = 4f + 3g |
| ---: | ---: | ---: | ---: |
| 3.9 | 5.0606 | 4.9204 | 35.004 |
| 4 | 5 | 5 | 35 |
| 4.1 | 4.9406 | 5.0804 | 35.004 |

(e) That the level place is a least one and not a greatest, and that it is the only one. Both follow from the second derivative. Each root, taken by itself, bulges downwards everywhere: the second derivative of $$\sqrt{ee + xx}$$ is $$\tfrac{ee}{g^3}$$, which is positive. So dω grows all the way and is 0 only once, and there ω is least. Lesson 9.12 used the same argument for the hiker at the edge of the wood.

**Check.** With h = r the condition is (p − x) : f = x : g. The two sines are equal, and the way is straight.

**Answer:** (a) −h(p − x)/f + rx/g = 0. (b) Two negative pieces would have to add up to 0. The sign of dl is the slip. (c) The angles do not depend on the lengths. QF and FP are then the sines, and h : r = QF : FP. (d) 2.4 on both sides, and ω = 35 against 35.004 on either side. (e) ω bulges downwards everywhere, so the level place is the only one and a least one.

</details>

He is proud of this. "While other very learned men have hunted by many detours", he writes, "one who is skilled in this calculus will from now on do it in three lines".

The second example is meant to be hopeless for the old methods:

> Let the curve 133 be of such a nature that the six straight lines 34, 35, 36, 37, 38, 39, drawn from any point of it, such as 3, to six fixed points placed on the axis, 4, 5, 6, 7, 8, 9, are together equal to a given line g.

His points have numbers for names, so 34 is the distance from the point 3 to the point 4. The foot of 3 on the axis is called 2, and T is the place where the tangent at 3 meets the axis. He gives the answer without a derivation. T2 is to 23 as

$$\frac{23}{34} + \frac{23}{35} + \frac{23}{36} + \frac{23}{37} + \frac{23}{38} + \frac{23}{39}$$

is to

$$-\frac{24}{34} - \frac{25}{35} + \frac{26}{36} + \frac{27}{37} + \frac{28}{38} + \frac{29}{39}$$

**10.** Two points give the gardener's ellipse of [lesson 5.12](/math/advanced-algebra/conic-sections/). Six give a curve with no name.

- (a) Derive the answer. Let the foot 2 be at x, the height 23 be y, and the point 4 be at the place $$x_4$$ on the axis, and so on. Why do two of the terms carry a minus?
- (b) Let the height be 12. The points 4 and 5 lie 16 and 5 to the left of the foot, and the points 6, 7, 8 and 9 lie 3.5, 9, 16 and 35 to the right of it. Compute the six distances, g, the slope of the curve and T2.
- (c) Check with a step: at 0.1 to the right of the foot the height 12.034 should give the same sum.
- (d) Try to imagine the old way for this curve. A single root goes away with one squaring. A sum of roots can be cleared by multiplying it with every version of itself in which some of the signs are turned over. How many versions are there for two roots? For six?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The distance from the point 3 to the point 4 is $$\sqrt{(x - x_4)^2 + y^2}$$, and by the rules of Parts 2 and 4 its differential is

$$\frac{(x - x_4)\,dx + y\,dy}{34}$$

The sum of the six is constant, so the six differentials add up to 0. Collect the terms with dy and the terms with dx. In each term with dy stands y = 23, over the distance. In each term with dx stands x − x₄ and so on, which is the length 24, but with a sign: positive if the fixed point lies to the left of the foot, negative if it lies to the right. So

$$\begin{aligned} &\left(\frac{23}{34} + \dots\right) dy \\[4pt] &= -\left(\frac{24}{34} + \frac{25}{35} - \frac{26}{36} - \dots\right) dx \end{aligned}$$

Turn the minus into the bracket and read off dx : dy, which is T2 : 23. The points 4 and 5 are the two on the left, and that is why they carry the minus.

(b) The distances are the long sides of right triangles with the height 12: 20, 13, 12.5, 15, 20 and 37. So g = 117.5.

| Point | distance | dy | dx |
| ---: | ---: | ---: | ---: |
| 4 | 20 | 0.6 | −0.8 |
| 5 | 13 | 0.923 | −0.385 |
| 6 | 12.5 | 0.96 | 0.28 |
| 7 | 15 | 0.8 | 0.6 |
| 8 | 20 | 0.6 | 0.8 |
| 9 | 37 | 0.324 | 0.946 |

(The signs in the last column are those of Leibniz's second row. The minus of (a) is already in them.) The column for dy adds up to 4.207 and the one for dx to 1.441. The slope is dy : dx = 1.441/4.207 = 0.343, and T2 = 12 · 4.207/1.441 = 35.0. The slope is positive, so T lies 35.0 to the left of the foot.

{% include figure.html name="lab9-six" caption="The six fixed points on the axis and the curve on which the six distances add up to 117.5. The tangent at the point 3 comes from two sums of six fractions." %}

(c) From (0.1, 12.034) the six distances are 20.100, 13.070, 12.505, 14.968, 19.941 and 36.916. They add up to 117.500.

(d) Two roots have 2 · 2 = 4 versions, six roots have 2⁶ = 64. So the old way multiplies 64 sums of seven terms with each other before the first tangent is drawn. Leibniz says of it that it "would be a most tedious and sometimes insurmountable work". The new way has two sums of six fractions, and with ten points it has two sums of ten.

**Check.** For a point in the middle of a symmetric set the second sum is 0 and the tangent is level. The points of (b) without 6 and 9 and with 5 moved to −9 would be such a set, and the terms −0.8, −0.6, 0.6, 0.8 do add up to 0.

**Answer:** (a) The six differentials add up to 0. The points 4 and 5 lie to the left of the foot. (b) 20, 13, 12.5, 15, 20, 37, g = 117.5, slope 0.343, T2 = 35.0. (c) The sum is 117.500. (d) 4 and 64.

</details>

The last example is an appendix of a few lines. Florimond de Beaune had asked Descartes for a curve whose subtangent has the same length everywhere. Descartes, says Leibniz, "tried it but did not solve it".

> Now XW or w is to XC or a as dw to dx. So if dx (which can be taken at will) is taken constant or always the same, namely b, that is, if the x or AX grow uniformly, then w will be equal to $$\tfrac ab\,dw$$. So the ordinates w will be proportional to the dw, their increments or differences. That is, if the x are in arithmetic progression, the w will be in geometric progression, or if the w are numbers, the x will be the logarithms. The line WW is therefore logarithmic.

**11.** This is the first differential equation that was solved in print with these signs.

- (a) Write the condition as an equation for the derivative of w, and name the functions that satisfy it. Where did lesson 9.6 have the same picture?
- (b) Follow him with numbers: a = 10, and w = 100 at the start. Take dx = b = 1, so that every step adds dw = (b/a)w. What is w after 1, 2, 3 and 10 steps? What is it at the same place if b = 0.1? What does the true curve give?
- (c) "Arithmetic progression of x, geometric progression of w": for which of the three results in (b) is this exactly true?
- (d) Change the problem. Find the curves whose subtangent is always twice the abscissa, XC = 2x, for positive x. Divide the condition by w and think of logarithms.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) w : a = dw : dx says that the derivative of w is w/a. By [lesson 9.6](/math/differential-calculus/exponentials-and-logarithms/) that is

$$w = w_0\,e^{x/a}$$

There every tangent of $$e^x$$ met the axis one unit to the left of its point, and every tangent of a decay reached 0 one time constant later. The subtangent is the time constant.

(b) Each step multiplies w by 1 + b/a.

| Steps of 1 | w |
| ---: | ---: |
| 0 | 100 |
| 1 | 110 |
| 2 | 121 |
| 3 | 133.1 |
| 10 | 259.4 |

With b = 0.1 there are 100 steps up to x = 10, each a factor of 1.01, and w = 100 · 1.01¹⁰⁰ = 270.5. The true curve gives 100e = 271.8. The smaller the step, the closer it comes. This is the sum that settles from [lesson 8.5](/math/limits-and-continuity/limits-of-sequences/) once more.

(c) For all three. Equal steps in x multiply w by 1.1 in the first case, by 1.01 in the second, and on the true curve by $$e^{b/a}$$ for a step of any length b. So his argument picks the right family of curves even with coarse steps. What the size of the step decides is which member of the family it is.

(d) w : 2x = dw : dx, so

$$\frac{dw}{w} = \frac12 \cdot \frac{dx}{x}$$

The left side is d(ln w), the right side is half of d(ln x). So ln w is half of ln x plus a constant, and $$w = C\sqrt x$$. These are the parabolas that lie on their side.

**Check.** For $$w = C\sqrt x$$ the derivative is $$\tfrac{C}{2\sqrt x}$$, and w divided by it is $$C\sqrt x \cdot \tfrac{2\sqrt x}{C} = 2x$$. In (a), w divided by w/a is a.

**Answer:** (a) The derivative of w is w/a, and $$w = w_0\,e^{x/a}$$. (b) 110, 121, 133.1 and 259.4, then 270.5, and the true curve 271.8. (c) For all three, each with its own ratio. (d) $$w = C\sqrt x$$.

</details>

He ends with a promise. These are "only the beginnings of a much more sublime geometry", which reaches the most difficult and most beautiful problems, "which without our differential calculus, or one like it, nobody will handle with equal ease".

This is a good place to put the first paper away. Take one thing with you into the second: the order of the work in Problem 8. Values first, piece by piece. Then the rates, piece by piece.

## Part 7: A network is a long calculation

The second paper opens with its result:

> We describe a new learning procedure, back-propagation, for networks of neurone-like units. The procedure repeatedly adjusts the weights of the connections in the network so as to minimize a measure of the difference between the actual output vector of the net and the desired output vector.

A network here is a list of formulas and nothing else. At the bottom are the input units, whose states are given. Above them come layers of further units, and at the top the output units. A unit j does two things. It adds up what it receives:

$$x_j = \sum_i y_i\,w_{ji} \qquad (1)$$

Here $$y_i$$ is the state of a unit below, and $$w_{ji}$$ is the weight on the connection from i to j. Then it bends the total into its own state:

$$y_j = \frac{1}{1 + e^{-x_j}} \qquad (2)$$

That is the logistic function of lesson 9.6. A large positive total gives a state near 1, a large negative one a state near 0, and the total 0 gives ½. A unit with a state near 1 is called **on**, and near 0 **off**.

There can be a constant as well: "Units can be given biases by introducing an extra input to each unit which always has a value of 1. The weight on this extra input is called the bias and is equivalent to a threshold of the opposite sign."

How well the network does is one number, the error

$$E = \frac12 \sum_c \sum_j (y_{j,c} - d_{j,c})^2 \qquad (3)$$

where c runs over the examples, j over the output units, and d is the state that was wanted.

Compare this with Part 5. The weights play the part of Leibniz's x and y, because they are what may be changed. The totals and states are his n, p, q, r and s. And E is the left side of his equation.

{% include figure.html name="lab9-net" caption="A network with one input unit, two hidden units and two output units. The numbers on the connections are weights. There are no biases. The states above the units at the top are the ones that are wanted." %}

**12.** Run this network forwards. The input unit has the state 1.

- (a) Compute the totals and the states of the two hidden units, then those of the two output units. Keep five decimals on the way.
- (b) The wanted states are 1 for the first output unit and 0 for the second. Compute E.
- (c) A unit has the weights 2 and −3 and the bias −1. For which inputs is its state above ½? Why do they call the bias a threshold of the opposite sign?
- (d) Change the six weights by a little. Does E then change by a little, without a jump, and has it a derivative with respect to each weight? What would be different with a unit that is either 0 or 1 and nothing between?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The hidden totals are 1 · 1 = 1 and 1 · (−1) = −1. The states are $$\tfrac{1}{1 + e^{-1}} = 0.73106$$ and $$\tfrac{1}{1 + e} = 0.26894$$.

The first output unit receives 2 · 0.73106 − 1 · 0.26894 = 1.1932, and its state is 0.7673. The second receives −1 · 0.73106 + 3 · 0.26894 = 0.0758, and its state is 0.5189.

(b) The errors are 0.7673 − 1 = −0.2327 and 0.5189 − 0 = 0.5189.

$$E = \tfrac12\left(0.05415 + 0.26926\right) = 0.1617$$

(c) The state is above ½ exactly when the total is above 0: 2y₁ − 3y₂ − 1 > 0, or 2y₁ − 3y₂ > 1. The weighted sum has to pass the threshold 1, and the bias is −1.

(d) Every step is a sum, a product or the logistic function, and all of these are smooth. So is a chain of them. A small change of a weight makes a small change of E, and E has a derivative with respect to every weight. A unit that jumped from 0 to 1 at its threshold would spoil that. This is why the paper bends where older networks jumped.

**Check.** The two hidden states add up to 1, as they must: the logistic function has the property that its values at x and −x add up to 1.

**Answer:** (a) Hidden 0.7311 and 0.2689, outputs 0.7673 and 0.5189. (b) E = 0.1617. (c) For 2y₁ − 3y₂ > 1. The bias −1 is the threshold 1 moved to the other side. (d) Yes, E changes smoothly.

</details>

Why hidden units at all? The authors give a small task that needs them. The input is a row of six units, each 0 or 1. The network has to say whether the row reads the same from both ends.

> One simple task that cannot be done by just connecting the input units to the output units is the detection of symmetry. [...] it is essential to use an intermediate layer because the activity in an individual input unit, considered alone, provides no evidence about the symmetry or non-symmetry of the whole input vector, so simply adding up the evidence from the individual input units is insufficient. (A more formal proof that intermediate units are required is given in ref. 2.)

**13.** Give the formal proof yourself.

- (a) First check their argument. Of the 64 rows, how many are symmetric? Of the rows with the first unit on, what share is symmetric? With the first unit off?
- (b) Take only two input units, connected directly to one output unit with a bias. The rows 00 and 11 are symmetric, 01 and 10 are not. Write the four conditions on $$w_1$$, $$w_2$$ and the bias b for the output unit to be on exactly for the symmetric rows. Show that they contradict each other.
- (c) Do it for six units.
- (d) Further on they write: "It is not necessary to use exactly the functions given in equations (1) and (2). Any input-output function which has a bounded derivative will do." Take the simplest function with a bounded derivative, y = x, in all units, with a hidden layer. Can that network detect symmetry? So what does "will do" mean?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A symmetric row is fixed by its first three units, so there are 2³ = 8 of them, and 8/64 is one in eight. With the first unit on, 32 rows are left, and 4 of them are symmetric: one in eight. With the first unit off, 4 of 32: one in eight. A single unit really tells you nothing.

That is a good reason to expect trouble, but it is not yet a proof. The authors do not claim that it is.

(b) On means that the total is above 0.

$$\begin{aligned} b &> 0 & &(00) \\ w_1 + w_2 + b &> 0 & &(11) \\ w_1 + b &< 0 & &(10) \\ w_2 + b &< 0 & &(01) \end{aligned}$$

Add the first two: $$w_1 + w_2 + 2b > 0$$. Add the last two: $$w_1 + w_2 + 2b < 0$$. The same number cannot be both.

(c) Take the rows 000000, 100001, 100000 and 000001. The first two are symmetric, the last two are not. In all four the units 2 to 5 are off, so their weights do not matter. What is left are the four conditions of (b) with $$w_1$$ and $$w_6$$, and the same contradiction.

(d) Every hidden unit then has the state $$y_1w_{h1} + y_2w_{h2} + \dots$$, and the output unit adds up multiples of these. The result is again a number times $$y_1$$ plus a number times $$y_2$$ and so on, plus a constant. That is a network without a hidden layer, and by (c) it cannot do the task. The hidden layer has collapsed.

So "will do" is about the procedure. The derivatives of Part 8 can be computed for any such function, and the weights can be moved. It does not promise that the network can represent the answer. For that the function must not be a straight line.

**Check.** For (b), try to be clever: b = 1, w₁ = w₂ = −1.5 gives 1 for 00, −0.5 for 10 and 01, and −2 for 11. Three of four are right, and the fourth cannot be.

**Answer:** (a) 8 of 64, 4 of 32, 4 of 32, one in eight each time. (b) The sums of the pairs contradict each other. (c) The rows 000000, 100001, 100000, 000001 give the same four conditions. (d) No. The derivatives exist, but straight functions make the hidden layer useless.

</details>

## Part 8: The backward pass

The error E depends on every weight. The aim is the derivative of E with respect to each of them, with all others held fixed: $$\tfrac{\partial E}{\partial w}$$, with the round ∂ of [lesson 9.4](/math/differential-calculus/products-and-quotients/). The forward pass was "described" already, they say, and "the backward pass which propagates derivatives from the top layer back to the bottom one is more complicated". It takes four formulas, and together they are **back-propagation**. For one example c, and with the letter c left out:

$$\frac{\partial E}{\partial y_j} = y_j - d_j \qquad (4)$$

$$\frac{\partial E}{\partial x_j} = \frac{\partial E}{\partial y_j} \cdot y_j(1 - y_j) \qquad (5)$$

$$\frac{\partial E}{\partial w_{ji}} = \frac{\partial E}{\partial x_j} \cdot y_i \qquad (6)$$

$$\frac{\partial E}{\partial y_i} = \sum_j \frac{\partial E}{\partial x_j} \cdot w_{ji} \qquad (7)$$

**14.** Derive the four from (1), (2) and (3).

- (a) (4) and (5). Which formula of lesson 9.6 is used in (5)?
- (b) (6). What does it become for a bias?
- (c) (7) has a sum in it. Why? Start from the differential in several letters of lesson 9.9.
- (d) (4) holds only for output units. What takes its place for a hidden unit, and what stays the same? In which order do you have to work?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) In (3), for one example, only one term contains $$y_j$$: $$\tfrac12(y_j - d_j)^2$$. Its derivative is $$y_j - d_j$$, and the factor ½ was put there to make it so.

For (5), $$x_j$$ moves $$y_j$$, and $$y_j$$ moves E. By the chain rule the two rates multiply. The rate of the logistic function is y(1 − y), from lesson 9.6.

(b) The weight $$w_{ji}$$ occurs in $$x_j$$ only, and there it is multiplied by $$y_i$$. So $$x_j$$ changes by $$y_i$$ for each unit of the weight. For a bias the state on the other side is 1, so its derivative is $$\tfrac{\partial E}{\partial x_j}$$ itself.

(c) The state $$y_i$$ goes into every unit j above it to which it is connected. If $$y_i$$ changes by $$dy_i$$, each of these totals changes, by $$w_{ji}\,dy_i$$. By lesson 9.9 the changes of E that come from several letters add up:

$$dE = \sum_j \frac{\partial E}{\partial x_j}\,dx_j = \sum_j \frac{\partial E}{\partial x_j}\,w_{ji}\,dy_i$$

Divide by $$dy_i$$. The sum is there because there are several ways from $$y_i$$ to E, and every way counts.

(d) For a hidden unit there is no wanted state d. In the place of (4) comes (7), which gives $$\tfrac{\partial E}{\partial y}$$ from the totals of the layer above. (5) and (6) stay as they are. So you begin at the top with (4) and (5), get the weights of the top layer from (6), step down with (7), and use (5) and (6) again. A layer can be done only when the layer above it is done.

**Check.** The units of measurement, as in Problem 8 (f). In (6), E per total times total per weight gives E per weight. In (7), E per total times total per state gives E per state.

**Answer:** (a) The derivative of the square, then the chain rule with y(1 − y). (b) The weight enters $$x_j$$ multiplied by $$y_i$$. For a bias that factor is 1. (c) Every way from $$y_i$$ to E adds its part. (d) (7) replaces (4), and the work goes from the top down.

</details>

**15.** Run the network of Problem 12 backwards.

- (a) Compute $$\tfrac{\partial E}{\partial x}$$ for the two output units, then $$\tfrac{\partial E}{\partial y}$$ and $$\tfrac{\partial E}{\partial x}$$ for the two hidden ones.
- (b) Compute the six derivatives with respect to the weights. Which weight matters most at the moment?
- (c) Check that one with a nudge: change the weight by 0.01, run forwards, and compare.
- (d) Change every weight by −1 times its derivative. By how much should E fall, to first order? It really goes from 0.1617 to 0.1424.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The output units, with (4) and (5):

$$\begin{aligned} &(-0.2327) \cdot 0.7673 \cdot 0.2327 = -0.0415 \\ &0.5189 \cdot 0.5189 \cdot 0.4811 = 0.1295 \end{aligned}$$

The hidden units, with (7), and with one more decimal kept. The first is connected to the outputs by 2 and −1, the second by −1 and 3:

$$\begin{aligned} -0.04155 \cdot 2 + 0.12955 \cdot (-1) &= -0.2126 \\ -0.04155 \cdot (-1) + 0.12955 \cdot 3 &= 0.4302 \end{aligned}$$

Both hidden units have y(1 − y) = 0.7311 · 0.2689 = 0.1966, so with (5) they get −0.0418 and 0.0846.

(b) With (6) each is multiplied by the state at the lower end of its connection.

| Weight | from | to | derivative |
| ---: | :--- | :--- | ---: |
| 1 | input | hidden 1 | −0.0418 |
| −1 | input | hidden 2 | 0.0846 |
| 2 | hidden 1 | output 1 | −0.0304 |
| −1 | hidden 2 | output 1 | −0.0112 |
| −1 | hidden 1 | output 2 | 0.0947 |
| 3 | hidden 2 | output 2 | 0.0348 |

The weight from the first hidden unit to the second output unit matters most: 0.0947.

{% include figure.html name="lab9-back" caption="The same network on the way back. The number at each unit is the derivative of E with respect to its total. The number on each connection is the derivative with respect to its weight: the number at the upper end times the state at the lower end." %}

(c) With −0.99 in the place of −1 the second output total is −0.99 · 0.73106 + 3 · 0.26894 = 0.08307, its state is 0.520756, and

$$E = \tfrac12(0.054145 + 0.271188) = 0.162667$$

Before, with the same number of decimals, it was 0.161718. The difference is 0.00095 for 0.01, or 0.095 for each unit of the weight. The derivative said 0.0947.

(d) A change of −g in a weight with the derivative g changes E by −g², to first order. The six squares are 0.0017, 0.0072, 0.0009, 0.0001, 0.0090 and 0.0012, together 0.0201. So E should fall to 0.1416. It falls to 0.1424, a little less, because the derivatives change along the way.

**Check.** The two derivatives of the weights that end at the same output unit are in the ratio of the states below, 0.7311 to 0.2689: 0.0947/0.0348 = 2.72, and 0.7311/0.2689 = 2.72. It is e, because the totals of the hidden units are 1 and −1.

**Answer:** (a) Outputs −0.0415 and 0.1295, hidden −0.2126 and 0.4302 for the states, −0.0418 and 0.0846 for the totals. (b) See the table. The weight from hidden 1 to output 2, with 0.0947. (c) 0.095. (d) By 0.0201. In truth it falls by about 0.019.

</details>

Now the two papers meet. Problem 8 worked on an equation from 1684, and it carried two columns, one for dx and one for dy, from the bottom to the top. Nothing stops you from doing it the other way.

**16.** Call the left side of Leibniz's equation E, with the numbers of Problem 8: x = 1, y = 4, n = 1, p = 7, q = 2, r = 25, s = 4.

$$E = \frac xy + \frac{np}{qq} + ax\sqrt r + \frac{yy}{\sqrt s}$$

- (a) Treat n, p, q, r and s as hidden units. Compute $$\tfrac{\partial E}{\partial n}$$, $$\tfrac{\partial E}{\partial p}$$, $$\tfrac{\partial E}{\partial q}$$, $$\tfrac{\partial E}{\partial r}$$ and $$\tfrac{\partial E}{\partial s}$$ at the point.
- (b) The letter x reaches E on several ways: directly, and through n, p, q and s. Use (7) with the rates of Problem 8 (b) and add them up. Do the same for y.
- (c) Compare with −15.25 dx + 2.3375 dy.
- (d) How often did you go through the calculation in Problem 8, and how often here? What would change with 600 letters in the place of x and y?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Each letter stands in one member only.

$$\begin{aligned} \frac{\partial E}{\partial n} &= \frac{p}{qq} = 1.75 \\[4pt] \frac{\partial E}{\partial p} &= \frac{n}{qq} = 0.25 \\[4pt] \frac{\partial E}{\partial q} &= -\frac{2np}{q^3} = -1.75 \\[4pt] \frac{\partial E}{\partial r} &= \frac{ax}{2\sqrt r} = -0.2 \\[4pt] \frac{\partial E}{\partial s} &= -\frac{yy}{2s\sqrt s} = -1 \end{aligned}$$

(b) Directly, x stands in the first and in the third member: $$\tfrac1y + a\sqrt r = 0.25 - 10 = -9.75$$. The rates of n, p, q and s with respect to x were 3, −2, 3 and 5. So

$$\begin{aligned} \frac{\partial E}{\partial x} &= -9.75 + 1.75 \cdot 3 + 0.25 \cdot (-2) \\ &\quad - 1.75 \cdot 3 - 1 \cdot 5 = -15.25 \end{aligned}$$

Directly, y stands in the first and in the fourth member: $$-\tfrac{x}{yy} + \tfrac{2y}{\sqrt s} = -0.0625 + 4 = 3.9375$$. It also moves r, at the rate 8:

$$\frac{\partial E}{\partial y} = 3.9375 - 0.2 \cdot 8 = 2.3375$$

(c) They are the same two numbers.

(d) In Problem 8 every line had to be done for dx and for dy. Some of the entries were 0, but in general it is one run through the whole calculation for each letter. Here there was one run for all letters together. The derivatives of (a) were computed once and then used for x and for y.

With 600 letters the way of Problem 8 needs 600 runs, and the way back needs one.

**Check.** The sum of the ways of x that go through the second member is 1.75 · 3 − 0.25 · 2 − 1.75 · 3 = −0.5, and Problem 8 (c) had −0.5 dx for that member.

**Answer:** (a) 1.75, 0.25, −1.75, −0.2 and −1. (b) −15.25 and 2.3375. (c) The same. (d) One run for each letter there, one run for all letters here.

</details>

{% include figure.html name="lab9-ways" caption="One calculation with two letters at the bottom and one result at the top. On the left the rates are carried upwards, once for each letter. On the right they are carried downwards from the result, once for all letters." %}

Both ways use the same small rates, and both add over the same routes. They differ in where the sums are begun. Carry the rates upwards when there are few letters at the bottom and many results at the top. Carry them downwards when there are many letters and one result. A network with an error is the second case in its purest form.

**17.** Count what the turn is worth. Call one run through all connections a pass, forwards or backwards.

- (a) The network that learned symmetry has six input units, two hidden units and one output unit, and each hidden unit and the output unit has a bias. How many weights and biases does it have?
- (b) Their second network learned two family trees. It has 24 input units for a person and 12 for a relationship such as *has aunt*. The 24 are connected to a group of 6, the 12 to another group of 6. These 12 units together are connected to a layer of 12, that one to a layer of 6, and that one to 24 output units. Each layer is fully connected to the next, and every unit above the input has a bias. How many weights and biases?
- (c) One could find the derivatives by nudging one weight at a time. How many passes does that take for one example in (b)? How many does back-propagation take?
- (d) They trained it with 1,500 sweeps through 100 examples. Compare the total number of passes.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 6 · 2 + 2 · 1 = 14 weights and 3 biases, together 17.

(b) The weights are 24 · 6 + 12 · 6 + 12 · 12 + 12 · 6 + 6 · 24 = 144 + 72 + 144 + 72 + 144 = 576. The units above the input are 12 + 12 + 6 + 24 = 54, so there are 54 biases. Together 630.

(c) One forward pass without a nudge and 630 with one: 631. Back-propagation needs one forward pass and one backward pass: 2.

(d) 1,500 · 100 = 150,000 examples have to be gone through. By nudging: 150,000 · 631 = 94,650,000 passes. With the backward pass: 300,000. The first number is 315.5 times the second.

**Check.** The factor is 631/2 = 315.5, about half the number of weights. The larger the network, the more the turn is worth.

**Answer:** (a) 17. (b) 630. (c) 631 against 2. (d) 94.65 million against 300,000.

</details>

One more figure belongs to this part. Figure 5 shows a small network that runs in circles: its units feed each other, and it is run for three steps. The authors unroll it. Each step becomes a layer of its own, and the same weights stand between all layers. That makes a layered network, but one in which certain weights must stay equal:

> To preserve this property, we average ∂E/∂w for all the weights in each set of corresponding weights and then change each weight in the set by an amount proportional to this average gradient.

**18.** Is the average the right thing? Take the smallest case: one unit that feeds itself through the weight w for three steps, without the bend of (2). So $$y_1 = w y_0$$, $$y_2 = w y_1$$, $$y_3 = w y_2$$, with $$y_0 = 2$$ and w = 0.5, and $$E = \tfrac12(y_3 - 1)^2$$.

- (a) Pretend that the three weights are three different ones. Compute the derivative of E for each with (6) and (7).
- (b) Write E as a function of the one letter w and differentiate. How is the result made from the three numbers in (a)?
- (c) They take the average and not the sum. Does that lead in a wrong direction?
- (d) Why must the states of all three steps be kept until the backward pass?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Forwards: 1, 0.5, 0.25. At the top $$\tfrac{\partial E}{\partial y_3} = 0.25 - 1 = -0.75$$. Going down multiplies by w = 0.5 each time: −0.375 for $$y_2$$ and −0.1875 for $$y_1$$. The derivative for a weight is the number at its upper end times the state at its lower end:

$$\begin{aligned} -0.75 \cdot 0.5 &= -0.375 \\ -0.375 \cdot 1 &= -0.375 \\ -0.1875 \cdot 2 &= -0.375 \end{aligned}$$

(b) $$E = \tfrac12(2w^3 - 1)^2$$. The derivative is (2w³ − 1) · 6w² = −0.75 · 1.5 = −1.125. That is the **sum** of the three. If w moves, all three weights move, and by lesson 9.9 the changes of E add up.

(c) No. The average is a third of the sum. A step proportional to the one is a step proportional to the other. It is as if the factor of proportion had been divided by 3. With different sets of weights in one network every set is used equally often here, so the factor is the same for all of them. If one weight were used 3 times and another 30 times, the average would treat them differently from the sum, and then only the sum would point straight downhill.

(d) By (6) every weight needs the state at its lower end, and by (5) every unit needs its own state. In the unrolled network these are different states at every step. The way back needs all of them, so the way forward has to write them down. The price of the backward pass is memory. Lesson 9.8 met a paper that was written to avoid that price.

**Check.** Nudge w to 0.51: 2 · 0.132651 = 0.265302, and E = ½ · 0.734698² = 0.26989. Before it was ½ · 0.75² = 0.28125. The change is −0.0114 for 0.01.

**Answer:** (a) −0.375 for each. (b) −1.125, the sum. (c) The direction is the same, with a third of the step. (d) Because (5) and (6) use the states of every step.

</details>

## Part 9: Down the slope

The derivatives say in which direction E grows. So go the other way. That is **gradient descent**. "The simplest version of gradient descent is to change each weight by an amount proportional to the accumulated ∂E/∂w":

$$\Delta w = -\varepsilon\,\frac{\partial E}{\partial w} \qquad (8)$$

Accumulated means: added up over all examples of a sweep. The number ε is chosen by hand. The authors are open about the weakness of the rule: "This method does not converge as rapidly as methods which make use of the second derivatives, but it is much simpler and can easily be implemented by local computations in parallel hardware." Lesson 9.16 showed what a method with second derivatives does. For 630 weights it would need every second derivative for every pair of weights, nearly 200,000 different numbers.

Before you go downhill, look at the slope itself. It has a surprise in it.

**19.** A unit at the output should be off, d = 0, but its state is y.

- (a) By (4) and (5), $$\tfrac{\partial E}{\partial x} = y \cdot y(1 - y)$$. Compute it for y = 0.5, 0.9, 0.99 and 0.999. What is strange?
- (b) For which y is it greatest, and how great?
- (c) In the family network "the error was considered to be zero if output units that should be on had activities above 0.8 and output units that should be off had activities below 0.2". They give as the reason "to prevent the network needing large weights to drive the outputs to 1 or 0". Which total x gives 0.8? Which gives 0.99, and which gives 1?
- (d) Replace (3) for this unit by $$E = -\ln(1 - y)$$. Compute $$\tfrac{\partial E}{\partial x}$$ again. What has become of the strange behaviour?

<details class="check" markdown="1">
<summary>Solution</summary>

(a)

| y | y²(1 − y) |
| ---: | ---: |
| 0.5 | 0.125 |
| 0.9 | 0.081 |
| 0.99 | 0.0098 |
| 0.999 | 0.0010 |

From one line of the table to the next the unit is more wrong, and its derivative is smaller. (Only near 0.5 it is still the other way round, as (b) will show.) A unit that says 0.999 where 0 is wanted could hardly be worse, and it is told to change by almost nothing. The curve (2) is nearly level out there, so moving x hardly moves y, and E does not notice.

(b) The derivative of y² − y³ is 2y − 3y² = y(2 − 3y), which is 0 at y = 2/3. There the value is (4/9)(1/3) = 4/27 = 0.148. At the ends 0 and 1 it is 0, so this is the greatest.

{% include figure.html name="lab9-confident" caption="How strongly a unit that should be off is pushed, for every state y. The push is greatest at two thirds and dies out towards 1, where the unit is most wrong." %}

(c) From y = 1/(1 + $$e^{-x}$$) follows $$x = \ln\tfrac{y}{1 - y}$$. For 0.8 that is ln 4 = 1.39, for 0.99 it is ln 99 = 4.60. No total gives 1. A network that is asked for exactly 1 will make its weights grow without end. With the margin it is allowed to stop.

(d) The derivative of −ln(1 − y) with respect to y is $$\tfrac{1}{1 - y}$$. Times y(1 − y) that is y. So the push is now greatest where the unit is most wrong. The factor that died out has cancelled. For a unit that should be on, −ln y does the same and gives y − 1. This is the measure that is used for such outputs today. It goes by the name cross-entropy.

**Check.** At y = 0.999 the push in (d) is 0.999 and in (a) 0.001, a thousand times as much.

**Answer:** (a) 0.125, 0.081, 0.0098 and 0.0010. The worst unit is pushed least. (b) At y = 2/3, with 4/27 = 0.148. (c) 1.39, 4.60, and none. (d) It becomes y, and the push grows with the error.

</details>

Rule (8) can be "significantly improved", they say, "by using an acceleration method in which the current gradient is used to modify the velocity of the point in weight space instead of its position":

$$\Delta w(t) = -\varepsilon\,\frac{\partial E}{\partial w}(t) + \alpha\,\Delta w(t - 1) \qquad (9)$$

Here t counts the sweeps, and α is "an exponential decay factor between 0 and 1 that determines the relative contribution of the current gradient and earlier gradients to the weight change". The method is called **momentum** today. A ball that rolls downhill does not start afresh at every step. It keeps some of its speed.

**20.** What does (9) do to the step?

- (a) Write g(t) for the derivative at sweep t. Unroll (9): express Δw(t) by g(t), g(t − 1), g(t − 2) and so on.
- (b) On a long even slope all g are the same number. What does Δw tend to? With α = 0.9, how much of that is reached after 7 sweeps?
- (c) In a narrow valley the point jumps from one side to the other, and g changes its sign at every sweep, with the same size. What does the size of Δw tend to?
- (d) The symmetry network was trained with ε = 0.1 and α = 0.9. The family network had ε = 0.005 and α = 0.5 for the first 20 sweeps, and then ε = 0.01 and α = 0.9. Compare the three by the step that they would settle to on an even slope.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Put (9) for t − 1 into (9) for t, and so on:

$$\begin{aligned} \Delta w(t) = -\varepsilon\,\bigl( g(t) &+ \alpha\,g(t - 1) \\ &+ \alpha^2 g(t - 2) + \dots \bigr) \end{aligned}$$

Every past derivative still counts, with a share that falls like a power of α. That is the exponential decay they mean.

(b) The bracket becomes $$g\,(1 + \alpha + \alpha^2 + \dots) = \tfrac{g}{1 - \alpha}$$, the geometric series of [lesson 5.4](/math/advanced-algebra/infinite-geometric-series/). With α = 0.9 the step grows to 10 times −εg. After n sweeps the sum has reached the share 1 − αⁿ of its end, which is 1 − 0.9⁷ = 0.52 after 7. So it takes about seven sweeps to get halfway to full speed.

(c) Now the bracket is $$g\,(1 - \alpha + \alpha^2 - \dots) = \tfrac{g}{1 + \alpha}$$, with α = 0.9 that is 0.53 g. The step is about half of what (8) would take. So (9) speeds up where the directions agree and slows down where they fight. That is why it helps in a long narrow valley: ten times faster along it, and half as fast across it.

(d) On an even slope the step settles at $$\tfrac{\varepsilon}{1 - \alpha}\,g$$. The factor is 0.1/0.1 = 1 for the symmetry network. For the family network it is 0.005/0.5 = 0.01 at first and 0.01/0.1 = 0.1 afterwards. So the change after 20 sweeps, which looks like a doubling of ε, makes the settled step ten times as large. They started carefully.

**Check.** In (b) a step that has settled repeats itself: Δw = −εg + 0.9 Δw gives 0.1 Δw = −εg, the same factor 10.

**Answer:** (a) −ε times the sum of αᵏ g(t − k). (b) 10 times −εg, and 52 per cent of it after 7 sweeps. (c) 0.53 times the plain step. (d) Factors 1, 0.01 and 0.1.

</details>

**21.** Now follow one weight to the bottom of a valley. Near a lowest point E is a parabola, $$E = \tfrac12 h w^2$$ with the bottom at w = 0 and h > 0, so g = hw. Take ε = 0.1 and α = 0.9.

- (a) With (8), by what factor does w change in each sweep? How many sweeps does it take to come 1,000 times closer, for a steep direction with h = 1 and for a flat one with h = 0.01?
- (b) With (9), show that w(t + 1) = (1 + α − εh) w(t) − α w(t − 1). Try w(t) = rᵗ, as in [lesson 5.6](/math/advanced-algebra/recurrences/), and find r for h = 0.01.
- (c) For h = 1 the two solutions are complex. How large are they? What does the path of w look like?
- (d) A network has steep and flat directions at the same time. Compare (8) and (9) for a network that has both of these.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) w becomes w − εhw = (1 − εh)w. For h = 1 the factor is 0.9. The number of sweeps n satisfies 0.9ⁿ = 0.001, so n = ln 1000/0.10536 = 65.6, that is 66 sweeps. For h = 0.01 the factor is 0.999, and n = ln 1000/0.0010005 = 6,904.3, that is 6,905 sweeps.

(b) Δw(t) is w(t + 1) − w(t), and Δw(t − 1) is w(t) − w(t − 1). So

$$\begin{aligned} w(t+1) - w(t) &= -\varepsilon h\,w(t) \\ &\quad + \alpha\,(w(t) - w(t-1)) \end{aligned}$$

and that is the equation. With $$w(t) = r^t$$ it becomes r² − (1 + α − εh) r + α = 0. For h = 0.01 that is r² − 1.899r + 0.9 = 0:

$$\begin{aligned} r &= \frac{1.899 \pm \sqrt{3.606201 - 3.6}}{2} \\[4pt] &= \frac{1.899 \pm 0.07875}{2} \end{aligned}$$

so r = 0.98887 or 0.91013. The larger one lasts longest and sets the pace: n = ln 1000/0.01119 = 617.3, so about 618 sweeps.

(c) For h = 1 the equation is r² − 1.8r + 0.9 = 0, and 1.8² − 3.6 = −0.36. The two solutions are 0.9 ± 0.3i. Their size is the square root of their product, √0.9 = 0.9487. By [Stage 7](/math/complex-numbers/) powers of such a number turn and shrink: w swings through the bottom to the other side and back, and the swings die out by the factor 0.9487 per sweep. To come 1,000 times closer the swings need ln 1000/0.05268 = 131.1, so about 132 sweeps.

(d) The network has to wait for its slowest direction.

| Rule | h = 1 | h = 0.01 | the network |
| :--- | ---: | ---: | ---: |
| (8) | 66 | 6,905 | 6,905 |
| (9) | 132 | 618 | 618 |

The steep direction takes twice as long, because it swings. The flat one is 11 times faster. For the network as a whole the gain is a factor of 11, at this ε. Is that a fair race? Rule (8) could simply take a larger ε. With ε = 1 it needs 688 sweeps, and its best is about 345, with an ε just below 2. Above 2 the steep direction runs away. But (9) can take ε = 1 as well. Then the solutions have the size 0.9487 for both directions, and it needs 132. So momentum wins the fair race too, by a factor of about 3 and not of 11.

**Check.** The two solutions in (b) multiply to 0.98887 · 0.91013 = 0.9000, as they must by the quadratic.

**Answer:** (a) 0.9 and 66 sweeps, 0.999 and 6,905 sweeps. (b) r = 0.98887 and 0.91013. (c) Both have the size 0.9487, and w swings to a stop. (d) 6,905 sweeps against about 618.

</details>

In the family network there was one more rule. "To make it easier to interpret the weights we introduced 'weight-decay' by decrementing every weight by 0.2% after each weight change. After prolonged learning, the decay was balanced by ∂E/∂w, so the final magnitude of each weight indicates its usefulness in reducing the error."

**22.** Check the "so".

- (a) In the balance the weight comes out of each sweep as it went in: 0.998 (w + Δw) = w. How large is Δw?
- (b) The derivative g no longer changes either, so Δw has settled at −εg/(1 − α), with ε = 0.01 and α = 0.9. What is g for a weight w?
- (c) Estimate, to first order, by how much E would grow if this weight were removed, for w = 2 and for w = 0.1. Does the size of a weight show its usefulness?
- (d) Which weights go to 0 under this rule?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) w + Δw = w/0.998, so Δw = 0.002w/0.998 = 0.002004w.

(b) −0.01g/0.1 = −0.1g = 0.002004w, so g = −0.02004w. The derivative has the opposite sign of w. That is as it should be: more of this weight would still lower E, and only the decay holds it back.

(c) Removing it changes w by −w. To first order E changes by g · (−w) = 0.02004w². For w = 2 that is 0.080, for w = 0.1 it is 0.0002. So a weight that is 20 times as large is worth 400 times as much. The size does show the usefulness, and it shows it as a square. For the large weight take the number with care. A step of 2 is not small, and lesson 9.9 says how far such an estimate can be trusted.

(d) A weight on which E does not depend has g = 0. Then only the decay is left, and w shrinks by the factor 0.998 at every sweep. After 1,500 sweeps it has 0.998¹⁵⁰⁰ = 5 per cent of its size left.

**Check.** Put (b) into (9): −0.01 · (−0.02004w) + 0.9 · 0.002004w = 0.0002004w + 0.0018036w = 0.002004w. The step repeats itself.

**Answer:** (a) 0.002004w. (b) g = −0.02004w. (c) 0.080 and 0.0002. Yes, as the square of the weight. (d) Those on which E does not depend.

</details>

"To break symmetry we start with small random weights." One short sentence, and without it nothing works.

**23.** Suppose that the training starts with equal weights.

- (a) Two hidden units receive the same weights from the inputs and send the same weight to the output. Show with (5), (6) and (7) that they are still equal after one sweep, and so for ever.
- (b) What happens if all weights are 0 at the start? Which derivatives are 0 in the first sweep?
- (c) The solution for the symmetry task has two hidden units with opposite weights. Can it be reached from an equal start?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Equal weights from below give equal totals and equal states, for every example. Equal weights towards the output give equal derivatives $$\tfrac{\partial E}{\partial y}$$ by (7), then equal derivatives of the totals by (5), then equal derivatives of the weights below by (6). The weights above get equal derivatives by (6) too, because the states are equal. So all changes are equal, and after the sweep the two units are twins again. The argument then starts over. That is a proof by induction, as in [lesson 5.5](/math/advanced-algebra/induction/).

(b) Every hidden unit has the state ½. The weights to the output get a derivative, because by (6) it is $$\tfrac{\partial E}{\partial x} \cdot \tfrac12$$. The weights below get none in the first sweep: (7) multiplies by the weight towards the output, and that is 0. In the second sweep they do get one, but the same for all hidden units. They are twins as in (a).

(c) No. Twins are never opposite. The network would work with two copies of one hidden unit, and that is no more than one hidden unit with twice the weight.

**Check.** A random start of any size breaks the tie, because the equalities in (a) are needed exactly. This is why the first weights can be as small as 0.3.

**Answer:** (a) Every line of the computation gives equal results for equal units. (b) Those of the weights from the inputs, and the hidden units stay equal afterwards. (c) No.

</details>

## Part 10: Auditing Figure 1

Figure 1 is the network that has learned to detect symmetry. All its numbers are printed in it, so everything that is said about it can be checked.

{% include figure.html name="lab9-sym" caption="The network of Figure 1, with the numbers of the paper. The six input units stand in the middle column, from the top to the bottom of the row. The numbers inside the hidden units and the output unit are their biases." %}

The two hidden units receive these weights from the six input units:

| Input | left | right |
| ---: | ---: | ---: |
| 1 | 14.2 | −14.2 |
| 2 | −3.6 | 3.6 |
| 3 | 7.2 | −7.1 |
| 4 | −7.2 | 7.1 |
| 5 | 3.6 | −3.6 |
| 6 | −14.2 | 14.2 |

Each has the bias −1.1. Both send the weight −8.8 to the output unit, whose bias is 6.4.

> The key property of this solution is that for a given hidden unit, weights that are symmetric about the middle of the input vector are equal in magnitude and opposite in sign. So if a symmetrical pattern is presented, both hidden units will receive a net input of 0 from the input units, and, because the hidden units have a negative bias, both will be off. In this case the output unit, having a positive bias, will be on.

**24.** Check it with the calculator.

- (a) Take a symmetric row, 101101. Compute the totals and states of the three units. How off is "off", and how on is "on"?
- (b) Take 110100, which is not symmetric. This is the row on which the network does worst. What does it answer?
- (c) Take 100000. What does it answer?
- (d) The authors do not say when they stopped the training. Which rule of theirs from Problem 19 do these answers satisfy?
- (e) Why is the output bias 6.4? Find the range of values that would work with the two hidden states of (a) and of (b), if the output only has to be on the right side of ½.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Units 1, 3, 4 and 6 are on. The left hidden unit receives 14.2 + 7.2 − 7.2 − 14.2 = 0, the right one −14.2 − 7.1 + 7.1 + 14.2 = 0. With the bias both have the total −1.1 and the state $$\tfrac{1}{1 + e^{1.1}} = 0.2497$$.

The output receives 6.4 − 8.8 · 0.2497 − 8.8 · 0.2497 = 2.005, and its state is 0.881. The same holds for all eight symmetric rows, because the inputs cancel in each.

So "off" means a quarter here, and "on" means 0.88. The hidden units are not off in the sense of 0. The output bias has to make up for what they still send.

(b) Units 1, 2 and 4 are on. Left: 14.2 − 3.6 − 7.2 = 3.4, with the bias 2.3, state 0.9089. Right: −14.2 + 3.6 + 7.1 = −3.5, with the bias −4.6, state 0.0100. The output receives

$$6.4 - 8.8 \cdot 0.9089 - 8.8 \cdot 0.0100 = -1.686$$

and its state is 0.156. That is off, but not by much.

(c) Left: 14.2 − 1.1 = 13.1, state 1.000. Right: −15.3, state 0.000. The output receives 6.4 − 8.8 = −2.4, state 0.083.

(d) All symmetric rows get more than 0.8, and all others less than 0.2. That is the margin of the family network. By that rule the error of this network is 0, and it has nothing left to learn.

(e) In (a) the total must be above 0: the bias must be more than 8.8 · 0.4995 = 4.40. In (b) it must be below 0: the bias must be less than 8.8 · 0.919 = 8.09. So anything between 4.40 and 8.09 would do. The middle is 6.24, and the network found 6.4.

**Check.** One hidden unit alone could not do it. The row 001011 is the mirror image of (b), and the left unit gets −3.4 there and stays off. Then the right one has to come on.

**Answer:** (a) Totals −1.1, states 0.2497, output 0.881. (b) 0.156. (c) 0.083. (d) On above 0.8 and off below 0.2. (e) Between 4.40 and 8.09.

</details>

> Note that the weights on each side of the midpoint are in the ratio 1:2:4. This ensures that each of the eight patterns that can occur above the midpoint sends a unique activation sum to each hidden unit, so the only pattern below the midpoint that can exactly balance this sum is the symmetrical one.

**25.** Why 1 : 2 : 4?

- (a) The weights above the middle are 14.2, −3.6 and 7.2. Write down the eight sums that the eight patterns of the upper half can send. How far apart are the closest two?
- (b) Suppose the network had found the weights 1, 2 and 3 for the units 1, 2 and 3, and −3, −2 and −1 for the units 4, 5 and 6. Find a row that is not symmetric and that it would call symmetric. How many such rows are there?
- (c) Is 1 : 2 : 4 the only ratio that works? Try 2 : 3 : 4. Then state the condition for three weights in general.
- (d) What would the weights have to do for rows of 20 units?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Taking none, one, two or three of the weights gives, in order of size:

$$\begin{aligned} &-3.6, \quad 0, \quad 3.6, \quad 7.2, \\ &10.6, \quad 14.2, \quad 17.8, \quad 21.4 \end{aligned}$$

They are different, and the closest two differ by 3.4. With 1, 2 and 4 as units, and any signs, the eight sums are eight whole numbers in a row, because every number from 0 to 7 is a sum of some of 1, 2 and 4 in exactly one way. That is the binary system.

(b) 1 + 2 = 3. So units 1 and 2 together send as much as unit 3 alone. In the row 110100 units 1 and 2 send 1 + 2, and unit 4 sends −3. The total is 0, although the row is not symmetric. The mirror image 001011 gives 3 − 2 − 1 = 0 as well. In every other row some piece is left over, so there are two such rows.

(c) With 2, 3 and 4 the sums are 0, 2, 3, 4, 5, 6, 7 and 9. All are different, so it works. The condition: two patterns send the same sum when the difference of the patterns gives 0, and in the difference every weight stands with 1, 0 or −1. So no combination ±u ± v, and none of the form ±u ± v ± t, may be 0. For three positive sizes that means: all different, and the largest is not the sum of the other two.

(d) A row of 20 has 10 units in a half, and 2¹⁰ = 1,024 patterns. With the binary choice the weights are 1, 2, 4 up to 512. The smallest one must be large enough to switch a hidden unit, about 3.6 as here, so the largest would be more than 1,800. Can a cleverer choice, like the 2 : 3 : 4 of (c), avoid that? Not by much. The 1,024 sums must keep a distance of about 3.6 from each other, so they stretch over at least 1,023 · 3.6 = 3,683. That stretch is the sum of the sizes of the ten weights, so on average each has at least the size 368. The solution is elegant and does not grow well.

**Check.** 14.2 : 7.2 : 3.6 is 3.94 : 2 : 1. The network did not find exactly 4, and it did not need to.

**Answer:** (a) −3.6, 0, 3.6, 7.2, 10.6, 14.2, 17.8, 21.4, with the smallest gap 3.4. (b) 110100 and 001011, two rows. (c) No, 2 : 3 : 4 works as well. The three sizes must differ, and none may be the sum of the other two. (d) Double nine times, to 512 times the smallest.

</details>

Is it true that the network finds this by itself? The paper gives everything that is needed to try: 64 rows, the two hidden units, "initial weights [...] random and [...] uniformly distributed between −0.3 and 0.3", ε = 0.1, α = 0.9, and weights changed after each sweep. For this page the network was built again and trained from different random starts, each time until all outputs were on the right side of 0.2 and 0.8. The first column numbers the starts.

| Start | sweeps | three weights |
| ---: | ---: | :--- |
| 8 | 444 | 1 : 1.98 : 3.93 |
| 5 | 654 | 1 : 1.99 : 3.94 |
| 12 | 745 | 1 : 1.55 : 2.07 |
| 1 | 1,011 | 1 : 1.99 : 3.94 |
| 10 | 2,032 | 1 : 1.99 : 3.94 |
| 3 | 5,073 | 1 : 1.99 : 3.94 |

The authors needed 1,425 sweeps. Their 1 : 2 : 3.94 comes out again and again, to about a hundredth. Start 12 found another solution, close to 2 : 3 : 4, which is Problem 25 (c).

The last row has a story. For 4,600 sweeps the error of start 3 stood at 4.0. Then it dropped to 3.5, stood there for another 200, and went down to 0.3. Of 20 starts, 14 were done after 4,000 sweeps, and 6 were still at E = 4.0.

{% include figure.html name="lab9-runs" caption="The error of start 3, sweep by sweep, for two values of ε. With ε = 0.1 it settles at 4.0 and stays there for thousands of sweeps. With ε = 0.03 it is back at 3.5 after 150 and done after 1,203." %}

**26.** What is it that happens at E = 4.0?

- (a) Suppose the network gives the same answer y for all 64 rows. Write E as a function of y. What is it for y = 0? Which y gives the least E, and how much is it?
- (b) After 50 sweeps all outputs of start 3 lie between 0.000005 and 0.000013. Use Problem 19: how strongly is the total of the output unit pushed, for a symmetric row that gets y = 0.00001 where 1 is wanted?
- (c) Is the point at E = 4.0 a local minimum? What in the table tells you?
- (d) How does the network get into this place? In the first ten sweeps E goes from 8.00 through 4.41 to 3.50 and then up again, to 3.71, 3.86, 3.94 and at last 4.00. At the start all outputs are near 0.5. Compute $$\tfrac{\partial E}{\partial b}$$ for the bias b of the output unit over all 64 rows with y = 0.5, and use Problem 20.
- (e) With ε = 0.03 and everything else the same, all 20 starts were done, after 950 to 1,711 sweeps. The step is smaller by a factor of 3, and the training is faster and safer. Explain.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Eight rows want 1 and 56 want 0:

$$E = \tfrac12\left(8(1 - y)^2 + 56y^2\right)$$

For y = 0 it is 4. The derivative is −8(1 − y) + 56y = 64y − 8, which is 0 at y = 1/8. There E = ½(8 · 0.765625 + 56 · 0.015625) = 3.5. The best constant answer is the share of symmetric rows, one in eight.

So E = 4.0 means that the network says "not symmetric" to every row, with great confidence. That is worse than the best constant answer.

(b) By (4) and (5) the push is (y − 1) · y(1 − y), which is about −y = −0.00001 for each of the eight rows. Together that is less than a ten-thousandth. The network is wrong about eight rows and as sure as it can be, and it is told to change by almost nothing. This is the strange behaviour of Problem 19, with the roles of 0 and 1 exchanged.

(c) No. At a local minimum the training would stay for good, and start 3 left after 4,600 sweeps, without any help. The derivatives there point the way out. They are only tiny. The place is a plain and not a hole. If you had stopped after 3,000 sweeps, you would have written down that the network was stuck.

(d) For a row with the wanted state d the derivative is (0.5 − d) · 0.25. The 56 rows give 56 · 0.5 · 0.25 = 7, the 8 rows give 8 · (−0.5) · 0.25 = −1. Together 6. That is a strong push downwards, because most rows want 0. With ε = 0.1 the first step of the bias is −0.6, and momentum keeps adding: if the push stayed, the step would settle at −6 per sweep. After two sweeps the outputs are near 1/8, the best constant answer, and E is 3.50. The push is 0 there, but the speed is not. The point shoots past, the outputs go down to 0.00001, and there the slope is gone.

(e) With ε = 0.03 the point is slower when it comes to y = 1/8, and it does not shoot as far past it. After 50 sweeps the outputs of start 3 are near 0.004 and not near 0.00001. The slope there is some 400 times as strong, so the way back is short. A larger step is faster only as long as it does not end on the plain.

**Check.** For (a), y = 1/8 by weighing: a constant answer is best at the mean of the wanted states, and the mean of eight 1's and fifty-six 0's is 8/64.

**Answer:** (a) 4 for y = 0, and least at y = 1/8 with 3.5. (b) About −0.00001 for each of the eight rows. (c) No, the network left it without help. (d) The derivative is 6, and momentum carries the bias far below 0. (e) A slower start does not overshoot to where the slope dies out.

</details>

Look back at Problem 20 (d) now. In their second experiment the authors began with a settled step ten times smaller, for 20 sweeps. They do not say why. After Problem 26 you can guess. A gentle start of this kind is usual today and is called a warm-up.

The paper ends with what it calls the most obvious drawback:

> The most obvious drawback of the learning procedure is that the error-surface may contain local minima so that gradient descent is not guaranteed to find a global minimum. However, experience with many tasks shows that the network very rarely gets stuck in poor local minima that are significantly worse than the global minimum. We have only encountered this undesirable behaviour in networks that have just enough connections to perform the task. Adding a few more connections creates extra dimensions in weight-space and these dimensions provide paths around the barriers that create poor local minima in the lower dimensional subspaces.

**27.** Build the smallest example of such a barrier, and the path around it. One unit has one weight w and no bias, so $$y = \tfrac{1}{1 + e^{-wx}}$$. It has two examples: for the input 4 the answer should be 0, for the input 1 it should be 1.

- (a) Write E(w), and compute it for w = −1, −0.33, 0, 1.1, 3 and 6. Describe the curve. What does descent find from w = −1, and what from w = 2?
- (b) Explain without numbers why no w is good for both examples.
- (c) Now add a bias b, a second dimension. At w = −0.33, b = 0 the derivative with respect to w is 0. Compute the one with respect to b. What has become of the valley?
- (d) Find values for w and b that make both answers right within 0.02.
- (e) From w = 2, b = 0 descent moves towards larger w and larger b, and E tends to 0.5. Compare the two outputs there with Problem 19. What does this say about the last sentence of the quotation?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Write σ for the function (2).

$$E(w) = \tfrac12\,\sigma(4w)^2 + \tfrac12\,(1 - \sigma(w))^2$$

| w | σ(4w) | σ(w) | E |
| ---: | ---: | ---: | ---: |
| −1 | 0.018 | 0.269 | 0.267 |
| −0.33 | 0.211 | 0.418 | 0.191 |
| 0 | 0.500 | 0.500 | 0.250 |
| 1.1 | 0.988 | 0.750 | 0.519 |
| 3 | 1.000 | 0.953 | 0.501 |
| 6 | 1.000 | 0.998 | 0.500 |

There is a valley near −0.33 with E = 0.191, a hill near 1.1 with 0.519, and then a very slow descent towards 0.5. From −1 the point runs into the valley. From 2 it is on the far side of the hill, and it wanders off to the right for ever.

{% include figure.html name="lab9-trap" caption="The error as a function of the one weight. A valley on the left, a hill in the middle, and on the right a long plain that sinks towards 0.5. The point that starts on the right never sees the valley." %}

(b) For the first example 4w should be far below 0, for the second w should be far above 0. Without a bias both totals have the sign of w.

(c) Both outputs move with b at the rate y(1 − y):

$$\begin{aligned} \frac{\partial E}{\partial b} &= 0.211 \cdot 0.211 \cdot 0.789 \\ &\quad - 0.582 \cdot 0.418 \cdot 0.582 = -0.106 \end{aligned}$$

That is not 0. The valley floor was level only in the direction of w. In the direction of b it is a slope, and E falls when b grows. What was a lowest point of the curve is an ordinary point on a hillside of the surface.

(d) The total 4w + b should be far below 0 and w + b far above. With w = −3 and b = 8 they are −4 and 5: the outputs are 0.018 and 0.993.

(e) The first output is almost 1 where 0 is wanted, and its push is nearly gone. The second output is right and is made still more right. At (2, 0) the derivative with respect to b is −0.012, and nearly all of that comes from the second output. So b grows, and the first output becomes even more wrong. The new direction is used, and it leads further onto the plain. An extra dimension opens a way out of a valley, because there it is the only direction with a slope. On a plain the loudest voice is that of the examples that are right already, and one more dimension gives them one more way to be right. The sentence tells you what can happen and often does. It is not a theorem, and the authors do not say that it is one. They speak of experience.

**Check.** Descent with ε = 1 from the old valley, with w and b both free, goes to w = −1.46, b = 3.30 after 100 steps, with E = 0.012, and after 1,000 steps E is 0.0009.

**Answer:** (a) A valley with 0.191 near −0.33, a hill with 0.519 near 1.1, and a plain towards 0.5. From −1 the valley, from 2 the plain. (b) Both totals have the sign of w. (c) −0.106, so it is a hillside. (d) For example w = −3, b = 8. (e) The first output is wrong and sure of itself, so it hardly counts. The extra direction opened the valley. It does not lead off the plain.

</details>

## What became of the two papers

Leibniz's six and a half pages were hard to read, with their slips and without a proof. Among the first who understood them were the brothers Jacob and Johann Bernoulli in Basel, and within ten years they were solving problems with the new signs that nobody had solved before. In 1686 Leibniz published a paper on the way back, with the long s as its sign, and that is where Stage 10 begins. The wrong VB of the first definition was corrected in print in 1693, in the index volume to the first ten years of the journal. Isaac Newton had had a method of his own for years and had not published it. The quarrel about who was first darkened the last part of both lives. Today it is agreed that both found it independently. The signs that we write are those of 1684.

Rumelhart, Hinton and Williams were not the first to carry derivatives backwards, and they did not claim to be. They write: "Variants on the learning procedure have been discovered independently by David Parker (personal communication) and by Yann Le Cun". Later readers found it in Seppo Linnainmaa's master's thesis of 1970, where the letters are rounding errors, and in Paul Werbos's thesis of 1974. What the paper of 1986 did was to show that hidden units come to stand for something useful, on tasks that a reader could follow. The procedure has trained nearly every network since. Geoffrey Hinton received the Nobel Prize in Physics in 2024, together with John Hopfield. The authors themselves had ended with a caution: "The learning procedure, in its current form, is not a plausible model of learning in brains."

## What to take from this lab

- **Name the pieces.** Every long derivative in this lab was made of steps that fit on one line. The names n, p, q, r and s did what no amount of multiplying out could do.
- **Values first, then rates.** You need the values of all pieces before you can write down a single rate with numbers. The forward pass is not a detail of networks. It is the order of the work.
- **Few letters, go up. One result, go down.** Both ways give the same numbers. The count of passes decides.
- **Every way counts, and the ways add.** The sum in (7), the five ways of x in Leibniz's equation and the shared weight of Problem 18 are one fact.
- **Test a definition on one easy curve.** The first definition of dv in print fails on x²/4, and three lines show it.
- **Test a repair like the original.** The exchange of concave and convex cured two curves and spoiled two others.
- **Give different letters different values when you test.** A slip that exchanges a and b cannot be seen at a = b.
- **Follow a wrong sign.** The minus of Part 5 was written once and travelled into the result. If you find one slip, look at everything that was made from that line.
- **A derivative near 0 has two meanings.** Either you have arrived, or you are far away on a plain. The value of E tells which. Look at it.
- **The most confident mistake teaches the least when the error is squared.** Look at how a measure of error behaves where the answer is worst, before you use it.
- **"Stuck" is a statement about how long you have waited.** Six starts looked hopeless after 4,000 sweeps, and one of them needed only another thousand.
- **Audit a figure that prints its numbers.** Figure 1 can be recomputed with a pocket calculator, and it told you more about the network than its caption.

## Read the original

Leibniz's paper is free to read in scanned form, in Latin. Look for the volume of 1684 of the Acta Eruditorum, page 467, and for the plate with the drawings, which is bound in separately. After this lab you can follow the formulas without the Latin. An English translation of the larger part, by Evelyn Walker, stands in David Eugene Smith's *A Source Book in Mathematics*, McGraw-Hill, 1929. If you compare, remember that the translator repaired the one slip in a footnote and left the slip in the definition as it was.

The paper of 1986 is three and a half pages long and is written for readers of every science. Read the first page and the last column again now. The formulas (1) to (9) are all in this lab. Figures 2, 3 and 4 show the family trees and what the six hidden units for a person came to stand for: nationality, generation and branch of the family, none of which had been told to the network. A longer version is chapter 8 of the book *Parallel Distributed Processing*, volume 1, MIT Press, 1986, by the same three authors.

## In code

Optional. Nothing later depends on it.

The first half of the program carries the rates through Leibniz's equation, once upwards for each letter as in Problem 8 and once downwards as in Problem 16. The second half builds the network of Figure 1 and trains it with (4) to (9). It uses no library. Every line of `sweep` is one of the numbered formulas. The whole program takes a second or two.

```python
"""Leibniz's equation of 1684 both ways, and the network of 1986."""
import itertools
import math
import random


def leibniz(x, y, a=-2, b=3, c=8, e=1, f=1, g=3, h=1, l=1, m=2):
    """The left side, its rates carried upwards, and carried downwards."""
    n, p, q = a + b * x, c - x * x, e * x + f * x * x
    r, s = g * g + y * y, h * h + l * x + m * x * x
    total = x / y + n * p / q**2 + a * x * r**0.5 + y * y / s**0.5

    def upwards(dx, dy):
        dn, dp, dq = b * dx, -2 * x * dx, (e + 2 * f * x) * dx
        dr, ds = 2 * y * dy, (l + 2 * m * x) * dx
        return ((y * dx - x * dy) / y**2
                + (q * (n * dp + p * dn) - 2 * n * p * dq) / q**3
                + a * r**0.5 * dx + a * x * dr / (2 * r**0.5)
                + (4 * y * s * dy - y * y * ds) / (2 * s**1.5))

    by_n, by_p, by_q = p / q**2, n / q**2, -2 * n * p / q**3
    by_r, by_s = a * x / (2 * r**0.5), -y * y / (2 * s**1.5)
    by_x = (1 / y + a * r**0.5 + by_n * b - by_p * 2 * x
            + by_q * (e + 2 * f * x) + by_s * (l + 2 * m * x))
    by_y = -x / y**2 + 2 * y / s**0.5 + by_r * 2 * y
    return total, (upwards(1, 0), upwards(0, 1)), (by_x, by_y)


ROWS = [(row, 1.0 if row == row[::-1] else 0.0)
        for row in itertools.product((0.0, 1.0), repeat=6)]


def state(x):
    return 1 / (1 + math.exp(-x))                             # (2)


def sweep(hidden, out):
    """All 64 rows: the error, the worst miss, all derivatives."""
    by_h, by_o = [[0.0] * 7, [0.0] * 7], [0.0] * 3
    error = worst = 0.0
    for row, d in ROWS:
        low = row + (1.0,)                                    # bias
        mid = [state(sum(map(float.__mul__, low, w)))         # (1)
               for w in hidden] + [1.0]
        y = state(sum(map(float.__mul__, mid, out)))
        error += (y - d) ** 2 / 2                             # (3)
        worst = max(worst, abs(y - d))
        top = (y - d) * y * (1 - y)                           # (4), (5)
        for j in range(3):
            by_o[j] += top * mid[j]                           # (6)
        for j in range(2):
            under = top * out[j] * mid[j] * (1 - mid[j])      # (7), (5)
            for i in range(7):
                by_h[j][i] += under * low[i]                  # (6)
    return error, worst, by_h, by_o


def train(start, eps, most, alpha=0.9):
    """Gradient descent with momentum until every miss is below 0.2."""
    rng = random.Random(start)
    net = [[rng.uniform(-0.3, 0.3) for _ in range(k)] for k in (7, 7, 3)]
    speed = [[0.0] * k for k in (7, 7, 3)]
    for t in range(most):
        error, worst, by_h, by_o = sweep(net[:2], net[2])
        if worst < 0.2:
            break
        for w, v, by in zip(net, speed, by_h + [by_o]):
            for i in range(len(w)):
                v[i] = -eps * by[i] + alpha * v[i]            # (9)
                w[i] += v[i]
    return t, error, net


if __name__ == "__main__":
    total, up, down = leibniz(1, 4)
    print("Leibniz's equation at x = 1, y = 4: left side", total)
    print("  rates carried upwards    %.4f  %.4f" % up)
    print("  rates carried downwards  %.4f  %.4f" % down)
    print("start   eps  sweeps      E   upper weights, smallest = 1")
    for start, eps in ((8, 0.1), (5, 0.1), (12, 0.1), (1, 0.1), (3, 0.03)):
        t, error, net = train(start, eps, 3000)
        sizes = sorted(abs(w) for w in net[0][:3])
        ratio = " : ".join(f"{s / sizes[0]:.2f}" for s in sizes)
        print(f"{start:5d} {eps:5.2f} {t:7d} {error:6.3f}   {ratio}")
```

```text
Leibniz's equation at x = 1, y = 4: left side 0.0
  rates carried upwards    -15.2500  2.3375
  rates carried downwards  -15.2500  2.3375
start   eps  sweeps      E   upper weights, smallest = 1
    8  0.10     444  0.293   1.00 : 1.98 : 3.93
    5  0.10     654  0.292   1.00 : 1.99 : 3.94
   12  0.10     745  0.255   1.00 : 1.55 : 2.07
    1  0.10    1011  0.291   1.00 : 1.99 : 3.94
    3  0.03    1203  0.294   1.00 : 1.99 : 3.94
```

Forwards and backwards agree to the last digit. In the second table the three weights of the upper half are divided by the smallest of them and sorted. Starts 8, 5 and 1 find 1 : 2 : 4 as the paper did, start 12 finds the other solution, and start 3 needs the smaller ε to get off the plain in good time.

**Try it.** Run `train(3, 0.1, 6000)` and print E every 500 sweeps. You will see the plain of Problem 26: 4.000 again and again, and then the fall.

Then replace the factor `(y - d) * y * (1 - y)` for the output unit by `(y - d)`, which is Problem 19 (d), and run the starts from 0 to 19 with ε = 0.03 and at most 4,000 sweeps. Write down first what you expect. No start waits at 4.0 any more, as Problem 19 promised. But none of the twenty finishes either. Nineteen of them stand at errors between 2.86 and 3.11, and start 2 stands at 3.50. Look at the outputs there. Start 2 gives 1/8 to every row, the best constant answer of Problem 26. The nineteen say yes to one row only, 000000. They have found a cheap trick, a hidden unit that notices whether anything is on at all. Ten of them give about the same answer 1/9 to all other rows, and $$\tfrac12(7 \cdot (8/9)^2 + 56 \cdot (1/9)^2) = 3.11$$. The new measure pushes four times as hard at the start, 24 where the old one had 6, and the first jump is again too long. With ε = 0.003 nineteen of the twenty finish. A better measure of error does not excuse you from choosing the step.
