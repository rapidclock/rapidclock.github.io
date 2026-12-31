---
title: "Vector Fields"
description: "You are being carried out to sea, and you swim as hard as you can towards the beach. That is the one direction that does not help. To see it you need a picture with an arrow at every place. This lesson teaches you to draw such a picture from a formula, to find the formula behind a picture, to add two of them, and to follow the arrows. You use it on a toy boat that circles towards the plug hole, on a well that has to catch a stream of dirty water under a village, and on a plume of smoke that shows everybody the wrong way. The paper lets a robot be pushed round its obstacles by arrows that do not exist, and you find out in front of which obstacle it gets stuck for ever."
level: Advanced
time: 5 h
math: true
prereqs:
  - /math/multivariable-calculus/gradient-and-directional-derivatives/
  - /math/linear-algebra/dot-product-length-and-projection/
  - /math/differential-equations/what-a-differential-equation-says/
next:
  - /math/vector-calculus/line-integrals/
---

## The problem

You are in the sea, up to the chest in warm water. There is a gap between the waves in front of you, a strip where the water is calm and a little darker, and it looks like the best place to swim. A minute later you cannot feel the ground any more. You turn round and swim back. You are a good swimmer. After another minute the beach is further away than before.

This is a rip current. The waves carry water to the beach all the time, and it has to go back somewhere. It does so in narrow channels, straight out to sea. Lifeguards pull thousands of people out of such channels every year, and most of these people did the same thing: they swam towards the beach until they had no strength left.

Let us give it numbers. The channel is 20 metres wide. In its middle the water runs out to sea with 1.2 metres a second, and towards the two edges it gets slower, until at the edge it stands still. You are in the middle, 30 metres from the beach, and you swim 0.8 metres a second. That is a good pace for somebody who is not in a race.

- What happens if you swim straight to the beach?
- Which way should you swim, and how far out will you be before you are free?
- What about somebody who swims only half a metre a second?

One number is not enough to answer. It matters *where* you are: two metres to the side the water has another speed. And it matters *which way* things point. What you need is a speed and a direction for every single place in the water. That is one arrow for every place.

Such a thing is called a **vector field**, and this stage is about nothing else. The wind over a country is one. So is the pull of the Earth, the push of a magnet on a needle, the stream of heat through a wall, and the way in which a picture has to change so that a neural network likes it better. If you can read fields, you can read half of physics.

## Building the idea

### Step 1: One arrow for every place

Lay a map over the water. Let x run along the beach, with 0 in the middle of the channel, and let y run out to sea, with 0 at the water's edge. All lengths are in metres.

At the place (0, 30), where you are, the water moves with 1.2 metres a second straight out. As an arrow this is (0, 1.2): nothing along the beach, 1.2 out to sea. At the edge of the channel, at (10, 30), the arrow is (0, 0). In between, a simple curve does the job:

$$\mathbf v(x, y) = \left(0,\ 1.2\left(1 - \frac{x^2}{100}\right)\right)$$

It holds for x from −10 to 10. Outside the channel the arrow is (0, 0). Try a few places:

| place | arrow | in words |
| --- | --- | --- |
| (0, 30) | (0, 1.2) | in the middle, fastest |
| (5, 30) | (0, 0.9) | half way to the edge, still fast |
| (9, 30) | (0, 0.23) | near the edge, nearly still |
| (5, 60) | (0, 0.9) | further out, the same as at (5, 30) |

{% include figure.html name="vf-beach" caption="The channel from above, with the beach at the bottom. At each place of the grid the arrow shows how the water moves there. The arrows get shorter towards the edges, and outside there are none." %}

A **vector field** is a rule that gives an arrow to each place. In the plane one writes

$$\mathbf F(x, y) = \big(P(x, y),\ Q(x, y)\big)$$

P is the part of the arrow along x, and Q is the part along y. So a field in the plane is *two ordinary functions of two variables*, side by side. You know such functions as landscapes from lesson 13.1. In space there are three of them.

You have to get used to one thing. The arrow is drawn on the map, but it is not a piece of the map. It belongs to the place where it begins, and it says what goes on *there*: 0.9 metres a second. How long it is on paper is a question of scale. It does not mean that anything travels from its tail to its tip.

### Step 2: Fields add, arrow by arrow

Now put yourself into the water. You add your own arrow to the one of the sea. If you swim with **s**, you really move with **v** + **s**.

**Straight to the beach.** Your arrow is (0, −0.8). In the middle of the channel the sum is (0, 1.2 − 0.8) = (0, 0.4). You swim towards the beach with all your strength, *and you move out to sea*, 24 metres in a minute.

**Sideways.** Your arrow is (0.8, 0). The sum is (0.8, 1.2(1 − x²/100)). Along the beach nobody disturbs you. So after 10/0.8 = 12.5 seconds you are at the edge of the channel, and there it is over. How far out have you been carried by then? At the time t you are at x = 0.8t. So add up all the short pushes:

$$\begin{aligned} & \int_0^{12.5} 1.2\left(1 - \frac{(0.8\,t)^2}{100}\right)dt \\[4pt] &\quad = \frac{1}{0.8}\int_0^{10} 1.2\left(1 - \frac{x^2}{100}\right)dx \\[4pt] &\quad = \frac{8}{0.8} = 10 \end{aligned}$$

Ten metres. Then you are in still water, 40 metres from the beach, and you swim home in 50 seconds. The whole adventure has taken a minute.

The formula shows more. The channel carries you out by 8/s metres, if s is your speed along the beach. Somebody with s = 0.5 is carried out 16 metres and is free after 20 seconds. Even a slow swimmer gets out. *Against the current even a good one does not.* The channel is long but narrow, and the short way out of it is at a right angle to the way that you want to go.

{% include figure.html name="vf-swim" caption="Three swimmers with the same strength start in the middle, 30 metres out. One swims straight to the beach and is carried away. One swims along the beach, one half along it and half towards it. Both are free after a few seconds." %}

{% include viz.html type="function-plot" family="bather" caption="A channel of 20 metres in which the water runs out to sea. The swimmer starts in the middle, 30 metres from the beach, swims with a fixed heading, and turns straight to the beach as soon as the water is still. The dots are 10 seconds apart." %}

*Try it:* leave the current at 1.2 and turn the heading from 0 (along the beach) to 90 (straight to the beach). From 0 to 60 degrees the time stays near one minute. Then it grows quickly, and at 90 you never arrive. Look for the best heading. Now make the swimmer slower, with 0.4 metres a second, and look again. Should the slow one point more towards the beach, or less?

A formula that saves somebody should also say what it leaves out. Real channels come and go, and the water does not run out to sea for ever. In a study at a beach in California thirty floating buoys with satellite receivers were let go in such channels. Only about one in five left the zone of the waves within an hour. The others went round in large circles and came back to shallow water. So the advice for people on a real beach has two halves. *Do not swim against it. Swim along the beach, or, if you cannot, float, wave and call.*

### Step 3: From a formula to a picture

Mostly you get a formula and have to see the picture. Take

$$\mathbf F(x, y) = (-y,\ x)$$

Do not start with a hundred places. Four questions are enough.

1. **Where is the arrow zero?** −y = 0 and x = 0, so only at the origin.
2. **What happens on the axes?** At (1, 0) the arrow is (0, 1), up. At (2, 0) it is (0, 2), up and twice as long. At (0, 1) it is (−1, 0), to the left. At (−1, 0) it is (0, −1), down.
3. **Which signs do P and Q have in the regions between?** Where x and y are both positive, P is negative and Q is positive: up and to the left.
4. **How long are the arrows?** $$\sqrt{y^2 + x^2} = r$$, the distance from the origin. The further out, the longer.

So it goes round, against the clock, all in one piece, like a wheel. With the dot product you can prove it: (−y, x) · (x, y) = −yx + xy = 0. *Each arrow stands at a right angle to the line that comes from the middle.*

Here are two others, made in the same way. For (y, 0) all arrows lie flat. Above the x-axis they point to the right, below it to the left, and the longer the further away. Honey between two glass plates moves like this when you push the upper plate to the right and the lower one to the left. For (x, −y) the arrows come in along the y-axis and leave along the x-axis. You have seen this one in lesson 15.7, as a saddle.

{% include figure.html name="vf-draw" caption="From left to right: (−y, x) turns like a wheel. In (y, 0) layers slide over each other. (x, −y) comes in from above and below and leaves to the sides." %}

### Step 4: From a picture to a formula

It also goes the other way round. Somebody shows you a drawing with arrows. Ask it:

- *Where is the arrow zero?* At a point, on a whole line, nowhere?
- *If I walk to the right, does anything change?* If not, there is no x in the formula. *If I walk up?* If not, there is no y.
- *Do all the arrows lie flat?* Then Q = 0. *Do they all stand upright?* Then P = 0.
- *Where do they get longer?* In the direction in which they point, or across it?

Try it on the drawing of the channel. All arrows stand upright, so P = 0. If you walk out to sea, nothing changes, so there is no y. They get shorter to the sides, equally on both, so the sign of x does not matter: x comes in as x² or $$\lvert x\rvert$$. And they do *not* get longer in their own direction, only across it.

The last question looks like a detail. It is the most important of all, and lesson 16.3 lives on it. When arrows grow in their own direction, something is being pulled apart. When they grow across it, one suspects that something is being turned.

### Step 5: Out from a point, and round a point

Two directions are special at each place (x, y), if there is a centre at the origin. One leads away from the centre, one leads round it. The arrow (x, y) points away, and its length is r. Divide it by r, and it has the length 1:

$$\text{out: } \left(\frac xr,\ \frac yr\right)\qquad \text{round: } \left(-\frac yr,\ \frac xr\right)$$

Here r stands for $$\sqrt{x^2 + y^2}$$, as always in this lesson.

These two are pure directions. Now multiply by whatever strength you like. A fan that blows from the origin with a strength of 6/r at the distance r has the field

$$\frac 6r\left(\frac xr,\ \frac yr\right) = \frac{6\,(x,\ y)}{x^2 + y^2}$$

Read this slowly, because papers write it in the short form, and many readers get it wrong. There is r² below, *but the strength is 6/r and not 6/r²*, because the arrow above has the length r itself.

| formula | length of the arrow | where you meet it |
| --- | --- | --- |
| (x, y)/r | 1 | a pure direction |
| (x, y)/r² | 1/r | water from a long pipe |
| (x, y, z)/r³ | 1/r² | light, gravity |

If the centre is at (3, 1) and not at the origin, write x − 3 for x and y − 1 for y, also inside r. It is the shift that you know from lesson 3.3.

### Step 6: Follow the arrows

Put a cork into the water and let it go. It follows the arrow at the place where it is, then the arrow at the next place, and so on. The line that it draws touches every arrow that it meets. Such a line is called a **field line**, and if the field is a stream, a **streamline**.

You can calculate it. In a short time dt the cork moves by dx = P dt and dy = Q dt. Divide the two, and the time drops out:

$$\frac{dy}{dx} = \frac{Q}{P}$$

This is a differential equation for the *shape* of the line. For the saddle (x, −y) it says dy/dx = −y/x. Separate the letters: dy/y = −dx/x, so ln y = −ln x + constant, and

$$x\,y = c$$

They are hyperbolas, one for each c except 0. For c = 0 you get the two axes, and they are field lines too. (The way over ln had lost them, because it divides by x and by y. It is the lost solution of lesson 10.15.) And where P = 0, the quotient Q/P has no value: there the line stands upright. For the wheel, dy/dx = −x/y gives y dy = −x dx, and x² + y² = c. They are circles, as they should be.

{% include figure.html name="vf-lines" caption="The field lines of (x, −y). Along each of them the product xy keeps its value. The lines show where the arrows lead, but not how long they are." %}

Three things follow from this formula, and they save much time.

**The strength is not in the lines.** (x, −y) and 5(x, −y) have the same lines, for the 5 drops out of the quotient. So has the field of unit arrows in the same directions. Whoever sees only the lines knows the way but not the speed.

**Two lines never cross.** At the crossing there would have to be two arrows at one place. Several lines may run together only where the arrow is zero, as at the middle of the saddle, or where the formula gives no arrow at all, as at a plug hole.

**A field line is the way of a cork only if the field stands still.** If the arrows change while the cork is on its way, it follows other arrows than those in your drawing. Example 3 shows how much this matters.

### Step 7: Some fields have a height behind them

In lesson 13.3 each place of a landscape got an arrow: the gradient $$\nabla V$$, which points up the steepest way and is as long as the slope there. That was already a vector field, only nobody called it so. A field that is the gradient of some height is called a **gradient field**, and the height is called its **potential**.

Is every field of this kind? Take the saddle. Is there a height V with $$V_x = x$$ and $$V_y = -y$$? Yes: V = ½x² − ½y². So the arrows of the saddle climb a mountain pass, and they cross its contour lines at right angles.

Now take the wheel (−y, x), and suppose that it had a height. Go round the circle once, always along the arrows. The gradient points uphill. So you climb all the way, and after one round you stand where you began, *higher than yourself*. No landscape can do that. There is no such height.

{% include figure.html name="vf-heights" caption="Left: the saddle with the contour lines of its height. Each arrow crosses them at a right angle. Right: the wheel. If there were a height, one would climb all the way round and come back to the start." %}

So there are two kinds of fields. Some are the slopes of a landscape. The others fit no landscape at all. They need not look like a wheel. In the field (y, 0) all arrows lie flat. But walk to the right at y = 1, with the arrows, then straight down, across them, then to the left at y = −1, with the arrows again, and straight up. You have climbed on two sides, never gone down, and you are back at the start. The next lesson makes a calculation out of this, and it turns out that this difference decides whether a machine can run for ever.

Physics likes to count downwards. A ball rolls to where its energy is *lower*, so the force is **F** = −∇V, with a minus sign. The picture is the same, with all arrows turned round.

## Where the formula comes from

**Why 1/r?** A long pipe with many small holes lies in wet sand. From each metre of it q cubic metres of water come out per hour, equally to all sides. How fast does the water move at the distance r?

Do not think about the sand. Count. Put a round wall of thought around the pipe, with the radius r, and look at one metre of its length. The wall has the area 2πr. Nothing collects between the pipe and the wall, because there is already water everywhere. So *each hour, q cubic metres must go through the wall*. If the water moves with v(r) through 2πr square metres, then v · 2πr = q, and

$$v(r) = \frac{q}{2\pi r}$$

It does not get slower because it is tired. It gets slower because it has more room.

{% include figure.html name="vf-rings" caption="The same water goes through every ring. The outer ring is twice as long as the inner one, so the water passes it at half the speed." %}

Now let the water, or the light, or anything else that is neither lost nor made on the way, come from a single *point* and spread in space. Then the wall is a sphere with the area 4πr², and

$$v(r) = \frac{q}{4\pi r^2}$$

Twice as far, a quarter of the strength. This is the **inverse square law**. With the pure direction from Step 5 the two fields are

$$\frac{q}{2\pi}\cdot\frac{(x,\ y)}{r^2}\qquad\text{and}\qquad\frac{q}{4\pi}\cdot\frac{(x,\ y,\ z)}{r^3}$$

The conditions stand in the sentence: *neither lost nor made on the way*. In fog some of the light is swallowed, and then it falls faster than 1/r². And it must be the same on all sides. A torch with a mirror does not obey this law close to its glass.

**And round a point?** Water that runs towards a hole usually turns. Think of a ring of this water. When it moves inwards and nobody turns or brakes it, it gets faster, like a skater who pulls in the arms: r times the speed keeps its value. So the turning part is b/r with some constant b. That is again 1/r, for another reason.

**The line.** In the time dt a cork moves by (P dt, Q dt). The step has the direction of the arrow, so dx and dy stand in the ratio P to Q. The time dt cancels. That is why the lines know nothing about speed.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** A field gives an arrow (P, Q) to each place. To draw it, ask: where is it zero, what happens on the axes, which signs, how long? Out is (x, y)/r, round is (−y, x)/r, and the strength comes in front. The strength of a source follows from counting: the same amount goes through every ring (2πr) or every sphere (4πr²). A field line has the slope dy/dx = Q/P. And a field that leads you round in a circle, always along the arrows, has no height.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The boat and the plug hole

A child sits in a bath with 10 centimetres of water. The plug is out, and 0.2 litres a second run off. The tap is still open and brings just as much, so the depth stays the same. The water has begun to turn. A toy boat 40 centimetres from the hole passes round it with 1 centimetre a second.

**Asked.** Which way does the boat take, and how long is it until it arrives at the hole?

**Plan.** Put the origin at the hole. The field has two parts, one towards the hole and one round it. The first follows from counting water, the second from the rule that r times the speed is kept. Then follow the arrows: first the time, then the shape.

**Work.** *The part towards the hole.* 0.2 litres are 200 cubic centimetres. At the distance r (in centimetres) they go every second through a round wall of the length 2πr and the height 10. So the speed inwards is

$$\frac{200}{2\pi r\cdot 10} = \frac{3.18}{r}$$

At 40 centimetres that is 0.08 centimetres a second. One can hardly see it.

*The part round the hole.* r times the speed is 40 · 1 = 40, and it keeps this value. So the speed is 40/r. At 40 centimetres it is 1, at 4 centimetres it is 10.

*The field.* Inwards is −(x, y)/r, round is (−y, x)/r. Together:

$$\mathbf v(x, y) = \frac{-3.18\,(x,\ y) + 40\,(-y,\ x)}{x^2 + y^2}$$

*The time.* Only the part towards the hole changes r. So r′ = −3.18/r, or r r′ = −3.18. The left side is the derivative of ½r². So r² falls evenly, by 6.37 every second:

$$r^2 = 1600 - 6.37\,t$$

It is 0 after 1600/6.37 = 251 seconds, a little more than four minutes.

*The shape.* The angle φ grows by (40/r)/r = 40/r² per second, and r falls by 3.18/r per second. Divide, so that the time drops out:

$$\frac{dr}{d\varphi} = -\frac{3.18/r}{40/r^2} = -0.0796\,r$$

You know this law. It is the one of decay, with the angle in the place of time: $$r = 40\,e^{-0.0796\,\varphi}$$. One full turn is φ = 2π, and it multiplies the distance by $$e^{-0.5} = 0.61$$.

| turn | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| cm | 40 | 24.3 | 14.7 | 8.9 | 5.4 | 3.3 | 2.0 |

{% include figure.html name="vf-bath" caption="The way of the boat. Each turn takes it to 0.61 of the distance before. It crosses every circle round the hole at the same small angle." %}

**Close.** The boat needs 159 seconds for the first turn, but only 33 for the last four in the table. That is what one sees in a bath: for a long time nothing, and then everything at once. *Check:* the angle between the arrow and the circle has the tangent 3.18/40 = 0.0796 everywhere, which is 4.5 degrees. A line that keeps its angle to all circles must look the same in every size, and this spiral does. *What is left out:* on the floor of the bath the water is braked, turns less, and so runs to the hole more quickly. In a real bath much of the water leaves down there, and the boat on top has to wait longer.

### Example 2: Your move. The well that has to catch everything

Years ago a tank at a petrol station leaked. In the sand under the village the ground water moves slowly to the east and takes the petrol with it, in a dirty strip 40 metres wide. The layer of sand is 10 metres thick. Through each square metre of a wall across the stream 0.2 cubic metres of water pass every day. Now a well is to be drilled in the middle of the strip. It goes down through the whole layer and pumps 120 cubic metres a day. Does it catch the whole strip?

Let x point to the east, with the well at the origin, all in metres and days. Do each part yourself before you open it.

- (a) Write down the field: the even stream and the pull of the well, added.
- (b) There is one place where the water stands still. Where?
- (c) How wide is the strip that ends in the well? *(Do not follow any line. Count.)*
- (d) How little could one pump and still catch everything? And what happens if the well is drilled by mistake 15 metres to the south of the middle of the strip?

<details class="check" markdown="1">
<summary>Part (a): the field</summary>

The even stream is (0.2, 0) everywhere. For the well take one metre of its depth. It draws 120/10 = 12 square metres a day (cubic metres per metre of depth). They pass through every ring, so the speed towards the well is 12/(2πr) = 1.91/r. The arrow inwards is −(x, y)/r. Together:

$$\mathbf v(x, y) = (0.2,\ 0) - 1.91\cdot\frac{(x,\ y)}{x^2+y^2}$$

One warning. This v is the amount of water per square metre of wall and day. The single drop moves faster, because most of the wall is sand and only the gaps let water through. For the question of who goes where, it makes no difference: it multiplies all arrows by the same number.

**Answer:** v = (0.2, 0) − 1.91 (x, y)/(x² + y²).

</details>

<details class="check" markdown="1">
<summary>Part (b): the place where the water stands still</summary>

Both parts must be 0. The second one is −1.91y/r², so y = 0: the place lies on the line through the well in the direction of the stream. There the first part is 0.2 − 1.91/x. It is 0 for x = 1.91/0.2 = 9.55.

So it is east of the well, *behind* it, as seen from the coming water. There the well pulls back exactly as hard as the stream pushes on. On the other side, at x = −9.55, both point to the east and make 0.4 together.

**Answer:** 9.55 metres east of the well.

</details>

<details class="check" markdown="1">
<summary>Part (c): the width of the strip</summary>

Go far to the west, where nobody feels the well. There the water that will end in the well comes along as a strip of some width w. Through each metre of this width pass 0.2 square metres a day (again for one metre of depth). All of it ends in the well, and nothing else does. The well draws 12. So

$$0.2\,w = 12, \qquad w = 60$$

No line has been followed, no equation has been solved. It is 30 metres on each side of the well.

**Answer:** 60 metres, half of it on each side.

{% include figure.html name="vf-well" caption="The ground water from above. The thick line is the border. What comes in between its two arms ends in the well, everything else passes by. The hollow dot is the place where the water stands still." %}

</details>

<details class="check" markdown="1">
<summary>Part (d): less water, and a well at the wrong place</summary>

The strip is 40 metres wide. So the well must draw 0.2 · 40 = 8 per metre of depth, 80 cubic metres a day in all. With 120 there is some room.

If the well is 15 metres too far to the south, it still catches 30 metres to each side of itself. The dirty strip reaches from 5 metres south of it (20 − 15) to 35 metres north of it. Five metres of the strip pass by, and with them 0.2 · 5 · 10 = 10 cubic metres a day of dirty water. To catch those as well the well would need a half width of 35, so 0.2 · 70 · 10 = 140 cubic metres a day.

**Answer:** 80 cubic metres a day are just enough for a well in the middle. If it is 15 metres off, five metres of the strip slip past, and one would have to pump 140.

</details>

**Close.** Such calculations are really made before one drills. The width far away, stream of the well divided by stream of the ground, is their first line. *Check:* at the height of the well itself the strip must be narrower than 60 metres, because there the water moves faster. Problem 12 shows that it is exactly half as wide.

### Example 3: Off the usual path. The smoke that shows the wrong way

At noon a warehouse begins to burn. The wind is even over the whole country and blows with 10 kilometres an hour, first to the east. At one o'clock it turns and blows to the north, just as strong. At two o'clock an aeroplane takes a photo. The smoke stands over the country like a hook: from the fire 10 kilometres straight to the north, and there it bends and goes 10 kilometres to the east.

Three villages want to know whether they were under the smoke: Aldern, 6 kilometres east of the fire, Birk, 6 kilometres east and 5 kilometres north of it, and Corin, 6 kilometres east and 10 kilometres north.

**Asked.** Which of them has had smoke, and when?

**The wrong turn.** The photo shows the way of the smoke. It went north from the fire and then turned to the east. So Corin has smoke. Aldern and Birk never had any, they can open their windows.

**What went wrong.** At noon the wind blew to the *east*. The first smoke cannot have gone north. The photo does not show a way at all. It shows where at two o'clock all those puffs are that left the fire one after the other. Each of them has a way of its own.

**How to notice.** Ask one question before you follow arrows: *does the field change while something is under way?* If it does not, everything is the same line. If it does, there are three different lines, and one has to say which one is meant.

**The right way.** Let the fire be at (0, 0), the time t in hours after noon. A puff that leaves at the time s, before one o'clock, moves to the east until then, that is 10(1 − s) kilometres. Then it goes north. At the time t after one o'clock it is at

$$\big(10(1-s),\ 10(t-1)\big)$$

At one o'clock, t = 1, these puffs lie in a row on the line from the fire to (10, 0). After that *the whole row moves north*, like a broom.

- *Aldern, (6, 0).* The first puff comes by after 0.6 hours, at 12:36. From then on there is smoke until one o'clock, when the row leaves.
- *Birk, (6, 5).* The row passes there at 13:30, for a short moment.
- *Corin, (6, 10).* The row arrives at two o'clock, just when the photo is taken.

All three have had smoke, and Aldern, which looked safest, had it the longest.

{% include figure.html name="vf-plume" caption="Two o'clock. The thick line is the smoke in the photo. The thin line is the way of the first puff: first east, then north. The broken row is the smoke at half past one." %}

**Close.** So here are the three lines. The *field line* at two o'clock runs from the fire straight to the north, for ever. The *path* of the first puff goes east and then north. The *plume* goes north and then east. In a wind that never changes the three are one and the same, and this is why they are so easily taken for each other. *Check:* the end of the plume, (10, 10), is the oldest smoke, and it is also the end of the path. There, and only there, the two lines have to meet, besides at the fire.

## What people get wrong

**1. They take the arrow for a journey.** "The arrow at (0, 30) is 1.2 long, so the water goes to (0, 31.2)." It says 1.2 metres *per second*, and only at this place. In another scale the same drawing has arrows of double length. *How to notice:* the arrow has other units than the map.

**2. They read (x, y)/r² as an inverse square law.** *How to notice:* put in a place. At (2, 0) the formula gives (2, 0)/4 = (0.5, 0), and at (4, 0) it gives (0.25, 0). Twice as far, half as strong. An inverse square needs r³ below.

**3. They take the wind from the wrong side.** A west wind comes *from* the west. Its arrow points to the east. Weather reports name winds by where they come from, currents in the sea by where they go to. *How to notice:* ask where a balloon would be a minute later.

**4. They read the strength off the lines.** A drawing with field lines shows directions. Whether close lines mean a strong field depends on whether anything is lost or made on the way (lesson 16.4). *How to notice:* (x, −y) and 5(x, −y) have the same lines.

**5. They think that bent lines mean turning and straight lines mean none.** In the channel all lines are straight. But a stick that floats across the channel turns, for its inner end is carried out faster than its outer end. *How to notice:* do not look at the line, look at two neighbouring arrows. Lesson 16.3 makes a measure of it.

**6. They look for the height behind a field that has none.** *How to notice:* look for a round trip on which you never go against an arrow, and sometimes along one. If there is one, there is no height.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** The field is F(x, y) = (x − 2y, xy).

- (a) Find the arrows at (1, 1), (4, 1) and (−1, 2), and their lengths.
- (b) Where is the arrow zero?
- (c) At which places does it point straight up?
- (d) A cork is at (4, 1), and F is a speed in metres per second. About where is it after a tenth of a second? Why "about"?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At (1, 1): (−1, 1), length √2 = 1.41. At (4, 1): (2, 4), length √20 = 4.47. At (−1, 2): (−5, −2), length √29 = 5.39.

(b) x = 2y and xy = 0. So 2y² = 0, and only the origin is left.

(c) P = 0 and Q > 0: on the line x = 2y, where xy = 2y² is positive for each y except 0. So on the whole line without the origin. *There is no place where it points straight down.*

(d) It moves by 0.1 · (2, 4) = (0.2, 0.4) and is at about (4.2, 1.4). "About", because on the way it meets other arrows. At (4.2, 1.4) the arrow is already (1.4, 5.88).

**Check.** (c) with y = −3: x = −6, F = (−6 + 6, 18) = (0, 18). Up, although both coordinates are negative.

**Answer:** (a) (−1, 1), (2, 4), (−5, −2) with 1.41, 4.47, 5.39. (b) At the origin only. (c) On the line x = 2y without the origin. (d) At about (4.2, 1.4).

</details>

**2.** Four fields have been drawn, and nobody wrote the formulas below.

{% include figure.html name="vf-four" caption="Four fields without a name. In each drawing the origin is in the middle." %}

- (a) Find the formula of each drawing in this list: (x, 0), (0, x), (y, 0), (−x, −y)/r, (y, −x), (1, y).
- (b) Two formulas are left over. Describe how their drawings would look.
- (c) In which of the four do the arrows grow in the direction in which they point?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *Drawing 1:* all upright, so P = 0. To the right up, to the left down, longer to the sides: (0, x). *Drawing 2:* all of the same length, all to the middle: (−x, −y)/r. *Drawing 3:* they go round, longer outside. At (1, 0) the arrow points down, so it turns with the clock: (y, −x). *Drawing 4:* all flat, away from the y-axis: (x, 0).

(b) (y, 0): all flat, to the right above the x-axis and to the left below it, longer further up and down. (1, y): all go to the right with the same pace. Above the x-axis they climb, below it they fall, the steeper the further away. The picture opens like a trumpet.

(c) Only in drawing 4. The arrow at (1, 0) is (1, 0), at (2, 0) it is (2, 0): longer in its own direction. In 1 they grow across, in 3 across, in 2 not at all.

**Check.** One place is enough to tell the two that turn from each other: (y, −x) at (1, 0) is (0, −1).

**Answer:** (a) 1 is (0, x), 2 is (−x, −y)/r, 3 is (y, −x), 4 is (x, 0). (b) Sliding layers, and a trumpet to the right. (c) In 4.

</details>

**3.** Draw the field F(x, y) = (x − y, 1 − x²) with the four questions of Step 3.

- (a) Where is the arrow zero?
- (b) On which lines does it stand upright, on which does it lie flat?
- (c) These lines cut the plane into regions. Say for each kind of region where the arrows point.
- (d) Find the arrows at (0, 0), (2, 0), (0, 2) and (−2, 0), and compare with (c).

<details class="check" markdown="1">
<summary>Solution</summary>

(a) y = x and x² = 1: at (1, 1) and at (−1, −1).

(b) Upright where P = 0, on the line y = x. Flat where Q = 0, on the two lines x = 1 and x = −1. (In lesson 15.7 these were the nullclines.)

(c) Below the line y = x the arrows go to the right, above it to the left. Between x = −1 and x = 1 they go up, outside they go down. So below and between: right and up. Below and outside: right and down. Above and between: left and up. Above and outside: left and down.

(d) (0, 0): (0, 1), upright, since it lies on y = x. (2, 0): (2, −3), below and outside, right and down ✓. (0, 2): (−2, 1), above and between, left and up ✓. (−2, 0): (−2, −3), above and outside, left and down ✓.

**Check.** At the two places of (a) both P and Q change their sign, so all four kinds of arrows are found close to each of them. That is how a zero of a field mostly looks from near.

**Answer:** (a) (1, 1) and (−1, −1). (b) Upright on y = x, flat on x = ±1. (c) Right below y = x, left above it; up for x between −1 and 1, down outside. (d) (0, 1), (2, −3), (−2, 1), (−2, −3).

</details>

**4.** Write the formula of each field.

- (a) At every place in the plane an arrow that ends exactly at (3, 1).
- (b) Away from the upright line x = 2, at a right angle to it, with the length 1/distance.
- (c) Round the origin, with the clock, with the same speed 5 everywhere.
- (d) In space: towards the origin, with the length 7/r².

<details class="check" markdown="1">
<summary>Solution</summary>

(a) From (x, y) to (3, 1) is (3 − x, 1 − y).

(b) It lies flat, so Q = 0. The distance is $$\lvert x-2\rvert$$, and the direction is the sign of x − 2. Sign divided by distance is 1/(x − 2), for it brings its sign along: (1/(x − 2), 0).

(c) Round, against the clock, is (−y, x)/r. With the clock it is (y, −x)/r. With the speed 5: 5(y, −x)/r.

(d) Inwards is −(x, y, z)/r. Times 7/r²: −7(x, y, z)/r³.

**Check.** (b) at (0, 0): (−½, 0), to the left, away from the line, half as long as at distance 1 ✓. (c) at (0, 2): 5(2, 0)/2 = (5, 0), at the top to the right, as the hand of a clock goes ✓.

**Answer:** (a) (3 − x, 1 − y). (b) (1/(x − 2), 0). (c) 5(y, −x)/r. (d) −7(x, y, z)/r³.

</details>

**5.** Find the field lines, and draw a few of them.

- (a) (1, 2x)
- (b) (y, x)
- (c) (x, 2y)
- (d) (y, −4x)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) dy/dx = 2x, so y = x² + c. The same parabola, pushed up and down.

(b) dy/dx = x/y, so y dy = x dx and y² − x² = c. These are hyperbolas again. For c = 0 they become the two lines y = x and y = −x.

(c) dy/dx = 2y/x. dy/y = 2 dx/x, so ln y = 2 ln x + constant, and y = c x². These are parabolas that all begin at the origin. The arrows lead away from it. One line is missing in this formula: on the y-axis the arrow is (0, 2y), so the axis itself is a field line. It got lost when we divided by x.

(d) dy/dx = −4x/y, so y dy = −4x dx and 4x² + y² = c. These are ellipses, twice as high as wide, run through with the clock.

**Check.** Take one place on a line and compare. (c) at (1, 3), on y = 3x²: the slope of the parabola is 6x = 6, and the arrow is (1, 6) ✓.

**Answer:** (a) y = x² + c. (b) y² − x² = c. (c) y = c x², and the y-axis. (d) 4x² + y² = c.

</details>

### In the wild

**6.** *The compass and the lamp.* A wire with a steady current makes a magnetic field that goes round it. Its strength is 0.2 · I/r, in microtesla, if I is in amperes and r in metres. The needle of a compass turns into the direction of the total field. Without any wire this is the field of the Earth, about 20 microtesla to the north. Now somebody has laid a cable for a lamp on a sailing boat, and it runs from south to north, 5 centimetres below the compass. The current is 10 amperes.

- (a) How strong is the field of the cable at the compass, and which way does it point?
- (b) By which angle does the needle turn away from north?
- (c) How far away would the cable have to be, so that the error stays below 5 degrees?
- (d) A lamp needs two wires, one there and one back. The second lies 1 centimetre below the first. What does the needle do now? What is the rule for the electrician?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two fields, added as arrows. One is even, the other goes round with 1/r.

(a) 0.2 · 10/0.05 = 40 microtesla. It goes round the cable. Straight above a cable that runs north, "round" means east or west, depending on the direction of the current. So it stands across the field of the Earth.

(b) The total arrow is (40, 20): 40 across and 20 to the north. Its angle from north has the tangent 40/20 = 2. That is 63 degrees. The compass is useless, *but it still points somewhere with full confidence*.

(c) tan 5° = 0.0875, so the cable may make 1.75 microtesla at most. 2/r = 1.75 gives r = 1.143. To be safe: 1.15 metres.

(d) The second current runs the other way, so its field goes round the other way. At the compass it has the distance 6 centimetres and the strength 2/0.06 = 33.3. Left are 40 − 33.3 = 6.7 microtesla. The angle is 18 degrees. That is much better and still bad. Closer together would be better, and it is best to twist the two wires round each other. *Rule: lay the way there and the way back side by side, and never near the compass.*

**Check.** See what distance does. With the pair 1 metre away, 2/1 − 2/1.01 = 0.02 microtesla are left, a hundredth of the single wire. Problem 11 shows why a pair fades so quickly.

**Answer:** (a) 40 microtesla, to the east or the west. (b) By 63 degrees. (c) At least 1.15 metres. (d) By 18 degrees. Lay both wires side by side, or twist them.

</details>

**7.** *Two kinds of noise.* A straight motorway and a generator make the same noise at a distance of 25 metres: 70 decibels each. The loudness in decibels is 10 log₁₀ of the power per square metre, plus a constant.

- (a) A motorway sends its sound from a line, a generator from a point. How does the power per square metre fall with the distance in each case?
- (b) By how many decibels does each become quieter when the distance doubles?
- (c) A house is 200 metres away from both. What does it hear from each?
- (d) Somebody measures a humming noise: 64 decibels at 50 metres, 58 at 100 metres. Which kind of source is it? What could make the noise fall faster than either rule says?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The same power goes through every ring, or through every sphere.

(a) From a line: 1/r. From a point: 1/r². (The ground halves the space for both, and this only changes the constant.)

(b) Halved means 10 log₁₀ 2 = 3.0 decibels less. Quartered means 6.0 less.

(c) From 25 to 200 metres the distance doubles three times. The motorway: 70 − 9 = 61. The generator: 70 − 18 = 52. *At 25 metres they are alike, at the house the generator can hardly be made out.* So one measurement close by does not tell how far a noise will carry.

(d) 6 decibels less with double distance: it behaves like a point. The rule only holds if nothing is lost on the way. Grass, trees and the air swallow sound, above all the high notes, and a wall throws it back.

**Check.** 10 log₁₀(200/25) = 9.03 and 20 log₁₀(200/25) = 18.06 ✓.

**Answer:** (a) 1/r and 1/r². (b) 3 and 6 decibels. (c) 61 and 52 decibels. (d) A point. Losses on the way.

</details>

**8.** *Between the Earth and the Moon.* The Earth is 81.3 times as heavy as the Moon, and the two are 384,400 kilometres apart. Each pulls with a strength of (mass)/r².

- (a) On the line between them there is a place where the two pulls cancel. How far is it from the Earth?
- (b) What does the field look like close to this place? Take one step towards the Moon, one towards the Earth, and one to the side.
- (c) A friend says: "Then one could park a spacecraft there, without any engine." What does (b) say?
- (d) The friend looks it up. There is such a parking place, but it is about 326,000 kilometres from the Earth. Whose pull is stronger there? Why does the calculation in (a) not find this place?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two inverse square fields, added.

(a) 81.3/x² = 1/(384,400 − x)². Take the root: 9.017(384,400 − x) = x. So x = 384,400 · 9.017/10.017 = 346,000 kilometres. The Moon is only 38,400 kilometres away there.

(b) A step towards the Moon: the Moon gets stronger, the Earth weaker, so the arrow points on to the Moon. A step towards the Earth: back to the Earth. A step to the side: both pull a little back to the line. So it is a saddle.

(c) It is no resting place. The smallest step along the line, and the craft falls on, to one side or the other.

(d) At 326,000 kilometres the Earth is stronger, about 2.6 times. But the Moon runs round the Earth in a month, and a craft that is to stay between the two has to run along, once a month in a circle. *For a circle something has to pull inwards.* This is what the surplus of the Earth is used for. The calculation in (a) asks where a body at rest feels nothing. The parking place asks for a body that goes round. Both are right, but they answer different questions. (And this place, too, is a saddle: craft there have to correct their course now and then.)

**Check.** 81.3/346,000² = 6.79 · 10⁻¹⁰ and 1/38,400² = 6.78 · 10⁻¹⁰ ✓.

**Answer:** (a) 346,000 km. (b) A saddle: away along the line, back from the sides. (c) One cannot rest there. (d) The Earth's, 2.6 times. The surplus keeps the craft on its circle.

</details>

**9.** *Wind at an airfield.* A runway lies half way between two weather stations. One reports "250 degrees, 20 knots", the other "290 degrees, 20 knots". The degrees are counted from north over east, and they say where the wind comes *from*.

- (a) Write both winds as arrows (east, north).
- (b) Take the mean of the two arrows as the wind at the runway. How strong is it, and what would a weather report call it?
- (c) An aeroplane lands in the direction 240 degrees. Find the wind against its nose and the wind across.
- (d) In the night the stations report 350 degrees and 10 degrees, 10 knots each. A program takes the means of the numbers. What does it say, and what is right?
- (e) Later it is 90 degrees and 270 degrees, 10 knots each. What is the mean arrow? May one land without a care?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two arrows of a field are given, and the arrow between them is wanted. *Arrows have a mean, directions do not.*

(a) Wind from 250 degrees blows towards 70 degrees. East is the sine, north the cosine of an angle that is counted from north: 20(sin 70°, cos 70°) = (18.8, 6.8). From 290 it blows towards 110 degrees: (18.8, −6.8).

(b) The mean is (18.8, 0): to the east with 18.8 knots. The report says "270 degrees, 19 knots". It is a little weaker than both, for the two do not quite agree.

(c) The aeroplane flies towards 240 degrees, the wind comes from 270. The angle between them is 30 degrees. Against the nose: 18.8 · cos 30° = 16.3 knots. Across: 18.8 · sin 30° = 9.4 knots, from the right.

(d) (350 + 10)/2 = 180: wind from the *south*. The arrows are both nearly southward, (1.7, −9.8) and (−1.7, −9.8), with the mean (0, −9.8). So the wind comes from the north, 0 degrees, with 9.8 knots. The program is wrong by half a turn. A pilot who believes it lands with the wind behind.

(e) The arrows are (−10, 0) and (10, 0). The mean is zero: calm. But that is the mean of two winds in opposite directions. Somewhere between the stations the wind turns round. If the two blow towards each other, the air there has nowhere to go but up. If they blow away from each other, air has to come down between them. If they pass each other, there is a line on which the wind changes sides, sometimes within a short way. None of the three is a calm. *A mean of two arrows can only stand for the field if the field changes little on the way.*

**Check.** (c): 16.3² + 9.4² = 354 = 18.8² ✓.

**Answer:** (a) (18.8, 6.8) and (18.8, −6.8). (b) 18.8 knots, from 270 degrees. (c) 16.3 against, 9.4 across from the right. (d) It says from the south, right is from the north with 9.8 knots. (e) Zero, but between the stations the wind turns round.

</details>

**10.** *A thousand figures and one field.* In a computer game a thousand figures have to walk to the goal G. They move from square to square, up, down, left or right, and not through walls. This is the map:

| | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| **A** | · | · | · | · | · |
| **B** | · | wall | wall | wall | · |
| **C** | · | · | · | wall | G |
| **D** | · | · | · | wall | · |

- (a) First idea: each figure always goes in the direction in which the goal lies. What happens to a figure on C3?
- (b) Second idea: write into each square how many steps it is from the goal. Begin with 0 at G and go on outwards.
- (c) Draw into each square an arrow to a neighbour with a smaller number. Where do you have a choice?
- (d) Why can no figure ever get stuck in this field, whatever the map looks like?
- (e) Why is this better than looking for a way for each of the thousand figures?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The numbers are a height, the arrows go downhill. It is a gradient field on a chessboard.

(a) The goal lies exactly to the right. The figure walks against the wall C4 and stays there. *The field has a hollow that is not the goal.*

(b) From G to B5 and D5 it is 1, to A5 it is 2, and so on along the top and down on the left side:

| | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| **A** | 6 | 5 | 4 | 3 | 2 |
| **B** | 7 | wall | wall | wall | 1 |
| **C** | 8 | 9 | 10 | wall | 0 |
| **D** | 9 | 10 | 11 | wall | 1 |

C3 is two squares from the goal as the crow flies, and ten steps on foot.

(c) The arrows:

| | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| **A** | → | → | → | → | ↓ |
| **B** | ↑ | wall | wall | wall | ↓ |
| **C** | ↑ | ← | ← | wall | G |
| **D** | ↑ | ↑ | ↑ | wall | ↑ |

There is a choice at D2 (up to 9 or left to 9) and at D3 (up to 10 or left to 10).

(d) A square with the number n was reached from a neighbour with n − 1. So this neighbour exists, for every square except the goal. The height has no hollow besides the goal, *because of the way in which it was made*. Only squares without any number, behind a closed wall, are lost, and from there no way leads out anyway.

(e) The numbers are written once, for all. After that each figure only looks at its own square. For a thousand figures one does the work of about one.

**Check.** Neighbouring numbers never differ by more than 1. If you find a jump of 2 or more without a wall between, one of the numbers is wrong.

**Answer:** (a) It stands at the wall for ever. (b) C3 has 10, D3 has 11, A1 has 6. (c) At D2 and D3. (d) Each number n has a neighbour with n − 1. (e) One field serves all.

</details>

### Stretch

**11.** *A source and a sink.* Water comes out at (1, 0) and is sucked in at (−1, 0), equally strong. The source alone would have the field (x, y)/r², with r measured from it, and the sink the opposite.

- (a) Find the arrow at (10, 0) and at (0, 10).
- (b) A single source has the strength 1/r. By (a), how does the pair fall with the distance?
- (c) Far away the two almost cancel. Show with a derivative that what is left is close to $$\tfrac{2}{r^4}(x^2 - y^2,\ 2xy)$$.
- (d) How long is this arrow? At which angle does it point, at a place in the direction θ?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At (10, 0): the source is 9 away, the sink 11. 1/9 − 1/11 = 0.0202, away from the pair. At (0, 10): from the source the arrow is (−1, 10)/101, from the sink −(1, 10)/101. The sum is (−2, 0)/101 = (−0.0198, 0). It points to the left, from the source to the sink.

(b) At the distance 10 there are 0.02 = 2/10². One source has 0.1 there. In general, on the axis, 1/(x − 1) − 1/(x + 1) = 2/(x² − 1). So it falls like 2/r², one power faster.

(c) Call the field of a source at the origin **G**(x, y) = (x, y)/r². The source at (1, 0) gives **G**(x − 1, y), the sink −**G**(x + 1, y). The difference of two neighbouring values is about the derivative times the step, here the step −2 along x:

$$-2\,\frac{\partial \mathbf G}{\partial x}$$

By the quotient rule ∂/∂x of x/r² is (r² − 2x²)/r⁴ = (y² − x²)/r⁴, and ∂/∂x of y/r² is −2xy/r⁴. Times −2 this is 2(x² − y², 2xy)/r⁴ ✓.

(d) With x = r cos θ and y = r sin θ: x² − y² = r² cos 2θ and 2xy = r² sin 2θ. So the arrow is 2/r² · (cos 2θ, sin 2θ). Its length is 2/r² *in every direction*, and it points at the angle 2θ. If you walk once round the pair, the arrow turns twice. Turn each single arrow by a quarter, and source and sink become the two wires of Problem 6. So they fade like 1/r² as well: 2 · 0.01/1² = 0.02 microtesla at 1 metre.

**Check.** θ = 90° gives 2θ = 180°, to the left ✓, with 0.02 against the exact 0.0198.

**Answer:** (a) (0.0202, 0) and (−0.0198, 0). (b) Like 2/r². (c) It is −2 times the derivative of the single field along x. (d) 2/r² long, at the angle 2θ.

</details>

**12.** *The border of the well.* Take the well of Example 2 with a = 9.55, so that **v** = 0.2[(1, 0) − a(x, y)/r²]. Let φ be the angle of the place (x, y), counted from east against the clock, from 0 to π on the northern side.

- (a) Show that along each field line the number y − aφ keeps its value. *(φ changes at the rate (x y′ − y x′)/r².)*
- (b) The border goes through the place where the water stands still. What is its equation? How far north does it lie far to the west?
- (c) How wide is the strip at the well itself?
- (d) A drop comes from far in the west, 40 metres north of the well's line. How far north does it pass the well, and where does it go in the end?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Let the drop move with x′ = 0.2(1 − ax/r²) and y′ = −0.2ay/r². Then

$$\begin{aligned} x\,y' - y\,x' &= 0.2\left(-\frac{axy}{r^2} - y + \frac{axy}{r^2}\right) \\[4pt] &= -0.2\,y \end{aligned}$$

So φ′ = −0.2y/r², and aφ′ = −0.2ay/r². This is exactly y′. So (y − aφ)′ = 0.

(b) At (a, 0) both y and φ are 0. So on the northern border y = aφ. Far in the west φ goes to π, and y goes to 9.55 · 3.1416 = 30.0. This is the 30 of Example 2, found there by counting.

(c) At the well φ = π/2, so y = 9.55 · 1.5708 = 15.0. To the south it is the same. The strip is 30 metres wide there, half as wide as far away.

(d) Its number is 40 − 30 = 10. When it passes the well, φ = π/2, and y = 10 + 15 = 25. Far in the east φ goes to 0, and y goes to 10. So it ends 30 metres further to the south than it began, for the water that is missing has to be replaced from the sides.

**Check.** Between 30 and 40 in the west flow 0.2 · 10 = 2 square metres a day. In the east the same drops lie between 0 and 10, again 10 metres wide ✓. Nothing has been lost.

**Answer:** (a) (y − aφ)′ = 0. (b) y = 9.55φ, and 30 metres. (c) 30 metres. (d) At 25 metres, and in the end 10 metres north of the line.

</details>

**13.** *Every linear field has two parts.* Let F(x, y) = (x + 3y, −x − 2y). It is a matrix times the place: F = A**x**.

- (a) Write A as the sum of a symmetric matrix S and a matrix W with $$W^{\mathsf T} = -W$$.
- (b) Show that S**x** is the gradient of a height, and find it.
- (c) What does the field W**x** look like?
- (d) For which matrices A does the whole field A**x** have a height?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$A = \begin{pmatrix}1&3\\-1&-2\end{pmatrix}$$. Take half the sum and half the difference of A and its transpose:

$$S = \begin{pmatrix}1&1\\1&-2\end{pmatrix}\qquad W = \begin{pmatrix}0&2\\-2&0\end{pmatrix}$$

(b) S**x** = (x + y, x − 2y). From $$V_x = x + y$$ comes V = ½x² + xy + g(y), and then $$V_y = x + g'(y)$$ must be x − 2y. So g = −y², and V = ½x² + xy − y². (By lesson 13.5 this is $$\tfrac12\,\mathbf x^{\mathsf T} S\,\mathbf x$$.)

(c) W**x** = (2y, −2x) = 2(y, −x). It is a pure turning with the clock, twice as fast as the wheel of Step 3.

(d) If W = 0, there is a height by (b). If W is not 0, there is none: if there were a height for A**x**, then the difference A**x** − S**x** = W**x** would have one too, and a wheel has none. So exactly the symmetric matrices. That is the condition that the two numbers off the diagonal are equal.

**Check.** S + W: (1, 3; −1, −2) ✓. And the test of lesson 13.2: ∂P/∂y = 3, ∂Q/∂x = −1, not equal, so there is no height for the whole.

**Answer:** (a) S = (1, 1; 1, −2), W = (0, 2; −2, 0). (b) V = ½x² + xy − y². (c) A wheel that turns with the clock. (d) For the symmetric ones only.

</details>

## In a paper

Oussama Khatib, "Real-Time Obstacle Avoidance for Manipulators and Mobile Robots", *The International Journal of Robotics Research* 5, number 1, Spring 1986.

**The task.** A robot arm is to put its hand somewhere, and there are things in the way. Until then one usually planned the whole way beforehand, free of any collision, and let the arm follow it. The planning took far longer than the movement. If somebody put a box into the way meanwhile, the plan was worth nothing. Khatib wanted a robot that gets out of the way by itself, at every moment, so quickly that no plan is needed.

**The idea.** It stands in the paper in two sentences, in italics:

> The manipulator moves in a field of forces. The position to be reached is an attractive pole for the end effector and obstacles are repulsive surfaces for the manipulator parts.

So one invents a vector field. No magnet and no spring is there. The computer works out the arrow at the place where the hand is just now, and tells the motors to push as if this force were real.

**Count along.** The goal $$\mathbf x_d$$ gets a height like a bowl, equation (11), and the force is minus its gradient:

$$U = \tfrac12 k_p\,(\mathbf x - \mathbf x_d)^2,\qquad \mathbf F = -k_p\,(\mathbf x - \mathbf x_d)$$

It is a spring that pulls towards the goal. Each obstacle gets a hill, equation (17). Here ρ is the shortest distance to the obstacle, and beyond the distance ρ₀ the hill is over:

$$U_O = \begin{cases} \tfrac12\,\eta\left(\frac1\rho - \frac1{\rho_0}\right)^2 & \text{if } \rho\le\rho_0 \\[4pt] 0 & \text{if } \rho>\rho_0 \end{cases}$$

The numbers η and $$k_p$$ say how strong each is. The paper names no values. Take $$k_p$$ = 1, ρ₀ = 1 and η = 1.125, all in metres and newtons.

**Work it.** Four questions, with paper and pencil:

- (a) Find the force that belongs to the hill. The paper prints it as (18).
- (b) How strong is it at the distances 1, 0.5 and 0.25?
- (c) A long straight wall stands between the robot and the goal. The goal is 4 metres behind the front of the wall. Where does the robot come to rest? What happens if it is moved a little along the wall?
- (d) Now there is no wall, but a round pillar with the radius 1, and the goal is again 4 metres behind its front. The robot comes exactly along the middle line. Where does it stop? What happens if it is moved a little to the side?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The chain rule, from outside to inside. The outer square gives $$\eta\left(\tfrac1\rho - \tfrac1{\rho_0}\right)$$, the inside gives −1/ρ², and then comes the gradient of ρ. With the minus sign of the force:

$$\mathbf F_O = \eta\left(\frac1\rho - \frac1{\rho_0}\right)\frac1{\rho^2}\,\nabla\rho$$

That is (18). The gradient of a distance has the length 1 and points straight away from the obstacle. So this is a pure direction with a strength in front of it, as in Step 5.

(b) At 1: 0. The force begins gently, without a jump. At 0.5: 1.125 · (2 − 1) · 4 = 4.5. At 0.25: 1.125 · (4 − 1) · 16 = 54. Near the obstacle it grows without limit.

(c) At the distance ρ in front of the wall the goal is 4 + ρ away and pulls with 4 + ρ. At ρ = 0.5 this is 4.5, and the wall pushes back with 4.5. *There it stands.* Move it along the wall by y. The wall still pushes straight back, and the goal pulls it back by y towards the old place. And straight ahead? Nearer to the wall the wall wins, further away the goal wins, so there too it comes back. The place is a hollow from every side. It holds the robot fast.

(d) On the middle line everything is the same: it stops at 0.5 in front of the pillar, 1.5 from the centre. Now move it to the side by y. The goal pulls it back by y. But the pillar pushes away from its *centre*, and this arrow leans to the side: 4.5 · y/1.5 = 3y. Together 2y *away* from the middle line. So this place is a saddle. The smallest disturbance, and the robot slides round the pillar and arrives.

{% include figure.html name="vf-robot" caption="The invented field at work. Left: before a straight wall every way ends at the same place, half a metre in front of it. Right: before a round pillar the robot slides off to one side and reaches the goal. The hollow dots are the places where the arrow is zero." %}

</details>

**What came out.** On two computers of the seventies the motors of a real robot arm got a new command 225 times a second, and the arm moved out of the way of things that a camera saw. The author also says where it ends: "In a cluttered environment, local minima can occur in the resultant potential field. This can lead to a stable positioning of the robot before reaching its goal." The reason is given as well: the approach has "a *local* perspective of the robot environment". An arrow knows nothing about the other side of the wall.

**Read closely.** Three things.

First, *the environment need not be cluttered.* By (c) one flat wall is enough, and by (d) one round pillar is not. What counts is not how many things stand around. It is how the obstacle is bent. The wall gives no push to the side at all, so the pull of the goal holds the robot in its place. The pillar pushes to the side more strongly than the goal pulls back.

Second, the paper says that the whole height "attains its zero minimum" at the goal. *That is only true if the goal is further than ρ₀ from every obstacle.* Put the goal half a metre in front of a wall. With our numbers the wall pushes with 4.5 there. The robot comes to rest where ρ − 0.5 = 1.125(1/ρ − 1)/ρ², and this is at ρ = 0.83, a third of a metre from the goal. It never gets there. But the distance ρ₀ cannot simply be made small. The paper says that it depends on the speed of the hand and on how fast it can brake.

Third, an obstacle is put together from simple bodies, and by (23) their forces are *added*. So if somebody describes the wall as two boxes, one covering the other, it pushes twice as hard, and the robot stops at 0.59 metres instead of 0.5. The field does not belong to the wall. It belongs to the description of the wall.

**Four things for a reader.**

- A formula with "if" has a seam. Go there first: does the force jump at ρ₀, or does it begin at 0?
- Of an invented field ask where it is zero, and how it looks around each of these places. Hollow or saddle decides everything.
- When authors name a limit, look for the smallest example that shows it. Here it is a single wall, and then one understands the reason too.
- Ask what the authors do about the limit. Here a higher level is to look at the whole map and choose "intermediate goals", and the field only leads from one to the next. Many robots are still built in these two layers. Problem 10 shows the other way out: a height that is made from the whole map has no hollow besides the goal.

## In code

Optional. Nothing later depends on it.

The program follows the arrows of Example 2 with small steps of a fixed length on the map. It starts 20 kilometres upstream and checks which drops end in the well. By halving it finds the border, and it compares this with the count: stream of the well divided by stream of the ground. Note the line `add`: a sum of fields is again a field.

```python
"""Follow the arrows of a field: which water ends in the well?"""

import math

STREAM = 0.2  # cubic metres a day through each square metre
DEPTH = 10  # metres of sand that carry water


def even(u):
    return lambda x, y: (u, 0.0)


def well(pumped, x0=0.0, y0=0.0):
    """The pull of a well that takes `pumped` cubic metres a day."""
    c = pumped / DEPTH / (2 * math.pi)

    def arrow(x, y):
        dx, dy = x - x0, y - y0
        rr = dx * dx + dy * dy
        return -c * dx / rr, -c * dy / rr

    return arrow


def add(*fields):
    return lambda x, y: tuple(sum(p) for p in zip(*(f(x, y) for f in fields)))


def follow(field, x, y, wells):
    """Walk along the arrows. True if the way ends in a well."""
    for _ in range(20000):
        near = min(math.dist((x, y), w) for w in wells)
        if near < 0.05:
            return True
        if x > 200:
            return False
        step = min(near / 20, 2.0) if x > -100 else near / 200
        p, q = field(x, y)
        size = math.hypot(p, q) or 1.0
        mx, my = x + step / 2 * p / size, y + step / 2 * q / size
        p, q = field(mx, my)
        size = math.hypot(p, q) or 1.0
        x, y = x + step * p / size, y + step * q / size
    return True  # it stands still between stream and well


def border(field, wells, start=-20000.0):
    """Half the width of the strip that is caught, far away."""
    low, high = 0.0, 200.0
    while high - low > 0.01:
        middle = (low + high) / 2
        if follow(field, start, middle, wells):
            low = middle
        else:
            high = middle
    return low


if __name__ == "__main__":
    print("pumped    still water    half width    half width")
    print("a day     behind well    by arrows     by counting")
    for pumped in (60, 80, 120, 200):
        field = add(even(STREAM), well(pumped))
        still = pumped / DEPTH / (2 * math.pi * STREAM)
        half = border(field, [(0.0, 0.0)])
        count = pumped / DEPTH / STREAM / 2
        print(f"{pumped:4d} {still:13.2f} m {half:11.1f} m {count:11.1f} m")
```

It prints:

```text
pumped    still water    half width    half width
a day     behind well    by arrows     by counting
  60          4.77 m        15.0 m        15.0 m
  80          6.37 m        20.0 m        20.0 m
 120          9.55 m        30.0 m        30.0 m
 200         15.92 m        50.0 m        50.0 m
```

The two last columns agree. The first is found by following hundreds of arrows, the second by one division.

**Your turn.** Somebody has two small pumps instead of one large one, each for 60 cubic metres a day. They are to stand in one line across the stream. If they stand too far apart, dirty water slips through between them. Find out by trying at which distance this begins. Then find it by thinking: on the middle line, where is the pull of both wells back to the west the strongest?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
if __name__ == "__main__":
    print("two wells, 60 cubic metres a day each")
    print("apart     a drop in the middle    half width")
    for apart in (4, 8, 9.4, 9.7, 14):
        places = [(0.0, apart / 2), (0.0, -apart / 2)]
        field = add(even(STREAM), *(well(60, *w) for w in places))
        caught = follow(field, -300.0, 0.001, places)
        half = border(field, places)
        word = "ends in a well" if caught else "slips through"
        print(f"{apart:4.1f} m    {word:16s} {half:13.1f} m")
    print(f"the gap opens at {60 / DEPTH / (math.pi * STREAM):.2f} m")
```

```text
two wells, 60 cubic metres a day each
apart     a drop in the middle    half width
 4.0 m    ends in a well            30.0 m
 8.0 m    ends in a well            30.0 m
 9.4 m    ends in a well            30.0 m
 9.7 m    slips through             30.0 m
14.0 m    slips through             31.2 m
the gap opens at 9.55 m
```

A drop on the middle line, x metres behind the wells, is pulled back by both with 2c · x/(x² + b²), if each well is b away from the line and c = q/(2π). This is strongest at x = b, where it is c/b. If c/b is smaller than the stream U, nothing stops the drop. So the gap opens at b = c/U, that is at the distance 2b = q/(πU) = 6/(0.2π) = 9.55 metres.

Look at the last column too. As long as there is no gap, both wells together catch the same 60 metres as one large well. At 14 metres apart the outer borders are 62.4 metres apart, but 2.4 metres in the middle slip through. *The sum stays 60.* No arrangement of the wells can change it, because 120 cubic metres a day are 120 cubic metres a day.

</details>
