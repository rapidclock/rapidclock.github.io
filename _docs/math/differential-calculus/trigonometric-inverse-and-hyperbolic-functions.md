---
title: "Trigonometric, Inverse and Hyperbolic Functions"
description: "The slope of the sine is the cosine, because a point on a circle moves at a right angle to its radius. Each derivative of a wave keeps its frequency, multiplies its amplitude by the angular frequency and moves it a quarter period ahead. From that one picture come the rules for the tangent, the inverse functions and the hyperbolic functions, the reason why small fast motions shake hardest, and a warning about differentiating anything that was measured."
level: Intermediate
time: 3 h
math: true
prereqs:
  - /math/differential-calculus/exponentials-and-logarithms/
  - /math/differential-calculus/the-chain-rule/
  - /math/differential-calculus/products-and-quotients/
  - /math/trigonometry/sine-waves/
  - /math/trigonometry/inverse-trigonometric-functions/
  - /math/complex-numbers/hyperbolic-functions/
next:
  - /math/differential-calculus/implicit-differentiation-and-related-rates/
---

## The problem

A phone lies on a table with a coin on its back, and a call comes in. The motor inside shakes the case up and down, 175 times a second, through about a hundredth of a millimetre to each side. Nobody can see a motion that small. Everybody can hear it, because the coin rattles.

A ship rides a long swell. Its deck rises two metres above its mean level and sinks two metres below it, once every ten seconds. On the mess table a full cup of tea does not stir.

The deck moves about 170,000 times as far as the phone. Yet it is the phone that throws its load into the air, 175 times a second, and the ship that carries a cup without spilling a drop.

The eye judges a motion by its size. A coin, a cup and a human body feel something else. A thing that rides on a moving surface feels nothing of the position of that surface and nothing of its speed: you sit in a train at 40 metres a second and pour tea. What it feels is the **acceleration**, the rate at which the speed changes. Position, speed, acceleration: each is the derivative of the one before. So the question about the coin and the cup is a question about a derivative of a derivative.

Both motions are sine waves. The height of the surface above its mean level is

$$y = A \sin(\omega t)$$

with the amplitude A and the angular frequency ω of lesson 6.4. That lesson already gave one number. Near its midline a sine wave is almost a straight line with the slope Aω, and that is the fastest it ever changes. So the top speed of the phone's case is 0.012 mm times 1,100 radians a second, about 13 millimetres a second, and the top speed of the deck is 1.26 metres a second. The ship is still far ahead.

For the acceleration that rule is not enough. The acceleration is the rate of change of the speed, so the speed is needed at every moment, as a function of the time, and then the rate of change of that function. The stage can differentiate powers, exponentials and logarithms by now. It has no rule for a sine.

This lesson finds the rule, and it is as short as a rule can be: the derivative of a sine is a cosine. For a wave in time that means the following. Differentiate $$A \sin(\omega t)$$ and you get the same wave again, a quarter of a period ahead, with its amplitude multiplied by ω. Do it twice and the amplitude has been multiplied by ω twice.

| | phone | ship |
| --- | --- | --- |
| amplitude A | 0.012 mm | 2.0 m |
| waves a second | 175 | 0.1 |
| ω in radians a second | 1,100 | 0.628 |
| top speed, Aω | 13.2 mm/s | 1.26 m/s |
| top acceleration, Aω² | 14.5 m/s² | 0.79 m/s² |

The factor ω is 1,100 for the phone and 0.628 for the ship. Each derivative multiplies the phone's lead in ω into the result once more. After two derivatives the hundredth of a millimetre has overtaken the two metres: the phone's case accelerates at 14.5 metres a second squared, 18 times as hard as the deck.

Gravity makes a falling coin gain 9.81 metres a second every second, and no more. When the case under the coin drops away faster than that, the coin cannot follow, and a gap opens. The case reaches 14.5, so the coin lifts off and lands again in every wave. The deck reaches 0.79. The cup presses on the table at every moment, a twelfth lighter at the top of the swell and a twelfth heavier at the bottom.

{% include figure.html name="dtrig-deck" caption="The height of the deck over twenty seconds. The short lines are tangents. Where the deck passes its mean level the tangent is steepest, 1.26 metres a second up or down. At the top and at the bottom of the swell the tangent is level: for an instant the deck stands still." %}

The same rule runs through this whole lesson. It gives the derivatives of the cosine, the tangent and their three reciprocals. Read backwards along the mirror line of lesson 3.5, it gives the derivatives of the arcsine and the arctangent, which tell how much of its time a swinging thing spends near the ends of its swing and why a rainbow is bright. With the exponential function of lesson 9.6 it gives the derivatives of the hyperbolic functions. And it carries a warning for anybody who differentiates a measurement: what the derivative does for the phone, it does for every small, fast disturbance in a record.

## Building the idea

### Step 1: The slope of the sine is the cosine

Start with numbers. The table takes the sine at seven places and measures its slope there with the symmetric quotient of lesson 9.1, a thousandth to each side. The angle x is in radians.

| x | sin x | measured slope | cos x |
| --- | --- | --- | --- |
| 0 | 0.0000 | 1.0000 | 1.0000 |
| 0.5 | 0.4794 | 0.8776 | 0.8776 |
| 1 | 0.8415 | 0.5403 | 0.5403 |
| 1.5 | 0.9975 | 0.0707 | 0.0707 |
| 2 | 0.9093 | −0.4161 | −0.4161 |
| 3 | 0.1411 | −0.9900 | −0.9900 |
| 4 | −0.7568 | −0.6536 | −0.6536 |

One row by hand, at x = 1:

$$\begin{aligned} & \frac{\sin 1.001 - \sin 0.999}{0.002} \\[4pt] &\quad = \frac{0.8420109 - 0.8409303}{0.002} \\[4pt] &\quad = \frac{0.0010806}{0.002} = 0.5403 \end{aligned}$$

The last two columns agree to every digit shown. A table proves nothing, but it tells you what to look for. The reason is in a picture, and the picture is worth more than the table, because every rule of this lesson can be rebuilt from it.

**The picture.** Lesson 6.3 defined the sine and the cosine with a point on the unit circle. At the angle t the point stands at

$$(\cos t,\ \sin t)$$

Now let the angle be the time: the point runs round the circle and gains one radian of angle each second. Two things are known about its motion without any calculation.

- **Its speed is 1.** On a circle of radius 1 the arc that the point covers is equal to the angle that it gains, in radians (lesson 6.1). One radian a second is one unit of length a second.
- **Its direction is at a right angle to the radius.** The point moves along the circle, and a circle crosses each of its radii squarely.

So the velocity of the point is an arrow of length 1 that stands at a right angle to the radius and points ahead, in the direction of the turning. The radius is itself an arrow of length 1. **The velocity is the radius, turned a quarter turn ahead.**

{% include figure.html name="dtrig-circle" caption="A point runs round the unit circle at one radian a second. Its velocity has the length 1 and stands at a right angle to the radius. The velocity has the same two parts as the radius, with their places swapped: its upward part is as long as cos t, and its sideways part is as long as sin t and points to the left." %}

Turning an arrow by a quarter turn is something earlier lessons can do. In the numbers of lesson 7.4 it is a multiplication by i:

$$i\,(\cos t + i \sin t) = -\sin t + i \cos t$$

So the velocity is the arrow $$(-\sin t,\ \cos t)$$. Read its two parts one at a time.

The height of the point is $$\sin t$$. The height changes at the rate of the upward part of the velocity, and that part is $$\cos t$$. The sideways position of the point is $$\cos t$$. It changes at the rate of the sideways part of the velocity, and that part is $$-\sin t$$.

$$\boxed{\;\begin{aligned} (\sin x)' &= \cos x \\[4pt] (\cos x)' &= -\sin x \end{aligned}\;}$$

Both rules come from the one arrow, and so does the minus sign. Look at the figure: in the first quarter of the circle the point climbs and moves to the left at the same time. Its height rises, and its sideways position falls.

A second way to hold the sign: the cosine begins at its highest value, $$\cos 0 = 1$$. From a highest value a function can only go down. So just to the right of 0 the slope of the cosine has to be negative, and $$-\sin x$$ is.

**The slope curve is the same curve, moved.** By lesson 6.7 a quarter turn more in the angle does to a sine exactly what the quarter turn did to the arrow:

$$\begin{aligned} \cos x &= \sin\!\left(x + \tfrac{\pi}{2}\right) \\[4pt] -\sin x &= \cos\!\left(x + \tfrac{\pi}{2}\right) \end{aligned}$$

So to differentiate a sine or a cosine, slide its graph a quarter of a period to the left. Nothing else happens to it: the shape, the height and the period stay. Among the functions of this stage only the exponential function has kept its shape under differentiation so far, and it did not even move.

{% include figure.html name="dtrig-slope" caption="Above, the sine with short tangents at nine places. Below, the slopes of those tangents, and the cosine through them. Where the sine crosses its midline going up, the slope is 1. At a top or a bottom it is 0. The lower curve is the upper one, moved a quarter of a period to the left." %}

Slide four times and the curve is back where it began:

$$\sin x \to \cos x \to -\sin x \to -\cos x \to \sin x$$

Each arrow is one derivative. The second derivative of a sine, the slope of its slope curve, is the sine itself with the opposite sign. Step 3 shows how much follows from that line.

**What earlier lessons knew of this.** Lesson 6.4 found that a sine is steepest on its midline and level at its tops, and that its steepest slope is Aω. Lesson 6.14 watched how fast the length of the day changes through a year, said that "the rate of change of the sine is the cosine", and left it to the calculus stages to make a rule of that sentence. This is the rule. The section on where the formulas come from proves it from the sum formula of lesson 6.8 and one limit of lesson 8.3.

### Step 2: Radians, or a factor to carry

The picture used one fact that is easy to read past: the arc is equal to the angle. That is true only for an angle in radians. So the rule of Step 1 is a rule about radians, and with any other unit for the angle it changes.

**Degrees.** A table of sines in degrees gives

$$\begin{aligned} \sin 31° - \sin 30° &= 0.51504 - 0.50000 \\[4pt] &= 0.01504 \end{aligned}$$

The sine changes by 0.015 for one degree. But $$\cos 30° = 0.866$$. The measured slope is 58 times too small for the rule.

Nothing is wrong with the rule. The function "sine of x degrees" is a chain: first turn x degrees into radians, which multiplies by $$\tfrac{\pi}{180}$$, then take the sine. By the chain rule of lesson 9.5 the inner link hands on its own rate:

$$\begin{aligned} \frac{d}{dx}\,\sin(x°) &= \frac{\pi}{180}\,\cos(x°) \\[4pt] &= 0.017453\,\cos(x°) \end{aligned}$$

Test it in the middle of the step, at 30.5°: $$0.017453 \cdot 0.86163 = 0.01504$$. ✓

Lesson 8.3 met the same factor from the other side. In degrees the limit of $$\tfrac{\sin x}{x}$$ at 0 is $$\tfrac{\pi}{180}$$ and not 1. Radians are the one unit of angle in which that limit is 1, and so the one unit in which the derivative of the sine is the cosine with no factor. This is the real reason why the formulas of calculus are written for radians, and why the sine of almost every programming language expects them. Degrees are for people who read a compass or a map. Some programs and many papers use them too, so look before you put a number in. The moment a sine is differentiated, the factor 0.017453 appears on every line, and it appears squared on every second derivative.

**Time.** In a wave $$\sin(\omega t)$$ the angle is $$\omega t$$, and the inner link has the rate ω:

$$\frac{d}{dt}\,\sin(\omega t) = \omega \cos(\omega t)$$

Here ω has to be the angular frequency, in radians per unit of time. A wave is seldom described that way. People count whole waves:

| the wave is given as | ω in radians a second |
| --- | --- |
| f waves a second (hertz) | 2π · f |
| a period of T seconds | 2π ÷ T |
| n turns a minute | 2π · n ÷ 60 |

The phone's motor makes 175 waves a second, so $$\omega = 2\pi \cdot 175 = 1{,}100$$ radians a second. The swell has a period of 10 seconds, so $$\omega = \tfrac{2\pi}{10} = 0.628$$.

The commonest slip with waves is to put f where ω belongs. It makes every speed too small by the factor 2π, which is 6.28, and every acceleration too small by 2π squared, which is 39.5. An answer that is wrong by a factor of 6 or of 40 has almost always lost its 2π.

### Step 3: A wave in time loses nothing but its place

Take the general wave of lesson 6.4,

$$y = A \sin(\omega t + \varphi)$$

with the amplitude A, the angular frequency ω and the phase φ. The bracket is a straight line in t with the slope ω, so the chain rule gives

$$\begin{aligned} y' &= A\,\omega \cos(\omega t + \varphi) \\[4pt] y'' &= -A\,\omega^2 \sin(\omega t + \varphi) \end{aligned}$$

Three things can be read off these two lines, and each one is used all over physics and engineering.

**1. Each derivative multiplies the amplitude by ω.** The derivative of a wave is a wave of the same frequency. Its amplitude is Aω, then Aω². If y is a position in metres, the three amplitudes are a distance, a speed and an acceleration:

$$A \qquad\qquad A\omega \qquad\qquad A\omega^2$$

This is the table of the phone and the ship. A fast wave has a large ω, and each derivative makes it count for more. A slow wave has a small ω, and each derivative makes it count for less. When ω is below 1 radian a second, as for the swell, the numbers even get smaller from one column to the next.

**2. Each derivative moves the wave a quarter of a period ahead.** The speed is a cosine where the position is a sine. It reaches its top a quarter of a period before the position does: a swing is fastest as it passes through the middle, on its way up. The acceleration is a quarter of a period ahead of the speed, and so half a period ahead of the position. Half a period turns a wave upside down.

{% include figure.html name="dtrig-three" caption="The deck of the ship over one period of ten seconds: its height, its speed and its acceleration. Each curve is the one above it, moved a quarter of a period to the left and multiplied by 0.628. The acceleration is the height upside down: the deck is pulled back hardest where it is farthest out." %}

**3. The acceleration is the position, times a negative constant.**

$$y'' = -\omega^2\,y$$

The second derivative of the wave is the wave itself, multiplied by $$-\omega^2$$. In words: the farther the thing is from its mean position, the harder it accelerates back towards it, in proportion.

Read from right to left, this line explains why sine waves are everywhere. Wherever something is pulled back to a resting place with a pull that is proportional to the distance from it, the motion satisfies $$y'' = -\omega^2 y$$, and the section on where the formulas come from shows that sine waves of the one angular frequency ω are the only functions that do. A weight on a spring, a pendulum on a small swing, the air in a bottle when you blow across it, the charge in a tuned circuit: each has a pull back that grows with the distance, and each moves in a sine.

{% include viz.html type="function-plot" family="wave" caption="Choose an amplitude, an angular frequency and a place. The thick curve is the wave, the dashed curve is its slope at every place, and the thin curve is the slope of the dashed one. Set ω to 1, then below 1, then above 1, and watch the three tops. Then move the place to a top of the wave and to a crossing." %}

**The phone and the ship, done.** At the top of its swing the surface has $$y = A$$ and the acceleration $$-A\omega^2$$: it is pulled down hardest at the very top. For the phone that is 14.5, more than the 9.81 that gravity can give the coin. So the coin does not even wait for the top. It leaves the case on the way up, where the pull down passes 9.81, and by $$y'' = -\omega^2 y$$ that is at $$\tfrac{9.81}{14.5} = 0.68$$ of the amplitude. And it is why you feel light on the crest of a swell and heavy in the trough, by 0.79 parts in 9.81, about a twelfth of your weight.

The lesson to carry away is about judging motions. To know how hard a vibration is, the amplitude is not enough. A is the right number for "will it hit something". Aω goes with the energy of the motion, since the energy of a moving mass grows with the square of its speed, and it is the number that the vibration limits of machines are written in. Aω² is the right number for "will it shake loose, break or hurt", because it goes with the force. The three can rank the same two motions in opposite orders.

**Four debts.** Earlier lessons promised that the calculus stages would explain four things. All four are this step.

Lesson 6.7 had a trolley of 0.5 kg on a spring of 200 newtons a metre, at the position $$x = 0.03\cos(20t)$$, and said that its velocity would turn out to be $$-0.6\sin(20t)$$. Differentiate: the cosine gives a minus sine, the inner link gives 20, and $$0.03 \cdot 20 = 0.6$$. ✓ Once more: the acceleration is $$-12\cos(20t)$$, which is −400 times x. A mass of 0.5 kg with that acceleration needs the force $$0.5 \cdot (-400\,x) = -200\,x$$ newtons, and that is exactly the pull of the spring. The formula for x was not a guess. It is what the spring enforces, and $$\omega^2 = \tfrac{200}{0.5} = 400$$ is the spring's stiffness divided by the mass.

Lesson 6.11 said that the voltage across a coil runs a quarter of a period ahead of the current through it. A coil answers a changing current with a voltage that is proportional to the rate of change of the current. With the current $$I \sin(\omega t)$$ that voltage is a constant times $$\omega I \cos(\omega t)$$: a quarter of a period ahead, and larger for a faster wave.

Lesson 7.7 said that to move something in the wave $$A \cos n\theta$$ takes a force proportional to $$n^2 A$$. With the crank turning steadily, $$\theta = \omega t$$, the second derivative of $$A\cos(n\omega t)$$ has the amplitude $$A\,n^2\omega^2$$. Force is mass times acceleration, so the wave with n = 2 needs four times the force of a wave of the same amplitude with n = 1.

Lesson 7.9 wrote a swing as the turning arrow $$C e^{i\omega t}$$ and found that its rate of change is the arrow $$i\omega C$$: a factor i for the quarter turn ahead, and a factor ω for the size. Statements 1 and 2 above are that one multiplication, said for the real part alone. Twice gives $$(i\omega)^2 = -\omega^2$$, which is statement 3.

### Step 4: The tangent and the three reciprocals

The tangent is a quotient, $$\tan x = \tfrac{\sin x}{\cos x}$$, and lesson 9.4 has a rule for quotients: bottom times the rate of the top, minus top times the rate of the bottom, over the bottom squared.

$$\begin{aligned} (\tan x)' &= \frac{\cos x \cdot \cos x - \sin x \cdot (-\sin x)}{\cos^2 x} \\[4pt] &= \frac{\cos^2 x + \sin^2 x}{\cos^2 x} = \frac{1}{\cos^2 x} \end{aligned}$$

The top collapsed to 1 by Pythagoras. The result has three faces, by the relations of lesson 6.5:

$$(\tan x)' = \frac{1}{\cos^2 x} = \sec^2 x = 1 + \tan^2 x$$

Read them.

- **The slope is never negative, and never below 1.** The tangent rises on every one of its pieces. Lesson 6.5 saw in the graph that it is flattest at its zero. The slope there is 1, the same as the slope of the sine.
- **The slope grows without limit towards the asymptotes**, where the cosine goes to 0.
- **The third face needs no angle.** If you know the value of the tangent, you know its slope: one plus the square of the value. Where the tangent is 3, its slope is 10.

A use of the third face: a laser pointer is held 4 metres from a wall and tilted up by the angle θ. The spot stands at the height $$h = 4\tan\theta$$ metres. How far does the spot move for one degree of tilt?

$$\frac{dh}{d\theta} = 4\,(1 + \tan^2\theta) \text{ metres a radian}$$

One degree is 0.017453 radians. Straight ahead, the spot moves $$4 \cdot 0.017453 = 0.070$$ metres, 7 centimetres for a degree. At 45° the bracket is 2 and it moves 14 centimetres. At 60° the bracket is 4 and it moves 28. A hand that trembles by a tenth of a degree draws a spot that jitters four times as much high on the wall as straight ahead. Lesson 6.5 found the speed of a lighthouse's spot along a coast in the same way, with one small turn of the beam in place of a derivative.

{% include figure.html name="dtrig-tan" caption="One piece of the tangent, with tangents drawn at three places, and below it the slope at every place. The slope is 1 where the curve crosses the axis and grows without limit towards both edges of the piece. It is one plus the square of the height of the upper curve." %}

**The reciprocals.** The secant, the cosecant and the cotangent of lesson 6.5 are one divided by the cosine, the sine and the tangent. The reciprocal rule of lesson 9.4, minus the rate of the bottom over the bottom squared, does all three.

$$\begin{aligned} (\sec x)' &= \left(\frac{1}{\cos x}\right)' = \frac{\sin x}{\cos^2 x} \\[4pt] &= \sec x \tan x \end{aligned}$$

$$\begin{aligned} (\csc x)' &= \left(\frac{1}{\sin x}\right)' = \frac{-\cos x}{\sin^2 x} \\[4pt] &= -\csc x \cot x \end{aligned}$$

$$\begin{aligned} (\cot x)' &= \left(\frac{\cos x}{\sin x}\right)' = \frac{-\sin^2 x - \cos^2 x}{\sin^2 x} \\[4pt] &= -\frac{1}{\sin^2 x} = -\csc^2 x \end{aligned}$$

That makes six rules, and nobody should learn six.

| function | derivative |
| --- | --- |
| sin x | cos x |
| tan x | sec² x |
| sec x | sec x tan x |
| cos x | −sin x |
| cot x | −csc² x |
| csc x | −csc x cot x |

The lower three rows are the upper three with "co" added to or taken from every name, and a minus sign in front. There is a reason for that. The co-function of an angle is the function of the angle that completes it to a right angle: $$\cos x = \sin\!\left(\tfrac{\pi}{2} - x\right)$$, $$\cot x = \tan\!\left(\tfrac{\pi}{2} - x\right)$$, $$\csc x = \sec\!\left(\tfrac{\pi}{2} - x\right)$$. The inner link $$\tfrac{\pi}{2} - x$$ runs backwards, with the rate −1, and the chain rule hands that −1 on. For example

$$\begin{aligned} (\cos x)' &= \left(\sin\!\left(\tfrac{\pi}{2} - x\right)\right)' \\[4pt] &= \cos\!\left(\tfrac{\pi}{2} - x\right) \cdot (-1) = -\sin x \end{aligned}$$

So three rules give the other three, and of those three the last two come from the first by the rules for quotients. What has to be remembered is one picture: the velocity is the radius, turned a quarter turn ahead.

### Step 5: Waves inside products and chains

A wave seldom stands alone in a formula. It fades, it is squared, or its angle is something more than a straight line in t. The rules of lessons 9.4 and 9.5 handle all of that, and each case shows something that a plain wave hides.

**A wave that fades.** Strike a bell, let go of a plucked string, step onto a springboard: the swinging dies away. The usual model is a sine multiplied by a falling exponential,

$$y = e^{-at} \sin(\omega t)$$

By the product rule, with $$-a\,e^{-at}$$ for the rate of the first factor (lesson 9.6):

$$\begin{aligned} y' &= -a\,e^{-at}\sin(\omega t) + e^{-at}\,\omega\cos(\omega t) \\[4pt] &= e^{-at}\bigl(\omega\cos(\omega t) - a\sin(\omega t)\bigr) \end{aligned}$$

The exponential factor is never 0. So the curve is level exactly where the bracket is 0, and that is where

$$\tan(\omega t) = \frac{\omega}{a}$$

Take a = 1 and ω = 4. The sine alone has its first top where $$4t = \tfrac{\pi}{2}$$, at t = 0.393. The fading wave has its first top where $$\tan 4t = 4$$:

$$4t = \arctan 4 = 1.3258 \qquad\qquad t = 0.331$$

**The top comes early**, by 0.06 seconds here. The reason is worth seeing. Just before its own top the sine has almost stopped gaining. The fade has not stopped: it takes away 1 per cent of the height in every hundredth of a second, at the top as anywhere else. So a little before the sine's top the small gain of the sine no longer pays for the loss, and the product turns.

The height at that top is $$e^{-0.33145} \cdot \sin 1.3258 = 0.7179 \cdot 0.9701 = 0.696$$.

{% include figure.html name="dtrig-fade" caption="The fading wave, between the two exponential curves that bound it. The dots are its tops and bottoms. Each one comes a little before the place where the wave touches a bounding curve, which is where the plain sine has its top or bottom." %}

Two more facts come out of the same line, and people who measure vibrations use both.

- The tangent repeats after half a turn. So the level places follow one another at equal spacing, $$\tfrac{\pi}{\omega}$$ apart, top and bottom in turn. The fade moves every one of them early by the same amount. The timing of a fading wave is as regular as that of a plain one.
- From one level place to the next, the sine only changes its sign, and the exponential has lost the factor $$e^{-a\pi/\omega}$$. Here that is $$e^{-\pi/4} = 0.456$$. **Every swing is the same share of the one before.** Measure two neighbouring swings on a record and you have $$\tfrac{a}{\omega}$$ without knowing anything else about the machine.

The bracket can also be written as one wave, by the method of lesson 6.11 for adding a sine and a cosine. Put $$R = \sqrt{\omega^2 + a^2}$$ and choose the angle δ with $$\tan\delta = \tfrac{a}{\omega}$$. Then $$R\cos\delta = \omega$$ and $$R\sin\delta = a$$, and by the sum formula

$$\omega\cos(\omega t) - a\sin(\omega t) = R\cos(\omega t + \delta)$$

So the derivative of a fading wave is a fading wave again, with the same a and the same ω. Its amplitude is multiplied by $$\sqrt{\omega^2 + a^2}$$ in place of ω, and it is moved ahead by a quarter of a period and the small angle δ more. With a = 0 this is Step 3.

**A wave that is squared.** The square is the outer link, with the rate "twice the inside":

$$\begin{aligned} \left(\sin^2 x\right)' &= 2\sin x\cos x = \sin 2x \\[4pt] \left(\cos^2 x\right)' &= -2\cos x\sin x = -\sin 2x \end{aligned}$$

The double-angle formula of lesson 6.8 tidied both. Add the two lines: the derivative of $$\sin^2 x + \cos^2 x$$ is 0 at every place. It has to be. By Pythagoras that sum is the constant 1, and a constant has no slope. A check of this kind costs nothing and catches a lost sign at once.

The squares also show a doubling. The power that an alternating voltage delivers to a heater goes with $$\sin^2(\omega t)$$. Its rate of change goes with $$\omega\sin(2\omega t)$$: the power pulses at twice the frequency of the voltage, as lesson 6.8 found.

**A wave whose angle does not grow steadily.** For any inner function g,

$$\bigl(\sin g(t)\bigr)' = g'(t)\,\cos g(t)$$

In the plain wave the angle is $$g(t) = \omega t + \varphi$$, and its rate is ω. So ω is the derivative of the angle. Turn that sentence round and it becomes a definition that works for every wave, also for one that speeds up:

> The angular frequency of the wave sin g(t) at the moment t is the rate at which its angle grows, g′(t).

A bird's call glides upwards. Suppose its angle is

$$g(t) = 2\pi\left(400\,t + 100\,t^2\right)$$

for the two seconds that the call lasts. Then $$g'(t) = 2\pi\,(400 + 200\,t)$$. In waves a second, without the 2π: the call starts at 400 hertz and rises by 200 hertz each second, to 800.

Look at the two numbers 100 and 200. A pitch that rises by 200 hertz a second belongs to the term $$100\,t^2$$ in the angle, because the power rule brings down a 2. Anybody who builds such a wave by writing "the frequency, times t" inside the sine has differentiated nothing and gets a call that rises twice as fast as intended. Problem 8 is a program with exactly that mistake in it.

### Step 6: The inverse functions

Lesson 6.6 turned the sine, the cosine and the tangent round. The arcsine takes a value between −1 and 1 and gives back the angle between $$-\tfrac{\pi}{2}$$ and $$\tfrac{\pi}{2}$$ with that sine. Its graph is the mirror image of one piece of the sine in the line y = x.

A mirror in that line swaps the two axes. A tangent that climbs 3 for each step of 1 becomes a tangent that climbs 1 for each step of 3. Lesson 3.5 saw this, and Problem 11 of lesson 9.5 made a rule of it: if g undoes f, then the slope of g at the value f(x) is one over the slope of f at x. There is a quick way to use the rule that needs no formula for it.

**The arcsine.** Write $$y = \arcsin x$$. That means

$$\sin y = x$$

Differentiate both sides with respect to x. On the left is a chain, the sine of something that depends on x. On the right is x itself.

$$\cos y \cdot y' = 1 \qquad\text{so}\qquad y' = \frac{1}{\cos y}$$

The slope of the arcsine is one over the slope of the sine, each at its own place. It is still written with the angle y, and the question was asked about x. Lesson 6.6 has the bridge: a right triangle with the hypotenuse 1 and the side x across from the angle y has the third side $$\sqrt{1 - x^2}$$, so $$\cos y = \cos(\arcsin x) = \sqrt{1 - x^2}$$. The root is the positive one, because an arcsine lies in the right half of the circle, where no cosine is negative.

$$(\arcsin x)' = \frac{1}{\sqrt{1 - x^2}} \quad \text{for } -1 < x < 1$$

Test it at x = 0.5. The formula gives $$\tfrac{1}{\sqrt{0.75}} = 1.1547$$. A symmetric quotient with a thousandth to each side gives 1.1547 as well. ✓

Read the result. At x = 0 the slope is 1: near 0 the arcsine is close to x, as the sine is. As x approaches 1 or −1 the root goes to 0 and the slope grows without limit. Lesson 6.6 said that the arcsine "stands upright at its two ends", and this is the reason: the sine is level at its tops, and the mirror turns level into upright.

**What a steep inverse costs.** A phone knows how it is tilted because a small sensor in it measures the share of gravity that acts along the phone's long edge. Held level, the share is 0. Tilted up by the angle θ, it is $$s = \sin\theta$$. The phone computes $$\theta = \arcsin s$$.

No sensor is exact. Say the share is uncertain by 0.01. How uncertain is the angle? The derivative is the answer, read as a factor in the way of lesson 9.1: a small error in s is multiplied by

$$\frac{d\theta}{ds} = \frac{1}{\sqrt{1 - s^2}} = \frac{1}{\cos\theta}$$

| tilt | 1 ÷ cos θ | cost of 0.01 |
| --- | --- | --- |
| 0° | 1.00 | 0.57° |
| 30° | 1.15 | 0.66° |
| 60° | 2.00 | 1.15° |
| 85° | 11.5 | 6.6° |

The third column is the second, times 0.01 radians, in degrees. Near level the sensor is good to about half a degree. At 85° the factor says more than six degrees, and there the factor itself can no longer be trusted, because it changes too fast. The true share is 0.9962. A reading that is 0.01 too low gives $$\arcsin 0.9862 = 80.5°$$, which is 4.5° off. A reading that is 0.01 too high is 1.0062 and has no arcsine at all, and a program that calls the arcsine with it stops with an error.

The cure is not a better formula. It is a second sensor at a right angle to the first, which measures $$c = \cos\theta$$ and is at its best exactly where the first is at its worst. With both, the angle is an arctangent of $$\tfrac{s}{c}$$, and the next paragraphs show why that one is safe.

**The arccosine.** Write $$y = \arccos x$$, so that $$\cos y = x$$ with y between 0 and π. Differentiating gives $$-\sin y \cdot y' = 1$$, and the same triangle gives $$\sin y = \sqrt{1 - x^2}$$.

$$(\arccos x)' = -\frac{1}{\sqrt{1 - x^2}} \;\; \text{for } -1 < x < 1$$

It is the slope of the arcsine with a minus. So the sum $$\arcsin x + \arccos x$$ has the slope 0 everywhere between −1 and 1, and a function with the slope 0 on an interval is a constant (the sentence that lesson 9.2 marked as a debt of lesson 9.14). At x = 0 the sum is $$0 + \tfrac{\pi}{2}$$. So the two angles always add up to a right angle. In the triangle of lesson 6.6 that is plain to see: they are its two acute angles.

**The arctangent.** Write $$y = \arctan x$$, so that $$\tan y = x$$. Here the third face of Step 4 saves the triangle: the slope of the tangent is one plus the square of the tangent.

$$\begin{aligned} \left(1 + \tan^2 y\right) y' &= 1 \\[4pt] \text{so}\quad (\arctan x)' &= \frac{1}{1 + x^2} \end{aligned}$$

Test it at x = 2: the formula gives $$\tfrac15 = 0.2$$, and a symmetric quotient gives 0.2000. ✓

This derivative exists for every x. It is never negative, it is largest at 0, where it is 1, and it is never larger than that. Far out it falls like $$\tfrac{1}{x^2}$$: the arctangent flattens against its two limits, $$\tfrac{\pi}{2}$$ and $$-\tfrac{\pi}{2}$$. An error in x is never made larger by an arctangent.

Now the phone with two sensors, which computes $$\theta = \arctan\tfrac{s}{c}$$. Near upright c is small, so an error in s changes the quotient a great deal: at the rate $$\tfrac1c$$. But the quotient is then huge, and out there the arctangent is almost flat. The chain rule multiplies the two rates:

$$\frac{d\theta}{ds} = \frac{1}{1 + \left(\tfrac{s}{c}\right)^2} \cdot \frac{1}{c} = \frac{c}{c^2 + s^2}$$

For true readings $$c^2 + s^2 = 1$$, so the factor is c itself, the cosine of the tilt. It is never more than 1, and it is smallest exactly where the single sensor was at its worst. An error of 0.01 in s costs at most 0.57° at any tilt. The second sensor has errors too. The same calculation with c as the variable gives the factor $$\tfrac{-s}{c^2 + s^2} = -s$$, which is never more than 1 in size either: near upright it is the second sensor that decides, and it too costs at most 0.57°. One thing is left to repair. At exactly upright c is 0 and the quotient does not exist, and beyond upright the arctangent answers with the wrong half of the circle. That is what $$\operatorname{atan2}(s, c)$$ of lesson 6.6 is for. It has the same slopes and no gap there.

The gradient of a road is given in per cent: metres of climb for 100 metres along the map. A gradient of p per cent is the angle $$\arctan\tfrac{p}{100}$$. One more per cent adds $$\tfrac{0.01}{1 + (p/100)^2}$$ radians. On a level road that is 0.57°. On a wall of a road with a gradient of 100 per cent, which is 45°, one more per cent adds only 0.29°. Per cents of gradient are not shares of a right angle, and the derivative says by how much they differ.

{% include figure.html name="dtrig-inverse" caption="Left: the arcsine and, dashed, its slope. The slope is 1 in the middle and has no limit at the two ends, where the curve stands upright. Right: the arctangent and, dashed, its slope, which is 1 in the middle and dies away on both sides." %}

| function | derivative | for |
| --- | --- | --- |
| arcsin x | 1 ÷ √(1 − x²) | −1 < x < 1 |
| arccos x | −1 ÷ √(1 − x²) | −1 < x < 1 |
| arctan x | 1 ÷ (1 + x²) | every x |

Look at the middle column. The functions on the left are angles, and their derivatives have no angle in them, only a root and a fraction. Stage 10 reads these three lines from right to left. A quantity whose rate of change is as plain as $$\tfrac{1}{1 + x^2}$$ will turn out to be an angle, and this is how π gets into formulas that seem to have no circle in them.

**How long a swing stays where.** The derivative of an inverse function has a reading that is easy to miss. Let a point swing up and down as $$y = \sin t$$. Follow it for half a swing, from the bottom at $$t = -\tfrac{\pi}{2}$$ to the top at $$t = \tfrac{\pi}{2}$$. On the way it passes the height y at the time

$$t = \arcsin y$$

The inverse function is the timetable of the swing: put in a height, get the time. Its derivative is then the time that the point needs for each unit of height at that place, seconds for a metre, where the derivative of the sine was metres for a second. Lesson 9.6 read the slope of the logarithm in the same way, as seconds for a millibar. So

$$\frac{dt}{dy} = \frac{1}{\sqrt{1 - y^2}}$$

is the time that the swing spends per unit of height. It is small in the middle, where the point is quick, and it has no limit at the ends, where the point is slow. For an exact share, use the timetable itself. The half swing lasts π. The point is above the height 0.9 from $$\arcsin 0.9 = 1.1198$$ to $$\tfrac{\pi}{2} = 1.5708$$, which is 0.451 of time, a share of 14.4 per cent. Cut the whole range of heights, from −1 to 1, into ten bands of equal height:

| band of heights | share of the time |
| --- | --- |
| −1.0 to −0.8 | 20.5% |
| −0.8 to −0.6 | 9.0% |
| −0.6 to −0.4 | 7.4% |
| −0.4 to −0.2 | 6.7% |
| −0.2 to 0 | 6.4% |

The five bands above 0 mirror these. A swinging point spends 41 per cent of its time in the outer fifth of its range, the top band and the bottom band, and only 12.8 per cent in the fifth around the middle.

{% include figure.html name="dtrig-linger" caption="Left: half a swing, and ten bands of equal height. The swing crosses the middle bands quickly and takes a long time over the first and the last. Right: the share of the time for each unit of height. The curve is the derivative of the arcsine, divided by π. It is lowest in the middle and has no limit at the two ends." %}

The rule behind this is general, and it is worth a sentence of its own: **where a quantity changes slowly, it is found often.** Each passage through a value costs one over the speed there, in time per unit of value. Divide by the whole time, and you have the share.

- A photograph of a pendulum with a long exposure shows the bob bright at the two ends of the swing and faint in the middle.
- The voltage of a wall socket is within a tenth of its peak, on one side or the other, for 29 per cent of the time, and within a tenth of the peak's size around zero for only 6 per cent.
- Read a sine wave at a thousand random moments and count how often each value turns up: the counts pile up at the two ends. Engineers test a measuring chip by feeding it a clean sine wave and comparing its counts with this curve.

Example 2 finds the same rule in the sky, and the paper at the end of this lesson uses it to start a neural network.

### Step 7: The hyperbolic functions

Lesson 7.8 built the hyperbolic cosine and sine from the exponential function:

$$\begin{aligned} \cosh x &= \frac{e^x + e^{-x}}{2} \\[4pt] \sinh x &= \frac{e^x - e^{-x}}{2} \end{aligned}$$

Lesson 9.6 differentiated the pieces. $$e^x$$ is its own derivative, and $$e^{-x}$$ has the derivative $$-e^{-x}$$, because the inner link −x has the rate −1. That minus turns the plus between the two pieces into a minus and the minus into a plus:

$$\begin{aligned} (\cosh x)' &= \frac{e^x - e^{-x}}{2} = \sinh x \\[4pt] (\sinh x)' &= \frac{e^x + e^{-x}}{2} = \cosh x \end{aligned}$$

Each is the derivative of the other, and there is no minus sign anywhere. Lesson 7.8 promised this rule and pointed out the difference from the circle, where one of the two has a minus.

For the hyperbolic tangent, $$\tanh x = \tfrac{\sinh x}{\cosh x}$$, the quotient rule runs as in Step 4:

$$\begin{aligned} (\tanh x)' &= \frac{\cosh^2 x - \sinh^2 x}{\cosh^2 x} \\[4pt] &= \frac{1}{\cosh^2 x} = 1 - \tanh^2 x \end{aligned}$$

The top is 1 by the relation $$\cosh^2 x - \sinh^2 x = 1$$ of lesson 7.8. Put the result beside the tangent of the circle:

$$\begin{aligned} (\tan x)' &= 1 + \tan^2 x \\[4pt] (\tanh x)' &= 1 - \tanh^2 x \end{aligned}$$

One sign, and two opposite characters. The tangent's slope grows with the value, so the tangent runs away to infinity. The slope of tanh shrinks as the value approaches 1 or −1, and it shrinks in step with the distance that is left: $$1 - \tanh^2 x = (1 - \tanh x)(1 + \tanh x)$$, which near 1 is about twice that distance. By lesson 9.6 a distance that shrinks at a rate proportional to itself fades like an exponential and is never used up. So tanh never gets there. It flattens against the two levels.

| x | tanh x | slope 1 − tanh² x |
| --- | --- | --- |
| 0 | 0 | 1 |
| 0.5 | 0.4621 | 0.786 |
| 1 | 0.7616 | 0.420 |
| 2 | 0.9640 | 0.071 |
| 3 | 0.9951 | 0.010 |

**tanh and the sigmoid.** The sigmoid of lesson 9.6 is $$\sigma(x) = \tfrac{1}{1 + e^{-x}}$$. Stretch it to twice its height, move it down by 1 and squeeze it to half its width: $$2\,\sigma(2x) - 1 = \tfrac{1 - e^{-2x}}{1 + e^{-2x}}$$, and after multiplying top and bottom by $$e^x$$ that is tanh x. The two curves are the same shape. But the stretching and the squeezing both steepen the curve, by a factor 2 each:

$$(\tanh x)' = 4\,\sigma'(2x)$$

At its steepest place the sigmoid has the slope ¼, and tanh has the slope 1. The paper of lesson 9.5 put these two numbers into one sentence, "For tanh we have γ = 1 while for sigmoid we have γ = 1/4", where γ is the greatest slope. A signal that is handed back through ten sigmoids is multiplied by at most ¼ ten times. Through ten tanh units it can, at best, come through whole. Problem 10 puts numbers on this.

{% include figure.html name="dtrig-hyper" caption="Left: cosh and sinh. Each curve's height is the other curve's slope: where sinh crosses 0, cosh is level, and cosh is 1 there, which is the slope of sinh. Right: tanh and, dashed, its slope, with the slope of the sigmoid below it for comparison." %}

**One sign between swinging and running away.** Differentiate twice. With a constant k in the angle, every derivative brings out one k:

$$\begin{aligned} (\cosh kx)'' &= k^2\cosh kx \\[4pt] (\sinh kx)'' &= k^2\sinh kx \end{aligned}$$

Both satisfy $$y'' = +k^2\,y$$. Step 3 had $$y'' = -\omega^2\,y$$ for the waves. The two lines differ in one sign, and they describe opposite worlds. With the minus, a thing that is displaced is pulled back, the harder the farther out, and it swings. With the plus it is pushed away, the harder the farther out, and it runs off.

Hang a pencil of 15 centimetres by its end and tap it. For a small angle θ from the vertical, mechanics gives $$\theta'' = -k^2\theta$$ with $$k^2 = \tfrac{3g}{2L} = \tfrac{3 \cdot 9.81}{0.30} = 98.1$$, so k = 9.90 per second. It swings as a sine wave with that angular frequency, once in $$\tfrac{2\pi}{9.90} = 0.63$$ seconds.

Now stand the same pencil on its tip. The same mechanics gives $$\theta'' = +k^2\theta$$, with the same k. If it starts at rest with a lean of $$\theta_0$$, the lean follows

$$\theta(t) = \theta_0\cosh(kt)$$

Check it: the slope $$\theta_0\,k\sinh(kt)$$ is 0 at the start, and the second derivative is $$k^2$$ times θ. For large kt the cosh is close to half of $$e^{kt}$$, so the lean grows tenfold in every $$\tfrac{\ln 10}{9.90} = 0.23$$ seconds.

Suppose you set the pencil up with a lean of only a tenth of a degree. It has grown a hundredfold, to 10 degrees, when $$\cosh(kt) = 100$$, which is at kt = 5.30, a little over half a second after you let go. Now suppose you could set it up a hundred times better, with a lean of a thousandth of a degree. It takes until $$\cosh(kt) = 10{,}000$$, at kt = 9.90, which is 1.00 second. A hundred times the care buys less than half a second. That is what exponential growth means for anything that balances, and it is why a well sharpened pencil will not stay on its tip, however steady the hand.

**Their inverse functions.** The method of Step 6 works here without change. For $$y = \text{artanh}\,x$$, write $$\tanh y = x$$ and differentiate: $$(1 - \tanh^2 y)\,y' = 1$$. For $$y = \text{arsinh}\,x$$, write $$\sinh y = x$$: $$\cosh y \cdot y' = 1$$, and $$\cosh y = \sqrt{1 + \sinh^2 y}$$.

$$\begin{aligned} (\text{artanh}\,x)' &= \frac{1}{1 - x^2} \quad \text{for } -1 < x < 1 \\[4pt] (\text{arsinh}\,x)' &= \frac{1}{\sqrt{1 + x^2}} \end{aligned}$$

Set them beside $$\tfrac{1}{1 + x^2}$$ for the arctangent and $$\tfrac{1}{\sqrt{1 - x^2}}$$ for the arcsine: the same two shapes, with the signs exchanged. The paper of lesson 7.8 measured distance in its disc as $$2\,\text{artanh}\,r$$. The derivative, $$\tfrac{2}{1 - r^2}$$, is what one small step on the paper is worth in true distance at the place r: 2 at the centre, 10.5 at r = 0.9 and about 200 at r = 0.995. All the room of that disc is at its rim, and one derivative shows it.

### Step 8: Where these rules stop

Every rule of this lesson is short, and each has a place where it fails or misleads.

- **Any unit but radians.** With degrees the factor $$\tfrac{\pi}{180}$$ comes out of every sine and cosine, once for each derivative. With hertz in place of radians a second, a factor 2π is missing each time.
- **A corner made by an absolute value.** A rectified wave $$\lvert \sin x \rvert$$ has the slope cos x where the sine is positive and −cos x where it is negative. At x = 0, π, 2π and so on the two slopes are 1 and −1, and the curve has a corner with no slope, as $$\lvert x \rvert$$ had in lesson 9.1.
- **The gaps of the tangent.** At $$\tfrac{\pi}{2}$$ and every half turn from there, the tangent has no value and therefore no slope. The formula $$\tfrac{1}{\cos^2 x}$$ fails at the same places, which is honest of it. But the slope is positive on both sides of the gap, and the function is smaller after the gap than before it. "A positive slope means rising" holds on an interval, and the two sides of a gap are two intervals.
- **The ends of the arcsine and the arccosine.** At x = 1 and x = −1 these functions have values and no slope: the tangent line stands upright. Outside that range they do not exist. A computed value such as 1.0000000002, which should have been 1, makes a program stop.
- **A small angle read from its cosine.** Near x = 1 the arccosine is so steep that the last digits of x decide the angle. Lesson 6.8 met this in a formula for distances on a globe that ended in the cosine of a small angle: on a calculator with 8 digits, two houses 100 metres apart came out 0 metres apart. The derivative says where the trouble is and how bad it gets: the error in x is multiplied by $$\tfrac{1}{\sqrt{1 - x^2}}$$.
- **An inverse that jumps.** $$\arctan(\tan x)$$ has the slope 1 wherever it has a slope: the chain rule gives $$\tfrac{1}{1 + \tan^2 x} \cdot (1 + \tan^2 x)$$. It is still not x. It climbs from $$-\tfrac{\pi}{2}$$ to $$\tfrac{\pi}{2}$$, drops back and climbs again, in a sawtooth. The same slope means the same function up to a constant on one interval only, and each tooth has its own constant. Anybody who recovers an angle from measurements with an arctangent has to put the jumps back by hand.
- **Measured data.** A record of a motion is the motion plus small errors, and the errors are usually fast. Step 3 says what a derivative does to something small and fast. Example 3 shows how that can ruin a result, and what to do about it.

## Where the formula comes from

The picture of Step 1 is convincing, and it is still a picture. It took for granted that a point on a circle moves "along the circle" in a sense that can be divided by a time. This section proves the two basic rules from the sum formulas of lesson 6.8 and the limits of lesson 8.3, and then proves the things that the steps only used: that the inverse functions have derivatives at all, and that nothing except a sine wave satisfies the equation of Step 3.

**One identity does most of the work.** Write the sum formula of lesson 6.8 for a sum and for a difference:

$$\begin{aligned} \sin(u + v) &= \sin u\cos v + \cos u\sin v \\[4pt] \sin(u - v) &= \sin u\cos v - \cos u\sin v \end{aligned}$$

Subtract the second line from the first. The first products cancel, and the second ones add:

$$\sin(u + v) - \sin(u - v) = 2\cos u\,\sin v$$

It turns a difference of two sines into a product, and a difference of two values is what the top of every difference quotient is.

**The sine.** For the quotient from x to x + h, the two angles are x + h and x. Choose u halfway between them and v as half of the step: $$u = x + \tfrac h2$$ and $$v = \tfrac h2$$. Then u + v = x + h and u − v = x, and the identity says $$\sin(x + h) - \sin x = 2\cos\!\left(x + \tfrac h2\right)\sin\tfrac h2$$. Divide by h, and write the 2 below as a division of h by 2:

$$\frac{\sin(x + h) - \sin x}{h} = \cos\!\left(x + \frac h2\right) \cdot \frac{\sin\frac h2}{\frac h2}$$

This holds exactly, for every step h that is not 0. Now let h go to 0. The second factor is $$\tfrac{\sin z}{z}$$ with $$z = \tfrac h2$$, and lesson 8.3 proved that it goes to 1. The first factor goes to cos x, because the cosine is continuous (lesson 8.7). By the product law for limits the quotient goes to $$\cos x \cdot 1$$.

$$(\sin x)' = \cos x$$

The exact line before the limit is worth a second look, because the picture of Step 1 is in it, piece by piece. The quotient is the slope of a chord of the sine curve. It is the cosine at the middle of the step, which is the upward part of an arrow at a right angle to the radius there. And it is multiplied by a factor a little below 1. That factor is the length of a chord of the unit circle divided by the length of its arc: a chord under the angle h is $$2\sin\tfrac h2$$ long, as two right triangles with the angle $$\tfrac h2$$ at the centre show, and the arc is h long. "The speed is 1" was the statement that chord and arc agree in the limit, and that is the limit of lesson 8.3.

**The symmetric quotient of a sine.** Use the identity once more, now with u = x and v = h:

$$\frac{\sin(x + h) - \sin(x - h)}{2h} = \cos x \cdot \frac{\sin h}{h}$$

For the sine, the symmetric quotient is the true slope times a factor that does not depend on the place x at all. With h = 0.001 the factor is $$1 - \tfrac{h^2}{6}$$ by lesson 6.14, which is 0.99999983. That is why the table of Step 1 agreed with the cosine in every digit. Problem 11 uses this line to say how finely a wave must be sampled before its slopes can be trusted.

**The cosine.** The same route works, with the sum formula of the cosine: subtracting $$\cos(u - v)$$ from $$\cos(u + v)$$ leaves $$-2\sin u\sin v$$, and the quotient becomes $$-\sin\!\left(x + \tfrac h2\right)$$ times the same factor. Shorter: $$\cos x = \sin\!\left(x + \tfrac{\pi}{2}\right)$$, and by lesson 9.2 a shift of the input shifts the derivative with it. So the derivative is $$\cos\!\left(x + \tfrac{\pi}{2}\right) = -\sin x$$.

**The inverse functions.** Step 6 wrote $$\sin y = x$$ and differentiated both sides. That used the chain rule on y as a function of x, and the chain rule needs y to have a derivative. So the method finds the derivative if there is one. Here is the proof that there is one.

Take x between −1 and 1 and let $$y = \arcsin x$$. For a small step h let $$y + k = \arcsin(x + h)$$. So k is the step in the angle that belongs to the step h in the value, and k is not 0, because the arcsine never takes a value twice. Then $$x + h = \sin(y + k)$$ and $$x = \sin y$$, so $$h = \sin(y + k) - \sin y$$, and

$$\begin{aligned} & \frac{\arcsin(x + h) - \arcsin x}{h} \\[4pt] &\quad = \frac{k}{\sin(y + k) - \sin y} \\[4pt] &\quad = 1 \div \frac{\sin(y + k) - \sin y}{k} \end{aligned}$$

The quotient of the inverse function is one over a quotient of the function, between the same two points. That is the mirror of lesson 3.5 in one line.

Now let h go to 0. If k goes to 0 with it, the quotient under the division sign goes to cos y, which is not 0 for an angle strictly between $$-\tfrac{\pi}{2}$$ and $$\tfrac{\pi}{2}$$, and the quotient law for limits gives $$\tfrac{1}{\cos y}$$.

Does k go to 0? Take any small tolerance ε for the angle, as in lesson 8.8. The sine rises on its piece, so

$$\sin(y - \varepsilon) < x < \sin(y + \varepsilon)$$

Every value between those two outer numbers has its arcsine between y − ε and y + ε, because the arcsine rises as well. So as soon as h is small enough for x + h to lie between them, the step k is smaller than ε. The arcsine is continuous, and the proof is complete.

Nothing in it was special to the sine. For any function f that rises or falls on an interval and has a slope other than 0 at the place y, its inverse g has the slope

$$g'(x) = \frac{1}{f'(y)} \qquad\text{where } y = g(x)$$

Where the slope of f is 0, the division fails, and the inverse stands upright there. That is what happens at the two ends of the arcsine, and what happened to the cube root at 0 in lesson 9.5.

**The hyperbolic functions** need no limit of their own. They are sums and multiples of $$e^x$$ and $$e^{-x}$$, and lessons 9.3 and 9.6 supply the rest.

**Nothing but sine waves.** Step 3 said that the waves of the angular frequency ω are the only functions with $$y'' = -\omega^2 y$$. Here is why. Let y be any function that satisfies the equation at every moment.

First, form the quantity

$$E = y'^{\,2} + \omega^2 y^2$$

and differentiate it. Each square is a chain:

$$\begin{aligned} E' &= 2\,y'\,y'' + 2\,\omega^2\,y\,y' \\[4pt] &= 2\,y'\left(y'' + \omega^2 y\right) = 0 \end{aligned}$$

The bracket is 0 by the equation. So E has the slope 0 at every moment and is a constant, by the sentence of lesson 9.2 that lesson 9.14 will prove. For a mass on a spring this constant is the energy, up to the factor half the mass: the first term belongs to the motion and the second to the spring. The trolley of lesson 6.7 passed its 0.09 joules back and forth between the two and never lost any.

Second, build the wave that starts as y starts, with the same position and the same speed at t = 0:

$$c(t) = y(0)\cos(\omega t) + \frac{y'(0)}{\omega}\sin(\omega t)$$

It satisfies the equation, by Step 3 and the rules for sums and multiples. Its value at 0 is y(0), and its slope at 0 is $$\tfrac{y'(0)}{\omega} \cdot \omega = y'(0)$$.

Third, look at the difference $$d = y - c$$. It satisfies the equation too: $$d'' = y'' - c'' = -\omega^2 (y - c)$$. And it starts with d(0) = 0 and d′(0) = 0. So its own constant E is 0 at the start, and therefore 0 always:

$$d'^{\,2} + \omega^2 d^2 = 0$$

A sum of two squares is 0 only if both squares are 0. So d is 0 at every moment, and y is the wave c.

A system that obeys $$y'' = -\omega^2 y$$ has no choice about its frequency and none about its shape. All that the start can decide is the amplitude and the phase, and it takes exactly two numbers to decide them: where the thing is at the start, and how fast it moves. Lesson 9.6 proved the same kind of statement for $$y' = ky$$, where one number was enough.

**And with the other sign.** For $$y'' = +k^2 y$$ the quantity $$y'^{\,2} - k^2 y^2$$ is constant by the same calculation, but a difference of two squares can be 0 without both being 0, so the argument above does not go through. Another one does. Put $$u = y' - ky$$. Then

$$\begin{aligned} u' &= y'' - k\,y' = k^2 y - k\,y' \\[4pt] &= -k\,(y' - ky) = -k\,u \end{aligned}$$

By lesson 9.6 a function whose rate is −k times itself is a multiple of $$e^{-kt}$$. In the same way $$w = y' + ky$$ has $$w' = k\,w$$ and is a multiple of $$e^{kt}$$. And $$y = \tfrac{w - u}{2k}$$. So every solution is a mix of $$e^{kt}$$ and $$e^{-kt}$$, which is the same as a mix of cosh kt and sinh kt. Unless the start is chosen so that the growing part is missing exactly, it wins. The pencil on its tip falls.

**Rebuild, do not memorise.** If the rules of this lesson are gone one day, they come back in this order.

- *Sine and cosine.* A point on the unit circle. Its velocity is the radius, turned a quarter turn ahead. The upward part of that arrow is the slope of the sine, and its sideways part is the slope of the cosine.
- *The sign.* The cosine starts at its top, so it starts by falling. The sine starts at 0 and rises with the slope 1.
- *A wave in time.* Each derivative multiplies by ω and moves the wave a quarter of a period ahead. Two derivatives give the wave back, times $$-\omega^2$$.
- *Tangent and the rest.* Quotients of sine and cosine, by the quotient rule, with Pythagoras to tidy the top. A co-function gets a minus.
- *An inverse function.* Write the equation the other way round, $$\sin y = x$$, differentiate both sides, and use a triangle to turn the angle back into x.
- *A hyperbolic function.* Write it with $$e^x$$ and $$e^{-x}$$.
- *In doubt about a factor or a sign.* Take one place and one small step, in radians, and look.

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: A lift that bounces

A hospital lift stops at a floor, and a bed with a patient is rolled in, 400 kilograms with the two nurses who push it. The cabin hangs on long steel ropes, and a steel rope is a stiff spring. Under the new load the floor of the cabin sinks, overshoots, and bounces before it comes to rest 10 millimetres lower than it was. The maker of the lift describes the sinking, in millimetres, t seconds after the load is on:

$$s(t) = 10\left[1 - e^{-2t}\left(\cos 10t + 0.2\sin 10t\right)\right]$$

**Asked.** (a) The rate of sinking, in its simplest form. (b) How deep does the floor go at most, and when? How do the later swings compare? (c) The lift corrects its level with the motor, and it must not start before the bounce is surely smaller than 1 millimetre. How long should it wait? (d) When does the floor sink fastest, and how fast?

**Plan.** The bracket is a product of a falling exponential and a mix of two waves: product rule, with the chain rule for each factor. Then the rate is a formula, and its zeros are the tops and bottoms of the bounce. For (c), bound the bouncing part by its fading amplitude. For (d), differentiate once more and look for a zero.

{% include figure.html name="dtrig-lift" caption="The sinking of the cabin floor in the first two seconds. The dashed curves are 10 millimetres plus and minus the fading amplitude of the bounce. The dots mark the deepest and the highest places, which come at equal intervals of time." %}

**Work.** (a) Call the bouncing part $$B(t) = e^{-2t}\left(\cos 10t + 0.2\sin 10t\right)$$. The first factor has the rate $$-2e^{-2t}$$. The second has the rate $$-10\sin 10t + 2\cos 10t$$, because each wave hands on its inner 10.

$$\begin{aligned} B' = {} & -2e^{-2t}\left(\cos 10t + 0.2\sin 10t\right) \\[4pt] & + e^{-2t}\left(-10\sin 10t + 2\cos 10t\right) \end{aligned}$$

Collect inside one bracket. The cosines are −2 and +2, and they cancel. The sines are −0.4 and −10.

$$B' = -10.4\,e^{-2t}\sin 10t$$

Since $$s = 10\,(1 - B)$$, the rate of sinking is −10 times this:

$$s'(t) = 104\,e^{-2t}\sin 10t \text{ mm a second}$$

The cancelling is no accident. At t = 0 the formula gives s = 0 and s′ = 0: the floor starts at its old level and at rest. The 0.2 in the maker's formula is exactly the share of sine that it takes to make the start a start from rest, and it is $$\tfrac{a}{\omega} = \tfrac{2}{10}$$.

(b) The rate is 0 where $$\sin 10t = 0$$: at t = 0 and then every $$\tfrac{\pi}{10} = 0.314$$ seconds. At those moments the sine in s is 0 and the cosine is −1 or +1 in turn. In the table t is in seconds, and s and its distance from the final level of 10 are in millimetres.

| t | $$e^{-2t}$$ | s | off by |
| --- | --- | --- | --- |
| 0.314 | 0.5335 | 15.33 | 5.33 too deep |
| 0.628 | 0.2846 | 7.15 | 2.85 too high |
| 0.942 | 0.1518 | 11.52 | 1.52 too deep |
| 1.257 | 0.0810 | 9.19 | 0.81 too high |
| 1.571 | 0.0432 | 10.43 | 0.43 too deep |

The deepest point comes after 0.314 seconds, and it is 15.33 millimetres: the floor overshoots its final level by 53 per cent of the whole sinking. Each swing is $$e^{-\pi/5} = 0.5335$$ of the one before, as Step 5 said it would be: $$5.335 \cdot 0.5335 = 2.846$$, and so on down the last column.

(c) The distance from the final level is $$10\,\lvert B(t) \rvert$$. By lesson 6.11 the mix $$\cos 10t + 0.2\sin 10t$$ is a single wave with the amplitude $$\sqrt{1 + 0.2^2} = 1.02$$. So

$$\lvert s(t) - 10 \rvert \le 10.2\,e^{-2t}$$

and the right side is below 1 as soon as $$e^{2t} > 10.2$$, which is at $$t = \tfrac{\ln 10.2}{2} = 1.16$$ seconds. The lift should wait 1.2 seconds.

The table agrees: the swing at 0.942 seconds is still 1.52, and the one at 1.257 seconds is 0.81. The exact moment at which the floor comes within a millimetre for good lies between them, at 1.03 seconds, and finding it means solving an equation with a wave and an exponential in it. The bound is on the safe side and takes one line. That is the usual trade when a fading wave has to be kept inside a tolerance.

(d) The sinking is fastest where the rate s′ is itself level. Differentiate it, again by the product rule:

$$s'' = 104\,e^{-2t}\left(10\cos 10t - 2\sin 10t\right)$$

The bracket is 0 where $$\tan 10t = 5$$. The first such moment has $$10t = \arctan 5 = 1.3734$$, so t = 0.137 seconds. There

$$\begin{aligned} s' &= 104 \cdot e^{-0.2747} \cdot \sin 1.3734 \\[4pt] &= 104 \cdot 0.7598 \cdot 0.9806 \\[4pt] &= 77.5 \text{ mm a second} \end{aligned}$$

Without the fade the rate would be a plain sine wave, with its top a quarter of a period after the start, at 0.157 seconds. The fade moves that moment early as well.

**Close.** Test the rate formula against the function itself, at t = 0.1. The formula for s gives $$s(0.101) = 4.2703$$ and $$s(0.099) = 4.1270$$, and their difference over 0.002 is 71.65. The rate formula gives $$104 \cdot 0.8187 \cdot 0.8415 = 71.65$$. ✓

Read the result as the nurse would. Within a fifth of a second the floor of the lift is a step down, and for the next second that step moves, between 7 and 15 millimetres deep. After 1.2 seconds the bounce is over, and the motor can lift the cabin the last 10 millimetres back to the level of the corridor. And an engineer who has only the recorded curve can read the lift's two constants from it: the spacing of the swings, 0.314 seconds, gives ω = 10, and the ratio of two swings, 0.53, gives $$e^{-a\pi/10}$$ and with it a = 2.

**Answer:** (a) $$s' = 104\,e^{-2t}\sin 10t$$. (b) 15.33 mm after 0.314 s, and each swing is 0.53 of the one before. (c) 1.2 s. (d) After 0.137 s, at 77.5 mm/s.

### Example 2: Your move. Why the rainbow stands at 42 degrees

Sunlight falls on a raindrop, a small ball of water. A ray that meets the drop is bent as it enters, crosses the drop, is thrown back once from the far side, crosses again and is bent once more as it leaves. Where the ray comes out depends on where it went in.

Measure where it went in by the angle i between the ray and the line that stands at right angles to the surface at that place. A ray that hits the middle of the drop has i = 0. A ray that grazes the edge has i = 90°. Inside the drop the ray makes the angle r with the same line, and the two angles obey the law of refraction from Problem 7 of lesson 6.6,

$$\sin i = n\,\sin r$$

with n = 1.333 for water, one digit more than that lesson used.

{% include figure.html name="dtrig-drop" caption="One ray in a raindrop. It is bent on the way in, thrown back once inside and bent again on the way out. The angle i outside and the angle r inside are measured from the radius, which stands at right angles to the surface. Altogether the ray has been turned by the angle D." %}

Add up how far the ray is turned from its first direction. Going in, it turns by i − r. At the back it turns by 180° − 2r. Going out, it turns by i − r once more. In radians, with r written out:

$$D(i) = \pi + 2i - 4\arcsin\!\left(\frac{\sin i}{n}\right)$$

A ray through the middle, with i = 0, has D = π: it comes straight back.

**Asked.** (a) Find D′(i). (b) At which angle i is the turning D level, and how large is D there? Is it a largest or a smallest value? (c) Work out D for i = 0°, 20°, 40°, 50°, 55°, 65°, 70°, 80° and 90°, and say what the table means for the light that comes back from a cloud of drops. (d) Red light has n = 1.331 in water, and violet light has n = 1.343. Do part (b) for both.

Work each part before you open it.

<details class="check" markdown="1">
<summary>Part (a): the rate of the turning</summary>

The arcsine is the outer link, and $$\tfrac{\sin i}{n}$$ is the inner one, with the rate $$\tfrac{\cos i}{n}$$.

$$\begin{aligned} \frac{d}{di}\arcsin\!\left(\frac{\sin i}{n}\right) &= \frac{1}{\sqrt{1 - \tfrac{\sin^2 i}{n^2}}} \cdot \frac{\cos i}{n} \\[4pt] &= \frac{\cos i}{\sqrt{n^2 - \sin^2 i}} \end{aligned}$$

The last step took the n under the root, where it became n². So

$$D'(i) = 2 - \frac{4\cos i}{\sqrt{n^2 - \sin^2 i}}$$

A test at i = 0: $$D' = 2 - \tfrac{4}{1.333} = -1.001$$. A ray that goes in a little off the middle is turned a little less than half a turn, and for each degree that it is off, by about one degree less.

</details>

<details class="check" markdown="1">
<summary>Part (b): where the turning is level</summary>

D′ = 0 means $$2\cos i = \sqrt{n^2 - \sin^2 i}$$. Both sides are positive for an angle between 0° and 90°, so squaring loses nothing.

$$\begin{aligned} 4\cos^2 i &= n^2 - \sin^2 i = n^2 - 1 + \cos^2 i \\[4pt] \text{so}\quad \cos^2 i &= \frac{n^2 - 1}{3} \end{aligned}$$

With n = 1.333: $$n^2 = 1.776889$$, and $$\cos^2 i = \tfrac{0.776889}{3} = 0.258963$$. So cos i = 0.50888 and

$$i = 59.41°$$

Then $$\sin r = \tfrac{\sin 59.41°}{1.333} = \tfrac{0.860831}{1.333} = 0.645785$$, so r = 40.225°, and

$$\begin{aligned} D &= 180° + 2 \cdot 59.41° - 4 \cdot 40.225° \\[4pt] &= 180° + 118.82° - 160.90° = 137.92° \end{aligned}$$

Before this angle D′ is negative, as the test at i = 0 showed, and after it D′ is positive: at i = 90° the cosine is 0 and D′ = 2. So D falls, turns and rises. **137.9° is the smallest turning that any ray gets.**

</details>

<details class="check" markdown="1">
<summary>Part (c): the table, and why there is a bow</summary>

| i | r | D |
| --- | --- | --- |
| 0° | 0° | 180.0° |
| 20° | 14.867° | 160.5° |
| 40° | 28.830° | 144.7° |
| 50° | 35.077° | 139.7° |
| 55° | 37.917° | 138.3° |
| 59.41° | 40.225° | 137.9° |
| 65° | 42.836° | 138.7° |
| 70° | 44.825° | 140.7° |
| 80° | 47.628° | 149.5° |
| 90° | 48.607° | 165.6° |

The Sun lights the whole face of the drop evenly, so rays go in at every angle i. They do not come out evenly. The rays between i = 0° and 20° are spread over almost 20° of directions. The rays between i = 55° and 65° all come out between 137.9° and 138.7°, inside less than one degree.

Near the place where D′ = 0, a change of i hardly changes D. So a wide bundle of rays that enter side by side leaves in almost one direction. Follow it with exact numbers: every ray that enters between i = 52.5° and i = 65.8° is turned by less than 138.92°, within one degree of the least turning. Those rays cover the ring of the drop's face between the radii sin 52.5° and sin 65.8° of the drop's radius, and that ring is

$$\begin{aligned} \sin^2 65.8° - \sin^2 52.5° &= 0.832 - 0.629 \\[4pt] &= 0.203 \end{aligned}$$

of the face. A fifth of all the rays that take this path through the drop come out within a single degree. (The drop does not throw every ray back equally well. With that counted in, it is a little more than a fifth of the light.)

This is the rule of Step 6 in another place: **where a quantity changes slowly, it is found often.** There it was a height that changes slowly in time. Here it is a direction that changes slowly from ray to ray.

{% include figure.html name="dtrig-bow" caption="The turning D against the angle i at which the ray goes in. The curve is level at 59.4°, where D is smallest. All the rays that go in under the thick part of the curve come out within one degree of that smallest turning." %}

Now stand with your back to the Sun and look at a curtain of rain. Light that has been turned by a full 180° comes back to you from the point exactly opposite the Sun, where the shadow of your head lies. Light that has been turned by 137.9° comes from a direction that is 180° − 137.9° = 42.1° away from that point. So the drops that send you their concentrated light are the ones that you see 42° away from the shadow of your head, in every direction: a circle. The ground cuts off its lower part, and what is left is a bow.

No ray is turned by less than 137.9°, so no light of this kind reaches you from farther out than 42°. That is why the sky is brighter inside a rainbow than outside it, something that every photograph of a bow shows and few people have noticed.

</details>

<details class="check" markdown="1">
<summary>Part (d): the colours</summary>

The same three lines, with the two values of n.

| | red | violet |
| --- | --- | --- |
| n | 1.331 | 1.343 |
| cos² i = (n² − 1) ÷ 3 | 0.257187 | 0.267883 |
| i | 59.527° | 58.830° |
| r | 40.356° | 39.577° |
| D | 137.63° | 139.35° |
| 180° − D | 42.37° | 40.65° |

Red light piles up 42.37° from the shadow of your head and violet light 40.65° from it. The colours between them lie between. The bow is a band 1.72° wide, more than three times the width of the Moon, with red on the outside.

A number that differs between the colours by less than one per cent, 1.331 against 1.343, has been turned into a band that anybody can see. It could happen only at a place where D′ = 0. Everywhere else the colours also leave in slightly different directions, but there the light of each colour is spread thin, the colours overlap, and the eye sees white.

</details>

**Close.** The method was the chain rule with an arcsine as the outer link, and then a search for the place where a derivative is 0. The result is older than the method. That the bow stands at 42° was measured in the 13th century, by Roger Bacon among others. René Descartes found the reason in 1637, by working through a table of rays like the one in part (c), before there was a calculus. With a derivative it takes three lines, and the three lines also say why the bow is bright.

**Answer:** (a) $$D' = 2 - \tfrac{4\cos i}{\sqrt{n^2 - \sin^2 i}}$$. (b) At i = 59.41°, where D = 137.9° is the smallest turning. (c) A fifth of the returning light leaves within one degree of that direction, 42.1° from the point opposite the Sun. (d) Red at 42.37°, violet at 40.65°.

### Example 3: Off the usual path. The acceleration that was not there

A physiotherapist films a patient who does slow knee bends: down and up once every two seconds, with the hip moving 25 centimetres to each side of its middle height. She holds the phone in her hand and films in slow motion, at 240 frames a second. An app finds the hip in every frame and draws its height against the time. The curve is a clean wave, as it should be.

From the height the app works out the acceleration, by differentiating twice, and from the acceleration the load on the knees. She expects a top acceleration of

$$A\,\omega^2 = 0.25 \cdot \pi^2 = 2.47 \text{ m/s}^2$$

because one bend in two seconds is ω = π radians a second. That is a quarter of g, a gentle exercise. The app reports peaks of 6.4.

**The wrong turn.** "The curve is clean. Look closely and it has a ripple of about a millimetre on it, from my hand. A millimetre in 250 is 0.4 per cent. So the acceleration is good to 0.4 per cent as well, and the 6.4 is real: the patient moves more violently than it looks."

It is the natural thing to think. An error of 0.4 per cent in the data should make an error of about 0.4 per cent in what is computed from the data. For a product or for a mean of positive numbers that is roughly true. For a derivative it is false, and Step 3 says by how much.

**Plan.** Write the record as the sum of what the patient does and what the hand does. Differentiate the two parts separately, which the sum rule of lesson 9.3 allows. Then compare their sizes after each derivative.

**Work.** A hand that holds something still trembles a little, about ten times a second. So the record, in metres, is

$$y(t) = 0.25\sin(\pi t) + 0.001\sin(20\pi t)$$

Each part is a wave, and each derivative multiplies each wave by its own ω: π for the bend and 20π = 62.8 for the tremor. The last column of the table is the tremor's number divided by the bend's.

| | bend | tremor | ratio |
| --- | --- | --- | --- |
| ω | 3.14 | 62.8 | 20 |
| height, A | 0.25 m | 0.001 m | 0.004 |
| speed, Aω | 0.785 m/s | 0.0628 m/s | 0.08 |
| acceleration, Aω² | 2.47 m/s² | 3.95 m/s² | 1.6 |

The tremor is 0.4 per cent of the height, 8 per cent of the speed and 160 per cent of the acceleration. Each derivative multiplied its share by 20, the ratio of the two frequencies. In the acceleration the hand is the larger part. Where a peak of the tremor falls on a peak of the bend, the two add up to 2.47 + 3.95 = 6.42, and with twenty tremors to each bend that happens in every bend. The app's 6.4 is the therapist's hand.

{% include figure.html name="dtrig-squat" caption="Two seconds of the record: the height of the hip, and the speed and the acceleration that follow from it by differentiating. In the height the tremor of the hand cannot be seen. In the speed it is a ripple. In the acceleration it is larger than the motion of the patient." %}

**Close.** Check the claim on the record itself, without any theory. The acceleration curve that the app draws wiggles ten times a second. No human being bends the knees ten times a second. That part of the curve cannot be the patient.

*How to notice:* before you differentiate a record, ask what the fastest thing in it is, however small. Multiply its size by its ω once for each derivative, and compare with the same product for the thing you want. And look at the result: if it wiggles faster than the thing you measured can move, you are looking at your instrument.

What can be done about it? There are three ways, and all of them are in use.

- **Smooth first, then differentiate.** At 240 frames a second, 24 frames in a row span exactly one period of a tremor of 10 a second. Their mean has no tremor in it, by the same sum of arrows that removed the hum from the heartbeat in lesson 7.7, and the slow knee bend keeps 99.6 per cent of its size. A real tremor is not one clean wave, so the cure is not perfect, and every smoothing also blurs fast things that are real.
- **Measure the derivative itself.** A small acceleration sensor strapped to the hip reads the acceleration itself, with gravity added to it: at rest it shows 9.81, and that has to be taken off. Nothing has to be differentiated, and the tremor of a hand is not in it at all.
- **Keep the instrument still.** A phone on a tripod has no tremor.

The mirror image of this trap is waiting in Stage 10. Going from an acceleration back to a position divides each wave by its ω, twice. Then fast disturbances shrink and slow ones grow, and a sensor's tiny, slow drift becomes a position that wanders off by metres.

**Answer:** The patient's acceleration peaks at 2.47 m/s². The other 3.95 comes from a tremor of one millimetre, which two derivatives have multiplied by 20 twice, relative to the motion.

## What people get wrong

- **The derivative of the cosine is the sine.** It is minus the sine. *How to notice:* the cosine starts at its highest value, so just after 0 it must fall, and its slope must be negative there. Or think of the circle: in the first quarter the point moves to the left.
- **The inner factor is forgotten.** The derivative of $$\sin(3x)$$ is $$3\cos(3x)$$ and not $$\cos(3x)$$. *How to notice:* a wave that swings three times as often is three times as steep at its crossings. Look at the slope at 0: it is 3.
- **Hertz in place of radians a second.** The ω in $$A\omega$$ and $$A\omega^2$$ is 2π times the number of waves a second. *How to notice:* a result that is off by a factor near 6 or near 40.
- **Degrees.** Every derivative of a sine or a cosine in degrees carries the factor 0.01745. *How to notice:* a slope check on a calculator in degree mode comes out about 57 times too small.
- **The raised −1 read as a reciprocal.** $$\sin^{-1} x$$ on a calculator key is the arcsine, with the derivative $$\tfrac{1}{\sqrt{1 - x^2}}$$. One over the sine is the cosecant, with the derivative $$-\csc x\cot x$$. *How to notice:* at x = 0.5 the arcsine is 0.524 and one over the sine is 2.09. They are different functions.
- **A small error stays small.** Under a derivative each wave is multiplied by its own ω. So relative to a slower signal an error grows by the ratio of the two, once for each derivative: 20 in Example 3. *How to notice:* the differentiated curve wiggles faster than the thing that was measured can move.
- **The same signs for the hyperbolic functions.** The derivative of cosh is plus sinh, and the slope of tanh is $$1 - \tanh^2$$, where the slope of the tangent is $$1 + \tan^2$$. *How to notice:* cosh has its lowest point at 0 and rises to the right of it, so its slope is positive there, as sinh is.
- **The top of a fading wave is under the top of its sine.** It comes earlier. *How to notice:* at the sine's top the sine is level and the fade is still pulling down, so the product is already falling.
- **The arcsine can be trusted everywhere it is defined.** Near 1 and −1 its slope has no limit, and every error in x is magnified. *How to notice:* work out $$\tfrac{1}{\sqrt{1 - x^2}}$$ for the value in hand. At x = 0.999 it is 22.
- **A slope of 0 on each piece means one constant.** $$\arctan x + \arctan\tfrac1x$$ has the slope 0 wherever it is defined and still takes two different values. *How to notice:* check whether the domain is one interval. Here 0 is missing. Problem 3 has the details.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Differentiate, and give the slope at the place named.

- (a) $$y = 3\sin x - 2\cos x$$, at x = 0
- (b) $$y = \sin 5x$$, at x = 0.2
- (c) $$y = \cos\left(x^2\right)$$, at x = 1
- (d) $$y = x^2\sin x$$, at x = π
- (e) $$y = \tan 3x$$, at x = 0.2
- (f) $$y = e^{-2x}\cos 4x$$, at x = 0

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Term by term: $$y' = 3\cos x + 2\sin x$$, because the cosine brings its own minus to meet the one in front. At 0 the slope is 3.

(b) The inner link 5x hands on a 5: $$y' = 5\cos 5x$$. At 0.2 that is $$5\cos 1 = 5 \cdot 0.54030 = 2.7015$$.

(c) The inner link is $$x^2$$, with the rate 2x: $$y' = -2x\sin\left(x^2\right)$$. At 1 that is $$-2\sin 1 = -2 \cdot 0.8415 = -1.683$$.

(d) A product: $$y' = 2x\sin x + x^2\cos x$$. At π the sine is 0 and the cosine is −1, so the slope is $$-\pi^2 = -9.870$$.

(e) $$y' = \tfrac{3}{\cos^2 3x} = 3\left(1 + \tan^2 3x\right)$$. At 0.2 the angle is 0.6, and $$\tan 0.6 = 0.68414$$. The slope is $$3\,(1 + 0.46805) = 4.404$$.

(f) A product of two chains: $$y' = -2e^{-2x}\cos 4x - 4e^{-2x}\sin 4x = -2e^{-2x}\left(\cos 4x + 2\sin 4x\right)$$. At 0 the slope is −2.

**Check.** One symmetric quotient, for (c), with a thousandth to each side: $$\cos(1.002001) = 0.538617$$ and $$\cos(0.998001) = 0.541983$$. Their difference is −0.003366, and divided by 0.002 it is −1.683. ✓

**Answer:** (a) $$3\cos x + 2\sin x$$; 3. (b) $$5\cos 5x$$; 2.7015. (c) $$-2x\sin\left(x^2\right)$$; −1.683. (d) $$2x\sin x + x^2\cos x$$; −9.870. (e) $$\tfrac{3}{\cos^2 3x}$$; 4.404. (f) $$-2e^{-2x}\left(\cos 4x + 2\sin 4x\right)$$; −2.

</details>

**2.** The unit of the angle.

- (a) A table gives $$\sin 45° = 0.70711$$ and $$\sin 46° = 0.71934$$. By how much does the sine change for one degree there? Compare with $$\cos 45°$$, explain the difference with the chain rule, and test your explanation at 45.5°.
- (b) Write the derivatives of $$\cos(x°)$$ and of $$\tan(x°)$$ with respect to x, and the second derivative of $$\sin(x°)$$.
- (c) A jigsaw moves its blade up and down 3,000 times a minute, 13 millimetres to each side of the middle. Find the top speed of the blade and its top acceleration, and give the acceleration in multiples of g = 9.81 m/s².
- (d) A colleague works out part (c) and gets 0.65 m/s and 32.5 m/s². What did he do?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The change is $$0.71934 - 0.70711 = 0.01223$$ for one degree. The cosine of 45° is 0.70711, about 58 times as much. The function "sine of x degrees" is the sine of $$\tfrac{\pi}{180}x$$ radians, and the inner link has the rate $$\tfrac{\pi}{180} = 0.017453$$. So the slope per degree is $$0.017453\cos(x°)$$. In the middle of the step, at 45.5°, that is $$0.017453 \cdot 0.70091 = 0.01223$$. ✓

(b) Each function gets the factor once:

$$\begin{aligned} \frac{d}{dx}\cos(x°) &= -\frac{\pi}{180}\sin(x°) \\[4pt] \frac{d}{dx}\tan(x°) &= \frac{\pi}{180} \cdot \frac{1}{\cos^2(x°)} \end{aligned}$$

A second derivative gets it twice: $$-\left(\tfrac{\pi}{180}\right)^2\sin(x°) = -0.0003046\,\sin(x°)$$.

(c) 3,000 strokes a minute are 50 a second, so $$\omega = 2\pi \cdot 50 = 314.16$$ radians a second. With A = 0.013 m:

$$\begin{aligned} A\omega &= 0.013 \cdot 314.16 = 4.084 \text{ m/s} \\[4pt] A\omega^2 &= 4.084 \cdot 314.16 = 1{,}283 \text{ m/s}^2 \end{aligned}$$

That is $$\tfrac{1283}{9.81} = 131$$ times g. A blade of 10 grams is pulled to and fro with the weight of 1.3 kilograms, a hundred times a second in alternating directions. It is why the saw shakes in the hand and why thin blades snap.

(d) $$0.65 = 0.013 \cdot 50$$ and $$32.5 = 0.013 \cdot 50^2$$. He used the 50 waves a second as ω. His speed is too small by 2π = 6.28 and his acceleration by 4π² = 39.5.

**Check.** For (d): $$\tfrac{4.084}{0.65} = 6.28$$ and $$\tfrac{1283}{32.5} = 39.5$$. ✓

**Answer:** (a) 0.01223 per degree, which is $$\tfrac{\pi}{180}\cos(45.5°)$$. (b) $$-\tfrac{\pi}{180}\sin(x°)$$, $$\tfrac{\pi}{180}\sec^2(x°)$$ and $$-\left(\tfrac{\pi}{180}\right)^2\sin(x°)$$. (c) 4.08 m/s and 1,283 m/s², 131 g. (d) He put hertz where radians a second belong.

</details>

**3.** Inverse functions.

- (a) Differentiate $$\arcsin(2x)$$. For which x does the result hold? What is the slope at x = 0.3?
- (b) Differentiate $$\arctan\tfrac{x}{3}$$ and tidy the result. What is the slope at x = 4?
- (c) Differentiate $$x\arctan x - \tfrac12\ln\left(1 + x^2\right)$$. What is remarkable about the result?
- (d) Differentiate $$\arctan x + \arctan\tfrac1x$$ for x ≠ 0. Then work out the value of this function at x = 1 and at x = −1. Does that contradict the sentence "a function with the slope 0 is a constant"?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The inner link 2x has the rate 2:

$$\frac{2}{\sqrt{1 - (2x)^2}} = \frac{2}{\sqrt{1 - 4x^2}}$$

It holds where the root is positive, for x strictly between −0.5 and 0.5. At x = 0.3 the root is $$\sqrt{1 - 0.36} = 0.8$$ and the slope is 2.5.

(b) The inner link has the rate $$\tfrac13$$:

$$\frac{1}{1 + \tfrac{x^2}{9}} \cdot \frac13 = \frac{3}{9 + x^2}$$

At x = 4 the slope is $$\tfrac{3}{25} = 0.12$$.

(c) The first term is a product, and the second a chain:

$$\arctan x + \frac{x}{1 + x^2} - \tfrac12 \cdot \frac{2x}{1 + x^2} = \arctan x$$

The two fractions cancel. The derivative of this function is the arctangent itself. Somebody has found a function whose slope is the arctangent, which is the opposite of what this stage does. Stage 10 has a method for such searches. Differentiating, as here, is how every result of that method is checked.

(d) The second term is a chain with the inner link $$\tfrac1x$$, whose rate is $$-\tfrac{1}{x^2}$$:

$$\begin{aligned} & \frac{1}{1 + x^2} + \frac{1}{1 + \tfrac{1}{x^2}} \cdot \left(-\frac{1}{x^2}\right) \\[4pt] &\quad = \frac{1}{1 + x^2} - \frac{1}{x^2 + 1} = 0 \end{aligned}$$

At x = 1 the function is $$\tfrac{\pi}{4} + \tfrac{\pi}{4} = \tfrac{\pi}{2}$$. At x = −1 it is $$-\tfrac{\pi}{4} - \tfrac{\pi}{4} = -\tfrac{\pi}{2}$$.

There is no contradiction. The sentence holds on an interval, and the domain of this function is two intervals, with a gap at 0. On each of them the function is a constant: $$\tfrac{\pi}{2}$$ for all positive x and $$-\tfrac{\pi}{2}$$ for all negative x. Lesson 9.2 warned that two pieces of a function on the two sides of a gap know nothing of each other.

For positive x the constant has a picture. In a right triangle with the short sides 1 and x, one acute angle is arctan x and the other is $$\arctan\tfrac1x$$, and the two add up to a right angle.

**Check.** (a) $$\tfrac{\arcsin 0.602 - \arcsin 0.598}{0.002} = 2.500$$. (b) A symmetric quotient of $$\arctan\tfrac{x}{3}$$ at x = 4, with a thousandth to each side, gives 0.1200. (d) $$\arctan 2 + \arctan 0.5 = 1.10715 + 0.46365 = 1.57080$$, which is $$\tfrac{\pi}{2}$$. ✓

**Answer:** (a) $$\tfrac{2}{\sqrt{1 - 4x^2}}$$ for −0.5 < x < 0.5; 2.5. (b) $$\tfrac{3}{9 + x^2}$$; 0.12. (c) arctan x. (d) 0, with the value $$\tfrac{\pi}{2}$$ for positive x and $$-\tfrac{\pi}{2}$$ for negative x: two intervals, two constants.

</details>

**4.** Find the mistakes. A student hands in six derivatives. Beside each one is the slope that a symmetric quotient measures at x = 0.5. Say which lines are wrong, name the slip, and correct it.

| line | the student's derivative | measured at 0.5 |
| --- | --- | --- |
| 1 | (cos 3x)′ = −sin 3x | −2.992 |
| 2 | (sin² x)′ = 2 sin x | 0.841 |
| 3 | (sin⁻¹ x)′ = −cos x ÷ sin² x | 1.155 |
| 4 | (x cos x)′ = cos x − x sin x | 0.638 |
| 5 | (tan x)′ = sec x tan x | 1.298 |
| 6 | (cosh 2x)′ = −2 sinh 2x | 2.350 |

<details class="check" markdown="1">
<summary>Solution</summary>

Put x = 0.5 into each of the student's formulas and compare.

| line | student | measured | verdict |
| --- | --- | --- | --- |
| 1 | −0.997 | −2.992 | wrong |
| 2 | 0.959 | 0.841 | wrong |
| 3 | −3.818 | 1.155 | wrong |
| 4 | 0.638 | 0.638 | right |
| 5 | 0.623 | 1.298 | wrong |
| 6 | −2.350 | 2.350 | wrong |

Line 1: the inner link 3x was not differentiated. The right derivative is $$-3\sin 3x$$, and the measured slope is three times the student's.

Line 2: the outer link, the square, was differentiated, and the rate of the inside was left out. Right: $$2\sin x\cos x = \sin 2x$$, and $$\sin 1 = 0.841$$.

Line 3: the raised −1 was read as a reciprocal. $$\sin^{-1} x$$ is the arcsine, and its derivative is $$\tfrac{1}{\sqrt{1 - x^2}}$$, which is $$\tfrac{1}{\sqrt{0.75}} = 1.155$$. The student has differentiated $$\tfrac{1}{\sin x}$$, correctly.

Line 4 is right: the product rule, with −sin x for the cosine.

Line 5: this is the derivative of the secant. The tangent has $$\sec^2 x = 1 + \tan^2 x$$, and $$1 + 0.5463^2 = 1.298$$.

Line 6: the rule of the cosine was carried over to cosh. There is no minus: $$2\sinh 2x$$, which is $$2\sinh 1 = 2.350$$. The measured slope has the right size and the other sign.

**Check.** The corrected formulas at x = 0.5: $$-3\sin 1.5 = -2.992$$, $$\sin 1 = 0.841$$, 1.155, 1.298 and 2.350. All five agree with the measured column. ✓

**Answer:** Lines 1, 2, 3, 5 and 6 are wrong. Right: $$-3\sin 3x$$, $$\sin 2x$$, $$\tfrac{1}{\sqrt{1 - x^2}}$$, $$\sec^2 x$$ and $$2\sinh 2x$$.

</details>

**5.** Hyperbolic functions.

- (a) Differentiate $$\sinh 3x$$, $$\tanh\tfrac{x}{2}$$ and $$\cosh^2 x - \sinh^2 x$$.
- (b) Lesson 7.8 met a program that is punished with $$L = \ln\cosh z$$ when its prediction is off by z. A program learns by following the slope of its punishment. Find $$L'(z)$$, and work it out for z = 0.1, 1, 3 and 10. How hard does a small error pull, and how hard a huge one? Compare with the punishment $$\tfrac12 z^2$$.
- (c) A rope hangs between two posts 3 metres apart, tied at the same height on both, in the curve $$y = a\cosh\tfrac{x}{a}$$ with a = 2.5 metres and x measured from the lowest point. How steep is the rope at a post, and at what angle does it pull there? Lesson 7.8 said that the steepness is the length of rope up to that place, divided by a. How long is the rope?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$(\sinh 3x)' = 3\cosh 3x$$.

$$\left(\tanh\tfrac{x}{2}\right)' = \tfrac12\left(1 - \tanh^2\tfrac{x}{2}\right) = \frac{1}{2\cosh^2\frac{x}{2}}$$

The third is $$2\cosh x\sinh x - 2\sinh x\cosh x = 0$$. It has to be, because the function is the constant 1.

(b) The logarithm of something has the rate of that thing over the thing (lesson 9.6):

$$L'(z) = \frac{\sinh z}{\cosh z} = \tanh z$$

| error z | 0.1 | 1 | 3 | 10 |
| --- | --- | --- | --- | --- |
| pull, tanh z | 0.0997 | 0.762 | 0.995 | 1.000 |
| pull of ½z² | 0.1 | 1 | 3 | 10 |

For a small error the pull is the error itself, as with the square. For a huge error it is 1 and no more. One wild measurement that is off by 10 pulls ten times as hard as one that is off by 1 under the square, and only 1.3 times as hard under ln cosh. Lesson 7.8 found this from the values of L. The slope shows it directly, and it is the slope that the learning uses.

(c) The slope is $$y' = a \cdot \tfrac1a\sinh\tfrac{x}{a} = \sinh\tfrac{x}{a}$$. A post stands at x = 1.5, where $$\tfrac{x}{a} = 0.6$$:

$$\sinh 0.6 = 0.6367$$

The rope leaves the post at the angle $$\arctan 0.6367 = 32.5°$$ to the level. Half of the rope has the length $$a \cdot 0.6367 = 1.592$$ metres, so the whole rope is 3.18 metres long, 18 centimetres more than the gap.

**Check.** (a) at x = 1: $$\tfrac12\left(1 - 0.4621^2\right) = 0.393$$, and a symmetric quotient of $$\tanh\tfrac{x}{2}$$ at 1 gives 0.393. (c) $$\sinh 0.6 = \tfrac12\left(e^{0.6} - e^{-0.6}\right) = \tfrac12\,(1.82212 - 0.54881) = 0.6367$$. ✓

**Answer:** (a) $$3\cosh 3x$$, $$\tfrac12\left(1 - \tanh^2\tfrac{x}{2}\right)$$ and 0. (b) tanh z: 0.0997, 0.762, 0.995 and 1.000, never more than 1. (c) A slope of 0.637, an angle of 32.5°, and 3.18 m of rope.

</details>

### In the wild

**6.** A phone lies on a charging pad. A coil in the pad carries the current

$$i(t) = 2\sin(\omega t) \text{ amperes}$$

at 140,000 waves a second. The coil in the phone answers with the voltage $$v = M \cdot i'(t)$$, where the number $$M = 5 \cdot 10^{-6}$$ volt-seconds per ampere says how closely the two coils are coupled.

- (a) Find v(t) and its amplitude.
- (b) Is the voltage ahead of the current or behind it, and by how much time?
- (c) Suppose the pad ran on the 50 waves a second of the wall socket, with the same current. What voltage would the phone's coil give? Why does no wireless charger work that way?
- (d) Inside the phone a capacitor of $$C = 10^{-7}$$ farads lies across that voltage. The current into a capacitor is $$C \cdot v'(t)$$. Find its amplitude. Is this current ahead of the voltage or behind it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\omega = 2\pi \cdot 140{,}000 = 879{,}646$$ radians a second. The derivative of the current is $$2\omega\cos(\omega t)$$, so

$$\begin{aligned} v(t) &= M \cdot 2\omega\cos(\omega t) \\[4pt] &= 5 \cdot 10^{-6} \cdot 2 \cdot 879{,}646 \cdot \cos(\omega t) \\[4pt] &= 8.80\cos(\omega t) \text{ volts} \end{aligned}$$

(b) A cosine is a sine moved a quarter of a period ahead. One period is $$\tfrac{1}{140{,}000}$$ of a second, 7.14 millionths, so the voltage leads by 1.79 millionths of a second. This is the quarter period of the coil in lesson 6.11.

(c) Then $$\omega = 2\pi \cdot 50 = 314.16$$, and the amplitude is $$5 \cdot 10^{-6} \cdot 2 \cdot 314.16 = 0.00314$$ volts, 3 thousandths of a volt. The voltage of a coil goes with ω, and ω is 2,800 times smaller. To charge a phone at 50 waves a second the coils would need 2,800 times the coupling or 2,800 times the current. A fast wave gets the same voltage out of a small coil and a small current, and that is why everything that passes power through the air, or through a small transformer, first turns it into a fast wave.

(d) The voltage is $$8.80\cos(\omega t)$$, with the rate $$-8.80\,\omega\sin(\omega t)$$. So the current is

$$\begin{aligned} C \cdot v' &= -10^{-7} \cdot 8.80 \cdot 879{,}646 \cdot \sin(\omega t) \\[4pt] &= -0.774\sin(\omega t) \text{ amperes} \end{aligned}$$

Its amplitude is 0.774 amperes. And $$-\sin$$ is the cosine moved a quarter of a period ahead (the cycle of four in Step 1). In a capacitor the current is ahead of the voltage. In a coil it is the other way round.

**Check.** The ratio in (c), with one more digit in each amplitude: $$\tfrac{8.796}{0.0031416} = 2{,}800$$, and $$\tfrac{140{,}000}{50} = 2{,}800$$ as well. ✓

**Answer:** (a) $$8.80\cos(\omega t)$$ volts. (b) Ahead by a quarter of a period, 1.79 millionths of a second. (c) 0.00314 V, which is 2,800 times less. (d) 0.774 A, a quarter of a period ahead of the voltage.

</details>

**7.** A washing machine sways from side to side on its rubber feet while it spins, 2 millimetres to each side. At 400 turns a minute it stays where it is. At 1,200 turns a minute, with the same sway, it walks across the floor.

To sway, the machine has to be pushed to and fro by the floor, with a force equal to its mass times its acceleration. Its feet can pass on a sideways force of at most half its weight. So the machine stays put as long as its acceleration is below half of g, which is 4.9 m/s².

- (a) Find the top acceleration at both speeds.
- (b) The two results differ by a simple factor. Why that factor?
- (c) At which speed of the drum does the machine begin to walk?
- (d) How large may the sway be at 1,200 turns a minute?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\omega = 2\pi \cdot \tfrac{400}{60} = 41.89$$ and $$\omega = 2\pi \cdot \tfrac{1200}{60} = 125.66$$ radians a second.

$$\begin{aligned} 0.002 \cdot 41.89^2 &= 3.51 \text{ m/s}^2 \\[4pt] 0.002 \cdot 125.66^2 &= 31.6 \text{ m/s}^2 \end{aligned}$$

The first is below 4.9. The second is 3.2 times g.

(b) Three times the speed is three times the ω, and the acceleration has ω twice: $$3^2 = 9$$, and $$3.51 \cdot 9 = 31.6$$.

(c) Where $$0.002\,\omega^2 = 4.905$$: $$\omega = \sqrt{2452.5} = 49.5$$ radians a second. That is $$\tfrac{49.5 \cdot 60}{2\pi} = 473$$ turns a minute.

(d) $$A = \tfrac{4.905}{125.66^2} = \tfrac{4.905}{15{,}790} = 0.00031$$ metres, 0.31 millimetres. That is less than a sixth of the 2 millimetres.

A maker has two ways out. One is to keep the sway small, with a heavy weight bolted to the tub that holds the drum, in many machines a block of concrete. The other is to spread the laundry evenly before the fast spin, which is what the machine is doing when it turns slowly to and fro for a while before it speeds up.

**Check.** (c) $$0.002 \cdot 49.5^2 = 4.90$$. ✓

**Answer:** (a) 3.51 and 31.6 m/s². (b) 9, the square of the ratio of the speeds. (c) From 473 turns a minute. (d) 0.31 mm.

</details>

**8.** A program is to play a test tone whose pitch rises steadily from 100 hertz to 1,000 hertz in 3 seconds. The programmer reasons: "The frequency at the time t is f(t) = 100 + 300t. A tone of the frequency f is sin(2π f t). So I compute"

$$\sin\bigl(2\pi \cdot (100 + 300\,t) \cdot t\bigr)$$

The tone that comes out of the speaker rises much too high.

- (a) What is the angle g(t) inside this sine? Which frequency does the program really play at the time t, and what does it reach after 3 seconds? When does it pass 1,000 hertz?
- (b) Write the angle that gives the intended tone, and check it.
- (c) In general: if f(t) is any intended frequency, what does $$\sin(2\pi f(t)\,t)$$ play?
- (d) Another test tone is to rise from 100 to 1,000 hertz by the same factor in every second: $$f(t) = 100 \cdot 10^{t/3}$$. Show that the angle $$g(t) = 2\pi \cdot \tfrac{300}{\ln 10} \cdot 10^{t/3}$$ plays it. What would the programmer's recipe play at t = 3?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Multiply out: $$g(t) = 2\pi\left(100\,t + 300\,t^2\right)$$. By Step 5 the frequency that is played is the rate of the angle, divided by 2π:

$$\frac{g'(t)}{2\pi} = 100 + 600\,t$$

The pitch rises twice as fast as intended. After 3 seconds it is at 1,900 hertz. It passes 1,000 hertz after 1.5 seconds.

(b) The rate of the angle has to be $$2\pi\,(100 + 300\,t)$$. By the power rule read backwards, a term 300t in the rate comes from a term $$150\,t^2$$ in the angle:

$$\begin{aligned} g(t) &= 2\pi\left(100\,t + 150\,t^2\right) \\[4pt] \frac{g'(t)}{2\pi} &= 100 + 300\,t \end{aligned}$$

At t = 3 that is 1,000. ✓

(c) The angle is $$2\pi\,f(t)\,t$$, a product. Its rate is $$2\pi\left(f(t) + t\,f'(t)\right)$$. So the program plays

$$f(t) + t\,f'(t)$$

The recipe "sin(2π f t)" is right only when f is constant, so that the second term is 0. When f changes, the angle has to be a function whose rate is 2π f(t). Finding such a function is a task for Stage 10. Checking one, as in (b), is a task for now.

(d) By lesson 9.6 the derivative of $$10^{t/3}$$ is $$\tfrac{\ln 10}{3} \cdot 10^{t/3}$$. So

$$\begin{aligned} g'(t) &= 2\pi \cdot \frac{300}{\ln 10} \cdot \frac{\ln 10}{3} \cdot 10^{t/3} \\[4pt] &= 2\pi \cdot 100 \cdot 10^{t/3} \end{aligned}$$

and that is 2π f(t). ✓ The recipe would play $$f + t\,f' = f\left(1 + \tfrac{t\ln 10}{3}\right)$$. At t = 3 that is $$1{,}000 \cdot (1 + 2.3026) = 3{,}303$$ hertz.

**Check.** A direct test of (a): between t = 2.999 and t = 3.001 the angle $$2\pi\left(100\,t + 300\,t^2\right)$$ grows by $$2\pi \cdot 3.8$$, which is 3.8 waves in 0.002 seconds, 1,900 a second. ✓

**Answer:** (a) $$g = 2\pi\left(100\,t + 300\,t^2\right)$$; it plays 100 + 600t, reaches 1,900 Hz and passes 1,000 Hz after 1.5 s. (b) $$2\pi\left(100\,t + 150\,t^2\right)$$. (c) $$f + t\,f'$$. (d) Shown; the recipe would end at 3,303 Hz.

</details>

**9.** You look out of the window of a train that runs at 40 metres a second. Beside the track, 5 metres from your window, stands a row of fence posts. A church tower stands 2 kilometres away. The posts flash past, and the tower seems to stand still.

Measure the direction to a thing by the angle θ between your line of sight and the line straight out of the window. For a thing that stands d metres from the track and is x metres ahead of you along the track, $$\theta = \arctan\tfrac{x}{d}$$. As the train moves, x shrinks at 40 metres a second.

{% include figure.html name="dtrig-window" caption="Seen from above: the track, the window, and one thing beside the track at the distance d. The angle θ is measured from the line straight out of the window. The thing is x metres ahead and comes nearer at the speed of the train." %}

- (a) Find the rate at which θ changes, for any d and x.
- (b) How fast does your line of sight have to turn to follow a post, and to follow the tower, at the moment each is straight out of the window? Give both in degrees a second.
- (c) How fast does it turn for a post that is still 12 metres ahead?
- (d) Eyes can follow a thing smoothly up to about 1.6 radians a second. How far from the track must a thing be for you to keep it sharp as it passes?
- (e) The Moon is 384,400 kilometres away. What does the formula say, and what do you see?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A chain: the arctangent outside, and $$\tfrac{x}{d}$$ inside, where x has the rate −40 and d is fixed.

$$\frac{d\theta}{dt} = \frac{1}{1 + \tfrac{x^2}{d^2}} \cdot \frac{-40}{d} = -\frac{40\,d}{d^2 + x^2}$$

The minus says that the angle shrinks: the thing moves from ahead to behind.

(b) Straight out of the window x = 0, and the rate has the size $$\tfrac{40}{d}$$. For a post that is $$\tfrac{40}{5} = 8$$ radians a second, which is 458° a second: more than a full turn. For the tower it is $$\tfrac{40}{2000} = 0.02$$ radians a second, 1.15° a second.

(c) $$\tfrac{40 \cdot 5}{25 + 144} = \tfrac{200}{169} = 1.18$$ radians a second, 68° a second. A post can be followed while it is still some way ahead, and it becomes a blur as it comes level.

(d) The rate is largest at x = 0, where it is $$\tfrac{40}{d}$$. That is at most 1.6 if $$d \ge \tfrac{40}{1.6} = 25$$ metres.

(e) $$\tfrac{40}{384{,}400{,}000} = 1.04 \cdot 10^{-7}$$ radians a second. In an hour of travel that adds up to 0.02 of a degree. While the posts and the tower drift backwards, the Moon keeps its place in the window, and so it seems to travel with the train. (Over an hour it does move, by about 15 degrees. That is the turning of the Earth and has nothing to do with the train.)

The eye uses this rule all the time without being told. The speed at which things slide across the view is the speed of travel divided by their distance, so the sliding is a measure of distance. Close one eye in a train and you can still tell near from far.

**Check.** For (c), a direct test. One hundredth of a second later the post is 11.6 m ahead. $$\arctan\tfrac{12}{5} = 1.17601$$ and $$\arctan\tfrac{11.6}{5} = 1.16383$$. The angle fell by 0.01218 in 0.01 seconds, which is 1.22 radians a second. The formula gives 1.18 at the start of that step and 1.25 at its end, and the measured rate lies between the two. ✓

**Answer:** (a) $$-\tfrac{40\,d}{d^2 + x^2}$$ radians a second. (b) 458° a second and 1.15° a second. (c) 1.18 radians a second. (d) At least 25 m. (e) $$10^{-7}$$ radians a second: the Moon comes along.

</details>

**10.** A layer of a neural network passes its input x through tanh. When the network learns, a correction travels backwards through the layer and is multiplied by the slope of tanh at that x, as lesson 9.5 described.

- (a) Find that slope at x = 0, 1, 2 and 3.
- (b) For which inputs is the slope at least ½?
- (c) A correction passes back through ten such layers. What is left of it if every layer had the input 1? And if every layer had the input 0? Compare with ten layers of the sigmoid of lesson 9.6, each at its best place.
- (d) Show that $$\tanh x = 2\,\sigma(2x) - 1$$, deduce that $$(\tanh x)' = 4\,\sigma(2x)\,\bigl(1 - \sigma(2x)\bigr)$$, and test the formula at x = 1.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The slope is $$1 - \tanh^2 x$$.

| x | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| tanh x | 0 | 0.7616 | 0.9640 | 0.9951 |
| slope | 1 | 0.420 | 0.071 | 0.010 |

(b) $$1 - \tanh^2 x \ge \tfrac12$$ means $$\tanh^2 x \le \tfrac12$$, so $$\lvert \tanh x \rvert \le 0.7071$$. With the formula for artanh from lesson 7.8:

$$\begin{aligned} \text{artanh}\,0.7071 &= \tfrac12\ln\frac{1.7071}{0.2929} \\[4pt] &= \tfrac12\ln 5.828 = 0.881 \end{aligned}$$

The slope is at least ½ for x between −0.881 and 0.881. Outside that narrow band the unit is on the flat part of its curve.

(c) With the input 1 in each layer: $$0.420^{10} = 0.00017$$. Less than a five-thousandth of the correction arrives. With the input 0 in each layer the factor is $$1^{10} = 1$$, and all of it arrives. For the sigmoid the best slope is ¼, and $$0.25^{10} = 0.00000095$$, a millionth. That is the meaning of the sentence that lesson 9.5 quoted: the greatest slope is 1 for tanh and ¼ for the sigmoid. A deep stack of sigmoids loses its corrections even in the best case. A stack of tanh units loses them only where its units are driven away from 0.

(d) $$2\,\sigma(2x) - 1 = \tfrac{2}{1 + e^{-2x}} - 1 = \tfrac{1 - e^{-2x}}{1 + e^{-2x}}$$. Multiply the top and the bottom by $$e^x$$: $$\tfrac{e^x - e^{-x}}{e^x + e^{-x}} = \tanh x$$. ✓

Differentiate the left side. The inner link 2x gives a 2, the factor in front another, and the slope of the sigmoid is σ(1 − σ) by lesson 9.6:

$$(\tanh x)' = 4\,\sigma(2x)\,\bigl(1 - \sigma(2x)\bigr)$$

At x = 1: $$\sigma(2) = \tfrac{1}{1 + e^{-2}} = 0.8808$$, and $$4 \cdot 0.8808 \cdot 0.1192 = 0.420$$. That is the slope in the table of (a). ✓

**Check.** (a) at x = 1 by a symmetric quotient: $$\tfrac{\tanh 1.001 - \tanh 0.999}{0.002} = 0.420$$. ✓

**Answer:** (a) 1, 0.420, 0.071 and 0.010. (b) For x between −0.881 and 0.881. (c) 0.00017 with the input 1, all of it with the input 0, and at best a millionth through ten sigmoids. (d) Shown, and both ways give 0.420 at x = 1.

</details>

### Stretch

**11.** How finely must a wave be sampled? A program knows a wave $$y = \sin(\omega t)$$ only at moments that are h apart, and estimates slopes by the symmetric quotient with the step h.

- (a) Use the identity $$\sin(u + v) - \sin(u - v) = 2\cos u\sin v$$ from the section on where the formulas come from to show that the estimate is the true slope, multiplied by $$\tfrac{\sin(\omega h)}{\omega h}$$.
- (b) With n samples in each period, $$\omega h = \tfrac{2\pi}{n}$$. Work out the factor for n = 4, 10, 20 and 50. What happens for n = 2, and why?
- (c) How many samples in a period does it take for the slope to be right within 1 per cent? Use $$\sin x \approx x - \tfrac{x^3}{6}$$ from lesson 6.14, and test your answer.
- (d) The usual estimate of a second derivative from three samples is $$\tfrac{y(t + h) - 2\,y(t) + y(t - h)}{h^2}$$. Show that for the wave it is the true second derivative, multiplied by the square of $$\tfrac{\sin(\omega h/2)}{\omega h/2}$$.
- (e) In Example 3 the phone filmed at 240 frames a second. Suppose it had filmed at 30. How much of the tremor's acceleration, 3.95 m/s², would the app have shown? What does that say about the 6.4 that the therapist saw?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Put $$u = \omega t$$ and $$v = \omega h$$ in the identity:

$$\begin{aligned} & \frac{\sin(\omega t + \omega h) - \sin(\omega t - \omega h)}{2h} \\[4pt] &\quad = \frac{2\cos(\omega t)\sin(\omega h)}{2h} \\[4pt] &\quad = \omega\cos(\omega t) \cdot \frac{\sin(\omega h)}{\omega h} \end{aligned}$$

The first factor is the true slope. The second depends only on how the step compares with the period.

(b)

| samples in a period | ωh | factor |
| --- | --- | --- |
| 4 | 1.5708 | 0.637 |
| 10 | 0.6283 | 0.935 |
| 20 | 0.3142 | 0.984 |
| 50 | 0.1257 | 0.997 |

For n = 2 the factor is $$\tfrac{\sin\pi}{\pi} = 0$$. The two neighbours of each sample are then a whole period apart, so they are equal, and every estimated slope is 0. A wave that is sampled twice in a period looks level to this quotient.

(c) $$\tfrac{\sin x}{x} \approx 1 - \tfrac{x^2}{6}$$. For an error of 1 per cent, $$\tfrac{x^2}{6} = 0.01$$, so $$x = \sqrt{0.06} = 0.245$$ and $$n = \tfrac{2\pi}{0.245} = 25.6$$. It takes 26 samples in a period. Test: with n = 26, $$\omega h = 0.24166$$ and $$\tfrac{\sin 0.24166}{0.24166} = 0.9903$$. ✓

(d) Add the two sum formulas of lesson 6.8 this time: $$\sin(u + v) + \sin(u - v) = 2\sin u\cos v$$. So the top of the estimate is

$$\begin{aligned} & 2\sin(\omega t)\cos(\omega h) - 2\sin(\omega t) \\[4pt] &\quad = -2\sin(\omega t)\,\bigl(1 - \cos(\omega h)\bigr) \\[4pt] &\quad = -4\sin(\omega t)\sin^2\tfrac{\omega h}{2} \end{aligned}$$

by the half-angle formula $$1 - \cos x = 2\sin^2\tfrac x2$$. Divide by $$h^2$$, and write $$h^2$$ as $$\tfrac{4}{\omega^2}\left(\tfrac{\omega h}{2}\right)^2$$:

$$-\omega^2\sin(\omega t) \cdot \left(\frac{\sin\frac{\omega h}{2}}{\frac{\omega h}{2}}\right)^2$$

The first factor is the true second derivative.

(e) The tremor has 10 waves a second. At 30 frames a second that is n = 3 samples in a period, and $$\tfrac{\omega h}{2} = \tfrac{\pi}{3} = 1.0472$$. The factor is

$$\begin{aligned} \left(\frac{\sin 1.0472}{1.0472}\right)^2 &= \left(\frac{0.8660}{1.0472}\right)^2 \\[4pt] &= 0.827^2 = 0.684 \end{aligned}$$

The app would have shown $$0.684 \cdot 3.95 = 2.70$$ m/s² of tremor. At 240 frames a second, n = 24 and the factor is 0.994, so it showed 3.93. The knee bend itself has 60 samples in a period even at 30 frames. Its factor is 0.999 there, and nearer to 1 still at 240.

So the part of the result that comes from the patient does not care about the frame rate, and the part that comes from the hand changes from 3.93 to 2.70. That is one more way to notice the trap of Example 3: **compute the result again with a different step. What changes with the step comes from something too fast for that step, and the number cannot be trusted as it stands.** Whether the fast thing is a disturbance or a real jerk is a second question. Here the answer is easy, because no hip moves up and down ten times a second.

{% include figure.html name="dtrig-sinc" caption="The share of a wave's true slope that the symmetric quotient finds, against the number of samples in one period. With two samples in a period it finds nothing. From about 26 samples on, it is right within one per cent." %}

**Check.** (b) for n = 10, directly: take ω = 1, so h = 0.62832, and t = 0. The quotient is $$\tfrac{\sin 0.62832 - \sin(-0.62832)}{2 \cdot 0.62832} = \tfrac{1.17557}{1.25664} = 0.935$$, and the true slope is cos 0 = 1. ✓

**Answer:** (a) Shown. (b) 0.637, 0.935, 0.984 and 0.997, and 0 for n = 2. (c) 26. (d) Shown. (e) 2.70 m/s² in place of 3.93: the spurious part depends on the frame rate.

</details>

**12.** A bird feeder hangs on a spring. Left alone, it bobs up and down with $$y'' = -16\,y$$, where y is its height above the resting place in metres and the time is in seconds. A bird that has been sitting on it flies off, and the feeder is alone again. At the moment the clock starts, it is 9 centimetres below its resting place and moving upwards at 48 centimetres a second.

- (a) By the section on where the formulas come from, the motion is $$y = a\cos 4t + b\sin 4t$$. Find a and b from the start.
- (b) Find the amplitude of the bobbing, and write y as a single sine wave.
- (c) When does the feeder first reach its highest point? What are its top speed and its top acceleration?
- (d) Work out $$E = y'^{\,2} + 16\,y^2$$ at the start, at the highest point and at the moment the feeder passes its resting place.
- (e) Show for any ω, any starting height $$y_0$$ and any starting speed $$v_0$$ that the amplitude is $$\sqrt{y_0^2 + \left(\tfrac{v_0}{\omega}\right)^2}$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At t = 0 the cosine is 1 and the sine is 0, so y(0) = a = −0.09. The slope is $$y' = -4a\sin 4t + 4b\cos 4t$$, and at 0 it is 4b = 0.48. So b = 0.12.

$$y = -0.09\cos 4t + 0.12\sin 4t$$

(b) By lesson 6.11 the two waves add up to one, with the amplitude $$\sqrt{0.09^2 + 0.12^2} = \sqrt{0.0225} = 0.15$$ metres. Write $$y = 0.15\sin(4t - \delta)$$. Its sum formula is $$0.15\cos\delta\sin 4t - 0.15\sin\delta\cos 4t$$, so $$0.15\cos\delta = 0.12$$ and $$0.15\sin\delta = 0.09$$: $$\tan\delta = 0.75$$ and δ = 0.6435.

$$y = 0.15\sin(4t - 0.6435)$$

(c) The top is where the angle is $$\tfrac{\pi}{2}$$: $$4t = 1.5708 + 0.6435 = 2.2143$$, so t = 0.554 seconds. The top speed is $$A\omega = 0.15 \cdot 4 = 0.6$$ m/s and the top acceleration $$A\omega^2 = 0.15 \cdot 16 = 2.4$$ m/s².

(d) At the start: $$0.48^2 + 16 \cdot 0.09^2 = 0.2304 + 0.1296 = 0.36$$. At the top the speed is 0 and y = 0.15: $$16 \cdot 0.0225 = 0.36$$. At the resting place y = 0 and the speed is at its largest, 0.6: $$0.6^2 = 0.36$$. The same number each time, as the proof said.

(e) E is constant. At the start it is $$v_0^2 + \omega^2 y_0^2$$. At a highest point the speed is 0 and the height is the amplitude A, so $$E = \omega^2 A^2$$. Set the two equal and divide by $$\omega^2$$:

$$A^2 = y_0^2 + \frac{v_0^2}{\omega^2}$$

With the numbers of the feeder: $$\sqrt{0.09^2 + 0.12^2} = 0.15$$. ✓ The starting height and the starting speed, divided by ω, are the two short sides of a right triangle, and the amplitude is its long side. It is the 3, 4, 5 triangle here, in units of 3 centimetres.

**Check.** The wave of (b) at t = 0: $$0.15\sin(-0.6435) = -0.09$$, and its slope $$0.6\cos(-0.6435) = 0.48$$. ✓

**Answer:** (a) a = −0.09 and b = 0.12. (b) 0.15 m, $$y = 0.15\sin(4t - 0.6435)$$. (c) After 0.554 s; 0.6 m/s and 2.4 m/s². (d) 0.36 each time. (e) Shown.

</details>

**13.** The derivative of a function that nobody can write down. A communications satellite runs on a long, narrow ellipse round the Earth, with the eccentricity e = 0.74, once in 12 hours. Lesson 8.5 met the equation that says where such a body is. Written with M on the left, it is

$$M = E - e\sin E$$

Here M is an angle that grows evenly with the time, by 2π in one round, and E is the angle from which the satellite's place is worked out. At E = 0 the satellite is nearest to the Earth, and at E = π it is farthest away. What an astronomer needs is E as a function of M, and no formula gives it.

- (a) Find $$\tfrac{dM}{dE}$$. Why does it follow that E is a function of M at all?
- (b) Find $$\tfrac{dE}{dM}$$, as a formula in E. Work it out at the nearest and at the farthest point. What do the two numbers say?
- (c) Near the nearest point, estimate E for M = 0.1 with the tangent line at 0. Then find E by the repeated step $$E \leftarrow 0.1 + 0.74\sin E$$ of lesson 8.5, and explain the difference.
- (d) Where is $$\tfrac{dE}{dM} = 1$$? How long after its nearest point does the satellite get there?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\tfrac{dM}{dE} = 1 - e\cos E$$. The cosine lies between −1 and 1 and e is below 1, so this rate lies between 1 − e and 1 + e and is always positive: between 0.26 and 1.74 here. M rises with E and never turns back, so no value of M comes twice. M also has no break, and it runs from as far down to as far up as you like, so by lesson 8.7 no value is left out. So each value of M belongs to exactly one E, and the inverse function exists, formula or no formula.

(b) By the rule for an inverse function, the two rates are reciprocals:

$$\frac{dE}{dM} = \frac{1}{1 - e\cos E}$$

At the nearest point, E = 0: $$\tfrac{1}{0.26} = 3.85$$. At the farthest, E = π: $$\tfrac{1}{1.74} = 0.575$$. M is a clock, so these are rates in time. Near the Earth the angle E runs 3.85 times as fast as the clock, and far out it runs at 0.575 of the clock's pace: 6.7 times slower than at the near point. The satellite swings round the Earth quickly and then lingers far out. That is the purpose of such an orbit: for most of the 12 hours the satellite stands high over one region.

(c) The tangent line at M = 0 has the slope 3.846, so E ≈ 0.385 for M = 0.1. The repeated step, started at 0.1, gives 0.174, 0.228, 0.267 and so on, and settles at

$$E = 0.3622$$

Test: $$0.3622 - 0.74\sin 0.3622 = 0.3622 - 0.74 \cdot 0.35433 = 0.1000$$. ✓ The tangent line overshoots by 6 per cent. The rate 3.85 holds only at E = 0. At E = 0.3622 it has already fallen to $$\tfrac{1}{1 - 0.74\cos 0.3622} = 3.25$$, so over the step the angle gained less than the tangent line promised. A derivative is the rate at one place, and a tangent line is good only as far as the rate stays nearly the same. Lesson 9.9 puts a bound on that.

(d) The rate is 1 where cos E = 0, at $$E = \tfrac{\pi}{2}$$. There $$M = \tfrac{\pi}{2} - 0.74 = 0.8308$$. M grows by 2π in 12 hours, so this is

$$\frac{0.8308}{2\pi} \cdot 12 = 1.59 \text{ hours}$$

after the nearest point, about 95 minutes. The satellite covers the first quarter turn of E in 95 minutes and takes more than four hours for the second.

**Check.** (b) by a direct step. E = 0.01 gives $$M = 0.01 - 0.74 \cdot 0.0099998 = 0.0026001$$, and $$\tfrac{0.01}{0.0026001} = 3.846$$. ✓

**Answer:** (a) $$1 - e\cos E$$, always positive, so M rises with E and can be turned round. (b) $$\tfrac{1}{1 - e\cos E}$$: 3.85 at the nearest point and 0.575 at the farthest. (c) 0.385 by the tangent line and 0.3622 in truth. (d) At $$E = \tfrac{\pi}{2}$$, 1.59 hours after the nearest point.

</details>

## In a paper

Vincent Sitzmann, Julien Martel, Alexander Bergman, David Lindell and Gordon Wetzstein, "Implicit Neural Representations with Periodic Activation Functions" (2020; quoted here from the first version on arXiv and its supplement). A picture is usually stored as a grid of numbers. This paper stores a picture, a sound or a shape as a function: put in a position x, and a small network Φ gives out the brightness at that place. The network is trained until Φ(x) matches the signal everywhere. What is new is the kind of unit. Where almost every network of its time used max(0, z), the function that lesson 9.2 differentiated, this one uses the sine. Its equation (4) says what one layer does to its input:

$$\varphi_i(x_i) = \sin\left(W_i\,x_i + b_i\right)$$

Here $$W_i$$ is a table of weights and $$b_i$$ a list of shifts. The authors call the network a SIREN. In the quotations below, fractions and indices that the paper typesets are written on the line. Four places in the paper can be worked with this lesson alone.

**What is wrong with the usual unit.** The introduction says of the networks that came before:

> This is partly due to the fact that ReLU networks are piecewise linear, their second derivative is zero everywhere, and they are thus incapable of modeling information contained in higher-order derivatives of natural signals.

ReLU is the name of max(0, z). Its slope is 0 for negative z and 1 for positive z, and at the corner it has none. So its second derivative is 0 on both sides, and a network that adds and chains such units, with one input x, is a chain of straight pieces.

Test the word "everywhere". At each joint between two pieces the slope jumps, so there is no second derivative there at all. The exact statement is: the second derivative is 0 wherever it exists. That makes the paper's point stronger. All the bending of such a network sits in its corners, where calculus cannot get at it. The paper goes on to solve equations that prescribe a second derivative, among them the Helmholtz equation, which is a relative of the $$y'' = -\omega^2 y$$ of Step 3. A network whose second derivative is 0 on every piece cannot be asked to satisfy such an equation.

**A derivative of the network is a network of the same kind.**

> Interestingly, any derivative of a SIREN is itself a SIREN, as the derivative of the sine is a cosine, i.e., a phase-shifted sine (see supplemental).

Do it by hand for one layer with two units and one input:

$$\Phi(x) = 0.5\sin(3x) + 0.2\sin(30x + 1)$$

Each unit hands on its own weight, and each cosine is a sine moved by $$\tfrac{\pi}{2} = 1.571$$:

$$\begin{aligned} \Phi'(x) &= 1.5\cos(3x) + 6\cos(30x + 1) \\[4pt] &= 1.5\sin(3x + 1.571) \\[4pt] &\quad + 6\sin(30x + 2.571) \end{aligned}$$

That is a network with the same two units, the same weights 3 and 30 on the input, shifts that have each grown by a quarter turn, and new weights on the way out. Once more: $$\Phi''(x) = -4.5\sin(3x) - 180\sin(30x + 1)$$.

| | slow unit | fast unit | fast ÷ slow |
| --- | --- | --- | --- |
| in Φ | 0.5 | 0.2 | 0.4 |
| in Φ′ | 1.5 | 6 | 4 |
| in Φ″ | 4.5 | 180 | 40 |

Each derivative multiplies every unit by its own weight, so it multiplies the share of the fast unit by 10, the ratio of the two weights. This is Example 3 again, and here it is wanted. The paper fits some of its networks to the derivatives of a picture in place of the picture. A mismatch in the fine detail of the picture, which the fast units carry, then counts ten times as much after one derivative and a hundred times as much after two, for units like these. Step 3 is the whole reason.

For a network with several layers the chain rule gives a product: the derivative of $$\sin(g(x))$$ is $$\cos(g(x))$$, a sine unit again, times $$g'(x)$$, the derivative of the layers inside. The supplement works that out.

**The number 30.** The paper multiplies the angle of its sine units by a constant:

> We found ω0 = 30 to work well for all the applications in this work.

The supplement says how. Each weight is stored as a smaller number ŵ, and the unit computes with ω0 times that number. Of this the supplement claims:

> This keeps the distribution of activations constant, but boosts gradients to the weight matrix Ŵ by the factor ω0 while leaving gradients w.r.t. the input of the sine neuron unchanged.

"Gradients" are derivatives, and both halves of the sentence are one application of the chain rule each. Take a single unit with one input and no shift, written in the two ways: $$\sin(w\,x)$$ with the weight w stored as it is, and $$\sin(\omega_0\,\hat w\,x)$$ with $$w = \omega_0\,\hat w$$. It is the same function of x. The table holds its derivatives.

| with respect to | stored as w | stored as ŵ |
| --- | --- | --- |
| the weight | x cos(wx) | ω0 x cos(wx) |
| the input x | w cos(wx) | ω0 ŵ cos(wx) = w cos(wx) |

With numbers: x = 0.5 and w = 3, so ŵ = 0.1, and cos 1.5 = 0.07074. The derivative with respect to w is $$0.5 \cdot 0.07074 = 0.03537$$. With respect to ŵ it is 30 times that, 1.061. With respect to the input it is $$3 \cdot 0.07074 = 0.212$$ either way. ✓

So the sentence is right, and it is the change of unit of lesson 9.2 in other clothes: measure a quantity in a unit that is 30 times as large, and every rate with respect to it is 30 times as large. But follow one training step, which the paper does not spell out. A plain step changes a stored number by a small constant times its gradient. The gradient of ŵ is 30 times larger, so ŵ moves 30 times as far as w would have. And each unit of ŵ is worth 30 units of w. The weight that the network computes with moves $$30^2 = 900$$ times as far as before. The authors train with a method that rescales every gradient by its own typical size, which takes one of the two factors out again. Either way, storing a weight in another unit changes how fast it learns. A learning rate is not a pure number. It has units, and they are the units of the thing that is learned.

**How the outputs of a sine unit are spread.** To start a deep network well, the authors need to know how the outputs of a unit are spread when its inputs are spread evenly. The main text says:

> The neuron's output is y = sin(ax + b) with a, b ∈ R. It can be shown that for any a > π/2, i.e. spanning at least half a period, the output of the sine is y ∼ arcsine(−1, 1), a special case of a U-shaped Beta distribution and independent of the choice of b.

Here x is spread evenly between −1 and 1. The proof is in the supplement, as Lemma 1.1, for the case $$a = \tfrac{\pi}{2}$$ and b = 0. It finds the share of outputs below a value y,

$$F(y) = \frac{1}{\pi}\arcsin y + \frac12$$

and then says: "The PDF can be found, deriving the cdf". The PDF is the share per unit of y, the derivative of F:

$$F'(y) = \frac{1}{\pi} \cdot \frac{1}{\sqrt{1 - y^2}}$$

This is the curve of Step 6, to the last factor. There a point swung up at an even pace in time, and the curve said how much of the time it spent at each height. Here the input x is spread evenly, the angle $$\tfrac{\pi}{2}x$$ runs through the same half swing, and the curve says how many of the outputs land at each value. A sine unit gives out values near 1 and near −1 far more often than values near 0: 41 per cent of its outputs lie in the outer fifth of the range.

*A reader's test of "any a" and "independent of b".* The lemma covers one a and one b. The sentence in the main text covers many more. Try two of them.

Take a = 2 and b = 0. The angle 2x runs evenly from −2 to 2, a little more than the half swing. The outputs above 0.9 come from angles between arcsin 0.9 = 1.120 and 2, a stretch of 0.880 out of 4. That is a share of 22.0 per cent. The arcsine law gives 14.4 per cent.

Take a = 1.6, just above $$\tfrac{\pi}{2}$$, and $$b = \tfrac{\pi}{2}$$. The angle runs evenly from −0.029 to 3.171. Its sine is negative only on the first and the last 0.029 of that stretch, so 1.8 per cent of the outputs are negative. The arcsine law gives 50 per cent. So the true share does depend on b.

So as an exact statement the sentence is too wide. What holds exactly is this: the law is right when the angle covers the half swing from $$-\tfrac{\pi}{2}$$ to $$\tfrac{\pi}{2}$$, as in the lemma, and when it covers a whole number of periods, with any b. The supplement notes the second case itself. In between the law is an approximation that gets better as a grows, because one unfinished period weighs less among many finished ones. For a = 30, the paper's ω0, the outputs above 0.9 are 14.5 per cent of all with b = 0 and 13.5 per cent with $$b = \tfrac{\pi}{2}$$. The paper needs the law for units whose angle spans many periods or is spread like a bell curve, and there it is good enough. A reader who takes the printed sentence and applies it to a unit with a = 2 gets 14.4 per cent where the truth is 22.0.

{% include figure.html name="dtrig-siren" caption="How the outputs of a sine unit are spread when its input is spread evenly between −1 and 1. The smooth curve is the arcsine law, which is exact when the angle covers one half swing. The dashed curve is the true spread for a = 2 and b = 0. It lies lower in the middle and jumps to twice its height beyond 0.91, where the angle passes the top of the sine and comes back." %}

**Four things for a reader.**

- "A phase-shifted sine" is the cycle of four of Step 1. When a paper says that the derivative of a sine network is a sine network, write one unit down and differentiate it. What comes out in front is the unit's weight, and that factor is the content of the sentence.
- "Its second derivative is zero everywhere" was true only where a second derivative exists. When a statement says everywhere, look at the corners.
- A factor such as ω0 that sits in front of a stored number looks harmless, because the function does not change. Every derivative with respect to that number changes. Ask which quantity is stored and which is used.
- "It can be shown" in the main text and a lemma in the supplement are not always the same statement. Read what the lemma assumes, and try one case that the lemma does not cover.

## In code

Optional. Nothing later depends on it.

The program builds the record of Example 3 as a list of samples, 240 a second, and differentiates it the way an app has to: by differences of neighbouring samples. Both waves are cosines here, so that they are at their tops together in some frame, and the largest value of the sum is the sum of the two largest values.

```python
"""A sampled record of two waves, and what each derivative does to them."""
import math


def record(parts, rate, seconds):
    """Samples of a sum of cosine waves. parts: (amplitude, waves a second)."""
    count = round(rate * seconds) + 1
    return [sum(a * math.cos(2 * math.pi * f * k / rate) for a, f in parts)
            for k in range(count)]


def slopes(y, rate):
    """Symmetric quotients of neighbouring samples."""
    return [(y[k + 1] - y[k - 1]) * rate / 2 for k in range(1, len(y) - 1)]


def bends(y, rate):
    """Second differences: the estimate of the second derivative."""
    return [(y[k + 1] - 2 * y[k] + y[k - 1]) * rate * rate
            for k in range(1, len(y) - 1)]


def peak(y):
    return max(abs(v) for v in y)


def row(label, a, b, c):
    print(f"  {label:<12}{a:10.4f}{b:10.4f}{c:14.3f}")


if __name__ == "__main__":
    bend, tremor = (0.25, 0.5), (0.001, 10.0)
    print("240 frames a second")
    print("                  height     speed  acceleration")
    for label, parts in (("knee bend", [bend]), ("tremor", [tremor]),
                         ("both", [bend, tremor])):
        y = record(parts, 240, 4)
        row(label, peak(y), peak(slopes(y, 240)), peak(bends(y, 240)))
    print("by the rule: A, A times omega, A times omega squared")
    for label, (a, f) in (("knee bend", bend), ("tremor", tremor)):
        w = 2 * math.pi * f
        row(label, a, a * w, a * w * w)
```

```text
240 frames a second
                  height     speed  acceleration
  knee bend       0.2500    0.7854         2.467
  tremor          0.0010    0.0621         3.925
  both            0.2510    0.8451         6.393
by the rule: A, A times omega, A times omega squared
  knee bend       0.2500    0.7854         2.467
  tremor          0.0010    0.0628         3.948
```

The first block is what differences of samples find, and the second is the rule of Step 3. They agree for the slow wave in every digit shown. For the tremor the sampled speed and acceleration are a little too small, 0.0621 for 0.0628 and 3.925 for 3.948. Those are the factors 0.989 and 0.994 of Problem 11, for 24 samples in a period. The last line of the first block is the therapist's 6.4: in the height the two waves add up to 0.2510, where nobody would notice the tremor, and in the acceleration to 6.393.

**Your turn.** Film the same motion at 30, 60, 120 and 240 frames a second. For each frame rate print the acceleration that the differences find for the tremor alone, the value that Problem 11(d) predicts for it, and the acceleration for both waves together. What does the last column say about the reported 6.4?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
print("frames  tremor    rule    both")
for rate in (30, 60, 120, 240):
    x = math.pi * 10 / rate  # half of omega times h, for the tremor
    rule = 0.001 * (20 * math.pi) ** 2 * (math.sin(x) / x) ** 2
    alone = peak(bends(record([(0.001, 10.0)], rate, 4), rate))
    both = peak(bends(record([(0.25, 0.5), (0.001, 10.0)], rate, 4), rate))
    print(f"{rate:6d}{alone:8.3f}{rule:8.3f}{both:8.3f}")
```

```text
frames  tremor    rule    both
    30   2.700   2.700   5.165
    60   3.600   3.600   6.067
   120   3.858   3.858   6.326
   240   3.925   3.925   6.393
```

The first two columns agree at every frame rate, so the rule of Problem 11 is exact for a sampled wave and not only close. The last column is the number that the app reports, and it runs from 5.2 to 6.4 with the frame rate. The patient did the same knee bends in all four rows. A result that changes when only the step of the measurement changes is not yet a property of the thing that was measured. Had the therapist filmed once at 30 frames and once at 240, the two answers, 5.2 and 6.4, could not both have been the patient's acceleration, and she would have started to look for something fast in the record.

</details>
