---
title: "Paper Lab 7: A Wave Becomes a Number. Steinmetz 1893 and Su 2021"
description: "In 1893 Charles Steinmetz told the engineers in Chicago that an alternating current is one complex number, and time was gone from their calculations. In 2021 Jianlin Su and co-authors gave every word of a sentence its place by a turn, and the place itself was gone from their dot products. You rebuild Steinmetz's examples line by line, find the two places where his numbers slipped and what they do to his conclusions, find the regularity that he saw and did not write down, and audit the derivation, the figure and the tables of the second paper."
kind: practice
level: Intermediate
time: 6 h
math: true
prereqs:
  - /math/complex-numbers/mixed-practice/
next:
  - /math/limits-and-continuity/two-questions-algebra-cannot-answer/
---

This lab reads two papers that are 128 years apart and make the same move.

In both, something turns. In the first it is the current in a wire, which swings to and fro many times a second. In the second it is a pair of numbers inside a language model, which is turned a little further for every word of a sentence. In both, the authors write what turns as one complex number, and then "later" or "further along" becomes a multiplication. After that step the thing that everybody had to carry along, the time in one paper and the place in the other, drops out of the calculation.

Every tool is from this stage: the mirror image and division from [lesson 7.2](/math/complex-numbers/arithmetic-with-complex-numbers/), size and angle from [lesson 7.4](/math/complex-numbers/multiplying-is-turning-and-stretching/), $$e^{i\theta}$$ and complex rates from [lesson 7.5](/math/complex-numbers/eulers-formula/), the roots of 1 from [lesson 7.6](/math/complex-numbers/powers-and-roots/), and the turning arrows and complex ohms of [lesson 7.9](/math/complex-numbers/rotating-arrows/).

The first paper is Parts 1 to 6 and makes two sittings. The second is Parts 7 to 11.

## The papers

- Charles Proteus Steinmetz, "Complex Quantities and Their Use in Electrical Engineering", Proceedings of the International Electrical Congress held in the City of Chicago, August 21st to 25th, 1893, American Institute of Electrical Engineers, 1894, pages 33 to 75.
- Jianlin Su, Yu Lu, Shengfeng Pan, Ahmed Murtadha, Bo Wen and Yunfeng Liu, "RoFormer: Enhanced Transformer with Rotary Position Embedding", arXiv 2104.09864, first version 2021. The copy read here is version 5, of November 2023.

A sentence in quotation marks, or a quoted block, is the author's own. Everything else is this page's wording, and the figures are drawn for this page. Where a number is not from the papers, the page says so.

Steinmetz's words need a small dictionary.

- **E. M. F.**, electromotive force, is the voltage. **Intensity** is the size of a wave, and he means the effective value of lesson 7.9, the amplitude divided by $$\sqrt2$$.
- He writes **C** for a current, **E** for a voltage, and j for the number i. This page writes i.
- He writes the letter I for the **impedance**, which is what lesson 7.9 calls the complex ohms of a part. A capital I beside an i is asking for trouble, so this page writes Z.
- **Inductance** is his short word for the ohms of a coil, $$s = 2\pi N L$$, where N is the frequency. Today it is called reactance. **Capacity inductance** is his word for the ohms of a condenser, $$k = \tfrac{1}{2\pi N K}$$. A **condenser** is a capacitor.
- The **leads** are the two long wires from the generator to the consumer. A condenser is **shunted** to the consumer if it hangs beside it, on the same two wires.

In the second paper, a **token** is a word or a piece of a word, and the **position** is its place in the text. A model of this kind makes two lists of numbers from every token, a **query** q and a **key** k. How much token m listens to token n is decided by the dot product of the query of m with the key of n. The bigger it is, the more it listens. You need no more than that.

## The question

Before 1893 an engineer who wanted the current in a network wrote a sine for every branch, with a time in it, and then fought with angle sums or with drawings. Direct current was easy. It needed Ohm's law and school algebra. Can alternating current be made as easy, and what new things does one see when it is?

The question of 2021 is about words. A language model compares each word with all others by dot products, and a dot product does not know where the words stand. Paper Lab 6 looked at the first answer: add a row of clocks to each word. Su and co-authors ask for something stricter. The comparison of two words should depend on how far apart they are, and not on where the pair stands in the text. Which ways of marking a place can do that?

## Part 1: The time goes out

Steinmetz opens with a promise:

> In the following, I shall outline a method of calculating alternate current phenomena, which, I believe, differs from former methods essentially in so far, as it allows us to represent the alternate current, the sine-function of time, by a *constant* numerical quantity, and thereby eliminates the independent variable "time" altogether from the calculation of alternate current phenomena.

He starts with a drawing, and it is not the one of lesson 7.9. There an arrow turned and its shadow was the current. Steinmetz lets the arrow stand still and turns the observer. He draws a ray from O that goes round once per period, so the angle φ of the ray **is** the time. On the ray he marks the value that the current has at that time. If the value is negative, he marks it backwards, on the other side of O. A current with its peak C at the angle ω̃ has the value

$$r = C\cos(\varphi - \tilde\omega)$$

on the ray φ. Then he states: "The *sine-wave* is represented by *one circle*". He adds that others had drawn it wrongly, with two circles.

{% include figure.html name="lab7-circle" caption="One wave with the size 10 and its peak at 50°. The ray at 20° cuts the circle at the distance 8.66, and that is the value at this time. The ray at 170° meets the circle on its backward side, 5 from O, so the value there is −5." %}

**1.** Check the drawing.

- (a) Write the marked point as a complex number, $$z = r\,e^{i\varphi}$$. Use the two arrows of a cosine to show that z runs on a circle. Where is its centre, and how large is its radius?
- (b) A wave has C = 10 and its peak at 50°. Read off its value at 20° and at 170° by calculation.
- (c) How often does the point run round the circle while the ray goes round once? What does that say about the two circles of the others?
- (d) In the original figure, B is the marked point on the moving ray and C is the far end of the diameter through O. The angle of the ray to O A is φ. The text says: "its amplitude, A O B = ω̃, is called the *phase*". Which letter is wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Write the cosine as two arrows that turn against each other:

$$\begin{aligned} z &= \frac{C}{2}\left(e^{i(\varphi - \tilde\omega)} + e^{-i(\varphi - \tilde\omega)}\right)e^{i\varphi} \\[4pt] &= \frac{C}{2}\,e^{i\tilde\omega} + \frac{C}{2}\,e^{i(2\varphi - \tilde\omega)} \end{aligned}$$

The first part does not contain φ. It stands still, and it is the centre. The second part is an arrow of the fixed length $$\tfrac{C}{2}$$ that turns. So z runs on a circle with the centre $$\tfrac{C}{2}\,e^{i\tilde\omega}$$ and the radius $$\tfrac{C}{2}$$. It passes through O, because centre and radius have the same size. The diameter from O ends at $$C\,e^{i\tilde\omega}$$. That one arrow holds the size and the phase of the wave.

(b) $$10\cos(20° - 50°) = 8.66$$ and $$10\cos(170° - 50°) = -5$$.

(c) The turning part has the angle $$2\varphi - \tilde\omega$$. It turns twice as fast as the ray. In the first half of the period the point runs once round the circle, and in the second half once more, when the values are negative and are marked backwards. So the circle is drawn twice, on the same line. Somebody who marks the negative values forwards, as if they were positive, gets a second circle on the other side of O.

(d) B. The peak is at the end C of the diameter, so the phase is the angle A O C. The angle A O B is φ.

**Check.** At φ = 50° the point must be the peak: $$5\,e^{i\,50°} + 5\,e^{i\,(100° - 50°)} = 10\,e^{i\,50°}$$.

**Answer:** (a) A circle through O with the centre $$\tfrac{C}{2}\,e^{i\tilde\omega}$$ and the radius $$\tfrac{C}{2}$$. (b) 8.66 and −5. (c) Twice. The negative values lie on the same circle, so there is only one. (d) B. It must be A O C.

</details>

So a wave is one arrow that stands still. Steinmetz now writes the arrow with its two components, a to the right and b upwards, and he puts a mark at the second so as not to mix them up: a + jb. About the mark he says:

> For the first, *j* is nothing but a distinguishing index without numerical meaning.

Two paragraphs later the mark gets a meaning. A wave that is a quarter period later has the components −b and a. If j may be used in a multiplication, then j times (a + jb) is ja + j²b. "Hence, if we define the—until now meaningless—symbol *j* so, as to say, that: j² = − 1", then multiplying by j is waiting for a quarter period.

**2.** Look at this step closely, and then at its direction.

- (a) A wave has its peak at the time angle ω̃. Show that the same wave a quarter period later has the components −b and a.
- (b) Why could he not have chosen another value for j², say +1 or −2?
- (c) In lesson 7.9 a delay by a quarter period was the factor $$e^{-i\,90°} = -i$$. Steinmetz has +i. Who is right?
- (d) A calculation uses only sums, products and quotients of complex numbers. Somebody replaces every number in it by its mirror image. What happens to the results, and to their sizes?
- (e) Steinmetz has $$Z = r - i\,s$$ for a coil with a resistance. What does lesson 7.9 have? What do you have to do to compare his numbers with a book of today?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The peak comes later, so its time angle grows by 90°. The new components are $$C\cos(\tilde\omega + 90°) = -C\sin\tilde\omega = -b$$ and $$C\sin(\tilde\omega + 90°) = C\cos\tilde\omega = a$$.

(b) Two quarter periods are half a period, and half a period turns every value into its opposite. So applying j twice must be the same as multiplying by −1, and $$j^2 = -1$$ is the only value that fits. The definition is not free. It is what waves do.

(c) Both are. In lesson 7.9 the arrow turns with the time, and a wave that is late has an arrow that lags behind, at a smaller angle. In Steinmetz's drawing the angle is the time of the peak, and a wave that is late has its peak at a larger angle. His picture is ours in a mirror: his ω̃ is our phase with the other sign.

(d) By lesson 7.2 the mirror image of a sum is the sum of the mirror images, and the same holds for products and quotients. So every result becomes its mirror image too. The sizes do not change.

(e) Lesson 7.9 has $$r + i\,s$$. That is the mirror image, as it must be. To compare, change the sign in front of every i. Voltages, currents and powers on a meter stay the same. For voltage and current a meter shows the size. The power is a real part, and a mirror image keeps that too.

**Check.** A wave with ω̃ = 0 is $$a + ib$$ with b = 0. A quarter period later it is $$ia$$, which points up. The peak is then at 90°, a quarter period after 0°.

**Answer:** (a) The angle grows by 90°, and that gives −b and a. (b) Twice a quarter period is half a period, so $$j^2 = -1$$ is forced. (c) Both. His angle is the time of the peak, and it grows when the wave comes later. (d) All results become mirror images, and all sizes stay. (e) $$r + i\,s$$. Change the sign of every i.

</details>

From here on this page keeps Steinmetz's signs, so that you can lay his pages beside yours. A coil has −i s, and a condenser has +i k.

## Part 2: A load with a condenser beside it

"Having now established Ohm's law as the fundamental law of alternate currents, in its complex form", he writes, any network can be solved "without meeting with greater difficulties than are met with in continuous current circuits". He shows it with an example that every power company knew.

{% include figure.html name="lab7-circuit" caption="Steinmetz's example. The generator holds 100 volts. The leads and the consumer both have a small resistance and a large coil part. A condenser hangs beside the consumer." %}

The generator gives $$E_0 = 100$$ volts. The leads have $$Z_0 = 1 - 10i$$ ohms and the consumer $$Z = 2 - 10i$$. The condenser has $$Z_1 = i\,k$$, and k will be 20, then 10, then 5. Wanted are the voltage E at the consumer, the voltage E′ that the leads use up, the current C in the consumer, the current $$C_1$$ in the condenser and the current $$C_0$$ in the leads.

**3.** Solve it once, with letters.

- (a) The consumer and the condenser hang on the same voltage E. Write C, $$C_1$$, $$C_0$$ and E′ with E. Then use $$E_0 = E + E'$$ to find E.
- (b) Show that $$E = \dfrac{E_0\,Z\,Z_1}{D}$$ with $$D = Z_0Z + Z_0Z_1 + ZZ_1$$, and that $$C = \dfrac{E_0\,Z_1}{D}$$, $$C_1 = \dfrac{E_0\,Z}{D}$$, $$C_0 = \dfrac{E_0\,(Z + Z_1)}{D}$$.
- (c) Find D for k = 20, for k = 10 and for k = 5. Steinmetz writes it as $$a - i\,b$$ and has a = 302 and b = −30 for the first, a = 102 and b = 0 for the second, a = 2 and b = 15 for the third.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Ohm's law for each part: $$C = \tfrac{E}{Z}$$ and $$C_1 = \tfrac{E}{Z_1}$$. The leads carry both, so $$C_0 = \tfrac{E}{Z} + \tfrac{E}{Z_1}$$, and they use up $$E' = C_0Z_0$$. Then

$$E_0 = E + E' = E\left(1 + \frac{Z_0}{Z} + \frac{Z_0}{Z_1}\right)$$

(b) Multiply above and below by $$ZZ_1$$:

$$E = \frac{E_0}{1 + \frac{Z_0}{Z} + \frac{Z_0}{Z_1}} = \frac{E_0\,Z\,Z_1}{ZZ_1 + Z_0Z_1 + Z_0Z}$$

Divide by Z for C and by $$Z_1$$ for $$C_1$$. Their sum has $$Z_1 + Z$$ above the line.

(c) The part without k is $$Z_0Z = (1 - 10i)(2 - 10i) = 2 - 100 - 30i = -98 - 30i$$. The rest is $$Z_1(Z_0 + Z) = ik\,(3 - 20i) = 20k + 3k\,i$$. Together

$$D = (20k - 98) + (3k - 30)\,i$$

That is $$302 + 30i$$ for k = 20, $$102$$ for k = 10 and $$2 - 15i$$ for k = 5. All three agree with Steinmetz.

**Check.** Nothing in the algebra knows that the numbers are complex. For direct current with three plain resistances of 1 ohm, D = 3 and $$E = \tfrac{E_0}{3}$$. Two resistances of 1 ohm side by side make half an ohm, and behind 1 ohm they get a third of the voltage.

**Answer:** (a) $$E_0 = E\left(1 + \tfrac{Z_0}{Z} + \tfrac{Z_0}{Z_1}\right)$$. (b) Multiply above and below by $$ZZ_1$$. (c) $$302 + 30i$$, 102 and $$2 - 15i$$.

</details>

Here are the numbers that Steinmetz prints. He gives each as a size and, in brackets, the cosine and the sine of its angle.

| | k = 20 | k = 10 | k = 5 |
| --- | --- | --- | --- |
| E | 68.0 (.98 + .17 i) | 100 (.98 + .20 i) | 337 (.32 − .95 i) |
| E′ | 35.1 (.94 − .34 i) | 19.9 (.10 − .99 i) | 318 (−.03 + i) |
| C | 6.6 (.10 + .99 i) | 9.8 i | 33.0 (.99 + .13 i) |
| C₁ | 3.4 (.17 − .98 i) | 10 (.20 − .98 i) | 96.3 (1 + .06 i) |
| C₀ | 3.4 (.37 + .93 i) | 1.98 | 63.6 (1 + .03 i) |

**4.** Rebuild the first column, k = 20.

- (a) Find the sizes of $$C$$, $$C_1$$ and $$C_0$$ from the formulas of problem 3 and the sizes of the numbers in them. You need no division of complex numbers for that.
- (b) Find the sizes of E and E′.
- (c) Compare with the table. By how many percent is he off at the worst place?
- (d) The voltages 67.2 and 33.8 add to 101 and not to 100. Is that a mistake?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The size of a quotient is the quotient of the sizes. $$\lvert D \rvert = \sqrt{302^2 + 30^2} = 303.5$$ and $$\lvert Z \rvert = \sqrt{104} = 10.198$$. $$Z + Z_1 = 2 + 10i$$ has the same size, 10.198.

$$\begin{aligned} & \lvert C \rvert = \frac{100 \cdot 20}{303.5} = 6.59 \\[4pt] & \lvert C_1 \rvert = \lvert C_0 \rvert = \frac{100 \cdot 10.198}{303.5} = 3.36 \end{aligned}$$

(b) $$\lvert E \rvert = 6.59 \cdot 10.198 = 67.2$$ volts. With $$\lvert Z_0 \rvert = \sqrt{101} = 10.05$$ the leads take $$\lvert E' \rvert = 3.36 \cdot 10.05 = 33.8$$ volts.

(c) The currents agree. For E he has 68.0 where we get 67.2, which is 1.2% more. For E′ he has 35.1 where we get 33.8, which is 3.9% more. The directions differ too. His E points at 9.8° and ours at 5.6°, his E′ at −20° and ours at −11°. So the slip is in E, and it went on into E′, which is 100 less E. In 1893 these numbers came from tables and a slide rule, in several steps, and small errors like this are what one expects.

(d) No. Voltages are arrows, and the lengths of two arrows add only if they point the same way. $$E = 66.9 + 6.6i$$ and $$E' = 33.1 - 6.6i$$, and these add to 100 exactly.

**Check.** The current in the consumer is about twice the current in the leads. The table has 6.6 and 3.4.

**Answer:** (a) 6.59, 3.36 and 3.36 amperes. (b) 67.2 and 33.8 volts. (c) At E′, by 3.9%. (d) No. The arrows add to 100, the lengths do not.

</details>

**5.** In the second column the condenser is twice as large, so k is half as large.

- (a) Compute the three currents with their directions.
- (b) Steinmetz writes: "We have here one of the frequent cases, where one alternate current divides into two branches, so that either branch current is larger than the undivided or total current." How can 1.98 amperes divide into 9.8 and 10?
- (c) The voltage at the consumer is 100 volts, as much as at the generator, although the leads use up 19.9. How is that possible?
- (d) What has the company won, compared with no condenser at all? Without it the current in the leads is $$\tfrac{100}{3 - 20i}$$.

{% include figure.html name="lab7-currents" caption="The three currents for k = 10. The current of the consumer and the current of the condenser point in almost opposite directions. The leads carry only what is left over." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) D = 102 is a plain number, so nothing is easier:

$$\begin{aligned} & C = \frac{100 \cdot 10i}{102} = 9.80i \\[4pt] & C_1 = \frac{100\,(2 - 10i)}{102} = 1.96 - 9.80i \\[4pt] & C_0 = \frac{100 \cdot 2}{102} = 1.96 \end{aligned}$$

(b) The two currents are almost opposite. While one flows forward, the other flows back. In each quarter period the condenser gives out what the coil of the consumer takes in, and in the next quarter it takes it back. This current goes to and fro between the two neighbours and never enters the leads. Only the part that does not cancel has to come from the generator.

(c) $$E = CZ = 9.80i\,(2 - 10i) = 98.0 + 19.6i$$, with the size 99.98. The leads use $$E' = 1.96 - 19.6i$$, with the size 19.7. The two arrows add to 100. The second is almost at a right angle to the first, so it turns the voltage and hardly shortens it.

(d) $$\left\lvert \tfrac{100}{3 - 20i} \right\rvert = \tfrac{100}{20.22} = 4.94$$ amperes. With the condenser the leads carry 1.96 and the consumer gets 9.8 amperes. The consumer gets twice the current, and the leads carry less than half. The heat in the leads falls to $$\left(\tfrac{1.96}{4.94}\right)^2 = 16\%$$ of what it was.

**Check.** All the power that goes in must be used up. The generator gives $$100 \cdot 1.96 = 196$$ watts. The resistances use $$1.96^2 \cdot 1 + 9.80^2 \cdot 2 = 3.8 + 192.2 = 196$$ watts.

**Answer:** (a) $$9.80i$$, $$1.96 - 9.80i$$ and 1.96 amperes. (b) The two are nearly opposite arrows, and the current runs to and fro between them. (c) The voltage of the leads is almost at a right angle to the voltage of the consumer. (d) The consumer gets 9.8 amperes in place of 4.94, and the leads carry 1.96 in place of 4.94.

</details>

Then he makes the condenser twice as large once more, k = 5, and the third column comes out. The voltage at the consumer is now 337 volts from a generator of 100. He is delighted, and he draws three conclusions. We come to them. First test the column.

**6.** Two separate slips spoiled the third column.

- (a) The size of a product is the product of the sizes. So $$\lvert E \rvert = 10.2\,\lvert C \rvert$$, $$\lvert E \rvert = 5\,\lvert C_1 \rvert$$ and $$\lvert E' \rvert = 10.05\,\lvert C_0 \rvert$$. Which of these fail in the third column?
- (b) Add the printed E and E′. What do you find, and what does that tell you about such a check?
- (c) Compute C, $$C_1$$, $$C_0$$, E and E′ yourself from D = 2 − 15i.
- (d) Compare your C with the printed one. Then compute E = CZ from the printed C, and $$100 - E$$ from that. What happened?
- (e) Where does the printed $$C_0$$ come from? Try both signs of C.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$10.2 \cdot 33.0 = 336.6$$ fits 337. But $$5 \cdot 96.3 = 481.5$$, and that is far from 337. A condenser of 5 ohms on 337 volts carries 67.4 amperes. And $$10.05 \cdot 63.6 = 639$$, which is twice the printed 318.

(b) $$337\,(.32 - .95i) + 318\,(-.03 + i) = 98.3 - 2.2i$$. That is close to 100, so this check is passed, and still both arrows are wrong, as (c) will show. E′ was computed as 100 less E. A check that uses the same relation as the calculation cannot find a mistake.

(c) $$\lvert D \rvert^2 = 229$$, so multiply by $$\tfrac{2 + 15i}{229}$$:

$$\begin{aligned} & C = \frac{100 \cdot 5i\,(2 + 15i)}{229} = -32.8 + 4.4i \\[4pt] & C_1 = \frac{100\,(2 - 10i)(2 + 15i)}{229} = 67.2 + 4.4i \\[4pt] & C_0 = C + C_1 = 34.5 + 8.7i \end{aligned}$$

The sizes are 33.0, 67.4 and 35.6. Then $$E = CZ = -21.8 + 336.2i$$ with the size 337, and $$E' = 100 - E = 121.8 - 336.2i$$ with the size 358.

(d) The printed C is $$33.0\,(.99 + .13i) = 32.7 + 4.3i$$. It should be **minus** 32.8. The minus sign was lost. With the wrong C, $$CZ = 337\,(.32 - .95i)$$, which is the printed E, and 100 less that is $$-7.8 + 320i$$, which is the printed E′ to within 1%. So one lost sign spoiled the directions of C, E and E′, and the size of E′: 318 in place of 358.

(e) $$C_1$$ has the right direction and the wrong size, 96.3 in place of 67.4. That is a second, separate slip. Put a minus in front of the whole printed C: $$-32.7 - 4.3i + 96.3 + 5.8i = 63.6 + 1.5i$$, and this is the printed $$C_0$$. So for this line he had a minus sign, but it stood in front of both parts. In the true C only the first part is negative, and with it the sum would be $$63.5 + 10.2i$$, which points in another direction. And the wrong 96.3 went on into the sum.

**Check.** The power again. In: the voltage 100 times the part of $$C_0$$ in step with it, $$100 \cdot 34.5 = 3450$$ watts. Used up: $$35.6^2 \cdot 1 + 33.0^2 \cdot 2 = 1266 + 2183 = 3450$$ watts.

**Answer:** (a) The second and the third. (b) About 100. The check is passed because E′ was made from E. (c) $$-32.8 + 4.4i$$, $$67.2 + 4.4i$$, $$34.5 + 8.7i$$, $$-21.8 + 336.2i$$ and $$121.8 - 336.2i$$, with the sizes 33.0, 67.4, 35.6, 337 and 358. (d) The minus sign of C was lost, and E and E′ were computed from it. (e) From the wrong 96.3 and the printed C with a minus in front of both parts.

</details>

Now to what he concludes from the column. "The current which passes over the line is far larger than the current which in the absence of capacity would be permitted by the dead resistance of the line." He compares 63.6 amperes with the $$\tfrac{100}{3} = 33.3$$ that a direct voltage of 100 volts would send. And at the end:

> Hence we have in this arrangement of a condenser shunted to the inductive circuit and fed by inductive mains, the curious result that a short-circuit at the terminals of the consumer circuit reduces the line current to about one-sixth.

A short circuit leaves only the leads, and the current is then 100 volts over $$\lvert 1 - 10i \rvert$$ ohms.

**7.** Which of the conclusions survive?

- (a) "far larger" than 33.3 amperes?
- (b) "to about one-sixth"?
- (c) Is the curious result still curious?
- (d) He chose k = 5 without a word. By problem 3, $$D = -98 - 30i + k\,(20 + 3i)$$. When k grows, D runs along a straight line. How near does this line come to 0, and at which k?
- (e) The voltage at the consumer is $$\lvert E \rvert = 100 \cdot 10.2 \cdot \tfrac{k}{\lvert D \rvert}$$. Write $$y = \tfrac1k$$ and find the k with the largest voltage in the same way. How large is it?

{% include figure.html name="lab7-peak" caption="The voltage at the consumer for each k. At the right end the condenser is small. The three dots are Steinmetz's three cases." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The right number is 35.6 amperes. That is larger than 33.3, but by 7%, and not "far".

(b) The short circuit gives $$\tfrac{100}{10.05} = 9.95$$ amperes. $$\tfrac{9.95}{35.6} = 0.28$$. So the current falls to a bit more than a quarter.

(c) Yes. A short circuit is where everybody expects the current to grow without limit. Here it falls to 28%. The numbers slipped, but the thing that he wanted to show is true.

(d) The point of a line that is nearest to 0 is where the arrow from 0 is at a right angle to the direction $$20 + 3i$$. So the product of D with the mirror image of the direction has the real part 0:

$$\begin{aligned} & (-98 - 30i)(20 - 3i) + k \cdot 409 \\[4pt] & \quad = -2050 - 306i + 409k \end{aligned}$$

The real part is 0 for $$k = \tfrac{2050}{409} = 5.01$$. The rest, $$-306i$$, divided by the size of the direction, $$\sqrt{409}$$, gives the distance 15.1.

(e) $$\tfrac{D}{k} = (20 + 3i) - y\,(98 + 30i)$$ is again a straight line, now with y. Its nearest point has $$y = \tfrac{2050}{98^2 + 30^2} = \tfrac{2050}{10504}$$, so k = 5.12. Its distance from 0 is $$\tfrac{306}{\sqrt{10504}} = 2.986$$. The voltage there is $$\tfrac{100 \cdot 10.198}{2.986} = 342$$ volts.

So k = 5 is almost exactly the most dramatic case that there is. And there is a warning for practice in the figure. The condenser of k = 10 did nothing but good. The same condenser twice sends more than three times the ordinary voltage into the consumer's lamps.

**Check.** At k = 5, $$\lvert D \rvert = \sqrt{4 + 225} = 15.133$$, hardly more than the smallest distance, 15.131. The voltage of 337 is just below 342.

**Answer:** (a) No, 7% larger. (b) No, to 28%. (c) Yes. (d) 15.1 at k = 5.01. (e) 342 volts at k = 5.12.

</details>

## Part 3: How much power a line can carry

The next question is in the paper in one sentence: "What is the maximum power which can be transmitted over an inductive line into a non-inductive resistance, as lights, and how far can this output be increased by the use of shunted capacity."

The leads stay at $$1 - 10i$$ ohms and the generator at 100 volts. The consumer now has only lamps, a resistance r that can be chosen: many lamps side by side make a small r. With direct current the most that a line of 1 ohm can deliver is $$\tfrac{100^2}{4 \cdot 1} = 2500$$ watts, at r = 1. Steinmetz finds 453 watts for alternating current without a condenser. He sets a derivative to zero for it. You do not need one.

**8.** First without a condenser.

- (a) Show that the lamps get the power $$P = \dfrac{100^2\,r}{(1 + r)^2 + 100}$$.
- (b) Turn the fraction over and show that $$\dfrac{100^2}{P} = r + \dfrac{101}{r} + 2$$.
- (c) For which r is this smallest? Use the rule of [lesson 5.10](/math/advanced-algebra/inequalities-as-tools/) for two positive numbers with a fixed product.
- (d) Find the largest power, and the share of the power that reaches the lamps.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The whole circle has $$1 + r - 10i$$ ohms. The current has the size $$\tfrac{100}{\sqrt{(1 + r)^2 + 100}}$$. The power in the lamps is the square of the current times r.

(b) $$\dfrac{100^2}{P} = \dfrac{1 + 2r + r^2 + 100}{r} = r + \dfrac{101}{r} + 2$$.

(c) The numbers r and $$\tfrac{101}{r}$$ have the fixed product 101. Their sum is smallest when they are equal: $$r = \sqrt{101} = 10.05$$ ohms. That is the size of the ohms of the leads. Steinmetz has $$r = \sqrt{r_0^2 + s_0^2}$$, which is the same.

(d) $$\dfrac{100^2}{P} = 2\sqrt{101} + 2 = 22.10$$, so P = 452.5 watts. The same current runs through the leads and the lamps, so the powers are as the resistances: the lamps get $$\tfrac{10.05}{11.05} = 91\%$$.

**Check.** Try r = 8 and r = 13: $$\tfrac{80000}{181} = 442$$ and $$\tfrac{130000}{296} = 439$$ watts. Both are less.

**Answer:** (a) and (b) as shown. (c) $$r = \sqrt{101} = 10.05$$ ohms. (d) 452.5 watts, and 91% reach the lamps.

</details>

With a condenser beside the lamps he finds the best values $$k = \tfrac{r_0^2 + s_0^2}{s_0}$$ and $$r = \tfrac{r_0^2 + s_0^2}{r_0}$$, and he is proud of what follows:

> No matter how large the self-induction of an alternating current circuit is, by a proper use of shunted capacity the output of the circuit can always be raised to the same as for continuous currents; that is, the effect of self-induction upon the output can entirely and completely be annihilated.

**9.** Now with the condenser.

- (a) Here r = 101 and k = 10.1. How many ohms do the lamps and the condenser have together?
- (b) Find the current in the leads and the power in the lamps.
- (c) Explain in one sentence why no choice can do better.
- (d) How high is the voltage at the lamps? Could a power company use this result?
- (e) What does the sentence of the paper not tell its reader?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Beside each other, the currents add, so the reciprocals of the ohms add:

$$\frac{1}{101} + \frac{1}{10.1i} = \frac{1}{101} - \frac{10i}{101} = \frac{1 - 10i}{101}$$

The reciprocal is $$\tfrac{101}{1 - 10i} = 1 + 10i$$ ohms. That is the mirror image of the leads. It is the trick of the antenna in [lesson 7.11](/math/complex-numbers/functions-of-a-complex-number/).

(b) The whole circle has $$1 - 10i + 1 + 10i = 2$$ ohms. The current is 50 amperes, in step with the voltage. The lamps and the condenser take $$50^2 \cdot 1 = 2500$$ watts, and the condenser uses up none of it.

(c) With a current of the size C, the leads burn $$C^2$$ watts, and the generator gives at most $$100\,C$$. So the lamps get at most $$100\,C - C^2 = 2500 - (C - 50)^2$$, which is never above 2500.

(d) The voltage is $$50 \cdot \lvert 1 + 10i \rvert = 502$$ volts. That is five times the voltage of the generator. Lamps for 100 volts would burn out. And when somebody turns off a lamp, r changes, and with it the voltage of all the others.

(e) At the largest power, half of the power is lost in the leads, as with direct current. Without a condenser only 9% was lost. The result holds for one single value of r. And it needs five times the voltage at the far end. "Entirely and completely annihilated" is true for the one number that he asked for, the largest output, and for nothing else.

**Check.** The lamps: $$\tfrac{502.5^2}{101} = 2500$$ watts.

**Answer:** (a) $$1 + 10i$$ ohms. (b) 50 amperes and 2500 watts. (c) The leads burn $$C^2$$, and $$100C - C^2$$ is at most 2500. (d) 502 volts, so not without changes. (e) That half of the power is lost, that r is fixed and that the voltage rises five times.

</details>

## Part 4: Three wires, and a regularity that he did not write down

A generator for three wires has three coils. Their voltages are a third of a turn apart: E, εE and ε²E, with $$\varepsilon = \sqrt[3]{1}$$. Steinmetz means the root $$-\tfrac12 + \tfrac{\sqrt3}{2}i$$. Then he loads only one of the three pairs of wires, the first, and leaves the other two pairs open. The result surprised his readers: the voltages of the two pairs that are **not** loaded become unequal.

His example has 100 volts between any two wires when nothing is loaded. So the three voltages between the wires are $$V_1 = 100$$, $$V_2 = 100\,\varepsilon$$ and $$V_3 = 100\,\varepsilon^2$$. Each coil of the generator has $$0.01 - 0.05i$$ ohms and each wire $$Z_1$$ ohms. The load has $$Z_2$$ ohms.

**10.** Before the example, two small things.

- (a) The voltage between two wires is $$E\,(1 - \varepsilon)$$. How large is it compared with E, and in which direction does it point? How large is E if it is 100 volts?
- (b) Case 1 is announced as "Non-inductive line of .1 ohms. Non-inductive load of .1 ohms." On the next page the same case has the heading "$$I_1 = .1,\ I_2 = 1$$", so a load of 1 ohm. The current flows through the load, twice through a wire and twice through a coil. The paper prints 81.6 amperes. With which load did he calculate?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$1 - \varepsilon = \tfrac32 - \tfrac{\sqrt3}{2}i$$. The size is $$\sqrt{\tfrac94 + \tfrac34} = \sqrt3$$, and the angle is −30°. For 100 volts between the wires, $$E = \tfrac{100}{\sqrt3} = 57.7$$ volts.

(b) The whole circle has $$Z_2 + 2\,(0.01 - 0.05i + 0.1) = Z_2 + 0.22 - 0.1i$$ ohms. With 1 ohm the current has the size $$\tfrac{100}{\lvert 1.22 - 0.1i \rvert} = \tfrac{100}{1.224} = 81.7$$ amperes. With 0.1 ohms it would be $$\tfrac{100}{\lvert 0.32 - 0.1i \rvert} = 298$$ amperes. So he calculated with 1 ohm, and the list of cases has a slip.

**Check.** For (a): the three arrows 1, ε and ε² end at the corners of a triangle with equal sides, in a circle of radius 1. The side of such a triangle is $$\sqrt3$$.

**Answer:** (a) $$\sqrt3$$ times as large, turned by −30°, so E = 57.7 volts. (b) With 1 ohm.

</details>

Here are the results that he prints for the ends of the wires. The load is $$Z_2 = 1$$ or $$Z_2 = -i$$, and in all four cases it has the size 1.

| Case | wire, load | current | V₁, loaded | V₂, open | V₃, open |
| --- | --- | --- | --- | --- | --- |
| 1 | 0.1 and 1 | 81.6 | 81.6 | 92.6 | 98.7 |
| 2 | 0.1 and −i | 89.0 | 89.1 | 104.9 | 89.3 |
| 3 | −0.1 i and −i | 72.0 | 78.4 | 95.6 | 94.6 |
| 4 | −0.1 i and 1 | 94.0 | 94.1 | 86.1 | 109.6 |

**11.** Audit the table, and then explain it.

- (a) One of the four rows contradicts itself. You can see it without any calculation. Which one, and why?
- (b) Compute the current of this row.
- (c) The current C runs from wire 1 to wire 2. Coil and wire together have $$u = 0.01 - 0.05i + Z_1$$ ohms. The loaded pair loses 2uC, and each open pair **gains** uC, because each of them shares one loaded wire. Write $$w = \tfrac{u}{Z_2 + 2u}$$ and show that $$V_2 = 100\,(\varepsilon + w)$$ and $$V_3 = 100\,(\varepsilon^2 + w)$$.
- (d) Show that $$\lvert \varepsilon^2 + w \rvert^2 - \lvert \varepsilon + w \rvert^2 = -2\sqrt3\,\text{Im}(w)$$.
- (e) Steinmetz closes: "Apparently these values look rather irregular, sometimes the one, sometimes the other unloaded branch being higher. Looking closer into it, however, we can not fail to see the regularity displayed in the variation of potential". He does not say what it is. Say it.

{% include figure.html name="lab7-three" caption="Case 4. The thin arrows are the three voltages without a load. The load shortens the first. The two others get the same small arrow added at their tips. It makes one longer and one shorter." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Case 3. The load has 1 ohm in size, so the voltage at the load must have the same size as the current. It does so in the cases 1, 2 and 4, to within 1 in the last digit. In case 3 the table has 72.0 amperes and 78.4 volts.

(b) $$Z_2 + 2u = -i + 2\,(0.01 - 0.15i) = 0.02 - 1.3i$$, with the size 1.3002. The current is 76.9 amperes, and the voltage at the load 76.9 volts. **Both** printed numbers are wrong, 72.0 is too small and 78.4 is too large. The voltages of the open pairs, 95.3 and 94.2, are close to his.

(c) $$C = \tfrac{100}{Z_2 + 2u}$$, so $$uC = 100\,w$$. Add it to $$100\,\varepsilon$$ and to $$100\,\varepsilon^2$$.

(d) $$\lvert \varepsilon + w \rvert^2 = 1 + \lvert w \rvert^2 + 2\,\text{Re}(\overline{\varepsilon}\,w)$$, and the same with ε². So the difference is $$2\,\text{Re}\left((\overline{\varepsilon^2} - \overline{\varepsilon})\,w\right)$$. The mirror image of ε² is ε, and the mirror image of ε is ε². So the bracket is $$\varepsilon - \varepsilon^2 = \sqrt3\,i$$. And $$\text{Re}(\sqrt3\,i\,w) = -\sqrt3\,\text{Im}(w)$$.

(e) The third is higher when Im(w) is negative, the second when it is positive. Now $$\tfrac1w = \tfrac{Z_2}{u} + 2$$. So w is a plain positive number exactly when $$\tfrac{Z_2}{u}$$ is one, which means that load and line have the **same angle**. If the line is more inductive than the load, w points below the axis, and $$V_3$$ is higher. If the load is more inductive than the line, $$V_2$$ is higher.

Go through the table. In case 1 coil and wire have $$0.11 - 0.05i$$, more inductive than the plain load: third higher. In case 2 the load is all coil: second higher. In case 3 both are almost all coil, the load a little more: second higher, but only by 1 volt. In case 4 the line is almost all coil and the load is plain: third higher, and by the most. That is the regularity, and one can use it. If you make the angle of the line equal to the angle of the load, both open pairs stay equal.

**Check.** Case 4: $$w = \tfrac{0.01 - 0.15i}{1.02 - 0.3i} = 0.0488 - 0.1327i$$. The rule of (d) gives the difference $$2 \cdot 1.732 \cdot 0.1327 = 0.4597$$. The sizes give $$1.0959^2 - 0.8610^2 = 0.4597$$.

**Answer:** (a) Case 3: a load of 1 ohm cannot have 78.4 volts with 72.0 amperes. (b) 76.9 amperes. (c) Because $$uC = 100w$$. (d) As shown. (e) If the line is more inductive than the load, the third is higher. If the load is more inductive, the second. At equal angles they are equal.

</details>

## Part 5: The current that turns while it travels

In a very long line the current is not the same everywhere. A little of the voltage is lost in each kilometre, and a little of the current leaks from wire to wire or charges the space between them. Steinmetz writes, per unit of length, $$r - i\,s$$ for the ohms of the wire and $$\vartheta - i\,\varkappa$$ for the leakage. Over a short piece dx, he says, the voltage changes by $$C\,(r - is)\,dx$$ and the current by $$E\,(\vartheta - i\varkappa)\,dx$$.

So each change is proportional to the other quantity. He looks for a solution where both grow at one complex rate v, as $$e^{vx}$$. Then the first statement says $$v\,E = C\,(r - is)$$ and the second $$v\,C = E\,(\vartheta - i\varkappa)$$. Multiply the two, and E and C cancel:

$$v^2 = (\vartheta - i\varkappa)(r - is)$$

A long line is a square root of a complex number. The example of the paper has r = 1, s = 4, $$\vartheta = 2 \cdot 10^{-5}$$ and $$\varkappa = 20 \cdot 10^{-5}$$.

**12.** Rebuild his numbers.

- (a) Find v², and from it $$v = \alpha - i\beta$$ with α and β positive. He prints $$\alpha = 4.95 \cdot 10^{-3}$$, $$\beta = 28.36 \cdot 10^{-3}$$ and $$\alpha^2 + \beta^2 = 0.829 \cdot 10^{-3}$$.
- (b) On an endless line, with x counted away from the generator, the voltage goes like $$e^{-\alpha x}(\cos\beta x + i\sin\beta x)$$. He calls it the "revolving decay of the wave". Say in words what α and β do. After which distance has the arrow made one full turn? He prints 221.5.
- (c) Which share of the voltage is left after this distance?
- (d) He writes: "Hence the remarkable condition exists in a very long line, that at different points at the same time the currents flow in opposite directions". At which distance?
- (e) At the receiver, x = 0, he starts from 10,000 volts and from 25 + 60i amperes, "65 amperes at .385 energy coefficient". His final formula for the voltage has $$6450 + 3530$$ in the real part at x = 0, and his formula for the current has $$47.3 - 22.3$$ and $$27.4 + 32.6$$. Test all of it.

{% include figure.html name="lab7-spiral" caption="The voltage along an endless line, as an arrow from the middle. While it travels it turns and shrinks. The dots are at half a wave length each." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$v^2 = (2 - 20i)(1 - 4i) \cdot 10^{-5} = (2 - 80 - 28i) \cdot 10^{-5} = (-78 - 28i) \cdot 10^{-5}$$. Its size is $$82.87 \cdot 10^{-5}$$, and that must be $$\alpha^2 + \beta^2$$. The real part of v² is $$\alpha^2 - \beta^2 = -78 \cdot 10^{-5}$$. Half the sum and half the difference:

$$\begin{aligned} & \alpha^2 = \tfrac{82.87 - 78}{2} \cdot 10^{-5} = 2.437 \cdot 10^{-5}, & & \alpha = 4.94 \cdot 10^{-3} \\[4pt] & \beta^2 = \tfrac{82.87 + 78}{2} \cdot 10^{-5} = 80.44 \cdot 10^{-5}, & & \beta = 28.36 \cdot 10^{-3} \end{aligned}$$

β agrees to the last digit and α to one in the last digit.

(b) α makes the arrow shorter and β turns it. The full turn needs $$\beta x = 2\pi$$, so $$x = \tfrac{6.2832}{0.02836} = 221.5$$ units of length. That is the wave length.

(c) $$e^{-0.00494 \cdot 221.5} = e^{-1.094} = 0.335$$, a third.

(d) At half a wave length, 110.8 units. There the arrow has made half a turn.

(e) $$6450 + 3530 = 9980$$, close to 10,000. $$47.3 - 22.3 = 25.0$$ and $$27.4 + 32.6 = 60.0$$. And $$\lvert 25 + 60i \rvert = 65$$, with $$\tfrac{25}{65} = 0.385$$. The start is right.

**Check.** $$(4.94 - 28.36i)^2 = 24.4 - 804.3 - 280.2i = -779.9 - 280.2i$$, in units of 10⁻⁶. That is v² again.

**Answer:** (a) $$v^2 = (-78 - 28i) \cdot 10^{-5}$$, so $$\alpha = 4.94 \cdot 10^{-3}$$ and $$\beta = 28.36 \cdot 10^{-3}$$. (b) α shrinks, β turns, and a full turn takes 221.5. (c) 33.5%. (d) 110.8. (e) All of it fits, the voltage to 0.2%.

</details>

## Part 6: The quarrel at the end

After the talk Professor Macfarlane stood up. He had worked for years on numbers for space, and he did not like what he heard: "It is not true that algebra is limited or bounded by the ordinary complex quantity. There is a more general complex quantity which applies to space, and of which the complex quantity in a plane is only a special case." Steinmetz answered:

> Referring to Prof. Macfarlane's last remark, my meaning is that the complex quantity is the last and most general *algebraic* number. No further generalization of numbers exists which fulfills the fundamental condition of algebraic numbers, that if a product is zero one of the factors must be zero.

**13.** Weigh the answer.

- (a) Prove that complex numbers fulfil the condition: if zw = 0, then z = 0 or w = 0.
- (b) Why does an engineer or a student of equations care? Which step in solving $$z^2 - 5z + 6 = 0$$ uses it?
- (c) Invent a number h with $$h^2 = 1$$ that is neither 1 nor −1, and calculate with a + bh. Find two numbers that are not 0 and have the product 0.
- (d) In 1843 William Rowan Hamilton had found the quaternions $$a + bi + cj + dk$$. In them $$i^2 = j^2 = k^2 = -1$$, and also $$ij = k$$ but $$ji = -k$$. The size $$\sqrt{a^2 + b^2 + c^2 + d^2}$$ of a product is the product of the sizes, which we take from him. Is Steinmetz's statement right as it stands?
- (e) Multiply $$(1 + i)(1 + j)$$ and $$(1 + j)(1 + i)$$. Which words would you add to his statement?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\lvert zw \rvert = \lvert z \rvert\,\lvert w \rvert$$. If the product is 0, its size is 0, so one of two real numbers $$\lvert z \rvert$$ and $$\lvert w \rvert$$ is 0. Only the number 0 has the size 0.

(b) $$(z - 2)(z - 3) = 0$$, **so** z = 2 or z = 3. Without the condition there could be more solutions, and every step "divide both sides by a number that is not 0" would be unsafe.

(c) $$(1 + h)(1 - h) = 1 - h^2 = 0$$. Neither factor is 0.

(d) No. In the quaternions the argument of (a) works word for word, because the sizes multiply. So a product is 0 only if a factor is 0. They are a further generalization, and they fulfil the condition. They were fifty years old when he spoke.

(e) $$(1 + i)(1 + j) = 1 + i + j + k$$, but $$(1 + j)(1 + i) = 1 + i + j - k$$. What is lost is the order of the factors: xy and yx can differ. So one should add "and where the order of the factors does not matter".

**Check.** In (e) both products have the size $$\sqrt4 = 2$$, and $$\sqrt2 \cdot \sqrt2 = 2$$.

**Answer:** (a) The sizes multiply. (b) To conclude z = 2 or z = 3 from $$(z - 2)(z - 3) = 0$$. (c) $$1 + h$$ and $$1 - h$$. (d) No. The quaternions are a counterexample. (e) $$1 + i + j + k$$ and $$1 + i + j - k$$. Add that the order of the factors must not matter.

</details>

With that addition the statement can be made exact and proved. That was done in the second half of the 19th century, and the proof is beyond this track. For the practice of engineers Steinmetz was right in any case. Numbers with $$h^2 = 1$$ or with a fixed order never became as handy as the plane.

## Part 7: What a model needs from a place

Now to the words. In Paper Lab 6 each token got its place by an addition: a row of sines and cosines was added to its numbers. Su and co-authors start from a wish. They want "the inner product of query $$q_m$$ and key $$k_n$$ to be formulated by a function" that knows only the two tokens and their distance:

> In other words, we hope that the inner product encodes position information only in the relative form

An inner product is a dot product. They begin with lists of two numbers and read them as one complex number, $$q = q_1 + i\,q_2$$. Then they claim that a turn does it. The query at the position m becomes $$q\,e^{im\theta}$$, the key at the position n becomes $$k\,e^{in\theta}$$, with one fixed angle θ, and the dot product of the two is $$\text{Re}\left(q\,\overline{k}\,e^{i(m - n)\theta}\right)$$.

{% include figure.html name="lab7-pair" caption="One query and one key at two pairs of positions, 3 and 1, and 10 and 8. Both arrows have moved on. The angle between them and their lengths are the same, so the dot product is the same." %}

**14.** Take q = 3 + i, k = 1 + 2i and θ = 0.5.

- (a) Show that the dot product of two pairs of numbers is $$\text{Re}(q\,\overline{k})$$. Where in this stage have you met this formula?
- (b) Find the dot product for the positions (m, n) = (3, 1), (10, 8) and (1, 3).
- (c) Prove the claim.
- (d) In an additive scheme, the query gets $$q + p_m$$ and the key $$k + p_n$$. Multiply out $$(q + p_m)\,\overline{(k + p_n)}$$. Which of the four terms can know the distance, and what do the others depend on?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$(q_1 + iq_2)(k_1 - ik_2)$$ has the real part $$q_1k_1 + q_2k_2$$. Lesson 7.3 found this as the last term in the size of a sum. In lesson 7.9 it is the mean power, $$\tfrac12\text{Re}(V\overline{I})$$. A voltage and a current also work together only as far as they point the same way.

(b) $$q\,\overline{k} = (3 + i)(1 - 2i) = 5 - 5i$$. For a distance of +2 multiply by $$e^{i \cdot 1}$$:

$$\begin{aligned} &\text{Re}\left((5 - 5i)(\cos 1 + i\sin 1)\right) \\[4pt] &\quad = 5\cos 1 + 5\sin 1 = 6.91 \end{aligned}$$

This is the value for (3, 1) and for (10, 8). For (1, 3) the distance is −2, and $$5\cos 1 - 5\sin 1 = -1.51$$. The order of the two words matters, as it should.

(c) $$q\,e^{im\theta} \cdot \overline{k\,e^{in\theta}} = q\,\overline{k}\,e^{im\theta}\,e^{-in\theta} = q\,\overline{k}\,e^{i(m - n)\theta}$$. The mirror image turns the sign of the second angle, and so the two places are subtracted.

(d) $$q\overline{k} + q\,\overline{p_n} + p_m\overline{k} + p_m\overline{p_n}$$. The first knows no place. The last can know the distance alone, if the $$p$$ are turning arrows, as problem 18 of Paper Lab 6 showed. The two in the middle depend on where each token stands. A model with this scheme has to learn to live with them.

**Check.** Do (3, 1) the long way: $$(3 + i)\,e^{1.5i} = -0.785 + 3.063i$$ and $$(1 + 2i)\,e^{0.5i} = -0.081 + 2.235i$$. The dot product is $$0.064 + 6.845 = 6.91$$.

**Answer:** (a) Multiply out. It is the formula of the mean power. (b) 6.91, 6.91 and −1.51. (c) $$e^{im\theta}\,\overline{e^{in\theta}} = e^{i(m-n)\theta}$$. (d) Only $$p_m\overline{p_n}$$. The two middle terms depend on m or on n alone.

</details>

## Part 8: The derivation, line by line

Section 3.4.1 of the paper wants to show how one finds the turn if one does not know it. The authors write both functions with size and angle, $$R_q(m)\,e^{i\Theta_q(m)}$$ and $$R_k(n)\,e^{i\Theta_k(n)}$$, and demand that sizes and angles depend on the distance only:

$$\begin{aligned} & R_q(m)\,R_k(n) = R_g(n - m) \\[4pt] & \Theta_k(n) - \Theta_q(m) = \Theta_g(n - m) \end{aligned}$$

At the position 0 nothing is changed: there the query is $$q = \lvert q \rvert\,e^{i\theta_q}$$ and the key $$k = \lvert k \rvert\,e^{i\theta_k}$$. For the sizes the paper then says that "a straightforward solution" is that they do not depend on the position at all.

**15.** Follow it, and look at what is passed over.

- (a) Put n = m in the second line. What follows for the angles by which query and key have turned at the position m?
- (b) Call this common turn φ(m). Put n = m + 1 and show that φ grows by the same amount at every step. So φ(m) = mθ.
- (c) Now the sizes. Show that $$R_q(m) = \lvert q \rvert\,e^{am}$$ and $$R_k(n) = \lvert k \rvert\,e^{-an}$$ fulfil the first line for **every** real number a.
- (d) Write the whole solution with one complex rate each. What does the dot product of the two do now when the distance grows?
- (e) Why is a = 0 a sensible choice all the same? Take a = 0.01 and the position 1000.
- (f) In the next step the paper sets "$$q = f_q(x_m, 0) = W_q\,x_n$$", where $$x_m$$ and $$x_n$$ are the numbers of the tokens m and n. Which letter is wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\Theta_k(m) - \Theta_q(m) = \Theta_g(0)$$ for every m. For m = 0 it is $$\theta_k - \theta_q$$. So $$\Theta_k(m) - \theta_k = \Theta_q(m) - \theta_q$$. At every position query and key have turned by the same angle.

(b) $$\Theta_k(m + 1) - \Theta_q(m) = \Theta_g(1)$$. Put in $$\Theta_k(m + 1) = \theta_k + \varphi(m + 1)$$ and $$\Theta_q(m) = \theta_q + \varphi(m)$$:

$$\varphi(m + 1) - \varphi(m) = \Theta_g(1) + \theta_q - \theta_k$$

The right side does not contain m. So φ grows by a fixed amount θ, and from φ(0) = 0 it reaches mθ after m steps.

(c) $$\lvert q \rvert\,e^{am} \cdot \lvert k \rvert\,e^{-an} = \lvert q \rvert\lvert k \rvert\,e^{-a(n - m)}$$. That depends on the distance only. The condition for n = m, which the paper looks at, is fulfilled too, because $$e^{am}e^{-am} = 1$$.

(d) $$q\,e^{(a + i\theta)m}$$ and $$k\,e^{(-a + i\theta)n}$$. The dot product is $$\text{Re}\left(q\,\overline{k}\,e^{(a + i\theta)(m - n)}\right)$$: a turn that grows or fades with the distance. It is the full complex rate of lesson 7.5, and the dying swing of lesson 7.9.

(e) $$e^{0.01 \cdot 1000} = 22\,026$$. The numbers of the query would be 22,026 times as large as at the start, and those of the key as many times smaller. A computer that keeps few digits has trouble with that, and the start of a text would be treated very differently from its end. With a = 0 the sizes never change. The paper mentions this advantage in another place, when it says that the turning "ensures stability".

(f) The last one. It must be $$W_q\,x_m$$, since the query belongs to token m.

**Check.** For (c) with a = ln 2, $$\lvert q \rvert = \lvert k \rvert = 1$$, m = 3 and n = 1: $$8 \cdot \tfrac12 = 4$$. With m = 10 and n = 8: $$1024 \cdot \tfrac{1}{256} = 4$$.

**Answer:** (a) They are equal. (b) The step is $$\Theta_g(1) + \theta_q - \theta_k$$, without m. (c) The product is $$\lvert q \rvert\lvert k \rvert\,e^{-a(n - m)}$$. (d) $$e^{(a + i\theta)m}$$ and $$e^{(-a + i\theta)n}$$. It grows or fades by the factor $$e^{a(m - n)}$$. (e) At 1000 the factor is 22,026, and the numbers become too large and too small. (f) $$x_n$$ must be $$x_m$$.

</details>

The word "straightforward" passed over a whole family of solutions, and it was a useful one. In 2022 Yutao Sun and co-authors published "A Length-Extrapolatable Transformer". They give the query the factor $$e^{\xi n + i\theta n}$$ and let the key shrink in the same measure, and they write: "If ξ = 0, the form is the same as ROPE". A model that only looks back has m larger than n, and with a negative ξ whatever is far away really fades. You would have found it with problem 15(c).

## Part 9: From two numbers to 768

A real list has 768 numbers or more. The paper cuts it into pairs and gives each pair its own angle, fast ones and slow ones, just like the clocks of Paper Lab 6:

$$\theta_p = 10000^{-2(p - 1)/d}, \qquad p = 1, 2, \ldots, \tfrac{d}{2}$$

(The paper counts the pairs with the letter i. Here i is taken, so this page counts with p.)

It writes the turning as a large table with many zeros and says that "applying matrix multiplication directly" is "not computationally efficient". It then gives a better way: multiply every number by its cosine, multiply the swapped and half negated list by the sines, and add.

**16.** Do it once by hand.

- (a) Take d = 4, so $$\theta_1 = 1$$ and $$\theta_2 = 0.01$$. Turn the list (1, 2, 3, 4) to the position 3.
- (b) Which number should not have changed?
- (c) A table for d = 768 has 768 · 768 entries. How many multiplications does the full table need, and how many the better way?
- (d) Section 3.3 of the paper gives the angles again, this time as $$10000^{-2p/d}$$. A programmer takes this formula, but lets p run from 1. Take d = 128. How fast is the fastest pair now? Does the main property of problem 14 break?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The two pairs are 1 + 2i and 3 + 4i. The first turns by 3 radians, the second by 0.03:

$$\begin{aligned} & (1 + 2i)(-0.98999 + 0.14112i) = -1.272 - 1.839i \\[4pt] & (3 + 4i)(0.99955 + 0.029996i) = 2.879 + 4.088i \end{aligned}$$

The new list is (−1.272, −1.839, 2.879, 4.088). The first pair has gone almost half round, the second has hardly moved.

(b) The length. $$1 + 4 + 9 + 16 = 30$$ before, and $$1.618 + 3.382 + 8.289 + 16.712 = 30.00$$ after. Each pair keeps its own size, too.

(c) $$768^2 = 589\,824$$ against $$2 \cdot 768 = 1536$$, which is 384 times fewer.

(d) The fastest pair then has $$10000^{-2/128} = 0.866$$ in place of 1. The property does not break, because problem 14 works for every θ. But a list that was made with one count cannot be compared with a list made with the other. After 100 positions the first pair of the two is 13.4 radians apart. Both formulas of the paper are the same if p starts from 0 in the second. The paper does not say so.

**Check.** For (a), first pair, size: $$\sqrt{1.272^2 + 1.839^2} = 2.236 = \sqrt5$$.

**Answer:** (a) (−1.272, −1.839, 2.879, 4.088). (b) The length of the list, $$\sqrt{30}$$. (c) 589,824 and 1536. (d) 0.866 radians per position. It does not break, but the two versions do not fit together.

</details>

## Part 10: "One can prove" a decay

The next property sounds natural. Words that are far apart should have less to do with each other:

> One can prove that this setting provides a long-term decay property (refer to Section (3.4.3) for more details), which means the inner-product will decay when the relative position increase.

At the end of the paper it says: "we have proved that our model has favourable property of long-term decay". Go to section 3.4.3. The dot product of two long lists is the real part of a sum over all pairs. Write $$h_p = q_p\,\overline{k_p}$$ for what the two tokens bring along, and $$t_p = e^{i(m - n)\theta_p}$$ for the turn of the pair number p, counted from 0. The sums of the turns alone are $$S_1 = t_0$$, $$S_2 = t_0 + t_1$$ and so on. The proof is a rearrangement that is named after Niels Henrik Abel, and then two estimates.

**17.** Do the proof with three pairs.

- (a) Show that $$h_0t_0 + h_1t_1 + h_2t_2 = S_1(h_0 - h_1) + S_2(h_1 - h_2) + S_3h_2$$.
- (b) Test it with h = (2, 1 + i, −1) and t = (1, i, −1).
- (c) The paper concludes: the size of the sum is at most the largest $$\lvert h_{p+1} - h_p \rvert$$, times $$\lvert S_1 \rvert + \lvert S_2 \rvert + \lvert S_3 \rvert$$. Here h after the last one counts as 0. Which two facts from lesson 7.3 and lesson 5.10 are used? Compare both sides for the numbers of (b).
- (d) Now take the simplest case that there is, 64 pairs with all $$h_p = 1$$. What does the paper's estimate say at a distance where the average of the $$\lvert S_p \rvert$$ is 6.5? What does anybody know without a proof?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Each turn is a difference of two sums: $$t_0 = S_1$$, $$t_1 = S_2 - S_1$$, $$t_2 = S_3 - S_2$$. Put that in and collect what stands with $$S_1$$, $$S_2$$ and $$S_3$$.

(b) Left: $$2 + (1 + i)\,i + 1 = 2 + i$$. Right: $$S_1 = 1$$, $$S_2 = 1 + i$$, $$S_3 = i$$, and

$$\begin{aligned} &1 \cdot (1 - i) + (1 + i)(2 + i) + i \cdot (-1) \\[4pt] &\quad = (1 - i) + (1 + 3i) - i = 2 + i \end{aligned}$$

(c) The triangle inequality: the size of a sum is at most the sum of the sizes. And each factor $$\lvert h_{p+1} - h_p \rvert$$ is replaced by the largest one, which makes the sum larger or leaves it. The differences have the sizes 1.414, 2.236 and 1, and the $$\lvert S_p \rvert$$ are 1, 1.414 and 1. The estimate is $$2.236 \cdot 3.414 = 7.63$$. The true size is $$\lvert 2 + i \rvert = 2.24$$.

(d) All differences are 0 except the last one, from 1 down to the 0 after the end. So the largest is 1, and the estimate says: at most $$1 \cdot 64 \cdot 6.5 = 416$$. But a sum of 64 arrows of length 1 is at most 64, at any distance. The estimate is right, and it says nothing. It is a ceiling far above the roof.

**Check.** In general the simple estimate is $$\lvert h_0 \rvert + \lvert h_1 \rvert + \ldots$$. In (b) that is $$2 + 1.414 + 1 = 4.41$$, which is also below 7.63.

**Answer:** (a) Use $$t_p = S_{p+1} - S_p$$. (b) Both sides are $$2 + i$$. (c) The triangle inequality, and replacing each factor by the largest. 7.63 against 2.24. (d) At most 416. But 64 is the limit anyway.

</details>

The figure of the paper, Figure 2, shows the average of the $$\lvert S_p \rvert$$ against the distance m − n. The axis is called "relative upper bound". The curve starts just below 20 at a distance of about 8, falls with many humps, and has peaks near 13 at the distance 51 and near 10.7 at the distance 183. How long the list is, the paper does not say.

These are the averages for four lengths, computed for this page:

| Distance | 8 | 51 | 100 | 183 | 250 |
| --- | --- | --- | --- | --- | --- |
| d = 64 | 9.9 | 5.9 | 7.5 | 6.6 | 3.7 |
| d = 128 | 19.8 | 13.2 | 10.2 | 10.7 | 6.5 |
| d = 256 | 39.5 | 22.6 | 18.6 | 17.7 | 12.8 |
| d = 768 | 118.3 | 67.1 | 52.8 | 42.0 | 37.3 |

And this is the dot product itself for d = 128 and two **equal** tokens, as a share of its value at the distance 0. All pairs of the list have the same size here:

| Distance | 0 | 5 | 10 | 50 | 100 | 183 | 250 | 1000 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Share | 1 | 0.74 | 0.67 | 0.55 | 0.48 | 0.43 | 0.31 | 0.16 |

{% include figure.html name="lab7-decay" caption="Top: the curve of the paper's Figure 2, computed again for lists of 128 numbers. Bottom: two dot products, as shares of the largest possible value. The solid one belongs to two equal tokens. The dashed one belongs to the pair of problem 18(d), and it is largest at the distance 100." %}

**18.** Read the figure and the claim.

- (a) For which d was Figure 2 drawn? How high would its curve be at the distance 0?
- (b) Does the curve fall whenever the distance grows?
- (c) A pair has turned by less than one radian at the distance k if $$k\,\theta_p < 1$$. Which share of the pairs is that for k = 250, and for k = 1000? What does that have to do with the second table?
- (d) Take a query with all $$q_p = 1$$ and a key with $$k_p = e^{100i\,\theta_p}$$. What is the dot product at the distance m − n = 100, and at the distance 0?
- (e) Is the sentence "the inner-product will decay when the relative position increase" proved? Say what is true.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) d = 128. It is the only row that starts at 19.8 and has 13.2 at 51 and 10.7 at 183. At the distance 0 all turns are 1, so $$\lvert S_p \rvert = p$$, and the average of 1, 2, ..., 64 is 32.5.

(b) No. It is higher at 183 than at 100. It falls in the long run, with humps.

(c) $$\theta_p = 10000^{-x}$$, where x runs from 0 to 1 along the list. $$k \cdot 10000^{-x} < 1$$ means $$x > \tfrac{\ln k}{\ln 10000}$$. For k = 250 that is x > 0.599, so 40% of the pairs. For k = 1000 it is x > 0.75, so 25%. These slow pairs still point nearly where they started, and they carry the dot product of two equal tokens, while the fast ones cancel. That is why the shares in the table, 0.31 and 0.16, fall so slowly. They are a bit below 40% and 25%, because one radian is already a good part of a turn.

(d) $$h_p = q_p\,\overline{k_p} = e^{-100i\,\theta_p}$$. At the distance 100 the turn is $$e^{100i\,\theta_p}$$, and each product is 1. The dot product has its largest possible value, 64. At the distance 0 it is the real part of the sum of $$e^{-100i\,\theta_p}$$, and by the table that is only 0.48 of it.

(e) No. What is proved is an upper limit, whose size also depends on the two tokens, and problem 17 has shown how far above the truth it can be. A limit that falls does not force the value below it to fall. For the pair in (d) the dot product **grows** with the distance until 100. What is true: for two equal tokens whose pairs all have the same size it falls, slowly and with small humps. Not even that holds for all equal tokens. If the whole weight lies in the fastest pair, the dot product is a multiple of $$\cos(m - n)$$ and swings for ever. For other pairs it can have its peak wherever the two lists put it. That is no defect. It means that a model can learn to look exactly 100 words back.

**Check.** For (a), d = 256 at the distance 0 would give 64.5, and the paper's curve begins at 20.

**Answer:** (a) d = 128, with the height 32.5 at 0. (b) No, it has humps. (c) 40% and 25%. They hold the dot product up. (d) 64, the largest possible, and 0.48 of that. (e) No. Only an upper limit is proved. For equal tokens with pairs of one size the product falls slowly, for others it may swing or rise.

</details>

The authors come close to saying it themselves. In their list of limitations they write about the good results on long texts: "we have not come up with a faithful explanation".

## Part 11: What the tables say

The abstract ends with "Our experiments show that it consistently overcomes its alternatives". Table 2 compares RoFormer with BERT, an older model with learned positions, on six standard tests of English. More is better.

| | MRPC | SST-2 | QNLI | STS-B | QQP | MNLI (two values) |
| --- | --- | --- | --- | --- | --- | --- |
| BERT | 88.9 | 93.5 | 90.5 | 85.8 | 71.2 | 84.6 / 83.4 |
| RoFormer | 89.5 | 90.7 | 88.0 | 87.0 | 86.4 | 80.2 / 79.8 |

Table 5 is about long Chinese texts. A test case has three court cases, and the model must say which two belong together. The number in the name is the greatest length of text that the model reads.

| Model | Validation | Test |
| --- | --- | --- |
| BERT-512 | 64.13% | 67.77% |
| WoBERT-512 | 64.07% | 68.10% |
| RoFormer-512 | 64.13% | 68.29% |
| RoFormer-1024 | 66.07% | 69.79% |

About it the paper says: "when increasing the maximum input text length to 1024, RoFormer outperforms WoBERT by an absolute improvement of 1.5%".

**19.** Hold the words against the numbers.

- (a) Find the difference for each test of Table 2. In how many of the six is RoFormer better? Does "consistently" fit?
- (b) Find the 1.5% in Table 5. Between which two rows is it? What is the difference that the sentence speaks about?
- (c) RoFormer-1024 differs from WoBERT-512 in two things. Which row would be needed to say that the turning is the reason?
- (d) The data set has 8,964 cases, and a fifth of them is the test set. How many cases more does RoFormer-512 get right than WoBERT-512?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) +0.6, −2.8, −2.5, +1.2, +15.2, and −4.4 and −3.6. It is better in three and worse in three. The abstract says "consistently". The section with the table is more careful: "RoFormer can significantly outperform BERT in three out of six datasets".

(b) $$69.79 - 68.29 = 1.50$$. That is RoFormer-1024 against RoFormer-512, not against WoBERT. Against WoBERT it is $$69.79 - 68.10 = 1.69$$ on the test set and $$66.07 - 64.07 = 2.00$$ on the validation set. So the number belongs to another pair of rows. The right number would have been even a little better for the authors.

(c) It marks the places in another way, and it reads twice as much text. A model that sees more of a long document should do better with any scheme. One would need WoBERT with 1024, and that row is missing. Whether WoBERT can read so much, the paper does not say.

(d) The test set has about 1,793 cases. $$68.29 - 68.10 = 0.19\%$$, and 0.19% of 1,793 are 3.4 cases. Three or four cases more decide nothing. The paper calls the two "comparable", and that is right.

**Check.** One case is $$\tfrac{1}{1793} = 0.056\%$$. The difference of 0.19% is between three and four of these.

**Answer:** (a) In three of six, so "consistently" does not fit. (b) Between RoFormer-1024 and RoFormer-512. Against WoBERT it is 1.69. (c) WoBERT with 1024. (d) About 3.

</details>

The tables do not show much, and still the method won. It is simple, it costs almost nothing, and the property of problem 14 is exact. Later models took it over for that. Good mathematics and strong experiments are two different things, and a paper can have the one without the other.

**20.** Both papers in one line. Somebody wants to mark a step forward, in time, along a wire or along a text, by a multiplication. One step is the factor f(1), which is not 0, and m steps followed by n steps must be the same as m + n steps, so f(m + n) = f(m) f(n).

- (a) Show that $$f(m) = e^{sm}$$ with a complex number s, for all whole numbers m. Is s unique?
- (b) For which s do the sizes stay the same?
- (c) Find s for Steinmetz's long line, per unit of length, and for one pair of the second paper, per position.
- (d) In one paper the time disappears, in the other the place. Which small calculation does it in both?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$f(2) = f(1)^2$$, $$f(3) = f(2)\,f(1) = f(1)^3$$ and so on, so $$f(m) = f(1)^m$$. By lesson 7.11 every number that is not 0 has a logarithm. With $$s = \ln f(1)$$ this is $$e^{sm}$$. s is not unique: $$s + 2\pi i$$ gives the same values at all whole numbers.

(b) $$\lvert e^{sm} \rvert = e^{\text{Re}(s)\,m}$$. The sizes stay if the real part of s is 0. Then the step is a pure turn.

(c) For the line $$s = -\alpha + i\beta = -0.00494 + 0.02836i$$: a shrinking turn. For a pair of numbers in the second paper $$s = i\theta$$: a pure turn.

(d) One number times the mirror image of another. $$e^{i\omega t} \cdot \overline{e^{i\omega t}} = 1$$, so the power $$\tfrac12\text{Re}(V\overline{I})$$ does not contain the time. $$e^{im\theta} \cdot \overline{e^{in\theta}} = e^{i(m - n)\theta}$$, so the dot product $$\text{Re}(q\overline{k})$$ contains only the distance. A common turn cancels.

**Check.** For (a) with $$f(1) = -1$$: $$s = \pi i$$, and $$e^{3\pi i} = -1 = (-1)^3$$. With $$s = -\pi i$$ it is the same.

**Answer:** (a) $$f(m) = f(1)^m = e^{sm}$$ with $$s = \ln f(1)$$, unique up to multiples of $$2\pi i$$. (b) If the real part of s is 0. (c) $$-0.00494 + 0.02836i$$ and $$i\theta$$. (d) A number times the mirror image of another one. The common turn cancels.

</details>

## What became of the two papers

Steinmetz made a book of his paper in 1897, "Theory and Calculation of Alternating Current Phenomena", and it went through five editions. His method became the ordinary language of electrical engineering within a generation. Only his direction did not last. In the preface to the fifth edition, in May 1916, he reports that $$Z = r + jx$$ has "been adopted in conformity with the decision of the International Electrical Congress of Turin". He gives in without joy: he calls the new drawing "somewhat inferior", because it is limited to sine waves. So all books of today are the mirror image of the paper that started it. The letter j stayed.

The second paper appeared on arXiv in April 2021. Two years later the authors of LLaMA wrote that they "remove the absolute positional embeddings, and instead, add rotary positional embeddings (RoPE)", with reference to Su and co-authors, "at each layer of the network". Many open language models have followed.

## What to take from this lab

- **Look for what turns, and write it as one number.** Then later, further along and further on are multiplications, and the thing that turned steadily drops out.
- **A definition can be forced.** Nobody chose $$j^2 = -1$$. Two quarter periods are half a period.
- **Two pictures can be mirror images and both be right.** Before you compare formulas from two sources, ask which direction each one counts as positive. Sizes never depend on it.
- **A check must not use the step that made the number.** The printed E and E′ added to 100, and both were wrong. The product of the sizes found the mistake at once.
- **Test the conclusion, not only the number.** Of the three conclusions of the third column, one fell, one changed from a sixth to a quarter, and the surprising one stood.
- **"The regularity is easy to see" is an exercise.** When an author says that and stops, find it and write it down. Here it was the sign of one imaginary part.
- **"Straightforward solution" means: there are others.** Ask what was passed over. Here it was the growth in a complex rate, and a year later it was a paper.
- **A falling ceiling does not lower what stands under it.** An upper limit is useful only if it is below what you know anyway.
- **Find the missing number.** Figure 2 does not say how long its lists are. Three points of the curve and four rows of a table did.

## Read the original

The Proceedings of 1893 are free to read in scanned form. Steinmetz's paper is on pages 33 to 75. Pages 33 to 47 are Parts 1 to 3 of this lab, and they read easily now. The three wires of Part 4 belong to a chapter on pages 68 to 74, and the quarrel of Part 6 follows right after it. Pages 48 to 57 treat the transformer with the same tools. Pages 57 to 68 are the long line of Part 5. You can follow everything there except the word "integrated", and Stage 15 brings that. In the drawings and the text, remember: I is the impedance, and a minus stands where you expect a plus.

"RoFormer" is free on arXiv, as number 2104.09864. Read sections 3.1 to 3.4. The table of cosines and sines in equation (15) is a matrix, which Stage 12 explains, and you know already what it does: it turns pairs. In equation (19) the authors build the turning into a cheaper kind of attention and admit that some weights can become negative. That is a good place to practise your own doubts.

## In code

Optional. Nothing later depends on it.

A language with complex numbers is Steinmetz's method in a machine. The program computes his third example with one line for each of his formulas, then his table of the three wires, and then three columns for Part 10.

```python
"""Steinmetz's tables of 1893, and the curve of RoFormer's Figure 2."""
import cmath
import math


def arrow(z):
    """A complex number as the paper prints it: size (cosine + sine i)."""
    size = abs(z)
    return f"{size:6.1f} ({z.real / size:+.2f} {z.imag / size:+.2f} i)"


def shunted(volts, leads, consumer, condenser):
    """The two voltages and three currents of the load with a condenser."""
    d = leads * consumer + leads * condenser + consumer * condenser
    c = volts * condenser / d
    c1 = volts * consumer / d
    return {"E": c * consumer, "E'": (c + c1) * leads,
            "C": c, "C1": c1, "C0": c + c1}


def three_wires(line, load):
    """Current and the three voltages when only the first pair is loaded."""
    third = cmath.exp(2j * math.pi / 3)
    u = 0.01 - 0.05j + line
    w = u / (load + 2 * u)
    return [abs(100 / (load + 2 * u)), abs(100 * (1 - 2 * w)),
            abs(100 * (third + w)), abs(100 * (third**2 + w))]


def turns(distance, size):
    """One pure turn for each pair of a list with this many numbers."""
    return [cmath.exp(1j * distance / 10000 ** (2 * p / size))
            for p in range(size // 2)]


def average_sum(distance, size):
    """The mean size of the partial sums: the height in Figure 2."""
    total, sizes = 0, []
    for turn in turns(distance, size):
        total += turn
        sizes.append(abs(total))
    return sum(sizes) / len(sizes)


def share(distance, size):
    """Dot product of two equal tokens, as a share of the value at 0."""
    return sum(turns(distance, size)).real / (size // 2)


if __name__ == "__main__":
    print("A load with a condenser beside it")
    for k in (20, 10, 5):
        print(f"  k = {k}")
        for name, z in shunted(100, 1 - 10j, 2 - 10j, k * 1j).items():
            print(f"    {name:3s}{arrow(z)}")
    print("Three wires, one pair loaded: current, V1, V2, V3")
    for line, load in ((0.1, 1), (0.1, -1j), (-0.1j, -1j), (-0.1j, 1)):
        row = three_wires(line, load)
        print("  " + "".join(f"{x:8.1f}" for x in row))
    print("Figure 2: distance, height for d = 128, share for equal tokens")
    for k in (0, 8, 51, 100, 183, 250):
        print(f"  {k:4d}{average_sum(k, 128):8.1f}{share(k, 128):8.2f}")
```

```text
A load with a condenser beside it
  k = 20
    E    67.2 (+1.00 +0.10 i)
    E'   33.8 (+0.98 -0.20 i)
    C     6.6 (+0.10 +1.00 i)
    C1    3.4 (+0.10 -1.00 i)
    C0    3.4 (+0.29 +0.96 i)
  k = 10
    E   100.0 (+0.98 +0.20 i)
    E'   19.7 (+0.10 -1.00 i)
    C     9.8 (+0.00 +1.00 i)
    C1   10.0 (+0.20 -0.98 i)
    C0    2.0 (+1.00 +0.00 i)
  k = 5
    E   337.0 (-0.06 +1.00 i)
    E'  357.6 (+0.34 -0.94 i)
    C    33.0 (-0.99 +0.13 i)
    C1   67.4 (+1.00 +0.06 i)
    C0   35.6 (+0.97 +0.25 i)
Three wires, one pair loaded: current, V1, V2, V3
      81.7    81.7    92.7    98.7
      89.1    89.1   104.9    89.3
      76.9    76.9    95.3    94.2
      94.1    94.1    86.1   109.6
Figure 2: distance, height for d = 128, share for equal tokens
     0    32.5    1.00
     8    19.8    0.71
    51    13.2    0.53
   100    10.2    0.48
   183    10.7    0.43
   250     6.5    0.31
```

Read three things from this.

The function `shunted` has no sine and no time in it. It would give the right answer for direct current too, with plain numbers put in.

The third block, k = 5, is the column that Steinmetz got wrong. The sizes of E and of C are his. The rest is new. In the block of the three wires, the first two numbers of each row are equal, as they must be for a load of 1 ohm. In his row 3 they were not.

The last block shows both sides of Part 10. The height falls from 32.5 to 6.5, which is what the paper calls the decay. The dot product of two equal tokens falls from 1 to 0.31.

**Your turn.** Problem 15 found solutions with a growth a that the paper passed over. Give the query the factor $$e^{-0.01m}$$ and the key the factor $$e^{0.01n}$$, for two equal tokens and lists of 128 numbers. Print the dot product, as a share of its value at 0, for (m, n) = (0, 0), (50, 0), (100, 0), (100, 50), (250, 0) and (1000, 0). Is it still true that only the distance counts? How does the decay compare with the table of problem 18?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
if __name__ == "__main__":
    print("Growth -0.01 for the query, +0.01 for the key")
    for m, n in ((0, 0), (50, 0), (100, 0), (100, 50), (250, 0), (1000, 0)):
        query = [turn * math.exp(-0.01 * m) for turn in turns(m, 128)]
        key = [turn * math.exp(0.01 * n) for turn in turns(n, 128)]
        dot = sum((q * k.conjugate()).real for q, k in zip(query, key)) / 64
        print(f"  m = {m:4d}  n = {n:3d}  dot product / 64 = {dot:.4f}")
```

```text
Growth -0.01 for the query, +0.01 for the key
  m =    0  n =   0  dot product / 64 = 1.0000
  m =   50  n =   0  dot product / 64 = 0.3313
  m =  100  n =   0  dot product / 64 = 0.1756
  m =  100  n =  50  dot product / 64 = 0.3313
  m =  250  n =   0  dot product / 64 = 0.0252
  m = 1000  n =   0  dot product / 64 = 0.0000
```

The positions (50, 0) and (100, 50) give the same value, so only the distance counts. The shares are those of problem 18, times $$e^{-0.01 \cdot \text{distance}}$$. At 100 that is $$0.48 \cdot 0.368 = 0.176$$. Now the decay is real, for every pair of tokens: the factor is there whatever the lists hold. The price is that the numbers of the key grow without limit along the text.

</details>
