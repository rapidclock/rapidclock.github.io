---
title: "Stage 7 Mixed Practice"
description: "Twenty-four problems from the whole stage on complex numbers, in no order and without labels, each with a complete solution. You practise seeing what a question holds: an arrow that turns, a place on a plan, a swing that dies out, a polynomial with hidden zeros, a full turn that nobody mentions, or a rule for real numbers that no longer holds."
kind: practice
level: Intermediate
time: 3 h
math: true
prereqs:
  - /math/complex-numbers/functions-of-a-complex-number/
next:
  - /math/complex-numbers/paper-lab/
---

In the lessons of this stage the title told you which tool to take. Outside, nobody says "here is a complex number". You get a meter that shows too little, two pegs in a field, a crane that swings or a film in which a wheel turns backwards. Seeing the complex number in it is a skill of its own, and it is trained only by problems that do not announce their kind.

This page has twenty-four problems from all eleven lessons, in no order. Some also need the trigonometry of Stage 6.

## How to work

The four moves stay the same, in writing:

1. **Asked.** What exactly is wanted: a place, a size, an angle, all solutions, a time, a proof, a decision?
2. **Plan.** What is the complex number here? A **place** in a plane, an **arrow** that stands for a swing, a **factor** that turns and stretches, a **rate** that says how something grows and turns, or a **zero** of a polynomial? Then choose the form. Parts are good for adding. Size and angle are good for multiplying, for powers and for roots.
3. **Work.** One line per step. Say at each angle whether it is in degrees or in radians.
4. **Close.** Test the answer in a second way. For a product, compare the sizes. For zeros, take the sum and the product. For an angle, ask whether a full turn could be missing.

Every solution opens with a line called **Recognise it**. It says what in the wording gives the kind of problem away. Read it even where you were right.

The problems are not tidy. Some answers are "that cannot be decided" or "there are three". Several ask you to find somebody else's mistake.

Do them in two sittings of twelve.

## Problems 1 to 12

**1.** In a garage a heater of 40 ohms and a motor of $$24 + 32i$$ ohms hang side by side on one socket with 230 volts. An electrician puts a clamp meter round one wire after the other. The heater takes 5.75 amperes. The motor takes 5.75 amperes. Round the common wire the meter shows 10.3 amperes and not 11.5. "The meter is broken," says the owner.

- (a) Is it?
- (b) Which power do both take together?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Ohms" with an i, and three strengths that do not add up. A strength is only the length of an arrow. Arrows add, lengths do not.

(a) The two currents as arrows:

$$\begin{aligned} &\frac{230}{40} = 5.75, \\[4pt] &\frac{230}{24 + 32i} = \frac{230\,(24 - 32i)}{1600} = 3.45 - 4.6i \end{aligned}$$

The second has the length $$\sqrt{3.45^2 + 4.6^2} = 5.75$$, as measured. The sum is $$9.2 - 4.6i$$, with the length 10.29. The meter is right. The two currents do not reach their peaks at the same moment.

(b) Only the part in step with the voltage brings power: $$230 \cdot 9.2 = 2116$$ watts.

**Check.** The heater alone: $$230 \cdot 5.75 = 1322.5$$ watts. The motor: $$230 \cdot 3.45 = 793.5$$ watts. Together 2116.

**Answer:** (a) No. The currents add to $$9.2 - 4.6i$$, and that has the size 10.29 amperes. (b) 2116 watts.

</details>

**2.** A film camera takes 24 pictures a second. In the film a wheel with five equal spokes turns slowly **backwards**. In truth it turns forwards, 4.5 times a second.

- (a) By which angle does the wheel turn from one picture to the next? Why does the film show it running backwards, and how fast?
- (b) At which speeds does it seem to stand still?
- (c) Can you tell the true speed of a wheel from such a film alone?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Something that turns is measured only at separate moments. Then a turn can hide in each step. Here even a fifth of a turn can hide, because the wheel looks the same after 72°.

(a) $$\tfrac{4.5 \cdot 360°}{24} = 67.5°$$ from picture to picture. After 72° the next spoke stands where the first one stood. So a turn by 67.5° looks exactly like a turn by $$67.5° - 72° = -4.5°$$. The eye chooses the smaller one. That is $$24 \cdot (-4.5°) = -108°$$ a second, so 0.3 turns a second backwards.

(b) The angle per picture must be a multiple of 72°. That is 24 · 72° a second, which is 4.8 turns a second, or 9.6, or 14.4 and so on.

(c) No. All speeds that differ by a multiple of 4.8 turns a second give the same film. You need something else, for example the speed of the car and the size of the wheel.

**Check.** $$4.5 - 4.8 = -0.3$$ turns a second.

**Answer:** (a) By 67.5°. It looks like −4.5°, so the wheel seems to turn backwards 0.3 times a second. (b) At 4.8, 9.6, 14.4, ... turns a second. (c) No.

</details>

**3.** A number u is negative, and $$\cosh u = \tfrac{13}{5}$$. Find $$\sinh u$$, $$\tanh u$$, $$\sinh 2u$$ and u itself, without a calculator until the last step.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** One value and one sign, as with an angle in a quadrant. The identity $$\cosh^2u - \sinh^2u = 1$$ gives the size, and the sign of u decides the rest, because sinh has the sign of u.

$$\sinh^2u = \tfrac{169}{25} - 1 = \tfrac{144}{25}$$, so $$\sinh u = -\tfrac{12}{5}$$.

$$\tanh u = \tfrac{-12/5}{13/5} = -\tfrac{12}{13}$$.

$$\begin{aligned} \sinh 2u &= 2\sinh u\cosh u = 2 \cdot \left(-\tfrac{12}{5}\right) \cdot \tfrac{13}{5} \\[4pt] &= -\tfrac{312}{25} = -12.48 \end{aligned}$$

For u use $$e^u = \cosh u + \sinh u = \tfrac{13}{5} - \tfrac{12}{5} = \tfrac15$$. So $$u = \ln\tfrac15 = -\ln 5 = -1.609$$.

**Check.** $$e^{-u} = 5$$, and $$\tfrac12\left(\tfrac15 + 5\right) = 2.6 = \tfrac{13}{5}$$.

**Answer:** $$-\tfrac{12}{5}$$, $$-\tfrac{12}{13}$$, $$-12.48$$ and $$u = -\ln 5 = -1.609$$.

</details>

**4.** In a field two pegs are left from the square plan of a barn, at $$2 + i$$ and at $$8 + 5i$$ (in metres, east and north of a post).

- (a) The foreman is sure that they were opposite corners. Where were the other two, and how long is a side?
- (b) Then the foreman is not so sure. How many squares have these two pegs as corners?

{% include figure.html name="mix7-pegs" caption="The two pegs. The dashed line between them is a diagonal in part (a)." %}

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A square, and places in a plane. A right angle is a multiplication by i, so no slope and no circle is needed.

(a) The centre is the middle of the diagonal, $$\tfrac{10 + 6i}{2} = 5 + 3i$$. The arrow from the centre to the second peg is $$3 + 2i$$. A quarter turn makes $$i\,(3 + 2i) = -2 + 3i$$ of it. The other two corners are

$$\begin{aligned} &5 + 3i + (-2 + 3i) = 3 + 6i, \\[4pt] &5 + 3i - (-2 + 3i) = 7 \end{aligned}$$

The side from $$2 + i$$ to $$3 + 6i$$ is $$1 + 5i$$, with the length $$\sqrt{26} = 5.10$$ metres.

(b) If the pegs are neighbours, the arrow $$6 + 4i$$ is a side. The square can lie on the left or on the right of it, with the next side $$i\,(6 + 4i) = -4 + 6i$$ or $$4 - 6i$$. Together with the square of (a) there are **three**.

{% include figure.html name="mix7-squares" caption="Three squares on two pegs. In the shaded one the pegs are opposite corners." %}

**Check.** The second side in (a), from $$3 + 6i$$ to $$8 + 5i$$, is $$5 - i$$. That is $$-i\,(1 + 5i)$$, a quarter turn to the right.

**Answer:** (a) At $$3 + 6i$$ and at 7, with a side of 5.10 m. (b) Three.

</details>

**5.** A student has written five lines. Which ones are wrong? Correct them.

- (a) $$(3 + 2i)(3 - 2i) = 9 - 4 = 5$$
- (b) $$\lvert 3 - 4i \rvert = 5$$
- (c) $$\tfrac1i = i$$
- (d) $$\sqrt{-4} \cdot \sqrt{-9} = \sqrt{36} = 6$$
- (e) $$e^{i\pi/2} \cdot e^{i\pi} = e^{-i\pi/2}$$

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Each line looks like a rule for real numbers. The question at each one is the same: what does i do here?

(a) Wrong. $$-(2i)^2 = -4i^2 = +4$$. The product is $$9 + 4 = 13$$. A number times its mirror image is always the square of its size.

(b) Right. $$\sqrt{9 + 16} = 5$$.

(c) Wrong. $$\tfrac1i = \tfrac{-i}{i \cdot (-i)} = -i$$. A quarter turn is undone by a quarter turn in the other direction.

(d) Wrong. $$2i \cdot 3i = 6i^2 = -6$$. The rule for the root of a product does not hold for negative numbers.

(e) Right. The angles add to $$\tfrac{3\pi}{2}$$, and that is the same direction as $$-\tfrac\pi2$$.

**Check.** For (c): $$i \cdot (-i) = 1$$. For (a): the size of 3 + 2i is $$\sqrt{13}$$.

**Answer:** Wrong are (a), which is 13, (c), which is −i, and (d), which is −6.

</details>

**6.** A crane stops suddenly, and its load swings. At one turning point it is 1.2 metres from the middle. Four seconds later it is back on the same side for the first time, now at 0.9 metres.

- (a) Write the swing as the real part of $$A\,e^{st}$$ with a complex rate s.
- (b) After how many seconds are the turning points closer than 0.1 metres to the middle?
- (c) How many full swings is that?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** It swings **and** fades. Swinging is a turn, fading is a shrinking size. Both together are one complex rate $$s = a + bi$$.

(a) In 4 seconds the arrow makes one full turn: $$b = \tfrac{2\pi}{4} = 1.571$$ per second. In the same time it shrinks to $$\tfrac{0.9}{1.2} = 0.75$$: $$e^{4a} = 0.75$$, so $$a = \tfrac{\ln 0.75}{4} = -0.0719$$ per second.

$$x(t) = \text{Re}\left(1.2\,e^{(-0.0719 + 1.571i)\,t}\right)$$

(b) $$1.2\,e^{-0.0719t} = 0.1$$ gives $$t = \tfrac{\ln 12}{0.0719} = 34.6$$ seconds. The load turns every 2 seconds, once on each side. So the turning point at 34 s is still 0.104 metres away, and the one at 36 s is the first that is closer than 0.1.

(c) $$\tfrac{34.6}{4} = 8.65$$ swings. So after nine full swings it is certain.

**Check.** After eight swings the size is $$1.2 \cdot 0.75^8 = 0.120$$, after nine $$1.2 \cdot 0.75^9 = 0.090$$. The limit lies in between.

**Answer:** (a) A = 1.2 m and $$s = -0.0719 + 1.571i$$ per second. (b) After 34.6 s. (c) 8.65 swings, so from the ninth on.

</details>

**7.** Look at $$P(z) = z^5 + 10z + 3$$. Without a computer:

- (a) How many zeros lie in the circle with the radius 1 around 0?
- (b) Show that all zeros lie in the circle with the radius 2.
- (c) How many zeros are real?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "How many" and not "which". Counting needs no solving: walk round the circle and see which term leads the others on a leash.

(a) On the circle $$\lvert z \rvert = 1$$ the term $$10z$$ has the size 10. The rest, $$z^5 + 3$$, has at most $$1 + 3 = 4$$. So $$10z$$ is the walker, and the rest is the dog on a short leash. P(z) goes round zero as often as $$10z$$: once. There is **one** zero inside.

(b) On the circle $$\lvert z \rvert = 2$$ the term $$z^5$$ has the size 32, and the rest at most $$20 + 3 = 23$$. So $$z^5$$ leads, with five rounds. All five zeros lie inside.

(c) For real x, both $$x^5$$ and $$10x$$ grow with x. So P grows all the time and crosses 0 exactly once. **One** zero is real. It is the one of (a), near −0.3. The other four are two mirror pairs with sizes between 1 and 2.

**Check.** $$P(-0.3) = -0.00243 - 3 + 3 = -0.002$$, which is almost 0. The sizes of the five zeros have the product 3. With 0.3 for the small one, the other four have the product 10, and the fourth root of 10 is 1.78. That lies between 1 and 2.

**Answer:** (a) One. (b) On this circle $$z^5$$ is larger than the rest, 32 against at most 23, so all five lie inside. (c) One.

</details>

**8.** A sound artist sends a voice through a circuit that **multiplies** two signals. The voice has the tones 220, 440 and 660 Hz. The other signal is a pure tone of 150 Hz.

- (a) Which tones come out?
- (b) Is any of the old tones still there?
- (c) The ear hears a tone with a clear pitch if all its parts are multiples of one frequency that is itself high enough to be heard, so of 20 Hz or more. Is that so before the circuit? And after it?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The word "multiplies". A product of two waves becomes a sum of waves, and each wave is two opposite arrows. When arrows are multiplied, their speeds add.

(a) $$\cos\alpha\cos\beta = \tfrac12\cos(\alpha - \beta) + \tfrac12\cos(\alpha + \beta)$$. So each tone f becomes f − 150 and f + 150:

220 gives 70 and 370. 440 gives 290 and 590. 660 gives 510 and 810 Hz.

(b) No. The list 70, 290, 370, 510, 590, 810 has none of 220, 440, 660.

(c) Before: all are multiples of 220. After: all six are multiples of 10 Hz, but that is no tone that anybody hears. They are not multiples of 70. So the voice loses its pitch and sounds like a bell or a robot.

**Check.** The middle of each pair is the old tone: $$\tfrac{70 + 370}{2} = 220$$.

**Answer:** (a) 70, 370, 290, 590, 510 and 810 Hz. (b) No. (c) Before yes, with 220 Hz. After it no.

</details>

**9.** Two equally strong phone masts stand at 0 and at $$6 + 8i$$ (in kilometres). A phone uses the nearer one.

- (a) Describe all places where the phone uses the mast at 0. Does $$4 + 3i$$ belong to them?
- (b) You drive from 0 straight to the east. When does the phone change to the other mast?
- (c) The mast at $$6 + 8i$$ gets a new antenna and now reaches **twice** as far as the other. So the phone stays with the mast at 0 only where the other one is more than twice as far away. Which shape has this region now?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Nearer" compares two distances, and a distance is the size of a difference. Square both sides, and the $$\lvert z \rvert^2$$ cancels or stays. That decides the shape.

(a) $$\lvert z \rvert \leq \lvert z - (6 + 8i) \rvert$$. Square, with $$z = x + iy$$:

$$\begin{aligned} &\lvert z \rvert^2 \leq \lvert z \rvert^2 - 2\,(6x + 8y) + 100, \\[4pt] &\text{so}\quad 6x + 8y \leq 50 \end{aligned}$$

That is a half-plane. Its border is the line through the middle $$3 + 4i$$, at a right angle to the line between the masts. For $$4 + 3i$$: $$24 + 24 = 48 \leq 50$$. It belongs to the mast at 0, but only just.

(b) On the way east y = 0, so $$6x = 50$$ and x = 8.33 kilometres.

(c) Now $$2\lvert z \rvert \leq \lvert z - (6 + 8i) \rvert$$. Square: $$4\lvert z \rvert^2 \leq \lvert z \rvert^2 - 2(6x + 8y) + 100$$, so

$$\lvert z \rvert^2 + \tfrac23\,(6x + 8y) \leq \tfrac{100}{3}$$

Complete the squares: $$(x + 2)^2 + \left(y + \tfrac83\right)^2 \leq \tfrac{100}{3} + 4 + \tfrac{64}{9} = \tfrac{400}{9}$$. It is a **disc** around $$-2 - 2.67i$$ with the radius $$\tfrac{20}{3} = 6.67$$ kilometres.

{% include figure.html name="mix7-masts" caption="The dashed line is the border between two equal masts. The circle is the border when the mast at 6 + 8i reaches twice as far." %}

**Check.** On the line between the masts the border must be at a third of the way: $$2 + 2.67i$$. Its distance from the centre is $$\lvert 4 + 5.33i \rvert = 6.67$$.

**Answer:** (a) All places with $$6x + 8y \leq 50$$, a half-plane. Yes. (b) After 8.33 km. (c) A disc around $$-2 - 2.67i$$ with the radius 6.67 km.

</details>

**10.** Find all complex numbers z with $$z^3 = -2 + 2i$$. Give them in the form a + bi. Which one would a computer call "the" cube root?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A power on one side and a number on the other. Turn the number into size and angle, cut both by three, and remember the hidden full turns.

−2 + 2i has the size $$\sqrt8$$ and the angle 135°. The size of z is $$\sqrt[3]{\sqrt8} = \sqrt2$$. The angles are $$45°$$, $$45° + 120° = 165°$$ and $$285°$$:

$$1 + i, \qquad -1.366 + 0.366i, \qquad 0.366 - 1.366i$$

The computer uses the principal value of the angle, 135°, and gets 45°: $$1 + i$$.

**Check.** $$(1 + i)^3 = 2i\,(1 + i) = -2 + 2i$$. And the sum of the three is 0: $$1 - 1.366 + 0.366 = 0$$ and $$1 + 0.366 - 1.366 = 0$$.

**Answer:** $$1 + i$$, $$-1.366 + 0.366i$$ and $$0.366 - 1.366i$$. The computer returns $$1 + i$$.

</details>

**11.** You balance a broom on the palm of your hand and hold the hand still. For small tilts the broom satisfies "acceleration = 9 times the tilt", with the time in seconds. It starts at rest with a tilt of 1°.

- (a) Show that $$\cosh 3t$$ degrees fits. When does the tilt reach 30°?
- (b) How much time do you win if the broom stands ten times as upright at the start, with 0.1°?
- (c) Now let the same broom **hang** from a nail. Then "acceleration = −9 times the tilt". What does it do now, and what have the two motions to do with each other?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** An acceleration proportional to the tilt itself. With a plus it runs away as an exponential, with a minus it swings. A start at rest is the even one of the two shapes, cosh or cos.

(a) $$e^{3t}$$ grows at the rate 3: its speed is 3 times itself, and its acceleration is $$3 \cdot 3 = 9$$ times itself. For $$e^{-3t}$$ the two factors are −3 and $$(-3)(-3) = 9$$. So half the sum of the two, which is $$\cosh 3t$$, also has an acceleration of 9 times itself. At t = 0 it is 1, and the speeds 3 and −3 cancel: at rest.

$$\cosh 3t = 30$$ gives $$3t = \ln\left(30 + \sqrt{899}\right) = 4.094$$, so t = 1.36 seconds.

(b) Now $$0.1\cosh 3t = 30$$, so $$\cosh 3t = 300$$ and $$3t = \ln 600 = 6.397$$. That gives t = 2.13 seconds. You win 0.77 seconds, which is $$\tfrac{\ln 10}{3}$$. Ten times the care for three quarters of a second: that is why nobody balances a broom with a still hand.

(c) $$\cos 3t$$ degrees: it swings, with a period of $$\tfrac{2\pi}{3} = 2.1$$ seconds. The rates are ±3 in the first case and ±3i in the second. $$\cos 3t = \cosh 3it$$. It is one function, looked at along two directions.

**Check.** For large values $$\cosh x \approx \tfrac12e^x$$, so $$3t \approx \ln 60 = 4.094$$. It fits.

**Answer:** (a) After 1.36 s. (b) 0.77 s. (c) It swings as $$\cos 3t$$ with a period of 2.1 s. The two are one function, with the rates ±3 and ±3i.

</details>

**12.** "$$x^4 + 4x^2 + 16$$ is always at least 16, so it has no real zero. So it cannot be written as a product of real polynomials of a smaller degree." Find the mistake, and write the product.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "No real zero" and "no real factors" are treated as the same thing. For degree 2 they are. For degree 4 they are not, because the complex zeros come in mirror pairs, and each pair is a real quadratic.

The first sentence is right, the second does not follow. No real zero means only: no factor of degree 1.

Find the factors by completing a square with a term that can be taken back:

$$\begin{aligned} &x^4 + 4x^2 + 16 = (x^2 + 4)^2 - 4x^2 \\[4pt] &\quad = (x^2 + 2x + 4)(x^2 - 2x + 4) \end{aligned}$$

The zeros are $$-1 \pm \sqrt3\,i$$ and $$1 \pm \sqrt3\,i$$.

**Check.** At x = 1: $$21$$, and $$7 \cdot 3 = 21$$. All four zeros have the size 2, and $$2^4 = 16$$.

**Answer:** No real zero does not mean no real factors. $$(x^2 + 2x + 4)(x^2 - 2x + 4)$$.

</details>

## Problems 13 to 24

**13.** An old radio has a coil, a turning capacitor and some unavoidable resistance in one circle. At the frequency f the coil has $$+iX$$ ohms with $$X = 2\pi f L$$, and the capacitor has $$-iY$$ ohms with $$Y = \tfrac{1}{2\pi f C}$$. The resistance is 10 ohms, and $$L = 0.0001$$ henry.

- (a) At which frequency is the current largest, for a given C? Which C do you need for a station at 1,000,000 Hz?
- (b) A neighbour station sends at 1,009,000 Hz, equally strong. How strong is its current compared with the wanted one?
- (c) What should the maker of the radio change so that the neighbour gets quieter?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Three parts in one circle carry one current, so their ohms are added. A plus i and a minus i can cancel. The current is the voltage divided by the sum, so it is large where the sum is **small**.

(a) The sum is $$10 + i\,(X - Y)$$. Its size is smallest when X = Y. Then only 10 ohms are left. Written out, $$2\pi f L = \tfrac{1}{2\pi f C}$$. Solve for f: $$f = \tfrac{1}{2\pi\sqrt{LC}}$$. At 1,000,000 Hz, $$X = 2\pi \cdot 10^6 \cdot 0.0001 = 628.3$$ ohms. So $$Y = 628.3$$ and

$$C = \frac{1}{2\pi \cdot 10^6 \cdot 628.3} = 2.533 \cdot 10^{-10}$$

(b) At 1,009,000 Hz the coil has $$1.009 \cdot 628.3 = 634.0$$ and the capacitor $$\tfrac{628.3}{1.009} = 622.7$$ ohms. The sum is $$10 + 11.3i$$, with the size 15.1. So the current is $$\tfrac{10}{15.1} = 0.66$$ of the wanted one. You hear both.

(c) Less resistance. With 2 ohms the sum is $$2 + 11.3i$$, with the size 11.4, and the neighbour drops to 0.175 of the wanted station.

{% include figure.html name="mix7-radio" caption="The current for each frequency, compared with the largest one, with 10 ohms (solid line) and with 2 ohms (dashed line)." %}

**Check.** The difference X − Y near the station grows by $$2 \cdot 628.3 \cdot 0.009 = 11.3$$ for a change of 0.9%. The factor 2 is there because one part grows while the other shrinks.

**Answer:** (a) Where the coil and the capacitor have the same ohms. $$C = 2.533 \cdot 10^{-10}$$ farad. (b) 0.66 times as strong. (c) The resistance must be smaller.

</details>

**14.** A plot of land has four corners. A surveyor gives them as $$10 + 5i$$, $$60 + 15i$$, $$50 + 55i$$ and $$5 + 40i$$, in metres, counter-clockwise.

- (a) Show that the triangle with the corners 0, z and w has the area $$\tfrac12\,\text{Im}(\overline{z}\,w)$$, if w lies counter-clockwise from z.
- (b) Find the area of the plot.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** An area from corners. The angle between two arrows is hidden in the product of one with the mirror image of the other. Its real part belongs to the cosine, its imaginary part to the sine, and the area of a triangle needs the sine.

(a) Let z have the size r and the angle α, and w the size s and the angle β. Then $$\overline{z}\,w = rs\,e^{i(\beta - \alpha)}$$, with the imaginary part $$rs\sin(\beta - \alpha)$$. Half of it is the area from two sides and the angle between them (lesson 6.10).

(b) Add up the triangles from 0 to each side in turn. With $$z = x_1 + iy_1$$ and $$w = x_2 + iy_2$$ the imaginary part is $$x_1y_2 - y_1x_2$$:

- first side: $$10 \cdot 15 - 5 \cdot 60 = -150$$
- second: $$60 \cdot 55 - 15 \cdot 50 = 2550$$
- third: $$50 \cdot 40 - 55 \cdot 5 = 1725$$
- fourth: $$5 \cdot 5 - 40 \cdot 10 = -375$$

The sum is 3750, and half of it is 1875 square metres. The two negative triangles lie outside the plot, between it and 0. They were counted too much by the positive ones, and the sign takes them away again.

{% include figure.html name="mix7-plot" caption="The plot A B C D and the lines from 0 to its corners. The two shaded triangles, from 0 to the sides A B and D A, lie outside the plot. They count as negative." %}

**Check.** The box around the plot is 55 by 50 metres, 2750 square metres. The plot fills about two thirds of it, which fits the drawing.

**Answer:** (a) $$\tfrac12rs\sin(\beta - \alpha)$$. (b) 1875 square metres.

</details>

**15.** Sensors on a footbridge find two swings. One has 2 radians per second and fades like $$e^{-0.1t}$$. The other has 5 radians per second and fades like $$e^{-0.3t}$$. An engineer models the bridge with a real polynomial of degree 4 and the leading coefficient 1.

- (a) Which four zeros has the polynomial?
- (b) Write the polynomial as a product of two real quadratics, and multiply out.
- (c) Another engineer has the polynomial $$s^4 - 0.8s^3 + 29s^2 + 7s + 101$$ for the same bridge. Say at one glance that it cannot be right.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A fading swing is a zero $$a + bi$$ with a negative a. "Real polynomial" gives its mirror image for free. The rest is multiplying.

(a) $$-0.1 \pm 2i$$ and $$-0.3 \pm 5i$$.

(b) Each pair gives $$s^2 - 2as + (a^2 + b^2)$$:

$$(s^2 + 0.2s + 4.01)(s^2 + 0.6s + 25.09)$$

$$= s^4 + 0.8s^3 + 29.22s^2 + 7.424s + 100.61$$

(c) The second coefficient is minus the sum of the zeros. A coefficient of −0.8 means that the real parts add up to +0.8. So at least one is positive, and the bridge would swing more and more. Here the sum is $$2 \cdot (-0.1) + 2 \cdot (-0.3) = -0.8$$, so the coefficient must be +0.8.

**Check.** The coefficient of $$s^2$$ is $$4.01 + 25.09 + 0.2 \cdot 0.6 = 29.22$$.

**Answer:** (a) $$-0.1 \pm 2i$$ and $$-0.3 \pm 5i$$. (b) $$s^4 + 0.8s^3 + 29.22s^2 + 7.424s + 100.61$$. (c) A negative second coefficient means a zero with a positive real part, so a growing swing.

</details>

**16.** In a clockwork a crank turns, and a gear makes a needle turn by **half** of the crank's angle. A program draws the needle. It has the crank as a complex number z of size 1 and computes `z ** 0.5`. All goes well until the crank passes 180°. Then the needle jumps from the top to the bottom.

- (a) What does the program compute at 170° and at 190°? What would be right?
- (b) Explain the jump.
- (c) How can the program draw the needle correctly? What does it need to know for that?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A jump at 180° is the cut of the principal value. And half of an angle depends on whether you say 190° or −170°, although both are the same direction.

(a) At 170° the program finds 85°, which is right. At 190° the number z has the principal angle −170°, and half of that is −85°. Right would be 95°. The two differ by 180°.

(b) The square root has two values, w and −w. The program takes the one with the principal angle, so it always gets a needle on the right side, between −90° and 90°. When the crank crosses the cut, it changes over to the other root.

(c) It must follow the turning. For example, it keeps the last needle position and chooses from w and −w the one that is closer to it. Or it adds up the small turns of the crank and halves the sum. In both ways it needs the **history**. One look at the crank alone cannot decide it: after one full round of the crank the needle points the other way, although the crank stands where it stood.

{% include figure.html name="mix7-needle" caption="The crank moves on by 20°. The needle should move on by 10°. The program turns it by almost half a circle." %}

**Check.** $$2 \cdot 95° = 190°$$ and $$2 \cdot (-85°) = -170°$$. Both are the same direction, so both are square roots.

**Answer:** (a) 85° and −85°. Right are 85° and 95°. (b) The principal value jumps to the other root at the cut. (c) It must follow the needle from step to step. It needs the history.

</details>

**17.** Two loudspeakers play the same pure tone. At your chair the first alone has the strength 3 and the second alone the strength 5. Together they have the strength 7. Then somebody exchanges the two wires of the second loudspeaker, so that it pushes where it used to pull.

- (a) How strong is the tone at your chair now?
- (b) By which angle were the two swings apart before?
- (c) Which of the two came first?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Strengths that do not add (3 and 5 make 7) are lengths of arrows. Exchanging the wires turns w into −w. So the question is: given the sum, how long is the difference?

(a) $$\lvert z + w \rvert^2 + \lvert z - w \rvert^2 = 2\lvert z \rvert^2 + 2\lvert w \rvert^2$$, because the mixed terms cancel. So

$$\begin{aligned} &\lvert z - w \rvert^2 = 2 \cdot 9 + 2 \cdot 25 - 49 = 19, \\[4pt] &\lvert z - w \rvert = 4.36 \end{aligned}$$

(b) $$49 = 9 + 25 + 2 \cdot 3 \cdot 5\cos\varphi$$ gives $$\cos\varphi = \tfrac12$$, so 60°.

(c) That cannot be decided. If the first is 60° ahead or 60° behind, all four strengths are the same. The two cases are mirror images.

**Check.** With the angle: $$\lvert z - w \rvert^2 = 9 + 25 - 30\cos 60° = 19$$.

**Answer:** (a) 4.36. (b) 60°. (c) It cannot be decided.

</details>

**18.** Seen from a ship, the brightness of a lamp changes like $$\cos^4\theta$$, where θ turns at a steady speed.

- (a) Write $$\cos^4\theta$$ as a sum of cosines of multiples of θ.
- (b) What is the average brightness, if the greatest is 1?
- (c) Which part of the time is the lamp brighter than half?
- (d) The crew says: "The average of the cosine is 0, so the average of $$\cos^4$$ is $$0^4 = 0$$." What is wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A power of a cosine, and the word "average". Write the cosine as two arrows, multiply out, and only the part that does not turn is left in the average.

(a) $$\cos^4\theta = \tfrac{1}{16}\left(e^{i\theta} + e^{-i\theta}\right)^4$$. The binomial numbers are 1, 4, 6, 4, 1, and the speeds are 4, 2, 0, −2, −4:

$$\begin{aligned} \cos^4\theta &= \tfrac{1}{16}\left(2\cos 4\theta + 8\cos 2\theta + 6\right) \\[4pt] &= \tfrac38 + \tfrac12\cos 2\theta + \tfrac18\cos 4\theta \end{aligned}$$

(b) Both cosines have the average 0. The average brightness is $$\tfrac38 = 0.375$$.

(c) $$\cos^4\theta > \tfrac12$$ means $$\lvert\cos\theta\rvert > 0.8409$$, so θ is less than 32.8° from 0° or from 180°. That is $$\tfrac{4 \cdot 32.8°}{360°} = 0.364$$ of the time.

(d) The average of a power is not the power of the average. $$\cos^4\theta$$ is never negative, so its average can be 0 only if it is always 0.

**Check.** At θ = 0: $$\tfrac38 + \tfrac12 + \tfrac18 = 1$$. At 90°: $$\tfrac38 - \tfrac12 + \tfrac18 = 0$$.

**Answer:** (a) $$\tfrac38 + \tfrac12\cos 2\theta + \tfrac18\cos 4\theta$$. (b) 0.375. (c) 36% of the time. (d) A power must be taken before the average, not after it.

</details>

**19.** A machine shakes the floor of a laboratory with 10 swings per second, and a sensor on a table shows how the table answers. The floor swings as $$2\,e^{i\,30°}$$ and the table as $$5\,e^{i\,100°}$$.

- (a) Find the number H by which the table answers the floor.
- (b) Tomorrow the floor will swing as $$3 - 4i$$, again 10 times a second. How will the table swing?
- (c) The day after, the floor will swing as $$3 - 4i$$, but 20 times a second. How will the table swing?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** One swing goes in, one swing of the same frequency comes out. For one frequency such a thing is one multiplication, and a division finds the number.

(a) $$H = \tfrac{5}{2}\,e^{i\,(100° - 30°)} = 2.5\,e^{i\,70°}$$. The table swings 2.5 times as far and is 70° ahead, or 290° behind. For the arrow that is the same.

(b) $$3 - 4i = 5\,e^{-i\,53.13°}$$. So the table swings as $$12.5\,e^{i\,16.87°} = 11.96 + 3.63i$$.

(c) That cannot be said. H belongs to 10 swings per second. For another frequency the table has another number. Somebody must measure it again.

**Check.** The sizes in (b): $$\sqrt{11.96^2 + 3.63^2} = 12.5$$.

**Answer:** (a) $$2.5\,e^{i\,70°}$$. (b) As $$11.96 + 3.63i$$, with the size 12.5. (c) It cannot be decided, because H is known only for 10 swings a second.

</details>

**20.** A technician measures the ohms of a coil as $$3 + 4i$$ and calculates the current for 230 volts. The meter may be wrong by 0.1 ohm, in any direction of the plane.

- (a) Find the current.
- (b) By about how much can it be wrong?
- (c) Which error of the meter changes the **strength** of the current most, one in the direction of $$3 + 4i$$ or one across it?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A small error goes into a function, and you want the small error that comes out. That is the question of Step 5 of [lesson 7.11](/math/complex-numbers/functions-of-a-complex-number/): by which number is a small arrow multiplied?

(a) $$\tfrac{230}{3 + 4i} = \tfrac{230\,(3 - 4i)}{25} = 27.6 - 36.8i$$ amperes, with the size 46.

(b) For $$\tfrac{230}{z}$$ a small arrow is multiplied by $$-\tfrac{230}{z^2}$$. Its size is $$\tfrac{230}{25} = 9.2$$. An error of 0.1 becomes about 0.92 amperes, which is 2% of the current. The whole small disc of possible values becomes a small disc.

(c) The size of the current is $$\tfrac{230}{\lvert z \rvert}$$. An error along $$3 + 4i$$ changes the size of z fully, an error across it hardly at all. So the first one. The second turns the current instead.

**Check.** With $$1.02\,(3 + 4i)$$, which is an error of 0.1 along the arrow, the current has the strength $$\tfrac{46}{1.02} = 45.1$$. That is 0.9 less.

**Answer:** (a) $$27.6 - 36.8i$$ amperes. (b) By about 0.92 amperes. (c) An error in the direction of $$3 + 4i$$.

</details>

**21.** A house gets its electricity through three wires. The three voltages are a third of a turn apart, and all currents flow back through a fourth wire. An electrician wants to know how thick the fourth wire must be. All the machines are plain heaters, so each current is in step with its voltage.

- (a) Each wire carries 10 amperes. What flows in the fourth?
- (b) The three wires carry 10, 8 and 6 amperes. What flows in the fourth now?
- (c) One wire fails, and the other two carry 10 amperes each. And then?
- (d) Can the fourth wire ever carry more than the strongest of the three, if all three are at most 10 amperes?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "A third of a turn apart": the three directions are the third roots of 1, and the wire that collects everything carries their sum.

Let $$\omega = e^{i\,120°} = -0.5 + 0.866i$$.

(a) $$10\,(1 + \omega + \omega^2) = 0$$. Nothing.

(b) $$10 + 8\omega + 6\omega^2$$. Take away $$6\,(1 + \omega + \omega^2) = 0$$, and $$4 + 2\omega = 3 + 1.732i$$ is left. Its size is $$\sqrt{12} = 3.46$$ amperes.

(c) $$10 + 10\omega = -10\omega^2$$. The size is 10 amperes.

(d) No. Take away the smallest of the three as in (b). Then two arrows of lengths a and b are left, both at most 10, with 120° between them. The square of the sum is $$a^2 + b^2 - ab$$. If a is the larger one, that is $$a^2 - b\,(a - b)$$, so at most $$a^2$$.

**Check.** For (b) with the formula of (d): $$16 + 4 - 8 = 12$$.

**Answer:** (a) 0. (b) 3.46 A. (c) 10 A. (d) No.

</details>

**22.** The formula for cubic equations is used on $$x^3 = 6x + 4$$. It begins with a number u whose cube is $$2 + \sqrt{4 - 8} = 2 + 2i$$, and it ends with $$x = u + \tfrac2u$$. "There is an i in it, so the equation has no real solution," says a student.

- (a) Is that right? Look at the graph for x = 0 and x = 3.
- (b) Find u and x.
- (c) Find all solutions, in roots and without i.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The road leads through complex numbers, but the goal can still be real. That was the riddle of lesson 7.1. Now you can take the cube root.

(a) No. $$x^3 - 6x - 4$$ is −4 at 0 and 5 at 3, so it crosses the axis in between.

(b) $$2 + 2i$$ has the size $$\sqrt8$$ and the angle 45°. So u has the size $$\sqrt2$$ and the angle 15°. Then $$\tfrac2u$$ has the size $$\sqrt2$$ and the angle −15°. It is the mirror image of u, and the sum is real:

$$x = 2\sqrt2\cos 15° = 2.732$$

(c) The other cube roots have the angles 135° and 255°: $$2\sqrt2\cos 135° = -2$$ and $$2\sqrt2\cos 255° = -0.732$$. Since −2 is a solution, divide by x + 2:

$$x^3 - 6x - 4 = (x + 2)(x^2 - 2x - 2)$$

The quadratic gives $$1 \pm \sqrt3$$, so 2.732 and −0.732.

**Check.** The sum of the three is $$-2 + 2 = 0$$, and there is no $$x^2$$ term.

**Answer:** (a) No, there is a solution between 0 and 3. (b) $$u = \sqrt2\,e^{i\,15°}$$ and x = 2.732. (c) −2, $$1 + \sqrt3$$ and $$1 - \sqrt3$$.

</details>

**23.** The zeros of a real polynomial of degree 4 are the corners of a square. The centre of the square is 2, and one corner is 5. The leading coefficient is 1.

- (a) Find the other corners and the polynomial.
- (b) "Then the zeros of every polynomial $$z^4 + c$$ are the corners of a square." Is that right for real and for complex c?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Corners of a regular figure are the n-th roots of one number, moved to the centre. So do not multiply four brackets. Write one power.

(a) The arrow from the centre to the corner is 3. The four corners are $$2 + 3$$, $$2 + 3i$$, $$2 - 3$$ and $$2 - 3i$$, so 5, −1 and $$2 \pm 3i$$. All satisfy $$(z - 2)^4 = 81$$:

$$(z - 2)^4 - 81 = z^4 - 8z^3 + 24z^2 - 32z - 65$$

(b) $$z^4 = -c$$ has four solutions with the same size, each a quarter turn from the next. That is a square for every c, real or complex. The one exception is c = 0. Then all four zeros are 0, and the square has shrunk to a point.

**Check.** For (a): the sum of the zeros is $$5 - 1 + 4 = 8$$, and the product is $$-5 \cdot 13 = -65$$.

**Answer:** (a) −1 and $$2 \pm 3i$$, with $$z^4 - 8z^3 + 24z^2 - 32z - 65$$. (b) Yes, for every c except 0.

</details>

**24.** For thousands of years people wondered about Mars. It wanders through the stars in one direction, but about every two years it stops, goes **backwards** for some weeks, stops again and goes on. Take both orbits as circles around the Sun in one plane. The Earth is 1 unit from the Sun and needs 1 year. Mars is 1.524 units away and needs 1.881 years. At the time 0 both stand in the same direction from the Sun.

- (a) Write the arrow from the Earth to Mars at the time t (in years) as a complex number.
- (b) Take out the turning of the Earth as a factor. After what time do Sun, Earth and Mars stand like at the beginning again?
- (c) How far away is Mars at the nearest and at the farthest?
- (d) Show that Mars seems to go backwards at the time 0.

{% include figure.html name="mix7-mars" caption="Mars as seen from the Earth, over two years. The arrow from the Earth draws a path with a loop. In the loop Mars is nearest, and there it seems to go backwards." %}

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two things that go round, and one is watched from the other. Each is an arrow with a steady turn, and "seen from" is a difference.

(a) The Earth is at $$e^{2\pi i\,t}$$ and Mars at $$1.524\,e^{2\pi i\,t/1.881}$$. The arrow from the Earth to Mars is

$$z(t) = 1.524\,e^{2\pi i\,t/1.881} - e^{2\pi i\,t}$$

(b) $$z(t) = e^{2\pi i\,t}\left(1.524\,e^{-2\pi i\,t\,(1 - 1/1.881)} - 1\right)$$. The bracket shows the picture as seen by somebody who turns with the Earth. It repeats when its arrow has made one full turn: $$t\,(1 - 0.5316) = 1$$, so t = 2.135 years, or about 2 years and 7 weeks.

(c) The bracket has the size between $$1.524 - 1 = 0.524$$ and $$1.524 + 1 = 2.524$$. At the farthest Mars is almost five times as far away as at the nearest. That is why it is so much brighter in some months than in others.

(d) A turning arrow has the speed $$i\omega$$ times itself. At t = 0 both arrows point in the direction 1. The speed of the difference is

$$i\left(1.524 \cdot \tfrac{2\pi}{1.881} - 2\pi\right) = i\,(5.09 - 6.28) = -1.19i$$

Mars stands in the direction 1 and moves in the direction −i, so clockwise. But both planets go round counter-clockwise. The Earth is faster and overtakes Mars on the inside, as a car on the motorway makes a slower one seem to go backwards.

**Check.** Seen from the Earth, the direction of Mars is 5.8° at t = −0.05 and −5.8° at t = 0.05. It falls, so Mars goes backwards.

**Answer:** (a) $$1.524\,e^{2\pi i\,t/1.881} - e^{2\pi i\,t}$$. (b) After 2.135 years. (c) 0.524 and 2.524 units. (d) The speed at t = 0 is $$-1.19i$$, clockwise, against the direction of both orbits.

</details>

## After the twenty-four

Mark each problem: the answer agrees, and you could defend every step. Then sort your misses.

- **You added sizes in place of arrows.** Problems 1, 17, 19 and 21. A strength, a loudness and an amplitude are lengths. Before you add, ask for the angle. Steps 2 and 3 of [lesson 7.9](/math/complex-numbers/rotating-arrows/) are the place to read again.
- **You lost a full turn or a second root.** Problems 2, 10, 16 and 22. An angle from a single look is known only up to a full turn. [Lesson 7.6](/math/complex-numbers/powers-and-roots/) shows what that does to roots, and Step 7 of [lesson 7.11](/math/complex-numbers/functions-of-a-complex-number/) what it does to a program.
- **You multiplied out where one power or one turn would do.** Problems 4, 21, 23 and 24. If a figure is regular or something turns steadily, take the turn out as a factor first.
- **You used a rule for real numbers without asking whether it holds.** Problems 5, 12 and 18. Roots of products, "no zero, so no factor", averages of powers.
- **You stopped at the first answer.** Three squares (problem 4), a hidden mirror pair (problem 15), an answer that nobody can give (problems 2, 17 and 19).

<details class="check" markdown="1">
<summary>Which lessons each problem draws on</summary>

| Problems | Lesson |
| --- | --- |
| 5, 22 | [Why i Had to Be Invented](/math/complex-numbers/why-i-had-to-be-invented/) |
| 1, 5, 20 | [Arithmetic with Complex Numbers](/math/complex-numbers/arithmetic-with-complex-numbers/) |
| 9, 17 | [The Complex Plane](/math/complex-numbers/the-complex-plane/) |
| 4, 14 | [Multiplying Is Turning and Stretching](/math/complex-numbers/multiplying-is-turning-and-stretching/) |
| 2, 6 | [Euler's Formula](/math/complex-numbers/eulers-formula/) |
| 10, 21, 22, 23 | [Powers and Roots](/math/complex-numbers/powers-and-roots/) |
| 8, 18 | [Trigonometry from Exponentials](/math/complex-numbers/trigonometry-from-exponentials/) |
| 3, 11 | [Hyperbolic Functions](/math/complex-numbers/hyperbolic-functions/) |
| 1, 6, 13, 19, 24 | [Rotating Arrows](/math/complex-numbers/rotating-arrows/) |
| 7, 12, 15, 23 | [The Fundamental Theorem of Algebra](/math/complex-numbers/fundamental-theorem-of-algebra/) |
| 16, 20 | [Functions of a Complex Number](/math/complex-numbers/functions-of-a-complex-number/) |

</details>

With 19 or more right you are ready for the [paper lab](/math/complex-numbers/paper-lab/) of this stage.
