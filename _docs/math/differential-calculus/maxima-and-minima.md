---
title: "Maxima and Minima"
description: "The best place of a function is a level place, a corner or an edge of the range, and a derivative of zero is a suspect and not a verdict. You learn to list the candidates and to compare them, to tell a hilltop from a valley and from a pause by two tests, to say when a range without an end has a best place at all, to read the slope at an edge as the price of the limit, to swap a function for an easier one with the same best place, to work out what it costs to miss the best place by a little, and the cases in which a correct calculation names the worst choice, the wrong hill or a place that nobody can use."
level: Intermediate
time: 4 h
math: true
prereqs:
  - /math/limits-and-continuity/what-the-real-numbers-guarantee/
  - /math/differential-calculus/products-and-quotients/
  - /math/differential-calculus/the-chain-rule/
  - /math/differential-calculus/exponentials-and-logarithms/
  - /math/differential-calculus/the-second-derivative/
next:
  - /math/differential-calculus/optimisation-from-words/
---

## The problem

A hot-water pipe runs through the cold cellar of an old house, 20 metres from the boiler to the stairs. It is copper, 10 millimetres across, and it is bare. The owner wants to stop heating the cellar. In the shed there is plenty of rubber hose that can be slipped over the pipe, layer on layer. How thick should the rubber be?

Too thin will not keep much in, the owner thinks, and too thick is a waste of hose. So there must be a best thickness. A friend who knows calculus looks up the formula. Write r for the outer radius of the rubber in millimetres. The water has 70 degrees and the cellar 20, and then every metre of pipe loses

$$q(r) = \frac{314}{\dfrac{\ln(r/5)}{0.15} + \dfrac{100}{r}}$$

watts. (The 314 is short for 2π times the difference of 50 degrees, that is 314.16, and the table below uses the longer number.) The bottom adds up two obstacles for the heat. The first is the rubber itself, and it grows with the thickness. The second is the surface, where the heat has to pass into the air. It shrinks, because a thicker hose has more surface.

The friend differentiates, sets the derivative to 0 and finds r = 15. That is the only solution. So the rubber should be 10 millimetres thick all round. They fit it in an afternoon, and the next heating bill is higher than the last one.

| rubber, mm | loss of a metre, W | loss of 20 m, W |
| --- | --- | --- |
| 0 | 15.7 | 314 |
| 2 | 19.0 | 380 |
| 5 | 21.5 | 430 |
| 10 | 22.5 | 449 |
| 20 | 21.3 | 427 |
| 40 | 18.6 | 372 |
| 79 | 15.7 | 314 |

{% include figure.html name="max-pipe" caption="The heat that a metre of the pipe loses, against the thickness of the rubber. The derivative is 0 at 10 millimetres and nowhere else, and that is the top of the curve. The bare pipe loses less than a pipe with anything up to 79 millimetres of this rubber." %}

There is no slip in the calculation. The derivative is 0 at r = 15, that is, at 10 millimetres of rubber. But the friend had looked for the least loss and found the greatest. Of all the thicknesses that they could have chosen, they fitted the worst. For a pipe as thin as this one, the rubber mostly gives the heat a larger surface to leave by. It would have to be 79 millimetres thick before it did any good at all. The best choice within reach was at the edge of the range, where the derivative is not 0: no rubber.

In the next street an electrician covers a copper cable of the same size with plastic of the same kind. A cable must get rid of the heat that the current makes in it. The electrician does the same calculation, takes the same 10 millimetres, and is right.

**What does a derivative of zero promise, and what does it not? Where else can the best place hide? And how do you know, when you have found one, that it is the best?**

## Building the idea

### Step 1: Three kinds of suspects

Stand somewhere on the graph of f, at a place x inside the range, and suppose that the slope there is not 0. If the slope is positive, a small step to the right takes you higher. If it is negative, a small step to the left does. Either way there is a better place next door, so this one cannot be the best. For the lowest place turn the steps around. The argument is the same.

These few lines dismiss almost every place there is. What is left are the places where the argument cannot be made.

- **Level places.** The derivative is 0. No small step gains anything at the rate of a slope.
- **Places without a derivative.** At a corner there is no slope to argue with.
- **Edges of the range.** The step that would take you higher leads out of the range.

A place inside the range where the derivative is 0 or does not exist is called a **critical point**. (The level ones are also called stationary points, a word that lesson 9.3 met in the paper of Widrow and Hoff.) The critical points and the edges together are the **candidates**.

> If f has a largest or a smallest value on a range, it takes that value at a candidate.

{% include figure.html name="max-kinds" caption="Five candidates. The first three are level: a hilltop, a valley floor and a pause. The fourth is a corner, without a derivative. The fifth is an edge of the range, where the curve is still climbing. Only the pause is neither a high nor a low place, and only the edge is not a critical point." %}

Read the sentence in the direction in which it is written. *The best place is a candidate.* It does not say that a candidate is the best place. A detective who can prove that nobody else entered the house has a short list and not a culprit. The friend with the rubber hose had a list with one name on it, and convicted it without a trial.

A few words, most of them from lesson 3.2. The **maximum** is the largest value, and the *arg max* is the place where it is taken. When a paper says "the maximum is at 15", it means the place, and "the maximum is 22.5" means the value. A **local maximum** is the largest value among its neighbours. The argument above only used close neighbours, so local maxima and minima are at critical points too. To stress that the whole range is meant, one says **global maximum**. A maximum or minimum of either kind is called an **extremum**, plural extrema.

### Step 2: List and compare

When the range is a closed interval $$[a, b]$$ and f is continuous on it, lesson 8.9 has already done half of the work. Its theorem promises that a largest and a smallest value exist. Step 1 says where they can be. So all that remains is to look.

1. Check that f is continuous on the whole of $$[a, b]$$.
2. Find the critical points inside.
3. Add the two edges a and b.
4. Work out f at every one of them. The largest number is the maximum, and the smallest is the minimum.

This is the **closed interval method**. There is no test of any kind in it, and no second derivative. Comparing a few numbers replaces them.

Take $$f(x) = x^3 - 12x + 5$$ on $$[-3, 5]$$. The derivative is $$3x^2 - 12 = 3\,(x - 2)(x + 2)$$, so the critical points are −2 and 2.

| x | why | f(x) |
| --- | --- | --- |
| −3 | edge | 14 |
| −2 | level | 21 |
| 2 | level | −11 |
| 5 | edge | 70 |

The largest value is 70, at the right edge. The smallest is −11, at 2. The hilltop at −2 is the highest place in its neighbourhood, and on this range it is worth nothing. Now shorten the range to $$[-3, 3]$$. The edge gives f(3) = −4, and the maximum is 21, at the hilltop. Nothing about the function has changed. The question has. Without its range, "what is the best x?" is not yet a question.

A corner joins the list in the same way. For $$\lvert x^2 - 4 \rvert$$ on $$[-3, 3]$$ the corners are at −2 and 2, where the inside changes its sign. Between them the function is $$4 - x^2$$, which is level at 0. So there are five candidates: the edges with the value 5, the corners with 0, and the level place with 4. The largest value is 5, taken twice, and the smallest is 0, also taken twice. A maximum may have more than one place.

Three things go wrong with lists, and all three are quiet.

- **A suspect who was never there.** Solutions of f′ = 0 that lie outside the range are struck off. Proper pipe foam has 0.035 in the place where the rubber has 0.15, and then the level place is at r = 3.5 millimetres. That is inside the copper. For foam there is no critical point in the range, the loss falls from the first millimetre on, and 10 millimetres of it bring a metre of pipe from 15.7 down to 8.3 watts.
- **A suspect who was let go.** Whoever solves $$x^3 = 4x$$ by dividing by x loses the solution 0. Bring everything to one side and factor.
- **A suspect whom nobody mentioned.** The equation f′ = 0 says nothing about corners. Before you solve it, go through the formula and look for absolute values, roots, "the larger of" and prices that change at a limit.

### Step 3: Hill, valley or pause

Sometimes a list is not enough. You may want the shape of the whole curve, or the range may have no edges. Then each critical point needs a verdict of its own. There are two tests.

**The first test looks at the slope on both sides.** Take $$g(x) = 3x^5 - 20x^3$$. Its derivative is

$$g'(x) = 15x^4 - 60x^2 = 15x^2\,(x^2 - 4)$$

so the critical points are −2, 0 and 2. They cut the line into four stretches. Inside a stretch the slope cannot change its sign, because a continuous derivative would have to pass through 0 to do so. One test value in each stretch is enough.

| stretch | test at | sign of g′ | g |
| --- | --- | --- | --- |
| below −2 | −3 | + | rises |
| −2 to 0 | −1 | − | falls |
| 0 to 2 | 1 | − | falls |
| above 2 | 3 | + | rises |

Read down the signs. At −2 they change from + to −: up and then down, a hilltop, with g(−2) = 64. At 2 they change from − to +: a valley, with g(2) = −64. At 0 they do not change. The curve falls, becomes level for an instant and goes on falling. That is a pause and no extremum at all.

> **The sign test.** f is continuous at a critical point c. If f′ changes from + to − there, f(c) is a local maximum. If it changes from − to +, a local minimum. If the sign is the same on both sides, neither.

It works at corners too, since it asks only about the two sides.

{% include figure.html name="max-signs" caption="Above, the curve g with its three level places. Below, its derivative. Where the derivative crosses from above to below, g has a hilltop, and where it crosses from below to above, a valley. At 0 the derivative touches the axis and turns back. There g only pauses." %}

**The second test looks at the bend on the spot.** Lesson 9.10 explained it: near a level place the curve looks like the parabola with the same second derivative.

> **The bend test.** Suppose f′(c) = 0. If f″(c) is negative, f(c) is a local maximum. If f″(c) is positive, a local minimum. If f″(c) is 0, the test says nothing.

Here $$g''(x) = 60x^3 - 120x$$. At −2 it is −240, a dome, hence a hilltop. At 2 it is 240, a bowl, hence a valley. At 0 it is 0, and the test is silent. Silent does not mean "pause". The function $$x^4$$ has a second derivative of 0 at its valley floor. After a silence go back to the signs.

Which test should you use?

| situation | use |
| --- | --- |
| closed interval, only the best is wanted | neither: list and compare |
| f′ comes in factors | the sign test |
| f″ is easy at the one place | the bend test |
| a corner | the sign test |
| f″ = 0 | the sign test |

**What neither test can do.** Both of them are short-sighted. They compare a place with its close neighbours. "Local maximum" is all that they ever return, and to get from "local" to "best" takes one more argument. On a closed interval, comparing the list is that argument. Without edges you need the next step.

### Step 4: Ranges without an end

Lesson 8.9 showed that on a range without its ends there may be no best place at all, and it boxed the problem to prove that there is one. With the derivative there is a shorter way, which covers most cases that you will ever meet.

> **The rule of one.** Suppose f is continuous on an interval of any kind and has exactly one critical point c in it. If f(c) is a local maximum, it is the global maximum. If it is a local minimum, it is the global minimum.

The reason fits in a line. Before c the slope never changes its sign, and after c it never does. If c is a hilltop, the function rises all the way up to it and falls all the way after it. So nothing on either side can be as high.

**Kelly's fraction.** This pays a debt of lesson 8.5. A gambler hears results over a wire that is right with the chance q and wrong with the chance p = 1 − q. The stake is a fraction ℓ of the capital, on every bet, at even money. In the long run the capital grows at the rate

$$G(\ell) = q\,\log_2(1 + \ell) + p\,\log_2(1 - \ell)$$

in doublings for each bet, with ℓ from 0 up to but not including 1. The paper found the best ℓ with "a general statement about logarithms", and the lesson had to leave it there. With the derivative of the logarithm it takes three lines:

$$G'(\ell) = \frac{1}{\ln 2}\left(\frac{q}{1 + \ell} - \frac{p}{1 - \ell}\right)$$

This is 0 when $$q\,(1 - \ell) = p\,(1 + \ell)$$, that is, when $$\ell\,(q + p) = q - p$$. Since q + p = 1,

$$\ell = q - p = 2q - 1$$

For q = 0.6 it is 0.2, a fifth, as the paper says. Is it the best? For smaller ℓ the first fraction is larger and the second is smaller, so $$G'$$ is positive. For larger ℓ it is negative. There is one critical point, it is a hilltop, and the rule of one does the rest. The neighbours in the lesson's table agree: 0.02170 at 0.1, 0.02905 at 0.2 and 0.02128 at 0.3.

**When the rule of one does not apply.** With no critical point, or with several, look at what the function does towards the ends that are missing. That means a limit from lesson 8.4. Then compare.

- $$x^3 - 12x$$ on the whole line has a hilltop with the value 16 at −2 and a valley at 2. But the values go to ∞ on the right. There is no largest value, and "local maximum" is the whole truth.
- $$\tfrac{x^2}{1 + x^2}$$ on the whole line has one critical point, the valley at 0. By the rule of one, 0 is the global minimum. Towards both ends the values climb to 1 and never reach it. The supremum is 1, and there is no maximum.
- $$\tfrac{x}{1 + x^2}$$ on the whole line has a hilltop with ½ at 1 and a valley with −½ at −1. Towards both ends the values go to 0. That lies between the two, so ½ is the maximum and −½ the minimum.

{% include figure.html name="max-open" caption="Three functions on the whole line. The first has a hilltop, but its right end goes higher than any hill. The second approaches 1 and never gets there, so it has a smallest value and no largest. The third falls back to 0 at both ends, and its hilltop and its valley are the global extrema." %}

> **For an end that is missing, use the limit in place of the value.** If a limit is better than every candidate, there is no best place. If the best candidate is at least as good as every limit, it is the best place. (This is for a function that is continuous on its range and has a limit, a number or ±∞, at each missing end. The two sides of a break count as missing ends.)

### Step 5: A best place at the edge

A cheese maker ripens cheese in a rented cellar. With x tonnes in it, the year's profit in thousands of dollars is

$$P(x) = 90x - 5x^2$$

The more cheese, the more has to be sold at a poor price, and so the curve bends down. Its hilltop is where 90 − 10x = 0, at 9 tonnes. But the cellar holds 6. On $$[0, 6]$$ there is no critical point at all. The candidates are the edges, P(0) = 0 and P(6) = 360, and the best place is 6: a full cellar.

At that place the derivative is not 0. It is

$$P'(6) = 90 - 60 = 30$$

and this number is worth a look. It is what one more tonne of space would bring, to first order: 30 thousand dollars a year. A neighbour offers shelves for one more tonne, for 20 thousand a year. That is a good offer. (To the dollar: P(7) − P(6) = 385 − 360 = 25 thousand. The slope has fallen to 20 on the way, and 25 is the average.) For a second tonne at the same price the cheese maker should say no. From 7 to 8 the profit grows by 15.

> **At an edge the size of the derivative is the price of the limit.** It says how fast the best value would grow if the limit gave way.

People who plan with computers call it the **shadow price**, and they read it off before anything else, because it says which limit is worth fighting. A limit with a price of 0 is not holding anybody back.

The sign tells you whether an edge can be the best place at all. If the slope at the right edge were negative, stepping back would be an improvement.

| the largest value is at | then the slope there is |
| --- | --- |
| a level place inside | 0 |
| the left edge | 0 or negative |
| the right edge | 0 or positive |

For the smallest value, exchange "positive" and "negative" in the table. These lines say what must be so, as in Step 1. They do not prove that the edge is the best.

**Kelly once more.** Let the wire be right only 45 times in 100. The formula gives ℓ = 0.90 − 1 = −0.1, a stake below nothing, which lies outside the range. On 0 ≤ ℓ < 1 there is no critical point. At the left edge the slope is $$\tfrac{q - p}{\ln 2} = -\tfrac{0.1}{\ln 2}$$, which is negative, and from there on it only gets lower. So G falls all the way, and the best stake is 0. The calculation says what common sense says about a bet that is against you, and it says so by the sign at the edge. (May the gambler also bet on the opposite of the message? Then the range goes from −1 to 1, and −0.1 has a meaning: a tenth on the other side. A wire that is wrong more often than right is worth as much as one that is right just as often. Again it is the range that decides what the question is.)

{% include figure.html name="max-edge" caption="Left: the cheese maker's profit. The hilltop at 9 tonnes is out of reach, the cellar ends at 6, and there the curve is still climbing at 30 thousand dollars a tonne. Right: Kelly's growth rate for a wire that is right 45 times in 100. It falls from the start, so the best stake is the left edge, 0." %}

{% include viz.html type="function-plot" family="best" caption="Choose one of five curves and move the two edges of the range. The candidates are marked on the curve: level places, corners and edges. The largest and the smallest value on the range carry their names. Move an edge slowly, and watch the best place jump from one candidate to another, or refuse to." %}

### Step 6: Keep the place, change the function

The best place of f is often easier to find for another function that has the same best place. Which functions are those? The best place depends only on the *order* of the values: this one is higher than that one. Whatever keeps the order keeps the place.

| instead of f, use | the best place |
| --- | --- |
| f + c, or c · f with c > 0 | stays |
| ln f, if f > 0 | stays |
| f², if f ≥ 0 | stays |
| −f, or 1/f if f > 0 | largest and smallest change roles |

Three uses pay for the table.

**Products: take the logarithm.** Where is $$x^2(30 - x)^3$$ largest for x between 0 and 30? The product rule gives a formula that has to be factored. The logarithm is $$2\ln x + 3\ln(30 - x)$$, and its derivative is

$$\frac{2}{x} - \frac{3}{30 - x}$$

It is 0 when 60 − 2x = 3x, at x = 12. The derivative of the logarithm falls from ∞ to −∞, so it is a hilltop, and the only one. See what happened: 30 was split into 12 and 18, in the ratio 2 to 3, the ratio of the exponents. That holds for every product of two positive powers whose bases have a fixed sum, and it is worth remembering. Products of many chances, as in lesson 9.6, are maximised in this way too.

**Roots: take the square.** Lesson 9.5 found the lowest place of $$\sqrt{x^2 - 4x + 13}$$ from the bracket alone. Distances are never negative, so the shortest distance is where its square is smallest, and no root is left to differentiate.

**Fractions: turn them over.** The friend's formula was 314 divided by a sum W of two obstacles. The loss is largest where W is smallest, and

$$W'(r) = \frac{1}{0.15\,r} - \frac{100}{r^2}$$

is 0 at r = 15. That is one line where the quotient rule needs five. And with W in hand one is less likely to forget which way round it is: W is the obstacle. W has a *valley* at 15.

Two warnings. The conditions in the table are not decoration. The function x has its smallest value on $$[-3, 2]$$ at −3, and x² has its largest there. And only the *place* is kept. The largest value of ln f is the logarithm of the largest value of f. The bend at the top changes too. And there is no such table for sums: the best place of f + g is in general neither that of f nor that of g.

### Step 7: What does it cost to miss?

You have the best place. Nobody will hit it exactly. An oven is 5 degrees off, a dose comes in whole tablets, a gambler would rather be careful. How much is lost?

Near a level hilltop the curve is a parabola, and the parabola has no first-order term:

$$f(c + h) \approx f(c) - \tfrac12\,\lvert f''(c) \rvert\,h^2$$

The loss grows with the *square* of the miss. Half the miss costs a quarter. (If f″(c) is 0 as well, as for x⁴, the place is flatter still, and a small miss costs even less.) At a corner or at an edge with a slope, the loss is the slope times the miss. Half the miss costs half.

| miss | level top | corner or edge |
| --- | --- | --- |
| 1 | 1 | 1 |
| 2 | 4 | 2 |
| ½ | ¼ | ½ |
| 1/10 | 1/100 | 1/10 |

(The table gives the loss, with the loss for a miss of 1 as the unit in each column.)

**Half the stake, three quarters of the growth.** Take Kelly's q = 0.6 again. The second derivative at 0.2 is

$$\begin{aligned} G''(0.2) &= -\frac{1}{\ln 2}\left(\frac{0.6}{1.2^2} + \frac{0.4}{0.8^2}\right) \\[4pt] &= -\frac{1.0417}{0.6931} = -1.503 \end{aligned}$$

A gambler who stakes a tenth and not a fifth misses by 0.1. The parabola says that this costs ½ · 1.503 · 0.01 = 0.0075, a quarter of the best growth of 0.02905. The true value at 0.1 is 0.02170, which is 75 per cent of it. So the careful gambler gives up a quarter of the growth and about halves every swing of the capital. On the other side the same distance, a stake of 0.3, also costs about a quarter, and the swings are half as large again. Of two misses that cost the same, one may still be much better than the other. And twice the miss, a stake of 0.4, costs four times as much: all of the growth, and a little more.

**The value is known well, and the place is known badly.** A maker of furniture tests a glue that sets under heat. Suppose the strength is

$$S(T) = 40 - 0.01\,(T - 150)^2$$

newtons per square millimetre, at a temperature of T degrees, and that a test can be off by 0.25. Then every temperature from 145 to 155 degrees looks as good as the best, because $$0.01 \cdot 5^2 = 0.25$$. The best strength is known to better than 1 per cent and the best temperature only to 5 degrees. Two reports that give 146 and 153 degrees do not contradict each other. And it is a poor plan to look for the top by testing close to it, where all the values are alike. Test well away on both sides, and let the parabola tell you where its top is. With the strengths 36.3, 40.2 and 35.9 at 130, 150 and 170 degrees, the slope and the second derivative at 150 are

$$\begin{aligned} S' &\approx \frac{35.9 - 36.3}{40} = -0.01 \\[4pt] S'' &\approx \frac{36.3 - 2 \cdot 40.2 + 35.9}{20^2} = -0.0205 \end{aligned}$$

and by lesson 9.10 the top is $$-\tfrac{S'}{S''} = -0.5$$ degrees away, at 149.5.

{% include figure.html name="max-flat" caption="Two peaks of the same height, with the same strip below the top. On the level top a wide range of places is good enough. At the corner only a narrow one is. The level top forgives, and for the same reason it does not tell you exactly where it is." %}

### Step 8: Where the method stops

- **Whole numbers.** Eggs, lorries and servers come in whole numbers, and there the derivative finds a place that you cannot use. Work out the value at both whole neighbours. Do not just round. The function $$x^2 e^{-x/1.24}$$ has its top at 2.48. Its value at 2 is 0.797 and at 3 it is 0.801, so 3 is better, though 2.48 rounds to 2.
- **An equation that will not be solved.** f′ = 0 may have no solution that you can write down. Then bracket it as in lesson 8.7, where the sign of f′ changes. Example 3 does, and lesson 9.16 is quicker.
- **More than one hill.** A search that follows the slope uphill ends on the hill on whose side it started. It cannot see the other one. Example 3 shows a machine that loses three tenths of its harvest in this way.
- **The best of many tests.** Ten equally good products are tested, and each result has an error of about ±1. On average the winner's result is about 1.5 too high, because a lucky error is what made it the winner. Test the winner again before you print the number.
- **The best place of the model.** The calculation finds the best place of a formula. A formula that was fitted between 5 and 10 has a maximum at 40 only on paper. A best place far from all the data is a reason to go and measure there.
- **Two inputs or more.** With two inputs a place can be level and be a hilltop in one direction and a valley in the other. The rule of one fails as well. Stage 13 starts there.

## Where the formula comes from

Everything in the steps rests on five short arguments.

**At a smooth top the derivative is 0.** Let f(c) be a local maximum at a place c inside the range, and suppose f′(c) exists. For every small h, f(c + h) is at most f(c), so the top of the fraction

$$\frac{f(c + h) - f(c)}{h}$$

is 0 or negative. For positive h the fraction is 0 or negative, and a limit of such numbers is 0 or negative. For negative h the fraction is 0 or positive, and so is its limit. But the derivative exists, so the two limits are the same number. It is not positive and it is not negative. It is 0. For a local minimum exchange the words. Pierre de Fermat found maxima in this way in the 1630s, before there was a word for "derivative", and the statement is called **Fermat's theorem**.

See what each condition is for. "Inside" gives you both signs of h. "f′(c) exists" makes the two limits agree. Without the first you have an edge and without the second a corner. Those are exactly the other two kinds of candidates.

**At an edge only half of the argument is left.** At a right edge b there are only negative steps. For the largest value the one-sided slope there comes out as 0 or positive, and nothing pushes it to 0. At a left edge it is 0 or negative. This is the table of Step 5.

**The sign test and the rule of one.** Both use the sentence that lesson 9.2 borrowed and lesson 9.14 will prove: where the derivative is positive on an interval, the function rises, and where it is negative, the function falls. If f′ is positive just before c and negative just after it, then f rises up to c and falls after it, and f(c) is the largest value nearby. That is the sign test. It needs f to be continuous at c, so that the value at c joins on to both sides, but it does not need f′(c).

For the rule of one, let c be the only critical point of f on an interval. To the left of c the derivative exists everywhere and is never 0. Then it has the same sign throughout. (If f′ is continuous, this is the intermediate value theorem. Problem 13 shows that it is true for every derivative, continuous or not.) The same holds to the right of c. If c is a local maximum, the only possible signs are + before it and − after it. So f rises on everything to the left and falls on everything to the right, up to the ends of the interval, however far away they are.

**The bend test.** Suppose f′(c) = 0 and f″(c) is negative. By definition

$$f''(c) = \lim_{x \to c} \frac{f'(x) - f'(c)}{x - c} = \lim_{x \to c} \frac{f'(x)}{x - c}$$

A limit that is negative forces the fraction to be negative for every x close enough to c. So near c, f′(x) and x − c have opposite signs. Before c the difference x − c is negative and f′ is positive. After c it is the other way round. That is the change from + to −, and the sign test finishes the proof. If the limit is 0, the fraction may have any sign it likes, and the test has nothing to go on.

**Rising functions keep the place.** Let R be a function that rises: whenever u < v, then R(u) < R(v). If f(c) ≥ f(x) for every x, then R(f(c)) ≥ R(f(x)) for every x. And if f(c) is beaten at some x, so is R(f(c)). So f and R(f) have the same best places. No derivative occurs in this, and it holds on any range. For R = ln the chain rule shows the same thing from the other side: $$(\ln f)' = \tfrac{f'}{f}$$ is 0 where f′ is 0, and has the same sign as f′ everywhere.

**Rebuild, do not memorise.** Picture yourself on the curve, and ask whether a small step helps. If the ground slopes, it does, so the best place is level, or a corner, or an edge. That is the whole theory of candidates. For the tests, picture walking over a hill: first up, then down. For the edge, picture leaning against a wall: the push you feel is the price of the wall. And for the loss near the top, remember that at a level place there is no first-order term, so whatever is left must be a square.

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Upstream on one battery

A canoe has a small electric motor. The river flows at 1.2 metres a second, and the camp is 4 kilometres upstream. To move through the *water* at v metres a second the motor draws

$$20\,v^3$$

watts from the battery, which holds 240 watt-hours. "The battery is small, so go slowly," says one of the two people on board.

**Asked.** (a) At which speed does the trip take the least energy, and is the battery large enough? (b) What happens if they "go slowly" at 1.4? (c) The camp closes its gate in 80 minutes. Which speed now? (d) What is the best speed for the way back down? (e) How exactly must the speed be kept?

**Plan.** First a formula. Against the current the canoe moves over the *ground* at v − 1.2, so a metre of the way takes $$\tfrac{1}{v - 1.2}$$ seconds, and the energy for a metre is power times time:

$$E(v) = \frac{20\,v^3}{v - 1.2} \qquad \text{for } v > 1.2$$

in joules. The range has no edges: at the left the end is missing, and to the right it goes on for ever. So for (a), find the critical points and use the rule of one. In (c) the gate gives the range an edge. In (d) the current changes its sign. For (e), work out some neighbours.

**Work.** (a) The quotient rule, with the common factor taken out at once:

$$\begin{aligned} E'(v) &= 20 \cdot \frac{3v^2\,(v - 1.2) - v^3}{(v - 1.2)^2} \\[4pt] &= \frac{20\,v^2\,(2v - 3.6)}{(v - 1.2)^2} \end{aligned}$$

The bottom is positive and so is v². The sign is the sign of 2v − 3.6: negative below 1.8 and positive above it. There is one critical point, v = 1.8, and it is a valley. By the rule of one it is the global minimum. There

$$E(1.8) = \frac{20 \cdot 5.832}{0.6} = 194.4$$

joules for a metre. The 4,000 metres take 777,600 joules, and since a watt-hour is 3,600 joules, that is 216 watt-hours. The battery is large enough, with 24 watt-hours to spare. The canoe creeps over the ground at 0.6 metres a second and needs 6,667 seconds, or 1 hour and 51 minutes.

(b) At 1.4 the canoe gains only 0.2 metres in a second:

$$E(1.4) = \frac{20 \cdot 2.744}{0.2} = 274.4$$

joules a metre, which makes 305 watt-hours for the trip. The battery is empty after 240, about 850 metres short of the camp. The motor draws less than half of the power, and it draws it for three times as long, because most of the speed is spent on standing still against the river. "Slow saves energy" is true on a lake.

(c) Eighty minutes are 4,800 seconds, so the speed over the ground must be at least $$\tfrac{4000}{4800} = 0.8333$$ and v at least 2.0333. The range is now $$v \ge 2.0333$$, with an edge. The critical point 1.8 is outside it. On the whole range $$E'$$ is positive, so the smallest value is at the left edge:

$$E(2.0333) = \frac{20 \cdot 8.406}{0.8333} = 201.8$$

joules a metre, 224 watt-hours in all. They should go just fast enough for the gate and no faster. The price of being in time is 8 watt-hours, and the battery can pay it.

(d) Downstream the current helps, and the formula is

$$E(v) = \frac{20\,v^3}{v + 1.2} \qquad \text{for } v \ge 0$$

with the derivative $$\tfrac{20\,v^2\,(2v + 3.6)}{(v + 1.2)^2}$$. The bracket is 0 at −1.8, which is outside the range. For v > 0 the derivative is positive. The smallest value is at the edge, v = 0, and it is 0: switch the motor off and drift. That takes $$\tfrac{4000}{1.2} = 3333$$ seconds, 56 minutes. Whoever had learned only "set the derivative to zero" would have found −1.8 and nothing else, or v = 0 by accident, because of the factor v².

{% include figure.html name="max-canoe" caption="The energy for a metre of the way, against the speed through the water. Upstream, the curve has a valley at 1.8 metres a second and a wall at 1.2, where the canoe stands still. With the gate, only speeds from 2.03 on are allowed, and the best of them is the edge. Downstream, the curve climbs from 0, and the best speed is no speed." %}

(e) Ten per cent too slow is 1.62, and ten per cent too fast is 1.98.

| v | E(v) | more than the best by |
| --- | --- | --- |
| 1.62 | 202.5 | 4.1 % |
| 1.80 | 194.4 | |
| 1.98 | 199.0 | 2.4 % |

A miss of 10 per cent costs 2 to 4 per cent. The bottom is level, so it forgives. But it does not forgive both sides equally. On the slow side the wall at 1.2 is near. In doubt, go a little faster than 1.8 and not a little slower.

**Close.** *Does the result make sense?* The best speed is 1.8 = 1.5 · 1.2. Do the calculation with a letter u for the current, and the bracket becomes 2v − 3u. So the best speed through the water is one and a half times the current, whatever the motor, the canoe and the distance are, as long as the power grows with the cube of the speed. Salmon that swim up a river have the same choice to make.

*What to take along.* One formula gave a level place in (a), an edge in (c) and another edge in (d). What changed was the range or a sign. Always write down the range before you differentiate.

**Answer:** (a) At 1.8 metres a second through the water, with 216 of the 240 watt-hours. (b) The trip would take 305 watt-hours, and the canoe would stop 850 metres short of the camp. (c) At 2.03, the slowest speed that is in time, with 224 watt-hours. (d) Drift: the best speed is the edge v = 0. (e) Ten per cent either way costs 2 to 4 per cent, and too slow costs more than too fast.

### Example 2: Your move. How long should the shop stay open?

A shop mends shoes and cuts keys. From its books the owner has found that a day of x opening hours brings in

$$R(x) = 126x - 4.5x^2$$

dollars after materials: the first hours are busy and each further hour brings less. The assistant costs 45 dollars an hour for the first 8 hours and 72 dollars for every hour after that. The shop may open for up to 14 hours.

**Asked.** (a) Write the day's profit P(x) as a function in two pieces, and check that it has no jump. (b) Find all candidates. (c) Which number of hours is best? (d) The assistant asks for more. By how much can each of the two wages change before the best number of hours changes? (e) What does an hour too many or too few cost, and how does that differ from a level top?

**Plan.** Work out each piece, differentiate each piece, and then ask of every solution whether it lies in the piece that it came from. Do each part before you open it.

<details class="check" markdown="1">
<summary>Part (a): the profit in two pieces</summary>

Up to 8 hours the wage is 45x:

$$\begin{aligned} P(x) &= 126x - 4.5x^2 - 45x \\[4pt] &= 81x - 4.5x^2 \end{aligned}$$

After 8 hours the wage is 8 · 45 = 360 for the first eight hours and 72 (x − 8) for the rest:

$$\begin{aligned} P(x) &= 126x - 4.5x^2 - 360 - 72\,(x - 8) \\[4pt] &= 54x - 4.5x^2 + 216 \end{aligned}$$

At x = 8 the first piece gives 648 − 288 = 360 and the second 432 − 288 + 216 = 360. They meet, so P is continuous on $$[0, 14]$$, and a largest value exists.

</details>

<details class="check" markdown="1">
<summary>Part (b): the candidates</summary>

*First piece.* P′(x) = 81 − 9x, which is 0 at x = 9. But the first piece ends at 8. At 9 hours this formula is not in force. Strike it off.

*Second piece.* P′(x) = 54 − 9x, which is 0 at x = 6. But the second piece begins at 8. Strike it off too.

*The joint.* From the left the slope at 8 is 81 − 72 = 9, and from the right it is 54 − 72 = −18. They differ, so there is a corner at 8 and no derivative. That is a critical point.

*The edges:* 0 and 14.

The candidates are 0, 8 and 14.

</details>

<details class="check" markdown="1">
<summary>Part (c): the best number of hours</summary>

P(0) = 0, P(8) = 360, and P(14) = 756 − 882 + 216 = 90. The best is 8 hours, with 360 dollars a day.

An owner who only solves P′ = 0 finds 9 and 6. It is worse than that: the first formula at 9 promises 364.50 dollars, and the second formula at 6 promises 378. Both look better than 360. Neither is real. At 9 hours the overtime formula is in force, and it gives 486 − 364.5 + 216 = 337.50. At 6 hours the normal wage is in force, and it gives 486 − 162 = 324.

{% include figure.html name="max-shop" caption="The profit of a day against the opening hours, drawn thick. Each of the two formulas is also drawn thin, beyond the piece where it holds. Both thin curves have their hilltops where they are not in force. The real curve has its top at the corner, at 8 hours." %}

*How to notice:* write the range of a piece beside the piece, and test every solution against it before you put it on the list.

</details>

<details class="check" markdown="1">
<summary>Part (d): how firmly the 8 hours stand</summary>

What does the hour around x = 8 bring in? R′(8) = 126 − 72 = 54 dollars an hour. The corner is the best place as long as the slope before it is positive and the slope after it is negative:

$$\text{normal wage} < 54 < \text{overtime wage}$$

So the normal wage can rise from 45 to 54 and the overtime wage can fall from 72 to 54, and the best number of hours stays at 8 throughout. In the other two directions there is no limit: a dearer overtime hour or a cheaper normal hour only makes the corner sharper. Only the profit moves.

Now you know why so many shops, offices and workshops work exactly up to the limit at which overtime begins, whatever they sell. A best place that sits on a corner is sticky. Small changes of prices and wages push a level top to and fro, and they leave a corner where it is.

If trade gets better, so that R(x) = 144x − 4.5x², the hour around 8 brings in 72 dollars, just the overtime wage. Any better than that, and it pays to stay open longer.

</details>

<details class="check" markdown="1">
<summary>Part (e): the cost of a miss</summary>

P(7) = 567 − 220.5 = 346.50, which is 13.50 less than the best. P(9) = 337.50, which is 22.50 less. For half an hour, P(7.5) = 607.5 − 253.125 = 354.375, which is 5.625 less, and P(8.5) = 459 − 325.125 + 216 = 349.875, which is 10.125 less.

Halve the miss, and the loss falls to somewhat less than half: from 13.50 to 5.63 and from 22.50 to 10.13. At a level top it would fall to a quarter. For small misses the loss is the slope times the miss, 9 dollars an hour on the short side and 18 on the long side, plus the small square term 4.5h². This top does not forgive as a level one does. But the owner knows its place exactly, and can hit it exactly with a clock.

</details>

**Close.** Here the derivative was 0 nowhere. The calculation still needed derivatives: to show that both level places were phantoms, to see that the joint is a corner, and to find out how far the wages can move. A price that changes at a limit makes a corner. So look for best places at the limits of tariffs, tax bands, free postage and speed bonuses, and expect to find a crowd of people there.

**Answer:** (a) $$81x - 4.5x^2$$ up to 8 hours and $$54x - 4.5x^2 + 216$$ after that, both 360 at 8. (b) 0, 8 and 14. The solutions 9 and 6 of P′ = 0 lie outside their pieces. (c) 8 hours, for 360 dollars. (d) The normal wage may rise to 54 and the overtime wage may fall to 54. (e) An hour short costs 13.50 and an hour long 22.50 dollars. Half an hour costs a little less than half of that, and not a quarter.

### Example 3: Off the usual path. The chimney's shadow

Two solar panels on a roof are connected one behind the other. A small box between the panels and the house sets the voltage V at which they work. The power that arrives is the voltage times the current, P = V · I. The current depends on the voltage, and it breaks down when the voltage gets too high. The box therefore hunts for the best voltage all day: it raises the voltage a little, looks whether the power has grown, and goes on in the same direction or turns round.

In the afternoon the shadow of the chimney falls on one of the panels. In full sun a panel can deliver 9 amperes, and the shaded one can deliver 3. An electronic bypass lets the current of the sunny panel flow around the shaded one. With a model that is good enough for this purpose, the current is

$$\begin{aligned} I &= 9 - e^{V - 16} &&\text{(sunny panel alone)} \\[4pt] I &= 3 - e^{V - 34} &&\text{(both panels)} \end{aligned}$$

whichever of the two is larger. The box starts, as such boxes do, from the high end, where the current is 0. It climbs, settles at 31.6 volts and reports 92 watts.

**Asked.** (a) Is 31.6 volts the best voltage? (b) How much is lost, if anything? (c) When would the box be right? (d) How can such a loss be found and avoided?

**The wrong turn.** *"I check the box. For V near 31.6 the power is $$P = V\,(3 - e^{V - 34})$$. The derivative is $$P' = 3 - (1 + V)\,e^{V - 34}$$, and at 31.61 volts it is 0. The second derivative is $$-(2 + V)\,e^{V - 34}$$, which is negative. The derivative is zero and the bend is a dome, so this is the maximum. The box works."*

Every line of this is right except for one word. It should be "*a* maximum". The bend test is short-sighted, and so is the box.

**The right way.** (a) Make the full list. The range runs from V = 0 to the voltage at which the current of both panels is 0: $$e^{V - 34} = 3$$, V = 34 + ln 3 = 35.10. At both edges the power is 0.

*The joint.* The two formulas give the same current where $$9 - e^{V - 16} = 3 - e^{V - 34}$$. The last term is tiny there, about 10⁻⁷, so $$e^{V - 16} = 6$$ and V = 16 + ln 6 = 17.79 volts. The power is 3 · 17.79 = 53.4 watts. To the left of the joint the current is collapsing and the power falls steeply. To the right the current stays at 3 and the power grows by 3 watts for each volt. Down and then up: the joint is a corner, and it is a valley.

*The sunny panel alone.* $$P = V\,(9 - e^{V - 16})$$ gives $$P' = 9 - (1 + V)\,e^{V - 16}$$. Set it to 0 and take logarithms:

$$V + \ln(1 + V) = 16 + \ln 9 = 18.197$$

This cannot be solved for V with a formula. Write it as V = 18.197 − ln(1 + V) and put in a guess, as in lesson 9.8. From V = 16 you get 15.364, then 15.402, then 15.400, and there it stays. The power at 15.40 volts is

$$15.4 \cdot (9 - e^{-0.6}) = 15.4 \cdot 8.4512 = 130.1$$

watts.

*Both panels.* In the same way V + ln(1 + V) = 34 + ln 3 = 35.099 gives V = 31.61, with 91.9 watts.

| V | why | P, watts |
| --- | --- | --- |
| 0 | edge | 0 |
| 15.40 | level | 130.1 |
| 17.79 | corner | 53.4 |
| 31.61 | level | 91.9 |
| 35.10 | edge | 0 |

The best voltage is 15.40. The box sits on the wrong hill.

{% include figure.html name="max-solar" caption="The power of the two panels against the voltage, with the chimney's shadow on one of them. There are two hills with a corner between them. The box starts at the right end, climbs to the nearest hilltop and stays. The higher hill is on the other side of the valley." %}

(b) It delivers 91.9 watts out of 130.1. That is 38 watts less, or 29 per cent, for as long as the shadow lasts. And nothing looks wrong. The box is stable, it reports a maximum, and if you push it a little to either side, the power falls.

*How to notice:* ask what the answer depends on. The box's answer depends on where it started. A global maximum cannot do that. Start the search again from the other end, or from a few places spread over the range, and compare.

(c) The height of the right hill depends on the shade. With 4 amperes from the shaded panel it is 123.7 watts, with 4.2 it is 130.1, and with 5 it is 155.7. So in light shade, from 4.2 amperes on, the right hill is the higher one, and the box is right. In deep shade it is wrong. The same box, the same rule and the same roof: right in the morning and wrong in the afternoon.

(d) Every few minutes, run the voltage once through the whole range, note the best place, and climb from there. The sweep costs a second or two of power. Many real devices do this, under names such as "global scan". In the language of this lesson: a sweep to find the right hill, and the slope to find its top.

**Close.** The mistake was not in the calculus. A search that improves step by step, a test with a second derivative and a person who tries small changes all have the same horizon. They find the best place *among the neighbours*. The training of a neural network is such a search, and so is a business that changes its prices by 1 per cent at a time. To know that you are on the highest hill you need a reason from outside: a full list of candidates, the rule of one, or a look at the whole range.

**Answer:** (a) No. It is a local maximum. The best voltage is 15.40 volts with 130.1 watts. (b) 38 watts, or 29 per cent. (c) When the shaded panel still delivers about 4.2 amperes or more. (d) Sweep the whole range from time to time and climb from the best place found. Suspect a local maximum whenever the answer depends on the start.

## What people get wrong

- **"The derivative is 0 there, so it is the best place."** It is a candidate. It may be the worst place, or a pause. *How to notice:* work out the value a little to the left and a little to the right. Two extra numbers would have saved the owner of the pipe an afternoon and a heating bill.
- **"The derivative is not 0 at the edge, so the edge cannot be the best."** An edge needs no level tangent. *How to notice:* if your list of candidates has no edges and no reason why there are none, it is not finished.
- **"The second derivative is negative, so this is the maximum."** It is a local maximum. *How to notice:* ask what you know about places far away. If the answer is "nothing", the word "the" is not earned yet.
- **"The second derivative is 0, so it is neither."** The test is silent. x⁴ has a valley there. *How to notice:* "neither" is a claim about both sides, and the bend test never looked at them. Use the signs.
- **"Solve f′ = 0 for each formula and take the better one."** A formula that is given in pieces has a range for every piece. *How to notice:* put each solution back into the condition of its own piece. In Example 2 none survived.
- **"The maximum is at 22.5."** Is that a place or a value? *How to notice:* attach the unit. Millimetres of rubber are a place, and watts are a value.
- **"The best average is where the best total is."** The profit for each unit and the profit have their hilltops at different places. *How to notice:* say aloud what is being divided by what, and ask which of the two you are paid for.
- **"We found the best setting, so set it to four decimals."** Near a level top the setting hardly matters, and the data cannot fix it anyway. *How to notice:* work out what a miss of 5 per cent costs before you buy a better instrument.
- **"Our optimiser says it has converged."** It has stopped where no small step helps. *How to notice:* start it somewhere else. If two starts end at two different heights, at least one of them is not the best.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Find all critical points, and say for each whether it is a hilltop, a valley or a pause. Give the values.

- (a) $$x^3 - 27x$$
- (b) $$x^4 - 8x^2$$
- (c) $$x^2 e^{-x}$$
- (d) $$x + 2\cos x$$ for x between 0 and 2π
- (e) $$(x - 3)^5$$
- (f) $$x^{2/3}\,(5 - x)$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 3x² − 27 = 3(x − 3)(x + 3). The signs are +, −, +. Hilltop at −3 with the value 54, valley at 3 with −54.

(b) 4x³ − 16x = 4x(x − 2)(x + 2), with the signs −, +, −, +. Valleys at −2 and 2, both with −16, and a hilltop at 0 with 0.

(c) The product rule gives $$(2x - x^2)\,e^{-x} = x\,(2 - x)\,e^{-x}$$, with the signs −, +, −. Valley at 0 with 0, and hilltop at 2 with $$4e^{-2} = 0.541$$.

(d) 1 − 2 sin x is 0 where sin x = ½, at $$\tfrac{\pi}{6}$$ and $$\tfrac{5\pi}{6}$$. The second derivative is −2 cos x. At $$\tfrac{\pi}{6}$$ it is −1.732, so there is a hilltop, with the value 0.524 + 1.732 = 2.256. At $$\tfrac{5\pi}{6}$$ it is 1.732, a valley, with 2.618 − 1.732 = 0.886.

(e) $$5\,(x - 3)^4$$ is 0 at 3 and positive on both sides. A pause. The second derivative $$20\,(x - 3)^3$$ is 0 there and would have been silent.

(f) Multiply out before you differentiate: $$5x^{2/3} - x^{5/3}$$.

$$\begin{aligned} f' &= \tfrac{10}{3}\,x^{-1/3} - \tfrac53\,x^{2/3} \\[4pt] &= \tfrac53\,x^{-1/3}\,(2 - x) \end{aligned}$$

It is 0 at 2. At 0 it does not exist, and the function does: so 0 is a critical point as well. For negative x the root $$x^{-1/3}$$ is negative and f′ is negative. Between 0 and 2 it is positive, and beyond 2 it is negative. Valley at 0 with the value 0, a sharp one with a vertical direction on both sides, and hilltop at 2 with $$3 \cdot 2^{2/3} = 4.762$$.

**Check.** For (f): f(−0.1) = 1.099 and f(0.1) = 1.056 are both above f(0) = 0. ✓ For (d): the hilltop comes first and is higher than the valley. ✓

**Answer:** (a) Hilltop 54 at −3, valley −54 at 3. (b) Valleys −16 at ±2, hilltop 0 at 0. (c) Valley 0 at 0, hilltop 0.541 at 2. (d) Hilltop 2.256 at π/6, valley 0.886 at 5π/6. (e) A pause at 3. (f) A sharp valley 0 at 0, hilltop 4.762 at 2.

</details>

**2.** Find the largest and the smallest value on the interval, with their places.

- (a) $$x^3 - 3x^2$$ on $$[-1, 3]$$
- (b) $$x - 2\sqrt{x}$$ on $$[0, 9]$$
- (c) $$\lvert x^2 - 5x + 4 \rvert$$ on $$[0, 6]$$
- (d) $$\ln x$$ on $$[1, e^2]$$
- (e) $$\tfrac{1}{x - 2}$$ on $$[0, 3]$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 3x² − 6x = 3x(x − 2): candidates −1, 0, 2, 3 with the values −4, 0, −4, 0. The largest value 0 is taken at 0 and at 3, and the smallest, −4, at −1 and at 2.

(b) $$1 - \tfrac{1}{\sqrt{x}}$$ is 0 at 1. The candidates 0, 1 and 9 have the values 0, −1 and 3. Largest 3 at 9, smallest −1 at 1.

(c) The inside is (x − 1)(x − 4), so there are corners at 1 and 4 with the value 0. The inside is level at 2.5, where the function is 2.25. The edges give 4 at 0 and 10 at 6. Largest 10 at 6, smallest 0 at 1 and 4.

(d) The derivative $$\tfrac1x$$ is never 0. Only the edges are left: smallest 0 at 1, largest 2 at e².

(e) Step 1 of the method fails. The function has a break at 2, inside the interval. The edges give −0.5 and 1, and a quick reader would report them. But at 2.001 the value is 1,000 and at 1.999 it is −1,000. There is no largest and no smallest value.

**Check.** For (c), try one more place, x = 5: the size of 25 − 25 + 4 is 4, below 10. ✓

**Answer:** (a) Largest 0 at 0 and 3, smallest −4 at −1 and 2. (b) Largest 3 at 9, smallest −1 at 1. (c) Largest 10 at 6, smallest 0 at 1 and 4. (d) Largest 2 at e², smallest 0 at 1. (e) Neither exists.

</details>

**3.** The figure shows the *derivative* f′ of a function f that is continuous on $$[-5, 6]$$. It is known that f(−5) = 0.

{% include figure.html name="max-prime" caption="The derivative of f, not f itself. It consists of straight pieces. At −1 it touches the axis from below. At 1 it jumps from −2 to 3." %}

- (a) List the candidates.
- (b) What kind is each critical point?
- (c) Over a stretch, f changes by the average slope times the width. Find f at every candidate, and give its largest and its smallest value on $$[-5, 6]$$.
- (d) What changes in your answers if f(−5) is 10?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) f′ is 0 at −3, −1 and 4. At 1 it jumps, so f has a corner there and no derivative. With the edges: −5, −3, −1, 1, 4 and 6.

(b) At −3 the sign goes from + to −: hilltop. At −1 it is − on both sides: a pause. At 1 it goes from − to +: a valley, with a corner. At 4 it goes from + to −: hilltop.

(c) The pieces are straight, so the average slope of a piece is the mean of its two ends. (From −3 to −1 there are two pieces, both with the average −0.5.)

| stretch | slope | width | change | then f |
| --- | --- | --- | --- | --- |
| −5 to −3 | 1 | 2 | 2 | 2 |
| −3 to −1 | −0.5 | 2 | −1 | 1 |
| −1 to 1 | −1 | 2 | −2 | −1 |
| 1 to 4 | 1.5 | 3 | 4.5 | 3.5 |
| 4 to 6 | −1 | 2 | −2 | 1.5 |

The largest value is 3.5, at 4. The smallest is −1, at the corner.

(d) Every value is 10 larger: the largest is 13.5 and the smallest is 9. The places stay where they were. The derivative knows the places, and it does not know the height.

**Check.** From −3 to −1 the derivative goes down to −1 and back to 0, so its average is −0.5. ✓ The curve must fall all the way from −3 to 1, and the values 2, 1, −1 do. ✓

**Answer:** (a) −5, −3, −1, 1, 4, 6. (b) Hilltop, pause, valley with a corner, hilltop. (c) Largest 3.5 at 4, smallest −1 at 1. (d) The values become 13.5 and 9, and the places stay.

</details>

**4.** For each function and range decide whether there is a largest and a smallest value. If there is, give it with its place. If not, say what happens instead.

- (a) $$x\,e^{-x/2}$$ for x ≥ 0
- (b) $$x + \tfrac9x$$ for x > 0
- (c) $$\ln x - \tfrac x4$$ for x > 0
- (d) $$\tfrac1x$$ for 0 < x ≤ 2
- (e) $$x^4 - 4x$$ for all x
- (f) $$\tfrac{e^x}{1 + e^x}$$ for all x

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The derivative is $$\left(1 - \tfrac x2\right)e^{-x/2}$$. One critical point, 2, a hilltop: largest value $$2e^{-1} = 0.736$$. The edge 0 gives 0, and towards ∞ the values go to 0 from above. The smallest value is 0, at the edge.

(b) $$1 - \tfrac{9}{x^2}$$ is 0 at 3, a valley: smallest value 6. Towards 0 and towards ∞ the values grow beyond every bound, so there is no largest.

(c) $$\tfrac1x - \tfrac14$$ is 0 at 4, a hilltop: largest value ln 4 − 1 = 0.386. Towards 0 the values go to −∞, so there is no smallest.

(d) The derivative is negative on the whole range. The smallest value is ½, at the edge 2. The edge 0 is missing, and towards it the values go to ∞. There is no largest.

(e) $$4x^3 - 4$$ is 0 only at 1, a valley: smallest value −3. No largest.

(f) The derivative $$\tfrac{e^x}{(1 + e^x)^2}$$ is always positive. There is no critical point and no edge, so there is no candidate at all, and neither value exists. The values lie strictly between the infimum 0 and the supremum 1.

**Check.** For (b), lesson 5.10 gives the same without a derivative: the arithmetic mean of x and $$\tfrac9x$$ is at least the geometric mean, which is 3. ✓ For (c), at 1 the value is −0.25 and at 10 it is −0.197, both below 0.386. ✓

**Answer:** (a) Largest 0.736 at 2, smallest 0 at 0. (b) Smallest 6 at 3, no largest. (c) Largest 0.386 at 4, no smallest. (d) Smallest ½ at 2, no largest. (e) Smallest −3 at 1, no largest. (f) Neither: 0 and 1 are approached and not reached.

</details>

**5.** Each of these conclusions is wrong or goes too far. Find the fault, and give the right statement.

- (a) "The derivative of $$x^3 - 3x^2 + 3x$$ is 0 at 1, so there is an extremum at 1."
- (b) "The derivative of $$\tfrac{1}{x^2}$$ is never 0. So on $$[1, 4]$$ there is no largest and no smallest value."
- (c) "The derivative of $$x^{2/3}$$ is never 0. So on $$[-1, 1]$$ the extrema are at the edges, and both are 1."
- (d) "$$x + \tfrac4x$$ has a local maximum of −4 at −2 and a local minimum of 4 at 2. A maximum cannot be lower than a minimum, so there is a slip somewhere."
- (e) "With x units a month the profit is $$60x - 0.5x^2 - 800$$ dollars. The profit for each unit is largest at x = 40, so 40 units bring the largest profit."

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The derivative is 3(x − 1)², which is positive on both sides of 1. It is a pause. In fact the function is $$(x - 1)^3 + 1$$, and it always rises.

(b) The interval is closed and the function is continuous on it, so both values exist. With no critical points they are at the edges: largest 1 at 1, smallest $$\tfrac{1}{16}$$ at 4.

(c) The derivative $$\tfrac23 x^{-1/3}$$ does not exist at 0, and 0 is in the interval. So 0 is a critical point. The value there is 0, and that is the smallest. The largest is 1, at both edges.

(d) There is no slip. Both words are local. The function has a break at 0 and consists of two separate branches, and the hilltop of the left branch lies lower than the valley of the right one. (Where a function is continuous on an interval, a hilltop and the valley next to it do come in the expected order.)

(e) The profit for each unit is $$60 - 0.5x - \tfrac{800}{x}$$. Its derivative $$-0.5 + \tfrac{800}{x^2}$$ is 0 at 40, where it is 20 dollars. The profit there is 800 dollars. But the profit itself has the derivative 60 − x, and it is largest at 60 units, with 1,000 dollars. Between 40 and 60 the average falls and the total still grows. You are paid the total.

**Check.** For (e): 60 · 60 − 0.5 · 3,600 − 800 = 3,600 − 1,800 − 800 = 1,000. ✓ For each unit that is 16.67 dollars, less than 20. ✓

**Answer:** (a) A pause. (b) Largest 1 at 1, smallest 1/16 at 4. (c) Smallest 0 at 0, where there is no derivative, largest 1 at both edges. (d) Local extrema on two branches with a break between them may stand in any order. (e) The profit is largest at 60 units, with 1,000 dollars against 800.

</details>

### In the wild

**6.** A distillery owns a cask of whisky that would sell for

$$V(t) = 2000\,e^{0.4\sqrt{t}}$$

dollars after t more years. The bank pays 4 per cent interest, continuously compounded. So a sum that arrives in t years is worth the factor $$e^{-0.04t}$$ of it today.

- (a) Write the value today, W(t), of a sale after t years, and find the best year with the logarithm of W.
- (b) How do you know that it is the best and not only level?
- (c) What does the cask sell for then, and what is that worth today?
- (d) State the rule in words: how do the growth rate of the cask and that of the bank compare at the best moment, before it and after it?
- (e) What does it cost to sell nine years too early?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$W(t) = 2000\,e^{0.4\sqrt{t} - 0.04t}$$. The logarithm is $$\ln 2000 + 0.4\sqrt{t} - 0.04t$$, with the derivative

$$\frac{0.2}{\sqrt{t}} - 0.04$$

This is 0 when $$\sqrt{t} = 5$$, so after 25 years.

(b) $$\tfrac{0.2}{\sqrt{t}}$$ falls as t grows. So the derivative is positive before 25 and negative after it. One critical point, a hilltop, and the rule of one.

(c) V(25) = 2000e² = 14,778 dollars. Today that is worth 2000e = 5,437 dollars.

(d) $$\tfrac{0.2}{\sqrt{t}}$$ is the growth rate of the cask, by lesson 9.6: (ln V)′ = V′/V. Before 25 years the cask grows faster than 4 per cent a year, so it is better than the bank. After that it grows more slowly, and the money would do better in the bank. Sell when the two growth rates are equal. How much the cask is worth does not come into it.

(e) W(16) is $$2000\,e^{1.6 - 0.64} = 2000\,e^{0.96} = 5223$$ dollars. That is 214 dollars, or 3.9 per cent, less than the best. A top that is level in the logarithm is level in the value.

**Check.** Growth rate at 25: 0.2 ÷ 5 = 0.04. ✓ With interest at 5 per cent the best year would be when $$\sqrt{t} = 4$$, after 16 years: dearer money means less patience. ✓

**Answer:** (a) After 25 years. (b) The derivative of the logarithm changes from + to − there and nowhere else. (c) 14,778 dollars, worth 5,437 today. (d) Wait as long as the cask grows faster than the bank, and sell when the rates are equal. (e) 3.9 per cent.

</details>

**7.** Five farms lie along a straight road, at 0, 1, 2, 6 and 11 kilometres. Something is to be built on the road at x.

- (a) A letterbox: the *sum of the distances* to the farms should be smallest. Find the slope of that sum between the farms, and from it the best place.
- (b) A power line from each farm to one pylon at x costs money in proportion to the *square* of the distance. Where should the pylon stand?
- (c) A defibrillator: the *longest* of the five distances should be smallest. Where should it hang?
- (d) The farm at 11 is given up, and a new one is built at 31. Which of the three places change, and to what?
- (e) What happens in (a) if the farm at 2 is given up and only 0, 1, 6 and 11 are left?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The distance to a farm at a is $$\lvert x - a\rvert$$. Its slope is 1 to the right of the farm and −1 to the left. So the slope of the sum is the number of farms on the left minus the number on the right:

| between | left | right | slope |
| --- | --- | --- | --- |
| 0 and 1 | 1 | 4 | −3 |
| 1 and 2 | 2 | 3 | −1 |
| 2 and 6 | 3 | 2 | 1 |
| 6 and 11 | 4 | 1 | 3 |

It is never 0. It changes from − to + at 2, a corner. The best place is the farm in the middle, with the sum 2 + 1 + 0 + 4 + 9 = 16 kilometres. The number in the middle of an ordered list is called the **median**.

(b) The derivative of $$(x - 0)^2 + (x - 1)^2 + \dots + (x - 11)^2$$ is 2(5x − 20). It is 0 at x = 4, the *mean* of the five positions. The second derivative is 10, so this is a valley and the only critical point.

(c) Only the two outermost farms count. Between them the longest distance is the larger of x and 11 − x. The first rises, the second falls, and the smallest value is at the corner where they are equal: x = 5.5, with 5.5 kilometres.

{% include figure.html name="max-farms" caption="Three ways to measure how badly a place on the road serves five farms, each drawn on its own scale. The sum of the distances has its lowest place at a corner, at the farm in the middle. The sum of the squares is level at the mean. The longest distance has its corner half-way between the outermost farms." %}

(d) The middle farm is still the one at 2, so the letterbox stays where it is. The mean becomes $$\tfrac{0 + 1 + 2 + 6 + 31}{5} = 8$$, so the pylon moves by 4 kilometres. The defibrillator moves to 15.5. One farm that is far off has no influence on the first answer, a large one on the second, and all of it on the third.

(e) Between 1 and 6 there are two farms on each side, and the slope is 0 on the whole stretch. Every place from 1 to 6 is best, with the sum 16. A whole interval of level places is allowed.

**Check.** For (a), the mean x = 4 gives 4 + 3 + 2 + 2 + 7 = 18, more than 16. ✓ For (b), the squares at 4 sum to 82, and at 2 to 102. ✓

**Answer:** (a) At 2, the median, with 16 kilometres. (b) At 4, the mean. (c) At 5.5, half-way between the ends. (d) The letterbox stays, the pylon goes to 8 and the defibrillator to 15.5. (e) Every place from 1 to 6 is equally good.

</details>

**8.** A friend offers you the same bet every week. A fair coin is thrown. On heads your stake grows by 50 per cent, and on tails it shrinks by 40 per cent. "On average you win 5 per cent of the stake each time," says the friend, and that is true.

- (a) You stake everything you have each time. What are your savings multiplied by in 50 weeks with 25 heads and 25 tails?
- (b) You stake the fraction ℓ of your savings each time. With heads and tails equally often, the logarithm of your savings grows on average by $$g(\ell) = \tfrac12\ln(1 + 0.5\ell) + \tfrac12\ln(1 - 0.4\ell)$$ a week. Find the best ℓ on $$[0, 1]$$.
- (c) From which stake on do you lose in the long run?
- (d) How much of the best growth is left if you stake half of the best fraction?
- (e) What does the friend's sentence describe, and why is it no help?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$1.5^{25} \cdot 0.6^{25} = 0.9^{25} = 0.072$$. You have 7 per cent of your savings left.

(b)

$$g'(\ell) = \frac{0.25}{1 + 0.5\ell} - \frac{0.2}{1 - 0.4\ell}$$

It is 0 when 0.25 − 0.1ℓ = 0.2 + 0.1ℓ, at ℓ = 0.25. The first fraction falls and the second grows, so g′ goes from + to −: one hilltop. Stake a quarter. Then $$g = \tfrac12\ln(1.125 \cdot 0.9) = \tfrac12\ln 1.0125 = 0.0062$$, and in 50 weeks with 25 heads the savings grow by the factor $$1.0125^{25} = 1.36$$.

(c) g = 0 when (1 + 0.5ℓ)(1 − 0.4ℓ) = 1, that is 0.1ℓ − 0.2ℓ² = 0, at ℓ = 0.5. Beyond a half you lose, although every bet is in your favour.

(d) ℓ = 0.125 gives $$\tfrac12\ln(1.0625 \cdot 0.95) = \tfrac12\ln 1.009375 = 0.00467$$. That is 75 per cent of 0.00621: Step 7 again.

(e) It describes the average over a great many people who each bet once. With everything staked for 50 weeks, the average over all people is $$1.05^{50} = 11.5$$ times the start. It is carried by the few with an extraordinary number of heads. The person with ordinary luck is in (a). You are one person with fifty weeks and not fifty people with one week. So the logarithm is the right thing to maximise here, and lesson 8.5 found the same in Kelly's paper.

**Check.** For (c), at ℓ = 0.5 one head and one tail give 1.25 · 0.8 = 1. ✓ The break-even stake is twice the best one, as the parabola of Step 7 predicts. ✓

**Answer:** (a) By 0.072. (b) A quarter. (c) From a half on. (d) Three quarters. (e) The average over many people, which few of them get.

</details>

**9.** You pick berries. A bush gives a lot at first and less later: after t minutes at one bush you have

$$f(t) = \frac{600\,t}{t + 4}$$

grams from it. Walking to the next bush, which is just as full, takes 9 minutes. You want as many grams as possible for each minute of the day, walking included.

- (a) Write the grams per minute as a function of t, and find the best time to stay at a bush.
- (b) Show that at the best moment you are picking just as fast as you are earning on average, walking included.
- (c) How does (b) look in a graph of f, if you mark the point (−9, 0)?
- (d) In another wood the bushes are only 4 minutes apart. How long should you stay?
- (e) Somebody never leaves a bush before nine tenths of its berries are picked. How well does this person do in the first wood?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) One round takes 9 + t minutes, so the rate is

$$\begin{aligned} r(t) &= \frac{600\,t}{(t + 4)(t + 9)} \\[4pt] &= \frac{600\,t}{t^2 + 13t + 36} \end{aligned}$$

Turn it over: $$\tfrac{1}{r} = \tfrac{1}{600}\left(t + 13 + \tfrac{36}{t}\right)$$. This is smallest where $$1 - \tfrac{36}{t^2} = 0$$, at t = 6. It is the only critical point for t > 0, and a valley of 1/r, so a hilltop of r. Stay 6 minutes: r(6) = 360 ÷ 15 = 24 grams a minute.

(b) In general, for $$r = \tfrac{f(t)}{9 + t}$$ the quotient rule gives r′ = 0 where f′(t)(9 + t) = f(t), that is $$f'(t) = \tfrac{f(t)}{9 + t} = r(t)$$. Here $$f'(t) = \tfrac{2400}{(t + 4)^2}$$, and f′(6) = 24. ✓ Leave a bush when it gives you less per minute than the whole day does on average. Not when it is empty.

(c) f(t) ÷ (9 + t) is the slope of the straight line from (−9, 0) to the point (t, f(t)). The steepest such line is the one that touches the curve. Lay a ruler at (−9, 0) and turn it.

{% include figure.html name="max-berries" caption="The harvest from one bush against the minutes spent at it. The line starts 9 minutes before the arrival, at the moment when the walk began. Its slope is the average harvest for each minute. The steepest line that still meets the curve touches it, at 6 minutes. With a walk of only 4 minutes the touching point comes sooner, at 4 minutes." %}

(d) Now $$\tfrac1r = \tfrac{1}{600}\left(t + 8 + \tfrac{16}{t}\right)$$, which is smallest at t = 4. The rate is 300 ÷ 8 = 37.5 grams a minute. The shorter the walk, the sooner you should move on. The best time is $$\sqrt{4 \cdot 9} = 6$$ in one wood and $$\sqrt{4 \cdot 4} = 4$$ in the other.

(e) Nine tenths of 600 is reached when $$\tfrac{t}{t + 4} = 0.9$$, at t = 36. The rate is 540 ÷ 45 = 12 grams a minute. That is half of the best.

**Check.** r(5) = 3000 ÷ (9 · 14) = 23.8 and r(7) = 4200 ÷ (11 · 16) = 23.9, both below 24. ✓

**Answer:** (a) 6 minutes, for 24 grams a minute. (b) f′(6) = 24 as well. (c) The line from (−9, 0) touches the curve at the best time. (d) 4 minutes. (e) Half as well as possible. Biologists have found bees, starlings and parasitic wasps close to this rule, and call it the marginal value theorem.

</details>

**10.** In a bay live N thousand tonnes of herring. Without fishing the stock grows in a year by

$$g(N) = 0.4\,N\left(1 - \frac{N}{500}\right)$$

thousand tonnes. The ministry wants to allow the largest catch that can go on for ever.

- (a) At which stock is the growth largest, and how large is it?
- (b) The ministry sets the quota to exactly that amount, and the stock is at the best place. What happens in the years after a bad winter that has reduced the stock to 200?
- (c) The quota is set at 48, which is 4 per cent less. At which two stocks do growth and catch balance? What happens now between them, above them and below them?
- (d) Explain with Step 7 why such a small sacrifice buys such a large margin.
- (e) Another rule: the fleet may take a fifth of the stock that is there, whatever it is. Where does the stock settle, and how large is the catch?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) g′ = 0.4 − 0.0016N is 0 at N = 250, a hilltop. The growth there is 0.4 · 250 · ½ = 50 thousand tonnes a year.

(b) At N = 200 the growth is 0.4 · 200 · 0.6 = 48. The fleet takes 50. The stock shrinks by 2 in the first year, and a smaller stock grows less, so in the next year it shrinks by more. Step by step it is 169 after ten years, 134 after fifteen, 52 after twenty, and in the 22nd year the bay is empty. At first the loss is so small that no count of fish would show it.

(c) 0.4N(1 − N/500) = 48 is N² − 500N + 60,000 = 0, with the solutions 200 and 300. Between them the growth is more than 48, so the stock rises towards 300. Above 300 the growth is less than the catch and the stock falls back to 300. Below 200 the growth is less than the catch too, and the stock collapses. So the stock settles at 300, and it survives every winter that leaves more than 200.

{% include figure.html name="max-herring" caption="The yearly growth of the stock against the stock, with two quotas. The quota of 50 touches the curve at its top. To the left of that point the catch is larger than the growth, and the stock shrinks faster and faster. The quota of 48 cuts the curve twice, and between the two crossings the stock recovers." %}

(d) Near its top the curve is level. The loss of growth is ½ · 0.0016 · h², so h = 50 thousand tonnes away from the top costs only 0.0008 · 2,500 = 2 thousand tonnes of catch. The other way round: a sacrifice s buys a margin of $$\sqrt{s/0.0008}$$, and a square root climbs very steeply at first. The first few per cent below a maximum are the cheapest insurance there is.

(e) The stock settles where 0.4(1 − N/500) = 0.2, at N = 250. The catch is a fifth of that, 50: the maximum after all. After a bad winter the catch falls along with the stock. At N = 200 the fleet takes 40, the growth is 48, and the stock recovers. The two rules have the same best place. One of them falls over when it is pushed and the other stands up again.

**Check.** For (c), 0.4 · 300 · 0.4 = 48 and 0.4 · 200 · 0.6 = 48. ✓

**Answer:** (a) At 250 thousand tonnes, with 50 a year. (b) The stock shrinks slowly, then quickly, and is gone in the 22nd year. (c) 200 and 300. It settles at 300 from anywhere above 200 and collapses from below. (d) At a level top the loss grows with the square of the distance. (e) At 250, with a catch of 50, and it recovers.

</details>

### Stretch

**11.** *When the world moves, the best place moves too.* In Example 1 the river flowed at u = 1.2 metres a second. Now u is any positive number.

- (a) Show that the least energy for a metre upstream is $$135\,u^2$$ joules.
- (b) The river rises and flows at 1.3. Forecast the new least energy with a derivative, and compare with the exact value.
- (c) The canoeists do not notice, and keep their old speed of 1.8. What do they use for a metre?
- (d) Take $$E(v, u) = \tfrac{20v^3}{v - u}$$ and differentiate it with respect to u, *with v held fixed* at the best speed. Compare with (b), and explain the surprise.
- (e) A factory has planned its year so that its cost is as small as possible. It uses 3 million kilowatt-hours. Electricity gets dearer by 1 cent for each of them. Without knowing anything else, what can you say about the new least cost?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The best speed is 1.5u. Put it in: $$\tfrac{20 \cdot 3.375\,u^3}{0.5\,u} = 135\,u^2$$. With 1.2 it is 194.4. ✓

(b) The derivative with respect to u is 270u, which is 324 at 1.2. For a rise of 0.1 the forecast is 32.4 more, 226.8. The exact value is 135 · 1.69 = 228.15.

(c) $$\tfrac{20 \cdot 5.832}{1.8 - 1.3} = 233.3$$ joules. They lose about 5 joules against the new best speed of 1.95.

(d) With v fixed, $$\tfrac{\partial E}{\partial u} = \tfrac{20v^3}{(v - u)^2}$$. At v = 1.5u it is $$\tfrac{20 \cdot 3.375\,u^3}{0.25\,u^2} = 270u$$. That is the same as in (b), although in (b) the canoeists adapt and here they do not.

The reason: write the least energy as F(u) = E(v(u), u), where v(u) is the best speed. By the chain rule for two roads

$$F'(u) = \frac{\partial E}{\partial v} \cdot v'(u) + \frac{\partial E}{\partial u}$$

At the best place the first factor is 0. So to first order it does not matter how the best place moves. Only the direct effect counts. The advantage of adapting is of second order: with an increase of 0.1 it was 5 joules out of 39.

(e) To first order the cost rises by 3 million cents, that is 30,000 dollars, however cleverly the factory adapts. And it cannot rise by more than that, because the factory is free to keep its old plan, and then it pays exactly this much more. So: at most 30,000 dollars, and for a small change nearly that. Economists call this the envelope theorem. It is the other half of Step 5, where the limit was moved.

**Check.** For (b), the forecast misses by 135 · 0.01 = 1.35, the square term. ✓

**Answer:** (a) $$20v^3/(v - u)$$ at v = 1.5u is 135u². (b) 226.8 against 228.15. (c) 233.3. (d) Both derivatives are 270u, because at the best place the detour over v contributes 0. (e) It rises by at most 30,000 dollars, and by nearly that much if one cent is a small change of the price.

</details>

**12.** *An extremum proves an inequality.* If you know the smallest value of a function, you know something about all its values.

- (a) Find the smallest value of x − 1 − ln x for x > 0. Write the result as an inequality for ln x.
- (b) Let $$p_1, \dots, p_n$$ be positive chances with the sum 1, and $$q_1, \dots, q_n$$ any other positive numbers with the sum 1. Use (a) to show that $$p_1\ln q_1 + \dots + p_n\ln q_n$$ is largest when every q equals its p.
- (c) Use (b) to find Kelly's best stake again, without a derivative. Hint: $$\tfrac12(1 + \ell)$$ and $$\tfrac12(1 - \ell)$$ have the sum 1.
- (d) Find the largest value of $$\tfrac{\ln x}{x}$$ for x > 0.
- (e) Which is larger, $$e^{\pi}$$ or $$\pi^{e}$$? Decide without a calculator.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The derivative $$1 - \tfrac1x$$ is 0 at 1, negative before and positive after. One valley, with the value 0. So

$$\ln x \le x - 1 \qquad \text{for every } x > 0$$

with equality only at x = 1. (In the graph: the logarithm lies below its tangent line at 1.)

(b) Put $$x = \tfrac{q_i}{p_i}$$ into (a), multiply by $$p_i$$, and add up over all i:

$$\begin{aligned} \sum p_i \ln \frac{q_i}{p_i} &\le \sum p_i\left(\frac{q_i}{p_i} - 1\right) \\[4pt] &= \sum q_i - \sum p_i = 1 - 1 = 0 \end{aligned}$$

The left side is $$\sum p_i\ln q_i - \sum p_i\ln p_i$$. So $$\sum p_i\ln q_i \le \sum p_i\ln p_i$$, with equality only when every fraction is 1. This is **Gibbs' inequality**. Forecasters who are paid the logarithm of the chance that they gave to what then happened earn most, on average, by saying what they really think. Networks that sort pictures or predict words are trained with this very sum.

(c) Kelly's growth rate, with natural logarithms, is q ln(1 + ℓ) + p ln(1 − ℓ). Each of the two brackets is twice one of the given numbers, so this equals

$$\ln 2 + q\,\ln\tfrac{1 + \ell}{2} + p\,\ln\tfrac{1 - \ell}{2}$$

By (b) it is largest when $$\tfrac{1 + \ell}{2} = q$$, so ℓ = 2q − 1. The paper's "general statement about logarithms" is this one, and its line "we put (1 + ℓ) = 2q" is the case of equality.

(d) The derivative is $$\tfrac{1 - \ln x}{x^2}$$, which is positive for x < e and negative for x > e. The largest value is $$\tfrac1e$$, at x = e.

(e) By (d), $$\tfrac{\ln \pi}{\pi} < \tfrac{\ln e}{e} = \tfrac1e$$. Multiply by πe: e ln π < π, so $$\ln \pi^e < \ln e^{\pi}$$, and $$e^{\pi}$$ is larger.

**Check.** For (b) with p = (0.6, 0.4) and q = (0.5, 0.5): 0.6 ln 0.5 + 0.4 ln 0.5 = −0.6931, and with q = p it is −0.6730, which is larger. ✓ For (e): 23.14 and 22.46. ✓

**Answer:** (a) The smallest value is 0 at 1, so ln x ≤ x − 1. (b) Add up (a) for the fractions q/p. (c) ℓ = 2q − 1. (d) 1/e at x = e. (e) $$e^{\pi}$$ is larger.

</details>

**13.** *Odd cases.* The tests of Step 3 and the rule of one deserve to be pushed.

- (a) A function is differentiable on $$[a, b]$$ with f′(a) > 0 and f′(b) < 0. The derivative need not be continuous. Show that f′ is 0 somewhere between a and b. Why does the rule of one need this?
- (b) A continuous function has local maxima at c and at d. Show that it has a local minimum somewhere between them.
- (c) Let $$f(x) = x^2\left(2 + \sin\tfrac1x\right)$$ for x ≠ 0, and f(0) = 0. Show that f has a local minimum at 0 with f′(0) = 0, and that f′ takes both signs in every neighbourhood to the right of 0. What does the sign test say?
- (d) Find the critical points of x + 2 sin x on the whole line. Is there a global maximum?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) f is differentiable, so it is continuous, and it has a largest value on $$[a, b]$$. It is not at a: because f′(a) > 0, the values just to the right of a are larger than f(a). It is not at b: because f′(b) < 0, the values just to the left of b are larger than f(b). So it is at a place inside, and there f′ = 0 by Fermat's theorem.

The rule of one says that on a stretch without critical points the slope keeps its sign. If it had a positive value at one place and a negative one at another, there would be a level place between them, and the stretch would not be free of critical points. (With "positive" and "negative" exchanged, use the smallest value.)

(b) On $$[c, d]$$ the function has a smallest value. If it is taken at a place inside, that place is a local minimum. Suppose it is taken at c. Near c, on the right, the values are at most f(c), since c is a local maximum, and at least f(c), since f(c) is the smallest. So they are all equal to f(c). The function is constant on a short stretch, and any place inside that stretch is a local minimum as well. The same goes for d.

(c) The bracket lies between 1 and 3. So for x ≠ 0 the function is at least x², which is positive, and f(0) = 0 is the smallest value. For the derivative at 0, the difference quotient is $$h\left(2 + \sin\tfrac1h\right)$$, whose size is at most $$3\lvert h\rvert$$, so it goes to 0. For x ≠ 0 the rules give

$$f'(x) = 2x\left(2 + \sin\tfrac1x\right) - \cos\tfrac1x$$

At $$x = \tfrac{1}{2\pi n}$$ the sine is 0 and the cosine is 1, so $$f' = \tfrac{4}{2\pi n} - 1$$, which is negative for every n = 1, 2, 3, … At $$x = \tfrac{1}{(2n + 1)\pi}$$ the cosine is −1 and f′ is positive. Both kinds of places come as close to 0 as you like. So there is no stretch to the right of 0 on which f′ has one sign, and the sign test cannot be applied. It says nothing. The minimum is there all the same. The tests give sufficient conditions and not necessary ones.

(d) 1 + 2 cos x = 0 means cos x = −½, at $$\tfrac{2\pi}{3}$$ and $$\tfrac{4\pi}{3}$$ and all places that are whole turns away from them. The second derivative −2 sin x is negative at the first kind and positive at the second. So there are infinitely many hilltops, at $$\tfrac{2\pi}{3} + 2\pi k$$. The value of the one with k = 0 is 2.094 + 1.732 = 3.826, and each hilltop is 2π higher than the one before. There is no highest one, and no global maximum.

**Check.** For (c) with n = 1: x = 0.159, and $$f' = 0.637 - 1 = -0.363$$. ✓ For (d) the first valley is at $$\tfrac{4\pi}{3}$$ with 4.189 − 1.732 = 2.457, below the hilltop before it. ✓

**Answer:** (a) The largest value on the interval is inside, and there f′ = 0. Without this a slope could change its sign without a critical point. (b) Take the smallest value between the two. (c) f(x) ≥ x² proves the minimum. The sign test does not apply. (d) Hilltops at 2π/3 and valleys at 4π/3, each plus whole turns. No global maximum.

</details>

## In a paper

Norman Abramson, "THE ALOHA SYSTEM: Another alternative for computer communications", AFIPS Conference Proceedings, Fall Joint Computer Conference, 1970, pages 281 to 285.

At the end of the 1960s the University of Hawaii had one large computer, and users on several islands. Telephone lines were dear and bad. So the terminals were given radios. All of them sent to the computer on one and the same radio channel, without asking anybody whether it was free. If two messages overlapped, both were lost. The computer confirmed what it had received, and a terminal that got no confirmation waited a little and sent again. Wireless networks still work with descendants of this idea. The paper asks how many users such a channel can carry, and the answer is a maximum.

**The function.** Each message is sent as one packet, and a packet lasts for the time τ. The paper counts in two ways. The users produce r new packets a second. But because lost ones are sent again, the channel carries R packets a second, and R is larger than r. Two pure numbers come from this:

> Accordingly we refer to rτ as the *channel utilization*.

and

> We define Rτ as the *channel traffic*

Write S for the utilization rτ and G for the traffic Rτ. S is the share of the time in which useful packets are under way. G is the same count with the failed attempts included.

A packet survives if no other packet starts less than τ before it or less than τ after it. That is a window of the length 2τ. Under an assumption about randomness that Stage 14 explains, the chance that nothing starts in a time T is $$e^{-RT}$$. With T = 2τ the chance to survive is $$e^{-2R\tau} = e^{-2G}$$, and so the useful share is

$$S = G\,e^{-2G}$$

This is the paper's equation (2). More traffic means more attempts, the factor G, and more collisions, the factor $$e^{-2G}$$. The first wins at the start, and the second at the end.

**The maximum by hand.** The paper reads it off a figure:

> Note from Figure 3 that the channel utilization reaches a maximum value of 1/2e = 0.186. For this value of rτ the channel traffic is equal to 0.5.

It gives no derivation, so make one. The product rule and the chain rule give

$$\frac{dS}{dG} = e^{-2G} - 2G\,e^{-2G} = (1 - 2G)\,e^{-2G}$$

The sign is that of 1 − 2G: positive below ½, negative above. There is one critical point on G ≥ 0, it is a hilltop, and by the rule of one it is the maximum. The value is

$$S\left(\tfrac12\right) = \tfrac12\,e^{-1} = \frac{1}{2e}$$

Now take the calculator. $$2e = 5.4366$$, and one over that is 0.1839. The paper prints 0.186, in the text and on the axis of its figure. That is a slip in the third decimal. The formula 1/(2e) is right.

Does the slip do any harm? The paper goes on to the number of users. Each active user sends a new packet every 60 seconds, a packet takes 34 milliseconds, and so k users give $$S = \tfrac{0.034\,k}{60}$$. Set this equal to the maximum:

$$k_{\max} = \frac{60}{2e \cdot 0.034} = 324.6$$

The paper prints 324, which is right. With 0.186 it would have been 328. The author worked with the formula and not with the rounded number, which is a good habit.

{% include figure.html name="max-aloha" caption="Left: the useful share S of the channel against the traffic G. It has its maximum at a traffic of one half. The level lines belong to 200, 300 and 324 users, and each of them cuts the curve twice, the last one so close to the top that the picture cannot show it. Right: the same curve as the paper draws it, with the traffic upwards. The paper shows the thick part only, which ends with a vertical direction. The thin part is missing in it." %}

**A maximum seen from the side.** The paper plots the traffic *against* the utilization. That is the inverse function, and its curve is ours with the axes exchanged. Where S(G) is level, the inverse is vertical, by the rule for inverse functions in lesson 9.7: its slope would be one over 0. So in the paper's figure the maximum does not look like a hilltop. It looks like a wall at S = 0.184. When a plotted curve runs into a vertical line, ask which quantity has a maximum there.

An inverse exists only on a stretch where the function rises or falls throughout. The paper draws the rising part, up to G = ½. The falling part is there as well, and it belongs to the same equation.

**The other solution.** Take 300 users, so S = 0.17. The equation $$G\,e^{-2G} = 0.17$$ has two solutions, one on each side of the hilltop, by the intermediate value theorem. Bracketing gives 0.327 and 0.726. The average number of times that a packet has to be sent *again* is $$\tfrac{G}{S} - 1 = e^{2G} - 1$$.

| users | lower G | again | upper G | again |
| --- | --- | --- | --- | --- |
| 200 | 0.154 | 0.36 | 1.165 | 9.3 |
| 300 | 0.327 | 0.92 | 0.726 | 3.3 |
| 324 | 0.470 | 1.56 | 0.531 | 1.9 |

What does the upper solution mean? Suppose that 300 users are at work and chance piles up some traffic. As long as G stays between 0.327 and 0.726, the channel gets rid of more than the 0.17 that comes in, and the pile is worked off. If a burst pushes G beyond 0.726, the channel delivers *less* than comes in. The pile grows, there are more collisions, still less is delivered, and the channel clogs up for good. It is the herring of Problem 10, turned upside down. The rate that comes in is the quota, and the hilltop is no place to stand.

So the margin is what counts, and it goes to 0 at the maximum. With 200 users the traffic may rise to 1.165, about seven and a half times its normal value, before the channel is lost. With 324 users, 13 per cent more traffic is enough.

**Read one claim closely.** About the maximum the paper says

> The traffic on the channel becomes unstable at rτ = 1/2e and the average number of retransmissions becomes unbounded.

The first half is what we have just seen. The second half does not follow from equation (2). At S = 1/(2e) and G = ½ the equation gives $$e^{1} - 1 = 1.72$$ repetitions for each packet, a finite number. What is unbounded is what happens *over time* once the hilltop has been passed: the pile grows without end. The equation describes a balance, and past the top there is no balance to describe. The simulations at the end of the paper say it more carefully:

> Agreement with the analysis is excellent for values of the channel utilization less than 0.15. For larger values the system tends to become unstable as one would expect from Figure 3.

0.15 is 265 users, and not 324. The maximum is a border of the possible. It is not a recommendation.

<details class="check" markdown="1">
<summary>Work it: starting only when the clock ticks</summary>

A later proposal lets packets start only at the ticks of a common clock, one packet length apart. Then two packets either coincide completely or do not touch at all, and a packet is lost only if another one was started for the same tick. The dangerous window is τ and not 2τ.

(a) Write S as a function of G. (b) Find its maximum and the traffic at which it is reached. (c) How many users can the channel now carry at most? (d) How many repetitions does a packet need at the maximum?

**Solution.** (a) The chance to survive is $$e^{-G}$$, so $$S = G\,e^{-G}$$.

(b) $$S' = (1 - G)\,e^{-G}$$ changes from + to − at G = 1. The maximum is $$\tfrac1e = 0.368$$, twice as much as before.

(c) $$\tfrac{60}{e \cdot 0.034} = 649$$ users. A clock doubles the capacity.

(d) $$e^{G} - 1 = e - 1 = 1.72$$, the same as before. The best use of the channel wastes the same share of attempts with and without the clock.

</details>

**Four things for a reader.**

- When a paper reads a maximum off a figure, do the derivative yourself. It takes two lines here, it confirms the formula, and it finds the misprint in the decimal.
- When a curve is drawn with the result on the horizontal axis, a maximum looks like a vertical wall, and half of the curve may have been left out. Ask for the other half.
- "The maximum is 0.184" and "run it at 0.184" are different sentences. Ask what a small push does on each side of the top.
- Test words such as "unbounded" on the equation that stands beside them. Put the number in and see whether anything blows up.

## In code

Optional. Nothing later depends on it.

The program is the box from Example 3. `climb` raises or lowers the voltage in small steps as long as the power grows, and it halves the step when neither direction helps. It is started from four places. Then the program does what the box should do: it sweeps the whole range in steps of one volt, and climbs from the best place found.

```python
from math import exp, log


def power(v, shade=3.0):
    """Watts from the two panels at v volts; the shaded one gives `shade` A."""
    return v * max(9 - exp(v - 16), shade - exp(v - 34))


def climb(f, x, step=0.5, smallest=1e-6):
    """Follow f uphill from x. Halve the step when neither side is higher."""
    while step > smallest:
        if f(x + step) > f(x):
            x += step
        elif f(x - step) > f(x):
            x -= step
        else:
            step /= 2
    return x


def sweep(f, a, b, n):
    """The best of n + 1 places spread evenly from a to b."""
    return max((a + (b - a) * i / n for i in range(n + 1)), key=f)


if __name__ == "__main__":
    top = 34 + log(3)
    print("start    ends at    watts")
    for start in (5, 17, 20, top):
        v = climb(power, start)
        print(f"{start:5.2f}   {v:8.2f} {power(v):8.1f}")
    v = sweep(power, 0, 35, 35)
    best = climb(power, v)
    print(f"sweep {v:5.2f} V, then {best:.2f} V with {power(best):.1f} W")
```

```text
start    ends at    watts
 5.00      15.40    130.1
17.00      15.40    130.1
20.00      31.61     91.9
35.10      31.61     91.9
sweep 15.00 V, then 15.40 V with 130.1 W
```

The same rule, started from four places, gives two different answers. Each answer passes the bend test. The start at 17 volts lies on the slope of the left hill and ends well. The start at 20 is only a little to the right of the valley, and the slope leads it away from the better hill. The sweep costs 36 readings and needs no calculus at all. It finds the right hill because the hills are much wider than one volt. A hill that is narrower than the step of the sweep would be missed, and no number of readings can exclude that. Only knowledge about the function can: here, that the list of candidates is complete.

**Your turn.** At which current of the shaded panel do the two hills have the same height? Bracket it between 3 and 6 amperes, with the climbs from 12 and from 30 volts.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def gap(shade):
    """Height of the right hill minus height of the left one."""
    f = lambda v: power(v, shade)
    return f(climb(f, 30)) - f(climb(f, 12))


low, high = 3.0, 6.0
while high - low > 1e-6:
    middle = (low + high) / 2
    if gap(middle) < 0:
        low = middle
    else:
        high = middle
print(f"equal hills at {low:.4f} A")
for shade in (4.1, 4.3):
    f = lambda v: power(v, shade)
    best = climb(f, sweep(f, 0, 35, 35))
    print(f"{shade} A: best at {best:.2f} V with {f(best):.1f} W")
```

```text
equal hills at 4.2022 A
4.1 A: best at 15.40 V with 130.1 W
4.3 A: best at 31.96 V with 133.3 W
```

At 4.2 amperes, as part (c) of Example 3 said. Below it the left hill is higher, and above it the right one is. When the shadow moves across the panel and the current passes this value, the best voltage jumps from 15 to 32 volts at once. The best *value* passes over without a jump, and the best *place* does not. That is a danger whenever a function has two hills of nearly equal height. A tiny change of the data can move the arg max from one end of the range to the other.

</details>
