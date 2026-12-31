---
title: "Sums and Integrals"
description: "The paper says: the wettest year since records began. Should you worry? In a climate that does not change, 136 years of measuring bring between five and six such years, and most of them come early. That number is a sum of 136 fractions, and nobody has a formula for it. But a sum is an area, and an area is something you can calculate. You learn to catch a long sum between two integrals, to push all the leftover gaps into one column, to say which endless sums have a value, and to notice when the trick fails. Then you price a hundred aircraft, find out how little memory a shuffled playlist needs, and repair a formula in a famous paper about the web."
level: Intermediate
time: 4 h
math: true
prereqs:
  - /math/integral-calculus/the-definite-integral/
  - /math/integral-calculus/numerical-integration/
  - /math/integral-calculus/improper-integrals/
next:
  - /math/integral-calculus/functions-defined-by-integrals/
---

## The problem

"The wettest year since records began", says the newspaper. The town has measured its rain since 1890, for 136 years. Is something wrong with the weather?

Perhaps. But first ask how often such a headline would appear if nothing had changed at all.

Suppose the rain of a year is pure chance, and every year has the same chances. The first year is a record without any effort. The second year beats the first in half of all cases. And the n-th year? One of the first n years is the wettest of them. Each of the n years can be it, and none has an advantage. So the chance that it is the *latest* one is $$\tfrac1n$$.

Now imagine a thousand such towns. In year n about 1,000/n of them have a record. Add up all the years and share the result out among the towns. In 136 years each town has, on average,

$$H_{136} = 1 + \frac12 + \frac13 + \dots + \frac{1}{136}$$

record years.

{% include figure.html name="si-records" caption="An invented town in which every year has the same chances. The marked years were records when they came. They crowd together at the beginning." %}

How much is that? Lesson 5.3 looked for a formula for this sum and found none. It said that for a large n the sum is close to ln n + 0.5772, and that Stage 10 would show why. Here we are.

The answer is 5.49. In a town where nothing changes, there are on average between five and six wettest years on record. (A single town can easily have three or eight.) About three of them come in the first ten years. In the last 36 years you expect 0.31, so less than a third of a record. *One* record in this time proves nothing. Four would be a reason to worry.

In lesson 10.1 you had an area that was hard to find, and you replaced it by a sum. Now you go the other way. The sum is hard, and the area is easy.

## Building the idea

### Step 1: A sum is an area

Draw the number 1/3 as a bar: 1 wide and 1/3 high. Its area is 1/3. Put the bars for 1, 1/2, 1/3, … side by side. The area of the whole staircase is the sum. This is not an approximation. It is exactly the same number.

Now draw the curve y = 1/x through it. It meets every bar at one corner. The area under the curve is not the sum. But it is close, and you know it: the area from 1 to n is ln n.

So the whole lesson is about one question: *how large is the difference between the staircase and the curve?*

### Step 2: Catch the sum between two areas

You may place the bars in two ways. Take the bar for the number k.

- Let it stand to the *right* of k, from k to k + 1. The curve falls, so within the bar it is lower than the top. The staircase covers the curve.
- Let it stand to the *left* of k, from k − 1 to k. Now the curve is above the bar.

{% include figure.html name="si-bracket" caption="The same bars in two places. On the left every bar begins at its number, and the staircase lies above the curve. On the right every bar ends at its number, and the staircase lies below." %}

In the first picture the sum is at least the area from 1 to n + 1. In the second, take the first bar away, because the curve shoots up near 0. All the others lie under the curve from 1 to n. So for every falling function

$$\begin{aligned} \int_1^{n+1} f\,dx &\le \sum_{k=1}^{n} f(k) \\[4pt] &\le f(1) + \int_1^{n} f\,dx \end{aligned}$$

For the rain: ln 137 = 4.92 and 1 + ln 136 = 5.91. The number of records lies between them. For a rising function the two signs turn round.

Look at the distance between the two bounds. If f falls and stays positive, it is less than f(1), and it does *not* grow with n. (If f rises, the distance is about as large as the *last* bar, and that can be a lot.) Add a billion terms, and the bounds are still not further apart than the height of the first bar.

And you can do better at once. Where does the distance come from? From the first bars, because there the curve is steep. So add the steep part by hand and leave only the flat part to the area. The first nine terms give 2.829. The terms from 10 to 136 lie between ln(137/10) = 2.617 and 1/10 + ln(136/10) = 2.710. Together: between 5.446 and 5.539.

*The steep part by hand, the flat part by area.* This is the best advice in this lesson.

### Step 3: All the gaps fit into one column

Go back to the first placing. Above the curve, in every bar, a small piece is left over. It looks almost like a triangle. Push all these pieces to the left until they stand above one another in the first column.

{% include figure.html name="si-gaps" caption="The pieces between the bars and the curve, pushed together into one column. They do not overlap, and all of them together fill a little more than half of it." %}

The piece of bar k reaches from the height 1/(k + 1) up to 1/k. The next piece begins just where this one ends. So they never overlap, and all of them, however many, fit into a box that is 1 wide and 1 high. The pieces have a total area, and it is less than 1.

How large is it? If they were triangles, they would fill exactly half of the box. But the curve hangs down a little, so the pieces are a bit fatter than triangles. Their total area is

$$\gamma = 0.577216\ldots$$

It is called **Euler's constant**. It is the number that lesson 8.5 found at the end of a table:

| n | $$H_n - \ln n$$ |
| --- | --- |
| 1 | 1.0000 |
| 10 | 0.6264 |
| 100 | 0.5822 |
| 1,000 | 0.5777 |

So $$H_n \approx \ln n + 0.5772$$, and 0.5772 is no accident of the numbers. It is an area that you can point at. (To this day nobody knows whether it is a fraction.)

The picture works for every function that falls and stays positive, not just for 1/x. *A sum and its integral grow together. In the long run they differ by a constant, and the constant is made at the beginning.*

### Step 4: Half a bar at the end

The table comes down slowly. At n = 10 the difference is 0.6264, which is too much by 0.0492. At n = 100 it is too much by 0.0050. That is about half of 1/n, both times. Why half?

Stop at bar n. Two things do not fit yet. The last bar still stands there with its full area 1/n, because the curve was only counted *up to* n. And the pieces that come after n are part of 0.5772, but not of your sum. Stack them: they fill a column from the height 1/n down to 0. They are nearly triangles, so they fill half of it, 1/(2n). One whole minus one half:

$$H_n \approx \ln n + 0.5772 + \frac{1}{2n}$$

For the rain: 4.9127 + 0.5772 + 0.0037 = 5.4936. The true value is 5.4935.

### Step 5: Put the bars in the middle

There is a way without any constant. Place each bar so that its number is in the *middle*: from k − ½ to k + ½.

{% include figure.html name="si-centred" caption="Now every number stands in the middle of its bar. On one side the bar rises above the curve, on the other side the curve rises above the bar. The two pieces have almost the same size." %}

The curve now cuts through the top of each bar. It is too low on one side and too high on the other, and the two errors cancel almost completely. This is the midpoint rule of lesson 10.9, read backwards. The bars for m, m + 1, …, n cover the stretch from m − ½ to n + ½. So for any function that changes slowly

$$\sum_{k=m}^{n} f(k) \;\approx\; \int_{m - 1/2}^{\,n + 1/2} f\,dx$$

The records from year 101 to year 136: ln(136.5/100.5) = 0.306. The exact sum agrees with this in all three digits.

And √1 + √2 + … + √100? The rule gives ⅔($$100.5^{1.5}$$ − $$0.5^{1.5}$$) = 671.44. The sum is 671.46.

Remember the two halves. They are not decoration. They are what makes the number of bars right: from m − ½ to n + ½ the length is n − m + 1, and this is exactly how many terms there are.

{% include viz.html type="function-plot" family="fence" caption="Choose a function and where the bars stand. Compare the sum with the area. Then push the gaps together." %}

### Step 6: Products become sums

How many digits has 100! = 1 · 2 · 3 · … · 100? A product is hard to add up. Its logarithm is not:

$$\ln(n!) = \ln 1 + \ln 2 + \dots + \ln n$$

And ln x has an area: x ln x − x (lesson 10.4). From 1 to n that is n ln n − n + 1.

{% include figure.html name="si-log" caption="The logarithms of the numbers from 1 to 12 as bars, and the curve ln x. The area of the bars is ln(12!)." %}

Now the end. As in Step 4, *half of the last bar* is still missing, so add ½ ln n. (It does not matter that this curve rises. The section "The end" below shows why.) And there is a constant from the beginning:

$$\ln(n!) \approx n\ln n - n + \tfrac12\ln n + C$$

One value is enough to find C. Take 10! = 3,628,800. Its logarithm is 15.1044. The three other parts add up to 14.1771. So C is about 0.927. With larger n it settles at 0.919.

For n = 100: 460.517 − 100 + 2.303 + 0.919 = 363.739. Divide by ln 10 = 2.3026 and you have 157.97. So 100! has 158 digits.

You have met the result before. It is Stirling's formula from lesson 8.6, and $$e^{0.919}$$ = 2.507 is √(2π). How a circle gets into this is a story for Stage 11. But the whole *shape* of the formula, with nⁿ, with $$e^{-n}$$ and with the root of n, comes from one area and half a bar.

### Step 7: Sums that never end

What is 1 + ¼ + 1/9 + 1/16 + …, with all squares? Does it have a value at all?

The picture of Step 2 decides it. If the area under the curve from 1 to infinity is finite, the bars below the curve have no room to grow beyond it. If the area is infinite, the bars above the curve must be infinite too. So for a positive, falling function:

*The endless sum has a value exactly when the endless integral has one.*

This is the **integral test**. All your work in lesson 10.10 now pays off a second time. The sum of $$1/k^p$$ is finite for p > 1 and infinite for p ≤ 1. The sum of 1/k is on the border, and it has no end.

The value is a different matter. The area under 1/x² from 1 to infinity is 1. The sum is not 1. To find it, take the first ten terms by hand: 1.54977. The rest are bars in the middle, from 10.5 on:

$$\sum_{k=11}^{\infty} \frac{1}{k^2} \approx \int_{10.5}^{\infty} \frac{dx}{x^2} = \frac{1}{10.5} = 0.09524$$

{% include figure.html name="si-tail" caption="The first bars are added by hand. Everything to the right of the dashed line is one area." %}

Together 1.64501. The true value is 1.64493. Ten additions and one division give four correct digits. If you had simply gone on adding, you would have needed more than ten thousand terms for that.

### Step 8: When the trick fails

The trick rests on one thing: *from one whole number to the next, not much happens.* There are three ways to break this.

**The function runs.** Add the powers of two from 1 to $$2^{12}$$ = 4,096. The sum is 8,191. The two bounds are 5,908 and 11,817, which is useless. Even the bars in the middle miss by 2 per cent, and this share does not get smaller, however far you go. A function that doubles at each step is never flat. (It does not need the trick. It has a formula, lesson 5.2.)

**The function waves.** Let f(x) = cos(2πx). At every whole number it is 1. So the sum of the first n values is n. The integral over each full wave is 0.

{% include figure.html name="si-wave" caption="At the whole numbers this curve is always 1. The sum sees only these points. The integral sees everything in between." %}

The sum looks at the curve only at the whole numbers. Whatever happens in between, it does not see. This is no invention for a textbook. Whoever measures the temperature once a day, always at noon, and adds up the values, will never notice that there are nights.

**The function has a bad start.** Near 0 the curve 1/x has no finite area. An integral from 0.5 instead of 1 gives ln(136.5/0.5) = 5.61 for the rain, and not 5.49. The first bar alone makes this mistake.

The test is quick, and it has two parts. First look *between* the whole numbers: does the function go up and down there? Then no area helps. The wave fails here, although its neighbouring terms are equal. After that divide a term by its neighbour. If the result is close to 1, use the area. If it is not, add by hand until it is. If it stays the same for ever, as with the powers of two, look for a formula.

## Where the formula comes from

**The two bounds.** Let f fall. On the stretch from k to k + 1 it lies between f(k + 1) and f(k). A stretch of length 1 has an area between these two numbers:

$$f(k+1) \;\le\; \int_k^{k+1} f\,dx \;\le\; f(k)$$

Add the right half for k = 1 to n. The integrals join to one integral from 1 to n + 1, and it is at most the sum. Add the left half for k = 1 to n − 1, and f(2) + … + f(n) is at most the integral from 1 to n. Now f(1) is still missing. Add it on both sides. These are the two bounds of Step 2.

**The constant exists.** The left-over piece of bar k is

$$g_k = f(k) - \int_k^{k+1} f\,dx$$

By the line above it lies between 0 and f(k) − f(k + 1). Add up these upper limits, and everything collapses to f(1) − f(n + 1), which is less than f(1) if f is positive. So the sum of the pieces only grows and has a ceiling. By the theorem of lesson 8.5 it has a limit. This needs only that f is positive and falling. The sum itself may run to infinity.

The logarithm of Step 6 rises, so its bars need another cut. Take the thin pieces between the curve and its *chords*, from k to k + 1. The curve ln x lies above the chord and below its tangent at k. The slope of the chord is at least f′(k + 1). So the piece is at most ½(f′(k) − f′(k + 1)). These limits collapse in the same way, and all pieces together stay below ½. So the constant C exists too.

**The end.** Use the trapezoid rule of lesson 10.9 with strips of width 1. It counts the first and the last value half and all others whole. So the full sum is the trapezoid sum plus half of the first and half of the last value. And lesson 10.9 also found what the trapezoid rule misses: about $$\tfrac{1}{12}$$ of the change of the slope. Together:

$$\begin{aligned} & \sum_{k=m}^{n} f(k) \approx \int_m^n f\,dx \\[4pt] &\quad + \frac{f(m) + f(n)}{2} + \frac{f'(n) - f'(m)}{12} \end{aligned}$$

Each part has its own task. The integral carries the growth. The halves put the number of bars right. The last part repairs the bend.

Try it on √1 + … + √100. The integral is ⅔ · 999 = 666. The halves are (1 + 10)/2 = 5.5. The slope goes from 0.5 down to 0.05, and −0.45/12 = −0.0375. Total: 671.4625. The exact sum is 671.4629.

Try it on 1/k. Everything that belongs to the start, m = 1, is a fixed number and goes into the constant. What belongs to the end is

$$H_n \approx \ln n + \gamma + \frac{1}{2n} - \frac{1}{12n^2}$$

Now you can find Euler's constant with a pencil. $$H_{10}$$ = 2.928968. Take away ln 10 = 2.302585 and 0.05, and add 1/1,200 = 0.000833. You get 0.577216, and all six digits are right.

**The bars in the middle** have the same kind of error. By lesson 10.9 the midpoint rule misses half as much as the trapezoid rule, and in the other direction. So nothing is lost if you use the simpler picture.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Draw three bars and a curve. Put each bar in the middle over its number, and read off where the first bar begins and where the last one ends. These are the limits: half a step before the first number, half a step after the last. Then test them with f = 1. The integral must give you the number of terms.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The price of a hundred aircraft

A small factory builds its first aircraft of a new type in 40,000 hours of work. The second one goes faster, because the people have learnt something. T. P. Wright looked at such numbers in American aircraft factories and published a rule of this kind in 1936. We use the form that became common in the years after: *aircraft number 2k needs the same share of the hours of aircraft number k, for every k.* A share of 80 per cent is typical. A customer wants 100 aircraft. How many hours will they take?

**Asked.** The sum of the hours for the aircraft number 1 to 100.

**Plan.** A fixed factor at every doubling is a power law (lesson 4.6): aircraft k needs $$40{,}000 \cdot k^{-b}$$ hours, with $$2^{-b}$$ = 0.8. So b = −log₂ 0.8 = 0.322. The function is steep at k = 1 and flat later. So I take the first aircraft by hand and put all the others into one area, from 1.5 to 100.5.

**Work.** An antiderivative of $$x^{-0.322}$$ is $$x^{0.678}/0.678$$. With the calculator, $$100.5^{0.678}$$ = 22.776 and $$1.5^{0.678}$$ = 1.316. So

$$\begin{aligned} & \sum_{k=1}^{100} k^{-0.322} \\[4pt] &\quad \approx 1 + \frac{22.776 - 1.316}{0.678} \\[4pt] &\quad = 1 + 31.65 = 32.65 \end{aligned}$$

That makes 40,000 · 32.65 = 1,306,000 hours.

**Close.** First the safety net of Step 2. The lower bound is $$(101^{0.678} - 1)/0.678$$ = 32.23, the upper bound is $$1 + (100^{0.678} - 1)/0.678$$ = 33.00. Our number lies between them ✓. (The exact sum is 32.64.)

Now what the number is good for. On average an aircraft costs 13,060 hours. The hundredth costs only $$40{,}000 \cdot 100^{-0.322}$$ = 9,080. The customer knows the rule too, and says: "You will soon be at 9,080, so I pay for 9,080 each." That would leave the factory with 398,000 hours that nobody pays for. The cheap aircraft exist only because the expensive ones were built before. (Wright himself did not mean the hours of the last aircraft. In his rule they are the *mean* of all aircraft built so far. With that rule 9,080 is the mean of the hundred, and the customer is right. So before you use such a rule, ask what the falling number is: the last one, or the mean up to it?)

But then the customer orders another hundred. These are the numbers 101 to 200:

$$\begin{aligned} & \int_{100.5}^{200.5} x^{-0.322}\,dx \\[4pt] &\quad = \frac{36.378 - 22.776}{0.678} = 20.06 \end{aligned}$$

This time 802,000 hours, or 8,020 for each. A second order costs less than two thirds of the first. Whoever knows this can offer a price for the second order that looks impossible to a competitor who starts from zero.

### Example 2: Your move. How small can a playlist be?

A music player shuffles 1,000 songs once and saves the order, so that it can go on tomorrow at the same place. How much memory does it need for that, at the very least?

There are 1,000! orders. To tell them apart, every order needs its own pattern of zeros and ones. With B bits there are $$2^B$$ patterns. So B must be at least log₂(1,000!).

- (a) Catch ln(1,000!) between two integrals.
- (b) Now find it to one decimal place. Use Step 6, and turn it into bits. How many bytes is that? (One byte is 8 bits.)
- (c) The programmer simply writes down 1,000 numbers of 10 bits each. How many bits per song are wasted? Show that for every large n this is about the same number.
- (d) A program that sorts 1,000 names may only ask "does this name come before that one?" Each answer is worth one bit. What do you know about the number of questions?

<details class="check" markdown="1">
<summary>Part (a): the two bounds</summary>

The logarithm rises, so the signs of Step 2 turn round. The first term is ln 1 = 0.

$$\begin{aligned} \int_1^{1000} \ln x\,dx &\le \ln(1{,}000!) \\[4pt] &\le \int_1^{1001} \ln x\,dx \end{aligned}$$

With x ln x − x: the left side is 6,907.755 − 999 = 5,908.755. The right side is 1,001 · ln 1,001 − 1,000 = 5,915.664. The distance is 6.9, one bar at the end.

</details>

<details class="check" markdown="1">
<summary>Part (b): bits and bytes</summary>

$$\begin{aligned} & n\ln n - n + \tfrac12\ln n + 0.919 \\[4pt] &\quad = 6{,}907.755 - 1{,}000 + 3.454 + 0.919 \\[4pt] &\quad = 5{,}912.128 \end{aligned}$$

It lies almost in the middle between the two bounds ✓. Divide by ln 2 = 0.693147: 8,529.4 bits. So 8,530 bits are needed, or 1,067 bytes. A single line of a web page is often longer. (A player that saves only the 64 bits from which its random numbers start needs 8 bytes. But then it can only ever play $$2^{64}$$ of the 1,000! orders.)

</details>

<details class="check" markdown="1">
<summary>Part (c): the waste</summary>

10,000 bits against 8,530: 1.47 bits per song are wasted.

In general the list needs log₂ n bits per song. The best possible is (n ln n − n + …)/(n ln 2) = log₂ n − 1/ln 2 + … bits per song. The difference is 1/ln 2 = 1.44 bits, for every large n. It is the "− n" in the formula. (That 1.47 is a little more has a reason: 10 bits can count up to 1,024, and only 1,000 are needed. With 1,025 songs each number would need 11 whole bits, and the waste would jump to 2.4.)

Where does the waste come from? The list could also write down an order in which a song appears twice. The bits for these forbidden lists are paid for and never used. And the last song needs no bits at all, because only one is left.

</details>

<details class="check" markdown="1">
<summary>Part (d): sorting</summary>

Before the program begins, each of the 1,000! orders is possible. At the end it must know the right one. If it asks B questions, it can see at most $$2^B$$ different series of answers. So $$2^B \ge 1{,}000!$$, and B ≥ 8,530, at least for some of the lists.

No clever idea will ever go below this, as long as a program may only compare. For n names the bound is about n log₂ n − 1.44n. The best known methods need n log₂ n or a little less. So there is almost nothing left to win. This is one of the few places where someone can prove that a problem is solved for good.

</details>

### Example 3: Off the usual path. The year that disappeared

A quarry supplies a road project for 10 years. In the first year it delivers 40,000 tonnes, and each year 5 per cent more than in the year before. The engineer calculates the total for the tender:

$$\begin{aligned} & \int_1^{10} 40{,}000 \cdot 1.05^{\,x-1}\,dx \\[4pt] &\quad = 40{,}000 \cdot \frac{1.05^9 - 1}{\ln 1.05} \\[4pt] &\quad = 452{,}000 \text{ tonnes} \end{aligned}$$

Is that right?

**The wrong turn.** The integral is calculated without a mistake. The function is right, it changes slowly, and the years go from 1 to 10. But add up: ten years with at least 40,000 tonnes make at least 400,000. And in the last year the quarry delivers 62,000, so the mean should be near 50,000 and the total near 500,000. The result is too small by a whole year.

{% include figure.html name="si-fence" caption="Ten years are ten bars. From 1 to 10 there are only nine steps. Half of the first bar and half of the last one are missing." %}

It is the old story of the fence. A fence of 10 posts has only 9 gaps. The *terms* are the posts. The integral from 1 to 10 measures the way from the first post to the last.

**The repair.** Give every post its half metre on both sides:

$$\begin{aligned} & \int_{0.5}^{10.5} 40{,}000 \cdot 1.05^{\,x-1}\,dx \\[4pt] &\quad = 40{,}000 \cdot \frac{1.05^{9.5} - 1.05^{-0.5}}{\ln 1.05} \\[4pt] &\quad = 503{,}200 \text{ tonnes} \end{aligned}$$

The growth has a constant factor, so there is a formula for the sum itself (lesson 5.2): 40,000 · $$(1.05^{10} - 1)/0.05$$ = 503,100 tonnes. The bars in the middle miss by 50 tonnes in half a million. The first attempt missed by 51,000.

**How to notice.** Before you use an integral for a sum, *put the number 1 in the place of the function*. Here the integral of 1 from 1 to 10 is 9. But there are 10 years. So the limits are wrong, and no function in the world can repair that. This test takes three seconds, and it finds a mistake that careful people make too.

There is a second lesson in this example. The engineer did not need the integral at all. For a geometric sum there is an exact formula, and for the sums of k, k² and k³ as well (lesson 5.3). The integral is for the sums that have none.

## What people get wrong

**"The sum goes from 1 to n, so the integral does too."** It loses half of the first and half of the last bar. For the rain that gives ln 136 = 4.91 in place of 5.49, for the quarry 452,000 tonnes in place of 503,000. Both times a tenth is missing.

**"The endless sum of 1/k² is the integral, 1."** The integral test says that both are finite. It does not say that they are equal. The sum is 1.645.

**"The terms go to zero, so the sum is finite."** The terms 1/k go to zero, and their sum passes every bound. What counts is how fast they go.

**"I added a million terms and the sum no longer changes."** The harmonic sum after a million terms is 14.39, and the next term changes the sixth decimal place. It looks finished. It is not. Ask for the area of the tail instead.

**"The integral test works for every function."** It needs a positive function that falls, at least from some place on. The wave in Step 8 has the sum n and the integral 0.

**"The constant can be calculated from the integral."** The integral knows the growth. The constant is made by the first few bars, and only these bars know it. That is why everybody who needs it adds the first terms by hand.

**"0.5772 belongs to every sum."** It belongs to 1/k. Every other function has its own constant: ln k has 0.919, and for $$1/\sqrt{k}$$ you will find one yourself in Problem 10.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Estimate each sum with the bars in the middle.

- (a) 1/10 + 1/11 + … + 1/50
- (b) 1³ + 2³ + … + 20³. Compare it with the exact value from lesson 5.3.
- (c) 1/20² + 1/21² + 1/22² + …, without an end
- (d) For (a), give two bounds as well.
- (e) Are your three estimates too large or too small? You can say it without knowing the true values.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) From 9.5 to 50.5: ln(50.5/9.5) = ln 5.3158 = 1.6707.

(b) From 0.5 to 20.5: (20.5⁴ − 0.5⁴)/4 = 44,152.5. The exact sum is the square of 1 + 2 + … + 20 = 210, so 44,100. The error is about one in a thousand.

(c) From 19.5 to infinity: 1/19.5 = 0.05128.

(d) 1/x falls. The bars to the right of their numbers cover the stretch from 10 to 51: at least ln 5.1 = 1.629. For the upper bound, take the first bar out and put the others to the left of their numbers: at most 0.1 + ln 5 = 1.709.

(e) All three functions are bent upwards. In the middle of a bar such a curve lies *below* its own mean. So the bar is lower than the mean height of the curve, and the sum is smaller than the integral. All three estimates are a little too large.

**Check.** 44,152.5 is larger than 44,100 ✓. The exact values of (a) and (c) are 1.6702 and 0.05127, both a little smaller ✓. For √k, which is bent downwards, Step 5 gave 671.44, and the sum was 671.46: here the estimate was too small ✓.

**Answer:** (a) 1.671. (b) 44,152.5 against 44,100. (c) 0.0513. (d) 1.629 and 1.709. (e) Too large.

</details>

**2.** Which of these endless sums are finite? For the finite ones, how much is still missing after the term with k = 100?

- (a) the sum of $$1/k^{1.5}$$
- (b) the sum of $$1/\sqrt{k}$$
- (c) the sum of $$k\,e^{-k^2}$$
- (d) the sum of 1/(k ln k), from k = 2
- (e) the sum of $$1/(k\,(\ln k)^2)$$, from k = 2
- (f) the sum of k/(k² + 1)

<details class="check" markdown="1">
<summary>Solution</summary>

All the functions are positive, and all of them fall from k = 1 or 2 on. So the integral decides.

(a) Finite, because 1.5 > 1. The tail from 100.5 on is 2/√100.5 = 0.200.

(b) Infinite. The area up to n is about 2√n.

(c) Finite. The antiderivative is $$-\tfrac12 e^{-x^2}$$. The tail is less than the area from 100 on, $$\tfrac12 e^{-10000}$$, so nothing. (This function runs, as in Step 8, so take the safe bound and not the half step.)

(d) With u = ln x the integral of 1/(x ln x) becomes the integral of 1/u, that is ln(ln x). It grows without end, although very slowly. Infinite.

(e) With the same u: the integral of 1/u², that is −1/ln x. Finite. The tail from 100.5 on is 1/ln 100.5 = 0.217.

(f) ½ ln(x² + 1) has no end. Infinite. For large k the terms are almost 1/k.

**Check.** Compare (a) and (e). Both are finite. But in (e) even the tail after a *million* terms is still 1/ln(10⁶) = 0.07. This sum has a value, and nobody will ever find it by adding only.

**Answer:** (a) finite, 0.200. (b) infinite. (c) finite, practically 0. (d) infinite. (e) finite, 0.217. (f) infinite.

</details>

**3.** Use the formula for the harmonic numbers.

- (a) Find $$H_{50}$$ to four decimal places.
- (b) How many terms does the harmonic sum need to pass 20?
- (c) What is 1/101 + 1/102 + … + 1/200? What does 1/(n + 1) + … + 1/(2n) come to for a very large n?
- (d) What is 1 + 1/3 + 1/5 + … + 1/199?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) ln 50 + 0.57722 + 1/100 = 3.91202 + 0.57722 + 0.01 = 4.49924. The next correction is −1/(12 · 2,500) = −0.00003, so 4.4992.

(b) ln n + 0.57722 = 20 gives n = $$e^{19.42278}$$ = 272.4 million.

(c) ln(200.5/100.5) = 0.6907. For a large n the area from n + ½ to 2n + ½ is ln((2n + ½)/(n + ½)), and that goes to ln 2 = 0.6931. The constant 0.5772 has cancelled, because both sums have the same beginning.

(d) Take *all* fractions up to 1/200 and remove those with even numbers. The even ones are ½(1 + ½ + … + 1/100).

$$\begin{aligned} & H_{200} - \tfrac12 H_{100} \\[4pt] &\quad = 5.87803 - 2.59369 = 3.28434 \end{aligned}$$

**Check.** (d) in a second way: the terms 1/(2k − 1) for k = 1 to 100. The first is 1. The others are the area of 1/(2x − 1) from 1.5 to 100.5, which is ½ ln(200/2) = 2.303. Together 3.30, close to 3.284 ✓.

**Answer:** (a) 4.4992. (b) About 272 million. (c) 0.6907, and ln 2. (d) 3.2843.

</details>

**4.** The sum of all 1/k³ has no known simple formula.

- (a) Add the first five terms by hand and the rest as an area.
- (b) Give two bounds for the true value, with the same five terms.
- (c) The true value is 1.202057. How many terms would you have to add, without any area, to be as close as in (a)?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 1 + 0.125 + 0.037037 + 0.015625 + 0.008 = 1.185662. The tail from 5.5 on is 1/(2 · 5.5²) = 0.016529. Together 1.202191.

(b) The tail lies between the area from 6 on and the area from 5 on: between 1/72 = 0.01389 and 1/50 = 0.02. So the value lies between 1.19955 and 1.20566.

(c) The error in (a) is 0.000134. If you stop after n terms, then about 1/(2n²) is missing. That is 0.000134 for n = 61. So the one area is worth 56 additions.

**Check.** The estimate in (a) must be too large, because 1/x³ is bent upwards (Problem 1) ✓.

**Answer:** (a) 1.2022. (b) 1.1995 and 1.2057. (c) About 61.

</details>

**5.** Four calculations from an exam. Each has a wrong result. Find the mistake and repair it.

- (a) "1/1² + 1/2² + … + 1/100² ≈ ∫ dx/x² from 1 to 100 = 0.99."
- (b) "I let the computer add $$1/k^{1.01}$$. After a million terms the sum is 13.4816, and the next term is smaller than 0.000001. So the endless sum is about 13.5."
- (c) "1 + 3 + 9 + … + 3¹⁰ is about the integral of 3ˣ from −0.5 to 10.5, that is 93,095. The rule with the half steps is always good."
- (d) "The integral of sin²(πx) from 1 to infinity is infinite. So the sum of sin²(πk) is infinite."

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The first term alone is 1, so the result cannot be 0.99. Half of the first bar is missing, and that is exactly where the curve is steepest. Repair: ten terms by hand, 1.54977, then the area from 10.5 to 100.5: 0.09524 − 0.00995. Together 1.63506. (Exact: 1.63498.)

(b) The size of the next term says nothing about the tail. The tail is

$$\int_{10^6}^{\infty} \frac{dx}{x^{1.01}} = 100 \cdot 10^{-0.06} = 87.1$$

The sum is about 100.6. The computer has not even seen a seventh of it. And no computer will ever get there by adding.

(c) From one term to the next the function triples. That is not "a small change". The exact sum is (3¹¹ − 1)/2 = 88,573. The rule gives 5 per cent too much, for every upper limit. Use the formula for geometric sums.

(d) All terms are zero, because sin(πk) = 0 for every whole k. So the sum is 0. The integral test needs a *falling* function.

**Check.** In all four cases a look at one single number would have helped: at the first term (a), at the tail (b), at the ratio of two terms (c), at the first three terms (d).

**Answer:** (a) 1.635. (b) About 100.6. (c) 88,573. (d) 0.

</details>

### In the wild

**6.** *The road through the gorge.* A narrow road runs through a long gorge, and overtaking is impossible. In the morning 200 cars drive in, one behind the other. Each driver would like to drive at their own speed, and the order is pure chance. The road is so long that every fast car catches up with a slower one in front of it. So the cars come out in bunches.

- (a) When is car number k the head of a bunch? How likely is that?
- (b) How many bunches do you expect?
- (c) On another day there are 400 cars. How many bunches more?
- (d) Behind the slowest driver of all, everybody waits who started later. On average, how many cars are in this bunch, together with its head?
- (e) An officer counts 31 bunches among 200 cars. What do you conclude?

{% include figure.html name="si-gorge" caption="Twelve cars. The height shows the speed that each driver would like. Every car that is slower than all the cars in front of it leads a bunch. Here there are three." %}

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Car k leads a bunch exactly when nobody in front of it wants to drive more slowly. So it must be the slowest of the first k cars. Each of these k is equally likely to be the slowest. The chance is 1/k. It is the wettest year again, only with "slowest" in place of "wettest".

(b) $$H_{200}$$ ≈ ln 200 + 0.5772 + 0.0025 = 5.878. About six bunches.

(c) ln 2 = 0.69. Twice as many cars bring less than one more bunch. But the bunches are twice as long.

(d) The slowest driver is equally likely to be at every place from 1 to 200. In the mean that is 100.5, so on average 100.5 cars are in this bunch: from this place to the end of the line. Half of all cars sit behind *one* driver.

(e) 31 is far more than 6. So one of the assumptions is false. Perhaps the road is not long enough for the fast cars to catch up. Perhaps people do overtake, or the fast drivers started first. The formula does not say which. But it says that you should look.

**Check.** For two cars: one bunch if the slower car is in front, two if it is behind. The mean is 1.5 = $$H_2$$ ✓.

**Answer:** (a) If it is the slowest of the first k; 1/k. (b) 5.9. (c) 0.69. (d) 100.5. (e) The order or the road is not as assumed.

</details>

**7.** *Why salt holds together.* In a crystal of salt the charges + and − alternate at the same distance d = 0.282 nanometres. Look at a single long row. An ion in the middle attracts its two neighbours at the distance d. It repels the next two at 2d, attracts those at 3d, and so on. Measure the energy in units of the energy of one pair at the distance d. Then this ion is bound with

$$A = 2\left(1 - \frac12 + \frac13 - \frac14 + \dots\right)$$

- (a) Show that 1 − ½ + ⅓ − … − 1/(2n) is the same as $$H_{2n} - H_n$$.
- (b) Find A for an endless row.
- (c) A program counts only 10 neighbours on each side and finds 1.291. With 11 it finds 1.473. Why do these two differ so much, and what is a quick way to a good value?
- (d) One pair at the distance d has the energy 5.11 electron volts. How strongly is the ion bound?
- (e) What would the sum be if all charges were positive?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Write all terms with plus, then take the even ones away *twice*:

$$\begin{aligned} & H_{2n} - 2\left(\tfrac12 + \tfrac14 + \dots + \tfrac{1}{2n}\right) \\[4pt] &\quad = H_{2n} - H_n \end{aligned}$$

because the bracket is half of $$H_n$$.

(b) By Problem 3 (c) this goes to ln 2. So A = 2 ln 2 = 1.386.

(c) The last ion counted has no partner that cancels it. With 10 neighbours the row ends with a repelling one, with 11 it ends with an attracting one. The last term should count only *half*, just like the last bar in Step 4. That is the same as the mean of the two results: (1.291 + 1.473)/2 = 1.382. The error is now 0.004 and not 0.09.

(d) 1.386 · 5.11 = 7.08 electron volts.

(e) A would be $$2H_n$$ for n neighbours on each side, and that has no end. With a million neighbours it would be 28.8, and it would push instead of pull. So matter can only be stable if the charges cancel over short distances.

**Check.** (a) for n = 1: 1 − ½ = ½, and $$H_2 - H_1$$ = 1.5 − 1 = ½ ✓.

**Answer:** (b) 1.386. (c) The mean of both, 1.382. (d) 7.08 eV. (e) It grows without end.

</details>

**8.** *Points or a line?* A strip with many small LEDs lies in a groove under a frosted cover. From close up one sees single bright points. From further away one sees an even line of light. Where is the border? Take the distance between two LEDs as the unit. The cover lies at the height h above the strip. The light that a point of the cover gets from one LED is 1/(distance)². So a point straight above an LED gets the sum of 1/(h² + k²) over all whole numbers k, negative ones too. A point in the middle between two LEDs gets the sum of 1/(h² + (k + ½)²).

- (a) What would a continuous strip give that is just as strong?
- (b) Let h = 1. Find both sums. Add five LEDs on each side by hand, and the rest as an area.
- (c) Do the same for h = ½.
- (d) The eye sees stripes if the brightness changes by more than about two per cent. On the package it says "60 LEDs per metre". Is a groove of 10 millimetres deep enough? Is one of 17 millimetres?
- (e) Explain the result with Step 8.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) One LED per unit of length means that the sum becomes the integral:

$$\int_{-\infty}^{\infty} \frac{dx}{h^2 + x^2} = \frac{\pi}{h}$$

(b) *Above an LED:* 1 + 2(1/2 + 1/5 + 1/10 + 1/17 + 1/26) = 2.7946. The tail from 5.5 on, on both sides: 2(π/2 − arctan 5.5) = 0.3597. Together 3.154.

*Between two:* 2(0.8 + 0.3077 + 0.1379 + 0.0755 + 0.0471) = 2.7363. Here the last bar ends at 5: 2(π/2 − arctan 5) = 0.3948. Together 3.131.

They differ by 0.023, that is 0.7 per cent of π.

(c) *Above:* 4 + 2(0.8 + 0.2353 + 0.1081 + 0.0615 + 0.0396) = 6.489, and the tail 4(π/2 − arctan 11) = 0.363. Together 6.852. *Between:* 2(2 + 0.4 + 0.1538 + 0.08 + 0.0488) = 5.365, and the tail 4(π/2 − arctan 10) = 0.399. Together 5.764. The difference is 1.088, or 17 per cent of 2π.

{% include figure.html name="si-led" caption="The brightness on the cover along four LEDs, for two heights. At half a spacing one sees stripes. At one spacing the line is even." %}

(d) 60 LEDs per metre are 16.7 millimetres apart. A groove of 10 millimetres is h = 0.6. That is close to case (c), and one sees stripes. With 17 millimetres h is 1, and the stripes are gone. The rule for the workshop: *the cover must be as far from the strip as the LEDs are from each other.*

(e) The function 1/(h² + x²) is a hill about 2h wide. If h is large, it changes little from one whole number to the next, and it does not matter where the bars stand. If h is small, the hill fits between two LEDs, and the sum depends on where one looks.

**Check.** At h = 1 the values lie on both sides of π = 3.142 ✓, and at h = ½ on both sides of 2π = 6.283 ✓.

**Answer:** (a) π/h. (b) 3.154 and 3.131. (c) 6.852 and 5.764. (d) 10 mm no, 17 mm yes.

</details>

**9.** *A spiral of glass.* An artist makes a window of right triangles. The first has two short sides of 10 centimetres. The next stands on the long side of the first, and its outer side is again 10 centimetres. And so on. Take 10 centimetres as the unit.

{% include figure.html name="si-spiral" caption="The first triangles of the spiral. Every outer side has the length 1." %}

- (a) How long is the long side of triangle k, and how large is its angle at the centre?
- (b) How many triangles fit before the spiral overlaps itself?
- (c) How many triangles are needed for ten full turns? How large is the window?
- (d) How far are two turns apart, far out?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) By Pythagoras the long sides are √2, √3, √4, … Triangle k has the short sides √k and 1, and the long side √(k + 1). Its angle at the centre is arctan(1/√k).

(b) The sum of the angles must stay below 2π = 6.283. The first five by hand: 45° + 35.26° + 30° + 26.57° + 24.09° = 160.92°, that is 2.8087. For the others the angle is small. The slope of arctan u is 1/(1 + u²), and for a small u that is close to 1 − u². So arctan u is close to u − u³/3. With u = 1/√x:

$$\begin{aligned} & \int_{5.5}^{n + 1/2} \left(x^{-1/2} - \tfrac13 x^{-3/2}\right)dx \\[4pt] &\quad = \left[2\sqrt{x} + \frac{2}{3\sqrt{x}}\right]_{5.5}^{n + 1/2} \end{aligned}$$

At 5.5 the bracket is 4.9747. At 16.5 it is 8.2882, so 16 triangles have the angle 2.8087 + 8.2882 − 4.9747 = 6.122. At 17.5 it is 8.5260, so 17 triangles have 6.360. The full angle 6.283 lies in between. 16 triangles fit, and the seventeenth overlaps the first.

(c) For a large n only the 2√n and the constant matter: 2√n + 2.8087 − 4.9747 = 2√n − 2.17. Ten turns are 62.83, so √n = 32.50 and n = 1,056. The outermost long side is about 32.5 units, that is 3.25 metres. It is no longer a window, it is a wall.

(d) The radius is √n = (angle + 2.17)/2. One more turn adds 2π to the angle and π to the radius. The turns are π units apart, 31.4 centimetres, always the same.

**Check.** Exact additions by machine give 6.129 after 16 and 6.367 after 17 triangles, and ten turns with number 1,055 ✓.

**Answer:** (a) √(k + 1) and arctan(1/√k). (b) 16. (c) About 1,056; radius 3.25 m. (d) 31.4 cm.

</details>

**10.** *One more round of leaflets.* A pizza service puts leaflets into the letter boxes of its district. The first round brings 300 new customers. The second brings fewer, because many know the service already. Round k brings $$300/\sqrt{k}$$. A new customer is worth 15 dollars, and one round costs 900 dollars.

- (a) After which round should it stop?
- (b) For a large n, the sum of $$1/\sqrt{k}$$ is close to $$2\sqrt n + K + \tfrac{1}{2\sqrt n}$$. Find K from the first four terms.
- (c) How many customers have come by then, and how much has the service earned?
- (d) The manager says: "The 25 rounds have brought 1,555 dollars each on average. That is far more than 900. So we go on until the average is down to 900." When is that, and what has the service earned then?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Round k brings $$4{,}500/\sqrt k$$ dollars. That is at least 900 as long as √k ≤ 5. So it should stop after round 25.

(b) The first four terms are 1 + 0.7071 + 0.5774 + 0.5 = 2.7845. And 2 · 2 + ¼ = 4.25. So K = −1.466. (With more terms it settles at −1.460.)

(c) 2 · 5 − 1.46 + 0.1 = 8.64. That is 2,592 customers and 38,880 dollars. The rounds cost 22,500. What remains is 16,380 dollars.

(d) The average is 900 when the *total* income is 900n, and that is what the rounds have cost. So the profit is zero at that moment. The manager wants to go on until all the profit has been given away again. With s = √n:

$$4{,}500\,(2s - 1.46) = 900\,s^2$$

This is s² − 10s + 7.3 = 0, with the large solution s = 9.21 and n = 85. From round 26 to round 85 every single round loses money.

**Check.** For (d) with n = 85: 4,500 · (2 · 9.220 − 1.46 + 0.05) = 76,600, and 900 · 85 = 76,500 ✓.

**Answer:** (a) 25. (b) −1.466. (c) 2,592 customers, 16,380 dollars. (d) After round 85, and then it has earned nothing.

</details>

### Stretch

**11.** *The snail on the rubber band.* A rubber band is 1 metre long. A snail starts at one end and crawls 10 centimetres in a minute. At the end of each minute a child pulls the band, so that it is 1 metre longer. The band stretches evenly and takes the snail with it.

- (a) What share of the band does the snail cover in minute k?
- (b) Does it ever reach the other end? When?
- (c) When is it half-way?
- (d) How long does a snail need that crawls 5 centimetres in a minute?
- (e) Now the child *doubles* the length at the end of each minute. What happens?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) In minute k the band is k metres long, and the snail covers 0.1 metres of it. The share is 0.1/k. The stretching does not change the share that is already behind the snail, because everything is stretched evenly. That is the key: count shares, not metres.

(b) It arrives when the shares add up to 1, so when $$0.1\,H_n = 1$$, that is $$H_n = 10$$. The harmonic sum passes every bound, so it does arrive. ln n + 0.5772 = 10 gives n = $$e^{9.4228}$$ = 12,367 minutes. That is 8.6 days. The band is then more than 12 kilometres long.

(c) $$H_n = 5$$: n = $$e^{4.4228}$$ = 83 minutes. The first half takes less than an hour and a half, the second more than eight days.

(d) $$H_n = 20$$, and by Problem 3 that is 272 million minutes, or 518 years. Half the speed does not mean twice the time. It means the time times $$e^{10}$$ = 22,026.

(e) Now the shares are 0.1, 0.05, 0.025, … Their sum is 0.2, however long the snail crawls. It never gets beyond a fifth of the band.

**Check.** The two children pull the band to infinity, both of them. The difference is only in the sum of the shares: 1/k has no end, and $$1/2^k$$ has one. It is the integral test, with a snail.

**Answer:** (a) 0.1/k. (b) Yes, after 12,367 minutes. (c) After 83 minutes. (d) 518 years. (e) It never passes 20 per cent.

</details>

**12.** *How many divisors has a number?* The number 12 has six divisors: 1, 2, 3, 4, 6, 12. The number 13 has two. What is the average over all numbers from 1 to n?

- (a) Count by *divisors* and not by numbers: how many numbers up to n are divisible by k? Show that the total number of divisors is about $$n H_n$$.
- (b) For n = 100 the exact total is the sum of ⌊100/k⌋ for k = 1 to 100, where ⌊ ⌋ means "leave out what follows the point". Find it with little work. (Divisors come in pairs, d and 100/d, one of them at most 10.)
- (c) Why is (a) too large? Use the pairs of (b) to find a better formula for large n.
- (d) A program marks all multiples of 1, of 2, of 3 and so on, up to n = 1,000,000. How many marks does it make? How does this number grow if n becomes ten times as large?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Every k-th number is divisible by k. That is about n/k numbers. Each of them contributes the one divisor k. The sum over k is n(1 + ½ + … + 1/n) = $$n H_n$$. So the average is about $$H_n$$. A table of ticks shows it: rows are the numbers, columns the divisors. You count the ticks by columns.

(b) Call a pair d · e ≤ 100. At least one of the two is at most 10. For d = 1 to 10 the number of possible e is ⌊100/d⌋: 100, 50, 33, 25, 20, 16, 14, 12, 11, 10. The sum is 291. The same for e. The pairs with both at most 10 have been counted twice, and there are 100 of them:

2 · 291 − 100 = 482

The average is 4.82.

(c) $$H_{100}$$ is 5.19. Leaving out the digits after the point costs up to 1 for each k, and there are 100 columns, most of them with k > 10, where n/k is small and the loss counts.

With the pairs, only columns up to √n are needed, and there the loss is small. So the total is about

$$\begin{aligned} & 2n\,H_{\sqrt n} - n \\[4pt] &\quad \approx 2n\left(\tfrac12\ln n + 0.5772\right) - n \\[4pt] &\quad = n\,(\ln n + 0.1544) \end{aligned}$$

For n = 100 the average is 4.76, close to 4.82.

(d) 10⁶ · (13.816 + 0.154) = 13.97 million marks. If n is ten times as large, the marks per number go up by ln 10 = 2.3, and the total is 11.6 times as large. It is n ln n, hardly more than n.

**Check.** For n = 1,000,000 a machine counts 13,970,034 marks ✓.

**Answer:** (b) 482. (c) About n(ln n + 0.154). (d) 13.97 million; 11.6 times as many.

</details>

**13.** *The same number twice.* Euler's constant can also be found with an area that seems to have nothing to do with bars.

- (a) Show that

$$\int_0^1 \frac{1 - (1 - x)^n}{x}\,dx = H_n$$

- (b) Substitute x = t/n, and cut the integral at t = 1. Show that $$H_n - \ln n$$ is

$$\int_0^1 \frac{1 - (1 - \frac tn)^n}{t}\,dt - \int_1^n \frac{(1 - \frac tn)^n}{t}\,dt$$

- (c) Let n go to infinity. Which formula for γ do you get? (You may exchange limit and integral here.)
- (d) Check it with numbers. Find the first integral with Simpson's rule and four strips. The second is 0.2194.
- (e) Let A be a large number. Show that the area under $$(1 - e^{-A/x})/x$$ from x = 1 to infinity is close to ln A + γ. (The paper below needs this.)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Let u = 1 − x. Then (1 − uⁿ)/(1 − u) = 1 + u + u² + … + $$u^{n-1}$$ (lesson 5.2). The integral of $$u^{k-1}$$ from 0 to 1 is 1/k. The sum is $$H_n$$.

(b) dx/x = dt/t, and t runs from 0 to n. From 1 to n, take the two parts of the fraction one by one. The first is the integral of 1/t, that is ln n. Take it to the other side.

(c) $$(1 - t/n)^n$$ goes to $$e^{-t}$$ (lesson 8.5). So

$$\gamma = \int_0^1 \frac{1 - e^{-t}}{t}\,dt - \int_1^{\infty} \frac{e^{-t}}{t}\,dt$$

(d) At t = 0 the function has a hole, and its limit is 1. At ¼, ½, ¾, 1 it is 0.8848, 0.7869, 0.7035, 0.6321. Simpson: (1 + 4 · 0.8848 + 2 · 0.7869 + 4 · 0.7035 + 0.6321)/12 = 0.7966. Then 0.7966 − 0.2194 = 0.5772 ✓.

(e) Let t = A/x. Then dx/x = −dt/t, and x from 1 to infinity becomes t from A down to 0:

$$\begin{aligned} & \int_0^A \frac{1 - e^{-t}}{t}\,dt \\[4pt] &\quad = \int_0^1 \frac{1 - e^{-t}}{t}\,dt + \ln A - \int_1^A \frac{e^{-t}}{t}\,dt \end{aligned}$$

For a large A the last integral is almost the one up to infinity. By (c) the result is ln A + γ.

**Check.** For A = 10 the piece that is missing in the last integral, from 10 to infinity, is smaller than $$e^{-10}/10$$ = 0.000005.

**Answer:** (c) The difference of the two areas. (d) 0.7966 − 0.2194 = 0.5772. (e) ln A + 0.5772.

</details>

## In a paper

**The paper.** Lee Breslau, Pei Cao, Li Fan, Graham Phillips and Scott Shenker, "Web Caching and Zipf-like Distributions: Evidence and Implications", IEEE INFOCOM, 1999.

**The question.** In 1998 a university has one slow line to the internet. A computer at the end of this line, the *cache*, keeps copies of pages. If somebody asks for a page that is in the cache, the line is not needed. The share of requests that the cache can answer is the *hit ratio* H. How does H grow if you buy a larger cache? The authors looked at six recordings with millions of requests, and then they calculated.

**The model.** Sort the pages by how popular they are. A request goes to page number i with the probability

$$P_N(i) = \frac{\Omega}{i^{\alpha}} \qquad \Omega = \left(\sum_{i=1}^{N} \frac{1}{i^{\alpha}}\right)^{-1}$$

The number Ω makes the sum of all probabilities 1. For α = 1 this is **Zipf's law**: page 2 is asked for half as often as page 1, page 3 a third as often. In the six recordings α lies between 0.64 and 0.83.

**The first sum.** The cache holds the C most popular pages. Then H(C) is the sum of the first C probabilities. The paper says:

> In the case α = 1, then asymptotically H(C) ∼ ln C, and for 0 < α < 1, then asymptotically H(C) ∼ C¹⁻ᵅ.

You can check both with this lesson. Take α = 1 and a million pages. $$H_{1{,}000{,}000}$$ = 14.393, so Ω = 0.0695. A cache for 1,000 pages answers $$H_{1000}$$ · Ω = 7.485 · 0.0695 = 52 per cent. With 10,000 pages it is 2.303 · 0.0695 = 16 points more. The next factor of ten brings 16 points again. That is the practical message: *each factor of ten in the size buys the same number of points.*

{% include figure.html name="si-cache" caption="The hit ratio for a million pages and α = 1. The points are the exact sums. The lower line is Ω ln C. From the second point on they lie above it by the same distance, and that distance is Euler's constant times Ω." %}

**What a constant does to a measured slope.** For α < 1 the sum has a constant too, and here it is negative. Let α = 0.75. Ten terms add up to 3.760. The bars in the middle give $$4 \cdot 10.5^{0.25}$$ = 7.200. So the constant is −3.44, and

$$\sum_{i=1}^{C} \frac{1}{i^{0.75}} \approx 4\,C^{0.25} - 3.44$$

It is true that $$C^{0.25}$$ wins in the end. But 3.44 is a lot against 4 · $$100^{0.25}$$ = 12.6. From C = 100 to C = 10,000 the pure power grows by the factor 3.16. The sum grows from 9.22 to 36.56, and that is a factor of 3.96. In a log-log plot this looks like the slope 0.299 and not 0.25.

Now see what the authors do. They draw H(C) for each recording in a log-log plot, fit a straight line, call its slope β, and calculate α = 1 − β. In our example that gives 0.70, although α is exactly 0.75. Their results stand beside those that they read directly from the popularity of the pages:

| recording | direct | from H(C) |
| --- | --- | --- |
| DEC | 0.77 | 0.75 |
| UPisa | 0.78 | 0.72 |
| FuNet | 0.83 | 0.78 |
| UCB | 0.69 | 0.66 |
| Questnet | 0.73 | 0.76 |
| NLANR | 0.64 | 0.69 |

> The agreement with the α values computed directly from the page request distribution (in Table I) is remarkably good.

It is good. But in the first four rows the second number is smaller, by 0.02 to 0.06, and this is the direction in which the constant pulls. The program below fits the same kind of line to *exact* sums, and gets 0.72 for α = 0.77. In the last two rows the difference goes the other way, so there something else is at work, which the model does not contain. The lesson for your own plots: a power law plus a constant looks like a straight line with a wrong slope.

**The second sum.** Now the cache is so large that it never throws anything away. After R requests, page i is in the cache unless all R requests missed it. So

$$H(R) = \sum_{i=1}^{N} P_N(i)\left(1 - (1 - P_N(i))^R\right)$$

The authors replace the bracket by a sharp edge. It is 1 for the popular pages, up to the number i = RΩ, and 0 for all others. What remains is a harmonic sum up to RΩ. For α = 1 they write H(R) ∼ Ω ln(RΩ).

Take N = 1,000,000 and R = 1,000. Then RΩ = 69.5, and Ω ln 69.5 = 0.295. The exact sum, added by a machine, is 0.375. That is a quarter more. In an earlier report of 1998 the same authors had noticed it. They wrote that this formula "underestimates H(R)", and that Ω ln R "is more accurate". But Ω ln R = 0.480 is just as far away on the other side.

You know what is missing. The sum up to RΩ is not ln(RΩ). It is ln(RΩ) + γ. And the edge is not sharp. The bracket is about $$1 - e^{-R\Omega/i}$$, so pages just beyond the edge have a chance as well. By Problem 13 (e), with A = RΩ, the soft edge adds *another* γ. So

$$\begin{aligned} H(R) &\approx \Omega\,\bigl(\ln(R\Omega) + 2\gamma\bigr) \\[4pt] &= 0.0695 \cdot (4.241 + 1.154) = 0.375 \end{aligned}$$

All three digits are right. The two constants that nobody wrote down were a fifth of the result.

**Work it.** In their last calculation the authors ask: a page was just requested. What is the probability d(k) that its next request comes exactly k requests later?

$$d(k) = \sum_{i=1}^{N} P_N(i)^2\,\bigl(1 - P_N(i)\bigr)^{k-1}$$

- (a) Explain the formula. Then find an approximation for α = 1. Replace the sum by the integral from 1 to N, and substitute u = 1 − Ω/i.
- (b) For k that is neither very small nor very large, the paper says d(k) ≈ 1/(k ln N). Where does that come from?
- (c) Test the approximation of (a) at k = 1. How far is it off? Why just there?
- (d) By the formula of the paper, the most popular k pages get the share $$(k/N)^{1-\alpha}$$ of all requests. How many per cent of the pages get 70 per cent of the requests, for α = 0.64 and for α = 0.83? In the recordings the authors find that it takes "25% to 40% of documents".

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The page is number i with the probability P. Then k − 1 requests for other pages must follow, each with the probability 1 − P, and then again one for page i. Multiply, and add over all i.

With P = Ω/x, and u = 1 − Ω/x, we have du = Ω/x² dx. So one factor Ω remains:

$$\begin{aligned} & \int_1^N \frac{\Omega^2}{x^2}\left(1 - \frac{\Omega}{x}\right)^{k-1} dx \\[4pt] &\quad = \Omega\int_{1-\Omega}^{1-\Omega/N} u^{k-1}\,du \\[4pt] &\quad = \frac{\Omega}{k}\left[\Bigl(1 - \frac{\Omega}{N}\Bigr)^k - (1 - \Omega)^k\right] \end{aligned}$$

With Ω ≈ 1/ln N this is exactly the formula in the paper. A footnote there describes the same substitution in two lines.

(b) If k is much larger than 1/Ω = ln N, then $$(1 - \Omega)^k$$ is almost 0. If k is much smaller than N/Ω = N ln N, the other power is almost 1. The bracket is 1, and Ω/k remains. For N = 1,000,000 and k = 1,000 that is 0.0000724 with Ω = 1/ln N, and 0.0000695 with the exact Ω. The exact sum gives 0.0000695. Again it is Euler's constant that makes the difference, this time inside Ω.

(c) At k = 1 the integral gives Ω²(1 − 1/N), so practically Ω². The sum is Ω²(1 + ¼ + 1/9 + …) = 1.645 Ω². The approximation is 39 per cent too small. For k = 1 the most popular pages do all the work, and these are the first bars. The integral from 1 on cuts half of the first bar away.

(d) k/N = $$0.7^{1/(1-\alpha)}$$. For α = 0.64 that is $$0.7^{2.78}$$ = 0.37, so 37 per cent. For α = 0.83 it is $$0.7^{5.88}$$ = 0.12. The first fits the measured range. The second does not: no recording needs less than 25 per cent. A part of this is again the constant, which the formula leaves out. Exact sums with α = 0.83 give 15 per cent for a million pages and 19 per cent for ten thousand. The rest is not explained by it. So for the pages far down in the list the power law promises too little. Those are pages that were asked for only once or twice, and there a smooth law ends.

</details>

**Four things for a reader.** If a paper turns a sum into a logarithm, ask for the constant. Here it was a fifth of the result, and it costs one line to write down. The sign ∼ promises something about the growth, and nothing about a single value: test it with one set of real numbers. If a slope in a log-log plot is used to find an exponent, ask whether a constant could bend the line. And if two approximations are both wrong, do not choose the better one. Find out what lies between them.

## In code

Optional. Nothing later depends on it.

The program has one function that adds the first hundred terms one by one and takes the rest as an area. It compares this with the full sum. Then it fits a straight line to exact sums in a log-log plot, from C = 10 to C = 1,000,000, for each of the six values of α in the paper.

```python
"""Replace a long sum by an area, and see what a constant does to a slope."""
from math import log


def by_area(f, area, n, first=100):
    """The first terms one by one, all others as one area."""
    head = sum(f(k) for k in range(1, first + 1))
    return head + area(n + 0.5) - area(first + 0.5)


def slope(points):
    """Slope of the best straight line through the points (x, y)."""
    mx = sum(x for x, _ in points) / len(points)
    my = sum(y for _, y in points) / len(points)
    return (sum((x - mx) * (y - my) for x, y in points)
            / sum((x - mx) ** 2 for x, _ in points))


if __name__ == "__main__":
    n = 1_000_000
    cases = (("1/k", lambda x: 1 / x, log),
             ("1/k^2", lambda x: x ** -2, lambda x: -1 / x),
             ("root k", lambda x: x ** 0.5, lambda x: x ** 1.5 / 1.5),
             ("ln k", log, lambda x: x * log(x) - x))
    print("a million terms      by adding        by area")
    for name, f, area in cases:
        exact = sum(f(k) for k in range(1, n + 1))
        print(f"{name:12} {exact:17.6f} {by_area(f, area, n):14.6f}")

    sizes = {round(10 ** (1 + j / 10)) for j in range(51)}
    print("\nrecording    alpha   alpha from the fitted line")
    for name, alpha in (("DEC", 0.77), ("UPisa", 0.78), ("FuNet", 0.83),
                        ("UCB", 0.69), ("Questnet", 0.73), ("NLANR", 0.64)):
        total, points = 0.0, []
        for i in range(1, n + 1):
            total += i ** -alpha
            if i in sizes:
                points.append((log(i), log(total)))
        print(f"{name:10} {alpha:7} {1 - slope(points):12.2f}")
```

```text
a million terms      by adding        by area
1/k                  14.392727      14.392731
1/k^2                 1.644933       1.644933
root k        666667166.458822 666667166.456765
ln k           12815518.384658 12815518.384244

recording    alpha   alpha from the fitted line
DEC           0.77         0.72
UPisa         0.78         0.73
FuNet         0.83         0.77
UCB           0.69         0.66
Questnet      0.73         0.69
NLANR         0.64         0.61
```

A hundred terms and one area do the work of a million additions, and at least five digits agree. In the lower half the fitted line gives every time an α that is too small, by about 0.03 to 0.06. That is no error of measurement, because nothing was measured. The line is fitted to something that is not quite a line.

**Your turn.** Add up H(R) exactly for α = 1 and N = 100,000 pages, for R = 100, 1,000 and 10,000. Compare it with the two formulas of the authors and with the one that has both constants.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
GAMMA = 0.577216


def hit_ratio(requests, pages):
    """Exact sum for a cache that never throws a page away, alpha = 1."""
    omega = 1 / sum(1 / i for i in range(1, pages + 1))
    share = [omega / i for i in range(1, pages + 1)]
    return sum(p * (1 - (1 - p) ** requests) for p in share), omega


print("      R   exact   ln(R omega)    ln R   both constants")
for R in (100, 1000, 10_000):
    exact, w = hit_ratio(R, 100_000)
    a, b = w * log(R * w), w * log(R)
    print(f"{R:7} {exact:7.4f} {a:10.4f} {b:10.4f} {a + 2 * GAMMA * w:12.4f}")
```

```text
      R   exact   ln(R omega)    ln R   both constants
    100  0.2706     0.1748     0.3809       0.2702
   1000  0.4607     0.3652     0.5714       0.4607
  10000  0.6505     0.5557     0.7618       0.6511
```

The two old formulas miss on both sides, by about 0.1. The last column is right to three digits. At R = 10,000 it begins to be a little too large. There RΩ is 827, and the list of the pages is no longer endless compared with that.

</details>
