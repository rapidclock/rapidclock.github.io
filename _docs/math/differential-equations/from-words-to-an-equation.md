---
title: "From Words to an Equation"
description: "Somewhere above the Earth air runs out of a hole of two millimetres, and six people are asleep. How long have they got? Nobody hands you an equation, you only have a few sentences. This lesson shows how sentences become a law: what to count, how to write the budget of one second, which term belongs to which word, and five questions that catch most mistakes before you have solved anything. You use it on a rope that lets one hand hold a ship, on an office that drowns in its own delay, on a railway wagon that loses sand, on a gas that somebody made in secret, and on a morning after. The paper turns the exchange of files between thousands of strangers into two lines."
level: Beginner
time: 5 h
math: true
prereqs:
  - /math/differential-equations/first-order-linear-equations/
  - /math/differential-equations/the-phase-plane-and-stability/
  - /math/integral-calculus/first-differential-equations/
next:
  - /math/differential-equations/mixed-practice/
---

## The problem

In the night before 30 August 2018 the pressure in the International Space Station began to fall. At first it was 0.8 millimetres of mercury an hour, out of 760. A station always loses a little, and up to 0.5 counts as normal. The people at the control centres saw it on their screens, thought about it, and let the crew of six sleep. In the morning the crew closed hatches, one after the other, and found a hole of about 2 millimetres in the wall of a spacecraft that was docked there.

Put yourself at the desk on the ground, at night. You know that the station holds about 1,000 cubic metres of air. You know that air runs through a small hole into empty space with about 200 metres a second. Suppose that there is a round hole of 2 millimetres somewhere. Then there are three questions, and they are not of the kind that can wait until tomorrow:

- How long will it be until the air is as thin as on a mountain of 3,000 metres, with 526 instead of 760?
- Can they stop it for a while with air from a tank, and how much would they need?
- How does one find a hole in a house of 1,000 cubic metres?

There is no equation in this. There are only sentences and some numbers.

Every lesson of this stage began with a law, or got it in one line. Then came the work of solving it. In real life it is the other way round. Solving is the part that you can leave to a program, if need be. *Writing the law is the part that nobody does for you.* An engineer, a doctor, a biologist or the head of an office comes with a story, and the story has to become an equation.

It looks like an art. Most of it is a craft, and it can be learned. You will need one idea, a small dictionary, and five questions.

## Building the idea

### Step 1: Find something that can only come in or go out

The screen shows a pressure. So one would like to write a law for the pressure. But no one has ever seen pressure leave through a door. *Air* leaves through a door.

Draw a box in your mind around the thing that you look at. Here it is the wall of the station. Then ask: what is inside, that cannot come from nothing and cannot vanish, so that it changes only when something crosses the wall? Kilograms of air. A cubic metre weighs about 1.2 kilograms, so at the start there are 1,200 of them.

So the unknown is m(t), the kilograms of air in the station after t hours. The pressure is only a gauge for it. As long as the volume and the temperature stay as they are, half the air has half the pressure:

$$p = 760\cdot\frac{m}{1200}$$

This is the first rule, and more laws go wrong here than anywhere else:

> Write the law for what you can count. Translate afterwards into what you can measure.

| You measure | You count |
| --- | --- |
| pressure in a room | kilograms of air |
| salt per litre | kilograms of salt |
| temperature | heat |
| fish per hectare | fish |
| speed | momentum (mass times speed) |

You know this rule from the salty cistern in lesson 15.2. A **budget**, as it is meant in this lesson, is always a budget of something from the right column.

### Step 2: Write the budget of a short time

You cannot say what happens in a whole night. While the air gets thinner, less of it runs out. But you can say what happens in the next second, because in one second almost nothing changes. So take a short time h and write down what everybody knows:

$$m(t+h) = m(t) + \text{in} - \text{out}$$

What is there afterwards is what was there before, plus what came in, minus what went out. A purse obeys this law, and so do a bath, a town and a star.

{% include figure.html name="wo-budget" caption="The budget of a short time. The box loses the plug of air that runs out through the hole in the time h. As long as h is short, everything that decides about the plug may be taken as it is now." %}

It looks too simple to be of any use. In fact it is the whole trick. *Thinking of a short time turns a question about the future into a question about now.*

### Step 3: Turn each sentence into an amount

Nothing comes in. What goes out in the time h?

"Air runs through the hole with 200 metres a second." In one second a plug of air goes through the hole that is 200 metres long and as thick as the hole. The hole has the radius 1 millimetre, so its area is π · 1² = 3.14 square millimetres. The plug has a volume of 200 · 0.00000314 cubic metres. That is 0.63 litres a second, or 2.26 cubic metres an hour.

Now look closely, because here the unknown slips into the story. We have cubic metres, and the budget is in kilograms. How many kilograms are in a cubic metre? That depends on *how much air is still there*. The m kilograms are spread over 1,000 cubic metres, so each cubic metre holds m/1000. In the time h there go out

$$2.26\,h \cdot \frac{m}{1000} = \frac{m}{442}\,h$$

kilograms. The hole always lets the same volume through. But the thinner the air, the less there is in it.

### Step 4: Let the short time shrink

Put it into the budget, take m(t) to the other side and divide by h:

$$\frac{m(t+h) - m(t)}{h} = -\frac{m}{442}$$

The left side is a slope over a short time. When h shrinks it becomes the derivative, and the small lie that nothing changes during h goes away with it (you will see below why). The law is

$$m' = -\frac{m}{442}$$

That is the oldest friend that you have in this stage. Its solution is $$m = 1200\,e^{-t/442}$$, and the pressure does the same:

$$p = 760\,e^{-t/442}$$

The clock is 442 hours, a little more than 18 days. It has a meaning that you should keep: volume divided by stream, 1000/2.26, is *the time in which the stream would carry out the whole volume once*. You can often write it down without any equation.

Now the first question. The pressure is 526 when $$e^{-t/442} = 0.692$$, and this is after 442 · 0.368 = 163 hours. That is almost a week. *They may sleep.*

And the third question? The spacecraft with the hole has a small round room at its end, with about 6 cubic metres. Suppose that somebody closes the hatch to it. The law stays the same, but the volume is 6 now and not 1,000. The clock of this room is 6/2.26 = 2.65 hours. After ten minutes its gauge has fallen from 760 to 714, and in the rest of the station the needle stands still.

{% include figure.html name="wo-fall" caption="The same hole in two volumes. In the whole station the pressure hardly moves in twelve hours. In the small room behind the closed hatch the air is thin after one." %}

So this is how one finds a hole that nobody can hear. Close one hatch after the other, and look on which side the needle falls. It took a law of one line to see that a small room gives itself away in minutes.

### Step 5: Five questions before you solve anything

A law that has been written down looks true. You should distrust it, and that costs two minutes. Ask five questions:

1. **Units.** Do all terms have the same unit? m′ is in kilograms an hour. m/442 is kilograms divided by hours. Good.
2. **Sign.** Does each term push in the direction in which the story pushes? There is air inside, so m′ is negative. Good.
3. **Extremes.** What does the law say when something is zero or very large? With no air left nothing runs out. If the hole is twice as wide, its area is four times as large, and the clock is four times as quick. Good.
4. **Rest.** Where does it stand still, and does the story know this place? Only at m = 0. That is sad, but right.
5. **One measured number.** Does the law get at least one thing right that somebody has measured?

The last question is the only one that asks the world. At the start the law says p′ = −760/442, a loss of 1.7 millimetres an hour. The reports speak of 0.8 at first and of about 4 later in the same night. Our number lies between the two. So the sentences have not led us astray, the size is right. But it is also clear that this was not simply an open round hole all night long.

What do you do then? You keep the form of the law and take the constant from the measurement. A loss of 4 millimetres an hour means a clock of 760/4 = 190 hours, and then the pressure of 526 is reached after 70 hours and not after 163. That is still three nights.

> The words give the form of the law. The measurement gives its constant.

### Step 6: A small dictionary

For the hole, one sentence was enough. Other stories have other sentences, but not many. The same ten or twelve come back in all sciences, and each of them has its term. Here x is the amount in the box, and k, q, c and K are numbers that belong to the story.

| The sentence says | The term |
| --- | --- |
| "a steady stream" | q |
| "each one, with the same chance" | kx |
| "a tenth of what is there" | 0.1 x |
| "the larger the difference, the quicker" | k(a − x) |
| "through the surface" | $$k\,x^{2/3}$$ |
| "along the edge" | $$k\,\sqrt x$$ |
| "when two of them meet" | k x y |
| "until the room is full" | 1 − x/K, as a factor |
| "not more than c gets through" | min(kx, c) |
| "twice as thick, half as much" | k/x |

{% include figure.html name="wo-words" caption="Six sentences and the stream that belongs to each, drawn over the amount x. If you can draw how the stream grows with the amount, you can find its term." %}

Two of them need a word. "Through the surface": if a body keeps its form while it shrinks, its surface goes with the square of its width and its volume with the cube. So the surface goes with $$x^{2/3}$$ (lesson 4.6). "Along the edge": the same thing for a patch on a wall, where the edge goes with the root of the area.

Many stories have several boxes, and what leaves one of them comes into the next. This is called a **compartment model**. The sleeping drug of lesson 15.6 had two boxes, the epidemic of lesson 15.8 had three. You write one budget for each box.

What if a story is not in the table? Then draw the stream over the amount. What is it at zero? Does it double when the amount doubles? Does it reach a ceiling? The drawing leads to the term.

But be careful. *Each line of this table makes a claim about the world.* "Each one with the same chance" claims that nobody gets in the way of anybody else. "When two of them meet" claims that everybody can meet everybody. A word in a story is quickly written, and the term takes it at its word.

### Step 7: Two streams, and where they meet

Now the second question: air from a tank. Let the crew open a valve that gives q kilograms an hour, steadily. The story has two sentences now, and the law has two terms:

$$m' = q - \frac{m}{442}$$

You could solve it, lesson 15.2 has shown how. But do something else first. Draw both streams over the amount. The stream from the tank is a flat line. The stream through the hole is a line that rises.

{% include figure.html name="wo-rest" caption="Both streams over the amount of air. Left of the crossing more comes in than goes out, right of it more goes out. So the amount goes to the crossing from both sides. With 2 kilograms an hour it lies at 884." %}

They meet where q = m/442, and this is the state of rest: m = 442 q. To the left of it more comes in than goes out, so the amount grows. To the right it shrinks. *The amount walks to the crossing from both sides*, and you have seen this without solving anything.

To hold all the 1,200 kilograms the crew needs 1200/442 = 2.7 kilograms an hour. With 2 kilograms an hour the station settles at 884 kilograms, and that is a pressure of 560. So even this would be enough, as long as the tank lasts.

The picture has a twin. If the stream *in* is the steeper one at the crossing, everything runs away from it, and the crossing is a watershed (lesson 15.7). You will meet such a case in Example 2.

### Step 8: When the words do not decide

Here is a story from an ice rink. 240 people an hour come in, evenly, from the moment when it opens. "They stay for an hour and a half on average." The rink lends out skates and has 300 pairs. When will there be none left?

Write x for the number of people inside. In comes 240 an hour. And out? "An hour and a half on average" sounds like a clear sentence, but it can mean very different things.

*Story one:* everybody buys a ticket for exactly an hour and a half. Then nobody leaves during this time. The number of people is 240 t, the 300 pairs are gone after 1.25 hours, and after 1.5 hours the number stays at 360.

*Story two:* everybody leaves when they feel like it, and in each minute with the same chance. Then each hour a share of 1/1.5 of those inside goes out:

$$x' = 240 - \frac{x}{1.5}$$

Rest is at 360 as well. But the way there is x = 360 (1 − $$e^{-t/1.5}$$), and the 300 pairs last for 1.5 · ln 6 = 2.7 hours.

{% include figure.html name="wo-rink" caption="Two stories with the same sentence. Both have the same inflow, the same mean stay and the same end. The skates run out after an hour and a quarter in one and after more than two and a half in the other." %}

Both fit the sentence. Both end at 240 · 1.5 = 360, because inflow times **mean stay** is always the number inside (Little's law, lesson 10.12). But on the way they differ, and the question was about the way.

Note where the usual term comes from. *The term kx says that leaving has nothing to do with how long somebody has been there.* For a radioactive atom this is exactly true. For a molecule of air in a room it is almost true. For a person on skates it is hardly true, and for a loaf of bread in an oven it is nonsense. When you write kx, you have told story two, whether you wanted to or not. (Problem 13 shows what lies between the two.)

### Step 9: The clock need not be a clock

On the pier, somebody holds a ferry with one hand. The rope goes three times round an iron post, and on the other side of the post 40,000 newtons pull at it, the weight of 4 tonnes. How can that be?

Nothing changes with time here. The ship is at rest, the rope is at rest. Yet something changes: the pull in the rope, *along the rope*. On the side of the ship it is huge and on the side of the hand it is small. So take a budget not over a short time but over a short piece.

{% include figure.html name="wo-post" caption="A short piece of the rope on the post, seen from above. The two pulls at its ends press it against the iron, and the iron holds a part of the difference by friction." %}

Let φ be the angle that the rope has gone round the post, counted from the hand, and T(φ) the pull there. Look at the piece between φ and φ + h.

- "The rope presses on the post." The two ends pull in slightly different directions, and together they press the piece against the iron with the force T h. (For small angles, see below.)
- "Friction holds at most a certain share of the pressing force." For rope on iron this share μ is about 0.3. So the post can take over at most μ T h.
- "The hand holds as little as it can." So let the iron take over all that it can. The piece is then just still at rest, and T(φ + h) = T(φ) + μ T h.

Divide by h, let it shrink, and there stands

$$T' = \mu\,T \qquad\text{with}\qquad T = T_0\,e^{\mu\varphi}$$

It is the law of growth once more, but its clock is an angle. Engineers call it the **capstan equation**, after the winch on old ships. One turn is φ = 2π and gives the factor $$e^{1.885}$$ = 6.586. Three turns give 6.586³ = 286. So a hand with 140 newtons holds the 40,000. (That is the least that it needs. If it pulls harder, nothing moves either, and Problem 3 shows how far this goes.) *Each turn does not add, it multiplies.*

The thickness of the post is not in the formula. You would hardly have guessed this, and the equation says it without being asked.

In the same way you can cut along a depth (light in water), along a height (air above a mountain) or along a price. Ask: along what does the thing change, and what does a short piece do to it?

### Step 10: The recipe on one card

1. **Box.** What is inside, and what crosses the border? Name the unknown, with its unit. Count, do not measure.
2. **Clock.** Along what does it change: time, length, angle?
3. **Budget** of a short piece: after = before + in − out.
4. **Words into terms.** One sentence, one term. Say each term aloud as a sentence again.
5. **Shrink**, and write the starting value beside the law.
6. **Five questions:** units, sign, extremes, rest, one measured number.
7. **Say what you have left out**, and where the law ends.

The last line is not a matter of manners. For the station we have left out that people breathe. Six people use about 5 kilograms of oxygen a day. Is that much? The hole carries off 65 kilograms of air a day at the start, and about 15 of them are oxygen. So in our story breathing adds a third to the loss, and it does not save the crew from the hole. But once the hole is closed, breathing is all that is left. A law that is to say how long people can *live* in a closed room needs this term, and a second budget for the carbon dioxide that they breathe out. For the rope we have left out that a thick rope is stiff and that a wet one slips.

And every law has a fence. The tank is empty at some moment. An amount cannot fall below zero, but the solution of an equation can. Nobody writes this on the page unless you do.

Try the dictionary now with your own hands. Choose what comes in and what goes out, and watch both the crossing of the streams and the way to it.

{% include viz.html type="function-plot" family="bookkeeper" caption="Left: what comes in (solid) and what goes out (dashed) over the amount. Right: the amount over time from your start. Where the two streams cross, the amount stands still." %}

*Try it:* take "a steady stream" in and "each one" out, and move the start. All ways lead to 50. Then let "each one brings more" come in and "a steady stream" go out. Start at 49, and then at 51. Last, let nothing come in and compare "each one" with "through the surface". Which of the two is ever finished?

## Where the formula comes from

Three times above, something was done that looks like cheating. Here are the reasons.

### Why one may take everything as fixed

In Step 3 the plug of air was counted with the m of *now*, although m gets smaller while the plug runs out. How large is the lie? You do not need to guess, you can lock it in from both sides.

During the time h the amount falls from m(t) to m(t + h). So at no moment is there more in the station than m(t), and at no moment less than m(t + h). The loss is then between the loss with the smallest amount and the loss with the largest:

$$\begin{aligned} \frac{m(t+h)}{442}\,h &\le m(t) - m(t+h) \\[4pt] &\le \frac{m(t)}{442}\,h \end{aligned}$$

Divide by h. In the middle stands the slope over the short time (with the other sign). On the right stands m(t)/442, and on the left m(t + h)/442, which goes to the same number when h shrinks. The middle is squeezed between them (lesson 8.3), so −m′ = m/442, *exactly*. The law is not an approximation that is good for short times. The short time was only a ladder, and it is taken away at the end.

You can use this as a rule. An error in the budget that is of the size h² is an error of the size h after the division, and it vanishes. So all that is "a small part of a small part" may be left out from the start: the air that comes in from the tank and runs out again within the same h, for example.

An error of the size h stays. If you forget a stream, no shrinking will help you.

### Why the rope is pressed on the post with T h

At the two ends of the short piece the rope pulls with about the same force T, but the two directions differ by the angle h. Put the two arrows together. Each of them is turned inwards by h/2 from the tangent in the middle, so each presses towards the post with T sin(h/2), and both together with

$$2\,T\sin\frac h2 \approx 2\,T\cdot\frac h2 = T\,h$$

For small angles the sine is the angle, with an error of the size h³ (lesson 6.14). That the pull at one end is a little larger than T adds an error of the size h². Both vanish. The radius of the post has not come up anywhere, and so it cannot be in the result.

### Why the outflow does not change a mixture

Let S be the kilograms of salt in V cubic metres of water, well mixed. Water with the concentration a flows in, p cubic metres an hour. The mixture flows out, q cubic metres an hour. The budgets of what can be counted are

$$S' = p\,a - q\,c \qquad V' = p - q$$

with c = S/V. Now translate into what can be measured. From S = cV the product rule gives S′ = c′V + cV′, so

$$\begin{aligned} c'\,V &= S' - c\,V' \\[4pt] &= p\,a - q\,c - c\,(p - q) \\[4pt] &= p\,(a - c) \end{aligned}$$

and

$$c' = \frac{p}{V}\,(a - c)$$

*The outflow q has dropped out.* It should have been clear from the start: whoever takes a glass out of the pot takes salt and water in the same proportion, and the soup in the pot tastes as before. The concentration is a follower. It runs after the inflow, and its clock is the volume divided by the *inflow*. The outflow matters only indirectly, because it decides how V changes.

This little calculation is the pattern for every change from counting to measuring. Write the budget for what you count, and then let the product rule or the chain rule translate. If you write a law for c directly, you will forget the term cV′ sooner or later.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** If you forget everything else, keep the budget of a short time: *after = before + in − out*. Say what can be counted. Say each stream as a sentence, with the amounts of now. Divide by h and let it shrink. Then ask the five questions, and only after that begin to solve.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The ball in the wardrobe

Against moths some people hang a small white ball into the wardrobe. It does not melt. It goes into the air, bit by bit, and this is what drives the moths away. A new ball weighs 4 grams. After 30 days it weighs 2.

**Asked.** When will it be gone? After another 30 days? Never? And how much is left after 60 days?

**Plan.** We have one sentence about how the ball gets lost: the substance goes off from the surface. Count grams. The stream is proportional to the surface, and the surface follows from the weight, because the ball stays a ball.

**Work.** *Box and clock.* m(t) are the grams after t days. Nothing comes in.

*Words into terms.* The surface of a ball goes with r², its weight with r³. So the loss is

$$m' = -k\,m^{2/3}$$

*A better unknown.* This can be separated. But look at the radius instead. With m = b r³ (b is a fixed number) the chain rule gives m′ = 3b r² r′. The right side is $$-k\,b^{2/3}\,r^2$$. Both sides contain r², it cancels, and there remains

$$r' = -\text{a constant}$$

*The radius falls evenly.* This could have been seen at once: each piece of the surface goes back at the same pace, wherever it is and however large the ball is.

*The constant from the measurement.* Half the weight means that the radius is $$\sqrt[3]{0.5} = 0.7937$$ of the first one. So in 30 days the ball has lost 0.2063 of its radius. It has lost all of it after 30/0.2063 = 145 days.

*After 60 days* the radius is 1 − 0.4126 = 0.5874 of the first one, and the weight 4 · 0.5874³ = 0.81 grams.

**Close.** Let us hold two other stories against it. If it lost the same amount every day, it would be gone after 60 days. If each grain left with the same chance, it would have a half-life of 30 days: 1 gram after 60 days, and never quite nothing.

{% include figure.html name="wo-ball" caption="Three stories that agree after 30 days: the same loss every day, a loss through the surface, and each grain with the same chance. One more weighing after 60 days tells them apart." %}

All three agree with the two weighings that we have. So *two measurements do not choose between laws, they only fix one constant*. The surface story has a good reason on its side. Still, weigh a third time. After 60 days the three laws say 0, 0.81 and 1 gram. A kitchen scale that shows whole grams would call the last two the same. After 90 days they say 0.22 and 0.50, and it is easier.

What have we left out? In a closed wardrobe the air fills up with the vapour, and then the ball loses less and less. So it lasts longer in a wardrobe that is seldom opened. And even in a large room, if the air is quite still, the vapour has to creep away by diffusion (lesson 15.10). That stream goes with the radius of the ball and not with its surface. Then r² falls evenly and not r, and the ball would be gone after 81 days: a fourth story through the same two weighings. The surface law comes closer to the truth when the air moves.

### Example 2: Your move. The office that drowns in its own delay

A town office handles building permits. 40 new applications a week come in. The people there can finish the work of 60 a week. At this moment 420 lie on the shelves.

"No need to worry," says the head of the office. "We can do 60 and only 40 come in. In 21 weeks the shelves are empty." But a clerk has noticed something else. Every old file makes work while it waits: the applicants call, papers get out of date and must be checked again. For every 100 files on the shelves that comes to the work of 5 new ones each week.

- (a) Name the unknown and write the law.
- (b) Draw both streams over the amount. Where is the state of rest, and which way does the amount go on each side of it?
- (c) What becomes of the 420? What would have become of 380?
- (d) The town can send help, enough for 20 more applications a week. How long must the help stay at least, if it comes now? And if it comes in a year?

<details class="check" markdown="1">
<summary>Part (a): the law</summary>

Let x(t) be the work on the shelves after t weeks, counted in applications. Three sentences, three terms:

- "40 a week come in": 40.
- "Every 100 files make the work of 5 new ones each week": 0.05 x.
- "They can finish 60 a week": −60, as long as there is something to do.

**Answer:** x′ = 40 + 0.05 x − 60 = 0.05 x − 20, for x > 0. The clock is 20 weeks.

</details>

<details class="check" markdown="1">
<summary>Part (b): the watershed</summary>

What goes out is a flat line at 60. What comes in is a rising line, 40 + 0.05 x. They cross where 0.05 x = 20.

Left of the crossing more goes out than comes in, and the pile shrinks. Right of it more comes in, and the pile grows. The arrows point *away* from the crossing.

{% include figure.html name="wo-pile" caption="Work in (solid) and work done (dashed) over the pile. The amount runs away from the crossing at 400." %}

**Answer:** x = 400 is a state of rest, but nobody stays there. It is a watershed.

</details>

<details class="check" markdown="1">
<summary>Part (c): 420 and 380</summary>

The law is linear. The distance from 400 grows like $$e^{0.05t}$$:

$$x = 400 + (x_0 - 400)\,e^{0.05t}$$

With 420 the pile is 400 + 20 · 13.46 = 669 after 52 weeks, and it grows faster and faster. With 380 it is empty when 20 $$e^{0.05t}$$ = 400, that is after 20 ln 20 = 60 weeks. (And not after 19, as the head of the office would say.)

**Answer:** 420 grows without end, 669 after a year. 380 would have been gone after 60 weeks. The two differ by the applications of one week.

</details>

<details class="check" markdown="1">
<summary>Part (d): help now, or in a year</summary>

With help the office can finish 80 a week: x′ = 0.05 x − 40, and the watershed lies at 800. The help must stay until the pile is below 400. After that the office can do it alone.

*Now.* x = 800 − 380 $$e^{0.05t}$$ is 400 when $$e^{0.05t}$$ = 400/380. This is t = 20 ln 1.0526 = 1.03 weeks.

*In a year.* From 669: x = 800 − 131 $$e^{0.05t}$$ is 400 when $$e^{0.05t}$$ = 400/131 = 3.05, and t = 22.3 weeks.

At exactly 400 the office stands on a knife's edge, and one bad week would push it back. So one stays longer. After five weeks of help the pile is down to 312, and the office empties it alone in 30 more.

**Answer:** Now a little more than one week, in a year 22 weeks.

</details>

Every sentence of the head of the office was right, and still the conclusion was wrong. The missing sentence was *the pile itself makes work*. It is worth looking for this sentence wherever something waits: sick people who get worse in the queue, a machine whose repair is put off, a computer that is slow, so that everybody presses the button a second time.

### Example 3: Off the usual path. The wagon that loses sand

An open railway wagon weighs 20 tonnes and carries 40 tonnes of sand. It rolls on a level track with 3 metres a second, without an engine and almost without friction. Through a crack in the floor sand runs out, 2 tonnes a minute.

**Asked.** How fast is it after 10 minutes?

**The wrong turn.** No force acts along the track. So the momentum, mass times speed, stays the same. At the start it is 60 · 3 = 180. After 10 minutes the wagon weighs 40 tonnes, so its speed must be 180/40 = 4.5 metres a second. The wagon gets faster and faster while it empties itself.

**What went wrong.** Hold the energy against it. At the start it is ½ · 60 · 3² = 270, in kilojoules. At the end it would be ½ · 40 · 4.5² = 405 for the wagon alone. Nobody has pushed. Where should it come from?

The budget is the mistake. The box is the wagon with what is in it at the moment. The momentum in this box can change in two ways: a force acts, *or something crosses the border and takes momentum with it*. The sand that falls out has the speed of the wagon at the moment when it leaves. It takes its share with it.

**How to notice.** Whenever the mass in the box changes, go once round the border and ask of everything that crosses it: *what does it carry?* A stream of sand carries kilograms, and it carries momentum too. If the budget has a stream of kilograms but none of momentum, a term is missing. And if a thing speeds up by itself, look for the one who pushes.

**The right way.** Let M be the mass in the box and v its speed. In the short time h the mass −M′h leaves, and each kilogram of it carries v. The budget of the momentum is

$$(Mv)' = \underbrace{M'\,v}_{\text{goes out with the sand}}$$

By the product rule the left side is M′v + Mv′. The term M′v stands on both sides, and Mv′ = 0 remains. *The speed does not change.* It stays at 3 metres a second.

Now the other way round. An empty wagon of 20 tonnes rolls with 3 metres a second, and it begins to rain into it, half a tonne a minute. The rain falls straight down. So it brings kilograms, but no momentum along the track. The budget is (Mv)′ = 0, and this time the naive rule is right:

$$v = \frac{3 \cdot 20}{20 + 0.5\,t}$$

After 20 minutes it is 60/30 = 2 metres a second.

What if somebody opens a tap in the floor, so that as much rain runs out as comes in? Then M stays at 20. Rain brings nothing, but what runs out takes 0.5 v a minute with it. So 20 v′ = −0.5 v, and $$v = 3\,e^{-t/40}$$. After 20 minutes it is 1.82. *The wagon with the open tap is slower.* It has to bring every drop of rain up to its own speed, and then it gives it away.

{% include figure.html name="wo-wagon" caption="Three wagons that start with 3 metres a second: one loses sand, one collects rain, and one collects rain and lets it run out again." %}

**Close.** Check the extremes. If the sand did not fall but were thrown out backwards, it would carry less than v, and the wagon would get faster. This is a rocket, and the formula of lesson 4.5 comes from the same budget. The box, the border, and what each stream carries: with these three questions you can write the law for all of them.

## What people get wrong

**1. They write the law for the gauge and not for what flows.** A concentration, a temperature or a pressure cannot go in or out. The law looks harmless and has a term too few as soon as the volume changes. *How to notice:* ask "how many kilograms of it cross the border in an hour?" If the question makes no sense, you have the wrong unknown.

**2. They mix the units of the clock.** Three litres a *minute* come in and a fifth of the tank *per hour* goes out. The law x′ = 3 − x/5 looks fine and is wrong by a factor of 60. *How to notice:* write the unit under every term once. It takes ten seconds.

**3. They forget that kx tells a story of its own.** The term claims that everybody leaves with the same chance, no matter how long they have been there. People, loaves and files have a history. *How to notice:* ask what is the most frequent length of a stay. If the honest answer is "about the mean", then kx is the wrong story for the way, even if it is right for the state of rest.

**4. They turn the sign round where a difference stands.** k(a − x) or k(x − a)? Both look the same in a hurry. *How to notice:* put in one number. If the tea has 80 degrees and the room 20, T′ must be negative.

**5. They fit a constant to one measurement and call the law confirmed.** With one free constant, every law passes through one point. *How to notice:* count the constants and count the measurements. Only the measurements that are left over test anything.

**6. They let the solution run through the fence.** The pile of work becomes −30, the tank gives air for ever. *How to notice:* after solving, go back to the words and read each sentence with the numbers of the end. "They finish 60 a week" is no longer true when nothing is left to do.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** *Five sentences.* Write the law for each story. Say what the unknown counts, and in which unit the time runs.

- (a) A pond gets 50 new fish a week. Each week a tenth of the fish in it are caught.
- (b) A savings account gives 3 per cent a year. Each month 200 euros are taken out.
- (c) A patch of ivy on a wall grows along its edge and keeps its form.
- (d) Dust settles on an air filter. The thicker the layer, the less air gets through, and the dust comes with the air.
- (e) A phone is charged. Up to 80 per cent the battery gains one per cent a minute. From there on the current goes with what is still missing. The current does not jump.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) x fish, t in weeks: x′ = 50 − x/10. Rest is at 500.

(b) y euros. The two sentences have different clocks, a year and a month, so choose one. In years: y′ = 0.03 y − 2,400. Rest is at 80,000 euros, and it is a watershed: whoever has less will have nothing one day.

(c) A square centimetres. A patch that keeps its form has an edge that goes with the root of its area: A′ = k√A. So √A grows evenly, by k/2 per day, and with it the width.

(d) d millimetres of dust. "The thicker, the less" is not yet a law. The simplest reading: the air has to get through the filter and through the dust, and the two resistances add. With the fan always pushing alike, the stream is proportional to 1/(r₀ + r d). So d′ = k/(r₀ + r d).

(e) x per cent, t in minutes: x′ = 1 as long as x < 80, and after that x′ = k(100 − x). No jump at 80 means 20k = 1, so k = 1/20. The last 20 per cent run after the 100 with a clock of 20 minutes.

**Check.** Say each term aloud again. In (b), "y′ = 0.03 y − 200" would say: 200 euros a *year*. That is a different customer.

**Answer:** (a) x′ = 50 − x/10. (b) y′ = 0.03y − 2,400 in years. (c) A′ = k√A. (d) d′ = k/(r₀ + r d). (e) x′ = 1 up to 80, then (100 − x)/20.

</details>

**2.** *Five laws, five mistakes.* Each of these laws is wrong. Which of the five questions catches it? Repair it.

- (a) Three litres a minute run into a tank, and each hour a fifth of what is in it runs out: V′ = 3 − V/5.
- (b) A cup of tea cools in a room of 20 degrees: T′ = 0.1 (T − 20).
- (c) "The hole lets 2.7 kilograms of air out per hour", so for the station m′ = −2.7.
- (d) Deer grow by a fifth of their number a year, and 100 a year are shot: N′ = 0.2 N − 100. At the start there are 400. How many are there after 10 years?
- (e) A tree grows by 6 per cent of its height each year: h′ = 0.06 h. It is 2 metres high now.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *Units.* The first term is in litres a minute, the second in litres an hour. Right: V′ = 180 − V/5, in hours. Rest is at 900 litres and not at 15.

(b) *Sign.* With T = 80 it gives +6. The tea would get hotter. Right: T′ = 0.1 (20 − T).

(c) *Extremes.* With an empty station it would still lose 2.7 kilograms an hour. Right: m′ = −m/442. Note that the fifth question does not help here. At the start both laws give the same loss. *A test that is passed proves nothing, only a test that is failed does.*

(d) *Rest.* It is at 500, and it is a watershed. The start lies below it, so the number falls, and it runs through the *fence* of Step 10: N = 500 − 100 $$e^{0.2t}$$. This is 0 after 5 ln 5 = 8 years. After 10 years the formula says −239. The law ends when there are no deer left. Right: N′ = 0.2 N − 100 as long as N > 0, and 0 afterwards.

(e) *Extremes, or a measured number.* After 60 years it would be 2 · $$e^{3.6}$$ = 73 metres high, after 100 years 807. There is a sentence missing that says why trees end. For example h′ = 0.06 h (1 − h/30).

**Check.** 5 ln 5 = 5 · 1.6094 = 8.05. And at (d): 500 − 100 · $$e^2$$ = 500 − 739 = −239.

**Answer:** (a) units, 180 − V/5. (b) sign, 0.1(20 − T). (c) extremes, −m/442. (d) rest, a watershed at 500, and the fence: no deer after 8 years. (e) extremes, it needs a ceiling.

</details>

**3.** *The rope again.* The friction between rope and iron is μ = 0.3, and the ship pulls with 40,000 newtons.

- (a) How many whole turns do you need to hold it with 200 newtons?
- (b) It rains, and μ falls to 0.2. What must the hand hold now with three turns?
- (c) Now the rope is to be pulled *in*, against the ship, over the same post that does not turn, with three turns and μ = 0.3. What pull does the hand need?
- (d) So why do the winches in a harbour have a drum that turns?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The factor must be 40,000/200 = 200. $$e^{0.3\varphi} = 200$$ gives φ = 5.298/0.3 = 17.66, and that is 17.66/6.283 = 2.81 turns. So three.

(b) Three turns are 6π = 18.85. The factor is $$e^{3.770}$$ = 43.4, and the hand must hold 40,000/43.4 = 922 newtons. A third less friction, and the pull is more than six times the 140 from before. An exponential reacts strongly to its exponent.

(c) Friction works against the motion, whichever way it goes. When the rope slips towards the ship, friction helps the hand. When the hand pulls it in, friction helps the ship. So the hand has the *larger* end: 40,000 · 286 = 11 million newtons. No rope can stand this.

(d) If the drum turns with the rope, the rope does not slip on it. Then friction works for the hand again. The motor turns the drum, and the hand only keeps the rope tight.

**Check.** The sign in the law depends on the story: "the post takes over μTh" is true when the rope wants to slip towards the ship. Between 140 and 11 million newtons nothing moves at all. The formula gives the two borders, not the pull that is really there.

**Answer:** (a) 3 turns. (b) 922 newtons. (c) 40,000 · 286, about 11 million newtons. (d) So that friction helps instead of hindering.

</details>

**4.** *Back into words.* A paper gives only the law. Tell a story that fits it, one sentence for each term.

- (a) x′ = 30 − 0.2 x
- (b) x′ = 0.3 x (1 − x/500) − 30
- (c) u′ = a − bu − cuv, v′ = cuv − dv
- (d) x′ = −5√x, x(0) = 100. When is it over?
- (e) For (b): where are the states of rest, and what happens to a stock of 120?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) "30 come in per day, steadily. Each one leaves with the chance of one fifth a day." They stay five days on average.

(b) "They multiply by 30 per cent a year as long as there is room, and there is room for 500. Each year 30 are taken away, however many there are."

(c) "u gets a steady supply. Each u gets lost with the chance b. When a u meets a v, it becomes a v. Each v disappears with the chance d." These may be healthy and infected cells, or nutrient and algae, or people who have not yet heard a story and people who tell it.

(d) "A patch gets smaller along its edge." The root falls evenly: (√x)′ = −5/2. From 10 it needs 4 units of time.

(e) 0.3 x − 0.0006 x² = 30, or x² − 500x + 50,000 = 0. So x = 250 ± √12,500 = 250 ± 111.8, which is 138 and 362. The upper one is steady, the lower one is a watershed. With 120 more are taken than grow back: 120 · 0.3 · 0.76 = 27.4 against 30. The stock dies out.

**Check.** In (c) the term cuv stands twice, once with minus and once with plus. What leaves one box comes into the other. When you read a system, look for these pairs. They tell you how the boxes are connected.

**Answer:** (a) to (c) as above. (d) After 4. (e) 138 (watershed) and 362 (steady); 120 dies out.

</details>

**5.** *Thinner and thinner.* A barrel holds 100 litres of syrup water with 120 grams of sugar in each litre. Five litres of water a minute run in, and three litres of the mixture run out.

- (a) Write the budgets for the sugar and for the water, and translate them into a law for the concentration c.
- (b) Solve it. What is c when 200 litres are in the barrel?
- (c) How much sugar has run out by then?
- (d) Somebody writes c′ = (5 · 0 − 3c)/V, "in minus out". For which quantity would this be a budget, and by how much is c wrong at 200 litres?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) S′ = −3c and V′ = 2, so V = 100 + 2t. In S = cV the product rule gives c′V + 2c = −3c, so

$$c' = -\frac{5c}{100 + 2t}$$

The 5 is the inflow. The outflow has dropped out.

(b) c′/c = −5/(100 + 2t), and so ln c = −(5/2) ln(100 + 2t) + C. With the start: $$c = 120\,(100/V)^{5/2}$$. With V = 200 this is 120/$$2^{2.5}$$ = 120/5.657 = 21.2 grams a litre.

(c) There were 12,000 grams. Now there are 21.2 · 200 = 4,240. So 7,760 grams have run out.

(d) 5 · 0 − 3c is the budget of the *sugar*, S′. Dividing by V does not make a law for c out of it, because V changes. The wrong law gives $$c = 120\,(100/V)^{3/2}$$ = 42.4. That is twice as much.

**Check.** If nothing ran out, the concentration at 200 litres would be 60, plain thinning. With the outflow it must be less, because sugar has gone. 21.2 is less than 60, good. The 42.4 is too, so this test does not catch the mistake. But 42.4 grams in each of 200 litres are 8,480 grams. Then only 3,520 have run out, in 50 minutes with 3 litres each, 150 litres. That is a mean of 23 grams a litre, although the barrel never had less than 42. Impossible.

**Answer:** (a) c′ = −5c/(100 + 2t). (b) $$120\,(100/V)^{5/2}$$, 21.2 grams a litre. (c) 7,760 grams. (d) For the sugar; it gives 42.4, twice too much.

</details>

### In the wild

**6.** *The gas that somebody made in secret.* CFC-11 was used in refrigerators and foams until people understood that it destroys the ozone layer. Since 2010 nobody in the world was allowed to make it. In the air it has a life of about 57 years. Its share in the air is measured in ppt (parts in a million million), and one ppt means about 23 thousand tonnes in the whole atmosphere. Stephen Montzka and others published these numbers in *Nature* in 2018: from 2002 to 2012 the share fell by 2.1 ppt a year, steadily. From 2015 to 2017 it fell by only 1.0 ppt a year. In the middle of the first time it stood at about 247 ppt, in the second at about 230.

- (a) Write the law for the share x, with an unknown emission E(t).
- (b) How fast should x fall in 2016 if nobody emitted anything?
- (c) Use the law backwards. What was the emission in the two periods, in thousand tonnes a year?
- (d) Old foams still leak, and so an emission alone proves nothing. What is it in the numbers that made the authors suspect new production?
- (e) Some say that the life is 52 years and not 57. Does this overturn the result?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** One box, the atmosphere, with one stream in and one out. But this time the solution is known, it was measured. What we look for is a *term of the law*.

(a) x′ = E − x/57. The second term says that each molecule is destroyed with the same chance in each year. For a gas that is well mixed this is a good story.

(b) Without emission x′ = −230/57 = −4.0 ppt a year. Only a quarter of this was measured.

(c) E = x′ + x/57.

- 2002 to 2012: −2.1 + 247/57 = −2.1 + 4.33 = 2.23 ppt a year, or 51 thousand tonnes.
- 2015 to 2017: −1.0 + 4.04 = 3.04 ppt a year, or 70 thousand tonnes.

(d) Foams that were made before 2010 can only get emptier. Left alone, their leak becomes *smaller* from year to year. A leak that grows by more than a third within a few years has a new source, or somebody must be breaking up old foams at a pace that nobody had seen. (The authors looked at other explanations too, such as a change of the winds that carry the gas up. These could explain a part, but not all.)

(e) With 52 years: −2.1 + 4.75 = 2.65, or 61, and −1.0 + 4.42 = 3.42, or 79 thousand tonnes. Both are higher. The *increase* is 17.8 instead of 18.4. The life is uncertain, but it is the same for both periods, and so it nearly drops out of the difference.

**Check.** The paper, with a finer model of several boxes, finds 54 ± 3 and 67 ± 3 thousand tonnes, an increase of 13 ± 5. Our one box gives the right size and exaggerates the increase. A year later another group found where a large part came from, in the east of China. After that the share in the air began to fall faster again.

**Answer:** (a) x′ = E − x/57. (b) By 4.0 ppt a year. (c) About 51 and 70 thousand tonnes a year. (d) The leak of old foams should shrink, and this one grew. (e) No, the increase stays nearly the same.

</details>

**7.** *The morning after.* Somebody comes home from a party at midnight with 1.2 grams of alcohol per kilogram of blood. The liver breaks alcohol down, but it has only a certain number of enzymes for it, and as long as there is enough alcohol all of them are busy. So the level falls by about 0.15 an hour, no matter how high it is. The person has to drive at 7 in the morning.

- (a) Write the law. What is the level at 7?
- (b) A friend knows that caffeine has a half-life and says: "After an hour it was 1.05. So an eighth goes every hour." What does the friend expect for 7 o'clock, and for 9 o'clock?
- (c) At very low levels the enzymes are no longer all busy, and there the loss goes with the amount. Write one law that does both, so that the loss is 0.15 for large x and half of it at x = 0.05.
- (d) With this law, how much later is the level 0.02 than with the first one? (It can be separated.)
- (e) Three glasses instead of six: is the time to zero half as long under the first law, and under the friend's?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Not more than c gets through" and "all are busy" is a ceiling, a stream that does not grow with the amount.

(a) x′ = −0.15 for x > 0. At 7 it is 1.2 − 1.05 = 0.15. (People differ. From about 0.10 to 0.20 an hour is common, so at 7 it can be anything between 0 and 0.5. Nobody can say from a formula that they are fit to drive.)

(b) The friend multiplies by 0.875 every hour. At 7: 1.2 · 0.875⁷ = 0.47. At 9: 0.36. In truth it is 0 at 8 o'clock. Here the wrong law errs to the careful side. But let somebody count *back*: whoever has 0.5 at 7 in the morning had 0.5 + 1.05 = 1.55 at midnight, and the friend would say 0.5/0.393 = 1.27.

(c) x′ = −0.15 · x/(0.05 + x). For large x the fraction is nearly 1. At x = 0.05 it is ½.

(d) Separate: (0.05/x + 1) x′ = −0.15. Integrated: 0.05 ln x + x falls by 0.15 an hour. From 1.2 down to 0.02:

$$\begin{aligned} 0.05\,\ln\frac{1.2}{0.02} + 1.18 &= 0.205 + 1.18 \\[4pt] &= 1.385 \end{aligned}$$

This takes 1.385/0.15 = 9.2 hours. The first law needs 1.18/0.15 = 7.9 hours. So 1.4 hours later.

(e) Under the first law yes: half the amount, half the time. Under the friend's law there is no time to zero. Down to a fixed small level, half the amount saves always the same time, one half-life (5.2 hours).

**Check.** In (d) the extra time is 0.05 · ln 60/0.15 = 1.36 hours. It belongs to the logarithm, that is, to the tail where the enzymes wait for work.

**Answer:** (a) x′ = −0.15; 0.15 at 7. (b) 0.47 and 0.36. (c) x′ = −0.15x/(0.05 + x). (d) 1.4 hours later. (e) Yes under the first, no under the friend's.

</details>

**8.** *At the bottom of the ski lift.* The lift takes 900 people an hour. It opens at 8. After t hours people arrive at a rate of a(t) = 300 t (4 − t) an hour, until 12 o'clock.

- (a) When do most people arrive per hour? When does a queue begin?
- (b) Write the law for the number x in the queue. Mind the fence.
- (c) When is the queue longest, and how long is it?
- (d) When is it gone?
- (e) How long does the person wait who joins it at its longest? What would you tell somebody who wants to come "after the rush at 10"?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The box is the queue. In: a(t). Out: "not more than 900 get through".

(a) a is largest at t = 2, at 10 o'clock, with 1,200 an hour. The queue begins when a reaches 900: t(4 − t) = 3, so t = 1, at 9 o'clock.

(b) x′ = a(t) − 900 as long as somebody stands there or a > 900. Otherwise x = 0, and the lift takes everybody who comes.

(c) x′ = 0 when a(t) = 900 again, at t = 3. So the queue is longest at 11 o'clock, *an hour after the rush*. With a − 900 = −300 (t − 1)(t − 3):

$$\begin{aligned} x(3) &= \int_1^3 -300\,(t-1)(t-3)\,dt \\[4pt] &= 300\cdot\frac{2^3}{6} = 400 \end{aligned}$$

(d) From t = 1 on, x = ∫(a − 900). This is 0 again when the area below the 900 is as large as the area above it. The antiderivative of −300(t − 1)(t − 3) that is 0 at t = 1 is 100 (t − 1)²(4 − t). It is 0 at t = 4. So the queue is gone at 12, when nobody comes any more.

(e) 400 people at 900 an hour: 27 minutes. Coming at 10 one finds 200 people in front, 13 minutes. Coming at 11, when only 900 an hour arrive as at 9, one waits longest. "After the rush" is the worst time. Come before 9, or towards 12.

**Check.** Differentiate 100 (t − 1)²(4 − t): 100 [2(t − 1)(4 − t) − (t − 1)²] = 100 (t − 1)(9 − 3t) = −300 (t − 1)(t − 3). Good. At t = 3: 100 · 4 · 1 = 400.

{% include figure.html name="wo-lift" caption="Above: people who arrive per hour, and the 900 that the lift can take. Below: the queue. It grows as long as the curve is above the line, so it is longest where they cross for the second time." %}

**Answer:** (a) At 10; at 9. (b) x′ = a(t) − 900 while x > 0 or a > 900. (c) At 11, 400 people. (d) At 12. (e) 27 minutes; "after the rush" is the worst time.

</details>

**9.** *The rope in the mine.* In a deep mine a steel rope holds a cage of 10 tonnes, 3,000 metres below the wheel. Steel weighs 7,850 kilograms per cubic metre, and it should not carry more than 300 newtons per square millimetre. Take g = 9.81.

- (a) How long can a rope be that carries nothing but itself, if it has the same thickness everywhere?
- (b) How thick must a rope of the same thickness be for this mine, and what does it weigh?
- (c) A better rope is just as thick everywhere as it has to be. Write the law for its area A(z), where z is the height above the cage.
- (d) Solve it. How thick is it at the bottom and at the top, and what does it weigh?
- (e) Why does the first rope fail at a certain depth, and the second one never? What stops the second one in practice?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Nothing changes with time. The clock is the height z, and the budget is one of forces on a short piece.

(a) At the top it carries ρALg, and the stress is ρLg. So L = 300,000,000/(7,850 · 9.81) = 3,896 metres, whatever the thickness.

(b) At the top: 300,000,000 A = (10,000 + 7,850 · 3,000 A) · 9.81. This gives A · (300,000,000 − 231,000,000) = 98,100, so A = 0.001422 square metres, or 14.2 square centimetres. The rope weighs 7,850 · 3,000 · 0.001422 = 33,500 kilograms. It carries 10 tonnes and mostly itself.

(c) The piece from z to z + h weighs ρAhg. So the pull at its upper end is larger by this much. Pull is stress times area, and the stress is to be s = 300 everywhere: s A(z + h) = s A(z) + ρgA h. So

$$A' = \frac{\rho g}{s}\,A = \frac{A}{3896\ \text{m}}$$

(d) At the bottom only the cage hangs: A = 98,100/300,000,000 = 3.27 square centimetres. Upwards it grows by the factor $$e^{3000/3896}$$ = 2.16, to 7.06. The pull at the top carries everything: (7.06 − 3.27) · 0.0001 · 300,000,000/9.81 = 11,600 kilograms of rope. *A third of the weight of the first one.*

(e) The first rope is as thick at the bottom as at the top, where it is not needed, and the top has to carry this steel. At 3,896 metres nothing is left for a load. The second one works at every depth, but its thickness grows exponentially, a factor of e for every 3,896 metres. At ten times 3,896 metres the top would be 22,000 times as thick as the bottom.

**Check.** The factor in (d) can be had from the weights as well: the total 10,000 + 11,600 = 21,600 kilograms, against 10,000 at the bottom, is 2.16.

**Answer:** (a) 3,896 metres. (b) 14.2 square centimetres, 33.5 tonnes. (c) A′ = A/3,896. (d) 3.27 and 7.06 square centimetres, 11.6 tonnes. (e) A longer rope only gets thicker, but exponentially.

</details>

**10.** *One biscuit a day.* A well-known rule says that 7,700 kilocalories are one kilogram of body weight. Somebody whose weight has been steady for years starts to eat one small biscuit more a day, 50 kilocalories.

- (a) What does the rule say about the weight after 10 years?
- (b) What sentence is missing? A body that weighs a kilogram more also uses more, about 24 kilocalories a day for each kilogram. Write the law for the extra weight w.
- (c) Where does it end, what is the clock, and what is the extra weight after one year and after 10?
- (d) Researchers around Kevin Hall gave this rule of thumb in 2011: half of the change comes in about one year and 95 per cent in about three years. Does this fit a simple follower?
- (e) What does the law say to somebody who eats less for two months and then goes back to the old way?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The rule knows an inflow only. A stock that has always been steady must have an outflow that goes with it.

(a) 50 · 3,650/7,700 = 23.7 kilograms. It is the kind of number that is printed in magazines.

(b) Count kilocalories stored in the body, 7,700 w. In come 50 a day more, and out go 24 w more:

$$7700\,w' = 50 - 24\,w$$

(c) Rest at 50/24 = 2.1 kilograms. The clock is 7,700/24 = 321 days. After one year w = 2.08 (1 − $$e^{-365/321}$$) = 2.08 · 0.679 = 1.4 kilograms, after 10 years 2.1. *Less than a tenth of what the rule says.* In the first weeks the rule is right, for then there is no extra weight that uses anything.

(d) For a follower, half in one year means three quarters in two years and seven eighths in three: 87.5 per cent, not 95. So the two halves of the sentence do not fit one follower exactly. Our clock of 321 days fits the second half: after three years 97 per cent are done. But it is half way after 321 · 0.693 = 222 days already, and half in *one year* would need a clock of 365/0.693 = 527 days. Would it help to say that fat and muscle have clocks of their own? No. Of two followers side by side one is slow, and that makes the last part longer and not shorter. The numbers are rounded, for people who have no calculator at hand. As a rule of thumb it is good, as a law it is not.

(e) The weight is a follower of what is eaten, with a clock of about a year. After two months it has gone 17 per cent of the way, 1 − $$e^{-61/321}$$. Then the goal jumps back, and the weight follows it back with the same clock. Nothing is wrong with the person. This is how a follower behaves.

**Check.** At the start w′ = 50/7,700 = 0.0065 kilograms a day, 2.4 in a year. This is the rule, and it is the tangent of the true curve at t = 0.

**Answer:** (a) 23.7 kilograms. (b) 7,700 w′ = 50 − 24 w. (c) At 2.1 kilograms, clock 321 days, 1.4 and 2.1. (d) Not exactly, a follower would be at 87.5 per cent. (e) It goes back with the same clock.

</details>

### Stretch

**11.** *A drop that collects mist.* A very small drop falls through a cloud. It sweeps up all the mist that lies in its way, and stays round. The mist hangs still. Leave out the friction of the air.

- (a) Write the budget for the mass of the drop, and translate it into a law for its radius r.
- (b) Write the budget of the momentum, with gravity.
- (c) Suppose that the drop falls with a constant acceleration a, from almost no size and no speed. How does the mass grow with time?
- (d) Find a. Where has the rest of g gone?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) In the short time h the drop with the cross-section πr² falls through a cylinder of the volume πr² v h, and takes the mist in it. So M′ = m₀ π r² v, with m₀ kilograms of mist per cubic metre. With M = (4/3)π ρ r³ we have M′ = 4πρ r² r′. The r² cancels, and

$$r' = k\,v \qquad\text{with}\qquad k = \frac{m_0}{4\rho}$$

(b) The mist brings mass, but no momentum, for it hangs still. Gravity gives Mg. So (Mv)′ = Mg. (Compare the wagon in the rain.)

(c) With v = at and r(0) = 0 the radius is r = k a t²/2. The mass goes with r³, so M = C t⁶.

(d) Put it into (b): (C t⁶ · a t)′ = 7 C a t⁶, and this must be C t⁶ g. So

$$a = \frac g7$$

It fits for all t at once, so the guess was right. The drop falls with a seventh of g, whatever the density of the mist is. Gravity has to do two things: make the drop faster, and bring all the new mist from rest up to the speed of the drop. In M v′ + M′v = Mg the first takes a = g/7 and the second 6g/7.

**Check.** M′v/M = (6/t) · at = 6a. And 6a + a = 7a = g. Good.

**Answer:** (a) r′ = kv. (b) (Mv)′ = Mg. (c) M grows like t⁶. (d) a = g/7; the rest goes into the mist that has to be set in motion.

</details>

**12.** *The duck and the bread.* On the bank of a river somebody holds out bread. Exactly opposite, D = 60 metres away, a duck sees it. It swims with v = 1 metre a second through the water, and at every moment it looks straight at the bread. The current takes it downstream with w. Put the bread at the origin, x across the river and y downstream. The duck starts at (60, 0). Let r be its distance from the bread.

- (a) Write the two laws for x and y.
- (b) Show that r′ = −v + wy/r, and that the quantity v r + w y falls evenly.
- (c) When does the duck reach the bread if w = ½?
- (d) What happens if the current is as fast as the duck?
- (e) A sailor would do it differently. How, and how long would the sailor need?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) "It always looks straight at the bread": the direction from (x, y) to the origin is (−x/r, −y/r). The current adds w to y:

$$x' = -\frac{v\,x}{r} \qquad y' = w - \frac{v\,y}{r}$$

(b) From r² = x² + y² we get r r′ = xx′ + yy′ = −v (x² + y²)/r + wy = −v r + wy. Divide by r. Then

$$\begin{aligned} (v\,r + w\,y)' &= -v^2 + \frac{v\,w\,y}{r} + w^2 - \frac{v\,w\,y}{r} \\[4pt] &= -(v^2 - w^2) \end{aligned}$$

(c) At the start it is v D = 60, at the bread it is 0. And it is 0 *only* there: y is never below −r, so v r + w y is at least (v − w) r, and with w < v this is positive as long as r is. It falls by 1 − ¼ = 0.75 a second. So the duck needs 60/0.75 = 80 seconds. No path had to be calculated.

(d) With v = w it does not change: r + y = 60 for ever. The duck comes nearer and nearer to the bank (x′ is negative as long as x > 0), and there r = y, so 2y = 60. It ends up 30 metres downstream, points at the bread, swims with all its strength and stays where it is. Its path r = 60 − y is a parabola with the bread in its focus. (A path that always aims at its goal is called a **pursuit curve**.)

(e) The sailor aims upstream of the bread, just so that the current is balanced. Then the boat runs straight across, with $$\sqrt{v^2 - w^2} = 0.866$$ metres a second, and needs 69.3 seconds. *Whoever always looks at the goal takes the longer way.*

{% include figure.html name="wo-duck" caption="The way of the duck, seen from above, for a current of a half and for one that is as fast as the duck. The bread is at the left." %}

**Check.** w = 0: v r falls by v² a second, r by v. 60 seconds. Good. And for w > v the quantity v r + w y *grows*. It would be 0 at the bread, so the duck never gets there.

**Answer:** (a) as above. (b) It falls by v² − w² a second. (c) After 80 seconds. (d) It stops 30 metres downstream. (e) Straight across, aiming upstream, 69.3 seconds.

</details>

**13.** *Every kind of stay.* At the ice rink a = 240 people an hour come in from t = 0 on. Let S(s) be the share of them that is still there s hours after they came. S(0) = 1.

- (a) Why is $$x(t) = a\int_0^t S(s)\,ds$$? What are S and x for the two stories of Step 8?
- (b) Show that at the end x = a · L in *every* story, where L is the mean stay.
- (c) For which S does x obey a law of the form x′ = a − kx?
- (d) A trick for the stories in between: people go through *two* rooms one after the other, and leave each of them with the rate 2/L. Write the law, and find S.
- (e) L = 1.5. How many are inside after one hour? Compare with the other two stories. What do you get with very many rooms?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Those who came s hours ago, in a short time ds, were a ds people, and the share S(s) of them is still inside. Add up over all s from 0 to t. *Fixed ticket:* S = 1 up to L and 0 afterwards, so x = at, then aL. *Same chance:* S = $$e^{-s/L}$$, so x = aL(1 − $$e^{-t/L}$$).

(b) At the end $$x = a\int_0^\infty S\,ds$$. And the integral over the share that is still there is the mean stay (lesson 14.6). It does not matter who leaves when. This is why the state of rest does not tell the stories apart.

(c) x′ = a S(t), by the fundamental theorem. Put it into the law: aS = a − kx, and differentiate: aS′ = −k aS. So S′ = −kS and S = $$e^{-ks}$$. *Only the story without memory gives this law.* For all others, x alone does not say what comes next. One would have to know who has been there for how long.

(d) u′ = a − (2/L) u, w′ = (2/L) u − (2/L) w, x = u + w. For one group that comes in at once: the share in the first room is $$e^{-2s/L}$$, in the second (2s/L) $$e^{-2s/L}$$. (Two equal clocks in a row give the factor s, lesson 15.2.) So

$$S = \left(1 + \frac{2s}{L}\right)e^{-2s/L}$$

(e) With 2/L = 4/3 the integral from 0 to 1 is

$$\begin{aligned} \int_0^1\left(1 + \tfrac43 s\right)e^{-4s/3}\,ds &= \tfrac32 - \left(\tfrac32 + 1\right)e^{-4/3} \\[4pt] &= 1.5 - 2.5 \cdot 0.2636 \end{aligned}$$

This is 0.841, and x = 240 · 0.841 = 202. The story of the same chance gives 175, the fixed ticket 240. With more and more rooms, each with the clock L/n, the stays differ less and less from L, and one gets to the fixed ticket. (That is the chain of stations of lesson 15.5 that becomes a pure delay.)

**Check.** Differentiate (3/2 + s) $$e^{-4s/3}$$: it is (1 − 2 − (4/3)s) $$e^{-4s/3}$$ = −(1 + (4/3)s) $$e^{-4s/3}$$. Good.

**Answer:** (a) Count the groups by the time when they came. (b) ∫S is the mean stay. (c) Only for S = $$e^{-ks}$$. (d) S = (1 + 2s/L) $$e^{-2s/L}$$. (e) 202, between 175 and 240; many rooms lead to the fixed ticket.

</details>

## In a paper

Dongyu Qiu and R. Srikant, "Modeling and Performance Analysis of BitTorrent-Like Peer-to-Peer Networks", ACM SIGCOMM 2004.

**The task.** Somebody has a large file, and thousands of people want it. If they all take it from one computer, this computer chokes, and the more people come, the longer each of them waits. BitTorrent cuts the file into some hundred pieces. Whoever has a few of them passes these on while the others are still coming in. So each newcomer brings some help along. Is this enough? Does it get slower when ten times as many people come? What helps more, a faster line or people who stay a little longer after they are done?

There are thousands of computers in such a network, each with its own pieces and its own line. The authors answer with a law of two lines. They call it a **fluid model**, because it treats people like a liquid that flows from box to box.

**The idea.** Two boxes. x(t) are the *downloaders*, who have a part of the file or nothing. y(t) are the *seeds*, who have all of it and only give. The file has the size 1, so every speed is measured in files per minute. And here are the sentences:

- λ new people come in per minute, all of them with nothing.
- A downloader who waits too long gives up. Each one does so with the chance θ per minute.
- Everybody sends with the speed μ. A seed can always be of use. A downloader has only some of the pieces, and so only the share η of this speed is of use.
- Nobody can take in more than c. All downloaders together take at most cx.
- When a download is finished, the downloader is a seed from then on.
- Each seed leaves with the chance γ per minute.

**Count along.** Before you read on, write the two laws. Which sentence is a ceiling? Which term must stand twice?

What is on offer is μ(ηx + y). What can be taken in is cx. The smaller of the two decides, and that many files get finished per minute. Each finished file moves one person from the first box to the second. So the authors have, as their equation (1),

$$\begin{aligned} x' &= \lambda - \theta x - \min\{cx,\ \mu(\eta x + y)\} \\[4pt] y' &= \min\{cx,\ \mu(\eta x + y)\} - \gamma y \end{aligned}$$

Take the numbers of their second experiment. Each computer sends with μ = 0.00125, so alone it would need 800 minutes to give away the whole file once. It takes in with c = 0.002, so at full speed a download lasts 500 minutes. θ = 0.001, γ = 0.005 (seeds stay for 200 minutes on average), η = 1. And let λ = 4 people a minute come.

**Work it.**

- (a) Find the state of rest. Assume that the offer is the smaller one, and test the assumption afterwards.
- (b) How long is somebody a downloader, on average? Use Little's law.
- (c) Now 40 a minute come. What changes?
- (d) People are asked nicely to stay, and seeds now stay for 1,000 minutes: γ = 0.001. What goes wrong with the assumption of (a)? What does this mean in words?
- (e) Suppose that nobody ever gives up, θ = 0, and γ = 0.005 again. What is the time from (b) then?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *Second line:* 0.00125 (x + y) = 0.005 y, so 0.00125 x = 0.00375 y and x = 3y. *Both lines together:* what comes in goes out, 4 = 0.001 x + 0.005 y = 0.008 y. So y = 500 seeds and x = 1,500 downloaders. *The test:* on offer are 0.00125 · 2,000 = 2.5 files a minute. The downloaders could take 0.002 · 1,500 = 3. The offer is smaller, as assumed.

(b) Number inside = inflow times mean stay. So the stay is 1,500/4 = 375 minutes.

(c) Every term of both lines goes with x, y or λ. If all three are ten times as large, every term is ten times as large, and the zeros stay zeros. So there are 15,000 downloaders and 5,000 seeds, and the stay is again 375 minutes.

(d) 0.00125 (x + y) = 0.001 y would mean 0.00125 x = −0.00025 y. This is impossible for positive numbers. So the other side is the smaller one: 0.002 x = 0.001 y, y = 2x, and 4 = 0.003 x gives 1,333 downloaders and 2,667 seeds. The stay is 333 minutes. In words: during its 1,000 minutes a seed sends 1,000 · 0.00125 = 1.25 files. *Each seed makes more than one new seed before it leaves.* There is more on offer than anybody can take, and now only a faster line would help.

(e) x = 3y as in (a), and 4 = 0.005 y. So y = 800, x = 2,400, and the stay is 600 minutes. Without anybody who gives up it is *longer*. Keep this in mind.

**Answer:** (a) 1,500 downloaders, 500 seeds. (b) 375 minutes. (c) Ten times as many of both, the same time. (d) It would need a negative number; each seed makes 1.25 new ones, and the lines are the neck. (e) 600 minutes.

</details>

{% include figure.html name="wo-files" caption="The map for the numbers of (a), from three starts. Below the dashed line the offer is the neck, above it the lines of the downloaders are. All ways lead to 1,500 downloaders and 500 seeds." %}

**What came out.** For the general law the authors find the mean time

$$T = \frac{1}{\theta + \beta}$$

where 1/β is the larger one of the two numbers 1/c and (1/η)(1/μ − 1/γ). For our numbers: 1/β = 800 − 200 = 600, and T = 1/(0.001 + 0.001667) = 375. From this one line they read: "The average downloading time T is not related to λ, the request arrival rate. Hence, the BitTorrent P2P system scales very well." And about the faster lines: once c is large enough, "increasing c further will not decrease T".

They let a computer play the network, person by person and with chance, for λ from 0.04 to 40. The law fits well for many people and still roughly for few. Then they put a file of about 530 megabytes into the real network and read the numbers off the server that keeps the list. From minute 1,300 on they estimate λ = 0.03, θ = 0.001, γ = 0.0044 and μ = 0.0013. With η = 1 the formulas give 10.5 downloaders and 4.4 seeds at rest. (Try it.)

**Read closely.** Three things.

First, *who has proved that it scales?* Look again at (c). The time could not depend on λ, because every sentence of the story speaks of "each one". Multiply all the people by ten, and everything is ten times as large. So the independence is not a discovery that comes out of the law. It was put in with the sentence "the share η of it is of use, however many there are". Compare a single server that can send C files a minute in all. Its sentence is a ceiling, min(cx, C), and it does not grow with the number of people. There the time does depend on λ. So the real evidence is somewhere else: in the argument of the paper that η is close to 1 when there are hundreds of pieces, and in the measured network. The law itself says: *if* each newcomer brings as much as they take, it scales.

Second, *who gives up makes the average better*. The authors discuss what η, γ and c do to T. They do not mention θ. By their formula T gets smaller when θ grows. With θ = 0 it is 600 minutes, with θ = 0.001 it is 375, and with θ = 0.01, where people run away after 100 minutes on average, it is 86. A network that drives everybody off looks wonderful. The reason is that T is the mean time of all downloaders, those who finish and those who leave with half a file. And what about those who finish? If all of them load with the same speed, 1/600 of the file a minute, each of them needs the full 600 minutes. Nobody finishes in 375. The min-term says "each one finishes with the same chance in every minute". This is story two from the ice rink. For counting people it is good enough. For the question "how long will it take me?" it is not.

Third, *a small slip*. For η = 0 (nobody passes anything on) and γ < μ the paper says that the earlier analysis still holds "and T = 1/c". By its own formula it must be 1/(θ + c). With the numbers of the first experiment that is 333 minutes and not 500. Nothing depends on it. But you can only see it if you put numbers in as you read.

**Four things for a reader.**

1. Translate each term of a law back into a sentence. Then ask whether you believe the sentence.
2. If a result says "does not depend on", look for the sentence that has put this in.
3. If an average gets better, ask who has dropped out of it.
4. Where a law has a min or a max, there are two laws. Solve one, and test whether you are in its region.

## In code

Optional. Nothing later depends on it.

The program keeps the books. A story is two lists of streams, one that comes in and one that goes out. From these it finds the states of rest, says which of them are steady, and follows the amount through time, with a fence at 0.

```python
"""A story as two lists of streams: what comes in and what goes out."""


def steady(q):
    return lambda x: q


def each(k):
    return lambda x: k * x


def surface(k):
    return lambda x: k * max(x, 0) ** (2 / 3)


def law(ins, outs):
    return lambda x: sum(s(x) for s in ins) - sum(s(x) for s in outs)


def rests(rule, top, parts=997):
    """States of rest between 0 and top, each with its kind."""
    found, step = [], top / parts
    for k in range(parts):
        a, b = k * step, (k + 1) * step
        if rule(a) * rule(b) < 0:
            kind = "steady" if rule(a) > 0 else "watershed"
            for _ in range(60):
                m = (a + b) / 2
                a, b = (m, b) if rule(m) * rule(a) > 0 else (a, m)
            found.append(f"{a:.0f} ({kind})")
    return ", ".join(found) or "none"


def follow(rule, x, times, h=0.01):
    """The amount at the given times. It never falls below 0."""
    seen, t = [], 0.0
    for end in times:
        while t < end - h / 2:
            a = rule(x)
            b = rule(x + h / 2 * a)
            c = rule(x + h / 2 * b)
            d = rule(x + h * c)
            x = max(x + h * (a + 2 * b + 2 * c + d) / 6, 0.0)
            t += h
        seen.append(x)
    return seen


hole = each(1 / 442)
visits = each(0.05)
shrink = surface(3 * 0.2063 / 30 * 4 ** (1 / 3))
STORIES = [
    ("station, hole", [], [hole], 1200, (24, 163, 1000)),
    ("station and tank", [steady(2)], [hole], 1200, (24, 163, 1000)),
    ("office, 380", [steady(40), visits], [steady(60)], 380, (10, 52, 70)),
    ("office, 420", [steady(40), visits], [steady(60)], 420, (10, 52, 70)),
    ("white ball", [], [shrink], 4, (30, 60, 150)),
]

if __name__ == "__main__":
    print("story              start   later amounts (at the times)      rest")
    for name, ins, outs, start, times in STORIES:
        rule = law(ins, outs)
        seen = follow(rule, start, times)
        text = "  ".join(f"{x:.4g} ({t})" for x, t in zip(seen, times))
        print(f"{name:17s} {start:6d}   {text:32s}  {rests(rule, 2000)}")
```

It prints:

```text
story              start   later amounts (at the times)      rest
station, hole       1200   1137 (24)  829.9 (163)  124.9 (1000)  none
station and tank    1200   1183 (24)  1103 (163)  916.9 (1000)  884 (steady)
office, 380          380   367 (10)  130.7 (52)  0 (70)      400 (watershed)
office, 420          420   433 (10)  669.3 (52)  1062 (70)   400 (watershed)
white ball             4   2 (30)  0.8107 (60)  0 (150)      none
```

The first two lines are the space station, without and with the tank. The office of Example 2 has a watershed at 400, and two starts that lie close together end far apart. The ball reaches the fence after 145 days, and there it stays. The program finds this without a formula, because each sentence is one line of code.

**Your turn.** The law of the ice rink speaks of 175.2 people after one hour. But people are whole, and each of them has a time of their own. Let 240 people an hour come in, one every 15 seconds, and give each of them a stay: once exactly 1.5 hours, once a stay drawn at random with this mean and no memory (`random.expovariate`), and once two rooms as in Problem 13. Count who is inside after 1, 1.5 and 3 hours, as a mean over 200 days.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
import random

MEAN = 1.5
STAYS = {
    "exactly 1.5 h": lambda: MEAN,
    "no memory": lambda: random.expovariate(1 / MEAN),
    "two rooms": lambda: sum(random.expovariate(2 / MEAN) for _ in "12"),
}

if __name__ == "__main__":
    random.seed(7)
    moments, days = (1, 1.5, 3), 200
    print("after hours    " + "".join(f"{t:8}" for t in moments))
    for name, stay in STAYS.items():
        inside = [0] * 3
        for _ in range(days):
            for k in range(720):
                come = (k + 0.5) / 240
                go = come + stay()
                for i, t in enumerate(moments):
                    inside[i] += come <= t < go
        print(f"{name:15s}" + "".join(f"{n / days:8.1f}" for n in inside))
    rule = law([steady(240)], [each(1 / MEAN)])
    seen = follow(rule, 0, moments)
    print(f"{'law of one line':15s}" + "".join(f"{x:8.1f}" for x in seen))
```

It prints:

```text
after hours           1     1.5       3
exactly 1.5 h     240.0   360.0   360.0
no memory         175.0   226.9   310.4
two rooms         201.9   262.3   340.2
law of one line   175.2   227.6   311.3
```

After three hours the first story has long settled, and the others are still on their way. After one hour they are far apart, although all three have the same mean stay. For the story without memory the law of one line gives the right mean. The other two would need more boxes.

</details>
