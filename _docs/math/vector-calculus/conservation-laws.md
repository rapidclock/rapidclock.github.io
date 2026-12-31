---
title: "Conservation Laws"
description: "On an open road, with no accident and no roadworks, a traffic jam stands. Half an hour later it is seven kilometres further back, although no car has ever driven backwards. What moves there? You find out by counting: what goes in must come out, or it is still there. This one sentence, written for a very small place, is the continuity equation. Together with a second sentence, about what makes things flow, it gives the heat equation, the wave equation and the law of a crowd. With it you find out how thick an animal can be without blood, which side of a wall wants the insulation, why a flood comes hours before its water, and how to count atoms with a microscope. In the paper it proves why a machine that makes pictures works."
level: Beginner
time: 5 h
math: true
prereqs:
  - /math/vector-calculus/the-integral-theorems/
  - /math/differential-equations/partial-differential-equations/
  - /math/multivariable-calculus/chain-rule-in-several-variables/
next:
  - /math/vector-calculus/maxwells-equations/
---

## The problem

Sunday evening, a long straight road, one lane in each direction. You drive 90 kilometres an hour, like everybody else. Then brake lights. You stand. Some minutes later the car in front of you starts, you start, and soon you drive 90 again. You look out for the reason: an accident, roadworks, a slow tractor. There is nothing.

The traffic service watches the same evening from above. At 18:00 it reports: *jam of 2.1 kilometres, its head is at kilometre 62*. At 18:30 the last car of the jam starts. That happens at kilometre 54.5. Nobody has turned round. *Every single car has only ever moved forwards.*

{% include figure.html name="bb-jam" caption="The road runs to the right and the time upwards. Each thin line is one car. Where it is upright the car stands. The jam is the shaded strip, and it leans to the left." %}

This is no invention. In 2008 a group of Japanese physicists published an experiment. They let 22 cars drive round and round on a ring of 230 metres and asked the drivers to keep one steady speed. For a while it went well. Then a small unevenness grew: one car a little slower, the next one slower still, and in the end some cars stood. The authors write: "a jam cluster appears and propagates backward like a solitary wave with the same speed as that of a jam cluster on a highway". On real roads that speed has been measured again and again since the 1960s. It is about 15 kilometres an hour.

So here are the questions.

- What is it that moves backwards, if no car does? And why at 15 kilometres an hour?
- You reach the end of the jam at 18:00. How long will you stand?
- When is it over?

You can answer all three with a pencil. You need no knowledge of drivers, only the art of counting. The same art, applied to a very small place, gives the most important equations of physics.

## Building the idea

### Step 1: Count at two bridges

Put one observer on a bridge A and another one on a bridge B, some kilometres further on. There is no exit in between. Each counts the cars that pass underneath. In one hour 1,350 cars go in at A, and 1,800 come out at B.

What has happened between the bridges? You cannot see it, and you need not. There are now 450 cars fewer than before.

> What goes in must come out, or it is still there.

That is all. A car does not dissolve, and none is born on the road. As a formula, with N for the number of cars between the bridges:

$$\frac{dN}{dt} = \text{in} - \text{out}$$

It is the budget of lesson 15.11. What is new is that we are going to ask it for *every* pair of bridges, however close together.

In lesson 16.5 you had the same thought in space: what comes out must have been made inside. There nothing piled up. Now something may.

### Step 2: Stock and flow

Two numbers describe the road at each place.

- The **stock** u says how much there is, per kilometre. In a jam a car needs 7 metres with its gap, so u = 140 cars per kilometre.
- The **flow** q says how much passes, per hour. That is what the observer on the bridge writes down.

They are not the same, and the jam shows it best. *There the stock is the highest of all, and the flow is 0.* And on an empty road the flow is 0 too.

How do they belong together? Stand on the bridge, and let everybody drive with the speed v. Which cars pass in the next hour? Those that are now less than v kilometres away. There are u on each kilometre. So

$$q = u\,v$$

In lesson 16.4 you found this for plankton and a net. Look at the three parts of the road:

| part | stock u | speed v | flow q |
| --- | --- | --- | --- |
| behind the jam | 15 | 90 | 1,350 |
| in the jam | 140 | 0 | 0 |
| ahead of it | 20 | 90 | 1,800 |

The last line needs a word. At the head of a jam the cars start one after the other. Seen from a bridge a little further on, they pass by about every two seconds, and that makes 1,800 an hour. Where cars leave a real jam, one counts about as many.

### Step 3: A border that walks

The jam has two borders: the *head*, where cars start, and the *tail*, where cars arrive. Take the head. How fast does it move?

Let its speed be c, counted forwards. Watch a piece of road that contains the head, for one hour (or for a thousandth of an hour, it makes no difference). Let the left side have the stock $$u_1$$ and the flow $$q_1$$, and the right side $$u_2$$ and $$q_2$$. In this hour the border walks c kilometres. On these c kilometres there was the stock $$u_2$$, and now there is the stock $$u_1$$. So the piece has gained $$c\,(u_1 - u_2)$$ cars.

And by counting at the two ends it has gained $$q_1 - q_2$$. The two must be equal:

$$c = \frac{q_1 - q_2}{u_1 - u_2}$$

{% include figure.html name="bb-border" caption="A border that walks. Above: now. Below: an hour later. On the piece in the middle the stock on the right has been replaced by the stock on the left. The cars for it must have come in at the left end, or have failed to go out at the right." %}

*The speed of a border is the jump of the flow, divided by the jump of the stock.* Nothing about drivers has been used. It holds for water, for grain on a belt and for people in a corridor.

Now put in the numbers. At the head the jam is on the left:

$$c = \frac{0 - 1800}{140 - 20} = -15 \text{ km/h}$$

At the tail the jam is on the right:

$$c = \frac{1350 - 0}{15 - 140} = -10.8 \text{ km/h}$$

Both are negative. **The jam moves backwards because it loses cars in front and gains them behind.** It is a place, not a thing. At 18:30 not one of the cars is in it that were in it at 18:00.

There are your answers. The head runs back at 15 and the tail at 10.8 kilometres an hour. So the jam gets shorter by 4.2 kilometres an hour, and 2.1 kilometres are used up in *half an hour*. By then the head is 15 · ½ = 7.5 kilometres further back. And you? You stand still at kilometre 59.9, and the head comes towards you from kilometre 62 with 15 kilometres an hour. It needs 2.1/15 hours. That is **8.4 minutes**.

You can also see what the 15 *is*. In the standing row the news "the one in front of me has started" jumps from car to car, 7 metres at a time. At 15 kilometres an hour it needs 1.7 seconds for each jump. That is how long a driver takes to see it, to believe it and to start. *What runs backwards is the news.*

(A small riddle for a check: from the row, 15 · 140 = 2,100 cars start in an hour. But on the bridge only 1,800 pass. Where are the other 300? They are on the road in between, which gets longer by 15 kilometres in this hour and carries 20 on each.)

### Step 4: The same sentence for a very small place

So far there were two bridges. Now make a list of the whole road. Cut it into cells and write down two rows of numbers: the stock *in* each cell and the flow *across* each border between two cells.

{% include figure.html name="bb-cells" caption="A ledger. In the boxes: how much is there. On the borders: how much goes across in one minute. Below: what each box will hold a minute later." %}

Each cell gets what crosses its left border and loses what crosses its right border. The first one had 40, gets 12 and gives 9, so it has 43. The second has 30 + 9 − 14 = 25. Go on, and compare the totals: 150 before and 157 after. The road as a whole has gained 7, and that is 12 − 5, *what went in at the far left less what went out at the far right*. All borders in the middle have cancelled, as in lesson 16.5: what one cell loses is what the next one gains.

Make the cells thinner. In a cell of the length Δx the amount is u Δx. In the short time Δt it changes by

$$\big(q(x) - q(x + \Delta x)\big)\,\Delta t$$

Divide by Δx and by Δt, and let both go to 0. On the left stands the rate of the stock, and on the right minus the slope of the flow:

$$u_t = -q_x$$

(A small letter below means a partial derivative, as before.) In words: *where the flow grows along the way, more goes out than comes in, and the stock falls.* If something is made on the way, or taken away, add a term s for what is made per kilometre and hour:

$$u_t + q_x = s$$

This is the **continuity equation**, and an equation of this form is called a **conservation law**. The name says what the case s = 0 means: the thing itself is neither made nor destroyed.

Do not think that it says no more than "the total stays the same". It says much more. Suppose that ten cars vanished at one place, and in the same moment ten cars appeared a hundred kilometres away. The total would be the same. But no bridge in between would ever have counted them. *The continuity equation forbids that. What gets from here to there must pass every place on the way.*

{% include figure.html name="bb-hop" caption="Both rows keep the total. In the upper one the heap has jumped, and the bridge in the middle has counted nothing. The continuity equation allows only the lower one." %}

### Step 5: In space

In a room things flow in all directions, so the flow is a field **q** (an arrow at each place). Take any region. What is inside changes by what comes in through the skin and by what is made:

$$\begin{aligned} \frac{d}{dt}\iiint u\,dV &= -\oiint \mathbf q\cdot\mathbf n\,dA \\[4pt] &\quad + \iiint s\,dV \end{aligned}$$

The minus stands there because **n** points outwards. By Gauss' theorem from lesson 16.5, the flow out through the skin is the total of div **q** inside. All three are now integrals over the same region. As the region may be as small as you like, the same must hold at each place:

$$u_t + \operatorname{div}\mathbf q = s$$

The divergence says how much more goes out of a small place than comes in, per volume. Now you see what happens then: *the stock falls at just that rate.*

If everything is carried along by a wind or a stream **v**, then **q** = u**v**, and there are two ways to look at it.

*Stay where you are*, on the bridge. Then $$u_t = -\operatorname{div}(u\mathbf v)$$. By the product rule this has two parts: $$-\mathbf v\cdot\nabla u$$, because other water comes by, and −u div **v**, because the water itself spreads.

*Ride along*, in a boat that drifts. By the chain rule of lesson 13.4 the change that you see is $$u_t + \mathbf v\cdot\nabla u$$. So for you only the second part is left:

$$\left(\frac{du}{dt}\right)_{\text{riding along}} = -u\,\operatorname{div}\mathbf v$$

This is the four floats once more. If the patch between them grows by 2 per cent a second, the oil on each square metre gets less by 2 per cent a second. And if div **v** = 0, as in water, and the dye is only carried, *what you see from the boat stays the same for ever*, while the people on the bridge see dark water and clear water go by.

### Step 6: The second sentence. Why does it flow?

Now a warning. The continuity equation is *one* equation, but it has *two* unknowns, u and q. It can tell you nothing about the future until somebody says how the flow comes about. That second sentence does not come from mathematics. It comes from looking. We shall call it the **rule of the flow**.

**Rule 1: carried along.** If a steady stream carries everything with the speed v, then q = vu, and

$$u_t = -v\,u_x$$

Every shape f(x − vt) solves it. It runs along and keeps its form.

**Rule 2: downhill.** Heat flows from warm to cold, and the more, the steeper it is. Ink wanders from where there is much to where there is little. That was Fourier's sentence in lesson 15.10, and for ink it is called **Fick's law**:

$$q = -D\,u_x$$

Put it into $$u_t = -q_x$$, and the two minus signs cancel:

$$u_t = D\,u_{xx}$$

*There is the diffusion equation.* In lesson 15.10 it came from slices of a roast that look at their neighbours. Now you can write it down in two lines, and you know which line is certain and which one is experience. In space it is just as short: **q** = −D ∇u, and the divergence of the gradient is the Laplacian, so $$u_t = D\,\nabla^2 u$$.

{% include figure.html name="bb-downhill" caption="Above: a stock with one hill. Below: its flow. It is strongest where the hill is steepest and 0 at the top. Between the two extremes the flow grows to the right. There more goes out than comes in, and the hill sinks." %}

**Rule 3: both.** A plume in a river is carried and spreads at the same time. The flows add up, so $$u_t = -v\,u_x + D\,u_{xx}$$.

**At rest.** If nothing changes any more, $$u_t = 0$$. That does *not* mean that nothing flows. It means that the books are balanced at each place. Where nothing is made or eaten, as much comes in as goes out, and in one dimension the flow is then the same everywhere. Where something is made, the flow has to take it away: $$q_x = s$$. In space this is div **q** = s, and with rule 2 $$-D\,\nabla^2 u = s$$. It is called **Poisson's equation**. Without anything being made it is Laplace's equation: each place is the mean of its neighbours.

*Which quantity is the stock?* For cars and ink there is no doubt. For heat there is a trap. What is kept is not the temperature but the *heat*. A cubic metre of brick holds C joules for each degree, so the stock is CT, and Fourier's sentence is q = −K $$T_x$$ with the temperature. Together:

$$C\,T_t = (K\,T_x)_x$$

If K is the same everywhere, you can pull it out and get D = K/C. In a wall of two layers you cannot.

### Step 7: Two ledgers make a wave

Where does the wave equation belong? Take a long canal with the depth H of still water. Let h be how much higher the water stands at a place than usual, and w its speed along the canal.

*First ledger: the water.* On one metre of the canal (and one metre of its width) there is an extra stock h. What flows is the whole depth, with the speed w, so q = Hw. (For small waves the h in the depth does not matter.) So

$$h_t = -H\,w_x$$

*Second ledger: the push.* Where the surface slopes, the higher side presses more. Take a slice of the water with the length dx. On its one side the surface stands higher by $$h_x\,dx$$, so at every depth the pressure is larger there by ρg $$h_x\,dx$$ (Example 1 of lesson 16.5). Behind each square metre of the slice stands the mass ρ dx. Divide the push by the mass: the water gets faster by g $$h_x$$ each second, downhill:

$$w_t = -g\,h_x$$

Each one feeds the other: a hill makes the water run, and running water makes a hill further on. Differentiate the first by t and the second by x. Both contain $$w_{xt}$$. Take it out:

$$h_{tt} = g H\,h_{xx}$$

*That is the wave equation*, with c = √(gH). In the first stage you got this formula for tsunamis from the units alone, with an unknown number in front. Now you know that the number is 1. For Lake Geneva it was given to you in lesson 15.10.

So the three great equations of Stage 15 are all the same bookkeeping:

> One stock that flows downhill spreads. Two stocks that drive each other run. And when all is quiet, each place is the mean of its neighbours.

### Step 8: When the flow depends on the crowd

Back to the road. There the rule of the flow is neither "carried" nor "downhill". A driver looks at the gap in front. On a nearly empty road each drives 90, and the flow grows with the stock. When it gets crowded, everybody slows down, and the flow falls again. So q is a function of u, with a top:

{% include figure.html name="bb-rule" caption="The rule of the road: flow against stock, drawn through the three states of Step 2. The slope of the line from the origin to a point is the speed of the cars there. The slope of the line that joins two points is the speed of the border between them." %}

Then $$q_x = q'(u)\,u_x$$ by the chain rule, and the continuity equation becomes

$$u_t + q'(u)\,u_x = 0$$

Compare it with rule 1. It looks like "carried along", but the speed is q′(u), the slope of the *curve*. It is not the speed v of the cars, which is the slope of the line from the origin. *A small change, a gap or a brake light, does not travel with the cars. It travels with q′(u).* To the left of the top this slope is 90, and news runs forwards with the cars. To the right of it the slope is −15, and news runs **backwards**, while each car still goes forwards. There is our 15 again.

Something else is new. The speed of the news depends on u itself. So the parts of one hump run at different speeds. Its loose edges run forwards, and its dense middle falls behind or even runs back. The hump leans over, and the side of the arriving cars gets steeper and steeper, until there is a jump. *That is how a smooth crowd makes a wall.* From then on the law with the derivatives says nothing at this place, since a jump has no slope. But the counting of Step 3 still works, and it gives the speed of the wall: the slope of the line that joins the two sides.

{% include figure.html name="bb-steep" caption="A soft hump of traffic on a road that follows a round rule, at three moments. The dense middle cannot keep up with the loose edges. The side of the arriving cars becomes a wall, and the other one gets flatter." %}

You now have the complete table:

| flow q | the law becomes | what you see |
| --- | --- | --- |
| vu | $$u_t + v\,u_x = 0$$ | runs, keeps its form |
| $$-D\,u_x$$ | $$u_t = D\,u_{xx}$$ | spreads and sinks |
| q(u) | $$u_t + q'(u)\,u_x = 0$$ | leans over, makes walls |
| two | $$h_{tt} = c^2 h_{xx}$$ | runs both ways |

{% include viz.html type="function-plot" family="ledger" caption="A road of cells and its ledger. The bars show the stock, and the arrows above them show the flow across some of the borders. Choose the rule of the flow and let the time run. The total never changes, except by what goes in and out at the two ends." %}

*Try it:* start with rule 1. The block runs to the right and keeps its form. (If its edges look a little soft, that is the fault of the cells and not of the law.) With rule 2 it sinks and spreads to both sides. Then take rule 3, the road. The block is a jam. Watch it move to the left and get shorter, although no arrow points to the left. At each moment you can check the books: the start, plus what came in, less what went out, is what is there.

## Where the formula comes from

**From every region to every place.** In Step 5 three integrals over the same region stood side by side. Bring all to the left:

$$\iiint \big(u_t + \operatorname{div}\mathbf q - s\big)\,dV = 0$$

This holds for *every* region. Suppose that the bracket were positive at some place, for instance 0.3. If it is continuous, it is still more than 0.2 in a small ball round this place. Then its integral over this ball would be positive, and not 0. So the bracket cannot be positive anywhere, and not negative either. It is 0 everywhere.

Two things were used here, and both can fail. The bracket had to be continuous, and the region could be chosen freely. A total that is 0 for *one* region says nothing about the places in it. And where the stock jumps, there is no $$u_t$$ and no $$q_x$$. *The statement about regions is the stronger one.* It holds even at a jump, and Step 3 took the speed of a border from it.

**A border as the limit.** You can see how the two fit together. Let the jump be a very steep but smooth passage from $$u_1$$ to $$u_2$$ that runs with the speed c and keeps its form, so u = f(x − ct) and q = g(x − ct). Then $$u_t + q_x = 0$$ says −cf′ + g′ = 0. So g − cf is the same number on the whole passage, and its two ends give $$q_1 - c\,u_1 = q_2 - c\,u_2$$. That is the formula for c, however steep the passage is.

**Riding along.** Let **x**(t) be the way of the boat, with **x**′ = **v**. By the chain rule the stock that you see on board changes at the rate

$$\frac{d}{dt}\,u(\mathbf x(t), t) = u_t + \mathbf v\cdot\nabla u$$

Write out div(u**v**) by the product rule, one direction after the other: it is **v** · ∇u + u div **v**. So with $$u_t = -\operatorname{div}(u\mathbf v)$$ only −u div **v** is left. Physicists write a capital D for this derivative on board, Du/Dt.

**What falls although the total stays.** Take rule 2 between two closed ends, so that nothing goes in or out. The total ∫u dx is constant. Now look at ∫u² dx, a measure of how unevenly the stock lies about:

$$\begin{aligned} \frac{d}{dt}\int u^2\,dx &= \int 2u\,u_t\,dx = \int 2u\,D\,u_{xx}\,dx \\[4pt] &= -2D\int (u_x)^2\,dx \end{aligned}$$

The last step is integration by parts, and the ends give nothing because $$u_x = 0$$ there. The result is never positive, and it is 0 only if u is flat. *So the unevenness can only fall.* That is why ink spreads and never gathers again, although the law knows nothing about ink. With rule 1 the same calculation gives 0: whatever is only carried along keeps its unevenness.

**Who found it.** Leonhard Euler wrote down the continuity equation for flowing water and air in the 1750s, with the three partial derivatives. Joseph Fourier used the balance for heat, in the book of 1822 that you met in lesson 15.10. Adolf Fick carried it over to salt in water in 1855. And the walking borders on the road were described in 1955 by James Lighthill and Gerald Whitham, two mathematicians who treated floods in rivers in the same way, and independently in 1956 by Paul Richards.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Draw two bridges. In less out is what is added in between: dN/dt = in − out. Make the piece short and divide by its length: $$u_t = -q_x$$, or in space $$u_t + \operatorname{div}\mathbf q = s$$. Then ask for the second sentence: *why does it flow?* Carried: q = vu. Downhill: q = −D $$u_x$$, and out comes the diffusion equation. A crowd: q = q(u), and news runs with q′(u). If something jumps, go back to the two bridges: c = (q₁ − q₂)/(u₁ − u₂).
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: How thick can an animal be without blood?

A flatworm is a small animal that lives in ponds. It has no gills, no heart and no blood vessels. The oxygen creeps in through the skin and wanders on from cell to cell, by diffusion alone. Flatworms are flat, as the name says. Is that a matter of taste?

**Asked.** How thick can a body be, at the most, if oxygen reaches it through both sides by diffusion only?

These are the numbers, from a book on animals. One gram of flatworm uses at least 0.1 cm³ of oxygen an hour. Oxygen moves downhill. We measure the height of the hill, p, as a biologist does: air has p = 0.21 (atmospheres of oxygen), and fresh water that has stood in the air has the same. Then the flow is q = −D $$p_x$$, and for the body of a flatworm D = 0.00002 mm³ of oxygen per second through each mm², if p falls by 1 per millimetre.

**Plan.** The animal is alive and nothing changes: a state of rest, with a flow. The rule is "downhill". And there is a loss everywhere, since each cell eats. So write the budget. But not at a place. Write it for *all that lies deeper than x*. This gives the flow at once.

**Work.** First the units. One gram is about one cm³, that is 1,000 mm³, and 0.1 cm³ are 100 mm³. So each mm³ of the animal uses 0.1 mm³ of oxygen an hour, which is

$$m = \frac{0.1}{3600} = 0.0000278 \text{ per second}$$

Let the body reach from the skin at x = 0 to the middle at x = a. From the other side the same happens, so *nothing crosses the middle*. Look at one mm² at the depth x. All that is eaten below it, down to the middle, must come through it. That is a column of the length a − x:

$$q(x) = m\,(a - x)$$

No differential equation was needed, only the counting. At the skin the flow is largest, and in the middle it is 0.

{% include figure.html name="bb-worm" caption="A cut through a flat body, with the skin above and below. The arrows are the flow of oxygen. It gets weaker from cell to cell, because each one takes its share. The curve on the right is how much oxygen there is at each depth." %}

Now the second sentence, q = −D $$p_x$$. So the slope is $$p_x = -\tfrac{m}{D}(a - x)$$. Add up from the skin, where p = 0.21:

$$p(x) = 0.21 - \frac{m}{D}\left(a x - \frac{x^2}{2}\right)$$

It is a parabola with its lowest point in the middle, and there

$$p(a) = 0.21 - \frac{m\,a^2}{2D}$$

There cannot be less than nothing. So m a²/(2D) must not be more than 0.21, and

$$\begin{aligned} a &\le \sqrt{\frac{2D \cdot 0.21}{m}} = \sqrt{\frac{0.0000084}{0.0000278}} \\[4pt] &= \sqrt{0.302} = 0.55 \end{aligned}$$

in millimetres.

**Close.** The half thickness is at most 0.55 mm, so the whole body is at most **1.1 millimetres** thick. Real flatworms stay well below, at about half a millimetre. They must: water in a pond often holds less oxygen than the air would give it, and an animal that moves needs more.

*Check with other laws.* In the formula a grows with the *root* of D and of 0.21. Give the animal pure oxygen, nearly five times as much, and it could be only a little more than twice as thick. That is the square of lesson 15.10 again: diffusion is quick over a hair's breadth and hopeless over a hand's breadth. So every larger animal needs something that *carries*, rule 1 instead of rule 2, and lets diffusion do only the last tenth of a millimetre. This is what a heart is for. Engineers who grow tissue in a dish meet the same limit, and they meet it sooner, because our warm cells eat much more than those of a flatworm. A lump that gets thicker than some tenths of a millimetre dies in the middle, and so they have to build vessels into it.

### Example 2: Your move. The wall that gets wet inside

An old house has brick walls, 24 centimetres thick. The owners want to add 12 centimetres of insulation. Outside costs a scaffold and changes the front of the house. Inside is cheaper, and one can do it room by room.

It is −10 degrees outside and 20 degrees inside, for weeks. Take the wall surfaces to have these temperatures. The flow of heat is q = −K $$T_x$$, in watts per square metre. Brick has K = 0.8, the insulation 0.04 (watts per metre and degree).

- (a) What is the same in both layers: the temperature, its slope, or the flow? Why?
- (b) How much heat goes through the bare brick wall? And how much through the wall with insulation?
- (c) What is the temperature at the border between brick and insulation, if the insulation is outside? If it is inside?
- (d) The air in the room is half full of water vapour. On everything that is colder than 9.3 degrees this vapour turns into drops. (In the mixed practice of Stage 13 you worked out such a number.) What will happen in one of the two walls, and where?
- (e) The owners say: "For the heating bill the two walls are the same." Is that right? And what is different, if one heats a cold house for a weekend? A cubic metre of brick holds 1,500,000 joules for each degree.

<details class="check" markdown="1">
<summary>Part (a): what is the same everywhere?</summary>

After weeks nothing changes any more. So in each slice as much heat comes in as goes out, and $$q_x = 0$$. **Answer:** the *flow* is the same in both layers. The temperature falls from layer to layer. And the slope is not the same: K times the slope is. Where K is twenty times smaller, the slope must be twenty times steeper. **Close.** "At rest" means that the stock rests. The heat runs all the time.

</details>

<details class="check" markdown="1">
<summary>Part (b): the two flows</summary>

In a layer of the thickness d the temperature falls by q · d/K. For the brick d/K = 0.24/0.8 = 0.3, and for the insulation 0.12/0.04 = 3.0. The falls must add up to 30 degrees.

Brick alone: 0.3q = 30, so q = 100 watts per square metre. With insulation: 3.3q = 30, so q = 9.1 watts.

**Answer:** 100 and 9.1 watts for each square metre. **Close.** The numbers d/K simply add up, like resistors in a row, and it is the same reason: the same flow must go through all of them. The order does not matter.

</details>

<details class="check" markdown="1">
<summary>Part (c): the temperature at the border</summary>

*Insulation outside.* From the room one goes through the brick first, and there the temperature falls by 0.3 · 9.1 = 2.7 degrees. The border has 20 − 2.7 = 17.3 degrees.

*Insulation inside.* Now one goes through the insulation first, and there it falls by 3.0 · 9.1 = 27.3 degrees. The border has 20 − 27.3 = −7.3 degrees.

{% include figure.html name="bb-wall" caption="The two walls. The room is on the left. The heavy line is the temperature. The dashed line is at 9.3 degrees." %}

**Answer:** 17.3 degrees and −7.3 degrees. **Close.** Both lines start at 20 and end at −10, and the flow is the same. But the brick is warm in one wall and frozen in the other.

</details>

<details class="check" markdown="1">
<summary>Part (d): where does the water settle?</summary>

If the insulation is inside, the border is at −7.3 degrees, far below 9.3. The vapour is a stock too, and it wanders downhill from the damp room to the dry cold, through the insulation. *At the border it turns into water, and in this cold into ice.* Nobody sees it, for it happens behind the insulation. In the other wall the whole brick is warmer than 9.3. It gets colder only in the insulation outside, and the little vapour that has come through the brick can leave from there into the open air.

**Answer:** the wall with the insulation inside gets wet at the border between insulation and brick. **Close.** That does not forbid insulation on the inside. It says what must go with it: a tight sheet on the *warm* side, or a material that takes up water and lets it dry. And the sheet must have no holes. One socket without a seal can be enough for a wet patch.

</details>

<details class="check" markdown="1">
<summary>Part (e): the same bill?</summary>

In the long run, yes: the flow is 9.1 watts both times. But the equation for a wall that is *not* at rest has a second number in it, the stock C. One square metre of brick has 0.24 m³ and holds 360,000 joules for each degree. With the insulation outside, the brick must be warmed too, say from 4 degrees to about 19. For 15 degrees that is 5.4 million joules, or 1.5 kilowatt hours for each square metre of wall. With the insulation inside the brick stays cold, and the room is warm soon.

**Answer:** for a house that is always heated the bill is the same. For a weekend house the inside insulation needs much less heat. **Close.** The warm brick is not only a cost. It also gives the heat back in the evening, and in summer it keeps the rooms cool. *The state of rest depends on K alone. How one gets there depends on C as well.*

</details>

### Example 3: Off the usual path. The flood that came before its water

A river has a gauge at an upper town. There somebody has once measured, for four heights of the water, how large the cut through the river is and how much flows through it. Let A be the area of the cut and Q the flow.

| height | A in m² | Q in m³/s |
| --- | --- | --- |
| 2 m | 200 | 240 |
| 3 m | 300 | 470 |
| 4 m | 400 | 760 |
| 5 m | 500 | 1,105 |

After heavy rain the top of a flood goes by, 5 metres high, at 6 o'clock in the morning. A lower town lies 60 kilometres down the river.

**Asked.** When will the top of the flood be there?

**The wrong turn.** The flood warden reasons like this. "At 5 metres 1,105 cubic metres flow through 500 square metres. So the water makes 1,105/500 = 2.21 metres a second. I have even thrown an orange in, and it agrees. 60,000 metres at 2.21 metres a second take 27,150 seconds, or 7.5 hours. The top will be there at half past one. Volunteers please at eleven."

At a quarter to eleven the lower town is under water.

**What went wrong.** The warden has worked out when the *water* arrives, and when the orange does. But a flood is not a parcel of water. It is a *height*, and a height travels like a jam: not with the cars. Here the stock per metre of river is the area A, and the flow Q depends on it. That is Step 8.

**How to notice.** Ask what it is that you are waiting for. A poison, an orange or a boat is carried along, and then v is right. A height, a gap, a pressure or a queue is *news*. And test the thought at an extreme: open a tap on a full garden hose. At the far end the water comes out at once, although the water from the tap needs some seconds to get there.

**The right way.** Counting gives $$A_t + Q_x = 0$$, and with Q = Q(A) the news travels at dQ/dA. Read it off the table. Between 4 and 5 metres:

$$\frac{1105 - 760}{500 - 400} = 3.45 \text{ m/s}$$

So the top needs about 60,000/3.45 = 17,400 seconds. That is 4.8 hours, and it arrives at about 10:50. (Rather a little earlier. From step to step of the table the slope grows, 2.3, 2.9, 3.45, so at the very top it is about 3.7, and that makes half past ten. For a warning take the earlier time.)

{% include figure.html name="bb-flood" caption="Flow against area. The slope of the line from the origin is the speed of the water. The slope of the curve is the speed of the flood. Where the river leaves its bed, on the right, the curve suddenly gets flat." %}

The table has more to tell. Between 2 and 3 metres the news makes only 2.3 metres a second. So the high part of a flood catches up with its own low beginning, and *the front gets steeper on the way*. The lower town will see the water rise faster than the upper one did.

And one more line, for a height of 6 metres. There the river leaves its bed and stands on meadows, 600 metres wide. The area jumps to 1,100, and the flow only to 1,400, because on the meadows the water hardly moves. Now

$$\frac{1400 - 1105}{1100 - 500} = 0.49 \text{ m/s}$$

**Close.** The flood runs about one and a half times as fast as its water: a warning with an orange comes *almost three hours too late*. (For wide rivers dQ/dA is about 5/3 of the speed of the water. The engineer James Seddon tested the rule dQ/dA with the gauges of the Missouri and the Mississippi and published it in 1900, half a century before the theory of traffic.) And the last line shows what meadows are good for. Wherever a river may spread, its flood becomes slow and flat. A town that puts up a wall to keep its meadows dry sends the flood on, faster and higher, to the next one.

## What people get wrong

**Taking the stock for the flow.** "The road is full, so it carries a lot." In the jam the stock is highest and the flow is 0. *How to notice:* look at the units. A stock is per kilometre (or per cubic metre), a flow is per hour (or per hour and square metre). If one cannot see which one is meant, ask what an observer who stands still would count.

**Waiting for the thing, when the news is what comes.** A flood, a jam, a change of pressure and a sound do not travel with the water, the cars or the air. *How to notice:* if you paint a mark on the thing, does the mark arrive together with what you are waiting for? If not, you need q′(u) and not q/u.

**"At rest, so nothing flows."** At rest the *stock* does not change. The heat through a wall, the water in a river and the people in a corridor may run as they like. *How to notice:* $$u_t = 0$$ gives div **q** = s. It does not give **q** = 0.

**Saying only that the total stays.** That is too weak. It would allow things to vanish here and to appear there. *How to notice:* can you put a bridge in between, and would it have counted the passage? In a computer program the same mistake looks like this: at the end all numbers are scaled so that the total is right again. That moves stock across the whole road at once. The right way is to work with the flows across the borders, so that each border takes from one cell exactly what it gives to the next.

**Pulling K out too early.** With a K that changes from place to place, the law is $$C\,T_t = (K T_x)_x$$, and not K $$T_{xx}$$. The difference is $$K_x T_x$$, and at the border of two layers it is everything. *How to notice:* ask at each border whether the *flow* is the same on both sides. The slope is not.

**Taking the temperature for the stock.** Pour one litre of water at 80 degrees on one kilogram of cold iron. The temperature that comes out is not the mean. What is kept is the heat, and iron holds only a ninth as much for each degree. *How to notice:* double the amount of the stuff. A stock doubles. A temperature, a pressure and a speed do not.

**The mean of the speeds.** Ten lorries on a kilometre drive 80, and twenty cars drive 110. The mean speed of what is on the road is (10 · 80 + 20 · 110)/30 = 100. But whoever stands on the bridge sees 800 lorries and 2,200 cars in an hour, and the mean of what passes there is (800 · 80 + 2,200 · 110)/3,000 = 102. *How to notice:* fast things pass a bridge more often. For q = uv you need the mean over the *road*, that is flow over stock.

**Using the derivative at a wall.** Where the stock jumps, q′(u) is not the speed of the jump. *How to notice:* two different numbers for q′ on the two sides. Then only the counting at two bridges holds, c = (q₁ − q₂)/(u₁ − u₂).

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** *A day at the zoo.* A small zoo has one gate where people come in and another one where they go out. Both have a counter. The zoo opens at 10 and closes at 18 o'clock.

| hour | in | out |
| --- | --- | --- |
| 10–11 | 240 | 20 |
| 11–12 | 310 | 130 |
| 12–13 | 180 | 250 |
| 13–14 | 160 | 210 |
| 14–15 | 330 | 190 |
| 15–16 | 260 | 240 |
| 16–17 | 70 | 300 |
| 17–18 | 10 | 212 |

- (a) How many people are inside at each full hour?
- (b) When is the zoo fullest? Is it in the hour in which most people come?
- (c) At 18 o'clock the guards walk through and find nobody. What does your list say? What is the most likely reason?
- (d) Add up "people inside" over the day, hour by hour, and divide by the number of visitors. What have you found?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Start with 0 and add "in less out": 11 o'clock 220, 12 o'clock 400, then 330, 280, 420, 440, 210, and at 18 o'clock 8.

(b) At 16 o'clock, with 440. Most people came between 14 and 15. The number inside grows as long as more come in than go out, no matter how many come. So look for the hours in which "in" falls below "out". On this day there are two, after 12 and after 16 o'clock. Compare the two tops: 400 and 440.

(c) The list says that 8 people are still inside. More likely the counter at the exit has missed 8 out of 1,560. When a family goes out side by side, it counts one too few. The mistake grows with everyone who leaves, so in the evening the list is worst.

(d) Take the mean of each hour: 110, 310, 365, 305, 350, 430, 325, 109. Together 2,304 person-hours. Divided by 1,560 visitors, that is 1.48 hours. *It is how long a visitor stays, on average.* (That is Little's law from lesson 10.12.) Nobody has been asked, and nobody has been followed.

**Check.** In: 1,560. Out: 1,552. The difference is the last number of the list, 8 ✓.

**Answer:** (a) 220, 400, 330, 280, 420, 440, 210, 8. (b) At 16 o'clock, with 440 inside, and not in the hour with most arrivals. (c) The exit counter has missed about 8. (d) 1.48 hours, the mean stay.

</details>

**2.** *From sentences to laws.* Write a conservation law for each. Say what u is, and use letters for the constants.

- (a) Leaves float on a stream that runs everywhere with the speed v.
- (b) Salt spreads in a tube of still water.
- (c) A long bar conducts heat, and a wire inside it gives w watts to each metre.
- (d) A river carries a poison along, the poison spreads, and light destroys a share λ of it per hour.
- (e) A gas comes out of the ground at some places and spreads in the still air of a cave.
- (f) In (d), leave out the spreading and wait until nothing changes any more. How does the poison fall off along the river?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) u = leaves per metre, q = vu, nothing is made: $$u_t + v\,u_x = 0$$.

(b) u = salt per centimetre, $$q = -D\,u_x$$: $$u_t = D\,u_{xx}$$.

(c) The stock is the heat, C T per metre. The flow is $$-K\,T_x$$, and w is made: $$C\,T_t = K\,T_{xx} + w$$.

(d) Two flows and a loss: $$u_t = -v\,u_x + D\,u_{xx} - \lambda u$$.

(e) In space, with s for what comes out of the ground per volume and time: $$u_t = D\,\nabla^2 u + s$$.

(f) $$0 = -v\,u_x - \lambda u$$, so $$u_x = -\tfrac{\lambda}{v}\,u$$ and $$u = u_0\,e^{-\lambda x/v}$$. The time that the water needs to the place x is x/v, so this is just decay with the time of travel.

**Check.** The units in (f): λ is per hour and x/v is in hours, so the exponent has none. ✓ In (c) each term is in watts per metre. ✓

**Answer:** as above. In (f) the poison falls like $$e^{-\lambda x/v}$$.

</details>

**3.** True or false? Give a reason or an example against it.

- (a) If the total stays the same at all times, the continuity equation (without a source) holds.
- (b) At rest the flow through a rod without sources is the same at every place.
- (c) In a wall of two layers the temperature has the same slope on both sides of the border.
- (d) Nothing is made, and at some place div **q** = 0 at this moment. Then the stock at this place does not change at this moment.
- (e) A stream has div **v** = 0. Then the amount of dye at a fixed place never changes.
- (f) With rule 2, closed ends and no source, the highest value of the stock can only sink or stay.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *False.* Something may vanish here and appear there in the same moment. The total stays, and no place in between has been passed.

(b) *True.* $$u_t = 0$$ and s = 0 give $$q_x = 0$$.

(c) *False.* The flow K $$T_x$$ is the same. Where K is smaller, the slope is steeper.

(d) *True.* $$u_t = -\operatorname{div}\mathbf q = 0$$.

(e) *False.* If the stream carries dark water to a place that was clear, the dye there grows. What stays the same is the amount that one sees *riding along*.

(f) *True.* At a highest place $$u_{xx} \le 0$$, so $$u_t = D\,u_{xx} \le 0$$. This is the watchman of lesson 15.10. (It needs the closed ends. Heat a rod at one end, and the highest value rises there.)

**Check.** (d) and (e) sound alike. In (d) it is the flow **q** = u**v** that has no divergence, and in (e) only the wind **v**. The difference is **v** · ∇u.

**Answer:** (a) false, (b) true, (c) false, (d) true, (e) false, (f) true.

</details>

**4.** *One wide tube, a billion narrow ones.* The heart of a grown person at rest pumps 5 litres of blood a minute. It all goes through the aorta, with a cut of about 2.5 cm². Then the tubes branch, again and again. The finest ones, the capillaries, have together a cut of about 2,500 cm².

- (a) How fast does the blood run in the aorta, and how fast in the capillaries?
- (b) A capillary is about 1 millimetre long. How long does the blood stay in it?
- (c) How far does oxygen get in this time by diffusion? Use σ = √(2Dt) with D = 0.00002 cm² per second. Is that enough, if no cell is further than about 0.03 millimetres from a capillary?
- (d) At one place an artery has only a quarter of its cut left. What does the blood do there?
- (e) Water leaves a tap with 0.5 metres a second and falls. Why does the jet get thinner? How thick is it 20 centimetres further down?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 5,000 cm³ in 60 seconds are 83.3 cm³ per second. Nothing piles up, so the same amount passes every cut: speed times area = 83.3. Aorta: 83.3/2.5 = 33 cm per second. Capillaries: 83.3/2,500 = 0.033 cm per second. *A thousand times the area, a thousandth of the speed.*

(b) 0.1/0.0333 = 3 seconds.

(c) √(2 · 0.00002 · 3) = √0.00012 = 0.011 cm, that is 0.11 mm. It is more than three times as far as needed. So the slowness in the finest tubes is not a fault. It is what gives the oxygen the time to get out.

(d) The same flow must go through a quarter of the area, so it runs four times as fast. (A doctor can hear and measure that.)

(e) The water gets faster, v² = 0.5² + 2 · 9.81 · 0.2 = 4.17, so v = 2.04 metres a second. Speed times area is the same at every height, so the area falls to 0.5/2.04 = 0.245 of what it was, and the width to √0.245 = 0.49. After 20 centimetres the jet is half as thick.

**Check.** In (a) go back: 0.0333 · 2,500 = 83 ✓.

**Answer:** (a) 33 cm/s and 0.033 cm/s. (b) 3 seconds. (c) 0.11 mm, enough. (d) It runs four times as fast. (e) The flow is the same at every height; the jet is 0.49 times as thick.

</details>

**5.** *Put it in.* Show that each function solves its law, and say in words what it describes.

- (a) $$u = e^{-\lambda t} f(x - vt)$$ and $$u_t + v\,u_x = -\lambda u$$
- (b) $$u = g(x - vt,\, t)$$ and $$u_t = -v\,u_x + D\,u_{xx}$$, if g itself solves $$g_t = D\,g_{xx}$$
- (c) u = x/(t + 1) and $$u_t + q_x = 0$$ with q = ½u²
- (d) u = S/(4πDr) in space, at rest, with the rule "downhill". How much flows out through a ball of the radius r?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$u_t = -\lambda u - v\,e^{-\lambda t} f'$$ and $$v\,u_x = v\,e^{-\lambda t} f'$$. The sum is −λu ✓. A shape is carried along and fades.

(b) By the chain rule $$u_t = -v\,g_x + g_t$$, and $$u_x = g_x$$, $$u_{xx} = g_{xx}$$. So $$u_t + v\,u_x = g_t = D\,g_{xx} = D\,u_{xx}$$ ✓. *Whoever drifts along sees nothing but spreading.* So a plume in a river is the bell of lesson 13.13, in a boat.

(c) Both parts have the same size:

$$u_t = -\frac{x}{(t+1)^2} \qquad u\,u_x = \frac{x}{t+1}\cdot\frac{1}{t+1}$$

The sum is 0 ✓. A slope through the origin that gets flatter and flatter: the fast parts are in front, so everything moves apart.

(d) The slope is −S/(4πDr²), so the flow outwards is S/(4πr²) on each square metre. Times the area 4πr² that is S, for every r. A lamp or a smelling flower in the middle gives S per second, and all of it passes every ball.

**Check.** In (d) the flow through every ball is the same, so between two balls nothing is lost and nothing is made ✓. That is ∇²u = 0 away from the middle, as in lesson 16.3.

**Answer:** (a) carried and fading; (b) carried and spreading; (c) moving apart; (d) S through every ball.

</details>

### In the wild

**6.** *Where has our beach gone?* On a straight coast the waves come in at a slant and push sand along the beach from west to east. About 230,000 cubic metres pass every place in a year. (That is what a harbour in California has had to dredge, on average, since 1933.) Then a harbour wall is built out into the sea. It lets no sand through.

{% include figure.html name="bb-beach" caption="The coast from above, with the sea at the top. The dashed line is the old shore, and the full line is the shore some years after the wall." %}

Let y be how far the shore reaches out into the sea, compared with the old line. When the shore moves out by 1 metre, sand must be put on the whole slope under water as well. For each metre of coast that takes 10 cubic metres.

- (a) Write the budget for a short piece of the coast. What is the stock?
- (b) How much sand is missing east of the wall after one year? If the loss is spread over 4 kilometres of beach, by how much does the shore go back?
- (c) West of the wall the beach gets wider. Is that good luck for the west and bad luck for the east, or are the two connected?
- (d) Where the coast bends towards the waves, less sand moves along. A simple rule is q = 230,000 − 600,000 $$y_x$$. What law do you get for y? Where have you seen it?
- (e) The town in the east wants to buy sand and make a wide beach. Heaps along the coast sink like any hill under this law. If one makes the heap twice as long, how much longer does it last? What else could one do with 230,000 cubic metres a year?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Sand is neither made nor destroyed. "The beach disappears" means that more goes out at one end than comes in at the other.

(a) The stock per metre of coast is 10y. So $$10\,y_t = -q_x$$.

(b) Nothing comes in any more, and the waves carry 230,000 away. So 230,000 cubic metres are missing. Per metre of coast that is 230,000/4,000 = 57.5, and the shore goes back by 57.5/10 = 5.75 metres in a year.

(c) They are connected. What lies in the west too much is missing in the east, to the grain. The wall has made no sand and destroyed none. It is a border in the ledger with q = 0.

(d) $$10\,y_t = 600{,}000\,y_{xx}$$, so $$y_t = 60{,}000\,y_{xx}$$ (in square metres a year). *The shore follows the heat equation.* Bays fill up, and headlands are worn down.

(e) The time goes with the square of the length. A heap twice as long lasts about four times as long. So several neighbouring towns that pay for one long beach get much more than each one alone with a short beach. The other way: carry the sand past the wall, 230,000 cubic metres each year, for ever. That repairs the ledger where it was broken. In California it is done with a dredger.

**Check.** The units in (d): cubic metres a year, divided by 10 cubic metres per square metre of shore, gives 60,000 square metres a year ✓.

**Answer:** (a) $$10\,y_t = -q_x$$. (b) 230,000 cubic metres; 5.75 metres a year. (c) Connected: the same sand. (d) The heat equation with D = 60,000 m² a year. (e) Four times as long; or carry the sand past the wall.

</details>

**7.** *Small dunes overtake.* In a desert the wind blows from one side all year. It drives sand up the gentle side of a dune and over the top. Behind the top there is no wind, and the sand falls down and lies still. At the top of each dune 90 cubic metres go over in a year, for each metre of width.

{% include figure.html name="bb-dune" caption="A dune from the side. The wind comes from the left. The arrows show how much sand is on the move." %}

- (a) Let h(x, t) be the height and q the flow of sand. Write the law. On which side does h grow, and on which does it fall?
- (b) The dune moves and keeps its form. Show that then q = ch, with the speed c.
- (c) How fast does a dune of 3 metres walk? And one of 9 metres?
- (d) The small one is 400 metres behind the large one. When does it catch up?
- (e) A village lies 600 metres in front of the large dune. When does the dune get there? Somebody proposes to carry away the upper half of the dune with diggers. Is that a good idea?
- (f) What would really help?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Sand is the stock. It is a height h, that is cubic metres for each square metre of ground.

(a) $$h_t = -q_x$$. On the side of the wind the flow grows towards the top, so there h falls: sand is picked up. On the other side the flow falls from 90 to 0, and h grows.

(b) h = f(x − ct) and q = g(x − ct) give −cf′ + g′ = 0. So g − cf is constant. In front of the dune both are 0, so the constant is 0, and q = ch. *At each place the flow is in proportion to the height.*

(c) At the top: c = 90/h. That is 30 metres a year for 3 metres, and 10 metres a year for 9 metres.

(d) It comes closer by 20 metres a year. 400/20 = 20 years.

(e) 600/10 = 60 years. With half of its height the dune would walk at 20 metres a year and be there in 30 years. *It would come twice as early*, only smaller. That is not what the village wants.

(f) The speed is q/h, so one has to make q smaller: fences, plants or stones on the sand, so that the wind can carry less of it over the top. (Or carry the whole dune away, to the last grain.)

**Check.** In a year the dune of 3 metres moves by 30 metres. The strip that is new has 3 · 30 = 90 cubic metres for each metre of width, and that is what went over the top ✓.

**Answer:** (a) $$h_t = -q_x$$; it falls on the side of the wind and grows behind the top. (b) q = ch. (c) 30 and 10 metres a year. (d) After 20 years. (e) After 60 years; cut in half it would come after 30. (f) Make q smaller.

</details>

**8.** *Two lanes become one.* On a road with two lanes 2,400 cars arrive in an hour, 24 on each kilometre. From 6:30 on, one lane is closed at a building site. Only 1,500 cars an hour get through. Before the site the cars crawl, 160 on each kilometre (both lanes together).

- (a) How fast do the cars crawl? How fast does the end of the queue move?
- (b) How long is the queue at 8:00? How long does a driver need who joins it now?
- (c) From 8:00 on only 900 cars an hour arrive, 9 on each kilometre. When is the queue gone?
- (d) A driver complains: "Everybody changes to the open lane two kilometres before the site, as is proper, and some rascals drive past us on the free lane up to the very front. They cause the queue!" Do they? What happens to the queue if everybody uses both lanes and they join one by one at the front?
- (e) What would make the queue really shorter?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A border between two states, and counting on both sides. The building site fixes the flow in the queue.

(a) v = q/u = 1,500/160 = 9.4 km/h. The end of the queue: (2,400 − 1,500)/(24 − 160) = −6.6 km/h.

(b) After 1.5 hours it is 1.5 · 6.62 = 9.9 km long. The driver needs 9.93/9.375 = 1.06 hours, a little more than an hour.

(c) Now the end moves with (900 − 1,500)/(9 − 160) = +3.97 km/h, towards the site. 9.93/3.97 = 2.5 hours. The queue is gone at 10:30, although the rush was over at 8.

(d) They do not. How many get through is decided at the narrow place alone, and it is 1,500 an hour. The rascals change *who* stands in front, but not how many wait. If the queue stands in one lane only, there are 80 cars on a kilometre and not 160. Then its end moves with 900/(24 − 80) = −16 km/h, and at 8:00 it is 24 kilometres long. It reaches back over the junctions, where it stops people who do not even want to go through. *So it is best to use both lanes up to the end and to join one by one.* On the whole nobody gets through sooner, but it is fairer, and the queue is less than half as long.

(e) More cars per hour at the narrow place (a smooth joining, no slow lorry in front), or fewer arrivals between 6:30 and 8:00. Each car that comes later saves waiting for all behind it.

{% include figure.html name="bb-queue" caption="The end of the queue. It grows from 6:30 to 8:00 and then shrinks, more slowly than it has grown." %}

**Check.** At 8:00 there are 9.93 · 160 = 1,589 cars in the queue. In 2.5 hours 2.5 · 1,500 = 3,750 go through. In the same time the site takes in the queue and 2.5 · 900 = 2,250 newcomers less those that are still on the free road, 9.93 · 9 = 89. That makes 1,589 + 2,250 − 89 = 3,750 ✓.

**Answer:** (a) 9.4 km/h; −6.6 km/h. (b) 9.9 km; about 64 minutes. (c) At 10:30. (d) No; the queue is less than half as long. (e) More flow at the narrow place, or fewer arrivals.

</details>

**9.** *Where does the current end?* The stock is now electric charge, and the flow is the current. An ampere is one unit of charge (a coulomb) per second. The flash of a camera is fed from two metal plates that face each other, with nothing but a thin gap between them.

{% include figure.html name="bb-plates" caption="Two plates and their wires. The arrows show the current while the plates are being charged. Between the plates no charge moves." %}

- (a) At a joint of three wires 5 amperes come in, and 3.2 go out through the second wire. What does the third one do? Which property of a joint have you used?
- (b) While the camera gets ready, 3 milliamperes flow to the left plate for 10 seconds. What is the budget of the left plate? How much charge is on it in the end?
- (c) At the same time 3 milliamperes flow *away* from the right plate. No charge has crossed the gap. How can that be?
- (d) For the flash the charge runs back in a thousandth of a second. How large is the current, on average?
- (e) In Example 3 of lesson 16.2 there was a law: the loop of the magnetic field round a wire is the current *through the loop*, times 0.000001257. Lay a loop round the left wire. Stretch a flat skin over it. How much current goes through? Now stretch another skin over the same loop, like a bag that passes between the two plates. How much goes through this one? What is wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Current in = current out" is not a law of nature. The law is dN/dt = in − out.

(a) 1.8 amperes go out. A joint is so small that it can hold no charge worth speaking of. So what comes in must go out at once.

(b) For the plate dQ/dt = 3 milliamperes, for nothing goes out. After 10 seconds Q = 0.003 · 10 = 0.03 coulombs.

(c) Each plate has its own budget. The left one gains and the right one loses. The charge on the left pushes equal charge away on the other side of the gap. So the two currents are equal, but it is not the *same* charge that flows in one and in the other.

(d) 0.03/0.001 = 30 amperes. Ten seconds of a thin stream, given back in one blow.

(e) Through the flat skin goes the wire: 3 milliamperes. Through the bag goes nothing. But both skins have the same rim, so the loop of the field is the same number for both. *The law would have to give 3 milliamperes and 0 at once.* So it cannot be complete.

By lesson 16.5 two skins with the same rim give the same flow if nothing is made in between, div **J** = 0, where **J** is the current as a field. But between these two skins lies the left plate, and there charge is piling up: div **J** = −(rate of the stock), which is not 0. *The law was found with currents that run in circles, and for those it is right.* In the next lesson you will see how James Clerk Maxwell mended it, and what came out: light.

**Check.** Flow into the closed bag made of both skins: 3 milliamperes in and 0 out, so the stock inside grows by 3 milliamperes. That is (b) ✓.

**Answer:** (a) 1.8 amperes; a joint stores nothing. (b) dQ/dt = 3 mA, 0.03 coulombs. (c) Two plates, two budgets. (d) 30 amperes. (e) 3 mA and 0: the law is incomplete where charge piles up.

</details>

**10.** *Count atoms with a microscope.* In 1908 Jean Perrin made tiny balls of a yellow resin, all of the same size, and let them float in a drop of water. They sink, for they are a little heavier than water. But they never lie down. After some hours nothing changed any more. Then Perrin counted how many there were at four heights above the bottom, about 13,000 balls in all:

| height z in µm | 5 | 35 | 65 | 95 |
| --- | --- | --- | --- | --- |
| number | 100 | 47 | 22.6 | 12 |

(A µm is a thousandth of a millimetre.)

- (a) Two flows: each ball sinks with a steady speed w, and the balls diffuse with D. Write the flow upwards for the stock c(z). It is 0 at rest. Which law follows for c?
- (b) Test it with the table. In c = $$c_0\,e^{-z/L}$$, how large is L?
- (c) The sinking speed is w = F/f, with the weight F of a ball in water and the friction f. And Albert Einstein had shown in 1905 that D = kT/f, where T is the temperature above absolute zero and k is a constant of nature. What is L? What has dropped out?
- (d) A ball has the radius 0.212 µm. Each cubic metre of the resin weighs 206.7 kilograms more than a cubic metre of water. Find F, and then kT.
- (e) One mole of any gas has pV = RT with R = 8.314, and R is k times the number of atoms (or molecules) in a mole. Take T = 293. How many are there?
- (f) The air is also a stock that falls and diffuses. A mole of air weighs 29 grams. What is L for the air, at 288 degrees above absolute zero?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Nothing changes, but two flows go on all the time, one down and one up. At rest they cancel at each height.

(a) $$q = -wc - D\,c_z = 0$$, so $$c_z = -\tfrac wD\,c$$, and $$c = c_0\,e^{-wz/D}$$.

(b) L = D/w. From the first to the last height the number falls from 100 to 12 on 90 µm. So 90/L = ln(100/12) = 2.12, and L = 42.4 µm. In between the law then says 49 at 35 µm and 24 at 65 µm. Perrin counted 47 and 22.6.

{% include figure.html name="bb-grains" caption="The four counts and the curve through the first and the last." %}

(c) L = D/w = (kT/f) · (f/F) = kT/F. *The friction has dropped out.* That is great luck, because it is the hardest part to know. L is the height at which lifting a ball costs just the energy kT.

(d) The volume, the weight in water, and the weight times L:

$$\begin{aligned} \tfrac43\pi\,(0.212 \cdot 10^{-6})^3 &= 3.99 \cdot 10^{-20} \\[4pt] 3.99 \cdot 10^{-20} \cdot 206.7 \cdot 9.81 &= 8.09 \cdot 10^{-17} \\[4pt] 8.09 \cdot 10^{-17} \cdot 42.4 \cdot 10^{-6} &= 3.43 \cdot 10^{-21} \end{aligned}$$

The first is in cubic metres, the second in newtons, and the third, kT, in joules.

(e) The number is R/k = RT/(kT):

$$\frac{8.314 \cdot 293}{3.43 \cdot 10^{-21}} = 7.1 \cdot 10^{23}$$

Perrin himself found $$7.05 \cdot 10^{23}$$ in this way. Today one knows that it is $$6.02 \cdot 10^{23}$$. Perrin was 17 per cent too high. But this was a count of *atoms*, with a drop, a microscope and an exponential function, and most of those who had doubted that there are atoms gave up. In 1926 it brought the Nobel prize.

(f) L = RT/(Mg) = 8.314 · 288/(0.029 · 9.81) = 8,400 metres. The same law, 200 million times as high. On a mountain of 8.4 kilometres the air is e times as thin (if it had the same temperature everywhere).

**Check.** The units in (c): kT is an energy, newton times metre, and divided by newton it is a length ✓.

**Answer:** (a) $$c = c_0\,e^{-wz/D}$$. (b) 42.4 µm. (c) L = kT/F, without the friction. (d) $$8.09 \cdot 10^{-17}$$ N and $$3.43 \cdot 10^{-21}$$ J. (e) $$7.1 \cdot 10^{23}$$. (f) 8.4 kilometres.

</details>

### Stretch

**11.** *The birth of a wall.* Let s be how full the road is, from 0 (empty) to 1 (bumper to bumper). Suppose that the drivers obey v = 100(1 − s) kilometres an hour. So the flow is q = 100 s(1 − s), as a share.

- (a) How fast does news travel where the road is filled by 20 per cent? By 50? By 80?
- (b) At noon the filling rises evenly from 0.2 at kilometre 0 to 0.8 at kilometre 3. (Before this stretch it is 0.2 everywhere, and after it 0.8.) When and where does the wall appear? How fast does it move then?
- (c) Now the other way: 0.8 at kilometre 0, falling evenly to 0.2 at kilometre 3. What happens?
- (d) A traffic light turns green. Behind it (x < 0) the road is full, s = 1, and in front it is empty. Show that $$s = \tfrac12\big(1 - \tfrac{x}{100\,t}\big)$$ solves the law on the whole stretch from the car that is just starting to the car at the very front. What is s at the light?
- (e) With 140 cars per kilometre at s = 1, how many cars an hour pass the light by this rule? How fast does the start run backwards through the row? Compare with what you know from the lesson. What do you conclude?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) q′(s) = 100(1 − 2s). That is 60, 0 and −60 kilometres an hour.

(b) Follow the news from each place. The one from kilometre x has the filling 0.2 + 0.2x and the speed 100(1 − 0.4 − 0.4x) = 60 − 40x. After t hours it is at x + (60 − 40x)t. For t = 1/40 this is 1.5, *whatever x is*. So everything arrives at kilometre 1.5 at the same moment, after 1/40 hour, or 1.5 minutes. Now there is a wall from 0.2 to 0.8. Its speed is (q(0.2) − q(0.8))/(0.2 − 0.8). Both flows are 16, so it stands still.

(c) Now the front part has the fast news and the back part the slow (backward) news. They run apart. After one minute the slope is 3 + 120/60 = 5 kilometres long. No wall, ever: a jam dissolves softly at its head.

(d) Write s = ½ − x/(200t). The speed of the news is 100(1 − 2s) = x/t, and

$$s_t = \frac{x}{200\,t^2} \qquad \frac xt\,s_x = -\frac xt \cdot \frac{1}{200\,t}$$

The sum is 0 ✓. The filling is 1 at x = −100t and 0 at x = 100t. At the light, x = 0, it is *always ½*, and that is the filling with the largest flow.

(e) 140 · 100 · ¼ = 3,500 cars an hour, and the start would run backwards at 100 kilometres an hour. On real roads it is about 1,800 and about 15 kilometres an hour. *So the rule is wrong*, although the law is right. A rule in which the speed falls evenly lets the drivers on a full road react much too quickly. Counting gives only the frame. What stands in it, q(u), has to be measured.

{% include figure.html name="bb-fan" caption="Lines on which the filling stays the same, with the time upwards. Above, for (b): they all meet in one point. Below, for (d): they spread from one point." %}

**Check.** In (b) take two places: from 0 it is 60/40 = 1.5, and from kilometre 3 it is 3 − 60/40 = 1.5 ✓.

**Answer:** (a) 60, 0, −60 km/h. (b) After 1.5 minutes at kilometre 1.5; it stands still. (c) It spreads, without a wall. (d) s = ½ at the light. (e) 3,500 cars and 100 km/h, both far too much: the rule must be measured.

</details>

**12.** *What a wave carries.* Take the canal of Step 7, with $$h_t = -H w_x$$ and $$w_t = -g h_x$$. On each square metre let $$e = \tfrac12 g h^2 + \tfrac12 H w^2$$. (Times the mass of a cubic metre, this is the energy: the first part is for lifting the water, the second for its motion.)

- (a) Show that e obeys a conservation law. What is its flow?
- (b) In a wave that runs to the right, h = f(x − ct) and w = (c/H)h. Show that the two parts of e are equal, and that the flow is c · e.
- (c) A wave comes from deep water to shallow water, slowly enough that nothing is thrown back. What must stay the same on its way: h, e or c · e? How does the height grow, as a power of H?
- (d) On the open ocean, 4,000 metres deep, a tsunami is half a metre high. How high is it where the sea is 10 metres deep? How fast is it in both places?
- (e) What does this leave out, and in which direction is it wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$e_t = g h h_t + H w w_t = -gH\,h w_x - gH\,w h_x = -(gH\,h w)_x$$. So $$e_t + q_x = 0$$ with q = gH h w. *From two ledgers a third one has come out by itself.*

(b) With c² = gH: ½H w² = ½H · c²h²/H² = ½g h², the same as the first part. So e = g h². And q = gH h · (c/H)h = c · g h² = c · e. The energy runs with the wave.

(c) At rest (wave after wave, always the same) the flow must be the same at each place, so c · e is what stays. That is √(gH) · g h². So h² √H is constant, and *h grows like* $$H^{-1/4}$$. This is known as Green's law, after the George Green of lesson 16.5.

(d) The depth falls by a factor of 400, and $$400^{1/4}$$ = 4.47. So h = 0.5 · 4.47 = 2.2 metres. The speed falls from √(9.81 · 4,000) = 198 metres a second (713 km/h) to √98.1 = 9.9 metres a second (36 km/h).

(e) At a height of 2.2 metres on a depth of 10 the "small wave" is no longer small. The water under the top is deeper and faster than the one in front, so the front gets steep, as in Step 8. Friction and what is thrown back make the wave lower. A bay that gets narrower makes it higher, because the same energy goes through a smaller width. So 2.2 metres is a first guess, and on some coasts far too little.

**Check.** The number of crests that pass in an hour is the same everywhere, so where c is 20 times smaller, the wave is 20 times shorter. Its energy per square metre is then 20 times as large, and h is √20 = 4.47 times as high ✓.

**Answer:** (a) $$e_t + (gH\,hw)_x = 0$$. (b) e = g h², flow c · e. (c) c · e; h grows like $$H^{-1/4}$$. (d) 2.2 metres; 713 and 36 km/h. (e) Steepening, friction, reflection and the form of the coast.

</details>

**13.** *Age is a place.* A firm rents out coffee machines. Let u(a, t) be how many are running that have the age a, per month of age, at the time t. In every month a share µ of the running machines breaks down for good, no matter how old they are.

- (a) Think of the age as a road. How fast does everybody drive on it? Write the law.
- (b) Each month B new machines go out, always the same number. Wait until nothing changes any more. Find u, the number of machines, and their mean age. Compare with how long a machine lasts on average.
- (c) Now take a firm that has been growing for a long time: at the time t it puts out $$B e^{gt}$$ machines a month. Find u and the mean age.
- (d) The firm looks up its running machines. Their mean age is 8 months, and deliveries grow by 5 per cent a month. "Our machines last 8 months", says the report. How long do they really last?
- (e) A competitor sells the same machines, but its deliveries have been shrinking for a long time, by 3 per cent a month. What is the mean age there? What will its report say? How should both have measured?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) After one month everybody is one month older: the speed is 1. So the flow is q = u · 1, and there is a loss µu:

$$u_t + u_a = -\mu u$$

New machines come in at the beginning of the road, at a = 0.

(b) At rest $$u_a = -\mu u$$, so $$u = B e^{-\mu a}$$. The total is B/µ. The mean age is 1/µ, by the exponential distribution of lesson 14.6. And 1/µ is also how long a machine lasts on average. *At rest the two agree.*

(c) A machine of the age a was put out at the time t − a, and the share $$e^{-\mu a}$$ is left:

$$u = B e^{g(t-a)}\,e^{-\mu a} = B e^{gt}\,e^{-(g + \mu)a}$$

The mean age is 1/(g + µ).

(d) 1/(g + µ) = 8, so g + µ = 0.125 and µ = 0.125 − 0.05 = 0.075. The machines last 1/0.075 = 13.3 months. *In a growing firm most machines are young, because most have only just been put out.* The report makes the machines far worse than they are.

(e) g = −0.03, so the mean age is 1/(0.075 − 0.03) = 22 months. This report will say that the machines last 22 months. The same machine, 8 months in one house and 22 in the other. Both should have counted the breakdowns: in each month 7.5 out of 100 running machines, in both firms. (The age of the machines that *break* does not help. Each age loses the same share, so the broken ones have the same ages as the running ones, and the mean is 8 and 22 months again.) (The same trap waits in the age of the inhabitants of a country, of trees in a forest and of the programs on a server.)

**Check.** Put (c) into the law: $$u_t = gu$$ and $$u_a = -(g+\mu)u$$, and the sum is −µu ✓. For (e) g + µ must be positive, or else the old machines would be more numerous than the young ones, without end.

**Answer:** (a) $$u_t + u_a = -\mu u$$, speed 1. (b) $$B e^{-\mu a}$$, B/µ machines, mean age 1/µ = mean life. (c) Mean age 1/(g + µ). (d) 13.3 months. (e) 22 months; count breakdowns per running machine.

</details>

## In a paper

Yaron Lipman, Ricky T. Q. Chen, Heli Ben-Hamu, Maximilian Nickel and Matt Le, "Flow Matching for Generative Modeling", Meta AI and Weizmann Institute of Science, October 2022. The quotations and the numbers of the formulas are from the second version on arXiv, of February 2023.

**The task.** In lesson 15.1 you met machines that make pictures out of noise. A picture is a point in a space of very many dimensions, and so is a piece of noise. A cloud of noise points is to be carried over into the cloud of all pictures, by a wind that a network has learned. There you had to take one thing on trust: at each place the machine follows the *mean* direction of many paths that cross there, and yet the cloud as a whole is right at every moment. This paper, written at the same time by other people, proves it. *The proof is the counting of this lesson.*

**The idea.** The paper writes $$p_t(x)$$ for the stock at the place x (the share of the cloud there, per volume), and $$u_t(x)$$ for the wind. The test whether a wind really carries a cloud is its equation (26):

$$\frac{d}{dt}\,p_t(x) + \operatorname{div}\big(p_t(x)\,v_t(x)\big) = 0$$

That is our law without a source. (With $$u_t$$ and $$p_t$$ the paper does not mean derivatives. The small t is the time. And $$v_t$$ is any wind that is put to the test.) Now split the cloud into streams, one for each picture $$x_1$$. All noise points of one stream are on their way to the same picture. For a single stream the wind is easy to write down. But at each place many streams meet. Which wind should the machine have there? The paper's equation (8) says: take the mean of all winds, and give to each stream as much weight as it has *stock at this place*.

> The marginal vector field (equation 8) generates the marginal probability path (equation 6).

"Marginal" means: all streams together.

{% include figure.html name="bb-streams" caption="Two streams at the time ½. The one on the right is on its way to the picture 3, the one on the left to the picture −1. At the place ½ both are present, and they run in opposite directions." %}

**Count along.** Take a world with two pictures: the number 3, which makes up a quarter of all pictures, and the number −1, three quarters. The noise is the standard bell. Each noise point $$x_0$$ goes straight to its picture, so at the time t it is at $$(1 - t)\,x_0 + t\,x_1$$. (The paper lets a tiny spread be left at the end. We leave it out.)

At the time ½ the stream to 3 is a bell round 1.5 with the spread ½. The stream to −1 is a bell round −0.5 with the same spread. Look at the place x = ½. It is two spreads away from both middles, so both bells have the same height there, 0.108.

A point at ½ that is on its way to 3 has 2.5 to go in the time ½. Its speed is 5. A point on its way to −1 has the speed −3.

| stream | stock | speed | flow |
| --- | --- | --- | --- |
| to 3 | ¼ · 0.108 = 0.027 | 5 | 0.135 |
| to −1 | ¾ · 0.108 = 0.081 | −3 | −0.243 |
| both | 0.108 | ? | −0.108 |

Stocks add up, and flows add up. Speeds do not. The speed of both together is flow over stock, −0.108/0.108 = −1. *It is the lorries and the cars once more.*

**Work it.**

- (a) Do the same at the place x = 1. There the two bells have the heights 0.484 and 0.0089.
- (b) Take one stream alone. Its wind is $$u = (x_1 - x)/(1 - t)$$. Ride along with one of its points. How does the stock around you change? Does that fit with a bell of the spread 1 − t?
- (c) Prove the sentence of the paper: if each stream obeys the law with its own wind, then all together obey it with the mean wind.
- (d) The network does not learn from the mean wind, which nobody can calculate for real pictures. It is shown single points with their *own* wind, 5 or −3, and is punished by the square of the difference. What does it learn at x = ½? What punishment is left, if it has learned perfectly?
- (e) There are many winds for the same cloud. The authors say that one gets others "by adding a divergence free component to the continuity equation". Take a cloud in the plane that is to stay as it is, $$p = e^{-((x-2)^2 + y^2)/2}$$, a bell round the point (2, 0). Add the wind **w** = (−y, x). Its divergence is 0. Does the cloud stay?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The speeds are (3 − 1)/½ = 4 and (−1 − 1)/½ = −4. The stocks are ¼ · 0.484 = 0.121 and ¾ · 0.0089 = 0.0067. The flow is 0.484 − 0.027 = 0.457, the stock 0.128, and the speed 3.6. Here nearly everybody is on the way to 3.

(b) The slope of the wind is −1/(1 − t). So on board du/dt = −u div **v** says that the stock grows by the share 1/(1 − t) per time. A bell with the spread σ = 1 − t gets narrower and higher, and riding along you stay at the same number of spreads from its middle. The height there is a fixed number over (1 − t), and its derivative is this height times 1/(1 − t) ✓.

(c) Let the stream k have the stock $$p_k$$ (with its share of the pictures in it) and the wind $$u_k$$. Each has $$(p_k)_t + \operatorname{div}(p_k u_k) = 0$$. Add all of them. The sum of the $$p_k$$ is p. The sum of the $$p_k u_k$$ is the whole flow, and by equation (8) this is p · u, for u was *defined* as whole flow over whole stock. So $$p_t + \operatorname{div}(p\,u) = 0$$. That is all. The paper needs three lines for it, with an integral instead of a sum.

(d) Let the network say v. The mean of the squares is ¼(v − 5)² + ¾(v + 3)² = v² + 2v + 13 = (v + 1)² + 12. It is smallest at v = −1, *exactly the mean wind*. This is the second theorem of the paper: learning from single points leads to the same network as learning from the mean. But the punishment that is left is 12, and not 0.

(e) div(p**w**) = **w** · ∇p, because div **w** = 0. The gradient of p is −p (x − 2, y). So **w** · ∇p = −p(−y(x − 2) + xy) = −2yp. This is not 0. The wind turns round the origin and carries the bell away with it. The cloud does not stay.

</details>

**What came out.** The authors trained the same network in several ways, with photographs of 64 times 64 points. With the best older method in their table the distance between made and true pictures was 17.4 (small is good), and the network had to be asked 264 times for each picture. With straight ways, as in our example, it was 14.5, and 138 questions were enough. The straight ways won in all nine columns of this table.

**Read closely.** Three things.

*First*, part (e). The remark about the "divergence free component" is right only if one asks *what* must be free of divergence. It is not the added wind **w**. It is the added *flow* p**w**. The two are the same only where p does not change along **w**. For a bell round the origin the turning wind is allowed, and for a bell round (2, 0) it is not. The authors know this: their next example is a rotation "when the distribution is rotation-invariant". But whoever takes the half sentence as a recipe gets a wrong cloud.

*Second*, part (d). The paper says: "Upon reaching zero loss, the learned CNF model will generate $$p_t(x)$$." That is about the punishment with the *mean* wind, equation (5). The one that is really used, equation (9), never gets to 0. In our small world even the perfect network keeps 12 at x = ½. So if the curve of the punishment stops falling far above zero, this does not show that the network has failed. *One cannot read off how good it is, as long as one does not know the floor.*

*Third*, a sentence of the introduction: "Even on diffusion paths, we find that using FM provides more robust and stable training, and achieves superior performance compared to score matching." Look for it in Table 1. For two sets of pictures it is true, with the distances 8.06 against 19.94 and 16.88 against 19.74. For the third set (ImageNet 32×32) it is the other way round: 6.37 against 5.68. (To be fair: the table has two more columns. In the first one, which tells how likely the machine finds real pictures, the method of the paper is a little better here too, 3.54 against 3.56. In the number of questions it is a little worse, 193 against 178.) The main method of the paper, with the straight ways, is better there too. But the sentence is about the other one.

**Four things for a reader.**

1. If a paper takes a mean, ask: with which weights? Here it is the stock at the place. With equal weights the theorem would be false.
2. Look for what adds up. Stocks and flows do, speeds do not. A proof often consists in going from the thing that does not add to the thing that does.
3. "Equal up to a constant" means that the lowest point is at the same place. It does not mean that it is equally low.
4. Test a remark in passing with the smallest example that is not symmetric. In the symmetric one everything is true.

## In code

Optional. Nothing later depends on it.

`ledger` is Step 4: one row of flows across the borders, and each cell gets the left one and loses the right one. It knows nothing about cars. The rule is a separate function, `road`. At each border it asks two questions: how many can come, and for how many is there room? The smaller number wins. (Carlos Daganzo proposed this for roads in 1994.) The road of the program begins at kilometre 50, so its kilometre 12 is the head of the jam at 18:00.

```python
def ledger(u, rule, start, end, dx, dt):
    """One step. What crosses a border leaves one cell and enters the next."""
    a = [start] + u          # the cell on the left of each border
    b = u + [end]            # the cell on the right of each border
    q = [rule(left, right) for left, right in zip(a, b)]
    new = [n + (q[k] - q[k + 1]) * dt / dx for k, n in enumerate(u)]
    return new, q


def road(left, right):
    """Cars per hour across a border: what can come, and what has room."""
    can_come = min(90 * left, 1800)
    has_room = min(15 * (140 - right), 1800)
    return min(can_come, has_room)


def edges(u, dx):
    """Tail and head of the jam: where the stock passes 80, half way."""
    full = [k for k, n in enumerate(u) if n > 80]
    if not full:
        return None

    def cut(k):
        return (k + 0.5 + (80 - u[k]) / (u[k + 1] - u[k])) * dx

    return cut(full[0] - 1), cut(full[-1])


if __name__ == "__main__":
    dx, dt = 0.05, 1 / 3600                       # 50 metres, 1 second
    u = [140.0 if 9.9 <= (k + 0.5) * dx <= 12 else 15.0 for k in range(280)]
    came = went = 0.0
    first = sum(u) * dx
    print("minute  cars on road  in - out   tail    head   length")
    for second in range(1801):
        if second % 300 == 0:
            cars = sum(u) * dx
            jam = edges(u, dx)
            row = f"{second // 60:4d}  {cars:12.1f}  {came - went:8.1f}"
            if jam:
                row += f"  {jam[0]:6.2f}  {jam[1]:6.2f}  {jam[1] - jam[0]:6.2f}"
            else:
                row += "      no jam left"
            print(row)
        u, q = ledger(u, road, 15.0, u[-1], dx, dt)
        came, went = came + q[0] * dt, went + q[-1] * dt
    gap = sum(u) * dx - first - (came - went)
    print("missing from the ledger:", round(abs(gap), 9))
```

It prints:

```text
minute  cars on road  in - out   tail    head   length
   0         472.5       0.0    9.90   12.00    2.10
   5         445.0     -27.5    8.99   10.76    1.77
  10         407.5     -65.0    8.09    9.51    1.42
  15         370.0    -102.5    7.19    8.26    1.07
  20         332.5    -140.0    6.31    7.01    0.69
  25         295.0    -177.5    5.54    5.75    0.21
  30         257.5    -215.0      no jam left
missing from the ledger: 0.0
```

Compare with Step 3. The tail goes back by 1.8 kilometres in every ten minutes, which is 10.8 in an hour, and the head by 2.5, which is 15. After half an hour the jam is gone. Nobody has told the program that jams move, or how fast. (Near the end it is a little too short, because the cells of 50 metres make its edges soft.) The third column is what the two bridges at the ends have counted, and it accounts for every car. *That is the great advantage of working with flows: the ledger is right to the last digit, even if the rule should be wrong.*

**Your turn.** Use the same `ledger` for ink. Write the rule `downhill` with D = 0.05 square centimetres an hour. Take a tube of 10 centimetres in cells of 1 millimetre, put 100 units into the cell in the middle, and take steps of 0.05 hours. Print after 5, 20 and 80 hours: the total, the height in the middle, the spread, and √(2Dt). What do you see in the last row?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
D = 0.05                                     # square centimetres per hour


def downhill(left, right):
    """Fick: the flow is D times the fall from one cell to the next."""
    return D * (left - right) / 0.1


heap = [0.0] * 100
heap[50] = 1000.0                            # 100 units in one cell of 1 mm
print("hour   total   middle   spread   root of 2Dt")
for step in range(1, 1601):
    heap, q = ledger(heap, downhill, heap[0], heap[-1], 0.1, 0.05)
    if step in (100, 400, 1600):
        total = sum(heap) * 0.1
        mean = sum(n * k * 0.1 for k, n in enumerate(heap)) * 0.1 / total
        far = sum(n * (k * 0.1 - mean) ** 2 for k, n in enumerate(heap))
        spread = (far * 0.1 / total) ** 0.5
        t = step * 0.05
        row = f"{t:4.0f}  {total:6.2f}  {heap[50]:7.2f}  {spread:7.3f}"
        print(row, f"{(2 * D * t) ** 0.5:9.3f}")
```

```text
hour   total   middle   spread   root of 2Dt
   5  100.00    56.35    0.707     0.707
  20  100.00    28.20    1.413     1.414
  80  100.00    14.16    2.500     2.828
```

The total is always 100. The first two rows are the bell of lesson 13.13 with σ = √(2Dt): four times the time, twice the spread, half the height. In the last row the spread is *smaller* than √(2Dt). The law has not failed. The ink has reached the closed ends of the tube, and there the bell is no longer the right answer. *A formula for an endless tube holds as long as the ink does not know that there is an end.*

</details>
