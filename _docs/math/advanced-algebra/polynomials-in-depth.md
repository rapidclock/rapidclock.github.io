---
title: "Polynomials in Depth"
description: "How to find the zeros of a polynomial of degree 3 or more. You learn to divide one polynomial by another, to read a value and a factor off a division, to list the only fractions that can be zeros, to carry the search through to the last factor, to check a set of zeros against the coefficients, and to close in on a zero that is no fraction."
level: Intermediate
time: 150 min
math: true
prereqs:
  - /math/functions/polynomial-functions/
  - /math/algebra-refresher/quadratics/
  - /math/advanced-algebra/binomial-theorem/
next:
  - /math/advanced-algebra/inequalities-as-tools/
---

## The problem

Lesson 3.6 packed a parcel. The parcel service takes any box whose length plus girth is at most 300 cm. A box with a square end of side s centimetres can then be $$300 - 4s$$ centimetres long, and it holds

$$V(s) = s^2\,(300 - 4s)$$

cubic centimetres. The cube, with $$s = 60$$, holds 216,000 cubic centimetres, which is 216 litres.

Now a customer has goods that fill exactly 216 litres, but they are long: rolls of fabric. The cube is the wrong shape for them. Is there a second box at the limit of the service that holds the same 216 litres?

Set the volume equal to 216,000, bring everything to one side and divide by $$-4$$:

$$\begin{aligned} &s^2\,(300 - 4s) = 216{,}000 \\[4pt] &\Longrightarrow\quad s^3 - 75s^2 + 54{,}000 = 0 \end{aligned}$$

Call the left side $$f(s)$$. Every tool you have so far falls short of this equation.

- The quadratic formula of lesson 1.8 is for degree 2. This equation has degree 3.
- Trying numbers finds $$s = 60$$, because $$216{,}000 - 270{,}000 + 54{,}000 = 0$$. That is the cube, which was known already.
- A graph shows a second crossing near 38. But "near 38" is not a size that cardboard can be cut to, and a graph cannot say whether a third crossing waits outside the picture.

{% include figure.html name="div-volume" caption="The volume of the box against the side of its square end. The level of 216 litres is reached twice: by the cube, and by a longer box with a side near 38 cm." %}

Lesson 3.6 had the idea that helps: a zero is the same thing as a factor. The number 60 is a zero of f, so

$$s^3 - 75s^2 + 54{,}000 = (s - 60) \cdot q(s)$$

with some polynomial q of degree 2. Every other zero of f is a zero of q, and for degree 2 there is a formula. Lesson 3.6 proved that q exists. It did not say how to find it. And this time one zero came for free. Usually none does.

**How do you split a known zero off a polynomial, and how do you find a first zero when nobody hands you one?**

This lesson answers both questions. You will divide polynomials the way you divide numbers, learn what the remainder of such a division means, and get a short list of the only fractions that can be zeros. Step 1 already finds the second box.

## Building the idea

### Step 1: Divide as you divide numbers

Divide 47 by 5. It goes 9 times, and 2 are left over:

$$47 = 5 \cdot 9 + 2$$

The 9 is the quotient and the 2 is the remainder. The remainder is smaller than the divisor, because otherwise the 5 would go once more. That one condition fixes both numbers.

Polynomials can be divided in the same way. For "smaller", read "of lower degree".

> **Division with remainder.** Let f and d be polynomials, and let d not be the zero polynomial. Then there is exactly one pair of polynomials q and r with
>
> $$f(x) = d(x) \cdot q(x) + r(x)$$
>
> where r is zero or has a lower degree than d. The polynomial q is the **quotient**, and r is the **remainder**.

This is no accident. A number written in digits is a polynomial with 10 put in for x: 7,465 is $$7 \cdot 10^3 + 4 \cdot 10^2 + 6 \cdot 10 + 5$$. So the method is the long division of primary school, and it is even a little easier, because nothing is carried from one column to the next. One round has three moves.

1. **Divide** the leading term of what is left by the leading term of d. The result is the next term of the quotient.
2. **Multiply** d by that term.
3. **Subtract** the product from what is left. The leading term cancels, and that is the purpose of the round.

Stop when what is left has a lower degree than d. What is left is then the remainder.

Here is the parcel polynomial divided by $$s - 60$$. The polynomial has no term with s. Write $$0s$$ in its place to hold the column, just as the 0 in 507 holds the place of the tens.

{% include figure.html name="div-long" caption="Long division of the parcel polynomial by s − 60. Each colour is one round. The quotient grows on top, and nothing is left at the bottom." %}

**Round 1.** Divide: $$s^3 \div s = s^2$$. Multiply: $$s^2\,(s - 60) = s^3 - 60s^2$$. Subtract: $$-75s^2 - (-60s^2) = -15s^2$$. Bring down the next term. What is left is $$-15s^2 + 0s$$.

**Round 2.** Divide: $$-15s^2 \div s = -15s$$. Multiply: $$-15s\,(s - 60) = -15s^2 + 900s$$. Subtract: $$0s - 900s = -900s$$. Bring down. What is left is $$-900s + 54{,}000$$.

**Round 3.** Divide: $$-900s \div s = -900$$. Multiply: $$-900\,(s - 60) = -900s + 54{,}000$$. Subtract: nothing is left.

$$s^3 - 75s^2 + 54{,}000 = (s - 60)(s^2 - 15s - 900)$$

Check it with one value, as you check every piece of algebra. At $$s = 0$$ the left side is 54,000 and the right side is $$(-60)(-900) = 54{,}000$$. ✓

Now the quadratic formula finishes the job.

$$\begin{aligned} &s = \frac{15 \pm \sqrt{225 + 3600}}{2} = \frac{15 \pm \sqrt{3825}}{2} \\[4pt] &s \approx 38.42 \quad\text{or}\quad s \approx -23.42 \end{aligned}$$

A side cannot be negative. So there is exactly one more box: a side of 38.4 cm and a length of $$300 - 4 \cdot 38.42 = 146.3$$ cm. Check: $$38.42^2 \cdot 146.32 = 215{,}982$$ cubic centimetres, which is 216 litres to within the rounding of s. ✓

And there is no third box. The polynomial has degree 3 and its three zeros are 60, 38.42 and −23.42. Lesson 3.6 showed that it cannot have more.

### Step 2: A remainder, and the check that catches slips

Most divisions leave something over. Divide $$f(x) = 2x^4 - 3x^3 + x - 5$$ by $$d(x) = x^2 - 2x + 3$$. There is no term with $$x^2$$ in f, so write $$0x^2$$.

**Round 1.** What is left: $$2x^4 - 3x^3 + 0x^2 + x - 5$$. Divide: $$2x^4 \div x^2 = 2x^2$$. Multiply: $$2x^2 \cdot d = 2x^4 - 4x^3 + 6x^2$$. Subtract: $$x^3 - 6x^2 + x - 5$$.

**Round 2.** Divide: $$x^3 \div x^2 = x$$. Multiply: $$x \cdot d = x^3 - 2x^2 + 3x$$. Subtract: $$-4x^2 - 2x - 5$$.

**Round 3.** Divide: $$-4x^2 \div x^2 = -4$$. Multiply: $$-4 \cdot d = -4x^2 + 8x - 12$$. Subtract: $$-10x + 7$$.

What is left has degree 1, and d has degree 2. Stop.

$$\begin{aligned} &2x^4 - 3x^3 + x - 5 \\[4pt] &\quad = (x^2 - 2x + 3)(2x^2 + x - 4) \\[4pt] &\quad {} + (-10x + 7) \end{aligned}$$

Nearly every slip in a long division happens in the subtraction, where a minus meets a minus. A safe habit: change every sign in the row that you subtract, then add.

There are two checks, a quick one and a full one.

- **One value.** At $$x = 1$$: $$f(1) = -5$$, $$d(1) = 2$$, $$q(1) = -1$$ and $$r(1) = -3$$. And $$2 \cdot (-1) + (-3) = -5$$. ✓
- **Multiply back.** $$(x^2 - 2x + 3)(2x^2 + x - 4) = 2x^4 - 3x^3 + 0x^2 + 11x - 12$$. Add the remainder $$-10x + 7$$ and you have $$2x^4 - 3x^3 + x - 5$$. ✓

Three things are worth reading off this division.

- **The degrees.** The degree of q is the degree of f minus the degree of d. Here $$4 - 2 = 2$$.
- **Nothing to do.** If f has a lower degree than d, the quotient is 0 and the remainder is f itself. It is the same with numbers: 3 divided by 5 is 0, remainder 3.
- **A fraction split in two.** Divide both sides by d:

$$\frac{2x^4 - 3x^3 + x - 5}{x^2 - 2x + 3} = 2x^2 + x - 4 + \frac{-10x + 7}{x^2 - 2x + 3}$$

On the right stands a polynomial plus a fraction whose top has a lower degree than its bottom. Such a fraction dies away for large x, as lesson 3.7 showed. So far out, this rational function behaves like $$2x^2 + x - 4$$. Lesson 3.7 split simple fractions in this way by eye. Division does it for every rational function, and lesson 5.11 builds on this form.

### Step 3: The short scheme for a divisor x − c

The divisor $$x - c$$ comes up more often than any other, because that is how a zero is split off. For this divisor, the long division shrinks to one line of arithmetic.

Look at the parcel division again. The powers of s only marked the columns. In numbers, this happened: the 1 came down. Then $$-75 + 60 \cdot 1 = -15$$. Then $$0 + 60 \cdot (-15) = -900$$. Then $$54{,}000 + 60 \cdot (-900) = 0$$. Every number of the result is the coefficient above it plus 60 times the result to its left.

{% include figure.html name="div-scheme" caption="The short scheme for the division by s − 60. Bring the first coefficient down. Then work to the right: multiply by 60, write the product one column further on, and add." %}

> **The scheme.** To divide $$a_nx^n + \dots + a_1x + a_0$$ by $$x - c$$, write the coefficients in a row, with a 0 for every missing power. Bring $$a_n$$ down. Then repeat: multiply the last number of the bottom row by c and add the product to the next coefficient. The last number of the bottom row is the remainder. The numbers before it are the coefficients of the quotient, whose degree is one lower than that of f.

Why is this right? Write the quotient with unknown coefficients and multiply out. For degree 3:

$$\begin{aligned} &(x - c)(b_2x^2 + b_1x + b_0) + R \\[4pt] &\quad = b_2x^3 + (b_1 - cb_2)\,x^2 + (b_0 - cb_1)\,x \\[4pt] &\quad {} + (R - cb_0) \end{aligned}$$

This has to equal $$a_3x^3 + a_2x^2 + a_1x + a_0$$ for every x, so the coefficients agree one by one. Why must they? Subtract one side from the other. If two coefficients differed, a polynomial of degree 3 or less would be left over that is 0 for every x. But lesson 3.6 showed that a polynomial of degree n has at most n zeros. So nothing is left over:

$$\begin{aligned} &b_2 = a_3 \\[4pt] &b_1 = a_2 + cb_2 \\[4pt] &b_0 = a_1 + cb_1 \\[4pt] &R = a_0 + cb_0 \end{aligned}$$

Those four equations are the scheme, read from left to right.

Here is a second run, with a negative c and a missing power. Divide $$x^3 + 4x^2 - 5$$ by $$x + 2$$. The divisor is $$x - (-2)$$, so $$c = -2$$.

| c = −2 | $$x^3$$ | $$x^2$$ | $$x$$ | 1 |
| --- | --- | --- | --- | --- |
| coefficients | 1 | 4 | 0 | −5 |
| c times the sum to the left | | −2 | −4 | 8 |
| sum | 1 | 2 | −4 | 3 |

The quotient is $$x^2 + 2x - 4$$ and the remainder is 3. Check at $$x = 0$$: the left side is −5, and $$2 \cdot (-4) + 3 = -5$$. ✓

<div class="callout callout-warn" markdown="1">
**Two things to watch.** The number c is the one that makes the divisor zero. For $$x + 2$$ it is −2, not 2. And the scheme is for divisors of the form $$x - c$$ only. For $$x^2 + 1$$ or any other divisor, use the long division.
</div>

The scheme has several names: synthetic division, Ruffini's rule and Horner's scheme. Paolo Ruffini's method was published in 1804, and a paper by William Horner was read to the Royal Society in 1819. The Chinese mathematician Qin Jiushao had used the same arithmetic about 600 years before them.

### Step 4: The remainder is a value

Divide f by $$x - c$$. The remainder must have a lower degree than the divisor, which has degree 1. So the remainder is a plain number R:

$$f(x) = (x - c) \cdot q(x) + R$$

This holds for every x. Put $$x = c$$. The bracket becomes 0 and takes the quotient with it: $$f(c) = 0 \cdot q(c) + R = R$$.

> **Remainder theorem.** The remainder of f on division by $$x - c$$ is the value $$f(c)$$.
>
> **Factor theorem.** $$x - c$$ is a factor of f exactly when $$f(c) = 0$$.

The factor theorem is the case $$R = 0$$, read in both directions. If $$f(c) = 0$$, the remainder is 0 and $$f(x) = (x - c) \cdot q(x)$$. If $$f(x) = (x - c) \cdot q(x)$$, then putting in c gives 0. Lesson 3.6 reached the same theorem by another route. The new thing is that the factor now comes with its partner q, worked out.

So the scheme does two jobs in one pass. Its last number is the value $$f(c)$$. And if that value is 0, the numbers before it are the quotient, ready for the next step.

Try it on the parcel polynomial with $$c = 50$$.

| c = 50 | $$s^3$$ | $$s^2$$ | $$s$$ | 1 |
| --- | --- | --- | --- | --- |
| coefficients | 1 | −75 | 0 | 54,000 |
| c times the sum to the left | | 50 | −1250 | −62,500 |
| sum | 1 | −25 | −1250 | −8500 |

So $$f(50) = -8500$$. The direct way agrees: $$125{,}000 - 187{,}500 + 54{,}000 = -8500$$. ✓ The setting agrees as well. The polynomial f was made from the volume by $$f(s) = \frac{216{,}000 - V(s)}{4}$$, and the box with $$s = 50$$ holds 250,000 cubic centimetres: $$\frac{216{,}000 - 250{,}000}{4} = -8500$$. ✓

The scheme needed three multiplications. It is the cheapest way to work out a value of a polynomial by hand, and the optional program of lesson 3.6 used the same arithmetic.

The theorem also works backwards: a value that is easy to see tells you a remainder without any division. The remainder of $$x^{50} + 1$$ on division by $$x + 1$$ is $$(-1)^{50} + 1 = 2$$.

### Step 5: Only a few fractions can be zeros

Now the harder half of the question. Nobody hands you a zero of

$$f(x) = 2x^3 - 3x^2 - 11x + 6$$

There are infinitely many numbers to try. One fact cuts them down to twelve.

> **Rational zeros.** Let f have whole-number coefficients, with the leading coefficient $$a_n$$ and the constant term $$a_0$$ both different from 0. If a fraction $$\frac{p}{q}$$ in lowest terms is a zero of f, then p divides $$a_0$$ and q divides $$a_n$$.

Here is the reason, for degree 3. Suppose that $$\frac{p}{q}$$ is a zero:

$$a_3\,\frac{p^3}{q^3} + a_2\,\frac{p^2}{q^2} + a_1\,\frac{p}{q} + a_0 = 0$$

Multiply by $$q^3$$. Every term is then a whole number:

$$a_3p^3 + a_2p^2q + a_1pq^2 + a_0q^3 = 0$$

The first three terms contain the factor p. The fourth term is minus their sum, so $$a_0q^3$$ is a multiple of p as well. The fraction is in lowest terms: p shares no prime factor with q, so none of p can hide in $$q^3$$. All of p must sit in $$a_0$$. The same argument from the other end: the last three terms contain the factor q, so $$a_3p^3$$ is a multiple of q, and q must divide $$a_3$$.

For the polynomial above, p divides 6 and q divides 2. That leaves

$$\pm 1 \qquad \pm 2 \qquad \pm 3 \qquad \pm 6 \qquad \pm\tfrac{1}{2} \qquad \pm\tfrac{3}{2}$$

Start with the cheapest tests. The value at 1 is the sum of the coefficients: $$f(1) = 2 - 3 - 11 + 6 = -6$$. The value at −1 is the sum with every second sign changed: $$f(-1) = -2 - 3 + 11 + 6 = 12$$. Then $$f(2) = 16 - 12 - 22 + 6 = -12$$ and $$f(-2) = -16 - 12 + 22 + 6 = 0$$. There is the first zero. Split it off:

| c = −2 | $$x^3$$ | $$x^2$$ | $$x$$ | 1 |
| --- | --- | --- | --- | --- |
| coefficients | 2 | −3 | −11 | 6 |
| c times the sum to the left | | −4 | 14 | −6 |
| sum | 2 | −7 | 3 | 0 |

$$\begin{aligned} &2x^3 - 3x^2 - 11x + 6 \\[4pt] &\quad = (x + 2)(2x^2 - 7x + 3) \\[4pt] &\quad = (x + 2)(2x - 1)(x - 3) \end{aligned}$$

The zeros are −2, $$\frac{1}{2}$$ and 3, and all three are on the list.

{% include figure.html name="div-candidates" caption="The candidates for a zero of 2x³ − 3x² − 11x + 6, marked on the axis. Ten of the twelve are in the picture, and 6 and −6 lie outside it. The curve passes through three of them. It cannot cross the axis at any other fraction." %}

The values you compute on the way are not wasted. Here $$f(-1) = 12$$ and $$f(1) = -6$$: the curve is above the axis at −1 and below it at 1, so it crosses in between. The only candidates between −1 and 1 are $$\pm\frac{1}{2}$$. A change of sign tells you where to test next.

<div class="callout callout-warn" markdown="1">
**What the list does not say.** It is a list of suspects. It does not promise that any of them is a zero. And it needs whole-number coefficients. If the equation has fractions or decimals, multiply through first: $$x^2 - 0.5x - 0.5 = 0$$ becomes $$2x^2 - x - 1 = 0$$. If the constant term is 0, then 0 is itself a zero. Take the factor x out first and list the candidates for what is left: $$x^3 - 4x = x\,(x^2 - 4)$$.
</div>

One special case is worth a line of its own. If the leading coefficient is 1, then q must be 1, and **every rational zero is a whole number that divides the constant term**. Take $$x^2 - 2$$. Its candidates are ±1 and ±2, and the values there are −1, −1, 2 and 2. None is 0. But $$\sqrt{2}$$ is a zero of $$x^2 - 2$$. So $$\sqrt{2}$$ is no fraction. Lesson 2.7 needed a proof by contradiction for this. Here it takes two tests, and problem 11 does the same for other roots.

### Step 6: The whole method

{% include figure.html name="div-method" caption="The search for the zeros of a polynomial with whole-number coefficients. Each zero that is found lowers the degree by one, until a quadratic is left or no candidate works." %}

Follow the chart with $$f(x) = x^4 - 2x^3 + 2x^2 - 2x + 1$$.

1. **List.** The leading coefficient and the constant term are both 1. The candidates are 1 and −1.
2. **Test.** The sum of the coefficients is $$1 - 2 + 2 - 2 + 1 = 0$$. So 1 is a zero. The scheme with $$c = 1$$ turns the row 1, −2, 2, −2, 1 into 1, −1, 1, −1, 0. The quotient is $$x^3 - x^2 + x - 1$$.
3. **Test the same number again**, now on the quotient. Its coefficients add up to $$1 - 1 + 1 - 1 = 0$$. So 1 is a zero a second time. The scheme turns 1, −1, 1, −1 into 1, 0, 1, 0. The quotient is $$x^2 + 1$$.
4. **Finish.** $$x^2 + 1$$ is at least 1 for every real x. It has no zero.

$$x^4 - 2x^3 + 2x^2 - 2x + 1 = (x - 1)^2\,(x^2 + 1)$$

The only real zero is 1. It has multiplicity 2, so the graph touches the axis there and does not cross it, as lesson 3.6 explained.

Four habits make the method safe.

- **Test a zero again.** A zero can occur twice or more, and the list of candidates does not show that. Keep testing the same number on each new quotient until it fails.
- **Go on with the quotient,** never with the original polynomial. The zeros that are split off are gone from it, the numbers are smaller, and its constant term often has fewer divisors.
- **Leave a quadratic without zeros as it is.** Over the real numbers, every polynomial splits into factors of degree 1 and factors of degree 2 that have no real zero. The proof needs Stage 7, where $$x^2 + 1$$ gets two zeros of a new kind. Count those too, and list every zero as often as its multiplicity says. Then a polynomial of degree n has exactly n zeros.
- **Count the degrees at the end.** The degrees of the factors add up to the degree of f. Here $$1 + 1 + 2 = 4$$.

A zero that is a fraction gives a factor with a number in front. The scheme with $$c = \frac{1}{2}$$ turns 2, −3, −11, 6 into 2, −2, −12, 0. So $$f(x) = \left(x - \tfrac{1}{2}\right)(2x^2 - 2x - 12)$$. Move a factor 2 from the second bracket into the first to get whole numbers: $$f(x) = (2x - 1)(x^2 - x - 6)$$.

When no candidate works, the polynomial has no rational zero. It can still have zeros. Step 8 deals with them.

### Step 7: The coefficients know the zeros

Multiply three brackets out.

$$\begin{aligned} &(x - r_1)(x - r_2)(x - r_3) \\[4pt] &\quad = x^3 - (r_1 + r_2 + r_3)\,x^2 \\[4pt] &\quad {} + (r_1r_2 + r_1r_3 + r_2r_3)\,x - r_1r_2r_3 \end{aligned}$$

As in lesson 5.8, take one item from each bracket: the x or the number. Take the number from one bracket and x from the other two, and you get the three terms $$-r_1x^2$$, $$-r_2x^2$$ and $$-r_3x^2$$. Take numbers from two brackets and you get the three products of pairs. Take all three numbers and you get $$-r_1r_2r_3$$.

A polynomial $$ax^3 + bx^2 + cx + d$$ with the zeros $$r_1$$, $$r_2$$, $$r_3$$ is a times that product. Compare the coefficients.

> **Zeros and coefficients.** If $$ax^3 + bx^2 + cx + d$$ has the zeros $$r_1$$, $$r_2$$ and $$r_3$$, each listed as often as its multiplicity says, then
>
> $$\begin{aligned} &r_1 + r_2 + r_3 = -\frac{b}{a} \\[4pt] &r_1r_2 + r_1r_3 + r_2r_3 = \frac{c}{a} \\[4pt] &r_1r_2r_3 = -\frac{d}{a} \end{aligned}$$
>
> For a quadratic $$ax^2 + bx + c$$, the sum of the two zeros is $$-\frac{b}{a}$$ and their product is $$\frac{c}{a}$$. For any degree n, the sum of the zeros is $$-\frac{a_{n-1}}{a_n}$$ and their product is $$(-1)^n\,\frac{a_0}{a_n}$$.

These are Vieta's formulas, named after François Viète, who lived from 1540 to 1603. Lesson 1.8 used the quadratic case as a check.

Try them on the two cubics of this lesson.

- $$2x^3 - 3x^2 - 11x + 6$$ has the zeros −2, $$\frac{1}{2}$$ and 3. Their sum is $$\frac{3}{2}$$, and $$-\frac{b}{a} = \frac{3}{2}$$. ✓ The pairs give $$-1 - 6 + \frac{3}{2} = -\frac{11}{2}$$, and $$\frac{c}{a} = -\frac{11}{2}$$. ✓ The product is −3, and $$-\frac{d}{a} = -3$$. ✓
- The parcel polynomial $$s^3 - 75s^2 + 54{,}000$$ has the zero 60 and the two zeros of $$s^2 - 15s - 900$$, whose sum is 15 and whose product is −900. The sum of all three is $$60 + 15 = 75$$. ✓ The product is $$60 \cdot (-900) = -54{,}000$$. ✓ And the pairs give $$60 \cdot 15 - 900 = 0$$, which is why the polynomial has no term with s. ✓

The formulas earn their place in three ways.

- **A check without substitution.** Putting 38.42 into a cubic is slow and leaves rounding behind. Adding three zeros is quick.
- **The last zero for free.** If −2 and 3 are known zeros of the first cubic, the third is $$\frac{3}{2} - (-2) - 3 = \frac{1}{2}$$.
- **Facts about the zeros without finding them.** The sum of the squares of the zeros is $$(r_1 + r_2 + r_3)^2 - 2\,(r_1r_2 + r_1r_3 + r_2r_3)$$. For the first cubic that is $$\frac{9}{4} + 11 = \frac{53}{4}$$. And indeed $$4 + \frac{1}{4} + 9 = \frac{53}{4}$$.

<div class="callout callout-warn" markdown="1">
**The formulas count every zero,** also the zeros of the new kind that Stage 7 brings. $$x^3 - 1 = (x - 1)(x^2 + x + 1)$$ has one real zero, the number 1, because the quadratic factor has none. The formula says that the sum of the zeros is 0, not 1. Use the formulas as a check only when you hold as many real zeros as the degree says.
</div>

### Step 8: A zero that is no fraction

Take $$f(x) = x^3 - 2x - 5$$. Its candidates are ±1 and ±5, and the values are $$f(1) = -6$$, $$f(-1) = -4$$, $$f(5) = 110$$ and $$f(-5) = -120$$. None is 0. The polynomial has no rational zero.

It has a zero all the same. $$f(2) = -1$$ and $$f(3) = 16$$. The graph of a polynomial is an unbroken curve, as lesson 3.6 said. Below the axis at 2 and above it at 3, it has to cross somewhere in between.

> **Change of sign.** If $$f(a)$$ and $$f(b)$$ have opposite signs, then f has a zero between a and b.

Now close in. Take the middle of the stretch, work out the value there, and keep the half whose ends have opposite signs.

| Step | Middle m | $$f(m)$$ | The zero lies between |
| --- | --- | --- | --- |
| | | | 2 and 3 |
| 1 | 2.5 | 5.625 | 2 and 2.5 |
| 2 | 2.25 | 1.891 | 2 and 2.25 |
| 3 | 2.125 | 0.346 | 2 and 2.125 |
| 4 | 2.0625 | −0.351 | 2.0625 and 2.125 |
| 5 | 2.09375 | −0.009 | 2.09375 and 2.125 |

Every step halves the stretch. After k steps it is $$\frac{1}{2^k}$$ as wide as at the start. Five steps give $$\frac{1}{32}$$, about 0.03. Ten steps give $$\frac{1}{1024}$$, about a thousandth: the zero is then boxed in between 2.0937 and 2.0948. Whether it rounds to 2.094 or to 2.095 is still open, because that stretch reaches across 2.0945. A stretch can straddle a rounding border however narrow it is.

The honest way to state the result is the middle of the last stretch, plus or minus half its width. After five steps: $$x = 2.109 \pm 0.016$$.

The method is slow. But it cannot fail, and it tells you at every step how far off you can be. Few methods do both. Isaac Newton used this very equation, in a tract written in 1669, to show a faster way. It needs the tools of Stage 9.

Two practical points.

- **Work out the values with the scheme.** For $$f(2.5)$$, the row 1, 0, −2, −5 becomes 1, 2.5, 4.25, 5.625.
- **Where to look.** The setting usually gives the range, like a side between 0 and 75 cm. Far out, the leading term decides the sign. In between, the values at whole numbers show where the sign changes. But a table of signs can miss zeros: two zeros between neighbouring test values leave no change of sign, and neither does a zero where the graph only touches the axis. Problem 10 shows such a case.

## Why it works

**Why the division always ends, with one answer only.** Each round removes the leading term of what is left, so the degree goes down at least by one in every round. It cannot go down for ever. The division stops when the degree is below that of d. And there is only one possible result. Suppose that $$f = d \cdot q_1 + r_1$$ and $$f = d \cdot q_2 + r_2$$. Subtract: $$d \cdot (q_1 - q_2) = r_2 - r_1$$. The right side has a lower degree than d. The left side is a multiple of d, and a multiple of d that is not zero has at least the degree of d. So both sides are zero: $$q_1 = q_2$$ and $$r_1 = r_2$$.

**Why the remainder is a value.** $$f(x) = (x - c) \cdot q(x) + R$$ holds for every x, so it holds for $$x = c$$, where the first part vanishes.

**Why only a few fractions qualify.** Put $$\frac{p}{q}$$ in, multiply by $$q^n$$, and every term is a whole number. All terms but the last contain p. All terms but the first contain q. So p must divide $$a_0q^n$$ and q must divide $$a_np^n$$, and because p and q share no prime factor, p divides $$a_0$$ and q divides $$a_n$$. The argument rests on the fact that a whole number splits into primes in one way only.

**Why the coefficients know the zeros.** A polynomial with n zeros is $$a_n$$ times a product of n brackets $$(x - r)$$. Multiplying out means picking x or $$-r$$ from each bracket. The term with $$x^{n-1}$$ arises when exactly one bracket gives its number: once for each zero. The constant term arises when every bracket gives its number: the product of all the zeros, with n minus signs.

**Why a change of sign traps a zero.** This one is not finished here. It rests on the fact that the real numbers have no gaps. Among the fractions alone it would be false: $$x^2 - 2$$ changes its sign between 1 and 2 and has no zero that is a fraction. Stage 8 says exactly what "unbroken" means and proves the statement. Until then it is used as lesson 3.6 used it.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** One round of division is: divide the leading terms, multiply back, subtract. Put $$x = c$$ into $$f(x) = (x - c) \cdot q(x) + R$$ and you have the remainder theorem and the factor theorem. Put in $$\frac{p}{q}$$ and clear the fractions, and you have the list of candidates. Multiply the brackets $$(x - r)$$ out, and you have the link between zeros and coefficients. If you forget the scheme, compare the coefficients of $$(x - c)(b_2x^2 + b_1x + b_0) + R$$ with those of f.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The rate behind a statement

A grandmother pays 1,000 dollars into a fund for her grandson at the start of each of three years. At the end of the third year the statement shows 3,641 dollars. The fund paid the same rate every year and added the interest once a year. The statement does not name the rate.

**Asked.** The yearly rate, and whether more than one rate fits the statement.

**Plan.** Write x for the yearly growth factor, which is 1 plus the rate. Each deposit is multiplied by x once for every year it stays. That gives a polynomial equation for x. Box the zero in with common sense first. Then list only the candidates inside the box.

**Work.** The first deposit stays three years and grows to $$1000x^3$$. The second grows to $$1000x^2$$, the third to $$1000x$$.

$$f(x) = 1000x^3 + 1000x^2 + 1000x - 3641 = 0$$

Without interest, $$x = 1$$ and $$f(1) = -641$$. That is too little, so x is above 1. At 20%, $$x = 1.2$$ and $$f(1.2) = 1728 + 1440 + 1200 - 3641 = 727$$. That is too much. The zero lies between 1 and 1.2.

Now the candidates $$\frac{p}{q}$$. The constant term is $$3641 = 11 \cdot 331$$, and 331 is a prime. So p is 1, 11, 331 or 3641. And q divides 1000. Which of these fractions lie between 1 and 1.2?

- $$p = 1$$ would need a q below 1. There is none.
- $$p = 11$$ needs a q between 9.2 and 11. The only divisor of 1000 in that range is 10.
- $$p = 331$$ needs a q between 276 and 331. The divisors of 1000 nearest to that are 250 and 500. There is none.
- $$p = 3641$$ needs a q above 3000. There is none.

One candidate is left: $$\frac{11}{10}$$. The full list has 128 entries, and the box has removed 127 of them.

| c = 1.1 | $$x^3$$ | $$x^2$$ | $$x$$ | 1 |
| --- | --- | --- | --- | --- |
| coefficients | 1000 | 1000 | 1000 | −3641 |
| c times the sum to the left | | 1100 | 2310 | 3641 |
| sum | 1000 | 2100 | 3310 | 0 |

The remainder is 0. So $$x = 1.1$$ is a zero, and the rate is 10%.

Is it the only one? The quotient is $$1000x^2 + 2100x + 3310$$. Its discriminant is $$2100^2 - 4 \cdot 1000 \cdot 3310 = -8{,}830{,}000$$. That is negative, so the quotient has no zero.

**Close.** Check forwards: $$1000 \cdot 1.331 + 1000 \cdot 1.21 + 1000 \cdot 1.1 = 1331 + 1210 + 1100 = 3641$$. ✓ Check the size: the three deposits stood for $$3 + 2 + 1 = 6$$ years in all. Interest of 641 dollars on 1,000 dollars over 6 years is 10.7% a year without interest on interest. With it, a little less is enough. ✓

**Answer:** the rate is exactly 10% a year, and no other rate fits the statement.

### Example 2: Where a polynomial is negative

Lesson 1.5 solved inequalities of degree 1, and lesson 3.6 read the sign of a polynomial off its factors. Here the factors have to be found first.

**Asked.** All x with $$x^4 - 3x^3 - 3x^2 + 11x - 6 < 0$$.

**Plan.** Factor the left side completely with the method of Step 6. Then read the sign on each piece between the zeros.

**Work.**

<details class="check" markdown="1">
<summary>Your move: list the candidates and find one zero. Then open.</summary>

The leading coefficient is 1, so the candidates are the whole numbers that divide 6: ±1, ±2, ±3 and ±6. The sum of the coefficients is $$1 - 3 - 3 + 11 - 6 = 0$$. So 1 is a zero.

</details>

<details class="check" markdown="1">
<summary>Your move: split the zero off with the scheme, and test the same number on the quotient. Then open.</summary>

The scheme with $$c = 1$$ turns the row 1, −3, −3, 11, −6 into 1, −2, −5, 6, 0. The quotient is $$x^3 - 2x^2 - 5x + 6$$. Its coefficients add up to $$1 - 2 - 5 + 6 = 0$$, so 1 is a zero again. The scheme turns 1, −2, −5, 6 into 1, −1, −6, 0. The new quotient is $$x^2 - x - 6$$.

</details>

<details class="check" markdown="1">
<summary>Your move: finish the factoring and check it against the coefficients. Then open.</summary>

$$x^2 - x - 6 = (x - 3)(x + 2)$$. So

$$\begin{aligned} &x^4 - 3x^3 - 3x^2 + 11x - 6 \\[4pt] &\quad = (x - 1)^2\,(x + 2)(x - 3) \end{aligned}$$

The zeros are 1, 1, −2 and 3. Their sum is 3, and $$-\frac{a_3}{a_4} = 3$$. ✓ Their product is −6, and for the even degree 4 that should be $$+\frac{a_0}{a_4} = -6$$. ✓ The degrees add up: $$2 + 1 + 1 = 4$$. ✓

</details>

<details class="check" markdown="1">
<summary>Your move: read off where the polynomial is negative. Mind the zero at 1. Then open.</summary>

The factor $$(x - 1)^2$$ is never negative. Wherever x is not 1, the polynomial has the sign of $$(x + 2)(x - 3)$$, and that product is negative exactly between −2 and 3. At $$x = 1$$ the polynomial is 0, and 0 is not below 0.

</details>

**Close.** Test one value on each piece: $$f(-3) = 96$$, $$f(0) = -6$$, $$f(2) = -4$$ and $$f(4) = 54$$. The signs are plus, minus, minus, plus. ✓

**Answer:** $$-2 < x < 3$$ without the number 1. In two pieces: $$-2 < x < 1$$ or $$1 < x < 3$$.

### Example 3: A box of 200 litres

Off the happy path. The customer now needs boxes that hold exactly 200 litres, again at the limit of the parcel service. The cutting machine is good to half a millimetre. Which sides of the square end are possible?

Here is the plan. Work it before you open the solution.

**Asked.** Every side s between 0 and 75 cm with $$V(s) = 200{,}000$$, each to within 0.05 cm.

**Plan.** The equation $$s^2\,(300 - 4s) = 200{,}000$$ becomes $$s^3 - 75s^2 + 50{,}000 = 0$$. Search for rational zeros. If there are none, do not stop: look for changes of sign and close in.

<details class="check" markdown="1">
<summary>Solution</summary>

**Work.** Write $$f(s) = s^3 - 75s^2 + 50{,}000$$. The leading coefficient is 1, so a rational zero is a whole number that divides $$50{,}000 = 2^4 \cdot 5^5$$. The divisors between 0 and 75 are 1, 2, 4, 5, 8, 10, 16, 20, 25, 40 and 50. For s up to 25, the term $$75s^2$$ is at most 46,875, which is less than 50,000, so f is positive there. That leaves 40 and 50:

$$\begin{aligned} f(40) &= 64{,}000 - 120{,}000 + 50{,}000 = -6000 \\[4pt] f(50) &= 125{,}000 - 187{,}500 + 50{,}000 = -12{,}500 \end{aligned}$$

No candidate is a zero.

**The wrong turn.** "No candidate works, so no box holds exactly 200 litres." The list of candidates covers fractions only. The values say more. f is positive at 25 and negative at 40, so the unbroken curve crosses the axis in between. The setting says the same: the volume climbs from 0 to 250 litres at $$s = 50$$ and falls back to 0 at $$s = 75$$. It passes 200 litres on the way up and again on the way down.

*How to notice:* before you write "no solution", ask what the graph does. A change of sign proves a zero, whatever the list of candidates says.

**The first zero.** Values at whole numbers narrow it down: $$f(35) = 42{,}875 - 91{,}875 + 50{,}000 = 1000$$ and $$f(36) = 46{,}656 - 97{,}200 + 50{,}000 = -544$$. The zero lies between 35 and 36. Now halve.

| Step | Middle m | $$f(m)$$ | The zero lies between |
| --- | --- | --- | --- |
| 1 | 35.5 | 220.1 | 35.5 and 36 |
| 2 | 35.75 | −164.0 | 35.5 and 35.75 |
| 3 | 35.625 | 27.6 | 35.625 and 35.75 |
| 4 | 35.6875 | −68.3 | 35.625 and 35.6875 |
| 5 | 35.65625 | −20.4 | 35.625 and 35.65625 |

{% include figure.html name="div-bisect" caption="Closing in on the zero between 35 and 36. Each row is the stretch that must hold the zero, and the tick is its middle, where the next value is worked out. After five steps the stretch is 1/32 cm wide." %}

The middle of the last stretch is 35.64, and the zero is at most 0.016 away from it. That is within the 0.05 cm asked for: $$s = 35.64 \pm 0.02$$.

**The second zero.** $$f(61) = -2094$$ and $$f(62) = 28$$. Five halvings of the stretch from 61 to 62 give the middles 61.5, 61.75, 61.875, 61.9375 and 61.96875. The values there are −1060.4, −523.1, −249.3, −111.1 and −41.6: all negative, so each time the right half is kept. The zero lies between 61.96875 and 62: $$s = 61.98 \pm 0.02$$.

**The third zero.** The three zeros add up to 75. So the third is about $$75 - 35.64 - 61.98 = -22.62$$. It is negative and gives no box. A cubic has no fourth zero, so the search is complete.

**Check.** The product of the three zeros must be $$-\frac{d}{a} = -50{,}000$$. Here $$35.64 \cdot 61.98 \cdot (-22.62) = -49{,}967$$, which is off by less than 0.1%. ✓ The volumes: $$35.64^2 \cdot 157.44 = 199{,}982$$ and $$61.98^2 \cdot 52.08 = 200{,}066$$ cubic centimetres. Both are 200 litres to within 0.1 litre. ✓

**Answer:** two boxes hold 200 litres. One has a side of 35.64 cm and a length of 157.4 cm. The other has a side of 61.98 cm and a length of 52.1 cm. Each side is known to within 0.02 cm.

</details>

## What people get wrong

- **Leaving out the 0 for a missing power.** $$x^3 - 7x + 6$$ has the row 1, 0, −7, 6, not 1, −7, 6. *How to notice:* count. A polynomial of degree n has n + 1 coefficients. And check the result with one value.
- **Dividing by x + 2 with c = 2.** The scheme uses the number that makes the divisor zero, and that is −2. *How to notice:* put c into the divisor. It must give 0.
- **Subtracting only the first term of a row.** In a long division, $$-75s^2 - (-60s^2)$$ becomes $$-135s^2$$, or the second term of the row is not subtracted at all. *How to notice:* change all signs of the row first, then add. Multiply back at the end.
- **Taking the list of candidates for a list of zeros,** or reading "no candidate works" as "no zero". *How to notice:* look for a change of sign. A polynomial of odd degree always has a zero, because its two ends point in opposite directions.
- **Forgetting the leading coefficient.** With $$2x^3 - \dots$$, only the divisors of the constant term are tested and the zero $$\frac{1}{2}$$ is missed. Or the sum of the zeros is read as $$-b$$ when it is $$-\frac{b}{a}$$. *How to notice:* try the rule on $$(2x - 1)(x - 3) = 2x^2 - 7x + 3$$, whose zeros you can see.
- **Testing each candidate once.** A double zero is found once, and the factoring ends one degree short. *How to notice:* add the degrees of your factors. They must give the degree of f.
- **Losing the factor in front.** After the scheme with $$c = \frac{1}{2}$$, the quotient belongs to $$\left(x - \frac{1}{2}\right)$$, not to $$(2x - 1)$$. *How to notice:* the leading coefficients of your factors, multiplied, must give the leading coefficient of f.
- **Trusting a table of signs to show every zero.** No change of sign between two values does not mean that there is no zero between them. *How to notice:* compare the number of zeros you have with the degree, and test more closely where the values come near 0.

## Your turn

Thirteen problems. Each solution is folded. Work the problem first, then open it.

### Warm-up

**1.** Divide, and check each result with one value. (a) $$(2x^3 + 3x^2 - 8x + 5) \div (x + 3)$$ (b) $$(x^4 - 1) \div (x - 1)$$ (c) $$(6x^3 - x^2 - 5x + 4) \div (2x^2 + x - 1)$$ (d) $$(x^3 + 2x - 7) \div (x^2 + 1)$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The divisor is $$x - (-3)$$, so the scheme runs with $$c = -3$$. It turns the row 2, 3, −8, 5 into 2, −3, 1, 2. The quotient is $$2x^2 - 3x + 1$$ and the remainder is 2. At $$x = 0$$: the left side is 5, and $$3 \cdot 1 + 2 = 5$$. ✓

(b) Do not forget the three missing powers. The scheme with $$c = 1$$ turns 1, 0, 0, 0, −1 into 1, 1, 1, 1, 0. The quotient is $$x^3 + x^2 + x + 1$$ and the remainder is 0. At $$x = 2$$: $$15 = 1 \cdot 15$$. ✓

(c) The divisor has degree 2, so this is a long division. Round 1: $$6x^3 \div 2x^2 = 3x$$, and $$3x\,(2x^2 + x - 1) = 6x^3 + 3x^2 - 3x$$. Subtract: $$-4x^2 - 2x + 4$$. Round 2: $$-4x^2 \div 2x^2 = -2$$, and $$-2\,(2x^2 + x - 1) = -4x^2 - 2x + 2$$. Subtract: 2. The quotient is $$3x - 2$$ and the remainder is 2. At $$x = 1$$: the left side is 4, and $$2 \cdot 1 + 2 = 4$$. ✓

(d) Write the dividend as $$x^3 + 0x^2 + 2x - 7$$. One round: $$x^3 \div x^2 = x$$, and $$x\,(x^2 + 1) = x^3 + x$$. Subtract: $$x - 7$$. That has degree 1, below the degree 2 of the divisor, so the division is over. The quotient is x and the remainder is $$x - 7$$. At $$x = 1$$: the left side is −4, and $$2 \cdot 1 + (1 - 7) = -4$$. ✓

**Check.** The degrees fit in all four: the quotient has the degree of the dividend minus that of the divisor, and each remainder has a lower degree than its divisor.

**Answer:** (a) $$2x^2 - 3x + 1$$, remainder 2 (b) $$x^3 + x^2 + x + 1$$, remainder 0 (c) $$3x - 2$$, remainder 2 (d) x, remainder $$x - 7$$

</details>

**2.** Let $$f(x) = x^4 - 4x^3 + 2x + 1$$. Use the scheme to find $$f(3)$$, $$f(-2)$$, $$f(1)$$ and $$f(-1)$$. One of the four numbers is a zero. Write f as a product for it.

<details class="check" markdown="1">
<summary>Solution</summary>

The row of coefficients is 1, −4, 0, 2, 1. The 0 stands for the missing $$x^2$$.

| c | Bottom row of the scheme | $$f(c)$$ |
| --- | --- | --- |
| 3 | 1, −1, −3, −7, −20 | −20 |
| −2 | 1, −6, 12, −22, 45 | 45 |
| 1 | 1, −3, −3, −1, 0 | 0 |
| −1 | 1, −5, 5, −3, 4 | 4 |

The zero is 1, and the row before the 0 is the quotient: $$f(x) = (x - 1)(x^3 - 3x^2 - 3x - 1)$$.

The cubic factor has the candidates 1 and −1 only, and its values there are −6 and −2. So fractions take the factoring no further.

**Check.** Directly: $$f(3) = 81 - 108 + 6 + 1 = -20$$ and $$f(-2) = 16 + 32 - 4 + 1 = 45$$. ✓

**Answer:** −20, 45, 0 and 4, and $$f(x) = (x - 1)(x^3 - 3x^2 - 3x - 1)$$

</details>

**3.** Find the real zeros and write each polynomial as a product. (a) $$x^3 - 6x^2 + 11x - 6$$ (b) $$2x^3 + x^2 - 13x + 6$$ (c) $$x^3 - 3x + 2$$ (d) $$3x^3 - x^2 + 3x - 1$$ (e) For $$x^3 - x - 1$$, show that no zero is a fraction, and find a stretch of length $$\frac{1}{4}$$ that holds a zero.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The candidates are the divisors of 6. The coefficients add up to 0, so 1 is a zero. The scheme turns 1, −6, 11, −6 into 1, −5, 6, 0, and $$x^2 - 5x + 6 = (x - 2)(x - 3)$$. The zeros are 1, 2 and 3. Their sum is 6 and their product is 6, as the coefficients say. ✓

(b) The candidates are ±1, ±2, ±3, ±6, $$\pm\frac{1}{2}$$ and $$\pm\frac{3}{2}$$. $$f(1) = -4$$ and $$f(2) = 16 + 4 - 26 + 6 = 0$$. The scheme with $$c = 2$$ turns 2, 1, −13, 6 into 2, 5, −3, 0, and $$2x^2 + 5x - 3 = (2x - 1)(x + 3)$$. The zeros are 2, $$\frac{1}{2}$$ and −3. Their sum is $$-\frac{1}{2}$$, and $$-\frac{b}{a} = -\frac{1}{2}$$. ✓

(c) The row is 1, 0, −3, 2. The coefficients add up to 0, so 1 is a zero. The scheme gives 1, 1, −2, 0, and $$x^2 + x - 2 = (x - 1)(x + 2)$$. So 1 is a zero twice. The sum $$1 + 1 - 2 = 0$$ fits the missing term with $$x^2$$. ✓

(d) The candidates are ±1 and $$\pm\frac{1}{3}$$. $$f(1) = 4$$ and $$f(-1) = -8$$, and $$f\left(\tfrac{1}{3}\right) = \tfrac{1}{9} - \tfrac{1}{9} + 1 - 1 = 0$$. The scheme with $$c = \frac{1}{3}$$ turns 3, −1, 3, −1 into 3, 0, 3, 0. So $$f(x) = \left(x - \tfrac{1}{3}\right)(3x^2 + 3) = (3x - 1)(x^2 + 1)$$. The factor $$x^2 + 1$$ has no real zero.

(e) The candidates are 1 and −1, and $$f(1) = -1$$, $$f(-1) = -1$$. No fraction is a zero. But $$f(1) = -1$$ and $$f(2) = 5$$, so a zero lies between 1 and 2. Halve: $$f(1.5) = 0.875$$, so it lies between 1 and 1.5. Halve again: $$f(1.25) = -0.297$$, so it lies between 1.25 and 1.5.

**Check.** Multiply one product out: $$(3x - 1)(x^2 + 1) = 3x^3 + 3x - x^2 - 1$$. ✓

**Answer:** (a) $$(x - 1)(x - 2)(x - 3)$$ (b) $$(x - 2)(2x - 1)(x + 3)$$ (c) $$(x - 1)^2\,(x + 2)$$ (d) $$(3x - 1)(x^2 + 1)$$, one real zero $$\frac{1}{3}$$ (e) no rational zero, and a zero between 1.25 and 1.5

</details>

**4.** Find the mistake. A student divides $$x^3 - 7x + 6$$ by $$x - 2$$ and writes: "The row is 1, −7, 6 and c is 2. Bring down 1. Then $$-7 + 2 = -5$$ and $$6 - 10 = -4$$. So $$x^3 - 7x + 6 = (x - 2)(x - 5) - 4$$, and 2 is not a zero." Say what went wrong, name a check that would have caught it, and do the division correctly.

<details class="check" markdown="1">
<summary>Solution</summary>

The polynomial has no term with $$x^2$$, and the student left its place out. A polynomial of degree 3 has four coefficients: 1, 0, −7, 6.

Two checks would have caught it. The degrees: $$(x - 2)(x - 5)$$ has degree 2, and the left side has degree 3. One value: $$f(2) = 8 - 14 + 6 = 0$$, but the student's remainder is −4.

The correct scheme with $$c = 2$$ turns 1, 0, −7, 6 into 1, 2, −3, 0. The quotient is $$x^2 + 2x - 3 = (x + 3)(x - 1)$$.

**Check.** The zeros 2, −3 and 1 add up to 0, which fits the missing term with $$x^2$$. Their product is −6, and $$-\frac{d}{a} = -6$$. ✓

**Answer:** the 0 for the missing power was left out. Correctly, $$x^3 - 7x + 6 = (x - 2)(x + 3)(x - 1)$$, and 2 is a zero.

</details>

**5.** The polynomial $$2x^3 - 5x^2 - 4x + 3$$ has three real zeros. Without finding them, give (a) their sum, (b) the sum of the products of pairs, (c) their product, (d) the sum of their squares, (e) the sum of their reciprocals. Then find the zeros and check all five numbers.

<details class="check" markdown="1">
<summary>Solution</summary>

Here $$a = 2$$, $$b = -5$$, $$c = -4$$ and $$d = 3$$.

(a) $$-\frac{b}{a} = \frac{5}{2}$$ (b) $$\frac{c}{a} = -2$$ (c) $$-\frac{d}{a} = -\frac{3}{2}$$

(d) The square of the sum holds every square once and every pair twice. So the sum of the squares is $$\left(\frac{5}{2}\right)^2 - 2 \cdot (-2) = \frac{25}{4} + 4 = \frac{41}{4}$$.

(e) Bring the three reciprocals to the common denominator $$r_1r_2r_3$$. The top becomes the sum of the pairs:

$$\frac{1}{r_1} + \frac{1}{r_2} + \frac{1}{r_3} = \frac{r_2r_3 + r_1r_3 + r_1r_2}{r_1r_2r_3} = \frac{-2}{-\frac{3}{2}} = \frac{4}{3}$$

Now the zeros. $$f(1) = -4$$ and $$f(-1) = -2 - 5 + 4 + 3 = 0$$. The scheme with $$c = -1$$ turns 2, −5, −4, 3 into 2, −7, 3, 0, and $$2x^2 - 7x + 3 = (2x - 1)(x - 3)$$. The zeros are −1, $$\frac{1}{2}$$ and 3.

**Check.** Sum: $$-1 + \frac{1}{2} + 3 = \frac{5}{2}$$. ✓ Pairs: $$-\frac{1}{2} - 3 + \frac{3}{2} = -2$$. ✓ Product: $$-\frac{3}{2}$$. ✓ Squares: $$1 + \frac{1}{4} + 9 = \frac{41}{4}$$. ✓ Reciprocals: $$-1 + 2 + \frac{1}{3} = \frac{4}{3}$$. ✓

**Answer:** (a) $$\frac{5}{2}$$ (b) −2 (c) $$-\frac{3}{2}$$ (d) $$\frac{41}{4}$$ (e) $$\frac{4}{3}$$. The zeros are −1, $$\frac{1}{2}$$ and 3.

</details>

### In the wild

**6.** A glass tank for fish is to be 2 dm longer than it is wide and 1 dm lower than it is wide. One cubic decimetre is one litre. (a) The tank has to hold exactly 140 litres. Find its width, and say whether more than one tank fits the order. (b) Another customer wants 150 litres, and again a tank that is 2 dm longer and 1 dm lower than it is wide. Show that no width in whole decimetres works, and find the width to within half a centimetre.

<details class="check" markdown="1">
<summary>Solution</summary>

Call the width x, in decimetres. The volume is $$x\,(x + 2)(x - 1) = x^3 + x^2 - 2x$$ litres, and x has to be above 1 for the height to be positive.

(a) $$x^3 + x^2 - 2x - 140 = 0$$. Box the zero in first: $$x^3$$ is the largest part, and $$5^3 = 125$$, so try the divisors of 140 near 5. The scheme with $$c = 5$$ turns 1, 1, −2, −140 into 1, 6, 28, 0. So 5 is a zero. The quotient $$x^2 + 6x + 28$$ has the discriminant $$36 - 112 = -76$$ and no zero. The tank is 5 dm wide, 7 dm long and 4 dm high, and it is the only one.

(b) $$g(x) = x^3 + x^2 - 2x - 150$$. Here $$g(5) = -10$$ and $$g(6) = 90$$. The sign changes between 5 and 6, so a zero lies between two neighbouring whole numbers. For x above 1 the three factors x, $$x + 2$$ and $$x - 1$$ all grow with x, so the volume grows with x and reaches 150 only once. No whole number works.

Close in. This time split the stretch at tenths, which is as good as halving: $$g(5.1) = -1.539$$ and $$g(5.2) = 7.248$$, so the zero lies between 5.1 and 5.2. Then $$g(5.15) = 2.813$$, so it lies between 5.10 and 5.15. The width is $$5.125 \pm 0.025$$ dm.

**Check.** (a) $$5 \cdot 7 \cdot 4 = 140$$. ✓ (b) The tank in the middle of the stretch holds $$5.125 \cdot 7.125 \cdot 4.125 = 150.6$$ litres, and the two ends hold 148.5 and 152.8 litres. The 150 lies between them. ✓

**Answer:** (a) 5 dm wide, 7 dm long, 4 dm high, and no other tank fits. (b) No whole number works. The width is between 51.0 and 51.5 cm.

</details>

**7.** A carriage runs along a straight rail in a test hall. At t seconds after the start, it is $$s(t) = t^3 - 9t^2 + 24t - 16$$ metres to the right of a gate, for t from 0 to 6. A negative value means left of the gate. (a) At which times is the carriage at the gate? (b) Does it pass through the gate each time? (c) Where is it at the start and at the end?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The carriage is at the gate when $$s(t) = 0$$. The candidates are the divisors of 16. The coefficients add up to $$1 - 9 + 24 - 16 = 0$$, so 1 is a zero. The scheme turns 1, −9, 24, −16 into 1, −8, 16, 0, and $$t^2 - 8t + 16 = (t - 4)^2$$.

$$s(t) = (t - 1)(t - 4)^2$$

The carriage is at the gate at $$t = 1$$ and at $$t = 4$$.

(b) The factor $$(t - 4)^2$$ is never negative. So s has the sign of $$t - 1$$: negative before $$t = 1$$ and positive after it. At $$t = 1$$ the carriage passes the gate from left to right. At $$t = 4$$ the position is 0 and it is positive just before and just after. The carriage comes back to the gate, stops there and leaves to the right again. It does not pass through. A double zero is a touch, as in lesson 3.6.

(c) $$s(0) = -16$$: it starts 16 m left of the gate. $$s(6) = 5 \cdot 4 = 20$$: it ends 20 m to the right.

**Check.** The zeros 1, 4 and 4 add up to 9, and $$-\frac{b}{a} = 9$$. Their product is 16, and $$-\frac{d}{a} = 16$$. ✓ The values at $$t = 2, 3, 5$$ are 4, 2 and 4: positive on both sides of $$t = 4$$. ✓

**Answer:** (a) at 1 s and at 4 s (b) it passes at 1 s and only touches at 4 s (c) 16 m left of the gate at the start, 20 m right of it at the end

</details>

**8.** A shop sells a bicycle of 1,000 dollars on an instalment plan: nothing now, then 400 dollars at the end of each of three years. The advert says: "You pay 1,200 for 1,000. That is 200 dollars of interest in three years, less than 7% a year." (a) Write x for the yearly growth factor that the plan really charges, and set up the equation for x. (b) Show that no fraction solves it. (c) Find the rate to within a quarter of a percentage point. (d) Why is the advert so far off?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Follow the debt. After one year it is $$1000x - 400$$. After two years it is $$(1000x - 400)\,x - 400$$. After three years it must be 0:

$$\begin{aligned} &\big((1000x - 400)\,x - 400\big)\,x - 400 = 0 \\[4pt] &\Longrightarrow\quad 5x^3 - 2x^2 - 2x - 2 = 0 \end{aligned}$$

The second form is the first one multiplied out and divided by 200.

(b) p divides 2 and q divides 5. The candidates are ±1, ±2, $$\pm\frac{1}{5}$$ and $$\pm\frac{2}{5}$$. Call the left side $$f(x)$$.

| x | 1 | −1 | 2 | −2 | $$\frac{1}{5}$$ | $$-\frac{1}{5}$$ | $$\frac{2}{5}$$ | $$-\frac{2}{5}$$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $$f(x)$$ | −1 | −7 | 26 | −46 | −2.44 | −1.72 | −2.8 | −1.84 |

None is 0.

(c) $$f(1) = -1$$ and $$f(1.1) = 0.035$$. The zero lies between 1 and 1.1, and close to 1.1. Then $$f(1.09) = -0.081$$, so it lies between 1.09 and 1.10. Then $$f(1.095) = -0.023$$, so it lies between 1.095 and 1.10. The rate is $$9.75\% \pm 0.25\%$$. The two values say a little more: −0.023 is nearer to 0 than 0.035 is, so the zero lies in the left half of the stretch, near 1.097.

Only one rate fits. Divide the equation $$1000x^3 = 400x^2 + 400x + 400$$ by $$x^3$$: it reads $$1000 = \frac{400}{x} + \frac{400}{x^2} + \frac{400}{x^3}$$. The right side falls when x grows, so it equals 1000 for one positive x only.

(d) The advert spreads the 200 dollars over a debt of 1,000 dollars for three years. But the buyer does not owe 1,000 dollars for three years. At a rate near 9.7%, the debt is about 697 dollars after the first payment and about 365 dollars after the second. On average the buyer owes less than 700 dollars, not 1,000.

**Check.** Run the plan at 9.7%: the interest of the three years is about 97, 68 and 35 dollars. That is 200 dollars together, as the advert says. ✓ The same 200 dollars, charged on the falling debts 1,000, 697 and 365, is $$\frac{200}{2062} = 9.7\%$$ a year. ✓

**Answer:** (a) $$5x^3 - 2x^2 - 2x - 2 = 0$$ (b) none of the eight candidates is a zero (c) between 9.5% and 10% a year, and close to 9.7% (d) the debt shrinks with every payment, so the interest is charged on far less than 1,000 dollars

</details>

**9.** A program reports the three zeros of $$50x^3 - 105x^2 - 98x + 120$$. Three people copy them from the screen by hand. List A: 2.5, −1.2, 0.8. List B: 2.5, −1.2, 0.9. List C: 2.4, −1.2, 0.9. (a) Decide for each list whether it can be right, without putting any number into the polynomial. (b) Of another polynomial of degree 3, only two zeros were copied: 2 and −3. Can the third zero be found? (c) The note for (b) also says that the leading coefficient is 1 and the constant term is 12. Find the third zero and the polynomial.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The coefficients say: the sum of the zeros is $$\frac{105}{50} = 2.1$$, the sum of the pairs is $$-\frac{98}{50} = -1.96$$, and the product is $$-\frac{120}{50} = -2.4$$.

| List | Sum | Pairs | Product | Verdict |
| --- | --- | --- | --- | --- |
| A | 2.1 | −1.96 | −2.4 | all three fit |
| B | 2.2 | −1.83 | −2.7 | the sum is wrong |
| C | 2.1 | −1.8 | −2.592 | the sum fits, the other two do not |

List A is right. Three numbers with this sum, this sum of pairs and this product are the zeros of exactly this polynomial, because the three values fix every coefficient once the leading coefficient is known. List C shows why one check is not enough: two copying errors, 2.4 for 2.5 and 0.9 for 0.8, cancel in the sum.

(b) It cannot be decided. $$(x - 2)(x + 3)(x - r)$$ has the zeros 2 and −3 for every number r.

(c) The product of the zeros is $$-\frac{d}{a} = -12$$. So $$2 \cdot (-3) \cdot r = -12$$ and $$r = 2$$. The zero 2 is a double zero, and the copy was not wrong to list it once. The polynomial is $$(x - 2)^2\,(x + 3) = x^3 - x^2 - 8x + 12$$.

**Check.** For (c): the sum $$2 + 2 - 3 = 1$$ fits the coefficient −1 of $$x^2$$, and the pairs $$4 - 6 - 6 = -8$$ fit the coefficient of x. ✓

**Answer:** (a) only list A can be right (b) cannot be decided (c) the third zero is 2 again, and the polynomial is $$x^3 - x^2 - 8x + 12$$

</details>

**10.** The constant term of a polynomial often comes from a measurement. (a) $$x^2 - 2x + 1$$ has the double zero 1. A better measurement gives 0.9999 for the constant term. Find the zeros now. How many times larger is the shift of the zeros than the change of the coefficient? (b) Do the same for $$x^2 - 3x + 2$$, whose zeros are 1 and 2, when the constant term becomes 1.9999. (c) Someone looks for the zeros of $$x^2 - 2x + 0.9999$$ with the values at 0.95 and 1.05. What do the two values suggest, and what is true? (d) What do you take from this for results near a double zero?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$x^2 - 2x + 0.9999 = (x - 1)^2 - 0.0001$$. It is 0 when $$x - 1 = \pm 0.01$$. The zeros are 0.99 and 1.01. The coefficient changed by 0.0001 and each zero moved by 0.01: 100 times as much.

(b) $$x = \frac{3 \pm \sqrt{9 - 7.9996}}{2} = \frac{3 \pm \sqrt{1.0004}}{2}$$. The root is 1.0002 to four places, because $$1.0002^2 = 1.00040004$$. The zeros are 2.0001 and 0.9999. Each moved by 0.0001: as much as the coefficient, not more.

(c) The values are $$0.9025 - 1.9 + 0.9999 = 0.0024$$ and $$1.1025 - 2.1 + 0.9999 = 0.0024$$. Both are positive. There is no change of sign, and the table suggests that there is no zero between 0.95 and 1.05. In truth there are two.

{% include figure.html name="div-double" caption="A double zero and what a change of 0.0001 in the constant term makes of it. The lower curve dips below the axis for a stretch of 0.02, between two points where a coarse table sees the same sign." %}

(d) At a double zero the graph lies flat on the axis. A small shift up or down moves the crossings a long way: here by the square root of the change, $$\sqrt{0.0001} = 0.01$$. So near a double zero, the zeros are known to about half as many digits as the coefficients. And a table of signs can miss both zeros. Values that come close to 0 without a change of sign are a reason to look more closely there.

**Check.** Sum and product of the zeros in (a): $$0.99 + 1.01 = 2$$ and $$0.99 \cdot 1.01 = 0.9999$$. ✓ In (b): $$2.0001 + 0.9999 = 3$$ and $$2.0001 \cdot 0.9999 = 1.9999$$ to four places. ✓

**Answer:** (a) 0.99 and 1.01, a shift 100 times the change (b) 2.0001 and 0.9999, a shift as large as the change (c) the values suggest no zero, and there are two (d) near a double zero, trust about half the digits and do not rely on signs alone

</details>

### Stretch

**11.** (a) Prove the statement about rational zeros for any degree n: if $$\frac{p}{q}$$ in lowest terms is a zero of $$a_nx^n + \dots + a_1x + a_0$$ with whole-number coefficients, then p divides $$a_0$$ and q divides $$a_n$$. Do it without looking back, and say where the proof needs the lowest terms. What goes wrong with $$\frac{2}{4}$$ and $$2x - 1$$? (b) Show that $$\sqrt[3]{5}$$ is no fraction. (c) The golden ratio is $$\varphi = \frac{1 + \sqrt{5}}{2}$$. Show that $$\varphi^2 = \varphi + 1$$ and that $$\varphi$$ is no fraction. (d) Find a polynomial with whole-number coefficients that has $$\sqrt{2} + \sqrt{3}$$ as a zero, and show that this number is no fraction.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Put $$\frac{p}{q}$$ in and multiply by $$q^n$$:

$$a_np^n + a_{n-1}p^{n-1}q + \dots + a_1pq^{n-1} + a_0q^n = 0$$

Every term except the last contains the factor p. So $$a_0q^n$$, which is minus the sum of all the others, is a multiple of p. Since p and q share no prime factor, p shares none with $$q^n$$, and p must divide $$a_0$$. Every term except the first contains the factor q. So $$a_np^n$$ is a multiple of q, and by the same reasoning q divides $$a_n$$. ∎ The lowest terms are needed at the words "share no prime factor". The fraction $$\frac{2}{4}$$ is a zero of $$2x - 1$$, but 2 does not divide −1 and 4 does not divide 2: a common factor 2 sits in p and in q, and each hides it in the other.

(b) $$\sqrt[3]{5}$$ is a zero of $$x^3 - 5$$. The leading coefficient is 1, so a rational zero would be a whole number that divides 5. The values at 1, −1, 5 and −5 are −4, −6, 120 and −130. None is 0.

(c) $$\varphi^2 = \frac{1 + 2\sqrt{5} + 5}{4} = \frac{3 + \sqrt{5}}{2}$$, and $$\varphi + 1 = \frac{1 + \sqrt{5}}{2} + \frac{2}{2} = \frac{3 + \sqrt{5}}{2}$$. So $$\varphi$$ is a zero of $$x^2 - x - 1$$. The candidates are 1 and −1, and the values there are −1 and 1. None is 0.

(d) Let $$x = \sqrt{2} + \sqrt{3}$$. Square: $$x^2 = 5 + 2\sqrt{6}$$. Bring the 5 over and square again: $$(x^2 - 5)^2 = 24$$, which is $$x^4 - 10x^2 + 1 = 0$$. The candidates are 1 and −1, and the value at both is $$1 - 10 + 1 = -8$$. So this polynomial has no rational zero at all, and $$\sqrt{2} + \sqrt{3}$$ is one of its zeros.

**Check.** In numbers for (d): $$\sqrt{2} + \sqrt{3} \approx 3.1463$$, its square is 9.899 and its fourth power is 97.99. And $$97.99 - 98.99 + 1 = 0$$. ✓

**Answer:** (a) proved above (b), (c), (d) each number is a zero of a polynomial with leading coefficient 1 whose whole-number candidates all fail: $$x^3 - 5$$, $$x^2 - x - 1$$ and $$x^4 - 10x^2 + 1$$

</details>

**12.** Find the remainders without dividing. (a) $$x^{100}$$ on division by $$x - 1$$, and by $$x + 1$$. (b) $$x^{100}$$ on division by $$x^2 - 1$$. (c) $$x^{101}$$ on division by $$x^2 - 1$$. (d) $$x^{100}$$ on division by $$x^2 - 3x + 2$$. (e) Test the method of (d) on $$x^3$$, where the long division is short.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The remainder theorem: the remainders are the values $$1^{100} = 1$$ and $$(-1)^{100} = 1$$.

(b) The divisor has degree 2, so the remainder has the form $$ax + b$$:

$$x^{100} = (x^2 - 1) \cdot q(x) + ax + b$$

Nobody knows q, but at the zeros of the divisor it does not matter. Put $$x = 1$$: $$1 = a + b$$. Put $$x = -1$$: $$1 = -a + b$$. So $$a = 0$$ and $$b = 1$$. The remainder is 1.

(c) In the same way: $$1 = a + b$$ and $$-1 = -a + b$$. So $$b = 0$$ and $$a = 1$$. The remainder is x.

(d) $$x^2 - 3x + 2 = (x - 1)(x - 2)$$. Put $$x = 1$$: $$1 = a + b$$. Put $$x = 2$$: $$2^{100} = 2a + b$$. Subtract: $$a = 2^{100} - 1$$, and then $$b = 2 - 2^{100}$$.

(e) For $$x^3$$ the same two equations read $$1 = a + b$$ and $$8 = 2a + b$$, so $$a = 7$$ and $$b = -6$$. Long division: $$x^3 \div x^2 = x$$, and $$x^3 - x\,(x^2 - 3x + 2) = 3x^2 - 2x$$. Then $$3x^2 \div x^2 = 3$$, and $$3x^2 - 2x - 3\,(x^2 - 3x + 2) = 7x - 6$$. The two routes agree.

**Check.** For (d), the remainder must take the values of $$x^{100}$$ at 1 and at 2: $$(2^{100} - 1) + (2 - 2^{100}) = 1$$ and $$2\,(2^{100} - 1) + 2 - 2^{100} = 2^{100}$$. ✓

**Answer:** (a) 1 and 1 (b) 1 (c) x (d) $$(2^{100} - 1)\,x + 2 - 2^{100}$$ (e) $$7x - 6$$ by both routes

</details>

**13.** (a) Divide $$x^4 - 16$$ by $$x - 2$$ with the scheme. (b) Use the scheme to show that for every whole number $$n \ge 1$$

$$\begin{aligned} &x^n - a^n = (x - a) \\[4pt] &\quad \cdot (x^{n-1} + a\,x^{n-2} + a^2x^{n-3} + \dots + a^{n-1}) \end{aligned}$$

(c) Put $$a = 1$$. Which formula of lesson 5.2 appears? (d) The average rate of change of $$x^n$$ between a and x is $$\frac{x^n - a^n}{x - a}$$. Which value does it approach when x comes close to a? Compare with problem 12 of lesson 5.8. (e) For which n is $$x^n + a^n$$ divisible by $$x + a$$? Give the factoring of $$x^3 + 8$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The scheme with $$c = 2$$ turns 1, 0, 0, 0, −16 into 1, 2, 4, 8, 0. So $$x^4 - 16 = (x - 2)(x^3 + 2x^2 + 4x + 8)$$.

(b) The row of $$x^n - a^n$$ is 1, then $$n - 1$$ zeros, then $$-a^n$$. Run the scheme with $$c = a$$. Each step multiplies the last result by a and adds 0. So the bottom row is $$1, a, a^2, \dots, a^{n-1}$$, and its last entry is $$-a^n + a \cdot a^{n-1} = 0$$. The remainder is 0, and the row before it holds the coefficients of the second bracket. ∎

(c) $$x^n - 1 = (x - 1)(x^{n-1} + \dots + x + 1)$$. Divide by $$x - 1$$: for $$x \ne 1$$,

$$1 + x + x^2 + \dots + x^{n-1} = \frac{x^n - 1}{x - 1}$$

That is the sum of a geometric sequence with ratio x and n terms.

(d) By (b), the average rate of change is the second bracket: $$x^{n-1} + a\,x^{n-2} + \dots + a^{n-1}$$. It has n terms. When x comes close to a, each term comes close to $$a^{n-1}$$, and the sum comes close to $$n\,a^{n-1}$$. Lesson 5.8 found the same value from the binomial theorem. Two routes to one result are a good sign, and Stage 9 will name it.

(e) By the factor theorem, $$x + a$$ is a factor exactly when $$-a$$ is a zero: $$(-a)^n + a^n = 0$$. For odd n, $$(-a)^n = -a^n$$ and the sum is 0. For even n it is $$2a^n$$, which is not 0 unless a is. So n must be odd. The scheme with $$c = -2$$ turns 1, 0, 0, 8 into 1, −2, 4, 0: $$x^3 + 8 = (x + 2)(x^2 - 2x + 4)$$.

**Check.** At $$x = 3$$: (a) $$81 - 16 = 65$$ and $$1 \cdot (27 + 18 + 12 + 8) = 65$$. ✓ (e) $$27 + 8 = 35$$ and $$5 \cdot (9 - 6 + 4) = 35$$. ✓

**Answer:** (a) $$x^3 + 2x^2 + 4x + 8$$, remainder 0 (b) proved with the scheme (c) the sum of a geometric sequence (d) $$n\,a^{n-1}$$ (e) for odd n, and $$x^3 + 8 = (x + 2)(x^2 - 2x + 4)$$

</details>

## In a paper

W. W. Peterson and D. T. Brown, "Cyclic Codes for Error Detection", Proceedings of the IRE, volume 49, number 1, January 1961, pages 228 to 235.

A message that travels over a line can arrive with some of its bits flipped. The usual defence is to send a few extra bits that are worked out from the message. The receiver works them out again and compares. This paper showed how to get such check bits from the division of one polynomial by another, and how to build that division from a handful of simple parts. The method is known today as the cyclic redundancy check, CRC for short. Network frames and compressed files still carry such check bits.

The paper begins by turning a message into a polynomial.

> "It is convenient to think of the binary digits as coefficients of a polynomial in the dummy variable X. For example, a message 110101 is represented by the polynomial $$1 + X + X^3 + X^5$$."
>
> "These polynomials will be treated according to the laws of ordinary algebra with one exception. Addition is to be done modulo two"

Then it says what the sender does and what the receiver does. G is the message. P is a fixed polynomial of degree $$n - k$$ that both sides know. The number of bits sent is n, and k of them are the message.

> "To encode a message polynomial G(X), we divide $$X^{n-k}G(X)$$ by P(X) and then add the remainder R(X) resulting from this division to $$X^{n-k}G(X)$$ to form the code polynomial"
>
> "To detect errors, we divide the received, possibly erroneous, message H(X) by P(X) and test the remainder. If the remainder is nonzero, an error has been detected. If the remainder is zero, either no error or an undetectable error has occurred."

One of its theorems is Step 4 of this lesson in other clothes.

> "Theorem 2: Every polynomial divisible by 1 + X has an even number of terms."

**Read it with this lesson.**

- **Bits as coefficients.** The paper writes the lowest power first. The bits 1, 1, 0, 1, 0, 1 belong to $$1, X, X^2, X^3, X^4, X^5$$.
- **Addition modulo two** means that $$1 + 1 = 0$$. Every coefficient is 0 or 1, $$X^3 + X^3 = 0$$, and adding is the same as subtracting. Nothing else changes. Division with remainder, the scheme and the remainder theorem use only the laws of algebra, and those laws still hold.
- **Multiplying by $$X^{n-k}$$** moves the message up by $$n - k$$ places and leaves that many empty places at the low end. Multiplying a number by 1,000 does the same with three places.
- **The remainder fits.** P has degree $$n - k$$, so the remainder has a lower degree. It has at most $$n - k$$ coefficients, exactly enough for the empty places. The condition on the degree of the remainder, from Step 1, does real work here.
- **What is sent is a multiple of P.** The division says $$X^{n-k}G = P \cdot Q + R$$. Add R on both sides: $$X^{n-k}G + R = P \cdot Q + R + R = P \cdot Q$$, because $$R + R = 0$$. So the receiver expects the remainder 0.

<details class="check" markdown="1">
<summary>Work it: the paper's own example. Then open.</summary>

The paper works one example with $$n = 15$$ and $$k = 10$$. The message is 1010010001, lowest power first, and $$P(X) = 1 + X^2 + X^4 + X^5$$.

(a) Write $$G(X)$$ and $$X^5G(X)$$. (b) Find the five check bits by a division in bits, highest power first. (c) Write the code polynomial $$F(X)$$ and its 15 bits, and count its terms. (d) In the paper, the line then flips the bits of $$X^3$$, $$X^6$$ and $$X^7$$. Which remainder does the receiver get? Explain why it is enough to divide the error $$E(X) = X^3 + X^6 + X^7$$. (e) The paper notes that $$P(X) = (1 + X)(1 + X + X^4)$$. Prove Theorem 2 with the factor theorem, and say which errors it guarantees to catch. (f) The paper remarks: "we do not require the quotient". Why not?

**Asked.** The check bits, the code word, what the receiver sees after the error, and a proof of Theorem 2.

**Plan.** Turn bits into polynomials. Divide as in Step 1, with $$1 + 1 = 0$$. For the theorem, put $$X = 1$$.

**Work.** (a) The message bits 1, 0, 1, 0, 0, 1, 0, 0, 0, 1 stand at the powers 0 to 9. The ones stand at 0, 2, 5 and 9: $$G(X) = 1 + X^2 + X^5 + X^9$$. Multiplying by $$X^5$$ raises every power by 5: $$X^5G(X) = X^5 + X^7 + X^{10} + X^{14}$$.

(b) Written with the highest power first, the dividend is 100010010100000 and the divisor $$X^5 + X^4 + X^2 + 1$$ is 110101. One round: put the divisor under the leading 1 of what is left and add without carrying. That clears the leading 1. A leading 0 means that the divisor moves one place on.

{% include figure.html name="div-crc" caption="The paper's division, in bits. Each round puts the divisor under the leading 1 and adds without carrying. After seven rounds the five bits 00011 are left: the remainder 1 + X." %}

The remainder is 00011, which is $$R(X) = 1 + X$$.

(c) The code polynomial is

$$\begin{aligned} F(X) &= X^5G(X) + R(X) \\[4pt] &= 1 + X + X^5 + X^7 + X^{10} + X^{14} \end{aligned}$$

Lowest power first, the 15 bits are 110001010010001. The first five are the check bits and the last ten are the message, untouched. F has six terms.

(d) The receiver gets $$H = F + E$$. F is a multiple of P and leaves the remainder 0. So H leaves the same remainder as E alone. With the highest power first, E is 11001000. One round: 110010 plus 110101 is 000111. What is left is 11100, of degree 4, which is below the degree of P. The remainder is $$X^4 + X^3 + X^2$$. It is not zero, so the error is detected.

(e) With $$1 + 1 = 0$$, the polynomial $$1 + X$$ is the same as $$X - 1$$. By the factor theorem, a polynomial is divisible by it exactly when its value at $$X = 1$$ is 0. That value is $$1 + 1 + \dots + 1$$, with one 1 for each term, and it is 0 exactly when the number of terms is even. That proves Theorem 2. Every code word is a multiple of P and so of $$1 + X$$: it has an even number of ones. Flip an odd number of bits and the number of ones becomes odd. The received word is then no multiple of $$1 + X$$ and no multiple of P. So every error that flips an odd number of bits is caught.

(f) The sender needs R to fill the empty places. The receiver asks only whether the remainder is 0. Nobody uses Q. So the machine has to hold only what is left during the division, which is $$n - k = 5$$ bits, however long the message is.

**Check.** F has six ones, an even number, as (e) demands. ✓ Three flipped bits give H seven ones, and the error was caught. ✓ The paper prints the same code word and the same two remainders, $$1 + X$$ and $$X^2 + X^3 + X^4$$. ✓

**Answer:** the check bits are 11000 with the lowest power first, from $$R(X) = 1 + X$$. The code word is 110001010010001. After the error the receiver finds the remainder $$X^2 + X^3 + X^4$$. Every error in an odd number of bits is detected.

</details>

## In code

Optional. Nothing later depends on it.

The program divides polynomials with exact fractions, runs the short scheme, searches for rational zeros with the method of Step 6, and divides bit strings as the paper does. Coefficients are listed with the highest power first.

```python
from fractions import Fraction


def divide(f, d):
    """Quotient and remainder of f by d. Coefficients, highest power first."""
    left = [Fraction(a) for a in f]
    quotient = []
    while len(left) >= len(d):
        term = left[0] / d[0]
        quotient.append(term)
        for i, a in enumerate(d):
            left[i] -= term * a
        left.pop(0)
    return quotient, left


def scheme(f, c):
    """Bottom row of the short scheme: the quotient, then the value f(c)."""
    row = [Fraction(f[0])]
    for a in f[1:]:
        row.append(a + c * row[-1])
    return row


def divisors(n):
    n = abs(int(n))
    return [k for k in range(1, n + 1) if n % k == 0]


def candidates(f):
    """Every fraction that can be a zero of f, smallest size first."""
    found = set()
    for p in divisors(f[-1]):
        for q in divisors(f[0]):
            found.update({Fraction(p, q), Fraction(-p, q)})
    return sorted(found, key=lambda c: (abs(c), c < 0))


def rational_zeros(f):
    """The rational zeros of f, each as often as it occurs, and the rest."""
    zeros = []
    while f[-1] == 0:
        zeros.append(Fraction(0))
        f = f[:-1]
    searching = True
    while searching and len(f) > 1:
        searching = False
        for c in candidates(f):
            row = scheme(f, c)
            if row[-1] == 0:
                zeros.append(c)
                f = row[:-1]
                searching = True
                break
    return zeros, f


def remainder(bits, divisor):
    """Remainder of a division of bit strings, with 1 + 1 = 0."""
    left = [int(b) for b in bits]
    d = [int(b) for b in divisor]
    for i in range(len(left) - len(d) + 1):
        if left[i]:
            for j, b in enumerate(d):
                left[i + j] ^= b
    return "".join(str(b) for b in left[-(len(d) - 1):])


def show(numbers):
    return " ".join(str(a) for a in numbers)


if __name__ == "__main__":
    q, r = divide([1, -75, 0, 54000], [1, -60])
    print("parcel   ", show(q), "| rest", show(r))
    q, r = divide([2, -3, 0, 1, -5], [1, -2, 3])
    print("step 2   ", show(q), "| rest", show(r))
    print("f(50)    ", show(scheme([1, -75, 0, 54000], 50)))
    for f in ([2, -3, -11, 6], [1, -3, -3, 11, -6], [1, -75, 0, 50000]):
        zeros, rest = rational_zeros(f)
        print("zeros    ", show(zeros) or "none", "| rest", show(rest))
    check = remainder("1000100101" + "00000", "110101")
    print("check    ", check)
    print("received ", remainder("1000100101" + check, "110101"))
```

```text
parcel    1 -15 -900 | rest 0
step 2    2 1 -4 | rest -10 7
f(50)     1 -25 -1250 -8500
zeros     1/2 -2 3 | rest 2
zeros     1 1 -2 3 | rest 1
zeros     none | rest 1 -75 0 50000
check     00011
received  00000
```

Read the lines against the lesson. The first three are Step 1, Step 2 and Step 4. In the fourth, the rest 2 is the leading coefficient: $$2\left(x - \tfrac{1}{2}\right)(x + 2)(x - 3)$$. The fifth finds the zero 1 twice, as Example 2 did. The sixth is Example 3: no rational zero, and the polynomial comes back whole. The last two are the paper's check bits and the receiver's remainder for a message without errors. In the function `remainder`, the sign `^=` is addition without carrying.

**Task.** Five check bits cannot catch every error. Count how many of the $$2^{15} - 1$$ possible error patterns on 15 bits leave the remainder 0 for the paper's divisor 110101, and find the smallest number of flipped bits among them. Before you run anything, predict the count from the paper's remark that an error passes exactly when it is a multiple of P.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def undetected(divisor, length):
    """Error patterns of this length that leave the remainder 0."""
    zero = "0" * (len(divisor) - 1)
    missed = []
    for number in range(1, 2**length):
        pattern = format(number, "b").zfill(length)
        if remainder(pattern, divisor) == zero:
            missed.append(pattern)
    return missed


missed = undetected("110101", 15)
fewest = min(pattern.count("1") for pattern in missed)
print(len(missed), "of", 2**15 - 1, "| fewest flipped bits:", fewest)
print(next(p for p in missed if p.count("1") == fewest))
```

```text
1023 of 32767 | fewest flipped bits: 4
000000000110101
```

The prediction: an error passes when it is a multiple of P, and the multiples of P of degree below 15 are the code words. There is one code word for each of the $$2^{10}$$ messages, and the message of all zeros gives no error at all. That leaves $$2^{10} - 1 = 1023$$ patterns, about 1 in 32, which is 1 in $$2^5$$ for five check bits. No error in one, two or three bits passes. The first pattern with four flipped bits that passes is the divisor itself.

</details>
