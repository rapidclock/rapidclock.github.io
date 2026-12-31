---
title: "Stage 1 Mixed Practice"
description: "Thirty problems from the whole algebra refresher, in no order and without labels, each with a complete solution. You practise the step that a lesson always does for you: deciding what kind of problem you are looking at."
kind: practice
level: Beginner
time: 4 h
math: true
prereqs:
  - /math/algebra-refresher/units-estimates-and-checks/
next:
  - /math/algebra-refresher/paper-lab/
---

In a lesson the hardest decision is made for you. The page is about quadratics, so the problem is a quadratic. Outside a lesson nobody tells you what you are looking at.

This page gives that decision back to you. It has thirty problems from all ten lessons, in no order, and none of them says where it belongs. Deciding what kind of problem it is comes first, every time, and it is the main thing that the page trains.

## How to work

Use the same four moves as in the worked examples, in writing:

1. **Asked.** What is wanted, and in which unit?
2. **Plan.** What is unknown, and what connects it to what is known? Which tool fits?
3. **Work.** Carry it out, one move per line.
4. **Close.** Run the [four checks](/math/algebra-refresher/units-estimates-and-checks/): units, size, a special case, and the result put back into the question. Then write the answer as a sentence.

Every solution here opens with a line called **Recognise it**. It says what in the wording gives the kind of problem away. Read that line even where your answer was right, because next time the wording will be different and the signs will be the same.

The problems are not tidy. One has no solution, one hides a false one, one holds somebody else's mistake for you to find, two ask you to show that something is always true, and several lead the quick reader to a wrong answer. Problems outside a textbook arrive like that.

Do them in three sittings of ten. A calculator is allowed. Estimate first where there is something to estimate.

## Problems 1 to 10

**1.** After a discount of 15%, a bicycle costs 357. What did it cost before the discount?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A percentage has already been applied, and the amount before it is wanted. The 15% was 15% of the old price, which is the unknown. It was not 15% of 357.

Taking 15% off leaves 85%, so the old price p satisfies

$$0.85\,p = 357 \qquad\text{so}\qquad p = \frac{357}{0.85} = 420$$

**Check.** Forwards: 15% of 420 is 63, and $$420 - 63 = 357$$.

**The wrong turn** is to add 15% of 357, which gives 410.55. The same forwards check exposes it: 15% off 410.55 is 348.97.

**Answer:** The bicycle cost 420.

</details>

**2.** A dance track runs at 128 beats per minute and lasts 3 minutes 45 seconds. (a) How many beats does it have? (b) A DJ slows it down to 120 beats per minute. By what percentage does the tempo fall? (c) How long is the slowed track, and by what percentage is it longer? (d) Why are the percentages in (b) and (c) different?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Per minute" is a rate, and the units say what to do with it: beats per minute times minutes gives beats, and beats divided by beats per minute gives minutes.

**(a)** 45 seconds are $$\frac{45}{60} = 0.75$$ minutes, so the track lasts 3.75 minutes. (It does not last 3.45 minutes. Minutes and seconds are not decimals.)

$$128 \,\frac{\text{beats}}{\text{min}} \times 3.75 \text{ min} = 480 \text{ beats}$$

**(b)** The tempo falls by 8 from 128: $$\frac{8}{128} = 0.0625$$, which is 6.25%.

**(c)** The same 480 beats at the new rate: $$\frac{480}{120} = 4$$ minutes. That is 0.25 minutes more than 3.75, and $$\frac{0.25}{3.75} \approx 0.0667$$, which is 6.67%.

**(d)** The tempo was multiplied by $$\frac{120}{128} = \frac{15}{16}$$. The number of beats did not change, so the time was multiplied by the reciprocal, $$\frac{16}{15}$$. A fall to $$\frac{15}{16}$$ is a fall by one sixteenth. A rise to $$\frac{16}{15}$$ is a rise by one fifteenth. The two changes are fractions of different starting amounts.

**Check.** $$120 \times 4 = 480$$ beats, the same as before.

**Answer:** (a) 480 beats, (b) 6.25%, (c) 4 minutes, which is 6.67% longer

</details>

**3.** To arrive on time you must average 80 km/h over a journey of 200 km. Roadworks hold you to 50 km/h for the first 50 km. (a) How fast must you drive for the rest? (b) How long could the roadworks be, at 50 km/h, before arriving on time becomes impossible at any speed?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** An average speed over stretches driven at different speeds. Speeds cannot be averaged directly. An average speed is total distance divided by total time, so the thing to budget is **time**.

**(a)** The time allowed is $$\frac{200}{80} = 2.5$$ hours. The roadworks use $$\frac{50}{50} = 1$$ hour. That leaves 1.5 hours for the other 150 km:

$$\frac{150 \text{ km}}{1.5 \text{ h}} = 100 \text{ km/h}$$

**(b)** At 50 km/h the whole allowance of 2.5 hours is used up after $$50 \times 2.5 = 125$$ km. With roadworks of 125 km or more there is no time left for the rest, whatever the speed.

**Check.** In the story: 1 hour plus 1.5 hours is 2.5 hours for 200 km, and $$\frac{200}{2.5} = 80$$.

**The wrong turn** is to ask which speed averages with 50 to give 80, which is 110. Put it back into the story: 150 km at 110 km/h takes 1.36 hours, so the whole trip takes 2.36 hours and the average is 84.6 km/h, not 80. The halfway speed would be right if the two stretches took equal **times**. Here they do not.

**Answer:** (a) 100 km/h, (b) less than 125 km

</details>

**4.** A password has 8 characters, each one of the 26 lowercase letters. A machine tries $$10^9$$ passwords per second. (a) How long does it need to try them all? (b) How long for 12 characters, each one of 62 symbols (capitals, lowercase letters and digits)? Estimate with powers of ten before you use the calculator.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A choice that is repeated, with every choice multiplying the count: that is a power. The numbers will be too long to read, so they belong in scientific notation.

**(a)** There are $$26^8$$ passwords. Estimate by squaring three times: $$26^2 = 676 \approx 7 \times 10^2$$, then $$26^4 \approx 49 \times 10^4 \approx 5 \times 10^5$$, then $$26^8 \approx 25 \times 10^{10} = 2.5 \times 10^{11}$$. The calculator gives $$2.09 \times 10^{11}$$.

$$\frac{2.09 \times 10^{11}}{10^9 \text{ per second}} = 209 \text{ s} \approx 3.5 \text{ minutes}$$

**(b)** There are $$62^{12}$$ passwords. Estimate: $$62^2 \approx 4 \times 10^3$$, so $$62^4 \approx 16 \times 10^6 = 1.6 \times 10^7$$, and its cube is about $$4 \times 10^{21}$$. More exactly, $$62^2 = 3844$$, and $$62^4 = 3844^2 \approx 1.478 \times 10^7$$. Then $$62^{12} = (62^4)^3 \approx 1.478^3 \times 10^{21} \approx 3.23 \times 10^{21}$$.

$$\frac{3.23 \times 10^{21}}{10^9} = 3.23 \times 10^{12} \text{ s}$$

A year has about $$3.15 \times 10^7$$ seconds, so this is $$\frac{3.23 \times 10^{12}}{3.15 \times 10^7} \approx 1.0 \times 10^5$$ years.

**Check.** Size: the estimate and the calculator agree in the power of ten both times. Sense: four more characters and a larger alphabet turned minutes into a hundred thousand years. The length sits in the exponent, and that is where growth is fastest.

**Answer:** (a) about 3.5 minutes, (b) about 100,000 years

</details>

**5.** Take two odd numbers in a row, such as 5 and 7. Square both and subtract: 49 − 25 = 24. With 9 and 11: 121 − 81 = 40. Both results are multiples of 8. Show that this happens for every such pair.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "For every" cannot be settled by trying numbers, however many. It needs letters, so that one calculation covers all cases at once.

An even number is 2n for some whole number n. The odd numbers on either side of it are $$2n - 1$$ and $$2n + 1$$, and every pair of odd numbers in a row has this form. Then

$$
\begin{aligned}
(2n + 1)^2 - (2n - 1)^2 &= (4n^2 + 4n + 1) - (4n^2 - 4n + 1) \\
&= 8n
\end{aligned}
$$

That is 8 times a whole number, whatever n is.

A shorter road uses the difference of two squares: $$a^2 - b^2 = (a - b)(a + b)$$. Here $$a - b = 2$$ and $$a + b = 4n$$, and $$2 \times 4n = 8n$$.

**Check.** The result says more than was asked: it says **which** multiple of 8. For 5 and 7 the even number between them is 6, so n = 3 and the difference is 24. For 9 and 11, n = 5 and the difference is 40. Both agree with the numbers in the question.

**Answer:** The difference is always 8n, where 2n is the even number between the two odd ones.

</details>

**6.** A television is sold as "55 inches". That is the length of the diagonal of its screen. The screen is 16 units wide for every 9 units of height. How wide and how high is it, in inches and in centimetres? (1 inch = 2.54 cm)

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two things are hidden in the wording. A ratio of 16 to 9 means that one unknown is enough: the width is 16k and the height is 9k for some scale k. And a diagonal across a rectangle makes a right-angled triangle, so the three lengths are tied together by Pythagoras.

$$
\begin{aligned}
(16k)^2 + (9k)^2 &= 55^2 \\
256k^2 + 81k^2 &= 3025 \\
k^2 &= \frac{3025}{337} \approx 8.976 \\
k &\approx 2.996
\end{aligned}
$$

Only the positive root is of use, since k is a length. So the width is $$16 \times 2.996 \approx 47.94$$ inches and the height is $$9 \times 2.996 \approx 26.96$$ inches. In centimetres: $$47.94 \times 2.54 \approx 121.8$$ and $$26.96 \times 2.54 \approx 68.5$$.

**Check.** Back into the question: $$47.94^2 + 26.96^2 \approx 2298 + 727 = 3025 = 55^2$$. Size: both sides are shorter than the diagonal, as they must be.

**Answer:** about 47.9 by 27.0 inches, which is about 121.8 cm by 68.5 cm

</details>

**7.** In a dry spell a reservoir stood at 14.2 m on day 3 and at 12.6 m on day 11. (a) If it goes on falling at the same rate, on which day does it reach the critical level of 10 m? (b) What does that answer depend on?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "The same rate" means equal steps down in equal times, which is a straight line. Two measurements are two points, and two points fix a line.

**(a)** The slope is the fall per day:

$$m = \frac{12.6 - 14.2}{11 - 3} = \frac{-1.6}{8} = -0.2 \text{ m per day}$$

From day 3 the level is $$L = 14.2 - 0.2(d - 3)$$. Set it to 10:

$$\begin{aligned} &10 = 14.2 - 0.2(d - 3) \\[4pt] &\text{so}\quad d - 3 = \frac{4.2}{0.2} = 21 \\[4pt] &\text{so}\quad d = 24 \end{aligned}$$

**(b)** It depends on the fall staying at 0.2 m per day for thirteen days beyond the last measurement. Two points always lie on a line, so they cannot show whether the fall really is steady. Rain would slow it. A reservoir that is narrower near the bottom would fall faster as it empties, with the same amount of water drawn each day.

**Check.** From the other point: $$12.6 - 0.2 \times (24 - 11) = 12.6 - 2.6 = 10.0$$.

**Answer:** (a) on day 24, (b) on the rate staying the same well beyond the data

</details>

**8.** With the plug in, the tap fills a bath in 12 minutes. With the tap off, the full bath empties through the drain in 18 minutes. Someone turns on the tap and forgets the plug. Does the bath fill, and if so, after how long?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two things work on the same job at the same time. Their times cannot be added or subtracted. Their **rates** can: how much of the job each does per minute.

The tap fills $$\frac{1}{12}$$ of a bath per minute. The drain removes $$\frac{1}{18}$$ of a bath per minute. Together:

$$\frac{1}{12} - \frac{1}{18} = \frac{3}{36} - \frac{2}{36} = \frac{1}{36} \text{ of a bath per minute}$$

The net rate is positive, so the bath fills, and it takes 36 minutes.

**Check.** In the story: in 36 minutes the tap delivers 3 baths of water and the drain removes 2, which leaves 1. Size: it must take longer than the 12 minutes with the plug in. A special case: if the drain also needed 12 minutes, the net rate would be zero and the bath would never fill, which is right.

**The wrong turn** is $$18 - 12 = 6$$ minutes. A bath that fills faster with the plug out fails the size check.

One limit of the model: a real drain runs faster when the water stands higher. The calculation assumes a steady drain.

**Answer:** Yes, after 36 minutes.

</details>

**9.** A vaccine must be kept within 3 °C of 5 °C. (a) Write that as one inequality with an absolute value, and as a range. (b) At 10:00 somebody leaves the fridge door open. Inside it is 4 °C, and from then on the temperature rises by 0.25 °C every minute. When does it get too warm inside for the vaccine?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Within 3 of 5" is a statement about a distance, and distance is what absolute value measures. Part (b) asks when a steadily changing quantity crosses a border, which is a linear inequality.

**(a)** $$\lvert T - 5 \rvert \le 3$$, which is the same as $$2 \le T \le 8$$.

**(b)** After t minutes the temperature is $$T = 4 + 0.25t$$. It is rising, so only the upper border matters:

$$\begin{aligned} &4 + 0.25t > 8 \\[4pt] &\text{so}\quad 0.25t > 4 \\[4pt] &\text{so}\quad t > 16 \end{aligned}$$

**Check.** At t = 16 the temperature is exactly 8.0 °C, which is still allowed. At t = 17 it is 8.25 °C, and $$\lvert 8.25 - 5 \rvert = 3.25 > 3$$.

**Answer:** (a) $$\lvert T - 5 \rvert \le 3$$, or from 2 °C to 8 °C, (b) just after 10:16

</details>

**10.** Two receipts from the same café have lost their item prices. One shows 3 coffees and 2 teas for 14.00. The other shows 6 coffees and 4 teas for 27.00. What does a coffee cost?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two unknown prices and two facts about them: a system of two equations. Before solving, look at whether the two facts are really two.

$$3c + 2t = 14 \qquad\qquad 6c + 4t = 27$$

The second order is exactly twice the first. Twice the first equation is $$6c + 4t = 28$$, and the second says that the same thing is 27. No pair of prices can satisfy both.

"No solution" is the correct result of the algebra, and it says something about the café: the prices changed between the two visits, or one receipt has another item on it, or one total is wrong.

Suppose the second total had been 28.00. Then the receipts would agree, and the price of a coffee could still not be found, because the second receipt would repeat the first. Coffee at 4.00 with tea at 1.00 fits, and so does coffee at 2.00 with tea at 4.00.

**Check.** The number $$ad - bc$$ from the lesson on systems is $$3 \times 4 - 2 \times 6 = 0$$. Zero means the two lines are parallel or the same, so there is never exactly one answer.

**Answer:** It cannot be found. The two receipts contradict each other.

</details>

## Problems 11 to 20

**11.** A large data centre stores about $$2 \times 10^{18}$$ bytes. The plain text of a book takes about $$10^6$$ bytes. One of the largest libraries in the world holds about $$1.7 \times 10^8$$ items. If the whole data centre held nothing but book texts, how many such libraries would that be?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "How many of these fit into that" is a division, done twice. The numbers are given in powers of ten, so the exponents do most of the work.

Books: $$\dfrac{2 \times 10^{18}}{10^6} = 2 \times 10^{12}$$.

Libraries: $$\dfrac{2 \times 10^{12}}{1.7 \times 10^8} \approx 1.18 \times 10^4$$.

**Check.** Backwards: $$1.18 \times 10^4 \times 1.7 \times 10^8 \times 10^6 \approx 2.0 \times 10^{18}$$ bytes. The weakest inputs have one significant figure, so the honest answer is about 10,000 libraries, and "about 12,000" is the most that anybody should write.

**Answer:** about 12,000 libraries before rounding, so roughly 10,000

</details>

**12.** An object of mass m that moves at the speed v has the kinetic energy $$E = \tfrac{1}{2}mv^2$$. The energy is in joules when m is in kilograms and v is in metres per second. (a) Solve the formula for v. (b) A car of 1,200 kg has a kinetic energy of 240 kJ. How fast is it going, in km/h? (c) How much kinetic energy does it have at twice that speed?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A formula with the wanted letter locked inside a square. Undo what was done to v in reverse order: the factors first, the square last.

**(a)** Multiply by 2 and divide by m: $$v^2 = \dfrac{2E}{m}$$. A speed is not negative, so $$v = \sqrt{\dfrac{2E}{m}}$$.

**(b)** The formula wants joules, and 240 kJ are 240,000 J:

$$v = \sqrt{\frac{2 \times 240{,}000}{1{,}200}} = \sqrt{400} = 20 \text{ m/s}$$

and $$20 \times 3.6 = 72$$ km/h.

**(c)** The speed enters as a square. Twice the speed gives $$2^2 = 4$$ times the energy: 960 kJ.

**Check.** Back into the formula: $$\frac{1}{2} \times 1{,}200 \times 20^2 = 240{,}000$$ J. Units: a joule is a kg·m²/s². Divided by kilograms that is m²/s², and its root is m/s. Size: 72 km/h is a believable speed for a car.

**The wrong turn** is to leave the energy as 240. That gives $$\sqrt{0.4} \approx 0.63$$ m/s, a car that is slower than a person walking.

Part (c) is why speed matters so much on the road. Brakes have to remove four times the energy at twice the speed, which is where the $$v^2$$ in the stopping distances of the [Quadratics](/math/algebra-refresher/quadratics/) lesson came from.

**Answer:** (a) $$v = \sqrt{2E/m}$$, (b) 72 km/h, (c) 960 kJ

</details>

**13.** The owner of a lemonade stall has fitted a model to last summer's records. It gives the profit of a day as $$P = -x^2 + 70x - 600$$, where x is the number of cups made. For which numbers of cups does the stall make any profit?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "For which x is P above zero" is an inequality, and the expression in it is a quadratic. No lesson solved exactly this, but two of them hold the parts: find where the quadratic is zero, then decide what happens in between.

$$-x^2 + 70x - 600 > 0$$

Multiply by −1, which turns the sign round, and factor:

$$\begin{aligned} &x^2 - 70x + 600 < 0 \\[4pt] &\text{so}\quad (x - 10)(x - 60) < 0 \end{aligned}$$

A product of two numbers is negative exactly when one is positive and the other negative. $$x - 10$$ is the larger of the two factors, so it must be the positive one: $$x - 10 > 0$$ and $$x - 60 < 0$$. That is $$10 < x < 60$$.

The picture says the same. The graph of P is a parabola that opens downwards. It crosses zero at 10 and at 60 and is above zero between them.

**Check.** One number from each region. x = 20: $$-400 + 1400 - 600 = 400$$, a profit. x = 5: $$-25 + 350 - 600 = -275$$, a loss. x = 70: $$-4900 + 4900 - 600 = -600$$, a loss.

The best day is halfway between the two zeros, at 35 cups, with a profit of $$-1225 + 2450 - 600 = 625$$.

**Answer:** for more than 10 and fewer than 60 cups

</details>

**14.** A hiking map has the scale 1 : 25,000. (a) A path measures 6.4 cm on the map. How long is it? (b) A lake covers 3.2 cm² on the map. What is its real area, in square kilometres?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A scale is a ratio of **lengths**. Part (b) asks about an area, and an area has two lengths multiplied, so the scale acts twice.

**(a)** $$6.4 \text{ cm} \times 25{,}000 = 160{,}000 \text{ cm} = 1{,}600 \text{ m} = 1.6 \text{ km}$$

**(b)** Every length is multiplied by 25,000, so every area is multiplied by $$25{,}000^2 = 6.25 \times 10^8$$:

$$3.2 \text{ cm}^2 \times 6.25 \times 10^8 = 2.0 \times 10^9 \text{ cm}^2$$

A kilometre is $$10^5$$ cm, so a square kilometre is $$10^{10}$$ cm². The lake covers $$\dfrac{2.0 \times 10^9}{10^{10}} = 0.2$$ km².

**Check.** A second route: 1 cm on the map is 0.25 km, so 1 cm² on the map is $$0.25^2 = 0.0625$$ km², and $$3.2 \times 0.0625 = 0.2$$ km².

**The wrong turn** is to multiply the area by 25,000 once. That gives 80,000 cm², which is 8 m²: a lake the size of a small room.

**Answer:** (a) 1.6 km, (b) 0.2 km²

</details>

**15.** Find the mistake in this line from a newspaper, and give the right figure: "Rents in the city rose by 10% in each of the last three years, a rise of 30% in all." Then say in which year a rent that rises by 10% a year passes double its starting value.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Percentages that follow one another are each taken of a new amount. They multiply. They do not add.

A rise of 10% is multiplication by 1.1. Three in a row:

$$1.1^3 = 1.331$$

The rents rose by 33.1%. The second year's 10% was 10% of a rent that had already gone up, and the third year's again.

For doubling, keep multiplying: $$1.1^7 \approx 1.95$$ and $$1.1^8 \approx 2.14$$. The rent passes double during the eighth year. Adding would have said the tenth.

**Check.** With a rent of 1,000: after one year 1,100, after two 1,210, after three 1,331.

**Answer:** The rise is 33.1%, not 30%. The rent doubles in the eighth year.

</details>

**16.** Simplify: (a) $$\sqrt{98} - \sqrt{32} + \sqrt{8}$$   (b) $$\dfrac{12}{\sqrt{5} + 1}$$, leaving no root in the denominator.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Roots can be added only when they are roots of the same number. So first pull the square factors out and see what is left inside.

**(a)** $$98 = 49 \times 2$$, $$32 = 16 \times 2$$ and $$8 = 4 \times 2$$:

$$\sqrt{98} - \sqrt{32} + \sqrt{8} = 7\sqrt{2} - 4\sqrt{2} + 2\sqrt{2} = 5\sqrt{2}$$

**(b)** Multiply top and bottom by $$\sqrt{5} - 1$$. The bottom becomes a difference of two squares and the root disappears:

$$\begin{aligned} \frac{12}{\sqrt{5} + 1} \times \frac{\sqrt{5} - 1}{\sqrt{5} - 1} &= \frac{12(\sqrt{5} - 1)}{5 - 1} \\[4pt] &= 3(\sqrt{5} - 1) \\[4pt] &= 3\sqrt{5} - 3 \end{aligned}$$

**Check.** In decimals. (a) $$9.899 - 5.657 + 2.828 = 7.071$$, and $$5 \times 1.4142 = 7.071$$. (b) $$\frac{12}{3.2361} = 3.708$$, and $$3 \times 2.2361 - 3 = 3.708$$.

**Answer:** (a) $$5\sqrt{2}$$, (b) $$3\sqrt{5} - 3$$

</details>

**17.** Two radio masts stand at $$A(2, 1)$$ and $$B(10, 7)$$ on a map grid marked in kilometres. (a) How far apart are they? (b) A relay station is to stand exactly halfway between them. Where? (c) A second relay may stand anywhere that is equally far from both masts. Find the equation of the line on which all such places lie.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Points with coordinates, a distance and a halfway point: the coordinate plane. Part (c) needs one more idea. The places equally far from A and B form the line through the midpoint that is at a right angle to AB. (If you did not know that, you can still get the line. See the end of the solution.)

**(a)** The run is 8 and the rise is 6: $$\sqrt{8^2 + 6^2} = \sqrt{100} = 10$$ km.

**(b)** The midpoint has the averages of the coordinates: $$\left(\frac{2 + 10}{2}, \frac{1 + 7}{2}\right) = (6, 4)$$.

**(c)** The slope of AB is $$\frac{6}{8} = \frac{3}{4}$$. A line at a right angle to it has the slope $$-\frac{4}{3}$$. Through $$(6, 4)$$:

$$y - 4 = -\tfrac{4}{3}(x - 6) \qquad\text{so}\qquad y = -\tfrac{4}{3}x + 12$$

Why is it that line? Let $$(x, y)$$ be equally far from both masts. Then the squares of the two distances are equal:

$$(x - 2)^2 + (y - 1)^2 = (x - 10)^2 + (y - 7)^2$$

Expand. The $$x^2$$ and $$y^2$$ cancel, and what is left is $$16x + 12y = 144$$, which is $$y = -\frac{4}{3}x + 12$$. That is the same line, without any theorem.

**Check.** Take a point of the line that was not used to build it: x = 9 gives y = 0. Its distance from A is $$\sqrt{7^2 + 1^2} = \sqrt{50}$$, and from B it is $$\sqrt{1^2 + 7^2} = \sqrt{50}$$. Equal, as claimed.

**Answer:** (a) 10 km, (b) at $$(6, 4)$$, (c) $$y = -\frac{4}{3}x + 12$$

</details>

**18.** The amount of a medicine in the blood halves every 6 hours. A patient takes a single dose of 400 mg. (a) How much is left after 24 hours? (b) The medicine stops working below 10 mg. Between which two multiples of 6 hours does that happen?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Halves every 6 hours" is repeated multiplication by $$\frac{1}{2}$$, so it is a power. It is not a steady loss of so many milligrams per hour.

**(a)** 24 hours are 4 periods of 6 hours:

$$400 \times \left(\tfrac{1}{2}\right)^4 = \frac{400}{16} = 25 \text{ mg}$$

**(b)** Go on halving: 12.5 mg after 30 hours, 6.25 mg after 36 hours. The amount passes 10 mg between 30 and 36 hours.

After t hours the amount is $$400 \times 2^{-t/6}$$. Finding the exact time means solving for a letter in an exponent, and that needs logarithms. Stage 4 gives the tool, and the result is about 32 hours.

**Check.** A table: 400, 200, 100, 50, 25, 12.5, 6.25 at 0, 6, 12, 18, 24, 30, 36 hours.

**The wrong turn** is to think in a straight line: 200 mg are lost in the first 6 hours, so all 400 mg are gone after 12. A quantity that halves never reaches zero, and after 12 hours 100 mg are still there.

**Answer:** (a) 25 mg, (b) between 30 and 36 hours

</details>

**19.** A goods lift may carry 630 kg. A worker who weighs 85 kg rides along with boxes of 24 kg each. How many boxes may go up in one trip?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "May carry", "at most", "no more than": a limit is an inequality, not an equation.

With n boxes:

$$\begin{aligned} &85 + 24n \le 630 \\[4pt] &\text{so}\quad 24n \le 545 \\[4pt] &\text{so}\quad n \le 22.7 \end{aligned}$$

Boxes come whole, so n is at most 22. The rounding goes down because of what the number means. The usual rule would round 22.7 up to 23, and 23 boxes overload the lift.

**Check.** 22 boxes: $$85 + 528 = 613$$ kg, allowed. 23 boxes: $$85 + 552 = 637$$ kg, too much.

**Answer:** 22 boxes

</details>

**20.** In a film the hero snatches two gold bars, each the size of a house brick (20 cm by 10 cm by 5 cm), and runs. Gold has a density of 19.3 g/cm³, and suppose that it sells for 75 per gram. (a) What does one bar weigh, and what is it worth? (b) What do you think of the running?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A density converts a volume into a mass, and a price per gram converts a mass into money. The units carry the calculation: cm³ times g/cm³ gives g, and g times money per g gives money.

**(a)** The volume is $$20 \times 10 \times 5 = 1{,}000$$ cm³.

$$1{,}000 \text{ cm}^3 \times 19.3 \,\frac{\text{g}}{\text{cm}^3} = 19{,}300 \text{ g} = 19.3 \text{ kg}$$

$$19{,}300 \text{ g} \times 75 \text{ per g} = 1{,}447{,}500$$

**(b)** Two bars weigh 38.6 kg. Each one is as heavy as a fully packed suitcase, and it is a smooth brick without a handle. Nobody sprints with one in each hand.

**Check.** Estimate: a litre of water weighs 1 kg, and gold is about 20 times as dense, so a litre of gold weighs about 20 kg.

**Answer:** (a) 19.3 kg, worth about 1.45 million, (b) two bars weigh almost 40 kg

</details>

## Problems 21 to 30

**21.** Solve $$\dfrac{x}{x - 2} + \dfrac{1}{x} = \dfrac{4}{x(x - 2)}$$.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The unknown is in a denominator. Two things follow at once. Some values of x are excluded before any solving, here 0 and 2. And multiplying by the denominators may bring in a candidate that is not a solution, so the check decides.

Multiply both sides by $$x(x - 2)$$, the smallest expression that contains all three denominators:

$$\begin{aligned} x^2 + (x - 2) &= 4 \\ x^2 + x - 6 &= 0 \\ (x - 2)(x + 3) &= 0 \end{aligned}$$

There are two candidates, 2 and −3. The 2 is an excluded value: two of the three fractions ask for a division by zero there. It falls, and −3 stays.

**Check.** x = −3 in the original. Left: $$\frac{-3}{-5} + \frac{1}{-3} = \frac{9}{15} - \frac{5}{15} = \frac{4}{15}$$. Right: $$\frac{4}{(-3)(-5)} = \frac{4}{15}$$.

**Answer:** $$x = -3$$, and only that

</details>

**22.** A train covers 300 km at a steady speed. Had it been 10 km/h faster, the journey would have taken one hour less. How fast was it?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The fact that is given is about **times**, and the unknown is a **speed**. Time is distance divided by speed, so the unknown goes into denominators. Clearing them will give a quadratic.

With the speed v, the real journey takes $$\frac{300}{v}$$ hours and the faster one $$\frac{300}{v + 10}$$ hours:

$$\frac{300}{v} - \frac{300}{v + 10} = 1$$

Multiply by $$v(v + 10)$$:

$$
\begin{aligned}
300(v + 10) - 300v &= v(v + 10) \\
3000 &= v^2 + 10v \\
v^2 + 10v - 3000 &= 0
\end{aligned}
$$

The discriminant is $$100 + 12{,}000 = 12{,}100 = 110^2$$, so

$$\begin{aligned} &v = \frac{-10 \pm 110}{2}, \\[4pt] &\text{that is}\quad v = 50 \;\text{ or }\; v = -60 \end{aligned}$$

A speed of −60 has no meaning here, so it is dropped.

**Check.** In the story: at 50 km/h the journey takes 6 hours. At 60 km/h it takes 5 hours, which is one hour less.

**Answer:** 50 km/h

</details>

**23.** A haulage firm finds that its lorries use $$F = 0.005v^2 - 0.8v + 50$$ litres of fuel per 100 km at a steady speed of v km/h, for speeds between 50 and 110. (a) Which speed uses the least fuel, and how much is that? (b) At which speeds does a lorry use less than 20 litres per 100 km?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "The least" of a quadratic is the lowest point of a parabola, its vertex. Completing the square puts the vertex in plain sight, and it answers (b) almost for free.

**(a)** Take out the 0.005 and complete the square inside:

$$
\begin{aligned}
F &= 0.005\,(v^2 - 160v) + 50 \\
&= 0.005\,\big[(v - 80)^2 - 6400\big] + 50 \\
&= 0.005\,(v - 80)^2 + 18
\end{aligned}
$$

The squared bracket is never negative, and it is zero at v = 80. So the least is 18 litres per 100 km, at 80 km/h.

**(b)** Use the completed square once more:

$$
\begin{aligned}
0.005\,(v - 80)^2 + 18 &< 20 \\
(v - 80)^2 &< 400 \\
\lvert v - 80 \rvert &< 20
\end{aligned}
$$

That is $$60 < v < 100$$.

**Check.** In the original formula: $$F(80) = 32 - 64 + 50 = 18$$. At the borders $$F(60) = 18 - 48 + 50 = 20$$ and $$F(100) = 50 - 80 + 50 = 20$$. Both borders lie inside the range of 50 to 110 for which the formula was fitted.

**Answer:** (a) 80 km/h, with 18 litres per 100 km, (b) between 60 and 100 km/h

</details>

**24.** Six workers can build a wall in 10 days. (a) How long would four workers need, at the same pace? (b) The six begin. After 4 days two of them are sent to another site. How many days does the whole wall take?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** More workers, less time: the two do not rise together, so this is not an ordinary proportion. What stays the same is the **amount of work**, and it has a unit of its own, the worker-day.

The wall takes $$6 \text{ workers} \times 10 \text{ days} = 60$$ worker-days.

**(a)** $$\dfrac{60 \text{ worker-days}}{4 \text{ workers}} = 15$$ days.

**(b)** In the first 4 days the six do $$6 \times 4 = 24$$ worker-days. That leaves 36 for four workers: $$\frac{36}{4} = 9$$ days. In all, $$4 + 9 = 13$$ days.

**Check.** $$24 + 36 = 60$$. Size: 13 days lies between 10 (all six to the end) and 15 (four from the start), as it must.

**The wrong turn** in (a) is the ordinary proportion: four is two thirds of six, so two thirds of 10 days. Fewer workers finishing sooner fails the size check.

One limit of the model: it assumes that workers never get in each other's way. By the same sum 60 workers would build the wall in a day.

**Answer:** (a) 15 days, (b) 13 days

</details>

**25.** You have two sticks, 4 cm and 9 cm long. For which lengths x of a third stick can the three be joined end to end into a triangle?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "For which lengths" asks for a range, so the answer will be an inequality. The condition comes from trying to close the triangle: two sticks must be able to reach across the third.

Each side has to be shorter than the other two together. That gives three conditions:

$$x < 4 + 9 \qquad\qquad 9 < 4 + x \qquad\qquad 4 < 9 + x$$

The first says $$x < 13$$. The second says $$x > 5$$. The third holds for every positive x. Together: $$5 < x < 13$$.

In one line, the third side lies between the difference and the sum of the other two: $$\lvert 9 - 4 \rvert < x < 9 + 4$$.

**Check.** Special cases at the borders. With x = 13 the two shorter sticks reach exactly across when laid flat along the long one, which is a line and not a triangle. With x = 5 the sticks of 4 and 5 lie flat along the 9. With x = 3 the sticks of 3 and 4 cannot span 9 at all.

**Answer:** $$5 < x < 13$$, in centimetres

</details>

**26.** A test for an illness finds 90% of the people who have it. It also raises a false alarm for 5% of the people who do not have it. One person in a hundred has the illness. Somebody tests positive. How likely is it that they are ill? Write down a guess before you calculate.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Three percentages, and each one is a percentage **of a different group**. The safest tool is the oldest one: put a definite number of people into the story and count.

Take 10,000 people.

- 1 in 100 is ill: 100 people. The test finds 90% of them: **90** positive results.
- The other 9,900 are not ill. The test alarms for 5% of them: $$0.05 \times 9{,}900 =$$ **495** positive results.

So 585 people test positive, and 90 of them are ill:

$$\frac{90}{585} \approx 0.154$$

About 15%. Most people guess close to 90%.

The 90% answers another question: of the ill, how many test positive? What was asked is: of the positive, how many are ill? The words are the same in a different order, and the two fractions have different denominators. The healthy group is so much larger than the ill one that its small share of false alarms outnumbers the true ones.

**Check.** All four groups must add up to everybody: 90 ill and found, 10 ill and missed, 495 healthy and alarmed, 9,405 healthy and cleared. $$90 + 10 + 495 + 9{,}405 = 10{,}000$$.

**Answer:** about 15%, or 2 in 13

</details>

**27.** An old scale works only for loads above 100 kg, and each of three crates weighs less than that. Weighed two at a time, they come to 150 kg, 170 kg and 160 kg. What does each crate weigh?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Three unknowns and three facts: a system of three equations. Before starting the routine, look at its shape. Every crate appears in exactly two of the weighings.

$$\begin{aligned} &A + B = 150 \\[4pt] &B + C = 170 \\[4pt] &A + C = 160 \end{aligned}$$

Add all three. Each crate is counted twice:

$$2(A + B + C) = 480 \qquad\text{so}\qquad A + B + C = 240$$

Now each crate is the total minus the pair that leaves it out:

$$\begin{aligned} &C = 240 - 150 = 90 \\[4pt] &A = 240 - 170 = 70 \\[4pt] &B = 240 - 160 = 80 \end{aligned}$$

Substitution would have reached the same result with more writing.

**Check.** In the story: $$70 + 80 = 150$$, $$80 + 90 = 170$$, $$70 + 90 = 160$$. And every crate is below 100 kg, as the question said.

**Answer:** 70 kg, 80 kg and 90 kg

</details>

**28.** A shop sells the same rice in three ways. A: 750 g for 4.20. B: 1.2 kg for 6.60. C: packets of 400 g at 3.10 each, with "three for the price of two". Which is the cheapest per kilogram?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Different amounts at different prices can be compared only after they are brought to the same unit. Price per kilogram is a rate: money divided by mass.

- A: $$\dfrac{4.20}{0.75 \text{ kg}} = 5.60$$ per kg
- B: $$\dfrac{6.60}{1.2 \text{ kg}} = 5.50$$ per kg
- C: three packets are 1.2 kg and cost two packets' price, 6.20. $$\dfrac{6.20}{1.2 \text{ kg}} \approx 5.17$$ per kg

**Check.** B and C are the same amount of rice, 1.2 kg, so their totals can be compared directly: 6.20 against 6.60. Size: all three rates lie close together, as prices for the same rice should.

Offer C is the cheapest only if you take three packets. One packet alone costs $$\frac{3.10}{0.4} = 7.75$$ per kg, the dearest rice in the shop.

**Answer:** C, at about 5.17 per kg, then B at 5.50, then A at 5.60

</details>

**29.** Solve $$\sqrt{x + 7} - \sqrt{x} = 1$$.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The unknown is under a root, so squaring will be needed. With two roots there is a choice of how to square, and one way is much better: put one root alone on a side first.

$$\sqrt{x + 7} = 1 + \sqrt{x}$$

Square both sides. The right side is a sum, so its square has a middle term:

$$
\begin{aligned}
x + 7 &= 1 + 2\sqrt{x} + x \\
6 &= 2\sqrt{x} \\
\sqrt{x} &= 3 \\
x &= 9
\end{aligned}
$$

**Check.** Squaring was used twice, so the candidate must be tested in the original equation: $$\sqrt{16} - \sqrt{9} = 4 - 3 = 1$$. It holds.

**The wrong turn** is to square each term where it stands: $$(x + 7) - x = 1$$, which says 7 = 1. The square of a difference is not the difference of the squares.

**Answer:** $$x = 9$$

</details>

**30.** Show that for every whole number n, the number $$n^3 - n$$ can be divided by 6.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "For every" needs an argument with letters. A question about what divides a number is a question about its factors, so the first move is to factor.

$$n^3 - n = n(n^2 - 1) = (n - 1)\,n\,(n + 1)$$

That is the product of three whole numbers in a row.

- Every third whole number is a multiple of 3. So among any three in a row, one is a multiple of 3.
- Every second whole number is even. So among any three in a row, at least one is even.

The product therefore has the factor 3 and the factor 2. Together they give the factor 6. (A multiple of 3 is 3k for some whole number k. If it is even as well, k must be even, because 3 times an odd number is odd. So the product is 3 times 2 times a whole number.)

**Check.** A few cases. n = 4: $$64 - 4 = 60 = 6 \times 10$$. n = 7: $$343 - 7 = 336 = 6 \times 56$$. n = 1: $$1 - 1 = 0 = 6 \times 0$$. The cases agree with the claim, but they are not the reason for it. Three cases, or three million, show nothing about the next one. The argument with the letters covers all of them, and Stage 2 is about arguments of that kind.

**Answer:** $$n^3 - n = (n - 1)n(n + 1)$$, and three numbers in a row always include a multiple of 3 and an even number.

</details>

## After the thirty

Mark each problem as in the self-test: the answer agrees, and you could defend every step. Then look at **how** each miss happened. There are three different kinds, and each has its own cure.

- **You did not see what kind of problem it was.** Read the "Recognise it" lines of the misses again, then return to this page in a week and do those problems afresh.
- **You saw it but could not carry it out.** That lesson needs another visit. The table below says which.
- **You carried it out and the result was wrong.** Find the first wrong line. Then ask which of the four checks would have caught it, and whether you ran that check.

<details class="check" markdown="1">
<summary>Which lessons each problem draws on</summary>

| Problems | Lesson |
| --- | --- |
| 1, 15, 26, 28 | [Fractions, Ratios and Percentages](/math/algebra-refresher/fractions-ratios-percentages/) |
| 4, 11, 15, 18 | [Powers, Roots and Scientific Notation](/math/algebra-refresher/powers-roots-scientific-notation/) |
| 5, 30 | [Expressions](/math/algebra-refresher/expressions/) |
| 3, 12 | [Equations and Formulas](/math/algebra-refresher/equations-and-formulas/) |
| 9, 13, 19, 25 | [Inequalities and Absolute Value](/math/algebra-refresher/inequalities-and-absolute-value/) |
| 6, 7, 17 | [Lines and the Coordinate Plane](/math/algebra-refresher/lines/) |
| 10, 27 | [Systems of Linear Equations](/math/algebra-refresher/systems-of-linear-equations/) |
| 6, 13, 22, 23 | [Quadratics](/math/algebra-refresher/quadratics/) |
| 8, 16, 21, 22, 29 | [Algebraic Fractions and Roots](/math/algebra-refresher/algebraic-fractions-and-roots/) |
| 2, 14, 20, 24 | [Units, Estimates and Four Quick Checks](/math/algebra-refresher/units-estimates-and-checks/) |

Several problems appear twice, because they need two lessons at once.

</details>

With 24 or more right you are ready for the [paper lab](/math/algebra-refresher/paper-lab/), where the same algebra is used to settle an argument between two published papers.
