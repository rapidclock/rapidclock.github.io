---
title: "Sampling and Aliasing"
description: "The thermometer in a cold store for flowers writes down one value every hour. The chart shows a gentle wave that comes back every five hours, and nothing in the building happens every five hours. Each value is right, and the wave does not exist. Here you find out which waves a list of single values can tell apart and which it cannot, why wheels run backwards in films, and how a smooth curve can be brought back completely from separate points. You prove the sampling theorem that lesson 6.4 could only watch at work. Then you use it: for a rotor that stands still in the air, for a watch that finds a pulse in a banana, for the stripes on a newsreader's shirt, for a dangerous lamp above a lathe, and for a value that got lost. In the paper, a network that recognises pictures changes its mind when the picture moves by one pixel, and four numbers are enough to see why."
level: Advanced
time: 5 h
math: true
prereqs:
  - /math/fourier-analysis/convolution/
  - /math/fourier-analysis/the-fourier-transform/
next:
  - /math/fourier-analysis/the-discrete-and-the-fast-fourier-transform/
---

## The problem

Ellis runs a cold store for cut flowers. Roses like it cold, and above all they like it steady. So there is a small thermometer on the wall which writes down one value every hour, day and night.

At the end of the week Ellis looks at the chart. The temperature goes gently up and down between 3 and 5 degrees, as regular as breathing. From top to top it takes five hours.

{% include figure.html name="sa-log" caption="One day in the cold store. Each dot is one value of the thermometer. The line through them comes back every five hours." %}

What happens every five hours? Ellis makes a list. The vans come at six and at two. The lorry from the airport comes when it wants. The shutters open and close with the sun. The defrosting runs once a night. A technician comes, finds nothing, writes a bill, comes again and finds nothing again. A second thermometer beside the first one shows the same wave. So the thermometer is not broken.

One evening Ellis stands in the machine room with a cup of tea and hears the compressor start. It runs for a while and stops. Fifty minutes after the first start it starts again. And after another fifty minutes, again.

There is the culprit, and it is not a wave of five hours at all. The temperature in the store goes up and down once in 50 minutes. *Every single value on the chart is right. And the wave on the chart does not exist.*

- How can right values show a wrong wave? What does a list of single values know, and what can it not know?
- How often must one look, so that nothing false appears? Is there a point from which on the list knows *everything*, also what happened between two looks?
- If a false wave is in the list, how does one notice it? And can one get rid of it afterwards?

This is about more than flowers. Every photo, every recording, every measurement of a computer is a list of single looks. One sentence will carry us through. *Nobody sees what happens between two looks. If a whole turn happens there, it is as if nothing had happened.*

## Building the idea

### Step 1: Whole turns are invisible

Think of the temperature as the shadow of an arrow that turns round once in 50 minutes, as in lesson 17.3. The thermometer looks at it every 60 minutes. How far has the arrow turned between two looks? 60/50 = 1.2 turns.

But what does one see of 1.2 turns? The arrow stood there, now it stands here, a fifth of a turn further on. Whether a whole turn was hidden in between, or none, or seven, cannot be seen.

| minutes | 0 | 60 | 120 | 180 | 240 | 300 |
| --- | --- | --- | --- | --- | --- | --- |
| turns | 0 | 1.2 | 2.4 | 3.6 | 4.8 | 6 |
| seen | 0 | 0.2 | 0.4 | 0.6 | 0.8 | 0 |
| degrees | 5.00 | 4.31 | 3.19 | 3.19 | 4.31 | 5.00 |

After five looks the arrow stands where it began. In truth it has made six turns. It *looks* like one turn in 300 minutes, and there are the five hours.

{% include figure.html name="sa-turns" caption="The arrow at six looks, an hour apart. In between it has made a whole turn and a fifth each time. Only the fifth can be seen." %}

Draw the true temperature into the chart, and you see how the trick works:

{% include figure.html name="sa-fast" caption="The same dots with the true curve. The fast wave and the slow one meet each time the thermometer looks. They also cross at other moments, but nobody looks there." %}

To look at something again and again at equal distances is called **sampling**, and we call the number of looks in a unit of time the **sampling rate** F. Here F = 1/60 per minute. The time between two looks is 1/F. A false slow wave that comes about in this way is called an **alias**, and the whole phenomenon **aliasing**. An alias is a false name under which somebody goes.

### Step 2: One face for a whole family

An arrow with the frequency f makes f/F turns between two looks. Give it F more turns in each unit of time, and it makes f/F + 1 turns. That is one whole turn more, and nobody sees it. So

$$f,\ \ f\pm F,\ \ f\pm2F,\ \ f\pm3F,\ \ \dots$$

all give the same list. In lesson 17.2 it was the shaft with fifteen lobes, which looked like three to twelve readings: 15 = 3 + 12.

Which member of the family do we see? When people look at a row of dots, they see the *slowest* wave that fits. A machine that plays the list back does the same. So the recipe is: *take away F as often as you can, until the rest lies between −F/2 and F/2.* This rest is the frequency that is seen.

For the cold store count in hours. F = 1, and the compressor has 1.2 turns an hour. The rest is 0.2, so one turn in five hours.

Now a film with 24 pictures a second. A turning thing with 22 turns a second gives 22 − 24 = −2. The minus sign is to be taken literally: the arrow turns the other way (lesson 17.3), twice a second. That is why wheels run backwards in films. With 24 turns it stands still, and with 26 it turns slowly forwards.

A wave that only goes up and down, like a temperature or a sound, has no direction. It consists of two arrows, f and −f, and so the family of its frequencies is larger: all kF + f and all kF − f. Put them all on a paper strip, and you can *fold* them onto each other. The first fold is at F/2, the next one at F, and so on like an accordion.

{% include figure.html name="sa-fold" caption="Which frequency is seen, if the true one is given to the right. Up to half of the rate, one sees the truth. Then the strip is folded back, and faster and faster waves look slower and slower." %}

The place of the first fold, F/2, is called the **Nyquist frequency**. Below it, one sees the truth. Everything above it comes back with a false name, somewhere below it.

{% include viz.html type="function-plot" family="peek" caption="The thin curve is the true wave, the dots are the looks, and the thick curve is the slowest wave that fits to the dots. Below, the folded strip shows where the true frequency lands." %}

*Try it:* leave the rate at 10 looks and make the true wave faster, from 1 to 12. Up to 5 the two curves are one. At 9 you see a slow wave with one swing, and at 10 a straight line. Then take the true frequency 5 and move the start: the dots show a large wave, a small one, or none at all.

### Step 3: What looking does to the picture of waves

Now all waves at once. Let g be any function, with the transform $$\hat g$$. What remains of $$\hat g$$ when only the values g(n/F) are left?

In the last lesson a song was a row of small bangs. Here it is literally one. Each value of the list is a kick at its place n/F. Give it the strength g(n/F)/F, the height times the distance of the looks, so that the sum of all kicks is about as large as the area under g. The kick at the time n/F sends the arrow $$e^{-2\pi ifn/F}$$ into the picture of waves (lesson 17.4). So the list has the transform

$$\frac1F\sum_n g\bigl(\tfrac nF\bigr)\,e^{-2\pi ifn/F}$$

Put f + F in place of f. Each arrow gets n whole turns more, so nothing changes. *The picture of waves of a list repeats itself with the period F.* It must be so, for f and f + F cannot be told apart. And which picture is it that repeats itself? All members of a family fall into one drawer, and what falls into one drawer is added:

$$\frac1F\sum_n g\bigl(\tfrac nF\bigr)\,e^{-2\pi ifn/F} = \sum_k \hat g(f-kF)$$

In words: *take the true picture of waves, lay copies of it beside it, moved by F, 2F, 3F and so on in both directions, and add them all up.* The proof comes further below.

{% include figure.html name="sa-copies" caption="Above, looks that are close together: the copies stand far apart, and the true picture in the middle is unharmed. Below, too few looks: the copies overlap, and in the overlap only the sum is left." %}

This picture explains the whole lesson. If you look often, F is large, and the copies stand far apart. If you look rarely, they move together. If there is something in $$\hat g$$ beyond F/2, then the copies overlap, and in the overlap you find a sum of two numbers. Nobody can tell from the sum 5 whether it was 4 + 1 or 2 + 3. *That is why no calculation can take an alias out of the list again.*

### Step 4: The way back

But if the copies do not touch, then the true picture still stands there, complete, in the middle. We only have to cut it out. That means: multiply by a block that is 1 between −F/2 and F/2 and 0 outside.

A product in the waves is a convolution in time. The block of the width F belongs to F sinc(Ft), by the table of lesson 17.5. So each kick of the strength g(n/F)/F brings its own copy of F sinc(Ft), and all copies add up:

$$g(t) = \sum_n g\bigl(\tfrac nF\bigr)\,\text{sinc}(Ft-n)$$

This is exact. *If g contains nothing from the frequency F/2 on, then the list of its values at the distance 1/F knows the whole function, at every moment, also between the looks.* This is the **sampling theorem**, which Shannon made famous in 1949 and which you met in lesson 6.4.

Look at how it works. The sinc is 1 in the middle and 0 at all other whole numbers. So at a look all other values are silent, and each value answers only for itself. Between the looks they all have a say.

{% include figure.html name="sa-rebuild" caption="Five values, each with its own sinc, and the sum. At each dot all the other curves pass through zero." %}

Try it with the cold store. Suppose Ellis had looked every 20 minutes. Then the true wave makes 0.4 turns between two looks, less than ½. What was the wave, without the 4 degrees around which it swings, at the 10th minute? Truly cos(2π · 10/50) = 0.309. The formula takes the values cos(0.8πn) at the looks and weighs them with sinc(½ − n):

| looks | 2 | 4 | 8 | 20 | 100 |
| --- | --- | --- | --- | --- | --- |
| result | 0.122 | 0.228 | 0.352 | 0.278 | 0.303 |

It comes to the truth, but slowly. The sinc has long arms, which shrink only like 1/n. So the exact way back needs the past and the future. In practice one looks a little more often than necessary. Then there is a gap between the copies, the block may have soft edges, and a curve with soft edges in the waves has short arms in time. (Edges in one of the two pictures make long arms in the other one. This works in both directions.) Eight or sixteen neighbours are then enough.

### Step 5: On the edge

"Two looks for each swing", people say. Be careful. What happens at exactly F/2? Between two looks the arrow makes half a turn. If you look at the tops and the bottoms, you see 1, −1, 1, −1. If you look at the zeros, you see 0, 0, 0, 0. *On the edge the list depends on the moment at which you began.* So the condition is: *more* than two looks for each swing of the fastest wave that is there.

Just below the edge the list is complete, but it does not look like it. Here is a wave with 0.45 swings between two looks:

{% include figure.html name="sa-edge" caption="A wave of constant height, a little below the edge. If the dots are joined by straight lines, a wave seems to swell and fade. The list is complete all the same: with the sincs the even wave comes back." %}

Nothing is wrong with the list. The straight lines are wrong. They are not the way back. So there are two different questions. *For a calculation, a little more than two looks for each swing are enough. For the eye, take ten or twenty.* With m looks for each swing a straight line between two of them misses the top by at most 1 − cos(π/m). That is 29 per cent for 4 looks, 5 per cent for 10 and about 1 per cent for 20.

### Step 6: The cure comes before the look

What can Ellis do? Three things help, and they all happen *before* a value is written down.

**Look more often.** With a value every 10 minutes the compressor makes 0.2 turns between two looks, and one sees it as it is.

**Blur first, then look.** If one wants only one value an hour, then all waves beyond half a turn an hour must be gone before. Any filter that weakens fast waves will do. The simplest one is a bottle. Put the thermometer into a small bottle of water. The water follows the air only slowly, with a time constant of 40 minutes, say. By lesson 17.3 a wave with 50 minutes is then multiplied by a number of the size

$$\frac1{\sqrt{1+(2\pi\cdot40/50)^2}} = 0.195$$

In place of one degree up and down one sees a fifth of a degree. In stores for vaccines this is common practice, and for an even better reason: the flowers and the bottles in the boxes do not feel the air either. They feel what the bottle feels.

**Take a mean, but look at its length.** Many loggers look once a minute and write down the mean of each hour. By the last lesson the wave is then multiplied by sinc(60/50) = −0.156. That is less than a sixth of it, upside down. Better, but not gone. If they took the mean of 50 minutes, or of 100, it would be gone completely.

{% include figure.html name="sa-before" caption="What is left of the false wave: nothing done, hourly means, the bottle. The vertical scale is the same in all three." %}

And what does *not* help? A filter that is put to work later, on the finished list. In the list the compressor has become a wave of five hours. Whoever filters out what is faster than two hours leaves it alone, and whoever filters out five hours also throws away what is truly slow. *After the look it is too late.*

### Step 7: Look when nobody expects it

There is one more trick, and it goes the other way. The false wave needs equal distances. Only because the looks come like clockwork can a wave step in time with them. So look at irregular moments: once in every hour, but at a minute that is drawn by lot.

Then no slow wave fits the dots. The compressor does not vanish. But it appears as disorder, as a noise on the chart, and not as a wave that sends a technician on a search. With the 168 values of a week the best wave of five hours that one can lay through the dots is about a tenth as large as the true one. And the wave of 50 minutes fits perfectly, although there is only one value in each hour.

*An honest noise is better than a false melody.* If your looks come by themselves with a clock, ask what else in the house goes by a clock.

The little brother of this trick is to take two different rates. A wave that is really there does not care how often you look. An alias nearly always moves. *If the frequency changes when you change the rate, it is false.* The opposite is not certain. If Ellis strikes out every second value on the chart, the compressor makes 2.4 turns between two looks, 0.4 are seen, and the false wave still takes five hours. A list with some values left out knows nothing new. So the second rate must bring new moments, such as 45 minutes in place of 60.

### Step 8: Folding as a tool

If a fast wave turns up slow and harmless, one can also do that on purpose. A **stroboscope** sends flashes that are nearly as fast as a machine turns. Then the machine seems to turn in slow motion, and one can watch how a belt flaps or a valve closes. Some oscilloscopes show a wave of a billion swings a second by looking only once in a thousand swings, each time a little later in the swing.

And a radio can look at a signal of 100 million swings a second much less often than one would think. If one *knows* that all waves lie between 87.5 and 108 megahertz, then the other members of each family are silent. It is enough that no two waves *of the band* belong to the same family. In the picture of waves this means that the copies fit into the gaps. *What counts is how broad the band is, and not how high it lies.* Problem 11 finds the smallest rate.

## Where the formula comes from

**Who has the same face?** Two arrows with the frequencies f and f' give the same list if $$e^{2\pi ifn/F} = e^{2\pi if'n/F}$$ for all n. For n = 1 this says that f/F and f'/F differ by whole turns, so f' = f + kF. And if that is so, then it fits for all n. For two waves the condition is cos(2πf n/F) = cos(2πf' n/F). Again n = 1 is enough: two angles have the same cosine exactly if they are equal or opposite, up to whole turns. So f' = kF + f or kF − f. *There are no others.* The family is complete.

**Why the copies add up.** Call the sum of all copies

$$S(f) = \sum_k \hat g(f-kF)$$

If you move f by F, the copies change places, and the sum stays the same. So S is a function with the period F, and it is a sum of arrows as in lesson 17.3, only that its variable is a frequency. We find the arrow number −n by turning back and taking the mean over one period:

$$\begin{aligned} c_{-n} &= \frac1F\int_0^F S(f)\,e^{2\pi inf/F}\,df \\[8pt] &= \frac1F\int_{-\infty}^{\infty}\hat g(f)\,e^{2\pi if\cdot n/F}\,df \end{aligned}$$

What happened in the second line? The copy number k has its piece between 0 and F, and this is the piece of $$\hat g$$ between −kF and −kF + F. The arrow does not notice the move, because it makes n whole turns in F. All pieces together are the whole line. And the integral in the second line is well known. It is the way back of lesson 17.4 at the time t = n/F. So $$c_{-n} = \tfrac1F g(n/F)$$, and

$$\sum_k\hat g(f-kF) = \frac1F\sum_n g\bigl(\tfrac nF\bigr)e^{-2\pi ifn/F}$$

(For f = 0 this is Poisson's sum from Problem 11 of that lesson. As there, g and $$\hat g$$ must die away fast enough, so that all sums exist.)

**The theorem.** Let $$\hat g$$ be 0 for all frequencies from F/2 on. Then for f between −F/2 and F/2 only the copy k = 0 is left in the sum. So there

$$\hat g(f) = \frac1F\sum_n g\bigl(\tfrac nF\bigr)e^{-2\pi ifn/F}$$

Now take the way back, which has to run only from −F/2 to F/2:

$$\begin{aligned} g(t) &= \int_{-F/2}^{F/2}\hat g(f)\,e^{2\pi ift}\,df \\[8pt] &= \sum_n g\bigl(\tfrac nF\bigr)\,\frac1F\int_{-F/2}^{F/2}e^{2\pi if(t-n/F)}\,df \end{aligned}$$

The last integral with its factor is the mean of a turning arrow, and that is sinc(Ft − n). There is the theorem.

And a wave that never ends, like that of the compressor? It does not die away, so the proof does not speak about it. Multiply it by sinc²(εt) with a tiny ε. Now it dies away, and in place of its line stands a narrow tent of the width 2ε. If the wave lies *below* the fold, then for small ε the whole tent does so too, and the formula holds. Then let ε go to 0. On the fold itself this does not work, and Step 5 has shown why.

**And if the condition is not quite fulfilled?** In truth it never is. By the last problem of lesson 17.5 a function that begins and ends has waves of every frequency. So we need to know what a small rest beyond F/2 does. Build the function with the formula from the list. A wave $$\hat g(f)$$ beyond F/2 then causes two faults: it is missing at its own place, and it turns up at a wrong one. Each fault is at most as large as the wave itself. So

$$\lvert\text{error}\rvert \le 2\int_{\lvert f\rvert\ge F/2}\lvert\hat g(f)\rvert\,df$$

*What you do not remove before, you pay for twice at most.* This is the useful form of the theorem. It does not ask whether there is nothing beyond the fold. It asks how much.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Think of an arrow and of somebody who blinks. *Whole turns between two looks are invisible.* So F more or less makes no difference, and the picture of waves repeats itself with the period F. The slowest member of the family is seen, between −F/2 and F/2. If nothing true lies beyond, cut out the middle with a block. A block in the waves is a sinc in time, and each value brings its own. To test a formula, take a wheel with 22 turns and a film with 24 pictures: it must run backwards, twice a second.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The second-hand logger

Suppose Ellis had not stood in the machine room that evening. There is only the chart with the wave of five hours, taken with one look an hour. In a drawer lies an old logger. It can do nothing but look every 45 minutes.

**Asked.** Which cycles can be behind the chart? Can the old logger find the right one? And how should the store be watched from now on?

**Plan.** Write down the family of the false wave. For each member calculate what the old logger would show. Then hang it up and compare. For the future, find a rate and a filter such that nothing lies beyond the fold.

**Work.** *The family.* The chart shows 1/300 turns a minute, and F = 1/60. So the true frequency is k/60 + 1/300 or k/60 − 1/300. Counted in units of 1/300 turns a minute, this is

$$1,\ \ 5\mp1,\ \ 10\mp1,\ \ 15\mp1,\ \ \dots$$

The cycles are 300 minutes divided by these numbers: 300, 75, 50, 33.3, 27.3, 21.4, and so on.

*What would the old logger show?* Count the turns in 45 minutes and take away whole ones:

| cycle | turns | rest | shown |
| --- | --- | --- | --- |
| 300 min | 0.15 | 0.15 | 5 h |
| 75 min | 0.60 | −0.40 | 1.9 h |
| 50 min | 0.90 | −0.10 | 7.5 h |
| 33.3 min | 1.35 | 0.35 | 2.1 h |
| 27.3 min | 1.65 | −0.35 | 2.1 h |
| 21.4 min | 2.10 | 0.10 | 7.5 h |

*Hang it up.* After two days the old logger shows a wave of seven and a half hours. So there really is no wave of five hours, because a true one would have stayed at five. The cycle is 50 minutes or 21.4 minutes, or a still faster one further down in the table.

*One fact from outside.* The controller of the compressor allows at most two starts an hour, to protect the motor. So a cycle takes at least 30 minutes, and only the one of 50 minutes is left. Now one looks at the compressor, and only at it.

*How good are both loggers together?* Think of arrows first. Two of them fool both loggers only if their frequencies differ by a multiple of 1/60 and at the same time by a multiple of 1/45. The smallest number that is both is 1/15. *For arrows the two together are as good as one logger that looks every 15 minutes.* But a temperature has no direction, and that leaves a hole: one logger may see f and the other one −f. A cycle of 51.4 minutes makes 7/6 turns in 60 minutes and 7/8 turns in 45. The rests are 1/6 and −1/8, and so *both* charts show a wave of six hours. (Only the moments of the tops would not fit together, if both loggers go by the same clock.) So the test works in one direction only. *A wave that moves is false. A wave that stays is probably true*, and a third rate makes it safer.

*And from now on?* Ellis wants to see slow changes: a warm night, a tired motor, a door that does not close well. A look every 10 minutes shows cycles down to 20 minutes with their true names. In the office one value an hour is enough. The mean of six looks multiplies the compressor's wave by

$$\frac{\sin(6\cdot0.2\pi)}{6\sin(0.2\pi)} = -\frac16$$

because these six arrows are 0.2 turns apart, as with the bridge in the last lesson. The mean of *five* looks gives 0, since they are spread over exactly one cycle. So take five, or ten. And the bottle of water keeps away what is even faster, such as the two minutes of an open door.

**Close.** Check: 50 and 21.4 minutes are 6/300 and 14/300 turns a minute, and together 20/300 = 1/15 ✓. Notice what did *not* help: a second thermometer beside the first one, with the same clock. It confirmed the false wave to a tenth of a degree. *Repeating a measurement protects you against accidents. Against an alias only looks at other moments help.*

### Example 2: Your move. The helicopter that hangs from nothing

Frankie films a rescue helicopter with a phone that takes 30 pictures a second. The rotor has four equal blades and makes 424 turns a minute. In the film it turns slowly, and in the wrong direction. The rotor of a second helicopter does not turn at all. It hangs in the air like a toy on a string.

{% include figure.html name="sa-rotor" caption="The rotor in four pictures of the film, one after the other. One blade is marked. In each picture another blade stands nearly where the last one stood, a little further back." %}

**Asked.** What does the film show, and what must one do to film a rotor as it is?

**Plan.** The four blades look the same. So the picture repeats itself after a *quarter* of a turn, and the frequency that counts is the number of blades that pass in a second. Fold it. For the exposure time use the mean of the last lesson.

- (a) How fast and in which direction does the rotor turn in the film?
- (b) At which speeds does the rotor of the second helicopter seem to stand still? What does one see at 225 turns a minute?
- (c) For each picture the phone lets in light for 1/1,000 of a second. In the shade it needs more light and takes 1/60, in the evening the whole 1/30. What remains of the four blades?
- (d) How many pictures a second would show the truth?

<details class="check" markdown="1">
<summary>Part (a): the slow wrong way</summary>

424 turns a minute with four blades are 4 · 424/60 = 28.27 blades a second. Fold: 28.27 − 30 = −1.73. So in the film 1.73 blades a second pass, backwards. A blade is a quarter of a turn, so the rotor makes −0.433 turns a second, *one turn in 2.3 seconds, backwards*.

A second way: from picture to picture the rotor turns by 360° · 424/60/30 = 84.8°. After 90° it would look the same. So it seems to turn by −5.2° in each picture, and by −156° a second. That is again −0.433 turns.

</details>

<details class="check" markdown="1">
<summary>Part (b): standing still</summary>

The number of blades in a second must be a multiple of 30. For 30 the rotor makes 30/4 = 7.5 turns a second, or *450 a minute*. The next one is 900, too fast for a helicopter.

At 225 turns a minute 15 blades a second pass. That is exactly on the edge. From picture to picture the rotor turns by half a step, 45°. So it jumps between two positions, and *one sees eight blades that flicker*. The film cannot tell in which direction they turn, and neither can you.

</details>

<details class="check" markdown="1">
<summary>Part (c): the exposure</summary>

Each picture is a mean over the time in which the light comes in. So the wave of 28.27 blades a second is multiplied by the sinc of (frequency times time):

- 1/1,000 second: sinc(0.028) = 0.999. The blades are sharp.
- 1/60 second: sinc(0.471) = 0.67. They are smeared, but there.
- 1/30 second: sinc(0.942) = 0.06. *They have vanished.* One sees a grey disc.

A grey disc is also what your eye sees. It collects light for about as long. So the false rotor appears only because the camera is so good at taking sharp pictures.

</details>

<details class="check" markdown="1">
<summary>Part (d): the honest film</summary>

More than 2 · 28.27 = 56.5 pictures a second. With 60 the rotor moves by 0.47 steps from one picture to the next. That is below the edge, and so the direction is right. But it is so close to it that a viewer sees a flicker, as in Step 5. With 120 pictures it is a quarter of a step, and everybody sees a rotor that turns.

</details>

**Answer:** (a) One turn in 2.3 seconds, backwards. (b) At 450 turns a minute; at 225, eight flickering blades. (c) Nearly all, 67 per cent, 6 per cent. (d) More than 56.5; good are 120.

**Close.** The best "filter before the look" in a camera costs nothing. It is a long exposure. Film directors use this with intent: with a short one, rain and splinters look hard and nervous, and wheels run backwards. With half of the time between two pictures, which is the custom, movements look soft.

### Example 3: Off the usual path. The banana with a pulse of 60

Marlo's company builds a watch that measures the pulse. A small lamp shines green light into the skin. Blood swallows green light, so with each heartbeat a little less comes back. The watch looks 33 times a second. In the laboratory in Chicago it works very well. Then a letter comes from Hamburg. For fun, a customer has put the watch around a banana. It shows a pulse of 60, for hours.

**Asked.** Where does the pulse of the banana come from, and how does one get rid of it?

**The wrong turn.** The team finds the culprit quickly: it is the lamp on the ceiling. In Europe the mains has 50 swings a second, and a lamp is bright in both halves of a swing, so it flickers 100 times a second. "That is easy", somebody says. "A heart beats between 0.6 and 3.5 times a second. We put a filter into the program that lets only these waves pass. 100 is thirty times too fast. It will be thrown out." The filter is built in. The banana still has a pulse of 60.

**What went wrong.** The filter works on the list. But there is no wave of 100 in the list. 100 − 3 · 33 = 1. *In the list the lamp has become a wave of one swing a second*, right in the middle of the range that the filter lets pass. The filter even makes it look better, because it takes away everything around it.

In Chicago nobody could notice. There a lamp flickers 120 times a second, and 120 − 4 · 33 = −12. A wave of 12 is no pulse, and the program threw it out. The watch was not good in Chicago. It was lucky.

{% include figure.html name="sa-banana" caption="The families that a rate of 33 folds onto the range of a pulse. The lamp of Hamburg falls right into one of the traps, and the lamp of Chicago between two of them." %}

**How to notice.**

- *Measure nothing.* A banana, a table, a roll of paper have no pulse. Whatever the watch shows there, it has made itself.
- *Change the rate.* With 34 looks a second the banana gets the pulse 100 − 102 = −2, so 120 a minute. A true pulse would not have moved.
- *Write down the traps before you build.* All frequencies within 3.5 of a multiple of 33 fall into the range of a pulse. Go through the list of everything that swings near your device, in all countries where it is sold.

And do not trust a value because it is lively. The mains in Europe wanders a little around 50. At 49.95 the banana has 54, and at 50.05 it has 66. *It even looks alive.*

**The right way.** Weaken the lamp before the value is written down.

*Collect for the right time.* If each look collects light for 1/20 of a second, this is a mean over five whole flickers in Hamburg and over six in Chicago. Both are multiplied by 0. If the mains wanders to 49.95, the factor is sinc(99.9/20) = 0.001. The heart, with 1.2 beats a second, loses nothing, since sinc(0.06) = 0.99. For that, the rate goes down to 20 a second. The fold is then at 10, far above any pulse.

*And subtract the room.* Take a look with the green lamp switched on and one with it switched off, a ten-thousandth of a second apart, and keep the difference. In this time the lamp on the ceiling hardly changes. By the rule for "later" in lesson 17.5 the difference multiplies its wave by a number of the size 2 sin(π · 100 · 0.0001) = 0.06. The light of the green lamp stays.

**Close.** The banana now has no pulse, in both countries. *A faster rate would not have been a cure by itself.* At 50 looks a second the lamp of Hamburg falls onto 0, but the one of Chicago onto 20. At 30 it is the other way round, 10 and 0. A higher rate only deals the cards again, as long as it is not more than twice the fastest thing in the room.

## What people get wrong

**"The values are right, so the chart is right."** The values are the dots. The chart is what you make of them. *How to notice:* ask what lies between two dots, and how you know it.

**Choosing the rate by what you want to see.** "I am interested in the pulse, so ten looks a second are more than enough." What counts is the fastest wave that is *there*, whether you want it or not. Noise is there, too: it has waves of every speed, and they all fold down. *How to notice:* somebody justifies the rate with the thing that is measured, and nobody mentions the rest.

**Filtering afterwards.** After the look the alias and the true wave are one and the same number. *How to notice:* the filter is a piece of a program, and it gets a finished list. Then ask what stands *before* the first number.

**"Two looks for each swing are enough."** Exactly two are not enough: the list depends on where you began. And a little more than two are enough only for the formula with the long arms, not for the eye. *How to notice:* dots joined by straight lines, and a height that swells and fades.

**"Then we look twice as often, and it is over."** Doubling helps for sure only if it brings you beyond twice the fastest wave. Otherwise the alias moves to another place, with bad luck to a worse one, or it even stays: 19 swings look like 1 with 10 looks, and also with 20. *How to notice:* calculate the new place before you pay for the new device.

**Confirming the false wave with a second device.** Two devices with the same clock have the same alias. It is then "confirmed twice". *How to notice:* everything agrees too well, even the phase. Take another rate or irregular looks.

**"The theorem says that nothing is lost."** It says so for functions that have nothing at all beyond the fold. A real signal that begins and ends always has something there. *How to notice:* a statement about sampling that has the word "exact" in it, and no number for the rest. Take the bound with the factor 2.

## Your turn

Thirteen problems. The first five train the hand, the next five take you out into the world, and the last three ask for more.

### Warm-up

**1.** *Folding.* Somebody looks 10 times a second.

- (a) Arrows turn 3, 7, 10, 13 and 26 times a second. What is seen?
- (b) The same frequencies, but this time they are sounds, which only go up and down. What is seen?
- (c) What is special about 5?
- (d) Name five frequencies of a sound that look like 4.
- (e) A sound has 4 swings a second and one of its harmonics has 12. What does the listener to the list hear?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Take away 10 until the rest lies between −5 and 5: 3, −3, 0, 3, −4. So 7 looks like 3 backwards, 10 stands still, and 26 looks like 4 backwards.

(b) Without the direction: 3, 3, 0, 3, 4.

(c) It is the edge. The arrow makes half a turn from look to look. What the list shows depends on the beginning.

(d) 10k + 4 and 10k − 4: 6, 14, 16, 24, 26.

(e) 12 looks like 2. *That is not a harmonic of 4 at all.* It lies below it. False tones do not fit into the music, and that is why the ear hates them.

**Check.** (d) 26 − 3 · 10 = −4 ✓.

**Answer:** (a) 3, −3, 0, 3, −4. (b) 3, 3, 0, 3, 4. (c) The edge. (d) For example 6, 14, 16, 24, 26. (e) 4 and a false 2.

</details>

**2.** *Two rates, one truth.* A machine hums with an unknown frequency. With 12 looks a second one sees 2, with 15 looks one sees 5.

- (a) Which frequencies below 50 fit to the first list?
- (b) Which ones fit to both?
- (c) What is the next frequency that fits to both, and why just this one?
- (d) Find a third rate, below 12, that decides between the first two candidates.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 12k ± 2: 2, 10, 14, 22, 26, 34, 38, 46.

(b) 15k ± 5: 5, 10, 20, 25, 35, 40. Both lists contain only 10.

(c) Add a number that is a multiple of 12 and of 15, so 60. From 10 and −10 we get 70 and *50*. So 50 is the next one.

(d) With 11 looks, 10 shows 1, and 50 − 55 = −5 shows 5. So 11 decides. (Not every rate does: 8 looks show 2 for both.)

**Check.** (c) 50 = 4 · 12 + 2 = 3 · 15 + 5 ✓.

**Answer:** (a) 2, 10, 14, 22, 26, 34, 38, 46. (b) 10. (c) 50 = 60 − 10. (d) For example 11.

</details>

**3.** *Between the dots.* A function without waves from ½ on has the values 1, 2, 1 at t = −1, 0, 1, and 0 at all other whole numbers.

- (a) Find its value at t = ½ and at t = 1½ with the formula of Step 4. What would straight lines give?
- (b) How large is the area under it?
- (c) Show that $$\;g(t) = \dfrac{-2\sin\pi t}{\pi\,t\,(t^2-1)}$$
- (d) Compare it at t = 10.5 with a single sinc. Why does it have such short arms?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) We need sinc(½) = 0.637, sinc(1½) = −0.212 and sinc(2½) = 0.127. Then

$$\begin{aligned} g(\tfrac12) &= 1.273+0.637-0.212 \\ &= 1.70 \\[4pt] g(1\tfrac12) &= -0.424+0.637+0.127 \\ &= 0.34 \end{aligned}$$

Straight lines would give 1.5 and 0.5.

(b) The area is $$\hat g(0)$$, and that is the sum of all values divided by F: 4.

(c) sin(π(t − n)) is sin πt for even n and −sin πt for odd n. So

$$g(t) = \frac{\sin\pi t}\pi\Bigl(\frac2t-\frac1{t-1}-\frac1{t+1}\Bigr)$$

The last two fractions together are 2t/(t² − 1), and 2/t − 2t/(t² − 1) = −2/(t(t² − 1)).

(d) g(10.5) = −0.0006, and the sinc there is 0.03. *Fifty times smaller.* The transform is 2 + 2cos 2πf between −½ and ½. At both ends it comes down to 0, and with a slope of 0. There is no edge, and so there are no long arms.

**Check.** (c) at t = ½: −2/(π · ½ · (−¾)) = 1.70 ✓.

**Answer:** (a) 1.70 and 0.34; 1.5 and 0.5. (b) 4. (c) as shown. (d) −0.0006 against 0.03; no edge in the transform.

</details>

**4.** *Tents that overlap.* The transform of a function is a tent: $$\hat g(f) = 1-\tfrac{\lvert f\rvert}3$$ between −3 and 3, and 0 outside.

- (a) From which rate on does the list know everything?
- (b) Somebody takes F = 5. What is the sum of the copies at f = 0, at f = 2, at f = 2.3 and at f = 2.5?
- (c) How large can the error of the rebuilt function be at most? Compare it with g(0).
- (d) Somebody else first removes all waves from 2.5 on, and then takes F = 5. How large is the error at most now? What has been gained?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The tent ends at 3. So F = 6.

(b) At 0 the next copies have nothing: 1. At 2 we have 1/3 from the true one and, from the copy around 5, the value of the tent at −3, which is 0. Together ⅓. At 2.3: 0.7/3 and, from the tent at −2.7, 0.3/3. Together ⅓. At 2.5: twice ⅙, so ⅓. *In the overlap the sum is constant.* What the one loses the other one gains.

{% include figure.html name="sa-tents" caption="Tents at the distance 5. In the overlap the sum is a flat piece at one third." %}

(c) Beyond 2.5 lie two small triangles with the area ½ · 0.5 · ⅙ = 1/24 each. Together 1/12, and twice that is ⅙. g(0) is the area of the tent, 3. So the error is at most 5.6 per cent of the top.

(d) Now the waves beyond 2.5 are only missing. They do not turn up in a wrong place. So the error is at most 1/12, half as much. *And what is wrong now is only that something fine is missing.* Nothing false has been added.

**Check.** (b) The area of one period of the sum must be the area of the tent: 5 · ⅓ + ½ · 4 · ⅔ = 1.67 + 1.33 = 3 ✓.

**Answer:** (a) 6. (b) 1, ⅓, ⅓, ⅓. (c) ⅙, or 5.6 per cent. (d) 1/12.

</details>

**5.** *On the edge.* A list says 1, −1, 1, −1, 1, −1 and so on. It was taken with the rate F.

- (a) A wave A cos(πFt + φ) lies exactly on the edge. Which list does it give?
- (b) Find three different waves that give the list above.
- (c) Now a sine with 0.495 swings between two looks, which begins at 0. Show that its n-th value is $$\;(-1)^{n+1}\sin(0.01\pi n)$$
- (d) After how many looks does the list show the full height for the first time?
- (e) What does this say about "a little more than two looks for each swing"?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At t = n/F the angle is πn + φ. So the value is A cos φ · (−1)ⁿ.

(b) A cos φ must be 1: A = 1 with φ = 0, or A = 2 with φ = 60°, or A = 10 with φ = 84.3°. *The list does not know how high the wave is.*

(c) 2π · 0.495n = πn − 0.01πn. And $$\sin(\pi n-x) = (-1)^{n+1}\sin x$$.

(d) When 0.01πn = π/2, so after 50 looks.

(e) The closer you are to the edge, the longer the list must be. The distance to the edge is 0.005 swings per look, and so the wave and its mirror image differ by 0.01. By lesson 17.2 one must listen for 1 divided by the difference in order to tell two waves apart: 100 looks.

**Check.** (b) 10 · cos 84.3° = 0.99 ✓.

**Answer:** (a) A cos φ · (−1)ⁿ. (b) For example 1 and 0°, 2 and 60°, 10 and 84.3°. (c) as shown. (d) 50. (e) Close to the edge one needs very long lists.

</details>

### In the wild

**6.** *The pier at noon.* The tide of the Moon comes back every 12.4206 hours, the tide of the Sun every 12 hours exactly. There is also a weaker one with 23.9345 hours. Someone who lives beside a pier writes down the height of the water every day at noon.

- (a) How many swings does the tide of the Moon make in a day? What does the list show?
- (b) What does the list show of the tide of the Sun?
- (c) And of the third one? Which mistake is close at hand?
- (d) The satellite TOPEX/Poseidon measured the height of the sea from 1992 on. It came over the same place every 9.9156 days. What became of the two large tides in its list?
- (e) For how long did it have to measure in order to keep those two apart?
- (f) Many satellites always pass at the same time of day, because their batteries like it. Why was this one not allowed to?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Looks at equal distances at something that comes back. Count the turns, and throw the whole ones away.

(a) 24/12.4206 = 1.9323 swings. The rest is −0.0677, so the list shows a wave of 1/0.0677 = *14.8 days*. The person on the pier sees the water rise and fall once in two weeks.

{% include figure.html name="sa-noon" caption="The tide of the Moon over a month, and the heights at noon. The dots make a wave of 14.8 days." %}

(b) Exactly two swings a day, rest 0. It shows a *constant*. If high water of the Sun's tide is at noon, then it is so on each day. The person on the pier thinks that the sea is higher than it is.

(c) 24/23.9345 = 1.00274 swings, and 1/0.00274 = 365 days. *It looks like the seasons.* One would look for the reason in the weather.

(d) In 9.9156 days the Moon's tide makes 19.1597 swings. The rest 0.1597 means one swing in 9.9156/0.1597 = 62.1 days. The Sun's tide makes 19.8312 swings. The rest is −0.1688, so 58.7 days.

(e) 1/58.7 and 1/62.1 differ by 0.00092 swings a day. So 1/0.00092 = 1,080 days, *three years*.

(f) At the same time of day, the tide of the Sun would always be in the same position, as in (b). Then it cannot be told from the shape of the sea itself, however long one measures. When the orbit was chosen, people calculated these false waves in advance, and took an orbit on which each important tide gets its own, not too slow name.

**Check.** (d) 62.1 days · 24/12.4206 = 120.0 swings, and 62.1/9.9156 = 6.263 looks. 120.0 − 19 · 6.263 = 1.0, one swing less 19 whole ones for each look ✓.

**Answer:** (a) 1.932; 14.8 days. (b) A constant. (c) 365 days: taken for the seasons. (d) 62.1 and 58.7 days. (e) Three years. (f) The Sun's tide would stand still and look like the height of the sea.

**Close.** The folding could not be avoided, for no satellite can be everywhere twice a day. But one can *plan* where the false waves fall. That is the grown-up way to deal with aliasing.

</details>

**7.** *The whistle in the recording.* A choir records its concert. In the hall hangs a device that opens the door when somebody comes near. It sends out a tone of 40 kilohertz, which nobody hears. On the recording there is a thin, high whistle through the whole evening. The recorder took 44,100 values a second and had no filter.

- (a) How high is the whistle? How high would it be with 48,000 values?
- (b) People hear up to 20 kilohertz. From which frequency on must a filter have removed everything, so that nothing false falls into this range? Where do the waves between 22.05 and this frequency go?
- (c) A cheap filter made of a resistor and a capacitor multiplies the wave f, in kilohertz, by $$\;1/\sqrt{1+(f/40)^2}$$. How much does it leave at 20? And at the frequency of (b)?
- (d) Now the recorder looks 64 times as often. Which is now the lowest frequency that falls into the range of hearing? What does the cheap filter leave of it?
- (e) But nobody wants to store 64 times as many values. What can one do with the long list?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A tone that nobody made, and a rate. Fold.

(a) 40 − 44.1 = −4.1, so 4,100 hertz, in the middle of the range where the ear is best. With 48,000 values it is 8,000 hertz.

(b) A wave f falls onto 44.1 − f. This is below 20 if f is above *24.1 kilohertz*. What lies between 22.05 and 24.1 falls between 20 and 22.05. It is false, but nobody hears it.

(c) At 20: 0.89, a small loss. At 24.1: 0.86. *It is useless.* From 20 to 24.1 the filter would have to fall from nearly 1 to nearly 0. Such filters exist, but they are expensive, and by lesson 17.5 a steep wall in the waves means long ringing in time.

(d) The rate is 2,822.4 kilohertz. The lowest dangerous frequency is 2,822.4 − 20 = 2,802.4. There the cheap filter leaves 0.014. Three such stages in a row leave three millionths.

(e) In the long list nothing has been folded yet. So now a filter in the *program* may do the steep work, removing everything from 24.1 on. After that one keeps only every 64th value. This second look also is a sampling, and before this one the filter comes in time.

**Check.** (d) 2802.4/40 = 70, and 1/70 = 0.0143 ✓.

**Answer:** (a) 4.1 kHz; 8 kHz. (b) From 24.1 kHz on; to between 20 and 22.05. (c) 0.89 and 0.86. (d) 2,802.4 kHz; 0.014. (e) Filter by program, then keep each 64th value.

**Close.** This is how nearly every phone and every recorder does it today. The hard part of the work has been moved from the expensive hardware into the cheap program. It is only possible because the first look was so fast that nothing had to be repaired.

</details>

**8.** *The newsreader's shirt.* A newsreader wears a shirt with fine upright stripes, one every 4 millimetres. In the picture one pixel covers 3 millimetres of the shirt. On the screen, broad stripes wander over the shirt, although nothing on it wanders.

- (a) How many swings do the stripes make from one pixel to the next? What does the screen show, and how wide is it?
- (b) The newsreader moves a little to the right. In which direction do the broad stripes move, and how far?
- (c) The newsreader leans forward. Now a pixel covers 2.7 millimetres. How wide are the stripes now?
- (d) A jacket has a slanted pattern with 0.7 swings a pixel to the right and 0.2 upwards. What does the screen show?
- (e) Some cameras have a thin plate of crystal in front of the sensor. It splits the picture into two equal ones that are d pixels apart, and the sensor sees the mean of both. By which number does it multiply a wave with f swings a pixel? Which d removes the stripes of (a)?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Looks at equal distances, this time in space. The pixels are the clock.

(a) 3/4 = 0.75 swings. The rest is −0.25. So one sees stripes that are *4 pixels* wide from one to the next, 12 millimetres on the shirt, three times as wide as the true ones.

(b) The minus sign tells it: *to the left.* If the shirt moves by one true stripe, 4 millimetres to the right, all is as before. In this time the false pattern has also moved by one stripe, but by one of 12 millimetres, and the other way. So it moves three times as far.

(c) 2.7/4 = 0.675, the rest is −0.325, and 1/0.325 = 3.1 pixels. Leaning forward by a tenth has made the stripes narrower by a quarter. That is why they never rest.

(d) Each direction is folded by itself: 0.7 becomes −0.3, and 0.2 stays. The wave (0.7, 0.2) had a width of 1/√0.53 = 1.4 pixels and pointed 16° above the horizontal. The false one, (−0.3, 0.2), is 2.8 pixels wide and points at 146°. *The pattern has changed its slant.*

{% include figure.html name="sa-shirt" caption="Left, the stripes of the jacket, with the pixels as dots. Right, what the dots show." %}

(e) The mean of two arrows that are d apart: cos(πfd). It is 0 if fd = ½. With f = 0.75 that is d = ⅔ of a pixel. In practice one takes about one pixel, which removes the edge at 0.5.

**Check.** (e) cos(π · 0.75 · ⅔) = cos 90° = 0 ✓.

**Answer:** (a) 0.75; stripes of 4 pixels. (b) To the left, three times as far. (c) 3.1 pixels. (d) Stripes of 2.8 pixels, slanted the other way. (e) cos(πfd); d = ⅔.

**Close.** People in television know this and do not wear fine stripes. That is the oldest filter before the look: *do not let the thing into the studio.*

</details>

**9.** *The lamp above the lathe.* In a workshop hangs one simple tube lamp. It flashes 100 times a second. On the lathe below it turns a chuck with three equal jaws.

- (a) At which speed, in turns a minute, does the chuck seem to stand still?
- (b) Nico sets 1,980 turns a minute. What does the chuck seem to do?
- (c) What does one see at 3,000 turns a minute?
- (d) The brightness of the tube is 1 + 0.9 cos(2π · 100t). A second tube hangs beside it. A small part in its wire lets its current come a quarter of a swing of the mains later, 5 milliseconds, so that it flashes exactly between the flashes of the first one. What do both together give?
- (e) A tube has a second wave as well, 0.2 cos(2π · 200t). What do both tubes make of this one? How would three tubes on three phases do, each a third of a flash later?
- (f) Old bulbs with a glowing wire flicker only by a few per cent. Why?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The flashes are the looks, 100 a second. The jaws are the wave.

(a) The jaws come back after a third of a turn. 100 jaws a second are 33.3 turns a second, *2,000 a minute*. (And 4,000, 6,000 and so on.)

(b) 1,980 turns a minute are 99 jaws a second, so −1. It seems to turn slowly *backwards*, one third of a turn in a second, 20 turns a minute. Somebody will reach for it.

(c) 150 jaws a second. The rest is 50, exactly the edge. The chuck jumps by half a jaw. *One sees six jaws that stand still.*

(d) A flash later by half a period has a minus sign: 1 + 0.9 cos x and 1 − 0.9 cos x. The sum is 2. *The light is steady.*

(e) For the wave of 200, half a flash is a whole swing. So both tubes add there, and the flicker of 200 stays. With three tubes the arrows of 100 stand at 0°, 120° and 240°, and those of 200 at 0°, 240° and 480°. Both sums are 0. Only the wave of 300 survives.

(f) The wire is hot and needs a tenth of a second or so to cool down. It is a slow thing like the bottle of water, and it weakens fast waves. The gas in a tube has no such patience.

**Check.** (b) From flash to flash the chuck turns by 1980/60/100 = 0.33 turns, and a third of a turn would be 0.3333. So it falls back by 0.0033 turns in each flash, 0.33 a second ✓.

**Answer:** (a) 2,000. (b) It turns backwards, 20 turns a minute. (c) Six jaws that stand still. (d) A steady light. (e) They leave 200; three tubes remove both. (f) The hot wire is a slow filter.

**Close.** This is a real danger, and rules for workshops demand lamps on different phases, or tubes that flicker many thousand times a second. A bright light is not the same as a light in which one sees what is there.

</details>

**10.** *Why 99 and not 100?* A program on a server is too slow. A tool finds out what it does all the time: again and again it looks which part of the program is running just now. One part, let us call it the housekeeper, starts exactly every 10 milliseconds and works for 2. So it takes 20 per cent of the time.

- (a) The tool looks 100 times a second. What does it say about the housekeeper?
- (b) With 80 looks a second, how many different places in the cycle of 10 milliseconds does it see? What can it report?
- (c) The same with 90.
- (d) The same with 99. How large can the error be now?
- (e) What is the rule for the number of places?
- (f) What would looks at random moments give, with 99 looks?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two clocks. The question is whether one walks past the other or marches in step with it.

(a) From look to look the cycle makes a whole turn. So the tool always looks at the same place. It reports *100 per cent or 0*, according to when it was started.

(b) 1/80 of a second is 12.5 milliseconds, so 1.25 cycles. The places move by a quarter: 0, 2.5, 5, 7.5, and then again 0. Four places. Of these, at most one falls into a stretch of 2 milliseconds. The report is 0 or 25 per cent.

(c) 100/90 = 1.111 cycles. The places move by a ninth. Nine places, 1.11 milliseconds apart. One or two of them fall into the stretch: 11 or 22 per cent.

(d) 100/99 = 1.0101 cycles. The places move by a 99th, 0.101 milliseconds. In one second the tool walks once through the whole cycle. 19 or 20 of 99 places are hits: *between 19.2 and 20.2 per cent.*

{% include figure.html name="sa-ring" caption="One cycle of the housekeeper as a circle, with its working time marked. Left, the places that are seen with 90 looks a second, right with 99." %}

(e) Write the rate and the 100 as a fraction in lowest terms. 100/80 = 5/4: four places. 100/90 = 10/9: nine. 100/99 cannot be reduced: 99. *The number of places is the rate divided by the largest common divisor of both.*

(f) Then the number of hits is random. By lesson 14.5 its spread is √(99 · 0.2 · 0.8) = 4.0, so 20 per cent, give or take 4. That is honest, but four times worse than (d), and one needs luck instead of arithmetic.

**Check.** (d) 0.2 · 99 = 19.8, which lies between 19 and 20 ✓.

**Answer:** (a) 0 or 100 per cent. (b) 4 places; 0 or 25. (c) 9; 11 or 22. (d) 99; 19.2 to 20.2. (e) Rate divided by the largest common divisor of rate and 100. (f) 20 ± 4 per cent.

**Close.** On Linux it is good custom to let this tool look 99 times a second, and this is the whole reason. Round numbers are dangerous for looks, because everybody else uses them, too. If you ask people at the bus stop every full hour whether the bus is late, you get to know something about one bus.

</details>

### Stretch

**11.** *The whole radio in one list.* In the FM band lie all stations between 87.5 and 108 megahertz. A receiver wants to turn the whole band into numbers.

- (a) What is the smallest rate if one uses the rule "more than twice the highest frequency"?
- (b) Fold the frequency axis at all multiples of F/2. Why is it enough that *no fold lies inside the band*? Show that then, with a whole number n,

$$\frac{216}n \le F \le \frac{175}{n-1}$$

- (c) Which n is the largest one that works? What are the rates then?
- (d) Take F = 43.5. Where does the station on 98.1 megahertz turn up? Are high and low swapped? What about F = 56?
- (e) What must stand in front of this receiver, even more than in front of an ordinary one?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 216 million a second.

(b) Between two neighbouring folds the paper strip is flat. No two points of this piece lie on top of each other. So if only this piece has waves, each place below F/2 gets one wave at most, and nothing is mixed. The band lies between the folds number n − 1 and n if (n − 1) · F/2 ≤ 87.5 and 108 ≤ n · F/2. Solve both for F.

(c) n = 5: from 43.2 to 43.75. For n = 6 one would need F ≥ 36 and F ≤ 35. So n = 5 is the last, and *43.5 million looks a second are enough for waves of 108 million swings a second.*

(d) 98.1 − 2 · 43.5 = 11.1 megahertz. The band goes from 0.5 to 21, in the right order. With F = 56 we are at n = 4: 98.1 − 2 · 56 = −13.9. So it turns up at 13.9, and the order is swapped: 87.5 goes to 24.5 and 108 to 4.

{% include figure.html name="sa-band" caption="The strip folded at multiples of 21.75 megahertz. The band fits between the fourth and the fifth fold." %}

(e) A filter that lets *only* this band through. Everything else in the air, telephones, television, aircraft, would otherwise be folded onto the music. The receiver looks rarely, and so it has very many families.

**Check.** The band is 20.5 wide. Any rate must be larger than twice that, 41, and 43.2 is only a little more ✓.

**Answer:** (a) 216 million. (b) as shown. (c) n = 5; 43.2 to 43.75 million a second. (d) At 11.1 MHz, not swapped; at 13.9 MHz, swapped. (e) A filter for the band.

</details>

**12.** *Every value has one voice.* The functions sinc(t − n), one for each whole number n, are the building blocks of the formula.

- (a) The energy rule of lesson 17.5 also holds for two functions: $$\int g\,\bar h\,dt = \int\hat g\,\bar{\hat h}\,df$$. Show with it that two different blocks are at right angles, and that each has the energy 1.
- (b) What is then ∫g² dt, in terms of the values g(n/F)?
- (c) Show that $$\;\sum_n\text{sinc}^2(x-n) = 1$$ for each x. *Hint: rebuild the function sinc(t − x) from its values, and look at it at t = x.*
- (d) Each value has a random error with the spread s, and the errors do not depend on each other. How large is the spread of the error of the rebuilt function, at a look and between two looks?
- (e) Now look twice as often as necessary, with the same thermometer, and cut out only the middle half of the waves. What happens to the spread? How often must one look to halve it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) sinc(t − n) has the transform $$e^{-2\pi inf}$$ on the block from −½ to ½. So the integral of the product is the mean of $$e^{2\pi i(m-n)f}$$ over a period. For m ≠ n the arrow makes whole turns, and the mean is 0. For m = n it is 1.

(b) In ∫g² all mixed products vanish (lesson 12.13). For F = 1 the sum of the squares is left. In general the blocks are 1/F as wide, so

$$\int g^2\,dt = \frac1F\sum_n g\bigl(\tfrac nF\bigr)^2$$

*Nothing of the energy lies hidden between the looks.*

(c) The function sinc(t − x) has no waves beyond ½. So it is the sum of its values sinc(n − x), each times sinc(t − n). Put t = x: on the left stands 1, on the right the sum of the squares.

(d) The error of the rebuilt function is the sum of all errors, weighed with sinc(Ft − n). The variances add up with the squares of the weights: s² · 1. So the spread is s, *everywhere*. Between the looks one knows g as well as at the looks.

(e) The rebuilt function now is $$\;\sum_n g\bigl(\tfrac nF\bigr)\,r\,\text{sinc}\bigl(r(Ft-n)\bigr)$$ with r = ½. By (b), used for sinc(r(t − x)), the sum of the squares of these weights is r² · 1/r = r. So the variance is halved, and the spread is s · 0.71. To halve the spread, r = ¼: look four times as often.

**Check.** (e) Four measurements in place of one halve the spread. That is the old rule with the square root ✓.

**Answer:** (a) as shown. (b) The sum of the squares divided by F. (c) as shown. (d) s everywhere. (e) 0.71 s; four times as often.

**Close.** So looking often has two gains. The folds move away, and the errors get smaller. Both are paid with electricity and storage, and with nothing else.

</details>

**13.** *The lost value.* On an old recording a click has destroyed a single value, g(0). All the others are good. The rate is F = 1. The music uses only the share r of the possible width: $$\hat g$$ is 0 from r/2 on, with r < 1.

- (a) Show that the block may then be narrower, so that $$\;g(t) = \sum_n g(n)\,r\,\text{sinc}\bigl(r(t-n)\bigr)$$
- (b) Put t = 0. The lost value stands on both sides. Solve for it.
- (c) Write the formula down for r = ½, and test it with the constant 1. Which famous sum turns up?
- (d) The other values have errors with the spread s. Find the spread of the rebuilt value. Calculate it for r = 0.5, 0.8, 0.9.
- (e) What happens for r = 1? Does this fit to the last problem?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Between r/2 and F/2 there is nothing. So one may cut at r/2 as well as at ½. A block of the width r belongs to r sinc(rt).

(b) On the right the lost value has the weight r · sinc(0) = r. So g(0)(1 − r) is the rest of the sum, and

$$g(0) = \frac r{1-r}\sum_{n\ne0}g(n)\,\text{sinc}(rn)$$

(c) sinc(n/2) is 0 for even n, and 2/π, −2/(3π), 2/(5π) for n = 1, 3, 5. The factor r/(1 − r) is 1. So

$$\begin{aligned} g(0) = \tfrac2\pi\Bigl(&g(1)+g(-1) \\ &-\tfrac13\bigl(g(3)+g(-3)\bigr) \\ &+\tfrac15\bigl(g(5)+g(-5)\bigr)-\dots\Bigr) \end{aligned}$$

For the constant 1 this is 4/π · (1 − ⅓ + ⅕ − …) = 4/π · π/4 = 1 ✓. It is *Leibniz's sum* from Stage 11.

{% include figure.html name="sa-lost" caption="The weights with which the neighbours tell the lost value, for a half and for nine tenths. The more of the width is used, the larger the weights, and the further they reach." %}

(d) By Problem 12 the sum of all sinc²(rn) is 1/r. Without n = 0 it is 1/r − 1 = (1 − r)/r. Times r²/(1 − r)² gives the variance

$$s^2\,\frac r{1-r}$$

The spreads are s, 2s and 3s.

(e) The factor grows beyond all bounds. *With r = 1 each value has its own voice, and no other one knows it.* If it is gone, it is gone. For r < 1 the list says more than is necessary, and what is said twice can be repaired.

**Check.** (d) for r = 0.9: 0.9/0.1 = 9 and √9 = 3 ✓.

**Answer:** (a), (b) as shown. (c) Leibniz's sum. (d) s, 2s, 3s. (e) It cannot be repaired; the values are independent.

**Close.** Here is a thought that goes far beyond recordings. *Repairing needs surplus.* Whoever saves the last bit of space throws away the possibility to correct errors. The same idea stands behind the codes on tickets and on discs, which can be read even with a scratch.

</details>

## In a paper

Richard Zhang, "Making Convolutional Networks Shift-Invariant Again", Proceedings of the 36th International Conference on Machine Learning, 2019, arXiv 1904.11486.

**The task.** A network looks at a photo and says what is on it. Now move the photo by one pixel to the right. No human being sees a difference. The network often does. "Small shifts in the input can drastically change the output", says the paper. For a small red aeroplane the probability of the right answer jumps between nearly 1 and nearly 0 while the photo is pushed along a diagonal, pixel by pixel. It comes back every 8 pixels. (Remember this number.) Among 100 pairs of the same photo, moved differently, a widely used network called ResNet50 gives two different answers for about 11. Why? And what helps?

**The idea.** Such networks consist of convolutions, and a convolution does not care where something is (it does not look at the clock). But on the way the picture is made smaller again and again. The usual tool for this is **max-pooling**: divide the row into pairs, and keep the larger value of each pair. That means: *take the larger one of two neighbours at every place, and then keep only each second value.* The first half is harmless. The second one is a look at every second place, without any filter before. The author puts the filter in between: maximum, blur, then keep each second value.

**Count along.** The example of the paper is a row of eight pixels, thought of as a circle:

$$0,\ 0,\ 1,\ 1,\ 0,\ 0,\ 1,\ 1$$

The larger one of each pixel and its right neighbour is 0, 1, 1, 1, 0, 1, 1, 1. Keep the even places: 0, 1, 0, 1. Now move the picture by one pixel. This keeps the odd places: 1, 1, 1, 1. *One pixel, and out of stripes comes a plain surface.* With the filter (1, 2, 1)/4 in between, the row becomes

$$\tfrac12,\ \tfrac34,\ 1,\ \tfrac34,\ \tfrac12,\ \tfrac34,\ 1,\ \tfrac34$$

The even places give ½, 1, ½, 1 and the odd ones ¾, ¾, ¾, ¾. "These are closer to each other", says the paper, and leaves it at that.

{% include figure.html name="sa-pool" caption="The row after the maximum, above without a blur and below with it. Squares are the even places, circles the odd ones." %}

**Work it.** With this lesson you can say more. Write the row 0, 1, 1, 1 as a sum of waves (lesson 17.3, with four places):

$$m_n = \tfrac34-\tfrac12\cos\frac{\pi n}2-\tfrac14(-1)^n$$

Test it: for n = 0 it is ¾ − ½ − ¼ = 0, for n = 1 it is ¾ + ¼ = 1, for n = 2 it is ¾ + ½ − ¼ = 1 ✓. There are three parts: a constant, a wave with four pixels and one with two. Look only at each second place, and the fold is at the wave with *four* pixels.

- The wave with two pixels lies beyond the fold. It falls onto the constant: −¼ on the even places, +¼ on the odd ones. That is a false brightness, once ½ and once 1. The truth is ¾.
- The wave with four pixels lies *on* the edge. On the even places it shows its full height, on the odd ones nothing at all, as in Step 5.

Now the filter: (1, 2, 1)/4 multiplies a wave with f swings a pixel by (1 + cos 2πf)/2. For two pixels that is 0, and for four pixels it is ½. So the blurred row is

$$\tfrac34-\tfrac14\cos\frac{\pi n}2$$

*The false brightness is gone.* The mean is now ¾ in both cases. What is left of the difference is the wave on the edge, at half its height. This is not an accident of the example. It is the only thing that this filter can leave at this place.

What about the aeroplane, whose answer came back every 8 pixels? After three halvings the network looks only at every eighth place. If the photo moves by 8 pixels, all looks fall onto the same spots again. *The 8 is the fingerprint of three halvings.* (This network has five of them. So the first three alone do the damage here.)

**What came out.** On the collection ImageNet with its 1,000 kinds of things, three filters were put into nine networks. For ResNet50:

| filter | left at the edge | same answer | right |
| --- | --- | --- | --- |
| none | 1 | 89.2% | 76.2% |
| (1, 1) | 0.71 | 90.0% | 76.8% |
| (1, 2, 1) | 0.50 | 90.9% | 76.8% |
| (1, 4, 6, 4, 1) | 0.25 | 91.3% | 77.0% |

The second column is our calculation, and the others are from Table 6 of the paper. The order is the same. In all 27 cases both the steadiness and the number of right answers went up. No single number had to be learned in addition. On a second collection of small pictures, the effect was larger still. There a network that had never seen moved photos fell from 91.6 to 87.4 per cent when the photos were moved. With the longest filter it had 93.0 in both cases.

**Read closely.** Three things.

1. *The maximum makes waves itself.* The row at the beginning, 0, 0, 1, 1, has no wave with two pixels at all: 0 − 0 + 1 − 1 = 0. After the maximum there is one, with the size ¼. A maximum does not add, in the sense of the last lesson, and what does not add can make new waves. So it is not enough to blur the photo at the beginning. The filter must stand *directly before the second look*. The author has tried out the other order as well, blur first and then the maximum, and it was worse.
2. *"Invariant again" is a large word.* With the best filter ResNet50 still gives two different answers for 8.7 of 100 pairs. Before it was 10.8. So a fifth of the disagreement is gone, and four fifths have stayed. You can name some reasons. The filters are short, and leave a quarter at the edge. The first layer was left as it was in most of the networks, because it would have cost too much computing time. And after each filter the next layer comes, cuts off everything below 0, and makes new fast waves.
3. *Is it a surprise that it gets better?* The author calls it a "surprising, unexpected result, as low-pass filtering removes information". But keeping only each second value also removes half of the information, with or without a filter. The filter only decides *which* half. Without it the fast waves are not removed. They are laid on top of the slow ones, and spoil these as well. Even so, the gain is not guaranteed. When the network for the small pictures was trained with moved photos, it lost some right answers with the longer filters: 93.8 became 93.2.

**Four things for a reader.**

- Take the smallest example of a paper and take it apart into waves. Often you then know more than the text says.
- Whenever something is halved, a picture, a list, a rate, ask what stands in front of it.
- Turn percentages round. "From 89.2 to 91.3" sounds small, and "invariant" sounds complete. "A fifth fewer contradictions" is what happened.
- A filter helps only at the right place. Look for the steps that do not add, and put it behind them.

## In code

Optional. Nothing later depends on it.

`seen` folds a frequency, and `between` is the formula with the sincs. Then a week in the cold store: once with a look at every full hour, once with a look at a random minute of each hour, and twice with means.

```python
from cmath import exp
from math import cos, pi, sin
from random import Random


def seen(f, rate):
    """The slowest frequency that gives the same list."""
    rest = f % rate
    return rest - rate if rest > rate / 2 else rest


def sinc(x):
    return 1.0 if x == 0 else sin(pi * x) / (pi * x)


def between(values, first, x):
    """The function between the looks; values[0] belongs to look first."""
    return sum(v * sinc(x - first - k) for k, v in enumerate(values))


def size(times, values, f):
    """How large is the wave f in this list?"""
    return abs(2 / len(times) * sum(v * exp(-2j * pi * f * t)
                                    for t, v in zip(times, values)))


def store(t):
    """The compressor's wave, in degrees around the mean; t in minutes."""
    return cos(2 * pi * t / 50)


if __name__ == "__main__":
    for f in (22, 24, 26, 36, 46):
        print(f"film, {f} turns: {seen(f, 24):+d}")

    for pairs in (1, 4, 50):
        looks = range(1 - pairs, pairs + 1)
        list_ = [store(20 * n) for n in looks]
        value = between(list_, looks[0], 0.5)
        print(f"{2 * pairs:3d} looks: {value:.3f}, true {store(10):.3f}")

    hours = range(168)
    dice = Random(5)
    plans = {
        "every hour": [60 * h for h in hours],
        "at random": [60 * (h + dice.random()) for h in hours],
    }
    print("one week        300 min   50 min")
    for name, times in plans.items():
        values = [store(t) for t in times]
        false, true = (size(times, values, 1 / p) for p in (300, 50))
        print(f"{name:14s} {false:8.2f} {true:8.2f}")
    times = plans["every hour"]
    for minutes in (60, 50):
        values = [sum(store(t + m) for m in range(minutes)) / minutes
                  for t in times]
        name = f"mean of {minutes} min"
        print(f"{name:14s} {size(times, values, 1 / 300):8.2f}")
```

It prints:

```text
film, 22 turns: -2
film, 24 turns: +0
film, 26 turns: +2
film, 36 turns: +12
film, 46 turns: -2
  2 looks: 0.122, true 0.309
  8 looks: 0.352, true 0.309
100 looks: 0.303, true 0.309
one week        300 min   50 min
every hour         1.00     1.00
at random          0.12     0.96
mean of 60 min     0.16
mean of 50 min     0.00
```

With looks at every full hour the false wave is as large as the true one, and no calculation can decide between them. With random looks the true wave stands out, although nobody looked more often. And the last two lines show that it is not only important *that* one takes a mean, but also over how long.

**Your turn.** Program Problem 13. Make a piece of music out of eight waves, all in the lower share r of the possible range. Destroy the value in the middle, and calculate it from the others. How exact is it? And how exact is it if the others have errors of 0.01?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
from statistics import pstdev


def lost(values, middle, share):
    """The value in the middle, found from all the others."""
    rest = sum(v * sinc(share * (n - middle))
               for n, v in enumerate(values) if n != middle)
    return share / (1 - share) * rest


def music(n, share, dice):
    """Eight waves with random phases, all below share / 2."""
    waves = [(share / 2 * (k + 0.5) / 8, dice.random()) for k in range(8)]
    return [sum(cos(2 * pi * (f * k + turn)) for f, turn in waves)
            for k in range(n)]


dice = Random(3)
print("share   clean   noise 0.01   rule")
for share in (0.5, 0.8, 0.9):
    clean, noisy = [], []
    for _ in range(200):
        tune = music(2001, share, dice)
        clean.append(lost(tune, 1000, share) - tune[1000])
        heard = [v + dice.gauss(0, 0.01) for v in tune]
        noisy.append(lost(heard, 1000, share) - tune[1000])
    rule = 0.01 * (share / (1 - share)) ** 0.5
    print(f"{share:5.1f} {pstdev(clean):7.4f} {pstdev(noisy):12.4f}"
          f" {rule:6.3f}")
```

It prints:

```text
share   clean   noise 0.01   rule
  0.5  0.0036       0.0103  0.010
  0.8  0.0066       0.0220  0.020
  0.9  0.0080       0.0308  0.030
```

The second column should be 0. The rest comes from the long arms of the sinc, which were cut off after 1,000 values. The third column follows the rule of Problem 13: once, twice, three times the error of the neighbours. *The fuller the list, the less it can repair.*

</details>
