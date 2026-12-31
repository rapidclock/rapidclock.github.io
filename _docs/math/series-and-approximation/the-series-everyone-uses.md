---
title: "The Series Everyone Uses"
description: "A chip for twenty cents can add and multiply, and nothing else. It has no key for the sine, for the logarithm or for a root. With a handful of short sums it plays a bell tone all the same. You build the six series that calculators, programs and papers live on, each from the law by which its function changes, and you prove that the sum is the function and not only something close to it. You learn to make x small before you sum, to recognise a function by its coefficients, and to notice when a correct formula gives nonsense: the same chip finds a negative value for a number that can only be positive."
level: Intermediate
time: 4 h
math: true
prereqs:
  - /math/series-and-approximation/taylor-polynomials/
  - /math/series-and-approximation/power-series/
  - /math/advanced-algebra/binomial-theorem/
  - /math/integral-calculus/first-differential-equations/
next:
  - /math/series-and-approximation/eulers-formula-proved/
---

## The problem

You build an electronic music box. It should sound like a small bell. The tone t seconds after the stroke is a wave that fades away:

$$e^{-3t} \cdot \sin(2\pi \cdot 440\,t)$$

The chip inside costs twenty cents. It can add, subtract and multiply. It can divide, but slowly. That is all. It has no key for the sine, none for $$e^x$$, none for roots or logarithms. And it needs them all:

- the *wave* needs a sine, 44,100 times in every second,
- the *fading* needs $$e^{-3t}$$,
- a *melody* needs the step from one key of a piano to the next, which is the factor $$2^{1/12}$$,
- the *volume wheel* needs a logarithm, because the ear hears equal factors as equal steps.

An old hand in the firm writes four lines on a napkin:

| | with + and × | value | true |
| --- | --- | --- | --- |
| sin 0.6 | 0.6 · (1 − 0.06 · (1 − 0.018)) | 0.564648 | 0.564642 |
| $$e^{-0.1}$$ | 1 − 0.1 + 0.005 − 0.000167 | 0.904833 | 0.904837 |
| √1.1 | 1 + 0.05 − 0.00125 + 0.0000625 | 1.048813 | 1.048809 |
| ln 1.2 | 0.2 − 0.02 + 0.002667 − 0.0004 | 0.182267 | 0.182322 |

{% include figure.html name="se-bell" caption="The tone of the bell, slowed down a hundred times. Each part of it needs a function that the chip does not have." %}

It works. The chip plays. But when a tone has almost died away, at t = 4, something odd happens. The box crackles. The chip has calculated $$e^{-12}$$ with the second line, only with many more terms, and the result was −0.0009. *A negative number.* The true value is 0.0000061.

So there are four questions. Where do such lines come from? How do you know that they give exactly the sine, and not something similar? How can you make them short? And why does a formula that is correct for every x fail at −12?

## Building the idea

### Step 1: A law and a start are enough

In lesson 11.4 you found the coefficients from the derivatives. There is a second way, and it explains more. Ask *how the function changes*.

The function $$e^x$$ is its own slope, and it starts at 1. Let it be a series $$c_0 + c_1x + c_2x^2 + \dots$$ Its slope is $$c_1 + 2c_2x + 3c_3x^2 + \dots$$ The two must be the same list. So $$c_1 = c_0$$, $$2c_2 = c_1$$, $$3c_3 = c_2$$, and so on:

$$c_{n+1} = \frac{c_n}{n + 1}$$

The start gives $$c_0 = 1$$. Everything else follows, number after number: 1, 1, ½, 1/6, 1/24, … You had this in lesson 11.3. The new thing is to see it as a machine: **a law tells you how to get the next number from the last one, and the start tells you where to begin.** Every series of this lesson is such a machine. None of them needs a table of derivatives.

### Step 2: Two who copy from each other

The sine has the slope cos, and the cosine has the slope −sin. Neither can be found alone. But together they can, if each uses the other's last result.

- Near 0 the cosine is about 1.
- So the sine has the slope 1 there. So sin x is about x.
- So the cosine has the slope −x. So cos x is about 1 − x²/2.
- So the sine has the slope 1 − x²/2. So sin x is about x − x³/6.
- So the cosine has the slope −x + x³/6. So cos x is about 1 − x²/2 + x⁴/24.

Each round adds one layer. Each layer is the last one, integrated once and with the sign turned every second time. And the factorials come from there: integrating x³/6 gives x⁴/24.

$$\begin{aligned} \sin x &= x - \frac{x^3}{3!} + \frac{x^5}{5!} - \frac{x^7}{7!} + \dots \\[4pt] \cos x &= 1 - \frac{x^2}{2!} + \frac{x^4}{4!} - \frac{x^6}{6!} + \dots \end{aligned}$$

The sine is odd, so it has only odd powers. The cosine is even. And together they have the same numbers as $$e^x$$, only dealt out to two people and with some signs turned. That is no accident. Lesson 11.6 is about it.

{% include figure.html name="se-layers" caption="The sine and its polynomials with one to eight terms. Each new layer corrects what the last one overdid, and the good stretch grows without end." %}

**How far do they reach?** The ratio of neighbouring terms is x²/((n + 1)(n + 2)). It goes to 0 for every x. So both series converge everywhere, as that of $$e^x$$ does.

### Step 3: Newton's machine for every power

Now take $$(1 + x)^a$$, where a is any number: ½ for a root, −1 for one over 1 + x, 1/12 for a piano. What is its law?

Its slope is $$a(1 + x)^{a - 1}$$. Multiply by 1 + x:

$$(1 + x) \cdot f'(x) = a \cdot f(x)$$

Compare what stands before xᵏ. On the right it is $$a\,c_k$$. On the left the 1 brings $$(k + 1)c_{k+1}$$, and the x brings $$k\,c_k$$. So $$(k+1)c_{k+1} + k\,c_k = a\,c_k$$, and

$$c_{k+1} = c_k \cdot \frac{a - k}{k + 1}$$

That is the multiplier from lesson 5.8, which Isaac Newton found by studying patterns. He gave no proof, and lesson 5.8 proved it for whole numbers only. Here the law of change does not care whether a is whole.

| a | row of coefficients |
| --- | --- |
| 3 | 1, 3, 3, 1, 0, 0, … |
| −1 | 1, −1, 1, −1, 1, … |
| −2 | 1, −2, 3, −4, 5, … |
| ½ | 1, ½, −⅛, 1/16, −5/128, … |
| −½ | 1, −½, ⅜, −5/16, 35/128, … |

For a = 3 the multiplier becomes 0 at k = 3, and the row ends. For every a that is not 0, 1, 2, 3, … it never does. Written out:

$$\begin{aligned} (1 + x)^a = {} & 1 + a\,x + \frac{a(a-1)}{2!}\,x^2 \\[4pt] & + \frac{a(a-1)(a-2)}{3!}\,x^3 + \dots \end{aligned}$$

This is the **binomial series**. For large k the multiplier (a − k)/(k + 1) is close to −1. So the ratio of neighbouring terms goes to −x, and the radius of convergence is 1. (At the two ends x = 1 and x = −1 it depends on a. And if the row ends, there is nothing to converge: the formula holds for every x.)

### Step 4: The two without factorials

The logarithm and the arctangent have slopes that are geometric series: 1/(1 + x) and 1/(1 + x²). You integrated them in lesson 11.3:

$$\begin{aligned} \ln(1 + x) &= x - \frac{x^2}{2} + \frac{x^3}{3} - \frac{x^4}{4} + \dots \\[4pt] \arctan x &= x - \frac{x^3}{3} + \frac{x^5}{5} - \frac{x^7}{7} + \dots \end{aligned}$$

Look closely: *no factorials*. The ln has 3, not 3!. People mix this up all the time, and it makes a great difference. A factorial makes the numbers so small that every x is beaten in the end. The numbers 1, ½, ⅓, ¼ hardly fall. So everything has to come from the powers of x, and x must stay inside 1.

{% include figure.html name="se-falls" caption="How fast the numbers before the powers get smaller, on a logarithmic scale. Those with factorials dive. The others stay nearly level, and then x itself must be small." %}

Here is the whole family.

| function | begins | next number | good for |
| --- | --- | --- | --- |
| $$\tfrac{1}{1-x}$$ | 1 + x + x² | the same | inside 1 |
| $$\ln(1+x)$$ | x − x²/2 | times −k/(k+1) | inside 1, and x = 1 |
| $$\arctan x$$ | x − x³/3 | sign, next odd | up to ±1 |
| $$(1+x)^a$$ | 1 + ax | times (a−k)/(k+1) | inside 1 |
| $$e^x$$ | 1 + x + x²/2 | over k+1 | every x |
| $$\sin x$$ | x − x³/6 | over −(k+1)(k+2) | every x |
| $$\cos x$$ | 1 − x²/2 | over −(k+1)(k+2) | every x |

### Step 5: First shrink, then sum

"Good for every x" is a promise about the end of an endless sum. You have no time to wait for the end. sin 100 by its series begins 100 − 166,667 + 83,333,333 − … Nobody wants that.

So nobody does it. Nearly every program that calculates such a function works in two moves. (The pocket calculator of lesson 6.8, with its turns and halvings, is the exception.) *First it uses a law of the function to replace x by a small number. Then it sums a few terms.* The first move is called **argument reduction**.

| you want | law | what remains |
| --- | --- | --- |
| $$e^x$$ | $$e^{x} = 2^m \cdot e^{r}$$ with x = m · ln 2 + r | r between −0.35 and 0.35 |
| sin x | full turns change nothing, and the rest is mirrored | x up to π/4 |
| ln x | ln(2ᵐ · y) = m · ln 2 + ln y | y near 1 |
| √x | √(4ᵐ · y) = 2ᵐ · √y | y near 1 |

A chip likes the 2, because it stores numbers in powers of 2. By hand you will like 10.

{% include figure.html name="se-fold" caption="Only the thick piece of the sine must be calculated, and the thick piece of the cosine. All other places are copies: shifted, mirrored or turned over." %}

Example: ln 1000. The series for x = 999 is hopeless. But 1000 = 2¹⁰/1.024. So ln 1000 = 10 ln 2 − ln 1.024 = 6.931472 − 0.023717 = 6.907755, and for ln 1.024 three terms are enough.

### Step 6: Put the large thing outside

In physics and in papers you rarely compute digits. You want a formula that shows what happens when something is small. Then the binomial series is the tool, and there is one move before it: **take the large part out of the bracket, so that 1 + small remains.**

$$\sqrt{L^2 + h^2} = L\sqrt{1 + \frac{h^2}{L^2}} \approx L + \frac{h^2}{2L}$$

Walk 5 metres ahead and 30 centimetres to the side. Then you are only 0.09/10 metres farther away than if you had gone straight on, which is 9 millimetres. In the same way

$$\begin{aligned} \frac{1}{(R + h)^2} &= \frac{1}{R^2}\left(1 + \frac hR\right)^{-2} \\[4pt] &\approx \frac{1}{R^2}\left(1 - \frac{2h}{R}\right) \end{aligned}$$

These are the short forms that you should know in your sleep. For small x:

| | first order | next term |
| --- | --- | --- |
| $$e^x$$ | 1 + x | x²/2 |
| ln(1 + x) | x | −x²/2 |
| $$(1+x)^a$$ | 1 + ax | a(a−1)x²/2 |
| √(1 + x) | 1 + x/2 | −x²/8 |
| 1/(1 + x) | 1 − x | x² |
| 1/√(1 + x) | 1 − x/2 | 3x²/8 |
| sin x | x | −x³/6 |
| tan x | x | x³/3 |
| cos x | 1 | −x²/2 |

If a paper says "for small x this becomes", it has used one of these nine lines, almost always.

### Step 7: Recognise a function by its numbers

The way back is useful too. You see a sum, and you want to know what it is. *Divide a term by the one before.*

- The factor is always the same: geometric.
- The factor is x/(k + 1): it is $$e^x$$. With two steps in the bottom and a minus: sine or cosine.
- The factor is (something like k)/(k + 1) · x: a logarithm, or an arctangent if only odd powers are there.
- The factor is (a − k)/(k + 1) · x: a power of 1 + x.

Try 1 − ½ + ⅛ − 1/48 + 1/384 − … The factors are −½, −¼, −1/6, −1/8. That is (−½)/(k + 1). So x = −½, and the sum is $$e^{-1/2}$$ = 0.6065.

{% include viz.html type="function-plot" family="chip" caption="The terms of a series as bars, and their running sum. Make x large and negative, and compare the bars with the answer. The chip works with seven digits." %}

## Where the formula comes from

You found the lists from a law. But one gap is left. You have shown: *if* the sine is a series, then it is this one. Is it one? Lesson 11.4 had a function that is not the sum of its own Taylor series. So here is something to prove, and one idea does it for all of them: **build a quantity that should not change, show that its slope is 0, and look at the start.**

**Sine and cosine.** Call the two sums S(x) and C(x). They converge for every x, so you may differentiate them term by term (lesson 11.3), and you get S′ = C and C′ = −S. The true functions obey the same laws. Now look at the squared distance between the pairs:

$$D = (S - \sin x)^2 + (C - \cos x)^2$$

Its slope is

$$\begin{aligned} D' = {} & 2(S - \sin x)(C - \cos x) \\[4pt] & + 2(C - \cos x)(-S + \sin x) = 0 \end{aligned}$$

So D never changes. At x = 0 it is 0² + 0² = 0. So D is 0 everywhere. A sum of two squares is 0 only if both are 0. So S *is* the sine and C *is* the cosine. For every x, exactly.

**Every power.** Let B(x) be the binomial series, for x inside 1. By its law, (1 + x)B′ = aB. Compare it with the true power by dividing. The slope of the quotient B · (1 + x)⁻ᵃ is

$$\begin{aligned} & B' \cdot (1 + x)^{-a} - a\,B \cdot (1 + x)^{-a-1} \\[4pt] &\quad = (1 + x)^{-a-1}\left((1 + x)B' - aB\right) = 0 \end{aligned}$$

So the quotient does not change, and at 0 it is 1. So B = $$(1 + x)^a$$. This is the proof that lesson 5.8 had to leave open, for every number a.

**The exponential function.** The same with $$E(x) \cdot e^{-x}$$. Its slope is E′e⁻ˣ − Ee⁻ˣ = 0, and at 0 it is 1.

**Logarithm and arctangent.** Integrate the geometric series from 0 to x. Inside the radius this may be done term by term (lesson 11.3). Both sides are 0 at x = 0.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Write down the law and the start: y′ = y; the pair that copies from each other; (1 + x)y′ = ay; or a slope that is geometric. Compare coefficients, and the list builds itself. If you have lost the rule for a sign or a factorial, differentiate the series once and see whether the law comes out.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: How many terms does the sine need?

The music box stores each sound value with 16 binary digits. Between silence and full strength there are 32,768 steps. So the sine must be right to about half a step, which is 0.000015. The chip should do as little as possible.

**Asked.** How many terms? And how many multiplications?

**Plan.** First shrink x. Then look at the first term that is left out. The signs alternate and the terms fall, so the miss is smaller than that term (lesson 11.2).

**Work.** Suppose you shrink x only to a quarter turn, to 0 … π/2. The worst place is x = 1.5708. The terms there are

| term | size at π/2 | size at π/4 |
| --- | --- | --- |
| x | 1.5708 | 0.7854 |
| x³/3! | 0.6460 | 0.0807 |
| x⁵/5! | 0.0797 | 0.00249 |
| x⁷/7! | 0.00468 | 0.0000366 |
| x⁹/9! | 0.000160 | 0.0000003 |
| x¹¹/11! | 0.0000036 | |

Up to π/2 you must keep five terms, because the sixth is the first one below 0.000015. If you shrink to π/4, four terms are enough, and then the miss is 0.0000003, fifty times better than needed. (In exchange you need the cosine too, for the other half.)

Now save multiplications. Nobody calculates x⁹ and 9! by themselves. Take out the common factor again and again:

$$\begin{aligned} \sin x \approx {} & x\Big(1 - \tfrac{x^2}{6}\Big(1 - \tfrac{x^2}{20} \\[4pt] & \cdot \Big(1 - \tfrac{x^2}{42}\Big(1 - \tfrac{x^2}{72}\Big)\Big)\Big)\Big) \end{aligned}$$

The numbers 6, 20, 42, 72 are 2 · 3, 4 · 5, 6 · 7, 8 · 9. They are the ratios of neighbouring terms, so no factorial ever appears. The chip keeps 1/6, 1/20, … in its memory. Count the multiplications: one for x², four for the fractions, three to put a bracket into the next one, and one for the x in front. That is nine. At 44,100 values a second it makes 396,900 multiplications a second. The cheapest chip can do that. (It can be done with six. Store the finished coefficients −1/3!, 1/5!, … instead of the ratios and use Horner's form of lesson 3.6: one for x², four for the brackets, one for the x in front. The form with the ratios costs three more, but you can rebuild it without a table.)

{% include figure.html name="se-bits" caption="The miss of the sine series with 3, 4 and 5 terms from 0 to a quarter turn, on a logarithmic scale. The dashed line is what 16 binary digits can show." %}

**Close.** Do one by hand: sin 40°. In radians x = 0.698132 and x² = 0.487388. From the inside out:

- 1 − x²/42 = 0.988396
- 1 − x²/20 · 0.988396 = 1 − 0.024087 = 0.975913
- 1 − x²/6 · 0.975913 = 1 − 0.079275 = 0.920725
- times x: 0.642788

*Check.* The table in lesson 6.2 has 0.643 for sin 40° ✓. There it was said that Stage 11 would show where these numbers come from. Here they come from.

### Example 2: Your move. The rest of the music box

- (a) From one piano key to the next the frequency grows by the factor $$2^{1/12}$$. Calculate it with the series of $$e^x$$. (ln 2 = 0.693147)
- (b) Seven keys up is the *fifth*. Singers like it pure, as 3/2. How far is the piano from it?
- (c) The fading: from one sound value to the next the factor is $$e^{-3/44{,}100}$$. The chip takes 1 − 3/44,100 and multiplies again and again. How wrong is the loudness after one second?
- (d) One click of the volume wheel is 1 decibel, a factor of $$10^{1/20}$$. Calculate it from ln 10 = 2.302585. How many clicks make it twice as large?
- (e) The pitch of an organ pipe grows like the square root of the temperature, counted from absolute zero. The church warms up from 15 °C (288 kelvin) to 25 °C. By how much does the pitch rise? How does that compare with one piano key?

<details class="check" markdown="1">
<summary>Part (a): one key</summary>

$$2^{1/12} = e^{(\ln 2)/12}$$ with (ln 2)/12 = 0.0577623. The series: 1 + 0.0577623 + 0.0016682 + 0.0000321 + 0.0000005 = 1.0594631.

The exponent was small already, so there was nothing to shrink.

</details>

<details class="check" markdown="1">
<summary>Part (b): the fifth</summary>

x = 7 · 0.0577623 = 0.404336. That is 1 + 0.404336 + 0.081744 + 0.011017 + 0.001114 + 0.000090 + 0.000006 = 1.498307.

The pure fifth is 1.5. The piano is 0.11 per cent too low. (x = 0.4 needs six terms after the 1, and 0.058 needed four. Smaller is shorter.)

</details>

<details class="check" markdown="1">
<summary>Part (c): the fading</summary>

Let x = 3/44,100 = 0.000068. The chip uses 1 − x instead of $$e^{-x}$$. The first term left out is x²/2 = 0.0000000023.

That is tiny, but it is lost 44,100 times: 44,100 · x²/2 = 9/(2 · 44,100) = 0.0001. So after one second the tone is too quiet by 0.01 per cent. Nobody hears that. With one more term the mistake would be 0.000000002.

That is the share of the *series*. The chip keeps only seven digits, so it also rounds the factor itself, by up to 0.00000003. Lost 44,100 times, that can make 0.1 per cent, ten times as much, and one more term does not help against it. Example 3 and Problem 9 are about this second kind of mistake.

</details>

<details class="check" markdown="1">
<summary>Part (d): one decibel</summary>

ln 10/20 = 0.1151293. The series: 1 + 0.1151293 + 0.0066274 + 0.0002543 + 0.0000073 = 1.1220183. With the next term it is 1.1220185.

Twice as large: ln 2/0.1151293 = 6.02 clicks. That is the "6 decibels" of the sound engineers.

</details>

<details class="check" markdown="1">
<summary>Part (e): the organ</summary>

√(298/288) = √(1 + 0.034722). Newton's row for ½: 1 + 0.017361 − 0.000151 + 0.000003 = 1.017213.

The pitch rises by 1.72 per cent. One key is 5.95 per cent. So it is nearly a third of a key, and an instrument that keeps its pitch no longer fits the organ. To first order you would have said "half of the temperature change in per cent", 1.74. That is good enough for every organist.

</details>

### Example 3: Off the usual path. The box that crackles

At t = 4 the chip needs $$e^{-12}$$. A programmer reads in a book that the series of $$e^x$$ converges for every x. So they put in x = −12 and take 60 terms, to be on the safe side. The last terms are far below a billionth.

**The wrong turn.** "It converges, the terms are down to nothing, so the sum is right." The chip says −0.0009. The true value is 0.00000614.

**What went wrong.** Not the mathematics. Look at the terms before they get small:

$$\frac{12^{11}}{11!} = \frac{12^{12}}{12!} = 18{,}614$$

They grow for a long time, up to 18,614, with changing signs. In the end almost everything cancels, and 0.000006 should be left. But the chip stores seven digits. A term of 18,614 is stored as 18,613.93, and everything behind that is lost. All the rounding mistakes together are about 0.001. The answer is far below them. *What is left in the end is only the dirt.*

{% include figure.html name="se-cancel" caption="The first 30 terms at x = −12. Every bar is thousands of times larger than the answer. The sum of all of them is 0.000006." %}

**The repair.** Shrink first. Here are two ways.

- *Turn it over.* $$e^{-12} = 1/e^{12}$$. For x = 12 all terms are positive. Nothing cancels, so seven digits stay seven digits. It costs one division.
- *Take out powers of 2.* −12 = −17 · ln 2 − 0.216498. So $$e^{-12} = e^{-0.216498}/2^{17}$$. And 1 − 0.216498 + 0.023436 − 0.001691 + 0.000092 = 0.805339. Divided by 131,072 this gives 0.00000614425. The true value is 0.00000614421.

Four terms after the 1 instead of sixty, and right to five digits.

**How to notice.** Compare the *largest* term with the *answer*. 18,614 divided by 0.0000061 is about 3 · 10⁹. So between nine and ten digits are lost, whatever the machine. If it has seven, nothing is left. If it has sixteen, six are left. The question to ask in every sum is: *are there large terms with different signs, and is the result much smaller than they are?* And a second alarm is simpler. An answer that is impossible, here a negative value of $$e^x$$, is always a gift. It shows you that all its neighbours are wrong too, those that look harmless. For $$e^{-8}$$ the chip gives 0.000349 instead of 0.000335. Nobody would have noticed that one.

## What people get wrong

**A factorial in the logarithm.** ln(1 + x) = x − x²/2! + x³/3! … *How to notice:* differentiate. You should get 1 − x + x² − …, the geometric series. With factorials you get something else (it is $$e^{-x}$$).

**No factorial in the sine.** *How to notice:* the same test. The slope must be the cosine.

**The formula for 1 + x is used for x.** ln 1.2 with x = 1.2. *How to notice:* put x = 0. The series of ln(1 + x) gives 0, and that is ln 1.

**The large thing stays inside.** √(100 + 3) = √(1 + 102) ≈ 1 + 102/2? The formula needs 1 + *small*. *How to notice:* say aloud what your x is, and whether it is well below 1.

**The bracket is not raised to the power.** 1/(R + h)² = (1/R²)(1 + h/R)⁻². People write 1/R · (…)⁻². *How to notice:* put h = 0.

**Degrees again.** sin 40 with x = 40. *How to notice:* all these laws hold for radians only. If sin x is not close to x for small x, the angle has the wrong unit.

**"It converges, so I may sum it."** Convergence is about exact numbers and an endless sum. *How to notice:* look for large terms with changing signs, as in Example 3. And look at the ratio of neighbouring terms. If it is close to 1 in size, you will need thousands of them.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Write the first four terms that are not 0. For which x is it good?

- (a) $$e^{-2x}$$
- (b) $$\sin 3x$$
- (c) $$\tfrac{1}{(1 + 2x)^2}$$
- (d) $$\sqrt[3]{1 + x}$$
- (e) $$\ln(1 - x^2)$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Put −2x into the series: 1 − 2x + 2x² − 4x³/3. Every x.

(b) 3x − 27x³/6 + 243x⁵/120 − 2,187x⁷/5,040, which is 3x − 9x³/2 + 81x⁵/40 − 243x⁷/560. Every x.

(c) Newton's row for −2 is 1, −2, 3, −4. Put in 2x: 1 − 4x + 12x² − 32x³. Good for 2x inside 1, so between −½ and ½.

(d) a = ⅓. The multipliers are ⅓, then (⅓ − 1)/2 = −⅓, then (⅓ − 2)/3 = −5/9. The row is 1, ⅓, −1/9, 5/81. So 1 + x/3 − x²/9 + 5x³/81, for x between −1 and 1.

(e) Put −x² into ln(1 + u): −x² − x⁴/2 − x⁶/3 − x⁸/4. Between −1 and 1.

**Check.** (d) x = 0.331: the root of 1.331 is 1.1. The terms are 1 + 0.110333 − 0.012173 + 0.002239 = 1.100399 ✓ (the next term is −0.0005).

**Answer:** (a) 1 − 2x + 2x² − 4x³/3, all x. (b) 3x − 9x³/2 + 81x⁵/40 − 243x⁷/560, all x. (c) 1 − 4x + 12x² − 32x³, inside ½. (d) 1 + x/3 − x²/9 + 5x³/81, inside 1. (e) −x² − x⁴/2 − x⁶/3 − x⁸/4, inside 1.

</details>

**2.** Which number is it? Look at the factors from term to term.

- (a) $$1 - \tfrac{\pi^2}{2!} + \tfrac{\pi^4}{4!} - \tfrac{\pi^6}{6!} + \dots$$
- (b) $$\tfrac12 - \tfrac18 + \tfrac1{24} - \tfrac1{64} + \dots$$
- (c) $$1 + \tfrac14 + \tfrac3{32} + \tfrac5{128} + \dots$$
- (d) $$3 - \tfrac{27}{3!} + \tfrac{243}{5!} - \dots$$
- (e) $$1 + \ln 2 + \tfrac{(\ln 2)^2}{2!} + \tfrac{(\ln 2)^3}{3!} + \dots$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The cosine at π: −1.

(b) The terms are (½)ⁿ/n with changing signs: ln(1 + ½) = ln 1.5 = 0.405465. You met this sum in lesson 8.9. There it was clear that it has *some* limit, and nobody could say which.

(c) The factors are ¼, ⅜, 5/12. As (something) · ½ they are ½, ¾, ⅚. The multipliers of the row for −½ are −½, −¾, −⅚. So x = −½ and a = −½: $$(1-1/2)^{-1/2}$$ = √2.

(d) sin 3 = 0.1411.

(e) $$e^{\ln 2}$$ = 2.

**Check.** (c) 1 + 0.25 + 0.09375 + 0.03906 = 1.3828, and it goes on growing towards 1.4142 ✓.

**Answer:** (a) −1. (b) ln 1.5. (c) √2. (d) sin 3. (e) 2.

</details>

**3.** With paper only. Calculate sin 0.5 and cos 0.5 in the nested form, with x² = 0.25:

$$\begin{aligned} \sin x &\approx x\left(1 - \tfrac{x^2}{6}\left(1 - \tfrac{x^2}{20}\right)\right) \\[4pt] \cos x &\approx 1 - \tfrac{x^2}{2}\left(1 - \tfrac{x^2}{12}\left(1 - \tfrac{x^2}{30}\right)\right) \end{aligned}$$

- (a) What are the two values?
- (b) How large can the misses be?
- (c) Test your values with sin² + cos² = 1.
- (d) Why does the test say nothing about a mistake that you made in x itself?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Sine: 0.25/20 = 0.0125, so the inner bracket is 0.9875. 0.25/6 · 0.9875 = 0.041146. 1 − 0.041146 = 0.958854. Times 0.5: 0.479427.

Cosine: 0.25/30 = 0.008333, so 0.991667. 0.25/12 · 0.991667 = 0.020660, so 0.979340. 0.125 · 0.979340 = 0.122418. So 0.877582.

(b) The first terms left out: 0.5⁷/5,040 = 0.0000016 for the sine, and 0.5⁸/40,320 = 0.0000001 for the cosine.

(c) 0.229850 + 0.770150 = 1.000000 ✓.

(d) sin² + cos² = 1 holds for *every* angle. If you had used 0.4 by mistake, the test would still come out.

**Check.** Calculator, in radians: 0.4794255 and 0.8775826 ✓.

**Answer:** (a) 0.479427 and 0.877582. (b) 0.0000016 and 0.0000001. (c) It fits. (d) The law holds for every x.

</details>

**4.** First shrink. Say what you do, and what is left for the series.

- (a) $$e^7$$ (ln 2 = 0.6931472)
- (b) sin 100, in radians
- (c) ∛100
- (d) ln 0.1

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 7/0.6931472 = 10.1. So 7 = 10 ln 2 + 0.068528. The series: 1 + 0.068528 + 0.002348 + 0.000054 + 0.000001 = 1.070931. Times 2¹⁰ = 1,024: 1,096.633.

(b) 100/(2π) = 15.9, close to 16. 100 − 32π = −0.530965. sin(−0.530965) = −0.530965 + 0.024949 − 0.000352 + 0.000002 = −0.506366.

(c) 125 = 5³ is near. ∛100 = 5 · ∛0.8 = 5 · $$(1-0.2)^{1/3}$$. The row 1, ⅓, −1/9, 5/81, −10/243 gives 1 − 0.066667 − 0.004444 − 0.000494 − 0.000066 = 0.928329, and times 5: 4.64165. The next terms still count a little: the true value is 4.64159.

(d) 0.1 = 0.8/8. So ln 0.1 = ln 0.8 − 3 ln 2 = −0.2231436 − 2.0794415 = −2.3025851. For ln 0.8 the series with x = −0.2 needs about eight terms. (There is a cleverer way: 0.1³ = 1.024/1,024. So 3 ln 0.1 = ln 1.024 − 10 ln 2, and for ln 1.024 three terms are enough.)

**Check.** (a) $$e^7$$ = 1,096.633 ✓. (d) −ln 10 ✓.

**Answer:** (a) 1,096.633, with x = 0.0685. (b) −0.50637, with x = −0.531. (c) 4.6416, with x = −0.2. (d) −2.302585, with x = −0.2.

</details>

**5.** The bars show the terms of three series, from the first one that is not 0. Which series is it, and for which x? Choose from: $$e^3$$, $$e^{-3}$$, sin 3, ln 1.8, 1/(1 − 0.8), √1.8.

{% include figure.html name="se-terms" caption="The first terms of three of the six." %}

- (a) A, B and C?
- (b) Which one of the six would be the slowest to add up?
- (c) In which one are the most digits lost?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A: positive bars that first grow and then fall. Two of them are equal (4.5 and 4.5). That is $$e^3$$: the factor is 3/(k + 1), and it is 1 for k = 2. B: signs change, and the bars fall slowly from 0.8: ln 1.8. (√1.8 begins with 1, then 0.4, and then it falls faster.) C: signs change, there are few bars, the second one is larger than the first, and then they fall fast: sin 3 with 3, −4.5, 2.03, −0.43, 0.05.

(b) The geometric one. Its factor is 0.8 all the time. For the logarithm the factor 0.8k/(k + 1) is a little smaller.

(c) $$e^{-3}$$: the largest term is 4.5, and the result is 0.05. So a factor of 90, two digits. For sin 3 it is 4.5 against 0.14, a factor of 32.

**Check.** Sum of the bars in C: 3 − 4.5 + 2.025 − 0.434 + 0.054 − 0.004 = 0.141 = sin 3 ✓.

**Answer:** (a) A is $$e^3$$, B is ln 1.8, C is sin 3. (b) 1/(1 − 0.8). (c) $$e^{-3}$$.

</details>

### In the wild

**6.** "Divide 72 by the interest in per cent, and you have the years until your money doubles." So bankers say. But in lesson 4.1 the rule was 70, and ln 2 = 0.693 even suggests 69.3. Who is right?

- (a) The exact time is n = ln 2/ln(1 + r). Expand 1/ln(1 + r) to the second term, for small r.
- (b) Write the result as (a number)/(r in per cent). How does the number depend on r?
- (c) For which rate is 72 exactly right by this formula? And 70?
- (d) Compare the rules 70 and 72 with the exact time at 2, 8 and 20 per cent.
- (e) Something *loses* r per cent a year. After how many years is it down to half? Which number would you use at 8 per cent?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) ln(1 + r) = r − r²/2 + … = r(1 − r/2 + …). One over that: (1/r)(1 + r/2 + …). So n ≈ (ln 2/r)(1 + r/2).

(b) With p = 100r: n = 69.3 · (1 + p/200)/p. The number is 69.3 + 0.3466 p. It grows by about a third for every per cent.

(c) 72: 2.685/0.3466 = 7.7 per cent. 70: 0.685/0.3466 = 2.0 per cent. So each rule is right at its own rate. Bankers of old lived with 6 to 10 per cent, and 72 can be divided by 6, 8, 9 and 12. For the growth of a country, 2 per cent, take 70.

(d) At 2: exact 35.00, by 70: 35, by 72: 36. At 8: exact 9.006, by 70: 8.75, by 72: 9.00. At 20: exact 3.80, by 70: 3.5, by 72: 3.6. The formula in (b) gives 76.2/20 = 3.81.

(e) Now r is negative: n = ln 2/(−ln(1 − r)) = (ln 2/r)(1 − r/2). The number is 69.3 − 0.3466 p. At 8 per cent that is 66.5, so 8.3 years. The rule of 72 would say 9.

{% include figure.html name="se-seventy" caption="The number that you should divide by the rate, for growth and for loss." %}

**Check.** $$0.92^{8.3}$$ = 0.5005 ✓.

**Answer:** (a) (ln 2/r)(1 + r/2). (b) 69.3 + 0.35 p. (c) 7.7 and 2.0 per cent. (d) 35.0, 9.0 and 3.8 years. (e) 66.5, so 8.3 years.

</details>

**7.** π with pencil and paper. In lesson 6.8 you proved John Machin's formula of 1706:

$$\pi = 16\arctan\tfrac15 - 4\arctan\tfrac1{239}$$

- (a) Calculate arctan ⅕ with five terms and nine digits. (Every power is the last one divided by 25.)
- (b) Calculate arctan(1/239) with two terms.
- (c) Put them together. How many digits of π are right?
- (d) The sum 4(1 − ⅓ + ⅕ − …) gives π as well. About how many terms would you need for the same precision?
- (e) Machin found 100 digits. How many terms did he need for arctan ⅕?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The powers of ⅕: 0.2, then 0.008, 0.00032, 0.0000128, 0.000000512. Divided by 1, 3, 5, 7, 9:

0.200000000 − 0.002666667 + 0.000064000 − 0.000001829 + 0.000000057 = 0.197395561.

(b) 1/239 = 0.004184100, and its cube divided by 3 is 0.000000024. So 0.004184076.

(c) 16 · 0.197395561 = 3.158328976, and 4 · 0.004184076 = 0.016736304. The difference is 3.141592672. True: 3.141592654. So seven digits after the point are right, and the miss is 0.00000002.

(d) The first term left out is about 2/n. The sums jump from one side of π to the other, and the miss is about half a jump, 1/n. For 0.00000002 that means 50 million terms. Five and two are fewer.

(e) After k terms the next one is 0.2 · (1/25)ᵏ/(2k + 1), and it counts 16 times. It should be below $$10^{-100}$$ or so. 25ᵏ = $$10^{100}$$ gives k = 100/1.398 = 71.5, and the factor 3.2/(2k + 1) saves one more. So about 71 terms.

**Check.** One more term in (a) is −0.2¹¹/11 = −0.0000000019. Times 16 it is −0.00000003, about the size of the miss ✓.

**Answer:** (a) 0.197395561. (b) 0.004184076. (c) 3.14159267, seven digits. (d) About 50 million. (e) About 71.

</details>

**8.** A church bell is a pendulum that swings very wide. Lesson 10.7 found the exact time of a swing for a pendulum that is let go at the angle θ₀. Compared with small swings it is longer by the factor

$$\frac{2}{\pi}\int_0^{\pi/2} \frac{d\varphi}{\sqrt{1 - k^2\sin^2\varphi}} \qquad k = \sin\tfrac{\theta_0}{2}$$

No formula made of the usual functions is an antiderivative here (lesson 10.7). But there is Newton's series.

- (a) Expand one over the root in powers of k² sin²φ, up to k⁴.
- (b) The average of sin²φ over a quarter turn is ½, and that of sin⁴φ is ⅜. Integrate term by term.
- (c) For small θ₀ put k = θ₀/2. You get the rule of lesson 6.14, which was only quoted there.
- (d) The bell swings 80° to each side. Compare the rule of (c), the result of (b), and the exact factor 1.1375.
- (e) Why are you allowed to integrate term by term here? When does it fail?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The row for −½ with x = −k² sin²φ. The minus signs cancel: 1 + ½k² sin²φ + ⅜k⁴ sin⁴φ + …

(b) 2/π times the integral is exactly the average over the quarter turn. So 1 + ½ · ½ k² + ⅜ · ⅜ k⁴ = 1 + k²/4 + 9k⁴/64.

(c) k² = θ₀²/4. So 1 + θ₀²/16.

(d) θ₀ = 80° = 1.39626. The rule of (c): 1 + 1.94954/16 = 1.1218. For (b): k = sin 40° = 0.64279, k² = 0.41318, k⁴ = 0.17071. So 1 + 0.10329 + 0.02401 = 1.1273. Exact: 1.1375. The next terms are 0.0069, 0.0022 and 0.0007. With them it is 1.1371.

(e) The largest x is k², at φ = 90°. As long as k² is below 1, you are inside the radius for every φ, and the geometric series with k² is a ceiling for all of them at once. For θ₀ = 180° k is 1. There the pendulum stands on its head and needs for ever. The series diverges, as it should.

**Check.** The coefficients are squares: ¼ = (½)², 9/64 = (⅜)², and next comes 25/256 = (5/16)². These are the numbers of Newton's row for −½ ✓.

**Answer:** (a) 1 + ½k² sin²φ + ⅜k⁴ sin⁴φ. (b) 1 + k²/4 + 9k⁴/64. (c) 1 + θ₀²/16. (d) 1.122, 1.127, exactly 1.1375. (e) Because k² < 1. It fails at 180°.

</details>

**9.** A bank promises 5 per cent interest a year, "added every second". A year has 31,536,000 seconds. The program calculates $$(1 + x)^{31{,}536{,}000}$$ with x = 0.05/31,536,000. It keeps ten digits.

- (a) What is x? What does the program store for 1 + x?
- (b) Which yearly growth does it calculate from that? What would be right?
- (c) Write the power as $$e^{n\ln(1+x)}$$ and use the series of the logarithm. Why does the trouble disappear?
- (d) Where exactly were the digits lost? In the power?
- (e) Your calculator has an ordinary ln key. For which x would you no longer press ln(1 + x), but use x − x²/2?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) x = 0.00000000158549. So 1 + x = 1.00000000158549, and with ten digits that is 1.000000002.

(b) With 0.000000002 instead of x the exponent is 31,536,000 · 0.000000002 = 0.063072. So the factor is $$e^{0.063072}$$ = 1.0651, which is 6.5 per cent. Right is $$e^{0.05}$$ = 1.05127, or 5.13 per cent. On a million that is 13,800 too much every year.

(c) n · ln(1 + x) = n(x − x²/2 + …) = 0.05 − 0.00000000004. x² is far below everything that counts. x itself is used with all its digits, because it is never added to 1.

(d) No. They were lost in the harmless addition 1 + x. A number with ten digits next to 1 has only nine places after the point, and the x begins at the ninth. So one digit of x is left, and that one is rounded. The power only made the damage visible.

(e) Next to 1 a calculator with ten digits rounds to nine places. So 1 + x is wrong by up to 0.0000000005, and the logarithm with it. The two terms are wrong by x³/3. The two are equal at x = ∛0.0000000015 = 0.0011. Below that, the series wins.

**Check.** (b) 1.0651035 − 1.0512711 = 0.0138324 ✓. (Programmers know this. Most languages have a function log1p that takes x and not 1 + x.)

**Answer:** (a) 1.585 · 10⁻⁹, stored as 1.000000002. (b) 6.5 instead of 5.13 per cent. (c) n · x = 0.05, x keeps its digits. (d) In 1 + x. (e) Below about 0.001.

</details>

**10.** A gold dealer travels from the coast to La Paz, 3,640 metres high, with one kilogram of gold and two scales. One is a beam balance with weights. The other measures the *force* with a spring. It was set on the coast, so that it shows 1,000 grams there, and nobody sets it again. The weight falls with the height like 1/(R + h)², where R = 6,371 kilometres.

- (a) Expand the factor (1 + h/R)⁻² to second order.
- (b) What does the spring scale show in La Paz? And the beam balance?
- (c) An airliner flies at 11 kilometres. Do you weigh less there? By how much?
- (d) The space station flies at 400 kilometres. Calculate the factor to first and to second order, and exactly. Why do the astronauts float?
- (e) Above which height is the first order wrong by more than 1 per cent of your weight?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The row for −2: 1 − 2h/R + 3h²/R².

(b) h/R = 0.000571. So the factor is 1 − 0.001143 + 0.000001 = 0.998858. The spring scale shows 998.86 grams. The dealer has "lost" 1.14 grams on paper. The beam balance shows 1,000 grams, because its weights have become lighter too. (That is why you sell gold by the beam balance.)

(c) h/R = 0.001727. You weigh 0.344 per cent less. That is 240 grams for a person of 70 kilograms.

(d) x = 0.0628. First order: 0.8744. Second order: 0.8863. Exact: 0.8853. So up there the weight is still 89 per cent of that on the ground. The astronauts float because they and the station *fall* together, all the time, around the Earth. It has nothing to do with the distance.

(e) 3x² = 0.01 gives x = 0.0577, so h is about 370 kilometres.

**Check.** (d) The third term is −4x³ = −0.00099, and 0.8863 − 0.0010 = 0.8853 ✓.

**Answer:** (a) 1 − 2h/R + 3h²/R². (b) 998.86 grams, and 1,000. (c) 0.34 per cent less. (d) 0.874, 0.886, exactly 0.885. They fall. (e) About 370 kilometres.

</details>

### Stretch

**11.** One row, three surprises. Look at $$(1 - x)^{-1/2}$$.

- (a) Show that its coefficient number n is $$\tfrac{1 \cdot 3 \cdot 5 \cdots (2n-1)}{2 \cdot 4 \cdot 6 \cdots 2n}$$, and that this is $$\tbinom{2n}{n}/4^n$$.
- (b) Conclude that $$\displaystyle\sum_{n \ge 0} \tbinom{2n}{n}\,x^n = \frac{1}{\sqrt{1 - 4x}}$$. What does it give for x = 3/16? Compare with the robot on the slope, Problem 10 of lesson 11.2.
- (c) The slope of arcsin x is 1/√(1 − x²). Find the series of arcsin x.
- (d) Put in x = ½. What do you get for π from four terms?
- (e) What is the chance of exactly n heads in 2n throws of a coin? What does this say about the coefficients in (a)?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The multipliers for a = −½ are (−½ − k)/(k + 1) = −(2k + 1)/(2k + 2). With −x in place of x the signs cancel. So the coefficients are products of ½, ¾, ⅚, … up to (2n − 1)/(2n). Multiply above and below by 2 · 4 · 6 ⋯ 2n = 2ⁿ n!. Above you get (2n)!, below (2ⁿ n!)² = 4ⁿ(n!)². So it is (2n)!/(n! n! 4ⁿ).

(b) Put 4x in the place of x. The 4ⁿ cancels. For x = 3/16: 1/√(1 − ¾) = 2. The robot on the slope is at its starting point twice on average, counting the start. In lesson 11.2 you found that the sum converges. Here is its value.

(c) 1/√(1 − t²) = 1 + t²/2 + 3t⁴/8 + 5t⁶/16 + … Integrate: arcsin x = x + x³/6 + 3x⁵/40 + 5x⁷/112 + …

(d) arcsin ½ = π/6. 0.5 + 0.0208333 + 0.0023438 + 0.0003488 = 0.5235259. Times 6: 3.141155.

(e) $$\tbinom{2n}{n}$$ ways out of 4ⁿ. That is just the coefficient: 1, ½, ⅜, 5/16, … The row for −½ is a list of chances.

**Check.** (d) True π/6 = 0.5235988. The next term is 0.0000593 ✓.

**Answer:** (a) As shown. (b) 2. (c) x + x³/6 + 3x⁵/40 + 5x⁷/112. (d) 3.14116. (e) $$\tbinom{2n}{n}/4^n$$, the coefficient itself.

</details>

**12.** e is not a fraction. Suppose it were: e = p/q with whole numbers p and q.

- (a) Multiply e = 1 + 1 + 1/2! + 1/3! + … by q!. Which terms are whole numbers?
- (b) Write down what is left over from the terms after 1/q!. Show that it lies between 0 and 1/q.
- (c) Finish the proof.
- (d) Show in the same way that a sum like 1 + 1/10 + 1/10⁴ + 1/10⁹ + … (exponents 0, 1, 4, 9, 16) is no fraction. What do the two proofs have in common?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) q! · 1/k! is a whole number for every k up to q, because k! divides q!. And q! · e = q! · p/q = (q − 1)! · p is a whole number too, by the assumption.

(b) The rest is 1/(q + 1) + 1/((q + 1)(q + 2)) + … It is positive. Every factor in the bottoms is at least q + 1. So it is below the geometric series with the ratio 1/(q + 1), and that is 1/q. (Equality is not possible, for from the second term on it is really smaller.)

(c) The rest is a whole number minus whole numbers. So it is whole. But for q ≥ 1 it lies between 0 and 1. There is no whole number there. So e is no fraction.

(d) Suppose it is p/q. Multiply by q · $$10^{n^2}$$. The sum up to n becomes whole, and so does the left side. The rest is q($$10^{-2n-1}$$ + …), about q/$$10^{2n+1}$$. It is positive, and for large n it is below 1. Contradiction. In both cases the series is so fast that the rest is smaller than one over the bottom of what you have already. *A fraction cannot be approached so well by other fractions.*

**Check.** (b) for q = 3: ¼ + 1/20 + 1/120 + … = 0.3097, below ⅓. And 6e = 16.3097 ✓.

**Answer:** (a) All up to k = q. (b) Between 0 and 1/q. (c) A whole number between 0 and 1 does not exist. (d) The same, with the rest q/$$10^{2n+1}$$.

</details>

**13.** Newton's own test. He multiplied his series for √(1 − x²) by itself and got 1 − x².

- (a) Write $$\tbinom an$$ for the coefficient number n of $$(1 + x)^a$$. Multiply the series for a and b, and compare with the one for a + b. Which rule for the coefficients do you get?
- (b) What does the rule say for a = b = ½ and n = 2? Check it with the numbers.
- (c) Read the rule as a sentence about committees, for a group of a women and b men.
- (d) Put a = b = n. What is the sum of the squares of the numbers in row n of Pascal's triangle?
- (e) The committees prove the rule for whole a and b only. Someone says: "Both sides are polynomials in a and b. Two polynomials that agree at all whole numbers are the same." Is that right? What does it give you?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) (1 + x)ᵃ · (1 + x)ᵇ = (1 + x)ᵃ⁺ᵇ. Collect xⁿ on the left. (Multiplying is allowed inside the radius.) There is only one list for a function (lesson 11.3), so

$$\binom{a+b}{n} = \sum_{k=0}^{n} \binom ak \binom b{n-k}$$

(b) The left side is $$\tbinom12$$ = 0. The right side is $$1 \cdot \left(-\tfrac18\right) + \tfrac12 \cdot \tfrac12 + \left(-\tfrac18\right) \cdot 1$$ = 0 ✓.

(c) You choose n out of a + b people. Sort the committees by the number k of women in them: k out of a, and n − k out of b.

(d) $$\tbinom{n}{n-k}$$ is the same as $$\tbinom nk$$. So the sum of the squares is $$\tbinom{2n}{n}$$.

(e) It is right. A polynomial that is 0 at all whole numbers has more zeros than any degree allows, so it is 0 (lesson 5.9). You use it first for a, with b fixed, and then for b. So the committees prove the rule for *all* numbers. And from the rule you get $$(1+x)^{1/2} \cdot (1+x)^{1/2} = 1 + x$$, so the series for ½ is a root of 1 + x. It is the positive one, because it is 1 at x = 0 and can never be 0 on the way. For p/q take q equal factors: the q-th power of the series for p/q is the series for p, and that is $$(1 + x)^p$$. That is a second proof of Newton's series, without a single derivative.

**Check.** (d) Row 4: 1 + 16 + 36 + 16 + 1 = 70 = $$\tbinom84$$ ✓.

**Answer:** (a) The sum of $$\tbinom ak \tbinom b{n-k}$$. (b) 0 = −⅛ + ¼ − ⅛. (c) Sorting committees by the number of women. (d) $$\tbinom{2n}{n}$$. (e) Yes. It proves Newton's series for every fraction.

</details>

## In a paper

**The paper.** Zhaoqi Leng, Mingxing Tan, Chenxi Liu, Ekin Dogus Cubuk, Xiaojie Shi, Shuyang Cheng and Dragomir Anguelov, "PolyLoss: A Polynomial Expansion Perspective of Classification Loss Functions", ICLR 2022. Sixteen pages with the supplement.

**The question.** A network looks at a picture and says for each of 1,000 kinds of things how probable it is. Let P be the probability that it gives to the *right* one. How badly did it do? Nearly everybody uses the same penalty, −ln P. It is 0 for P = 1, and it grows without limit when P goes to 0. Must it be this function? The authors do not guess another formula. They take the function apart and look at the pieces:

> Our key insight is to decompose commonly used classification loss functions, such as cross-entropy loss and focal loss, into a series of weighted polynomial bases.

**The series.** Call the distance to perfection x = 1 − P. Then −ln P = −ln(1 − x), and that is the series of this lesson with all signs turned to plus. This is equation (1) of the paper:

$$\begin{aligned} -\ln P = {} & (1 - P) + \tfrac12(1 - P)^2 \\[4pt] & + \tfrac13(1 - P)^3 + \dots \end{aligned}$$

What drives the learning is not the penalty but its slope. Differentiate, and something nice happens. The authors write that "the coefficients 1/j exactly cancel the jth power of the polynomial bases":

$$\frac{d}{dP}\ln P = 1 + (1 - P) + (1 - P)^2 + \dots$$

That is the geometric series. Its sum is 1/P. The logarithm is the function that gives *every* power the same weight. Read like this, −ln P is one choice among many. You could turn each weight up or down.

**Two ways to change the weights.** Another penalty was already known, the *focal loss*: −(1 − P)² ln P. In the series it moves all powers up by two. The first pieces are gone, so pictures that are already recognised well hardly count any more. The authors do the simplest other thing. They change only the first weight, from 1 to 1 + ε. The new penalty is −ln P + ε(1 − P). They say that this is "one extra hyperparameter" and "one line of code", and they report better results in four kinds of tasks.

**Why not simply stop after a few terms?** A sum of 8 powers is cheaper than a logarithm. The authors tried it. With 8 terms the network got about 6 per cent of the pictures right at best, instead of 76. They found that "we need to sum up more than 600 polynomial terms to match the accuracy of cross-entropy loss". You can see why with this lesson. At the start the network guesses, so P is about 1/1,000. Then x = 0.999. That is just inside the radius, where every such series is slowest.

{% include figure.html name="se-loss" caption="The slope of the penalty at P = 0.001, summed over the first N terms. The full series gives 1,000." %}

**A theorem with a proof of two lines.** How many terms are enough? The paper says:

> For any small ζ > 0, δ > 0 if $$N > \log_{1-\delta}(\zeta \cdot \delta)$$, then for any p ∈ [δ, 1], we have $$\lvert R_N(p)\rvert < \zeta$$ and $$\lvert R'_N(p)\rvert < \zeta$$.

In words: if P never falls below δ, then N terms are right to ζ, for the penalty and for its slope. $$R_N$$ is what comes after the first N terms. The proof compares the tail with a geometric series, as in lesson 11.2.

**Work it.**

- (a) What do 1, 8 and 600 terms give for the slope at P = 0.001? What is the truth?
- (b) Prove the part about the slope: what is the tail after N terms, exactly?
- (c) How many terms does the theorem ask for, if δ = 0.001 and ζ = 1? And ζ = 0.01?
- (d) After the theorem it says: "Hence, taking a large N is necessary". But the theorem only says that a large N is *enough*. Is the sentence wrong?
- (e) Take ε = 2. By which factor does the new term raise the slope at P = 0.001? And at P = 0.9? So which pictures are concerned?
- (f) In Table 2 the shortened penalty is written in two ways: as the first N terms, and as −ln P minus a sum that starts at j = N. Compare the two.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The sum of N terms is (1 − 0.999ᴺ)/0.001. For N = 1 it is 1, for 8 it is 7.97, and for 600 it is 451. The truth is 1/P = 1,000. With 8 terms the network is pushed 125 times too weakly, and just where it knows least.

(b) The tail is xᴺ + xᴺ⁺¹ + … = xᴺ/(1 − x) = (1 − P)ᴺ/P. It is largest for the smallest P, which is δ. So it is at most (1 − δ)ᴺ/δ. This is below ζ if (1 − δ)ᴺ < ζδ. Take logarithms. The logarithm of 1 − δ is negative, so the sign turns, and N > ln(ζδ)/ln(1 − δ).

(c) ln 0.001/ln 0.999 = 6,904 terms, and ln 0.00001/ln 0.999 = 11,507 terms.

(d) The word does not follow from the theorem, but it is true. For the slope there is no waste in (b): at P = δ the tail is *equal* to (1 − δ)ᴺ/δ. So with fewer terms the slope is really wrong by more than ζ. For the penalty itself it is different. There the proof replaces 1/j by 1, and that is generous. For N = 600 the bound is 548, and the true tail is 0.45.

(e) The slope of ε(1 − P) is ε in size, the same everywhere. At P = 0.001 it is 1,002 instead of 1,000, no difference. At P = 0.9 it is 3.11 instead of 1.11, nearly three times as much. So the new term pushes the pictures that are *already* recognised, and makes the network more certain. The first weight is the one that counts when x is small. That is the meaning of "leading term".

(f) The first N terms leave out everything from j = N + 1 on. If the sum that is taken away starts at j = N, then the term N is gone too. One of the two is off by one. On the next page of the paper the tail starts at N + 1, as it should.

</details>

**Four things for a reader.** When a known function is written as a series, ask which variable is small, and when. When somebody cuts a series, look for the place where x is closest to the radius. "Enough" and "necessary" are different words, also in good papers, so look which of the two the proof gives. And test the first and the last index of every sum with a small N.

## In code

Optional. Nothing later depends on it.

Here is the library of the music box. It uses +, −, × and ÷ and two stored numbers. Each function shrinks first and then sums in the nested form. The last column counts the multiplications in the sums.

```python
import math

LN2 = 0.6931471805599453        # two numbers that the chip has in store
PI = 3.141592653589793
used = 0                        # multiplications in the nested sums so far


def series(first, ratio, terms):
    """first * (1 + r1 * (1 + r2 * (1 + ...))), from the inside out."""
    global used
    total = 1.0
    for k in range(terms - 1, 0, -1):
        total = 1.0 + ratio(k) * total
        used += 2
    used += 1
    return first * total


def exp(x):
    m = round(x / LN2)
    r = x - m * LN2                          # between -0.35 and 0.35
    return series(2.0**m, lambda k: r / k, 13)


def cos_sin(x):
    m = round(x / (PI / 2))
    r = x - m * PI / 2                       # between -0.79 and 0.79
    s = series(r, lambda k: -r * r / (2 * k * (2 * k + 1)), 9)
    c = series(1.0, lambda k: -r * r / ((2 * k - 1) * 2 * k), 9)
    for _ in range(m % 4):                   # quarter turns
        c, s = -s, c
    return c, s


def ln(y):
    m = 0
    while y > 1.42:
        y, m = y / 2, m + 1
    while y < 0.71:
        y, m = y * 2, m - 1
    t = (y - 1) / (y + 1)                    # y = (1 + t)/(1 - t)
    odd = series(2 * t, lambda k: t * t * (2 * k - 1) / (2 * k + 1), 11)
    return m * LN2 + odd


def power(base, a):
    """Newton's row for a base near 1, else by way of the logarithm."""
    x = base - 1
    if abs(x) > 0.11:          # 1.1 - 1 comes out as 0.10000000000000009
        return exp(a * ln(base))
    return series(1.0, lambda k: x * (a - k + 1) / k, 16)


if __name__ == "__main__":
    tests = [
        ("exp(-12)", lambda: exp(-12), math.exp(-12)),
        ("exp(0.3)", lambda: exp(0.3), math.exp(0.3)),
        ("sin(0.6)", lambda: cos_sin(0.6)[1], math.sin(0.6)),
        ("sin(100)", lambda: cos_sin(100)[1], math.sin(100)),
        ("ln(1.2)", lambda: ln(1.2), math.log(1.2)),
        ("ln(1000)", lambda: ln(1000), math.log(1000)),
        ("1.1^0.5", lambda: power(1.1, 0.5), 1.1**0.5),
        ("2^(1/12)", lambda: power(2, 1 / 12), 2 ** (1 / 12)),
    ]
    print("             our own value        Python's value     work")
    for name, ours, theirs in tests:
        used = 0
        print(f"{name:<10}{ours():20.14g}{theirs:20.14g}{used:8d}")
```

```text
             our own value        Python's value     work
exp(-12)   6.1442123533282e-06 6.1442123533282e-06      25
exp(0.3)        1.349858807576      1.349858807576      25
sin(0.6)      0.56464247339504    0.56464247339504      34
sin(100)     -0.50636564110976   -0.50636564110976      34
ln(1.2)       0.18232155679395    0.18232155679395      21
ln(1000)       6.9077552789821     6.9077552789821      21
1.1^0.5        1.0488088481702     1.0488088481702      31
2^(1/12)       1.0594630943593     1.0594630943593      46
```

All the digits agree. For ln the program uses the series of ln((1 + t)/(1 − t)), which you met in lesson 11.3. It is faster than the one for ln(1 + x), because t is only about half as large and the even powers are missing. The libraries behind Python follow the same plan: shrink, and then a short polynomial. Only its coefficients are adjusted a little, so that the miss is spread evenly over the whole stretch.

**Your turn.** Let the cheap chip crackle. Write a function that rounds to seven digits after each step, and calculate $$e^x$$ by the plain series for x = −1, −3, −5, −8, −10, −12, −15. Print the largest term beside it. Then turn it over, 1/$$e^{-x}$$, with the same seven digits.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.


from struct import pack, unpack


def seven(v):
    """v with the seven digits of a cheap chip (a 32-bit number)."""
    return unpack("f", pack("f", v))[0]


def by_the_book(x, terms=80):
    """The plain series of e^x, rounded after every step."""
    term = total = largest = 1.0
    for k in range(1, terms):
        term = seven(seven(term * x) / k)
        total = seven(total + term)
        largest = max(largest, abs(term))
    return total, largest


print("  x    largest term     chip says       true value    turned over")
for x in (-1, -3, -5, -8, -10, -12, -15):
    total, largest = by_the_book(x)
    over = seven(1 / by_the_book(-x)[0])
    print(f"{x:4d}{largest:14.2f}{total:16.8f}{math.exp(x):16.8f}{over:15.8f}")
```

```text
  x    largest term     chip says       true value    turned over
  -1          1.00      0.36787939      0.36787944     0.36787942
  -3          4.50      0.04978701      0.04978707     0.04978706
  -5         26.04      0.00673842      0.00673795     0.00673795
  -8        416.10      0.00034861      0.00033546     0.00033546
 -10       2755.73     -0.00006256      0.00004540     0.00004540
 -12      18613.93     -0.00090441      0.00000614     0.00000614
 -15     334864.59      0.02123355      0.00000031     0.00000031
```

The mistake grows with the largest term. At −5 the fifth digit is wrong, at −8 the second, and at −10 even the sign. The last column has no such trouble, with the same chip and the same series.

</details>
