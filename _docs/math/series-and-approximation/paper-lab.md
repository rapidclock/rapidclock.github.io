---
title: "Paper Lab 11: Series and Approximation. Einstein 1905 and Euler 1735"
description: "On three pages of 1905 Albert Einstein lets a body send out two flashes of light, keeps two account books, expands one root and throws away everything after the first term. What is left says that energy has mass. In 1735 Leonhard Euler treated a series as if it were a polynomial and found that the sum of the reciprocal squares knows about circles. You rebuild both by hand, ask what was neglected and what was never proved, find the slips of a printer of 1740 with a calculator, and close the gap in Euler's argument with the tools of this track."
kind: practice
level: Beginner
time: 9 h
math: true
prereqs:
  - /math/series-and-approximation/mixed-practice/
next:
  - /math/series-and-approximation/
---

This lab reads two very short papers. One has three pages, the other has twelve. Each of them rests on *one* line with a series.

They use this line in opposite ways. Einstein expands a root and keeps the first term. All the others go into the waste-paper basket, and the famous result stands in the one that he keeps. Euler expands a sine and needs *every* term. He compares them, one after the other, with a second form of the same function, and each comparison gives him the sum of a series that nobody could add up before.

So this is a lab about two questions that you should ask of every series in a paper. *What has been left out, and does it matter?* And: *is this step allowed?* Einstein's line looks careless and is exact. Euler's line looks like algebra and has a hole in it. You will find the hole, measure it and close it.

Every tool is from this stage: rearranged sums from [lesson 11.1](/math/series-and-approximation/infinite-series/), first orders from [lesson 11.4](/math/series-and-approximation/taylor-polynomials/), the series for roots, sines and arcsines from [lesson 11.5](/math/series-and-approximation/the-series-everyone-uses/), and corrections in powers of 1/N from [lesson 11.8](/math/series-and-approximation/stirling-and-asymptotic-formulas/). From earlier stages you need the zeros of a polynomial ([lesson 5.9](/math/advanced-algebra/polynomials-in-depth/)) and the sine of a complex number ([lesson 7.8](/math/complex-numbers/hyperbolic-functions/)).

Einstein's paper is Parts 1 to 5 and makes one or two sittings. Euler's is Parts 6 to 11 and makes two or three, with a good place to stop after Part 8.

## The papers

- Albert Einstein, "Ist die Trägheit eines Körpers von seinem Energieinhalt abhängig?", Annalen der Physik, fourth series, volume 18, 1905, pages 639 to 641. In English: "Does the inertia of a body depend on its energy content?"
- Leonhard Euler, "De summis serierum reciprocarum", Commentarii academiae scientiarum Petropolitanae, volume 7, pages 123 to 134. In English: "On the sums of series of reciprocals". It was read to the academy in Saint Petersburg in December 1735 and printed in 1740.

Einstein wrote in German and Euler in Latin. A sentence in quotation marks, or a quoted block, is the author's own, translated for this page from the print of 1905 or of 1740. Everything else is this page's wording, and the figures are drawn for this page. In Part 6 you also meet a number from an English translation of Euler's paper, and there this page says so.

What happened between 1736 and 1743, the letters and the second proof, is taken from an article by Paul Stäckel of 1907. He dug out a forgotten paper of Euler's and told its story.

You have met a neighbour of Einstein's paper before. The energy of motion that he uses is the one with which [lesson 8.3](/math/limits-and-continuity/computing-limits/) began. His page needs a small dictionary.

- **V** is the speed of light. Today everybody writes c. **v** is the speed at which one observer moves past the other.
- **(x, y, z)** is the first system: a laboratory in which the body is at rest. **(ξ, η, ζ)** is the second system. It glides along the x-axis at the speed v.
- **L** is an energy, the energy of the light that is sent out. A small **l** is the energy of any other piece of light.
- **E** is the energy of the body in the account book of the first system, **H** in the book of the second. The index 0 means before the flashes, 1 means after them.
- **K** is the energy of motion, **C** a constant.

Euler needs four signs.

- **p** is what we call π. (He writes: the perimeter of a circle whose diameter is 1.) **q** is a quarter of the full circle, so q = π/2.
- **s** is an arc, that is an angle in radians, and **y** is its sine.
- **1·2·3** is 3!. The sign for the factorial did not exist yet.
- **etc.** stands where we write three dots.

## The question

A body sends out light. Light has energy, so the body has less energy afterwards. Has it also less *mass*? Is it easier to push now? For almost everybody energy was one account and mass another, and each of them was in balance by itself. (A few physicists had already found that light shut up in a moving box resists a push, as if it had mass. But their factors did not agree, and they took it for a peculiarity of electricity and light.)

Einstein had finished his great paper on moving bodies in June. In September he sent three more pages, with a result that he calls "very interesting" in the first sentence. It follows from the first paper, he says, and it takes one page of algebra.

The second question had been famous for almost a century. What is

$$1 + \frac14 + \frac19 + \frac1{16} + \frac1{25} + \dots$$

*exactly*? That there is a value was clear. Good approximations were known. But every other series that people could add up gave a fraction, a logarithm or a piece of a circle, and for this one nobody knew what kind of number to look for.

## Part 1: One flash and two observers

Einstein builds on one principle:

> The laws by which the states of physical systems change do not depend on which of two coordinate systems, moving uniformly and in a straight line relative to each other, these changes of state are referred to.

In plain words: a train that glides evenly has the same physics inside as the station. From his earlier paper he takes a single formula. A piece of light has the energy l in the first system. Its direction makes the angle φ with the x-axis. Then an observer who glides along the x-axis at the speed v finds the energy

$$l^* = l\,\frac{1 - \frac vV\cos\varphi}{\sqrt{1 - \left(\frac vV\right)^2}}$$

You need not derive this. But you should know what it says before you use it.

**1.** Write b for v/V, the speed as a share of the speed of light.

- (a) Let b = 0.6. What does the moving observer find if the light flies in the direction in which the observer moves (φ = 0°)? If it comes from the front (φ = 180°)? If it flies at right angles (φ = 90°)?
- (b) Show that for φ = 180° the factor is $$\sqrt{\tfrac{1+b}{1-b}}$$. Where have you met it?
- (c) Expand the factor for small b, up to b². Which term depends on the direction, and which does not?
- (d) Is there a direction in which the observer finds *no* change at all? Find it for b = 0.6. Then find it for small b. Why is it not the right angle?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The root is √(1 − 0.36) = 0.8. So the factors are 0.4/0.8 = 0.5, then 1.6/0.8 = 2, and 1/0.8 = 1.25. Whoever runs away from the light gets half of the energy, whoever runs towards it gets double.

(b) 1 − b² = (1 − b)(1 + b). So

$$\frac{1 + b}{\sqrt{(1-b)(1+b)}} = \sqrt{\frac{1+b}{1-b}}$$

That is the factor for the *pitch* of light in Example 2 of lesson 11.4. Energy and pitch change in the same way.

(c) One divided by the root is 1 + b²/2 + …, so the factor is

$$1 - b\cos\varphi + \tfrac12\,b^2 + \dots$$

The first order depends on the direction. The term b²/2 is the same for all directions. Keep that in mind. It is the whole secret of the paper.

(d) The factor is 1 if 1 − b cos φ = √(1 − b²). So

$$\cos\varphi = \frac{1 - \sqrt{1 - b^2}}{b}$$

For b = 0.6 that is 0.2/0.6 = ⅓, and φ = 70.5°. For small b the top is b²/2, so cos φ is about b/2. The angle is a little less than 90°. At the right angle itself the first-order term is gone, but b²/2 is still there and makes the energy larger. To make up for it the observer has to run away from the light a little.

**Check.** Put cos φ = ⅓ into the formula: (1 − 0.2)/0.8 = 1 ✓.

**Answer:** (a) 0.5, 2 and 1.25. (b) The factor of the pitch, lesson 11.4. (c) 1 − b cos φ + b²/2; only the first order knows the direction. (d) 70.5°; for small b the cosine is about b/2.

</details>

## Part 2: Two flashes and two account books

Now a body rests in the first system. It sends out light of the energy L/2 in the direction φ, and at the same moment "an equal quantity of light in the opposite direction". It stays at rest. Then he writes down the balance of energy, once in each system:

$$\begin{aligned} E_0 &= E_1 + \frac L2 + \frac L2 \\[4pt] H_0 &= H_1 + \frac{L}{\sqrt{1 - \left(\frac vV\right)^2}} \end{aligned}$$

{% include figure.html name="lab11-flashes" caption="The same two flashes, seen from the body and from a system that glides past at six tenths of the speed of light. The length of an arrow is the energy of the flash. Together it is more in the second picture than in the first." %}

**2.** Follow the second line.

- (a) Write down what the two flashes bring in the second system, each with its own factor, and add them. What becomes of the angle φ?
- (b) Test it with L = 2, b = 0.6 and φ = 0°.
- (c) Why *two* flashes? What would be harder with one?
- (d) To first order in b, how much energy do the two flashes have in the second system? Why does the paper not stop there?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The second flash has the angle φ + 180°, and its cosine is −cos φ. So

$$\begin{aligned} & \frac L2\cdot\frac{(1 - b\cos\varphi) + (1 + b\cos\varphi)}{\sqrt{1 - b^2}} \\[4pt] &\quad = \frac{L}{\sqrt{1 - b^2}} \end{aligned}$$

The angle cancels. What one flash loses by its direction, the other one gains.

(b) The flashes have L/2 = 1 each in the first system. In the second they have 0.5 and 2, together 2.5. The formula: 2/0.8 = 2.5 ✓.

(c) A single flash pushes the body back, as a shot pushes back a rifle. Then the body would move in the first system, and you would have to know its mass and its speed before you could write down the balance. Two equal flashes push from both sides. The body stays where it is, and the first line of the balance needs nothing but L. *A good experiment, even one in the head, is built so that the unknown things cancel.*

(d) To first order it is L · (1 − b cos φ + 1 + b cos φ)/2 = L, the same as in the first system. The first order has nothing to say. You met such a case in Example 3 of lesson 11.4, the courier in the wind. When the first order cancels, the second one is not a detail. It is the answer.

**Check.** At right angles both flashes have the factor 1.25, and 1.25 + 1.25 = 2.5 as well ✓.

**Answer:** (a) It cancels. (b) 2.5 on both ways. (c) The body stays at rest. (d) L; the effect begins with the second order.

</details>

He subtracts the two lines:

$$\begin{aligned} & (H_0 - E_0) - (H_1 - E_1) \\[4pt] &\quad = L\left\{\frac{1}{\sqrt{1 - \left(\frac vV\right)^2}} - 1\right\} \end{aligned}$$

And now comes the thought of the paper. What is H − E? It is the energy of *one* body, written into two books. In one book the body is at rest, in the other it flies past at the speed v. So the difference is its energy of motion. Or nearly so:

> So it is clear that the difference H − E can differ from the kinetic energy K of the body in relation to the other system only by an additive constant C, which depends on the choice of the arbitrary additive constants of the energies H and E.

**3.** Energy has no natural zero. You may count the height of a stone from the table or from the floor. Test whether this spoils the argument.

- (a) Take L = 2 and b = 0.6. The first book says E₀ = 100. The second says H₀ = 137. Work out E₁, H₁ and both differences H − E.
- (b) Another bookkeeper counts all energies of the second system from a zero that lies 50 lower. What do the books say now? What stays the same?
- (c) Can you find K₀ itself from these numbers?
- (d) He writes that "C does not change during the emission of light". What would go wrong if it did?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) E₁ = 98 and H₁ = 137 − 2.5 = 134.5. The differences are 37 before and 36.5 after. The body has lost 0.5 of its energy of motion.

(b) Then H₀ = 187 and H₁ = 184.5, and the differences are 87 and 86.5. Both are larger by 50. Their difference is still 0.5.

(c) No. K₀ + C = 37, and nobody has told you C. You only know that K₀ − K₁ = 0.5. That is all that he needs.

(d) Then a part of the 0.5 could come from the change of C, and nothing would follow about the motion. C is the choice of two zeros, one for each book. Somebody makes this choice once, and a flash of light does not change it.

{% include figure.html name="lab11-books" caption="Before and after the flashes. The tall columns are the energy in the second book, the short ones in the first. What a tall column has more is the energy of motion plus a constant, and this surplus gets smaller by a half. (The heights are not to scale.)" %}

**Check.** 2 · (1.25 − 1) = 0.5 ✓.

**Answer:** (a) 98, 134.5; 37 and 36.5. (b) 187, 184.5; the difference 0.5 stays. (c) No. (d) K₀ − K₁ would no longer be known.

</details>

So the body has lost energy of motion. But it has *not become slower*. In the first system it is still at rest, and so it flies past the second one at the same speed v as before. Think about this for a minute before you read on. What else can become smaller in ½mv²?

## Part 3: The line with the series

This is the last formula of the paper but one:

$$K_0 - K_1 = L\left\{\frac{1}{\sqrt{1 - \left(\frac vV\right)^2}} - 1\right\}$$

> The kinetic energy of the body in relation to (ξ, η, ζ) decreases as a result of the emission of light, and by an amount that does not depend on the qualities of the body.

And then:

> Neglecting quantities of the fourth and higher order we can put

$$K_0 - K_1 = \frac{L}{V^2}\,\frac{v^2}{2}$$

**4.** Do the expansion that he does not show.

- (a) Expand the curly bracket in powers of b = v/V, up to b⁶. Use the series of $$(1 - u)^{-1/2}$$.
- (b) "Of the fourth order": in *which* quantity? What has to be small here, and compared with what?
- (c) How large is what he throws away, as a share of what he keeps? Give a formula, and use it for the Earth on its way round the Sun (30 kilometres a second) and for a tenth of the speed of light.
- (d) Up to which speed is the short formula right to one per cent? Compare with b = 0.6, where the bracket is exactly 0.25.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) From lesson 11.5: $$(1-u)^{-1/2} = 1 + \tfrac12u + \tfrac38u^2 + \tfrac5{16}u^3 + \dots$$ With u = b², and without the 1:

$$\tfrac12\,b^2 + \tfrac38\,b^4 + \tfrac5{16}\,b^6 + \dots$$

(b) In v/V. The speed itself has a unit, and a thing with a unit is never small or large by itself. 30 kilometres a second is enormous for a train and nothing for light.

(c) The quotient of the second term and the first is ¾b². For the Earth b = 30/300,000 = 0.0001, and the share is 7.5 · 10⁻⁹. For b = 0.1 it is 0.0075, so three quarters of a per cent.

(d) ¾b² = 0.01 gives b = 0.115, about 35,000 kilometres a second. At b = 0.6 the short formula gives 0.18 instead of 0.25. With the next term it is 0.2286. All terms are positive, so the short formula is always too small.

**Check.** For b = 0.1 the bracket is 1/√0.99 − 1 = 0.0050378, and the two terms give 0.005 + 0.0000375 = 0.0050375 ✓.

**Answer:** (a) ½b² + ⅜b⁴ + (5/16)b⁶ + … (b) In v/V. (c) ¾b²; 7.5 · 10⁻⁹ and 0.75 per cent. (d) Up to 0.115 of the speed of light.

</details>

{% include figure.html name="lab11-bracket" caption="The curly bracket and its first two approximations. At the left end all three are one line, and only this end is needed for the result." %}

"From this equation it follows immediately", he writes:

> If a body gives off the energy L in the form of radiation, its mass becomes smaller by L/V².

**5.** Make the step yourself, and then look at it twice.

- (a) Compare the equation with K = ½mv², once with the mass m₀ and once with m₁.
- (b) A reader says: "He has neglected something on the way. So the mass changes only *approximately* by L/V²." What do you answer? How do you find the mass of a body from its energy of motion, if you may choose the speed?
- (c) In the first paper of 1905 he had found that the energy of motion of an electron is not ½mv², but mV² times the same curly bracket. On page 641 he says that K₀ − K₁ depends on the speed "just as the kinetic energy of the electron" does. Do the step with this formula. What is neglected now?
- (d) So why did he use the approximation at all?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) ½m₀v² − ½m₁v² = ½(L/V²)v². So m₀ − m₁ = L/V². The speed is the same before and after, and what has become smaller is the mass.

(b) The mass is what stands before ½v² when v is very small. That is how you measure it: push gently. So

$$m_0 - m_1 = \lim_{v\to0}\frac{K_0 - K_1}{\tfrac12v^2} = \frac{L}{V^2}$$

and in this limit all the neglected terms vanish, for they carry b² and more. The result is exact. He does not throw away a part of the answer. He throws away what belongs to another question, to the energy at *high* speed. *The first coefficient of a series is not an approximation. It is a limit.*

(c) (m₀ − m₁)V² · {…} = L · {…}. The bracket is the same on both sides and cancels. So m₀ − m₁ = L/V², for every speed, and nothing is neglected.

(d) We do not know. A good guess: the formula for the electron was three months old, and hardly anybody had read it. ½mv² was two centuries old. With the series he needs only what every reader believes already. An argument is stronger when it asks for less.

**Check.** With the numbers of Problem 3: K₀ − K₁ = 0.5 = (m₀ − m₁) · V² · 0.25. So (m₀ − m₁)V² = 2 = L ✓. The short formula would give 0.5 = (m₀ − m₁) · V² · 0.18, that is 2.78. At six tenths of the speed of light you may not use it.

**Answer:** (a) m₀ − m₁ = L/V². (b) The mass is a limit for v → 0, so the result is exact. (c) The bracket cancels, nothing is neglected. (d) Because every reader trusted ½mv².

</details>

## Part 4: The same result by another road

A result of this size should not hang on one thread. Here is a second one. It is not in this paper. Einstein published a version of it forty-one years later.

It uses *momentum*. The momentum of a body is its mass times its speed, with a direction, and the momentum of everything together never changes. Light has momentum too. Maxwell had calculated it, and in 1900 it had been measured: light of the energy l carries the momentum l/V in the direction in which it flies.

**6.** Take the two flashes along the x-axis, one forwards and one backwards. Look at everything from the second system. There the body flies *backwards* at the speed v.

- (a) What are the energies of the two flashes in this system? Which of them flies in the same direction as the body?
- (b) How much momentum do they carry away together, and in which direction?
- (c) The body has lost this momentum. It has not changed its speed. So what has changed, and by how much? Work to first order in b.
- (d) Now go through it without any neglect. The momentum of a fast body is $$mv/\sqrt{1 - b^2}$$.
- (e) Compare the two roads. In which order of b does the energy show the effect, and in which the momentum?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The forward flash has (L/2)(1 − b)/√(1 − b²), the backward one (L/2)(1 + b)/√(1 − b²). The backward flash flies with the body, and it is the stronger one.

(b) The difference of the energies, divided by V, points backwards:

$$\frac{1}{V}\cdot\frac L2\cdot\frac{(1 + b) - (1 - b)}{\sqrt{1 - b^2}} = \frac{L\,b}{V\sqrt{1 - b^2}}$$

And b/V = v/V². To first order it is (L/V²) · v, in the direction in which the body flies.

(c) The momentum was m₀v and is now m₁v. So (m₀ − m₁)v = (L/V²)v, and the mass has become smaller by L/V².

(d) (m₀ − m₁)v/√(1 − b²) = (L/V²)v/√(1 − b²). The root cancels. Again it is exact.

(e) In the energy the first order cancels, and the second one carries the result. In the momentum the zeroth order cancels, and the first one carries it. It is the same small term b cos φ of Problem 1. For the energy the two flashes are *added* and it drops out. For the momentum they are *subtracted*, because they fly in opposite directions, and it is the only thing that is left.

**Check.** L = 2, b = 0.6, V = 1: the flashes have 0.5 and 2, so the momentum is 1.5. The formula: 2 · 0.6/0.8 = 1.5 ✓.

**Answer:** (a) (L/2)(1 ∓ b)/√(1 − b²); the backward one. (b) (L/V²)v/√(1 − b²), backwards. (c) The mass, by L/V². (d) The same, exactly. (e) Second order in the energy, first order in the momentum.

</details>

Nothing in the body has broken or burnt. It has only sent out light, and it is lighter. In the last sentence he says it the other way round:

> If the theory corresponds to the facts, radiation carries inertia between the bodies that emit it and those that absorb it.

## Part 5: How much is it?

Now he takes the step that made the paper famous. The light is only an example, he says. It cannot matter into what the energy goes.

> The mass of a body is a measure of its energy content; if the energy changes by L, the mass changes in the same sense by L/9 · 10²⁰, when the energy is measured in ergs and the mass in grams.

**7.** An erg is a ten-millionth of a joule, or 1 gram · centimetre² / second².

- (a) He means L divided by (9 · 10²⁰). Where does this number come from? Check the units. The exact speed of light is 2.99792458 · 10¹⁰ centimetres a second. How good is his number?
- (b) The battery of a phone holds 15 watt-hours. How much lighter is the phone when the battery is empty?
- (c) A litre of water is heated from 20 °C to 100 °C. How much heavier does it get? (It takes 4,186 joules per degree.)
- (d) Turn it round. How much energy belongs to one gram? How many households does it supply for a year, at 3,500 kilowatt-hours each?
- (e) The Sun gives off 3.83 · 10²⁶ joules every second. How much mass is that? Its mass is 2 · 10³⁰ kilograms, and it shines for about ten billion years. Which share does it lose by shining?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) V = 3 · 10¹⁰ centimetres a second, squared 9 · 10²⁰ cm²/s². Erg divided by that is gram ✓. The exact square is 8.98755 · 10²⁰, so his number is too large by 0.14 per cent.

In joules and kilograms the divisor is 9 · 10¹⁶.

(b) 15 · 3,600 = 54,000 joules. Divided by 9 · 10¹⁶ that is 6 · 10⁻¹³ kilograms, or 0.6 millionths of a milligram. A grain of dust with the side of a hundredth of a millimetre weighs three times as much.

(c) 4,186 · 80 = 335,000 joules, so 3.7 · 10⁻¹² kilograms. In a litre of water that is one part in 270 billion.

(d) 9 · 10²⁰ ergs are 9 · 10¹³ joules, or 25 million kilowatt-hours. That is enough for about 7,000 households.

(e) 3.83 · 10²⁶/(9 · 10¹⁶) = 4.3 · 10⁹ kilograms, so four million tonnes in every second. Ten billion years have 3.16 · 10¹⁷ seconds. In this time it is 1.3 · 10²⁷ kilograms, and that is 0.07 per cent of the Sun. It will not shrink away by shining.

**Check.** (d) backwards: 7,143 · 3,500 kilowatt-hours = 25 million ✓.

**Answer:** (a) It is V² in cm²/s²; 0.14 per cent too large. (b) 6 · 10⁻¹³ kilograms. (c) 3.7 · 10⁻¹² kilograms. (d) 25 million kilowatt-hours, about 7,000 households. (e) 4.3 million tonnes; 0.07 per cent.

</details>

The numbers explain why nobody had noticed. Einstein saw this, and he looked for a place where the effect might be large enough:

> It is not impossible that with bodies whose energy content is variable to a high degree (for example with radium salts) a test of the theory will succeed.

**8.** Two years before, Pierre Curie and Albert Laborde had found that one gram of radium gives off about 100 calories of heat every hour, day and night, and does not get weaker within months. One calorie is 4.184 · 10⁷ ergs.

- (a) How much mass does this heat carry away from one gram in a year?
- (b) How long would you have to wait for a millionth of a gram?
- (c) What else might spoil such a weighing? (Radium turns into other elements, and one of them is a gas.)
- (d) In 2005 Simon Rainville and colleagues did the test in another way. They weighed single atoms before and after they had swallowed a neutron, and measured the energy of the gamma rays that came out. They found $$1 - \Delta m\,c^2/E = (-1.4 \pm 4.4)\cdot10^{-7}$$. What does this sentence say? Does it *prove* that E = mc² is exact?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A year has 8,766 hours. 100 · 4.184 · 10⁷ · 8,766 = 3.67 · 10¹³ ergs. Divided by 9 · 10²⁰ that is 4.1 · 10⁻⁸ grams.

(b) 10⁻⁶/(4.1 · 10⁻⁸), so about 25 years.

(c) If the gas escapes, the radium loses mass in the ordinary way, and much more of it. You would have to keep everything in a sealed glass, and you would have to weigh this glass to a few parts in a hundred million, over years. The idea was right, and the method was hopeless with the balances of 1905. (He did write "not impossible", and not "easy".)

(d) If the formula is right, the left side is 0. The measured value is −1.4, with an uncertainty of 4.4, both in units of 10⁻⁷. So 0 lies well inside. A measurement can never prove that something is exact. It says: *if there is a deviation at all, it is not larger than about half a millionth.* That is what a confirmed law looks like.

{% include figure.html name="lab11-scale" caption="How much mass goes with the energy, on a scale where each step to the right is a factor of a thousand. In daily life the effect sits below everything that a balance can feel. The heat of a large power station weighs about a kilogram a year." %}

**Check.** 4.1 · 10⁻⁸ · 25 = 1.0 · 10⁻⁶ ✓.

**Answer:** (a) 4.1 · 10⁻⁸ grams. (b) About 25 years. (c) Lost gas, and the precision of the balance. (d) No deviation larger than a few parts in ten million; that is a strong test and no proof.

</details>

Have you noticed what is *missing* from these three pages? The equation E = mc². It is not there. There is a sentence in words, and there is L/V². The formula on the T-shirts is a later summary of it, in other letters. If you know only the summary, you may think that it is about bombs, or about matter that turns into energy. The paper is about a lamp, and it says that energy *has* mass, all the time, whether it is in a battery, in hot water or on its way through empty space.

This is the end of the first paper, and a good place for a break.

## Part 6: What Euler knew before he knew

Euler had tried for years. "I too", he writes, "have pursued these series diligently, and often", and all he had won were approximations. Then:

> But recently I was led, quite unexpectedly, to an elegant expression for the sum of this series 1 + ¼ + ⅑ + 1/16 + etc., which depends on the quadrature of the circle.

Six times the sum, he says, is the square of p. And he adds at once why he believes it. Shortly before he had found the sum *approximately*, by quite another method:

$$1.6449340668482264364$$

"If from six times this number the square root is taken, there comes out indeed the number"

$$3.141592653589793238$$

Nineteen digits after the point. That is not luck. But how does somebody find nineteen digits in 1735, without a machine?

**9.** Not by adding. After N terms the missing tail is about 1/N, so nineteen digits would take ten million million million terms. Find the tail instead. Call it t(N).

- (a) Why is t(N − 1) − t(N) = 1/N²?
- (b) Try $$t(N) = \frac1N + \frac a{N^2} + \frac b{N^3} + \frac c{N^4} + \frac d{N^5}$$. Put it into (a), expand everything in powers of 1/N and find a and b. (Then c = 0 and d = −1/30 come out in the same way.)
- (c) The first ten terms add up to 1.549767731167. Correct this with the tail. How many digits of the sum do you get from ten terms?
- (d) The English translation of this paper that most people read, by Jordan Bell, gives the first number as 1.644934066842264364. The Latin print has the number above. One of the two has lost a digit. Which one, and which digit? You need only your result from (c) and two more corrections, + 1/(42N⁷) and − 1/(30N⁹).
- (e) The next numbers in the row −½, 1/6, 0, −1/30 are 0, 1/42, 0, −1/30, 0, 5/66, 0, −691/2730, 0, 7/6. What will happen to this series if you go on and on with N = 10?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The tail after N − 1 terms has one term more than the tail after N terms, and this one is 1/N².

(b) You need the expansions of 1/(N − 1) and its powers (lesson 11.5):

$$\begin{aligned} \frac{1}{N-1} &= \frac1N + \frac1{N^2} + \frac1{N^3} + \frac1{N^4} + \dots \\[4pt] \frac{1}{(N-1)^2} &= \frac1{N^2} + \frac2{N^3} + \frac3{N^4} + \dots \\[4pt] \frac{1}{(N-1)^3} &= \frac1{N^3} + \frac3{N^4} + \dots \end{aligned}$$

Now compare the coefficients in t(N − 1) − t(N) = 1/N².

- 1/N²: 1 = 1. That is why the tail begins with 1/N.
- 1/N³: 1 + 2a = 0, so a = −½.
- 1/N⁴: 1 + 3a + 3b = 0, so b = ⅙.

(c) With N = 10 the corrections are 0.1, then −0.005, then +0.000166666667, then −0.000000333333. Together with the ten terms:

$$1.644934064501$$

Seven digits behind the point are right, from ten terms. With the next one, 1/(42 · 10⁷) = 0.000000002381, it is 1.644934066882, and one more, −0.000000000033, gives 1.644934066849. That is eleven digits behind the point.

(d) Your number has …066849. The print has …066848, the translation …066842. So the print is right, and in the translation the digit 8 behind 06684 is missing. Everything behind it has moved up one place. With the shorter number the root would be 3.14159265358**4**, and Euler would have been wrong in the twelfth digit. (Check a number *yourself* before you copy it. It took you ten terms.)

(e) They get smaller at first and then grow like factorials. So the series has no value. It is one of the useful series without a value from lesson 11.8, and you stop at the smallest term. With N = 10 that is far away. It would give about 26 digits, more than Euler needed.

**Check.** π²/6 = 1.644934066848… ✓.

**Answer:** (a) One term more, 1/N². (b) a = −½, b = ⅙. (c) Behind the point seven digits with four corrections, eleven with six. (d) The translation, the 8 in the twelfth place. (e) It gets better, then worse; stop at the smallest term.

</details>

So Euler had the value first and the reason afterwards. Daniel Bernoulli noticed it at once. In September 1736 he wrote to Euler that the theorem was "very remarkable. You will without doubt have come to it a posteriori. I should like to see the solution from you."

## Part 7: Read a polynomial from its zeros

Here is the idea. A polynomial is known as soon as you know *all* its zeros, each as often as it counts, and one more value. If the zeros are A, B, C, and the value at s = 0 is 1, it must be

$$\left(1 - \frac sA\right)\left(1 - \frac sB\right)\left(1 - \frac sC\right)$$

Multiply out, and you see the zeros again in every coefficient. For example, minus the coefficient of s is 1/A + 1/B + 1/C. *A sum of reciprocals stands in the polynomial, and you can read it without knowing a single zero.*

Euler now takes the sine. It has a series, "and it has infinitely many dimensions, and so it is no wonder if this equation contains innumerable simple factors". He treats it as a polynomial of endless degree.

**10.** First the honest case, with three factors.

- (a) Multiply out (1 − s/2)(1 − s/3)(1 − s/6). Read off the sum of ½, ⅓ and ⅙.
- (b) Let a, b, c, … be any numbers. Call their sum α, and the sum of all products of *two different* ones β. Show that the sum of the squares is α² − 2β. Test it with (a).
- (c) For the higher powers he gives a ladder. P is the sum of the numbers, Q of the squares, R of the cubes, S of the fourth powers, and γ, δ are the sums of the products of three and of four. In the print it reads

$$\begin{aligned} & P = \alpha; \quad Q = P\alpha - 2\beta \\[4pt] & R = Q\alpha - P\beta + 3\gamma \\[4pt] & S = R\alpha - Q\beta + P\gamma + 4\delta \end{aligned}$$

One sign in it is wrong. Find it by testing four numbers, all equal to 1.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 1 − s + (11/36)s² − s³/36. The sum of the reciprocals is 1 ✓.

(b) Square a + b + c + …. You get each square once and each product of two different numbers twice. So α² = (sum of the squares) + 2β. Here α = 1 and β = 1/6 + 1/12 + 1/18 = 11/36. So the squares give 1 − 22/36 = 14/36. Directly: ¼ + ⅑ + 1/36 = 14/36 ✓.

(c) For four ones: α = 4. There are 6 pairs, so β = 6. There are 4 triples, γ = 4. There is one product of all four, δ = 1. P, Q, R and S must all be 4.

- Q = 16 − 12 = 4 ✓.
- R = 16 − 24 + 12 = 4 ✓.
- S = 16 − 24 + 16 **+** 4 = 12. With −4 it is 4 ✓.

So the last sign must be a minus. On page 132 the print has it right.

**Check.** The long form of S, a few lines earlier in the print, ends with −4δ ✓.

**Answer:** (a) The sum is 1. (b) 7/18 on both ways. (c) It must be −4δ.

</details>

A test with ones takes a minute, and it checks a formula of any length. Remember it for the next long formula that you copy.

## Part 8: All arcs with the same sine

He takes a fixed number y and asks: for which arcs s is sin s = y? Written as an equation with the value 1 at s = 0:

$$\begin{aligned} 0 = {} & 1 - \frac sy + \frac{s^3}{1\cdot2\cdot3\,y} \\[4pt] & - \frac{s^5}{1\cdot2\cdot3\cdot4\cdot5\,y} + \text{etc.} \end{aligned}$$

If A is the smallest arc, the others are p − A, 2p + A, 3p − A and so on, and on the other side −p − A, −2p + A, −3p − A and so on.

{% include figure.html name="lab11-arcs" caption="The arcs with the same sine, here for y = 0.71. Each crossing is a zero of Euler's equation. If the level is raised to 1, the crossings melt together in pairs." %}

> If now all roots of this equation, or all arcs with the same sine y, are A, B, C, D, E etc., then the factors will also be all these quantities, 1 − s/A, 1 − s/B, 1 − s/C, 1 − s/D etc.

So the sum of all 1/A is 1/y. And since there is no term with s², β = 0, and the sum of all 1/A² is 1/y².

**11.** Take y = 1.

- (a) Which arcs have the sine 1? Why does each of them count twice?
- (b) Which series follows from "the sum of all 1/A is 1"?
- (c) Which series follows from the squares?
- (d) You now have the sum of 1/n² over the *odd* n. Get the sum over all n from it.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) π/2, 5π/2, 9π/2, … and −3π/2, −7π/2, … At these places the curve only touches the height 1. For a level just below 1 there are two crossings close together, A and π − A. If the level rises to 1, they meet. A place where a curve touches is a double zero (lesson 5.9), and it gives two factors.

(b) The reciprocals are 2/π, −2/(3π), 2/(5π), … , each twice:

$$\frac4\pi\left(1 - \frac13 + \frac15 - \frac17 + \dots\right) = 1$$

So the bracket is π/4.

(c) The squares lose the signs:

$$2\cdot\frac{4}{\pi^2}\left(1 + \frac19 + \frac1{25} + \frac1{49} + \dots\right) = 1$$

So this bracket is π²/8.

(d) Call the full sum S. The even n give ¼ + 1/16 + 1/36 + … = S/4. So S − S/4 = π²/8, and S = (4/3)(π²/8) = π²/6.

**Check.** The first ten odd squares give 1.2087. The tail is about 1/(4 · 10) = 0.025. Together 1.2337, and π²/8 = 1.2337 ✓.

**Answer:** (a) π/2 + 2πk; the curve touches there. (b) 1 − ⅓ + ⅕ − … = π/4. (c) 1 + 1/9 + 1/25 + … = π²/8. (d) π²/6.

</details>

There it is. In (b) an old friend has appeared, the series of Leibniz, which you proved in lesson 11.3. Euler is delighted:

> From this a strong support of the method shines out, if it should perhaps seem to somebody not certain enough, so that one must not doubt at all the rest that will be derived from it.

Listen to the tone. He knows that something is missing. We come to it in Part 10. But there is a trap already here, and he walks past it without a word.

**12.** In (b) of the last problem he adds the reciprocals in a certain order, by their size.

- (a) Finitely many factors may be written in any order. Suppose that endlessly many may too, and take the reciprocals in another order: always *two* of the positive ones and then one of the negative ones, so 1 + ⅕ − ⅓ + 1/9 + 1/13 − 1/7 + …. Use the method of lesson 11.1 to find its sum. What would "the sum of all 1/A" be then?
- (b) So for which order is Euler's statement true? Can you give a reason, and not only a taste?
- (c) Is the result for the squares in danger too?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) After n rounds you have the first 2n positive terms and the first n negative ones. That is the old sum with n of each, plus the positive terms from number n + 1 to 2n:

$$\frac{1}{4n+1} + \frac{1}{4n+5} + \dots + \frac{1}{8n-3} \to \tfrac14\ln2$$

So the new sum is π/4 + 0.1733 = 0.9587 instead of 0.7854. "The sum of all 1/A" would be 1.22 and not 1. If you took all the positive ones first, it would have no value at all.

(b) For the order by size. Cut the sine off after many terms, and it is a true polynomial with finitely many zeros. If you want to compare it with the endless product, you have to take the zeros inside a window −R < s < R and let the window grow *evenly to both sides*. Whoever takes two on the right for one on the left has a lopsided window. And the endless *product* notices it as well. Take logarithms: ln(1 − s/A) = −s/A − s²/(2A²) − …. The sums of the squares and of all higher powers do not depend on the order. But the first part is −s in one order and −1.22s in the other. So the lopsided product is not Euler's function. It is this function times $$e^{-0.22s}$$. It has the same zeros and the same value at 0, and it is another function. In Part 10 you will meet such an impostor again.

(c) No. The squares are positive, their sum is finite, and then the order is free (lesson 11.1).

**Check.** 100,000 rounds by machine give 0.95868 ✓.

**Answer:** (a) 0.9587, and the sum of the 1/A would be 1.22. (b) For windows that grow evenly on both sides. (c) No, that sum converges absolutely.

</details>

*In a sum without absolute convergence "all" is not a complete instruction.* You must say in which order. A paper that does not say it leaves you a piece of work.

**13.** He goes on with other levels y. Here the printer of 1740 had trouble. Find the errors.

- (a) y = 1/√2. The smallest arc is π/4. Write down the first eight reciprocals by size, with signs. Which series has the sum π/(2√2)?
- (b) The print has this series as 1 + ⅓ − ⅕ − 1/7 − 1/9 − 1/11 and so on. What is wrong? Show it with numbers alone, without any theory.
- (c) y = √3/2. The print has $$1 + \tfrac12 - \tfrac14 - \tfrac15 + \tfrac17 - \tfrac18 - \tfrac1{10} - \tfrac1{11} + \text{etc.}$$, with the sum 2p/(3√3). One sign is wrong. Which?
- (d) For the fourth powers with y = 1 he finds that S = ⅓. The print says that this S is $$\tfrac{2}{p^4}$$ times (1 + 1/3⁴ + 1/5⁴ + etc.). The bracket is 1.0147. Can that be? Which letter should stand there?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The arcs are π/4, 3π/4, then −5π/4, −7π/4, then 9π/4, 11π/4, then −13π/4, −15π/4. Take 4/π out:

$$\begin{aligned} & 1 + \frac13 - \frac15 - \frac17 \\[4pt] &\quad + \frac19 + \frac1{11} - \frac1{13} - \frac1{15} + \dots \end{aligned}$$

And (4/π) times this is 1/y = √2. So the sum is √2 π/4 = π/(2√2) = 1.1107.

(b) With the signs of (a) the partial sums after 6, 8, 10 and 12 terms are 1.1925, 1.0489, 1.1604 and 1.0693. They swing around 1.11. With minus signs before 1/9 and 1/11 every later sum is lower by 2(1/9 + 1/11) = 0.404, so it would swing around 0.71. The two minus signs must be plus signs. (Two lines earlier the print has them right.)

(c) The arcs are π/3, 2π/3, −4π/3, −5π/3, 7π/3, 8π/3, … So the signs come in pairs, and the one before ⅛ must be a plus. Here too the line before has it right.

(d) 2 · 1.0147/97.41 = 0.0208. That is not ⅓. With q = π/2 instead of p: q⁴ = 6.088, and 2 · 1.0147/6.088 = 0.3333 ✓. The letter must be q.

**Check.** The sum in (c) is 2π/(3√3) = 1.2092. After 10 and 12 terms you have 1.2753 and 1.1540, with the mean 1.215 ✓.

**Answer:** (a) 1 + ⅓ − ⅕ − 1/7 + 1/9 + 1/11 − …. (b) The signs of 1/9 and 1/11. (c) The sign of ⅛. (d) No; q instead of p.

</details>

None of these slips has done any harm. Euler did not calculate with the printed lines. But whoever learns from the paper line by line stumbles at each of them. If a line in a paper does not come out, first suspect yourself. Then put numbers in. Then you may suspect the printer.

Here the first half of the paper ends, and this is a good place for a break.

## Part 9: The sine as a product

For y = 0 the method fails, because y stands in the denominators. So he takes the series of the sine itself, divides it by s to get rid of the zero at 0, and what is left has the value 1 at s = 0:

$$0 = 1 - \frac{s^2}{1\cdot2\cdot3} + \frac{s^4}{1\cdot2\cdot3\cdot4\cdot5} - \text{etc.}$$

Its zeros are p, −p, 2p, −2p, 3p, −3p and so on. The two factors of each pair melt into one, and the result is among the most beautiful formulas that there are:

$$\begin{aligned} \frac{\sin s}{s} = {} & \left(1 - \frac{s^2}{\pi^2}\right)\left(1 - \frac{s^2}{4\pi^2}\right) \\[4pt] & \cdot\left(1 - \frac{s^2}{9\pi^2}\right)\cdots \end{aligned}$$

{% include figure.html name="lab11-product" caption="The sine divided by its angle, drawn thick, and the product after one, three and ten factors. Each new factor nails the curve to the axis at one more place." %}

**14.** Think of s² as the unknown, and use the ladder of Problem 10.

- (a) Compare the coefficients of s². What is 1 + ¼ + 1/9 + …?
- (b) Now α = 1/3!, β = 1/5!, γ = 1/7!. Find Q and with it the sum of all 1/n⁴. In lab 10 this number belonged to Planck.
- (c) Find R and the sum of all 1/n⁶.
- (d) What about 1 + 1/8 + 1/27 + 1/64 + …? Look at what the zeros do to the *third* powers, once for y = 0 and once for y = 1, where R = ½.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) On the left −1/6. On the right minus the sum of all 1/(n²π²). So the sum of all 1/n² is π²/6, now in a single line.

(b) Q = α² − 2β = 1/36 − 1/60 = 1/90. This is the sum of all 1/(n⁴π⁴). So the sum of all 1/n⁴ is π⁴/90 = 1.0823. That is the number that you needed for the glow of a hot body.

(c) R = Qα − Pβ + 3γ = 1/540 − 1/720 + 1/1680 = 1/945. So the sum of all 1/n⁶ is π⁶/945 = 1.0173.

(d) With y = 0 the zeros come in pairs nπ and −nπ. In the third powers they cancel, and you get 0 = 0. That is true and says nothing. With y = 1 the zeros on the left are −3π/2, −7π/2, … and their third powers are negative:

$$1 - \frac1{27} + \frac1{125} - \dots = \frac{\pi^3}{32}$$

It is a nice sum and not the one that was asked for. He sees this himself: with odd exponents "the signs of the terms alternate, but with even powers they are equal; and this is the reason why the sum of this general series … can be shown only in those cases in which n is an even number". For the cubes nobody has found such a formula to this day.

**Check.** 1 + 1/16 + 1/81 + 1/256 = 1.0788, and the tail is about 1/(3 · 4.5³) = 0.0037. Together 1.0825 ✓. And 1 − 0.0370 + 0.0080 − 0.0029 + 0.0014 = 0.9695, while π³/32 = 0.9689 ✓.

**Answer:** (a) π²/6. (b) 1/90, π⁴/90. (c) 1/945, π⁶/945. (d) The third powers cancel or alternate; the method is blind to this sum.

</details>

**15.** A formula with endlessly many factors wants to be tested. Take s = π/2.

- (a) What does the formula say then? Which product of an earlier lesson is it?
- (b) Multiply the first three factors. After ten factors you have 0.65195. How far off is each from the true value?
- (c) That is slow. Find what is missing: take the logarithm of all the factors from number N + 1 on, and use the tail 1/(N + ½) of the sum of 1/n². Correct the value after ten factors.
- (d) At s = 10 ten factors give −0.145 and the true value is −0.0544. Why is it so much worse there? How many factors should you take at least?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) sin(π/2) = 1, so the left side is 2/π = 0.63662. On the right stand the factors 1 − 1/(4n²) = (2n − 1)(2n + 1)/(2n)². That is Wallis' product of lesson 10.7, upside down. So one case of Euler's formula is proved already.

(b) ¾ · 15/16 · 35/36 = 0.6836. That is 7 per cent too much. With ten factors it is 2.4 per cent.

(c) ln(1 − u) is about −u. So the logarithm of the missing part is about

$$-\frac{s^2}{\pi^2}\sum_{n>N}\frac1{n^2} \approx -\frac{s^2}{\pi^2}\cdot\frac{1}{N + \frac12}$$

Here that is −0.25/10.5 = −0.0238, and $$e^{-0.0238} = 0.97647$$. So 0.65195 · 0.97647 = 0.63661. From two digits to four with one multiplication.

(d) (10/π)² = 10.1. The missing part has the logarithm −10.1/10.5, about −1. So the value after ten factors is still nearly three times too large. As a rule N must be much larger than (s/π)². For a miss of ten per cent 10.1/N must be about 0.1, so you need about 100 factors, and for one per cent about 1,000. Up to N = s/π the curve has not even all of its zeros.

**Check.** (d) −0.1449 · $$e^{-0.965}$$ = −0.0552, near the true −0.0544 ✓.

**Answer:** (a) 2/π, Wallis' product. (b) 0.6836 and 0.65195; 7 and 2.4 per cent. (c) 0.63661. (d) The size of s²/π² counts; N must be much larger than it, about 100 for ten per cent.

</details>

## Part 10: Is it a proof?

The value is right. It was right to nineteen digits before the argument was there. But is the *argument* good? In April 1737 Johann Bernoulli, Daniel's father, wrote to Euler. He had found the same proof himself, and he had a doubt. It rests on something unproved: that sin s = 0 has no *imaginary* roots besides the arcs that we all know. For a true polynomial every zero counts, also the complex ones. If the sine had one more pair of them somewhere off the line, the factors would be incomplete and the sum would be wrong.

Euler answered in August. The objection had great weight, he said, and it did not seem easy to prove. But the sums agreed with the numbers.

You can settle it, because you know more about complex numbers than either of them.

**16.** Let z = x + iy.

- (a) Show that sin z = sin x · cosh y + i cos x · sinh y. (Use the angle-sum rule and lesson 7.8.)
- (b) Show that the square of the size of sin z is sin²x + sinh²y.
- (c) So where is sin z = 0? Is Bernoulli's doubt answered?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) sin(x + iy) = sin x · cos(iy) + cos x · sin(iy). And cos(iy) = cosh y, sin(iy) = i sinh y.

(b) sin²x · cosh²y + cos²x · sinh²y. Put cosh²y = 1 + sinh²y into the first part:

$$\begin{aligned} & \sin^2x + (\sin^2x + \cos^2x)\sinh^2y \\[4pt] &\quad = \sin^2x + \sinh^2y \end{aligned}$$

(c) Both squares must be 0. sinh y = 0 only for y = 0, and then sin x = 0. So there are no zeros but the known ones on the line. The doubt is answered. Euler had all the zeros.

**Check.** z = i: the size is sinh 1 = 1.175. The series: i(1 + 1/6 + 1/120 + …) = 1.175i ✓.

**Answer:** (a), (b) as shown. (c) Only at the multiples of π on the line. Yes.

</details>

So everything is in order now? No. There is a second gap, and it is deeper. The two of them did not see it, or did not say so.

**17.** Look at the function

$$f(s) = e^{s^2/12}\cdot\frac{\sin s}{s}$$

- (a) Which zeros does it have? What is f(0)?
- (b) So by Euler's argument f should be the *same* product as sin s/s. Compare the coefficients of s². What would the sum of all 1/n² be?
- (c) So what exactly is wrong with "the zeros and the value at 0 decide it"? For a true polynomial it is right. Where is the difference?
- (d) f and sin s/s can't both be the product. Find a place where you can decide between them by numbers. Try s = iπ, where the product is (1 + 1)(1 + ¼)(1 + ⅑)(1 + 1/16)…. Ten factors give 3.3428, and sinh π = 11.549.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) An exponential function is never 0, not even at complex places. So f has exactly the zeros of sin s/s. And f(0) = 1.

(b) $$e^{s^2/12} = 1 + s^2/12 + \dots$$ So the coefficient of s² in f is −1/6 + 1/12 = −1/12. By the same argument the sum of all 1/n² would be π²/12. That is half of the truth.

(c) Among *polynomials* there is no factor without zeros except a constant. Lesson 7.10 showed it: a polynomial that is never 0 has the degree 0. Among endless series there are many such factors, all the functions e to the power of something. They change every coefficient and leave no trace in the zeros. Euler's step "zeros known, so function known" needs one sentence more: *and there is no hidden exponential factor in it.*

{% include figure.html name="lab11-impostor" caption="Two functions with the same zeros and the same value at 0. Whoever knows only the zeros can't tell them apart." %}

(d) sin(iπ)/(iπ) = sinh π/π = 3.676. And f there is $$e^{-\pi^2/12}$$ times this, so 0.4393 · 3.676 = 1.615. The product after ten factors, 3.3428, wants the correction from Problem 15 with s² = −π²: $$e^{+1/10.5} = 1.0999$$. That makes 3.677. So the product belongs to the sine, and f is an impostor.

**Check.** With a hundred factors and the correction the product is 3.67608, and sinh π/π = 3.67608 ✓.

**Answer:** (a) The same zeros, and f(0) = 1. (b) π²/12. (c) A series can have a factor without zeros, a polynomial can't. (d) At s = iπ: 3.676 against 1.615; the product gives 3.677.

</details>

Numbers have decided it, but they have not proved it. The general answer came in the nineteenth century, with the theory of functions of a complex number. It says how fast a function may grow before such a hidden factor is possible. The sine grows slowly enough to rule out a factor like $$e^{s^2/12}$$. A factor $$e^{cs}$$ could still hide there. But sin s/s has the same value at s and at −s, and so has the product, if each zero goes together with its partner. So c = 0. *Euler was right, and his reason was not sufficient.* Both can be true at once. When you read a paper, keep the two apart: the result, and the argument for it.

## Part 11: The second road

Euler did not leave it there. In the same letter of 1737 he told Bernoulli of another way to the same number, without any endless product. It appeared in 1743, without his name, in a French journal that hardly anybody read, and was forgotten for more than a century and a half. Bernoulli found this second proof conclusive, and far better than the first.

It needs only what you know. So here the gap is closed.

**18.** Take the area under $$\tfrac{\arcsin x}{\sqrt{1 - x^2}}$$ from 0 to 1. On the way you need the areas

$$I_n = \int_0^1\frac{x^{2n+1}}{\sqrt{1 - x^2}}\,dx$$

- (a) Find the first area by substitution. (What is the derivative of the arcsine?)
- (b) Show that I₀ = 1 and that Iₙ is 2n/(2n + 1) times the area before it. (Put x = sin θ. Then it is an integral of lesson 10.7.)
- (c) Now use the series of lesson 11.5, arcsin x = x + ½ · x³/3 + (1·3)/(2·4) · x⁵/5 + …. Multiply each area by its coefficient. What happens?
- (d) Why may you integrate term by term, up to the edge x = 1, where the root is 0?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) With u = arcsin x you have du = dx/√(1 − x²). So the area is the integral of u from 0 to π/2, and that is π²/8.

(b) x = sin θ makes $$I_n = \int_0^{\pi/2}\sin^{2n+1}\theta\,d\theta$$. For n = 0 it is 1. By parts, as in lesson 10.7, you take two powers away each time and pay the factor 2n/(2n + 1). So

$$I_1 = \frac23, \quad I_2 = \frac{2\cdot4}{3\cdot5}, \quad \dots$$

(c) The coefficient of the n-th term is (1·3·…·(2n − 1))/(2·4·…·2n) · 1/(2n + 1). The area Iₙ is (2·4·…·2n)/(3·5·…·(2n + 1)). Everything cancels except

$$\frac{1}{2n+1}\cdot\frac{1}{2n+1}$$

So the area is 1 + 1/3² + 1/5² + 1/7² + …. By (a) this sum is π²/8, and by Problem 11 (d) the sum of all 1/n² is π²/6. *This time it is proved.*

(d) All terms are positive. So look from both sides.

From below: the first N terms of the series are smaller than arcsin x. So the first N squares together are at most π²/8, for every N.

From above: stop at an r below 1. There the series is harmless, and term by term is allowed (lesson 11.3). The area up to r is a sum of pieces, each smaller than the piece up to 1. So it is at most the full sum of the 1/(2n + 1)². Now let r go to 1. The area goes to π²/8. So the full sum is at least π²/8.

At most and at least: equal.

**Check.** Three terms by numbers: ½ · ⅓ · ⅔ = 1/9 and ⅜ · ⅕ · 8/15 = 1/25 ✓.

**Answer:** (a) π²/8. (b) As shown. (c) 1/(2n + 1)², so the odd squares give π²/8. (d) Positive terms, bounded from both sides.

</details>

Compare the two roads. The first one is wild. It gave him all the even powers at a stroke, and a formula for the sine that is still in daily use. The second one is safe, and it gives one number. A discovery and a proof are different things, and a science needs both.

## Part 12: What it is good for

You write down two whole numbers at random, like 3,724 and 1,183, and make a fraction of them. What is the chance that it *can't* be reduced? A program that calculates with fractions has to ask this at every step.

**19.** Two numbers have no common divisor exactly if no *prime* number divides both.

- (a) What is the chance that 2 divides both? That a prime number r divides both? That it does not?
- (b) So the chance that no prime divides both is a product over all primes. (Take it for granted that different primes do not disturb each other. For large numbers that is right.) Write it down, and work it out for 2, 3, 5 and 7.
- (c) Expand 1/(1 − 1/r²) as a geometric series, for each prime. Now multiply all these series. Which numbers do you get, and how often each? (Every whole number is a product of primes in exactly one way.)
- (d) So what is the chance?
- (e) Test it with the 100 pairs of numbers from 1 to 10. Count row by row those that have no common divisor.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) ¼, 1/r² and 1 − 1/r². Every r-th number is divisible by r.

(b) ¾ · 8/9 · 24/25 · 48/49 = 0.627. The later factors are very close to 1.

(c) $$\frac{1}{1 - 1/r^2} = 1 + \frac1{r^2} + \frac1{r^4} + \dots$$ If you multiply all of these, you choose one term from each. For example ¼ from the series of 2 and 1/81 from the series of 3, and 1 from all others: that is 1/324 = 1/18². So each choice gives the square of a product of primes, and every whole number comes out exactly once. The product of all these series is 1 + 1/2² + 1/3² + …

(d) So the chance is one divided by π²/6:

$$\frac{6}{\pi^2} = 0.608$$

Six of ten random fractions are already in lowest terms.

(e) The rows 1 to 10 have 10, 5, 7, 5, 8, 3, 9, 5, 7 and 4 such pairs. Together 63 of 100. For the numbers up to 100 it is 6,087 of 10,000.

{% include figure.html name="lab11-orchard" caption="A square orchard with a tree at every place with whole numbers. You stand at the lower left corner. The filled dots are the trees that you can see. All the others hide behind one of them." %}

**Check.** 0.75 · 0.8889 = 0.6667, times 0.96 = 0.64, times 0.9796 = 0.627 ✓.

**Answer:** (a) 1/4, 1/r², 1 − 1/r². (b) 0.627 with four primes. (c) Every 1/n² exactly once. (d) 6/π² = 0.608. (e) 63 of 100.

</details>

What has a circle to do with whole numbers? Look back at the way that you have come. The squares of the whole numbers are hidden in the zeros of the sine, because the sine returns to 0 after every half turn. And the primes are hidden in the whole numbers. π is only passing on the message. (The primes in a product and the whole numbers in a sum: that is a discovery of Euler's too, and the theory of prime numbers begins with it.)

## What became of the two papers

In 1932 John Cockcroft and Ernest Walton shot protons at lithium. The two fragments together were lighter than what had gone in, and they flew apart with just the energy that belongs to the missing mass. That was the first clear test of the three pages of 1905. Today every hospital with a PET scanner uses the sentence daily: there an electron and its counterpart vanish, and two flashes fly off in opposite directions, as in Einstein's example.

Euler's sum became the start of a whole field. In 1737 he found the product over the primes that you used in Problem 19. In 1859 Bernhard Riemann allowed a complex number as the exponent, and from its zeros he read how the primes are spread. Nobody has been able to prove what he suspected about these zeros. And the sum of the reciprocal cubes, to which Euler's method is blind, is still a riddle. In 1978 Roger Apéry showed that it is not a fraction. Whether it has anything to do with π is not known.

## What to take from this lab

- **"Neglecting the fourth order"**: ask in which quantity, compared with what, and how much it is. Then ask whether the result needs what was thrown away.
- **The first coefficient of a series is a limit.** It can be exact, even if the line where it was found is only approximate.
- **When the first order cancels, look at the second.** Two flashes in opposite directions have nothing to say in first order. What was left was the result.
- **A good experiment lets the unknown things cancel.** Two flashes instead of one, and the recoil is gone.
- **Take a second road.** Energy and momentum gave the same mass. Two proofs gave the same sum.
- **A known value is a compass.** Euler had nineteen digits before he had an idea. Work out your number first, roughly at least.
- **"All" is not an order.** Without absolute convergence, ask how the terms are to be added.
- **What is true for polynomials need not be true for series.** Ask which property was used. Here it was: no factor without zeros.
- **Test long formulas with ones, and printed series with partial sums.** It takes a minute.
- **Separate the result from the argument.** A right result can stand on a weak argument, and a famous paper can have an open door in it.

## Read the original

Einstein's three pages are free to read, as a scan of the Annalen der Physik and in many English versions. With this lab you can read every line. In most translations V has become c. Read the paper before it as well, "Zur Elektrodynamik bewegter Körper", at least the first two pages, where he asks what it means that two things happen at the same time.

Euler's paper is in the Euler Archive, as a scan of the print of 1740 and in English. Read it from § 1 to § 13 and then § 16 to § 18. You have rebuilt every step. If you read the English version, carry a list of corrections with you: the lost 8 in § 2, and two more in § 15 and § 16, which you can find now by yourself. (In § 15 a sum that he had found earlier is quoted with a wrong denominator, and in § 16 a letter stands where there should be none.)

## In code

Optional. Nothing later depends on it.

The program checks both papers. First it keeps Einstein's two account books and works out the mass from the energy and from the momentum. Then it corrects ten terms of Euler's series with the tail of Problem 9. Then it compares the product with the sine and with the impostor of Problem 17, and at the end it counts trees.

```python
"""Two flashes of light, one endless sum, and the trees in an orchard."""
import cmath
import math

STEPS = (1, -1 / 2, 1 / 6, -1 / 30, 1 / 42, -1 / 30, 5 / 66, -691 / 2730, 7 / 6)


def two_books(b, energy=2.0):
    """What the second observer writes down. Units: speed of light = 1."""
    root = math.sqrt(1 - b * b)
    ahead = energy / 2 * (1 - b) / root          # the flash that flies along x
    behind = energy / 2 * (1 + b) / root         # the flash the other way
    motion = (ahead + behind) - energy           # K0 - K1
    momentum = behind - ahead                    # carried away with the body
    short = motion / (b * b / 2)                 # mass from K = m v^2 / 2
    exact = motion / (1 / root - 1)              # mass from the exact K
    push = momentum * root / b                   # mass from the momentum
    return motion, short, exact, push


def tail(n, terms):
    """What is missing in 1 + 1/4 + ... after n terms (Problem 9)."""
    powers = [1, 2] + list(range(3, 2 * len(STEPS), 2))
    return sum(c / n**k for c, k in list(zip(STEPS, powers))[:terms])


def reciprocal_squares(n, terms):
    """The first n terms, and the missing tail put back."""
    return math.fsum(1 / k**2 for k in range(1, n + 1)) + tail(n, terms)


def product(s, n):
    """Euler's product after n factors."""
    value = 1
    for k in range(1, n + 1):
        value *= 1 - (s / (k * math.pi)) ** 2
    return value


def visible(size):
    """Trees that can be seen from the corner of a square orchard."""
    side = range(1, size + 1)
    return sum(math.gcd(i, j) == 1 for i in side for j in side)


if __name__ == "__main__":
    print("speed   K0 - K1   mass: short    exact   by momentum")
    for b in (0.01, 0.1, 0.6, 0.9):
        print("%5.2f %9.6f %13.6f %8.4f %13.4f" % (b, *two_books(b)))
    print("\nterms put back   sum of the reciprocal squares")
    for terms in (0, 1, 2, 3, 4, 6):
        print("%8d %28.12f" % (terms, reciprocal_squares(10, terms)))
    print("   Euler %28.12f" % 1.6449340668482264364)
    print("\n    s      10 factors  1000 factors     sin s / s      impostor")
    for name, s in (("pi/2", math.pi / 2), ("5", 5.0), ("i pi", 1j * math.pi)):
        true = (cmath.sin(s) / s).real
        fake = (cmath.exp(s * s / 12) * true).real
        row = [complex(product(s, n)).real for n in (10, 1000)] + [true, fake]
        print("%5s" % name + "".join("%14.5f" % x for x in row))
    print("\norchard   visible   share   (6 / pi^2 = %.4f)" % (6 / math.pi**2))
    for size in (10, 100, 1000):
        seen = visible(size)
        print("%7d %9d %7.4f" % (size, seen, seen / size**2))
```

```text
speed   K0 - K1   mass: short    exact   by momentum
 0.01  0.000100      2.000150   2.0000        2.0000
 0.10  0.010076      2.015126   2.0000        2.0000
 0.60  0.500000      2.777778   2.0000        2.0000
 0.90  2.588315      6.390900   2.0000        2.0000

terms put back   sum of the reciprocal squares
       0               1.549767731167
       1               1.649767731167
       2               1.644767731167
       3               1.644934397833
       4               1.644934064500
       6               1.644934066847
   Euler               1.644934066848

    s      10 factors  1000 factors     sin s / s      impostor
 pi/2       0.65195       0.63678       0.63662       0.78195
    5      -0.24429      -0.19227      -0.19178      -1.54026
 i pi       3.34285       3.67241       3.67608       1.61507

orchard   visible   share   (6 / pi^2 = 0.6079)
     10        63  0.6300
    100      6087  0.6087
   1000    608383  0.6084
```

In the first table the mass is exactly 2 on the exact road, whatever the speed. The short formula is good only for small speeds, and there it goes to 2. That is Problem 5 in numbers.

**Try it.** Call `reciprocal_squares(20, 9)`. All the digits that the computer shows are now right, from twenty terms. Then try `reciprocal_squares(1, 9)`, a single term with nine corrections. The result is 2.61, and that is worse than with no correction at all. With three corrections you get 1.667. The series of the corrections has no value, and with N = 1 its smallest term comes very early.
