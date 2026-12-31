---
title: "Taylor and Laurent Series"
description: "A planet clock uses a list of numbers that works for Mars and for Mercury. For a comet the same list gives nonsense, and every further number makes it worse. Yet nothing special happens to an orbit between the two. The answer sits at an eccentricity that no planet can have, an imaginary one. You learn to get the list of a function from a ring, to see how far a list reaches without calculating one number of it, to write lists that run in both directions round a nail, and to tell three kinds of nails apart. Then the nail helps you: it counts the ways a race can end, heats a row of houses, says when a tiny mirror snaps, finds the temperature at which a magnet dies, and rescues the comet."
level: Advanced
time: 5 h
math: true
prereqs:
  - /math/complex-analysis/cauchys-integral-formula/
  - /math/series-and-approximation/power-series/
next:
  - /math/complex-analysis/residues/
---

## The problem

Uma is building a planet clock for a school. Lamps on a wall show where the planets stand at this hour. Behind the wall sits a small chip that can do little more than add and multiply.

A planet does not move evenly. Near the Sun it hurries, and far away it dawdles. So Uma needs to know how far the planet is *ahead* of a body that moves evenly. The chip calculates this lead for Kepler's angle E of lesson 8.5, which has its corner in the middle of the orbit and not at the Sun. (Seen from the Sun the lead is larger, on a nearly round orbit about twice as large. But who knows E finds the place of the planet with a little geometry.) A quarter of a planet's year after the place nearest to the Sun, this lead y = E − M obeys a short equation:

$$y = e\cos y$$

It is Kepler's equation from lesson 8.5, at one special time. Here e is not the number 2.718. It is the eccentricity of the orbit (lesson 5.12): 0 for a circle, near 1 for a long, thin ellipse. The lead y is an angle in radians.

{% include figure.html name="ls-orbits" caption="Three orbits with the eccentricities 0.2, 0.5 and 0.7. The Sun is not in the middle." %}

For a chip a *list* is best. Write y as a polynomial in e that never ends, and compare the two sides power by power (lesson 11.3). This has to be done only once, for all planets together:

$$\begin{aligned} y = e &- \frac{e^3}{2} + \frac{13\,e^5}{24} \\[6pt] &- \frac{541\,e^7}{720} + \frac{9509\,e^9}{8064} - \dots \end{aligned}$$

Uma tries it. In the last row stands the true value.

| terms | e = 0.2 | e = 0.5 | e = 0.7 |
| --- | --- | --- | --- |
| 1 | 0.200 | 0.500 | 0.700 |
| 2 | 0.196 | 0.438 | 0.529 |
| 3 | 0.196 | 0.454 | 0.620 |
| 6 | 0.196 | 0.450 | 0.566 |
| 14 | 0.196 | 0.450 | 0.572 |
| 30 | 0.196 | 0.450 | 0.561 |
| 60 | 0.196 | 0.450 | 0.369 |
| true | 0.196 | 0.450 | 0.584 |

For Mars (0.09) and Mercury (0.21) three terms are enough. For 0.5 it takes a few more. But for 0.7 the list never arrives. With more and more terms it gets *worse*. And for Halley's comet, with e = 0.967, thirty terms give a lead of −5.6 million.

{% include figure.html name="ls-runaway" caption="The value of the list after 1, 2, 3 and more terms. For e = 0.5 it settles. For e = 0.7 it seems to settle, and then it swings wider and wider." %}

What is wrong with 0.7? *Nothing happens there.* The orbit is a little longer than at 0.6, and that is all. As e goes from 0 to 1, the true lead rises smoothly from 0 to 0.739. There is no jump, no corner and no pole. The list knows this curve down to its last digit. Still, somewhere between 0.6 and 0.7 it loses it.

**Where exactly does the list break down, and what stops it?**

Astronomers had this question long before Uma. Laplace found the border from the numbers, at about 0.66. The reason came from the tool of the last two lessons, and that was no accident. Cauchy presented his formula in Turin in 1831, in a paper about the motion of the planets.

## Building the idea

### Step 1: A list from a ring

In lesson 11.3 you found lists by comparing the two sides. Here is another way. It tells you at the same time how far the list reaches.

Let f have a slope everywhere in a disc round 0. Take a ring in this disc, with the radius r, and a place a inside the ring. The rim knows everything:

$$f(a) = \frac{1}{2\pi i}\oint\frac{f(z)}{z-a}\,dz$$

On the right side a stands in one place only, in the small fraction 1/(z − a). And a is nearer to 0 than every z on the ring. So a/z is smaller than 1 in size, and then you know what to do. It is the list from which most others are made:

$$\begin{aligned} \frac{1}{z-a} &= \frac1z\cdot\frac{1}{1-\frac az} \\[6pt] &= \frac1z+\frac{a}{z^2}+\frac{a^2}{z^3}+\dots \end{aligned}$$

Put this into the formula and take one term after the other. The powers of a come out in front, and a list is born:

$$\begin{aligned} f(a) &= c_0+c_1a+c_2a^2+\dots \\[6pt] c_n &= \frac{1}{2\pi i}\oint\frac{f(z)}{z^{n+1}}\,dz \end{aligned}$$

You have met these integrals. In the last lesson they were the slopes of f, divided by n!. So this is the Taylor series of lesson 11.4. But now we know more than there. **A function that has a slope everywhere in a disc *is* a polynomial that never ends, in the whole disc.**

(On the real line that is not true. Problem 12 of lesson 11.4 showed a curve that has all slopes and is not equal to its Taylor series. It comes back in Problem 10.)

Now make the ring larger. The numbers $$c_n$$ do not change, because a ring may be moved as long as it meets no nail. And with every larger ring the formula holds for more places a. So the list goes on working until the ring touches the first nail.

And one step further? Then it cannot work. A power series has a slope everywhere inside its disc (lesson 11.3). If it worked in a larger disc, it would give f a slope at the nail, and the nail would be no nail.

$$\boxed{\;R = \text{distance to the nearest nail}\;}$$

Lesson 11.3 told you this rule and owed you the reason. Here it is, and it is only the geometric series, put into Cauchy's formula. (Nails that hold nothing do not count here. $$\tfrac{\sin z}{z}$$ has no value at 0, but it gets one from its list, and nothing stops the ring there. Step 4 comes back to this.)

Nothing is special about 0. Round another middle b the list runs in powers of z − b, and R is the distance from b.

### Step 2: The nail of the planets

Where is the nail of y? No formula gives y from e. But the other way round it is easy:

$$e = \frac{y}{\cos y}$$

This is an ordinary function with a slope. When is it a problem to read such a function backwards? Where its slope is 0. There a small step in y changes e by almost nothing, so a small step in e means a huge step in y (lesson 3.5 had the picture: the top of a hill, read backwards). The slope of y/cos y is 0 where

$$\cos y+y\sin y = 0$$

Look for it on the real line. For a y between −π/2 and π/2 the cosine is positive, and y sin y is not negative. So the sum is never 0. *That is why the curve is so smooth.*

Now look off the line. Put y = it. Lesson 7.8 has cos(it) = cosh t and sin(it) = i sinh t, so the equation becomes cosh t − t sinh t = 0, or

$$t\tanh t = 1$$

A few steps on the calculator give t = 1.1997. And e?

$$e = \frac{it}{\cosh t} = \mathbf{0.6627}\,i$$

**The nail sits at an eccentricity of 0.6627i.** No planet will ever have it. A second nail sits at −0.6627i, because everything is symmetric. Both are at the distance 0.6627 from 0, and this is the border that Laplace had found. (The equation has more solutions, but they are real and lie outside −π/2 to π/2. The first are y = ±2.80, with e = ∓2.97. That is farther out, so they do not decide.)

{% include figure.html name="ls-nails" caption="The plane of all eccentricities. The planets live on the short piece from 0 to 1. The disc of the list ends at two nails above and below." %}

Look at the picture for a moment. For the comet with e = 0.7 nothing goes wrong *at* 0.7. It lies outside a disc, and the size of this disc is decided at two places where there are no comets.

{% include viz.html type="function-plot" family="nails" caption="Choose a function, a middle and a ring. The values on the ring give a list, and the shaded places are those where the list gives the right value, up to 1 per cent." %}

*Try it:* start with 1/(1 + z²), 4 terms on each side, and the ring round 0. Add terms and watch the shaded place grow into a disc. What stops it? Then move the middle to the right. After that take "e to the z, divided by z²" and see what the list needs now.

### Step 3: A nail in the middle

Sometimes the nail sits exactly where you want to have the middle. The function $$\tfrac{e^z}{z^2}$$ has no value at 0, so it has no list there of the usual kind. But round the nail there is a ring-shaped region without nails. That is enough.

Take a place a in it and *two* rings: a large one outside a and a small one inside. Between the two rings there is only the nail at a. So by the rule of the small rings (lesson 18.4)

$$\begin{aligned} f(a) = {} & \frac{1}{2\pi i}\oint_{\text{large}}\frac{f(z)}{z-a}\,dz \\[6pt] & - \frac{1}{2\pi i}\oint_{\text{small}}\frac{f(z)}{z-a}\,dz \end{aligned}$$

{% include figure.html name="ls-rings" caption="A nail in the middle and a place a between two rings. On the large ring z is farther out than a. On the small ring it is nearer." %}

On the large ring everything goes as before. It gives c₀, c₁a, c₂a² and so on. On the small ring z is *nearer* to 0 than a. Now z/a is the small number, and you turn the fraction round:

$$\begin{aligned} -\frac{1}{z-a} &= \frac1a\cdot\frac{1}{1-\frac za} \\[6pt] &= \frac1a+\frac{z}{a^2}+\frac{z^2}{a^3}+\dots \end{aligned}$$

These are *negative* powers of a. Together you get a list that runs in both directions:

$$\boxed{\begin{aligned} f(a) = \dots &+ \frac{c_{-2}}{a^2}+\frac{c_{-1}}{a} \\[6pt] &+ c_0+c_1a+c_2a^2+\dots \end{aligned}}$$

The formula for $$c_n$$ is the same as in Step 1, for positive n and for negative n. This is the **Laurent series** of f. Pierre Laurent, an engineer in the French army, sent it to the Academy in Paris in 1843.

How far does it reach? Blow up the large ring until it touches the nearest nail outside. Tighten the small one until it touches the nails inside. *A list with two directions works in the whole ring between two nails.*

By hand you hardly ever need the integral. For $$\tfrac{e^z}{z^2}$$ take the list that you know and divide it by z²:

$$\frac{e^z}{z^2} = \frac{1}{z^2}+\frac1z+\frac12+\frac z6+\frac{z^2}{24}+\dots$$

**A list has an address.** In lesson 17.6 there was an echo that was louder than the sound, and you had two series for the same function 1/(1 + 2z):

$$\begin{aligned} \lvert z\rvert<\tfrac12:&\quad 1-2z+4z^2-\dots \\[6pt] \lvert z\rvert>\tfrac12:&\quad \frac{1}{2z}-\frac{1}{4z^2}+\dots \end{aligned}$$

"One function, one list" was the rule of lesson 11.3. Is it broken? No. Between the two regions sits the nail at −½. The rule holds for *one* region. A list without its region is like a house number without the street.

### Step 4: Three kinds of nails

Now stand close to a nail that stands alone, and look at the side with the negative powers. Take the list that works right up to the nail. (A list for a ring farther out says nothing about it: for $$\lvert z\rvert$$ > 1 the list of 1/(1 − z) has endlessly many negative powers, and at 0 there is not even a nail.) There are three possibilities.

**No negative powers.** Divide the list of sin z by z, and you get 1 − z²/6 + z⁴/120 − … At 0 the formula is silent, but the list says 1. The place was only left out by mistake. This is *a nail that holds nothing* (lesson 18.4, Problem 11). You may pull it out, and you must not count it.

**Finitely many.** Very close to the nail the last negative power is stronger than all others together. $$\tfrac{e^z}{z^2}$$ behaves like 1/z². The size grows beyond every limit, *from whatever side you come*. Such a nail is a **pole**, and the number of the last power is its order. Here the order is 2.

**Endlessly many.** Put 1/z into the list of the exponential function:

$$e^{1/z} = 1+\frac1z+\frac{1}{2z^2}+\frac{1}{6z^3}+\dots$$

Come from the right, and it grows faster than every power. Come from the left, and it goes to 0. Come from above, and it keeps the size 1 and turns faster and faster. This is called an **essential singularity**, and it is like a storm. In every tiny disc round it the function takes *every* value except 0, and each of them endlessly often (Problem 12).

{% include figure.html name="ls-kinds" caption="The size of three functions on the way to a nail at 0, from the right, from the left and from above. The first settles, the second grows from all sides, the third depends on the side." %}

| negative powers | near the nail | example |
| --- | --- | --- |
| none | settles | $$\tfrac{\sin z}{z}$$ |
| last one is $$z^{-m}$$ | grows from every side | $$\tfrac{e^z}{z^2}$$ |
| endlessly many | storm | $$e^{1/z}$$ |

(The nails of roots and logarithms, and those of the planets, are of another sort. If you walk round one of them, the function does not come back with the same value. So there is no ring for them, and no such list.)

One number of the list is special. Take n = −1 in the formula for the numbers. Then nothing stands below f:

$$c_{-1} = \frac{1}{2\pi i}\oint f(z)\,dz$$

The integral round the nail forgets all numbers of the list except this one. You knew it already: of all powers of z only 1/z leaves something behind (lesson 18.3). The next lesson lives on this number.

### Step 5: The nail writes the list

Turn the question round. What does the nail say about the numbers $$c_n$$ far down the list?

Suppose the nearest nail is a pole at ρ. Take its negative powers away from f. What is left has no nail at ρ any more, so its list reaches farther, up to the next nail at the distance $$R_2$$. A list that reaches farther has smaller numbers. They shrink like $$\tfrac{1}{R_2^n}$$, and that is nothing compared with $$\tfrac{1}{\lvert\rho\rvert^n}$$. So **far down, the list of f is the list of its nearest nail.**

And the list of a nail is known. A simple pole gives

$$\frac{1}{1-\frac z\rho} = 1+\frac z\rho+\frac{z^2}{\rho^2}+\dots$$

The *distance* of the nail says how fast the numbers grow or shrink. Its *direction* says how the signs change:

| nearest nail | signs far down |
| --- | --- |
| on the positive line | all the same |
| on the negative line | + − + − |
| a pair at ±iρ | + 0 − 0, or two and two |
| a pair at the angle φ | waves like cos nφ |

Uma's list is e − ½e³ + 0.54e⁵ − 0.75e⁷ + …, every second number is 0, and the others change their sign. Anybody who can read the table looks for a pair of nails above and below. This works the other way round as well: *from a list you can find the nail* (Problems 7 and 8). In Example 1 the nail will count something for you.

### Step 6: There is only one way to go on

The list for 1 + z + z² + … ends at the distance 1. The function 1/(1 − z) goes on. Could another function go on in another way? In lesson 18.2 you were told that there is no more than one way to continue. Now you can see why.

Suppose f has a slope everywhere near b, and it is not 0 all around there. Look at its list round b. It has a first number that is not 0, say $$c_m$$. Take out the power:

$$f(z) = (z-b)^m\bigl(c_m+c_{m+1}(z-b)+\dots\bigr)$$

Close to b the bracket is near $$c_m$$, so it is not 0. And the power is 0 only at b itself. *So a zero always stands alone.* It has a small disc for itself. If the zeros crowd together at a place b in the region, then there is no first number. All of them are 0, and f is 0 in the whole disc. The next disc overlaps with this one, so f is 0 there too, and so on through the whole region.

Now let two functions agree on a short piece of road, or only at places that crowd at one place of the region. Their difference has crowded zeros. So it is 0 everywhere:

**Two functions with a slope in a connected region that agree on a short piece of road agree in the whole region.** This is the **identity theorem**.

{% include figure.html name="ls-discs" caption="Going on from disc to disc. Each list reaches to the nearest nail of its own middle. So one gets round the nail, in small steps." %}

It gives you a licence that you will use all the time. sin²z + cos²z = 1 holds for real z. Both sides have a slope in the whole plane. So it holds in the whole plane, and there is nothing to calculate.

It also says what is wrong with the comet, and what is not. *The list ends. The function goes on.* At 0.7 the list is finished, but y is as healthy as ever. In Example 3 you get it back.

## Where the formula comes from

**May one take the terms one by one?** Stop the geometric series after N terms. What is missing is exactly

$$\frac{1}{z-a}\left(\frac az\right)^N$$

On the ring the size of z is r, and z − a has at least the size r − $$\lvert a\rvert$$. If $$\lvert f\rvert$$ is at most M on the ring, then "M times L" (lesson 18.3) says that the error of N terms is at most

$$\frac{M\,r}{r-\lvert a\rvert}\left(\frac{\lvert a\rvert}{r}\right)^N$$

This goes to 0. *And it is a guarantee that you can calculate.* In the same way each number of the list is limited by the ring (lesson 18.5):

$$\lvert c_n\rvert\le\frac{M}{r^n}$$

**Why the two rings work.** Both formulas have the same integral for $$c_n$$, the first on the large ring, the second on the small one. But $$\tfrac{f(z)}{z^{n+1}}$$ has no nail between the rings. So you may take any ring in between, and one formula serves all n.

**Why there is only one list for a ring.** Suppose somebody has a list for f in this ring region, no matter from where. Divide it by $$z^{k+1}$$ and go once round. Every power except 1/z brings 0, and 1/z stands exactly where n = k. So the integral is $$2\pi i\,c_k$$. The list of this person has the same numbers as yours. That is a large licence too. *You may find the list in any way you like:* divide, multiply, put something in, guess. If it works in the ring, it is the right one.

**Why a bounded function holds no nail.** Let $$\lvert f\rvert$$ stay below M near the nail. Take the bound above for a negative power, n = −k:

$$\lvert c_{-k}\rvert\le M\,r^k$$

Make the ring as small as you like. The right side goes to 0, so $$c_{-k}$$ is 0, for every k. There are no negative powers.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Start with Cauchy's formula and look at 1/(z − a). If z is farther out than a, take z out in front and get powers of a. If z is nearer, take a out in front and get negative powers. Each ring gives one half of the list. The list works until a ring touches a nail. Near the nail the last negative power wins, and far down the list the nearest nail wins.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The ways a race can end

Three people run a race. Without ties there are 3 · 2 · 1 = 6 ways in which it can end. Pia has a camera at the finish that is not very good, and so two or three runners may share a place. Pia writes down all possible results and finds 13. For four runners it takes a whole evening: 75.

{% include figure.html name="ls-podium" caption="The 13 ways for three runners A, B and C. Each column is one result. Runners in one box share the place." %}

**Asked.** How many ways are there for ten runners? And is there a formula?

**Plan.** Find a rule that makes each number from those before it. Put the numbers into a generating function (lesson 11.3). Then look for its nearest nail, and let the nail write the list.

**Work.** Call the number for n runners $$a_n$$, with $$a_0 = 1$$. Who shares the first place? Perhaps k runners, and you can choose them in $$\tbinom nk$$ ways. The other n − k have a race of their own behind them:

$$a_n = \sum_{k=1}^{n}\binom nk\,a_{n-k}$$

Try it: $$a_3$$ = 3 · 3 + 3 · 1 + 1 · 1 = 13 ✓.

These numbers grow quickly. So divide by n! and write $$b_n = \tfrac{a_n}{n!}$$. The binomial coefficient is n!/(k! (n − k)!), and the rule becomes very simple:

$$b_n = \sum_{k=1}^{n}\frac{1}{k!}\,b_{n-k}$$

That is what comes out when two lists are multiplied. The first is 1/1!, 1/2!, 1/3!, …, and it belongs to $$e^z-1$$. The second is the list of $$b_n$$ itself. Let B(z) carry the numbers $$b_n$$. Then B = 1 + ($$e^z-1$$) B, where the 1 in front stands for the race with no runners. Solve for B:

$$B(z) = \frac{1}{2-e^z}$$

*Where are the nails?* Where $$e^z$$ = 2. On the real line that is z = ln 2 = 0.6931. In the plane there are more, one above the other: ln 2 + 2πik for every whole number k (lesson 7.11). The next ones are at the distance √(0.6931² + 6.2832²) = 6.32.

*What does the nearest nail look like?* Close to ln 2 write z = ln 2 + h. Then $$e^z = 2e^h$$, about 2 + 2h, and the bottom is about −2h. So the bad part is

$$-\frac{1}{2(z-\ln2)} = \frac{1}{2\ln2}\cdot\frac{1}{1-\frac{z}{\ln2}}$$

It is a simple pole, and you know its list. The number at the place n is $$\tfrac{1}{2(\ln 2)^{n+1}}$$. Multiply by n! again:

$$\boxed{\;a_n\approx\frac{n!}{2\,(\ln2)^{n+1}}\;}$$

| runners | formula | exact |
| --- | --- | --- |
| 1 | 1.04 | 1 |
| 2 | 3.003 | 3 |
| 3 | 12.996 | 13 |
| 4 | 74.999 | 75 |
| 5 | 541.002 | 541 |
| 10 | 102,247,563.005 | 102,247,563 |

For ten runners there are **102,247,563** ways. *A formula with a logarithm in it counts races, and you only have to round.*

**Close.** Why is it so good? The next nails are nine times farther away. So with every further runner the share of the error gets nine times smaller. The error itself is multiplied by n!, so it grows in the end. Up to sixteen runners rounding gives the exact number. Who wants more takes the next two nails as well. Note what happened: we never looked for a formula. We looked for the *place where the function breaks*.

### Example 2: Your move. One warm house in a cold row

It is winter. A long row of houses stands wall to wall, and all people are on holiday, except Kerry. Kerry heats with 2,000 watts. How warm is it in the other houses?

Let $$T_k$$ be the temperature in house k, counted from the temperature outside. Kerry's house has the number 0, and the numbers go in both directions: … −2, −1, 0, 1, 2, … Each house loses 50 watts per degree to the outside. Through each shared wall flow 100 watts per degree of difference. So for each house

$$\begin{aligned} 50\,T_k &+ 100\,(T_k-T_{k-1}) \\[4pt] &+ 100\,(T_k-T_{k+1}) = \text{heating} \end{aligned}$$

Divide by 100. Then 2.5 T of a house minus the T of its two neighbours is 20 for Kerry and 0 for all others.

- (a) Put all temperatures into one list, $$T(z) = \sum T_kz^k$$, with positive and negative k. Show that $$T(z) = \dfrac{20}{2.5-z-\frac1z}$$.
- (b) Find the nails, and write T(z) as a sum of two simple fractions.
- (c) In which three regions does T(z) have a list?
- (d) Find the list in the middle region. How warm is it in the houses 0, 1, 2 and 3?
- (e) Find the list for the region round 0. Check that it obeys all the equations. What does it say about the houses?
- (f) What does the number T(1) mean? Use it as a test.

<details class="check" markdown="1">
<summary>Part (a): one equation for all houses</summary>

Multiplying the list by z moves every temperature one house to the right. Multiplying by 1/z moves it to the left. So the endless set of equations is one line:

$$2.5\,T(z)-z\,T(z)-\frac1zT(z) = 20$$

On the right side only $$z^0$$ has a number, because only house 0 is heated. Divide.

**Answer:** as given.

</details>

<details class="check" markdown="1">
<summary>Part (b): the nails</summary>

Multiply above and below by z:

$$\begin{aligned} T(z) &= \frac{20z}{2.5z-z^2-1} \\[6pt] &= \frac{-20z}{(z-\frac12)(z-2)} \end{aligned}$$

The nails are at **½ and 2**. Cover one factor and put the number in (partial fractions, lesson 5.11):

$$T(z) = \frac{20}{3}\cdot\frac{1}{z-\frac12}-\frac{80}{3}\cdot\frac{1}{z-2}$$

**Check.** At z = 0: −40/3 + 40/3 = 0 ✓.

**Answer:** ½ and 2.

</details>

<details class="check" markdown="1">
<summary>Part (c): three regions</summary>

The rings round 0 that meet no nail have a radius below ½, or between ½ and 2, or above 2.

**Answer:** $$\lvert z\rvert$$ < ½, ½ < $$\lvert z\rvert$$ < 2, and $$\lvert z\rvert$$ > 2.

</details>

<details class="check" markdown="1">
<summary>Part (d): the middle region</summary>

Here z is farther out than ½, so take z out in front in the first fraction. But z is nearer than 2, so take the 2 out in the second:

$$\begin{aligned} \frac{20}{3}\cdot\frac{1}{z-\frac12} &= \frac{20}{3z}\Bigl(1+\frac{1}{2z}+\frac{1}{4z^2}+\dots\Bigr) \\[8pt] -\frac{80}{3}\cdot\frac{1}{z-2} &= \frac{40}{3}\Bigl(1+\frac z2+\frac{z^2}{4}+\dots\Bigr) \end{aligned}$$

So T₀ = 40/3 = **13.3**, then **6.7**, **3.3** and **1.7** degrees, and the same to the left. From house to house it halves.

{% include figure.html name="ls-houses" caption="Degrees above the outside temperature. The warmth halves with each wall." %}

**Check.** Kerry's equation: 2.5 · 13.33 − 6.67 − 6.67 = 20 ✓. House 1: 2.5 · 6.67 − 13.33 − 3.33 = 0 ✓.

**Answer:** 13.3, 6.7, 3.3 and 1.7 degrees.

</details>

<details class="check" markdown="1">
<summary>Part (e): the region round 0</summary>

Now z is nearer than ½ as well, and both fractions give positive powers. The first one is $$-\tfrac{40}{3}(1+2z+4z^2+\dots)$$. Together:

$$T_k = \frac{40}{3}\left(\frac{1}{2^k}-2^k\right)\quad\text{for } k\ge0$$

That is 0, −20, −50, −105, … and 0 for all houses to the left. Test it. Kerry: 2.5 · 0 − 0 + 20 = 20 ✓. House 1: −50 − 0 + 50 = 0 ✓. *All equations hold.* And it is nonsense: on the left nobody notices Kerry's heating, and on the right it gets colder and colder without end.

The equations cannot forbid that. What forbids it is far away: the temperatures must *fade* in both directions. So you must take the list that works on the ring $$\lvert z\rvert$$ = 1.

**Answer:** 0, −20, −50, −105, … It obeys the equations and not the world.

</details>

<details class="check" markdown="1">
<summary>Part (f): the value at 1</summary>

At z = 1 every power is 1, so T(1) is the sum of all temperatures: 20/(2.5 − 2) = **40 degrees**. All houses together lose 50 · 40 = 2,000 watts to the outside. That is what Kerry puts in ✓. (Is it allowed? Yes, 1 lies in the middle region.)

**Answer:** The sum of all temperatures, 40. The heat comes out right.

</details>

**Close.** The function T(z) knows three answers. Which one is yours is decided by the region, and the region is decided by what happens *far away*. The same choice stands behind every filter for sound and pictures: "fade in both directions" or "wait for the past only". (In the visual above choose "a row of houses" and try the radii 0.3, 1 and 3. You get three different lists from one function.) And a warm house in a cold row pays for its neighbours. Of Kerry's 2,000 watts only 667 leave through the front, the back and the roof of Kerry's house itself.

### Example 3: Off the usual path. The comet that would not settle

Uma's clock must also show a comet with e = 0.7, with three digits after the point.

**Asked.** y for e = 0.7.

**The wrong turn.** Uma looks at the terms:

$$\begin{aligned} &0.700,\ -0.172,\ +0.091,\ -0.062, \\[4pt] &+0.048,\ -0.039,\ +0.034,\ \dots \end{aligned}$$

They get smaller, and the signs change. "Lesson 11.2 has a rule for that", says Uma. "The error is smaller than the next term. So I go on until the terms are below 0.001." The chip adds and adds. After 13 terms it has 0.596, after 14 it has 0.572. The terms never get below 0.0248. From the fifteenth on they grow.

**What went wrong.** The rule for changing signs asks for terms that go down *to 0, all the way*. These do not. The nails are at the distance 0.6627, and 0.7 is outside. For every place outside the disc the terms grow in the end. "In the end" can be late, if the place is only a little outside.

**How to notice.** Best of all, look for the nail before you add. If you do not know the function, look at how the terms shrink. From one to the next the size is multiplied by

$$0.25,\ 0.53,\ 0.68,\ 0.77,\ 0.83,\ 0.87,\ \dots$$

A healthy list has factors that settle somewhere *below* 1. These climb and climb. They go to (0.7/0.6627)² = 1.116.

**The right way.** The function is healthy at 0.7. Only the disc is too small. So look at the same function through a *new variable* s, in which the nails lie farther away. Lesson 18.2 has shown how flexible such maps are. Take

$$e = \frac{2\rho\,s}{1-s^2}\qquad\text{with } \rho = 0.6627$$

At s = i this is 2ρi/2 = ρi. So the nails have moved to ±i, on the rim of the disc $$\lvert s\rvert$$ < 1. And if s runs from 0 to 1 on the real line, e runs from 0 through *all* positive numbers. Every orbit is now inside the disc.

Why just this map? Turn it round: ρ/e = ½(1/s − s). On the rim $$s = e^{i\varphi}$$, and there the right side is −i sin φ. So e = iρ/sin φ. The sine lies between −1 and 1, so the rim lies on the vertical line, from the two nails outwards. *The rim becomes the two cuts*, and the inside becomes everything else.

{% include figure.html name="ls-cut" caption="The disc of the new variable s, and what becomes of it in the plane of e. The disc covers everything except two cuts that begin at the nails. The dot is the comet." %}

Put this into Uma's list and sort by powers of s. The first number is 2ρ, the second is 2ρ − ½(2ρ)³, and so on:

$$\begin{aligned} y = 1.3255\,s &+ 0.1611\,s^3+0.0485\,s^5 \\[4pt] &+ 0.0190\,s^7+0.0084\,s^9+\dots \end{aligned}$$

For the comet solve the equation of s for e = 0.7. It is quadratic:

$$s = \frac{\sqrt{\rho^2+e^2}-\rho}{e} = 0.4303$$

| terms | e = 0.7 | e = 0.967 |
| --- | --- | --- |
| 1 | 0.5704 | 0.698 |
| 2 | 0.5832 | 0.722 |
| 3 | 0.5839 | 0.724 |
| 4 | 0.5840 | 0.724 |
| true | 0.5840 | 0.724 |

**y = 0.584**, after three terms. And Halley's comet is healed as well.

**Close.** Sixty numbers of the old list are worth less than two of the new one, and both come from the *same* knowledge about y. (That y has no other nail outside the two cuts we have taken for granted. The table is a good sign that it is so. If there were another one inside, the new list would fail for some e.) If a list breaks down, ask first whether the *function* is broken there. Mostly it is not. Then ask where its nails are, and push them out of the way.

## What people get wrong

1. **Looking for the nail on the real line only.** 1/(1 + x²) and Uma's y are smooth for every real number, and both lists end. *How to notice:* put the bottom equal to 0, or the slope of the inverse function, and allow complex answers.
2. **"The terms get smaller, so it converges."** Example 3. *How to notice:* look at the factors from term to term. Do they settle below 1, or do they climb?
3. **Counting a nail that holds nothing.** $$\tfrac{z}{e^z-1}$$ has a bottom that is 0 at 0. But the top is 0 too, and the value 1 fits. The first nails that count are at ±2πi, so R = 2π and not 0. *How to notice:* whenever the bottom is 0, look at the top.
4. **Reading the order from the bottom.** $$\tfrac{1-\cos z}{z^3}$$ looks like order 3. But the top begins with z²/2, so it is a pole of order 1. *How to notice:* write down the first term of the list of the top before you say an order.
5. **A list without its address.** Somebody finds 1 + z + z² + … for 1/(1 − z), uses it at z = 3 and gets a sum that grows. For 3 the right list is −1/z − 1/z² − 1/z³ − …, and it gives −½ ✓. *How to notice:* write the region next to every list, always.
6. **The wrong number taken out in front.** For $$\lvert z\rvert$$ > 2 the fraction 1/(z − 2) must begin with 1/z. *How to notice:* the number that you put into the geometric series must be smaller than 1 in size, everywhere in your region. Try it with one z.
7. **"It is 0 at endlessly many places, so it is 0."** The sine is 0 at endlessly many places. *How to notice:* ask where the zeros crowd. They must crowd at a place *where the function has a slope*. For the sine they run away to infinity.

## Your turn

Thirteen problems. The first five train the hand, the next five take you out into the world, and the last three ask for more.

### Warm-up

**1.** How far does the Taylor series reach? Do not calculate any of its numbers.

- (a) $$\dfrac{1}{z^2-2z+10}$$ round 0
- (b) the same function round 1
- (c) tan z round 0
- (d) $$\dfrac{z}{e^z-1}$$ round 0
- (e) ln(1 + z) round 2i

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The bottom is (z − 1)² + 9, and it is 0 at 1 ± 3i. The distance from 0 is √(1 + 9) = **3.16**.

(b) From 1 to 1 ± 3i: **3**. A middle that is nearer to the nails gives a smaller disc.

(c) The cosine is 0 at ±π/2. So **π/2**.

(d) $$e^z$$ = 1 at 0, ±2πi, ±4πi and so on. But at 0 the top is 0 too, and the quotient comes near to 1. This nail holds nothing. The next ones decide: **2π**.

(e) The logarithm has its nail at −1. From 2i that is √(4 + 1) = **2.24**.

**Check.** (d) Two later terms of this list are −z⁴/720 and z⁶/30,240. From one to the next the size falls by the factor 42, and (2π)² is 39.5 ✓.

**Answer:** (a) 3.16. (b) 3. (c) π/2. (d) 2π. (e) 2.24.

</details>

**2.** Write down the first terms of the list round 0. Say what kind of nail sits there, and what a ring round it brings.

- (a) $$\tfrac{e^z-1}{z}$$
- (b) $$\tfrac{\cos z}{z^3}$$
- (c) $$z^2e^{1/z}$$
- (d) $$\tfrac{z-\sin z}{z^5}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 1 + z/2 + z²/6 + … No negative powers. *The nail holds nothing*, and the ring brings **0**.

(b) $$\tfrac{1}{z^3}-\tfrac{1}{2z}+\tfrac{z}{24}-\dots$$ A pole of order 3. The number at 1/z is −½, so the ring brings **−πi**.

(c) $$z^2+z+\tfrac12+\tfrac{1}{6z}+\tfrac{1}{24z^2}+\dots$$ Endlessly many negative powers: a storm. The ring brings 2πi/6 = **πi/3**.

(d) The top is z³/6 − z⁵/120 + … So the list is $$\tfrac{1}{6z^2}-\tfrac{1}{120}+\dots$$ A pole of order **2**, not 5. There is no 1/z, so the ring brings **0**.

**Check.** (b) By the last lesson the ring gives 2πi times the second slope of the cosine at 0, divided by 2!: 2πi · (−1)/2 = −πi ✓.

**Answer:** (a) nothing, 0. (b) pole of order 3, −πi. (c) essential, πi/3. (d) pole of order 2, 0.

</details>

**3.** Let $$f(z) = \dfrac{5}{(z-1)(z+4)}$$.

- (a) Split f into two simple fractions.
- (b) Find the list for $$\lvert z\rvert$$ < 1, up to z².
- (c) Find the list for 1 < $$\lvert z\rvert$$ < 4.
- (d) Find the list for $$\lvert z\rvert$$ > 4, up to $$z^{-4}$$.
- (e) Test (c) at z = 2.
- (f) Read off the number at 1/z in each list. What do rings with the radius ½, 2 and 5 bring?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\tfrac{1}{z-1}-\tfrac{1}{z+4}$$.

(b) The first one is −(1 + z + z² + …), the second one is −¼(1 − z/4 + z²/16 − …). Together

$$-\frac54-\frac{15}{16}z-\frac{65}{64}z^2-\dots$$

(c) Now the first one must begin with 1/z. The second one stays:

$$\begin{aligned} \dots &+ \frac{1}{z^3}+\frac{1}{z^2}+\frac1z \\[6pt] &- \frac14+\frac{z}{16}-\frac{z^2}{64}+\dots \end{aligned}$$

(d) Both begin with 1/z, and these two cancel:

$$\frac{5}{z^2}-\frac{15}{z^3}+\frac{65}{z^4}-\dots$$

(e) The negative powers give ½ + ¼ + ⅛ + … = 1. The others give −¼ + ⅛ − … = −⅙. Together **0.8333**. And f(2) = 5/(1 · 6) = 0.8333 ✓.

(f) 0, 1 and 0. So the rings bring **0, 2πi and 0**. The large ring holds both nails, and they cancel.

**Check.** (d) Far out f is nearly 5/z² ✓.

**Answer:** (a) 1/(z − 1) − 1/(z + 4). (b) −5/4 − 15z/16 − 65z²/64. (c), (d) see above. (e) 0.8333. (f) 0, 2πi, 0.

</details>

**4.** The cotangent is cos z/sin z.

- (a) Find the first three terms of 1/sin z round 0. (Take z out of the sine, and use the geometric series.)
- (b) Multiply by the list of the cosine. What are the first three terms of cot z?
- (c) In which ring does this list work?
- (d) Test it at z = 0.5.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) sin z = z(1 − w) with w = z²/6 − z⁴/120. Then 1/(1 − w) = 1 + w + w² = 1 + z²/6 − z⁴/120 + z⁴/36, and

$$\frac{1}{\sin z} = \frac1z+\frac z6+\frac{7z^3}{360}+\dots$$

(b) Multiply 1 + z²/6 + 7z⁴/360 by 1 − z²/2 + z⁴/24. At z²: ⅙ − ½ = −⅓. At z⁴: 7/360 − 1/12 + 1/24 = −1/45. So

$$\cot z = \frac1z-\frac z3-\frac{z^3}{45}-\dots$$

(c) The next zeros of the sine are at ±π. So for **0 < $$\lvert z\rvert$$ < π**.

(d) 2 − 0.16667 − 0.00278 = **1.8306**. The calculator says 1.8305.

**Check.** The cotangent is odd, so there must be only odd powers ✓.

**Answer:** (a) 1/z + z/6 + 7z³/360. (b) 1/z − z/3 − z³/45. (c) 0 < size of z < π. (d) 1.8306 against 1.8305.

</details>

**5.** True or false? Give a reason or an example.

- (a) Two functions with a slope in the whole plane have the same values at 1, ½, ⅓, ¼, … Then they are equal.
- (b) Two functions with a slope in the whole plane have the same values at 1, 2, 3, 4, … Then they are equal.
- (c) sin(π/z) is 0 at 1, ½, ⅓, ¼, … So by (a) it is 0 everywhere.
- (d) f has a slope in the whole plane, and f(x) = x² for the real x from 0 to 0.001. Then f(i) = −1.
- (e) A road runs straight for a kilometre and then begins to bend, very smoothly. There is a function with a slope in the whole plane that has the shape of this road for real x.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) **True.** The places crowd at 0, and at 0 both functions have a slope.

(b) **False.** sin πz and 0 agree at all whole numbers. The places run away and crowd nowhere.

(c) **False.** At 1/2 it is sin 2π = 0, so the zeros are right. They crowd at 0. But there the function has no slope, it has a storm. The theorem asks for a crowd *inside* the region.

(d) **True.** f and z² agree on a short piece of road. So f(z) = z² everywhere, and i² = −1.

(e) **False.** On the straight kilometre it would agree with ax + b, and that is a function with a slope as well. By the identity theorem it would be ax + b everywhere. *A function with a slope cannot begin to bend.* It is all or nothing.

**Check.** (e) with Step 1: at a place in the straight piece all slopes from the second on are 0. So the list there has only two numbers, and it holds in the whole plane ✓.

**Answer:** True, false, false, true, false.

</details>

### In the wild

**6.** Uma asks which bodies the clock may show with the old list. Far down, its terms have about the size

$$\frac{0.8}{n^{3/2}}\left(\frac{e}{0.6627}\right)^n\qquad n \text{ odd}$$

(You find the reason in the paper of this lesson.)

- (a) Mars has e = 0.093, Pluto 0.249, Eris 0.44, the comet 67P, on which a probe has landed, 0.65, and Halley's comet 0.967. For which ones does the list converge?
- (b) Up to which n must it go for Eris and for 67P until the terms are below 0.0001? How many terms are these?
- (c) Which n has the smallest term for e = 0.7? Compare with Example 3.
- (d) At another time of the year the lead obeys y = e sin(M + y). The angle M grows evenly from 0 to 2π in a year. For M = 1 the nails lie at e = 0.317 ± 0.609i. How far does the list reach there?
- (e) For M = 0.2 they lie at 0.803 ± 0.275i. Uma tests the comet with e = 0.7 in the week when M is 0.2, and the clock is right. What happens in the months after that?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A list with a border, and the question on which side one is. "It converges" and "it is useful" are two questions.

(a) All that lie below 0.6627: **Mars, Pluto, Eris and 67P**. Not Halley.

(b) Eris: 0.44/0.6627 = 0.664. For n = 11 the size is 2.4 · 10⁻⁴, for n = 13 it is 0.8 · 10⁻⁴. So up to e¹³, **7 terms**. For 67P the factor is 0.981, and it takes until n = 105, **53 terms**. It converges, and it is a bad tool.

(c) The logarithm of the size is −1.5 ln n + n ln(0.7/0.6627). Its slope is 0 for n = 1.5/0.0548 = 27.4. So near **n = 27**, and that is the 14th term ✓.

(d) √(0.317² + 0.609²) = **0.687**. A little farther than at M = π/2. A quarter of the year is the worst time.

(e) √(0.803² + 0.275²) = 0.849, and 0.7 lies inside. So the clock is right in this week. But the border shrinks when M grows. Between M = 0.2 and M = 1 it falls from 0.849 to 0.687, so it passes 0.7, and from then on the lamp goes astray. *A test at one time of the year says nothing about the other times.*

**Check.** (b) A quick test for 67P: $$0.8/105^{1.5}$$ = 7.4 · 10⁻⁴, times 0.981¹⁰⁵ = 0.13 gives 1.0 · 10⁻⁴ ✓.

**Answer:** (a) The first four. (b) n = 13 and n = 105, 7 and 53 terms. (c) n = 27. (d) 0.687. (e) It fails later, before M = 1.

</details>

**7.** Rune builds a projector with a million tiny mirrors. Each mirror hangs on a spring above a metal pad. A voltage on the pad pulls it down. Let x be the share of the gap that it has gone down. The spring pulls back with a force that grows like x. The pull of the pad grows like λ/(1 − x)², because it is stronger when the gap is small. Here λ is proportional to the *square* of the voltage. In balance

$$x\,(1-x)^2 = \lambda$$

{% include figure.html name="ls-mirror" caption="A mirror on its spring above the pad. The dashed line is its place without voltage." %}

- (a) Write x = λ + c₂λ² + c₃λ³ + … Find c₂ and c₃.
- (b) Where is the nail of x(λ)? (Read the equation backwards, as in Step 2.)
- (c) What does the mirror do when λ gets there?
- (d) The list goes on with 30, 143, 728. For a nail of this kind the factor from one number to the next is about $$\tfrac1R\bigl(1-\tfrac{3}{2n}\bigr)$$. Estimate R from the last two numbers, and compare with (b).
- (e) With 5 volts Rune measures x = 0.021. At which voltage will the mirror snap? Rune does not want to break one.
- (f) Uma's list and Rune's list both end at a nail. What is the difference?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** An inverse function, and a nail where the slope is 0. This time it is on the real line.

(a) x − 2x² + x³ = λ. At λ²: c₂ − 2 = 0. At λ³: c₃ − 4c₂ + 1 = 0. So **2 and 7**.

(b) The slope of x(1 − x)² is (1 − x)(1 − 3x). Starting from x = 0 you meet x = ⅓ first. There λ = ⅓ · 4/9 = **4/27 = 0.148**. (x = 1 belongs to a mirror that already lies on the pad.)

(c) For a larger λ there is no balance on this side any more. The pull wins over the spring, and **the mirror snaps down on the pad**.

(d) The sixth number divided by the fifth is 728/143 = 5.09. With n = 6 the bracket is ¾. So 1/R = 6.79 and R = **0.147**. That is within 1 per cent of the truth.

(e) λ = 0.021 · 0.979² = 0.02013. The voltage goes with the root of λ, so it may grow by the factor √(0.1481/0.02013) = 2.71. That is **13.6 volts**.

(f) Rune's nail is on the positive line. *One can get there, and something happens.* Uma's nails are off the line, and no comet feels them. The signs of the numbers show it: all the same for Rune, changing for Uma.

**Check.** (a) λ = 0.02: 0.02 + 0.0008 + 0.000056 = 0.02086, and 0.02086 · 0.97914² = 0.0200 ✓.

**Answer:** (a) 2 and 7. (b) 4/27 = 0.148. (c) It snaps. (d) 0.147. (e) 13.6 volts. (f) Only Rune's nail can be reached.

</details>

**8.** Heat a magnet, and at a certain temperature it stops being one. The simplest model is a cube full of tiny magnets, each of which likes to point in the same direction as its six neighbours. Nobody has a formula for it. But with patience one can count the beginning of a list. It says how strongly the cube answers to a small field from outside:

$$\begin{aligned} \chi = 1 &+ 6v+30v^2+150v^3+726v^4 \\[4pt] &+ 3510v^5+16{,}710v^6+79{,}494v^7 \\[4pt] &+ 375{,}174v^8+1{,}769{,}686v^9+\dots \end{aligned}$$

Here v is small in a hot cube, and it grows when the cube cools down: v = tanh(J/kT).

- (a) All numbers are positive. Where is the nearest nail, and what does it mean?
- (b) Let $$r_n$$ be the number at $$v^n$$ divided by the one before. Calculate $$r_6$$ to $$r_9$$. What is a first guess for the border R?
- (c) Suppose the nail is like $$\bigl(1-\tfrac vR\bigr)^{-g}$$. Then $$r_n = \tfrac1R\bigl(1+\tfrac{g-1}{n}\bigr)$$. Show that $$\tfrac12\bigl(n\,r_n-(n-2)\,r_{n-2}\bigr) = \tfrac1R$$, and use it for n = 8 and n = 9.
- (d) Look at the four ratios. Why is it better to go back by two and not by one?
- (e) Take the mean of your two values. At which temperature, in units of J/k, does the magnet die?
- (f) Estimate g from $$r_9$$.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Step 5, read backwards: from the list to the nail.

(a) On the positive line. There χ grows without limit: the tiniest field makes the whole cube point in one direction. *That is the temperature at which the magnet is born* (or dies, if you heat it).

(b) 4.7607, 4.7573, 4.7195, 4.7170. The last one gives R = 1/4.717 = **0.212**.

(c) $$n\,r_n = \tfrac1R(n+g-1)$$. From n − 2 to n this grows by 2/R. ✓ For n = 8: (8 · 4.7195 − 6 · 4.7607)/2 = **4.596**. For n = 9: (9 · 4.7170 − 7 · 4.7573)/2 = **4.576**.

(d) The ratios come in pairs: two nearly equal, then a step, then two nearly equal again. *Something repeats with the period 2.* That is a second nail on the opposite side, at −R, whose list has changing signs. (It belongs to cubes whose neighbours like to point in opposite directions.) From n − 2 to n it does not disturb much.

{% include figure.html name="ls-ratio" caption="The ratios over 1/n. The line through them meets the left edge at 1/R." %}

(e) The mean is 4.586, so R = **0.2181**. From tanh(J/kT) = 0.2181 follows J/kT = 0.2217, and T = **4.51 J/k**.

(f) $$\tfrac{4.7170}{4.586} = 1.0286 = 1+\tfrac{g-1}{9}$$. So g = **1.26**.

**Check.** The best values from years of computing are 0.21809 for R and 1.237 for g. *Nine numbers and a ruler give the border to one part in five thousand.*

**Answer:** (a) On the positive line, the temperature of the magnet's birth. (b) About 0.212. (c) 4.596 and 4.576. (d) A second nail at −R. (e) 0.2181, 4.51 J/k. (f) About 1.26.

</details>

**9.** A strand of RNA is a row of letters. It can bend back, and two letters can hold on to each other. Three rules: each letter has at most one partner, between two partners there is at least one letter, and the bonds do not cross. Let $$s_n$$ be the number of ways to fold n letters, if any two letters may be partners. No bond at all is also a way.

{% include figure.html name="ls-fold" caption="One way to fold a strand of eleven letters. Each bow joins two partners." %}

- (a) Find $$s_3$$ and $$s_4$$ by drawing.
- (b) Let S(z) carry the numbers $$s_n$$, with $$s_0 = 1$$. Look at the first letter: it is alone, or it has a partner. Show that S = 1 + zS + z²(S − 1)S.
- (c) Solve for S. Where are the nails?
- (d) By which factor does the number of ways grow for each further letter? For large n one finds $$s_n\approx1.104\,\tfrac{2.618^n}{n^{3/2}}$$. How many ways are there for 100 letters? Hana's computer tries a thousand million ways per second. How long does it take?
- (e) There are programs that find the best way for 100 letters in less than a second. How can that be?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A count with a rule that splits. The list goes into a function, and the nearest nail says how it grows.

(a) Three letters: nothing, or 1 with 3. **2 ways.** Four letters: nothing, 1 with 3, 2 with 4, 1 with 4. **4 ways.** (1 with 3 *and* 2 with 4 would cross.)

(b) No letters: 1. The first letter alone: z, and the rest folds as it likes, S. The first letter with a partner: z² for the two, a piece between them, and a piece behind. The piece between must not be empty. So it has S − 1, and the piece behind has S.

(c) Sort by S: z²S² − (1 − z + z²)S + 1 = 0. So

$$S = \frac{1-z+z^2-\sqrt{(1-z+z^2)^2-4z^2}}{2z^2}$$

The root is the only danger. What stands below it is (1 − 3z + z²)(1 + z + z²). It is 0 at (3 ± √5)/2 = **0.382 and 2.618**, and at two places of the size 1. The nearest one is 0.382. (At z = 0 the top is 0 as well, and S(0) = 1. That nail holds nothing.)

(d) By the factor 1/0.382 = **2.618**. For n = 100: 1.104 · 2.618¹⁰⁰/1000 = **6.9 · 10³⁸** ways. At 10⁹ per second that takes 6.9 · 10²⁹ seconds, about 2 · 10²² years.

(e) They use the split of (b). The best fold of a piece is made from the best folds of *shorter* pieces. There are about 5,000 pieces of a strand of 100 letters, and each has at most 100 ways to split. So some hundred thousand steps are enough. *Do not try all. Remember the parts.*

**Check.** The rule gives 1, 1, 1, 2, 4, 8, 17, 37, 82, … and 82/37 = 2.2 is on its way to 2.618 ✓. (Real letters are choosy, so there are fewer ways. But they still multiply with every letter.)

**Answer:** (a) 2 and 4. (b) See above. (c) 0.382 is the nearest. (d) 2.618; 6.9 · 10³⁸ ways, 2 · 10²² years. (e) By building it from the best shorter pieces.

</details>

**10.** In a memory stick each bit is a small box with electrons in it, closed by a thin layer of glass. No electron has enough energy to climb over this wall. Still, some of them come through, if a strong field F pulls at them. The current is, up to factors that hardly matter here,

$$I = e^{-B/F}$$

Fern's data sheet has B = 250, if F is measured in millions of volts per centimetre.

- (a) Fern writes with F = 10. While the stick lies in a drawer, F is 2.5. By which factor is the current smaller then? Writing a bit takes a thousandth of a second. How long would it stay?
- (b) "For small F we can surely take the first terms of a list in powers of F", says a colleague. What list will they find?
- (c) What kind of nail sits at F = 0? What happens if one comes from the right, from the left and from above?
- (d) A list round F = 10, in powers of F − 10. How far does it reach? Does it reach 2.5? Would you use it there?
- (e) In which variable is the current quite harmless? How would you find B from a few measurements?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A letter in the bottom of an exponent. That is the storm of Step 4.

(a) $$e^{-100}/e^{-25} = e^{-75}$$ = **2.7 · 10⁻³³**. A thousandth of a second becomes 3.7 · 10²⁹ seconds, about **10²² years**. (In reality some ten years, because real glass has faults. But without the storm there would be no memory sticks: the same wall must be open for writing and closed for keeping.)

(b) **All numbers are 0.** $$e^{-B/F}$$ goes to 0 faster than every power of F. It is the invisible curve of lesson 11.4, Problem 12. The list says "no current", at every length.

(c) An **essential singularity**: the list in powers of 1/F has no end. From the right I goes to 0. From the left −B/F is positive, and it grows beyond all limits. From above, F = it, it is $$e^{iB/t}$$: size 1, turning faster and faster.

(d) To the nail at 0, so **R = 10**. And 2.5 is 7.5 away, so it is inside. The list converges there. But the value is 10⁻⁴⁴. The ring with the radius 9 has values up to $$e^{-250/19}$$ = 2 · 10⁻⁶, so the guarantee asks for about 500 terms, and they must cancel up to the 44th digit. **No.**

(e) In u = **1/F**. There I = $$e^{-Bu}$$, a function without any nail, and ln I = −Bu is a straight line. Measure the current at a few strong fields, draw ln I over 1/F, and the line falls with the slope −B. That is how it is really done.

**Check.** (d) $$6\cdot2\cdot10^{-6}\cdot\bigl(\tfrac{7.5}{9}\bigr)^{N}$$ is below 10⁻⁴⁵ for N = 510 ✓.

**Answer:** (a) 2.7 · 10⁻³³, some 10²² years. (b) Only zeros. (c) Essential; 0, infinity, turning. (d) R = 10, yes, no. (e) 1/F; the slope of ln I over 1/F.

</details>

### Stretch

**11.** The sum 1 + ¼ + 1/9 + 1/16 + … came out of a kettle in Stage 17. Here it comes out of nails. The function π cot πz has a nail at every whole number. Take them all away:

$$\begin{aligned} d(z) = \pi\cot\pi z &- \frac1z \\[6pt] &- \sum_{n=1}^{\infty}\left(\frac{1}{z-n}+\frac{1}{z+n}\right) \end{aligned}$$

- (a) Show that near a whole number n the function π cot πz behaves like 1/(z − n).
- (b) Take for granted that d is bounded in the whole plane. What follows for d? (Two theorems of the last lessons. And look at d(−z).)
- (c) Write both sides of π cot πz = 1/z + $$\sum\tfrac{2z}{z^2-n^2}$$ as lists round 0, up to z³. Use Problem 4.
- (d) Compare the numbers at z and at z³.
- (e) Can you get 1 + ⅛ + 1/27 + … in this way?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Put z = n + h. The cotangent has the period π, so cot π(n + h) = cot πh, and that is about 1/(πh). Times π: **1/h** ✓.

(b) Every nail has been pulled out, so what is left has only nails that hold nothing. So d has a slope everywhere. It is bounded. By Liouville's theorem (lesson 18.5) it is **constant**. All parts are odd, so d(−z) = −d(z). A constant that is its own opposite is **0**.

(c) Left: $$\tfrac1z-\tfrac{\pi^2z}{3}-\tfrac{\pi^4z^3}{45}-\dots$$ Right, with the geometric series for $$\lvert z\rvert$$ < 1:

$$\begin{aligned} \frac{2z}{z^2-n^2} &= -\frac{2z}{n^2}\cdot\frac{1}{1-\frac{z^2}{n^2}} \\[6pt] &= -\frac{2z}{n^2}-\frac{2z^3}{n^4}-\dots \end{aligned}$$

(d) There is only one list for a ring. So at z: $$-\tfrac{\pi^2}{3} = -2\sum\tfrac{1}{n^2}$$, and at z³: $$-\tfrac{\pi^4}{45} = -2\sum\tfrac{1}{n^4}$$. This gives

$$\sum_{n=1}^{\infty}\frac{1}{n^2} = \frac{\pi^2}{6}\qquad \sum_{n=1}^{\infty}\frac{1}{n^4} = \frac{\pi^4}{90}$$

(e) **No.** Only even powers of n appear, because the nails at n and −n work together. For the third powers nobody has found such a formula to this day.

**Check.** 1 + ¼ + 1/9 + … + 1/100 = 1.550, and the rest is about 1/10.5 = 0.095. Together 1.645 = π²/6 ✓.

**Answer:** (b) d is 0. (d) π²/6 and π⁴/90. (e) No.

</details>

**12.** *In the storm.* Near 0 the function $$e^{1/z}$$ takes every value except 0, endlessly often.

- (a) Find all z with $$e^{1/z}$$ = 5. How large are the solutions for k = 1 and for k = 100?
- (b) Find all z with $$e^{1/z}$$ = −1.
- (c) Why is 0 never reached?
- (d) Now let f be *any* function with an essential singularity at 0. Show: in every small disc round 0 it comes as near as you like to every number w. *Hint: suppose it stays away from w, and look at 1/(f(z) − w).*
- (e) Does a pole do this as well?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 1/z must be a logarithm of 5: ln 5 + 2πik. So

$$z = \frac{1}{1.609+6.283\,ik}$$

for every whole number k. For k = 1 the size is **0.154**, for k = 100 it is **0.0016**. So there are solutions in every disc, however small.

(b) 1/z = iπ(2k + 1), so **z = −i/(π(2k + 1))**, on the vertical line.

(c) No exponential is 0, because $$e^w\cdot e^{-w} = 1$$.

(d) Suppose f stays farther than some d > 0 away from w. Then g = 1/(f − w) is at most 1/d in size near the nail. It is bounded, so the nail of g holds nothing, and g has a list with no negative powers: $$g = z^m(c_m+\dots)$$. Turn it round: f = w + 1/g, and this has at most a pole of order m at 0. But f has a storm. **Contradiction.**

(e) **No.** Near a pole the size grows beyond all limits from every side. So close to it f is far from every w.

**Check.** (a) with k = 0: z = 0.6213, and $$e^{1/0.6213}$$ = 5.00 ✓.

**Answer:** (a) z = 1/(ln 5 + 2πik); 0.154 and 0.0016. (b) −i/(π(2k + 1)). (c) An exponential is never 0. (d) See above. (e) No.

</details>

**13.** *A wall of nails.* Take the list

$$g(z) = z+z^2+z^4+z^8+z^{16}+\dots$$

- (a) What is R? Show that g(z) = z + g(z²).
- (b) Let z go to 1 along the real line. What does g do?
- (c) Use the rule of (a). What happens near −1? Near i and −i?
- (d) At which places of the rim does the same happen? Is there a gap in between, through which one could go on?
- (e) Compare with 1 + z + z² + z³ + …, which also ends at 1. Find its list round −½. How far does it reach? What does it give at z = −1.5?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Inside $$\lvert z\rvert$$ < 1 the terms are smaller than those of the geometric series. Outside they grow. So **R = 1**. Put z² for z: every exponent doubles, and only the first term z is missing.

(b) At z near 1 many terms are nearly 1. For any N the first N terms together come near to N. So g **grows without limit**.

(c) Near −1: g(z) = z + g(z²), and z² is near 1. So it grows there as well. Near ±i: z² is near −1, and it happens again.

(d) At all places with $$z^{2^k} = 1$$ for some k. For k = 10 these are 1,024 places, evenly spread over the rim, and with every further k there are twice as many. *There is no gap.* Every piece of the rim, however short, has such a place in it. The function lives in the disc, and **it cannot be continued anywhere**.

(e) 1/(1 − z) has only one nail on the rim. With u = z + ½ it is 1/(3/2 − u):

$$\frac23+\frac{4u}{9}+\frac{8u^2}{27}+\dots$$

It reaches **1.5** far, to the nail at 1. So it works down to −2, where the old list has long ended. At z = −1.5, u = −1, its sum is 1/2.5 = **0.4** ✓.

**Check.** (b) At z = 0.999 the terms up to $$z^{512}$$ are larger than 0.59, and there are ten of them. So g is above 5.9 there ✓.

**Answer:** (a) 1. (b), (c) It grows without limit. (d) At all roots of 1 of the orders 2, 4, 8, …; no gap. (e) 1.5; 0.4.

</details>

## In a paper

Philippe Flajolet and Andrew Odlyzko, "Singularity Analysis of Generating Functions", SIAM Journal on Discrete Mathematics 3, 1990, pages 216 to 240.

**The task.** Whoever analyses a program often gets the answer as a generating function: how many trees, how many comparisons, how deep on average. The number that is wanted is the *n-th number of its list*, for large n. In Example 1 the nail was a simple pole, and that was easy. But for most counts the nail is a root or a logarithm, and there is no such list to subtract. What then?

**The idea.** Start with the formula for the numbers of the list, and move the ring.

$$f_n = \frac{1}{2\pi i}\oint\frac{f(z)}{z^{n+1}}\,dz$$

The authors put the nail at 1. (That is no loss. If it is at ρ, take z/ρ as the variable, and each number gets a factor $$\rho^{-n}$$.) Now blow the ring up. Everywhere it may go beyond 1, only at the nail it must stay behind. So it becomes a large ring with a narrow notch.

{% include figure.html name="ls-notch" caption="The road of the paper, after its Figure 1. The ring is pushed out beyond 1, except for a notch round the nail." %}

Far out, $$z^{n+1}$$ is huge, and this part brings almost nothing. *Only the notch counts*, and of the notch only a piece of the length 1/n close to the nail. Put z = 1 + t/n. Then $$z^{-n}$$ is nearly $$e^{-t}$$. And if f behaves like $$(1-z)^\alpha$$ near the nail, it gives $$n^{-\alpha}$$ times something that does not depend on n. The step dz brings another 1/n. That is the whole secret:

$$(1-z)^\alpha\ \longrightarrow\ \frac{n^{-\alpha-1}}{\Gamma(-\alpha)}$$

The integral over t that is left is a number, and it is 1/Γ(−α), with the gamma function of lesson 10.14. So the *shape* of the nail becomes a power of n:

| f near the nail | n-th number |
| --- | --- |
| 1/(1 − z)² | n |
| 1/(1 − z) | 1 |
| 1/√(1 − z) | 1/√(πn) |
| ln(1/(1 − z)) | 1/n |
| √(1 − z) | −1/(2√(πn³)) |

The higher the function climbs at the nail, the larger are its numbers. In the authors' words, "larger singular functions at z = 1 have larger Taylor coefficients".

**Count along.** The first example of the paper is a playground. All n children take each other by the hand, so that each child holds two others. They form one ring or several, and a ring has at least three children. (In the paper these are "2-regular graphs".) The number of ways, divided by n!, has the generating function

$$f(z) = \frac{e^{-z/2-z^2/4}}{\sqrt{1-z}}$$

The top has no nail. At z = 1 it is $$e^{-3/4}$$ = 0.472. So near the nail f is like 0.472/√(1 − z), and

$$f_n\approx\frac{0.472}{\sqrt{\pi n}}$$

For ten children that is 0.0843. The exact number of ways is 286,884. Divided by 10! = 3,628,800 it is 0.0791. The next term of the paper's row is a correction of the size 1/n, and with it one gets 0.0790. *One look at one place, and ten children are counted.*

**Work it.** Now the list of the planets. In Step 2 the nail was at $$e_c$$ = 0.6627i, where $$y_c$$ = 1.1997i. Show that near the nail $$y-y_c\approx-i\sqrt2\,\sqrt{1-e/e_c}$$. Then use the table. Do not forget the second nail, and compare with the true number −541/720 at e⁷.

<details class="check" markdown="1">
<summary>Solution</summary>

Near $$y_c$$ the function e(y) = y/cos y has the slope 0. So its list there begins with the second power:

$$e-e_c\approx\tfrac12\,e''(y_c)\,(y-y_c)^2$$

For the second slope look at ln e = ln y − ln cos y. Its slope is 1/y + tan y, and that is 0 at the nail. Its second slope is −1/y² + 1 + tan²y, and with tan y = −1/y this is just 1. So $$e''(y_c) = e_c$$, and

$$(y-y_c)^2\approx2\left(\frac{e}{e_c}-1\right)$$

Take the root. The sign must be such that y is near 0 at e = 0: $$1.20\,i-1.41\,i = -0.21\,i$$ is nearer to 0 than 2.61i. That is the formula.

By the table, $$\sqrt{1-e/e_c}$$ has the numbers −1/(2√(πn³)), times $$e_c^{-n}$$. So one nail brings $$\tfrac{i\sqrt2}{2\sqrt{\pi n^3}}\,e_c^{-n}$$. The nail at −0.6627i brings the mirror image, and for odd n the two add up to twice the real part:

$$\lvert c_n\rvert\approx\sqrt{\frac2\pi}\cdot\frac{1}{n^{3/2}}\cdot\frac{1}{0.6627^n}$$

with signs that change. And √(2/π) = 0.80 is the number of Problem 6.

For n = 7: 0.798/(18.52 · 0.05616) = **0.767**. The true number is 541/720 = 0.751.

**Check.** For n = 13 the formula gives 3.58 and the exact number is 3.54. The error falls like 1/n ✓.

**Answer:** $$0.80\,n^{-3/2}\,0.6627^{-n}$$, with changing signs. For n = 7 it is 0.767 against 0.751.

</details>

**What came out.** Before this paper one had to fight for every root and every logarithm, with methods that ask for smooth values on the rim. Now there is a table. One looks for the nail, reads its shape, and writes down the answer. The authors go through the height of trees, searching in several dimensions, the longest cycle in a shuffled deck and more. For some of them they write that the older methods could not do it.

**Read closely.** Three things.

*Beyond the rim.* The theorem does not only ask for a function in the disc. It must have a slope in a region that reaches a little *beyond* the ring, everywhere except at the nail. In the proof the authors say of the angle of the notch that it is "obviously crucial" that it stays below 90 degrees. Then 1 + t/n grows along the road, and its n-th power kills everything far from the nail. For the wall of nails of Problem 13 there is no beyond, and the method is silent.

*A test for a formula.* On page 238 there is a function F(t) that is a sum of doublings:

$$\begin{aligned} F(t) = \frac{e^{-t}}{1+e^{-2t}} &+ \frac{e^{-2t}}{1+e^{-4t}} \\[6pt] &+ \frac{e^{-4t}}{1+e^{-8t}}+\dots \end{aligned}$$

Its expansion for small t, formula (6.14a), ends with a sum whose first term is $$\tfrac{2E_2}{1-2^{-1}}\cdot\tfrac{t^2}{(2!)^2}$$ with $$E_2$$ = 1, and this is t². You do not need their method to test this. Subtract the doubled: F(t) − F(2t) is only the first fraction, and that is ½/cosh t = ½ − t²/4 + … From the printed formula you get ½ + t² − (2t)² = ½ − 3t². *It does not fit.* The right term is t²/12, for t²/12 − 4t²/12 = −t²/4 ✓. The larger terms pass the test (the first one gives the ½), and only these matter for the result of the paper.

*Where does the bracket close?* On the same page the mean length of the longest cycle is G · n, with

$$G = \int_0^\infty\left[1-\exp\left(-\int_x^\infty\frac{e^{-t}}{t}\right)dt\right]dx$$

The dt stands outside of its integral. A misprint, and you find it by reading aloud: "the integral over t of what?" With the dt in its place G is 0.624. In a shuffled deck the longest cycle holds on average 62 per cent of the cards.

**Four things for a reader.**

- If a paper says "we may always assume that the dominant singularity occurs at z = 1", write down how you get back. Here it is the factor $$\rho^{-n}$$, and it is the largest of all.
- The sign ~ means that the quotient goes to 1. It does not say how soon. Test it with one number that you can count yourself.
- A formula with sums of doublings, squares or shifts can be tested by subtracting. Whatever is complicated cancels.
- Ask where a theorem stops. This one is written for "functions with a unique dominant singularity", and the planets have two. A bracket on the first page says that several nails on the ring can be treated as well. Look for such brackets.

## In code

Optional. Nothing later depends on it.

`ring` gets a list from the values on a ring, in both directions. `planets` calculates Uma's list with exact fractions.

```python
"""Lists from rings, and the list of the planets."""
import cmath
import math
from fractions import Fraction


def ring(f, r, low, high, places=512):
    """The numbers of the list of f, read off a ring with the radius r."""
    z = [r * cmath.exp(2j * math.pi * k / places) for k in range(places)]
    values = [f(w) for w in z]
    return [
        sum(v / w**n for v, w in zip(values, z)).real / places
        for n in range(low, high + 1)
    ]


def planets(n):
    """The list of y = e cos y, from e^0 to e^n, as exact fractions."""
    y, c, s = ([Fraction(0)] * (n + 1) for _ in range(3))
    c[0] = Fraction(1)
    for m in range(1, n + 1):
        y[m] = c[m - 1]
        steps = [(k + 1) * y[k + 1] for k in range(m)]
        c[m] = -sum(s[m - 1 - k] * d for k, d in enumerate(steps)) / m
        s[m] = sum(c[m - 1 - k] * d for k, d in enumerate(steps)) / m
    return y


def houses(z):
    return 20 / (2.5 - z - 1 / z)


def renewed(c, rho):
    """The same list in powers of s, with e = 2 rho s / (1 - s^2)."""
    n = len(c) - 1
    step = [2 * rho if k % 2 else 0.0 for k in range(n + 1)]

    def times(a, b):
        return [sum(a[j] * b[k - j] for j in range(k + 1))
                for k in range(n + 1)]

    total = [0.0] * (n + 1)
    for number in reversed(c):
        total = times(total, step)
        total[0] += float(number)
    return total


if __name__ == "__main__":
    print("houses -3 to 3")
    for r in (0.3, 1, 3):
        row = ring(houses, r, -3, 3)
        print(f"  ring {r:3}:", *(f"{round(t, 2) + 0.0:7.2f}" for t in row))

    c = planets(41)
    print("\n n   number   factor   border")
    for n in (3, 5, 7, 11, 21, 31, 41):
        q = abs(c[n] / c[n - 2])
        border = (q / (1 - 1.5 / n) ** 2) ** -0.5
        print(f"{n:2} {float(c[n]):12.4g} {float(q):8.4f} {border:8.4f}")

    t = 1.0
    for _ in range(30):
        t = 1 / math.tanh(t)
    rho = t / math.cosh(t)
    new, true = renewed(c, rho), 0.5
    for _ in range(200):
        true = 0.7 * math.cos(true)
    s = (math.hypot(rho, 0.7) - rho) / 0.7
    print(f"\nborder {rho:.6f}, comet with e = 0.7: {true:.6f}")
    for m in (1, 2, 3, 5, 10, 20):
        old = sum(float(c[k]) * 0.7**k for k in range(2 * m))
        fresh = sum(new[k] * s**k for k in range(2 * m))
        print(f"{m:3} terms: old {old:.6f}   new {fresh:.6f}")
```

It prints:

```text
houses -3 to 3
  ring 0.3:    0.00    0.00    0.00    0.00  -20.00  -50.00 -105.00
  ring   1:    1.67    3.33    6.67   13.33    6.67    3.33    1.67
  ring   3: -105.00  -50.00  -20.00    0.00    0.00    0.00    0.00

 n   number   factor   border
 3         -0.5   0.5000   0.7071
 5       0.5417   1.0833   0.6725
 7      -0.7514   1.3872   0.6671
11       -1.993   1.6900   0.6643
21        46.51   1.9607   0.6631
31        -1590   2.0606   0.6629
41      6.4e+04   2.1125   0.6628

border 0.662743, comet with e = 0.7: 0.583989
  1 terms: old 0.700000   new 0.570379
  2 terms: old 0.528500   new 0.583216
  3 terms: old 0.619538   new 0.583933
  5 terms: old 0.605242   new 0.583989
 10 terms: old 0.570790   new 0.583989
 20 terms: old 0.569987   new 0.583989
```

The first table is the row of houses. The same function, the same formula, three rings: the ring decides which list you get. The second table shows the factors from term to term for the planets, and in the last column a correction for the root in the nail. It comes down to 0.6628, so the list alone gives away the border 0.6627. In the third table the two ways fight for the comet.

**Your turn.** Count the results of races with exact whole numbers. Then compare with the nearest nail, and with three nails together. Up to how many runners does rounding give the exact number?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
from decimal import Decimal, getcontext

getcontext().prec = 60


def races(n):
    """How a race of 0, 1, ... n runners can end, ties allowed."""
    ways = [1]
    for m in range(1, n + 1):
        ways.append(sum(math.comb(m, k) * ways[m - k]
                        for k in range(1, m + 1)))
    return ways


def rest(ways, n, pairs):
    """What the nail at ln 2 and some pairs above and below still miss."""
    many = math.factorial(n)
    miss = ways[n] - many / (2 * Decimal(2).ln() ** (n + 1))
    for k in range(1, pairs + 1):
        z = complex(math.log(2), 2 * math.pi * k)
        miss -= Decimal(many * (z ** -(n + 1)).real)
    return float(miss)


ways = races(40)
print(" n   one nail  three nails   five nails")
for n in (3, 5, 10, 16, 17, 20, 30):
    print(f"{n:2}", *(f"{rest(ways, n, p):12.3g}" for p in range(3)))
for p in range(2):
    good = 0
    while good < 40 and abs(rest(ways, good + 1, p)) < 0.5:
        good += 1
    print(f"nails used: {2 * p + 1}, exact up to {good} runners")
```

```text
 n   one nail  three nails   five nails
 3      0.00371     0.000309     7.55e-05
 5     -0.00152    -3.18e-05    -3.27e-06
10     -0.00527    -1.66e-06    -1.37e-08
16        0.487     3.38e-06     2.54e-09
17        0.542     -3.1e-06    -3.09e-09
20         27.5     1.78e-05     2.77e-09
30     1.04e+07      -0.0211    -1.03e-07
nails used: 1, exact up to 16 runners
nails used: 3, exact up to 33 runners
```

The table shows what is still missing. With one nail rounding is exact up to sixteen runners. With the next pair it goes on to 33. Each further pair pushes the border out again, and all nails together give the exact number.

</details>
