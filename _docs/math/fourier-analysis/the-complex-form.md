---
title: "The Complex Form"
description: "An old fan hums and does not turn. Push it, and it runs, in whichever direction you push. The answer is hidden in a swing: it is two arrows that turn against each other, and the fan runs after one of them. In this lesson every wave becomes a turning arrow. Then one number says how large a wave is and where it starts, one formula finds them all, and whatever a wall, a pan or an artery does to a curve is one multiplication for each arrow. With that you find out why blood flows although the heart rests two thirds of the time, when a swimmer can cross a strait where the water never stands still, how a shaft scrapes its ring although both instruments call it safe, how things that turn cut a flat side, and why one eye sees black in a cinema glass before a mirror. The paper describes the outline of anything with arrows, and you find the angle that it gets wrong."
level: Beginner
time: 5 h
math: true
prereqs:
  - /math/fourier-analysis/finding-the-coefficients/
  - /math/complex-numbers/trigonometry-from-exponentials/
  - /math/complex-numbers/rotating-arrows/
next:
  - /math/fourier-analysis/the-fourier-transform/
---

## The problem

Jules finds an old table fan in the attic and plugs it in. It hums, and it does not turn. Is it stuck? Jules pulls the plug and turns the blades by hand. They move easily.

So once more. It hums. Now Jules gives a blade a push, with the handle of a wooden spoon and not with a finger. The fan begins to turn, slowly, then faster and faster, and after a few seconds it runs as if it were new.

Jules switches it off, waits, and pushes it *the other way*. Now it runs the other way round, just as fast, and blows the air backwards.

{% include figure.html name="ta-fan" caption="The motor of the fan from the front. The coil has two halves, one on each side, and the current makes a magnetic field between them. It points to the right, to the left, to the right, and never anywhere else." %}

How can a motor have no opinion about its direction? In it there is a coil of wire. The current from the socket changes its direction to and fro, 50 times a second. So the magnetic field in the middle points to the right, then to the left, then to the right. You can look at it as long as you like: nothing in there turns. *The field only swings. Who turns the fan?*

So here are the questions:

- Where in a swing is a turning hidden?
- What is broken in this fan, and what would the missing part do?
- In the [last lesson](/math/fourier-analysis/finding-the-coefficients/) each wave needed two numbers, one for the cosine and one for the sine, and the constant had a rule of its own. Is there a form with *one* number for each wave, and with one rule for all?

One idea answers all three. *Calculate with turning arrows instead of waves.*

## Building the idea

### Step 1: In every swing there are two arrows

Let the field swing along the real axis with the strength B cos ωt. In lesson 7.7 you took a cosine apart into two arrows:

$$B\cos\omega t = \frac B2\,e^{i\omega t} + \frac B2\,e^{-i\omega t}$$

Each arrow has half the size. One turns to the left, against the clock. The other one turns to the right, with the clock, at the same speed. Above the line and below it they cancel, so the sum never leaves the line.

{% include figure.html name="ta-two" caption="One swing in five moments. The two thin arrows turn against each other. The thick one is their sum, and it only swings." %}

In lesson 7.7 this was a trick that makes calculating easier. The fan says that it is more. If something can hold on to one arrow and ignore the other one, then both are really there.

The second arrow has the number −ω in the exponent. People call that a **negative frequency**, and many readers stumble here. Less than no swings a second, what should that be? It is nothing strange. *It is an arrow that turns the other way.* A swing has no direction, so its frequency has no sign. A turning arrow has a direction, and the sign says which.

### Step 2: Who turns the fan

A magnetic field that turns drags a piece of metal along, a little like a spoon that drags the tea. (The changing field drives a current in the metal, as in lesson 16.7, and the current feels the field.) How strong is the pull? That depends on how far the metal *lags behind*. If it turns as fast as the field, it notices no change, and there is no pull. If it lags behind a little, the pull is strong. If it lags behind a lot, the pull is weak again, because the currents then come too late. A usual model is

$$\text{pull} = \frac{2ms}{s^2 + m^2}$$

where s is the lag as a share of the speed of the field, and the pull is strongest at the lag m. Take m = 0.3.

Now let two arrows pull at the same fan, one to the left and one to the right. The fan turns to the left with the share v of their speed. Behind the first arrow it lags by 1 − v. Seen from the second one it runs the wrong way, so there the lag is 1 + v.

| speed v | lags | along | against | left over |
| --- | --- | --- | --- | --- |
| 0 | 1 and 1 | 0.55 | 0.55 | 0 |
| 0.1 | 0.9 and 1.1 | 0.60 | 0.51 | 0.09 |
| 0.7 | 0.3 and 1.7 | 1.00 | 0.34 | 0.66 |

*At rest both pull equally, and the fan hums and stays.* Give it a small push, and it comes a little closer to one arrow and gets further away from the other. The difference is small, but it pulls in the direction of the push. So the fan gets faster, the difference grows, and soon it runs after its arrow while the other one rushes past nearly without effect. Push it the other way, and the two arrows change their parts.

{% include figure.html name="ta-pull" caption="The two pulls, and what is left of them, for each speed. Positive means to the left. At rest nothing is left. A fan that already turns to the left is pulled on to the left, and one that turns to the right is pulled to the right." %}

### Step 3: Throw one arrow away

A good fan should start alone. Then one of the two arrows has to go. How do you take away an arrow that is hidden in a swing?

With a second swing. Put a second coil at a right angle to the first. Its field swings along the direction i. And give it a current that comes a quarter of a period later, so B cos(ωt − 90°) = B sin ωt. Both together make

$$B\cos\omega t + i\,B\sin\omega t = B\,e^{i\omega t}$$

You know this line. *It is Euler's formula, made of copper.* The sum of two swings is one arrow of constant length that turns, and there is no second one. Look at what happened to the arrows. The second coil alone gives

$$i\,B\sin\omega t = \frac B2\,e^{i\omega t} - \frac B2\,e^{-i\omega t}$$

The left-turning arrows of both coils add up. The right-turning ones cancel.

{% include figure.html name="ta-second" caption="Two coils at a right angle, the second one a quarter of a period later. Each field only swings. Their sum turns and keeps its length." %}

In a fan like this one, the part that makes the second current come earlier or later is a capacitor. It costs little, and it dries out with the years. Then the second coil gets nothing, one swing is left, and you have Jules's fan. (Changing it is a job for somebody who knows how to do it. A capacitor can keep its charge after the plug is out.) Motors with a turning field were found in the 1880s by Galileo Ferraris and Nikola Tesla, independently of each other, and most of the large motors of the world work like this.

### Step 4: A list of arrows

Now do for every curve what we did for the fan. A wave with n swings is $$a_n\cos nx + b_n\sin nx$$. Write both with arrows, and collect what turns to the left and what turns to the right:

$$\frac{a_n - i\,b_n}2\;e^{inx} \;+\; \frac{a_n + i\,b_n}2\;e^{-inx}$$

Call the first number $$c_n$$ and the second one $$c_{-n}$$. The constant $$a_0/2$$ is an arrow too. It has n = 0, so it does not turn, and we call it $$c_0$$. Then every sum of waves is

$$f(x) = \sum_{n=-\infty}^{\infty} c_n\,e^{inx}$$

This is the **complex form of the Fourier series**. It is the same sum as before, in a shorter dress. The n runs over all whole numbers, also the negative ones, and there is no special rule for the constant.

What does one number $$c_n$$ say? Take the three lobes of the last lesson, with $$a_3 = 32$$ and $$b_3 = 24$$. So $$c_3 = 16 - 12i$$.

- **Its length** is $$\sqrt{16^2 + 12^2} = 20$$. That is one of two arrows, so the wave has the size 40.
- **Its angle** is −36.9°. At the start the arrow points 36.9° below the axis. In one turn of the shaft it makes three turns, so it points straight to the right when the shaft has turned by 36.9°/3 = 12.3°. There is the first lobe.

*One number says how high the wave is and where it starts.*

{% include figure.html name="ta-list" caption="The arrows of the shaft, by their length. To the right those that turn to the left, to the left those that turn to the right. For a real curve the picture has a mirror in the middle." %}

And the negative half of the list? If f is real, then $$c_{-n}$$ is the mirror image of $$c_n$$:

$$c_{-n} = \overline{c_n}$$

You can see it above: only the sign in front of i is different. So for a real curve the negative half says nothing new. But it has to be there. One arrow alone would leave the real line, and only its mirror image brings the sum back.

### Step 5: Make it stand still

How do we find $$c_n$$ if we have only the curve? In the last lesson the rule was: multiply by the wave, take the mean, double it. With arrows you can see what happens.

Suppose f is a sum of arrows, and you want number 3. They all turn at the same time, so how do you catch one? *Turn the paper.* Let the paper turn to the right, three turns in a period. Then arrow number 3 stands still. Number 5 still turns to the left, with two turns. Number 0, which stood still before, now turns to the right with three. All the others make whole turns, so their mean is 0. *Only what stands still survives the mean.*

To turn the paper is to multiply by $$e^{-i3x}$$. So

$$\begin{aligned} c_n &= \text{mean of } f(x)\,e^{-inx}\\[6pt] &= \frac{1}{2\pi}\int_0^{2\pi} f(x)\,e^{-inx}\,dx \end{aligned}$$

One formula, for positive n, for negative n and for 0. And nothing has to be doubled. Where did the doubling go? A wave is two arrows, and here you ask for one.

Try it with the twelve readings of the shaft. For n = 3 and steps of 30°, the factor $$e^{-i3\theta}$$ is 1, −i, −1, i, and so on. The readings 63, 43, −31, −39, 8, … give

$$63 - 43i + 31 - 39i + \dots = 192 - 144i$$

Divide by 12: $$c_3 = 16 - 12i$$. *One calculation, and both numbers are there at once.*

{% include figure.html name="ta-still" caption="The curve of the shaft on a paper that turns. Left with three turns: the path stays on one side, and its mean lies away from the middle. Right with four turns: it goes round and round, and the mean is in the middle." %}

The block of the last lesson, which is on for the share d of the period, now takes one line:

$$c_n = \frac1{2\pi}\int_{-\pi d}^{\pi d} e^{-inx}\,dx = \frac{\sin n\pi d}{n\pi}$$

and $$c_0 = d$$. The theorem of Parseval becomes shorter too:

$$\text{mean of } \lvert f\rvert^2 = \sum_{n=-\infty}^{\infty} \lvert c_n\rvert^2$$

There is no ½ and no $$a_0^2/4$$ any more. Every arrow counts with the square of its length, and that is all. (The old term ½(aₙ² + bₙ²) is $$2\lvert c_n\rvert^2$$, once for each of the two arrows.)

### Step 6: What a machine does to an arrow

A shorter dress alone would not be worth a lesson. Here is the real reason why everybody works with arrows. *Whatever you do to a curve is simple for an arrow.*

**It comes later.** Replace x by x − s. Then

$$c_n\,e^{in(x-s)} = e^{-ins}\,c_n \cdot e^{inx}$$

The arrow is turned back by the angle ns. With waves you would need lesson 6.8, and the cosine part and the sine part would get mixed.

**Its slope.** The derivative of $$e^{inx}$$ is $$in\,e^{inx}$$. So $$c_n$$ becomes $$in\,c_n$$: a quarter turn ahead, and n times as long.

**Its integral.** Divide by in. (For n = 0 that is impossible, and there is a reason: a constant that is added up grows without end, and is no longer periodic.)

What do these have in common? *They do not look at the clock.* Give the same curve an hour later, and you get the same answer an hour later. And they work on each part of a sum alone. A wall that lets sound through is like that, a loudspeaker, a pan on the stove, an artery. For all of them the same is true, and the next section proves it in a few lines: *each arrow is multiplied by a number of its own.*

$$\boxed{\;c_n \;\longrightarrow\; H_n\,c_n\;}$$

In lesson 7.9 you met this for one single swing. Now it is true for every curve that repeats, because every such curve is a list of arrows.

One machine turns up again and again: a store that fills and runs empty, and that loses the more the fuller it is, in proportion. A warm room, a lake with something dissolved in it, a capacitor behind a resistor. (Not a tank with a hole. There the outflow goes with the root of the height.) It follows the equation τ y′ + y = f. With arrows, y′ becomes a multiplication by inω, if the period is 2π/ω. With this the equation is $$(1 + in\omega\tau)\,y_n = f_n$$ for each n. So

$$H_n = \frac{1}{1 + in\omega\tau}$$

*A differential equation has become a division.* In Step 6 of lesson 15.2 you found this number for one single wave. Now one list of such numbers answers for every curve that repeats.

{% include figure.html name="ta-machine" caption="What such a store does to three arrows, here with ωτ = 1. Each one gets shorter and is turned back. The faster an arrow turns, the more it loses." %}

### Step 7: When both arrows are free

Up to now the curves were real, and $$c_{-1}$$ had to be the mirror image of $$c_1$$. But a point can also move in a plane: the tip of a bicycle pedal, a ship at anchor, the field in a motor. Put its two coordinates into one number, z(t) = x(t) + iy(t). Now x and y are free, and so are $$c_1$$ and $$c_{-1}$$. What do two such arrows draw?

$$z(t) = c_1\,e^{it} + c_{-1}\,e^{-it}$$

They turn against each other. So in each turn there are two moments when they point the same way. Then the point is far out, at the sum of the lengths. And there are two moments when they point in opposite ways. Then it is close, at the difference. In between it draws an ellipse.

{% include figure.html name="ta-ellipse" caption="Two arrows that turn against each other draw an ellipse. When they point the same way, the point is at the end of the long axis. When they are opposite, it is at the end of the short one." %}

You can read off everything:

- **The long half axis** is $$\lvert c_1\rvert + \lvert c_{-1}\rvert$$. The short one is the difference of the two.
- **The direction of turning** is that of the longer arrow.
- **The long axis** lies in the middle between the two directions in which the arrows start.

If one arrow is missing, it is a circle. If both are equally long, the short axis is 0, and we have a swing along a line. *Circle, ellipse and line are one family, and two numbers say which.* And if the capacitor of a fan is tired but not dead, the field draws an ellipse, and the fan starts, but weakly.

{% include figure.html name="ta-four" caption="Four pairs. The lengths of the left-turning and the right-turning arrow stand below each. The small arrow on the curve says which way the point goes." %}

### Step 8: Draw with arrows

Walk around any closed curve, again and again. Then z(t) is periodic, so it is a sum of turning arrows. Put them one onto the end of the other. The first one turns once in a round, the next one three times, the next one five times, some to the left and some to the right, and the last tip draws your curve.

For a square only the numbers 1, −3, 5, −7 and so on are needed, and their lengths are as 1 to 1/9 to 1/25 to 1/49. Problem 5 shows why.

{% include figure.html name="ta-square" caption="A square from arrows: one, two and four of them." %}

{% include viz.html type="function-plot" family="arrowchain" caption="A chain of turning arrows and the curve that its tip draws. The number of arrows and the moment are yours." %}

*Try it:* take the square with one arrow, then with two. Then choose the bottle. With two arrows you see the ellipse of Step 7. Move the time slowly, and watch the first two arrows turn against each other.

## Where the formula comes from

**One integral instead of four.** The last lesson needed a table: cosine times cosine, sine times sine, sine times cosine, equal n and different n. With arrows there is one line. An arrow that makes k turns has the mean

$$\frac1{2\pi}\int_0^{2\pi} e^{ikx}\,dx = \begin{cases} 1 & \text{if } k = 0\\[4pt] 0 & \text{if } k = \pm1, \pm2, \dots \end{cases}$$

For k = 0 the arrow stands still and is 1. For any other whole k the integral is $$(e^{2\pi ik} - 1)/(ik)$$, and $$e^{2\pi ik}$$ is 1. Now multiply $$f = \sum c_m e^{imx}$$ by $$e^{-inx}$$. Arrow number m becomes $$c_m e^{i(m-n)x}$$. Its mean is 0 for each m, except for m = n, where it is $$c_n$$. That is the formula.

**It is the same sum as before.** Take the arrows from −N to N together. Then the pairs n and −n are the waves up to N of the last lesson, number for number. So everything that we proved there stays true: no heat gets lost, without a jump the sum is f(x), and at a jump it is the middle. One warning belongs to it. Add the arrows *in pairs*. If you add all positive ones first, then at a jump that part alone may run off to infinity.

**Why every machine is a list of numbers.** Let M be a machine that turns a curve into a curve. We need two things. It is linear, as in lesson 12.4: it works on each part of a sum alone, and a number in front stays in front. (A real machine takes no i. Give it the cosine and then the sine, and add the second answer times i.) And it does not look at the clock: if the curve comes later by s, the answer comes later by s, and otherwise nothing changes.

Give it one arrow, $$e^{inx}$$, and call the answer g(x). Now give it the same arrow later by s. On the one hand the answer must be g(x − s). On the other hand $$e^{in(x-s)}$$ is only the old arrow times the number $$e^{-ins}$$, so the answer is that number times g(x):

$$g(x - s) = e^{-ins}\,g(x)$$

This holds for every x and every s. Take s = x. Then it says $$g(0) = e^{-inx}g(x)$$, or

$$g(x) = g(0)\,e^{inx}$$

*The answer is the same arrow, times a number.* We know nothing about what is inside the machine, and still we know this. That is why arrows are the right pieces, and not blocks or slanted lines. A block that goes through a wall is no longer a block.

**The ellipse.** Let the two arrows have the lengths p and q and start at the angles α and β. Lesson 7.7 has the method: take out the middle. With $$\psi = \tfrac12(\alpha + \beta)$$ and $$\theta = \tfrac12(\beta - \alpha)$$ you get

$$z = e^{i\psi}\left(p\,e^{i(t-\theta)} + q\,e^{-i(t-\theta)}\right)$$

Inside the bracket the real part is (p + q) cos(t − θ), and the imaginary part is (p − q) sin(t − θ). That is an ellipse with the half axes p + q and p − q that lies straight, and the factor in front turns it by ψ. The point is at the end of the long axis at t = θ. If q is larger than p, the imaginary part changes its sign, and the point goes round the other way.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** A swing is two arrows of half the size that turn against each other. Which arrow is in the curve? Turn the paper back until it stands still, and take the mean. Why does nothing have to be doubled? Because you ask for one arrow of the two. What does a machine do to it? If it does not look at the clock, it multiplies it by a number: later turns it back, a slope brings in, a store divides by 1 + inωτ. And two free arrows draw an ellipse: add the lengths, subtract the lengths, take the middle of the angles.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The heart rests, and the blood flows

A heart pushes blood into the aorta for a third of the time. For the other two thirds its valve is shut. And yet the pressure never falls to 0, and in the thin vessels the blood flows evenly. How does the body do that?

The aorta is elastic. While the heart pushes, it gets wider and takes in blood. While the heart rests, it draws together and hands the blood on. (In the 18th century Stephen Hales, who was the first to measure blood pressure, already saw this, and fire engines of the time had a chamber of air for the same purpose. In 1899 Otto Frank made a theory of it.)

Here are round numbers for a person at rest. The heart beats every 0.8 seconds and pushes out 75 millilitres in the first third of the beat. The vessels resist with R = 1.0 mmHg for each millilitre a second. With this resistance, the elastic aorta empties with the time constant τ = 1.5 seconds. In an old person it is stiff and stores only half as much, so τ = 0.75 seconds.

**Asked.** Between which values does the pressure swing? And what does a stiff aorta change?

**Plan.** The flow out of the heart is a block. The aorta is a store of Step 6: the pressure p follows τp′ + p = R · flow. With R = 1.0 the flow and its pressure have the same numbers. Take the block apart into arrows, multiply each one by H, and put the waves together again.

**Work.** *The flow.* 75 millilitres in 0.8/3 = 0.267 seconds are 281 millilitres a second, and then nothing. The mean is 75/0.8 = 93.75. So the mean pressure is 93.75 mmHg, because the arrow with n = 0 has H = 1.

*The arrows of the block*, with d = ⅓: $$c_n = 281\,\sin(60^\circ n)/(n\pi)$$. A wave is two arrows, so its size is $$2\lvert c_n\rvert$$. For n = 1 this is 155, for n = 2 it is 77.5, for n = 3 it is 0.

*What the aorta does.* With ω = 2π/0.8 = 7.85 we have ωτ = 11.8. The factor for n = 1 is 1/(1 + 11.8i). Its length is 1/11.8, and its angle is −85°. For n = 2 the length is 1/23.6.

| n | flow | divided by | pressure |
| --- | --- | --- | --- |
| 0 | 93.75 | 1 | 93.75 |
| 1 | 155 | 11.8 | 13.1 |
| 2 | 77.5 | 23.6 | 3.3 |
| 3 | 0 | 35.4 | 0 |

*A flow that swings by more than its own mean becomes a pressure that swings by a seventh of it.* And the fast waves are hit twice: they are smaller from the beginning, and they are divided by more.

{% include figure.html name="ta-heart" caption="Above, what comes out of the heart. Below, the pressure in the aorta for an elastic one and for a stiff one. The mean is the same." %}

The curve of all waves together goes from 78 up to 111. (You can check this without waves. While the heart rests, the pressure falls by the factor $$e^{-0.533/1.5} = 0.70$$, and 111 · 0.70 = 78 ✓.)

*The stiff aorta.* Now ωτ is only 5.9, so the first wave has the size 155/5.97 = 26, twice as much. The pressure swings between 63 and 128.

**Close.** The heart pushes the same blood, and the mean is the same. But the upper value has risen from 111 to 128, and the lower one has *fallen* from 78 to 63. That is what doctors often find in old people: a high upper value beside a low lower one. If you look only at the lower value, you would think that everything has got better. And the angle of −85° says that the first wave of the pressure is highest nearly a quarter of a beat after the middle of the push. Together with the other waves the top lies at the end of the push.

What does the model leave out? A real aorta is long. The pressure runs along it as a wave, comes back from the branches, and gives the curve a second small hill. The number H then belongs to a longer calculation. But it is still *one number for each arrow*.

### Example 2: Your move. A strait without slack water

Aldern wants to swim across a strait between two islands. In a harbour the tide runs in, stands still for a moment, and runs out again. "So wait for the moment when it stands still," everybody says. But in the open sea the current does something else. An institute has measured it here, in metres a second, east and north:

$$\begin{aligned} u &= -0.06\cos\omega t + 0.52\sin\omega t\\[4pt] v &= \phantom{-}0.92\cos\omega t + 0.36\sin\omega t \end{aligned}$$

One round takes 12.42 hours, and t = 0 is at noon.

**Asked.** When is the current weakest, how strong is it then, and where does it flow?

**Plan.** Put both into one number, z = u + iv. Find the two arrows. They tell everything.

- (a) Show that a pair (a cos ωt + b sin ωt) + i(c cos ωt + d sin ωt) has the arrows $$c_1 = \tfrac12\left((a + d) + i(c - b)\right)$$ and $$c_{-1} = \tfrac12\left((a - d) + i(c + b)\right)$$.
- (b) Calculate both arrows for the strait, with length and angle.
- (c) How fast is the current at most, how fast at least, and in which direction does it turn?
- (d) At what time is it strongest, and at what time is it weakest?
- (e) Aldern swims at 0.9 metres a second. What is your advice?

<details class="check" markdown="1">
<summary>Part (a): collect the arrows</summary>

z = (a + ic) cos ωt + (b + id) sin ωt. By Step 4, cos ωt gives half to each arrow, and b sin ωt gives −ib/2 to the left-turning one and +ib/2 to the other. So $$c_1$$ is half of (a + ic) − i(b + id) = (a + d) + i(c − b), and $$c_{-1}$$ is half of (a + ic) + i(b + id) = (a − d) + i(c + b).

**Answer:** As stated.

</details>

<details class="check" markdown="1">
<summary>Part (b): the numbers</summary>

$$c_1 = \tfrac12(0.30 + 0.40i) = 0.15 + 0.20i$$. Length 0.25, angle 53.1°.

$$c_{-1} = \tfrac12(-0.42 + 1.44i) = -0.21 + 0.72i$$. Length 0.75, angle 106.3°.

**Answer:** 0.25 at 53.1° and 0.75 at 106.3°.

</details>

<details class="check" markdown="1">
<summary>Part (c): the ellipse</summary>

The sum of the lengths is 1.00, the difference is 0.50. The longer arrow is the one with −1. So the current turns to the right, with the clock.

{% include figure.html name="ta-tide" caption="The arrow of the current goes round this ellipse in 12.42 hours. The dots are the full hours, the first one is noon." %}

**Answer:** Between 0.50 and 1.00 metres a second, turning with the clock. It never stands still.

</details>

<details class="check" markdown="1">
<summary>Part (d): the times</summary>

The arrows point the same way at θ = ½(106.3° − 53.1°) = 26.6°. A full turn takes 12.42 hours, so this is 26.6/360 · 12.42 = 0.92 hours after noon, at 12:55. The direction is ½(53.1° + 106.3°) = 79.7°, nearly north. Half a round later, at 19:08, it is just as strong towards the south.

A quarter of a round after the strongest moment, that is 3.1 hours, it is weakest: at 16:01, and again at 22:14.

**Answer:** Strongest at 12:55 and 19:08, weakest at 16:01 and 22:14.

</details>

<details class="check" markdown="1">
<summary>Part (e): the advice</summary>

At 16:01 the current has 0.50 metres a second. It turns with the clock, so its direction is then 79.7° − 90° = −10°, nearly east. If the crossing goes north or south, Aldern has to aim to the side, and keeps √(0.9² − 0.5²) = 0.75 metres a second for the way across. At 12:55 with a crossing to the east it would be impossible: a current of 1.0 from the side is more than Aldern can swim.

**Close.** Both formulas for u and v look harmless, and each one is 0 twice in a round. That is the trap. *u and v are both 0 at some time, but never at the same time.* Whoever looks at one component alone sees slack water that does not exist.

**Answer:** Start so that the middle of the way is at 16:01, and do not wait for still water.

</details>

### Example 3: Off the usual path. Both instruments say it is fine

A large water pump has a shaft in a tight ring. Between shaft and ring there is a gap of 45 micrometres on each side. Two sensors watch the shaft while it turns, one from the right and one from above. A program says every morning how far the shaft swings at each sensor. Today: 36 micrometres at the right one, 36 at the upper one.

"Both are below 45," Kim writes, "and both are equal, so it runs in a neat circle with the radius 36." In the evening the shaft has scratches.

**Asked.** How far does the shaft really go?

**The wrong turn.** "Two equal sizes, so it is a circle."

**What went wrong.** A size without its starting angle is half of the number. The complete values are

$$\begin{aligned} x &= 36.1\cos(\omega t - 33.7^\circ)\\[4pt] y &= 36.1\cos(\omega t - 56.3^\circ) \end{aligned}$$

For a circle, y would have to come a quarter of a period, 90°, after x (or before x, for a circle with the clock). Here it comes only 22.6° later. So both are large at nearly the same time.

**How to notice.** Ask of every size: *of what, and when?* A program that shows only sizes has thrown away half of what it knew. Two swings of the same size can make a circle, an ellipse or a slanted line, and only the angle between them says which.

**The right way.** The formula of Example 2 needs cosine and sine parts: x = 30 cos ωt + 20 sin ωt and y = 20 cos ωt + 30 sin ωt. So $$c_1 = \tfrac12(60 + 0i) = 30$$ and $$c_{-1} = \tfrac12(0 + 40i) = 20i$$. The long half axis is 30 + 20 = 50. The short one is 10. The axis lies at ½(0° + 90°) = 45°, *exactly between the two sensors*.

{% include figure.html name="ta-shaft" caption="The way of the middle of the shaft, and the room that it has. Each sensor sees only one shadow of it, and both shadows are short enough." %}

The gap is 45, and the shaft wants 50. It rubs at two places, at the upper right and the lower left.

**Close.** The two arrows tell even more. The left-turning one, 30, goes round with the shaft: that is a heavy spot. The right-turning one, 20, runs against the shaft. A heavy spot alone does not make that. It comes from a support that is softer in one direction than in the other, or from something that rubs. *One of the two says "balance it", the other one says "look at the bearing".* In a list of sizes for x and y you would see neither.

## What people get wrong

1. **Reading the length of an arrow as the size of the wave.** A wave of the size 40 has two arrows of 20. *How to notice:* test with cos x. Its arrows are ½ and ½, and the wave has the size 1.
2. **Taking the negative half for a second signal.** A program shows a line at +50 and one at −50, and somebody looks for two sources. It is one hum, and both lines belong to it. *How to notice:* if the curve is real, the picture has a mirror in the middle. Then the left half says nothing new.
3. **Throwing the negative half away although it is free.** For a point in the plane, the right-turning arrow is news of its own. *How to notice:* ask if the curve is real. If it is made of two measurements, keep both halves.
4. **Turning the paper the wrong way.** If you multiply by $$e^{+inx}$$, you get $$c_{-n}$$. For a real curve all lengths are still right, and all angles have the wrong sign, as if time ran backwards. *How to notice:* send in a curve that comes later, and look whether the result says later.
5. **Losing a sign on the way from $$a_n$$ and $$b_n$$.** It is $$c_n = \tfrac12(a_n - ib_n)$$, with a minus. *How to notice:* take f = sin x and put the arrows together. If −sin x comes out, the sign was wrong.
6. **Dividing by in, and forgetting n = 0.** A constant that is added up grows without end. And for small n you divide by a small number, so slow errors become large. *How to notice:* look at what the smallest n contribute. Problem 10 shows what can happen.
7. **Giving a number H to a machine that has none.** An amplifier that cuts off the tops, or a lamp that is switched by a clock, makes new arrows out of one. *How to notice:* send in a single wave. If another frequency comes out, there is no list of numbers $$H_n$$. (The amplifier at the beginning of lesson 7.7 was of this kind.) Problem 13 sorts such machines.

## Your turn

Thirteen problems. The first five train the hand, the next five take you out into the world, and the last three ask for more.

### Warm-up

**1.** Write each curve as a sum of arrows. Give all $$c_n$$ that are not 0.

- (a) 6 cos 2x
- (b) 4 sin x
- (c) 5 + 2 cos x − 6 sin 3x
- (d) cos(x − 60°)
- (e) $$\cos^4 x$$. What is its mean?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Two arrows of half the size: $$c_2 = c_{-2} = 3$$.

(b) $$b_1 = 4$$, so $$c_1 = -2i$$ and $$c_{-1} = 2i$$.

(c) $$c_0 = 5$$, $$c_1 = c_{-1} = 1$$. From $$b_3 = -6$$ we get $$c_3 = 3i$$ and $$c_{-3} = -3i$$.

(d) The wave comes later by 60°, so its arrow is turned back by 60°: $$c_1 = \tfrac12 e^{-i\pi/3} = 0.25 - 0.433i$$, and $$c_{-1} = 0.25 + 0.433i$$.

(e) $$\cos^4x = \tfrac1{16}(e^{ix} + e^{-ix})^4$$. With the numbers 1, 4, 6, 4, 1 of Pascal's triangle this has the arrows $$c_{\pm4} = \tfrac1{16}$$, $$c_{\pm2} = \tfrac14$$, $$c_0 = \tfrac6{16}$$. The mean is ⅜.

**Check.** (e) At x = 0 all arrows point to the right: 2/16 + 2/4 + 6/16 = 1 ✓.

**Answer:** (a) 3 and 3. (b) −2i and 2i. (c) 5; 1 and 1; 3i and −3i. (d) 0.25 ∓ 0.433i. (e) 1/16, ¼, ⅜, ¼, 1/16; the mean is ⅜.

</details>

**2.** A real curve has $$c_0 = 2$$, $$c_1 = 3 - 4i$$ and $$c_2 = i$$. All further arrows with positive n are 0.

- (a) What are $$c_{-1}$$ and $$c_{-2}$$? Write the curve with cosines and sines.
- (b) How large is the first wave, and where is its top?
- (c) What is the mean of f²?
- (d) The same curve comes a quarter of a period later. What are the new numbers?
- (e) What are the numbers of the slope f′?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The mirror images: $$c_{-1} = 3 + 4i$$ and $$c_{-2} = -i$$. With $$a_n = c_n + c_{-n}$$ and $$b_n = i(c_n - c_{-n})$$ we get $$a_1 = 6$$, $$b_1 = i(-8i) = 8$$, $$a_2 = 0$$, $$b_2 = i \cdot 2i = -2$$. So f = 2 + 6 cos x + 8 sin x − 2 sin 2x.

(b) The arrow has the length 5, so the wave has the size 10. Its angle is −53.1°, so its top is at x = 53.1°.

(c) Every arrow with its square: 4 + 25 + 25 + 1 + 1 = 56.

(d) s = 90°. Arrow 1 is turned back by 90°, so times −i: $$c_1 = -4 - 3i$$. Arrow 2 is turned back by 180°: $$c_2 = -i$$. And $$c_0$$ stays 2.

(e) Times in: $$c_1 = i(3 - 4i) = 4 + 3i$$, $$c_2 = 2i \cdot i = -2$$, $$c_0 = 0$$.

**Check.** (e) By hand f′ = −6 sin x + 8 cos x − 4 cos 2x. So $$c_1 = \tfrac12(8 + 6i)$$ and $$c_2 = -2$$ ✓.

**Answer:** (a) 3 + 4i and −i; f = 2 + 6 cos x + 8 sin x − 2 sin 2x. (b) 10, at 53.1°. (c) 56. (d) 2, −4 − 3i, −i. (e) 0, 4 + 3i, −2.

</details>

**3.** Let f(x) = eˣ between −π and π, and repeat it from there on. With cosines and sines you would have to integrate by parts four times.

- (a) Find $$c_n$$ with one integral.
- (b) How fast do the arrows get shorter? Which feature of the curve is responsible?
- (c) What does the series give at x = π?
- (d) What does Parseval say? Use it to find the sum of 1/(1 + n²) over all whole numbers n.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$e^x e^{-inx} = e^{(1 - in)x}$$, and its integral is the same divided by 1 − in. At both ends $$e^{-in\pi} = e^{in\pi} = (-1)^n$$. So

$$c_n = \frac{(-1)^n\,(e^{\pi} - e^{-\pi})}{2\pi\,(1 - in)} = \frac{(-1)^n\sinh\pi}{\pi\,(1 - in)}$$

(b) The length is proportional to $$1/\sqrt{1 + n^2}$$, so about like 1/n. That is the jump at π, from 23.14 down to 0.04.

(c) The middle of both: ½(23.14 + 0.04) = 11.59.

(d) The mean of $$e^{2x}$$ is sinh(2π)/(2π). The sum of the squares is $$\frac{\sinh^2\pi}{\pi^2}$$ times the sum that we look for. With sinh 2π = 2 sinh π cosh π this gives

$$\sum_{n=-\infty}^{\infty}\frac1{1 + n^2} = \pi\,\frac{\cosh\pi}{\sinh\pi} = 3.153$$

**Check.** 1 + 2(0.5 + 0.2 + 0.1 + 0.0588 + 0.0385) = 2.795. What is missing is about 2/5.5 = 0.36. Together 3.16 ✓.

**Answer:** (a) (−1)ⁿ sinh π/(π(1 − in)). (b) Like 1/n, because of the jump. (c) 11.59. (d) 3.153.

</details>

**4.** Which curve is it? Give the two half axes, the direction of turning and the direction of the long axis.

- (a) $$4e^{it} + e^{-it}$$
- (b) $$2e^{it} + 3e^{-it}$$
- (c) $$2e^{it} + 2i\,e^{-it}$$
- (d) $$3e^{-it}$$
- (e) Now backwards: x = 5 cos t, y = 3 sin t. Which arrows are in it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 4 + 1 = 5 and 4 − 1 = 3. The longer arrow turns to the left. Both start at 0°, so the long axis is the real axis.

(b) 5 and 1. It turns to the right, with the clock. The long axis is the real axis.

(c) 4 and 0: a line. The angles are 0° and 90°, so it lies at 45°.

(d) A circle with the radius 3, with the clock.

(e) a = 5, d = 3, b = c = 0. So $$c_1 = \tfrac12(5 + 3) = 4$$ and $$c_{-1} = \tfrac12(5 - 3) = 1$$. It is the curve of (a).

**Check.** (c) At t = 45° the arrows are $$2e^{i45^\circ}$$ and $$2e^{i(90^\circ - 45^\circ)}$$. Both point to 45° ✓.

**Answer:** (a) 5 and 3, left, along the real axis. (b) 5 and 1, right, along the real axis. (c) A line of the half length 4 at 45°. (d) A circle, radius 3, right. (e) 4 and 1.

</details>

**5.** A point goes round a square at constant speed. The corners are 1, i, −1 and −i, it starts at 1, and one round takes the time 2π.

- (a) After a quarter of the time, everything is turned by 90°: z(t + π/2) = i z(t). Which $$c_n$$ can then be different from 0?
- (b) Find them. (It is easier with the slope: on each side it is constant.)
- (c) Take only the first two arrows. How far from the middle is the curve at a corner, and how far in the middle of a side? Compare with the square.
- (d) The second arrow turns the other way. Why does just that make four corners?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) To come a quarter of the time earlier multiplies arrow n by $$i^n$$. This must be the same as i. So $$i^{n-1} = 1$$, and n − 1 is a multiple of 4: n = 1, 5, 9, … and −3, −7, …

(b) On the first side the point goes from 1 to i in the time π/2, so the slope is $$2(i - 1)/\pi$$. The four sides give the same contribution, by (a). So

$$\begin{aligned} in\,c_n &= \frac{4}{2\pi}\int_0^{\pi/2}\frac{2(i - 1)}{\pi}\,e^{-int}\,dt\\[10pt] &= \frac{4(i-1)}{\pi^2}\cdot\frac{1 + i}{in} = -\frac{8}{\pi^2\,in} \end{aligned}$$

Here $$e^{-in\pi/2}$$ is −i for all these n. Divide by in: $$c_n = \frac{8}{\pi^2n^2}$$. That is 0.811, 0.090 for n = −3, 0.032 for n = 5.

(c) At a corner all arrows point the same way: 0.811 + 0.090 = 0.901, and the square has 1. In the middle of a side the second arrow points inwards: 0.811 − 0.090 = 0.721, and the square has 0.707.

(d) Sit on the first arrow. Seen from there, the second one turns with −3 − 1 = −4 turns in a round. So four times it points outwards, and four times inwards.

**Check.** At t = 0 the sum of all arrows must be 1. It is 8/π² · (1 + 1/9 + 1/25 + …) = 8/π² · π²/8 = 1 ✓.

**Answer:** (a) n = 1, 5, 9, … and −3, −7, … (b) 8/(π²n²). (c) 0.901 against 1 and 0.721 against 0.707. (d) Seen from the first arrow it turns four times in a round.

</details>

### In the wild

**6.** In a joinery stands a band saw. Its motor has three coils. Their axes point to 0°, 120° and 240°, and the current in the second and the third one comes a third and two thirds of a period later. So the field of coil k is $$e^{i\alpha_k}\cos(\omega t - \alpha_k)$$ with α = 0°, 120°, 240°.

- (a) Show that the sum is one arrow, and find its length.
- (b) After a repair two of the three wires are swapped. What does the saw do? And how does an electrician reverse a motor on purpose?
- (c) A fuse blows. Two coils are left, the second and the third. They now form one single circuit, so the same current flows through both at the same moment, forwards in one and backwards in the other. The saw is running at that moment and goes on running. The next morning it only hums. Explain it.
- (d) The three currents should be equal, but they are 230, 230 and 207. How long is the wrong arrow, compared with the right one?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Swings that stand at different angles and come at different times. Each one is two arrows, so add the arrows.

(a) Coil k gives $$\tfrac12e^{i\alpha_k}\left(e^{i(\omega t - \alpha_k)} + e^{-i(\omega t - \alpha_k)}\right)$$. In the first part the angles cancel, so each coil gives $$\tfrac12e^{i\omega t}$$. Together 3/2. In the second part $$e^{2i\alpha_k}$$ is left over. The three angles 0°, 240° and 480° = 120° are evenly spread, so the three arrows add up to 0.

(b) Swap the times of two coils. Then the first parts are spread evenly and cancel, and the second ones add up: $$\tfrac32e^{-i\omega t}$$. The saw runs backwards. And that is how one reverses such a motor: swap any two of the three wires.

(c) The field is now $$(e^{i120^\circ} - e^{i240^\circ})\cos\omega t = i\sqrt3\cos\omega t$$. It is a swing, so it has two equal arrows. A running motor follows its own arrow, like Jules's fan after the push. A motor at rest does not start. (It hums and gets hot. That is why such motors have a switch that notices it.)

(d) Right: ½(230 + 230 + 207) = 333.5. Wrong: $$\tfrac12\lvert 230 + 230e^{i240^\circ} + 207e^{i480^\circ}\rvert$$. If all three were 230 this would be 0. So only the missing 23 is left: 11.5. That is 3.4 per cent of the right one.

**Check.** (a) At t = 0 the cosines are 1, −½ and −½, so the sum is $$1 - \tfrac12e^{i120^\circ} - \tfrac12e^{i240^\circ} = 1 + \tfrac12$$ ✓.

**Answer:** (a) 3/2, turning to the left. (b) It runs backwards; one swaps two wires. (c) One swing is left, and a swing cannot start a motor. (d) 3.4 per cent.

</details>

**7.** On a lathe the workpiece turns, so everything becomes round. How can such a machine cut the six flat sides of a nut? There is an attachment for it: a head with three blades that turns too, in the same direction and exactly twice as fast. Its middle is at the distance D from the middle of the workpiece, and the blades stand at the distance r from the middle of the head. Take r = 45 mm and D = 53.5 mm.

{% include figure.html name="ta-lathe" caption="Workpiece and head turn in the same direction, the head twice as fast. The blade comes nearest when it stands on the line between the middles." %}

- (a) In the room, the tip of the blade is at $$D - r\,e^{2i\omega t}$$. Where is it, seen from the workpiece?
- (b) Which curve does it cut? Give the half axes.
- (c) Near its short axis the curve is nearly straight. Show that there $$x \approx b - \dfrac{b\,y^2}{2a^2}$$, with the half axes a and b.
- (d) A side of the nut is 9.8 mm wide. By how much is it higher in the middle than at its edges?
- (e) Why does one blade make two sides, and three blades six?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two turnings, one seen from the other. To sit on something that turns is to turn the paper back.

(a) The workpiece turns with ω, so multiply by $$e^{-i\omega t}$$: $$z = D\,e^{-i\omega t} - r\,e^{i\omega t}$$.

(b) Two arrows that turn against each other: an ellipse. The half axes are D + r = 98.5 mm and D − r = 8.5 mm.

(c) Let θ = ωt be small. Then $$z \approx (D - r)(1 - \tfrac12\theta^2) - i(D + r)\theta$$. So x = b − ½bθ² and y = −aθ. Put θ = −y/a into x: x = b − by²/(2a²).

(d) At the edge y = 4.9 mm. So 8.5 · 4.9²/(2 · 98.5²) = 0.011 mm. That is less than what many machines can hold. *Two circles have made a flat side.*

(e) The short axis has two ends, half a turn apart. So each blade cuts two sides that lie opposite. For the second and the third blade, the arrow of the head starts 120° and 240° further on. The long axis lies in the middle of both starting angles, so it is turned by half of that, 60° and 120°. That makes three ellipses and six sides.

**Check.** The distance between two opposite sides is 2 · 8.5 = 17 mm, a usual size for a nut with a thread of 10 mm. In such a hexagon one side is 17/√3 = 9.8 mm wide ✓.

**Answer:** (a) $$D\,e^{-i\omega t} - r\,e^{i\omega t}$$. (b) An ellipse, 98.5 and 8.5 mm. (d) 0.011 mm. (e) The short axis has two ends.

</details>

**8.** In light, something swings at a right angle to the ray. In plain polarised light it swings along a line at the angle α: $$z = A\,e^{i\alpha}\cos\omega t$$. In many 3D cinemas the picture for one eye is made of left-turning light and the picture for the other eye of right-turning light. Each glass lets one kind through, seen from the eye.

- (a) Which two arrows are in the plain light? What happens to them if α changes?
- (b) Older 3D films used two pictures of plain light, at a right angle to each other. You tilt your head by 20°. How much of the wrong picture gets through, as a share of its brightness? And how much with turning light?
- (c) Stand in front of a mirror with such glasses and close your left eye. Light from your face goes out through a glass, is thrown back and comes in through a glass. (A glass works in both directions. What it sends out is the same kind that it lets in, each time as it looks to the one towards whom the light runs.) In the mirror, light keeps its turning in the room but goes back towards you. What do you see with your right eye?
- (d) In sugar water, left-turning and right-turning light run at slightly different speeds. With 200 grams of sugar in a litre, they are apart by 0.074 periods after 10 cm: the right-turning one is ahead by half of this, the left-turning one is behind by the other half. What has happened to the line of the light?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A swing in a plane, and glasses that hold on to one arrow. It is the fan again.

(a) $$\tfrac A2e^{i\alpha}$$ to the left and $$\tfrac A2e^{i\alpha}$$ to the right. If α changes, both are turned. Their lengths stay.

(b) Plain light: the part along the wrong direction is sin 20° = 0.342, and the brightness goes with the square, 11.7 per cent. You see a ghost picture. Turning light: tilting the head multiplies an arrow by a number of the length 1. Its direction of turning stays, so nothing gets through. *That is one reason why the cinemas changed.*

(c) Seen from the one who gets the light, left and right are swapped by the mirror: the turning in the room is the same, but you look at it from the other side. Your right glass sends out the kind that it also lets in. It comes back as the other kind, and your right glass stops it. So the place of your right eye is black. The light from the left glass comes back as the right kind. *You see your closed eye, and the eye you look with is dark.*

{% include figure.html name="ta-mirror" caption="What the open right eye gets. The mirror makes left-turning light right-turning for you, and the other way round." %}

(d) Half of 0.074 periods is 0.037 · 360° = 13.3°. The right-turning arrow is ahead, so it stands 13.3° further to the right. The left-turning one is behind, so it has not come far enough to the left, and stands 13.3° further to the right as well. Both are turned the same way, so the line is turned by 13.3° to the right. A path of 10 cm holds more than 200,000 waves of light, and a difference of 0.074 of one wave can be seen with two filters and an angle scale. It tells how much sugar is in the water. The idea that such a turning is a different speed of two arrows was Fresnel's, in 1822.

**Check.** (d) With δ = 13.3°: $$\tfrac A2e^{-i\delta}e^{i\omega t} + \tfrac A2e^{-i\delta}e^{-i\omega t} = A\,e^{-i\delta}\cos\omega t$$, the same swing along a turned line ✓.

**Answer:** (a) Two arrows of A/2, both turned with α. (b) 11.7 per cent, and nothing. (c) The closed left eye; the right one is black. (d) It is turned by 13.3° to the right.

</details>

**9.** The door of a shop should open for people who come, and not for people who walk past or away. Above it is a small radar with 24.1 GHz, so a wavelength of 12.4 mm. It sends a wave and compares what comes back with what it sends. If somebody comes nearer by the distance s, the way there and back becomes shorter by 2s, and the arrow of the echo is turned forward by 2s/12.4 mm of a full turn.

- (a) Somebody comes at 1.2 metres a second. Which arrow does the radar get? And if the person walks away?
- (b) A cheap radar measures only the real part of the echo. Why can it not tell the two apart?
- (c) A better one has a second channel that measures the imaginary part. Its amplifier is 20 per cent too weak. Which arrows does it report for a person who comes? How strong is the false one, by its energy?
- (d) Next to the door hangs a flag that swings in the wind. What does the radar see, and how could it know that this is not a person?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A direction is a sign of n. And one real number at a time cannot carry a direction.

(a) In a second the way becomes 2.4 m shorter, which is 2400/12.4 = 194 wavelengths. So the arrow makes 194 turns a second to the left: $$e^{i\omega t}$$ with 194 Hz. For somebody who walks away it is $$e^{-i\omega t}$$.

(b) The real part is cos ωt in both cases. One swing holds both arrows in equal parts.

(c) Now it sees cos ωt + 0.8 i sin ωt. With the rule of Example 2: $$c_1 = \tfrac12(1 + 0.8) = 0.9$$ and $$c_{-1} = \tfrac12(1 - 0.8) = 0.1$$. In energy the false one is 0.1²/0.9² = 1/81, that is 1.2 per cent. *A person who comes brings along a weak ghost who walks away.* And a person who walks away brings along a weak ghost who comes, and this ghost would open the door. So the door should compare the two and not simply ask whether there is any arrow on the left.

(d) It comes and goes, so in turns both arrows appear, equally strong on the average. A person gives one arrow for a second or longer. So ask for an arrow on one side that lasts.

**Check.** (a) 194 turns of 12.4 mm are 2.4 m, there and back 1.2 m ✓.

**Answer:** (a) 194 turns a second to the left, or to the right. (b) cos ωt is the same for both. (c) 0.9 and 0.1; 1.2 per cent. (d) Both arrows in turns; ask for one that lasts.

</details>

**10.** A lookout tower sways in the wind, and people get frightened. How far does it move? Robin lays a phone on the platform. It measures acceleration, 60 seconds long. Taken apart into waves over this minute, it shows two that stand out:

| n | swings a second | size in m/s² |
| --- | --- | --- |
| 15 | 0.25 | 0.050 |
| 120 | 2 | 0.200 |

The phone does not lie quite level, so there is also a constant of 0.020. And in every slow wave there is a little noise, about 0.001.

- (a) How do you get from the acceleration to the position, arrow by arrow?
- (b) How far does the tower sway in each of the two waves?
- (c) Robin's first program did it differently. It added up the acceleration twice, beginning with 0. How far had the tower gone after one minute, according to this program?
- (d) How much does the noise in the wave n = 1 become? From which n on would you trust the result, if errors of 1 mm are allowed?
- (e) Which of the two waves frightens people?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The position is wanted and its second derivative is known. Twice the slope is twice a factor inω, so go back by dividing.

(a) Divide arrow n by $$(in\omega)^2 = -(n\omega)^2$$, with ω = 2π/60. The minus says: when the tower is on the right, it is pulled to the left.

(b) 0.25 swings: nω = 1.571, and 0.050/1.571² = 0.0203 m, so 2 cm to each side. 2 swings: nω = 12.57, and 0.200/12.57² = 0.0013 m, so 1.3 mm.

(c) Twice added up, a constant g₀ gives ½g₀t². That is ½ · 0.020 · 3600 = 36 m. *A tilt of a tenth of a degree has pushed the tower 36 metres away.* With arrows the constant is n = 0, and there one cannot divide. So one has to look at it and to leave it out.

(d) nω = 0.1047, and 0.001/0.1047² = 0.09 m. *Nine centimetres out of nothing.* For 1 mm one needs 0.001/(nω)² < 0.001, so nω > 1, so n > 9.5. Trust the waves from n = 10 on. The 0.25 swings of the tower are at n = 15, so they are safe, but not by much.

(e) The slow wave moves the tower 16 times as far. But people do not feel where they are, they feel acceleration. The fast one is four times as strong. *It is the small one that frightens.*

**Check.** (e) 0.0203/0.00127 = 16. In acceleration 0.050/0.200 = ¼, and 8² = 64 = 16 · 4 ✓.

**Answer:** (a) Divide by −(nω)². (b) 2 cm and 1.3 mm. (c) 36 m. (d) 9 cm; from n = 10 on. (e) The fast one.

</details>

### Stretch

**11.** The turning Earth. In 1851 Léon Foucault hung a heavy ball on a wire of 67 metres in the Panthéon in Paris. It swings to and fro, and slowly the line of its swing turns with the clock. Seen from the floor, which turns with the Earth, the position z of the ball follows

$$z'' + 2i\Omega\,z' + \omega_0^2\,z = 0$$

Here ω₀ belongs to the pendulum, with one swing in 16.4 seconds, and Ω is the part of the Earth's turning that counts at this place: 360° sin φ in 23.93 hours, at the latitude φ = 48.85°.

- (a) Try an arrow $$e^{ist}$$. Which two values of s are possible?
- (b) Add two such arrows of equal length. Show that the ball swings along a line, and that this line turns. In which direction, and how fast?
- (c) How long does a full turn take in Paris, at the pole, and at the equator?
- (d) In fact one pulls the ball aside by A = 3 m and lets it go from rest, so z(0) = A and z′(0) = 0. Then the two arrows are not quite equal. By how much does the ball miss the middle?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Two slopes give −s², one slope gives is. So −s² − 2Ωs + ω₀² = 0, and

$$s = -\Omega \pm \omega_1, \qquad \omega_1 = \sqrt{\omega_0^2 + \Omega^2}$$

One arrow turns to the left a little too slowly, the other one to the right a little too fast.

(b) $$\tfrac A2e^{i(-\Omega + \omega_1)t} + \tfrac A2e^{i(-\Omega - \omega_1)t} = e^{-i\Omega t}\cdot A\cos\omega_1t$$. The second factor is a swing along the real axis. The first one turns this line to the right, with the clock, with the speed Ω.

{% include figure.html name="ta-pendulum" caption="The line of the swing in Paris, after 0 to 4 hours." %}

(c) 360° sin 48.85° = 271° in 23.93 hours, that is 11.3° an hour. A full turn takes 23.93/0.753 = 31.8 hours. At the pole it takes 23.93 hours. At the equator sin φ = 0, and the line stays.

(d) Let the lengths be p and q. Then p + q = A, and z′(0) = 0 says p(ω₁ − Ω) = q(ω₁ + Ω). So p − q = AΩ/ω₁. This is the short half axis of the ellipse. With ω₁ = 2π/16.4 = 0.383 and Ω = 5.49 · 10⁻⁵ a second it is 3 · 5.49 · 10⁻⁵/0.383 = 0.00043 m.

**Check.** (d) A ball that is let go from rest on a turning floor is not at rest for somebody outside. In half a swing, 8.2 seconds, the floor turns by 8.2 · 5.49 · 10⁻⁵ = 0.00045. Times 3 m that is about a millimetre between one turning point and the next ✓. So half a millimetre in the middle is the right order.

**Answer:** (a) −Ω ± √(ω₀² + Ω²). (b) With the clock (north of the equator), with the speed Ω. (c) 31.8 hours, 23.93 hours, never. (d) 0.43 mm.

</details>

**12.** Symmetry, and area. A closed curve z(t) looks the same after a turn by 360°/m, and the point needs an m-th part of the time to get there: $$z(t + 2\pi/m) = e^{2\pi i/m}\,z(t)$$.

- (a) Which arrows are possible? Write down the first four for a triangle, m = 3.
- (b) Why is the pair n = ±1 of such a curve a circle for each m from 3 on, but not for m = 2?
- (c) By lesson 16.5, the area inside a curve is ½∮(x dy − y dx), counted positive if it is on the left. Show that this is the imaginary part of $$\tfrac12\int_0^{2\pi}\overline{z}\,z'\,dt$$, and that it comes to $$\pi\sum n\,\lvert c_n\rvert^2$$.
- (d) Test this with an ellipse.
- (e) Test it with the square of Problem 5. Which sum of the last lesson do you find again?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Arrow n is multiplied by $$e^{2\pi in/m}$$, and this must be $$e^{2\pi i/m}$$. So n − 1 is a multiple of m. For the triangle: 1, −2, 4, −5.

(b) n = −1 needs that −2 is a multiple of m. That is true for m = 2 (and m = 1) and for no larger m. So $$c_{-1} = 0$$, and one arrow alone draws a circle.

(c) $$\overline z z' = (x - iy)(x' + iy')$$ has the imaginary part xy′ − yx′ ✓. Now put in the arrows: $$\overline z = \sum\overline{c_n}e^{-int}$$ and $$z' = \sum in\,c_ne^{int}$$. In the integral only equal numbers survive, each with 2π: $$\tfrac12 \cdot 2\pi\sum in\,\lvert c_n\rvert^2$$. The imaginary part is $$\pi\sum n\lvert c_n\rvert^2$$.

(d) $$\pi(p^2 - q^2) = \pi(p + q)(p - q)$$, which is π times both half axes ✓. If the right-turning arrow is longer, the area is negative, because the curve then has its inside on the right.

(e) The square has the diagonal 2, so the area 2. With $$c_n = 8/(\pi^2n^2)$$ the formula gives

$$\pi\cdot\frac{64}{\pi^4}\left(1 - \frac1{27} + \frac1{125} - \frac1{343} + \dots\right) = 2$$

because n · 1/n⁴ = 1/n³, with a minus for n = −3 and −7. So the sum is π³/32. That is Problem 5 of the last lesson, now from the area of a square.

**Check.** π³/32 = 0.9689, and 1 − 0.0370 + 0.0080 − 0.0029 = 0.9681 ✓.

**Answer:** (a) n − 1 is a multiple of m; 1, −2, 4, −5. (b) −2 is not a multiple of m. (c) As shown. (d) πab. (e) 1 − 1/27 + 1/125 − … = π³/32.

</details>

**13.** Which machines keep their arrows? A machine gets a curve f with the period of one day and gives back another curve. Decide for each: does it work on each part of a sum alone? Does it look at the clock? If both answers are good, find $$H_n$$. If not, show what comes out for one wave or one arrow.

- (a) The answer is what was there an hour ago.
- (b) The answer is the mean of the last six hours.
- (c) The answer is f(x)².
- (d) A lamp: it makes f brighter by day and darker by night, by the factor 1 + cos x.
- (e) The answer is the highest value of the last six hours.
- (f) The answer is the difference f(x) − (mean of the whole day).

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Yes to the first, no to the clock. One hour is 15°, so $$H_n = e^{-in\cdot15^\circ}$$.

(b) Good as well. It is the mean of $$e^{in(x - s)}$$ for s from 0 to 90°:

$$H_n = \frac{1 - e^{-in\pi/2}}{in\pi/2}$$

and $$H_0 = 1$$. For n = 4, 8, … it is 0: a swing of six hours disappears completely in a mean over six hours.

(c) Not good. For a sum, (f + g)² is not f² + g². One arrow $$e^{ix}$$ becomes $$e^{2ix}$$, an arrow with another number. And cos x becomes ½ + ½ cos 2x.

(d) It works on each part of a sum alone, but it looks at the clock. From $$e^{inx}$$ it makes $$e^{inx} + \tfrac12e^{i(n+1)x} + \tfrac12e^{i(n-1)x}$$. *Each arrow gets two neighbours.* (That is what a radio station does with the voice, only on purpose.)

(e) It does not look at the clock, but it does not work on parts alone. For cos x the highest value of the last quarter of a day is 1 for a whole quarter. A curve with a flat piece is not a single wave, so new waves have come in.

(f) Good. The mean of the day is $$c_0$$. So $$H_0 = 0$$, and all other $$H_n$$ are 1.

**Check.** (b) n = 1: the length is $$\sqrt2/(\pi/2) = 0.90$$ and the angle −45°, which is a delay of 3 hours. The mean of the last six hours belongs to the moment three hours ago ✓.

**Answer:** (a) $$e^{-in\cdot15^\circ}$$. (b) $$(1 - e^{-in\pi/2})/(in\pi/2)$$, and 1 for n = 0. (c), (d), (e) No. (f) 0 for n = 0, otherwise 1.

</details>

## In a paper

Frank Kuhl and Charles Giardina, "Elliptic Fourier Features of a Closed Contour", Computer Graphics and Image Processing 18, 1982, pages 236–258.

**The task.** A machine sees the outline of a thing. Which thing is it? The outline may lie anywhere in the picture, large or small, turned by any angle, and the machine may begin its walk around it at any point. The authors had tanks and aircraft in mind. Today the same method compares leaves, bones, tools from the Stone Age and the ear stones of fish. What one needs is a list of numbers that belongs to the *shape* and to nothing else.

**The idea.** An outline in a picture made of small squares is a chain of steps. Each step goes in one of eight directions, so it is a digit: 0 is to the right, 2 is up, 4 is to the left, and 5 is down to the left. The digit d stands for the angle 45° · d. The first example of the paper is the chain 0005676644422123. Walk along it at constant speed, again and again. That is a periodic z(t), so it is a sum of turning arrows.

The paper never says it like that. It uses four real numbers for each n, two for x and two for y, and pages of small matrices, and it speaks of "rotating phasors" that draw ellipses. But you know from Example 2 that such four numbers are two arrows. *So translate first, and then read.*

**Count along.** Take a small chain, 002255: two steps to the right, two up, two slanted ones back. It is a triangle. A straight step has the length 1, a slanted one √2, so the walk has the length T = 6.83. On each side the direction is constant. So take the slope, as in Problem 5. A side with the direction v, walked from the time s to the time t, gives $$v\,(e^{-in\omega s} - e^{-in\omega t})/(in\omega)$$ to the integral. At each corner two sides meet, the old one with a minus and the new one with a plus. Together they give $$J\,e^{-in\omega t}/(in\omega)$$, where J is the new direction minus the old one. Divide the sum by T for the mean, and once more by inω to get from the slope back to z. Then

$$c_n = -\frac{T}{4\pi^2n^2}\sum_{\text{corners}} J\,e^{-in\omega t}$$

with ω = 2π/T. *Only the corners count.* Here are the three, with the time at which the walk gets there:

| t | J | ωt |
| --- | --- | --- |
| 0 | 1.71 + 0.71i | 0° |
| 2 | −1 + i | 105.4° |
| 4 | −0.71 − 1.71i | 210.9° |

For n = 1 turn each change back by its angle: 1.71 + 0.71i, 1.23 + 0.70i, 1.48 + 1.10i. The sum is 4.42 + 2.51i. With T/(4π²) = 0.173 this gives $$c_1 = -0.765 - 0.434i$$, of the length 0.88 at −150.4°. For n = −1 turn them forwards instead. The sum is 0.74 + 1.30i, so $$c_{-1} = -0.128 - 0.226i$$, of the length 0.26 at −119.6°.

So the first ellipse has the half axes 1.14 and 0.62. Its long axis has the direction ½(−150.4° − 119.6°) = −135°, which is the line at 45°. *That is the slanted side of the triangle*, as it should be.

**Work it.** Now make the list independent of everything that is not shape. What happens to the arrows?

- The thing lies somewhere else: only $$c_0$$ changes. Leave it out.
- It is turned by an angle: every arrow is turned by this angle.
- It is larger: every arrow is longer by the same factor.
- The walk begins elsewhere: arrow n is turned by n times an angle.

So look at the first ellipse. It has a direction ψ = ½(α + β) and a start θ = ½(β − α), and it has a long half axis. Turn everything back by ψ, begin the walk at θ, and divide by the long half axis:

$$c_n' = \frac{c_n\,e^{in\theta}\,e^{-i\psi}}{\lvert c_1\rvert + \lvert c_{-1}\rvert}$$

Now the first two arrows are real, positive, and have the sum 1. *All the others are the fingerprint of the shape.* A long axis has two ends, so there are two fingerprints. If you begin at the other end, θ and ψ both grow by 180°, and arrow n gets the factor $$(-1)^{n-1}$$: the arrows with even n change their sign. The paper finds the same with its matrices.

{% include figure.html name="ta-bottle" caption="The first two outlines of the paper with their first ellipses. In each of them the line shows the place that the printed formula calls the end of the long axis. On the left it is right." %}

**What came out.** For the first chain, a bottle, the arrows are 0.65 at 59.4° and 1.98 at 120.6°. The longer one turns to the right, because this chain goes round with the clock. The half axes are 2.64 and 1.33, and the axis stands at 90°: an upright bottle. With 13 pairs of arrows the authors draw a windmill, with 30 pairs a tank, and one recognises both at once. In the end they compare one and the same aircraft in five pictures with squares of different sizes, and measure how far the fingerprints are apart.

**Read closely.** Three things.

1. For the start, the paper prints the formula θ₁ = ½ arctan [2(a₁b₁ + c₁d₁)/(a₁² + c₁² − b₁² − d₁²)], and says of it: "This expression locates the first semimajor axis". As a proof it says that the second derivative there is always negative. Try it with the second example of the paper, the house on the right in the figure. The formula gives 24.4°. There the ellipse has the half axis 2.64, but the long one is 3.54. *It has found the short axis.* The reason is an old acquaintance: the tangent repeats after 180°, so an angle 2θ is only known up to 180°, and θ only up to 90°. That is exactly the step from the long axis to the short one. For three of the first five outlines of the paper a pocket calculator lands on the short axis. One has to try both, or use the two complete angles of the arrows, as we did.
2. "Note, the first harmonic locus is a circle when a₁² + b₁² + c₁² + d₁² = 2(a₁d₁ − b₁c₁)." In arrows, left side minus right side is $$4\lvert c_{-1}\rvert^2$$. So the sentence says: a circle, if the right-turning arrow is missing. But the first two chains of the paper go round *with* the clock. For such a chain the circle needs $$c_1 = 0$$, and then the right side must have the other sign.
3. In Figure 1 the authors show the largest error of the sum with N pairs. For N = 1 it is 0.82, and for N = 2 it is 1.09. More arrows, and a larger error? You can repeat it, and it is true. By the last lesson each new pair makes the *mean square* smaller. The largest error at a single place may grow for a while.

**Four things for a reader.**

- If a paper has pages of 2 × 2 matrices with cosines and sines in them, look for the complex number behind them. Often one line is left.
- "If a contour can be rotated by 360°/m (where m is an integer ≥ 3) so as to coincide with itself, it will have a circular first harmonic locus …" The paper gives no proof. You have one: Problem 12 (b).
- The method becomes unsafe *before* the circle. If the shorter arrow is tiny, its angle is made of noise, and with it ψ and θ. Then two pictures of the same thing get different fingerprints. Look at the length of both arrows before you trust the angles.
- A left hand and a right hand have different fingerprints, because a mirror replaces each arrow by its mirror image. Sometimes one wants that, and sometimes not. Decide it before you compare.

## In code

Optional. Nothing later depends on it.

The program turns a chain of digits into arrows, with the formula of the corners, and makes the fingerprint. Then it takes the bottle, turns it by 90°, makes it twice as large, begins the walk elsewhere, and looks whether it is still the same bottle.

```python
"""An outline becomes turning arrows, and the arrows become a fingerprint."""
import cmath
import math


def corners(code):
    """Where the direction changes, by how much, and the length of the walk."""
    steps = [(math.sqrt(2) if d % 2 else 1, cmath.exp(1j * math.pi * d / 4))
             for d in map(int, code)]
    found, t = [], 0
    for k, (length, way) in enumerate(steps):
        found.append((t, way - steps[k - 1][1]))
        t += length
    return found, t


def arrow(code, n):
    """c_n of the outline. Only the corners count."""
    found, total = corners(code)
    turn = 2 * math.pi * n / total
    jumps = sum(j * cmath.exp(-1j * turn * t) for t, j in found)
    return -jumps / turn**2 / total


def ellipse(code):
    """Long and short half axis, direction of the long one, start."""
    p, q = arrow(code, 1), arrow(code, -1)
    a, b = cmath.phase(p), cmath.phase(q)
    return abs(p) + abs(q), abs(abs(p) - abs(q)), (a + b) / 2, (b - a) / 2


def fingerprint(code, last=12):
    """The arrows without place, size, direction and starting point."""
    size, _, tilt, start = ellipse(code)
    return {n: arrow(code, n) * cmath.exp(1j * (n * start - tilt)) / size
            for n in range(-last, last + 1) if n}


def apart(one, two):
    """How different two outlines are. The long axis has two ends."""
    f, g = fingerprint(one), fingerprint(two)
    return min(math.sqrt(sum(abs(f[n] - (sign if n % 2 == 0 else 1) * g[n])**2
                             for n in f)) for sign in (1, -1))


BOTTLE = "0005676644422123"
HOUSE = "11172206667666444444222"

if __name__ == "__main__":
    for name, code in (("bottle", BOTTLE), ("house", HOUSE)):
        long, short, tilt, start = ellipse(code)
        print(f"{name:7} long {long:.2f}, short {short:.2f}, "
              f"tilt {math.degrees(tilt) % 180:.0f} degrees")
    moved = "".join(str((int(d) + 2) % 8) * 2 for d in BOTTLE)
    moved = moved[9:] + moved[:9]
    mirror = "".join(str((4 - int(d)) % 8) for d in reversed(HOUSE))
    print("\nbottle, turned, twice as large, other start:", moved)
    print(f"bottle and moved bottle: {apart(BOTTLE, moved):.3f}")
    print(f"bottle and house:        {apart(BOTTLE, HOUSE):.3f}")
    print(f"house and its mirror:    {apart(HOUSE, mirror):.3f}")
```

It prints:

```text
bottle  long 2.64, short 1.33, tilt 90 degrees
house   long 3.54, short 2.64, tilt 66 degrees

bottle, turned, twice as large, other start: 01100006666664444334455222222770
bottle and moved bottle: 0.000
bottle and house:        0.311
house and its mirror:    0.228
```

The moved bottle has the distance 0. The mirror image of the house is nearer to the house than the bottle is, but it is not the house. And look at `cmath.phase`: it knows both parts of the number, so it gives the complete angle. That is the point where the printed formula loses something.

**Your turn.** Program the printed formula for θ₁ with a plain arctan, and use it for the first five chains of the paper: the two above and these three.

```text
5412343001010007711075454506541344446
00466026046246532671240224
003107045476445715345041331420600
```

How far from the middle is the point that it finds, and which axis is that?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
FIVE = [BOTTLE, HOUSE, "5412343001010007711075454506541344446",
        "00466026046246532671240224", "003107045476445715345041331420600"]


def printed(code):
    """The starting angle by the formula of the paper, with a plain arctan."""
    p, q = arrow(code, 1), arrow(code, -1)
    a, b = (p + q).real, (1j * (p - q)).real
    c, d = (p + q).imag, (1j * (p - q)).imag
    return math.atan(2 * (a * b + c * d) / (a*a + c*c - b*b - d*d)) / 2


for k, code in enumerate(FIVE, 1):
    p, q = arrow(code, 1), arrow(code, -1)
    long, short, _, _ = ellipse(code)
    angle = printed(code)
    there = abs(p * cmath.exp(1j * angle) + q * cmath.exp(-1j * angle))
    verdict = "long axis" if abs(there - long) < 1e-9 else "SHORT AXIS"
    print(f"V{k}: long {long:.2f}, short {short:.2f}, "
          f"formula finds {there:.2f}, {verdict}")
```

It prints:

```text
V1: long 2.64, short 1.33, formula finds 2.64, long axis
V2: long 3.54, short 2.64, formula finds 2.64, SHORT AXIS
V3: long 5.37, short 2.40, formula finds 5.37, long axis
V4: long 1.60, short 0.77, formula finds 0.77, SHORT AXIS
V5: long 3.17, short 2.12, formula finds 2.12, SHORT AXIS
```

Three of five are wrong, and nothing in the program complains. The fingerprint that you get from the short axis is a clean list of numbers. It only belongs to another way of laying the thing down. If your library was made in the same way, you may not even notice, until a small change in the picture moves one of them to the other axis. *An error of exactly 90° or 180° is nearly always an arctan.*

</details>
