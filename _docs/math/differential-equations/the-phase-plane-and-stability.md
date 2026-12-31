---
title: "The Phase Plane and Stability"
description: "Tape a book shut and throw it into the air. About two of its axes it spins quietly, about the third it always tumbles, however carefully you throw. The law of a thrown book cannot be solved with the tools so far, but near a state of rest every smooth law is a linear one, and those you can read. You learn to find the states of rest, to say which of them attract and which throw off, and to draw the whole map from the small pieces. You find out why of two apps in a town only one survives, for how many hundredths of a second a power station may be cut off, and why a lake stays green when nobody pollutes it any more. The paper asks why two learning machines that train against each other go round in circles."
level: Beginner
time: 5 h
math: true
prereqs:
  - /math/differential-equations/systems-of-linear-differential-equations/
  - /math/multivariable-calculus/jacobians-hessians-and-second-order-approximation/
  - /math/linear-algebra/eigenvalues-and-eigenvectors/
next:
  - /math/differential-equations/nonlinear-models/
---

## The problem

Take a book that you do not love very much and tape it shut. You can throw it into the air spinning in three ways.

- Like a frisbee, about the axis that goes through the cover.
- Like a rolling pin, about its long side.
- End over end, about its short side.

The first two work at once. The book spins quietly, and you catch it as you threw it. Now try the third. You throw as cleanly as you can, and the book turns over *sideways* on its way, every time. The writing that looked at you now looks at your neighbour.

{% include figure.html name="ph-book" caption="Three axes of the same book. About the first two it spins quietly. About the third it tumbles." %}

It does not depend on the hand. A machine that throws the book has the same trouble. In space, where there is time, a wing nut that spins like this turns over again and again, every few seconds.

What is different about the third axis? And how can one see it, without solving anything? For the law of the book is one that you cannot solve with the methods of the last five lessons.

## Building the idea

### Step 1: A law with products

The state of the spinning book is given by three numbers: how fast it spins about the long axis (p), about the short axis (q), and about the axis through the cover (r). For a flat book the law is

$$\begin{aligned} p' &= -q\,r \\[4pt] q' &= \phantom{-}p\,r \\[4pt] r' &= -C\,p\,q \end{aligned} \qquad C = \frac{a^2 - b^2}{a^2 + b^2}$$

Here a and b are the long side and the short side. (Where the law comes from is told below. Leonhard Euler found it in the 1750s.) A book of 24 by 16.5 centimetres has C = 0.36, and with this one we work.

There are *products* in it. So it is not linear. Twice the start does not give twice the motion, and one cannot add solutions. No matrix, no eigenvalues, no $$e^{At}$$.

But look for states where *nothing changes*. If only q is not zero, all three right sides are 0. The book spins about its short axis for ever. The same is true if only p is not zero, or only r. These are **fixed points** of the law. (You know the word from lesson 5.6: a value that a rule sends to itself.)

So all three spins are possible, the bad one too. A perfect throw would work. *The question is what becomes of a throw that is not quite perfect.*

### Step 2: Look at the neighbourhood through a magnifying glass

Throw end over end with the speed Ω. Your hand is not perfect, so there are also a small p and a small r. Now look at the law again:

- p′ = −q r. Here q is about Ω, and r is small. So p′ = −Ω r, nearly.
- r′ = −C p q is −CΩ p, nearly.
- q′ = p r is small times small. *A hundredth of a hundredth.* For now q stays as it is.

What is left is linear:

$$\begin{pmatrix} p \\ r \end{pmatrix}' = \begin{pmatrix} 0 & -\Omega \\ -C\Omega & 0 \end{pmatrix}\begin{pmatrix} p \\ r \end{pmatrix}$$

This is the kind of law that you can read since the last lesson. The trace is 0 and the determinant is −CΩ². So λ² = CΩ², and with C = 0.36

$$\lambda = \pm 0.6\,\Omega$$

*One of them is positive.* A part of every small mistake grows like $$e^{0.6\Omega t}$$. (Only a mistake with exactly r = 0.6p has no such part, and no hand can throw that on purpose.) At two turns a second Ω is 12.6, and the mistake doubles every 0.09 seconds. In a throw of 0.8 seconds it grows 400 times. No hand is that good.

Now the same with the other two axes. Around a spin p = Ω the small ones are q and r: q′ = Ωr and r′ = −CΩq. The determinant is +CΩ², so λ = ±0.6Ω**i**. Around r = Ω you have p′ = −Ωq and q′ = Ωp, so λ = ±Ωi. *Imaginary*: the mistake goes round in a small circle and never becomes large. You see it as a light wobble.

{% include figure.html name="ph-three" caption="The mistakes near the three steady spins. Left and right they circle, in the middle they are carried away." %}

That is the riddle of the book. *Two circles and one saddle.* And we did not solve the law of the book. We only asked what it looks like near its fixed points.

### Step 3: The recipe

Take any law with two numbers in the state:

$$x' = f(x, y) \qquad y' = g(x, y)$$

Its states are the points of a plane, the **phase plane**. The law puts an arrow at every point, and each state runs along the arrows.

1. **Find the fixed points.** Solve f = 0 and g = 0 together.
2. **Build the matrix J of the slopes at each of them.** It is the Jacobian matrix of lesson 13.5.
3. **Read its eigenvalues.** They say what a small distance from the fixed point does.

$$J = \begin{pmatrix} f_x & f_y \\ g_x & g_y \end{pmatrix}$$

Why this works: near the fixed point f is its value there, which is 0, plus the slopes times the distances, plus something much smaller. It is the tangent plane once more.

Try it on a swing that may go over the top, with some friction. The angle is θ and the speed is v (in units where g/L = 1):

$$\theta' = v \qquad v' = -\sin\theta - 0.3\,v$$

Fixed points: v = 0 and sin θ = 0. So θ = 0, hanging down, and θ = π, standing on its head. The slopes give

$$J = \begin{pmatrix} 0 & 1 \\ -\cos\theta & -0.3 \end{pmatrix}$$

*Below*, cos θ = 1. Then λ² + 0.3λ + 1 = 0 and λ = −0.15 ± 0.99i. It swings and comes to rest. *Above*, cos θ = −1. Then λ² + 0.3λ − 1 = 0, so λ = 0.86 and −1.16. One grows, one fades.

The equation with sin θ has no solution in terms of the usual functions. And still you know what happens at both places.

### Step 4: Give the pictures names

There are only a few kinds of maps near a fixed point. In the last lesson you saw four of them. Here are their names.

| name | eigenvalues | what happens |
| --- | --- | --- |
| **stable node** | both negative | in, without turning |
| **unstable node** | both positive | out, without turning |
| **saddle** | one of each sign | in along one line, out along the other |
| **stable spiral** | complex, negative real part | in, turning |
| **unstable spiral** | complex, positive real part | out, turning |
| **centre** | imaginary | round and round |

You do not even need the eigenvalues. Let T be the trace of J and D the determinant. T is the sum of the two eigenvalues, D is their product. So

- **D < 0**: different signs, a saddle. *Always.*
- **D > 0 and T < 0**: stable. **D > 0 and T > 0**: unstable.
- **T² < 4D**: it turns, a spiral. **T² > 4D**: a node.

Exactly on the borders D = 0 and T = 0 it is a close thing. Step 6 deals with them.

{% include figure.html name="ph-chart" caption="All cases on one chart. The trace goes to the right, the determinant upwards. The curve is T² = 4D." %}

A fixed point is called **stable** if whatever starts near it stays near it. If in addition everything near it comes back to it, it attracts. (The centre is stable but does not attract.)

{% include viz.html type="function-plot" family="atlas" caption="Left, the chart of trace and determinant with your matrix as a point. Right, the map that belongs to it." %}

*Try it:* choose the trace −1 and let the determinant go up slowly, from −2 to 3. A saddle becomes a stable node, and then a spiral. Now hold the determinant at 1 and let the trace go from −1 to 1. At 0 the stable spiral turns into an unstable one. Which of the two crossings is the dangerous one for a bridge? (Step 7 and Problem 8 have the answer.)

### Step 5: From the small maps to the whole one

Now put the pieces together. For the swing the small maps are spirals at 0, 2π, … and saddles at π, 3π, … Between them you follow the arrows.

{% include figure.html name="ph-swing" caption="The map of a swing with friction. The angle goes to the right, the speed upwards. The two thick curves run into the saddle where the swing stands on its head. They are the watershed." %}

Two things help you to draw it by hand.

**Lines where one of the arrows' parts is zero.** Where f = 0 all arrows point straight up or down. Where g = 0 they are level. Such a line is called a **nullcline**. The fixed points are where the two kinds cross. For the swing f = 0 is the axis v = 0, and g = 0 is the curve v = −sin θ/0.3.

**The special paths of the saddles.** Two paths run into each saddle. They look unimportant, for no real motion hits them exactly. But they are the *watershed*. A start on one side falls back, a start on the other goes over the top. Someone who hangs still at the bottom and gets a push of less than 2.63 swings back. With a push of more than 2.63 the swing goes over, and with more than 4.35 it goes over twice.

*Once you have the fixed points and the watersheds, you have most of the map.* The rest can be filled in with a soft pencil. (One more thing may be on it, and it comes in Step 7.)

### Step 6: When the magnifying glass sees nothing

A linear approximation leaves something out. Usually this does no harm: if the eigenvalues have real parts that are clearly not 0, the small rest cannot change them. But if the real part *is* 0, the rest decides. Look at two laws:

$$\begin{aligned} \text{first:}&\quad x' = y - x^3, \quad y' = -x - y^3 \\[4pt] \text{second:}&\quad x' = y + x^3, \quad y' = -x + y^3 \end{aligned}$$

At (0, 0) both have the same matrix, with the rows (0, 1) and (−1, 0). It says "centre" for both. But in the first all paths come in, in the second all go out. (At the other border, D = 0, it is the same. The laws x′ = −x³, y′ = −y and x′ = x³, y′ = −y have the same matrix at the origin, with the eigenvalues 0 and −1. The first comes home, the second runs away along x.)

How can one know this? *Find a height that always falls.* Take V = x² + y², the square of the distance from the origin. By the chain rule, for the first law

$$V' = 2xx' + 2yy' = -2(x^4 + y^4)$$

This is negative everywhere except at the origin itself. So each path goes downhill in the bowl V, and it must come to the bottom. For the second law the sign is a plus, and all paths climb. Such a V is called a **Lyapunov function**, after Aleksandr Lyapunov, who made a method of it in 1892. It needs no eigenvalues at all. For a mechanical thing the first try is always the energy.

And what about the frictionless swing? There the energy v²/2 − cos θ stays exactly the same. So the paths near the bottom are closed, and it really is a centre. *You need such a reason each time.* "The eigenvalues are imaginary" is not enough.

The book still owes you this reason, for in Step 2 two of its axes had imaginary eigenvalues. Here it is. p² + q² never changes, for 2p(−qr) + 2q(pr) = 0. And Cq² + r² never changes either, for 2Cq(pr) + 2r(−Cpq) = 0. So if p and q are small beside a large r, they stay small for ever. And if q and r are small beside a large p, they stay small too. *Only now* are the two quiet axes proven.

### Step 7: Growing, and yet limited

One thing is missing from the list. The bridge of Tacoma (lesson 15.4) began to twist by itself. Its friction was negative, so the rest state was an unstable spiral. The linear law says: it grows for ever. But the twist grew only to a certain size, and stayed there for three quarters of an hour.

Take a swing that is pushed when the motion is small and braked when it is large:

$$x'' = 0.2\,(1 - x^2)\,x' - x$$

Near the origin x² does not count. T = 0.2 and D = 1, an unstable spiral. Far outside the bracket is negative, and there is friction. *So everything from inside goes out, and everything from outside comes in.* In between there must be a closed path on which it goes round for ever. It is called a **limit cycle**. (Why must there be one? A path that is shut into this ring finds no fixed point in it where it could rest. And in a plane it cannot cross its own track. So it can only wind itself closer and closer to a loop. This argument needs a state of *two* numbers. With three there is room to pass over the old track, and Paper Lab 15 shows what can happen then.)

{% include figure.html name="ph-cycle" caption="A limit cycle. One path starts near the centre, the other far outside. Both come to the same loop." %}

How large is it? On the loop the push must give in one round as much energy as the brake takes. With x = A cos t the power is 0.2(1 − x²)x′². Its mean over one round is

$$0.2\left(\frac{A^2}{2} - \frac{A^4}{8}\right) = 0 \quad\Rightarrow\quad A = 2$$

(The mean of sin² is ½, and that of sin² cos² is ⅛.) The computer finds 2.0004.

A squeaking door, a violin string, a snoring throat and the heart do this. The start is forgotten, and what remains is always the same loop. *A centre remembers how hard you pushed. A limit cycle does not.*

## Where the formula comes from

**Why the slopes decide.** Let the fixed point be the origin, and let all eigenvalues have negative real parts. In a good net (lesson 15.6) the linear part alone shortens each arrow **z** at least at some rate a: ($$\lvert \mathbf{z}\rvert^2$$)′ ≤ −2a$$\lvert \mathbf{z}\rvert^2$$. The part that was left out is quadratic, so it is at most K$$\lvert \mathbf{z}\rvert^2$$ long. It can add at most 2K$$\lvert \mathbf{z}\rvert$$³. Together

$$(\lvert\mathbf z\rvert^2)' \le -2\,\lvert\mathbf z\rvert^2\,(a - K\lvert\mathbf z\rvert)$$

As long as $$\lvert \mathbf{z}\rvert$$ is smaller than a/K, this is negative. *So the arrow gets shorter, and then it is even more true.* Everything that starts inside this circle comes home. The same calculation says how far you can trust the lens: up to about a/K, and no guarantee beyond. If a = 0, the circle has no size.

**The law of the book.** In the air nothing turns the book, so its swing **L** (angular momentum) stands still in the room. But p, q and r are measured along the axes of the book, and the book turns. Seen from the book, **L** turns the other way round: **L**′ = **L** × **ω**. The parts of **L** are $$I_1p$$, $$I_2q$$ and $$I_3r$$, where the I say how hard it is to turn the book about each axis. The first line is

$$I_1\,p' = (I_2 - I_3)\,q\,r$$

and the other two follow by going round 1, 2, 3. For a flat plate I₁ = b²/12, I₂ = a²/12, and I₃ is the sum of the two (per kilogram). So (I₂ − I₃)/I₁ = −1, (I₃ − I₁)/I₂ = +1 and (I₁ − I₂)/I₃ = −C. In general the axis with the *middle* I is the bad one, for only there the two differences that meet have the same sign.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Find where nothing changes. Go very near, drop small times small, and read the linear law that is left: does a small mistake grow, fade or go round? If it only goes round, the lens is not strong enough, and you need a height that falls. Then join the small maps, and mark the watersheds.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Two apps in one town

Two apps for messages come to a town. Let x be the share of the people who use the first one a lot, and y the same for the second. Each grows because its users bring their friends. Each is slowed down by its own success, for there are fewer people left to win. And each is slowed down *twice as much* by the other, for nobody likes to write to friends who are somewhere else. With t in years

$$\begin{aligned} x' &= x\,(1 - x - 2y) \\[4pt] y' &= y\,(1 - y - 2x) \end{aligned}$$

At the beginning the first has 3 per cent and the second 2. What will the town look like in the end?

**Asked.** All fixed points, their kinds, and which start leads where.

**Plan.** Find the fixed points. Build J once, with letters. Put each point in and look at T and D.

**Work.** x′ = 0 if x = 0 or x + 2y = 1. y′ = 0 if y = 0 or y + 2x = 1. Take one of each:

- x = 0 and y = 0: nobody uses anything.
- y = 0 and x = 1: all use the first. x = 0 and y = 1: all use the second.
- x + 2y = 1 and y + 2x = 1: both have ⅓.

The slopes are

$$J = \begin{pmatrix} 1 - 2x - 2y & -2x \\ -2y & 1 - 2x - 2y \end{pmatrix}$$

At (0, 0) the rows are (1, 0) and (0, 1): T = 2, D = 1. Unstable. *A town without such an app does not stay so.*

At (1, 0) they are (−1, −2) and (0, −1): T = −2, D = 1. Stable. The same is true for (0, 1), with the roles exchanged.

At (⅓, ⅓) they are (−⅓, −⅔) and (−⅔, −⅓). D = 1/9 − 4/9 = −⅓. *A saddle.* The eigenvalue +⅓ belongs to (1, −1): if one gets a little more and the other a little less, the difference grows. The eigenvalue −1 belongs to (1, 1).

So half and half is possible, but it does not last. And the watershed can be seen without any calculation. If x = y at the start, both obey the same law, and x = y for ever. No path can cross this line. *Whoever is ahead stays ahead.* From 3 and 2 per cent the first app wins the whole town. After eight years it has 72 per cent, and the second has 7.

{% include figure.html name="ph-apps" caption="The map of the two apps. The diagonal is the watershed. From every start below it the first app wins." %}

**Close.** Neither law says that the first app is better. It was only a little earlier. What could the second one do? Fight for every user, and it must get across the diagonal. Or change the *2*. Suppose that people can write from one app to the other, so that the other one slows you down only half as much as your own size: x′ = x(1 − x − y/2). Then the inner fixed point is (⅔, ⅔). There the rows of J are (−⅔, −⅓) and (−⅓, −⅔), with T = −4/3 and D = ⅓. A stable node. Both live. *Two rivals can live together if each is a greater nuisance to itself than to the other.* The same rule holds for two kinds of plants on one meadow.

### Example 2: Your move. The pig cycle

In the 1920s the price of pigs in Germany went up and down in a strange rhythm. In 1928 Arthur Hanau looked into it and found that the ups and downs took three to four years. He could even forecast the prices.

Let p be the price and n the number of pigs, in suitable units, and t in years. The more pigs, the lower the price that the buyers will pay, 10 − n, and the price follows it slowly. A pig costs the farmer 4. If the price is above that, farmers breed more, if it is below, fewer:

$$p' = 0.5\,(10 - n - p) \qquad n' = n\,(p - 4)$$

- (a) Find both fixed points. What does each of them mean?
- (b) Build J. What kind of point is the one without pigs? And the other one?
- (c) How long does one round of the cycle take? How much smaller is the next one?
- (d) Someone proposes that farmers should react twice as fast: n′ = 2n(p − 4). Does this calm the cycle?
- (e) A farmers' paper begins to count the piglets each year. Now the farmers see what is coming and also breed less when there are already many: n′ = n(p − 4 − ½(n − 6)). What does this do?

<details class="check" markdown="1">
<summary>Part (a): the fixed points</summary>

n′ = 0 if n = 0 or p = 4. With n = 0 the first line gives p = 10: no pigs, and somebody would pay 10 for one. With p = 4 it gives n = 6: the price is just what a pig costs.

</details>

<details class="check" markdown="1">
<summary>Part (b): the two kinds</summary>

The rows of J are (−0.5, −0.5) and (n, p − 4).

At (10, 0) they are (−0.5, −0.5) and (0, 6). D = −3, a saddle. A few pigs, and the herd grows quickly.

At (4, 6) they are (−0.5, −0.5) and (6, 0). T = −0.5 and D = 3. Stable, and since T² = 0.25 is smaller than 4D = 12, a spiral.

</details>

<details class="check" markdown="1">
<summary>Part (c): the round</summary>

λ² + 0.5λ + 3 = 0, so λ = −0.25 ± 1.714i. One round takes 2π/1.714 = 3.67 years. *This is the pig cycle.* In this time the swing shrinks by the factor $$e^{-0.25 \cdot 3.67} = 0.40$$.

So a single disturbance would be over after a few rounds. But each year brings new ones: a bad potato harvest, a disease, a war. The herd answers each of them with its own rhythm, like a bell that is hit at irregular times.

</details>

<details class="check" markdown="1">
<summary>Part (d): twice as fast</summary>

The rows are (−0.5, −0.5) and (12, 0). T is the same, D = 6. λ = −0.25 ± 2.44i. A round takes 2.58 years, and after it 0.52 of the swing are left, not 0.40. *It is no calmer.* The real part is still −0.25, so a bad year is forgotten no sooner than before. But in the same time the farmers have to live through more rounds. Whoever reacts more strongly to old news does not make things calmer.

</details>

<details class="check" markdown="1">
<summary>Part (e): looking at the piglets</summary>

The point (4, 6) is still at rest. The new term gives n′ the slope −½n = −3 in the direction of n. The rows are (−0.5, −0.5) and (6, −3). T = −3.5, D = 1.5 + 3 = 4.5, and λ = −1.75 ± 1.20i. A round would take 5.2 years, and after it $$e^{-1.75\cdot5.2} = 0.0001$$ would be left. The cycle is gone. *It is the lorry of the last lesson: whoever looks at the speed, and not only at the place, comes to rest.*

</details>

**Answer:** (a) (10, 0) and (4, 6). (b) A saddle and a stable spiral. (c) 3.67 years, and 40 per cent are left. (d) No: 2.58 years, 52 per cent left. (e) The cycle dies at once.

### Example 3: Off the usual path. The power station and the third of a second

A generator turns in step with the grid. It is a little ahead, by an angle δ, and the further it is ahead, the more power goes out through the line. The line could carry twice what the turbine gives. If the angle is too large, the generator is braked more, and if it is too small, less:

$$\delta'' = 31.4\,\left(\tfrac12 - \sin\delta\right)$$

in seconds, with a little friction in addition. Now lightning strikes the line. For a moment no power goes out. The generator runs ahead with δ″ = 15.7, until the switches have cut out the damaged piece and closed again.

**Asked.** How long may this take?

**The wrong turn.** "Rest is at sin δ = ½, so δ = 30°. The slope of the right side there is −31.4 · cos 30° = −27.2. So λ = ±5.2i, and with the little friction the real part is negative. A stable spiral, 0.83 swings a second. It comes back after every disturbance. There is no hurry with the switches."

**What went wrong.** Each sentence is right except for the word "every". The lens shows only the neighbourhood of 30°. But sin δ = ½ has a second solution, **150°**. There the slope is +27.2 and λ = ±5.2: a saddle. If the generator arrives there and is still moving, it is over the hill. Then it runs faster and faster, falls out of step with the grid, and must be shut down. If many do that one after another, a country is dark.

**How to notice.** After every "stable" ask: *how far is it to the next saddle?* The eigenvalue tells how a small mistake fades. It never tells how large a mistake may be.

**The right way.** Use the energy, as in Step 6. Multiply each angle by the push that acts there and add up. While the line is dead, the generator gains 15.7 per radian. After that it is braked by 31.4(sin δ − ½). The angle at which the line comes back is called δ₁. The gain from 30° to δ₁ must not be more than what the brake can take from δ₁ to 150°:

$$\begin{aligned} \tfrac12\left(\delta_1 - \tfrac{\pi}{6}\right) &= \int_{\delta_1}^{5\pi/6}\left(\sin\delta - \tfrac12\right)d\delta \\[4pt] &= \cos\delta_1 + 0.866 - \tfrac12\left(\tfrac{5\pi}{6} - \delta_1\right) \end{aligned}$$

δ₁/2 stands on both sides and goes away. What is left is cos δ₁ = π/3 − 0.866 = 0.181, so δ₁ = 79.6°. This is 0.865 radians beyond 30°. And ½ · 15.7 · t² = 0.865 gives

$$t = \sqrt{\tfrac{2\cdot0.865}{15.7}} = 0.33\text{ seconds}$$

{% include figure.html name="ph-grid" caption="What the generator gains while the line is dead (left area) and what the brake can take away afterwards (right area). At the last possible moment they are equal." %}

*A third of a second.* This is why no person does it. Automatic switches do, and at large lines they need about a tenth of a second.

**Close.** We never solved the equation. Two fixed points and an energy were enough. And you can read off what makes a grid more robust: heavier turning masses (they gain speed more slowly) and more spare room in the lines (the hill gets higher).

## What people get wrong

**Building J at a place that is not a fixed point.** Then there is a constant part in the law, and the state simply moves on. The eigenvalues say nothing about staying or leaving. *How to notice:* put the point into f and g first. Both must be 0.

**Dividing by x and losing a fixed point.** From x(1 − x − 2y) = 0 people write 1 − x − 2y = 0. The world without the first app is gone. *How to notice:* a product is zero if *one* of its factors is. Count the cases.

**Reading "stable" as "safe".** The word speaks about small disturbances only. *How to notice:* look for the next saddle. The border of the safe region runs through it. But the border can pass closer elsewhere, for it is made of all the paths that run into the saddle. The upper rest of the swing is 3.14 away from the lower one, and yet a push of 2.64 is already too much.

**Trusting a centre.** Imaginary eigenvalues of J prove nothing about a law that is not linear. *How to notice:* if T = 0 comes out, stop, and look for something that is kept (an energy) or something that falls.

**Looking only at the trace.** T < 0 and D < 0 is a saddle, and it throws off almost every start. *How to notice:* look at D first. Only if it is positive does T decide.

**Reading the map as a graph over time.** In the map no time is written. A path that bends back is not something that "goes back in time". *How to notice:* put dots at equal times on the path. Where they are close together, it is slow. That is always so near fixed points.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Find all fixed points and the kind of each.

- (a) x′ = y − x, y′ = 4 − x²
- (b) x′ = x(3 − x − y), y′ = y(x − 1)
- (c) x′ = y, y′ = x − x³. For the points with T = 0, find a height that is kept.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) x = ±2 and y = x. The rows of J are (−1, 1) and (−2x, 0), so T = −1 and D = 2x. At (2, 2): D = 4, and T² < 4D, a stable spiral. At (−2, −2): D = −4, a saddle.

(b) (0, 0), (3, 0), and x = 1 with y = 2. The rows are (3 − 2x − y, −x) and (y, x − 1). At (0, 0): (3, 0), (0, −1), a saddle. At (3, 0): (−3, −3), (0, 2), a saddle. At (1, 2): (−1, −1), (2, 0), so T = −1, D = 2, a stable spiral.

(c) (0, 0), (1, 0), (−1, 0). The rows are (0, 1) and (1 − 3x², 0), so T = 0 and D = 3x² − 1. At 0 it is −1, a saddle. At ±1 it is 2, and J says "centre". To be sure take E = y²/2 − x²/2 + x⁴/4. Then E′ = yy′ − xx′ + x³x′ = y(x − x³) − xy + x³y = 0. It is kept, and at (±1, 0) it has its lowest value. So the paths there are closed, real centres.

**Check.** In (b) there is no point with x = 0 and y ≠ 0, for then y′ = −y.

**Answer:** (a) (2, 2) stable spiral, (−2, −2) saddle. (b) (0, 0) and (3, 0) saddles, (1, 2) stable spiral. (c) (0, 0) saddle, (±1, 0) centres, with E = y²/2 − x²/2 + x⁴/4.

</details>

**2.** Say the kind of the fixed point, without working out any eigenvalue.

- (a) rows (1, 5) and (2, −4)
- (b) rows (−3, 1) and (1, −3)
- (c) rows (1, −4) and (4, −2)
- (d) rows (2, 1) and (−1, 1)
- (e) rows (100, −101) and (101, −101)
- (f) The entries are measured. Each of them may be wrong by 1 per cent, one upwards, another downwards. Which of the five could then in truth be of a different kind?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) D = −4 − 10 < 0, saddle. (b) D = 8, T = −6, T² = 36 > 32, stable node. (c) D = −2 + 16 = 14, T = −1, stable spiral. (d) D = 3, T = 3, T² = 9 < 12, unstable spiral. (e) D = −10,100 + 10,201 = 101 and T = −1, stable spiral.

(f) Only (e). Its trace is the small difference of two large numbers. If 100 becomes 101 and the lower −101 becomes −99.99, T is positive and it is unstable. In the others T and D are far from every border.

**Check.** For (b): the eigenvalues are −2 and −4, with (1, 1) and (1, −1).

**Answer:** (a) saddle, (b) stable node, (c) stable spiral, (d) unstable spiral, (e) stable spiral, (f) only (e).

</details>

**3.** Lynxes are brought back to a forest. If there are too few, they do not find each other. In parts of what the forest can feed, x′ = x(1 − x)(x − 0.3), with t in units of ten years.

- (a) Find the fixed points. With one variable there is only one slope, f′(x). What does its sign mean?
- (b) Draw a line with the three points, and between them arrows for growing and falling.
- (c) Somebody wants to release 0.2, in two groups of 0.1, one year apart. Somebody else wants to wait until there are 0.4. Who is right?
- (d) The mountain railway kills some lynxes every year. How large may this loss be at most, or the lynxes die out whatever their number? (*Hint:* the largest value of f.)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 0, 0.3 and 1. A small distance obeys d′ = f′ · d. So a negative slope attracts, a positive one repels. f′(0) = −0.3, f′(0.3) = 0.3 · 0.7 = 0.21, f′(1) = −(1 − 0.3) = −0.7. So 0 and 1 are stable, 0.3 is unstable.

(b) Below 0.3 the arrows go left, to 0. Between 0.3 and 1 they go right, and above 1 to the left.

(c) The second. 0.2 is on the wrong side of the watershed, and in two groups it is even worse. *Half a rescue is no rescue.*

(d) With a loss h the law is x′ = f(x) − h. If h is larger than the highest value of f, x′ is negative everywhere. f = −x³ + 1.3x² − 0.3x, and f′ = 0 gives 3x² − 2.6x + 0.3 = 0, so x = 0.730. There f = 0.730 · 0.270 · 0.430 = 0.085. Per unit of ten years that is 8.5 per cent of what the forest can feed, less than 1 per cent a year.

**Check.** At 0.5: f = 0.5 · 0.5 · 0.2 = 0.05 > 0, so it grows. At 0.2: 0.2 · 0.8 · (−0.1) < 0.

**Answer:** (a) 0 and 1 stable, 0.3 unstable. (b) Left below 0.3, right up to 1, left above. (c) Wait for 0.4. (d) 0.085 per ten years.

</details>

**4.** Four maps and four laws. Which belongs to which? Do not calculate more than you need.

{% include figure.html name="ph-match" caption="Four maps. The dots are the fixed points." %}

- (a) x′ = y, y′ = x − x³
- (b) x′ = y, y′ = x − x³ − 0.5y
- (c) x′ = x − x³, y′ = −y
- (d) x′ = 1 − y², y′ = x

<details class="check" markdown="1">
<summary>Solution</summary>

(d) Its fixed points have x = 0 and y = ±1. They lie one above the other. Map S.

(c) Left and right do not feel each other. Each goes by itself, without turning: nodes at ±1, a saddle at 0. Map P.

(a) and (b) have the same three fixed points. (a) has no friction, closed paths around ±1: map R. (b) has the friction 0.5, spirals: map Q.

**Check.** For (d): the rows are (0, −2y) and (1, 0), so D = 2y. At y = 1 the lens says centre, at y = −1 saddle. (The height x²/2 − y + y³/3 is kept, so it really is a centre.) In S the closed paths are above.

**Answer:** (a) R, (b) Q, (c) P, (d) S.

</details>

**5.** True or false? Give a reason or an example against it.

- (a) If D < 0 at a fixed point, it cannot be stable.
- (b) If T < 0 at a fixed point, it is stable.
- (c) A path that runs into a stable node reaches it after a finite time.
- (d) If J has the eigenvalues ±2i, the paths near the point are closed.
- (e) A law x′ = f(x) with one variable can swing to and fro.
- (f) Between two fixed points of x′ = f(x) that attract there lies one that does not.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) True. D < 0 means that the eigenvalues have different signs. One of them is positive.

(b) False. T = −1 and D = −2 is a saddle.

(c) False. Near it the distance falls like $$e^{-at}$$, which is never 0. And two paths cannot meet: the state of rest is a story of its own.

(d) False for laws that are not linear. x′ = y − x³, y′ = −x − y³ has ±i, and all paths come in. (With a factor 2 in front you get ±2i.)

(e) False. To come back to a value it would have to pass it with the opposite speed. But x decides x′. On a line everything only goes one way.

(f) True, if f is continuous. Just to the right of the left one f is negative, just to the left of the right one it is positive. So f has a zero in between, and at the first place where it goes from minus to plus things are pushed away.

**Check.** (e) needs two variables: place and speed. The swing is not a counterexample, for its law is of the second order.

**Answer:** (a) true, (b) false, (c) false, (d) false, (e) false, (f) true.

</details>

### In the wild

**6.** *The lake that stays green.* A lake was clear. Fields around it were fertilised more and more, and one summer the water turned green. Then the farmers stopped, all of them. The lake stayed green. Let x be the amount of nutrients in the water. They come in with the strength a. The water plants and the outflow take away bx. And if the lake is already murky, mud from the ground gives back more and more, up to a limit:

$$x' = a - b\,x + \frac{x^2}{1 + x^2} \qquad b = 0.4$$

- (a) No inflow, a = 0. Find the three fixed points. Which of them are stable?
- (b) The lake is clear and a rises slowly. The fixed points obey a = 0.4x − x²/(1 + x²). Make a table for x = 0.1, 0.2, 0.22, 0.3, 0.5. Up to which a is there a clear state? What happens after that?
- (c) Now a goes back to 0. Why does the lake stay green?
- (d) The authority can raise b, for example by taking out the fish that stir up the mud. From which b on does the green state disappear (with a = 0)? Must b stay so high for ever?
- (e) What should one have watched, to be warned?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two states of rest under the same conditions, and a watershed between them. Then the past decides.

(a) x = 0, or 0.4 = x/(1 + x²), so x² − 2.5x + 1 = 0: x = ½ or x = 2. The slope is −0.4 + 2x/(1 + x²)². At 0 it is −0.4, stable. At ½ it is −0.4 + 0.64 = +0.24, unstable. At 2 it is −0.4 + 0.16 = −0.24, stable. *Clear and green are both stable.*

(b) 0.030, 0.042, 0.042, 0.037, 0. The largest value is about 0.042, at x = 0.22. As long as a is smaller, there is a clear state. At 0.042 it meets the unstable one, and both disappear. Now only the green one is left, beyond x = 2, and the lake runs there without stopping. *The last bit of fertiliser looks like the cause. It was only the last bit.*

(c) At a = 0 the green state x = 2 is still there, and it is stable. The way back is a different way. The mud feeds the lake from inside.

(d) With a = 0 a green state needs b = x/(1 + x²). The largest value of this is ½, at x = 1. So b must be above 0.5. Then x falls to 0. As soon as it is below ½, b may go back to 0.4: the lake is on the right side of the watershed.

(e) The *speed of recovery*. Near the edge the slope at the clear point goes to 0. After each storm the lake takes longer to become clear again. Slowness is the warning.

**Check.** At x = 0.22: 0.088 − 0.0484/1.0484 = 0.088 − 0.0462 = 0.0418.

**Answer:** (a) 0 and 2 stable, ½ unstable. (b) Up to a = 0.042, then it jumps to green. (c) The green state exists without inflow. (d) b > 0.5, for a while. (e) How slowly it recovers. (In the Dutch lake Veluwe the plants disappeared when there was more than 0.20 milligrams of phosphorus per litre. They came back only below 0.10.)

</details>

**7.** *The first American satellite.* Explorer 1 was a thin tube, 2 metres long and 15 centimetres thick. In 1958 it was sent into space spinning about its long axis, like an arrow, with about 12 turns a second. A few hours later it was tumbling end over end. Per kilogram, I₁ = 0.0029 about the long axis and I₂ = I₃ = 0.345 square metres about each axis across it.

- (a) What does the linear law of Step 2 say about the spin about the long axis? Should it have been safe?
- (b) The swing L = Iω cannot change in space. But the energy of the spin is ½Iω² = L²/(2I). Compare it for the two kinds of spin.
- (c) Explorer 1 had four thin antennas that could bend. Bending makes heat. What does this do to the energy, and to L? Where does it end?
- (d) How many seconds does one turn take in the end?
- (e) What shape should a satellite have that is to stay calm by spinning?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A centre. The lens sees nothing, and a tiny loss decides.

(a) I₁ is the smallest one. The determinant is positive, λ is imaginary: it circles. For a perfectly stiff body it would be safe for ever.

(b) The same L, so the energies are as 1/I. About the long axis it is 0.345/0.0029 = 119 times as large as about an axis across.

(c) L stays, for nothing outside turns the tube. The energy falls, for heat is radiated away. So it goes to the state with the *least* energy at this L, and this is the one with the largest I. *The energy is a Lyapunov function. The spin about the long axis is a hilltop, and not a valley.*

(d) L is the same, so ω falls by the factor 119: 12/119 = 0.10 turns a second. One turn takes about 10 seconds.

(e) Flat and wide, like a coin or a drum, spinning about the axis with the largest I. Many later satellites were built like this.

**Check.** The frisbee does it right. Its axis has the largest I, and a frisbee that wobbles a little becomes calmer.

**Answer:** (a) A centre, so yes for a stiff body. (b) 119 times as much about the long axis. (c) The energy falls, L stays, and it ends across. (d) About 10 seconds. (e) Flat, like a drum.

</details>

**8.** *How many people may be on the bridge?* A light footbridge sways to the side with x″ = −ω²x − (c/M)x′. It has M = 100,000 kilograms, ω = 5.5 per second and a friction of c = 12,000 newtons per metre a second. People who walk on a swaying floor put their feet a little wider, and by that each of them pushes *with* the motion, with 300 newtons for every metre a second. (This was measured in London in the year 2000, when the Millennium Bridge had to be closed two days after its opening.)

- (a) N people are on the bridge. Write down T and D. For which N does the rest state become unstable?
- (b) What would you have noticed with 35 people? With 39?
- (c) With 60 people, how long does it take until a small swaying has doubled?
- (d) The swaying does not grow for ever. Why? What is this end state called?
- (e) 300 people are to be allowed. How large must c be? Give it also as a damping ratio c/(2Mω).

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A push in step with the speed is negative friction. The trace goes through 0.

(a) T = −(12,000 − 300N)/100,000 and D = ω² = 30.25. T becomes positive for N > 40.

(b) Nearly nothing. The friction that is left is 1,500 with 35 people and 300 with 39. A sway takes longer and longer to die out, but it dies out. *With 39 people every sway dies out, with 41 every sway grows.* A test with few people shows nothing alarming, unless one measures the friction.

(c) T = 6,000/100,000 = 0.06, and the real part of λ is half of it, 0.03. ln 2/0.03 = 23 seconds.

(d) When it sways too much, people stop walking and hold on to the rail. Then they no longer push. So the friction is negative for small swaying and positive for large. A limit cycle.

(e) c > 300 · 300 = 90,000. The ratio is 90,000/(2 · 100,000 · 5.5) = 0.082, about 8 per cent, where the bridge had 1.1. In London dampers were built in, and since then the bridge has been still.

**Check.** 12,000/300 = 40.

**Answer:** (a) N > 40. (b) Hardly anything, only that swaying dies out slowly. (c) 23 seconds. (d) People stop; a limit cycle. (e) 90,000, a ratio of 8 per cent.

</details>

**9.** *A heavy ball on a long wire.* The friction of the air on a large slow ball grows with the *square* of the speed. In suitable units x″ = −x − 0.1 x′ $$\lvert x'\rvert$$.

- (a) What does J say about the state of rest?
- (b) In half a swing with the amplitude A the air takes the energy 0.1 times the integral of $$\lvert x'\rvert$$³. Show that this is 0.1 · (4/3)A³.
- (c) The energy is A²/2. Show that the amplitude falls by 0.133 A² in each half swing, and that 1/A therefore *grows by 0.133* each time.
- (d) The ball starts with A = 1. How large is A after 15 half swings, and after 75? Compare with a friction that takes 13.3 per cent each time.
- (e) A student measures the first five half swings. They lose 12, 11, 10, 9 and 8 per cent. "About 10 per cent each," says the student, "and the rest is error of measurement. So after 75 of them nothing is left." What should make them suspicious?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The friction has no linear part. The lens sees a swing without friction, and yet it comes to rest.

(a) The slope of x′ $$\lvert x'\rvert$$ at 0 is 0. The rows are (0, 1) and (−1, 0): "centre".

(b) With x = A cos t, $$\lvert x'\rvert$$ = A sin t between 0 and π. The integral of sin³ over this is 4/3 (lesson 10.7).

(c) The change of A²/2 is A · ΔA (for small steps). So A ΔA = −0.133A³ and ΔA = −0.133A². The change of 1/A is −ΔA/A² = +0.133.

(d) 1/A = 1 + 15 · 0.133 = 3, so A = 0.33. After 75: 1 + 10 = 11, A = 0.09. With 13.3 per cent each time it would be $$0.867^{15} = 0.118$$ and $$0.867^{75} = 0.00002$$.

(e) Errors of measurement go up and down. These numbers only go down. The percentage itself falls with A, it is about 13.3A per cent: after 15 half swings about 4, after 75 about 1. *Draw ln A against the number of the swing.* If it is no straight line, the friction is not proportional to the speed. (In the end a small part that is proportional takes over. It is always there.)

**Check.** The computer finds 1/A = 1.134, 1.267, 1.401, 1.534 after the first four half swings.

**Answer:** (a) A centre. (b) and (c) as shown. (d) 0.33 and 0.09, instead of 0.118 and 0.00002. (e) The percentage is not constant.

</details>

**10.** *A switch made of two genes.* In the year 2000 Timothy Gardner, Charles Cantor and James Collins built a switch into a bacterium. Two genes, each of which holds down the other. In a simple form, x and y are the amounts of their products:

$$x' = \frac{a}{1 + y^2} - x \qquad y' = \frac{a}{1 + x^2} - y$$

- (a) Show that at every fixed point x = y or xy = 1. (*Hint:* write x(1 + y²) = a and y(1 + x²) = a, and subtract.)
- (b) For a = 2.5 find the two fixed points with xy = 1.
- (c) What kind are they?
- (d) Show that the point with x = y is a saddle as soon as x > 1. For which a does the switch begin to exist?
- (e) How do you switch it over, and why does it then *stay*, when the signal has gone?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Each hampers the other more than itself. These are the two apps again.

(a) x + xy² − y − x²y = (x − y) − xy(x − y) = (x − y)(1 − xy) = 0.

(b) If xy = 1, then x(1 + y²) = x + y. So x + y = 2.5 and xy = 1: x = 2, y = ½, or the other way round.

(c) The slope of a/(1 + y²) is −2ay/(1 + y²)². At y = ½ this is −2.5/1.5625 = −1.6. In the other line, at x = 2, it is −10/25 = −0.4. The rows of J are (−1, −1.6) and (−0.4, −1). T = −2, D = 1 − 0.64 = 0.36, and T² = 4 > 1.44. Stable nodes, both.

(d) On x = y both slopes are −2ax/(1 + x²)². With a = x(1 + x²) this is −2x²/(1 + x²). D = 1 − (this)² is negative as soon as 2x² > 1 + x², so x > 1. And x = 1 belongs to a = 2. *For a > 2 there are two stable states, for a < 2 only one.*

(e) A short signal holds down x for a while. y rises, and the state crosses the watershed x = y. After that it runs to the other point by itself. *The cell remembers.* A state that stays without a signal is what we call memory. In a computer two transistors that hold each other down do the same.

**Check.** In (b): 2.5/(1 + ¼) = 2, and 2.5/(1 + 4) = ½.

**Answer:** (a) as shown. (b) (2, ½) and (½, 2). (c) Stable nodes. (d) a > 2. (e) With a short signal that pushes it across x = y.

</details>

### Stretch

**11.** *Heights that fall.*

- (a) x′ = −x + y², y′ = −xy − y³. Try V = x² + y². What does it prove?
- (b) The swing with friction: θ′ = v, v′ = −sin θ − 0.3v. Take the energy V = v²/2 + 1 − cos θ. Show that V′ = −0.3v². It is 0 whenever v = 0, also at the turning points. Why does the swing nevertheless not stop there?
- (c) In (b) show: whoever starts with V < 2 can never go over the top. How large may the speed at the bottom be for this guarantee? Compare with the 2.63 of Step 5.
- (d) Find a law whose J at the origin is the zero matrix and whose origin attracts everything.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) V′ = 2x(−x + y²) + 2y(−xy − y³) = −2x² + 2xy² − 2xy² − 2y⁴ = −2x² − 2y⁴. This is negative everywhere except at 0. So every start in the whole plane goes to the origin. *J would only have said it for small distances, and here not even that*: its rows are (−1, 0) and (0, 0), with an eigenvalue 0.

(b) V′ = vv′ + sin θ · θ′ = −v sin θ − 0.3v² + v sin θ = −0.3v². At a turning point v = 0, but v′ = −sin θ is not 0. In the next moment v is no longer 0, and V falls again. It can only stay where v *remains* 0, and those are the fixed points.

(c) To stand at the top one needs V = 0 + 1 + 1 = 2. V never rises, so from below 2 it is out of reach. At the bottom V = v²/2 < 2 means v < 2. The true limit is 2.63, for the friction helps. *A Lyapunov function gives a safe region, not the whole one.*

(d) For example x′ = −x³, y′ = −y³. V = x² + y² gives V′ = −2(x⁴ + y⁴).

**Check.** For (c) without friction the limit must be exactly 2. The computer finds 2.000.

**Answer:** (a) Everything goes to the origin. (b) as shown. (c) v < 2, on the safe side of 2.63. (d) x′ = −x³, y′ = −y³.

</details>

**12.** *How long does it take to fall off a saddle?* Near a saddle the mistake ε grows like $$\varepsilon e^{\lambda t}$$.

- (a) After what time is it as large as 1?
- (b) The book: λ = 0.6Ω and two turns a second. How long is this for ε = 1/100? How much longer if you throw ten times as carefully?
- (c) How exactly must you throw so that after 0.8 seconds the mistake is still below one tenth?
- (d) A wing nut spins freely in a space station. It turns over, spins the other way round for a while, turns over again, and so on, with nearly equal pauses. Explain the pauses.
- (e) A learning program seems to be stuck: for hours the error does not get better, and then suddenly it falls. What could it have met?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$t = \ln(1/\varepsilon)/\lambda$$.

(b) λ = 0.6 · 12.57 = 7.54. ln 100/7.54 = 0.61 seconds. Ten times more careful gives ln 10/7.54 = 0.31 seconds more. *Care helps only by its logarithm.*

(c) $$\varepsilon e^{7.54\cdot0.8} = 0.1$$, so ε = 0.1/417 = 0.00024. This is an angle of 0.014 degrees.

(d) It goes round on a path that passes close to two saddles, "spin this way" and "spin the other way". Near a saddle the state moves slowly. It creeps in along one line and out along the other, and in between it goes over quickly. Nothing is lost, so each round is like the one before.

(e) A saddle. Near it the slopes are tiny, so nothing seems to happen, though there is a way down. (Lesson 12.14 had a paper about this.)

**Check.** Start the exact law with p = Ω/100 and r = 0. After 0.79 seconds q goes through 0, and the book is in the middle of turning over. So 0.61 is the right size and a little short. One reason is that only half of this mistake lies in the direction that grows.

**Answer:** (a) ln(1/ε)/λ. (b) 0.61 s, and 0.31 s more. (c) To 0.00024, or 0.014°. (d) It passes two saddles. (e) A saddle.

</details>

**13.** *One landscape, or two players.* Let f(x, y) be a smooth height.

- (a) *One* walker goes downhill: x′ = −∂f/∂x, y′ = −∂f/∂y. Show that J is minus the Hessian matrix. Why can there be no spirals? Why no closed loops?
- (b) *Two players* share the height. The first moves x and wants it low, the second moves y and wants it high: x′ = −∂f/∂x, y′ = +∂f/∂y. Take f = xy. What happens?
- (c) They do not move all the time but in steps of the length h, both at once. By which factor does the distance from (0, 0) change in each step?
- (d) Now f = xy + ½ax² − ½by², where each player also pays for large moves. Find T and D. For which a and b does it settle?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The slopes of −∂f/∂x are −∂²f/∂x² and −∂²f/∂x∂y, and so on. This is −H. It is symmetric, so its eigenvalues are real (lesson 12.14): no spirals and no centres. And f itself falls along each path, since f′ = −$$\lvert ∇f\rvert^2$$. Whoever only goes down never comes back to the same place.

(b) x′ = −y, y′ = x. The rows are (0, −1) and (1, 0), T = 0 and D = 1. The law is linear, so it really is a centre. They run round each other for ever. *Neither does anything wrong.*

(c) The new point is (x − hy, y + hx). The square of its distance is (x − hy)² + (y + hx)² = (1 + h²)(x² + y²). So the factor is √(1 + h²), *always larger than 1*. In steps the circle becomes a spiral outwards.

(d) x′ = −y − ax, y′ = x − by. T = −(a + b) and D = ab + 1. It settles if a + b > 0 and ab > −1. It is enough that one of the two is careful.

**Check.** For (d) with a = 0 and b = 2: T = −2, D = 1. T² = 4D, just no turning any more.

**Answer:** (a) J = −H is symmetric, and f falls. (b) They circle for ever. (c) √(1 + h²). (d) T = −(a + b), D = 1 + ab; if a + b > 0 and ab > −1.

</details>

## In a paper

Lars Mescheder, Andreas Geiger and Sebastian Nowozin, "Which Training Methods for GANs do actually Converge?", *Proceedings of the 35th International Conference on Machine Learning* (2018).

**The task.** In those years the best pictures by computers came from two networks that train against each other. The *generator* makes pictures. The *discriminator* looks at real and made pictures and says which is which. The first wants to deceive, the second does not want to be deceived. When it works, it is wonderful. But very often it did not settle. The quality went up and down for days. Many repairs were on the market, and nobody could say which of them really helped, and why.

**The idea.** Take the smallest example in which the trouble can still be seen. The authors quote a colleague for this: "Simple experiments, simple theorems are the building blocks that help us understand more complicated systems." Their example has one number for each player. All real pictures are a single point, 0. The generator makes one point, θ. And the discriminator is a straight line through 0 with the slope ψ: it gives the point x the mark ψx. They call it the Dirac-GAN.

Both share one height, L = f(ψθ) + f(0), with a rising function f. The generator moves θ so that L falls, the discriminator moves ψ so that L rises. It is Problem 13 again:

$$\theta' = -\psi\,f'(\psi\theta) \qquad \psi' = \theta\,f'(\psi\theta)$$

**Count along.** The only fixed point is (0, 0): the generator hits the truth, and the discriminator gives everything the same mark. This is what one wants. The usual choice is $$f(t) = -\ln(1 + e^{-t})$$, with f′(0) = ½. At (0, 0) the rows of J are (0, −½) and (½, 0). So T = 0, D = ¼ and λ = ±½i.

You know what that means: *the lens sees nothing.* The authors know it, too. They write that in this case the system "… can be convergent, divergent or neither". So they look for something that is kept.

**Work it.** (a) Show that θ² + ψ² never changes, for every f. (b) Now in steps of the length h, both at once. Show that the distance from (0, 0) gets larger in *every* step, as long as f′ is not 0. (c) With h = 0.1, by which factor near (0, 0)? After how many steps has it doubled?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) (θ² + ψ²)′ = 2θθ′ + 2ψψ′ = −2θψf′ + 2ψθf′ = 0. The paths are circles. The players run round each other and never arrive.

(b) With g = f′(ψθ) the new point is (θ − hψg, ψ + hθg). The square of its distance is (θ² + ψ²)(1 + h²g²), for the mixed terms cancel. This is larger, whatever the step.

(c) √(1 + 0.01/4) = 1.00125. It has doubled after ln 2/ln 1.00125 = 555 steps. *So slowly that one may take it for noise.*

</details>

{% include figure.html name="ph-gan" caption="The two players from the same start. In steps they are driven outwards. With a small penalty for a steep line they come to rest." %}

**The repair.** Why does nothing hold the discriminator at 0? Even if the generator is exactly right, a line with a slope costs nothing. The authors say: "… there is no incentive for the discriminator to move to the equilibrium discriminator." So let it pay for its slope. With a penalty of γψ²/2 the second line becomes ψ′ = θf′(ψθ) − γψ.

**Work it.** (a) Find T, D and the eigenvalues at (0, 0). (b) For which γ is there no turning any more? (c) In steps of the length h a pure motion is multiplied by 1 + hλ. Show that for small γ it settles only if h < 4γ. What does this say about a weak penalty?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The rows are (0, −½) and (½, −γ). T = −γ, D = ¼, so λ = −γ/2 ± √(γ²/4 − ¼). For every γ > 0 the real part is negative, so the point attracts. For a small γ it is a stable spiral.

(b) If γ²/4 = ¼, so for γ = 1. In general it is γ = 2f′(0), and this is the number in the paper. *The two players then behave like one that goes downhill.*

(c) $$\lvert 1+hλ\rvert^2$$ = 1 + hT + h²D, for this is $$(1 + h\lambda)(1 + h\bar\lambda)$$. It is 1 − hγ + h²/4, and this is below 1 if h < 4γ. A weak penalty needs small steps, and then training takes long. The eigenvalues are stable, but only just.

</details>

**What came out.** On this small example the authors went through the methods that people used. Some of the best known fail: they do not settle. Others work. Then they took the simplest one that works, the penalty at the real pictures only, and trained large networks with it. The method is known as "R1" today, and it was used in many of the picture machines that came later.

**Read closely.** Three things.

First, *a slip in the most important formula.* The paper defines the arrows in its equation (2) as minus the slope of L in θ, and plus the slope in ψ. One paragraph later, equation (3) writes the same thing for continuous time, and there the two letters have changed places: $$\dot\theta = -\partial L/\partial\psi$$ and $$\dot\psi = +\partial L/\partial\theta$$. Take it at its word and you get θ′ = −θf′ and ψ′ = +ψf′. That is a *saddle*, with the eigenvalues ±½, and not a centre. The lemma that follows is right, and it belongs to (2). *If you program from a paper, check each formula with the case that you can do by hand.*

Second, what the word "converge" means here. The result is *local*: near the right point, for small steps. The authors say so. Example 3 tells you why this matters. A start far away has no promise.

Third, the step from one number to millions. The small example can prove that a method *may fail*. It cannot prove that a method works for large networks. For this the authors need a longer proof with assumptions, and experiments. One of the methods that fails on the small example, they admit in a footnote, "… has been successfully applied in practice".

**Four things for a reader.**

1. Look for the smallest example in a paper, and do it by hand. If you can do that, you can follow the rest.
2. "Eigenvalues with negative real part" is about small disturbances. Ask how large the region is.
3. When eigenvalues are imaginary, look for the sentence in which the authors find something that is kept or something that falls. If it is missing, something is missing.
4. If several players each follow their own slope, do not think of a landscape. There is none.

## In code

Optional. Nothing later depends on it.

The program does the recipe of Step 3 for any law with two numbers. It starts Newton's method at many places, collects the fixed points, builds the matrix of slopes from small steps, and names each point by T and D alone.

```python
import math


def slopes(rule, x, y, h=1e-5):
    """The Jacobian matrix at (x, y), from small steps to both sides."""
    right, left = rule(x + h, y), rule(x - h, y)
    up, down = rule(x, y + h), rule(x, y - h)
    return [[(right[i] - left[i]) / (2 * h), (up[i] - down[i]) / (2 * h)]
            for i in (0, 1)]


def kind(J):
    """Name the fixed point from the trace and the determinant alone."""
    T = J[0][0] + J[1][1]
    D = J[0][0] * J[1][1] - J[0][1] * J[1][0]
    if D < -1e-6:
        return "saddle"
    if abs(D) < 1e-6:
        return "an eigenvalue 0, ask further"
    if abs(T) < 1e-6:
        return "centre or not, ask further"
    shape = "spiral" if T * T < 4 * D - 1e-6 else "node"
    return ("stable " if T < 0 else "unstable ") + shape


def rest(rule, x, y):
    """Newton's method for two equations, from the guess (x, y)."""
    for _ in range(50):
        f, g = rule(x, y)
        (a, b), (c, d) = slopes(rule, x, y)
        det = a * d - b * c
        if abs(det) < 1e-9:
            return None
        dx, dy = (d * f - b * g) / det, (a * g - c * f) / det
        x, y = x - dx, y - dy
        if abs(dx) + abs(dy) < 1e-11:
            return x, y
        if abs(x) + abs(y) > 1e3:
            return None
    return None


def survey(rule, xs, ys):
    """All fixed points that Newton finds from a grid of guesses."""
    found = {}
    for gx in xs:
        for gy in ys:
            p = rest(rule, gx, gy)
            if p and xs[0] <= p[0] <= xs[-1] and ys[0] <= p[1] <= ys[-1]:
                spot = (round(p[0], 3) + 0.0, round(p[1], 3) + 0.0)
                found.setdefault(spot, kind(slopes(rule, *p)))
    return sorted(found.items())


def swing(angle, v):
    return v, -math.sin(angle) - 0.3 * v


def apps(x, y):
    return x * (1 - x - 2 * y), y * (1 - y - 2 * x)


def pigs(price, n):
    return 0.5 * (10 - n - price), n * (price - 4)


if __name__ == "__main__":
    grid = [k / 4 for k in range(-4, 45)]
    for name, rule in (("swing", swing), ("apps", apps), ("pigs", pigs)):
        print(name)
        for (x, y), what in survey(rule, grid, grid):
            print(f"  ({x:6.3f}, {y:6.3f})  {what}")
```

It prints:

```text
swing
  ( 0.000,  0.000)  stable spiral
  ( 3.142,  0.000)  saddle
  ( 6.283,  0.000)  stable spiral
  ( 9.425,  0.000)  saddle
apps
  ( 0.000,  0.000)  unstable node
  ( 0.000,  1.000)  stable node
  ( 0.333,  0.333)  saddle
  ( 1.000,  0.000)  stable node
pigs
  ( 4.000,  6.000)  stable spiral
  (10.000,  0.000)  saddle
```

Note what the program says when T or D is zero: "ask further". A program that calls such a point a centre would sometimes be wrong.

**Your turn.** Let the two networks of the paper play. Write their steps, once with both moving at the same time, once in turns (the discriminator already sees the new θ), and once with a penalty. Start at (1, 0) and look at the distance from the goal after 1000 steps.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def pull(t):
    """The slope of f(t) = -log(1 + exp(-t))."""
    return 1 / (1 + math.exp(t))


def train(steps, h, penalty=0.0, turns=False):
    """Two players: x is the generator, y the discriminator."""
    x, y = 1.0, 0.0
    for _ in range(steps):
        new_x = x - h * y * pull(x * y)
        seen = new_x if turns else x
        y += h * (seen * pull(seen * y) - penalty * y)
        x = new_x
    return math.hypot(x, y)


for h in (0.1, 0.4):
    both = train(1000, h)
    turns = train(1000, h, turns=True)
    calm = train(1000, h, penalty=0.3)
    print(f"step {h}: at once {both:9.2f}   in turns {turns:5.2f}"
          f"   with penalty {calm:.1e}")
```

It prints:

```text
step 0.1: at once      2.41   in turns  1.01   with penalty 1.1e-06
step 0.4: at once      3.72   in turns  1.00   with penalty 7.4e-19
```

At once, they drift outwards, and more so with larger steps. In turns, they keep their distance, as the paper says. With the penalty they arrive. *One small term in one line of the program makes the difference between never and soon.*

</details>
