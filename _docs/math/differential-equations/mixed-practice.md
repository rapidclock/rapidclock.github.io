---
title: "Stage 15 Mixed Practice"
description: "Twenty-four problems from the whole stage on differential equations, in no order and without labels, each with a complete solution. A bottle of milk forgotten on the table, a road like a washboard, a wood with two kinds of squirrels, a ham in salt, a cable that answers when you strike it, two armies in a game, the salt of the sea and a ruler that clicks. Nobody says which method solves the equation. You practise the look that comes first, and you often find that you need no solution at all."
kind: practice
level: Beginner
time: 5 h
math: true
prereqs:
  - /math/differential-equations/from-words-to-an-equation/
next:
  - /math/differential-equations/paper-lab/
---

A lesson on second-order equations has second-order problems, and its title gives the method away. Outside, a car rattles over a bad road, and nobody says "forced oscillation, compare the paces". Choosing is a skill of its own, and one learns it only where nobody has chosen before.

This page has twenty-four problems from all eleven lessons, in no order.

## How to work

The four moves stay the same, in writing:

1. **Asked.** The whole path, or only one thing about it? Where it ends, how long it lasts, how much it adds up to, whether it holds?
2. **Plan.** If there is no equation yet, write the budget of a short time first. Then look at the equation and go down this list:
   - **Is there a smaller question?** A rest, a total, a kept quantity, a mean over a round. Many problems end here, without any solution.
   - **One unknown, first order.** Is the right side a product of a t part and a y part? Separate. Is y there only to the first power? Follower, or factor. Does t not appear? Arrows on a line.
   - **One unknown, second order, fixed numbers.** Roots. With a push: guess, and look first whether the push is in step.
   - **A push that is switched on and off.** Laplace, or piece by piece.
   - **Several unknowns, linear.** Eigenvalues.
   - **Several unknowns, not linear.** Rests, magnifying glass, watershed.
   - **The unknown is a whole curve.** State of rest, then pure shapes.
   - **Nothing fits.** Look for a better unknown. If there is none, walk by steps.
3. **Work.** Say before you calculate what the answer should roughly be, and which way it should bend.
4. **Close.** Put the solution back into the equation and into the start. Then ask: *does it still hold at the end of the story, or has something run out, stopped or turned round?*

Every solution opens with a line called **Recognise it**. It says what in the wording or in the equation gives the method away. Read it even where you were right.

Do them in two sittings of twelve.

## Problems 1 to 12

**1.** Do not solve these. Say in one sentence each what you would do, and why it works.

- (a) $$y'=y^2\cos t$$
- (b) $$y'+\tfrac{y}{t}=t$$ for t > 0
- (c) $$y''+4y'+5y=0$$
- (d) $$y''+4y=\sin 2t$$
- (e) $$y'=y-y^3$$, start at 0.2. Only the end of the story is asked for.
- (f) $$y'=\cos(y+t)$$
- (g) $$x'=y,\ y'=-\sin x$$. Asked for: how fast must it be at x = 0 to get over x = π?
- (h) $$u_t=u_{xx}$$ on a rod with both ends held at 0

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** You look at the shape and not at the letters. Which powers of y are there, does t appear by itself, how many dashes, how many unknowns?

(a) A product of a y part and a t part: **separate**. Left side dy/y², right side cos t dt (lesson 10.15).

(b) Linear, first order, and it cannot be separated: **a factor**. With the factor t the left side becomes $$(ty)'$$, and $$(ty)'=t^2$$ needs only one integral (lesson 15.2).

(c) Second order, linear, fixed numbers, no push: **the roots** of r² + 4r + 5 = 0. They are −2 ± i, so it swings while it fades (lesson 15.3).

(d) The left side alone swings with the pace 2, and the push has the pace 2 as well. It is **in step**, so the guess needs the additional factor t: $$At\cos 2t$$ (lesson 15.4).

(e) t does not appear and only the end is asked for: **arrows on a line**. The rests are −1, 0 and 1. At 0.2 the right side is positive, so it climbs to **1** (lesson 10.15).

(f) Neither separable nor linear. But y and t come only as the sum: **a new unknown** u = y + t. Then $$u'=1+\cos u$$, and that can be separated.

(g) Only a speed is asked for, not a time: **the kept quantity**. Divide one law by the other: y²/2 − cos x stays the same. From x = 0 to the top at x = π this gives y² = 4, so y = 2, and strictly speaking a little more (lessons 15.7 and 15.8).

(h) The unknown is a whole curve, and the ends are at rest: **pure shapes**, sines that each fade with their own clock (lesson 15.10).

**Check.** (b) $$y=\tfrac{t^2}{3}+\tfrac{C}{t}$$ has $$y'+\tfrac yt=\tfrac{2t}{3}-\tfrac{C}{t^2}+\tfrac{t}{3}+\tfrac{C}{t^2}=t$$ ✓. (d) $$y=-\tfrac14t\cos 2t$$ has $$y''+4y=\sin 2t$$ ✓.

**Answer:** (a) Separate. (b) Factor t. (c) Roots −2 ± i. (d) Guess with t. (e) Arrows; it goes to 1. (f) u = y + t. (g) Kept quantity; 2. (h) Pure shapes.

</details>

**2.** *The milk on the table.* Fresh milk has 1,000 bacteria in a millilitre. At a million it goes off. In the refrigerator they double every 8 hours, on a warm kitchen table every 40 minutes. Growth without a limit is a good model up to there.

- (a) How long does the milk keep in the refrigerator? How long if it stands on the table for the first 3 hours?
- (b) Somebody puts it on the table for 3 hours, but only on the second day. Is this better or worse than on the first day?
- (c) What does each hour on the table cost, in hours of refrigerator?
- (d) Milk does not get warm at once. Suppose the rate climbs evenly from the cold to the warm value during the first 2 hours on the table and stays there for the third hour. Back in the refrigerator it falls evenly again to the cold value, in 2 hours. How much does this change in (a)?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Doubles every …" is growth in proportion to what is there, with a rate that depends on the clock: $$y'=r(t)\,y$$. Separate, and only the *area* under r is left. Whoever sees this needs no solution for any of the four parts.

$$\ln\frac{y(T)}{y(0)}=\int_0^T r(t)\,dt$$

It is easier to count in doublings. From a thousand to a million is a factor of 1,000, and that is log₂ 1,000 = 9.97 doublings. The refrigerator makes 1/8 of a doubling an hour, the table 1.5.

(a) *Refrigerator only:* 9.97 · 8 = **80 hours**. *First 3 hours on the table:* they use up 3 · 1.5 = 4.5 doublings. The remaining 5.47 take 43.7 hours in the cold. Together **47 hours**. Three hours on the table have cost a day and a half.

(b) **It makes no difference.** An area does not ask when it was collected. (Most people feel that a warm start must be worse, because the bacteria "get a head start". But each doubling is a doubling, whenever it happens.)

(c) An hour on the table is 1.5 doublings, and those are **12 hours** of refrigerator. (The milk goes off only 11 hours earlier for it, because the hour on the table is an hour too.)

(d) Look at what comes on top of the cold rate: at most 1.5 − 0.125 = 1.375 doublings an hour. It climbs for 2 hours, stays for 1 hour, and falls for 2 hours. The area of this trapezium is 1.375 · (5 + 1)/2 = 4.125 doublings. If the milk had become warm at once and cold at once, it would have been 1.375 · 3 = 4.125. **It changes nothing at all.** *What the milk gains by warming up slowly it loses by cooling down slowly.*

{% include figure.html name="jn-milk" caption="Only the area counts. The slanted shape and the block above the cold rate have the same area, so they cost the same number of doublings." %}

**What the model leaves out.** In (d) the two slopes must be equally long. A full bottle between other bottles cools much more slowly than it became warm, and then the balance is a bad one. This is why one lets hot soup cool in a wide, flat dish.

**Check.** 4.5 doublings are a factor of 22.6, and 43.7/8 = 5.46 doublings are a factor of 44.1. Together 22.6 · 44.1 = 997, about 1,000 ✓.

**Answer:** (a) 80 hours; 47 hours. (b) No difference. (c) 12 hours. (d) Nothing.

</details>

**3.** *Six pictures, eight equations.* Each picture shows one solution. Time runs to the right, and the line is the value 0. Two of the equations have no picture.

{% include figure.html name="jn-six" caption="Six solutions, without numbers. Each has one feature that gives it away." %}

- (a) $$y'=2-0.5y$$, start 0
- (b) $$y'=y\left(1-\tfrac y3\right)$$, start 0.1
- (c) $$y''+0.4y'+4y=0$$, start 1, at rest
- (d) $$y''+4y=\cos 2t$$, start 0, at rest
- (e) $$y''+4y=\cos 2.4t$$, start 0, at rest
- (f) $$y''-0.2y'+4y=0$$, start 0.1, at rest
- (g) $$y'=-\sqrt y$$, start 4
- (h) $$y'=1+y^2$$, start 0

Which belongs to which? What would the pictures of the two that are left over look like?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** For each equation ask three things: does it swing, what happens to the size of the swings, and where does it come to rest?

- **Picture 1 is (b).** It begins slowly, is steepest in the middle and ends at a level. Growth that is braked by its own size does this. In (a) the rate is greatest at the very beginning.
- **Picture 2 is (e).** The swings grow, die down and grow again. The push has the pace 2.4 and the own motion 2. They run with each other, then against each other.
- **Picture 3 is (g).** It *arrives* at zero, after a finite time, and stays there. An ordinary fading $$y'=-ky$$ only comes nearer and nearer.
- **Picture 4 is (d).** The push is in step, and the swings grow without end, each by the same amount.
- **Picture 5 is (a).** It is steepest at the start and creeps towards the level 4: a follower.
- **Picture 6 is (c).** The swings fade, each by the same factor.

*Left over:* **(f)** swings and grows, because the friction has the wrong sign. Its peaks have the same *ratio* from one to the next, those of picture 4 have the same *difference*. In a picture that shows only the first few swings one can confuse them. Measure four peaks and look: 1, 2, 3, 4 is a push in step, 1, 2, 4, 8 is a motion that feeds itself. **(h)** has no swings at all. It is tan t, and it goes through the roof at t = π/2.

*How to notice such things in real data:* before you fit any formula, ask whether the differences or the ratios are constant. It takes a minute and decides between two completely different causes.

**Check.** (d) has the solution $$\tfrac14t\sin 2t$$: at t = 0 it is 0 and at rest, and the height of its peaks is t/4 ✓.

**Answer:** 1 (b), 2 (e), 3 (g), 4 (d), 5 (a), 6 (c); left over (f), which grows by a fixed ratio, and (h), which runs away in a finite time.

</details>

**4.** *The chain at the edge.* A fine chain of 1 m lies stretched out on a polished table. The last 10 cm hang over the edge. Somebody lets go.

- (a) Only the hanging part is pulled down, but the whole chain has to move. Write down the law for the hanging length x and solve it.
- (b) How long does it take until the last link leaves the table? How fast is the chain then?
- (c) How long would it take if only 1 mm hung over the edge at the start? And if nothing did?
- (d) Now a cloth lies on the table. The part of the chain that lies on it is held back with a quarter of its weight. How much must hang over so that the chain moves at all? How long does it take from 30 cm?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The more hangs, the stronger the pull. The acceleration is in proportion to x *with a plus sign*. That is not a swing, it is a flight from the rest: two real roots, one of them positive.

(a) The share x/L of the chain is pulled, so

$$x''=\frac gL\,x$$

The roots are ±w with w = √(9.81/1) = 3.132 per second. At the start x = 0.1 and x′ = 0, and that needs equal parts of both: $$x=0.05\,(e^{wt}+e^{-wt})=0.1\cosh wt$$ (lessons 7.8 and 15.3).

(b) x = 1 wants cosh wt = 10, so wt = ln(10 + √99) = 2.993 and t = **0.96 s**. The speed is $$0.1\,w\sinh wt=0.1\cdot3.132\cdot\sqrt{99}$$ = **3.12 m/s**.

(c) cosh wt = 1,000 gives wt = ln 2,000 = 7.601, and t = **2.43 s**. A hundred times less at the start costs only two and a half times the time. Each factor of ten costs ln 10/3.132 = 0.74 s. *With nothing over the edge* the time is **infinite**: x = 0 is a rest. In truth a breath of air is enough, and then the logarithm sees to it that one does not wait long. *Near an unstable rest the size of the start hardly matters for the time.* That is a comfort, because a rough guess of the start is enough. It is also a warning, because nothing stays there for long. (On which side of the rest one starts matters very much. That decides where one ends.)

(d) Pull x, held back by (1 − x)/4. Together

$$x''=g\,\bigl(x-\tfrac14(1-x)\bigr)=1.25\,g\,(x-0.2)$$

The rest has moved to **0.2 m**. Below this nothing moves. (The equation says that the chain would creep back *onto* the table. It does not. Friction only holds, it never pulls. The law is valid only while the chain slides.) From 0.3 m the distance to the rest is 0.1 and must grow to 0.8: cosh wt = 8 with w = √12.26 = 3.502, so t = 2.769/3.502 = **0.79 s**.

**Check.** By energy: the hanging part grows from 0.1 to 1, and the height that the weight loses is (1² − 0.1²)/2 = 0.495 m for the whole chain. v² = 2 · 9.81 · 0.495 = 9.71, v = 3.12 ✓.

**Answer:** (a) x = 0.1 cosh(3.132 t). (b) 0.96 s; 3.12 m/s. (c) 2.43 s; never. (d) More than 20 cm; 0.79 s.

</details>

**5.** *Radon in the cellar.* Radon is a radioactive gas that seeps out of the ground. Into a cellar comes so much of it that the air would gain 20 units in every hour (becquerels per cubic metre). It decays with a half-life of 3.82 days. With the door shut, cracks change 0.05 of the air in an hour. In the European Union the reference level for homes may be 300 units at most, as a mean over the year.

- (a) To which value does the cellar settle with the door shut? How long does that take? Which carries more away, the decay or the cracks?
- (b) What would happen if one sealed all the cracks, but not the floor?
- (c) Every morning somebody opens everything wide for one hour. The air then changes 5 times. What does the day look like once it has settled into a round?
- (d) Instead, a small window is left open a crack all day, and the air changes 0.25 times an hour in all. Compare with (c). About as much fresh air flows through in both cases.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A steady stream in, streams out in proportion to what is there: a follower. In (c) the rate of the way out is switched. Then you take the follower piece by piece, and the end of one piece is the start of the next.

The decay takes ln 2/(3.82 · 24 h) = 0.00756 of it in an hour.

(a) c′ = 20 − (0.05 + 0.00756)c. The rest is 20/0.05756 = **347 units**, and the clock is 1/0.05756 = **17 hours**. After two days it is nearly there, and that is above the reference level of 300. Of what goes away, 0.05/0.0576 = 87 per cent goes through the cracks. *The gas is radioactive, but what matters in a house is the draught.*

(b) Only the decay is left. The rest would be 20/0.00756 = **2,650 units**, with a clock of 5.5 days. A cellar that has been sealed to save heat can become seven times worse, and one does not notice it on the first day.

(c) While everything is open the rest is 20/5.0076 = 4 and the clock is 12 minutes. After an hour hardly anything is left of the night. Then it climbs back towards 347 with the clock of 17.4 hours. Put the two pieces together until the end of the day is its beginning: **about 257 just before the airing and 6 just after it**. Over the 23 hours the mean is 158, over the whole day about 154. The mean is what the reference level asks for, so this cellar is all right, although not good.

$$c=347-(347-6)\,e^{-t/17.4}$$

After 23 hours this is 347 − 341 · 0.267 = 256 ✓.

(d) The rest is 20/(0.25 + 0.0076) = **78 units**, half of the mean in (c), with the same amount of air. In (c) most of the fresh air came in when there was hardly any radon left to carry out. *A source that never stops wants a way out that never stops.*

{% include figure.html name="jn-radon" caption="Two ways to use the same air. One wide open hour in the morning, and the cellar fills again. A window open a crack keeps it low." %}

**What the model leaves out.** In winter a small open window costs heat all day. And warm air that rises in the house can *suck* more radon out of the ground. The usual cure is to draw it off below the floor, before it becomes a stream into the house.

**Check.** Over a round what comes in must go out: 24 · 20 = 480. In 23 hours 0.0576 · 158 · 23 = 209 goes, and in the open hour the 251 that disappear and the 20 that come in go away: 209 + 271 = 480 ✓.

**Answer:** (a) 347; clock 17 hours; the cracks. (b) About 2,650. (c) Between 6 and 257, mean about 154. (d) 78, half of it.

</details>

**6.** *The washboard road.* On a gravel road the traffic has made bumps, one every 60 cm. A wheel on its tyre and its spring hops 12 times a second if one leaves it alone. The bumps push from below, so it is a motion on *shaking ground*. Without friction the wheel goes up and down by $$\dfrac{1}{\lvert 1-r^2\rvert}$$ of the height of a bump, with r = pace of the bumps/own pace.

- (a) At what speed is it worst?
- (b) How strongly does the wheel move at 5 km/h and at 80 km/h?
- (c) From what speed on does the wheel move less than the road? At 80 km/h the ride is smooth. Is it safe?
- (d) With a shock absorber the gain is $$\sqrt{\dfrac{1+(r/Q)^2}{(1-r^2)^2+(r/Q)^2}}$$. Compare a worn one (Q = 3) with a new one (Q = 1), at the worst speed and at 80 km/h.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Something with an own pace is pushed with another pace, again and again. Before you solve anything, write down the two paces and divide.

(a) In step: 12 bumps a second, 0.6 m each. v = 7.2 m/s = **26 km/h**.

(b) *5 km/h* = 1.39 m/s are 2.31 bumps a second, r = 0.193: gain **1.04**. The wheel follows the road. *80 km/h* = 22.2 m/s are 37.0 bumps a second, r = 3.09: gain 1/(9.53 − 1) = **0.12**. The bumps come too fast for the wheel to follow.

(c) The gain is 1 where r² − 1 = 1, so r = √2: from 1.414 · 26 = **37 km/h** on. (With friction this place stays the same.)

*Is it safe?* No. If the wheel hardly moves while the ground falls away under it, then it **presses hard on each crest and hardly at all, or not, in the hollows**. A wheel that does not press cannot steer or brake. The driver feels a smooth ride exactly because the tyre has lost contact with much of the road. *The answer to "how much does it move" is not the answer to "how well does it hold".*

(d) At r = 1: √(1 + Q²) gives **3.2** for the worn and **1.4** for the new one. At 80 km/h: **0.17** and **0.36**. The new one helps very much at 26 km/h, and above 37 km/h it passes on *more* of the bumps. Every shock absorber is a bargain between two speeds.

**Check.** For large r and small friction the gain is about 1/r² = 1/9.5 = 0.105, near 0.12 ✓.

**Answer:** (a) 26 km/h. (b) 1.04; 0.12. (c) From 37 km/h; no, the tyre loses its grip. (d) 3.2 against 1.4; 0.17 against 0.36.

</details>

**7.** *Red and grey.* In a wood live red squirrels r and grey squirrels g, both counted in hundreds, and they eat the same nuts. In a year

$$\begin{aligned}
r'&=r\,(5-r-2g)\\
g'&=g\,(4-g-r)
\end{aligned}$$

- (a) What happens if there is only one kind? How much does a grey one hurt the reds, compared with a red one?
- (b) Find all rests and say what kind they are.
- (c) At present there are 200 red and 100 grey ones. Which kinds increase at the moment? How does it end?
- (d) In a mixed wood each kind finds food that the other does not touch. Both numbers for the harm done to the *other* kind are halved. What now?
- (e) Say in words when two rivals can live together.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two unknowns, and products of them: the law of meetings. "How does it end" does not ask for a path. Look for the rests, put each under the glass, and look for the watershed.

(a) Alone, the reds settle at 500, the greys at 400. A grey one takes twice as much from the reds as another red one does.

(b) r = 0 or r + 2g = 5, and g = 0 or g + r = 4. That gives **(0, 0), (5, 0), (0, 4) and (3, 1)**. The matrix of slopes is

$$\begin{pmatrix}5-2r-2g&-2r\\-g&4-2g-r\end{pmatrix}$$

At (0, 0): 5 and 4, both positive, everything grows. At (5, 0): −5 and −1, **stable**. At (0, 4): −3 and −4, **stable**. At (3, 1) it is $$\begin{pmatrix}-3&-6\\-1&-1\end{pmatrix}$$ with T = −4 and D = 3 − 6 = −3: **a saddle**. So one of the two always disappears, and the start decides which.

(c) At (2, 1): r′ = 2 · (5 − 2 − 2) = 2 and g′ = 1 · (4 − 1 − 2) = 1. **Both increase**, the reds even twice as fast. And yet the **greys win**. The watershed is the path that runs into the saddle (3, 1). Near the saddle it has the direction of the eigenvector that belongs to the negative eigenvalue: λ = −2 − √7 = −4.65 gives (1, 0.27). So if you go from (3, 1) one to the left, it lies 0.27 lower, at about 73 grey ones (with small steps one finds 72). 100 is above it. The reds climb for half a year to 240, turn round, and are gone after five years.

{% include figure.html name="jn-squirrels" caption="The map of the wood. The dashed line is the watershed. The start at 200 red and 100 grey lies above it, although both kinds increase at first." %}

*How to notice:* that a number increases says something about today. Which side of the watershed it is on says something about the end. Whoever counts only the reds finds 224 of them after a year, more than before, and gives the all-clear.

(d) Now r′ = r(5 − r − g) and g′ = g(4 − g − 0.5r). The rest in the middle is r + g = 5, g + 0.5r = 4, so **r = 2, g = 3**. There T = −5 and D = 6 − 3 = 3: stable. The two rests with only one kind have become unstable: at (5, 0) the greys grow with 4 − 2.5 = 1.5. **Both stay.**

(e) *They live together if each kind hurts itself more than it hurts the other.* More exactly: multiply the two numbers for the harm done to the other. In (b) that was 2 · 1 = 2, in (d) it is 1 · 0.5 = 0.5, and the harm done to themselves is 1 · 1 = 1. And neither may be so weak that a wood full of the others leaves it nothing.

**What the model leaves out.** In Britain the grey squirrel has pushed out the red one in most places. But food is not the only reason. The greys carry a virus that hardly harms them and kills the reds. A law of meetings, but another one.

**Check.** (3, 1): 5 − 3 − 2 = 0 and 4 − 1 − 3 = 0 ✓.

**Answer:** (a) 500; 400; twice as much. (b) (5, 0) and (0, 4) stable, (3, 1) saddle, (0, 0) unstable. (c) Both; the greys win. (d) Both stay, at 200 and 300. (e) If each hurts itself more than the other.

</details>

**8.** *The water clock.* In a jar with straight walls the water stands 25 cm high. It runs out through a small hole in the bottom. The water shoots out with a speed in proportion to √h, so the level obeys $$h'=-k\sqrt h$$. After 10 minutes the water is 16 cm high.

- (a) Find the level after 20, 30 and 40 minutes. When is the jar empty?
- (b) When is it half empty? How much later is it quite empty?
- (c) A clock should have marks at equal distances. What shape must the jar have so that the level falls evenly?
- (d) The formula of (a) says that after 60 minutes the water is 1 cm high again. What is wrong?
- (e) In the evening somebody finds the jar empty. Can one calculate when it was full?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** First order, t does not appear, not linear because of the root: separate. Then look at what falls evenly. It is not h.

(a) $$\dfrac{dh}{\sqrt h}=-k\,dt$$ gives 2√h = 2√25 − kt. So **the root falls evenly**: from 5 to 4 in 10 minutes. Then come 3, 2, 1, 0, and the levels are **9, 4 and 1 cm**. The jar is empty after **50 minutes**. (In equal times the level falls by 9, 7, 5, 3 and 1 cm. These are the odd numbers of a falling stone, run backwards.)

(b) √12.5 = 3.54, so after 14.6 minutes. The second half takes **35 minutes**. If the water had gone on as fast as at the start, with 0.1 · 2 · 5 = 1 cm a minute, it would have been empty after 25 minutes. The slowing down has doubled the time exactly.

(c) If the surface A changes with the height, then A(h) · h′ is what runs out, in proportion to √h. For h′ to be constant, A must be in proportion to √h. The area is πr², so **r is in proportion to the fourth root of h**. If the jar is 20 cm wide at the height of 25 cm, it has to be $$20\cdot\sqrt[4]{4/25}$$ = 12.6 cm wide at 4 cm. The oldest water clocks that we have, from Egypt, are indeed wider at the top than at the bottom.

{% include figure.html name="jn-clock" caption="Marks for every 10 minutes. In the straight jar they come closer and closer together. In the curved one they have equal distances." %}

(d) √h = 5 − 0.1t is a *root*, and it cannot be negative. The formula h = (5 − 0.1t)² forgets this when it is squared, and after t = 50 it describes a jar that fills itself. **The formula is valid up to 50 minutes. After that h = 0**, and that is also a solution.

(e) **No.** From h = 0 many paths lead backwards. The jar may have become empty a minute ago or last week. At h = 0 the slope of √h is infinite, and there the promise "one start, one path" does not hold (lesson 15.1). *In a law that fades like* $$y'=-ky$$ *one can always calculate back. Here the past is really lost.*

**Check.** h = (5 − 0.1t)² has h′ = −0.2(5 − 0.1t) = −0.2√h ✓.

**Answer:** (a) 9, 4 and 1 cm; 50 minutes. (b) After 14.6 minutes; 35 minutes later. (c) Radius in proportion to the fourth root of the height. (d) It is valid only up to 50 minutes. (e) No.

</details>

**9.** *The launch.* The skipper of a motor launch turns the engine up slowly and evenly. The push grows by 0.001 m/s² in every second. The water brakes with 0.008v². The launch starts at rest:

$$v'=0.001\,t-0.008\,v^2$$

- (a) Go down the list in "How to work". Why does none of the formulas fit?
- (b) What is v roughly in the first half minute? And roughly after five minutes?
- (c) The second estimate is a little too high. By how much? Use that v′ is not quite zero.
- (d) Walk from 0 to 100 seconds in four steps of 25 seconds, with the rate in the middle of each step. How good is it? The truth is 2.98 m/s.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** t stands by itself and v is squared. That is the warning: there may be no formula that you know. But two *questions* have easy answers, one at the beginning and one at the end. Between them you walk.

(a) It is not a product of a t part and a v part. It is not linear because of v². t appears, so there are no arrows on a line. There is one unknown and no kept quantity. (With $$v=125\,u'/u$$ it becomes linear, $$u''=\tfrac{t}{125{,}000}\,u$$. But its solutions are new functions, named after George Airy, and you would look up their values in a table that somebody has walked by steps.)

(b) *At the beginning* v is so small that the brake hardly matters: v ≈ 0.0005t². After 30 s this is **0.45 m/s**, and the brake 0.008 · 0.45² = 0.0016 is small against the push of 0.03 ✓. *Later* the push and the brake are nearly equal, because the water answers quickly: v ≈ √(0.001t/0.008) = √(t/8). After 300 s this is **6.1 m/s**.

(c) The launch runs after a rest that moves. √(t/8) itself grows with v/(2t) = 6.12/600 = 0.0102 m/s². So the brake must be smaller than the push by about this much: 0.3 − 0.008v² = 0.0102 gives v = **6.02 m/s**, 0.1 less. A walk with small steps gives 6.01. *A quick follower is nearly there, and what is missing is speed times lateness.*

(d) In each step: the rate at the start, half a step ahead with it (*mid v*), the rate there (*mid rate*), and then the whole step with that one.

| t | v | rate | mid v | mid rate |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0.0125 |
| 25 | 0.313 | 0.0242 | 0.615 | 0.0345 |
| 50 | 1.174 | 0.0390 | 1.661 | 0.0404 |
| 75 | 2.185 | 0.0368 | 2.645 | 0.0315 |
| 100 | 2.973 | | | |

**2.97 m/s**, half a per cent too small, and only four lines of work.

{% include figure.html name="jn-launch" caption="The speed of the launch. At first it follows the thin curve without a brake, later the dashed line on which push and brake are equal, always a little below it. The dots are the four steps." %}

**Check.** Do the two estimates fit together? They meet where 0.0005t² = √(t/8), at about 80 s. That is where the curve bends over ✓.

**Answer:** (a) Not separable, not linear, and t appears. (b) 0.45 m/s after 30 s; about 6.1 m/s after 300 s. (c) By about 0.1 m/s. (d) 2.97 m/s, half a per cent too small.

</details>

**10.** *Onions.* Somebody fries onions for exactly one hour. The smell in the kitchen follows the pan with a clock of half an hour, the smell in the hall follows the kitchen with a clock of one hour. In units in which steady frying would lead to 1 in both rooms:

$$\begin{aligned}
x'&=2\,(s(t)-x)\\
y'&=x-y
\end{aligned}$$

Here s(t) is the pan: 1 during the first hour, and 0 after it.

- (a) How strong is the smell in both rooms at the end of the hour?
- (b) When is it strongest in the hall, and how strong?
- (c) When has the hall fallen below 0.05, where one no longer notices it?
- (d) Two hours after the pan has been taken off, guests stand at the door. Which window does one open now, the one in the kitchen or the one in the hall? And which one would have been right two hours ago?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "For exactly one hour" is a switch, and two followers in a row are two factors. This is what the Laplace transform is made for: solve it for a pan that stays on, then subtract the same thing an hour later.

*Pan on for ever.* S = 1/s, so

$$\begin{aligned}Y&=\frac{1}{s+1}\cdot\frac{2}{s+2}\cdot\frac1s\\[4pt]&=\frac1s-\frac{2}{s+1}+\frac{1}{s+2}\end{aligned}$$

Read back: $$1-2e^{-t}+e^{-2t}=(1-e^{-t})^2$$. Call it G(t). In the kitchen it is $$1-e^{-2t}$$.

(a) t = 1: the kitchen has $$1-e^{-2}$$ = **0.86**, the hall 0.632² = **0.40**.

(b) After the hour y = G(t) − G(t − 1). With $$w=e^{-t}$$ the square of the difference gives

$$y=2(e-1)\,w-(e^2-1)\,w^2$$

This is a parabola in w. Its top is at $$w=\dfrac{e-1}{e^2-1}=\dfrac1{e+1}$$, so t = ln(e + 1) = **1.31 hours, 19 minutes after the pan has been taken off**. There y = (e − 1)/(e + 1) = **0.46**. *The hall smells strongest when there has been nothing in the pan for a quarter of an hour.* As long as the kitchen is stronger than the hall, the hall goes on rising.

(c) 6.39w² − 3.44w + 0.05 = 0 gives w = 0.0150 (the other root lies before the pan was off), so t = **4.2 hours**, more than three hours after the cooking.

(d) After two hours the kitchen is nearly clean, $$0.86\cdot e^{-4}$$ = 0.016. What is in the hall fades with the *hall's* clock of one hour. So now **the hall window**. Two hours ago it was **the kitchen window**. There was 0.86 in the kitchen, and it was still going to feed the hall for a good while. If a wide open window had cleared the kitchen at once, the hall would have 0.40 · $$e^{-2}$$ = 0.05 now instead of 0.16. *Early in the story one stops the source, late in the story one helps the slowest clock.*

{% include figure.html name="jn-onions" caption="The smell in the kitchen and in the hall. The hall rises until the two curves meet, and then it is the slower one to fade." %}

**Check.** At the top y′ = 0, so x = y must hold there. x = 0.865 · $$e^{-2\cdot0.313}$$ = 0.462 ✓.

**Answer:** (a) 0.86 and 0.40. (b) After 1.31 hours; 0.46. (c) After 4.2 hours. (d) Now the hall, two hours ago the kitchen.

</details>

**11.** *The ham in salt.* A family has an old rule: a piece of meat stays in the salt for one day per centimetre. For flat pieces of 5 cm it has always been right. Now somebody lays a ham of 20 cm in salt, for 20 days. In cold meat salt spreads with D ≈ 0.5 cm² a day. Take the piece as a flat plate that is salted from both sides, and call the salt at the edge 1.

- (a) How long does it take until the middle of a 5 cm piece has half the salt of the edge? Use only the slowest shape.
- (b) How long does the ham take for this? How salty is its middle after 20 days?
- (c) What should the rule be?
- (d) The ham is taken out after 20 days and hangs in the cold for some weeks. No salt comes in or goes out. What does its middle do?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Something spreads into a body, and the unknown is a whole curve. Take away the state of rest (1 everywhere), and what is missing is made of pure shapes. And a rule that says "per centimetre" for something that spreads is suspicious before one has calculated anything: **the time grows with the square of the thickness**.

What is missing begins as 1 everywhere. The first shape has the height 4/π and the clock L²/(π²D), and in the middle

$$c\approx1-\frac4\pi\,e^{-t/\tau},\qquad \tau=\frac{L^2}{\pi^2D}$$

(a) τ = 25/4.935 = 5.07 days. Half: t = τ ln(8/π) = 5.07 · 0.935 = **4.7 days**. For 5 cm the rule is right.

(b) Four times as thick, sixteen times as long: **76 days**. After 20 days t/τ = 20/81.1 = 0.247. So early the first shape alone is not enough (it would give 0.005), and you take the second one: 1 − 1.273 · 0.781 + 0.424 · 0.109 = **0.05**. The middle has a twentieth of the salt. In a warm room it spoils from the inside, with bacteria that one neither sees nor smells from the outside.

(c) **t ≈ 0.19 L²** days, with L in cm: 5 cm need 4.7 days, 10 cm need 19, 20 cm need 76. *Whoever has tested a rule at one thickness has not tested it.* A rising line and a parabola that both start at 0 always meet once more, and there the wrong rule looks right.

(d) Now both ends are closed. The total amount stays, and everything runs towards its mean. After 20 days the mean over the ham is 0.36, while the middle has 0.05. So **the middle goes on getting saltier, up to 0.36**, and the edge loses salt. The slowest shape that fits a ham salted equally from both sides has the clock 400/(4 · 4.935) = 20 days. Butchers do exactly this: a short time in salt, and then a long rest in the cold, so that the salt moves inwards without the edge becoming inedible.

{% include figure.html name="jn-ham" caption="The salt across the ham of 20 cm. After 20 days in salt, then after 20 and 60 more days of hanging without salt. The middle goes on rising, and the area stays the same." %}

**What the model leaves out.** The ham is not a plate, and it has a bone and a skin. *This is not a recipe.* For food one takes tested times.

**Check.** The rule t = 0.19L² and the rule t = L meet at L = 1/0.19 = 5.3 cm, near the piece for which the family had tried it ✓.

**Answer:** (a) 4.7 days. (b) 76 days; about 0.05. (c) About 0.19 L² days. (d) It rises to 0.36.

</details>

**12.** *Two parlours.* Two ice-cream parlours stand on the same square. Each spends money on advertising, x and y hundred euros a week. Each would spend a certain amount by itself, and each reacts to what the other one does. Time in months:

$$\begin{aligned}
x'&=-x+0.5y+3\\
y'&=-y+0.8x+2
\end{aligned}$$

- (a) What would each spend without the other? Where do they settle together?
- (b) How long does it take until they have settled?
- (c) Both get new managers, who react more strongly: 1 instead of 0.5 and 1.5 instead of 0.8. What happens?
- (d) When exactly does such a race stay calm? What is the calculated "rest" worth if it does not?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two unknowns, each only to the first power, fixed numbers: a linear system with a steady push. The rest comes from two ordinary equations. Whether it is worth anything is decided by the eigenvalues.

(a) Alone 3 and 2, together **5**. With each other: x = 0.5y + 3 and y = 0.8x + 2 give y = 0.4y + 4.4, so y = **7.3** and x = **6.7**, together 14. Nearly two thirds of the money goes only into answering the other one.

(b) The matrix $$\begin{pmatrix}-1&0.5\\0.8&-1\end{pmatrix}$$ has T = −2 and D = 1 − 0.4 = 0.6. λ = −1 ± √0.4, that is −0.37 and −1.63. The slow clock is 1/0.368 = **2.7 months**. Alone, each would have had a clock of 1 month. *Whoever reacts to somebody who reacts takes longer to come to rest.* After about eight months 95 per cent of the way is done.

(c) D = 1 − 1.5 = −0.5, a saddle. λ = −1 + √1.5 = 0.22. The spending **grows by itself, and in the long run it doubles every ln 2/0.2247 = 3.1 months**, until one of them has no money left. The equations also have a "rest": x = y + 3 and y = 1.5x + 2 give x = −10, y = −13. Nobody can spend −1,000 euros. (Strictly speaking it is the distance from this "rest" that doubles every 3.1 months. So at first the spending grows even faster: from the old 6.7 to twice as much takes only a month and a half.)

(d) D > 0: **the product of the two reactions must be smaller than 1**. One of them may be hot-tempered if the other one is calm enough. *If the product is larger, the equations for the rest still have a solution, but nobody ever arrives there.* So first look at the eigenvalues and only then calculate the rest. A negative rest is a sign that one should have looked.

With the same two lines the weather researcher Lewis Fry Richardson described the arms races of states, in the 1930s. His condition for calm is the one in (d).

**Check.** 0.5 · 7.33 + 3 = 6.67 ✓. 0.8 · 6.67 + 2 = 7.33 ✓.

**Answer:** (a) 3 and 2; 6.7 and 7.3. (b) Clock 2.7 months. (c) It runs away and in the long run doubles every 3.1 months. (d) Product of the reactions below 1; nothing.

</details>

## Problems 13 to 24

**13.** *The boat that glides.* A rowing boat goes at 4 m/s, and everybody takes the oars in. The water brakes with v² as long as the boat is fast: $$v'=-\dfrac{v^2}{12}$$, in metres and seconds.

- (a) How far does it glide until the speed is halved? Take the way x as the clock.
- (b) How far, and how long, until it does only 0.5 m/s?
- (c) How far does it glide in all, according to this law?
- (d) Below 0.5 m/s the brake goes with v itself: $$v'=-\dfrac{0.5\,v}{12}$$. How far does it glide in all now? Which of the two laws decides the question?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "How far" asks for metres, and the law speaks of seconds. Before you solve it for t and then add everything up, change the clock: v′ = v · dv/dx.

(a) v · dv/dx = −v²/12, so dv/dx = −v/12. *Over the way* it is the simplest law of all: $$v=4\,e^{-x/12}$$. Half the speed after 12 ln 2 = **8.3 m**, whatever the speed was.

(b) From 4 to 0.5 it is halved three times: **25 m**. For the time you separate: 1/v rises evenly, 1/v = 1/4 + t/12. From 0.25 to 2 takes 12 · 1.75 = **21 seconds**.

(c) $$x=12\ln\!\left(1+\tfrac{t}{3}\right)$$ grows **without a limit**. After an hour it would be 85 m, and the boat would still move, with 3 mm/s. This is not what boats do.

(d) Over the way the new law is dv/dx = −0.5/12, a straight line. From 0.5 m/s it takes exactly **12 m** to 0. Together **37 m**. It never quite stops in time (the last part fades like $$e^{-t/24}$$), but the way is finite. *The strong brake at the beginning takes away nearly all the speed. The question where it ends is decided by the law for slow motion.*

*How to notice:* if a law gives an absurd answer for the end of a story, look whether it was measured there. A brake with v² has been measured in fast boats.

**Check.** Both laws give the same brake at 0.5 m/s: 0.25/12 = 0.0208 and 0.5 · 0.5/12 = 0.0208 ✓.

**Answer:** (a) 8.3 m. (b) 25 m; 21 s. (c) Without a limit. (d) 37 m; the second one.

</details>

**14.** *The ferry cable.* A ferry is held against the current by a steel cable that is stretched across the river. At the moment it is unhooked, and the cable carries only itself. The two posts are 240 m apart. One metre of cable weighs 0.6 kg. Somebody hits the cable beside a post with a piece of wood, holds a hand on it, and feels the knock come back again and again. The third time comes after 12.0 seconds.

- (a) How fast do waves run on this cable?
- (b) Waves on a cable have c² = T/μ. How strong is the pull T?
- (c) How far does the cable hang down in the middle? Get the shape from the same equation, with the weight in it: $$u_{tt}=c^2u_{xx}-g$$.
- (d) Show that the sag depends only on the time of one round trip, and on nothing else.
- (e) The stopwatch is wrong by 0.1 s. How wrong is the sag? Why does one wait for the third echo?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The unknown is a whole curve, so it is a partial differential equation. But both questions are about parts of it that you know: how fast something runs along it, and its state of rest.

(a) One round trip takes 4.0 s and is 480 m long: c = **120 m/s**.

(b) T = μc² = 0.6 · 14,400 = **8,640 N**, as much as the weight of a small car.

(c) At rest $$u_{tt}=0$$, so the bend is the same everywhere: $$u_{xx}=\dfrac{g}{c^2}$$. A curve with a constant bend is a parabola, and over a length L it hangs down by

$$\frac{g}{c^2}\cdot\frac{L^2}{8}=\frac{9.81}{14{,}400}\cdot\frac{57{,}600}{8}=4.9\ \text{m}$$

(d) L/c is half a round trip, t/2. So the sag is g · (t/2)²/8 = **gt²/32**. Neither the length nor the weight nor the pull are in it. With 4.0 s: 9.81 · 16/32 = 4.9 m ✓. A long tight cable and a short loose one with the same echo hang down equally far.

People who hang up power lines really do this. They strike the wire, count the echoes and read the sag from a table, and nobody has to climb up with a ruler.

(e) 0.1 s of 12.0 are 0.83 per cent, and t is squared: **1.7 per cent, 8 cm**. With the first echo alone, 0.1 s of 4.0 would be 2.5 per cent and the sag wrong by 5 per cent. The hand that stops the watch makes the same mistake after 4 seconds as after 12, and three echoes share it.

**What the model leaves out.** The parabola is right only for a small sag. Here it is 4.9 m over 240 m, and that is small enough: the true chain curve differs by a few millimetres.

**Check.** By the forces: half the weight, 0.6 · 9.81 · 120 = 706 N, pulls at the lever 60 m, and the pull at the lever of the sag: 706 · 60/8,640 = 4.9 m ✓.

**Answer:** (a) 120 m/s. (b) 8,640 N. (c) 4.9 m. (d) gt²/32. (e) About 1.7 per cent, 8 cm.

</details>

**15.** *Burnt toast.* Somebody forgets the toaster, and it gives off 200 mg of smoke into a kitchen of 80 m³. An open window changes 120 m³ an hour. Nobody knows how the smoke came out: at once, or bit by bit over ten minutes. The harm goes with concentration times time.

- (a) How large is $$\int_0^\infty c\,dt$$ for somebody who stays in the kitchen until everything has gone?
- (b) What would a larger kitchen change?
- (c) A hood over the stove catches 40 per cent of the smoke at once. What does it bring?
- (d) Suppose the smoke came out all at once and the person leaves after one hour. How much have they been spared?
- (e) What cannot be found in this way?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** An unknown function m(t) in the equation looks like an obstacle. But the question is about a *total*, and a budget over the whole time does not need the path.

(a) The budget: V c′ = m(t) − Q c. Add it all up from the beginning to the end. At the beginning there was no smoke in the room and at the end there is none, so the left side gives 0:

$$\begin{aligned}0&=M-Q\int_0^\infty c\,dt\\[4pt]\int_0^\infty c\,dt&=\frac MQ=\frac{200}{120}=1.67\end{aligned}$$

The unit is milligrams per cubic metre times hours.

**It does not matter how the smoke came out.** What goes in has to go out through the window, and the window takes Q · c.

(b) **Nothing.** V is not in it. In a large kitchen the smoke is thinner and stays longer.

(c) Only 120 mg get into the room: **1.0**, a saving of 40 per cent. The same is brought by a window that changes 200 m³ an hour.

(d) The air fades with 120/80 = 1.5 an hour. After one hour $$1-e^{-1.5}$$ = 0.78 of the total has been breathed in. They have been spared **22 per cent**. It would have been better to go out for the first half hour: $$1-e^{-0.75}$$ = 53 per cent of the total lies there.

(e) **The highest concentration.** For this one needs V and the way the smoke came out: at most 200/80 = 2.5 mg/m³. A smoke alarm asks for the peak, lungs that have to live with it ask for the total. *First find out which of the two is meant. One of them needs a solution, the other needs one line.*

**What the model leaves out.** It takes the kitchen as one well-stirred pot. Whoever stands between the toaster and the window breathes in much more than the mean.

**Check.** All at once: c = $$2.5\,e^{-1.5t}$$, area 2.5/1.5 = 1.67 ✓.

**Answer:** (a) 1.67 mg/m³ times hours. (b) Nothing. (c) 1.0 instead of 1.67. (d) 22 per cent. (e) The peak.

</details>

**16.** *Two swings on one frame.* Two equal swings hang on the same frame, and the frame gives way a little. So each feels what the other one does:

$$\begin{aligned}
x''&=-4x-0.4\,(x-y)\\
y''&=-4y-0.4\,(y-x)
\end{aligned}$$

One child is pulled back to x = 1 and let go. The other swing hangs still, y = 0.

- (a) Take the sum and the difference of the two as new unknowns. What do their laws look like?
- (b) What do the two swings do? After what time has the second swing got everything?
- (c) How must one start so that nothing is handed over?
- (d) The second swing has a shorter rope, with 6.25 instead of 4 in its line. Show that the trick with sum and difference fails. What should one do instead, and what does it give?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two unknowns that are mirror images of each other. Whenever a problem does not change if you exchange the two, try the sum and the difference. They are the eigenvectors, and you have found them without a determinant.

(a) *Sum* p = x + y: the coupling falls out, p″ = −4p. *Difference* q = x − y: q″ = −4q − 0.8q = −4.8q. **Two separate swings**, with the paces 2 and √4.8 = 2.191.

(b) At the start p = 1 and q = 1. So x = (cos 2t + cos 2.191t)/2 and y = (cos 2t − cos 2.191t)/2. As products:

$$\begin{aligned}x&=\cos(0.0954t)\cos(2.095t)\\[4pt]y&=\sin(0.0954t)\sin(2.095t)\end{aligned}$$

Each swings with the quick pace, and its size goes up and down slowly. x has died down where 0.0954t = π/2: after **16.5 seconds**. Then the first child hangs still and the other one swings at full height, without having done anything. After another 16.5 seconds it is the other way round.

{% include figure.html name="jn-swings" caption="The two swings, one below the other. What the first one loses the second one gets, and then it comes back." %}

(c) **Both together** (q = 0) or **exactly against each other** (p = 0). Then only one of the two pure motions is there, and it stays. Two children who swing side by side can go on for as long as they like.

(d) p″ = x″ + y″ = −4x − 6.25y, and that cannot be written with p alone. The two are not mirror images any more. So one takes the **eigenvectors of the matrix**

$$\begin{pmatrix}4.4&-0.4\\-0.4&6.65\end{pmatrix}$$

It has the eigenvalues 4.33 and 6.72. The first one belongs to a motion in which the second swing goes along with only 0.17 of the first. If the first is let go from 1, the second never gets above **0.34**, and with that about a sixth of the energy. *Two things hand over everything only if their own paces agree.* This is why a wine glass answers only to its own tone.

**Check.** At t = 16.46: 0.0954 · 16.46 = 1.570 = π/2 ✓. In (d): 4.33 + 6.72 = 11.05 = 4.4 + 6.65 ✓.

**Answer:** (a) p″ = −4p, q″ = −4.8q. (b) They hand the motion over; 16.5 s. (c) Together or against each other. (d) Eigenvectors; at most 0.34.

</details>

**17.** *Muddy water.* Where a river runs into the sea, the salt makes the fine mud sticky. Whenever two grains meet they may stick, and two have become one. In a glass somebody counts the free grains in a small drop: at first 800, after 10 minutes 400, after 20 minutes 267, after 30 minutes 200.

- (a) A colleague says after the first two counts: "Half-life ten minutes. In an hour there are 800/64, about 12." What do the other counts say?
- (b) Find the law. How many are there after an hour?
- (c) How long do the second and the third halving take?
- (d) What if the water had been twice as muddy at the start?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Whenever two of them meet": the law of meetings, but within one kind. A grain disappears in proportion to N · N. And before you believe a law, draw what should be a straight line according to it.

(a) With a fixed half-life it would be 200 after 20 minutes and 100 after 30. Counted were 267 and 200. **Two points fit nearly every law**, because most laws have two numbers that one can still choose, here the start and the rate. Only the third point can contradict.

(b) N′ = −kN². Separate: 1/N rises evenly. The counts give 1/800, 1/400, 3/800, 1/200, that is 1, 2, 3 and 4 times 1/800, **a perfect line**. So

$$\frac1N=\frac{1}{800}\Bigl(1+\frac{t}{10}\Bigr),\qquad N=\frac{8{,}000}{10+t}$$

After an hour 8,000/70 = **114**, nine times as many as the colleague says.

(c) From 400 to 200 it takes from 10 to 30: **20 minutes**. From 200 to 100 from 30 to 70: **40 minutes**. *Each halving takes twice as long as the one before, because the grains find each other less and less often.* The last bit of mud stays in the water for days.

(d) From 1,600: 1/N = 1/1,600 + t/8,000, so N = 8,000/(5 + t). The first halving takes only **5 minutes**. After an hour there are 123 against 114. *The start is forgotten.* After a long time N is about 8,000/t, whatever it was at first. Muddier water is clear nearly as soon.

*How to notice:* if things disappear by themselves, the half-life is fixed. If they need each other in order to disappear, it grows. This is true for bubbles in foam that run together, for atoms that find each other to form molecules, and for the shy guests at a party.

**Check.** N′ = −8,000/(10 + t)² = −N²/8,000 ✓.

**Answer:** (a) They contradict it. (b) N = 8,000/(10 + t); 114. (c) 20 and 40 minutes. (d) 5 minutes; 123.

</details>

**18.** *The shelf that sags.* A board under an even load bends so that the *fourth* derivative of its shape is the same everywhere: $$y''''=w$$ (y is measured downwards, and w stands for load and stiffness). A board of 80 cm full of books lies loose on two supports at its ends and sags by 3 mm in the middle.

- (a) At a loose support y = 0 and y″ = 0. Find the shape for the length L.
- (b) How much does a board of 120 cm sag, of the same kind and with the same books per metre?
- (c) Now the long board is let into the wall on both sides, so that it cannot tilt there: y = 0 and y′ = 0. How much does it sag?
- (d) How much thicker must a loose board of 120 cm be to sag by only 3 mm? A board that is twice as thick is eight times as stiff.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The equation is the easiest in the world: integrate four times. What is unusual are the conditions. Two hold at one end and two at the other, so there is no walking from a start. You write down the general solution and let **the ends choose**.

(a) y = wx⁴/24 + ax³ + bx² + cx + d. At x = 0: y = 0 and y″ = 0 give d = 0 and b = 0. At x = L: y″ = wL²/2 + 6aL = 0 gives a = −wL/12, and y = 0 gives c = wL³/24. So

$$y=\frac{w}{24}\,(x^4-2Lx^3+L^3x)$$

In the middle this is $$\dfrac{5\,wL^4}{384}$$.

(b) The fourth power of the length: 1.5⁴ = 5.06. **15 mm** instead of 3. Half as long again, five times the sag. *This is why shelves that look the same behave so differently.*

(c) Now y = 0 and y′ = 0 at both ends. x and L − x have to be in it twice each: $$y=\dfrac{w}{24}\,x^2(L-x)^2$$. Its fourth derivative is w ✓. In the middle this is $$\dfrac{wL^4}{384}$$, **a fifth: 3 mm**. The same board, the same books, the same equation. Only what holds at the ends is different, and that is worth as much as a third of the length.

(d) It must become 5.06 times as stiff: the cube root of 5.06 is **1.72**. A board of 19 mm becomes one of 33 mm. Or one puts a third support in the middle, and that costs less.

**What the model leaves out.** Wood gives way under a load that lies on it for years, a little more each year. The sag of the first day is not the last.

**Check.** At L = 80: (c) and (b) together say that a board of 120 cm let into the wall sags like a loose one of 80 cm: 5.06/5 = 1.01 ✓.

**Answer:** (a) As shown. (b) 15 mm. (c) 3 mm. (d) 1.72 times.

</details>

**19.** *Two armies.* In a computer game two armies of archers shoot at each other. Everybody can reach everybody. Each living archer puts a tenth of an enemy out of action in every second:

$$x'=-0.1\,y,\qquad y'=-0.1\,x$$

- (a) Ten stand against eight. Who wins, and how many are left?
- (b) How long does it take?
- (c) The eight are lured into two groups of four and beaten one after the other. How many of the ten are left now?
- (d) The eight get better bows and each does twice as much harm. Who wins now? What would it have taken in numbers to do the same?
- (e) The fight takes place in a narrow gate, with swords, and only one can stand against one. What is kept now?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Who wins, and how many are left" does not ask when. Divide one law by the other, the time falls out, and what is left can be separated: a **kept quantity**.

(a) dy/dx = x/y, so y dy = x dx, and **x² − y² stays the same**. 100 − 64 = 36. The ten win, and √36 = **6 are left**. They have lost four, the others eight.

(b) x + y fades with $$e^{-0.1t}$$, x − y grows with $$e^{0.1t}$$ (these are the two eigenvectors). At the end both are 6: $$18\,e^{-0.1t}=6$$ gives t = 10 ln 3 = **11 seconds**.

(c) First 100 − 16 = 84, then 84 − 16 = 68: √68 = **8.2 are left** instead of 6. *Numbers count by their square. Whoever divides the opponent gives them 4² + 4² = 32 instead of 8² = 64.*

(d) Now x′ = −0.2y and y′ = −0.1x, and what stays is x² − 2y² = 100 − 128 = −28. **The eight win**, with √(28/2) = 3.7 left. By numbers alone the same would have been reached with 8 · √2 = 11.3 archers. *Twice as good is worth only 1.4 times as many.*

(e) If one always fights one, each loses the same number a second, whoever stands behind. Then **x − y stays the same**: ten against eight leaves 2, and dividing brings nothing. This is why a small group looks for a gate and a large one for an open field.

In 1916, in the first world war, the engineer Frederick Lanchester published this calculation. For real battles it is far too simple. In games it is still used today.

**What the model leaves out.** With eighteen archers chance plays a large part, and "6 left" is only the mean course. And nobody runs away.

**Check.** x² − y² = (x + y)(x − y) = 18 · 2 = 36 ✓.

**Answer:** (a) The ten; 6. (b) 11 s. (c) 8.2. (d) The eight, 3.7 left; 11.3 archers. (e) x − y is kept.

</details>

**20.** *Hail.* A hailstone falls, and the air brakes with v². The heavier the stone, the less it is braked. For a ball of ice with the diameter d

$$v'=g-\frac{g\,v^2}{V^2},\qquad V^2=2g\cdot1{,}000\,d$$

- (a) How fast do stones of 1 cm and 5 cm fall in the end?
- (b) How far must a stone fall until this is practically so, say until v² has reached 95 per cent of its end value? Do not solve for t. Take v² as the unknown and the height it has fallen as the clock.
- (c) A stone of 5 cm falls out of a window 10 m up. How fast does it arrive? How fast would it be without air?
- (d) How many times as much energy does a stone of 5 cm bring to a roof as one of 1 cm? One of 5 cm weighs 59 g.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The equation in v and t can be solved, but with a function that nobody remembers (tanh), and the question is about metres. With u = v² and the clock h it becomes the simplest follower there is. *Before you look for a better method, look for a better unknown.*

(a) At the end v = V. For 1 cm: √(2 · 9.81 · 10) = **14 m/s**, 50 km/h. For 5 cm: √(2 · 9.81 · 50) = **31 m/s**, 113 km/h.

(b) u′ over the height is d(v²)/dh = 2v · dv/dh = 2 · dv/dt. So

$$\frac{du}{dh}=2g-\frac{2g}{V^2}\,u=2g-\frac{u}{1{,}000\,d}$$

**A follower with the "clock" of 1,000 diameters.** The small stone needs 10 m, the large one 50 m. After three such lengths, 30 m and 150 m, u is at 95 per cent and v at 97 per cent. A cloud hangs a kilometre and more up. *Where the stone began does not matter, only how large it is.*

(c) $$u=V^2\,(1-e^{-10/50})$$ = 981 · 0.181 = 178, so v = **13 m/s**. Without air √(2 · 9.81 · 10) = **14 m/s**. For the first 10 m the air hardly matters to a large stone.

(d) The weight goes with d³, V² with d: together **d⁴, 625 times**. ½ · 0.059 · 981 = **29 joules**, against 0.046 for the small one. That is a brick that falls from one metre up. *Five times the size is not five times the damage.*

**Check.** For a small h (c) must give 2gh: $$V^2\cdot\tfrac{h}{1{,}000d}=2gh$$ ✓.

**Answer:** (a) 14 and 31 m/s. (b) About three times 1,000 diameters: 30 m and 150 m. (c) 13 m/s; 14 m/s. (d) 625 times.

</details>

**21.** *The salt of the sea.* In 1899 the geologist John Joly had an idea for the age of the Earth. Rivers carry salt into the sea, only water evaporates again, and so the sea becomes saltier. Divide what is in it by what comes in every year. The sea weighs 1.4 · 10²¹ kg, and the rivers bring 3.7 · 10¹⁶ kg of water a year. In milligrams per kilogram:

| | sea | rivers |
|---|---|---|
| sodium | 10,800 | 6 |
| potassium | 400 | 1.3 |
| calcium | 410 | 14 |

- (a) Which "age" does sodium give? Which equation has Joly assumed?
- (b) Do the same with potassium and calcium. What is wrong?
- (c) Write the budget with a way out in proportion to what is there. What have you really calculated?
- (d) The Earth is 4.5 billion years old. What can one say about the salt of the sea? How would one test it?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A stock divided by a stream is a time. The question is *which* time, and this depends on whether there is a second stream. It is a problem of setting up, not of solving.

(a) The rivers bring as much water as the sea holds in 1.4 · 10²¹/3.7 · 10¹⁶ = 37,800 years. Times 10,800/6 = 1,800: **68 million years**. Joly got something over 80 million, with the figures of his time. He assumed y′ = a: a constant stream in, nothing out, nothing at the start.

(b) *Potassium:* 37,800 · 400/1.3 = **12 million years**. *Calcium:* 37,800 · 410/14 = **1.1 million years**. The sea has only one age. **Three answers to one question mean that something else has been measured.** (Whoever uses only sodium never finds out. The test costs two more divisions.)

(c) y′ = a − ky. If there is a way out, everything settles at y = a/k, and stock divided by stream gives **1/k, the mean stay**. An atom of calcium stays in the sea for about a million years on the average before it sinks to the bottom, for example as a shell. An atom of sodium stays for 68 million years. For an *age* k would have to be zero.

(d) With 4.5 billion years behind it, even the slowest clock has run down more than 60 times. So **the sea has long been at rest**: as much salt goes out as comes in, into the ground, into the spray, into salt deposits. A test: old salt water that is locked up in rocks must have been *about equally* salty. If Joly had been right, it would have to be the less salty the older it is.

*One clock that has stopped at its resting height does not say for how long it has been standing there.* This is the same trap as with the empty jar in Problem 8.

**Check.** The clocks are ordered as one would expect: calcium is used by everything that builds a shell, and sodium by hardly anybody ✓.

**Answer:** (a) 68 million years; y′ = a. (b) 12 and 1.1 million; they contradict each other. (c) The mean stay. (d) It is at rest; old salt water should be equally salty.

</details>

**22.** *The tunnel through the Earth.* Inside a ball of even density gravity goes with the distance from the centre: g · r/R, with g = 9.81 m/s² and R = 6,371 km. Somebody imagines a straight tunnel, without air, and lets a capsule fall into it.

- (a) The tunnel goes through the centre. How long does it take to the other side? How fast is the capsule in the middle?
- (b) A straight tunnel joins two towns that are 500 km apart (measured along the tunnel). How long does it take here? How deep is the tunnel in the middle, and how fast is the capsule there?
- (c) In truth the core of the Earth is much denser, and gravity stays nearly the same down to half the depth. Calculate (a) with a constant g all the way to the centre.
- (d) Why does the time in (a) and (b) not depend on the length?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Pulled back in proportion to the distance" is a swing, even if nothing swings on a rope. Read off the pace, and all times follow from it.

(a) x″ = −(g/R)x, the pace is √(9.81/6,371,000) = 0.001241 per second. The way across is half a swing: π/0.001241 = 2,532 s = **42 minutes**. In the middle the speed is 0.001241 · 6,371,000 = **7,900 m/s**.

(b) At a point of the tunnel that is x from its middle, gravity is g · r/R and points to the centre. Along the tunnel only the share x/r of it works. Together g · x/R: **the r falls out**. The same equation, the same pace, **42 minutes again**. The depth in the middle: √(6,371² − 250²) = 6,366.1, so **4.9 km**. The speed is 0.001241 · 250,000 = **310 m/s**. A trip of 500 km without fuel.

(c) With a constant g the capsule falls 6,371 km in √(2R/g) = 1,140 s = 19 minutes, and it takes as long to climb: **38 minutes**. With the real layers of the Earth Alexander Klotz found 38 minutes in 2015 too. *The simple law that is wrong at the centre comes nearer than the simple law that is right for an even ball.* The capsule spends most of the time in the outer half, and passes the centre so quickly that it hardly matters what holds there.

(d) Twice the way, but twice the pull at every point that corresponds to it. A swing with a pull in proportion to the distance does not know how large it is. *This is exactly the property that makes clocks possible, and (c) shows that it is lost as soon as the law is another one:* in the real Earth a short tunnel needs 42 minutes and the longest one 38.

**What the model leaves out.** Heat of more than 5,000 degrees, the turning Earth (which pushes the capsule against the wall), and the friction.

**Check.** A satellite just above the ground needs 2π√(R/g) = 84 minutes for a whole round, twice 42 ✓. Seen from the side, it is the same swing.

**Answer:** (a) 42 minutes; 7,900 m/s. (b) 42 minutes; 4.9 km; 310 m/s. (c) 38 minutes. (d) The pull grows with the way.

</details>

**23.** *Four pages from an exercise book.* Each page has a mistake in the thinking, not in the arithmetic. Find it and put it right.

- (a) "$$y'=y^2,\ y(0)=1$$. Separated: $$y=\dfrac{1}{1-t}$$. So $$y(3)=-\tfrac12$$."
- (b) "$$y''+2y'+y=e^{-t}$$. I try $$y=Ae^{-t}$$. This gives $$A-2A+A=1$$, so 0 = 1. So the equation has no solution."
- (c) "$$y'=-y^2$$ has the solutions $$\dfrac{1}{t+1}$$ and $$\dfrac{1}{t+2}$$. The equation is homogeneous, so the sum is a solution too."
- (d) "$$y'=-50\,(y-1),\ y(0)=0$$. By steps with h = 0.1 I get 0, 5, −15, 65, −255. So the solution explodes."

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Each of them did what one does on most days. Ask each time: *what must be true so that I may do this?*

(a) **The path ends at t = 1.** There y becomes infinitely large. The formula has a second branch for t > 1, but it has nothing to do with the start at 0. One cannot walk through infinity. The start y(0) = 1 has *no* value at t = 3. *How to notice:* y² is never negative, so y can only rise. From 1 it cannot get to −½.

(b) The attempt failed, not the equation. $$e^{-t}$$ is already an own motion, because r = −1 is a root, and even a double one. So the push is **in step twice**, and the guess needs t²: $$y=At^2e^{-t}$$. Put in, only 2A = 1 is left: $$y=\tfrac12t^2e^{-t}$$. *How to notice:* 0 = 1 after a guess always means "wrong guess". Every linear equation of this kind has a solution.

(c) **Adding is allowed only for linear equations**, and y² is not linear. The word "homogeneous" is not enough. At t = 0 the sum is 1.5 and its slope −1 − 0.25 = −1.25, but −1.5² = −2.25. *How to notice:* put in twice a solution. In a linear law without a push it must work too.

(d) **The steps explode, not the solution.** This is $$1-e^{-50t}$$, and after a tenth of a second it is practically at 1. In each step the gap to 1 is multiplied by 1 − 50 · 0.1 = −4. For the gap to become smaller h must be below 2/50 = 0.04, and for it to do so without changing sides, below 0.02. Or one asks at the *end* of the step: the gap is then divided by 1 + 5 = 6. *How to notice:* halve the step. A true explosion stays, a false one changes completely.

What the four have in common: the calculation was done correctly, and nobody has put the result back into the equation or looked at its sign. **The last of the four moves is not a decoration.**

**Check.** (b) $$y=\tfrac12t^2e^{-t}$$: with $$y=ue^{-t}$$ the left side is $$u''e^{-t}$$, and u″ = 1 ✓.

**Answer:** (a) The solution ends at t = 1. (b) $$\tfrac12t^2e^{-t}$$. (c) Not linear. (d) h must be below 0.04.

</details>

**24.** *The ruler that clicks.* A thin steel ruler is pressed together a little at both ends, and it bends out to one side. If you push it through the middle, it clicks over to the other side. Light switches and the lids of jam jars work like this. A simple law for the middle of the ruler:

$$x''+0.2x'-x+x^3=0$$

- (a) Find the rests and put each one under the glass.
- (b) Which height always falls? Draw the landscape.
- (c) The ruler rests at −1 and gets a flick with the speed v. How large must v be at least so that it clicks over, if there were no friction?
- (d) With friction one needs more. Estimate the loss on the way to the middle with the speeds that one would have without friction. (The true value, found by steps, is 0.834.)
- (e) With v = 1.0 it clicks over. With v = 1.6 it ends up at −1 again. How can that be? What does it mean for somebody who builds a switch?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** x³ makes it nonlinear. That alone does not forbid a formula (Problems 8, 13 and 17 had one), but here none of the methods in the list fits. Everything that is asked can be had without one: rests, glass, height, and at the end a few steps. This is the whole second half of the stage in one problem.

(a) x′ = 0 and x³ = x: **−1, 0 and 1**. Near ±1 the law for the small distance u is u″ + 0.2u′ + 2u = 0, because −1 + 3x² = 2. Its roots are −0.1 ± 1.41i: **spirals inwards**, a round lasts 4.5, and each swing has 0.64 of the one before. Near 0 it is u″ + 0.2u′ − u = 0 with the roots 0.90 and −1.10: **a saddle**. The straight ruler is a rest, but nobody has ever seen it.

(b) $$E=\dfrac{v^2}{2}-\dfrac{x^2}{2}+\dfrac{x^4}{4}$$. Its rate is v(v′ − x + x³) = **−0.2v²**, never positive. The landscape has two valleys at ±1 with the depth −¼ and a hill between them with the height 0.

(c) The flick must reach the top of the hill: v²/2 − ¼ = 0, so v = √0.5 = **0.71**.

(d) On the border E is about 0 all the way, so $$v=\sqrt{x^2-\tfrac{x^4}{2}}$$. The loss is the friction times the way:

$$\begin{aligned}0.2\int_{-1}^0\lvert x\rvert\sqrt{1-\tfrac{x^2}{2}}\,dx&=0.2\cdot\tfrac23\,\bigl(1-0.5^{3/2}\bigr)\\[4pt]&=0.086\end{aligned}$$

So v²/2 = 0.25 + 0.086 and v = **0.82**. The true value is a little higher, because the ruler really has more speed at the start than on the border without friction, and loses more. *With one integral one is within 2 per cent of a value for which there is no formula.*

(e) With 1.6 it clicks over, still has enough to come back over the hill, and stays in the old valley. From about 1.36 to 1.99 it comes back, from there to about 2.7 it goes over again, and so on in stripes. **A stronger flick is not a surer flick.** Whoever builds a switch gives it more friction, or a stop behind the second rest, or lets the finger push slowly instead of flicking.

{% include figure.html name="jn-ruler" caption="Three flicks from the rest at −1: too weak, right, and too strong. Across: the place. Upwards: the speed. The strong one goes round both rests and ends where it began." %}

And one may say something about prediction: near the border between two stripes the smallest difference in the flick decides on which side the ruler ends. There is nothing random in the law, and still one cannot say. *How much more of this there is in only three lines is shown by the paper lab of this stage.*

**Check.** At the rest −1 the height is ½ · 0 − ½ + ¼ = −¼ ✓. 0.82²/2 = 0.336 = 0.25 + 0.086 ✓.

**Answer:** (a) −1 and 1 spirals inwards, 0 a saddle. (b) v²/2 − x²/2 + x⁴/4. (c) 0.71. (d) About 0.82. (e) It comes back over the hill; more force is not surer.

</details>

## After the twenty-four

Look at the list in "How to work" again and count. Eight times no solution was needed at all: for the milk, the toast, the squirrels, the armies, the salt of the sea, the shape of the water clock, most of the ruler, and in 1 (e). A total, a rest, a kept quantity or the direction of an arrow was enough. Four times everything became easy after a change of the unknown or of the clock: for the boat, the hail, the swings and the level in the jar. And once, for the launch, there was no formula, and four lines of steps gave the answer.

Then look at what went wrong for you, and sort it.

- **You began to solve before you knew what was asked.** "In all", "in the end", "who wins" and "how far" are not "when". (Problems 2, 7, 13, 15, 19 and 20.)
- **Your formula outlived its law.** The jar fills itself again, the chain creeps back onto the table, y(3) is negative. After every solution ask until when it holds. (Problems 4, 8, 13 and 23.)
- **You trusted a law that had been tested in one place.** Two points fit nearly every kind of law, and a rising line from 0 crosses a parabola from 0 once. Ask for a third point, as far away as you can get it. (Problems 11, 17 and 21.)
- **You took today for the end.** The reds increase and are lost, and the smell in the hall rises after the pan is off. Ask on which side of the watershed you are, and which clock is the slowest. (Problems 5, 7, 10 and 12.)
- **You asked for the size and needed something else.** The wheel hardly moves, and that is the danger. The smoke alarm asks for the peak, the lungs ask for the total. (Problems 6 and 15.)
- **You believed the steps.** Halve them and look again. (Problems 9 and 23.)

One thing runs through all of it. *An equation says what happens next. What you want to know is nearly always something else, and there is often a short way to it that does not lead through the solution.* In the lab you meet three papers that went such ways: one about an epidemic that ends although there are still people it could infect, one about three short equations that nobody can predict, and one about a computer that learns by letting an equation run.
