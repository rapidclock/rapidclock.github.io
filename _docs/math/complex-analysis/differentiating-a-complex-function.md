---
title: "Differentiating a Complex Function"
description: "Somebody steers a long canal boat for the first time and zigzags from bank to bank. Does the zigzag die out, or does the boat end in the reeds? The answer is one complex number, and to find it one has to walk downhill in a plane, where a slope could be different in every direction. This lesson says what the slope of a complex function is: one number that serves all directions at once. You learn which functions have one and which have not, how two real slopes give away the other two, and what is left when a function mirrors. With it you find out why a loudspeaker seems to stand two metres behind its place, which picture effects keep a coin round, and why a program that worked on the bench gets louder in the van. A map that has been in a damp cellar, a heap of grain, a swirl and an electric car at the end of a long cable follow. In the paper, a neural network calculates with complex numbers, and the function that works best breaks the rule in half of the plane."
level: Beginner
time: 5 h
math: true
prereqs:
  - /math/complex-numbers/functions-of-a-complex-number/
  - /math/differential-calculus/newtons-method/
  - /math/multivariable-calculus/partial-derivatives/
next:
  - /math/complex-analysis/analytic-functions-as-maps/
---

## The problem

Tam steers a canal boat for the first time. The boat is eighteen metres long, and it is one metre too far to the left. Tam pushes the tiller over. Nothing happens. Tam pushes a little more. Then, after three long seconds, the bow begins to come round, and it goes on coming round when the boat has long been in the middle of the canal. Tam pushes the other way. Again nothing, for three seconds.

People who stand on the towpath know this dance. Every beginner goes from bank to bank.

{% include figure.html name="dc-canal" caption="The track of the boat, seen from above. The dotted line is the middle of the canal. Tam steers by what was right three seconds ago." %}

Write it down. Let x(t) be the distance from the middle, in metres. Tam wants to be back in about three seconds, so the boat should move sideways with a third of x per second. But it obeys the order that was given three seconds earlier:

$$x'(t) = -\tfrac13\,x(t-3)$$

Will it get better by itself? You know how to ask an equation like this (lesson 15.3): try $$x = e^{st}$$. Then the left side is $$s\,e^{st}$$ and the right side is $$-\tfrac13e^{s(t-3)}$$. Divide by $$e^{st}$$, and call 3s by the name z, that is, measure the time in delays:

$$z = -e^{-z}, \qquad\text{or}\qquad f(z) = z + e^{-z} = 0$$

For a real z the function f is never less than 1. *There is no real solution.* That is no surprise, for a zigzag is no plain dying away. So z must be complex. Its real part says how fast the zigzag dies out or grows, its imaginary part says how fast it goes to and fro.

{% include figure.html name="dc-noreal" caption="z + e⁻ᶻ for real z. The curve comes down to 1 and goes up again. It never reaches 0." %}

Now the question of this lesson. An equation like this cannot be solved for z. On the real line you would use Newton's method (lesson 9.16): stand somewhere, look at the slope, go downhill to where the straight line would be 0, and do it again. But z lives in a plane. From each place there are endlessly many directions to go. *Does a function have a different slope in each of them? Which one do we take?*

**What is the slope of a function of a complex number, and why is one number enough for all directions?**

## Building the idea

### Step 1: The same quotient, with an arrow

On the real line the slope is what

$$\frac{f(x+h) - f(x)}{h}$$

comes to when h gets smaller and smaller. Nothing in this formula needs a line. Let z be a complex number, and let h be a small *arrow* that may point anywhere. One complex number divided by another is a complex number again. So we can simply ask.

Take f(z) = z² at the place z = 1 + i, and ask to the east, to the north and to the north-east.

| arrow h | f(z + h) − f(z) | divided by h |
| --- | --- | --- |
| 0.1 | 0.21 + 0.2i | 2.1 + 2i |
| 0.1i | −0.21 + 0.2i | 2 + 2.1i |
| 0.1 + 0.1i | 0.42i | 2.1 + 2.1i |

Three directions, and nearly the same answer. The algebra says why:

$$\frac{(z+h)^2 - z^2}{h} = \frac{2zh + h^2}{h} = 2z + h$$

The quotient is always h away from 2z. When h shrinks, *from whatever side*, all answers run together in the point 2z = 2 + 2i.

You have seen this number before. In lesson 7.11 a small letter F was turned and stretched by 2z, and it stayed an F. That was this fact in a picture. Now it gets its name.

> **Slope of a complex function.** f has the slope f′(z) at the place z if the quotient $$\tfrac{f(z+h)-f(z)}{h}$$ comes as close as you like to the one number f′(z) as soon as h is short enough, *whatever its direction*.

Multiply by h, and you have the form in which it is used:

$$f(z+h) \approx f(z) + f'(z)\cdot h$$

*A small step h becomes the step f′(z) · h.* On the real line the number f′ could only stretch or turn round. Here it does what complex numbers do. Its size stretches, its angle turns. If f′(z) = 2i, then every small arrow at z comes out twice as long and turned to the left by a quarter turn.

### Step 2: A map without a slope

Is this not true for every smooth map? Take the smoothest one there is, a mirror. It sends z = x + iy to $$\bar z = x - iy$$. No corner, no jump, nothing is bent. Ask for its slope:

$$\frac{\overline{z+h} - \bar z}{h} = \frac{\bar h}{h}$$

To the east, h = 0.1, the answer is 1. To the north, h = 0.1i, it is −0.1i/0.1i = −1. To the north-east it is −i. And making h shorter changes nothing, because only the direction of h is left in the quotient. *The answers do not run together. There is no slope, at no place.*

The picture says it without a formula. Take a small ring of arrows. Under z² the whole ring is turned and stretched. Under the mirror the arrow to the east stays, the arrow to the north goes to the south, and the order round the ring is reversed. One turn that does this to all of them does not exist.

{% include figure.html name="dc-ring" caption="Left, a small ring of steps from the place 1 + ½i. In the middle, what z² makes of them: the ring is turned and stretched as a whole. Right, what the mirror makes of them: the order round the ring runs backwards." %}

So the word "slope" asks for much more here than on the line. There, h could come from two sides. Here it comes from all around, and all of them have to agree. *A smooth function has no slope unless it treats all directions alike.* That sounds like a heavy burden. It will turn out to be a gift, for a function that obeys such a strict rule can hardly do anything unexpected.

### Step 3: The rules of Stage 9 still hold

Must we now learn to differentiate again? No. Look back at how the product rule was found, or the chain rule. Those lines add, multiply and divide, and they use that something gets small. They never ask on which side of a number we are. So they hold word for word, with arrows in the place of steps:

| function | slope |
| --- | --- |
| $$z^n$$ | $$n z^{n-1}$$ |
| $$e^{cz}$$ | $$c\,e^{cz}$$ |
| $$\sin z,\ \cos z$$ | $$\cos z,\ -\sin z$$ |
| $$\ln z$$ | $$\tfrac1z$$ |
| $$f\,g$$ | $$f'g + fg'$$ |
| $$f(g(z))$$ | $$f'(g(z))\,g'(z)$$ |

For the exponential use $$e^{z+h} - e^z = e^z(e^h - 1)$$ and $$e^h = 1 + h + \tfrac{h^2}{2} + \dots$$, which holds for every complex h. Then sin z and cos z follow, because they are made of exponentials (lesson 7.7). And ln z follows from $$e^{\ln z} = z$$: by the chain rule z · (ln z)′ = 1.

*Whoever can differentiate a formula in x can differentiate the same formula in z.* The new question is only whether it *is* a formula in z.

**Back to the boat.** For f(z) = z + e⁻ᶻ we get f′(z) = 1 − e⁻ᶻ. Newton's idea needs no change either. Near the place z the function is nearly f(z) + f′(z)h. Where is that 0? At

$$h = -\frac{f(z)}{f'(z)}$$

Here h is an arrow. *The formula tells us how far to go and in which direction.* One slope has served all directions, and dividing has picked the right one.

Start with a rough guess. One zigzag seems to take some six delays, and that is an angle of about 1 for each delay, so begin at z = i. There $$e^{-i} = 0.5403 - 0.8415i$$.

| z | f(z) | f′(z) | step h |
| --- | --- | --- | --- |
| i | 0.540 + 0.159i | 0.460 + 0.841i | −0.415 + 0.415i |
| −0.415 + 1.415i | −0.181 − 0.081i | 0.765 + 1.496i | 0.092 − 0.074i |
| −0.323 + 1.342i | −0.009 − 0.004i | 0.686 + 1.346i | 0.005 − 0.004i |
| −0.318 + 1.337i | 0.000 | | |

{% include figure.html name="dc-walk" caption="Newton's walk in the plane, from i to the solution. The size of f is shown as rings, like the lines of height on a map. Each step goes right to the bottom of the valley, or nearly." %}

So $$z = -0.318 + 1.337i$$. Read it.

- *The imaginary part.* The zigzag goes on by 1.337 in one delay of 3 seconds. A full swing is 2π, so it takes 2π/1.337 = 4.7 delays, or 14 seconds.
- *The real part.* It is negative. In one delay the zigzag shrinks to $$e^{-0.318} = 0.73$$, and in a full swing to $$e^{-0.318\cdot4.7} = 0.22$$.

The boat calms down. Half a metre to the right after 6 seconds, a quarter of a metre to the left after 13, a tenth to the right after 20. (The mirror number $$-0.318 - 1.337i$$ is a solution too, and the two together make a real swing, as in lesson 7.9. There are endlessly many others. They all have a real part below −2, so they are gone after a few seconds. The next one is $$-2.06 + 7.59i$$. Newton's walk does not tell you that. *It finds one solution near the place where you started, and it is silent about the rest.* One other solution with a positive real part, and the boat would end in the reeds. Lesson 18.7 proves that there is none.)

If Tam knew this, Tam would not push harder when nothing happens. Problem 7 shows what happens to those who do, and how much is just right.

### Step 4: Two questions are enough

How do you find out whether a map has a slope if it does not come as a formula in z? Maps often come as two real formulas, one for each coordinate:

$$f(x+iy) = u(x,y) + i\,v(x,y)$$

We cannot ask in all directions. Ask in two, and see what follows.

*To the east.* The step is a short real number p. Then u changes by $$u_xp$$ and v by $$v_xp$$, with the partial derivatives of lesson 13.2. Divided by p this is

$$a = u_x + i\,v_x$$

Call it the **east arrow**. It is what becomes of a step to the east, for each unit of its length.

*To the north.* The step is iq with a short real q. The change is $$(u_y + i\,v_y)\,q$$. Call

$$b = u_y + i\,v_y$$

the **north arrow**. The step was iq and not q, so the quotient is $$b/i$$.

If f has a slope, both quotients are the same number: a = b/i, and that means

$$b = i\,a$$

In words: **the north arrow is the east arrow, turned to the left by a right angle.** Of course it is. North is east, turned to the left by a right angle, and if the whole ring is turned and stretched together, that must stay so.

{% include figure.html name="dc-cr" caption="Left, a step to the east and one to the north. Right, what a map with a slope makes of them. The two are still equally long and still at a right angle. So each part of the one is a part of the other." %}

Write b = ia out in its parts: $$u_y + i\,v_y = i\,u_x - v_x$$. Compare the real and the imaginary parts:

$$\boxed{\;u_x = v_y, \qquad u_y = -v_x\;}$$

These are the **Cauchy-Riemann equations**. Every book has them, and many readers learn the signs by heart and mix them up in the examination. Do not learn them. Turn an arrow to the left.

*Try them.* For z² we have u = x² − y² and v = 2xy. East arrow: 2x + 2yi. North arrow: −2y + 2xi. Is that i times the first? i(2x + 2yi) = 2xi − 2y ✓. And the slope is the east arrow itself, 2x + 2yi = 2z.

For the mirror u = x and v = −y. East arrow 1, north arrow −i. Turned to the *right*. ✗

### Step 5: What if they do not fit?

Two questions gave two answers, a and b. Do they tell us what happens to *all other* steps?

Yes, if the map is smooth. For a short step h = p + iq the total differential of lesson 13.2 says that the changes simply add up:

$$f(z+h) - f(z) \approx a\,p + b\,q$$

*If the arrows fit,* put b = ia, and see how it closes:

$$a\,p + i\,a\,q = a\,(p + iq) = a\cdot h$$

So one number serves all directions. The two equations are not only necessary. For a smooth map they are enough.

*If they do not fit,* we want to see how bad it is. The step is h = p + iq, and its mirror image is $$\bar h = p - iq$$. So $$p = \tfrac{h+\bar h}{2}$$ and $$q = \tfrac{h-\bar h}{2i}$$. Put this in and collect:

$$\boxed{\;f(z+h) - f(z) \approx A\,h + B\,\bar h\;}$$

$$A = \frac{a - ib}{2}, \qquad B = \frac{a + ib}{2}$$

Each smooth map, whatever it may be, does two things to a small arrow at the same time. It turns and stretches it by A. And it takes its mirror image, turns and stretches that by B, and adds it. *The function has a slope where the mirror part B is 0, and then A is the slope.*

Divide by h. If h has the angle θ, then $$\bar h/h = e^{-2i\theta}$$, so the answer in the direction θ is

$$A + B\,e^{-2i\theta}$$

Let θ go round. **The answers lie on a circle.** Its centre is A, its radius is $$\lvert B\rvert$$. For z² the radius is 0, and all directions say the same. For the mirror A = 0 and B = 1, and the answers run round the circle with the radius 1: 1, −i, −1, i. That is what we saw in Step 2.

{% include figure.html name="dc-answers" caption="All answers of a map with A = 2 + i and B = ½. Each dot is the answer for one direction. East and west agree, and so do north and south, but the two pairs do not agree with each other." %}

From the circle you read at once how much a map can stretch a small thing: at most by $$\lvert A\rvert$$ + $$\lvert B\rvert$$, at least by the difference of $$\lvert A\rvert$$ and $$\lvert B\rvert$$. A round coin becomes an egg with these two half-axes. If $$\lvert B\rvert$$ is greater than $$\lvert A\rvert$$, the mirror has won, and writing on the coin can only be read in a mirror.

There is a quick way to A and B if the map comes as a formula with z and $$\bar z$$. For a short step z changes by h and $$\bar z$$ changes by $$\bar h$$. So *treat z and z̄ as two different letters.* A is the derivative with respect to the first, B with respect to the second. For $$\lvert z\rvert^2 = z\,\bar z$$ the product rule gives the change $$\bar z\,h + z\,\bar h$$, so $$A = \bar z$$ and B = z. Physicists and engineers write $$\tfrac{\partial f}{\partial z}$$ and $$\tfrac{\partial f}{\partial\bar z}$$ for A and B. The two are called **Wirtinger derivatives**.

{% include viz.html type="function-plot" family="compass" caption="Above left, a ring of short steps from a place z. Above right, what the function makes of them. Below, the change divided by the step, for all directions at once. The thick arrow and the large dot belong to the direction you have chosen." %}

*Try it:* begin with z², and make the step shorter. The answers run together in one point. Then take the mirror, and do the same. The circle stays as it is. Take $$\lvert z\rvert^2$$ and walk with z towards 0. What happens to the circle, and what does that say about the place 0? At last look for places where "x² + iy²" keeps the ring round. You will find two whole lines of them, and on one of the two the ring runs backwards.

### Step 6: Who has a slope?

Now we can say it for whole families.

- **Yes:** everything that is built from z itself, with +, −, ·, ÷, powers, eᶻ, sin z, wherever nothing is divided by 0. The rules of Step 3 lead from one to the next.
- **No:** everything in which $$\bar z$$ remains. That includes some that do not look like it: $$\lvert z\rvert$$, because $$\lvert z\rvert^2 = z\bar z$$; the real part, $$\tfrac{z+\bar z}{2}$$; the imaginary part; the angle of z.
- **Careful with** ln z, √z and other functions with a cut (lesson 7.11). Off the cut they have a slope, the usual one. Across the cut they jump, and where a function jumps there is no slope.

A function that has a slope at every place of a region is called **holomorphic** in the region. (Read the word as "of whole shape".) "In a region" is important. Take $$\lvert z\rvert^2$$: at the single place 0 both A and B are 0, so it has a slope there, namely 0. All around it has none. That is an accident, and nothing can be built on it. A slope at *all* places of a region is something else. It ties each place to its neighbours.

How much it ties them, we can only hint at now. On the real line a function can have a slope everywhere, and the slope can have corners, so that there is no second derivative. In the plane this never happens. If f has a slope in a region, then so has f′, and f″, and so on for ever. And if you know f on a rim, you know it inside. A later lesson of this stage proves this. Until then, take it as a promise.

## Where the formula comes from

**The rules.** Take the product rule. Write f(z + h) = f + f′h + r and g(z + h) = g + g′h + s, where r and s are small even when compared with h. Multiply:

$$\begin{aligned} & fg + (f'g + fg')\,h \\[4pt] & \quad + (\text{terms with } r,\ s \text{ and } h^2) \end{aligned}$$

Subtract fg and divide by h. In the last bracket each term divided by h still goes to 0, because $$\lvert r/h\rvert$$ and $$\lvert s/h\rvert$$ do, whatever the direction of h. What remains is f′g + fg′. Two things are used: the size of a product is the product of the sizes, and a sum of arrows is never longer than all of them together. Both hold for complex numbers as for real ones. The chain rule is the same: g(z + h) is g(z) plus the small arrow g′h, and f turns and stretches this small arrow by f′(g(z)). *One turning after the other is a product.*

**The two equations, both ways.** Suppose f has a slope. Then the quotient may be asked to the east and to the north, both answers are f′(z), and b = ia follows. Now suppose that b = ia holds, and that $$u_x, u_y, v_x, v_y$$ exist around the place and are continuous there. Then the total differential is right for u and for v with misses that are small when compared with $$\lvert h\rvert$$ (lesson 13.2). So

$$f(z+h) - f(z) = a\,p + b\,q + r = a\,h + r$$

with r/h → 0, and the quotient goes to a. *So for maps with continuous partial derivatives, "has a slope" and "the north arrow is the east arrow turned to the left" are the same thing.*

The condition is not there for decoration. Take the map with $$u = \sqrt{\lvert xy\rvert}$$ and v = 0, at the place 0. On both axes u is 0, so the east arrow and the north arrow are both 0, and b = ia holds. But go to the north-east, h = s(1 + i) with s > 0. Then u = s, and the quotient is $$\tfrac{1}{1+i}$$, not 0. *We asked in two directions, and between them the map does something else.* The slopes of u are not continuous at 0, so two questions were not enough.

**A and B.** They come from the lines in Step 5. Read them as a sieve. If b = ia, then A = (a + a)/2 = a and B = (a − a)/2 = 0. If b = −ia, as for the mirror, then A = 0 and B = a. The mean of the answers over all directions is A, because $$e^{-2i\theta}$$ has the mean 0.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Slope means: every small arrow is multiplied by the *same* number. Ask to the east: a = $$u_x + i\,v_x$$. Ask to the north: b = $$u_y + i\,v_y$$. North is east turned to the left, so b = ia, and the Cauchy-Riemann equations fall out. If it does not fit, half of a − ib is the honest part and half of a + ib is the mirror part. And if the formula contains only z, you need none of this: differentiate as you did with x.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The loudspeaker that stands behind the wall

Jona has bought a set for films: two loudspeakers for the front, and a box for the deep tones, a subwoofer, which stands beside the sofa. A microphone lies on the sofa, and the receiver plays some short, deep growls through the box and measures how long they take. On the screen it says: *distance of the subwoofer 5.7 metres*. Jona takes a tape measure. It is 3.4 metres. The wall is nearer than 5.7 metres. Is the thing broken?

In the manual, in small print: "The value may be greater than the true distance. Do not change it."

There is an electric filter in the box. It lets the deep tones pass and stops the others. A tone with the frequency f comes out multiplied by a complex number H(f), whose size says how much is left and whose angle says how much the swing is turned back (lesson 7.9). A common filter of this kind, for a border at 80 hertz, is

$$H = \frac{1}{\left(1 + \sqrt2\,s + s^2\right)^2}, \qquad s = \frac{i f}{80}$$

**Asked.** How many metres does the filter add, for growls around 40 hertz?

**Plan.** A growl is a bundle of tones close together, f and f + δ. Compare what the filter does to these two. If it only made them later, by a time τ, then the tone f would be multiplied by $$e^{-2\pi i f\tau}$$ (lesson 17.5), and from f to f + δ the factor would change by $$e^{-2\pi i\delta\tau}$$. So look at how H changes with f, as a factor. That is the slope of ln H. *One slope, and we read the delay from its imaginary part.*

**Work.** By the rules of Step 3, with N = 1 + √2 s + s²:

$$\begin{aligned} \ln H &= -2\ln N \\[6pt] \frac{d\ln H}{ds} &= -2\cdot\frac{\sqrt2 + 2s}{1+\sqrt2\,s+s^2} \end{aligned}$$

At 40 hertz s = i/2. Then the upper part is 1.4142 + i, and the lower part is 1 + 0.7071i − 0.25 = 0.75 + 0.7071i. Divide by multiplying with the mirror number:

$$\begin{aligned} &\frac{1.4142 + i}{0.75+0.7071i} \\[8pt] &= \frac{(1.4142+i)(0.75-0.7071i)}{0.5625+0.5} \\[8pt] &= \frac{1.7678-0.25i}{1.0625} \\[8pt] &= 1.6638 - 0.2353i \end{aligned}$$

Times −2 this is −3.3276 + 0.4706i. For one hertz more s changes by i/80, so for each hertz

$$\begin{aligned} D &= \frac{i}{80}\,(-3.3276+0.4706i) \\[8pt] &= -0.00588 - 0.04159i \end{aligned}$$

So a tone that is δ hertz higher is multiplied by the additional factor $$e^{D\delta}$$. Read the two parts.

- *Imaginary part.* −0.04159 = −2πτ, so τ = 0.00662 seconds. The growl comes 6.6 thousandths of a second late. (Engineers call this the **group delay**.) In this time sound travels 343 · 0.00662 = 2.27 metres.
- *Real part.* −0.0059. The tone at 41 hertz is 0.6 per cent weaker than the one at 40. The filter has hardly begun to work.

And 3.4 + 2.3 = 5.7. The tape measure is right, and the receiver is right. *It does not measure where the box stands. It measures when the sound arrives, and that is what matters.* It will let the front loudspeakers wait until the slow box has got going.

{% include figure.html name="dc-sub" caption="By how many metres the box seems to be further away, for each frequency. A pure delay would be a level line. This filter comes close to it, below its border at 80 hertz." %}

**Close.** Test it without a derivative. H at 39 hertz has the angle −84.25°, at 41 hertz −89.02°. That is 4.77° for two hertz, or 0.0416 for each hertz in radians ✓. And what if Jona trusts the tape and types in 3.4? At 80 hertz s = i, so N = √2 i, N² = −2 and H = −½. The box swings exactly the wrong way round at the border. If the front loudspeakers play the same tone without a filter, they pull while it pushes, and the bass gets thin. With 5.7 they wait 0.0066 seconds, that is 0.53 of a turn at 80 hertz, and both push together again, or nearly.

*One derivative has given two answers, how late and how much weaker.* For a function of a real letter we would have needed two real functions and two derivatives. Here they come in one packet.

### Example 2: Your move. Which effect keeps a coin round?

Mio makes posters. The picture program has a field for one's own effects: one types in where the point (x, y) should go, one formula for the new x and one for the new y. Mio wants effects that bend a picture without spoiling faces and letters. As a test there is a coin with the radius of 1 millimetre and the letter F on it.

**Asked.** For each of the four effects: what becomes of the coin at the given place? Is it round, how large is it, how is it turned, and can the F still be read?

**Plan.** Calculate the east arrow $$a = u_x+i\,v_x$$ and the north arrow $$b = u_y+i\,v_y$$ at the place. If b = ia, then a is the slope, and all is well. If not, calculate A and B.

- (a) u = x² − y² + 2y, v = 2xy − 2x, at the place 1 + 3i.
- (b) u = x² + y², v = 2xy, at the place 1 + 3i.
- (c) u = x/(x² + y²), v = y/(x² + y²), at the place 1 + 3i.
- (d) u = x + ½ sin x cosh y, v = y + ½ cos x sinh y, at the place i.

<details class="check" markdown="1">
<summary>Part (a): the first effect</summary>

East: a = 2x + i(2y − 2) = 2 + 4i. North: b = (−2y + 2) + 2x i = −4 + 2i.

Is b = ia? i(2 + 4i) = 2i − 4 ✓.

**Answer:** The coin stays round. Its radius becomes $$\lvert2+4i\rvert = 4.5$$ millimetres, and it is turned to the left by the angle of 2 + 4i, that is 63°. The F can be read. This holds at every place, because 2x + i(2y − 2) and its north arrow always fit.

**Close.** So it must be a formula in z. It is $$z^2 - 2iz$$: the square gives x² − y² + 2xyi, and −2i(x + iy) = 2y − 2xi. The slope is 2z − 2i, at 1 + 3i this is 2 + 4i ✓.

</details>

<details class="check" markdown="1">
<summary>Part (b): only one sign is different</summary>

East: a = 2x + 2y i = 2 + 6i. North: b = 2y + 2x i = 6 + 2i.

ia = −6 + 2i. That is not b. So calculate:

$$\begin{aligned} A &= \frac{(2+6i) - i(6+2i)}{2} = \frac{4}{2} = 2 \\[8pt] B &= \frac{(2+6i)+i(6+2i)}{2} = \frac{12i}{2} = 6i \end{aligned}$$

**Answer:** The coin becomes an egg. The longest half-axis is 2 + 6 = 8 millimetres, the shortest one 6 − 2 = 4. And because $$\lvert B\rvert$$ is greater than $$\lvert A\rvert$$, the F stands in mirror writing.

**Close.** Look at the area. The determinant of lesson 13.5 is $$u_xv_y-u_yv_x = 2\cdot2-6\cdot6 = -32$$. The half-axes give 8 · 4 = 32, and the minus sign says "mirrored" ✓.

</details>

<details class="check" markdown="1">
<summary>Part (c): the mirror ball</summary>

With $$r^2 = x^2+y^2 = 10$$ the quotient rule gives

$$\begin{aligned} u_x &= \frac{y^2-x^2}{r^4} = 0.08 \\[8pt] v_x &= \frac{-2xy}{r^4} = -0.06 \\[8pt] u_y &= -0.06, \quad v_y = \frac{x^2-y^2}{r^4} = -0.08 \end{aligned}$$

So a = 0.08 − 0.06i and b = −0.06 − 0.08i. Now ia = 0.06 + 0.08i, and that is −b. *The north arrow is the east arrow turned to the right.*

$$\begin{aligned} A &= \frac{a-ib}{2} = 0 \\[8pt] B &= \frac{a+ib}{2} = 0.08-0.06i \end{aligned}$$

**Answer:** The coin stays round, with a radius of 0.1 millimetres. But the F is mirrored.

**Close.** With z the formula is $$\tfrac{z}{z\bar z} = \tfrac1{\bar z}$$. It contains only $$\bar z$$, so there is only a mirror part. *All angles are kept in size, and all are reversed.* Two maps of this kind one after the other would be fine again.

</details>

<details class="check" markdown="1">
<summary>Part (d): the wave</summary>

At x = 0, y = 1: $$u_x = 1+\tfrac12\cos0\,\cosh1 = 1.77$$ and $$v_x = -\tfrac12\sin0\,\sinh1 = 0$$. So a = 1.77. And $$u_y = \tfrac12\sin0\,\sinh1 = 0$$, $$v_y = 1+\tfrac12\cos0\,\cosh1 = 1.77$$, so b = 1.77i = ia ✓.

**Answer:** Round, 1.77 millimetres, not turned, and readable.

**Close.** The sine of a sum, with cos iy = cosh y and sin iy = i sinh y (lesson 7.8), gives sin(x + iy) = sin x cosh y + i cos x sinh y. So this effect is $$z+\tfrac12\sin z$$, and $$1+\tfrac12\cos z$$ is its slope. *Whoever types formulas in z cannot spoil a coin.* So Mio may take any formula in z, work out its two parts, and type them in.

{% include figure.html name="dc-coins" caption="What the four effects make of the same coin. The sizes are adapted. Only (a) and (d) can be read, and only (b) is an egg." %}

</details>

### Example 3: Off the usual path. The program that gets louder in the van

A phone lies in a delivery van, and somebody makes a call. The engine hums on one tone, and the hum is in the call. Nel has an idea: put a second microphone under the bonnet, where one hears nothing but the engine. Let the hum there be the complex number a, and the hum in the phone the number b. The same tone, only with another strength and another angle. So there is one complex number w with w · a = b. Multiply the engine microphone by w, subtract it, and the hum is gone.

Nobody knows w. The program has to find it by itself, again and again, because it changes when a window is opened. What is left is e = b − wa. So the program should change w by small steps, downhill, until $$\lvert e\rvert^2$$ is as small as possible.

**Asked.** In which direction must w be changed?

**The wrong turn.** Nel calculates the slope of E = $$\lvert e\rvert^2$$ with respect to w. "The derivative of a square is two times the thing, times the derivative of the inside. The inside is b − wa, its derivative is −a. So the slope is −2ea, and downhill is +ea." Nel writes into the program: *in each round, add 0.2 · e · a to w*. On the bench, where the two microphones hear the hum with angles only 10° apart, it disappears within a second. Nel is pleased and builds it into the van. There it hums louder and louder, until it howls.

**What went wrong.** $$\lvert e\rvert^2$$ is not e². It is $$e\,\bar e$$, and there the conjugate is in it. *E has no slope with respect to w. It has a real value, and no number in the plane can say of a real value how it is turned.* Nel has treated an expression with $$\bar w$$ as a formula in w.

Follow the numbers. After one round with the wrong rule the rest is

$$b - (w+0.2\,ea)\,a = e\,(1-0.2\,a^2)$$

Let $$\lvert a\rvert$$ = 1, and let the clock start so that b has the angle 0. On the bench a has the angle 10°, so a² has 20°, and the size of the bracket is 0.81. Good. In the van a has the angle 60°. Then a² has 120°, and

$$1-0.2\,(-0.5+0.866i) = 1.1-0.173i$$

with the size 1.11. *Eleven per cent more in each round,* and after twenty rounds almost nine times as much.

**How to notice.** Ask what must *not* matter. When the program starts its clock a little later, a and b are both turned by the same angle, and nothing else has changed. A good rule must not feel this. If a and b are turned by α, then e turns by α, and the right w is still b/a. So the change of w must not turn at all. But e · a turns by 2α. *The rule depends on when one looks at the clock. So it is wrong,* whatever it does on the bench. The second sign: a real quantity was to be made small, and somewhere a derivative "with respect to a complex number" was taken by the usual rules.

**The right way.** Ask honestly what a small step h does. The rest becomes e − ah, so

$$\begin{aligned} \lvert e-ah\rvert^2 &= (e-ah)(\bar e-\bar a\bar h) \\[4pt] &\approx \lvert e\rvert^2 - \left(\bar e\,a\,h + e\,\bar a\,\bar h\right) \end{aligned}$$

The two terms in the bracket are mirror images. Their sum is twice the real part of $$\bar e a\cdot h$$. For a given length of h this is greatest when $$\bar ea\cdot h$$ is real and positive, that is, when h points like the conjugate of $$\bar ea$$:

$$h = \text{(small number)}\cdot e\,\bar a$$

*One bar, that is the whole difference.* Now the rest after one round is e(1 − 0.2 · $$\bar aa$$) = 0.8e, for every angle of a. After twenty rounds one per cent is left. And e · $$\bar a$$ does not turn when the clock is moved ✓.

{% include figure.html name="dc-van" caption="What is left of the hum, round by round, with the engine microphone 60 degrees off. With the bar it goes to 0 on a straight way. Without the bar it spirals outwards." %}

**Close.** In the language of Step 5: for E = $$e\bar e$$ the honest part is $$A = -a\bar e$$ and the mirror part is $$B = -\bar ae$$, each the mirror image of the other. That is so for every *real* E. **Uphill is the direction of B, not of A.** The rule with the bar was published in 1975, on two pages, as the *complex LMS algorithm* (LMS stands for "least mean square"). Echo cancellers and antennas that steer themselves still use it.

## What people get wrong

1. **Asking only along the line.** "On the real line $$\lvert z\rvert^2$$ is x², and that has the slope 2x." To the east the answer is right. To the north it is another one. *How to notice:* take a step i · 0.001 as well as a step 0.001. If the quotients do not agree, stop.
2. **The signs of the two equations.** $$u_x = -v_y$$ is written, or both signs are plus. *How to notice:* test with f(z) = z, where u = x and v = y. Then $$u_x = v_y = 1$$. For the second one, test with f(z) = iz, where u = −y and v = x: $$u_y = -1$$ and $$v_x = 1$$.
3. **Putting the slope together from the wrong parts.** $$u_x+i\,u_y$$ looks nice. It is the *conjugate* of the slope. Right is $$u_x+i\,v_x$$, the east arrow: both parts of the result, one direction of the step. *How to notice:* for z² it must be 2z, and not $$2\bar z$$.
4. **A place instead of a region.** Somebody finds that the equations hold at one place, or on one line, and calls the function holomorphic. *How to notice:* look at the word "for". The equations must hold for *all* places of a region. x² + iy² fulfils them on the line x = y and nowhere beside it.
5. **A hidden bar.** $$\lvert z\rvert$$, Re z, the angle, "the larger part", a dot product of complex lists, a power P = $$\lvert U\rvert^2$$/R. None of them shows a bar, and each has one inside. *How to notice:* ask of the result whether it is always real, or always positive. If so, it has no slope, except where the slope is 0 (Problem 12).
6. **Setting the slope of a real quantity to zero.** To make a real E(z) small one wants a place where E does not change in any direction. That means A = 0 and B = 0, and because one is the mirror image of the other, one condition is enough: B = 0. It is not "the derivative of E by the usual rules is 0". *How to notice:* put the solution in and try four small steps, east, north, west and south. E must grow each time.
7. **"Small shapes stay in shape", said about a large shape.** A coin of a millimetre stays round. A plate at the same place may become a kidney. *How to notice:* compare f′ at the two ends of the shape. If the two numbers differ much, so does the picture. And where f′ is 0 even a small coin is lost: there angles are doubled or worse.

## Your turn

Thirteen problems. The first five train the hand, the next five take you out into the world, and the last three ask for more.

### Warm-up

**1.** Ask by hand. Let f(z) = z² + 3z and g(z) = $$z\bar z$$, and take the place z = 1 + 2i.

- (a) Calculate the quotient of f for h = 0.1 and for h = 0.1i. What do both come to when h shrinks?
- (b) Where does f send the short arrow h = 0.02 − 0.01i that starts at z? Give the arrow, not the end point.
- (c) Calculate the quotient of g for the same two steps, 0.1 and 0.1i. What do you conclude?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) f(z + h) − f(z) = 2zh + h² + 3h, so the quotient is 2z + 3 + h = 5 + 4i + h. To the east 5.1 + 4i, to the north 5 + 4.1i. Both come to 5 + 4i.

(b) It is multiplied by the slope: (5 + 4i)(0.02 − 0.01i) = 0.1 − 0.05i + 0.08i + 0.04 = 0.14 + 0.03i.

(c) g(z + h) − g(z) = $$z\bar h + \bar zh + h\bar h$$. To the east (h = 0.1) the quotient is $$z+\bar z+0.1$$, and that is 2.1. To the north (h = 0.1i, so $$\bar h/h = -1$$) it is $$-z+\bar z-0.1i$$, and that is −4.1i. With shorter steps these become 2 and −4i. The answers do not run together, so g has no slope at this place.

**Check.** (b) without the slope: the exact arrow has h² = 0.0003 − 0.0004i in addition. That is small beside 0.14 ✓.

**Answer:** (a) 5.1 + 4i and 5 + 4.1i, both go to 5 + 4i. (b) 0.14 + 0.03i. (c) 2.1 and −4.1i, no slope.

</details>

**2.** Differentiate by the rules, and put in the place.

- (a) z³ − 2iz at 1 + i
- (b) $$\tfrac{1}{z-i}$$ at 2 + i
- (c) $$e^{2iz}$$ at $$\tfrac\pi4+i$$
- (d) $$\tfrac{z}{z^2+1}$$ at 1 + i. Where has this function no slope?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 3z² − 2i. With (1 + i)² = 2i this is 6i − 2i = 4i.

(b) $$-\tfrac{1}{(z-i)^2} = -\tfrac14$$.

(c) $$2i\,e^{2iz}$$. Here 2iz = iπ/2 − 2, so $$e^{2iz} = i\,e^{-2}$$, and the slope is $$2i\cdot i\,e^{-2} = -2e^{-2} = -0.271$$.

(d) By the quotient rule $$\tfrac{(z^2+1)-z\cdot2z}{(z^2+1)^2} = \tfrac{1-z^2}{(z^2+1)^2}$$. With z² = 2i:

$$\begin{aligned} \frac{1-2i}{(1+2i)^2} &= \frac{1-2i}{-3+4i} \\[8pt] &= \frac{(1-2i)(-3-4i)}{25} \\[8pt] &= \frac{-11+2i}{25} \end{aligned}$$

The function has no value, and so no slope, where z² = −1, that is at i and at −i.

**Check.** (c): the size of $$e^{2iz}$$ is $$e^{-2}$$, because only the imaginary part of z counts for the size ✓.

**Answer:** (a) 4i. (b) −0.25. (c) −0.271. (d) −0.44 + 0.08i; no slope at i and −i.

</details>

**3.** Five maps are given by their two parts. Which of them have a slope, and where? Name the function in z if there is one.

- (a) u = x² − y² + x, v = 2xy + y
- (b) u = x + y, v = x − y
- (c) $$u = e^{-y}\cos x$$, $$v = e^{-y}\sin x$$
- (d) u = x², v = y²
- (e) u = 3, v = x

<details class="check" markdown="1">
<summary>Solution</summary>

Always the same question: is the north arrow b = $$u_y+i\,v_y$$ equal to i times the east arrow a = $$u_x+i\,v_x$$?

(a) a = 2x + 1 + 2yi, b = −2y + (2x + 1)i = ia ✓ everywhere. Which function is it? With y = 0 the map is x² + x, so try z² + z. Its two parts are x² − y² + x and 2xy + y ✓.

(b) a = 1 + i, b = 1 − i. But ia = i − 1 = −b. A mirror: f = (1 + i)$$\bar z$$. No slope anywhere.

(c) a = $$e^{-y}(-\sin x+i\cos x)$$, b = $$-e^{-y}(\cos x+i\sin x)$$. And ia = $$e^{-y}(-i\sin x-\cos x)$$ = b ✓. The function is $$e^{ix-y} = e^{iz}$$.

(d) a = 2x, b = 2yi. They fit where x = y. So there is a slope on this one line and nowhere beside it. The function is holomorphic nowhere.

(e) a = i, b = 0. ia = −1. No slope anywhere.

**Check.** (b) at z = 1 + i: u = 2, v = 0, and (1 + i)(1 − i) = 2 ✓.

**Answer:** (a) everywhere, z² + z. (b) nowhere. (c) everywhere, $$e^{iz}$$. (d) only on the line x = y. (e) nowhere.

</details>

**4.** Of a map with a slope you know only this: at a certain place a step of 1 millimetre to the east becomes the arrow 3 − 2i.

- (a) What becomes of a step of 1 millimetre to the north?
- (b) What becomes of the step −1 + i?
- (c) A tiny square has the area 0.01 square millimetres. What area does its image have?
- (d) Which step becomes exactly 1, one millimetre to the east?
- (e) Another map mirrors and keeps the shape of small things, and it too sends the east step to 3 − 2i. Where does it send the north step?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Turn to the left: i(3 − 2i) = 2 + 3i.

(b) (3 − 2i)(−1 + i) = −3 + 3i + 2i + 2 = −1 + 5i.

(c) Both sides become longer by the factor $$\lvert 3-2i\rvert$$ = √13. So the area becomes 13 times as large, 0.13.

(d) $$\tfrac{1}{3-2i} = \tfrac{3+2i}{13} = 0.231+0.154i$$.

(e) Turn to the right: −i(3 − 2i) = −2 − 3i.

**Check.** (b): minus the east arrow plus the north arrow, −3 + 2i + 2 + 3i = −1 + 5i ✓.

**Answer:** (a) 2 + 3i. (b) −1 + 5i. (c) 0.13 square millimetres. (d) 0.231 + 0.154i. (e) −2 − 3i.

</details>

**5.** Where does each of these have a slope? Calculate the mirror part B, treating z and $$\bar z$$ as two different letters.

- (a) z · Re z
- (b) $$\bar z\,z^2$$
- (c) $$\tfrac{1}{z^2+4}$$
- (d) $$e^{\bar z}$$
- (e) z² + $$\bar z^2$$
- (f) √z, the root with a positive real part, with the cut along the negative numbers

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$z\cdot\tfrac{z+\bar z}{2}$$, so B = z/2. This is 0 only at 0. There A = $$z+\tfrac{\bar z}{2}$$ = 0, so the slope at 0 is 0.

(b) B = z². Only at 0, with the slope 0.

(c) No bar, so B = 0. A slope everywhere except at ±2i, where nothing is defined.

(d) B = $$e^{\bar z}$$, and an exponential is never 0. No slope anywhere.

(e) B = 2$$\bar z$$. Only at 0, with the slope 0. (The function is 2x² − 2y², a real one.)

(f) A slope, $$\tfrac{1}{2\sqrt z}$$, everywhere except at 0 and on the cut. Across the cut the root jumps from the upper to the lower half of the imaginary axis.

**Check.** (e) with steps at z = 1: to the east the slope of 2x² is 4, to the north the slope of −2y² is 0. They differ ✓.

**Answer:** (a), (b), (e) only at 0. (c) everywhere but ±2i. (d) nowhere. (f) everywhere but on the cut and at 0.

</details>

### In the wild

**6.** *The map from the cellar.* A forester finds an old map in a damp cellar. Its scale is 1 : 25,000, so a kilometre should be 40 millimetres. A net of kilometres is printed on it, and with this net one can see what the damp has done. The side of a square that should go 40 millimetres to the east now goes 40.48 to the east and 0.24 to the north. The side that should go 40 to the north goes 0.08 to the east and 39.84 to the north. It is the same on the whole sheet.

- (a) Divide by 40. What are a, b, A and B?
- (b) By how many per cent does the map stretch at most and at least? In which directions?
- (c) "I have measured both sides," says the forester. "One is 1.2 per cent too long, the other 0.4 too short. So I am never wrong by more than 1.2 per cent." Is that right?
- (d) A walk of 7 kilometres goes in the worst direction. By how many metres does the map deceive?
- (e) Can a photocopier that enlarges and turns repair the map? What remains?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The paper has become a map in the sense of this lesson, with the same arrows at each place. East and north are given. The question is about all other directions.

(a) a = 1.012 + 0.006i and b = 0.002 + 0.996i. Then −ib = 0.996 − 0.002i, so

$$\begin{aligned} A &= \frac{1.012+0.006i+0.996-0.002i}{2} \\[4pt] &= 1.004+0.002i \\[8pt] B &= \frac{1.012+0.006i-0.996+0.002i}{2} \\[4pt] &= 0.008+0.004i \end{aligned}$$

(b) $$\lvert A\rvert$$ = 1.0040 and $$\lvert B\rvert$$ = 0.0089. So at most 1.0129, that is 1.3 per cent too long, and at least 0.9951, half a per cent too short. The longest direction is where $$B\,e^{-2i\theta}$$ points like A. The angle of B is 26.6°, that of A is 0.1°, so 2θ = 26.5° and θ = 13°. *The worst direction is 13 degrees north of east.* The shortest one is at a right angle to it.

(c) Nearly, but no. Two directions do not know what happens between them. Here the worst direction lies close to one of the two sides, so the mistake is small. If B had the angle 90°, the worst direction would be the diagonal, and both sides of the square would have the right length.

(d) 7 kilometres are measured as 7 · 1.0129 = 7.09. That is 90 metres.

(e) Enlarging and turning is multiplying by one number. Divide by A, and the honest part becomes 1. The mirror part stays: $$\lvert B\rvert$$/$$\lvert A\rvert$$ = 0.9 per cent, sometimes too long and sometimes too short. *A photocopier has a slope, the damp had none.* For the rest one has to stretch the sheet in one direction, as programs for old maps do.

**Check.** Area: $$\lvert A\rvert^2$$ − $$\lvert B\rvert^2$$ = 1.00802 − 0.00008 = 1.00794. The two sides give 1.012 · 0.996 − 0.002 · 0.006 = 1.00794 ✓.

**Answer:** (a) A = 1.004 + 0.002i, B = 0.008 + 0.004i. (b) +1.3 per cent at 13° north of east, −0.5 per cent at a right angle to it. (c) No, 1.3. (d) 90 m. (e) Only the part A; ±0.9 per cent remain.

</details>

**7.** *How hard should Tam push?* Let Tam take back the share c of the distance in one delay. (In the lesson c was 1.) Then

$$f(z) = z + c\,e^{-z} = 0$$

- (a) For a very calm Tam there are two real solutions and no zigzag. For which c do the two become one? There the curve touches the axis, so f = 0 *and* f′ = 0.
- (b) For a hasty Tam the zigzag grows. At the border it neither grows nor dies out, so z = iω with a real ω. Find c and ω.
- (c) How long does a full swing take at the border, in delays?
- (d) Tam takes c = 1.7. Start from the border solution and do one step of Newton's method. By what factor does the zigzag grow in each full swing?
- (e) What do you advise?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The same function as in the lesson with one more letter. (a) and (b) need no computer, only the two parts of an equation.

(a) f′ = 1 − c e⁻ᶻ = 0 says c e⁻ᶻ = 1. Put this into f = 0: z + 1 = 0, so z = −1. Then c = e⁻¹ = 0.368. For a smaller c there are two real solutions, one above −1 and one below.

(b) $$i\omega+c\,e^{-i\omega} = 0$$, that is iω + c cos ω − ic sin ω = 0. The real part says cos ω = 0, so ω = π/2 or 3π/2 or 5π/2 and so on. The imaginary part says ω = c sin ω. With π/2 this is c = π/2 = 1.571. With 3π/2 c would be negative, and with 5π/2 it would be 7.85. Tam pushes harder and harder and comes to the smallest one first: c = ω = π/2.

(c) 2π/(π/2) = 4 delays.

(d) At z = iπ/2 we have e⁻ᶻ = −i. So f = i · 1.5708 − 1.7i = −0.1292i and f′ = 1 + 1.7i.

$$\begin{aligned} h &= \frac{0.1292i}{1+1.7i} \\[8pt] &= \frac{0.1292i\,(1-1.7i)}{3.89} \\[8pt] &= 0.0565+0.0332i \end{aligned}$$

So z ≈ 0.0565 + 1.604i. A full swing takes 2π/1.604 = 3.92 delays, and in this time the zigzag grows by the factor $$e^{0.0565\cdot3.92} = 1.25$$.

(e) Take back about *a third* of the distance in each delay, and not more. Then the boat comes back without a zigzag, and it cannot be done faster without one. Whoever takes three times as much gets a zigzag that calms down. Whoever takes more than 1.57 times the distance ends in the reeds. *With a delay, patience is not a virtue but a number.*

{% include figure.html name="dc-hasty" caption="The distance from the middle for three people at the tiller, measured in delays: c = 0.37, c = 1 and c = 1.7." %}

**Check.** Simulated step by step, the turning points for c = 1.7 are 1.34, 1.68 and 2.09 on the one side. Each is 1.25 times the one before ✓. (What the model leaves out: a real boat does not only answer late, it also answers slowly. And a real tiller has an end.)

**Answer:** (a) c = 1/e = 0.368. (b) c = ω = π/2. (c) 4 delays. (d) 1.25. (e) About a third of the distance in each delay.

</details>

**8.** *A heap of grain that rings.* A grain dealer has to know how damp the grain is, for damp grain goes mouldy. In the instrument a radio wave runs to and fro in a pipe, and the pipe rings like a bell, at about 2,450 megahertz. Filled with grain it rings lower, and the ringing dies out faster. Both effects are described by *one* complex number F: the swing is $$e^{2\pi iFt}$$. It depends on a complex number ε, which says how the filling answers to the wave: the real part says how strongly it answers, the imaginary part how much of the wave it swallows. F is a formula in ε without a bar.

- (a) F = F₁ + iF₂ with a positive F₂. What does F₂ do?
- (b) To set up the instrument somebody fills in dry plastic beads, which swallow nothing. ε grows by 0.10, and F falls by 4.0 megahertz. What is the slope of F? Why is one measurement with a *real* change enough?
- (c) The empty pipe loses so little that we may take its F as real. The grain changes ε by 0.25 − 0.03i. By how much does the ringing get lower, and after what time has it died down to $$\tfrac1e$$?
- (d) The grain may lie loosely or be shaken down. Then ε changes by p · (0.25 − 0.03i), with an unknown p. Which quantity does not depend on p?
- (e) When would this fail?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A small change goes in, a small change comes out, and between them stands one complex number. The step to the east was measured, and the step in another direction is wanted.

(a) $$e^{2\pi i(F_1+iF_2)t} = e^{2\pi iF_1t}\cdot e^{-2\pi F_2t}$$. The ringing dies out, the faster the larger F₂ is.

(b) The slope is −4.0/0.10 = −40 megahertz for each unit. Because F has a slope, the answer is the same number for a step in every direction, also for one with an imaginary part. *The dry beads have told what damp grain will do.*

(c) −40 · (0.25 − 0.03i) = −10 + 1.2i. The ringing gets lower by 10 megahertz, and F₂ = 1.2 megahertz. It has fallen to 1/e when 2πF₂t = 1:

$$t = \frac{1}{2\pi\cdot1{,}200{,}000} = 0.00000013\ \text{seconds}$$

(d) The *angle* of the change. The two parts are −10p and 1.2p, so the ratio 1.2/10 = 0.12 is the same for each p. It comes from the angle of 0.25 − 0.03i, that is, from what the grain is and not from how much of it is there. Instruments for grain and for tobacco measure two quantities at the same time for this reason. *How the heap was poured falls out.*

(e) If the changes are not small. Then the slope is not the same on the whole way from the empty pipe to the full one, and the second derivative comes in. Also if ε is not only stretched by p when the grain is shaken down, which holds only roughly. For a real instrument one tests with grain of known dampness.

**Check.** Sign: ε gets a negative imaginary part for something that swallows, and −40 · (−0.03i) = +1.2i, which means dying out ✓.

**Answer:** (a) It makes the ringing die out. (b) −40 MHz; the slope is the same in all directions. (c) 10 MHz lower, 0.13 millionths of a second. (d) The ratio 0.12 of the two parts. (e) For large changes.

</details>

**9.** *A swirl that spoils faces.* Every picture program has an effect called "twirl". Each point at the distance r from the centre is turned by an angle that grows with r, say by r itself, in radians:

$$T(z) = z\,e^{i\lvert z\rvert}$$

- (a) A coin lies at z = 1. Find the east arrow (a step outwards) and the north arrow (a step sideways, which does not change $$\lvert z\rvert$$ to first order).
- (b) Calculate A and B. How long and how wide is the egg? What about its area?
- (c) Mio would like a swirl that looks the same on all sides and keeps coins round. Let it be $$S(z) = z\cdot s(r)\,e^{i\varphi(r)}$$, with any two smooth functions s and φ. Show that this is impossible.
- (d) The function $$z^{1+0.5i} = e^{(1+0.5i)\ln z}$$ does swirl, and coins stay round. What is its price?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** $$\lvert z\rvert$$ is in the formula, so there is a bar in it. Whether the damage is large, A and B will say.

(a) Outwards, h = p: T = (1 + p)$$e^{i(1+p)}$$. The change for each unit is $$a = e^i(1+i)$$. Sideways, h = iq: $$\lvert z\rvert$$ stays 1, so T = (1 + iq)$$e^i$$ and $$b = i\,e^i$$. For a slope b would have to be ia = $$e^i(i-1)$$.

(b)

$$\begin{aligned} A &= \tfrac12e^i(1+i+1) = e^i\left(1+\tfrac i2\right) \\[6pt] B &= \tfrac12e^i(1+i-1) = e^i\cdot\tfrac i2 \end{aligned}$$

So $$\lvert A\rvert = \sqrt{1.25} = 1.118$$ and $$\lvert B\rvert = 0.5$$. The egg has the half-axes 1.618 and 0.618. It is 2.6 times as long as it is wide. Its area is 1.618 · 0.618 = 1, the same as before. (The two numbers are the golden ratio and its reciprocal, by chance.)

(c) At z = r on the real axis: sideways b = i · s$$e^{i\varphi}$$. Outwards, by the product rule, a = (s + r s′ + i r s φ′)$$e^{i\varphi}$$. We need b = ia, so a = s$$e^{i\varphi}$$, and that means

$$r\,s' + i\,r\,s\,\varphi' = 0$$

Real and imaginary parts: s′ = 0 and φ′ = 0. So s and φ are constant, and S only turns and stretches the whole picture. *A swirl that looks the same on all sides spoils each coin that lies where the turning or the stretching changes with r.*

(d) Write z = $$r\,e^{i\theta}$$. Then (1 + 0.5i)(ln r + iθ) has the real part ln r − 0.5θ and the imaginary part θ + 0.5 ln r. The angle grows with ln r: that is the swirl. But the size is $$r\,e^{-0.5\theta}$$, and it depends on θ. Once round, the picture has shrunk to $$e^{-\pi} = 0.043$$. *It does not close. There is a seam from the centre to the edge,* where a large picture meets a small one. The next lesson shows a picture in which this seam has been made to disappear.

{% include figure.html name="dc-swirl" caption="The same net and the same coins under the twirl of the program, and under the power 1 + ½i. On the right the coins stay round, but the picture has a seam." %}

**Check.** (b) with the determinant: a = (0.5403 + 0.8415i)(1 + i) = −0.3012 + 1.3818i and b = −0.8415 + 0.5403i, so $$u_xv_y-u_yv_x$$ = −0.3012 · 0.5403 + 0.8415 · 1.3818 = 1.000 ✓.

**Answer:** (a) $$e^i(1+i)$$ and $$i\,e^i$$. (b) 1.618 and 0.618, the area stays. (c) s′ = φ′ = 0. (d) A seam: once round, the size changes by the factor 0.043.

</details>

**10.** *The car at the end of the cable.* A farm hangs on a long cable. At its beginning there are 230 volts, and the cable has the resistance Z = 0.5 + 0.2i ohms. A car is being charged, and it takes P = 7,400 watts. The voltage U at the farm is a complex number, because the cable also shifts the swing. For alternating current the power is the real part of $$U\bar I$$ (lesson 7.9). A charger takes its current in step with the voltage, so here $$U\bar I$$ is real, and it is P itself. The current is I = (230 − U)/Z. So

$$F(U) = U\,(230-\bar U) - P\,\bar Z = 0$$

- (a) Derive this equation.
- (b) Why does Newton's method in the form of Step 3 not work here? Give A and B.
- (c) Use A h + B $$\bar h$$ = −F, and do the first step from U = 230.
- (d) After two more steps one has U = 212.4 − 6.4i. At least 207 volts are demanded. With a second car, 14,800 watts, U = 190.2 − 12.9i. What do you say?
- (e) Newton's method breaks down where the map F folds, that is, where $$\lvert A\rvert$$ = $$\lvert B\rvert$$. What does this mean for the cable?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A power is a product of one quantity and the conjugate of another one. As soon as power is given, there is a bar, and there is no slope.

(a) $$P = U\bar I = U\,\tfrac{230-\bar U}{\bar Z}$$. Multiply both sides by $$\bar Z$$ and bring everything to one side.

(b) $$\bar U$$ stands in the formula. For a step h the change is $$h(230-\bar U)-U\bar h$$, so A = 230 − $$\bar U$$ and B = −U. B is never 0 near 230. *It is even the main part.*

(c) At U = 230: A = 0, B = −230, and

$$\begin{aligned} F &= -P\bar Z = -7{,}400\,(0.5-0.2i) \\[4pt] &= -3{,}700+1{,}480i \end{aligned}$$

So −230$$\bar h$$ = 3,700 − 1,480i, $$\bar h$$ = −16.1 + 6.4i and h = −16.1 − 6.4i. The first step leads to U = 213.9 − 6.4i. *Whoever forgets the bar gets +6.4i, the wrong direction.*

(d) $$\lvert 212.4-6.4i\rvert$$ = 212.5 volts, allowed. $$\lvert 190.2-12.9i\rvert$$ is about 191 volts, not allowed: lamps get dim and motors hot. The second car has to wait until night, or both charge with half the power.

(e) $$\lvert230-\bar U\rvert = \lvert U\rvert$$. *As much voltage is lost on the way as arrives.* Beyond this no solution exists. The two parts of the equation show it. Write U = x + iy. The left side is 230U − $$\lvert U\rvert^2$$. The imaginary parts give 230y = −0.2P, and the real parts give 230x − x² − y² = 0.5P, or

$$(x-115)^2 = 13{,}225-0.5P-y^2$$

As long as the right side is positive, there are two solutions, one on each side of x = 115. At 25,400 watts it is still 37, at 25,500 watts it is −17, and no square is negative. Between the two it is 0. There x = 115, so U and 230 − U are equally long: that is the fold. If one takes still more current, more is lost than won, and the power falls. This is the most that the cable can give, here about 25,500 watts. In a large network this is one of the ways in which a blackout begins: the voltage collapses because everybody wants to have more than the lines can carry.

{% include figure.html name="dc-cable" caption="The voltage at the farm against the power. For each power there are two solutions. The upper one is wanted. At the tip the map folds, and beyond it there is none." %}

**Check.** Put U = 212.38 − 6.43i into the equation: U(230 − $$\bar U$$) = (212.38 − 6.43i)(17.62 − 6.43i) = 3,742 − 41 − (1,366 + 113)i = 3,700 − 1,480i, up to rounding ✓.

**Answer:** (b) A = 230 − $$\bar U$$, B = −U. (c) 213.9 − 6.4i. (d) One car yes (212.5 V), two cars no (191 V). (e) As much voltage is lost in the cable as arrives; more than about 25,500 W cannot be had.

</details>

### Stretch

**11.** *The circle of answers.* A smooth map has the honest part A and the mirror part B at some place.

- (a) Let the step h turn once round, to the left. How often does the answer $$A+Be^{-2i\theta}$$ go round its circle, and in which direction?
- (b) A small coin becomes an ellipse. Show that its half-axes are $$\lvert A\rvert$$ + $$\lvert B\rvert$$ and the difference of $$\lvert A\rvert$$ and $$\lvert B\rvert$$, and that the two directions which become the axes are at a right angle to each other *before* the map too.
- (c) Show that the area is multiplied by $$\lvert A\rvert^2$$ − $$\lvert B\rvert^2$$, and that this is the determinant $$u_xv_y-u_yv_x$$.
- (d) A map has the east arrow 3 and the north arrow 1 + 2i. How long and how wide is the image of a coin with the radius 1?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The angle −2θ goes from 0 to −4π. Twice round, to the right. That is why opposite directions always agree.

(b) A step h = $$e^{i\theta}$$ becomes $$A\,e^{i\theta}+B\,e^{-i\theta}$$. Let α and β be the angles of A and B. The two arrows have fixed lengths, so their sum is longest when they point in the same direction: α + θ = β − θ, so θ = (β − α)/2, and the length is $$\lvert A\rvert$$ + $$\lvert B\rvert$$. It is shortest when they point against each other: α + θ = β − θ + π, so θ is greater by a quarter turn, and the length is the difference. These two directions are at a right angle. And their images: from the first to the second θ grows by 90°, so $$Ae^{i\theta}$$ turns to the left by 90°, which is the direction of the longer arrow if $$\lvert A\rvert$$ is the greater one, and in the other case $$Be^{-i\theta}$$ decides and turns to the right. In both cases the images are at a right angle. (This is the singular value decomposition of lesson 12.15, for two by two.)

(c) The area of an ellipse is π times the product of the half-axes, and a circle has π. ($$\lvert A\rvert$$ + $$\lvert B\rvert$$)($$\lvert A\rvert$$ − $$\lvert B\rvert$$) = $$\lvert A\rvert^2$$ − $$\lvert B\rvert^2$$, with a minus sign for a mirrored one. In parts, with a = $$u_x+iv_x$$ and b = $$u_y+iv_y$$:

$$\begin{aligned} \lvert a\mp ib\rvert^2 = {} & \lvert a\rvert^2+\lvert b\rvert^2 \\[4pt] & \pm2\,(u_xv_y-v_xu_y) \end{aligned}$$

So the difference of the two, divided by 4, is $$u_xv_y-u_yv_x$$.

(d) A = $$\tfrac{3-i(1+2i)}{2} = \tfrac{5-i}{2}$$ and B = $$\tfrac{3+i(1+2i)}{2} = \tfrac{1+i}{2}$$. $$\lvert A\rvert$$ = 2.55 and $$\lvert B\rvert$$ = 0.707. The half-axes are 3.26 and 1.84.

**Check.** 3.257 · 1.842 = 6.0, and the determinant is 3 · 2 − 1 · 0 = 6 ✓.

**Answer:** (a) Twice, to the right. (b) They stand at a right angle before and after. (c) $$\lvert A\rvert^2-\lvert B\rvert^2 = u_xv_y-u_yv_x$$. (d) 6.51 long and 3.68 wide.

</details>

**12.** *What a slope forbids.* Let f have a slope at each place of a region that consists of one piece.

- (a) All values of f are real. Show that f is constant.
- (b) All values of f lie on the unit circle, $$\lvert f\rvert$$ = 1. Show that f is constant.
- (c) f and $$\bar f$$ both have a slope everywhere. Show that f is constant.
- (d) Is there an f with the real part u = x² + y²? Is there one with u = xy?
- (e) Say in one sentence why no temperature, no loudness and no height of a mountain can be holomorphic, and how they can come in all the same.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) v = 0, so $$v_x = v_y = 0$$, so $$u_y = u_x = 0$$. In a picture: the east arrow lies on the real line. The north arrow is the same arrow turned by a right angle, and it must lie on the real line too. Only the arrow 0 can do that. A function whose slope is 0 everywhere does not change along any path, and in one piece every two places are joined by a path.

(b) The same picture, with the circle in place of the line. When z moves, f moves along the circle, so for a tiny step f moves along the tangent. The east arrow and the north arrow both lie on this tangent, and they are at a right angle. So both are 0.

(c) Then f + $$\bar f$$ = 2u has a slope and is real, so by (a) it is constant. In the same way (f − $$\bar f$$)/i = 2v is constant.

(d) *u = x² + y².* We need $$v_y = u_x = 2x$$, so v = 2xy + g(x) with some function g. And we need $$v_x = -u_y = -2y$$. But $$v_x = 2y+g'(x)$$, so g′(x) = −4y, and that cannot be, because g′ does not know y. There is none. *u = xy.* $$v_y = y$$, so v = y²/2 + g(x), and $$v_x = g'(x) = -x$$, so g = −x²/2. So f = xy + i(y² − x²)/2, and that is −iz²/2.

(e) They have real values, and a real value cannot be turned. But they can be the *real part* of a holomorphic function, if they are lucky. Which ones are lucky is the subject of the next lesson.

**Check.** (d): z² = x² − y² + 2xyi. Times −i/2 this is xy − i(x² − y²)/2 ✓.

**Answer:** (a), (b), (c) East and north arrow must lie on one line and be at a right angle, so both are 0. (d) x² + y²: no. xy: yes, −iz²/2. (e) See above.

</details>

**13.** *Ask all round.* To find a slope one may ask in more than one direction and take the mean of the answers. Take N steps of the length r, evenly all round:

$$h_k = r\,\omega^k, \qquad \omega = e^{2\pi i/N}$$

$$M = \frac1N\sum_{k=0}^{N-1}\frac{f(z+h_k)}{h_k}$$

- (a) Why is f(z) not subtracted here?
- (b) Take f(z) = eᶻ, z = 0, N = 4 and r = 1. Calculate M by hand. What should it be?
- (c) Put the series $$f(z+h) = c_0+c_1h+c_2h^2+\dots$$ into M. Which terms survive?
- (d) So how large is the error for eᶻ with N = 4, and with N = 8? How far must one go with an ordinary step to get the same?
- (e) Let N grow without end. What does M become, and what is so strange about it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) It is subtracted, only one does not see it. The sum of all $$1/h_k$$ is 0, because these are N arrows evenly all round. So the same number f(z) in each term adds up to nothing.

(b) The steps are 1, i, −1 and −i.

$$M = \tfrac14\left(e-ie^{i}-e^{-1}+ie^{-i}\right)$$

Here e − 1/e = 2.3504, and $$-i(e^i-e^{-i}) = -i\cdot2i\sin1 = 1.6829$$. So M = 4.0333/4 = 1.00833. It should be 1. *Steps as long as 1, and the miss is less than one per cent.*

(c) The term $$c_mh^m$$ gives $$c_mr^{m-1}$$ times the mean of $$\omega^{k(m-1)}$$. This mean is 1 if m − 1 is a multiple of N, and 0 otherwise (lesson 17.8). So

$$M = c_1+c_{N+1}r^N+c_{2N+1}r^{2N}+\dots$$

(d) For eᶻ the coefficient $$c_m$$ is 1/m!. With N = 4 and r = 1 the error is 1/5! = 0.0083 ✓. With N = 8 it is 1/9! = 0.0000028. An ordinary step h to the east has an error of about h/2, so one would need h = 0.0000056. On a pocket calculator with eight digits $$e^h$$ is then 1.0000056, and after the subtraction only two digits are left. Here nothing of the kind happens, because the values that are compared differ much.

(e) All terms but the first go away, if r is not so large that the series fails. M becomes the mean of f(z + h)/h over a whole circle, and it is *exactly* the slope, however large the circle is. *The slope in the middle can be read off on a rim far away.* A slope was meant to be something that happens in the smallest neighbourhood. For a holomorphic function the rim knows it. This is one of the most important formulas of the whole stage. A later lesson proves it and gives it its name.

**Check.** The next term of (b): 1/9! = 0.0000028, and M calculated with more digits is 1.0083361 = 1 + 0.0083333 + 0.0000028 ✓.

**Answer:** (a) The arrows $$1/h_k$$ add up to 0. (b) 1.0083 instead of 1. (c) $$c_1$$, $$c_{N+1}r^N$$, $$c_{2N+1}r^{2N}$$ and so on. (d) 0.0083 and 0.0000028. (e) The mean over the circle, and it is exactly the slope.

</details>

## In a paper

Chiheb Trabelsi, Olexa Bilaniuk, Ying Zhang, Dmitriy Serdyuk, Sandeep Subramanian, João Felipe Santos, Soroush Mehri, Negar Rostamzadeh, Yoshua Bengio and Christopher J. Pal, "Deep Complex Networks", International Conference on Learning Representations, 2018, arXiv 1705.09792.

**The task.** A neural network consists of layers. In each layer a list of numbers is multiplied by a table, and then every number goes through a *bend*, a function that is not a straight line. Without the bend, many layers would do no more than one. The usual bend is called ReLU: negative numbers become 0, the others stay. Sound, radio and the pictures of a scanner come as *complex* numbers, with a strength and an angle. So the authors build a network that calculates with complex numbers from the first layer to the last. The multiplication is clear. But what is the bend? A complex number is not negative or positive.

**The idea.** They try three.

| name | what it does to an arrow z |
| --- | --- |
| modReLU | makes it shorter by a fixed length; what is too short becomes 0 |
| CReLU | cuts off each part alone: a negative real part becomes 0, a negative imaginary part becomes 0 |
| zReLU | keeps it if it points into the first quarter of the plane, else 0 |

A network learns by going downhill. For this it needs to know what each bend does to a small change. That is the question of this lesson, and the paper asks it in so many words: which of the three satisfies the Cauchy-Riemann equations, and where?

**Count along.** Why should anybody care? Going downhill, a program has to carry back what a small change does. For a map with two parts these are the four numbers $$u_x, v_x, u_y, v_y$$. If the map has a slope, the last two follow from the first two. The paper says of holomorphic functions: "So, instead of computing and backpropagating 4 different gradients, only 2 are required." You know why. The north arrow is the east arrow, turned to the left.

**Work it.** Take the three bends one after the other. Ask to the east and to the north, and then for A and B.

*CReLU.* It is ReLU(x) + i ReLU(y). In the first quarter nothing happens: A = 1, B = 0. In the third everything is 0: A = B = 0. In the second quarter x is negative and y is positive, so the result is iy. East arrow 0, north arrow i:

$$A = \frac{0-i\cdot i}{2} = \tfrac12, \qquad B = \frac{0+i\cdot i}{2} = -\tfrac12$$

Honest part and mirror part are equally large. The plane is pressed flat there, on the imaginary axis. In the fourth quarter it is the same with the real axis. So CReLU has a slope in the first and in the third quarter. This is what the paper says: the equations hold "when both the real and imaginary parts are at the same time either strictly positive or strictly negative".

*zReLU.* In the first quarter A = 1, everywhere else 0. On the border it tears: just above the positive real axis z stays, just below it becomes 0. So it has no slope there.

*modReLU.* The number b is negative, and an arrow of the length r becomes r + b = r − $$\lvert b\rvert$$ long. If r is smaller than $$\lvert b\rvert$$, it becomes 0. Take a place outside of this *dead zone*. Do not write formulas for u and v. Ask in the two directions that fit the function.

- *Outwards,* by p. The arrow gets longer by p, and so does the result. The answer is 1.
- *Across,* by q. The arrow turns by the angle q/r. The result turns by the same angle, but it is only r + b long, so its tip moves by (r + b)q/r. The answer is 1 + b/r.

The two answers differ, except for b = 0. *So there is no slope, not at one single place outside the dead zone.* With b = −1 and r = 2 it keeps a step outwards as it is, and halves a step across.

{% include figure.html name="dc-bends" caption="Where the three bends have a slope. Shaded: a slope of 1. White: everything becomes 0, a slope of 0. Dotted: no slope. From left to right: CReLU, zReLU, modReLU." %}

**What came out.** A test with small photos in ten or in a hundred classes. The numbers are errors in per cent, for the best of three network shapes (Table 1 of the paper). The lowest row is an ordinary network with real numbers, which has equally many numbers to learn.

| bend | 10 classes | 100 classes |
| --- | --- | --- |
| zReLU | 9.5 | not tried |
| modReLU | 22.5 | 48.1 |
| CReLU | 5.6 | 26.4 |
| real, ReLU | 5.4 | 27.2 |

So CReLU wins clearly among the complex ones, and is as good as the real network. On the transcription of music and the prediction of speech, where the numbers come with an angle by nature, the deep complex networks were better than the real ones.

Now set the two results side by side. zReLU has a slope nearly everywhere. CReLU has none in half of the plane. *The better behaved function is the worse one.* But do not turn this into a rule: modReLU has no slope anywhere outside its dead zone, and it is the worst of all. The slope simply does not decide the order. A slope makes the calculation shorter. It does not make the function useful. The authors knew this from the literature: it is "unnecessarily restrictive to limit oneself only to holomorphic activation functions". It is enough to know A *and* B.

**Read closely.** Three things.

1. *One place is missing.* The paper says that zReLU satisfies the equations "everywhere except for the set of points" on the positive real and the positive imaginary axis, {Re z > 0, Im z = 0} and {Re z = 0, Im z > 0}. Try z = 0, which is in neither of the two sets. To the north-east zReLU leaves the step as it is, the answer is 1. To the west it gives 0, the answer is 0. There is no slope at 0. The set should contain the corner. *When somebody writes "everywhere except", try the corners.*
2. *The sign of a length.* "As $$\lvert z\rvert$$ is always positive, a bias b is introduced in order to create a 'dead zone' of radius b around the origin 0". The size of 0 is not positive, and a radius b would need a positive b. With a positive b there is no dead zone at all, for $$\lvert z\rvert$$ + b is then never negative. The caption of a figure in the appendix has it right: b < 0, and the radius is $$\lvert b\rvert$$.
3. *One sign, two meanings.* In the appendix stands (13), for a real quantity L that is to be made small: $$\nabla_L(z) = \tfrac{\partial L}{\partial z} = \tfrac{\partial L}{\partial x}+i\,\tfrac{\partial L}{\partial y}$$. This is an east value plus i times a north value, in our words 2B. It is the arrow that points uphill, and for going downhill it is the right one. But in many books $$\tfrac{\partial L}{\partial z}$$ means A, and for a real L this is the mirror image of B. Whoever takes the formula from one text and the meaning from another walks in a mirrored direction, like Nel in the van.

**Four things for a reader.**

- When you meet "holomorphic" in a text about calculating, ask what it is needed for. Often it saves work, and often one can do without.
- For a function that is described by length and angle, ask outwards and across, not to the east and to the north. For a slope both answers must be the same number, whatever pair of directions at a right angle you take.
- Before you use a derivative with respect to a complex number, look up which of the two the authors mean. Test their formula with $$L = \lvert z\rvert^2$$ at z = i. Uphill is the direction of i.
- "Everywhere except on a line" is easily said. Look at the end of the line.

## In code

Optional. Nothing later depends on it.

The function `parts` asks to the east and to the north and splits the answers into the honest part and the mirror part. It works for every smooth map, also for one of which you have nothing but a program.

```python
"""How a map treats a short step: the honest part A, the mirror part B."""
import cmath


def parts(f, z, step=1e-5):
    """Ask to the east and to the north. Then split the two answers."""
    a = (f(z + step) - f(z - step)) / (2 * step)
    b = (f(z + 1j * step) - f(z - 1j * step)) / (2 * step)
    return (a - 1j * b) / 2, (a + 1j * b) / 2


def newton(f, slope, z, rounds):
    """Walk in the plane: each step is an arrow, -f / slope."""
    way = [z]
    for _ in range(rounds):
        z = z - f(z) / slope(z)
        way.append(z)
    return way


def show(z, digits=3):
    x, y = round(z.real, digits) + 0.0, round(z.imag, digits) + 0.0
    return f"{x:.{digits}f}{y:+.{digits}f}i"


if __name__ == "__main__":
    maps = {
        "z squared": lambda z: z * z,
        "1 / z": lambda z: 1 / z,
        "z + e^-z": lambda z: z + cmath.exp(-z),
        "mirror": lambda z: z.conjugate(),
        "size squared": lambda z: abs(z) ** 2 + 0j,
        "twirl": lambda z: z * cmath.exp(1j * abs(z)),
    }
    print(f"{'at 1 + 2i':14}{'honest part A':>18}{'mirror part B':>18}")
    for name, f in maps.items():
        A, B = parts(f, 1 + 2j)
        verdict = "slope" if abs(B) < 1e-6 else "no slope"
        print(f"{name:14}{show(A):>18}{show(B):>18}   {verdict}")

    print("Tam's boat, from i:")
    boat = maps["z + e^-z"]
    for z in newton(boat, lambda z: 1 - cmath.exp(-z), 1j, 4):
        print(f"  {show(z, 6):>22}   what is left: {abs(boat(z)):.0e}")
```

It prints:

```text
at 1 + 2i          honest part A     mirror part B
z squared           2.000+4.000i      0.000+0.000i   slope
1 / z               0.120+0.160i      0.000+0.000i   slope
z + e^-z            1.153+0.335i      0.000+0.000i   slope
mirror              0.000+0.000i      1.000+0.000i   no slope
size squared        1.000-2.000i      1.000+2.000i   no slope
twirl              -1.497+0.097i      1.080-0.290i   no slope
Tam's boat, from i:
      0.000000+1.000000i   what is left: 6e-01
     -0.415244+1.415244i   what is left: 2e-01
     -0.323311+1.341595i   what is left: 1e-02
     -0.318148+1.337249i   what is left: 3e-05
     -0.318132+1.337236i   what is left: 3e-10
```

For $$\lvert z\rvert^2$$ the honest part is the mirror number 1 − 2i, and the mirror part is z itself, as in Step 5. And look at the last column of the boat. From the third round on the misses go down from 0.01 to 0.00003 and to 0.0000000003. In the plane, too, Newton's method doubles the number of right digits in each round.

**Your turn.** Write a function `solve(f, z)` that does Newton's method for maps which have a mirror part as well, and use it for the farm in Problem 10. From $$Ah+B\bar h = -F$$ and its mirror image $$\bar A\bar h+\bar Bh = -\bar F$$ one gets

$$h = \frac{B\bar F-\bar AF}{\lvert A\rvert^2-\lvert B\rvert^2}$$

Let the power grow until there is no solution any more.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def solve(f, z, rounds=60):
    """Newton for maps with a mirror part: A h + B (mirror of h) = -f."""
    for _ in range(rounds):
        F = f(z)
        if abs(F) < 1e-6:
            return z
        A, B = parts(f, z)
        fold = abs(A) ** 2 - abs(B) ** 2
        z += (B * F.conjugate() - A.conjugate() * F) / fold
    return None


cable = 0.5 + 0.2j
for watts in (0, 7400, 11000, 14800, 22000, 25400, 25500):
    def rest(u):
        return u * (230 - u.conjugate()) - watts * cable.conjugate()

    u = solve(rest, 230 + 0j)
    if u is None:
        print(f"{watts:6d} watts: no solution found")
    else:
        lost = abs(230 - u)
        print(f"{watts:6d} watts: {abs(u):6.1f} volts at the farm,",
              f"{lost:5.1f} lost in the cable")
```

It prints:

```text
     0 watts:  230.0 volts at the farm,   0.0 lost in the cable
  7400 watts:  212.5 volts at the farm,  18.8 lost in the cable
 11000 watts:  202.6 volts at the farm,  29.2 lost in the cable
 14800 watts:  190.7 volts at the farm,  41.8 lost in the cable
 22000 watts:  159.3 volts at the farm,  74.4 lost in the cable
 25400 watts:  123.1 volts at the farm, 111.1 lost in the cable
 25500 watts: no solution found
```

At 25,400 watts the farm still has 123 volts, and 111 are lost on the way. A hundred watts more, and there is no solution. The program does not say "impossible". It says "not found", and that is all it can know. That there is none follows from Problem 10: beyond the fold both sides of the equation cannot meet.

</details>
