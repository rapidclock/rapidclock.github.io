---
title: "Sketching a Curve from Its Formula"
description: "A plot shows some values of a function. A sketch says what all of them do. You learn six questions to put to a formula, how to see which part of it rules at each edge, how the signs of the first two derivatives give the four kinds of arc, which hills, valleys and changes of bend must exist before you have computed one, how a curve starts and stops, how a letter in the formula changes the shape or only the scale, and how to stay in charge when a computer draws."
level: Intermediate
time: 4 h
math: true
prereqs:
  - /math/functions/rational-functions/
  - /math/limits-and-continuity/limits-at-infinity-and-infinite-limits/
  - /math/differential-calculus/the-second-derivative/
  - /math/differential-calculus/maxima-and-minima/
next:
  - /math/differential-calculus/the-mean-value-theorem/
---

## The problem

A water pump stands in the cellar of a block of flats, on four rubber feet. Its motor can turn at any speed up to 1,400 turns a minute. The fitter who installs it holds a sensor against the frame, tries four speeds and writes down how far the frame shakes, in hundredths of a millimetre.

| turns a minute | 100 | 600 | 1,000 | 1,400 |
| --- | --- | --- | --- | --- |
| shake | 0.7 | 2.2 | 2.1 | 2.0 |

The fitter draws a smooth curve through the four points. It climbs at first and then stays level at about 2. The house allows 3. The report says: calm at every speed.

Two weeks later the caretaker turns the pump down to 200 turns a minute for the night, because slower is quieter. In the flat above, the glasses begin to ring in the cupboard. The sensor now shows 10.

Nothing was wrong with the four readings. But the manual of the pump has a formula in it. For a machine on rubber feet that is a little out of balance inside, the shake at x hundred turns a minute is

$$f(x) = \frac{2x^2}{\sqrt{x^4 - 7.84\,x^2 + 16}}$$

(Stage 15 will derive it. The three numbers in it belong to this pump and to these feet.)

{% include figure.html name="sk-pump" caption="Left: the four readings and the curve that the fitter drew through them. Right: the curve of the formula, with the same four readings on it. Its hill is 10 high and so narrow that it fits between two of them." %}

Could the fitter have known? In less than a minute, and without a derivative. Three facts are enough.

- **At the start** the shake is 0: f(0) = 0.
- **Far out** the x⁴ under the root leaves the other two terms behind. The root is then nearly x², and f(x) is nearly 2.
- **In between** the curve is at 2 once already. The equation f(x) = 2 means $$x^4 = x^4 - 7.84x^2 + 16$$, so $$x^2 = \tfrac{16}{7.84}$$ and x = 1.43. Beyond that place the root is smaller than x², and f(x) is larger than 2.

So from 143 turns on, the curve is above 2, and far out it comes back down to 2. A curve that goes above a level and later returns to it has a hill in between. The fitter's curve, which rises to its level and stays there, is impossible. The three facts do not say how high the hill is. But they say where to look: somewhere after 143 turns, where the fitter has no reading before 600. One value there is enough. At x = 2 the root is $$\sqrt{16 - 31.36 + 16} = 0.8$$, so f(2) = 8 ÷ 0.8 = 10.

That is the difference between a plot and a sketch. A plot is a list of values, whether it is a fitter or a computer who collects them, and between two values it knows nothing. A formula knows every value. A sketch is what you get when you ask it the right questions.

## Building the idea

### Step 1: Six questions

A sketch does not have to be to scale, and it needs few numbers. What it must get right is the order of things: how many pieces the curve has, where it crosses the axes, what it does at each edge, where the hills and valleys are and which way it bends. Each of these is a statement about infinitely many values, so each needs a reason.

You have met the questions one at a time. Lesson 3.6 sketched polynomials in five moves and lesson 3.7 rational functions in six. Lesson 8.4 gave exact words for the far ends, lesson 9.10 for the bend and lesson 9.11 for hills and valleys. Here they are together.

1. **Where does it live?** Which x are allowed, where are the gaps, and is one half of the graph a copy of the other?
2. **Where is it 0, and what sign has it** in between?
3. **What happens at every edge?** Far to the right, far to the left, on both sides of each gap, and where the domain stops.
4. **Where does it rise and where does it fall?** The sign of f′.
5. **Which way does it bend?** The sign of f″.
6. **Do the answers agree?** Then join up.

The first three need no calculus. Stop after them and draw what you have, and say what the curve must still do. Then differentiate. You will often find that the derivative only tells you *where* the hill is, because you know already that there is one.

The last question is the one that makes the method safe. Each answer limits the others. If two of them do not fit together, one is wrong, and you know it before anybody else does.

**Two old debts.** Two sketches of Stage 3 were left without their hills. They can be finished now.

Lesson 3.6 drew $$f(x) = -\tfrac14(x + 3)(x - 1)^2(x - 4)$$ and read off a table that it has a hill of about 13.5 near −2 and one of about 6 near 3. Multiply the two single factors, $$(x + 3)(x - 4) = x^2 - x - 12$$, and use the product rule. A factor $$x - 1$$ comes out in front:

$$\begin{aligned} f'(x) &= -\tfrac14\left[(2x - 1)(x - 1)^2\right. \\[4pt] &\qquad \left. {} + (x^2 - x - 12)\cdot 2(x - 1)\right] \\[4pt] &= -\tfrac14\,(x - 1)(4x^2 - 5x - 23) \end{aligned}$$

It is 0 at x = 1, where the curve touches the axis, and at $$x = \tfrac{5 \pm \sqrt{393}}{8}$$, which is −1.853 and 3.103. The hills are 13.66 and 6.05 high.

Lesson 3.7 drew $$f(x) = \tfrac{x^2 - 4}{x^2 - 2x - 3}$$, three branches between two vertical asymptotes, and could not say whether one of them hides a small hill. The quotient rule gives

$$f'(x) = \frac{-2\,(x^2 - x + 4)}{(x^2 - 2x - 3)^2}$$

and $$x^2 - x + 4 = (x - \tfrac12)^2 + 3.75$$ is never 0. So f′ is negative wherever it exists. Each branch falls from its beginning to its end, and there is no hill and no valley anywhere. That could not have been read off a table, however long.

{% include figure.html name="sk-debts" caption="Two sketches of Stage 3, finished. Left: the polynomial of lesson 3.6 with the exact tops of its two hills. Right: the rational function of lesson 3.7. All three branches fall from end to end." %}

### Step 2: Half of the graph for nothing

Test for symmetry before you compute anything, because it halves the work. Lesson 3.3 has the two tests. An **even** function, with f(−x) = f(x), is its own mirror image in the y-axis. An **odd** one, with f(−x) = −f(x), looks the same after half a turn about the origin. A function with a period repeats itself, and one period is enough.

Symmetry also places some features at once.

- **An even function that is smooth at 0 is level there.** By lesson 9.2 its derivative is odd, so f′(0) = −f′(0), and only 0 is its own opposite. Whether it is a hill or a valley is still open.
- **An odd function that is defined at 0 is 0 there.** If its bend changes anywhere, it changes in opposite pairs, or at 0 itself.

The symmetry may belong to another place than 0. The graph of $$x^2 - 6x$$ is a mirror image of itself about the line x = 3, which shows when you write it as $$(x - 3)^2 - 9$$. And look for a part that has the symmetry even when the whole has not. The paper at the end of this lesson studies a curve that is neither even nor odd. Take away a straight line, and the rest is even. That one remark explains half of what the authors observe.

### Step 3: Which part rules where

A formula is usually a sum or a product of simple parts. At each edge one part is in command and the others hardly count. Find out which, and you can draw the curve near every edge before you know anything about the middle.

$$f(x) = \frac{x^2}{4} + \frac4x$$

- **Far out,** $$\tfrac4x$$ is almost nothing. The curve runs along the parabola $$\tfrac{x^2}{4}$$, on both sides.
- **Near 0,** $$\tfrac{x^2}{4}$$ is almost nothing. The curve runs along $$\tfrac4x$$: up without end on the right, down without end on the left.

Draw both simple curves with a dashed line. The true curve has to leave one and join the other, on each side of the gap. That dashed drawing is the **skeleton** of the graph.

{% include figure.html name="sk-skeleton" caption="The two parts of the formula, dashed, and their sum. Near 0 the sum follows one of them, and far out it follows the other. On the right it has to turn round in between." %}

On the right both ends go up, so there is a valley. On the left the curve comes down from the parabola and dives along $$\tfrac4x$$, so it crosses the axis somewhere, and nothing forces it to turn. The derivative confirms both and adds the places: $$f'(x) = \tfrac{x}{2} - \tfrac{4}{x^2}$$ is 0 only where x³ = 8, at x = 2. The valley is at (2, 3).

The rules for finding the part in command are short.

> **Far out** the fastest grower rules: the highest power, or an exponential if there is one that grows in this direction. (In a product with powers an exponential decides in both directions, also when it shrinks.) **Near 0** the lowest power rules. **Near a gap at r** keep the factor that goes to 0, and put x = r into everything else.

The last rule gives one number for each gap. Take the function of lesson 3.7 once more, near x = 3:

$$\frac{(x - 2)(x + 2)}{(x - 3)(x + 1)} \approx \frac{1 \cdot 5}{(x - 3) \cdot 4} = \frac{1.25}{x - 3}$$

It is positive on the right and negative on the left, and the 1.25 says how close to the gap you must go before the values become large. At a distance of 0.1 they are about 12.5. The exact value at 3.1 is 13.7.

**From above or from below?** "It tends to 2" leaves a question open, and the pump shows what it can cost. Keep one more term. For the pump, divide top and bottom by x²:

$$f(x) = \frac{2}{\sqrt{1 - \dfrac{7.84}{x^2} + \dfrac{16}{x^4}}}$$

Far out the term with x² is larger than the one with x⁴. So the root is a little less than 1 and the value a little more than 2. The curve comes in from above.

**One warning from lesson 8.4.** "Hardly counts" is meant as a share of the whole. It is safe in a quotient and unsafe in a difference. The curve of $$\sqrt{x^2 + 6x}$$ behaves like x far out, and yet it does not approach the line y = x. It approaches y = x + 3. When you want to draw a slanting line and not only a direction, compute its constant.

### Step 4: Four kinds of arc

Now the middle. The places where f′ is 0 or does not exist cut the line into pieces on which f only rises or only falls. The places where f″ is 0 or does not exist cut it again, into pieces on which the bend does not change. On each of the smallest pieces both signs are fixed, and then there are only four shapes that the curve can have. They are the four ways to move of lesson 9.10.

| f′ | f″ | the arc |
| --- | --- | --- |
| + | + | rises, steeper and steeper |
| + | − | rises, flatter and flatter |
| − | − | falls, steeper and steeper |
| − | + | falls, flatter and flatter |

So the whole curve is a chain of arcs of four kinds, and a sketch is finished when you know the chain and the points where two arcs meet. (A straight piece, on which f″ stays 0, is the only thing that is not in the table.)

Take $$f(x) = x^3 e^{-x}$$. *The first three questions:* it lives everywhere and has no symmetry. It is 0 only at 0, negative before and positive after. Near 0 it looks like x³, far to the right the exponential wins and it goes to 0 from above, and far to the left both factors are huge and it goes to −∞. *What must still happen:* on the right it leaves 0, is positive and comes back to 0, so it has a hill. *The derivatives,* with the common factor in front:

$$\begin{aligned} f'(x) &= x^2\,(3 - x)\,e^{-x} \\[4pt] f''(x) &= x\,(x^2 - 6x + 6)\,e^{-x} \end{aligned}$$

The exponential is never 0. So the marks are 0 and 3 for the slope, and 0 and $$3 \pm \sqrt3$$, which is 1.27 and 4.73, for the bend. One test value for each piece gives the chain.

| piece | f′ | f″ | arc |
| --- | --- | --- | --- |
| x < 0 | + | − | rises, flatter |
| 0 to 1.27 | + | + | rises, steeper |
| 1.27 to 3 | + | − | rises, flatter |
| 3 to 4.73 | − | − | falls, steeper |
| x > 4.73 | − | + | falls, flatter |

Then compute the height at each mark and nowhere else: f(0) = 0, f(1.27) = 0.57, f(3) = 1.34, f(4.73) = 0.93. The slope at a point of inflection is worth having as well, because the curve is straightest there and a short piece of its tangent guides the hand. At 1.27 it is 0.78, and at 4.73 it is −0.34.

{% include figure.html name="sk-arcs" caption="The chain of arcs of one function. A dot marks each place where two arcs meet. At 0 the curve is level and goes on rising. At 3 it is level and turns round." %}

At 0 the slope is 0 and there is no hill and no valley, because f′ is positive on both sides. A list of level places is not a list of hills. The chain shows the difference at a glance.

Try the six questions on other functions in the picture below. Give your own answer before you press the button for the next one.

{% include viz.html type="function-plot" family="sketch" caption="One function, one question at a time. Choose a function, answer the question in your head, and then step forward to see the answer drawn. The last picture is the finished sketch, with the parts that bend like a bowl and the parts that bend like a dome in two colours." %}

### Step 5: What must be there

The most useful habit in curve sketching costs nothing. Before you differentiate, ask what the curve is forced to do. The forced features are your check on everything that follows.

> For a smooth curve without a gap:
>
> 1. **If it goes up without end on both sides, it has a lowest point.** If it goes down on both sides, it has a highest one.
> 2. **If it leaves a level and returns to the same level, it has a hill or a valley in between.**
> 3. **Between two hills there is a valley,** and between two valleys a hill.
> 4. **Between a hill and the next valley the bend changes.**
> 5. **If it comes down from a hill and settles towards a level, the bend changes on the way.**

{% include figure.html name="sk-forced" caption="Three forced features. Left: two walls and a lowest point between them. Middle: hill, valley, hill, with a change of bend between each two. Right: a curve that comes down from a hill bends like a dome at first. To settle towards a level it has to bend like a bowl, so it changes in between." %}

The first three are plain once you say them. The fourth and the fifth have the same reason. At a hill the curve is a dome. At a valley, or on the way to a level, it is a bowl. Somewhere it has to change. The derivation below makes that exact.

**Use it on the pump.** The curve starts at 0 and behaves like $$\tfrac{x^2}{2}$$ there, a bowl. It passes 2 at x = 1.43 and comes back to 2 far out. So there is a hill (rule 2), at least one change of bend on the way up, from bowl to dome, and at least one on the way down (rule 5). That is a complete sketch, and nothing has been differentiated.

What the rules cannot give is the place and the height. For the pump both come out of a trick of lesson 9.11: keep the place and change the function. f is largest where f² is largest, and with $$u = \tfrac{1}{x^2}$$

$$f^2 = \frac{4}{1 - 7.84\,u + 16\,u^2}$$

is largest where its bottom is smallest. The bottom is a parabola in u with its lowest point at $$u = \tfrac{7.84}{32} = 0.245$$, where it is 1 − 0.9604 = 0.0396. So the hill is at $$x = \tfrac{1}{\sqrt{0.245}} = 2.02$$, and its height is $$\tfrac{2}{\sqrt{0.0396}} = 10.05$$. At 202 turns a minute the frame shakes five times as much as at full speed. The caretaker had missed the worst speed by two turns.

**Use it as a check.** Suppose that you have worked out the derivatives of a function that goes to 1 at both ends, and your list says: hill at −2, hill at 3, no other level place. The list is wrong, by rule 3, and you need not look for the reason in the drawing. Suppose that it says: hill at 0, no point of inflection. Wrong again, by rule 5, twice.

**At least is not exactly.** The rules give the smallest number of features. A curve that is forced to have one hill can have three, with two valleys between them. Only the derivative says how many there are. And if you have found too few, nothing warns you, because a sketch with one hill joins up just as well as a sketch with three. So the count of the zeros of f′ is not a formality.

### Step 6: How a curve starts and stops

Many domains have an end. Roots and logarithms stop at 0, and a story often stops earlier. At an end you need two things: the value that the curve goes to, and the slope with which it gets there. The second is often forgotten, and the drawing is wrong without it.

| function | value near 0 | slope near 0 |
| --- | --- | --- |
| $$\sqrt x$$ | 0 | ∞ |
| $$x \ln x$$ | 0 | −∞ |
| $$x^2 \ln x$$ | 0 | 0 |
| $$e^{-1/x}$$ | 0 | 0 |

All four begin at the point (0, 0), and the four beginnings do not look alike. The slope is the limit of the derivative. For $$x \ln x$$ it is $$\ln x + 1$$, which goes to −∞: the curve leaves the origin straight down, and turns round at $$x = \tfrac1e = 0.37$$. For $$x^2 \ln x$$ it is $$x\,(2 \ln x + 1)$$, which goes to 0, because a power beats the logarithm (lesson 8.6). The curve leaves along the axis.

The last one is the most extreme. $$e^{-1/x}$$ is 0.000045 at x = 0.1 and 0.0067 at x = 0.2. On paper it lies on the axis for a while and then rises as if it had started late. Many things in nature that need a push to start have this shape, among them the speed of a chemical reaction against the temperature.

{% include figure.html name="sk-edges" caption="Four ways to begin at the origin. The square root starts straight up. The product of x and its logarithm starts straight down. With a square in front it starts level. The last curve is so flat at the start that it seems to begin later." %}

Corners and points belong here too. $$\lvert x\rvert$$ has a kink at 0. $$x^{2/3}$$ has more than that: its slope $$\tfrac23 x^{-1/3}$$ goes to −∞ on the left and to ∞ on the right, so the curve comes straight down, touches the axis and goes straight up again. Such a sharp point is called a **cusp**. It is the lowest point of the curve, and f′ = 0 does not find it. It is on the list of question 4 because f′ does not exist there.

### Step 7: A letter in the formula

Formulas in books and papers have letters where a homework problem has numbers. A letter stands for a whole family of curves, and there are two kinds of letters.

**Some letters change only the scale.** Take $$x\,e^{-ax}$$ with a > 0. Write it as

$$x\,e^{-ax} = \frac1a \cdot (ax)\,e^{-ax}$$

and put u = ax. It is the one curve $$u\,e^{-u}$$, with the horizontal axis measured in units of $$\tfrac1a$$ and the vertical axis as well. So for every a there is one hill and one point of inflection, and nobody has to look at five values of a to find that out. The hill of $$u\,e^{-u}$$ is at u = 1 with the height $$\tfrac1e$$. The hill of the family is at $$x = \tfrac1a$$ with the height $$\tfrac{1}{ae}$$.

**Some letters change the shape.** Take $$f(x) = x^3 - ax$$. The derivative is $$3x^2 - a$$.

- For a < 0 it is never 0. The curve rises all the way.
- For a = 0 it is 0 at one place, with a pause and no turn.
- For a > 0 there is a hill at $$-\sqrt{a/3}$$ and a valley at $$\sqrt{a/3}$$.

As a grows through 0, a hill and a valley are born together out of a level point of inflection, and they move apart. Going the other way they run into each other and are gone.

{% include figure.html name="sk-family" caption="Four members of one family, for a = −1, 0, 1 and 3. A hill and a valley appear together when a passes 0. The points of inflection all lie at the origin." %}

This is how hills and valleys usually come and go: in pairs, at a place where the slope and the bend are 0 at the same time. So the borders in such a family can be found by asking for both.

> In a smooth family a hill or a valley appears or disappears at a value of the letter for which $$f' = 0$$ and $$f'' = 0$$ have a common solution, or it runs off to an edge.

The second way is easy to overlook. The hill of $$x\,e^{-ax}$$ stands at $$\tfrac1a$$. Let a shrink to 0, and the hill gets higher and moves away without end. At a = 0 the curve is the line y = x, and there is no hill anywhere.

Before you sketch a family, try to turn its letters into scales. What is left after that is the letter that matters. For the function with two letters $$\tfrac{A\,x}{x^2 + B^2}$$ nothing is left at all: with x = Bu it is $$\tfrac{A}{B} \cdot \tfrac{u}{u^2 + 1}$$. For $$x^3 - ax$$ with positive a the same holds, by $$x = u\sqrt a$$, and only the sign of a is left. Problem 13 shows what follows: there are only three cubics.

### Step 8: When a computer draws

You will let a program draw most of your graphs. It computes the values at a few hundred places and joins them. That goes wrong in four ways, and the six questions tell you where to look.

- **The window is wrong.** Ask a program for $$x^3 e^{-x}$$ in the usual window from −10 to 10. At −10 the value is −22 million, so the program shrinks the vertical axis until that fits. You see a flat line that dives at the left end. The hill of 1.34 and all three changes of bend are there, thinner than the line. In the window from −1 to 10, with heights from −1 to 2, you see everything.
- **The steps are too wide.** The fitter's four speeds are the small version of it. A narrow hill, a narrow gap or a fast wave falls between two samples.
- **A gap is joined.** The last sample before a vertical asymptote is far up and the next one far down, and the program draws a line between them. It looks like a very steep piece of the curve, and it is nothing.
- **The values are wrong.** Near a place where two almost equal numbers are subtracted, rounding makes a smooth curve look like grass, or like a constant. Lesson 8.2 had examples.

{% include figure.html name="sk-window" caption="The same function twice. Left: in the window from −10 to 10 the height of the picture is 22 million, and the curve looks like a line with one bend. Right: a window that was chosen from the marks of Step 4." %}

So sketch first and plot afterwards. The list of marks gives the window: a little more than the span from the first mark to the last, and heights from a little below the lowest marked value to a little above the highest. If the plot then disagrees with the sketch, one of them has a mistake, and it is not always yours.

**Where the method stops.** The equation f′ = 0 may have no solution that you can write down. Then the skeleton tells you how many to expect and between which places, and you bracket them as in lesson 8.7. The formula may have so many features that no drawing can show them, like $$\sin\tfrac1x$$ near 0. And small does not mean harmless: $$x + \tfrac{1}{50}\sin(100x)$$ looks like a straight line in every sensible window, and its slope swings between −1 and 3.

## Where the formula comes from

There is no new formula in this lesson. There are rules that say "must", and each has a proof of a few lines.

**One test value for each piece is enough.** Suppose that f′ is continuous on a piece and never 0 there. If it were positive at one place and negative at another, then by the intermediate value theorem of lesson 8.7 it would be 0 in between. So it keeps one sign. The same holds for f″. This is why the marks must include the places where a derivative does *not* exist: across such a place nothing is promised. That the curve really rises where f′ > 0 is the sentence that lesson 9.14 will prove.

**A lowest point between two walls.** Let f be continuous on an open interval and go to ∞ at both ends. Take any value of f, say f(p) = 7. Close enough to each end all values are above 7, so whatever lies below 7 lies on a closed interval in the middle. There the extreme value theorem of lesson 8.9 gives a smallest value. It is at most 7, so it is the smallest of all. It does not lie at an edge, and by Fermat's theorem f′ is 0 there, if it exists.

**A hill between two returns.** Let f go to the level L at both ends and be above L at some place p. Close enough to each end the values are nearer to L than f(p) is. So the largest value is taken on a closed interval in the middle, by the same argument.

**A change of bend between a hill and the next valley.** At the hill a and at the valley b the slope is 0, and between them the curve falls, so f′ is negative there. A function that is 0 at both ends of an interval and negative inside has a lowest value inside, at some c. So f′ falls before c and rises after it, at least close to c. That means: f″ goes from negative to positive, and the bend changes from dome to bowl. The point c is the steepest place of the descent.

**A change of bend on the way to a level.** Behind the hill at a the slope is negative. Far out f settles to L, so from x to x + 1 it changes by less and less, and the average slope over such a stretch goes to 0. So f′ starts at 0, is negative for a while, and comes back as near to 0 as you like. Again it has a lowest value in between, and there the bend changes. (That a derivative takes its average slope somewhere on the stretch is the mean value theorem, the subject of the next lesson.)

**Where a hill meets a valley.** Let f belong to a family with the letter a. If f′(x) = 0 and f″(x) ≠ 0 for some value of a, then the graph of f′ crosses the axis at x with a slope that is not 0. Change the letter a little, and the graph of f′ moves very little, so it still crosses, very near to x. A hill stays a hill. As long as it stays within a bounded stretch, it can only disappear, or appear, where the crossing becomes a touching, and there f″ is 0 as well. Lesson 9.8 used the same argument for an equation whose solution moves with a number in it.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Everything in this lesson is one sentence used many times: something that goes from one state to the other has to pass the border between them. Between plus and minus lies a zero. Between falling and rising lies a level place. Between dome and bowl lies a point of inflection. So look at the edges first, where the state is easy to see, and ask which borders the curve has to cross.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The motor that would not start

Most saws, lifts and pumps are driven by a kind of motor in which a magnetic field runs round and drags the rotor behind it. The rotor always lags a little. The **slip** s says by how much: s = 0 means that it turns as fast as the field, s = 1 means that it stands still, and a negative s means that something drives it faster than the field. A simple model for the turning force of one such motor, in newton metres, is

$$T(s) = \frac{800\,s}{1 + 25\,s^2} \qquad \text{for } -1 \le s \le 1$$

**Asked.** Sketch T. Then use the sketch: at which slip does the motor run under a load of 60 newton metres? What happens with a load of 90? Can it start against a load of 40?

**Plan.** The six questions in order. The story is read off the finished curve.

**Work.**

*1. Where does it live?* The bottom is at least 1, so there is no gap. The story ends at −1 and 1. T(−s) = −T(s): the function is odd. Work on the right and turn the result round.

*2. Zero and sign.* It is 0 only at 0, and positive for s > 0.

*3. The edges.* Near 0 the bottom is nearly 1 and T is nearly 800s, a steep line. For large s the 1 hardly counts, and T is nearly $$\tfrac{800s}{25s^2} = \tfrac{32}{s}$$. The story stops at s = 1, with $$T(1) = \tfrac{800}{26} = 30.8$$.

*What must be there.* The formula goes from 0 up and back towards 0. So there is a hill on the right, and behind it a change of bend. By the half turn there is a valley on the left, with a change of bend before it. And look at the start. To the right of 0 the bottom is more than 1, so the curve stays below the line 800s with which it begins. It bends down from it, like a dome. By the half turn it is a bowl to the left of 0, so 0 is a third point of inflection.

*4. Rise and fall.* By the quotient rule

$$T'(s) = \frac{800\,(1 - 25s^2)}{(1 + 25s^2)^2}$$

It is 0 at s = 0.2 and s = −0.2, positive between them and negative outside. The top is $$T(0.2) = \tfrac{160}{2} = 80$$.

*5. Bend.* Differentiate once more and take out the common factor:

$$T''(s) = \frac{40{,}000\,s\,(25s^2 - 3)}{(1 + 25s^2)^3}$$

It is 0 at 0 and at $$s = \pm\tfrac{\sqrt3}{5} = \pm 0.346$$, with $$T(0.346) = 40\sqrt3 = 69.3$$. The slope there is −100.

*6. Do the answers agree?* One hill, one valley, three points of inflection, as was forced. ✓

{% include figure.html name="sk-motor" caption="The turning force against the slip. A load is a horizontal line. The line at 60 meets the curve twice, once on the steep side and once behind the hill. The line at 90 does not meet it. On the left of 0 the machine is driven and works as a generator." %}

*A load of 60.* The motor runs steadily where its force equals the load. T(s) = 60 means $$1500s^2 - 800s + 60 = 0$$, so s = 0.090 or s = 0.443. Two answers, and only one of them is of any use. Suppose that the motor runs at 0.090 and the load drags it back a little. The slip grows, the curve rises there, the force grows, and the rotor is pulled forward again. At 0.443 the curve falls. A little more slip gives less force, so the rotor lags still more, and it comes to a halt. The motor can live only on the rising side.

*A load of 90.* The line lies above the hill. There is no steady speed. The slip grows, passes 0.2, and from there the force even falls. The motor stops.

*A start against 40.* At rest s = 1, and the force is 30.8. The motor cannot start against 40, although it can carry 60 once it runs. That is why a circular saw is started first and pushed into the wood afterwards.

**Close.** *Test a value:* $$T(0.4) = \tfrac{320}{5} = 64$$, between 69.3 and 55.2, the value at 0.5. ✓ The label on such a motor gives one number, the 80 of the hill, and perhaps the 30.8. Everything that a user has to know about it, why it stalls suddenly and does not slow down gently, why it needs help to start, why it feeds power back when a lift goes down, is in the shape.

### Example 2: Your move. The lens and the wall

A magnifying glass brings the light of the sun together 10 centimetres behind it. Hold it u centimetres from a lamp, with u > 10, and it throws a sharp picture of the lamp on a wall at the distance $$v = \tfrac{10u}{u - 10}$$ behind the glass. That is the lens formula of lesson 3.7, solved for v. How far is the lamp from the wall?

- (a) Show that the distance from the lamp to the wall is $$D(u) = \dfrac{u^2}{u - 10}$$.
- (b) Answer the first three questions for the formula, for all u. Draw the skeleton. What must be there?
- (c) Find the hill, the valley and the bends, and finish the sketch.
- (d) The lamp stands 45 centimetres from the wall. Where can you hold the glass? What about 60 centimetres, and what about 35?
- (e) For 0 < u < 10 the formula gives negative distances. What do you see through the glass then?

<details class="check" markdown="1">
<summary>Part (a): one fraction</summary>

$$D = u + v = \frac{u\,(u - 10) + 10u}{u - 10} = \frac{u^2}{u - 10}$$

</details>

<details class="check" markdown="1">
<summary>Part (b): the edges</summary>

*Where it lives.* Everywhere except at u = 10. It is neither even nor odd. (A symmetry about another place shows itself in part (c).)

*Zero and sign.* It is 0 only at 0. The top is never negative, so D has the sign of the bottom: negative for u < 10 (except for the 0 at u = 0), positive for u > 10.

*Near the gap.* Put u = 10 into the top: D is nearly $$\tfrac{100}{u - 10}$$. Up without end on the right, down without end on the left.

*Far out.* Divide: $$\tfrac{u^2}{u - 10} = u + 10 + \tfrac{100}{u - 10}$$. (Multiply back: $$(u - 10)(u + 10) = u^2 - 100$$, and 100 more is the top.) So the curve has the slant asymptote y = u + 10. It lies above it on the right and below it on the left.

*What must be there.* On the right it is ∞ at both ends, so there is a valley. On the left it is −∞ at both ends, so there is a hill. The top is never negative, so that hill can only be the point (0, 0).

</details>

<details class="check" markdown="1">
<summary>Part (c): the middle</summary>

Differentiate the divided form. It is the easier one:

$$\begin{aligned} D'(u) &= 1 - \frac{100}{(u - 10)^2} \\[4pt] D''(u) &= \frac{200}{(u - 10)^3} \end{aligned}$$

D′ = 0 means $$(u - 10)^2 = 100$$, so u = 0 or u = 20. The valley is at (20, 40) and the hill at (0, 0). D″ is never 0. It is positive on the right, a bowl, and negative on the left, a dome. The bend changes across the gap, but a point of inflection is a point of the curve, and there is none.

*A check by symmetry.* Put w = u − 10 into the divided form: $$D = 20 + w + \tfrac{100}{w}$$. The part $$w + \tfrac{100}{w}$$ is odd. So the graph looks the same after half a turn about the point (10, 20), where the gap and the slant asymptote cross. Half a turn takes the valley (20, 40) to (0, 0), and that is the hill. ✓

{% include figure.html name="sk-lens" caption="The distance from the lamp to the wall against the distance from the lamp to the glass. Dashed: the slant asymptote and the gap. A wall at 45 centimetres is met twice, a wall at 40 once, and a wall at 35 never." %}

</details>

<details class="check" markdown="1">
<summary>Part (d): three walls</summary>

A wall at the distance d is a horizontal line. $$\tfrac{u^2}{u - 10} = d$$ means $$u^2 - du + 10d = 0$$, so

$$u = \frac{d \pm \sqrt{d^2 - 40d}}{2}$$

For d = 45 the root is $$\sqrt{225} = 15$$: hold the glass 15 or 30 centimetres from the lamp. For d = 60 it is $$\sqrt{1200} = 34.64$$: 12.7 or 47.3 centimetres. For d = 35 the number under the root is negative. There is no place, and the sketch said so at once: the line lies below the valley. If the wall is nearer than 40 centimetres, the picture is blurred wherever you hold the glass.

The two places add up to d. They are one arrangement and its reverse: for 15 the wall is 30 behind the glass, and for 30 it is 15. In the first case the picture of the lamp is twice as large as the lamp, in the second half as large.

</details>

<details class="check" markdown="1">
<summary>Part (e): the other branch</summary>

For u between 0 and 10, v is negative and larger in size than u. There is no picture on any wall. The light seems to come from a place on the *same* side of the glass as the lamp, farther away than the lamp. For u = 5: $$v = \tfrac{50}{-5} = -10$$, so D = −5. Hold the glass 5 centimetres above a page, and you see the letters 5 centimetres below the page, and larger. This branch is the magnifying glass in its usual use. The formula knew about it.

For u < 0 there is nothing to be seen: a lamp cannot stand at a negative distance.

**Close.** Take a magnifying glass, a lamp and a wall, and try it. With four times the focal length between lamp and wall there is one sharp place in the middle. With more there are two. Opticians measure lenses in this way: they push the wall in until the two places become one, and divide the distance by 4.

</details>

### Example 3: Off the usual path. Two averages, one hill

In a certain country the women are 163 centimetres tall on average and the men 176. In each group the heights spread around the average in the shape of a bell: the number of people of height x is proportional to $$e^{-(x - m)^2/(2 \cdot 7^2)}$$, where m is the average of the group. (The 7 is the standard deviation, the typical distance from the average. Stage 14 explains why the bell has this formula.) There are as many women as men. Sketch the curve for all adults together.

**The wrong turn.** "Two groups, two averages, two hills: one at 163 and one at 176, with a valley between them." Nearly everybody draws that, and there are textbooks that print it.

**How to notice.** Ask what is *forced*. The sum of the two bells is positive and goes to 0 at both ends. So one hill is forced. Nothing in the list of Step 5 forces a second one. That two parts of a sum have their hills at different places says nothing about the number of hills of the sum. So the question is open, and it has to be computed.

**The way back.** Put the middle at 0 and measure in units of 7 centimetres: $$t = \tfrac{x - 169.5}{7}$$. The averages lie at −d and d with $$d = \tfrac{6.5}{7} = 0.929$$, and the curve is

$$f(t) = e^{-(t - d)^2/2} + e^{-(t + d)^2/2}$$

*Symmetry.* f(−t) = f(t). The function is even and smooth, so it is level at 0. The middle is a hill or a valley, and everything hangs on that.

*Hill or valley?* Each bell $$g(t) = e^{-(t - d)^2/2}$$ has the derivative −(t − d) g(t), and once more with the product rule $$g'' = \left[(t - d)^2 - 1\right] g$$. At t = 0 both bells give the same, so

$$f''(0) = 2\,(d^2 - 1)\,e^{-d^2/2}$$

**The sign depends on whether d is larger than 1.** For d = 0.929 it is negative: the middle is a hill.

*Could there be others?* f′(t) = 0 means

$$(t - d)\,e^{-(t - d)^2/2} + (t + d)\,e^{-(t + d)^2/2} = 0$$

Divide by $$e^{-(t^2 + d^2)/2}$$. What is left of the exponentials is $$e^{td}$$ and $$e^{-td}$$:

$$\begin{aligned} t\left(e^{td} + e^{-td}\right) &= d\left(e^{td} - e^{-td}\right) \\[4pt] t &= d \tanh(td) \end{aligned}$$

For positive z, tanh z is less than z (lesson 9.7: the slope of tanh starts at 1 and falls). So for t > 0 the right side is less than d · td = d²t. If d is at most 1, that is at most t, and the two sides cannot be equal. The middle is the only level place.

So there is one hill, at 169.5 centimetres, exactly half-way between the averages. It is broad and flat on top. At 163 and at 176 the curve is only 9 per cent lower.

{% include figure.html name="sk-heights" caption="Two bells, dashed, and their sum. Left: averages 13 centimetres apart, with a spread of 7. The sum has one flat hill. Right: averages 21 centimetres apart with the same spread. Now there are two hills and a valley." %}

**Close.** The letter d is one that changes the shape, and the border is d = 1. The averages must be more than *two* standard deviations apart, here more than 14 centimetres, before a second hill appears. In 2002 three statisticians asked the same question about young adults in the United States, whose averages and spreads are much like the ones here. They came to the same answer: the gap between women and men is not wide enough for two hills.

The lesson for everyday use has two sides. Two groups need not show as two hills. And one hill does not prove that there is only one group.

## What people get wrong

- **Differentiating first.** Two derivatives and four quadratic equations later, the drawing still has no left end. *How to notice:* you have the coordinates of points and cannot say what the curve does far out or near a gap. Do the first three questions first.
- **Making a hill out of every zero of f′ and a bend out of every zero of f″.** *How to notice:* you have no sign for the pieces on both sides. A zero is a candidate. Only a change of sign counts.
- **Forgetting the places where f or f′ does not exist.** Across a gap a curve can change from falling to rising without a level place, and at a kink or a cusp as well. *How to notice:* the marks on your line come only from equations "= 0".
- **"It rises everywhere, so f(−1) < f(1)."** $$-\tfrac1x$$ has a positive derivative wherever it exists, and it is 1 at −1 and −1 at 1. *How to notice:* there is a gap between the two places. "Rises" holds for each piece alone.
- **A hill that runs into a level without a change of bend.** A dome that goes on being a dome crosses every level and falls for ever. *How to notice:* follow your drawing with a finger from the hill to the right edge. If you never change the direction in which you steer, the curve is not going to a level.
- **Coming in from the wrong side.** "It tends to 2" has two pictures. *How to notice:* you did not compute one value far out. One is enough: f(100), or the sign of the next term.
- **Drawing the curve away from an asymptote that it may cross.** Only a vertical asymptote cannot be crossed by a formula of this kind. *How to notice:* solve f(x) = L before you join up.
- **Believing the plot.** *How to notice:* the plot shows nothing, or something too simple, or a vertical line. Change the window and the number of samples, and see what stays.
- **A sketch without numbers.** A drawing with a hill that has no coordinates cannot be checked by anybody. Write the numbers at the marks, and only there.

## Your turn

Thirteen problems. Work each one on paper before you open its solution. "Sketch" always means: answer the six questions, and write the numbers at the marks.

### Warm-up

**1.** Only the first three questions, without a derivative. For each function give the domain and any symmetry, the zeros and the signs, and what happens at each edge. Then say which hills and valleys must be there.

- (a) $$\dfrac{12x - x^3}{8}$$
- (b) $$\dfrac{4x^2}{x^2 + 3}$$
- (c) $$\dfrac{x^2 + 5}{x - 2}$$
- (d) $$\dfrac1x - \dfrac{1}{x^2}$$
- (e) $$x^2 e^{-x}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Defined everywhere, odd. $$\tfrac{x\,(12 - x^2)}{8}$$ is 0 at 0 and at $$\pm\sqrt{12} = \pm 3.46$$. Positive for x < −3.46, negative from there to 0, positive from 0 to 3.46, negative after that. Far out −x³ rules: ∞ on the left, −∞ on the right. Between two zeros the curve has to turn: a valley between −3.46 and 0, a hill between 0 and 3.46.

(b) Defined everywhere, because the bottom is at least 3. Even. 0 only at 0, positive elsewhere. Far out it goes to 4, from below, since $$\tfrac{4x^2}{x^2 + 3} = 4 - \tfrac{12}{x^2 + 3}$$. The lowest value 0 is taken at 0, so there is a valley there.

(c) Gap at 2, neither even nor odd. The top is at least 5, so there is no zero. Negative for x < 2, positive for x > 2. Near 2 it is nearly $$\tfrac{9}{x - 2}$$: ∞ on the right, −∞ on the left. Division gives $$x + 2 + \tfrac{9}{x - 2}$$, so y = x + 2 is a slant asymptote, with the curve above it on the right and below it on the left. On the right ∞ at both ends: a valley. On the left −∞ at both ends: a hill. There is a symmetry about another place than 0: with w = x − 2 the formula is $$4 + w + \tfrac9w$$, so half a turn about (2, 4) changes nothing. The hill is the valley, turned.

(d) $$\tfrac{x - 1}{x^2}$$. Gap at 0, no symmetry. 0 at x = 1. Negative before 1 (on both sides of the gap), positive after 1. Near 0 the lowest power rules, and that is $$-\tfrac{1}{x^2}$$: −∞ on both sides. Far out $$\tfrac1x$$ rules: 0 from above on the right, 0 from below on the left. On the right the curve comes up through 0 and goes back to 0, so there is a hill beyond 1. On the left it goes from 0 down to −∞, and nothing is forced.

(e) Defined everywhere, no symmetry. 0 only at 0, positive elsewhere. Far left both factors are large: ∞. Far right the exponential wins: 0 from above. The value 0 is the lowest, so there is a valley at 0. On the right the curve leaves 0 and returns to 0: a hill.

**Check.** One value for each: (a) f(1) = 1.375, positive ✓. (b) f(10) = 3.88, just below 4 ✓. (c) f(0) = −2.5 ✓. (d) f(−1) = −2 ✓. (e) f(10) = 100 · 0.0000454 = 0.0045 ✓.

**Answer:** (a) A valley and a hill. (b) A valley at 0. (c) A hill on the left branch and a valley on the right one. (d) A hill beyond 1. (e) A valley at 0 and a hill to the right of it.

</details>

**2.** Now finish the five sketches: find the exact places and heights of the hills, valleys and points of inflection. Compare the number of hills and valleys with what you said was forced.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$f' = \tfrac{12 - 3x^2}{8}$$, 0 at ±2. Valley (−2, −2), hill (2, 2). $$f'' = -\tfrac{6x}{8}$$, inflection at (0, 0).

(b) $$f' = \dfrac{24x}{(x^2 + 3)^2}$$, 0 only at 0. $$f'' = \dfrac{72\,(1 - x^2)}{(x^2 + 3)^3}$$, 0 at ±1. Valley (0, 0), points of inflection (−1, 1) and (1, 1).

(c) From the divided form: $$f' = 1 - \tfrac{9}{(x - 2)^2}$$, 0 where x − 2 = ±3. Hill (−1, −2), valley (5, 10). $$f'' = \tfrac{18}{(x - 2)^3}$$ is never 0: no point of inflection, a dome on the left and a bowl on the right.

(d) $$f' = -\tfrac{1}{x^2} + \tfrac{2}{x^3} = \tfrac{2 - x}{x^3}$$. 0 at x = 2, plus before (for x > 0), minus after: hill $$(2, \tfrac14)$$. For x < 0 the top is positive and the bottom negative, so f falls there all the way. $$f'' = \tfrac{2}{x^3} - \tfrac{6}{x^4} = \tfrac{2(x - 3)}{x^4}$$: inflection at $$(3, \tfrac29)$$.

(e) $$f' = x\,(2 - x)\,e^{-x}$$: valley (0, 0), hill $$(2, 4e^{-2}) = (2, 0.541)$$. $$f'' = (x^2 - 4x + 2)\,e^{-x}$$, 0 at $$2 \pm \sqrt2$$: inflections at (0.586, 0.191) and (3.414, 0.384).

{% include figure.html name="sk-five" caption="The five sketches of Problems 1 and 2." %}

**Check.** The counts agree with the forced ones in all five cases. And the forced changes of bend are there: in (d) one behind the hill, in (e) one between valley and hill and one behind the hill, in (b) one on each way to the level 4.

**Answer:** (a) Valley (−2, −2), hill (2, 2), inflection (0, 0). (b) Valley (0, 0), inflections (±1, 1). (c) Hill (−1, −2), valley (5, 10). (d) Hill (2, 1/4), inflection (3, 2/9). (e) Valley (0, 0), hill (2, 0.541), inflections at 0.586 and 3.414.

</details>

**3.** A function f is smooth everywhere. This is all that is known about it.

- f(−2) = 0, f(0) = 4, f(3) = −1.
- f → −∞ on the far left, and f → 2 on the far right.
- f′ is positive for x < 0, negative from 0 to 3, positive for x > 3.
- f″ is negative for x < 1 and positive for x > 1.

Tasks:

- (a) The first three lines are certain. The line about f″ is somebody's guess, and it cannot be true together with the others. Why not?
- (b) Repair it with one more number of your choice, and sketch f.
- (c) How many zeros has f?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Look at the far right. Beyond 3 the curve rises to the level 2. It starts in a valley, as a bowl. If it stayed a bowl for every x > 1, its slope would go on growing, and the curve would rise without end instead of settling. So the bend has to change once more, to the right of 3. (Had the level 2 been the guess, there would be another way out: a bowl for ever, which rises to ∞. A contradiction says that the lines do not fit together. It does not say which of them is wrong.)

(b) For instance: f″ is negative for x < 1, positive from 1 to 5, and negative for x > 5. Then the chain is: rises and flattens up to the hill (0, 4), falls and steepens to 1, falls and flattens to the valley (3, −1), rises and steepens to 5, rises and flattens towards 2.

{% include figure.html name="sk-repair" caption="One curve with the repaired list. The third change of bend lies to the right of the valley. Where exactly was our choice." %}

(c) Three. One at −2. One between 0 and 3, where f falls from 4 to −1. One beyond 3, where f rises from −1 towards 2. On each of the three pieces f only rises or only falls, so there is at most one on each.

**Check.** Count the features by the rules: hill, valley, level. Between hill and valley one change of bend, between the valley and the level another. That makes two, at 1 and at 5. ✓

**Answer:** (a) The statement about f″: a bowl for ever cannot settle at a level. (b) One more change of bend beyond 3. (c) Three zeros.

</details>

**4.** The four graphs belong to four of these six functions:

$$\frac{1}{1 + x^4} \qquad \frac{x}{1 + x^2} \qquad \frac{x^2}{1 + x^2}$$

$$\frac{x^2}{1 + x^4} \qquad \frac{x^3}{1 + x^2} \qquad \frac{x^3}{1 + x^4}$$

{% include figure.html name="sk-match" caption="Four graphs, A to D." %}

Match them without computing a derivative. Use only what rules near 0 and what rules far out.

<details class="check" markdown="1">
<summary>Solution</summary>

Near 0 the bottom is nearly 1, so the top rules. Far out the bottom is nearly its highest power.

| function | near 0 | far out |
| --- | --- | --- |
| $$\tfrac{1}{1 + x^4}$$ | 1, very flat | $$\tfrac{1}{x^4}$$ |
| $$\tfrac{x}{1 + x^2}$$ | x | $$\tfrac1x$$ |
| $$\tfrac{x^2}{1 + x^2}$$ | x² | 1 |
| $$\tfrac{x^2}{1 + x^4}$$ | x² | $$\tfrac{1}{x^2}$$ |
| $$\tfrac{x^3}{1 + x^2}$$ | x³ | x |
| $$\tfrac{x^3}{1 + x^4}$$ | x³ | $$\tfrac1x$$ |

A is odd, very flat at 0, and grows like a straight line: $$\tfrac{x^3}{1 + x^2}$$.

B is even, touches the axis at 0 like a parabola and returns to the axis: $$\tfrac{x^2}{1 + x^4}$$.

C is even, touches the axis at 0 and settles at 1: $$\tfrac{x^2}{1 + x^2}$$.

D is odd and returns to the axis slowly. Two functions do that, $$\tfrac{x}{1 + x^2}$$ and $$\tfrac{x^3}{1 + x^4}$$. They differ at 0: the first passes through with the slope 1, the second is level there. D is level: $$\tfrac{x^3}{1 + x^4}$$.

**Check.** At x = 1 all six functions are $$\tfrac12$$, so the point (1, ½) is on all four graphs and tells nothing. A value at 2 does: 1.6, 0.235, 0.8 and 0.471. ✓

**Answer:** A: x³/(1 + x²). B: x²/(1 + x⁴). C: x²/(1 + x²). D: x³/(1 + x⁴).

</details>

**5.** Each statement is wrong. Say why, or give a function that shows it, and correct the statement.

- (a) "f is smooth everywhere. It has hills at 1 and at 4 and no other level place."
- (b) "f is smooth everywhere, goes to 3 at both ends, and f(0) = 5. The equation f′(x) = 0 has no solution."
- (c) "f′ is positive everywhere, so the curve crosses the x-axis."
- (d) "The bottom of the fraction is 0 at x = 3, so there is a vertical asymptote."
- (e) "f is positive everywhere and f″ is negative everywhere."

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Between two hills of a smooth curve there is a valley, and it is level. Correct: there is at least one more level place between 1 and 4.

(b) The curve leaves the level 3, is at 5, and returns. So it has a highest point, and there f′ = 0. Correct: there is at least one solution.

(c) $$e^x$$ rises everywhere and never crosses. Correct: it crosses *at most once*. To cross at all it must also have values of both signs.

(d) $$\tfrac{x^2 - 9}{x - 3}$$ is x + 3 with a hole. Correct: there is an asymptote if the top is not 0 there. If the top is 0 as well, factor first.

(e) There is no such function on the whole line. A dome lies below each of its tangents. If f′ is not 0 at some place, the tangent there is a slanting line, and it goes below the axis on one side. The curve lies below the tangent, so it goes below the axis too. And f′ cannot be 0 everywhere, because then f″ would be 0. Correct: a curve that is a dome everywhere takes negative values. On a *part* of the line the statement is possible: $$\sqrt x$$ for x > 0.

**Check.** For (e) try to draw one. A bridge over the axis comes down on at least one side.

**Answer:** (a) A valley is missing. (b) The highest point is level. (c) At most one crossing, perhaps none. (d) It can be a hole. (e) Impossible on the whole line.

</details>

### In the wild

**6.** A small magnet falls through a ring of copper wire that is connected to a voltmeter. Take the radius of the ring as the unit of length. If the magnet passes the centre of the ring at the time t = 0 and moves one radius in each unit of time, the field that goes through the ring is, in suitable units,

$$g(t) = \frac{1}{(1 + t^2)^{3/2}}$$

This is the curve of a single ring from lesson 9.10, Problem 11. The voltage in the wire is the rate at which the field falls: U = −g′.

- (a) Sketch g. Lesson 9.10 found its second derivative: $$g'' = \tfrac{3\,(4t^2 - 1)}{(1 + t^2)^{7/2}}$$.
- (b) Sketch U on the same time axis. When is the voltage 0, and when is it largest? What have the marks of U to do with the marks of g?
- (c) A real magnet gets faster as it falls. How does that change the picture?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Defined everywhere, even, positive. 0 is the level at both ends, so there is a hill, and by symmetry it is at 0, with the height 1. The bend changes at $$t = \pm\tfrac12$$, with $$g = 1.25^{-3/2} = 0.716$$. Two changes were forced, one on each way down, and there are two.

(b) $$U(t) = -g'(t) = \dfrac{3t}{(1 + t^2)^{5/2}}$$. It is odd, 0 only at 0, positive after 0. Near 0 it is nearly 3t. Far out it is nearly $$\tfrac{3}{t^4}$$. So a hill on the right and a valley on the left are forced.

U is largest where g falls most steeply. That is the point of inflection of g. So the hill of U is at $$t = \tfrac12$$, and no new derivative is needed: $$U(\tfrac12) = \tfrac{1.5}{1.25^{5/2}} = 0.859$$. In the same way the zero of U belongs to the hill of g. The voltmeter swings to one side while the magnet comes, is at 0 when the magnet is in the middle and the field is strongest, and swings to the other side while the magnet leaves.

{% include figure.html name="sk-coil" caption="Above: the field through the ring. Below: the voltage. The hill of the field stands over the zero of the voltage, and the points of inflection stand over its hill and its valley." %}

(c) The second half of the event happens faster than the first. Along the time axis the right half is squeezed. The field runs through the same values in less time, so its rate is larger: the second swing is shorter and *higher* than the first. (The areas under the two swings are equal, because the field rises by 1 and falls by 1. Stage 10 makes that exact.)

**Check.** Between t = 0.49 and 0.51 the field falls from 0.7241 to 0.7070, by 0.0171 in 0.02 units of time, which is about 0.86. ✓

**Answer:** (a) A hill (0, 1) with changes of bend at ±½. (b) U = 3t/$$(1+t^2)^{5/2}$$: zero at 0, hill of 0.859 at ½, valley at −½. The marks of g are the zeros and hills of U. (c) The second swing is shorter and higher.

</details>

**7.** A planet or a comet moves round the Sun. For its distance r from the Sun there is a famous reduction: the distance changes as if a small ball were rolling, without friction, in a landscape with the height

$$V(r) = \frac{1}{r^2} - \frac2r \qquad (r > 0)$$

in units that fit the body. The second term is the pull of the Sun. The first comes from the motion around the Sun, which keeps the body from falling in. The ball has a fixed total energy E, and it can only be where V(r) ≤ E.

- (a) Sketch V.
- (b) Where can the body be if E = −0.75? What kind of path is that? And if E = −1?
- (c) What happens for E = 0.5?
- (d) Why does the body never fall into the Sun, although the pull becomes stronger and stronger near it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Near 0 the lower power, $$\tfrac{1}{r^2}$$, rules: ∞. Far out $$-\tfrac2r$$ rules: 0 from below. $$V = \tfrac{1 - 2r}{r^2}$$ is 0 at $$r = \tfrac12$$, positive before, negative after. It goes through 0 and comes back to 0 from below, so there is a valley beyond ½ and a change of bend behind it.

$$\begin{aligned} V'(r) &= -\frac{2}{r^3} + \frac{2}{r^2} = \frac{2\,(r - 1)}{r^3} \\[4pt] V''(r) &= \frac{6}{r^4} - \frac{4}{r^3} = \frac{2\,(3 - 2r)}{r^4} \end{aligned}$$

The valley is at (1, −1), the point of inflection at $$(1.5, -\tfrac89)$$.

{% include figure.html name="sk-planet" caption="The landscape for the distance from the Sun. A body with the energy −0.75 swings to and fro between two distances. A body with an energy above 0 comes in once, turns at the steep wall and leaves for ever." %}

(b) $$\tfrac{1}{r^2} - \tfrac2r = -0.75$$ means $$0.75r^2 - 2r + 1 = 0$$, so $$r = \tfrac{2 \pm 1}{1.5}$$: 0.667 and 2. The body moves between these two distances, in and out, while it goes round. That is a planet on an ellipse. For E = −1 there is only the bottom of the valley: r is always 1, a circle.

(c) The line at 0.5 meets the curve once, on the steep wall: $$0.5r^2 + 2r - 1 = 0$$ gives $$r = -2 + \sqrt6 = 0.449$$. The body comes from far away, gets as near as 0.449, turns and leaves. That is a comet that comes only once.

(d) Near 0 the first term wins over the second, because it has the higher power in the bottom. Any energy, however large, is met by the wall at some small r. The body can get as close as you like if it is fast enough, but it cannot reach 0. (If it does not go round the Sun at all and falls straight, the first term is missing, and so is the wall. And the formula treats the Sun as a point. The real one has a radius, and a comet whose nearest distance is smaller than that does hit it.)

**Check.** V(2) = 0.25 − 1 = −0.75 ✓, V(⅔) = 2.25 − 3 = −0.75 ✓.

**Answer:** (a) Wall at 0, zero at ½, valley (1, −1), inflection (1.5, −8/9), level 0 from below. (b) Between 0.667 and 2, an ellipse. For −1 a circle. (c) It comes in to 0.449 and leaves for good. (d) The first term rules near 0.

</details>

**8.** Before you let a program draw a function, choose the window. For each function say what the usual window, x from −10 to 10, shows, find the marks, and choose a window that shows all of them.

- (a) $$x^3 - 0.03x$$
- (b) $$0.01x^3 - 3x$$
- (c) $$x\,e^{-50x}$$
- (d) $$x + \dfrac{0.0001}{x}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The usual window shows x³. The marks: zeros at 0 and $$\pm\sqrt{0.03} = \pm 0.173$$. $$3x^2 = 0.03$$ gives x = ±0.1, with a hill of 0.002 at −0.1 and a valley of −0.002 at 0.1. Window: x from −0.25 to 0.25, heights from −0.006 to 0.006.

(b) The usual window shows a line that falls and flattens at both ends, and the reader does not learn that it turns. The marks: $$0.03x^2 = 3$$ gives x = ±10, right at the border of the window, with the heights 20 and −20. The zeros are at $$\pm\sqrt{300} = \pm 17.3$$. Window: x from −22 to 22, heights from −50 to 50.

(c) At −10 the value is $$-10\,e^{500}$$, a number with more than 200 digits. The program gives up or shows a flat line. The marks: f′ = (1 − 50x) $$e^{-50x}$$ is 0 at x = 0.02, with a hill of $$\tfrac{0.02}{e} = 0.00736$$. The bend changes at 0.04. Window: x from −0.01 to 0.15, heights from −0.02 to 0.01.

(d) The usual window shows the line y = x. The gap at 0 is invisible, or a single spike appears if a sample lies very near to 0. The marks: $$1 - \tfrac{0.0001}{x^2} = 0$$ gives x = ±0.01, with a valley of 0.02 on the right and a hill of −0.02 on the left. Window: x from −0.05 to 0.05, heights from −0.08 to 0.08. There you see the two branches of a skeleton like the one of Step 3.

**Check.** All four are familiar curves in another scale: (a) and (b) are the cubic with a hill and a valley, (c) is $$u\,e^{-u}$$ with u = 50x, (d) is $$0.01\,(u + \tfrac1u)$$ with u = 100x. ✓

**Answer:** (a) ±0.25 by ±0.006. (b) ±22 by ±50. (c) −0.01 to 0.15 by −0.02 to 0.01. (d) ±0.05 by ±0.08. Other windows of about this size are as good.

</details>

**9.** A theatre plans a campaign for its new season. The manager knows from experience that a little advertising goes unnoticed, a lot is noticed by everybody, and in between there is a steep part. With x thousand euros of advertising the extra takings, in thousands of euros, are about

$$R(x) = \frac{90\,x^2}{x^2 + 9}$$

- (a) Sketch R for x ≥ 0. Where is one more euro of advertising worth most?
- (b) The profit of the campaign is P(x) = R(x) − 10x. Sketch P without solving P′ = 0: use the start, the far end and the zeros. What must be there?
- (c) Find the best sum to within a hundred euros.
- (d) A committee wants to be careful and proposes to begin with 500 euros "and see whether it works". What does your sketch say?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) R(0) = 0. Near 0 it is nearly 10x², a bowl. Far out it goes to 90 from below. It rises all the way, $$R' = \tfrac{1620x}{(x^2 + 9)^2}$$, and it goes from bowl to dome once: this is the function (b) of Problem 1 in another scale. The bend changes where $$x = \sqrt3 = 1.73$$, with R = 22.5. There the next euro brings most: $$R'(1.73) = \tfrac{2806}{144} = 19.5$$ euros.

(b) Near 0 the lowest power rules, and that is −10x. So P starts *downwards*. Far out P is nearly 90 − 10x, downwards again. Zeros: x = 0, and $$\tfrac{90x}{x^2 + 9} = 10$$, so $$x^2 - 9x + 9 = 0$$ and $$x = \tfrac{9 \pm \sqrt{45}}{2}$$: 1.15 and 7.85. P is negative from 0 to 1.15, positive up to 7.85, and negative after that. So there is a valley between 0 and 1.15 and a hill between 1.15 and 7.85.

{% include figure.html name="sk-campaign" caption="The profit of the campaign. It begins with a loss, and a small campaign is worse than none." %}

(c) P′(x) = 0 means $$1620x = 10\,(x^2 + 9)^2$$, or $$162x = (x^2 + 9)^2$$. It has no simple solution. Bracket between 1.15 and 7.85:

| x | 4 | 4.1 | 4.2 |
| --- | --- | --- | --- |
| 162x | 648 | 664.2 | 680.4 |
| (x² + 9)² | 625 | 666.2 | 709.7 |

The sign changes between 4 and 4.1, close to 4.1. The best sum is about 4,100 euros, with P(4.1) = 58.6 − 41 = 17.6 thousand.

(d) At 0.5 the profit is 2.43 − 5 = −2.57 thousand, since 90 · 0.25 ÷ 9.25 = 2.43. That is almost exactly the bottom of the valley. The careful trial is the worst sum of all small ones, and it will "prove" that advertising does not work. Where the response starts as a bowl, half a measure is not half as good. Do nothing, or do enough.

**Check.** The product of the two zeros of P is 9 and their sum 9: 1.146 · 7.854 = 9.00 ✓.

**Answer:** (a) An S-curve from 0 to 90, steepest at 1,730 euros. (b) A valley between 0 and 1,150 and a hill between 1,150 and 7,850. (c) About 4,100 euros, with a profit of about 17,600. (d) 500 euros is close to the worst choice.

</details>

**10.** After heavy rain a farm chemical is washed into a stream. A sensor finds that the concentration starts at 0 and is highest after 2 hours, with 5 micrograms in a litre. Two people want to describe the event by a formula:

$$A(t) = \frac{20\,t}{t^2 + 4} \qquad B(t) = \frac{5e}{2}\,t\,e^{-t/2}$$

- (a) Show that both have their hill at (2, 5).
- (b) Compare the two at the start and far out. Which measurement would decide between them?
- (c) The sensor shows 1.7 after 12 hours. Fish are safe below 0.1. For how long is the stream not safe?
- (d) What is the lesson for somebody who chooses a formula because "it fits the peak"?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$A' = \dfrac{20\,(4 - t^2)}{(t^2 + 4)^2}$$ is 0 at t = 2, plus before and minus after. $$A(2) = \tfrac{40}{8} = 5$$. ✓ $$B' = \tfrac{5e}{2}\left(1 - \tfrac t2\right)e^{-t/2}$$ is 0 at t = 2, plus before and minus after. $$B(2) = 5e \cdot e^{-1} = 5$$. ✓

(b) At the start A is nearly 5t and B is nearly $$\tfrac{5e}{2}\,t = 6.80t$$. They differ by a third, but the curves are small there. Far out A is nearly $$\tfrac{20}{t}$$ and B falls like an exponential. That is a difference in kind.

| hours | 1 | 3 | 6 | 12 | 24 |
| --- | --- | --- | --- | --- | --- |
| A | 4.00 | 4.62 | 3.00 | 1.62 | 0.83 |
| B | 4.12 | 4.55 | 2.03 | 0.20 | 0.001 |

Up to 3 hours no sensor in a stream tells them apart. One reading after 12 hours does.

(c) 1.7 is close to 1.62 and far from 0.20, so A. Then A(t) = 0.1 means $$t^2 - 200t + 4 = 0$$, so $$t = 100 + \sqrt{9996} = 199.98$$. The stream is unsafe for about 200 hours, more than eight days. The skeleton gives it in one line: $$\tfrac{20}{t} = 0.1$$ at t = 200. With B the answer would have been 13.7 hours, by bracketing. A choice between two formulas with the same hill has moved the answer by more than a week.

(d) A hill fixes a place and a height, and many formulas share them. What the formula is used for lies elsewhere, here in the far end. Fit the part that you need, and look at the edges before you choose a family. The same warning holds for our own answer. The 200 hours rest on one reading after 12 hours, and from there to 200 hours A is again only a formula that fits. One reading at 12 hours was enough to reject B. It is not enough to trust A for eight days. Before anybody lets fish back in, measure again.

**Check.** $$A(200) = \tfrac{4000}{40{,}004} = 0.09999$$ ✓. For B at 13.7 hours: $$6.796 \cdot 13.7 \cdot e^{-6.85} = 93.1 \cdot 0.00106 = 0.099$$ ✓.

**Answer:** (a) Both are 5 at t = 2, with a change from plus to minus. (b) A falls like 20/t and B like an exponential. A reading after 12 hours decides. (c) A, and about 200 hours. (d) The same hill does not mean the same curve. Look at the edges.

</details>

### Stretch

**11.** Lesson 8.4 met the formula of van der Waals for the pressure of a gas in the volume V, $$p(V) = \tfrac{RT}{V - b} - \tfrac{a}{V^2}$$ for V > b. For one mole of carbon dioxide a = 3.64 and b = 0.0427, with V in litres, p in bar and R = 0.08314. The temperature T, in kelvins, is a letter that changes the shape.

- (a) What does p do at the two edges? What does that force, and what does it leave open?
- (b) Show that p′(V) = 0 means $$RT = q(V)$$ with $$q(V) = \dfrac{2a\,(V - b)^2}{V^3}$$.
- (c) Sketch q for V > b. For which temperatures has the pressure curve two level places, for which one, for which none?
- (d) Compute the border temperature for carbon dioxide, in degrees Celsius. (Subtract 273.15.)
- (e) At 280 kelvins the pressure falls to 41.8 bar at V = 0.095, rises to 57.2 at V = 0.185 and falls after that. Why can the middle part not be what a real gas does? What does the gas do instead?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Close to b the first term goes to ∞. Far out the first term is nearly $$\tfrac{RT}{V}$$ and beats $$\tfrac{a}{V^2}$$: 0 from above. A curve from ∞ to 0 can fall all the way. Nothing is forced. If it has a valley, it must have a hill behind it, so level places come in pairs.

(b)

$$p'(V) = -\frac{RT}{(V - b)^2} + \frac{2a}{V^3} = 0$$

Multiply by $$(V - b)^2$$ and move the first term to the other side.

(c) q is 0 at V = b, where it starts level because of the square. It is positive after that, and far out it is nearly $$\tfrac{2a}{V}$$, which goes to 0. So it has a hill. With the quotient rule, and the common factor $$(V - b)\,V^2$$ taken out,

$$\begin{aligned} q'(V) &= 2a \cdot \frac{2(V - b)V^3 - 3V^2(V - b)^2}{V^6} \\[4pt] &= \frac{2a\,(V - b)(3b - V)}{V^4} \end{aligned}$$

The only zero beyond b is V = 3b, plus before and minus after. The height there is $$q(3b) = \tfrac{2a \cdot 4b^2}{27b^3} = \tfrac{8a}{27b}$$.

Now read the question off this sketch. RT is a horizontal line. If it runs below the hill, it meets q twice: the pressure curve has a valley and a hill. If it touches the top, there is one level place, with a pause. Above the top there is none, and the pressure falls all the way.

{% include figure.html name="sk-gas" caption="Left: the function q. A temperature is a horizontal line, and each crossing is a level place of the pressure curve. Right: the pressure curves of carbon dioxide at 280 kelvins, at the border and at 330." %}

(d) $$T = \tfrac{8a}{27Rb} = \tfrac{29.12}{27 \cdot 0.08314 \cdot 0.0427} = 303.8$$ kelvins. That is 30.7 °C.

(e) Between 0.095 and 0.185 litres the formula says that the pressure *rises* when the gas gets more room. Such a gas would be unstable. A part of it that happens to spread a little pushes harder than its neighbours and spreads more. A real gas cannot stay in such a state. It splits into two parts, one dense and one thin: drops form. So the bump in the curve is the sign that the gas can become liquid. Above 30.7 °C the bump is gone, and no pressure makes drops form. The measured border is 31.0 °C.

**Check.** At V = 3b = 0.128 and T = 303.8 the pressure is $$\tfrac{25.26}{0.0854} - \tfrac{3.64}{0.01641} = 295.8 - 221.8 = 74.0$$ bar. The measured value is 73.8 ✓. This confirms our arithmetic and not the model, because the a and b in the tables are themselves calculated from the measured border. A real test is a number that did not go in, the volume at the border. The formula says 3b = 0.128 litres, and the measured one is 0.094. The model has the shape right and this number wrong by a third.

**Answer:** (a) ∞ and 0 from above. Nothing is forced. (b) Shown. (c) Two level places for RT < 8a/(27b), one at the border, none above. (d) 303.8 K = 30.7 °C. (e) More room and more pressure is unstable. The gas splits into liquid and vapour.

</details>

**12.** *What a degree allows.* Let f be a polynomial of degree n, with n at least 2.

- (a) Show that f has at most n − 2 points of inflection.
- (b) Show that a polynomial of odd degree n ≥ 3 has at least one.
- (c) Give a polynomial of degree 4 without any point of inflection, and one with two. Can a polynomial of degree 4 have exactly one?
- (d) A curve goes to the level 0 at both ends and is positive in between, like $$\tfrac{1}{1 + x^2}$$. Show that it has at least two points of inflection if it is smooth. Can it have exactly three?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Each differentiation lowers the degree by one, so f″ has the degree n − 2. At a point of inflection f″ is 0, and a polynomial of degree n − 2 has at most n − 2 zeros (lesson 3.6).

(b) If n is odd and at least 3, then n − 2 is odd and at least 1. A polynomial of odd degree goes to ∞ at one end and to −∞ at the other. So f″ changes its sign somewhere, and a change of sign of f″ is a change of bend.

(c) $$x^4$$ has none: f″ = 12x² does not change its sign. $$x^4 - 6x^2$$ has two: f″ = 12x² − 12 changes at −1 and at 1. Exactly one is impossible: f″ is a parabola. It changes its sign twice, or never (when it only touches the axis, or misses it).

(d) The curve has a hill, by rule 2. On each side of the hill it settles to a level, and rule 5 gives a change of bend there. That is two. Exactly three is impossible for a curve whose f″ has only separate zeros. Far to the left the curve comes out of a level as a bowl, and far to the right it goes into a level as a bowl. From bowl to bowl the bend changes an even number of times.

**Check.** For (d): $$\tfrac{1}{1 + x^2}$$ has $$f'' = \tfrac{2(3x^2 - 1)}{(1 + x^2)^3}$$, two changes, at ±0.577 ✓. The sum of two bells with d = 1.5 has a valley in the middle and four.

**Answer:** (a) f″ has at most n − 2 zeros. (b) f″ has odd degree and changes sign. (c) x⁴ and x⁴ − 6x². One is impossible. (d) At least two, and always an even number.

</details>

**13.** *There are only three cubics.* Take any $$f(x) = ax^3 + bx^2 + cx + d$$ with a ≠ 0.

- (a) Show that f has exactly one point of inflection, at $$x_0 = -\tfrac{b}{3a}$$.
- (b) Move the origin there: write x = x₀ + u and $$f(x_0 + u) = f(x_0) + g(u)$$. Show that $$g(u) = au^3 + mu$$ with m = f′(x₀). What does that say about the symmetry of the graph?
- (c) Now choose scales. Show that by stretching the two axes (and turning the graph upside down, if a is negative) every cubic becomes one of these three: $$u^3 - u$$, $$u^3$$, $$u^3 + u$$.
- (d) Which of the three is $$f(x) = 2x^3 - 12x^2 + 18x + 1$$? Sketch it from the answer. Give the hill and the valley.
- (e) A cubic has its hill at x = 1 and its valley at x = 7. Where is its point of inflection? Where does it take the height of the hill a second time?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$f''(x) = 6ax + 2b$$ is a straight line that is not level. It is 0 once, at $$-\tfrac{b}{3a}$$, and it changes its sign there.

(b) Lesson 9.10 fitted a parabola to a curve from f, f′ and f″. For a cubic one more term makes it exact. Multiply out $$a(x_0 + u)^3 + b(x_0 + u)^2 + c(x_0 + u) + d$$ and collect:

- without u: $$f(x_0)$$,
- with u: $$3ax_0^2 + 2bx_0 + c = f'(x_0) = m$$,
- with u²: $$3ax_0 + b = \tfrac12 f''(x_0) = 0$$,
- with u³: a.

So $$g(u) = au^3 + mu$$, and g is odd. **The graph of every cubic looks the same after half a turn about its point of inflection.**

(c) For a < 0 turn the graph upside down, which makes a positive. Then divide the heights by a: $$u^3 + ku$$ with $$k = \tfrac ma$$. If k = 0, it is u³. If k ≠ 0, put $$u = w\sqrt{\lvert k\rvert}$$:

$$u^3 + ku = \lvert k\rvert^{3/2}\left(w^3 \pm w\right)$$

with the sign of k. Divide the heights by $$\lvert k\rvert^{3/2}$$, and only $$w^3 + w$$ or $$w^3 - w$$ is left.

(d) $$x_0 = \tfrac{12}{6} = 2$$, f(2) = 16 − 48 + 36 + 1 = 5, and f′(2) = 24 − 48 + 18 = −6. So $$g(u) = 2u^3 - 6u = 2\,(u^3 - 3u)$$: the first kind, with a hill and a valley. $$g' = 6u^2 - 6$$ is 0 at u = ±1, with g = ∓4. Back in the old letters: hill (1, 9), valley (3, 1), inflection (2, 5).

{% include figure.html name="sk-cubics" caption="The three cubics. Every other one is a copy of one of them, moved, stretched or turned upside down." %}

(e) By the symmetry the point of inflection is half-way between them, at x = 4. Put the origin there: the hill is at u = −3, and $$g(u) = a\,(u^3 - 27u)$$, since its derivative must be 0 at ±3. The height of the hill is $$a\,(-27 + 81) = 54a$$. The other solution of $$u^3 - 27u = 54$$ is u = 6: 216 − 162 = 54 ✓. So x = 10. Every cubic with a hill and a valley fits into a box in this way: from the hill to the second place with the same height is one and a half times as far as from hill to valley.

**Check.** For (d): f(1) = 2 − 12 + 18 + 1 = 9 ✓, f(3) = 54 − 108 + 54 + 1 = 1 ✓.

**Answer:** (a) f″ is a slanting line. (b) $$g = au^3 + mu$$ is odd: half-turn symmetry about the point of inflection. (c) Shown. (d) The first kind: hill (1, 9), valley (3, 1), inflection (2, 5). (e) At x = 4, and again at x = 10.

</details>

## In a paper

Prajit Ramachandran, Barret Zoph and Quoc V. Le, "Searching for Activation Functions", arXiv 1710.05941, 2017.

Inside a neural network every unit adds up its inputs with weights and sends the sum through one fixed function, the activation function. For years the usual choice was max(x, 0), called ReLU: 0 on the left, the line y = x on the right, and a kink between them. The authors let a computer try out thousands of formulas. The best that it found is a product of two old friends,

$$f(x) = x \cdot \sigma(\beta x) \qquad \sigma(z) = \frac{1}{1 + e^{-z}}$$

with the sigmoid of lesson 9.6 and a positive number β that may be trained along with the weights. They call it *Swish*. Large language models use it today, mostly under the name SiLU. Section 4 of the paper describes the shape of the function in a few sentences:

> Like ReLU, Swish is unbounded above and bounded below. Unlike ReLU, Swish is smooth and non-monotonic.

"Non-monotonic" means that it does not only rise or only fall. All of this can be found, and sharpened, with the six questions.

**First remove the letter.** Is β a letter that changes the shape, or only the scale? Write

$$x \cdot \sigma(\beta x) = \frac1\beta \cdot (\beta x)\,\sigma(\beta x) = \frac1\beta\, S(\beta x)$$

with $$S(u) = u\,\sigma(u)$$. Only the scale. For every β it is one curve, S, with both axes measured in units of $$\tfrac1\beta$$. So sketch S.

**The edges.** S is 0 only at 0, negative before and positive after. On the right σ goes to 1, and S runs towards the line y = u. This is a difference, so compute the gap:

$$u - S(u) = u\,\bigl(1 - \sigma(u)\bigr) = \frac{u}{1 + e^u} \longrightarrow 0$$

It is positive for u > 0: the curve comes to the line from below. On the left $$S(u) = \tfrac{u}{1 + e^{-u}}$$ is nearly $$u\,e^u$$, which goes to 0 from below. *What must be there:* the curve leaves 0 downwards on the far left and is back at 0 at u = 0. So there is a valley on the left, and a change of bend before it. The "non-monotonic" of the paper is forced by the edges.

**The hidden symmetry.** Take half of u away:

$$\begin{aligned} S(u) - \tfrac u2 &= u\left(\sigma(u) - \tfrac12\right) \\[4pt] &= \tfrac u2 \tanh\tfrac u2 \end{aligned}$$

That is a product of two odd functions, so it is even. (The step from σ to tanh is in lesson 9.7.) So S(−u) = S(u) − u. In words: at −u the curve is as far below the axis as it is below the line y = u at u. The dip on the left and the gap on the right are the same thing seen twice.

**The valley.** By the product rule, with σ′ = σ(1 − σ),

$$S'(u) = \sigma(u) + u\,\sigma(u)\bigl(1 - \sigma(u)\bigr)$$

It is 0 where $$1 + u\,(1 - \sigma(u)) = 0$$. Put u = −w. Since $$1 - \sigma(-w) = \sigma(w)$$, this becomes w σ(w) = 1, or

$$w = 1 + e^{-w}$$

No formula solves it, but pressing the key does. Start with 1.25: 1.2865, 1.2762, 1.2791, 1.2783, 1.2785. So the valley is at u = −1.278. Its depth is $$\tfrac{w}{1 + e^w}$$, and with $$e^{-w} = w - 1$$ that is simply w − 1 = 0.278.

**Where is the slope 1?** The paper says about its derivative:

> When β = 1, the derivative has magnitude less than 1 for inputs that are less than around 1.25.

Check it. From the formula above, $$1 - S' = (1 - \sigma)(1 - u\sigma) = (1 - \sigma)(1 - S)$$. The first factor is never 0. So **the slope is 1 exactly where the curve has the height 1.** And S(u) = 1 is $$u = 1 + e^{-u}$$, the same equation once more. The place is 1.278. "Around 1.25" is a reading from a plot. The formula gives the number, and it says something that the plot does not: it is the mirror image of the valley.

Beyond that place the slope is larger than 1. It goes to 1 in the end, so by rule 2 it has a hill, and that is a point of inflection of S. The second derivative is

$$S'' = \sigma\,(1 - \sigma)\left(2 - u\tanh\tfrac u2\right)$$

It is 0 where $$u \tanh\tfrac u2 = 2$$, at u = ±2.399. The slope there is 1.0998, and on the other side −0.0998. So the slope of Swish always lies between −0.1 and 1.1, for every β, because a scale that is the same on both axes changes no slope. Figure 5 of the paper shows it: the curves for β = 1 and β = 10 reach the same height, one after a long way and one at once.

{% include figure.html name="sk-swish" caption="Left: the one curve behind all of them. The dip at −1.278 is as deep as the gap below the line at 1.278. Right: three values of β in a wide window. The dotted frame is the window of the paper's Figure 4. The dip of the flattest curve lies outside it." %}

**Two places to read twice.** The authors write:

> The shape of the bump can be controlled by changing the β parameter.

By the bump they mean the dip on the left. Our first line says that its *shape* never changes. Its place is −1.278/β, its depth is 0.278/β, and every dip is an enlargement of every other. What β controls is the size. And that leads to the paper's Figure 4. It shows the curve for β = 0.1 in a window from −5 to 3. There it looks like an almost straight line that rises all the way, and a reader concludes that a small β removes the dip. It does the opposite. The dip is at −12.8, and it is 2.8 deep, ten times as deep as for β = 1. It is only outside the window. This is the first trap of Step 8, in print.

The second place is a line in the derivation of the derivative. The third line there reads

$$\beta x \cdot \sigma(x) + \sigma(\beta x)\bigl(1 - \beta x \cdot \sigma(\beta x)\bigr)$$

Test it with β = 2 and x = 1. With σ(1) = 0.7311 and σ(2) = 0.8808 this line gives 1.462 − 0.671 = 0.791. The line before it gives 0.881 + 2 · 0.881 · 0.119 = 1.091. The first σ(x) should be σ(βx). For β = 1 there is no difference, and the next line of the paper is right again, so it is a slip of the pen. Anybody who copies the third line into a program gets wrong gradients, and only for β other than 1.

<details class="check" markdown="1">
<summary>Work it: the same questions for a rival</summary>

One of the functions that the paper compares with is Softplus, $$P(x) = \ln(1 + e^x)$$. The authors call it "strictly positive and monotonic" and a smooth version of ReLU. (a) What does it do at both edges, and from which side? (b) Show that $$P(x) - \tfrac x2$$ is even. (c) Find P′ and P″. Is anything forced that you do not find? (d) How far is it from ReLU, at most? What does the letter β do in $$\tfrac1\beta \ln(1 + e^{\beta x})$$?

**Solution.** (a) On the left $$e^x$$ goes to 0, and ln(1 + h) is nearly h: the curve goes to 0 like $$e^x$$, from above. On the right $$\ln(1 + e^x) = x + \ln(1 + e^{-x})$$, so it comes to the line y = x from above.

(b) $$\ln(1 + e^x) - \tfrac x2 = \ln\left(e^{-x/2} + e^{x/2}\right)$$, because subtracting $$\tfrac x2$$ divides the inside by $$e^{x/2}$$. Changing x to −x only swaps the two terms.

(c) $$P' = \tfrac{e^x}{1 + e^x} = \sigma(x)$$, always positive: it rises everywhere. P″ = σ(1 − σ), always positive: a bowl everywhere. It leaves one line and joins another from above on both sides, so nothing forces a hill, a valley or a change of bend, and there is none. The words "strictly positive and monotonic" are right.

(d) By the symmetry the gap to ReLU is the same at x and at −x. For x < 0 the gap is P itself, which rises up to x = 0. So the largest gap is at 0, and it is ln 2 = 0.693. β is a scale again: the gap becomes 0.693/β, and for a large β the curve hugs the kink.

</details>

**Four things for a reader.**

- Before you study a family of curves, try to turn its letters into scales. If it works, one sketch answers the questions about all of them.
- Read a figure together with its window. A curve that shows nothing special may do so somewhere else.
- "Around 1.25" is a reading. Ask for the equation behind it. It often says more than the number.
- Test each line of a derivation with numbers for which the letters differ. With β = 1 the slip cannot be seen.

## In code

Optional. Nothing later depends on it.

The program finds the chain of arcs of a function without any derivative. It walks along the curve in equal steps and looks at three neighbouring values. If the last is larger than the first, the curve rises. If their mean lies above the middle one, the curve is a bowl. Each time the kind of arc changes, it prints a line. Then it does what the fitter did: it looks at the pump in steps that are too wide.

```python
from math import exp, sqrt

ARC = {(1, 1): "rises, steeper", (1, -1): "rises, flatter",
       (-1, -1): "falls, steeper", (-1, 1): "falls, flatter"}


def chain(f, left, right, step):
    """Cut the stretch into arcs, by the signs of two differences."""
    pieces = []
    for i in range(1, round((right - left) / step)):
        x = left + i * step
        before, here, after = f(x - step), f(x), f(x + step)
        slope = 1 if after > before else -1
        bend = 1 if after + before > 2 * here else -1
        if not pieces or pieces[-1][1] != ARC[slope, bend]:
            pieces.append((x, ARC[slope, bend]))
    return pieces


def pump(x):
    return 2 * x**2 / sqrt(x**4 - 7.84 * x**2 + 16)


def show(title, f, left, right, step):
    print(title)
    for x, arc in chain(f, left, right, step):
        print(f"  from {x:6.2f}: {arc:15} height {f(x):6.2f}")


if __name__ == "__main__":
    show("x^3 e^(-x), step 0.01", lambda x: x**3 * exp(-x), -1, 8, 0.01)
    show("pump, step 0.01", pump, 0, 14, 0.01)
    show("pump, step 3", pump, 1, 16, 3)
```

```text
x^3 e^(-x), step 0.01
  from  -0.99: rises, flatter  height  -2.61
  from   0.01: rises, steeper  height   0.00
  from   1.27: rises, flatter  height   0.58
  from   3.01: falls, steeper  height   1.34
  from   4.74: falls, flatter  height   0.93
pump, step 0.01
  from   0.01: rises, steeper  height   0.00
  from   1.87: rises, flatter  height   7.76
  from   2.03: falls, steeper  height  10.04
  from   2.16: falls, flatter  height   8.56
pump, step 3
  from   4.00: rises, flatter  height   2.64
  from   7.00: falls, flatter  height   2.17
```

The first list is the table of Step 4. The second finds the hill of the pump at 2.02, with a change of bend on each side of it. The third looks at the pump only at 1, 4, 7 and so on, and reports, just as calmly, a low hill somewhere between 4 and 7. Nothing in its output warns you. A program that walks in steps cannot know what it stepped over.

**Your turn.** Use the function `chain` on the two bells of Example 3 and count the hills for d = 0.8, 0.95, 1.05, 1.2, 1.5 and 2. Print also by how much the valley in the middle is lower than the hills.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def bells(d):
    return lambda t: exp(-((t - d) ** 2) / 2) + exp(-((t + d) ** 2) / 2)


print("   d   hills   height   valley is lower by")
for d in (0.8, 0.95, 1.05, 1.2, 1.5, 2.0):
    f = bells(d)
    arcs = chain(f, -5.005, 5.005, 0.01)
    tops = [x for (_, old), (x, new) in zip(arcs, arcs[1:])
            if old.startswith("rises") and new.startswith("falls")]
    top = max(f(x) for x in tops)
    low = 100 * (1 - f(0) / top)
    print(f"{d:5}  {len(tops):4}  {top:8.3f}  {max(low, 0):10.2f} per cent")
```

```text
   d   hills   height   valley is lower by
  0.8     1     1.452        0.00 per cent
 0.95     1     1.274        0.00 per cent
 1.05     2     1.161        0.70 per cent
  1.2     2     1.069        8.94 per cent
  1.5     2     1.012       35.82 per cent
  2.0     2     1.000       72.94 per cent
```

The second hill appears between 0.95 and 1.05, as the calculation said. But look at the last column. For d = 1.05 the valley is lower than the hills by less than one per cent. In a real count of people nobody would ever see it. For d = 1.2 it is 9 per cent. "There are two hills" and "you can see two hills" are different statements, and the border at two standard deviations is the first of the two.

</details>
