---
title: "Convolution"
description: "In 2010 somebody bursts a balloon under the great dome of Hagia Sophia. A year later a choir sings in a studio in California, and it sounds as if they stood under that dome. How can one bang know what a building does to a song? Here you learn the calculation behind it, first with three numbers on two strips of paper, then with functions. It is the long multiplication of primary school without the carrying, and for waves it becomes an ordinary product. You find out why chant had to be slow, why a mean over eleven days turns a weekly rhythm upside down, why the spots of light under a tree are round, how many beds a ward needs on a Friday, and why a blurred number plate cannot simply be made sharp by a division. In the paper a neural network learns this calculation wave by wave, and you find its true size by counting."
level: Beginner
time: 5 h
math: true
prereqs:
  - /math/fourier-analysis/rules-of-the-transform/
  - /math/fourier-analysis/the-complex-form/
next:
  - /math/fourier-analysis/sampling-and-aliasing/
---

## The problem

Hagia Sophia in Istanbul was the largest cathedral of the world for nearly a thousand years. Under its dome a sound does not end. When a singer stops, the building goes on singing, for about eleven seconds.

How did the old chants sound in there? In 2010 nobody could try it. The building was a museum, and singing was not allowed. But Bissera Pentcheva, a historian of art from Stanford, got the permission to make one sound that is not music. Somebody burst a balloon with a pin on a long pole, and a small microphone at each ear recorded what the building made of it. There were four such bangs, two in May and two in December.

A year later a choir sang the old chants in a studio in California. A computer took each voice, did a calculation with it, and played the result to the singers while they sang. They stood in a studio, and they heard the dome. So they sang as slowly as the dome demands. A chant of three lines takes more than three minutes in there. In 2019 there was a record.

Think about how strange that is. The balloon made a bang of a few thousandths of a second. The choir sang notes, words and pauses for more than an hour. The building had never heard this choir. And yet four bangs were enough to tell what it would have done to every single one of these notes.

- What must you know about a thing, a hall, a lens, a river, in order to say what it makes of *everything* that you give to it?
- How does one calculate the answer, by hand if need be?
- When does the trick fail? And can one also go back, and take the hall away from a recording?

One idea opens the door. *A song is a row of small bangs. Each of them wakes its own copy of the answer, and all the copies add up.*

## Building the idea

### Step 1: A song is a row of bangs

Begin with a hall so small that you can calculate it in your head. Time goes in beats. One bang of the size 1 brings this answer: 4 in the same beat, 2 in the next one, 1 in the one after that. Then the hall is silent.

Now play a song of three beats: 3, 0, 2. The first bang has the size 3. So its answer is 12, 6, 3. The second one is silent. The third one has the size 2, and it comes two beats later. Its answer is 8, 4, 2, two beats later as well. Write the copies under each other, each in its own beat, and add:

| beat | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| from 3 | 12 | 6 | 3 | | |
| from 0 | | 0 | 0 | 0 | |
| from 2 | | | 8 | 4 | 2 |
| heard | 12 | 6 | 11 | 4 | 2 |

{% include figure.html name="cn-copies" caption="Above, the three beats of the song. Below, what is heard. Each beat of the song has started its own copy of the answer, and in beat 2 two copies lie on top of each other." %}

There is a quick check. The song has 5 in all, and the answer of the hall has 7. What is heard has 12 + 6 + 11 + 4 + 2 = 35 = 5 · 7 ✓. Each unit of the song brings all of its 7 units, only at different times.

You have done this calculation hundreds of times. Multiply 302 by 421 on paper. You write shifted rows under each other and add up the columns. The columns are 12, 6, 11, 4, 2, and 12 · 10,000 + 6 · 1,000 + 11 · 100 + 42 = 127,142. *It is long multiplication without the carrying.* The multiplication of two polynomials is the same thing once more.

This way of combining two lists, or two functions, is called their **convolution**. One writes a star: heard = song ∗ answer. The answer to a single bang of the size 1 is called the **impulse response**, and we call it h.

### Step 2: The listener reads the table differently

We went through the table row by row. That is the view of the *sender*: each bang sends out its copy. Now go down one column. That is the view of the *listener*. What arrives in beat 2?

- From the bang of beat 2, which is brand new: 2 · 4 = 8.
- From the bang of beat 1, which is one beat old: 0 · 2 = 0.
- From the bang of beat 0, which is two beats old: 3 · 1 = 3.

Together 11. The listener asks of every earlier bang: how strong were you, and *how old are you now?* The age tells how far its answer has got. For what is heard in beat n, the bang of beat k has the age n − k:

$$y_n = \sum_k g_k\,h_{n-k}$$

Here is the minus sign that puzzles everybody. Along the song time runs forwards. But the older a bang is, the further to the left it stands. So the answer has to be laid out backwards. Make it out of paper: write the song on one strip, and the answer *turned round*, 1, 2, 4, on a second strip. Lay the second below the first, so that the 4 is under the beat that you ask about. Multiply what stands on top of each other, and add. For the next beat push the strip on by one place.

{% include figure.html name="cn-strip" caption="The strip with the answer is turned round and pushed along below the song. Here the 4 stands under beat 2: 3 · 1 + 0 · 2 + 2 · 4 = 11." %}

Both views give the same numbers. For understanding, the sender is better, and for calculating by hand, the listener.

### Step 3: From beats to every moment

A real song has no beats. Cut it into pieces so short that each one is as good as a bang. The piece at the moment u, with the length du, has the strength g(u) du. At the moment t it has the age t − u. So the sum becomes an integral:

$$(g*h)(t) = \int_{-\infty}^{\infty} g(u)\,h(t-u)\,du$$

(And the bangs that come after the moment t? Their age is negative. A hall does not answer before it is asked, so h is 0 there, and they bring nothing.)

You have met it twice already, in lesson 14.7, where it gave the density of a sum, and in lesson 15.5, where rain ran through a brook. Now it gets its own name and its own picture.

Take a block of the length 1 and let it go through a thing whose answer is also a block of the length 1. Turn the second block round (one does not see that), and push it along. When the two do not touch, there is 0. Then they begin to overlap, and the overlap grows evenly. For one moment they lie exactly on top of each other: 1. Then it goes down again. Out comes a *tent*.

{% include figure.html name="cn-slide" caption="A block is pushed over another block. The tinted area is the overlap, and its size is the height of the tent at this moment." %}

{% include viz.html type="function-plot" family="echo" caption="Above, the song and the answer of the hall, turned round and pushed to the moment t. Where both are at work, the product is tinted. Below, the area of the product, moment for moment." %}

*Try it:* take the block and the decay, and push t slowly from left to right. The curve below rises as long as the block lasts, and then it dies away. Then take the two bangs as the song. You see two copies of the answer, and that is Step 1 again.

Four things you can read off at once.

- **The order does not matter.** g ∗ h = h ∗ g. Put a = t − u, the age, and the two change places. A choir in a dome sounds like a dome that is played by a choir.
- **The areas multiply**, as 35 = 5 · 7.
- **The lengths add.** A song of 60 seconds in a hall of 11 seconds lasts 71 seconds.
- **A kick changes nothing.** The kick δ of lesson 17.4 is the bang itself, so δ ∗ h = h. A kick that comes 2 seconds later gives h, 2 seconds later.

### Step 4: Who obeys?

We have used two properties of the hall without saying so.

1. **It adds.** Two sounds together give the two answers together, and a sound that is twice as strong gives an answer that is twice as strong.
2. **It does not look at the clock.** The same sound an hour later gives the same answer an hour later.

You know both from lesson 17.3. They are all that is needed. *If a thing adds, and does not look at the clock, then one single bang tells you everything about it.* For every song is a sum of bangs.

This is why the balloon works. And this is where you have to look when it does not work.

| thing | its answer to a bang | fails when |
| --- | --- | --- |
| a hall | the echoes | people fill it |
| a lens | a small blurred spot | you look at the rim |
| a brook | a wave after a shower | the soil is frozen |
| a shop | returns after a sale | it is Christmas |
| a drug | its level in the blood | the liver is busy |

Look at the last column. In each case one of the two properties has gone. With the drug it is the first: a liver that is busy does not break down twice as much when the dose is twice as large. With the others it is the second. (For a lens the "clock" is the place in the picture: a point at the rim must give the same spot as a point in the middle.) A full hall is another hall than an empty one: coats swallow sound. So with the balloon one hears a choir in an *empty* church. That is a real limit of the project, and it is no fault of the calculation.

You can test a thing without knowing how it works. Give it a bang, and then a bang that is twice as strong. Then give it a bang tomorrow. If the answers are not twice as large, or not the same as today, then no impulse response will describe it. *Two bangs are a good measurement. Three are an honest one.*

### Step 5: What happens to one wave

Now ask the question that has opened every door in this stage. What happens to one single wave?

Send $$e^{2\pi ift}$$ into the hall. A bang that is a seconds old was sent when the arrow stood at t − a. So

$$\begin{aligned} y(t) &= \int h(a)\,e^{2\pi if(t-a)}\,da \\[4pt] &= e^{2\pi ift}\int h(a)\,e^{-2\pi ifa}\,da \end{aligned}$$

The integral on the right does not contain t. It is a number, and you know it: it is $$\hat h(f)$$, the transform of the answer. *The wave comes out as the same wave, times a number.* It is louder or softer, it is late, but it has the same pace.

In lesson 17.3 we called these numbers $$H_n$$, and we had to find them one after the other, with one wave each. Here is the reason why a balloon is so much better. A kick contains all waves, and all equally strong. So the building answers all questions at once, and $$\hat h$$ takes the one bang apart into all the $$H$$.

{% include figure.html name="cn-roads" caption="Two roads from the song to what is heard. The upper one goes through the convolution. The lower one goes through the waves, and there it is only a multiplication." %}

A song is a sum of waves. Each one gets its number. So:

> **The convolution theorem.** $$\widehat{g*h}(f) = \hat g(f)\cdot\hat h(f)$$

In words: *what is a convolution in time is an ordinary product in the waves.* Try it on the tent. A block has the transform sinc f. The tent is block ∗ block, so its transform must be sinc f · sinc f. In Problem 3 of the last lesson you found sinc² f with two other methods ✓.

And everything you know about products is now at your service. A song that goes through a microphone, then through a cable, then through a hall, is multiplied three times. So the order of the three does not matter, and all three together are *one* thing with the answer $$h_1*h_2*h_3$$.

### Step 6: A mean is a convolution

Here is the convolution that people use every day without its name. The numbers jump about, so you draw a smooth line through them: for every moment take the mean over the last T days. That is a convolution with a block of the length T and the height 1/T. (Its area is 1. If it were not, the mean of a constant would not be that constant.)

What does it do to a wave? For a block around 0 the number is

$$\hat h(f) = \text{sinc}(fT)$$

where fT says how many swings fit into the piece over which you take the mean. (A block around 0 takes half of its days before the moment and half after it. The mean over the *last* T days is the same curve, only T/2 later. So the sizes are the same, and each arrow is turned back by fT/2 turns as well.)

| swings in the piece | what is left |
| --- | --- |
| 0 | 1 |
| ¼ | 0.90 |
| ½ | 0.64 |
| 1 | 0 |
| 1½ | −0.21 |
| 2 | 0 |
| 2½ | 0.13 |

Slow swings go through, and fast ones die. In lesson 13.9 we said that such a filter lets slow changes pass, and here you see exactly how much of each. If a whole number of swings fits, nothing is left, and that is often just what one wants.

But look at the row with 1½. The number is *negative*. The wave has not only become smaller. It stands on its head. Where the truth has a top, the smooth curve has a valley.

{% include figure.html name="cn-mean" caption="What a mean leaves of a wave, against the number of swings in the piece. Between 1 and 2 swings the number is negative. The small picture shows what this means: a wave with 1½ swings in the piece, and its mean, upside down." %}

*Smoothing does not only take things away. It can put things there.* A bell in the place of the block does not have this fault, because its transform is a bell, and a bell is never negative. The price is that it has no zeros either.

### Step 7: Middles add, and so do the squares of the spreads

A blurred picture is photographed with a second blurred camera. How blurred is it now?

Take answers that are nowhere negative and have the area 1. Then they are densities, as in Stage 14, with a mean and a standard deviation. If two random numbers are *independent* and have these densities, then the convolution is the density of their sum (lesson 14.7). For the blur this means: the first camera moves each grain of light by a random step, and the second one adds a step of its own. So

> The means add, and the variances add: $$\sigma^2 = \sigma_1^2 + \sigma_2^2$$

A blur of 3 millimetres and one of 4 give one of 5, and not of 7. And 10 and 1 give 10.05. *The larger blur wins nearly alone.* So there is no use in buying a better lens for a camera that shakes.

Now do the same blur again and again. Block, then block ∗ block, which is a tent, then block ∗ block ∗ block. The third one is already so round that by eye you can hardly tell it from a bell.

{% include figure.html name="cn-bells" caption="A block, twice the same block, three times the same block. The dashed line is the bell with the same spread as the third one." %}

That is the central limit theorem of lesson 14.10, seen from the other side. A convolution takes place each time that something independent is added. And picture programs use it: a mean over a block is very quick to calculate, and three of them one after the other look like an expensive bell.

### Step 8: Can one go back?

You have a recording from a bathroom, and you want the voice alone. In the waves it looks like child's play. What is heard is $$\hat y = \hat g\cdot\hat h$$. So divide:

$$\hat g(f) = \frac{\hat y(f)}{\hat h(f)}$$

This is called **deconvolution**. For some things it works wonderfully. But look at the table of Step 6. At 1 swing in the piece the blur has the number 0. This wave has been multiplied by nothing. It is gone, and no division brings it back. And close by, where the number is 0.01, you divide by 0.01. The wave comes back, and so does the noise of the measurement, a hundred times as loud.

{% include figure.html name="cn-divide" caption="The size of the blur of a block, and what one would have to multiply with in order to take it back. Near the zeros this goes beyond all limits. The dashed curve is a careful division." %}

The cure is to divide with care. Where $$\hat h$$ is large compared with the noise, divide. Where it is small, let the wave go. One formula does both. For a real $$\hat h$$ it says: multiply by

$$\frac{\hat h}{\hat h^2 + r^2}$$

where r is the size of the noise compared with the size of the thing that you look for, wave by wave. If $$\hat h$$ is much larger than r, this is $$1/\hat h$$. If it is much smaller, it is nearly 0. (For a complex $$\hat h$$ the upper one is the conjugate, and below stands $$\lvert\hat h\rvert^2$$.) It is called the **Wiener filter**. Example 3 needs it.

*A blur is not a veil that you can pull away. A part of what was there has been multiplied by nothing.*

## Where the formula comes from

**The theorem.** Write down the transform of the convolution, with both integrals:

$$\int\Bigl(\int g(u)\,h(t-u)\,du\Bigr)e^{-2\pi ift}\,dt$$

We may first add up over t and then over u. (That is allowed when the sizes of g and h have finite areas, lesson 13.11.) For a fixed u put t = u + a, where a is the age. The arrow splits into two:

$$\begin{aligned} &\int g(u)\,e^{-2\pi ifu}\Bigl(\int h(a)\,e^{-2\pi ifa}\,da\Bigr)du \\[4pt] &\quad = \hat g(f)\,\hat h(f) \end{aligned}$$

The bracket does not depend on u, so it goes in front. That is all. The heart of it is one property of the arrows: *turning by u and then by a is the same as turning by u + a.* A sum of times becomes a product of arrows.

**The mirror.** The table of the last lesson can be read from right to left, and so can this. *A product in time is a convolution in the waves*: gh has the transform $$\hat g*\hat h$$. You have seen it before. When Quinn cut a piece out of the tape, the hum was multiplied by a block. So its sharp line was convolved with a sinc, and that is why it got thick.

**One bang is enough.** Take a list. A song is a sum: for each beat k a bang in this beat, with the strength $$g_k$$. The thing adds, so what comes out is the sum of $$g_k$$ times the answer to a bang in beat k. It does not look at the clock, so this answer is h, moved by k beats: in beat n it has the value $$h_{n-k}$$. There is the formula of Step 2. Nothing else was used.

**What the means and variances do.** For densities $$\hat g(0) = \hat h(0) = 1$$. By the rule for t · g(t), the slope of $$\hat g$$ at 0 is −2πi times the mean. The product rule at 0 gives

$$(\hat g\hat h)' = \hat g' + \hat h'$$

so the means add. Now move both so that their means are 0. Then the slopes are 0, and the second derivative of the product is $$\hat g'' + \hat h''$$, without a middle term. The second derivative is −4π² times the variance. So the variances add.

**Round and round.** If the song repeats itself with the period L, then the answer does so too. What rings on beyond the end of the period falls onto its beginning. For the arrows of lesson 17.3 the rule is still a product: each $$c_n$$ of the song is multiplied by $$\hat h(n/L)$$. But it is a *round* convolution, on a circle. A computer that calculates with a finite list of waves always calculates on such a circle, whether you want it or not. Problem 5 shows how one gets out of it.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Think of two people who shout into a hall one after the other. *Each bang sends its copy, the copies add up.* This gives you the table with the shifted rows. A column of the table asks each bang for its age, and there is t − u. Then send one arrow through: it comes out as itself, times $$\hat h(f)$$. So waves are multiplied. If you are not sure about a formula, test it with (3, 0, 2) and (4, 2, 1), and look whether 35 comes out.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Why the chants are slow

In Hagia Sophia the energy of a sound falls to a millionth in about 11 seconds. (That is the definition of the *reverberation time*.) Somebody stands far away from the singers.

**Asked.** If a singer spoke as fast as in daily life, four syllables a second, what would arrive? How long must a note be, so that one hears it and not the notes before it?

**Plan.** What the hall makes of a sound is a convolution. The waves come back from a thousand places, in no order. For numbers without any order the squares add up, and the mixed products cancel in the mean (lesson 14.5). So we may do the calculation with the *energies*. The answer to a bang of the energy 1 falls like $$e^{-a/\tau}$$ with its age a. Find τ, then ask how much of the energy that arrives now has an age of less than one syllable.

**Work.** *The time constant.* A millionth after 11 seconds:

$$\tau = \frac{11}{\ln 10^6} = \frac{11}{13.82} = 0.796\ \text{seconds}$$

*The answer to a bang.* It shall have the area 1, so that we count in shares: $$h(a) = \tfrac1\tau e^{-a/\tau}$$ for a > 0.

*One moment.* The speech goes on without a pause and always equally strong. What arrives now is the integral over all ages. The part with an age of less than T belongs to the syllable that is just being spoken, if this syllable has lasted for the time T:

$$\int_0^T \frac1\tau e^{-a/\tau}\,da = 1-e^{-T/\tau}$$

At the end of a syllable of T = 0.25 seconds this is $$1-e^{-0.314} = 0.27$$. So 27 per cent of what one hears is the present syllable, and 73 per cent is the past. The word drowns in the words before it.

*How long must it be?* Let nine tenths belong to the present note. Then $$e^{-T/\tau} = \tfrac1{10}$$, and

$$T = \tau\ln10 = 1.83\ \text{seconds}$$

That is 11/6, and this is no accident. A tenth is a sixth of the way to a millionth, on the scale of the exponents. *A note must last a sixth of the reverberation time*, whatever the hall.

{% include figure.html name="cn-hall" caption="The energy that arrives, taken apart by syllables. Above, four syllables a second: the present one is always the smaller part. Below, notes of two seconds: each has pushed away the one before when it ends." %}

*Now turn it round.* You want to give a talk with four syllables a second. Then a sixth of the reverberation time may be 0.25 seconds, so the hall may have 1.5 seconds at most. A good classroom has 0.6 seconds, and there $$1-e^{-0.25\cdot13.82/0.6} = 99.7$$ per cent of the energy is new.

*What did we leave out?* The sound that comes straight from the mouth to the ear. Close to the speaker it is stronger than everything else. That is why in a church one understands the person beside one and not the one at the altar, and why loudspeakers in churches hang on every pillar.

**Close.** With notes of 2 seconds, 92 per cent belong to the present note, and a chant of three lines takes some minutes. The composers did not calculate this. They listened. *A piece of music is written for an answer h*, and in another hall it is another piece. In a church, speak slowly and make pauses, and the hall will help you. Speak faster in order to be done with it, and nobody will understand a word.

### Example 2: Your move. The bridge on which everything stands on its head

A city counts the cyclists on a bridge. On working days there are many, at the weekend few. In good approximation the number on day t is

$$4{,}000 + 1{,}500\cos\Bigl(\frac{2\pi t}7\Bigr)$$

with the top on a Wednesday, t = 0. The curve is restless, so the office shows a smooth one. For each day it takes the mean of eleven days: the day itself, the five before and the five after. Then a letter arrives. "On your curve there are the most cyclists at the weekend. So these are people out for pleasure. Why build a lane for commuters?"

{% include figure.html name="cn-bridge" caption="Four weeks on the bridge. The dots are the days, and the thick line is the curve of the office." %}

**Asked.** What has happened, and what should the office do?

**Plan.** The mean is a convolution with a block of eleven days. Find the number with which it multiplies the wave of the week.

- (a) Estimate the number with the table of Step 6.
- (b) Calculate it exactly: a mean of eleven separate days is a sum of eleven arrows.
- (c) For which lengths does the week vanish completely? What about the harmonics of the week? And is 28 days better than 7?
- (d) In spring the numbers grow by 2 per cent each day. The office now shows the mean of the *last* seven days, because nobody knows the next three. How far is it behind?

<details class="check" markdown="1">
<summary>Part (a): the estimate</summary>

11/7 = 1.57 swings of the week fit into the piece. That is just beside 1½, and there the number is −0.21. More exactly,

$$\begin{aligned} \text{sinc}\tfrac{11}7 &= \frac{\sin(1.571\,\pi)}{1.571\,\pi} \\[10pt] &= \frac{-0.975}{4.937} = -0.20 \end{aligned}$$

**Answer:** about −0.2.

**Close.** Negative. That is the whole story. The week is a fifth as large as before, and it stands on its head.

</details>

<details class="check" markdown="1">
<summary>Part (b): eleven arrows</summary>

The days −5 to 5 give eleven arrows, each turned by 360°/7 = 51.4° against the one before. Their sum lies on the real axis, because the days on both sides are mirror images. By Step 9 of lesson 7.7 or by adding up:

$$\begin{aligned} \frac1{11}\sum_{k=-5}^{5}\cos\frac{2\pi k}7 &= \frac{\sin(11\pi/7)}{11\sin(\pi/7)} \\[4pt] &= \frac{-0.975}{4.773} = -0.204 \end{aligned}$$

*By hand:* any seven days in a row add up to 0. So of the eleven days four are left, for instance 2, 3, 4 and 5 days after the top. Their cosines are −0.223, −0.901, −0.901, −0.223, together −2.247. Divided by 11 this is −0.204 ✓.

So the curve of the office shows 4,000 − 306 cos(2πt/7).

**Answer:** −0.204. The curve goes from 3,694 on Wednesday to 4,276 on Saturday and Sunday.

**Close.** The mean of eleven days that begins on a Friday contains Friday to Monday twice. So it counts the weekend twice, and this mean stands in the picture on a Wednesday. Nothing about it is mysterious. But nobody looks for it.

</details>

<details class="check" markdown="1">
<summary>Part (c): the right length</summary>

The number is 0 when 7 divides the length: 7, 14, 21, 28. A week is not a pure wave. It also has the harmonics with 7/2 and 7/3 days. But if one whole week fits into the piece, then so do two or three whole swings of the harmonics, and they vanish as well.

28 days are not better. They also smooth away what one wants to see. A cold spell of two weeks loses half of its depth in a mean over four.

**Answer:** Whole weeks. All harmonics vanish too. Take the shortest, 7 days.

**Close.** *If you know the rhythm that disturbs you, take the mean over exactly one period.* A number like 10 or 11 is not "a bit smoother" than 7. It is wrong.

</details>

<details class="check" markdown="1">
<summary>Part (d): the end of the curve</summary>

Let today have the level 1. The days before had 1/1.02, 1/1.02², and so on. The mean of seven is

$$\frac17\cdot\frac{1-1.02^{-7}}{1-1.02^{-1}} = \frac{0.1294}{0.1373} = 0.943$$

The curve is 5.7 per cent too low.

*Another way to see it:* the middle of the last seven days is three days ago, and 1.02⁻³ = 0.942 ✓. *A mean of the last days is a good mean of three days ago.*

**Answer:** 5.7 per cent, or three days.

**Close.** The symmetric mean has no delay, but at the end of the data it does not exist. So a curve that reaches up to today is either late or guesses. A serious one says which.

</details>

### Example 3: Off the usual path. The number plate

It is evening. A car hits a parked one and drives on. A camera at a petrol station has it in the picture. It drove at 50 kilometres an hour, and the shutter was open for 1/250 of a second. In this time the car moved 5.6 centimetres. In the picture that is 10 pixels, and a stroke of a letter is 2 pixels wide.

**Asked.** Can one read the plate?

**The wrong turn.** "Each bright point has been smeared out over 10 pixels. That is a convolution with a block, along the direction of the drive. The speed is known, so the block is known. I calculate the waves of the picture, divide them by those of the block, and go back. If the blur is taken away, the sharp picture must come out. That is a theorem."

Here is one row of the picture, with 120 pixels. A dark stroke has the value 1, the background 0, and the camera adds noise with a standard deviation of 0.03. After the division the values go from −1.02 to 1.98. Of the 18 dark pixels only 13 are among the 18 darkest. It looks like snow.

And there is a trap in the trap. Whoever has divided like this now tests the result: "I blur my picture again and compare it with the photo. It fits to 0.02 everywhere. So it is right."

{% include figure.html name="cn-plate" caption="One row of the plate. From above: the truth, the photo, the plain division, and the careful one. The marks below the last two show where the true strokes are." %}

**What went wrong.** The theorem is about $$\hat y = \hat g\hat h$$. The photo is $$\hat g\hat h$$ *plus noise*. The block of 10 pixels lets the waves with 12, 24, 36, 48 and 60 swings in the row pass with the factor 0. These waves are not in the photo at all. Beside them, for instance at 59, the factor is 0.026. There one divides the noise by 0.026, and so it is 38 times as loud.

And why does the test succeed? The blur kills just those waves in which the rubbish lies. *Whatever you add there, you do not see it after the blurring.* So the test cannot find the fault.

**How to notice.** Three signs. A quantity that must lie between 0 and 1 goes from −1 to 2. The result changes completely if you change the photo by a grain of noise: do it, and compare. And the *factors* tell you before you begin: print $$1/\lvert\hat h\rvert$$ for all waves, and look at the largest one.

**The right way.** Divide carefully, as in Step 8, with $$\lvert\hat h\rvert^2 + r^2$$ below. The noise of a wave is about a tenth of a typical wave of the strokes, so r = 0.1. Where $$\hat h$$ is 0.9, we multiply by 0.9/(0.81 + 0.01) = 1.10, nearly the full 1.11. Where it is 0.026, we multiply by 0.026/(0.0007 + 0.01) = 2.4 in place of 38. Now all 18 dark pixels are the 18 darkest. (That was a little luck. With other grains of noise it is mostly 17, and sometimes 16 or 18.) The mean error, the root of the mean square, has fallen from 0.45 to 0.21, less than half.

| r | mean error | fits the photo to |
| --- | --- | --- |
| 0 | 0.45 | 0.02 |
| 0.03 | 0.30 | 0.03 |
| 0.1 | 0.21 | 0.06 |
| 0.3 | 0.27 | 0.14 |

Look at the last column. *The best picture is not the one that fits the photo best.* Too little care brings noise, and too much care leaves the blur.

**Close.** So the plate can be read in this case. But be honest about what has been gained. Five waves are missing for ever, and what the picture shows at their place is a guess. Had the car been twice as fast, or the noise three times as strong, then even the best r would have found only about 13 of the 18 dark pixels. A letter with a quarter of its strokes in the wrong place is no letter. (A program that has been trained on number plates would still show a sharp one. It would be a plate that is *likely*, and not the one that was there.) If you may choose the camera beforehand, there is a much better way: Problem 7.

## What people get wrong

**Multiplying the two functions.** g ∗ h at the moment t is not g(t) · h(t). *How to notice:* a hall has an answer after the song has ended, although g is 0 there. Any formula that gives silence then is not a convolution.

**Forgetting to turn one of them round.** If you push the answer along *without* turning it, the oldest bang gets the newest answer, and the echo comes before the shout. *How to notice:* put in a single bang. h must come out, and not h backwards. (This other calculation exists too. It is called correlation, and it looks for a pattern, as in Problem 10. The "convolutions" of neural networks are really of this kind. As the network learns the numbers of h itself, it learns them backwards, and nobody minds.)

**Giving the result the length of the song.** The lengths add. *How to notice:* the last note breaks off instead of dying away, or the sum of what comes out is not the product of the two sums.

**Letting the tail bite the head.** Whoever multiplies lists of waves on a computer calculates on a circle. The end of the last note sounds at the beginning, before anybody has sung. *How to notice:* there is something in front of the first note. The cure is to put enough zeros behind the song.

**Losing the step.** A program adds up g · h over all samples. The integral is this sum *times the distance of the samples*. *How to notice:* you take twice as many samples, and the result is twice as large.

**Asking a thing that does not obey.** A telephone that makes loud voices softer, a hall that fills up, a patient whose liver is overworked. *How to notice:* two bangs together do not give the sum of the two answers. Do this test before the measurement, not after it.

**Looking for a rhythm in smooth curves.** Smoothing weakens each wave by its own number, and the number may be negative. *How to notice:* take the mean over another length. If the tops walk about, they come from the smoothing.

## Your turn

Thirteen problems. The first five train the hand, the next five take you out into the world, and the last three ask for more.

### Warm-up

**1.** *With paper strips.* Calculate these convolutions, and test each one with the sums.

- (a) (2, 1, 3) ∗ (1, 0, 2)
- (b) (1, 1) ∗ (1, 1) ∗ (1, 1). Where have you seen this before?
- (c) (1, 1, 1, 1, 1, 1) ∗ (1, 1, 1, 1, 1, 1). What do the numbers count when you roll two dice?
- (d) What does ∗ (1, −1) do to a list? And what does ∗ (1, 1, 1, 1, …) do?
- (e) Go back: (1, 2) ∗ (?, ?) = (3, 8, 4).

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The rows are 2, 1, 3 and, two places later, 4, 2, 6. Together (2, 1, 7, 2, 6).

(b) First (1, 2, 1), then (1, 3, 3, 1). That is the third row of Pascal's triangle, because (1 + x)³ is multiplied out by just this calculation.

(c) (1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1). They count in how many ways the sums 2, 3, …, 12 come about. The chances of a sum are the convolution of the chances.

(d) Each number minus the one before it: *differences*. The other one adds up everything so far: *running sums*. One is the undoing of the other, as in Stage 10.

(e) Begin at the front. 1 · ? = 3, so the first number is 3. Then 1 · ? + 2 · 3 = 8, so the second one is 2. And 2 · 2 = 4 ✓. For short and clean lists one can go back step by step.

**Check.** (a) 6 · 3 = 18 = 2 + 1 + 7 + 2 + 6 ✓. (b) 2 · 2 · 2 = 8 ✓. (c) 6 · 6 = 36 ✓.

**Answer:** (a) (2, 1, 7, 2, 6). (b) (1, 3, 3, 1). (c) 1, 2, …, 6, …, 2, 1: the ways to each sum. (d) Differences; running sums. (e) (3, 2).

</details>

**2.** *A block over a block.* The first block has the height 1 from 0 to 1. The second one has the height 2 from 0 to 3.

- (a) At which moments does the convolution begin and end?
- (b) When is it constant, and how high is it there?
- (c) Give the values at t = 0.5, at t = 2 and at t = 3.75.
- (d) Now the first block is five times as high and five times as short. What changes, and what does not?
- (e) Which two block lengths give a trapezoid that is 10 seconds long at the bottom and 4 seconds at the top?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) From 0 to 1 + 3 = 4.

(b) As long as the short block lies wholly inside the long one: from 1 to 3. The height is the area of the product, 1 · 1 · 2 = 2.

(c) At 0.5 half of the short block has arrived: 1. At 2: 2. At 3.75 only the last quarter is still inside: 0.5.

(d) The area of the short block is still 1. So the top is still 2. But the rise takes only 0.2 seconds. *The shorter the bang, the more the answer looks like h itself.*

(e) The bottom is the sum of the lengths, and the top is the difference. So 7 and 3.

**Check.** (b) The area of the trapezoid is (4 + 2)/2 · 2 = 6, and the areas are 1 · 6 = 6 ✓.

**Answer:** (a) 0 and 4. (b) From 1 to 3, height 2. (c) 1, 2, 0.5. (d) Steeper edges, the same top. (e) 7 s and 3 s.

</details>

**3.** *Two things that run empty.* Let all functions here be 0 for t < 0.

- (a) Calculate $$e^{-t} * e^{-2t}$$. *Hint: for t < 0 there is nothing, so u goes only from 0 to t.*
- (b) Calculate $$e^{-t} * e^{-t}$$.
- (c) Find (a) once more, through the waves. *Hint: write s for 2πif, and take the product apart into two fractions.*
- (d) When is (a) largest, and how large is it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\int_0^t e^{-u}e^{-2(t-u)}du = e^{-2t}\int_0^te^{u}du = e^{-t} - e^{-2t}$$

(b) $$\int_0^te^{-u}e^{-(t-u)}du = e^{-t}\int_0^t1\,du = t\,e^{-t}$$

(c) The transforms are 1/(1 + s) and 1/(2 + s). Their product is

$$\frac1{(1+s)(2+s)} = \frac1{1+s} - \frac1{2+s}$$

and each fraction is the transform of a decay. So $$e^{-t}-e^{-2t}$$ again.

(d) The slope $$-e^{-t}+2e^{-2t}$$ is 0 when $$e^{t} = 2$$, so at t = ln 2 = 0.69. The value is ½ − ¼ = ¼.

**Check.** The areas: 1 · ½ = ½, and $$\int(e^{-t}-e^{-2t})dt = 1-\tfrac12$$ ✓.

**Answer:** (a) $$e^{-t}-e^{-2t}$$. (b) $$t\,e^{-t}$$. (d) At t = 0.69, with the value ¼.

**Close.** A pill that dissolves in the stomach and is broken down in the liver, a tank that runs into another tank: two decays one after the other always give such a hump. And neither of the two rates tells you alone when the top comes.

</details>

**4.** *Without an integral.* Find the convolutions with the rules.

- (a) A bell with the spread 3 around 2, with a bell with the spread 4 around 5. Both have the area 1.
- (b) sinc t ∗ sinc t. What does this say about smoothing with a sinc twice?
- (c) cos 2πt with a block of the length 1 and the height 1, with its middle at 0. And with a block of the length ½ and the height 2, also with its middle at 0?
- (d) g ∗ (a kick at 2, minus a kick at 0).
- (e) Show with the waves that (g ∗ h)′ = g′ ∗ h. Then find the slope of tent = block ∗ block without calculating the tent.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A product of two bells is a bell. The means add to 7, and the spread is √(9 + 16) = 5.

(b) sinc t has the block as its transform, and block · block = block. So sinc ∗ sinc = sinc. *Who has smoothed with it once can do it a second time, and nothing changes any more.* It takes all waves above ½ hertz away and touches no other. There is nothing left to do.

(c) The wave has 1 hertz. The first block gives sinc 1 = 0, so nothing is left. The second one gives sinc ½ = 0.637, so 0.637 cos 2πt.

(d) g(t − 2) − g(t).

(e) Both sides have the transform $$2\pi if\,\hat g(f)\,\hat h(f)$$. *It does not matter to which of the two the slope belongs.* The slope of a block is a kick at −½ and the opposite kick at ½. So the slope of the tent is block(t + ½) − block(t − ½): 1 from −1 to 0, and −1 from 0 to 1.

**Check.** (e) This is what you know from the picture of the tent ✓.

**Answer:** (a) A bell with the spread 5 around 7. (b) sinc t; the second time changes nothing. (c) 0 and 0.637 cos 2πt. (d) g(t − 2) − g(t). (e) 1 on the left half, −1 on the right half.

</details>

**5.** *The tail bites the head.* The song is (1, 0, 0, 2). The hall gives back half of each sound one beat later, so h = (1, ½).

- (a) What is heard?
- (b) A program works with lists of 4 numbers and multiplies the waves. So it calculates on a circle with 4 places. What does it give?
- (c) How many zeros must stand behind the song, so that the circle does no harm?
- (d) A song of 3 minutes goes into the hall of 11 seconds, with 48,000 values a second. How long must the circle be?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) (1, ½, 0, 2, 1).

(b) The fifth number has no place of its own. It falls on the first one: (2, ½, 0, 2). So the song begins twice as loud as it should, because of an echo that has not happened yet.

(c) One. In general the result has (length of g) + (length of h) − 1 numbers, and the circle must have at least so many places.

(d) (180 + 11) · 48,000 = 9,168,000 places.

**Check.** Both results have the sum 3 · 1.5 = 4.5 ✓. So this test does *not* find the fault. The one that finds it is to look at the beginning.

**Answer:** (a) (1, ½, 0, 2, 1). (b) (2, ½, 0, 2). (c) One. (d) About 9.2 million.

</details>

### In the wild

**6.** *Round spots under a tree.* On a sunny day the ground under a tree is covered with round spots of light. But the holes between the leaves have all kinds of shapes. The Sun is a disc that we see under an angle of 0.53°.

- (a) Think of a tiny hole. What does one see on the ground, at the distance d from the hole? How large is it?
- (b) Now the hole has a shape. In which sense is the picture on the ground a convolution? What is g, and what is h?
- (c) A hole is a crooked slit, 5 millimetres long. The ground is 8 metres below it. Why is the spot round? And what would one see 10 centimetres below the hole?
- (d) A spot is 10 centimetres wide. How high up is the hole?
- (e) The edge of a roof is 10 metres above the street. How wide is the zone between full sun and full shade?
- (f) What happens to the spots when the Moon covers a part of the Sun?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Each point of one shape sends its own copy of the other" is a convolution, here with places in the role of moments.

(a) From each point of the Sun a ray goes through the hole. So on the ground there is a picture of the Sun, a disc, upside down. Its width is

$$d\cdot2\tan0.265^\circ = 0.00925\,d$$

or d/108.

{% include figure.html name="cn-sun" caption="Rays from both edges of the Sun cross in the hole. The picture is not drawn to scale." %}

(b) Each point of the hole gives its own picture of the Sun, moved by a little. The picture on the ground is the sum: hole ∗ disc of the Sun. The "answer to one bang" is the picture that one tiny hole makes.

(c) The disc is 8 m/108 = 7.4 centimetres wide. A shape of half a centimetre, convolved with a disc of 7.4: the larger one wins (Step 7). At 10 centimetres the disc has only 0.9 millimetres. Now the hole is the larger one, and one sees the slit.

(d) 10 cm · 108 = 10.8 metres. *A ruler measures the height of a tree top.*

(e) A roof is a sharp step, convolved with the disc. So the step becomes a slope as wide as the disc: 10 m/108 = 9 centimetres.

(f) h itself is now a crescent. So the whole ground is covered with crescents.

**Check.** The light comes at a slant when the Sun is low. Then the spots are ellipses, and d is the length of the slanted ray ✓.

**Answer:** (a) A disc of the width d/108. (b) Hole ∗ disc of the Sun. (c) Disc 7.4 cm against 0.5 cm; close by one sees the slit. (d) 10.8 m. (e) 9 cm. (f) They become crescents.

</details>

**7.** *The shutter that flutters.* In Example 3 the shutter was open for four equal pieces of time without a pause: 1 1 1 1. Ramesh Raskar, Amit Agrawal and Jack Tumblin asked in 2006: why not close it for a moment in between? Take the pattern 1 1 0 1. Let f be the number of swings per piece, and $$z = e^{-2\pi if}$$.

- (a) The number for the pattern 1 1 1 1 is 1 + z + z² + z³. For which f between 0 and ½ is it 0?
- (b) Calculate the size of 1 + z + z³ at f = 0, ¼, ⅓ and ½.
- (c) Prove that 1 + z + z³ is never 0 for an arrow z. *Hint: how long would 1 + z have to be?*
- (d) The smallest size is 0.61, near f = 0.21. How many times as loud can the noise get at most by the division?
- (e) What does the new pattern cost?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The blur is a convolution with the pattern. What can be taken back is decided by the zeros of $$\hat h$$.

(a) 1 + z + z² + z³ = (1 + z)(1 + z²). It is 0 for z = −1, so f = ½, and for z² = −1, so f = ¼.

(b) f = 0: 3. f = ¼: z = −i and z³ = i, so the sum is 1, size 1. f = ⅓: z³ = 1, so 2 + z with z = −½ − 0.866i, and this is 1.5 − 0.866i, with the size 1.73. f = ½: 1 − 1 − 1 = −1, size 1.

(c) If the sum were 0, then 1 + z = −z³ would have the length 1. Two arrows of the length 1 have a sum of the length 1 only if there are 120° between them. So z = −½ ± 0.866i, and then z³ = 1. But 1 + z = ½ ± 0.866i, and this is not −1. So it never happens.

{% include figure.html name="cn-shutter" caption="The size of the factor for both patterns. The plain one falls to 0 twice, the other one never." %}

(d) 1/0.61 = 1.6 times.

(e) Light: three pieces in place of four, a quarter less.

**Check.** The size of the plain pattern at f = 0.24 is $$\left\lvert\frac{\sin4\pi f}{\sin\pi f}\right\rvert$$ = 0.18. There the noise would be 5.5 times as loud, and at 0.25 there is no limit at all ✓.

**Answer:** (a) At ¼ and ½. (b) 3, 1, 1.73, 1. (d) 1.6 times. (e) A quarter of the light.

**Close.** The camera of the three used a longer pattern, about half open and half closed. The photo looks *worse* than an ordinary one: a row of ghosts in place of a smooth smear. But nothing in it has been multiplied by 0. *The best measurement is not the one that looks best. It is the one that can be taken back.*

</details>

**8.** *Is the balloon fast enough?* For the theorem the bang must be a kick. Let the bang of a balloon be a block of 2 milliseconds.

- (a) Then what have you recorded, instead of h?
- (b) Which waves does this bang not contain at all?
- (c) How short would it have to be, so that up to 8,000 hertz at least nine tenths of each wave are there? Use the table of Step 6.
- (d) You know the bang exactly, because you have also recorded it outdoors. Can you repair the recording? Where not?
- (e) Others use a loudspeaker that plays a glide x from the lowest to the highest tone for 10 seconds. They record y = x ∗ h, and convolve y with the glide played backwards. Why does h come out? *Hint: which transform has x played backwards?*
- (f) The bang and the glide are equally loud. In the hall an air conditioner hums. Which of the two methods is better, and by how much?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** What goes in is not a kick, but it is still a convolution. So everything can be calculated.

(a) bang ∗ h.

(b) The transform of the bang is proportional to sinc(0.002 f). It is 0 at 500, 1,000, 1,500 … hertz.

(c) sinc fT = 0.9 at fT = ¼. So T = 0.25/8,000 = 0.03 milliseconds. No balloon can do that.

(d) Divide by the transform of the bang, carefully. It works everywhere except near the multiples of 500 hertz. A real bang is not an exact block, so it has no exact zeros, and this helps.

(e) For a real x, played backwards, the transform is the conjugate of $$\hat x$$ (rule 2 with a = −1). So the result has the transform $$\lvert\hat x\rvert^2\,\hat h$$. If the glide contains all frequencies equally strongly, $$\lvert\hat x\rvert^2$$ is a constant, and h comes out.

(f) The energy counts. The glide lasts 5,000 times as long as the bang and brings 5,000 times the energy. The hum of the hall does not grow with it, because it does not fit the pattern of the glide. That is a gain of 37 decibels.

**Check.** (e) It is the trick of the bat in the last lesson: a long call with much energy, pressed together afterwards into a short one ✓.

**Answer:** (a) bang ∗ h. (b) 500, 1,000, 1,500 … Hz. (c) 0.03 ms. (d) Yes, except near these frequencies. (e) $$\lvert\hat x\rvert^2$$ is constant. (f) The glide, by a factor of 5,000 in energy.

**Close.** In Hagia Sophia the researchers used the balloon and, later on, such glides as well. The balloon has one great advantage: it fits into a pocket.

</details>

**9.** *How many beds?* On each working day 12 people come to a ward for an operation, and on Saturday and Sunday 4 emergencies each. From experience one knows which share is still there: all on the first day, 70 per cent after one night, then 50, 30, 20 and 10 per cent, and after six nights nobody.

- (a) In which sense is the number of occupied beds a convolution?
- (b) How many beds are needed on a Friday? On a Sunday?
- (c) How many are occupied on average? Give two ways.
- (d) The ward has 30 beds. How many are missing on the worst day? The head proposes 19, 10, 10, 11 and 10 operations from Monday to Friday. Is this enough?
- (e) On Fridays it takes longer until somebody goes home, because no doctor signs the papers on Saturday. Which of the two properties of Step 4 is broken?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Each day sends a group that then slowly gets smaller. On each day you count what is left of all groups.

(a) beds = arrivals ∗ share that is still there. The share plays the role of h, and its argument is the age, the number of nights.

(b) *Friday:* today's 12, then 12 · 0.7, 12 · 0.5, 12 · 0.3, 12 · 0.2 from Monday, and 4 · 0.1 from Sunday. Together 12 · 2.7 + 0.4 = 32.8. *Sunday:* 4 · 1.7 + 12 · (0.5 + 0.3 + 0.2 + 0.1) = 6.8 + 13.2 = 20.

(c) *First way:* the areas multiply. The arrivals are 68 a week, so 9.71 a day. The sum of the shares is 2.8 days. Together 27.2. *Second way:* Little's law (lesson 10.12): arrivals per day times mean stay. It is the same sentence.

(d) On Friday 2.8 beds are missing. With the new plan, on Monday: 19 + 4 · 0.7 + 4 · 0.5 + 10 · 0.3 + 11 · 0.2 + 10 · 0.1 = 30.0. The days after it give 29.6, 29.5, 29.9 and 29.9. It is just enough.

{% include figure.html name="cn-ward" caption="Occupied beds from Monday to Sunday with the old and the new plan. The dashed line is what the ward has." %}

(e) The clock. The answer to a patient depends on the day on which this patient comes. So there is not one list h, but one for each weekday, and all numbers above are only an approximation.

**Check.** The seven days of the old plan are 24.0, 27.2, 29.6, 31.2, 32.8, 25.6 and 20.0. Their mean is 27.2 ✓.

**Answer:** (b) 32.8 and 20. (c) 27.2. (d) About 3; yes, just. (e) "It does not look at the clock."

**Close.** The same number of operations, and three beds less. But 30.0 is a mean, and people do not come in means. A ward that is full *on average* has too few beds on about every second day.

</details>

**10.** *A whisper in the storm.* A sensor sends the pattern p = (1, 1, 1, −1, −1, 1, −1): 1 means a push and −1 a pull. A wall sends it back.

- (a) Convolve p with p turned round, (−1, 1, −1, −1, 1, 1, 1). Which 13 numbers come out?
- (b) What comes out for seven equal pushes (1, 1, 1, 1, 1, 1, 1), treated in the same way? Two walls stand so close that their echoes are 2 steps apart. Compare what one sees in both cases.
- (c) In each step the receiver also gets noise with the standard deviation 1, independent each time. How large is the noise after the convolution? How much has been gained?
- (d) Here is what was received: 1, 1, 1, 0, 1, 2, 1, −2, 0, 1, −1, −1. When does the echo begin? Lay p below it in each of the six possible places, multiply and add.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** To look for a pattern is a convolution with the pattern turned round. The two turnings cancel, so p lies on the list the right way round.

(a) −1, 0, −1, 0, −1, 0, 7, 0, −1, 0, −1, 0, −1. *One tall needle, and next to nothing beside it.*

(b) 1, 2, 3, 4, 5, 6, 7, 6, 5, 4, 3, 2, 1, a broad tent. For two walls the needles give … 6, 0, 6 …: two walls, clearly. The two tents run together into one hill with the values 12, 12, 12 at the top. One sees a single wall.

(c) Seven noise values are added, with the signs ±1. By lesson 14.5 the variances add: 7. So the noise is √7 = 2.6, and the echo is 7. The echo has grown by 7 and the noise by 2.6, so √7 = 2.6 times has been gained.

(d) The six sums are 3, 2, −3, 3, 8, 0. The echo begins in the fifth place, so 4 steps after the beginning.

**Check.** The sum of the 13 numbers in (a) must be (sum of p)² = 1² = 1: 7 − 6 = 1 ✓.

{% include figure.html name="cn-whisper" caption="Above, what was received. By eye the beginning looks most like the pattern. Below, the six sums." %}

**Answer:** (a) 7 in the middle, else 0 or −1. (b) A tent; two walls melt into one. (c) √7 = 2.6; a gain of 2.6. (d) 4 steps after the beginning, with the sum 8.

**Close.** Such patterns are called Barker codes. Radar uses them, and the first Wi-Fi had one with eleven steps. The satellites of lesson 12.2 do the same with 1,023 steps, and can be heard although they are far weaker than the noise.

</details>

### Stretch

**11.** *Why it is always the bell.* Take n blocks, each of the height √n and the width 1/√n, so that each has the area 1. Convolve all of them.

- (a) Show that each block has the variance 1/(12n), so that the result has the variance 1/12 for every n.
- (b) What is the transform of the result?
- (c) Use sin x = x − x³/6 + … and find the limit for large n and fixed f.
- (d) Which density has this limit as its transform?
- (e) Where in (c) did you use that the factors are *blocks*? What would you need to know about another density?
- (f) Three blocks of the width 1 have the value ¾ in the middle. What does the bell with the same variance have?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A block of the width w has the variance w²/12 (lesson 14.6). With w² = 1/n this is 1/(12n), and n of them add up to 1/12.

(b) Each block has sinc(f/√n). So the result has $$\bigl(\text{sinc}\tfrac f{\sqrt n}\bigr)^n$$.

(c) sinc x = 1 − π²x²/6 + …, and with x = f/√n this is

$$\Bigl(1-\frac{\pi^2f^2}{6n}+\dots\Bigr)^n \to e^{-\pi^2f^2/6}$$

The next terms have n² below them. After the power n they still have an n below them, and so they vanish.

(d) A bell with the spread σ has $$e^{-2\pi^2\sigma^2f^2}$$. So σ² = 1/12, as it must be.

(e) Only in the numbers 1, 0 and −π²/6 at the beginning of the series. For any other density they are the area, the mean and the variance. So the *shape* is forgotten, and only these three survive. One needs that the variance exists. (Problem 12 of lesson 17.4 shows a density without one, and there no bell appears.)

(f) Variance 3/12, so σ = ½, and the bell has 1/(½√(2π)) = 0.798 in the middle. The difference is 6 per cent of its height.

**Check.** For n = 10 and f = 1 the power is 0.182, and the limit is 0.193. For n = 30 it is 0.190 ✓.

**Answer:** (b) $$\text{sinc}(f/\sqrt n)^n$$. (c) $$e^{-\pi^2f^2/6}$$ (d) The bell with σ² = 1/12. (e) Only area, mean and variance count. (f) 0.798.

**Close.** Lesson 14.10 proved the central limit theorem by exchanging one part of the sum after the other, and used waves only for coins. Now the waves do it for every density with a variance, in three lines. (One step is taken on trust: if the transforms go to that of the bell for every f, then the chances go to those of the bell too. This is a theorem of Paul Lévy.) *A convolution is a product, a product of many numbers near 1 is an exponential, and what is left in the exponent is f².*

</details>

**12.** *The memory of a rock.* In a deep borehole the rock still remembers how warm it was up there long ago. In the ground, warmth obeys the heat equation $$u_t = D\,u_{xx}$$ of lesson 15.10, with D = 10⁻⁶ square metres a second. A year has 3.16 · 10⁷ seconds. (Think of the rock as endless in both directions. The surface makes the calculation longer, but not different.)

- (a) What happens in the time t to one wave of temperature with f swings per metre?
- (b) So the time t acts like a convolution. With which bell? How wide is it?
- (c) First the time $$t_1$$ goes by, then $$t_2$$. What does Step 7 say, and why must it be so?
- (d) How wide is the blur after 100 years?
- (e) Somebody measures the temperature in the borehole today and calculates back to the state 100 years ago. The error of the measurement is as large as 1 per cent of what each wave was 100 years ago. Which waves can be brought back?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Two slopes bring $$(2\pi if)^2 = -4\pi^2f^2$$. So each wave obeys $$\hat u_t = -4\pi^2f^2D\,\hat u$$ and is multiplied by $$e^{-4\pi^2f^2Dt}$$.

(b) A bell with the spread σ has $$e^{-2\pi^2\sigma^2f^2}$$. So σ² = 2Dt: the bell is √(2Dt) wide.

(c) The variances add: $$2Dt_1+2Dt_2 = 2D(t_1+t_2)$$. It must be so, because the rock does not know that somebody has divided the time into two parts.

(d) t = 3.16 · 10⁹ seconds, so √(2 · 3,160) = 79 metres.

(e) Going back, one divides by the number in (a). What has been weakened to less than 1 per cent drowns in the error. So we need $$4\pi^2f^2Dt \le \ln100 = 4.6$$. For the length λ = 1/f of a wave this means

$$\lambda \ge 2\pi\sqrt{\frac{Dt}{4.6}} = 2\pi\sqrt{\frac{3160}{4.6}} = 165$$

metres. Shorter waves are lost.

**Check.** A wave of 80 metres has been divided by $$e^{4\pi^2\cdot3160/6400} = e^{19.5}$$, about 300 million. No thermometer can make up for that ✓.

**Answer:** (a) Factor $$e^{-4\pi^2f^2Dt}$$. (b) Spread √(2Dt). (c) $$2D(t_1+t_2)$$. (d) 79 m. (e) Those longer than about 165 m.

**Close.** So a borehole can tell whether a century was warm, but it says nothing about single years. *Time blurs like a bad lens*, and the past gets the more out of focus the longer ago it is. Nobody can sharpen it beyond this limit.

</details>

**13.** *Taking an echo away.* A recording contains a sound g and one echo: y(t) = g(t) + r g(t − T). You want g.

- (a) What is $$\hat h$$?
- (b) Let r = ½. Write $$1/\hat h$$ as a geometric series. What do you have to do with the recording?
- (c) After how many terms is the rest smaller than 1 per cent? And for r = 0.9?
- (d) What goes wrong for r = 1? Which waves are lost?
- (e) At a concert the second sound comes from a loudspeaker beside the microphone. It is late, and it is twice as strong as the singer: r = 2. The series grows without end. Rescue it. *Hint: which of the two sounds is the echo of the other?*
- (f) What can your method of (e) not do in a live concert?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$1+r\,e^{-2\pi ifT}$$.

(b) With $$q = -\tfrac12e^{-2\pi ifT}$$ this is 1 − q, and

$$\frac1{1-q} = 1+q+q^2+\dots$$

Each q is a delay by T with the factor −½. So

$$\begin{aligned} g(t) = y(t) &- \tfrac12y(t-T) \\[4pt] &+ \tfrac14y(t-2T) - \dots \end{aligned}$$

The first correction removes the echo and makes a smaller error of its own, the second one removes that, and so on.

(c) 0.5ⁿ < 0.01 from n = 7 on. For 0.9 it takes n = 44.

(d) $$\hat h$$ is 0 where the arrow points to −1: at f = 1/(2T), 3/(2T), and so on. These waves meet their own echo upside down. They are not in the recording. In the series all terms have the same size, and it does not converge.

(e) Take the strong sound out in front:

$$\begin{aligned} &1+2\,e^{-2\pi ifT} \\[4pt] &\quad = 2\,e^{-2\pi ifT}\bigl(1+\tfrac12e^{2\pi ifT}\bigr) \end{aligned}$$

Now the bracket has ½ in it, and its series converges. But its arrows turn the other way, and that means *earlier* instead of later:

$$\begin{aligned} g(t) = \tfrac12y(t+T) &- \tfrac14y(t+2T) \\[4pt] &+ \tfrac18y(t+3T) - \dots \end{aligned}$$

(f) It needs the future: y(t + T) has not been heard yet. For a finished recording this is no trouble at all. Live one can only wait, and deliver everything late.

**Check.** (e) for a single kick g at 0: y has 1 at 0 and 2 at T. At t = 0 the formula gives ½ · 2 = 1 ✓. At t = −T it gives ½ · 1 − ¼ · 2 = 0 ✓.

**Answer:** (b) Subtract half of the recording, T later, add a quarter, 2T later, and so on. (c) 7 and 44 terms. (d) The waves at odd multiples of 1/(2T). (e) Series in *earlier* copies. (f) Look into the future.

**Close.** The formula 1/(1 + 2z) has two series, one in powers of z and one in powers of 1/z. One of them converges when $$\lvert z\rvert$$ is small, the other one when it is large. This is a small first look at Stage 18, where the choice between two such series becomes a tool.

</details>

## In a paper

Zongyi Li, Nikola Kovachki, Kamyar Azizzadenesheli, Burigede Liu, Kaushik Bhattacharya, Andrew Stuart and Anima Anandkumar, "Fourier Neural Operator for Parametric Partial Differential Equations", International Conference on Learning Representations, 2021.

**The task.** Whoever wants to know how water will flow solves the equations of Stage 16 on a fine grid, step by step. That is slow, and for each new beginning you have to do it again. The authors want a network that has seen a thousand solutions and then gives the next one at a stroke: whole field in, whole field out.

**The idea.** A linear equation that looks the same everywhere is solved by a convolution. The bell of Problem 12 did this for heat. So let the layers of the network be convolutions. But do not learn the answer h. *Learn its numbers in the waves.* A layer takes the transform of its input, multiplies the slow waves by numbers that have been learned, throws the fast ones away, and goes back. In the paper:

$$\mathcal K v = \mathcal F^{-1}\bigl(R\cdot(\mathcal F v)\bigr)$$

Beside it runs a second path that looks only at one place at a time: multiply by W. Add both, and cut off everything below 0. Then comes the next layer. There are four of them.

{% include figure.html name="cn-layer" caption="One layer of the network. The upper path goes through the waves and mixes the whole region. The lower path stays at its place. Both are added and bent." %}

**Count along.** Do one layer by hand. The input lies on a circle of the length 1:

$$v(x) = 3 + 4\cos2\pi x + 2\cos6\pi x$$

The layer has learned two numbers: R = ½ for the constant part, and R = i/2 for the wave with one swing. (For the arrow in the other direction it is −i/2, because everything is to stay real.) All others are 0. The constant becomes 1.5. The wave 4 cos 2πx consists of two arrows of the length 2, and they become i and −i:

$$i\,e^{2\pi ix} - i\,e^{-2\pi ix} = -2\sin2\pi x$$

The wave with three swings is gone. So 1.5 − 2 sin 2πx comes out. Now the point of the whole thing: *nowhere did we say how many grid points there are.* You can give the input on 64 points or on 256, and the numbers R mean the same. Whoever learns h itself, as a list of values at neighbouring grid points, has another h on each grid.

And the fast waves that have been thrown away? The bend brings them back. 1.5 − 2 sin 2πx, cut off at 0, has two corners, and by lesson 17.1 corners are made of waves of every speed.

**Work it.** How large is the network? For flat pictures the text says: "We set $$k_{\max,j} = 16,\ d_v = 64$$ for the 1-d problem and $$k_{\max,j} = 12,\ d_v = 32$$ for the 2-d problems." So there are 12 waves in each direction and 32 channels, that is, 32 pictures side by side in each layer. And Table 1 says that the network FNO-2D has 414,517 numbers to learn. Do the two fit together?

For each wave, R turns 32 channels into 32 channels. That makes 32 · 32 complex numbers, or twice as many real ones. In the first direction the waves run to the right and to the left, 12 each. In the second direction one half is enough, since the other half is its mirror image. Four layers:

$$4\cdot32^2\cdot(2\cdot12\cdot12)\cdot2 = 2{,}359{,}296$$

That is nearly six times too many. Now try other numbers. With 8 waves and 20 channels it is

$$4\cdot20^2\cdot(2\cdot8\cdot8)\cdot2 = 409{,}600$$

and there are 4,917 left for everything else. Build this rest as one usually does.

| part | numbers |
| --- | --- |
| 12 inputs to 20 channels | 12 · 20 + 20 = 260 |
| four times W | 4 · (20² + 20) = 1,680 |
| four normalisations | 4 · 40 = 160 |
| 20 to 128 | 20 · 128 + 128 = 2,688 |
| 128 to 1 | 128 + 1 = 129 |
| together | 4,917 |

It fits to the last digit. The same with three directions, 8 waves in each and one more input, gives 6,558,537, and this too is the number in the table. *So the table was made with a network that is smaller than the one in the text.* The 12 inputs are ten old pictures and, as the count betrays, two more numbers, surely the coordinates of the place. The text mentions neither these nor the 128. If you had rebuilt the network from the text, you would have got another one.

**What came out.** On Burgers' equation, a model of a wave that gets steeper, the authors compare networks on finer and finer grids. The mean relative errors of Table 3:

| points | FCN | FNO |
| --- | --- | --- |
| 256 | 0.0958 | 0.0149 |
| 1,024 | 0.1877 | 0.0160 |
| 8,192 | 0.3238 | 0.0139 |

FCN is an ordinary convolutional network. On finer grids it gets *worse*. With this lesson you see why. Its h covers a fixed number of grid points, say three. With 256 points this is 1.2 per cent of the length, with 8,192 it is 0.04 per cent. So each layer sees less and less of the wave. The Fourier layer sees the whole circle at once, on every grid.

{% include figure.html name="cn-reach" caption="Three grid points on a coarse grid and on a fine one, and what they let through. On the fine grid the same three points are a much narrower h, and that lets nearly all waves pass unchanged." %}

And it is fast: 0.005 seconds for a flow that takes a classical program 2.2 seconds. The authors needed 30,000 such flows, 2.5 minutes in place of 18 hours. But data and training had cost 12 hours before. So it pays from 12 · 3,600/2.195 = 19,700 flows on. Who has only a hundred questions should ask the classical program.

**Read closely.** Three things.

1. *A way back that does not lead back.* On a grid with s points the paper defines the way there as a sum over all points, and the way back as a sum over all waves. Nothing is divided by s. Try it with the constant function 1. There: the wave 0 gets s. Back: every value is s, and not 1. This is more than a small slip here, for the whole paper is about different grids. With the formulas as printed, a grid that is twice as fine would give an answer that is twice as large. (Programs contain the division, and so the results are not touched.)
2. *Two sentences that do not agree.* About the flow of water through ground, the text says that the method "obtains nearly one order of magnitude lower relative error compared to any benchmarks". An order of magnitude is a factor of ten. But in Table 4 the best rival has 0.0244, 0.0251, 0.0255 and 0.0259, against 0.0108, 0.0109, 0.0109 and 0.0098. That is a factor of 2.3 to 2.6. The introduction says "60% lower", and that is right.
3. *A reason that nobody has tested.* A product of waves is a convolution on a circle: what leaves on the right comes in on the left. But ground water does not flow on a circle. The authors write that their method does not have this limitation, and give the reason: "This is due to the linear transform W". Yet W looks at one place at a time and knows nothing of a rim. The results at the rim are good, so *something* helps. It may be W with the bends, and it may be the coordinates that the text does not mention. To know it, one would have to leave out one after the other.

**Four things for a reader.**

- Rebuild a number that is printed to the last digit. It is a fingerprint of what was really done.
- When a method is said to be independent of the grid, ask which numbers belong to the thing and which to the grid.
- Test pairs of formulas that should undo each other, with the simplest function there is.
- "Faster" has two parts: the price of the preparation, and the price of each question. Divide, and you know from when on it pays.

## In code

Optional. Nothing later depends on it.

`convolve` is Step 1 word for word: each bang sends its copy. `on_circle` does the same by way of the waves. The program shows what happens when the circle is too small, and then takes three means of the week on the bridge.

```python
from cmath import exp
from math import pi


def convolve(g, h):
    """Each bang of g sends its own copy of h. The copies add up."""
    heard = [0.0] * (len(g) + len(h) - 1)
    for k, bang in enumerate(g):
        for age, answer in enumerate(h):
            heard[k + age] += bang * answer
    return heard


def arrows(g, places):
    """The waves of g on a circle with so many places."""
    return [sum(value * exp(-2j * pi * n * k / places)
                for k, value in enumerate(g))
            for n in range(places)]


def back(waves):
    """The way back, from the waves to the values."""
    places = len(waves)
    return [sum(size * exp(2j * pi * n * k / places)
                for n, size in enumerate(waves)).real / places
            for k in range(places)]


def on_circle(g, h, places):
    """Multiply the waves instead of adding up copies."""
    return back([a * b for a, b in zip(arrows(g, places),
                                       arrows(h, places))])


def show(name, values):
    print(f"{name:16}" + " ".join(f"{v + 0.0:6.2f}" for v in values))


if __name__ == "__main__":
    song, hall = [3, 0, 2], [4, 2, 1]
    show("copies", convolve(song, hall))
    show("5 places", on_circle(song, hall, 5))
    show("3 places", on_circle(song, hall, 3))

    week = [4000 + 1500 * exp(2j * pi * day / 7).real for day in range(35)]
    show("Wed to Tue", week[14:21])
    for days in (5, 7, 11):
        smooth = convolve(week, [1 / days] * days)
        middle = days // 2
        show(f"mean of {days}", smooth[14 + middle:21 + middle])
```

It prints:

```text
copies           12.00   6.00  11.00   4.00   2.00
5 places         12.00   6.00  11.00   4.00   2.00
3 places         16.00   8.00  11.00
Wed to Tue      5500.00 4935.23 3666.22 2648.55 2648.55 3666.22 4935.23
mean of 5       4540.58 4337.05 3879.71 3512.95 3512.95 3879.71 4337.05
mean of 7       4000.00 4000.00 4000.00 4000.00 4000.00 4000.00 4000.00
mean of 11      3693.59 3808.96 4068.18 4276.06 4276.06 4068.18 3808.96
```

With 5 places the waves give just what the copies give. With 3 places the last two numbers have fallen onto the first two: 12 + 4 and 6 + 2. And in the last row Wednesday is the lowest day.

**Your turn.** Rebuild the number plate of Example 3 and divide with different care. Then take the shutter that flutters, with the pattern 1 0 0 1 0 0 1 1 1 1 0 1 0 1. It lets in one fifth less light. How weak is its weakest wave, and what does the division do now?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
from random import Random

PLACES = 120
starts = (30, 37, 46, 50, 61, 67, 72, 83, 88)
truth = [float(any(s <= k < s + 2 for s in starts)) for k in range(PLACES)]


def restore(photo, blur, care):
    """Divide by the blur, but gently where the blur is near 0."""
    waves = []
    for y, h in zip(arrows(photo, PLACES), arrows(blur, PLACES)):
        below = abs(h) ** 2 + care ** 2
        waves.append(y * h.conjugate() / below if below > 1e-12 else 0)
    return back(waves)


def report(name, blur, care):
    dice = Random(2)
    photo = [v + dice.gauss(0, 0.03) for v in on_circle(truth, blur, PLACES)]
    found = restore(photo, blur, care)
    error = sum((a - b) ** 2 for a, b in zip(found, truth)) / PLACES
    darkest = sorted(range(PLACES), key=lambda k: -found[k])[:18]
    right = sum(truth[k] for k in darkest)
    weakest = min(abs(h) for h in arrows(blur, PLACES))
    print(f"{name:9} {care:5.2f} {weakest:8.3f} {error ** 0.5:7.2f}"
          f" {right:5.0f} of 18")


plain = [0.1] * 10
flutter = [c / 10 for c in (1, 0, 0, 1, 0, 0, 1, 1, 1, 1, 0, 1, 0, 1)]
print("shutter    care  weakest   error   dark pixels right")
for care in (0, 0.03, 0.1, 0.3):
    report("plain", plain, care)
for care in (0, 0.03, 0.1):
    report("flutter", flutter, care)
```

It prints:

```text
shutter    care  weakest   error   dark pixels right
plain      0.00    0.000    0.45    13 of 18
plain      0.03    0.000    0.30    16 of 18
plain      0.10    0.000    0.21    18 of 18
plain      0.30    0.000    0.27    14 of 18
flutter    0.00    0.121    0.16    18 of 18
flutter    0.03    0.121    0.15    18 of 18
flutter    0.10    0.121    0.15    18 of 18
```

With the plain shutter everything hangs on the right choice of the care. With the fluttering one no wave is weaker than 0.12, the error is smaller, and even the careless division reads the plate. *What has not been multiplied by nothing can be divided.*

</details>
