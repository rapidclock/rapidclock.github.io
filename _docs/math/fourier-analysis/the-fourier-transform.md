---
title: "The Fourier Transform"
description: "Somebody switches off the light in the hall, and an old radio in the kitchen says tock, on every station of the dial. How can one click be everywhere at once? Until now a function had to repeat before it could be taken apart into waves. Here you let the pause between two clicks grow until there is no second click, and the list of waves turns into a curve. You learn to read this curve: as a density, and as the swing that a push leaves behind. Then you find out how a good railway wheel is told from a cracked one, why a machine that works more slowly spills more yoghurt, how thick a hair is, with nothing but a laser pointer and a wall, why a cut in a song clicks, and what went wrong with a road that was meant to play a tune. The paper shows why neural networks learn slow waves first, and you check its formulas on a network of three neurons."
level: Advanced
time: 5 h
math: true
prereqs:
  - /math/fourier-analysis/the-complex-form/
  - /math/integral-calculus/improper-integrals/
  - /math/differential-equations/the-laplace-transform/
next:
  - /math/fourier-analysis/rules-of-the-transform/
---

## The problem

In Toni's kitchen stands an old radio with a dial and a pointer. Somebody in the hall switches off the light, and the radio says *tock*.

Toni gets curious and turns the dial. At 540 kilohertz there is a station with old songs. Light off: tock. At 1,000 there is a football match. Tock. Between two stations there is nothing but a soft hiss. Tock. At 1,600, at the other end of the dial: tock.

That is strange. A station sits at *one* place of the dial. The radio hears it there and nowhere else, and this is what a dial is for. The switch in the hall sits everywhere.

{% include figure.html name="fq-dial" caption="The dial from 500 to 1,700 kilohertz. Each station is at its place. The click from the hall is at every place, and nearly equally strong." %}

And the switch is no transmitter at all. When the contact opens, there is a tiny spark, a push of less than a millionth of a second, and that is it. Nothing swings, and nothing repeats. *What is the frequency of something that happens once?*

The tools of the last three lessons cannot answer this. A sum of waves needs a period, and then the waves stand at 1, 2, 3, … times the fundamental. The click has no period. So here are the questions:

- How do you take something apart into waves that happens only once?
- What does it mean that the click "contains" 1,000 kilohertz, when nothing in it swings?
- How do you get back from the waves to the click, and is anything lost?

One idea opens the door. *Let the click repeat, and then let the pause between two clicks grow.*

## Building the idea

### Step 1: First let it repeat

Take the simplest push that there is: it has the height 1 for one second, from −½ to ½, and is 0 before and after. Now let it come again every L seconds. This has a period, so the [last lesson](/math/fourier-analysis/the-complex-form/) can take it apart. The arrow number n turns with n/L turns a second, and its number is the mean of the function times the same arrow turning back:

$$c_n = \frac1L\int_{-1/2}^{1/2} e^{-2\pi i\,n t/L}\,dt = \frac1L\cdot\frac{\sin(\pi n/L)}{\pi n/L}$$

Look at one frequency, a quarter of a turn a second, and make the pause longer.

| L | arrows stand every | arrow at 0.25 | times L |
| --- | --- | --- | --- |
| 4 | 0.25 | 0.2251 | 0.900 |
| 8 | 0.125 | 0.1125 | 0.900 |
| 16 | 0.0625 | 0.0563 | 0.900 |

If the push comes half as often, there are twice as many arrows on the axis, and each is half as long. That is easy to understand. The arrow is a *mean over time*, and in twice the time the same push counts only half. But look at the last column. *The number L · c does not move.*

{% include figure.html name="fq-lines" caption="The same push, repeated every 4, 8 and 16 seconds, and the numbers L · c. The lines come closer and closer. The curve on which they stand was there from the beginning." %}

### Step 2: The curve on which they stand

What is this curve? Multiply the formula for the arrows by L. Then only the integral over *one* push is left, and in it the frequency n/L. Write f for it, and allow every f:

> **The Fourier transform.** For a function g that dies away on both sides, so that the area under $$\lvert g\rvert$$ is finite, the Fourier transform is
>
> $$\hat g(f) = \int_{-\infty}^{\infty} g(t)\,e^{-2\pi i f t}\,dt$$

Read it as before: *turn the paper back with f turns a second, and add up what you see.* It is a sum now and no mean, because a push that happens once has no mean over all time, or rather it has the mean 0. The hat on g is read as "g hat". And f can be any number, also a negative one, for arrows that turn to the right.

In the pictures you see the *size* $$\lvert\hat g(f)\rvert$$. The number itself also has an angle, and the angle tells *when*. If the same push comes $$t_0$$ seconds later, then $$\hat g(f)$$ becomes $$e^{-2\pi i f t_0}\,\hat g(f)$$ for every frequency. That only turns the number. All sizes stay the same.

### Step 3: A single frequency has nothing

Now let L grow without bound. What happens to the arrow at 0.25? It is 0.900/L, so it goes to 0. *In something that happens once, each single wave has the size 0.*

Then where is the push? You know this puzzle from [lesson 14.6](/math/probability-and-statistics/continuous-distributions/). The next customer comes at some moment, and each single moment has the chance 0. A chance belongs to a *span* of time, and the curve says how much there is per minute. It is the same here. Take a small band of frequencies with the width B. In it stand B · L arrows, each of the size $$\hat g(f)/L$$. The L cancels:

$$\text{waves in a narrow band} \approx \hat g(f)\cdot B$$

*The transform is a density: so much wave per hertz.* Its unit says the same. A voltage times a time has the unit volt-second, and this is the same as volts per hertz.

A radio always listens to a band. It has to, since speech and music need about 9 kilohertz of room. So from the click it gets $$\hat g$$ times 9 kilohertz, at whatever place the pointer stands.

### Step 4: What the number means for one swing

There is a second way to read $$\hat g(f)$$, and it needs no radio and no arrows that nobody has seen. Take a swing in a park that goes f times a second. It hangs still. Now a push F(t) acts on it, of any shape, and ends. *How much does the swing swing after that?*

With ω = 2πf the law of the swing is my″ + mω²y = F. Pack place and speed into one number, z = y′ + iωy. Then

$$\begin{aligned} z' &= y'' + i\omega y' \\[4pt] &= i\omega\,(y' + i\omega y) + \frac Fm = i\omega z + \frac Fm \end{aligned}$$

So z is an arrow that turns with f turns a second, and in each small moment dt the push adds F dt/m to it. What is added at the time u then turns on, together with all the rest. Turn the paper back, and the turning disappears. What remains is the sum of all the small gifts, each turned back by its own time:

$$\lvert z\rvert = \frac1m\,\Bigl\lvert\int F(u)\,e^{-2\pi i f u}\,du\Bigr\rvert = \frac{\lvert\hat F(f)\rvert}{m}$$

*The transform of a push at the frequency f is the swinging that it leaves behind in a swing of this frequency.* This explains the radio. Behind the dial there is a circuit that can swing, and the pointer sets its pace. The click sets it swinging, at whatever pace it has been set.

{% include figure.html name="fq-swing" caption="The same swing gets two pushes of the same height. One lasts half a period, and a lot of swinging stays. The other lasts a whole period. During the second half it takes back what it gave during the first." %}

The picture also shows the special case. A push of constant strength that lasts exactly one full swing leaves nothing. And you can see why with small arrows. Turn the paper back, and lay the gifts one after the other, tip to tail.

{% include figure.html name="fq-walk" caption="The small gifts of a push of one second, laid tip to tail for four swings. For a slow swing all point nearly the same way, and the sum is the whole push. For a faster one the chain bends. At one turn a second it closes to a circle, and the sum is 0." %}

Now the switch is clear. Its push is so short that within it no swing of the dial gets far. All the small gifts point nearly the same way, for a slow swing and for a fast one. *A short push has no time to find out whom it pushes. So everybody gets the same: the area of the push.*

{% include viz.html type="function-plot" family="winder" caption="A push, and the chain of its small arrows, turned back with the frequency f. The thick arrow from the beginning of the chain to its end is the transform at f. Below you see its size for all f." %}

*Try it:* leave the length at 1 and move the frequency from 0 to 1. The chain bends and closes. Then make the push shorter and find the frequency at which it closes now. Then choose a push that swings itself, with 2 swings a second, and look for the frequency at which its chain is straight.

### Step 5: Four transforms that carry the rest

**The block.** Height 1, from −T/2 to T/2. The integral of Step 1, with T in place of 1, gives

$$\hat g(f) = T\cdot\frac{\sin(\pi f T)}{\pi f T}$$

At f = 0 it is the area T. It is 0 at 1/T, 2/T, 3/T, …, where whole swings fit into the push. The function (sin πx)/(πx) turns up so often that it has a name of its own, **sinc x**. So the block has T sinc(fT).

**The switched-on decay.** $$e^{-at}$$ from t = 0 on, and 0 before. Here you need no new work:

$$\hat g(f) = \int_0^\infty e^{-(a+2\pi i f)t}\,dt = \frac{1}{a+2\pi i f}$$

It is the Laplace transform of [lesson 15.5](/math/differential-equations/the-laplace-transform/), with s = 2πif. *For everything that begins at 0 and dies away, the table of Laplace is also a table of Fourier.*

**The decay to both sides.** $$e^{-a\lvert t\rvert}$$. The left half is the mirror image of the right one, so it brings the same number with −f. Both together:

$$\frac{1}{a+2\pi i f} + \frac{1}{a-2\pi i f} = \frac{2a}{a^2+4\pi^2f^2}$$

The angles have cancelled. That is always so: *a real push that looks the same forwards and backwards in time has a real transform.*

**The bell.** $$e^{-\pi t^2}$$. Its transform is $$e^{-\pi f^2}$$. *The bell is its own transform.* The proof is in the next section.

{% include figure.html name="fq-pairs" caption="Four functions of the time, at the left, and the size of their transforms, at the right. Look at the ends: whatever has a jump or a corner has waves up to very high frequencies." %}

### Step 6: Short is wide

Make the block half as long. Its transform has half the height, and the first zero moves from 1/T to 2/T. So it is twice as wide. This has nothing to do with the block. Run any push twice as fast, like a film. For a swing that is also twice as fast it is still the same film, only in half the time.

> *The shorter in time, the wider in frequency. A push of the length T is felt by all swings up to about 1/T.*

(This is meant for a push in one direction. A push that swings itself is felt around its own pace, in a band of the width 1/T.) Now look at the click of 0.2 microseconds: 1/T is 5 megahertz, and the whole dial lies far below. (How much of both is possible at the same time is the subject of a later lesson.)

And how fast does the transform fall for high frequencies? [Lesson 17.1](/math/fourier-analysis/building-a-function-from-waves/) had the rule for it: *look for the worst place in the curve.* Compare a block, a tent with a corner, and a bell, each with the height 1 and the area 1, at f = 10.5:

| shape | worst place | size at 10.5 |
| --- | --- | --- |
| block | a jump | 0.030 |
| tent | a corner | 0.00092 |
| bell | none | 10⁻¹⁵⁰ |

*Fast swings do not feel the push. They feel its edges.* Over anything smooth they go up and down many times, and what they get they give back.

### Step 7: The way back

In Step 1 the sum of all arrows gave the repeated push. Write it with $$\hat g$$:

$$\sum_n c_n\,e^{2\pi i n t/L} = \sum_n \hat g\Bigl(\frac nL\Bigr)\,e^{2\pi i\,(n/L)\,t}\cdot\frac1L$$

The frequencies n/L stand at the distance 1/L. So this is a sum of heights times widths, and for growing L it becomes an integral. The other clicks move away to both sides, and only one is left:

> **The way back.**
>
> $$g(t) = \int_{-\infty}^{\infty} \hat g(f)\,e^{2\pi i f t}\,df$$

*To take apart, turn back and add up over the time. To put together, turn forwards and add up over the frequencies.* The two formulas differ in one sign. The first one is a prism, the second one is the second prism that makes the light white again.

{% include figure.html name="fq-back" caption="The block, put together from its waves: first all frequencies up to 1, then up to 3, then up to 10. The high ones come last and make the edges. At a jump the horn of lesson 17.1 stays." %}

With t = 0 in one formula and f = 0 in the other you get two checks that cost nothing:

$$\begin{aligned} \hat g(0) &= \text{area under } g \\[4pt] g(0) &= \text{area under } \hat g \end{aligned}$$

### Step 8: Things that never end

The transform wants a function that dies away. A station that sends for hours does not. What happens to it? Take the wave A cos(2πf₀t) and let it last T seconds. For f near f₀ one of its two arrows stands still when the paper turns back, and the other one spins and cancels. The arrow that stands still has the size A/2 for T seconds:

$$\lvert\hat g(f_0)\rvert \approx \frac{A}{2}\,T$$

Around f₀ there is a narrow hump, of the width 1/T, as with every block. Let the wave last ten times as long, and *the hump is ten times as high and ten times as narrow*. Its area stays A/2. In the end it has no width any more, and people draw it as a **spectral line** and write its area beside it.

{% include figure.html name="fq-line" caption="A wave of two swings a second that lasts 2, 4 and 8 seconds, and the size of its transform. The hump grows and gets narrow. Its area does not change." %}

The mirror image of this is the **kick**: a push that gets shorter and shorter and higher and higher, with the area 1. Its transform is 1 for every f. In books it is written δ(t) and called the **delta function**. It is no function. It is an abbreviation for "very short, with the area 1, and it does not matter how short".

So the picture of a real signal can hold two kinds of things. *What repeats for ever makes lines. What happens once makes a curve.* (The hiss between two stations goes on for ever and never repeats. It makes a curve too.) A line has an amount, and a curve has a density. Whoever compares their heights compares metres with metres per second, and Example 3 shows where that ends.

## Where the formula comes from

**From the series to the curve.** If the push is 0 outside of −L/2 to L/2, then L · c = $$\hat g(n/L)$$ is no approximation. It holds exactly, for every L that is large enough. So everything that you know about coefficients holds for the points of the curve: you may add, you may move, and the worst place decides about the end. Only on the way back something had to go to infinity, and there a proof is needed. It uses the bell.

**The bell.** Let $$g = e^{-\pi t^2}$$. Then g′ = −2πt g. Differentiate the transform with respect to f. Under the integral this brings the factor −2πit, and −2πit · g = i g′:

$$\begin{aligned} \hat g'(f) &= \int -2\pi i t\,g\,e^{-2\pi i f t}\,dt \\[8pt] &= i\int g'(t)\,e^{-2\pi i f t}\,dt \end{aligned}$$

Integrate by parts. The bell is 0 at both ends, and the derivative goes over to the arrow:

$$\begin{aligned} \hat g'(f) &= -i\int g(t)\,(-2\pi i f)\,e^{-2\pi i f t}\,dt \\[8pt] &= -2\pi f\,\hat g(f) \end{aligned}$$

*So the transform obeys the same equation as the bell itself*, with f in place of t. By lesson 10.15 it is $$\hat g(0)\,e^{-\pi f^2}$$, and $$\hat g(0)$$ is the area under the bell. By [lesson 13.13](/math/multivariable-calculus/the-gaussian-integral/) that is 1.

Make the bell narrow, with the width ε and still with the area 1: $$\tfrac1\varepsilon e^{-\pi t^2/\varepsilon^2}$$. Put in t = εu, and you see that its transform is $$e^{-\pi\varepsilon^2f^2}$$.

**The way back is right.** Do not add up all waves at once. Put a gentle brake on the high ones, $$e^{-\pi\varepsilon^2f^2}$$, and take it off at the end. Put the formula for $$\hat g$$ into the way back, with u for the old time, and change the order of the two integrals:

$$\begin{aligned} &\int \hat g(f)\,e^{2\pi i f t}\,e^{-\pi\varepsilon^2f^2}\,df \\[6pt] &\quad = \int g(u)\Bigl[\int e^{-\pi\varepsilon^2f^2}\,e^{-2\pi i f(u-t)}\,df\Bigr]du \\[6pt] &\quad = \int g(u)\,\frac1\varepsilon\,e^{-\pi(u-t)^2/\varepsilon^2}\,du \end{aligned}$$

In the bracket stands the transform of a bell once more, this time from f to u − t. *What has come out is a mean of g around the moment t*, weighted with a bell of the width ε and the area 1. Now let ε go to 0. The bell looks at a smaller and smaller neighbourhood of t. If g is continuous there, the mean goes to g(t). If g jumps there, half of the bell lies on each side, and the mean goes to the middle between both sides. That is where the "middle" of lesson 17.1 comes from.

{% include figure.html name="fq-mean" caption="What is left of a block if the high waves are weakened: at each moment a mean over a small bell. The narrower the bell, the closer you are to the block. At the jump half of the bell lies on each side." %}

On the left side the brake disappears. If the area under $$\lvert\hat g\rvert$$ is finite, the integral simply goes to the integral without brake. If it is not, as with the block, then the way back is meant like this: with a brake that is taken off, or from −F to F with growing F.

> *Two functions with the same transform are the same.* (Up to single points, which no integral notices.) Nothing is lost.

So the waves also determine a probability density. [Lesson 14.10](/math/probability-and-statistics/the-law-of-large-numbers-and-the-central-limit-theorem/) needed this for its second proof that many coins make a bell, and could only promise it. Problem 12 uses it for a lamp on a coast.

**What lesson 15.5 still wanted to know.** There a program read a Laplace transform backwards from its values at real s. It had to multiply by 8 million with changing signs, and five digits were not enough for a brook. It said that complex s helps. Here is the reason. Take s = c + 2πif, with a fixed c:

$$Y(c+2\pi i f) = \int_0^\infty \bigl[y(t)\,e^{-ct}\bigr]\,e^{-2\pi i f t}\,dt$$

*On an upright line in the plane of s, the Laplace transform is the Fourier transform of a braked function.* So you know the way back:

$$y(t) = e^{ct}\int_{-\infty}^{\infty} Y(c+2\pi i f)\,e^{2\pi i f t}\,df$$

Each value of Y is multiplied by an arrow of the length 1 and by $$e^{ct}$$, and by nothing larger. For real s every value is a mean over the whole story with a weight that never changes its sign. In such a mean nearly every swing is lost, and only differences of huge numbers bring it back. On the upright line each value asks for *one* frequency. Nothing has been averaged away.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Three sentences are enough. *Turn the paper back and add up*, that is the transform. *Turn forwards and add up over all frequencies*, that is the way back. *Time zero gives the area, frequency zero gives the area*, and that tells you whether a factor is missing. Everything else comes from one block: the longer it is, the narrower its transform.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: What the radio makes of the click

Toni wants to know it in numbers. A friend with an instrument has measured the push from the hall at the place of the radio: close to a block of 0.2 microseconds, with a field of 1 volt per metre. The station at 1,000 kilohertz arrives as a wave of 0.005 volts per metre, 200 times weaker. The radio lets a band of 9 kilohertz pass.

**Asked.** How strong is the click at 540, 1,000 and 1,600 kilohertz? What comes out of the filter of the radio, compared with the station, and how long does it last?

**Plan.** Take the transform of the block. It is a density, so multiply it by the band. Then go back with the waves of this band only.

**Work.** *The transform.* The block has T sinc(fT). Measure the time in microseconds and the frequency in megahertz. That fits, because 1/microsecond is 1 megahertz.

| f in MHz | fT | sinc | density |
| --- | --- | --- | --- |
| 0.54 | 0.108 | 0.981 | 0.196 |
| 1.0 | 0.2 | 0.935 | 0.187 |
| 1.6 | 0.32 | 0.840 | 0.168 |

The unit of the density is volts per metre for each megahertz. From one end of the dial to the other it falls by a seventh. *Toni was right: the click is everywhere, and nearly equally strong.*

*What the filter lets through.* The band is 0.009 megahertz wide. The density is as good as constant in it. Around −1.0 megahertz there is a second band, with the arrows that turn to the right. Go back with these two bands only. By the way back, the first one gives

$$\begin{aligned} &0.187\int e^{2\pi i f t}\,df \\[4pt] &\quad = 0.187\cdot 0.009\;\text{sinc}(0.009\,t)\;e^{2\pi i t} \end{aligned}$$

with the integral over the band, because the integral over a block of frequencies is the same calculation as the one over a block of time. The second band brings the mirror arrow, and both together are a swing:

$$2\cdot0.187\cdot0.009\;\text{sinc}(0.009\,t)\,\cos(2\pi t)$$

*Its height* is 0.0034 volts per metre. The station has 0.005. So the click, which came in 200 times stronger than the station, goes out at two thirds of its strength. That is a clear tock.

*Its length.* The sinc is 0 at t = 1/0.009 = 111 microseconds on both sides. So what comes out lasts about 220 microseconds. *The filter has made the click a thousand times longer.*

{% include figure.html name="fq-tock" caption="The click before the filter and after it. The time axis of the lower picture is five hundred times longer. The fast swings inside are too close to be drawn." %}

**Close.** The size of the click at the exit is density times band. A radio with half the band would hear it at half the strength, and *the station as loud as before*, because the station is a line, and a line fits into any band. That is one reason why old radios had a switch for a narrow band. And there is a second lesson for everybody who builds something. Where is the best place to remove the click? Before the filter it is 0.2 microseconds long. One can switch the receiver off for this moment, and nobody hears the gap. Behind the filter it is a thousand times longer and as strong as the music, and it is too late. *Clean up before you filter.* Radios for ships and cars have such a circuit, a noise blanker, in front of the narrow filter.

### Example 2: Your move. The wheel that does not ring

In a railway workshop somebody taps each wheel with a hammer and listens. A sound wheel rings for seconds. A cracked one goes *thud*. Nowadays a phone listens too. After the blow the sound is

$$x(t) = A\,e^{-t/\tau}\cos(2\pi f_0 t) \quad\text{for } t \ge 0$$

with f₀ = 880 hertz. The phone shows the size of the transform.

**Asked.** How do you read from the picture how long a wheel rings, and which wheel is not to go back on the rails?

**Plan.** Take the swing apart into two arrows. Then each part is a switched-on decay.

- (a) Find the transform. Which of the two parts counts near 880 hertz?
- (b) How high is the hump, and how wide is it, measured where the *square* of the size has fallen to one half?
- (c) The hump of wheel 1 is 0.21 hertz wide, the hump of wheel 2 is 16 hertz wide. How long does each of them ring? If both blows were equal, how do the heights compare?
- (d) Wheel 3 shows two humps, at 880 and at 884 hertz, each 0.3 hertz wide. What does one hear, and what does it say about the wheel?
- (e) A colleague records only the first half second of each blow, to save time. What happens to the picture of wheel 1?

<details class="check" markdown="1">
<summary>Part (a): two arrows</summary>

$$\cos(2\pi f_0t) = \tfrac12e^{2\pi i f_0t} + \tfrac12e^{-2\pi i f_0t}$$. The first part gives $$\tfrac A2\int_0^\infty e^{-(1/\tau+2\pi i(f-f_0))t}\,dt$$. So

$$\begin{aligned} \hat x(f) &= \frac{A/2}{1/\tau+2\pi i(f-f_0)} \\[10pt] &\quad + \frac{A/2}{1/\tau+2\pi i(f+f_0)} \end{aligned}$$

Near 880 the first bottom is small and the second one is about 2πi · 1,760. So the second part is at most A/22,000, and the first one is Aτ/2 in the middle.

**Answer:** The sum above. Near 880 only the first part counts.

</details>

<details class="check" markdown="1">
<summary>Part (b): height and width</summary>

At f = f₀ the bottom is 1/τ, so the height is Aτ/2. The square of the size is

$$\frac{A^2/4}{1/\tau^2+4\pi^2(f-f_0)^2}$$

It has fallen to one half where both parts of the bottom are equal: 2π$$\lvert f-f₀\rvert$$ = 1/τ. That is 1/(2πτ) on each side.

**Answer:** Height Aτ/2, width 1/(πτ).

**Close.** Once more: the longer it lasts, the narrower the hump. If you know the quality Q of lesson 15.4, this is f₀/Q.

</details>

<details class="check" markdown="1">
<summary>Part (c): two wheels</summary>

τ = 1/(π · width). Wheel 1: 1/(π · 0.21) = 1.5 seconds. Wheel 2: 1/(π · 16) = 0.020 seconds. In this time wheel 2 makes 0.020 · 880, about 18 swings, and one hears a thud. The heights are to each other as the times: 1.5/0.020 = 75.

{% include figure.html name="fq-wheel" caption="The two wheels, each drawn with its own height as 1. The hump of the wheel that rings is so narrow that it looks like a line." %}

**Answer:** 1.5 and 0.020 seconds. The first hump is 75 times as high. Wheel 2 stays in the workshop.

**Close.** In a crack two faces rub against each other, and the swinging becomes heat. The hammer finds it although the crack may lie inside. What is the same for both wheels is height times width, (Aτ/2) · 1/(πτ) = A/(2π). It does not contain τ. It says how loud the wheel is at the first moment, as in the free check at t = 0. The energy of the two sounds is *not* the same: the short one has 75 times less. The rest is heat in the crack.

</details>

<details class="check" markdown="1">
<summary>Part (d): two humps</summary>

τ = 1/(π · 0.3) = 1.06 seconds. So it rings well. But two tones that are 4 hertz apart make a beat of 4 swells a second (lesson 6.11). A wheel that is perfectly round has for each shape of swinging a second one, turned a little, with the same pace. If something breaks the roundness, a flaw or a hole that was drilled, the two paces part.

**Answer:** A long tone that throbs four times a second. Something in the wheel is not the same all around. It is worth a second look.

**Close.** Wheel 2 may have two paces too. Its hump is 16 hertz wide, and nobody would see it. *Two humps can be told apart only if each is narrower than the distance between them.*

</details>

<details class="check" markdown="1">
<summary>Part (e): the recording that ends too early</summary>

After half a second the wheel still has $$e^{-0.5/1.5} = 0.72$$ of its size. The recording is a decay that is cut off. For the picture it is nearly a wave of half a second, and such a wave has a hump about 1/0.5 = 2 hertz wide, whatever the wheel does.

**Answer:** The hump gets about 2 hertz wide, and a wheel of 1.5 seconds looks like one that rings for a fraction of this.

**Close.** The information is not lost, the picture is only the wrong one. From the recording itself you read that the size falls to 0.72 in half a second, and τ = 0.5/ln(1/0.72) = 1.5. *What is slow is seen best in time. What is narrow is seen best in frequency. For that you must listen long enough.*

</details>

### Example 3: Off the usual path. At 30 megahertz everything gets louder

Kit has built a small dimmer for lamps and has to show that it does not disturb the radios of the neighbours. A measuring receiver goes through the frequencies and writes down what comes out of its filter, in microvolts:

| f in MHz | reading |
| --- | --- |
| 10 | 12.0 |
| 20 | 6.0 |
| 29 | 4.1 |
| 31 | 51.6 |
| 40 | 40.0 |

On top of it there is one sharp tip, 30 microvolts at 24 megahertz. It comes from the clock of the little chip.

**Asked.** What happens at 30 megahertz, and what has to be changed in the dimmer?

**The wrong turn.** "Above 30 megahertz it gets thirteen times worse at one stroke. Something in there must swing at 30 megahertz, probably a wire of the wrong length." Kit makes wires shorter and longer for two days. The step stays where it is.

{% include figure.html name="fq-step" caption="The readings of the receiver. The curve comes from the sparks and edges of the dimmer. The tip comes from the clock of the chip." %}

**What went wrong.** The curve is a density, and a receiver cannot show a density. It shows density times band. And the rules for such measurements say: below 30 megahertz use a filter of 9 kilohertz, above it one of 120. *The dimmer does nothing at 30 megahertz. The receiver does.* The readings jump by 120/9 = 13.3. The tip does not care. A steady tone is a line, and it goes through a narrow filter as well as through a wide one.

**How to notice.** Three signs. First, the unit. A microvolt is an amount, and what an edge has is microvolts *per kilohertz*. So somewhere it was multiplied by a width, and you should know by which. Second, the place. A step at exactly the round number where a rule changes comes from the rule. Third, make the test: change the width of the filter by hand and measure at the same place again. *What grows with the width is a curve. What stays is a line.*

**The right way.** Divide out what the receiver has multiplied in. A filter of the width B gives 2 · density · B, as in Example 1:

| f | reading | B in kHz | density |
| --- | --- | --- | --- |
| 10 | 12.0 | 9 | 0.667 |
| 20 | 6.0 | 9 | 0.333 |
| 29 | 4.1 | 9 | 0.23 |
| 31 | 51.6 | 120 | 0.215 |
| 40 | 40.0 | 120 | 0.167 |

There is no step any more. The density falls like 6.67/f, smoothly. By Step 6 that is the mark of a *jump*: the dimmer switches the voltage on at one stroke, 100 times a second. (But then it repeats, and should it not make lines? Look closely enough, and it does, one every 100 hertz. A filter of 9 kilohertz takes in 90 of them at once. What comes out of it lasts about 1/9000 of a second and is over long before the next edge comes. So for this filter each edge is a click that happens once.)

**Close.** So the cure is not a wire, but a slower edge, a small coil in front of the switch. And the comparison "the tip at 24 megahertz is six times as high as the curve beside it" means nothing until somebody says with which filter. With 120 kilohertz the curve there would stand at 67, and the tip would be drowned. *Before you compare a line with a curve, name the width.* The same trap waits in every program that shows a spectrum. There the width is one divided by the length of the recording. Record ten times as long, and a hum rises ten times as high in the transform, and a click stays.

## What people get wrong

1. **Thinking that a thing without a rhythm has no frequencies.** It is the other way round. Only a wave that never ends has a single one. *How to notice:* ask how long it lasts. Whatever lasts for the time T fills a width of about 1/T at least.
2. **Reading the height as an amount of one wave.** "The click contains 1,000 kilohertz with the size 0.187." It contains no single wave at all. *How to notice:* look at the unit. "Per hertz" means that a width is missing.
3. **Looking for the zero of the transform and concluding that nothing is there.** The block of one second has a zero at 1 hertz. That only says that a swing with this pace is left at rest. *How to notice:* look to the left and to the right of the zero. A band around it has something.
4. **Taking the size and dropping the angle.** The size does not know *when*. A click in the first second and a click in the last one have the same size at every frequency. *How to notice:* ask whether you could still answer "when?" If you want to go back, you need both.
5. **Mixing two tables.** Some books turn with $$e^{-2\pi i f t}$$, others with $$e^{-i\omega t}$$, and a factor 2π sits in another place each time. *How to notice:* use the two free checks. The value at zero must be the area. And the way back, at t = 0, must give g(0). Problem 5 goes through three tables.
6. **Forgetting that a recording ends.** Every recording is the real thing times a block. No hump in its picture can be narrower than one divided by its length. *How to notice:* record twice as long. If the hump gets half as wide, you have measured your recording and not the thing.
7. **Counting only one half.** A real wave of the size A has two humps, at f₀ and −f₀, each with the area A/2. *How to notice:* do the sum for t = 0. Without the left half you get half of the value.

## Your turn

Thirteen problems. The first five train the hand, the next five take you out into the world, and the last three ask for more.

### Warm-up

**1.** A push F(t) acts for a short time on whatever is in its way. It is measured in newtons, the time in seconds. Its transform has the values $$\hat F(0) = 6$$, $$\lvert\hat F(50)\rvert = 2$$ and $$\hat F(100) = 0$$.

- (a) Which unit do these numbers have? What does the 6 say?
- (b) A mass of 0.5 kilograms on a spring could swing 50 times a second. It is at rest when the push comes. How fast does it move afterwards when it passes the middle, and how far does it swing?
- (c) What does a mass that could swing 100 times a second do after the push?
- (d) What is $$\lvert\hat F(-50)\rvert$$?
- (e) Somebody says: "So in the push there is a wave of 50 hertz with the size 2 newtons." What is wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Newtons times seconds, or newtons per hertz, which is the same. $$\hat F(0)$$ is the area under the push. That is the whole momentum that it hands over: 6 newton-seconds.

(b) By Step 4, $$\lvert z\rvert$$ = 2/0.5 = 4. In the middle y = 0, so there z = y′, and the speed is 4 metres a second. At the turning point ωy = 4, so y = 4/(2π · 50) = 0.0127 metres.

(c) Nothing. It is moved while the push lasts, and at the end it is exactly at rest again.

(d) A real push has a mirror: 2.

(e) The unit. 2 newton-seconds are no newtons. In a push that happens once, each single wave has the size 0. One can say: a band of 1 hertz around 50, together with its mirror around −50, holds a swing of about 2 · 2 · 1 = 4 newtons.

**Check.** (b) with the energy: ½ · 0.5 · 4² = 4 joules at the middle, and ½mω²y² = ½ · 0.5 · 314² · 0.0127² = 4 joules at the end ✓.

**Answer:** (a) N s; the momentum. (b) 4 m/s and 12.7 mm. (c) It stands still. (d) 2. (e) A density is no amount.

</details>

**2.** A pump runs from t = 0 to t = 4 seconds with 3 litres a second.

- (a) Find $$\hat g(0)$$ without an integral.
- (b) How large is $$\lvert\hat g(⅛)\rvert$$?
- (c) At which frequencies is the transform 0? Which swings are left at rest by such a push?
- (d) What changes if the pump runs from −2 to 2?
- (e) The pump runs for 2 seconds only, with 6 litres a second. What happens to $$\hat g(0)$$ and to the first zero?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The area: 12 litres.

(b) 12 · sinc(⅛ · 4) = 12 · sinc(½) = 12 · 1/(π/2) = 7.64.

(c) At f = ¼, ½, ¾, 1, …, so where fT is a whole number, but not at 0. These are swings with the periods 4, 2, 4/3 and 1 seconds, and so on: all of which a whole number fits into the 4 seconds.

(d) Only the angles. The middle lies at 2 seconds in one case and at 0 in the other, so the numbers differ by the factor $$e^{-2\pi i f\cdot 2}$$, and that has the size 1.

(e) $$\hat g(0)$$ is still 12. The first zero moves from ¼ to ½.

**Check.** (b) directly: in 4 seconds the arrow of the length 3 makes half a turn. A chain that makes half a turn is a half circle with the length 12. Its diameter is 12/(π/2) = 7.64 ✓.

**Answer:** (a) 12. (b) 7.64. (c) ¼, ½, ¾, …; periods 4, 2, 4/3, 1, … s. (d) Only the angles. (e) Still 12; the first zero moves to ½.

</details>

**3.** Let $$g(t) = e^{-3t}$$ for t ≥ 0, and 0 before.

- (a) Write down $$\hat g(f)$$. What is $$\hat g(0)$$?
- (b) Find the size and the angle at f = 3/(2π) = 0.477.
- (c) From which frequency on is the size less than a tenth of $$\hat g(0)$$?
- (d) What is the transform of $$e^{-3\lvert t\rvert}$$?
- (e) How large is the area under the transform of (d)? Say it without an integral, and test it with one.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 1/(3 + 2πif), and at 0 it is ⅓.

(b) 2πf = 3, so it is 1/(3 + 3i). The size is 1/(3√2) = 0.236, and the angle is −45°.

(c) The size is $$1/\sqrt{9+4\pi^2f^2}$$. A tenth of ⅓ means 9 + 4π²f² = 900. So 2πf = 29.8 and f = 4.75.

(d) 2 · 3/(9 + 4π²f²) = 6/(9 + 4π²f²).

(e) It is the value of the function at t = 0, so 1. With the integral: put u = 2πf/3. Then $$\int\frac{6}{9(1+u^2)}\cdot\frac{3}{2\pi}\,du = \frac1\pi\int\frac{du}{1+u^2} = 1$$.

**Check.** (d) at f = 0 is ⅔, and that is the area under $$e^{-3\lvert t\rvert}$$: twice ⅓ ✓.

**Answer:** (a) 1/(3 + 2πif); ⅓. (b) 0.236 at −45°. (c) 4.75. (d) 6/(9 + 4π²f²). (e) 1.

</details>

**4.** A bell with the spread σ is $$g(t) = e^{-t^2/(2\sigma^2)}$$.

- (a) Find its transform from $$e^{-\pi t^2}$$ by stretching. Show that it is again a bell, with the spread 1/(2πσ).
- (b) How wide is the transform for σ = 0.1 seconds, and for σ = 1 millisecond?
- (c) For which σ do both bells have the same number as spread?
- (d) A friend wants a pulse with a spread of 1 millisecond that stays within ±50 hertz. What do you say?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Put $$s = \sigma\sqrt{2\pi}$$. Then $$g = e^{-\pi(t/s)^2}$$. With t = su the integral becomes

$$\hat g(f) = s\int e^{-\pi u^2}e^{-2\pi i (fs)u}\,du = s\,e^{-\pi s^2f^2}$$

A bell with the spread ρ has the exponent −f²/(2ρ²). So 1/(2ρ²) = πs² = 2π²σ², and ρ = 1/(2πσ).

(b) 1.59 hertz, and 159 hertz.

(c) σ = 1/(2πσ), so σ = 1/√(2π) = 0.399.

(d) It does not exist. The spread of the transform is 159 hertz. Within ±50 there is only the middle of it. To stay within ±50, say with two spreads to each side, ρ has to be 25, and then σ is 6.4 milliseconds.

**Check.** (c) with s = 1 you are back at $$e^{-\pi t^2}$$, and σ = 1/√(2π) ✓.

**Answer:** (a) $$s\,e^{-\pi s^2f^2}$$ with $$s = \sigma\sqrt{2\pi}$$. (b) 1.59 Hz and 159 Hz. (c) 0.399. (d) Impossible; it needs about 6 ms.

</details>

**5.** Three tables of transforms lie on your desk. They all call the thing "the Fourier transform".

| table | there | back |
| --- | --- | --- |
| A | $$\int g\,e^{-2\pi i f t}dt$$ | $$\int \hat g\,e^{2\pi i f t}df$$ |
| B | $$\int g\,e^{-i\omega t}dt$$ | $$\tfrac1{2\pi}\int G\,e^{i\omega t}d\omega$$ |
| C | $$\tfrac1{\sqrt{2\pi}}\int g\,e^{-i\omega t}dt$$ | $$\tfrac1{\sqrt{2\pi}}\int G\,e^{i\omega t}d\omega$$ |

- (a) What does each of them say for $$e^{-\lvert t\rvert}$$?
- (b) A book says: "The transform of $$e^{-t^2/2}$$ is $$e^{-\omega^2/2}$$." Which table does it use? What would the other two say?
- (c) In which tables is the value at 0 the area under g? In which is g(0) the area under the transform?
- (d) A program shows a hump at 5,529 with the width 1.33. A colleague says that it is wheel 1 of Example 2. Can that be?
- (e) A paper gives no definition. How do you find out which table it uses?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A: 2/(1 + 4π²f²). B: 2/(1 + ω²). C: the one of B times 1/√(2π), so √(2/π)/(1 + ω²).

(b) By Problem 4 with σ = 1, table A says $$\sqrt{2\pi}\,e^{-2\pi^2f^2}$$. With ω = 2πf this is $$\sqrt{2\pi}\,e^{-\omega^2/2}$$ in table B, and in table C the root cancels. So the book uses C.

(c) The value at 0 is the area under g in A and B. And g(0) is the area under the transform in A alone.

(d) Yes. 5,529/(2π) = 880, and 1.33/(2π) = 0.21. The program counts in radians per second.

(e) Take a function that you know, best a bell or a block, and test one formula of the paper with it. Or look for the way back: the product of the two factors in front, there and back, has to be 1 if the exponent has 2πf, and 1/(2π) if it has ω.

**Check.** (a) in table B, back at t = 0: 1/(2π) · ∫2/(1 + ω²)dω = 1/(2π) · 2π = 1 ✓.

**Answer:** (a) 2/(1 + 4π²f²); 2/(1 + ω²); √(2/π)/(1 + ω²). (b) C. (c) A and B; only A. (d) Yes, in radians. (e) Test one formula with a function that you know.

</details>

### In the wild

**6.** *Slower, and it spills more.* A machine fills cups with drinking yoghurt. A belt then moves them on by 10 centimetres, step by step. In the first half of a step, of the length T, the belt gets faster evenly, with the acceleration a. In the second half it gets slower with the same a. After each step the yoghurt slops to and fro in the cups. The surface is tilted by the angle θ, and for small tilts it follows

$$\theta'' + (2\pi f)^2\,\theta = -(2\pi f)^2\,\frac{a(t)}g$$

A cup with a radius of 3.5 centimetres slops with f = 3.62 hertz. The step takes 0.55 seconds. After a complaint about spilt yoghurt somebody turns the machine down, to 0.83 seconds. Now it gets worse.

- (a) Show that $$\lvert\hat a(f)\rvert = \tfrac{2a}{\pi f}\sin^2(\tfrac12\pi fT)$$.
- (b) How much does the surface tilt to and fro after the step?
- (c) For which times T does it stand still afterwards?
- (d) Use a = 4 · 0.10/T² and compare 0.55 and 0.83 seconds. How high does the yoghurt climb at the wall?
- (e) Next week the machine is to fill larger cups. They slop with 3.19 hertz and have a radius of 4.5 centimetres. What do you do?
- (f) The surface is still after the step. Is that enough?

{% include figure.html name="fq-cups" caption="The tilt of the surface in the cup, for a step of 0.55 seconds and for a step of 0.83 seconds. The shaded part is the time in which the belt moves." %}

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A push acts on something that can swing, and ends. How much stays is the transform of the push at the frequency of the swing.

(a) Each half is a block:

$$\begin{aligned} \hat a &= a\int_0^{T/2}e^{-2\pi ift}dt - a\int_{T/2}^{T}e^{-2\pi ift}dt \\[6pt] &= \frac{a}{2\pi i f}\bigl(1-e^{-i\pi fT}\bigr)^2 \end{aligned}$$

And 1 − $$e^{-i\varphi}$$ has the size 2 sin(φ/2). So the square has the size 4 sin²(½πfT).

(b) Here F/m is (2πf)²a/g, up to the sign. By Step 4 the size of z after the step is the size of the transform of this, so $$\lvert z\rvert = (2\pi f)^2\lvert\hat a\rvert/g$$. And z = θ′ + iωθ. At the turning point θ′ = 0, so the largest tilt is $$\lvert z\rvert/(2\pi f)$$:

$$\text{tilt} = \frac{2\pi f\,\lvert\hat a\rvert}{g} = \frac{4a}{g}\,\sin^2\bigl(\tfrac12\pi fT\bigr)$$

(c) If ½fT is a whole number: T = 2/f, 4/f, … = 0.55, 1.10, … seconds. In each half of the step the yoghurt then makes whole swings.

(d) For 0.55 the sine is 0, and nothing stays. For 0.83 the acceleration is 0.58, less than half of the 1.32 before. But fT = 3, and sin²(1.5π) = 1. So the tilt is 4 · 0.58/9.81 = 0.24, and at the wall this is 3.5 · 0.24 = 0.8 centimetres. *The most gentle hand can push at exactly the wrong time.*

(e) For the old 0.55 seconds: fT = 1.75, and 4 · 1.32/9.81 · sin²(2.76) = 0.076. At the wall this is 3.4 millimetres. Better: set T = 2/3.19 = 0.63 seconds. Then it is still.

(f) No. While the belt moves, the surface swings around the tilt a/g, from 0 up to 2a/g. For 0.55 seconds this is 0.27, and the yoghurt climbs 0.9 centimetres. So this much space must be left below the rim. *And nobody fills all cups alike.* If f is off by 3 per cent, sin²(1.03π) is about 0.009, and nothing is seen. The method forgives small errors, because the sine is squared.

**Check.** The figure of (d) without transforms: in the first half the surface makes one and a half swings and is at 2a/g when the push turns round. From there to the new middle −a/g it is 3a/g, and after one and a half more swings it is at −a/g − 3a/g = −4a/g ✓.

**Answer:** (a), (b) as shown. (c) 2/f, 4/f, …: 0.55 s, 1.10 s. (d) Nothing, against 0.8 cm. (e) Set 0.63 s. (f) No; leave 0.9 cm of room.

</details>

**7.** *Which tip for the hammer?* To find out how a machine part swings, engineers knock on it with a hammer and measure what it does. The hammer has tips that can be changed. With a soft rubber tip the contact lasts T = 5 milliseconds, with a steel tip 0.3. During the contact the force is one half of a wave, F₀ cos(πt/T) from −T/2 to T/2.

- (a) Show that $$\hat F(f) = \dfrac{2F_0T}\pi\cdot\dfrac{\cos(\pi fT)}{1-4f^2T^2}$$.
- (b) The part can swing with 40, 160, 700 and 2,000 hertz. Which share of $$\hat F(0)$$ does each of the four get from rubber, and which from steel?
- (c) With the rubber tip nothing is seen at 300 hertz. "So the part has no swing at 300 hertz." Is this right?
- (d) Both blows hand over the same momentum of 2 newton-seconds. How large is F₀ in each case?
- (e) Why does one not always take steel?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The part answers with its own swings, and each gets from the blow what the transform holds at its frequency. The length of the contact decides how far the transform reaches.

(a) Write cos(πt/T) as two arrows with the frequencies ±1/(2T). Each gives a block that is moved:

$$\begin{aligned} \hat F &= \frac{F_0T}2\Bigl[\text{sinc}\bigl(fT-\tfrac12\bigr)+\text{sinc}\bigl(fT+\tfrac12\bigr)\Bigr] \\[6pt] &= \frac{F_0T}{2\pi}\cos(\pi fT)\Bigl[\frac1{\frac12-fT}+\frac1{\frac12+fT}\Bigr] \end{aligned}$$

because sin(πfT ∓ π/2) = ∓cos(πfT). The bracket is 1/(¼ − f²T²), and that gives the formula.

(b) The share is cos(πfT)/(1 − 4f²T²), without its sign:

| f | rubber | steel |
| --- | --- | --- |
| 40 | 0.96 | 1.00 |
| 160 | 0.52 | 1.00 |
| 700 | 0.00 | 0.96 |
| 2,000 | 0.00 | 0.70 |

(c) No. With T = 0.005 we have fT = 1.5 at 300 hertz, and cos(1.5π) = 0. *A swing that was not asked cannot answer.* Take another tip. (The next zeros are at 500, 700, 900 hertz and so on.)

(d) $$\hat F(0) = 2F_0T/\pi$$ is the momentum, so F₀ = π · 2/(2T): 628 newtons for rubber and 10,500 for steel.

(e) Steel hits 17 times as hard for the same momentum. It leaves dents, and for a moment the part no longer behaves like a spring. And it sets everything swinging, also what you do not want to know. If you look for the swings below 100 hertz, a loud answer at 2,000 only fills up the measuring device. *Choose the length of the blow so that the transform ends shortly behind what you are looking for.*

**Check.** (a) at fT = ½ both the top and the bottom are 0. The limit is π/4 = 0.79, between the 0.96 and the 0.52 of the table, where fT is 0.2 and 0.8 ✓.

**Answer:** (b) Rubber 0.96, 0.52, 0, 0; steel 1.00, 1.00, 0.96, 0.70. (c) No, it is a zero of the blow. (d) 628 N and 10,500 N. (e) It dents, and it excites too much.

</details>

**8.** *How thick is a hair?* Fix a hair in the beam of a red laser pointer, with the wavelength λ = 650 nanometres. (Do not look into the beam.) On a wall 4.00 metres away you see no shadow of a hair, but a row of bright and dark spots, sideways from the beam. The first dark places on the left and on the right are 72 millimetres apart.

- (a) First take a slit of the width d in a dark sheet in place of the hair. Light that leaves it at the angle θ from the place x has a way that is shorter by x sin θ. So its arrow is turned by x sin θ/λ turns. Write the sum of all arrows as a transform. What takes the place of the frequency?
- (b) In which directions is it dark?
- (c) How wide would a slit be that makes the pattern on your wall?
- (d) Why does a hair make the same dark spots as a slit of the same width? *Hint: slit and hair together are no obstacle at all.*
- (e) Your ruler on the wall may be off by 2 millimetres. How well do you know the thickness? What does the pattern of a hair that is twice as thin look like?

{% include figure.html name="fq-hair" caption="What one sees on the wall. The bright middle is the beam itself. The spots at its sides come from the hair." %}

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A sum of arrows that are turned in proportion to their place is a Fourier transform, with the place instead of the time.

(a) $$\int_{-d/2}^{d/2}e^{2\pi i\,x\sin\theta/\lambda}\,dx = d\,\text{sinc}\bigl(\tfrac{d\sin\theta}\lambda\bigr)$$. In place of the frequency stands sin θ/λ. It counts turns *per metre*. *The far picture of an opening is its transform.*

(b) Where d sin θ/λ is a whole number and not 0: sin θ = λ/d, 2λ/d, ….

(c) The first dark spot is 36 millimetres from the middle, so sin θ = 0.036/4.00 = 0.0090. Then d = λ/0.0090 = 72 micrometres.

(d) Without any obstacle the beam goes straight on. Sideways it is dark. That is the transform of something that goes on for ever, a line at 0. The free beam is slit plus hair: arrows of the slit + arrows of the hair = 0 for each direction beside the beam. So the two sums are opposite there, and equally large. *Light and dark lie at the same places.*

(e) 72 ± 2 millimetres is 3 per cent, so d is 72 ± 2 micrometres. The ruler that measures millimetres measures the hair to micrometres, because the wall is far away. A hair that is twice as thin makes a pattern that is twice as wide. *Narrow in place is wide in direction.*

**Check.** Hairs of people are between 50 and 100 micrometres thick. Put a wire of a known thickness, 0.1 millimetres, into the beam: the dark spots should be 2 · 4.00 · 0.0065 = 52 millimetres apart.

**Answer:** (a) sin θ/λ. (b) sin θ = kλ/d. (c) 72 µm. (d) Slit and hair cancel beside the beam. (e) ±2 µm; twice as wide.

</details>

**9.** *Why does a cut click?* Lou shortens a podcast and cuts away the end of a piece. Now there is a click at the cut, although nothing was added. Under the voice there is a hum of 100 hertz. Take only this hum, with the size 1, and let the sound end at t = 0.

- (a) Let the hum be a cosine, so that the cut hits its crest. Find $$\lvert\hat g(f)\rvert$$ for f far away from 100. *Hint: two arrows, each from −∞ to 0. A very weak brake at the far end takes care of the beginning.*
- (b) Let it be a sine, so that the cut hits a zero. Find the same.
- (c) Compare both at 3,000 hertz, where the ear is most sensitive.
- (d) Now Lou lets the sound fade to 0 along a straight line during the last 10 milliseconds. There are two corners, each with a change of slope of at most 100 a second. A corner with the change m has the size m/(2πf)². How much is left at 3,000 hertz?
- (e) What is your advice to Lou, and when would you *not* follow it?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A sound that stops is a wave times a switch. The switch of the hall is back.

(a) With f₀ = 100, each arrow gives one fraction:

$$\begin{aligned} \hat g(f) &= \frac12\Bigl[\frac1{2\pi i(f_0-f)}-\frac1{2\pi i(f_0+f)}\Bigr] \\[6pt] &= \frac{1}{2\pi i}\cdot\frac{f}{f_0^2-f^2} \end{aligned}$$

Its size is f/(2π(f² − f₀²)), for high f nearly 1/(2πf). *That is a jump of the height 1.*

(b) For the sine the two fractions are added, and in place of f there is f₀ on top: f₀/(2π(f² − f₀²)).

(c) At 3,000: 5.3 · 10⁻⁵ and 1.8 · 10⁻⁶. The cut at a zero is 30 times weaker. *It has no jump, only a corner.*

(d) At most 2 · 100/(2π · 3,000)² = 5.6 · 10⁻⁷. That is about a hundredth of (a).

(e) Never cut at an arbitrary place. Let the sound fade over 5 to 10 milliseconds. Nobody hears that as fading, but the click is gone. When two pieces are joined, let one fade out while the other fades in. Many programs also offer to move the cut to the next zero. For a pure hum that is good, but a voice with all its waves goes through 0 with a steep slope. *And do not do it where the edge is the music:* the beat of a drum is a click that somebody wanted. With a fade it goes soft.

**Check.** The hum alone would have at 3,000 hertz nothing at all. So everything that is heard there comes from the cut. That it is so small does not help: in a pause there is nothing that hides it.

**Answer:** (a) f/(2π(f² − f₀²)). (b) f₀/(2π(f² − f₀²)). (c) 30 to 1. (d) About a hundredth of the click. (e) Fade over a few milliseconds, but not at the beginning of a drum beat.

</details>

**10.** *The road that sings out of tune.* In 2008 a car maker had grooves cut into a road at Lancaster in California. A car that drives over them at a steady speed plays the overture to *William Tell*. Everybody knows the tune at once, by its rhythm, and it is badly out of tune. David Simmons-Duffin wrote down what must have happened. For the lowest note the plan said: 10 centimetres of space between the grooves. The grooves themselves are about 2.5 centimetres wide. (The numbers are rounded from inches.)

- (a) A note is N grooves in a row, at equal distances. Write the transform of what the wheel feels, if one groove gives the push p(t) and the next one comes a time D later. At which frequencies are all N arrows in line?
- (b) The car drives 80 kilometres an hour. Which tone does the lowest note have?
- (c) The second note should be higher by a fourth, a ratio of 4 to 3. The builders made the *space* ¾ as long. Which ratio did they get? What became of the octave, 2 to 1?
- (d) Which space would have been right for the fourth, and which for the octave?
- (e) Can the driver save the tune by going faster or slower?
- (f) A note lasts 0.2 seconds. Is this long enough to tell it from the neighbouring half tone, which is 6 per cent higher?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A push that is repeated N times lies between a push that happens once, with a curve, and one that never ends, with lines. It has humps, and what decides their place is the time after which *everything* repeats.

(a) A push that comes later by kD is turned by $$e^{-2\pi i f kD}$$. So the transform is

$$\hat p(f)\cdot\sum_{k=0}^{N-1}e^{-2\pi i f kD}$$

All arrows point the same way where fD is a whole number: f = 1/D, 2/D, …. *The shape of a groove, in p, only says how strong each of these tones is. It does not move them.*

(b) Everything repeats after 10 + 2.5 = 12.5 centimetres. 80 kilometres an hour are 22.2 metres a second, so f = 22.2/0.125 = 178 hertz.

(c) The new repeat is 7.5 + 2.5 = 10, not ¾ of 12.5. The ratio is 12.5/10 = 1.25. That is a major third and no fourth. For the octave the space was halved: 5 + 2.5 = 7.5, and 12.5/7.5 = 1.67. That is a sixth. *All steps have become too small, and the large ones suffer most.*

(d) 12.5 · ¾ − 2.5 = 6.9 centimetres, and 12.5/2 − 2.5 = 3.75.

(e) No. The speed multiplies all tones by the same number. The tune gets higher or lower, and each ratio stays as wrong as before.

(f) The hump of a tone that lasts 0.2 seconds is about 1/0.2 = 5 hertz wide. The next half tone is 0.06 · 178 = 11 hertz away. So it is enough, and that is why one hears so clearly that it is wrong.

**Check.** Simmons-Duffin reports that the tune should climb an octave, and that the road only climbs a sixth. That is the 1.67 of (c) ✓.

**Answer:** (a) $$\hat p(f)\sum e^{-2\pi i f kD}$$; at 1/D, 2/D, …. (b) 178 Hz. (c) 1.25 and 1.67. (d) 6.9 cm and 3.75 cm. (e) No. (f) Yes, 5 against 11 Hz.

**Close.** The mistake is an old one. A fence of 10 metres with a post every metre has 11 posts. *When something repeats, measure from the beginning of one to the beginning of the next.*

</details>

### Stretch

**11.** *The rule that is far too good.* To find the area under a function, lesson 10.1 takes heights at equal distances h and multiplies each by h. For $$e^{-\pi t^2}$$ with the coarse step h = ½ this gives 1.000007 in place of 1. Why so good?

- (a) Repeat a function g with the period L and add up all copies. By Step 1 the sum has the arrows $$c_n = \hat g(n/L)/L$$. Take t = 0 and show **Poisson's sum**: $$\;L\sum_m g(mL) = \sum_n \hat g\bigl(\tfrac nL\bigr)$$
- (b) Read it as a statement about the rule with the step h. How large is its error?
- (c) Calculate the error for $$e^{-\pi t^2}$$ with h = 1, ½ and ⅓.
- (d) Do the same for $$e^{-\lvert t\rvert}$$ with h = ½. Why is it so much worse?
- (e) Take $$e^{-\lvert t\rvert}$$ and h = 2π. Which sum of the [last lesson](/math/fourier-analysis/the-complex-form/) do you get?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The repeated function at t = 0 is the sum of all g(mL). As a sum of arrows it is $$\sum_n c_n = \tfrac1L\sum_n\hat g(n/L)$$, since every arrow points to the right at t = 0. Multiply by L.

(b) On the left stands the rule with h = L. On the right, the term n = 0 is $$\hat g(0)$$, the true area. *All other terms are the error*: the transform at 1/h, 2/h, … and at the negative ones.

(c) The error is about $$2e^{-\pi/h^2}$$: 0.086 for h = 1, then $$2e^{-4\pi}$$ = 0.000007, then $$2e^{-9\pi}$$ = 10⁻¹². *A step that is three times finer brings eleven more digits.*

(d) The transform is 2/(1 + 4π²f²), and for f = n/h with h = ½ this is nearly h²/(2π²n²). Added over all n on both sides, with 1 + ¼ + 1/9 + … = π²/6, it is h²/6 = 0.042. The rule gives ½ · (1 + 2(0.607 + 0.368 + …)) = 2.0415 in place of 2. The corner at 0 is to blame. It makes the transform fall like 1/f², and so the error falls like h².

(e) On the left stands $$2\pi\left(1 + \frac{2}{e^{2\pi}-1}\right)$$ = 2π coth π. On the right: the sum of 2/(1 + n²) over all n. So the sum of 1/(1 + n²) is π coth π = 3.153, found on a second way.

**Check.** (c) by hand for h = ½: ½(1 + 2(0.455938 + 0.043214 + 0.000851 + 0.000003)) = 1.000006 or 7, as far as six places can tell ✓.

**Answer:** (a) as shown. (b) The transform at all multiples of 1/h except 0. (c) 0.086, 7 · 10⁻⁶, 10⁻¹². (d) 0.042; the corner. (e) Σ1/(1 + n²) = π coth π.

**Close.** So for a smooth function that dies away on both sides, no clever rule is needed. Equal steps are as good as anything. As soon as there is a corner or an end that is cut off, this is over.

</details>

**12.** *A thousand flashes know no more than one.* Let X be a random value with the density p(x). Look at $$\hat p(f)$$.

- (a) Show that $$\hat p(f)$$ is the average of $$e^{-2\pi i fX}$$, that $$\hat p(0) = 1$$, and that no value has a size larger than 1.
- (b) X and Y are independent. What is the transform of the density of X + Y? And that of X/n?
- (c) A lamp turns on a lighthouse, and its flashes fall on the coast with the density 1/(π(1 + x²)). Find its transform without an integral. *Hint: take $$e^{-2\pi\lvert t\rvert}$$ and go there and back.*
- (d) What is the density of the mean of n independent flashes?
- (e) Do the same with n bells of the spread σ around 0. Why is it so different?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The average of any function of X is the integral of this function times p. For f = 0 it is the integral of p, which is 1. And an average of arrows of the length 1 has at most the length 1.

(b) $$e^{-2\pi if(X+Y)}$$ is a product, and for independent values the average of a product is the product of the averages. So the transforms are *multiplied*. And $$e^{-2\pi i f X/n}$$ is the arrow for f/n: the transform of X/n is $$\hat p(f/n)$$.

(c) By Step 5 with a = 2π, the function $$e^{-2\pi\lvert t\rvert}$$ has the transform 4π/(4π² + 4π²f²) = 1/(π(1 + f²)). That is our density. The way back from it leads to $$e^{-2\pi\lvert t\rvert}$$ again. Here there and back differ only in the sign of the exponent, and for a function with a mirror this does not matter. So the transform of 1/(π(1 + x²)) is $$e^{-2\pi\lvert f\rvert}$$.

(d) By (b) it is $$\bigl(e^{-2\pi\lvert f\rvert/n}\bigr)^n = e^{-2\pi\lvert f\rvert}$$. *The n has disappeared.* Two functions with the same transform are the same, so the mean of n flashes has exactly the density of one flash.

(e) A bell with the spread σ has the transform $$e^{-2\pi^2\sigma^2f^2}$$ (Problem 4, with the area 1). For the mean, f becomes f/n, and then comes the power n: $$e^{-2\pi^2(\sigma^2/n)f^2}$$. That is a bell with the spread σ/√n. The difference lies at f = 0. The transform of the bell is *flat* there, and that of the lamp has a *corner*. A corner in the transform is a density that falls only like 1/x². So the giants are to blame, as lesson 14.10 said.

**Check.** Lesson 14.10 found this for 2, 4, 8, … flashes with partial fractions, half a page for each doubling. Here it holds for 3 and for 1,000 as well.

**Answer:** (b) $$\hat p\,\hat q$$ and $$\hat p(f/n)$$. (c) $$e^{-2\pi\lvert f\rvert}$$ again. (d) The same as that of one flash. (e) Spread σ/√n; the transform of the lamp has a corner at 0.

**Close.** Then how does one find the lighthouse? Not with the mean. The median of the places, the one in the middle, gets better with √n as usual.

</details>

**13.** *The upright line.* The last part of the proofs reads a Laplace transform backwards along s = c + 2πif. Learn what c is good for.

- (a) Take $$y = e^{-t}$$ with Y = 1/(s + 1), and c = 0. What does the way back give at t = 0, from −F to F with growing F? Is this right?
- (b) Take $$y = e^{t}$$ with Y = 1/(s − 1), and c = 2. Of which function is 1/(1 + 2πif) the transform? Go back to y.
- (c) Somebody takes c = 0 for the function of (b). Show that 1/(2πif − 1) is the transform of a quite different function: $$-e^{t}$$ for t < 0, and 0 for t > 0.
- (d) What is the rule for c?
- (e) Take the brook of lesson 15.5 without its factor, Y = 1/(s + 1)², with c = 0. Each value of Y is known to 0.00001, and you stop at F = 50. How large can the error of y(t) be? In lesson 15.5 the same small errors made 80.
- (f) Why not choose a large c, to be on the safe side?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\int_{-F}^{F}\frac{df}{1+2\pi if}$$. The imaginary parts of f and −f cancel. What is left is ∫1/(1 + 4π²f²)df = (1/π) arctan(2πF), and this goes to ½. The function jumps at 0 from 0 to 1, and ½ is the middle ✓.

(b) On the line s = 2 + 2πif we have Y = 1/(1 + 2πif). That is the transform of the switched-on decay $$e^{-t}$$. By the formula, y = $$e^{2t}\cdot e^{-t} = e^t$$ ✓.

(c) $$-\int_{-\infty}^0 e^{t}\,e^{-2\pi i f t}\,dt = -\frac{1}{1-2\pi i f} = \frac1{2\pi if-1}$$ ✓. So on this line the same formula Y belongs to a story that lies in the past.

(d) The line must lie *to the right of all poles*. Then the brake $$e^{-ct}$$ is stronger than every growth in y, and what comes back is 0 before the beginning.

(e) The wrong digits: the band is 100 hertz wide, and every arrow has the length 1, so at most 100 · 0.00001 = 0.001. What was cut off: beyond F the size of Y is at most 1/(4π²f²), and both ends together make 2/(4π² · 50) = 0.001. *Together at most 0.002, for every t.* And that is a bound for the worst case.

(f) Everything is multiplied by $$e^{ct}$$ at the end, also the errors. With c = 1 and t = 20 this factor is 485 million, and you are back in the misery of lesson 15.5. Take c only a little to the right of the last pole. Many programs take c such that ct is not larger than about 5.

**Check.** (c) at f = 0: the area of $$-e^t$$ over the past is −1, and 1/(0 − 1) = −1 ✓.

**Answer:** (a) ½, the middle of the jump. (b) The transform of $$e^{-t}$$; y = $$e^t$$. (c) As shown. (d) To the right of all poles. (e) At most 0.002. (f) The errors grow like $$e^{ct}$$.

</details>

## In a paper

Nasim Rahaman, Aristide Baratin, Devansh Arpit, Felix Draxler, Min Lin, Fred A. Hamprecht, Yoshua Bengio and Aaron Courville, "On the Spectral Bias of Neural Networks", Proceedings of the 36th International Conference on Machine Learning, 2019.

**The task.** A large neural network can learn any table by heart, even pure chance. Yet in practice it often finds something sensible and smooth. Why does it prefer the simple? The authors look at the network with the tool of this lesson. They call their finding the **spectral bias**: networks "prioritize learning the low frequency modes".

**The idea.** A network whose neurons calculate r(u) = max(0, u) is a function made of straight pieces. (Each neuron is a line with one corner, and adding and stacking them gives only more corners.) And you know what decides about high frequencies: the worst place of the curve. Here these are the corners. So one can write down the transform of a whole network and see what it can hold.

**Count along.** Take the smallest network that is worth it, with one input and three neurons:

$$f(x) = r(x) - 2\,r(x-1) + r(x-2)$$

It is a tent: 0 up to x = 0, up to the height 1 at x = 1, down to 0 at x = 2. The paper turns with $$e^{-ikx}$$ here, so k counts radians, and k = 2π is one full turn for each unit of x. Integrate by parts twice. What is left is the change of slope J at each corner b. That was the trick of the outlines in the last lesson:

$$\tilde f(k) = -\frac1{k^2}\sum_{\text{corners}} J\,e^{-ikb}$$

The tent has J = 1, −2 and 1 at 0, 1 and 2. That is a square, $$(1-e^{-ik})^2$$. So

$$\tilde f(k) = -\frac{(1-e^{-ik})^2}{k^2} = e^{-ik}\,\frac{4\sin^2(k/2)}{k^2}$$

| k | $$\tilde f(k)$$ |
| --- | --- |
| 0 | 1 |
| π | −0.405 |
| 2π | 0 |
| 3π | −0.045 |

The size falls like 1/k², and this is the main result of the paper in the simplest case: Theorem 1 says $$k^{-2}$$ for one input, and for d inputs $$k^{-d-1}$$ in nearly all directions.

{% include figure.html name="fq-tent" caption="The network of three neurons, and the size of its transform. The dashed curve is 4/k². The transform touches it again and again, and never crosses it." %}

**Work it.** *Who learns how fast?* The paper gives a bound. A simple case can be calculated completely. Let very many neurons have their corners b spread evenly over the axis. The corners stay where they are, and only the heights c(b) are trained. The network still has the error e(x) = E cos kx.

Training makes ½∫e(x)²dx smaller, by going a small step downhill (lesson 13.9). If the height c(b) grows by a little bit, the network grows by this bit times r(x − b), and the error e gets smaller by the same. So ½∫e² falls by the bit times ∫e(x) r(x − b)dx, and this is the slope for c(b). The change of c(b) is

$$\eta\int e(x)\,r(x-b)\,dx$$

with a small step η. Differentiate this twice with respect to b. The corner becomes a kick, and what is left is ηe(b). So the change of c is a function whose second derivative is ηE cos kb, and that is −(ηE/k²) cos kb. (The ends of the axis add a straight line. Leave it out.) *The first passage through the corners has cost k².*

Now the network answers. Its change is the sum of all these heights times r(x − b). Differentiate twice with respect to x, and again only the height at the place x is left. So one more k² goes to the bottom, and one more minus appears:

$$\text{change of } f \;\propto\; \frac{\eta E}{k^4}\cos kx$$

It is the error itself, times a number. So the error shrinks like $$e^{-\text{time}/k^4}$$, up to a constant. *A wave that is twice as fast is learned sixteen times more slowly.* A test with 400 corners gives the ratios 1, 1/16.0, 1/81.0 and 1/256 for the first four cosines.

**What came out.** The authors train a network with 6 layers of 256 neurons on a sum of ten waves with 5, 10, …, 50 swings, all of the same size. The low ones come first. Then they give the high ones up to ten times the size of the low ones, and the low ones still come first. We have repeated the first experiment five times, with a learning rate of 0.0003 (the paper does not name its own).

{% include figure.html name="fq-net" caption="After how many steps does the network have half of each wave? Five runs. The line joins the middle one of the five." %}

The middle run has half of the wave of 5 after 250 steps, of 20 after 4,350, of 50 after 14,800. In a single run the order is not strict: more than once 40 was there before 35. The paper shows means over ten runs. And note the ratio. From 5 to 50 it is about 60, and by our law it would be 10,000. In a real network the corners move too, all layers learn together, and the training method Adam evens out the steps. *The direction of the law is right, and its number belongs to the small case only.*

**Read closely.** Three things.

1. *Two factors that three neurons find.* The paper defines $$\tilde f(\mathbf k) = \int f\,e^{-i\mathbf k\cdot\mathbf x}d\mathbf x$$ and writes for the way back $$(2\pi)^{d/2}\int\tilde f\,e^{i\mathbf k\cdot\mathbf x}d\mathbf k$$. Try it at the top of the tent. There the integral is the area under 4 sin²(k/2)/k², and that is 2π. With the printed factor √(2π) this gives 15.7, and the tent has the height 1. It must be 1/(2π) for each input, as in table B of Problem 5. And Lemma 1 says $$\tilde f = i\sum W\,k/k^2\cdot(\text{piece})$$. For the tent at k = π this gives +0.405. The true value is −0.405, so the i must be −i. (In the proof a minus is lost between (25) and (26).) *Nothing in the paper depends on it, since only sizes are used.* But whoever programs the lemma gets a network that stands on its head.
2. *"At most" is no "equal".* Equation (9) says that the error at the frequency k changes at the rate $$O(k^{-\Delta})$$. The text then says that this "shows that the rate of change of the residual decays with increasing frequency". The O is a bound from above. It says that the fast waves are learned *at most* so quickly. It does not say that the slow ones are quicker. In the same way, the theorem calls its numerator Θ(1), which would mean: neither growing nor vanishing. Our tent has 4 sin²(k/2), and that is 0 at 2π, 4π, …. An O(1) would be right. What shows the bias is the experiment, and a case that is calculated to the end.
3. *A footnote that is worth more than its size.* Footnote 6 warns: "the function $$\sqrt{\lvert x\rvert}$$ is continuous and smooth everywhere except at x = 0, yet it decays as $$k^{-1.5}$$ in the Fourier domain." Where does 1.5 come from? Put x = u/k into $$\int\lvert x\rvert^p e^{-ikx}dx$$. The dx brings 1/k and the power brings $$k^{-p}$$. So the transform is a constant times $$k^{-1-p}$$. For p = 1, a corner, this is 1/k². For p = ½, the root, it is $$k^{-1.5}$$. *One line, and you have a whole ladder of worst places.*

**Four things for a reader.**

- When a paper gives a general formula, run its smallest example through it. Three neurons and one value of k are enough to find a lost sign.
- Watch the letters. In the theory k counts radians ($$e^{i\mathbf k\cdot\mathbf x}$$), and in the experiments it counts swings (sin 2πkz). The "frequency 5" of Figure 1 is k = 31 in Theorem 1.
- Ask of each sentence with an O: from above, from below, or both?
- "Regardless of their amplitudes" was tested for factors up to ten, with one network and one kind of training. That is a good experiment and no law. Before you carry it over, ask: for which network, which training, which range?

## In code

Optional. Nothing later depends on it.

`there` adds up small pieces of a push, turned back. `back` does the same with frequencies. The program tests the first one on the block, and then puts the block together again from more and more waves.

```python
from cmath import exp
from math import pi, sin


def there(g, start, stop, f, steps=2000):
    """The transform of g at f. Outside of start and stop, g is 0."""
    h = (stop - start) / steps
    total = 0
    for k in range(steps):
        t = start + (k + 0.5) * h
        total += g(t) * exp(-2j * pi * f * t) * h
    return total


def back(hat, t, top, steps=2000):
    """Add up the waves from -top to top, at the moment t."""
    h = 2 * top / steps
    total = 0
    for k in range(steps):
        f = -top + (k + 0.5) * h
        total += hat(f) * exp(2j * pi * f * t) * h
    return total


def block(t):
    return 1.0


def block_hat(f):
    return sin(pi * f) / (pi * f) if f else 1.0


if __name__ == "__main__":
    print("   f    added up   formula")
    for f in (0, 0.25, 0.5, 1, 1.5):
        size = abs(there(block, -0.5, 0.5, f))
        print(f"{f:4}   {size:9.4f}   {abs(block_hat(f)):7.4f}")
    print("top     t = 0   t = 0.4   t = 0.5   t = 0.6")
    for top in (1, 3, 10, 100):
        row = [back(block_hat, t, top).real for t in (0, 0.4, 0.5, 0.6)]
        print(f"{top:3}" + "".join(f"{value:10.3f}" for value in row))
```

It prints:

```text
   f    added up   formula
   0      1.0000    1.0000
0.25      0.9003    0.9003
 0.5      0.6366    0.6366
   1      0.0000    0.0000
 1.5      0.2122    0.2122
top     t = 0   t = 0.4   t = 0.5   t = 0.6
  1     1.179     0.657     0.451     0.265
  3     1.066     1.000     0.483     0.011
 10     0.980     0.946     0.495     0.044
100     0.998     0.994     0.499     0.005
```

At t = 0.5 the block jumps, and the waves meet in the middle, whatever you do. Next to the jump, at 0.4 and 0.6, it takes far more waves than in the calm middle until everything is in order. And one thing to watch: within one step the arrow must not turn far. If t is 20 and you add up to 100 hertz in 2,000 steps, it makes two full turns from one step to the next, and the sum is nonsense.

**Your turn.** In lesson 15.5 a program read the brook backwards from values at real s, and with five digits it gave −6.779 for the third day in place of 1.854. The cosine was lost from t = 6 on. Do it again on the line s = c + 2πif, and round every value to five digits before you use it.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
from math import cos, exp as real_exp


def rounded(z, digits):
    """The same number, but known to a few digits only."""
    def cut(x):
        return float(f"{x:.{digits - 1}e}")
    return complex(cut(z.real), cut(z.imag))


def upright(transform, t, c, top=50, digits=5):
    """y(t), from the Laplace transform on the line s = c + 2 pi i f."""
    def line(f):
        return rounded(transform(c + 2j * pi * f), digits)
    return real_exp(c * t) * back(line, t, top, 8000).real


def brook(s):
    """The brook of lesson 15.5 in rain that never ends."""
    return 2.3148 / (s * (s + 1) ** 2)


def swing(s):
    return s / (s * s + 1)


print("day   formula   5 digits")
for t in (1, 2, 3):
    exact = 2.3148 * (1 - (1 + t) * real_exp(-t))
    print(f"{t:3}   {exact:7.3f}   {upright(brook, t, 0.5):8.3f}")
print("  t    cos t   5 digits")
for t in (1, 3, 6, 10):
    print(f"{t:3}   {cos(t):6.3f}   {upright(swing, t, 0.2):8.3f}")
```

It prints:

```text
day   formula   5 digits
  1     0.612      0.612
  2     1.375      1.375
  3     1.854      1.854
  t    cos t   5 digits
  1    0.540      0.539
  3   -0.990     -0.991
  6    0.960      0.960
 10   -0.839     -0.840
```

All three days are right to three places, with five digits. And the cosine is there at t = 10 as well as at t = 1. Nothing was improved in the data. The same function Y was asked other questions. *For real s it is asked for means, and means forget. On the upright line it is asked for one frequency after the other.*

</details>
