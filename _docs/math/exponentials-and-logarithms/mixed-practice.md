---
title: "Stage 4 Mixed Practice"
description: "Twenty-four problems from the whole stage on exponentials, logarithms and power laws, in no order and without labels, each with a complete solution. You practise seeing which family a situation belongs to and which tool it needs: a factor per step, a continuous rate, a logarithm, a law of logarithms, an equation, a scaling rule or a log axis."
kind: practice
level: Beginner
time: 3 h
math: true
prereqs:
  - /math/exponentials-and-logarithms/log-scales/
next:
  - /math/exponentials-and-logarithms/paper-lab/
---

In the lessons of this stage the title told you which tool to take. A lesson on power laws asks about power laws. At work, the same quantity arrives as a percentage in a report, a line on somebody's chart or a formula in a paper, and nothing says whether it adds, multiplies or scales.

This page has twenty-four problems from all seven lessons, in no order. Some also need the algebra of Stage 1 and the functions of Stage 3.

## How to work

The four moves stay the same, in writing:

1. **Asked.** What exactly is wanted: an amount, a factor, a time, an exponent, a formula, a decision?
2. **Plan.** Which family is this? Does a step in the input add to the output or multiply it? And is the step itself an amount or a factor? Then choose the tool: the factor per step, the rate with e, a logarithm to get at an exponent, a law of logarithms, a scaling rule, a log axis.
3. **Work.** One line per step.
4. **Close.** Test with a number, ask whether the size is believable, and write the answer as a sentence.

Every solution opens with a line called **Recognise it**. It says what in the wording gives the kind of problem away. Read it even where you were right.

The problems are not tidy. Some answers are "never" or "that cannot be decided", several ask you to find somebody else's mistake, and one equation has no formula for its solution.

Do them in two sittings of twelve.

## Problems 1 to 12

**1.** A car is bought for 24,000. Each year it loses 15% of the value it had at the start of that year. (a) What is it worth after 3 years? (b) After how many years is it worth half of the price? (c) When does its value fall below 3,000? (d) The seller says: "It loses 15% a year, so after 100/15, which is under 7 years, it is worth nothing." Judge this.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "15% of the value it had at the start of that year" is a percentage of the current amount. That is a constant factor per year, 0.85: exponential decay. Questions (b) and (c) ask for a time, which sits in the exponent, so they need a logarithm.

(a) $$24{,}000 \cdot 0.85^3 = 24{,}000 \cdot 0.614125 = 14{,}739$$.

(b) $$0.85^t = 0.5$$, so $$t = \dfrac{\ln 0.5}{\ln 0.85} = \dfrac{-0.6931}{-0.1625} \approx 4.27$$ years.

(c) 3,000 is an eighth of 24,000, and an eighth is three halvings: $$3 \cdot 4.27 \approx 12.8$$ years.

(d) The seller takes 15% of the price each year, 3,600, as if the loss were a fixed amount. It is 15% of a value that shrinks. After $$100/15 \approx 6.67$$ years the car is worth $$24{,}000 \cdot 0.85^{6.67} \approx 24{,}000 \cdot 0.338 \approx 8{,}100$$, a third of the price. An exponential decay never reaches zero.

**Check.** After one year the value is 20,400 and after two it is 17,340. The second loss, 3,060, is smaller than the first, 3,600, as a loss in proportion must be. And (c) directly: $$\ln 0.125 / \ln 0.85 \approx 12.8$$.

**Answer:** (a) 14,739. (b) About 4.3 years. (c) After about 12.8 years. (d) Wrong: after 6.67 years it is still worth about 8,100.

</details>

**2.** Without a calculator. (a) $$\log_2 48 - \log_2 3$$. (b) $$\log_{10} 25 + \log_{10} 4$$. (c) $$\ln\!\left(e^3 \sqrt{e}\right)$$. (d) $$\log_8 32$$. (e) $$2^{\,\log_2 5 + 3}$$. (f) $$e^{-2 \ln 3}$$. (g) Somebody claims that $$\log(a + b) = \log a + \log b$$, and shows that it holds for $$a = b = 2$$. Is it a law?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Every part is a logarithm of a product, a quotient or a power, or an exponential that undoes a logarithm. The laws turn each into something that can be read off.

(a) $$\log_2 \tfrac{48}{3} = \log_2 16 = 4$$.

(b) $$\log_{10}(25 \cdot 4) = \log_{10} 100 = 2$$.

(c) $$e^3 \sqrt{e} = e^{3.5}$$, so the logarithm is 3.5.

(d) Write both numbers as powers of 2: $$8 = 2^3$$ and $$32 = 2^5$$. The question "8 to which power is 32?" becomes $$2^{3y} = 2^5$$, so $$y = \tfrac{5}{3}$$.

(e) $$2^{\log_2 5} \cdot 2^3 = 5 \cdot 8 = 40$$.

(f) $$-2 \ln 3 = \ln 3^{-2}$$, so the result is $$3^{-2} = \tfrac19$$.

(g) No. For $$a = b = 2$$ both sides are $$\log 4$$, since $$\log 2 + \log 2 = \log(2 \cdot 2)$$. But for $$a = b = 1$$ the left side is $$\log 2$$ and the right side is 0. One counterexample is enough. The true law has the product on the left: $$\log(ab) = \log a + \log b$$. The claim holds exactly when $$a + b = ab$$, and 2 and 2 happen to satisfy that.

**Check.** (a) $$2^4 = 16$$ and $$16 \cdot 3 = 48$$. (d) $$8^{5/3} = (8^{1/3})^5 = 2^5 = 32$$. (f) $$e^{-2 \cdot 1.0986} = e^{-2.197} \approx 0.111$$.

**Answer:** (a) 4. (b) 2. (c) 3.5. (d) $$\tfrac53$$. (e) 40. (f) $$\tfrac19$$. (g) Not a law: it fails for $$a = b = 1$$.

</details>

**3.** A recipe is written for a round cake tin that is 20 cm across. It needs 250 g of flour and 3 eggs. (a) You have a tin that is 26 cm across and want the cake to be as high as before. How much flour, and how many eggs? (b) A second 26 cm tin is also 1.3 times as deep, and you fill it to the same share of its depth. By what factor does the recipe grow now? (c) The icing covers the top only. By what factor does the icing grow in (a) and in (b)?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The same shape in another size. The amount of batter is a volume and the icing is an area, so each goes with a power of the factor between the lengths. In (a) only two of the three directions grow.

The factor for the width is $$k = 26/20 = 1.3$$.

(a) The base is an area and grows by $$k^2 = 1.69$$. The height stays. So the volume grows by 1.69: $$250 \cdot 1.69 = 422.5$$ g of flour, and $$3 \cdot 1.69 \approx 5.1$$, so 5 eggs.

(b) Now all three directions grow by 1.3: $$k^3 = 2.197$$. The recipe grows to about 2.2 times, for example 549 g of flour.

(c) The top is an area: $$k^2 = 1.69$$ in both cases. The depth does not change it.

**Check.** Compute (a) from the areas. The old base is $$\pi \cdot 10^2 \approx 314$$ square centimetres and the new one is $$\pi \cdot 13^2 \approx 531$$. The quotient is 1.69.

**Answer:** (a) About 420 g of flour and 5 eggs. (b) A factor of about 2.2. (c) 1.69 both times. A tin that is 30% wider holds 69% more.

</details>

**4.** Two lenders. A charges interest of 18% a year, compounded continuously. B charges 19% a year, added once at the end of each year. (a) Which is cheaper for a debt that runs for one year? (b) What does a debt of 5,000 grow to in five years with each? (c) Which yearly rate, added once a year, is the same as A's?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Compounded continuously" is the signal for e. The stated rate of A is the k in $$e^{kt}$$, and it is smaller than the growth that actually happens in a year.

(a) In one year A multiplies the debt by $$e^{0.18} \approx 1.1972$$, which is 19.72%. B multiplies it by 1.19. B is cheaper, although its stated rate is the higher one.

(b) A: $$5{,}000 \cdot e^{0.18 \cdot 5} = 5{,}000 \cdot e^{0.9} \approx 5{,}000 \cdot 2.4596 \approx 12{,}298$$. B: $$5{,}000 \cdot 1.19^5 \approx 5{,}000 \cdot 2.3864 \approx 11{,}932$$. A costs about 366 more.

(c) 19.72% a year, from (a).

**Check.** In the other direction: which continuous rate matches B? $$\ln 1.19 \approx 0.1740$$, so 17.4%. A's 18% is above that, so A must be the dearer one.

**Answer:** (a) B. (b) About 12,298 with A and 11,932 with B. (c) 19.72%. Two rates can be compared only after both are turned into the factor for one year.

</details>

**5.** A founder shows this chart of the users of her service.

{% include figure.html name="mix4-users" caption="The users of a service since its launch. The axis for the users is a log axis." %}

(a) Read the number of users at the launch and after 20 months. (b) How long does it take the number to double? (c) Write a formula. (d) When does the line reach a million? (e) The founder says: "As you see, we grow at a steady pace. The line is straight." How many users were added in the first month, and how many in the month after month 20?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A straight line, and one axis is a log axis: a semi-log plot. So the growth is exponential, and the slope gives a doubling time.

(a) At month 0 the line is on the first small mark above 1,000. The small marks stand for 2, 3, 4 and so on, so this is 2,000. At month 20 it is on the first small mark above 100,000: 200,000.

(b) From 2,000 to 200,000 is a factor of 100, two decades, in 20 months. That is one decade in 10 months, or 0.1 decades a month. A doubling is 0.301 of a decade: $$0.301/0.1 \approx 3.0$$ months.

(c) $$U(t) = 2{,}000 \cdot 10^{\,t/10}$$, with t in months.

(d) $$10^{t/10} = 500$$, so $$t = 10 \log_{10} 500 \approx 10 \cdot 2.699 \approx 27$$ months.

(e) The factor for one month is $$10^{0.1} \approx 1.259$$: growth of 25.9% a month. In the first month that added $$2{,}000 \cdot 0.259 \approx 520$$ users. In the month after month 20 it added $$200{,}000 \cdot 0.259 \approx 51{,}800$$. The pace in users per month has grown a hundredfold. What is steady is the percentage.

**Check.** The formula at $$t = 20$$: $$2{,}000 \cdot 10^2 = 200{,}000$$. And (d) by doublings: from 200,000 to a million is a factor of 5, which is $$\log_2 5 \approx 2.32$$ doublings of 3 months, about 7 months after month 20.

**Answer:** (a) 2,000 and 200,000. (b) About 3 months. (c) $$U(t) = 2{,}000 \cdot 10^{t/10}$$. (d) After about 27 months. (e) About 520 and about 51,800. "Steady" is true of the factor and false of the amount.

</details>

**6.** The energy that an earthquake releases goes with its magnitude M as $$E = E_0 \cdot 10^{1.5M}$$. (a) How many times the energy of a magnitude 5 quake does a magnitude 7 quake release? (b) And for one step of magnitude? For 0.2 of a step? (c) A quake releases 5 times the energy of a magnitude 6.2 quake. What is its magnitude? (d) How many quakes of magnitude 5 release as much energy as one of magnitude 8?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The magnitude sits in an exponent. So the magnitude is a logarithm of the energy: equal steps of M multiply E by equal factors, and a factor in E is a difference in M.

(a) The difference is 2, so the factor is $$10^{1.5 \cdot 2} = 10^3 = 1{,}000$$.

(b) One step: $$10^{1.5} \approx 31.6$$. A fifth of a step: $$10^{0.3} \approx 2.0$$. A magnitude 6.2 quake releases twice the energy of a magnitude 6.0 quake.

(c) A factor of 5 in energy is $$10^{1.5\,d} = 5$$, so $$d = \dfrac{\log_{10} 5}{1.5} = \dfrac{0.699}{1.5} \approx 0.47$$. The magnitude is $$6.2 + 0.47 = 6.67$$.

(d) The difference is 3: $$10^{4.5} \approx 31{,}600$$ quakes.

**Check.** (c) backwards: $$10^{1.5 \cdot 0.47} = 10^{0.705} \approx 5.07$$. And (d) is three single steps: $$31.6^3 \approx 31{,}600$$.

**Answer:** (a) 1,000 times. (b) 31.6 times, and 2 times. (c) About 6.7. (d) About 31,600. A magnitude scale is a log axis, and differences on it are factors.

</details>

**7.** Solve each equation, or show that it has no solution. (a) $$3^{2x - 1} = 5^x$$. (b) $$\log_3 x + \log_3 (x - 8) = 2$$. (c) $$e^{2x} - 7e^x + 12 = 0$$. (d) $$\log_{10}(x + 1) - \log_{10}(x - 1) = 1$$. (e) $$2^x = -4$$. (f) $$\ln x = -4$$.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The unknown is in an exponent or inside a logarithm in every one. For exponents: take a logarithm of both sides, or see a quadratic in disguise. For logarithms: condense to one logarithm, undo it, and test every candidate in the original equation. Parts (e) and (f) look alike and are opposites.

(a) Take the natural logarithm: $$(2x - 1)\ln 3 = x \ln 5$$. Collect x: $$x\,(2 \ln 3 - \ln 5) = \ln 3$$. Since $$2 \ln 3 - \ln 5 = \ln \tfrac95$$,

$$x = \frac{\ln 3}{\ln 1.8} \approx \frac{1.0986}{0.5878} \approx 1.869$$

(b) Condense: $$\log_3 \big(x(x - 8)\big) = 2$$, so $$x^2 - 8x = 9$$, and $$(x - 9)(x + 1) = 0$$. The candidates are 9 and −1. For −1 the equation asks for $$\log_3(-1)$$, which does not exist. Only $$x = 9$$ remains.

(c) With $$u = e^x$$: $$u^2 - 7u + 12 = (u - 3)(u - 4) = 0$$. Both values of u are positive, so both give a solution: $$x = \ln 3 \approx 1.099$$ and $$x = \ln 4 \approx 1.386$$.

(d) Condense: $$\dfrac{x + 1}{x - 1} = 10$$, so $$x + 1 = 10x - 10$$ and $$x = \tfrac{11}{9} \approx 1.222$$. Both logarithms exist there, since $$x > 1$$.

(e) No solution. A power of 2 is positive for every x.

(f) $$x = e^{-4} \approx 0.0183$$. A logarithm can be negative. Its input cannot.

**Check.** (a) $$3^{2 \cdot 1.869 - 1} = 3^{2.738} \approx 20.25$$ and $$5^{1.869} \approx 20.25$$. (b) $$\log_3 9 + \log_3 1 = 2 + 0$$. (c) For $$x = \ln 3$$: $$9 - 21 + 12 = 0$$. (d) $$\tfrac{11}{9} + 1 = \tfrac{20}{9}$$ and $$\tfrac{11}{9} - 1 = \tfrac29$$, with the quotient 10.

**Answer:** (a) $$x \approx 1.869$$. (b) $$x = 9$$. (c) $$x = \ln 3$$ or $$x = \ln 4$$. (d) $$x = \tfrac{11}{9}$$. (e) None. (f) $$x = e^{-4} \approx 0.0183$$.

</details>

**8.** Find the mistake. A speaker says: "Our economy grows by 3% a year. After 33 years that makes 99%, so in 33 years it will have doubled." (a) What is wrong? (b) How long does the doubling take? (c) By what factor does the economy grow in 33 years? (d) Which yearly growth would give a doubling in 33 years?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Percentages of a growing amount were added. Growth by a percentage each year is a factor each year, and factors multiply.

(a) Each year's 3% is 3% of that year's larger economy, and the speaker counted 3% of the first year 33 times. The mistake is the same as in problem 1(d), in the other direction.

(b) $$1.03^t = 2$$, so $$t = \dfrac{\ln 2}{\ln 1.03} = \dfrac{0.6931}{0.02956} \approx 23.4$$ years. The rule of 70 from lesson 4.1 gives $$70/3 \approx 23.3$$.

(c) $$1.03^{33} \approx 2.65$$. In 33 years the economy has grown by 165%, and 99% was the forecast.

(d) $$b^{33} = 2$$, so $$b = 2^{1/33} = e^{\,0.6931/33} = e^{\,0.0210} \approx 1.0212$$. Growth of 2.1% a year.

**Check.** (c) from (b): 33 years are $$33/23.4 \approx 1.41$$ doubling times, and $$2^{1.41} \approx 2.66$$.

**Answer:** (a) Percentages were added where factors multiply. (b) About 23.4 years. (c) By a factor of 2.65. (d) About 2.1% a year.

</details>

**9.** Two experiments report the same four results for y: 5.0, 7.1, 10.0 and 14.1. In experiment A they were measured at $$t = 1, 2, 4, 8$$. In experiment B they were measured at $$t = 0, 2, 4, 6$$. (a) Which family does each experiment show? Give the formulas. (b) Predict y at $$t = 16$$ for each. (c) On which axes is each set of points a straight line?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The outputs are multiplied by the same factor each time: $$7.1/5.0 = 1.42$$, $$10.0/7.1 \approx 1.41$$ and $$14.1/10.0 = 1.41$$, which is $$\sqrt2$$ as closely as numbers with one decimal can show it. What decides the family is what happens to the input meanwhile. In A the input is doubled. In B a fixed amount is added.

(a) **A:** a factor of 2 in t gives a factor of $$\sqrt2$$ in y. Factors and factors: a power law, with the exponent $$\log_2 \sqrt2 = \tfrac12$$. Through (1, 5.0): $$y = 5\sqrt{t}$$.

**B:** adding 2 to t gives a factor of $$\sqrt2$$ in y. Amounts and factors: an exponential. Two steps of 2 give a factor of 2, so y doubles every 4 units. Through (0, 5.0): $$y = 5 \cdot 2^{\,t/4}$$.

(b) A: $$5\sqrt{16} = 20$$. B: $$5 \cdot 2^{4} = 80$$.

(c) A is straight with log axes for both, with the slope $$\tfrac12$$. B is straight with a log axis for y only. B could not even be drawn with a log axis for t, because $$t = 0$$ has no place on it.

**Check.** A at $$t = 8$$: $$5\sqrt8 \approx 14.1$$. B at $$t = 6$$: $$5 \cdot 2^{1.5} \approx 14.1$$. Both formulas return the last measured value.

**Answer:** (a) A is the power law $$y = 5\sqrt t$$, and B is the exponential $$y = 5 \cdot 2^{t/4}$$. (b) 20 and 80. (c) A on log-log axes, B on semi-log axes. A list of outputs alone says nothing about the family.

</details>

**10.** In a simple model of the lower atmosphere the air pressure falls with the height h as $$p(h) = 101.3 \cdot e^{-h/8{,}400}$$ kilopascals, with h in metres. (a) Find the pressure in Mexico City, at 2,240 m, and on the summit of Mount Everest, at 8,849 m, each as a share of the pressure at sea level. (b) At which height is the pressure half of that at sea level? (c) The cabin of an airliner is kept at 75 kilopascals. To which height does that correspond? (d) By what percentage does the pressure fall for each 100 m that you climb?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** An exponential with e, and the input is a height where the lessons had a time. Nothing changes: 8,400 m is the height over which the pressure falls to $$1/e$$, there is a "half-height" where the lessons had a half-life, and (c) asks for the input, so it needs the natural logarithm.

(a) Mexico City: $$e^{-2{,}240/8{,}400} = e^{-0.2667} \approx 0.766$$, which is 77% of the pressure at sea level, or 77.6 kilopascals. Everest: $$e^{-8{,}849/8{,}400} = e^{-1.0535} \approx 0.349$$, which is 35%, or 35.3 kilopascals.

(b) $$e^{-h/8{,}400} = \tfrac12$$, so $$h = 8{,}400 \cdot \ln 2 \approx 8{,}400 \cdot 0.6931 \approx 5{,}820$$ m.

(c) $$101.3 \cdot e^{-h/8{,}400} = 75$$, so $$h = 8{,}400 \cdot \ln \dfrac{101.3}{75} \approx 8{,}400 \cdot 0.3006 \approx 2{,}530$$ m.

(d) $$1 - e^{-100/8{,}400} = 1 - e^{-0.0119} \approx 0.0118$$: about 1.2% for each 100 m, at every height.

**Check.** Everest is $$8{,}849/5{,}820 \approx 1.52$$ half-heights up, and $$0.5^{1.52} \approx 0.349$$. The cabin height of (c) lies a little above Mexico City, and its pressure, 75, lies a little below 77.6.

**Answer:** (a) 77% and 35%. (b) About 5,820 m. (c) About 2,530 m. (d) About 1.2% per 100 m. The same percentage for each step of height is what makes it an exponential.

</details>

**11.** A slide in a talk shows the screenshot on the left. The numbers on both axes were cut off.

{% include figure.html name="mix4-cropped" caption="Left: the plot as it was shown. Right: the same plot with its axis marks." %}

Three people in the audience disagree. Ana: "A straight line. The growth is linear." Ben: "It is exponential." Chidi: "It is a power law." (a) Who is right, from the screenshot alone? (b) Later the full plot on the right turns up. Who is right now? Give the formula. (c) What would the marks have to look like for each of the other two to be right?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The shape of a curve means nothing without its axes. A straight line belongs to a different family on each kind of axes.

(a) **It cannot be decided.** A straight line is a linear function on plain axes, an exponential with a log axis for y, and a power law with log axes for both. The screenshot does not show which.

(b) On the right the marks of the y-axis read 10, 100, 1,000 at equal distances: a log axis. The marks of the x-axis read 1, 2, 3 at equal distances: a plain axis. A semi-log plot, so Ben is right. The line passes through (1, 10) and (2, 100): y is multiplied by 10 for each step of 1, and $$y = 10^x$$.

(c) Ana is right if both axes have marks like 1, 2, 3 at equal distances. Chidi is right if both axes have marks like 10, 100, 1,000 at equal distances.

**Check.** The formula at the third mark: $$10^3 = 1{,}000$$, and the line does pass through (3, 1,000).

**Answer:** (a) Cannot be decided. (b) Ben: $$y = 10^x$$. (c) Plain marks on both axes for Ana, log marks on both for Chidi. Before reading any curve, read the marks of both axes.

</details>

**12.** On a piano each key sounds a note whose frequency is $$2^{1/12}$$ times that of the key to its left. Twelve keys up, an octave, the frequency has doubled. The key called A4 is tuned to 440 Hz. (a) Find the frequency of the key 7 keys above A4. (b) Musicians call that step a fifth, and since the ancient Greeks a fifth has meant the ratio 3 to 2. How far is the piano's fifth from that? (c) How many keys above A4 is the note nearest to 1,000 Hz? (d) The lowest key of a piano sounds 27.5 Hz and it has 88 keys. Find the frequency of the highest key, and the number of octaves and of decades that the keyboard covers.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A fixed factor from each key to the next: the frequencies are an exponential function of the position of the key. The keyboard is a log axis for frequency that you can touch. "How many keys" is a question about an exponent, so it needs a logarithm.

(a) $$440 \cdot 2^{7/12} = 440 \cdot 1.4983 \approx 659.3$$ Hz.

(b) The ratio 3 to 2 would give $$440 \cdot 1.5 = 660$$ Hz. The piano's fifth is $$1.4983/1.5 \approx 0.9989$$ of that: 0.11% low.

(c) $$440 \cdot 2^{n/12} = 1{,}000$$, so $$n = 12 \log_2 \dfrac{1{,}000}{440} = 12 \cdot \dfrac{\ln 2.2727}{\ln 2} \approx 12 \cdot 1.1844 \approx 14.2$$. The nearest key is 14 keys up. It sounds $$440 \cdot 2^{14/12} \approx 987.8$$ Hz.

(d) From the first key to the 88th are 87 steps: $$27.5 \cdot 2^{87/12} = 27.5 \cdot 2^{7.25} \approx 27.5 \cdot 152.2 \approx 4{,}186$$ Hz. That is 7.25 octaves. In decades: $$\log_{10} 152.2 \approx 2.18$$.

**Check.** A decade is 3.32 doublings, and $$7.25/3.32 \approx 2.18$$. In (c), 15 keys up would be $$440 \cdot 2^{15/12} \approx 1{,}046.5$$ Hz, further from 1,000 than 987.8 is.

**Answer:** (a) About 659.3 Hz. (b) 0.11% below the ratio 3 to 2. (c) 14 keys, sounding about 988 Hz. (d) About 4,186 Hz, which is 7.25 octaves or 2.18 decades above the lowest key.

</details>

## Problems 13 to 24

**13.** A bottle of white wine at 22 °C is put into a refrigerator that holds 4 °C. After 30 minutes the wine has 15 °C. (a) A guest reasons: "7 degrees in 30 minutes, so the 14 degrees down to 8 °C take an hour." When does the wine really reach 8 °C? (b) When does it reach 4.5 °C? (c) When does it reach 4 °C?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A warm thing in cold surroundings loses heat in proportion to the difference that is left. So the difference to 4 °C decays exponentially, and the temperature itself is an exponential plus a constant, a floor. Take the floor away first.

The difference to the refrigerator is 18 degrees at the start and 11 degrees after 30 minutes. Its factor for 30 minutes is $$11/18 \approx 0.611$$, and $$\ln(11/18) \approx -0.4925$$.

(a) At 8 °C the difference is 4 degrees.

$$t = 30 \cdot \frac{\ln(4/18)}{\ln(11/18)} = 30 \cdot \frac{-1.5041}{-0.4925} \approx 91.6 \text{ minutes}$$

The guest is half an hour short. Each further degree takes longer than the one before.

(b) At 4.5 °C the difference is 0.5 degrees: $$t = 30 \cdot \dfrac{\ln(0.5/18)}{\ln(11/18)} = 30 \cdot \dfrac{-3.5835}{-0.4925} \approx 218$$ minutes.

(c) Never. The difference is multiplied by 0.611 every half hour and stays positive. The wine comes as close to 4 °C as you like and does not arrive.

**Check.** After 60 minutes the difference is $$18 \cdot 0.611^2 \approx 6.7$$ degrees, so the wine has 10.7 °C, not the guest's 8 °C. After 90 minutes it is $$18 \cdot 0.611^3 \approx 4.1$$ degrees, so 8.1 °C, just above 8 °C. That fits 91.6 minutes.

**Answer:** (a) After about 92 minutes. (b) After about 218 minutes, more than three and a half hours. (c) Never, in this model. A thermometer that reads to half a degree will say 4 °C after a little over four hours.

</details>

**14.** The pH of a watery solution is $$-\log_{10}$$ of its concentration of hydrogen ions, in moles per litre. (a) Lemon juice has pH 2.2 and black coffee has pH 5.0. How many times the concentration of hydrogen ions does the lemon juice have? (b) Equal volumes of two solutions of a strong acid, one with pH 3 and one with pH 5, are poured together. What is the pH of the mixture? Take it that the concentrations simply average. (c) One litre of the pH 3 solution is to be brought to pH 4 by adding water. How much water?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A pH is a logarithm, with a minus sign. A difference of pH values is a factor in concentration. Mixing averages concentrations, and the logarithm of an average is not the average of the logarithms.

(a) The difference is 2.8, so the factor is $$10^{2.8} \approx 631$$.

(b) The concentrations are $$10^{-3}$$ and $$10^{-5}$$. Their average is

$$\frac{0.001 + 0.00001}{2} = 0.000505$$

and $$-\log_{10} 0.000505 \approx 3.30$$. The mixture has pH 3.3, not 4. The stronger solution has a hundred times the ions, so the weaker one acts almost like water: it halves the concentration, and halving adds $$\log_{10} 2 \approx 0.30$$ to the pH.

(c) From pH 3 to pH 4 the concentration must fall to a tenth. The same ions must be spread over ten times the volume: add 9 litres of water.

**Check.** For (b): a pH of 4 would need the concentration 0.0001, and the mixture has five times that.

**Answer:** (a) About 630 times. (b) pH 3.3. (c) 9 litres. On a log scale the midpoint of two readings belongs to their geometric mean, and mixing produces the ordinary mean.

</details>

**15.** For a slow, smooth flow through a narrow tube under a fixed pressure, the volume that passes each second goes with the fourth power of the radius of the tube. (a) A deposit makes an artery 20% narrower in radius. What share of the flow is left? (b) By what percentage must the radius shrink for the flow to halve? (c) By what percentage must the radius grow for the flow to double? (d) Use the rule for small changes: what does 1% more radius do?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Goes with the fourth power" is a power law with the exponent 4. Every question is about factors, so the constant is not needed. Parts (b) and (c) run the law backwards.

(a) The radius is multiplied by 0.8, so the flow is multiplied by $$0.8^4 = 0.4096$$. About 41% is left.

(b) $$k^4 = \tfrac12$$, so $$k = 0.5^{1/4} \approx 0.841$$. The radius shrinks by 15.9%.

(c) $$k^4 = 2$$, so $$k = 2^{1/4} \approx 1.189$$. The radius grows by 18.9%.

(d) $$(1 + r)^4 \approx 1 + 4r$$: about 4% more flow. Exactly, $$1.01^4 \approx 1.0406$$.

**Check.** (b) and (c) are inverses: $$0.841 \cdot 1.189 \approx 1.000$$. And (a) by squaring twice: $$0.8^2 = 0.64$$ and $$0.64^2 = 0.4096$$.

**Answer:** (a) About 41%. (b) By about 16%. (c) By about 19%. (d) About 4% more. With an exponent of 4, a change in the radius that is hard to see takes away more than half of the flow.

</details>

**16.** Find the mistake. A student solves $$\log_{10} x + \log_{10}(x - 3) = 1$$ like this: "The two logarithms add up to $$\log_{10}(2x - 3)$$. So $$2x - 3 = 10$$ and $$x = 6.5$$." Find the mistake and solve the equation.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A sum of two logarithms was turned into the logarithm of a sum. The product law gives the logarithm of the product.

**The mistake.** $$\log x + \log(x - 3) = \log\big(x(x - 3)\big)$$, not $$\log\big(x + (x - 3)\big)$$. It is the false law of problem 2(g).

Correctly: $$x(x - 3) = 10^1$$, so $$x^2 - 3x - 10 = 0$$ and $$(x - 5)(x + 2) = 0$$. The candidates are 5 and −2. For −2 the equation asks for $$\log_{10}(-2)$$, which does not exist. So $$x = 5$$.

*How to notice:* put the student's answer in. $$\log_{10} 6.5 + \log_{10} 3.5 = \log_{10} 22.75 \approx 1.357$$, and the equation wants 1.

**Check.** $$\log_{10} 5 + \log_{10} 2 = \log_{10} 10 = 1$$.

**Answer:** the product law was replaced by a law that does not exist. The solution is $$x = 5$$.

</details>

**17.** A painting was bought for 12,000 in 1990 and sold for 150,000 in 2024. (a) By what percentage did its value grow each year, on average? (b) If it keeps growing at that rate, in which year does it pass a million? (c) A newspaper writes: "The value rose by 1,150% in 34 years, almost 34% a year." What did the newspaper compute?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A start, an end and a number of years, with growth in percent a year: an exponential whose base is unknown. Finding the base takes a root, and finding the time afterwards takes a logarithm.

(a) $$12{,}000 \cdot b^{34} = 150{,}000$$, so $$b^{34} = 12.5$$ and

$$\begin{aligned} b &= 12.5^{1/34} = e^{\,\ln 12.5 / 34} = e^{\,2.5257/34} \\[4pt] &= e^{\,0.07429} \approx 1.0771 \end{aligned}$$

About 7.7% a year.

(b) From 150,000 to a million is a factor of 6.667. $$t = \dfrac{\ln 6.667}{\ln 1.0771} = \dfrac{1.897}{0.07429} \approx 25.5$$ years after 2024: around 2050.

(c) The rise of 138,000 is 1,150% of 12,000, and $$1{,}150/34 \approx 33.8$$. That is the yearly gain as a percentage of the price of 1990, as if the same amount had been added each year. A growth of 34% a year, compounded, would give $$12{,}000 \cdot 1.34^{34}$$, which is more than 250 million.

**Check.** $$1.0771^{34} = e^{\,34 \cdot 0.07429} = e^{\,2.526} \approx 12.5$$.

**Answer:** (a) About 7.7% a year. (b) Around 2050. (c) The total rise divided by the years, which is not a yearly growth rate.

</details>

**18.** An old story: the inventor of chess asks his king for one grain of wheat on the first square of the board, two on the second, four on the third, and so on, doubling up to the 64th square. (a) How many grains lie on the last square? Find the number of digits and the leading digits with logarithms. (b) All the squares together hold $$2^{64} - 1$$ grains. With 25 grains to the gram, how many tonnes is that? (c) The world harvests about 800 million tonnes of wheat a year. How many years of harvest does the board hold? (d) Which is the first square that holds more than one year's harvest on its own?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Doubling from square to square: an exponential in the number of the square. The numbers are far too large to multiply out, and a logarithm turns the power of 2 into a power of 10.

(a) Square n holds $$2^{n-1}$$ grains, so the last holds $$2^{63}$$. $$\log_{10} 2^{63} = 63 \cdot 0.30103 \approx 18.9649$$. So $$2^{63} = 10^{0.9649} \cdot 10^{18} \approx 9.22 \cdot 10^{18}$$: a number with 19 digits.

(b) $$2^{64} = 2 \cdot 2^{63} \approx 1.845 \cdot 10^{19}$$ grains, and the 1 that is taken away does not show. Divided by 25, that is $$7.38 \cdot 10^{17}$$ grams. A tonne is $$10^6$$ grams: $$7.38 \cdot 10^{11}$$ tonnes.

(c) $$\dfrac{7.38 \cdot 10^{11}}{8 \cdot 10^8} \approx 920$$ years.

(d) One year's harvest is $$8 \cdot 10^8$$ tonnes, which is $$8 \cdot 10^{14}$$ grams, or $$2 \cdot 10^{16}$$ grains. Square n holds more when $$2^{n-1} > 2 \cdot 10^{16}$$.

$$n - 1 > \log_2\left(2 \cdot 10^{16}\right) = 1 + 16 \cdot 3.3219 \approx 54.15$$

So $$n - 1 = 55$$ and $$n = 56$$.

**Check.** (d): square 56 holds $$2^{55} \approx 3.6 \cdot 10^{16}$$ grains, more than $$2 \cdot 10^{16}$$, and square 55 holds $$1.8 \cdot 10^{16}$$, less. And (c) from (d): from square 56 to square 64 the board holds $$2^{64} - 2^{55}$$ grains, nearly all of it, and $$2^{64} / (2 \cdot 10^{16}) \approx 920$$.

**Answer:** (a) About $$9.22 \cdot 10^{18}$$, with 19 digits. (b) About 740,000 million tonnes. (c) About 920 years of the world's harvest. (d) Square 56. Half of all the grains lie on the last square alone.

</details>

**19.** The level of a sound in decibels is $$10 \log_{10}$$ of its power divided by a fixed reference power. One machine in a hall produces a level of 80 dB at the place where a worker stands. Powers of several sources add. (a) Two such machines run. What is the level? (b) How many such machines give 90 dB? (c) One machine of 80 dB and one of 70 dB run together. What is the level? (d) A hall with ten of the machines is to be made quieter by switching off five. By how much does the level fall?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A level is a logarithm of a power. The powers add, the levels do not. So go from the levels back to the powers, add there, and take the logarithm again.

In units of the reference power, 80 dB is the power $$10^8$$ and 70 dB is $$10^7$$.

(a) $$10 \log_{10}(2 \cdot 10^8) = 80 + 10 \log_{10} 2 \approx 80 + 3.0 = 83$$ dB.

(b) 90 dB is the power $$10^9$$, ten times $$10^8$$: ten machines.

(c) $$10 \log_{10}(10^8 + 10^7) = 10 \log_{10}(1.1 \cdot 10^8) = 80 + 10 \log_{10} 1.1 \approx 80.4$$ dB. The quieter machine adds four tenths of a decibel.

(d) Ten machines give 90 dB. Five give $$80 + 10 \log_{10} 5 \approx 87.0$$ dB. The level falls by 3 dB.

**Check.** Halving the power must always take away $$10 \log_{10} 2 \approx 3.0$$ dB, whatever the level. That is (a) read backwards, and it is (d).

**Answer:** (a) 83 dB, not 160. (b) Ten. (c) About 80.4 dB. (d) By 3 dB. To make a hall with many machines much quieter, nearly all of them have to go, or the loudest one has to.

</details>

**20.** In a long novel the most frequent word occurs 14,000 times. Suppose the counts follow the rule that the word of rank r occurs $$14{,}000 / r$$ times, where rank 1 is the most frequent word. (a) How often do the words of rank 10 and rank 500 occur? (b) A word occurs 35 times. What is its rank? (c) What does a plot of the count against the rank look like on log-log axes? (d) In a second book the plot is a straight line with the slope −1.1, and its most frequent word also occurs 14,000 times. How often does the word of rank 500 occur there?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The count is a constant divided by the rank: a power law with the exponent −1. On log-log axes a power law is a straight line, and its slope is the exponent.

(a) $$14{,}000/10 = 1{,}400$$ and $$14{,}000/500 = 28$$.

(b) $$14{,}000/r = 35$$, so $$r = 400$$.

(c) A straight line with the slope −1: it falls one decade for each decade to the right, from 14,000 at rank 1.

(d) The count is $$14{,}000 \cdot r^{-1.1}$$. For $$r = 500$$: $$500^{1.1} = e^{\,1.1 \cdot \ln 500} = e^{\,1.1 \cdot 6.2146} = e^{\,6.836} \approx 931$$, and $$14{,}000/931 \approx 15$$.

**Check.** In (d) the extra exponent of 0.1 must cost a factor of $$500^{0.1} \approx 1.86$$ at rank 500, and $$28/1.86 \approx 15$$.

**Answer:** (a) 1,400 and 28 times. (b) Rank 400. (c) A straight line with the slope −1. (d) About 15 times. A change of a tenth in the exponent, hard to see in the slope of the line, halves the count far out.

</details>

**21.** A company pays 1,000 a month for a service, and the bill grows by 5% every month. The budget for it is 3,000 this month and is raised by 200 every month. (a) Write both as functions of the month t, with $$t = 0$$ for this month. (b) In which month is the bill larger than the budget for the first time? (c) Can the equation "bill equals budget" be solved for t with logarithms?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** One quantity is multiplied each month, the other gains a fixed amount: an exponential against a linear function. The unknown sits in an exponent and outside it at once, and no rearrangement separates the two. Bracket the answer.

(a) Bill: $$B(t) = 1{,}000 \cdot 1.05^t$$. Budget: $$G(t) = 3{,}000 + 200t$$.

(b) Try months and compare.

| t | 40 | 50 | 52 | 53 | 54 | 60 |
| --- | --- | --- | --- | --- | --- | --- |
| bill | 7,040 | 11,467 | 12,643 | 13,275 | 13,939 | 18,679 |
| budget | 11,000 | 13,000 | 13,400 | 13,600 | 13,800 | 15,000 |

At $$t = 53$$ the bill is below the budget, and at $$t = 54$$ it is above. The first month is $$t = 54$$.

(c) No. Taking the logarithm of both sides gives $$\ln 1{,}000 + t \ln 1.05 = \ln(3{,}000 + 200t)$$, and t is still inside a logarithm on the right. Lesson 4.5 called this the case where no rearrangement works.

**Check.** The bill doubles every $$\ln 2 / \ln 1.05 \approx 14.2$$ months. From 1,000 to about 14,000 is a little under four doublings, about 54 months. And there is no earlier crossing. A curve that bends upward can cross a straight line at most twice. The bill starts below the budget and ends above it for good, so it crosses once.

**Answer:** (a) $$B(t) = 1{,}000 \cdot 1.05^t$$ and $$G(t) = 3{,}000 + 200t$$. (b) In month 54, four and a half years from now. (c) No, only by trying values. Growth of 5% a month overtakes any budget that is raised by a fixed amount. The only question is when.

</details>

**22.** Channel A has 500 subscribers and doubles every 3 months. Channel B has 8,000 subscribers and doubles every 5 months. (a) When does A catch up with B? (b) How many subscribers does each have then? (c) By what factor is A ahead one year later?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two exponentials with different doubling times. Their quotient is again an exponential, so "when are they equal" is one equation with the unknown in an exponent.

(a) $$500 \cdot 2^{t/3} = 8{,}000 \cdot 2^{t/5}$$. Divide: $$2^{\,t/3 - t/5} = 16 = 2^4$$. The exponents must agree: $$\tfrac{t}{3} - \tfrac{t}{5} = \tfrac{2t}{15} = 4$$, so $$t = 30$$ months.

(b) A: $$500 \cdot 2^{10} = 512{,}000$$. B: $$8{,}000 \cdot 2^{6} = 512{,}000$$.

(c) The quotient A to B is $$2^{2t/15}$$ divided by 16. Twelve months after month 30 it has grown by the factor $$2^{2 \cdot 12/15} = 2^{1.6} \approx 3.03$$.

**Check.** At the start B is 16 times as large, which is 4 doublings. Every 15 months A doubles 5 times and B doubles 3 times, so A gains 2 doublings on B. Four doublings take 30 months.

**Answer:** (a) After 30 months. (b) 512,000 each. (c) A is about 3 times as large.

</details>

**23.** (a) Show that $$\log_a b \cdot \log_b a = 1$$ for all positive a and b other than 1. (b) Find, without a calculator, the product $$\log_2 3 \cdot \log_3 4 \cdot \log_4 5 \cdots \log_{15} 16$$, which has fourteen factors.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Logarithms to many different bases in one expression. The change of base formula writes all of them with one base, and then something cancels.

(a) By the change of base formula, $$\log_a b = \dfrac{\ln b}{\ln a}$$ and $$\log_b a = \dfrac{\ln a}{\ln b}$$. Neither bottom is zero, because a and b are not 1. The product is

$$\frac{\ln b}{\ln a} \cdot \frac{\ln a}{\ln b} = 1$$

(b) Write every factor the same way.

$$\frac{\ln 3}{\ln 2} \cdot \frac{\ln 4}{\ln 3} \cdot \frac{\ln 5}{\ln 4} \cdots \frac{\ln 16}{\ln 15}$$

Each top cancels against the bottom of the next factor. What is left is the first bottom and the last top: $$\dfrac{\ln 16}{\ln 2} = \log_2 16 = 4$$.

**Check.** Try the first two factors with numbers. $$\log_2 3 \approx 1.585$$ and $$\log_3 4 \approx 1.262$$, with the product 2.000, which is $$\log_2 4$$. The chain does shorten as claimed.

**Answer:** (a) Shown. (b) 4. In words: 2 to the power of the first factor is 3, that to the power of the second factor is 4, and so on up to 16. Powers of powers multiply, so 2 to the power of the whole product is 16, and the product is 4.

</details>

**24.** A ball is dropped from 2 metres onto a hard floor. After each bounce it rises to 75% of the height it fell from. (a) Write the height $$h_n$$ that it reaches after the n-th bounce. (b) After which bounce does it rise less than 1 centimetre for the first time? (c) The heights are plotted against n with a log axis for the height. What does the plot look like, and how many bounces does one decade take? (d) The time that the ball spends in the air between two bounces goes with the square root of the height it reaches. By what factor does this time change from bounce to bounce, and after how many bounces has it halved? (e) According to the model, is there a last bounce?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "75% of the height it fell from" is a constant factor per bounce: an exponential in n. Part (b) asks for an exponent. Part (c) is a semi-log plot. Part (d) puts a power law, the square root, on top of an exponential. Part (e) asks what an exponential decay can never do.

(a) $$h_n = 2 \cdot 0.75^n$$ metres.

(b) $$2 \cdot 0.75^n < 0.01$$ means $$0.75^n < 0.005$$. Take logarithms. Dividing by $$\ln 0.75$$, which is negative, turns the inequality round.

$$n > \frac{\ln 0.005}{\ln 0.75} = \frac{-5.298}{-0.2877} \approx 18.4$$

So after the 19th bounce.

(c) A straight line that falls, with the slope $$\log_{10} 0.75 \approx -0.125$$ decades per bounce. One decade takes $$1/0.125 = 8$$ bounces.

(d) The square root of an exponential is an exponential: $$\sqrt{0.75^n} = \left(\sqrt{0.75}\right)^n$$. The factor per bounce is $$\sqrt{0.75} \approx 0.866$$. The time halves after $$\ln 0.5 / \ln 0.866 \approx 4.8$$ bounces, twice as many as the 2.4 bounces in which the height halves.

(e) No. $$0.75^n$$ is positive for every n, so there is always a next bounce. The model has no last bounce. A real ball stops because the model stops being true for very small heights.

**Check.** (b): $$h_{18} = 2 \cdot 0.75^{18} \approx 0.0113$$ m, still above 1 cm, and $$h_{19} \approx 0.0085$$ m, below. (c): eight bounces give $$0.75^8 \approx 0.100$$, one decade. (d): the square root halves the exponent, so on the semi-log plot the line for the times has half the slope, and halving takes twice as long.

**Answer:** (a) $$h_n = 2 \cdot 0.75^n$$. (b) After the 19th bounce. (c) A falling straight line, one decade every 8 bounces. (d) By the factor 0.866, halving every 4.8 bounces. (e) Not in the model. There are infinitely many bounces, and each takes less time than the one before. Whether infinitely many shrinking times can add up to a finite time is a question for Stage 5.

</details>

## After the twenty-four

Mark each problem: the answer agrees, and you could defend every step. Then sort your misses.

- **You took the wrong family.** Most often an amount was added where a factor multiplies (problems 1, 8, 13 and 17), or a power law was taken for an exponential (problems 9 and 11). Read the "Recognise it" lines of the misses again, and do those problems afresh in a week.
- **You treated a logarithm like an ordinary number.** Levels, magnitudes and pH values do not add or average like amounts (problems 6, 14 and 19), and a sum of logarithms is the logarithm of a product (problems 2 and 16).
- **You kept a candidate that the equation does not allow, or looked for one that does not exist.** Problems 7, 16 and 21. Steps 6 to 8 of [lesson 4.5](/math/exponentials-and-logarithms/exponential-and-logarithmic-equations/) are the place to read again.
- **You read a plot without reading its axes.** Problems 5, 11 and 20. Steps 1 and 2 of [lesson 4.7](/math/exponentials-and-logarithms/log-scales/) are the place to read again.
- **You answered a question about "ever" with a number.** Problems 1 and 13 each have a part whose answer is "never", and in problem 24 there is no last bounce.

<details class="check" markdown="1">
<summary>Which lessons each problem draws on</summary>

| Problems | Lesson |
| --- | --- |
| 1, 8, 12, 13, 17, 18, 22, 24 | [Exponential Growth and Decay](/math/exponentials-and-logarithms/exponential-growth-and-decay/) |
| 4, 10 | [The Number e](/math/exponentials-and-logarithms/the-number-e/) |
| 1, 2, 6, 12, 14, 18 | [Logarithms](/math/exponentials-and-logarithms/logarithms/) |
| 2, 14, 16, 19, 23 | [Laws of Logarithms](/math/exponentials-and-logarithms/laws-of-logarithms/) |
| 7, 13, 16, 17, 21, 22 | [Exponential and Logarithmic Equations](/math/exponentials-and-logarithms/exponential-and-logarithmic-equations/) |
| 3, 9, 15, 20, 24 | [Power Laws and Scaling](/math/exponentials-and-logarithms/power-laws-and-scaling/) |
| 5, 9, 11, 12, 20, 24 | [Log Scales](/math/exponentials-and-logarithms/log-scales/) |

Several problems appear more than once, because they need two or three lessons at once.

</details>

With 19 or more right you are ready for the [paper lab](/math/exponentials-and-logarithms/paper-lab/) of this stage.
