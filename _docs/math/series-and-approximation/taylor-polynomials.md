---
title: "Taylor Polynomials"
description: "Your screen shows a rival's car, but the last news about it is a fifth of a second old. Where is it now? Know its place, and you are 6 metres off. Know its speed too, and it is 36 centimetres, with the acceleration one and a half. Every derivative at one point carries you farther into the neighbourhood. You learn to build the polynomial that touches a curve as closely as possible, to see how large its miss is before you calculate it, and to notice when the part you threw away was the only one that mattered. A telescope mirror, a siren, a courier in the wind and a neural network that loses half its weights show what it is good for."
level: Intermediate
time: 4 h
math: true
prereqs:
  - /math/series-and-approximation/power-series/
  - /math/differential-calculus/linear-approximation-and-error-propagation/
  - /math/differential-calculus/the-second-derivative/
  - /math/differential-calculus/lhopitals-rule/
next:
  - /math/series-and-approximation/the-series-everyone-uses/
---

## The problem

You drive a racing game against somebody on another continent. Your computer does not know where the other car *is*. It only knows what the last message said, and that was 0.2 seconds ago. It must draw the car all the same, sixty times a second. Where?

The car goes round a fast bend. Its speed is 30 metres per second (108 kilometres an hour), and the bend has a radius of 50 metres. Four programmers have four answers.

- **Ann** draws the car where the message said it was. She uses the place and nothing else.
- **Ben** also takes the speed from the message. He lets the car roll on, straight ahead.
- **Cem** takes the acceleration too. His car bends its way.
- **Dee** adds how the acceleration *changes*.

After 0.2 seconds the true car has moved on round the bend. This is how far each drawing is away from it, in metres:

| who knows what | after 0.2 s | 2 s | 5 s |
| --- | --- | --- | --- |
| Ann: place | 6.00 | 56 | 100 |
| Ben: + speed | 0.36 | 35 | 174 |
| Cem: + acceleration | 0.014 | 14 | 190 |
| Dee: + its change | 0.0004 | 4 | 150 |

{% include figure.html name="ty-car" caption="The true way of the car, and where the four drawings go from the same message. The dots are one second apart." %}

The first column is a small miracle. All four know the car at *one* moment only. But each further derivative at that moment makes the miss 15 to 35 times smaller. In the last column the miracle is gone. If the connection breaks for five seconds, Ann's car, which just stands there, is the best of the four.

So here are the questions of this lesson. How do you turn what you know at one point into the best guess for the neighbourhood? How large is the miss, before you know the truth? How far does the guess carry? And which part of it may you leave away?

## Building the idea

### Step 1: Agree with the curve, once, twice, three times

Take any function f and a place a. Call the step away from it h, so that you want f(a + h).

**Order 0.** Use f(a). A flat line.

**Order 1.** Use the slope too: f(a) + f′(a) · h. That is the tangent, lesson 9.9.

**Order 2.** The tangent misses because the curve bends. So take a parabola that has the same height, the same slope *and the same bend* at a. What must stand before h²? Differentiate c · h² twice: you get 2c. That must be f″(a). So c = ½ f″(a).

You know this ½ from another place. A car that starts with the acceleration g has gone ½gt² after the time t, not gt². While it speeds up it goes, on average, only half of the final speed.

**Order 3.** Now the third derivative must agree as well. Differentiate c · h³ three times: 3 · 2 · 1 · c = 6c. So c = f‴(a)/6.

And so on. Differentiating $$h^k$$ k times leaves k! (lesson 9.3). All lower powers have become 0 by then, and all higher ones still contain an h and are 0 at h = 0. So each coefficient takes care of exactly *one* derivative, and none disturbs another. The result is the **Taylor polynomial** of order n at a:

$$\begin{aligned} P_n(h) = {} & f(a) + f'(a)\,h + \frac{f''(a)}{2!}\,h^2 \\[4pt] & + \frac{f'''(a)}{3!}\,h^3 + \dots + \frac{f^{(n)}(a)}{n!}\,h^n \end{aligned}$$

*It is the polynomial that has the same value and the same first n derivatives as f at the place a.* Nothing more is in it. It knows f at one single point, but there it knows it very well.

{% include figure.html name="ty-touch" caption="A curve and its Taylor polynomials of order 0, 1, 2 and 3 at the same point. Close to the point each one lies nearer to the curve than the one before. Far away there is no such order." %}

### Step 2: Three lines of a table

To write one down you need a table with three columns: the derivative, its value at a, and that value divided by k!. Take f(x) = √x at a = 100. There the root is easy.

| k | derivative | at 100 | divided by k! |
| --- | --- | --- | --- |
| 0 | $$x^{1/2}$$ | 10 | 10 |
| 1 | $$\tfrac12 x^{-1/2}$$ | 0.05 | 0.05 |
| 2 | $$-\tfrac14 x^{-3/2}$$ | −0.00025 | −0.000125 |

So √(100 + h) ≈ 10 + 0.05h − 0.000125h². For √104 that is 10 + 0.2 − 0.002 = 10.198. True: 10.198039.

Two more, both at a = 0. They come up again and again.

For $$e^x$$ every derivative is $$e^x$$, and at 0 it is 1. So the coefficients are 1, 1, ½, 1/6: $$e^h \approx 1 + h + \tfrac{h^2}{2} + \tfrac{h^3}{6}$$. For the cosine the derivatives at 0 go 1, 0, −1, 0, 1, 0, … So $$\cos h \approx 1 - \tfrac{h^2}{2} + \tfrac{h^4}{24}$$.

Did you see these numbers in the last lesson? Of course. If a function *is* a power series, then its Taylor polynomials at 0 are the beginnings of this series. There can be only one list.

**Where should a be?** The place a must be one where you *know* f and its derivatives, and it should be near the place you want. For √104 take 100. For sin 50° take 45°. For ln 1.1 take 1. For ln 5 do not take 1.

### Step 3: Look at the first term that you leave out

How large is the miss? You need not know f(a + h) to tell. Go one order higher and see what would have come. *The miss is about as large as the first term that you left out.*

Ben left out ½ · a · t². The acceleration in the bend is v²/r = 900/50 = 18 metres per second squared. So his miss is about ½ · 18 · 0.04 = 0.36 metres. That is what the table says. Dee's miss after 0.2 seconds is even smaller than half a millimetre, and that too is the next term.

Now halve the step. A term with h² falls to a quarter, one with h³ to an eighth. So you can tell the order of a method by its misses:

| h | $$\cos h$$ | miss of 1 | miss of 1 − h²/2 |
| --- | --- | --- | --- |
| 0.4 | 0.92106 | 0.0789 | 0.001061 |
| 0.2 | 0.98007 | 0.0199 | 0.0000666 |
| 0.1 | 0.99500 | 0.0050 | 0.0000042 |

Going down, the third column falls by 4 each time, because the first missing term is h²/2. The last falls by 16. It misses by h⁴/24, for the h³ term of the cosine is 0.

This is a tool for work. *Halve the step and look at the factor.* If your program should have an error like h⁴, and it only falls by 4, then there is a mistake in it.

{% include figure.html name="ty-order" caption="Misses of the first four polynomials for e to the power h, on two logarithmic scales. The straight lines have the slopes 1, 2, 3 and 4. On the left, at small steps, high orders win by far. Towards h = 1 their advantage melts." %}

### Step 4: The words that papers use

When you stop after h¹, you have f **to first order**. After h², *to second order*. The rest is written as O(h²) or O(h³), the notation of lesson 8.6:

$$e^h = 1 + h + \frac{h^2}{2} + O(h^3)$$

Read it aloud: "plus something that is at most a constant times h³, when h is small". The O promises nothing about large h.

**An order counts from the place where you stand.** "To first order the period of a pendulum does not depend on the swing" means that the h¹ term is 0. It does not mean that there is no effect. The effect begins with h².

**And small means small compared with something.** For the car h = 2 seconds is not small, and 0.2 seconds is. What is it compared with? In 50/30 = 1.7 seconds the car turns by one radian. That is the clock of this motion. For √x at 100 the thing to compare h with is 100. Look for the ratio, and call *it* small.

### Step 5: Do not differentiate if you can calculate

The fourth derivative of 1/cos x is no pleasure. But you know the polynomial of the cosine. So use it. Taylor polynomials can be added, multiplied, put into each other and divided. There is one rule: *decide on the order first, and throw away every higher power at once.*

**Putting in.** $$e^{-x^2}$$ to order 4: put u = −x² into 1 + u + u²/2. That gives 1 − x² + x⁴/2. (u³/6 would be x⁶. Away.)

**Multiplying.** eˣ · cos x to order 3:

$$\begin{aligned} & \left(1 + x + \tfrac{x^2}{2} + \tfrac{x^3}{6}\right)\left(1 - \tfrac{x^2}{2}\right) \\[4pt] &\quad = 1 + x + \left(\tfrac12 - \tfrac12\right)x^2 + \left(\tfrac16 - \tfrac12\right)x^3 \\[4pt] &\quad = 1 + x - \tfrac{x^3}{3} \end{aligned}$$

**Dividing.** 1/cos x to order 4: cos x = 1 − u with u = x²/2 − x⁴/24. And 1/(1 − u) = 1 + u + u² + … So 1 + x²/2 − x⁴/24 + x⁴/4 = 1 + x²/2 + 5x⁴/24.

Is it certain that this gives the Taylor polynomial, and not some other one that is also close? Yes. *There is only one polynomial of order n whose miss, divided by hⁿ, goes to 0.* If you have found one by any trick, it is the right one. (The proof is in Problem 13.)

### Step 6: What remains when the first terms are gone

Often the first terms are 0, or they cancel. Then the first one that survives decides everything.

**Limits.** What is (x − sin x)/x³ for x → 0? sin x = x − x³/6 + … So the top is x³/6, and the limit is 1/6. No rule of L'Hôpital, no three rounds of derivatives. You *see* it.

**Flat places.** Let f′(a) = 0. Is there a hill, a valley, or neither? The second derivative decides, unless it is 0 as well. Then go on. Let the first term that is not 0 be c · hᵏ.

- k even: hᵏ is positive on both sides. A valley for c > 0, a hill for c < 0.
- k odd: it has different signs on the two sides. The curve is flat for a moment, and then it goes on in the same direction.

That is the rule from lesson 9.10. There you took it on trust. Now you can see why the later terms do not spoil it. Divide f(a + h) − f(a) by hᵏ. By the section on the miss below, this quotient goes to c. So close to a it has the sign of c, and f(a + h) − f(a) has the sign of c · hᵏ.

{% include figure.html name="ty-flat" caption="Three curves that are flat at the middle. What they do next is decided by the first power that survives." %}

{% include viz.html type="function-plot" family="hug" caption="A curve and its Taylor polynomial. Move the point of contact, raise the order, and watch how long the two stay together." %}

### Step 7: When more is not better

**Too far away.** A polynomial of order n ends like hⁿ, up or down without limit. The car of Dee leaves the map at some time, and it leaves it faster than Ann's. After 5 seconds the high orders are worse than standing still. *Every order has its own reach. Outside it you cannot count on more knowledge: the guess may be worse than the crudest one.*

**Bad numbers.** The derivatives must come from somewhere. Let the place be measured every 0.1 seconds, with an error of about a centimetre. Differences of such numbers, divided by 0.1 again and again, give the speed to about 0.14 metres per second and the acceleration to about 2.4 metres per second squared, which is fine beside 18. The change of the acceleration comes out with an error of about 45, and its true value is 10.8. What Dee adds is noise. Each derivative makes the noise louder, and at some order it is all you hear.

**A corner.** $$\lvert x \rvert$$ has no slope at 0. No derivative, no polynomial. The curve must be smooth at a.

**And the strange case.** The function $$e^{-1/x^2}$$, with the value 0 at x = 0, is so flat there that *all* its derivatives are 0. All its Taylor polynomials are 0. But the function is not. So the polynomials hug the curve better and better near the point, and still tell you nothing about what comes. Problem 12 looks at it closely. For the functions of the next lesson this does not happen, but it has to be *shown*.

## Where the formula comes from

**The coefficients.** Let P(h) = $$c_0 + c_1h + c_2h^2 + \dots + c_nh^n$$. Differentiate k times and put h = 0. The powers below k have vanished, those above k still contain h. Only $$k!\,c_k$$ is left. If this should be $$f^{(k)}(a)$$, then

$$c_k = \frac{f^{(k)}(a)}{k!}$$

There is no choice. So the polynomial exists, and there is just one.

**The miss.** Let f have n + 1 derivatives without jumps, and let $$R(h) = f(a + h) - P_n(h)$$ be the miss. At h = 0 the values of R, R′, R″ up to the n-th derivative are all 0, because f and P agree there. And the derivative number n + 1 of R is that of f, for P is used up.

How does R compare with $$h^{n+1}$$? Take the quotient. It has the form 0/0. Lesson 9.15 allows you to differentiate top and bottom. It is 0/0 again, and again, n + 1 times. Then

$$\lim_{h \to 0} \frac{R(h)}{h^{n+1}} = \lim_{h \to 0} \frac{f^{(n+1)}(a + h)}{(n+1)!} = \frac{f^{(n+1)}(a)}{(n+1)!}$$

This is the coefficient of the next term. So near a the miss *is* the first term left out, times a factor that goes to 1. (If that term is 0, the limit is 0, and the miss is of a still higher order.)

This says what happens for small h. How large the miss can be at a given h, say h = 2, is another question. Lesson 11.7 answers it.

**Power series.** Let $$f(x) = c_0 + c_1x + c_2x^2 + \dots$$ inside some radius. Lesson 11.3 allows you to differentiate term by term as often as you like. The same calculation gives $$c_k = f^{(k)}(0)/k!$$. The coefficients of a power series *are* derivatives. If you know the list, you get high derivatives for nothing.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Ask what stands before hᵏ so that the k-th derivative comes out right. Differentiating hᵏ k times gives k!, so divide by it. For the miss, write down the next term. For a new function, build it from old ones, fix the order first, and throw away what is higher.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: May the mirror stay a sphere?

You can grind a telescope mirror at home. Rub two discs of glass on each other in all directions, with sand and water between them. The upper one becomes hollow and the lower one bulges, and the hollow is a part of a *sphere*, because only a sphere fits itself in every position. But light from a star is brought to one point by a *parabola* (lesson 5.12). Turning the sphere into a parabola takes weeks of careful polishing. Is it necessary?

Your mirror is 150 millimetres wide, and its focal length is 750 millimetres.

**Asked.** How far are the sphere and the parabola apart? And does it matter?

**Plan.** Write the depth of the sphere as a Taylor polynomial in the distance r from the middle. The parabola is r² times a number. What is left is the difference.

**Work.** A sphere with the radius R has at the distance r from the middle the depth

$$s = R - \sqrt{R^2 - r^2} = R\left(1 - \sqrt{1 - z}\right)$$

with z = r²/R². That z is small, and it has no unit. So make the table for √(1 − z) at z = 0.

| k | derivative | at 0 | divided by k! |
| --- | --- | --- | --- |
| 0 | $$(1-z)^{1/2}$$ | 1 | 1 |
| 1 | $$-\tfrac12(1-z)^{-1/2}$$ | −1/2 | −1/2 |
| 2 | $$-\tfrac14(1-z)^{-3/2}$$ | −1/4 | −1/8 |
| 3 | $$-\tfrac38(1-z)^{-5/2}$$ | −3/8 | −1/16 |

So s = R(z/2 + z²/8 + z³/16 + …), and with z = r²/R²

$$s = \frac{r^2}{2R} + \frac{r^4}{8R^3} + \frac{r^6}{16R^5} + \dots$$

A parabola with the focal length f has the depth r²/(4f). For a hollow mirror f = R/2, so this is r²/(2R). *The first term of the sphere is the parabola.* To second order in r nobody can tell them apart. The difference begins with r⁴.

With R = 1,500 and r = 75 at the rim:

- first term: 5,625/3,000 = 1.875 mm
- second term: 31,640,625/27,000,000,000 = 0.00117 mm
- third term: about 0.0000015 mm

So at the rim the sphere is 1.17 thousandths of a millimetre too high. Is that much? The measure is the wave of light, which is 0.55 thousandths long.

One thing helps. You can move the eyepiece a little. That is the same as comparing with a slightly flatter or steeper parabola, and so you may take away any multiple of r². Let x = (r/75)², which runs from 0 to 1. Instead of 1.17x² you get 1.17(x² − x). This lies between 0 and −1.17/4 = −0.29. The mistake has shrunk to a quarter.

The light goes to the mirror and back, so its way is wrong by twice that: 0.59 thousandths, about one full wave. A rule from Lord Rayleigh allows a quarter of a wave, 0.14. So no: this mirror must be polished to a parabola.

{% include figure.html name="ty-mirror" caption="Difference between sphere and parabola from the middle to the rim, in thousandths of a millimetre. Upper curve: the parabola with the same focus. Lower curve: the best one. Dashed: what the rule allows." %}

**Close.** The formula also says which mirror is easier. The difference goes like r⁴/R³. For a mirror of 100 mm with a focal length of 1,000 mm it is 6,250,000/64,000,000,000 mm = 0.098 thousandths at the rim, a quarter of that after refocusing, and twice that for the light: 0.05. This mirror may stay a sphere.

*Check with the exact formula:* 1,500 − √(2,250,000 − 5,625) = 1.876173 mm. Take away 1.875, and 0.00117 is left ✓. Notice that you need ten digits of the root to get three digits of the answer. The polynomial gave them with a pocket calculator.

### Example 2: Your move. Who is moving?

An ambulance comes towards you at 30 metres per second. Its siren has 600 hertz. Because each wave starts a little nearer to you, the waves arrive closer together. You hear 600/(1 − b) hertz, where b is the speed divided by the speed of sound, 340 metres per second.

Now let the ambulance stand, and drive towards it at 30 metres per second. You run into the waves faster. You hear 600 · (1 + b) hertz.

- (a) Write both factors as Taylor polynomials of order 2 in b. Where do they differ?
- (b) Calculate both tones, and compare the difference with the first term in which the two formulas differ.
- (c) A good ear notices a difference of about 0.3 per cent. Up to which speed can nobody hear who is moving?
- (d) For light the factor is $$\sqrt{\tfrac{1+b}{1-b}}$$, with the speed of light in b. Write it to order 2 and compare it with the other two.

<details class="check" markdown="1">
<summary>Part (a): the two factors</summary>

1/(1 − b) = 1 + b + b² + … The other is 1 + b, exactly.

To first order they are the same. They differ from the second order on, by b².

</details>

<details class="check" markdown="1">
<summary>Part (b): the two tones</summary>

b = 30/340 = 0.0882. The moving siren: 600/0.911765 = 658.06 hertz. The moving listener: 600 · 1.08824 = 652.94 hertz. The difference is 5.1 hertz.

600 · b² = 600 · 0.00779 = 4.7 hertz. The first missing term tells you the size of the difference. The rest is b³ and what follows.

</details>

<details class="check" markdown="1">
<summary>Part (c): when nobody can hear it</summary>

b² must be below 0.003. So b is below 0.0548, and the speed is below 0.0548 · 340 = 18.6 metres per second. That is 67 kilometres an hour. In town it does not matter who is moving. Everybody who uses 1 + b for both works to first order, and does well.

</details>

<details class="check" markdown="1">
<summary>Part (d): light</summary>

Multiply under the root by (1 + b) above and below:

$$\sqrt{\frac{1+b}{1-b}} = \frac{1 + b}{\sqrt{1 - b^2}}$$

From Example 1 with z = b²: √(1 − b²) = 1 − b²/2, and one divided by that is 1 + b²/2. So the factor is (1 + b)(1 + b²/2) = 1 + b + b²/2.

It lies exactly in the middle between the other two. For light it makes no difference who is moving, so there can be one formula only. This is Einstein's of 1905. The three theories agree to first order. To decide between them you must measure the b² term. In 1938 Herbert Ives and G. R. Stilwell did it, with fast hydrogen atoms.

</details>

{% include figure.html name="ty-siren" caption="The three factors, with 1 + b taken away. What is left begins with b squared: once, half, and not at all." %}

### Example 3: Off the usual path. The wind that costs nothing

A bicycle courier rides 40 kilometres along the coast and the same way back. Without wind she rides 25 kilometres an hour. Today the wind makes her 10 kilometres an hour faster on the way out and 10 slower on the way back. How much longer does it take?

Her boss has learned to work to first order. Let x = 10/25 = 0.4. Each way takes 40/25 = 1.6 hours without wind. Then

$$\begin{aligned} \text{out:} \quad & \frac{1.6}{1 + x} \approx 1.6\,(1 - x) = 0.96 \\[4pt] \text{back:} \quad & \frac{1.6}{1 - x} \approx 1.6\,(1 + x) = 2.24 \end{aligned}$$

Together that is 3.2 hours, just as without wind.

**The wrong turn.** "What the wind takes on the way back, it has given on the way out. To first order it cancels. So the tour takes 3.2 hours, wind or no wind."

She comes home after 40/35 + 40/15 = 1.14 + 2.67 = 3.81 hours. That is 37 minutes late.

**What went wrong.** Every line is correct. To first order the effect *is* 0. But 0 to first order does not mean 0. It means that you have to look one order higher. Both ways have a term with x², and these two do not cancel. They add:

$$\begin{aligned} & 1.6\,(1 - x + x^2) + 1.6\,(1 + x + x^2) \\[4pt] &\quad = 3.2\,(1 + x^2) = 3.71 \end{aligned}$$

With the x⁴ that comes next it is 3.79. True is 3.81.

{% include figure.html name="ty-wind" caption="Time for the whole tour against the strength of the wind. The first order is a flat line. The effect begins with the square." %}

And the picture behind it: she rides *longer* in the bad wind than in the good one. So the bad wind counts more.

**How to notice.** There are two alarms. *First:* the leading terms cancel. Whenever that happens, throw the calculation away and begin again with one more order in every part. What you called "small" is now all you have. *Second:* ask what happens when the small number changes its sign. If the wind blows the other way, the tour takes just as long. So the answer is the same for x and for −x, and it can contain only *even* powers. You could have known before the first line that the first order would say nothing.

## What people get wrong

**The factorial is forgotten.** f(a) + f′h + f″h². The parabola bends twice as much as the curve. *How to notice:* differentiate your polynomial twice and put h = 0. Do you get f″(a)?

**The derivative keeps its x.** For ln x near 1 somebody writes ln x ≈ 0 + (1/x)(x − 1). That is not a line and not a polynomial. *How to notice:* the coefficients are *numbers*. Put a into every derivative before you do anything else.

**The step and the place are mixed up.** A polynomial for a = 100 is built in h, and then 104 is put in for h. *How to notice:* at h = 0 it must give f(a). Write x − a if you want to use x.

**Some terms of an order are missing.** In eˣ · cos x the x³ of eˣ is kept, but the x · x² is overlooked. *How to notice:* list for each power all the ways to make it. For x³: 0 + 3, 1 + 2, 2 + 1, 3 + 0.

**Half an order is kept.** 1 + u + u² with u = x + x² gives 1 + x + 2x² + 2x³ + x⁴, and somebody trusts the 2x³. But u³ would also bring an x³. *How to notice:* your result is as good as the first thing that you threw away, not as the last thing that you wrote.

**Degrees.** sin 5° is not about 5. *How to notice:* the derivative of the sine is the cosine only in radians (lesson 9.7).

**"More terms, better answer."** True close to a, false far away. *How to notice:* look at the last term. If it is not much smaller than the one before, you have gone too far.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Find the Taylor polynomials of order 3. Make the table for each one.

- (a) $$e^{2x}$$ at 0
- (b) $$\tfrac1x$$ at 1
- (c) $$\sqrt x$$ at 4
- (d) $$\sin x$$ at π/2
- (e) $$x^3 - 2x$$ at 2

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The derivatives are 1, 2, 4, 8. Divide by 1, 1, 2, 6: 1 + 2h + 2h² + 4h³/3.

(b) The derivatives of $$x^{-1}$$ are $$-x^{-2}$$, $$2x^{-3}$$, $$-6x^{-4}$$. At 1 that is 1, −1, 2, −6. So 1 − h + h² − h³.

(c) 2, 1/4, −1/32, 3/256. Divided by k!: 2 + h/4 − h²/64 + h³/512.

(d) 1, 0, −1, 0. So 1 − h²/2. The h³ is there, with the coefficient 0. The polynomial of order 3 is the same as that of order 2.

(e) 4, then 3 · 4 − 2 = 10, then 6 · 2 = 12, then 6. So 4 + 10h + 6h² + h³.

**Check.** (c) h = 0.4: 2 + 0.1 − 0.0025 + 0.000125 = 2.097625. True: √4.4 = 2.097618 ✓. (e) This one is not an approximation. Put h = x − 2 and multiply out: you get x³ − 2x back. A polynomial of degree 3 *is* its Taylor polynomial of order 3, at every place ✓.

**Answer:** (a) 1 + 2h + 2h² + 4h³/3. (b) 1 − h + h² − h³. (c) 2 + h/4 − h²/64 + h³/512. (d) 1 − h²/2. (e) 4 + 10h + 6h² + h³, exact.

</details>

**2.** Of a function you know only f(3) = 5, f′(3) = −2, f″(3) = 4 and f‴(3) = −6.

- (a) Write down $$P_3$$.
- (b) Estimate f(3.1) and f(2.8). Look at the last term each time. How many digits do you trust?
- (c) Estimate the slope at 3.1.
- (d) What do you say about f(5)?
- (e) At 3 the curve falls and bends upwards. Is there a valley near 3.5? Ask $$P_2$$, and then ask $$P_3$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 5 − 2h + 2h² − h³.

(b) h = 0.1: 5 − 0.2 + 0.02 − 0.001 = 4.819. The next term will be some number times 0.0001, so 4.82 is safe, unless the next derivative is very large. h = −0.2: 5 + 0.4 + 0.08 + 0.008 = 5.488. Here the next term is of the size 0.0016.

(c) Differentiate the polynomial: −2 + 4h − 3h². At h = 0.1: −1.63. (With each derivative you lose one order.)

(d) h = 2 gives 5 − 4 + 8 − 8 = 1. The terms grow. This number means nothing.

(e) $$P_2$$ has the slope −2 + 4h, which is 0 at h = 0.5. So "yes, at 3.5". $$P_3$$ has the slope −2 + 4h − 3h². The equation 3h² − 4h + 2 = 0 has the discriminant 16 − 24, which is negative. So "no, it falls for ever". The two orders contradict each other. Then neither can be believed at this distance.

**Check.** (e) At h = 0.5 the slope of $$P_3$$ is −2 + 2 − 0.75 = −0.75. The first two terms cancel, and the third alone decides. So h = 0.5 is not small here, and the fourth term, which nobody knows, could turn the answer round again ✓.

**Answer:** (a) 5 − 2h + 2h² − h³. (b) 4.819 and 5.488. (c) −1.63. (d) Nothing. (e) $$P_2$$ says yes, $$P_3$$ says no. You do not know enough.

</details>

**3.** Look at the two pictures. The thick curve is the function.

{% include figure.html name="ty-read" caption="Left: four Taylor polynomials at the same place. Right: three polynomials of order 2 at three places." %}

- (a) On the left, which of A, B, C, D has the order 0, 1, 2, 3?
- (b) What is the sign of f′ and of f″ at the place of contact?
- (c) On the right, at about which x does each of P, Q and R touch the curve? What is f″ like there?
- (d) Which of the three on the right would you use for x = 2?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) B is flat: order 0. D is a straight line that is not flat: order 1. A is a parabola: order 2. C bends down on the right and up again on the left, which no parabola does: order 3. (Close to the point C follows the curve best. Farther out on the right A happens to be nearer. So judge by the shape, or very close to the point.)

(b) The line D rises: f′ > 0. The parabola A opens downwards: f″ < 0.

(c) P touches at about −1.6, at the bottom of the valley, and opens upwards: f″ > 0. Q touches at about 0. It has the order 2 and is still a straight line: f″ = 0. R touches at about 1.6 at the top of the hill and opens downwards: f″ < 0.

(d) R. Its place is the nearest one.

**Check.** The curve is 1 + sin x. Its second derivative is −sin x: positive at −1.6, 0 at 0, negative at 1.6 ✓.

**Answer:** (a) B 0, D 1, A 2, C 3. (b) f′ > 0, f″ < 0. (c) −1.6 with f″ > 0, 0 with f″ = 0, 1.6 with f″ < 0. (d) R.

</details>

**4.** Build these at 0 from polynomials that you know. No derivatives.

- (a) $$x^2e^x$$ to order 4
- (b) $$\tfrac{1}{1 + x + x^2}$$ to order 3
- (c) $$\ln(\cos x)$$ to order 4
- (d) $$\tan x$$ to order 5, as sin x · (1/cos x)

Use $$\sin x = x - \tfrac{x^3}{6} + \tfrac{x^5}{120}$$, and $$\ln(1 + u) = u - \tfrac{u^2}{2} + \dots$$ from lesson 11.3.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Because of the x² you need eˣ only to order 2: x²(1 + x + x²/2) = x² + x³ + x⁴/2.

(b) Let u = x + x². Then 1/(1 + u) = 1 − u + u² − u³. Up to x³: u² = x² + 2x³, and u³ = x³. So 1 − x − x² + x² + 2x³ − x³ = 1 − x + x³.

(c) cos x = 1 + u with u = −x²/2 + x⁴/24. So ln(1 + u) = u − u²/2 = −x²/2 + x⁴/24 − x⁴/8 = −x²/2 − x⁴/12.

(d) In Step 5 you had 1/cos x = 1 + x²/2 + 5x⁴/24. Multiply:

$$\begin{aligned} & x + \left(\tfrac12 - \tfrac16\right)x^3 \\[4pt] &\quad + \left(\tfrac{5}{24} - \tfrac{1}{12} + \tfrac{1}{120}\right)x^5 \end{aligned}$$

The last bracket is (25 − 10 + 1)/120 = 16/120 = 2/15. So tan x = x + x³/3 + 2x⁵/15. Lesson 6.5 quoted this formula without a proof.

**Check.** (b) Another way: 1/(1 + x + x²) = (1 − x)/(1 − x³) = (1 − x)(1 + x³ + …) = 1 − x + x³ − … ✓. (d) x = 0.3: 0.3 + 0.009 + 0.000324 = 0.309324. True: 0.309336 ✓.

**Answer:** (a) x² + x³ + x⁴/2. (b) 1 − x + x³. (c) −x²/2 − x⁴/12. (d) x + x³/3 + 2x⁵/15.

</details>

**5.** Read off these limits for x → 0. Which is the first term that survives?

- (a) $$\frac{e^x - 1 - x}{x^2}$$
- (b) $$\frac{x - \arctan x}{x^3}$$
- (c) $$\frac{\tan x - \sin x}{x^3}$$
- (d) $$\frac{e^x + e^{-x} - 2}{1 - \cos x}$$
- (e) $$\frac{\cos x - e^{-x^2/2}}{x^4}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The top is x²/2 + … The limit is ½.

(b) arctan x = x − x³/3 + … The top is x³/3. The limit is ⅓.

(c) tan x − sin x = (x + x³/3) − (x − x³/6) = x³/2. The limit is ½.

(d) Top: eˣ + e⁻ˣ = 2 + x² + … because the odd powers cancel. So x². Bottom: x²/2. The limit is 2.

(e) cos x = 1 − x²/2 + x⁴/24, and with u = −x²/2 the other is 1 − x²/2 + x⁴/8. The first two terms cancel. 1/24 − 1/8 = −1/12.

**Check.** (e) at x = 0.5: cos 0.5 = 0.877583 and $$e^{-0.125}$$ = 0.882497. The difference is −0.004914, divided by 0.0625: −0.0786. That is close to −0.0833 ✓. (The bell curve and the cosine agree for a long time. Stage 14 makes use of that.)

**Answer:** (a) ½. (b) ⅓. (c) ½. (d) 2. (e) −1/12.

</details>

### In the wild

**6.** A small restaurant changes the oil of its fryer every T days. A change costs 60 euros, which is 60/T a day. Old oil soaks into the food, and that costs 2.40 euros a day for each day between changes. So

$$K(T) = \frac{60}{T} + 2.4\,T$$

euros a day.

- (a) Find the best T and the cost there.
- (b) Write T = 5(1 + x), so that x is the relative mistake. Expand K to order 3 in x.
- (c) The cook changes the oil after 6 days, or after 4. What does it cost more, by the polynomial and exactly?
- (d) Make a rule of thumb: how much does a mistake of 20 per cent in the choice cost? And one of 10 per cent?
- (e) The health office allows at most 4 days. Now the best choice is at the edge. Is a small mistake there as cheap?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) K′ = −60/T² + 2.4 = 0 gives T² = 25, so T = 5. K = 12 + 12 = 24 euros a day.

(b) 60/T = 12/(1 + x) and 2.4T = 12(1 + x). So

$$\begin{aligned} K &= 12\left(\frac{1}{1+x} + 1 + x\right) \\[4pt] &= 24 + 12x^2 - 12x^3 + \dots \end{aligned}$$

There is no term with x. There cannot be, at a minimum.

(c) 6 days: x = 0.2, K = 24 + 0.48 − 0.096 = 24.38. Exactly: 10 + 14.4 = 24.40. 4 days: x = −0.2, K = 24 + 0.48 + 0.096 = 24.58. Exactly: 15 + 9.6 = 24.60. Too early is a little worse than too late.

(d) The relative extra cost is x²/2. For 20 per cent that is 2 per cent, for 10 per cent it is half a per cent. *At an optimum, mistakes cost only their square.* It is not worth quarrelling over whether 5 or 5.5 days is right.

(e) K′(4) = −60/16 + 2.4 = −1.35. Here the slope is not 0. Somebody who changes after 3 days instead of 4 pays 27.20 instead of 24.60, which is 11 per cent more. The comfort of the square belongs only to an optimum with slope 0.

**Check.** (e) 60/3 + 7.2 = 27.2 ✓. First order alone: 24.60 + 1.35 = 25.95. The step is not small, so the bend counts too ✓.

**Answer:** (a) 5 days, 24 euros. (b) 24 + 12x² − 12x³. (c) 24.40 and 24.60. (d) 2 per cent and 0.5 per cent. (e) No. At the edge the first order counts.

</details>

**7.** Lay a board across a round log, so that its middle is on top. Push one end down a little. Does the board come back, or does it slide off? Let R be the radius of the log and b the height of the board's centre of mass above the place where it touches the log. If the board rolls on the log by the angle θ without slipping, its centre of mass has the height

$$H(\theta) = (R + b)\cos\theta + R\,\theta\sin\theta$$

A thing is stable when a small push *lifts* its centre of mass.

- (a) Expand H to order 2.
- (b) For which b is the board stable?
- (c) What happens at the border b = R? Go to order 4.
- (d) A log has a radius of 15 centimetres. How thick may a plank be? And what if a person stands on it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) (R + b)(1 − θ²/2) + Rθ² = R + b + ½(R − b)θ².

(b) For R > b the term with θ² is positive: a valley. The board comes back. For b > R it is a hill. The board falls.

(c) With b = R the second-order term is 0, and it says nothing. H = R(2 cos θ + θ sin θ). To order 4: 2 − θ² + θ⁴/12 + θ² − θ⁴/6 = 2 − θ⁴/12. The power is even and the sign is minus: a hill. At the border the board falls too, only at first very slowly.

(d) The centre of mass of a plank is in its middle, so b is half the thickness. It must be below 15 centimetres. So the plank may be nearly 30 centimetres thick. With a person on it the common centre of mass is about a metre above the log. That is far more than 15 centimetres. No balance board is stable with somebody on it. You stay up by steering.

{% include figure.html name="ty-board" caption="Left: the board rolls on the log. Right: the height of the centre of mass against the angle for a thin board, for one at the border and for a thick one." %}

**Check.** (c) θ = 0.5: 2 · 0.877583 + 0.5 · 0.479426 = 1.994879, and 2 − 0.0625/12 = 1.994792 ✓.

**Answer:** (a) R + b + ½(R − b)θ². (b) b < R. (c) −Rθ⁴/12: it falls. (d) Just under 30 centimetres. With a person it is never stable.

</details>

**8.** "The days are getting longer," says somebody on 24 December. In Paris the day has 8 hours of light at the winter solstice and 16 at the summer solstice. With t in days after the shortest day, a good model is

$$L(t) = 12 - 4\cos\frac{2\pi t}{365}$$

hours.

- (a) Expand L to order 2 at t = 0. Write the gain in seconds.
- (b) How much longer is the day three days, one week and two weeks after the solstice?
- (c) What does the first order say in late March, when L = 12? How long does it take there to gain as much as in the first two weeks of winter?
- (d) How good is the parabola after 30 days, and after 91?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 2π/365 = 0.017214. L = 12 − 4(1 − ½ · 0.017214² t²) = 8 + 0.0005927 t² hours. Times 3,600: a gain of 2.13 t² seconds.

(b) 3 days: 19 seconds. 7 days: 105 seconds. 14 days: 418 seconds, which is 7.0 minutes.

(c) At L = 12 the sine is at its steepest: 4 · 0.017214 = 0.06886 hours a day. That is 248 seconds, or 4.1 minutes, *each day*. The gain of the first two weeks of winter takes 1.7 days there. (The second-order term is 0 at this place. So the straight line is good for a long time.)

(d) 30 days: 2.134 · 900 = 1,921 seconds, 32.0 minutes. The model gives 31.3. After 91 days the parabola says 4.91 hours, the model 3.98. The angle is then a quarter of a circle, 1.57. That is not small.

**Check.** The next term is −4(0.017214 t)⁴/24. For t = 30 it is −0.0119 hours, or −0.7 minutes ✓.

**Answer:** (a) 2.13 t² seconds. (b) 19 seconds, 1.7 minutes, 7 minutes. (c) 4.1 minutes a day, so 1.7 days. (d) 32.0 against 31.3 minutes, and 4.91 against 3.98 hours.

</details>

**9.** Photographs taken with a simple wide-angle lens get darker towards the corners. Light that comes in at the angle θ to the axis arrives with the share $$\cos^4\theta$$.

- (a) Expand $$\cos^4\theta$$ to order 4. (Square the cosine, and square again.)
- (b) How dark is it at 10° and at 30°, by order 2, by order 4 and exactly?
- (c) Up to which angle is 1 − 2θ² right to 0.01?
- (d) To repair a picture, an app divides by $$\cos^4\theta$$. A programmer multiplies by 1 + 2θ² instead, "because it is the same to second order". What share of the light is still missing at 30° afterwards?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) cos²θ = (1 − θ²/2 + θ⁴/24)² = 1 − θ² + (1/4 + 1/12)θ⁴ = 1 − θ² + θ⁴/3. Squared again: 1 − 2θ² + (1 + 2/3)θ⁴ = 1 − 2θ² + 5θ⁴/3.

(b) 10° = 0.17453: order 2 gives 0.9391, order 4 gives 0.9406, exactly 0.9406. 30° = 0.52360: order 2 gives 0.452, order 4 gives 0.577, exactly (3/4)² = 0.5625.

(c) The first term left out is 5θ⁴/3. It is 0.01 for θ⁴ = 0.006, so θ = 0.278. That is 16°.

(d) At 30° the shortcut multiplies by 1.548. But 0.5625 · 1.548 = 0.871. So 13 per cent of the light is still missing. "The same to second order" was true, and 30° is not small.

**Check.** (c) 16° = 0.27925: exactly 0.8538, order 2 gives 0.8440. The difference is 0.0098 ✓.

**Answer:** (a) 1 − 2θ² + 5θ⁴/3. (b) 0.939, 0.941, 0.941 and 0.452, 0.577, 0.5625. (c) About 16°. (d) 13 per cent.

</details>

**10.** In a fridge at a steady 4 degrees milk keeps for a certain time. Bacteria grow faster when it is warmer: at 4 + s degrees by the factor $$r(s) = e^{0.2s}$$. Now take an old fridge whose temperature swings around 4 degrees. "On average it has 4 degrees, so nothing changes," says the owner.

- (a) Expand r to order 2 and take the average over time. What do you need to know about the swing?
- (b) Fridge A is at 1 degree half of the time and at 7 degrees the other half. How much faster do the bacteria grow on average? Compare with the exact value.
- (c) Fridge B swings like a sine wave between 1 and 7 degrees. (The average of the square of a sine is ½.)
- (d) How much colder must A be set to be as good as a steady fridge?
- (e) Write down the general rule: what is the average of f(X), if X swings around m? When is the average of f larger than f(m), and when smaller?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) r = 1 + 0.2s + 0.02s². The average of s is 0. So the average of r is 1 + 0.02 · (average of s²). You need only the average of the *squared* distance from 4 degrees.

(b) s² is always 9. So 1.18: 18 per cent faster. Exactly: $$\tfrac12(e^{0.6} + e^{-0.6})$$ = 1.185.

(c) The average of s² is 9/2 = 4.5. So 1.09, 9 per cent faster.

(d) Going down by d degrees multiplies everything by $$e^{-0.2d}$$. That must make up for 1.18: d = ln(1.18)/0.2 = 0.83 degrees.

(e)

$$\begin{aligned} & \text{average of } f(X) \approx f(m) \\[4pt] &\quad + \tfrac12 f''(m) \cdot \text{average of } (X - m)^2 \end{aligned}$$

It is larger than f(m) if f bends upwards, and smaller if it bends downwards. The first order gives nothing, because the ups and downs cancel. This is again the wind of Example 3.

**Check.** For the courier: the time 40/v bends upwards in v. So a changing speed makes the average time longer ✓.

**Answer:** (a) The average of s². (b) 18 per cent, exactly 18.5. (c) 9 per cent. (d) 0.83 degrees. (e) f(m) + ½f″(m) · average of (X − m)². Larger if f″ > 0.

</details>

### Stretch

**11.** A computer knows a function only at a few places with the distance h, and you want the slope at x.

- (a) What does (f(x + h) − f(x))/h give besides f′? Use Taylor polynomials.
- (b) And (f(x + h) − f(x − h))/(2h)?
- (c) At the left edge of the data there is nothing on the left. You have f(x), f(x + h) and f(x + 2h). Find numbers A, B, C so that (A f(x) + B f(x + h) + C f(x + 2h))/h is the slope with a miss of only the order h².
- (d) Test all three with $$e^x$$ at 0 and h = 0.1.

<details class="check" markdown="1">
<summary>Solution</summary>

Write f(x + h) = f + h f′ + ½h²f″ + ⅙h³f‴ + …

(a) f′ + ½h f″ + … A miss of first order.

(b) In f(x + h) − f(x − h) the even terms cancel. What remains is 2h f′ + ⅓h³f‴, so f′ + ⅙h²f‴. A miss of second order.

(c) f(x + 2h) = f + 2h f′ + 2h²f″ + (4/3)h³f‴. Collect:

- before f: A + B + C = 0
- before h f′: B + 2C = 1
- before h²f″: B/2 + 2C = 0

The third says B = −4C. Then −2C = 1, so C = −½, B = 2, A = −3/2. The miss comes from h³f‴: B/6 + 4C/3 = ⅓ − ⅔ = −⅓. So it is −⅓h²f‴. It is twice as large as in (b), but of the same order.

(d) True is 1. (a) 0.105171/0.1 = 1.0517. (b) (1.105171 − 0.904837)/0.2 = 1.00167. (c) (−1.5 + 2.2103418 − 0.6107014)/0.1 = 0.99640.

**Check.** The predicted misses are 0.05, 0.0017 and −0.0033. Found: 0.0517, 0.0017 and −0.0036 ✓.

**Answer:** (a) ½h f″. (b) ⅙h²f‴. (c) A = −3/2, B = 2, C = −½, miss −⅓h²f‴. (d) 1.0517, 1.00167, 0.99640.

</details>

**12.** The invisible function. Let $$f(x) = e^{-1/x^2}$$ for x ≠ 0, and f(0) = 0.

- (a) Calculate f at 1, 0.5, 0.3, 0.2 and 0.1.
- (b) Show that $$f(x)/x^n$$ goes to 0 for x → 0, for *every* n. (Put u = 1/x².)
- (c) Every derivative of f for x ≠ 0 is f times a sum of powers of 1/x. Conclude that all derivatives at 0 are 0.
- (d) What are the Taylor polynomials at 0? What is the radius of convergence of the Taylor series? What is its sum?
- (e) Lesson 11.3 said: one function, one list. Is this a contradiction?

{% include figure.html name="ty-ghost" caption="The function of this problem. Near 0 it is so flat that no power of x can catch it." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$e^{-1}$$ = 0.368, $$e^{-4}$$ = 0.018, $$e^{-11.1}$$ = 0.000015, $$e^{-25}$$ = 0.000000000014, and $$e^{-100}$$ has 43 zeros after the point.

(b) $$\lvert f(x)/x^n \rvert = u^{n/2}\,e^{-u}$$, and u goes to infinity. An exponential beats every power (lesson 8.6). So it goes to 0.

(c) f′(0) is the limit of (f(x) − 0)/x, which is 0 by (b) with n = 1. For the next one take (f′(x) − 0)/x. Here f′(x) = 2f(x)/x³. So it is 2f(x)/x⁴, and that goes to 0 too. In every round you have f(x) times a finite number of powers of 1/x, and by (b) each of these goes to 0.

(d) All are 0. The Taylor series is 0 + 0 + 0 + … It converges for every x, R = ∞, and its sum is 0. But f(x) is not 0 for any x except 0.

(e) No. Lesson 11.3 says: if f *is* a power series, then there is only one list. This f is not one. That you can write down a Taylor series, and that it even converges, does not yet mean that it converges *to f*.

**Check.** (b) with n = 10 and x = 0.1: $$e^{-100}/10^{-10}$$ is still smaller than $$10^{-33}$$ ✓.

**Answer:** (a) 0.37, 0.018, 0.000015, and then practically nothing. (b), (c) As shown. (d) All 0, R = ∞, sum 0. (e) No: f is not the sum of a power series.

(It is useful too. Take 0 on the left of 0 and $$e^{-1/x}$$ on the right, and you have a motion that starts from rest so gently that no derivative ever jumps, not the speed, not the acceleration, not the jerk, and none after them.)

</details>

**13.** There is only one.

- (a) Let P and Q be two polynomials of degree at most n, and let both have a miss that is small against $$h^n$$: $$(f - P)/h^n$$ and $$(f - Q)/h^n$$ go to 0. Show that P = Q. (Look at P − Q, and at its lowest term.)
- (b) So any trick is allowed. What is the ninth derivative of $$\sin(x^3)$$ at 0? And the tenth?
- (c) What are the eighth and the ninth derivative of 1/(1 + x²) at 0?
- (d) What is the hundredth derivative of $$x^2e^x$$ at 0?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) (P − Q)/hⁿ = (f − Q)/hⁿ − (f − P)/hⁿ goes to 0. Suppose that P − Q is not 0. Let c · hᵏ be its lowest term, with k at most n. Then (P − Q)/hᵏ goes to c. But (P − Q)/hᵏ is also (P − Q)/hⁿ times $$h^{n-k}$$, and that goes to 0. So c = 0. That is a contradiction. So P = Q.

(b) sin u = u − u³/6 + … with u = x³: x³ − x⁹/6 + … The coefficient of x⁹ is −1/6, and it is the ninth derivative divided by 9!. So the derivative is −362,880/6 = −60,480. There is no x¹⁰, so the tenth is 0.

(c) 1 − x² + x⁴ − x⁶ + x⁸ − … The coefficient of x⁸ is 1. So the eighth derivative is 8! = 40,320. The ninth is 0.

(d) x² · eˣ has before x¹⁰⁰ the coefficient of x⁹⁸ in eˣ. That is 1/98!. So the derivative is 100!/98! = 100 · 99 = 9,900.

**Check.** (d) for a small case: the third derivative of x²eˣ at 0 should be 3 · 2 = 6. By hand: the derivatives are (x² + 2x)eˣ, (x² + 4x + 2)eˣ, (x² + 6x + 6)eˣ. At 0: 6 ✓.

**Answer:** (a) As shown. (b) −60,480 and 0. (c) 40,320 and 0. (d) 9,900.

</details>

## In a paper

**The paper.** Yann Le Cun, John S. Denker and Sara A. Solla, "Optimal Brain Damage", in *Advances in Neural Information Processing Systems 2*, 1990. Eight pages.

**The question.** A network that reads handwritten digits has 2,578 adjustable numbers, its *weights*. It learned them from examples: they were changed step by step until the error E on the examples was as small as it would get. A network with fewer weights is faster, and it can even do better on digits that it has never seen. So which weights can you set to 0? The authors call the harm that this does the *saliency* of a weight:

> it is more than reasonable to define the saliency of a parameter to be the change in the objective function caused by deleting that parameter.

You could try it out, one weight after the other. That means 2,578 runs over all examples. The authors have a better idea. They ask the Taylor polynomial.

**The Taylor polynomial of an error.** Take one weight u alone, and let everything else stay as it is. Then E is a function of one variable. To delete the weight is to go from u to 0. So the step is h = −u. To second order

$$E(0) - E(u) \approx -E'(u)\,u + \tfrac12 E''(u)\,u^2$$

The learning has ended in a minimum. So E′(u) = 0, and the first term is gone. What remains is

$$s = \tfrac12\,E''(u)\,u^2$$

This is step 4 of the recipe in the paper, where $$h_{kk}$$ stands for the second derivative: "Compute the saliencies for each parameter: $$s_k = h_{kk}u_k^2/2$$".

The simple way is to delete the *smallest* weights. The formula shows what is wrong with this. A small weight in a steep valley may matter more than a large one in a flat valley. It is u² *times the bend* that counts.

{% include figure.html name="ty-prune" caption="The error as a function of one weight, for two weights of the small network in the program below. Left: the parabola and the true curve agree all the way down to 0. Right: the parabola is right only near the minimum, and the true harm is six times as large." %}

**Three things thrown away.** The full formula in the paper has all weights at once, and an O at the end. The authors name what they leave out, and why. That is how it should be done.

- *"Extremal"*: the first-order terms, since the network stands in a minimum.
- *"Diagonal"*: the terms with two different weights. It "assumes that the δE caused by deleting several parameters is the sum of the δE's caused by deleting each parameter individually".
- *"Quadratic"*: it "assumes that the cost function is nearly quadratic so that the last term in the equation can be neglected".

And they test it. The prediction is good up to about 800 deleted weights, 30 per cent of all.

> Beyond that point, the curves begin to split, for several reasons: the off-diagonal terms in equation 1 become disproportionately more important as the *number* of deleted parameters increases, and higher-than-quadratic terms become more important when *larger-valued* parameters are deleted.

**A sentence to stumble over.** About the minimum the paper says that the second derivatives are not negative there, "so any perturbation of the parameters will cause E to increase or stay the same". That is true for *small* steps. A minimum is a statement about the neighbourhood. But deleting is not a small step. It goes all the way to 0, as far as the weight is large. Is there a deeper valley over there? The parabola cannot know.

**Work it.**

- (a) A weight u = 0.2 has the bend E″ = 5. Another one, u = 1.0, has E″ = 0.05. Which one goes first by size, and which one by saliency?
- (b) Let E = (u − 1)⁴, with the minimum at u = 1. What is the saliency? What does deleting really cost? Which step of this lesson explains it?
- (c) Two weights do the same work: E = (u + v − 2)², with u = v = 1. Calculate the two saliencies. What does the sum predict for deleting both, and what is true?
- (d) Two weights work against each other: E = (u − v)², with u = v = 3. The same questions.
- (e) In both cases a term is missing. Expand (c) exactly at u = v = 1 for the steps h and k, and find it.
- (f) For two of the three simplifications there is a reason why the term is 0, or small if the step is small. For which one is there none?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) ½ · 5 · 0.04 = 0.1, and ½ · 0.05 · 1 = 0.025. By size the first one goes, by saliency the second one, although it is five times as large.

(b) E″ = 12(u − 1)² is 0 at u = 1. So the saliency is 0: "delete it, it costs nothing". In truth E(0) = 1. The second-order term is 0, and then it does not decide (Step 6). The first term that survives is h⁴ with h = −1.

(c) E″ = 2 for each. So ½ · 2 · 1 = 1 for each, and the sum predicts 2. In truth E(0, 0) = 4. When one of the two is gone, the other one matters more.

(d) ½ · 2 · 9 = 9 for each, so the sum predicts 18. In truth E(0, 0) = 0. Together they can go for nothing.

(e) (1 + h + 1 + k − 2)² = (h + k)² = h² + 2hk + k². The sum of the saliencies has h² and k². The term 2hk is missing. It is the "off-diagonal" one. With h = k = −1 it is 2, and that is the whole difference. In (d) it is −2hk = −18.

(f) "Diagonal". For "extremal" the reason is the place: in a minimum the slope is 0, however long the step is. For "quadratic" it is the size: with a small step h³ is small beside h². But the mixed term 2hk is of the same order as h² and k². It does not get small beside them, however small the steps are. The authors drop it because the full table of second derivatives would have 6.5 million entries by their count, and not because it is small. *That is a decision about cost, not about size.* For one single weight it makes no difference. For many at once it does.

</details>

**Four things for a reader.** When a paper writes "we approximate by a Taylor series", ask at once: around which place, and how long is the step? When a first-order term is missing, look for the sentence that says "at a minimum". When terms are dropped, ask of each one whether it is *small* or only *expensive*. And look for the figure in which prediction and truth are drawn together. This paper has it.

## In code

Optional. Nothing later depends on it.

The program trains a very small network: five units and 16 weights that should learn the curve sin 2x. Then it calculates the saliency of every weight and compares it with the truth, which it finds by really deleting the weight. The names a and d stand for the weights that come *after* the bent units, b and c for those inside.

```python
from math import sin, tanh
from random import Random

UNITS = 5                                   # tanh units in the network
POINTS = [k / 10 for k in range(-20, 21)]   # inputs from -2 to 2


def output(w, x):
    """A small network: a sum of tanh units and a constant."""
    y = w[-1]
    for i in range(0, 3 * UNITS, 3):
        y += w[i] * tanh(w[i + 1] * x + w[i + 2])
    return y


def error(w):
    """The mean squared miss of the network against sin 2x."""
    return sum((output(w, x) - sin(2 * x)) ** 2 for x in POINTS) / len(POINTS)


def slope(w):
    """The derivative of the error with respect to every weight."""
    g = [0.0] * len(w)
    for x in POINTS:
        miss = 2 * (output(w, x) - sin(2 * x)) / len(POINTS)
        g[-1] += miss
        for i in range(0, 3 * UNITS, 3):
            t = tanh(w[i + 1] * x + w[i + 2])
            g[i] += miss * t
            g[i + 1] += miss * w[i] * (1 - t * t) * x
            g[i + 2] += miss * w[i] * (1 - t * t)
    return g


def train(w, rounds, rate=0.05, memory=0.9):
    """Walk downhill, with some of the last step carried along."""
    step = [0.0] * len(w)
    for _ in range(rounds):
        step = [memory * s - rate * g for s, g in zip(step, slope(w))]
        w = [a + s for a, s in zip(w, step)]
    return w


def bend(w, k, h=0.001):
    """The second derivative of the error along weight k alone."""
    up, down = w[:], w[:]
    up[k] += h
    down[k] -= h
    return (error(up) - 2 * error(w) + error(down)) / h**2


def without(w, gone):
    """By how much the error grows when some weights are set to 0."""
    return error([0.0 if k in gone else v for k, v in enumerate(w)]) - error(w)


def trained():
    """The network of this example, after 8,000 rounds."""
    dice = Random(3)
    return train([dice.uniform(-1, 1) for _ in range(3 * UNITS + 1)], 8000)


if __name__ == "__main__":
    w = trained()
    print(f"error after training: {error(w):.7f}\n")
    print("weight    value     bend   predicted     true")
    rows = []
    for k, u in enumerate(w):
        name = "abc"[k % 3] + str(k // 3 + 1) if k < 3 * UNITS else "d"
        h = bend(w, k)
        rows.append((h * u * u / 2, name, u, h, without(w, {k})))
    for saliency, name, u, h, true in sorted(rows):
        print(f"  {name:<4}{u:9.3f}{h:9.4f}{saliency:11.4f}{true:10.4f}")
```

```text
error after training: 0.0000026

weight    value     bend   predicted     true
  b3     -0.429   0.0251     0.0023    0.0010
  c4     -0.120   1.5804     0.0114    0.0114
  c3     -1.408   0.0117     0.0116    0.0375
  c5      0.434   0.1249     0.0118    0.0116
  d       0.144   2.0000     0.0206    0.0206
  b5      1.268   0.0394     0.0317    0.1592
  a3      0.216   1.4369     0.0336    0.0336
  a5      0.494   1.2422     0.1513    0.1513
  b4      1.169   0.3858     0.2638    1.6841
  a4      1.686   1.1798     1.6770    1.6770
  a1      1.773   1.3654     2.1466    2.1466
  a2     -1.823   1.3662     2.2700    2.2700
  b1     -1.252   3.0366     2.3788    0.9674
  c1     -1.828   1.4862     2.4820    2.2433
  b2      1.247   3.2319     2.5123    1.0050
  c2     -1.831   1.5701     2.6331    2.3873
```

Look at the lines a1 to a5 and d. There prediction and truth agree to the last digit. The output is a sum in which these weights stand to the first power, so the error *is* a parabola in each of them. Inside the bent units it is not. For b4 and b5 the parabola promises a fifth or a sixth of the true harm, and for b1 and b2 it warns of more than twice too much. And look at c3. Ten of the weights are smaller than its 1.408, but it is one of those that matter least.

**Your turn.** Delete more and more weights without training again. Once in the order of the saliencies, once in the order of their size. Print the true growth of the error, and beside it the sum of the saliencies.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.


w = trained()
saliency = [bend(w, k) * u * u / 2 for k, u in enumerate(w)]
by_bend = sorted(range(len(w)), key=lambda k: saliency[k])
by_size = sorted(range(len(w)), key=lambda k: abs(w[k]))
print("deleted   by saliency   predicted   by size")
for n in range(1, 10):
    print(f"{n:5d}{without(w, by_bend[:n]):14.4f}",
          f"{sum(saliency[k] for k in by_bend[:n]):11.4f}",
          f"{without(w, by_size[:n]):10.4f}")
```

```text
deleted   by saliency   predicted   by size
    1        0.0010      0.0023     0.0114
    2        0.0119      0.0137     0.0081
    3        0.0765      0.0253     0.0212
    4        0.0356      0.0371     0.0212
    5        0.0038      0.0577     0.0038
    6        0.1193      0.0894     0.1193
    7        0.1193      0.1230     2.6841
    8        0.1193      0.2744     1.5015
    9        2.6841      0.5382     0.4445
```

At 7 and 8 weights the saliency is far better: 0.12 against 2.68 and 1.50. But at 2, 3, 4 and 9 weights the order by size is ahead, and at 5 and 6 there is no difference. One small network is no proof, neither for the method nor against it. And see how the error *falls* when the fourth and the fifth weight go. Unit 3 had pulled the whole curve down by about 0.19, and the constant d = 0.144 lifted it up again. The first and the third deletion switch unit 3 off. From then on the lift is nothing but harm, and without it the network is better. That is part (d) from above: two weights that work against each other. No sum of saliencies can see it. It needs the mixed terms.

</details>
