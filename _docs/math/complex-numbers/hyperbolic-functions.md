---
title: "Hyperbolic Functions"
description: "A string of lights is only one metre longer than the gap between two houses, and it hangs down almost three metres. The curve it makes is the hyperbolic cosine, half the sum of a growing and a decaying exponential. This lesson builds cosh, sinh and tanh from e to the x, finds their identities with one line of algebra, and shows that they are the old sine and cosine of an imaginary angle. With them you cut the string to the right length, keep a pan handle cool, see why power lines touch trees on hot days, time a falling shuttlecock, and measure distances in the curved space of a machine learning paper."
level: Intermediate
time: 150 min
math: true
prereqs:
  - /math/complex-numbers/trigonometry-from-exponentials/
  - /math/exponentials-and-logarithms/exponential-and-logarithmic-equations/
  - /math/trigonometry/vectors-in-the-plane/
next:
  - /math/complex-numbers/rotating-arrows/
---

## The problem

A street party needs lights. Two houses stand 20 metres apart, and there is a hook on each, 6.5 metres above the street. Somebody has bought a string of lights that is 21 metres long. "Perfect," he says. "One metre to spare."

A lorry that is 4 metres high wants to pass. The lowest lamp must stay above its roof.

One metre longer than the gap sounds harmless. A quick estimate says otherwise. If the string were pulled down in the middle to a sharp corner, each half would be the long side of a right triangle, 10.5 metres long and 10 metres wide. The corner would hang $$\sqrt{10.5^2 - 10^2} = 3.2$$ metres below the hooks.

But a string does not hang in a corner. It hangs in a curve, and the curve is less deep. How much less? With 3.2 metres the lorry hits the lights. With 2.4 metres it passes.

{% include figure.html name="hyp-string" caption="The street. The dashed corner is the quick estimate. The solid curve is how the string really hangs." %}

**What kind of curve is this, how far down does it go, and how long may the string be if the lorry is to pass?**

## Building the idea

### Step 1: What the string has to obey

Start at the lowest point and follow the string to one side, s metres along it. Think of this piece alone. Three forces act on it.

- At the lowest point the other half pulls. The string is level there, so this pull is horizontal. Call it H.
- At the upper end the next piece pulls along the string, with the force T.
- Its own weight pulls down. If one metre of string weighs w, the piece weighs ws.

The piece does not move, so the forces balance (lesson 6.12). The horizontal part of T is H, and the vertical part of T is ws. The string points in the direction of T. So its steepness, up divided by across, is

$$\text{steepness} = \frac{ws}{H} = \frac sa \qquad\text{with}\qquad a = \frac Hw$$

The number a is a length. It is large if the string is pulled tight.

**The steepness of the string is proportional to its own length, counted from the lowest point.** That is the riddle. A parabola does not solve it. Its steepness is proportional to the distance across, not to the length along the curve. We need another curve, and it is hidden in the exponential function.

### Step 2: Split the exponential in two

In lesson 7.7 the turning arrow $$e^{i\theta}$$ was split into two parts by adding and subtracting its mirror image. Do the same with the ordinary $$e^x$$. Its mirror image is $$e^{-x}$$:

$$e^x = \frac{e^x + e^{-x}}{2} + \frac{e^x - e^{-x}}{2}$$

This is true for every x, because $$e^{-x}$$ cancels. The two parts have names, the **hyperbolic cosine** and the **hyperbolic sine**:

$$\cosh x = \frac{e^x + e^{-x}}{2}, \qquad \sinh x = \frac{e^x - e^{-x}}{2}$$

Compare them with the formulas of lesson 7.7. They are the same, without the i.

{% include figure.html name="hyp-split" caption="cosh x is a valley with its lowest point at height 1. sinh x runs through zero. Far to the right both come close to half of e to the x." %}

| x | 0 | 0.5 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- | --- |
| cosh x | 1 | 1.1276 | 1.5431 | 3.7622 | 10.0677 |
| sinh x | 0 | 0.5211 | 1.1752 | 3.6269 | 10.0179 |

Three things can be read from the definitions without a calculator.

- **Mirror images.** If x becomes −x, the two exponentials change places. So cosh(−x) = cosh x, and sinh(−x) = −sinh x. The cosine and the sine behave in the same way.
- **Large x.** $$e^{-x}$$ is nearly zero. Both functions are close to $$\tfrac12e^x$$.
- **Small x.** Use the layers $$1 + x + \tfrac{x^2}{2} + \tfrac{x^3}{6} + \dots$$ of $$e^x$$ (lesson 7.5). In $$e^{-x}$$ the layers with odd powers change their sign. So cosh keeps the even layers and sinh the odd ones:

$$\cosh x \approx 1 + \frac{x^2}{2}, \qquad \sinh x \approx x + \frac{x^3}{6}$$

You have met cosh before. In lesson 4.5 a cable had the height $$5\left(e^{x/10} + e^{-x/10}\right)$$. That is $$10\cosh\tfrac{x}{10}$$.

### Step 3: One identity

Add the two functions and you get $$e^x$$. Subtract them and you get $$e^{-x}$$. Multiply the two results:

$$(\cosh x + \sinh x)(\cosh x - \sinh x) = e^x \cdot e^{-x} = 1$$

The left side is a difference of two squares:

$$\cosh^2 x - \sinh^2 x = 1$$

It looks like $$\cos^2 x + \sin^2 x = 1$$, with a minus. And as there, it has a picture. The point $$(\cos t, \sin t)$$ runs along the circle $$x^2 + y^2 = 1$$. The point $$(\cosh t, \sinh t)$$ runs along the curve $$x^2 - y^2 = 1$$. By lesson 5.12 that is a hyperbola. This is where the name comes from.

{% include figure.html name="hyp-circle" caption="Left: cos t and sin t are the coordinates of a point on the circle. Right: cosh t and sinh t are the coordinates of a point on the hyperbola, here for t = 1." %}

There is one difference to remember. A point on the circle comes back after a full turn. A point on the hyperbola never comes back. The hyperbolic functions do not repeat.

### Step 4: The function that levels off

The **hyperbolic tangent** is the quotient, as you would expect:

$$\tanh x = \frac{\sinh x}{\cosh x} = \frac{e^x - e^{-x}}{e^x + e^{-x}}$$

For small x it is close to x. For large x the numerator and the denominator are nearly equal, and tanh x approaches 1. To the left it approaches −1. It never reaches either.

{% include figure.html name="hyp-tanh" caption="tanh x starts like the line y = x and levels off at 1. At x = 1 it has reached 0.76, at x = 2 already 0.96." %}

So tanh describes many things that start evenly and then run into a limit (not all of them: other curves look alike, for example $$1 - e^{-x}$$ for x > 0): the speed of a falling body in air, the speed of water waves as the water gets deeper, the output of an amplifier that cannot give more than so many volts, or the answer of one unit in a neural network.

### Step 5: Each one is the growth of the other

Go a small step h to the right. For a small h, $$e^h \approx 1 + h$$ (lesson 4.2). So $$e^x$$ grows by $$he^x$$, and $$e^{-x}$$ shrinks by $$he^{-x}$$:

$$\begin{aligned} \cosh(x + h) &\approx \frac{e^x + e^{-x}}{2} + h\,\frac{e^x - e^{-x}}{2} \\[4pt] &= \cosh x + h\sinh x \end{aligned}$$

In the same way

$$\sinh(x + h) \approx \sinh x + h\cosh x$$

In words: **the steepness of cosh is sinh, and the steepness of sinh is cosh.**

Now look at a small link of the curve y = cosh x. It goes h across and $$h\sinh x$$ up. How long is it? By Pythagoras and the identity of Step 3:

$$\sqrt{h^2 + h^2\sinh^2 x} = h\sqrt{1 + \sinh^2 x} = h\cosh x$$

{% include figure.html name="hyp-link" caption="One small link of the curve y = cosh x. It is h wide and h sinh x high, so it is h cosh x long." %}

But $$h\cosh x$$ is exactly the amount by which sinh grows in this step. At x = 0 both the length and sinh are 0, and they grow by the same amounts. So **sinh x is the length of the curve**, counted from the lowest point.

The riddle is solved. The steepness is sinh x, and the length is sinh x. They are equal. This is the string of Step 1 with a = 1. And no other curve will do. The length so far fixes the steepness, the steepness fixes the next small link, and the link fixes the new length. Whoever starts level at the lowest point is led along one curve only.

For any other a, enlarge the picture by the factor a. Steepness does not change when a picture is enlarged. Lengths are multiplied by a. So the hanging string is

$$\begin{aligned} &y = a\cosh\frac xa, \\[4pt] &\text{length from the lowest point} = a\sinh\frac xa \end{aligned}$$

Here y is not counted from the street but from a level that is a below the lowest point. The curve is called a **catenary**, from the Latin word for chain.

### Step 6: Back to the street

Each half of the string is 10 metres wide and 10.5 metres long. So

$$a\sinh\frac{10}{a} = 10.5$$

The unknown a stands inside and outside. No algebra gets it out. Write u for $$\tfrac{10}{a}$$ and divide by 10:

$$\frac{\sinh u}{u} = 1.05$$

For a first guess use $$\sinh u \approx u + \tfrac{u^3}{6}$$. Then $$1 + \tfrac{u^2}{6} = 1.05$$, so $$u = \sqrt{0.3} = 0.548$$. Improve it with a table:

| u | 0.540 | 0.543 | 0.544 | 0.548 |
| --- | --- | --- | --- | --- |
| sinh u / u | 1.0493 | 1.0499 | 1.0501 | 1.0508 |

So u = 0.5437 and $$a = \tfrac{10}{0.5437} = 18.39$$ metres. The string hangs down by

$$\begin{aligned} a\cosh u - a &= 18.39 \cdot (\cosh 0.5437 - 1) \\[4pt] &= 18.39 \cdot 0.1515 \\[4pt] &= 2.79 \text{ metres} \end{aligned}$$

The lowest lamp is 3.71 metres above the street. The lorry hits it.

How long may the string be? The lowest lamp should be at 4.5 metres, so the string may hang down by 2 metres. Now $$a(\cosh u - 1) = 2$$ with $$a = \tfrac{10}{u}$$. The same kind of table gives u = 0.3948 and a = 25.33. The length is $$2 \cdot 25.33 \cdot \sinh 0.3948 = 20.52$$ metres. So not one metre to spare, but 52 centimetres.

| length of the string | 20.1 m | 20.5 m | 21 m | 22 m |
| --- | --- | --- | --- | --- |
| hangs down by | 0.87 m | 1.95 m | 2.79 m | 4.01 m |

Look at the first column. **Ten centimetres** of extra string make it hang down by 87. The small-x formulas say why. The extra length is about $$20 \cdot \tfrac{u^2}{6}$$, and the depth is about $$a \cdot \tfrac{u^2}{2} = 5u$$. So the depth grows like the **square root** of the extra length, and a square root is steep at the beginning. Whoever hangs up a string, a clothes line or a power cable has to deal with this.

### Step 7: Sums of arguments

All other identities come from the exponentials in a few lines, by the method of lesson 7.7. Write C and S for cosh x and sinh x, and c and s for cosh y and sinh y. Then

$$\begin{aligned} e^{x+y} &= (C + S)(c + s) = Cc + Cs + Sc + Ss \\[4pt] e^{-x-y} &= (C - S)(c - s) = Cc - Cs - Sc + Ss \end{aligned}$$

Half the sum of the two lines, and half their difference:

$$\begin{aligned} \cosh(x + y) &= \cosh x\cosh y + \sinh x\sinh y \\[4pt] \sinh(x + y) &= \sinh x\cosh y + \cosh x\sinh y \end{aligned}$$

Put them beside the old formulas:

| with the circle | with the hyperbola |
| --- | --- |
| cos² x + sin² x = 1 | cosh² x − sinh² x = 1 |
| cos(x + y) = cos x cos y − sin x sin y | cosh(x + y) = cosh x cosh y + sinh x sinh y |
| sin(x + y) = sin x cos y + cos x sin y | sinh(x + y) = sinh x cosh y + cosh x sinh y |
| cos 2x = 1 − 2 sin² x | cosh 2x = 1 + 2 sinh² x |

They are the same formulas, except for some signs. The sign changes in every place where **two sines are multiplied**, and nowhere else. That cannot be an accident.

### Step 8: An imaginary angle

Put an imaginary number into the cosine. Lesson 7.7 defined it by exponentials, so there is nothing to stop you. With θ = ix, the exponent iθ becomes $$i \cdot ix = -x$$:

$$\cos(ix) = \frac{e^{-x} + e^{x}}{2} = \cosh x$$

And the sine:

$$\sin(ix) = \frac{e^{-x} - e^{x}}{2i} = \frac{-\sinh x}{i} = i\sinh x$$

**The hyperbolic functions are the cosine and the sine of an imaginary angle.** They are not new functions. They are the old ones, seen in another direction of the complex plane.

{% include figure.html name="hyp-axis" caption="The same function cos z along the two axes of the complex plane. Along the real axis it swings. Along the imaginary axis it is cosh and grows without limit." %}

This explains the signs. Every sine brings a factor i. Two sines bring $$i^2 = -1$$, and the sign changes. One sine brings one i, which stands on both sides and cancels. So you never have to learn a second list of formulas. Take the one you know, and change the sign wherever two sines meet.

It works the other way too: $$\cosh(i\theta) = \cos\theta$$. Growth and swinging are two faces of one function. Which face you see depends on whether the exponent is real or imaginary. Lesson 7.9 uses exactly this.

### Step 9: The way back

If sinh x = y is given, what is x? Write w for $$e^x$$. Then $$\tfrac12\left(w - \tfrac1w\right) = y$$, and multiplying by 2w gives the quadratic $$w^2 - 2yw - 1 = 0$$. Its solutions are $$w = y \pm \sqrt{y^2 + 1}$$. An exponential is positive, so only the plus counts:

$$\text{arsinh}\,y = \ln\left(y + \sqrt{y^2 + 1}\right)$$

For cosh x = y the same steps give two solutions, x and −x, because the valley has two sides. The function on your calculator returns the positive one. For tanh only one logarithm is needed:

$$\begin{aligned} \text{arcosh}\,y &= \ln\left(y + \sqrt{y^2 - 1}\right) & &(y \geq 1) \\[4pt] \text{artanh}\,y &= \frac12\ln\frac{1 + y}{1 - y} & &(-1 < y < 1) \end{aligned}$$

The conditions make sense. cosh is never below 1, and tanh never leaves the strip between −1 and 1. On some calculators the keys are called sinh⁻¹, cosh⁻¹ and tanh⁻¹.

## Where the formula comes from

**Why the split of $$e^x$$ is the only one.** Suppose $$e^x = E(x) + O(x)$$, where E does not change if x becomes −x, and O changes its sign. Put in −x:

$$\begin{aligned} e^{x} &= E(x) + O(x) \\[4pt] e^{-x} &= E(x) - O(x) \end{aligned}$$

Half the sum of the lines is E, and half the difference is O. So there is no choice: E is cosh and O is sinh. The same two lines split **every** function into a part that is its own mirror image and a part that is not. You will use this whenever a problem looks the same from both sides.

**How good is "about equal" in Step 5?** The rule $$e^h \approx 1 + h$$ has an error of about $$\tfrac{h^2}{2}$$. Go from 0 to x in n steps of the size $$h = \tfrac xn$$. Each step makes an error of the order $$h^2$$, and there are n of them. The total is of the order $$n h^2 = xh$$. With 10 times as many steps it is 10 times smaller. So in the limit of very many, very small links the length of the curve is **exactly** sinh x. Stage 9 turns this into a rule: the derivative of cosh is sinh, and the derivative of sinh is cosh. (For the cosine and the sine, one of the two has a minus. Here there is none.)

**The string, in one chain of reasons.** Balance of forces: steepness = length / a. Small steps: the curve $$y = a\cosh\tfrac xa$$ has the steepness $$\sinh\tfrac xa$$ and the length $$a\sinh\tfrac xa$$. The two agree at every point. The identity $$1 + \sinh^2 = \cosh^2$$ is what makes it work, because it takes the root in the length of a link.

**A shortcut without tables.** Let S be half the length of the string and f its depth. At the hook, $$y = a + f$$. By Step 3, multiplied by $$a^2$$, height and length on the curve always satisfy $$y^2 - s^2 = a^2$$. So

$$\begin{aligned} &(a + f)^2 = a^2 + S^2, \\[4pt] &\text{which gives}\quad a = \frac{S^2 - f^2}{2f} \end{aligned}$$

If you can measure the length and the depth, you get a with one division, and then the width of the gap: $$2a\,\text{arsinh}\tfrac Sa$$.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Half of $$e^x$$ plus its mirror image is cosh. Half of $$e^x$$ minus its mirror image is sinh. Their sum is $$e^x$$, their difference is $$e^{-x}$$, and the product of the two is 1. That is the main identity. For every other identity take the one with sines and cosines and change the sign wherever two sines are multiplied, because $$\sin(ix) = i\sinh x$$ and $$i^2 = -1$$. If you are not sure, put in x = 0 and one large x, where both functions are $$\tfrac12e^x$$.
</div>

## Worked by hand

### Example 1: The hot end of a pan handle

An iron pan stands on the stove at 180 °C. The kitchen has 20 °C. The handle is a plain iron rod, 20 cm long. A cook wants to know how hot the end is.

Heat creeps along the rod and leaves it into the air on the way. For a thin rod the temperature **above the room** has always the form

$$T(x) = A\,e^{mx} + B\,e^{-mx}$$

where x is a distance along the rod, in metres. (Stage 15 shows why.) The number m says how quickly the heat gets lost. For this iron rod m = 6 per metre. For a rod of the same size made of stainless steel, m = 11.

**Asked.** The temperature at the end. And how long must a handle be so that the end has at most 45 °C?

**Plan.** There are two unknown numbers, A and B, so two conditions are needed. One is known: at the pan T = 160. For the other, think about the end. The tip is so small that hardly any heat leaves there. Heat moves along a rod only where one side is hotter than the other: the steeper the temperature falls, the more heat flows. Where no heat flows, nothing falls. So the temperature must be **level** at the end, neither rising nor falling. Measure x from the end. Then the curve has to be a valley with its lowest point at x = 0, and that is a cosh.

**Work.** Write the sum of exponentials as a sum of cosh and sinh. Only the cosh part is level at x = 0. The sinh part is steep there. So sinh is out:

$$T(x) = C\cosh mx$$

At the pan, x = 0.20 and mx = 1.2:

$$C\cosh 1.2 = 160, \qquad C = \frac{160}{1.8107} = 88.4$$

At the end cosh 0 = 1, so T = 88.4. The end of the iron handle has $$20 + 88 = 108$$ °C. For stainless steel mx = 2.2, and $$C = \tfrac{160}{4.5679} = 35.0$$. The end has 55 °C.

For the second question set C = 25, because 45 °C are 25 above the room:

$$\begin{aligned} \cosh mL &= \frac{160}{25} = 6.4 \\[4pt] mL &= \text{arcosh}\,6.4 \\[4pt] &= \ln\left(6.4 + \sqrt{6.4^2 - 1}\right) \\[4pt] &= 2.543 \end{aligned}$$

That is $$L = \tfrac{2.543}{6} = 0.42$$ m for iron and $$\tfrac{2.543}{11} = 0.23$$ m for steel. Now you know why iron pans come with a cloth, and why steel handles can be bare.

{% include figure.html name="hyp-handle" caption="The temperature along the handle, measured from its end. Solid: iron. Dashed: stainless steel. Both curves are level at the end." %}

**Close.** There is a second way to see that the end must be level. Imagine two pans with their handles joined end to end. Everything is the same from both sides, so the temperature is its own mirror image. And no heat crosses the middle, because it would not know in which direction to flow. So the middle behaves like the free end of a single handle. A function that is its own mirror image has only a cosh part.

A tempting shortcut is: "Heat dies out, so take only $$160\,e^{-mx}$$ from the pan on." For iron that gives $$160 \cdot e^{-1.2} = 48$$, so 68 °C at the end. The true value is 40 degrees higher. The heat that arrives at the end cannot go on, and it piles up. For a long rod, $$\tfrac{1}{\cosh mL} \approx 2e^{-mL}$$: exactly twice the shortcut.

### Example 2: The power line on a hot afternoon

Two pylons stand 300 metres apart. The cable is fixed to both at a height of 24 metres. On a cool morning its number is a = 1000 metres. Below the middle grow trees, 11.5 metres high.

**Asked.** How far does the cable hang down in the morning, and how long is it?

**Plan.** The half-width is 150 metres, so $$u = \tfrac{150}{1000} = 0.15$$. Depth and length follow from Step 5. Since u is small, use the layers for $$\cosh u - 1$$. A calculator would lose digits there.

**Work.**

$$\begin{aligned} \text{depth} &= 1000\,(\cosh 0.15 - 1) \\[4pt] &= 1000\left(\tfrac{0.15^2}{2} + \tfrac{0.15^4}{24}\right) = 11.27 \text{ m} \\[4pt] \text{length} &= 2 \cdot 1000\,\sinh 0.15 \\[4pt] &= 2000 \cdot 0.1505631 = 301.126 \text{ m} \end{aligned}$$

The lowest point is $$24 - 11.27 = 12.73$$ metres above the ground. That is more than a metre above the trees.

**Your move.** In the afternoon the sun and a strong current heat the cable by 50 degrees. For each degree it becomes longer by 19 millionths of its length. How far does it hang down now? Do the trees still have room? Work it out. Then open.

<details class="check" markdown="1">
<summary>The rest of the example</summary>

The cable grows by $$301.126 \cdot 50 \cdot 0.000019 = 0.286$$ metres, about the length of a sheet of paper. The new length is 301.412 metres.

As in Step 6, $$\tfrac{\sinh u}{u} = \tfrac{301.412}{300} = 1.004707$$. For small u the left side is $$1 + \tfrac{u^2}{6} + \tfrac{u^4}{120}$$. Without the last term, $$u^2 = 6 \cdot 0.004707 = 0.02824$$. The last term is then 0.0000066, so take it off: $$u^2 = 6 \cdot 0.0047004 = 0.02820$$ and u = 0.16794.

$$\begin{aligned} &a = \frac{150}{0.16794} = 893.2, \\[4pt] &\text{depth} = 893.2\left(\tfrac{0.02820}{2} + \tfrac{0.02820^2}{24}\right) \\[4pt] &\quad = 12.62 \text{ m} \end{aligned}$$

The lowest point is now $$24 - 12.62 = 11.38$$ metres above the ground. The trees are 11.5 metres high.

**Close.** The cable became 29 centimetres longer and came down by 1.35 metres. That is the square root of Step 6 again: a flat cable turns a little extra length into a lot of depth.

The sum also checks. The small-x rule says that the extra length over the gap is $$300 \cdot \tfrac{u^2}{6} = 1.41$$ metres, and 301.412 − 300 = 1.412.

This is not a made-up danger. On an August afternoon in 2003, three large power lines in Ohio touched trees that had not been cut back. The lines switched themselves off, and others had to take over their current. Shortly after four o'clock some 50 million people in the United States and Canada were without power.

</details>

### Example 3: Off the usual path. The bridge that is not a cosh

A young engineer works on a suspension bridge with the measures of the Golden Gate Bridge. The towers are 1280 metres apart, and the main cable hangs down 143 metres between them. From the cable, vertical steel ropes go down to the road. She has to say how long each rope must be. "A hanging cable is a cosh," she remembers, and starts to calculate.

**Asked.** The height of the cable above its lowest point, at 160, 320 and 480 metres from the middle.

Try it for ten minutes before you open the rest.

<details class="check" markdown="1">
<summary>The rest of the example</summary>

**The wrong turn.** She looks for a with $$a\left(\cosh\tfrac{640}{a} - 1\right) = 143$$ and finds a = 1455.4. Then she fills in a table. At 320 metres from the middle, $$1455.4\,(\cosh 0.21987 - 1) = 35.32$$ metres. All numbers are calculated correctly.

**How to notice.** A formula is true under the conditions under which it was derived. So go back to Step 1 and ask: which weight was it? It was the weight of the string itself, w for each metre **of string**.

A suspension bridge carries a road, and the road is much heavier than the cables. Its weight is the same for each metre **of road**. Where the cable is steep, one metre of road hangs on more than one metre of cable. So the vertical force on a piece of cable is not proportional to its length but to the distance x that it covers.

**The way out.** Write down the balance again, with w for the weight of one metre of road:

$$\text{steepness} = \frac{wx}{H}$$

Now the steepness is proportional to x. That is the parabola which Step 1 had to reject. If $$y = cx^2$$, a small step h raises y by $$c(x + h)^2 - cx^2 \approx 2cx \cdot h$$, so the steepness is 2cx. The number c follows from the towers: $$143 = c \cdot 640^2$$, so c = 0.00034912.

| distance from the middle | 160 m | 320 m | 480 m |
| --- | --- | --- | --- |
| cosh | 8.80 | 35.32 | 79.87 |
| parabola | 8.94 | 35.75 | 80.44 |
| difference | 0.13 | 0.43 | 0.56 |

{% include figure.html name="hyp-bridge" caption="Two cables, two loads. Left: the string carries itself, and steep parts carry more weight for each metre across. Right: the road has the same weight for each metre across." %}

**Close.** Half a metre is little compared with 143. But her ropes would be up to half a metre too short, because the cosh lies below the true cable. A rope that is too short lifts the road at its place and carries the load of its neighbours as well.

Why are the two curves so close? For small x, $$\cosh x \approx 1 + \tfrac{x^2}{2}$$ is a parabola. For flat cables the difference hides in the next layer. That makes the mistake dangerous. A picture would not show it.

A real bridge lies between the two, because the cables have a weight too. The question to keep is not "is it a hanging cable?" but "**what** is hanging, and how is its weight spread out?"

</details>

## What people get wrong

1. **Taking over the plus.** $$\cosh^2 x + \sinh^2 x$$ is not 1. It is $$\cosh 2x$$. *How to notice:* cosh is never below 1, so its square plus something positive cannot be 1.

2. **Treating x as an angle in degrees.** In $$\cosh\tfrac{10}{18.39}$$ the number is a length divided by a length. It has no unit, and nothing has to be converted. *How to notice:* if you are about to write metres or degrees inside cosh, something is missing.

3. **Forgetting the other side of the valley.** $$\cosh x = 3$$ has two solutions, 1.763 and −1.763. *How to notice:* cosh has a mirror. sinh and tanh have none, so there one solution is all.

4. **Reading the depth from cosh.** The lowest value of $$a\cosh\tfrac xa$$ is a, not 0. The depth is $$a\cosh u - a$$. *How to notice:* in the middle the depth formula must give 0.

5. **Subtracting two nearly equal numbers.** For u = 0.001 a calculator with 8 digits shows cosh u = 1.0000005, and the difference to 1 has one digit left. *How to notice:* count the digits that remain after a subtraction. For small u use $$\cosh u - 1 \approx \tfrac{u^2}{2}$$ and $$e^u - e^{-u} \approx 2u$$.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** No calculator is needed here.

- (a) Find cosh x, sinh x and tanh x for x = ln 2.
- (b) Find them for x = −ln 3.
- (c) Find cosh(2 ln 2) in two ways: from the definition, and from $$\cosh 2x = 1 + 2\sinh^2 x$$.
- (d) Write $$\dfrac{e^{2x} + 1}{2e^x}$$ and $$\dfrac{e^{2x} - 1}{e^{2x} + 1}$$ with one function each.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$e^x = 2$$ and $$e^{-x} = \tfrac12$$. Half the sum is $$\tfrac12 \cdot 2.5 = 1.25$$, half the difference is $$\tfrac12 \cdot 1.5 = 0.75$$, and the quotient is $$\tfrac{0.75}{1.25} = 0.6$$.

(b) $$e^x = \tfrac13$$ and $$e^{-x} = 3$$. So $$\cosh x = \tfrac12 \cdot \tfrac{10}{3} = \tfrac53$$, $$\sinh x = \tfrac12\left(\tfrac13 - 3\right) = -\tfrac43$$ and $$\tanh x = -\tfrac45$$.

(c) From the definition, $$e^{2\ln 2} = 4$$, so $$\cosh(2\ln 2) = \tfrac12\left(4 + \tfrac14\right) = 2.125$$. From the formula with (a): $$1 + 2 \cdot 0.75^2 = 1 + 1.125 = 2.125$$.

(d) Divide above and below by $$e^x$$. The first becomes $$\tfrac12\left(e^x + e^{-x}\right) = \cosh x$$. The second becomes $$\tfrac{e^x - e^{-x}}{e^x + e^{-x}} = \tanh x$$.

**Check.** The identity must hold: $$1.25^2 - 0.75^2 = 1.5625 - 0.5625 = 1$$, and $$\tfrac{25}{9} - \tfrac{16}{9} = 1$$.

**Answer:** (a) 1.25, 0.75, 0.6. (b) $$\tfrac53$$, $$-\tfrac43$$, $$-\tfrac45$$. (c) 2.125 both times. (d) cosh x and tanh x.

</details>

**2.** One value gives the others.

- (a) sinh x = 2.4. Find cosh x, tanh x and x.
- (b) cosh x = 1.25. Find sinh x. How many answers are there?
- (c) tanh x = 0.8. Find cosh x and sinh x.
- (d) Is there an x with tanh x = 1.2?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\cosh^2 x = 1 + 2.4^2 = 6.76$$. cosh is never negative, so cosh x = 2.6. Then $$\tanh x = \tfrac{2.4}{2.6} = 0.923$$. And $$e^x = \cosh x + \sinh x = 5$$, so x = ln 5 = 1.609.

(b) $$\sinh^2 x = 1.25^2 - 1 = 0.5625$$, so sinh x is 0.75 or −0.75. Both are possible, because the valley has two sides: x = ln 2 and x = −ln 2.

(c) Divide $$\cosh^2 x - \sinh^2 x = 1$$ by $$\cosh^2 x$$: $$1 - \tanh^2 x = \tfrac{1}{\cosh^2 x}$$. So $$\cosh x = \tfrac{1}{\sqrt{1 - 0.64}} = \tfrac{1}{0.6} = \tfrac53$$ and $$\sinh x = 0.8 \cdot \tfrac53 = \tfrac43$$.

(d) No. tanh x lies between −1 and 1. With 1.2 the root in (c) would be $$\sqrt{1 - 1.44}$$, which is not a real number.

**Check.** For (c): $$\cosh x + \sinh x = 3$$ and $$\cosh x - \sinh x = \tfrac13$$. Their product is 1, as it must be.

**Answer:** (a) 2.6, 0.923 and ln 5. (b) 0.75 or −0.75. (c) $$\tfrac53$$ and $$\tfrac43$$. (d) No.

</details>

**3.** Rebuild each identity. You may start from the formula with sines and cosines, or from exponentials.

- (a) $$\sinh 2x$$ in terms of sinh x and cosh x
- (b) $$\cosh x\cosh y$$ as a sum
- (c) $$\tanh(x + y)$$ in terms of tanh x and tanh y
- (d) $$(\cosh x + \sinh x)^n$$. Which formula of lesson 7.6 does it remind you of?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\sin 2x = 2\sin x\cos x$$ has one sine on each side, so nothing changes: $$\sinh 2x = 2\sinh x\cosh x$$.

(b) $$\cos x\cos y = \tfrac12\left(\cos(x+y) + \cos(x-y)\right)$$ has no sine, so nothing changes: $$\cosh x\cosh y = \tfrac12\left(\cosh(x+y) + \cosh(x-y)\right)$$.

(c) Divide the formula for sinh(x + y) by the one for cosh(x + y), and then above and below by $$\cosh x\cosh y$$:

$$\tanh(x + y) = \frac{\tanh x + \tanh y}{1 + \tanh x\tanh y}$$

For the tangent the denominator has a minus. There two sines are multiplied, so the sign changes.

(d) $$\cosh x + \sinh x = e^x$$. Its n-th power is $$e^{nx} = \cosh nx + \sinh nx$$. That is De Moivre's formula without the i.

**Check.** Take x = y = ln 2 in (c). The right side is $$\tfrac{0.6 + 0.6}{1 + 0.36} = \tfrac{1.2}{1.36} = 0.88235$$. The left side is $$\tanh\ln 4 = \tfrac{16 - 1}{16 + 1} = 0.88235$$.

**Answer:** (a) $$2\sinh x\cosh x$$. (b) $$\tfrac12(\cosh(x+y) + \cosh(x-y))$$. (c) $$\dfrac{\tanh x + \tanh y}{1 + \tanh x\tanh y}$$. (d) $$\cosh nx + \sinh nx$$, De Moivre's formula.

</details>

**4.** Imaginary and complex angles.

- (a) Find cos i and sin 2i.
- (b) Write cos(1 + i) in the form a + bi.
- (c) Show that $$\lvert\cos(x + iy)\rvert^2 = \cos^2 x + \sinh^2 y$$.
- (d) Solve cos z = 2.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\cos i = \cosh 1 = 1.5431$$, a real number. $$\sin 2i = i\sinh 2 = 3.6269i$$.

(b) Use the formula for the cosine of a sum:

$$\begin{aligned} \cos(1 + i) &= \cos 1\cos i - \sin 1\sin i \\[4pt] &= \cos 1\cosh 1 - i\sin 1\sinh 1 \end{aligned}$$

With the angle 1 in radians: $$0.54030 \cdot 1.54308 - i \cdot 0.84147 \cdot 1.17520 = 0.8337 - 0.9889i$$.

(c) As in (b), $$\cos(x + iy) = \cos x\cosh y - i\sin x\sinh y$$. The square of the size is

$$\begin{aligned} &\cos^2 x\cosh^2 y + \sin^2 x\sinh^2 y \\[4pt] &\quad = \cos^2 x\,(1 + \sinh^2 y) + \sin^2 x\sinh^2 y \\[4pt] &\quad = \cos^2 x + (\cos^2 x + \sin^2 x)\sinh^2 y \end{aligned}$$

and the bracket is 1.

(d) By (b), the part with i must be 0: sin x sinh y = 0. If y = 0, then z is real and cos z cannot be 2. So sin x = 0. Then cos x is 1 or −1, and cos x cosh y = 2 needs cos x = 1 and cosh y = 2. This gives x = 2πk with a whole number k, and $$y = \pm\ln(2 + \sqrt3) = \pm 1.317$$.

**Check.** For (b) with (c): $$0.8337^2 + 0.9889^2 = 1.6730$$, and $$\cos^2 1 + \sinh^2 1 = 0.2919 + 1.3811 = 1.6730$$.

**Answer:** (a) 1.5431 and 3.6269i. (b) 0.8337 − 0.9889i. (c) See above. (d) z = 2πk ± 1.317i.

</details>

**5.** Solve for x.

- (a) sinh x = 1
- (b) cosh x = 3
- (c) tanh x = 0.9
- (d) Write 5 cosh x + 3 sinh x as R cosh(x + φ). What is its smallest value?
- (e) 5 cosh x + 3 sinh x = 5

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$x = \ln(1 + \sqrt2) = 0.8814$$.

(b) $$x = \pm\ln(3 + \sqrt8) = \pm 1.7627$$.

(c) $$x = \tfrac12\ln\tfrac{1.9}{0.1} = \tfrac12\ln 19 = 1.4722$$.

(d) This is the recipe of lesson 6.11 for a single wave. $$R\cosh(x + \varphi) = R\cosh \varphi\cosh x + R\sinh \varphi\sinh x$$, so $$R\cosh \varphi = 5$$ and $$R\sinh \varphi = 3$$. Then $$R^2 = 25 - 9 = 16$$, so R = 4, and $$\tanh \varphi = 0.6$$, so φ = ln 2. The smallest value of cosh is 1, so the smallest value of the sum is 4, at x = −ln 2.

(e) $$4\cosh(x + \ln 2) = 5$$, so $$\cosh(x + \ln 2) = 1.25$$ and $$x + \ln 2 = \pm\ln 2$$. That gives x = 0 or x = −2 ln 2 = −1.386.

**Check.** For (e) with x = −2 ln 2: cosh x = 2.125 and sinh x = −1.875 (from $$e^x = \tfrac14$$). $$5 \cdot 2.125 - 3 \cdot 1.875 = 10.625 - 5.625 = 5$$.

**Answer:** (a) 0.8814. (b) ±1.7627. (c) 1.4722. (d) 4 cosh(x + ln 2), smallest value 4. (e) 0 and −1.386.

</details>

### In the wild

**6.** In 1980 three physicists dropped a badminton shuttlecock down a stairwell and timed its fall (M. Peastrel, R. Lynch and A. Armenti, American Journal of Physics 48). If the drag of the air grows with the square of the speed, the speed v and the fallen distance d after the time t are

$$v = V\tanh\frac{gt}{V}, \qquad d = \frac{V^2}{g}\ln\cosh\frac{gt}{V}$$

with g = 9.81 m/s². For the shuttlecock they found V = 6.80 m/s.

- (a) What is v for a very short time, and what is it after a long time? What does V mean?
- (b) They report that the shuttlecock reaches 99% of V after 1.84 seconds and a fall of 9.2 metres. Test both numbers.
- (c) How long does a fall of 10 metres take? Compare with a stone, which hardly feels the air.
- (d) Show that after a long time d is about $$Vt - \tfrac{V^2}{g}\ln 2$$. What does the second part mean?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) For small x, tanh x ≈ x. So at the start $$v \approx V \cdot \tfrac{gt}{V} = gt$$, a fall without air. After a long time tanh is nearly 1, and v is nearly V. So V is the greatest speed, at which the drag carries the whole weight.

(b) $$\tanh\tfrac{gt}{V} = 0.99$$ gives $$\tfrac{gt}{V} = \tfrac12\ln\tfrac{1.99}{0.01} = 2.6467$$. So $$t = 2.6467 \cdot \tfrac{6.80}{9.81} = 1.835$$ seconds. For the distance, $$\tfrac{1}{\cosh^2} = 1 - 0.99^2 = 0.0199$$, so $$\ln\cosh = -\tfrac12\ln 0.0199 = 1.9585$$, and

$$d = \frac{6.80^2}{9.81} \cdot 1.9585 = 4.7136 \cdot 1.9585 = 9.23 \text{ m}$$

Both numbers fit. (1.835 is their 1.84 up to the rounding of V.)

(c) $$\ln\cosh\tfrac{gt}{V} = \tfrac{10}{4.7136} = 2.1215$$, so $$\cosh\tfrac{gt}{V} = e^{2.1215} = 8.344$$ and $$\tfrac{gt}{V} = \ln\left(8.344 + \sqrt{8.344^2 - 1}\right) = 2.811$$. So $$t = 2.811 \cdot 0.69317 = 1.95$$ seconds. The stone needs $$\sqrt{\tfrac{2 \cdot 10}{9.81}} = 1.43$$ seconds.

(d) For large x, $$\cosh x \approx \tfrac12e^x$$, so $$\ln\cosh x \approx x - \ln 2$$. With $$x = \tfrac{gt}{V}$$:

$$d \approx \frac{V^2}{g}\left(\frac{gt}{V} - \ln 2\right) = Vt - \frac{V^2}{g}\ln 2$$

The second part is $$4.7136 \cdot 0.6931 = 3.27$$ metres. So far does the shuttlecock stay behind one that would have fallen with the full speed V from the first moment.

**Check.** Test (d) with (c): $$6.80 \cdot 1.9486 - 3.27 = 9.98$$ metres, close to 10.

**Answer:** (a) gt at first, V in the end; V is the greatest speed. (b) 1.835 s and 9.23 m, both fit. (c) 1.95 s against 1.43 s. (d) $$\ln\cosh x \approx x - \ln 2$$; the lag of 3.27 m.

</details>

**7.** Nothing is faster than light. So speeds cannot simply add up. If a space station moves away from you with the speed u, and fires a probe forward with the speed v, both measured in units of the speed of light, then you see the probe with the speed

$$\frac{u + v}{1 + uv}$$

- (a) Which formula of this lesson has the same form? What do you get if you write u = tanh a and v = tanh b?
- (b) The numbers a and b are called **rapidities**. Find them for u = 0.6 and v = 0.8, and find the speed of the probe.
- (c) A rocket has ten stages. Each adds 0.6, seen from the stage before. How fast is the last one, and how much is missing to the speed of light?
- (d) A plane flies at 250 m/s, and a passenger walks forward at 1.5 m/s. The speed of light is 300,000,000 m/s. Why did nobody notice for so long that 251.5 is wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) It is the formula for tanh(a + b) of Problem 3. So the probe has the speed tanh(a + b). **The rapidities add up**, as speeds do in daily life, and tanh turns the sum into a speed below 1.

(b) $$a = \tfrac12\ln\tfrac{1.6}{0.4} = \tfrac12\ln 4 = \ln 2$$ and $$b = \tfrac12\ln\tfrac{1.8}{0.2} = \tfrac12\ln 9 = \ln 3$$. The sum is ln 6, and

$$\tanh\ln 6 = \frac{36 - 1}{36 + 1} = \frac{35}{37} = 0.946$$

(c) The rapidity is $$10\ln 2 = \ln 1024$$. Then

$$\begin{aligned} \tanh\ln 1024 &= \frac{1024^2 - 1}{1024^2 + 1} \\[4pt] &= 1 - \frac{2}{1048577} \\[4pt] &= 0.9999981 \end{aligned}$$

About 1.9 millionths are missing. However many stages there are, the sum of the rapidities is a finite number, and its tanh is below 1.

(d) In units of the speed of light, $$uv = \tfrac{250}{3 \cdot 10^8} \cdot \tfrac{1.5}{3 \cdot 10^8} = 4.2 \cdot 10^{-15}$$. So 251.5 is wrong in the fifteenth digit. For small numbers tanh a ≈ a, and then adding rapidities and adding speeds is the same.

**Check.** Put 0.6 and 0.8 into the formula itself: $$\tfrac{1.4}{1.48} = 0.946$$.

**Answer:** (a) tanh(a + b). (b) ln 2 and ln 3, speed 0.946. (c) 0.9999981, 1.9 millionths are missing. (d) The correction is 4 parts in 10¹⁵.

</details>

**8.** A wave on water has the length λ from crest to crest. If the water is h deep, the crests move with the speed

$$c = \sqrt{\frac{g\lambda}{2\pi}\tanh\frac{2\pi h}{\lambda}}$$

- (a) What becomes of the formula if the water is very deep compared with λ?
- (b) And if it is very shallow? (Lesson 1.10 found the answer from the units alone.)
- (c) Take three waves on three different waters, each with λ = 100 m. How fast is the one over deep water, the one over 25 metres and the one over 5 metres?
- (d) From which depth on does tanh differ from 1 by less than one part in a hundred? Give it as a multiple of λ.
- (e) A long wave comes in at a slant to the beach. One end of the crest is already over shallow water. What happens to the direction of the crest?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) For large x, tanh x is nearly 1, so $$c = \sqrt{\tfrac{g\lambda}{2\pi}}$$. The depth no longer matters. Longer waves are faster.

(b) For small x, tanh x ≈ x. Then $$c = \sqrt{\tfrac{g\lambda}{2\pi} \cdot \tfrac{2\pi h}{\lambda}} = \sqrt{gh}$$. Now the wavelength has cancelled, and only the depth counts.

(c) $$\tfrac{9.81 \cdot 100}{2\pi} = 156.13$$. In deep water $$c = \sqrt{156.13} = 12.5$$ m/s. For h = 25 the argument is $$\tfrac{2\pi \cdot 25}{100} = 1.5708$$, tanh is 0.9172 and $$c = \sqrt{143.2} = 11.97$$ m/s. For h = 5 it is 0.31416, tanh is 0.3042 and $$c = \sqrt{47.50} = 6.89$$ m/s.

Do not use these numbers for one single wave that runs from the open sea to the beach. Its length does not stay 100 m. As many crests must arrive in a minute as are sent, so when the crests become slower, they also move closer together. The wave that has 100 m in deep water has only 53 m over 5 metres of water, and its speed there is 6.6 m/s.

(d) $$\tanh x = 0.99$$ gives x = 2.647 (Problem 6). So $$\tfrac{h}{\lambda} = \tfrac{2.647}{2\pi} = 0.42$$. A wave feels the ground only if the water is less deep than about half a wavelength.

(e) The end over shallow water is slower, the other end catches up. So the crest turns until it is nearly parallel to the beach. That is why waves arrive almost straight on, from whatever side the wind blows.

**Check.** For h = 5 the shallow formula gives $$\sqrt{9.81 \cdot 5} = 7.00$$ m/s, close to 6.89. It is a little too large, because tanh x is always a little less than x.

**Answer:** (a) $$\sqrt{g\lambda / 2\pi}$$. (b) $$\sqrt{gh}$$. (c) 12.5, 11.97 and 6.89 m/s. (d) From 0.42 λ on. (e) It turns parallel to the beach.

</details>

**9.** The Gateway Arch in St. Louis is the tallest arch in the world. Its centre line was laid down by a formula. In metres, with x measured from the middle, it is

$$\begin{aligned} &y = 211.49 - 20.96\cosh(0.032918\,x), \\[4pt] &-91.2 \leq x \leq 91.2 \end{aligned}$$

- (a) How high is the centre line in the middle, and at the two ends?
- (b) How wide is the arch at a height of 100 metres?
- (c) How steep is it at the foot? Give the angle.
- (d) People often say: "The arch is a hanging chain, turned upside down." Is it, for a chain that is the same everywhere?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) In the middle cosh 0 = 1, so y = 211.49 − 20.96 = 190.53 metres. At the ends the argument is $$0.032918 \cdot 91.2 = 3.0021$$ and its cosh is 10.089. So $$y = 211.49 - 211.46 = 0.03$$ metres, which is 0 up to rounding.

(b) $$\cosh(0.032918\,x) = \tfrac{211.49 - 100}{20.96} = 5.3192$$. So $$0.032918\,x = \ln\left(5.3192 + \sqrt{5.3192^2 - 1}\right) = 2.3555$$ and x = 71.56. The arch is twice as wide: 143.1 metres.

(c) The steepness of $$A\cosh kx$$ is $$Ak\sinh kx$$. (Enlarging the picture by the factor A upward and by $$\tfrac1k$$ across changes the steepness by Ak.) At the foot that is $$20.96 \cdot 0.032918 \cdot \sinh 3.0021 = 0.68996 \cdot 10.039 = 6.93$$. The angle is $$\arctan 6.93 = 81.8°$$.

(d) A chain that is the same everywhere has the form $$a\cosh\tfrac xa$$: the number in front and the number inside belong together. Here the number in front is 20.96, and inside stands $$\tfrac{1}{30.38}$$. They do not fit. So it is not the curve of an even chain, but one that is squeezed in height by the factor $$\tfrac{20.96}{30.38} = 0.69$$.

It is the curve of a chain whose links are heavier towards the ends. That fits the building: the legs of the arch are thick at the foot and become thinner towards the top.

**Check.** For (b), put x = 71.56 back in: cosh 2.3556 = 5.320, and 211.49 − 20.96 · 5.320 = 99.98.

**Answer:** (a) 190.53 m and 0 m. (b) 143.1 m. (c) 6.93, an angle of 81.8°. (d) No. It is a cosh, but squeezed by the factor 0.69, like a chain that is heavier at its ends.

</details>

**10.** Find the mistake. A student trains a program to predict temperatures. If a prediction is wrong by z degrees, the program is punished with $$L = \ln\cosh z$$. She writes three notes about this function. Each contains one error. Say how one could notice it, and correct it.

- (a) "For small errors cosh z ≈ z, so L ≈ ln z."
- (b) "For large errors $$\cosh z \approx \tfrac12e^z$$, so $$L \approx \tfrac z2$$."
- (c) "For z = 1000 my program prints 'infinite'. So this data point has an infinite punishment, and I must remove it."

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *How to notice:* at z = 0 the punishment should be 0, but ln 0 does not exist. *The error:* it is sinh that is close to z. For cosh, $$\cosh z \approx 1 + \tfrac{z^2}{2}$$. *Right:* since $$\ln(1 + h) \approx h$$ for small h, $$L \approx \tfrac{z^2}{2}$$. Small errors are punished with their square.

(b) *How to notice:* try z = 10. cosh 10 = 11013, and ln 11013 = 9.31, not 5. *The error:* the logarithm of a quotient is a difference: $$\ln\tfrac{e^z}{2} = z - \ln 2$$. *Right:* L ≈ z − 0.693 for large z, and with $$\lvert z \rvert$$ in place of z for negative errors. Large errors are punished in proportion, and not with their square. That is the reason for using this function: a few wild measurements do not spoil everything.

(c) *How to notice:* by (b) the result should be near 999.3. *The error:* the program computed cosh 1000 first. That number has more than 400 digits and does not fit into the computer's numbers. The logarithm came too late. *Right:* take the large part out before you calculate:

$$\begin{aligned} \ln\cosh z &= \ln\frac{e^{\lvert z \rvert}\left(1 + e^{-2\lvert z \rvert}\right)}{2} \\[4pt] &= \lvert z \rvert + \ln\left(1 + e^{-2\lvert z \rvert}\right) - \ln 2 \end{aligned}$$

For z = 1000 this gives 999.307, and nothing large is ever computed.

**Check.** For z = 0 the last formula gives 0 + ln 2 − ln 2 = 0. For z = 1 it gives 1 + 0.12693 − 0.69315 = 0.43378, and ln 1.54308 = 0.43378.

**Answer:** (a) cosh z ≈ 1 + z²/2, so L ≈ z²/2. (b) L ≈ z − ln 2. (c) The program overflowed; the value is 999.307, from the rearranged formula.

</details>

### Stretch

**11.** Cardano's cubic with sinh. Lesson 7.1 used a cosine for cubic equations with three real solutions. For $$x^3 + 6x = 20$$, which has only one, it needed Cardano's formula with its nested roots. There is a second way.

- (a) From $$\sin 3u = 3\sin u - 4\sin^3 u$$ find the formula for sinh 3u.
- (b) Put $$x = k\sinh u$$ into the equation. Choose k so that the left side is a multiple of $$4\sinh^3 u + 3\sinh u$$.
- (c) Solve the equation.
- (d) Why does this work for every equation $$x^3 + px = q$$ with p > 0, and why does it show that there is exactly one real solution?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) On the right, $$\sin^3 u$$ contains one pair of sines beyond the single sine on the left. So this term changes its sign:

$$\sinh 3u = 3\sinh u + 4\sinh^3 u$$

(b) The left side becomes $$k^3\sinh^3 u + 6k\sinh u$$. The two coefficients must be in the ratio 4 : 3, so $$\tfrac{k^3}{6k} = \tfrac43$$, which gives $$k^2 = 8$$ and $$k = 2\sqrt2$$. Then $$6k = 12\sqrt2 = 3 \cdot 4\sqrt2$$, and the left side is

$$4\sqrt2\left(4\sinh^3 u + 3\sinh u\right) = 4\sqrt2\,\sinh 3u$$

(c) $$\sinh 3u = \tfrac{20}{4\sqrt2} = 3.5355$$. So $$3u = \ln\left(3.5355 + \sqrt{3.5355^2 + 1}\right) = 1.9754$$, u = 0.65848 and sinh u = 0.70711. Then $$x = 2\sqrt2 \cdot 0.70711 = 2.0000$$.

(d) In general $$\tfrac{k^3}{pk} = \tfrac43$$, so $$k = 2\sqrt{\tfrac p3}$$, which is a real number for p > 0. The equation becomes sinh 3u = some number. sinh always rises and takes every real value exactly once. So there is exactly one u, and exactly one x. The cosine has to stay between −1 and 1 and takes each value many times. That is why it belongs to the case with three solutions.

**Check.** $$2^3 + 6 \cdot 2 = 8 + 12 = 20$$.

**Answer:** (a) $$3\sinh u + 4\sinh^3 u$$. (b) $$k = 2\sqrt2$$. (c) x = 2. (d) $$k = 2\sqrt{p/3}$$ is real, and sinh takes every value exactly once.

</details>

**12.** A soap film that breaks. Two wire rings with the radius 5 cm face each other at the distance d. A soap film stretches between them. It pulls itself in like an hourglass, and its outline is again $$r = a\cosh\tfrac xa$$, where x is measured from the middle and a is the radius of the narrow neck.

- (a) At the rings r = 5. Write u for $$\tfrac{d}{2a}$$ and show that $$\tfrac{\cosh u}{u} = \tfrac{10}{d}$$.
- (b) Make a table of $$\tfrac{\cosh u}{u}$$ for u = 0.5, 1, 1.1, 1.2, 1.3, 1.5, 2 and 2.5. What is remarkable about it?
- (c) The rings are 4 cm apart. Which values can a have?
- (d) Now pull the rings slowly apart. At which distance does the film break?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At the ring $$x = \tfrac d2$$, so $$a\cosh u = 5$$. With $$a = \tfrac{d}{2u}$$ this is $$\tfrac{d}{2u}\cosh u = 5$$, and $$\tfrac{\cosh u}{u} = \tfrac{10}{d}$$.

(b)

| u | 0.5 | 1 | 1.1 | 1.2 | 1.3 | 1.5 | 2 | 2.5 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cosh u / u | 2.255 | 1.543 | 1.517 | 1.509 | 1.516 | 1.568 | 1.881 | 2.453 |

The values fall, and then they rise again. There is a smallest one, about 1.509 at u = 1.2.

{% include figure.html name="hyp-soap" caption="The curve cosh u / u. A line at the height 10/d meets it twice, once or not at all. Then there are two possible films, one or none." %}

(c) $$\tfrac{10}{4} = 2.5$$. The table shows two places: one a little below 0.5 and one a little above 2.5. Closer tables give u = 0.4392 and u = 2.532. Then $$a = \tfrac{2}{u}$$ is 4.55 cm or 0.79 cm. A soap film makes itself as small as it can. The wide film with the neck of 4.55 cm has less surface, and this is the one you see.

(d) There is a solution only if $$\tfrac{10}{d}$$ is at least 1.509. So d can be at most $$\tfrac{10}{1.509} = 6.63$$ cm. One hair more, and there is no curve left that would fit. The film collapses, and each ring keeps a flat disc of soap. It happens suddenly, although nothing sudden was done. The neck at this moment has the radius $$\tfrac{6.63}{2 \cdot 1.2} = 2.76$$ cm, so it does not become thin before it breaks.

**Check.** For (c), $$4.55 \cdot \cosh\tfrac{2}{4.55} = 4.55 \cdot 1.0982 = 5.00$$ and $$0.79 \cdot \cosh\tfrac{2}{0.79} = 0.79 \cdot 6.328 = 5.00$$.

**Answer:** (a) See above. (b) The smallest value is about 1.509 at u = 1.2. (c) 4.55 cm (the one you see) or 0.79 cm. (d) At 6.63 cm.

</details>

**13.** One formula from another. Problem 12 of lesson 7.7 showed for every real angle θ that

$$\begin{aligned} &1 + 2\cos\theta + 2\cos 2\theta + \dots + 2\cos n\theta \\[4pt] &\quad = \frac{\sin\left((n + \frac12)\theta\right)}{\sin\frac\theta2} \end{aligned}$$

- (a) Put in θ = ix and write the result without i.
- (b) Test it with n = 2 and x = 1.
- (c) The formula was proved for real angles. Why may you put in an imaginary one?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) On the left, $$\cos(k \cdot ix) = \cosh kx$$. On the right, both sines bring a factor i, and it cancels:

$$\begin{aligned} &1 + 2\cosh x + 2\cosh 2x + \dots + 2\cosh nx \\[4pt] &\quad = \frac{i\sinh\left((n + \frac12)x\right)}{i\sinh\frac x2} \\[4pt] &\quad = \frac{\sinh\left((n + \frac12)x\right)}{\sinh\frac x2} \end{aligned}$$

(b) The left side is $$1 + 2 \cdot 1.54308 + 2 \cdot 3.76220 = 11.6106$$. The right side is $$\tfrac{\sinh 2.5}{\sinh 0.5} = \tfrac{6.05020}{0.521095} = 11.6106$$.

(c) Write $$u = e^{i\theta/2}$$ and multiply by the denominator. Both sides become sums of powers of u, positive and negative. They agree for every real θ, that is, for infinitely many u. By the argument of lesson 7.7, two such sums can only agree at infinitely many places if all their coefficients are the same. But then they agree for **every** number u, also for the ones that belong to imaginary angles.

This is a general permit. Every identity between sines and cosines that comes from such sums holds for all complex angles. That is the full reason for the rule of Step 8.

**Check.** For x close to 0 the left side is 2n + 1. The right side is about $$\tfrac{(n + \frac12)x}{\frac12x} = 2n + 1$$.

**Answer:** (a) $$\dfrac{\sinh((n + \frac12)x)}{\sinh\frac x2}$$. (b) 11.6106 on both sides. (c) Both sides are sums of powers of the same number u; if they agree for infinitely many u, they agree for all.

</details>

## In a paper

M. Nickel and D. Kiela, "Poincaré Embeddings for Learning Hierarchical Representations", NeurIPS, 2017. (Read here in the version of 26 May 2017.)

Many things form a tree: animals and their kinds, a company and its departments, the folders on a disk. A computer that learns from such data often places every item as a point, so that related items lie close together. On flat paper this goes wrong. A tree with two or three branches at each fork doubles or triples with every level. After ten levels there are thousands of leaves, and on a flat sheet there is no room for them at the edge.

The authors use a different kind of space. All points lie inside a disc of radius 1, but distances are measured with a rule that stretches more and more towards the rim. The distance between two points u and v is their equation (1):

$$d(u, v) = \text{arcosh}\left(1 + 2\,\frac{\lVert u - v \rVert^2}{\left(1 - \lVert u \rVert^2\right)\left(1 - \lVert v \rVert^2\right)}\right)$$

$$\lVert u \rVert$$ is the distance of u from the centre on the paper, and $$\lVert u - v \rVert$$ is the distance on the paper between the two points.

**Do it by hand: the distance from the centre.** Put the first point at the centre and the second at the distance r. Then

$$1 + \frac{2r^2}{1 - r^2} = \frac{1 + r^2}{1 - r^2}$$

Use the formula for arcosh from Step 9. The root is $$\sqrt{\left(\tfrac{1 + r^2}{1 - r^2}\right)^2 - 1} = \tfrac{2r}{1 - r^2}$$, and the sum is $$\tfrac{(1 + r)^2}{1 - r^2} = \tfrac{1 + r}{1 - r}$$. So

$$d(0, r) = \ln\frac{1 + r}{1 - r} = 2\,\text{artanh}\,r$$

The formidable equation has become an old friend. Turn it around: a point at the true distance d is drawn at $$r = \tanh\tfrac d2$$.

| true distance d | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| drawn at r | 0.462 | 0.762 | 0.905 | 0.964 | 0.987 |

The rings crowd together towards the rim, and the rim itself is infinitely far away.

{% include figure.html name="hyp-disc" caption="The disc with the rings for the distances 1 to 4 from the centre, and a tree. All its branches have the same true length, although the outer ones are drawn shorter." %}

**Why a tree fits.** In a footnote the paper gives the length of a circle with the true radius r in this space:

> the length of a circle is given as 2π sinh r

For r = 1 that is 7.4, a little more than the 6.3 of a flat circle. For r = 10 it is $$2\pi\sinh 10 = 69{,}200$$, against 62.8 in the flat world. A tree in which every fork has two new branches has 3 · 2⁹ = 1536 nodes on level 10. On the flat circle each has 4 hundredths of a unit. In the paper's space each has 45 units. The exponential in sinh grows faster than the tree.

**Do it by hand: two leaves.** Take two points at r = 0.9, a quarter turn apart. Then $$\lVert u - v \rVert^2 = 0.81 + 0.81 = 1.62$$ and $$(1 - 0.81)^2 = 0.0361$$:

$$d = \text{arcosh}\left(1 + \frac{3.24}{0.0361}\right) = \text{arcosh}\,90.75 = 5.20$$

The way through the centre has the length $$2\ln\tfrac{1.9}{0.1} = 5.89$$. The direct way saves only 12%. On flat paper it would save 29%. Farther out, at r = 0.99, it saves 7%. So the shortest way between two leaves runs almost through the root. In a tree it runs exactly through the root. That is what the authors mean when they write that hyperbolic space "can be thought of as a continuous version of trees".

**Read the claims closely.** On page 2 the paper compares both worlds and says of flat geometry: "circle length (2πr) and disc area (2πr²) grow only linearly and quadratically". The area of a flat disc is πr², so there is a 2 too many. You can also see it from the paper's own footnote. It gives the area of a disc in the new space as 2π(cosh r − 1). In a very small region every space looks flat. And for small r, $$\cosh r - 1 \approx \tfrac{r^2}{2}$$, which gives πr². The slip does no harm to the argument. But now you have a method to find such slips: let the variable become small, and see if the old formula comes out.

A second sentence has consequences. To keep the numbers safe, the program pushes every point back that gets too close to the rim, with ε = 10⁻⁵. The farthest allowed point has r = 0.99999, and its distance from the centre is $$\ln\tfrac{1.99999}{0.00001} = 12.2$$. So the space of the theory is infinite, but the space of the program ends at 12.2. For a tree with branches of length 1 that means twelve levels. Whoever uses the method for very deep trees has to know that.

## In code

Optional. Nothing later depends on it.

The first function finds a for a string of a given length by halving. The second one does not know anything about cosh. It only knows the balance of forces from Step 1, steepness = length / a, and walks along the string in 100,000 tiny links. If the lesson is right, both must end at the same place.

```python
import math


def tightness(length, gap):
    """The number a of a hanging string, found by halving u = gap / (2a)."""
    low, high = 1e-6, 50.0
    for _ in range(100):
        u = (low + high) / 2
        if math.sinh(u) / u < length / gap:
            low = u
        else:
            high = u
    return gap / (2 * low)


def walk(a, half_length, n):
    """Follow the string from its lowest point in n small links."""
    link = half_length / n
    x = y = 0.0
    for k in range(n):
        length = (k + 0.5) * link
        steepness = length / a
        across = link / math.sqrt(1 + steepness**2)
        x += across
        y += across * steepness
    return x, y


if __name__ == "__main__":
    print("length      a      depth     walk: across  down")
    for length in (20.1, 20.5, 21, 22):
        a = tightness(length, 20)
        depth = a * math.cosh(10 / a) - a
        x, y = walk(a, length / 2, 100_000)
        print(f"{length:5.1f} {a:9.3f} {depth:8.4f}  {x:12.4f} {y:8.4f}")
```

```text
length      a      depth     walk: across  down
 20.1    57.778   0.8675       10.0000   0.8675
 20.5    25.916   1.9534       10.0000   1.9534
 21.0    18.393   2.7861       10.0000   2.7861
 22.0    13.099   4.0060       10.0000   4.0060
```

**Your turn.** Turn the string into the bridge of Example 3. Write a function `bridge(a, half, n)` that goes across in n steps of equal **width**, with the steepness x / a, where x is the distance from the middle. Use a = 1432.17 and half = 640. Print the height that it reaches, and beside it the parabola $$\tfrac{x^2}{2a}$$ and the height $$a\cosh\tfrac xa - a$$ of a string with the same a. Which of the two does the bridge follow?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def bridge(a, half, n):
    across = half / n
    y = 0.0
    for k in range(n):
        x = (k + 0.5) * across
        y += across * x / a
    return y


a, half = 1432.17, 640
print(f"bridge    {bridge(a, half, 100_000):8.3f}")
print(f"parabola  {half**2 / (2 * a):8.3f}")
print(f"string    {a * math.cosh(half / a) - a:8.3f}")
```

```text
bridge     143.000
parabola   143.000
string     145.395
```

The bridge follows the parabola to the last digit shown. A string with the same a would hang down by 2.4 metres more. One changed line in the program, `length / a` or `x / a`, is the whole difference between a chain and a bridge.

</details>
