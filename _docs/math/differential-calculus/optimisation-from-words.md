---
title: "Optimisation from Words"
description: "Most problems of the best kind do not come as a formula. They come as a story, and the hard part is to turn the story into one function of one letter. You learn five questions that do it, how to name the one number that is to be large or small and to test it with an absurd choice, why two costs that pull in opposite directions so often settle at a fixed ratio, how to pick a letter that makes the work easy, what to do with an equation that you cannot solve, how to take the answer back into the story, and how a correct calculation can still answer a question that nobody asked."
level: Intermediate
time: 4 h
math: true
prereqs:
  - /math/advanced-algebra/inequalities-as-tools/
  - /math/differential-calculus/powers-multiples-and-sums/
  - /math/differential-calculus/implicit-differentiation-and-related-rates/
  - /math/differential-calculus/maxima-and-minima/
next:
  - /math/differential-calculus/sketching-a-curve-from-its-formula/
---

## The problem

A village choir gives a summer concert in a hall with 400 seats, and the committee has to fix the price of a ticket. The records of other years show that at a price of p dollars about 600 − 20p people come, for prices from 10 to 30 dollars. Every guest gets a printed programme and a drink, which costs the choir 4 dollars.

Four people sit at the table. All four want "the best price", and all four can differentiate.

- The conductor wants to sing to as many people as possible.
- The treasurer wants the largest takings.
- The chair wants the most money left over, for the next journey of the choir.
- The fourth member works in a chain of shops. "What counts is the margin," this member says. "Of each dollar that comes in, how much do we keep?"

Each of them writes down a function of p, finds its largest value, and brings the result to the table.

| goal | price | guests | left over |
| --- | --- | --- | --- |
| most guests | 10 | 400 | 2,400 |
| most takings | 15 | 300 | 3,300 |
| most left over | 17 | 260 | 3,380 |
| best margin | 30 | 0 | 0 |

{% include figure.html name="opt-concert" caption="Left: the takings and the money left over, against the price of a ticket. Their hilltops lie at different prices. Right: the margin, the share of each ticket that the choir keeps. It climbs all the way to a price of 30 dollars, at which nobody comes." %}

Nobody has made a mistake in the calculus. The last line is as correct as the others. Of a ticket for p dollars the choir keeps p − 4, so the margin is $$\tfrac{p - 4}{p}$$, and that share is the larger the dearer the ticket is. It is largest at 30 dollars, where the choir keeps 87 per cent of every ticket and does not sell one.

The four differ in one line of their work, the first. And no calculation can tell them which first line is the right one. That is a question about the choir.

In lesson 9.11 the function was given, and the work began after it. In most problems of the real kind there is no function. There is a story, some numbers, and somebody who says "as cheap as possible". The calculus in the middle is short, and you have it already. This lesson is about what comes before it and what comes after it: the way from the story to a function of one letter, and the way back.

## Building the idea

### Step 1: Five questions before the calculus

Every story of this kind can be taken apart with the same five questions.

1. **What is to be as large or as small as possible?** One number, with its unit. The function that gives this number is called the **objective function**, or just the objective.
2. **What may be chosen?** Every quantity that you are free to set gets a letter and a unit. If the story has a shape in it, draw it and write the letters into the drawing.
3. **What is fixed?** These are the numbers of the story that you cannot change.
4. **What ties the choices together?** An equation between the letters is called a **constraint**. Each constraint lets you remove one letter. Go on until one letter is left.
5. **Which values are possible?** The range comes from the story and not from the formula.

After that you have a function of one letter on a range, and lesson 9.11 takes over.

Try it on something that you can take from a shelf. Lesson 5.10 looked for the food can of one litre that needs the least metal, and found one that is exactly as tall as it is wide. It added a remark: real cans are often slimmer, because the lids are stamped from sheet with waste between the circles, and because they are thicker than the wall. Now you can turn that remark into numbers. Take the common can of 425 millilitres, for tomatoes or beans. A tape measure says that it is about 73 millimetres wide and 110 tall.

- *What is to be small?* The sheet that the factory **buys** for one can, in square centimetres. This is not the metal in the can.
- *What may be chosen?* The radius r and the height h, in centimetres.
- *What is fixed?* The volume, 425 cubic centimetres.
- *What ties them together?* $$\pi r^2 h = 425$$.
- *Which values are possible?* Any r > 0.

Each lid is a circle of radius r. If the circles are cut from the sheet in rows and columns, each one uses up a square of side 2r, and the corners are scrap. Two lids need $$2 \cdot (2r)^2 = 8r^2$$. The wall is a rectangle, as long as the circle is round and as high as the can: $$2\pi r h$$. So

$$S = 8r^2 + 2\pi r h$$

There are two letters in it, and the constraint removes one. From $$h = \tfrac{425}{\pi r^2}$$ the wall becomes $$2\pi r h = \tfrac{850}{r}$$, and the objective is

$$S(r) = 8r^2 + \frac{850}{r} \qquad \text{for } r > 0$$

The rest is short. $$S'(r) = 16r - \tfrac{850}{r^2}$$ is 0 when $$r^3 = \tfrac{850}{16} = 53.13$$, at r = 3.76. It is negative before and positive after, so by the rule of one this is the smallest value. The height is $$\tfrac{425}{\pi \cdot 3.76^2} = 9.57$$. The best can is 75 millimetres wide and 96 tall.

If the lids are made of sheet that is a fifth thicker than the wall, and you count metal by weight, each square centimetre of lid counts 1.2 times. The 8 becomes 9.6, and the same three lines give r = 3.54 and h = 10.8.

| what is counted | width, mm | height, mm |
| --- | --- | --- |
| metal in the can | 81 | 81 |
| metal bought | 75 | 96 |
| the same, lids thicker | 71 | 108 |
| can on the shelf | 73 | 110 |

{% include figure.html name="opt-cans" caption="Four cans, drawn to the same scale. The first three hold 425 millilitres and are each the best for its own question. From the left: least metal in the can, least metal bought, and least metal bought when the lids are a fifth thicker. The last one stands in the kitchen. It was measured outside, with its rims." %}

This does not prove that the maker of the can reasoned in this way. There is also the shelf, the label and the hand that has to hold it. But it shows where the distance between the textbook and the kitchen came from. It was not in the derivative. It was in the answer to the first question.

**First the constraint, then the derivative.** Somebody in a hurry differentiates $$8r^2 + 2\pi r h$$ with respect to r and treats h as a number. That gives 16r + 2πh, which is never 0. The function says: make the can as small as you can, in both directions. And it is right, because nobody has told it that the can must hold anything. This is the mistake "numbers too early" of lesson 9.8 in another dress. As long as two letters are tied together, neither of them stands still while the other moves.

### Step 2: One number, and the right one

The first question is the one where most goes wrong, and it goes wrong in plain words, long before any formula.

A lorry has to drive 600 kilometres. At v kilometres an hour it burns fuel for

$$0.10 + \frac{v^2}{20{,}000}$$

dollars on each kilometre, and the driver costs 24 dollars an hour. The road allows 40 to 90 kilometres an hour. "Drive as cheaply as possible," says the owner. As cheaply as possible *for what*?

**Fuel for a kilometre.** The formula grows with v. The best speed is the slowest, 40.

**Fuel and driver for a kilometre.** A kilometre takes $$\tfrac1v$$ hours, so the driver costs $$\tfrac{24}{v}$$ dollars on it:

$$C(v) = 0.10 + \frac{v^2}{20{,}000} + \frac{24}{v}$$

The derivative $$\tfrac{v}{10{,}000} - \tfrac{24}{v^2}$$ is 0 when v³ = 240,000, at 62 kilometres an hour.

**Fuel, driver and the next job.** If the lorry could earn another 36 dollars in every hour that it saves, an hour is worth 60 dollars and not 24. Then v³ = 600,000, and the best speed is 84.

The third answer needs a number that appears on no bill. It is a loss all the same: a lorry that is on the road until the evening cannot be somewhere else in the afternoon. A cost that nobody writes down is still a cost, and an objective without it gives a wrong speed with great precision.

Two habits protect you.

**Say the objective aloud, with its unit and its "for each".** Dollars for each kilometre, for each hour, for each trip, and dollars in total are four different numbers. When the objective is a quotient, as the margin was, ask whether anybody is paid in quotients. The choir cannot buy a railway ticket with 87 per cent.

**Try an absurd choice.** Put a value into the objective that no sensible person would take, and see what the objective says about it. The margin praises an empty hall. "Fuel for each kilometre" praises a lorry that crawls. If an absurd choice gets a good mark, something that you care about is missing from the function. Find it before you differentiate.

And there must be *one* number. "As cheap and as fast as possible" is not an objective, because the cheapest speed is not the fastest. There are two ways out. Say what an hour is worth in dollars, and add. Or turn one of the two wishes into a limit, "at most eight hours", and make the other one as small as possible inside it.

### Step 3: Two costs that pull in opposite directions

In a dry region the panels of a solar farm collect dust. Each day without cleaning, the farm loses 10 dollars a day more than the day before. A cleaning costs 1,620 dollars and brings the loss back to 0. How often should the panels be cleaned?

Go through the questions. The number that should be small is the cost of a *day*, on average, in dollars. Not the cost of a cleaning, and not the cost of the time between two cleanings, which gets smaller if you just clean more often. The choice is T, the number of days from one cleaning to the next. Fixed are the 10 and the 1,620. There is no second letter, and T is positive.

Between two cleanings the loss climbs evenly from 0 to 10T dollars a day, so on average it is half of that, 5T. The cleaning is paid once in T days, which is $$\tfrac{1620}{T}$$ for each day:

$$f(T) = 5\,T + \frac{1620}{T}$$

The first part grows with T. Dirty panels are the price of waiting. The second part shrinks with T, because the cleaning is shared by more days. Each of the two alone has a silly best choice: clean without end, or never. Together they have a sensible one. $$f'(T) = 5 - \tfrac{1620}{T^2}$$ is 0 when T² = 324, at 18 days.

$$f(18) = 90 + 90 = 180$$

dollars a day. The two parts are equal, and that is no accident. You have met it twice, in the order size of lesson 5.10 and in the skip pointers of lesson 9.3.

> For positive a and b, the sum $$a\,x + \tfrac{b}{x}$$ is smallest at $$x = \sqrt{\tfrac{b}{a}}$$. There the two parts are equal, and the sum is $$2\sqrt{ab}$$.

{% include figure.html name="opt-tug" caption="The cost of a day against the days between two cleanings. The loss by dust rises along a straight line, and the share of the cleaning falls. Their sum is lowest where the two cross. Half the best time and twice the best time cost the same, a quarter more than the best." %}

This pattern is worth knowing by heart, because it turns up wherever something is done again and again: how often to go shopping, how large a batch to bake, how often to save your work. Doing it rarely costs something that grows with the pause. Doing it often costs the doing. Two facts about it are more useful than the formula.

**The bottom is wide.** At k times the best x, one part is multiplied by k and the other by $$\tfrac1k$$. As they were equal, the sum is multiplied by $$\tfrac12\left(k + \tfrac1k\right)$$.

| k | cost, best = 1 |
| --- | --- |
| ½ | 1.25 |
| 0.8 | 1.025 |
| 1 | 1 |
| 1.25 | 1.025 |
| 2 | 1.25 |

A pause that is a quarter too long costs 2.5 per cent. You can use a rough number.

**The root makes the data harmless.** If a cleaning costs four times as much, the best pause is only twice as long. If your estimate of the dust is wrong by 20 per cent, the best T is wrong by about 10, and by the table that costs next to nothing. So do not spend a month on measuring the dust. Take a fair guess, clean, and look.

{% include viz.html type="function-plot" family="tug" caption="A cost that grows with x and a cost that shrinks with x, and their sum. Set the two costs and move x. The caption says what each part costs, which way the sum is falling, and how much more you pay than at the best place. Then switch the growing part to a square and see that the two parts no longer balance at equal height." %}

**When the powers are not 1 and −1.** The two parts of the can were not equal at the best radius: $$8r^2 = 113$$ and $$\tfrac{850}{r} = 226$$. They stand one to two. Think in per cent, as in lesson 9.5. If r grows by 1 per cent, r² grows by 2 per cent, and $$\tfrac1r$$ falls by 1 per cent. At the best place a small step must change nothing, so the 2 per cent gained on the first part must be exactly the 1 per cent lost on the second:

$$2\ \%\ \text{of } 113 = 1\ \%\ \text{of } 226$$

The part that reacts more strongly has to be the smaller one. Lesson 9.3 derived the rule: at the best place the parts of $$A\,x^{-n} + B\,x^{m}$$ stand in the ratio m to n. The per cents tell you why, and they let you check a finished design from its bill. In the can with square-cut lids, the lids should cost half of what the wall costs, whatever the volume.

### Step 4: Pick a letter that makes it easy

A sawmill cuts one beam with straight sides from a round log, 30 centimetres across. A beam that lies on its narrow side carries a load in proportion to its width times the *square* of its height. Which beam carries most?

The choices are the width w and the height h. The log ties them together: the diagonal of the beam is the diameter of the log, so

$$w^2 + h^2 = 900$$

Now one letter has to go, and you may decide which.

- Remove h. Then h² = 900 − w², and the strength is w(900 − w²). This is a polynomial.
- Remove w. Then the strength is $$h^2\sqrt{900 - h^2}$$. Now there is a root, and the chain rule and the product rule have to work together.
- Use the angle θ between the diagonal and the narrow side. Then w = 30 cos θ and h = 30 sin θ, and the strength is $$27{,}000\,\cos\theta\,\sin^2\theta$$.

All three have the same beam at the top. The first gets there in one line: 900 − 3w² = 0, so w² = 300 and

$$w = 17.3 \qquad h = \sqrt{600} = 24.5$$

It carries 10,392 in these units. The square beam from the same log, 21.2 by 21.2, carries 9,546, although it holds more wood. The height of the best beam is $$\sqrt2$$ times its width, for every log.

{% include figure.html name="opt-log" caption="The end of the log. The strongest beam has a height of 1.41 times its width. Carpenters found its corners without a calculation: divide a diameter into three equal parts, go up from one mark and down from the other, both at a right angle, and join the points on the circle." %}

How do you see in advance which letter is good? Try these questions.

- *Which letter stands alone in the objective, and which one is squared in the constraint?* Remove the one that comes out without a root. Here h appears only as h², so h² can be replaced whole.
- *Is there something that turns?* Then the angle is often better than any length.
- *Is the picture symmetrical?* Then measure from the middle.
- *Is the range easy to say in this letter?* For w it is 0 to 30.

If the work gets ugly, stop and go back to this step. The first letter that comes to mind is not a decision. And if the objective is a root, take its square, as in Step 6 of the last lesson.

### Step 5: An equation that you cannot solve still tells you something

A hiker stands in a meadow, 2.0 kilometres from the edge of a wood. The edge is straight. The hut lies inside the wood, 1.5 kilometres from the edge and 4 kilometres farther along. In the meadow the hiker makes 5 kilometres an hour, and among the trees only 2.5. Where should the path enter the wood?

Let x be the distance along the edge, from the point opposite the hiker to the entry. The objective is the time in hours. Two right triangles give the two lengths:

$$T(x) = \frac{\sqrt{x^2 + 2^2}}{5} + \frac{\sqrt{(4 - x)^2 + 1.5^2}}{2.5}$$

for x from 0 to 4. The chain rule gives

$$\begin{aligned} T'(x) &= \frac{x}{5\sqrt{x^2 + 4}} \\[4pt] &\quad - \frac{4 - x}{2.5\sqrt{(4 - x)^2 + 2.25}} \end{aligned}$$

Set this to 0 and try to solve it. Bring one fraction to the other side, square both sides and clear the bottoms. You have an equation of the fourth degree, and no friendly one. Many problems from real life end like this. It is no failure. Two things can still be had.

**The number.** T′ is −0.0086 at 3.25 and 0.0019 at 3.30. By the intermediate value theorem there is a zero between them. Halving the interval a few times gives x = 3.29, with a time of 86.0 minutes. The straight line to the hut would enter the wood at 2.29 and take 91.1 minutes. Going to the point opposite the hut first, x = 4, takes 89.7.

**The rule.** Look at the two fractions before you squash them into an equation. In the first, x is one side of a right triangle and the root is its longest side. So this is the sine of the angle α between the path and the perpendicular to the edge. The second is the sine of the angle β on the other side. T′ = 0 says

$$\frac{\sin\alpha}{5} = \frac{\sin\beta}{2.5} \qquad \text{so} \qquad \frac{\sin\alpha}{\sin\beta} = \frac{5}{2.5} = 2$$

On the best path the two sines are to each other as the two speeds. At x = 3.29 the angles are 58.7 and 25.3 degrees, with the sines 0.855 and 0.427. ✓

{% include figure.html name="opt-wood" caption="Left: the map. The best path bends where the ground changes and goes more directly through the slow part. The dashed line is the shortest path. Right: the time against the place where the path enters the wood. The bottom is at 3.29 kilometres." %}

The rule says more than the number does. It does not contain the 2.0, the 1.5 or the 4, so it is true for every hiker and every hut. It says in which direction to correct a bad path: in slow ground, go more directly. And it lets you *check* a path that somebody else has found, or a computer, without repeating the search.

You know this rule from lesson 6.6. It is the law of refraction. Light is slower in glass and in water than in air, and it bends at the surface as the hiker bends at the edge of the wood. Pierre de Fermat derived the law in 1662 from the idea that light takes the quickest path.

So when f′ = 0 will not open, do not throw it away. Write it as "this equals that" and ask what the two sides mean.

### Step 6: Back into the story

The calculus has answered T = 18. The story did not ask for T. It asked when somebody should clean the panels. Here are the questions for the way back.

**Has the answer the right unit and a possible size?** Eighteen days, inside the range. A negative number of days or a can with a radius of 40 metres would be caught here.

**Is it better than its neighbours?** Take 17 and 19 days: 180.3 dollars each, more than 180. This takes a minute and finds most slips. It also finds the worst one, a maximum in place of a minimum.

**Does the formula behave at the extremes?** If a cleaning were free, $$\sqrt{b/a}$$ would be 0: clean all the time. If there were no dust, it would grow without bound: never clean. Both make sense. A formula that recommends more cleaning when cleaning gets dearer is upside down somewhere.

**Can the answer be had?** The cleaning firm comes every week, and then every second, third or fourth week is possible. So the choice is 7, 14, 21, 28. As the function has a single valley, only the two neighbours of the best place can win, the last one below it and the first one above it. Work out both:

$$f(14) = 185.7 \qquad f(21) = 182.1$$

Every third week. Do not simply take the nearer one. If the firm could come only every 10 days or every 29, then 10 would be nearer to 18, but it costs 212 dollars a day, and 29 costs 201. Compare the values and not the distances.

**What if the numbers are a little off?** The bottom is wide, so not much. Step 7 of the last lesson and the table above say how much.

**What did the story lose on the way?** It rains in some months, and rain cleans. Power is dearer in the evening. The formula knows nothing of either. Say aloud what you left out and in which direction it would push the answer. Rain would make the best pause longer.

### Step 7: Where the method stops

**Two choices are left over.** If the constraints are used up and two letters remain, a derivative with respect to one letter is not enough. Sometimes you can go one after the other. For a box without a lid that has to hold a given volume with little cardboard, a square base is best, whatever the height is. That removes one letter, and the height can be dealt with next. The general method is a subject of Stage 13.

**The choice is not a number.** Which of 40 applicants, which route through 12 towns, which order of jobs on a machine: there is nothing to differentiate, because there is no "a little more" between two routes. For such problems there are other methods, and many of them are in the Algorithms track.

**The numbers change from day to day.** A baker sells either 50 or 150 loaves, both equally often, and never knows in advance which it will be. A loaf costs 1 dollar to bake and sells for 4. The average demand is 100, so the baker bakes 100. On a bad day that earns 200 − 100 = 100 dollars and on a good one 400 − 100 = 300, on average 200. With 150 loaves it is 200 − 150 = 50 and 600 − 150 = 450, on average 250. The best plan for the average day is not the plan that is best on average. Whenever you put an average into a formula and optimise afterwards, this may have happened. Stage 14 returns to it.

**The people do not agree about the objective.** The calculus cannot settle the argument of the choir. What it can do is show what each wish costs. The hall is full at 10 dollars, and compared with the best price for the travel fund that costs 980 dollars. Now the committee can discuss whether 140 more listeners are worth 980 dollars. That is a much better discussion than the one about "the best price".

## Where the formula comes from

**Two costs, by calculus.** For $$f(x) = ax + \tfrac{b}{x}$$ with positive a, b and x, $$f'(x) = a - \tfrac{b}{x^2}$$. This is 0 only when $$x^2 = \tfrac{b}{a}$$. It is negative before and positive after, so by the rule of one the smallest value on the open range is there. Put $$x = \sqrt{b/a}$$ into the two parts: $$ax = \sqrt{ab}$$ and $$\tfrac{b}{x} = \sqrt{ab}$$. The parts are equal and the sum is $$2\sqrt{ab}$$.

**Two costs, by a square.** The same result without a derivative. For positive x

$$\begin{aligned} \left(\sqrt{ax} - \sqrt{\tfrac{b}{x}}\right)^2 &= ax - 2\sqrt{ab} + \frac{b}{x} \\[4pt] ax + \frac{b}{x} &= 2\sqrt{ab} + \left(\sqrt{ax} - \sqrt{\tfrac{b}{x}}\right)^2 \end{aligned}$$

A square is never negative. So the sum is at least $$2\sqrt{ab}$$, and the square says exactly how much more you pay: nothing when the two parts are equal, and more the further they are apart. This is the inequality of lesson 5.10 with the loss written out.

**The cost of a miss.** At x = k · √(b/a) the parts are $$k\sqrt{ab}$$ and $$\tfrac1k\sqrt{ab}$$. Divide their sum by the best value $$2\sqrt{ab}$$:

$$\frac{f(kx^*)}{f(x^*)} = \frac12\left(k + \frac1k\right)$$

where $$x^*$$ is the best place. For k = 1 + h with a small h, this is about $$1 + \tfrac12h^2$$: the square of the miss again, as in the last lesson.

**The bent path.** Let d be the distance to the edge and $$g(x) = \sqrt{x^2 + d^2}$$ the length of the path up to it. The chain rule gives

$$g'(x) = \frac{x}{\sqrt{x^2 + d^2}} = \sin\alpha$$

A step along the edge lengthens the path by the sine of the angle times the step. When the path meets the edge at a right angle, a small step costs nothing. When it runs almost along the edge, the step costs its full length. The other path gets shorter by sin β times the step. Each length is divided by the speed on its ground, and the total time stands still when

$$\frac{\sin\alpha}{v_1} = \frac{\sin\beta}{v_2}$$

Is there only one such place, and is it a valley? The quotient rule gives

$$g''(x) = \frac{d^2}{(x^2 + d^2)^{3/2}} > 0$$

and the same holds for the second path. So T″ is positive everywhere and T′ rises all the way. It is negative at x = 0, where only the second path can gain, and positive at the other end. So it is 0 exactly once, and the time falls before that place and rises after it.

**With both letters kept.** The can had two letters and one constraint. In Step 1 we removed h. There is another way that keeps both, and it shows more. Make a small swap: change r by dr, and h by just so much that the volume stays. From $$\pi r^2 h = V$$ the product rule gives

$$\begin{aligned} 2\pi r h\,dr + \pi r^2\,dh &= 0 \\[4pt] dh &= -\frac{2h}{r}\,dr \end{aligned}$$

One millimetre more radius has to be paid for with 2h/r millimetres of height. What does the swap do to the sheet, $$S = 8r^2 + 2\pi r h$$?

$$\begin{aligned} dS &= (16r + 2\pi h)\,dr + 2\pi r\,dh \\[4pt] &= (16r + 2\pi h - 4\pi h)\,dr \\[4pt] &= (16r - 2\pi h)\,dr \end{aligned}$$

At the best can a small swap changes nothing, so 16r = 2πh, and

$$\frac{h}{2r} = \frac{4}{\pi} = 1.27$$

The volume has disappeared. Every can with square-cut lids, for tuna or for paint, should be 1.27 times as tall as it is wide. The *shape* is the answer, and the size comes afterwards. With the other method the shape was hidden in the numbers. Stage 13 makes a method of this, for any number of letters.

**Rebuild, do not memorise.** If you forget the best place of $$ax + \tfrac{b}{x}$$, set the two parts equal and solve. If you forget the ratio for other powers, change x by 1 per cent and ask what each part does. If you forget the rule of the bent path, move the entry by one step and ask how much longer the one side gets and how much shorter the other. And if you forget the five questions, ask what the person who told you the story would say if you came back with a number. They would ask "a number of what?", "who says I can do that?" and "does it still hold a litre?"

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Power for a fish farm

A fish farm floats 600 metres off a straight coast. It needs a cable from the nearest transformer, which stands on the coast, 1,500 metres from the point that is opposite the farm. A metre of cable laid in the sea costs 130 dollars, and a metre buried along the coast costs 50.

**Asked.** (a) Where should the cable come ashore, and what does it cost? (b) How much is saved against the two simple plans, straight to the shore or straight to the transformer? (c) Another farm, also 600 metres out, has its transformer only 200 metres along the coast. Where should its cable land? (d) Back to the first farm. A diver reports rocks along the coast from 150 to 350 metres, and no cable can land there. What now?

**Plan.** The five questions. The objective is the total cost in dollars. The choice is the landing point: let x be its distance in metres from the point opposite the farm. Fixed are 600, 1,500 and the two prices. The right triangle ties the length in the sea to x. And x lies between 0 and 1,500, because nobody would land beyond the transformer and come back. So

$$C(x) = 130\sqrt{x^2 + 600^2} + 50\,(1500 - x)$$

on $$[0, 1500]$$. For (c) and (d) the function is the same or nearly so, and the range changes.

**Work.** (a) A step along the shore lengthens the sea cable by the sine of its angle:

$$C'(x) = 130\,\frac{x}{\sqrt{x^2 + 600^2}} - 50$$

This is 0 when the sine is $$\tfrac{50}{130} = \tfrac{5}{13}$$. In a right triangle with the sides 5 and 13 the third side is 12, so the tangent is $$\tfrac{5}{12}$$ and

$$x = 600 \cdot \tfrac{5}{12} = 250$$

The cable has 650 metres in the sea and 1,250 on land:

$$C(250) = 84{,}500 + 62{,}500 = 147{,}000$$

C″ is positive, as in the bent path, so there is one valley and this is the smallest value.

(b) Straight to the shore: C(0) = 78,000 + 75,000 = 153,000. Straight to the transformer through the water: 1,615.5 metres for 210,000. The best plan saves 6,000 dollars against the first and 63,000 against the second. The first simple plan is only 4 per cent dearer than the best. The second one looks shortest on the map, and it is the bad one.

(c) The landing point must now lie between 0 and 200. The critical point does not depend on where the transformer stands, because the 1,500 has disappeared from C′. It is still 250, and that is outside the range. On $$[0, 200]$$ the derivative is negative throughout, for the sine is still less than $$\tfrac{5}{13}$$. The smallest value is at the edge, x = 200: go straight to the transformer, with 632.5 metres of sea cable for 82,219 dollars. Whoever lands at 250 all the same and comes back 50 metres pays 87,000.

(d) The range now consists of two pieces, $$[0, 150]$$ and $$[350, 1500]$$, and the best place lies in the gap. There is one valley, so on each piece the best place is the edge next to the gap.

$$\begin{aligned} C(150) &= 130 \cdot 618.47 + 50 \cdot 1350 \\ &= 147{,}901 \\[4pt] C(350) &= 130 \cdot 694.62 + 50 \cdot 1150 \\ &= 147{,}801 \end{aligned}$$

Land at 350. The rocks cost 801 dollars. The two are so close that anything else may decide, a gentler beach for instance.

{% include figure.html name="opt-cable" caption="Above, the map of the coast with the cable that costs least. Below, the cost against the landing point. The bottom is wide, and the stretch with the rocks, drawn as a band, cuts out its middle. The two edges of the band cost almost the same." %}

**Close.** *Does the result make sense?* If the sea cable cost the same as the land cable, the sine would have to be 1, which no landing point reaches: go straight to the transformer. ✓ If it cost very much more, the sine would go to 0: take the shortest way ashore. ✓ *Neighbours:* C(200) = 147,219 and C(300) = 147,207, both above 147,000. ✓ *What was left out?* The cost of the ship, and the fact that a sea cable is harder to repair. Both speak for less sea and for a smaller x.

### Example 2: Your move. A pipe for the upper field

A farm pumps 10 litres of water a second through 500 metres of pipe to a field. A narrow pipe is cheap to buy and dear to run, because the water rubs along the wall. For a pipe with the inside diameter d, in **decimetres**, the farm has these two numbers for the 15 years that the pipe will last:

- the pipe costs 5,000 · d dollars,
- the electricity against the friction costs $$\tfrac{4000}{d^5}$$ dollars.

The shop sells the inside diameters 0.9, 1.1, 1.25 and 1.6. Go through the parts on paper.

<details class="check" markdown="1">
<summary>Part (a): Which diameter would be best if every size could be had?</summary>

The objective is the total cost of 15 years, $$K(d) = 5000\,d + 4000\,d^{-5}$$ for d > 0.

$$K'(d) = 5000 - \frac{20{,}000}{d^6}$$

It is 0 when d⁶ = 4, so $$d = \sqrt[6]{4} = \sqrt[3]{2} = 1.26$$. K′ is negative before and positive after. The cost is 6,300 + 1,260 = 7,560 dollars.

</details>

<details class="check" markdown="1">
<summary>Part (b): Which size from the shop?</summary>

There is one valley, so only the neighbours of 1.26 can win.

| d | pipe | power | total |
| --- | --- | --- | --- |
| 0.9 | 4,500 | 6,774 | 11,274 |
| 1.1 | 5,500 | 2,484 | 7,984 |
| 1.25 | 6,250 | 1,311 | 7,561 |
| 1.6 | 8,000 | 381 | 8,381 |

The 1.25 is as good as perfect. The table also shows that the two sides are not alike. A pipe that is 0.36 too narrow costs 3,714 dollars more than the best, and one that is 0.34 too wide costs 821. The fifth power is steep on the narrow side.

{% include figure.html name="opt-pipe" caption="The price of the pipe, the price of the electricity and their sum, against the diameter. The four sizes from the shop are marked on the sum. To the left of the valley the cost shoots up, and to the right it climbs slowly." %}

</details>

<details class="check" markdown="1">
<summary>Part (c): A neighbour shows a bill: 4,000 dollars for the pipe, 4,000 for 15 years of electricity. Is the neighbour's pipe well chosen?</summary>

No, and you can tell without the length, the flow or the diameter. If d grows by 1 per cent, the pipe costs 1 per cent more and the electricity 5 per cent less. At the best diameter the two changes cancel, so the electricity must cost *one fifth* of the pipe. Here it costs as much as the pipe. One per cent more diameter would cost 40 dollars and save about 200. The pipe is too narrow.

In part (a) the ratio was 6,300 to 1,260, five to one. ✓

</details>

<details class="check" markdown="1">
<summary>Part (d): In a few years the farm may need twice the flow. The friction cost goes with the cube of the flow. What does that do to the choice?</summary>

With twice the flow the electricity costs 8 times as much, $$\tfrac{32{,}000}{d^5}$$, and the best diameter is $$\sqrt[6]{32} = 1.78$$. Compare the two sizes in question under both futures:

| d | flow as now | twice the flow |
| --- | --- | --- |
| 1.25 | 7,561 | 16,736 |
| 1.6 | 8,381 | 11,052 |

The wider pipe costs 820 dollars more if nothing changes, and saves 5,684 if the flow doubles at once. If it doubles only after five of the fifteen years, the saving is still about 3,500. So it is the better choice even if the farm thinks that doubling is not very likely. When you are not sure about the numbers, look at what a mistake costs *on each side*, and lean to the cheap side.

</details>

### Example 3: Off the usual path. The longest pole round the corner

Two workers carry a straight water pipe through a house. They come along a passage that is 1.6 metres wide and have to turn at a right angle into one that is 0.9 metres wide. The pipe is carried level. **How long can it be at most?** They would like to bring one of 4 metres.

**The wrong turn.** "At most" sounds like a maximum. Let θ be the angle between the pipe and the direction of the wide passage, along which they come. A pipe that touches the inner corner and both outer walls has the length

$$L(\theta) = \frac{1.6}{\sin\theta} + \frac{0.9}{\cos\theta}$$

The first piece spans the wide passage and the second one the narrow passage. Now look for the largest value of L between 0 and 90 degrees. There is none. At both ends L grows without bound. The derivative has a single zero, and there L has its *smallest* value, 3.49. "So the shortest pipe is 3.49 metres?" That makes no sense either, because a shorter pipe passes without any trouble.

*How to notice:* the function has the wrong kind of extremum. When this happens, do not repair the calculation. Go back to the first question and say in words what L is.

L(θ) is the room that the corner offers **at the angle θ**. On its way round, the pipe has to turn through *every* angle from 0 to 90 degrees. It gets round only if it is no longer than the room at each of them. So its length must not exceed the *smallest* room. The longest pipe that passes is the smallest value of L. The word "every" in the story has turned the maximum into a minimum.

<details class="check" markdown="1">
<summary>Part (a): Find the smallest value of L by hand</summary>

The chain rule on $$1.6\,(\sin\theta)^{-1} + 0.9\,(\cos\theta)^{-1}$$ gives

$$L'(\theta) = -\frac{1.6\cos\theta}{\sin^2\theta} + \frac{0.9\sin\theta}{\cos^2\theta}$$

It is 0 when $$0.9\sin^3\theta = 1.6\cos^3\theta$$, so

$$\tan^3\theta = \frac{1.6}{0.9} = 1.778 \qquad \tan\theta = 1.2114$$

and θ = 50.46°. The first part of L′ is negative and shrinks in size, the second is positive and grows, so there is one change, from − to +. With sin θ = 0.7712 and cos θ = 0.6366,

$$\begin{aligned} L &= \frac{1.6}{0.7712} + \frac{0.9}{0.6366} \\[4pt] &= 2.075 + 1.414 = 3.49 \end{aligned}$$

A level pipe of 4 metres does not get round. *What did the story lose?* The pipe was drawn as a line. A real one has a thickness, and that takes room away: for a pipe 5 centimetres across the limit falls to about 3.39 metres. So leave a margin.

{% include figure.html name="opt-corner" caption="Left: the corner from above, with a pipe that touches the inner corner and both outer walls at the narrowest angle. Right: the room for a pipe at each angle. A pipe of 3.4 metres fits under the curve at every angle. One of 4 metres is too long between about 33 and 66 degrees." %}

</details>

<details class="check" markdown="1">
<summary>Part (b): The ceiling is 2.4 metres high. Does the pipe of 4 metres pass if it is carried at a slant?</summary>

Seen from above, a slanted pipe is shorter. If one end is at the floor and the other at the ceiling, a pipe of length p has the outline $$\sqrt{p^2 - 2.4^2}$$ on the floor. This must be at most 3.49:

$$p \le \sqrt{3.488^2 + 2.4^2} = 4.23$$

The pipe of 4 metres passes. "Carried level" was a condition in the story, and nobody had asked whether it was necessary. Movers know this without a formula: tilt it.

</details>

<details class="check" markdown="1">
<summary>Part (c): One of the two passages can be made 10 centimetres wider. Which one?</summary>

Use the envelope theorem of lesson 9.11. When a number in the problem moves, the best angle moves as well, but to first order only the direct effect counts. So L gains

$$\frac{1}{\sin\theta} = 1.30 \qquad \text{or} \qquad \frac{1}{\cos\theta} = 1.57$$

for each metre of width in the wide or in the narrow passage. Widen the narrow one. Ten centimetres give about 16 centimetres of pipe there, and 13 in the wide one.

</details>

**What to take along.** Whenever a story says *for every*, *at all times* or *in the worst case*, there are two layers: a worst case that you must find, and a best choice that you make against it. "The largest load that the bridge carries wherever the lorry stands" is a smallest value over all places. Say the sentence slowly and mark the word "every".

## What people get wrong

- **"I differentiated the first formula I wrote down."** The first formula has two letters that are tied together, and one of them was treated as a number. *How to notice:* count the letters. If there are two and a constraint has not been used, it is too early.
- **"The objective is the cost."** For what? A day, a trip, a piece, a year? *How to notice:* write the unit beside the function. If you cannot, you do not know yet what you are computing.
- **"The margin is best at 30 dollars, so that is the price."** A quotient can be large because its bottom is tiny. *How to notice:* try an absurd choice. If the objective praises it, a cost or a benefit is missing.
- **"The formula has a zero at 250, so that is the answer."** The story allowed only 0 to 200. *How to notice:* write the range beside the function before you differentiate, in the words of the story.
- **"The best number is 5.5, so 5 or 6, it does not matter."** It may matter, when one side of the valley is steep. *How to notice:* work out both neighbours.
- **"The two parts must be equal at the best place."** Only when the powers are 1 and −1, or m and −m. *How to notice:* change x by 1 per cent and see what each part does.
- **"There is no maximum, so the problem has no answer."** Perhaps the word "every" in the story asks for a smallest value. *How to notice:* say in words what the function gives. If it is a limit that must hold everywhere, look for the tightest place.
- **"Our plan is best for the average customer."** An average customer may not exist, and the best plan for the average need not be best on average. *How to notice:* work out the result for two very different days, and average the results.
- **"The computer found the optimum, so we are done."** It found the optimum of the function that was typed in. *How to notice:* read the answer to somebody who knows the business and has not seen the formula.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** *Only translate.* For each story write the objective as a function of one letter, and its range. Do not solve anything yet.

- (a) A farmer has 60 metres of fence for a rectangular field on a straight river. The side along the river needs no fence. The area should be as large as possible.
- (b) An open box with a square base is to hold 4,000 cubic centimetres. It should need as little cardboard as possible.
- (c) Two positive numbers have the product 50. Their sum should be small.
- (d) Which point of the line y = 2x + 1 is nearest to the point (4, 0)?
- (e) A guest house lets all of its 40 rooms at 80 dollars a night. For every 5 dollars more, 2 rooms stay empty. The takings of a night should be large.
- (f) A rectangle stands on the x-axis, and its two upper corners lie on the curve $$y = 12 - x^2$$. Its area should be large.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Let x be the length of each of the two sides that run away from the river, in metres. The third side is 60 − 2x. So A(x) = x(60 − 2x) for x from 0 to 30.

(b) Base side x, height h, both in centimetres. The constraint x²h = 4,000 gives $$h = \tfrac{4000}{x^2}$$. The base is x² and the four walls are 4xh, so $$S(x) = x^2 + \tfrac{16{,}000}{x}$$ for x > 0.

(c) $$s(x) = x + \tfrac{50}{x}$$ for x > 0.

(d) A point of the line is (x, 2x + 1). The *square* of the distance does as well as the distance: $$D(x) = (x - 4)^2 + (2x + 1)^2 = 5x^2 - 4x + 17$$, for all x.

(e) Let n be the number of steps of 5 dollars. The price is 80 + 5n and the number of rooms 40 − 2n, so R(n) = (80 + 5n)(40 − 2n) for n = 0, 1, …, 20.

(f) Let x > 0 be the right end of the base. The base is 2x wide and the height is 12 − x², so A(x) = 2x(12 − x²) for x from 0 to $$\sqrt{12} = 3.46$$.

**Check.** One value for each. (a) x = 10 gives a field of 10 by 40, 400. ✓ (b) x = 10 gives h = 40 and 100 + 1,600 = 1,700. ✓ (e) n = 0 gives 80 · 40 = 3,200. ✓

**Answer:** (a) x(60 − 2x) on $$[0, 30]$$. (b) x² + 16,000/x, x > 0. (c) x + 50/x, x > 0. (d) 5x² − 4x + 17. (e) (80 + 5n)(40 − 2n), n from 0 to 20. (f) 2x(12 − x²) on $$[0, \sqrt{12}]$$.

</details>

**2.** Now finish all six, and answer the question of each story in its own words.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A′ = 60 − 4x is 0 at x = 15. The field is 15 by 30 metres, with the long side along the river: 450 square metres.

(b) $$S' = 2x - \tfrac{16{,}000}{x^2}$$ is 0 when x³ = 8,000, at x = 20. Then h = 10. The box is half as high as it is wide and needs 400 + 800 = 1,200 square centimetres.

(c) The two parts are equal at $$x = \sqrt{50} = 7.07$$. Both numbers are 7.07 and the sum is 14.14.

(d) D′ = 10x − 4 is 0 at x = 0.4. The point is (0.4, 1.8), at the distance $$\sqrt{16.2} = 4.02$$.

(e) Multiplied out, R(n) = 3,200 + 40n − 10n². R′ = 40 − 20n is 0 at n = 2, a whole number. The price is 90 dollars, 36 rooms are let, and the takings are 3,240 dollars.

(f) A′ = 24 − 6x² is 0 at x = 2. The rectangle is 4 wide and 8 high, with the area 32.

*Why these places are the best and not only level.* In (a) and (f) the area is 0 at both edges of the range, in (e) the edges give 3,200 and 0, and there is one critical point between them with a larger value: list and compare. In (b), (c) and (d) the derivative goes from − to + at the only critical point, so the rule of one makes it the smallest value.

**Check.** (d) The line from (4, 0) to (0.4, 1.8) has the slope $$\tfrac{1.8}{-3.6} = -\tfrac12$$, which is at a right angle to a line with the slope 2. ✓ (b) The walls cost 800 and the base 400, one to two, as the powers 2 and −1 demand. ✓

**Answer:** (a) 15 m by 30 m. (b) 20 by 20 by 10 cm. (c) both 7.07. (d) (0.4, 1.8). (e) 90 dollars. (f) 4 by 8.

</details>

**3.** Find the smallest value for x > 0 and the two parts at the best place. Use the pattern of Step 3 and not the derivative.

- (a) $$3x + \tfrac{12}{x}$$
- (b) $$0.5x + \tfrac{200}{x}$$
- (c) $$2x + 3 + \tfrac{50}{x}$$
- (d) $$x^2 + \tfrac{54}{x}$$
- (e) $$x + \tfrac{20}{x}$$, but only for x ≥ 6
- (f) $$4n + \tfrac{150}{n}$$ for whole numbers n

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$x = \sqrt{4} = 2$$. The parts are 6 and 6, the sum 12.

(b) $$x = \sqrt{400} = 20$$. The parts are 10 and 10, the sum 20.

(c) The 3 does not depend on x and cannot move the best place. $$x = \sqrt{25} = 5$$, the parts are 10 and 10, the sum 23.

(d) The powers are 2 and −1. One per cent more x means 2 per cent more of the first part and 1 per cent less of the second, so the second part is twice the first: $$\tfrac{54}{x} = 2x^2$$, x³ = 27, x = 3. The parts are 9 and 18, the sum 27.

(e) The bottom is at $$\sqrt{20} = 4.47$$, outside the range. To the right of it the sum rises, so the best allowed place is the edge x = 6, with 6 + 3.33 = 9.33. The parts are not equal, and they need not be.

(f) $$\sqrt{37.5} = 6.12$$. Its neighbours are 6 with 24 + 25 = 49 and 7 with 28 + 21.43 = 49.43. The best is n = 6.

**Check.** (d) At 2.9 the sum is 8.41 + 18.62 = 27.03 and at 3.1 it is 9.61 + 17.42 = 27.03. Both are above 27. ✓

**Answer:** (a) 12 at 2. (b) 20 at 20. (c) 23 at 5. (d) 27 at 3. (e) 9.33 at the edge 6. (f) 49 at n = 6.

</details>

**4.** *Be careful what you ask for.* Each of these goals is meant well. For each one name an absurd choice that gets the best possible mark. Then repair the goal.

- (a) A help line: "The average call should be as short as possible."
- (b) A bus company: "Each bus should carry as many passengers as possible."
- (c) A factory: "There should be as few faulty parts a day as possible."
- (d) A smoke detector: "It should give as few false alarms as possible."
- (e) A school: "Of the pupils who take the final examination, as large a share as possible should pass."

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Hang up at once. The calls last one second, and nobody is helped. Repair: the cost of the staff for each problem that was *solved*, or the time until the caller's problem is gone, further calls included.

(b) Run one bus a day. It will be packed to the doors, and most people will have walked. Repair: put a price on the waiting time of the passengers and add the cost of the buses. That is the pattern of Step 3: more buses cost more and make the waiting shorter.

(c) Make nothing. Repair: faulty parts as a share of all parts, together with a number of parts that has to be made. Or the cost for each *good* part.

(d) Take the battery out. Repair: count the missed fires as well, and say how many false alarms one missed fire is worth. Neither count alone is an objective.

(e) Let only the best pupil take the examination. Repair: count those who pass out of all who *started*.

**Check.** In every case the goal looks at one side only. Something that is lost at the absurd choice did not appear in the function. ✓

**Answer:** (a) Hang up. (b) One bus a day. (c) Stop the machines. (d) Remove the battery. (e) Turn all but one away. The repair always brings in what the first version left out.

</details>

**5.** Each of these solutions contains one mistake. Find it, and give the right result.

- (a) "A sheet of 20 by 20 centimetres. I cut a square of side x from each corner and fold up the walls. V = x(20 − 2x)², and V′ = (20 − 2x)(20 − 6x) is 0 at x = 10 and at x = 3.33. Ten is larger, so x = 10."
- (b) "Two numbers have the sum 12. The product of the first with the square of the second should be large. P = xy², so P′ = y² + 2xy, which is 0 only at y = 0 or y = −2x. There is no maximum."
- (c) "A cleaning costs 1,620 dollars and T days of dust cost 5T² dollars in all. One round costs 5T² + 1,620. This is smallest at T = 0, so the panels must be cleaned all the time."
- (d) "The cost of n filters is $$n + \tfrac{1236}{n^4}$$. The derivative is 0 at n = 5.48, and that is nearer to 5. Take 5 filters."
- (e) "For the lorry of Step 2 the best speed is 62. If the road is so bad that only 50 is possible, the derivative is not 0 there, so there is no best speed."

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At x = 10 nothing is left of the base, and V = 0. The larger *place* was taken for the larger *value*. V(3.33) = 3.33 · 13.33² = 593 cubic centimetres is the largest.

(b) The derivative with respect to x treated y as if it did not move along. Use the constraint first: with x = 12 − y the product is 12y² − y³, with the derivative 24y − 3y². It is 0 at y = 8, and then x = 4 and P = 256. (Or keep both letters: y′ = −1, so P′ = y² − 2xy, which is 0 when y = 2x.)

(c) The objective is the cost of a *round*, and short rounds are cheap because they are short. What is paid is the cost of a day. Divide by T: $$5T + \tfrac{1620}{T}$$, with the best T at 18.

(d) The neighbours have to be compared. 5 filters cost 5 + 1.98 = 6.98, and 6 filters cost 6 + 0.95 = 6.95. Six is better, although 5.48 is nearer to 5. On the left side the fourth power is steep.

(e) The range now ends at 50, and an edge needs no level tangent. On the range from 40 to 50 the derivative is negative, so the cost falls all the way. The best speed is 50.

**Check.** (a) V(3) = 3 · 14² = 588 and V(4) = 4 · 12² = 576, both below 593. ✓ (b) 3 · 9² = 243 and 5 · 7² = 245, both below 256. ✓

**Answer:** (a) 3.33 cm. (b) 4 and 8. (c) Divide by T, 18 days. (d) 6 filters. (e) 50, the edge.

</details>

### In the wild

**6.** *A text from 1915.* Ford W. Harris, an engineer, asked how many pieces a factory should make at one go. His chapter "Fixing the Size of Lots" stands in the handbook *Operation and Costs* (A. W. Shaw Company, 1915, pages 47 to 52). Before each lot a machine has to be set up. He gives these letters:

> M equals the number of units used per month (movement). C equals the quantity cost of a unit in dollars or the unit cost. S equals the set-up cost of an order in dollars.

and X is the unknown size of the lot. For interest and depreciation he takes ten per cent of the value of the stock in a year. About the stock he says:

> The average stock, if the movement is regular, it will be evident, is one-half of X.

To the value of that average stock, $$\tfrac12CX$$, he adds half of a set-up, $$\tfrac12S$$, because the money for it is tied up as well.

- (a) Translate. Write the cost Y of *one piece*, in dollars, as a function of X: its share of the yearly interest, its share of the set-up, and C.
- (b) At this point Harris writes: "As the solution of this problem involves higher mathematics, suffice it to say that the value for X that will give the minimum value to Y, reduces to the square root of (240 MS divided by C)." Supply the higher mathematics.
- (c) His example has M = 1,000, S = 2 and C = 0.10. He finds 2,190 units and "the least total cost possible will be about 0.188 cents", without the C. He goes on: "This quantity can vary from 1,000 to 5,000, and the additional cost will be only about 0.05 cent." Check all three statements.
- (d) In one place the book says: "Then X equals K times the square of M." In another it says that the consumption "must increase four-fold to warrant doubling the manufacturing quantities". These two cannot both be right. Which one is, and what is missing in the other?
- (e) Near the end he mentions an objection: interest should be charged "also on the set-up cost". Such points, he says, "are too fine-spun to be practical". Look at your formula. Where is this interest, and what does it do to the best X?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The average stock ties up $$\tfrac12(CX + S)$$ dollars. Ten per cent of it in a year is $$\tfrac{1}{20}(CX + S)$$. In a year 12M pieces are used, so each piece carries $$\tfrac{CX + S}{240M}$$. Each piece also carries $$\tfrac{S}{X}$$ of the set-up. Together

$$Y(X) = \frac{CX + S}{240\,M} + \frac{S}{X} + C$$

This is the formula in the book.

(b) Take it apart. Only two terms contain X: $$\tfrac{C}{240M}\,X$$ and $$\tfrac{S}{X}$$. It is the pattern of Step 3 with $$a = \tfrac{C}{240M}$$ and b = S:

$$X = \sqrt{\frac{b}{a}} = \sqrt{\frac{240\,M\,S}{C}}$$

(c) $$X = \sqrt{240 \cdot 1000 \cdot 2 / 0.10} = \sqrt{4{,}800{,}000} = 2191$$. ✓ In cents, the two parts at the best place are 0.0913 each, and $$\tfrac{S}{240M}$$ is 0.0008, so the least cost is 0.183 cents and not 0.188. At 1,000 pieces it is 0.0425 + 0.2 = 0.2425, which is 0.059 more, and at 5,000 it is 0.2092 + 0.04 = 0.2492, which is 0.066 more. "About 0.05" is a little too kind, but the message is right. Less than half the best lot, or more than twice it, costs less than a tenth of a cent on an article for ten cents.

(d) X grows with $$\sqrt M$$. So four times the consumption doubles the lot, and the second sentence is right. In the first the word "root" is missing: K times the square *root* of M. With the square, four times the consumption would mean lots that are 16 times as large. One trial with a number finds the misprint.

(e) It is in the formula already, as the term $$\tfrac{S}{240M}$$. It does not contain X. A cost that is the same for every choice cannot move the best place. Harris could have answered the objection with better words than "fine-spun": it changes the cost by 0.0008 cents and the best lot by nothing.

**Check.** The doubling rule of Step 3 predicts the cost at 5,000: k = 2.28 and $$\tfrac12(2.28 + 0.44) = 1.36$$ times 0.1826, which is 0.248. ✓

**Answer:** (a) Y as above. (b) The two terms with X are equal at the best place. (c) 2,191 pieces, 0.183 cents and not 0.188, and 0.06 to 0.07 cents more at the two ends. (d) "Four-fold" is right, and the other sentence lacks the word "root". (e) S/(240M) is a constant and does not move the best X.

</details>

**7.** A boat makes trips to a seal colony and holds 60 people. The price list for groups says: "40 dollars each for up to 25 people. For every person beyond 25, the price for *everybody* in the group falls by 0.80 dollars." Fuel, crew and the snack cost the owner 6 dollars a head and a fixed sum for each trip.

- (a) Write the takings from a group of n people, for all n from 1 to 60.
- (b) Which size of group brings the largest takings? And the most money after the 6 dollars a head?
- (c) A group of 45 asks for a trip. What does the owner notice, compared with a group of 30?
- (d) What does a full boat of 60 pay, and a group of 18? What is wrong with this price list, in one sentence?
- (e) Repair the list with one more line.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Two pieces. For n ≤ 25 the takings are 40n. Beyond that the price is 40 − 0.8(n − 25) = 60 − 0.8n, so

$$R(n) = n\,(60 - 0.8\,n) \qquad \text{for } 25 \le n \le 60$$

At n = 25 both formulas give 1,000. ✓

(b) The first piece climbs up to its edge. In the second, R′ = 60 − 1.6n is 0 at n = 37.5. The neighbours are 37 and 38, and the parabola is symmetrical, so both give 1,124.80 dollars. After the 6 dollars a head the function is n(54 − 0.8n), with the top at 33.75. Now 34 people leave 911.20 and 33 leave 910.80. So the most money comes from 34 people. The fixed sum for the trip does not matter here.

(c) R(45) = 45 · 24 = 1,080 and R(30) = 30 · 36 = 1,080. The group of 45 pays the same in all as the group of 30, and fifteen of them travel for nothing. With the cost of 6 dollars a head the owner is worse off by 90 dollars.

(d) A full boat pays 60 · 12 = 720 dollars, and a group of 18 also pays 720. Beyond 38 people every further passenger brings less than the discount takes away from all the others.

(e) For example: "The price does not fall below 30 dollars." That price is reached at n = 37.5, just where the takings stop growing. From there on every passenger brings 30 dollars again.

**Check.** R(37) = 37 · 30.4 = 1,124.8 and R(38) = 38 · 29.6 = 1,124.8. ✓

**Answer:** (a) 40n up to 25, then n(60 − 0.8n). (b) 37 or 38 for the takings, 34 for what is left. (c) Both groups pay 1,080. (d) Both pay 720. The discount is given to everybody and grows without a limit. (e) A lowest price of 30 dollars.

</details>

**8.** A roof gutter is bent from a strip of sheet that is 30 centimetres wide. The middle third stays flat, and the two outer thirds are bent up by the angle θ. The larger the cross-section, the more rain it carries.

- (a) Why is the angle a better letter here than the depth of the gutter?
- (b) Write the area of the cross-section as a function of θ and find the best angle.
- (c) Compare with a gutter with upright walls, once with thirds, and once with the best height for upright walls.
- (d) A half circle bent from the same strip has the area 143.2. How much does the best gutter with straight walls lose against it?
- (e) Now keep the 60 degrees and let the walls have the length x, with a base of 30 − 2x. Which x is best? Does this prove that thirds with 60 degrees are the best of *all* gutters with two equal straight walls?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Something turns. The depth is 10 sin θ and the width at the top 10 + 20 cos θ. With the depth as the letter, the width would need a root.

(b) The cross-section is a trapezium with the parallel sides 10 and 10 + 20 cos θ and the height 10 sin θ:

$$A(\theta) = 100\,\sin\theta\,(1 + \cos\theta)$$

The product rule gives $$100\,(\cos\theta + \cos^2\theta - \sin^2\theta)$$. Replace sin²θ by 1 − cos²θ:

$$\begin{aligned} A'(\theta) &= 100\,(2\cos^2\theta + \cos\theta - 1) \\[4pt] &= 100\,(2\cos\theta - 1)(\cos\theta + 1) \end{aligned}$$

Between 0 and 180 degrees only the first bracket can be 0, at cos θ = ½. It changes from + to −. The best angle is 60 degrees, and the area is $$100 \cdot 0.8660 \cdot 1.5 = 129.9$$ square centimetres.

(c) Upright walls and thirds: 10 · 10 = 100. With upright walls of the height x the area is x(30 − 2x), which is best at x = 7.5 with 112.5. The slanted walls carry 15 per cent more than that.

(d) 129.9 is 9 per cent less than 143.2. Three straight pieces come quite close to the curve.

(e) The height is $$x\,\tfrac{\sqrt3}{2}$$ and the mean width is 30 − 2x + ½x = 30 − 1.5x. So the area is $$\tfrac{\sqrt3}{2}\,(30x - 1.5x^2)$$, best at x = 10: thirds again.

It does not prove it. We have shown that with thirds no other angle is better, and that with 60 degrees no other length is better. Somebody who changes *both at once* has not been answered. On a mountain ridge that runs to the north-east, a step to the north and a step to the east can both lead down, and a step along the ridge can lead up. Here the gutter is in fact the best, but the proof needs both letters at once, and that is Stage 13.

{% include figure.html name="opt-gutter" caption="Three gutters from the same strip of sheet: upright walls of the best height, walls at 60 degrees, and a half circle. Below, the area against the angle when the walls are thirds." %}

**Check.** At 45 degrees the area is 120.7 and at 75 degrees 121.6, both below 129.9. ✓

**Answer:** (a) The angle avoids a root. (b) 60 degrees, 129.9 cm². (c) 100 and 112.5. (d) 9 per cent. (e) x = 10. No, because both letters may change together.

</details>

**9.** A web service gets λ requests a second, at random moments. Its computers can handle μ requests a second, with μ larger than λ. Stage 14 will show that on average $$\tfrac{\lambda}{\mu - \lambda}$$ requests are then inside the service, waiting or in work. A capacity of one request a second costs 2 dollars a day. Every request inside the service, on average over the day, costs 8 dollars a day in customers who lose patience.

- (a) Take λ = 100. Choose a good letter, write the cost of a day, and find the best capacity.
- (b) How large a share of the capacity is then in use? What does the spare capacity cost, and what does the waiting cost?
- (c) The service grows to λ = 400. Find the best capacity again. How large is the share in use now, and what does the *spare* capacity follow?
- (d) Two services with 100 requests a second each have their own computers. What do they save each day by putting the computers together?
- (e) A manager says: "One per cent of spare capacity is enough, everything else is waste." Work out the cost for λ = 100 at 99 per cent use. Which rule of Step 2 has been broken?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The good letter is the spare capacity s = μ − λ, because the waiting depends on it alone. Then μ = 100 + s and

$$\begin{aligned} K(s) &= 2\,(100 + s) + \frac{800}{s} \\[4pt] &= 200 + 2s + \frac{800}{s} \end{aligned}$$

for s > 0. The two parts with s are equal at $$s = \sqrt{400} = 20$$. The best capacity is 120 requests a second, and a day costs 200 + 40 + 40 = 280 dollars.

(b) 100 of 120 are in use, 83 per cent. The spare part costs 40 dollars, and the waiting costs 40.

(c) The second part becomes $$\tfrac{3200}{s}$$ and $$s = \sqrt{1600} = 40$$. The capacity is 440, and 91 per cent of it is in use. Four times the traffic needs only twice the spare capacity: it follows the *square root* of the traffic. Large services can run fuller than small ones and still answer as fast or faster.

(d) Apart, each pays 80 dollars a day for spare capacity and waiting, 160 together. Joined, λ = 200 and $$s = \sqrt{800} = 28.3$$, with 56.57 dollars for each of the two parts, 113 in all. They save 47 dollars a day. When one of them is busy, the other often is not.

(e) 99 per cent use means μ = 101.01 and s = 1.01. The spare capacity costs 2 dollars and the waiting $$\tfrac{800}{1.01} = 792$$. That is 794 dollars and not 80. "As little waste as possible" sees only one of the two costs. Its absurd choice, no spare capacity at all, leads to a queue that grows without end.

{% include figure.html name="opt-queue" caption="The cost of a day apart from the fixed 200 dollars, against the spare capacity, for 100 requests a second. To the left the waiting takes over. Twenty is the best, and one is a disaster." %}

**Check.** Neighbours in (a): s = 19 gives 38 + 42.11 = 80.11 and s = 21 gives 42 + 38.10 = 80.10. ✓

**Answer:** (a) s = 20, capacity 120, 280 dollars. (b) 83 per cent, 40 and 40. (c) 440, 91 per cent, the square root of the traffic. (d) 47 dollars a day. (e) 794 instead of 80. The objective had left out a cost.

</details>

**10.** Two villages lie on the same side of a straight river, 3 and 5 kilometres from it. The points of the river nearest to them are 6 kilometres apart. A pump on the bank is to supply both, each through its own straight pipe.

- (a) Write the total length of pipe and find the best place for the pump. At the best place, what do the two angles at the river have to do with each other?
- (b) Find the same place with a ruler and without calculus: put the second village on the other side of the river, at the same distance.
- (c) A pump house already stands at the bridge, 4 kilometres from the point nearest to the first village. How much more pipe does it need?
- (d) The pipe to the second village has to be stronger and costs twice as much for each kilometre. Which condition replaces the one of (a)?
- (e) An engineer looks at the plan and says: "Let the two pipes share the first stretch." One pipe goes straight up from the river, and at a fork it splits into two. The three pipes meet there at angles of 120 degrees. Work out the total length for the fork at the point 1.268 kilometres along and 2.268 kilometres up. What does this say about (a)?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Let x be the distance along the river from the point nearest to the first village. The total is

$$\ell(x) = \sqrt{x^2 + 9} + \sqrt{(6 - x)^2 + 25}$$

for x from 0 to 6. The derivative is sin α − sin β, with the angles between the pipes and the perpendicular to the river. So the two angles must be equal. Then the two right triangles have the same shape: $$\tfrac{x}{3} = \tfrac{6 - x}{5}$$, and x = 2.25. The pipes are 3.75 and 6.25 kilometres long, 10 in all.

(b) Mirror the second village in the river. A pipe to the village and a pipe to its mirror image are equally long. So we look for the shortest way from the first village to a point on the other side, and that is a straight line. It crosses the river at x = 2.25, and its length is $$\sqrt{6^2 + 8^2} = 10$$. The equal angles are the angles of a mirror: light that is reflected takes this way too.

(c) $$\ell(4) = 5 + \sqrt{29} = 10.39$$. That is 0.39 kilometres more, 4 per cent. It may well be cheaper than a new pump house.

(d) The derivative is now sin α − 2 sin β, so sin α must be twice sin β. The mirror is of no use any more, and the place, x = 3.85, has to be found by bracketing. The dear pipe goes more directly.

(e) From the fork to the first village it is 1.268 along and 0.732 up, which is 1.464 kilometres. To the second it is 4.732 along and 2.732 up, 5.464 kilometres. The common pipe has 2.268. The sum is 9.196 kilometres, 8 per cent less than 10.

There is no mistake in (a). It found the best plan *among those with two separate pipes*. A letter x that moves the pump along the river cannot see a plan with a fork. The largest gain is often not in a better value of x but in a better question 2: what may be chosen?

{% include figure.html name="opt-river" caption="Left: the two villages, the pump at 2.25 kilometres and the mirror image of the second village. Right: the plan with a common pipe and a fork, which needs 8 per cent less pipe." %}

**Check.** (a) Sines: 2.25 ÷ 3.75 = 0.6 and 3.75 ÷ 6.25 = 0.6. ✓ (d) At 3.85 the sines are 0.789 and 0.395. ✓

**Answer:** (a) x = 2.25, 10 km, equal angles. (b) The straight line to the mirror image. (c) 0.39 km, 4 per cent. (d) sin α = 2 sin β. (e) 9.196 km. The best of a family of plans need not be the best plan.

</details>

### Stretch

**11.** *How forgiving is a best place?* Let $$S(x) = A(x) + B(x)$$ with a growing part $$A = a\,x^m$$ and a shrinking part $$B = b\,x^{-n}$$, all numbers positive.

- (a) Show with per cents that mA = nB at the best place, and that the total there is $$A\left(1 + \tfrac mn\right)$$.
- (b) Solve for the best x. If b grows by 1 per cent, by how many per cent does the best x grow?
- (c) In Example 2, electricity becomes 10 per cent dearer. How much wider should the pipe be?
- (d) Let x be off the best place by a small share h, so x is multiplied by 1 + h. Show that the total grows by about the share $$\tfrac12\,m\,n\,h^2$$. Hint: use the second-order parabola of lesson 9.10 for $$(1 + h)^m$$ and $$(1 + h)^{-n}$$.
- (e) Compare the cleaning of the panels, the can and the pipe: what does a miss of 10 per cent cost in each? Test the pipe with exact numbers on both sides.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) If x grows by a small share h, then A grows by m·h of itself and B shrinks by n·h of itself. At the best place the change is 0 to first order: mA·h = nB·h. So $$B = \tfrac mn A$$, and the total is $$A + \tfrac mn A$$.

(b) $$m\,a\,x^m = n\,b\,x^{-n}$$ gives

$$x^{m+n} = \frac{n\,b}{m\,a}$$

One per cent more b is one per cent more of $$x^{m+n}$$, and so $$\tfrac{1}{m + n}$$ per cent more x.

(c) m = 1 and n = 5, so the best diameter grows by 10 ÷ 6 = 1.7 per cent. Exactly, $$1.1^{1/6} = 1.016$$, or 1.6 per cent: from 1.26 to 1.28. The shop does not have it. Dearer electricity changes the choice only when the price moves a great deal.

(d) To second order $$(1 + h)^m = 1 + mh + \tfrac12m(m - 1)h^2$$ and $$(1 + h)^{-n} = 1 - nh + \tfrac12n(n + 1)h^2$$. The terms with h cancel, because mA = nB. The terms with h² add up to

$$\begin{aligned} &\tfrac12h^2\,\bigl(m(m - 1)A + n(n + 1)B\bigr) \\[4pt] &= \tfrac12h^2\,\bigl((m - 1) + (n + 1)\bigr)\,mA \\[4pt] &= \tfrac12h^2\,(m + n)\,mA \end{aligned}$$

where nB was replaced by mA. The total is $$A\,\tfrac{m + n}{n}$$. Divide: the share is $$\tfrac12\,m\,n\,h^2$$.

(e) With h = 0.1, h² is 0.01.

| problem | m, n | cost of a 10 % miss |
| --- | --- | --- |
| panels | 1, 1 | 0.5 % |
| can | 2, 1 | 1 % |
| pipe | 1, 5 | 2.5 % |

For the pipe the exact shares are $$\tfrac16(5 \cdot 1.1 + 1.1^{-5}) = 1.0202$$ and $$\tfrac16(5 \cdot 0.9 + 0.9^{-5}) = 1.0323$$: 2.0 per cent on the wide side and 3.2 on the narrow side. The parabola gives the mean of the two sides. It does not see that they differ, because that is an effect of the third order.

**Check.** For m = n = 1 the exact rule of the lesson is $$\tfrac12\left(k + \tfrac1k\right)$$, and k = 1.1 gives 1.0045. The formula says 1.005. ✓

**Answer:** (a) mA = nB, total A(1 + m/n). (b) By 1/(m + n) per cent. (c) About 1.6 per cent. (d) As shown. (e) 0.5, 1 and 2.5 per cent. The larger the powers, the less forgiving.

</details>

**12.** *Keep both letters.* A box with a lid has a square base with the side x and the height h. A square centimetre of base or lid costs p, and a square centimetre of wall costs q. The volume V is fixed.

- (a) Write the cost and the constraint with both letters. Let x change by dx, and find the dh that keeps the volume.
- (b) Show that at the best box px = qh. What is the ratio h/x?
- (c) Show that lid and base together cost half as much as the walls, whatever V, p and q are.
- (d) A removal firm folds the bottom and the lid of its boxes from a double layer, so p = 2q. Which shape should the boxes have? Real removal boxes are lower than that. Name a cost that the function does not know.
- (e) Now turn the question round: the *cost* is fixed, and the volume should be as large as possible. Which shape is best? Explain without a new calculation.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$K = 2p\,x^2 + 4q\,x h$$ and $$V = x^2h$$. The volume stays when

$$\begin{aligned} 2xh\,dx + x^2\,dh &= 0 \\[4pt] dh &= -\frac{2h}{x}\,dx \end{aligned}$$

(b) The change of the cost is

$$\begin{aligned} dK &= (4px + 4qh)\,dx + 4qx\,dh \\[4pt] &= (4px + 4qh - 8qh)\,dx \\[4pt] &= 4\,(px - qh)\,dx \end{aligned}$$

At the best box it is 0, so px = qh and $$\tfrac hx = \tfrac pq$$. When the lid is dear, build higher. As long as px is less than qh, a wider box is cheaper, and beyond that it is dearer. So this is the smallest cost.

(c) Lid and base cost 2px². The walls cost 4qxh = 4x · qh = 4x · px = 4px². One to two. The powers in $$2px^2 + \tfrac{4qV}{x}$$ are 2 and −1, which says the same.

(d) h = 2x: twice as high as wide. Real boxes are lower, because a person has to carry them, they are stacked, and a high narrow box tips over and swallows its contents. None of this is in K.

(e) The same shape. Suppose that some other box had the same cost as the best one and a larger volume. Shrink it a little, until its volume is V again. Now it costs less than the best box for the volume V, which cannot be. "Least cost for a given volume" and "most volume for a given cost" are two questions with one answer. In (b) it shows as well: at the best box a small swap changes neither the cost nor the volume, and it does not matter which of the two you hold fixed first.

**Check.** Take p = q. Then h = x, a cube. With V = 1000 its cost is 600q. A box with x = 9 has h = 12.35 and costs 162 + 444.4 = 606.4. ✓

**Answer:** (a) dh = −(2h/x) dx. (b) px = qh, h/x = p/q. (c) 2px² against 4px². (d) Twice as high as wide. Carrying and stacking are missing. (e) The same shape.

</details>

**13.** *When to stop looking.* You look at 10 flats, one after the other, in a random order. After each visit you have to say yes or no at once, and a flat that you have refused is gone. You want the *best* of the ten. The plan: refuse the first r flats, whatever they are, and then take the first one that is better than all before it.

- (a) What goes wrong when r is very small, and when it is very large?
- (b) Suppose that the best flat is the k-th in the row, with k > r. You get it exactly if the best of the k − 1 flats before it was among the first r. Why? How large is the chance for that?
- (c) The best flat is in each of the ten places with the chance $$\tfrac{1}{10}$$. Show that the plan wins with the chance

$$P(r) = \frac{r}{10}\left(\frac1r + \frac{1}{r + 1} + \dots + \frac19\right)$$

- (d) Compute P for r = 2, 3, 4 and 5. Which r is best?
- (e) For n flats with a large n, write x = r/n for the share that is refused. The sum in the bracket is then close to ln(n/r), by lesson 8.5. Find the best share and the chance that belongs to it.
- (f) Whose objective is this? Describe a person who should stop earlier.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) With a small r you know too little: the first flat that beats two bad ones is taken, and the best is still to come. With a large r the best flat was probably among those you have refused. Two dangers, one for each side, as in Step 3.

(b) If the best of the first k − 1 flats is among the first r, no flat between r and k beats it, so you have said no to all of them and reach number k. If it stands after the first r, you have taken it, or an earlier one, and never reach k. The best of k − 1 flats in random order is in each of the k − 1 places equally often, so the chance for one of the first r is $$\tfrac{r}{k - 1}$$.

(c) Add up over the places where the best flat can be: for each k from r + 1 to 10 the chance is $$\tfrac{1}{10} \cdot \tfrac{r}{k - 1}$$. Take out the factor $$\tfrac{r}{10}$$. The fractions $$\tfrac{1}{k - 1}$$ run from $$\tfrac1r$$ to $$\tfrac19$$.

(d)

| r | bracket | P(r) |
| --- | --- | --- |
| 2 | 1.829 | 0.366 |
| 3 | 1.329 | 0.399 |
| 4 | 0.9956 | 0.398 |
| 5 | 0.7456 | 0.373 |

Refuse the first three. Then you get the best of the ten flats in 40 of 100 cases. A blind choice would get it in 10. And r = 4 is practically as good.

(e) $$P \approx x\,\ln\tfrac1x = -x\ln x$$ for x between 0 and 1. The derivative $$-\ln x - 1$$ is 0 at $$x = \tfrac1e = 0.368$$. It is positive before and negative after, so this is the maximum. Its value is $$-\tfrac1e\,\ln\tfrac1e = \tfrac1e$$, again 0.368. Refuse the first 37 per cent and then take the first that beats them. It works in about 37 of 100 cases, however large the number of flats is. (With few flats the chance is a little higher, as the 40 in 100 of part (d) shows.)

(f) Somebody for whom only the best counts and the second best is worth as little as the worst. That is hardly anybody who needs a flat. And with r = 3 the best flat is among the refused ones in 30 of 100 cases. Then no later flat beats it, and the plan ends with whatever comes last. A person who would be happy with any good flat should refuse fewer at the start. For that person the objective is the average quality of the flat, and it has its best place elsewhere. Before you apply a famous rule, ask which question it answers.

{% include figure.html name="opt-flats" caption="The chance to get the best of ten flats, against the number of flats that are refused at the start. The curve is the formula for a large number of flats. Both are flat around one third." %}

**Check.** r = 9: the plan gets the best flat only if it is the last one. The formula gives $$\tfrac{9}{10} \cdot \tfrac19 = \tfrac{1}{10}$$. ✓

**Answer:** (a) Too little knowledge, or the best is gone. (b) r/(k − 1). (c) Add over k. (d) r = 3, with 0.399. (e) The share 1/e, and the chance is 1/e too. (f) It counts only the very best. Who wants a good flat should stop looking sooner.

</details>

## In a paper

Guillaume Aupy, Anne Benoit, Thomas Hérault, Yves Robert and Jack Dongarra, "Optimal Checkpointing Period: Time vs. Energy", arXiv 1310.8456, 2013.

A very large computer has so many parts that one of them breaks every few hours. A program that runs for weeks would never finish if it had to start again each time. So at regular intervals it stops and writes its whole state to the disks. This is a *checkpoint*. After a failure the program goes back to the last checkpoint and repeats only what came after it. How often should it save? The paper puts the two costs side by side in one sentence:

> Clearly, the shorter the period T, the less work to re-execute, but also the more overhead due to frequent checkpoints in a failure-free execution.

That is Step 3 of this lesson, with panels and dust exchanged for programs and failures.

**From words to a function.** The paper then does what this lesson is about, and it does it in full sentences. Its letters are: T is the time from one checkpoint to the next, C the time to write one, μ the mean time between two failures, D the time to get the machine going again, and R the time to read the last checkpoint. While a checkpoint is written, the program can go on at a part ω of its speed. We take the paper's own numbers in minutes: C = R = 10, D = 1, ω = ½ and μ = 300.

*First cost: the saving.* In each period of the length T, the program works at full speed for T − C and at the speed ω for C. So a period does T − (1 − ω)C minutes of work. For one minute of work the machine needs

$$\frac{T}{T - (1 - \omega)C}$$

minutes, if nothing breaks. *Second cost: the failures.* The paper lists what one failure costs: D + R to get going again, ωC for the work that was done during the last checkpoint and is not in it, and the time since then. About that time it says two things. A failure falls between two checkpoints

> with probability (T − C)/T

and then (T − C)/2 is lost on average. Or it falls into the writing of a checkpoint, with the probability C/T. That checkpoint is then useless, and T − C/2 is lost on average. Do the average yourself:

$$\begin{aligned} &\frac{T - C}{T} \cdot \frac{T - C}{2} + \frac{C}{T}\left(T - \frac C2\right) \\[4pt] &= \frac{T^2 - 2TC + C^2 + 2TC - C^2}{2T} = \frac T2 \end{aligned}$$

All the C have gone. On average half a period is lost, as if checkpoints took no time. The paper gives this result without the lines between.

In a run of the length $$T_{\text{final}}$$ there are $$\tfrac{T_{\text{final}}}{\mu}$$ failures. The unknown time stands on both sides of the equation. Solve for it, and the time for one minute of work is

$$\frac{T}{(T - a)\left(b - \frac{T}{2\mu}\right)}$$

with a = (1 − ω)C and $$b = 1 - \tfrac{D + R + \omega C}{\mu}$$. For our numbers a = 5 and b = 1 − 16/300 = 0.9467.

**The minimum by hand.** Now the paper says only: "This equation is minimized for" and gives its formula (1). Between the two stands a quotient rule on a page of letters, or an idea. Turn the fraction over, as in Step 6 of lesson 9.11, and look for the largest value of

$$\begin{aligned} \frac{(T - a)\left(b - \frac{T}{2\mu}\right)}{T} &= b + \frac{a}{2\mu} \\[4pt] &\quad - \left(\frac{T}{2\mu} + \frac{ab}{T}\right) \end{aligned}$$

The first two terms are constants. The bracket is the pattern of Step 3, one part growing and one shrinking, and it should be as small as possible. The parts are equal when T² = 2μab, so

$$\begin{aligned} T_{\text{time}} &= \sqrt{2\mu\,a\,b} \\[4pt] &= \sqrt{2(1 - \omega)C\,\bigl(\mu - (D + R + \omega C)\bigr)} \end{aligned}$$

This is the paper's formula (1). With numbers, $$\sqrt{2 \cdot 300 \cdot 5 \cdot 0.9467} = 53.3$$ minutes. Save about once an hour, and each minute of work takes 1.286 minutes.

**The same story with another objective.** The paper's real question comes after that. Large computers are limited by their electricity. The best period for *time* is known, it says:

> But will it minimize energy consumption? The answer is negative

because a machine that writes to its disks draws much more power than one that computes. In the paper's numbers the machine draws 10 units when it does nothing, 10 more for computing, and 100 more for writing or reading. You can find out what this does with one line of Step 3. Forget everything that does not depend on T, take ω = 0, and suppose that the losses are small. Of each minute, the share C/T goes into saving, at the power 10 + 100. The share T/(2μ) goes into repeated work, at the power 10 + 10. The wasted energy is

$$110 \cdot \frac CT + 20 \cdot \frac{T}{2\mu}$$

and it is smallest at

$$T_{\text{energy}} = \sqrt{\frac{110}{20}} \cdot \sqrt{2C\mu}$$

The second root is the best period for time in the same rough model. So the two best periods differ by the factor $$\sqrt{5.5} = 2.35$$. The paper calls the fraction 110/20 a "key parameter" and names it ρ, but it does not say why this one number decides. Two parts that pull in opposite directions, each with its own price: that is why.

The rough model holds only for a machine that rarely fails. In the paper's full model with ω = 0 the factor is 1.80 when μ is 300 minutes, and 2.33 when μ is 300,000. The direction is right, and the size is a limit.

**What each choice costs.** Here is the full model for the paper's numbers, for one minute of work. Energy is in units of 10 for a minute, the power of the idle machine. The column for the time comes from the formula above. The column for the energy comes from a longer formula of the paper, which is not derived here. It counts three things: every minute at the power of the idle machine, on top of that the minutes of computing, repeated ones included, and on top of that the minutes at the disks.

| T | time | energy |
| --- | --- | --- |
| 53.3 | 1.286 | 4.96 |
| 60 | 1.288 | 4.72 |
| 100 | 1.350 | 4.12 |
| 128 | 1.419 | 4.05 |
| 200 | 1.672 | 4.34 |

{% include figure.html name="opt-checkpoint" caption="Above: one period, with the work, the checkpoint and a failure. Everything since the last checkpoint is done again. Below: the time and the energy for a minute of work against the period. The bottoms lie at 53 and at 128 minutes. Between them you pay for one with the other." %}

The bottoms are at 53 and 128 minutes. And both are wide. At 100 minutes the energy is within 2 per cent of its best, and the time is 5 per cent longer than the shortest. The paper compares only the two extremes. Somebody who has to run such a machine would look at the places between them.

**Two checks for a careful reader.** The first concerns a unit. The paper explains its power numbers like this:

> The power consumption of an Exascale machine is capped to 20 Mega-watts. With 10⁶ nodes, this represents a nominal power of 20 milli-watts per node.

Twenty million watts divided by a million nodes are 20 *watts* and not 20 milliwatts. Twenty milliwatts are about what the small light on a loudspeaker needs that tells you it is on. Does the slip do any harm? No. The powers enter the result only through their ratios, and a wrong unit that is wrong everywhere drops out. This is the good side of writing a result with pure numbers.

The second concerns a per cent. The conclusion says

> With current values, we can save more than 20% of energy with an MTBF of 300 min, at the price of an increase of 10% in the execution time.

(MTBF is μ, the mean time between failures.) The time is right: 1.419 ÷ 1.286 = 1.103. For the energy the figures of the paper show the ratio 4.96 ÷ 4.05 = 1.22. So the fast plan needs 22 per cent *more* than the frugal one. But somebody who changes from the fast plan to the frugal one saves 0.91 of 4.96, and that is 18 per cent. A ratio of 1.22 is not a saving of 22 per cent. The whole has changed, and that is the trap of lesson 1.1.

<details class="check" markdown="1">
<summary>Work it: how often should you save your own work?</summary>

Take the rough model with ω = 0 and forget D and R. (a) Your editor needs half a second to save, and during that time you cannot type. It crashes about once in ten hours of work. How often should it save? (b) How large is the loss then, as a share of your time? (c) You are not sure about the crashes. Perhaps it is once in forty hours. What does that change? (d) A colleague says: "I save when I have finished a chapter, once in three hours." What does that cost?

**Solution.** (a) C = 0.5 seconds and μ = 36,000 seconds: $$T = \sqrt{2 \cdot 0.5 \cdot 36{,}000} = 190$$ seconds, about every three minutes.

(b) The two parts are $$\tfrac{C}{T} = 0.0026$$ and $$\tfrac{T}{2\mu} = 0.0026$$. Together that is 0.5 per cent, some 19 seconds in an hour.

(c) Four times μ doubles T: every six minutes. If you go on saving every three minutes, k = ½ and you pay 1.25 times the least loss. It hardly matters.

(d) T = 10,800 seconds. The first part is tiny and the second is $$\tfrac{10{,}800}{72{,}000} = 0.15$$. Over the years this person loses 15 per cent of the working time, and always in large pieces.

</details>

**Four things for a reader.**

- When a paper builds a model from sentences, write each sentence as a term and check its unit. Most papers are easier to follow after this than after their formulas.
- "This equation is minimized for" hides a calculation. Turn the function over, or drop its constants, before you start on a quotient rule.
- When two best values differ, look for the pair of prices behind them. The factor between them is often a root of a ratio.
- A ratio such as 1.22 can be read as "22 per cent more" or as "18 per cent less". Say which of the two plans is the whole.

## In code

Optional. Nothing later depends on it.

A model is a story with much left out. A simulation tells the story with less left out, so it can check the model. The program plays the life of the machine with ω = 0: work, save, and now and then a failure at a random moment. It counts how long a million minutes of work take. Beside it stands the formula.

```python
from random import Random

C, R, D, MU = 10, 10, 1, 300  # minutes: save, restore, reboot, between failures


def formula(period):
    """Time for a minute of work, by the paper's model with omega = 0."""
    b = 1 - (D + R) / MU
    return period / ((period - C) * (b - period / (2 * MU)))


def simulate(period, work=1_000_000, seed=1):
    """Run the machine minute by minute of its story, with random failures."""
    rng = Random(seed)
    clock = done = 0.0
    failure = rng.expovariate(1 / MU)
    while done < work:
        if clock + period <= failure:      # a whole period without a failure
            clock += period
            done += period - C
        else:                              # all since the last save is lost
            clock = failure + D + R
            failure = clock + rng.expovariate(1 / MU)
    return clock / work


if __name__ == "__main__":
    print("period   formula   simulated")
    for period in (20, 40, 60, 76, 100, 150, 250):
        print(f"{period:6} {formula(period):9.3f} {simulate(period):11.3f}")
```

```text
period   formula   simulated
    20     2.151       2.143
    40     1.487       1.476
    60     1.390       1.378
    76     1.376       1.356
   100     1.395       1.364
   150     1.502       1.437
   250     1.905       1.673
```

The model is good where it matters. For periods up to 76 minutes the two columns differ by less than 2 per cent, and both have a wide bottom near 80. For long periods the formula is too gloomy. It says that a failure costs half a period on average. But the *first* failure in a long period comes, on average, before its middle, so less is lost. A formula that is good near the best place need not be good far away from it. For choosing T that does no harm.

**Your turn.** Let the simulation count the energy as well. The machine draws 20 units while it computes, 110 while it writes or reads a checkpoint, and 10 while it is down. Which period needs least energy, and how far is it from the best period for time?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
WORK, DISK, IDLE = 20, 110, 10  # power while computing, on the disks, down


def energy(period, work=1_000_000, seed=1):
    """Energy for a minute of work, from the same story as simulate()."""
    rng = Random(seed)
    clock = done = used = 0.0
    failure = rng.expovariate(1 / MU)
    while done < work:
        if clock + period <= failure:
            clock += period
            done += period - C
            used += WORK * (period - C) + DISK * C
        else:
            t = failure - clock            # minutes since the last save
            busy = min(t, period - C)
            used += WORK * busy + DISK * (t - busy) + IDLE * D + DISK * R
            clock = failure + D + R
            failure = clock + rng.expovariate(1 / MU)
    return used / work


print("period   time    energy")
for period in (50, 76, 100, 137, 180, 250):
    print(f"{period:6} {simulate(period):6.3f} {energy(period):8.1f}")
```

```text
period   time    energy
    50  1.408     55.0
    76  1.356     44.8
   100  1.364     41.3
   137  1.411     39.4
   180  1.501     39.7
   250  1.673     42.0
```

The time is best near 80 minutes and the energy near 150. The full model of the paper says 76 and 137, so the simulation agrees with it: the frugal plan saves about half as often. Both bottoms are wide. At 137 and at 180 minutes the energy is the same within 1 per cent, while the time grows from 1.41 to 1.50. So of these two, 137 is clearly the better choice, and a person who looks at one objective only would never have seen it.

</details>
