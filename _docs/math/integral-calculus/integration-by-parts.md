---
title: "Integration by Parts"
description: "One hundred patients, two ways of counting their nights, and 246 bed-days that seem to be missing. The product rule, read backwards, is a change from columns to rows. You learn to hand a derivative from one factor to the other, to choose the factor, to go round twice, to let an integral return to itself, and above all to ask what stands in the bracket at the ends. Then you hear the difference between a jump and a corner, value a rent, find lost joules, and see how a modern way of learning from data rests on one bracket that is 0."
level: Intermediate
time: 4 h
math: true
prereqs:
  - /math/integral-calculus/substitution/
  - /math/integral-calculus/antiderivatives/
  - /math/differential-calculus/products-and-quotients/
next:
  - /math/integral-calculus/trigonometric-integrals-and-substitutions/
---

## The problem

A new clinic opens, and on the first day 100 patients move in. For the next month it takes in nobody else. People recover and go home, some soon and some late. After t days there are still

$$N(t) = 100\,e^{-t/12}$$

patients in the clinic. After 30 days the insurance wants to know how many bed-days it has to pay. A bed that is used for a day is one bed-day.

- **Ana** works for the nurses. Every night they count the beds that are in use. She adds up the nights and gets 1,101.
- **Ben** works in the office. For each patient who went home there is a letter with the length of the stay. He adds up all the stays and gets 855.
- **Chen** pays the bills. "246 bed-days are missing. Who has slept there without a letter? And your letters give a mean stay of 9.3 days, but the doctors tell me that it is 12."

Nobody has made a mistake in adding. Ana's sum is $$\displaystyle\int_0^{30} N(t)\,dt$$, and that takes one line. Ben's is worse. In a short time dt after the day t, $$\tfrac{100}{12}e^{-t/12}\,dt$$ patients go home, each with a stay of t days:

$$\int_0^{30} t \cdot \frac{100}{12}\,e^{-t/12}\,dt$$

A product of two functions of t. The table does not contain it, and there is no inside with its derivative beside it. Yet Ben's sum and Ana's are about the same patients in the same beds. If you understand why they differ, you will have the value of his integral without ever looking for an antiderivative.

## Building the idea

### Step 1: One area, cut in two ways

Give every patient a bar as long as the stay. Put the bars on top of each other, the longest at the bottom. The right-hand edge of the pile is the curve N(t): at the height of the 40th bar from the bottom it shows the day on which only 40 patients were left.

Ana cuts this pile into *columns*, one for each night. Ben cuts it into *rows*, one for each patient. It is one and the same area.

But after 30 days the pile is cut off on the right. $$100\,e^{-2.5} = 8.2$$ patients are still in the clinic. Their bars reach the edge. They have filled a bed on each of the 30 nights, and for them there is no letter yet:

$$8.2 \cdot 30 = 246$$

Those are the missing bed-days. So for any day T

$$\int_0^T N\,dt = \int_0^T t \cdot (-N')\,dt + T \cdot N(T)$$

On the left all columns. On the right the rows of those who have gone, and a rectangle for those who are still there. (N′ is negative, because N falls. −N′ is the number of people who leave in a day.)

{% include figure.html name="ip-ward" caption="The stays of 100 patients as one pile. Left: cut into nights. Right: cut into patients. The block at the bottom belongs to those who are still in the clinic on day 30." %}

Now turn the equation round, and Ben's difficult integral is easy:

$$\begin{aligned} & \int_0^{30} t \cdot \frac{100}{12}\,e^{-t/12}\,dt \\[4pt] &\quad = \int_0^{30} 100\,e^{-t/12}\,dt - 246.3 \\[4pt] &\quad = 1{,}200\,(1 - e^{-2.5}) - 246.3 \\[4pt] &\quad = 1{,}101.5 - 246.3 = 855.2 \end{aligned}$$

And the mean stay? 855.2 bed-days for 91.8 people who went home are 9.3 days each. But the ones who stay long are not among them. This mean is about *those who are done*. In lesson 9.15 a manager fell for the same thing with the ages of failed heat pumps. There the formula $$m = \tfrac1k - \tfrac{T}{e^{kT} - 1}$$ had to be taken on trust. Now you can derive it: write k for 1/12, take rows equal to columns minus rectangle, and divide by the number of those who have gone. With k = 1/12 and T = 30 it gives 12 − 2.68 = 9.3. ✓

### Step 2: The product rule, read backwards

The same thing without patients. [Lesson 9.4](/math/differential-calculus/products-and-quotients/) said how a product changes: (uv)′ = u′v + uv′. Add this up from a to b. On the left stands the whole change of the product:

$$\Bigl[u\,v\Bigr]_a^b = \int_a^b u'v\,dx + \int_a^b u\,v'\,dx$$

Solve for one of the two integrals, and you have **integration by parts**:

$$\int_a^b u\,v'\,dx = \Bigl[u\,v\Bigr]_a^b - \int_a^b u'\,v\,dx$$

Say it in words. *You want to integrate a product. One factor is the derivative of something. You may take the derivative off this factor and put it on the other one. The price is a bracket at the two ends and a minus sign.*

Draw it with u on one axis and v on the other. While x runs from a to b, the point (u, v) moves along a curve. The area between the curve and one axis is ∫ u dv, the area between the curve and the other axis is ∫ v du. Together they fill the large rectangle without the small one.

{% include figure.html name="ip-plane" caption="The product uv is a rectangle. While it grows from the small one to the large one, the added region falls into two parts. Whoever knows one part and the two rectangles knows the other." %}

Try it with real numbers. Take $$\displaystyle\int x\cos x\,dx$$. Let u = x, because its derivative is only 1. Let v′ = cos x, so v = sin x. Then

$$\begin{aligned} \int x\cos x\,dx &= x\sin x - \int 1 \cdot \sin x\,dx \\[4pt] &= x\sin x + \cos x + C \end{aligned}$$

Differentiate: sin x + x cos x − sin x = x cos x ✓. The repair that you had to guess in lesson 10.4 is now part of the method.

In the visual, choose a curve and the two ends. The rows and the columns are calculated separately, and the rectangles tell you how they are related.

{% include viz.html type="function-plot" family="rows" caption="The area under a curve by columns, and the area beside it by rows. The rectangles at the two ends connect them." %}

### Step 3: Which factor is which?

You have to decide who is u and who is v′. Two conditions. You must be able to integrate v′. And the new integral, ∫ u′v, must be *easier* than the old one. So look for a factor that becomes simpler when you differentiate it, and give it the name u.

| function | u | v′ | remains |
| --- | --- | --- | --- |
| x e⁻ˣ | x | e⁻ˣ | e⁻ˣ |
| x/cos² x | x | 1/cos² x | tan x |
| x² ln x | ln x | x² | x²/3 |
| ln x | ln x | 1 | 1 |
| arctan x | arctan x | 1 | x/(1 + x²) |

Powers of x lose a degree each time. ln and arctan turn into fractions, which is a great simplification, so they are nearly always u. eˣ, sin and cos hardly change in either direction. They are glad to be v′.

In the last two lines there was no product at all, and a 1 was put there as the second factor. This is worth remembering:

$$\begin{aligned} \int \ln x \cdot 1\,dx &= x\ln x - \int \frac1x \cdot x\,dx \\[4pt] &= x\ln x - x + C \end{aligned}$$

For the arctangent the same trick gives $$x\arctan x - \tfrac12\ln(1 + x^2) + C$$. Problem 3 of [lesson 9.7](/math/differential-calculus/trigonometric-inverse-and-hyperbolic-functions/) showed you a function whose slope is the arctangent, and it was a mystery how somebody had found it. This is how.

What if you choose the other way round? For x cos x take u = cos x and v′ = x:

$$\int x\cos x\,dx = \frac{x^2}{2}\cos x + \int \frac{x^2}{2}\sin x\,dx$$

That is true and useless. The new integral is worse than the old one. A bad choice does not produce a false result. It only leads you uphill. Go back and exchange the roles.

### Step 4: More than one round

With x² e⁻ˣ one round leaves 2x e⁻ˣ. That is better but not yet done, so go round again. It is best to write two columns, down the left one derivatives and down the right one antiderivatives:

| sign | derivatives | antiderivatives |
| --- | --- | --- |
| | x² | e⁻ˣ |
| + | 2x | −e⁻ˣ |
| − | 2 | e⁻ˣ |
| + | 0 | −e⁻ˣ |

Multiply each entry on the left by the one *a line lower* on the right. The sign is the one in the line of the right-hand factor, so x² gets +, 2x gets − and 2 gets +:

$$\begin{aligned} & \int x^2 e^{-x}\,dx \\[4pt] &\quad = x^2 \cdot (-e^{-x}) - 2x \cdot e^{-x} + 2 \cdot (-e^{-x}) \\[4pt] &\quad = -(x^2 + 2x + 2)\,e^{-x} + C \end{aligned}$$

The signs alternate because every round brings one more minus. When 0 appears on the left, nothing remains, and you are done.

### Step 5: An integral that comes back

In $$I = \displaystyle\int e^{-t}\sin 2t\,dt$$ neither factor ever becomes simpler. Go round all the same, each time with the wave as u:

$$\begin{aligned} I &= -e^{-t}\sin 2t + 2\int e^{-t}\cos 2t\,dt \\[4pt] &= -e^{-t}\sin 2t + 2\left(-e^{-t}\cos 2t - 2I\right) \end{aligned}$$

After two rounds the sine is a sine again, and I stands on the right as well. That is not a failure. It is an *equation for I*: 5I = −e⁻ᵗ (sin 2t + 2 cos 2t), so

$$I = -\tfrac15\,e^{-t}\,(\sin 2t + 2\cos 2t) + C$$

In lesson 10.4 you got the same by trial with two unknown numbers. But keep the roles. If in the second round you take the exponential as u, you undo the first round and end with I = I. That is true too.

### Step 6: The constant in v is yours

From v′ you need *some* v. Which one does not matter, since a constant that is added to v cancels in the end. So choose one that helps. For x arctan x the obvious v = ½x² leaves ½ x²/(1 + x²). Take v = ½(x² + 1) instead, and the fraction disappears:

$$\begin{aligned} & \int x\arctan x\,dx \\[4pt] &\quad = \frac{x^2 + 1}{2}\arctan x - \int \frac12\,dx \\[4pt] &\quad = \frac{x^2 + 1}{2}\arctan x - \frac x2 + C \end{aligned}$$

In the same way ln(x + 3) with v = x + 3 is done in one line. And with limits you can choose the constant so that the bracket is 0 at one end. Problem 7 lives on that.

### Step 7: Look at the ends

For calculating, the bracket is a small matter. For understanding, it is the main thing. It says what happens at the two *ends*. In the clinic it was the people who are still there.

If u or v is 0 at both ends, then the bracket is 0, and

$$\int_a^b u\,v'\,dx = -\int_a^b u'\,v\,dx$$

Then you can move a derivative *free of charge*. That is worth a lot if one of the two functions is difficult to differentiate: because it was measured and is full of noise, or because nobody has a formula for it. In papers this step reads: "Integrating by parts, the boundary term vanishes." (The bracket is also called the **boundary term**.) When you read this sentence, stop. *Why* does it vanish? Is it 0 at the left end? At the right? Is there an end in between, at a place where something jumps? The next three examples and the paper of this lesson are about these questions.

## Where the formula comes from

**The proof.** Let u and v have continuous derivatives on the whole stretch from a to b. Then uv is an antiderivative of u′v + uv′, by the product rule. The fundamental theorem gives the bracket, and the integral of a sum is the sum of the integrals. That is all. But look at the condition: *on the whole stretch*. If u or v jumps somewhere between a and b, then uv is not an antiderivative there, and the formula is false as it stands. Example 3 shows what that costs. A mere *corner* does no harm. Cut the stretch at the corner and use the formula on both sides. Each side has a bracket there, but uv has the same value in both, once as an upper end and once as a lower one, so they cancel.

**The same for numbers in a list.** You need no calculus to see the core. Ten people sit in a waiting room. After one hour 7 are still there, after two hours 4, after three hours 3. How many hours have they spent there in these three hours?

By hours: 10 + 7 + 4 = 21. By people: 3 left after one hour, 3 after two, 1 after three, which is 3 + 6 + 3 = 12. The 3 who are still sitting there have spent 9 hours. Together 21. ✓ In letters, with N₀, N₁, …, Nₙ people after each hour:

$$\sum_{k=1}^{n} N_{k-1} = \sum_{k=1}^{n} k\,(N_{k-1} - N_k) + n\,N_n$$

Write out the right side for n = 3, and everything but N₀ + N₁ + N₂ cancels. Make the hours shorter and shorter, and the differences become −N′ dt. The integral formula is this list with thin strips. You will meet the version for sums again when series are added up in Stage 11.

**Rows are columns of the inverse.** If f rises, then a row at the height y reaches from the axis to the place x with f(x) = y. That is the inverse function. So the area by rows is an integral of the inverse:

$$\begin{aligned} \int_a^b f(x)\,dx &= b\,f(b) - a\,f(a) \\[4pt] &\quad - \int_{f(a)}^{f(b)} f^{-1}(y)\,dy \end{aligned}$$

Whoever can integrate a function can integrate its inverse too, from a picture. The logarithm from 1 to e: the rectangle e · 1, minus the rows, which are $$\displaystyle\int_0^1 e^y\,dy = e - 1$$. That leaves 1. And [e ln e − e] − [0 − 1] is 1 as well. ✓

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Write down the product rule, integrate every term, and move one of them to the other side. That takes ten seconds and never gets a sign wrong. Then ask of the bracket: what happens at the two ends, and is there a jump between them?
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Why a saw sounds sharp

A synthesizer offers two shapes for the same note. The *saw* falls evenly from 1 to −1 and jumps back. In the first period it is f(t) = 1 − 2t. The *triangle* rises and falls at the same steepness and never jumps. It rises with the slope 4, falls from t = ¼ on with −4 and rises again from ¾ on. Both have the same pitch and the same height. The saw sounds sharp and buzzing, the triangle soft, almost like a flute.

What the ear hears are overtones, waves with twice, three times, k times the frequency. The strength of the k-th overtone in a shape f is

$$b_k = 2\int_0^1 f(t)\,\sin(2\pi k t)\,dt$$

(This integral picks out one overtone and is blind to all others. By [lesson 6.8](/math/trigonometry/angle-sums/) the product of two different waves is a sum of waves, and those have the mean 0. A sine times itself has the mean ½. Stage 17 is about this.)

**Asked.** (a) How strong are the overtones of the saw? (b) And of the triangle? (c) What in the shape decides how sharp it sounds?

**Plan.** The shapes are made of straight pieces. Their derivatives are constant, so take u = f. Let v′ be the wave, with $$v = -\tfrac{\cos 2\pi k t}{2\pi k}$$.

**Work.** (a) First the bracket. The cosine is 1 at both ends. f is 1 at the start and −1 at the end, just before the jump:

$$\left[-f(t)\,\frac{\cos 2\pi k t}{2\pi k}\right]_0^1 = \frac{1}{2\pi k} + \frac{1}{2\pi k} = \frac{1}{\pi k}$$

What remains is f′ = −2 times the integral of a cosine over k full periods, and that is 0. So

$$b_k = \frac{2}{\pi k}$$

*All* of it comes from the bracket. The jump makes the overtones.

(b) The triangle is 0 at t = 0 and at t = 1, so the bracket is 0. What remains is

$$\frac{1}{2\pi k}\int_0^1 f'(t)\,\cos(2\pi k t)\,dt$$

with f′ = 4, −4, 4 on the three pieces. Write s for sin(πk/2). For an odd k the sine 2πkt has the values 0, s, −s, 0 at the ends of the pieces. So the integral is $$\tfrac{4}{2\pi k}\,\bigl(s + 2s + s\bigr) = \tfrac{8s}{\pi k}$$, and

$$b_k = 2 \cdot \frac{1}{2\pi k} \cdot \frac{8s}{\pi k} = \frac{8s}{\pi^2 k^2}$$

s is 1, −1, 1, … for k = 1, 3, 5, … For an even k all these sines are 0, and so is the strength.

| k | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| saw | 0.637 | 0.318 | 0.212 | 0.159 | 0.127 |
| triangle | 0.811 | 0 | −0.090 | 0 | 0.032 |

(c) Each round of integration by parts brings one factor 1/k. For the saw the first bracket already leaves something, because of the jump: the overtones fall like 1/k. The triangle has no jump, only corners. The first bracket is 0, and only the second round, with the jumps of f′, leaves something: 1/k².

**Close.** For a shape without corners you could go one round further, and its overtones would fall like 1/k³. *How smooth a curve is decides how fast its overtones fade.* One reads this off from the ends and the joints without calculating a single integral completely. It is also the reason why a photo with hard edges needs more storage than one with soft transitions: programs that compress pictures store waves, and an edge needs many of them.

{% include figure.html name="ip-saw" caption="Two shapes of the same height and the size of their overtones. The jump keeps the overtones alive. The corner lets them die quickly." %}

### Example 2: Your move. A field for solar panels

A farmer owns a dry field. A company offers rent for 15 years: 40,000 a year at the start, rising evenly by 3,000 with every year. Another company wants to buy the right for 15 years with a single payment of 650,000 today. The farmer can invest money at 4 per cent. In thousands, the rent is worth today

$$V = \int_0^{15} (40 + 3t)\,e^{-0.04t}\,dt$$

- (a) What does the factor $$e^{-0.04t}$$ do, and why is it there?
- (b) Which factor is u? Find V.
- (c) Which offer is better?
- (d) The result has three terms, 40/0.04, 85/0.04 and 3/0.04². What does each one mean in money?

<details class="check" markdown="1">
<summary>Part (a): money that comes later</summary>

1,000 today grows to 1,000 · $$e^{0.04t}$$ in t years. So 1,000 that come in t years are worth 1,000 · $$e^{-0.04t}$$ today. Each small payment (40 + 3t) dt is brought back to today and then added.

</details>

<details class="check" markdown="1">
<summary>Part (b): the value</summary>

u = 40 + 3t, because its derivative is only 3. v = −$$e^{-0.04t}$$/0.04.

$$\begin{aligned} V &= \left[-\frac{40 + 3t}{0.04}\,e^{-0.04t}\right]_0^{15} \\[4pt] &\quad + \frac{3}{0.04}\int_0^{15} e^{-0.04t}\,dt \\[4pt] &= \frac{40}{0.04} - \frac{85}{0.04}\,e^{-0.6} + \frac{3}{0.04^2}\,\bigl(1 - e^{-0.6}\bigr) \\[4pt] &= 1{,}000 - 1{,}166.2 + 846.0 = 679.8 \end{aligned}$$

</details>

<details class="check" markdown="1">
<summary>Part (c): the choice</summary>

The rent is worth 679,800 today and the payment 650,000. The rent is better by some 30,000, if the company still exists in 15 years. Added up without interest the rent is 62.5 · 15 = 937.5 thousand. Whoever compares 937,500 with 650,000 sees a gap ten times as large as it is.

</details>

<details class="check" markdown="1">
<summary>Part (d): the three terms</summary>

A rent of 40 a year *without end* is worth 40/0.04 = 1,000 today, for 4 per cent of 1,000 is 40. That is the first term. After 15 years the rent has risen to 85, and then it stops. An endless rent of 85 would be worth 2,125 at that time, or 2,125 · $$e^{-0.6}$$ = 1,166 today. This is taken away again: the bracket at the far end. And each year brings a raise of 3, which is itself an endless rent worth 3/0.04 = 75. Fifteen years of such raises, brought back to today, are the third term. The columns are payments, the rows are raises.

</details>

### Example 3: Off the usual path. The lost 1,000 joules

A winch pulls two sacks of sand up a ramp. One of them leaks. A sensor reports the position x(t), here simply x = 0.5t metres. The force is known from the weight of the sacks: it falls from 900 newtons by 25 newtons in every second. After 4 seconds a helper cuts one sack loose, and from then on the force is 300 newtons, until the winch stops at t = 10 seconds. How much work has the winch done?

**Asked.** The work is $$W = \displaystyle\int_0^{10} F(t)\,x'(t)\,dt$$. The readings of a real position sensor tremble, and lesson 9.7 has shown what differentiating does to a tremor. So the technician wants to avoid x′.

**The wrong turn.** "By parts! Then the derivative falls on F, and F has a clean formula: F′ is −25 up to 4 seconds and 0 after that."

$$\begin{aligned} W &= \Bigl[F\,x\Bigr]_0^{10} - \int_0^{10} F'\,x\,dt \\[4pt] &= 300 \cdot 5 + 25\int_0^4 0.5t\,dt \\[4pt] &= 1{,}500 + 100 = 1{,}600 \end{aligned}$$

But the meter of the motor shows 2,600 joules. "So 1,000 joules get lost in the gear."

**How to notice.** An estimate is enough. On the first 2 metres the force is never below 800 newtons, on the other 3 metres it is 300. That makes at least 1,600 + 900 = 2,500 joules. And the reason: the formula needs an F that is the running total of its F′. This F falls from 900 to 300, by 600. The integral of the technician's F′ is only −100. The other 500 fell in a single moment, and no derivative has seen them.

**Work.** Cut at the jump and treat each piece by itself.

$$\begin{aligned} \text{0 to 4 s:}\quad & 800 \cdot 2 + 100 = 1{,}700 \\ \text{4 to 10 s:}\quad & 300 \cdot 5 - 300 \cdot 2 = 900 \end{aligned}$$

Together 2,600 joules. ✓ The gear is innocent. Compare with the wrong turn: the difference is 800 · 2 − 300 · 2, *the height of the jump times the value of the other factor at this place*, 500 · 2 = 1,000. At a jump there is an inner end, and it has its own bracket.

**Close.** The idea of the technician was good. If the force has a formula and the position is a noisy record, the derivative belongs on the force. It only has to be used on stretches where nothing jumps. The direct way confirms it, since the speed is a constant 0.5: 0.5 · (3,600 − 200 + 1,800) = 2,600.

{% include figure.html name="ip-winch" caption="The force over the position. The area is the work. The rows of the slow leak are the thin wedge at the top. The block below it belongs to the jump, and the formula without the inner bracket does not count it." %}

## What people get wrong

**The sign of the second integral.** "∫ x eˣ dx = x eˣ + eˣ." **How to notice:** differentiate. The surplus must cancel, not double.

**Forgetting the limits in the bracket.** With limits, uv is a number and not a function. **How to notice:** an x is left in the value of a definite integral.

**Choosing a v′ that nobody can integrate.** For x $$e^{x^2}$$ somebody takes u = x and v′ = $$e^{x^2}$$. **How to notice:** you are looking for v and do not find it. An inside with its derivative beside it wants substitution and not parts.

**Exchanging the roles in the second round.** **How to notice:** everything cancels and I = I remains.

**Going on although it gets worse.** **How to notice:** the power of x grows. One round in the wrong direction is no harm. Exchange u and v′.

**Dropping the bracket because "it always vanishes".** **How to notice:** put in both ends. A bracket vanishes if one factor is 0 at each end, or if uv has the same value at both, as it has after a full period. There is no other reason.

**Integrating across a jump.** **How to notice:** compare the change of u from end to end with the integral of its derivative. If they differ, something has jumped.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** The factor u is given.

- (a) $$\displaystyle\int x\cos 3x\,dx$$ with u = x
- (b) $$\displaystyle\int x\,e^{-2x}\,dx$$ with u = x
- (c) $$\displaystyle\int x\ln x\,dx$$ with u = ln x
- (d) $$\displaystyle\int (2x + 1)\sin x\,dx$$ with u = 2x + 1
- (e) $$\displaystyle\int \frac{x}{\cos^2 x}\,dx$$ with u = x
- (f) $$\displaystyle\int x\sinh x\,dx$$ with u = x

<details class="check" markdown="1">
<summary>Solution</summary>

(a) v = ⅓ sin 3x. ⅓ x sin 3x − ⅓ ∫ sin 3x dx = ⅓ x sin 3x + (1/9) cos 3x + C.

(b) v = −½ $$e^{-2x}$$. −½ x $$e^{-2x}$$ + ½ ∫ $$e^{-2x}$$ dx = −½ x $$e^{-2x}$$ − ¼ $$e^{-2x}$$ + C.

(c) v = ½x². ½ x² ln x − ½ ∫ x dx = ½ x² ln x − ¼ x² + C.

(d) v = −cos x. −(2x + 1) cos x + 2 ∫ cos x dx = −(2x + 1) cos x + 2 sin x + C.

(e) v = tan x. x tan x − ∫ tan x dx = $$x\tan x + \ln\lvert\cos x\rvert + C$$.

(f) v = cosh x. x cosh x − ∫ cosh x dx = x cosh x − sinh x + C.

**Check.** Differentiate (d): −2 cos x + (2x + 1) sin x + 2 cos x = (2x + 1) sin x ✓. In every one of these results the surplus of the product rule is cancelled by the second term. If it is not, a sign is wrong.

**Answer:** (a) ⅓ x sin 3x + (1/9) cos 3x. (b) −½ x $$e^{-2x}$$ − ¼ $$e^{-2x}$$. (c) ½ x² ln x − ¼ x². (d) −(2x + 1) cos x + 2 sin x. (e) $$x\tan x + \ln\lvert\cos x\rvert$$. (f) x cosh x − sinh x. Each with + C.

</details>

**2.** Choose the roles yourself. Two of these need two rounds, and one comes back.

- (a) $$\displaystyle\int \arcsin x\,dx$$
- (b) $$\displaystyle\int \sqrt x\,\ln x\,dx$$
- (c) $$\displaystyle\int (\ln x)^2\,dx$$
- (d) $$\displaystyle\int x^2\sin x\,dx$$
- (e) $$\displaystyle\int e^{2x}\cos x\,dx$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) u = arcsin x, v′ = 1. There remains ∫ x/√(1 − x²) dx, and that is −√(1 − x²) by substitution. So x arcsin x + √(1 − x²) + C.

(b) u = ln x, v = ⅔ $$x^{3/2}$$. There remains ⅔ ∫ $$x^{1/2}$$ dx. So ⅔ $$x^{3/2}$$ ln x − (4/9) $$x^{3/2}$$ + C.

(c) u = (ln x)², v = x, u′ = 2 (ln x)/x. The x cancels: x (ln x)² − 2 ∫ ln x dx = x (ln x)² − 2x ln x + 2x + C.

(d) Derivatives x², 2x, 2, 0. Antiderivatives −cos x, −sin x, cos x. With the signs +, −, +: −x² cos x + 2x sin x + 2 cos x + C.

(e) With the wave as u both times: I = ½ $$e^{2x}$$ cos x + ½ ∫ $$e^{2x}$$ sin x dx, and the second integral is ½ $$e^{2x}$$ sin x − ½ I. So I = ½ $$e^{2x}$$ cos x + ¼ $$e^{2x}$$ sin x − ¼ I, and I = ⅕ $$e^{2x}$$ (2 cos x + sin x) + C.

**Check.** Differentiate (e): ⅕ $$e^{2x}$$ (4 cos x + 2 sin x − 2 sin x + cos x) = $$e^{2x}$$ cos x ✓.

**Answer:** (a) x arcsin x + √(1 − x²). (b) ⅔ $$x^{3/2}$$ ln x − (4/9) $$x^{3/2}$$. (c) x (ln x)² − 2x ln x + 2x. (d) −x² cos x + 2x sin x + 2 cos x. (e) ⅕ $$e^{2x}$$ (2 cos x + sin x). Each with + C.

</details>

**3.** With limits. Evaluate the bracket at once.

- (a) $$\displaystyle\int_0^1 x\,e^{-x}\,dx$$
- (b) $$\displaystyle\int_0^{\pi/2} x\cos x\,dx$$
- (c) $$\displaystyle\int_0^1 \arctan x\,dx$$
- (d) Find $$\displaystyle\int_0^1 \arcsin x\,dx$$ from a picture, with the rows of the arcsine. Compare with 2(a).

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\Bigl[-x\,e^{-x}\Bigr]_0^1 + \displaystyle\int_0^1 e^{-x}\,dx = -\tfrac1e + 1 - \tfrac1e = 1 - \tfrac2e = 0.264$$.

(b) $$\Bigl[x\sin x\Bigr]_0^{\pi/2} - \displaystyle\int_0^{\pi/2}\sin x\,dx = \tfrac\pi2 - 1 = 0.571$$.

(c) $$\Bigl[x\arctan x\Bigr]_0^1 - \tfrac12\Bigl[\ln(1 + x^2)\Bigr]_0^1 = \tfrac\pi4 - \tfrac12\ln 2 = 0.439$$.

(d) y = arcsin x reaches the height π/2 at x = 1. The rectangle is 1 · π/2. The rows reach from the axis to x = sin y, and their area is $$\displaystyle\int_0^{\pi/2}\sin y\,dy = 1$$. So the area below the curve is π/2 − 1. With 2(a): [x arcsin x + √(1 − x²)] from 0 to 1 = π/2 − 1 ✓.

**Check.** (b) and (d) have the same value. In (b) the curve is x cos x, in (d) it is the arcsine. With the ruler x = sin y the second integral turns into the first.

**Answer:** (a) 0.264. (b) 0.571. (c) 0.439. (d) π/2 − 1 = 0.571.

</details>

**4.** Substitution, parts, or both? Decide first, and give the reason in one sentence. Then calculate.

- (a) $$\displaystyle\int \frac{\ln x}{x^2}\,dx$$
- (b) $$\displaystyle\int \frac{\ln x}{x}\,dx$$
- (c) $$\displaystyle\int x^3\cos(x^2)\,dx$$
- (d) $$\displaystyle\int e^{\sqrt x}\,dx$$
- (e) $$\displaystyle\int \frac{x}{\sqrt{x + 1}}\,dx$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Parts: 1/x² is not the derivative of the logarithm, but it is easy to integrate. u = ln x, v = −1/x: −(ln x)/x + ∫ dx/x² = −(ln x + 1)/x + C.

(b) Substitution: 1/x *is* the derivative of ln x. ½ (ln x)² + C.

(c) Both. First the ruler w = x², dw = 2x dx, which takes one x away: ½ ∫ w cos w dw. Then Step 2: ½ (w sin w + cos w) = ½ (x² sin(x²) + cos(x²)) + C.

(d) Both. The ruler w = √x with dx = 2w dw: 2 ∫ w $$e^w$$ dw = 2 (w − 1) $$e^w$$ = 2 (√x − 1) $$e^{\sqrt{x}}$$ + C.

(e) Either. With the ruler w = x + 1: ⅔ $$(x+1)^{3/2}$$ − 2 $$(x+1)^{1/2}$$ + C. By parts with v = 2√(x + 1): 2x √(x + 1) − (4/3)$$(x+1)^{3/2}$$ + C.

**Check.** Are the two results in (e) the same? Take out √(x + 1): the first is ⅔(x + 1) − 2 = ⅔x − 4/3, the second 2x − (4/3)(x + 1) = ⅔x − 4/3 ✓.

**Answer:** (a) −(ln x + 1)/x. (b) ½ (ln x)². (c) ½ (x² sin(x²) + cos(x²)). (d) 2 (√x − 1) $$e^{\sqrt{x}}$$. (e) ⅔ (x − 2) √(x + 1). Each with + C.

</details>

**5.** Five workings from a notebook. Which are right? Name the mistake in the others.

- (a) $$\displaystyle\int_0^\pi x\sin x\,dx = \Bigl[-x\cos x\Bigr]_0^\pi + \int_0^\pi\cos x\,dx = \pi$$
- (b) $$\displaystyle\int x\,e^{x^2}\,dx$$ with u = x and v′ = $$e^{x^2}$$: "This cannot be solved, because v has no formula."
- (c) $$\displaystyle\int \frac{dx}{x}$$ with u = 1/x and v = x is $$1 + \displaystyle\int \frac{dx}{x}$$. "So 0 = 1."
- (d) $$\displaystyle\int_0^1 \ln(1 + x)\,dx = \Bigl[(1 + x)\ln(1 + x)\Bigr]_0^1 - \int_0^1 1\,dx = 2\ln 2 - 1$$
- (e) $$\displaystyle\int_0^2 x\,f''(x)\,dx = \Bigl[x\,f'(x)\Bigr]_0^2 - \int_0^2 f'(x)\,dx = 2f'(2) - f(2)$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Right. The last integral is 0, and the bracket is −π · (−1) = π.

(b) The choice was bad, and the conclusion is wrong. An inside with its derivative beside it wants substitution: ½ $$e^{x^2}$$ + C.

(c) The working is right, the conclusion is not. An integral without limits is a family of functions, and two members differ by a constant. So "1 + the family" is the same family. With limits the 1 becomes $$\Bigl[1\Bigr]_a^b = 1 - 1 = 0$$, and nothing strange is left.

(d) Right. The free constant was chosen as in Step 6: v = 1 + x.

(e) The second integral is f(2) − f(0), so the result is 2f′(2) − f(2) + f(0). The lower limit was forgotten.

**Check.** (e) with f = x²: ∫ 2x dx from 0 to 2 is 4. The formula: 2 · 4 − 4 + 0 = 4 ✓. Here f(0) = 0, and the mistake would not have shown. With f = x² + 1: 8 − 5 + 1 = 4 ✓, and the notebook gets 3. *Test a formula with a function that is not 0 at the ends.*

**Answer:** (a) and (d) are right. (b) substitution. (c) the constant. (e) + f(0) is missing.

</details>

### In the wild

**6.** *What a saver earns.* Mira buys shares of one fund, 8 every month, spread evenly over the month. The price after t months is p(t) euros, and she owns q(t) = 8t shares. After 24 months she wants to know how much of the value is her own money and how much is gain.

- (a) The value at the end is p · q. Write its change as a sum of two integrals. Which one is the money that she has paid, and which one the gain?
- (b) The price rises evenly: p = 50 + 2t. Find the value, the sum paid and the gain.
- (c) The price rises to 74 and comes back: p = 50 + t(24 − t)/6. At the end it is 50, as it was at the start. Find the gain.
- (d) What would the gain be if the price first fell in the same way and came back, p = 50 − t(24 − t)/6? Explain the result to Mira without a formula.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$p\,q = \displaystyle\int_0^{24} p\,q'\,dt + \int_0^{24} q\,p'\,dt$$. In the first, q′ dt shares are bought at the price p: money paid. In the second, the price changes by p′ dt while she owns q shares: gain. (At the start q = 0, so the bracket has only its upper end.)

(b) Value: 98 · 192 = 18,816 euros. Paid: 8 ∫ (50 + 2t) dt = 8 · (1,200 + 576) = 14,208. Gain: ∫ 8t · 2 dt = 8 · 576 = 4,608. Together 18,816 ✓.

(c) p′ = (24 − 2t)/6. The gain is

$$\begin{aligned} \int_0^{24} 8t \cdot \frac{24 - 2t}{6}\,dt &= \frac43\Bigl[12t^2 - \tfrac23 t^3\Bigr]_0^{24} \\[4pt] &= -3{,}072 \end{aligned}$$

A loss of 3,072 euros, although the price is where it was.

(d) The sign of p′ turns round, so + 3,072 euros. When the price falls first, Mira has few shares to lose with. When it rises again, she has many. In (c) it is the other way round: it rises while she has little and falls while she has a lot.

{% include figure.html name="ip-saver" caption="Price against number of shares, for (c) and (d). The box is the value at the end. The area under each path is the money paid. A path above the box costs more than the shares are worth at the end." %}

**Check.** (c) by the other integral. Paid: 8 ∫ p dt = 8 · (1,200 + 384) = 12,672, because ∫ t(24 − t)/6 dt = 24³/36 = 384. The value is 50 · 192 = 9,600. The difference is −3,072 ✓.

**Answer:** (a) ∫ p dq is paid, ∫ q dp is gained. (b) 18,816 = 14,208 + 4,608. (c) −3,072. (d) + 3,072.

</details>

**7.** *Push early.* A space probe has an electric engine that pushes weakly for a long time. The probe starts from rest, relative to its companion, and accelerates with a(t) metres per second squared. How far from the companion is it at the time T?

- (a) The distance is ∫ v dt, with v′ = a and v(0) = 0. Use parts, with the factor 1 and with the constant chosen so that the bracket is 0 at both ends. Show that $$x(T) = \displaystyle\int_0^T (T - t)\,a(t)\,dt$$. What does it say in words?
- (b) The journey takes 100 days. The engine gives 0.0005 metres per second squared, and the fuel lasts for 10 days. How far does the probe get if it pushes on the first 10 days, and how far if it pushes on the last 10?
- (c) The probe has to be at rest again when it arrives. It gets twice the fuel, pushes for 10 days at the start and brakes for 10 days at the end. How far does it get now?
- (d) What was so practical about (a), compared with integrating twice?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) u = v, and for the factor 1 take the antiderivative −(T − t). It is 0 at t = T:

$$\begin{aligned} & \int_0^T v \cdot 1\,dt \\[4pt] &\quad = \Bigl[-v\,(T - t)\Bigr]_0^T + \int_0^T (T - t)\,a\,dt \\[4pt] &\quad = \int_0^T (T - t)\,a\,dt \end{aligned}$$

At t = 0, v = 0, and at t = T the other factor is 0. In words: a push at the time t gives a little speed, a dt, and this speed lasts for the *rest* of the journey, T − t. Each push counts as much as the time that it still has.

(b) Ten days are 864,000 seconds, so the push gives 0.0005 · 864,000 = 432 metres per second. The rest of the time is on average 95 days for the early push and 5 days for the late one. Early: 432 · 95 · 86,400 = 3.55 · 10⁹ metres, 3.55 million kilometres. Late: 432 · 5 · 86,400 = 1.87 · 10⁸ metres, 187,000 kilometres. The same fuel, a nineteenth of the way.

(c) The braking takes away 432 metres per second with a mean remaining time of 5 days. So 432 · (95 − 5) · 86,400 = 3.36 · 10⁹ metres. Braking costs little distance, but it costs the second half of the fuel.

(d) One integral in place of two, and no intermediate speed that would have to be stored for all times. One can also see at a glance what every single push contributes.

**Check.** A push that lasts the whole time: x = a ∫ (T − t) dt = ½aT² ✓.

**Answer:** (a) Push times remaining time. (b) 3.55 million km and 187,000 km. (c) 3.36 million km.

</details>

**8.** *How clear is a hall?* When somebody claps in a concert hall, the sound energy that arrives after t seconds falls like $$e^{-kt}$$. Acousticians describe a hall by the *centre time*, the mean arrival time of the energy:

$$t_c = \frac{\int_0^T t\,e^{-kt}\,dt}{\int_0^T e^{-kt}\,dt}$$

T is the length of the recording. A small centre time means clear speech, a large one means full sound.

- (a) Find $$t_c$$. Where have you seen this formula before?
- (b) A hall has the reverberation time 2.0 seconds. After that time the energy is down to a millionth. Find k, and the centre time for a very long recording.
- (c) An app stops recording after 0.25 seconds and reports a centre time of 91 milliseconds, "good for speech". Check the number. What has happened?
- (d) How long must the recording be, so that the centre time is off by at most 1 per cent?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) By parts the top is $$-\tfrac{T}{k}e^{-kT} + \tfrac{1}{k^2}(1 - e^{-kT})$$. The bottom is $$\tfrac1k(1 - e^{-kT})$$. Divide:

$$t_c = \frac1k - \frac{T\,e^{-kT}}{1 - e^{-kT}} = \frac1k - \frac{T}{e^{kT} - 1}$$

It is the mean stay in the clinic and the mean age of the failed heat pumps.

(b) $$e^{-2k} = 10^{-6}$$, so k = 3 ln 10 = 6.91 per second. For a large T the second term is 0, and 1/k = 0.145 seconds, 145 milliseconds.

(c) kT = 1.727 and $$e^{1.727} - 1 = 4.62$$, so 0.1448 − 0.25/4.62 = 0.0907. The number is right for what was recorded. But the late sound, which makes the hall unclear, was cut off. The app has described its own recording time as much as the hall.

(d) T/($$e^{kT}$$ − 1) must be at most 0.00145. For T = 0.9 it is 0.9/500 = 0.0018, for T = 1.0 it is 1/999 = 0.0010. So about one second, half of the reverberation time.

**Check.** For an extremely short recording the formula goes to T/2, as lesson 9.15 found: 0.125 for T = 0.25. The 0.091 lie below that, as they must.

**Answer:** (a) 1/k − T/($$e^{kT}$$ − 1). (b) k = 6.91, 145 ms. (c) The cut-off, 91 ms. (d) About 1 s.

</details>

**9.** *What is a museum worth?* At an entrance fee of p euros, $$q(p) = 400\,(1 - p/40)^2$$ people come in a day. (Nobody pays more than 40.) The fee is 8 euros.

- (a) How many people come, and how much do they pay together?
- (b) A visitor who would have paid as much as w euros gains w − 8. How many visitors have their limit between w and w + dw? Write the gain of all visitors together as an integral over w.
- (c) Show by parts that the gain is $$\displaystyle\int_8^{40} q(p)\,dp$$. Calculate it.
- (d) The city raises the fee to 12 euros. By how much do the takings rise, and by how much does the gain of the visitors fall?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) q(8) = 400 · 0.64 = 256 people, and 256 · 8 = 2,048 euros.

(b) q(w) people have a limit of at least w. So −q′(w) dw have it between w and w + dw, and the gain is $$\displaystyle\int_8^{40} (w - 8)\,(-q'(w))\,dw$$.

(c) u = w − 8 and v = −q:

$$\Bigl[-(w - 8)\,q(w)\Bigr]_8^{40} + \int_8^{40} q(w)\,dw$$

The bracket is 0 at both ends, at 8 because of the first factor and at 40 because of the second. With 1 − w/40 as the ruler the integral is 400 · 40 · 0.8³/3 = 2,731 euros.

(d) q(12) = 400 · 0.49 = 196, takings 2,352, which is 304 more. The gain is 400 · 40 · 0.7³/3 = 1,829, about 900 less. The visitors lose three times as much as the city gets.

{% include figure.html name="ip-museum" caption="Visitors against the fee. The block is what the city takes at 8 euros. The area to the right of it is what the visitors gain: one row for each visitor, or one column for each step of the fee." %}

**Check.** The rows are people, the columns are steps of the fee: at each fee p above 8, q(p) people would still come. That is the picture of the clinic, with euros for days. ✓

**Answer:** (a) 256 people, 2,048 euros. (c) 2,731 euros. (d) + 304 for the city, about −900 for the visitors.

</details>

**10.** *How rare is rare?* Deviations in a process often follow the bell curve. The share that lies more than a units above the mean is

$$Q(a) = 0.3989\int_a^\infty e^{-x^2/2}\,dx$$

There is no formula for the antiderivative. But for large a, parts give narrow bounds. (Take the integral up to a huge number. There all brackets are 0.)

- (a) Write $$e^{-x^2/2} = \tfrac1x \cdot x\,e^{-x^2/2}$$ and use parts. Why is $$Q(a) < \tfrac{0.3989}{a}\,e^{-a^2/2}$$?
- (b) Do the same with the integral that remained. Show that Q(a) is larger than this bound times 1 − 1/a².
- (c) A machine makes a part that is unusable if it lies more than 4 units above the mean. Between which bounds is the share? One in how many?
- (d) What do the bounds say for a = 1? Why are they of no use there?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) u = 1/x, v = $$-e^{-x^2/2}$$, by substitution. So

$$\int_a^\infty e^{-x^2/2}\,dx = \frac{e^{-a^2/2}}{a} - \int_a^\infty \frac{e^{-x^2/2}}{x^2}\,dx$$

What is taken away is positive.

(b) $$\tfrac{1}{x^2}\,e^{-x^2/2} = \tfrac{1}{x^3} \cdot x\,e^{-x^2/2}$$. By parts this integral is $$\tfrac{1}{a^3}e^{-a^2/2}$$ minus something positive. So less than $$\tfrac{1}{a^3}e^{-a^2/2}$$ is taken away in (a), and what remains is larger than $$\tfrac1a\,e^{-a^2/2}\,\bigl(1 - \tfrac{1}{a^2}\bigr)$$.

(c) $$e^{-8} = 0.00033546$$. The upper bound is 0.3989 · 0.00033546/4 = 0.00003345, the lower one 15/16 of it, 0.00003136. So between 1 in 31,900 and 1 in 29,900. (The true value is 1 in 31,574.)

(d) Above: 0.3989 · 0.6065 = 0.242. Below: 0. The true value is 0.159. Between 0 and 0.242 there is nearly everything. The bounds live on 1/a² being small.

**Check.** Each round takes a factor 1/x² more, and the signs alternate. So the true value always lies between two neighbouring rounds. This is a first example of a series that is good for large a, and Stage 11 has more of them.

**Answer:** (c) Between 0.0000313 and 0.0000335, about 1 in 31,000. (d) Between 0 and 0.242, useless.

</details>

### Stretch

**11.** *A recipe that explodes.* Let $$E_n = \displaystyle\int_0^1 x^n\,e^{x - 1}\,dx$$.

- (a) Find E₀ and show by parts that Eₙ = 1 − n Eₙ₋₁.
- (b) Calculate E₁ to E₈ with four decimals, starting from E₀ = 0.6321. What is wrong with E₈?
- (c) Without calculating: why must E₈ lie between 0 and 1/9?
- (d) The start was wrong by 0.00002. What became of this error on the way to E₈?
- (e) Turn the recipe round: Eₙ₋₁ = (1 − Eₙ)/n. Start with the crude E₁₂ = 0 and go down to E₈. How large is the error now?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) E₀ = [$$e^{x-1}$$] from 0 to 1 = 1 − 1/e = 0.6321. With u = xⁿ and v = $$e^{x-1}$$ the bracket is 1 for n ≥ 1, and n Eₙ₋₁ remains.

(b) 0.3679, 0.2642, 0.2074, 0.1704, 0.1480, 0.1120, 0.2160, −0.7280. The integral of a positive function cannot be negative.

(c) On 0 to 1 the exponential lies between 1/e and 1. So Eₙ is positive and less than the integral of xⁿ, which is 1/(n + 1).

(d) Every step multiplies the error by −n. After 8 steps it has the factor 8! = 40,320, and 0.00002 · 40,320 = 0.8. That is the whole nonsense. (0.6321 is too small by 0.0000206, and 0.0000206 · 40,320 = 0.83. The true value is 0.1009, and 0.1009 − 0.83 = −0.73 ✓.)

(e) E₁₁ = 1/12 = 0.0833, E₁₀ = 0.9167/11 = 0.0833, E₉ = 0.0917, E₈ = 0.9083/9 = 0.1009. The first error was at most 1/13, and it was divided by 12, 11, 10 and 9. That is less than 0.00001.

{% include figure.html name="ip-recipe" caption="The same recipe forwards and backwards. Forwards an error of 0.00002 is multiplied by 1, 2, 3 and so on up to 8. Backwards an error of up to 0.08 is divided at every step." %}

**Check.** The formula is exact in both directions. Only the *rounding* decides. An exact formula can be a bad recipe.

**Answer:** (b) E₈ = −0.728, impossible. (d) It was multiplied by 40,320. (e) 0.1009, right to four decimals.

</details>

**12.** *A rule for the bell curve.* Let $$q(z) = 0.3989\,e^{-z^2/2}$$ be the density of the bell curve. Write M[h] for the mean of h(z), the integral of h(z) q(z) over the whole line. The area under q is 1.

- (a) Show that q′ = −z q. Conclude by parts that M[z g(z)] = M[g′(z)] for every g that does not grow too fast.
- (b) Find M[z²], M[z⁴] and M[z⁶] from it.
- (c) In [lesson 10.5](/math/integral-calculus/substitution/) a paper bent the bell curve with f(z) = z + 2 tanh z. Show that M[f²] is exactly 5. No table is needed, although M[tanh² z] has no formula.
- (d) For which u is M[(z + u tanh z)²] independent of M[tanh² z]?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The chain rule gives q′ = −z q. So z q = −q′, and

$$\begin{aligned} \int g\,z\,q\,dz &= -\int g\,q'\,dz \\[4pt] &= -\Bigl[g\,q\Bigr] + \int g'\,q\,dz \end{aligned}$$

The bracket is 0 at both ends if g q goes to 0 there. $$e^{-z^2/2}$$ is stronger than every power.

(b) g = z: M[z²] = M[1] = 1. g = z³: M[z⁴] = 3 M[z²] = 3. g = z⁵: M[z⁶] = 5 · 3 = 15.

(c) f² = z² + 4 z tanh z + 4 tanh² z. With g = tanh z and g′ = 1 − tanh² z the middle term has the mean 4 (1 − m), where m = M[tanh² z]. Together 1 + 4 − 4m + 4m = 5.

(d) 1 + 2u (1 − m) + u² m = 1 + 2u + (u² − 2u) m. The m drops out for u = 0 and for u = 2.

**Check.** Let the program of lesson 10.5 print the mean of the squares of its 200,000 numbers. It comes out near 5. (m is 0.394, so with u = 1 it would be 3 − 0.394 = 2.606.)

**Answer:** (b) 1, 3, 15. (c) 5. (d) u = 0 and u = 2.

</details>

**13.** *What the straight line leaves out.* [Lesson 9.9](/math/differential-calculus/linear-approximation-and-error-propagation/) replaced a function near a by its tangent. Parts give the error exactly.

- (a) Start with $$f(b) = f(a) + \displaystyle\int_a^b f'(x) \cdot 1\,dx$$ and use for the factor 1 the antiderivative −(b − x). Show that $$f(b) = f(a) + f'(a)(b - a) + \displaystyle\int_a^b (b - x)\,f''(x)\,dx$$.
- (b) Go one round further. What does the next term look like?
- (c) Use (a) for f = ln, a = 1, b = 1.2. Between which bounds does the integral lie, and so ln 1.2?
- (d) What happens in (a) if you take x as the antiderivative of 1, and why is −(b − x) the good choice?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The bracket is $$\Bigl[-(b - x)\,f'(x)\Bigr]_a^b = 0 + (b - a)\,f'(a)$$, and $$+\displaystyle\int (b - x)\,f''\,dx$$ remains.

(b) The antiderivative of b − x is −½(b − x)². The bracket gives ½(b − a)² f″(a), and what remains is $$\displaystyle\int_a^b \tfrac12 (b - x)^2 f'''(x)\,dx$$. The next round has 1/6 and (b − a)³.

(c) f″ = −1/x² lies between −1 and −1/1.44 on this stretch. $$\displaystyle\int_1^{1.2}(1.2 - x)\,dx = 0.02$$. So the integral lies between −0.02 and −0.0139, and ln 1.2 between 0.1800 and 0.1861. (It is 0.1823.)

(d) Then the bracket is b f′(b) − a f′(a). That is right too, but it contains f′(b), and at b you do not know anything yet. The good constant puts everything at a, where you know the function.

**Check.** Take f = x², a = 1, b = 3: 1 + 2 · 2 + ∫ (3 − x) · 2 dx from 1 to 3 = 1 + 4 + 4 = 9 ✓.

**Answer:** (b) ½ f″(a)(b − a)² and the remaining integral with ½(b − x)² f‴(x). (c) 0.1800 < ln 1.2 < 0.1861.

</details>

## In a paper

A. Hyvärinen, "Estimation of Non-Normalized Statistical Models by Score Matching", *Journal of Machine Learning Research* 6, 2005. Its problem: you have readings x₁, …, x_T, and you believe that their density has the shape q(x), with an unknown number in it, for instance $$q(x) = e^{-a x^4}$$. A density must have the area 1. So the true density is q/Z, where Z is the area under q. But for most shapes nobody can calculate Z, and without Z the usual methods are stuck.

**The idea.** Take the logarithm and differentiate. The logarithm of q/Z is ln q − ln Z, and ln Z is a constant. *It disappears.* The paper calls this derivative the **score function**, here ψ(x). For $$q = e^{-ax^4}$$ it is ψ = −4a x³, without any Z. The data have a score too, the derivative of ln p, where p is their true density. The number a should be chosen so that the two scores agree as well as possible, on average over the data:

$$J = \frac12\int p\,\left(\psi - \frac{p'}{p}\right)^2 dx$$

But p is unknown, and p′ even more so. What now? The paper:

> However, no such non-parametric estimation is needed. This is because we can use a simple trick of partial integration to compute the objective function very easily

And in the appendix, about any density p and any function f:

> The basic trick of partial integration needed the proof is simple: for any one-dimensional pdf p and any function f, we have [...] under some regularity assumptions that will be dealt with below.

(A pdf is a density.) What is left out here is the formula

$$\int p\,(\ln p)'\,f\,dx = \int p'\,f\,dx = -\int p\,f'\,dx$$

You know this step. A derivative is moved from a function that nobody can differentiate to one that has a formula. And you know the question that has to follow: *what about the bracket?* A footnote of the paper gives the condition: $$p\,\psi$$ "goes to zero" when x goes to infinity.

{% include figure.html name="ip-edge" caption="Two densities. Left: the density goes to 0 at both ends, and the bracket vanishes. Right: it begins at 0 with its full height. Infinity is not the only end." %}

**Work it.** (Read integrals over the whole line as integrals between two very distant ends.)

- (a) Multiply out the square in J. Which of the three terms does not contain the unknown number, and which one is the difficult one? Show that up to a constant J is the mean of $$\psi' + \tfrac12\psi^2$$ over the data. Where do you need the bracket?
- (b) Take the bell $$q = e^{-\lambda x^2/2}$$. Find the λ that makes J smallest. What does it say?
- (c) Take $$q = e^{-a x^4}$$. Show that $$a = \tfrac34 \cdot \tfrac{\text{mean of } x^2}{\text{mean of } x^6}$$. Calculate it for the five readings 1.2, −0.4, 0.5, −1.6 and 0.3.
- (d) Waiting times are never negative. Take $$q = e^{-\lambda x}$$ for x ≥ 0. What does the formula of (a) give for λ? Why is that nonsense, and where is the mistake?
- (e) Repair (d): keep the bracket. What do you have to know about the data now?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\tfrac12 p\,\psi^2 - p'\psi + \tfrac12\tfrac{(p')^2}{p}$$. The last term contains only the data and does not change with a. The first is half of the mean of ψ². The difficult one is in the middle, because of p′. By parts:

$$-\int p'\,\psi\,dx = -\Bigl[p\,\psi\Bigr] + \int p\,\psi'\,dx$$

If the bracket is 0 at both ends, the mean of ψ′ remains. A mean over p can be replaced by the mean over the readings, and p has disappeared.

(b) ψ = −λx, ψ′ = −λ. J is −λ + ½λ² · (mean of x²). The derivative −1 + λ · (mean of x²) is 0 for λ = 1/(mean of x²). That is the usual result. The bell reaches from the middle to its steepest place in 1/√λ, and the square of this width is the mean square of the readings. The usual way needs Z = √(2π/λ). This way does not.

(c) ψ = −4a x³ and ψ′ = −12a x². J is −12a m₂ + 8a² m₆, where m₂ and m₆ are the means of x² and x⁶. The derivative is −12 m₂ + 16a m₆, so a = 12 m₂/(16 m₆) = ¾ m₂/m₆ ✓.

The squares are 1.44, 0.16, 0.25, 2.56, 0.09, their mean is 0.9. The sixth powers are 2.986, 0.004, 0.016, 16.777, 0.001, their mean is 3.957. So a = 0.75 · 0.9/3.957 = 0.171.

(d) ψ = −λ, ψ′ = 0. J would be ½λ², and that is smallest for λ = 0: a density that never falls, whatever the data are. The data do not even occur in the formula. The mistake is the bracket. At infinity p ψ is 0, but at x = 0 the density of waiting times has its *greatest* height.

(e) −[p ψ] = −(0 − p(0) · (−λ)) = −λ p(0). So J = ½λ² − λ p(0), and the best value is λ = p(0). That is right: the density λ $$e^{-\lambda x}$$ has the height λ at 0. But now you must know the height of the density of the data at the edge, and that is much harder to get from readings than a mean.

**Check.** In (c) one reading, −1.6, decides nearly everything: 16.777 of the sum of 19.784. With five readings the result is worth little. The program below shows how it settles when there are more.

**Answer:** (b) λ = 1/(mean of x²). (c) 0.171. (d) λ = 0; the bracket at x = 0 was dropped. (e) λ = p(0), the height at the edge.

</details>

**Four things for a reader.** First, translate the vectors and the sums over i into one variable. The heart of a proof on two pages is then one line. Second, conditions stand in footnotes and in words like "some regularity assumptions". Read them as questions about the bracket. Here the paper is correct: a density that jumps at 0 is not differentiable, and the footnote demands that it is. But a reader who only takes the final formula along will use it for waiting times one day. Third, a formula in which the data do not occur cannot learn anything from the data. This check would have uncovered (d) without any theory. Fourth, follow an idea forward. The score of this paper is the quantity that many programs for generating images learn today. One of their roots is a derivative that somebody moved out of the way.

## In code

Optional. Nothing later depends on it.

Part (c) with more readings. The program draws numbers whose density is proportional to $$e^{-0.5x^4}$$ and estimates the 0.5 from them, without ever calculating an area. (To draw them, it picks an x evenly between −3 and 3 and keeps it with the probability $$e^{-0.5x^4}$$. So it keeps many where the curve is high and few where it is low.)

```python
import math
import random


def draw(count):
    """Numbers with a density proportional to exp(-0.5 x^4)."""
    found = []
    while len(found) < count:
        x = random.uniform(-3, 3)
        if random.random() < math.exp(-0.5 * x**4):
            found.append(x)
    return found


def mean(values):
    return sum(values) / len(values)


if __name__ == "__main__":
    random.seed(11)
    print("  numbers   estimate of a   (true: 0.5)")
    for count in (10, 100, 1000, 10_000, 100_000):
        xs = draw(count)
        a = 0.75 * mean([x**2 for x in xs]) / mean([x**6 for x in xs])
        print(f"{count:9,d}{a:12.3f}")
```

```text
  numbers   estimate of a   (true: 0.5)
       10       0.712
      100       0.435
    1,000       0.502
   10,000       0.501
  100,000       0.502
```

**Your turn.** Draw 100,000 waiting times with the rate 0.4. Print J for several rates, once without the bracket and once with −λ p(0). Get p(0) by counting: the share of the waiting times below 0.1, divided by 0.1.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.


random.seed(12)
waits = [random.expovariate(0.4) for _ in range(100_000)]
print("  rate   without the bracket   with the bracket")
narrow = 0.1
edge = sum(w < narrow for w in waits) / len(waits) / narrow
for rate in (0.0, 0.2, 0.3, 0.4, 0.5, 0.6):
    plain = rate**2 / 2
    print(f"{rate:6.1f}{plain:14.3f}{plain - rate * edge:20.3f}")
print(f"height of the density at 0, counted: {edge:.3f}")
```

```text
  rate   without the bracket   with the bracket
   0.0         0.000               0.000
   0.2         0.020              -0.059
   0.3         0.045              -0.073
   0.4         0.080              -0.077
   0.5         0.125              -0.071
   0.6         0.180              -0.056
height of the density at 0, counted: 0.393
```

Without the bracket the smallest value is at the rate 0, for every set of data. With it the smallest value lies at 0.4, where it should. The counted height is a little below 0.4, because the density already falls within the first tenth.

</details>
