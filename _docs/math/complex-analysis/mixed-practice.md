---
title: "Stage 18 Mixed Practice"
description: "Twenty-four problems from the whole stage on complex analysis, in no order and without labels, each with a complete solution. A bucket of oily rags that sets itself on fire, a lawn mower on a cord, a diver under the waves, a printed table with one wrong number, a ferry whose autopilot goes mad after nineteen seconds, a hidden cable in a pillar, a ditch on a map that nobody dug, a pedal that makes a guitar swoosh and a row of a hundred coin tosses. Nobody says which theorem to take. You practise the question that comes first: where are the nails?"
kind: practice
level: Beginner
time: 5 h
math: true
prereqs:
  - /math/complex-analysis/real-integrals-by-residues/
next:
  - /math/complex-analysis/paper-lab/
---

A lesson on residues has residue problems, and its title gives the method away. Outside, a cord gets twisted, a map shows a ditch that is not there, or a bucket of rags begins to smoke. Nobody says "a function with a slope". Choosing is a skill of its own, and one learns it only where nobody has chosen before.

This page has twenty-four problems from all eight lessons, in no order.

## How to work

The four moves stay the same, in writing:

1. **Asked.** A number, a place, a count, or a yes or no?
2. **Plan.** Draw the plane first. Put a dot where the function is infinite and a ring where it is zero. Draw the road. Then go down this list:
   - **Has it a slope at all?** A bar, a size or a real part in the formula means no, or only half.
   - **Something comes home.** Then only what is inside counts: tags, turns or an area.
   - **How many?** Count the turns of the arrow. That gives zeros minus nails.
   - **Is one part much larger than the rest?** Put the rest on a leash.
   - **How far does a list reach?** To the nearest nail, and it may well stand off the real line.
   - **The rim is known, the inside is asked.** A mean, with fair weights.
   - **Corners, bends, rings.** Look for a map that makes them straight. The heat, the current and the water do not notice.
   - **A real integral that resists.** Turn it into a ring, put a lid on it, or cut a slice of the cake.
3. **Work.** Say before you calculate roughly what should come out, with its sign.
4. **Close.** Test a case that you know. Then ask: *was the lid really free, did a seam cross the road, and did the road touch a nail?*

Every solution opens with a line called **Recognise it**. It says what in the wording gives the method away. Read it even where you were right.

Do them in two sittings of twelve.

## Problems 1 to 12

**1.** *The shortest way.* For each of these there is a way that needs hardly any work. Say which, and give the result. All rings are walked once, to the left.

- (a) $$\oint \bar z\,dz$$ round the ring of radius 3.
- (b) $$\oint e^{z^2}\,dz$$ round the ring of radius 5.
- (c) A round metal plate is held at 80 degrees along one half of its rim and at 20 along the other. How warm is it in the middle?
- (d) How far does the list of 1/(1 + z²) reach if it is written in powers of z − 2?
- (e) $$\int 3z^2\,dz$$ from 0 to 1 + i, along the curve of a spoon that lies there by chance.
- (f) The tag of $$e^{z}/z^4$$ at 0.
- (g) Is x² + y² the real part of a function with a slope?
- (h) How many zeros has $$z^7 + 10z + 1$$ in the ring of radius 1?
- (i) $$\int_{-\infty}^{\infty}\frac{\cos 2x}{x^2+9}\,dx$$

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** In none of them do you have to cut a road into steps. Ask what the question touches: an area, two ends, one nail or a distance.

(a) The bar measures the area: 2i times the area, 2i · 9π = **18πi** (lesson 18.3).

(b) $$e^{z^2}$$ has a slope everywhere and no nail: **0** (lesson 18.4).

(c) The middle is the plain mean of the rim: **50 degrees** (lesson 18.5).

(d) To the nearest nail. The nails are i and −i, and both have the distance √(4 + 1) = **√5** from 2 (lesson 18.6).

(e) Only the two ends count: (1 + i)³ − 0 = 1 + 3i − 3 − i = **−2 + 2i** (lesson 18.3).

(f) Write the list. The number in front of 1/z is the one that stood in front of z³ in $$e^z$$: 1/3! = **1/6** (lesson 18.7).

(g) Then it would obey Laplace's equation. But 2 + 2 = 4, not 0. **No** (lesson 18.2).

(h) On the ring 10z has the size 10, and the rest at most 1 + 1 = 2. The leash is short enough, and 10z has **one** zero in there (lesson 18.7).

(i) Take $$e^{2iz}$$ instead of the cosine, and the lid above. The nail 3i has the tag $$e^{-6}/(6i)$$, times 2πi: $$\tfrac{\pi}{3}e^{-6}$$ = **0.0026** (lesson 18.8).

**Check.** (h) from the other side: near 0 the zero must be at about −1/10, for there z⁷ is nothing ✓. (i) Without the wave it would be π/3 = 1.05. A wave of the length 3.1 fits several times under a hill that is 6 wide, so nearly everything cancels ✓.

**Answer:** (a) 18πi. (b) 0. (c) 50. (d) √5. (e) −2 + 2i. (f) 1/6. (g) No. (h) One. (i) π e⁻⁶/3 = 0.0026.

</details>

**2.** *Six rings of arrows.* Somebody walks once round the ring of radius 1, stops at twelve places and draws the value of a function there as an arrow. Six such pictures:

{% include figure.html name="cx-rings" caption="Six walks round the ring. Each arrow begins at the place where it was read. In each picture the longest arrow has the same length." %}

These are the functions, in another order:

- A: z + 2
- B: z²
- C: 1/z
- D: $$\bar z$$
- E: $$\dfrac{z-0.3}{z+0.3}$$
- F: 1/z²
- G: z + ½

Questions:

- (a) Seven functions and six pictures. Which picture belongs to which function?
- (b) How often does the arrow turn in each, and in which direction?
- (c) Two functions share a picture. How could the walker find out which of the two it is?
- (d) In two of the pictures the arrow does not turn at all. In one of them there is nothing inside, and in the other there is a lot. How do you tell?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Walks once round" and "arrow": count the turns. They are the number of zeros minus the number of nails inside (lesson 18.7).

(a), (b) Begin in the east, at z = 1, and go to the left.

| picture | function | turns |
| --- | --- | --- |
| 1 | G | 1 to the left |
| 2 | F | 2 to the right |
| 3 | A | none |
| 4 | B | 2 to the left |
| 5 | C and D | 1 to the right |
| 6 | E | none |

G has its zero −½ inside, B a double zero, C one nail and F a double one.

(c) On the ring of radius 1, z times $$\bar z$$ is 1. So 1/z and $$\bar z$$ *are* the same there, arrow for arrow. **Walk a smaller ring.** With the radius ½ the arrows of 1/z are twice as long, and those of $$\bar z$$ half as long. A second way: only one of the two has a slope. Go one small step to the east and one to the north, and compare (lesson 18.1).

(d) The turns say only that zeros and nails are equal in number. A has its zero at −2, outside, and no nail: 0 − 0. E has a zero at 0.3 and a nail at −0.3: 1 − 1. The lengths do not give it away either: picture 6 with every arrow mirrored, up for down, belongs to (1 − 0.3z)/(1 + 0.3z), which has nothing inside. But a **loop** does. If there is no nail inside, the loop brings 0 (lesson 18.4). On this ring the loop is 2πi times the mean of z · f(z), so turn each arrow on by the angle of its place, and take the mean of the twelve. For picture 3 the mean of z² + 2z is 0. (A single 0 proves little, as Problem 13 will show, but the means with z², z³ and so on are 0 as well.) For picture 6 it is −0.6, the tag of E at −0.3. So there is a nail, and because the count is 0, there is also a zero. If you may walk into the ring, it is quicker: without a nail the arrow in the middle is the mean of the twelve. In picture 3 it is, both are 2. *A count of 0 means balance, not emptiness.*

**Check.** The mean of the twelve arrows of E is not its value in the middle. There (0 − 0.3)/(0 + 0.3) = −1, an arrow to the west, and all twelve point to the east. That is only possible with a nail inside ✓.

**Answer:** (a) 1 G, 2 F, 3 A, 4 B, 5 C and D, 6 E. (b) +1, −2, 0, +2, −1, 0. (c) On a ring of another size. (d) By a loop, the mean of z · f(z), which is 0 for A and −0.6 for E, or by the value in the middle: zeros minus nails is 0 in both.

</details>

**3.** *The painter's rags.* Oil for wood gets hard because it takes up oxygen, and that makes heat. In a floor it does not matter. But if rags with oil are pressed into a bucket, the heat stays, and the warmer they are, the faster it goes. Painters lose their workshops to this. A simple rule for the temperature is

$$\begin{aligned} T\,u' &= 1 + u^3,\qquad u(0)=0 \\[4pt] T &= 2.5\ \text{hours} \end{aligned}$$

One unit of u is 40 degrees above the 20 degrees of the workshop.

- (a) Turn it round: how long does it take until u is infinite? Write the time as an integral.
- (b) Calculate it with a slice of the cake.
- (c) One can also find the time to u = 1 with partial fractions (lesson 5.11): T · 0.8356. When are the rags at 60 degrees, and how long is it from there to the fire?
- (d) How much time is left when they have 140 degrees, u = 3? You may leave out the 1.
- (e) Replace the 3 by a large number n. What does the time become, and what does it say?
- (f) What is wrong with "infinite", and what does the calculation say to the painter?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The clock is the unknown, so divide. An integral from 0 to ∞ over a function of u³ has no mirror, but it is the same again after a third of a turn: a slice (lesson 18.8).

(a) dt = T du/(1 + u³), so the time is $$T\int_0^\infty \frac{du}{1+u^3}$$.

(b) Call the integral J. Go out along the real line, along a large arc of 120 degrees, and back along the ray $$z = ue^{2\pi i/3}$$. There z³ = u³, so the way back is $$-e^{2\pi i/3}J$$. The arc is free, because the function falls like 1/R³ and the arc is only about 2R long. Inside the slice is one nail, $$p = e^{i\pi/3}$$. Top over slope: the tag is 1/(3p²) = p/(3p³) = −p/3. So

$$\begin{aligned} J\,(1-p^2) &= -\frac{2\pi i\,p}{3} \\[8pt] J &= \frac{2\pi i}{3\,(p-1/p)} = \frac{2\pi i}{3\cdot 2i\sin 60^\circ} \\[8pt] &= \frac{2\pi}{3\sqrt3} = 1.2092 \end{aligned}$$

The time is 2.5 · 1.2092 = **3.02 hours**.

(c) 2.5 · 0.8356 = **2.09 hours** to 60 degrees. The rest is 2.5 · 0.3736 = 0.93 hours, **56 minutes**. For two hours hardly anything seems to happen.

(d) $$\int_3^\infty du/u^3 = 1/18$$ = 0.0556, times 2.5 hours: **8 minutes**.

{% include figure.html name="cx-rags" caption="The temperature of the rags. The dot marks 60 degrees." %}

(e) The same slice with the angle 2π/n gives $$\frac{\pi/n}{\sin(\pi/n)}$$, and for large n this goes to **1**. The time to u = 1 is then nearly the whole time, and the rest takes hardly any. *The higher the power, the later the warning.*

(f) No rag gets infinitely hot. The rule ends where the rags burn, or where the oxygen is used up. But the *time* is nearly right, because the last part takes hardly any: whether the end is at u = 5 or at infinity makes a difference of 3 minutes. **To the painter it says: do not feel the bucket.** After an hour it is hardly warm, and that means nothing. Hang the rags out one by one, so that the heat gets away, or put them under water.

**Check.** The time to u = 1 alone must lie between T/2 and T, because 1 + u³ lies between 1 and 2: 2.09 hours ✓. And (d) with the 1 kept is 8.2 minutes ✓.

**Answer:** (a) T times the integral of 1/(1 + u³). (b) 2π/(3√3) = 1.209, so 3.02 h. (c) After 2.09 h, then 56 minutes. (d) 8 minutes. (e) It goes to T. (f) The rule ends at the fire; the time is good, and a warm hand is no alarm.

</details>

**4.** *The mower on a cord.* Gil mows with an electric mower. The cord lies behind it in the grass, and its other end is in a socket at the house. After an hour the cord is twisted like a corkscrew and jumps up in loops. Gil thinks: "I walked round the meadow and not round the cord. Why does it twist?"

{% include figure.html name="cx-mower" caption="Four ways to mow. A: a lap. B: an eight. C: a lap with a small loop inside. D: a clover leaf. The small arrows show the direction." %}

- (a) Write the way as z(t). Which arrow tells in which direction the mower looks? Which number tells how often the cord is twisted after a closed way?
- (b) Find this number for the four ways A to D. *Hint: count how often the mower looks to the east.*
- (c) Another meadow is mown along $$z(t) = e^{it} + a\,e^{2it}$$. For which a > 0 is the cord twisted once in each round, and for which twice? What happens in between?
- (d) Gil has done 40 laps like A. What can be done without pulling out the plug?
- (e) In the middle of the left half of B stands a tree. What does the cord do now?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Something comes home, and a number of turns is asked. But it is not the way that has to be counted. It is the arrow of the *speed*.

(a) The mower always looks in the direction of **z′(t)**. The cord hangs on it and turns with it. After a closed way z′ is back in its direction, and the number of its turns round 0 is the number of twists.

(b) Each time the arrow comes through the east from below, it counts +1. Each time it comes through from above, it counts −1.

- A: **1.** The mower turns to the left all the way.
- B: **0.** One half turns to the left, the other to the right.
- C: **2.** The loop is a whole turn of its own, to the same side.
- D: **2.** Each leaf turns the mower by two thirds of a turn, 240 degrees.

(c) $$z' = ie^{it}\left(1 + 2a\,e^{it}\right)$$. A product: the turns add. The first factor turns once. The second is an arrow 1 with a leash of the length 2a. For 2a < 1 it never gets round 0, for 2a > 1 it goes round once. So **once for a < ½, twice for a > ½**. For a = ½ the arrow goes *through* 0. The mower stands still for a moment and turns round on the spot: the way has a tip. *Between two whole numbers there is no way but through zero* (lesson 18.7).

(d) **40 laps in the other direction**, or mow the rest so that it takes back: laps to the right. From the start, eights would never have twisted it. Mowing to and fro with a turn to the left and a turn to the right by turns does the same.

(e) Twist and *winding* are two numbers. The cord still has no twist, for z′ knows nothing of the tree. But the way itself goes round the tree once in each eight, and **the cord is wound round the trunk once each time**. The first number is the turns of z′, the second the turns of z − (tree).

**Check.** Take D as $$z = e^{2it} + 1.2\,e^{-it}$$. Then $$z' = ie^{2it}\left(2 - 1.2\,e^{-3it}\right)$$. The second factor cannot get round 0, so there are 2 turns ✓.

**Answer:** (a) z′, and its turns round 0. (b) 1, 0, 2, 2. (c) Once for a < ½, twice for a > ½, with a tip at ½. (d) 40 laps the other way; eights from the start. (e) No twist, but it winds round the tree once in each eight.

</details>

**5.** *What the diver feels.* Nils dives for old bottles, 10 metres deep. Above there is a swell from a far storm: a wave comes every 8 seconds, and the water rises 1 metre above its mean level and sinks 1 metre below it. On top of it the wind of the day has put short waves, one every 3 seconds. With z = x + iy, y = 0 at the surface and y negative below, the water of one wave moves with the velocity (u, v), where

$$\begin{aligned} u - iv &= \omega A\,e^{-ikz}\,e^{i\omega t} \\[6pt] k &= \frac{\omega^2}{g},\qquad \omega = \frac{2\pi}{\text{period}} \end{aligned}$$

- (a) Water is not made or lost, and it does not whirl. Why does this formula grant both without any calculation?
- (b) How fast is the water at the depth d? Show that at one depth it is *equally fast everywhere and at every moment*. What does a drop of water do then?
- (c) How large are the rounds of a drop at 10 metres in the swell, if they are 1 metre in radius at the surface? And at which depth is the radius 10 centimetres?
- (d) What is left of the short waves at 10 metres?
- (e) The rule of divers says: "Half a wave deep, and it is calm." Test it.
- (f) Nils comes to a place where the sea is only 12 metres deep. What does the formula say about the water at the bottom, and why can it not be true?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two directions u and v in one formula of z, without a bar. That is a function with a slope, and what it can and cannot do is known.

(a) For f = u − iv the two rules of Cauchy and Riemann say $$u_x + v_y = 0$$ and $$v_x - u_y = 0$$. The first is "nothing is made or lost", and the second is "no whirl". **Every function with a slope is such a stream** (lesson 18.2).

(b) $$\lvert e^{-ikz}\rvert = \lvert e^{-ikx}\,e^{ky}\rvert = e^{ky}$$, and $$e^{i\omega t}$$ has the size 1. So the speed is $$\omega A\,e^{-kd}$$ at the depth d. Neither x nor t is in it. Only the *direction* changes, and at a fixed place it turns evenly. A drop does move, but only by a metre or two, and the swell is 100 metres long. So for the drop it is nearly the same as at a fixed place. A thing that moves with an even speed and turns evenly **goes round in a circle**, once in each period, with the radius speed/ω = $$A\,e^{-kd}$$.

(c) ω = 0.785, k = 0.785²/9.81 = 0.0629 in one metre. At 10 metres: $$e^{-0.629}$$ = **0.53 metres**. Nils is still carried round in a circle of more than a metre across. For 10 centimetres kd must be ln 10 = 2.303, so d = **37 metres**.

(d) ω = 2.094 and k = 0.447. The factor is $$e^{-4.47}$$ = **0.011**, about one per cent. *The sea keeps back the short waves and lets the long ones through.* A diver feels only the swell.

(e) The wave repeats after λ = 2π/k. For d = λ/2 the factor is $$e^{-\pi}$$ = **0.043**, whatever the wave. 4 per cent of 1 metre is 4 centimetres: calm enough. For the swell λ is 100 metres, so half a wave is 50 metres deep. For Nils the rule is a rule about wind waves.

(f) At the bottom the drops should go round in circles of $$e^{-0.75}$$ = 0.47 metres, up and down as well. **They would go through the sand.** The formula is made for deep water. In shallow water a second wave has to be added, the mirror image below the bottom, so that up and down cancel there. The circles become flat, and at the bottom the water only runs to and fro. Divers know it: the weed lies down to one side and then to the other.

**Check.** At the surface the speed is 0.785 · 1 = 0.79 metres in a second, and the way of a round is 2π · 1 = 6.3 metres in 8 seconds ✓.

**Answer:** (a) It has a slope, and that is the same as both. (b) ωA $$e^{-kd}$$; it goes round in a circle. (c) 0.53 m; 37 m. (d) One per cent. (e) 4.3 per cent is left. (f) Circles through the bottom; it holds only in deep water.

</details>

**6.** *What a rose costs.* Zola sells roses in the market, once a week. The price follows a habit: *half of last week's price, plus 0.3 times the price of four weeks ago, plus 1 euro.* Once, before a feast, a rose cost 9 euros. Will the price calm down, and where?

- (a) Which price stays as it is?
- (b) Write d for the distance from this price. Which rule holds for d, and for which numbers z is $$d_n = z^n$$ a solution?
- (c) There are four such z. Show without finding them that all of them lie inside the ring of radius 1. What does it mean for the price?
- (d) Show that they even lie inside the ring of radius 0.93. How many weeks is it at most until each of the four powers has gone down to a tenth?
- (e) A neighbour has another habit: 1.2 times last week's price, minus 0.5 times the price of two weeks ago, plus 1.50 euros. The leash does not reach here. Does this price run away?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Half of last week's plus": a rule that looks back, so powers of z (lesson 5.6). And "without finding them": one part of the sum is larger than the rest, so a leash (lesson 18.7).

(a) p = 0.5p + 0.3p + 1, so 0.2p = 1 and p = **5 euros**.

(b) The 1 falls out: $$d_n = 0.5\,d_{n-1} + 0.3\,d_{n-4}$$. With $$z^n$$ and divided by $$z^{n-4}$$:

$$z^4 = 0.5z^3 + 0.3$$

(c) On the ring $$\lvert z\rvert$$ = 1 the left side has the size 1, and the right side at most 0.5 + 0.3 = 0.8. So $$z^4 - 0.5z^3 - 0.3$$ has as many zeros in the ring as z⁴ alone: **all four**. Each power dies out, and so does every mixture. **The price goes back to 5 euros, whatever happened.**

(d) On the ring of radius 0.93: 0.93⁴ = 0.748, and 0.5 · 0.804 + 0.3 = 0.702. The leash is still shorter. So every $$\lvert z\rvert$$ is below 0.93, and a power falls at least like 0.93ⁿ. That is a tenth when n = ln 10/0.0726 = **32 weeks**. (The largest z is 0.905, so really it takes 23.)

(e) z² = 1.2z − 0.5. The leash says 1.2 + 0.5 = 1.7 > 1, and so it says *nothing*. It has not said "runs away". Solve it: z = 0.6 ± √(0.36 − 0.5) = 0.6 ± 0.374i, with the size √0.5 = **0.71**. This price also calms down, to 1.50/(1 − 1.2 + 0.5) = 5 euros, and even faster, but it swings round the 5 on its way. *A leash can say yes. When it is too long, it is silent.*

**Check.** (e) The product of the two z is 0.5, and as a pair they have the same size, so √0.5 ✓. (d) At 0.90: 0.656 against 0.6645, there the leash is too long. So the largest z may well lie above 0.90 ✓.

**Answer:** (a) 5 euros. (b) z⁴ = 0.5z³ + 0.3. (c) 0.8 < 1, so all four are inside: it calms down to 5. (d) At most 32 weeks. (e) No: size 0.71, it swings to 5 euros.

</details>

**7.** *Nickel on the edge.* Hedy hangs a steel bracket into a bath in which it gets a coat of nickel. The bracket is a bar with an L as its cross-section. At one place the L has an outer corner, and at the opposite place an inner one. Afterwards the coat is far too thick at the outer corner and nearly missing in the inner one. "Leave it in for longer", says somebody.

The current in the bath has a height u that obeys Laplace's equation, and the metal is a line on which u = 0. The coat grows with the current that arrives, so with the size of the slope of u.

- (a) The *liquid* fills the angle α round a corner. Which power of z makes the corner flat? How does the slope depend on the distance r from the corner?
- (b) Find the exponent of r for the outer corner, for the inner corner, for a flat wall, and for the edge of a thin sheet.
- (c) 8 millimetres from each corner the coat is 10 micrometres thick. How thick is it 1 millimetre from the outer and from the inner corner? And 1/8 of a millimetre from the outer one?
- (d) What do you say to "for longer"? What helps?
- (e) In winter the wall of a bedroom gets damp and black in the corner of two *outer* walls. In the room this is an inner corner. The inner corner of the bracket got least, and here the corner loses most. Solve the riddle.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A corner with a height that obeys Laplace: a map that makes the corner flat (lesson 18.2). And it is a power, because a power multiplies the angle.

(a) $$w = z^{\pi/\alpha}$$ turns the angle α into π, a flat wall. Over a flat wall the height is simply a constant times Im w. So u is the imaginary part of $$c\,z^{\pi/\alpha}$$, and the size of its slope is

$$\left\lvert c\,\frac{\pi}{\alpha}\,z^{\pi/\alpha-1}\right\rvert \quad\text{so it goes like}\quad r^{\,\pi/\alpha-1}$$

(b) Round the *outer* corner of the metal the liquid fills three quarters, α = 270°: the exponent is 2/3 − 1 = **−1/3**. In the inner corner it fills α = 90°: 2 − 1 = **1**. Flat wall: **0**. Edge of a sheet, α = 360°: ½ − 1 = **−1/2**.

(c) Eight times as near. Outer: $$8^{1/3} = 2$$ times as thick, **20 micrometres**. Inner: 8 times as thin, **1.25 micrometres**. At 1/8 millimetre, 64 times as near: $$64^{1/3} = 4$$, so **40 micrometres**.

{% include figure.html name="cx-bracket" caption="The bracket in the bath, with the coat drawn far too thick. Where the liquid has much room round the metal, the current crowds." %}

(d) **Longer multiplies everything by the same number.** The ratio stays 16 to 1. What helps is another shape: round the outer edge, for a round edge has no corner, and the law ends at its radius. Fill the inner corner with a curve. Or put a second anode into the inner corner, or a strip of waste metal beside the outer one that takes the current away. (A bath in which the metal itself resists the current evens it out as well.)

(e) Ask **where the current runs**. The nickel comes through the liquid. The heat runs through the *wall*. Measured in the wall, the inner corner of the room has the angle 270°, for the L of the two walls goes round it. So it is an "outer corner" for the heat: the current crowds there, more heat leaves from it than from anywhere else, and the surface is coldest. There the damp of the air settles. *The angle that counts is the angle of the material that carries the current.*

**Check.** Inner corner, α = 90°: $$z^2$$, imaginary part 2xy. It is 0 on both walls and its slope is 2r ✓.

**Answer:** (a) $$z^{\pi/\alpha}$$; $$r^{\pi/\alpha-1}$$. (b) −1/3, 1, 0, −1/2. (c) 20 and 1.25 µm; 40 µm. (d) The ratio stays; round the edges, or help with anodes. (e) The heat runs in the wall, and there the angle is 270°.

</details>

**8.** *One wrong number.* Before there were computers, tables of functions were set by hand in lead, and nearly each one had slips. Cato has a page from such a table. The heading is torn off. It gives the values of a function of z = x + iy at whole numbers, and at the edge somebody has written "polynomial, third degree".

{% include figure.html name="cx-table" caption="The table as a map: x grows to the right and y upwards." %}

- (a) Let h be the step. Add the values at the four neighbours of z, $$f(z + h) + f(z + ih) + f(z - h) + f(z - ih)$$, with a Taylor list. Which powers of h are left? Why is the middle value *exactly* the mean of the four neighbours for every polynomial up to the third degree?
- (b) Test the four inner places. Where is the slip, and what should stand there?
- (c) On another page there is again one single slip, and only the test at 1 + 2i fails: the mean of the neighbours is too large by 2, and all other tests are right. What do you know? What do you not know?
- (d) Which entries of the page are in no test at all?
- (e) A table of $$e^z$$ with the step 0.1 is not a polynomial. By how much does the test miss there, as a share of the value? Can it still find slips in a table with five digits?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A function with a slope, and the four neighbours are a ring with only four places. The middle is the mean of the ring (lesson 18.5), and the question is what four places miss.

(a) The four steps are h times 1, i, −1, −i. In the sum the term with hⁿ gets the factor 1ⁿ + iⁿ + (−1)ⁿ + (−i)ⁿ. This is 4 for n = 0, 4, 8 and so on, and 0 for all others: four arrows that stand evenly round. So

$$\text{mean} = f + \frac{h^4}{4!}f'''' + \dots$$

For a polynomial up to the third degree the fourth slope is 0, and the mean is exact.

(b) Mean of the neighbours against the number in the middle:

| place | mean | printed |
| --- | --- | --- |
| 1 + i | −10.75 − 8i | −12 − 8i |
| 2 + i | −18 + i | −13 + i |
| 1 + 2i | −21 − 22i | −21 − 22i |
| 2 + 2i | −34.75 − 4i | −36 − 4i |

Three tests fail. At 2 + i the mean is lower by 5, and at its two inner neighbours it is higher by 5/4. That is the picture of *one* wrong number: it spoils its own test in full, and those of its neighbours by a quarter with the other sign. **At 2 + i there should be −18 + i** instead of −13 + i. An 8 was read as a 3.

(c) An inner slip would spoil its neighbours as well. So it is one of the *outer* entries that take part in this one test: 2i or 1 + 3i. One of them is too large by 4 · 2 = **8**. Which one, the test cannot say.

(d) **The four corners** 0, 3, 3i and 3 + 3i. A slip there stays hidden. *Know what your test does not look at.*

(e) Every slope of $$e^z$$ is $$e^z$$. The miss is h⁴/24 = 10⁻⁴/24 = **4 · 10⁻⁶** of the value. That is less than half a unit of the fifth digit, so the test works there too. With the step 1 it would miss by 4 per cent.

**Check.** The function is z³ − 10z. At 2 + i: (2 + 11i) − (20 + 10i) = −18 + i ✓. One more warning: $$\bar z$$ would pass all these tests too. The mean of four neighbours sees only that both parts obey Laplace, not that they belong together.

**Answer:** (a) Only h⁴, h⁸ and so on; the fourth slope is 0. (b) At 2 + i, −18 + i. (c) 2i or 1 + 3i is too large by 8. (d) The four corners. (e) By 4 · 10⁻⁶; yes.

</details>

**9.** *The autopilot that goes mad.* A small electric ferry leaves the quay with full power. The water resists with the square of the speed, and so after t seconds it has the speed

$$v = 4\tanh\frac{t}{12}\quad\text{metres per second}$$

The programmer of the autopilot has no tanh in the little chip. "I take the list from the book, five terms, that is plenty": with u = t/12

$$\begin{aligned} \tanh u = {}& u - \frac{u^3}{3} + \frac{2u^5}{15} \\[6pt] & - \frac{17u^7}{315} + \frac{62u^9}{2835} - \dots \end{aligned}$$

In the test, which lasts 10 seconds, everything is fine. On the first trip the ferry reports after 25 seconds that it goes at 45 metres in a second.

- (a) Calculate the speed after 10 and after 25 seconds, right and with the list.
- (b) Would ten terms help? Find the nails of tanh, and say up to which second the list can be used at all.
- (c) Nothing whatever happens to the ferry at this moment. What is the reason, then?
- (d) "Then I begin the list anew at t = 18." How far does this one reach?
- (e) With $$q = e^{-2u}$$ one has tanh u = (1 − q)/(1 + q). Write a list in powers of q. For which times does it work? How good are three terms after 10 and after 25 seconds?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A list works in the test and fails later, and more terms make it worse. That smells of a nail off the real line (lesson 18.6).

(a) After 10 seconds u = 0.833: right is 4 · 0.682 = **2.73**, and the list gives 4 · (0.833 − 0.193 + 0.054 − 0.015 + 0.004) = **2.73** ✓. After 25 seconds u = 2.083: right is **3.88**. The terms, times 4, are 8.3, −12.1, 20.9, −36.8, 64.7, and together **45**.

(b) The terms grow. More terms are worse. tanh u = sinh u/cosh u, and cosh is 0 at u = ±iπ/2, for cosh(iy) = cos y. These nails have the distance π/2 from 0. So the list works for u < π/2, that is up to 12 · 1.571 = **18.8 seconds**, and shortly before that it is already slow.

(c) The list is not a statement about the ferry. It is a statement about a disc in the plane, and in this disc there must be no nail. At the time 18.8*i* seconds the formula is infinite. **No ferry ever goes there, but the list knows it.**

(d) From t = 18 to the nails at ±18.8i: √(18² + 18.85²) = 26.1. So up to 18 + 26 = **44 seconds**. It gets better the farther one goes from the nails.

(e) $$\frac{1-q}{1+q} = 1 - 2q + 2q^2 - 2q^3 + \dots$$, the geometric list. It works for $$\lvert q\rvert$$ < 1, that is **for every t > 0**. After 10 seconds q = 0.1889, and 1 − 2q + 2q² gives 4 · 0.6936 = **2.77**, 0.05 too much. After 25 seconds q = 0.0155 and it gives **3.878**, right to all digits shown. *The later, the better.* The two lists share the work: the powers of t for the first ten seconds, the powers of q for the rest.

**Check.** At t = 0 we have q = 1, and the list 1 − 2 + 2 − 2 … does not settle. The start is exactly its weak place ✓.

**Answer:** (a) 2.73 and 2.73; 3.88 and 45. (b) No: up to 18.8 s, nails at ±iπ/2. (c) The nail at an imaginary time. (d) Up to 44 s. (e) For all t > 0; 2.77 and 3.878.

</details>

**10.** *A sail over the terrace.* Ulla stretches a cloth into a round frame with a radius of 3 metres. The frame is bent on purpose, so that it looks light: its height at the angle θ is

$$h = 2.6 + 0.3\cos\theta + 0.2\cos 2\theta\quad\text{metres}$$

A cloth that is pulled tight in all directions obeys Laplace's equation, as long as it is not steep.

- (a) How high is the cloth in the middle?
- (b) Find a function f with a slope so that the height inside is the real part of f(z), z in metres from the middle.
- (c) Somebody is afraid that the cloth has a hollow, in which the rain will stand. Can it have one?
- (d) Where is the cloth level, so that a ball would stay? What kind of place is it?
- (e) Water runs off only where the slope is at least 5 centimetres in a metre. Which part of the cloth is too flat?
- (f) How could the frame be changed, so that there is no such part?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The rim is known, and the inside obeys Laplace: the rim knows everything (lesson 18.5). And each wave of the rim is the real part of a power.

(a) The mean of the rim: **2.6 metres**. Both waves have the mean 0.

(b) zⁿ has on the rim the size 3ⁿ and the angle nθ. So divide by it:

$$\begin{aligned} f(z) &= 2.6 + 0.3\,\frac{z}{3} + 0.2\,\frac{z^2}{9} \\[6pt] &= 2.6 + 0.1z + \frac{z^2}{45} \end{aligned}$$

(c) **No.** In a hollow the height would be lower than all round it. But it is the mean of every small ring round it, and a mean cannot be lower than all. A tight cloth has its lowest and its highest place on the frame.

(d) The slope of the height has the size of f′ = 0.1 + 2z/45. It is 0 for z = **−2.25**: 2.25 metres from the middle, on the side opposite to the high end. There f″ is not 0, so the place is a **saddle**: along the line through the middle the cloth curves up, and across it curves down. Its height is 2.6 − 0.225 + 0.1125 = 2.49 metres.

(e) $$\left\lvert 0.1 + \tfrac{2z}{45}\right\rvert < 0.05$$ means $$\lvert z + 2.25\rvert < 0.05\cdot 22.5 = 1.125$$. That is **a disc with a radius of 1.1 metres round the saddle**, as far as it lies in the frame.

{% include figure.html name="cx-sail" caption="Seen from above: lines of equal height, one every 5 centimetres. In the disc round the saddle the lines are far apart, and the cloth is too flat for the rain." %}

This is the unhappy part of (c). There is no hollow *as long as the cloth is dry*. On the flat part the water stays a little, its weight pulls the cloth down, more water comes, and then there is a hollow.

(f) **Push the saddle out of the frame.** With A cos θ instead of 0.3 cos θ the slope is A/3 + 2z/45, and the level place is z = −7.5A. The whole disc must be outside: 7.5A − 1.125 > 3, so A > 0.55. Tilt the frame nearly **twice as much**, with 0.6 instead of 0.3. (Or take less of the second wave.)

**Check.** On the rim at θ = 0: f(3) = 2.6 + 0.3 + 0.2 = 3.1 ✓. At θ = 180°: 2.6 − 0.3 + 0.2 = 2.5 ✓. The saddle, 2.49, lies between the lowest place of the rim (2.34) and the highest ✓.

**Answer:** (a) 2.6 m. (b) 2.6 + 0.1z + z²/45. (c) No. (d) At −2.25, a saddle. (e) A disc of 1.1 m round it. (f) Tilt it by more than 0.55 m instead of 0.3.

</details>

**11.** *Three averages of one distance.* Encke's comet comes back every 3.3 years. Its path is an ellipse with the long half axis a = 2.22 (in distances of the Earth from the Sun) and the eccentricity e = 0.848, and the Sun stands in a focus. A book asks: "How far from the Sun is it on average?" Three people give three answers, 1.18, 2.22 and 3.02, and all three have calculated correctly.

- (a) Jael looks from the Sun in all *directions* and takes the mean over the angle θ. The distance is $$r = \dfrac{a(1-e^2)}{1+e\cos\theta}$$. Which number comes out?
- (b) Ulla walks along the *path* in equal steps. Show without an integral that the mean is a. *Hint: an ellipse has two foci.*
- (c) Cato takes a photo every day, so a mean over *time*. With the angle E of Kepler, r = a(1 − e cos E), and the time goes like dt = (1 − e cos E) dE/2π in periods. What comes out?
- (d) Who has answered the question "How long would a radio signal take on average"?
- (e) For the warmth of the comet not r counts but 1/r². What is its mean over the time? *Hint: in equal times the line from the Sun to the comet sweeps over equal areas, so dt goes with r² dθ.* On which circle would a comet get as much sunlight in a year?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "On average" without "over what" is half a question. And a cosine in the denominator over a whole round is the petrol gauge of lesson 18.8.

(a) The mean of 1/(1 + e cos θ) over a round is $$1/\sqrt{1-e^2}$$. So the mean of r is $$a(1-e^2)/\sqrt{1-e^2} = a\sqrt{1-e^2}$$. That is **b, the short half axis**: 2.22 · 0.530 = **1.18**.

(b) From each point of the ellipse the distances to the two foci add up to 2a. The path is the same seen from both foci, so both means are equal, and together they are 2a. Each is **a = 2.22**.

(c) The mean of a(1 − e cos E)² over a round: a(1 − 2e·0 + e² · ½) = $$a\left(1+\tfrac{e^2}{2}\right)$$ = 2.22 · 1.3596 = **3.02**.

(d) **Cato.** A signal is sent at a certain *time*. The comet is slow far out and rushes past the Sun, so on most days it is far away. In the mean over the angle the fast part near the Sun has much too much weight, because there the angle changes quickly.

(e) In a period T the line sweeps over the area πab. So dt/T = ½r² dθ/(πab), and

$$\text{mean of }\frac{1}{r^2} = \frac{1}{2\pi ab}\int_0^{2\pi} d\theta = \frac{1}{ab}$$

The r² has cancelled, and there is nothing left to integrate. It is as much light as **on a circle with the radius √(ab) = √(2.22 · 1.18) = 1.62**. *Three averages of the distance, and none of them gives the warmth.*

**Check.** For e = 0 all three are a ✓. The nearest distance is 2.22 · 0.152 = 0.34 and the farthest 4.10, and the three means lie between them ✓.

**Answer:** (a) b = 1.18. (b) a = 2.22, by the two foci. (c) a(1 + e²/2) = 3.02. (d) Cato. (e) 1/(ab); a circle of radius 1.62.

</details>

**12.** *The lamp on the scales.* Desi has ten weights: 1, 2, 3, … up to 10 kilograms. A lamp on the scales lights up when the total is a multiple of 5, and 0 counts as well. There are 2¹⁰ = 1,024 ways to put some of the weights on the scales, from none to all. In how many does the lamp light up? "A fifth of them", Desi says, "but 1,024 cannot be divided by 5."

- (a) Multiply out $$G(z) = (1+z)(1+z^2)\cdots(1+z^{10})$$. What does the number in front of zⁿ count?
- (b) Let w be one of the five fifth roots of 1. What is the mean of G over these five places, in words?
- (c) Show that $$(1+w)(1+w^2)(1+w^3)(1+w^4)(1+w^5) = 2$$ for each w except 1. *Hint: put −1 into $$z^5 - 1 = (z-w)(z-w^2)\cdots(z-w^5)$$.*
- (d) So in how many ways does the lamp light up? How many give the remainder 1?
- (e) How many ways give a multiple of 10?
- (f) And how many give exactly 20 kilograms? How many places on the ring would you need for this?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "How many ways" is a number in front of a power, and a mean over a ring picks numbers out of a list (lessons 18.3 and 18.6). With too few places it confuses powers. Here just this confusion is wanted.

(a) From each bracket one takes 1, "stays on the table", or $$z^k$$, "is put on". So the number in front of zⁿ counts **the ways with the total n**.

(b) The mean of wⁿ over the five places is 1 if n is a multiple of 5, and 0 otherwise. So the mean of G is **the sum of all numbers in front of z⁰, z⁵, z¹⁰ and so on**: just what is asked. *Five places cannot tell 0 from 5 from 10, and that is what the lamp does too.*

(c) The powers of w are all five fifth roots of 1. For z = −1:

$$\begin{aligned} -2 &= (-1-w)(-1-w^2)\cdots(-1-w^5) \\[4pt] &= -(1+w)(1+w^2)\cdots(1+w^5) \end{aligned}$$

So the product is **2**.

(d) G(w) has ten factors, that is the five factors twice, because $$w^{k+5} = w^k$$. So G(w) = 2² = 4 for four of the places, and G(1) = 2¹⁰ = 1,024. The mean is (1,024 + 4 · 4)/5 = **208**.

For the remainder 1 each value is divided by w first. The four other places now give 4 times the sum of the four roots, and this sum is −1: (1,024 − 4)/5 = **204**. The same for the remainders 2, 3 and 4.

(e) Ten places, the tenth roots of 1. The five new ones have $$w^5 = -1$$, so the factor 1 + w⁵ is 0, and G is 0 there. The others we have: (1,024 + 16)/10 = **104**.

(f) Now 20 must not be confused with any other total. N places cannot tell 20 from 20 + N and 20 − N. The totals go from 0 to 55, so 20 + N must be larger than 55: **36 places** are enough. With 35 the total 55, all the weights, would be counted as well. (With 56 places no two totals are confused, and one ring serves for all of them.) By hand it is quicker to write lists: there are **31**. *A ring is good for questions about remainders, and a computer is good for the other ones.*

**Check.** 208 + 4 · 204 = 1,024 ✓. And Desi's "a fifth" is 204.8: the lamp has only 3.2 ways too many.

**Answer:** (a) The ways with the total n. (b) The number of ways with a multiple of 5. (d) 208, and 204 for each other remainder. (e) 104. (f) 31; 36 places.

</details>

## Problems 13 to 24

**13.** *True, false, or it depends.* Give a reason for each, or an example against it.

- (a) A function that has a slope everywhere in the plane and is nowhere larger than 100 is constant.
- (b) If a loop round one ring brings 0, then there is no nail in the ring.
- (c) The largest size of f on a closed disc is found on its rim, and the smallest too.
- (d) If you know the real part of a function with a slope, you know the function.
- (e) $$\lvert e^{iz}\rvert = 1$$.
- (f) The list of a function works as far as the function has no bad place on the real line.
- (g) A road between two points may be moved, as long as its ends stay.
- (h) A map with a slope keeps every angle.
- (i) A function that is 0 in endlessly many places of a disc is 0 everywhere in it.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Each sentence is a theorem with one condition left out, or with one too many. Look for the condition.

(a) **True.** This is Liouville's theorem. The number in front of zⁿ is at most 100/rⁿ for *every* r (lesson 18.5).

(b) **False.** 1/z² has a nail that holds nothing. And two nails with the tags 3 and −3 bring 0 together (lessons 18.4 and 18.7).

(c) The largest: **true**, if f has a slope in the whole disc. The smallest: **it depends.** z has its smallest size, 0, in the middle. If f has no zero in the disc, then 1/f has a slope too, and its largest is the smallest of f. Then it holds as well (lesson 18.5).

(d) **It depends.** One number stays free, i times a real constant. And in a region with a hole the partner may have a seam, as for ln $$\lvert z\rvert$$ (lesson 18.2).

(e) **Only for real z.** For z = x + iy the size is $$e^{-y}$$ instead. Above the line the wave is quiet, below it is loud (lesson 18.8).

(f) **False.** 1/(1 + x²) is perfectly smooth on the whole line, and its list ends at 1, because of ±i (lesson 18.6).

(g) **It depends** on what it sweeps over. Over a nail with the tag c it changes by 2πi c, up or down. Over a nail with the tag 0, or over none, it does not change (lesson 18.4).

(h) **It depends.** Where f′ is not 0, yes. Where f′ = 0, angles are multiplied: z² doubles them at 0 (lesson 18.2).

(i) **It depends.** If the zeros crowd at a point *inside*, it is true. If they crowd only at the rim, it is false: sin(1/(1 − z)) is 0 at 1 − 1/(πn), endlessly often in the disc of radius 1 (lesson 18.6).

**Check.** For (i) the first zero is at 1 − 1/π = 0.68, the second at 0.84, the third at 0.89: all in the disc, and they run to 1, where the function has a storm ✓.

**Answer:** (a) True. (b) False. (c) True for the largest; for the smallest only without a zero. (d) Up to a constant, if there is no hole. (e) Only for real z. (f) False. (g) Only if it crosses no tag. (h) Only where f′ is not 0. (i) Only if they crowd inside.

</details>

**14.** *The bend in the track.* Mona designs a circuit board. A flat track of copper, 2 millimetres wide, runs up to a corner of the board, turns round and runs back. The turn is a half ring with the inner radius 1 mm and the outer radius 3 mm. For thin copper engineers count in **squares**: a square of this foil has 0.5 milliohms from one side to the opposite one, *whatever its size*. A straight track that is seven times as long as it is wide has seven squares.

- (a) Why does the size of the square not matter?
- (b) Which map turns the half ring into a rectangle? How many squares is the turn, and how many milliohms?
- (c) "I take the length along the middle and divide by the width", says Mona. By how much is this wrong?
- (d) How is the current shared out over the width? By which factor is it larger at the inner edge than on average, and by which factor is the heat larger there?
- (e) What would a turn with the radii 4 and 6 mm change?
- (f) The same half ring, but now the current goes in along the *inner* edge and out along the *outer* one. How many squares is it now? Multiply it by the number of (b). Can you say why?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A bend, and a height (here the voltage) that obeys Laplace's equation: make it straight (lesson 18.2).

(a) Twice as long means twice the resistance, twice as wide means half of it. In a square both happen at once. And that is why a map helps: a map with a slope turns small squares into small squares, so **it does not change the number of squares**.

(b) **w = ln z.** ln z = ln r + iθ. The half ring becomes a rectangle with the sides ln 3 − ln 1 = 1.0986 and π. The current runs along the θ side. We assume that the voltage is the same all across each end of the turn. (In the real track the lines begin to crowd a little before the bend, and that makes about 1 per cent more.) So the turn has

$$\begin{aligned} \frac{\pi}{\ln 3} &= 2.86\ \text{squares} \\[4pt] 0.5\cdot 2.86 &= 1.43\ \text{milliohms} \end{aligned}$$

(c) Along the middle it is π · 2 = 6.28 mm, over 2 mm: 3.14 squares. That is **10 per cent too many**. The current does not walk along the middle. It takes the short way inside.

(d) In the rectangle the current is even. One small step dr is dr/r in the rectangle, so the share per millimetre is I/(r ln 3). At r = 1 that is 0.910 I, and on average it is I/2 = 0.5 I: **1.82 times** as much. The heat goes with the square: **3.3 times**. At the outer edge the current has only 0.61 of the mean. *A track burns through at the inside of a bend.*

{% include figure.html name="cx-track" caption="The current in the bend. Between two neighbouring lines runs the same share of it." %}

(e) π/ln(6/4) = 7.75 squares, against 7.85 by the middle, and at the inner edge 1/(4 · 0.405 · 0.5) = **1.23 times** the mean instead of 1.82. A wider bend is longer, but hardly any place in it is overloaded.

(f) Now the current runs along the ln r side: ln 3/π = **0.35 squares**. The product is **1**. It is the same rectangle, once lengthwise and once across, and lengthwise it has L/W squares, across W/L. Behind it stands the pair of partners: what was the voltage is now the current, and the other way round. *So it holds for a sheet of any shape, as long as it has no hole:* swap the edges with contacts and those without, and the number of squares turns into one over it.

**Check.** A square must give 1 either way ✓. And the shares of (d) must add up to I: $$\int_1^3 \frac{I\,dr}{r\ln 3} = I$$ ✓.

**Answer:** (b) ln z; 2.86 squares, 1.43 mΩ. (c) 10 per cent too much. (d) 1.82 times, the heat 3.3 times. (e) 7.75 squares and only 1.23 times. (f) 0.35; the product is 1.

</details>

**15.** *Do not drill here.* Hedy has to drill a hole into a round concrete pillar with a radius of 10 centimetres. Somewhere in it runs a cable, straight up, with the direct current of the solar roof. No plan exists. With a small sensor for magnetic fields Hedy takes four readings on the skin of the pillar.

{% include figure.html name="cx-pillar" caption="The pillar from above, with the magnetic field at the four places. The arrows contain the field of the Earth and of the steel in the building, which is the same at all four." %}

| place | east-west | north-south |
| --- | --- | --- |
| east | 11.3 | −29.2 |
| north | 10.1 | −41.0 |
| west | 14.4 | −48.5 |
| south | 38.7 | −48.3 |

The readings are in microtesla. A straight current of I amperes at the point a makes the field (P, Q) with

$$P - iQ = \frac{-0.2\,i\,I}{z-a}\qquad\text{(z and a in metres)}$$

- (a) The steady field of the surroundings is a constant c. What does it contribute to the mean of z · f(z) over the ring?
- (b) Calculate the mean of z · f over the four places. What does it say about the current?
- (c) Do the same with z² · f. Where is the cable?
- (d) With only four places instead of a whole ring one makes a mistake. Show that it multiplies both means by the same number, so that the place comes out *exactly*.
- (e) Next to it is a second pillar, and there the mean of z · f is 0. "Free to drill", somebody says. Is it?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A nail inside, and readings on a ring round it: the tag says how strong it is. With the factor z it says where.

(a) c times the mean of z, and the mean of z over the four places is 0. **Nothing.** The same holds for z². *The ring does not hear what is the same everywhere.* (In a single reading the surroundings are as large as the cable.)

(b) f = P − iQ. In the east it is 11.3 + 29.2i, in the north 10.1 + 41.0i, in the west 14.4 + 48.5i, in the south 38.7 + 48.3i. Call these values E, N, W and S. The places are 0.1 times 1, i, −1, −i. So the mean of zf is

$$\begin{aligned} &\tfrac{0.1}{4}\left[(E-W) + i\,(N-S)\right] \\[6pt] &= \tfrac{0.1}{4}\left[(-3.1-19.3i) + i\,(-28.6-7.3i)\right] \\[6pt] &= \tfrac{0.1}{4}\,(4.2-47.9i) = 0.105 - 1.198i \end{aligned}$$

On a whole ring it would be the tag, −0.2iI. So I is about 1.198/0.2 = **6.0 amperes**.

(c) z² is 0.01 times 1, −1, 1, −1:

$$\begin{aligned} &\tfrac{0.01}{4}\,(E-N+W-S) \\[4pt] &= \tfrac{0.01}{4}\,(-23.1-11.6i) \\[4pt] &= -0.0578 - 0.0290i \end{aligned}$$

On a ring the mean of $$z^2/(z-a)$$ is a. So the place is the quotient:

$$a = \frac{-0.0578-0.0290i}{0.105-1.198i} = 0.020 - 0.050i$$

**The cable stands 2 centimetres to the east and 5 to the south of the middle.** Drill in the north-west.

(d) For $$\lvert z\rvert$$ > $$\lvert a\rvert$$ is z/(z − a) = 1 + a/z + a²/z² + … The mean over four places keeps 1, a⁴/r⁴, a⁸/r⁸ and so on, for four places confuse each fourth power. The sum is 1/(1 − (a/r)⁴). For z²/(z − a) = z + a + a²/z + … it keeps a and a⁵/r⁴ and so on: a times *the same* number. In the quotient it cancels. (Here it is 0.997 + 0.084i, so the current is only a little wrong.)

(e) **No.** The ring says: the currents inside add up to 0. An ordinary cable has the way there and the way back side by side in one coat, and they cancel. So does a cable in which nothing runs at the moment. *A loop that brings nothing says "in balance" and not "empty".* Look with a metal detector.

**Check.** Put it back for the south: z − a = −0.1i − 0.02 + 0.05i = −0.02 − 0.05i, and −1.2i/(−0.02 − 0.05i) = 20.7 + 8.3i. In the west it is −1.2i/(−0.12 + 0.05i) = −3.6 + 8.5i. The difference S − W is 24.2 − 0.2i, and measured it is 24.3 − 0.2i ✓.

**Answer:** (a) Nothing. (b) 0.105 − 1.198i, about 6 A. (c) 2 cm east, 5 cm south. (d) Both get the factor 1/(1 − (a/r)⁴). (e) No: there and back cancel.

</details>

**16.** *Six lines from a notebook.* Which of these lines are right? Find the slip in each of the others, and give the right result.

- (a) "The integral of 1/(z² + 1) round the ring of radius 2 is 0, because the tags at i and −i cancel."
- (b) "$$\int_{-1}^{1}\frac{dx}{x^2} = \left[-\frac1x\right]_{-1}^{1} = -2$$."
- (c) "The sine is never larger than 1. So the integral of sin z/z² round the ring of radius 5 has at most the size 10π/25 = 1.26."
- (d) "√z has no nail on the ring of radius 1 and none inside, for √0 = 0. So its integral once round the ring is 0."
- (e) "f(z) = $$\lvert z\rvert^2$$ has a slope at 0, namely 0. So it can be written as a list round 0."
- (f) "sin(π/z) is 0 at 1, ½, ⅓, ¼ and so on, endlessly often between 0 and 1. By the identity theorem it is 0 everywhere."

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Each line uses a rule of the stage. For each rule ask the question of its lesson: is there a slope, is there a nail, where is the seam?

(a) **Right.** Top over slope: 1/(2i) and 1/(−2i). Together 0. A huge ring says the same, for 1/z² falls too fast to bring anything.

(b) **Wrong.** The function is positive, and −2 cannot be its area. The road goes right through the nail at 0, and there the area is **infinite**. But the −2 is not nonsense. It is the right value for *every road that goes round the nail*, above or below, since the tag is 0. The rule with the two ends asks for a road on which the function has a slope.

(c) **Wrong.** The sine is at most 1 on the *real* line. At 5i it is i sinh 5, with the size 74. So the lid is 10π · 74/25, about 93. The right value is 2πi times the tag, and sin z/z² = 1/z − z/6 + …, so it is **2πi**, with the size 6.28. That is more than 1.26, and this shows at once that something was wrong.

(d) **Wrong.** 0 is not a harmless point for √z. Go round it once, and the root comes home with the other sign. So there must be a seam somewhere, and the ring crosses it. With the seam in the west the angle goes from −π to π:

$$\int_{-\pi}^{\pi} e^{i\theta/2}\,ie^{i\theta}\,d\theta = \left[\tfrac23 e^{3i\theta/2}\right]_{-\pi}^{\pi} = -\tfrac43 i$$

(With the seam in another place it would be another number, always with the size 4/3.) *A point round which a function does not come home is worse than a nail.*

(e) **Wrong.** The slope exists in this one *point*. A list needs a slope in a whole disc. $$\lvert z\rvert^2$$ = z$$\bar z$$ contains the bar, and its mirror part is z, which is 0 only at 0.

(f) **Wrong.** The zeros crowd at 0, and just there the function has no slope but a storm. The theorem wants the crowding point *inside* the region where the slope exists. At z = 0.4 the function is sin 2.5π = 1, not 0.

**Check.** (d) by the two ends: from −π to π the antiderivative $$\tfrac23z^{3/2}$$ goes from $$\tfrac23i$$ to $$-\tfrac23i$$ ✓. And (a) with four places of the ring, 2, 2i, −2, −2i: z times the function is ⅖, −⅔i, −⅖, ⅔i, and they add up to 0 ✓.

**Answer:** (a) Right. (b) Infinite; −2 for a road round the nail. (c) 2πi. (d) −4i/3 with the seam in the west. (e) No, a slope in one point is not enough. (f) No, 0 is not inside the region.

</details>

**17.** *Doses in the fridge.* On an island lives a snake whose bite is rare but dangerous. The serum keeps for a year, and a new box comes once a year. On average there are 2 bites in a year, each by itself, so the number of bites follows Poisson's rule (lesson 14.3): n bites have the chance $$e^{-2}\,2^n/n!$$. Gil runs the clinic and wants the chance that the serum does not last to be below one in a thousand.

- (a) Show that $$G(z) = e^{2(z-1)}$$ is the list whose number in front of zⁿ is this chance. Write the chance as a mean over a ring of radius r.
- (b) On the ring the size of G is largest at z = r, where the ring crosses the real line on the right. Which guarantee follows for the chance of n bites? Which r makes it best?
- (c) Show that for r > 1 the *same* guarantee holds for "n bites or more".
- (d) How many doses are enough by this guarantee? How many are really needed?
- (e) A school class goes for a walk in high summer. What does this have to do with the calculation?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** One number out of a list, and only a guarantee is asked. That is the lid of a ring: size of G over rⁿ (lesson 18.5). And the radius is free, so take the best.

(a) $$e^{2(z-1)} = e^{-2}\sum 2^nz^n/n!$$ ✓. The number in front of zⁿ is the mean of $$G(z)/z^n$$ over any ring round 0.

(b) $$\lvert e^{2(z-1)}\rvert = e^{2(\text{Re}\,z-1)}$$, largest at z = r. So

$$p_n \le \frac{e^{2(r-1)}}{r^n}$$

The logarithm is 2(r − 1) − n ln r, and its slope 2 − n/r is 0 for **r = n/2**. *Each number of a list has its own best ring.* Seen from above the size of G(z)/zⁿ has a **pass** at z = r: along the real line this is the lowest place, and along the ring the highest.

(c) For r > 1 and k ≥ n we have $$r^{k-n} \ge 1$$. So the sum of all $$p_k$$ from n on is at most $$\sum p_k\,r^{k-n} \le G(r)/r^n$$. The ring of lesson 18.5 and the tail bound of Chernoff (lesson 14.9) are the same formula.

(d) With s doses the serum fails for s + 1 bites or more. The guarantee $$e^{n-2}(2/n)^n$$:

| n | guarantee | right |
| --- | --- | --- |
| 8 | 0.0062 | 0.0011 |
| 9 | 0.00145 | 0.00024 |
| 10 | 0.00031 | 0.00005 |

By the guarantee n = 10 is rare enough, so **9 doses**. Really n = 9 is, so **8 doses**. The guarantee costs one dose more, and it needs one line of calculation, also where nobody can add up the tail.

(e) "Each by itself" is the condition of Poisson's rule. If one snake is among twenty children, there are three bites at once. **Then the bites come in groups, and the tail is much fatter**, with the same mean of 2. The mathematics of the ring stays right, but for another G. *Ask first whether the list describes the island.*

**Check.** For n = 2, the mean, the best ring is r = 1, and the guarantee is 1: true and empty, as it should be ✓.

**Answer:** (b) $$e^{2(r-1)}/r^n$$, best at r = n/2. (c) Because $$r^{k-n}\ge1$$. (d) 9 doses by the guarantee, 8 really. (e) Bites in groups do not follow Poisson's rule.

</details>

**18.** *Twelve rods round a mirror.* Yara casts a mirror for a telescope. The glass must cool very evenly, or it cracks. It lies in a box of sand, and in the sand stand twelve heating rods, evenly spaced on a ring with a radius of 30 centimetres. A single rod at p makes the temperature −A ln $$\lvert z-p\rvert$$, up to a constant, with A = 20 degrees.

- (a) Add up the twelve rods. *Hint: the product of the z − p is a polynomial.*
- (b) How much does the temperature differ from that in the middle, 15 centimetres out? And 27 centimetres out?
- (c) Yara wants to save and take only six rods with twice the power. How much is it at 24 centimetres, with twelve and with six?
- (d) The spacing of the rods is s. Show that the unevenness at the distance d inside the ring is about $$e^{-2\pi d/s}$$ (times A). Which rule of thumb follows?
- (e) One of the twelve rods breaks. How large is the difference now between a place 15 centimetres from the middle towards the dead rod and the place opposite?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A sum of logarithms is the logarithm of a product. And points that stand evenly on a ring are the roots of a very simple polynomial.

(a) The rods stand at the twelfth roots of R¹², with R = 0.3 metres. So the product is $$z^{12} - R^{12}$$, and the temperature is

$$\begin{aligned} &-A\ln\left\lvert z^{12}-R^{12}\right\rvert \\[6pt] &= \text{constant} - A\ln\left\lvert 1 - \left(\tfrac zR\right)^{12}\right\rvert \end{aligned}$$

*All powers from 1 to 11 have cancelled.*

(b) At half the radius (z/R)¹² has the size 1/4,096, so the difference is at most 20/4,096 = **0.005 degrees**. At 0.9 R it is 0.282: in front of a rod −20 ln(1 − 0.282) = **+6.6 degrees**, between two rods −20 ln(1.282) = **−5.0 degrees**.

(c) At 0.8 R: with twelve 0.8¹² = 0.069, so **+1.4 and −1.3 degrees**. With six rods A is 40 and 0.8⁶ = 0.262: **+12.2 and −9.3 degrees**. *The same heat, half the number of rods, and eight times as uneven.*

{% include figure.html name="cx-rods" caption="A walk round the mirror, 24 centimetres from the middle: how many degrees it is warmer or colder than the mean." %}

(d) With r = R − d is $$(r/R)^N = e^{N\ln(1-d/R)}$$, about $$e^{-Nd/R}$$. The spacing is s = 2πR/N, so N/R = 2π/s, and that gives **$$e^{-2\pi d/s}$$**. One spacing away from the rods it is $$e^{-2\pi}$$ = 0.002. **Rule: stay one spacing away from the rods, and you do not notice them one by one.** It is the rule of the tubes over the seedlings (lesson 18.8), bent into a ring.

(e) The broken field is the old one minus one rod, so plus A ln $$\lvert z-p\rvert$$. The old one is even to 0.01 degrees. The two places have the distances R/2 and 3R/2 from the dead rod: 20 ln(½ : 3/2) = −20 ln 3 = **22 degrees colder** on the side of the dead rod. *Twelve rods are good only together.* The symmetry has done all the work, and it is gone with a single rod. So an oven like this needs a thermometer, or a warning lamp for each rod.

**Check.** In the middle itself $$z^{12}$$ is 0 and the difference 0 ✓. On the ring at a rod it is 1 − 1 = 0, and the logarithm is infinite, as at every thin rod ✓.

**Answer:** (a) −A ln $$\lvert z^{12}-R^{12}\rvert$$. (b) 0.005 degrees; +6.6 and −5.0. (c) +1.4/−1.3 against +12.2/−9.3. (d) One spacing away the rods are no longer seen. (e) 22 degrees.

</details>

**19.** *The camera that must not shake.* Levi films from a car. A motor holds the camera level, and it answers the more strongly, the larger a knob K is turned. A disturbance goes like $$e^{st}$$, where s is a zero of

$$p(s) = s^4 + 2s^3 + 6s^2 + 5s + K$$

(time in tenths of a second). With small K the picture swims. With large K the camera begins to rattle by itself. Up to which K can Levi go?

- (a) When does the camera calm down? Say it with the places of the four zeros.
- (b) Walk up the imaginary line, s = iy from y = 0 to ∞. By which angle does the arrow s − a turn if a is a real zero left of the line? If it is right of it? And a pair a, $$\bar a$$ together?
- (c) So by how many quarter turns must the arrow p(iy) turn if all is calm?
- (d) Write p(iy) as real and imaginary part. For K = 4 follow the arrow from y = 0 to ∞. Is the camera calm?
- (e) Up to which K does it stay calm? How does the camera rattle at this limit?
- (f) What does the arrow do for K = 12, and how many zeros are on the wrong side?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Not "where are the zeros", but "are they all on one side": count turns and do not search (lesson 18.7).

(a) $$e^{st}$$ dies out if the real part of s is negative. So **all four zeros must lie left of the imaginary line.**

(b) For a real a on the left the arrow iy − a points to the right at first, and in the end straight up: **+90 degrees**. For a on the right it points to the left at first and then up: **−90 degrees**. For a pair on the left the two arrows are mirror images at first, so their angles cancel, and in the end both point up: together **+180**. For a pair on the right **−180**. So each zero on the left counts +90 and each on the right −90.

(c) **Four quarter turns to the left**, one for each zero.

(d) s² = −y², s³ = −iy³, s⁴ = y⁴:

$$\begin{aligned} \text{real part:}\quad & y^4 - 6y^2 + K \\[4pt] \text{imaginary part:}\quad & 5y - 2y^3 = y\,(5-2y^2) \end{aligned}$$

For K = 4: at y = 0 the arrow is 4, to the right. The imaginary part is positive up to y² = 2.5. The real part becomes 0 at y² = 0.76, so there the arrow points **up**. At y² = 2.5 the imaginary part is 0 and the real part 6.25 − 15 + 4 = −4.75: **to the left**. Then the imaginary part is negative, and at y² = 5.24 the real part is 0 again: **down**. In the end y⁴ wins: **to the right**. Up, left, down, right: **four quarter turns, and it is calm.** Nobody has solved the equation of the fourth degree.

(e) The order up, left, down, right needs a negative real part at y² = 2.5: 6.25 − 15 + K < 0, so **K < 8.75** (and K > 0, or a zero sits at 0 or right of it). At K = 8.75 the arrow goes *through* 0 at y = √2.5 = 1.58. So there is a zero exactly on the line, and the camera swings for ever with 2π/1.58 = 4.0 tenths of a second: **two and a half times in a second**.

(f) For K = 12 the real part at y² = 2.5 is +3.25, and y⁴ − 6y² + 12 is never 0, because 36 − 48 is negative. The arrow goes up a little, comes back to the right, goes down a little and comes back: **no turn at all**. Four zeros and the sum 0: two on the left and **two on the wrong side**.

{% include figure.html name="cx-camera" caption="The way of p(iy) for K = 4 and for K = 12, from y = 0 on. The first goes round 0, the second passes it on the wrong side." %}

**Check.** At K = 8.75: p = (s² + 2.5)(s² + 2s + 3.5). Multiplied out: s⁴ + 2s³ + 6s² + 5s + 8.75 ✓.

**Answer:** (a) All zeros on the left. (b) +90, −90; +180 for a pair on the left. (c) Four to the left. (d) Yes. (e) K < 8.75; it swings 2.5 times a second. (f) No turn; two.

</details>

**20.** *The ditch that nobody dug.* Cato measures a low round hill. The height is, in units of 100 metres to the side and with 20 metres at the top,

$$h(x) = \frac{20}{1+x^2}$$

but Cato does not know this formula. There are only measured points, and a program lays *the* polynomial through all of them. With points at −5, −3, −1, 1, 3, 5 the map shows a shallow ditch at the foot of the hill. "I need more points", says Cato, and takes eleven, at −5, −4, … up to 5. Now a tower 39 metres high stands in the flat meadow.

- (a) The product $$\omega(x) = (x^2-1)(x^2-9)(x^2-25)$$ is 0 at the six points. Show that $$p(x) = \dfrac{20}{1+x^2}\left(1 - \dfrac{\omega(x)}{\omega(i)}\right)$$ is this polynomial for the six points. *Hint: when is the division without a rest?*
- (b) How high is the map at x = 0 and at x = 4? How high is the hill there?
- (c) For the eleven points take $$\omega(x) = x(x^2-1)(x^2-4)\cdots(x^2-25)$$ and $$1 - \tfrac{x\,\omega(x)}{i\,\omega(i)}$$ in the bracket. What does the map show at x = 4.5?
- (d) The hill has no bad place on the whole line. Who digs the ditch?
- (e) What should Cato do? Name two ways.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A smooth function, more points, and a worse result. As with a list that fails too early, look for a nail beside the line (lesson 18.6).

(a) At the six points ω is 0, so p has the right heights there. Is p a polynomial? The bracket is a polynomial of the sixth degree, and it is 0 at x = i, for there ω(x)/ω(i) = 1. ω contains only x², so ω(−i) = ω(i), and it is 0 at −i as well. So the bracket can be divided by (x − i)(x + i) = 1 + x² without a rest. What is left has the degree 4, and six points need at most degree 5. There is only one such polynomial ✓.

(b) ω(i) = (−2)(−10)(−26) = −520.

At 0: ω = −225, the bracket is 1 − 225/520 = 0.567, so the map shows **11.3 metres** instead of 20. The top is cut off.

At 4: ω = 15 · 7 · (−9) = −945, the bracket is 1 − 945/520 = −0.817, and 20/17 · (−0.817) = **−0.96 metres** instead of 1.18. That is the ditch.

(c) iω(i) = i · i · (−2)(−5)(−10)(−17)(−26) = 44,200. At 4.5: xω(x) = 20.25 · 19.25 · 16.25 · 11.25 · 4.25 · (−4.75) = −1,438,600. The bracket is 1 + 32.5 = 33.5, and 20/21.25 · 33.5 = **31.6 metres**, instead of 0.94. A little farther out, at 4.7, it is 39.

{% include figure.html name="cx-ditch" caption="The hill, and the polynomials through six and through eleven of its points." %}

(d) **The nails at i and −i**, 100 metres "beside" the line. The mistake is the hill times ω(x)/ω(i), for the eleven points also times x/i, and $$\lvert\omega(x)\rvert$$ is the product of the distances from x to all points. From i this product is 44,200, from 4.5 it is 320,000: the end of the row is *farther away from the points*, taken all together, than the nail is. With each new point in the same row the ratio grows. *(For very many evenly spaced points the border crosses the imaginary axis at 2.63. A nail that is nearer than that spoils the ends.)* So a wider hill, with its nails at ±3i, would have made hardly any trouble.

(e) **Put the points closer at the ends**, so that the product of distances is no longer large there. Or **do not lay one polynomial through everything**, but short pieces, each through a few neighbours, that join smoothly (such a curve is called a spline). And before anything else: a map that shows a tower where the eye sees a meadow is wrong, however exactly it goes through every point.

**Check.** At x = 3 the hill has 2 metres, and with six points ω(3) = 0, so the map has 2 metres as well ✓.

**Answer:** (b) 11.3 m instead of 20; −0.96 m instead of 1.18. (c) 31.6 m instead of 0.94. (d) The nails ±i. (e) More points at the ends, or short pieces.

</details>

**21.** *Two whirls in the pool.* Dip a dinner plate half into the still water of a pool, push it forward and pull it out. Two small whirls remain. They have dark shadows on the ground and travel through the whole pool, side by side. A whirl at the point p makes the water move with

$$u - iv = \frac{\Gamma}{2\pi i\,(z-p)}$$

- (a) How fast is the water at the distance r from the whirl, and which way does it go? What is the integral of u − iv round it?
- (b) A whirl does not move itself, but it is carried by the other one. Two whirls with Γ and −Γ have the distance d. How do they move?
- (c) Nils has whirls that are 20 centimetres apart. They need 40 seconds for 3 metres. How large is Γ?
- (d) What would the two do if both turned to the left?
- (e) Now they swim straight towards the wall. At the wall no water can go through. Which two more whirls do you put behind the wall, so that this is right?
- (f) Put the wall on the line y = 0 and the middle between the whirls on x = 0. One whirl is at (x, y), and the calculation gives $$x' = \tfrac{\Gamma}{4\pi}\cdot\tfrac{x^2}{y\,(x^2+y^2)}$$ and $$y' = -\tfrac{\Gamma}{4\pi}\cdot\tfrac{y^2}{x\,(x^2+y^2)}$$. Show that $$\tfrac1{x^2}+\tfrac1{y^2}$$ does not change. How near do they come to the wall, and what do they do then?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** One over z − p with a number in front of it: a nail with a tag. And "no water through the wall" is a mirror (lesson 18.2).

(a) The size is **Γ/(2πr)**. East of p, z − p = r, and u − iv = −iΓ/(2πr), so v is positive: up, **round to the left**. The loop brings 2πi · Γ/(2πi) = **Γ**, on every ring round it.

(b) Each one moves with Γ/(2πd), at right angles to the line between them. The left one, −Γ, turns to the right, and at the place of its neighbour it pushes *down*. The right one, Γ, turns to the left and pushes the left one down too. **Both go the same way, side by side, straight on**, with the speed Γ/(2πd).

(c) The speed is 0.075 metres in a second. Γ = 2π · 0.2 · 0.075 = **0.094 square metres in a second**.

(d) Then the pushes go in opposite directions. **They go round each other**, on a circle with the radius 10 centimetres. One round takes 2π · 0.1/0.075 = **8.4 seconds**.

(e) **Mirror images**, one behind the wall for each whirl, turning the other way. On the wall the up and down parts of a whirl and its image cancel. So the wall can be left out, and there are four whirls.

(f) Differentiate along the way:

$$\begin{aligned} &-\frac{2x'}{x^3}-\frac{2y'}{y^3} \\[8pt] &= -\frac{\Gamma}{2\pi(x^2+y^2)}\left(\frac{1}{xy}-\frac{1}{xy}\right) = 0 \end{aligned}$$

Far from the wall y is huge and x = d/2 = 10 cm. So $$\tfrac1{x^2}+\tfrac1{y^2} = \tfrac{1}{b^2}$$ with b = 10 cm for ever. When x gets large, y goes to b: **they never come nearer than 10 centimetres.** There they part, and each runs along the wall by itself, one to the left and one to the right, pushed by its own mirror image.

{% include figure.html name="cx-whirls" caption="The way of the two whirls towards the wall." %}

The same happens below every large aircraft that lands. Its two whirls sink, and the ground is the wall. *They part and drift to the sides, perhaps onto the next runway*, and that is one reason why the tower lets time pass between two landings.

**Check.** Far along the wall a whirl and its image are 2b = 20 cm apart, so the speed is again Γ/(2π · 0.2) = 7.5 centimetres in a second ✓. And the formula: for large x, x′ goes to Γ/(4πb), the same ✓.

**Answer:** (a) Γ/(2πr), to the left; Γ. (b) Side by side, straight on, Γ/(2πd). (c) 0.094 m²/s. (d) Round each other, 8.4 s. (e) A mirror image of each, turning the other way. (f) To 10 cm; then they part along the wall.

</details>

**22.** *A hundred coin tosses.* Mona tosses a coin a hundred times and writes +1 for heads and −1 for tails. Then Mona makes the most senseless polynomial there is, with these numbers in front of the powers:

$$p(z) = \pm z^{99} \pm z^{98} \pm \dots \pm z \pm 1$$

It has 99 zeros in the plane. Chance has made it, so they should lie about without any order. Mona lets a computer draw them, and gets a ring.

- (a) Show with a leash that no zero has a size of 2 or more, whatever the coin did.
- (b) Show that none has a size of ½ or less. *Hint: w = 1/z.*
- (c) What is the product of all 99 zeros, in size?
- (d) The mean of $$\ln\lvert e^{i\theta} - a\rvert$$ over the ring is 0 for $$\lvert a\rvert$$ < 1 and ln $$\lvert a\rvert$$ for $$\lvert a\rvert$$ > 1. Prove it with a mean value.
- (e) So the mean of ln $$\lvert p\rvert$$ over the ring is the sum of ln $$\lvert a\rvert$$ over all zeros outside. Show with the energy law that it is at most ½ ln 100. How many zeros can have a size of 1.5 or more?
- (f) What about those with a size of 2/3 or less? Which share of the zeros is in between at least?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** One power against a sum of all the smaller ones: a leash (lesson 18.7). And from (d) on, a mean over a ring of something with a slope (lesson 18.5).

(a) For $$\lvert z\rvert$$ = r > 1 the rest has at most the size $$1 + r + \dots + r^{98} = \dfrac{r^{99}-1}{r-1}$$. For r ≥ 2 this is at most r⁹⁹ − 1, which is less than r⁹⁹. The first term cannot be cancelled. **No zero there.**

(b) Divide p by z⁹⁹ and put w = 1/z. That is again such a polynomial, with the signs in the opposite order. So $$\lvert w\rvert$$ < 2, and **$$\lvert z\rvert$$ > ½**.

(c) The product of all zeros is, up to the sign, the last number over the first one: **1**. *The zeros outside and those inside balance each other.*

(d) For $$\lvert a\rvert$$ > 1 the function ln(z − a) has a slope in the whole disc of radius 1, for its nail and its seam can stay outside. Its real part in the middle is ln $$\lvert a\rvert$$, and that is the mean of the rim ✓. For $$\lvert a\rvert$$ < 1 write $$\lvert e^{i\theta}-a\rvert = \lvert 1-ae^{-i\theta}\rvert = \lvert 1-\bar a e^{i\theta}\rvert$$. Now ln(1 − $$\bar a$$z) has a slope in the disc, and in the middle it is ln 1 = 0 ✓. (For a zero on the ring itself the mean is 0 as well.)

(e) The mean of a logarithm is at most the logarithm of the mean (lesson 9.10: the curve bends down). And the mean of $$\lvert p\rvert^2$$ over the ring is the sum of the squares of all numbers in front, 100. So

$$\begin{aligned} \text{mean of }\ln\lvert p\rvert &= \tfrac12\,\text{mean of }\ln\lvert p\rvert^2 \\[4pt] &\le \tfrac12\ln 100 = 2.30 \end{aligned}$$

Each zero with a size of 1.5 or more brings at least ln 1.5 = 0.405 to this sum, and no zero outside takes anything away. 2.30/0.405 = 5.7: **at most 5 zeros**.

(f) With w = 1/z the same: **at most 5** have a size of 2/3 or less. So **at least 89 of the 99**, nine out of ten, lie between 0.67 and 1.5, *for every row of tosses, not only for most of them*. And with more tosses the ring gets narrower, because ln n grows so slowly.

{% include figure.html name="cx-coins" caption="The 99 zeros of one such row of tosses. The two dashed circles have the radii 2/3 and 3/2." %}

**Check.** The simplest row, a hundred times heads: p = (z¹⁰⁰ − 1)/(z − 1), and its zeros are the hundredth roots of 1 without the 1 itself. All 99 lie exactly on the ring ✓.

**Answer:** (a) r⁹⁹ is larger than the rest. (b) The same for 1/z. (c) 1. (d) Mean value of ln(z − a) or ln(1 − $$\bar a$$z). (e) At most 5. (f) At most 5; at least 89 of 99.

</details>

**23.** *The pedal that swooshes.* Enzo has built a pedal for an electric guitar. In it runs a little program with one number a between 0 and 1. From the incoming values x it makes the outgoing values y:

$$y_n = -a\,x_n + x_{n-1} + a\,y_{n-1}$$

Enzo plays through it and hears: nothing special. The guitar sounds as before. "It does not work." Then Enzo sends the sound through *four* such steps in a row and adds the untouched sound. Now it swooshes like a jet plane when the foot moves a.

- (a) A wave that goes on by the angle φ with every value is zⁿ with $$z = e^{i\varphi}$$. By which number H(z) does one step multiply it?
- (b) Show that $$\lvert H\rvert$$ = 1 on the ring of radius 1. Why does Enzo hear nothing?
- (c) Where are the zero and the nail of H? How often does the arrow H turn when z goes once round the ring?
- (d) Four steps and the untouched sound: 1 + H⁴. For how many frequencies between 0 and half of the rate is this 0?
- (e) One can show that H has the angle −2 arctan$$\left(\tfrac{1+a}{1-a}\tan\tfrac{\varphi}{2}\right)$$. Which frequencies are missing for a = 0.8, and which for a = 0.9, at 44,100 values in a second?
- (f) How many holes does a pedal with six steps have?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A rule that adds and does not look at the clock gives each wave a number (lesson 17.3). Here the number is a fraction in z, with one zero and one nail, and "how many holes" is a count of turns.

(a) One value earlier means divided by z. H = −a + 1/z + aH/z, so

$$H(z) = \frac{1/z - a}{1 - a/z} = \frac{1-az}{z-a}$$

(b) On the ring 1/z is the same as $$\bar z$$. So the top is $$\bar z - a$$ and the bottom 1 − a$$\bar z$$ = $$\bar z\,(z-a)$$. The size of the top is $$\lvert z-a\rvert$$, because a is real, and that of the bottom is $$\lvert z-a\rvert$$ too. **$$\lvert H\rvert$$ = 1.** Every wave keeps its size and only gets later, each by another time. The ear hears sizes, and hardly notices such small delays.

(c) The zero is 1/a, *outside*, and the nail is a, *inside*. Zeros minus nails inside: 0 − 1 = −1. **One turn to the right.** On the way from φ = 0 to φ = π, half of the ring, it is by the mirror half a turn.

(d) H⁴ turns four times as fast: from 0 to half of the rate by four half turns, so from the angle 0 to −4π. 1 + H⁴ is 0 where H⁴ = −1, so at −π and at −3π: **two holes**. *The number of the holes was settled by counting nails, before anybody had calculated a frequency.*

(e) H must have the angle −π/4 and −3π/4. So $$\tan\tfrac\varphi2 = \tfrac{1-a}{1+a}\tan\tfrac\pi8$$ or with $$\tan\tfrac{3\pi}8$$, that is 0.4142 and 2.4142.

- a = 0.8: the factor is 1/9. φ = 0.0920 and 0.5242. The frequency is φ/2π · 44,100: **646 and 3,679 hertz**.
- a = 0.9: the factor is 1/19. **306 and 1,774 hertz**.

When the foot moves a, two holes glide through the sound. That is the swoosh.

(f) H⁶ goes from 0 to −6π, with −π, −3π and −5π on its way: **three holes**. One for each two steps.

**Check.** At φ = 0, H is (1 − a)/(1 − a) = 1, and at φ = π it is (1 + a)/(−1 − a) = −1 ✓. A trap: exchange zero and nail, so that the nail is at 1/a. The size on the ring is still 1. But then y grows without end, for the nail outside belongs to a power that grows. *What a tool does to waves does not say whether it is stable.*

**Answer:** (a) (1 − az)/(z − a). (b) It changes only the times. (c) Zero 1/a, nail a; one turn to the right. (d) Two. (e) 646 and 3,679 Hz; 306 and 1,774 Hz. (f) Three.

</details>

**24.** *One integral and three old friends.* The function $$\Gamma(s) = \int_0^\infty t^{s-1}e^{-t}\,dt$$ of lesson 10.14 carries on the factorials: Γ(n + 1) = n!. Values between the whole numbers seemed out of reach there. One formula of lesson 18.8, with the seam, opens them:

$$\int_0^\infty\frac{x^{s-1}}{1+x}\,dx = \frac{\pi}{\sin\pi s}\qquad(0<s<1)$$

- (a) Write Γ(s)Γ(1 − s) as a double integral over t and u. Put t = ux in the inner one, and show that the product is π/sin πs.
- (b) First friend: put s = ½. What is Γ(½), and which famous area is it?
- (c) Second friend: show that $$\int_0^\infty\frac{du}{1+u^n} = \frac{\pi/n}{\sin(\pi/n)}$$. Where have you met it on this page?
- (d) Third friend: the ring of the twelve rods. Show that $$\sin\tfrac{\pi}{n}\sin\tfrac{2\pi}{n}\cdots\sin\tfrac{(n-1)\pi}{n} = n/2^{n-1}$$. What is $$\Gamma(\tfrac1n)\,\Gamma(\tfrac2n)\cdots\Gamma(\tfrac{n-1}n)$$?
- (e) The formula of (a) can be used to *define* Γ for all other s. Where are its nails then, and which tags do they carry? Has Γ a zero anywhere?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A product of two integrals is a double integral, and then one looks for a variable that separates them, as for the bell in lesson 13.13.

(a) $$\Gamma(s)\Gamma(1-s) = \int_0^\infty\!\int_0^\infty t^{s-1}u^{-s}e^{-t-u}\,dt\,du$$. With t = ux and dt = u dx all powers of u cancel, for (s − 1) − s + 1 = 0:

$$\begin{aligned} &\int_0^\infty x^{s-1}\int_0^\infty e^{-u(1+x)}\,du\,dx \\[8pt] &= \int_0^\infty\frac{x^{s-1}}{1+x}\,dx = \frac{\pi}{\sin\pi s} \end{aligned}$$

This is the **mirror formula**. It ties the value at s to that at 1 − s.

(b) Γ(½)² = π/1, so **Γ(½) = √π**. With t = x² it is $$2\int_0^\infty e^{-x^2}dx$$: the area under the bell, for the third time and from a new side.

(c) x = uⁿ, dx = nuⁿ⁻¹ du, s = 1/n: $$x^{s-1}dx = u^{1-n}\,n\,u^{n-1}du = n\,du$$. So n times the integral is π/sin(π/n) ✓. For n = 3 it is 1.209, **the clock of the painter's rags** in Problem 3.

(d) With $$w = e^{2\pi i/n}$$ is $$z^n - 1 = (z-1)(z-w)\cdots(z-w^{n-1})$$. Divide by z − 1 and put z = 1. On the left stands 1 + 1 + … + 1 = n. On the right stand the distances from 1 to the other roots, and $$\lvert 1-w^k\rvert = 2\sin\tfrac{\pi k}{n}$$. So n is $$2^{n-1}$$ times the product of the sines ✓.

Now take the product of all Γ twice, once forwards and once backwards, and pair s = k/n with 1 − s:

$$\left(\Gamma(\tfrac1n)\cdots\Gamma(\tfrac{n-1}n)\right)^2 = \frac{\pi^{n-1}}{n/2^{n-1}} = \frac{(2\pi)^{n-1}}{n}$$

So the product is $$\dfrac{(2\pi)^{(n-1)/2}}{\sqrt n}$$.

(e) Γ(s) = π/(sin πs · Γ(1 − s)). For s = 0, −1, −2, … the sine is 0 and Γ(1 − s) = (−s)! is not. So the **nails are at 0, −1, −2 and so on**. Top over slope at s = −m: the slope of the sine is π cos(πm) = π(−1)ᵐ, so the tag is $$\dfrac{(-1)^m}{m!}$$.

A zero? π/sin πs is nowhere 0. So Γ(s) could be 0 only where Γ(1 − s) is infinite, that is at s = 1, 2, 3, …, and there it is a factorial. **Γ has no zero.** So 1/Γ has a slope everywhere, without a single nail.

**Check.** (d) for n = 2: Γ(½) = √(2π)/√2 = √π ✓. (e) near 0: Γ(s) = Γ(s + 1)/s, about 1/s, with the tag 1 = 1/0! ✓.

**Answer:** (a) π/sin πs. (b) √π, the area of the bell. (c) By x = uⁿ; Problem 3. (d) $$(2\pi)^{(n-1)/2}/\sqrt n$$. (e) At 0, −1, −2, …, with the tags (−1)ᵐ/m!; no zero.

</details>

## After the twenty-four

Look at the list in "How to work" again and count how often you had to do an integral by hand. Hardly ever. Nearly every solution began with a drawing of the plane, and the drawing had the answer in it: a nail beside the road, a corner that a power makes flat, twelve rods that are the roots of one short polynomial, an arrow that goes round four times.

Then look at what went wrong for you, and sort it.

- **You took a balance for an emptiness.** A loop that brings 0, an arrow that does not turn, a cable that is not heard. (Problems 2, 13, 15 and 16.)
- **You looked for the trouble only on the real line.** The ferry and the hill were smooth, and their nails stood beside the road. (Problems 9, 13 and 20.)
- **You used a rule where the slope was missing.** A bar, a size, a seam, a single point. (Problems 13 and 16.)
- **You used a size from the real line in the plane.** The sine is at most 1 there and nowhere else. (Problems 13 and 16.)
- **You read a "no" out of a leash that was too long.** It can only say yes. (Problem 6.)
- **You measured the wrong angle, or averaged over the wrong thing.** (Problems 7 and 11.)
- **You counted the turns of the wrong arrow.** The way and its direction are two different arrows. (Problem 4.)
- **You forgot to ask what the model leaves out.** A flat place under rain, a sea with a bottom, bites that come in groups, one dead rod. (Problems 5, 10, 17 and 18.)

One thing runs through all of it. *A function with a slope cannot keep a secret.* It tells its inside on its rim, its future in its nails, and its number of zeros on a walk round the block. In the lab two papers make their living from this. One asks when a machine that listens to itself begins to howl. The other gets hold of a number for which no quick exact way is known, by making sure that no nail is near.
