---
title: "Stage 17 Mixed Practice"
description: "Twenty-four problems from the whole stage on Fourier analysis, in no order and without labels, each with a complete solution. A planet that was only looked at by night, a microphone that should lie down on the table, an engine with a dead cylinder, a watch whose fork gets air, a ferry for a delicate stomach, a voice full of helium, a loudspeaker that is wired the wrong way round, a hydrophone in the fog and the flag on the Moon. Nobody says which rule to take. You practise the question that comes first: what would happen to one single wave?"
kind: practice
level: Beginner
time: 5 h
math: true
prereqs:
  - /math/fourier-analysis/the-discrete-and-the-fast-fourier-transform/
next:
  - /math/fourier-analysis/paper-lab/
---

A lesson on sampling has sampling problems, and its title gives the method away. Outside, a voice sounds hollow, a tower swings a little more slowly than last year, or a year has one day too many. Nobody says "convolution". Choosing is a skill of its own, and one learns it only where nobody has chosen before.

This page has twenty-four problems from all eight lessons, in no order.

## How to work

The four moves stay the same, in writing:

1. **Asked.** Which waves are there, how large is one of them, what does a tool do to them, or how well can they be told apart?
2. **Plan.** Say what you hold in your hand. Something that repeats has **lines**. Something that happens once has a **curve**. A list of values has **drawers**. Then go down this list:
   - **One number of the whole thing.** A total, an energy, a mean? Often the value at 0 or the sum of squares gives it for nothing.
   - **What is forbidden?** Mirror, second half upside down, several equal parts: look at the shape first.
   - **A tool that adds and does not look at the clock.** Give it one single wave and see what comes out. That gives one number for each frequency, and the numbers tell everything.
   - **Later, faster, moved, steeper.** There is a rule for each.
   - **A copy of itself, some time later.** Ripples.
   - **A mean, a smear, an echo, a blur.** A convolution, so a product for each wave.
   - **Somebody looks only now and then.** Whole turns between two looks are invisible. Write down the family.
   - **Two waves close together.** One over the difference is the time that you need.
3. **Work.** Say before you calculate what the longest waves should do, and what the shortest should do.
4. **Close.** Test it with a wave for which you know the answer. Then ask: *does it really repeat, does the tool really not look at the clock, and was anything there above half of the rate?*

Every solution opens with a line called **Recognise it**. It says what in the wording gives the method away. Read it even where you were right.

Do them in two sittings of twelve.

## Problems 1 to 12

**1.** *The shortest way.* For each of these there is a way that needs hardly any work. Say which, and give the result.

- (a) The size of the wave with 7 turns in f(t) = 3 + 2 cos 4t − sin 9t. One period is 2π.
- (b) The area under a function g over the whole line. You only know its transform, $$\hat g(f) = \frac{5}{1 + f^2}$$.
- (c) The total of the squares of all $$c_{n}$$ for a square wave that is +1 for half of the time and −1 for the other half.
- (d) How wide is a bell of width 5 after it has been blurred with a bell of width 12?
- (e) At which frequency does a tone of 70 hertz show itself when somebody looks 50 times a second?
- (f) The eight drawers of the list (1, 1, 1, 1, 1, 1, 1, 1).
- (g) A tone burst g has $$\lvert\hat g(2)\rvert = 0.3$$. It is played 40 seconds later. What is this size now?
- (h) The transform of a function that is even has been calculated, and at f = 1.5 it is 2 + 3i. What do you say?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** In none of them an integral is needed. Ask what the question touches: one wave, the whole area, the whole energy, or only a place.

(a) The function is already written as a sum of waves. There are 0, 4 and 9 turns, and no 7. **0** (lesson 17.1).

(b) The transform at f = 0 multiplies by 1 and adds up. So the area is $$\hat g(0)$$ = **5** (lesson 17.4).

(c) No energy gets lost. The mean of the square of the function is **1**, because (±1)² is always 1 (lesson 17.2).

(d) Widths of bells add like the sides of a right triangle: √(25 + 144) = **13** (lesson 17.6).

(e) Take off whole rates until the tone is between −25 and 25: 70 − 50 = **20 hertz** (lesson 17.7).

(f) The first drawer is the sum, **8**. In every other drawer the arrows stand evenly round the circle and cancel. **(8, 0, 0, 0, 0, 0, 0, 0)** (lesson 17.8).

(g) Later turns the angle and leaves the size: **0.3** (lesson 17.5).

(h) **There is a slip.** For a real even function each arrow and its mirror image meet, and the transform is real. (If g itself had complex values it could be true. Then somebody should say so.) (Lesson 17.4.)

**Check.** (c) from the other side: the sizes are $$c_{n}$$ = 2/(πn) for odd n, on both sides of zero. The total of the squares is 2 · (4/π²)(1 + 1/9 + 1/25 + …) = (8/π²)(π²/8) = 1 ✓.

**Answer:** (a) 0. (b) 5. (c) 1. (d) 13. (e) 20 Hz. (f) 8, then seven zeros. (g) 0.3. (h) It cannot be right for a real function.

</details>

**2.** *Six curves and six pictures of waves.* Here are six curves over time. The marks on the axis are one second apart.

{% include figure.html name="fm-six-curves" caption="Six curves. In F the narrow humps stand one second apart, and in E the two humps are three seconds apart." %}

And here are the sizes of their transforms, in another order. The marks are one hertz apart, with 0 in the middle.

{% include figure.html name="fm-six-waves" caption="Six pictures of waves. All of them are drawn to the same height, so only the shape counts." %}

- (a) Which picture belongs to which curve? Give one reason for each.
- (b) Somebody has a seventh curve: E, but played backwards. Which picture belongs to it?
- (c) In picture 4 the peaks get lower outwards. What in curve F decides how fast? And what decides how thin a peak is?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Pictures that have to be paired: do not calculate. Look for the features that only one of them can have. Narrow means wide, repeats means peaks, twice means ripples, edges mean long tails.

(a) Begin with the easy ones.

- **D belongs to 6.** It is the only curve that really swings, 1.4 times a second. So the waves sit at 1.4 and −1.4.
- **F belongs to 4.** Something that repeats each second has waves only near whole numbers.
- **E belongs to 2.** The same hump twice, three seconds apart, gives ripples. They are 1/3 hertz apart.
- **C belongs to 1.** It is the only curve with edges, and only picture 1 has tails that go on.
- **B belongs to 3** and **A to 5.** Both are bells. The wide one has the narrow picture.

(b) **Picture 2, the same.** Backwards in time is backwards in frequency, and the sizes on both sides are equal for a real curve. *From the sizes alone nobody can tell the two apart.*

(c) How fast the peaks get lower is decided by **the width of one hump**. A narrow hump has high frequencies. How thin each peak is, is decided by **how long the row lasts**: seven seconds, so each peak is about 1/7 hertz wide. *The short thing decides the wide shape, and the long thing decides the narrow one.*

**Check.** Test the widths of A and B with numbers. The bells are 0.8 and 2.6 seconds wide, so the pictures should be 1/0.8 = 1.25 and 1/2.6 = 0.38 hertz wide. Picture 5 is in fact about three times as wide as picture 3 ✓.

**Answer:** (a) A5, B3, C1, D6, E2, F4. (b) Picture 2. (c) The width of one hump; the length of the row.

</details>

**3.** *The engine with a dead cylinder.* A petrol engine with four cylinders turns 3,000 times a minute. In two turns each cylinder fires once, evenly spread. Since yesterday the engine growls in a deep tone that was not there before. One spark plug has died.

- (a) How long does one round of the four cylinders last? Which tone does the healthy engine make?
- (b) Write one round as a list of four bangs, healthy and ill. Calculate the four drawers of both by hand.
- (c) Which new tones are there, in hertz? How large are they against the tone of the healthy engine?
- (d) Why are the three new drawers equally large? Find a reason without calculating.
- (e) In another engine, two cylinders have died, the first and the third in the order of firing. What do you hear?
- (f) A cylinder does fire, but with only four fifths of the force. Can one still hear it?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Something that repeats, and one round of it is a list of only four values. So there are lines, and the drawers of a short list say how large they are (lessons 17.1 and 17.8).

(a) 3,000 turns a minute are 50 a second. A round lasts two turns, **0.04 seconds**, so it repeats 25 times a second. In it are four equal bangs, 0.01 seconds apart: **100 hertz**.

(b) With N = 4 the hand of the clock goes on by a quarter turn: 1, −i, −1, i.

- Healthy, (1, 1, 1, 1): **4, 0, 0, 0**.
- Ill, (1, 1, 1, 0). Drawer 0: 3. Drawer 1: 1 − i − 1 = −i. Drawer 2: 1 − 1 + 1 = 1. Drawer 3: 1 + i − 1 = i. So **3, −i, 1, i**.

(c) Drawer k holds the waves with k turns in one round, and those with k + 4, k + 8 and so on. A round has 25 hertz. So there are new lines at **25, 50 and 75 hertz**, and again at 125, 150 and 175. Each has the size 1. At 100 hertz there is 3 where there was 4. *The new tones are a quarter as large as the old tone was*, and a third of what is left of it.

{% include figure.html name="fm-cylinders" caption="Lines above and below. The new ones have the same distance everywhere: 25 hertz, once in each round. (One single bang makes the high lines weaker. That is left out here.)" %}

(d) (1, 1, 1, 0) is (1, 1, 1, 1) minus (0, 0, 0, 1). The first list has only drawer 0. The second is **one single bang**, and a single bang holds all waves equally. So the fault itself brings one unit into every drawer.

(e) The list is (0, 1, 0, 1): 2, 0, −2, 0. Only drawers 0 and 2 are filled. That is a clean tone of **50 hertz**, an octave lower, and nothing at 25. The engine is weak, but it sounds even. *A regular fault does not growl. It sounds like a healthy engine that turns more slowly.* The ear is deceived, the transform is not: the line at 50 hertz is twice as large as each new line in (c).

(f) (1, 1, 1, 0.8) is the healthy list minus 0.2 of a single bang. The new lines have the size **0.2**, a twentieth of the main tone. A microphone and a transform see that at once, because at 25 hertz there should be *nothing at all*. That is how one finds a weak cylinder without taking the engine apart.

**Check.** Energy for the ill list: the squares add up to 3, times 4 gives 12. In the drawers: 9 + 1 + 1 + 1 = 12 ✓.

**Answer:** (a) 0.04 s; 100 Hz. (b) 4, 0, 0, 0 and 3, −i, 1, i. (c) 25, 50, 75 Hz and so on; a quarter of the old tone. (d) The fault is one single bang. (e) 50 Hz, clean. (f) Yes, 0.2 against 4 where nothing should be.

</details>

**4.** *The star that was looked at only by night.* The star 55 Cancri can be seen without a telescope. In 2004 a planet was found there that pulls its star to and fro by a few metres a second. For six years the lists gave it a period of about 2.8 days. An observatory can look only when the star stands high in the dark sky, so about once in each **star day**. That is the time after which the same star stands at the same place again. There are 1.00274 star days in a day.

- (a) Take 2.817 days. Which other periods give exactly the same values if one looks once in each star day? Give the next four frequencies of the family above it, and their periods.
- (b) In 2010 Rebekah Dawson and Daniel Fabrycky showed that the true period is 0.7365 days, less than 18 hours. Which member of the family is it?
- (c) The data were not really all taken at the same hour. How can one night of six hours help to choose?
- (d) How much closer to the star is the planet than people had thought? (Kepler: the square of the period goes with the cube of the distance.)
- (e) It matters for another reason. Seen from here, a planet passes in front of its star with the chance "radius of the star over distance". The star's radius is 0.0044 of the distance between Earth and Sun, and the planet's true distance is 0.0154. Compare the chances before and after.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Only by night" is somebody who looks now and then. Whole turns between two looks are invisible. So write down the family (lesson 17.7).

(a) The frequency is 1/2.817 = 0.35499 a day. Looks come 1.00274 times a day. The family is 0.35499 plus or minus whole numbers of 1.00274. A swing that turns the other way looks the same from the side, so negative ones count with their size.

| Frequency | Period in days |
| --- | --- |
| 1.00274 − 0.35499 = 0.64775 | 1.544 |
| 1.00274 + 0.35499 = 1.35773 | 0.7365 |
| 2.00548 − 0.35499 = 1.65049 | 0.6059 |
| 2.00548 + 0.35499 = 2.36047 | 0.4236 |

(b) **The one with one whole turn added**: 1.35773 a day.

{% include figure.html name="fm-star" caption="One look in each star day. The quick curve and the slow one agree at every dot. Between two dots the planet goes one whole turn further round its star, and nobody sees it." %}

(c) **Within one night the two are quite different.** The slow one turns by 5.3° an hour, that is 32° in six hours. The quick one turns by 20.4° an hour, 122° in six hours. Two looks at the beginning and at the end of a long night see that. A second observatory on the other side of the Earth would help still more. *Not more looks, but looks at uneven distances.*

(d) The periods are as 0.7365/2.817 = 0.2614. The distances are as $$0.2614^{2/3}$$ = **0.41**. The planet is less than half as far away as people had believed, and correspondingly hot.

(e) With the true distance: 0.0044/0.0154 = 0.29. With the old one, 0.0154/0.41 = 0.0376, the chance would be 0.12. From **12 to 29 per cent**. In 2011 two space telescopes looked for it, and the planet does pass in front of its star, every 17.7 hours.

**Check.** Take one look, one star day later. The slow wave has turned by 0.35499/1.00274 = 0.35402 of a turn, the quick one by 1.35773/1.00274 = 1.35402 ✓. The difference is exactly one.

**Answer:** (a) Periods of 1.544, 0.7365, 0.6059 and 0.4236 days. (b) One whole turn more. (c) 32° against 122° in six hours. (d) 0.41 of the old distance. (e) 29 per cent instead of 12.

</details>

**5.** *Put the microphone down.* Linn records a podcast at a kitchen table. The voice sounds hollow, as if out of a tube. The mouth is 40 centimetres above the table, the microphone stands 30 centimetres above it, 50 centimetres away. Sound goes 343 metres in a second.

{% include figure.html name="fm-table" caption="Two ways from the mouth to the microphone. On the second one the table top throws the sound back like a mirror." %}

- (a) How much longer is the way over the table? How much later does this copy arrive?
- (b) Linn looks down at the notes on the table while speaking, so much of the voice goes that way. The copy is 0.8 times as strong as the direct sound. What does the microphone do to a wave with the frequency f? Where are the holes, and how deep are they?
- (c) A friend says: "Then raise these frequencies again in the computer." What is wrong with that?
- (d) Another friend says: "Lay the microphone flat on the table." Then it is 1 centimetre above it. What happens to the holes?
- (e) What else helps, if the microphone cannot lie down? Say what changes in the formula.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The same thing twice, the second one a little later and weaker. That is an echo, and an echo makes ripples in the picture of waves (lesson 17.5).

(a) Straight: √(0.5² + 0.1²) = 0.510 metres. Over the table one can fold the lower way up as in a mirror: √(0.5² + 0.7²) = 0.860 metres. The difference is **35 centimetres**, and 0.350/343 = 1.02 milliseconds.

(b) Out comes g(t) + 0.8 g(t − τ). For one wave this is a product with

$$H(f) = 1 + 0.8\,e^{-2\pi i f\tau}$$

The size is smallest where the second arrow points backwards: at half a turn, one and a half, two and a half. With τ = 1.02 milliseconds, 1/(2τ) = 490. So the holes are at about **490, 1,470 and 2,450 hertz**, in the middle of the voice. There the size is 1 − 0.8 = 0.2, and at the best places it is 1.8. The ratio of 9 is **19 decibels**.

(c) Raise by what? At a hole one has to multiply by 5, and this multiplies the noise by 5 as well. Worse: *the holes move when the mouth moves.* If Linn leans back by a few centimetres, τ changes, and the machine raises places that are no longer holes. It would work only for a doll.

(d) Straight √(0.5² + 0.39²) = 0.6341, over the table √(0.5² + 0.41²) = 0.6466 metres. The difference is 1.25 centimetres, or 0.036 milliseconds. The first hole is at **13,700 hertz**, above nearly everything that matters in a voice. Far below it, up to some 3,000 hertz, both copies arrive nearly in step, and the microphone even gets nearly double the strength. Then the size falls slowly. The hole is still there, but it has moved to a place where it does little harm. *Do not fight the echo. Let it come at the same time.*

(e) Two things change H. **Make 0.8 smaller**: a thick cloth on the table, or the microphone close to the mouth. Then the direct sound is much stronger, while the detour stays as it was. With 0.2 instead of 0.8 the ripple goes only from 0.8 to 1.2, about 3.5 decibels. **Or change τ**, as in (d).

**Check.** Test H with a wave that needs no formula. A very deep tone hardly changes in a millisecond. Both copies add: 1.8 ✓. And f = 980 hertz makes exactly one turn in 1.02 milliseconds, so it is not a hole but the next top ✓.

**Answer:** (a) 35 cm, 1.02 ms. (b) 490, 1,470 and 2,450 Hz; 0.2 against 1.8, 19 dB. (c) The noise grows too, and the holes move with the mouth. (d) First hole at 13,700 Hz. (e) A weaker copy (cloth, or close to the mouth), or a shorter delay.

</details>

**6.** *Three visits to the well.* Juno has a well in the garden. A hose hangs in it, and its end is 3.7 metres above the ground of the well. The water has been measured three times this year, on the first of January, May and September: 4.2, 5.4 and 3.9 metres. Juno wants to know whether the hose will ever hang in the air.

- (a) Fit a mean and one wave with one turn a year through the three values. Give the mean, the size and the time of the highest water.
- (b) How low does the water get, and when? Will the hose hang in the air?
- (c) The wave goes exactly through all three dots. "So the model is right", says Juno. What do you say?
- (d) Suppose there is also a wave with two turns a year, because it rains in spring and in autumn. Where does it go in these three numbers? And a wave with three turns?
- (e) How many visits does it take to find a mean, a yearly wave and a half-yearly wave, and to have one visit left as a test?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Three values, evenly spread over a period: a list with N = 3. It has three drawers, and that is exactly one mean and one wave with its angle (lessons 17.2 and 17.8).

(a) Mean: 13.5/3 = **4.5 metres**. For the wave multiply by the cosine and by the sine of 0°, 120° and 240°, take the mean, and double it:

$$\begin{aligned} a &= \tfrac{2}{3}\left(4.2 - \tfrac12\cdot 5.4 - \tfrac12\cdot 3.9\right) = -0.30 \\[6pt] b &= \tfrac{2}{3}\cdot\tfrac{\sqrt3}{2}\,(5.4 - 3.9) = 0.866 \end{aligned}$$

The size is √(0.09 + 0.75) = **0.92 metres**. The angle of the arrow (−0.30, 0.866) is 109°. A month is 30°, so the highest water comes after 109/30 = 3.6 months: **in the second half of April**.

(b) The lowest is 4.5 − 0.92 = **3.58 metres**, half a year later, in the second half of October. The hose ends at 3.7. The water is below that as long as the cosine is below −0.8/0.92 = −0.87, that is 29° before and after the lowest place. By this model the hose **hangs in the air for nearly two months in autumn**.

{% include figure.html name="fm-well" caption="Three dots, and the only yearly wave through them. The lowest water falls into a time in which nobody has looked." %}

(c) A mean, a size and an angle are three numbers. Three numbers can be fitted to *any* three values. **A fit that cannot fail proves nothing.** Three visits gave a forecast, not a test. The test is a fourth visit, best in October, where the forecast is boldest.

(d) With three visits, 2 turns a year look like −1 turn: between two visits the difference is a whole turn. So the half-yearly wave **falls into the yearly one** and spoils its size and angle. A wave with three turns a year is at the same place at each visit. It **falls into the mean**. Neither leaves a trace that one could see.

(e) A mean is one number, and each wave needs two: 1 + 2 + 2 = 5. With one more for the test: **six visits**, every second month.

**Check.** The wave at 0°: 4.5 − 0.30 = 4.2 ✓. At 120°: 4.5 + 0.15 + 0.75 = 5.4 ✓. At 240°: 4.5 + 0.15 − 0.75 = 3.9 ✓.

**Answer:** (a) 4.5 m, 0.92 m, second half of April. (b) 3.58 m in the second half of October; yes, for nearly two months. (c) With three free numbers it had to fit. (d) Into the yearly wave; into the mean. (e) Six.

</details>

**7.** *The fork in the watch.* In a quartz watch swings a tiny fork of crystal, 32,768 times a second. It sits in a small metal can without air. If one stops pushing it, its swing fades like $$e^{-t/\tau}$$, with τ = 0.583 seconds. Now the can gets a leak. In air alone, without any loss in the crystal, the swing would fade with τ = 0.097 seconds.

- (a) The transform of such a fading tone is a hump at 32,768 hertz. How wide is it at half of its power, with a good can? How many millionths of the frequency is that?
- (b) With the leak both losses are at work. What is the new τ, and how wide is the hump now? Do widths here add like the sides of a right triangle, as with bells?
- (c) How long would you have to listen to see the width in (a) at all?
- (d) A cheap watch goes wrong by about 10 seconds a month. How many millionths is that? Compare with (a). How can a watch be more exact than its line is wide?
- (e) The little circuit that pushes the fork is not perfect. It pushes 5° too late. For a push with frequency f the fork answers with an angle of −arctan(2(f − f₀)/w), where w is the width. By how many seconds a month does the watch go wrong with the good can, and with the leaking one?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A swing that fades is a line with a width, and the quicker it fades, the wider it is (lesson 17.4). Two losses at once are a product in time (lesson 17.6).

(a) The hump has the width 1/(πτ) at half power:

$$w = \frac{1}{\pi\cdot 0.583} = 0.55\ \text{Hz}$$

0.55/32,768 are **17 millionths**.

(b) Two losses multiply: $$e^{-t/0.583}\cdot e^{-t/0.097} = e^{-t\,(1/0.583\, +\, 1/0.097)}$$. The rates add: 1.7 + 10.3 = 12.0, so τ = **0.083 seconds**. The width is 1/(π · 0.083) = **3.8 hertz**, that is 0.55 + 3.28. *Here the widths themselves add*, not their squares. The triangle holds for bells, and generally for the spread σ. This hump has such long tails that it has no σ. Name the shape before you use a rule for widths.

(c) One over the width: 1/0.55, about **2 seconds**. In a shorter time every line looks wider than this one.

(d) A month has 2,592,000 seconds. 10 of them are **3.9 millionths**, a quarter of the width. That is no contradiction. The width says how long the fork rings alone. The watch does not let it ring out: the circuit pushes at each swing, and always at the same place of the swing. *The middle of a hump can be known far better than its width.* What matters is only that the middle stays where it is.

(e) The swing goes on only if fork and push together are in step. So the fork has to make up for the 5°, and for this it leaves the middle by

$$\Delta f = \frac{w}{2}\tan 5^\circ = 0.0437\,w$$

The fork must be 5° early, and by the formula it is early only below f₀. So the watch runs slow. With the good can: 0.0239 hertz, or 0.73 millionths, about **2 seconds a month**. With the leak: 0.167 hertz, 5.1 millionths, about **13 seconds a month**. *The width itself does no harm. It makes every other fault seven times larger.* That is why the can must be tight.

**Check.** 3.82/0.546 = 7.0, and 13.2/1.89 = 7.0 ✓. The error of the watch grows exactly as the width does.

**Answer:** (a) 0.55 Hz, 17 millionths. (b) 0.083 s, 3.8 Hz; here the widths themselves add. (c) About 2 s. (d) 3.9 millionths; the circuit holds the middle. (e) About 2 and 13 seconds a month.

</details>

**8.** *The meter and the cheap lamp.* The voltage at the socket is v = 325 cos ωt. A cheap lamp does not draw a plain wave of current. Somebody has taken its current apart (in amperes):

$$\begin{aligned} i = 0.060\cos\omega t &- 0.045\cos 3\omega t \\[4pt] &+ 0.030\cos 5\omega t \end{aligned}$$

- (a) Which power does the electricity meter count? It takes the mean of v · i.
- (b) How large is the current as the wires feel it, that is, the root of the mean square?
- (c) The makers print "9.75 watts". The supplier says: "For us it is like 13." Who is right?
- (d) How much more heat arises in the wires than with a lamp of the same power that draws a clean wave?
- (e) In the evening many televisions and chargers are on. They draw their current only near the top of the wave and press the top flat. So the voltage itself is bent: v = 325 cos ωt − 10 cos 3ωt. What does the meter count now?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A mean of a product of waves. Different waves do not disturb each other: their product has the mean 0 (lesson 17.2).

(a) Multiply out. Only the pair with the same frequency is left:

$$P = \tfrac12\cdot 325\cdot 0.060 = 9.75$$

**9.75 watts.** The third and the fifth wave carry no power at all, because the voltage has no third and no fifth wave that would push them.

(b) For the heat each wave counts for itself: ½(0.060² + 0.045² + 0.030²) = 0.003263. The root is **0.0571 amperes**.

(c) **Both.** The lamp turns 9.75 watts into light and heat. But the wires, the fuses and the transformer have to be built for the current. 230 volts times 0.0571 amperes are 13.1. Of this only 74 per cent is used. *The other waves do no work. They travel to and fro and take up room.*

(d) The heat in a wire goes with the square of the current. A clean lamp needs only the first wave: 0.060² = 0.0036. This one has 0.0036 + 0.002025 + 0.0009 = 0.006525. That is **1.8 times** as much.

(e) Now there is a second pair with the same frequency: ½ · (−10) · (−0.045) = 0.225. The meter counts **9.98 watts**. (If the bend had the other sign, the third wave would carry power *back*. That happens when these lamps bend the voltage themselves. The wires lose a voltage in step with the current, so where i has −cos 3ωt, v gets +cos 3ωt. It must be so: the third wave heats the wires, and the power station sends only the first wave. So this heat comes back out of the lamps.)

**Check.** The parts of (d) against (b): ½ · 0.006525 = 0.0032625, and its root is 0.0571 ✓.

**Answer:** (a) 9.75 W. (b) 0.0571 A. (c) Both: 9.75 W of power, but wires for 13.1. (d) 1.8 times. (e) 9.98 W.

</details>

**9.** *A ferry for a delicate stomach.* Ira gets seasick and has to cross a bay. There is a small ferry, 25 metres long, and a large one with 125 metres. The waves run along the ship, not from the side. A long and narrow ship on a wave is lifted, roughly, by the **mean** of the height of the water along its whole length. In deep water a wave with the period T seconds is 1.56 T² metres long.

- (a) By which number is a wave of length λ multiplied when a ship of length L takes the mean?
- (b) Today a swell with a period of 8 seconds comes in, 1 metre high from the middle to the top. How far is each ship lifted when it rests? And tomorrow, with a wind sea of 5 seconds that is just as high?
- (c) For the large ship on the swell the number is negative. What does it mean?
- (d) People get seasick most easily when they go up and down about once in 5 seconds. The large ferry is fast: 15 metres a second. In what rhythm does it meet the swell when it runs against it? When it runs with it? Which speed against the swell would be the worst?
- (e) Where on the ship should Ira sit, and why?
- (f) Name two things that this model leaves out.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "The mean along its whole length" is a convolution with a block. So each wave gets the factor sinc (lesson 17.6). The meeting in (d) is a wave seen by somebody who moves.

(a) The mean of a cosine over a piece of length L round its middle is **sinc(L/λ)**, that is, sin(πL/λ)/(πL/λ).

(b) A period of 8 seconds: 1.56 · 64 = 100 metres. A period of 5 seconds: 1.56 · 25 = 39 metres.

| Ship | λ = 100 m | λ = 39 m |
| --- | --- | --- |
| 25 m | sinc 0.25 = 0.90 | sinc 0.64 = 0.45 |
| 125 m | sinc 1.25 = −0.18 | sinc 3.21 = −0.06 |

On the swell the small ferry goes **90 centimetres** up from its middle place and as far down, the large one **18**. On the wind sea it is **45** and **6**.

{% include figure.html name="fm-ferry" caption="The same swell under both ships. The small one feels the crest. The large one lies on a crest and on two valleys, and the valleys win a little." %}

(c) **It goes down when the crest is at its middle.** One crest carries the middle, but both ends hang over valleys. The mean is below zero. It is the same trap as with the mean over eleven days in lesson 17.6.

(d) In one second the ship runs 15/100 = 0.15 of a wavelength further. Against the swell it meets 1/8 + 0.15 = 0.275 waves a second: **one in 3.6 seconds**. With the swell: 1/8 − 0.15 = −0.025. The minus sign says that the ship overtakes the waves, **one in 40 seconds**. That is gentle. Worst is 0.2: 1/8 + v/100 = 0.2 gives **7.5 metres a second**. *Half speed against the swell is the wrong kind of care.*

(e) **In the middle.** The mean lifts the ship as a whole, but the slope of the water also tips it, front up and back down. The ends add this to the lift, and the place about which the ship tips does not.

(f) For example: the push of a wave gets weaker with depth, and a ship reaches down into the water. The ship is heavy and has a swing of its own (lesson 15.4), so near this pace it answers more strongly. A hull is narrower at its ends, so the ends count less than the middle.

**Check.** Two cases without a formula. A wave much longer than the ship lifts it fully: sinc 0 = 1 ✓. A wave exactly as long as the ship has as much crest as valley under it: sinc 1 = 0 ✓.

**Answer:** (a) sinc(L/λ). (b) 90 and 18 cm; 45 and 6 cm. (c) Down while the crest is at the middle. (d) 3.6 s; 40 s; 7.5 m/s. (e) In the middle. (f) Depth, the ship's own swing, the shape of the hull.

</details>

**10.** *When did this water melt?* A glacier stream runs through a village. On the ice most snow melts at 2 in the afternoon. In the village the water is highest at 11 at night. "So it needs nine hours", says everybody. Pax is not so sure and takes a record of the whole summer, the temperature on the ice and the height of the water, hour by hour.

- (a) Which other times are possible besides nine hours, if one has only the daily up and down?
- (b) The melting is not a plain wave. It has a second wave with two turns a day, and a third. Could these decide it?
- (c) In the record there are also warm and cold spells. Pax takes both apart. For waves with a period of five days the water lags by an angle of 99°, for those of three days by 165°, for those of one day by 135°. How long does the water need?
- (d) Draw the angle over the frequency. What should one see if there is a plain delay?
- (e) A neighbour says: "It does not travel at all. The water only mixes in the lake below the ice. A lake makes everything later, too." In a well mixed lake the outflow has the factor 1/(1 + 2πifT). How do the angles contradict this?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A delay is a straight line in the angles (lesson 17.5). And one angle alone never tells how many whole turns are missing.

(a) 9 hours, or a day more, or two: **9, 33, 57 hours** and so on.

(b) **No.** A wave with n turns a day, delayed by a whole day, has made n whole turns. *Everything that repeats each day looks the same after a day*, whatever its shape. To get rid of the doubt, one needs something that does *not* repeat each day.

(c) Five days are 120 hours. 99° of 360° are 0.275, and 0.275 · 120 = **33 hours**. For three days: 165/360 · 72 = 33 hours as well. For one day: 33 hours are 495° = 360° + 135° ✓. All three agree. (Nine hours would give 27° and 45° for the two long waves.)

(d) The angle is 360° · f · τ: **a straight line through zero** with the slope τ. The dot at one wave a day has to be lifted by a whole turn, and then it lies on the line.

{% include figure.html name="fm-melt" caption="Three measured angles. Only the line for 33 hours meets the two slow waves, and it meets the daily one after a whole turn." %}

(e) The arrow 1 + 2πifT points to the right and up. However large f and T are, its angle stays **below 90°**. So one lake can never delay a wave by 99° or 165°. And its angles do not lie on a straight line, they bend towards 90°. *A mixing makes waves smaller and a little later. A journey leaves them as they are and makes them later by the same time.* (Several lakes one after the other can pass 90°. But then the daily wave would be hardly visible.)

**Check.** Use one day that everybody remembers. After a cold week came a single hot day. If the water needs 33 hours, the high water came not in the night after it, but in the next night. Somebody in the village will know.

**Answer:** (a) 33, 57, … hours. (b) No. (c) 33 hours. (d) A straight line through zero. (e) One lake stays below 90°.

</details>

**11.** *The voice full of helium.* Someone breathes in a little helium at a party and speaks like a duck. In the throat the vocal folds open and close, here 120 times a second. The throat and the mouth above them are a tube. It makes some tones loud and others not: those near 500, 1,500 and 2,500 hertz, for a plain "uh". In the mixture of air and helium sound is 1.7 times as fast as in air.

- (a) Write the voice as a convolution. What are the two parts, and what are their transforms?
- (b) Which part changes with the helium? Where do the loud places go?
- (c) Does the voice get higher? Say what a singer with a perfect ear would measure.
- (d) A recording of the same voice in air is played 1.7 times too fast. That also sounds like a duck. How do you tell the two from their pictures of waves?
- (e) Divers in the deep breathe helium, and their radio makes their words understandable again. What does the machine have to do to the picture of waves?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A row of pushes, and each of them sets off the same ring: a convolution. So the pictures multiply (lessons 17.6 and 17.7).

(a) The voice is **pushes ∗ ring of the tube**. The pushes come 120 times a second. Their transform is a comb: **lines at 120, 240, 360, … hertz**. The ring of the tube has a transform with humps at 500, 1,500 and 2,500: **the envelope**. The product is lines under humps.

(b) **Only the tube.** In a tube of the same length a tone fits when its waves have the right length. With faster sound the same length belongs to a higher frequency. All humps move by 1.7: to **850, 2,550 and 4,250 hertz**. The vocal folds swing by their own weight and tension and hardly care which gas passes.

(c) **No, the pitch stays.** The lines are still 120 hertz apart, and this distance is the pitch that a singer names. What has changed is *which* lines are loud: in air the 4th (480 hertz), with helium the 7th (840 hertz). We hear that as the voice of a much smaller head.

(d) Too fast stretches **everything** by 1.7, the envelope and the lines. The humps are at the same places as with helium, but the lines are 204 hertz apart. *Measure the distance of the lines, not the humps.* The recording is also shorter, and the helium sentence is not.

{% include figure.html name="fm-voice" caption="Lines under humps. Helium moves the humps and leaves the lines. The fast tape moves both." %}

(e) It has to **pull the envelope together by 1.7 and leave the lines where they are**. So it must first separate the two factors: the smooth shape from the quick up and down of the lines. (A tape that runs more slowly would be wrong. It would pull the lines together, too, and make a giant out of the duck.)

(Please do not try it with a bottle of gas. Lungs full of helium hold no oxygen. One faints within a few breaths, and people have died from it.)

**Check.** A child has a shorter tube *and* lighter vocal folds. So both move, and a child sounds more like the fast tape than like helium ✓.

**Answer:** (a) Pushes ∗ ring; lines times an envelope. (b) The tube; 850, 2,550, 4,250 Hz. (c) No; the lines stay 120 Hz apart. (d) By the distance of the lines, 120 against 204 Hz. (e) Pull the envelope together, leave the lines.

</details>

**12.** *Why a year should have 364 days.* A museum counts its visitors each day. On Mondays it is closed. Lane puts a whole year, 365 values, into a computer, to see which waves there are. The weekly wave comes out smeared over many drawers. A colleague throws away one single day, and the picture is clean.

- (a) In which drawer does the weekly wave stand with 365 days, and with 364?
- (b) Which parts of the weekly wave land in the drawers 51, 52 and 53 with 365 days? (Use sinc.) What is so special about 364?
- (c) The yearly wave does not fit into 364 days exactly either: a year has 365.25. Why is that not bad?
- (d) To see the slow changes, Lane takes a mean over 7 days. What happens to the weekly wave, and to waves with two and three turns a week? What happens to a wave of 30 days, of 14 days and of 10 days?
- (e) The director compares "this March" with "last March". What is wrong with it, and what is better?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A wave that does not fit into the list leaks (lesson 17.8). And a mean over exactly one period kills this period (lesson 17.6).

(a) 365/7 = **52.14**: between two drawers. 364/7 = **52** exactly.

(b) The drawer k gets the share sinc(52.143 − k).

- 51: sinc 1.143 = **−0.12**
- 52: sinc 0.143 = **0.97**
- 53: sinc(−0.857) = **0.16**

And so it goes on with all drawers, like one over the distance. With 364 days the list ends exactly at the end of a week. Then each of the other drawers is a whole number away from the wave, and sinc is 0 there. *Choose the length of the list so that the wave you know fits.*

{% include figure.html name="fm-museum" caption="One day less, and the smear is gone. The weekly wave has size 1 in both pictures." %}

(c) 364/365.25 = 0.997 turns. The nearest whole number is only 0.003 away, so the leak is a few thousandths. It is the **distance to a whole number** that counts, not the number of days that are missing.

(d) In 7 days a weekly wave makes 1, 2 or 3 whole turns. So all three have the mean **0**, whatever the shape of the week. The slower ones get the factor of a mean of 7 values:

| Period | Factor |
| --- | --- |
| 30 days | 0.91 |
| 14 days | 0.64 |
| 10 days | 0.37 |

So a wave of 30 days comes through well, but a school holiday of a week or two looks flatter than it was.

(e) March has 31 days. That is four weeks and three days. One March has five Saturdays, another has four. **Compare 28 days with the 28 days that began 364 days earlier.** Then both have four of each weekday. (And look where Easter was. This is a wave that no calendar holds still.)

**Check.** (b) No energy gets lost: 0.97² + 0.16² + 0.12² = 0.98. The missing 2 per cent are in the drawers further out ✓.

**Answer:** (a) 52.14 and 52. (b) −0.12, 0.97, 0.16; with 364 it fits. (c) It misses a whole number by only 0.003. (d) All three become 0; 0.91, 0.64, 0.37. (e) Different weekdays; compare with 364 days earlier.

</details>

## Problems 13 to 24

**13.** *True, false, or it depends.* Give a reason for each, or an example against it.

- (a) A wave that is twice as large carries twice as much energy.
- (b) If two functions have the same sizes $$\lvert\hat g(f)\rvert$$ everywhere, they are the same function.
- (c) A sound that lasts only one second has no waves above some highest frequency.
- (d) If you look more than twice as often as the highest frequency there is, nothing gets lost.
- (e) The fast Fourier transform is quicker because it is a little less exact.
- (f) If you append zeros to a list, you can tell two close tones apart better.
- (g) A sum of endlessly many smooth waves is smooth.
- (h) A tool that adds and does not look at the clock can make tones that were not in the sound before.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Each sentence contains a word like "everywhere", "same" or "more". Look for the odd case first.

(a) **False.** The energy goes with the square: four times as much (lesson 17.2).

(b) **False.** Play a song an hour later, or play it backwards. All sizes stay, and it is not the same song. The angles hold the *when* (lesson 17.5).

(c) **False.** Whatever is cut off in time has waves of all frequencies, only weaker and weaker ones. Nothing but zero itself ends on both sides (lesson 17.5).

(d) **True**, if there is really nothing at all above, and if the looks go on for ever. In practice both hold only nearly. That is why one looks a bit more often and puts a filter in front (lesson 17.7).

(e) **False.** It is the same sum in a cleverer order, and it gives the same numbers. With real rounding it is usually even *more* exact, because each value goes through far fewer steps (lesson 17.8).

(f) **False.** You get more points on the same curve. The hump of each tone stays as wide as before, one over the time that you listened. *Zeros add no knowledge* (lesson 17.8).

(g) **It depends** on how fast the sizes fall. With 1/n it can be a square wave, which jumps. With 1/n² it cannot jump, but it can still have corners, like the triangle (lesson 17.1). If the sizes fall faster than every power of 1/n, for example like 1/2ⁿ, the sum is smooth in every respect.

(h) **False.** One wave goes in, and the same wave comes out, larger or smaller and later. New tones come from tools that do not add, like a loudspeaker that is turned up too far, or that do look at the clock, like a flickering lamp (lesson 17.3).

**Check.** For (h) use a tool that you know. Echo: no new tones ✓. A mean: none ✓. Squaring: cos² has the double frequency, and squaring does not add ✓.

**Answer:** (a) False. (b) False. (c) False. (d) True, with two conditions. (e) False. (f) False. (g) It depends. (h) False.

</details>

**14.** *How two channels fit into one radio.* When stereo came, millions of people had radios for one channel, and they should go on working. A station has a left signal L and a right signal R, both with tones up to 15 kilohertz. It sends one single signal (all numbers in kilohertz, time in milliseconds):

$$\begin{aligned} s = (L + R) &+ (L - R)\cos(2\pi\cdot 38\,t) \\[4pt] &+ \text{help} \end{aligned}$$

The help is a weak, pure tone at 19.

- (a) Which frequencies does each of the three parts take up? Draw them.
- (b) What does an old radio play, whose loudspeaker gives nothing above 15?
- (c) How does a stereo radio get L − R back? Show it with a formula. How does it then get L and R?
- (d) The radio has to make the wave with 38 itself, and it makes it with a wrong angle φ. What comes out? How much of the right channel is heard on the left with φ = 30°?
- (e) Why does the station send help at 19 and not directly at 38?
- (f) In this kind of radio the hiss is not equally strong everywhere. Its power in a small band is proportional to f². How much more hiss is in the band of L − R than in the band of L + R? What does a car radio do when the station gets weak?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Times a cosine" means moved: every tone goes up and down by 38 (lesson 17.5). That puts something in a free place.

(a) L + R: **0 to 15**. L − R is moved to both sides of 38: **23 to 53**. Between 15 and 23 is a gap, and in its middle stands the help, at **19**.

{% include figure.html name="fm-stereo" caption="Three things side by side. Nothing overlaps, so everything can be taken apart again." %}

(b) **L + R**, both together. That is exactly what a radio with one loudspeaker should play. Nobody had to buy anything.

(c) Move once more. Multiply by 2 cos(2π · 38t):

$$\begin{aligned} (L - R)&\cdot 2\cos^2(2\pi\cdot 38\,t) \\[4pt] &= (L - R)\,(1 + \cos(2\pi\cdot 76\,t)) \end{aligned}$$

The first part is L − R in its old place. The second is at 76, and what was L + R is now round 38. A filter that lets only the tones up to 15 pass leaves **L − R alone**. Then add and subtract: (L + R) + (L − R) = 2L, and (L + R) − (L − R) = 2R.

(d) 2 cos x · cos(x + φ) = cos φ + cos(2x + φ). After the filter **(L − R) cos φ** is left. On the left comes

$$\tfrac12\left[(L+R) + (L-R)\cos\varphi\right]$$

With 30° these are 0.933 L + 0.067 R. **7 per cent of the right channel is on the left**, 23 decibels weaker than what belongs there. With 90° nothing is left of the difference, and both sides play the same.

(e) At 38 it would stand **in the middle of L − R**. There the deep tones of the difference begin directly on both sides, and no filter gets the help out cleanly. At 19 it stands alone in a gap. From 19 one gets 38 by doubling, for example by squaring: cos² x = ½ + ½ cos 2x.

(f) Add up f² over the bands: for L + R from 0 to 15, 15³/3 = 1,125. For L − R from 23 to 53, (53³ − 23³)/3 = 45,570. That is **about 40 times as much**. So a weak station hisses first of all in the difference. *A car radio then turns L − R down.* The music gets narrow, but it does not hiss.

**Check.** (d) with φ = 0: ½[(L + R) + (L − R)] = L ✓, and nothing of R.

**Answer:** (a) 0–15, 19, 23–53. (b) L + R. (c) Move by 38 again, filter, add and subtract. (d) (L − R) cos φ; 7 per cent, 23 dB weaker. (e) At 19 it stands alone. (f) About 40 times; it goes over to one channel.

</details>

**15.** *The answer of the brain.* A child is too small to say what it sees. So the doctor shows a pattern that flashes, and measures with small discs on the back of the head. The brain answers each flash with a little bump of 5 microvolts. The rest of what the brain does looks like noise of 50 microvolts. The computer takes the piece after each flash and forms the mean of all pieces.

- (a) How large is the noise after 400 flashes? How many flashes does it take until the bump is five times as large as the noise?
- (b) From the wires in the wall comes a hum of 50 hertz and 10 microvolts. The doctor flashes exactly 2 times a second. What happens to the hum in the mean?
- (c) Now 2.1 times a second. By how many turns does the hum go on from flash to flash? How much of it is left, at most, after 400 flashes?
- (d) How long does the examination in (a) last with 2.1 flashes a second?
- (e) The answer does not come after exactly the same time. It scatters by σ = 10 milliseconds. What does that do to the mean? What remains of a part of the bump that swings 5 times a second, and of one that swings 20 times?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Taking the mean over many looks at a fixed rhythm: that is sampling with the rhythm of the flashes. A hum that fits into the rhythm stands still (lesson 17.7). Scatter in time is a blur (lesson 17.6).

(a) Noise falls with the root of the number: 50/√400 = **2.5 microvolts**. For 1 microvolt one needs √N = 50, so **2,500 flashes**.

(b) Between two flashes the hum makes 50/2 = **25 whole turns**. So it is at the same place at each flash, and the mean leaves it **as it is: 10 microvolts**, twice the bump. *More flashes do not help at all.* A mean removes only what is out of step.

(c) 50/2.1 = 23.81 turns: at each flash the arrow goes on by 0.81 of a turn. The sum of N arrows with equal steps never gets larger than 1/sin(π · 0.8095) = 1.775 arrows. So of the hum is left at most

$$\frac{10\cdot 1.775}{400} = 0.044\ \text{microvolts}$$

(d) 2,500/2.1 = 1,190 seconds, **20 minutes**. That is long for a small child. It is a good reason to make the noise smaller before one takes means.

(e) The mean is the bump **∗ the scatter**. If the scatter is a bell, a wave with f hertz is multiplied by $$e^{-2\pi^2 f^2\sigma^2}$$. With 5 hertz: $$e^{-0.049}$$ = **0.95**. With 20 hertz: $$e^{-0.79}$$ = **0.45**. So the mean shows a bump that is lower and wider than each single one. *A flat mean does not prove a weak answer. It can also be a strong one that is not on time.*

**Check.** (c) in the rhythm of (b): a step of 25 turns is a step of 0, all arrows point the same way, and the sum is N arrows long ✓.

**Answer:** (a) 2.5 µV; 2,500. (b) It stays at 10 µV. (c) By 23.81 turns; at most 0.044 µV. (d) 20 minutes. (e) Lower and wider; 0.95 and 0.45.

</details>

**16.** *Which disc is it?* A music disc has a spiral track, and its turns lie 1.6 micrometres apart. On a film disc they are 0.74 apart, and on the newest kind 0.32. Seen from close by, that is a row of equal lines. Red light with a wavelength of 650 nanometres falls straight down on it.

- (a) A row of lines at the distance d has waves with 1/d lines per metre, and with whole multiples of it. Light that leaves under the angle θ belongs to sin θ/λ waves per metre. Write the condition for the bright directions.
- (b) Under which angles does the red light come back from the music disc? From the film disc? From the newest?
- (c) Why do you see rainbows on the first two, and hardly any on the third when light falls straight on it?
- (d) The spot of light is 1 millimetre wide. How many lines of the film disc does it hit? How far apart may two wavelengths be so that one can still tell them apart?
- (e) You have an old disc, a red laser pointer and a wall one metre away. How do you measure the distance of the tracks?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Something that repeats in space has only certain waves, just like something that repeats in time. The angle is the frequency (lessons 17.4 and 17.7).

(a) The disc offers m/d waves per metre, with m = 0, 1, 2 and so on. The light needs sin θ/λ. Together:

$$\sin\theta = \frac{m\,\lambda}{d}$$

(b) Music disc: 0.65/1.6 = 0.406 gives **24°**, twice as much **54°**, and three times is more than 1: there is no third. Film disc: 0.65/0.74 = 0.878 gives **61°**, and no second. The newest: 0.65/0.32 = 2.03. **Nothing** except straight back.

{% include figure.html name="fm-disc" caption="The finer the tracks, the wider the angle. On the finest disc not even the first direction exists." %}

(c) The angle depends on λ, so each colour leaves in its own direction. On the film disc red goes to 61° and blue (450 nanometres) to 37°. That is the rainbow. On the newest disc every visible λ is larger than 0.32 micrometres, so sin θ would have to be more than 1. *A mirror whose pattern is finer than the light looks like a plain mirror.* (Light that comes in at a slant can still make some colour.)

(d) 1 millimetre over 0.74 micrometres: about **1,350 lines**. Count in waves per metre, as in (a). The first bright direction stands at 1/d. The row is cut off after 1 millimetre, so this peak is about 1/(1 millimetre) wide. The width is to the place as 0.74 micrometres to 1 millimetre, that is one part in 1,350. Two colours whose wavelengths differ by less fall into the same peak. So two wavelengths can be told apart when they differ by one part in 1,350. For red this is 650/1,350 = **0.5 nanometres**. It is the old rule again: *look longer, and you separate more finely.* Here "longer" means a wider spot.

(e) Put the disc upright, facing the wall, one metre away. Hold the pointer at the wall and let the light fall straight on the disc, so that the middle spot goes back into the pointer. Measure how far the first spot on the wall is from the pointer. For a music disc it is tan 24° = 0.44 metres. Then tan θ gives θ, and d = λ/sin θ. (Never let the reflected spot run over anybody's eyes.)

**Check.** Turn (b) round: 0.65/sin 24.0° = 1.60 micrometres ✓.

**Answer:** (a) sin θ = mλ/d. (b) 24° and 54°; 61°; none. (c) sin θ would have to be more than 1. (d) About 1,350; 0.5 nm. (e) From the distance of the first spot, d = λ/sin θ.

</details>

**17.** *The loudspeaker with a hole.* A box has a large loudspeaker for the low tones and a small one for the high ones. The border is at 2,500 hertz. With u = f/2,500, the large one gets the signal times 1/(1 + iu)², and the small one gets it times (iu)²/(1 + iu)². Ren has built the box from a kit. It sounds as if something in the middle was missing.

- (a) How large are both parts at the border, for u = 1? And at which angle to each other?
- (b) Add the two. What comes out for all u, and what for u = 1?
- (c) Ren turns the two wires of the small loudspeaker round. Calculate the size of the sum now.
- (d) With the simpler parts 1/(1 + iu) and iu/(1 + iu) the sum is always 1, without any turning. Why does hardly any maker use them? Compare what the small loudspeaker gets at a quarter of the border, u = ¼.
- (e) The small loudspeaker sits 3 centimetres further back than the large one. What happens at the border in the box from (c)? Sound goes 343 metres in a second.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two tools side by side that do not look at the clock. So for each frequency two arrows are added, and what counts is their angle (lesson 17.3).

(a) (1 + i)² = 2i. The low part is 1/(2i) = −i/2. The high part is i²/(2i) = −1/(2i) = i/2. Both have the size **½**, and they point in **opposite directions**, 180°.

(b) The sum is

$$\frac{1 - u^2}{(1 + iu)^2}$$

At the border it is **0**. Exactly where both loudspeakers work equally hard, one hears nothing. The large one pushes when the small one pulls. This is the hole.

(c) The turned wires give the high part a minus sign. Now the sum is

$$\frac{1 + u^2}{(1 + iu)^2} = \frac{(1 + iu)(1 - iu)}{(1 + iu)^2} = \frac{1 - iu}{1 + iu}$$

Above and below the line are mirror images, so the size is **1 for each u**. The wires that look wrong are right. (Only the angle still changes with u: the high tones come a tiny bit differently in time. Hardly anybody hears it.)

{% include figure.html name="fm-speaker" caption="Low part, high part and their sum. The dashed line is the sum after the wires of the small loudspeaker have been turned round." %}

(d) At u = ¼, that is at 625 hertz, the simple high part has the size ¼/√(1 + 1/16) = **0.24**. The other has (1/16)/(1 + 1/16) = **0.06**, four times less, and so only a seventeenth of the power. *The small loudspeaker cannot move far enough for low tones, and it breaks.* The steeper parts protect it. The price is that one has to look after the angles.

(e) 3 centimetres are 0.0875 milliseconds. At 2,500 hertz that is 0.219 of a turn, 79°. Two arrows of size ½ with an angle of 79° between them have the sum cos(39.4°) = **0.77**. That is 2.2 decibels less. It is not a hole, but one can hear it. Good boxes therefore bring both to the same distance from the ear, or delay the one that is nearer.

**Check.** For u near 0 the sum in (b) and in (c) is 1 ✓: only the large one plays. For very large u the sizes are 1 as well: only the small one plays. *All that is hard happens at the border.*

**Answer:** (a) ½ and ½, opposite. (b) (1 − u²)/(1 + iu)²; 0. (c) 1 everywhere. (d) 0.24 against 0.06. (e) 0.77, 2.2 dB less.

</details>

**18.** *The toy with the gears.* A plastic wheel with teeth rolls round inside a ring with teeth. A pen sits in a hole of the wheel. Out come flowers. One of them is drawn by two arrows:

$$z(t) = 5\,e^{it} + 2\,e^{-4it}$$

- (a) How far from the middle is the pen at most, and at least?
- (b) How many tips does the flower have? Show it by letting t go on by a fifth of a turn.
- (c) Somebody calculates the area with the formula π(1 · 5² − 4 · 2²) from lesson 17.3 and gets 28.3. They count the squares on the paper inside the flower and get 44.5. Who is wrong?
- (d) How long may the second arrow be at most, so that the tips have no loops?
- (e) The ring has R teeth and the wheel r teeth. The first arrow turns once while the second turns (R − r)/r times the other way. How many tips has the flower with 96 and 36 teeth, and after how many rounds does it close?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A closed curve as a sum of turning arrows (lesson 17.3). Everything follows from two numbers: how long, and how fast.

(a) When both arrows point the same way: 5 + 2 = **7**. When they point opposite ways: 5 − 2 = **3**.

(b) Let t grow by 72°. The first arrow turns by 72°. The second turns by −4 · 72° = −288°, and that is the same as +72°. So **the whole picture turns by 72° and falls on itself**: five equal parts, **five tips**. In general there are as many tips as the *difference* of the two turning numbers, here 1 − (−4) = 5, if these have no common factor.

{% include figure.html name="fm-gears" caption="The two arrows, and the curve that they draw. Each tip has a small loop." %}

(c) **Nobody.** They count different things. The formula counts with a sign: what the pen goes round against the clock counts as plus, and what it goes round with the clock counts as minus. The pen runs through the five small loops the other way. The star in the middle has 36.4, the loops together 8.1. 36.4 − 8.1 = 28.3, and 36.4 + 8.1 = 44.5 ✓. *Before you use a formula for the area, see whether the curve crosses itself.*

(d) At a tip both arrows point outwards. There the first pushes the pen forwards with the speed 5, and the second pushes it back with 4 · 2 = 8. The pen runs backwards for a moment, and that makes the loop. There is none as long as 4c ≤ 5: **c = 1.25** at most. With exactly 1.25 the pen stops for a moment, and the tips are sharp.

(e) (96 − 36)/36 = 5/3. While the first arrow turns 3 times, the second turns 5 times the other way. So the flower closes **after 3 rounds** and has 3 + 5 = **8 tips**. Shorter: 96/36 = 8/3 in lowest terms.

**Check.** The flower of the problem as gears: (R − r)/r = 4, so R = 5r, for example 100 and 20 teeth. 100/20 = 5/1: five tips after one round ✓.

**Answer:** (a) 7 and 3. (b) Five. (c) Both are right; the formula counts the loops as minus. (d) 1.25. (e) 8 tips after 3 rounds.

</details>

**19.** *Pass the parcel.* Eight children sit in a ring. Child 0 holds a parcel. In each round a die is thrown. With 1 or 2 the parcel goes to the left, with 3 or 4 it stays, with 5 or 6 it goes to the right. When the music stops, whoever holds it may keep it.

- (a) One round is a convolution on the ring. By which number is the wave with k turns round the ring multiplied?
- (b) Calculate these numbers for all k. Which wave lives longest?
- (c) Where is the parcel after 10 rounds? Give the chance for child 0 and for child 4, opposite.
- (d) After how many rounds do all chances differ from 1/8 by less than one hundredth of it?
- (e) How does the answer to (d) change with sixteen children?
- (f) Somebody leaves out "it stays": a coin decides between left and right. What goes wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "The same rule for each child" means: it does not look at the place. So waves round the ring only get a factor, and ten rounds are the tenth power (lessons 17.6 and 17.8).

(a) A third goes to each side, a third stays. For the wave with k turns:

$$\begin{aligned} H_k &= \frac{1 + e^{i\alpha} + e^{-i\alpha}}{3} \\[8pt] &= \frac{1 + 2\cos\alpha}{3},\ \ \alpha = \frac{2\pi k}{8} \end{aligned}$$

(b)

| k | 0 | 1, 7 | 2, 6 | 3, 5 | 4 |
| --- | --- | --- | --- | --- | --- |
| H | 1 | 0.805 | 0.333 | −0.138 | −0.333 |

The mean always stays: nobody loses the parcel. Of the rest the **longest wave**, k = 1, lives longest.

(c) At the start all drawers are 1, because the parcel is one single bang. After 10 rounds drawer k holds $$H_k^{10}$$. The way back divides by 8. For child 0 all waves add:

$$\tfrac18\left(1 + 2\cdot 0.805^{10} + \dots\right) = 0.153$$

For child 4 the odd waves have the other sign: ⅛(1 − 2 · 0.114 + …) = **0.097**. After 10 rounds **15.3 per cent against 9.7**. The start can still be seen.

(d) What remains is mostly the wave k = 1, and against 1/8 it has the size $$2\cdot 0.805^{s}$$. This shall be less than 0.01, so s > ln 200/(−ln 0.805) = 24.4: **25 rounds**.

{% include figure.html name="fm-parcel" caption="The chances round the ring. The dashed line is one eighth. After 25 rounds nobody could guess who began." %}

(e) Now α = 2π/16, and H₁ = 0.949. ln 200/(−ln 0.949) = 101.7: **102 rounds**, about four times as many. For long waves H is nearly 1 − α²/3, so twice as many children need four times as long. It is the law of everything that spreads by small steps to and fro: twice the way, four times the time.

(f) Then $$H_k = \cos\alpha$$, and for k = 4 it is **−1**. This wave never dies. It is the wave "even and odd": after an even number of rounds the parcel is always with a child of even number. *A factor of size 1 is a memory that never fades.* To stay now and then is the cure. It has a small price: the coin gives k = 1 the factor cos 45° = 0.707, the die 0.805, so with the die the long wave needs 25 rounds and not 15. But it does fade, and so do all the others.

**Check.** Two rounds by foot. Child 0 gets the parcel back when it stays twice, or goes there and back: 3 of 9 ways, 0.333. By waves: ⅛(1 + 2 · 0.648 + 2 · 0.111 + 2 · 0.019 + 0.111) = 0.333 ✓.

**Answer:** (a) (1 + 2 cos α)/3. (b) See the table; k = 1. (c) 0.153 and 0.097. (d) 25. (e) 102, about four times. (f) The wave of even and odd never dies.

</details>

**20.** *A ship in the fog.* Under a small boat hangs a microphone in the water. One hears nothing but an even hiss, and yet somebody with a good ear says: "A big ship, and slow." The blades of a ship's screw tear the water, and that hisses. The hiss gets a little louder each time a blade passes the water that the hull has slowed down.

- (a) Kit takes the sound apart and looks for a line at 11 hertz. There is none, only a broad hill of hiss at some thousand hertz. Why?
- (b) What must one do to the sound first, so that the line appears?
- (c) After that Kit finds lines at 2.2, 4.4, 6.6, 8.8, **11.0**, 13.2 and **22.0** hertz. The bold ones are strong. How many blades has the screw, and how many turns a minute does it make? Why are there weak lines at all?
- (d) An hour later the list reads: 1.8, 2.2, 3.6, 4.4, 5.4, 6.6, **7.2**, 8.8, 9.0, **11.0**, **14.4**, **22.0**. What has happened?
- (e) How long must Kit listen to be able to separate 1.8 from 2.2? And 7.2 from 7.3, if a third ship came?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Lines at equal distances are something that repeats. But what repeats here is not the sound. It is its **loudness**.

(a) The sound is hiss times a slow swell: n(t) · (1 + m cos 2πFt). The hiss n is as often up as down. *Its mean is zero at each moment, also when it is loud.* So if you multiply by a wave with 11 hertz and take the mean, nothing is left. The swell only moves the hiss by 11 hertz to both sides, and a hill that is moved a little is still a hill.

(b) **Square it**, or take the size without the sign. n² is never negative. Its mean is large when the hiss is loud and small when it is soft. So the swell itself now stands in the signal, and the transform finds it.

{% include figure.html name="fm-hiss" caption="The same half second twice. Above there is no slow wave to be found. Below, after squaring, it is there: the thick curve is its mean." %}

(c) All lines are multiples of **2.2 hertz**: that is one turn of the screw, **132 turns a minute**. The strong ones are at each fifth: **five blades**. If all blades were exactly alike, there would be *only* 11, 22 and so on, because after a fifth of a turn everything would be as before. The weak lines say that no blade is quite like the other. (It is the dead cylinder of Problem 3, only milder.)

(d) **A second ship.** Take away the ladder of 2.2. What remains is 1.8, 3.6, 5.4, 7.2, 9.0 and 14.4, a ladder of 1.8. The strong ones are 7.2 and 14.4, each fourth: **four blades, 108 turns a minute**.

(e) One over the difference: 1/0.4 = **2.5 seconds** at least, and better twice as long. For 7.2 and 7.3: 1/0.1 = **10 seconds**.

**Check.** Do both ladders explain every number in the list? 1.8 · (1, 2, 3, 4, 5, 8) and 2.2 · (1, 2, 3, 4, 5, 10) ✓. Nothing is left over, so nobody needs a third ship.

**Answer:** (a) The hiss has the mean zero, loud or not. (b) Square it. (c) Five blades, 132 turns a minute; the blades are not quite alike. (d) A second ship, four blades, 108 turns a minute. (e) 2.5 s; 10 s.

</details>

**21.** *The flag on the Moon.* "If the telescopes are so good", somebody asks, "why does nobody photograph the flag that was left on the Moon?" The flag is about 1.5 metres wide, the Moon is 384,400 kilometres away, and the mirror of the space telescope Hubble measures 2.4 metres.

- (a) Light from the direction θ (a small angle) runs over the mirror as a wave with θ/λ turns per metre. The mirror sees it only on a piece of the width D. Which picture does the telescope make of one single star? Where is its first zero?
- (b) How small an angle can Hubble separate, with light of 550 nanometres? How many metres on the Moon is that?
- (c) How wide would a mirror have to be so that the flag is just one single dot of its own?
- (d) In 2012 a probe photographed the shadows of some of these flags, with a mirror of only 20 centimetres. How is that possible?
- (e) In 2019 the first picture of the shadow of a black hole was made, with radio waves of 1.3 millimetres. The ring in it has a width of 42 millionths of a second of arc. How large must the "mirror" be, and how did they do that?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Only on a piece of the width D" is a wave that is cut off. It is the rule of listening for a short time, with metres in place of seconds (lessons 17.4 and 17.5).

(a) A block of width D has the transform sinc(D · θ/λ). So **a star becomes a spot with weak rings**, and the first zero is where D · θ/λ = 1: **θ = λ/D**. (This is the light wave. The camera counts its energy, so the picture shows sinc². The zeros stay where they are.) (For a round mirror it is 1.22 λ/D. The rule stays the same: wavelength over width.) *One star or two stars closer than this look the same.*

(b) 550 · 10⁻⁹/2.4 = 2.3 · 10⁻⁷. That is 0.047 seconds of arc. Times 384,400,000 metres: **88 metres**. For Hubble, a football pitch on the Moon is hardly more than one dot.

(c) λ/D = 1.5/384,400,000 gives D = 550 · 10⁻⁹ · 384,400,000/1.5 = **141 metres**. And that would be only one dot, without stripes.

(d) **It was close.** The probe flew at a height of some 50 kilometres and not at 384,400. With 0.2 metres: 550 · 10⁻⁹/0.2 · 50,000 = 0.14 metres. (Its camera took dots of about half a metre.) And a shadow in the low Sun is much longer than the flag is wide. *You can win with a larger mirror or with a shorter way. Here the way was 7,700 times shorter.*

(e) 42 millionths of a second of arc are 2.0 · 10⁻¹⁰ as an angle. To see a *ring* one must separate half of that, 10⁻¹⁰. So D = 0.0013/10⁻¹⁰ = 13,000,000 metres: **as large as the Earth**. They took eight telescopes at six places on the Earth. Two of them at the distance d act like two small humps far apart. Each pair measures **one single wave** of the picture, the one with d/λ turns per unit of angle. The Earth turns, the distances change, and so each pair collects many waves. From these the picture is put together. *It is an inverse Fourier transform with most of the values missing*, and so the hard part was to fill the gaps honestly.

**Check.** Your own eye: the pupil has 3 millimetres. 550 · 10⁻⁹/0.003 = 1.8 · 10⁻⁴, a bit more than half a minute of arc. Eye tests take one minute of arc as good sight ✓.

**Answer:** (a) A spot of the shape sinc; at λ/D. (b) 2.3 · 10⁻⁷, 88 metres. (c) 141 metres. (d) It was only about 50 km away. (e) About as large as the Earth; pairs of telescopes each measure one wave.

</details>

**22.** *Why music is small.* On a disc one channel of music takes 44,100 values a second, with 16 bits each. A compressed file of the same music takes a tenth of that or less, and most people hear no difference. Where have the other nine tenths gone?

- (a) The program cuts the music into pieces of 1,024 values. How long is a piece? How many hertz are between two drawers?
- (b) A piece has 512 useful drawers with two numbers each. In a piece of piano music 20 drawers are strong, 100 are weak, and the rest lies below what the ear can hear next to the strong ones. The strong numbers get 8 bits, the weak ones 3, the rest none. How many bits does the piece take? How many times smaller is it?
- (c) How does one get to "8 bits" for a drawer? A strong drawer has the size 1,000, and next to it the ear does not notice errors up to about 4.
- (d) Why does this not work without the transform? And with which sound does it not work even with it?
- (e) In a piece there is silence, and 12 milliseconds after its beginning somebody hits castanets. Where does the error go that was made in the drawers? What does the listener hear, and what can the program do?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The transform saves nothing by itself: 1,024 numbers go in, 1,024 come out. It only *sorts*. One saves afterwards, where a few numbers hold nearly all of the energy (lessons 17.2 and 17.8).

(a) 1,024/44,100 = **23 milliseconds**, and 44,100/1,024 = **43 hertz**.

(b) 2 · (20 · 8 + 100 · 3) = 2 · 460 = **920 bits**. Before, it was 1,024 · 16 = 16,384. That is **18 times smaller**, about 40,000 bits a second in place of 705,600. (A real file also has to say which drawers get how many bits. So it is a bit larger.)

(c) The number lies between −1,000 and 1,000. It may be wrong by 4 to each side, so a step may be 8 wide. It is enough to know in which of 2,000/8 = 250 steps it lies, and log₂ 250 = 7.97: **8 bits**. *You pay for size over allowed error, and one bit less doubles the error.* The ear hears badly next to a loud tone. That is where most of the saving comes from.

(d) Over time all values are about equally large and equally important. An error in one of them is a little click. After the transform the energy is in a few drawers, and the ear judges drawer by drawer, too. It does not work with **noise**: rain, applause, a waterfall. There all drawers are equally strong, and nothing can be thrown away. That is why applause sounds so bad in small files.

(e) A drawer is a wave that lasts **through the whole piece**. If it is a little wrong, the error is there from the beginning to the end, also before the hit. By the rule of energy nothing of the error gets lost on the way back: whatever energy the errors have in the drawers, the hiss has it too, now spread over the whole piece. So one hears a soft hiss for 12 milliseconds *before* the castanets. The cure is **short pieces**: with 128 values a piece lasts 2.9 milliseconds, and the ear does not notice such a short rush before a loud bang. But then the drawers are 345 hertz wide, and pure tones cost more. *So good programs change the length all the time: long for the violin, short for the castanets.*

**Check.** One extreme case. A pure tone that fits exactly fills one drawer: 2 numbers in place of 1,024. One single click fills all drawers equally: nothing is saved ✓. Music is somewhere between.

**Answer:** (a) 23 ms; 43 Hz. (b) 920 bits, 18 times smaller. (c) log₂(1,000/4) = 8. (d) Only the transform sorts; not with noise. (e) Over the whole piece, also before the hit; short pieces.

</details>

**23.** *The tower after the earthquake.* A tower swings by itself in the wind, very little, but always. Before the earthquake a swing took 5.00 seconds. Afterwards one measures 0.188 hertz.

- (a) The frequency goes like √(stiffness/mass). How much stiffness has the tower lost?
- (b) How long must one measure at least to be able to tell 0.200 from 0.188?
- (c) To save power the logger looks only once in 3 seconds. What does it show before and after? What would a careless report say?
- (d) How often should it look?
- (e) Before the earthquake the line at 0.200 was 0.004 hertz wide at half of its power. Now it is 0.010. How long does it take after a gust until the swing has fallen to 1/e, that is 37 per cent, before and after? Why is that a second warning?
- (f) A colleague says: "0.188 instead of 0.200, that can also be the weather." How would you find out?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A change of a line: by how much, how wide, and was it looked at often enough? Three lessons in one (17.4, 17.7 and 17.8).

(a) The mass is the same. (0.188/0.200)² = 0.884. The tower has lost about **12 per cent of its stiffness**. A small change of the frequency is a change twice as large in the stiffness.

(b) One over the difference: 1/0.012 = **83 seconds** at least. For a good value one takes many minutes, because the wind pushes irregularly.

(c) The rate is 1/3 = 0.333 hertz, half of it 0.167. Both tones lie above and are folded down: 0.333 − 0.200 = **0.133** and 0.333 − 0.188 = **0.145**. *The number goes up.* The careless report says: "The tower swings faster now, so it has become stiffer." It is just the other way round.

{% include figure.html name="fm-tower" caption="On the falling side of the fold everything runs backwards. The slower tower shows the higher number." %}

(d) More than twice as often as the highest frequency that occurs, and a tower also has quicker swings of its own. **Ten times a second** costs hardly anything and is safe, with a filter in front.

(e) A line with the width w at half power fades with τ = 1/(πw). Before: 1/(π · 0.004) = **80 seconds**, 16 swings. After: 1/(π · 0.010) = **32 seconds**, 6 swings. *Something eats energy now*: cracks that rub, joints that have become loose. The frequency says how stiff the tower is, and the width says how it holds together.

(f) Towers do change a little with heat, rain and wind. So one needs **the values of a year before**: how far did the line move on hot days, on wet days, in storms? If it always stayed between 0.198 and 0.202, then 0.188 is not weather. Without the old values nobody can say. *The most important measurement is the one before the accident.*

**Check.** (c) with counting. In 30 seconds the healthy tower makes 6 swings, and the logger looks 10 times. 10 − 6 = 4 false swings in 30 seconds are 0.133 hertz ✓.

**Answer:** (a) 12 per cent. (b) 83 seconds. (c) 0.133 and 0.145; "stiffer", which is wrong. (d) For example 10 times a second. (e) 80 and 32 seconds; something rubs. (f) Compare with the values of a year before.

</details>

**24.** *One formula, and endlessly many sums.* In lesson 17.4 a sum of values turned out to be a sum of the values of the transform. That was Poisson's formula:

$$\sum_{n} g(n) = \sum_{k} \hat g(k)$$

Both sums go over all whole numbers, also the negative ones. Take $$g(t) = e^{-a\lvert t\rvert}$$ with a > 0. Its transform is $$\hat g(f) = \frac{2a}{a^2 + 4\pi^2 f^2}$$.

- (a) Add up the left side.
- (b) Put a = 2πb and show

$$\sum_{k=1}^{\infty}\frac{1}{k^2 + b^2} = \frac{\pi b\,\coth(\pi b) - 1}{2b^2}$$

- (c) Test it by hand for b = ½. Take five terms and guess the rest.
- (d) Let b go to 0. Use x coth x = 1 + x²/3 − x⁴/45 + … for small x. Which two famous sums come out at once?
- (e) Let b be large. Compare the sum over *all* whole numbers with the area under 1/(x² + b²). How large is the difference for b = 3? Why is a sum of such columns so exact?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A sum over whole numbers of a function whose transform you know. Then change sides: what is hard on one side is often easy on the other (lessons 17.4 and 17.7).

(a) The term for n = 0 is 1. On both sides of it stands a geometric sum:

$$\begin{aligned} 1 + 2&\left(e^{-a} + e^{-2a} + \dots\right) \\[6pt] &= \frac{1 + e^{-a}}{1 - e^{-a}} = \coth\frac a2 \end{aligned}$$

(b) With a = 2πb the left side is coth(πb). On the right each term is

$$\frac{4\pi b}{4\pi^2 b^2 + 4\pi^2 k^2} = \frac1\pi\cdot\frac{b}{b^2 + k^2}$$

So over all k: Σ b/(b² + k²) = π coth(πb). The term k = 0 is 1/b, and the others come in pairs:

$$\frac1b + 2b\sum_{k\ge 1}\frac{1}{k^2 + b^2} = \pi\coth(\pi b)$$

Take 1/b to the other side and divide by 2b. That is the formula ✓.

(c) The terms are 1/1.25 = 0.8, 1/4.25 = 0.2353, 1/9.25 = 0.1081, 1/16.25 = 0.0615, 1/25.25 = 0.0396. Together 1.2445. The rest from k = 6 on is nearly the area under 1/x² from 5.5 on: 1/5.5 = 0.1818. In all **1.4264**. The formula says (π/2 · coth(π/2) − 1)/0.5 = 2 · (1.7127 − 1) = **1.4254** ✓.

(d) With x = πb the right side is

$$\begin{aligned} \frac{1}{2b^2}&\left(\frac{\pi^2 b^2}{3} - \frac{\pi^4 b^4}{45} + \dots\right) \\[8pt] &= \frac{\pi^2}{6} - \frac{\pi^4}{90}\,b^2 + \dots \end{aligned}$$

On the left each term 1/(k² + b²) begins with 1/k² − b²/k⁴. So both sides are power series in b², and they agree term by term:

$$\sum\frac{1}{k^2} = \frac{\pi^2}{6},\qquad \sum\frac{1}{k^4} = \frac{\pi^4}{90}$$

The kettle of lesson 17.1 gave the first with one trick. *Here every even power comes out of one single formula*, as far as one has the patience to expand x coth x.

(e) Over all whole numbers the sum is (π/b) coth(πb). The area under 1/(x² + b²) is π/b. For large y, coth y is nearly $$1 + 2e^{-2y}$$, so the relative difference is about $$2e^{-2\pi b}$$. For b = 3 that is $$2e^{-18.85}$$ = **1.3 · 10⁻⁸**. A sum of columns of width 1 gives π/3 to eight digits.

Why? In Poisson's formula the area is just one term, k = 0, and all others are the error. **The error is the transform at the whole numbers.** For a wide, smooth function without corners, that lives on the whole line, the transform dies away so fast that hardly anything is left. *Smooth means: simple columns are enough.* With a corner or a cut the transform falls slowly, and the columns are bad.

**Check.** (d) with numbers: 1 + 1/16 + 1/81 + 1/256 = 1.0788, and π⁴/90 = 1.0823. The rest from k = 5 on is about 1/(3 · 4.5³) = 0.0037 ✓.

**Answer:** (a) coth(a/2). (b) See above. (c) 1.4264 against 1.4254. (d) π²/6 and π⁴/90. (e) 1.3 · 10⁻⁸ of the value; the transform at the whole numbers is the error.

</details>

## After the twenty-four

Look at the list in "How to work" again and count how often you really had to do an integral. In most of the problems the plan was one question: *what happens to one single wave?* The table, the lamp, the ferry, the ring of children and the two loudspeakers all gave their secret away to it. And several times there was nothing to calculate at all, only to see that something repeats, or that a copy comes later.

Then look at what went wrong for you, and sort it.

- **You trusted a frequency that was looked at too rarely.** Whenever somebody looks at fixed times, write down the family before you believe anything. (Problems 1, 4, 6, 10 and 23.)
- **You used a whole turn as if it was nothing.** An angle never tells how many turns are missing. Take a second, slower wave. (Problems 4 and 10.)
- **You counted sizes where energies count, or the other way round.** The meter, the wires and the noise go with squares. (Problems 8, 13, 14 and 15.)
- **You mixed up the lines and the envelope.** What repeats makes the lines, and the single event makes the shape above them. (Problems 2, 3, 11 and 20.)
- **You added widths by the wrong rule.** Bells go by the triangle, fading tones add plainly, and a row of lines has its own. (Problems 1 and 7.)
- **You forgot the angle.** Two halves can add up to nothing. (Problems 5, 9, 14 and 17.)
- **You asked more of a measurement than its length can give.** One over the difference is the time, and zeros do not replace it. (Problems 13, 20, 21 and 23.)
- **You believed a fit that could not fail.** Three numbers always go through three dots. (Problem 6.)

One thing runs through all of it. *A wave is the only question that nearly every tool answers with one number.* In the lab you meet the two papers that built the modern world on this. One shows how to ask all of these questions at once and in almost no time. The other asks how much can be said through a wire that hisses, and answers with a formula that no phone has ever beaten.
