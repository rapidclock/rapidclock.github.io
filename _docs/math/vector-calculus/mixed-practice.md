---
title: "Stage 16 Mixed Practice"
description: "Twenty-four problems from the whole stage on vector calculus, in no order and without labels, each with a complete solution. The start of a marathon, a vacuum cleaner that cannot suck out a candle, a cow under a tree in a thunderstorm, a glacier that gives a rucksack back, a tent roof without puddles, a leak that a plane finds, a cave under a building plot and a lake that breathes. Nobody says whether to count along or across. You practise the look that comes first, and you often find that you need no integral at all."
kind: practice
level: Beginner
time: 5 h
math: true
prereqs:
  - /math/vector-calculus/maxwells-equations/
next:
  - /math/vector-calculus/paper-lab/
---

A lesson on flux has flux problems, and its title gives the method away. Outside, a candle goes out when you blow at it and stays alight when you suck at it, and nobody says "count across a closed skin". Choosing is a skill of its own, and one learns it only where nobody has chosen before.

This page has twenty-four problems from all seven lessons, in no order.

## How to work

The four moves stay the same, in writing:

1. **Asked.** A total along a way, a total across a skin, a total over a region, or something about one place? In which unit?
2. **Plan.** Draw the arrows first, if only five of them. Then go down this list:
   - **Along a way.** Is there a height? Then only the two ends count. Is the way closed? Then look at the bracket inside. Is it neither? Walk the way in steps.
   - **Across a surface.** Is the skin closed? Then only the sources inside count. Is it open? Perhaps another skin with the same rim is easier. (That is allowed only if nothing is made or lost between the two.)
   - **Symmetry.** Does everything look the same from all sides? Then the count is strength times area, and you can solve for the strength.
   - **A hole or one bad point.** Is the field broken somewhere inside? Then go round the bad place, and do not walk over it.
   - **Something flows and is kept.** Write the budget: what comes in, what goes out, what is made, what is stored.
   - **A jump that moves.** Jump of the flow over jump of the stock.
   - **At one place.** Growing along itself, turning across itself, middle against the neighbours.
   - **Nothing fits.** Cut the way or the skin into pieces and add up.
3. **Work.** Say before you calculate which sign the answer should have, and roughly how large it should be.
4. **Close.** Test the units. Then ask: *is the skin really closed, and is the field really defined everywhere inside?*

Every solution opens with a line called **Recognise it**. It says what in the wording gives the method away. Read it even where you were right.

Do them in two sittings of twelve.

## Problems 1 to 12

**1.** *The shortest way.* For each of these there is a way that needs hardly any work. Say which, and give the result.

- (a) The work of **F** = (y, x) along a long spiral from (0, 0) to (2, 3).
- (b) The total of (x² − y, y² + x) once round the circle with the radius 3, against the clock.
- (c) The flow of (x, y, z) out of a cube with sides of 2. Nobody tells you where the cube stands.
- (d) The flow of ∇ × **G** upwards through a tent whose rim is a circle on the ground. **G** is known everywhere.
- (e) The mean of f = xy + z over the skin of a ball round (1, 2, 3).
- (f) The flow of **r**/r³ out of a potato that has the origin inside. Here **r** = (x, y, z), and r is its length.
- (g) The total of x² + y² along a wire that is bent to the circle x² + y² = 4. (It is a price per metre and not a push.)
- (h) The total of (−y, x)/(x² + y²) once round a long ellipse about the origin, against the clock.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Ask in this order: along or across? Closed or open? Is there a bad point inside?

(a) Along, and open. **Is there a height?** Yes: xy has the slopes y and x. So only the ends count: 2 · 3 − 0 = **6** (lesson 16.2).

(b) Along, and closed. **The bracket** is 1 − (−1) = 2 everywhere. Twice the area: **18π** (lesson 16.5).

(c) Across, and closed. **The divergence** is 3 everywhere, so 3 · 8 = **24**. It does not matter where the cube stands (lesson 16.5).

(d) Across, and open, but what flows is a curl. **Walk along the rim** with **G**, or take the flat floor instead of the tent. Both have the same rim (lesson 16.5).

(e) A mean over a ball: **the middle**, if the Laplacian is 0. It is, for xy and for z. So f(1, 2, 3) = 2 + 3 = **5** (lessons 16.3 and 16.5).

(f) Across, and closed, with **one bad point**. Outside of the origin the divergence is 0, so you may shrink the potato to a small ball. On a ball the strength is 1/r² and the area 4πr²: **4π** (lesson 16.4).

(g) A price per metre. No theorem is needed: on the circle the price is always 4. Price times length: 4 · 4π = **16π** (lesson 16.2).

(h) Along, and closed. The bracket is 0 wherever the field is defined. But the origin is **a hole**. The field counts how far you turn round it: once, so **2π** (lesson 16.2).

**Check.** (b) by foot: on the circle x = 3 cos t, y = 3 sin t. The parts with x² and y² belong to heights and give 0. The rest is −y dx + x dy = 9 dt, and 9 · 2π = 18π ✓.

**Answer:** (a) 6. (b) 18π. (c) 24. (d) The rim, or the flat floor. (e) 5. (f) 4π. (g) 16π. (h) 2π.

</details>

**2.** *The start of the marathon.* 10,000 runners stand behind the start, 25 on each metre of the road. The gun goes off. In front, people begin to run, and then there are only 5 runners on each metre, at 2.5 metres per second. Whoever still stands has to wait until there is room.

- (a) The border between those who stand and those who run moves backwards through the crowd. How fast?
- (b) Kim stands 300 metres behind the start. When can they begin to run? When do they cross the line?
- (c) After how many minutes is the last runner over the line?
- (d) The town wants the road free after 10 minutes. Somebody proposes that all stand closer together, 40 on a metre. Does it help? What would?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Runners are neither made nor lost, and two regions with different crowds meet at a border. That is a jump that moves: jump of the flow over jump of the stock (lesson 16.6).

(a) Standing: 25 per metre, flow 0. Running: 5 per metre, flow 5 · 2.5 = 12.5 per second.

$$c = \frac{0 - 12.5}{25 - 5} = -0.625$$

The border goes **backwards with 0.625 metres per second**, slower than a stroll.

(b) It reaches Kim after 300/0.625 = **480 seconds**. Then they run 300 metres in 120 seconds, and cross the line after 600 seconds, that is **10 minutes** after the gun.

(c) 25 on a metre are 400 metres of people. The last one waits 640 seconds and runs for 160: **800 seconds**, about 13 minutes.

(d) **No.** Over the line go 12.5 runners per second, whatever happens behind. 10,000 of them need 10,000/12.5 = 800 seconds. If they stand closer, the crowd is shorter, but the border goes more slowly. Only the flow counts. For 10 minutes one needs 10,000/600 = 16.7 a second: a wider road at the start, or faster runners in front.

{% include figure.html name="vm-start" caption="Time runs upwards. The slanted border goes back through the crowd. Kim stands until it arrives, and then runs to the line." %}

**Check.** In front of Kim stand 300 · 25 = 7,500 runners. They need 7,500/12.5 = 600 seconds to cross ✓. *You do not need the border for this at all.* Count who is in front of you, and divide by the flow at the door. That works for every queue.

**Answer:** (a) 0.625 m/s backwards. (b) After 8 minutes; after 10 minutes. (c) 800 seconds. (d) No; only a larger flow over the line.

</details>

**3.** *Six pictures, three questions.* Each picture shows a flat field. (It looks the same in every layer above and below the page.) No formula is given.

{% include figure.html name="vm-six" caption="Six fields. In pictures 5 and 6 the length of the arrows matters: in 5 they grow to the right, and in 6 they get shorter outwards." %}

For each picture, answer:

- (a) Can it be the flow of water that is neither poured in nor drained in the picture?
- (b) Can it be an electric field **E** in a world where nothing changes?
- (c) Can it be a magnetic field **B**?

If the answer is yes, say what else must be there.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** All three questions ask for only two things: *does it spread?* and *does it turn?* Water that is kept has divergence 0. A resting **E** has curl 0. **B** has divergence 0, always.

| | spreads | turns | water | **E** | **B** |
| --- | --- | --- | --- | --- | --- |
| 1 | yes | no | no | yes | no |
| 2 | no | yes | yes | no | yes |
| 3 | no | no | yes | yes | yes |
| 4 | no | yes | yes | no | yes |
| 5 | yes | no | no | yes | no |
| 6 | middle | no | middle | yes | no |

**Picture 1**, straight out and longer outwards: arrows begin everywhere. As **E** it needs charge at every place. **Picture 2**, the wheel: as **B** it needs a current through every place, as inside a thick wire. **Picture 3**, the saddle: it neither spreads nor turns. Everything is allowed, and nothing has to be there. The charges or currents that make it are outside of the picture.

**Picture 4**, all arrows level, longer towards the top and turned round below: *a cork in it turns*, although no arrow is bent. So it is no resting **E**. As **B** it needs a current. **Picture 5**, all arrows to the right, and growing: more goes out of a small box on the right than comes in on the left. It spreads, although the arrows are parallel.

**Picture 6**, out of the middle and falling with 1/r: only the middle is a source. As **E** it is a charged wire, seen from its end. As water it is a tap in the middle, and without the middle the answer would be yes. As **B** it is forbidden, because of this one point.

**How to notice.** Whoever looks only at the *direction* of the arrows gets 4 and 5 wrong. Look at the neighbours: does the arrow grow along itself, or across itself?

**Check.** Formulas for the six are (x, y), (−y, x), (x, −y), (y, 0), (x + 2, 0) and (x, y)/r². The divergences are 2, 0, 0, 0, 1 and 0 outside of the origin. The curls are 0, 2, 0, −1, 0 and 0 ✓.

**Answer:** (a) 2, 3, 4, and 6 only without its middle. (b) 1, 3, 5, 6. (c) 2, 3, 4.

</details>

**4.** *Why can you not suck out a candle?* You can blow out a candle at arm's length. But a vacuum cleaner that pulls as hard as you like does nothing to it, unless you go very close. The cleaner moves 35 litres of air per second through a hose with an opening of 3.5 centimetres.

- (a) How fast is the air in the opening? How fast is it 20 centimetres in front of the opening?
- (b) A dead spider flies up when the air passes it with 2 metres per second. From how far away can it be sucked in, with the open hose held in free air?
- (c) What changes if you hold the hose through a large flat board, or a wide nozzle, so that no air can come from behind?
- (d) On the other side the cleaner blows out the same 35 litres, let us say through an equally large opening. You feel it from two metres away. Does this contradict the count?
- (e) The hood over a kitchen stove moves 400 cubic metres an hour. How fast is the air 60 centimetres below it? What does the hood really do?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Air is neither made nor lost, so the same 35 litres go through *every* closed skin round the opening. And the air comes from all sides. That is symmetry: strength times area.

(a) The opening has 0.000962 square metres. 0.035/0.000962 = **36 metres per second**. At a distance of 20 centimetres the skin is a ball with 4π · 0.2² = 0.503 square metres. (The hose takes away a small piece of it. Forget it.) 0.035/0.503 = **0.07 metres per second**. You would not feel it.

(b) 4πr² · 2 = 0.035 gives r² = 0.00139 and r = 0.037. **Under 4 centimetres.**

(c) Now the skin is only half a ball. At the same distance the air is **twice as fast**, and the spider flies from √2 times as far, 5.3 centimetres. *This is the whole secret of a wide nozzle:* it does not pull harder, it forbids the air from behind.

(d) **No.** The count says only that 35 litres go through the skin *in all*. When air is sucked in, it comes from everywhere. When it is blown out, it has a direction and keeps it. It leaves as a jet, through a small piece of the skin, and is still fast there. Measurements say that in the middle of such a jet the air still has the share 6 · (width of the opening)/(distance) of its first speed. So it falls only with 1/r. At one metre the share is 6 · 0.035 = 0.21, which makes 7.6 metres per second. *The symmetry was an additional assumption, and it holds for one direction only.*

(e) 400 cubic metres an hour are 0.111 a second. The hood has a wide edge, so take half a ball: 2π · 0.6² = 2.26 square metres. 0.111/2.26 = **5 centimetres per second**. Hot steam rises several times as fast by itself. So the hood does not pull the steam up. *It takes away what has come up to it.* If you open a window beside the stove, a draught of 30 centimetres per second carries the steam past the hood.

{% include figure.html name="vm-hose" caption="The same amount of air in both pictures. On the left it comes from all sides, on the right it leaves in one direction." %}

**Check.** (a) From the opening to 20 centimetres the area grows from 0.000962 to 0.503, by 523. And 36.4/523 = 0.07 ✓.

**Answer:** (a) 36 and 0.07 m/s. (b) 3.7 cm. (c) Twice the speed, 5.3 cm. (d) No; the total is the same, the shares are not. (e) 5 cm/s; it only collects.

</details>

**5.** *Under the tree.* Lightning strikes a tree in a meadow. 30,000 amperes go into the ground and spread there evenly to all sides, in larger and larger half balls. In the ground the field is ρ times the current per square metre, with ρ = 100 for this soil (volts per metre for one ampere per square metre). For the whole of it take the moment of the strongest current.

- (a) How strong is the field at a distance of r metres from the tree? How strong at 10 metres?
- (b) Find a height V for it, 0 far away.
- (c) A person stands 10 metres from the tree with one foot 80 centimetres further away than the other. A cow stands with its head towards the tree, its front legs at 10 metres and its hind legs 1.8 metres further away. How many volts are between the feet of each?
- (d) How should you stand in a thunderstorm? Is there a direction in which even the cow would be safe?
- (e) A wire fence runs from 5 metres to 50 metres from the tree. Its first post is of iron, all others are of wood. You stand at the far end and touch the wire. What happens?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The current is kept, and it goes out evenly: again strength times area, now with half balls. Then volts are asked for, and those are a total *along* a way. So this is one count across and one along.

(a) Half a ball has the area 2πr². So

$$E = \rho\,\frac{I}{2\pi r^2} = \frac{477{,}000}{r^2}$$

At 10 metres: **4,770 volts per metre**.

(b) The total from r outwards: **V = 477,000/r**. (Its slope is −477,000/r², and **E** = −∇V ✓.)

(c) *Person:* 477,000 · (1/10 − 1/10.8) = 477,000 · 0.00741 = **3,530 volts**. *Cow:* 477,000 · (1/10 − 1/11.8) = 477,000 · 0.01525 = **7,280 volts**. And with the cow the current goes from the front to the hind legs, past the heart. This is how a single stroke in Norway killed more than 300 reindeer in 2016.

(d) **Feet together.** V depends only on the distance from the tree. So what counts is only how much further one foot is from the tree than the other. If the cow stood *across*, with all four feet equally far from the tree, there would be nothing between its legs. But nobody knows beforehand where the lightning will strike. So: feet together, crouch, away from the tree, and do not lie down.

(e) The iron post gives the wire the height of the ground at 5 metres, and a wire has the same height all along: 477,000/5 = 95,400 volts. The ground under your feet at 50 metres has 9,540. **You bridge about 86,000 volts**, although you are far away from the tree. (In truth the post itself takes some current and changes the heights near it. But the fence is still the worst place in the meadow.)

{% include figure.html name="vm-cow" caption="The meadow from above. On each circle the height is the same. The left cow bridges several circles, the right one none." %}

**Check.** (c) with the field: in the middle of the step, at 10.4 metres, E = 477,000/108.2 = 4,410. Times 0.8 metres: 3,530 ✓.

**Answer:** (a) 477,000/r²; 4,770 V/m. (b) 477,000/r. (c) 3,530 and 7,280 volts. (d) Feet together; across. (e) About 86,000 volts.

</details>

**6.** *Five notebooks.* One of these is right. In the other four, find the first sentence that is wrong.

- (a) "The field (x², 0, 0) and the cube from 0 to 1. At x = 1 the arrows give 1, at x = 0 they give 0. So the flow out is 1. The divergence is 2x. In the middle of the cube this is 1, and 1 times the volume is 1. The two ways agree."
- (b) "The wind blows with 4 m/s from the west everywhere. A constant field has a height. So on a round trip the wind takes nothing from a cyclist and gives nothing."
- (c) "The field (0, x) on the ring between the circles with the radii 1 and 2. The bracket is 1, so the inside gives 3π. Against the clock, the outer circle gives 4π and the inner one gives π. Together 5π. So Green's theorem does not hold here."
- (d) "The divergence of a curl is 0. So the flow of a curl through any surface is 0."
- (e) "It is evening, and nothing in the room changes any more. The mean over all walls is 20 degrees. The room is a ball, let us say. So in the middle it is 20 degrees, right beside the lamp."

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A theorem has conditions. In every notebook that is wrong, one of them has been skipped: a field of *places*, a rim walked the right way, a *closed* skin, *no* source inside.

(a) **Right.** 2x is a straight line, and for such a function the mean over the cube is the value in the middle. For (x³, 0, 0) the short way would fail: the flow is still 1, but 3x² is ¾ in the middle.

(b) The third sentence. It is true that the *wind* has a height. But the push on the cyclist is not the wind. It depends on how fast the air passes them, and this depends on their own speed and direction. *It is no field of places, so the question of a height does not even arise.* With numbers: the push is 0.2 · v², the cyclist rides with 8 m/s, there and back on one road. Against the wind: 0.2 · 12² = 28.8 newtons. With it: 0.2 · 4² = 3.2. The mean is 16, and without wind it would be 0.2 · 8² = 12.8. **The wind costs a quarter more.** It never gives back what it takes.

(c) "Together 5π." The ring lies on your left when you walk round the inner circle *with* the clock. So the inner circle counts −π, and 4π − π = 3π ✓. Green's theorem is in good health.

(d) "Through any surface." What is true: through any **closed** surface. A tent has a rim, and through it goes just the total along this rim. For (−y, x, 0) the curl is (0, 0, 2), and through the flat unit disc go 2π.

(e) "So in the middle it is 20 degrees." The mean over the ball is the middle only if there is no source in it. *A lamp is a source.* The middle is warmer than the mean of the walls. (And it is so with every heated room: the walls know nothing of the stove.)

**Check.** (c) by foot: the total of (0, x) round a circle with the radius R is its area πR², for x dy is what a planimeter counts. 4π and π ✓.

**Answer:** (a) Right. (b) The push is no field of places; it costs 25 % more. (c) The inner rim counts −π. (d) Only closed surfaces. (e) A lamp is a source.

</details>

**7.** *The glacier gives it back.* A glacier is 1 kilometre wide everywhere. On its upper 6 kilometres more snow falls each year than melts, 1.2 metres everywhere, counted as ice. Then comes the snow line. Below it more melts than falls, and again equally much everywhere. The tongue there is 3 kilometres long. For many years the glacier has kept its form.

{% include figure.html name="vm-glacier" caption="The glacier from the side, ten times too high. Above the snow line ice is added, below it ice is taken away." %}

- (a) How much ice must pass under the snow line each year? It is 120 metres thick there. How fast does it move?
- (b) How many metres of ice does the tongue lose each year?
- (c) Someone loses a rucksack in the snow, 3 kilometres above the snow line. Where will it come out again?
- (d) When? Take the glacier 120 metres thick everywhere, and the ice equally fast at all depths.
- (e) Since some years it has been warmer, and the tongue loses 3 metres a year. But the ice still moves as before. What happens to the tongue?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Has kept its form" is the key: the stock does not change. What comes in must go out. For the rucksack you need more, the way of a single piece. In a steady flow the pieces go along the lines of the field, and *no ice crosses such a line*.

(a) Added above: 6,000 · 1,000 · 1.2 = **7.2 million cubic metres a year**. The section has 1,000 · 120 = 120,000 square metres. 7.2 million/120,000 = **60 metres a year**.

(b) The same amount must go on the tongue: 7.2 million over 3,000 · 1,000 square metres is **2.4 metres**.

(c) The rucksack is snowed in and sinks, because each year new snow falls on it. *Beneath* it there is the ice that came from further up. Let x be the distance from the top. At x = 3,000 metres, 3,000 · 1.2 = 3,600 cubic metres pass per year and metre of width, and all of it is under the rucksack. Since no ice crosses its line, **there are always 3,600 beneath it.** It comes to the surface where the whole flow has become as small as that again. At the snow line it is 7,200, and each metre of tongue takes away 2.4. So 7,200 − 2.4s = 3,600, and s = **1,500 metres below the snow line**, in the middle of the tongue.

*Halfway up comes out halfway down.* What is lost at the very top comes out at the very end. What is lost just above the snow line comes out just below it.

(d) The speed is flow over thickness. Above the snow line it is 1.2x/120 = 0.01x, so the way grows by 1 per cent a year: from 3,000 to 6,000 metres takes ln 2/0.01 = 69 years. Below it is (7,200 − 2.4s)/120 = 60 − 0.02s, and it falls from 60 to 30: ln 2/0.02 = 35 years. Together about **104 years**.

(e) The flow brings 2.4 metres and 3 are lost. The stock pays the rest: the tongue gets **0.6 metres thinner each year**. It takes a long time until the ice notices and moves more slowly. So a glacier is always behind the climate.

{% include figure.html name="vm-rucksack" caption="Three ways through the ice. Each begins on the surface above the snow line and ends on the surface below it." %}

**Check.** (d) The mean speed above is between 30 and 60, so 3,000 metres take between 50 and 100 years ✓. Below it is between 60 and 30, and 1,500 metres take between 25 and 50 ✓.

**Answer:** (a) 7.2 million m³; 60 m a year. (b) 2.4 metres. (c) 1.5 km below the snow line. (d) After about 104 years. (e) It gets 0.6 m thinner each year.

</details>

**8.** *A roof without puddles.* A square roof is a net of cords. Its rim is held firmly: two opposite corners are 5 metres high, the two others 2 metres, and between the corners the rim goes straight. At each inner knot four cords pull equally strongly. Without a load, such a knot hangs exactly at the mean of its four neighbours. (This holds for slopes that are not too steep.)

{% include figure.html name="vm-net" caption="The net from above, with the heights of the rim in metres. Nine knots are wanted." %}

- (a) Find the heights of the nine inner knots. (Hint: guess, and test.)
- (b) Show that none of them can be lower than all of its neighbours. What does this mean for the rain?
- (c) Now wet snow lies on the roof. It presses each inner knot p metres below the mean of its neighbours. Show that the nine knots sink by 2.75p, 3.5p and 4.5p: the four next to a corner, the four next to the middle of a side, and the one in the middle.
- (d) From which p on is there a hollow in the middle, lower than all eight knots round it? Why is this moment so dangerous?
- (e) Somebody builds the same roof with a level rim, all of it at 3.5 metres. What do you say?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "At the mean of its neighbours" is the Laplace equation on a net, and "below the mean of the neighbours" is Laplace with a source (lesson 16.3).

(a) Guess that the roof is made of straight lines, since its rim is. In each row the heights change by equal steps:

{% include figure.html name="vm-netted" caption="The solution. The heights in each row and in each column change by equal steps." %}

Test one: (4.25 + 4.25 + 3.5 + 3.5)/4 = 3.875 ✓. The others are the same. And there is only one solution, because of (b): the difference of two solutions would have the rim 0, and could be neither above nor below 0 anywhere.

(b) If a knot is the mean of four numbers, they cannot all be greater. So **no knot is the lowest among its neighbours**. The same holds for the smooth cloth. *Rain always finds a way down, and it leads to the rim.* This is why such roofs have high and low corners.

(c) Test the three kinds. Middle: the mean of its neighbours is 3.5p lower, and p more is 4.5p ✓. Side: its neighbours sink by 4.5p, 2.75p, 2.75p and 0. The mean is 2.5p, and p more is 3.5p ✓. Corner: 3.5p, 3.5p, 0 and 0. The mean is 1.75p, and p more is 2.75p ✓.

(d) The middle is at 3.5 − 4.5p. The four knots in the same row and column are at 3.5 − 3.5p, so they are higher at once. The hard ones are the two towards the low corners: 3.125 − 2.75p. The middle is lower than these if 0.375 < 1.75p, that is for **p > 0.21 metres**. Then melting water no longer runs off, but *into* the hollow. The load grows, so the hollow gets deeper, so more water stays. **It feeds itself, until the roof tears.**

(e) With a level rim the height without load is 3.5 everywhere, and *the smallest load makes a hollow*. The first good rain fills it. Give the roof two high and two low corners, or a pole in the middle. (A pole is a source: there the mean rule does not hold, and there the cloth may have its top.)

**Check.** (d) at p = 0.25: middle 3.5 − 1.125 = 2.375, neighbours 3.125 − 0.6875 = 2.4375. A hollow of 6 centimetres ✓. At p = 0.2: 2.6 and 2.575, no hollow ✓.

**Answer:** (a) 3.875, 3.5 and 3.125 as drawn. (b) The rain always runs to the rim. (c) As shown. (d) p > 21 cm; the water feeds the hollow. (e) The smallest load makes a puddle.

</details>

**9.** *The torch that you shake.* It has no battery. In its handle a strong magnet slides through a coil when you shake it. The coil has 600 rounds. With the magnet far away, no **B** goes through a round. With the magnet in the middle, it is 0.0003 (tesla times square metres). It takes 0.02 seconds to come in, and as long to go out.

- (a) How many volts does the coil give, on the average, while the magnet comes in? And while it goes out?
- (b) What is the total of the volts over the time of one passage? Does this mean that the shaking was for nothing?
- (c) A small lamp of the kind LED lets the current through in one direction only, and only if there are more than 3 volts. What do you see with one lamp? What would you change?
- (d) You shake twice as fast. What happens to the volts, and what to the energy of one passage if the coil feeds a resistor?
- (e) The magnet lies still in the middle of the coil, where the flux is largest. How many volts?
- (f) Who pays for the light?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A changing **B** through a coil: sentence (3) of lesson 16.7. The volts are the *rate* of the flux, times the rounds.

(a) 600 · 0.0003/0.02 = **9 volts** on the average. Going out, the flux falls by as much in the same time: **9 volts the other way round**.

(b) The total over the time is the change of the flux, and that is 0 before and 0 afterwards. So it is **0**, for every passage, at every speed. *But energy goes with the square of the volts*, and squares do not cancel. Compare the wall socket: its mean is 0 as well, and it cooks your dinner.

(c) The lamp shines **only during one half of the passage**. Take two lamps that are joined the opposite way round, so that each shines in one half. Or four diodes, which turn the second half over. Then a condenser can store both.

(d) The rate doubles, so the **volts double**. A resistor turns V²/R into heat each second, four times as much, but in half of the time. So the **energy of one passage doubles**. And there are twice as many passages in a second.

(e) **None.** The largest flux and no volts. Only the change counts.

(f) **Your arm.** As soon as a current flows, the coil has a **B** of its own. By the minus sign in (3) it works against the change: it pushes the magnet back when it comes, and holds it when it leaves. If the lamp is broken, so that no current flows, the magnet slides more easily.

**Check.** (a) and (b): +9 volts for 0.02 s and −9 volts for 0.02 s are 0.18 − 0.18 = 0 volt seconds ✓.

**Answer:** (a) 9 volts, then −9. (b) 0; no, energy goes with the square. (c) Light in one half only; two lamps or four diodes. (d) Both double. (e) 0. (f) Your arm.

</details>

**10.** *Is the bust watertight?* A bust has been scanned for a 3D printer. The file is a list of triangles. For each triangle the program calculates the *area arrow*: as long as the area, straight across it, and pointing out of the bust (lesson 16.4).

- (a) Why must all area arrows of a closed surface add up to **0**?
- (b) Test it with a pyramid with the corners (0, 0, 0), (6, 0, 0), (0, 6, 0) and (0, 0, 3), in centimetres. Then find its volume from ⅓ · (sum of **r** · area arrow), where **r** is any corner of the triangle. (Why this is the volume: the field **r** = (x, y, z) has the divergence 3.)
- (c) For the file of the bust the sum is (0, 0, 12), in square centimetres. There is one hole. Where do you look for it, and how large is it?
- (d) Another file gives the sum **0**. Is it certain that it has no hole?
- (e) In a third file no triangle is missing, but one has been turned over, so that its arrow points inwards. What does the sum say? How can you tell this from a hole?
- (f) Why does the volume of a file with a hole depend on where one puts the origin?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A sum over a *closed* skin: think of the divergence theorem with the simplest field there is.

(a) Take a constant wind **c**. Its divergence is 0, so as much goes in as comes out: **c** · (sum of all area arrows) = 0. This holds for *every* direction of **c**. An arrow that is 0 in every direction is **0**.

(b) The three faces on the coordinate planes have the areas 18, 9 and 9, and their arrows are (0, 0, −18), (0, −9, 0) and (−9, 0, 0). The slanted one: half of (−6, 6, 0) × (−6, 0, 3), which is ½ · (18, 18, 36) = (9, 9, 18). The sum is **0** ✓. *Volume:* on the first three faces take the corner (0, 0, 0), which gives 0. On the slanted one (6, 0, 0) · (9, 9, 18) = 54. A third of it is **18 cubic centimetres**. And ⅓ · 18 · 3 = 18 ✓.

(c) With the missing lid the sum would be **0**. So the lid has the arrow (0, 0, −12): it points **down**. *Look at the bust from below.* The hole has the shadow of **12 square centimetres** on the table. If its rim is flat and level, this is its size. Probably it is where the bust stood during the scan.

(d) **No.** Two holes with opposite arrows cancel, for instance one at the top and an equally large one at the bottom. A sum of 0 is *required*, but it is *not enough*. A test that really finds holes: *each edge must belong to exactly two triangles.* An edge with only one is the rim of a hole.

(e) The arrow counts −**a** instead of **a**, so the sum is **−2a**. For a hole it would be −**a**, and nobody knows the size of **a** beforehand. The edges help again: here each edge has two triangles, but the turned one walks along its three edges in the *same* direction as its neighbour, where a neighbour should come the other way. (It is the cancelling of the inner walks from lesson 16.5.)

(f) Move the origin by **d**. Then every **r** changes by −**d**, and the volume by −⅓ **d** · (sum of the arrows). If the skin is closed, the sum is **0**, and nothing changes. With the hole of (c) and the origin 10 centimetres higher, the volume changes by ⅓ · 10 · 12 = 40 cubic centimetres. *A quick test for any program that calculates volumes:* move the body, and look if the volume stays.

{% include figure.html name="vm-bust" caption="The pyramid of (b) with its four area arrows, all drawn to the same scale. The three small ones balance the large one." %}

**Check.** (b) with another corner of the slanted face: (0, 0, 3) · (9, 9, 18) = 54 ✓. It does not matter which one you take.

**Answer:** (a) A constant wind goes out as it comes in. (b) 18 cm³. (c) Below; 12 cm² of shadow. (d) No. (e) −2**a**; look at the edges. (f) The sum of the arrows is not **0**.

</details>

**11.** *A leak that nobody sees.* Methane leaks somewhere on a large landfill. A small plane flies round it, in rounds that get higher and higher, until it has flown all four walls of an invisible box. A steady wind of 5 metres per second goes through the box. On the side where the wind comes in, the plane measures 1.30 milligrams of methane in each cubic metre, which is what all air contains. On the other side, in a patch 800 metres wide and 300 metres high, it measures 1.70 on the average, and 1.30 elsewhere. This wall is 1,500 metres wide and 400 metres high.

{% include figure.html name="vm-flight" caption="The invisible box over the landfill. The wind goes in on the left and out on the right, and carries the plume with it." %}

- (a) How much methane goes in on one side per second, and how much comes out on the other?
- (b) How large is the leak, in kilograms per hour?
- (c) On the second side the pilot used another instrument, which shows 0.05 too much everywhere. How wrong is the result?
- (d) During the hour of the flight the methane inside the box has risen from 1.38 to 1.41 on the average. The box is 1,500 metres long. How does this change the result?
- (e) How does the pilot know that they have flown high enough?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A closed skin is flown, and the source inside is asked for. That is the budget: made inside = out − in + what is stored.

(a) *In:* 5 · 1,500 · 400 = 3 million cubic metres of air per second, with 1.30 milligrams each: **3.90 kilograms per second**. *Out:* the same 3.90, and in the patch 0.40 more: 5 · 800 · 300 · 0.40 = 480,000 milligrams, so **4.38 kilograms per second**.

(b) The difference is 0.48 kilograms per second. Times 3,600: **1,730 kilograms per hour**.

(c) 3 million · 0.05 = 150,000 milligrams = 0.15 kilograms per second. The result would be 0.63 instead of 0.48, **almost a third too large**. An error of 4 per cent in the instrument has become one of 31 per cent in the result. *The leak is a small difference of two large numbers.* So one measures both sides with the same instrument, and takes the air beside the plume as the zero.

(d) The box has 1,500 · 1,500 · 400 = 900 million cubic metres. 0.03 milligrams more in each are 27 kilograms in the hour. They were made too, but did not leave. **1,760 instead of 1,730**: here it hardly matters. With a wind that falls asleep during the flight it would be the most important part.

(e) When the uppermost rounds show **no excess any more**, on any side. Then nothing goes out through the lid either. A plume that is higher than the box would be missed without any warning.

**Check.** The patch alone: 1.2 million cubic metres of air per second, 0.4 milligrams each: 0.48 kilograms ✓.

**Answer:** (a) 3.90 and 4.38 kg/s. (b) 1,730 kg/h. (c) 31 % too large. (d) 27 kg/h more. (e) No excess in the highest rounds.

</details>

**12.** *Where does the hurricane get its turn?* Take a large ring of air that lies at rest over the sea, with a radius of 400 kilometres. In the middle air rises, and the ring is drawn in, to a radius of 50 kilometres. There is a law for this (Lord Kelvin, 1869): *the total of the wind along a ring that swims with the air does not change, if there is no friction and the air along the ring is equally warm.* The wind has to be measured by somebody who does not turn with the Earth.

- (a) The air at rest turns with the Earth. At 20 degrees north the ground turns about the vertical with ω = 0.0000249 (radians per second), against the clock. What is the total along the large ring, seen from outside?
- (b) How fast does the air go round when the ring has shrunk to 50 kilometres? And as seen from an island?
- (c) Real hurricanes of this size reach 50 to 70 metres per second. What is missing in the calculation?
- (d) In which direction do they turn north of the equator, and in which south of it? Why does none arise within some degrees of the equator?
- (e) Does the water in your bath turn for the same reason? Let a ring shrink from 30 to 3 centimetres, at 45 degrees with ω = 0.0000516. Compare with a leftover of 1 millimetre per second at the outer edge, from filling the bath.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A total along a closed ring that is kept. You need no curl and no surface, only strength times length on two circles.

(a) At the distance R the ground goes with ωR. The ring is 2πR long. So the total is 2πωR² = 2π · 0.0000249 · 400,000² = **25 million** (square metres per second).

(b) On the small ring the length is 2π · 50,000 = 314,000 metres. 25.0 million/314,000 = **79.7 metres per second**. The island itself turns with 0.0000249 · 50,000 = 1.2. Seen from there, it is **a little over 78**. In one formula:

$$v = \frac{\omega\,(R^2 - r^2)}{r}$$

*A hurricane creates no turn. It collects the turn that the resting air had all along.*

(c) **Friction** at the surface of the sea. It takes some of the total away while the ring shrinks. (Besides, the air above flows out again.)

(d) North of the equator **against the clock**, south of it **with the clock**, since the ground there turns with the clock when you look down on it. At the equator the ground does not turn about the vertical at all, ω = 0. *There is nothing to collect.*

(e) 0.0000516 · (0.3² − 0.03²)/0.03 = 0.00015, so **0.15 millimetres per second**. The leftover is kept in the same way: v · r stays, so 1 millimetre per second at 30 centimetres becomes **10 millimetres per second** at 3 centimetres. It is 65 times as strong. *Your bath turns as you have filled it.* But the Earth is there. In 1962 Ascher Shapiro let a round tank stand for 24 hours, after he had filled it with a swirl *with* the clock. Then he drew the plug. For more than ten minutes nothing turned. Then a small cross of wood above the drain began to go round, against the clock.

{% include figure.html name="vm-ring" caption="The same total on both rings. The small one is eight times shorter, so the air on it is eight times faster." %}

**Check.** (b) The ring is 8 times smaller. On the large ring the ground goes with 0.0000249 · 400,000 = 9.96 metres per second, and 8 times that is 79.7 ✓.

**Answer:** (a) 25 million m²/s. (b) 79.7 and 78 m/s. (c) Friction. (d) Against the clock, with the clock; ω = 0. (e) No: 0.15 against 10 mm/s.

</details>

## Problems 13 to 24

**13.** *True or false?* If it is false, give an example. If it is true, give the reason in a sentence.

- (a) If all arrows of a field are parallel, its curl is **0**.
- (b) If the total of a field round *one* closed way is 0, the field has a height.
- (c) A field without sources anywhere has the same flow through every two surfaces with the same rim.
- (d) If you double all lengths of a closed skin, twice as much flows out, provided that the divergence is the same everywhere.
- (e) A field that spreads nowhere and turns nowhere is constant.
- (f) In a room without a heater, where nothing changes any more, the warmest place is on the wall.
- (g) If nothing changes anywhere, then nothing flows.
- (h) If **F** has a height, then the flow of **F** out of a closed skin is 0.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Each statement puts together two things that sound alike: direction and turning, one way and all ways, steady and still, curl 0 and divergence 0.

(a) **False.** (y, 0): all arrows are level, and the bracket is −1. A cork in it turns.

(b) **False.** All closed ways are needed, not one. Take (y², 0) and the square from −1 to 1. Above and below, the arrows are the same, and you walk once with them and once against them: 0. But the bracket is −2y, and not 0.

(c) **True.** The two surfaces together make a closed skin, and what goes out of it in all is 0. (*Anywhere* is important. A single bad point between the two is enough to spoil it.)

(d) **False.** The volume counts, so **8 times** as much.

(e) **False.** (x, −y) does neither. It stretches.

(f) **True.** Nowhere inside is a place warmer than the mean of its neighbours. So a warmest place inside would need neighbours that are all equally warm, and so on to the wall. (It is the roof of Problem 8 again.)

(g) **False.** A river in dry weather, or the heat through a wall. *Steady* means: as much comes as goes.

(h) **False.** That confuses the two counts. (x, y, z) has the height r²/2 and flows out of every skin with three times the volume. A height says something about totals along closed ways.

**Check.** (b) The bracket of (y², 0) is 0 − 2y. On the square it is as often positive as negative, and its total is 0 ✓. But over the upper half alone it is −2, and the walk round this half gives −2.

**Answer:** (a) F. (b) F. (c) T. (d) F, 8 times. (e) F. (f) T. (g) F. (h) F.

</details>

**14.** *The hungry river.* A river carries sand along its bed. Then a dam is built. All the sand stays in the reservoir, and the water that leaves the dam is clear. It takes up sand again from the bed below the dam. Let x be the distance from the dam in kilometres. After x kilometres, the river carries

$$q(x) = 2{,}000\,\big(1 - e^{-x/20}\big)$$

cubic metres of sand per year, for each metre of its width.

- (a) Let b be the height of the bed. Write the budget for a piece of the bed.
- (b) How fast does the bed sink directly at the dam? How fast 20 kilometres further down?
- (c) A bridge stands 10 kilometres below the dam. Its piles reach 4 metres into the sand. How much of this is left after 30 years, if nothing changes?
- (d) How much sand do the first 20 kilometres lose each year? Do it without integrating.
- (e) What can one do? And why does the bed not sink for ever?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Sand is kept. The stock is the bed, the flow is what the river carries. A flow that *grows along its way* takes from the stock.

(a) What is stored in a piece is what comes in less what goes out:

$$\frac{\partial b}{\partial t} + \frac{\partial q}{\partial x} = 0$$

*It is not the amount of sand in the water that digs, but its growth.* A river full of sand can leave its bed as it is.

(b) The slope of q is $$\tfrac{2{,}000}{20}\,e^{-x/20} = 100\,e^{-x/20}$$ cubic metres per kilometre, that is 0.1 per metre at the dam. So the bed sinks **10 centimetres a year** at the dam, and 10 · 0.368 = **3.7 centimetres** at 20 kilometres.

(c) $$10\,e^{-0.5} = 6.07$$ centimetres a year. In 30 years 1.82 metres. **2.2 metres are left**. The bridge was built for a river, and it now stands in another one.

(d) All that is lost there must leave at the lower end, for nothing comes in at the dam: q(20) = 2,000 · (1 − 0.368) = **1,264 cubic metres** for each metre of width. *The inside is known from the rim.*

(e) **Feed the river.** Below the dam at Iffezheim on the Rhine, gravel has been dumped into the river since 1978, year after year, so that the water is not hungry. And the bed does not sink for ever, because the river takes the fine grains first. The coarse stones remain and cover the bed like a pavement. *Then the formula for q is no longer true*, for it said nothing about what lies on the bed.

{% include figure.html name="vm-river" caption="The bed after 10, 20 and 30 years. The hole is deepest at the dam and reaches further down each year." %}

**Check.** (d) by adding up: the bed sinks between 10 and 3.7 centimetres a year, on the average about 6.3. Times 20,000 metres: 1,264 ✓.

**Answer:** (a) $$b_t + q_x = 0$$. (b) 10 cm and 3.7 cm a year. (c) 2.2 m. (d) 1,264 m³ per metre of width. (e) Dump gravel; the coarse stones stay.

</details>

**15.** *The house beside the line.* A power line has two wires, 8 metres apart. In one 1,000 amperes go to the town, in the other they come back. Kim's house stands 50 metres to the side, measured from the middle between the wires. Take all of it at the same height.

- (a) How strong would **B** be at the house if there were only one wire?
- (b) How strong is it really?
- (c) Show that for large distances r, **B** is about μ₀Id/(2πr²), with d for the distance between the wires. What happens if Kim moves twice as far away?
- (d) "The two currents add up to 0. So the total of **B** round both wires is 0, and there is no **B** outside." What is wrong?
- (e) The town offers to put the line under the ground: two cables, 30 centimetres apart and 1.5 metres deep. Now the wires hang 20 metres high. Compare the two directly above or below the line, and 20 metres to the side. Where is the cable the better choice? (The rule of (c) holds in every direction.)

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A long straight current: the rim is a circle, and by symmetry B · 2πr = μ₀I (lesson 16.7). For two wires there is no such symmetry. So take each alone, and subtract.

(a) $$\tfrac{\mu_0}{2\pi}$$ is 0.0000002. So B = 0.0000002 · 1,000/50 = 0.000004: **4 millionths of a tesla**.

(b) The wires are 46 and 54 metres away, and their currents are opposite. 0.0002 · (1/46 − 1/54) = 0.0002 · 0.00322 = 0.00000064: **0.64 millionths**, one sixth of (a).

(c) 1/(r − d/2) − 1/(r + d/2) = d/(r² − d²/4). For large r this is d/r². (With d = 8 and r = 50 it is 0.0032 ✓.) Twice as far away it is **a quarter**, and not half.

(d) The first sentence is right, and so is the total. **A total of 0 does not make the arrows 0.** Between the wires, both push the same way and **B** is strong. In a cable where one conductor *surrounds* the other there is symmetry, and only there does the conclusion hold.

(e) Use 0.0002 · d/r², with r for the true distance. The wires: 0.0002 · 8/400 straight below, and 8/(400 + 400) for 20 metres to the side. The cable: 0.0002 · 0.3/2.25 straight above, and 0.3/(400 + 2.25).

| in millionths | wires | cable |
| --- | --- | --- |
| at the line | 4 | 27 |
| 20 m beside it | 2 | 0.15 |

**Directly above, the cable is seven times worse, and at the side 13 times better.** The change comes at x metres to the side, where 8/(400 + x²) = 0.3/(2.25 + x²). That gives x² = 13.2 and **x = 3.6 metres**. (All of these numbers are small: an international guideline of 2010 allows 200 millionths for the public.)

{% include figure.html name="vm-line" caption="The field at the ground, from the line to 30 metres beside it. The cable has a high and narrow top." %}

*One lets the two currents run as close together as one can.* This is why the two wires of a lamp cord lie side by side, and those of a telephone line are twisted.

**Check.** At 3.6 metres: 8/413 = 0.0194 and 0.3/15.2 = 0.0197 ✓.

**Answer:** (a) 4 millionths of a tesla. (b) 0.64. (c) d/r²; a quarter. (d) A total of 0 is no field of 0. (e) Worse up to 3.6 m, better beyond.

</details>

**16.** *A tumbling satellite.* A small satellite is a cube with edges of 10 centimetres. All six faces are covered with solar cells. It tumbles without any order, and sometimes one face looks at the Sun, sometimes a corner.

- (a) How large is its shadow if a face looks straight at the Sun? How large if a corner does?
- (b) How large is the shadow on the average over all directions? (Hint: take one face alone. Archimedes: if a point is chosen evenly on a ball, its height is evenly spread between −1 and 1.)
- (c) Show that for every body without hollows the mean shadow is *a quarter of its skin*.
- (d) The Sun gives 1,361 watts per square metre, and the cells turn 28 per cent into current. How many watts does the satellite get on the average while it is in the Sun?
- (e) Why is "without hollows" needed?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Light goes across the faces, and the direction changes all the time. A flow counts only across: area times the cosine. Then a mean over all directions is asked for.

(a) A face: **100 square centimetres**. A corner: the Sun stands in the direction (1, 1, 1)/√3, and three faces are lit, each with the cosine 1/√3. 3 · 100/√3 = **173 square centimetres**. *With the corner in front it catches the most.*

(b) For one face with the arrow **n**, the cosine is the height of the Sun above this face. If all directions are equally likely, it is spread evenly from −1 to 1. Without the sign its mean is ½. All six faces: 6 · 100 · ½ = 300. But this counts the light twice, once where it enters the cube and once where it would leave it. Half of it is **150 square centimetres**.

(c) Cut the skin of any body into small flat pieces. Each has the mean ½ · area, together half of the skin. A ray that meets a body without hollows goes in once and comes out once, so each ray is counted twice. The shadow is half of the half: **a quarter of the skin**.

(d) 0.0150 · 1,361 · 0.28 = **5.7 watts**, about as much as a small lamp.

(e) A ray can go into a hollow body **twice or more**. A bowl has nearly twice the skin of a plate, and the inside of the bowl shades itself. Then the shadow is smaller than a quarter of the skin.

{% include figure.html name="vm-cube" caption="The shadow of the cube with a face, an edge and a corner towards the Sun. The numbers are square centimetres." %}

**Check.** A ball with the radius R has the skin 4πR², and its shadow is always πR², a quarter ✓. And 150 lies between 100 and 173 ✓.

**Answer:** (a) 100 and 173 cm². (b) 150 cm². (c) Half, and each ray counted twice. (d) 5.7 watts. (e) Rays may enter more than once.

</details>

**17.** *The microphone.* In a good microphone a thin metal film is stretched in front of a metal plate, 20 micrometres away. The two are charged to 48 volts, and then the charge is locked in: it can go nowhere. Speech moves the film to and fro by 10 nanometres.

- (a) How strong is the field between film and plate? How much charge sits on each square metre?
- (b) What happens to the field when the film moves? And to the volts?
- (c) Now the 48 volts stay connected. What changes when the film moves?
- (d) "With half the gap, the microphone would be twice as loud." The charge is locked in as in (a), and the volts are again 48 at the beginning. Is it true? And what is the price? (Look at (e) as well. The air is no problem here: in so narrow a gap no spark jumps below about 300 volts.)
- (e) The film is pulled to the plate. How strongly, per square metre? (The film feels only the half of **E** that comes from the plate.)

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two flat plates: E = σ/ε₀, from sentence (1). In this formula there is *no distance*. That is the whole microphone.

(a) 48/0.00002 = **2.4 million volts per metre**. σ = 8.854 · 10⁻¹² · 2.4 · 10⁶ = **2.1 · 10⁻⁵ coulombs** per square metre.

(b) The charge stays, so **the field stays**. The volts are field times way: 2,400,000 · 0.00000001 = **0.024 volts** more or less. A gap that changes by a two thousandth changes the volts by a two thousandth, exactly in proportion. This is why such microphones sound so clean.

(c) Then the *volts* stay, and the field changes. So the charge must change, σ = ε₀V/(gap), by a two thousandth. It has to come and go through the wire. **The microphone gives a small current instead of volts.**

(d) **True:** the field would be 4.8 million, and the same 10 nanometres would give 0.048 volts. The signal is the field times the movement of the film. *The price is the pull of (e).* It is σ · E/2, and both σ and E have doubled. So it is four times as strong, about 100 newtons per square metre, and the film has only half as much room in front of it. If it touches the plate, the microphone is silent. (The air would hold the 4.8 million. The 3 million of lesson 16.7 are for gaps of centimetres. In a gap of a hundredth of a millimetre a charge has hardly any room to gather speed.)

(e) σ · E/2 = 2.1 · 10⁻⁵ · 1.2 · 10⁶ = **25 newtons per square metre**. The film bends towards the plate, and it must be stretched so firmly that it does not touch.

**Check.** (b) as a share: 10 nanometres of 20 micrometres is 1/2,000, and 48/2,000 = 0.024 ✓.

**Answer:** (a) 2.4 million V/m; 2.1 · 10⁻⁵ C/m². (b) The field stays; 0.024 volts. (c) A current flows. (d) True; but the film is pulled four times as strongly. (e) 25 N/m².

</details>

**18.** *What lies under the plot?* Somebody wants to build on limestone, where there are caves. A very sensitive balance is carried over the plot. Where rock is missing below, things weigh a little less. The table shows by how much, in units of 0.00000001 metres per second squared. Each number was measured in the middle of a square of 10 by 10 metres, and stands for this square.

| metres | −20 | −10 | 0 | 10 | 20 |
| --- | --- | --- | --- | --- | --- |
| 20 | 7 | 12 | 16 | 12 | 7 |
| 10 | 12 | 31 | 53 | 31 | 12 |
| 0 | 16 | 53 | 116 | 53 | 16 |
| −10 | 12 | 31 | 53 | 31 | 12 |
| −20 | 7 | 12 | 16 | 12 | 7 |

- (a) A mass M pulls with GM/r² towards itself, G = 6.674 · 10⁻¹¹. Show: if M lies *anywhere* under an endless plain, the total of its downward pull over the whole plain is 2πGM.
- (b) Add up the table. Which missing mass does it give?
- (c) Suppose that the cave is a ball. Use only the numbers 116 and 53, and find its depth. Which mass follows from this?
- (d) The two masses are not equal. Which one is wrong, and why?
- (e) Each cubic metre of the rock has 2,500 kilograms. How large is the cave? How large if it is full of water?
- (f) Does the table prove that it is *one* cave of this size?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A pull with 1/r² is a field that begins or ends only at masses, as **E** does at charges. So count across a skin round the thing that you cannot see. The plain is one half of such a skin.

(a) Through every closed skin round M go 4πGM. For a plain above M: from M, *the plain covers exactly half of the sky*, whatever the depth. So half of the arrows cross it, **2πGM**. Neither the depth nor the form of the mass appears. For many masses the totals add up.

(b) The sum is 116 + 4 · 53 + 4 · 31 + 4 · 16 + 8 · 12 + 4 · 7 = 640. Times 100 square metres and times 10⁻⁸: 0.00064. Divided by 2πG = 4.193 · 10⁻¹⁰: **1.53 million kilograms**.

(c) At the depth d, straight above: GM/d². At a distance of 10 metres the pull is smaller, and only its downward share counts:

$$\frac{GM}{d^2+100}\cdot\frac{d}{\sqrt{d^2+100}}$$

The ratio of the two is $$\left(1 + \tfrac{100}{d^2}\right)^{3/2}$$, and it is 116/53 = 2.19. So $$1 + \tfrac{100}{d^2} = 2.19^{2/3} = 1.686$$, and d = **12 metres**. Then M = 116 · 10⁻⁸ · 145.8/G = **2.53 million kilograms**.

(d) **The sum is too small.** (a) speaks of the whole plain, and the table ends at 25 metres. A disc with the same area has the radius 28.2 metres. Seen from a depth of 12 metres it covers the share 1 − 12/√(12² + 28.2²) = 0.61 of what the plain would cover. And 1.53/0.61 = 2.5 ✓. *Small numbers at the border of a table can hide a large total.*

(e) 2,530,000/2,500 = about **1,000 cubic metres**, a ball with a diameter of 12.5 metres. If it is full of water, only 1,500 kilograms are missing in each cubic metre: about **1,700 cubic metres**.

(f) **No.** The total mass is certain, once the edge is taken care of. The form is not. A flat, wide cave closer to the surface can make nearly the same numbers. So one drills, but now one knows where.

{% include figure.html name="vm-gravity" caption="The middle row of the table, and the curve of a ball 12 metres deep." %}

**Check.** With d = 12.07 and M = 2.53 million the formula gives at 20 metres: $$\tfrac{GM\,d}{(d^2 + 400)^{3/2}} = \tfrac{0.002038}{12{,}750}$$, and this is 16 · 10⁻⁸ ✓, as in the table.

**Answer:** (a) The plain is half of the sky. (b) 1.53 million kg. (c) 12 metres; 2.53 million kg. (d) The sum; it misses what lies outside the table. (e) 1,000 m³; 1,700 m³ with water. (f) No.

</details>

**19.** *What it costs to hang in the air.* A drone of 1.2 kilograms stands still in the air. Its four rotors have a radius of 12 centimetres each. They take air from above, where it is at rest, and throw it down. A cubic metre of air has 1.2 kilograms.

- (a) The rotors push m kilograms of air per second, and far below the air has the speed w. Write the budget of the *momentum* (mass times speed). What must m · w be?
- (b) Let v be the speed of the air as it goes through the rotors. The rotors give the air the energy (weight) · v each second. Write the budget of the energy, and find w from v.
- (c) Find v, w and the power for this drone.
- (d) How does the power change with rotors of twice the area? With a load that makes the drone 50 per cent heavier?
- (e) The drone hangs in a closed box, and the box stands on a balance. What does the balance show?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The drone hangs still, but momentum flows all the time. Weight puts 11.8 units of downward momentum into it each second, and they have to leave with the air. Put a skin round the drone and count what crosses it.

(a) The weight is 1.2 · 9.81 = 11.8 newtons. Air at rest brings nothing, and the jet carries away m · w per second. So **m · w = 11.8**.

(b) The jet carries away the energy ½ m w² per second, and the air above had none. So 11.8 · v = ½ m w². With 11.8 = m · w this is m w v = ½ m w², and **w = 2v**. *Half of the speed is gained before the rotor, and half behind it.*

(c) The area is 4 · π · 0.12² = 0.181 square metres. Through it go m = 1.2 · 0.181 · v = 0.217v kilograms per second. So 0.217v · 2v = 11.8, v² = 27.2, and **v = 5.2** and **w = 10.4 metres per second**. The power is 11.8 · 5.2 = **61 watts**. (A real drone needs about twice as much. This is the least for open rotors of this size, high above the ground, and no better blade can go below it. Only a larger area helps, or something that changes the jet behind the rotor, such as the ground close below.)

(d) Weight = 2 · 1.2 · area · v², so v goes with the root of weight/area, and the power with $$\text{weight}^{3/2}/\sqrt{\text{area}}$$. Twice the area: divided by 1.41, so 43 watts. 1.5 times the weight: $$1.5^{3/2} = 1.84$$ times the power. *This is why a helicopter has such large rotors*, and why a load costs flying time twice: once for its weight and once more for the faster air.

(e) **The same as if the drone lay on the floor of the box.** Inside, momentum only goes round: rotor, air, floor. Across the skin of the box goes nothing but the push of the balance, and it has to carry all of the weight. (Only while the drone rises or falls faster and faster does the balance show something else.)

{% include figure.html name="vm-drone" caption="The tube of air that goes through one rotor. It gets narrower as the air gets faster." %}

**Check.** Lesson 9.5 had a drone whose power went with 1/√ρ, where ρ is the mass of a cubic metre of air. Here too: in Weight = 2 · ρ · area · v², ρ stands beside the area and does the same ✓.

**Answer:** (a) 11.8 newtons. (b) w = 2v. (c) 5.2 and 10.4 m/s; 61 watts. (d) 43 watts; 1.84 times. (e) The full weight.

</details>

**20.** *One line of a paper.* Papers about gases in air, water and soil all have a line like this one:

$$\frac{\partial c}{\partial t} + \nabla\cdot(c\,\mathbf v) = \nabla\cdot(K\,\nabla c) - \lambda c + s$$

c is the amount per cubic metre, and **v** the wind.

- (a) Say in one sentence each what the five terms do. Which units have K, λ and s?
- (b) Integrate the line over a region that does not move, and write the budget in words.
- (c) The authors go on with **v** · ∇c instead of ∇ · (c**v**). What did they assume? What gets lost if it does not hold?
- (d) At the ground they write: *−K times the slope of c upwards = −wc, with a fixed w.* What does this mean?
- (e) Radon is a gas that is made evenly in the soil, and it decays with λ = 0.0000021 per second. In soil K = 0.000002 square metres per second. Nothing changes any more, there is no wind in the soil, and at the surface c = 0. Find c at the depth z. From how deep does the radon come that gets out into the air?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Every line of this kind is a budget: stored + carried away = the rest. Go term by term and ask what would happen if this term stood alone.

(a) **Stored:** how fast the amount at this place grows. **Carried:** what the wind takes away more than it brings. **Spread:** what comes from fuller neighbours, with K in square metres per second. **Lost:** the share λ disappears each second, so λ is one over seconds. **Made:** s is an amount per cubic metre and second.

(b) Both terms with a divergence turn into flows across the skin. *What the region gains per second = what the wind carries in + what seeps in − λ times what is inside + what is made inside.*

(c) ∇ · (c**v**) = **v** · ∇c + c ∇ · **v**. They assumed ∇ · **v** = 0, **air that is not squeezed and not stretched**. Rising air is stretched. A balloon full of smoke that doubles its volume has half of the smoke in each cubic metre, though no smoke is lost. Without the term c ∇ · **v** this thinning is missing, and the budget no longer adds up.

(d) On the left is the flow by spreading, upwards. It is −wc, so it goes **down into the ground**, and the more gas there is, the more is taken. The ground swallows gas as if it moved down with the speed w. It is a sink that sits on the rim, and not in the region.

(e) The line becomes $$0 = K c'' - \lambda c + s$$. Far down nothing changes with the depth, so c = s/λ. From there to 0 at the surface it goes with an exponential:

$$c = \frac{s}{\lambda}\left(1 - e^{-z/\ell}\right) \qquad \ell = \sqrt{\frac{K}{\lambda}}$$

ℓ = √(0.000002/0.0000021) = **0.98 metres**. Out of the surface comes K times the slope there, $$K\,\tfrac{s}{\lambda\ell} = s\,\ell$$. *That is as much as is made in the uppermost metre.* It does not all come from there: from the depth z the share $$e^{-z/\ell}$$ arrives, from half a metre 60 per cent and from two metres 13. The rest decays on its way. So for the radon in your cellar the first few metres of soil count, and not what lies deep in the rock (unless there is a crack).

**Check.** Put it in, with K/ℓ² = λ: $$K c'' = -s\,e^{-z/\ell}$$ and $$-\lambda c + s = s\,e^{-z/\ell}$$. Together 0 ✓.

**Answer:** (a) Stored, carried, spread, lost, made; m²/s, 1/s, amount per m³ and second. (b) As above. (c) ∇ · **v** = 0; the thinning. (d) The ground swallows. (e) $$c = \tfrac{s}{\lambda}(1 - e^{-z/\ell})$$ with ℓ = 0.98 m; from about the uppermost metre.

</details>

**21.** *The big coil.* The tube of a hospital scanner is a very long coil. Inside it, **B** is 1.5 tesla, straight along the tube and equally strong everywhere. Beside the tube there is hardly any **B**.

{% include figure.html name="vm-scan" caption="A cut through the coil. The field runs along the tube, and at the mouth it spreads." %}

- (a) How many amperes must run round the tube for each metre of its length? How many rounds of wire are this, if the wire carries 500 amperes?
- (b) The energy in each cubic metre is B²/(2μ₀). The tube is 1.7 metres long and 0.9 metres wide. How much energy is in it? When the wire gets too warm by accident, all of this turns into heat and boils away liquid helium, 2,600 joules for each litre. How many litres?
- (c) At the mouth the field on the axis falls from 1.5 to 0.1 tesla within one metre. Show with sentence (2) that **B** must then have a part that points outwards. How large is it 30 centimetres beside the axis?
- (d) A piece of iron that is fully magnetised is pulled with 1.7 million times the slope of B, in newtons per cubic metre. Compare the pull at the mouth with the weight of the iron (77,000 newtons per cubic metre). Where is it dangerous: in the tube or in front of it?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** (a) asks for a current that belongs to a **B**: along a rim, sentence (4). (c) asks for a *part of B* that belongs to a change of another part: across a skin, sentence (2).

(a) Take as the rim a rectangle, one side of length ℓ in the tube, the opposite one outside. Only the side inside counts: B · ℓ = μ₀ · (current per metre) · ℓ. So the current per metre is 1.5/0.0000012566 = **1.19 million amperes**. With 500 amperes in the wire this makes **2,390 rounds** on each metre. The width of the tube does not appear.

(b) 1.5²/(2 · 0.0000012566) = 895,000 joules per cubic metre. The tube has π · 0.45² · 1.7 = 1.08 cubic metres. Together **0.97 million joules**. Divided by 2,600: **370 litres**. As a gas this fills more than two hundred cubic metres, so there is a wide pipe from the scanner to the roof.

(c) Take a flat can round the axis, with the radius r and the small height h. Through its bottom more comes in than goes out through its lid, since the field gets weaker along the axis. The rest *must leave through the side*, for **B** has no end:

$$\begin{aligned} 2\pi r h\cdot B_{\text{out}} &= \pi r^2\cdot h\cdot 1.4 \\[4pt] B_{\text{out}} &= 0.7\,r \end{aligned}$$

At 0.3 metres: **0.21 tesla**. *A field that gets weaker along its way has to spread.*

(d) 1.7 million · 1.4 = 2.4 million newtons per cubic metre, **31 times the weight** of the iron. A spanner at the mouth is not lifted, it is shot. In the tube the slope is 0, so it would only be turned until it lies along the field. **The dangerous place is in front of the mouth**, where the field is weaker. *What pulls is not the field but its slope.*

**Check.** (c) with the divergence: along the axis −1.4, across it 0.7 + 0.7. The sum is 0 ✓.

**Answer:** (a) 1.19 million A per metre; 2,390 rounds. (b) 0.97 MJ; 370 litres. (c) 0.21 tesla. (d) 31 times the weight; in front of the tube.

</details>

**22.** *Two numbers are missing.* A field is **F** = (2xy + az, x² + 3z², 2x + byz), with two unknown numbers a and b.

- (a) For which a and b does **F** have a height? Find it.
- (b) With these numbers, how much work does **F** do from (1, 0, 0) to (2, 1, −1)?
- (c) Somebody copies a = 3 instead of the right number. Find a closed way on which the total is not 0.
- (d) With the right numbers, how much of **F** flows out of the cube from 0 to 1?
- (e) Where does **F** have sources, and where sinks?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "For which numbers" asks for conditions. A height exists if the mixed slopes agree in all three pairs (there are no holes here).

(a) x and y: 2x and 2x ✓. x and z: a and 2, so **a = 2**. y and z: 6z and bz, so **b = 6**. *The height:* add up the first part along x: x²y + 2xz. Its slope in y is x², and 3z² is missing. So add 3yz². Its slope in z is 2x + 6yz ✓. **V = x²y + 2xz + 3yz²**.

(b) Only the ends: V(2, 1, −1) = 4 − 4 + 3 = 3, and V(1, 0, 0) = 0. The work is **3**.

(c) With a = 3 there is an additional field (z, 0, 0). The rest has a height and gives 0 round every closed way. For (z, 0, 0) take the unit square in the plane of x and z: from (0, 0, 0) to (1, 0, 0) nothing, since z = 0. Up to (1, 0, 1) nothing, since the way is across. Back to (0, 0, 1) against the arrows: −1. Down nothing. The total is **−1**.

(d) The divergence is 2y + 0 + 6y = 8y. Over the cube the mean of y is ½, so the flow is **4**.

(e) **Sources where y is positive, sinks where y is negative**, each with the strength 8y.

**Check.** (d) by foot, face by face: x = 1 against x = 0: 2y + 2z − 2z = 2y, total 1. y = 1 against y = 0: 0, since y does not appear in the second part. z = 1 against z = 0: 6y, total 3. Together 4 ✓.

**Answer:** (a) a = 2, b = 6; x²y + 2xz + 3yz². (b) 3. (c) The square in the plane y = 0 gives −1. (d) 4. (e) Sources for y > 0, sinks for y < 0.

</details>

**23.** *Everything evens out.* Heat in a block of metal follows $$u_t = k\,\nabla^2 u$$. The block is wrapped so well that nothing goes through its skin.

- (a) Show that the total of u over the block never changes.
- (b) Show the rule $$\nabla\cdot(u\,\nabla u) = \lvert\nabla u\rvert^2 + u\,\nabla^2 u$$.
- (c) Use it to show that the total of *u²* over the block can only fall, and stops falling only when u is the same everywhere.
- (d) Two blocks of the same kind have the same temperatures at the beginning. Show that they have the same temperatures for ever.
- (e) Somebody wants to calculate backwards, from the lukewarm block to the hot corner that it began with. What does (c) say about small errors?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Can only fall" about a whole region: find a quantity, take its rate, and move the derivatives with the divergence theorem to where you can see the sign. It is integration by parts (lesson 10.6), in space.

(a) The rate of the total is ∭ k∇ · ∇u dV, and this is the flow k∇u across the skin. It is 0. **The total stays.**

(b) In each direction the product rule: $$(u\,u_x)_x = u_x^2 + u\,u_{xx}$$. Add the three.

(c) The rate of u² is $$2u\,u_t = 2k\,u\,\nabla^2 u$$. By (b) its total is 2k times the total of $$\nabla\cdot(u\,\nabla u)$$, less 2k times the total of $$\lvert\nabla u\rvert^2$$. The first is a flow through the skin, and it is 0. What is left is

$$\frac{d}{dt}\iiint u^2\,dV = -2k\iiint \lvert\nabla u\rvert^2\,dV$$

A square is never negative. So **the total of u² falls** as long as there is a slope anywhere. When it stops, ∇u = 0 everywhere, and u is constant. *The total stays, the total of the squares falls. So hot and cold must come closer to each other.*

(d) Take the difference w of the two. It follows the same equation, with the same wrapped skin, and begins with w = 0. The total of w² begins at 0, can only fall and cannot be negative. So it **stays 0**.

(e) Backwards, the total of the squares *grows*, and the more slope there is, the faster. A small error with many ups and downs has a small u² and an enormous $$\lvert\nabla u\rvert^2$$. **It grows fastest of all**, and soon there is nothing but error. *Cooling is easy to calculate and hopeless to undo.* It is the same when somebody wants to make a blurred photo sharp again.

{% include figure.html name="vm-even" caption="A bar with a hot end, at four moments. The area stays, the hills and valleys go." %}

**Check.** Bar from 0 to 1 with $$u = \cos(\pi x)\,e^{-k\pi^2 t}$$. The total of u² is $$\tfrac12 e^{-2k\pi^2 t}$$, with the rate $$-k\pi^2 e^{-2k\pi^2 t}$$. On the right: $$u_x^2$$ has the total $$\tfrac12\pi^2 e^{-2k\pi^2 t}$$, times −2k. The same ✓.

**Answer:** (a) No flow through the skin. (b) Product rule. (c) Its rate is −2k times the total of the squared slope. (d) The difference stays 0. (e) They grow without control.

</details>

**24.** *The lake that breathes.* In Geneva the lake sometimes rises by a hand's breadth, falls again, and rises, for hours, long after the last wind. François-Alphonse Forel measured from about 1870 how long one breath takes: 73 minutes. The lake is 73 kilometres long and on the average 153 metres deep.

{% include figure.html name="vm-lake" caption="The lake from one end to the other, at three moments. The heights are drawn far too large." %}

Let h(x, t) be how much the water stands above its level of rest, u(x, t) its speed along the lake, d the depth, g = 9.81, and L the length.

- (a) Write two budgets: one for the water, and one for the push. (A slope of the surface pushes each kilogram with g times the slope, downhill.) What equation follows for h?
- (b) At both ends there is a shore. What does this mean for u? Show that h = A cos(πx/L) cos(ωt) fits, and find u and ω.
- (c) How long should one breath of Lake Geneva take by this?
- (d) Where in the lake does the water not rise at all? What happens there instead? Take A = 0.2 metres.
- (e) The result of (c) is too short. The lake is not evenly deep: it is deep over a long part, and shallow towards Geneva. Take 56 kilometres with 190 metres and 17 kilometres with 35 metres. Is the mean depth right? How long does a wave need to go there and back?
- (f) What other breaths are possible?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two ledgers that feed each other: the water pays into the height, and the height pays into the speed. That makes a wave (lesson 16.6). New is the shore: a wave that cannot leave.

(a) Water: what flows in more than out makes the level rise, $$h_t + d\,u_x = 0$$. Push: $$u_t + g\,h_x = 0$$. Take the rate of the first and put in the second:

$$h_{tt} = g\,d\,h_{xx}$$

It is the wave equation, with the speed √(gd).

(b) Through the shore goes no water: **u = 0 at both ends**. From the first budget $$d\,u_x = -h_t = A\omega\cos\tfrac{\pi x}{L}\sin\omega t$$, so

$$u = \frac{A\,\omega\,L}{\pi\,d}\,\sin\frac{\pi x}{L}\,\sin\omega t$$

It is 0 at x = 0 and at x = L ✓. The wave equation demands ω² = gd(π/L)². So **ω = (π/L)√(gd)**, and one breath takes 2π/ω = **2L/√(gd)**: just as long as a wave needs to go there and back.

(c) √(9.81 · 153) = 38.7 metres per second, about 140 kilometres an hour. 146,000/38.7 = 3,770 seconds, **63 minutes**.

(d) **In the middle**, where the cosine is 0. There the water flows to and fro most strongly. The largest speed is A√(g/d) = 0.2 · 0.253 = **5 centimetres per second**. *Where the level rests, the water moves, and where the level moves, the water rests.*

(e) (56 · 190 + 17 · 35)/73 = 154 metres, so the mean is right. The deep part has the speed 43.2, the shallow one 18.5. 56,000/43.2 + 17,000/18.5 = 1,296 + 919 = 2,215 seconds, there and back 4,430 seconds or **74 minutes**. *The time is lost in the shallow part, and the mean depth does not see that.* (It is a good guess and no more. At the step a part of the wave turns round. Whoever takes both budgets on each side of the step gets 69 minutes for this lake. The real one has no step, and its width changes too.)

(f) Each cos(nπx/L) with a whole number n fits between the shores. It has n places of rest and takes **the n-th part of the time**. In a real lake several sound at once. *Whether every start can be put together out of such pure forms* is the question of the next stage.

**Check.** (d) From one budget to the other: Aω L/(πd) with ω = (π/L)√(gd) is A√(gd)/d = A√(g/d) ✓.

**Answer:** (a) $$h_{tt} = g\,d\,h_{xx}$$. (b) u = 0; ω = (π/L)√(gd). (c) 63 minutes. (d) In the middle; 5 cm/s. (e) Yes, 154 m; 74 minutes. (f) The n-th part of the time, for n = 2, 3 and so on.

</details>

## After the twenty-four

Look at the list in "How to work" again and count. In most of the problems no integral had to be done at all. Strength times area was enough for the vacuum cleaner and the lightning, and strength times length round a rim for the power line and the coil. To compare what goes in with what goes out was enough for the marathon, the glacier, the landfill, the river and the drone. A height made a long way into two numbers, and a skin that nobody has to look into gave the cave its weight.

Then look at what went wrong for you, and sort it.

- **You counted along where you should have counted across, or the other way round.** Volts, work and the climb of a hill are totals along. Water, light, heat and charge go across. (Problems 5, 13 and 21.)
- **You used a theorem without its condition.** Is the skin closed? Is there a bad point inside, a lamp in the room, a hollow in the body? (Problems 1, 6, 13 and 16.)
- **You took a sum of 0 for a field of 0.** (Problems 9, 10, 13 and 15.)
- **You used a symmetry that is not there.** Air that is sucked in comes from all sides, and air that is blown out does not. (Problems 4 and 15.)
- **You subtracted two large numbers and trusted the rest.** Ask what a small error in one of them does. (Problems 11 and 18.)
- **You believed that something steady stands still.** (Problems 7, 13 and 19.)
- **You used a mean where the parts are too different.** The mean depth of a lake, the middle of a box. (Problems 6 and 24.)

One thing runs through all of it. *You learn what is inside by walking round it.* In the lab you meet two papers that live on this. One repairs and mixes photographs by asking each lost place only for the mean of its neighbours. The other is by Maxwell, from 1865. It puts four sentences together and finds light.
