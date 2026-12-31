---
title: "Stage 11 Mixed Practice"
description: "Twenty-four problems from the whole stage on series and approximation, in no order and without labels, each with a complete solution. You practise the choices that nobody makes for you outside a textbook: does this sum have a value at all, and which test sees it? How many terms are enough? And what is small here, compared with what?"
kind: practice
level: Intermediate
time: 3 h
math: true
prereqs:
  - /math/series-and-approximation/stirling-and-asymptotic-formulas/
next:
  - /math/series-and-approximation/paper-lab/
---

In the lesson on tests every series wants to be tested. Outside, a series does not say what it wants. Often there is not even a series, only a cable on a boat, a hat full of names, a counter that clicks. You have to see that something is being added up without end, or that something small is hiding behind something large.

This page has twenty-four problems from all eight lessons, in no order. Some also need the logarithms of Stage 4, the arrows of Stage 7 or an area from Stage 10.

## How to work

The four moves stay the same, in writing:

1. **Asked.** A value, a yes or no, a first correction, a guarantee, a mistake to be found? How exact must it be?
2. **Plan.** For a *sum*, look at the size of the terms first. Do they go to 0? How fast: like a power, like a geometric series, like something with a factorial? Do they have signs? For a *formula*, name the small quantity, and say what it is small compared with. Only then choose a method.
3. **Work.** Write down one term more than you need. It tells you how good the rest is.
4. **Close.** Compare with a value that you know, or put a number into both sides.

Every solution opens with a line called **Recognise it**. It says what in the wording gives the kind of problem away. Read it even where you were right.

Some answers are "there is none". In several problems somebody has been there before you and has made a mistake.

Do them in two sittings of twelve.

## Problems 1 to 12

**1.** Which of these sums over n = 1, 2, 3, … have a value? Do not calculate it. Name the test, and give the reason in one line.

- (a) n/(n² + 1)
- (b) n³/3ⁿ
- (c) (−1)ⁿ/√n
- (d) (n/(n + 1))ⁿ
- (e) sin(1/n²)
- (f) 1/(n(n + 2)). For this one you can even find the value.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** For each one ask the same questions in the same order (lesson 11.2). Do the terms go to 0? What do they look like for large n? Are there signs?

(a) No. For large n the term looks like 1/n. Limit comparison with the harmonic series.

(b) Yes. The quotient of neighbours goes to ⅓. A power has no chance against a geometric series. Ratio test.

(c) Yes. The signs alternate, and the sizes fall steadily to 0. Without the signs it would have no value, because the exponent is only ½. So it converges conditionally.

(d) No. The term is 1/(1 + 1/n)ⁿ, and that goes to 1/e, not to 0. The very first question settles it.

(e) Yes. For small u the sine is about u. So the term looks like 1/n². Limit comparison.

(f) Yes, compare with 1/n². And with partial fractions it is ½(1/n − 1/(n + 2)). In the sum everything cancels except ½(1 + ½) = ¾.

**Check.** For (f): ⅓ + ⅛ + 1/15 + 1/24 = 0.567. The tail from the fifth term on is ½(1/5 + 1/6) = 0.183. Together 0.75 ✓.

**Answer:** (a) No. (b) Yes. (c) Yes, conditionally. (d) No, the terms go to 1/e. (e) Yes. (f) Yes, ¾.

</details>

**2.** Three friends want to decide by chance who does the dishes, and each of them shall have exactly the same chance. All they have is one coin.

They toss it twice. Heads-heads: Ada. Heads-tails: Bo. Tails-heads: Cleo. Tails-tails: it does not count, and they start again.

- (a) Add up Ada's chance over all rounds. Is it really ⅓?
- (b) "But the game may never end," says Bo. How likely is that?
- (c) How many tosses does it take on average?
- (d) Somebody has a shorter idea: "Toss once. Heads: Ada. Tails: toss again for the other two." What is wrong with it?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Start again" is a geometric series. Each round is a copy of the first one, with the factor ¼.

(a) In the first round ¼. In the second one ¼ · ¼, because the first must have failed. And so on:

$$\frac14 + \frac1{16} + \frac1{64} + \dots = \frac{1/4}{1 - 1/4} = \frac13$$

You could have known it without a sum. In each round all three have the same chance, so nobody is ever favoured.

(b) The chance that n rounds fail is 1/4ⁿ, and that goes to 0. So it is 0. It *can* happen, but no bet on it is ever worth anything.

(c) The number of rounds is 1 with the chance ¾, 2 with ¼ · ¾, and so on. The mean is the sum of n · ¾ · (¼)ⁿ⁻¹. Differentiate the geometric series (lesson 11.3): the sum of n xⁿ⁻¹ is 1/(1 − x)². So

$$\frac34 \cdot \frac{1}{(3/4)^2} = \frac43$$

That is 4/3 rounds, or 8/3 tosses.

(d) Ada gets ½, the others ¼ each. With a fixed number of tosses it can never work. After k tosses every chance is a fraction with 2ᵏ below, and ⅓ is not such a fraction. *A game without an upper limit is the price for a fair third.*

**Check.** Three times ⅓ is 1, so nothing is left for "never" ✓.

**Answer:** (a) Yes. (b) 0. (c) 8/3 tosses. (d) It gives ½, ¼, ¼, and no fixed number of tosses gives ⅓.

</details>

**3.** A hiking app measures a trail on the map. That is too short, because the map does not know about slopes. If the ground rises by s metres on each metre of map, the way is longer by the factor √(1 + s²). To save the battery, the app takes 1 + s²/2.

- (a) Is the result too long or too short? Give a guarantee for the miss.
- (b) Up to which slope is the factor right to one thousandth?
- (c) A trail has 12 kilometres on the map and the slope 0.25 everywhere, up or down. How many metres does the app add? How many would be right?
- (d) A round trail begins and ends at the hut. "So the mean slope is 0," says a programmer, "and nothing has to be added." And for a trail with the slope 0.3 on one half and 0.1 on the other they put in the mean 0.2. What is going wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A root of "1 plus something small". The small thing is s², and the binomial series has alternating signs.

(a) √(1 + u) = 1 + u/2 − u²/8 + … with u = s². For u below 1 the signs alternate and the terms fall. So the app is too long, by at most s⁴/8.

(b) s⁴/8 ≤ 0.001 gives s⁴ ≤ 0.008, so s ≤ 0.299. (That is what the guarantee promises. The true border is 0.302.) That is a slope of 30 per cent, or 17 degrees. Few trails are steeper for long.

(c) 12,000 · 0.25²/2 = 375 metres. Exactly: 12,000 · 0.030776 = 369 metres. The app is 6 metres off. The bound says 5.9, and the difference is 5.7 ✓.

(d) What makes the way longer is s², and that is never negative. Down does not take back what up has added. So you must take the mean of the *squares*. On the round trail that is not 0. For the second trail it is (0.09 + 0.01)/2 = 0.05, so 2.5 per cent more. With the mean slope 0.2 it would be 0.04 and 2 per cent. *First square, then average.*

**Check.** For s = 1 the factor is √2 = 1.414, and the app says 1.5. The miss 0.086 is below ⅛ ✓.

**Answer:** (a) Too long, by at most s⁴/8. (b) 0.299. (c) 375 metres, right would be 369. (d) The mean of the squares counts, not the square of the mean.

</details>

**4.** Find the limits. L'Hôpital's rule would do it, but a series does it in one line.

- (a) (√(1 + x) − 1 − x/2)/x² for x → 0
- (b) (x − tan x)/x³ for x → 0
- (c) n²($$e^{1/n}$$ − 1 − 1/n) for n → ∞
- (d) (cos x − $$e^{-x^2/2}$$)/x⁴ for x → 0
- (e) (1 + 1/n)ᴺ/eⁿ with N = n², for n → ∞. A student says: "(1 + 1/n)ⁿ goes to e, so its n-th power divided by eⁿ goes to 1."

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Below stands a power, above a difference whose first terms cancel. The limit is the coefficient of the first term that survives (lesson 11.4).

(a) √(1 + x) = 1 + x/2 − x²/8 + … So −⅛.

(b) tan x = x + x³/3 + … So −⅓.

(c) With x = 1/n: $$e^x - 1 - x = x^2/2 + \dots$$ So ½.

(d) cos x = 1 − x²/2 + x⁴/24, and $$e^{-x^2/2} = 1 - x^2/2 + x^4/8$$. So 1/24 − 1/8 = −1/12. The two functions agree up to the third order. That is why a cosine and a bell look so much alike near the top.

(e) Take the logarithm: n² ln(1 + 1/n) − n = n² (1/n − 1/(2n²) + …) − n = −½ + … So the limit is $$e^{-1/2} = 0.607$$. The student has forgotten that a small relative miss, 1/(2n), is made n times. *In an exponent the difference must go to 0, not only the quotient to 1.*

**Check.** For n = 1,000 the machine gives 0.6067 in (e). And (cos 0.1 − $$e^{-0.005}$$)/0.0001 = −0.0831 ✓.

**Answer:** (a) −⅛. (b) −⅓. (c) ½. (d) −1/12. (e) 0.607, not 1.

</details>

**5.** On a small sailing boat the cable of the fridge carries 10 amperes, always in the same direction. The compass is half a metre away from it. Around a single long straight wire there is a magnetic field of 0.2 · I/r microtesla, with I in amperes and the distance r in metres. The part of the Earth's field that turns a compass has about 20 microtesla.

- (a) How strong would the field of *one* wire be?
- (b) But in the cable there are two wires, 3 millimetres apart. The current goes in through one and comes back through the other. Let one wire have the distance r and the other r + d. Find the first term of the total field for small d.
- (c) A special cable has four wires side by side, with the currents +, −, −, + and the distances r, r + d, r + 2d, r + 3d. (Take 10 amperes in each.) What is the first term now?
- (d) An electrician wants to measure the current and puts a measuring ring around the whole cable. It shows 0. Is the fridge broken?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A difference of two nearly equal things. The large part cancels, and the answer is what is left. What is small? d compared with r.

(a) 0.2 · 10/0.5 = 4 microtesla. That is a fifth of what turns the needle. It could be off by ten degrees, and on a boat that is a rock in the wrong place.

(b) 1/(r + d) = (1/r)(1 − d/r + d²/r² − …). The first term cancels:

$$0.2\,I\left(\frac1r - \frac{1}{r + d}\right) \approx 0.2\,I\,\frac{d}{r^2}$$

That is 0.2 · 10 · 0.003/0.25 = 0.024 microtesla. It is weaker by the factor d/r = 0.006, and the compass notices nothing.

(c) The order d/r: −1 − 2 + 3 = 0 (with the signs −, −, +). It cancels as well. The order d²/r²: −1 − 4 + 9 = 4. So the field is 0.2 · I · 4d²/r³ = 0.00058 microtesla. *Each cancellation costs one more power of d/r.*

(d) No. The ring adds up all currents that run through it, wherever they run. Ten amperes in and ten amperes back make 0, and here the distance d does not matter. You have to put the ring around one of the wires. This is also how the safety switch in a house works. If the sum is *not* 0, some current is taking another way home, perhaps through a person.

**Check.** By machine: 0.02386 for (b), 0.00056 for (c) ✓.

**Answer:** (a) 4 microtesla. (b) 0.2 I d/r², 0.024. (c) 0.8 I d²/r³, 0.00058. (d) No, the two currents cancel in the ring.

</details>

**6.** True or false? Give a reason or a counterexample.

- (a) "The terms go to 0, so the sum has a value."
- (b) "All terms are positive, and each is smaller than the one before by some factor below 1. So the ratio test says that the sum has a value."
- (c) "If the sum of aₙ has a value, and all aₙ are positive, then the sum of aₙ² has one too."
- (d) The same as (c), but without "positive".
- (e) "A power series around 0 converges at x = −3. So it converges at x = 2.9."
- (f) "The Taylor series of f around 0 converges for every x. So its sum is f(x)."

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** These are sentences with a hidden "always". Try the usual suspects: 1/n, (−1)ⁿ/√n, and the flattest function of lesson 11.4.

(a) False. The harmonic series.

(b) False, and again it is the harmonic series. The factor is n/(n + 1), always below 1. But it goes *to* 1. The test asks for a fixed number q below 1 that all the factors stay under.

(c) True. The aₙ go to 0. So from some place on they are below 1, and there aₙ² < aₙ.

(d) False. (−1)ⁿ/√n has a value, by the alternating rule. The squares are 1/n.

(e) True. The radius is at least 3, and 2.9 lies inside. (At x = 3 itself nothing is certain.)

(f) False. For $$e^{-1/x^2}$$, with the value 0 at 0, all coefficients are 0. Its series converges everywhere, to the wrong function. You have to show that the *miss* goes to 0.

**Check.** The counterexample in (b) has the quotients ½, ⅔, ¾, … ✓.

**Answer:** (a) False. (b) False. (c) True. (d) False. (e) True. (f) False.

</details>

**7.** Ten friends write their names on slips and put them into a hat. Each draws one, to find out whom they will give a present to. If somebody draws their own name, all slips go back and they start again.

For n friends, counting shows: the chance that nobody draws their own name is

$$1 - 1 + \frac1{2!} - \frac1{3!} + \dots \pm \frac1{n!}$$

- (a) Test this for three friends by writing down all possibilities.
- (b) How likely is a good draw with ten friends? How far is that from the value for infinitely many? Give a guarantee.
- (c) A company with 1,000 people wants to do the same. "With so many people it will hardly ever work!" "On the contrary, with so many people nobody will ever draw themselves!" Who is right?
- (d) How many times must they draw on average?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Factorials below, alternating signs. It is the series of $$e^x$$ with x = −1.

(a) The slips A, B, C can come out in six orders. Nobody has their own name in BCA and CAB. That is 2 of 6, or ⅓. The formula: ½ − ⅙ = ⅓ ✓.

(b) The endless sum is 1/e = 0.367879. With ten friends you stop at 1/10!. The next term is 1/11! = 0.000000025, and the signs alternate. So the chance is 0.3678794, and seven digits do not change any more, however many people there are.

(c) Neither. Each person draws themselves less often, only once in 1,000 times. But there are 1,000 people who can do it. The two cancel, and the chance is 0.3679 for ten friends as for a thousand.

(d) The mean is 1 divided by the chance (see Problem 2), so e = 2.718 times.

**Check.** For four friends: ½ − ⅙ + 1/24 = 0.375 = 9/24 ✓.

**Answer:** (b) 0.367879, within 0.000000025. (c) Neither, it is the same. (d) e times, about 2.7.

</details>

**8.** An artist piles up concrete cubes. The first one has the side 1 metre, the second 1/√2, the third 1/√3, the n-th 1/√n. "The tower will have no end," the artist tells the city.

- (a) How high will it be? How many cubes does it take for 10 metres? Lesson 10.13 found that 1 + 1/√2 + … + 1/√N is about 2√N − 1.46.
- (b) How large is the surface of all cubes together?
- (c) How much concrete is needed for the endless tower? First show that it is less than 3 cubic metres. Then find it with a miss of less than one thousandth, from ten cubes and a tail. The first ten bring 1.99534.
- (d) The city's lawyer says: "Infinitely high, but 2.6 cubic metres? One of the two is wrong." What do you say?

{% include figure.html name="mix11-tower" caption="The first twelve cubes of the tower. They get smaller, but so slowly that the tower never stops growing." %}

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Three sums over powers of n. The exponent decides: above 1 there is a value, at 1 or below there is none.

(a) The sides are 1/n^½. The exponent is ½, so the sum has no value. The tower passes every height. For 10 metres: 2√N = 11.46, so N = 32.8. It takes 33 cubes.

(b) A cube with the side 1/√n has the surface 6/n. That is six times the harmonic series. No value either.

(c) The volumes are 1/$$n^{1.5}$$. The exponent is above 1. A bound: 1 plus the integral of $$x^{-1.5}$$ from 1 on, and that is 1 + 2 = 3. Closer: the tail from the eleventh cube on is about the integral from 10.5 on, 2/√10.5 = 0.61721. Together 2.61255. How sure is that? The curve is bent upwards, so this tail is a little too large. The straight lines of lesson 11.8 give one that is too small, the area from 11 on and half of the eleventh cube: 2/√11 + ½ · 1/$$11^{1.5}$$ = 0.61673. So the volume lies between 2.6120 and 2.6126. (Exactly: 2.61238.)

(d) Both are right. A length, an area and a volume have different exponents, and the border runs between them. The small cubes add a lot to the height and nearly nothing to the weight. In reality the lawyer can sleep well. After a million cubes the side is a millimetre, and the tower is only 2 kilometres high.

**Check.** 32 cubes give 9.94 metres, 33 give 10.12 ✓.

**Answer:** (a) No limit, 33 cubes for 10 metres. (b) No limit. (c) Between 2.6120 and 2.6126 cubic metres. (d) Both are right.

</details>

**9.** You need √2 to ten digits, and your calculator can only add, multiply and divide. Leonhard Euler had a trick for this. It begins with a good fraction: 7/5 = 1.4, and (7/5)² = 49/25 is nearly 2.

- (a) Show that √2 = $$1.4 \cdot \bigl(1 - \tfrac{1}{50}\bigr)^{-1/2}$$.
- (b) Use the first five terms of the binomial series.
- (c) How large is the miss at most?
- (d) Do the same for √3, starting with 7/4. Take four terms. How many digits are right?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Many digits, little effort": first shrink, then sum (lesson 11.5). The better the first fraction, the smaller the thing that you expand.

(a) 49/25 = 2 · 49/50 = 2(1 − 1/50). So 2 = (49/25)/(1 − 1/50). Take the root.

(b) The coefficients of $$(1 - x)^{-1/2}$$ are 1, ½, ⅜, 5/16, 35/128. With x = 0.02:

$$\begin{aligned} & 1 + 0.01 + 0.00015 \\[4pt] &\quad + 0.0000025 + 0.00000004375 \end{aligned}$$

That is 1.01015254375. Times 1.4: 1.41421356125.

(c) All terms are positive, so you need the geometric cap. The next term is (63/256) · 0.02⁵ = 7.9 · 10⁻¹⁰. Each later one is less than 0.02 times the one before. So the miss is at most 1.4 · 7.9 · 10⁻¹⁰/0.98 = 1.2 · 10⁻⁹, and the true value lies above. With this next term you get 1.4142135624, and that is right to the last digit.

(d) 49/16 = 3 · 49/48, so √3 = 1.75 · $$(1+1/48)^{-1/2}$$. The terms are 1 − 0.0104167 + 0.0001628 − 0.0000028 = 0.9897433. Times 1.75: 1.7320507. The first term that was left out is 1.75 · (35/128)/48⁴ = 0.00000009. The signs alternate, so the miss is smaller than that, and the true value lies above. Seven digits are right. (True: 1.7320508.) For ten digits you need six terms.

**Check.** √2 = 1.41421356237 ✓.

**Answer:** (b) 1.41421356125. (c) At most 1.2 · 10⁻⁹. (d) 1.7320507, and seven digits are right.

</details>

**10.** The picture shows a curve and three of its Taylor polynomials, all around the same place. They have the orders 1, 2 and 3.

{% include figure.html name="mix11-portrait" caption="One curve, drawn thick, and three polynomials A, B and C around the same place." %}

- (a) Where is the place of contact?
- (b) Which letter has which order?
- (c) What signs do f, f′, f″ and f‴ have at this place?
- (d) At x = 4 the polynomial of order 3 is farther from the curve than the one of order 2. Has something gone wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A picture of agreement. Look where all lines touch, then who stays longest.

(a) At x = 1. There all four meet, and with the same direction.

(b) C is a straight line, so it has the order 1. A is a parabola, open downwards: order 2. B turns twice: order 3. Near x = 1 it also stays with the curve longest.

(c) f > 0, because the point lies above the axis. f′ > 0, because the line rises. f″ < 0, because the parabola lies below the line. f‴ < 0: to the right of the place the cubic lies *below* the parabola, to the left above it. The difference between the two is ⅙ f‴ · (x − 1)³.

(d) No. "Better" is a promise for places near 1. At x = 4 the distance is 3, and 3³ = 27. Every polynomial goes off to infinity in the end, and the one with the higher power does it faster.

**Check.** The curve is 2 sin(x − ½). At x = 1: f = 0.96, f′ = 1.76, f″ = −0.96, f‴ = −1.76 ✓.

**Answer:** (a) x = 1. (b) C 1, A 2, B 3. (c) +, +, −, −. (d) No, that far away the order promises nothing.

</details>

**11.** You stand at the wall of a house in a street that is 34 metres wide and has a long smooth wall on the other side. You clap once. The sound runs across, comes back, runs across again. The n-th echo has gone n times as far as the first. So its pressure is 1/n of the first one, and its energy is 1/n².

- (a) At which times do the echoes come? Sound goes 340 metres a second.
- (b) How much energy do all echoes bring together, compared with the first? The sum of all 1/n² is 1.645.
- (c) After how many echoes have 99 per cent of the energy arrived?
- (d) A friend says: "If I send claps in the right rhythm, one every 0.2 seconds, all the echoes arrive at the same moment, and their *pressures* add up. Then it gets infinitely loud!" Does it?
- (e) In reality each reflection costs something. Let the pressure be 0.9ⁿ/n. What is the sum now?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The same echoes, once with the exponent 2, once with 1. Which one counts depends on what adds up.

(a) 68 metres there and back, so every 0.2 seconds.

(b) 1.645 times the energy of the first one.

(c) The tail after N echoes is about 1/(N + ½). It must be 1 per cent of 1.645, that is 0.01645. So N + ½ = 60.8. After 60 echoes a hair is missing, after 61 it is done. That takes 12 seconds, and by then they are far too weak to hear.

(d) On paper it does. 1 + ½ + ⅓ + … has no value. But it grows like ln N. After a minute of clapping, with 300 echoes, the sum is only about 6.3. To get to 20 you would have to clap for more than a year. "Infinitely loud" is true and means nothing.

(e) It is the series of −ln(1 − x) with x = 0.9: −ln 0.1 = 2.30. *A tiny loss at each step turns the endless growth into a small number.* (See lesson 11.6, the note that fills the shower.)

**Check.** ln 300 + 0.577 = 6.28 ✓. For 20 you need $$e^{19.42}$$ = 2.7 · 10⁸ echoes, and at five a second that is 1.7 years ✓.

**Answer:** (a) Every 0.2 seconds. (b) 1.645. (c) After 61. (d) Only on paper, it grows like a logarithm. (e) 2.30.

</details>

**12.** For which x does the Taylor series converge? Give the radius, and find it *without* a single coefficient.

- (a) 1/(x² + 9), around 0
- (b) the same function, around 4
- (c) tan x, around 0
- (d) ln(1 + x), around 2
- (e) x/($$e^x$$ − 1), around 0
- (f) √(x² − 2x + 5), around 1

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The radius is the distance to the nearest bad place, and the bad place may lie off the line (lesson 11.3).

(a) x² + 9 = 0 at x = ±3i. From 0 that is the distance 3.

(b) From 4 to 3i: √(16 + 9) = 5.

(c) The cosine is 0 at ±π/2. So π/2.

(d) Bad at x = −1. From 2 that is 3.

(e) Is 0 itself a bad place? No. There the fraction goes to 1, and the hole can be filled. But $$e^x = 1$$ also at x = ±2πi, ±4πi, … (lesson 7.5), and there the top is not 0. So 2π.

(f) A root is bad where its inside is 0: x = 1 ± 2i. From 1 that is the distance 2.

**Check.** For (a) with a coefficient: 1/(9(1 + x²/9)) is a geometric series in x²/9, so x² < 9 ✓.

**Answer:** (a) 3. (b) 5. (c) π/2. (d) 3. (e) 2π. (f) 2.

</details>

## Problems 13 to 24

**13.** A tennis club wants to cover a court with an arched roof. In the cross-section the roof is a parabola, w = 16 metres wide and h = 2 metres high in the middle. How long must the sheets be?

- (a) With x measured from the middle, the slope of the arch is 8hx/w². Write the length as an integral.
- (b) Expand the root, and show that the length is about

$$w\left(1 + \frac83\,q^2 - \frac{32}{5}\,q^4\right) \quad\text{with } q = \frac hw$$

- (c) How long are the sheets? Between which two values does the true length lie?
- (d) A worker lays a 16-metre strip of flooring in a hall that is 16 metres wide, but by mistake the strip is 10 centimetres too long. It is fixed at both walls. How high does it bulge in the middle? Guess first.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A length with a root under the integral, and a flat arch. So the slope is small, and its square is smaller still.

(a) By lesson 10.11, twice the half:

$$L = 2\int_0^{w/2}\sqrt{1 + \left(\frac{8hx}{w^2}\right)^2}\,dx$$

(b) √(1 + u²) = 1 + u²/2 − u⁴/8 + … The integral of x² up to w/2 is w³/24, that of x⁴ is w⁵/160. So

$$2 \cdot \frac12 \cdot \frac{64h^2}{w^4} \cdot \frac{w^3}{24} = \frac83\,\frac{h^2}{w}$$

and in the same way 2 · ⅛ · 4096h⁴/w⁸ · w⁵/160 = (32/5) h⁴/w³.

(c) q = 0.125. The two terms bring 16 · 0.041667 = 0.6667 and 16 · 0.0015625 = 0.0250. The slope is at most 4q = 0.5, so the signs alternate and the terms fall. The length lies between 16.6417 and 16.6667 metres.

(d) The excess is about (8/3) h²/w = 0.1. So h² = 0.6, and h = 0.77 metres. Most people guess a few centimetres. *A square turned round is a root, and the root of something small is much larger than the thing itself.* Railway tracks in the summer sun do the same.

**Check.** By machine the length in (c) is 16.6437 ✓. In (d) q = 0.048, so the next term is 16 · 6.4 · 0.0000055 = 0.0006 metres, small beside the 0.1 ✓.

**Answer:** (c) Between 16.6417 and 16.6667 metres. (d) About 77 centimetres.

</details>

**14.** Hot things glow, and the glow is made of light particles, the *photons*. In the lab of Stage 10 Planck counted the energy. In suitable units the number of photons and their energy are

$$\begin{aligned} N &= \int_0^\infty\frac{x^2}{e^x - 1}\,dx \\[4pt] E &= \int_0^\infty\frac{x^3}{e^x - 1}\,dx \end{aligned}$$

Here x is the energy of one photon in units of kT, the typical heat energy.

- (a) Write 1/($$e^x$$ − 1) as a geometric series in $$e^{-x}$$.
- (b) Integrate term by term, and write N as a sum.
- (c) Lesson 10.13 found 1.202 for the sum of all 1/n³. And E = π⁴/15 = 6.494. How much energy does a photon of the glow carry on average?
- (d) Which share of the photons comes from the first term alone? And of the energy? What does it mean physically to keep only the first term?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A fraction with "something − 1" below, and the something is large most of the time. That is a geometric series in disguise.

(a) Divide above and below by $$e^x$$:

$$\begin{aligned} \frac{1}{e^x - 1} &= \frac{e^{-x}}{1 - e^{-x}} \\[4pt] &= e^{-x} + e^{-2x} + e^{-3x} + \dots \end{aligned}$$

It converges for every x > 0. May you integrate it piece by piece, all the way from 0 to infinity? After n pieces the rest is $$e^{-nx}/(e^x - 1)$$, and $$e^x - 1$$ is larger than x. So in N there is less missing than the integral of $$x\,e^{-nx}$$, and that is 1/n². It goes to 0, so you may. For E it works in the same way.

(b) The integral of $$x^2e^{-nx}$$ is 2/n³ (put u = nx, then Γ(3) = 2). So N = 2(1 + ⅛ + 1/27 + …).

(c) N = 2.404, and E/N = 6.494/2.404 = 2.70. So a photon carries 2.70 kT on average. For the glow of the Sun, with 5,800 degrees above absolute zero, that is a colour in the near infrared.

(d) For the photons 1/1.202 = 83 per cent. For the energy the integral of $$x^3e^{-x}$$ is 6, and 6/6.494 = 92 per cent. The first term says that 1/($$e^x$$ − 1) ≈ $$e^{-x}$$. That is good where x is large, for blue light. It is the law that Wien had found before Planck. It fails for infrared light, where x is small, and there it was noticed.

**Check.** With only the first term, E/N would be 6/2 = 3. The other terms add mainly weak photons, so the true mean is lower ✓.

**Answer:** (b) 2(1 + 1/8 + 1/27 + …). (c) 2.70 kT. (d) 83 and 92 per cent. It is the law for blue light.

</details>

**15.** For homework each pupil has to roll a die 600 times and count. One pupil hands in: 100 ones, 100 twos, 100 threes, 100 fours, 100 fives, 100 sixes. "Perfect," the pupil says. "Exactly as it should be."

- (a) How likely is this result? Write it with factorials, then find it with Stirling's formula.
- (b) How likely is 91, 109, 100, 100, 100, 100, compared with it?
- (c) "But it is the *most likely* result of all!" says the pupil. That is true. So why does the teacher not believe it?
- (d) What would you expect from honest work?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A quotient of large factorials whose main parts cancel. Then only the roots are left, and the root is what a probability needs (lesson 11.8).

(a) 600!/(100!)⁶ divided by 6⁶⁰⁰. The powers cancel. Above stands √(2π · 600), below (√(2π · 100))⁶. That is

$$\frac{\sqrt6}{(200\pi)^{5/2}} = 2.5 \cdot 10^{-7}$$

One in four million.

(b) The quotient is 100! · 100!/(91! · 109!). With d = 9 it is about $$e^{-d^2/100} = e^{-0.81} = 0.44$$. So it is almost half as likely.

(c) Every single result is very unlikely, this one a little less than the others. That alone proves nothing. But you have to compare *stories*. If somebody rolls honestly, a perfect table comes once in four million. If somebody makes up numbers and wants them to look right, it comes easily. Even if only one inventor in a hundred writes down the perfect table, it fits the second story forty thousand times better.

(d) Deviations of about 9. For each number the counts scatter by about √(600 · ⅙ · ⅚) = 9 around 100. (Stage 14 explains this.) By (b) you see that a shift of 9 costs only half of the chance, and there are very many ways to shift. *Data that are too good are bad data.* Real frauds in science have been found in this way.

**Check.** The exact chance is 2.46 · 10⁻⁷ ✓, and the exact quotient in (b) is 0.446 ✓.

**Answer:** (a) 2.5 · 10⁻⁷. (b) 0.44 times as likely. (c) Because an invented table looks like this much more often than an honest one. (d) Deviations of about 9.

</details>

**16.** A robot stands in a field and looks east. Before each step it turns left by 60°. Its first step is 1 metre long, the second ½, the third ⅓, the n-th 1/n metre.

- (a) How long is its whole way?
- (b) Does it get near a certain point? Which rule tells you?
- (c) Where is this point? Write the steps as arrows in the plane of complex numbers.
- (d) The robot of a neighbour does the same, but turns by 0.6° each time. Does it settle too? What is different?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Steps with a constant turn are the powers of one arrow z of the length 1. And a sum of zⁿ/n is a logarithm.

(a) 1 + ½ + ⅓ + … has no value. The way is endless.

(b) Yes. After six turns the robot looks in the same direction again, and six arrows of the same length would cancel. So the sums of the directions stay small, and the lengths fall steadily to 0. That is Dirichlet's rule (lesson 11.2).

(c) With z = $$e^{i\pi/3}$$ the n-th step is zⁿ/n. The sum is −ln(1 − z). By lesson 11.3 this also holds on the edge, as soon as the series converges. Now z = ½ + 0.866i, so 1 − z = ½ − 0.866i. That is an arrow of the length 1 with the direction −60°. Its logarithm is 0 − iπ/3. So

$$-\ln(1 - z) = 0 + \frac\pi3\,i$$

The point lies *exactly north* of the start, π/3 = 1.047 metres away. It turned by a sixth of a circle, and it ends at a sixth of 2π. Is that a rule? No. For the angle θ the direction of 1 − z is (θ − π)/2, so the robot ends (π − θ)/2 to the north. Only at 60° is this the same as θ.

(d) Yes, by the same rule. But here 1 − z has the length 2 sin 0.3° = 0.01047, and −ln 0.01047 = 4.56. So the end lies 4.56 metres to the east and 1.57 metres to the north. (The direction of 1 − z is −89.7°.) The robot needs 600 steps for one turn, and it swings around its end in wide loops first. The smaller the angle, the farther away the end. For 0° there is none.

{% include figure.html name="mix11-robot" caption="The first forty steps of the robot that turns by 60 degrees. The way is endless, and still it closes in on one point, straight north of the start." %}

**Check.** After 1,000 steps the machine finds the place (−0.001, 1.047), one thousandth from the promised point. That is the length of its last step ✓.

**Answer:** (a) Endless. (b) Yes, by Dirichlet's rule. (c) 1.047 metres north of the start. (d) Yes, but 4.8 metres away, and only after long loops.

</details>

**17.** A jury gives two marks, a and b. A program melts them into one, with a dial p:

$$M_p = \left(\frac{a^p + b^p}{2}\right)^{1/p}$$

For p = 1 that is the usual mean. A large p favours the better mark, a negative p the worse one. But at p = 0 the program stops: "division by zero".

- (a) Take the marks 2 and 8. What does the dial give at p = 1 and at p = −1?
- (b) What should it show at p = 0? Use $$a^p = e^{p\ln a}$$ and go to first order in p.
- (c) Find the next term for the marks 2 and 8. How fast does M change with p near 0?
- (d) The programmer writes: "If p is 0, take p = 10⁻¹⁷ instead." Then the program gives 1 for every pair of marks. Why?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A formula with a hole at one place, and a limit behind it. The small quantity is p.

(a) p = 1: 5. p = −1: 1/((½ + ⅛)/2) = 3.2.

(b) $$a^p \approx 1 + p\ln a$$. So the bracket is about 1 + p · (ln a + ln b)/2. And $$(1+pc)^{1/p}$$ goes to $$e^c$$. So M₀ = $$e^{(\ln a + \ln b)/2}$$ = √(ab). It is the geometric mean, here √16 = 4. *It was missing in the row of means, and the hole has exactly its place.*

(c) Let 2 = 4$$e^{-s}$$ and 8 = 4$$e^{s}$$ with s = ln 2. Then the bracket is 4ᵖ · cosh(ps) ≈ 4ᵖ(1 + p²s²/2). Take the logarithm and divide by p:

$$\ln M_p \approx \ln 4 + \tfrac12\,s^2\,p$$

With s² = 0.4805: M ≈ 4(1 + 0.24p). For p = 0.1 that is 4.096.

(d) A double number has 16 digits. $$2^p$$ differs from 1 only in the 17th, and that is rounded away. So the program calculates 1 to the power 10¹⁷, and that is 1. The hole has to be filled with the *limit*, not with a small number. For p near 0 use the line of (c).

**Check.** M at p = 0.1 is 4.0972, at p = −0.1 it is 3.905, around 4 ✓.

**Answer:** (a) 5 and 3.2. (b) √(ab), here 4. (c) M ≈ 4(1 + 0.24p). (d) The digits of p are rounded away.

</details>

**18.** A sled on rails is driven by a rocket whose thrust grows evenly with time. The air brakes it with the square of its speed. In suitable units

$$v' = t - v^2, \qquad v(0) = 0$$

This equation has no solution in ordinary formulas.

- (a) At first the speed is tiny. So leave the brake away, and find v. Then put this v into the brake, and find a better v.
- (b) The series goes on with t⁸/160 − 7t¹¹/8800 + … Find v(1). How good is it?
- (c) For large t the thrust and the brake nearly balance. What is v then, roughly? Find the first correction as well.
- (d) A student wants v(4) and takes the series of (b). It gives nonsense. Look at the quotients of the coefficients, and say why.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** An equation without a formula. Near the start use powers of t, and far away look for the balance. Two regions, two tools.

(a) v′ = t gives v = t²/2. Then v² = t⁴/4, so v′ = t − t⁴/4, and

$$v \approx \frac{t^2}{2} - \frac{t^5}{20}$$

(b) 0.5 − 0.05 + 0.00625 − 0.00080 = 0.45545. The next term is +t¹⁴/9856 = 0.0001. The signs alternate, so v(1) lies between 0.45545 and 0.45556.

(c) Balance: v² = t, so v ≈ √t. But then v is not constant. v′ = 1/(2√t). Put that in: v² = t − 1/(2√t), and so

$$v \approx \sqrt t - \frac{1}{4t}$$

At t = 4: 2 − 0.0625 = 1.9375. (By machine: 1.931.)

(d) From one term to the next the factor goes to −t³ · 0.13. For example (1/9856)/(7/8800) = 0.1276. It must stay below 1 in size. So t³ < 7.84 and t < 1.99. The radius is about 2. The sign tells you where the bad place is: at t³ = −7.84, that is at t = −1.99. The sled never passes there. But a series always looks in *all* directions.

**Check.** By machine v(1) = 0.455545 ✓. It lies in the range of (b).

**Answer:** (a) t²/2 − t⁵/20. (b) About 0.4555. (c) √t − 1/(4t), at t = 4 about 1.94. (d) The radius is only about 2, because of a bad place at t = −1.99.

</details>

**19.** A long board game. Each time you roll a die and go that many fields ahead. How likely is it that you land on field number n? (You start on field 0.)

- (a) Work it out for the fields 1, 2 and 3. Why is field 6 the most dangerous of the first six?
- (b) Call the chances p₀ = 1, p₁, p₂, … Before you stand on field n, you were 1 to 6 fields behind it. Show that the function P(x) with these coefficients is

$$P(x) = \frac{1}{1 - \frac16\,(x + x^2 + \dots + x^6)}$$

- (c) The denominator is 0 at x = 1. What does P look like near this place? What does that say about pₙ for large n?
- (d) Give a reason for this number without any series.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A rule that builds each number from the ones before. Pack the numbers into a power series, and ask for its nearest bad place (lesson 11.3).

(a) p₁ = ⅙ = 0.167. To field 2 you get with a 2 or with 1 + 1: ⅙ + 1/36 = 0.194. To field 3: ⅙(1 + p₁ + p₂) = 0.227. Each new field gets everything that the fields before it got, and a direct roll as well. Up to field 6 the chance grows by the factor 7/6 each time, to 0.360. For field 7 there is no direct roll from the start any more. It drops to 0.254.

(b) pₙ = ⅙(pₙ₋₁ + … + pₙ₋₆) for n ≥ 1. So P = 1 + ⅙(x + … + x⁶) · P. Solve for P.

(c) At x = 1 the bracket is 6, and its slope is 1 + 2 + … + 6 = 21. So near 1 the denominator is about (21/6)(1 − x) = 3.5(1 − x), and

$$P(x) \approx \frac{2}{7} \cdot \frac{1}{1 - x}$$

The coefficients of 1/(1 − x) are all 1. The other zeros of the denominator lie farther out. (For a zero, x + x² + … + x⁶ must be 6. If x is not longer than 1, these are six arrows of at most the length 1. They only reach 6 if each of them is 1, and so x = 1.) So what they contribute dies away like a geometric series. So pₙ goes to 2/7 = 0.2857.

(d) On average a roll is 3.5 fields. So of a long row of fields you touch one in 3.5.

**Check.** By machine p₂₀ = 0.2856 and p₄₀ = 0.28571 ✓.

**Answer:** (a) 0.167, 0.194, 0.227; field 6 with 0.360. (c) It goes to 2/7. (d) A mean roll is 3.5 fields.

</details>

**20.** A Geiger counter clicks when a particle comes. After that it is blind for 0.0001 seconds. If another particle comes while it is blind, it does not click, but the blind time starts again. With n particles a second it clicks

$$m = n\,e^{-0.0001\,n}$$

times a second. You read off m and want to know n.

- (a) Let x = 0.0001n and y = 0.0001m. Then y = x$$e^{-x}$$. Find x as a series in y, up to y³. Start with x = y + c₂y² + c₃y³ and put it in.
- (b) The counter shows 1,000 clicks a second. How many particles are there? Use one, two and three terms.
- (c) All coefficients are known: the sum over kᵏ⁻¹yᵏ/k!. Find the radius.
- (d) Look at the function y = x$$e^{-x}$$. What happens at the radius? Why is this counter dangerous?

{% include figure.html name="mix11-geiger" caption="What the counter shows, and how many particles there really are. Below the top each reading belongs to two very different places." %}

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** You have y as a function of x and want it the other way round. Unknown coefficients, put in, compare powers.

(a) $$x = y\,e^{x}$$. In first order x = y. Put that into the right side: y(1 + y + …), so c₂ = 1. Once more, with x = y + y²: $$e^x = 1 + y + y^2 + \tfrac12y^2 + \dots$$ So c₃ = 3/2, and

$$x = y + y^2 + \tfrac32\,y^3 + \dots$$

(b) y = 0.1. One term: 1,000. Two: 1,100. Three: 1,115. (Exactly 1,118.) So more than one particle in ten was missed.

(c) The quotient of neighbours is

$$\frac{(k+1)^k}{(k+1)!} \cdot \frac{k!}{k^{k-1}} = \left(1 + \frac1k\right)^{k-1} \to e$$

So the radius is 1/e = 0.368. At the radius itself Stirling's formula makes the terms $$1/(\sqrt{2\pi}\,k^{3/2})$$, and the sum still has a value.

(d) y = x$$e^{-x}$$ has its top at x = 1, with the height 1/e. *The series ends exactly where the counter has reached its top.* It never clicks more than 3,679 times a second. With more particles it clicks *less*, because it is nearly always blind. The reading 1,000 belongs to 1,118 particles a second, or to 35,772. A person who trusts the friendly number can stand in deadly radiation. That is why people are taught: switch it on *outside*, and watch it while you walk in.

**Check.** 0.11183 · $$e^{-0.11183}$$ = 0.1000, and 3.5772 · $$e^{-3.5772}$$ = 0.1000 ✓.

**Answer:** (a) y + y² + (3/2)y³. (b) 1,000, 1,100, 1,115; exactly 1,118. (c) 1/e. (d) There the counter reaches its top. The same reading can also mean 35,772.

</details>

**21.** How large is the millionth prime? Lesson 10.14 found that the number of primes up to x is about

$$\frac{x}{\ln x}\left(1 + \frac{1}{\ln x} + \frac{2}{(\ln x)^2} + \dots\right)$$

- (a) Show that this is close to x/(ln x − 1).
- (b) So you have to solve p = n(ln p − 1) with n = 1,000,000. Start with p = 15 million, and repeat.
- (c) Find a formula for large n that needs no repeating: put p ≈ n ln n into the logarithm.
- (d) The true value is 15,485,863. Which of your two results is better, and is that a rule?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The unknown stands on both sides, once inside a logarithm. There it can hardly do any harm (the siren of lesson 11.8).

(a) 1/(1 − u) = 1 + u + u² + … with u = 1/ln x. The first two terms agree, the third one differs only by the factor 2. And x/ln x · 1/(1 − 1/ln x) = x/(ln x − 1).

(b) ln 15,000,000 = 16.5236. So p = 15.524 million. ln of this is 16.5579, so p = 15.558 million. Then 15.560 million, and it stands still.

(c) ln p ≈ ln(n ln n) = ln n + ln ln n. So

$$p \approx n\,(\ln n + \ln\ln n - 1)$$

ln n = 13.8155 and ln 13.8155 = 2.6258. So p ≈ 15.441 million.

(d) (b) is too large by 0.5 per cent, (c) too small by 0.3 per cent. But (c) is only a shortened (b). It is better by luck, because two misses have opposite signs. For a rule you would have to look at more than one n.

**Check.** One number in ln p is a prime there, about one in 16.6. And 15.5 million divided by 1 million is 15.5. On the way the primes were a little denser ✓.

**Answer:** (b) 15.56 million. (c) 15.44 million. (d) (c), but by luck.

</details>

**22.** An area that nobody expects to be so nice:

$$\int_0^1 x^x\,dx$$

- (a) Write xˣ as $$e^{x\ln x}$$, and expand.
- (b) Show that the integral of $$(x\ln x)^k$$ from 0 to 1 is (−1)ᵏ k!/(k + 1)ᵏ⁺¹. Put x = $$e^{-u}$$.
- (c) So what is the area, as a series? Find it to five places.
- (d) Why may you integrate term by term here? How large can the size of x ln x be?
- (e) What do you get for x⁻ˣ?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The letter stands in the base and in the exponent. There is no antiderivative. But x ln x stays small, and that is what you expand.

(a) xˣ = 1 + x ln x + (x ln x)²/2! + (x ln x)³/3! + …

(b) With x = $$e^{-u}$$ you have ln x = −u and dx = $$-e^{-u}du$$. The ends turn round:

$$\int_0^\infty (-u)^k e^{-(k+1)u}\,du = \frac{(-1)^k\,k!}{(k+1)^{k+1}}$$

(c) The k! cancels with the one below:

$$\int_0^1 x^x\,dx = 1 - \frac{1}{2^2} + \frac{1}{3^3} - \frac{1}{4^4} + \dots$$

Six terms: 1 − 0.25 + 0.037037 − 0.003906 + 0.000320 − 0.000021 = 0.783430. The next one is 0.0000012. So 0.78343.

(d) x ln x has its lowest place at x = 1/e, and there it is −1/e. So the terms of (a) are at most (1/e)ᵏ/k! in size, *for all x at once*. The tail is small everywhere on the interval, so its area is small too. That is what you need.

(e) All signs become plus: 1 + 1/2² + 1/3³ + … = 1.29129. Johann Bernoulli found this in 1697.

**Check.** Strips give 0.783431 ✓.

**Answer:** (c) 1 − 1/2² + 1/3³ − … = 0.78343. (d) At most 1/e. (e) The same with plus signs, 1.29129.

</details>

**23.** The function sin x/x has a hill at 0 with the height 1, and small waves to the left and right. Now raise it to a high power n.

- (a) Expand ln(sin x/x) near 0, up to x⁴.
- (b) So the n-th power is nearly a bell. How wide? Estimate its area over the whole line.
- (c) Test it for n = 10. The true area is 1.35220.
- (d) The x⁴ term gives the correction 1 − 3/(20n). Does it help for n = 10? Does it help for n = 2, where the true area is π?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A high power of something with one top. High and narrow: Laplace's method (lesson 11.8).

(a) sin x/x = 1 − x²/6 + x⁴/120 − … And ln(1 − v) = −v − v²/2 with v = x²/6 − x⁴/120. So

$$-\frac{x^2}{6} + \frac{x^4}{120} - \frac{x^4}{72} = -\frac{x^2}{6} - \frac{x^4}{180}$$

(b) The logarithm of the power is −nx²/6. A bell with the width w has −x²/(2w²). So w² = 3/n. The area is about √(3/n) · √(2π) = √(6π/n).

(c) √(0.6π) = 1.3729. That is 1.5 per cent too much.

(d) Where does the correction come from? The next factor is $$e^{-nx^4/180}$$, about 1 − nx⁴/180. Under a bell of the width w the mean of x⁴ is 3w⁴ (by parts, twice). With w² = 3/n that is 27/n², and n/180 times this is 3/(20n). Now n = 10: 1.3729 · 0.985 = 1.3523. Now it is right to 0.01 per cent. n = 2: √(3π) = 3.0700, and with the correction 2.8397. The true value is 3.1416, so the correction makes it *worse*. For n = 2 the side waves still count. The first of them has the height 0.217, squared 0.047. For n = 10 it is 0.217¹⁰, and that is nothing. *A formula for large n need not have anything to say about n = 2.*

**Check.** For n = 4 the true area is 2π/3 = 2.0944. The formula gives 2.1708, with the correction 2.0894 ✓. Here it helps already.

**Answer:** (a) −x²/6 − x⁴/180. (b) Width √(3/n), area √(6π/n). (c) 1.3729. (d) For n = 10 yes, for n = 2 no.

</details>

**24.** Somebody lets a computer add up 500,000 terms of

$$\pi = 4\left(1 - \frac13 + \frac15 - \frac17 + \dots\right)$$

They know that this is slow, and they expect five right digits. They write the result below the true value:

3.141592653589793 (true)

3.141590653589793 (computer)

- (a) Look closely. What is strange?
- (b) Call N the number of terms, an even one. What is missing is t(N) = 4/(2N + 1) − 4/(2N + 3) + … Show that t(N) + t(N + 1) = 4/(2N + 1).
- (c) Try t(N) = 1/N + c/N³. Which c fits, for large N?
- (d) Explain the strange picture. Where would the next wrong digit stand?
- (e) Fifty terms give 3.121594652591. Get π to eight places from that, by hand.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A sum that converges slowly, but its *miss* has a series of its own, in powers of 1/N. If you know the miss, you can take it away.

(a) Only *one* digit is wrong, the sixth after the point. All those behind it are right again!

(b) t(N + 1) is the same tail without its first term, and with all signs turned round.

(c) Expand with 1/N as the small quantity:

$$\begin{aligned} \frac1N + \frac{1}{N+1} &= \frac2N - \frac{1}{N^2} + \frac{1}{N^3} - \dots \\[4pt] \frac{4}{2N+1} &= \frac2N - \frac{1}{N^2} + \frac{1}{2N^3} - \dots \end{aligned}$$

The first two orders agree. In the third one the left side has 1/N³ too much by ½, and 2c/N³ must make up for it. So 2c = −½, and c = −¼:

$$t(N) = \frac1N - \frac{1}{4N^3} + \dots$$

(d) N = 500,000: 1/N = 0.000002 exactly. That is one digit. The next term, 1/(4N³) = 2 · 10⁻¹⁸, spoils the digit in the 18th place, far behind the last one shown. With N = 300,000 nobody would have noticed anything, because 1/N would have had many digits.

(e) 3.121594652591 + 0.02 − 1/500,000 = 3.141592652591. The next term of this series is +5/(16N⁵) = 0.000000001. With it: 3.141592653591. So 3.14159265.

**Check.** π = 3.141592653590 ✓. Without the correction you would need a hundred million terms for eight places.

**Answer:** (a) One wrong digit, then right ones again. (c) c = −¼. (d) 1/N is a single digit here, and the next term stands in the 18th place. (e) 3.14159265.

</details>

## After the twenty-four

Look at what went wrong for you, and sort it.

- **You did not see whether a sum has a value.** Do Problems 1 and 6 again tomorrow, without a pen. Then look at 8 and 11: the same terms, once with one exponent, once with another.
- **You had the right series and did not know when to stop.** Ask each time: do the signs alternate, or do I need a cap? (Problems 3, 7, 9 and 13.)
- **Everything cancelled, and you stopped at 0.** Then you have only found out that the first term is not the answer. Go one order further. (Problems 4, 5, 15 and 24.)
- **You used a formula where it does not hold.** In Problems 10, 12, 18, 20 and 23 somebody is outside the region. What is the small quantity, and is it small?
- **You believed a number because it looked friendly.** The Geiger counter, the perfect table, the mean slope 0. Ask what else could have given this number.

One thing runs through all of it. *A series is a way to say how large something is, in the order of importance.* First what counts most, then the correction, then the correction of the correction. Whoever can read this order can read most formulas in science, for that is how they are written. The lab shows you two of the most famous ones.
