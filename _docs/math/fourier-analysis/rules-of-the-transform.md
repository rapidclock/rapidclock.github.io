---
title: "Rules of the Transform"
description: "Quinn finds a tape in the attic. A grandparent tells stories and plays the piano on it, too fast and too high, and nobody knows by how much. But under the voice there is a hum that should be at 50 hertz and is at 61. Here you learn what happens to the waves when something is played later, faster, backwards or louder, when it is multiplied by a swing, or when you take its slope. Six short rules replace nearly every integral. Then comes the question that the last lesson left open: how short and how pure can a tone be at the same time? You choose the slice that a hospital scanner shows, hear what a bat can hear, bring back a voice that somebody has turned upside down, wake a buoy that dreams of waves, and prove why an atom does not fall together. In the paper Dennis Gabor counts how much can be said in a second, and one of his own pictures refutes one of his sentences."
level: Beginner
time: 5 h
math: true
prereqs:
  - /math/fourier-analysis/the-fourier-transform/
  - /math/integral-calculus/integration-by-parts/
next:
  - /math/fourier-analysis/convolution/
---

## The problem

In the attic Quinn finds a tape. On the box is a date, long ago, and a name. A grandparent, whom Quinn never met, plays the piano and tells how it was.

Quinn borrows a machine and listens. Something is wrong. The voice is thin and hurried, like that of a child who is late. The machine is fine. So the recorder must have been slow that day. Perhaps its batteries were weak. A tape that ran slowly past the head is played too fast today.

How much too fast? Nobody is left who knows the voice.

Then Quinn turns the volume up in a pause, and there is a hum. It is on every old recording: the wires in the walls send it into the cable of the microphone. In this country the mains swings 50 times a second. A program shows the waves of the pause, and there is a thin line, at 61 hertz.

{% include figure.html name="rl-tape" caption="The waves in a pause of the tape. The hum is at 61 hertz, with its harmonics at 122 and 183. When it was recorded, it was at 50." %}

That one number is the key to everything else. But what exactly happened to the *other* waves of the tape, those of the voice and of the piano? Must each one be found again with an integral? And there is a second surprise. In the last minute the line begins to climb. The batteries were dying. To follow the line, Quinn cuts the tape into short pieces and looks at each one. And the shorter the pieces are, the thicker the line gets, until it is no line at all.

- What happens to the waves of a function when you do something simple to it: play it later, faster, louder, backwards?
- Can one read off the answer without a new integral?
- How exactly can one know a frequency *at a moment*?

One idea opens the door. *Do not ask what happens to the function. Ask what happens to one single wave.* All the others go the same way.

## Building the idea

### Step 1: Later

Play the tape two seconds later. What happens to one of its waves? It has the same pace and the same size, and it is late. For a turning arrow, being late is the same as being turned back a little. An arrow that turns f times a second is behind by $$f\,t_0$$ turns after a delay of $$t_0$$ seconds:

$$g(t-t_0) \quad\longrightarrow\quad e^{-2\pi i f t_0}\,\hat g(f)$$

You know this from the last lesson. The sizes stay, and only the angles change. Now look at *how* they change. The wave with 1 hertz is turned back by $$t_0$$ turns, the wave with 2 hertz by twice as much, and so on. *A delay is a straight line in the angles.* The steeper the line, the later it is.

{% include figure.html name="rl-later" caption="The arrows of the waves with 0, 1, 2, 3, 4 and 5 hertz. Above, all point the same way. Below, the same push comes a tenth of a second later: each arrow is turned back by a tenth of a turn more than the one before." %}

Old tapes know a trick with this rule. A tape lies on its reel for forty years, and each layer magnetises the next one a little. So one hears the first word of a story twice: very softly, and 1.5 seconds later in earnest. What does this ghost do to the waves? Each wave meets an early copy of itself with the size r, say 0.05:

$$\begin{aligned} &g(t) + r\,g(t+1.5) \\[4pt] &\quad\longrightarrow\quad \bigl(1 + r\,e^{2\pi i f\cdot 1.5}\bigr)\,\hat g(f) \end{aligned}$$

The size of the bracket goes from 1.05 to 0.95 and back, once for every 1/1.5 = 0.67 hertz. *A ripple in a picture of waves is the mark of an echo*, and the distance of the ripples says how late the echo comes.

### Step 2: Faster

Now play the tape faster, by the factor a. The function is g(at): at the moment t you hear what once stood at the moment at. One wave with f swings now swings af times a second. That is all. So whatever was at f is now at af. Or, asked from the other side: what is now at f was before at f/a.

$$g(at) \quad\longrightarrow\quad \frac{1}{\lvert a\rvert}\,\hat g\Bigl(\frac fa\Bigr)$$

Where does the factor in front come from? Use the free check of the last lesson. The value at f = 0 is the area under g. Everything passes a times as fast, so the area is a times as small. ✓

{% include figure.html name="rl-fast" caption="A push and its transform, and the same push played twice as fast. In time it gets half as wide. In frequency it gets twice as wide and half as high." %}

For the tape this means: a = 61/50 = 1.22, and *every* frequency is 1.22 times as high as it was. The A of the piano, 440 hertz, stands at 537. Every hump is also 1.22 times as wide.

And a = −1? That is the tape backwards. The rule says $$\hat g(-f)$$. For a real function the numbers at f and −f have the same size. *So a story and the same story backwards have the same waves with the same sizes.* No meter that shows only sizes can tell them apart, and yet you do not understand a word. Remember this whenever somebody shows you a picture of sizes and says that everything is in it. The order of things is in the angles.

### Step 3: Higher, but not faster

Could one lift the voice without hurrying it? Try to move the whole picture of waves to the right by $$f_0$$. Each arrow then turns $$f_0$$ times a second more than before. So multiply by an arrow that turns with $$f_0$$:

$$e^{2\pi i f_0 t}\,g(t) \quad\longrightarrow\quad \hat g(f-f_0)$$

It is the mirror image of Step 1. There a turn that grows with f made a delay in time. Here a turn that grows with t makes a move in frequency.

In real life one cannot multiply a voltage by an arrow, but by a cosine. The cosine is half an arrow to the left and half an arrow to the right. So the picture appears twice, each at half height:

$$\begin{aligned} &g(t)\cos(2\pi f_0 t) \\[4pt] &\quad\longrightarrow\quad \tfrac12\hat g(f-f_0) + \tfrac12\hat g(f+f_0) \end{aligned}$$

{% include figure.html name="rl-move" caption="A bell, and the same bell multiplied by a wave of 5 swings a second. Its transform splits into two halves, which stand at −5 and 5." %}

The stations on Toni's old dial in the last lesson work like this. Each one multiplies the voice by its own wave, and the voice stands at a new place in the picture, where there is room for it. (Engineers call it **modulation**.)

But for the tape it is no cure, and the reason is worth a moment. Take a tone with the harmonics 200, 400 and 600.

| the tone | 1st | 2nd | 3rd |
| --- | --- | --- | --- |
| original | 200 | 400 | 600 |
| 1.22 times as fast | 244 | 488 | 732 |
| moved by 44 | 244 | 444 | 644 |

*Faster multiplies, moving adds.* After the first the harmonics still stand as 1 : 2 : 3, and the ear hears the same voice, only higher. After the second they do not, and the ear hears a bell of tin, or a robot. The tones of a piano that has been moved are all out of tune with each other.

### Step 4: The slope

What does the slope of a function do to its waves? One arrow $$e^{2\pi i f t}$$ has the slope $$2\pi i f$$ times itself. So

$$g'(t) \quad\longrightarrow\quad 2\pi i f\,\hat g(f)$$

*The slope makes the fast waves loud.* The wave with 100 hertz grows a hundred times as much as the wave with 1 hertz. Going the other way, from the slope to the function, you divide by $$2\pi i f$$, and the slow waves get loud. Both have ruined many measurements, and Problem 8 shows one.

There is one condition, that g has no jumps. At a jump the slope is a kick, and you know the transform of a kick: the height of the jump, times an arrow for its moment. That sounds like an exception, and it is a gift. Take a shape made of straight pieces and differentiate until only kicks are left. Then no integral is needed. The block from −½ to ½ jumps up by 1 at −½ and down by 1 at ½:

$$\begin{aligned} 2\pi i f\,\hat g(f) &= e^{i\pi f} - e^{-i\pi f} \\[4pt] &= 2i\sin\pi f \end{aligned}$$

Divide, and there is sinc f, in one line.

{% include figure.html name="rl-kicks" caption="A tent, its slope, and the slope of the slope. Two steps down there are only three kicks, 1, −2 and 1." %}

### Step 5: No energy gets lost

In lesson 17.2 the heat of a curve was the sum of the heats of its waves. For something that happens once, the sum becomes an integral:

$$\int_{-\infty}^{\infty}\lvert g(t)\rvert^2\,dt = \int_{-\infty}^{\infty}\lvert\hat g(f)\rvert^2\,df$$

So $$\lvert\hat g\rvert^2$$ says how the energy is spread over the frequencies, just as $$\lvert g\rvert^2$$ says how it is spread over time. You can count it on either side, whichever is easier. For the block the left side is 1, without any thinking. So

$$\int_{-\infty}^{\infty}\text{sinc}^2 f\,df = 1$$

Try that with the tools of Stage 10.

{% include figure.html name="rl-energy" caption="The square of the block and the square of its transform. Both tinted areas are 1. Nine tenths of the energy lie in the middle hump, between −1 and 1." %}

### Step 6: The table read from right to left

The way there and the way back differ only in one sign. So if you know that g has the transform h, then you also know the transform of h. It is g, with the time turned round:

$$\hat g(t) \quad\longrightarrow\quad g(-f)$$

Every line of the table counts twice. A block has a sinc as its transform, and so *a sinc has a block*. If you want a push that swings everything between −½ and ½ hertz equally and leaves everything else at rest, here it is. Example 2 needs exactly this in a hospital.

### Step 7: The list, and how to use it

| you do this | the transform becomes |
| --- | --- |
| $$g(t-t_0)$$ | $$e^{-2\pi i f t_0}\,\hat g(f)$$ |
| $$g(at)$$ | $$\frac1{\lvert a\rvert}\,\hat g(f/a)$$ |
| $$e^{2\pi i f_0 t}\,g(t)$$ | $$\hat g(f-f_0)$$ |
| $$g'(t)$$ | $$2\pi i f\,\hat g(f)$$ |
| $$t\,g(t)$$ | $$\frac{i}{2\pi}\,\hat g'(f)$$ |
| $$\hat g(t)$$ | $$g(-f)$$ |

The fifth line is the fourth one seen in the mirror. And of course sums stay sums, and three times g has three times the transform.

Put this beside the four transforms of the last lesson: the block gives sinc f, the switched-on decay gives 1/(a + 2πif), the decay to both sides gives 2a/(a² + 4π²f²), and the bell gives a bell. Then you can build nearly everything. The method is to *peel*. Take

$$g(t) = \text{block}(2t-6)$$

What was done to the block, and in which order? It is tempting to say: twice as fast, and 6 later. But 2t − 6 = 2(t − 3). When t goes from 2.75 to 3.25, the bracket goes from −½ to ½. The block is twice as fast and *3* later:

$$\hat g(f) = \tfrac12\,\text{sinc}\bigl(\tfrac f2\bigr)\;e^{-6\pi i f}$$

*Before you use a rule, write the bracket as a(t − t₀).* A quick look at where the block stands tells you whether you are right.

### Step 8: How much of both?

Now to Quinn's thick line. A piece of the tape that lasts T seconds fills a width of about 1/T. In Step 2 you saw it happen: press it together in time, and it spreads in frequency by the same factor. The product of both widths does not move. But is it the same for every shape? And how small can it be?

To answer this we need a width that is defined for every shape. Take the one of Stage 14. Look at $$\lvert g(t)\rvert^2$$ as a weight that lies along the time axis. It has a middle, and it has a standard deviation, $$\sigma_t$$. The weight $$\lvert\hat g(f)\rvert^2$$ along the frequency axis has the standard deviation $$\sigma_f$$.

| shape | product | times 4π |
| --- | --- | --- |
| bell | 0.0796 | 1 |
| tent | 0.0872 | 1.10 |
| half a swing | 0.0904 | 1.14 |
| decay to both sides | 0.1125 | 1.41 |

The bell wins, and this is no accident of our list. The next section proves for every function at all:

> **The uncertainty relation.** $$\sigma_t\,\sigma_f \;\ge\; \dfrac{1}{4\pi}$$, and only the bell reaches it, moved, stretched or multiplied by an arrow as you like.

(And the block? Its energy falls so slowly, like 1/f², that $$\sigma_f$$ is infinite. The standard deviation is strict with far tails. In everyday life one is less strict and says: *length times width is about 1*.)

{% include figure.html name="rl-tiles" caption="Time to the right, frequency upwards. A tone fills an area. You may make it short and wide or long and narrow, but the area does not get smaller than a certain size." %}

{% include viz.html type="function-plot" family="twins" caption="A shape above, and the size of its transform below. The shape can be played faster, and it can be multiplied by a turning arrow, of which the real part is drawn. Watch the product of the two widths." %}

*Try it:* take the bell and change the speed. Both widths change, and the product does not. Then multiply by a wave: the hump moves, and nothing else happens. Only another shape gives another product. The fourth shape is a bell whose pitch glides. It is a good deal wider than it must be, and Example 3 is about it.

So Quinn cannot have both, a sharp moment and a sharp frequency, and no better program will help. But read the sentence exactly. Three things that it does *not* say cause most of the trouble.

- It does not say that short things are *exactly* so wide. It says *at least*. A long sound can be very wide.
- It does not speak about instruments. It is a fact about functions, like the fact that no side of a triangle is longer than the other two together.
- It does not say how well one can find the *middle* of a hump. If a hump stands alone and is clear, you can point at its top much more exactly than it is wide, as you can point at the top of a round hill. What you cannot do is to see *two* hills when their distance is smaller than their width.

## Where the formula comes from

**The six rules.** Each one is a line or two of Stage 10. *Later:* in $$\int g(t-t_0)\,e^{-2\pi ift}dt$$ put t = u + t₀. The arrow splits into two, and the one with t₀ does not depend on u, so it goes in front. *Faster:* put t = u/a. Then dt = du/a, and the arrow becomes $$e^{-2\pi i(f/a)u}$$. If a is negative, the ends of the integral change places, and that is a second minus sign. So $$\lvert a\rvert$$ stands there and not a. *Multiplied by an arrow:* the two arrows become one, with f − f₀ in the place of f. *Slope:* integrate by parts. The slope goes over to the arrow and brings −2πif with a minus sign in front, and at the ends g is 0. *Times t:* differentiate $$\hat g$$ under the integral. This brings −2πit, so $$\hat g'$$ is the transform of −2πi t g(t). *The mirror:* write the way back, $$g(t) = \int\hat g(f)\,e^{2\pi ift}df$$, give f the name t and t the name −f. There it stands.

**No energy gets lost.** First let g be 0 outside of −L/2 to L/2, and let it repeat with the period L. In the last lesson we found its arrows, $$c_n = \hat g(n/L)/L$$. By the theorem of Parseval (lesson 17.3), the mean of $$\lvert g\rvert^2$$ over a period is the sum of all $$\lvert c_n\rvert^2$$. Multiply by L:

$$\int\lvert g\rvert^2dt = \sum_n \Bigl\lvert\hat g\bigl(\tfrac nL\bigr)\Bigr\rvert^2\cdot\frac1L$$

These are heights times widths, and for large L it looks like the integral that we want. But we need no limit at all. Multiply g by an arrow that turns s/L times a second. This does not change $$\lvert g\rvert$$, so the left side stays. By Step 3 it moves $$\hat g$$ by s/L. So the sum is the same for *every* s, if the places n/L are all moved by s/L together. Then it is also equal to its own mean over s from 0 to 1. And while s goes from 0 to 1, each place walks through the whole gap to its neighbour. All gaps together are the whole line:

$$\int\lvert g\rvert^2dt = \int_{-\infty}^{\infty}\lvert\hat g(f)\rvert^2df$$

A function that never becomes exactly 0 is cut off far out, where hardly any energy is left.

{% include figure.html name="rl-comb" caption="Why the sum is exactly the integral. The comb of places may be moved without changing the sum. While it moves by one gap, it touches every place of the line once." %}

**The uncertainty relation.** By moving g in time and in frequency, put both middles at 0. This changes no width. Write E for the energy, and

$$\begin{aligned} S &= \int t^2\lvert g\rvert^2dt = \sigma_t^2\,E \\[6pt] D &= \int\lvert g'\rvert^2dt = 4\pi^2\sigma_f^2\,E \end{aligned}$$

The second line is Step 4 and Step 5 together: the slope has the transform $$2\pi if\,\hat g$$, and no energy gets lost. *A narrow g needs steep slopes, and steep slopes need high frequencies.* That is the whole idea. Now for the number. Take any real number λ. The square of a size is never negative, so

$$\int\lvert g'+\lambda\,t\,g\rvert^2dt \ge 0$$

Multiply out. The first square gives D and the last one gives λ²S. In the middle stands λt times the slope of $$\lvert g\rvert^2$$. (For a real g it is 2gg′. For a complex one it is the same with the conjugate.) Integrate by parts, with nothing left at the ends:

$$\int t\,\bigl(\lvert g\rvert^2\bigr)'dt = -\int\lvert g\rvert^2dt = -E$$

So for *every* λ

$$S\lambda^2 - E\lambda + D \ge 0$$

A parabola that never goes below zero has at most one zero. By Stage 5 this means E² − 4SD ≤ 0. Put in what S and D are, and E cancels:

$$4\cdot\sigma_t^2\cdot4\pi^2\sigma_f^2 \ge 1 \quad\text{or}\quad \sigma_t\,\sigma_f \ge \frac1{4\pi}$$

When does the equals sign hold? Only if for one λ the square is 0 everywhere, so g′ = −λtg. By [lesson 10.15](/math/integral-calculus/first-differential-equations/) this is the bell. ✓

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Take *one* turning arrow and do to it what you did to the function. Later: it is turned back. Faster: its frequency is multiplied. Times another arrow: the frequencies are added. Slope: it is multiplied by 2πif. That is the list. And for the factor in front, ask for the area. For the uncertainty relation remember one picture and one square: narrow means steep, steep means fast, and $$\lvert g'+\lambda tg\rvert^2$$ is never negative.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The right speed for the tape

Quinn has copied the tape into a computer. The file lasts 37 minutes. The hum stands at 61 hertz until the last minute. In that minute it climbs evenly from 61 to 67.

**Asked.** At which speed must the file be played, and how long is the story then? How can one be sure? And how long should the pieces be with which Quinn follows the hum through the last minute?

**Plan.** The hum gives the factor a, and rule 2 does the rest. For the last minute there are two reasons for a thick line, one that shrinks with the length of the piece and one that grows. Find the length at which they are equal.

**Work.** *The speed.* a = 61/50 = 1.22. Everything on the tape is 1.22 times too fast, so every frequency must be divided by 1.22, and every time multiplied. The story lasts 37 · 1.22 = 45.1 minutes. For the computer this is a single number. The file holds 48,000 values for each second. Tell the program that there are only 48,000/1.22 = 39,344, and voice, piano and hum are all right at once. The voice comes down by

$$12\log_2 1.22 = 3.44$$

half tones, from a hurried child to a grown person.

*A second witness.* One line can lie. In a country where the mains has 60 hertz, 61 would mean a = 1.017, and the tape would be nearly right as it is. So look for something else that is known. The A of the piano is at 537 hertz. Divided by 1.22 this is 440, and pianos are tuned to 440. With 1.017 it would be 528, and no piano is tuned like that. ✓

*The last minute.* The hum climbs by r = 6/60 = 0.1 hertz a second. A piece of the length T is a wave times a block, so its hump is about 1/T wide. But while the piece runs, the hum itself climbs by r · T. The last column shows how wide the hump really is, at half its height. (A small program has added up the arrows.)

| T in s | 1/T | r · T | hump |
| --- | --- | --- | --- |
| 1 | 1.00 | 0.1 | 1.21 |
| 2 | 0.50 | 0.2 | 0.60 |
| 4 | 0.25 | 0.4 | 0.32 |
| 5 | 0.20 | 0.5 | 0.29 |
| 10 | 0.10 | 1.0 | 0.92 |
| 20 | 0.05 | 2.0 | 1.94 |

Short pieces are blurred by their shortness, and long ones by the climbing. Both are equal when 1/T = rT, so at

$$T = \frac1{\sqrt r} = 3.2\ \text{seconds}$$

That is no exact best, but it finds the right region. Between 3 and 6 seconds the hump is never wider than about half a hertz.

{% include figure.html name="rl-glide" caption="The hum of the last minute in pieces of 1, 4 and 20 seconds. The short piece is blurred because it is short, and the long one because the hum climbs meanwhile." %}

With pieces of 4 seconds the hump is 0.32 hertz wide. Compared with 64 hertz that is half a per cent, a tenth of a half tone. And the *middle* of the hump is known better still, since the hum stands alone in the pauses. So at every moment of the last minute Quinn can read the speed, from 1.22 at the beginning to 1.34 at the end, and turn the machine accordingly.

**Close.** Studios that restore old recordings work just like this. Where there is no hum, they look for a very high tone that the recorder itself writes onto the tape. The pattern is worth keeping, because it comes back wherever something changes while you measure it: a pulse, an engine, the voice of a singer. *Make the piece as long as you can, but not so long that the thing has become another one meanwhile.* A good length is one to one and a half times 1/√r, where r is the speed of the change.

### Example 2: Your move. One slice of a head

A hospital scanner is to show one slice of a head, 5 millimetres thick. Inside the magnet each hydrogen nucleus behaves like a small swing. Its pace is proportional to the field: 42.58 megahertz for each tesla. The magnet has 1.5 tesla, so all of them swing with 63.87 megahertz.

Now the scanner makes the field a little stronger from the neck to the crown, by 20 millitesla for each metre. So the pace grows by 852 hertz with each millimetre. Then it gives a short push with radio waves. By Step 4 of the last lesson each swing keeps from a push what its transform holds at the pace of the swing. (This is true as long as the push is weak.)

**Asked.** Which push wakes the nuclei of the slice, all equally, and leaves the neighbours asleep?

**Plan.** Translate millimetres into hertz. Look for a function whose transform is a block. Then use the rules to put it where it is wanted.

- (a) Which frequencies do the nuclei of the slice have, if it lies in the middle of the magnet?
- (b) Which push has a transform that is the same at all these frequencies, and 0 at all others?
- (c) The doctor wants the slice that is 80 millimetres nearer to the crown. Nobody wants to move the patient or the magnet. What do you change?
- (d) Your push has no end. The scanner cuts it off at its second zero on each side. How long does it last? What will happen to the slice?
- (e) Now the slice is to be only 2.5 millimetres thick. Give two ways, and their price.

<details class="check" markdown="1">
<summary>Part (a): from place to pace</summary>

5 millimetres are 5 · 851.6 = 4,258 hertz. So the nuclei of the slice fill a band of the width B = 4,258 hertz around 63.87 megahertz, half of it on each side.

**Answer:** 63.87 MHz ± 2,129 Hz.

**Close.** The sloping field is the whole trick. It writes the place into the pace, and from now on "where" is a question about frequencies.

</details>

<details class="check" markdown="1">
<summary>Part (b): the block in the other column</summary>

By Step 6 a sinc has a block as its transform: sinc t belongs to the block from −½ to ½. We need a block that is B times as wide. Rule 2 with a = B gives

$$\text{sinc}(Bt) \;\longrightarrow\; \frac1B\,\text{block}\Bigl(\frac fB\Bigr)$$

So B sinc(Bt) has the height 1 from −B/2 to B/2. Now move it to 63.87 megahertz: multiply by a cosine with this frequency. Each half of the picture has the height ½, so double the push.

*Free check:* the value at t = 0 is B, and that is the area under the block ✓.

**Answer:** $$2B\,\text{sinc}(Bt)\cos(2\pi f_0t)$$ with $$f_0$$ = 63.87 MHz.

**Close.** The first zero of the push is at 1/B = 0.235 milliseconds. A thin slice needs a slow push.

</details>

<details class="check" markdown="1">
<summary>Part (c): another slice</summary>

80 millimetres further the pace is 80 · 851.6 = 68,128 hertz higher. So multiply by a wave that is so much faster: 63.938 megahertz in place of 63.870. Nothing else changes. Rule 3 moves the block, and with it the slice.

**Answer:** Only the frequency of the radio wave: 63.938 MHz.

**Close.** That is why a scanner shows slice after slice, while nothing in it seems to move.

</details>

<details class="check" markdown="1">
<summary>Part (d): the cut</summary>

The second zero is at 2/B on each side, so the push lasts 4/B = 0.94 milliseconds. To cut is to multiply by a block, and the waves that would have made the edges sharp are gone. So the edges get soft, and beside each edge there is a horn. It is the story of lesson 17.1 with the two sides exchanged.

{% include figure.html name="rl-slice" caption="Above, the push that is cut off hard, and the push that fades out. Below, how strongly the nuclei are woken, against the place in millimetres." %}

Added up numerically: with the hard cut the slice is up to 12 per cent too strong near its edges, and 3.8 millimetres from the middle, already in the neighbour, the nuclei get 7 per cent with the wrong sign. If the push is multiplied by a bell-like brake, $$\tfrac12+\tfrac12\cos(\pi Bt/2)$$, the horns are gone, down to 1 per cent. But the edges have become twice as soft.

**Answer:** 0.94 ms. Soft edges and horns; a gentle end removes the horns and costs sharpness.

**Close.** No push of finite length has a perfect block. That is not the fault of the scanner, as Problem 13 proves. So one leaves a gap between two slices, or takes every second slice first.

</details>

<details class="check" markdown="1">
<summary>Part (e): half as thick</summary>

*First way:* half the band, B = 2,129 hertz. By rule 2 the push then lasts twice as long, 1.88 milliseconds. *Second way:* leave the push alone and make the field twice as steep, 40 millitesla for each metre. Then the same band covers only half the distance.

The first way costs time. Meanwhile the nuclei get out of step, and patients breathe. The second way costs current in the coils, and at some point the coils can do no more.

**Answer:** A push twice as long, or a field twice as steep.

**Close.** Thin in place means narrow in frequency, and that means long in time. *Short, thin and gentle: choose two.*

</details>

### Example 3: Off the usual path. What the bat can hear

A bat looks for moths. One of them sits on a twig, 4 centimetres in front of a wall. The bat calls. Its call lasts 3 milliseconds and glides from 90 kilohertz down to 30.

**Asked.** Can the bat hear that there are two things, a moth and a wall?

**The wrong turn.** In 3 milliseconds sound travels one metre, there and back. So the echo of the wall begins when the echo of the moth has hardly started: 0.08/343 = 0.00023 seconds later. The two lie on top of each other nearly all the time. And with the new rule it seems hopeless to separate them. A sound of the length T has the width 1/T, here 333 hertz. And something with a width of 333 hertz cannot have any detail that is shorter than 3 milliseconds. So the bat hears one long mumble. Two things that are closer than half a metre are one.

But bats catch moths. In the 1970s James Simmons taught bats to choose the nearer of two targets, and they were still right when the difference was about a centimetre.

**What went wrong.** The uncertainty relation says *at least*, and it was read as *exactly*. A sound of 3 milliseconds must be at least about 333 hertz wide. This one is 60,000 hertz wide, because it glides. Length times width is not 1, but 0.003 · 60,000 = 180.

**How to notice.** Listen whether the pitch changes. In a pure tone the length decides about the width. In a glide it does not, and you must measure the width by itself. Then multiply. If the product is near 1, nothing can be done. If it is 180, then there is room for details that are 180 times as short as the sound.

**The right way.** Take the call apart. It has all waves from 30 to 90 kilohertz, and only their *angles* make a long glide of them. The high ones come first, the low ones last. Step 1 says how to repair that: give each wave a delay, by turning it back. Let the high ones wait until the low ones are there. No size changes, and no energy gets lost. Then all waves meet at one moment, and what comes out is a click of about 1/60,000 = 0.000017 seconds.

Do this with what comes back from the twig. The echo of the moth becomes a click, and the echo of the wall becomes a second click, 0.23 milliseconds later. That is 14 times as far as the clicks are long. They stand well apart.

{% include figure.html name="rl-bat" caption="Above: the two echoes, as pitch against time. They overlap nearly everywhere. Below: the same echoes, after each wave has waited for the last one." %}

In distance, the length of the click is

$$\frac{343}{2\cdot60{,}000} = 0.0029\ \text{metres}$$

About three millimetres. Written with letters, *the finest distance is c/(2B)*. The length of the call does not appear.

**Close.** Then why does the bat not simply click? A click of a sixty-thousandth of a second that carries as much energy as the call would need 180 times the power. No throat can do that, and no transmitter likes it. So the call is long because of the energy, and wide because of the detail. Radar does the same, and with it a promise of [lesson 7.7](/math/complex-numbers/trigonometry-from-exponentials/) is kept: *a radar with the band B tells two things apart if their distance is more than about c/(2B), and it does not matter how short its pulse is.* The radar of a car has a band of a gigahertz, and that is 15 centimetres. (What exactly happens in the head of a bat is another question, and people still argue about it.)

## What people get wrong

1. **Taking "higher" for "faster".** A recording that runs too fast is not cured by moving its frequencies, and a radio that is tuned wrongly is not cured by another speed. *How to notice:* look at two harmonics. If their *ratio* is still right, it is the speed. If their *distance* is still right, something was moved.
2. **Reading the bracket in the wrong order.** g(2t − 6) is not 6 late, but 3. *How to notice:* put in the t for which the bracket is 0. There stands the middle.
3. **Losing the factor 1/a or the sign of a delay.** *How to notice:* two tests that take a few seconds. The value at f = 0 must be the area. And a cosine of 1 hertz that comes a quarter of a second later is a sine, so its arrow must have turned to the right, by −90°.
4. **Adding energies that overlap.** A sound and its echo do not have the energies E and r²E together. At some frequencies they help each other, at others they cancel. *How to notice:* energies may be added if at each frequency, or at each moment, one of the two is 0. (They may also be added if the two stand at a right angle to each other, as the sine and the cosine of lesson 17.2 do.) If you are not sure of either, first add the numbers, then square.
5. **Dividing by 2πif without a look at zero.** From the slope you get back every wave except the one with the frequency 0. That is the constant of integration in a new dress. *How to notice:* ask what the slope can know about the mean of the function. Nothing.
6. **Turning "at least" into "exactly".** Short is wide. But long need not be narrow. *How to notice:* say the sentence with "at least" in it, and see whether your conclusion still follows.
7. **Measuring two humps as one.** A real swing has a hump at $$f_0$$ and one at $$-f_0$$. If you calculate the standard deviation of both together, you get their distance and not their width. *How to notice:* the result is about as large as $$f_0$$ itself. Take only the positive half.

## Your turn

Thirteen problems. The first five train the hand, the next five take you out into the world, and the last three ask for more.

### Warm-up

**1.** *A kit of blocks.* The block from −½ to ½ with the height 1 has the transform sinc f. Find these transforms with the rules and without an integral.

- (a) A block from −2 to 2 with the height 3.
- (b) A block from 0 to 1 with the height 1.
- (c) The block from −½ to ½, multiplied by cos 20πt.
- (d) A push that is 1 from 0 to 1, and −1 from 1 to 2. How large is the transform at f = 0 and at f = ½?
- (e) Look at f = 0 in all four. Could you have known it before?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Four times as long, so a = ¼, and rule 2 gives 4 sinc 4f. Times 3: 12 sinc 4f.

(b) The same block, half a second later: $$e^{-\pi if}\,\text{sinc}\,f$$ by rule 1.

(c) 20π = 2π · 10, so the wave has 10 hertz: ½ sinc(f − 10) + ½ sinc(f + 10).

(d) It is the block of (b) minus the same block one second later:

$$\bigl(1-e^{-2\pi if}\bigr)\,e^{-\pi if}\,\text{sinc}\,f$$

At f = 0 the bracket is 0. At f = ½ it is 1 − (−1) = 2, and sinc ½ = 1/(π/2) = 0.637. The size is 1.27.

(e) Yes, it is the area: 12, 1, 0 and 0. In (c) ten whole swings fit into the block, and they cancel. And sinc 10 is 0 ✓.

**Check.** (d) at f = ½ directly: the arrow makes half a turn in the first second and half a turn in the second one. The push changes its sign just when the arrow points the other way. So both seconds help each other, and each gives 2/π = 0.637 ✓.

**Answer:** (a) 12 sinc 4f. (b) $$e^{-\pi if}$$ sinc f. (c) ½ sinc(f − 10) + ½ sinc(f + 10). (d) 0 and 1.27. (e) Yes, the areas.

</details>

**2.** *What does the meter see?* A meter shows only the sizes $$\lvert\hat g(f)\rvert$$ of a song. What does it show if you

- (a) play the song backwards,
- (b) start it 3 seconds later,
- (c) exchange the two wires of the loudspeaker, so that every push becomes a pull,
- (d) play it twice as loud,
- (e) play it twice as fast,
- (f) add a copy of it, equally loud, that comes 1 millisecond later?

And which of the changes can a person hear?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) By rule 2 with a = −1 the transform is $$\hat g(-f)$$, and for a real song this has the same size. *The meter sees nothing.* A person hears it at once.

(b) Only the angles change. The meter sees nothing, and a person hears the same song, later.

(c) The number at each frequency gets the factor −1. The size stays. The meter sees nothing, and with one loudspeaker a person hears nothing either.

(d) All sizes are doubled. Both notice.

(e) All humps go to twice their frequency, are twice as wide and half as high. Both notice.

(f) The factor is $$1+e^{-2\pi if\cdot0.001}$$, and its size goes from 2 to 0 and back every 1,000 hertz. At 500, 1,500, 2,500 hertz the two copies cancel. The meter shows deep notches. A person hears a hollow, metallic sound.

**Check.** (f) At 500 hertz one swing lasts 2 milliseconds. One millisecond is half a swing, so the crest of one copy meets the trough of the other ✓.

**Answer:** (a), (b), (c) the meter shows no change. (d) Twice as high. (e) At twice the frequency, twice as wide, half as high. (f) Notches at 500, 1,500, … hertz. A person hears all except (c) and the mere delay in (b).

</details>

**3.** *The tent, on two ways.* The tent rises from 0 at −1 to 1 at 0 and falls to 0 at 1.

- (a) Its slope is made of two blocks. Which? Find their transform.
- (b) Divide, and show that the tent has the transform sinc² f.
- (c) Do it again with the kicks 1, −2, 1 of Step 4.
- (d) What does the free check at t = 0 say about the area under sinc² f?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The slope is 1 from −1 to 0 and −1 from 0 to 1. The first block has its middle at −½, the second at ½. So its transform is

$$\begin{aligned} &\bigl(e^{\pi if} - e^{-\pi if}\bigr)\,\text{sinc}\,f \\[4pt] &\quad = 2i\sin(\pi f)\,\text{sinc}\,f \end{aligned}$$

(b) Divide by 2πif: sin(πf)/(πf) · sinc f = sinc² f.

(c) Kicks at −1, 0 and 1 give $$e^{2\pi if} - 2 + e^{-2\pi if} = 2\cos2\pi f - 2 = -4\sin^2\pi f$$ together. Divide twice by 2πif, so by −4π²f². Again sinc² f.

(d) The value of the tent at 0 is 1, so the area under sinc² f is 1. By Step 5 we know it from the block as well.

**Check.** At f = 0 the transform is 1, and the tent has the area 1 ✓.

**Answer:** (a) 2i sin(πf) sinc f. (b), (c) sinc² f. (d) It is 1.

</details>

**4.** *Integrals for nothing.* Use Step 5.

- (a) What is $$\int\text{sinc}^4f\,df$$ over the whole line?
- (b) The decay $$e^{-2\pi\lvert t\rvert}$$ has the transform 1/(π(1 + f²)). What is $$\int\frac{df}{(1+f^2)^2}$$?
- (c) A block of 1 second has 0.903 of its energy between −1 and 1 hertz. How much of it lies outside of −10 to 10? *Hint: far out, replace sin² by its mean.*

<details class="check" markdown="1">
<summary>Solution</summary>

(a) sinc² is the transform of the tent (Problem 3). So the integral is the energy of the tent:

$$2\int_0^1(1-t)^2dt = \frac23$$

(b) The energy in time is $$2\int_0^\infty e^{-4\pi t}dt = \frac1{2\pi}$$. In frequency it is 1/π² times our integral. So the integral is π²/(2π) = π/2.

(c) The energy outside is $$2\int_{10}^\infty\frac{\sin^2\pi f}{\pi^2f^2}df$$. The sine squared has the mean ½ and swings much faster than 1/f² changes. So it is about

$$\int_{10}^\infty\frac{df}{\pi^2f^2} = \frac1{10\pi^2} = 0.010$$

One per cent.

**Check.** (b) by hand with f = tan u: the integral becomes ∫cos² u du from −π/2 to π/2, and that is π/2 ✓.

**Answer:** (a) 2/3. (b) π/2. (c) About 1 per cent.

**Close.** One per cent sounds like little. But the size is the root of the energy, and a tenth of the size is well heard. That is why a sound that is cut off hard clicks.

</details>

**5.** *Mean and spread without an integral.* Somebody waits at a counter. The waiting time t in minutes has the density $$e^{-t}$$, for t ≥ 0. Its transform is 1/(1 + 2πif).

- (a) Differentiate the transform twice and find the transforms of $$t\,e^{-t}$$ and of $$t^2e^{-t}$$.
- (b) What does their value at f = 0 mean?
- (c) Afterwards comes a second counter, just like the first. By Problem 12 of the last lesson the sum of both times has the product of the transforms, 1/(1 + 2πif)². Which density is this?
- (d) Find the mean and the standard deviation of the sum.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Rule 5: multiply by t means i/(2π) times the derivative. The derivative of 1/(1 + 2πif) is −2πi/(1 + 2πif)². Times i/(2π) this is 1/(1 + 2πif)². Once more: the derivative is −4πi/(1 + 2πif)³, and times i/(2π) we get 2/(1 + 2πif)³.

(b) The value at f = 0 is the area, so the integral of t times the density, which is the mean: 1. And the mean of t²: 2. *The transform has all mean values stored in its derivatives at 0.*

(c) By (a) it is $$t\,e^{-t}$$.

(d) The mean of the sum is $$\int t\cdot t\,e^{-t}dt$$ and, by (a), equal to the value of 2/(1 + 2πif)³ at f = 0, so 2. For the mean of the square we need $$t^3e^{-t}$$ as well. Once more as in (a): 6/(1 + 2πif)⁴, so 6. The variance is 6 − 2² = 2, and the standard deviation 1.41.

**Check.** Means add: 1 + 1 = 2. For independent times variances add: each has 2 − 1² = 1, together 2 ✓.

**Answer:** (a) 1/(1 + 2πif)² and 2/(1 + 2πif)³. (b) The mean of t and of t². (c) $$t\,e^{-t}$$. (d) 2 minutes and 1.41 minutes.

</details>

### In the wild

**6.** *Faster without a squeak.* On the way to work Remy listens to a book at 1.5 times the speed. The reader talks faster, but the voice is not higher. By rule 2 this cannot be.

- (a) The voice has a fundamental of 120 hertz. Where would it be if the file were simply played faster? How many half tones is that?
- (b) Could the app play it faster and then move everything down with rule 3, so that the fundamental is at 120 again? Look at the first three harmonics.
- (c) In fact the app cuts the sound into pieces of 30 milliseconds. It takes one piece, leaves out the next 15 milliseconds, takes a piece again, and joins the pieces. Why does the pitch stay? How much shorter does the book get?
- (d) The joints must not click. What should the app do, if it may move each cut by a few milliseconds?
- (e) Why does the method work better for a voice than for an orchestra?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** What the app plays is not g(at). The rule is right, and it speaks about another function.

(a) At 180 hertz, 12 log₂ 1.5 = 7.0 half tones higher.

(b) The harmonics are at 180, 360 and 540 hertz. Moved down by 60 they are at 120, 300 and 480. The voice needs 120, 240, 360. The distances are still 180. *Moving cannot repair a stretch.* It sounds like tin.

(c) Inside a piece nothing is stretched. Every swing has its old length, so the pitch stays. In 45 milliseconds of the book 30 are played: the factor is 45/30 = 1.5.

(d) The swings before and after a joint must fit together: the wave must go on where it stopped. The voice repeats every 1/120 = 8.3 milliseconds. So the app may look for the best cut within ±4.2 milliseconds, and there is always one that fits. It also fades one piece into the next.

(e) A voice has *one* fundamental, and all harmonics fit when it fits. In an orchestra many tones with different periods sound together, and no cut fits all of them. And a stroke on a drum may be shorter than the 15 milliseconds that are left out. Then it is gone.

**Check.** (d) A piece of 30 milliseconds holds 3.6 swings of 120 hertz. With pieces of 5 milliseconds not even one swing would fit in, and by Step 8 the hump of each piece would be 200 hertz wide. No pitch would be left.

**Answer:** (a) 180 Hz, 7 half tones. (b) No: 120, 300, 480. (c) The swings inside a piece are untouched; 1.5 times shorter. (d) Cut where the wave goes on smoothly, within ±4.2 ms. (e) One period against many.

</details>

**7.** *The voice that stands on its head.* Old radio telephones had a box against listeners. The voice, from 300 to 3,000 hertz, is multiplied by a wave of 3,300 hertz. Then everything above 3,300 is filtered away.

- (a) Where does a tone of 500 hertz go? Which band does the voice fill afterwards?
- (b) What does it sound like? What becomes of a deep hum, and what of a hiss?
- (c) How do you get the voice back?
- (d) A listener has built such a box, but its wave has 3,250 hertz. What does the listener hear?
- (e) Is the box a good lock? What can one understand even without a second box?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Multiplied by a wave" is rule 3. The picture is moved, twice.

(a) The tone goes to 3,300 − 500 = 2,800 and to 3,300 + 500 = 3,800, each with half its size. The filter removes the second one. A voice from 300 to 3,000 lands on 3,300 − 3,000 = 300 to 3,300 − 300 = 3,000. *It is the same band, with top and bottom exchanged.*

{% include figure.html name="rl-voice" caption="The waves of a voice, before and after the box. The band is the same, and it stands on its head." %}

(b) Like chirping birds in a pipe. A deep hum becomes a high whistle, and a hiss becomes a rumble.

(c) Send it through the same box once more: 3,300 − (3,300 − f) = f. Each time half of the size is lost, so make it four times as loud.

(d) 3,250 − (3,300 − f) = f − 50. All tones are 50 hertz too low. The harmonics 300, 450 and 600 of a voice become 250, 400 and 550. They are still 150 apart, but they are no longer 2, 3 and 4 times 150. That is strange and out of tune, but one can understand it.

(e) No. The key is a single number, and by (d) it need not even be right. And the box changes only *where* the waves are, not *when*. Loudness, pauses and rhythm are still there. Often this is enough to tell who is speaking, and whether they are angry.

**Check.** (c) with 500: 500 → 2,800 → 500 ✓.

**Answer:** (a) To 2,800 Hz; again 300 to 3,000 Hz. (b) High and low exchanged. (c) The same box again, and 4 times as loud. (d) The voice, 50 Hz too low. (e) No.

</details>

**8.** *The buoy that dreams of a swell.* A buoy at sea measures its acceleration and radios the height of the waves. On a calm day it reports waves of 5 metres that come every 100 seconds. Nobody sees them.

- (a) How does one get from the acceleration to the height, for a wave with the frequency f?
- (b) Waves with the size 1.5 metres come every 8 seconds. Which acceleration does the buoy feel?
- (c) The buoy leans slowly to and fro in the current, and its sensor is wrong by 0.02 m/s² for that reason, with a period of 100 seconds. Which height does this pretend?
- (d) What do you advise? (The longest swell of the oceans has a period of about 25 seconds.)
- (e) A colleague does the opposite. They have a satellite receiver that gives the height, with a jitter of 1 centimetre at 5 hertz, and they want the acceleration. What happens?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** From acceleration to height is two integrals, and each one divides by 2πif.

(a) Divide by $$(2\pi if)^2 = -(2\pi f)^2$$. The size is divided by (2πf)², and the minus says that the acceleration is largest downwards when the buoy is at the top.

(b) 2π/8 = 0.785, squared 0.617, times 1.5: 0.93 m/s².

(c) 2π/100 = 0.0628, squared 0.00395. So 0.02/0.00395 = 5.1 metres. *That is the swell of which the buoy dreams.* Compared with a wave of 8 seconds the slow error gets the factor (100/8)² = 156.

(d) Throw away everything slower than about 0.03 hertz, that is, slower than 33 seconds, *before* you integrate. No real swell is lost.

(e) Now the size is multiplied by (2π · 5)² = 987. The centimetre becomes 9.9 m/s², as much as gravity. The fast noise drowns all.

**Check.** (c) backwards: 5.1 · 0.00395 = 0.020 ✓.

**Answer:** (a) Divide by −(2πf)². (b) 0.93 m/s². (c) 5.1 m. (d) Filter below 0.03 Hz first. (e) An error of 9.9 m/s².

**Close.** *Integrating feeds the slow errors, differentiating feeds the fast ones.* So ask of every measuring device what it really measures, and how many slopes or integrals lie between that and what it shows. A phone that is to find out how far it has been moved has the same dream.

</details>

**9.** *Why the deep strings walk.* In an orchestra the violins run and the double basses walk. Two neighbouring half tones differ by 5.9 per cent.

- (a) By how many hertz do they differ near 55 hertz, and near 880?
- (b) How long must a tone last at least, so that the two humps stand apart?
- (c) In a quick piece there are 8 notes in a second. From which pitch on do neighbouring tones stand apart?
- (d) A good bass player can play 8 notes in a second, and one hears each of them. How can that be? *Hint: the string does not make only one wave.*

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two humps, each 1/T wide, are to be told apart. That is the question that the uncertainty relation answers.

(a) 55 · 0.0595 = 3.27 hertz, and 880 · 0.0595 = 52 hertz.

(b) T = 1/3.27 = 0.31 seconds, and T = 1/52 = 0.019 seconds. *The deep tone needs sixteen times as long*, just as its swings are sixteen times as long. It takes 17 swings in each case.

(c) With T = 1/8 second a hump is 8 hertz wide. The difference must be at least that: 0.0595 f = 8, so f = 135 hertz. That is about the C below the middle C of a piano.

(d) A string swings with all harmonics. The fourth one of 55 hertz is at 220, and there the neighbour differs by 13 hertz. The eighth is at 440 and differs by 26. So the *harmonics* stand apart even if the fundamentals do not. And a single tone that stands alone may be found more exactly than its hump is wide. That is the third of the three sentences of Step 8.

**Check.** 1/0.0595 = 16.8, about 17 swings, for every pitch ✓.

**Answer:** (a) 3.3 and 52 Hz. (b) 0.31 s and 0.019 s. (c) From about 135 Hz on. (d) Because of the harmonics, and because the middle of a hump is known better than its width.

</details>

**10.** *The storm that one pulse cannot see.* A weather radar sends pulses with 5.6 gigahertz, so λ = 5.36 centimetres. Each lasts 1 microsecond. Rain sends an echo back. If it comes towards the radar with the speed v, the echo is higher by 2v/λ.

- (a) What is the difference for v = 12 metres a second?
- (b) Can one see this difference in the echo of one pulse?
- (c) How long must one listen to tell two winds apart whose speeds differ by 1 metre a second?
- (d) Then why not simply send a pulse that is so long?
- (e) The radar sends 32 short pulses, one each millisecond, and compares the *angles* of the echoes. How well does it know the place, and how well the speed? Does it break the uncertainty relation?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A place needs a short pulse, a speed needs a sharp frequency. It wants both.

(a) 24/0.0536 = 448 hertz.

(b) No. A pulse of a microsecond is about a million hertz wide. The hump is moved by less than a two-thousandth of its width.

(c) A difference of 1 metre a second makes 2/0.0536 = 37 hertz. So one must listen 1/37 = 0.027 seconds.

(d) In this time light travels 8,000 kilometres, so the pulse would lie over 4,000 kilometres of weather. One would know the speed of the wind very well, and not where it blows.

(e) *Place:* each pulse has 1 microsecond, so 150 metres. *Speed:* all 32 together last 32 milliseconds, and 1/0.032 = 31 hertz are 0.8 metres a second. Nothing is broken. The row of pulses is long, and at the same time it is a million hertz wide. The product is about 32,000. The relation says "at least 1", and it would be very pleased.

**Check.** 0.8 metres a second is finer than the 1 that was asked for ✓.

**Answer:** (a) 448 Hz. (b) No. (c) 27 ms. (d) It would be 4,000 km long. (e) 150 m and 0.8 m/s; no.

**Close.** But something has to be paid. Between two pulses the radar is blind. If an angle grows by a whole turn from one pulse to the next, nobody notices it. This happens for a difference of 1,000 hertz, or 27 metres a second. A storm that comes with 30 then looks like a breeze of 3. This is the subject of a later lesson.

</details>

### Stretch

**11.** *A bell that glides.* Take $$g(t) = e^{-\pi(a+ib)t^2}$$ with a > 0.

- (a) What is its pitch at the moment t? What does b mean?
- (b) The transform of $$e^{-\pi zt^2}$$ is $$\frac1{\sqrt z}e^{-\pi f^2/z}$$ also for a complex z with a positive real part. Find $$\sigma_t$$ and $$\sigma_f$$.
- (c) Show that $$\sigma_t\sigma_f = \frac1{4\pi}\sqrt{1+b^2/a^2}$$.
- (d) A glass delays each wave by its own amount: it multiplies $$\hat g$$ by $$e^{-i\pi\beta f^2}$$. Let a bell without a glide go in, with b = 0. Show that the bell that comes out is longer by the factor $$\sqrt{1+a^2\beta^2}$$.
- (e) The shortest pulses of a laser with the wavelength 800 nanometres last 5 femtoseconds, measured at half of the energy. (One femtosecond is 10⁻¹⁵ seconds.) Then a = 0.0177 per fs². One millimetre of glass has β = 226 fs². How long is the pulse behind it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The angle is −πbt². The pitch is its slope divided by 2π: −bt. So b says by how many hertz the pitch falls in each second.

(b) $$\lvert g\rvert^2 = e^{-2\pi at^2}$$ is a normal curve with $$\sigma_t^2 = \frac1{4\pi a}$$. The real part of 1/z is a/(a² + b²). So $$\lvert\hat g\rvert^2$$ is proportional to $$e^{-2\pi f^2a/(a^2+b^2)}$$, and

$$\sigma_f^2 = \frac{a^2+b^2}{4\pi a}$$

(c) The product of the squares is (a² + b²)/(16π²a²). Take the root. For b = 0 it is the smallest one, and with a strong glide it is as large as you like.

(d) The bell has the exponent −πf²/a. With the glass it is −πf²(1/a + iβ). So 1/z = 1/a + iβ, and

$$z = \frac{a}{1+ia\beta} = \frac{a(1-ia\beta)}{1+a^2\beta^2}$$

Its real part is the new a, and it is smaller by 1 + a²β². The length goes like one over the root of a, and there is the factor.

(e) aβ = 0.0177 · 226 = 4.0. The factor is √(1 + 16) = 4.1, so 21 femtoseconds. *One window, and the shortest pulse of the laboratory is four times as long.* The energy and all the sizes in the picture of waves are unchanged. Only the angles have moved.

**Check.** (a) and (c) together: for large b the width $$\sigma_f$$ is nearly $$b\,\sigma_t$$ and so the pitch glides by so much while the pulse lasts ✓.

**Answer:** (a) −bt; how fast the pitch falls. (b) $$\sigma_t^2 = 1/(4\pi a)$$ and $$\sigma_f^2 = (a^2+b^2)/(4\pi a)$$. (c), (d) as shown. (e) 21 fs.

**Close.** With mirrors that delay the other waves, the pulse can be made short again. It is the same art as with the bat. And a pulse of 5 femtoseconds has no colour. It is about 88 terahertz wide, from deep red at 716 to 907 nanometres, which no eye sees.

</details>

**12.** *Why the atom does not fall together.* The electron of a hydrogen atom is pulled by the nucleus. Its energy at the distance r is −k/r. The closer it comes, the lower it gets, without end. So why does it not fall in? In 1924 Louis de Broglie said that matter is a wave: with f swings per metre belongs the momentum hf. Let ψ be a real wave in space with $$\int\psi^2dV = 1$$. Then ψ² says where the electron is found, and $$\lvert\hat\psi\rvert^2$$ which waves it has.

- (a) The energy of motion is (momentum)²/2m. Use Steps 4 and 5 in three directions to show that its mean is $$\frac{\hbar^2}{2m}\int\lvert\nabla\psi\rvert^2dV$$, with ħ = h/2π.
- (b) Let $$\mathbf e$$ be the arrow of the length 1 that points away from the nucleus. Its divergence is 2/r. Start from $$\int\lvert\nabla\psi+\lambda\psi\mathbf e\rvert^2dV \ge 0$$ and show that $$\int\lvert\nabla\psi\rvert^2dV \ge q^2$$, where q is the mean of 1/r.
- (c) So the whole energy is at least ħ²q²/2m − kq. What is the smallest value of this?
- (d) Put in ħ = 1.055 · 10⁻³⁴, m = 9.11 · 10⁻³¹ and k = 2.307 · 10⁻²⁸ in the usual units. How large is the atom, and how much energy does it take to tear the electron away? (1 eV = 1.602 · 10⁻¹⁹ joules)
- (e) Which ψ has the smallest energy? Say in one sentence why the atom does not fall together.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) First the transform in space. ψ depends on three coordinates. Transform it in the first direction and hold the two others fixed, then in the second one, then in the third. Each time the rules of this lesson hold, and each time no energy gets lost. What comes out depends on three frequencies, one for each direction: a wave with f₁ swings per metre to the right, f₂ to the front and f₃ upwards. Its momentum squared is h²(f₁² + f₂² + f₃²). By Step 4 the slope in the direction 1 has the transform $$2\pi if_1\hat\psi$$. By Step 5 the mean of f₁² is 1/(4π²) times the integral of the squared slope. Add the three directions: h²/(4π²) = ħ² times the integral of $$\lvert\nabla\psi\rvert^2$$. Divide by 2m.

(b) Multiply out: $$\int\lvert\nabla\psi\rvert^2 + \lambda\int\mathbf e\cdot\nabla(\psi^2) + \lambda^2 \ge 0$$. In the middle use the theorem of Gauss, which is integration by parts in space: it becomes $$-\lambda\int\psi^2\,\text{div}\,\mathbf e\,dV = -2\lambda q$$ in the end. So D − 2λq + λ² ≥ 0 for every λ. Take λ = q: D ≥ q².

(c) It is a parabola in q with its lowest point at q = mk/ħ². There the energy is −mk²/(2ħ²).

(d) 1/q = ħ²/(mk) = 5.3 · 10⁻¹¹ metres, a twentieth of a millionth of a millimetre. The energy is −k q/2 = −2.18 · 10⁻¹⁸ joules = −13.6 eV. *That is what one measures.*

(e) Equality needs $$\nabla\psi = -q\,\psi\,\mathbf e$$ everywhere, so ψ falls like $$e^{-qr}$$. And the sentence: *to sit close to the nucleus it must be narrow, narrow is steep, steep means fast waves, and fast waves cost more than the nucleus can pay.*

**Check.** Units of ħ²/(mk): J²s²/(kg · J m) = J s²/(kg m) = m ✓.

**Answer:** (a), (b) as shown. (c) −mk²/(2ħ²), at q = mk/ħ². (d) 5.3 · 10⁻¹¹ m; 13.6 eV. (e) $$e^{-qr}$$; narrow is fast.

**Close.** This is the first reason why the walls, the table and you have a size. (For many electrons together a second law is needed, which Wolfgang Pauli found in 1925.) It is the square of the last section, with one letter changed.

</details>

**13.** *Nothing can end on both sides.* The block ends in time, and its transform goes on for ever. The sinc is the other way round. Could a clever function be exactly 0 outside of some interval in time *and* outside of some interval in frequency?

- (a) Let $$\hat g$$ be 0 outside of −F to F, with $$\int\lvert\hat g\rvert df = M$$. Show with the way back that the n-th derivative of g is nowhere larger than (2πF)ⁿM.
- (b) Conclude with Stage 11 that the Taylor series of g around any point gives the right value at every t.
- (c) Suppose now that g is 0 on some interval, however short. What follows?
- (d) A radio station may not send *anything* outside of its band. A filter should cut off *exactly* at 3,000 hertz. What does (c) say about both?
- (e) The bell $$e^{-\pi t^2}$$ is cut off at t = ±3. How large is the jump there? Is the answer to the whole question then of any importance in practice?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$g(t) = \int_{-F}^{F}\hat g(f)\,e^{2\pi ift}df$$. Each derivative brings a factor 2πif under the integral, with a size of at most 2πF. After n of them, the size is at most (2πF)ⁿM.

(b) The error of the Taylor polynomial of degree n around t₀ is at most

$$\frac{(2\pi F)^{n+1}M}{(n+1)!}\,\lvert t-t_0\rvert^{n+1}$$

A factorial grows faster than any power, so this goes to 0, for every t.

(c) Take t₀ inside the interval. There all derivatives are 0, so the Taylor series is 0. By (b) g is 0 everywhere. *If a function other than 0 has a limited band, it is never silent for a moment.*

(d) A station that keeps to its band exactly would have to have sent for ever and would never be allowed to stop. And an exact filter is a block in the frequencies. Its answer to a kick is a sinc, and a sinc is there *before* the kick comes. No machine can do that.

(e) $$e^{-9\pi}$$ = 5 · 10⁻¹³. So in practice the bell ends on both sides, as far as anybody can measure. "Exactly" is impossible, and "well enough" is easy. The rules for radio stations do not say "nothing" outside of the band. They say how many times weaker.

**Check.** With the block: its transform sinc f is 0 at 1, 2, 3, …, but on no interval ✓.

**Answer:** (a), (b) as shown. (c) g = 0 everywhere. (d) Neither exists exactly. (e) 5 · 10⁻¹³; in practice both ends can be had well enough.

</details>

## In a paper

Dennis Gabor, "Theory of Communication", Journal of the Institution of Electrical Engineers, volume 93, part III, 1946, pages 429 to 457. (Gabor later received the Nobel Prize for the hologram.)

**The task.** A telephone cable carries only a certain band of frequencies. How much can one say through it in a second? Engineers knew by experience that it is proportional to the band, and nobody could trick this law. Gabor wants to see *why*, and he wants to know the smallest piece of a message.

**The idea.** We describe a sound either by its curve or by its waves. The first method knows only moments, the second only frequencies. But we hear both at once: a melody has pitches *and* a rhythm. So draw a plane with time in one direction and frequency in the other. He calls it the diagram of information. A pure tone that never ends is a line in one direction, a click is a line in the other. Every real sound is something in between, a patch with an area. *Then a message is a floor, and the question is how small a tile can be.*

**Count along.** First, how many numbers fit onto the floor? Take a piece of the length τ and make a Fourier series of it. The lines stand 1/τ apart, and each has two numbers, for the sine and for the cosine. So a band of the width B holds Bτ lines and 2Bτ numbers. In his words, "exactly two data per unit time and unit frequency range". One number needs the area ½.

Then he defines the width of a signal. He takes the square of the size as a weight, as in our Step 8. But he puts a factor in front:

$$\begin{aligned} \Delta t &= \sqrt{2\pi}\;\sigma_t \\[4pt] \Delta f &= \sqrt{2\pi}\;\sigma_f \end{aligned}$$

Multiply. By our relation the product is at least 2π/(4π), and there is his formula (1.26):

$$\Delta t\,\Delta f \ge \tfrac12$$

Now one sees what the strange factor is good for. It was chosen so that the smallest tile has just the area that belongs to one number. The tile itself is a bell times a turning arrow, and Gabor calls it a **logon**. If it lasts Δt = 0.05 seconds, it is Δf = 10 hertz wide.

**Work it.** Long before the theorem comes a sentence from the workshop. Take any instrument that can swing, a reed, a string, a needle. After a push it dies away, and when it is driven it answers only near its own pitch. "Decay time × Tuning width = Number of the order one." He suggests to measure both at 10 decibels, that is where a tenth of the energy is left. Is it true, and which number is it?

A tenth of the energy is $$1/\sqrt{10}$$ of the size. The swing dies like $$e^{-t/\tau}$$. So the decay time is

$$\tau\ln\sqrt{10} = 1.15\,\tau$$

By Example 2 of the last lesson the answer at the distance x from its own pitch is proportional to $$1/\sqrt{1+(2\pi x\tau)^2}$$. It has fallen to $$1/\sqrt{10}$$ when 2πxτ = 3, so at x = 0.477/τ. The product is

$$1.15\cdot0.477 = 0.55$$

on one side, and 1.10 if you count both sides. *The τ has disappeared.* A church bell and the reed of a mouth organ obey the same number, and it is of the order one, as he says.

{% include figure.html name="rl-reeds" caption="Three instruments that swing, with decay times of 1, 2 and 4. Each tile is one decay time long and one tuning width high. All three have the same area." %}

**What came out.** In the second part Gabor asks how good an instrument the ear is. He takes measurements of Shower and Biddulph from 1931. They let a tone go up and down twice a second and asked how large the difference must be to be heard:

| pitch in Hz | heard from |
| --- | --- |
| 62.5 | 2.7 |
| 125 | 3.1 |
| 250 | 2.9 |
| 500 | 2.5 |
| 1,000 | 3.0 |
| 2,000 | 4.6 |
| 4,000 | 9.0 |
| 8,000 | 29.5 |

Up to 1,000 hertz it is always about 3 hertz, whatever the pitch. Each pitch lasts a quarter of a second, and 3 · ¼ is 0.75. *Again a number of the order one.* With a finer calculation Gabor concludes that the ear uses nearly half of what the theorem allows.

In 2013 Jacob Oppenheim and Marcelo Magnasco measured again, and gave their article the title "Human Time-Frequency Acuity Beats the Fourier Uncertainty Principle". Their listeners were often better than the limit, "sometimes by more than tenfold". Is the theorem wrong? No. Think of the third sentence of Step 8. The theorem speaks about how wide a hump is, and the listeners were asked where it *is*. The program below does the same trick with a hum.

**Read closely.** Three things.

1. *A formula that fails its own test.* To each signal s(t) Gabor makes a partner σ(t), such that s + jσ has only positive frequencies. (He writes j for i.) So a cosine must get the partner sine. His formula (1.7) is $$\sigma(t) = \frac1\pi\int\frac{s(\tau)}{\tau-t}d\tau$$. Then he says: "To verify equation (1.7) it is sufficient to show that it converts cos ωt into sin ωt and sin ωt into − cos ωt." Do it. With τ = t + u the cosine splits into cos ωt cos ωu − sin ωt sin ωu. The first part is odd after the division by u and gives 0. The second gives −sin ωt, because the integral of sin(ωu)/u is π. *It is minus the sine.* There must be t − τ at the bottom, and the same in (1.8). You can see it in his Figure 1.5 without any integral: a positive hump at 0 has a partner that is positive on the right side. But seen from there, τ − t is negative.
2. *A sentence that its own picture refutes.* The means of t² and f², "and in general all mean values of even order, remain unaltered if the real signal s(t) or its associate, σ(t), is substituted". Take the pair of Figure 1.5 with $$t_0 = 1$$, so s = 1/(1 + t²) and σ = t/(1 + t²). For s the mean of t² is (π/2)/(π/2) = 1 (Problem 4 helps). For σ we have t²σ² = t⁴/(1 + t²)². Far out this goes to 1 and not to 0, so the area under it is infinite. What went wrong? The transform of s is $$\pi e^{-2\pi\lvert f\rvert}$$, and it is not 0 at f = 0. Cut off its left half, and there is a jump. A jump in frequency makes a slow fall in time. The sentence is right for signals that have nothing at 0 hertz, and sounds are of this kind.
3. *The best tile is not allowed.* The partner was invented so that ψ has no negative frequencies at all. But a bell in the frequencies has no end, so a little of it lies left of 0. Within Gabor's own family the value ½ is approached and never reached. If the middle lies three standard deviations from 0, the forbidden part has 0.1 per cent of the energy. For a whistle this is of no importance. For a drum it may be.

**Four things for a reader.**

- Before you compare two uncertainty relations, ask what Δ means. "½", "1/(4π)", "ħ/2" and "about 1" are the same sentence with four kinds of width.
- If a paper tells you how a formula can be tested, do it. A cosine and one minute were enough.
- The examples in the figures are the cheapest test of a general sentence. Run it through them.
- Watch the signs ≃ and ≥. The formula (1.2) of the paper says ΔtΔf ≃ 1 and is a rule of thumb. The formula (1.26) says ≥ ½ and is a theorem. Both are called "identity" there, and neither is one.

{% include figure.html name="rl-pair" caption="The pair of Gabor's Figure 1.5. The hump falls off like 1/t². Its partner falls off only like 1/t, so its mean of t² has no value." %}

## In code

Optional. Nothing later depends on it.

`there` adds up the small arrows of a push, as in the last lesson. The program takes a shape for which nobody has a formula, changes it in four ways, and compares the new transform with what the rule says. Then it measures the two widths of four shapes.

```python
from cmath import exp
from math import pi, sqrt


def there(g, f, start=-8, stop=8, steps=16000):
    """The transform of g at f, added up from small pieces."""
    h = (stop - start) / steps
    total = 0
    for k in range(steps):
        t = start + (k + 0.5) * h
        total += g(t) * exp(-2j * pi * f * t)
    return total * h


def widths(g, start=-8, stop=8, steps=16000):
    """Spread in time and in frequency. The second uses the slope."""
    h = (stop - start) / steps
    energy = square = steep = 0
    for k in range(steps):
        t = start + (k + 0.5) * h
        slope = (g(t + h / 2) - g(t - h / 2)) / h
        energy += abs(g(t)) ** 2
        square += t * t * abs(g(t)) ** 2
        steep += abs(slope) ** 2
    return sqrt(square / energy), sqrt(steep / energy) / (2 * pi)


def odd(t):
    """A shape that nobody has a formula for."""
    return (1 + 0.5 * t) * exp(-t * t - 0.3 * t ** 4).real


if __name__ == "__main__":
    f = 0.4
    tests = {
        "0.3 later": (lambda t: odd(t - 0.3),
                      exp(-2j * pi * f * 0.3) * there(odd, f)),
        "twice as fast": (lambda t: odd(2 * t), there(odd, f / 2) / 2),
        "times an arrow": (lambda t: odd(t) * exp(2j * pi * 1.5 * t),
                           there(odd, f - 1.5)),
        "its slope": (lambda t: (odd(t + 1e-5) - odd(t - 1e-5)) / 2e-5,
                      2j * pi * f * there(odd, f)),
    }
    for name, (new, rule) in tests.items():
        print(f"{name:15} {there(new, f):.5f}   {rule:.5f}")
    shapes = {
        "bell": lambda t: exp(-pi * t * t).real,
        "tent": lambda t: max(0, 1 - abs(t)),
        "both sides": lambda t: exp(-3 * abs(t)).real,
        "gliding bell": lambda t: exp(-pi * (1 + 5j) * t * t),
    }
    print("shape          in time   in freq.   product x 4 pi")
    for name, g in shapes.items():
        a, b = widths(g)
        print(f"{name:13} {a:8.4f} {b:10.4f} {4 * pi * a * b:12.3f}")
```

It prints:

```text
0.3 later       0.19032-0.52367j   0.19032-0.52367j
twice as fast   0.59766-0.12922j   0.59766-0.12922j
times an arrow  -0.00013-0.00334j   -0.00013-0.00334j
its slope       0.63199+1.24964j   0.63199+1.24964j
shape          in time   in freq.   product x 4 pi
bell            0.2821     0.2821        1.000
tent            0.3162     0.2757        1.095
both sides      0.2357     0.4775        1.414
gliding bell    0.2821     1.4384        5.099
```

The last column is the uncertainty relation. Only the bell has 1. The bell that glides is as long as the first one, and five times as wide as it needs to be.

**Your turn.** Make Quinn's last minute: a hum that climbs from 61 to 67 hertz, with noise that is twice as strong. Cut out pieces of 1, 4 and 20 seconds and find the frequency at which each has its highest point. Which length is best? And how exact is it, compared with the width of the hump?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
from math import cos
from random import Random

RATE = 400                      # values in a second
dice = Random(3)
tape = [cos(2 * pi * (61 * t + 0.05 * t * t)) + dice.gauss(0, 2)
        for t in (k / RATE for k in range(60 * RATE))]


def top(middle, length):
    """The frequency at which a piece of the tape has its highest point."""
    first = int((middle - length / 2) * RATE)
    piece = tape[first:first + int(length * RATE)]
    best = (0, 0)
    for step in range(59 * 50, 69 * 50 + 1):
        f = step / 50
        turn, arrow, total = exp(-2j * pi * f / RATE), 1, 0
        for value in piece:
            total += value * arrow
            arrow *= turn
        best = max(best, (abs(total), f))
    return best[1]


print("second   true hum    1 s     4 s    20 s    speed")
for middle in (10, 20, 30, 40, 50):
    found = [top(middle, length) for length in (1, 4, 20)]
    print(f"{middle:5} {61 + 0.1 * middle:10.2f}",
          "".join(f"{f:8.2f}" for f in found), f"{found[1] / 50:7.3f}")
```

It prints:

```text
second   true hum    1 s     4 s    20 s    speed
   10      62.00    61.84   62.02   62.50   1.240
   20      63.00    62.86   62.98   62.28   1.260
   30      64.00    63.94   64.00   64.08   1.280
   40      65.00    64.94   65.00   64.24   1.300
   50      66.00    65.92   66.00   66.68   1.320
```

The pieces of 4 seconds find the hum to two hundredths of a hertz, in noise in which no eye would see it. Their hump is 0.32 hertz wide. *That is the difference between finding a top and separating two of them.* With 20 seconds the hump is flat, and its highest point may be anywhere. With 1 second there is not enough hum to stand clear of the noise.

</details>
