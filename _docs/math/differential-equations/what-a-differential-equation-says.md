---
title: "What a Differential Equation Says"
description: "A boat has come loose in a bay with strong tides. Nobody saw where it went, but it is known how fast the water flows, at every place and at every hour. That is a differential equation, and it is enough to find the boat. You learn to read such equations before you solve them: what the unknown is, how many starting values it needs, how to check a proposed answer in a minute, why two paths can never cross, and when a small error at the start dies out or takes over. In the paper, the rule that paths never cross turns noise into pictures."
level: Advanced
time: 5 h
math: true
prereqs:
  - /math/integral-calculus/first-differential-equations/
  - /math/multivariable-calculus/partial-derivatives/
  - /math/series-and-approximation/the-series-everyone-uses/
next:
  - /math/differential-equations/first-order-linear-equations/
---

## The problem

A bay is 12 kilometres long. At its upper end it is closed, and at the other end it is open to the sea. At noon, at high water, a small boat comes loose 6 kilometres from the closed end. Nobody notices. At six in the evening, at low water, somebody asks where it is.

No one has seen it go. But the harbour office has a table of the currents. When the tide goes out, the water flows towards the sea, and the farther out one is, the faster it flows. So the table gives the speed as a share of the distance: at 14:00 the water moves, in one hour, by 10.1 per cent of its distance from the closed end.

| hour | speed per hour |
| --- | --- |
| 12:00 | 0 |
| 13:00 | 5.4 % |
| 14:00 | 10.1 % |
| 15:00 | 13.1 % |
| 16:00 | 13.0 % |
| 17:00 | 8.4 % |
| 18:00 | 0 |

So 6 kilometres out, the water makes 0.6 kilometres an hour at 14:00. At 10 kilometres it makes 1.0.

**Where is the boat at 18:00?** You cannot look it up. To know how fast the boat drifts you must know where it is, and to know where it is you must know how fast it has drifted. And yet the table fixes the answer completely. There is exactly one place to look.

Lesson 10.15 has shown you how to solve some equations of this kind. Most of the ones that you will meet in papers cannot be solved by any formula. But all of them can be *read*. This lesson is about reading. What does the equation claim? What does it need from you? Is this proposed answer right? What happens in the long run? How much does it matter if the start is not quite right? You can answer all this without a solution, and often you will not want one any more.

## Building the idea

### Step 1: A map full of arrows

Go hour by hour. At noon the water stands still, so at 13:00 the boat is still at 6 kilometres. Now the water moves by 5.4 per cent of the distance in an hour. That is 0.324 kilometres, so at 14:00 the boat is at 6.324. There the table says 10.1 per cent, and the next hour brings 0.639. And so on:

| hour | place, km | way in the next hour |
| --- | --- | --- |
| 12:00 | 6.000 | 0 |
| 13:00 | 6.000 | 0.324 |
| 14:00 | 6.324 | 0.639 |
| 15:00 | 6.963 | 0.912 |
| 16:00 | 7.875 | 1.024 |
| 17:00 | 8.899 | 0.748 |
| 18:00 | 9.647 | |

The boat is about 9.6 kilometres from the closed end. It is only "about", because the current was held fast for a whole hour each time, although it changed. With half hours the same work gives 9.84, and with ever shorter steps the result settles at 10.0.

Look at what you have used. Not a formula for the path. Only a rule: *tell me where you are and what time it is, and I tell you how fast you move.* You can draw this rule once and for all. Take a map with the time to the right and the place upwards, and draw at each point a short line with the slope that the rule names there. That is the **slope field** of lesson 10.15, now for a rule that also looks at the clock.

{% include figure.html name="de-tide" caption="The rule as a map, and three boats that follow it. All of them turn back at 18:00. The boat that started 9 km from the closed end has left the bay before that." %}

A differential equation is this map. It is not a curve. A solution is a curve that goes along with the short lines at every one of its points.

### Step 2: The law and the story

Where does the table come from? From one sentence: *water does not vanish.* The bay has a flat bottom, and the depth is the same everywhere in it. Call it H. It is 10 metres at high water and 6 at low water, so with t hours after noon

$$H(t) = 8 + 2\cos\frac{\pi t}{6}$$

(A real tide takes about 12 hours and 25 minutes from one high water to the next. Here it takes 12.) Take the water between the closed end and a place x. If the depth falls, this water must get out, and the only way out leads past x. In a short time dt the surface falls by −dH, so the amount x · (−dH) must pass at x. There it goes through a gate of the height H. So it moves by dx with H · dx = −x · dH, and the speed is

$$\frac{dx}{dt} = -\frac{H'(t)}{H(t)}\;x$$

This is the **law**. It holds for every boat, at every hour, and it says nothing about our boat. The curve x(t) of one certain boat is a **story**. To get from the law to a story you need one more thing: where it began.

A law is short and a story is long. That is why papers write down the law. And it is why one should read it as a sentence and not as a riddle. Here are the words that one needs for it.

- The **unknown** is a function, here x. The letter below the line, here t, is what it depends on. If the unknown depends on several things and is differentiated by several of them, the equation is *partial*, otherwise *ordinary*.
- The **order of a differential equation** is the highest derivative that occurs in it. Ours has the order 1.
- **Parameters** are letters that stay fixed during one story: the depth of the bay, a spring, a birth rate.
- It is a **linear differential equation** if the unknown and its derivatives occur only by themselves, each multiplied at most by something that depends on t alone. No x², no x · x′, no sin x. The factors of t may be as wild as they like. Ours is linear.
- If the clock does not occur on the right, as in y′ = 3y − y², the equation is **autonomous**. Then only the state counts, and it does not matter when one begins.

### Step 3: You can check an answer without knowing where it comes from

Somebody says: the boat follows

$$x(t) = \frac{60}{8 + 2\cos\frac{\pi t}{6}} = \frac{60}{H(t)}$$

Is that true? You need no method to find out. *Put it into the equation.* On the left, the derivative of 60/H is −60 H′/H². On the right stands −(H′/H) · x = −(H′/H) · 60/H. Both are the same, **at every t**. And at noon x = 60/10 = 6. So it is the story of our boat, and at 18:00 it is at 60/6 = 10 kilometres.

Now somebody else says: x(t) = 6 + ⅔t. That also gives 6 at noon and 10 at 18:00. But its speed is always 0.67, and at noon the water stands still. The equation is broken at the very start. So matching the start is not enough, and matching a few points is not enough. *A solution makes the equation true at every moment.*

Try a third one: 60/H + 1. It has the same derivative as 60/H. But the right side of the equation has grown by −H′/H, and the left side has not. So it is not a solution. This surprises many people, because after an integral one always adds a constant at the end. Here the constant sits somewhere else:

$$x(t) = \frac{C}{H(t)}$$

fits for every C. That is the **general solution**, the family of all boats. *Where the constant sits is decided by the equation and not by habit.* The starting value picks one member: C = 6 · 10 = 60.

By the way, x · H = C is again the sentence from the beginning. The water between the closed end and the boat stays the same.

### Step 4: How much must you know about now?

A ball flies past a window at a height of 4 metres. Where will it be in half a second? You cannot say, for you do not know whether it is rising or falling. For a boat that drifts with the water the place is enough. For a ball it is not. One needs the place *and* the speed.

You can read this off the equation. The law of the ball is y″ = −9.81. It has the order 2, and it says nothing about the speed. It only says how the speed changes. Integrate twice, and each time a number is left open:

$$y = y_0 + v_0\,t - 4.905\,t^2$$

*The order tells you how many numbers you must bring along.* For the order 1 it is the value at the start. For the order 2 it is the value and the slope. For the order 4 it is four numbers. (This holds if the equation can be solved for its highest derivative.)

All that one must know about now, so that the past no longer matters, is called the **state**. A trick turns every equation into one of the order 1. Give the speed a name of its own, v = y′. Then the law of the ball becomes two rules of the simplest kind:

$$y' = v \qquad\qquad v' = -9.81$$

Now it is again a map full of arrows, but with one more direction. The state is the pair (y, v), and each point of this map knows where it is going. That is how computers solve such equations, and it is how one thinks about them. Sentence for sentence, it says the same as before.

The numbers need not all belong to the start. For a rope between two posts one knows the height at the left end and at the right end. Such conditions at two places are called **boundary conditions**. Be careful with them. At one starting point the count is right for every rule that is as tame as Step 5 will ask for. At two places it can happen that no story fits, or infinitely many. Example 3 shows it.

### Step 5: Paths never cross

Look at the map of the bay again. Could the path of one boat cross the path of another?

At the crossing both boats would be at the same place at the same time. There the rule names *one* speed. So both would go on in the same way, and from then on they would be one boat. The same is true backwards. So two different paths never meet, neither before nor after.

This needs a rule that does not react infinitely strongly to the place. The proof below says exactly what that means. Nearly every equation in practice obeys it, and problem 13 shows one that does not.

This little fact is worth a lot, because it lets you know things about paths that you have never calculated.

- *Order is kept.* A boat that is ahead of another at noon is ahead of it all day.
- *Every known path is a fence.* At x = 0 the speed is 0, so "always at the closed end" is a path. Therefore no boat ever gets there, however long it drifts.
- *One number alone cannot swing.* Take an autonomous equation y′ = f(y). Where a path has once climbed, the rule says "climb". It can never come down through the same height again. So it only rises, or only falls, or stands still. Turn that round, and you have a test for laws. If the number of hares goes up and down, then no equation y′ = f(y) can be its law. Something is missing from the state: the foxes, the season, or the age of the hares. (This is so because time flows here and the path cannot jump over a height. A rule that jumps from summer to summer can swing with one number alone, like the midges on the lower lake in lesson 8.5.)

**A warning.** The rule is about paths of *states*. Two balls can very well be at the same height at the same moment, one rising and one falling, and the curves of their heights cross. In the full map they are at different points, because their speeds differ. So before you say "they cannot cross", ask whether the picture shows the whole state.

### Step 6: What becomes of a small error?

The boat was not exactly at 6 kilometres. Somebody has only said so. It may have been anywhere between 5.5 and 6.5. How well do you know where it is at 18:00?

Follow two neighbours, y₁ and y₂, and watch the gap d between them. It changes with the difference of the two speeds. If the gap is small, this difference is the slope of the rule in the direction of y, times the gap:

$$d' = f(t, y_1) - f(t, y_2) \approx \frac{\partial f}{\partial y}\cdot d$$

So the gap has a differential equation of its own, and a simple one. If ∂f/∂y is positive, neighbours part. If it is negative, they come together.

In the bay ∂f/∂y is the share from the table. It is positive until 18:00. The gap grows from 1 kilometre to 1.67, and one has to search between 9.2 and 10.8. Then the tide turns, the share becomes negative, and at midnight the gap is 1 kilometre again. The bay gives everything back.

Two other rules do not. They look almost the same:

{% include figure.html name="de-neighbours" caption="Two rules that differ only in a sign. On the left, all paths run into the straight one. On the right, they flee from it, and a start that is off by a twentieth is enough." %}

On the left, y′ = t − y, the slope in y is −1, and the gap shrinks like $$e^{-t}$$. After 5 units it is less than one per cent. *The start is forgotten.* On the right, y′ = y − t, the slope is +1, and the gap grows like $$e^{t}$$. An error of a thousandth has become 1.1 after 7 units. *The start decides everything.*

{% include viz.html type="function-plot" family="neighbours" caption="Two paths of the same rule that start a little apart. The last field moves the clock." %}

*Try it:* choose the boat in the bay, a start at 50 per cent and a gap of 1. Then move the time from 0 to 50 and on to 100 per cent. The gap goes from 1 to 1.67 and back to 1. Then choose y′ = y (3 − y), a start at 1 per cent and a gap of 0.1. At first the neighbours part, by the factor 8 in the first quarter of the time. In the end they are together again. So one rule can do both, depending on where one is.

Both kinds are everywhere. A house forgets how warm it was last week, and so its temperature today can be calculated even if one knows little about the past. The weather does not forget, and so the tenth day of a forecast is worth hardly anything.

And now run the film backwards. What came together now parts, and what parted now comes together. *A thing that forgets its start cannot tell you about it.* That is why it is easy to say how warm the tea will be in an hour, and why it is hopeless to find out from the cold tea how hot it once was.

### Step 7: Three questions before you solve

Take y′ = t − y with y(0) = 1. Lesson 10.15 went along it in small steps, and it got the true value with a lucky change of the unknown. Here no luck is needed. Ask three questions.

*Where is the slope 0?* Where y = t. Below this line y is smaller than t, so the path climbs. Above it, it falls. Ours starts at 1, above the line. So it falls, until it meets the line, and there it runs flat. Then it is below the line and climbs. So it has one lowest point, and that lies on the line y = t.

*Is there a simple path?* Try a straight one, y = t + c. Its slope is 1, and the rule says t − (t + c) = −c. So c = −1, and y = t − 1 is a path. This one you got for nothing.

*What do the others do, compared with it?* Call the difference u = y − (t − 1). Then u′ = y′ − 1 = t − y − 1 = −u. That is the best-known equation of all, and so u = $$Ce^{-t}$$. Put together:

$$y = t - 1 + C e^{-t}$$

With y(0) = 1 it is C = 2. At t = 1 that gives 2/e = 0.7358, the number that lesson 10.15 used to judge its small steps. *This time it came without luck.*

Read the result once more. After a while only t − 1 is left. The quantity y runs after t, and it is always one unit of time late. No start changes that. The next lesson begins with an old church that does the same with the weather.

You can also see how a path bends without solving anything. Differentiate the equation itself: y″ = 1 − y′. As long as the slope is below 1, the path bends upwards. This works for every rule, because on the right you may always replace y′ by what the equation says.

### Step 8: Reading an equation at sight

Before you do anything with an equation in a paper, go through five questions. What is the unknown, and what does it depend on? Which order? Is it linear? Which letters are parameters, and in which units? What happens if nothing changes, so where does it rest?

| equation | order | linear | about |
| --- | --- | --- | --- |
| $$T' = -k(T - T_0)$$ | 1 | yes | tea |
| $$P' = rP(1 - \tfrac{P}{K})$$ | 1 | no | a herd |
| $$mx'' + bx' + kx = 0$$ | 2 | yes | a spring |
| $$\theta'' = -\tfrac{g}{L}\sin\theta$$ | 2 | no | a swing |
| $$EI\,y'''' = q$$ | 4 | yes | a board |
| $$u_t = D\,u_{xx}$$ | 1 in t | yes | heat |

The third and the fourth describe nearly the same thing, and yet they are worlds apart. A *linear* equation lets you add solutions, as long as every term in it contains the unknown. If one swing solves it and another one too, so does their sum. (In the rows with the tea and the board one term has no unknown in it, the one with T₀ or q. There two solutions must not be added. But their *difference* solves the equation without that term. You have just used this in Step 7.) This is why there are complete methods for linear equations, and the next five lessons are about them. For the swing with its sin θ there is no such rule. One either stays near the bottom, where sin θ ≈ θ, or one reads and draws, as in lessons 15.7 and 15.8.

The units give you a free test. In P′ = rP(1 − P/K) the bracket has no unit, so r must be "per year". A table that gives r in per cent per day and a time axis in weeks have to be brought together first. And if two sides of an equation have different units, it is wrong, whoever has printed it. There is one exception. Many papers set a constant to 1 and leave it out. Then the letters are bare numbers, as in y′ = t − y in Step 7, and the test must wait until you have put the constant back.

## Where the formula comes from

There is no formula here, but a claim: *a rule and one starting value fix exactly one path.* Why should that be so? The proof is worth your while, because it also is a method.

**First, write the equation without a derivative.** If y′ = f(t, y) and y(0) = y₀, then y is its start plus everything that has been added since:

$$y(t) = y_0 + \int_0^t f\bigl(s, y(s)\bigr)\,ds$$

By the fundamental theorem of calculus both lines say the same. But the second one looks like a machine. Put any curve into the right side, and a new curve comes out. *A solution is a curve that the machine gives back unchanged.*

**Second, let the machine run.** Take y′ = y with y(0) = 1, and begin with the stupidest guess, the constant 1. The machine gives

$$\begin{aligned} &1 + \int_0^t 1\,ds = 1 + t \\[4pt] &1 + \int_0^t (1 + s)\,ds = 1 + t + \tfrac{t^2}{2} \\[4pt] &1 + \int_0^t \bigl(1 + s + \tfrac{s^2}{2}\bigr)\,ds = 1 + t + \tfrac{t^2}{2} + \tfrac{t^3}{6} \end{aligned}$$

You know where this leads. The machine builds the series of $$e^t$$, one term in each round. Nobody has told it.

**Third, show that it always settles.** Suppose that the rule does not react too strongly to y: there is a number L with

$$\bigl\lvert f(t, u) - f(t, v) \bigr\rvert \le L\,\lvert u - v \rvert$$

for all u and v that can occur. This is the condition that Step 5 left open. (It is named after Rudolf Lipschitz.) Put two different curves into the machine, and let M be the largest gap between them. After one round the gap at the time t is at most

$$\int_0^t L\,M\,ds = M\,L\,t$$

After the second round it is at most the integral of L · MLs, which is M(Lt)²/2. After n rounds it is at most

$$M\,\frac{(Lt)^n}{n!}$$

and the factorial beats every power (lesson 8.6). So the gap goes to 0: after many rounds the first guess no longer matters. Do the rounds also come to rest? Take as the two curves a guess and what the machine makes of it in one round. Then the gap after n rounds is the step from round n to round n + 1. Small steps alone would not be enough, as the harmonic series shows. But all these steps together are at most the sum of all $$M(Lt)^n/n!$$, and that is $$Me^{Lt}$$, a finite number. So the rounds come to rest, and what they come to is given back unchanged. It is a solution. And there cannot be a second one. Two solutions are both given back unchanged. So their gap stays as it is, and yet it must be smaller than all these numbers. Only 0 is.

**Fourth, what if the starts differ a little?** With the gap d₀ at the start, the same rounds give d₀(1 + Lt + (Lt)²/2 + …), so

$$\lvert d(t) \rvert \le d_0\,e^{Lt}$$

This is a guarantee. Neighbours can part, but not faster than this. With L = 1 a millionth may become a thousandth after 7 units of time, and it may become 1 after 14, but no sooner. Whether they really part is another matter. On the left of the figure above L is 1 too, and the neighbours came together.

One thing this proof does not promise is that the path goes on for ever. The number L is needed for all values that occur. For y′ = y² it grows with y, and lesson 10.15 has shown a path that runs to infinity at a certain moment. *Exactly one path, as long as it lasts.*

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Think of a leaf on a river. At each point the water has one speed, so from each point there is one way on. If you want more, write the equation as "start plus everything added since", and feed it with a guess.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The chairlift stops

**Asked.** A chairlift runs at 2.5 metres a second. Somebody falls at the top, and the attendant pulls the brake. We take the worst case: the rope stops at once. The chairs do not. A loaded chair hangs 3.0 metres below the rope. How far does it swing out, and how long does it take until it hangs straight again? And is there a way to stop the lift so that nothing swings?

**Plan.** The law comes first. If the chair is a distance x away from its place below the rope, its weight pulls it back. For small swings this pull is a share x/L of the weight, so

$$x'' = -\frac{g}{L}\,x = -\frac{9.81}{3.0}\,x = -3.27\,x$$

The order is 2, so two numbers fix the story: where the chair is, and how fast it moves. At the moment of the stop it is in its place, x = 0, and it has the speed of the lift, x′ = 2.5. Now guess a family with two constants, check it, and fit the constants.

**Work.** *The guess.* Which function is, after two derivatives, a negative multiple of itself? Sine and cosine. So take

$$x = A\cos\omega t + B\sin\omega t$$

*The check.* Each derivative brings a factor ω, and after two of them both parts have come back with a minus sign: x″ = −ω² x. This holds at every t if ω² = 3.27, so ω = 1.808 radians a second.

*The start.* At t = 0 the cosine part gives A, so A = 0. The speed there is ωB, so B = 2.5/1.808 = 1.38. The story of the chair is

$$x = 1.38\,\sin(1.808\,t)$$

It swings out by **1.38 metres**. (For such a large swing the straight-line law is a little off. The energy gives 1.35.) It is back in its place when the angle has reached π, after π/1.808 = 1.74 seconds. Then it goes the other way.

*Stopping without a swing.* Pull the brake twice. First slow the rope from 2.5 to 1.25. Seen from the rope, the chair now moves forward with 1.25, so it swings, but only half as far: x = 0.69 sin(1.808 t). After 1.74 seconds it is back in its place. And its speed, seen from the rope, is now −1.25. The rope makes +1.25. *So for a person on the ground the chair stands still.* In exactly this moment, stop the rope altogether.

What happens next? The chair is in its place and has no speed. Its state is (0, 0). From this state the story "it hangs still for ever" starts, and it obeys the law. By Step 5 there is no other story from there. So it hangs still.

{% include figure.html name="de-lift" caption="The same lift, stopped in two ways. In both cases all motion of the rope is over after 1.74 seconds at the latest." %}

**Close.** Is it a problem that the chairs are not all alike? A chair with a light child in it may hang like one of 2.6 metres. It is not quite back when the second half comes. The same calculation gives a swing of 0.15 metres that is left over. After a hard stop it would be 1.29. So a rough timing is enough. The drivers of cranes do this by feel: they stop, let the load come forward, and follow it. For cranes and robot arms a program does it, and the method is called input shaping. *It needs no better brake. It needs somebody who has read the equation.*

### Example 2: Your move. Learning words and forgetting them

Robin learns a language and gets better at it. In week t Robin learns 10 + 2t new words a week. But of all the words that Robin knows, a tenth is lost per week. Call the number of known words N(t).

- (a) Write the law. Give its order, and say whether it is linear and whether it is autonomous.
- (b) Find a straight path N = a + bt.
- (c) Show that $$N = 20t - 100 + Ce^{-t/10}$$ is a path for every C. Robin starts with nothing. How many words does Robin know after 10 weeks and after half a year (26 weeks)? How many were learned by then?
- (d) Kim follows the same plan, but starts with 500 words from school. When is Kim at the lowest point, and how many words are left there?
- (e) How far are Kim and Robin apart after half a year? What does that say about old knowledge?

<details class="check" markdown="1">
<summary>Part (a): the law</summary>

$$N' = 10 + 2t - \tfrac{1}{10}N$$

Its order is 1. It is linear, for N occurs only by itself. It is not autonomous, because the clock is on the right. The number 1/10 has the unit "per week", and then every term has the unit "words per week".

</details>

<details class="check" markdown="1">
<summary>Part (b): the straight path</summary>

Put N = a + bt into the law. On the left stands b. On the right stands

$$10 + 2t - \tfrac{a}{10} - \tfrac{b}{10}t$$

This must hold for every t. So the terms with t must cancel: 2 = b/10, and b = 20. What is left is 20 = 10 − a/10, so a = −100.

The path N = 20t − 100 begins with a negative number of words. So it is not the story of any person. As a path of the rule it is perfectly good, and it is useful.

</details>

<details class="check" markdown="1">
<summary>Part (c): the others</summary>

Put it in. On the left: 20 − (C/10)$$e^{-t/10}$$. On the right: 10 + 2t − (2t − 10) − (C/10)$$e^{-t/10}$$ = 20 − (C/10)$$e^{-t/10}$$. Equal at every t, for every C.

Robin starts with 0, so C = 100. After 10 weeks N = 100 + 100 · 0.368 = 137. After 26 weeks N = 420 + 100 · 0.0743 = **427**.

Learned were 10 · 26 + 26² = 936 words. More than half of them are gone.

</details>

<details class="check" markdown="1">
<summary>Part (d): the lowest point</summary>

Kim has C = 600. At the start the law gives 10 − 50 = −40 words a week, so it goes down. The slope is 0 when

$$20 = 60\,e^{-t/10}, \quad\text{so}\quad t = 10\ln 3 = 11.0$$

There $$e^{-t/10}$$ is one third, and N = 219.7 − 100 + 200 = **320** words.

A second way gives a check. The slope is 0 where N/10 = 10 + 2t, so where N = 100 + 20t. At t = 10.99 that is 319.7. It fits.

{% include figure.html name="de-words" caption="Two starts, one law. The dashed line is the straight path from part (b)." %}

</details>

<details class="check" markdown="1">
<summary>Part (e): the gap</summary>

The straight part is the same for both, so it drops out: 500 $$e^{-2.6}$$ = **37 words**. After a year it would be 3.

So the head start of 500 words is worth almost nothing after half a year. This is not a matter of talent. It is the minus sign in front of N: this rule forgets its start. If you want to keep the old words, you must change the *law*, for example by going over them again, so that less than a tenth is lost.

</details>

### Example 3: Off the usual path. Two pictures of a swinging sign

**Asked.** Above a shop door a heavy sign hangs on chains that are 4.0 metres long. A gust has made it swing. Someone walking by says that it nearly hit them, 1.5 metres to the side. A camera takes a picture every 2 seconds. In picture 1 the sign is 0.8 metres to the right of its place, in picture 2 it is 0.7 metres to the left. The pictures can be read to about 5 centimetres. How far did it swing?

**The wrong turn.** The law is that of the chairlift, with ω² = 9.81/4.0, so ω = 1.566. The family has two constants, there are two pictures, and so everything is known. Picture 1 gives A = 0.8. Picture 2 gives

$$\begin{aligned} -0.7 &= 0.8\cos(2\omega) + B\sin(2\omega) \\[4pt] &= -0.79996 + 0.0095\,B \end{aligned}$$

and B = 0.09996/0.0095 = 10.5. So the sign swung out by more than 10 metres.

On chains of 4 metres.

**What went wrong.** The arithmetic is right. The count "two unknowns, two conditions" is right too. But the period of this sign is 2π/1.566 = 4.01 seconds, and the camera waits for almost exactly half of it. After half a period every swing is at minus its first place, **whatever its B is**. So picture 2 had to show −0.8, and it says nothing about B. The 10 centimetres that are missing are a mistake in reading. Divided by 0.0095, they become 10 metres.

{% include figure.html name="de-photos" caption="If a period is exactly twice the time between two pictures, all these swings pass through the same points. The pictures cannot tell them apart." %}

**How to notice.** Before you calculate a constant, look at the number that you will divide by. Here it is sin(2ω) = 0.0095. One centimetre more or less in the picture moves the answer by more than a metre. In general: *change an input by as much as it may be wrong, and see what the answer does.* Do this whenever the conditions do not all belong to one moment. For a start at one moment the question does not arise, because place and speed there are independent of each other.

**The right way.** More pictures of this camera do not help. They all come after 2, 4, 6 seconds, and it is blind for this swing. One needs a moment in between. By luck there is a second camera, at the bus stop across the street. It took a picture 1 second after picture 1. There the sign was 1.1 metres to the left. Now

$$\begin{aligned} -1.1 &= 0.8\cos(1.566) + B\sin(1.566) \\[4pt] &= 0.004 + 1.000\,B \end{aligned}$$

and B = −1.10. The divisor is 1, the best that it can be. The swing is √(0.8² + 1.10²) = **1.36 metres**. If each picture is wrong by 5 centimetres in the worst direction, it is 1.43.

**Close.** So the sign stayed just short of the 1.5 metres. It was close enough for a fright. Such pairs of conditions occur wherever something is known at two places or at two times: a beam at both of its ends, a planet in two nights, a patient at two visits. The equation of the order 2 wants two numbers. *It wants two numbers that say different things.*

## What people get wrong

- **"It fits at the start and at the end, so it is the solution."** Infinitely many curves do that. The equation must hold at every moment. *How to notice:* differentiate your proposal and put it in, with the letter t left standing. If you have only put in numbers, you have not checked it.
- **The + C at the end.** You solve y′ = −0.2y, get $$e^{-0.2t}$$ and add a constant. Now the equation is false, for the constant changes the right side and not the left. *How to notice:* set C to 5 and check again. Where the constant belongs, any value passes.
- **"The rate is 0, so the quantity is 0."** At high water the current is 0, and the boat is 6 kilometres out. The equation speaks about the slope and about the height, and these are two things. *How to notice:* say the unit of every number that you write down. Kilometres are not kilometres per hour.
- **One starting value for an equation of the second order.** With the place alone, the chairlift can do anything. *How to notice:* count the constants in your family, and count what you know. For computer programs: how long is the list that you pass as the starting state?
- **"These two curves cross, so something is wrong."** Only paths of complete states cannot cross. Curves of one part of the state may do so as often as they like. *How to notice:* look at the axes. If the order is 2 and only the place is drawn, the picture is a shadow.
- **"It is not linear, because there is a t² in it."** y′ = t²y is linear. y′ = y² is not. Only the unknown counts. *How to notice:* put 2y in the place of y. In the terms with y everything must double. If one of them does not, the equation is not linear.
- **Trusting the path longer than the law.** The formula puts the third boat of the figure at 15 kilometres at 18:00. But the bay ends at 12, and outside there are other currents. *How to notice:* ask of every law where it was measured, and stop there.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Give for each equation the order, say whether it is linear, and say which numbers you need at t = 0 to fix one path.

- (a) y′ = t²y
- (b) y′ = y² + t
- (c) y″ + 3y′ + 2y = sin t
- (d) y‴ = y · y′
- (e) (y′)² + y² = 1

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Order 1. Linear, for the unknown y occurs only by itself, and its factor t² depends on t alone. One number, y(0).

(b) Order 1. Not linear because of y². One number, y(0).

(c) Order 2. Linear: sin t does not contain the unknown. Two numbers, y(0) and y′(0).

(d) Order 3. Not linear, for y and y′ are multiplied with each other. Three numbers, y(0), y′(0) and y″(0).

(e) Order 1. Not linear. And here the count fails. Solved for the slope, it says y′ = ±√(1 − y²), so at every height between −1 and 1 *two* slopes are allowed. With y(0) = 0 alone, both sin t and −sin t are solutions near the start. One must also say which sign is meant.

**Check.** The rule "order = how many numbers" holds only if the equation can be solved for its highest derivative in one way. In (a) to (d) it can.

**Answer:** (a) 1, linear, one. (b) 1, not linear, one. (c) 2, linear, two. (d) 3, not linear, three. (e) 1, not linear, one number and a sign.

</details>

**2.** Is this a solution? For all t, for some, or for none?

- (a) y = 5$$e^{-t}$$ + 3 for y′ = −y + 2
- (b) y = t² for y′ = 2√y
- (c) y = sin 3t + cos 3t for y″ = −9y
- (d) y = 1/(4 − t) for y′ = y²
- (e) y = t$$e^{-t}$$ for y′ = −y + $$e^{-t}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Left: −5$$e^{-t}$$. Right: −5$$e^{-t}$$ − 3 + 2. There is a −1 too many. For no t. (With + 2 in the place of + 3 it would fit.)

(b) Left: 2t. Right: 2√(t²) = 2$$\lvert t\rvert$$. This is equal only for t ≥ 0. To the left of 0 the curve falls, while the rule never allows a negative slope.

(c) The second derivative of sin 3t is −9 sin 3t, and the same holds for the cosine. For all t.

(d) y′ = 1/(4 − t)², and this is y². It fits as long as y exists. A story that begins at t = 0 ends at t = 4.

(e) Left, with the product rule: $$e^{-t}$$ − t$$e^{-t}$$. Right: −t$$e^{-t}$$ + $$e^{-t}$$. For all t.

**Check.** One number is enough to refute, never to prove. In (b), t = −1 gives −2 on the left and +2 on the right.

**Answer:** (a) none, (b) t ≥ 0, (c) all, (d) all t below 4 for a story that starts at 0, (e) all.

</details>

**3.** For y″ = y′ + 2y, the curves y = $$Ae^{2t} + Be^{-t}$$ are solutions for all A and B.

- (a) Check this.
- (b) Which one has y(0) = 3 and y′(0) = 0?
- (c) With y(0) = 3, which slope must you choose so that y dies out?
- (d) You choose this slope, but it is wrong by a millionth. After what time has the part with $$e^{2t}$$ grown to 1?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) For $$e^{2t}$$ the left side is 4$$e^{2t}$$, and the right side is (2 + 2)$$e^{2t}$$. For $$e^{-t}$$ the left side is $$e^{-t}$$, and the right side is (−1 + 2)$$e^{-t}$$. Both fit, and since the equation is linear and each of its terms contains y, sums and multiples fit too.

(b) A + B = 3 and 2A − B = 0. Adding them gives 3A = 3, so A = 1 and B = 2.

(c) The part with $$e^{2t}$$ must be missing, so A = 0 and B = 3. The slope is −3.

(d) With the slope s one has 3A = 3 + s. If s is off by $$10^{-6}$$, then A = $$\tfrac13\cdot10^{-6}$$. It grows to 1 when $$e^{2t}$$ = 3 · 10⁶, so 2t = ln(3 · 10⁶) = 14.9 and t = 7.5.

**Check.** In (b): y = $$e^{2t} + 2e^{-t}$$ gives 3 at t = 0, and the slope is 2 − 2 = 0.

**Answer:** (b) A = 1, B = 2. (c) −3. (d) about 7.5. A story that is balanced so finely exists on paper, and no computer can follow it for long.

</details>

**4.** Take y′ = y(3 − y)(y + 1).

- (a) Where does it rest?
- (b) Where do the paths go that start at 1, at 4, at −0.5 and at −2?
- (c) Can a path that starts at 1 be at 3.5 at some later time?
- (d) Somebody measures 1.0, then 2.5, then 2.0. Can this quantity obey the equation, if the measurements are right?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Where one of the factors is 0: at y = 0, 3 and −1.

(b) Only the signs count. At 1: (+)(+)(+), it climbs, and its fence is 3. At 4: (+)(−)(+), it falls towards 3. At −0.5: (−)(+)(+), it falls towards −1. At −2: (−)(+)(−), it climbs towards −1.

(c) No. "Always 3" is a path too, and paths do not cross.

(d) No. The equation is autonomous and of the order 1. So a path that has climbed from 1 to 2.5 can only climb on.

**Check.** Between two neighbouring resting heights the sign cannot change, so one test value in each piece is enough: −2, −0.5, 1 and 4 cover all four pieces.

**Answer:** (a) −1, 0, 3. (b) To 3, to 3, to −1, to −1. (c) No. (d) No.

</details>

**5.** Write y″ = −4y + t as two equations of the order 1. Then go two steps of h = 0.5 by hand from y(0) = 1, y′(0) = 0. (The true value at t = 1 is −0.28.)

<details class="check" markdown="1">
<summary>Solution</summary>

With v = y′:

$$y' = v \qquad\qquad v' = t - 4y$$

At t = 0 the state is (1, 0). The rates are 0 and −4. After half a unit of time: y = 1 + 0.5 · 0 = 1 and v = 0 + 0.5 · (−4) = −2.

At t = 0.5 the state is (1, −2). The rates are −2 and 0.5 − 4 = −3.5. After the second step: y = 1 − 1 = 0 and v = −2 − 1.75 = −3.75.

The value for y(1) is 0, and the truth is −0.28. The steps are far too large, for in half a unit of time the speed changes a lot. With h = 0.001 one gets −0.28.

**Check.** Both rates of a step must be taken from the *old* state. If you use the new v for the step of y, you do something different. (That is a method too. Lesson 15.9 comes back to it.)

**Answer:** y′ = v, v′ = t − 4y; after two steps y = 0, v = −3.75.

</details>

### In the wild

**6.** The bay from the beginning, one day later, with the same tide: high water at noon, H = 8 + 2 cos(πt/6). All afternoon a wind drives a loose boat towards the closed end, with an extra 0.3 kilometres an hour. At 18:00 it is found 8.0 kilometres from the closed end.

- (a) Write the law for x.
- (b) Somebody forgets the wind and calculates back to noon. What do they get?
- (c) Show that (x · H)′ = −0.3 H.
- (d) Where did the boat come loose at noon?
- (e) The wind is known only roughly. It was between 0.2 and 0.4 kilometres an hour. Where may the boat have been?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Known is the end, wanted is the start. A differential equation can be followed in both directions.

(a) $$x' = -\dfrac{H'}{H}\,x - 0.3$$

(b) Without the wind x · H stays the same. At 18:00 it is 8 · 6 = 48, so at noon x = 48/10 = 4.8 kilometres.

(c) With the product rule (xH)′ = x′H + xH′. Put in the law: x′H = −H′x − 0.3H. The two terms with H′ cancel, and −0.3H is left.

(d) So xH changes by −0.3 times the integral of H. The cosine cancels itself over half a tide, because it is as long above 0 as below. The integral is 8 · 6 = 48. So

$$48 - 10\,x_0 = -0.3\cdot48 = -14.4$$

and x₀ = 62.4/10 = **6.24 kilometres**.

(e) With the wind w it is x₀ = (48 + 48w)/10 = 4.8 + 4.8w. For w = 0.2 this is 5.76, for w = 0.4 it is 6.72.

**Check.** Without the wind a boat from 6.24 would be at 62.4/6 = 10.4 at 18:00. It is 2.4 kilometres short of that, although the wind has only pushed it by 0.3 · 6 = 1.8. This is right. A push that came early makes a gap, and the outgoing tide stretches this gap like any other.

**Answer:** (b) 4.8 km. (d) 6.24 km. (e) Between 5.8 and 6.7 km. The trick in (c) solves every linear equation of the order 1, and the next lesson is about it.

</details>

**7.** Fresh firewood holds 50 per cent of water and must come down to 20. In a shed it goes towards 15 per cent and would stay there. The *excess* m over these 15 per cent obeys m′ = −k(t) m. But k depends on the weather. All that is known is that it is never below 0.1 and never above 0.3 per month.

- (a) After how many months is it ready at the earliest, and at the latest?
- (b) Why can no weather break these limits?
- (c) In summer (six months) k is 0.3, in winter (six months) 0.1. When is wood ready that is cut at the beginning of winter? And at the beginning of summer?
- (d) A seller says: "Dried for nine months." Is that enough?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The rule is not known exactly, but it lies between two rules that are.

(a) The excess must fall from 35 to 5, by the factor 7. With a fixed k that takes ln 7/k = 1.946/k. For k = 0.3 it is 6.5 months, for k = 0.1 it is 19.5.

(b) Divide by m: (ln m)′ = −k(t). So ln m falls at each moment by at least 0.1 and at most by 0.3 a month. Its path stays between the two straight lines with these slopes, whatever the weather does.

(c) What counts is only the sum of k over the months. It must reach 1.946. After six months of winter it is 0.6, so 1.346 is missing, and in summer that takes 4.5 months. Together: 10.5 months. The other way round, the summer brings 1.8, and only 0.146 is missing. That takes 1.5 months in winter. Together: 7.5 months.

(d) One cannot tell. If it was cut at the beginning of summer, yes. If it was cut at the beginning of winter, no: after 6 + 3 months the sum is 0.6 + 0.9 = 1.5, and the excess is 35 · $$e^{-1.5}$$ = 7.8. The wood still holds 23 per cent.

**Check.** After six months of winter the excess is 35 · $$e^{-0.6}$$ = 19.2. From there to 5 it is a factor of 3.84, and ln 3.84 = 1.346. It fits.

**Answer:** (a) 6.5 and 19.5 months. (c) 10.5 and 7.5 months. (d) It depends on the season. (Real logs dry from the outside, thick ones more slowly. So split the wood, or use a moisture meter.)

</details>

**8.** In a simple model of the weather, a small error in the measured state of the air doubles every two days. A forecast is useless when the error has become 8 times as large as it is today.

- (a) Write the law for the error e.
- (b) How many days ahead can one see?
- (c) Twice as many balloons and satellites halve the error of today. How much is gained? How much is gained by measuring ten times as exactly?
- (d) How much smaller must today's error be to see 30 days ahead?
- (e) How can anyone then say what the climate will be like in 50 years?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The gap between two neighbours obeys e′ = L e with a positive L. This is the right half of the figure in Step 6.

(a) e′ = ke with k = ln 2/2 = 0.347 per day.

(b) 8 = 2³, so three doublings: 6 days.

(c) Half the error means one more doubling: 2 days. Ten times as exact means log₂ 10 = 3.32 doublings: 6.6 days.

(d) 30 days are 15 doublings. The error may be at most 8/2¹⁵ = 1/4,096 of today's.

(e) The climate is not a story but the average over many stories. The single path forgets nothing. The average forgets where it began, because it is held by other things: by the sun, the air, the sea. It is a question about these, and not about the start. So the errors are of another kind. They sit in the law and not in the state.

**Check.** (c) with the formula: the days are ln(8 · 10)/0.347 = 12.6, and 12.6 − 6 = 6.6.

**Answer:** (b) 6 days. (c) 2 days, 6.6 days. (d) By a factor of about 4,000. *If errors grow like this, better measurements add days, they do not multiply them.*

</details>

**9.** A bench is a board of the length L = 1.6 metres. The load is q = 400 newtons on each metre, and the stiffness of the board is EI = 3,200 N m². The sag y(x) obeys EI y⁗ = q. (Lesson 10.4 has found one of its solutions.) Three carpenters build the bench in three ways.

- (a) How many conditions does the equation need?
- (b) *Lying on two blocks.* Show that $$y = \dfrac{q}{24EI}\,(x^4 - 2Lx^3 + L^3x)$$ is a solution and that y and y″ are 0 at both ends. (y″ = 0 means that the end is free to tilt.)
- (c) *Held between two walls.* Which four conditions belong to it? Check $$y = \dfrac{q}{24EI}\,x^2(L - x)^2$$.
- (d) *Held by one wall, with a free end.* Here $$y = \dfrac{q}{24EI}\,(x^4 - 4Lx^3 + 6L^2x^2)$$. Which conditions does it obey at the free end?
- (e) How far does each bench sag at its worst place?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** One law and three stories. What differs is only what is known at the ends.

(a) The order is 4, so four.

(b) The fourth derivative of x⁴ is 24, and those of x³ and x are 0. So EI y⁗ = q. At x = 0 all terms are 0. At x = L the bracket is L⁴ − 2L⁴ + L⁴ = 0. The second derivative of the bracket is 12x² − 12Lx = 12x(x − L), and this is 0 at both ends.

(c) The walls hold the board in its place and keep it level: y = 0 and y′ = 0 at both ends. The factors x² and (L − x)² give a double zero at each end, and at a double zero the slope is 0 too. The highest power is x⁴ with the factor 1, so the equation is fulfilled.

(d) y″ is proportional to 12x² − 24Lx + 12L² = 12(x − L)². So at x = L both y″ and y‴ are 0. This is right: behind a free end there is nothing that could bend it or press on it.

(e) First the common size: qL⁴/(384EI) = 400 · 6.5536/(384 · 3,200) = 0.00213 metres. For (b), at x = L/2, the bracket is L⁴(1/16 − 1/4 + 1/2) = 5L⁴/16. This gives 5 of these sizes. For (c) it is L⁴/16, so 1 size. For (d), at x = L, it is 3L⁴, so 48 sizes.

- on two blocks: 10.7 millimetres
- between walls: 2.1 millimetres
- on one wall: 102 millimetres

{% include figure.html name="de-bench" caption="The three benches. The sag is drawn much too large, but the shares are right." %}

**Check.** The units: N/m · m⁴/(N m²) = m. And twice as long means 16 times the sag, in all three cases.

**Answer:** (a) four. (c) y = y′ = 0 at both ends. (d) y″ = y‴ = 0. (e) 11, 2 and 102 mm, so 5 to 1 to 48. *The law says nothing about the ends. Whoever takes the formula of the wrong bench is off by a factor of five or of ten.*

</details>

**10.** Water runs into a sink at q = 120 cm³ a second. The sink has the area A = 1,200 cm² and an open drain of a = 0.8 cm². At the depth h the water leaves the drain with the speed √(2gh), with 2g = 1,962 cm/s². Four people write down the law for h:

- (1) h′ = 120 − 0.8 √(1962h)
- (2) h′ = (120 − 0.8 · 1962h)/1200
- (3) h′ = (120 + 0.8 √(1962h))/1200
- (4) h′ = (120 − 0.8 √(1962h))/1200

Only one of them can be right.

- (a) Three of them can be thrown out without solving anything. Why?
- (b) The sink is 16 cm deep. Does it run over?
- (c) A sock covers a quarter of the drain. Does it run over now?
- (d) At least how long does it take in case (c), and at most?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** This is about reading. Units and extreme cases do the work.

(a) (1): on the left cm/s, on the right cm³/s. The area is missing. (2): 1962h has the unit cm²/s², which is the square of a speed and not a speed. (3): the units are right, but the drain helps to fill the sink. It would rise faster and faster and never rest. So only (4) is left.

(b) It rests where the bracket is 0: √(1962h) = 120/0.8 = 150, so h = 22,500/1962 = 11.5 cm. The path starts at 0 and climbs towards this fence. It does not run over.

(c) With a = 0.6 it is √(1962h) = 200, and h = 40,000/1962 = 20.4 cm. The resting height lies above the edge. It runs over.

(d) The rate is highest when the sink is empty: 120/1200 = 0.1 cm/s. It is lowest at the edge: √(1962 · 16) = 177.2, so (120 − 106.3)/1200 = 0.0114 cm/s. So the 16 cm take at least 16/0.1 = 160 seconds and at most 16/0.0114 = 1,400 seconds.

**Check.** The integral of lesson 10.15 gives 524 seconds. That lies between the two bounds, as it should.

**Answer:** (a) Units, units, wrong sign. (b) No, it rests at 11.5 cm. (c) Yes. (d) Between 160 seconds and 23 minutes. So there is time to finish a phone call, but not a long one. In truth it is almost 9 minutes.

</details>

### Stretch

**11.** Let the machine from the proof work on y′ = t − y with y(0) = 1. Begin with the constant 1.

- (a) Do three rounds.
- (b) Compare with the truth, t − 1 + 2$$e^{-t}$$, at t = 0.5.
- (c) The proof promises an error of at most $$M(Lt)^n/n!$$ after n rounds. What are L and M for times up to 0.5? How many rounds are enough for an error below a millionth?
- (d) For t = 10 the first guess is wrong by at most 8. How many rounds does the promise ask for now? What would you do instead?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The machine is 1 + ∫(s − y(s)) ds from 0 to t.

$$\begin{aligned} y_1 &= 1 - t + \tfrac{t^2}{2} \\[4pt] y_2 &= 1 - t + t^2 - \tfrac{t^3}{6} \\[4pt] y_3 &= 1 - t + t^2 - \tfrac{t^3}{3} + \tfrac{t^4}{24} \end{aligned}$$

(b) At t = 0.5 they give 0.6250, 0.7292 and 0.7109. The truth is 0.7131. The errors are 0.088, 0.016 and 0.002.

(c) The rule reacts to y with the factor −1, so L = 1. The first guess is 1, and the path falls from 1 to 0.713. So M = 0.287. For n = 6 the promise is 0.287 · 0.5⁶/720 = 6 · 10⁻⁶, and for n = 7 it is 4 · 10⁻⁷. Seven rounds are enough.

(d) 8 · 10ⁿ/n! must fall below $$10^{-6}$$. At first these numbers grow, up to n = 10. Only with n = 39 is it small enough. It is better to cut the time into 20 pieces of 0.5 and to begin again in each of them, with the value that one has just reached. That is how nearly all practical methods work.

**Check.** The series of the truth is 1 − t + t² − t³/3 + t⁴/12 − … Each round fixes one more term for good: y₃ is right up to t³, and only its last term is still wrong.

**Answer:** (b) 0.7109 against 0.7131. (c) L = 1, M = 0.287, seven rounds. (d) 39 rounds, or small pieces.

</details>

**12.** The fish in a lake grow by themselves, and the season helps them or harms them: y′ = y(2 − y) + ½ sin t. There is no simple formula for this. (y is measured in units of 1,000 fish.)

- (a) Show that no path can leave the band between 1.7 and 2.3 once it is in it.
- (b) Show that every path that starts between 0.3 and 1.7 gets into the band.
- (c) Two paths are in the band. How fast does the gap between them shrink, at least? After what time is it below 0.01?
- (d) What follows for somebody who counts the fish only once, long ago?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At the upper edge y(2 − y) = 2.3 · (−0.3) = −0.69. The season adds at most 0.5, so the slope is at most −0.19. A path cannot go out upwards. At the lower edge y(2 − y) = 1.7 · 0.3 = 0.51, and the season takes away at most 0.5. The slope is at least 0.01. A path cannot go out downwards.

(b) Between 0.3 and 1.7 the product y(2 − y) is at least 0.51, with the smallest value at the two ends. So the slope is at least 0.01 all the time. The path climbs without a pause, and after at most 1.4/0.01 = 140 units of time it is in the band. (This bound is very careful. In truth it goes much faster.)

(c) ∂f/∂y = 2 − 2y. In the band y is at least 1.7, so this is at most −1.4. The gap shrinks at least like $$e^{-1.4t}$$. At first it is at most 0.6. So it is below 0.01 after ln 60/1.4 = 2.9 units of time.

(d) All paths that start at 0.3 or higher become one and the same path, and it swings with the season. (From above 2.3 a path falls into the band in the same way. With fewer than 0.3 nothing is promised: just before the bad season very few fish die out in this law.) The old count no longer matters. If one wants to know how many fish there are, one needs to know the date and not the past.

{% include figure.html name="de-band" caption="Three starts. After about four units of time only one curve can be seen." %}

**Check.** The gap has the law d′ = (2 − y₁ − y₂) d exactly, since y₁(2 − y₁) − y₂(2 − y₂) = (y₁ − y₂)(2 − y₁ − y₂). In the band the bracket is at most 2 − 3.4 = −1.4. The same bound, without any "about".

**Answer:** (c) At least like $$e^{-1.4t}$$, below 0.01 after 2.9. (d) The start is forgotten. Everything was found by looking at the slopes at three heights.

</details>

**13.** Take y′ = 3 $$y^{2/3}$$ with y(0) = 0.

- (a) Show that y = 0 and y = t³ are both solutions.
- (b) Find infinitely many more.
- (c) Which condition of the proof is not fulfilled?
- (d) A computer starts at 0. What does it find? What does it find if it starts at $$10^{-9}$$ (a rounding error)? Give both values at t = 2.
- (e) What would you think of a law of nature with such a point?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) y = 0: both sides are 0. For y = t³ the left side is 3t², and the right side is $$3(t^3)^{2/3}$$ = 3t².

(b) Stay at 0 up to any time a, and then follow (t − a)³. At t = a both parts have the height 0 and the slope 0, so the curve has no corner, and the equation holds there too. Each a > 0 gives another solution.

(c) The rule must not react too strongly to y. Compare the heights u and 0: the gap in the slope is $$3u^{2/3}$$, so L would have to be at least $$3u^{-1/3}$$. For u towards 0 this grows beyond every bound. There is no L.

(d) From 0 the slope is 0, and every step leads to 0 again: 0 at t = 2. From $$10^{-9}$$ it follows (t + 0.001)³, for this has the value $$10^{-9}$$ at t = 0. At t = 2 that is 8.01.

(e) The law does not say what will happen. A thing may rest there for any length of time, and the smallest push decides. In practice it never rests, for there is always a push. If a model has such a point, one should ask whether it was meant that way, or whether something was simplified too much near 0.

**Check.** Away from 0 all is well. Two paths that start at heights above 0 never meet later on.

**Answer:** (b) 0 up to a, then (t − a)³. (c) There is no L near 0. (d) 0 and 8.01.

</details>

## In a paper

Xingchao Liu, Chengyue Gong and Qiang Liu, "Flow Straight and Fast: Learning to Generate and Transfer Data with Rectified Flow", University of Texas at Austin, September 2022. Several well-known programs that make pictures from a text are built on this idea. The paper is about networks with millions of weights. What makes it work is Step 5 of this lesson.

**The task.** One has noise, as much as one wants, and one has pictures. A picture is a point in a space with very many dimensions, and so is a piece of noise. Wanted is a way to carry the cloud of noise over into the cloud of pictures. The authors look for a rule v and let every point follow

$$\frac{dZ_t}{dt} = v(Z_t, t) \qquad 0 \le t \le 1$$

At t = 0 it is noise, at t = 1 it should be a picture.

**The idea.** Draw a piece of noise X₀ and a picture X₁, without any connection between them, and join them by a straight line. Do this for many pairs. The lines cross everywhere. So they are not the paths of any differential equation: at a crossing one would have to know which line one is on. Now make a rule out of them. At each place and each time, take the *mean direction* of all lines that pass there. In the paper this is equation (2), "the expectation of the line directions" that pass through x at time t:

$$v(x, t) = E[X_1 - X_0 \mid X_t = x]$$

Then let the points go. Now they cannot cross any more:

> … the different paths following a well defined ODE … whose solution exists and is unique, cannot cross each other at any time t ∈ [0, 1)

ODE is short for ordinary differential equation. At each crossing the paths are, in the words of the authors, "rewired". And yet at every time the cloud as a whole is the same as before (their Theorem 3.3).

**Count along.** Take the smallest world there is. The noise is one number from the standard bell. There are only two "pictures", the numbers 2 and −2, equally often. A point is at x at the time t. If it is on the way to the goal g, then it has the way g − x still to go, in the time 1 − t. So

$$v(x, t) = \frac{E[g] - x}{1 - t}$$

*Go towards the goal that you may expect, and so fast that you are there in time.* What may it expect? That is Bayes' rule with two bells. A point with the goal g is at the place tg + (1 − t) · noise at the time t. So the points with this goal form a bell around tg with the width 1 − t. The odds are the height of the bell around 2t, divided by the height of the bell around −2t, both taken at x. In the exponent this gives (x + 2t)² − (x − 2t)² = 8tx, divided by 2(1 − t)². So the odds for 2 against −2 are $$e^{4tx/(1-t)^2}$$, and the expected goal is

$$E[g] = 2\cdot\frac{\text{odds} - 1}{\text{odds} + 1}$$

At t = 0 the odds are 1, wherever the point is. The expected goal is 0, and v = −x. *At first all points move towards the middle*, because nobody knows yet where they belong. At t = 0.5 and x = 0.5 the odds are $$e^4$$ = 54.6, the expected goal is 1.93, and v = (1.93 − 0.5)/0.5 = 2.86. Now the point knows where it wants to go.

{% include figure.html name="de-rewire" caption="Left: noise and goals joined at random. Right: the paths of the mean direction. The dashed line in the middle is a path too, and no other path gets across it." %}

**Work it.**

- (a) Where does a point end that starts at 0.5? You need no calculation.
- (b) Go from 0.5 to t = 1 in *one* step. Then go in two steps of ½.
- (c) What does one single step give for any start?
- (d) Now do what the authors call "reflow". Join each noise point with the goal that the *flow* has brought it to, draw the straight lines again, and take their mean direction. What is v(0.5, 0) now, and where does one step lead?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At x = 0 the rule is symmetric, and v = 0 at all times. So "always at 0" is a path, and it is a fence. A point that starts above it stays above it. It ends at 2. No equation has been solved.

(b) One step: v(0.5, 0) = −0.5, so 0.5 − 0.5 = 0. Two steps: after the first one it is at 0.5 − 0.25 = 0.25. There, at t = 0.5, the odds are $$e^{2}$$ = 7.39, the expected goal is 2 · 6.39/8.39 = 1.52, and v = (1.52 − 0.25)/0.5 = 2.55. The second step leads to 0.25 + 1.27 = 1.52. (The last step always leads exactly to the expected goal.)

(c) v(x, 0) = −x, so every start lands at 0. In general it lands at the mean of all pictures.

(d) Now all noise above 0 belongs to 2 and all noise below it to −2. The lines from above 0 all run to 2, so they never cross the lines from below. Through each point runs one line, and its direction is the mean direction: v(0.5, 0) = 2 − 0.5 = 1.5. One step leads to 0.5 + 1.5 = 2. *Exactly right, in a single step.*

</details>

**What came out.** For pictures one step means: ask the network once. The first table of the paper is for small photographs (CIFAR10). The number is a distance between the cloud of true pictures and the cloud of those that were made, so small is good:

| flow | 1 step | full |
| --- | --- | --- |
| first | 378 | 2.58 |
| after one reflow | 12.21 | 3.36 |
| after two | 8.15 | 3.96 |

"Full" means more than a hundred steps. You have just calculated why the 378 is so bad. One step of the first flow gives the mean of all pictures, the same grey blur for every noise. After one reflow the paths are nearly straight, and one step is enough for a picture. The authors: "perfectly straight paths can be simulated exactly with a single Euler step". Their Theorem 3.7 says how quickly this happens. Take the square of the gap between the speed on the way and the mean speed of the whole way, on the average over all paths and times. It is 0 for straight paths. Among the first K rounds there is one for which it is at most the mean of $$\lVert X_1 - X_0\rVert^2$$ divided by K.

**Read closely.** Three things.

*First*, the "[0, 1)" in the quotation has a round bracket at the end, and it is meant. Go near the middle in the small world. Near x = 0 the slope of v in x is (4t/(1 − t)² − 1)/(1 − t). At t = 0 it is −1, so neighbours come together. At t = 0.5 it is 14, and at t = 0.9 about 3,600. Two neighbours to the left and right of 0 are torn apart, and in the last moment infinitely fast. It cannot be otherwise. One cloud is to become two heaps, and a rule that is gentle everywhere could not do that. The authors demand the condition of our proof only "on [0, a] for any a < 1", and they are right to do so.

*Second*, in the introduction they "claim a state-of-the-art result of FID (4.85) and recall (0.51)" for one step. FID is the distance from the table above, and the recall says how much of the variety of the true pictures is reached. Look for the two numbers in the table. The 4.85 belongs to the network after one reflow, and there the recall is 0.50. The 0.51 belongs to the network after two, and there the distance is 5.21. *So no single network has both.* And both had an extra training for the one step (called distillation). Without it the values are 12.21 and 8.15. The difference in the recall is small, but the habit is common: the best number of each column, put side by side, describes a thing that does not exist.

*Third*, read the last column downwards: 2.58, 3.36, 3.96. With many steps each reflow makes the pictures *worse*. The reason is that each round learns from what the round before has made, and no longer from true pictures. Its mistakes are taken along. The authors say so themselves: "It is not recommended to apply too many reflow steps". In the small world, where v is known exactly, there is no such loss.

**Four things for a reader.**

1. If somebody proposes paths, ask first whether they could be the paths of a rule. If they cross, something is missing from the state, or they must be rewired.
2. A path that is known, like the one in the middle, is a fence for all others. Look for such paths before you calculate.
3. A straight path costs one step, a crooked one many. How many steps a method needs is a question about the shape of its paths.
4. Look for each number of an abstract in the table, and check whether they stand in the same row.

## In code

Optional. Nothing later depends on it.

The function `follow` goes along the arrows of any rule, for one number or for a list of them. The steps are a little cleverer than the ones in Step 1. It first goes half a step, looks at the arrow there, and takes that one for the whole step.

```python
import math


def follow(rule, t, y, end, steps=2000):
    """Go along the arrows of y' = rule(t, y) from t to end. y is a list."""
    h = (end - t) / steps
    for _ in range(steps):
        first = rule(t, y)
        half = [a + h / 2 * b for a, b in zip(y, first)]
        middle = rule(t + h / 2, half)
        y = [a + h * b for a, b in zip(y, middle)]
        t += h
    return y


def tide(t, y):
    depth = 8 + 2 * math.cos(math.pi * t / 6)
    change = -math.pi / 3 * math.sin(math.pi * t / 6)
    return [-change / depth * x for x in y]


def chair(t, y):
    place, speed = y
    return [speed, -9.81 / 3.0 * place]


if __name__ == "__main__":
    print("three boats, every two hours (km from the closed end)")
    for hour in range(0, 7, 2):
        boats = follow(tide, 0, [5.5, 6.0, 6.5], hour)
        print(f"  {12 + hour}:00 ", "  ".join(f"{x:6.3f}" for x in boats))
    print("found at 7.5 km at 15:00, so it came loose at",
          f"{follow(tide, 3, [7.5], 0)[0]:.3f} km")

    print("chair 1.74 s after a hard stop:",
          [round(v, 2) + 0.0 for v in follow(chair, 0, [0, 2.5], 1.7373)])

    print("a start that is off by 0.001, and the gap later")
    for name, rule in (("t - y", lambda t, y: [t - v for v in y]),
                       ("y - t", lambda t, y: [v - t for v in y])):
        gaps = []
        for end in (2, 4, 6, 8):
            a, b = follow(rule, 0, [1.0, 1.001], end)
            gaps.append(f"{b - a:.7f}")
        print(f"  y' = {name}:", "  ".join(gaps))
```

It prints:

```text
three boats, every two hours (km from the closed end)
  12:00   5.500   6.000   6.500
  14:00   6.111   6.667   7.222
  16:00   7.857   8.571   9.286
  18:00   9.167  10.000  10.833
found at 7.5 km at 15:00, so it came loose at 6.000 km
chair 1.74 s after a hard stop: [0.0, -2.5]
a start that is off by 0.001, and the gap later
  y' = t - y: 0.0001353  0.0000183  0.0000025  0.0000003
  y' = y - t: 0.0073891  0.0545980  0.4034252  2.9808946
```

The search zone grows from 1 kilometre to 1.67. The boat that was found at 15:00 is traced back by letting the time run from 3 to 0, with the same function. The chair is back in its place, and its speed has turned round. In the last two lines the same small error is forgotten once and takes over once.

**Your turn.** Program the small world of the paper: noise at −1.2, −0.3, −0.05, 0.05, 0.3 and 1.2, goals at 2 and −2. Send the points through with 1, 2, 4 and 20 plain steps. Then do one reflow by hand (each point gets the goal on its own side of 0) and take one step.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def flow(t, y):
    out = []
    for x in y:
        lean = max(-50.0, min(50.0, 2 * t * x / (1 - t) ** 2))
        goal = 2 * math.tanh(lean)
        out.append((goal - x) / (1 - t))
    return out


def euler(rule, y, steps):
    for k in range(steps):
        t = k / steps
        y = [a + b / steps for a, b in zip(y, rule(t, y))]
    return y


starts = [-1.2, -0.3, -0.05, 0.05, 0.3, 1.2]
print("start    ", "  ".join(f"{x:6.2f}" for x in starts))
for steps in (1, 2, 4, 20):
    ends = euler(flow, starts, steps)
    print(f"{steps:2d} steps ", "  ".join(f"{x:6.2f}" for x in ends))


def second(t, y):
    return [(2 * (1 if x > 0 else -1) - x) / (1 - t) for x in y]


ends = euler(second, starts, 1)
print("2nd round", "  ".join(f"{x:6.2f}" for x in ends), " in 1 step")
```

It prints:

```text
start      -1.20   -0.30   -0.05    0.05    0.30    1.20
 1 steps    0.00    0.00    0.00    0.00    0.00    0.00
 2 steps   -1.97   -1.07   -0.20    0.20    1.07    1.97
 4 steps   -2.00   -2.00   -2.00    2.00    2.00    2.00
20 steps   -2.00   -2.00   -2.00    2.00    2.00    2.00
2nd round  -2.00   -2.00   -2.00    2.00    2.00    2.00  in 1 step
```

With one step all six points land in the middle. With two steps those near 0 are not there yet, for at half time they still did not know where they belong. With four it is right. After the reflow one step is enough. And look along each line: no point has overtaken another. But in the first line all six have met at 0, and true paths never meet. That is the fault of the one large step and not of the rule.

</details>
