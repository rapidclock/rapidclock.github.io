---
title: "Paper Lab 4: Two Straight Lines. Moore 1965 and Faloutsos 1999"
description: "Gordon Moore drew five points on a log axis and a dashed line ten years past them. Three brothers drew the Internet on log-log paper and read power laws from the lines. You read both sets of plots, rebuild the numbers in the text from them, find the entries that cannot be rebuilt, and judge what each line could promise."
kind: practice
level: Beginner
time: 4 h
math: true
prereqs:
  - /math/exponentials-and-logarithms/mixed-practice/
next:
  - /math/advanced-algebra/
---

The first paper lab rebuilt numbers, the second an argument and the third a fit. This one reads plots. Each of the two papers rests on a straight line drawn on a logarithmic axis. The first line says that something doubles every year. The other lines say that the Internet obeys power laws. Every tool is from this stage: growth by a factor, the logarithm as the exponent you are looking for, equations with the unknown in the exponent, power laws, and above all [lesson 4.7](/math/exponentials-and-logarithms/log-scales/) on what a log axis shows and what it hides.

The lab is long, because it holds two papers. Moore's is Parts 1 to 4 and makes a good first sitting. The Internet paper is Parts 5 to 10.

## The papers

- Gordon E. Moore, "Cramming More Components onto Integrated Circuits", Electronics, volume 38, number 8, 19 April 1965, pages 114 to 117. This lab reads the reprint in the Proceedings of the IEEE, volume 86, number 1, January 1998, pages 82 to 85.
- Michalis Faloutsos, Petros Faloutsos and Christos Faloutsos, "On Power-Law Relationships of the Internet Topology", Proceedings of the ACM SIGCOMM conference of 1999, printed in Computer Communication Review, volume 29, number 4, pages 251 to 262.

Moore's article has four pages and three figures, one of them a cartoon. The Internet paper has twelve pages, eleven figures and eight tables. A sentence in quotation marks, or a quoted block, is the authors' own. Everything else is this page's wording, and the figures on this page are redrawn from the print.

A few terms need a translation.

- An **integrated circuit** is a whole electronic circuit made on one small piece of silicon. In 1965 that was new. A **component** is one part of such a circuit: a transistor, a resistor, a diode or a capacitor.
- A **graph** is a set of points, called **nodes**, some pairs of which are joined by lines, called **edges**.
- A **domain**, or autonomous system, is a network under one administration: an Internet provider, a university, a company. In the graphs of the second paper every node is one domain, and an edge joins two domains that pass traffic to each other directly.
- The **outdegree** of a node is the number of edges that end at it. For a domain it is the number of other domains it is connected to.
- A **hop** is one step along an edge.

## The question

Both papers have the problem that opened lesson 4.7. Their numbers stretch over many factors of ten, and a plain axis would show the largest ones and press the rest flat against the bottom. Both draw on log axes, both see straight lines, and both conclude something from the lines that reaches beyond the data.

In the words of this stage, Moore claims an exponential function of time, read from a plot with one log axis. The Faloutsos brothers claim power laws, read from plots with two log axes. The lab asks of every line the questions of lesson 4.7. What do the axes show? What does the slope mean? Which numbers in the text follow from it? What does the line hide, and how far may it be carried?

## Part 1: Moore's line

In 1965 Gordon Moore was the director of research at Fairchild Semiconductor, and the magazine Electronics asked him what the next ten years would bring. The line under the title of his article gives the answer:

> With unit cost falling as the number of components per circuit rises, by 1975 economics may dictate squeezing as many as 65 000 components on a single silicon chip.

The number rests on the third figure of the article and on four sentences about it.

{% include figure.html name="lab4-moore-line" caption="Moore's third figure, redrawn. The heights of the five points are read from the print to about a tenth of a unit: 0, 2.8, 4.2, 4.9 and 6.0." %}

> The complexity for minimum component costs has increased at a rate of roughly a factor of two per year (see graph). Certainly over the short term this rate can be expected to continue, if not to increase. Over the longer term, the rate of increase is a bit more uncertain, although there is no reason to believe it will not remain nearly constant for at least ten years. That means by 1975, the number of components per integrated circuit for minimum cost will be 65 000.

**1.** Read the axis before the line. (a) What does one step up on the vertical axis mean for the number of components? Which numbers of components stand at the heights 0, 6 and 16? (b) Make a table of the five points: the year, the height, the number of components. (c) At which heights do 50, 1,000 and 65,000 components lie? (d) Suppose the figure were drawn on a plain axis that is 16 cm tall, with 65,536 components at the top. How high above the bottom would the point of 1965 lie?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The axis shows the logarithm to base 2 of the number. One step up is one more factor of 2: the number doubles. The height k stands for $$2^k$$ components, so 0 is 1 component, 6 is 64 and 16 is 65,536. This is an axis of the kind in Step 6 of [lesson 4.7](/math/exponentials-and-logarithms/log-scales/): its marks show the logarithm and not the number.

(b) Each number is $$2^{\text{height}}$$.

| Year | Height | Components |
| --- | --- | --- |
| 1959 | 0 | 1 |
| 1962 | 2.8 | 7 |
| 1963 | 4.2 | 18 |
| 1964 | 4.9 | 30 |
| 1965 | 6.0 | 64 |

For example $$2^{4.2} = 16 \times 2^{0.2} \approx 16 \times 1.149 \approx 18.4$$. The first point stands for a single component.

(c) The height is the logarithm to base 2, and a calculator reaches it through $$\log_2 x = \frac{\ln x}{\ln 2}$$.

$$\begin{aligned} &\log_2 50 = \frac{3.912}{0.6931} \approx 5.64 \\[4pt] &\log_2 1000 \approx 9.97 \\[4pt] &\log_2 65{,}000 \approx 15.99 \end{aligned}$$

(d) The height on a plain axis is in proportion to the number: $$\frac{64}{65{,}536} \times 16 \text{ cm} \approx 0.016$$ cm, which is 0.16 mm. That is thinner than the printed line. All five measured points would lie on the bottom of the frame, and the figure would show nothing but the forecast.

**Check.** $$2^{10} = 1024$$, so 1,000 must lie just under the height 10, and 9.97 does. $$2^6 = 64$$ and $$2^5 = 32$$, so 50 must lie between 5 and 6, and 5.64 does.

**Answer:** (a) One step doubles the number, and the heights 0, 6 and 16 are 1, 64 and 65,536 components. (b) 1, 7, 18, 30 and 64 components. (c) 5.64, 9.97 and 15.99. (d) 0.16 mm.

</details>

**2.** Now the slope. (a) Give the slope from the first point to the last, in steps a year, and say in words what it means. (b) Write the straight line through the first and the last point as a formula for the number of components N in the year t. (c) Moore writes "roughly a factor of two per year". Compute the yearly factor on each of the four solid stretches. Which stretch is furthest from 2? (d) By the line, how long does a factor of 10 take, and how long a factor of 1,000?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) From 0 in 1959 to 6 in 1965 is 6 steps in 6 years: 1 step a year. One step is one doubling, so the number of components doubles every year.

(b) The number starts at 1 in 1959 and doubles once a year.

$$N(t) = 2^{\,t - 1959}$$

(c) On each stretch, the steps a year are the rise divided by the years, and the yearly factor is 2 to that power.

| Stretch | Rise | Years | Steps a year | Yearly factor |
| --- | --- | --- | --- | --- |
| 1959 to 1962 | 2.8 | 3 | 0.93 | 1.91 |
| 1962 to 1963 | 1.4 | 1 | 1.4 | 2.64 |
| 1963 to 1964 | 0.7 | 1 | 0.7 | 1.62 |
| 1964 to 1965 | 1.1 | 1 | 1.1 | 2.14 |

The stretch from 1962 to 1963 is furthest off, with a factor of 2.64. "Roughly" covers yearly factors from 1.6 to 2.6. The straight line through the first and the last point evens them out.

(d) A factor of 10 needs $$\log_2 10 = \frac{\ln 10}{\ln 2} \approx 3.32$$ doublings, so 3.32 years. A factor of 1,000 needs three times that, 9.97 years.

**Check.** Ten doublings are $$2^{10} = 1024$$, a little more than 1,000, so a little less than ten years is right. This is worth keeping in the head: ten doublings are about a thousand.

**Answer:** (a) 1 step a year: a doubling every year. (b) $$N(t) = 2^{\,t-1959}$$. (c) 1.91, 2.64, 1.62 and 2.14, with 1962 to 1963 furthest off. (d) 3.32 years and 9.97 years.

</details>

## Part 2: Rebuild the 65,000

A number in a paper comes from somewhere. Rebuilding it means finding the starting value and the rule that give it.

**3.** (a) Rebuild Moore's 65,000 from the dashed line. (b) Two paragraphs earlier Moore writes of the lowest cost per component: "At present, it is reached when 50 components are used per circuit." Start from 50 components in 1965, double every year, and give the number for 1975. (c) Which of the two results did Moore print? By how many percent does 65,000 differ from each? (d) What does that tell you about the figure and the text of this article?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The dashed line reaches the height 16 in 1975, and $$2^{16} = 65{,}536$$. The same follows from the last point: 64 components in 1965 and ten doublings give $$64 \times 2^{10} = 64 \times 1024 = 65{,}536$$. Cut off after two figures, that is 65,000. (Rounded it would be 66,000.)

(b) $$50 \times 2^{10} = 50 \times 1024 = 51{,}200$$.

(c) He printed the result of the line. 65,000 is 0.8% below 65,536, which is only the digits that were cut off. It is 27% above 51,200, which is not.

(d) The forecast was read from the figure, where the point of 1965 sits at the height 6, which is 64 components. The text gives the same quantity as 50. The two differ by a factor of 1.28, about a third of a doubling. Neither is wrong: both are rough readings of where the cost is lowest, and Part 3 shows how flat that lowest point is. But the forecast of 65,000 inherits the 64 and not the 50.

**Check.** $$\frac{65{,}000}{51{,}200} \approx 1.27$$ and $$\frac{64}{50} = 1.28$$. The gap between the two forecasts is the gap between the two starting values, carried through ten doublings unchanged. A factor at the start stays a factor at the end.

**Answer:** (a) $$2^{16} = 65{,}536$$. (b) 51,200. (c) The line's: 65,000 is 0.8% from 65,536 and 27% from 51,200. (d) The figure starts from 64 and the text from 50, and the forecast follows the figure.

</details>

Moore then asks whether so many components fit on a chip at all.

> With the dimensional tolerances already being employed in integrated circuits, isolated high-performance transistors can be built on centers two-thousandths of an inch apart. Such a two-mil square can also contain several kilohms of resistance or a few diodes. This allows at least 500 components per linear inch or a quarter million per square inch. Thus, 65 000 components need occupy only about one-fourth a square inch.

A mil is a thousandth of an inch.

**4.** (a) Check the three numbers of the last two sentences. (b) Suppose the area of a chip stays the same and only the spacing s between components shrinks. The number of components is then a power law in s. Give the exponent. By what factor must the spacing change every year for the number to double every year? (c) Carry the line ten years further, to $$2^{26}$$ components in 1985. Which spacing would put them on the same area as the 65,536 at two mils? Give it in mils and in micrometres. An inch is 25.4 mm.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) One component every 0.002 inch gives $$\frac{1}{0.002} = 500$$ components along an inch. A square inch then holds $$500^2 = 250{,}000$$, a quarter of a million. And 65,000 components need $$\frac{65{,}000}{250{,}000} = 0.26$$ square inch, about one-fourth. All three hold.

(b) Along one inch lie $$\frac{1}{s}$$ components, so on a fixed area the number goes as

$$N \propto \frac{1}{s^2} = s^{-2}$$

a power law with the exponent −2. To double N, the spacing must be divided by $$\sqrt 2$$, because $$\left(\frac{s}{\sqrt 2}\right)^{-2} = 2 s^{-2}$$. The spacing is multiplied by $$\frac{1}{\sqrt 2} \approx 0.707$$ every year: it shrinks by 29% a year.

(c) $$\frac{2^{26}}{2^{16}} = 2^{10} = 1024$$ times as many components on the same area need a spacing that is smaller by the factor $$\sqrt{1024} = 32$$.

$$\frac{2 \text{ mil}}{32} = 0.0625 \text{ mil}$$

Two mils are $$0.002 \times 25.4 \text{ mm} = 0.0508$$ mm, which is 50.8 micrometres. A thirty-second of that is about 1.6 micrometres.

**Check.** At 0.0625 mil there are $$\frac{1}{0.0000625} = 16{,}000$$ components along an inch and $$16{,}000^2 = 256$$ million on a square inch. The area of the 65,536 was $$\frac{65{,}536}{250{,}000} \approx 0.262$$ square inch, and $$0.262 \times 256 \text{ million} \approx 67.1$$ million. $$2^{26} = 67{,}108{,}864$$. It agrees.

**Answer:** (a) 500 an inch, 250,000 a square inch and 0.26 square inch: all correct. (b) Exponent −2, and the spacing must shrink by the factor 0.707 a year, which is 29%. (c) 0.0625 mil, about 1.6 micrometres.

</details>

## Part 3: The cost curves

Why should the number of components on a chip grow at all? Moore's answer is money, and his first figure shows it.

{% include figure.html name="lab4-moore-costs" caption="Moore's first figure, redrawn: the cost of making one component against the number of components on the circuit, for three years." %}

> For simple circuits, the cost per component is nearly inversely proportional to the number of components, the result of the equivalent piece of semiconductor in the equivalent package containing more components. But as components are added, decreased yields more than compensate for the increased complexity, tending to raise the cost per component. Thus there is a minimum cost at any given time in the evolution of the technology. At present, it is reached when 50 components are used per circuit. But the minimum is rising rapidly while the entire cost curve is falling (see graph). If we look ahead five years, a plot of costs suggests that the minimum cost per component might be expected in circuits with about 1000 components per circuit (providing such circuit functions can be produced in moderate quantities). In 1970, the manufacturing cost per component can be expected to be only a tenth of the present cost.

The yield is the share of the circuits made that work. A larger circuit has more places where a fault can spoil it.

**5.** (a) "Nearly inversely proportional": which slope must the left part of a curve have on this paper? The curve of 1970 passes through about 1,100 at 3 components and about 350 at 10 components. Compute its slope there. (b) Read the lowest point of each curve: the number of components and the cost. (c) Check three statements of the text against your readings: the 50 components "at present", the "about 1000" five years on, and the cost that is "only a tenth of the present cost". (d) Multiply out the cost of one whole circuit at the lowest point of 1965 and of 1970. What do you find?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Inversely proportional means cost $$\propto n^{-1}$$, a power law with the exponent −1. On log-log paper with equal decades that is a straight line with the slope −1: it falls one decade for every decade to the right. Between the two points,

$$\begin{aligned} &\text{slope} = \frac{\log 350 - \log 1100}{\log 10 - \log 3} \\[4pt] &\quad = \frac{2.544 - 3.041}{1 - 0.477} = \frac{-0.497}{0.523} \approx -0.95 \end{aligned}$$

That is "nearly" −1. Further right the curve bends away from the line, flattens and turns up.

(b) The dots sit at about these values.

| Curve | Components | Cost of one component |
| --- | --- | --- |
| 1962 | 11 | 9,000 |
| 1965 | 50 | 600 |
| 1970 | 1,000 | 32 |

The costs are read between the marks of a log axis, as in Step 2 of lesson 4.7. The dot of 1970 lies halfway between 10 and 100, and halfway on a log axis is $$\sqrt{10 \times 100} \approx 32$$.

(c) The 50 and the 1,000 agree with the dots. The cost does not: $$\frac{600}{32} \approx 19$$, so the figure shows a cost of about a twentieth, where the text says a tenth. On the axis the two dots are $$\log \frac{600}{32} \approx 1.27$$ decades apart, and a tenth would be exactly one decade. The difference is a quarter of a decade and plain to see on the print. The figure is a sketch with a "relative" cost axis, and the text is a round number. A reader who needs the factor has to say which of the two is meant.

(d) A whole circuit costs the number of components times the cost of one.

$$\begin{aligned} &1965: \quad 50 \times 600 = 30{,}000 \\[4pt] &1970: \quad 1000 \times 32 = 32{,}000 \end{aligned}$$

The two are nearly equal. By the figure, the circuit that is cheapest per component costs about the same in 1970 as in 1965 and holds twenty times as much. That is the argument of the article in one line.

**Check.** For the slope: a true inverse proportion from 1,100 at 3 components would give $$1100 \times \frac{3}{10} = 330$$ at 10 components. The curve shows 350, a little more, so the slope is a little flatter than −1. That fits −0.95.

**Answer:** (a) The slope −1, and the curve of 1970 has about −0.95 between 3 and 10 components. (b) About 11 and 9,000, 50 and 600, 1,000 and 32. (c) The 50 and the 1,000 agree. The figure shows a twentieth of the cost where the text says a tenth. (d) 30,000 and 32,000: the same cost for twenty times the circuit.

</details>

The vertical axis of the third figure says "components per integrated function", and the text says more exactly which number is meant: the complexity "for minimum component costs". That is the lowest point of a cost curve. So the first figure holds three more points for the third.

**6.** (a) Give the heights of the three lowest points on the axis of the third figure. (b) Compare each with the third figure in the same year: the plotted point of 1962, the plotted point of 1965 and the dashed line in 1970. Give each difference in steps and as a factor. (c) Compute the doubling time from the cost curves alone: from 1962 to 1965, and from 1965 to 1970. (d) Carry the growth of 1965 to 1970 on to 1975, starting from the 50 components of 1965. Compare with 65,000.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\log_2 11 \approx 3.46$$, $$\log_2 50 \approx 5.64$$ and $$\log_2 1000 \approx 9.97$$.

{% include figure.html name="lab4-moore-both" caption="The lowest points of the three cost curves, entered in the third figure as rings." %}

(b) The line of the third figure stands at $$t - 1959$$, which is 11 in 1970.

| Year | Cost curve | Third figure | Difference | Factor |
| --- | --- | --- | --- | --- |
| 1962 | 3.46 | 2.8 | +0.66 | 1.6 above |
| 1965 | 5.64 | 6.0 | −0.36 | 1.28 below |
| 1970 | 9.97 | 11 | −1.03 | 2.0 below |

A difference of d steps is a factor of $$2^d$$: $$2^{0.66} \approx 1.6$$ and $$2^{1.03} \approx 2.0$$.

(c) The doubling time is the number of years divided by the number of doublings.

$$1962 \text{ to } 1965: \quad \frac{3}{\log_2 \frac{50}{11}} = \frac{3}{2.18} \approx 1.37 \text{ years}$$

$$1965 \text{ to } 1970: \quad \frac{5}{\log_2 20} = \frac{5}{4.32} \approx 1.16 \text{ years}$$

(d) From 1965 to 1970 the number grows by the factor 20. Another five years at the same rate multiply by 20 again.

$$50 \times 20 \times 20 = 20{,}000$$

That is less than a third of 65,000. The two figures of one article, each carried to 1975, differ by the factor 3.3.

**Check.** With a doubling time of 1.16 years, ten years hold $$\frac{10}{1.16} \approx 8.6$$ doublings, and $$50 \times 2^{8.6} \approx 50 \times 390 \approx 19{,}500$$. That agrees with 20,000 within the rounding of 1.16.

**Answer:** (a) 3.46, 5.64 and 9.97. (b) The rings lie 0.66 steps above, 0.36 below and 1.03 below the third figure: factors of 1.6, 1.28 and 2.0. (c) 1.37 years and 1.16 years. (d) 20,000, against 65,000 from the line.

</details>

"Roughly a factor of two per year" therefore covers doubling times from 1.0 to 1.4 years inside the article itself. Such a difference grows with the years. A doubling time of 1.16 years in place of 1.0 is a factor of 1.8 after six years and a factor of 2.6 after ten. With 1.37 years it is a factor of 3.1 after six years and a factor of 6.5 after ten.

## Part 4: How far the line holds

**7.** (a) How many doublings and how many years do the five points span? How many does the dashed part add? By which factor does the forecast for 1975 exceed the last measured point? (b) Read Moore's four sentences under the figure again. Which words limit his claim? (c) Give the number of components in 1975 for a start of 64 in 1965 and a doubling time of 1 year, of 1.16 years and of 2 years. (d) In 1975 Moore spoke about his line again and corrected the slope for the years to come: a doubling about every two years. A processor of 1971, the Intel 4004, held about 2,300 transistors. A processor of 2020, the Apple M1, held about 16 thousand million. Compute the doubling time between the two. Then compute what the line of 1965, $$N = 2^{\,t-1959}$$, gives for 2020, and by which factor it misses.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The points span 6 doublings in 6 years, from 1 component to 64. The dashed part adds 10 doublings in 10 years. The forecast is $$2^{10} = 1024$$ times the last measured point. The extrapolated part of the line is longer than the measured part, in years and in doublings.

(b) "Roughly" a factor of two. "Over the short term" the rate continues. "Over the longer term" it is "a bit more uncertain". "No reason to believe it will not remain nearly constant" is weaker than "it will". And "at least ten years" sets the range of the claim. Moore claims a rough rate for ten years. He does not claim a law.

(c) The number is $$64 \times 2^{10/T}$$ for the doubling time T.

| Doubling time | Doublings in 10 years | Components in 1975 |
| --- | --- | --- |
| 1 year | 10 | 65,536 |
| 1.16 years | 8.6 | about 25,000 |
| 2 years | 5 | 2,048 |

A doubling time that is 16% longer gives less than half as many. A doubling time that is twice as long divides the result by 32. On a log axis the three lines leave the point of 1965 at slightly different angles, and ten years out they are 1.4 and 5 doublings apart.

(d) From 2,300 to 16 thousand million is a factor of $$\frac{1.6 \times 10^{10}}{2300} \approx 6.96 \times 10^6$$.

$$\begin{aligned} \log_2 \left(6.96 \times 10^6\right) &= \frac{\ln \left(6.96 \times 10^6\right)}{\ln 2} \\[4pt] &= \frac{15.76}{0.6931} \\[4pt] &\approx 22.7 \end{aligned}$$

That many doublings took the 49 years from 1971 to 2020.

$$\text{doubling time} = \frac{49}{22.7} \approx 2.2 \text{ years}$$

That is close to Moore's corrected slope of 1975, and it held for half a century. The line of 1965 gives for 2020

$$2^{2020 - 1959} = 2^{61} \approx 2.3 \times 10^{18}$$

and misses the 16 thousand million by the factor $$\frac{2.3 \times 10^{18}}{1.6 \times 10^{10}} \approx 1.4 \times 10^8$$. In doublings: $$\log_2 \left(1.6 \times 10^{10}\right) \approx 33.9$$, so the chip of 2020 stands at the height 34 where the old line stands at 61. Twenty-seven doublings are missing.

One caution belongs here. The transistors of a processor are not the quantity on Moore's axis, which is the number of components at the lowest cost per component. The comparison shows the size of the effect of a slope, and not an error of Moore's. He had vouched for ten years, not for fifty-five.

**Check.** $$2^{27} \approx 1.34 \times 10^8$$, which is the factor $$1.4 \times 10^8$$ within rounding. And for the doubling time: $$2{,}300 \times 2^{22.7} \approx 2{,}300 \times 6.8 \times 10^6 \approx 1.6 \times 10^{10}$$.

**Answer:** (a) 6 doublings in 6 years measured, 10 doublings in 10 years added, a factor of 1,024 beyond the last point. (b) "Roughly", "short term", "a bit more uncertain", "no reason to believe it will not", "nearly constant", "at least ten years". (c) 65,536, about 25,000, and 2,048. (d) About 2.2 years. The old line gives $$2.3 \times 10^{18}$$, too many by a factor of about $$1.4 \times 10^8$$, which is 27 doublings.

</details>

The lesson of Moore's half is about slopes on a log axis. Doubling times of 1.0, 1.16 and 1.37 years can all be called "roughly a factor of two per year", and on the log axis they are lines at slightly different angles. Carried beyond the data, each small difference in slope becomes a factor, and the factor grows with every year.

## Part 5: The Internet as a graph

The second paper is thirty-four years younger, and its subject is the map of the Internet. Its abstract begins:

> Despite the apparent randomness of the Internet, we discover some surprisingly simple power-laws of the Internet topology. These power-laws hold for three snapshots of the Internet, between November 1997 and December 1998, despite a 45% growth of its size during that period. We show that our power-laws fit the real data very well resulting in correlation coefficients of 96% or higher.

And it says what it means by a power law, in the words of [lesson 4.6](/math/exponentials-and-logarithms/power-laws-and-scaling/):

> Power-laws are expressions of the form $$y \propto x^a$$, where a is a constant, x and y are the measures of interest, and $$\propto$$ stands for "proportional to".

The data are three graphs of the Internet at the level of domains. This table joins the paper's list of its datasets with the largest outdegrees of its Table 6.

| Snapshot | Nodes N | Edges E | Average outdegree | Largest outdegree |
| --- | --- | --- | --- | --- |
| Int-11-97, November 1997 | 3,015 | 5,156 | 3.42 | 590 |
| Int-04-98, April 1998 | 3,530 | 6,432 | 3.65 | 745 |
| Int-12-98, December 1998 | 4,389 | 8,256 | 3.76 | 979 |

So the Internet of December 1998 was, on this map, 4,389 networks with 8,256 connections between them. One of the networks was connected to 979 others.

**8.** Check the table before you use it. (a) The paper defines the average outdegree as $$\frac{2E}{N}$$. Why the 2? Compute it for the three snapshots. (b) Check the "45% growth". (c) Take the 13 months from the first snapshot to the last. If the growth is exponential, what is the monthly rate, and what is the doubling time? If it is linear, how many nodes are added a month? (d) The middle snapshot lies 5 months after the first. What does each of the two families predict for it, and which is closer? (e) The paper takes the 13 months as one year and looks three years ahead from December 1998 in both ways: 1,374 more nodes every year, or 45% more every year. Compute both.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Every edge has two ends, and each end is counted in the outdegree of one node. The outdegrees of all nodes add up to 2E, and the average is that sum divided by N.

$$\begin{aligned} &\frac{2 \times 5156}{3015} \approx 3.420 \\[4pt] &\frac{2 \times 6432}{3530} \approx 3.644 \\[4pt] &\frac{2 \times 8256}{4389} \approx 3.762 \end{aligned}$$

The first and the third agree with the table. The second rounds to 3.64, and the paper prints 3.65. The difference is in the last digit and changes nothing, but it is the first sign that the tables of this paper want checking.

(b) $$\frac{4389}{3015} \approx 1.456$$, a growth of 45.6%. It holds.

(c) Exponential: the monthly factor b satisfies $$b^{13} = 1.456$$.

$$\begin{aligned} b &= 1.456^{1/13} = e^{\ln 1.456 / 13} = e^{0.3755 / 13} \\[4pt] &= e^{0.02888} \approx 1.0293 \end{aligned}$$

That is 2.9% a month. The doubling time is $$\frac{\ln 2}{0.02888} \approx 24$$ months. Linear: $$4389 - 3015 = 1374$$ nodes in 13 months are about 105.7 nodes a month.

(d) Linear: $$3015 + 5 \times 105.7 \approx 3543$$. Exponential: $$3015 \times 1.0293^5 \approx 3015 \times 1.1553 \approx 3483$$. The snapshot has 3,530 nodes. The linear guess is 13 too high and the exponential guess 47 too low. The straight line is closer, but neither miss is large, and one point in the middle of thirteen months cannot decide between two families. The paper does the careful thing and computes its forecasts both ways.

(e) Linear: $$4389 + 3 \times 1374 = 8511$$. Exponential: $$4389 \times 1.45^3 = 4389 \times 3.0486 \approx 13{,}380$$. After three years the two differ by the factor 1.57. These are the last columns of the paper's Tables 4 and 5, which Part 10 rebuilds.

**Check.** For (c): 24 months of doubling time means a factor of $$2^{13/24} = 2^{0.542} \approx 1.456$$ in 13 months. That is the growth of (b).

**Answer:** (a) Each edge is counted at both of its ends. 3.42, 3.64 and 3.76, where the paper prints 3.65 for the second. (b) 45.6%. (c) 2.9% a month with a doubling time of 24 months, or about 106 nodes a month. (d) 3,543 and 3,483 against 3,530: the linear guess is closer, and the point cannot decide. (e) 8,511 and 13,380.

</details>

## Part 6: A fitted line, read from its legend

The first power law is about the best-connected nodes. Sort all nodes by their outdegree, the largest first. The place of a node in this order is its **rank**: the node with the most connections has the rank 1. The paper plots the outdegree against the rank on log-log paper and finds a cloud of points that lies along a straight line.

> **Power-Law 1 (rank exponent)** The outdegree, $$d_v$$, of a node v, is proportional to the rank of the node, $$r_v$$, to the power of a constant, R.

The paper does not print the data points as numbers. It prints the fitted line, in the legend of each plot. For November 1997 the legend reads

```text
exp(6.34763) * x ** ( -0.811392 )
```

where `**` means "to the power of" and x is the rank. The legends of April and December 1998 read `exp(6.62082) * x ** ( -0.821274 )` and `exp(6.16576) * x ** ( -0.74496 )`.

{% include figure.html name="lab4-rank" caption="The three fitted lines of the paper's rank plots, drawn from their legends. The rings are not in the paper's plots as numbers: they are the largest outdegrees of its Table 6." %}

**9.** (a) Write the legend of November 1997 as a formula for the outdegree d at the rank r, with the constant as a plain number. (b) What do the constant and the exponent mean on the plot? (c) Give the outdegree that the line assigns to the ranks 10, 100 and 1,000. (d) Compute the constant of the other two lines. Compare the three constants with the largest outdegrees in the table. For December 1998, give the miss as a factor and as a length on the log axis. (e) What outdegree does the line of November 1997 give to the last node, at the rank 3,015? What is wrong with that number?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$e^{6.34763} \approx 571.1$$, so

$$d = 571.1 \times r^{-0.811}$$

(b) On log-log paper a power law is a straight line. The exponent −0.811 is its slope: the line falls 0.811 decades for every decade to the right. The constant is the value at $$r = 1$$, where the line starts. It is the outdegree that the line gives to the best-connected node.

(c) A step of one decade in the rank multiplies the outdegree by $$10^{-0.8114} \approx 0.1544$$.

| Rank | Outdegree by the line |
| --- | --- |
| 10 | $$571.1 \times 0.1544 \approx 88$$ |
| 100 | $$88.2 \times 0.1544 \approx 13.6$$ |
| 1,000 | $$13.6 \times 0.1544 \approx 2.1$$ |

(d) $$e^{6.62082} \approx 750.6$$ and $$e^{6.16576} \approx 476.2$$.

| Snapshot | Line at rank 1 | Largest outdegree | Line misses by |
| --- | --- | --- | --- |
| November 1997 | 571 | 590 | 3% too low |
| April 1998 | 751 | 745 | 1% too high |
| December 1998 | 476 | 979 | a factor of 2.06 |

In December 1998 the best-connected node has more than twice the outdegree that the line gives it. On the log axis that is $$\log 2.06 \approx 0.31$$ of a decade. On a printed plot where a decade is one centimetre long, the point sits 3 mm above the line. Among four thousand points that is easy to miss, and it is the largest node of the Internet.

(e) $$571.1 \times 3015^{-0.811392}$$. With $$\log 3015 \approx 3.4793$$ the power is $$10^{-0.811392 \times 3.4793} = 10^{-2.8231} \approx 0.001503$$, and the outdegree comes out as 0.86. No node has 0.86 connections. An outdegree is a whole number, and every node on the map has at least one edge. The line is a summary of the cloud and not a list of the data.

**Check.** For (c), directly: $$571.1 \times 1000^{-0.811392} = 571.1 \times 10^{-2.434} \approx 571.1 \times 0.00368 \approx 2.1$$.

**Answer:** (a) $$d = 571.1 \times r^{-0.811}$$. (b) The slope of the line is −0.811, and it starts at 571 for the rank 1. (c) About 88, 13.6 and 2.1. (d) 571, 751 and 476 against 590, 745 and 979. In December 1998 the line misses the largest node by the factor 2.06, which is 0.31 of a decade. (e) 0.86, which no node can have.

</details>

This is Step 7 of lesson 4.7 in a published paper. On a log axis a factor of 2 is a third of a decade, whether it sits at 2 against 1 or at 979 against 476. The correlation coefficient of the December plot is 0.974, the lowest of the three and still well above the 96% of the abstract. A high correlation says that the cloud is narrow compared with its length. It does not say that every point is near the line.

## Part 7: The constant from a condition

A fit by least squares finds two numbers, the slope and the constant. The paper then fixes the constant in a second way, with an argument and without the data.

**10.** The paper's Lemma 1 says: if the outdegree follows Power-Law 1, and if the last node, at the rank N, has the outdegree 1, then $$d_v = \frac{1}{N^R} \, r_v^{\,R}$$. (a) Prove it. (b) Use it to compute the outdegree of the node at the rank 1 for the three snapshots. The paper's Table 8 rounds the rank exponents to −0.81, −0.82 and −0.74. (c) Put the three values for the top node side by side: the fitted line, the lemma, the table. Which rule is nearer in each snapshot? (d) The paper's own proof ends with the sentence: "We combine Power-Law 2 with Equation 2, and conclude the proof." Equation 2 is $$C = 1/N^R$$. Power-Law 2, which Part 8 meets, is about how many nodes have a given outdegree. What is wrong with the sentence?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Power-Law 1 says $$d_v = C \, r_v^{\,R}$$ for some constant C. Put in the last node, with $$r_v = N$$ and $$d_v = 1$$:

$$1 = C N^R \qquad\text{so}\qquad C = \frac{1}{N^R} = N^{-R}$$

Putting C back gives $$d_v = \frac{1}{N^R}\, r_v^{\,R}$$. It can be written as $$d_v = \left(\frac{r_v}{N}\right)^R$$, which shows at a glance that the last node gets $$1^R = 1$$.

(b) At the rank 1 the lemma gives $$N^{-R}$$. For November 1997 that is $$3015^{0.81} = e^{0.81 \times \ln 3015} = e^{0.81 \times 8.0114} = e^{6.489} \approx 658$$. In the same way $$3530^{0.82} \approx 811$$ and $$4389^{0.74} \approx 496$$.

(c)

| Snapshot | Fitted line | Lemma 1 | Table 6 |
| --- | --- | --- | --- |
| November 1997 | 571 | 658 | 590 |
| April 1998 | 751 | 811 | 745 |
| December 1998 | 476 | 496 | 979 |

In the first two snapshots the fitted line is nearer: it misses by 3% and 1%, the lemma by 12% and 9%. In December 1998 the lemma is a little nearer, with 496 against 476, but both give only about half of the true value. The lemma pins the line at its lower end, where thousands of nodes have the outdegree 1, and accepts whatever comes out at the top.

(d) The proof uses the relation between outdegree and rank, which is Power-Law 1. Power-Law 2 does not contain the rank at all. The sentence names the wrong law. It is a slip of the pen and does no harm to the proof, which you have just done yourself in three lines. A reader who follows the argument notices it. A reader who only checks that a proof is there does not.

**Check.** For (b), with the lemma written as $$\left(\frac{r}{N}\right)^R$$: the rank 1 gives $$\left(\frac{1}{3015}\right)^{-0.81} = 3015^{0.81}$$, the same number.

**Answer:** (a) $$1 = C N^R$$ gives $$C = N^{-R}$$. (b) 658, 811 and 496. (c) The fitted line is nearer in 1997 and in April 1998, and both rules give about half of the true 979 in December 1998. (d) It should say Power-Law 1.

</details>

## Part 8: A fit against a fact

The second power law is about all the nodes and not only the largest. Count how many nodes have the outdegree 1, how many have 2, how many 3, and so on. The paper calls that count the frequency $$f_d$$ of the outdegree d and plots it against d on log-log paper.

> **Power-Law 2 (outdegree exponent)** The frequency, $$f_d$$, of an outdegree, d, is proportional to the outdegree to the power of a constant, O.

For December 1998 the legend of the plot reads

```text
exp(8.11393) * x ** ( -2.20288 )
```

and the paper gives the correlation coefficient of this fit as 0.968. The counts themselves are not printed. One sentence of the discussion gives a fact about them all the same:

> For example, 85% of the nodes in Int-12-98 have outdegree less than the average outdegree!

**11.** (a) Write the legend as a formula with a plain constant. How many nodes with the outdegree 1 does the line claim? (b) How many nodes does the line give for the outdegrees 2 and 3? By what factor does the count fall when the outdegree doubles? (c) The average outdegree is 3.76. Which outdegrees are "less than the average"? How many nodes are 85% of the graph? How many does the line put there? (d) The graph has 4,389 nodes. After your sum in (c), how many nodes does the line leave for all outdegrees from 4 upward? How many does the line itself claim for the outdegree 4 alone? (e) Give the miss of (c) in percent and as a length on a log axis. Why does a correlation coefficient of 0.968 not notice it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$e^{8.11393} \approx 3341$$, so $$f_d = 3341 \times d^{-2.203}$$. At $$d = 1$$ the power is 1, and the line claims 3,341 nodes with a single connection.

(b) Doubling d multiplies the count by $$2^{-2.203} \approx \frac{1}{4.60}$$: the count falls to less than a quarter.

$$\begin{aligned} &f_2 = \frac{3341}{4.60} \approx 726 \\[4pt] &f_3 = 3341 \times 3^{-2.203} = \frac{3341}{11.25} \approx 297 \end{aligned}$$

(c) Outdegrees are whole numbers, so "less than 3.76" means 1, 2 or 3. And 85% of 4,389 nodes are about 3,731 nodes. The line puts

$$3341 + 726 + 297 = 4364$$

nodes at these three outdegrees. That is 633 nodes more than the paper's own sentence allows.

(d) $$4389 - 4364 = 25$$ nodes would be left for every outdegree from 4 up to 979. But the line itself claims $$f_4 = 3341 \times 4^{-2.203} = \frac{3341}{21.2} \approx 158$$ nodes for the outdegree 4 alone. The counts of the line add up to more nodes than the graph has. As a set of counts the line cannot be right.

(e) $$\frac{4364}{3731} \approx 1.17$$: taken together, the line stands 17% too high over the outdegrees 1 to 3, where 85% of the nodes are. On a log axis that is $$\log 1.17 \approx 0.068$$ of a decade, the width of a plotting symbol. If the three counts share the miss evenly, each of their points lies only this little below the line. The paper does not print the counts, so a single point may be further off. The fit by least squares was made on the logarithms, as a ruler laid through the points of the log-log plot. On that plot the point for the outdegree 1, which stands for thousands of nodes, weighs exactly as much as a point far to the right that stands for two nodes. A line can pass a few hundredths of a decade above the left points and stay close to all the others, and the correlation stays high.

**Check.** The line must fall by the same factor from 1 to 2 as from 2 to 4: $$\frac{3341}{726} \approx 4.60$$ and $$\frac{726}{158} \approx 4.59$$. It does, within rounding.

**Answer:** (a) $$f_d = 3341 \times d^{-2.203}$$, with 3,341 nodes of outdegree 1. (b) 726 and 297, a fall by the factor 4.60 for each doubling. (c) The outdegrees 1, 2 and 3 hold 3,731 nodes by the text and 4,364 by the line. (d) 25 nodes are left, and the line claims 158 for the outdegree 4 alone. (e) 17%, which is 0.068 of a decade. The fit treats every point of the log-log plot alike, however many nodes it stands for.

</details>

A fit is a statement about the shape of a cloud. When the fitted quantity is a count, there is a fact that the shape does not know: the counts must add up to the whole. It costs three multiplications to test, and it is worth testing whenever a paper fits a line to counts on log-log paper.

## Part 9: Hops

The third law is about distances. How many nodes can a node reach within h hops? The paper counts pairs. P(h) is the number of pairs of nodes that are at most h hops apart, where every node also forms a pair with itself and every other pair is counted twice, once from each end. So $$P(0) = N$$, and P(h) can never exceed $$N^2$$, the number of all pairs.

Before the Internet, the paper looks at two graphs that anyone can draw, and states that P(h) is proportional to $$h^1$$ for a ring and to $$h^2$$ for a two-dimensional grid, for h much smaller than the largest distance in the graph.

{% include figure.html name="lab4-hops" caption="The nodes within one, two and three hops of a marked node, on a ring and on a square grid." %}

**12.** Take a ring and a grid that are very large, so that no edge of the picture is in the way. (a) On the ring, how many nodes lie within h hops of a given node, the node itself included? Give P(h). (b) On the grid, count the nodes within 1, 2 and 3 hops in the figure. Show that $$2h^2 + 2h + 1$$ fits, and give the number for 4 hops. (c) Compute the slope of each count on log-log paper between $$h = 1$$ and $$h = 2$$, and between $$h = 10$$ and $$h = 20$$. (d) In what sense are "proportional to $$h^1$$" and "proportional to $$h^2$$" true? (e) For the Internet graphs the paper finds the slopes 4.62, 4.71 and 4.86. What does a slope of 4.7 say when the number of hops doubles? Compare with the grid.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Going h hops one way reaches h nodes, going the other way h more, and the node itself is one: $$2h + 1$$ nodes. Every one of the N nodes has that many, so $$P(h) = N(2h + 1)$$.

(b) The figure shows 5, 13 and 25. The formula gives $$2 + 2 + 1 = 5$$, $$8 + 4 + 1 = 13$$ and $$18 + 6 + 1 = 25$$. For 4 hops it gives $$32 + 8 + 1 = 41$$. The reason: exactly k hops away lie 4k nodes, a diamond around the start, and $$1 + 4(1 + 2 + \dots + h) = 1 + 2h(h+1)$$.

(c) The slope between two points of a log-log plot is the difference of the logarithms of the counts divided by the difference of the logarithms of h. Both pairs of h differ by the factor 2, and N cancels.

| Graph | From 1 to 2 hops | From 10 to 20 hops |
| --- | --- | --- |
| Ring | $$\frac{\log (5/3)}{\log 2} \approx 0.74$$ | $$\frac{\log (41/21)}{\log 2} \approx 0.97$$ |
| Grid | $$\frac{\log (13/5)}{\log 2} \approx 1.38$$ | $$\frac{\log (841/221)}{\log 2} \approx 1.93$$ |

(d) Neither count is a pure power law. $$2h + 1$$ is a line that does not pass through the origin, and $$2h^2 + 2h + 1$$ is a parabola with three terms. On log-log paper both are curves that start flatter and approach the slopes 1 and 2 as h grows, because the term with the highest power takes over. That is Step 7 of lesson 4.7: a sum bends on log-log paper. The statement is true for large h. And the paper needs h to be small against the size of the graph at the same time. On a real graph the window between "large" and "small" can be narrow.

(e) Doubling the hops multiplies the number of pairs by $$2^{4.7} \approx 26$$. On the grid it multiplies by $$2^2 = 4$$ at most. In the paper's picture a neighbourhood in the Internet grows like a ball in a space of nearly five dimensions.

**Check.** For (c) on the grid: at $$h = 10$$ the count is $$200 + 20 + 1 = 221$$ and at $$h = 20$$ it is $$800 + 40 + 1 = 841$$. The ratio is 3.81, a little less than the 4 of a pure square, and a slope a little under 2 fits.

**Answer:** (a) $$2h+1$$ nodes, and $$P(h) = N(2h+1)$$. (b) 5, 13 and 25, then 41. (c) Ring 0.74 and 0.97, grid 1.38 and 1.93. (d) Only for large h, where the highest power dominates. (e) Twice the hops reach 26 times the pairs, against 4 on a grid.

</details>

The hop-plots of the Internet graphs hold very few points, because nearly every pair of nodes is within a handful of hops. The line is fitted to the first four. The paper says so itself:

> Unfortunately, four points is a rather small number to verify or disprove a linearity hypothesis experimentally.

It therefore calls this result "Approximation 1" and not a power law, and then uses it. To fix the constant it demands that the line be exact at one hop. That is its Lemma 3: $$P(h) = c\, h^H$$ with $$c = N + 2E$$, for as long as the result stays below $$N^2$$.

{% include figure.html name="lab4-diameter" caption="The two lines of the hop-plot for December 1998: the power law through the exact value at one hop, and the ceiling of all pairs." %}

**13.** (a) Show by counting that $$P(1) = N + 2E$$. (b) The power law must stop where it reaches $$N^2$$. Solve $$c\, h^H = N^2$$ for h. The paper calls this h the effective diameter. (c) Compute it for December 1998 with the exponent $$H = 4.71$$. (d) Compute it for each snapshot with its own exponent: 4.62, 4.71 and 4.86. (e) The paper asks: "what will be the diameter of the Internet, when the number of nodes doubles?" Answer it for the effective diameter of (c), if the edges double as well.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Within one hop of itself a node finds itself, which gives N pairs for the N nodes, and its neighbours. Each edge joins two neighbours and is counted once from each end, which gives 2E pairs. Together $$P(1) = N + 2E$$. And $$c \times 1^H = c$$, so $$c = N + 2E$$ makes the power law exact at one hop.

(b) Divide by c and take the H-th root, which is the power $$\frac{1}{H}$$:

$$h^H = \frac{N^2}{N + 2E} \qquad\text{so}\qquad h = \left(\frac{N^2}{N + 2E}\right)^{1/H}$$

This is the paper's Definition 4.

(c) $$N^2 = 4389^2 = 19{,}263{,}321$$ and $$N + 2E = 4389 + 16{,}512 = 20{,}901$$. The quotient is about 921.6.

$$\begin{aligned} h &= 921.6^{1/4.71} = e^{\ln 921.6 / 4.71} = e^{6.826 / 4.71} \\[4pt] &= e^{1.449} \approx 4.26 \end{aligned}$$

The paper's Table 4 prints 4.26 for this graph.

(d) The same steps with each graph's own numbers.

| Snapshot | $$\frac{N^2}{N + 2E}$$ | H | Effective diameter |
| --- | --- | --- | --- |
| November 1997 | 682.1 | 4.62 | 4.11 |
| April 1998 | 760.1 | 4.71 | 4.09 |
| December 1998 | 921.6 | 4.86 | 4.07 |

The paper says: "The effective diameters of our inter-domain graphs was slightly over four." It agrees.

(e) With 2N and 2E the quotient becomes $$\frac{4N^2}{2N + 4E} = 2 \times \frac{N^2}{N + 2E}$$: it doubles. The diameter is multiplied by $$2^{1/4.71} = 2^{0.212} \approx 1.16$$, from 4.26 to about 4.94. A network of twice the size is 16% wider. The effective diameter is a power law in the size with the small exponent $$\frac{1}{H}$$, and a small exponent means slow growth.

**Check.** For (c), backwards: $$4.26^{4.71} = e^{4.71 \times \ln 4.26} = e^{4.71 \times 1.449} = e^{6.826} \approx 921$$, and $$921 \times 20{,}901 \approx 19.3$$ million, which is $$N^2$$.

**Answer:** (a) N pairs of a node with itself and two pairs for each edge. (b) $$h = \left(\frac{N^2}{N+2E}\right)^{1/H}$$. (c) 4.26. (d) 4.11, 4.09 and 4.07. (e) About 4.94: the factor is $$2^{1/4.71} \approx 1.16$$.

</details>

## Part 10: Rebuild the tables

The paper ends with forecasts. From an assumed number of nodes it computes the number of edges and the effective diameter of the Internet for three years ahead. The number of edges comes from its Lemma 2:

$$E = \frac{1}{2(R+1)} \left(1 - \frac{1}{N^{R+1}}\right) N$$

Its proof adds up the outdegrees of Lemma 1 over all ranks and replaces the sum by an integral, a tool of Stage 10. Here you use the lemma as it stands. The paper takes $$R = -0.81$$, "the median of the three observed rank exponents", and for the diameter $$H = 4.71$$, "the median of the observed values". These are its two tables.

Table 4 assumes that the nodes grow by 1,374 a year.

| Year | 1999 | 2000 | 2001 | 2002 |
| --- | --- | --- | --- | --- |
| Nodes | 4389 | 5763 | 7137 | 8511 |
| Edges | 8256 | 12639 | 15301 | 18384 |
| Effective diameter | 4.26 | 4.39 | 4.61 | 4.78 |

Table 5 assumes that they grow by 45% a year.

| Year | 1999 | 2000 | 2001 | 2002 |
| --- | --- | --- | --- | --- |
| Nodes | 4389 | 6364 | 9227 | 13380 |
| Edges | 8256 | 13576 | 19996 | 29421 |
| Effective diameter | 4.26 | 4.51 | 4.86 | 5.25 |

**14.** (a) Simplify Lemma 2 for $$R = -0.81$$. (b) Rebuild the year 2001 of Table 4: the edges, and from them the diameter. (c) Rebuild the year 2000 of Table 4 in the same way. (d) One entry does not come out. By how many percent is it off, and by how many percent does it move the diameter? Explain the difference between the two percentages. (e) The column of 1999 holds the measured graph of December 1998. What does the lemma give for 4,389 nodes? Compare the growth of the edges from year to year in Table 5 with the growth of the nodes. What do you notice?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$R + 1 = 0.19$$ and $$2(R + 1) = 0.38$$.

$$E = \frac{N \left(1 - N^{-0.19}\right)}{0.38}$$

(b) For $$N = 7137$$: $$N^{-0.19} = e^{-0.19 \times \ln 7137} = e^{-0.19 \times 8.8730} = e^{-1.6859} \approx 0.18528$$.

$$E = \frac{7137 \times 0.81472}{0.38} \approx 15{,}302$$

The table prints 15301. For the diameter: $$N^2 = 50{,}936{,}769$$ and $$N + 2E = 7137 + 30{,}602 = 37{,}739$$, with the quotient 1349.7.

$$h = e^{\ln 1349.7 / 4.71} = e^{7.2076 / 4.71} = e^{1.5303} \approx 4.619$$

The table prints 4.61. The paper cuts the digits off after the second decimal and does not round. The other diameters show the same habit. Both entries are rebuilt.

(c) For $$N = 5763$$: $$N^{-0.19} = e^{-0.19 \times 8.6592} = e^{-1.6453} \approx 0.19296$$.

$$E = \frac{5763 \times 0.80704}{0.38} \approx 12{,}239$$

The table prints 12639. For the diameter, the lemma's 12,239 edges give $$N + 2E = 30{,}241$$, the quotient 1098.2 and

$$h = e^{\ln 1098.2 / 4.71} = e^{7.0014 / 4.71} = e^{1.4865} \approx 4.42$$

The table prints 4.39. With the printed 12,639 edges the quotient is 1069.9 and $$h = e^{6.9753/4.71} \approx 4.397$$, which the paper's habit cuts to 4.39. So the printed diameter was computed from the printed number of edges.

(d) The lemma gives 12,239 edges for the year 2000 and the table has 12,639: 400 more, which is 3.3%. Of the six forecast numbers of edges in the two tables, the other five agree with the lemma to within one or two edges. This one does not, and it is not a misprint made in typesetting, because the diameter next to it was computed from it.

The diameter moves from 4.42 to 4.40, by about 0.6%. The 400 edges raise $$N + 2E$$ from 30,241 to 31,041, by 2.6%. The diameter is that quantity to the power $$-\frac{1}{4.71}$$, and for a small change a power law multiplies the percentage by its exponent, as in lesson 4.6: $$\frac{2.6\%}{4.71} \approx 0.6\%$$. The small exponent that made the diameter grow slowly in problem 13 also makes it forgiving of errors in its input.

(e) For $$N = 4389$$ the lemma gives $$\frac{4389 \times \left(1 - 0.2032\right)}{0.38} \approx 9203$$ edges. The measured graph has 8,256. The lemma with the median exponent is 11.5% too high here. The other two snapshots of Part 5 can be tested in the same way, and there it is 20% and 14% too high: 6,203 edges against 5,156, and 7,322 against 6,432. The paper itself reports misses of 9% to 20% for the lemma.

In Table 5 the nodes grow by the factor 1.45 every year. The edges grow by

$$\begin{aligned} &\frac{13{,}576}{8256} \approx 1.64 \\[4pt] &\frac{19{,}996}{13{,}576} \approx 1.47 \\[4pt] &\frac{29{,}421}{19{,}996} \approx 1.47 \end{aligned}$$

The first step is much larger than the others. It is not growth. The 8,256 is measured and the 13,576 is the lemma's, so the first step contains the lemma's error of 11.5% on top of one year of growth: $$1.47 \times 1.115 \approx 1.64$$. A series that begins with a measured value and continues with values from a formula has a seam after its first entry.

**Check.** For (c), the lemma's value can be bounded without a calculator for the power. The bracket $$1 - N^{-0.19}$$ grows with N, and it is 0.8147 for 7,137 nodes. For the smaller 5,763 it must be smaller. The printed 12,639 would need a bracket of $$\frac{12{,}639 \times 0.38}{5763} \approx 0.8334$$, which is larger. The printed number cannot come from the lemma.

**Answer:** (a) $$E = \frac{N(1 - N^{-0.19})}{0.38}$$. (b) 15,302 edges and 4.619, printed as 15301 and 4.61. (c) 12,239 edges and 4.42, printed as 12639 and 4.39. (d) The edges of the year 2000 in Table 4 are 3.3% too high and move the diameter by 0.6%, because the diameter depends on them through the power $$-\frac{1}{4.71}$$. (e) 9,203 against the measured 8,256. The first yearly step of the edges is 1.64 where the later ones are 1.47, because a measured value is followed by the lemma's values.

</details>

The last table to rebuild compares two ways of estimating the average number of nodes within h hops of a node. The paper's own way follows from Lemma 3 and is its Lemma 4. The older way, which the paper wants to replace, uses only the average outdegree $$\bar d$$.

$$\text{hop-plot estimate:} \quad \frac{c}{N}\, h^H - 1$$

$$\text{average-outdegree estimate:} \quad \bar d \left(\bar d - 1\right)^{h-1}$$

The older estimate reasons that a node has $$\bar d$$ neighbours and that each of those leads on to $$\bar d - 1$$ new ones. The paper's Table 3 gives the error of both for December 1998, as $$\frac{p - r}{r}$$ with the prediction p and the real value r. A negative error means that the estimate is too low.

| Hops | hop-plot | avg. outdegree |
| --- | --- | --- |
| 1 | 0.02 | 1.82 |
| 2 | −0.66 | −0.93 |
| 3 | −0.47 | −0.95 |
| 4 | 0.17 | −0.93 |

The real values are not printed.

**15.** Use $$N = 4389$$, $$E = 8256$$ and the exponent of this graph, $$H = 4.86$$. (a) Compute both estimates for 1, 2, 3 and 4 hops. (b) Look at your two values for 1 hop and at the first row of the table. What cannot be right? (c) Run the hop-plot column backwards: from each estimate and its printed error, compute the real value r. Test your result for 4 hops against the paper's sentence that "approximately 80% of the pairs of nodes" are within four hops. (d) Which prediction p would give the error 1.82 at 1 hop? Where have you seen that number? Make a guess about the second column and test it on all four rows. (e) Does the paper's conclusion from the table survive?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\frac{c}{N} = \frac{20{,}901}{4389} \approx 4.762$$ and $$\bar d = \frac{2E}{N} \approx 3.762$$, so $$\bar d - 1 \approx 2.762$$.

| Hops h | $$h^{4.86}$$ | hop-plot estimate | average-outdegree estimate |
| --- | --- | --- | --- |
| 1 | 1 | 3.76 | 3.76 |
| 2 | 29.04 | 137.3 | 10.39 |
| 3 | 208.4 | 991.2 | 28.70 |
| 4 | 843.4 | 4015 | 79.28 |

(b) At 1 hop the two estimates are the same number, 3.76. That is no accident: $$\frac{c}{N} - 1 = \frac{N + 2E}{N} - 1 = \frac{2E}{N} = \bar d$$. Two equal predictions of one real value must have the same error. The table gives 0.02 for one and 1.82 for the other.

(c) From $$\frac{p - r}{r} = \text{error}$$ follows $$r = \frac{p}{1 + \text{error}}$$.

$$\begin{aligned} &\frac{3.76}{1.02} \approx 3.69 \\[4pt] &\frac{137.3}{0.34} \approx 404 \\[4pt] &\frac{991.2}{0.53} \approx 1870 \\[4pt] &\frac{4015}{1.17} \approx 3432 \end{aligned}$$

Within 4 hops a node reaches about 3,432 of the 4,389 nodes on average, which is 78%. That agrees with the paper's "approximately 80%", so the reconstruction is sound at 4 hops. The first value is a warning. Within one hop a node reaches its neighbours and nothing else, so by problem 13(a) the real value at 1 hop is $$\frac{2E}{N} \approx 3.76$$ and not 3.69, and the error should be 0 and not 0.02. The real values behind the table do not fit N and E exactly, and nobody can say from the print why.

(d) $$p = r \times (1 + 1.82) = 3.69 \times 2.82 \approx 10.4$$. That is the average-outdegree estimate for 2 hops in the table of (a). The guess: the column was computed with $$\bar d\left(\bar d - 1\right)^{h}$$, one hop further than the printed formula. Then its predictions are 10.39, 28.70, 79.28 and 218.98, and the errors against the real values of (c) are as follows.

| Hops | Formula as printed | One hop further | Table 3 |
| --- | --- | --- | --- |
| 1 | 0.020 | 1.817 | 1.82 |
| 2 | −0.974 | −0.929 | −0.93 |
| 3 | −0.985 | −0.958 | −0.95 |
| 4 | −0.977 | −0.936 | −0.93 |

The shifted formula gives the printed column in all four rows to within one unit of the last digit, and errors that are printed with two digits allow no more than that. The printed formula gives it in none. Either the formula in the text or the computation behind the table is out by one hop.

(e) The paper concludes: "The superiority of the hop-plot exponent estimate is apparent compared to the average-outdegree estimate." That survives either way. With the formula as printed, the older estimate reaches 10, 29 and 79 nodes where there are really 404, 1,870 and 3,432. It is low by factors of 39, 65 and 43. Shifted by one hop it is still low by factors of 14, 24 and 16. What the table shows less loudly is that the paper's own estimate is 66% too low at 2 hops and 47% too low at 3 hops. It is far better than the old one, and it is still off by factors of 2.9 and 1.9.

**Check.** For (d), the first row by hand: $$\frac{10.39 - 3.69}{3.69} = \frac{6.70}{3.69} \approx 1.82$$.

**Answer:** (a) Hop-plot: 3.76, 137.3, 991.2 and 4,015. Average outdegree: 3.76, 10.39, 28.70 and 79.28. (b) Both estimates are 3.76 at 1 hop, so their errors cannot be 0.02 and 1.82. (c) 3.69, 404, 1,870 and 3,432, and the last is 78% of the nodes. (d) 10.4, the estimate for 2 hops. The second column matches $$\bar d(\bar d - 1)^h$$ in all four rows. (e) Yes: the older estimate is too low by a factor of 14 at the least.

</details>

The paper describes the difference between the two estimates in words that this stage can weigh:

> The previous estimate considers the neighborhood size exponential in the number of hops. Our estimate considers the neighborhood as an H-dimensional sphere with radius equal to the number of hops, which is a novel way to look at the topology of a network.

An exponential against a power law. [Lesson 4.6](/math/exponentials-and-logarithms/power-laws-and-scaling/) said which of the two wins.

**16.** (a) Which of the two estimates of problem 15 must be the larger for large h, and why? (b) Find the number of hops at which the exponential estimate, as printed, first exceeds the power-law estimate. Try $$h = 13$$ and $$h = 14$$. (c) The graph of December 1998 has 4,389 nodes, and by the paper's Table 6 its two most distant nodes are 10 hops apart. At how many hops does each estimate reach the whole graph, 4,389 nodes? (d) What does that say about "the exponential wins in the end"?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The exponential one. An exponential with a base above 1 outgrows every power, whatever the exponent of the power and whatever the constants. Every further hop multiplies it by 2.76, while a step from h to $$h + 1$$ multiplies the power law by $$\left(\frac{h+1}{h}\right)^{4.86}$$, a factor that sinks towards 1.

(b)

| Hops | $$3.762 \times 2.762^{\,h-1}$$ | $$4.762 \times h^{4.86} - 1$$ |
| --- | --- | --- |
| 13 | 0.74 million | 1.23 million |
| 14 | 2.05 million | 1.77 million |

The exponential estimate overtakes between 13 and 14 hops. Up to 13 hops the power law is the larger, at 2 hops by the factor 13 and at 4 hops by the factor 51.

(c) The power-law estimate reaches 4,389 where $$4.762 \times h^{4.86} = 4390$$:

$$h = \left(\frac{4390}{4.762}\right)^{1/4.86} = e^{\ln 921.9 / 4.86} = e^{1.4046} \approx 4.07$$

That is the effective diameter of problem 13 again. The exponential estimate reaches it where $$3.762 \times 2.762^{\,h-1} = 4389$$:

$$\begin{aligned} &h - 1 = \frac{\ln (4389 / 3.762)}{\ln 2.762} = \frac{7.062}{1.016} \approx 6.95 \\[4pt] &\text{so}\quad h \approx 7.95 \end{aligned}$$

(d) The crossing lies at 13 to 14 hops. The graph ends at 10 hops, and almost all of it is reached within 4 or 5. Both formulas stop meaning anything once they pass 4,389 nodes, the power law after 4 hops and the exponential after 8. The exponential does win in the end, but the end is outside the graph. For the range that exists, from 1 to about 4 hops, the power law is the larger and the nearer to the truth. Which function grows faster in the long run is a fact about the functions. Which one is larger where the data are is a fact about the constants and the range, and it has to be computed.

**Check.** For (b): from 13 to 14 hops the exponential must grow by the factor 2.762, and $$0.74 \times 2.762 \approx 2.04$$ million, which is the 2.05 within rounding. The power law must grow by $$\left(\frac{14}{13}\right)^{4.86} = e^{4.86 \times 0.0741} \approx 1.43$$, and $$1.23 \times 1.43 \approx 1.76$$ million, which is the 1.77 within rounding.

**Answer:** (a) The exponential, because it outgrows every power. (b) Between 13 and 14 hops. (c) The power law reaches the whole graph at 4.07 hops and the exponential at 7.95. (d) The crossing lies outside the graph, whose largest distance is 10 hops. Inside it the power law is the larger and the better estimate.

</details>

## What became of the two lines

Moore's line you have followed in problem 7: a slope corrected after ten years, and then half a century close to the corrected slope.

The Internet paper became one of the most cited in the study of networks, and it made log-log plots of degree a standard figure. It also drew criticism of two kinds, and both are visible in what you computed. The first is about the data: a map collected from routing tables shows only the connections that those tables reveal, and later studies asked how much of the picture that leaves out. The second is about the method. In 2009 Aaron Clauset, Cosma Shalizi and Mark Newman, in "Power-Law Distributions in Empirical Data" in the journal SIAM Review, examined the common practice of fitting a straight line to a log-log plot by least squares. They concluded that it can give exponents that are well off, and that a line that looks straight says little about whether a power law is there at all. Problem 11 is a small instance of that.

The authors had marked the limits themselves. Of their three snapshots they wrote:

> Despite this, the sample space is rather limited, and making any generalizations would be premature until additional studies are conducted.

## What to take from this lab

- **Read the axes before the line.** A step on Moore's axis is a doubling. A slope on log-log paper is an exponent, and the value of the line at 1 is its constant. The legend `exp(6.34763) * x ** ( -0.811392 )` is a whole power law.
- **Every number in the text comes from somewhere.** The 65,000 is $$2^{16}$$, read from the dashed line, and not ten doublings of the 50 that the text gives. Rebuilding a number tells you which starting value and which rule the author used.
- **Text, figure and table can disagree.** 50 and 64 components. A tenth and a twentieth of the cost. An average outdegree of 3.64 printed as 3.65, an edge count that the lemma does not give, a column that is one hop out. None of it overturned a conclusion here. You know that only because you checked whether the conclusion depended on it.
- **A log axis hides factors.** The largest node of the Internet sat a factor of 2 above its line, which is a third of a decade. The line through the counts stood 17% above 85% of the nodes, which is the width of a plotting symbol.
- **A fit to counts must still add up.** Three multiplications showed that the fitted line claims more nodes than the graph has.
- **Carried beyond the data, a slope becomes a factor.** Doubling times of 1 year and 1.16 years are a factor of 1.8 apart after six years and a factor of 2.6 after ten. Moore put a number of years on his claim: "at least ten years".
- **A measured value followed by formula values has a seam.** The first yearly step in the forecast tables was the lemma's error and not growth.
- **"In the end" must lie inside the range.** The exponential estimate overtakes the power law at 14 hops, in a graph that is 10 hops wide.

## Read the original

Moore's article is four pages without a single formula, and after this lab you can read all of it. Its sections on reliability, on heat and on linear circuits are engineering arguments in plain words. Notice how much of the article is about cost, and how little about physics.

The Internet paper is twelve pages. With this lab you can follow Sections 1 to 3, the three exponents of Sections 4.1 to 4.3, the discussion and both forecast tables. Two things belong to later stages. Section 4.4 finds a fourth straight line, for the eigenvalues of the graph, which are a subject of Stage 12. And the proof of Lemma 2 in Appendix C replaces a sum by an integral, which is Stage 10. Read Section 5.1, "Finding Order in Chaos", for the authors' own idea of why such an unruly thing should follow simple rules, and decide how much of it is an explanation and how much a picture.

## In code

Optional. Nothing later depends on it.

Problem 14 for every entry of both tables.

```python
RANK_EXPONENT = -0.81   # the median of the three rank exponents
HOP_EXPONENT = 4.71     # the median of the three hop-plot exponents

# (year, nodes, edges as printed, effective diameter as printed)
TABLE_4 = [(1999, 4389, 8256, 4.26), (2000, 5763, 12639, 4.39),
           (2001, 7137, 15301, 4.61), (2002, 8511, 18384, 4.78)]
TABLE_5 = [(1999, 4389, 8256, 4.26), (2000, 6364, 13576, 4.51),
           (2001, 9227, 19996, 4.86), (2002, 13380, 29421, 5.25)]


def edges(nodes, r=RANK_EXPONENT):
    """Lemma 2: the number of edges from the number of nodes."""
    return nodes * (1 - nodes ** -(r + 1)) / (2 * (r + 1))


def diameter(nodes, edge_count, h=HOP_EXPONENT):
    """Definition 4: the effective diameter."""
    return (nodes**2 / (nodes + 2 * edge_count)) ** (1 / h)


def rebuild(name, table):
    print(name)
    print("year  nodes  printed    lemma  printed  from printed  from lemma")
    for year, nodes, printed_edges, printed_diameter in table:
        mine = edges(nodes)
        note = ""
        if year == 1999:
            note = "  measured"
        elif abs(mine - printed_edges) > 2:
            note = "  <-- differs"
        print(f"{year} {nodes:6d} {printed_edges:8d} {mine:8.0f} "
              f"{printed_diameter:8.2f} {diameter(nodes, printed_edges):13.3f} "
              f"{diameter(nodes, mine):11.3f}{note}")


if __name__ == "__main__":
    rebuild("Table 4, linear growth", TABLE_4)
    rebuild("Table 5, growth by 45% a year", TABLE_5)
```

```text
Table 4, linear growth
year  nodes  printed    lemma  printed  from printed  from lemma
1999   4389     8256     9203     4.26         4.260       4.182  measured
2000   5763    12639    12239     4.39         4.397       4.422  <-- differs
2001   7137    15301    15302     4.61         4.619       4.619
2002   8511    18384    18384     4.78         4.789       4.789
Table 5, growth by 45% a year
year  nodes  printed    lemma  printed  from printed  from lemma
1999   4389     8256     9203     4.26         4.260       4.182  measured
2000   6364    13576    13576     4.51         4.512       4.512
2001   9227    19996    19997     4.86         4.869       4.869
2002  13380    29421    29421     5.25         5.256       5.256
```

The third and the fourth column are the edges, printed and from the lemma. The last three are the diameter: printed, computed from the printed edges, and computed from the lemma's edges. One row stands out.

**Task.** Write `table_3()`, which does problem 15: for 1 to 4 hops it recovers the real value from the hop-plot column and prints the error of the average-outdegree estimate with the formula as printed and with the formula one hop further, next to the column of the paper.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
NODES, EDGES, H_DEC_1998 = 4389, 8256, 4.86
PRINTED = {1: (0.02, 1.82), 2: (-0.66, -0.93),
           3: (-0.47, -0.95), 4: (0.17, -0.93)}


def table_3():
    c = (NODES + 2 * EDGES) / NODES
    d = 2 * EDGES / NODES
    print("hops    real  as printed  one hop on  in the table")
    for hops, (hop_error, degree_error) in PRINTED.items():
        real = (c * hops**H_DEC_1998 - 1) / (1 + hop_error)
        as_printed = d * (d - 1) ** (hops - 1)
        one_hop_on = d * (d - 1) ** hops
        print(f"{hops:4d} {real:7.0f} {as_printed / real - 1:11.3f} "
              f"{one_hop_on / real - 1:11.3f} {degree_error:13.2f}")


table_3()
```

```text
hops    real  as printed  one hop on  in the table
   1       4       0.020       1.817          1.82
   2     404      -0.974      -0.929         -0.93
   3    1870      -0.985      -0.958         -0.95
   4    3432      -0.977      -0.936         -0.93
```

</details>
