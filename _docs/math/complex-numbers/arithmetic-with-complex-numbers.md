---
title: "Arithmetic with Complex Numbers"
description: "A site plan was scanned crooked, and an electrician who reads it with a ruler digs 7.6 m away from the cable. One division by a complex number finds the right spot. This lesson makes the four operations with complex numbers reliable: you multiply with a box of four products, meet the conjugate, divide with it, take real and imaginary parts, solve equations, and check every result in ten seconds. The examples calibrate a plan from two marks, find a sheet that was scanned from the wrong side, and join a coil and a capacitor."
level: Intermediate
time: 150 min
math: true
prereqs:
  - /math/complex-numbers/why-i-had-to-be-invented/
  - /math/algebra-refresher/algebraic-fractions-and-roots/
  - /math/algebra-refresher/systems-of-linear-equations/
next:
  - /math/complex-numbers/the-complex-plane/
---

## The problem

An electrician has to dig up a buried cable joint. The only plan of the site is an old paper sheet, and whoever scanned it laid it on the glass a little crooked. The office has measured how the site and the scan fit together. A point that lies x metres east and y metres north of the gate appears on the scan at u pixels to the right of the gate and v pixels above it, with

$$u = 48x - 14y \qquad\text{and}\qquad v = 14x + 48y$$

The joint is marked at the pixel $$u = 946$$, $$v = 953$$. Where should the electrician dig?

The first idea is to read the plan like any plan with a scale. One metre to the east, $$x = 1$$ and $$y = 0$$, is a step of 48 pixels to the right and 14 up. By Pythagoras its length is $$\sqrt{48^2 + 14^2} = \sqrt{2500} = 50$$ pixels. One metre to the north has the same length. So the scan shows 50 pixels per metre, and dividing both numbers by 50 gives

$$\begin{aligned} &x = \frac{946}{50} = 18.92 \text{ m} \\[4pt] &\text{and}\quad y = \frac{953}{50} = 19.06 \text{ m} \end{aligned}$$

{% include figure.html name="ari-plan" caption="The scan. The two arrows from the gate show the directions east and north as they appear on the crooked sheet. Dividing the pixels by 50 treats the edges of the scan as if they were east and north, and that leads to the wrong spot." %}

There is no cable at that spot. Put the two numbers back into the first formula: $$48 \cdot 18.92 - 14 \cdot 19.06 = 641$$ pixels, and not 946. The scale is right and the sheet is crooked.

Two equations with two unknowns can be solved, and [lesson 1.7](/math/algebra-refresher/systems-of-linear-equations/) showed how. To get rid of y, multiply the first equation by 48 and the second by 14, and add:

$$\begin{aligned} 48u + 14v &= (48^2 + 14^2)\,x = 2500\,x \\[4pt] x &= \frac{48 \cdot 946 + 14 \cdot 953}{2500} = \frac{58{,}750}{2500} = 23.5 \end{aligned}$$

To get rid of x, multiply the first by 14 and the second by 48, and subtract:

$$\begin{aligned} 48v - 14u &= (48^2 + 14^2)\,y = 2500\,y \\[4pt] y &= \frac{48 \cdot 953 - 14 \cdot 946}{2500} = \frac{32{,}500}{2500} = 13 \end{aligned}$$

The joint lies 23.5 m east and 13 m north of the gate. The first idea was off by 4.58 m in one direction and by 6.06 m in the other, together by 7.6 m.

The plan has three hundred marks, and next week there will be another plan with other numbers. So look at what happened. The same two numbers, 48 and 14, went in on the way to the scan, and the same two came back on the way home, one of them with a minus sign. The number 2500 appeared both times. That is a pattern, and it has a short name in the numbers of lesson 7.1. Multiply $$48 + 14i$$ by $$x + yi$$:

$$\begin{aligned} (48 + 14i)(x + yi) &= (48x - 14y) \\[4pt] &\quad {} + (14x + 48y)\,i \\[4pt] &= u + vi \end{aligned}$$

The two formulas of the office are one multiplication. So the way back is one division: the spot on the site is $$(946 + 953i)$$ divided by $$(48 + 14i)$$.

**What does it mean to divide by a number like 48 + 14i, and how is it done in one line?**

## Building the idea

### Step 1: Adding, subtracting and multiplying

A complex number $$a + bi$$ is a pair of real numbers with a rule for multiplying. Lesson 7.1 gave the rule: treat i as a letter, and replace $$i^2$$ by −1.

**Adding and subtracting** go part by part.

$$(7 + 2i) - (3 - 5i) = (7 - 3) + (2 + 5)\,i = 4 + 7i$$

**Multiplying by a real number** also goes part by part: $$3\,(4 - 2i) = 12 - 6i$$.

**Multiplying two complex numbers** does not. Each part of the first number meets each part of the second, so there are four products. A box keeps them apart. Here it is for $$(3 + 2i)(1 - 5i)$$:

{% include figure.html name="ari-box" caption="Four products for one multiplication. Real times real and imaginary times imaginary give the real part, and the second of these changes its sign because of i². The other two products give the imaginary part." %}

The two products on one diagonal are real: 3, and $$-10i^2 = +10$$. The two on the other diagonal contain i: $$-15i$$ and $$+2i$$. So the result is $$13 - 13i$$. In letters:

$$(a + bi)(c + di) = (ac - bd) + (ad + bc)\,i$$

You need not remember this line. The box gives it every time, and the only thing to watch is the minus sign that $$i^2$$ brings to $$bd$$.

Since i follows the rules of a letter, the laws of arithmetic hold as before. The order of the factors does not matter, brackets may be moved, and brackets may be multiplied out. Everything you know about rearranging expressions stays valid.

### Step 2: What a quotient has to be

Division is defined by multiplication. The quotient $$\tfrac{w}{z}$$ is the number that gives w when it is multiplied by z. For real numbers $$\tfrac{12}{4} = 3$$ means $$3 \cdot 4 = 12$$, and nothing changes here.

That is enough for a first case. What is $$\tfrac{1}{i}$$? We need a number that gives 1 when it is multiplied by i. Since $$i \cdot i = -1$$, the number $$-i$$ does it: $$(-i) \cdot i = -i^2 = 1$$. So

$$\frac{1}{i} = -i$$

It is also enough to test an idea that nearly everybody has first: adding goes part by part, so divide part by part as well. Try it on $$\tfrac{6 + 8i}{3 + 2i}$$. The parts give $$\tfrac{6}{3} = 2$$ and $$\tfrac{8}{2} = 4$$, so the guess is $$2 + 4i$$. Multiply back:

$$(2 + 4i)(3 + 2i) = 6 + 4i + 12i - 8 = -2 + 16i$$

That is not $$6 + 8i$$. The guess is wrong, and the test took one line. A quotient can always be tested in this way.

### Step 3: The number that makes the i disappear

Dividing by a real number is easy: $$\tfrac{12 - 6i}{3} = 4 - 2i$$, because the real number 3 can be shared out to both parts. The trouble with $$\tfrac{6 + 8i}{3 + 2i}$$ is only that the denominator is not real.

You have met this kind of trouble before. In [lesson 1.9](/math/algebra-refresher/algebraic-fractions-and-roots/) a denominator like $$3 + \sqrt{2}$$ was cleared of its root by multiplying top and bottom by $$3 - \sqrt{2}$$. The two middle terms cancel, and only the square of the root is left, which is no longer a root. The same move works for i.

$$(3 + 2i)(3 - 2i) = 9 - 6i + 6i - 4i^2 = 9 + 4 = 13$$

{% include figure.html name="ari-cancel" caption="The box for 3 + 2i times 3 − 2i. The two products with i cancel. The other two are both positive, so the result is a positive real number." %}

The second number is the mirror number of lesson 7.1, and here is its usual name. The **conjugate** of $$z = a + bi$$ is

$$\bar{z} = a - bi$$

It is read "z bar". Some books write $$z^*$$ instead. The real part stays, and the imaginary part changes its sign. For every complex number,

$$z\,\bar{z} = (a + bi)(a - bi) = a^2 + b^2$$

This is real, and it is positive unless a and b are both zero. That one fact is what makes division possible.

Do not mix it up with the formula for real numbers, $$(a + b)(a - b) = a^2 - b^2$$. The minus sign there turns into a plus here, because the square of bi is $$-b^2$$.

### Step 4: Division

To divide, multiply the numerator and the denominator by the conjugate of the **denominator**. A fraction does not change when top and bottom are multiplied by the same number.

$$\begin{aligned} \frac{6 + 8i}{3 + 2i} &= \frac{(6 + 8i)(3 - 2i)}{(3 + 2i)(3 - 2i)} = \frac{18 - 12i + 24i + 16}{13} \\[4pt] &= \frac{34 + 12i}{13} = 2.615 + 0.923\,i \end{aligned}$$

{% include figure.html name="ari-divide" caption="Division in three moves. The conjugate of the denominator turns the denominator into a real number, and a real number can be shared out to both parts." %}

Now the electrician's question takes one line. The denominator is $$48 + 14i$$, its conjugate is $$48 - 14i$$, and $$48^2 + 14^2 = 2500$$:

$$\begin{aligned} \frac{946 + 953i}{48 + 14i} &= \frac{(946 + 953i)(48 - 14i)}{2500} \\[4pt] &= \frac{(45{,}408 + 13{,}342) + (45{,}744 - 13{,}244)\,i}{2500} \\[4pt] &= \frac{58{,}750 + 32{,}500\,i}{2500} = 23.5 + 13i \end{aligned}$$

The spot is 23.5 m east and 13 m north. These are the same sums as in the opening. The elimination of lesson 1.7 multiplied by 48 and 14 with one changed sign, and that is what the conjugate does. Nothing has to be planned any more.

**Two short cuts.** They come from the same rule, and they save time.

- **Dividing by i** is multiplying by $$-i$$. For example, $$\tfrac{3 + 2i}{i} = (3 + 2i)(-i) = 2 - 3i$$.
- **The reciprocal** of z is its conjugate divided by $$a^2 + b^2$$. For example, $$\tfrac{1}{3 + 4i} = \tfrac{3 - 4i}{25} = 0.12 - 0.16\,i$$.

Two things follow from the reciprocal. Every complex number except 0 has one, because $$a^2 + b^2$$ is zero only for $$a = b = 0$$. So you may divide by everything except zero, as with real numbers. And a number with $$a^2 + b^2 = 1$$ has its conjugate as its reciprocal. The table in the paper section of lesson 7.1 used that.

### Step 5: The conjugate follows every operation

Take $$z = 3 + 2i$$ and $$w = 1 - 5i$$. Their product is $$13 - 13i$$. Now take the conjugates first and multiply after that:

$$\begin{aligned} \bar{z}\,\bar{w} &= (3 - 2i)(1 + 5i) \\[4pt] &= 3 + 15i - 2i + 10 \\[4pt] &= 13 + 13i \end{aligned}$$

That is the conjugate of the product. It works for every operation:

$$\overline{z + w} = \bar{z} + \bar{w}, \qquad \overline{z\,w} = \bar{z}\,\bar{w}, \qquad \overline{\left(\frac{z}{w}\right)} = \frac{\bar{z}}{\bar{w}}$$

There is a reason behind it that needs no calculation. The number i was introduced as a number whose square is −1. The number $$-i$$ has the square −1 as well, and nothing in the rules tells the two apart. If everybody swapped i and $$-i$$ in every line of every book, all lines would stay true. Taking conjugates is this swap.

So in a long expression you may replace every i by $$-i$$ at the end or at the start, and you get the same result. A real number has no i to swap. A complex number is real exactly when $$z = \bar{z}$$.

### Step 6: Taking a number apart

The real part of z is written $$\operatorname{Re} z$$, and the imaginary part is written $$\operatorname{Im} z$$. Both are real numbers. For $$z = 3 + 2i$$, $$\operatorname{Re} z = 3$$ and $$\operatorname{Im} z = 2$$.

Adding a number and its conjugate cancels the imaginary part, and subtracting cancels the real part. That gives two formulas that are used again and again in this stage:

$$\operatorname{Re} z = \frac{z + \bar{z}}{2} \qquad\text{and}\qquad \operatorname{Im} z = \frac{z - \bar{z}}{2i}$$

For $$z = 3 + 2i$$ the first gives $$\tfrac{6}{2} = 3$$, and the second gives $$\tfrac{4i}{2i} = 2$$.

Which calculations may be done on the real parts alone? This question decides later how waves may be handled, so look at it now.

| calculation | real parts alone? | example with z = 3 + 2i, w = 1 − 5i |
| --- | --- | --- |
| z + w | yes | 3 + 1 = 4 |
| 5z | yes, a real factor | 5 · 3 = 15 |
| zw | **no** | the real part is 13, not 3 · 1 = 3 |
| z² | **no** | the real part is 5, not 3² = 9 |
| iz | **no** | the real part is −2, which is −Im z |

Adding and multiplying by real numbers leave the two parts apart. Every multiplication of two complex numbers mixes them, because of the product $$bd$$ that changes sides with a minus sign.

### Step 7: Equations

An equation with one complex unknown is solved like any other, as long as z stands in it without its conjugate. Collect z on one side and divide.

$$\begin{aligned} (2 + i)\,z + 3 &= 10 - 4i \\[4pt] (2 + i)\,z &= 7 - 4i \\[4pt] z &= \frac{7 - 4i}{2 + i} = \frac{(7 - 4i)(2 - i)}{5} \\[4pt] &= \frac{10 - 15i}{5} = 2 - 3i \end{aligned}$$

If both z and $$\bar{z}$$ stand in the equation, no division will separate them. Then write $$z = x + yi$$ and use what lesson 7.1 said about equality: one equation between complex numbers is two equations between real numbers. Take

$$z + 2\bar{z} = 9 - 4i$$

The left side is $$x + yi + 2x - 2yi = 3x - yi$$. So $$3x = 9$$ and $$-y = -4$$, and $$z = 3 + 4i$$. Check: $$3 + 4i + 6 - 8i = 9 - 4i$$.

Such an equation can also have no solution, or endlessly many. Problem 13 has examples.

### Step 8: A check that takes ten seconds

For every complex number z = a + bi, compute $$a^2 + b^2$$. In a product these numbers multiply:

$$\begin{aligned} &\text{if}\quad (a + bi)(c + di) = p + qi \\[4pt] &\text{then}\quad (a^2 + b^2)(c^2 + d^2) = p^2 + q^2 \end{aligned}$$

Try it on Step 1: $$(3 + 2i)(1 - 5i) = 13 - 13i$$. The factors have $$9 + 4 = 13$$ and $$1 + 25 = 26$$, and $$13 \cdot 26 = 338$$. The product has $$169 + 169 = 338$$. It fits.

Somebody who forgets the sign of $$i^2$$ gets $$3 - 10 = -7$$ for the real part and writes $$-7 - 13i$$. Then $$49 + 169 = 218$$, and the mistake is out.

For a quotient the numbers divide. Step 4 gave $$\tfrac{34 + 12i}{13}$$ for $$\tfrac{6 + 8i}{3 + 2i}$$. The two given numbers have $$36 + 64 = 100$$ and 13, so the quotient should have $$\tfrac{100}{13} = 7.692$$. It has $$\tfrac{34^2 + 12^2}{13^2} = \tfrac{1300}{169} = 7.692$$.

The check has a blind spot. It does not see the signs of the two parts, and it does not see whether the two parts were swapped: $$13 + 13i$$ would have passed as well. So look at the signs once more by eye, or test a quotient by multiplying back.

The number $$a^2 + b^2$$ has a meaning that a picture shows at once. In lesson 7.3 it is the square of the distance from zero.

## Where the formula comes from

**The rule for products.** Multiply out, and collect.

$$\begin{aligned} (a + bi)(c + di) &= ac + adi + bci + bd\,i^2 \\[4pt] &= (ac - bd) + (ad + bc)\,i \end{aligned}$$

**The rule for quotients.** Let $$z = c + di$$ be different from zero. Multiplying $$\tfrac{a + bi}{c + di}$$ by $$\bar{z}$$ on top and bottom gives

$$\frac{a + bi}{c + di} = \frac{(a + bi)(c - di)}{c^2 + d^2} = \frac{ac + bd}{c^2 + d^2} + \frac{bc - ad}{c^2 + d^2}\,i$$

Is this the only number that gives $$a + bi$$ when it is multiplied by z? Suppose two numbers did. Then their difference k satisfies $$k\,z = 0$$. Multiply by $$\bar{z}$$: $$k\,(c^2 + d^2) = 0$$, and $$c^2 + d^2$$ is a positive real number, so $$k = 0$$. The two numbers are equal. There is one quotient, and the formula finds it.

The same argument proves a fact that every equation in factored form relies on, as in lesson 1.8. **If a product of complex numbers is zero, one of the factors is zero.** If $$k\,z = 0$$ and z is not zero, then k is.

**The conjugate of a product.** Swap the signs of b and d in the rule for products. The part $$ac - bd$$ does not change, because $$(-b)(-d) = bd$$. The part $$ad + bc$$ becomes $$-ad - bc$$. So the result is $$(ac - bd) - (ad + bc)\,i$$, which is the conjugate of the product.

For a quotient $$q = \tfrac{w}{z}$$, start from $$q\,z = w$$. Taking conjugates on both sides gives $$\bar{q}\,\bar{z} = \bar{w}$$, so $$\bar{q} = \tfrac{\bar{w}}{\bar{z}}$$.

**The check of Step 8.** Write $$N(z) = z\,\bar{z}$$ for the number $$a^2 + b^2$$. Then

$$\begin{aligned} N(zw) &= zw \cdot \overline{zw} = z\,w\,\bar{z}\,\bar{w} = z\,\bar{z} \cdot w\,\bar{w} \\[4pt] &= N(z)\,N(w) \end{aligned}$$

The second step is the rule for the conjugate of a product. The third only changes the order of the factors. Written out with a, b, c and d this is

$$(a^2 + b^2)(c^2 + d^2) = (ac - bd)^2 + (ad + bc)^2$$

It says that a sum of two squares times a sum of two squares is again a sum of two squares. The formula was known long before complex numbers. With real numbers alone it looks like a lucky accident, and it takes eight products to verify. With conjugates it is one line. Problem 10 plays with it.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Everything on this page comes from two moves. For a product, multiply out and replace $$i^2$$ by −1. For a quotient, multiply top and bottom by the conjugate of the denominator, because $$z\,\bar{z} = a^2 + b^2$$ is real. The formula with four letters and two fractions is what these moves produce, and it is easier to repeat them than to remember it.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Two marks fix a plan

In the opening the office already knew how the site and the scan fit together. Where do such numbers come from? From marks that are known on both sides. A second sheet shows two survey posts. Their places on the site were measured from the gate, in metres, and their pixels were read off the scan.

| mark | on the site | on the scan |
| --- | --- | --- |
| post A | 10 east, 5 north | 635 right, 930 up |
| post B | 34 east, 12 north | 1604 right, 822 up |
| hydrant | ? | 1370 right, 1173 up |

Where is the hydrant?

{% include figure.html name="ari-posts" caption="The site on the left and the scan on the right. The two posts are known on both sides. The hydrant is known only on the scan. The rule from left to right is a multiplication and a shift." %}

**Asked.** The place of the hydrant on the site, as a number $$z = x + yi$$ with x metres east and y metres north.

**Plan.** Write each place as a complex number, z on the site and w on the scan. As in the opening, a multiplication by some number m turns and enlarges the site. This time the corner of the scan is not the gate, so everything is also shifted by some number c:

$$w = m\,z + c$$

Two unknowns, m and c, and two posts. Subtracting the two equations removes c and gives m by a division. Then c follows, and then the hydrant by solving for z.

**Work.** The posts give

$$\begin{aligned} 1604 + 822i &= m\,(34 + 12i) + c \\[4pt] 635 + 930i &= m\,(10 + 5i) + c \end{aligned}$$

Subtract the second from the first: $$969 - 108i = m\,(24 + 7i)$$. Divide, with $$24^2 + 7^2 = 625$$:

$$\begin{aligned} m &= \frac{969 - 108i}{24 + 7i} = \frac{(969 - 108i)(24 - 7i)}{625} \\[4pt] &= \frac{(23{,}256 - 756) + (-6783 - 2592)\,i}{625} \\[4pt] &= \frac{22{,}500 - 9375\,i}{625} = 36 - 15i \end{aligned}$$

For c, use post A. First $$m\,z_A = (36 - 15i)(10 + 5i) = 360 + 180i - 150i + 75 = 435 + 30i$$, so

$$c = (635 + 930i) - (435 + 30i) = 200 + 900i$$

Now the hydrant. Solve $$w = m\,z + c$$ for z:

$$\begin{aligned} z &= \frac{w - c}{m} = \frac{1170 + 273i}{36 - 15i} \\[4pt] &= \frac{(1170 + 273i)(36 + 15i)}{1521} \\[4pt] &= \frac{(42{,}120 - 4095) + (17{,}550 + 9828)\,i}{1521} \\[4pt] &= \frac{38{,}025 + 27{,}378\,i}{1521} = 25 + 18i \end{aligned}$$

**Close.** The hydrant stands 25 m east and 18 m north of the gate. Two checks. First, use post B, which did not help to find c: $$(36 - 15i)(34 + 12i) = 1224 + 180 + (432 - 510)\,i = 1404 - 78i$$, and adding c gives $$1604 + 822i$$, as in the table. Second, the scale: $$36^2 + 15^2 = 1521 = 39^2$$, so one metre is 39 pixels. The posts are $$\sqrt{625} = 25$$ m apart, and on the scan they are $$\sqrt{969^2 + 108^2} = 975$$ pixels apart, which is $$25 \cdot 39$$.

Without complex numbers this is a system of four real equations with four unknowns. Programs that lay one map or photo over another often start with this calculation.

### Example 2: A coil and a capacitor side by side

In a circuit with alternating current, each part is described by a complex number of ohms. Lesson 7.9 explains where that number comes from. Here it is enough to know the rules, and they are the rules for ordinary resistors. Parts one behind the other are added. Two parts $$Z_1$$ and $$Z_2$$ side by side act like one part with

$$\begin{aligned} &Z = \frac{Z_1 Z_2}{Z_1 + Z_2} \\[4pt] &\text{which is the same as}\quad \frac{1}{Z} = \frac{1}{Z_1} + \frac{1}{Z_2} \end{aligned}$$

A loudspeaker coil has $$Z_1 = 8 + 6i$$ ohms. A capacitor with $$Z_2 = -10i$$ ohms is connected beside it. What does the amplifier see, which means: which single number of ohms would load it in the same way as the two parts together? And which capacitor would make the amplifier see a purely real number?

{% include figure.html name="ari-circuit" caption="A coil and a capacitor side by side, and the one part that they are worth together. An imaginary part that is positive belongs to a coil, and one that is negative belongs to a capacitor." %}

**Asked.** First Z for the two given parts. Then the number x for which a capacitor $$-xi$$ beside the coil gives a Z without an imaginary part.

**Plan.** For the first question, compute the product and the sum, and divide. For the second, use the form with reciprocals: there the capacitor stands alone, and one can see what it must cancel.

**Work.** Your move: find the product $$Z_1 Z_2$$, the sum $$Z_1 + Z_2$$ and the quotient. Then open.

<details class="check" markdown="1">
<summary>The first question</summary>

The product is $$(8 + 6i)(-10i) = -80i - 60i^2 = 60 - 80i$$. The sum is $$8 - 4i$$, with $$8^2 + 4^2 = 80$$.

$$\begin{aligned} Z &= \frac{60 - 80i}{8 - 4i} = \frac{(60 - 80i)(8 + 4i)}{80} \\[4pt] &= \frac{(480 + 320) + (240 - 640)\,i}{80} = 10 - 5i \end{aligned}$$

</details>

Your move: write down $$\tfrac{1}{Z_1}$$ and the reciprocal of $$-xi$$. Which x makes the sum real? Then open.

<details class="check" markdown="1">
<summary>The second question</summary>

$$\begin{aligned} &\frac{1}{8 + 6i} = \frac{8 - 6i}{100} = 0.08 - 0.06\,i \\[4pt] &\text{and}\quad \frac{1}{-xi} = \frac{i}{x} \end{aligned}$$

The second one holds because $$\tfrac{1}{-i} = i$$. The sum is $$0.08 + \left(\tfrac{1}{x} - 0.06\right) i$$. It is real for $$\tfrac{1}{x} = 0.06$$, so $$x = 16.67$$. Then $$\tfrac{1}{Z} = 0.08$$ and $$Z = 12.5$$ ohms.

</details>

**Close.** Test the first result by the reciprocals: $$\tfrac{1}{10 - 5i} = \tfrac{10 + 5i}{125} = 0.08 + 0.04\,i$$. And $$\tfrac{1}{8 + 6i} + \tfrac{1}{-10i} = 0.08 - 0.06\,i + 0.1\,i = 0.08 + 0.04\,i$$. They agree.

Notice which form was the better tool. For a number, both take the same work. For the question "which x", the reciprocals turned a fraction with x above and below the line into a single subtraction. A complex equation asks for two real equations, and here the real one had no x in it at all.

Cancelling the imaginary part of a coil with a capacitor beside it is a standard remedy in practice, and problem 6 shows what it saves. It has a limit. The ohms of a coil and of a capacitor change with the frequency of the current, as lesson 7.9 shows. For a motor or a lamp on the mains the frequency is always the same, and one capacitor does the job. For a loudspeaker the number 16.67 is right for one tone only, so builders put a resistor in line with the capacitor to serve all tones fairly well.

### Example 3: Off the usual path. The third mark

A third sheet arrives, and the office repeats Example 1 with two posts. This time somebody also measured the corner of a shed, as a test.

| mark | on the site | on the scan |
| --- | --- | --- |
| post A | 10 east, 5 north | 485 right, 1170 up |
| post B | 34 east, 12 north | 1244 right, 558 up |
| shed | 20 east, 30 north | 470 right, 120 up |

Find m and c from the two posts, as before, and predict where the shed should be on the scan. Then explain what you see, and repair it.

Work it before you open the solution.

<details class="check" markdown="1">
<summary>Solution</summary>

**Asked.** A rule from the site to the scan that fits all three marks.

**Plan.** First do what Example 1 did, and test it with the shed. If it fails, look for what is different about this sheet.

**Work.** The difference of the two posts on the scan is $$759 - 612i$$, so

$$\begin{aligned} m &= \frac{759 - 612i}{24 + 7i} = \frac{(759 - 612i)(24 - 7i)}{625} \\[4pt] &= \frac{13{,}932 - 20{,}001\,i}{625} = 22.2912 - 32.0016\,i \end{aligned}$$

The scale looks perfect: $$22.2912^2 + 32.0016^2 = 1521.00$$, and that is $$39^2$$, again 39 pixels per metre. Now predict the shed. From post A to the shed it is $$10 + 25i$$ on the site, and

$$\begin{aligned} m\,(10 + 25i) &= (222.91 + 800.04) \\[4pt] &\quad {} + (557.28 - 320.02)\,i \\[4pt] &= 1022.95 + 237.26\,i \end{aligned}$$

So the shed should be at $$(485 + 1023) + (1170 + 237)\,i = 1508 + 1407i$$. It is at $$470 + 120i$$. That is not an error of reading. It is on the other side of the sheet.

**The wrong turn.** Most people now suspect a typing error in the third mark and carry on with the two posts. The check with post B even seems to support them: the rule fits both posts exactly. But it has to. Two marks give two equations for the two unknowns m and c, and such a pair always has a solution, whatever the marks are. A rule that was built from two marks has not been tested by those two marks. Only a third one can say no.

{% include figure.html name="ari-mirror" caption="Going from A to B to the shed, the path turns left on the site and turns right on the scan. No turn, no shift and no change of scale can do that. The sheet was scanned from its back." %}

Look at the path from post A to post B to the shed. On the site it turns to the left at B, and on the scan it turns to the right. Turning and enlarging a sheet cannot change left into right. A mirror can. The plan is drawn on thin tracing paper, and it lay on the scanner with the wrong side down.

A mirror image replaces north by south, so $$x + yi$$ becomes $$x - yi$$. That is the conjugate. (If the sheet was flipped over another edge, a turn is added, and m takes care of turns.) So the right rule is

$$w = m\,\bar{z} + c$$

Now the two posts give

$$\begin{aligned} m &= \frac{759 - 612i}{24 - 7i} = \frac{(759 - 612i)(24 + 7i)}{625} \\[4pt] &= \frac{22{,}500 - 9375\,i}{625} = 36 - 15i \end{aligned}$$

and with post A, $$m\,\bar{z}_A = (36 - 15i)(10 - 5i) = 360 - 75 + (-180 - 150)\,i = 285 - 330i$$, so

$$c = (485 + 1170i) - (285 - 330i) = 200 + 1500i$$

**Close.** Test it with the shed, which was not used: $$(36 - 15i)(20 - 30i) = 720 - 450 + (-1080 - 300)\,i = 270 - 1380i$$, and adding c gives $$470 + 120i$$. It fits exactly.

Keep the general lesson. A model with two free numbers always fits two data points, and the fit proves nothing. Ask for one more point than there are unknowns, and look at the point that was left out.

</details>

## What people get wrong

- **Dividing part by part.** $$\tfrac{6 + 8i}{3 + 2i}$$ is not $$2 + 4i$$. *How to notice:* multiply the result by the denominator. It must give the numerator.
- **Splitting a denominator.** $$\tfrac{1}{3 + 4i}$$ is not $$\tfrac{1}{3} + \tfrac{1}{4i}$$. A sum below the line cannot be split, as in lesson 1.9. *How to notice:* $$3 + 4i$$ has $$a^2 + b^2 = 25$$, so its reciprocal must have $$\tfrac{1}{25}$$.
- **Using the conjugate of the numerator.** Then the denominator does not become real. *How to notice:* after the move, the denominator must be $$c^2 + d^2$$, with no i in it.
- **Writing $$a^2 - b^2$$ for $$z\,\bar{z}$$.** *How to notice:* it is a sum of two squares and can never be negative.
- **Writing $$a^2 + b^2$$ for z².** $$z^2 = a^2 - b^2 + 2ab\,i$$, and $$z\,\bar{z} = a^2 + b^2$$. *How to notice:* the square of a complex number usually has an imaginary part.
- **Leaving an i in the imaginary part.** $$\operatorname{Im}(3 + 2i)$$ is 2. *How to notice:* both parts are real numbers.
- **Taking the real part too early.** $$\operatorname{Re}(zw)$$ is not $$\operatorname{Re} z \cdot \operatorname{Re} w$$. *How to notice:* you are about to multiply. Finish the multiplication first and take the real part last.
- **Treating $$\bar{z}$$ as a second unknown that can be divided away.** *How to notice:* both z and $$\bar{z}$$ stand in the equation. Write $$z = x + yi$$ and compare the two parts.
- **Trusting the ten-second check for signs.** $$13 + 13i$$ and $$13 - 13i$$ both pass. *How to notice:* you have only checked the size. Look at the signs of the four products once more.
- **Trusting a fit because it fits the data that built it.** *How to notice:* count the unknowns and the data. If they are equal, nothing has been tested.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Write each result in the form $$a + bi$$.

- (a) $$(5 - 3i) - (8 - 7i)$$
- (b) $$(4 + 3i)(2 - i)$$
- (c) $$(0.6 - 0.8i)(0.6 + 0.8i)$$
- (d) $$\dfrac{7 - i}{1 + i}$$
- (e) $$\dfrac{5 + 10i}{3 + 4i}$$
- (f) $$\dfrac{2.6 - 1.8i}{0.2}$$
- (g) $$\dfrac{4 - 6i}{2i}$$
- (h) $$\left(\dfrac{1 + i}{1 - i}\right)^{10}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$-3 + 4i$$.

(b) $$8 - 4i + 6i + 3 = 11 + 2i$$.

(c) A number times its conjugate: $$0.36 + 0.64 = 1$$.

(d) $$\tfrac{(7 - i)(1 - i)}{2} = \tfrac{(7 - 1) + (-7 - 1)\,i}{2} = 3 - 4i$$.

(e) $$\tfrac{(5 + 10i)(3 - 4i)}{25} = \tfrac{(15 + 40) + (-20 + 30)\,i}{25} = 2.2 + 0.4i$$.

(f) The denominator is real, so part by part is right: $$13 - 9i$$.

(g) Divide by 2 first, then by i, which means times $$-i$$: $$(2 - 3i)(-i) = -2i + 3i^2 = -3 - 2i$$.

(h) First the quotient: $$\tfrac{(1 + i)(1 + i)}{2} = \tfrac{2i}{2} = i$$. Then $$i^{10} = i^2 = -1$$.

**Check.** The check of Step 8 for (b): $$25 \cdot 5 = 125$$ and $$121 + 4 = 125$$. For (d): $$\tfrac{50}{2} = 25$$ and $$9 + 16 = 25$$. For (e): $$\tfrac{125}{25} = 5$$ and $$4.84 + 0.16 = 5$$.

**Answer:** (a) $$-3 + 4i$$. (b) $$11 + 2i$$. (c) 1. (d) $$3 - 4i$$. (e) $$2.2 + 0.4i$$. (f) $$13 - 9i$$. (g) $$-3 - 2i$$. (h) −1.

</details>

**2.** Let $$z = 4 - 3i$$ and $$w = 1 + 2i$$.

- (a) Find $$\bar{z}$$, $$z\,\bar{z}$$ and $$\tfrac{1}{z}$$.
- (b) Find the conjugate of $$zw$$ in two ways.
- (c) Find $$\operatorname{Re}(z^2)$$ and $$\operatorname{Im}(z^2)$$.
- (d) Find $$z\,\bar{w}$$ and $$\bar{z}\,w$$. How are the two related, and why?
- (e) Is $$\operatorname{Re}(zw) = \operatorname{Re} z \cdot \operatorname{Re} w$$ here?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\bar{z} = 4 + 3i$$, $$z\,\bar{z} = 16 + 9 = 25$$ and $$\tfrac{1}{z} = \tfrac{4 + 3i}{25} = 0.16 + 0.12\,i$$.

(b) First way: $$zw = 4 + 8i - 3i + 6 = 10 + 5i$$, with the conjugate $$10 - 5i$$. Second way: $$\bar{z}\,\bar{w} = (4 + 3i)(1 - 2i) = 4 - 8i + 3i + 6 = 10 - 5i$$.

(c) $$z^2 = 16 - 24i - 9 = 7 - 24i$$. So the parts are 7 and −24.

(d) $$z\,\bar{w} = (4 - 3i)(1 - 2i) = 4 - 8i - 3i - 6 = -2 - 11i$$. For $$\bar{z}\,w$$ no new calculation is needed. The conjugate of $$z\,\bar{w}$$ is $$\bar{z}\,w$$, because the conjugate of $$\bar{w}$$ is w. So it is $$-2 + 11i$$.

(e) No. $$\operatorname{Re}(zw) = 10$$ and $$\operatorname{Re} z \cdot \operatorname{Re} w = 4$$. The missing 6 is $$-bd = -(-3)(2)$$.

**Check.** $$zw$$ has $$100 + 25 = 125 = 25 \cdot 5$$, and $$z\,\bar{w}$$ has $$4 + 121 = 125$$ too.

**Answer:** (a) $$4 + 3i$$, 25 and $$0.16 + 0.12\,i$$. (b) $$10 - 5i$$. (c) 7 and −24. (d) $$-2 - 11i$$ and $$-2 + 11i$$, which are conjugates of each other. (e) No, 10 is not 4.

</details>

**3.** Solve for z.

- (a) $$(3 - i)\,z = 11 + 3i$$
- (b) $$(1 - i)\,z + 3 = 2i\,z - 1$$
- (c) $$3z - i\,\bar{z} = 3 + 7i$$
- (d) $$\dfrac{z}{z - 2} = i$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$z = \tfrac{11 + 3i}{3 - i} = \tfrac{(11 + 3i)(3 + i)}{10} = \tfrac{(33 - 3) + (11 + 9)\,i}{10} = 3 + 2i$$.

(b) Collect z: $$(1 - i - 2i)\,z = -4$$, so $$z = \tfrac{-4}{1 - 3i} = \tfrac{-4\,(1 + 3i)}{10} = -0.4 - 1.2i$$.

(c) Both z and $$\bar{z}$$ appear, so write $$z = x + yi$$. Then $$i\,\bar{z} = i\,(x - yi) = xi + y$$, and the left side is $$3x + 3yi - xi - y = (3x - y) + (3y - x)\,i$$. The two equations are

$$3x - y = 3 \qquad\text{and}\qquad 3y - x = 7$$

From the first, $$y = 3x - 3$$. In the second: $$9x - 9 - x = 7$$, so $$x = 2$$ and $$y = 3$$. The solution is $$2 + 3i$$.

(d) Multiply by $$z - 2$$: $$z = iz - 2i$$, so $$z\,(1 - i) = -2i$$ and $$z = \tfrac{-2i\,(1 + i)}{2} = -i + 1 = 1 - i$$.

**Check.** (a) $$(3 - i)(3 + 2i) = 9 + 6i - 3i + 2 = 11 + 3i$$. (c) $$3\,(2 + 3i) - i\,(2 - 3i) = 6 + 9i - 2i - 3 = 3 + 7i$$. (d) $$z - 2 = -1 - i$$, and $$i\,(-1 - i) = -i + 1$$, which is z.

**Answer:** (a) $$3 + 2i$$. (b) $$-0.4 - 1.2i$$. (c) $$2 + 3i$$. (d) $$1 - i$$.

</details>

**4.** Four multiplications were done by hand. Use the check of Step 8 to sort them.

- (a) $$(7 + 4i)(3 - 2i) = 29 - 2i$$
- (b) $$(5 - 6i)(2 + 3i) = 28 + 3i$$
- (c) $$(8 + i)(4 - 7i) = 25 - 52i$$
- (d) $$(6 + 5i)(1 - 3i) = 21 + 13i$$

Which one is certainly wrong? One of the others is wrong as well. Find it, and say why the check missed it.

<details class="check" markdown="1">
<summary>Solution</summary>

| | product of the two numbers a² + b² | a² + b² of the result | |
| --- | --- | --- | --- |
| (a) | 65 · 13 = 845 | 841 + 4 = 845 | passes |
| (b) | 61 · 13 = 793 | 784 + 9 = 793 | passes |
| (c) | 65 · 65 = 4225 | 625 + 2704 = 3329 | **fails** |
| (d) | 61 · 10 = 610 | 441 + 169 = 610 | passes |

(c) is wrong. The real part is $$32 - 7i^2 = 32 + 7 = 39$$, and somebody computed $$32 - 7$$.

(d) passes and is wrong all the same. The imaginary part is $$-18 + 5 = -13$$, so the product is $$21 - 13i$$. The check uses only the squares of the two parts, and a square does not show a sign.

**Check.** With $$39 - 52i$$, (c) gives $$1521 + 2704 = 4225$$.

**Answer:** (c) is certainly wrong, and the right product is $$39 - 52i$$. (d) is wrong too: it is $$21 - 13i$$, and the check cannot see signs.

</details>

### In the wild

**5.** An astronomer photographs a small patch of sky. A star chart gives the places of two stars in minutes of arc, measured to the right and up from a corner of the chart: star P at (4, 2) and star Q at (19, 10). On the photo, P is at the pixel (300, 180) and Q is at (80, 159). A moving dot, perhaps an asteroid, is at the pixel (181, 131). The photo is not mirrored.

- (a) Find m in $$w = m\,z + c$$.
- (b) Find the place of the dot on the chart. Can you do it without computing c?
- (c) How many pixels is one minute of arc? What does the sign of the real part of m suggest about the photo?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The differences are $$(80 + 159i) - (300 + 180i) = -220 - 21i$$ on the photo and $$15 + 8i$$ on the chart, with $$15^2 + 8^2 = 289$$.

$$\begin{aligned} m &= \frac{-220 - 21i}{15 + 8i} \\[4pt] &= \frac{(-220 - 21i)(15 - 8i)}{289} \\[4pt] &= \frac{(-3300 - 168) + (1760 - 315)\,i}{289} \\[4pt] &= \frac{-3468 + 1445\,i}{289} = -12 + 5i \end{aligned}$$

(b) Use differences from star P, and c cancels. On the photo the dot is at $$(181 + 131i) - (300 + 180i) = -119 - 49i$$ from P. On the chart that is

$$\begin{aligned} &\frac{-119 - 49i}{-12 + 5i} = \frac{(-119 - 49i)(-12 - 5i)}{169} \\[4pt] &\quad = \frac{(1428 - 245) + (595 + 588)\,i}{169} \\[4pt] &\quad = 7 + 7i \end{aligned}$$

So the dot is at $$(4 + 2i) + (7 + 7i) = 11 + 9i$$, which is the place (11, 9).

(c) $$12^2 + 5^2 = 169 = 13^2$$, so one minute of arc is 13 pixels. A step to the right on the chart, the number 1, becomes $$-12 + 5i$$ on the photo: far to the left and a little up. So the camera was held nearly upside down.

**Check.** Star Q: $$m \cdot (15 + 8i) = -180 - 40 + (-96 + 75)\,i = -220 - 21i$$, as measured.

**Answer:** (a) $$m = -12 + 5i$$. (b) At (11, 9). Yes, by working with differences from star P. (c) 13 pixels, and the photo is nearly upside down.

</details>

**6.** A lamp with a coil has $$12 + 9i$$ ohms. It hangs on a long cable of $$0.5 + 0.2i$$ ohms, at 230 volts. The current is the voltage divided by the total number of ohms. The strength of a current $$a + bi$$ is $$\sqrt{a^2 + b^2}$$ amperes, and the cable turns $$0.5\,(a^2 + b^2)$$ watts into heat.

- (a) Find the current, its strength and the heat in the cable.
- (b) An electrician puts a capacitor of $$-25i$$ ohms beside the lamp. What are lamp and capacitor worth together?
- (c) Find the current, its strength and the heat again. What did the capacitor do?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The total is $$12.5 + 9.2i$$, and $$12.5^2 + 9.2^2 = 240.89$$.

$$\frac{230}{12.5 + 9.2i} = \frac{230\,(12.5 - 9.2i)}{240.89} = 11.93 - 8.78\,i$$

For the strength, use the rule of Step 8 for quotients: $$a^2 + b^2 = \tfrac{230^2}{240.89} = 219.60$$. The strength is $$\sqrt{219.60} = 14.82$$ A, and the heat is $$0.5 \cdot 219.60 = 109.8$$ W.

(b) The product is $$(12 + 9i)(-25i) = 225 - 300i$$, and the sum is $$12 - 16i$$ with $$12^2 + 16^2 = 400$$.

$$\begin{aligned} &\frac{(225 - 300i)(12 + 16i)}{400} \\[4pt] &\quad = \frac{(2700 + 4800) + (3600 - 3600)\,i}{400} \\[4pt] &\quad = 18.75 \end{aligned}$$

Together they are a real number of 18.75 ohms.

(c) The total is now $$19.25 + 0.2i$$, and $$19.25^2 + 0.2^2 = 370.60$$. So

$$\begin{aligned} \frac{230}{19.25 + 0.2i} &= \frac{230\,(19.25 - 0.2i)}{370.60} \\[4pt] &= 11.95 - 0.12\,i \end{aligned}$$

Now $$a^2 + b^2 = \tfrac{52{,}900}{370.60} = 142.74$$, the strength is 11.95 A, and the heat is 71.4 W.

The real part of the current is nearly the same, 11.93 and 11.95. The imaginary part is almost gone. Lesson 7.9 shows that only the real part delivers energy to the lamp. The other part swings to and fro in the cable and heats it for nothing. The capacitor saves a third of the heat.

**Check.** The saving is $$109.8 - 71.4 = 38.4$$ W, and $$\tfrac{38.4}{109.8} = 0.35$$. For (b), the reciprocals: $$\tfrac{1}{12 + 9i} = \tfrac{12 - 9i}{225}$$ has the imaginary part −0.04, and $$\tfrac{1}{-25i} = 0.04\,i$$. They cancel.

**Answer:** (a) $$11.93 - 8.78\,i$$, 14.82 A and 109.8 W. (b) 18.75 ohms. (c) $$11.95 - 0.12\,i$$, 11.95 A and 71.4 W. The heat in the cable falls by 35%.

</details>

**7.** Pick a complex number c. Start with $$z = 0$$, and repeat one step: square z and add c. A famous picture, the Mandelbrot set, colours each c by what happens. If the values stay near zero for ever, c belongs to the set. It is known that they run away for good as soon as $$a^2 + b^2$$ is larger than 4 for some $$z = a + bi$$ on the way.

- (a) Follow $$c = i$$ for six steps. Does it belong to the set?
- (b) Follow $$c = 0.5 + 0.5i$$ until it runs away.
- (c) Follow $$c = -1$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$z_1 = i$$. Then $$z_2 = i^2 + i = -1 + i$$. Then $$z_3 = (-1 + i)^2 + i = -2i + i = -i$$. Then $$z_4 = (-i)^2 + i = -1 + i$$, which is $$z_2$$ again. From here the values go to and fro between $$-1 + i$$ and $$-i$$ for ever. They never leave, so $$c = i$$ belongs to the set.

{% include figure.html name="ari-orbits" caption="Two starts of the same rule, drawn as points with the real part to the right and the imaginary part up. For c = i the values settle into two places. For c = 0.5 + 0.5i they circle outwards and leave." %}

(b) With $$c = 0.5 + 0.5i$$:

| step | z | a² + b² |
| --- | --- | --- |
| 1 | 0.5 + 0.5i | 0.5 |
| 2 | 0.5 + i | 1.25 |
| 3 | −0.25 + 1.5i | 2.3125 |
| 4 | −1.6875 − 0.25i | 2.910 |
| 5 | 3.285 + 1.344i | 12.60 |

For step 3, $$(0.5 + i)^2 = 0.25 + i - 1 = -0.75 + i$$, and adding c gives $$-0.25 + 1.5i$$. In step 5 the limit of 4 is passed. This c does not belong to the set.

(c) $$z_1 = -1$$, $$z_2 = 1 - 1 = 0$$, $$z_3 = -1$$, and so on. The values alternate between −1 and 0, so $$c = -1$$ belongs to the set.

**Check.** Squaring a number squares its $$a^2 + b^2$$. For step 4, $$z_3^2 = -2.1875 - 0.75i$$ has $$4.785 + 0.5625 = 5.348$$, and $$2.3125^2 = 5.348$$.

**Answer:** (a) It belongs to the set: the values alternate between $$-1 + i$$ and $$-i$$. (b) It leaves at step 5, with $$a^2 + b^2 = 12.60$$. (c) It belongs to the set: −1 and 0 alternate.

</details>

**8.** Find the mistake in each line, and give the right result.

- (a) $$\dfrac{1}{2 + 3i} = \dfrac{1}{2} + \dfrac{1}{3i} = \dfrac{1}{2} - \dfrac{i}{3}$$
- (b) $$\dfrac{5}{2 - i} = \dfrac{5\,(2 + i)}{(2 - i)(2 + i)} = \dfrac{10 + 5i}{4 - 1} = \dfrac{10 + 5i}{3}$$
- (c) "$$\overline{(1 + 2i)\,i} = (1 - 2i)\,i = 2 + i$$"
- (d) "The real part of $$3 + 4i$$ is 3, so the real part of $$(3 + 4i)^2$$ is 9."

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A sum below the line cannot be split. Multiply by the conjugate: $$\tfrac{2 - 3i}{13} = 0.154 - 0.231\,i$$.

(b) The denominator is $$(2 - i)(2 + i) = 4 - i^2 = 5$$, not 3. The result is $$2 + i$$.

(c) The conjugate was taken of one factor only. The other factor, i, has the conjugate $$-i$$: $$(1 - 2i)(-i) = -i + 2i^2 = -2 - i$$. Directly: $$(1 + 2i)\,i = -2 + i$$, with the conjugate $$-2 - i$$.

(d) $$(3 + 4i)^2 = 9 + 24i - 16 = -7 + 24i$$, so the real part is −7. The square of 4i also contributes to the real part.

**Check.** For (a), $$(2 + 3i)\left(\tfrac{1}{2} - \tfrac{i}{3}\right) = 1 - \tfrac{2i}{3} + \tfrac{3i}{2} + 1 = 2 + \tfrac{5i}{6}$$, which is not 1. For (b), $$(2 - i)(2 + i) = 5$$.

**Answer:** (a) $$\tfrac{2 - 3i}{13}$$. (b) $$2 + i$$. (c) $$-2 - i$$. (d) The real part is −7.

</details>

### Stretch

**9.** The scan of the opening turns a place z on the site into the pixel $$w = (48 + 14i)\,z$$. Somebody prints it and scans the print again, crooked in the other direction. The second scan turns the pixel w of the first into $$v = (0.6 - 0.8i)\,w + 100i$$.

- (a) Write v directly in terms of z, in the form $$v = m\,z + c$$.
- (b) Find the rule that leads from v back to z.
- (c) Is there a place on the site that has the same pixel numbers on both scans, so that $$v = w$$? Find it.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$v = (0.6 - 0.8i)(48 + 14i)\,z + 100i$$, and

$$\begin{aligned} &(0.6 - 0.8i)(48 + 14i) \\[4pt] &\quad = 28.8 + 8.4i - 38.4i + 11.2 = 40 - 30i \end{aligned}$$

So $$v = (40 - 30i)\,z + 100i$$. Two rules of this kind, one after the other, are again one rule of this kind.

(b) $$z = \tfrac{v - 100i}{40 - 30i} = \tfrac{(40 + 30i)(v - 100i)}{2500} = (0.016 + 0.012i)(v - 100i)$$. Multiplied out, $$z = (0.016 + 0.012i)\,v + 1.2 - 1.6i$$.

(c) $$v = w$$ means $$(40 - 30i)\,z + 100i = (48 + 14i)\,z$$, so $$100i = (8 + 44i)\,z$$ and

$$\begin{aligned} z &= \frac{100i}{8 + 44i} = \frac{100i\,(8 - 44i)}{2000} \\[4pt] &= \frac{4400 + 800i}{2000} = 2.2 + 0.4i \end{aligned}$$

The place 2.2 m east and 0.4 m north has the same pixels on both scans.

**Check.** $$w = (48 + 14i)(2.2 + 0.4i) = 105.6 - 5.6 + (19.2 + 30.8)\,i = 100 + 50i$$, and $$v = (40 - 30i)(2.2 + 0.4i) + 100i = 88 + 12 + (16 - 66 + 100)\,i = 100 + 50i$$. They agree. The numbers $$0.6 - 0.8i$$ have $$a^2 + b^2 = 1$$, so the second scan did not change the scale: $$40^2 + 30^2 = 2500$$ as well.

**Answer:** (a) $$v = (40 - 30i)\,z + 100i$$. (b) $$z = (0.016 + 0.012i)(v - 100i)$$. (c) Yes, at 2.2 m east and 0.4 m north.

</details>

**10.** The number 5 is a sum of two squares, $$5 = 2^2 + 1^2$$. So are 13 and 17.

- (a) Write 13 and 17 as sums of two squares.
- (b) Multiply $$2 + i$$ by $$3 + 2i$$, and then by $$3 - 2i$$. What do the results say about 65?
- (c) Write $$1105 = 5 \cdot 13 \cdot 17$$ as a sum of two squares in four different ways.
- (d) A right triangle has whole-number sides, and the longest side is 65. Use $$(8 + i)^2$$ and $$(7 + 4i)^2$$ to find two such triangles.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$13 = 3^2 + 2^2$$ and $$17 = 4^2 + 1^2$$.

(b) $$(2 + i)(3 + 2i) = 6 + 4i + 3i - 2 = 4 + 7i$$, and $$(2 + i)(3 - 2i) = 6 - 4i + 3i + 2 = 8 - i$$. By Step 8 both have $$a^2 + b^2 = 5 \cdot 13$$. So $$65 = 4^2 + 7^2$$ and $$65 = 8^2 + 1^2$$.

{% include figure.html name="ari-circle" caption="The points with whole coordinates on the circle with the radius √65, in the first quarter. The two ways to write 65 give four points, because the two squares may change places." %}

(c) Multiply each result of (b) by $$4 + i$$ and by $$4 - i$$:

$$\begin{aligned} (4 + 7i)(4 + i) &= 9 + 32i & (4 + 7i)(4 - i) &= 23 + 24i \\[4pt] (8 - i)(4 + i) &= 33 + 4i & (8 - i)(4 - i) &= 31 - 12i \end{aligned}$$

So $$1105 = 9^2 + 32^2 = 23^2 + 24^2 = 33^2 + 4^2 = 31^2 + 12^2$$.

(d) Squaring a number squares its $$a^2 + b^2$$. From $$(8 + i)^2 = 63 + 16i$$ follows $$63^2 + 16^2 = 65^2$$, and from $$(7 + 4i)^2 = 33 + 56i$$ follows $$33^2 + 56^2 = 65^2$$. The triangles have the sides 16, 63, 65 and 33, 56, 65.

**Check.** $$81 + 1024 = 1105$$, $$529 + 576 = 1105$$, $$1089 + 16 = 1105$$ and $$961 + 144 = 1105$$. And $$3969 + 256 = 4225$$, $$1089 + 3136 = 4225$$.

**Answer:** (a) $$9 + 4$$ and $$16 + 1$$. (b) $$65 = 16 + 49 = 64 + 1$$. (c) $$9^2 + 32^2$$, $$23^2 + 24^2$$, $$33^2 + 4^2$$ and $$31^2 + 12^2$$. (d) 16, 63, 65 and 33, 56, 65.

</details>

**11.** A product of two complex numbers needs four real multiplications and two additions. For long numbers, or in a chip, a multiplication costs much more than an addition. Carl Friedrich Gauss is credited with a way that needs only three multiplications. For $$(a + bi)(c + di)$$ compute

$$\begin{aligned} &k_1 = c\,(a + b), \\[4pt] &k_2 = a\,(d - c), \\[4pt] &k_3 = b\,(c + d) \end{aligned}$$

- (a) Try it on $$(3 + 2i)(1 - 5i)$$. Combine $$k_1$$, $$k_2$$ and $$k_3$$ to the real and the imaginary part.
- (b) Prove that it always works.
- (c) Count all additions and subtractions. If a multiplication takes M units of time and an addition takes 1 unit, for which M is the new way faster?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$k_1 = 1 \cdot 5 = 5$$, $$k_2 = 3 \cdot (-6) = -18$$ and $$k_3 = 2 \cdot (-4) = -8$$. The product is $$13 - 13i$$. And $$k_1 - k_3 = 13$$, $$k_1 + k_2 = -13$$.

(b) $$k_1 - k_3 = ac + bc - bc - bd = ac - bd$$, which is the real part. $$k_1 + k_2 = ac + bc + ad - ac = ad + bc$$, which is the imaginary part. In each line one product appears twice and cancels.

(c) There are three additions before the multiplications and two after them, so the cost is $$3M + 5$$. The usual way costs $$4M + 2$$. The new way is faster when $$3M + 5 < 4M + 2$$, that is for $$M > 3$$.

**Check.** For $$M = 3$$ both cost 14 units. For $$M = 10$$ it is 35 against 42.

**Answer:** (a) The real part is $$k_1 - k_3 = 13$$ and the imaginary part is $$k_1 + k_2 = -13$$. (b) By multiplying out. (c) For $$M > 3$$.

</details>

**12.** Three short proofs.

- (a) Show that $$z\,\bar{w} + \bar{z}\,w$$ is real for all complex numbers z and w, and that it is twice the real part of $$z\,\bar{w}$$.
- (b) Let f be a polynomial with real coefficients, for example $$f(x) = x^3 - 2x + 5$$. Show that $$f(\bar{z})$$ is the conjugate of $$f(z)$$. What follows when z is a zero of f?
- (c) Show that $$\tfrac{1}{z} + \tfrac{1}{\bar{z}} = \tfrac{2\operatorname{Re} z}{z\,\bar{z}}$$ for z different from 0.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The conjugate of $$z\,\bar{w}$$ is $$\bar{z}\,w$$. So the expression is a number plus its own conjugate, and by Step 6 that is twice its real part.

(b) Conjugates follow sums, products and therefore powers, by Step 5. For a term $$a_k z^k$$ with a real coefficient, the conjugate is $$a_k\,\bar{z}^k$$, because $$\overline{a_k} = a_k$$. Adding all terms gives $$\overline{f(z)} = f(\bar{z})$$.

If $$f(z) = 0$$, then $$f(\bar{z}) = \bar{0} = 0$$. So the conjugate of a zero is a zero as well. The zeros of a real polynomial that are not real always come in mirror pairs. In lesson 7.1 this was seen for quadratics, from the plus and minus of the formula. Now it holds for every degree. Lesson 7.10 builds on it.

(c) $$\tfrac{1}{z} + \tfrac{1}{\bar{z}} = \tfrac{\bar{z} + z}{z\,\bar{z}} = \tfrac{2\operatorname{Re} z}{z\,\bar{z}}$$.

**Check.** (a) With $$z = 4 - 3i$$ and $$w = 1 + 2i$$ of problem 2: $$(-2 - 11i) + (-2 + 11i) = -4 = 2 \cdot (-2)$$. (b) For $$f(x) = x^3 - 2x + 5$$ and $$z = 1 + i$$: $$z^3 = -2 + 2i$$, so $$f(z) = -2 + 2i - 2 - 2i + 5 = 1$$, and $$f(\bar{z})$$ is 1 as well. (c) For $$z = 3 + 4i$$: $$(0.12 - 0.16i) + (0.12 + 0.16i) = 0.24 = \tfrac{6}{25}$$.

**Answer:** (a) A number plus its conjugate is twice the real part. (b) The conjugate of a zero is a zero. (c) Bring the two fractions to the denominator $$z\,\bar{z}$$.

</details>

**13.** How many solutions does each equation have? Give them, or describe them.

- (a) $$z + \bar{z} = 6$$
- (b) $$z + \bar{z} = 6i$$
- (c) $$z\,\bar{z} = 25$$ and $$\operatorname{Re} z = 3$$
- (d) $$z\,\bar{z} = -4$$
- (e) $$z = i\,\bar{z}$$
- (f) $$(2 + i)\,z = (2 + i)\,(5 - 7i)$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$z + \bar{z} = 2x$$, so $$x = 3$$ and y is free. Endlessly many: all numbers $$3 + yi$$.

(b) $$2x = 6i$$ is impossible, because the left side is real. No solution.

(c) $$x = 3$$ and $$9 + y^2 = 25$$, so $$y = 4$$ or $$y = -4$$. Two solutions: $$3 + 4i$$ and $$3 - 4i$$.

(d) $$x^2 + y^2 = -4$$ is impossible for real x and y. No solution. Complex numbers did not make this equation solvable, because it is an equation about two real numbers.

(e) $$x + yi = i\,(x - yi) = y + xi$$. Both parts say $$x = y$$. Endlessly many: all numbers $$x + xi = x\,(1 + i)$$ with a real x.

(f) $$2 + i$$ is not zero, so it may be divided away. One solution: $$5 - 7i$$.

**Check.** (e) with $$z = 2 + 2i$$: $$i\,(2 - 2i) = 2i + 2$$, which is z. (c) $$(3 + 4i)(3 - 4i) = 25$$.

**Answer:** (a) Endlessly many, $$3 + yi$$. (b) None. (c) Two, $$3 \pm 4i$$. (d) None. (e) Endlessly many, $$x\,(1 + i)$$. (f) One, $$5 - 7i$$.

</details>

## In a paper

M. Baudin and R. L. Smith, "A Robust Complex Division in Scilab", arXiv preprint 1210.4539, 2012.

This lesson took division from a puzzle to a routine. Here is a paper of 25 pages about that routine, written for a program that engineers use for calculations. Its introduction says:

> In floating point arithmetic, designing a robust complex division algorithm is surprisingly difficult.

Floating point arithmetic is the way a computer stores numbers: about 16 digits and a power of ten, as in [lesson 1.2](/math/algebra-refresher/powers-roots-scientific-notation/). The power has a limit. The largest number that fits is about $$1.8 \cdot 10^{308}$$, and anything above it is stored as "infinity". The authors begin with the formula of this lesson:

> We all know the equation

$$\frac{a + ib}{c + id} = \frac{ac + bd}{c^2 + d^2} + i\,\frac{bc - ad}{c^2 + d^2}$$

They write i before the letter, and otherwise it is the line from "Where the formula comes from". Then they divide $$1 + i$$ by $$1 + 2^{1023}\,i$$. The number $$2^{1023}$$ is about $$9.0 \cdot 10^{307}$$, so it still fits.

You can rebuild their case with a pocket calculator, where the limit is $$10^{100}$$. Take

$$\frac{1 + i}{1 + 10^{60}\,i}$$

First by hand, with exact powers of ten. The denominator becomes $$1 + 10^{120}$$, and for all practical purposes that is $$10^{120}$$:

$$\begin{aligned} &\frac{(1 + i)(1 - 10^{60}\,i)}{1 + 10^{120}} \\[4pt] &\quad = \frac{(1 + 10^{60}) + (1 - 10^{60})\,i}{1 + 10^{120}} \\[4pt] &\quad \approx 10^{-60} - 10^{-60}\,i \end{aligned}$$

This is a harmless number. Now type $$c^2 + d^2$$ into the calculator. It shows an error, because $$10^{120}$$ is beyond its limit. A computer does something worse. It stores "infinity", divides by it, and returns $$0 + 0i$$ without a word. The paper says of its own case:

> Hence, the result is computed without any significant digit, even though both the input and the output numbers are all representable as double precision floating point numbers.

{% include figure.html name="ari-range" caption="The powers of ten in the pocket calculator's division. The numbers that go in and the numbers that come out fit easily. Only the square on the way does not." %}

The formula is correct, the question is reasonable, and the answer is small. The trouble sits in a number that nobody asked for.

**The repair.** In 1962 Robert L. Smith, the second author, published a way around the square. The paper describes it in one sentence: the numerator and the denominator

> are multiplied by 1 − i(d/c) instead of the usual c − id.

That is allowed, because $$1 - i\tfrac{d}{c}$$ is the conjugate $$c - id$$ divided by the real number c. Any real multiple of the conjugate removes the i just as well. Write $$r = \tfrac{d}{c}$$ and do it:

$$\begin{aligned} (c + di)(1 - ri) &= (c + dr) + (d - cr)\,i = c + dr \\[4pt] (a + bi)(1 - ri) &= (a + br) + (b - ar)\,i \end{aligned}$$

In the first line $$cr = d$$, so the imaginary part is zero. The quotient is

$$\frac{a + br}{c + dr} + \frac{b - ar}{c + dr}\,i$$

and no square appears in it. This version is for the case that c is at least as large as d in size, so that r is at most 1 in size. When d is the larger one, the two change roles. Try it on $$\tfrac{10 + 5i}{4 + 3i}$$. Here $$r = 0.75$$ and $$c + dr = 4 + 2.25 = 6.25$$, so the result is

$$\frac{10 + 3.75}{6.25} + \frac{5 - 7.5}{6.25}\,i = 2.2 - 0.4\,i$$

The conjugate gives the same: $$\tfrac{(10 + 5i)(4 - 3i)}{25} = \tfrac{55 - 10i}{25} = 2.2 - 0.4i$$.

**How often does it matter?** The authors divided many numbers with random signs and random powers of two, over the whole range that a computer can store. The formula with $$c^2 + d^2$$ failed in 49.0% of the cases, and Smith's in 1.29%. Their own improved version failed in 0.04%. Random powers over the whole range are far from everyday numbers, so a result for a plan with 300 marks is safe with either formula. But a program library cannot know what it will be given, and that is why this small piece of arithmetic still got a paper of its own fifty years after Smith.

Take two habits from it. Look at the numbers on the way, and not only at those that go in and come out. And remember that two formulas that are equal on paper need not be equal in a machine.

## In code

Optional. Nothing later depends on it.

The program divides in three ways. The function `exact` uses fractions and rounds only at the end, so it serves as the judge. The function `naive` is the formula of this lesson, and `smith` is the version of 1962. The three hard cases are the first three of the paper's collection.

```python
"""Divide complex numbers in two ways. When does a machine go wrong?"""
import math
from fractions import Fraction


def exact(a, b, c, d):
    """(a + bi) / (c + di) with fractions, rounded only at the end."""
    a, b, c, d = Fraction(a), Fraction(b), Fraction(c), Fraction(d)
    n = c * c + d * d
    return to_float((a * c + b * d) / n), to_float((b * c - a * d) / n)


def to_float(x):
    """The machine number nearest to a fraction, or infinity."""
    try:
        return float(x)
    except OverflowError:
        return math.inf if x > 0 else -math.inf


def naive(a, b, c, d):
    """The school formula: multiply by the conjugate."""
    n = c * c + d * d
    if n == 0:
        return math.nan, math.nan
    return (a * c + b * d) / n, (b * c - a * d) / n


def smith(a, b, c, d):
    """Smith 1962: multiply by 1 - ir instead, with r = d / c."""
    if abs(d) <= abs(c):
        r = d / c
        n = c + d * r
        return (a + b * r) / n, (b - a * r) / n
    r = c / d
    n = c * r + d
    return (a * r + b) / n, (b * r - a) / n


if __name__ == "__main__":
    big, small = 2.0**1023, 2.0**-1023
    cases = (
        ("easy", (6.0, 8.0, 3.0, 2.0)),
        ("case 1", (1.0, 1.0, 1.0, big)),
        ("case 2", (1.0, 1.0, small, small)),
        ("case 3", (big, small, 2.0**677, 2.0**-677)),
    )
    ways = (("exact", exact), ("school", naive), ("Smith", smith))
    for name, numbers in cases:
        for label, way in ways:
            e, f = way(*numbers)
            print(f"{name:7} {label:7} {e:10.2e} {f:+10.2e}i")
            name = ""
```

```text
easy    exact     2.62e+00  +9.23e-01i
        school    2.62e+00  +9.23e-01i
        Smith     2.62e+00  +9.23e-01i
case 1  exact    1.11e-308 -1.11e-308i
        school    0.00e+00  -0.00e+00i
        Smith    1.11e-308 -1.11e-308i
case 2  exact    8.99e+307  +0.00e+00i
        school         nan       +nani
        Smith    8.99e+307  +0.00e+00i
case 3  exact    1.43e+104 -3.65e-304i
        school         nan  -0.00e+00i
        Smith    1.43e+104  +0.00e+00i
```

The easy case is the quotient of Step 4, and all three agree. In case 1 the school formula returns zero, as the paper says. In case 2 the denominator is so small that its square is stored as zero, and the formula has nothing to divide by. The letters `nan` stand for "not a number". Smith's version solves both. In case 3 it gets the real part right and loses the imaginary part, because $$r = 2^{-1354}$$ is too small to be stored. This is the case that led to the paper.

**Your turn.** Repeat the paper's experiment. Draw a, b, c and d as a random sign times 2 to a random whole power from −1074 to 1023. Divide with both functions, and count how often each is wrong by more than a millionth in one of the two parts. Count a case in which even the exact result is too large to be stored as no failure, because no method could store it.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
import random


def wrong(got, right):
    """Off by more than a millionth in one of the two parts."""
    return any(not abs(g - r) <= 1e-6 * abs(r) for g, r in zip(got, right))


random.seed(1)
COUNT = 40000
failed = {naive: 0, smith: 0}
for _ in range(COUNT):
    numbers = [
        random.choice((-1.0, 1.0)) * 2.0 ** random.randint(-1074, 1023)
        for _ in range(4)
    ]
    right = exact(*numbers)
    if any(map(math.isinf, right)):
        continue  # the true result is too large for every method
    for way in failed:
        failed[way] += wrong(way(*numbers), right)
for way, count in failed.items():
    print(f"{way.__name__:6} fails in {100 * count / COUNT:5.2f}% of cases")
```

```text
naive  fails in 48.14% of cases
smith  fails in  1.25% of cases
```

The paper reports 49.0% and 1.29%. The second number agrees with ours within the accuracy of a random count. The first is about one percent of all cases lower here. The paper used another judge, a processor that keeps more digits on the way, and it does not say how results that are too large were counted. They are about 8% of all draws. If you leave them out altogether and divide by the rest, you get 52.2% and 1.35%. If a result of "infinity" for such cases is held against the formula as well, our count rises to about 52%. The message is the same in all versions: every second division fails in one way and about one in eighty in the other.

</details>
