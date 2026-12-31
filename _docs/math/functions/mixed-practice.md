---
title: "Stage 3 Mixed Practice"
description: "Twenty-four problems from the whole stage on functions, in no order and without labels, each with a complete solution. You practise seeing which kind of function a situation holds and which tool it needs: a substitution, a graph, a move, a chain, an inverse, a sign chart, a rule in pieces or a fit."
kind: practice
level: Beginner
time: 3 h
math: true
prereqs:
  - /math/functions/choosing-a-function/
next:
  - /math/functions/paper-lab/
---

In the lessons of this stage the title told you which tool to take. A lesson on inverse functions asks for inverses. In a paper, or at work, a function arrives without that label: as a sentence, a table, a graph or a formula that somebody else wrote. You have to see what kind of thing it is before you can do anything with it.

This page has twenty-four problems from all nine lessons, in no order. Some also need the algebra of Stage 1 and the proofs of Stage 2.

## How to work

The four moves stay the same, in writing:

1. **Asked.** What exactly is wanted: an output, an input, a formula, a set of numbers, a sketch, a decision?
2. **Plan.** What kind of function is this, and which tool fits? Putting in, reading a graph, moving a graph, a chain, an inverse, a sign chart, a rule in pieces, a fit.
3. **Work.** One line per step.
4. **Close.** Test with a number, test the edges, and write the answer as a sentence.

Every solution opens with a line called **Recognise it**. It says what in the wording gives the kind of problem away. Read it even where you were right.

The problems are not tidy. Some answers are "never" or "that does not follow", one has a formula that fits and still must not be trusted, and several ask you to judge somebody else's reasoning.

Do them in two sittings of twelve.

## Problems 1 to 12

**1.** A basketball player has scored on 30 of her first 100 free throws this season. Suppose that from now on she scores on every throw. (a) Write her success rate after n more throws as a function $$r(n)$$. (b) How many throws in a row bring her to 50%? To 90%? (c) Can she reach 100%? What is the line $$y = 1$$ for the graph of r? (d) Suppose instead that she misses every throw from now on. What is her rate after n more throws, and what does it approach?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A rate is a quotient, and the same n is added to the top and to the bottom. That is a rational function, and "can she ever reach" is a question about its behaviour far out.

(a) $$r(n) = \dfrac{30 + n}{100 + n}$$.

(b) For 50%: $$30 + n = 0.5\,(100 + n)$$, so $$0.5n = 20$$ and $$n = 40$$. For 90%: $$30 + n = 0.9\,(100 + n)$$, so $$0.1n = 60$$ and $$n = 600$$.

(c) $$\frac{30 + n}{100 + n} = 1$$ would need $$30 + n = 100 + n$$, so $$30 = 100$$. Never. The top and the bottom have the same degree and the same leading coefficient, so $$y = 1$$ is the horizontal asymptote. The rate comes as close to 100% as you like and does not arrive, because the 70 misses stay in the record.

(d) $$m(n) = \dfrac{30}{100 + n}$$. The top is fixed and the bottom grows, so the rate approaches 0, and never reaches it either.

**Check.** $$r(40) = \frac{70}{140} = 0.5$$ and $$r(600) = \frac{630}{700} = 0.9$$. And $$r(0) = 0.3$$, the rate today.

**Answer:** (a) $$r(n) = \frac{30 + n}{100 + n}$$. (b) 40 throws for 50%, and 600 throws for 90%. (c) No. The line $$y = 1$$ is the horizontal asymptote. (d) $$\frac{30}{100 + n}$$, which approaches 0.

</details>

**2.** Let $$f(x) = x^2 - 3x$$. (a) Find $$f(-2)$$. (b) Find $$f(a + 1)$$ and simplify. (c) Find $$f(2x)$$ and $$2\,f(x)$$. For which x are they equal? (d) Simplify $$\dfrac{f(x + h) - f(x)}{h}$$ for $$h \neq 0$$. (e) Evaluate your result of (d) for $$x = 4$$ and $$h = 0.1$$, and compare it with a direct calculation.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "f of something": every x in the formula is replaced by the something, in brackets. Nothing else is needed, and nothing may be skipped.

(a) $$f(-2) = (-2)^2 - 3\,(-2) = 4 + 6 = 10$$.

(b) $$f(a + 1) = (a + 1)^2 - 3\,(a + 1) = a^2 + 2a + 1 - 3a - 3 = a^2 - a - 2$$.

(c) $$f(2x) = (2x)^2 - 3\,(2x) = 4x^2 - 6x$$, and $$2\,f(x) = 2x^2 - 6x$$. They are equal where $$4x^2 = 2x^2$$, which is only at $$x = 0$$. Doubling the input is not doubling the output.

(d) $$f(x + h) = x^2 + 2xh + h^2 - 3x - 3h$$. Subtract $$f(x) = x^2 - 3x$$: what is left is $$2xh + h^2 - 3h$$. Every term has a factor h, so

$$\frac{f(x + h) - f(x)}{h} = 2x + h - 3$$

(e) $$2 \times 4 + 0.1 - 3 = 5.1$$. Directly: $$f(4.1) = 16.81 - 12.3 = 4.51$$ and $$f(4) = 4$$, so the quotient is $$\frac{0.51}{0.1} = 5.1$$.

**Check.** (b) with $$a = 1$$: $$f(2) = 4 - 6 = -2$$, and $$1 - 1 - 2 = -2$$.

**Answer:** (a) 10. (b) $$a^2 - a - 2$$. (c) $$4x^2 - 6x$$ and $$2x^2 - 6x$$, equal only at 0. (d) $$2x + h - 3$$. (e) 5.1 both ways.

</details>

**3.** The seats of a cinema hall are numbered from 1 to 300, in rows of 24, beginning in row 1. (a) In which row is seat 157, and which place does it have in its row, counted from 1? (b) The same for seat 144. (c) Write formulas for the row and the place of seat n that are right for every n. (d) How many rows are there, and how many seats has the last one?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Things numbered in blocks of equal size: a quotient and a remainder. The numbering starts at 1 and not at 0, which is where the mistakes are made.

(a) $$157 = 6 \times 24 + 13$$. Six rows are full, so seat 157 is in row 7, at place 13.

(b) $$144 = 6 \times 24 + 0$$. Six rows are exactly full, so seat 144 is the last seat of row 6, at place 24. "Row 7, place 0" is what the bare quotient and remainder would say, and it is wrong.

(c) Shift the numbering to start at 0, divide, and shift back.

$$\text{row}(n) = \left\lfloor \frac{n - 1}{24} \right\rfloor + 1 = \left\lceil \frac{n}{24} \right\rceil$$

$$\text{place}(n) = \big((n - 1) \bmod 24\big) + 1$$

(d) $$\left\lceil \frac{300}{24} \right\rceil = \lceil 12.5 \rceil = 13$$ rows. Twelve full rows hold 288 seats, so the last row has 12.

**Check.** The edges of (c). Seat 1: row $$0 + 1 = 1$$, place $$0 + 1 = 1$$. Seat 24: row $$\lfloor \frac{23}{24} \rfloor + 1 = 1$$, place $$23 + 1 = 24$$. Seat 25: row 2, place 1.

**Answer:** (a) Row 7, place 13. (b) Row 6, place 24. (c) $$\text{row}(n) = \lceil n/24 \rceil$$ and $$\text{place}(n) = ((n - 1) \bmod 24) + 1$$. (d) 13 rows, with 12 seats in the last.

</details>

**4.** The graph of $$y = \sqrt{x}$$ is moved 4 to the left, then mirrored in the x-axis, then stretched by the factor 3 away from the x-axis, then moved up by 6. (a) Write the formula of the new graph. (b) Give its domain and its range. (c) Find its zero. (d) A classmate does the last two moves in the other order: up by 6 first, then the stretch by 3. Is the result the same?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Moves described in words. Each is one of the four changes to a formula. A move along the x-axis is written inside, at the x, and acts the opposite way to what it looks like.

(a) Follow the moves one at a time.

$$\begin{aligned} &\sqrt{x} \;\to\; \sqrt{x + 4} \;\to\; -\sqrt{x + 4} \\[4pt] &\quad \to\; -3\sqrt{x + 4} \;\to\; 6 - 3\sqrt{x + 4} \end{aligned}$$

(b) The root needs $$x + 4 \ge 0$$: the domain is $$[-4, \infty)$$. The root takes every value from 0 upwards, so $$6 - 3\sqrt{x + 4}$$ takes every value from 6 downwards: the range is $$(-\infty, 6]$$.

(c) $$6 - 3\sqrt{x + 4} = 0$$ gives $$\sqrt{x + 4} = 2$$, so $$x + 4 = 4$$ and $$x = 0$$.

(d) No. Up by 6 gives $$-\sqrt{x + 4} + 6$$, and the stretch then multiplies everything, the 6 included: $$18 - 3\sqrt{x + 4}$$. Its highest point is at the height 18, not 6. A shift and a stretch along the same axis cannot be swapped.

**Check.** Follow two points of $$y = \sqrt{x}$$ through the four moves. $$(0, 0) \to (-4, 0) \to (-4, 0) \to (-4, 0) \to (-4, 6)$$, and the formula gives $$6 - 3\sqrt{0} = 6$$ at −4. $$(4, 2) \to (0, 2) \to (0, -2) \to (0, -6) \to (0, 0)$$, which is the zero of (c).

**Answer:** (a) $$y = 6 - 3\sqrt{x + 4}$$. (b) Domain $$[-4, \infty)$$, range $$(-\infty, 6]$$. (c) $$x = 0$$. (d) No, the other order gives $$18 - 3\sqrt{x + 4}$$.

</details>

**5.** Three tables. For each, name the family, find the formula and answer the question.

(a) A sheet of paper is folded again and again.

| Folds | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| Thickness, in mm | 0.1 | 0.2 | 0.4 | 0.8 | 1.6 |

How thick would it be after 10 folds?

(b) A guitar string is shortened by pressing it down.

| Length, in cm | 65 | 52 | 44 | 32.5 | 26 |
| --- | --- | --- | --- | --- | --- |
| Frequency, in Hz | 110 | 137.5 | 162.5 | 220 | 275 |

Which length gives 330 Hz?

(c) The wind pushes on a road sign.

| Wind speed, in m/s | 10 | 20 | 30 | 40 |
| --- | --- | --- | --- | --- |
| Force, in N | 60 | 240 | 540 | 960 |

What is the force at 25 m/s, and at which speed is it 1,500 N?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Tables without a formula. Look at the top row first, then try the fingerprints: differences, ratios, products, the doubling test.

(a) Equal steps, and each thickness is twice the one before. Equal ratios mean an exponential: $$T(n) = 0.1 \cdot 2^n$$. After 10 folds: $$0.1 \times 1{,}024 = 102.4$$ mm, more than 10 cm. (Try it. A sheet of writing paper refuses after six or seven folds: the formula does not know that the folded sheet gets small and stiff while the stack gets thick.)

(b) The lengths are not equally spaced, so differences are of no use. The products are $$65 \times 110 = 7{,}150$$, $$52 \times 137.5 = 7{,}150$$, $$44 \times 162.5 = 7{,}150$$, $$32.5 \times 220 = 7{,}150$$ and $$26 \times 275 = 7{,}150$$. A constant product is inverse proportion: $$f = \dfrac{7{,}150}{L}$$. For 330 Hz: $$L = \frac{7{,}150}{330} \approx 21.7$$ cm.

(c) Twice the speed gives four times the force: $$\frac{240}{60} = 4$$ and $$\frac{960}{240} = 4$$. Since $$4 = 2^2$$, this is a power with $$p = 2$$, and $$c = \frac{60}{10^2} = 0.6$$: $$F = 0.6\,v^2$$. At 25 m/s: $$0.6 \times 625 = 375$$ N. For 1,500 N: $$v^2 = 2{,}500$$, so $$v = 50$$ m/s.

**Check.** (b) Half the string, from 65 to 32.5 cm, gives twice the frequency, 110 to 220 Hz, as inverse proportion demands. (c) The row that the fit did not use: $$0.6 \times 30^2 = 540$$.

**Answer:** (a) Exponential, $$0.1 \cdot 2^n$$, with 102.4 mm after 10 folds. (b) Inverse proportion, $$\frac{7{,}150}{L}$$, with about 21.7 cm for 330 Hz. (c) A power, $$0.6\,v^2$$, with 375 N at 25 m/s and 1,500 N at 50 m/s.

</details>

**6.** Let $$f(x) = \dfrac{2x + 3}{x - 1}$$. (a) Find the inverse function. (b) Give the domain and the range of f and of its inverse. (c) Check the inverse with $$x = 4$$. (d) Which input gives the output 2?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Which input gives this output", asked for every output at once. Write $$y = f(x)$$ and solve for x.

(a) $$y\,(x - 1) = 2x + 3$$, so $$xy - 2x = y + 3$$, so $$x\,(y - 2) = y + 3$$ and $$x = \dfrac{y + 3}{y - 2}$$. With the usual letter:

$$f^{-1}(x) = \frac{x + 3}{x - 2}$$

(b) f takes every x except 1. The inverse takes every x except 2. The range of each is the domain of the other: the range of f is all numbers except 2, and the range of $$f^{-1}$$ is all numbers except 1.

(c) $$f(4) = \frac{11}{3}$$, and $$f^{-1}\!\left(\frac{11}{3}\right) = \dfrac{\frac{11}{3} + 3}{\frac{11}{3} - 2} = \dfrac{\frac{20}{3}}{\frac{5}{3}} = 4$$.

(d) None. $$\frac{2x + 3}{x - 1} = 2$$ would need $$2x + 3 = 2x - 2$$, so $$3 = -2$$. The number 2 is the height of the horizontal asymptote of f, and it is exactly the number that the inverse cannot take in.

**Check.** The other direction: $$f^{-1}(5) = \frac{8}{3}$$, and $$f\!\left(\frac{8}{3}\right) = \dfrac{\frac{16}{3} + 3}{\frac{8}{3} - 1} = \dfrac{\frac{25}{3}}{\frac{5}{3}} = 5$$.

**Answer:** (a) $$f^{-1}(x) = \frac{x + 3}{x - 2}$$. (b) f: domain all $$x \neq 1$$, range all $$y \neq 2$$. The inverse: domain all $$x \neq 2$$, range all $$y \neq 1$$. (d) No input gives 2.

</details>

**7.** The graph shows the number of bikes at a bike-sharing station during one day.

{% include figure.html name="mix3-bikes" caption="Bikes at a station from 6:00 to 19:00." %}

(a) How many bikes are there at 8:00 and at 14:00? (b) When does the number fall, when does it rise, and when does it stay the same? (c) Find the average rate of change from 6:00 to 9:00, from 16:00 to 19:00, and over the whole day. (d) What happened at 11:00, and what does the graph give for exactly 11:00? (e) At which times were there exactly 10 bikes? Is "the time as a function of the number of bikes" a function? (f) The operator says: "Between 6:00 and 9:00, 18 bikes were taken from this station." Does the graph show that?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A graph without a formula. Read the axes, then the pieces: a slope is a rate, a jump is a sudden event, and a filled dot says which value counts.

(a) From 6:00 the line falls from 20 to 2 in three hours, which is 6 bikes an hour. At 8:00: $$20 - 12 = 8$$. From 13:00 the line falls from 16 to 10 in three hours, 2 an hour. At 14:00: $$16 - 2 = 14$$.

(b) It falls from 6:00 to 9:00 and from 13:00 to 16:00. It rises from 16:00 to 19:00, and at 11:00 in a jump. It stays the same from 9:00 to 11:00 and from 11:00 to 13:00.

(c) From 6:00 to 9:00: $$\frac{2 - 20}{3} = -6$$ bikes an hour. From 16:00 to 19:00: $$\frac{22 - 10}{3} = 4$$ bikes an hour. Over the whole day: $$\frac{22 - 20}{13} \approx 0.15$$ bikes an hour. The last number is correct and says almost nothing. An average over a stretch hides everything that happened inside it.

(d) The number jumps up by 14, from 2 to 16. So many riders do not arrive at the same moment, so the likely cause is a van. The graph itself shows only that there were 14 more bikes than just before. The dot at 16 is filled and the dot at 2 is hollow, so the graph gives 16 for exactly 11:00.

(e) On the first piece: $$20 - 6\,(t - 6) = 10$$ gives $$t - 6 = \frac{5}{3}$$ hours, which is 1 hour 40 minutes: 7:40. On the later pieces the number is 10 only at 16:00, where the falling and the rising lines meet. Two times for one number, so the time is not a function of the number of bikes. The jump at 11:00 passes 10 without taking it: at no moment were there 10 bikes then.

(f) No. The graph shows that there were 18 fewer bikes at 9:00 than at 6:00. That is the net change. If 30 bikes were taken and 12 were brought back, the graph would look the same.

**Check.** (e) At 7:40 the first formula gives $$20 - 6 \times \frac{5}{3} = 10$$.

**Answer:** (a) 8 and 14. (c) −6, +4 and about +0.15 bikes an hour. (d) A jump up by 14, most likely a delivery, and 16 bikes at 11:00. (e) At 7:40 and at 16:00, so it is not a function. (f) No, only the net change of 18.

</details>

**8.** Let $$f(x) = 2x + 1$$ and $$g(x) = x^2 - 4$$. (a) Find $$f \circ g$$ and $$g \circ f$$. (b) For which x is $$f(g(x)) = g(f(x))$$? (c) Write $$h(x) = \dfrac{1}{\sqrt{x^2 + 1}}$$ as a chain of three simple functions, and give its domain and its range.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The small circle: one function's output is the other's input. $$f \circ g$$ means g first.

(a) $$f(g(x)) = 2\,(x^2 - 4) + 1 = 2x^2 - 7$$. And $$g(f(x)) = (2x + 1)^2 - 4 = 4x^2 + 4x - 3$$.

(b) $$2x^2 - 7 = 4x^2 + 4x - 3$$ gives $$2x^2 + 4x + 4 = 0$$, so $$x^2 + 2x + 2 = 0$$, which is $$(x + 1)^2 + 1 = 0$$. A square plus 1 is never 0. The two orders do not agree for any x.

(c) First $$u = x^2 + 1$$, then the square root, then the reciprocal. *Domain:* $$x^2 + 1 \ge 1$$ for every x, so the root exists and is never 0. The domain is all real numbers. *Range:* the root is at least 1 and has no upper bound, so its reciprocal is at most 1 and greater than 0. The range is $$(0, 1]$$.

**Check.** (a) with $$x = 1$$. $$g(1) = -3$$ and $$f(-3) = -5$$, and the formula gives $$2 - 7 = -5$$. $$f(1) = 3$$ and $$g(3) = 5$$, and the formula gives $$4 + 4 - 3 = 5$$. (c) $$h(0) = 1$$, the top of the range.

**Answer:** (a) $$f(g(x)) = 2x^2 - 7$$ and $$g(f(x)) = 4x^2 + 4x - 3$$. (b) For no x. (c) Square and add 1, take the root, take the reciprocal. Domain: all real numbers. Range: $$(0, 1]$$.

</details>

**9.** True or false? Give a reason for each true statement and a counterexample for each false one.

(a) Every polynomial of the degree 5 has at least one real zero.

(b) Every polynomial of the degree 4 has at least one real zero.

(c) If $$p(2) = 0$$ for a polynomial p, then $$p(x) = (x - 2) \cdot q(x)$$ for some polynomial q.

(d) A polynomial whose only zeros are 1 and 3 is positive for all $$x > 3$$.

(e) A polynomial of the degree 3 can have exactly two different zeros.

(f) There is exactly one polynomial of the degree 3 with the zeros −1, 2 and 5 whose graph passes through $$(0, 20)$$.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Claims about a whole family. "Every" needs a reason that covers all members. "False" needs one member that breaks the claim.

(a) True. For an odd degree the two ends of the graph point in opposite directions, one up and one down. The graph of a polynomial has no breaks, so on the way from below the axis to above it, it must cross.

(b) False. $$x^4 + 1$$ is at least 1 everywhere.

(c) True. A zero and a factor are the same information: if $$p(2) = 0$$, the factor $$(x - 2)$$ can be split off.

(d) False. $$-(x - 1)(x - 3)$$ has only these zeros and is negative for $$x > 3$$. The zeros say where the sign can change. The leading coefficient says which sign it is.

(e) True. $$(x - 1)^2 (x - 3)$$ has the degree 3 and the zeros 1 and 3 only. The zero 1 counts twice.

(f) True. A cubic with three different zeros has the three factors and a number in front, and nothing else fits into the degree 3: $$a\,(x + 1)(x - 2)(x - 5)$$. At 0 this is $$a \times 1 \times (-2) \times (-5) = 10a$$, and $$10a = 20$$ gives $$a = 2$$. One value of a, so one polynomial.

**Check.** (f) $$2\,(x + 1)(x - 2)(x - 5)$$ at $$x = 0$$: $$2 \times 1 \times (-2) \times (-5) = 20$$. (d) at $$x = 4$$: $$-(3)(1) = -3$$.

**Answer:** (a) true. (b) false. (c) true. (d) false. (e) true. (f) true, it is $$2\,(x + 1)(x - 2)(x - 5)$$.

</details>

**10.** A town charges for water by the month: 1.50 for each of the first 10 cubic metres, 2.50 for each cubic metre above 10 and up to 30, and 4.00 for each cubic metre above 30. (a) Write the bill $$B(x)$$ for x cubic metres as a function in pieces. (b) Find the bills for 8, 24 and 40 cubic metres. (c) A household paid 70. How much water did it use? (d) A neighbour says: "I used 40 cubic metres. That puts me in the 4.00 band, so I paid 160." Find the mistake. (e) What did the neighbour pay for a cubic metre on average? (f) Write B in one line with max.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "For each of the first", "above ... and up to": a rule that changes at thresholds. A function in pieces, and each rate applies only to the part of the water inside its band.

(a) The first band costs at most $$10 \times 1.50 = 15$$. The second costs at most $$20 \times 2.50 = 50$$, so 65 is reached at 30 cubic metres.

$$B(x) = \begin{cases} 1.5\,x & \text{for } 0 \le x \le 10 \\[4pt] 15 + 2.5\,(x - 10) & \text{for } 10 < x \le 30 \\[4pt] 65 + 4\,(x - 30) & \text{for } x > 30 \end{cases}$$

(b) $$B(8) = 12$$. $$B(24) = 15 + 2.5 \times 14 = 50$$. $$B(40) = 65 + 4 \times 10 = 105$$.

(c) First find the piece. 70 is more than 65, so the third piece applies: $$65 + 4\,(x - 30) = 70$$ gives $$x - 30 = 1.25$$ and $$x = 31.25$$ cubic metres.

(d) The neighbour charged all 40 cubic metres at the rate of the highest band. Only the 10 cubic metres above 30 cost 4.00 each. The bill is 105.

(e) $$\frac{105}{40} = 2.625$$ for a cubic metre on average, although the last cubic metre cost 4.00.

(f) $$B(x) = 1.5\,x + \max(0,\ x - 10) + 1.5\,\max(0,\ x - 30)$$. Each max switches on the extra price of its band: 1.00 more above 10, and a further 1.50 above 30.

**Check.** The pieces meet: at 10 both give 15, and at 30 both give 65. The line with max at 40: $$60 + 30 + 15 = 105$$, and at 24: $$36 + 14 + 0 = 50$$.

**Answer:** (b) 12, 50 and 105. (c) 31.25 cubic metres. (d) Only the water above 30 cubic metres costs 4.00, so the bill is 105 and not 160. (e) 2.625. (f) $$1.5x + \max(0, x - 10) + 1.5\max(0, x - 30)$$.

</details>

**11.** Which of these rules are functions? Which of the functions have an inverse function?

(a) To each pupil of a school, the pupil's locker. Every pupil has exactly one locker, and some lockers are shared by two pupils.

(b) To each locker of that school, the pupil who uses it.

(c) To each day of last year, the highest temperature measured at a weather station on that day.

(d) To each temperature, the day of last year on which it was the highest temperature of the day.

(e) To each real number $$x \ge 0$$, the number y with $$y^2 = x$$.

(f) To each real number x, the number y with $$y^3 = x$$.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The test for a function: every input of the domain has exactly one output. The test for an inverse: in addition, no output is used twice.

(a) A function: one locker for each pupil. It has no inverse, because two pupils who share a locker are two inputs with the same output.

(b) Not a function. A shared locker has two pupils, and "the pupil" does not exist for it.

(c) A function: one highest temperature for each day. It has no inverse unless no two days of the year had the same highest temperature, which is very unlikely for 365 readings.

(d) Not a function, for the reason just given: a temperature can belong to several days, and most temperatures belong to none.

(e) Not a function. For $$x = 9$$ both 3 and −3 have the square 9. It becomes the function $$\sqrt{x}$$ once the rule says "the number $$y \ge 0$$".

(f) A function. Every real number has exactly one cube root: $$y = \sqrt[3]{x}$$. It has an inverse, the function $$y \mapsto y^3$$, because different numbers have different cubes.

**Check.** (b) is the rule of (a) turned round, and (d) is (c) turned round. A rule turned round is a function exactly when the first rule never uses an output twice. That is the same finding from both sides.

**Answer:** (a), (c) and (f) are functions. Of these only (f) has an inverse function.

</details>

**12.** On five summer evenings a student counts how often a cricket chirps in a minute and reads the thermometer.

| Chirps in a minute N | 60 | 90 | 120 | 150 | 180 |
| --- | --- | --- | --- | --- | --- |
| Temperature T, in °C | 12.8 | 17.0 | 21.0 | 25.3 | 29.4 |

(a) Which family fits? (b) Fit it with the first and the last evening, and find the residuals of the other three. (c) Is the temperature proportional to the number of chirps? (d) Tonight it is 20 °C. How many chirps in a minute do you expect? (e) What does your formula give for a cricket that does not chirp at all? Would you trust it?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A table of measurements with equal steps. First differences, then a fit, then the residuals. Part (d) asks for the input that belongs to an output: the fitted function is used backwards.

(a) The first differences are 4.2, 4.0, 4.3 and 4.1. They scatter around 4.15 without a trend. A line.

(b) The slope is $$\frac{29.4 - 12.8}{180 - 60} = \frac{16.6}{120} \approx 0.1383$$ degrees for each chirp. Through the first evening: $$T = 12.8 + 0.1383\,(N - 60)$$, which is

$$T(N) = 4.5 + 0.1383\,N$$

It gives 16.95, 21.10 and 25.25 for the three evenings between. The residuals, measured minus formula, are +0.05, −0.10 and +0.05 degrees. They are as small as the thermometer reads, and their signs are mixed.

(c) No. From 60 to 120 chirps the number doubles, and the temperature goes from 12.8 to 21.0, which is not double. The line does not pass through the origin: it has the intercept 4.5. What is proportional to the chirps is the temperature above 4.5 degrees.

(d) Solve for N: $$N = \frac{T - 4.5}{0.1383}$$. For 20 °C: $$\frac{15.5}{0.1383} \approx 112$$ chirps in a minute.

(e) $$T(0) = 4.5$$ °C. Taken literally, the formula says that crickets fall silent at 4.5 degrees. The coldest evening in the table had 12.8 degrees, so this is far outside the data, and nothing in the table says that the line goes on. An insect is not a thermometer all the way down. The formula can be used between 60 and 180 chirps.

A rule of this kind was published by the physicist Amos Dolbear in 1897, under the title "The Cricket as a Thermometer".

**Check.** (d) Put 112 back in: $$4.5 + 0.1383 \times 112 \approx 20.0$$. And 20 °C lies between the evenings with 17.0 and 21.0, where 112 lies between 90 and 120.

**Answer:** (a) A line. (b) $$T = 4.5 + 0.1383\,N$$, with the residuals +0.05, −0.10 and +0.05 °C. (c) No, the line has an intercept. (d) About 112. (e) 4.5 °C, which should not be trusted, because it lies far outside the measured evenings.

</details>

## Problems 13 to 24

**13.** Let $$r(x) = \dfrac{2x^2 - 8}{x^2 - x - 2}$$. (a) Find the domain. (b) Find every hole and every vertical asymptote. (c) Find the zeros and the y-intercept. (d) What does the graph do far out? (e) Does the graph ever meet its horizontal asymptote? (f) Solve $$r(x) > 0$$.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A quotient of two polynomials. Factor the top and the bottom before anything else: every question is answered by the factors.

$$r(x) = \frac{2\,(x - 2)(x + 2)}{(x - 2)(x + 1)}$$

(a) The bottom is zero at 2 and at −1. The domain is all real numbers except −1 and 2.

(b) The factor $$(x - 2)$$ is in the top and in the bottom. It cancels, and for every x of the domain $$r(x) = \dfrac{2\,(x + 2)}{x + 1}$$. At $$x = 2$$ the graph has a hole, at the height $$\frac{2 \times 4}{3} = \frac{8}{3}$$. The factor $$(x + 1)$$ stays in the bottom only: a vertical asymptote at $$x = -1$$.

(c) The top of the simplified form is zero at $$x = -2$$. That is the only zero: $$x = 2$$ is not one, because r is not defined there. The y-intercept is $$r(0) = \frac{-8}{-2} = 4$$.

(d) The top and the bottom have the degree 2, so the graph approaches the ratio of the leading coefficients: the horizontal asymptote $$y = 2$$.

(e) $$\frac{2\,(x + 2)}{x + 1} = 2$$ would need $$2x + 4 = 2x + 2$$, so $$4 = 2$$. Never.

(f) A sign chart for $$\frac{2\,(x + 2)}{x + 1}$$ with the marks −2 and −1.

| | $$x < -2$$ | $$-2 < x < -1$$ | $$x > -1$$ |
| --- | --- | --- | --- |
| $$x + 2$$ | − | + | + |
| $$x + 1$$ | − | − | + |
| $$r(x)$$ | + | − | + |

So $$r(x) > 0$$ for $$x < -2$$ and for $$x > -1$$, with the hole taken out: $$(-\infty, -2) \cup (-1, 2) \cup (2, \infty)$$.

**Check.** One number from each column, in the first formula. $$r(-3) = \frac{18 - 8}{9 + 3 - 2} = 1$$, positive. $$r(-1.5) = \frac{4.5 - 8}{2.25 + 1.5 - 2} = \frac{-3.5}{1.75} = -2$$, negative. $$r(0) = 4$$, positive.

**Answer:** (a) All real numbers except −1 and 2. (b) A hole at $$(2, \frac{8}{3})$$ and a vertical asymptote at $$x = -1$$. (c) The zero −2, and the y-intercept 4. (d) It approaches $$y = 2$$. (e) No. (f) $$(-\infty, -2) \cup (-1, 2) \cup (2, \infty)$$.

</details>

**14.** On a winter weekday a city needs $$D(t)$$ megawatts of electricity, where t is the time in hours after midnight. The demand is highest at $$t = 19$$, with 800 megawatts. Write each of the following as a function built from D, and give the time and the height of its peak.

(a) The population grows by 10%, and everyone behaves as before.

(b) A factory that runs evenly day and night adds 50 megawatts.

(c) The same day, with the time s counted in hours after 6:00 in the morning.

(d) The same day, with the demand in kilowatts and the time m in minutes after midnight.

(e) A new habit moves everything that people do two hours later in the day.

(f) Which of the five changes move the time of the peak, and which change its height?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A function without a formula, changed by a number outside or inside. Those are the four moves of a graph. Test each answer with the one point that is known, the peak.

(a) Every output is multiplied: $$1.1 \cdot D(t)$$. The peak is 880 megawatts at $$t = 19$$.

(b) Every output is raised: $$D(t) + 50$$. The peak is 850 megawatts at $$t = 19$$.

(c) The time after midnight is $$t = s + 6$$. So the function is $$D(s + 6)$$. The peak is 800 megawatts at $$s = 13$$, which is still 19:00 on the clock.

(d) m minutes are $$\frac{m}{60}$$ hours, and a megawatt is 1,000 kilowatts: $$1{,}000 \cdot D\!\left(\frac{m}{60}\right)$$. The peak is 800,000 kilowatts at $$m = 1{,}140$$.

(e) What happened at the time t before now happens two hours later. So the demand at the time t is what it used to be two hours earlier: $$D(t - 2)$$. The peak is 800 megawatts at $$t = 21$$.

(f) The changes outside, (a) and (b), change the height and leave the time alone. The changes inside, (c) and (e), move the time and leave the height alone. (d) does both, and changes nothing real: it is the same day in other units.

**Check.** Put the new peak time into each inside change. It must hand the number 19 to D. (c) $$13 + 6 = 19$$. (d) $$\frac{1{,}140}{60} = 19$$. (e) $$21 - 2 = 19$$. The plus sign in (c) moves the peak to a smaller number, and the minus sign in (e) moves it to a larger one.

*And the domain?* D knows the times from 0 to 24. A change inside moves the domain in the same way as the peak: $$D(s + 6)$$ takes the s from −6 to 18, and $$D(t - 2)$$ takes the t from 2 to 26. For the first two hours of the new day, (e) needs the evening of the day before, which D does not describe. The changes outside leave the domain alone.

**Answer:** (a) $$1.1\,D(t)$$: 880 at 19. (b) $$D(t) + 50$$: 850 at 19. (c) $$D(s + 6)$$: 800 at $$s = 13$$. (d) $$1{,}000\,D(\frac{m}{60})$$: 800,000 at $$m = 1{,}140$$. (e) $$D(t - 2)$$: 800 at 21. (f) (c), (d) and (e) change the time, and (a), (b) and (d) the height.

</details>

**15.** An ice-cream kiosk has found that its profit for a day depends on the price p of a cone: $$P(p) = -20p^2 + 200p - 320$$, for prices from 2 to 8. (a) Find the profit at the prices 2, 5 and 8. (b) The owner wants a profit of 100. Which prices give it? (c) Why has P no inverse function on the prices from 2 to 8? (d) The owner decides never to charge more than 5. Find the inverse function of P for the prices from 2 to 5, with its domain. (e) Use it to find the price for a profit of 135.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Which price gives this profit" is a question backwards, for a function that rises and then falls. An inverse exists only on a stretch where no profit occurs twice.

(a) $$P(2) = -80 + 400 - 320 = 0$$. $$P(5) = -500 + 1{,}000 - 320 = 180$$. $$P(8) = -1{,}280 + 1{,}600 - 320 = 0$$.

(b) $$-20p^2 + 200p - 320 = 100$$. Divide by −20 and collect: $$p^2 - 10p + 21 = 0$$, so $$(p - 3)(p - 7) = 0$$. The prices 3 and 7 both give a profit of 100.

(c) Part (b) is the reason. Two inputs with the same output cannot be told apart from the output. The graph is a hill, and a horizontal line below the top meets it twice.

(d) Complete the square: $$P = -20\,(p - 5)^2 + 180$$. Solve for p:

$$\begin{aligned} &(p - 5)^2 = \frac{180 - P}{20} \\[4pt] &\text{so}\quad p - 5 = \pm\sqrt{\frac{180 - P}{20}} \end{aligned}$$

For prices up to 5 the left side is negative or zero, so the minus sign is the right one.

$$p = 5 - \sqrt{\frac{180 - P}{20}} \qquad \text{for } 0 \le P \le 180$$

The domain of the inverse is the range of P on this stretch: the profits from 0 to 180.

(e) $$p = 5 - \sqrt{\frac{45}{20}} = 5 - \sqrt{2.25} = 5 - 1.5 = 3.5$$.

**Check.** $$P(3.5) = -20 \times 12.25 + 700 - 320 = 135$$. The edges of (d): a profit of 0 gives $$5 - \sqrt{9} = 2$$, and a profit of 180 gives 5. The inverse at 100 gives $$5 - \sqrt{4} = 3$$, the lower of the two prices of (b).

**Answer:** (a) 0, 180 and 0. (b) 3 and 7. (c) Each profit below 180 belongs to two prices. (d) $$p = 5 - \sqrt{\frac{180 - P}{20}}$$ for profits from 0 to 180. (e) 3.50.

</details>

**16.** Four graphs, drawn on grids in which every square is 1 by 1, and eight formulas. Find the formula of each graph. For each formula that you reject, say what its graph would show instead.

{% include figure.html name="mix3-match" caption="Four graphs. Every square of a grid is 1 by 1, and the axes cross at the origin." %}

$$\begin{aligned} &\text{(1)}\ \ x^3 - 3x \\[4pt] &\text{(2)}\ \ 3x - x^3 \\[4pt] &\text{(3)}\ \ \frac{x + 1}{x - 1} \\[4pt] &\text{(4)}\ \ \frac{x - 1}{x + 1} \end{aligned}$$

$$\begin{aligned} &\text{(5)}\ \ \lvert x - 1 \rvert - 2 \\[4pt] &\text{(6)}\ \ \lvert x + 1 \rvert - 2 \\[4pt] &\text{(7)}\ \ \frac{3}{x^2 + 1} \\[4pt] &\text{(8)}\ \ 3 - x^2 \end{aligned}$$

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A match of graphs and formulas is decided by features, not by plotting many points: the ends, the zeros, the asymptotes, the corners.

*Graph A* is smooth, passes through the origin, and has a hill, a valley and three zeros. That is a cubic: (1) or (2). Far to the right the graph rises, so the leading term is $$+x^3$$: formula **(1)**. The graph of (2) is the mirror image and falls on the right.

*Graph B* has a vertical asymptote at $$x = 1$$, where a bottom must be zero: formula **(3)**. Its zero is at −1, where the top of (3) is zero. Formula (4) would have its asymptote at −1 and its zero at 1.

*Graph C* has a corner, so it holds an absolute value: (5) or (6). The corner is at $$(1, -2)$$. The inside of the bars is zero there: $$\lvert x - 1 \rvert$$, formula **(5)**. Formula (6) has its corner at $$(-1, -2)$$.

*Graph D* has its top at $$(0, 3)$$, which fits both (7) and (8). But the graph never meets the x-axis and flattens towards it on both sides. Formula **(7)** does that: its top is 3 and its bottom grows without bound. The graph of (8) is a parabola that crosses the axis near ±1.7 and keeps falling.

**Check.** One point of each. A: $$1 - 3 = -2$$ at $$x = 1$$, the valley. B: $$\frac{0 + 1}{0 - 1} = -1$$ at $$x = 0$$. C: $$\lvert 3 - 1 \rvert - 2 = 0$$ at $$x = 3$$, the right zero. D: $$\frac{3}{1 + 1} = 1.5$$ at $$x = 1$$.

**Answer:** A is (1), B is (3), C is (5) and D is (7).

</details>

**17.** Two job offers start at 30,000 a year. Offer A raises the salary by 1,200 every year. Offer B raises it by 4% every year. (a) Make a table of both salaries for the years 0 to 3. (b) Name the two families and write the formulas. (c) What does each offer pay in the year 10? (d) In which year does B first pay over 1,000 more than A? (e) A friend says: "4% of 30,000 is 1,200. The two offers are the same." Find the mistake.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "By 1,200 every year" adds the same amount in each step. "By 4% every year" multiplies by the same number in each step. A line and an exponential.

(a)

| Year | 0 | 1 | 2 | 3 |
| --- | --- | --- | --- | --- |
| Offer A | 30,000 | 31,200 | 32,400 | 33,600 |
| Offer B | 30,000 | 31,200 | 32,448 | 33,745.92 |

(b) A is linear: $$A(t) = 30{,}000 + 1{,}200\,t$$. B is exponential: $$B(t) = 30{,}000 \cdot 1.04^{\,t}$$.

(c) $$A(10) = 42{,}000$$. $$B(10) = 30{,}000 \times 1.04^{10} = 30{,}000 \times 1.48024 \approx 44{,}407$$.

(d) Go on with the table. Each salary of B is 1.04 times the one before.

| Year | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- |
| Offer A | 34,800 | 36,000 | 37,200 | 38,400 |
| Offer B | 35,095.76 | 36,499.59 | 37,959.57 | 39,477.95 |
| B minus A | 295.76 | 499.59 | 759.57 | 1,077.95 |

In the year 7.

(e) The friend compared the first raise only. The 4% of offer B are taken from the salary of the year before, which grows. The second raise is 4% of 31,200, which is 1,248, and every raise is larger than the last. The two tables agree in their first two entries and in no later one. Two points cannot tell a line from an exponential.

**Check.** The fingerprints in the table of (a). Offer A: the differences are 1,200 and 1,200 and 1,200. Offer B: the ratios are $$\frac{31{,}200}{30{,}000} = 1.04$$ and $$\frac{32{,}448}{31{,}200} = 1.04$$.

**Answer:** (b) $$A(t) = 30{,}000 + 1{,}200t$$, linear, and $$B(t) = 30{,}000 \cdot 1.04^t$$, exponential. (c) 42,000 and about 44,407. (d) In the year 7. (e) The raises of B grow, because each is 4% of a salary that has grown.

</details>

**18.** Find the domain and the range of each function. (a) $$g(x) = \sqrt{6 - 2x}$$. (b) $$h(x) = \dfrac{1}{x^2 - 9}$$. (c) $$k(x) = \dfrac{x - 3}{x^2 - 9}$$.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The domain: what may go in. Look for roots of negative numbers and for bottoms that are zero. The range: what can come out. Build it from the inside outwards.

(a) *Domain:* $$6 - 2x \ge 0$$, so $$x \le 3$$. *Range:* as x runs through the domain, $$6 - 2x$$ takes every value from 0 upwards, and so does its root. The range is $$[0, \infty)$$.

(b) *Domain:* the bottom is zero at 3 and at −3. All real numbers except ±3. *Range:* write $$u = x^2 - 9$$. A square is at least 0, so u takes every value from −9 upwards, and 0 is not allowed. For $$u > 0$$ the reciprocal $$\frac{1}{u}$$ takes every positive value. For $$-9 \le u < 0$$ it takes every value from $$-\frac{1}{9}$$ downwards. The range is $$\left(-\infty, -\frac{1}{9}\right] \cup (0, \infty)$$. No input gives a value between $$-\frac{1}{9}$$ and 0, or 0 itself.

(c) *Domain:* the same bottom, so all real numbers except ±3. On the domain the factor $$(x - 3)$$ cancels: $$k(x) = \dfrac{1}{x + 3}$$ for $$x \neq 3$$. *Range:* $$\frac{1}{x + 3}$$ takes every value except 0. But the input 3 is not allowed, and it is the only input for which $$\frac{1}{x + 3}$$ would be $$\frac{1}{6}$$. So that value is missing too: the graph has a hole at $$(3, \frac{1}{6})$$. The range is all real numbers except 0 and $$\frac{1}{6}$$.

**Check.** (b) The top of the middle branch: $$h(0) = -\frac{1}{9}$$. A value in the gap, such as $$-\frac{1}{20}$$, would need $$x^2 - 9 = -20$$, so $$x^2 = -11$$. Impossible. (c) $$\frac{1}{x + 3} = \frac{1}{6}$$ has the single solution $$x = 3$$.

**Answer:** (a) Domain $$(-\infty, 3]$$, range $$[0, \infty)$$. (b) Domain all $$x \neq \pm 3$$, range $$(-\infty, -\frac{1}{9}] \cup (0, \infty)$$. (c) Domain all $$x \neq \pm 3$$, range all real numbers except 0 and $$\frac{1}{6}$$.

</details>

**19.** A temperature sensor gives a voltage v between 0.30 and 0.90 volts, and the temperature in °C is $$T(v) = 100v - 50$$. A controller sets the power of a heater, in watts, from the temperature: $$H(T) = \min\big(2{,}000,\ \max(0,\ 150\,(21 - T))\big)$$. (a) Which temperatures can the sensor report? (b) Find the power at 23 °C, at 15 °C and at 5 °C. (c) Write H in pieces. (d) Write the power as a function of the voltage. (e) At which voltages is the heater off, and at which does it run at full power?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The output of one device is the input of the next: a chain. The min and the max around the middle formula are a clamp, which is a function in three pieces.

(a) T is a rising line, so its range comes from the ends: $$T(0.30) = -20$$ and $$T(0.90) = 40$$. From −20 °C to 40 °C.

(b) At 23 °C: $$150 \times (-2) = -300$$, and $$\max(0, -300) = 0$$. The heater is off. At 15 °C: $$150 \times 6 = 900$$ watts. At 5 °C: $$150 \times 16 = 2{,}400$$, and $$\min(2{,}000,\ 2{,}400) = 2{,}000$$ watts.

(c) The middle formula is 0 at $$T = 21$$. It reaches 2,000 where $$21 - T = \frac{2{,}000}{150} = 13\tfrac{1}{3}$$, at $$T = 7\tfrac{2}{3}$$.

$$H(T) = \begin{cases} 2{,}000 & \text{for } T \le 7\tfrac{2}{3} \\[4pt] 150\,(21 - T) & \text{for } 7\tfrac{2}{3} < T < 21 \\[4pt] 0 & \text{for } T \ge 21 \end{cases}$$

(d) Put $$T(v)$$ in for T: $$150\,(21 - (100v - 50)) = 150\,(71 - 100v) = 10{,}650 - 15{,}000\,v$$.

$$\begin{aligned} &H(T(v)) = \min\big(2{,}000, \\[4pt] &\qquad \max(0,\ 10{,}650 - 15{,}000\,v)\big) \end{aligned}$$

(e) Off where $$10{,}650 - 15{,}000\,v \le 0$$: for $$v \ge 0.71$$ volts. Full power where $$10{,}650 - 15{,}000\,v \ge 2{,}000$$: for $$v \le \frac{8{,}650}{15{,}000} \approx 0.577$$ volts.

**Check.** Through the chain and through the formula of (d), for $$v = 0.65$$. The chain: $$T = 15$$ and $$H = 900$$. The formula: $$10{,}650 - 9{,}750 = 900$$. The thresholds of (e) agree with (c): $$T(0.71) = 21$$ and $$T(0.577) = 7.7$$.

**Answer:** (a) From −20 to 40 °C. (b) 0, 900 and 2,000 watts. (d) $$\min(2{,}000, \max(0, 10{,}650 - 15{,}000v))$$. (e) Off from 0.71 volts upwards, and at full power up to about 0.577 volts.

</details>

**20.** Let $$p(x) = -x\,(x - 2)^2\,(x + 3)$$. (a) Give the degree, the leading term and the behaviour far out. (b) List the zeros and say what the graph does at each. (c) Make a sign chart. (d) Solve $$p(x) \ge 0$$. (e) A student gives $$[-3, 0]$$ as the answer to (d). What is missing?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A polynomial that is already in factors. The zeros and their multiplicities can be read off, and an inequality is settled by a sign chart.

(a) The degrees of the factors add up: $$1 + 2 + 1 = 4$$. The leading term is $$-x \cdot x^2 \cdot x = -x^4$$. An even degree with a negative leading coefficient: the graph goes down at both ends.

(b) The zeros are −3, 0 and 2. At −3 and at 0 the factor appears once, and the graph crosses the axis. At 2 the factor appears twice, and the graph touches the axis and turns back.

(c)

| | $$x < -3$$ | $$-3 < x < 0$$ | $$0 < x < 2$$ | $$x > 2$$ |
| --- | --- | --- | --- | --- |
| $$-x$$ | + | + | − | − |
| $$(x - 2)^2$$ | + | + | + | + |
| $$x + 3$$ | − | + | + | + |
| $$p(x)$$ | − | + | − | − |

(d) p is positive between −3 and 0, and it is zero at −3, 0 and 2. So $$p(x) \ge 0$$ on $$[-3, 0]$$ and at the single point 2: $$[-3, 0] \cup \{2\}$$.

(e) The point 2. The inequality allows equality, and $$p(2) = 0$$. A zero at which the graph only touches the axis lies on its own, with negative values on both sides, and is easily lost.

**Check.** One number from each column. $$p(-4) = 4 \times 36 \times (-1) = -144$$. $$p(-1) = 1 \times 9 \times 2 = 18$$. $$p(1) = -1 \times 1 \times 4 = -4$$. $$p(3) = -3 \times 1 \times 6 = -18$$. The signs are −, +, −, −, as in the chart, and the ends are negative, as (a) said.

**Answer:** (a) Degree 4, leading term $$-x^4$$, down at both ends. (b) Crosses at −3 and at 0, touches at 2. (d) $$[-3, 0] \cup \{2\}$$. (e) The single point 2.

</details>

**21.** The calendar's rule: a year is a leap year if its number is divisible by 4. But a year divisible by 100 is not a leap year. But a year divisible by 400 is one after all. (a) Write the rule as a function $$L(y)$$ with the values 1 and 0, using remainders. (b) Find L for 1900, 2000, 2024 and 2100. (c) How many leap years are there from 1901 to 2100, both included? (d) How many are there in any 400 years in a row, and how long is a year of this calendar on average?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A rule with an exception and an exception to the exception: a function in pieces, with the conditions written as remainders. "How many multiples in a range" is a difference of two floors.

(a) The rule asks its questions from the rarest to the most common:

$$L(y) = \begin{cases} 1 & \text{if } y \bmod 400 = 0 \\ 0 & \text{if } y \bmod 100 = 0 \text{ and } y \bmod 400 \neq 0 \\ 1 & \text{if } y \bmod 4 = 0 \text{ and } y \bmod 100 \neq 0 \\ 0 & \text{otherwise} \end{cases}$$

(b) 1900: divisible by 100 and not by 400, so 0. 2000: divisible by 400, so 1. 2024: divisible by 4 and not by 100, so 1. 2100: divisible by 100 and not by 400, so 0.

(c) Count the multiples up to 2100 and take away those up to 1900.

- Multiples of 4: $$\lfloor \frac{2100}{4} \rfloor - \lfloor \frac{1900}{4} \rfloor = 525 - 475 = 50$$.
- Multiples of 100: $$21 - 19 = 2$$, the years 2000 and 2100.
- Multiples of 400: $$\lfloor \frac{2100}{400} \rfloor - \lfloor \frac{1900}{400} \rfloor = 5 - 4 = 1$$, the year 2000.

Leap years: $$50 - 2 + 1 = 49$$.

(d) In 400 years in a row there are 100 multiples of 4, of which 4 are multiples of 100, of which 1 is a multiple of 400: $$100 - 4 + 1 = 97$$ leap years. The average year has $$365 + \frac{97}{400} = 365.2425$$ days.

**Check.** (c) by another way. The multiples of 4 from 1904 to 2096 number $$\frac{2096 - 1904}{4} + 1 = 49$$, and all of them are leap years, 2000 included. The only other multiple of 4 in the range is 2100, which is not one.

**Answer:** (b) 0, 1, 1 and 0. (c) 49. (d) 97 leap years, and 365.2425 days on average.

</details>

**22.** A function f is *even* if $$f(-x) = f(x)$$ for every x of its domain, and *odd* if $$f(-x) = -f(x)$$. (a) Prove: if f and g are odd, then $$f \circ g$$ is odd. (b) Prove: if f and g are odd, then the product $$f \cdot g$$ is even. (c) Is the sum of an even function and an odd function even, odd or neither? (d) Prove: an even function whose domain holds some number $$a \neq 0$$ has no inverse function.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Prove" with a definition in the first line. As in Stage 2: write down what is assumed and what is to be shown in the words of the definition, and use the assumption where the expression offers it.

(a) *To show:* $$f(g(-x)) = -f(g(x))$$. Because g is odd, $$g(-x) = -g(x)$$. So $$f(g(-x)) = f(-g(x))$$. Because f is odd, $$f(-u) = -f(u)$$ for every u, also for $$u = g(x)$$. So $$f(-g(x)) = -f(g(x))$$. ∎

(b) *To show:* $$f(-x)\,g(-x) = f(x)\,g(x)$$. Both are odd, so $$f(-x)\,g(-x) = (-f(x)) \cdot (-g(x)) = f(x)\,g(x)$$. ∎

(c) Neither, in general. Take $$x^2 + x$$. At 1 it is 2, and at −1 it is 0. For an even function the two values would be equal, and for an odd one they would be opposite. The sum is even or odd only in the cases where one of the two parts is zero everywhere.

(d) The domain of an even function holds −a whenever it holds a, or $$f(-a)$$ would mean nothing. Since $$a \neq 0$$, the numbers a and −a are different. And $$f(-a) = f(a)$$ by the definition. Two different inputs have the same output, so f has no inverse function. ∎

**Check.** An example for (a) and (b): $$f(x) = x^3$$ and $$g(x) = 2x$$, both odd. The chain is $$(2x)^3 = 8x^3$$, which is odd. The product is $$2x^4$$, which is even. An example for (d): $$x^2$$ takes the value 4 at 2 and at −2.

**Answer:** (a) and (b) are proved above. (c) Neither in general, as $$x^2 + x$$ shows. (d) An even function takes the same value at a and at −a.

</details>

**23.** How many squares of all sizes can be found on a grid of n by n small squares? Counting gives this table.

| n | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| Squares of all sizes | 1 | 5 | 14 | 30 | 55 |

(a) Confirm the entry for $$n = 3$$ by counting the squares of each size. (b) Find the family and the formula from the table. (c) How many squares are there on a chessboard, with $$n = 8$$? (d) Is your formula now proved for every n? What would prove it?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A table of counts with equal steps: take differences until they settle. A count also has a reason, and the reason is what turns a fit into a fact.

(a) On a 3 by 3 grid there are 9 squares of the side 1, 4 squares of the side 2 and 1 square of the side 3: $$9 + 4 + 1 = 14$$.

(b) First differences: 4, 9, 16, 25. Second differences: 5, 7, 9. Third differences: 2, 2. Equal third differences point to a cubic, with $$6a = 2$$, so $$a = \frac{1}{3}$$.

Take $$\frac{1}{3}n^3$$ away from each count: $$\frac{2}{3},\ \frac{7}{3},\ 5,\ \frac{26}{3},\ \frac{40}{3}$$. In thirds these are 2, 7, 15, 26, 40, with the differences 5, 8, 11, 14 and the second differences 3, 3, 3. That is 1 in whole units, so the quadratic term has $$2b = 1$$ and $$b = \frac{1}{2}$$.

Take $$\frac{1}{2}n^2$$ away as well: $$\frac{1}{6},\ \frac{2}{6},\ \frac{3}{6},\ \frac{4}{6},\ \frac{5}{6}$$. That is $$\frac{n}{6}$$, with nothing left over.

$$S(n) = \frac{n^3}{3} + \frac{n^2}{2} + \frac{n}{6} = \frac{n\,(n + 1)(2n + 1)}{6}$$

(c) $$S(8) = \frac{8 \times 9 \times 17}{6} = 204$$.

(d) No. A cubic has four parameters, so five counts test it once. The fit is a good guess and nothing more. A reason proves it. A square of the side k fits into the grid in $$n - k + 1$$ positions across and as many down, so there are $$(n - k + 1)^2$$ of them. Adding up over all sides: $$S(n) = 1^2 + 2^2 + \dots + n^2$$. This explains why the first differences in (b) were the squares 4, 9, 16 and 25: each larger grid adds $$n^2$$. The formula has the same property:

$$\begin{aligned} &S(n) - S(n - 1) \\[4pt] &\quad = \frac n6\,\big[(n + 1)(2n + 1) - (n - 1)(2n - 1)\big] \end{aligned}$$

The square bracket is $$(2n^2 + 3n + 1) - (2n^2 - 3n + 1) = 6n$$, so the difference is $$\frac{n \cdot 6n}{6} = n^2$$.

It starts right, with $$S(1) = 1$$, and it grows by $$n^2$$ at every step, as the count does. So the two agree for every n. Stage 5 turns this kind of argument into a method called induction.

**Check.** Four counts fix a cubic, so the fifth is a test of the finished formula: $$S(5) = \frac{5 \times 6 \times 11}{6} = 55$$. And the chessboard by the sum: $$64 + 49 + 36 + 25 + 16 + 9 + 4 + 1 = 204$$.

**Answer:** (b) A cubic, $$S(n) = \frac{n(n + 1)(2n + 1)}{6}$$. (c) 204. (d) Not by the table. It is proved by the reason that the count is $$1^2 + 2^2 + \dots + n^2$$, together with the check that the formula grows by $$n^2$$ at each step.

</details>

**24.** Under water the pressure rises by 1 bar for every 10 metres: at the depth d, in metres, it is $$p(d) = 1 + 0.1\,d$$ bar. By Boyle's law, from the paper of [lesson 3.9](/math/functions/choosing-a-function/), an amount of air that fills 6 litres at 1 bar fills $$V(p) = \dfrac{6}{p}$$ litres at the pressure p.

(a) Write the volume of this air as a function of the depth, and simplify. (b) Find the volume at 10 m and at 30 m. (c) Find the depth as a function of the volume. At which depth does the air fill 2 litres? (d) To which family does your function of (a) belong? Give its asymptotes and say which of them matter for a diver. (e) Find the average rate of change of the volume between 30 m and 20 m, and between 10 m and the surface. What do the two numbers tell a diver who is coming up? (f) A diver fills the lungs with 6 litres of air at 30 m and comes up without breathing out. How much space would this air take at the surface?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two functions in a row, depth to pressure and pressure to volume: a chain. The chain of a line and an inverse proportion is a rational function. Part (c) runs it backwards, and (e) reads its graph.

(a) $$V(p(d)) = \dfrac{6}{1 + 0.1\,d}$$. Multiply the top and the bottom by 10: $$W(d) = \dfrac{60}{d + 10}$$.

(b) $$W(10) = \frac{60}{20} = 3$$ litres. $$W(30) = \frac{60}{40} = 1.5$$ litres.

(c) $$W = \frac{60}{d + 10}$$ gives $$d + 10 = \frac{60}{W}$$, so $$d = \dfrac{60}{W} - 10$$, for volumes from 6 litres downwards. For 2 litres: $$30 - 10 = 20$$ m.

(d) It is $$\frac{a}{x - h} + k$$ from [lesson 3.7](/math/functions/rational-functions/), with $$a = 60$$, $$h = -10$$ and $$k = 0$$: an inverse proportion moved 10 to the left. The horizontal asymptote is $$W = 0$$: however deep, the air is squeezed further and never to nothing. The vertical asymptote is at $$d = -10$$, which would be 10 metres above the water. It lies outside the domain $$d \ge 0$$ and means nothing for a diver.

(e) Between 30 m and 20 m: $$\frac{2 - 1.5}{20 - 30} = -0.05$$ litres for each metre. Between 10 m and the surface: $$\frac{6 - 3}{0 - 10} = -0.3$$ litres for each metre. Coming up, the air expands by 0.05 litres for each metre at depth, and by 0.3 litres for each metre near the surface, six times as fast. The last ten metres are the ones in which the volume doubles.

(f) This is another amount of air, so the constant 6 does not apply. At 30 m the pressure is 4 bar, and $$V = \frac{c}{p}$$ with $$6 = \frac{c}{4}$$ gives $$c = 24$$. At the surface, at 1 bar, the air would take 24 litres, four times what the lungs hold. This is why the first rule of diving with compressed air is never to hold your breath on the way up.

**Check.** (c) against (b): the inverse gives $$\frac{60}{3} - 10 = 10$$ m for 3 litres and $$\frac{60}{1.5} - 10 = 30$$ m for 1.5 litres. (a) at the surface: $$W(0) = 6$$ litres, as given.

**Answer:** (a) $$W(d) = \frac{60}{d + 10}$$. (b) 3 litres and 1.5 litres. (c) $$d = \frac{60}{W} - 10$$, and 20 m for 2 litres. (d) A shifted inverse proportion, with the asymptote $$W = 0$$ that matters and $$d = -10$$ that does not. (e) −0.05 and −0.3 litres a metre: the air expands fastest near the surface. (f) 24 litres.

</details>

## After the twenty-four

Mark each problem: the answer agrees, and you could defend every step. Then sort your misses.

- **You did not see what kind of function it was.** Read the "Recognise it" lines of the misses again, and do those problems afresh in a week.
- **You saw it and lost the thread on the way.** Look for the step where it broke. In this stage it is most often a bracket left out when putting in (problem 2), a move along the x-axis made the wrong way round (problems 4 and 14), or a domain forgotten after cancelling (problems 13 and 18).
- **You stopped at the first answer.** Problems 3, 15, 18 and 20 each have a second case that is easy to miss: the full row, the second price, the missing value, the single point.
- **You trusted a formula too far.** Problems 12, 17 and 23 are about what a table can and cannot show. Step 8 of [lesson 3.9](/math/functions/choosing-a-function/) is the place to read again.

<details class="check" markdown="1">
<summary>Which lessons each problem draws on</summary>

| Problems | Lesson |
| --- | --- |
| 2, 11, 18 | [What a Function Is](/math/functions/what-a-function-is/) |
| 7, 16, 24 | [Reading a Graph](/math/functions/reading-a-graph/) |
| 4, 14, 22 | [Transformations](/math/functions/transformations/) |
| 8, 19, 22, 24 | [Composing Functions](/math/functions/composing-functions/) |
| 6, 11, 12, 15, 24 | [Inverse Functions](/math/functions/inverse-functions/) |
| 9, 16, 20, 23 | [Polynomial Functions](/math/functions/polynomial-functions/) |
| 1, 13, 16, 18, 24 | [Rational Functions](/math/functions/rational-functions/) |
| 3, 7, 10, 19, 21 | [Functions in Pieces](/math/functions/functions-in-pieces/) |
| 5, 12, 17, 23 | [Choosing a Function](/math/functions/choosing-a-function/) |

Several problems appear more than once, because they need two or three lessons at once.

</details>

With 19 or more right you are ready for the [paper lab](/math/functions/paper-lab/), in which a table of 24 galaxies from 1929 is fitted by hand.
