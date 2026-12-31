---
title: "Second-Order Linear Equations"
description: "A door slams, so the caretaker turns the screw. Now it needs a quarter of a minute and the lock no longer catches. You learn what the screw does. The law of the door has order two, and a quadratic equation is hidden in it. Its two roots say everything: whether something swings, creeps, grows or runs away, and how long it takes. With this you read a law from a recording, find out why a certified door still bangs, stop a railway wagon, and see why a tired driver weaves. In the paper a famous recipe for learning machines turns out to be a ball with friction."
level: Advanced
time: 5 h
math: true
prereqs:
  - /math/differential-equations/first-order-linear-equations/
  - /math/complex-numbers/rotating-arrows/
  - /math/algebra-refresher/quadratics/
next:
  - /math/differential-equations/forced-and-damped-oscillators/
---

## The problem

The door of an office has a closer: a box at the top with a spring that pulls the door shut, and with oil that brakes. The door slams. People complain. There is a screw on the box, and the caretaker turns it. The oil now brakes harder.

The next day there are other complaints. The door needs almost a quarter of a minute. And in the end it leans against the frame so softly that the lock does not catch. All night long it stood open.

**Where is the right place for the screw?** Is there one at all, at which the door is quick, does not slam and still closes?

Write y for the angle by which the door is open. Three things decide how it moves. Its mass is slow to change its speed. The spring pulls it back, and the oil brakes. Measured per unit of mass, the law is

$$y'' = -k\,y - c\,y'$$

The number k says how hard the spring pulls. The number c is the **friction**, and it is what the screw changes. We measure the time such that k = 1, which for this door means in seconds:

$$y'' + c\,y' + y = 0$$

The order is two, so two numbers fix a story: the angle at the start and the speed at the start.

{% include figure.html name="sl-door" caption="The same door, let go at 90 degrees, with four positions of the screw. Where a curve hits the frame, its slope is the bang." %}

## Building the idea

### Step 1: Try the only thing you know

In lesson 15.2 everything that fades at a fixed rate faded like $$e^{rt}$$. Try it here, with an r that you do not know yet. Each derivative brings a factor r:

$$r^2 e^{rt} + c\,r\,e^{rt} + k\,e^{rt} = 0$$

The exponential is never 0, so divide by it:

$$r^2 + c\,r + k = 0$$

This is the **characteristic equation**. *A differential equation has become a quadratic equation.* You have done the same with sequences in lesson 5.6. There you tried xⁿ, and $$e^{rt}$$ is the same thing in a world where the time does not jump.

Take the screw at c = 2.5. Then r² + 2.5r + 1 = 0, and the roots are −0.5 and −2 (their sum is −2.5 and their product 1). So there are two *pure motions*, $$e^{-0.5t}$$ and $$e^{-2t}$$. The law is linear, so every sum of them is a motion too:

$$y = A\,e^{-0.5t} + B\,e^{-2t}$$

Two free numbers for two starting numbers. The door is let go at 90 degrees without speed:

$$A + B = 90 \qquad -0.5A - 2B = 0$$

This gives A = 120 and B = −30.

{% include figure.html name="sl-two" caption="The door with c = 2.5 is a sum of two pure motions. After two seconds the quick one is gone." %}

What does a pure motion look like? In it the speed is always r times the place. Somebody who pushes the door at 90 degrees with exactly 180 degrees a second towards the frame gets the quick motion alone. With 45 it is the slow one alone. Every other start is a mixture. And the quick part dies out first. **In the end the slow root rules**, the one nearer to 0. Down to 1 degree it takes until 120$$e^{-0.5t}$$ = 1, so 2 ln 120 = 9.6 seconds. With still more oil, c = 3.3, it is 14 seconds. That is the complaint of the second day.

### Step 2: When the roots are complex

Now c = 1.2, less oil. The equation r² + 1.2r + 1 = 0 has the roots

$$r = -0.6 \pm \sqrt{0.36 - 1} = -0.6 \pm 0.8\,i$$

In lesson 7.9 you met such pairs as turning arrows. The real part says how fast the arrow shrinks, the imaginary part how fast it turns. Seen from the side, this is a swing that dies out. If one wants to avoid complex numbers in the result, one takes the two real motions that are in it:

$$y = e^{at}\,(A\cos bt + B\sin bt)$$

with a = −0.6 and b = 0.8. At the start y = A = 90. The speed there is aA + bB = 0, so B = 0.6 · 90/0.8 = 67.5.

When does this door reach the frame? When 90 cos 0.8t + 67.5 sin 0.8t = 0, so tan 0.8t = −4/3. The first such angle is 2.214, and t = 2.77 seconds. *And with which speed?* Put it into the derivative. It is 17 degrees a second. Without any oil it would be 90. That is a gentle click, and the lock catches.

So the first answer to the caretaker is: *a little less oil than would be needed to stop all swinging*. Then the door arrives, and arrives with a small speed. A door that never bangs is a door that never closes.

### Step 3: When the two roots are one

Between the two cases lies c = 2. Then r² + 2r + 1 = (r + 1)², and there is only one root, −1. We have only one pure motion $$e^{-t}$$ and one free number, but two starting numbers. Something is missing.

Look at the equation in another way. Write D for "take the derivative". Then the law is

$$(D^2 + 2D + 1)\,y = (D + 1)(D + 1)\,y = 0$$

This is allowed, for D behaves here like a number: applying D + 1 twice gives y″ + 2y′ + y. Now call the inner part u = (D + 1)y. Then (D + 1)u = 0. So there are *two equations of the first order, one after the other*:

$$u' = -u \qquad y' = -y + u$$

The first one gives u = $$Be^{-t}$$. The second one says: y is a follower, and its input fades at the same rate as y itself. You know this from the pond in lesson 15.2. There comes a factor t:

$$y = (A + B\,t)\,e^{-t}$$

For the door A = 90 and B = 90. This c is called the **critical friction**. In general it is c = 2√k, where the root of the quadratic formula is 0.

The same view helps for all c. *An equation of order two is two followers in a row.* For c = 2.5 it is (D + 0.5)(D + 2)y = 0.

### Step 4: Watch the roots walk

Turn the screw slowly from c = 0 upwards, and look at the two roots in the complex plane.

{% include figure.html name="sl-roots" caption="The two roots for k = 1 and growing friction c. They walk along a circle, meet at −1 and part again." %}

The product of the roots is k = 1. As long as they are a complex pair, the product is the square of their distance from 0. So they stay *on a circle*. Their sum is −c, so they walk to the left. At c = 2 they meet. From then on they are real, and their product is still 1. If one goes to the left, the other must come back towards 0.

This picture answers the question of the caretaker once and for all. How long it takes is decided by the root that is nearest to the vertical axis. It gets further away up to c = 2, and then it comes back. *Friction first helps and then hinders.* In papers a motion with less than the critical friction is called **underdamped**, and one with more is **overdamped**. The share c/(2√k) is the **damping ratio**.

{% include viz.html type="function-plot" family="closer" caption="Left: the two roots. Right: the motion that starts at 1." %}

*Try it:* leave k at 1 and move the friction from 1.2 to 3. Watch the value "below 2 per cent from". It is 5.9 at 1.2, it jumps down to 3.8 at 1.6, and at 2 it is 5.8 again. Why is that better than the critical friction? With 1.6 the motion goes a little past 0, by less than 2 per cent, and is there. Against 1.6 the critical one wins only if you ask for a much finer goal, a millionth for example. And even then a friction just below 2 is quicker still (problem 12). This is why measuring instruments are mostly built with a damping ratio of 0.6 to 0.8.

### Step 5: All signs

So far c and k were positive. Other signs occur too. If k is negative, the "spring" pushes away: a pencil on its tip. If c is negative, the motion is pushed on instead of braked: a squeaking brake, a flag, a violin string under the bow.

{% include figure.html name="sl-map" caption="Every law y″ + cy′ + ky = 0 is a point on this map. The curve is k = c²/4." %}

Only in the right upper quarter does everything die out:

> **Both roots lie on the left side exactly if c > 0 and k > 0.**

You can see this from sum and product. If both real parts are negative, the sum −c is negative, and the product k is positive. The other way round: let c > 0 and k > 0. If the roots are complex, their real part is −c/2, on the left. If they are real, the product says that they have the same sign, and the sum says that it is minus.

For k < 0 the roots are real with different signs. There is one pure motion that comes in and one that runs away. Only a start that hits the first one exactly ends at 0.

### Step 6: Read the law from a recording

Often nobody knows c and k. But one can watch. A swing that dies out shows two things: the time T of one full swing, and the factor q by which each top is smaller than the last one. Then

$$b = \frac{2\pi}{T} \qquad a = \frac{\ln q}{T}$$

and since the roots are a ± bi,

$$c = -2a \qquad k = a^2 + b^2$$

*Two readings with a watch and a ruler, and the law is known.* This is how one finds the friction of bridges, towers and car springs. Nobody could calculate it from the plans.

## Where the formula comes from

Why should $$e^{rt}$$ be enough? We guessed it. Could there be a quite different motion that we have missed?

Take the law with the two roots r and s. Sum and product say c = −(r + s) and k = rs. So

$$y'' + c\,y' + k\,y = y'' - (r + s)\,y' + rs\,y$$

and this is (D − r)(D − s)y. Now let y be *any* solution, found in whatever way. Call u = y′ − sy. Then

$$u' - r\,u = y'' - (r + s)\,y' + rs\,y = 0$$

By lesson 15.2 this has only the solutions u = $$Be^{rt}$$. So y obeys

$$y' - s\,y = B\,e^{rt}$$

which is again an equation of the first order. Multiply by the factor $$e^{-st}$$:

$$\bigl(e^{-st}y\bigr)' = B\,e^{(r-s)t}$$

If r and s are different, the integral is an exponential plus a constant, and y is a sum of $$e^{rt}$$ and $$e^{st}$$. If they are equal, the right side is the constant B, its integral is Bt + A, and

$$y = (A + Bt)\,e^{rt}$$

*Nothing else is possible.* We did not guess this time. And the calculation did not ask whether r and s are real. For complex roots it is the same, and Euler's formula turns the two exponentials into the cosine and the sine.

The two free numbers always fit the two starting numbers. For different roots, A + B = y₀ and rA + sB = v₀ have the determinant s − r, and this is not 0. So the solutions form a space of dimension two, like a null space in lesson 12.9. For order three there are three roots and three followers in a row, and so on.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Put $$e^{rt}$$ in, and each derivative becomes a factor r. Solve the quadratic equation. Then read the roots: left means fading, right means growing, above and below the axis means swinging. If only one root comes out, the second motion has a factor t.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The ladder that will not stand still

**Asked.** The ladder of a fire engine is out to its full 30 metres. Whenever somebody on it stops climbing, the top sways. Before one steps over to a window, it should move by at most 5 centimetres to each side. At a training a phone at the top recorded the swing. The first top is 60 centimetres. One full swing takes 2.5 seconds, and each top is a fifth smaller than the one before. How long must they wait? And the maker offers a device that makes the friction ten times as large. What does that bring?

**Plan.** The two readings T = 2.5 and q = 0.8 give a and b (Step 6). The waiting time needs only q. For the device one needs c and k, and then the roots again.

**Work.** *The waiting.* After n swings the top is 60 · 0.8ⁿ. It is 5 when 0.8ⁿ = 1/12. So n = ln 12/ln 1.25 = 2.485/0.2231 = 11.1 swings, and these are 11.1 · 2.5 = 28 seconds. *Half a minute for each step to a window.*

{% include figure.html name="sl-ladder" caption="The recording. The tops lie on a curve that fades like the powers of 0.8." %}

*The law.* a = ln 0.8/2.5 = −0.0893 per second, and b = 2π/2.5 = 2.513 per second. So

$$\begin{aligned} c &= 0.1785 \\[4pt] k &= 0.0893^2 + 2.513^2 = 6.32 \end{aligned}$$

The critical friction would be 2√6.32 = 5.03. The ladder has 3.5 per cent of that. Steel and aluminium brake very little by themselves.

*With the device.* c = 1.785. The roots are

$$\begin{aligned} r &= -0.893 \pm \sqrt{0.797 - 6.32} \\[4pt] &= -0.893 \pm 2.35\,i \end{aligned}$$

The swing now shrinks like $$e^{-0.893t}$$. It is down to a twelfth after 2.485/0.893 = 2.8 seconds. *Ten times the friction, a tenth of the waiting.*

**Close.** The time of a swing has hardly changed: 2π/2.35 = 2.67 seconds and not 2.5. That is typical. Weak friction decides how long it lasts, and the spring decides how fast it goes. This is why one can count the swings of a bridge without knowing anything about its friction.

Two warnings belong to it. With two people in the basket the mass is larger, k = pull per mass is smaller, and everything becomes slower. The numbers hold for *this* ladder with *this* load. And the factor 0.8 was read from large swings. With very small ones the friction of the joints can be different. So one records on to the end, and checks whether the last tops still shrink by a fifth.

### Example 2: Your move. The end of the track

At the end of a track there is a buffer. A wagon rolls against it with 1.5 metres a second. The buffer has a spring, and for this wagon k = 4 per second squared. An engineer can choose the friction c. Call y how far the buffer is pressed in. A hook holds the wagon on the buffer until the buffer is back at y = 0. The start is y = 0 and y′ = 1.5.

- (a) No friction, c = 0. How far is the buffer pressed in, and what happens after that?
- (b) Find the critical friction and the motion with it. How far now?
- (c) People in the wagon feel the acceleration y″. How large is it in the first moment with the critical friction, and how large is it at most without friction?
- (d) A colleague proposes c = 1.6. Find y, and find how far the buffer is pressed in.
- (e) Compare the three. Which would you build for a wagon with passengers, and which for one with sand?

<details class="check" markdown="1">
<summary>Part (a): only a spring</summary>

r² + 4 = 0 has the roots ±2i. So y = A cos 2t + B sin 2t, with A = 0 and 2B = 1.5:

$$y = 0.75\sin 2t$$

It is pressed in by 75 centimetres. Then the spring pushes the wagon back, and at t = π/2 it leaves the buffer with 1.5 metres a second. *A spring alone does not stop the wagon. It sends it back.*

</details>

<details class="check" markdown="1">
<summary>Part (b): critical</summary>

2√4 = 4, so c = 4. The double root is −2, and y = (A + Bt)$$e^{-2t}$$. From y(0) = 0 comes A = 0. The speed at the start is B = 1.5. So

$$y = 1.5\,t\,e^{-2t}$$

The slope is 1.5(1 − 2t)$$e^{-2t}$$, which is 0 at t = 0.5. There y = 0.75/e = 0.276. It is 28 centimetres, and then it creeps back.

</details>

<details class="check" markdown="1">
<summary>Part (c): what one feels</summary>

The law says y″ = −4y − cy′. In the first moment y = 0, and only the friction works: y″ = −4 · 1.5 = −6 metres per second squared. That is more than half the weight of a person, and it comes *all at once*.

Without friction y″ = −4y, at most −4 · 0.75 = −3, and it comes slowly.

</details>

<details class="check" markdown="1">
<summary>Part (d): in between</summary>

r² + 1.6r + 4 = 0 has the roots −0.8 ± 1.833i, for 4 − 0.64 = 3.36 and √3.36 = 1.833. With y(0) = 0 only the sine is left, and 1.833B = 1.5, B = 0.818:

$$y = 0.818\,e^{-0.8t}\sin 1.833t$$

It is deepest where the slope is 0, so where tan 1.833t = 1.833/0.8 = 2.291. That is 1.833t = 1.159, t = 0.632. There y = 0.818 · 0.603 · 0.916 = 0.452. It is 45 centimetres.

In the first moment y″ = −1.6 · 1.5 = −2.4. The largest value comes a little later and is −2.6.

</details>

<details class="check" markdown="1">
<summary>Part (e): which one</summary>

| c | deepest | hardest | sent back with |
| --- | --- | --- | --- |
| 0 | 75 cm | 3.0 | 1.5 m/s |
| 1.6 | 45 cm | 2.6 | 0.4 m/s |
| 4 | 28 cm | 6.0 | almost 0 |

With passengers take the middle one. It is the mildest of all three. Sand feels nothing, and there the short way counts, and that the wagon stays.

And without the hook? A buffer can push but not pull. On the way back the friction holds the buffer, and the wagon leaves it as soon as the push is 0, so when y″ = 0. With c = 4 that is at t = 1, still 20 centimetres in, with 0.2 metres a second. *A law holds only as long as the things that it describes touch each other.*

{% include figure.html name="sl-buffer" caption="The three buffers. A dot marks where the wagon leaves the buffer again." %}

</details>

**Close.** "Critical" does not mean "best". It is the best answer to one question only: how to come to rest without swinging. Here the question was how hard it hurts, and the answer was another number. Always ask what is to be small: the way, the force, the time, or what comes back.

### Example 3: Off the usual path. The door that passed the test

**Asked.** After the trouble with the closer, an inspector sets the door to the critical friction c = 2, opens it to 90 degrees and lets it go. It closes without a sound. "Critically damped doors never pass zero", it says in the report. "This door cannot slam." The next morning it bangs again. Why?

**The wrong turn.** The caretaker thinks that the screw has moved, and turns it further. Now it bangs less often, but the lock does not catch.

**What went wrong.** The sentence in the report is true for a door that is *let go*. But people do not let it go. Someone in a hurry throws it shut, with 200 degrees a second. The general motion at c = 2 is

$$y = \bigl(y_0 + (v_0 + y_0)\,t\bigr)\,e^{-t}$$

With y₀ = 90 and v₀ = −200 this is (90 − 110t)$$e^{-t}$$. It is 0 at t = 90/110 = 0.82 seconds. The slope there is −110 · $$e^{-0.818}$$ = −48.5 degrees a second. *That is a bang, with the critical friction and all.*

{% include figure.html name="sl-push" caption="Three starts at 90 degrees, all with c = 2. The thin line is what the formula says behind the frame, where no door can be." %}

**How to notice.** The law has order two. So a test with one start has tested one motion out of a whole plane of motions. When you read "never" about such a system, ask: *with which speeds at the start?* The bracket gives the limit. It has a zero at a positive time exactly if v₀ < −y₀, so from 90 degrees a second on.

**The right way.** Does more friction help? With two real roots, a motion that starts with y₀ passes 0 if the push is faster than the *quick* pure motion, $$\lvert s\rvert$$ · y₀. For 200 degrees a second one needs s = −2.22. The product of the roots is 1, so the other one is −0.45, and c = 2.67. Then the thrown door stays silent, but the door that is let go needs 10.5 seconds down to 1 degree. One screw cannot do both. The makers know it. Good closers have more than one screw: one for the wide swing, one for the last degrees, where the door may speed up and snap in, and often a valve that brakes a thrown door harder. Then c depends on y and y′, and the law is not linear any more. (Lesson 15.7 has tools for that.)

**Close.** Nothing was wrong with the calculation in the report. It answered a smaller question than the one that was asked. *A linear law is fixed by its roots, but a motion is fixed by the roots and the start.*

## What people get wrong

- **Shifting the zero is forgotten.** For a weight on a spring, y″ = −4y + 9.81. People solve y″ = −4y and are off by 2.45. *How to notice:* put y = 0, y′ = 0 into the law. If it does not stay there, first look for the resting height and measure from it.
- **The minus sign of c gets lost.** From y″ = −ky − cy′ comes r² + cr + k = 0. With the wrong sign a door swings more and more. *How to notice:* the real part must be negative when something brakes.
- **"The equation gives −0.6 ± 0.8i, so the time of a swing is 0.8."** The 0.8 is an angular speed. The time is 2π/0.8. *How to notice:* the units. b is in radians per second.
- **One root, one constant.** With r = −1 twice, people write A$$e^{-t}$$ + B$$e^{-t}$$ and wonder why the start does not fit. These are not two motions. *How to notice:* count again. Order two needs two *different* motions.
- **"More friction, faster at rest."** Only up to the critical value. Beyond it the slow root comes back to 0. *How to notice:* calculate both roots, and look at the one nearer to 0.
- **Friction and "per cent of critical" are mixed up.** The critical value is 2√k, and k contains the mass. A damper that is right for the empty trailer is too weak for the full one. *How to notice:* ask for which load a value was given.
- **The recording began too late.** Two real roots look like a single exponential after a while. From the end of a recording one finds only the slow one. *How to notice:* draw ln y. If it is straight only at the end, something quicker was there before.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Find the roots, and say in a few words what every motion does in the long run.

- (a) y″ + 5y′ + 6y = 0
- (b) y″ + 6y′ + 9y = 0
- (c) y″ + 4y′ + 13y = 0
- (d) y″ − y′ − 2y = 0
- (e) y″ + 16y = 0
- (f) y″ + 3y′ = 0

<details class="check" markdown="1">
<summary>Solution</summary>

(a) r² + 5r + 6 = (r + 2)(r + 3), so −2 and −3. It creeps to 0, in the end like $$e^{-2t}$$.

(b) (r + 3)², so −3 twice. It creeps to 0 like (A + Bt)$$e^{-3t}$$.

(c) r = −2 ± √(4 − 13) = −2 ± 3i. It swings and fades like $$e^{-2t}$$.

(d) (r − 2)(r + 1), so 2 and −1. It runs away, except from a start with y′ = −y.

(e) r = ±4i. It swings for ever with the same size, and one swing takes 2π/4 = 1.57.

(f) r(r + 3) = 0, so 0 and −3. Then y = A + B$$e^{-3t}$$. It comes to rest, but at A and not at 0. Where it stops depends on the start.

**Check.** Sum and product in (c): −4 and 4 + 9 = 13. In (d): 1 and −2. Both fit.

**Answer:** (a) −2, −3: creeps back. (b) −3 twice: creeps back. (c) −2 ± 3i: swings and fades. (d) 2, −1: runs away. (e) ±4i: swings for ever. (f) 0, −3: comes to rest somewhere.

</details>

**2.** Find the motion.

- (a) y″ + 5y′ + 6y = 0, y(0) = 1, y′(0) = 0
- (b) y″ + 6y′ + 9y = 0, y(0) = 2, y′(0) = 0
- (c) y″ + 4y′ + 13y = 0, y(0) = 0, y′(0) = 6

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A + B = 1 and −2A − 3B = 0. So A = 3 and B = −2, and y = 3$$e^{-2t}$$ − 2$$e^{-3t}$$.

(b) y = (A + Bt)$$e^{-3t}$$ with A = 2. The slope at 0 is B − 3A = 0, so B = 6. Then y = (2 + 6t)$$e^{-3t}$$.

(c) y = $$e^{-2t}$$(A cos 3t + B sin 3t) with A = 0. The slope at 0 is 3B = 6, so B = 2. Then y = 2$$e^{-2t}$$ sin 3t.

**Check.** The law at t = 0 gives y″. In (a) it says y″ = −6, and the formula gives 3 · 4 − 2 · 9 = −6.

**Answer:** (a) 3$$e^{-2t}$$ − 2$$e^{-3t}$$. (b) (2 + 6t)$$e^{-3t}$$. (c) 2$$e^{-2t}$$ sin 3t.

</details>

**3.** Now backwards. Find a law y″ + cy′ + ky = 0 that has the given motions.

- (a) $$e^{-t}$$ and $$e^{-4t}$$
- (b) t$$e^{2t}$$
- (c) $$e^{-t}$$ cos 5t
- (d) 3 + $$e^{-2t}$$
- (e) $$e^{-t}$$ and sin t. Why does this fail?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The roots are −1 and −4, with the sum −5 and the product 4. So y″ + 5y′ + 4y = 0.

(b) A factor t means a double root, here 2. Sum 4, product 4: y″ − 4y′ + 4y = 0.

(c) The roots are −1 ± 5i. Sum −2, product 1 + 25 = 26: y″ + 2y′ + 26y = 0.

(d) The 3 is 3$$e^{0t}$$. So the roots are 0 and −2: y″ + 2y′ = 0.

(e) The first needs the root −1, the second needs i and −i. These are three roots, and an equation of order two has only two. The smallest law for both is (D + 1)(D² + 1)y = 0, of order three.

**Check.** (b): y = t$$e^{2t}$$, y′ = (1 + 2t)$$e^{2t}$$, y″ = (4 + 4t)$$e^{2t}$$. Then 4 + 4t − 4 − 8t + 4t = 0.

**Answer:** (a) y″ + 5y′ + 4y = 0. (b) y″ − 4y′ + 4y = 0. (c) y″ + 2y′ + 26y = 0. (d) y″ + 2y′ = 0. (e) Three roots are needed, so the order is at least three.

</details>

**4.** Four laws and four pictures. Which belongs to which?

- (a) y″ + 0.4y′ + 4y = 0
- (b) y″ − y = 0
- (c) y″ + 5y′ + 4y = 0
- (d) y″ − 0.3y′ + 4y = 0
- (e) Curve A began to fall at first. Can one start it (at height 1) such that it falls below 0?

{% include figure.html name="sl-four" caption="Four motions, A to D. The time runs to the right." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Positive friction, and k = 4 is far above c²/4 = 0.04. It swings and fades. That is B.

(b) k is negative, so it runs away. That is A.

(c) c²/4 = 6.25 is above k = 4, and both are positive. It creeps back. That is C.

(d) The friction is negative, so the swings grow. That is D.

(e) Yes. The motion is A$$e^{t}$$ + B$$e^{-t}$$ with A + B = 1 and A − B = v. So A = (1 + v)/2. For v below −1 the growing part is negative, and the curve goes to minus infinity. For v above −1 it goes to plus infinity, and exactly at −1 it goes to 0. In the picture v was −0.9.

**Check.** In B one swing takes 2π/√(4 − 0.04) = 3.16, and each top is $$e^{-0.2\cdot3.16}$$ = 0.53 of the one before. In the picture the second top is about half as high as the first.

**Answer:** (a) B. (b) A. (c) C. (d) D. (e) Yes, with a speed below −1.

</details>

**5.** True or false?

- (a) If y₁ and y₂ solve y″ + cy′ + ky = 0, so does y₁ + y₂.
- (b) The same for y″ + cy′ + ky = 5.
- (c) If k is made four times as large and the friction is weak, a swing takes half as long.
- (d) A motion with two real roots passes 0 at most once.
- (e) If a weak friction is doubled, a swing takes twice as long to die out.
- (f) A law with c > 0 and k > 0 brings every motion to rest at 0.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) True. The law is linear without an input.

(b) False. The sum gives 5 + 5 = 10 on the right. The *difference* of two solutions solves the law with 0.

(c) True, nearly. For weak friction b is about √k, and √4 = 2.

(d) True. A$$e^{rt}$$ + B$$e^{st}$$ = 0 means $$e^{(r-s)t}$$ = −B/A, and an exponential takes each value at most once. (For a double root it is the line A + Bt that has at most one zero. And we leave out y = 0.)

(e) False. It takes *half* as long, for a = −c/2 is doubled.

(f) True, by Step 5. For how long one has to wait, look at the root nearest to the axis.

**Check.** For (d) think of Example 3: the thrown door passed 0 once and came back from the other side, without passing again.

**Answer:** (a) True. (b) False. (c) True, nearly. (d) True. (e) False. (f) True.

</details>

### In the wild

**6.** *Four readings after a sweet drink.* Somebody drinks a glass of sugar solution for a test. Once the sugar has arrived in the blood, one measures every half hour how much the value lies above the fasting value, in milligrams per decilitre: 80, 48, 13, −5. In 1965 Ackerman and others published a model for this. Sugar and hormones pull each other back, and the result is a swing with friction, y″ + cy′ + ky = 0.

- (a) Show: if y is such a motion, then its values at equal distances in time obey a rule yₙ₊₂ = p yₙ₊₁ + q yₙ. What are p and q in terms of $$e^{rh}$$ and $$e^{sh}$$, with h = 0.5 hours?
- (b) Find p and q from the four readings.
- (c) Find the roots a ± bi and with them c and k.
- (d) Predict the next two readings. Why do some people feel weak and hungry two hours after a sweet drink?
- (e) The last reading could also have been 0 or −10, for such meters are not exact. What would change?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** It comes back, goes a little too far, and comes back again: two complex roots with a strong friction.

(a) At the times 0, h, 2h, … the pure motion $$e^{rt}$$ takes the values 1, x, x², … with x = $$e^{rh}$$. This is a geometric sequence. The other one has z = $$e^{sh}$$. By lesson 5.6 the sums of both obey the rule whose quadratic equation has the roots x and z. So p = x + z and q = −xz.

(b) The readings say

$$13 = 48p + 80q \qquad -5 = 13p + 48q$$

The determinant is 48² − 80 · 13 = 1264. So p = (13 · 48 + 80 · 5)/1264 = 0.810, and q = (−5 · 48 − 13 · 13)/1264 = −0.324.

(c) x² − 0.810x + 0.324 = 0 has the roots 0.405 ± 0.400i. Their length is √0.324 = 0.569, and their angle is 44.6 degrees, or 0.778. Since x = $$e^{(a + bi)h}$$, a = ln 0.569/0.5 = −1.13 and b = 0.778/0.5 = 1.56, both per hour. So c = 2.26 and k = 1.13² + 1.56² = 3.7. That is 59 per cent of the critical friction 2√3.7 = 3.85.

(d) y₅ = 0.810 · (−5) − 0.324 · 13 = −8.3, and y₆ = 0.810 · (−8.3) + 0.324 · 5 = −5.1. After two hours the sugar is lowest, 8 below the fasting value. The body has braked a little too long. In some people this dip is much deeper, and they feel it.

(e) With 0 one gets a = −2.0 and b = 1.66. With −10 one gets a = −0.67 and b = 1.33. The swing time changes little, the friction by a factor of three. *Four readings give two numbers, but not a good value for both.* One would measure longer, or fit more points.

**Check.** Two equations for two unknowns always have a solution, also for nonsense. Only the fifth reading is a test of the model. If it is far from −8, the model is wrong or a reading is.

**Answer:** (a) p = x + z, q = −xz with x = $$e^{rh}$$, z = $$e^{sh}$$. (b) p = 0.810, q = −0.324. (c) −1.13 ± 1.56i per hour, c = 2.26, k = 3.7. (d) −8.3 and −5.1. (e) b changes little, a by a factor of three.

</details>

**7.** *The handle, at last.* In lesson 7.8 the temperature along an iron pan handle was T = $$Ae^{mx}$$ + $$Be^{-mx}$$, with m = 6 per metre, and no reason was given. Here is the reason. T is the temperature above the room, x the way along the round rod with the diameter d. Heat flows along the rod: through each cross-section flows −λ · (area) · T′ watts. And it leaves through the surface into the air: H · T watts for each square metre.

- (a) Look at a piece of the rod between x and x + dx. What flows in must flow out. Find the law for T.
- (b) What is m?
- (c) A steel rod of the same size had m = 11. How many times worse does this steel conduct heat?
- (d) Should a handle be thick or thin, if the end is to stay cool?
- (e) In time, one does not see the growing part of such a law. Here both parts are needed. Why?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Loss in proportion to T, flow in proportion to T′, and the *change of the flow* is the loss. That gives a second derivative.

(a) The cross-section has the area πd²/4, and the piece has the surface πd · dx. In flows −λ(πd²/4) T′(x), out flows the same at x + dx, and through the surface H · πd · dx · T. The difference of the two flows is λ(πd²/4) T″ dx. So

$$\lambda\,\frac{\pi d^2}{4}\,T'' = H\,\pi d\,T \qquad T'' = \frac{4H}{\lambda d}\,T$$

(b) The roots of r² = 4H/(λd) are ±m with m = √(4H/(λd)). So T = $$Ae^{mx}$$ + $$Be^{-mx}$$. With H = 10, d = 0.015 metres and λ = 75 for iron it is √(40/1.125) = 6.0.

(c) m² is proportional to 1/λ. So λ is smaller by the factor (11/6)² = 3.4.

(d) Thin. Then m is larger, and the temperature falls faster. A thick rod carries more heat along than its surface can give off. (For the strength it is the other way round, so handles are hollow.)

(e) In time, a story has two numbers at its *beginning*, and nature chooses them. Along a rod there is one condition at each *end*: the stove at one side, and no flow at the other. The growing part is small, but it makes the curve level at the end. If the rod were infinitely long, A would have to be 0.

**Check.** The units: H in watts per square metre and degree, λ in watts per metre and degree. H/(λd) is one over square metres, as m² must be.

**Answer:** (a) T″ = (4H/(λd)) T. (b) m = √(4H/(λd)). (c) 3.4 times. (d) Thin. (e) There is a condition at each end, not two at the start.

</details>

The same law, with complex numbers, is behind the long line in the lab of Stage 7. There the voltage takes the place of the temperature, and the number m is complex, so that the wave turns while it fades. When Steinmetz writes "integrated", he does what you have just done.

**8.** *The trunk in the bay.* After a storm a tree trunk floats upright in a bay. Only 30 centimetres of it stand out of the water. A sailor touches it with a boat hook, and it goes slowly up and down. One full swing takes 3 seconds.

- (a) Let L be the length under water at rest. Archimedes says that the trunk weighs as much as the water it pushes away. Find the law for a small shift y downwards.
- (b) How far down does the trunk reach?
- (c) The wind drives the trunk towards the shore. Can it float upright into a harbour that is 1.8 metres deep?
- (d) A second trunk swings in 2 seconds. Is it half as long?
- (e) What has this law left out, and in which direction does that change L?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A push back in proportion to the shift: a spring made of water.

(a) If the cross-section is F, the trunk has the mass ϱFL, with ϱ for the water. Pushed down by y, it pushes away ϱFy more, and the water lifts it with ϱFyg. So ϱFL y″ = −ϱF g y, and

$$y'' = -\frac{g}{L}\,y$$

The thickness and the kind of wood drop out.

(b) The swing time is 2π√(L/g). So L = gT²/(4π²) = 9.81 · 9/39.48 = 2.24 metres.

(c) No. It reaches 2.24 metres down, so it runs aground before.

(d) No. L goes with the square of T: 9.81 · 4/39.48 = 0.99 metres. It is less than half.

(e) The friction, which hardly changes the swing time, and the water that is carried along at the lower end. It makes the moving mass larger, and the swing slower. So the true L is somewhat smaller than 2.24. For a slim trunk that is little.

**Check.** A pendulum of the length L has the same law. A thing that floats upright swings like a pendulum as long as its part under water.

**Answer:** (a) y″ = −(g/L) y. (b) 2.24 m. (c) No. (d) No, 0.99 m. (e) Friction and water carried along; L is a little smaller.

</details>

**9.** *Look far ahead.* Learners are told to look far ahead and not at the road just in front of the car. Let y be the distance from the middle of the lane. The driver turns the wheel in proportion to the distance that they see. If they look at a point that the car will reach in τ seconds, they see y + τy′. The wheel changes y″. So

$$y'' = -0.25\,(y + \tau y')$$

- (a) A learner looks directly in front of the car, τ = 0. What does the car do?
- (b) What does τ do in this law? For which τ is it critical?
- (c) How many metres is that at 100 kilometres an hour? And how good is 3 seconds?
- (d) A person reacts late. What they do now belongs to what they saw δ seconds ago. For small δ, y(t − δ) is about y − δy′. A tired driver looks 1 second ahead and reacts after 1.5. What happens?
- (e) How long does it take until the weaving of (d) has doubled?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** It is y″ + cy′ + ky = 0 with k = 0.25 and c = 0.25τ. *Looking ahead is friction.*

(a) With c = 0 the roots are ±0.5i. The car weaves around the middle for ever, with 2π/0.5 = 12.6 seconds for one swing. The driver steers back as long as they are on the left, and so they cross the middle at full sideways speed.

(b) Who looks ahead sees that they are already on the way back, and stops steering in time. It is critical at c = 2√0.25 = 1, so τ = 4 seconds.

(c) 100 kilometres an hour are 27.8 metres a second, so 4 seconds are 111 metres. With 3 seconds, or 83 metres, c is 0.75 of the critical friction. That is the good value of Step 4.

(d) The driver sees y + τy′ from δ ago, so about y + (τ − δ)y′. The friction is 0.25 · (1 − 1.5) = −0.125. *It is negative.* The car weaves more and more. The driver works hard, and each correction makes it worse, for it comes when it is no longer right.

(e) The real part is 0.0625. The size doubles in ln 2/0.0625 = 11 seconds, about once per swing. (This is a rough number, for 1.5 seconds is not a small delay. With y(t − δ) left as it is, a computer finds 8 seconds. The sign was right, and the truth is a little worse.)

{% include figure.html name="sl-weave" caption="Two drivers, half a metre off at the start. The rested one looks 2 seconds ahead and reacts after half a second." %}

**Check.** With τ = 2 and δ = 0.5 the friction is 0.375, and the weaving is gone after one swing. Whoever is tired can look further ahead, but only up to a point. What helps is a break.

**Answer:** (a) It weaves for ever, 12.6 s per swing. (b) It is the friction; critical at τ = 4 s. (c) 111 m; 3 s give 75 per cent of critical, which is good. (d) c = −0.125, the weaving grows. (e) 11 s.

</details>

**10.** *The scarf on the edge.* A silk scarf, 1.6 metres long, lies straight on a table, with one end hanging over the edge. The hanging part pulls. The part on the table is held by friction, half of its weight (μ = 0.5). Let x be the length that hangs over.

- (a) Find the law of x while the scarf slides.
- (b) At which x is it just in balance? Measure from there, and find the law of y.
- (c) It hangs 2 centimetres more than the balance and begins to slide. When is the last bit over the edge?
- (d) How much time does one win if it was only 1 centimetre?
- (e) In reality it often lies still for minutes and then goes suddenly. What does the law leave out?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The further it has slipped, the harder it pulls. So k is negative.

(a) Per unit of length and mass: the hanging part x pulls with g, the rest 1.6 − x holds with 0.5g, and the whole length 1.6 has to be moved. So

$$\begin{aligned} x'' &= \frac{g\,x - 0.5g\,(1.6 - x)}{1.6} \\[4pt] &= \frac{g\,(1.5x - 0.8)}{1.6} \end{aligned}$$

(b) The slope of the speed is 0 at x = 0.8/1.5 = 0.533 metres, a third of the scarf. With y = x − 0.533,

$$y'' = \frac{9.81\cdot1.5}{1.6}\,y = 9.20\,y$$

The roots are ±3.03 per second.

(c) From rest, y = 0.02 cosh 3.03t. The end is over the edge at x = 1.6, so y = 1.067. Then cosh 3.03t = 53.3. For such large values the cosh is half the exponential, so $$e^{3.03t}$$ = 106.7, 3.03t = 4.67 and t = 1.54 seconds.

(d) Half the start needs a factor 2 more, so ln 2/3.03 = 0.23 seconds. *Whoever starts nearer to the balance wins hardly any time.*

(e) A thing at rest is held a little harder than one that slides. So it needs more than a third over the edge before it begins. Then the friction drops at once, and it is already well past the balance. And while it lies still, small shocks move it bit by bit.

**Check.** Without friction the balance would be at x = 0, and with μ very large the whole scarf could hang over. The formula μ/(1 + μ) of the length gives both.

**Answer:** (a) x″ = g(1.5x − 0.8)/1.6. (b) x = 0.533 m; y″ = 9.20y. (c) After 1.54 s. (d) 0.23 s. (e) The harder hold at rest.

</details>

### Stretch

**11.** *Where the energy goes.* For y″ + cy′ + ky = 0 let E = ½(y′)² + ½k y², with k > 0.

- (a) Show that E′ = −c (y′)².
- (b) Let c ≥ 0. Conclude: if a motion starts with y = 0 and y′ = 0, it stays there for ever. Why does this prove that two motions with the same start are the same?
- (c) For weak friction, (y′)² is on the average over a swing about equal to E. How does E fade, and how does the size of the swing fade? Compare with Step 2.
- (d) A swing loses a fifth of its height each time. How much of its energy does it lose?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) E′ = y′y″ + k y y′ = y′(y″ + ky) = y′ · (−cy′) = −c(y′)².

(b) At the start E = 0. By (a) E cannot grow, and it cannot be negative. So E = 0 for all later times, and then y = 0. Now take two motions with the same start. Their difference solves the same law, for it is linear, and it starts with 0 and 0. So the difference stays 0. (Backwards in time one needs another argument, for there E grows. The proof of this lesson works in both directions.)

(c) On the average over a swing, ½(y′)² and ½ky² are equal, so each is E/2, and (y′)² is about E. Then E′ is about −cE, and E fades like $$e^{-ct}$$. The size is the root of the energy and fades like $$e^{-ct/2}$$. In Step 2 the real part was −c/2. It fits.

(d) The energy goes with the square of the size: 0.8² = 0.64. It loses 36 per cent.

**Check.** The ladder of Example 1: c = 0.179, and in one swing of 2.5 seconds $$e^{-0.179\cdot2.5}$$ = 0.64.

**Answer:** (a) Differentiate and put the law in. (b) E starts at 0 and can only fall. (c) Like $$e^{-ct}$$, and the size like $$e^{-ct/2}$$. (d) 36 per cent.

</details>

**12.** *The best screw.* Take k = 1, a start at 1 at rest, and c below 2. The motion goes a little below 0 and comes back. We ask for the shortest time after which it stays within 2 per cent.

- (a) Show that the speed is y′ = −$$e^{at}$$ sin(bt)/b. When is the motion at its first lowest point, and how deep is that?
- (b) Which c makes this depth exactly 0.02?
- (c) For this c the motion stays within 2 per cent from the moment when it first comes down to 0.02. That is at t = 3.60. Compare with the critical friction, where it is 5.83. Why does the time jump if c is made a little smaller than in (b)?
- (d) Now ask for one tenth of a per cent. In which direction does the best c move?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) y = $$e^{at}$$(cos bt − (a/b) sin bt), with a = −c/2 and a² + b² = 1. Its derivative is

$$y' = -\frac{a^2 + b^2}{b}\,e^{at}\sin bt = -\frac{1}{b}\,e^{at}\sin bt$$

The first zero after the start is at bt = π. There cos bt = −1 and sin bt = 0, so y = −$$e^{a\pi/b}$$.

(b) $$e^{a\pi/b}$$ = 0.02 means −a/b = ln 50/π = 3.912/3.1416 = 1.245. With a² + b² = 1, b = 1/√(1 + 1.245²) = 0.626 and a = −0.780. So c = 1.56, and this is 78 per cent of the critical friction.

(c) It wins by almost 40 per cent. If c is a little smaller, the lowest point lies at −0.0201, just outside. So the motion is within the band at 3.6, leaves it again near t = 5, and comes back a little later. The time jumps from 3.6 to about 5. In the visual you see it between 1.5 and 1.6.

(d) −a/b = ln 1000/π = 2.199, so b = 0.414, a = −0.910 and c = 1.82. The finer the goal, the nearer to the critical friction.

**Check.** The lowest point for c = 1.56 is at t = π/0.626 = 5.02. At c = 1.5 the visual says 5.7: the motion was outside around t = 4.75 and had to come back.

**Answer:** (a) At t = π/b, with the depth $$e^{a\pi/b}$$. (b) c = 1.56. (c) Because the lowest point leaves the band. (d) Towards the critical value, c = 1.82.

</details>

**13.** *The third-order equation from the sorting paper.* In the lab of Stage 10 you read Sedgewick's analysis of Quicksort. Sorting n cards took about (12/7) n ln n comparisons if one takes the middle one of three cards. The paper gets this from an equation "of third order" and an "operator which both multiplies and differentiates". Here it is:

$$F''' = \frac{12\,F'}{(1 - z)^2} + \frac{24}{(1 - z)^5}$$

- (a) Put z = 1 − $$e^{-s}$$, so 1 − z = $$e^{-s}$$. Show that (1 − z)F′ is the derivative of F with respect to s. Call it DF.
- (b) Show that (1 − z)³F‴ = D(D + 1)(D + 2)F. (Try it on $$e^{rs}$$, which is (1 − z)⁻ʳ.)
- (c) Write the whole equation with D. Which are the three roots?
- (d) The right side is 24$$e^{2s}$$. Find a solution with the factor s, and its number in front.
- (e) What does this say in z? The number of comparisons for n cards is the coefficient of zⁿ in F, and in (1 − z)⁻² ln(1/(1 − z)) this coefficient is about n ln n.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) dz/ds = $$e^{-s}$$ = 1 − z. By the chain rule dF/ds = F′ · (1 − z).

(b) F = (1 − z)⁻ʳ has F′ = r(1 − z)⁻ʳ⁻¹, F″ = r(r + 1)(1 − z)⁻ʳ⁻² and F‴ = r(r + 1)(r + 2)(1 − z)⁻ʳ⁻³. Times (1 − z)³, it is r(r + 1)(r + 2)$$e^{rs}$$. And D makes a factor r out of $$e^{rs}$$, so D(D + 1)(D + 2) gives the same. (By the chain rule it holds for every F, not only for these.)

(c) Multiply the equation by (1 − z)³. The first term on the right becomes 12(1 − z)F′ = 12DF, and the second 24(1 − z)⁻² = 24$$e^{2s}$$. So

$$\begin{aligned} D\,\bigl((D + 1)(D + 2) - 12\bigr)F &= 24\,e^{2s} \\[4pt] D\,(D - 2)(D + 5)\,F &= 24\,e^{2s} \end{aligned}$$

for D² + 3D − 10 = (D − 2)(D + 5). The roots are 0, 2 and −5.

(d) The input $$e^{2s}$$ has the same rate as one of the roots. So a guess K$$e^{2s}$$ gives 0, and one needs Ks$$e^{2s}$$. Here (D − 2)(Ks$$e^{2s}$$) = K$$e^{2s}$$. Then D and D + 5 act on $$e^{2s}$$ like the numbers 2 and 7. So K · 2 · 7 = 24, and K = 24/14 = **12/7**.

(e) s = ln(1/(1 − z)), and $$e^{2s}$$ = (1 − z)⁻². So F begins with (12/7)(1 − z)⁻² ln(1/(1 − z)), and the number of comparisons with (12/7) n ln n. The other parts of F bring only a multiple of n, and something that dies out quickly.

**Check.** Without the 12 and with other numbers the same way gives the 2n ln n for ordinary Quicksort. The factor ln n has the same reason as the factor t in Step 3: *an input that has the same rate as the thing itself.*

**Answer:** (a) By the chain rule. (b) Both give the factor r(r + 1)(r + 2). (c) D(D − 2)(D + 5)F = 24$$e^{2s}$$; 0, 2, −5. (d) (12/7) s$$e^{2s}$$. (e) (12/7) n ln n.

</details>

## In a paper

Weijie Su, Stephen Boyd and Emmanuel J. Candès, "A Differential Equation for Modeling Nesterov's Accelerated Gradient Method: Theory and Insights", Journal of Machine Learning Research 17, 2016 (first shown in 2014). In 1983 Yurii Nesterov gave a recipe for going downhill that is much faster than the plain one. It is a few lines long, and variants of it train large networks today. But why it works is not easy to see from the lines. The authors make its steps very small and find a ball with friction.

**The task.** One looks for the lowest point of a function f. The plain way (lesson 13.9) goes a little downhill each time. Nesterov's recipe, equation (1) of the paper, is

$$\begin{aligned} x_k &= y_{k-1} - s\,\nabla f(y_{k-1}) \\[4pt] y_k &= x_k + \frac{k-1}{k+2}\,(x_k - x_{k-1}) \end{aligned}$$

Here s is the size of the step. The first line goes downhill. The second one goes on a little in the direction of the last move. The strange factor (k − 1)/(k + 2) is about 1 − 3/k.

**The idea.** Think of the points as photographs of something that moves, one photograph every √s. Then (xₖ₊₁ − xₖ)/√s is its speed. The paper's equation (4) says, in our words:

*new speed = (1 − 3/k) · old speed − √s · slope.*

So the speed changes by −(3/k) · speed − √s · slope, and this happens in the time √s. Divide, and call t = k√s:

$$X'' = -\frac{3}{t}\,X' - \nabla f(X)$$

This is the equation (3) of the paper. *It is the door closer, with a screw that is turned back all the time.* The friction is 3/t. At first it is enormous, and it gets weaker and weaker.

**Count along.** Let f be a simple valley, f = ½λx². Then the slope is λx, and λ is our k.

First with a *fixed* friction. The best one is critical, c = 2√λ, and the motion fades like $$e^{-\sqrt\lambda\,t}$$. For the plain way downhill, X′ = −λX, it is $$e^{-\lambda t}$$. And one step of the plain way moves by s in time, while one step here moves by √s. With s = 1 and a flat valley λ = 0.001, the plain way gains the factor $$e^{-0.001}$$ per step, and the ball $$e^{-0.0316}$$. *Thirty times as much, for the price of remembering one more point.* The square root comes from the order two.

But one must know λ to choose the friction. If a landscape has steep and flat valleys at the same time, no fixed friction fits all. Nesterov's friction 3/t does not ask. It starts above every critical value and passes each one at its time: 3/t = 2√λ at t = 1.5/√λ. A steep valley is reached early, a flat one late.

{% include figure.html name="sl-nesterov" caption="The friction 3/t in the two valleys of the paper's first figure, λ = 0.04 and λ = 0.01. At the dots it falls below the critical value." %}

**Work it.**

- (a) Take f = x for x > 0, a slope like a ramp. Show that X = x₀ − t²/8 solves the equation. How would the ball move without friction?
- (b) Where is the friction critical for λ = 0.04 and for λ = 0.01? With s = 0.25, after how many steps is that?
- (c) The exact solution for the valley is X = 2J₁(u)/u with u = √λ t. J₁ is a function of Bessel, and it is 0 for the first time at u = 3.83. When does the ball pass the lowest point in the two valleys?
- (d) In the equation, why must the ball start with the speed 0? And with which X″ does it start?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) X′ = −t/4 and X″ = −1/4. The right side is −(3/t)(−t/4) − 1 = 3/4 − 1 = −1/4. It fits. Without friction X″ = −1, so X = x₀ − t²/2. The friction makes it four times slower in this way, *and the factor is the same at all times*. For a friction 3/t that is so because the speed grows like t.

(b) t = 1.5/0.2 = 7.5 and t = 1.5/0.1 = 15. One step is √0.25 = 0.5. So after 15 and 30 steps.

(c) t = 3.83/0.2 = 19 and t = 3.83/0.1 = 38. After that it swings, and each swing is smaller.

(d) At t = 0 the friction 3/t is infinite. So the speed must be 0 there. The paper finds X″(0) = −¼∇f: three quarters of the first pull go into the friction. This is (a) again, for near the start every slope looks like a ramp.

</details>

**What came out.** With the equation the authors explain what one sees in practice. The recipe often overshoots, and the errors go down in bumps. This is the swinging that begins when 3/t falls below the critical value. They call it "From Overdamping to Underdamping". They prove that f(X(t)) − f* is at most $$2\lvert x_0-x^*\rvert^2/t^2$$, and the proof is a few lines with an energy, as in problem 11. They show that 3 is the smallest number for which this holds in general. And they get an idea from the picture: *if the ball begins to slow down, stop it and start the clock again.* Then the friction is large again and the swinging is over. With such restarts they prove, for the equation and for good valleys, that the error fades exponentially.

**Read closely.** Three things.

*First*, one line cannot be right as it stands. In section 3.3 the zeros of J₁ are called t̃₁ < t̃₂ < …, and it says

$$\begin{aligned} 3.8317 &= \tilde t_1 - \tilde t_0 > \tilde t_2 - \tilde t_3 \\[4pt] &> \tilde t_3 - \tilde t_4 > \cdots > \pi \end{aligned}$$

But t̃₂ is smaller than t̃₃, so t̃₂ − t̃₃ is negative, and it cannot lie between 3.83 and π. The indices have slipped. Meant are t̃₂ − t̃₁ and t̃₃ − t̃₂. The zeros are 3.832, 7.016 and 10.173, with the distances 3.832, 3.184 and 3.158. *Put numbers into a chain of inequalities. It costs a minute.*

*Second*, a word. The paper calls it "One surprising fact" that "a first-order scheme is modeled by a second-order ODE". Here two meanings of *order* meet. The scheme is called first-order because it uses the first derivatives of f and no second ones. The equation is of the second order because of what it remembers: the place and the speed, or in the scheme the last *two* points. With this in mind nothing is surprising. Whoever keeps two numbers gets a second order.

*Third*, what the limit forgets. Look at the paper's Figure 1(c). There the error is drawn against t for s = 1, 0.25 and 0.05 and for the equation. The curve for s = 1 lies lowest. It becomes *better* than the equation, and more so the longer it runs. The reason is in the recipe: it takes the slope at y, a little ahead of x. (That is looking ahead, as in problem 9.) In a valley this multiplies the move by 1 − sλ, and per unit of time that is an extra friction √s · λ. For s → 0 it vanishes, and so the equation does not know it. For λ = 0.01, s = 1 and t = 277 it makes the height about sixteen times smaller, and a calculation with the recipe itself gives the same sixteen. With both valleys of the figure together it gives twenty-one times, for in the steep one the extra friction is larger. *A limit is a good servant. Ask what it has thrown away.*

**Four things for a reader.**

1. If a method takes many small steps, ask which motion it is a film of. Then you may use all that you know about motions.
2. Memory of one more point is one more order, and it buys a square root.
3. Look for the friction in a method. Too little makes it swing, too much makes it creep.
4. The same word can count different things. Ask what the "order" counts.

## In code

Optional. Nothing later depends on it.

`motion` finds the two roots with complex numbers and gives back the motion as a function. `law` reads c and k from a recording. `bang` waits until the door is at the frame and measures its speed.

```python
import cmath


def motion(c, k, y, v):
    """The motion of y'' + c y' + k y = 0 that starts at y with speed v."""
    half = cmath.sqrt(c * c / 4 - k)
    r, s = -c / 2 + half, -c / 2 - half
    if abs(half) < 1e-9:
        return lambda t: ((y + (v - r * y) * t) * cmath.exp(r * t)).real
    a = (v - s * y) / (r - s)
    return lambda t: (a * cmath.exp(r * t)
                      + (y - a) * cmath.exp(s * t)).real


def law(swing, shrink):
    """c and k from the time of a swing and the factor between tops."""
    root = cmath.log(shrink) / swing + 2j * cmath.pi / swing
    return -2 * root.real, abs(root) ** 2


def bang(c, push=0.0, step=0.001):
    """When the door reaches the frame, and how fast it is then."""
    door = motion(c, 1, 90, push)
    for n in range(1, 20000):
        if door(n * step) <= 0:
            fast = (door(n * step) - door((n - 1) * step)) / step
            return n * step, fast
    return None


if __name__ == "__main__":
    print("friction  let go                  pushed with 200 a second")
    for c in (0.4, 1.2, 1.6, 2.0, 2.6, 2.7):
        cells = []
        for push in (0, -200):
            hit = bang(c, push)
            cells.append("never at the frame   " if hit is None else
                         f"{hit[0]:5.2f} s, {-hit[1]:5.1f} deg/s")
        print(f"{c:8}  {cells[0]}   {cells[1]}".rstrip())

    c, k = law(2.5, 0.8)
    print(f"the ladder: c = {c:.4f}, k = {k:.3f},",
          f"{100 * c / (2 * k ** 0.5):.1f} per cent of critical")
```

It prints:

```text
friction  let go                  pushed with 200 a second
     0.4   1.81 s,  62.7 deg/s    0.46 s, 184.4 deg/s
     1.2   2.77 s,  17.1 deg/s    0.57 s, 115.5 deg/s
     1.6   4.16 s,   3.2 deg/s    0.67 s,  81.6 deg/s
     2.0  never at the frame       0.82 s,  48.5 deg/s
     2.6  never at the frame       1.78 s,   3.6 deg/s
     2.7  never at the frame      never at the frame
the ladder: c = 0.1785, k = 6.325, 3.5 per cent of critical
```

Read the second column: only a door below the critical friction arrives. In the third column the critical door bangs too, as in Example 3. At 2.7 it has become silent, and from then on it creeps for everybody.

**Your turn.** Program Nesterov's recipe for a landscape with a steep valley, λ = 1, and a flat one, λ = 0.001. Start at (1, 1) with s = 1. Count the steps until the height f is below 10⁻⁵, 10⁻⁸ and 10⁻¹⁰. Compare three rules for the factor in the second line: always 0 (the plain way), Nesterov's (k − 1)/(k + 2), and the fixed factor (1 − √λ)/(1 + √λ) that fits the flat valley.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def count(rule, steep=1.0, flat=0.001, goal=1e-8, s=1.0):
    """Steps until the height is below the goal, from (1, 1)."""
    bend = (steep, flat)
    x, y, k = [1.0, 1.0], [1.0, 1.0], 0
    while sum(b * v * v / 2 for b, v in zip(bend, x)) > goal:
        k += 1
        new = [v - s * b * v for b, v in zip(bend, y)]
        keep = rule(k)
        y = [n + keep * (n - v) for n, v in zip(new, x)]
        x = new
    return k


root = 0.001 ** 0.5
rules = {
    "no memory": lambda k: 0.0,
    "Nesterov": lambda k: (k - 1) / (k + 2),
    "critical": lambda k: (1 - root) / (1 + root),
}
print("steps until the height is below 1e-5, 1e-8, 1e-10")
for name, rule in rules.items():
    print(f"{name:10}", *(f"{count(rule, goal=g):7}"
                          for g in (1e-5, 1e-8, 1e-10)))
```

It prints:

```text
steps until the height is below 1e-5, 1e-8, 1e-10
no memory     1956    5408    7709
Nesterov       103     120     321
critical       107     235     315
```

Thousands of steps become hundreds, and only by remembering. The fixed factor is about the critical friction for the flat valley. It wins in the end, but it needs λ. Nesterov's factor knows nothing about the valley. It is lucky at 10⁻⁸, because the goal is reached just when the ball passes the lowest point. For the finer goal it has to swing back and forth.

</details>
