---
title: "Stage 10 Mixed Practice"
description: "Twenty-four problems from the whole stage on integral calculus, in no order and without labels, each with a complete solution. You practise the two choices that nobody makes for you outside a textbook: is there something to add up here, and which method finds it? A formula, a trick, a comparison, a rule with strips, or the question how long each small piece takes."
kind: practice
level: Intermediate
time: 3 h
math: true
prereqs:
  - /math/integral-calculus/first-differential-equations/
next:
  - /math/integral-calculus/paper-lab/
---

In the lesson on parts every integral wants to be done by parts. Outside, an integral does not say what it wants. Often there is not even an integral, only a car at a charger, a glass that is half full, a snowplough that is late. You have to see that something is being added up.

This page has twenty-four problems from all fifteen lessons, in no order. Some also need the logarithms of Stage 4, the circle of Stage 6 or a level place from Stage 9.

## How to work

The four moves stay the same, in writing:

1. **Asked.** A total, a mean, a length of time, a yes or no, a mistake to be found? In which unit will it come out?
2. **Plan.** For a *situation*, write down one small piece first: a slice, a ring, a minute, a step of the charge. What is it multiplied by? For an *integral*, look at it before you calculate. Is it symmetric? Is there a pole on the way? Is the derivative of the inside standing outside? Is it a fraction in which you should divide first? Only then choose a method.
3. **Work.** One line per step. If you change the ruler, change the ends as well.
4. **Close.** Differentiate your antiderivative, or compare with a rough rectangle, or test a special case.

Every solution opens with a line called **Recognise it**. It says what in the wording gives the kind of problem away. Read it even where you were right.

Some answers are "there is none". In several problems somebody has been there before you and has made a mistake.

Do them in two sittings of twelve.

## Problems 1 to 12

**1.** An electric car stands at a fast charger. Its battery holds 75 kilowatt-hours. Up to a charge of 50 per cent the charger gives 150 kilowatts. After that the power falls evenly with the charge, down to 30 kilowatts at 100 per cent.

- (a) How long does it take from 10 to 50 per cent?
- (b) How long from 50 to 80 per cent?
- (c) How long from 80 to 100 per cent? When should you drive on?
- (d) Between 50 and 80 per cent the power goes from 150 down to 78 kilowatts. "On average that is 114 kilowatts," says the driver, and works out 11.8 minutes. Why is that not right?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The rate is known for each *charge*, not for each minute. So ask how long each small piece of charge takes (lesson 10.15). The rate is a line, and one over a line gives a logarithm.

(a) 40 per cent are 30 kilowatt-hours. At 150 kilowatts that is 0.2 hours, 12 minutes.

(b) Let s be the charge in per cent. The power is 150 − 2.4(s − 50). One per cent is 0.75 kilowatt-hours. So

$$\begin{aligned} t &= \int_{50}^{80}\frac{0.75\,ds}{150 - 2.4\,(s - 50)} \\[4pt] &= \frac{0.75}{2.4}\,\ln\frac{150}{78} = 0.204 \text{ hours} \end{aligned}$$

That is 12.3 minutes.

(c) The same with the other ends: 0.3125 · ln(78/30) = 0.299 hours, or 17.9 minutes. The last fifth takes longer than the 40 per cent of part (a). Drive on at about 80 per cent, if the next charger is not too far away.

(d) 114 is the mean over the *charge*. For a time you need the mean over the *time*, and the car spends more minutes at the low powers than at the high ones. The true mean is 22.5/0.204 = 110 kilowatts. It is lesson 10.12 again: an average over what?

**Check.** 22.5 kilowatt-hours at 150 kilowatts would take 9 minutes, at 78 kilowatts 17.3. The 12.3 lie in between ✓.

**Answer:** (a) 12 minutes. (b) 12.3 minutes. (c) 17.9 minutes; at about 80 per cent. (d) It is the average over the charge and not over the time.

</details>

**2.** Say for each integral what you see first. Then find an antiderivative and the value.

- (a) the integral of x/(x² + 9) from 0 to 4
- (b) the integral of x² $$e^{-x}$$ from 0 to 2
- (c) the integral of x²/(x² + 9) from 0 to 3
- (d) the integral of cos³ x from 0 to π/2
- (e) the integral of (ln x)/x² from 1 to e
- (f) the integral of 1/(√x (1 + √x)) from 1 to 9

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** (a) and (c) look alike and have nothing in common. That is the point of this problem. Look at the *top* before you look at the bottom.

(a) The top is half the derivative of the bottom: substitution. ½ ln(x² + 9), and from 0 to 4 it is ½ ln(25/9) = ln(5/3) = 0.511.

(b) A power times an exponential: parts, twice. −(x² + 2x + 2) $$e^{-x}$$, and the value is 2 − 10 $$e^{-2}$$ = 0.647.

(c) The top is as high as the bottom: divide first. It is 1 − 9/(x² + 9), so x − 3 arctan(x/3). The value is 3 − 3π/4 = 0.644.

(d) An odd power of a cosine: keep one cosine for the substitution, and turn the others into 1 − sin² x. The result is sin x − ⅓ sin³ x, and the value is ⅔.

(e) A logarithm times a power: parts, and the logarithm is the one to be differentiated. −(ln x + 1)/x, and the value is 1 − 2/e = 0.264.

(f) √x stands inside, and its derivative 1/(2√x) stands outside: u = 1 + √x. So 2 ln(1 + √x), and the value is 2 ln(4/2) = 1.386.

**Check.** Differentiate (e): −(1/x · x − (ln x + 1))/x² = (ln x)/x² ✓.

**Answer:** (a) 0.511. (b) 0.647. (c) 0.644. (d) ⅔. (e) 0.264. (f) 1.386.

</details>

**3.** A station for hired bicycles has 60 bicycles at six in the morning. The picture shows how many are taken and how many are brought back per hour.

{% include figure.html name="mi-bikes" caption="Bicycles per hour, from 6 to 12 o'clock. The solid line shows those taken, the dashed line those brought back." %}

- (a) At what time are there the fewest bicycles? How many?
- (b) How many are there at twelve?
- (c) The manager says: "At eight most bicycles are taken, so at eight there are the fewest." What is wrong? What is true about eight o'clock?
- (d) How many bicycles must be there at six so that the station never has fewer than 15?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two rates are given, and the question is about the amount. The amount changes by the area *between* the curves (lesson 10.1). It has its lowest value where the two rates are equal, not where one of them is largest (lesson 10.3).

(a) After eight the line of the taken falls from 40 by 15 per hour each hour. The other one rises by 10 per hour each hour and is at 10 at eight o'clock. They meet when 40 − 15u = 10 + 10u, so u = 1.2 hours: at 9:12, at a height of 22.

Taken until then: a triangle ½ · 2 · 40 = 40, and a trapezoid 1.2 · (40 + 22)/2 = 37.2. Brought back: a triangle ½ · 2.2 · 22 = 24.2. So the station has 60 − 77.2 + 24.2 = 7 bicycles.

(b) Taken: 40 + 2 · 25 + 2 · 10 = 110. Brought back: ½ · 3 · 30 + 2 · 30 = 105. There are 55 at twelve.

(c) At eight 40 per hour leave and 10 come. The number is falling by 30 per hour, faster than at any other time. But it goes on falling as long as more leave than come. A stock is lowest when its rate *is 0 and turns*, not when the rate is lowest.

(d) The deepest point is 53 below the start. So 68.

**Check.** At eight there are 60 − 40 + ½ · 1 · 10 = 25, more than at 9:12 ✓.

**Answer:** (a) At 9:12, with 7. (b) 55. (c) At eight the number falls fastest. (d) 68.

</details>

**4.** With a scale somebody measures how hard one has to pull the string of a bow with wheels at its ends.

| Drawn by, in cm | Force, in N |
| --- | --- |
| 0 | 0 |
| 10 | 110 |
| 20 | 230 |
| 30 | 270 |
| 40 | 270 |
| 50 | 220 |
| 60 | 80 |

- (a) How much energy is in the bow when it is fully drawn?
- (b) 80 per cent of it go into an arrow of 25 grams. How fast does it fly?
- (c) A plain wooden bow has the same greatest force, 270 newtons, but the force rises evenly from 0. How fast is the same arrow, with the same 80 per cent?
- (d) What is the advantage of the wheels for the person who aims?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Force along a way is work, and the force changes: an integral (lesson 10.12). There is no formula, only readings at equal distances, and an even number of strips: Simpson (lesson 10.9).

(a) With h = 0.1 metres and the weights 1, 4, 2, 4, 2, 4, 1:

$$\begin{aligned} E &= \frac{0.1}{3}\,(0 + 440 + 460 + 1{,}080 \\[4pt] &\qquad + 540 + 880 + 80) = 116 \text{ joules} \end{aligned}$$

(b) ½ · 0.025 · v² = 0.8 · 116 gives v = √7,424 = 86 metres a second.

(c) Now the area is a triangle: ½ · 0.6 · 270 = 81 joules, and v = 72 metres a second.

(d) At full draw one has to hold only 80 newtons and not 270. So there is time to aim with a quiet hand. And the bow stores more, because the curve is *fuller* under the same top.

**Check.** The trapezoids give 0.1 · (110 + 230 + 270 + 270 + 220 + 40) = 114 joules. Close to 116, and a little less, because the curve is bent downwards on most of the way ✓.

**Answer:** (a) 116 joules. (b) 86 metres a second. (c) 72 metres a second. (d) A light hold and more energy.

</details>

**5.** A lamp without a shade hangs h metres above a large floor. It sends its light evenly in all directions. A small piece of floor at the distance r from the point below the lamp gets, per square metre,

$$\frac{L}{4\pi}\cdot\frac{h}{(h^2 + r^2)^{3/2}}$$

where L is all the light of the lamp.

- (a) How much light falls on the floor inside the radius r?
- (b) How much falls on an endless floor? Could you have known that without an integral?
- (c) The lamp hangs at 2.5 metres. In which circle does half of the floor's light land? And 90 per cent?
- (d) You want light on a round table of 2.5 metres radius. How does its share of the light that goes down change if you let the lamp down from 2.5 to 1.25 metres above it?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The light depends on the distance from the middle alone: rings of the area 2πr dr (lesson 10.11). The 2r dr is the derivative of the inside: substitution (lesson 10.5). "Endless" is an improper integral (lesson 10.10).

(a) With u = h² + s²:

$$\begin{aligned} & \frac{Lh}{4\pi}\int_0^r \frac{2\pi s\,ds}{(h^2 + s^2)^{3/2}} \\[4pt] &\quad = \frac L2\left(1 - \frac{h}{\sqrt{h^2 + r^2}}\right) \end{aligned}$$

(b) For r → ∞ the fraction goes to 0: exactly L/2. Of course. Every ray that starts downwards must hit an endless floor somewhere, and half of the rays start downwards. The height of the lamp does not matter.

(c) Half: h/√(h² + r²) = ½, so r = √3 · h = 4.3 metres. For 90 per cent the fraction must be 0.1, so r = √99 · h = 25 metres. The rest of the light goes very far and is lost. That is why lamps have shades.

(d) At 2.5: 1 − 1/√2 = 29 per cent of the light that goes down. At 1.25: 1 − 1/√5 = 55 per cent.

**Check.** For a small r the formula should be the area πr² times the light below the lamp, L/(4πh²), so Lr²/(4h²). With r/h = 0.1 the bracket is 1 − 1/√1.01 = 0.00496, almost half of 0.1². Times L/2 that is it ✓.

**Answer:** (a) ½L(1 − h/√(h² + r²)). (b) L/2. (c) 4.3 and 25 metres. (d) From 29 to 55 per cent.

</details>

**6.** Five lines from five notebooks. Each has a mistake. Find it, name it, and correct the result.

- (a) "The integral of 1/x² from −1 to 2 is [−1/x] = −½ − 1 = −3/2."
- (b) "For the integral of x $$e^{x^2}$$ from 0 to 2 I set u = x². So it is ½ times the integral of $$e^u$$ from 0 to 2, and that is 3.19."
- (c) "The mean of x between 0 and 3 is 1.5. So the mean of x² is 2.25."
- (d) "The integral of sin² x is ⅓ sin³ x + C."
- (e) "The integral of sin x from 0 to 2π is 0. So the wave encloses no area with the axis."

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** You are not asked for a method. You are asked for a *test* that would have caught the mistake. Each of the five fails a different one.

(a) The function is positive everywhere, so −3/2 cannot be an area. There is a pole at 0, in the middle of the way. The integral has no value at all.

(b) The ruler was changed, but not the ends. When x = 2, u is 4. So it is ½($$e^4$$ − 1) = 26.8. The rough test: at x = 2 the function is 109, and 3.19 for the whole area is far too little.

(c) The mean of a square is not the square of the mean. The mean of x² is ⅓ · 27/3 = 3. Large values count more when they are squared.

(d) Differentiate: sin² x · cos x. A factor too much. The rule for powers does not work with something inside unless its derivative stands there as well. Right is x/2 − ¼ sin 2x + C.

(e) The integral counts what lies below the axis as negative. The two halves cancel. The enclosed area is 2 + 2 = 4.

**Check.** (d) The derivative of x/2 − ¼ sin 2x is ½ − ½ cos 2x = sin² x ✓.

**Answer:** (a) No value. (b) 26.8. (c) 3. (d) x/2 − ¼ sin 2x + C. (e) The integral is 0, the area is 4.

</details>

**7.** One morning it begins to snow, and it snows evenly all day. At noon a snowplough starts. It moves a fixed volume of snow per hour, so the deeper the snow, the slower it is. In the first hour it gets 2 kilometres, in the second hour 1 kilometre. *When did it begin to snow?*

- (a) Let T be the hours from the first flake until noon. How fast is the plough t hours after noon?
- (b) Write both distances with T, and find T.
- (c) How far does it get in the third hour?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** It looks as if nothing were given. But "the deeper, the slower" is a rate, and the depth is known up to a factor: it grows evenly from the first flake. A speed like one over the time gives a logarithm for the distance.

(a) The depth is like T + t. So the speed is k/(T + t) with some k.

(b) Add up the speed over each hour:

$$\begin{aligned} k\ln\frac{T + 1}{T} &= 2 \\[4pt] k\ln\frac{T + 2}{T + 1} &= 1 \end{aligned}$$

The first is twice the second. The k drops out:

$$\frac{T + 1}{T} = \left(\frac{T + 2}{T + 1}\right)^2$$

So (T + 1)³ = T(T + 2)². Multiplied out, T³ + 3T² + 3T + 1 = T³ + 4T² + 4T, and what is left is T² + T − 1 = 0:

$$T = \frac{\sqrt5 - 1}{2} = 0.618 \text{ hours}$$

That is 37 minutes. It began to snow at 11:23.

(c) k = 2/ln(1.618/0.618) = 2.078. In the third hour it gets 2.078 · ln(3.618/2.618) = 0.67 kilometres.

**Check.** The second hour: 2.078 · ln(2.618/1.618) = 1.000 ✓. The depth of the snow and the strength of the plough were never needed.

**Answer:** (a) k/(T + t). (b) T = 0.618 hours, at 11:23. (c) 670 metres.

</details>

**8.** A hut in the mountains has solar cells and no other electricity. On a clear day they give 8 sin(π(t − 6)/12) kilowatts between 6 and 18 o'clock. The hut uses the same power all day and all night, and on such a day it uses exactly what the cells give.

- (a) How much energy is that per day? Which power does the hut use?
- (b) Between which times do the cells give more than the hut needs?
- (c) How large must the battery be?
- (d) "Over the day it balances, so we do not need much of a battery." How much of a day's energy must go through it?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "How large must the store be" is always the same question: how much piles up while more comes in than goes out? That is the area between two curves, only where the first is above the second.

(a) The half wave has the area 8 · 24/π = 61.1 kilowatt-hours. Over 24 hours that is a use of 2.55 kilowatts.

(b) 8 sin θ = 2.546 means sin θ = 1/π, so θ = 0.3239. In hours that is 0.3239 · 12/π = 1.24 after sunrise. So from 7:14 to 16:46.

(c) With θ as the ruler, dt = (12/π) dθ:

$$\begin{aligned} & \frac{12}{\pi}\int_{0.3239}^{\pi - 0.3239}(8\sin\theta - 2.546)\,d\theta \\[4pt] &\quad = \frac{12}{\pi}\,(16 \cdot 0.9480 - 2.546 \cdot 2.494) \end{aligned}$$

That is 3.820 · 8.818 = 33.7 kilowatt-hours.

{% include figure.html name="mi-hut" caption="The power of the cells and the steady use of the hut. The shaded area above the line goes into the battery and comes out again in the night." %}

(d) 33.7 of 61.1, so 55 per cent. A balance over the day says nothing about the store. It says only that the two shaded parts are equal.

**Check.** From the other side: between 16:46 and 7:14 the hut uses 14.47 · 2.546 = 36.84. In the early and the late light the cells give 61.1 · (1 − 0.9480) = 3.18 of it. The battery must give the other 33.7 ✓.

**Answer:** (a) 61.1 kilowatt-hours, 2.55 kilowatts. (b) From 7:14 to 16:46. (c) 33.7 kilowatt-hours. (d) 55 per cent.

</details>

**9.** To find out what slows a car down, engineers let it roll on a level road with the clutch pressed. The result for one car:

$$\frac{dv}{dt} = -(0.12 + 0.0003\,v^2)$$

in metres and seconds. The first part is the rolling of the tyres, the second is the air.

- (a) How long does it take from 30 metres a second (108 km/h) until the car stands still?
- (b) How far does it roll? (Use dv/dt = v · dv/dx.)
- (c) At which speed are the two parts equal? How long does it take from 30 to 20, and how long from 10 to 0?
- (d) What would happen without the tyres, and what without the air?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The rate depends on v alone, so it separates (lesson 10.15). One over a sum of squares is an arctangent, v over the same thing is a logarithm (lesson 10.8).

(a) The two constants are √(0.12 · 0.0003) = 0.006 and √(0.0003/0.12) = 0.05. So

$$\begin{aligned} t &= \int_0^{30}\frac{dv}{0.12 + 0.0003v^2} \\[4pt] &= \frac{\arctan(0.05 \cdot 30)}{0.006} = \frac{0.9828}{0.006} = 164 \text{ s} \end{aligned}$$

(b) Now the way: dx = v dv/(0.12 + 0.0003v²). The top is a part of the derivative of the bottom:

$$x = \frac{1}{0.0006}\ln\frac{0.12 + 0.27}{0.12} = 1{,}964 \text{ metres}$$

(c) 0.12 = 0.0003v² at v = 20 metres a second, 72 km/h. From 30 to 20: (0.9828 − 0.7854)/0.006 = 33 seconds. From 10 to 0: 0.4636/0.006 = 77 seconds. Fast cars lose speed quickly, because the air grows with the square.

(d) Without the tyres: ∫dv/(0.0003v²) down to 0 is infinite, and so is ∫dv/(0.0003v). The car becomes slower and slower, never stops, and goes as far as you like. Without the air: 30/0.12 = 250 seconds, and the speed falls evenly.

**Check.** The mean speed is 1,964/164 = 12 metres a second. That is less than 15, as it should be, for the car is slow for a long time ✓.

**Answer:** (a) 164 seconds. (b) 1,964 metres. (c) 20 metres a second; 33 and 77 seconds. (d) It never stops; it stops after 250 seconds.

</details>

**10.** A program adds up strips with the rule of the midpoints. For four integrals it has printed what it gets with 10, 20, 40 and 80 strips. The names of the integrals are lost.

| Strips | A | B | C | D |
| --- | --- | --- | --- | --- |
| 10 | 0.85588 | 0.66838 | 4.26651 | 3.62758 |
| 20 | 0.85569 | 0.66730 | 4.95935 | 3.62760 |
| 40 | 0.85564 | 0.66689 | 5.65242 | 3.62760 |
| 80 | 0.85563 | 0.66675 | 6.34554 | 3.62760 |

- (a) One of them has no value. Which one? What does it look like near the bad place?
- (b) One is √x from 0 to 1, whose value is ⅔. Which one, and why is it not as good as A?
- (c) One is a wave that is added up over exactly one full period. Which one gives that away?
- (d) Use only the first two lines of A. What can you make of them?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** You see only results. But the *steps* between them speak: how much smaller do they become when the strips are halved? (Lesson 10.9.)

(a) C. The steps are 0.69284, 0.69307 and 0.69312. They do not get smaller. Each doubling adds ln 2 = 0.6931. So the total grows like ln n, and the function is like 1/x near the bad place. Without the other lines nobody would doubt the 4.26651.

(b) B. Its misses are 0.00171, 0.00063, 0.00022 and 0.00008. Each is about 2.8 times smaller than the one before, not 4 times. At 0 the root is upright, and there the rule has nothing to hold on to. A has misses that become 4 times smaller. That is a smooth function.

(c) D. With 20 strips all the digits are there. For a full period of a smooth wave the misses at one end cancel those at the other (lesson 10.9).

(d) If the misses become 4 times smaller, the miss that is left is a third of the last step. The step is 0.85569 − 0.85588 = −0.00019, a third of it −0.00006. So 0.85569 − 0.00006 = 0.85563. That is what the program finds with 80 strips, and you have it from 20.

**Check.** A was $$e^{-x^2/2}$$ from 0 to 1, and its value is 0.855624 ✓. C was 1/x, and D was 2π/(2 + cos 2πx) from 0 to 1 with the value 2π/√3 = 3.627599 ✓.

**Answer:** (a) C, like 1/x. (b) B; it is upright at 0. (c) D. (d) 0.85563, the value of the last line.

</details>

**11.** Which of these have a value? Do not calculate it, except in (c). Say each time where the bad places are and what the function is like there.

- (a) the integral of 1/√(x³ + 1) from 1 to infinity
- (b) the integral of 1/√(sin x) from 0 to 1
- (c) the integral of 1/(x² + √x) from 0 to infinity. If it has a value, find it. You may use that the integral of 1/(1 + u³) from 0 to infinity is 2π/(3√3).
- (d) the integral of 1/(x ln x) from 2 to infinity
- (e) the integral of tan x from 0 to π
- (f) the sum of (√(k + 1) − √k)/k over all whole numbers k from 1 on

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Which have a value" is lesson 10.10. The method is always the same: find every bad place, look at each one alone, and compare with a power. The border is 1/x, on both sides.

(a) Only the far end. There it is like $$x^{-3/2}$$, a power beyond the border. It has a value.

(b) Only 0. There sin x is like x, so the function is like $$x^{-1/2}$$. It has a value.

(c) Two bad places. Near 0 the root is the larger part: like $$x^{-1/2}$$, good. Far out x² is the larger part: like $$x^{-2}$$, good. With u = √x, so dx = 2u du:

$$\int_0^\infty \frac{2u\,du}{u^4 + u} = 2\int_0^\infty\frac{du}{u^3 + 1} = \frac{4\pi}{3\sqrt3}$$

That is 2.418.

(d) The substitution u = ln x makes ∫du/u of it. That is the border itself, and it has no value. The logarithm in the bottom helps, but not enough.

(e) At π/2 the tangent is like 1/(π/2 − x). No value. The two sides look as if they would cancel, but each of them alone is infinite.

(f) √(k + 1) − √k is 1/(√(k + 1) + √k), so about 1/(2√k). Divided by k it is like ½ $$k^{-3/2}$$. By the integral test (lesson 10.13) the sum has a value.

**Check.** (d) by blocks: from $$10^{1}$$ to $$10^{10}$$ the total is ln 10 = 2.3, and from $$10^{10}$$ to $$10^{100}$$ it is once more ln 10. It never ends ✓.

**Answer:** (a) Yes. (b) Yes. (c) Yes, 2.418. (d) No. (e) No. (f) Yes.

</details>

**12.** Three glasses, all 8 centimetres deep inside. The first is a straight tumbler. The second is a bowl whose wall follows y = x². The third is a pointed cocktail glass, a cone.

{% include figure.html name="mi-glasses" caption="The three glasses from the side. The bowl is a parabola that is turned around its axis." %}

- (a) To what height must you fill each one so that it is *half full*?
- (b) A bartender fills the cocktail glass to half of its height. How much of the full drink does the guest get?
- (c) How much of a full cocktail glass is in the last centimetre below the rim?
- (d) A glass has a wall with the radius r = c $$h^p$$ at the height h. Where is it half full? Which p gives a glass in which the marks for a quarter, a half and three quarters are at equal distances?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A volume out of discs (lesson 10.11). The size of the glass is not given, so it cannot matter: only the *power* of h counts.

(a) The disc at the height z has the area πr². For the tumbler it is constant, and the volume goes with h. For the bowl r² = z, and the volume goes with h². For the cone r goes with z, r² with z², and the volume with h³. Half of the volume means

- tumbler: h/8 = ½, 4 centimetres
- bowl: (h/8)² = ½, 5.66 centimetres
- cone: (h/8)³ = ½, 6.35 centimetres

(b) (½)³ = ⅛. An eighth. It looks like half a drink.

(c) 1 − (7/8)³ = 33 per cent. A third of the drink is in the last centimetre. That is why these glasses are so easy to spill.

(d) V goes with $$h^{2p+1}$$, so half full is at $$\left(\tfrac12\right)^{1/(2p+1)}$$ of the height. Equal distances need 2p + 1 = 1, so p = 0. Only a straight glass has even marks. A measuring jug that gets wider needs marks that come closer together.

**Check.** p = ½ is the bowl. It gives √½ = 0.707, and 0.707 · 8 = 5.66 ✓.

**Answer:** (a) 4, 5.66 and 6.35 centimetres. (b) An eighth. (c) A third. (d) At (½) to the power 1/(2p + 1) of the height; p = 0.

</details>

## Problems 13 to 24

**13.** A photo of a note in a canteen once went round the world. It said: "The password of the wireless network is the first ten digits of the answer." Below it stands

$$\int_{-2}^{2}\left(x^3\cos\frac x2 + \frac12\right)\sqrt{4 - x^2}\,dx$$

- (a) What is the password?
- (b) Find the integral of 1/(1 + $$e^x$$) from −1 to 1. (Compare the values at x and at −x.)
- (c) Find the integral of sin³ x/(sin³ x + cos³ x) from 0 to π/2. (What becomes of it if you walk from the other end?)
- (d) What do the three have in common?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** An integral that looks monstrous and runs between −a and a: look for symmetry before you do anything else.

(a) Multiply out. The first part is x³ · cos(x/2) · √(4 − x²). The cube changes its sign when x does, the other two do not. So it is odd, and from −2 to 2 it is 0. The second part is half of the root, and the root is a half circle with the radius 2 and the area 2π. So the answer is π, and the password is 3141592653.

(b) The value at −x is 1/(1 + $$e^{-x}$$) = $$e^x$$/($$e^x$$ + 1). Together with the value at x that is 1. So the mean of each pair is ½, and the integral is ½ · 2 = 1.

(c) From the other end, x becomes π/2 − x, and sine and cosine change places. So the integral is the same as that of cos³ x/(sin³ x + cos³ x). The two add up to the integral of 1, which is π/2. Each is π/4.

(d) In none of them was an antiderivative needed. Two values that belong together were paired, and the pairs are simple.

**Check.** (b) At x = 1 the value is 0.269, at −1 it is 0.731. Together 1 ✓.

**Answer:** (a) 3141592653. (b) 1. (c) π/4. (d) Pairs of values.

</details>

**14.** The air at the ground weighs 1.2 kilograms per cubic metre. At the height h (in metres) it weighs 1.2 · $$e^{-h/8{,}400}$$. (Problem 9 of lesson 10.15 shows where that comes from.)

- (a) How many kilograms of air stand on one square metre of ground? Which pressure is that? The barometer shows 101,000 pascals.
- (b) Suppose the air did not get thinner. How high would it reach?
- (c) Below which height is half of all the air? Which share is below an airliner at 11 kilometres?
- (d) What is the mean height of a kilogram of air?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A density along a line, and the line has no end: an improper integral of an exponential (lesson 10.10). The mean height is a weighted mean, and x times an exponential calls for parts (lessons 10.12 and 10.6).

(a) 1.2 · 8,400 = 10,080 kilograms, ten tonnes. Times 9.81 that is 98,900 pascals. The barometer says 101,000. A model with only two numbers in it, 1.2 and 8,400, misses by 2 per cent.

(b) 8,400 metres. That is what the number in the exponent *means*: the height of the air if all of it were as dense as at the ground. The Earth has a radius of 6,371 kilometres. Compared with its size, the Earth has a coat of air as thin as the skin of an apple.

(c) 1 − $$e^{-h/8{,}400}$$ = ½ gives h = 8,400 · ln 2 = 5,820 metres. Below 11,000 metres: 1 − $$e^{-1.310}$$ = 73 per cent.

(d) The integral of h · $$e^{-h/8{,}400}$$ over that of $$e^{-h/8{,}400}$$ is 8,400² / 8,400 = 8,400 metres.

**Check.** The mean height is larger than the height below which half of the air lies. It must be, for the high part has a long tail ✓.

**Answer:** (a) 10,080 kilograms, 98,900 pascals. (b) 8,400 metres. (c) 5,820 metres; 73 per cent. (d) 8,400 metres.

</details>

**15.** You have a straight measuring cup, 8 centimetres wide and 10 deep, and the marks have worn off.

{% include figure.html name="mi-cup" caption="The cup is tilted until the water just reaches the rim. Left: it still covers the whole bottom. Right: it covers exactly half of the bottom." %}

- (a) You tilt the full cup until the surface goes from the rim to the opposite edge of the bottom. How much is left?
- (b) You tilt on, until the surface goes from the rim to the *middle line* of the bottom. Find what is left. Take slices that stand upright and parallel to this middle line.
- (c) Find it once more with slices at a right angle to them.
- (d) Which share of the full cup is it?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A volume that is not turned around an axis: slices (lesson 10.11). There are two good directions for the cut. If both give the same number, you can trust it.

(a) The surface cuts the cylinder into two equal halves. Turn one round, and it is the other. So 251 cubic centimetres of 503. No integral needed.

(b) Let y be the distance from the middle line, from 0 to r = 4. The water there is as high as the slanted surface, hy/r. The slice is as wide as the circle, 2√(r² − y²). So

$$\begin{aligned} V &= \int_0^r \frac{h\,y}{r}\cdot 2\sqrt{r^2 - y^2}\,dy \\[4pt] &= \frac{2h}{r}\cdot\frac{r^3}{3} = \tfrac23\,r^2h \end{aligned}$$

The y stands outside as the derivative of the inside: substitution. ⅔ · 16 · 10 = 107 cubic centimetres.

(c) Now let x run along the middle line, from −r to r. The slices are right triangles. The base is √(r² − x²), and the height is h/r times that. The area is ½ (h/r)(r² − x²), and

$$\begin{aligned} V &= \frac{h}{2r}\int_{-r}^{r}(r^2 - x^2)\,dx \\[4pt] &= \frac{h}{2r}\cdot\frac{4r^3}{3} = \tfrac23\,r^2h \end{aligned}$$

(d) ⅔r²h/(πr²h) = 2/(3π) = 21 per cent. A cylinder is a round thing, and yet there is no π in the volume of this piece.

**Check.** 107 is less than half of 251. The piece in (b) is well inside the piece in (a) ✓.

**Answer:** (a) 251 cubic centimetres. (b) and (c) 107 cubic centimetres. (d) 21 per cent, a good fifth.

</details>

**16.** The Great Pyramid was 147 metres high, and its square base has a side of 230 metres. Take 2,600 kilograms for a cubic metre of stone.

- (a) How much work is it to lift all the stones to their places?
- (b) At half of the height, how much of the stone is in place? How much of the work is done?
- (c) A person who hauls all day does perhaps 240,000 joules of useful work. Suppose the building took 20 years with 300 working days each. How many people were needed for the lifting?
- (d) Now build the pyramid from 210 equal steps instead of a smooth slope. Each step is as wide everywhere as the smooth pyramid is at the *lower* edge of the step. How much more stone is that than in the smooth pyramid, in per cent?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Each layer is lifted by a different height: work follows the pieces (lesson 10.12). (d) is a sum against an integral (lesson 10.13).

(a) At the height z the side is 230(1 − z/147). With H = 147:

$$\begin{aligned} W &= \int_0^H 2{,}600 \cdot 9.81 \cdot z \cdot 230^2\left(1 - \tfrac zH\right)^2 dz \\[4pt] &= 2{,}600 \cdot 9.81 \cdot 230^2 \cdot \frac{H^2}{12} \end{aligned}$$

That is 2.43 · 10¹² joules. (The integral of u(1 − u)² from 0 to 1 is 1/12.)

(b) The missing top is a pyramid of half the size, so an eighth of the stone. 7/8 is in place. For the work, the integral of u(1 − u)² from 0 to ½ is 0.0573, and that is 69 per cent of 1/12. When it is half as high, seven eighths of the stone are there, but still almost a third of the lifting is left.

(c) 2.43 · 10¹² / (6,000 · 240,000) = 1,690 people. Not a hundred thousand. Of course others must break the stones, bring them and build the ramps.

(d) Every step sticks out over the smooth surface. So the sum is a left sum of a falling function. It is too large by about half of the first block (lesson 10.13): ½ · 230² · 0.70 = 18,500 cubic metres. The volume is 230² · 147/3 = 2.59 million. That is 0.7 per cent. (The real pyramid has about 210 layers too, but they lay *inside* a smooth casing that is almost gone today. For steps inside, take the right sum. It is too small by the same 0.7 per cent.)

**Check.** The mean height of a pyramid is H/4 = 36.75 metres. 2.59 million · 2,600 · 9.81 · 36.75 = 2.43 · 10¹² ✓.

**Answer:** (a) 2.43 · 10¹² joules. (b) 7/8 of the stone, 69 per cent of the work. (c) About 1,700. (d) 0.7 per cent.

</details>

**17.** A night market has a strange rule. Whoever opens a stall x hours after sunset must close it 2x hours after sunset. At the time t (in hours after sunset) 600 · $$e^{-(t/3)^2}$$ visitors come by per hour.

- (a) When should one open, to see as many visitors as possible?
- (b) How many come by? You need erf(0.9614) = 0.8261 and erf(0.4807) = 0.5034.
- (c) On another evening the number per hour is 600/t. When should one open?
- (d) And if it is 600/t²? Which property of the curve decides?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The function of x is an integral, and *both* ends move, at different speeds (lessons 10.3 and 10.14). For the best x you need only the derivative, and that has no integral in it.

(a) F(x) is the integral of the rate from x to 2x. Its derivative is

$$F'(x) = 2 \cdot 600\,e^{-(2x/3)^2} - 600\,e^{-(x/3)^2}$$

It is 0 when 2 = $$e^{3x^2/9}$$, so x² = 3 ln 2 and x = 1.44 hours. Open 1 hour and 27 minutes after sunset, close after 2 hours and 53 minutes.

(b) 600 · 3 · 0.8862 · (0.8261 − 0.5034) = 515 visitors.

(c) The integral of 600/t from x to 2x is 600 ln 2 = 416, whatever x is. It makes no difference at all.

(d) It is 600(1/x − 1/(2x)) = 300/x. The earlier, the better. What counts is whether the rate at 2x is more or less than *half* of the rate at x. For 1/t it is exactly half. This is the border from lesson 10.10 once more.

**Check.** (b) At x = 1 one would see 465, at x = 2 it is 457. Both are less than 515 ✓.

**Answer:** (a) 1.44 hours after sunset. (b) 515. (c) It does not matter. (d) As early as possible; compare f(2x) with half of f(x).

</details>

**18.** For more than a hundred years many weather stations took the temperature at 7, 14 and 21 o'clock, and called (T₇ + T₁₄ + 2T₂₁)/4 the mean of the day. Others took the middle between the highest and the lowest value.

- (a) On a clear day T = 14 + 6 cos(π(t − 15)/12). What is the true mean? What do the two rules give?
- (b) On another day the sun breaks through at noon, and 2 cos(π(t − 14)/6) is added. What is the true mean now? The highest value is 21.9 and the lowest 8.7. What do the two rules give?
- (c) A modern station measures at 1, 7, 13 and 19 o'clock and takes the simple mean. What does it get on both days? Why?
- (d) A station changes from one rule to another in 1970. What must a researcher watch out for who looks for a warming of half a degree?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A mean over a full period, from a few readings: that is a rule for an integral (lesson 10.9). For a wave over a full period, equal distances are nearly unbeatable.

(a) A cosine has the mean 0 over 24 hours. So the true mean is 14. With T₇ = 11, T₁₄ = 19.80 and T₂₁ = 14, the first rule gives 14.70. The second gives (20 + 8)/2 = 14.

(b) The added wave goes through exactly two periods a day, so the mean is still 14. Now T₇ = 9.27, T₁₄ = 21.80 and T₂₁ = 12.27, and the first rule gives 13.90. The second gives (21.9 + 8.7)/2 = 15.3.

(c) The first day: 8.80, 11.00, 19.20 and 17.00, mean 14.00. The second day: 10.54, 9.27, 20.93 and 15.27, mean 14.00. Six hours are half a period of the fast wave and a quarter of the slow one. In both the four values cancel exactly.

(d) On the first day the second rule is 0.7 degrees lower than the first, on the second day it is 1.4 degrees higher. So it depends on the kind of day. A change of the rule makes a step in the curve that has nothing to do with the climate. Such series must be corrected first, with some years in which both rules were used side by side.

**Check.** T₂₁ on the first day: cos(π · 6/12) = 0, so 14 ✓.

**Answer:** (a) 14; 14.70 and 14. (b) 14; 13.90 and 15.3. (c) 14.00 on both. (d) The change of the rule itself.

</details>

**19.** More than three thousand years ago people measured the hours of the night with a vessel from which water ran out through a small hole. The water leaves with the speed √(2gh) when it stands h metres above the hole.

- (a) The vessel is a straight cylinder, filled 16 centimetres high, and it is empty after 4 hours. Where are the marks for the hours?
- (b) Which shape must a vessel have so that the marks are at equal distances?
- (c) Such a vessel is to be 40 centimetres high and run for 8 hours. The hole is 1 millimetre wide. What is the radius at the top, and what is it at half of the height?
- (d) How many litres does it hold?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** What runs out in a second is known, and it depends on the height: a differential equation (lesson 10.15). In (b) the question is turned round. The solution is given, and you look for the vessel.

(a) A · h′ = −s√(2gh), so h′ is like √h, and √h falls evenly (Step 6 of lesson 10.15). √16 = 4, so it loses 1 per hour. The marks are at 16, 9, 4, 1 and 0 centimetres. The first hour takes 7 centimetres, the last one only 1.

(b) Now h′ is to be constant. From A(h) · h′ = −s√(2gh) follows A(h) like √h. The area is πr², so r is like $$h^{1/4}$$, and h like r⁴. Turn the curve y = x⁴ around its axis.

(c) h must fall by 5 centimetres an hour, 1.389 · 10⁻⁵ metres a second. The hole has s = π · 0.0005² = 7.854 · 10⁻⁷ square metres, and at the top the water leaves with √(2 · 9.81 · 0.4) = 2.801 metres a second. So

$$A = \frac{7.854 \cdot 10^{-7} \cdot 2.801}{1.389 \cdot 10^{-5}} = 0.158 \text{ m}^2$$

and r = 22.5 centimetres. At half of the height the radius is smaller by the factor (½)$$^{1/4}$$ = 0.841: 18.9 centimetres.

(d) The area goes with √h, and the integral of √h is ⅔ of the box: ⅔ · 0.158 · 0.4 = 0.042 cubic metres, 42 litres.

**Check.** 42 litres in 8 hours are 1.46 millilitres a second. At the top 7.854 · 10⁻⁷ · 2.801 cubic metres leave each second, 2.20 millilitres. The mean of √h is ⅔ of its largest value, and ⅔ · 2.20 = 1.47 ✓.

**Answer:** (a) At 16, 9, 4, 1 and 0 centimetres. (b) y = x⁴, turned. (c) 22.5 and 18.9 centimetres. (d) 42 litres.

</details>

**20.** A large capacitor of C = 100 farads is charged from a source of U = 2.7 volts through a wire with the resistance R. The current falls like I = (U/R) $$e^{-t/(RC)}$$.

- (a) The source gives the power U · I. How much energy does it give in all?
- (b) In the wire the power R · I² becomes heat. How much energy is that in all?
- (c) How much is in the capacitor at the end? How does all this depend on R?
- (d) Now charge in two steps: first from a source of U/2 until nothing flows any more, then from U. How much energy is lost? What does that suggest?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "In all" for something that fades away: the area under an exponential from 0 to infinity is the first height times the time constant (lesson 10.10). The square of an exponential is an exponential with half of the time constant.

(a) U · (U/R) · RC = CU² = 100 · 7.29 = 729 joules.

(b) R · (U/R)² · ½RC = ½CU² = 364.5 joules.

(c) The rest, 364.5 joules. *R has dropped out.* A thick wire makes the current large and the time short, a thin one the other way round. Half of the energy is lost in every case.

(d) In each step the voltage at the wire begins at U/2. So each step loses ½C(U/2)² = ⅛CU², and both together ¼CU² = 182 joules, half of what was lost before. With n steps it is only the nth part. If the voltage of the source climbs slowly together with that of the capacitor, almost nothing is lost. Good chargers do exactly that.

In a computer chip every little switch is such a capacitor. It is filled and emptied a billion times a second through a resistance. That is why the heat of a chip grows with the number of cycles and with the *square* of the voltage.

**Check.** (d) from the other side: in each step the charge ½CU leaves the source, first at U/2, then at U. That is ¼CU² + ½CU² = ¾CU². In the capacitor there is ½CU² at the end. So ¼CU² is lost ✓.

**Answer:** (a) CU², 729 joules. (b) ½CU², 364.5 joules. (c) 364.5 joules; not at all. (d) 182 joules; many small steps lose little.

</details>

**21.** Three slides lead from a platform 2 metres high to a place that is 4 metres away on the ground. There is almost no friction, so at the depth y below the platform the speed is √(2gy).

{% include figure.html name="mi-slides" caption="Three ways from the platform to the ground. Which child is down first?" %}

- (a) The straight slide. How long does it take?
- (b) The bent slide goes down at 45 degrees and then runs level. How long does it take, if the bend costs no speed?
- (c) The curved slide is a part of the path of a point on a rolling wheel: x = r(φ − sin φ) and y = r(1 − cos φ), with r = 1.034 metres, from φ = 0 to φ = 3.508. Show that every piece dφ takes the *same* time, and find the total.
- (d) The integral for the time in (a) has a bad place. Where? Why does the child still arrive?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The speed is known at every place, and the time is wanted. So ask how long each piece of the way takes: ds/v (lessons 10.15 and 10.11).

(a) The slide is √20 = 4.472 metres long, and along it the acceleration is 9.81 · 2/4.472 = 4.387. From 4.472 = ½ · 4.387 · t² follows t = 1.43 seconds.

(b) The first part is √8 = 2.828 metres long with the acceleration 6.937: 0.903 seconds. At its end the speed is 6.264 metres a second. The level part takes 2/6.264 = 0.319 seconds. Together 1.22 seconds. The way is longer, and still it is quicker, for the child is fast early.

(c) dx = r(1 − cos φ) dφ and dy = r sin φ dφ. So

$$\begin{aligned} ds &= r\sqrt{2 - 2\cos\varphi}\;d\varphi \\[4pt] v &= \sqrt{2gr(1 - \cos\varphi)} \end{aligned}$$

The roots cancel, and ds/v = √(r/g) dφ. Every piece dφ takes the same time. In all 3.508 · √(1.034/9.81) = 1.14 seconds. Near the end it even dips 7 centimetres below the ground and comes up again, and it is still the quickest of the three. In fact no other slide between these two places is quicker. That can be proved, but not yet with your tools.

(d) At the start, where v = 0. There ds/v is like dy/√y. The infinite place is of the harmless kind (lesson 10.10), so the time is finite.

**Check.** The curve ends at x = 1.034 · (3.508 + 0.358) = 4.00 and y = 1.034 · 1.934 = 2.00 ✓.

**Answer:** (a) 1.43 seconds. (b) 1.22 seconds. (c) √(r/g) dφ for each piece; 1.14 seconds. (d) At the start; 1/√y has a finite area.

</details>

**22.** A dimmer makes a lamp darker by switching the current on late. In each half wave it waits until the angle α, and lets the rest through.

{% include figure.html name="mi-dimmer" caption="One wave of the mains. The dimmer lets only the shaded parts through." %}

The power of the lamp goes with the square of the voltage, so with sin².

- (a) Which share of the full power is left? Find P(α), for α from 0 to π.
- (b) What is the share for α = 45°, 90° and 135°?
- (c) For which angle is it a quarter? Start at α = 2 and take one step with Newton's method.
- (d) The angle grows evenly with the turning of the knob. Where does the lamp react most strongly?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** An even power of a sine: half of 1 − cos 2x (lesson 10.7). The share is a function defined by an integral. Its slope is the curve inside, and that is all that Newton's method needs (lesson 10.14).

(a) The integral of sin² x from 0 to π is π/2. So

$$\begin{aligned} P(\alpha) &= \frac2\pi\int_\alpha^\pi \sin^2x\,dx \\[4pt] &= 1 - \frac\alpha\pi + \frac{\sin 2\alpha}{2\pi} \end{aligned}$$

(b) 45°: 1 − 0.25 + 0.159 = 0.909. 90°: 0.5. 135°: 0.091. Two values that add up to 1, for the picture is symmetric.

(c) P(2) = 1 − 0.63662 − 0.12045 = 0.2429. The slope is −(2/π) sin² 2 = −0.5264. The share must rise by 0.0071, so α must fall by 0.0071/0.5264 = 0.013. α = 1.987, or 113.8 degrees.

(d) The slope is −(2/π) sin² α, and it is steepest at 90 degrees. In the first and the last eighth of the way the knob does almost nothing: from 0 to 22.5 degrees the lamp loses 1.2 per cent. That is why cheap dimmers seem to have a dead end.

**Check.** P(1.9866) = 0.2500 ✓.

**Answer:** (a) P = 1 − α/π + (sin 2α)/(2π). (b) 0.909, 0.5 and 0.091. (c) 113.8 degrees. (d) In the middle.

</details>

**23.** A game: you begin with 1,000, and every day your money is multiplied by a random number between 0.5 and 1.5. All numbers in between are equally likely.

- (a) What is the mean of the factor? What does that promise for 100 days?
- (b) The money after many days is a product. Which mean decides about a product? Find the mean of ln x between 0.5 and 1.5.
- (c) What is a typical fortune after 100 days, if you start with 1,000?
- (d) How can (a) and (c) both be true?
- (e) You put only half of your money into the game each day, and keep the other half. The factor then lies between 0.75 and 1.25. What does the typical fortune look like now?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Multiplied again and again": take logarithms, and the product becomes a sum (lesson 4.4). The mean of a function over a range is an integral divided by the length (lesson 10.12), and ln x alone is integrated by parts (lesson 10.6).

(a) The mean factor is 1. So on average nothing is lost and nothing is won. Think of very many players. Those who hold the same sum today hold on average the same sum tomorrow, whatever happened to them before. So the mean over all players does not move from one day to the next, and after 100 days the mean fortune is still 1,000.

(b) The logarithm of the product is the sum of the logarithms. So the mean of ln x decides:

$$\int_{0.5}^{1.5}\ln x\,dx = \Bigl[x\ln x - x\Bigr]_{0.5}^{1.5} = -0.0452$$

It is negative, although the mean of x is 1. A factor of 0.5 and one of 1.5 together make 0.75, not 1.

(c) After 100 days the logarithm has fallen by about 4.52. $$e^{-4.52}$$ = 0.0109, so of 1,000 about 11 are left.

(d) A very few players have had many large factors one after the other and own millions. Nearly everybody else has nearly nothing. The mean belongs to the few, the typical value to the many. *The mean of a function is not the function of the mean* (lesson 10.12). Here the difference decides about ruin.

(e) The mean of ln x between 0.75 and 1.25 is −0.0053/0.5 = −0.0106. After 100 days: $$e^{-1.06}$$ = 0.35, so 350 are left. Half of the stake has a quarter of the damage, because the damage goes with the square of the swing. Stage 14 comes back to this.

**Check.** One fair pair: 1.5 · 0.5 = 0.75, and ln 0.75/2 = −0.144. The mean over all numbers must be milder, for most factors lie closer to 1 ✓.

**Answer:** (a) 1; the mean stays 1,000. (b) The mean of the logarithm, −0.0452. (c) About 11. (d) A few very large fortunes carry the mean. (e) About 350.

</details>

**24.** The area under $$e^{-x^2}$$ from 0 to 1 has no formula. Here is a daring idea. Near 0, $$e^u$$ is 1 + u + u²/2 + u³/6 + u⁴/24 + … (lesson 4.2). Put −x² for u, and add up *each term by itself*.

- (a) Write the first five terms of $$e^{-x^2}$$ and integrate them from 0 to 1. The true value is 0.746824.
- (b) Take the terms one by one. On which side of the true value is each total?
- (c) Do the same from 0 to 2. The true value is 0.882081. What do you see?
- (d) Nobody has proved that this is allowed. What would have to be shown?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** There is no method in this stage for it. But powers are the easiest thing to integrate, and the exponential is almost a sum of powers. So change the function instead of the method.

(a) 1 − x² + x⁴/2 − x⁶/6 + x⁸/24. The integrals are 1, ⅓, 1/10, 1/42 and 1/216, with changing signs:

$$1 - \tfrac13 + \tfrac1{10} - \tfrac1{42} + \tfrac1{216} = 0.74749$$

Five fractions, and only 0.0007 too much.

(b) The totals are 1, 0.66667, 0.76667, 0.74286 and 0.74749. Too much, too little, too much, too little, too much. The true value lies between any two neighbours. If that is no accident, two neighbours tell you how good each of them is, *without* the true value. Stage 11 proves that it is none.

(c) Now the terms are 2, −2.667, 3.2, −3.048, 2.370, −1.552, 0.875, … First they grow. After the fifth the total is 1.856, after the sixth 0.305. It looks hopeless. But the bottoms contain factorials, and in the end these win against any power. With the twelfth term the total is 0.880, and with the sixteenth it is 0.8821.

(d) Three things. That the endless sum has a value at all. That its value is the function, for each x and not only near 0. And that one may integrate term by term, although there are endlessly many of them. An endless sum is a limit, and two limits may not always be exchanged.

This is the subject of the next stage. With it, integrals without a formula become as easy as fractions.

**Check.** The sixth term for (a) is −1/1,320 = −0.00076. The total is then 0.74673, too little by 0.0001 ✓.

**Answer:** (a) 0.74749. (b) In turn above and below. (c) At first the totals jump wildly, then they settle at the same value. (d) That the sum has a value, that it is the function, and that it may be integrated term by term.

</details>

## After the twenty-four

Look at what went wrong for you, and sort it.

- **You did not see that something had to be added up.** Go back to Problems 1, 3, 8, 16 and 19, and write down only the small piece: what is it, and what is it multiplied by? Do not calculate.
- **You saw the integral and took the wrong method.** Do Problem 2 again tomorrow, and only name the method. Then do the same with the integrals of Problems 5, 9, 15 and 22.
- **You calculated for half a page and it was 0, or π.** Before every integral ask three things: is it symmetric, is there a pole on the way, can I divide? (Problems 6, 11 and 13.)
- **The number was wild.** Make a rectangle first: the length of the stretch times a height that looks like the middle. It takes ten seconds and catches most mistakes.
- **You mixed up two means.** Say it aloud: a mean *over what*? (Problems 1, 6, 14, 18 and 23.)

One thing runs through all of it. An integral is a question about a whole, and it is answered by looking at a *small piece*. If you can say what one slice, one minute or one per cent contributes, the rest is technique. And if the technique fails, there are the strips, and soon there will be sums that never end.
