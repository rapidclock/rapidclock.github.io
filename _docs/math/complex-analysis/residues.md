---
title: "Residues"
description: "A bridge must not have a natural frequency near the pace of walking feet. Ari tries nine frequencies, finds nothing, and is right to stay suspicious: how do you know that you have found them all? A walk round them knows. You learn what a loop brings home from each nail, one single number, and four ways to read it off without integrating. Then a function counts its own zeros, a ring says how many there are and even where, and a whole number turns out to be almost impossible to disturb. On the way a walker shakes a bridge in step, a tidier formula loses two frequencies, a parking meter counts coins, a turning tower pulls a ship, a stone gets hot and a cable car fills its seats. The paper finds the wanted states of a molecule with eight looks from a half circle."
level: Beginner
time: 5 h
math: true
prereqs:
  - /math/complex-analysis/taylor-and-laurent-series/
  - /math/complex-analysis/cauchys-theorem/
next:
  - /math/complex-analysis/real-integrals-by-residues/
---

## The problem

Ari plans a footbridge over a gorge. The deck hangs between the two cliffs like a string that is pulled very tight. In the middle, on the floor of the gorge, a pole stands and carries it.

{% include figure.html name="rs-bridge" caption="The bridge from the side. The pole does not stand exactly in the middle, and the ground below it gives a little." %}

People take about two steps a second. If a bridge can swing by itself at that pace, it answers every step, and each step finds it a little higher. So there is a rule for footbridges: *no natural frequency between 1.6 and 2.4 hertz.*

The office sends Ari a formula. The bridge can swing by itself with the frequency z, in hertz, exactly when f(z) = 0:

$$\begin{aligned} f(z) = {} & \sin\tfrac{121\pi z}{120} \\[6pt] & + \frac{192}{\pi z}\,\sin\tfrac{\pi z}{2}\,\sin\tfrac{61\pi z}{120} \end{aligned}$$

(Each half of the deck is a string, as in lesson 15.10. The first line is the deck without a pole. The second line is the pole, which pushes back when the middle moves.)

A formula like this cannot be solved for z. So Ari does what everybody does. They put in the frequencies 1.6, 1.7, 1.8 and so on, and look for a change of sign.

{% include figure.html name="rs-scan" caption="Nine frequencies and the values of f. All of them are positive." %}

There is no change of sign. "None", Ari writes. Then they look at the two lowest dots. Between 1.9 and 2.0 the values come close to 0. Do they *go through* 0 and come back? One could look more closely there. But what about the other gaps? And if one finds two frequencies, could there not be a third?

You know this doubt. Newton's method (lesson 9.16) gives you a zero if you start near one. It never tells you that there are no others. A scan with small steps finds more than a scan with large steps, but no step is small enough to be *sure*.

**How do you know that you have them all?**

The answer of this lesson is a surprise. Ari does not have to look near the zeros at all. They walk round the whole region once, at a good distance, and come back with the number.

## Building the idea

### Step 1: What a loop brings home

Take a function with some nails, and walk a loop round them. Each nail gets its own small ring (lesson 18.4), and the loop is worth as much as the small rings together. And what is one small ring worth? Round the nail the function has a list in both directions, and of this list the ring keeps only one number (lesson 18.6):

$$\oint_{\text{small}}f(z)\,dz = 2\pi i\,c_{-1}$$

This number $$c_{-1}$$ is called the **residue** of f at the nail. Cauchy chose the word in 1826. It means "what is left", and that is just right: walk round, and everything else in the list cancels itself out.

Think of a price tag that hangs on the nail. All that the loop wants to know from a nail is what is written on its tag. How the function twists and turns between the nails does not matter, and neither does the shape of the loop:

$$\boxed{\oint f\,dz = 2\pi i\cdot(\text{sum of the tags inside})}$$

{% include figure.html name="rs-tags" caption="A board with four nails and their tags. The loop goes round three of them, so it is worth 2πi · (2 − 1 + 3i)." %}

This is the **residue theorem**. The loop runs to the left, against the clock. If it runs with the clock, the sign changes. If it goes twice round a nail, the tag counts twice.

So there are only two questions left for any loop: *Which nails are inside? What stands on their tags?*

### Step 2: Four ways to read a tag

You could write down the list of f at each nail, and look at the number in front of 1/(z − a). Often there is a shorter way.

**Cover it.** The nail is a simple pole, and the bottom is given in factors. Then cover the factor that makes the trouble, and put a into what you still see:

$$\frac{1}{(z-2i)(z+2i)}\ \text{ at } 2i:\qquad \frac{1}{2i+2i} = \frac{1}{4i}$$

Near the nail the function is this number divided by z − a, and that is all that a tag means. (With partial fractions you have done this already, in lesson 5.11.)

**Top over slope.** The bottom q is 0 at a, but it does not come in factors. Close to a it is $$q'(a)\,(z-a)$$. So the tag is

$$\frac{p(a)}{q'(a)}$$

For $$\tfrac{e^z}{\sin z}$$ at π this gives $$\tfrac{e^\pi}{\cos\pi} = -e^\pi$$. No factor had to be found.

**Multiply and take slopes.** At a pole of order m the number that you want is hidden behind stronger ones. Multiply by $$(z-a)^m$$. Now it is an ordinary Taylor series, and your number stands at the power m − 1. Take m − 1 slopes to reach it. At the place a the tag is

$$\frac{1}{(m-1)!}\,\frac{d^{\,m-1}}{dz^{\,m-1}}\Big[(z-a)^mf(z)\Big]$$

For a double pole that is: *multiply the pole away, and take one slope.* Take $$\tfrac{1}{(z^2+1)^2}$$ at i. The bottom is (z − i)²(z + i)². Multiply the first part away, and $$(z+i)^{-2}$$ is left. Its slope is $$-2(z+i)^{-3}$$, and at i this is −2/(2i)³ = 1/(4i).

**Write the list.** In a storm there is no last negative power, so none of the three rules can work. But the list is often at hand:

$$z^2e^{1/z} = z^2+z+\frac12+\frac{1}{6z}+\dots$$

The tag at 0 is $$\tfrac16$$.

| nail | way | example |
| --- | --- | --- |
| simple, factors | cover it | $$\tfrac{1}{z(z-3)}$$ |
| simple, no factors | top over slope | $$\tfrac{1}{\sin z}$$ |
| order m | multiply, m − 1 slopes | $$\tfrac{e^{5z}}{z^3}$$ |
| storm | write the list | $$e^{1/z}$$ |

A tag can be 0. The function $$\tfrac{1}{z^2}$$ is infinite at 0, and a ring brings nothing. *The tag does not say how strong a nail is.* It says what a loop gets from it.

### Step 3: A function that counts its own zeros

Now back to Ari. The formula f has no nails in the region. It has *zeros*, and a loop does not notice a zero. We need a function that has a nail where f has a zero. The first idea is 1/f. But then each tag would have a different number on it.

There is a better one. Take

$$\frac{f'(z)}{f(z)}$$

What is on its tags? Suppose f has a zero of order m at a. Then f = (z − a)ᵐ · h, and h is not 0 at a. The product rule, divided by f, says

$$\frac{f'}{f} = \frac{m}{z-a}+\frac{h'}{h}$$

The second part has no nail at a. **So the tag is m.** At a simple zero hangs the number 1, whatever the function is, and at a double zero hangs a 2.

And if f itself has a pole of order m at a, then f = $$(z-a)^{-m}$$ · h, and the tag is −m. If f has no other nails than poles inside the loop, and no storm, then nothing else can make a nail for f′/f. The loop itself must not run through a zero or a pole. Then it collects

$$\boxed{\frac{1}{2\pi i}\oint\frac{f'(z)}{f(z)}\,dz = \text{zeros} - \text{poles}}$$

Every zero inside is counted as often as its order says, and so is every pole. This is called the **argument principle**. The *argument* of a complex number is its angle, and you see where an angle comes in if you read the left side a second time.

Take a small step dz. The value of f changes by df = f′ dz. So $$\tfrac{f'}{f}\,dz$$ is $$\tfrac{df}{f}$$, the change of the value as a share of the value itself. In lesson 18.3 you added up exactly such shares, dz/z, and what came out was the *number of rounds*. It is the same sum. Only now it is not z that walks round 0, but the value f(z).

**While z goes once round its loop, the arrow f(z) turns. The number of its full turns is the number of zeros inside, minus the number of poles.**

For polynomials you saw this in lesson 7.10. Now you know it for every function that has slopes, and you know why.

### Step 4: Ari's ring

Ari draws a ring in the plane of frequencies. The middle is 2, the radius 0.4, so it passes through 1.6 and 2.4. What does a frequency like 2 + 0.4i mean? A swing $$e^{2\pi izt}$$ whose size changes as time goes by. But Ari does not need to think about it. They only need the values of f there.

Twelve places are enough. For the lower half of the ring no calculation is needed: f has real coefficients, so its values there are the mirror images.

| place z | f(z) | direction |
| --- | --- | --- |
| 2.4 | 10.5 | 0° |
| 2.35 + 0.20i | 8.3 + 7.7i | 43° |
| 2.20 + 0.35i | −1.1 + 13.1i | 95° |
| 2 + 0.4i | −13.1 + 5.6i | 157° |
| 1.80 + 0.35i | −9.6 − 9.6i | 225° |
| 1.65 + 0.20i | 4.8 − 11.2i | 293° |
| 1.6 | 11.5 | 360° |

{% include figure.html name="rs-ring" caption="Ari's ring in the plane of frequencies, with twelve places. The crosses are what Ari does not know yet." %}

On the upper half the arrow makes one full turn. The lower half brings another one. That is **two turns**.

{% include figure.html name="rs-twice" caption="The direction of f along the ring. The distance from 0 is not to scale: it grows slowly on the way, so that the two rounds can be told apart. The dots belong to the twelve places." %}

Does f have poles inside? A sine has none, and the fraction with z at the bottom has its nail at 0, far outside. So there are 2 zeros, and both are inside the ring. If they were off the real line, they would come as a mirror pair, and you will see such a pair later. Here the scan has a dip, and a closer look at the gap between 1.9 and 2.0 shows two changes of sign. The bridge has **two natural frequencies near the pace of walking**, and they lie so close together that Ari's steps jumped over both.

{% include figure.html name="rs-dip" caption="A look into the gap. The curve dips below 0 and comes back at once." %}

Think about what has happened here. At no moment did Ari come closer to these frequencies than a third of a hertz. They did not look for them. They walked round, watched an arrow, and now they know that there are two, *and not three*.

How many places does one need? From one place to the next the arrow must turn by less than half a round, otherwise you cannot tell a turn to the left from a turn to the right (lesson 7.10). Here the largest step is 68°. With four places on the ring the same count gives 0, and with three it gives −1. *And neither of them looks like a mistake, because a count of turns always gives a whole number.* So:

- Take more places until no step is larger than a quarter turn.
- Then double them once, and see whether the number stays.

{% include viz.html type="function-plot" family="census" caption="Choose a function and a ring. On the left you see the ring with its places, on the right the arrow of the function at each of them. Zeros are drawn as open rings, poles as crosses." %}

*Try it:* start with Ari's bridge and 12 places. Take fewer places and watch the largest step. When does the count go wrong, and does it warn you? Then take "whole numbers" and make the ring larger and larger with the same number of places.

### Step 5: From how many to where

The loop can tell you more. Multiply f′/f by z before you walk. At a zero a, the tag is now 1 · a. So the loop collects the zeros themselves:

$$\frac{1}{2\pi i}\oint z\,\frac{f'(z)}{f(z)}\,dz = \text{sum of the zeros}$$

With z² you get the sum of their squares, and so on. (Poles come in with a minus.) From a few such sums you can find each one.

Ari measures from the middle, with u = z − 2, so that the numbers stay small. On a ring each integral is a mean (lesson 18.5), so it is quickly done with a calculator or a computer. With sixteen places the results are

$$\begin{aligned} \text{how many:} &\quad 2.000 \\ \text{sum of } u: &\quad -0.07289 \\ \text{sum of } u^2: &\quad 0.003976 \end{aligned}$$

Two numbers with a known sum S and a known sum of squares T. Their product is (S² − T)/2 = 0.000669. So they solve the equation u² + 0.07289u + 0.000669 = 0 (lesson 1.9), and

$$u = -0.0108 \quad\text{and}\quad u = -0.0621$$

**The frequencies are 1.989 and 1.938 hertz.** What do they mean? At 1.989 the pole stands nearly still, and the two halves swing against each other. At 1.938 the pole moves up and down with the deck, and the soft ground makes it a little slower. A single pole will not do. With two poles there are three pieces of 16 metres, and Ari's new formula turns 0 times on the same ring. *Now "none" is a result, and not a hope.*

Look at the first line once more. It says 2.000, and it is a mean, so it could have been any number. With four places it is 1.995. **The mean can warn you, and the count of turns cannot.** If it is not near a whole number, you know that something is wrong: too few places, or a zero that sits almost on the ring.

### Step 6: A whole number does not change a little

The office calls. The formula was rounded, the wind has been left out, and the ground was only tested at one spot. Is the answer still 2?

On the real line things look bad. The curve dips only 0.053 below the axis. Add 0.06 to f, and both changes of sign are gone. A scan would then find nothing, however small its steps.

But on the ring the values are never smaller than 10.5. Think of the walker and the dog from lesson 7.10. The walker f goes twice round a tree, and stays at least 10.5 metres away from it. The dog is f + error, on a leash that is shorter than 10.5 metres. It can run to and fro, but it cannot get to the other side of the tree. So it goes round twice as well.

**If on the whole loop the error is smaller than f, then f and f + error have the same number of zeros inside.** This is **Rouché's theorem**. (Eugène Rouché found it in 1862, in a paper about the series that writes down the orbits of the planets. This lesson calls it *the leash*.) The numbers count as sizes, and neither f nor the error may have a pole inside.

And the two zeros that disappeared from the real line? They have not disappeared. With f + 0.1 they sit at 1.963 ± 0.024i. They have left the line together, as a mirror pair, and the ring still counts them.

*So a rough calculation of a whole number is as good as an exact one, as long as it is not too rough.* That is why the loop is such a strong tool. It asks a question whose answer cannot be a little wrong.

## Where the formula comes from

**The tags.** Let f have a slope on the loop and inside it, except at nails $$a_1, \dots, a_n$$ that stand alone. By lesson 18.4 the loop equals the sum of small rings, one round each nail. On the ring round $$a_k$$ write the Laurent series. It may be integrated term by term, because on a ring inside its region it settles equally fast at all places. Each power $$(z-a_k)^n$$ with n ≠ −1 is the slope of another power, and that comes home with the same value, so it brings 0. The power −1 brings 2πi. So the ring is worth 2πi times its number $$c_{-1}$$.

**Order m.** Near a the list begins with $$c_{-m}(z-a)^{-m}$$. Multiply by $$(z-a)^m$$:

$$\begin{aligned} (z-a)^mf(z) = {} & c_{-m}+c_{-m+1}(z-a)+\dots \\[4pt] & +c_{-1}(z-a)^{m-1}+\dots \end{aligned}$$

Take m − 1 slopes. What stood before $$c_{-1}$$ is gone. $$c_{-1}$$ itself has the factor (m − 1)!. What came after it still has a factor z − a, and at a that is 0. For m = 1 this is "cover it". And if f = p/q with a simple zero of q at a, then

$$(z-a)\,\frac{p(z)}{q(z)} = \frac{p(z)}{\dfrac{q(z)-q(a)}{z-a}}$$

because q(a) = 0. At the bottom stands a quotient of small steps, and it goes to q′(a).

You may choose m too large. The rule still gives the right number, with more work. If you choose it too small, the limit is infinite, and you notice.

**Zeros minus poles.** Step 3 has shown what hangs on the tags of f′/f. It remains to see the turns. Cut the loop into steps, so small that f changes little in each. For one step from z to z′ the quotient f(z′)/f(z) is near 1. Its logarithm has a real part, the change of ln $$\lvert f\rvert$$, and an imaginary part, the angle by which the arrow turns. Add the logarithms along the loop. In the real parts everything cancels, because $$\lvert f\rvert$$ comes back to its first value. The angles add up to 2π times the number of turns. And the sum of the logarithms is the integral of f′/f, because f′/f is the slope of ln f along each step. So

$$\oint\frac{f'}{f}\,dz = 2\pi i\cdot(\text{turns})$$

**The leash.** Let $$\lvert e\rvert$$ < $$\lvert f\rvert$$ on the loop, and look at (f + e)/f = 1 + e/f. Its value stays inside the disc with the middle 1 and the radius 1. This disc does not contain 0, so the arrow of 1 + e/f can sway, but it cannot make a full turn. Turns add up when functions are multiplied, because angles do. So the turns of f + e are the turns of f plus 0.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Everything comes from one line: *a loop forgets the whole list except the number at 1/(z − a).* Want an integral? Collect these numbers. Want to count? Look for a function that carries a 1 at each thing you count, and that is f′/f. Want places instead of numbers? Multiply by z first. If you forget the rule for a double pole, write f = c₋₂/(z − a)² + c₋₁/(z − a) + …, and ask yourself how to get c₋₂ out of the way.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: In step with the bridge

**Asked.** Blake walks over Ari's first bridge, by chance exactly in step with one of its swings, at 2 hertz. In this swing 12,000 kilograms of deck go up and down. Blake weighs 700 newtons, and with each step the push on the deck goes up and down by 40 per cent of that, 280 newtons. After 12 seconds Blake arrives at the pole. (a) How far does the deck swing by then? People feel uneasy when the acceleration is above 0.7 metres per second squared. (b) What does it help if the swing also dies away a little by itself?

**Plan.** The height x of the deck obeys (lesson 15.4)

$$x'' + \omega^2x = q\cos\omega t$$

with ω = 2π · 2 = 12.57 and q = 280/12,000 = 0.0233. The Laplace transform (lesson 15.5) makes a fraction X(s) of it. Until now you went back with partial fractions and a table. Now there is a direct way: **x(t) is the sum of all tags of** $$e^{st}X(s)$$.

(The equation makes it a little too bad. It pushes as if Blake always walked where the deck swings most. Close to the cliff and close to the pole it hardly moves, and there a step counts for little. On average over the way it is 2/π = 0.64 of the full push. So read the results as upper bounds, and take about two thirds of them for a real walk.)

<details class="check" markdown="1">
<summary>Why the tags give the motion</summary>

Let y(t) be the sum of these tags, and test it: does it have the transform X? Its transform at p is the integral of $$e^{-pt}y(t)$$. Every tag contains t only in the form $$e^{st}$$, and that has the transform 1/(p − s). So the transform of y at p is the sum of the tags of

$$\frac{X(s)}{p-s}$$

at the nails of X. Now walk round *everything*, round the nails of X and round p, on a huge ring. X(s) goes to 0 far out, so the function falls faster than 1/s, and the huge ring brings nothing. So all tags together are 0. The tag at p is −X(p). Then the others add up to **X(p)** ✓.

</details>

**Work.** The bridge starts at rest. The dictionary gives

$$X(s) = \frac{q\,s}{(s^2+\omega^2)^2}$$

The bottom is $$(s-i\omega)^2(s+i\omega)^2$$. So there are two nails, at iω and at −iω, and *both are double*. One comes from the bridge, one from the feet, and they sit at the same place.

*The tag at iω.* Multiply the nail away, and take one slope. What is left is a product:

$$G(s) = q\,s\,e^{st}\,(s+i\omega)^{-2}$$

For a product the slope is easiest as a share, G′/G (lesson 9.6):

$$\frac{G'}{G} = \frac1s+t-\frac{2}{s+i\omega}$$

At s = iω the first and the last part are 1/(iω) and −2/(2iω). They cancel, and **only t is left**. So the tag is

$$t\cdot G(i\omega) = t\cdot\frac{q\,i\omega\,e^{i\omega t}}{(2i\omega)^2} = -\frac{i\,q\,t}{4\omega}\,e^{i\omega t}$$

*The tag at −iω* is the mirror image. A number and its mirror image add up to twice the real part:

$$x(t) = \frac{q\,t}{2\omega}\,\sin\omega t$$

(a) After 12 seconds the swing reaches 0.0233 · 12/25.13 = **0.011 metres**. One centimetre does not sound like much. But the acceleration is ω² times as large, 158 · 0.0111 = **1.8 m/s²**. That is two and a half times what people like, and it is *one* walker.

(b) A swing that dies away by itself has a friction term, 2δx′. For a bridge like this δ = 0.08 per second is usual. Then

$$X(s) = \frac{q\,s}{(s^2+\omega^2)(s^2+2\delta s+\omega^2)}$$

The nails of the feet stay on the vertical line. The nails of the bridge move to the left, to about −δ ± iω. Now all are simple. Cover it, at iω. There s² + ω² leaves 2iω, and the second bracket is 2δiω:

$$\text{tag} = \frac{q\,i\omega}{2i\omega\cdot2\delta i\omega}\,e^{i\omega t} = \frac{q}{4i\delta\omega}\,e^{i\omega t}$$

At the neighbour −δ + iω the tag is nearly the opposite number, times $$e^{-\delta t}$$. With the mirror images:

$$x(t) \approx \frac{q}{2\delta\omega}\left(1-e^{-\delta t}\right)\sin\omega t$$

After 12 seconds that is 0.0116 · 0.617 = 0.0072 metres and **1.1 m/s²**. Better, and still too much for an upper bound. Two thirds of it are just at the limit, and that is with one single walker.

{% include figure.html name="rs-step" caption="The size of the swing while Blake walks. Without friction it grows along a straight line. With friction it bends towards 1.2 centimetres." %}

*Check.* A small step-by-step calculation gives 0.0110 and 0.0071 metres at the end ✓. And for a short time the two formulas must agree, because friction needs time: $$(1-e^{-\delta t})/\delta$$ is about t ✓.

**Close.** Look at the two nails again. A step δ apart, they carry tags with 1/δ in them and with opposite signs, two large numbers that nearly cancel. When they come together, the difference turns into a slope, and the slope of $$e^{st}$$ is $$t\,e^{st}$$. That is where the factor t comes from, which in lesson 15.4 was a lucky guess. *Every nail is one way of moving, and its tag says how much of it there is.* Nails on the left die out. Nails on the vertical line go on. A double nail on the line grows.

### Example 2: Your move. Are there others?

In lesson 18.1 Tam steers a boat that answers three seconds late. The zigzag was a solution of

$$f(z) = z+c\,e^{-z} = 0$$

where c says how hard Tam steers. For c = 1 Newton's method found $$-0.318\pm1.337i$$. The real part is negative, so this zigzag calms down. But the equation has endlessly many solutions. A single one with a positive real part, anywhere, and the boat would end in the reeds.

- (a) Let z be a solution with a real part of 0 or more. Show that $$\lvert z\rvert$$ is at most c.
- (b) So for c = 1 it is enough to walk round a half disc: right of the vertical line, with the radius 2. At −2i the arrow of f points to −111°, and at 2i to +111°. How far does it turn on the round part? Use the leash.
- (c) Go down the straight part, z = iy with y from 2 to −2. There f = c cos y + i(y − c sin y). Follow the arrow at y = 2, 1.5, 1, 0. How many solutions are in the half disc?
- (d) The same with c = 1.7 and the radius 2.7. Take y = 2.7, 1.9, 1.7, 1.6, 1.5 and 0. (At ±2.7i the arrow points to ±128°.)
- (e) At which c does the number change, and by how much?

<details class="check" markdown="1">
<summary>Part (a): how far out?</summary>

z = −c e⁻ᶻ, so $$\lvert z\rvert$$ = c · $$e^{-x}$$, where x is the real part. For x ≥ 0 this is at most c.

**Answer:** $$\lvert z\rvert$$ ≤ c. All dangerous solutions lie in a half disc.

</details>

<details class="check" markdown="1">
<summary>Part (b): the round part</summary>

On the round part $$\lvert z\rvert$$ = 2, and the rest c e⁻ᶻ has a size of at most 1. So z is the walker and f is the dog on a shorter leash. The arrow of f is never more than a quarter turn away from the arrow of z. While z turns from −90° to +90°, f goes from −111° to +111°, and no hidden round can be in between.

**Answer:** It turns by **+222°**.

</details>

<details class="check" markdown="1">
<summary>Part (c): the straight part</summary>

| y | f | direction |
| --- | --- | --- |
| 2 | −0.42 + 1.09i | 111° |
| 1.5 | 0.07 + 0.50i | 82° |
| 1 | 0.54 + 0.16i | 16° |
| 0 | 1 | 0° |

For y below 0 comes the mirror image, down to −111°. So the arrow turns *back*, by −222°. Together with the round part that is 0.

**Answer:** No turn, so **no** solution on the right. Every zigzag of the boat calms down.

</details>

<details class="check" markdown="1">
<summary>Part (d): a harder hand</summary>

| y | f | direction |
| --- | --- | --- |
| 2.7 | −1.54 + 1.97i | 128° |
| 1.9 | −0.55 + 0.29i | 152° |
| 1.7 | −0.22 + 0.01i | 176° |
| 1.6 | −0.05 − 0.10i | 243° |
| 1.5 | 0.12 − 0.20i | 302° |
| 0 | 1.7 | 360° |

Now the arrow goes *forward*, by 232°, and by another 232° on the lower half. The round part brings 256°. Together 720°.

**Answer:** Two turns, so **two** solutions on the right. The zigzag grows.

{% include figure.html name="rs-half" caption="The half disc for c = 1.7. The small arrows show how the two solutions have moved since c = 1. They have crossed the border." %}

</details>

<details class="check" markdown="1">
<summary>Part (e): when does the number change?</summary>

A whole number can only change when a solution crosses the loop. It cannot come in through the round part, because of (a). So it must cross the vertical line. At z = iy both parts of f must be 0: cos y = 0 and y = c sin y. For a positive c that means y = ±π/2, ±5π/2, ±9π/2 and so on, with c = $$\lvert y\rvert$$. (At 3π/2 the sine is −1, and c would be negative.)

**Answer:** At c = **1.571, 7.85, 14.1** and so on. Each time **one more pair** crosses over.

</details>

**Close.** Newton's method from a hundred starting places would have given you a hundred answers and no certainty. The walk round the half disc gives certainty and not one place. *You need both: first count, then search until you have found as many as you have counted.*

### Example 3: Off the usual path. The tidy formula

**Asked.** Dani works in the same office as Ari. Dani finds the formula ugly, and divides it by the two sines at the end. It becomes shorter, and each half of the deck now has its own term:

$$g(z) = \cot\tfrac{\pi z}{2}+\cot\tfrac{61\pi z}{120}+\frac{192}{\pi z}$$

"It has the same zeros", says Dani. How many natural frequencies are there between 1.6 and 2.4?

**The wrong turn.** Dani takes the same ring, with 12 places, then with 24, then with 1,000. The arrow of g sways to one side and back. *It does not make a single turn.* The result does not change with more places, and the largest step is small. "Zero turns, no natural frequency. The bridge is fine, and Ari has made a mistake."

**What went wrong.** The loop counts zeros *minus poles*. By dividing Dani has brought in new nails, wherever one of the two sines is 0. The first is 0 at z = 2. The second is 0 at 120/61 = 1.967. Both are inside the ring. So the loop says 2 − 2 = 0. It is right, and Dani has read it wrongly.

{% include figure.html name="rs-cot" caption="A look into the middle of the ring. Rings are zeros of g, crosses are poles. For the loop outside each pair cancels." %}

**How to notice.** Three signs. First, the formula has something at the bottom: a cotangent is a fraction. *Whenever there is a bottom, ask where it is 0, before you count.* Second, put z = 2 into g. The calculator shows an error or an absurdly large number. Third, take a smaller ring. A true "none" stays 0 on every ring inside, while here a small ring round 1.938 suddenly gives 1.

**The right way.** Count the poles by themselves. The sines are 0 at 2, 4, 6, … and at 1.967, 3.934, … Two of these are inside the ring. So

$$\text{zeros} = \text{turns}+\text{poles} = 0+2 = 2$$

Or keep the ugly formula. It has no poles in the region, and there turns and zeros are the same.

There is a second trap behind the first. Let the pole stand *exactly* in the middle. Then both cotangents are the same, and the ring gives 0 turns again. Only one pole is inside now, at 2. So g has 0 + 1 = 1 zero there, at 1.959. But the bridge still has two natural frequencies, 1.959 and 2. The second one is *gone* from Dani's formula: f has a simple zero at 2, Dani has divided by the square of a sine, and all that is left at this place is a pole.

What kind of swing is it that disappears? The one in which the two halves go against each other, and the pole does not move at all. Dani's formula looks at the bridge from the top of the pole. *From there this swing cannot be seen.*

**Close.** Dividing both sides of an equation is harmless only where you do not divide by 0. You learned this in lesson 1.5 with x² = 3x, and here it costs a bridge. Before you count the zeros of a formula, ask what has been divided out of it.

## What people get wrong

1. **All nails on the board are added up.** Only those *inside* the loop count. *How to notice:* mark the nails, draw the loop, and cross out what is outside. Do this before you calculate a single tag.

2. **The direction is forgotten.** Whoever walks with the clock brings home the opposite sign. *How to notice:* put your left hand out while you walk. If the nails are on that side, the sign is plus.

3. **The order is read from the bottom alone.** $$\tfrac{\sin z}{z^4}$$ has a pole of order 3 at 0, not 4, because the top is 0 there as well. And $$\tfrac{\sin z}{z}$$ has none. *How to notice:* put a into the top. If it gives 0, write down the first terms of both lists.

4. **"The function is infinite there, so the loop must bring a lot."** $$\tfrac{1}{z^2}$$ and $$\tfrac{1}{z^{20}}$$ bring nothing. *How to notice:* ask for the number at 1/(z − a), and for nothing else.

5. **Top over slope at a double zero.** At 0 the bottom of $$\tfrac{e^z}{1-\cos z}$$ is 0, and its slope is 0 as well. The rule gives a division by 0. *How to notice:* the slope of the bottom is 0. Then the pole is not simple. Use the list, or multiply and take slopes.

6. **Too few places on the ring.** The count is a whole number, it looks fine, and it is wrong. *How to notice:* look at the largest step of the arrow. Above a quarter turn, double the places. A ring that passes close by a zero needs many places on that side.

7. **"Zero turns" is read as "no zeros".** It means as many zeros as poles. *How to notice:* look for every bottom in the formula, and count the poles inside by hand.

## Your turn

Thirteen problems. The first five train the hand, the next five take you out into the world, and the last three ask for more.

### Warm-up

**1.** Read the tags. Say each time which way you have chosen.

- (a) 1/(z² + 9) at 3i
- (b) (z + 1)/(z(z − 2)) at 0 and at 2
- (c) $$e^{2z}/z^4$$ at 0
- (d) tan z at π/2
- (e) $$z^3e^{1/z}$$ at 0

<details class="check" markdown="1">
<summary>Solution</summary>

(a) *Cover it.* The bottom is (z − 3i)(z + 3i). What you still see is 1/(6i) = **−i/6**.

(b) *Cover it.* At 0 you see 1/(−2) = **−½**. At 2 you see 3/2 = **1.5**.

(c) *Write the list.* The number at z³ of $$e^{2z}$$ is 8/6. Divided by z⁴ it stands at 1/z. So **4/3**. (With slopes: the third slope of $$e^{2z}$$ at 0 is 8, and 8/3! is the same.)

(d) *Top over slope.* sin z/cos z, and the slope of the cosine is −sin z. So sin(π/2)/(−sin(π/2)) = **−1**.

(e) *Write the list.* It is a storm. In $$z^3\cdot\tfrac{1}{n!\,z^n}$$ the power is −1 for n = 4. So 1/4! = **1/24**.

**Check.** (b) Far out the function is about 1/z, so a huge loop brings 2πi · 1. And −½ + 1.5 = 1 ✓.

**Answer:** (a) −i/6. (b) −½ and 1.5. (c) 4/3. (d) −1. (e) 1/24.

</details>

**2.** On a board there are four nails. Their tags are P: 4, Q: −1, R: 2i and S: 0. What does each loop bring?

{% include figure.html name="rs-loops" caption="Four loops on the same board. The arrows show the direction." %}

- (a) the first loop, round P and Q
- (b) the second loop, round R
- (c) the third loop, a figure of eight round P and Q
- (d) the fourth loop, round everything
- (e) A loop brought 14πi. Which way could it have gone?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 2πi · (4 − 1) = **6πi**.

(b) It runs with the clock. −2πi · 2i = **4π**.

(c) P lies on the left of the walk, Q on the right. So 2πi · (4 − (−1)) = **10πi**.

(d) 2πi · (3 + 2i) = **−4π + 6πi**. S has a nail, but nothing hangs on it.

(e) 14πi is 2πi · 7. With 4 and −1 that is 2 · 4 − 1: **twice round P and once round Q**, for instance. (Round S one may go as often as one likes.)

**Check.** (c) A figure of eight is a loop round P to the left and a loop round Q to the right: 8πi + 2πi = 10πi ✓.

**Answer:** (a) 6πi. (b) 4π. (c) 10πi. (d) −4π + 6πi. (e) Twice round P, once round Q.

</details>

**3.** How often does the arrow of the function turn?

- (a) $$f(z) = \tfrac{z^2(z-3)}{(z-1)^3(z+5)}$$ on rings round 0 with the radii 2, 4 and 6
- (b) a polynomial of degree 5 on a huge ring
- (c) $$e^z$$ on a ring round 0 with the radius 100
- (d) f turns three times on a ring and has no pole inside. What about f², and what about 1/f?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Radius 2: the double zero at 0 and the triple pole at 1, so 2 − 3 = **−1**. Radius 4: the zero at 3 comes in, 3 − 3 = **0**. Radius 6: the pole at −5 comes in, 3 − 4 = **−1**.

(b) All five zeros are inside: **5**.

(c) The exponential function is never 0 and has no nail. So **0**, although its arrow turns wildly to and fro on such a ring.

(d) Every zero of f is a double zero of f²: **6**. Every zero of f is a pole of 1/f: **−3**.

**Check.** (a) Far out f is about z³/z⁴ = 1/z, and that turns −1 times ✓.

**Answer:** (a) −1, 0, −1. (b) 5. (c) 0. (d) 6 and −3.

</details>

**4.** *All tags together.* Let the bottom of a fraction have a degree that is larger by at least 2 than that of the top.

- (a) Find the three tags of 1/(z(z − 1)(z + 2)) and add them up.
- (b) Why must the sum be 0?
- (c) For (z + 4)/((z − 1)(z − 2)(z − 3)) somebody finds the tags 2.5, 6 and 3.5. Where is the mistake?
- (d) 1/((z − 1)²(z + 1)) has a double pole at 1. Find its tag without a slope.
- (e) What is the sum for z/((z − 1)(z + 2)), and why?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At 0: 1/(−1 · 2) = −½. At 1: 1/(1 · 3) = ⅓. At −2: 1/(−2 · −3) = ⅙. The sum is **0**.

(b) Walk round all nails on a huge ring with the radius R. There f is at most about 1/R², and the ring is 2πR long. The integral is at most about 2π/R, and it does not depend on R. So it is **0**.

(c) The sum is 12. Cover z − 2: 6/((2 − 1)(2 − 3)) = −6. **A sign was lost at 2.** Now 2.5 − 6 + 3.5 = 0.

(d) At −1 the tag is 1/4. The sum is 0, so at 1 it is **−¼**.

(e) At 1: ⅓. At −2: −2/−3 = ⅔. The sum is **1**. Here the bottom is only one degree higher. Far out the function is about 1/z, and the huge ring brings 2πi.

**Check.** (d) With a slope: the slope of 1/(z + 1) is −1/(z + 1)², and at 1 this is −¼ ✓.

**Answer:** (a) −½, ⅓, ⅙, sum 0. (b) A huge ring brings nothing. (c) At 2 it is −6. (d) −¼. (e) 1.

</details>

**5.** True or false?

- (a) If a loop brings 0, there is no nail inside.
- (b) A simple pole can have the tag 0.
- (c) If f has a zero of order 3 at a, then f′/f has a simple pole there.
- (d) f and f + 5 have the same number of zeros inside a ring.
- (e) On 20 places of a ring all measured steps of the arrow are below 180°. So the count is right.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) **False.** 1/z² is a counterexample. Two tags can also cancel, like 1 and −1.

(b) **False.** Near a simple pole f is its tag divided by z − a. With the tag 0 there would be no pole.

(c) **True.** f′/f is 3/(z − a) and something harmless. The order of the zero becomes the tag, not the order of the pole.

(d) **False.** Take f = z and the ring with the radius 1. z has one zero inside, z + 5 has none. It is true if $$\lvert f\rvert$$ is larger than 5 on the whole ring, by the leash.

(e) **False.** A measured step is *always* at most 180°, because you see only the two directions and not the way between them. Small steps, taken again with twice as many places, make a count trustworthy. A large step makes it worthless.

**Check.** (d) with f = 10z on the same ring: 10 is larger than 5, and 10z + 5 has its zero at −½, inside ✓.

**Answer:** Only (c) is true.

</details>

### In the wild

**6.** The town wants to keep Ari's first bridge. Somebody proposes a damper under the pole, like the one in a car. It pushes against the pole whenever the pole moves. Now the zeros of f are no longer on the real line. Ari finds them with the ring:

| damper | first swing | second swing |
| --- | --- | --- |
| none | 1.938 | 1.989 |
| 0.1 | 1.939 + 0.0065i | 1.989 + 0.0009i |
| 0.3 | 1.947 + 0.0148i | 1.990 + 0.0027i |
| 1 | 1.964 + 0.0105i | 1.994 + 0.0060i |
| 5 | 1.967 + 0.0021i | 2.000 + 0.0020i |

- (a) A swing with the frequency z moves like $$e^{2\pi izt}$$. What does the imaginary part mean? How long does it take until each of the two swings has halved, with the damper 0.3?
- (b) Why does a scan along the real line find nothing now, however fine it is? What does the ring say?
- (c) Why does the second swing hardly care about the damper?
- (d) The damper 5 is the strongest, and it helps less than the damper 1. How can that be?
- (e) Which one of the four should Ari take, if any swing can be started by the walkers? Is there a better place for a damper?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The zeros of f are natural swings. Off the real line they are swings that die away.

(a) Put z = a + bi into the exponent: 2πi(a + bi)t = 2πiat − 2πbt. So the size falls like $$e^{-2\pi bt}$$. It halves after ln 2/(2πb). For b = 0.0148 that is **7.5 seconds**, for b = 0.0027 **41 seconds**.

(b) On the real line f is now a complex number and never 0. It has no sign, so there is no change of sign. *The scan looks along a line on which nothing lies any more.* The ring has a width. It says **2**, as before.

(c) In the second swing the two halves go against each other, and **the pole stands nearly still**. A damper that is not moved takes no energy.

(d) Too strong a damper **holds the pole fast**. Then it does not move either, and takes no energy. The bridge is cut into two separate halves with 1.967 and 2 hertz, and these swing on undisturbed.

(e) Judge by the *worse* of the two swings: 0.0009, 0.0027, 0.0060, 0.0020. The best is **the damper 1**. Its slower swing halves in 18 seconds, and that is still long. A damper in the **middle of each half** would be moved by both swings.

**Check.** (d) The halves are strings between fixed ends. In f only the two sines are left, and they are 0 at 120/61 = 1.967 and at 2 ✓.

**Answer:** (a) It dies away; 7.5 and 41 seconds. (b) No sign off the line; the ring says 2. (c) The pole stands still. (d) It holds the pole fast. (e) The damper 1; better in the middle of each half.

</details>

**7.** A parking meter takes coins of 10, 20 and 50 cents. Eden has to pay 10 euros and wonders in how many ways this can be done, if only the *numbers* of coins matter. Count in units of 10 cents. Then the coins are 1, 2 and 5, and n = 100. The answer is the number at zⁿ in the list of

$$F(z) = \frac{1}{(1-z)(1-z^2)(1-z^5)}$$

- (a) Why? And of which function is it the tag at 0?
- (b) Where are the other nails of this function, and of which order are they? What do all tags give together?
- (c) Find the tag at −1.
- (d) At 1 the tag is −(2n² + 16n + 27)/40. The four remaining tags have the size 0.09 each. How many ways are there for 10 euros?
- (e) And for 20 euros?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A counted list is a function, and one number of a list is a tag.

(a) Each bracket is a geometric series: 1 + z + z² + … for the small coins, 1 + z² + z⁴ + … and 1 + z⁵ + z¹⁰ + … Multiply them. The power zⁿ comes up once for each choice of coins with the total n. To bring this number to 1/z, divide by zⁿ⁺¹. So it is the tag at 0 of $$\tfrac{F(z)}{z^{n+1}}$$.

(b) The bottom is 0 where z = 1, z² = 1 or z⁵ = 1. At **1** all three brackets are 0: order 3. At **−1** and at the **four other fifth roots of 1**: order 1. Far out the function falls quickly, so all tags together give **0**. The number of ways is minus the sum of the tags at these six places.

(c) Cover 1 + z. At −1 you see 1/(2 · 2 · 2) = ⅛, times $$(-1)^{-n-1}$$. For even n the tag is **−⅛**.

(d) (20,000 + 1,600 + 27)/40 + 0.125 = 540.8. The four tags together are at most 0.36. The answer must be a whole number, so it is **541**.

(e) n = 200: (80,000 + 3,200 + 27)/40 + 0.125 = 2,080.8. So **2,081**.

*Nobody has calculated the four small tags.* The nail of the highest order does the work, and rounding does the rest.

**Check.** For n = 10 the formula gives 387/40 + 0.125 = 9.8, so 10. Count: no 50 cents, then 0 to 5 coins of 20: 6 ways. One 50, then 0 to 2: 3 ways. Two 50s: 1 way. Together 10 ✓.

**Answer:** (a) The tag at 0 of F/zⁿ⁺¹. (b) 1 (order 3), −1 and four more (order 1), sum 0. (c) −⅛ for even n. (d) 541. (e) 2,081.

</details>

**8.** On the deck of Gray's cargo ship stand turning towers, 4 metres thick and 25 metres high. The wind blows past, and each tower pulls the ship along. Lesson 16.5 told you a law for this force without a reason. Here is the reason. Write the wind round the tower as w = u − iv, where u and v are its parts to the right and upwards. Far away it is a steady wind U, and near the tower there is a whirl with the circulation Γ (to the left, against the clock):

$$w(z) = U+\frac{\Gamma}{2\pi i\,z}+\frac{c_{-2}}{z^2}+\dots$$

The pressure on the surface adds up to a force with the parts X and Y, on each metre of height (Paul Blasius, 1910):

$$X-iY = \frac{i\rho}{2}\oint w^2\,dz$$

- (a) What is the tag of w²?
- (b) Find X and Y. In which direction does the tower pull?
- (c) The wind has 10 metres a second, and the surface of the tower turns with 20 metres a second. A cubic metre of air weighs 1.2 kilograms. If the air at the surface goes along with it, how large is Γ, and how large is the pull of a tower?
- (d) A wing is no circle. What has to be changed in your calculation?
- (e) What does the result say about the force in the direction of the wind? Do you believe it?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A loop round something, and a list with negative powers. Only one number survives.

(a) Square the list and collect what stands at 1/z. Only the first two terms can give it: 2 · U · Γ/(2πi) = **UΓ/(πi)**.

(b) The loop gives 2πi · UΓ/(πi) = 2UΓ. So X − iY = iρUΓ, and **X = 0, Y = −ρUΓ**. The pull is *across* the wind. If the tower turns against the clock and the wind goes to the right, it pulls downwards in the drawing, to the side where the surface runs *with* the wind.

(c) Once round, 2π · 2 metres with 20 metres a second: Γ = **251 m²/s**. The pull is 1.2 · 10 · 251 = 3,016 newtons per metre, and for 25 metres **75,000 newtons**, as much as the weight of 7.7 tonnes. A real tower gets less, because the air slips and escapes over the end.

(d) **Nothing.** Another shape changes $$c_{-2}$$, $$c_{-3}$$ and so on. They never reach the number at 1/z.

(e) X = 0, so the wind would not push at all. Everybody who has held an umbrella knows better. The model leaves out that air is sticky and tears off behind the body. *The mathematics is right, and the picture of the air is too simple.*

**Check.** Where the surface runs with the wind, the air is faster and the pressure lower. So the tower must be pulled to that side ✓.

**Answer:** (a) UΓ/(πi). (b) X = 0, Y = −ρUΓ, across the wind. (c) 251 m²/s and 75,000 newtons. (d) Nothing. (e) No push at all; air is not that simple.

</details>

**9.** Onni bakes flat bread on a stone, 3 centimetres thick. At time 0 the lower side is put on a hot plate. When is the upper side hot? Heat needs a time T = L²/D to feel its way through a layer of the thickness L. For this stone T is 12.5 minutes. Let the plate have the temperature 1 and the stone 0 at the start. The upper side loses hardly any heat. Then the transform of its temperature is

$$F(s) = \frac{1}{s\,\cosh\sqrt{sT}}$$

- (a) Where are the nails? (Lesson 7.8: cosh iy = cos y.) Does the root make a seam?
- (b) Find the tags of $$e^{st}F(s)$$ at 0 and at the others.
- (c) Write down the first three terms of the temperature. How warm is the upper side after T/2 and after T?
- (d) When does it reach 90 per cent? And with a stone of 6 centimetres?
- (e) At t = 0 the terms must add up to 0. Do they?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A transform and the way back. The motion is the sum of its tags, and here there are endlessly many of them.

(a) One is at **0**. The others are where the cosine is 0, that is √(sT) = iβ with β = (n + ½)π. So **s = −β²/T**, all on the negative real line. There is no seam: cosh has only even powers, and in cosh √(sT) no root is left.

(b) At 0: cover s, and cosh 0 = 1. The tag is **1**. At the others take top over slope. The bottom is q = s cosh √(sT). Where cosh is 0, only one part of the slope is left:

$$\begin{aligned} q' &= s\,\sinh\sqrt{sT}\cdot\frac{T}{2\sqrt{sT}} \\[4pt] &= \tfrac12\sqrt{sT}\,\sinh\sqrt{sT} \end{aligned}$$

With √(sT) = iβ and sinh iβ = i sin β this is −½β sin β, and sin β is +1 or −1 in turn. So the tags are $$-\tfrac{2}{\beta\sin\beta}\,e^{-\beta^2t/T}$$, that is **−4/π, +4/(3π), −4/(5π)** and so on, times the exponential function.

(c) With τ = t/T:

$$\begin{aligned} u = 1 &- 1.273\,e^{-2.47\tau} \\[4pt] &+ 0.424\,e^{-22.2\tau}-\dots \end{aligned}$$

After T/2: 1 − 0.371 + 0.000 = **63 per cent**. After T: 1 − 0.108 = **89 per cent**.

(d) The later terms are long gone. 1.273 · $$e^{-2.47\tau}$$ = 0.1 gives τ = 1.03, so **12.9 minutes**. Twice as thick means four times the time: **52 minutes**.

(e) They give 1 − (4/π)(1 − ⅓ + ⅕ − …), and the bracket is π/4 (lesson 11.6). So **yes, 0** ✓. But one needs very many terms for it. At the start all nails count, and later only the one nearest to 0.

**Check.** The curve must begin *slowly*, because the heat is not there yet. At τ = 0.1 three terms give 1 − 0.995 + 0.046 = 0.051 ✓.

**Answer:** (a) 0 and −(n + ½)²π²/T; no seam. (b) 1, then −4/π, 4/(3π), −4/(5π) and so on. (c) 63 and 89 per cent. (d) 12.9 and 52 minutes. (e) Yes.

{% include figure.html name="rs-stone" caption="The temperature of the upper side. The broken curve uses only the nail at 0 and the one nearest to it. After a fifth of T nobody can tell them apart." %}

</details>

**10.** Every minute a small cable car leaves, with 4 seats. On average 3 people come in a minute, at random. Indy wants to know how often somebody is left behind. Let $$p_n$$ be the chance that n people stand there when a car comes, and put all these chances into one function:

$$P(z) = p_0+p_1z+p_2z^2+\dots$$

In a minute k people come with the chance $$\tfrac{3^k}{k!}e^{-3}$$ (lesson 14.3). Put into one function in the same way, these chances give $$A(z) = e^{3(z-1)}$$. Four get in, new ones arrive, and in the long run the chances stay the same. This gives

$$P(z)\,\left(z^4-A(z)\right) = A(z)\,Q(z)$$

$$\begin{aligned} Q(z) = {} & p_0(z^4-1)+p_1(z^4-z) \\ & +p_2(z^4-z^2)+p_3(z^4-z^3) \end{aligned}$$

One equation for four unknown chances. It looks hopeless.

- (a) Show with the leash that z⁴ − A(z) has exactly four zeros inside the ring with the radius 1.05.
- (b) At these places Q must be 0 as well. Why?
- (c) The four zeros are 1, −0.360 and −0.129 ± 0.409i. So Q(z) = C (z − 1)(z³ + 0.619z² + 0.277z + 0.066). From P(1) = 1 one finds C = 0.510. Read off $$p_0$$ to $$p_3$$.
- (d) Nobody is there after a car has left and nobody comes: $$p_0 = e^{-3}(p_0+p_1+p_2+p_3+p_4)$$. How often is somebody left behind?
- (e) What happens to C if 4 people come in a minute, and what does it mean?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** An unknown function that must not be infinite. So the zeros of its bottom must be zeros of its top, and *how many* there are decides whether that is enough.

(a) On the ring $$\lvert z⁴\rvert$$ = 1.05⁴ = 1.216. And $$\lvert A(z)\rvert$$ = $$e^{3(x-1)}$$, where x is the real part. That is largest at z = 1.05, namely $$e^{0.15} = 1.162$$. The leash is shorter than the distance everywhere, and z⁴ has a fourfold zero inside. So there are **4** zeros.

(b) P is a sum of chances. In the disc with the radius 1 its size is at most $$p_0+p_1+\dots = 1$$. It cannot be infinite. The left side is 0 at each zero of the bracket, and A is never 0. **So Q is 0 there.**

(c) Multiply out: (z − 1)(z³ + 0.619z² + 0.277z + 0.066) = z⁴ − 0.381z³ − 0.342z² − 0.211z − 0.066. In Q the number at $$z^n$$ is $$-p_n$$. Times 0.510:

$$\begin{aligned} p_0 &= 0.034 & p_1 &= 0.108 \\ p_2 &= 0.174 & p_3 &= 0.194 \end{aligned}$$

(d) $$p_0e^3$$ = 0.0338 · 20.09 = 0.678 is the chance for at most 4 people. In all other minutes somebody stays behind: **32 per cent**. And this although the cars have a third more seats than are needed.

(e) Near z = 1 the bracket is about (4 − 4)(z − 1), so its slope is 0. P(1) = 1 then forces C = 0, and **all chances become 0**. There is no long run. The queue gets longer and longer.

**Check.** The number at z⁴ in Q is $$p_0+p_1+p_2+p_3$$ = 0.510, and it must be C ✓.

**Answer:** (a) 1.216 > 1.162, so 4. (b) P is finite there. (c) 0.034, 0.108, 0.174, 0.194. (d) In 32 per cent of the minutes. (e) C = 0; the queue grows without end.

{% include figure.html name="rs-queue" caption="The four zeros of z⁴ − A(z) inside the ring. One of them is always at 1." %}

</details>

### Stretch

**11.** *Quiet places.* In a duct lie n long parallel cables, all with the same current in the same direction. Round a cable at a the magnetic field has the size 1/$$\lvert z-a\rvert$$, and it adds up like arrows. Up to a factor, and up to a mirror, the total field at z is

$$\frac{1}{z-a_1}+\frac{1}{z-a_2}+\dots+\frac{1}{z-a_n}$$

- (a) Let p be the polynomial with the zeros $$a_1, \dots, a_n$$. Show that the sum is p′/p.
- (b) How many places without a field are there?
- (c) Three cables lie at 0, 6 and 2 + 4i. Find the equation for the quiet places. The solutions are 3.88 + 0.97i and about 1.46 + 1.70i. Check them with the sum and the product.
- (d) Show that no quiet place can lie outside of the triangle of the three cables.
- (e) Now there are two cables, one there and one back. Where is the field 0? Why does one twist them together?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) p = (z − a₁)(z − a₂)…(z − aₙ). The slope of a product as a share of the product is the sum of the shares of its factors (lesson 9.6), and the share of z − a is 1/(z − a). This is Step 3, once for each zero.

(b) The field is 0 where p′ is 0 and p is not. p′ has the degree n − 1, so there are **n − 1**, if all cables lie at different places. (A double one counts twice.)

(c) p = z(z − 6)(z − 2 − 4i) = z³ − (8 + 4i)z² + (12 + 24i)z. So

$$3z^2-(16+8i)z+12+24i = 0$$

The sum must be (16 + 8i)/3 = 5.33 + 2.67i, and it is 5.34 + 2.67i ✓. The product must be 4 + 8i. (3.88 + 0.97i)(1.46 + 1.70i) = 4.02 + 8.01i ✓.

(d) If z lies outside, there is a line between z and the triangle. Seen from z, *all* cables lie on one side of this line. The arrows from the cables to z all have a part that points away from the line. Such arrows cannot add up to 0. And 1/(z − a) is the mirror image of an arrow in the direction of z − a, so the same holds for the sum.

(e) 1/(z − a) − 1/(z + a) = 2a/(z² − a²). The top is never 0. **Nowhere.** But far away it falls like 1/z² and not like 1/z, and the smaller a is, the less remains. *Two cables close together, one there and one back, hide each other.* Twisting them also changes the sign of the rest again and again along the way.

**Check.** (b) for two equal cables at ±a: 2z/(z² − a²), and the one quiet place is in the middle ✓.

**Answer:** (b) n − 1. (c) 3z² − (16 + 8i)z + 12 + 24i = 0. (e) Nowhere; close together they cancel.

{% include figure.html name="rs-cables" caption="Three cables and the two places without a field. Both lie inside the triangle." %}

(That the zeros of p′ lie inside the polygon of the zeros of p is the theorem of Gauss and Lucas.)

</details>

**12.** *Nervous zeros.*

- (a) How many zeros of z⁴ − 6z + 3 lie in the disc with the radius 2?
- (b) And how many in the disc with the radius 1? How many in between?
- (c) f has a simple zero at a. A small number ε is added to f. Where does the zero go, roughly?
- (d) The same question for a double zero, with f = z². Compare for ε = 0.000001.
- (e) Between Ari's two frequencies f is nearly −0.053 + 80 (z − 1.963)². Where do the zeros go if 0.1 has to be added to f? Why did the scan have to fail there of all places?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) On the ring $$\lvert z⁴\rvert$$ = 16. The rest is at most 6 · 2 + 3 = 15, a shorter leash. z⁴ has four zeros inside, so **4**.

(b) On the ring with the radius 1 the largest is 6z, with the size 6. The rest is at most 1 + 3 = 4. −6z has one zero inside, so **1**. Then **3** are in between. *You may choose the walker anew for every ring.*

(c) Near a the function is f′(a)(z − a). So f′(a)(z − a) + ε = 0, and the zero moves by about **−ε/f′(a)**. The step is as small as the disturbance.

(d) z² + ε = 0 gives z = ±i√ε. For ε = 10⁻⁶ the double zero splits, and each half moves by **0.001**, a thousand times ε. *A double zero is nervous.*

(e) 80 (z − 1.963)² = 0.053 − 0.1 = −0.047, so z = **1.963 ± 0.024i**. Two zeros close together are nearly a double zero. Between them f hardly gets below 0, so a scan needs very small steps, and the smallest error of the formula lifts the curve off the line. The ring is not nervous, because it asks for both together.

**Check.** (a), (b) The zeros are 0.51, 1.60 and −1.06 ± 1.59i. Their sizes are 0.51, 1.60, 1.91 and 1.91 ✓.

**Answer:** (a) 4. (b) 1 and 3. (c) −ε/f′(a). (d) ±i√ε, a thousand times as far. (e) 1.963 ± 0.024i.

</details>

**13.** *Uma's list in one line.* In the last lesson the lead y of a planet was given by y = e cos y, and the numbers of its list, e − e³/2 + 13e⁵/24 − …, came from much comparing. Now read them off.

- (a) The number $$c_n$$ at eⁿ is the tag of which function of e?
- (b) Walk with e once round a small ring. y/eⁿ comes back to its value. Show from this that

$$c_n = \frac1n\cdot\frac{1}{2\pi i}\oint\frac{dy}{e^n}$$

- (c) While e goes round 0, y does the same. Use y as the letter, with e = y/cos y. Which number of which list is $$n\,c_n$$?
- (d) Find $$c_3$$ and $$c_5$$.
- (e) T = z $$e^T$$ is an equation of the same kind. It counts family trees. Find all its numbers at once. How far does its list reach?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Of **y/eⁿ⁺¹** at e = 0.

(b) The slope of y e⁻ⁿ is y′e⁻ⁿ − n y e⁻ⁿ⁻¹. Around the loop the slope of something brings 0. So the loop of n y e⁻ⁿ⁻¹ equals the loop of y′e⁻ⁿ, and y′ de = dy. Divide by n and by 2πi ✓.

(c) 1/eⁿ = (cos y)ⁿ/yⁿ. So $$n\,c_n$$ is the tag of this function of y at 0, that is **the number at yⁿ⁻¹ in the list of (cos y)ⁿ**.

(d) n = 3: in (1 − y²/2 + …)³ the number at y² is −3/2. So $$c_3$$ = **−½** ✓. n = 5: in (1 − y²/2 + y⁴/24)⁵ the number at y⁴ is 5/24 + 10 · ¼ = 65/24. So $$c_5$$ = **13/24** ✓.

(e) Here z = T/$$e^T$$, and 1/zⁿ = $$e^{nT}/T^n$$. The number at Tⁿ⁻¹ in $$e^{nT}$$ is nⁿ⁻¹/(n − 1)!. Divide by n: **nⁿ⁻¹/n!**, that is 1, 1, 3/2, 8/3, … The nail is where T $$e^{-T}$$ has the slope 0: at T = 1, so z = 1/e. The list reaches up to **0.368**.

**Check.** T = z + z² + 1.5z³ in $$z\,e^T$$: $$e^T$$ = 1 + T + T²/2 = 1 + z + (1 + ½)z² + …, times z ✓.

**Answer:** (a) y/eⁿ⁺¹. (c) The number at yⁿ⁻¹ of (cos y)ⁿ. (d) −½ and 13/24. (e) nⁿ⁻¹/n!, up to 1/e.

(This is the series of Lagrange from 1770. It needs the certainty that a small ring in the plane of e belongs to exactly *one* solution y. That is where Rouché needed the leash, in the paper of 1862.)

</details>

## In a paper

Eric Polizzi, "A Density Matrix-based Algorithm for Solving Eigenvalue Problems", arXiv 0901.2665, 2009. It was printed in Physical Review B 79, article 115112. Quotes and page numbers follow the arXiv version.

**The task.** What does a tube of carbon atoms do with electricity? That depends on the energies that its electrons may have. They are the eigenvalues of a matrix A with 12,450 rows, and one only needs those in a certain range, a few hundred, together with their eigenvectors. (In the paper the equation is Ax = λBx, with a second matrix B. Read B as the identity at first.) The usual methods find one eigenvector after the other, and each new one must be kept away from all earlier ones. That gets slower and slower.

**The idea.** Look at the matrix

$$G(Z) = (Z\,B-A)^{-1}$$

It does not exist when Z is an eigenvalue. *So as a function of Z it has nails, and they sit exactly at the energies.* What hangs on their tags is not a number but a matrix. For a symmetric A it is $$x\,x^T$$, where x is the eigenvector with the length 1. Now walk a loop round the wanted range:

$$\frac{1}{2\pi i}\oint G(Z)\,dZ = \sum_{\text{inside}}x\,x^T$$

This matrix is a gate. Send any vector through it, and only the parts along the *wanted* eigenvectors come out (lesson 12.13). Send a handful of random vectors through it, and what comes out spans the wanted space. There the large problem has become a small one. The author named the method FEAST.

**Count along.** Take A with the rows (2, 1) and (1, 2). Its eigenvalues are 1 and 3. The inverse of ZI − A is

$$\frac{1}{(Z-1)(Z-3)}\begin{pmatrix} Z-2 & 1 \\ 1 & Z-2 \end{pmatrix}$$

Cover Z − 3 and put in 3. The tag is ½ in all four places. Send the vector (1, 0) through this gate, and (½, ½) comes out. That is the direction of the eigenvector (1, 1) ✓. And the trace of the tag is ½ + ½ = 1: *the trace of the gate counts how many eigenvalues are inside.* That is Step 4 again, in the clothes of a matrix.

In practice the loop is a sum over a few places. The paper uses a half circle with only eight of them. (For real matrices the lower half is the mirror image.) What does this rough gate do with an eigenvalue at the distance t from the middle, if the radius is 1?

{% include figure.html name="rs-gate" caption="What the eight places make of an eigenvalue at the distance t. An exact loop would give 1 up to the ring, and then 0." %}

At t = 1.3 only 0.00085 is left, and at t = 2 no more than 0.00002. On the ring itself it is ½. So the gate is a little blurred at its posts, and that is why the author sends more vectors through than there are wanted ones, and sends the result through once more.

Look at the paper's Table II. For 100 wanted states the error of the sum of the eigenvalues is $$3.0\cdot10^{-6}$$ after the first loop and $$2.9\cdot10^{-12}$$ after the second. A factor of a million, each time. The error of an eigenvalue is about the square of the error of its vector. So the vectors get better by a factor of a thousand with each loop, and that is just what the gate does with a state at 1.3.

**Work it.** Page 3 brings the loop into the form for a computer. The paper writes $$\mathbf G^\dagger$$ for the mirrored and flipped matrix, and ℑ for the imaginary part:

$$\begin{aligned} \rho &= -\frac{1}{2\pi i}\int_{C^+}dZ\,\{G(Z)-G^\dagger(Z)\} \\[8pt] Q &= -\sum_{e}\tfrac12\,\omega_e\,\Re\{r\,e^{i\theta_e}\,G(Z_e)\,Y\} \end{aligned}$$

Here ρ is the gate, and Q is what comes out when Y is sent through. C⁺ is the upper half circle, walked from left to right. The weights $$\omega_e$$ add up to 2, and $$Z_e$$ is the middle plus $$r\,e^{i\theta_e}$$. Test both with the smallest matrix there is: *one* row, A = 0, B = 1, Y = 1, the middle 0 and r = 1. What must come out, and what does?

<details class="check" markdown="1">
<summary>Solution</summary>

The only eigenvalue is 0, it lies in the middle, and its vector is 1. So **ρ and Q must be 1**.

*The sum.* G(Z) = 1/Z. So $$e^{i\theta}G(Z_e)$$ is $$e^{i\theta}\,e^{-i\theta}$$ = 1 at every place. The sum of ½ω over all places is 1, and with the sign in front Q = **−1**.

*The integral.* Put Z = $$e^{i\theta}$$, with θ from π down to 0. Then G − G† = $$e^{-i\theta}-e^{i\theta}$$ = −2i sin θ, and dZ = i $$e^{i\theta}$$ dθ. The product is 2 sin θ $$e^{i\theta}$$ dθ, so

$$\begin{aligned} \int_\pi^0 & 2\sin\theta\,(\cos\theta+i\sin\theta)\,d\theta \\[4pt] &= 0-i\pi \end{aligned}$$

Times −1/(2πi) this is **½**.

Both are wrong, and in different ways. Where does it come from? The lower half circle is the mirror image of the upper one. There not only G is mirrored, but the step dZ as well. The curly bracket must read $$G\,dZ-G^\dagger\,\overline{dZ}$$. Then the integral is −2πi, and ρ = 1 ✓. And if you put $$dZ = i\,r\,e^{i\theta}d\theta$$ with θ = −(π/2)(x − 1) into it, two minus signs meet, and the sum gets a **plus**.

**Check.** On the real line the gate of the figure was calculated with a plus. At t = 0 it gives 1.000 ✓.

**Answer:** Both must be 1. The printed sum gives −1, the printed integral ½.

</details>

**What came out.** With eight places the new method needed 7.8 seconds for 100 states and 58 seconds for 800. The older method that it was compared with needed 12.2 and 213. The matrices for the eight places have nothing to do with each other, so eight computers can work at the same time. The method has become a program that is widely used, and it bears the same name.

**Read closely.** Three things.

*A mistake that no run can find.* The wrong sign stands in the formula and again in the listing of the program, "compute Q = Q − …". And yet all results in the tables are right. How can that be? The program uses Q only as a set of directions, and −Q has the same directions as Q. In the small problem Q appears twice in each product, and (−1)² = 1. *A test of the program says nothing about this formula.* But if you take the formula for another purpose, to count states with the trace, you get −100 instead of 100. Test a formula by itself, with the smallest case that you can do in your head.

*What must be known before.* The listing begins with "Select M₀ > M random vectors". M is the number of wanted states. But how should one know it, before one has found them? The paper takes it as known. You have a tool for it: the loop that counts.

*A fair comparison.* In Table IV the author puts 8 copies of the tube side by side. The matrix is 8 times as large, and 8 times as many states are wanted. The time goes from 7.8 to 523 seconds, that is times 67. The text calls this "linear scalability performances with the size of the system and the number of eigenpairs". Linear in *both*, then, and together 8 · 8 = 64 ✓. For the older method the factor is 450. Always calculate such a factor yourself, and ask what it should have been.

**Four things for a reader.**

- Put the smallest possible case into every formula: one row, one place, one particle. It takes two minutes.
- If a formula comes in several steps, test each line. Here two neighbouring lines were wrong in different ways, and the program after them was right.
- Ask what a result does *not* depend on. Mistakes in such things survive every test.
- If an algorithm needs a number that belongs to the answer, look for the sentence that says where it comes from.

## In code

Optional. Nothing later depends on it.

`turns` counts the turns of the arrow. `sums` takes the mean of f′/f, and of f′/f times the distance from the middle, and so on. `gate` is the paper's half circle with eight places.

```python
"""Count the zeros of a function inside a ring, and find them."""
import cmath
import math

PI = math.pi


def bridge(z):
    """It is 0 where Ari's bridge can swing by itself (z in hertz)."""
    pole = cmath.sin(PI * z / 2) * cmath.sin(61 * PI * z / 120)
    return cmath.sin(121 * PI * z / 120) + 192 / (PI * z) * pole


def ring(middle, radius, places):
    steps = [cmath.exp(2j * PI * k / places) for k in range(places)]
    return [(middle + radius * u, radius * u) for u in steps]


def turns(f, middle, radius, places):
    """Full turns of the arrow f(z), and the largest step in degrees."""
    values = [f(z) for z, _ in ring(middle, radius, places)]
    steps = [cmath.phase(b / a)
             for a, b in zip(values, values[1:] + values[:1])]
    return round(sum(steps) / (2 * PI)), math.degrees(max(map(abs, steps)))


def sums(f, middle, radius, places, powers=3, h=1e-5):
    """How many zeros, their sum, the sum of their squares, ...

    Everything is measured from the middle of the ring.
    """
    total = [0] * powers
    for z, u in ring(middle, radius, places):
        share = (f(z + h) - f(z - h)) / (2 * h) / f(z)
        for n in range(powers):
            total[n] += share * u**(n + 1) / places
    return [t.real for t in total]


HALF = [(0.183434642495649, 0.362683783378361),
        (0.525532409916328, 0.313706645877887),
        (0.796666477413626, 0.222381034453374),
        (0.960289856497536, 0.101228536290376)]


def gate(t):
    """What the paper's eight places make of an eigenvalue at t radii."""
    total = 0
    for x, weight in HALF + [(-x, w) for x, w in HALF]:
        u = cmath.exp(-1j * PI / 2 * (x - 1))
        total += weight / 2 * (u / (u - t)).real
    return total


if __name__ == "__main__":
    print("scan ", *(f"{bridge(1.6 + k / 10).real:6.2f}" for k in range(9)))

    print("\nplaces turns largest step   how many")
    for n in (3, 4, 5, 6, 8, 12, 16):
        count, step = turns(bridge, 2, 0.4, n)
        many = sums(bridge, 2, 0.4, n)[0]
        print(f"{n:4} {count:6} {step:9.0f} {many:14.5f}")

    many, first, second = sums(bridge, 2, 0.4, 32)
    product = (first**2 - second) / 2
    root = math.sqrt(first**2 / 4 - product)
    print(f"\nzeros at {2 + first / 2 - root:.4f}"
          f" and {2 + first / 2 + root:.4f}")

    print("\nthe gate of the paper")
    for t in (0, 0.5, 0.9, 1, 1.1, 1.3, 2):
        print(f"{t:4} {gate(t):10.5f}")
```

It prints:

```text
scan   11.49   5.97   2.22   0.28   0.05   1.32   3.75   6.96  10.51

places turns largest step   how many
   3     -1       135        1.98590
   4      0       157        1.99467
   5      2       161        1.99945
   6      2       135        1.99978
   8      2       102        1.99999
  12      2        68        2.00000
  16      2        52        2.00000

zeros at 1.9379 and 1.9892

the gate of the paper
   0    1.00000
 0.5    1.00002
 0.9    1.02107
   1    0.50000
 1.1   -0.02320
 1.3    0.00085
   2   -0.00002
```

The first line is Ari's scan, and every value is positive. In the table the turns are a whole number from the start, right or wrong. The mean comes to 2 from below, and it shows how good it is.

**Your turn.** Sixty equal weights hang in a row between springs. The function `chain` below is 0 at the squares of their natural frequencies, and these are known exactly. Count how many lie between 0.5 and 1.5. How many places does the ring need?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def chain(n):
    """Zero at the eigenvalues of n equal weights between springs."""
    def f(z):
        before, now = 1, z - 2
        for _ in range(n - 1):
            before, now = now, (z - 2) * now - before
        return now
    return f


n, low, high = 60, 0.5, 1.5
exact = [2 - 2 * math.cos(k * PI / (n + 1)) for k in range(1, n + 1)]
print("really inside:", sum(low < e < high for e in exact))
print("places turns largest step   how many")
for places in (6, 12, 16, 24, 48, 96, 192):
    count, step = turns(chain(n), 1, 0.5, places)
    many = sums(chain(n), 1, 0.5, places)[0]
    print(f"{places:4} {count:6} {step:9.0f} {many:14.5f}")
```

```text
really inside: 11
places turns largest step   how many
   6     -1       130      -27.38156
  12      3       152       -7.51459
  16     -1       179       -2.67609
  24     -1       175        2.11426
  48     11       129        6.84733
  96     11        77        9.15758
 192     11        78       10.27569
```

With 24 places the count is −1, and there are no poles at all. The arrow turns faster than you look (lesson 17.7). From 48 places on the count is right. But the mean is still far from a whole number, even with 192 places. It says that some zeros sit close to the ring. Then a small error of the formula could push one of them across. *The turns give the number, and the mean tells you how much to trust the border.*

</details>
