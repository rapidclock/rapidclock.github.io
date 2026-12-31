---
title: "The Discrete and the Fast Fourier Transform"
description: "A phone on a balcony hears 52 voices at once and has to tell them apart 250,000 times a second. Done in the plain way, that is a billion multiplications a second. The phone does 48 million and gets the same numbers, to the last digit. Here you make the Fourier transform fit a list of values: which waves to ask for, what one number of the answer means in hertz, and what happens to a tone that does not fit. Then you find out where the billion goes, with a clock that has only a few hours and with two people who look in turn. By hand you find the weaker leg of a cyclist, multiply 12 by 34 with waves, and see why a bell founder should not trust a smooth curve. Then come telephone keys, a watch that counts steps, a live concert in a cathedral that is not there, a scanner that folds a knee onto itself, and numbers with a million digits. In the paper, a language model gives up its most expensive part for this transform."
level: Beginner
time: 6 h
math: true
prereqs:
  - /math/fourier-analysis/sampling-and-aliasing/
  - /math/fourier-analysis/the-complex-form/
  - /math/complex-numbers/powers-and-roots/
next:
  - /math/fourier-analysis/mixed-practice/
---

## The problem

Wren sits on the balcony and watches a film on a phone. Between the phone and the router are two walls, a fridge and a wardrobe, and the picture is perfect. Wren wonders how this works, and looks it up.

The router does not send one stream. It is a choir with 52 voices. Each voice sings a note of its own and holds it for 3.2 millionths of a second. How loud it sings and at which angle it begins is the message. After a short pause the next chord comes, 250,000 chords in a second. (This is an older kind of Wi-Fi, which nearly every device still understands. The newer ones have more voices and work in the same way.)

In the air everything adds up. An antenna does not hear 52 voices. It hears one jagged curve. During each chord the phone looks at the curve 64 times and writes 64 complex numbers into a list. Then it has to say what each voice did.

{% include figure.html name="df-air" caption="Above, four of the voices. Below, their sum with 64 looks. The phone gets only the dots." %}

How it is done you know since lesson 17.2: multiply by the wave you are looking for, and take the mean. All others cancel. For one voice this takes 64 multiplications. There are 64 waves that the list can tell apart. (Twelve of them are left empty on purpose, but let us ask for all.) So one chord needs 64 · 64 = 4,096 multiplications, and a second needs

$$4{,}096\cdot250{,}000 \approx 1{,}000{,}000{,}000$$

A billion multiplications a second, just to hear, before a single picture of the film is put together. Wren reads on and finds that the chip gets by with 48 million. And it does not calculate roughly. It gets *the same numbers*.

- A list is not a function. It has 64 values and no more. Which waves should one ask for, and how many of them?
- What does "number 7 of the result is large" mean, in swings per second? And what if there is a tone in the list that falls between number 7 and number 8?
- And how can one leave out twenty multiplications of every twenty-one, without losing anything? What was unnecessary?

The answer to the last question is one of the most used ideas of the last hundred years. Music files, photos, scanners in hospitals, weather forecasts and the search for oil depend on it. It fits into one sentence, which we shall find in Step 6: *two people who look in turn can share the work.*

## Building the idea

### Step 1: The waves that a list can ask for

We have N looks, each 1/F after the one before. So the list covers the time T = N/F.

Which waves should we look for? The last lesson gives one half of the answer. The frequencies f and f + F have the same face in the list. So a stretch of the width F is enough, for example from 0 up to F.

Lesson 17.2 gives the other half. Waves do not disturb each other if the mean is taken over *whole* swings. So take the waves that make a whole number of turns in the time T: none, one, two, and so on. In the stretch from 0 to F these are the numbers

$$k = 0,\ 1,\ 2,\ \dots,\ N-1$$

because N turns in the time T are N/T = F, and with F everything begins again. *So N values allow N waves.* That sounds fair, and we shall see that it is exactly right.

A wave with k turns in N looks goes on by k/N of a turn from one look to the next. At the look number n it has made kn/N turns. We turn the paper back by this much, as always, and add up:

$$X_k = \sum_{n=0}^{N-1} x_n\,e^{-2\pi i\,kn/N} \tag{1}$$

This is the **discrete Fourier transform** (DFT) of the list. "Discrete" means: made of separate pieces. We call the N results *drawers*, because each of them collects one wave. In programs they are called *bins*.

There is no division by N in (1). Many books and nearly all programs do it like that. So the drawer 0 holds the *sum* of all values, and the size of an arrow in the sense of lesson 17.3 is $$c_k = X_k/N$$.

**The clock.** Look at the arrow in (1). Write

$$w = e^{-2\pi i/N}$$

This is an arrow that has gone on by one N-th of a turn, clockwise, like the hand of a clock. So think of a clock with N hours. Then $$w^{kn}$$ is the hand when it has gone on by kn hours. After N hours it stands at the top again. (In our pictures the "top" of the clock lies to the right, where the angle 0 is.)

{% include figure.html name="df-clock" caption="A clock with eight hours. For the wave 3 the hand goes on by three hours at each look. The numbers outside say at which look it stands there." %}

In (1) there are N · N products. But the hand has only N places. *All the N² factors are taken from a supply of N different numbers.* For 64 looks there are 4,096 products and only 64 different factors. Here you can already smell that a lot of work is done twice.

{% include figure.html name="df-grid" caption="All 64 factors for eight looks. Each row is a wave, each column is a look. The row 0 stands still, the row 1 turns slowly, the row 4 jumps to and fro. The rows 1 and 7 turn against each other." %}

### Step 2: Four numbers by hand

An island has 20 thousand visitors in winter, 50 in spring, 90 in summer and 40 in autumn. The clock with four hours has the places 1, −i, −1 and i.

| wave | winter | spring | summer | autumn |
| --- | --- | --- | --- | --- |
| 0 | 1 | 1 | 1 | 1 |
| 1 | 1 | −i | −1 | i |
| 2 | 1 | −1 | 1 | −1 |
| 3 | 1 | i | −1 | −i |

Multiply each row by the visitors and add up:

$$\begin{aligned} X_0 &= 20+50+90+40 = 200 \\[4pt] X_1 &= 20-50i-90+40i \\ &= -70-10i \\[4pt] X_2 &= 20-50+90-40 = 20 \\[4pt] X_3 &= 20+50i-90-40i \\ &= -70+10i \end{aligned}$$

What does it say? Divide by 4.

- $$c_0 = 50$$. The mean of the year.
- $$c_1 = -17.5-2.5i$$, and $$c_3$$ is its mirror image. The two arrows turn against each other and together make a swing of the height 2 · 17.7 = 35.4, once a year. The angle of $$c_1$$ is −171.9 degrees. So the top lies where the arrow has turned by 171.9 degrees, at 1.91 seasons after winter, a little before the middle of the summer.
- $$c_2 = 5$$. A wave with two swings a year: +5, −5, +5, −5. It has no partner, for it lies on the edge of the last lesson. So here one does not double.

Put it together for spring: 50 + 35.4 cos(90° − 171.9°) − 5 = 50 + 5 − 5 = 50 ✓.

{% include figure.html name="df-island" caption="The four numbers of the island, and the waves of which they are made: the mean, one swing a year and two swings a year." %}

### Step 3: Nothing is lost

With integrals and endless sums we had to ask every time whether they exist, and what happens at a jump. Here there is nothing to ask. The way back is

$$x_n = \frac1N\sum_{k=0}^{N-1} X_k\,e^{+2\pi i\,kn/N} \tag{2}$$

and it gives back each value exactly, whatever the list is. The arrows turn the other way, and one divides by N. That is all.

Why does it work? Because of a small fact from lesson 7.6: N arrows that stand evenly round the clock add up to zero. If you go from (1) to (2) for the place n, all the other values of the list come along as well. But each of them is multiplied by a full round of the clock, and vanishes. Only the value at the place n has a hand that stands still. It arrives N times, and that is why one divides by N.

So a list and its drawers are two ways to say the same thing. N numbers here, N numbers there, and a machine that translates in both directions. In the words of lesson 12.13: the rows of the table in Step 2 stand at right angles to each other. The transform is a turn of the coordinate system, and a stretching by √N. That gives a very good test for every calculation:

$$\sum_k\lvert X_k\rvert^2 = N\sum_n\lvert x_n\rvert^2$$

For the island: 40,000 + 5,000 + 400 + 5,000 = 50,400, and 4 · (400 + 2,500 + 8,100 + 1,600) = 50,400 ✓.

### Step 4: From drawers to hertz

The drawer k belongs to a wave with k turns in the time T. So its frequency is

$$f = \frac kT = k\cdot\frac FN$$

The formula does not know anything about hertz. *It only counts turns in the list.* You have to know how long the list lasts, and divide.

And the drawers beyond the middle? The frequency k/T beyond F/2 has another name, by the last lesson: take away F. So the drawer k > N/2 belongs to k − N turns, an arrow that turns backwards. The last drawer, N − 1, is the wave −1.

If all values are real, like temperatures or sound, then forward and backward arrows are mirror images: $$X_{N-k}$$ is the conjugate of $$X_k$$. So the second half tells nothing new, and most programs do not even show it. For N real numbers you get $$X_0$$ and $$X_{N/2}$$, both real, and N/2 − 1 complex numbers in between, that is again N real numbers in all. The books balance.

The phone of Wren has a richer list. At each look it notes two numbers, how strongly the curve goes along with its own cosine and with its own sine, and writes them as one complex number. In such a list forwards and backwards can be told apart. So all 64 drawers are different, and a voice can sing in each of them.

There are two screws to turn, and people mix them up all the time:

| you want | so you must |
| --- | --- |
| drawers that lie closer together | look *longer* (T) |
| to see faster waves | look *more often* (F) |

The distance of the drawers is 1/T, and nothing else goes into it. If you look twice as often for the same time, you get twice as many drawers, but the new ones all lie at the far end. The distance stays the same. This is the price list of lesson 17.5 once more: if you want to tell 440 from 441 hertz, you have to listen for a second.

### Step 5: The tone that does not fit

So far each wave made a whole number of turns. A true tone does not know how long you listen. Take 32 looks and a wave with 3.5 turns.

A list with N places is really a circle. The clock begins again after N hours, and so for the transform the value after the last one is the first one again. (In lesson 17.6 this was the circle on which the tail bites the head.) A wave with 3 turns closes up. A wave with 3.5 turns ends at the bottom and has to begin at the top. There is a *jump*, and since lesson 17.1 you know what a jump costs: waves of every kind, which die away only like 1/n.

{% include figure.html name="df-leak" caption="On the left the lists, with the beginning of the next round in grey. On the right the sizes of the drawers. Three turns fill one drawer. Three and a half turns leak into all of them." %}

This is called **leakage**. The wave leaks out of its drawer. If the wave has m turns, then the size in the drawer k is very nearly

$$\lvert\text{sinc}(k-m)\rvert$$

of its true size. For whole m that is 1 in one drawer and 0 in all others. For m = 3.5 the two neighbours get 0.64 each, and then it falls slowly: 0.21, 0.13, 0.09. (On the list of a real wave its mirror image leaks as well. So the numbers differ a little from this.)

What can one do? Remove the jump. Let the list begin gently and end gently, by multiplying it by a hump:

$$h_n = \frac{1-\cos(2\pi n/N)}2$$

Such a factor is called a **window**, and this one is named after the meteorologist Julius von Hann. At the ends it is 0, in the middle 1. Now the ends meet, whatever wave is inside.

{% include figure.html name="df-window" caption="The same wave with 3.5 turns under a window. The ends meet at zero, and beyond the next drawers almost nothing is left." %}

| drawer | 2 | 3 | 4 | 5 | 6 | 8 |
| --- | --- | --- | --- | --- | --- | --- |
| no window | 0.17 | 0.60 | 0.67 | 0.25 | 0.16 | 0.10 |
| window | 0.17 | 0.85 | 0.85 | 0.17 | 0.02 | 0.00 |

(The window takes away half of the area, so the sizes have been doubled.) The far drawers are clean. But look at a wave with exactly 3 turns: without a window it fills one drawer, and with it three: ½, 1, ½. *The window makes the foot narrow and the head broad.* If you look for a weak tone beside a strong one far away, use a window. If you want to tell two neighbours apart, it costs you.

**And zeros at the end?** One can also append zeros to the list. Then N gets larger, and the drawers lie closer together. But nobody has looked any longer. One only reads the same curve at more places. It gets smooth, and it does not get sharper. Example 3 shows how expensive this mistake can be.

{% include viz.html type="function-plot" family="drawers" caption="Above, a list of 32 looks and, in grey, the beginning of the next round. Below, the drawers. The thin curve is what one would read with drawers at every place." %}

*Try it:* make the number of turns 3 and then 3.5, without a window. Then switch the window on and watch the far drawers disappear. Now add zeros: more and more dots appear, and all lie on the thin curve, which does not move.

### Step 6: Two people who look in turn

Now to the billion. Take a list with eight values. Two people share the looks. One of them, call them Even, takes the looks 0, 2, 4 and 6. The other one, Odd, takes 1, 3, 5 and 7. Each of them looks only half as often. What can they see?

By the last lesson the answer is clear. With half the rate, Even cannot tell the waves k and k + 4 apart. Neither can Odd. So neither of them has to calculate eight drawers. *Four are enough, because the other four would be the same.*

But together they can tell the waves apart. Look at the waves 1 and 5:

{% include figure.html name="df-turns" caption="The waves 1 and 5 on eight looks. At the even places they agree. At the odd places one is exactly the opposite of the other." %}

So the wave 1 and the wave 5 need the same two reports. For one of them the reports are *added*, and for the other one they are *subtracted*. Only one thing has to be put right: Odd begins one look later. In this one look the wave k has gone on by k hours. So the report of Odd has to be turned by $$w^k$$ before it fits.

Let $$E_k$$ be the drawers of the even places and $$O_k$$ the drawers of the odd ones, each a transform of half the length. Then

$$\begin{aligned} X_k &= E_k + w^k\,O_k \\[4pt] X_{k+N/2} &= E_k - w^k\,O_k \end{aligned} \tag{3}$$

*Two results for one multiplication.* Because of the crossing lines in its picture this step is called a **butterfly**.

{% include figure.html name="df-butterfly" caption="One butterfly. The lower number is multiplied by the hand of the clock. Then the sum goes up and the difference goes down." %}

Try it with the island. Even has winter and summer, (20, 90). The transform of two numbers is just their sum and their difference: 110 and −70. Odd has spring and autumn, (50, 40): 90 and 10. For four values w = −i. So

$$\begin{aligned} X_0 &= 110+90 = 200 \\ X_2 &= 110-90 = 20 \\[4pt] X_1 &= -70+(-i)\cdot10 = -70-10i \\ X_3 &= -70-(-i)\cdot10 = -70+10i \end{aligned}$$

The same numbers as in Step 2. And there was not one real multiplication in it, for to multiply by −i one only turns the arrow by a quarter.

What have we saved? Before, N² products. Now two transforms of half the length and N/2 products to put them together:

$$2\cdot\left(\frac N2\right)^2+\frac N2 = \frac{N^2}2+\frac N2$$

About a half. That is nice, but it is not a factor of twenty.

### Step 7: And again

Here comes the thought that makes it great. Even has a list of 32 values and wants its transform. *That is the same task.* So Even goes and finds two helpers who look in turn, and each of them needs only half again. Odd does the same. And the helpers get helpers.

From 64 one comes to 32, 16, 8, 4, 2, 1. That is six halvings. At the end everybody has a list with a single value, and the transform of a single value is the value itself. Nothing is left to do except to put the reports together. In each of the six rounds this takes N/2 = 32 products. So the whole costs

$$\frac N2\,\log_2N$$

and for the phone that is 32 · 6 = 192 instead of 4,096. With 250,000 chords a second: 48 million. There it is, the number that Wren has read.

This is the **fast Fourier transform** (FFT). It is not a new transform, and it is not an approximation. It gives the numbers of (1), and it is only a clever order in which to calculate them.

{% include figure.html name="df-flow" caption="Eight values, three rounds with four butterflies each. On the left the values stand in the order in which they are needed, on the right the drawers come out in their natural order." %}

How much it brings depends on the length:

| N | plain | fast | times |
| --- | --- | --- | --- |
| 64 | 4,096 | 192 | 21 |
| 1,024 | 1,048,576 | 5,120 | 205 |
| 1,048,576 | 1.1 · 10¹² | 1.0 · 10⁷ | 105,000 |

Read the last row like this. *What takes a second would have taken 29 hours.* That is not a faster way to do something. It decides whether it is done at all.

{% include figure.html name="df-work" caption="The number of products for lists of growing length. Both axes go up in factors. The plain way has the slope 2, the fast one hardly more than 1." %}

**In which order do the values go in?** Look at the left side of the picture: 0, 4, 2, 6, 1, 5, 3, 7. First come the even places, then the odd ones, and inside each half again first the even and then the odd ones. There is a pretty rule for it. Write the number of the place in binary with three digits and read it backwards: 1 = 001 becomes 100 = 4, and 3 = 011 becomes 110 = 6. The last binary digit says who takes the value in the *first* sharing, and the first sharing decides about the *half* in which it ends up.

**And if N is not a power of two?** Then one divides by other factors. Twelve months can be shared by three people who look in turn, each with four values. The saving is largest if N has only small factors. For a large prime number this does not work at all, and there are other tricks. In practice one chooses the length oneself.

The method became famous in 1965 through James Cooley and John Tukey, and you will read their paper in the lab of this stage. Later it turned out that Gauss had it already around 1805, when he calculated the paths of small planets from a few observations. He wrote it down in Latin, did not publish it, and nobody noticed.

### Step 8: What the speed buys

In lesson 17.6 we sent a song of three minutes into the cathedral of Hagia Sophia. The song has 8,640,000 values and the hall answers for 528,000 values. Done with the hand, each value of the song sends its own copy of the hall. That makes 4.6 million million products.

But a convolution is a multiplication of waves. The way over the waves goes: transform the song, transform the hall, multiply drawer by drawer, and transform back. The circle needs at least 9,168,000 places, so that the tail does not bite the head. The next power of two is $$2^{24} = 16{,}777{,}216$$. Each of the three transforms costs $$2^{23}\cdot24 \approx 201$$ million products, and the multiplication in between 17 million. Together 621 million.

*That is 7,300 times less.* With a billion products a second the first way takes an hour and a quarter, and the second one 0.6 seconds. (To be fair: the products of the detour are products of complex numbers, and each of them costs four ordinary ones. Then it is about 1,800 times less, and 2.5 seconds. The same holds wherever a problem compares a convolution with its detour.)

This is the true reason why the FFT is everywhere. Few people want to see drawers. But convolutions are everywhere: echoes, blurs, filters, moving averages, sums of random numbers, heat that spreads. Even the multiplication of two long numbers is one, as you will see in Example 2. The detour over the waves makes all of them fast.

{% include figure.html name="df-detour" caption="The direct way is slow. The detour has three steps, and each of them is fast." %}

## Where the formula comes from

**The clock is fair.** Let d be a whole number that is not a multiple of N. Then the N hands $$w^{d\cdot0},w^{d\cdot1},\dots,w^{d(N-1)}$$ form a geometric sequence with the factor $$w^d$$, which is not 1. So by lesson 5.2

$$\sum_{n=0}^{N-1}w^{dn} = \frac{w^{dN}-1}{w^d-1} = \frac{1-1}{w^d-1} = 0$$

because $$w^N = 1$$. If d is a multiple of N, all hands stand at 1, and the sum is N.

**The way back.** Put (1) into (2), with a new letter m for the places in the first sum:

$$\begin{aligned} \frac1N\sum_k X_k\,w^{-kn} &= \frac1N\sum_k\sum_m x_m\,w^{km}\,w^{-kn} \\[8pt] &= \frac1N\sum_m x_m\sum_k w^{k(m-n)} \end{aligned}$$

The two sums may change places, because they are finite. The inner sum is a round of the clock with d = m − n. It is N for m = n. For every other m between 0 and N − 1 the difference is not a multiple of N, and the sum is 0. So only $$x_n$$ is left.

**The energy.** In the same way,

$$\begin{aligned} \sum_k\lvert X_k\rvert^2 &= \sum_k\sum_m\sum_n x_m\,\overline{x_n}\,w^{k(m-n)} \\[6pt] &= N\sum_n\lvert x_n\rvert^2 \end{aligned}$$

**The leak.** Let the list be an arrow with m turns, $$x_n = e^{2\pi imn/N}$$, where m need not be a whole number. Put d = m − k. The drawer k holds a geometric sum again:

$$X_k = \sum_{n=0}^{N-1}e^{2\pi idn/N} = \frac{e^{2\pi id}-1}{e^{2\pi id/N}-1}$$

By lesson 7.7 the size of $$e^{i\alpha}-1$$ is $$2\,\lvert\sin(\alpha/2)\rvert$$. So

$$\frac{\lvert X_k\rvert}N = \left\lvert\frac{\sin\pi d}{N\sin(\pi d/N)}\right\rvert \approx \lvert\text{sinc}\,d\rvert$$

if d is small against N, because then the sine below is nearly its angle.

**The window.** The cosine in the window is half an arrow forwards and half an arrow backwards. An arrow with one turn moves everything by one drawer (the rule "Higher but not faster" of lesson 17.5). So the window changes the drawers like this:

$$X_k \ \to\ \frac{X_k}2-\frac{X_{k-1}+X_{k+1}}4$$

There one sees why it works. Look once more at the fraction for $$X_k$$. From one drawer to the next, d changes by 1. So the upper part $$e^{2\pi id}-1$$ is the same number for all drawers, and only the lower part changes, nearly in proportion to d. The leaks of a tone therefore fall like 1/d, on a smooth curve, and on each side of the tone they all have the same sign. Three neighbours on a smooth curve lie nearly on a straight line, and then the middle one is the mean of the other two. *So the mixture takes away nearly everything and leaves only the bend of the curve.* The bend of 1/d falls like 1/d³. (It is the second derivative, lesson 9.10.) Problem 4 lets you try it with four numbers.

**The sharing.** Let N be even. Sort the sum (1) into even places n = 2m and odd places n = 2m + 1:

$$X_k = \sum_m x_{2m}\,w^{2mk}+\sum_m x_{2m+1}\,w^{(2m+1)k}$$

Two hours on the clock with N hours are one hour on a clock with N/2 hours. So the first sum is the transform of the even values, $$E_k$$, and in the second one we take out the factor $$w^k$$ and find $$O_k$$. That is the first line of (3). For the second line put k + N/2 in place of k. The small clocks have made whole rounds, so $$E_k$$ and $$O_k$$ stay the same. And the factor becomes

$$w^{k+N/2} = w^k\,w^{N/2} = -w^k$$

because N/2 hours are half a round.

**The work.** Let C(N) be the number of products. Then (3) says

$$C(N) = 2\,C\!\left(\tfrac N2\right)+\tfrac N2$$

with C(1) = 0. Divide by N: the number of products for each value, C(N)/N, is by ½ larger than for half the length. Each halving adds ½, and there are $$\log_2N$$ halvings. So $$C(N) = \tfrac N2\log_2N$$.

**The circle.** Let y be the convolution of x and h on the circle, so $$y_n = \sum_m x_m h_{n-m}$$, where n − m is counted on the clock. Then

$$\begin{aligned} Y_k &= \sum_n\sum_m x_m\,h_{n-m}\,w^{kn} \\[6pt] &= \sum_m x_m\,w^{km}\sum_n h_{n-m}\,w^{k(n-m)} \\[6pt] &= X_k\,H_k \end{aligned}$$

In the inner sum n − m goes once round the clock, whatever m is.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Think of a clock with N hours. The drawer k turns the hand by k hours at each look and adds up. To go back, turn the other way and divide by N, because N even arrows cancel. The drawer k means k turns in the whole list: divide by the time. For the fast way think of two people who look in turn. *Each of them confuses k with k + N/2, so half of the drawers are enough. For one wave you add the two reports, for the other one you subtract them.* Then each of them finds two helpers. To test a program, give it a single 1 at the place 0: every drawer must show 1.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The weaker leg

Skye broke the left leg last year and wants to know whether it is as strong as the right one again. There is a sensor in the bottom bracket of the bicycle. It measures how hard both legs together turn the crank, eight times in each turn, in newton metres:

$$10,\ 38,\ 60,\ 38,\ 10,\ 30,\ 44,\ 30$$

The first value belongs to the moment when the right pedal stands at the top. So the right leg pushes at the looks 1 to 3, and the left one at 5 to 7. Skye pedals 90 turns a minute.

**Asked.** What are the eight drawers? What does each of them say about the legs? And how large is the power?

**Plan.** The fast way, by hand. Three rounds: put the values in the order 0, 4, 2, 6, 1, 5, 3, 7. Then make pairs, then fours, then the eight. The clock has eight hours, so $$w = e^{-i\pi/4} = (1-i)/\sqrt2$$, and $$w^2 = -i$$.

**Work.** *Round 1.* The values in their new order are 10, 10, 60, 44, 38, 30, 38, 30. The transform of a pair is sum and difference:

| pair | 10, 10 | 60, 44 | 38, 30 | 38, 30 |
| --- | --- | --- | --- | --- |
| sum | 20 | 104 | 68 | 68 |
| difference | 0 | 16 | 8 | 8 |

*Round 2.* Put the first two pairs together, and the last two. On a clock with four hours the hands are 1 and −i:

$$\begin{aligned} E_0 &= 20+104 = 124 \\ E_2 &= 20-104 = -84 \\ E_1 &= 0+(-i)16 = -16i \\ E_3 &= 0-(-i)16 = 16i \end{aligned}$$

$$\begin{aligned} O_0 &= 68+68 = 136 \\ O_2 &= 68-68 = 0 \\ O_1 &= 8+(-i)8 = 8-8i \\ O_3 &= 8-(-i)8 = 8+8i \end{aligned}$$

*Round 3.* The first pair of drawers is easy: 124 + 136 = 260 and 124 − 136 = −12. For the drawers 2 and 6 nothing is to be done, because $$O_2 = 0$$: both are −84. For the drawers 1 and 5 we need

$$\begin{aligned} w\,O_1 &= \frac{1-i}{\sqrt2}\cdot8(1-i) \\[8pt] &= \frac{8\,(-2i)}{\sqrt2} = -11.31i \end{aligned}$$

and in the same way $$w^3O_3 = -11.31i$$. So

$$\begin{aligned} X_1 &= -16i-11.31i = -27.31i \\ X_5 &= -16i+11.31i = -4.69i \\ X_3 &= 16i-11.31i = 4.69i \\ X_7 &= 16i+11.31i = 27.31i \end{aligned}$$

*In the whole calculation there was one real multiplication: 16 divided by √2.* The plain way would have had 64 products.

*What do they say?* Divide by 8. The drawer 0 gives the mean, 32.5 newton metres. The drawers 1 and 7 together make the wave with one swing for each turn of the crank. From −27.31i one gets +6.83 sin θ, where θ is the angle of the crank. The drawers 2 and 6 give −21 cos 2θ: two humps in each turn, one for each leg. The drawers 3 and 5 give −1.17 sin 3θ, and the drawer 4 gives 1.5 up and down. These are small corrections of the shape.

{% include figure.html name="df-pedal" caption="The eight looks and the waves. The mean and the two humps belong to both legs in the same way. The wave with one swing in each turn is what one leg does more than the other." %}

*And the legs?* Both legs do the same thing, half a turn apart. If they were equally strong, the list would repeat itself after four looks. A wave with an odd number of swings turns upside down after half a turn, so it could not be there. *All odd drawers together are the difference between the legs, and nothing else.* For equal legs they are zero.

So the number to watch in the coming weeks is the drawer 1. It should go to zero. Today its wave has the height 6.8. The right leg does 38 + 60 + 38 = 136 and the left one 104, that is 57 to 43 per cent.

*The power.* It is torque times angular speed, and over a whole turn only the mean counts:

$$32.5\cdot2\pi\cdot\frac{90}{60} = 306\ \text{watts}$$

**Close.** Check two values with the way back. At the look 2, θ is 90 degrees: 32.5 + 6.83 + 21 + 1.17 − 1.5 = 60.0 ✓. At the look 6 it is 270 degrees: 32.5 − 6.83 + 21 − 1.17 − 1.5 = 44.0 ✓. And remember how the first round looked. It made *sums* and *differences* of values that are half a list apart, 38 and 30, 60 and 44. That is right leg plus left leg, and right leg minus left leg. The fast transform found the question of Skye by itself.

### Example 2: Your move. Twelve times thirty-four, with waves

In lesson 17.6 the multiplication of two numbers was a convolution of their digits, if one leaves out the carrying. A convolution is a product of waves. So it must be possible to multiply numbers in the drawers.

**Asked.** Calculate 12 · 34 over the waves.

**Plan.** Write the digits as lists, the ones first. Choose a circle with enough places. Transform both, multiply drawer by drawer, go back, and carry.

- (a) Which two lists? How many places must the circle have at least, and how many do we take?
- (b) Find the drawers of both lists.
- (c) Multiply drawer by drawer, and go back.
- (d) Carry, and read the result.
- (e) What would have come out on a circle with only two places?

<details class="check" markdown="1">
<summary>Part (a): the lists</summary>

The ones first: 12 becomes (2, 1), and 34 becomes (4, 3). Two digits times two digits give 2 + 2 − 1 = 3 columns. So three places are enough. The next power of two is 4, so we take

$$x = (2, 1, 0, 0),\qquad h = (4, 3, 0, 0)$$

**Answer:** (2, 1, 0, 0) and (4, 3, 0, 0), on a circle with four places.

**Close.** The zeros are the room for the tail. To forget them is one of the most frequent mistakes in this whole field.

</details>

<details class="check" markdown="1">
<summary>Part (b): the drawers</summary>

The clock is 1, −i, −1, i.

$$\begin{aligned} X &= (3,\ \ 2-i,\ \ 1,\ \ 2+i) \\ H &= (7,\ \ 4-3i,\ \ 1,\ \ 4+3i) \end{aligned}$$

**Answer:** X = (3, 2 − i, 1, 2 + i) and H = (7, 4 − 3i, 1, 4 + 3i).

**Close.** The drawer 0 is the sum of the digits: 3 and 7. And the drawer 3 is the mirror image of the drawer 1, because the digits are real.

</details>

<details class="check" markdown="1">
<summary>Part (c): there and back</summary>

$$\begin{aligned} Y_0 &= 3\cdot7 = 21 \\ Y_1 &= (2-i)(4-3i) \\ &= 8-6i-4i-3 = 5-10i \\ Y_2 &= 1\cdot1 = 1 \\ Y_3 &= 5+10i \end{aligned}$$

Back: the hands turn the other way, 1, i, −1, −i, and at the end one divides by 4.

$$\begin{aligned} 4y_0 &= 21+(5-10i)+1+(5+10i) \\ &= 32 \\[4pt] 4y_1 &= 21+i(5-10i)-1-i(5+10i) \\ &= 20+10+10 = 40 \\[4pt] 4y_2 &= 21-(5-10i)+1-(5+10i) \\ &= 12 \\[4pt] 4y_3 &= 21-i(5-10i)-1+i(5+10i) \\ &= 20-10-10 = 0 \end{aligned}$$

**Answer:** y = (8, 10, 3, 0).

**Close.** The last place is 0, as it must be, because there are only three columns. That is a free test of the whole calculation.

</details>

<details class="check" markdown="1">
<summary>Part (d): carry</summary>

The list says 8 ones, 10 tens and 3 hundreds: 8 + 100 + 300 = 408.

**Answer:** 408.

**Close.** Check: 12 · 34 = 408 ✓. For two digits this was of course a detour through half the town. But this detour grows like N log N, and the way of school grows like N². For numbers with thousands of digits the detour wins, and every program that calculates π to a trillion digits uses it.

</details>

<details class="check" markdown="1">
<summary>Part (e): too small a circle</summary>

With two places the hundreds have no place of their own and fall onto the ones: (8 + 3, 10) = (11, 10). Carried, that is 11 + 100 = 111.

**Answer:** 111, which is wrong.

**Close.** *How to notice:* the last digit of 12 · 34 must be 8, since 2 · 4 = 8. Whenever a result is wrong only at its *beginning*, look at the length of the circle.

</details>

### Example 3: Off the usual path. The bell and the beautiful curve

No bell is perfectly round. So the same swinging can stand in it in two positions, with two slightly different tones. One hears it as a slow swelling and fading, and bell founders call it warbling. If one knows both tones, one can file away a little metal at the right place, and the warbling stops.

Kai has a bell on the test stand. The phone records it with 2,000 looks a second, but after half a second a lorry drives past, and the rest is useless. "Half a second is a thousand looks," says Kai. "That is plenty."

**Asked.** Which two tones does the bell have?

**The wrong turn.** Kai puts the 1,000 values into a program. The drawers lie 2 hertz apart, and there is a broad hill around 218 and 220. That is too coarse for two tones that lie close together. So Kai appends zeros, until the list has 262,144 places. Now the drawers are 0.008 hertz apart, and a beautiful smooth curve appears, with two clear summits at 218.5 and 221.0. "The curve has thousands of points," says Kai, "so I can read the tones to a hundredth of a hertz. They are 2.5 hertz apart."

{% include figure.html name="df-bell" caption="Above, half a second of the bell with zeros appended: two smooth summits, at the wrong places. Below, two seconds of the bell without any zeros: two clear lines. The vertical marks show the true tones." %}

**What went wrong.** The two true tones are 219.0 and 220.5 hertz, 1.5 hertz apart. Kai listened for half a second. By lesson 17.5 and by Step 5 the picture of each tone is then about 1/T = 2 hertz wide to each side. The two humps lie on top of each other, and they are not only added. They have angles, and in the middle they work against each other. There they dig a valley, and it pushes the summits outwards. *The zeros have only drawn this wrong picture very neatly.* A photo that is out of focus does not get sharper if one prints it on a poster.

**How to notice.** Three ways, and none of them needs the truth.

- *Take another piece.* Strike the bell once more, and this time cut out half a second that begins 0.3 seconds later after the stroke. Now there is only *one* summit, at 219.7. A tone does not depend on when one begins to listen. This picture does.
- *Calculate 1/T first.* With T = 0.5 s each hump is 2 hertz wide to each side. So two humps are clear of each other only if their tones are about 2/T = 4 hertz apart. Kai's 2.5 hertz are far less, whatever the program prints.
- *Use the ear.* Kai counts the swelling with a watch: 15 times in 10 seconds. So the tones are 1.5 hertz apart (lesson 6.11). For this one listens for 10 seconds and not for half a second, and that is why the ear wins.

**The right way.** Wait for a quiet moment and record longer. With two seconds 1/T is 0.5 hertz and 2/T is 1 hertz, less than the 1.5 that the ear has counted. Then the two tones lie three drawers apart. They appear in the drawers 438 and 441, and the frequencies are 438/2 = 219.0 and 441/2 = 220.5 hertz.

**Close.** There are two honest uses for the zeros. They make a power of two out of an awkward length, and they help to find the summit of a *single* tone between two drawers. But they add no knowledge. *What was not listened to cannot be calculated.* (That both tones fall exactly onto a drawer here is good luck. In general one would see small leaks, and take a window.)

## What people get wrong

1. **The number of the drawer is taken for hertz.** "The highest value is number 12, so it is 12 hertz." The drawer 12 has 12 turns *in the whole list*. *How to notice:* change the length of the list. The number of the drawer changes, and k/T does not.
2. **The mean stays in.** A list of air pressures around 1,013 has a giant in the drawer 0, and with a window or with leaks it covers its neighbours. *How to notice:* the largest drawer is always number 0 or 1. Take away the mean first, and if the list climbs, also the straight line.
3. **Zeros are taken for knowledge.** That was the bell. *How to notice:* calculate 1/T by hand before you look at the picture. Two tones that are closer than that cannot be told apart, and up to 2/T their summits may stand in the wrong places. (A *single* tone can be placed more exactly, as in Problem 7.)
4. **A leak is taken for many tones.** One strong tone between two drawers makes a whole mountain range. *How to notice:* the sizes fall evenly to both sides, for a tone in the middle between two drawers like 1, ⅓, ⅕. Make the list a little shorter or put a window on it. True tones stay, leaks change.
5. **The second half is taken for high tones.** In a program with 1,000 real values the drawer 990 is as large as the drawer 10, and somebody sees a tone of nearly F. *How to notice:* the picture is symmetric. For real values look only as far as N/2.
6. **The tail bites the head.** Two lists are multiplied in the drawers without room for the end. *How to notice:* the result is wrong at its beginning. Test it with a single 1 at the *last* place of the list.
7. **The factor N.** One program divides on the way there, another one on the way back, a third one by √N on both ways. *How to notice:* transform a list of ones. If the drawer 0 says N, nothing was divided. Before you compare sizes, find out who divides. And for a real wave the height is 2$$\lvert X\rvert$$/N, not $$\lvert X\rvert$$/N.

## Your turn

Thirteen problems. The first five train the hand, the next five take you out into the world, and the last three ask for more.

### Warm-up

**1.** *Four values.* Find the four drawers of each list.

- (a) (5, 2, 1, 2)
- (b) (1, −1, 1, −1)
- (c) (0, 0, 1, 0)
- (d) (0, 1, 0, −1)
- (e) One of the four lists fills all drawers equally. Which one, and why must it be so? Why are all drawers of (a) real?

<details class="check" markdown="1">
<summary>Solution</summary>

The clock is 1, −i, −1, i.

(a) The sum is 10. $$X_1 = 5-2i-1+2i = 4$$, $$X_2 = 5-2+1-2 = 2$$ and $$X_3 = 4$$.

(b) 0, 0, 4, 0. The list *is* the wave 2.

(c) Only the look 2 counts: 1, −1, 1, −1.

(d) $$X_0 = 0$$, $$X_1 = -i-i = -2i$$, $$X_2 = -1+1 = 0$$, $$X_3 = 2i$$.

(e) List (c). A single bang has no favourite wave, it contains all of them with the same size (lesson 17.4). Its place shows only in the angles. The list (a) is its own mirror image if one goes round the circle in the other direction from the place 0. So for each arrow there is its mirror image, and the imaginary parts cancel.

**Check.** The energy in (a): 100 + 16 + 4 + 16 = 136 and 4 · (25 + 4 + 1 + 4) = 136 ✓.

**Answer:** (a) (10, 4, 2, 4). (b) (0, 0, 4, 0). (c) (1, −1, 1, −1). (d) (0, −2i, 0, 2i). (e) The single 1 in (c); (a) is symmetric.

</details>

**2.** *Which drawer?* A sound has 44,100 values a second. A program takes 4,096 of them.

- (a) How long is this piece, and how far apart are the drawers?
- (b) In which drawer do you look for the note A with 440 hertz?
- (c) The drawer 4,055 is full as well. Of what?
- (d) You want to tell 440 from 441 hertz. How many values do you need at least? Which power of two do you take?
- (e) How many products does this larger transform cost?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 4,096/44,100 = 0.0929 seconds. The drawers are 44,100/4,096 = 10.77 hertz apart.

(b) In the time of the piece the note makes 440 · 4,096/44,100 = 40.87 turns. So it stands nearly in the drawer 41, with a leak into the drawer 40.

(c) 4,055 − 4,096 = −41. It is the arrow that turns backwards, the mirror image of the drawer 41. There is nothing new in it.

(d) T must be at least 1 second, so 44,100 values. The next power of two is $$2^{16} = 65{,}536$$, which lasts 1.49 seconds.

(e) 32,768 · 16 = 524,288.

**Check.** (b) The drawer 41 stands for 41 · 44,100/4,096 = 441.4 hertz ✓.

**Answer:** (a) 0.093 s and 10.77 Hz. (b) 41. (c) The mirror image of the same tone. (d) 44,100; 65,536. (e) 524,288.

</details>

**3.** *Counting work.*

- (a) How many products does a list of 256 values need, plain and fast?
- (b) A phone needs 8 milliseconds for the FFT of $$2^{20}$$ values. How long does it take for $$2^{23}$$?
- (c) How long would the plain way take for $$2^{23}$$ values, if each product takes as long as in (b)?
- (d) You need only a few drawers of a list of 1,024 values. Up to how many of them do single sums with (1) cost no more than the FFT?
- (e) Twice as many values, twice as much work? What is the true factor at N = 1,024?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 256² = 65,536, and 128 · 8 = 1,024. That is 64 times less.

(b) The work goes from $$2^{19}\cdot20$$ to $$2^{22}\cdot23$$, so by the factor 8 · 23/20 = 9.2. It takes 74 milliseconds.

(c) The quotient of the two ways is $$N^2 : \tfrac N2\log_2N = 2N/\log_2N = 2^{24}/23 = 729{,}000$$. And 729,000 times 73.6 milliseconds are 53,700 seconds, almost 15 hours.

(d) A single drawer costs 1,024 products, and the whole FFT costs 512 · 10 = 5,120. So up to five. In general up to ½ log₂ N of them.

(e) 1,024 · 11 against 512 · 10: the factor is 2.2.

**Check.** (d) 5 · 1,024 = 5,120 ✓.

**Answer:** (a) 65,536 and 1,024. (b) 74 ms. (c) About 15 hours. (d) Five. (e) 2.2.

</details>

**4.** *New lists without new sums.* The list (1, 2, 3, 4) has the drawers (10, −2 + 2i, −2, −2 − 2i). Find the drawers of the following lists by thinking, not by adding.

- (a) (4, 1, 2, 3)
- (b) (1, 4, 3, 2)
- (c) (1, 2, 3, 4, 1, 2, 3, 4)
- (d) (1, 0, 2, 0, 3, 0, 4, 0)
- (e) Put the window (0, ½, 1, ½) on the list. Use the rule from "Where the formula comes from", and check it with the list itself.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Everything comes one look later. So the drawer k is turned by $$w^k$$, that is by 1, −i, −1, i: (10, 2 + 2i, 2, 2 − 2i).

(b) The list runs the other way round the circle. So all arrows are reflected: (10, −2 − 2i, −2, −2 + 2i).

(c) The list repeats itself after half its length. Waves with an odd number of turns do not fit, and the others are counted twice: (20, 0, −4 + 4i, 0, −4, 0, −4 − 4i, 0).

(d) Only the even places are filled. This is the report of Even, for eight waves. It repeats itself: (10, −2 + 2i, −2, −2 − 2i, 10, −2 + 2i, −2, −2 − 2i).

(e) Half of the drawer minus a quarter of the two neighbours:

$$\begin{aligned} 0{:}\quad & 5-\tfrac14(-4) = 6 \\ 1{:}\quad & -1+i-\tfrac14(8) = -3+i \\ 2{:}\quad & -1-\tfrac14(-4) = 0 \\ 3{:}\quad & -1-i-\tfrac14(8) = -3-i \end{aligned}$$

**Check.** (e) The list with the window is (0, 1, 3, 2). Its sum is 6 ✓, and $$X_1 = -i-3+2i = -3+i$$ ✓.

**Answer:** (a) (10, 2 + 2i, 2, 2 − 2i). (b) (10, −2 − 2i, −2, −2 + 2i). (c) (20, 0, −4 + 4i, 0, −4, 0, −4 − 4i, 0). (d) The four drawers, twice. (e) (6, −3 + i, 0, −3 − i).

</details>

**5.** *Read it backwards.* A fast transform with 16 values.

- (a) In which order do the values go in?
- (b) At which position does the value number 11 go in? (Count from 0.)
- (c) Which values stay where they are? How many pairs have to change places?
- (d) Why can one sort the list by exchanging pairs, without a second list?
- (e) How many values stay where they are if N = 1,024?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) First the even places, sorted in the same way as a list of eight, then the odd ones: 0, 8, 4, 12, 2, 10, 6, 14, 1, 9, 5, 13, 3, 11, 7, 15.

(b) 11 is 1011 in binary. Backwards it is 1101 = 13.

(c) The numbers that read the same in both directions: 0000, 0110, 1001 and 1111, so 0, 6, 9 and 15. The other twelve form six pairs.

(d) If one reads a number backwards twice, one gets the old number. So if 11 goes to 13, then 13 goes to 11. The two just change places.

(e) Of ten digits one can choose the first five freely, and the last five are then fixed. That gives $$2^5 = 32$$.

**Check.** In the list of (a), number 13, counted from 0, is 11 ✓.

**Answer:** (a) 0, 8, 4, 12, 2, 10, 6, 14, 1, 9, 5, 13, 3, 11, 7, 15. (b) 13. (c) 0, 6, 9, 15; six pairs. (d) Reading backwards twice changes nothing. (e) 32.

</details>

### In the wild

**6.** *The keys of a telephone.* Each key sounds with two tones at once, one for its row and one for its column. "Press 1 for the opening hours", says a voice, and at the other end a small program has to hear which key it was. It looks 8,000 times a second, takes 205 values and calculates single drawers.

{% include figure.html name="df-keys" caption="The keys and their tones in hertz. Each key sounds with the tone of its row and the tone of its column." %}

- (a) How long does the program listen? How far apart are the drawers?
- (b) Between which drawers do the seven tones fall? Which one fits worst, and how much of it is left in the nearest drawer?
- (c) Somebody finds 205 ugly and takes 200. What happens?
- (d) The sizes in the drawers 18, 20, 22, 24 are 0.15, 0.87, 0.09, 0.04, and in the drawers 31, 34, 38 they are 0.04, 0.89, 0.07. Which key was it?
- (e) Seven single sums need 7 · 205 = 1,435 products. An FFT of 256 values needs 1,024. Why does one use the single sums all the same?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** This is the detector of lesson 6.8, Problem 8, with both a sine and a cosine. A tone that does not make a whole number of turns leaks. So the length of the list has to suit the tones.

(a) 205/8,000 = 25.6 milliseconds, and 8,000/205 = 39.0 hertz.

(b) Multiply each tone by 205/8,000:

| tone | turns | drawer | off by |
| --- | --- | --- | --- |
| 697 | 17.86 | 18 | 0.14 |
| 770 | 19.73 | 20 | 0.27 |
| 852 | 21.83 | 22 | 0.17 |
| 941 | 24.11 | 24 | 0.11 |
| 1,209 | 30.98 | 31 | 0.02 |
| 1,336 | 34.24 | 34 | 0.24 |
| 1,477 | 37.85 | 38 | 0.15 |

The worst one is 770, and sinc(0.27) = 0.885 of it are left.

(c) Then 941 makes 23.53 turns. It falls almost in the middle between two drawers, and sinc(0.475) = 0.67 are left, with nearly as much in the wrong drawer beside it. With 697 it is similar (17.43). Between 200 and 211 there is no length that suits the seven tones better than 205.

(d) Row 20 is 770 hertz, column 34 is 1,336 hertz. The key is 5. The small numbers in the other drawers are leaks.

(e) An FFT needs the whole list before it can begin. A single sum takes each value as it comes, works it in and forgets it. And the FFT wants 256 values, where the tones fit worse. There is a way to calculate a single drawer with only one real multiplication for each value. It was found by Gerald Goertzel in 1958, and it was cheap enough for the smallest processors.

**Check.** (b) The rows are at least 73 hertz apart, almost two drawers. So a neighbour's tone hardly disturbs ✓.

**Answer:** (a) 25.6 ms and 39 Hz. (b) See the table; 770 Hz, 0.885 are left. (c) 697 and 941 fall between the drawers, and only two thirds are left. (d) The key 5. (e) No waiting, no storing, and a length that suits the tones.

</details>

**7.** *How fast do you walk?* Billie's watch measures 50 times a second how strongly the arm is shaken. It wants to show the steps in a minute.

- (a) The program takes 128 values. How far apart are the drawers, in steps a minute? Is that good enough?
- (b) It takes 512 values. What is better now, and what is worse?
- (c) Back to 128 values. Suppose that a pure wave makes k + d turns, with d between 0 and 1. Show that the two drawers k and k + 1 have sizes in the ratio (1 − d) : d.
- (d) The drawer 4 shows 0.167 and the drawer 5 shows 0.957. How fast does Billie walk?
- (e) On another day Billie walks as fast as before, but the strongest line stands at 57 a minute. What has the watch seen, and what should its program do?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** T is short, so the drawers are broad. But there is only *one* tone, and the leak tells where it lies.

(a) T = 128/50 = 2.56 seconds. The drawers are 0.39 hertz apart, that is 23.4 steps a minute. The watch could show 94, 117 or 141, and nothing in between. Useless.

(b) T = 10.24 seconds, and the drawers are 5.9 steps apart. But if Billie begins to run, the watch notices it only after ten seconds.

(c) The sizes are

$$\begin{aligned} \text{sinc}\,d &= \frac{\sin\pi d}{\pi d} \\[8pt] \text{sinc}(1-d) &= \frac{\sin\pi(1-d)}{\pi(1-d)} \end{aligned}$$

The two sines are equal. So the sizes are as 1/d to 1/(1 − d), and that is (1 − d) : d.

(d) d = 0.957/(0.167 + 0.957) = 0.851. So 4.851 turns in 2.56 seconds, 1.895 in a second, and 113.7 steps a minute. (The true value was 114. The small error comes from the mirror image, which leaks as well.)

(e) The arm swings to and fro once in *two* steps. If the arm swings strongly, its wave wins over the shaking of the feet. The program should look whether there is a line at twice the frequency as well, and it should know that nobody walks with 57 steps a minute for long.

**Check.** (c) For d = ½ both are equal ✓, and for d = 0 all stands in the drawer k ✓.

**Answer:** (a) 23.4 steps, no. (b) 5.9 steps, but ten seconds late. (c) The sines are equal. (d) About 114 steps a minute. (e) The swing of the arm, half as fast as the steps.

</details>

**8.** *Live in the cathedral.* At a festival a choir sings on a meadow, and the audience is to hear it as if it stood in Hagia Sophia. The answer of the hall has 528,000 values, at 48,000 a second. In Step 8 we needed the whole song for this. Now it has to happen while they sing.

- (a) Cut the song into pieces, send each piece through the hall and add up the results at the right places. Why is that allowed? How many places must the circle have if a piece has L values?
- (b) Take a circle with $$2^{20}$$ = 1,048,576 places. How long may a piece be? How many pieces has the song with its 8,640,000 values, and how many products does it cost? (The drawers of the hall are needed only once.)
- (c) By how much does the hall come too late with (b)?
- (d) Now cut the hall into pieces as well, 1,100 of them with 480 values each, and the song also into pieces of 480 values. The circle gets 1,024 places. How many products a second?
- (e) Compare (d) with the direct way. Why is one transform back enough for each new piece, although 1,100 products of drawers have to be added?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A convolution of something endless with something long. It adds, so it may be cut.

(a) Because a convolution adds: the hall answers to a sum with the sum of the answers. A piece with L values has an answer with L + 528,000 − 1 values, and so many places the circle needs.

(b) L = 1,048,576 − 527,999 = 520,577. The song has 16.6 pieces, so 17. A transform costs 524,288 · 20 = 10.5 million, and each piece needs two of them and 1.05 million products of drawers, together 22.0 million. With the hall that is 17 · 22.02 + 10.49 = 385 million. That is even less than the 621 million of Step 8.

(c) A piece must be complete before one can transform it. That takes 520,577/48,000 = 10.8 seconds. The choir would sing for ten seconds before the audience hears the first echo.

(d) A new piece comes every 10 milliseconds. It costs one transform, 512 · 10 = 5,120, then 1,100 · 1,024 products of drawers with the last 1,100 pieces of the song, and one transform back. Together 1,136,640. A hundred times a second makes 114 million.

(e) Directly it would be 48,000 · 528,000 = 25,300 million a second, 220 times as many. One way back is enough, because the transform adds as well. One adds the 1,100 products *in the drawers* and then goes back once.

**Check.** (d) 480 + 480 − 1 = 959 places are needed, and 1,024 are there ✓.

**Answer:** (a) It adds; L + 527,999. (b) 520,577 values, 17 pieces, 385 million. (c) 10.8 s. (d) 114 million a second. (e) 220 times fewer; the sum is made in the drawers.

</details>

**9.** *The folded knee.* A scanner in a hospital does not take a picture. It measures the *drawers* of the picture, line by line, and a computer goes back. The picture has 256 by 256 points. For a picture one transforms each row and then each column.

- (a) How many products does the way back cost, fast and plain? (Plain means: each point from all 65,536 drawers.)
- (b) The knee must be kept still for four minutes. To halve the time, somebody measures only the even lines and puts zeros into the others. Show what comes back from a list of N values if all odd drawers are set to zero.
- (c) What does one see in the picture?
- (d) There are two receiver coils around the knee. The computer has already doubled all values, to make up for the half in (b). At a certain point the first one shows 5.1 and the second one 3.9. From the place of the coils one knows: the first one hears the true point p with the weight 0.9 and the point q, half a picture away, with 0.2. The second one hears them with 0.3 and 0.8. Find p and q.
- (e) An electric spark spoils one single drawer. What does it do to the picture?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Leaving out every second drawer is looking too rarely, only that the looks are now in the waves. So the *picture* folds.

(a) Fast: 512 transforms with 128 · 8 = 1,024 products each, together 524,288. Plain: 65,536² = 4.3 thousand million, 8,192 times as many.

(b) Going back with all drawers gives $$x_n$$ again. If one multiplies the drawer k by $$(-1)^k$$, one gets the list moved by half its length, $$x_{n+N/2}$$. The mean of the two keeps the even drawers and removes the odd ones. So

$$\frac{x_n+x_{n+N/2}}2$$

comes back.

(c) Two knees, one over the other, moved by half a picture, and each half as bright.

{% include figure.html name="df-knee" caption="On the left the picture. On the right the picture from every second line: the lower half lies on the upper one, and the upper one on the lower." %}

(d) Two equations, 0.9p + 0.2q = 5.1 and 0.3p + 0.8q = 3.9. The determinant is 0.72 − 0.06 = 0.66, and

$$\begin{aligned} p &= \frac{0.8\cdot5.1-0.2\cdot3.9}{0.66} = 5 \\[6pt] q &= \frac{0.9\cdot3.9-0.3\cdot5.1}{0.66} = 3 \end{aligned}$$

*So with two coils one can unfold the picture again.* This is how modern scanners get faster.

(e) A single drawer is one single wave. So fine stripes lie over the whole picture, everywhere equally strong. If the drawer is wrong by 1,000, then the stripes have the height 1,000/65,536 = 0.015.

**Check.** (d) 0.9 · 5 + 0.2 · 3 = 5.1 ✓ and 0.3 · 5 + 0.8 · 3 = 3.9 ✓.

**Answer:** (a) 524,288 against 4.3 · 10⁹. (b) The mean of the list and the list moved by half. (c) Two knees, one over the other. (d) p = 5, q = 3. (e) Stripes over the whole picture.

</details>

**10.** *The echo on the balcony.* Back to Wren. The 52 voices of the router come straight to the phone, and a second time from the wall of the house on the other side of the street. This echo is half as strong and comes 0.4 microseconds later. The phone looks 20 million times a second.

- (a) How much longer is the way of the echo? How many looks later does it come? How far apart are the voices in hertz?
- (b) Each chord is sent for 4 microseconds, although the phone uses only 3.2. In the first 0.8 microseconds the router sends the *last* 16 values of the chord. Why? What does the phone then have in its list?
- (c) By which number has the echo multiplied the voice k? How loud do the voices 0, 4 and 8 arrive?
- (d) What must the phone do to undo the echo? What happens if the echo is as strong as the straight way?
- (e) Up to which detour does the trick work, and what does it cost?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** An echo is a convolution. The drawers multiply only if it is a convolution *on the circle*. So the router takes care that it is one.

(a) 0.4 microseconds of light are 120 metres. That is 8 looks. The voices are 1/3.2 microseconds apart, 312,500 hertz.

(b) Without this, the echo of the chord *before* would fall into the beginning of the new one. With it, the first 0.8 microseconds are a waste bin into which this echo falls. The phone waits until it has passed. Then it finds in its list each value and half of the value that came 8 looks before. For the first eight places these are values from the end of the *same* chord. So on the circle

$$y_n = x_n+\tfrac12x_{n-8}$$

*The tail bites the head, this time on purpose.*

(c) By the rule for "later",

$$H_k = 1+\tfrac12e^{-2\pi i\,8k/64} = 1+\tfrac12e^{-\pi ik/4}$$

For k = 0 and k = 8 this is 1.5, and for k = 4 it is 0.5. So some voices are louder and others weaker than without the echo.

(d) Divide each drawer by its own $$H_k$$. The router sends a known chord at the beginning, so that the phone can measure these numbers. If the echo has the full strength, then $$H_4 = 0$$, and the voice 4 is gone. No division brings it back. Therefore the message is spread over many voices, with some surplus, as in the code of Hamming in the lab of Stage 5.

(e) Up to 0.8 microseconds, that is 240 metres. The price is a fifth of the time.

**Check.** (c) The mean of $$H_k$$ over all k is 1 ✓, for it is the value of the echo list at the place 0.

**Answer:** (a) 120 m, 8 looks, 312.5 kHz. (b) So that the echo becomes a convolution on the circle. (c) 1.5, 0.5 and 1.5. (d) Divide; for a full echo some voices are lost. (e) 240 m, for a fifth of the time.

</details>

### Stretch

**11.** *The other way to share.* In Example 1 the first round made "right plus left" and "right minus left". One can build the whole method on this.

- (a) Show that the *even* drawers of a list are the transform of the sums $$s_n = x_n+x_{n+N/2}$$, a list of half the length.
- (b) Show that the *odd* drawers are the transform of $$d_nw^n$$ with the differences $$d_n = x_n-x_{n+N/2}$$.
- (c) Use it on the list of Skye. Find $$X_2$$ from the sums and $$X_1$$ from the differences.
- (d) What do (a) and (b) say about a list that repeats itself after half its length? And about a list that turns upside down?
- (e) How many products does this way cost? In what does it differ from the way of Step 6?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) In (1) take the terms n and n + N/2 together. For the wave k the hand at n + N/2 is $$w^{kn}w^{kN/2} = (-1)^kw^{kn}$$. So

$$X_k = \sum_{n=0}^{N/2-1}\left(x_n+(-1)^kx_{n+N/2}\right)w^{kn}$$

For k = 2m the bracket is $$s_n$$, and $$w^{2mn}$$ is the hand of the clock with N/2 hours. That is the transform of $$s_n$$.

(b) For k = 2m + 1 the bracket is $$d_n$$, and $$w^{(2m+1)n} = w^n\cdot w^{2mn}$$. So it is the transform of $$d_nw^n$$.

(c) The sums are 20, 68, 104, 68, and the differences are 0, 8, 16, 8. Then $$X_2 = 20-68i-104+68i = -84$$ ✓. And

$$\begin{aligned} X_1 &= 0+8\cdot\frac{1-i}{\sqrt2}+16(-i)+8\cdot\frac{-1-i}{\sqrt2} \\[6pt] &= -\frac{16i}{\sqrt2}-16i = -27.3i \end{aligned}$$

(d) If it repeats itself, then all $$d_n = 0$$, and all odd drawers are empty. If it turns upside down, then all $$s_n = 0$$, and all even drawers are empty. That is what a shape forbids, from lesson 17.1.

(e) N/2 products and two transforms of half the length, so again $$\tfrac N2\log_2N$$. In Step 6 the *values* are sorted into even and odd ones and the drawers into halves. Here the values are cut into halves and the *drawers* are sorted. So here the drawers come out in the backward order.

**Check.** (c) $$X_0$$ is the sum of the sums, 260 ✓.

**Answer:** (a), (b) Take the terms n and n + N/2 together. (c) −84 and −27.3i. (d) Only even drawers; only odd drawers. (e) The same number; the drawers come out in backward order.

</details>

**12.** *A million digits.* Two numbers with a million digits each are to be multiplied.

- (a) How long does the way of school take, digit by digit, with a billion products a second?
- (b) Take groups of 4 digits, so that each number is a list of 250,000 values up to 9,999. How large must the circle be, and how many products does the way over the waves cost?
- (c) The columns of the result are whole numbers. How large can one get? A computer calculates with about 16 digits. Is that enough?
- (d) Why not take groups of 6 digits, which would make the lists shorter?
- (e) How can one check the result quickly?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$10^6\cdot10^6 = 10^{12}$$ products, so 1,000 seconds, almost 17 minutes.

(b) The result has 499,999 columns, so $$2^{19} = 524{,}288$$ places. Three transforms with $$2^{18}\cdot19$$ products each and one product for each drawer: 15.5 million. That is 0.015 seconds.

(c) Up to 250,000 · 9,999² = $$2.5\cdot10^{13}$$, a number with 14 digits. Two digits are left for the errors of rounding. In an attempt with random digits the largest error was 0.004. *A whole number can be found safely as long as the error is far below ½.* Then one rounds, and the result is exact.

(d) Then a column could reach 166,667 times $$10^{12}$$, that is $$1.7\cdot10^{17}$$. It has 18 digits, and the computer keeps only 16. The last digits of the columns are lost, and the result is nonsense. With 5 digits the same attempt had errors of 0.28. That went well, and it was luck.

(e) With remainders. Divide both numbers by 9, or better by some large prime number, and keep only the remainders. Multiply the two remainders, and take the remainder again. The long product must give the same. An error that happens by accident is almost never a multiple of the large prime. So it is caught.

**Check.** (b) 3 · 262,144 · 19 = 14.9 million, and 0.5 million for the drawers ✓.

**Answer:** (a) 17 minutes. (b) 524,288 places, 15.5 million products. (c) $$2.5\cdot10^{13}$$; yes, with two digits in reserve. (d) The columns would need 18 digits. (e) Compare remainders.

</details>

**13.** *Twice, and four times.* Call the transform F. It makes a list out of a list, so one can use it again.

- (a) Show that F, done twice, gives $$N\,x_{-n}$$: the old list in the mirror, N times as large.
- (b) What does F do if it is used four times? So which numbers λ are possible in F x = λx for a list with N values?
- (c) Show that (1, 0, 1, 0) and (1, −1, −1, −1) are such lists for N = 4. Which λ do they have?
- (d) Find a list with four values for λ = −2i.
- (e) A comb with 16 places has a 1 at the places 0, 4, 8 and 12. What is its transform? What does this remind you of?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The second transform is

$$\sum_k X_k\,w^{kn}$$

The way back (2) is the same sum with $$w^{-kn}$$, divided by N. So the second transform gives N times the value at the place −n, that is at N − n on the circle.

(b) The mirror of the mirror is the old list. So four times F is N² times the list. If F x = λx, then $$\lambda^4 = N^2$$, and λ is one of √N, −√N, i√N and −i√N. (No other number is possible. But not each of the four must occur: for N = 4 there is no list with 2i.)

(c) (1, 0, 1, 0) has the drawers (2, 0, 2, 0): λ = 2. And (1, −1, −1, −1) has the sum −2. $$X_1 = 1+i+1-i = 2$$, $$X_2 = 1+1-1+1 = 2$$ and $$X_3 = 2$$. That is −2 times the list: λ = −2.

(d) From Problem 1: (0, 1, 0, −1) has the drawers (0, −2i, 0, 2i), and that is −2i times the list.

(e) The four hands stand at 4k, 8k and 12k hours of a clock with 16. If k is a multiple of 4, all stand at the top, and the sum is 4. Otherwise they cancel. So the transform of the comb is 4 times the same comb. This is Poisson's sum from lesson 17.4: *a row of kicks has a row of lines as its picture*, and it is the reason for the copies in lesson 17.7.

**Check.** (b) for (c): 2⁴ = 16 = 4² and (−2)⁴ = 16 ✓.

**Answer:** (a) The factor N comes from (2), the mirror from the sign. (b) N² times the list; ±√N and ±i√N. (c) 2 and −2. (d) (0, 1, 0, −1). (e) Four times the same comb.

</details>

## In a paper

James Lee-Thorp, Joshua Ainslie, Ilya Eckstein and Santiago Ontañón, "FNet: Mixing Tokens with Fourier Transforms", Proceedings of the 2022 Conference of the North American Chapter of the Association for Computational Linguistics, 2022, arXiv 2105.03824.

**The task.** A language model reads a text as a list of n pieces of words, *tokens*. Each token is a column of $$d_h$$ numbers. To understand a sentence, the columns have to learn from each other: "it" must find out what it stands for. In the usual model, called BERT, this is done by **attention**. Each token looks at each other token and decides how much it takes from there. That is n² looks in every layer, and for long texts this is what makes the models slow. Is all this looking necessary? Or is it enough if the tokens are *mixed*, somehow?

**The idea.** The authors take the attention out and put this in its place:

$$y = \text{Re}\,\bigl(\mathcal F_\text{seq}(\mathcal F_\text{h}(x))\bigr)$$

One transform goes along the text, the other one along the column, and only the real part is kept. There is nothing to learn in it. In each layer every number of the text comes into every result, with a hand of the clock as its weight. The rest of the model, two large tables for each token, is as before.

**Count along.** Table 1 of the paper gives the number of products for the mixing in one layer. Put in the usual sizes, n = 512 and $$d_h = 768$$:

| mixing | formula | products |
| --- | --- | --- |
| attention | $$2n^2d_h+4nd_h^2$$ | 1,611 million |
| two tables | $$n^2d_h+nd_h^2$$ | 503 million |
| FFT | $$nd_h\log_2(n\,d_h)$$ | 7.3 million |

The last one is 512 · 768 · (9 + 9.58). It is 220 times less than the first. "Linear" in the paper is the middle row: here the two tables are not hands of a clock, but numbers that are learned.

Do these formulas fit to what was measured? The rest of each layer has two tables of the size $$d_h$$ by $$4d_h$$, and that makes $$8nd_h^2 = 2{,}416$$ million products. There are 12 layers, and to each product belongs an addition. So we expect, in thousand million operations:

| model | rest | mixing | sum | paper |
| --- | --- | --- | --- | --- |
| BERT | 58.0 | 38.7 | 96.6 | 98 |
| Linear | 58.0 | 12.1 | 70.1 | 71 |
| no mixing | 58.0 | 0 | 58.0 | 59 |
| FNet | 58.0 | 0.2 | 58.2 | 62 |

The first three are right to within a little more than 1. FNet has some 3 more than expected, and the paper does not say how this was counted.

**Work it.** Now the interesting question. The mixing has become 220 times cheaper. How much faster is the model? Table 3 of the paper says: on graphics processors BERT needs 305 milliseconds for a certain amount of training, FNet needs 169. That is 1.8 times as fast.

Where have the 220 gone? You know the answer since the lab of Stage 1, it is Amdahl's law. The rest is still there. The model without *any* mixing needs 162 milliseconds. So even a mixing that costs nothing at all could only reach 305/162 = 1.9.

{% include figure.html name="df-share" caption="Time for the same amount of training, from Table 3 of the paper. The dark part is the model without any mixing. Of what can be saved, FNet saves nearly everything." %}

*FNet has taken away 95 per cent of what could be taken away:* (305 − 169)/(305 − 162) = 0.95. To make the model faster still, one would have to work on the other part.

**What came out.** On a collection of eight tests of understanding (GLUE) the mean results were:

| model | mean | time |
| --- | --- | --- |
| BERT | 83.3 | 305 ms |
| FNet, attention in 2 of 12 layers | 80.6 | 198 ms |
| Linear | 77.0 | 199 ms |
| FNet | 76.7 | 169 ms |
| tables of random numbers | 56.6 | 182 ms |
| no mixing | 49.3 | 162 ms |

So mixing is needed, and not every mixing is good. The Fourier transform, which knows nothing about language, comes to 92 per cent of BERT. And with attention in only two layers the model has 97 per cent.

**Read closely.** Three things.

1. *The real part forgets half.* The real part of a turning arrow is a cosine, and a cosine does not know left from right. So the number at the place (n, m) and the number at the mirrored place (N − n, M − m) always enter with the same weight. Only their sum arrives. Count: out of 512 · 768 = 393,216 numbers only 196,610 independent ones remain. A footnote of the paper admits that the step "is no longer invertible". Does it do harm? The appendix has the answer, if one counts along. The authors also took the real part after *each* of the two transforms. Then only a quarter is left, 257 · 385 = 98,945 numbers, and the model was "less accurate and less stable". They tried the real part *minus* the imaginary part (Hartley's transform). This loses nothing, and the result was the same as before, 76.7. *So half was enough, and a quarter was not.*
2. *Is it to and fro?* The authors describe their model as "applying alternating Fourier and inverse Fourier Transforms", from the text to the waves and back. By Problem 13 this is right for the bare transform, up to a mirror and a factor. With the real part, two times in a row gives the text *plus* its mirror image. But between two transforms stands the rest of the layer, and around each of them there is a bridge which adds the old x to the new y. Here the factor matters. The matrix in formula (2) of the paper is divided by √N. The printed program divides by nothing. Then y is about √(393,216/2) = 440 times as large as x, if x looks like noise, and the bridge carries almost nothing. The authors themselves call their picture "merely an intuition", and name the real part and the bridges as the reasons.
3. *Products are not time.* The FFT needs 69 times fewer products than the two tables. Measured alone, on graphics processors, it is 3.3 times as fast (11 against 36 milliseconds, Table 8). On another kind of processor, which is built for multiplying tables, the authors did not use the FFT at all for texts up to 4,096 tokens. They multiplied with the full table of all hands, formula (1), because that was *faster*. Fetching numbers from the right place costs time too, and the FFT jumps about in memory.

**Four things for a reader.**

- Put numbers into every formula for cost, and compare with what was measured. If they fit, you have understood the model. If one row does not fit, you have found a question.
- Ask what the *best possible* saving would be. "1.8 times" sounds poor after "220 times", until one knows that 1.9 is the limit.
- "80% faster" means 1.8 times as fast, so 45 per cent less time. It does not mean 80 per cent less.
- If a paper throws away a part of something, count what is left. And look into the appendix for the attempts that failed. There one often learns *why* it works.

## In code

Optional. Nothing later depends on it.

Here are both ways side by side, exactly as they stand in the lesson. The function `fast` is the whole method: it splits the list, calls itself twice, and puts the reports together.

```python
import cmath
import random

work = 0


def plain(x):
    """Formula (1), wave by wave."""
    n = len(x)
    hand = [cmath.exp(-2j * cmath.pi * h / n) for h in range(n)]
    return [sum(x[m] * hand[k * m % n] for m in range(n))
            for k in range(n)]


def fast(x):
    """Two people who look in turn, formula (3)."""
    global work
    n = len(x)
    if n == 1:
        return list(x)
    even, odd = fast(x[0::2]), fast(x[1::2])
    result = [0] * n
    for k in range(n // 2):
        turned = cmath.exp(-2j * cmath.pi * k / n) * odd[k]
        work += 1
        result[k] = even[k] + turned
        result[k + n // 2] = even[k] - turned
    return result


def back(drawers):
    """Formula (2): turn the other way, divide by n."""
    n = len(drawers)
    mirrored = fast([z.conjugate() for z in drawers])
    return [z.conjugate() / n for z in mirrored]


def show(z):
    return f"{z.real + 0.0:8.2f}{z.imag + 0.0:+8.2f}i"


if __name__ == "__main__":
    legs = [10, 38, 60, 38, 10, 30, 44, 30]
    print("the drawers of Skye's legs")
    for k, z in enumerate(fast(legs)[:5]):
        print(f"  {k}: {show(z)}")

    print("     N     plain      fast   largest difference")
    dice = random.Random(17)
    for n in (64, 256, 1024):
        x = [dice.gauss(0, 1) for _ in range(n)]
        work = 0
        quick = fast(x)
        gap = max(abs(a - b) for a, b in zip(plain(x), quick))
        small = "below 1e-9" if gap < 1e-9 else f"{gap:.1e}"
        print(f"{n:6d}{n * n:10,d}{work:10,d}   {small}")

    x, h = [2, 1, 0, 0], [4, 3, 0, 0]
    y = back([a * b for a, b in zip(fast(x), fast(h))])
    print("12 times 34, the ones first:",
          [round(v.real) for v in y])
```

It prints:

```text
the drawers of Skye's legs
  0:   260.00   +0.00i
  1:     0.00  -27.31i
  2:   -84.00   +0.00i
  3:     0.00   +4.69i
  4:   -12.00   +0.00i
     N     plain      fast   largest difference
    64     4,096       192   below 1e-9
   256    65,536     1,024   below 1e-9
  1024 1,048,576     5,120   below 1e-9
12 times 34, the ones first: [8, 10, 3, 0]
```

The drawers of Skye agree with the calculation by hand. The numbers of products are N² and ½ N log₂ N, and the results agree to at least nine digits. (They are not equal to the last digit, because the two ways round at different places. The fast way rounds less often, and so it is even a little more exact.) In practice nobody writes this program. One calls `numpy.fft.fft`, which does the same and is hundreds of times as fast, because it is not written in Python. But now you know what it does, and that it does *not* divide by N on the way there.

**Your turn.** Write a function `multiply(a, b)` that multiplies two long whole numbers over the waves, with groups of four digits as in Problem 12. Take two random numbers with 2,000 digits each. Compare with Python's own product, and look how far the values are from whole numbers before you round them.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def groups(number, size=4):
    """The number as a list, the last digits first."""
    text = str(number)
    cuts = range(len(text), 0, -size)
    return [int(text[max(0, c - size):c]) for c in cuts]


def multiply(a, b, size=4):
    x, h = groups(a, size), groups(b, size)
    n = 1
    while n < len(x) + len(h):
        n *= 2
    x += [0] * (n - len(x))
    h += [0] * (n - len(h))
    y = back([p * q for p, q in zip(fast(x), fast(h))])
    worst = max(abs(v.real - round(v.real)) for v in y)
    total, unit = 0, 1
    for v in y:
        total += round(v.real) * unit
        unit *= 10 ** size
    return total, n, worst


dice = random.Random(8)
a = dice.randrange(10 ** 1999, 10 ** 2000)
b = dice.randrange(10 ** 1999, 10 ** 2000)
work = 0
result, n, worst = multiply(a, b)
print("places on the circle:", n)
print("products:", f"{work + n:,}", "instead of", f"{2000 ** 2:,}")
print("far from a half:", worst < 0.01)
print("the same as Python's own product:", result == a * b)
```

It prints:

```text
places on the circle: 1024
products: 16,384 instead of 4,000,000
far from a half: True
the same as Python's own product: True
```

16,384 products of complex numbers in place of four million products of digits. All 4,000 digits are right, and that is no luck: before rounding, no value was further than a hundredth from a whole number. Try `size=8` as well. The circle has only 512 places then, and the work is halved. But the columns can reach 2.5 · 10¹⁸, the last digits get lost, and the product is wrong. Now look at the distance from the whole numbers: it says 0. *The test has gone blind.* Numbers of this size have no room left for digits after the point, so they are always whole. A test that is only good for small numbers has to be told where it ends.

</details>
