---
title: "Powers, Roots and Scientific Notation"
description: "What an exponent counts, why the rules for powers are forced and not chosen, what zero, negative and fractional exponents must mean, and how scientific notation lets you write and compare numbers from the size of an atom to the distance of the Sun."
level: Beginner
time: 90 min
math: true
prereqs:
  - /math/algebra-refresher/fractions-ratios-percentages/
next:
  - /math/algebra-refresher/expressions/
---

## The problem

A sheet of paper is 0.1 mm thick. Fold it in half and it is 0.2 mm thick. Fold it again: 0.4 mm. Suppose you could go on folding. How thick is the stack after 42 folds?

Most people guess a few metres, perhaps the height of a house. Each fold doubles the thickness, so the answer is 0.1 mm multiplied by 2, forty-two times:

```text
folds    thickness
   0     0.1 mm
  10     102.4 mm            about the width of a hand
  20     104,857.6 mm        about 105 metres
  30     107,374,182.4 mm    about 107 kilometres
  42     439,804,651,110.4 mm
```

The last line is about 440,000 km. The Moon is 384,400 km away.

Two things went wrong here, and this page repairs both. The first is intuition: we are used to things that grow by adding, and repeated multiplying outruns every guess. The second is the number itself. `439,804,651,110.4 mm` is nearly unreadable: you have to count digits to learn whether it is millions or billions. Nobody actually folds paper 42 times. But data sizes, distances, populations and probabilities behave exactly like this, every day.

So: **how do you calculate with repeated multiplication, and how do you write its results so that their size can be seen at a glance?**

## Building the idea

### Step 1: An exponent counts factors

$$2^5$$ is short for 2 × 2 × 2 × 2 × 2, which is 32. The 2 is the **base**. The small raised 5 is the **exponent**, and it counts how many times the base appears as a factor. The whole thing is a **power**: "2 to the power 5", or "2 to the fifth".

That is the entire definition. Every rule on this page comes from counting factors. The paper is $$0.1 \times 2^{42}$$ mm thick, and the first thing to notice is that the exponent is not a factor. $$2^5$$ is not 2 × 5. It is 32, not 10.

### Step 2: Three rules, all from counting

**Multiplying powers of the same base.** $$2^3 \times 2^4$$ is three 2s followed by four 2s:

$$\underbrace{2 \times 2 \times 2}_{3} \times \underbrace{2 \times 2 \times 2 \times 2}_{4} = 2^7$$

Seven factors. The exponents were **added**, because that is how you count two heaps together.

**Dividing.** In $$\frac{2^7}{2^4}$$ four of the seven factors on top cancel against the four below, and three are left: $$2^3$$. The exponents were **subtracted**.

**A power of a power.** $$(2^3)^4$$ is four groups of three 2s: $$3 \times 4 = 12$$ factors, so it is $$2^{12}$$. The exponents were **multiplied**.

One more that you will use constantly: $$(2 \times 5)^3$$ is three 2s and three 5s in some order, so it is $$2^3 \times 5^3$$. A power spreads over a product, and in the same way over a fraction.

Now two things that the counting does **not** give you. Try them with numbers before you believe any rule.

- A power does not spread over a sum. $$(2 + 3)^2 = 25$$, but $$2^2 + 3^2 = 13$$.
- Different bases with different exponents do not combine. $$2^3 \times 3^2 = 72$$, and there is no shorter way to write it with one exponent. (With equal exponents they do, by the rule above. And $$2^3 \times 4^2$$ does, because 4 is itself a power of 2.)

### Step 3: Zero and negative exponents are forced

What should $$2^0$$ mean? "Zero factors of 2" sounds like nothing, so 0 is the obvious guess. Do not guess. Walk down the ladder and watch the pattern.

| Power | $$2^3$$ | $$2^2$$ | $$2^1$$ | $$2^0$$ | $$2^{-1}$$ | $$2^{-2}$$ | $$2^{-3}$$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Value | 8 | 4 | 2 | ? | ? | ? | ? |

Each step to the right lowers the exponent by 1 and **divides the value by 2**. There is only one way to continue: after 2 comes 1, then $$\frac{1}{2}$$, then $$\frac{1}{4}$$, then $$\frac{1}{8}$$.

| Power | $$2^3$$ | $$2^2$$ | $$2^1$$ | $$2^0$$ | $$2^{-1}$$ | $$2^{-2}$$ | $$2^{-3}$$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Value | 8 | 4 | 2 | 1 | $$\frac{1}{2}$$ | $$\frac{1}{4}$$ | $$\frac{1}{8}$$ |

So $$2^0 = 1$$, and a **negative exponent** means "divide instead of multiply": $$2^{-3} = \frac{1}{2^3}$$. It does not make the number negative. $$2^{-3}$$ is a small positive number.

The guess $$2^0 = 0$$ would have broken the first rule of Step 2. That rule says $$2^3 \times 2^0 = 2^{3+0} = 2^3$$, so multiplying by $$2^0$$ must change nothing. The only number that does that is 1.

### Step 4: A root asks the question backwards

A power asks: 3 squared is what? A **root** asks it the other way round: what number, squared, gives 9?

{% include figure.html name="powers-root-squares" caption="The square root of a number is the side of the square that has that number as its area." %}

A square of area 9 has side 3, so the **square root** of 9 is 3, written $$\sqrt{9} = 3$$. A square of area 2 has a side too. It is not a whole number, and not even a fraction, but it is a perfectly good length: $$\sqrt{2} = 1.41421\ldots$$ In the same way a cube of volume 8 has edge 2, so the **cube root** of 8 is 2: $$\sqrt[3]{8} = 2$$.

One point trips people for years, so settle it now. Both 3 and −3 give 9 when squared. But the symbol $$\sqrt{9}$$ means one number only: the one that is not negative. So $$\sqrt{9} = 3$$, while the equation $$x^2 = 9$$ has two solutions, $$x = 3$$ and $$x = -3$$. The symbol is a single answer. The equation is a question with two answers.

Roots spread over products, like powers: $$\sqrt{4 \times 9} = \sqrt{4} \times \sqrt{9} = 6$$. That also helps when only one factor is a square: $$\sqrt{12} = \sqrt{4 \times 3} = \sqrt{4} \times \sqrt{3} = 2\sqrt{3}$$, where $$2\sqrt{3}$$ is short for $$2 \times \sqrt{3}$$. This is what **simplifying a root** means: take out every square, until the number under the root is as small as it can be.

And like powers, roots do **not** spread over sums: $$\sqrt{9 + 16} = \sqrt{25} = 5$$, while $$\sqrt{9} + \sqrt{16} = 7$$.

### Step 5: Fractional exponents are forced too

What could $$9^{1/2}$$ mean? "Half a factor of 9" is nonsense. Use the same method as in Step 3: ask what the rules demand. The power-of-a-power rule says

$$\left(9^{1/2}\right)^2 = 9^{\frac{1}{2} \times 2} = 9^1 = 9$$

So $$9^{1/2}$$ is a number whose square is 9, and that leaves 3 and −3. The same rule decides: $$9^{1/2} = \left(9^{1/4}\right)^2$$ is itself a square, and a square is never negative. So it is the square root: $$9^{1/2} = \sqrt{9} = 3$$. In the same way $$8^{1/3} = \sqrt[3]{8} = 2$$.

Any fraction works. The bottom of the exponent is a root, and the top is a power, in whichever order is easier:

$$8^{2/3} = \left(8^{1/3}\right)^2 = 2^2 = 4$$

Taking the root first keeps the numbers small. The other order gives the same result with more work: $$8^2 = 64$$, and the cube root of 64 is 4.

A root is therefore not a new operation with its own rules. It is a power with a fractional exponent, and for a base that is not negative, every rule of Step 2 applies to it unchanged.

### Step 6: Powers of ten make any number readable

Our way of writing numbers is built on powers of ten, so they are the easiest powers of all: $$10^3$$ is a 1 with three zeros, and $$10^{-3} = 0.001$$, where the 1 sits in the third place after the point.

**Scientific notation** writes a number as a front number that is at least 1 and less than 10, times a power of ten.

$$\begin{aligned} &439{,}804{,}651{,}110.4 \approx 4.4 \times 10^{11} \\[4pt] &0.000\,72 = 7.2 \times 10^{-4} \end{aligned}$$

The first one is also rounded, which is why it has the sign ≈. The notation itself loses nothing: you decide how many digits of the front number you keep.

The exponent says how many places the point was moved: to the left for a large number, to the right for a small one. Moving the point one place to the left divides by 10, and one factor of 10 behind it makes that good again. That is all the exponent does. Now the size is visible at once. The exponent is the **order of magnitude**, and it is the first thing a scientist reads.

{% include figure.html name="powers-of-ten" caption="Lengths in metres. Each tick is ten times the one before it, so equal steps on this line are equal factors, not equal amounts." %}

Calculating is easy too, because the rules of Step 2 do the work. Multiply the front numbers, and add the exponents:

$$(3 \times 10^8) \times (2 \times 10^{-5}) = 6 \times 10^{8 + (-5)} = 6 \times 10^3$$

If the front number leaves the range from 1 to 10, repair it: $$12 \times 10^3 = 1.2 \times 10^4$$.

Adding is where care is needed. Only numbers with the same power of ten can be added by their front numbers, just as fractions needed the same denominator: $$3 \times 10^5 + 2 \times 10^3 = 300 \times 10^3 + 2 \times 10^3 = 302 \times 10^3 = 3.02 \times 10^5$$. A sum of numbers that differ by many orders of magnitude is, for practical purposes, the larger one.

The paper stack is $$10^{-4}$$ m times $$2^{42}$$. Here is a fact worth knowing by heart: $$2^{10} = 1{,}024$$, which is very nearly $$10^3$$. So $$2^{42} = 2^2 \times (2^{10})^4 \approx 4 \times 10^{12}$$, and the stack is about $$4 \times 10^{8}$$ m, or 400,000 km. You can do that in your head, and it is within 10% of the exact value.

## Where the rules come from

Here are the rules for any base a and b and whole-number exponents m and n, each with the count that proves it.

| Rule | Why |
| --- | --- |
| $$a^m \times a^n = a^{m+n}$$ | m factors, then n more |
| $$\dfrac{a^m}{a^n} = a^{m-n}$$ | n of the m factors cancel (a not 0, and m at least n; the other case is "Negative" below) |
| $$(a^m)^n = a^{mn}$$ | n groups of m factors |
| $$(ab)^n = a^n b^n$$ | n factors of a and n of b, reordered |
| $$\left(\dfrac{a}{b}\right)^n = \dfrac{a^n}{b^n}$$ | the same, for a fraction |

The other meanings are not extra definitions. They are the only values that keep these rules true.

**Zero.** By the division rule, $$\frac{a^n}{a^n} = a^{n-n} = a^0$$. And anything divided by itself is 1. So $$a^0 = 1$$, for every a except 0.

**Negative.** $$a^n \times a^{-n} = a^{n-n} = a^0 = 1$$. So $$a^{-n}$$ is the number that multiplies $$a^n$$ to 1, which is its reciprocal: $$a^{-n} = \frac{1}{a^n}$$.

**Fractional.** $$\left(a^{1/n}\right)^n = a^{\frac{1}{n} \times n} = a^1 = a$$. So $$a^{1/n}$$ is a number whose nth power is a, the nth root: $$a^{1/n} = \sqrt[n]{a}$$. Then $$a^{m/n} = \left(\sqrt[n]{a}\right)^m$$.

**Where the rules stop.** For a positive base, all of this works for every exponent. For other bases there are three fences, and a fourth one stands in front of every base. It is better to know where they are than to walk into them.

- **Base 0 with a negative exponent.** $$0^{-1}$$ would be $$\frac{1}{0}$$. There is no such number.
- **Negative base with an even root.** No real number squared gives −4, so $$(-4)^{1/2}$$ has no value among the real numbers. (It is the reason for [complex numbers](/math/), far ahead.) Odd roots are fine: $$(-8)^{1/3} = -2$$.
- **Negative base, power of a power.** $$\left((-3)^2\right)^{1/2} = \sqrt{9} = 3$$, but multiplying the exponents gives $$(-3)^1 = -3$$. With a negative base, multiply exponents only when both are whole numbers.
- **Sums.** No rule turns $$(a + b)^n$$ or $$\sqrt{a + b}$$ into separate pieces. What $$(a + b)^2$$ really is comes in the [next lesson](/math/algebra-refresher/expressions/).

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Unsure whether exponents add or multiply? Write out a small case: $$2^2 \times 2^3$$ is five 2s. Unsure what a strange exponent means? Ask what value keeps the rules true. Unsure about any simplification? Put a number in for each letter on both sides. Use 3 or 5, not 0 or 1, because 0 and 1 hide mistakes: $$1^5 = 1^7$$. Even 2 hides one now and then, because $$2^2$$, 2 × 2 and 2 + 2 are all 4.
</div>

## Worked by hand

### Example 1: Simplifying, and checking the result

Simplify $$\dfrac{(2x^3y)^2 \times x^{-4}}{4y^{-1}}$$.

**Asked.** The same expression in its shortest form: each letter once, no negative exponents.

**Plan.** Remove the bracket first (a power spreads over a product). Then collect each letter with the add and subtract rules.

**Work.**

$$(2x^3y)^2 = 2^2 \times (x^3)^2 \times y^2 = 4x^6y^2$$

Now the top is $$4x^6y^2 \times x^{-4} = 4x^{6-4}y^2 = 4x^2y^2$$. Divide by $$4y^{-1}$$: the 4s cancel, and for y the exponents subtract, $$2 - (-1) = 3$$.

$$\frac{4x^2y^2}{4y^{-1}} = x^2y^3$$

**Close.** Check with numbers. Take x = 2 and y = 3. The result gives $$2^2 \times 3^3 = 4 \times 27 = 108$$. The original gives: $$(2 \times 8 \times 3)^2 = 48^2 = 2{,}304$$, times $$2^{-4} = \frac{1}{16}$$ is 144, divided by $$4 \times 3^{-1} = \frac{4}{3}$$ is $$144 \times \frac{3}{4} = 108$$. They agree. The expression simplifies to $$x^2y^3$$.

A check with numbers does not prove that a simplification is right. It makes a mistake very unlikely to survive, it takes a minute, and it works on every algebra problem you will ever do.

### Example 2: How old is the sunlight?

Light travels at $$3.00 \times 10^8$$ metres per second. The Sun is $$1.50 \times 10^{11}$$ metres away. How long does light take to reach us?

**Asked.** A time, in seconds, and then in minutes so that it means something.

<details class="check" markdown="1">
<summary>Your move: which operation gives a time from a distance and a speed? Use the units to decide, then open.</summary>

Metres divided by metres per second leaves seconds: $$\text{m} \div \frac{\text{m}}{\text{s}} = \text{m} \times \frac{\text{s}}{\text{m}} = \text{s}$$. Multiplying would have given m²/s, which is not a time. So divide the distance by the speed.

</details>

<details class="check" markdown="1">
<summary>Your move: carry out the division, then open.</summary>

Divide the front numbers, subtract the exponents:

$$\begin{aligned} \frac{1.50 \times 10^{11}}{3.00 \times 10^{8}} &= 0.50 \times 10^{11-8} \\[4pt] &= 0.50 \times 10^3 \\[4pt] &= 5.0 \times 10^2 \text{ s} \end{aligned}$$

</details>

**Close.** 500 seconds is 8 minutes and 20 seconds. Check by multiplying back: $$500 \times 3 \times 10^8 = 1.5 \times 10^{11}$$. The sunlight you see left the Sun a little over 8 minutes ago.

### Example 3: The drive that is smaller than its label

You buy a drive labelled "2 TB". Your computer reports its size as 1.82 TB. Is something missing?

Nothing here tells you which rule to use, and the two numbers seem to contradict each other. Here is the plan. Try it before you open the solution.

**Plan.** When two honest numbers disagree, look for a word that the two sides define differently. Here the word is "TB". The maker counts in powers of ten: 1 TB is $$10^{12}$$ bytes. This computer counts in powers of two: its 1 TB is $$2^{40}$$ bytes. How many of the second kind are in $$2 \times 10^{12}$$ bytes?

<details class="check" markdown="1">
<summary>Solution</summary>

**Asked.** Whether $$2 \times 10^{12}$$ bytes, counted in the computer's unit, comes to 1.82.

**Work.** For the maker, "tera" is the usual prefix: $$10^{12}$$. The drive holds $$2 \times 10^{12}$$ bytes. For this computer, one "TB" is $$2^{40}$$ bytes, because memory comes in powers of two. Write that as a power of ten, using $$2^{10} = 1{,}024 = 1.024 \times 10^3$$:

$$2^{40} = (2^{10})^4 = 1.024^4 \times 10^{12}$$

By hand, $$1.024^2 = 1.048576$$, and squaring again gives about 1.0995. So the computer's unit is about $$1.0995 \times 10^{12}$$ bytes, nearly 10% larger than the maker's. Counted in the larger unit, the drive is

$$\frac{2 \times 10^{12}}{1.0995 \times 10^{12}} = \frac{2}{1.0995} \approx 1.819$$

**Close.** That rounds to 1.82, the number on the screen. Nothing is missing: both numbers describe the same $$2 \times 10^{12}$$ bytes. The gap was never 10% for smaller units. At each step from kilo to mega to giga to tera, another factor of 1.024 comes in, so the gap is 2.4%, 4.9%, 7.4% and 10.0%. The official names for the powers of two are kibi, mebi, gibi and tebi (KiB, MiB, GiB, TiB), and many programs now use them.

</details>

## What people get wrong

- **"$$(a + b)^2 = a^2 + b^2$$."** Powers spread over products, not sums. *How to notice:* put in a = 2 and b = 3. The left side is 25 and the right side is 13.
- **"$$-3^2 = 9$$."** The power is taken first, then the minus sign: $$-3^2 = -(3^2) = -9$$. If you mean "minus three, squared", write the bracket: $$(-3)^2 = 9$$. Most calculators and programming languages follow the same order. Spreadsheets do not: there `=-3^2` gives 9. So write the bracket whenever a minus sign and a power meet.
- **"$$2^3 = 6$$."** The exponent counts factors. It is not a factor itself. $$2^3 = 2 \times 2 \times 2 = 8$$.
- **"$$a^0 = 0$$" and "a negative exponent gives a negative number".** $$a^0 = 1$$ and $$2^{-3} = \frac{1}{8}$$. *How to notice:* walk down the ladder of Step 3.
- **"$$\sqrt{x^2} = x$$."** Only when x is not negative. $$\sqrt{(-3)^2} = \sqrt{9} = 3$$, not −3. The root symbol never gives a negative number.
- **"$$\sqrt{a^2 + b^2} = a + b$$."** $$\sqrt{9 + 16} = 5$$, not 7.
- **"$$x^{1/2}$$ is half of x."** It is the square root. $$16^{1/2} = 4$$, and half of 16 is 8.
- **"$$3 \times 10^5 + 2 \times 10^3 = 5 \times 10^8$$."** That is the rule for multiplying, used on a sum. *How to notice:* write the numbers out: 300,000 + 2,000 = 302,000.

## Your turn

Work each problem on paper first, without a calculator unless the problem says otherwise. Close each one with a check.

### Warm-up

**1.** Work out: (a) $$\dfrac{2^5 \times 2^3}{2^6}$$   (b) $$\dfrac{(3^2)^3}{3^4}$$   (c) $$5^0 + 5^{-1}$$

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** Add on top, then subtract: $$2^{5+3-6} = 2^2 = 4$$.

**(b)** $$(3^2)^3 = 3^6$$, and $$3^{6-4} = 3^2 = 9$$.

**(c)** $$5^0 = 1$$ and $$5^{-1} = \frac{1}{5}$$. Together $$\frac{6}{5}$$, which is 1.2.

**Check.** (a) the long way: $$32 \times 8 = 256$$, and $$256 \div 64 = 4$$.

**Answer:** (a) 4, (b) 9, (c) $$\frac{6}{5}$$

</details>

**2.** Simplify $$\dfrac{(3a^2b)^3}{9a^4b^5}$$, and check your result with a = 2 and b = 1.

<details class="check" markdown="1">
<summary>Solution</summary>

The bracket first: $$(3a^2b)^3 = 27a^6b^3$$. Then number by number and letter by letter: $$\frac{27}{9} = 3$$, $$a^{6-4} = a^2$$, and $$b^{3-5} = b^{-2}$$, which belongs below the line.

$$\frac{27a^6b^3}{9a^4b^5} = \frac{3a^2}{b^2}$$

**Check.** With a = 2 and b = 1 the original is $$\frac{12^3}{9 \times 16} = \frac{1{,}728}{144} = 12$$, and the result is $$\frac{3 \times 4}{1} = 12$$. (b = 1 is a weak test of the b part, since every power of 1 is 1. With b = 2 both sides give 3.)

**Answer:** $$\frac{3a^2}{b^2}$$

</details>

**3.** Work out without a calculator: (a) $$27^{2/3}$$   (b) $$16^{-3/4}$$   (c) $$\left(\frac{1}{4}\right)^{-1/2}$$

<details class="check" markdown="1">
<summary>Solution</summary>

Root first, then power, then deal with the sign of the exponent.

**(a)** The cube root of 27 is 3, and $$3^2 = 9$$.

**(b)** The fourth root of 16 is 2, and $$2^3 = 8$$. The minus sign takes the reciprocal: $$\frac{1}{8}$$.

**(c)** The minus sign turns $$\frac{1}{4}$$ upside down, giving 4. The square root of 4 is 2.

**Check.** (b) by the rules: $$16 = 2^4$$, so $$16^{-3/4} = 2^{4 \times (-3/4)} = 2^{-3} = \frac{1}{8}$$.

**Answer:** (a) 9, (b) $$\frac{1}{8}$$, (c) 2

</details>

**4.** Simplify: (a) $$\sqrt{72}$$   (b) $$\sqrt{50} + \sqrt{18}$$

<details class="check" markdown="1">
<summary>Solution</summary>

Look for the largest square number that divides what is under the root, and take its root out.

**(a)** $$72 = 36 \times 2$$, so $$\sqrt{72} = \sqrt{36} \times \sqrt{2} = 6\sqrt{2}$$.

**(b)** $$\sqrt{50} = 5\sqrt{2}$$ and $$\sqrt{18} = 3\sqrt{2}$$. Now both are counts of the same thing, $$\sqrt{2}$$, and counts can be added: $$8\sqrt{2}$$.

**Check.** $$\sqrt{2} \approx 1.414$$, so $$6\sqrt{2} \approx 8.49$$, and $$8.49^2 \approx 72$$. For (b): $$8\sqrt{2} \approx 11.3$$, and $$\sqrt{50} + \sqrt{18} \approx 7.07 + 4.24$$. Note that the answer is *not* $$\sqrt{68} \approx 8.2$$.

**Answer:** (a) $$6\sqrt{2}$$, (b) $$8\sqrt{2}$$

</details>

**5.** (a) Write 0.000 045 3 and 6,020,000 in scientific notation. (b) Work out $$\dfrac{(4 \times 10^5) \times (3 \times 10^{-2})}{6 \times 10^7}$$.

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** In 0.000 045 3 the point moves 5 places to the right to stand after the 4: $$4.53 \times 10^{-5}$$. In 6,020,000 it moves 6 places to the left: $$6.02 \times 10^6$$.

**(b)** Front numbers: $$\frac{4 \times 3}{6} = 2$$. Exponents: $$5 + (-2) - 7 = -4$$.

**Check.** (b) written out: 400,000 × 0.03 = 12,000, and 12,000 ÷ 60,000,000 = 0.0002.

**Answer:** (a) $$4.53 \times 10^{-5}$$ and $$6.02 \times 10^6$$, (b) $$2 \times 10^{-4}$$

</details>

### In the wild

**6.** A bacterium divides in two every 20 minutes. Starting from one cell, with nothing to stop them, about how many cells are there after 8 hours? Estimate in your head with $$2^{10} \approx 10^3$$, then give the exact number.

<details class="check" markdown="1">
<summary>Solution</summary>

**Asked.** A number of cells after 8 hours of doubling.

**Work.** There are 3 doublings per hour, so 24 doublings in 8 hours, and $$2^{24}$$ cells. Split off as many tens as possible: $$2^{24} = 2^4 \times (2^{10})^2 \approx 16 \times (10^3)^2 = 1.6 \times 10^7$$. About 16 million.

Exactly: $$2^{10} = 1{,}024$$, $$2^{20} = 1{,}048{,}576$$, and times 16 is 16,777,216.

**Check.** The estimate is about 5% low, which is what two factors of 1.024 should cost (1.024² ≈ 1.05).

**Answer:** $$2^{24} = 16{,}777{,}216$$, about $$1.7 \times 10^7$$ cells

</details>

**7.** The human genome has about $$3.1 \times 10^9$$ base pairs. Each one can be stored in 2 bits, and a byte is 8 bits. How many megabytes (1 MB = $$10^6$$ bytes) does one genome need?

<details class="check" markdown="1">
<summary>Solution</summary>

**Work.** Bits: $$3.1 \times 10^9 \times 2 = 6.2 \times 10^9$$. Bytes: divide by 8, giving $$0.775 \times 10^9 = 7.75 \times 10^8$$. Megabytes: divide by $$10^6$$, giving $$7.75 \times 10^2$$.

**Check.** Each base pair takes a quarter of a byte, and a quarter of 3.1 billion is 775 million bytes. That is a little more than one old CD holds (about 700 MB), so a genome needs two of them.

**Answer:** about 775 MB

</details>

**8.** A red blood cell is about $$7.5 \times 10^{-6}$$ m across. How many of them, laid side by side, span 1.5 cm?

<details class="check" markdown="1">
<summary>Solution</summary>

**Asked.** "How many fit" is a division. First both lengths need the same unit.

**Work.** 1.5 cm is $$1.5 \times 10^{-2}$$ m.

$$\begin{aligned} \frac{1.5 \times 10^{-2}}{7.5 \times 10^{-6}} &= 0.2 \times 10^{-2-(-6)} \\[4pt] &= 0.2 \times 10^4 \\[4pt] &= 2 \times 10^3 \end{aligned}$$

**Check.** Multiply back: $$2{,}000 \times 7.5 \times 10^{-6} = 15{,}000 \times 10^{-6} = 1.5 \times 10^{-2}$$ m.

**The usual slip** is the sign: −2 − (−6) is +4, not −8. A sanity check catches it: many small things must fit into a large one, so the answer has to be a big number.

**Answer:** 2,000 cells

</details>

**9.** A pizzeria sells a round pizza 28 cm across, and a 40 cm one of the same thickness for 1.8 times the price. Which one gives more pizza for the money, and by how much?

<details class="check" markdown="1">
<summary>Solution</summary>

**Asked.** Compare pizza per unit of money. The amount of pizza is its area.

**Plan.** The area of any shape grows with the **square** of its width, when the shape stays the same. So the ratio of the areas is the square of the ratio of the widths, and the formula for a circle is not even needed.

**Work.** The widths are in the ratio $$\frac{40}{28} = \frac{10}{7}$$. The areas are in the ratio $$\left(\frac{10}{7}\right)^2 = \frac{100}{49} \approx 2.04$$. So the large pizza is 2.04 times as much pizza for 1.8 times the price. Per unit of money that is $$\frac{2.04}{1.8} \approx 1.13$$ times as much.

**Check.** With the circle formula: the radii are 14 and 20, and $$\frac{\pi \times 20^2}{\pi \times 14^2} = \frac{400}{196} \approx 2.04$$. The π cancels, as the plan said it would.

**Answer:** the large one, with about 13% more pizza for each unit of money

</details>

**10.** Light travels $$3.00 \times 10^8$$ m per second, and a year has about $$3.15 \times 10^7$$ seconds. (a) How many metres is a light-year? (b) The nearest star after the Sun is about $$4.0 \times 10^{16}$$ m away. How many light-years is that?

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** Distance is speed times time: $$3.00 \times 3.15 = 9.45$$, and $$10^{8+7} = 10^{15}$$. A light-year is $$9.45 \times 10^{15}$$ m.

**(b)** How many light-years fit:

$$\frac{4.0 \times 10^{16}}{9.45 \times 10^{15}} = \frac{40}{9.45} \approx 4.2$$

**Check.** A light-year is nearly $$10^{16}$$ m, so $$4 \times 10^{16}$$ m must be a little more than 4 of them.

**Answer:** (a) $$9.45 \times 10^{15}$$ m, (b) about 4.2 light-years

</details>

### Stretch

**11.** Find the first line that is wrong, and correct the result.

$$(2x^3)^2 \times x^{-2} \;=\; 2x^6 \times x^{-2} \;=\; 2x^4$$

Then test the claim "it equals $$2x^4$$" twice: once with x = 1 and once with x = 2. What do you learn about choosing test numbers?

<details class="check" markdown="1">
<summary>Solution</summary>

The first step is wrong. The power spreads over *both* factors in the bracket, so the 2 is squared as well: $$(2x^3)^2 = 4x^6$$. The second step is done correctly, on a wrong line. Corrected:

$$(2x^3)^2 \times x^{-2} = 4x^6 \times x^{-2} = 4x^4$$

**Testing.** With x = 1 the original is $$2^2 \times 1 = 4$$ and the claim is 2. The mistake is caught. With x = 2 the original is $$16^2 \times \frac{1}{4} = 64$$ and the claim is $$2 \times 16 = 32$$. Caught again.

Here both tests work. But x = 1 can never catch a wrong *exponent*, because every power of 1 is 1: the false claim "$$4x^5$$" passes the test with x = 1 (it gives 4) and fails with x = 2 (it gives 128, not 64). So test with 3 or 5. Even 2 can be fooled: the false claim "$$2x^5$$" also gives 64 at x = 2, and x = 3 exposes it (486, not 324).

**Answer:** $$4x^4$$

</details>

**12.** Without a calculator: (a) which is larger, $$2^{100}$$ or $$10^{30}$$? (b) How many digits does $$2^{100}$$ have?

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** Use the one fact that links the two bases: $$2^{10} = 1{,}024$$, which is more than $$10^3$$. Raise both sides to the 10th power:

$$2^{100} = (2^{10})^{10} > (10^3)^{10} = 10^{30}$$

So $$2^{100}$$ is larger.

**(b)** $$2^{100} = 1.024^{10} \times 10^{30}$$. The front factor is more than 1. Is it less than 10? Yes, by a wide margin: $$1.024^2 = 1.048576$$, which is less than 1.05, so $$1.024^{10}$$ is less than $$1.05^5$$, and $$1.05^5 \approx 1.28$$. So $$2^{100}$$ lies between $$10^{30}$$ and $$10^{31}$$. Every whole number in that range has 31 digits: one leading digit, followed by 30 more.

**Check.** The exact value is 1,267,650,600,228,229,401,496,703,205,376. Count the groups: 31 digits, and the front factor is 1.27, inside the bound.

**Answer:** (a) $$2^{100}$$, (b) 31 digits

</details>

## In a paper

In 1901 Max Planck published the paper that began quantum physics. To make his formula fit the measured glow of hot bodies, he needed two new constants of nature, and he computed their values from the data:

> h = 6.55 · 10⁻²⁷ erg · sec  and  k = 1.346 · 10⁻¹⁶ erg / grad
>
> the two constants as given by Max Planck, *Ueber das Gesetz der Energieverteilung im Normalspectrum*, Annalen der Physik, 1901

Read the first one. The front number, 6.55, is the part Planck had to measure. The exponent, −27, is the part that makes h strange: written out, it is a decimal point followed by 26 zeros and then 655. Nothing in everyday life is that small, which is why nobody had needed the constant before.

The unit is old. An erg is $$10^{-7}$$ joule, so converting to today's units is one addition of exponents:

$$h = 6.55 \times 10^{-27} \times 10^{-7} \text{ J s} = 6.55 \times 10^{-34} \text{ J s}$$

Since 2019 the value of h is fixed by definition at $$6.62607015 \times 10^{-34}$$ J s. To compare, look at the front numbers only, because the exponents agree: Planck was low by $$\frac{6.626 - 6.55}{6.626} \approx 1.1\%$$. From his k, converted the same way to $$1.346 \times 10^{-23}$$ J per kelvin, the modern $$1.380649 \times 10^{-23}$$ differs by 2.5%. A first measurement of something 27 orders of magnitude below a hand-sized quantity, right to within a few percent.

And the constant can be used at once. Planck's rule says that light of frequency ν comes in packets of energy hν. Green light has a frequency of about $$5.5 \times 10^{14}$$ per second, so one packet carries $$6.63 \times 10^{-34} \times 5.5 \times 10^{14} \approx 3.6 \times 10^{-19}$$ joule. You multiplied two numbers that are 48 orders of magnitude apart, and it took one line.

## In code

Optional. Python writes powers with `**` and understands scientific notation directly: `3e8` is $$3 \times 10^8$$.

```python
import math


def main() -> None:
    thickness_mm = 0.1 * 2**42
    print(f"42 folds: {thickness_mm:,.1f} mm = {thickness_mm / 1e6:,.0f} km")
    print(f"the same in scientific notation: {thickness_mm:.2e} mm")

    print("2**0, 2**-3, 9**0.5, 8**(2/3):", 2**0, 2**-3, 9**0.5, round(8 ** (2 / 3), 9))
    print("-3**2 is", -3**2, "but (-3)**2 is", (-3) ** 2)

    label, unit = 2e12, 2**40            # the drive of Example 3
    print(f"2 TB in the computer's unit: {label / unit:.3f}")
    print("sunlight takes", 1.5e11 / 3e8, "seconds")
    print("digits of 2**100:", len(str(2**100)), "| sqrt(2) =", round(math.sqrt(2), 5))


if __name__ == "__main__":
    main()
```

Integers in Python never overflow, so `2**100` is exact. Use that to answer this: what is the smallest n for which $$2^n$$ is larger than a googol, $$10^{100}$$? Estimate it first with $$2^{10} \approx 10^3$$.

<details class="check" markdown="1">
<summary>Answer</summary>

The estimate: $$10^{100} = (10^3)^{33.3} \approx (2^{10})^{33.3} = 2^{333}$$. A loop that doubles until it passes `10**100` stops at n = 333. The estimate is this good because the small error of 2.4% in each factor of $$2^{10}$$ shifts the exponent only slightly.

</details>
