---
title: "Paper Lab 10: Sums and Integrals. Planck 1901 and Quicksort 1977"
description: "On one and a half pages Max Planck turned an endless integral into a sum, and out of two measurements came the constant h. In 1977 Robert Sedgewick worked out to the last digit how long a sorting program runs, and the heart of it is a sum that behaves like an integral. You rebuild both by hand: the counting, the area under Planck's curve, the missing factor 4, the two constants and their errors, then the recurrence, its collapse and the value of a good cut. On the way you find six slips in an English copy of Planck's paper, a wrong digit in Sedgewick's first figure, and a formula that promises a negative number of exchanges."
kind: practice
level: Intermediate
time: 9 h
math: true
prereqs:
  - /math/integral-calculus/mixed-practice/
next:
  - /math/series-and-approximation/infinite-series/
---

This lab reads two papers that seem to have nothing to do with each other. One is about the glow of hot bodies. The other is about putting a file in order.

They have the same difficulty in the middle. Planck needs the whole energy of the glow, and that is an integral that no table in this stage contains. He turns it into a *sum*. Sedgewick needs the average number of comparisons, and that is a sum over sums over sums. It collapses as an *integral* does. Lesson 10.13 said that sums and integrals are two forms of one thing. Here you see two people change from one form into the other because the work demands it.

There is a second theme. Both papers are full of numbers that were worked out by hand and set in lead. So you can recompute them. You will find that Planck's own pages are clean and that a popular copy of them is not, and that a careful paper of 1977 has a wrong digit in its first figure and a formula that fails in the smallest case. None of it is hard to find. One only has to check.

Nearly every tool is from this stage: the fundamental theorem from [lesson 10.3](/math/integral-calculus/the-fundamental-theorem-of-calculus/), substitution from [lesson 10.5](/math/integral-calculus/substitution/), parts from [lesson 10.6](/math/integral-calculus/integration-by-parts/), endless areas from [lesson 10.10](/math/integral-calculus/improper-integrals/), means from [lesson 10.12](/math/integral-calculus/averages-and-accumulated-quantities/), sums against areas from [lesson 10.13](/math/integral-calculus/sums-and-integrals/) and the gamma function from [lesson 10.14](/math/integral-calculus/functions-defined-by-integrals/).

Planck's paper is Parts 1 to 6 and makes two sittings, with a good place to stop after Part 3. Sedgewick's is Parts 7 to 11 and makes two more, with a stop after Part 9.

## The papers

- Max Planck, "Ueber das Gesetz der Energieverteilung im Normalspectrum", Annalen der Physik, fourth series, volume 4, 1901, pages 553 to 563. In English: "On the law of the distribution of energy in the normal spectrum".
- Robert Sedgewick, "The Analysis of Quicksort Programs", Acta Informatica, volume 7, 1977, pages 327 to 355.

Planck wrote in German. His sentences are translated for this page from the print of 1901. A sentence in quotation marks, or a quoted block, is the author's own: word for word for the second paper, and in this translation for the first. Everything else is this page's wording, and the figures are drawn for this page. In Part 6 you also meet an English translation that circulates on the web. There the quotations are from that translation, slips included.

Quicksort was invented by C. A. R. Hoare, who described it in 1961 and 1962. Sedgewick calls Hoare's paper the one that "anyone interested in Quicksort should certainly read". This lab uses the later paper, because it carries the counting through to the end.

You have met a line of Planck's paper before, in the lesson on [powers and roots](/math/algebra-refresher/powers-roots-scientific-notation/), and the peak of his curve in [lesson 9.6](/math/differential-calculus/exponentials-and-logarithms/). His page needs a small dictionary.

- $$\vartheta$$ is the temperature, counted from absolute zero. **log** is the natural logarithm.
- $$\nu$$ is the frequency of the light, c its speed.
- A **resonator** is a tiny thing that can swing at one frequency only, and takes energy from the glow and gives it back. **U** is its mean energy, **S** its entropy, a measure of disorder.
- An **erg** is a ten-millionth of a joule. He measures in centimetres, grams and seconds.
- A **decimal comma** stands where English has a point.

Sedgewick needs three signs.

- **N** is the number of things to be sorted. $$H_N$$ is the harmonic number 1 + ½ + ⅓ + … + 1/N.
- $$F_N$$ is the average of some quantity over the whole run, and $$f_N$$ is its average in the first round alone.
- $$\nabla$$ is a backward step: $$\nabla a_k = a_k - a_{k-1}$$. It is the derivative of a list.

## The question

A piece of iron glows red, then orange, then white. How much energy is in the glow at each frequency? By 1900 this had been measured with great care in Berlin, and no theory fitted all of it. Planck had found a formula that did. Now he needed a reason for it, and he found one by *counting*. The reason brought two new constants with it, and he wanted their values. For that he needed the whole energy of the glow, over all frequencies.

The second question is just as practical. Quicksort is fast. How fast? The paper puts it like this:

> A purpose of this paper is to demonstrate that a program of practical utility and importance can be fully analyzed mathematically.

## Part 1: Counting, and a daring approximation

Planck has N resonators, and together they have a certain energy. How many ways are there to share it out? With a continuous quantity the question has no answer, because there would be endlessly many ways. So he makes a step that he calls necessary: to take the energy

> not as a steady quantity that can be divided without limit, but as a discrete one, put together from a whole number of finite equal parts.

He calls such a part an energy element, ε. There are P of them. One way to share them out he calls a complexion, and he shows one:

| Resonator | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| Elements | 7 | 38 | 11 | 0 | 9 |

| Resonator | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- |
| Elements | 2 | 20 | 4 | 4 | 5 |

"Here N = 10, P = 100 is assumed." The number of all complexions is

$$\mathfrak{R} = \frac{(N + P - 1)!}{(N - 1)!\,P!}$$

**1.** Test this before you go on.

- (a) Is his example a complexion for N = 10 and P = 100?
- (b) Write down all complexions for N = 2 and P = 3, and compare with the formula. Which picture from lesson 5.7 is behind it?
- (c) Find ℜ and ln ℜ for his example. (Cancel 100! first. Nine numbers are left on the top.)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 7 + 38 + 11 + 0 + 9 + 2 + 20 + 4 + 4 + 5 = 100, in ten places. Yes.

(b) 0 + 3, 1 + 2, 2 + 1 and 3 + 0. Four of them, and 4!/(1! · 3!) = 4. He says himself that two complexions are different "if the corresponding number pictures contain the same numbers, but in a different order".

It is the picture of stars and bars. The P elements are stars in a row, and N − 1 bars cut the row into N parts. Of the N + P − 1 places, choose P for the stars.

(c) 109!/100! is the product 101 · 102 · … · 109, and it is divided by 9! = 362,880:

$$\mathfrak{R} = 4.263 \cdot 10^{12}$$

and ln ℜ = 29.08.

**Check.** For N = 3 and P = 2 the formula gives 4!/(2! · 2!) = 6. By hand: 2 can sit in one of 3 places, or two ones in 3 pairs of places. 3 + 3 = 6 ✓.

**Answer:** (a) Yes. (b) Four; stars and bars. (c) 4.263 · 10¹² and 29.08.

</details>

Now comes a line at which every student of lesson 10.13 must stop:

> Now by Stirling's theorem, in first approximation, $$N! = N^N$$

"consequently in corresponding approximation"

$$\mathfrak{R} = \frac{(N + P)^{N + P}}{N^N \cdot P^P}$$

Stirling's theorem says that ln N! is N ln N − N + ½ ln N + 0.919. Planck keeps only the first piece. Is that allowed?

**2.** Find out what the daring line costs.

- (a) Compare 10! with $$10^{10}$$, and ln 100! = 363.7 with 100 ln 100. How good is the approximation?
- (b) Look only at the factors $$e^{-N}$$ that he left out. What becomes of them in the *fraction* ℜ?
- (c) Find ln of his approximate ℜ for N = 10 and P = 100, and compare with Problem 1.
- (d) Let the system grow, always with ten elements for each resonator. The table shows ln ℜ divided by N.

| N | True | Planck's |
| --- | --- | --- |
| 10 | 2.9081 | 3.3510 |
| 100 | 3.2953 | 3.3510 |
| 1,000 | 3.3443 | 3.3510 |
| 10,000 | 3.3502 | 3.3510 |

Explain why Planck's column does not change, and the way in which the gap closes.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 10! is 3,628,800, and $$10^{10}$$ is 2,756 times as much. For 100 the logarithms are 363.7 and 460.5. As a statement about N! the line is dreadful.

(b) On the top stands $$e^{-(N + P)}$$, on the bottom $$e^{-N} \cdot e^{-P}$$. They are equal, and they cancel exactly. That is why he may leave them out *here*. The number of things on the top is the sum of the numbers on the bottom. In another formula the same line would be a disaster.

(c) 110 ln 110 − 10 ln 10 − 100 ln 100 = 517.053 − 23.026 − 460.517 = 33.51. The true value is 29.08. That is 15 per cent too much.

(d) His value for one resonator is always the same, because it depends only on the quotient P/N. Problem 3 shows that. He has left out two things. One is the piece ½ ln N + 0.919 of each factorial. The other is the −1 in two of them: (N + P − 1)! is (N + P)! divided by N + P, and (N − 1)! is N! divided by N. That is a further factor (N + P)/N. All of it together is

$$\tfrac12\ln\frac{2\pi P\,(N + P)}{N}$$

For his example that is 4.42. If N grows a thousandfold, this grows by ½ ln 1,000 = 3.45, while the main part grows a thousandfold. Divided by N it is gone. A real piece of matter has so many resonators that nobody could ever measure the difference.

**Check.** For N = 10 the gap for one resonator is 3.3510 − 2.9081 = 0.4429, and 4.42/10 = 0.442 ✓.

**Answer:** (a) As a value for N! it is useless. (b) They cancel. (c) 33.51 instead of 29.08. (d) The gap in the whole grows like ½ ln N, so for one resonator it goes to 0.

</details>

Remember the pattern. An approximation is not good or bad by itself. It is good or bad *for a purpose*. Here the purpose is a logarithm for each resonator in a very large crowd.

## Part 2: From the count to the energy, and back

Planck's hypothesis is that "any one definite complexion is just as probable as any other definite complexion". Whether that is true in nature, he adds, "can in the last resort be tested only by experience". Then the entropy of the whole system is k log ℜ, with a constant k, and that of one resonator is

$$\begin{aligned} S = k\Bigl\{ & \left(1 + \frac U\varepsilon\right)\log\left(1 + \frac U\varepsilon\right) \\[4pt] & - \frac U\varepsilon\log\frac U\varepsilon\Bigr\} \end{aligned}$$

He knows one more thing, from the theory of heat. The temperature is hidden in the slope:

$$\frac1\vartheta = \frac{dS}{dU}$$

**3.** Go from the count to the famous formula.

- (a) Put P = N · U/ε into ln ℜ = (N + P) ln(N + P) − N ln N − P ln P, and show that it is N times a function of x = U/ε alone.
- (b) Differentiate S and solve for U.
- (c) Now walk back. If somebody gives you only 1/ϑ as a function of U, then S is the area under it. Find the integral of ln(1 + 1/w) from 0 to x by parts, and look carefully at the lower end.
- (d) What does U become when kϑ is much larger than ε, and what when it is much smaller?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) N + P = N(1 + x) and P = Nx. Every logarithm splits off a ln N:

$$\begin{aligned} \ln\mathfrak{R} &= N(1 + x)\bigl(\ln N + \ln(1 + x)\bigr) \\[4pt] &\quad - N\ln N - Nx\,(\ln N + \ln x) \end{aligned}$$

The pieces with ln N are N(1 + x) − N − Nx = 0 times ln N. What is left is N{(1 + x) ln(1 + x) − x ln x}. For x = 10 the bracket is 3.3510, Planck's column in Problem 2.

(b) The derivative of (1 + x) ln(1 + x) is ln(1 + x) + 1, that of x ln x is ln x + 1. The ones cancel, and by the chain rule there is a factor 1/ε:

$$\frac1\vartheta = \frac k\varepsilon\ln\left(1 + \frac\varepsilon U\right)$$

So ε/(kϑ) is the logarithm, and 1 + ε/U = $$e^{\varepsilon/k\vartheta}$$. That gives

$$U = \frac{\varepsilon}{e^{\varepsilon/k\vartheta} - 1}$$

(c) Take 1 as the factor to be integrated. The derivative of ln(1 + 1/w) is −1/(w(w + 1)):

$$\begin{aligned} & \int_0^x \ln\left(1 + \tfrac1w\right)dw \\[4pt] &\quad = \Bigl[w\ln\left(1 + \tfrac1w\right)\Bigr]_0^x + \int_0^x\frac{dw}{w + 1} \end{aligned}$$

At the lower end the logarithm is infinite, but w · ln(1/w) goes to 0. So the result is x ln(1 + 1/x) + ln(1 + x), and that is (1 + x) ln(1 + x) − x ln x. The entropy is back. It is an improper integral of the harmless kind.

(d) Write y = ε/(kϑ). For small y the bottom is $$e^y - 1 \approx y$$, and U ≈ ε/y = kϑ. The size of the elements has dropped out, and that is the energy which the older theory gives to every resonator. For large y the 1 does not count, and U ≈ ε $$e^{-\varepsilon/k\vartheta}$$, next to nothing. A resonator whose smallest coin is much larger than kϑ hardly ever gets one.

**Check.** At x = 10 the slope ln 1.1 = 0.0953. Between x = 9.9 and x = 10.1 the bracket grows from 3.34142 to 3.36048. That is 0.01906 over a step of 0.2, so 0.0953 ✓.

**Answer:** (a) N{(1 + x) ln(1 + x) − x ln x}. (b) U = ε/($$e^{\varepsilon/k\vartheta}$$ − 1). (c) The same function; the bracket is 0 at the lower end. (d) kϑ, and nearly 0.

</details>

One step is missing. How large is ε? A law of Wien demands that S depends on U/ν alone. In the formula it depends on U/ε. So ε must be proportional to the frequency, and Planck writes ε = h · ν. "Here h and k are universal constants." One more factor is needed. If a resonator holds the energy U on average, then the glow around it has 8πν²/c³ times U in each cubic centimetre, for each unit of frequency. Planck had found this earlier, from the theory of light, and we take it from him. With both, the energy of the glow in one cubic centimetre is, for each unit of frequency,

$$u = \frac{8\pi h\nu^3}{c^3}\cdot\frac{1}{e^{h\nu/k\vartheta} - 1}$$

**4.** A question about reading. On the way to Wien's law Planck has the line

$$\frac{dS}{dU} = \frac1\nu f\left(\frac U\nu\right)$$

then the words "and integrated", and then

$$S = f\left(\frac U\nu\right)$$

- (a) That would mean that f is its own antiderivative, up to a factor. Is that what he means?
- (b) Carry out the integration with a substitution. Where does the factor 1/ν go?
- (c) On pages 560 and 561 the letter f stands in six formulas, one after the other. How many different functions are they?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) No. For him f means "some function of one variable, never mind which". In the second line it is another function than in the first. And he says so, one page earlier: "if f each time, also in what follows, denotes a new function of a single argument".

(b) With w = U/ν we have dw = dU/ν. The factor 1/ν is exactly what the new ruler needs, and

$$S = \int f\left(\frac U\nu\right)\frac{dU}{\nu} = \int f(w)\,dw$$

That is a function of w = U/ν alone, an antiderivative of the first f. Call it G, and the line is S = G(U/ν).

(c) Six. "Each time" it is a new one.

**Check.** Take f(w) = 1/w. Then dS/dU = 1/U, and S = ln U. As a function of w that is ln w + ln ν, so G = ln w up to a constant, and not 1/w ✓. (The constant ln ν belongs to the constant of integration.)

**Answer:** (a) No, f stands for "some function", each time a new one. (b) Into the new ruler, dw = dU/ν. (c) Six.

</details>

In the English version on the web this half sentence is shortened to "if f represents a new function of a single argument". The words "each time, also in what follows" are gone, and with them the only warning. So use this when you read: in a paper a letter is not always a name. Sometimes it is only a sign for "it depends on this and on nothing else".

## Part 3: The whole area

Now § 11. To find h and k, Planck needs the energy of the whole glow, over all frequencies. He sets the temperature to 1 for simplicity, and he must find

$$\frac{8\pi h}{c^3}\int_0^\infty\frac{\nu^3\,d\nu}{e^{h\nu/k} - 1}$$

**5.** Before you calculate, look.

- (a) Keep the temperature ϑ. Substitute x = hν/(kϑ), and show that the total is a number times $$\vartheta^4$$. (This is the law of Stefan and Boltzmann. The whole law is in the change of the ruler.)
- (b) Does the integral of x³/($$e^x$$ − 1) from 0 to infinity have a value? Look at both ends.
- (c) The older theory gives every resonator the energy kϑ. What would the total energy of the glow be then?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) ν = (kϑ/h) x and dν = (kϑ/h) dx. There are four factors kϑ/h, three from ν³ and one from dν:

$$\frac{8\pi h}{c^3}\left(\frac{k\vartheta}{h}\right)^4\int_0^\infty\frac{x^3\,dx}{e^x - 1}$$

The integral is a number without any physics in it. Twice as hot means sixteen times as much energy.

(b) Near 0 the bottom is about x, so the function is about x² and harmless. Far out it is about x³ $$e^{-x}$$, and the exponential wins. It has a value.

(c) Then the function would be proportional to ν² · kϑ. The integral of ν² to infinity has no value. Every warm body would hold an endless amount of energy, most of it at the highest frequencies. An improper integral without a value is the sign that something in the *theory* is wrong, not only in the calculation.

**Check.** The physics in (a): h · (k/h)⁴/c³ = k⁴/(h³c³), and that is the combination that Planck gets ✓.

**Answer:** (a) The four factors give $$\vartheta^4$$. (b) Yes. (c) Infinite.

</details>

The function x³/($$e^x$$ − 1) has no antiderivative that this stage could write down. Planck needs one line for the way around it:

$$\int_0^\infty \nu^3\left(e^{-\frac{h\nu}{k}} + e^{-\frac{2h\nu}{k}} + \dots\right)d\nu$$

"and by integration term by term", as he writes,

$$\frac{8\pi h}{c^3}\cdot 6\left(\frac kh\right)^4\left(1 + \frac1{2^4} + \frac1{3^4} + \dots\right)$$

{% include figure.html name="lab10-layers" caption="Planck's curve as a sum of layers. The first layer, x³ times e to the minus x, already has 92 per cent of the area. Each further layer is flatter and lies further to the left." %}

**6.** Do his line slowly.

- (a) Where does the sum of exponentials come from? For which x is it true?
- (b) Show that the integral of x³ $$e^{-nx}$$ from 0 to infinity is 6/n⁴.
- (c) "Term by term" exchanges an endless sum with an integral, and in Problem 24 of the mixed practice you were warned. Stop after n layers. What is left over is $$e^{-nx}$$/($$e^x$$ − 1), times x³. Show that its area is less than 2/n³. What does that prove?
- (d) How much of the energy is lost if one takes only the first layer? (That is Wien's older law.)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Take $$e^x$$ out of the bottom:

$$\frac{1}{e^x - 1} = \frac{e^{-x}}{1 - e^{-x}}$$

That is the sum of a geometric series with the first term $$e^{-x}$$ and the factor $$e^{-x}$$ (lesson 5.4). It needs a factor below 1, so x > 0. At x = 0 itself every term is 1, and the sum is infinite.

(b) With t = nx the integral is 1/n⁴ times the integral of t³ $$e^{-t}$$, and that is Γ(4) = 3! = 6 (lesson 10.14). Or by parts, three times: each round takes a factor 3, 2, 1 down and one n into the bottom.

(c) $$e^x$$ − 1 is larger than x, for all x > 0. So the rest is less than x³ $$e^{-nx}$$/x = x² $$e^{-nx}$$. Its area is Γ(3)/n³ = 2/n³. That goes to 0. So the sum of the first n areas comes as close to the true area as you like. The exchange is *proved*, in this case, with one inequality. Planck does not mention it.

(d) The first layer has the area 6, and all together have 6 · 1.0823. So 1 − 1/1.0823 = 7.6 per cent is missing.

**Check.** (c) for n = 1: the rest is 6 · 0.0823 = 0.494, and the bound says 2. It is a rough bound, but it does its work ✓.

**Answer:** (a) A geometric series, for x > 0. (b) 6/n⁴. (c) The rest is below 2/n³, so the exchange is allowed. (d) 7.6 per cent.

</details>

Then he prints the number without a word: "· 1,0823".

**7.** Four terms stand in his line: 1, 1/2⁴, 1/3⁴ and 1/4⁴.

- (a) How far do these four alone get you?
- (b) Lesson 10.13 has a way to add the endless tail with one area. Use it.
- (c) How many terms would you have to add for the same accuracy without the area?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 1 + 0.0625 + 0.012346 + 0.003906 = 1.078752.

(b) The bar at k stands in the middle of the strip from k − ½ to k + ½. So all bars from 5 on are nearly the area under 1/x⁴ from 4.5:

$$\int_{4.5}^\infty\frac{dx}{x^4} = \frac{1}{3 \cdot 4.5^3} = 0.003658$$

Together 1.082410. Planck has 1.0823, and the true value is 1.082323.

(c) The tail after n terms is about 1/(3n³). It is below 0.0001 when n³ is more than 3,333, so with 15 terms.

**Check.** The curve 1/x⁴ is bent upwards. So a bar in the middle is a little less than the area of its strip, and the result must be a little too large. It is ✓.

**Answer:** (a) 1.0788. (b) 1.0824. (c) About 15.

</details>

There is a formula for this sum: π⁴/90. Leonhard Euler found it, and its little brother, the sum of the 1/k², is the subject of the next paper lab. With it the area under Planck's curve is π⁴/15 = 6.494.

## Part 4: The missing factor 4

The other half of the equation is a measurement. Ferdinand Kurlbaum had measured how much energy a black body sends into the air. From one square centimetre a body at 100 degrees sends 0.0731 watts more than one at 0 degrees:

$$S_{100} - S_0 = 7.31 \cdot 10^5\ \frac{\text{erg}}{\text{cm}^2\,\text{s}}$$

But the formula of Part 3 gives the energy *in* a cubic centimetre, and not the energy that *leaves* a square centimetre in a second. Planck changes from one to the other in half a line. "From this follows the density of the total radiation energy in the air at the absolute temperature 1":

$$\frac{4 \cdot 7.31 \cdot 10^5}{3 \cdot 10^{10}\,(373^4 - 273^4)} = 7.061 \cdot 10^{-15}$$

Where does the 4 come from? He does not say. You can find it with an integral.

{% include figure.html name="lab10-quarter" caption="Light that crosses a square centimetre. A ray along the upright line carries its energy straight through. A ray at the angle φ crosses at a slant, and per second it brings only the share cos φ. All directions together form half of a ball, cut into rings." %}

**8.** In a hollow full of light, with the energy w in each cubic centimetre, the light runs in all directions alike, always with the speed c. Look at a flat hole of one square centimetre in the wall.

- (a) Suppose all the light ran straight towards the hole. How much energy would pass in a second?
- (b) Now light runs in all directions. Which share runs towards the wall at all?
- (c) A ray that comes at the angle φ to the upright brings only cos φ times as much through the hole. (Think of the slanted column of light that fits through it.) Find the mean of cos φ over all directions of the half ball. A ring of the ball between φ and φ + dφ has the area 2π sin φ dφ, if the radius is 1.
- (d) Put it together, and explain the 4.
- (e) Recompute 7.061 · 10⁻¹⁵. Why does he measure a *difference* of two bodies, and why do fourth powers stand in the bottom?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) In one second the light goes c centimetres. All that is in a column of the length c passes: c · w.

(b) Half of it.

(c) A mean over directions, so the weight is the area of the ring. The whole half ball has the area 2π:

$$\begin{aligned} & \frac{1}{2\pi}\int_0^{\pi/2}\cos\varphi\cdot 2\pi\sin\varphi\,d\varphi \\[4pt] &\quad = \Bigl[\tfrac12\sin^2\varphi\Bigr]_0^{\pi/2} = \tfrac12 \end{aligned}$$

(d) c · w · ½ · ½ = cw/4. A quarter, because half of the light goes the wrong way, and the other half comes at a slant and loses half again. So w = 4S/c, and there stands his 4.

(e) $$373^4 = 1.93569 \cdot 10^{10}$$ and $$273^4 = 0.55546 \cdot 10^{10}$$. The difference is 1.38023 · 10¹⁰, and

$$\frac{2.924 \cdot 10^6}{3 \cdot 10^{10} \cdot 1.38023 \cdot 10^{10}} = 7.062 \cdot 10^{-15}$$

He prints 7.061. The instrument is itself at some temperature and sends out energy too. A difference between two bodies does not contain it. And by Problem 5 each of the two energies is a constant times the fourth power of the temperature. The constant times the difference of the powers is what was measured.

**Check.** The mean of cos φ over the *angle* would be 2/π = 0.64. Over the area it is only 0.5, for the rings near the edge are larger and have the smaller cosines ✓.

**Answer:** (a) cw. (b) Half. (c) ½. (d) ½ · ½ = ¼. (e) 7.062 · 10⁻¹⁵; it removes the instrument, and by the law of the fourth power.

</details>

The question "over what?" from lesson 10.12 decides here. With an average over the angle the constant h would have come out more than a fifth too small.

## Part 5: Two measurements, two constants

The two halves are set equal:

$$\frac{48\pi k^4}{c^3h^3}\cdot 1.0823 = 7.061 \cdot 10^{-15}$$

That is one equation for two unknowns. The second comes from the peak of the curve. Otto Lummer and Ernst Pringsheim had found that the wavelength of the maximum times the temperature is always 0.294 centimetre-degrees. In [lesson 9.6](/math/differential-calculus/exponentials-and-logarithms/) you have shown that at the peak ch/(kλϑ) is the solution of x = 5(1 − $$e^{-x}$$), and that is 4.9651.

**9.** Be Planck for ten minutes, with a pocket calculator.

- (a) Find k⁴/h³ from the first equation, with c = 3 · 10¹⁰.
- (b) Find h/k from the second.
- (c) Solve for k and for h.
- (d) The gas constant for one mole is 8.31 · 10⁷ erg per degree, and it is k times the number of molecules in a mole. How many are there?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Multiply by c³ = 2.7 · 10³¹ and divide by 48π · 1.0823 = 163.21:

$$\begin{aligned} \frac{k^4}{h^3} &= \frac{7.061 \cdot 10^{-15} \cdot 2.7 \cdot 10^{31}}{163.21} \\[4pt] &= 1.168 \cdot 10^{15} \end{aligned}$$

He prints 1.1682 · 10¹⁵.

(b) 4.9651 = ch/(k · 0.294), so

$$\frac hk = \frac{4.9651 \cdot 0.294}{3 \cdot 10^{10}} = 4.866 \cdot 10^{-11}$$

(c) Write A for the first and q for the second. Then h = qk, so A = k⁴/(q³k³) = k/q³. That gives k = Aq³ and h = Aq⁴:

$$\begin{aligned} k &= 1.1682 \cdot 10^{15} \cdot (4.866 \cdot 10^{-11})^3 \\[4pt] &= 1.346 \cdot 10^{-16} \end{aligned}$$

and h = 1.346 · 10⁻¹⁶ · 4.866 · 10⁻¹¹ = 6.55 · 10⁻²⁷. These are his (15) and (16), to the last digit.

(d) 8.31 · 10⁷ / 1.346 · 10⁻¹⁶ = 6.17 · 10²³. Today it is 6.022 · 10²³. From the glow of an oven one can *count molecules*.

**Check.** The units of A: erg⁴ per degree⁴ over erg³ s³ is erg/(degree⁴ s³). Those of q³ are degree³ s³. The product is erg per degree, as it must be for k ✓.

**Answer:** (a) 1.168 · 10¹⁵. (b) 4.866 · 10⁻¹¹. (c) k = 1.346 · 10⁻¹⁶ erg per degree, h = 6.55 · 10⁻²⁷ erg seconds. (d) 6.17 · 10²³.

</details>

Today h is 6.626 · 10⁻²⁷ and k is 1.381 · 10⁻¹⁶ in these units. He was 1.1 per cent too low with the first and 2.5 per cent with the second. How good were the measurements from which he got them?

**10.** With the constants of today the first measurement should have been 0.07826 watts instead of 0.0731, and the second 0.28978 instead of 0.294.

- (a) How large are the two relative errors?
- (b) k = Aq³ and h = Aq⁴, where A is proportional to Kurlbaum's number and q to that of Lummer and Pringsheim. Use the rule for small relative errors from lesson 9.9 to predict the errors of k and h.
- (c) Which of the two measurements ought to have been better, if you want to know h? And was Planck careful or lucky?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 0.0731/0.07826 = 0.934, so −6.6 per cent. 0.294/0.28978 = 1.0146, so +1.46 per cent.

(b) Exponents become factors:

- k: −6.6 + 3 · 1.46 = −2.2 per cent
- h: −6.6 + 4 · 1.46 = −0.8 per cent

The true values are −2.5 and −1.1. The rule is made for small errors, and 6.6 per cent is not quite small.

(c) An error in q counts four times, one in A only once. So the peak is the critical measurement. It was the better one of the two, and that was good.

And he was lucky. The two errors have opposite signs and nearly cancel in h. His h is better than either of the measurements behind it. With an error of −1.46 per cent in the second one instead of +1.46 it would have been wrong by 12 per cent.

**Check.** Exactly: 0.934 · 1.0146⁴ = 0.934 · 1.0597 = 0.990. That is −1.0, and the rest comes from c = 3 · 10¹⁰ and the rounding ✓.

**Answer:** (a) −6.6 and +1.5 per cent. (b) About −2.2 and −0.8 per cent. (c) The peak, because of the fourth power; careful, and lucky.

</details>

A good result does not prove that everything behind it was good. When you read that a computed constant agrees with the accepted value to 1 per cent, ask how large the errors of the inputs were, and with which exponents they come in.

## Part 6: A copy with six slips

If you look for Planck's paper in English, you quickly find one translation in several copies. Two of them were read for this page. Here are lines from § 11 and § 12, as they stand there.

- **A.** The integration term by term gives "1 + 1/24 + 1/34 + 1/44 + …", and then the number 1.0823. (First copy.)
- **B.** "If we set this equal to 7.061 · $$10^{15}$$, then, since c = 3 · $$10^{10}$$ cm/sec, we obtain: k⁴/h³ = 1.1682 · $$10^{15}$$." (First copy.)
- **C.** "Thus, in absolute measure: $$\lambda_m$$ = 0.294 cm · deg". (Both.)
- **D.** "… when one sets the derivative of E with respect to θ equal to zero, thereby finding λ = $$\lambda_m$$". (Both. E is the energy for each unit of wavelength, θ the temperature.)
- **E.** "h/k = 4.9561 · 0.294/(3 · $$10^{10}$$) = 4.866 · $$10^{-11}$$". (Both. In the first copy the last exponent is 11.)

**11.** Do not look at the original. Find what is wrong in each line, and say with which *test* you found it. In E there are two slips in the first copy.

<details class="check" markdown="1">
<summary>Solution</summary>

**A.** Add up. 1 + 0.0417 + 0.0294 + 0.0227 is already 1.094, more than 1.0823, and it goes on. The exponents have slipped down to the line: 1/2⁴, 1/3⁴, 1/4⁴. *Test: does the printed sum give the printed number?*

**B.** The minus sign is missing: $$10^{-15}$$. *Test: the size.* A cubic centimetre at one degree above absolute zero cannot hold 7 · 10¹⁵ ergs. That would be the energy of 170 kilograms of TNT. Or by calculation: with $$10^{15}$$ the right side comes out as 10⁴⁵.

**C.** The temperature is missing: $$\lambda_m\theta$$ = 0.294 cm · deg. *Test: the units.* A wavelength is not measured in centimetre-degrees.

**D.** It must be the derivative with respect to λ. *Test: imagine it.* A hotter body gives more light at every wavelength. So E grows with θ without end, and that derivative is never 0. A peak in λ is found by moving λ.

**E.** 4.9561 · 0.294/(3 · 10¹⁰) = 4.857 · 10⁻¹¹, and not 4.866. Two digits have changed places: 4.9651. *Test: recalculate.* And in the first copy the minus sign is lost once more: h is much smaller than k, so h/k cannot be 4.866 · $$10^{11}$$.

**Check.** The German print of 1901 has none of these slips. It says "wenn man den Differentialquotienten von E nach λ gleich Null setzt" and 4,9651 both times ✓.

**Answer:** A: 1/2⁴ and so on. B: $$10^{-15}$$. C: $$\lambda_m\theta$$. D: with respect to λ. E: 4.9651, and $$10^{-11}$$.

</details>

Five tests, and none of them needs the original: add up, look at the size, look at the units, imagine it, recalculate. Do this with the formulas of any paper before you build on them. A copy that many people have read can stay wrong for years, because each of them believes that somebody else has checked it.

## Part 7: A round of Quicksort

Now the second paper. You have cards with numbers in a row, and you want them in order. Quicksort works like this. Take the first card, v. Go from the left until you meet a card that is *not smaller* than v. Go from the right until you meet one that is *not larger*. Exchange the two. Go on in the same way, until the two fingers have passed each other. Then exchange v with the card under the right finger. Now everything to the left of v is at most v, everything to the right is at least v, and v has its final place. Do the same with the left part and with the right part.

In the program of the paper a part is left alone if it has M cards or fewer. At the very end one simple run puts these small parts in order: it takes card after card and pushes it to the left until it fits.

The paper shows it on "the first 16 digits of π", with M = 5. This is the top of its Figure 1:

```text
3 1 4 1 5 9 2 6 5 3 5 8 9 7 4 3
2 1 3 1 3 3 9 6 5 5 5 8 9 7 9 4
            7 6 5 5 5 8 4 9 9 9
            4 6 5 5 5 7 8
```

Each line below the first is the result of one round.

**12.** Read it like an inspector.

- (a) A program that only exchanges cannot change *which* cards are there. Count the fours and the nines in the first line and in the second. What follows?
- (b) Find the wrong digit.
- (c) Do the first round by hand, with the right digits. How many exchanges are there before the last one with v? How many times is a card compared with v?
- (d) After the first round there are two parts, with 5 and 10 cards. Why does the figure show no further round for the left one?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The first line has two fours and two nines. The second has one four and three nines. So the lines cannot both be right.

(b) π = 3.141592653589793… The fifteenth digit is a 9, and the figure has a 4. The first line is wrong. All the other lines fit to the right digits.

(c) v = 3. The left finger starts at the second card, the right finger at the last.

{% include figure.html name="lab10-round" caption="The first round on the sixteen digits. Three pairs change places. Then the fingers have passed each other, and the 3 from the front goes to the place of the right finger." %}

- The left finger passes 1 and stops at 4. The right finger stops at once, at the last 3, because 3 is not larger than 3. Exchange.
- The left finger passes 1 and stops at 5. The right finger passes 9, 7, 9, 8 and 5 and stops at 3. Exchange.
- The left finger stops at 9. The right finger passes 5 and 6 and stops at 2. Exchange.
- The left finger stops at the 9 that has just come. The right finger stops at the 2, one place further left. They have passed each other.

Then v changes places with the 2. The result is the second line of the figure. There were 3 exchanges. The left finger looked at 6 cards and the right one at 11, together 17, which is N + 1.

(d) It has 5 cards, and M = 5. It is left for the end.

**Check.** In the second line v now stands at the sixth place. Left of it: 2, 1, 3, 1, 3, none larger than 3. To the right: 9, 6, 5, 5, 5, 8, 9, 7, 9, 4, none smaller ✓.

**Answer:** (a) One of the two lines is wrong. (b) The fifteenth digit must be 9. (c) 3 exchanges, 17 comparisons. (d) It is not larger than M.

</details>

A thing that cannot change is the best test there is. You need not understand the program to use it.

## Part 8: A sum of sums collapses

How many comparisons does it take on average, if the cards are all different and well shuffled? The first round takes N + 1 comparisons, as you have seen. After it the first card is in place. It is the smallest, the second smallest, …, or the largest, each with the same chance 1/N. If it is the k-th, a part of k − 1 cards and one of N − k are left over. Each part is again well shuffled, because in the round its cards were compared only with v and never with each other. So the same averages hold for the parts, and

$$F_N = f_N + \frac1N\sum_{1 \le k \le N}(F_{k-1} + F_{N-k})$$

That is formula (1) of the paper. The comparisons, the exchanges and the rounds all obey it. Only the first piece $$f_N$$ is different for each. Take M = 0 here, so that every part is sorted by rounds, and $$F_0 = 0$$.

**13.** Solve it for the comparisons, $$f_N = N + 1$$, as the paper does.

- (a) Find $$F_1$$, $$F_2$$ and $$F_3$$ directly from the formula.
- (b) In the sum every F appears twice. Then multiply by N, and subtract the same line for N − 1. What is left of the long sum?
- (c) Divide by N(N + 1). Why does the paper write "This immediately telescopes"?
- (d) Show that $$F_N = 2(N + 1)(H_{N+1} - 1)$$. How many comparisons are that for N = 1,000? ($$H_{1{,}001} = 7.48647$$.)
- (e) In lesson 5.11 you found 10,986 for 1,000 numbers. Is one of the two wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$F_1 = 2 + 0 = 2$$. $$F_2 = 3 + \tfrac12(0 + 2 + 2 + 0) = 5$$. $$F_3 = 4 + \tfrac13 \cdot 2\,(0 + 2 + 5) = \tfrac{26}3$$.

(b) N $$F_N$$ = N(N + 1) + 2($$F_0$$ + … + $$F_{N-1}$$). The line for N − 1 has the same sum without its last piece. So after the subtraction only one F of the long sum is left:

$$N F_N - (N - 1)F_{N-1} = 2N + 2F_{N-1}$$

(c) Put the F's together: N $$F_N$$ = (N + 1) $$F_{N-1}$$ + 2N. Divide:

$$\frac{F_N}{N + 1} = \frac{F_{N-1}}{N} + \frac{2}{N + 1}$$

On both sides stands the *same* expression, once at N and once at N − 1. Its step is known. So if you add up all the steps, everything in the middle cancels. It is the fundamental theorem for lists: a value is the sum of its steps.

(d) The steps are 2/(k + 1) for k = 1 to N. Their sum is 2(½ + ⅓ + … + 1/(N + 1)) = 2($$H_{N+1}$$ − 1). For 1,000: 2 · 1,001 · 6.48647 = 12,986.

(e) Both are right. There a round had N − 1 comparisons, because each of the other cards was compared once. In this program the fingers pass each other, and two cards are compared twice. So each round has 2 more. With M = 0 every card has its own round, that is N rounds, and 12,986 − 2 · 1,000 = 10,986.

**Check.** The formula for N = 3: 2 · 4 · (25/12 − 1) = 26/3 ✓.

**Answer:** (a) 2, 5 and 26/3. (b) Only $$2F_{N-1}$$. (c) The same expression stands at N and at N − 1. (d) 12,986. (e) No; 2 comparisons more in each of 1,000 rounds.

</details>

For other quantities the piece $$f_k$$ is not so simple, and the collapsed sum looks bad. The paper says that evaluating it "could involve some tedious calculations", and helps itself with "summation by parts":

$$\begin{aligned} & \sum_{k=a}^{N}\left(\frac{f_{k-1}}{k} - \frac{f_{k-1}}{k + 1}\right) \\[4pt] &\quad = \sum_{k=a}^{N}\frac{\nabla f_k}{k + 1} + \frac{f_{a-1}}{a} - \frac{f_N}{N + 1} \end{aligned}$$

**14.** This is lesson 10.6 for lists.

- (a) Write out both sides for a = 2 and N = 3, and check them.
- (b) Prove it: in the first sum on the left, shift the number k by one.
- (c) Which piece plays the bracket? Which factor has been differentiated, and which was the derivative of something?
- (d) Why does it help? Think of $$f_k = k + 1$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Left: $$f_1(\tfrac12 - \tfrac13) + f_2(\tfrac13 - \tfrac14)$$. Right: $$\tfrac13(f_2 - f_1) + \tfrac14(f_3 - f_2) + \tfrac12f_1 - \tfrac14f_3$$. In both $$f_1$$ has the factor ½ − ⅓, $$f_2$$ has ⅓ − ¼, and $$f_3$$ has 0.

(b) With k in the place of k − 1, the first sum is the sum of $$f_k/(k + 1)$$ from a − 1 to N − 1. Compare it with the sum from a to N: it has the additional piece $$f_{a-1}/a$$ at the start, and lacks $$f_N/(N + 1)$$ at the end. The rest, $$f_k/(k + 1) - f_{k-1}/(k + 1)$$, is $$\nabla f_k/(k + 1)$$.

(c) The last two pieces are the bracket: $$f/(k + 1)$$ at the two ends. The factor f has been "differentiated" to ∇f. The other one, 1/k − 1/(k + 1), was the step of the list 1/(k + 1) (with a minus sign), as −1/x² is the derivative of 1/x.

(d) ∇f = 1 for this f. A sum with a growing factor has become the plain sum of 1/(k + 1), a harmonic number. As with parts, you give the slope to the factor that becomes simpler by it.

**Check.** With f = 1 for all k: the left side collapses to 1/a − 1/(N + 1), and on the right ∇f = 0 leaves exactly the bracket ✓.

**Answer:** (a) Equal. (b) Shift the number. (c) The last two pieces; f was differentiated, the factor 1/k − 1/(k + 1) was a step. (d) ∇f is simpler than f.

</details>

## Part 9: The sum and the area

The exact formula has a harmonic number in it. To *see* how it grows, one wants a logarithm. There are three ways to it, and each is worth having.

**15.** *With a bound.* Take the simpler count from lesson 5.11, with N − 1 comparisons in a round:

$$C_n = n - 1 + \frac2n\sum_{k=1}^{n-1}C_k$$

Claim: $$C_n \le 2n\ln n$$ for all n.

- (a) Suppose that the claim is true for all numbers below n. Put it into the sum. Which sum do you have to estimate?
- (b) The function 2x ln x rises. Show with bars that the sum is at most the integral of 2x ln x from 1 to n. Find it by parts.
- (c) Finish the proof.
- (d) For n = 1,000 the bound says 13,816, and the true value is 10,986. For which question is the bound good enough, and for which is it not?

{% include figure.html name="lab10-bars" caption="The bars of 2k ln k for k from 1 to 7, each standing to the right of its number. The curve 2x ln x rises, so every bar stays below it." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The sum of 2k ln k from k = 1 to n − 1.

(b) Put the bar with the height 2k ln k on the strip from k to k + 1. The curve starts at the top left corner of the bar and rises. So the bar lies below it, and all bars together below the area from 1 to n:

$$\begin{aligned} \int_1^n 2x\ln x\,dx &= \Bigl[x^2\ln x - \tfrac12x^2\Bigr]_1^n \\[4pt] &= n^2\ln n - \tfrac12n^2 + \tfrac12 \end{aligned}$$

(c) Put it in:

$$C_n \le n - 1 + \tfrac2n\left(n^2\ln n - \tfrac12n^2 + \tfrac12\right)$$

That is n − 1 + 2n ln n − n + 1/n = 2n ln n − 1 + 1/n, and because 1/n is at most 1 it is at most 2n ln n. The piece −½n² of the area pays exactly for the n − 1 comparisons of the round. The claim holds for n = 1, where both sides are 0, so it holds for all n (lesson 5.5).

(d) It proves that the average cost grows no faster than n ln n, and not like n². That is what decides whether you can sort a million cards at all. But it is 26 per cent too high. If you compare two good programs, you need the exact formula.

**Check.** n = 2: $$C_2 = 1$$, and 4 ln 2 = 2.77 ✓.

**Answer:** (a) The sum of 2k ln k. (b) n² ln n − ½n² + ½. (c) The bound becomes 2n ln n − 1 + 1/n. (d) For the kind of growth; not for a comparison of programs.

</details>

The proof has one weak side. You had to know the answer before you started. The second way finds it.

**16.** *With a smooth copy.* Replace the number n by a length x, and the sum by an integral:

$$F(x) = x + \frac2x\int_0^x F(t)\,dt$$

- (a) Multiply by x and differentiate. Which differential equation do you get?
- (b) Divide it by x² and find F.
- (c) Write next to each step the step of Problem 13 that does the same with lists.
- (d) Compare with the exact $$C_n = 2(n + 1)H_n - 4n$$ and $$H_n \approx \ln n + 0.5772$$. What does the smooth copy get right, and what not?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) xF = x² + 2∫F. The derivative is F + xF′ = 2x + 2F, so

$$xF' - F = 2x$$

(b) Divided by x², the left side is (xF′ − F)/x², the derivative of F/x. So (F/x)′ = 2/x, and F/x = 2 ln x + c:

$$F(x) = 2x\ln x + cx$$

(c)

| Smooth | List |
| --- | --- |
| multiply by x | multiply by N |
| differentiate | subtract the line for N − 1 |
| divide by x² | divide by N(N + 1) |
| the derivative of F/x | the step of F/(N + 1) |
| integrate 2/x | add up 2/(N + 1) |
| ln x | a harmonic number |

(d) $$C_n \approx 2n\ln n + (2 \cdot 0.5772 - 4)\,n = 2n\ln n - 2.85n$$. The leading piece is the same, with the right factor 2. The constant c is −2.85, and the smooth equation cannot know that, because it depends on the smallest cases, where a list is not smooth at all.

**Check.** 2 · 1,000 · ln 1,000 − 2,846 = 10,970. The true value is 10,986 ✓.

**Answer:** (a) xF′ − F = 2x. (b) 2x ln x + cx. (c) The table. (d) The leading piece is right, the constant stays open.

</details>

If you meet a recurrence with a sum in it, try the smooth copy first. It takes three lines, and it tells you what to prove.

**17.** *Against the best possible.* No method that only compares can sort n shuffled cards with fewer than about n log₂ n comparisons on average. (Lesson 10.13 showed it for the worst order. The average is hardly better. B questions have only $$2^B$$ series of answers, so with ten questions fewer than log₂ n! a program can sort less than one order in a thousand.)

- (a) Write 2n ln n with log₂. By which factor is Quicksort above the best?
- (b) For n = 1,000,000 the exact average is $$2(n + 1)H_n - 4n$$ with $$H_n = 14.3927$$. By how much is that above n log₂ n − 1.44n?
- (c) Why does the pure factor from (a) tell you too much?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) ln n = ln 2 · log₂ n = 0.6931 log₂ n. So 2n ln n = 1.386 n log₂ n. It is 39 per cent above.

(b) 28.785 million − 4 million = 24.79 million. The best possible: 10⁶ · (19.93 − 1.44) = 18.49 million. The quotient is 1.34.

(c) The piece −2.85n works for Quicksort, and it is not small against 2n ln n as long as ln n is only 14. The factor 1.386 is reached very slowly.

**Check.** For n = 1,000 it is 10,986/(9,966 − 1,440) = 1.29. The quotient does go up with n ✓.

**Answer:** (a) 1.386. (b) By 34 per cent. (c) The next piece is large for every n that occurs in life.

</details>

## Part 10: What a good cut is worth

Where does the factor 2 in 2n ln n come from? And can it be made smaller? The paper studies an improvement: look at *three* cards, and take the middle one of them as v. Its result for the number of comparisons begins with 12/7 · n ln n. To get there, it needs a differential equation of third order, of which it says that it "might appear difficult to solve, but it is actually quite manageable".

There is a shorter way to the 12/7, with one integral.

Suppose that sorting n cards costs a · n ln n, with a number a that you do not know yet. A round costs n comparisons. It cuts the pile at the share x: one part has xn cards, the other (1 − x)n.

**18.** Find out what the cut brings.

- (a) How much cheaper are the two parts together than the whole pile? Show that the saving is a · n · h(x) with

$$h(x) = -x\ln x - (1 - x)\ln(1 - x)$$

- (b) On average the round must be worth its price. So the mean of a · h(x) is 1. With one random card for v, every share x is equally likely. Find the mean of h and then a.
- (c) What would a be if every cut went exactly through the middle? What does that have to do with log₂?
- (d) With the middle one of three random cards, the share x has the density 6x(1 − x). Explain the density, and find a.
- (e) Suppose that every cut leaves one part with a tenth of the cards. Find a. Is that a catastrophe?

{% include figure.html name="lab10-cut" caption="Left: the worth h(x) of a cut at the share x. It is largest in the middle, and flat there. Right: how likely each share is, for one random card and for the middle one of three." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) xn ln(xn) = xn ln n + xn ln x, and the same for the other part. The pieces with ln n add up to n ln n. So the parts cost a(n ln n + n x ln x + n(1 − x) ln(1 − x)), and that is a · n · h(x) less than a · n ln n.

(b) The two pieces of h are mirror images, so the mean is twice the integral of −x ln x. By parts:

$$-\int_0^1 x\ln x\,dx = -\Bigl[\tfrac12x^2\ln x - \tfrac14x^2\Bigr]_0^1 = \tfrac14$$

The mean of h is ½, and a = 2. There is the 2.

(c) h(½) = ln 2, so a = 1/ln 2, and n ln n/ln 2 = n log₂ n. Halving each time is the best that a cut can do, and it gives the best possible number of comparisons.

(d) Three cards can come in 3! = 6 orders. For the middle one to be at x, one must be below it, with the chance x, and one above, with the chance 1 − x. So 6x(1 − x). Its area is 6(½ − ⅓) = 1, as it must be. By symmetry once more:

$$\begin{aligned} & -2\int_0^1 6x^2(1 - x)\ln x\,dx \\[4pt] &\quad = 12\left(\tfrac19 - \tfrac1{16}\right) = \tfrac7{12} \end{aligned}$$

(The integral of $$x^m\ln x$$ from 0 to 1 is −1/(m + 1)².) So a = 12/7 = 1.714, 14 per cent less than 2.

(e) h(0.1) = 0.2303 + 0.0948 = 0.3251, and a = 3.08. That is only one and a half times as much as with random cuts. No catastrophe.

**Check.** The paper has a formula for the middle one of 2t + 1 cards: a = 1/($$H_{2t+2} - H_{t+1}$$). For t = 0 that is 1/(3/2 − 1) = 2, and for t = 1 it is 1/(25/12 − 3/2) = 12/7 ✓.

**Answer:** (a) By a · n · h(x). (b) Mean ½, a = 2. (c) a = 1/ln 2, n log₂ n. (d) a = 12/7. (e) a = 3.08; only half as much again.

</details>

This was not yet a proof. We *supposed* the form a · n ln n and found the only a that fits. A proof would be an induction as in Problem 15. And what about a further piece c · n, like the −2.85n of Problem 16? The two parts carry c · xn + c · (1 − x)n = c · n of it, exactly as much as the whole pile. So it does not disturb the a, and this way cannot see it.

The curve h explains why Quicksort is so hard to spoil. It is flat in the middle, and even at a tenth it still has almost half of its height. Only if *nearly every* cut takes away just a handful of cards from a large pile is the worth of a cut close to 0. Then the number of comparisons grows like n². With the first card as v that happens to a pile that is already in order. In life such piles are common. That is the true reason for the caution with v, and not the 14 per cent.

## Part 11: Auditing the formulas

The paper promises exact formulas. So they can be tested exactly. With M as the largest part that is left alone, it lists these averages:

$$\begin{aligned} A_N &= 2\,\frac{N + 1}{M + 2} - 1 \\[4pt] C_N &= (N + 1)(2H_{N+1} - 2H_{M+2} + 1) \\[4pt] B_N &= \tfrac16C_N - \tfrac12A_N \end{aligned}$$

for the rounds, the comparisons and the exchanges, and it says that they "are valid for N > M".

**19.** Test them where you can count.

- (a) Take M = 0. Compare $$C_2$$ and $$C_3$$ with Problem 13.
- (b) Find $$B_2$$ for M = 0. What is wrong with it?
- (c) The paper derives $$B_N$$ from the average number of exchanges in the first round, (N − 2)/6. For which N can that not be true?
- (d) Take M = 1, so that single cards are left alone. Find $$B_2$$ again, and $$B_3$$. Does the trouble matter in practice?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$C_2 = 3(2 \cdot \tfrac{11}6 - 2 \cdot \tfrac32 + 1) = 3 \cdot \tfrac53 = 5$$ ✓. $$C_3 = 4(2 \cdot \tfrac{25}{12} - 2) = \tfrac{26}3$$ ✓.

(b) $$A_2 = 2 \cdot \tfrac32 - 1 = 2$$. So $$B_2 = \tfrac56 - 1 = -\tfrac16$$. On average *minus* a sixth of an exchange. That cannot be.

(c) For N = 1: the formula gives −1/6, but in a round with a single card nothing is exchanged. From N = 2 on it is right. With M = 0 the program does "sort" single cards by rounds, and each of them brings the mistake of −1/6 into the total.

(d) M = 1: $$A_2 = 2 \cdot \tfrac33 - 1 = 1$$ and $$C_2 = 3(\tfrac{11}3 - \tfrac{11}3 + 1) = 3$$, so $$B_2 = \tfrac12 - \tfrac12 = 0$$. Right: with two cards the fingers meet at once. $$A_3 = \tfrac83 - 1 = \tfrac53$$ and $$C_3 = 4(\tfrac{25}6 - \tfrac{11}3 + 1) = 6$$, so $$B_3 = 1 - \tfrac56 = \tfrac16$$. Of the six orders of three cards only 2, 3, 1 needs one exchange before the last. Right again.

In practice nobody takes M = 0, and the paper itself recommends 9. But "valid for N > M" is not quite true. It is valid for M ≥ 1.

**Check.** A program that does what the paper describes, with M = 0 and 1,000 cards, made 1,719.7 exchanges on average in 400 runs. The formula says 1,664.3. The difference is 55.4. The average number of single cards that get a round is 1,001/3 = 333.7, and a sixth of that is 55.6 ✓.

**Answer:** (a) Both fit. (b) −1/6, a negative number of exchanges. (c) For N = 1. (d) 0 and 1/6, both right; no, but the condition should be M ≥ 1.

</details>

Put the smallest case into every formula. It takes a minute. A formula that was derived for large numbers often breaks exactly there, and it tells you where its proof has a hole.

The last question of the paper is the most practical. When should one stop cutting? The total time on a typical machine of the 1970s is, in units of one step,

$$24A + 11B + 4C + 3D + 8E + 9S + 7N$$

where D, E and S belong to the last simple run and to the bookkeeping. The part that depends on M is

$$\begin{aligned} f(M) = \tfrac16\Bigl( & 8M + 71 - 70H_{M+2} + \tfrac{270}{M + 2} \\[4pt] & + \tfrac{54}{2M + 3} - \tfrac{36H_{M+1}}{M + 2}\Bigr) \end{aligned}$$

and it is multiplied by N + 1.

{% include figure.html name="lab10-stop" caption="The function f(M) for M from 1 to 25. Below 5 it is steep, and between 5 and 20 it is a shallow valley. The lowest dot is at M = 9." %}

**20.** Find the best M, first with calculus and then with care.

- (a) The paper says that "the main tradeoff" is between 8M and 70$$H_{M+2}$$. Replace H by a logarithm, take only these two, and find the best M.
- (b) Add the next largest piece, 270/(M + 2). Write z = M + 2, and find the best z from a quadratic equation.
- (c) f(9) = −8.477, f(5) = −6.729 and f(20) = −3.299. For N = 10,000 the whole time with M = 9 is 1,057,203 steps. How many per cent does one lose with M = 5, and with M = 20? What does the paper mean when it writes that the choice "is not highly critical"?
- (d) With M = 1, "which occurs in naive implementations", the paper says that the program is "18 % slower when N = 1,000, and 14 % slower when N = 10,000". f(1) = 5.578, and for N = 1,000 the time with M = 9 is 78,910. Check both numbers.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 8M − 70 ln(M + 2) has the derivative 8 − 70/(M + 2). It is 0 at M + 2 = 8.75, so M is about 7.

(b) 8z − 70 ln z + 270/z has the derivative 8 − 70/z − 270/z². Multiply by z²: 8z² − 70z − 270 = 0, and

$$z = \frac{70 + \sqrt{4{,}900 + 8{,}640}}{16} = 11.6$$

So M is about 9.6. With all the pieces the smallest value at a whole number is at M = 9.

(c) The difference in f times N + 1: for M = 5 it is 1.748 · 10,001 = 17,480 steps, 1.7 per cent. For M = 20 it is 5.178 · 10,001 = 51,800 steps, 4.9 per cent. Near a minimum a function is flat. A mistake in M of the size d costs only about d² times something. That is why the paper can say "any value between 5 and 20 would do about as well".

(d) f(1) − f(9) = 14.055. For N = 1,000: 14.055 · 1,001 = 14,069 steps of 78,910, that is 17.8 per cent ✓. For N = 10,000: 14.055 · 10,001 = 140,560 of 1,057,203, that is 13.3 per cent. The paper prints 14. It should be 13.

**Check.** (b) At z = 11.6: 8 − 6.03 − 2.01 = −0.04, nearly 0 ✓.

**Answer:** (a) About 7. (b) z = 11.6, M about 9.6. (c) 1.7 and 4.9 per cent; the minimum is flat. (d) 17.8 ✓ and 13.3, where 14 is printed.

</details>

**21.** One line for the road. The paper gives the average time in a short form, 11.6667(N + 1) ln N − 1.743N − 19, and it says that the number of comparisons scatters around its average with a standard deviation (a measure of the usual distance) of about

$$N\sqrt{7 - \tfrac23\pi^2}$$

- (a) 11.6667 is 35/3. Build it from the coefficients 11 and 4 and from the factor 2 of the comparisons.
- (b) Compute the root. Is it a surprise that π turns up?
- (c) Compare the scatter with 2N ln N, the leading piece of the average, for N = 1,000 and for N = 1,000,000. What does that say about bad luck?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Only B and C contain $$H_{N+1}$$. C has 2(N + 1)H, and B has a sixth of that. 4 · 2 + 11 · 2/6 = 8 + 11/3 = 35/3.

(b) 7 − 6.5797 = 0.4203, and the root is 0.648. The paper has 0.648 too. π²/6 is the sum of all 1/k², and such a sum appears when squares of the pieces 1/k are added up. It is the same family as Planck's 1.0823, which is π⁴/90. Two papers on ovens and cards, and two sums of Euler.

(c) 648 against 13,816, that is 4.7 per cent. 648,000 against 27.6 million, 2.3 per cent. The average grows a little faster than the scatter. The larger the pile, the less luck there is in it. A run that takes twice the average practically never happens, if the cards are shuffled.

**Check.** 400 runs with 1,000 shuffled cards had a scatter of 629 ✓.

**Answer:** (a) 8 + 11/3. (b) 0.648; it comes from the sum of 1/k². (c) 4.7 and 2.3 per cent; large piles have little scatter.

</details>

## What became of the two papers

Planck called his step necessary, and for years he did not like it. He tried to win the continuous energy back. Others took the step seriously: Albert Einstein in 1905 for light itself, Niels Bohr in 1913 for the atom. Planck received the Nobel Prize for 1918. The constant that he found from two measurements and a sum is now the fixed point of the whole system. Since 20 May 2019 h has been set, without any uncertainty, to 6.62607015 · $$10^{-34}$$ joule seconds, and the kilogram is defined by it. Kurlbaum's measurement is done in the opposite direction today: the constant of the fourth-power law follows from h, k and c, with the same π⁴/15 that you have integrated.

The analysis of Quicksort seemed to be complete after 1977, and for a long time the program was regarded as settled. In 2009 Vladimir Yaroslavskiy proposed a version that cuts with *two* cards at once, into three parts, and tests showed that it was quicker. It has been the sorting method of Java for numbers since version 7. Only afterwards did Sebastian Wild and Markus Nebel find out by analysis what it does: 1.9 n ln n comparisons on average, where the classic has 2 n ln n. The methods of this paper were the tools for it.

## What to take from this lab

- **Sum and integral are two tools for one thing.** Planck went from the integral to the sum, because each layer was easy. Sedgewick went from the sum to the logarithm, because the harmonic number is an area. Change the form when you are stuck.
- **Collapse.** A long sum is finished as soon as you see the same expression at N and at N − 1. Divide by whatever brings that about.
- **An approximation is good for a purpose.** $$N! = N^N$$ is absurd, and in Planck's fraction it is right.
- **Prove the exchange, if you can do it in one line.** The rest after n layers was smaller than 2/n³. That is all that was needed.
- **Ask for the missing factor.** The 4 stood in the paper without a word. Behind it was a mean over a half ball.
- **An integral without a value is a message.** The older theory gave every warm body an endless energy, so the theory had to go.
- **Look at the exponents before you trust a constant.** h depends on the fourth power of one measurement. Two errors that cancel look like care.
- **Check copies.** Add up, look at the size, look at the units, imagine it, recalculate.
- **Look for what cannot change.** Exchanges keep the cards, so a count of the digits found the slip in Figure 1.
- **Put in the smallest case.** It gave a negative number of exchanges.
- **Near a minimum it does not matter much.** The best M is 9, and 7 or 12 do as well. Do not spend a week on the last half per cent.

## Read the original

Planck's paper is free to read as a scan of the Annalen der Physik, volume 4 of 1901, page 553. It has eleven pages. With this lab you can read § 3 to § 5 and § 9 to § 12 even without German, for the formulas carry the story. If you use an English version, keep the list of Part 6 at hand, and add your own finds. There are more.

Sedgewick's paper stands on the author's own website. Read section 1, sections 2.1 and 2.2 and the first page of 3.1. You have rebuilt nearly every formula in them. Section 3.2 has the third-order equation for the 12/7. It uses a trick with an operator that you will understand after Stage 15. For the practical side read Sedgewick's "Implementing Quicksort Programs", Communications of the ACM, 1978.

## In code

Optional. Nothing later depends on it.

The first part repeats Problem 2 and Planck's calculation of h and k. The second is the program of 1977, card for card, with three counters in it, and it compares 400 runs with the formulas of the paper. It takes about a second.

```python
"""Planck's two constants, and the 1977 program against its own formulas."""
import math
import random
from fractions import Fraction


def ways_per_resonator(n, p):
    """ln of the number of complexions, divided by n: true and Planck's."""
    true = math.lgamma(n + p) - math.lgamma(n) - math.lgamma(p + 1)
    rough = (n + p) * math.log(n + p) - n * math.log(n) - p * math.log(p)
    return true / n, rough / n


def constants(kurlbaum, peak, c=3e10):
    """h and k from the two measurements of Part 5."""
    density = 4 * kurlbaum / (c * (373**4 - 273**4))
    zeta = sum(1 / j**4 for j in range(1, 5)) + 1 / (3 * 4.5**3)
    a = density * c**3 / (48 * math.pi * zeta)            # k^4 / h^3
    q = 4.9651 * peak / c                                 # h / k
    return a * q**4, a * q**3


def quicksort(cards, m):
    """The program of 1977. Counts rounds, exchanges and comparisons."""
    a = [None] + cards + [math.inf]
    rounds = swaps = looks = 0
    parts = [(1, len(cards))]
    while parts:
        left, right = parts.pop()
        if right - left < m:
            continue
        i, j, v = left, right + 1, a[left]
        rounds += 1
        while True:
            i, looks = i + 1, looks + 1
            while a[i] < v:
                i, looks = i + 1, looks + 1
            j, looks = j - 1, looks + 1
            while a[j] > v:
                j, looks = j - 1, looks + 1
            if j < i:
                break
            a[i], a[j] = a[j], a[i]
            swaps += 1
        a[left], a[j] = a[j], a[left]
        parts += [(left, j - 1), (i, right)]
    return rounds, swaps, looks


def formulas(n, m):
    """The averages A, B and C as the paper prints them."""
    h = [Fraction(0)]
    for k in range(1, n + 2):
        h.append(h[-1] + Fraction(1, k))
    rounds = Fraction(2 * (n + 1), m + 2) - 1
    swaps = (n + 1) * (h[n + 1] / 3 - h[m + 2] / 3 + Fraction(1, 6)
                       - Fraction(1, m + 2)) + Fraction(1, 2)
    looks = (n + 1) * (2 * h[n + 1] - 2 * h[m + 2] + 1)
    return float(rounds), float(swaps), float(looks)


def average(n, m, runs, seed=1):
    """The same three counts, measured on shuffled cards."""
    rng = random.Random(seed)
    totals = [0, 0, 0]
    for _ in range(runs):
        cards = list(range(n))
        rng.shuffle(cards)
        for t, x in enumerate(quicksort(cards, m)):
            totals[t] += x
    return [t / runs for t in totals]


if __name__ == "__main__":
    for n in (10, 1000, 100000):
        print("N = %6d   true %.4f   Planck %.4f"
              % (n, *ways_per_resonator(n, 10 * n)))
    print("h = %.3e   k = %.4e" % constants(7.31e5, 0.294))
    print("  N  M        rounds  exchanges  comparisons")
    for n, m in ((1000, 9), (1000, 1)):
        print("%4d %2d  paper %7.1f %10.1f %12.1f" % (n, m, *formulas(n, m)))
        print("         runs  %7.1f %10.1f %12.1f" % (*average(n, m, 400),))
```

```text
N =     10   true 2.9081   Planck 3.3510
N =   1000   true 3.3443   Planck 3.3510
N = 100000   true 3.3509   Planck 3.3510
h = 6.548e-27   k = 1.3457e-16
  N  M        rounds  exchanges  comparisons
1000  9  paper   181.0     1566.7       9943.1
         runs    181.1     1566.6       9925.5
1000  1  paper   666.3     1719.9      12318.6
         runs    666.6     1719.7      12302.0
```

The rounds and the exchanges agree to a tenth of a per cent. The comparisons scatter more, and with 400 runs the average is good to about 32, as Problem 21 predicts: 648 divided by the root of 400.

**Try it.** Put M = 0 into both functions. The rounds and the comparisons agree with the formulas, and the exchanges do not. The paper's formula promises 1,664.3, and the program needs 1,719.7. That is the hole from Problem 19.

Then call `constants` with the measurements as they should have been, 7.826e5 and 0.28978. You get h = 6.616 · 10⁻²⁷ and k = 1.380 · 10⁻¹⁶, both within 0.2 per cent of the values of today. Planck's method was better than his data.
