---
title: "Paper Lab 18: Complex Analysis. Nyquist 1932, and Barvinok 2014"
description: "Two papers that never ask where a function is zero, only where it is not. In 1932 Harry Nyquist finds out when a machine that listens to itself begins to howl, by drawing one curve and looking at one point. In 2014 Alexander Barvinok gets hold of a number that has more parts than there are atoms, because a small disc is free of zeros. You repeat both by hand, find two slips in Nyquist's formulas and one in his words, build a loop in which a tone comes back eight times as strong and still dies out, and answer a question that Barvinok's paper leaves open."
kind: practice
level: Advanced
time: 12 h
math: true
prereqs:
  - /math/complex-analysis/mixed-practice/
next:
  - /math/discrete-mathematics/divisibility-and-euclid/
---

Bente sets up the loudspeakers in a village hall. The microphone stands on the stage, somebody turns a knob a little further, and the hall begins to howl. What comes out of the loudspeaker goes into the microphone, and from there into the loudspeaker. *At which point of the knob does a loop like this run away?*

The next morning Bente plans the night shifts at a canal lock. Three people, three shifts, and for each pair a chance that this person is free in that night. *In how many ways can the shifts be filled, on average?* For three people that is a sum with 6 terms. For sixty people it is a sum with more terms than there are atoms in the universe, and nobody knows a short way.

These two questions seem to live in different worlds. But each has a famous paper, and both papers do the same thing. They take a function of a complex number and ask where it is 0. They cannot find the zeros. Then they notice that they do not need them. *It is enough to be sure of a region in which there are none.* In the first paper it is the right half of the plane, and the prize is that the howling stops. In the second it is a disc round 0, and the prize is a good value for a number that nobody can calculate exactly in a reasonable time.

Nyquist is Parts 1 to 6, Barvinok is Parts 7 to 11, and Part 12 needs both. The two halves do not need each other. Take two sittings for each paper. You need a pocket calculator with keys for ln and for the angles, and squared paper.

## The papers

- Harry Nyquist, "Regeneration Theory", Bell System Technical Journal, volume 11, January 1932, pages 126 to 147.
- Alexander Barvinok, "Computing the Permanent of (Some) Complex Matrices", arXiv:1405.1303, version 2 of June 2014, 12 pages.

The letters of Nyquist:

- **A** is the strength of the amplifier, a real number. **J(iω)** says what the rest of the loop does to a wave with the rate ω. So **AJ** is what one round trip does: its size is the factor, its angle the shift.
- **w(z)** is the same thing for every z in the right half of the plane, and w(iω) = AJ(iω). We mostly write w.
- **F** belongs to the disturbance that is thrown into the loop, and **s(t)** is all that is heard of it at the time t.
- **x** and **y** are the two parts of z = x + iy. "The locus x = 0" is the imaginary axis, or its picture.

The letters of Barvinok:

- **A** is a square table with n rows, its entries are $$a_{ij}$$. **per A** is its permanent, which Part 7 explains. **J** is the table that is filled with ones. So A and J are something else here than in the first half.
- $$S_n$$ is the set of all orders of n things. **ln** is the natural logarithm, **ε** a small error, and **δ** a radius.

## The question

*What is the obvious guess about loops?* That a loop is safe as long as no wave comes back stronger than it left, and dangerous as soon as one does. It sounds like common sense, and it is wrong. The engineers of the telephone company had amplifiers in which waves came back about a hundred times as strong, and they stood still. So those who worked with them had a better rule of thumb: what counts is whether a wave comes back stronger *and in step*. That is nearer to the truth, and it is wrong too. In Part 5 you build the loop that proves it.

*And what did one believe about permanents?* That they are out of reach. Leslie Valiant showed in 1979 that whoever finds a quick way for permanents has at the same time found one for a huge family of other counting problems, and hardly anybody thinks that such a way exists. That is about the *exact* number. For tables without negative entries one can come as near as one likes with the help of chance, in a time that grows only like a fixed power of n. Mark Jerrum, Alistair Sinclair and Eric Vigoda showed this in 2001. Barvinok needs no chance, and the entries may also be negative or complex. This does not contradict Valiant. The word "Some" in the title is the whole point: for some tables it can be done, and one can say for which.

## Part 1: The list that lies

Nyquist begins with a definition, and you should learn it by heart, because everything hangs on it:

> The circuit will be said to be stable when an impressed small disturbance, which itself dies out, results in a response which dies out.

Then he looks at what people had tried so far. A wave cos ωt goes into the loop. After one trip it comes back multiplied by AJ, after two trips by A²J², and so on. So everything together is the wave times

$$\begin{aligned} &1+AJ+\cdots+A^nJ^n \\[6pt] &\quad=\frac{1-A^{n+1}J^{n+1}}{1-AJ} \end{aligned} \tag{e}$$

{% include figure.html name="lab18-loop" caption="The loop. What leaves the amplifier goes through a network back to its entrance. One round trip multiplies a wave by the complex number AJ." %}

**1.** Three loops. For the wave in question the first has AJ = 0.8, the second −2 and the third 2.

- (a) Calculate the sum (e) for all three, with n = 1, 2, 3 and 10.
- (b) What does the short formula 1/(1 − AJ) give for each of them?
- (c) About the experiments Nyquist reports: the first loop is quiet, and so is one in which AJ is "a negative quantity numerically greater than one". A loop with AJ "positive and greater than 1" runs away. Which of the three facts does the list explain? Which does the short formula explain?
- (d) What would the number for the third loop mean, if one took it seriously?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) and (b) in one table, with n at the top:

| AJ | 1 | 2 | 3 | 10 | formula |
| --- | --- | --- | --- | --- | --- |
| 0.8 | 1.8 | 2.44 | 2.95 | 4.57 | **5** |
| −2 | −1 | 3 | −5 | 683 | **⅓** |
| 2 | 3 | 7 | 15 | 2,047 | **−1** |

(c) The list has a sum only for $$\lvert AJ\rvert$$ < 1. So it explains the first loop, and it explains that the third runs away. But it says the same about the second, and that one stands still. The short formula explains the first and the second. But it gives a peaceful finite number for the third, which runs away. **Each of the two is wrong once.** That is what makes the puzzle.

(d) The formula says: put in a wave of size 1, and there will be a wave of size 1 *upside down*. It is indeed a steady state, because −1 = 1 + 2 · (−1). If the loop were in this state, it would remain in it. But it is like a pencil that stands on its point. It solves the equation, and no pencil ever gets there by itself.

**Check.** For AJ = −2 and n = 10: (1 + 2¹¹)/3 = 2,049/3 = 683 ✓.

**Answer:** (a) 1.8, 2.44, 2.95, 4.57; −1, 3, −5, 683; 3, 7, 15, 2,047; (b) 5, ⅓ and −1; (c) the list is wrong about −2, the formula is wrong about 2; (d) a state that would keep itself up but is never reached

</details>

**2.** Two loops, and at the rate ω = 0 both have AJ = −2. In loop A a round trip takes exactly one second, and everything comes back doubled and upside down. In loop B there is one slow stage, $$AJ=\dfrac{-2}{1+i\omega}$$. At t = 0 somebody switches on a steady input of size 1.

- (a) Loop A: x(t) = 1 − 2x(t − 1), and before t = 0 all is silent. Calculate x in the first five seconds.
- (b) Loop B: what comes back, v, obeys v′ = −v − 2x with x = 1 + v and v(0) = 0. Calculate x(t), and what it becomes.
- (c) At which rates does loop A return a wave in step, and with which factor? Can this happen in loop B?
- (d) So what is wrong with the question "is a loop with AJ = −2 stable?"

<details class="check" markdown="1">
<summary>Solution</summary>

(a) **1, −1, 3, −5, 11.** These are exactly the sums of Problem 1. Loop A runs away.

(b) v′ = −v − 2(1 + v) = −3v − 2. The balance is v = −⅔, and the way there goes like $$e^{-3t}$$ (lesson 15.2). So

$$x(t)=\tfrac13+\tfrac23e^{-3t}$$

It starts at 1 and settles at **⅓**, the value of the short formula. Loop B is quiet.

(c) In loop A, $$AJ=-2e^{-i\omega}$$. The second of delay turns fast waves further. At ω = π the minus is used up, and **AJ = +2**: this wave comes back in step and twice as strong. It comes again at 3π, 5π and so on. In loop B the size falls from 2 to 0, while the angle only turns from 180 to 90 degrees. It **never** gets to 0 degrees.

(d) That it names one wave only. The switch at t = 0 makes *all* waves at once, a little of each rate, and if a single one of them grows, it ends as a howl. *One value of AJ is a point. One needs the whole curve.*

**Check.** (b) at t = 0: x = ⅓ + ⅔ = 1 ✓. And x′(0) = −2, which is −v − 2x with v = 0 and x = 1 ✓.

**Answer:** (a) 1, −1, 3, −5, 11; (b) x = ⅓ + ⅔$$e^{-3t}$$, and it becomes ⅓; (c) loop A at ω = π, 3π, 5π, … with the factor 2, loop B never; (d) it names one rate, and a disturbance contains them all

</details>

Nyquist's own diagnosis is shorter. The wave cos ωt has either been going on for ever, or it was switched on at some time. In the first case the sums are infinite. In the second there are beginnings, and nobody has looked at them. "Briefly then, the difficulty with this method is that it neglects the building-up processes."

## Part 2: One trip after the other

So let us look at the beginning. In Example 1 of the paper the loop has one slow stage and no reversal:

$$AJ(i\omega)=\frac{B}{\alpha+i\omega} \tag{41}$$

with positive numbers B and α. Struck by a hammer, such a stage answers with $$Be^{-\alpha t}$$. This answer is the first thing one hears, $$f_0(t)$$. It goes round and comes out as $$f_1(t)$$, and so on. Each trip is a convolution, as in [lesson 17.6](/math/fourier-analysis/convolution/):

$$f_n(t)=\int_0^t Be^{-\alpha(t-\lambda)}\,f_{n-1}(\lambda)\,d\lambda$$

**3.** The paper says on page 138: "It is suggested that the reader should sketch the first few terms graphically for B = α". Do what it says.

- (a) Calculate $$f_1$$ and $$f_2$$, and guess $$f_n$$.
- (b) Take B = α. Where is $$f_n$$ highest, and how high is it there? Sketch $$f_0$$ to $$f_3$$.
- (c) What does each single trip do for large t? What does the sum of all trips do, for B = ½α, for B = α and for B = 2α?
- (d) How can a sum refuse to die out when each of its terms dies out?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The two exponentials melt into one: $$e^{-\alpha(t-\lambda)}e^{-\alpha\lambda}=e^{-\alpha t}$$ does not contain λ. So $$f_1=B^2e^{-\alpha t}\int_0^t d\lambda=B^2t\,e^{-\alpha t}$$. In the same way $$f_2=B^3\tfrac{t^2}{2}e^{-\alpha t}$$. Each further trip gives one more factor B and integrates the power once more:

$$f_n(t)=Be^{-\alpha t}\,\frac{(Bt)^n}{n!} \tag{42}$$

(b) The slope of $$t^ne^{-\alpha t}$$ is 0 at **t = n/α**. There the height is $$\alpha\,n^ne^{-n}/n!$$, that is α times 1, then **0.368, 0.271 and 0.224**. The hills come one after the other, each later and flatter than the one before.

{% include figure.html name="lab18-trips" caption="The first trips for B = α, each a hill that comes later and is flatter, and their sum, the straight line at the top." %}

(c) Each single trip dies out, whatever B is, because $$e^{-\alpha t}$$ is stronger than any power. The sum is the paper's (44):

$$\begin{aligned} s(t)&=Be^{-\alpha t}\Bigl(1+Bt+\tfrac{(Bt)^2}{2!}+\cdots\Bigr) \\[6pt] &=Be^{(B-\alpha)t} \end{aligned}$$

For B = ½α it dies out. For B = α it is the **constant α**, for ever. For B = 2α it **runs away**.

(d) *While the old hills sink, new ones rise behind them.* At the time t mainly the trips near n = Bt are heard. Nobody hears one trip for ever, but there is always another one. It is a crowd in a doorway: each person is gone after a minute, and the crowd stays all evening.

**Check.** By the gamma function the area under $$f_n$$ is $$(B/\alpha)^{n+1}$$ (use [lesson 10.14](/math/integral-calculus/functions-defined-by-integrals/)). With B = α each hill has the same area, 1. So flatter must mean wider ✓.

**Answer:** (a) f₁ = B²t$$e^{-\alpha t}$$, f₂ = ½B³t²$$e^{-\alpha t}$$, in general (42); (b) at t = n/α, with the heights 1, 0.368, 0.271, 0.224 times α; (c) every trip dies out, the sum dies out for B < α, stays for B = α and runs away for B > α; (d) new trips come up while the old ones sink

</details>

On page 133 Nyquist proves that this sum is always finite, for every loop and every t. He takes a bound M₀ for the disturbance, a bound N for what the loop answers to a blow, and gets

$$\lvert f_n(t)\rvert\leqq M_0N^n\,\frac{t^n}{n!} \tag{27}$$

**4.** A proof is there to be used, so use it.

- (a) Prove (27), with $$f_n=\int_0^t G(t-\lambda)f_{n-1}(\lambda)d\lambda$$, $$\lvert f_0\rvert$$ ≤ M₀ and $$\lvert G\rvert$$ ≤ N.
- (b) In Example 1 with B = 2α, how large is the bound for the whole sum at the time t = 3/α, and how large is the sum really?
- (c) At this time, how many trips must one count until less than 1 per cent of the sum is missing? *Hint:* you know the numbers $$e^{-6}6^n/n!$$ from [lesson 14.3](/math/probability-and-statistics/random-variables-and-their-distributions/).
- (d) The proof works for every loop, also for those that howl. So what does it prove, and what not? And why does the list of Part 1 have no such proof?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Step by step. $$\lvert f_1\rvert$$ ≤ ∫ N M₀ dλ from 0 to t, that is M₀Nt. Then $$\lvert f_2\rvert$$ ≤ ∫ N · M₀Nλ dλ = M₀N²t²/2. Each step brings a factor N, and integrating $$\lambda^{n-1}/(n-1)!$$ gives $$t^n/n!$$.

(b) Here M₀ = N = B. The bound for the sum is $$Be^{Bt}=Be^6=$$ **403 B**. The true value is $$Be^{(B-\alpha)t}=Be^3=$$ **20 B**. The bound is honest and crude. It throws away that each stage forgets.

(c) The shares $$e^{-6}6^n/n!$$ are the chances of a Poisson number with the mean 6. Up to n = 11 they add up to 0.980, up to n = 12 to **0.991**. So the original and **12 trips**. On average one hears the sixth trip, Bt = 6.

(d) It proves that at *each fixed time* the sum exists. It does not say that it is small, and it does not say what happens later, because the bound $$e^{Nt}$$ grows without end. In the list of Part 1 there is no t. All trips are counted as if they had happened already, infinitely many of them. But within a time t there is only room for about Nt trips. *That is the building-up process which the old method neglected: it took n to infinity first, and t had no say in it.*

**Check.** With B = 2α and t = 3/α, B − α = α, so (B − α)t = 3 and Bt = 6 ✓.

**Answer:** (a) integrate the bound of the trip before; (b) at most 403 B, really 20 B; (c) twelve; (d) the sum exists at every time, but nothing is said about late times; the old list has no time in it

</details>

## Part 3: A road where the list is right

Now the centre of the paper, pages 132 to 136. In [lesson 15.5](/math/differential-equations/the-laplace-transform/) a function of time got an image, and a convolution of functions became a product of images. So the n-th trip has the image $$Fw^n$$. The way back is an integral along a road in the right half of the plane:

$$f_n(t)=\frac{1}{2\pi i}\int_{s+}F\,w^n\,e^{zt}\,dz \tag{16}$$

Nyquist's road s+ is unusual. It is a huge half circle, from far down on the imaginary axis through the right half of the plane to far up. Why such a detour? He does not explain it. Find it out.

{% include figure.html name="lab18-roads" caption="Example 1 with B = 2α. Within the shaded circle a round trip makes a wave stronger, outside of it weaker. The half circle s+ runs far outside. The imaginary axis runs through the circle, and between the two lies a nail." %}

**5.** Take Example 1 with B = 2α and F = w. So

$$w(z)=\frac{2\alpha}{z+\alpha}$$

- (a) Where is $$\lvert w\rvert$$ < 1? Which part of the imaginary axis does not belong to it?
- (b) On which road may one sum the list $$F+Fw+Fw^2+\cdots$$ under the integral, and what comes out?
- (c) Now pull the road in, from s+ to the imaginary axis (lesson 18.4). At which nail does it get caught, and what does the nail bring? What is left on the axis, for t > 0?
- (d) "The next suggestion", in Part 1, was to use 1/(1 − AJ) without asking whether the list has a sum. That is the integral over the imaginary axis alone. What does it give for t > 0, and what for t < 0? Now say what is wrong with it.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\lvert w\rvert$$ < 1 means $$\lvert z+\alpha\rvert$$ > 2α: **outside the circle round −α with the radius 2α**. On the imaginary axis y² + α² ≤ 4α² holds for $$\lvert y\rvert$$ ≤ √3 α = 1.73 α. So for all the *slow* waves the list has no sum.

(b) **On s+**, if it runs outside the circle. There each term is smaller than the one before by a fixed factor, so summing and integrating may be swapped, and

$$s(t)=\frac{1}{2\pi i}\int_{s+}\frac{F}{1-w}\,e^{zt}\,dz$$

*That is the reason for the detour.* Far out every loop is weak, because no machine can follow a wave that is fast enough. There the list is right. And once it has been summed, one has a function, and a function goes on where its list ends (lesson 18.6).

(c) $$\dfrac{F}{1-w}=\dfrac{2\alpha}{z+\alpha-2\alpha}=\dfrac{2\alpha}{z-\alpha}$$. The nail sits at **z = α**, where w = 1, between the road and the axis. Its tag is $$2\alpha e^{\alpha t}$$. On the axis, for t > 0, one can close the road on the left, where $$e^{zt}$$ is small, and there is no nail at all: **0**. So $$s(t)=2\alpha e^{\alpha t}$$, as in (44) with B = 2α.

(d) For t > 0 it gives **0**. For t < 0 one must close on the right, clockwise, and gets **$$-2\alpha e^{\alpha t}$$**. So this function is silent after the blow and sounds *before* it. It is an answer before the question (lesson 18.4, "all nails on one side"). The arithmetic is without fault. But the short formula, used on the axis, tells the story of a loop that knows the future. In our world the road must pass the nail on the other side.

**Check.** The steady state of Problem 1 for AJ = 2 was −1. Take the image at z = 0: 1/(1 − w(0)) = 1/(1 − 2) = −1 ✓. And the integral of the answer before the question, from −∞ to 0, is $$-2\alpha\cdot\tfrac1\alpha=-2$$. With the blow itself, +1, that is −1 ✓.

**Answer:** (a) outside the circle round −α with radius 2α; $$\lvert \omega\rvert$$ ≤ 1.73 α does not belong to it; (b) on s+, and the sum is F/(1 − w); (c) at z = α, with 2α$$e^{\alpha t}$$, and nothing is left; (d) 0 after the blow and −2α$$e^{\alpha t}$$ before it, an answer before the question

</details>

So everything that lasts comes from the places with w(z) = 1 in the right half. To catch them all, Nyquist chooses a disturbance that makes the calculation easy, F = w′, and finds on page 136

$$\sum_{j=1}^{n}r_je^{z_jt} \tag{38}$$

where $$z_j$$ is "a root of 1 − w = 0 and $$r_j$$ is its order". For other disturbances he prints, if all the roots are different,

$$\sum_{j=1}^{n}\frac{F(z_j)}{w(z_j)}\,e^{z_jt} \tag{39}$$

**6.** Test both formulas before you believe them.

- (a) Calculate the tag of $$\dfrac{w'}{1-w}\,e^{zt}$$ at a zero of 1 − w of the order r. Compare with (38).
- (b) Who is right? Decide it with Example 1 and F = w′. Then the first thing that one hears is $$f_0=-Bt\,e^{-\alpha t}$$. The trips are $$f_n=-\dfrac{t}{n+1}\,Be^{-\alpha t}\dfrac{(Bt)^n}{n!}$$. Add them up.
- (c) Test (39) with Example 1 and F = w. What ought to come out, what does come out, and how must (39) read?
- (d) Does any of this harm the rule that follows from it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) w′ is minus the slope of 1 − w. Slope over function has the tag r at a zero of the order r (lesson 18.7). So the tag here is $$-r\,e^{z_jt}$$. In (38) **the minus is missing**.

(b) The sum is $$-e^{-\alpha t}\sum\dfrac{(Bt)^{n+1}}{(n+1)!}=-e^{-\alpha t}(e^{Bt}-1)$$. For large t that is $$-e^{(B-\alpha)t}$$. **Minus**, and r = 1.

(c) By (44) the sum is $$Be^{(B-\alpha)t}$$. The printed (39) gives w/w = 1, so $$e^{(B-\alpha)t}$$, and the factor B is lost. In fact w is 1 at each of these places, so the denominator $$w(z_j)$$ would do nothing at all. A denominator that is always 1 is a sign that something has dropped out. The tag by "top over slope" is $$F/(1-w)'$$, so (39) should read

$$-\sum_{j=1}^{n}\frac{F(z_j)}{w'(z_j)}\,e^{z_jt}$$

A dash and a minus have been lost. Test: $$w'=-B/(z+\alpha)^2$$ is −1/B at z = B − α. So −F/w′ = B ✓.

(d) **No.** The rule asks only whether there is a term that grows. Neither a sign nor a factor that is not 0 changes that. As with the wrong digit in Paper Lab 17: a slip is harmless exactly when the argument does not lean on it. But whoever takes (39) out of the paper to calculate *how loud* it gets, gets it wrong.

**Check.** The units. s(t) is measured like B, in "per second". (39) as printed gives a number without a unit when F = w. So the units alone would have found the slip ✓.

**Answer:** (a) $$-r\,e^{z_jt}$$, the minus is missing; (b) minus, by adding the trips; (c) it ought to be B$$e^{(B-\alpha)t}$$, and (39) needs w′ in the denominator and a minus in front; (d) no, the rule only asks whether a growing term exists

</details>

## Part 4: One curve, one point

"The system is therefore stable or unstable according to whether" the number of roots in the right half "is equal to zero or not". And now the step for which the paper is famous. This number can be *seen*:

> Rule: Plot plus and minus the imaginary part of AJ(iω) against the real part for all frequencies from 0 to ∞. If the point 1 + i0 lies completely outside this curve the system is stable; if not it is unstable.

**7.** Derive the rule with [lesson 18.7](/math/complex-analysis/residues/).

- (a) The road goes along the far half circle and comes back down the imaginary axis. On it, count the turns of the arrow 1 − w. What does the number count? Why are there no nails to subtract?
- (b) Why does the far half circle add nothing? So which picture is enough?
- (c) Show for Example 1 that the curve w(iω) is a circle with the diameter from 0 to B/α. When does the point 1 lie inside? Compare with (44).
- (d) Somebody puts into the loop a device that would run away already by itself. Is "the point lies outside" still the right rule?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Turns = zeros minus nails, each with its order (lesson 18.7). The zeros of 1 − w in the half disc are the places with w = 1, the ones that howl. A nail of w would be a wave that grows without any loop. Nyquist excludes it at the beginning with his condition (AIII): the network's answer to a blow must die out. So **turns = number of howling waves.**

(b) Far out w is nearly 0, so 1 − w hardly moves. What remains is the picture of the imaginary axis, and it is **the curve that one can measure**: send a wave with the rate ω once round the opened loop and write down how large it comes back and how much it is shifted. The arrow from 1 to w is −(1 − w). It turns just as often. *One needs no equation of the machine, and nobody has to solve anything.*

(c) $$w-\dfrac{B}{2\alpha}=\dfrac{B}{2\alpha}\cdot\dfrac{2\alpha-(\alpha+i\omega)}{\alpha+i\omega}=\dfrac{B}{2\alpha}\cdot\dfrac{\alpha-i\omega}{\alpha+i\omega}$$. The last fraction has mirror images above and below, so its size is 1. All w have the distance B/2α from the middle B/2α: **a circle from 0 to B/α.** The point 1 lies inside for **B > α**, and on the curve for B = α. In (44) the exponent is B − α ✓.

{% include figure.html name="lab18-circles" caption="Example 1 for B = ½α and for B = 2α. Below the axis ω runs from 0 to ∞, above it the mirror image. The larger circle has the point 1 inside." %}

(d) **No.** Such a device has a nail in the right half, and turns = zeros − nails. To be safe, the number of zeros must be 0, so the arrow must turn exactly **as often as there are nails, in the other direction**. The point must then lie *inside*. It is the case of a pole that one balances on a hand: without the loop it falls, and too *little* feedback is as bad as too much.

**Check.** For B = 2α the root is z = B − α = α, one of the order 1, and the arrow from 1 goes round the circle once ✓.

**Answer:** (a) the places with w = 1 on the right, and there are no nails because the network alone comes to rest; (b) w is nearly 0 there; the picture of the imaginary axis is enough; (c) the point 1 lies inside for B > α; (d) no, then the arrow must turn once for each nail, the other way round

</details>

Now to the machines that engineers really want. They *reverse* the wave in the amplifier, so that what comes back works against the input. Such a loop makes itself weaker, and in return it becomes steady and faithful. How strong may it be?

**8.** Take m equal slow stages, one behind the other, and a reversal: $$w=\dfrac{-G}{(1+i\omega/\alpha)^m}$$. For slow waves the loop returns −G. The paper has m = 1, 2 and 4, as Examples 2, 4 and 6.

- (a) m = 2. Show that the curve never meets the positive axis. What does this mean, and what does (51) say, $$s(t)=-Be^{-\alpha t}\sin Bt$$?
- (b) Each stage can turn a wave by less than 90 degrees. For m = 3 and more, at which rate has the wave been turned by another half circle, and how large may G be? Calculate the limit for m = 3, 4 and 6.
- (c) Check m = 4 with the zeros: Example 6 has $$w=-B^4/(\alpha+z)^4$$. Which zero lies furthest to the right? Compare with the growth in (56), $$e^{(B/\sqrt2-\alpha)t}$$.
- (d) Just below (56), on page 141, stands: "Fig. 6 shows the admittance diagram for B√2 − α < 0 and for B√2 − α > 0." What is wrong?
- (e) What happens to the limit for very many stages? Which loop do you know that is like this?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The minus is half a turn, and the two stages add up to less than 2 · 90 = 180 degrees. So the second half turn is never completed. The curve comes to 0 along the positive axis without touching it. **The loop is stable for every strength.** In (51) B stands only in the sine and in front, never in the exponent. A stronger loop rings faster, but it dies out as before. The paper is proud of this case: "the feed-back ratio may be made arbitrarily great and the angle arbitrarily small without the condition being unstable".

(b) Each stage must turn by 180/m degrees. A stage turns by the angle whose tangent is ω/α, so **ω = α tan(180°/m)**, and it weakens the wave by the factor cos(180°/m). The wave comes back in step with the factor G cosᵐ(180°/m), and this must stay below 1:

$$G<\Bigl(\frac{1}{\cos(180^\circ/m)}\Bigr)^{m}$$

| stages m | 3 | 4 | 6 |
| --- | --- | --- | --- |
| G stays below | **8** | **4** | **2.37** |

(c) (z + α)⁴ = −B⁴, so z = −α + B times a fourth root of −1. These roots point to 45, 135, 225 and 315 degrees. The ones furthest right are $$z=-\alpha+\tfrac{B}{\sqrt2}(1\pm i)$$. The real part is **B/√2 − α**, as in (56). It is 0 for B = √2 α. Then $$G=B^4/\alpha^4=4$$ ✓.

(d) The root is under the B in (56) and beside it in the sentence. It must read **B/√2 − α**. With B√2 − α the border would be at G = ¼, and that would be nonsense: a wave that comes back four times weaker cannot keep itself alive.

(e) For m = 10 the limit is 1.65, for m = 100 it is 1.05. **It goes to 1.** Very many tiny stages together only shift the wave and do not weaken it. That is a pure delay, the loop A of Problem 2. It howls as soon as anything comes back stronger. *Sluggish parts protect a loop, delays do not.*

{% include figure.html name="lab18-stages" caption="Reversed loops with G = 5 and two, three or four equal stages. Two stages never reach the positive axis, three cross it before the point 1, four cross it beyond." %}

**Check.** m = 3: cos 60° = ½ and 2³ = 8 ✓. m = 6: cos² 30° = ¾, and (4/3)³ = 64/27 = 2.37 ✓.

**Answer:** (a) two stages turn by less than half a circle; stable for every B; (b) ω = α tan(180°/m); 8, 4 and 2.37; (c) −α + B/√2 ± iB/√2; (d) it must be B/√2 − α; (e) the limit goes to 1, a pure delay

</details>

If the angle of w only ever falls when ω grows, there is a simpler form. Page 137:

> The system is stable or unstable according to whether or not a real frequency exists for which the feed-back ratio is real and equal to or greater than unity.

**9.** Back to Bente's hall. The loudspeaker hangs 6.8 metres from the microphone. The sound needs 20 milliseconds for that (at 340 metres a second), so the angle is that of a delay and falls all the time. The amplifier does not reverse, all other shifts are small. At one position of the knob, Bente has measured how much stronger or weaker each tone comes back:

| tone in Hz | 275 | 300 | 325 | 350 | 375 | 400 |
| --- | --- | --- | --- | --- | --- | --- |
| comes back times | 0.6 | 0.7 | 1.25 | 0.9 | 0.8 | 0.6 |

All other tones come back with less than 0.6.

- (a) Read the sentence of the paper once more, word by word. What does it say? Write it as it is meant.
- (b) Why is this simple form right when the angle always falls? Count turns.
- (c) Which tones between 275 and 400 Hz come back in step? Does the hall howl? What does the tone of 325 Hz do?
- (d) A guest moves the microphone half a metre towards the loudspeaker, "it will not matter". What happens?
- (e) What should Bente do?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Read strictly, "stable or unstable according to whether or not a real frequency exists" says: stable if one exists. **The words stand crosswise.** It is meant the other way round: *the system is unstable if there is a rate at which AJ is real and at least 1, and stable if there is none.* Everybody reads over it, because everybody knows what is meant.

(b) The point 1 lies inside if the arrow from 1 to w makes turns. A turn needs a crossing of the ray that runs from 1 to the right. If the angle of w always falls, each crossing goes the same way, from above to below. *So the crossings cannot cancel.* One crossing is enough for a howl, and without a crossing there is no turn.

(c) In step means a whole number of swings in 20 milliseconds: 50, 100, … and here **300, 350 and 400 Hz**. They come back with 0.7, 0.9 and 0.6, all below 1. **It does not howl.** The tone of 325 Hz makes 6.5 swings on its way. It comes back 1.25 times as strong, but upside down, and w = −1.25 is far from the point 1.

(d) 6.3 metres are 18.5 milliseconds. Now 325 Hz makes 6.02 swings. The tone with exactly 6 swings is 324 Hz, and there the loop returns about **1.22**, and a little more, because the microphone is nearer now. **The hall howls**, and the howl doubles every 0.06 seconds. Half a metre is half a wave of this tone, and half a wave turns "upside down" into "in step".

(e) Not trust the angle. *A small step in the room changes the size a little and the angle completely.* A person walks by, a door opens, and the angles are different. So one keeps **every tone below 1**, in or out of step: turn the knob down by a quarter, or take out the one narrow band round 325 Hz. Then no small move of the microphone can make it howl. (Much nearer to the loudspeaker every tone comes back stronger, twice as strong at half the distance. There Bente must measure again.) The engineer who builds an amplifier knows each angle and can use the finer rule. Bente cannot.

**Check.** (d): ln 1.22 = 0.199 per trip, so 0.693/0.199 = 3.5 trips for a doubling, and 3.5 · 0.0185 = 0.06 seconds ✓.

**Answer:** (a) the two cases stand crosswise, a rate with AJ ≥ 1 means unstable; (b) all crossings go the same way and cannot cancel; (c) 300, 350 and 400 Hz, no howl, and 325 Hz comes back upside down; (d) 324 Hz comes back in step with 1.22, and it howls; (e) keep every tone below 1

</details>

**10.** On page 128 Nyquist writes about reversed loops: "There are instances of $$\lvert AJ\rvert$$ being about 100 without the conditions being unstable." An amplifier has three stages, one for each tube. But by Problem 8 three equal stages stand at most 8. How did they get 100?

Take one slow stage and two fast ones. Let τ be the time of the fast stages, measured in the time of the slow one:

$$w=\frac{-G}{(1+z)(1+\tau z)^2}$$

- (a) Set z = iω and write the condition w = 1 as an equation without fractions. From its imaginary part get ω, from its real part the largest G.
- (b) Check with τ = 1. How small must τ be for G = 100?
- (c) A beginner wants to help and makes the *slow* stage four times faster, in the machine with G = 100. What happens?
- (d) Say the rule in one sentence.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) (1 + z)(1 + τz)² + G = 0. Multiplied out: τ²z³ + (τ² + 2τ)z² + (1 + 2τ)z + 1 + G = 0. With z = iω:

- imaginary part: −τ²ω³ + (1 + 2τ)ω = 0, so **ω² = (1 + 2τ)/τ²**
- real part: 1 + G = (τ² + 2τ)ω² = (τ + 2)(1 + 2τ)/τ

$$G=\frac{2}{\tau}+4+2\tau$$

(b) τ = 1: 2 + 4 + 2 = **8** ✓. For G = 100 we need 2/τ + 2τ = 96. So τ is very nearly 2/96, **about 1/48**. One stage must be 48 times slower than the other two.

(c) Then the fast stages are only 12 times faster than the slow one, τ = 1/12, and the limit is 24 + 4 + 0.17 = **28.2**. With G = 100 the machine **howls**, although the only change was that one part got *better*.

(d) **Make one stage lazy on purpose.** It weakens the fast waves before the others begin to turn them. Alone it can turn by no more than a quarter, and a quarter is harmless.

**Check.** Seen as angles for small τ: the slow stage turns by nearly 90 degrees, so each fast one must turn by 45, and that is at ω = 1/τ. There the slow stage weakens by about 1/τ, the two others together by 2. So G is about 2/τ ✓.

**Answer:** (a) ω² = (1 + 2τ)/τ², G = 2/τ + 4 + 2τ; (b) 8 ✓, and τ about 1/48; (c) the limit falls to 28, it howls; (d) one lazy stage, all others much faster

</details>

## Part 5: Eight times as strong, in step, and it dies

On page 137 two strange curves are drawn, Figures 3 and 4. The angle does not fall all the time, it turns back for a while. The curve crosses the positive axis twice beyond the point 1, and yet the point is outside. The paper gives no formula for such a curve. But it says what one would see:

> For low values of A the system is in a stable condition. Then as the gain is increased gradually, the system becomes unstable. Then as the gain is increased gradually still further, the system again becomes stable.

Here is a loop which does that, and in which everything comes out in whole numbers. Three slow stages, a reversal, and two stages that turn the *other* way, because they prefer fast waves:

$$w(z)=-A\,\frac{(1+z/10)^2}{(1+z)^3}$$

**11.** Do it all by hand.

- (a) Calculate w(iω) for ω² = 8 and for ω² = 35.
- (b) So the curve crosses the positive axis at two places. Where are they for A = 10, for A = 100 and for A = 200?
- (c) At ω² = 8 the curve goes from above to below, at ω² = 35 from below to above. Each crossing has a twin with negative ω, which goes the same way. How often does the arrow from 1 turn in the three cases? What do you predict?
- (d) Check it without any curve: 1 − w = 0 is a cubic equation for z. For which A does it have a pair of zeros exactly on the imaginary axis?
- (e) At A = 200 a wave with ω² = 8 comes back eight times as strong and in step. Why does it not grow?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Let ω² = 8. Then (1 + iω)³ = 1 − 3 · 8 + iω(3 − 8) = −23 − 5iω. And (1 + iω/10)² = 1 − 0.08 + 0.2iω = 0.92 + 0.2iω. That is exactly −0.04 times the other one. So **w = 0.04 A = A/25**.

Let ω² = 35. Then (1 + iω)³ = 1 − 105 + iω(3 − 35) = −104 − 32iω, and (1 + iω/10)² = 0.65 + 0.2iω. That is −1/160 times the other. So **w = A/160**.

(b)

| A | at ω² = 8 | at ω² = 35 |
| --- | --- | --- |
| 10 | 0.4 | 0.0625 |
| 100 | 4 | 0.625 |
| 200 | 8 | 1.25 |

(c) Only crossings beyond the point 1 count.

- A = 10: none. **No turn, stable.**
- A = 100: one, at 4, and its twin, both from above to below. **Two turns: two howling waves, unstable.**
- A = 200: at 8 down, at 1.25 up, each with its twin. The turns **cancel: stable.**

{% include figure.html name="lab18-pocket" caption="The same loop drawn differently, with the size to the right and the angle upwards. More strength pushes the curve to the right and changes nothing else. The dot is the point 1." %}

(d) (1 + z)³ + A(1 + z/10)² = 0. Multiplied out: z³ + (3 + A/100)z² + (3 + A/5)z + 1 + A = 0. With z = iω the imaginary part gives ω² = 3 + A/5, and the real part (3 + A/100)(3 + A/5) = 1 + A. So

$$\begin{aligned} \frac{A^2}{500}&-0.37A+8=0 \\[8pt] A&=\frac{0.37\pm\sqrt{0.1369-0.064}}{0.004} \\[8pt] &=\frac{0.37\pm0.27}{0.004} \end{aligned}$$

**A = 25 and A = 160**, with ω² = 8 and ω² = 35. Between 25 and 160 it howls, below and above it does not.

(e) The eight belongs to a *steady* wave. So ask the right question: which *growing* wave would keep itself up? It has z = σ + iω with σ > 0, and it must come back in step and **exactly** once as strong, w(z) = 1. The faster a wave grows, the weaker it comes back, because what comes back is from a time when it was smaller. In an ordinary loop one can let it grow just so fast that the eight has sunk to a one. Here the two rates that are in step move towards each other. At σ = 0.1 they are ω = 3.67 and 5.05, with the sizes 4.1 and 1.8. At σ = 0.2 there is no rate in step any more. *The wave loses its step before its strength has sunk to 1.* So no growing wave exists.

**Check.** At A = 25: z³ + 3.25z² + 8z + 26 = (z² + 8)(z + 3.25) ✓. At A = 160: z³ + 4.6z² + 35z + 161 = (z² + 35)(z + 4.6) ✓.

**Answer:** (a) A/25 and A/160; (b) 0.4 and 0.0625; 4 and 0.625; 8 and 1.25; (c) none, two, none; stable, unstable, stable; (d) A = 25 and A = 160; (e) a growing wave would have to come back in step and exactly once as strong, and it is out of step before that

</details>

**12.** Read page 128 and page 126 again, now that you know such a loop.

- (a) "There is an unstable condition whenever there is at least one frequency for which AJ is positive and greater than unity." The paper gives this as the experience of the engineers, "stated loosely", and adds that it "accords closely with the rule deduced below". Where does it not?
- (b) Nyquist assumes a "strictly linear amplifier". A real one gets weaker when it is driven hard. Loop number 11 runs at A = 200, all is quiet. Then there is a loud knock, and for a moment the amplifier gives only half. What happens, and does it end?
- (c) What happens each time the machine is switched on and the tubes warm up slowly?
- (d) A loop with three equal stages and G = 7 is safe too. Is it bothered by the knock?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At A = 200, and in the paper's own Figures 3 and 4. There a rate exists with AJ = 8, and the loop is stable. *The experience of the engineers was true for all the loops they had built, and false as a law.* In the paper the contradiction is not mentioned. One has to notice it. For a loop whose angle always falls, the old rule and the new one agree.

(b) With half the strength it acts like A = 100, and that lies in the band that howls. The wave grows, and because it is large, the amplifier stays weak. **It goes on howling after the knock is over.** The swing settles where the amplifier is weakened to about A = 25, because there the wave exactly keeps itself up. For small disturbances the loop is stable, for large ones it is not. Nyquist's definition says "small", and now you know what that word is there for.

(c) The strength rises from 0 to 200 and passes through the band from 25 to 160. It **howls while warming up**, and perhaps it never gets out, for the reason in (b).

(d) **No.** Less strength is always safe there. The border is crossed from one side only. *A loop that is safe only as long as it is strong needs a guard. A loop that is safe whenever it is weak does not.*

**Check.** At A = 25 the pair of zeros is on the axis, below 25 on the left, above it on the right. So a swing that has made the loop as weak as 25 neither grows nor dies. If it grows a little, the loop gets weaker than 25 and it dies back: the state holds itself ✓.

**Answer:** (a) wherever the angle turns back, as in Figures 3 and 4; (b) it begins to howl and goes on; (c) it passes through the howling band; (d) no, less strength is safe there

</details>

In 1934 three colleagues of Nyquist, Peterson, Kreer and Ware, built such an amplifier on purpose, with three tubes, and turned the knob. It did what the paper had foretold. The points at which the howling began and stopped agreed with the calculated ones "within one decibel". They also had your drawing problem, a curve that runs from very large to very small. They squeezed the scale outside of 1 and left it true inside, as you will see in the last figure of this lab.

## Part 6: Where the rule ends

A rule has conditions, and the paper is honest about them. Example 8 is there only to show a trap:

$$AJ(i\omega)=\frac{A(1+i\omega)}{1+2i\omega} \tag{59}$$

**13.** The curve is a circle from A, for ω = 0, to A/2, for ω = ∞. "We should expect from inspecting the diagram that the system would be stable for A < 1 and A > 2 and that it would be unstable for 1 ≤ A ≤ 2."

- (a) Find the root of 1 − w = 0. Does it agree with this expectation?
- (b) For A = 3 every wave comes back between 1.5 and 3 times as strong, and all of them nearly in step. Do you believe that this loop is quiet?
- (c) Nyquist finds the reason: AJ does not go to 0. In each real network there is a further tiny sluggishness. Put in the factor $$\dfrac{1}{1+\varepsilon z}$$ and take A = 3 and ε = 0.01. Find the roots.
- (d) Show that for each ε > 0, however small, the loop runs away for every A > 1. What happens to the speed of the runaway when ε gets smaller?
- (e) What does this say about the art of leaving things out?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 1 + 2z = A(1 + z) gives $$z=\dfrac{A-1}{2-A}$$. For A < 1 it is negative, for 1 < A < 2 positive, for A > 2 negative again. **It agrees.** For A = 3, z = −2.

(b) Hardly. With all waves coming back stronger and nearly in step, what should keep it quiet?

(c) (1 + 2z)(1 + εz) = A(1 + z), so 2εz² + (2 + ε − A)z + 1 − A = 0. With the numbers: 0.02z² − 0.99z − 2 = 0,

$$z=\frac{0.99\pm\sqrt{0.9801+0.16}}{0.04}$$

**z = −1.94 and z = +51.4.** The first is the old root, hardly changed. The second is new. It is far to the right, and the loop explodes.

(d) The product of the two roots is $$\dfrac{1-A}{2\varepsilon}$$. For A > 1 it is negative, so one root is positive, **always**. For A > 2 and small ε it is about $$\dfrac{A-2}{2\varepsilon}$$, here 50. **The smaller the neglected effect, the faster the explosion.** With ε = 0.001 it is already 501. In the limit ε = 0 the root has disappeared to infinity, and with it all warning. (For A between 1 and 2 nothing is hidden. There the positive root stays near the old one, (A − 1)/(2 − A).)

(e) *A small effect may be left out if it changes the answer only a little, and this has to be shown.* Here the tiny ε does not shift a root. It creates one. In the plane of w it cuts "a corridor", as the paper says, from the circle to 0, and through this corridor the point 1 comes inside.

{% include figure.html name="lab18-corridor" caption="Example 8 with A = 3. Without the tiny sluggishness the curve ends at 1.5 and the point 1 is outside. With it the curve goes on to 0, and the point 1 is inside." %}

**Check.** Sum of the roots in (c): 51.44 − 1.94 = 49.5 = 0.99/0.02 ✓. Product: −99.8, and −2/0.02 = −100 ✓ up to rounding.

**Answer:** (a) (A − 1)/(2 − A), it agrees; (b) one should not; (c) −1.94 and +51.4; (d) the product of the roots is negative for A > 1; the smaller ε, the faster; (e) leaving out is allowed only where it can be shown to shift and not to create

</details>

The other condition: J(iω) must be continuous, for all ω. But many loops *add up*. A ship's rudder changes the course not at once but bit by bit, a tap fills a tub. Such a part returns slow waves without limit, w has a nail at 0, and that is on Nyquist's road.

**14.** You have met one. Tam's boat of [lesson 18.1](/math/complex-analysis/differentiating-a-complex-function/) answers late, and the loop is $$w(z)=-c\,\dfrac{e^{-z}}{z}$$, with the delay as the unit of time.

- (a) Go round the nail with a tiny half circle on its right side (a dent, lesson 18.8). What is its picture in the plane of w?
- (b) Where does the curve w(iω) meet the positive axis for the first time, and with which size? So up to which c is the boat calm?
- (c) In lesson 18.7 you had counted zeros for the same boat, with a walk round a half disc. Compare the results, also for the next crossings.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Near 0, w is about −c/z. With $$z=\varepsilon e^{i\varphi}$$ and φ from −90 to 90 degrees that is $$-\tfrac{c}{\varepsilon}e^{-i\varphi}$$: huge, and it goes from straight down over the far *left* to straight up. **A huge half circle on the left side.** It closes the curve, and it stays far away from the point 1.

(b) $$w(i\omega)=-c\,\dfrac{e^{-i\omega}}{i\omega}=\dfrac{c}{\omega}\,i\,e^{-i\omega}$$. The arrow begins straight up and turns to the right as ω grows. It points along the positive axis when ω is a quarter turn, **ω = π/2**, and there its size is **2c/π**. It must stay below 1: **c < π/2 = 1.571.** The angle always falls, so the simple form holds.

(c) **The same number, 1.571.** Further crossings come a full turn later each, at ω = π/2 + 2π and π/2 + 4π, with the size c/ω. Each time one of them passes the point 1, one more pair of howling waves appears: at c = 7.85 and 14.1, as in lesson 18.7. There it took a walk with calculated values. Here it took one line, because we looked at w instead of at the whole function.

**Check.** At c = π/2 and z = iπ/2: $$z+ce^{-z}=\tfrac{\pi}{2}i+\tfrac{\pi}{2}(-i)=0$$ ✓.

**Answer:** (a) a huge half circle through the left side; (b) at ω = π/2 with 2c/π, so c < 1.571; (c) the same limit, and the next pairs at 7.85 and 14.1

</details>

## Part 7: A number with n! parts

Now to the canal lock. For Bente's three helpers and the three nights, the table A holds the chance that this person is free in that night:

| | Mon | Tue | Wed |
| --- | --- | --- | --- |
| Oona | 0.9 | 1 | 0.8 |
| Emil | 1 | 0.9 | 0.9 |
| Flo | 0.8 | 1 | 1 |

A plan gives each person one night. For each plan multiply the three chances, and add up over all plans. The result is the *permanent*. In Barvinok's first line:

$$\text{per}\,A=\sum_{\sigma\in S_n}\ \prod_{i=1}^{n}a_{i\sigma(i)}$$

It looks like the determinant of [lesson 12.8](/math/linear-algebra/determinants/), and it is even simpler: the same products, all with a plus.

**15.** Get to know it.

- (a) Calculate per A with the first row (the paper's (3.2.1)): each entry of the first row times the permanent of what is left when its row and its column are crossed out.
- (b) What does the number say? Is it a chance? How sure is it that the three nights can be filled at all?
- (c) For a determinant one makes zeros by adding one row to another, and is done quickly. Try this with $$\begin{pmatrix}1&1\\1&1\end{pmatrix}$$ and its permanent. What goes wrong?
- (d) A machine makes a thousand million products a second. How long does it need for the definition with n = 20, and how many products are there for n = 60? The best exact method, Ryser's, needs about n · 2ⁿ steps. How long is that for n = 20 and for n = 60?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 0.9 · (0.9 · 1 + 0.9 · 1) + 1 · (1 · 1 + 0.9 · 0.8) + 0.8 · (1 · 1 + 0.9 · 0.8) = 1.62 + 1.72 + 1.376 = **4.716**.

(b) It is the **average number of plans that work**, if all the entries are independent of each other. Each of the 6 plans works with the chance of its product, and averages may be added (lesson 14.4). It is no chance, as one sees from its size. And it does not say whether there is a plan at all. That is **certain** here: Oona on Tuesday, Emil on Monday and Flo on Wednesday are free for sure.

(c) per = 1 · 1 + 1 · 1 = 2. Add the first row to the second, and it is 1 · 2 + 1 · 2 = **4**. The permanent changes. With a determinant the additional part has two equal rows, and there the plus and the minus cancel. *All short ways to the determinant live on this cancelling, and the permanent has no minus.*

(d) 20! = 2.4 · 10¹⁸, which takes 2.4 · 10⁹ seconds, **77 years**. For n = 60 there are 60! = **8 · 10⁸¹** products, more than there are atoms in the visible universe. Ryser: for n = 20 it is 2.1 · 10⁷ steps, **a fiftieth of a second**. For n = 60 it is 6.9 · 10¹⁹ steps, about **2,200 years**. That is a gigantic gain, and still not enough.

**Check.** (a) All six products: 0.81 + 0.81 + 1 + 0.72 + 0.8 + 0.576 = 4.716 ✓. And with ones everywhere one gets 6 = 3!, so 4.716 is a little less, as it should be.

**Answer:** (a) 4.716; (b) the average number of plans that work, no chance; that there is a plan is certain; (c) it goes from 2 to 4, so rows must not be added; (d) 77 years and 8·10⁸¹ products; with Ryser a fiftieth of a second and 2,200 years

</details>

Why would anybody want the permanent of a table of *complex* numbers? The paper names a source, light. Send light particles through a net of mirrors. The number that decides how likely an outcome is, is the permanent of a table of complex numbers. The smallest case is a famous experiment.

**16.** A half-silvered mirror lets a light particle through or throws it back, each with a complex number of the size 1/√2. Two equal particles arrive at the same moment, one from each side. The number for "one leaves on each side" is the permanent of the paper's example

$$A=\begin{pmatrix}\tfrac{1+i}{2}&\tfrac{1-i}{2}\\[4pt]\tfrac{1-i}{2}&\tfrac{1+i}{2}\end{pmatrix}$$

{% include figure.html name="lab18-mirror" caption="Two ways to the same result: both particles go through, or both are thrown back. Their two numbers point in opposite directions." %}

- (a) Calculate per A. What does it say about the two particles? What would two marbles do?
- (b) How far is each entry from 1? What follows for the radius δ in "if all entries are within δ of 1, the permanent is not 0"?
- (c) Show that for tables with 2 rows no smaller distance leads to 0. *Hint:* all numbers within δ of 1 lie, seen from 0, between two directions. Which?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\bigl(\tfrac{1+i}{2}\bigr)^2+\bigl(\tfrac{1-i}{2}\bigr)^2=\tfrac{2i}{4}-\tfrac{2i}{4}=$$ **0**. The two ways cancel. *The particles never leave on different sides, always together.* Marbles would part in half of the cases. In 1987 Hong, Ou and Mandel saw it with light, and today it is used to test whether two light particles are really equal.

(b) $$\bigl\lvert\tfrac{1+i}{2}-1\bigr\rvert=\bigl\lvert\tfrac{-1+i}{2}\bigr\rvert=\tfrac{\sqrt2}{2}=0.707$$, and the same for the others. So **δ must be smaller than 0.707**. That is what the paper uses the example for.

(c) Seen from 0, the disc round 1 with the radius δ lies between the angles **±arcsin δ** (a tangent and a right angle). For per A = a₁₁a₂₂ + a₁₂a₂₁ to be 0, the two products must point in opposite directions, 180 degrees apart. Each product has an angle of at most 2 arcsin δ. So 4 arcsin δ ≥ 180°, that is arcsin δ ≥ 45° and **δ ≥ √2/2**. For two rows the example is the best one.

**Check.** The entries point to +45 and −45 degrees, exactly along the two tangents ✓.

**Answer:** (a) 0, they always leave together, marbles would part in half of the cases; (b) 0.707, so δ must be smaller; (c) between ±arcsin δ, and 4 arcsin δ must reach 180°

</details>

## Part 8: Walk from the easy table to yours

Here is the idea of the paper. There is one table whose permanent everybody knows: J, full of ones, with per J = n!. And A is not far from it. So walk from J to A in a straight line, J + z(A − J), with z = 0 at the start and z = 1 at the goal, and look at the logarithm on the way. That is the paper's (1.1.1):

$$f(z)=\ln\ \text{per}\,\bigl(J+z(A-J)\bigr)$$

"Hence our goal is to approximate f(1) and we do it by using the Taylor polynomial expansion of f at z = 0." So calculate some slopes at the start, and guess the goal from them. It is the oldest trick of Stage 11. Whether it works is a question about complex numbers, as you will see.

**17.** First the function without the logarithm, $$g(z)=\text{per}(J+z(A-J))$$. It is a polynomial. Write down the deviations from 1:

| | Mon | Tue | Wed |
| --- | --- | --- | --- |
| Oona | −0.1 | 0 | −0.2 |
| Emil | 0 | −0.1 | −0.1 |
| Flo | −0.2 | 0 | 0 |

Put k rooks on this board so that none threatens another, no two in the same row or column, and multiply the numbers below them. Let $$r_k$$ be the sum over all ways to do that.

- (a) Show that $$g(z)=n!+(n-1)!\,r_1z+(n-2)!\,r_2z^2+\cdots+r_nz^n$$.
- (b) Calculate $$r_1$$, $$r_2$$ and $$r_3$$, and with them g. Check g(1).
- (c) How many products are there in $$r_4$$ for n = 20? Compare with 20! = 2.4 · 10¹⁸.

{% include figure.html name="lab18-rooks" caption="Three of the ways: one rook, two rooks and three rooks that do not threaten each other. Each rook stands for a factor that deviates from 1." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Each plan is a product of n brackets (1 + z · deviation). Multiply out: from k of the brackets take z times the deviation, from the others take the 1. The k chosen cells are rooks that do not threaten each other. The other n − k rows may be filled in with the remaining columns in any order, always with ones, and there are (n − k)! ways for that. So each set of k rooks appears (n − k)! times.

(b) r₁ is the sum of all deviations: **−0.7**. For r₂ go through the pairs of the five cells that are not 0. Allowed are: Oona Mon with Emil Tue (0.01), Oona Mon with Emil Wed (0.01), Oona Wed with Emil Tue (0.02), Oona Wed with Flo Mon (0.04), Emil Tue with Flo Mon (0.02), Emil Wed with Flo Mon (0.02). Together **0.12**. For r₃ only Oona Wed, Emil Tue, Flo Mon is possible: **−0.004**. So

$$g(z)=6-1.4z+0.12z^2-0.004z^3$$

g(1) = 6 − 1.4 + 0.12 − 0.004 = **4.716** ✓.

(c) Choose 4 rows and 4 columns with an order: (20 · 19 · 18 · 17)², and divide by 4! because the order of the rooks does not matter. That is 116,280²/24 = **5.6 · 10⁸**. It is four thousand million times less than 20!. The paper counts the ordered ones, and gets the same thing with k! more: "$$n^{O(k)}$$". *With k fixed, the number of rows is only the base, and no longer the exponent.*

**Check.** For a table with all deviations equal to b the permanent is n!(1 + zb)ⁿ. There r₁ = n²b, so the second term is (n − 1)! n² b z = n! · nbz ✓.

**Answer:** (a) k rooks and (n − k)! ways for the rest; (b) −0.7, 0.12 and −0.004, g = 6 − 1.4z + 0.12z² − 0.004z³; (c) 5.6·10⁸

</details>

**18.** Now the slopes of f = ln g. From g′ = g f′ one gets, by taking more slopes, the paper's (2.1.2): g″ = g f″ + g′f′ and g‴ = g f‴ + 2g′f″ + g″f′.

- (a) Calculate f′, f″ and f‴ at z = 0 for Bente's table.
- (b) Give the values of per A that follow from the first, the first two and the first three terms of $$f(1)\approx f(0)+f'(0)+\tfrac12f''(0)+\tfrac16f'''(0)$$.
- (c) What does the first guess say in words? Bring in the average deviation of the nine entries.
- (d) Test the method with a table in which all entries are 1 + b. What does the list become?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) g(0) = 6, g′ = −1.4, g″ = 2 · 0.12 = 0.24, g‴ = 6 · (−0.004) = −0.024. One after the other:

- f′ = −1.4/6 = **−0.23333**
- f″ = (0.24 − 1.4 · 0.23333)/6 = **−0.01444**
- f‴ = (−0.024 − 2 · 1.4 · 0.01444 + 0.24 · 0.23333)/6 = **−0.00141**

(b) ln 6 = 1.791759.

| terms | f(1) | per A | wrong by |
| --- | --- | --- | --- |
| 1 | 1.558426 | **4.7513** | 0.035 |
| 2 | 1.551204 | **4.7171** | 0.0011 |
| 3 | 1.550969 | **4.71604** | 0.00004 |

(c) The first guess is $$3!\cdot e^{r_1/3}$$. The average deviation is −0.7/9 = −0.078, and r₁/3 is three times that. So: *take all plans, and let each of the three factors be as bad as the average one.* The further terms repair what this leaves out, namely that the bad entries stand in certain rows and columns.

(d) per A = n!(1 + b)ⁿ, so f(z) = ln n! + n ln(1 + bz), and the list is $$n\bigl(b-\tfrac{b^2}{2}+\tfrac{b^3}{3}-\cdots\bigr)$$, the list of the logarithm. It converges for $$\lvert b\rvert$$ < 1, because at bz = −1 the permanent is 0. *Here one sees for the first time where the danger sits.*

**Check.** With (d) and b = −0.0778, n = 3 one gets 6 · 0.9222³ = 4.706. Bente's table with the same average gives 4.716, nearly the same ✓.

**Answer:** (a) −0.23333, −0.01444, −0.00141; (b) 4.7513, 4.7171, 4.71604; (c) all plans, each factor with the average deviation; (d) n times the list of ln(1 + b)

</details>

## Part 9: The nearest zero

How good is the guess? By lesson 18.6 the list of ln g is written by its nearest nail, and the logarithm has its nails where **g is 0**. So for z = 1 to be inside, no zero of g may lie in the disc with the radius 1. The paper's Lemma 1.2 makes a number of it:

> Suppose that there exists a real β > 1 such that per (J + z(A − J)) ≠ 0 for all z ∈ ℂ satisfying $$\lvert z\rvert$$ ≤ β.

Then the first m terms give f(1) with an error of at most

$$\frac{n}{(m+1)\,\beta^m(\beta-1)}$$

**19.** Prove it and use it.

- (a) Write g as a product over its zeros, $$g(z)=g(0)\prod\bigl(1-\tfrac{z}{\alpha_i}\bigr)$$, and take the logarithm. Bound what is missing after m terms.
- (b) Show that Bente's g is $$0.004\,(10-z)(z^2-20z+150)$$. How far away is the nearest zero? Compare the bound with the true errors for m = 1, 2 and 3.
- (c) For a large table nobody knows the zeros. Find a safe β with the leash alone: up to which $$\lvert z\rvert$$ are the three other terms of g together smaller than 6?
- (d) Theorem 1.3 of the paper says: if all entries are within 0.195 of 1, the permanent is not 0. Does it help Bente?
- (e) The lemma bounds the error of f. The paper promises a *relative* error of per A. What is the connection?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$f(1)=\ln g(0)+\sum\ln\bigl(1-\tfrac1{\alpha_i}\bigr)$$, and each logarithm is the list $$-\sum\tfrac1k\alpha_i^{-k}$$. What is missing after m terms is, for one zero, at most

$$\begin{aligned} \sum_{k>m}\frac{1}{k\,\beta^k}&\leqq\frac{1}{m+1}\cdot\frac{\beta^{-(m+1)}}{1-1/\beta} \\[8pt] &=\frac{1}{(m+1)\beta^m(\beta-1)} \end{aligned}$$

The first step puts the smallest k below the line everywhere, the second is a geometric sum. There are at most n zeros, and this gives the factor n.

(b) (10 − z)(z² − 20z + 150) = 1,500 − 350z + 30z² − z³, and 0.004 times that is g ✓. The zeros are **10** and 10 ± 7.07i, with the distances 10 and 12.2. With β as close to 10 as one likes:

| m | bound | true error of f |
| --- | --- | --- |
| 1 | 0.017 | 0.0075 |
| 2 | 0.0011 | 0.00024 |
| 3 | 0.00008 | 0.00001 |

(c) The others are at most 1.4β + 0.12β² + 0.004β³. For β = 3.2 that is 4.48 + 1.23 + 0.13 = 5.84, **less than 6**. For 3.3 it is 6.07. So g has no zero within 3.2. With this β and m = 2 the bound is 0.044. *That is worse than with the true zeros, but it cost one line.*

(d) **No.** The entries 0.8 are 0.2 away from 1, and 0.2 > 0.195. The theorem says nothing about this table. It does not say that something goes wrong either. The table is good-natured, the theorem is only too careful. In Part 11 you will improve it, and then it helps.

(e) If f is wrong by η, per A is wrong by the factor $$e^{\eta}$$, that is by about η itself, seen as a share: $$e^{0.01}=1.01005$$. *An additive error of the logarithm is a relative error of the number.* That is why one takes the logarithm at all, besides turning products into sums: nobody wants to know a number of the size 60! up to ±0.01.

**Check.** The error 0.00024 of f at m = 2, times 4.716, is 0.0011. That is the last column in Problem 18 ✓.

**Answer:** (a) a geometric tail for each of at most n zeros; (b) 10 away; 0.017, 0.0011, 0.00008 against 0.0075, 0.00024, 0.00001; (c) β = 3.2; (d) no, 0.2 is too far from 1; (e) an error η of f is a factor $$e^{\eta}$$ of per A

</details>

**20.** Now a table that looks harmless. Each person is free in exactly one night, and everybody in a different one. The table has ones on the diagonal and zeros elsewhere. There is exactly one plan, so per = 1 and f(1) = 0. Let the method find this out.

- (a) For n = 2, g(z) = 2 − 2z + z². Where are the zeros? Show that the k-th term of the list is $$-\tfrac{2}{k}\,2^{-k/2}\cos(45^\circ k)$$, and add up eight terms.
- (b) For n = 4 put u = 1 − z. Show that g = 1 + 6u² + 8u³ + 9u⁴. *Hint:* sort the 24 orders of four things by how many stay in their place.
- (c) A machine finds the zeros 0.893 ± 0.368i and 1.552 ± 0.672i. What follows for the list at z = 1?
- (d) After 8 terms the machine has f(1) ≈ 0.011. "Nearly 0, wonderful", says somebody. What do you say?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The zeros are **1 ± i**, at the distance √2. So the list converges at z = 1. The term with zᵏ is $$-\tfrac1k\bigl((1+i)^{-k}+(1-i)^{-k}\bigr)$$. The two numbers are mirror images with the size $$2^{-k/2}$$ and the angles ∓45°·k, which gives the formula. The terms are −1, 0, 1/6, 1/8, 1/20, 0, −1/56, −1/64. Their sum is −0.6918, and with ln 2 = 0.6931 it makes **f(1) ≈ 0.0013**. So per ≈ 1.0013 ✓.

(b) The table on the way has ones on the diagonal and u elsewhere. An order in which j things stay in place gives $$u^{4-j}$$. All four stay: 1. Exactly three is impossible. Exactly two: choose them, 6 ways, and swap the others, **6u²**. Exactly one: 4 ways to choose it, and three things without a fixed place in 2 ways, **8u³**. None: 24 − 1 − 6 − 8 = **9u⁴**.

(c) The distance of the first pair is √(0.797 + 0.135) = **0.966, less than 1**. So z = 1 lies *outside* the disc in which the list converges. *The list has no sum there, although the function is perfectly well-behaved at 1.* The far away zero, off the road, has spoiled it.

(d) That it is luck. The sums go up and down: after 3 terms −1.16, after 8 terms 0.01, after 10 terms 0.50, after 100 terms −1.70, after 300 terms 595. They pass by 0 again and again. **A value that fits is no proof of convergence. The zeros are.**

{% include figure.html name="lab18-zeros" caption="The zeros of g for the tables with ones on the diagonal, for n = 2, 3 and 4. The larger the table, the nearer the first pair comes to the goal at 1. For n = 4 it lies inside the circle." %}

**Check.** (b) at z = 0, u = 1: 1 + 6 + 8 + 9 = 24 = 4! ✓. At z = 1, u = 0: g = 1 ✓.

**Answer:** (a) 1 ± i, the sum gives 0.0013; (b) 6 orders with two fixed, 8 with one, 9 with none; (c) a zero at the distance 0.966, so the list diverges at 1; (d) a coincidence, later the sums run away

</details>

**21.** What does the theorem promise in practice? For entries within 0.19 of 1 the paper takes β = 195/190 = 1.026. In general, if all entries are within d of 1, one may take β = δ/d. We want an error of 0.01.

- (a) n = 20 and β = 195/190. Show that m = 225 is needed. What is odd about that?
- (b) Now let all entries be within 0.05. Which m is enough, for n = 20 and for n = 40?
- (c) In 2017 Barvinok proved the theorem with δ = 0.5 instead of 0.195. Do (b) again. Compare the number of products with those of Ryser's exact method, n · 2ⁿ.
- (d) The paper sums up: "$$n^{O(\ln n-\ln\varepsilon)}$$ time". Where does the ln n in the exponent come from? Is it a fast method?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$1.0263^{225}=345$$, so the bound is 20/(226 · 345 · 0.0263) = 0.0097, just below 0.01. But g has only the degree **20**. After 20 slopes one knows the polynomial completely, and with it g(1), exactly. *Here the recipe is dearer than the exact answer.* Only from about n = 320 on is m smaller than n at all, and Ryser's method, n · 2ⁿ, is beaten only from about n = 8,000 on, where both numbers of steps have some 2,400 digits. The theorem is no recipe for a table of this size. It is a statement about what happens when n grows.

(b) β = 0.195/0.05 = 3.9. For n = 20: 20/(5 · 3.9⁴ · 2.9) = 0.006, so **m = 4**. For n = 40 it is **m = 5**.

(c) β = 10. For n = 20: 20/(3 · 100 · 9) = 0.0074, so **m = 2**. For n = 40, **m = 3**.

| n | δ = 0.195 | δ = 0.5 | Ryser |
| --- | --- | --- | --- |
| 20 | 6 · 10⁸ | 7 · 10⁴ | 2 · 10⁷ |
| 40 | 5 · 10¹³ | 6 · 10⁸ | 4 · 10¹³ |

With the old δ the method loses against the exact one, or draws. With the new one it wins by a factor of 300, then of 75,000. *A better constant in a theorem can be the difference between a curiosity and a tool.*

(d) β must beat the factor n in the bound: βᵐ > n/ε, roughly, so m is about (ln n − ln ε)/ln β. And there are about $$n^{2m}$$ products. So the exponent grows, but only like a logarithm. For large n such a method takes longer than one that needs n², n³ or any other fixed power, and far less time than one that needs 2ⁿ. For n = 1,000 and β = 10, as in (c), m = 4 is enough. That is 4 · 10²² products against 10³⁰⁴ steps.

**Check.** (c) for n = 20 and m = 2: (20 · 19)²/2 = 72,200 ✓. For n = 40 and m = 3: (40 · 39 · 38)²/6 = 5.9 · 10⁸ ✓.

**Answer:** (a) the polynomial has only the degree 20, so 225 slopes are absurd; (b) 4 and 5; (c) 2 and 3, and then it beats the exact method by far; (d) the powers of β have to beat n; between a power and an exponential

</details>

## Part 10: Arrows in a narrow fan

All now hangs on Theorem 1.3. It must be shown for *all* tables at once, with any number of rows, that the permanent is not 0. The idea is beautiful, and it is pure geometry. **A sum of arrows can be 0 only if they point in very different directions.** So show that all the arrows in the first-row formula lie in a narrow fan.

**22.** The paper's Lemma 3.1: if the angle between any two of the arrows $$u_1,\dots,u_n$$ is at most α < 90°, the sum u is at least √cos α times as long as all the lengths together.

- (a) Prove it. *Hint:* multiply out $$\lvert u\rvert^2$$ as a double sum of scalar products.
- (b) Two arrows of the length 1 with 60 degrees between them: what does the lemma promise, and how long is the sum?

The first-row formula adds arrows of the form $$z_{1j}\,\text{per}\,Z_j$$ with j from 1 to n. The tables $$Z_j$$ that are left over differ from each other only in one column. Suppose that two such permanents differ in their direction by at most θ. Each entry adds at most arcsin δ to one side or the other. So the fan has at most the angle θ + 2 arcsin δ. From this the paper derives that, one size larger, the directions differ by at most

$$\frac{2\delta}{(1-\delta)\sqrt{\cos(\theta+2\arcsin\delta)}}$$

Here is a way to see it. Let S be the sum of the lengths of all $$\text{per}\,Z_j$$. Change one first row into another in a straight line, in the time from 0 to 1. Each entry moves by at most 2δ, so the permanent moves with a speed of at most 2δS. On the way each entry stays within δ of 1, so its size is at least 1 − δ, and by the lemma the permanent has at least the size (1 − δ)S√cos(…). Speed over size is the size of the slope of the logarithm, and the angle is a part of the logarithm. So the angle changes by at most the quotient, and S cancels.

- (c) The proof goes from n to n + 1, again and again. Which condition on θ makes it possible to go on for ever?
- (d) Start with θ = 0 and put the result back in, again and again, for δ = 0.1 and for δ = 0.3. What happens? (Angles in radians.)
- (e) What is so special about 0.195?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\lvert u\rvert^2=\sum_{i,j}u_i\cdot u_j$$. Each product is $$\lvert u_i\rvert \lvert u_j\rvert$$ times the cosine of an angle of at most α, so at least $$\lvert u_i\rvert \lvert u_j\rvert$$ cos α. Sum over all pairs: $$\lvert u\rvert^2$$ ≥ cos α (∑$$\lvert u_i\rvert$$)². Now take the root.

(b) It promises 2 · √½ = **1.41**. The sum is a diagonal of a rhombus, 2 cos 30° = **1.73**. So the lemma is right and gives something away.

(c) **The new angle must not be larger than the old one.** If θ goes in and at most θ comes out, the same step can be done for ever. So one looks for a θ with the paper's (3.4.1):

$$\theta=\frac{2\delta}{(1-\delta)\sqrt{\cos(\theta+2\arcsin\delta)}}$$

That is a fixed point, as in [lesson 9.16](/math/differential-calculus/newtons-method/) and before.

(d) δ = 0.1: 0.2245, 0.2328, 0.2333, 0.2333. It **settles**. δ = 0.3: 0.947, then 7.03, and the third step is senseless, because an angle of 7 radians is more than a full turn. It **bursts**. The fan opens a little more with each size, until it reaches round.

(e) It is the last one that settles. For δ = 0.195 the steps creep up to θ = 0.7611, for δ = 0.2 they burst after some ten steps. The exact border is 0.1954.

{% include figure.html name="lab18-threshold" caption="Which angle goes in, and which comes out. For δ = 0.15 the curve cuts the straight line in = out, for 0.195 it just touches it, for 0.25 it stays above." %}

**Check.** At θ = 0.7611 and δ = 0.195: θ + 2 arcsin δ = 1.1536, its cosine is 0.4052, the root 0.6365, and 0.39/(0.805 · 0.6365) = 0.7611 ✓.

**Answer:** (a) each scalar product is at least cos α times the lengths; (b) it promises 1.41, the sum is 1.73; (c) θ must come out no larger than it went in; (d) 0.2333, and it bursts; (e) it is just below the largest δ for which there is a fixed point, 0.1954

</details>

## Part 11: Improve the theorem, answer the question

A lemma that gives something away is an invitation. You have seen in Problem 22 where.

**23.** The arrows are complex numbers. So they lie in a plane, and there one can do better.

- (a) All arrows lie between two outer ones, with the angle α between them. Look at the shadows on the line in the middle. Show that the sum is at least **cos(α/2)** times as long as all lengths together. Compare with √cos α for α = 60° and for α = 90°.
- (b) If only the angle between any *two* arrows is known to be at most α, why must α be less than 120°?
- (c) Put cos(θ/2 + arcsin δ) in the place of the root in (3.4.1). Check that δ = 0.27 has the fixed point θ = 1.0724. (The new border is 0.2796.)
- (d) In 2017 Barvinok replaced the next step too. Compare the sum $$v=\sum\alpha_ju_j$$ with $$u=\sum u_j$$, where all $$\alpha_j$$ are within δ of 1. Show that the angle between v and u is at most $$\arcsin\dfrac{\delta}{\cos(\theta/2)}$$.
- (e) So changing the first row changes the direction of the permanent by at most $$2\arcsin\dfrac{\delta}{\cos(\theta/2)}$$. Show that with **δ = ½** a fan of 90° comes back as a fan of 90°. What have you proved?

{% include figure.html name="lab18-fan" caption="Arrows in a fan with the angle α. The shadow of each on the middle line is at least cos(α/2) times as long as the arrow, and shadows on one line cannot cancel." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Each arrow makes an angle of at most α/2 with the middle line, so its shadow is at least $$\lvert u_j\rvert$$ cos(α/2) long. All shadows point the same way, and they add up without any loss. The sum is at least as long as its shadow. For 60°: 0.866 instead of 0.707, and that is exactly the 1.73 of Problem 22. For 90°: **0.707 instead of 0**. *The old lemma dies at 90 degrees, the new one does not.* In general cos²(α/2) = (1 + cos α)/2, and this is never smaller than cos α.

(b) Three arrows of equal length with 120 degrees between any two have the sum **0**. They do not lie in a fan of 120 degrees, they lie all round. Below 120° this cannot happen.

(c) θ/2 + arcsin δ = 0.5362 + 0.2734 = 0.8096, the cosine is 0.6898, and 0.54/(0.73 · 0.6898) = **1.0724** ✓. *One better line of geometry, and the radius grows from 0.195 to 0.279.*

(d) v − u = ∑(αⱼ − 1)uⱼ, so $$\lvert v-u\rvert$$ ≤ δ∑$$\lvert u_j\rvert$$ ≤ δ$$\lvert u\rvert$$/cos(θ/2). That is the leash. A dog on a leash that is shorter than the way to 0 cannot run round 0, and seen from 0 it is at most the angle whose sine is leash/distance away from the owner, $$\lvert v-u\rvert$$/$$\lvert u\rvert$$.

(e) θ/2 = 45°, and $$\dfrac{0.5}{\cos45^\circ}=0.7071$$. Its arcsine is 45°, and twice that is **90°** ✓. The fan reproduces itself, for every number of rows. So: *if all entries of a table are within ½ of 1, its permanent is not 0.* That is Theorem 1.3 of the paper of 2017, and you have just proved it. For Bente this gives β = 0.5/0.2 = 2.5, and the theorem reaches this table at last.

**Check.** (d) for n = 1: u is a single arrow, θ = 0, and the angle is arcsin δ. That is the tangent to the disc round 1, as in Problem 16 ✓.

**Answer:** (a) shadows on the middle line; 0.866 against 0.707 and 0.707 against 0; (b) three arrows at 120° cancel; (c) 1.0724 comes back ✓; (d) the leash δ$$\lvert u\rvert$$/cos(θ/2), seen from 0; (e) 2 arcsin 0.7071 = 90°, so entries within ½ of 1 never give 0

</details>

In 2014 the paper ends its introduction with a question. "What is also not clear is whether the constant δ can improve as the size of the matrix grows":

> (1.4) Question. Is it true that for any 0 < ε < 1 there is a positive integer N(ε) such that if Z = $$(z_{ij})$$ is a complex n × n matrix with n > N(ε) and $$\lvert z_{ij}-1\rvert\leq1-\varepsilon$$ for all i, j then per Z ≠ 0?

In plain words: with large tables, is a much larger disc free of zeros, nearly up to the radius 1?

**24.** You can answer it, with the mirror of Problem 16 and with counting.

- (a) Let $$a=\tfrac{1+i}{2}$$ and $$b=\tfrac{1-i}{2}$$. Build a table with 2m rows from four square blocks: a everywhere in the upper left and the lower right block, b in the two others. In a plan, let k of the first m rows take a column on the left. Show that all plans with this k together give $$\binom mk^2(m!)^2\,a^{2k}\,b^{2(m-k)}$$.
- (b) Calculate a² and b². Show that for *odd* m the permanent is 0.
- (c) So what is the answer to (1.4)?
- (d) And is 0.707 at least the border for all sizes? Look at three rows. Let $$p=0.6+\sqrt{0.29}\,i$$ and r = 0.3:

$$\begin{pmatrix}p&\bar p&r\\ \bar p&r&p\\ r&p&\bar p\end{pmatrix}$$

Calculate its permanent, and the largest distance of an entry from 1.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) k of the upper rows go left, m − k go right. Then on the left m − k columns are still free, and they must be taken by lower rows. So of the lower rows m − k go left and k go right. The factors are aᵏ and $$b^{m-k}$$ from above and the same from below. Now count: which upper rows go left, $$\binom mk$$, which lower ones go right, $$\binom mk$$, which columns on the left belong to the upper rows, $$\binom mk$$, which on the right to the lower ones, $$\binom mk$$. And each of the four groups can be ordered, k!, (m − k)!, (m − k)!, k!. Since $$\binom mk\,k!\,(m-k)!=m!$$, two of the four binomials turn into (m!)², and two remain.

(b) a² = i/2 and b² = −i/2. So

$$\text{per}=(m!)^2\Bigl(\frac i2\Bigr)^m\sum_{k=0}^{m}\binom mk^2(-1)^{m-k}$$

For odd m the terms k and m − k have the same size and opposite signs, because one of k and m − k is even and the other odd. They cancel in pairs: **0**. For m = 3: −1 + 9 − 9 + 1.

(c) **No.** There are tables with 2, 6, 10, 14, … rows, as many as one likes, whose entries are all within 0.7071 of 1 and whose permanent is 0. Take ε = 0.29. Then 1 − ε = 0.71 allows them, and no N(ε) can exist. *The disc does not grow with the size.*

(d) Six products: three times $$p\,\bar p\,r$$, and $$p^3$$, $$\bar p^3$$ and r³. With $$\lvert p\rvert^2$$ = 0.36 + 0.29 = 0.65 and $$p^3+\bar p^3$$ = 2(0.6³ − 3 · 0.6 · 0.29) = −0.612:

3 · 0.65 · 0.3 − 0.612 + 0.027 = 0.585 − 0.612 + 0.027 = **0**

The distances are $$\lvert r-1\rvert$$ = **0.7** and $$\lvert p-1\rvert$$ = √(0.16 + 0.29) = 0.671. So already a table with three rows gets below 0.707. *The paper's "simple example" is not the last word.*

**Check.** (a) and (b) with m = 1: 1 · (i/2)(−1 + 1) = 0, the mirror itself ✓. (a) with a = b = 1: $$(m!)^2\sum\binom mk^2=(m!)^2\binom{2m}{m}=(2m)!$$, all plans ✓.

**Answer:** (a) four choices and four orders; (b) i/2 and −i/2, and the terms cancel in pairs; (c) no, there are zeros at the distance 0.7071 for 6, 10, 14, … rows; (d) the permanent is 0 and the largest distance 0.7

</details>

The answer to (1.4) is no secret. Boris Bukh noticed the tables made of blocks, and the paper of 2017 mentions them in one sentence. The table in (d) was found while this page was written, by letting a computer look for a zero with entries as near to 1 as possible. It got down to about 0.68 with three rows. What is true between ½, where Problem 23 ends, and 0.68? The paper of 2017 says that this is not known, and we have found no later answer. *That is what the edge of mathematics looks like from close by: no wall of formulas, only a plain question about a number between 0.5 and 0.68.*

## Part 12: Nyquist walks round Barvinok's ring

**25.** Bring the two papers together. Barvinok must know whether g has a zero in a disc. Nyquist knows how to find out without looking for it.

- (a) Take the table with four ones on the diagonal, $$g(z)=24-72z+84z^2-44z^3+9z^4$$, and walk once round the ring $$\lvert z\rvert$$ = 1. Calculate g at 0, 90 and 180 degrees. At 30, 60, 120 and 150 degrees a machine finds −0.85 + 0.54i, −14.5 + 2.6i, −30.5 − 127.3i and 123.9 − 160.5i. How often does the arrow g turn on the whole ring?
- (b) What does the number say, and does it agree with Problem 20?
- (c) Do the same for Bente's table and the ring $$\lvert z\rvert$$ = 3.2, without calculating a single value.
- (d) So there are two ways to be sure that a region is free of zeros. Which of the two papers uses which? What is the good of each?
- (e) What would be a "Theorem 1.3 for loops", one that is true for all rooms at once? You have already used it.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At 0°: 24 − 72 + 84 − 44 + 9 = **1**, to the right. At 90°, z = i: 24 − 84 + 9 + (−72 + 44)i = **−51 − 28i**. At 180°, z = −1: **233**, to the right again. In between the arrow points up and left (30°), left (60°), left and down (90°), down (120°), down and right (150°) and right. That is **one turn to the left**. The lower half of the ring is the mirror image and brings another one: **two turns**.

{% include figure.html name="lab18-walk" caption="The way of g while z goes once round the ring with the radius 1, with a scale that is true up to 1 and squeezed beyond. It goes round 0 twice, and it is very near to it at the beginning." %}

(b) **Two zeros inside**, and that is the pair 0.893 ± 0.368i with the distance 0.966. It agrees. The disc is not free, and the list has no sum at 1.

(c) At $$\lvert z\rvert$$ = 3.2 all other terms together are at most 5.84, less than 6 (Problem 19). So g is on a leash that does not reach to 0: **no turn**, no zero.

(d) Nyquist *counts turns*. That gives the exact truth about one loop, also about a strange one like that of Problem 11, but one needs its whole curve. Barvinok uses *the fan and the leash*: estimates that show for a whole crowd of tables at once that nothing can reach 0. It costs nothing for the single table. But it says only "safe" or "don't know", as with Bente's 0.2. *Counting is for the one machine in front of you. A leash is for all machines that you will never see.*

(e) **"If no wave comes back stronger than it left, $$\lvert AJ\rvert$$ < 1 for all ω, the loop is stable."** Then w is on a leash round 0 that does not reach to 1. It is the obvious guess from the beginning of this lab. It is a true theorem, and only its reverse is false. In the hall of Problem 9 it was the right advice, because Bente knows the sizes and does not know the angles.

**Check.** (a) With the ring $$\lvert z\rvert$$ = 0.9 instead there is no turn, and with 1.7 there are four, because then the second pair at the distance 1.69 is inside too ✓.

**Answer:** (a) 1, −51 − 28i, 233, and two turns; (b) two zeros inside, as in Problem 20; (c) none, the leash is too short; (d) Nyquist counts turns for one loop, Barvinok bounds a whole crowd; (e) if $$\lvert AJ\rvert$$ < 1 for all ω the loop is stable

</details>

## What became of the two papers

Nyquist was not the first. At Siemens in Germany Felix Strecker had found the same rule in 1930. And in 1877 Edward Routh, writing about the motion of rigid bodies, had found a way to decide by calculation whether an equation has roots on the wrong side. The three colleagues who built the amplifier of 1934 say so themselves and put both side by side. But Routh needs the equation. Nyquist needs only a curve that can be measured, and so his rule went to all places where the equation is not known: autopilots, power grids, the drive that holds a reading head over its track. Whoever builds a loop today still draws this curve or a relative of it, and speaks of how far it stays away from the point. (Most books turn it round and look at −1, because they write the reversal separately.)

Barvinok's idea of 2014 turned out to be a method. In 2017 there was the radius ½, and a trick for tables that are far from J: do not walk from 0 to 1 in a straight line, put a new variable into z so that the zeros move out of the way. You know this trick from lesson 18.6. In the same year Viresh Patel and Guus Regts showed that for networks in which no point has too many neighbours, the $$n^{O(\ln n)}$$ becomes a true power of n. In 2019 Barvinok gave lectures in which one of the homework problems was to find better regions without zeros. Pavel Etingof handed in the solution as a paper: the disc of Problem 23 may be stretched to one side, into the shape of an ice cream cone. And so it goes on. Each time the hard part is the same: find a region without zeros. Physicists know that part. In 1952 Yang and Lee had shown that a gas turns liquid where complex zeros close in on the real line. *Where nature changes its behaviour, the list of the mathematicians breaks down, and for the same reason.*

## What to take from this lab

- **You need not know where the zeros are. You need to know where they are not.** Both papers live on this sentence.
- **Look at the edge.** Howling or not, list or no list: it can be decided on a curve, by counting turns or with a leash.
- **A steady state that exists is not a state that is reached.** The formula 1/(1 − 2) = −1 is right, and no loop ever gets there from silence.
- **A rule of experience is a statement about the machines one has built.** "In step and stronger means a howl" was true for all of them, and false.
- **Something that is safe only while it is strong needs a guard.** Ask what your loop does when it gets weaker, when it warms up, when it is knocked.
- **A small effect may create a root.** Show that leaving it out only shifts things, or put it back in.
- **A lemma that gives something away is an invitation.** One better line of geometry turned 0.195 into 0.279, and one more into ½.
- **Read what a theorem promises.** Here it was about growing n, and for 20 rows its recipe was absurd. A better constant made it useful.
- **Test formulas with the paper's own examples.** That found a lost dash and a lost sign in ten minutes.

## Read the original

Nyquist: pages 126 to 128 are a masterpiece of clearing the ground, and they need no mathematics. Then read pages 132 to 137, and put the missing dash and the minus into (38) and (39) with a pencil. Skip the subtle points about Riemann surfaces on page 135 at first. They are there because Nyquist changes from z to w under the integral, and your counting of turns does without them. In the examples draw every curve yourself, he asks you to. Appendix I holds a second proof that is easier than the first: turn up A slowly and watch the curve sweep over the point.

Barvinok: the first three pages tell everything, and after this lab you can read them like a newspaper. Section 3 is one page and a half. Read it with your fan in hand and mark each place where √cos stands. Then fetch "Approximating Permanents and Hafnians" (Discrete Analysis, 2017) and read its section 4.1. It is half a page long and does what you did in Problem 23. Seldom can one watch a proof get shorter and stronger at the same time.

## In code

Optional. Nothing later depends on it.

The first part of the program walks along the imaginary axis and counts the turns of the arrow from 1 to w, for the loop of Problem 11. The second part calculates the list of Part 8, for Bente's table and for the table with four ones, and prints how the sums behave.

```python
import cmath
import math


def turns(w, top=1e5, steps=100000):
    """Turns of the arrow from 1 to w on the way down the imaginary axis."""
    span, total, old = math.asinh(top), 0.0, None
    for i in range(steps + 1):
        y = math.sinh(span * (1 - 2 * i / steps))
        new = w(1j * y) - 1
        if old is not None:
            total += cmath.phase(new / old)
        old = new
    return total / (2 * math.pi)


def loop(strength):
    return lambda z: -strength * (1 + z / 10) ** 2 / (1 + z) ** 3


def rooks(table):
    """Sums over all ways to put k = 0, 1, ..., n rooks on the deviations."""
    n = len(table)
    ways = {0: 1.0}                       # columns in use -> sum of products
    for row in table:
        after = dict(ways)
        for used, value in ways.items():
            for j, entry in enumerate(row):
                if not used >> j & 1:
                    key = used | 1 << j
                    after[key] = after.get(key, 0.0) + value * (entry - 1)
        ways = after
    result = [0.0] * (n + 1)
    for used, value in ways.items():
        result[bin(used).count("1")] += value
    return result


def permanent(table):
    n = len(table)
    return sum(math.factorial(n - k) * r for k, r in enumerate(rooks(table)))


def sums(table, terms):
    """ln per J and the first terms of the list of ln per(J + z(A - J))."""
    n = len(table)
    g = [r * math.factorial(n - k) / math.factorial(n)
         for k, r in enumerate(rooks(table))] + [0.0] * terms
    f, out = [0.0], [math.log(math.factorial(n))]
    for k in range(1, terms + 1):
        rest = sum(j * f[j] * g[k - j] for j in range(1, k)) / k
        f.append(g[k] - rest)
        out.append(out[-1] + f[k])
    return out


if __name__ == "__main__":
    print("strength   turns")
    for strength in (10, 24, 26, 100, 159, 161, 200):
        print(f"{strength:8d}   {abs(turns(loop(strength))):5.2f}")
    bente = [[0.9, 1, 0.8], [1, 0.9, 0.9], [0.8, 1, 1]]
    ones = [[float(i == j) for j in range(4)] for i in range(4)]
    left, right = sums(bente, 300), sums(ones, 300)
    print()
    print("terms    Bente's table     four ones")
    for m in (0, 1, 2, 3, 5, 8, 10, 100, 300):
        print(f"{m:5d}   {left[m]:14.8f}   {right[m]:11.3f}")
    exact = math.log(permanent(bente))
    print(f"exact   {exact:14.8f}   {math.log(permanent(ones)):11.3f}")
```

It prints:

```text
strength   turns
      10    0.00
      24    0.00
      26    2.00
     100    2.00
     159    2.00
     161    0.00
     200    0.00

terms    Bente's table     four ones
    0       1.79175947         3.178
    1       1.55842614         0.178
    2       1.55120391        -0.822
    3       1.55096935        -1.155
    5       1.55096108        -0.964
    8       1.55096098         0.011
   10       1.55096098         0.501
  100       1.55096098        -1.698
  300       1.55096098       595.209
exact       1.55096098         0.000
```

The loop howls between 25 and 160 and nowhere else. In the second half the left column has all its digits after eight terms. The right one comes near to 0 at the eighth term, and is off by 595 at the three hundredth.

**Your turn.** Fill tables of 8 rows with random numbers between 0.6 and 1, and compare the first four sums with the exact permanent. How large is the relative error on average, and how much does each further term bring? Then try random numbers between 0 and 1. Do the sums still help?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
import random


def test(low, high, rows=8, tables=300):
    dice = random.Random(3)
    wrong = [0.0] * 5
    for _ in range(tables):
        table = [[dice.uniform(low, high) for _ in range(rows)]
                 for _ in range(rows)]
        exact = permanent(table)
        for m, value in enumerate(sums(table, 4)):
            wrong[m] += abs(math.exp(value) / exact - 1) / tables
    return wrong


print("numbers      no term    1 term   2 terms   3 terms   4 terms")
for low in (0.6, 0.0):
    row = "".join(f"{100 * x:9.3g}%" for x in test(low, 1.0))
    print(f"{low:.1f} to 1.0 {row}")
```

It prints:

```text
numbers      no term    1 term   2 terms   3 terms   4 terms
0.6 to 1.0       505%     21.5%     2.91%    0.488%   0.0906%
0.0 to 1.0  3.63e+04%      487%      100%     36.5%     16.5%
```

From 0.6 to 1 each further term makes the error about six times smaller, and four terms are enough for a tenth of a per cent. But do not think that work was saved at this size. By Problem 17 the first four slopes contain 64 + 1,568 + 18,816 + 117,600 = 138,048 products, and the definition only 8! = 40,320. The number of terms is small, the number of steps is not. The gain comes with more rows, as in Problem 21. From 0 to 1 the mean of the entries is ½, far from the easy table J. The first terms are off by a factor of many, and later ones help only slowly. No theorem promises anything there. (One would do better to start from a table full of ½, because a common factor may be taken out of each row.)

</details>
