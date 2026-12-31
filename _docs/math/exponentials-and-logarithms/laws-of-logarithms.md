---
title: "Laws of Logarithms and Change of Base"
description: "Why the logarithm of a product is a sum, of a quotient a difference and of a power a multiple, and what has no such law. You learn to expand and condense expressions with logarithms, to work out logarithms from two or three that you know, to convert between natural, base-10 and base-2 logarithms, and to see what averaging logarithms really computes."
level: Beginner
time: 120 min
math: true
prereqs:
  - /math/exponentials-and-logarithms/logarithms/
next:
  - /math/exponentials-and-logarithms/exponential-and-logarithmic-equations/
---

## The problem

A program has to decide which of two texts is the more plausible piece of English. It gives every word a probability, and the probability of a text is the product of the probabilities of its words. For ordinary words these are numbers like 0.03.

For a text of 300 words the program multiplies 300 numbers of about 0.03 and prints the result.

```text
text A: 0.0
text B: 0.0
```

Both products are about $$10^{-457}$$. A computer's standard number type cannot hold a positive number much below $$10^{-323}$$. Anything smaller is stored as 0. One of the two texts may be a billion times more likely than the other, and the program cannot tell.

The arithmetic is right. The obvious method, "multiply them", fails all the same, since the numbers leave the range in which the machine, or a person with pencil and paper, can work with them.

The remedy is four hundred years old. In 1614 John Napier published a table that let astronomers replace every multiplication of long numbers by an addition, and it changed what a person could compute in a night. For three and a half centuries engineers carried the same idea in their pockets as a slide rule. Every system that handles probabilities today does the same thing: it stores the **logarithm** of each probability, and where it should multiply, it **adds**.

**Why does adding logarithms multiply the numbers? Which other operations get easier in the same way, and which do not?**

## Building the idea

### Step 1: A product becomes a sum

Take a table of powers of 2.

| Exponent | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Power of 2 | 1 | 2 | 4 | 8 | 16 | 32 | 64 | 128 | 256 | 512 | 1,024 |

To multiply 8 by 32, find them in the bottom row. Above them are the exponents 3 and 5. Add: $$3 + 5 = 8$$. Below the exponent 8 stands 256, and $$8 \cdot 32 = 256$$.

It works because of the first rule of powers in [lesson 1.2](/math/algebra-refresher/powers-roots-scientific-notation/): to multiply two powers of the same base, add the exponents. And "the exponent above a number" is, by [the last lesson](/math/exponentials-and-logarithms/logarithms/), its logarithm. So the rule can be said in the language of logarithms.

$$\log_b(x \cdot y) = \log_b x + \log_b y$$

In words: **the logarithm of a product is the sum of the logarithms.** The exponent needed for a product is the sum of the exponents needed for its factors.

A table of powers of 2 only multiplies powers of 2. But every positive number is some power of 10, with an exponent that need not be whole, and that is what Napier's successors tabulated. To multiply 4 by 5 with base 10:

$$\begin{aligned} &\log_{10} 4 + \log_{10} 5 \approx 0.602 + 0.699 = 1.301 \\[4pt] &\text{and}\quad 10^{1.301} \approx 20 \end{aligned}$$

The slide rule does this with two rulers. Each is marked so that the number y sits at the distance $$\log_{10} y$$ from the left end. Laying two lengths end to end adds them, and adding logarithms multiplies the numbers.

{% include figure.html name="laws-slide-rule" caption="A slide rule multiplying 4 by 5. The 1 of the upper ruler is set over the 4 of the lower. Under the 5 of the upper ruler, the lower ruler shows 20." %}

### Step 2: A quotient becomes a difference

Division is multiplication undone, and subtraction is addition undone. So the same idea gives

$$\log_b \frac{x}{y} = \log_b x - \log_b y$$

In the table of Step 1: $$\tfrac{512}{16}$$ has the exponents 9 and 4, and $$9 - 4 = 5$$ stands above 32.

One special case is used all the time. With $$x = 1$$, and $$\log_b 1 = 0$$:

$$\log_b \frac{1}{y} = -\log_b y$$

Turning a number upside down changes the sign of its logarithm. This is why the logarithm of a probability, a number between 0 and 1, is negative, and why papers so often write $$-\log p$$: it is the logarithm of $$\tfrac{1}{p}$$, a positive number.

### Step 3: A power becomes a multiple

What is the logarithm of $$x^3$$? It is a product of three equal factors, so by Step 1 its logarithm is $$\log_b x + \log_b x + \log_b x$$, three times the logarithm of x. The same holds for every exponent p, whole or not, positive or negative.

$$\log_b\left(x^p\right) = p \cdot \log_b x$$

In words: **an exponent inside a logarithm comes out as a factor in front.** Roots are included, since a root is a power: $$\log_b \sqrt{x} = \tfrac{1}{2} \log_b x$$.

This law is the reason why logarithms solve equations with an unknown exponent. In $$b^x = y$$, take the logarithm of both sides, to any base. The x comes down.

$$\begin{aligned} &\ln\left(b^x\right) = \ln y \\[4pt] &\text{so}\quad x \cdot \ln b = \ln y \\[4pt] &\text{so}\quad x = \frac{\ln y}{\ln b} \end{aligned}$$

That is the recipe of the last lesson, now in three short steps. "Take the logarithm of both sides" is allowed for the same reason as "add 3 to both sides": equal positive numbers have equal logarithms.

### Step 4: One level down

Put the three laws side by side with the operations they act on.

| On the numbers | On their logarithms | Law |
| --- | --- | --- |
| multiply: $$x \cdot y$$ | add | $$\log(xy) = \log x + \log y$$ |
| divide: $$\tfrac{x}{y}$$ | subtract | $$\log \tfrac{x}{y} = \log x - \log y$$ |
| raise to a power: $$x^p$$ | multiply by p | $$\log x^p = p \log x$$ |
| take a root: $$\sqrt[n]{x}$$ | divide by n | $$\log \sqrt[n]{x} = \tfrac{1}{n} \log x$$ |

Arithmetic has levels: adding at the bottom, multiplying above it (repeated adding), and powers above that (repeated multiplying). A logarithm moves every operation **one level down**. That is the whole content of the laws, and it is why logarithms made computing by hand possible: each operation is replaced by an easier one.

The laws hold for every base, as long as the same base is used throughout an equation. That is why the table leaves the base out. They need x and y to be positive, since only positive numbers have logarithms.

### Step 5: What has no law

The table has no row for a sum. One level below adding there is nothing.

$$\log(x + y) \quad \text{cannot be simplified.}$$

The three laws are so convenient that people invent more of them. Each of the following is false, and each has a true neighbour that it is confused with.

| False | Counterexample, base 10 | The true neighbour |
| --- | --- | --- |
| $$\log(x + y) = \log x + \log y$$ | $$\log 20 \approx 1.3$$, but $$\log 10 + \log 10 = 2$$ | $$\log(x \cdot y) = \log x + \log y$$ |
| $$\log(x \cdot y) = \log x \cdot \log y$$ | $$\log 100 = 2$$, but $$\log 10 \cdot \log 10 = 1$$ | the same law |
| $$\dfrac{\log x}{\log y} = \log \dfrac{x}{y}$$ | $$\tfrac{\log 1000}{\log 10} = 3$$, but $$\log 100 = 2$$ | $$\log x - \log y = \log \tfrac{x}{y}$$ |
| $$(\log x)^2 = 2 \log x$$ | $$(\log 1000)^2 = 9$$, but $$2 \log 1000 = 6$$ | $$\log\left(x^2\right) = 2 \log x$$ |

The third row deserves a second look. A quotient of two logarithms is not the logarithm of a quotient. It is something else, and useful: Step 7 shows that it is a logarithm to another base.

The fourth row is partly a matter of notation. $$\log x^2$$ means the logarithm of $$x^2$$. The square of the logarithm is written $$(\log x)^2$$ or $$\log^2 x$$. The power law applies to the first and not to the second.

<div class="callout callout-warn" markdown="1">
**Test a rule before you trust it.** With base 10 and the numbers 10, 100 and 1,000 a rule can be checked in your head in seconds, since their logarithms are 1, 2 and 3. A rule that fails for these numbers is false. A rule that passes is not proved: with $$x = y = 100$$ the false rule $$\log(xy) = \log x \cdot \log y$$ gives 4 on both sides, by the accident that $$2 + 2 = 2 \cdot 2$$. So test with two different numbers, and with a second pair if the first one agrees. Do this whenever a step with logarithms feels uncertain.
</div>

### Step 6: Expanding and condensing

The laws are used in two directions.

**Expanding** takes one logarithm of a complicated expression apart into simple logarithms. Work from the outside in: quotient, then products, then powers.

$$\ln \frac{x^2\,y}{\sqrt{z}} = \ln\left(x^2 y\right) - \ln \sqrt{z} = 2 \ln x + \ln y - \tfrac{1}{2} \ln z$$

Expanding shows what each quantity contributes. A formula in which things are multiplied and raised to powers becomes a sum of separate terms, one for each quantity, each with a plain number in front. A great many models in papers are stated in this expanded form.

**Condensing** goes the other way, and collects a sum of logarithms into a single one. Factors in front go back up as exponents first.

$$\begin{aligned} &2 \log_{10} x - 3 \log_{10} y + 1 \\[4pt] &\quad = \log_{10} x^2 - \log_{10} y^3 + \log_{10} 10 \\[4pt] &\quad = \log_{10} \frac{10\,x^2}{y^3} \end{aligned}$$

Notice the 1. A plain number can always be written as a logarithm: $$1 = \log_{10} 10$$, $$2 = \log_{10} 100$$, and with the natural logarithm $$1 = \ln e$$. Condensing is the first move when an equation has several logarithms in it, and the next lesson relies on it.

The laws also work when a logarithm stands in an exponent. Bring the factor back inside first, and then cancel with $$e^{\ln x} = x$$:

$$e^{p \ln x} = e^{\ln x^p} = x^p$$

so, for instance, $$e^{2 \ln 3} = 9$$ and $$e^{-\ln 5} = \tfrac{1}{5}$$.

### Step 7: Change of base

The last lesson found that $$\log_b y = \tfrac{\ln y}{\ln b}$$. Nothing in the argument depended on e. For any two bases b and c:

$$\log_b y = \frac{\log_c y}{\log_c b}$$

The proof is the power law, and it is in "Why it works". Read the formula this way: for a fixed pair of bases, the bottom is a constant. **Logarithms to two different bases differ by a constant factor, the same for every number.**

| To convert | Multiply by | Since |
| --- | --- | --- |
| $$\log_{10}$$ to ln | 2.303 | $$\ln 10 \approx 2.303$$ |
| ln to $$\log_{10}$$ | 0.4343 | $$\tfrac{1}{\ln 10}$$ |
| $$\log_{10}$$ to $$\log_2$$ | 3.322 | $$\log_2 10 \approx 3.322$$ |
| $$\log_2$$ to $$\log_{10}$$ | 0.3010 | $$\log_{10} 2$$ |
| ln to $$\log_2$$ | 1.443 | $$\tfrac{1}{\ln 2}$$ |
| $$\log_2$$ to ln | 0.6931 | $$\ln 2$$ |

{% include figure.html name="log-three-bases" caption="The three curves of the last lesson are one curve, stretched upwards by three different factors. At every x, the base-2 curve is 1.443 times as high as the ln curve and 3.322 times as high as the base-10 curve." %}

A change of base is a change of unit, like going from metres to feet. Three consequences follow.

- A calculator needs only one logarithm key. $$\log_5 100 = \tfrac{\ln 100}{\ln 5} = \tfrac{4.605}{1.609} \approx 2.861$$.
- When a computer scientist says that an algorithm takes "about log n steps" and does not give a base, nothing is missing. Another base changes the count by a constant factor, and such statements are meant up to a constant factor.
- Swapping the base and the number turns the logarithm upside down: $$\log_b c = \tfrac{1}{\log_c b}$$. For instance $$\log_{10} 2 \approx 0.301$$ and $$\log_2 10 \approx 3.32$$, and their product is 1.

### Step 8: What the laws buy you

**Many logarithms from a few.** From $$\log_{10} 2 \approx 0.301$$ and $$\log_{10} 3 \approx 0.477$$ alone:

| Number | Built as | $$\log_{10}$$ |
| --- | --- | --- |
| 4 | $$2^2$$ | $$2 \cdot 0.301 = 0.602$$ |
| 5 | $$\tfrac{10}{2}$$ | $$1 - 0.301 = 0.699$$ |
| 6 | $$2 \cdot 3$$ | $$0.301 + 0.477 = 0.778$$ |
| 8 | $$2^3$$ | 0.903 |
| 9 | $$3^2$$ | 0.954 |
| 1.5 | $$\tfrac{3}{2}$$ | $$0.477 - 0.301 = 0.176$$ |

Only 7 is missing from the digits, and problem 12 gets it. This is how the old tables were built, and it is how you can estimate a logarithm in your head.

**Products that are too large or too small to write.** The program of the opening should add logarithms. 300 words with $$\log_{10} 0.03 \approx -1.523$$ each give a sum of about −457. That is an ordinary number, and it is the logarithm of the product $$10^{-457}$$. Two texts are compared by comparing their sums. Example 2 does this on a small scale.

**The right average for factors.** The average of the logarithms of some numbers is the logarithm of their **geometric mean**, the nth root of their product.

$$\frac{\ln x_1 + \ln x_2 + \dots + \ln x_n}{n} = \ln \sqrt[n]{x_1\,x_2 \cdots x_n}$$

Each step is a law: the sum of the logarithms is the logarithm of the product, and dividing by n takes the nth root. The geometric mean is the right average for quantities that multiply, such as yearly growth factors. It is the wrong one for quantities that add. Example 3 and problem 7 are about the difference.

## Why it works

**The product law.** Let $$m = \log_b x$$ and $$n = \log_b y$$. By the definition, $$b^m = x$$ and $$b^n = y$$. Multiply them.

$$x \cdot y = b^m \cdot b^n = b^{m + n}$$

So the exponent that b needs to give $$x \cdot y$$ is $$m + n$$. That is the statement $$\log_b(xy) = \log_b x + \log_b y$$. The law for logarithms is the law for exponents, $$b^m b^n = b^{m+n}$$, read from the other side.

**The quotient law.** In the same way $$\tfrac{x}{y} = \tfrac{b^m}{b^n} = b^{m - n}$$.

**The power law.** With $$b^m = x$$: $$x^p = \left(b^m\right)^p = b^{m \cdot p}$$. The exponent that b needs to give $$x^p$$ is $$p \cdot m$$. This uses the rule for a power of a power, which lesson 1.2 extended to fractions and lesson 4.1 to every real exponent, so p may be any real number.

Each law for logarithms is one rule for powers in disguise.

| Rule for powers | Law for logarithms |
| --- | --- |
| $$b^m \cdot b^n = b^{m+n}$$ | $$\log(xy) = \log x + \log y$$ |
| $$\tfrac{b^m}{b^n} = b^{m-n}$$ | $$\log \tfrac{x}{y} = \log x - \log y$$ |
| $$\left(b^m\right)^p = b^{mp}$$ | $$\log x^p = p \log x$$ |
| $$b^0 = 1$$ | $$\log 1 = 0$$ |

**Why a sum has no law.** There is no rule for $$b^m + b^n$$ either. A sum of two powers is in general not a power with a simple exponent: $$2^3 + 2^5 = 40$$, which is not a whole power of 2. With no rule for powers to start from, no law for logarithms comes out.

**Change of base.** Let $$x = \log_b y$$, so $$b^x = y$$. Take the logarithm to the base c of both sides and use the power law.

$$\begin{aligned} &\log_c\left(b^x\right) = \log_c y \\[4pt] &\text{so}\quad x \cdot \log_c b = \log_c y \\[4pt] &\text{so}\quad x = \frac{\log_c y}{\log_c b} \end{aligned}$$

**Why the mean of the logarithms is the logarithm of the geometric mean.** By the product law the sum of the logarithms is $$\ln(x_1 x_2 \cdots x_n)$$. By the power law, dividing by n is the same as raising the product to the power $$\tfrac{1}{n}$$.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** If you are unsure of a law, write the numbers as powers of the base, $$x = b^m$$ and $$y = b^n$$, and do the operation on the powers. What happens to the exponents is the law. And test with 10, 100 and 1,000.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Everything from two numbers

Given only $$\log_{10} 2 \approx 0.3010$$ and $$\log_{10} 3 \approx 0.4771$$, find $$\log_{10}$$ of (a) 72   (b) 0.25   (c) $$\sqrt{3}$$   (d) 1.5. Then (e) find how many digits $$2^{64}$$ has.

**Asked.** Four logarithms without a calculator, and a count of digits.

**Plan.** Write each number with factors of 2, 3 and 10 only. Then every multiplication becomes an addition and every exponent a factor.

**Work.**

(a) $$72 = 8 \cdot 9 = 2^3 \cdot 3^2$$. So $$\log_{10} 72 = 3 \cdot 0.3010 + 2 \cdot 0.4771 = 0.9030 + 0.9542 = 1.8572$$.

(b) $$0.25 = \tfrac{1}{4} = 2^{-2}$$. So the logarithm is $$-2 \cdot 0.3010 = -0.6020$$.

(c) $$\sqrt{3} = 3^{1/2}$$. So the logarithm is $$\tfrac{1}{2} \cdot 0.4771 \approx 0.2386$$.

(d) $$1.5 = \tfrac{3}{2}$$. So the logarithm is $$0.4771 - 0.3010 = 0.1761$$.

(e) $$\log_{10} 2^{64} = 64 \cdot 0.3010 = 19.264$$. So $$2^{64} = 10^{19.264}$$, a number between $$10^{19}$$ and $$10^{20}$$. It has 20 digits.

**Close.** **Check.** The signs and sizes are right: 72 is between 10 and 100 and its logarithm between 1 and 2, and 0.25 is below 1 with a negative logarithm. The calculator has 1.8573, −0.6021, 0.2386 and 0.1761. And $$2^{64} = 18{,}446{,}744{,}073{,}709{,}551{,}616$$, which has 20 digits.

**Answer:** 1.8572, −0.6020, 0.2386 and 0.1761, and $$2^{64}$$ has 20 digits. Two logarithms and three laws gave everything. The first four results are off by at most one unit in the fourth decimal. The logarithm in (e) is off by more, 19.264 against the true 19.266, because the factor 64 multiplies the rounding error too. Here that does no harm, since only the 19 is needed.

### Example 2: Comparing two products by their logarithms

Two models each give probabilities to the four words of a short sentence.

| Word | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| Model A | 0.2 | 0.05 | 0.1 | 0.5 |
| Model B | 0.1 | 0.1 | 0.1 | 0.2 |

(a) Which model gives the sentence the higher probability, and by what factor? Work with sums of logarithms to base 10, using $$\log_{10} 2 \approx 0.301$$. (b) A text has 300 words with an average $$\log_{10}$$ probability of −1.523 per word. What is the logarithm of its probability, and what is the probability?

**Asked.** A comparison of two products through their logarithms, and one product that is too small to store.

**Plan.** Find the logarithm of each probability with the laws. Add them for each model. A difference of the two sums is the logarithm of the ratio of the two products.

<details class="check" markdown="1">
<summary>Your move: find the logarithms of 0.2, 0.05, 0.1 and 0.5 from the one given value. Then open.</summary>

Write each with factors of 2 and 10.

- $$0.2 = \tfrac{2}{10}$$: $$0.301 - 1 = -0.699$$.
- $$0.05 = \tfrac{1}{20} = \tfrac{1}{2 \cdot 10}$$: $$-(0.301 + 1) = -1.301$$.
- $$0.1 = 10^{-1}$$: −1.
- $$0.5 = \tfrac{1}{2}$$: −0.301.

</details>

<details class="check" markdown="1">
<summary>Your move: add for each model, compare, and turn the difference into a factor. Then open.</summary>

Model A: $$-0.699 - 1.301 - 1 - 0.301 = -3.301$$.

Model B: $$-1 - 1 - 1 - 0.699 = -3.699$$.

Model A has the larger sum, which here means the less negative one, so it gives the sentence the higher probability. The difference is $$-3.301 - (-3.699) = 0.398$$. A difference of logarithms is the logarithm of a quotient, so the probabilities differ by the factor $$10^{0.398} \approx 2.5$$.

</details>

<details class="check" markdown="1">
<summary>Your move: do part (b), check and close. Then open.</summary>

(b) The logarithm of a product is the sum of the logarithms: $$300 \cdot (-1.523) = -456.9$$. The probability is $$10^{-456.9}$$. Split the exponent into a whole part and a rest between 0 and 1: $$-456.9 = -457 + 0.1$$, and $$10^{0.1} \approx 1.26$$. So the probability is about $$1.3 \times 10^{-457}$$.

**Check.** Multiply directly in (a): model A gives $$0.2 \cdot 0.05 \cdot 0.1 \cdot 0.5 = 0.0005$$, and model B gives $$0.1 \cdot 0.1 \cdot 0.1 \cdot 0.2 = 0.0002$$. Their quotient is 2.5. And $$10^{-3.301} \approx 0.0005$$.

**Answer:** model A, by a factor of 2.5. The text of 300 words has a probability of about $$1.3 \times 10^{-457}$$, with the logarithm −456.9. The product cannot be stored, and its logarithm is a number of ordinary size. Sums of logarithms can be compared and subtracted, and nothing is lost: the larger sum belongs to the larger product, since the logarithm rises with its input.

</details>

### Example 3: Off the happy path. The average that came out seventy times too small

A laboratory counts the bacteria in three water samples from a lake: 100, 1,000 and 1,000,000 per litre. The counts span four factors of ten, so the analyst works with their logarithms to base 10, as the laboratory's manual says. The analyst averages the three logarithms, turns the average back into a number, and reports it as "the average count per litre". A colleague needs the total number of bacteria in 3,000 litres drawn in equal parts from the three places, and multiplies the reported average by 3,000.

What did the analyst report, and what does the colleague need?

**Asked.** Two "averages" of the same three numbers, and which of them answers the colleague's question.

**Plan.** Follow the analyst's steps with the laws. Then compute the colleague's total directly.

Here is the plan. Work it before you open the solution.

<details class="check" markdown="1">
<summary>Solution</summary>

**Work.** The logarithms are 2, 3 and 6. Their average is $$\tfrac{2 + 3 + 6}{3} = \tfrac{11}{3} \approx 3.667$$, and $$10^{3.667} \approx 4{,}642$$. By Step 8 this is the geometric mean:

$$\sqrt[3]{100 \cdot 1{,}000 \cdot 1{,}000{,}000} = \sqrt[3]{10^{11}} \approx 4{,}642$$

The ordinary mean is $$\tfrac{100 + 1{,}000 + 1{,}000{,}000}{3} = 333{,}700$$.

{% include figure.html name="laws-geomean" caption="The three counts on a scale of factors of ten. The geometric mean is their balance point on this scale. The ordinary mean is their balance point on a plain scale, where the largest count outweighs the others." %}

**The wrong turn.** The colleague's total is a **sum**: 1,000 litres from each place hold $$100{,}000 + 1{,}000{,}000 + 1{,}000{,}000{,}000 = 1{,}001{,}100{,}000$$ bacteria. That is 3,000 times the ordinary mean. With the reported figure the colleague gets $$3{,}000 \cdot 4{,}642 \approx 13{,}900{,}000$$, which is too small by a factor of 72.

Nobody miscalculated. The analyst believed that averaging the logarithms and going back gives the average. It does not, since the logarithm of a sum is not the sum of the logarithms. It gives another quantity with its own meaning.

*How to notice:* try it on two numbers that you can do in your head. The average of 1 and 100 is 50.5. Their logarithms are 0 and 2, with the average 1, and $$10^1 = 10$$. Ten is the number that is the same **factor** away from both, and 50.5 is the number that is the same **distance** away from both. Whenever a result was obtained "on a log scale", ask which of the two the question needs.

**Check.** $$\tfrac{333{,}700}{4{,}642} \approx 72$$. And the geometric mean is never larger than the ordinary mean, which Stage 5 proves. So a figure obtained through logarithms can only be too small for a total, never too large.

**Answer:** the analyst reported the geometric mean, 4,642 per litre. It answers the question "what is a typical count?", and it is a sensible answer, since two of the three samples lie far closer to it than to 333,700. The colleague needs the ordinary mean, 333,700 per litre, since a total is a sum. A report should say which mean it gives. In a paper, the words "geometric mean" or "mean of the log-transformed values" tell you that it is the first kind.

</details>

## What people get wrong

- **"$$\log(x + y) = \log x + \log y$$."** The law is for products. A sum inside a logarithm stays as it is. *How to notice:* $$\log_{10}(10 + 10) \approx 1.3$$, not 2.
- **"$$\log(xy) = \log x \cdot \log y$$."** The logarithms are added, not multiplied. *How to notice:* $$\log_{10}(10 \cdot 10) = 2$$, not 1.
- **"$$\tfrac{\log x}{\log y} = \log x - \log y$$."** A difference of logarithms is the logarithm of a quotient. A quotient of logarithms is a change of base, $$\log_y x$$. *How to notice:* $$\tfrac{\log_{10} 1000}{\log_{10} 10} = 3$$, while the difference is 2.
- **"$$(\ln x)^2 = 2 \ln x$$."** The power law is for a power inside the logarithm, $$\ln\left(x^2\right)$$. *How to notice:* look at where the exponent stands, and put brackets in before you move anything.
- **"$$-\ln x = \ln(-x)$$."** The minus sign in front turns the number upside down: $$-\ln x = \ln \tfrac{1}{x}$$. And $$\ln(-x)$$ does not exist for positive x. *How to notice:* $$-\ln 2 \approx -0.693$$ is the logarithm of 0.5.
- **"$$e^{\ln x + \ln y} = x + y$$."** The sum of logarithms is the logarithm of the product, so the result is $$x \cdot y$$. In the same way $$e^{2 \ln x}$$ is $$x^2$$, not 2x. *How to notice:* condense the exponent into one logarithm before you cancel it against the e.
- **"A logarithm to another base is a different kind of function."** It is the same function in another unit. *How to notice:* divide two logarithms of the same number in different bases. The quotient is the same constant for every number.
- **"Averaging the logarithms and going back gives the average."** It gives the geometric mean, which is smaller. *How to notice:* try 1 and 100.

## Your turn

Thirteen problems. Before each step with a logarithm, name the law that you use. If no law fits, do not invent one: test with 10, 100 and 1,000.

### Warm-up

**1.** Use only $$\log_{10} 2 \approx 0.301$$, $$\log_{10} 3 \approx 0.477$$ and $$\log_{10} 7 \approx 0.845$$. Find $$\log_{10}$$ of (a) 14   (b) 3.5   (c) 49   (d) $$\sqrt{7}$$   (e) 210   (f) $$\tfrac{1}{8}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$14 = 2 \cdot 7$$: $$0.301 + 0.845 = 1.146$$. (b) $$3.5 = \tfrac{7}{2}$$: $$0.845 - 0.301 = 0.544$$. (c) $$49 = 7^2$$: $$2 \cdot 0.845 = 1.690$$. (d) $$\sqrt{7} = 7^{1/2}$$: $$\tfrac{0.845}{2} \approx 0.423$$. (e) $$210 = 3 \cdot 7 \cdot 10$$: $$0.477 + 0.845 + 1 = 2.322$$. (f) $$\tfrac{1}{8} = 2^{-3}$$: $$-3 \cdot 0.301 = -0.903$$.

**Check.** Each logarithm has the right whole part: 14 and 49 are between 10 and 100, 210 is between 100 and 1,000, and 3.5 and $$\sqrt{7}$$ are between 1 and 10. $$\tfrac{1}{8}$$ is between 0.1 and 1, and −0.903 is between −1 and 0.

**Answer:** 1.146, 0.544, 1.690, 0.423, 2.322 and −0.903.

</details>

**2.** Expand into the simplest logarithms. (a) $$\ln\left(x^2 y\right)$$   (b) $$\log_2 \dfrac{8x}{y}$$   (c) $$\ln \sqrt{\dfrac{x}{y}}$$   (d) $$\log_{10}\left(100\,x^3\right)$$   (e) $$\ln \dfrac{1}{x^4}$$   (f) $$\ln\left(e^2 x\right)$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$2 \ln x + \ln y$$. (b) $$\log_2 8 + \log_2 x - \log_2 y = 3 + \log_2 x - \log_2 y$$. (c) $$\tfrac{1}{2}(\ln x - \ln y) = \tfrac{1}{2} \ln x - \tfrac{1}{2} \ln y$$. (d) $$\log_{10} 100 + 3 \log_{10} x = 2 + 3 \log_{10} x$$. (e) $$\ln x^{-4} = -4 \ln x$$. (f) $$\ln e^2 + \ln x = 2 + \ln x$$.

**Check.** Test (b) with $$x = 4$$ and $$y = 2$$: $$\log_2 \tfrac{32}{2} = \log_2 16 = 4$$, and $$3 + 2 - 1 = 4$$. Test (d) with $$x = 10$$: $$\log_{10} 100{,}000 = 5$$, and $$2 + 3 = 5$$.

**Answer:** as listed. A plain factor inside the logarithm, such as the 8 in (b) and the 100 in (d), comes out as a plain number that is added. An exponent inside comes out as a factor in front.

</details>

**3.** Condense into a single logarithm, or a number. (a) $$\ln 3 + \ln 5$$   (b) $$2 \log_{10} x - \log_{10} y$$   (c) $$\tfrac{1}{2} \ln 16 - \ln 2$$   (d) $$\log_2 40 - \log_2 5$$   (e) $$3 \ln x + 2$$   (f) $$\log_{10} 2 + \log_{10} 50$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\ln 15$$. (b) $$\log_{10} \dfrac{x^2}{y}$$. (c) $$\ln \sqrt{16} - \ln 2 = \ln \tfrac{4}{2} = \ln 2$$. (d) $$\log_2 \tfrac{40}{5} = \log_2 8 = 3$$. (e) $$\ln x^3 + \ln e^2 = \ln\left(e^2 x^3\right)$$. (f) $$\log_{10} 100 = 2$$.

**Check.** (a) $$1.0986 + 1.6094 = 2.7080$$, and $$\ln 15 \approx 2.7081$$. (f) $$0.301 + 1.699 = 2$$.

**Answer:** $$\ln 15$$, $$\log_{10} \tfrac{x^2}{y}$$, $$\ln 2$$, 3, $$\ln\left(e^2 x^3\right)$$ and 2. In (d) and (f) neither logarithm is a round number, and their combination is.

</details>

**4.** True or false for all positive a and b for which both sides exist? Give a counterexample for each false one. (a) $$\ln(a + b) = \ln a + \ln b$$   (b) $$\ln(ab) = \ln a + \ln b$$   (c) $$(\ln a)^2 = 2 \ln a$$   (d) $$\dfrac{\ln a}{\ln b} = \ln \dfrac{a}{b}$$   (e) $$\ln \dfrac{a}{b} = -\ln \dfrac{b}{a}$$   (f) $$\log_a b = \dfrac{1}{\log_b a}$$   (g) $$\ln\left(a^b\right) = (\ln a)^b$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) False. $$a = b = 1$$: $$\ln 2 \approx 0.693$$, but $$0 + 0 = 0$$.

(b) True. The product law.

(c) False. $$a = e^3$$: $$3^2 = 9$$, but $$2 \cdot 3 = 6$$.

(d) False. $$a = e^3$$ and $$b = e$$: $$\tfrac{3}{1} = 3$$, but $$\ln e^2 = 2$$.

(e) True. $$\tfrac{a}{b}$$ and $$\tfrac{b}{a}$$ are each the other turned upside down, and that changes the sign of the logarithm.

(f) True, for a and b other than 1. By the change of base, $$\log_a b = \tfrac{\ln b}{\ln a}$$ and $$\log_b a = \tfrac{\ln a}{\ln b}$$.

(g) False. $$a = e$$ and $$b = 2$$: $$\ln e^2 = 2$$, but $$1^2 = 1$$. The true law is $$\ln\left(a^b\right) = b \ln a$$.

**Check.** For (f) with numbers: $$\log_2 8 = 3$$ and $$\log_8 2 = \tfrac{1}{3}$$.

**Answer:** (b), (e) and (f) are true. The others are false, and powers of e make the quickest counterexamples, since their natural logarithms are whole numbers.

</details>

**5.** (a) Find $$\log_2 10$$, $$\log_5 100$$ and $$\log_3 0.5$$ with the ln key. (b) A paper reports $$\ln x = 4.2$$. What is $$\log_{10} x$$? (c) A chemist reports $$\log_{10} x = 3$$. What is ln x? (d) A value has $$\log_2 x = 16$$. What is $$\log_{10} x$$, and how many digits does x have?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\tfrac{\ln 10}{\ln 2} = \tfrac{2.3026}{0.6931} \approx 3.322$$. $$\tfrac{\ln 100}{\ln 5} = \tfrac{4.6052}{1.6094} \approx 2.861$$. $$\tfrac{\ln 0.5}{\ln 3} = \tfrac{-0.6931}{1.0986} \approx -0.631$$.

(b) $$\log_{10} x = \tfrac{4.2}{2.303} \approx 1.824$$.

(c) $$\ln x = 3 \cdot 2.3026 \approx 6.908$$.

(d) $$\log_{10} x = 16 \cdot 0.3010 = 4.816$$. So x is between $$10^4$$ and $$10^5$$ and has 5 digits.

**Check.** (a) $$5^{2.861} \approx 100$$, and $$3^{-0.631} \approx 0.5$$. (d) $$x = 2^{16} = 65{,}536$$, which has 5 digits.

**Answer:** 3.322, 2.861 and −0.631. Then 1.824, 6.908, and 4.816 with 5 digits.

</details>

### In the wild

**6.** A spam filter multiplies one probability for every word of a message. Take every word to have the probability 0.03. A computer stores any positive number below about $$10^{-323}$$ as 0. (a) What is $$\log_{10}$$ of the product for 200 words, and what is the product? (b) From how many words on is the product stored as 0? (c) What should the filter store, and what is that value for 1,000 words?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\log_{10} 0.03 = \log_{10} 3 - 2 \approx -1.523$$. For 200 words: $$200 \cdot (-1.523) = -304.6$$. The product is $$10^{-304.6} = 10^{0.4} \cdot 10^{-305} \approx 2.5 \times 10^{-305}$$.

(b) The product is $$10^{-1.523\,n}$$ for n words. It falls below $$10^{-323}$$ when $$1.523\,n > 323$$, that is $$n > 212.1$$. From 213 words on, the product is stored as 0.

(c) The sum of the logarithms. For 1,000 words it is −1,523, a number that any machine can hold.

**Check.** With 212 words the exponent is $$-1.523 \cdot 212 \approx -322.9$$, just inside the limit, and with 213 words it is −324.4, outside.

**Answer:** −304.6, or about $$2.5 \times 10^{-305}$$. Messages of 213 words or more all get the product 0. The filter should add logarithms and compare the sums.

</details>

**7.** A fund's value changed by +30%, −20%, +10% and +25% in four years. (a) By what factor did it grow in the four years together? (b) A brochure states the "average yearly growth" as the mean of the four percentages. What is that, and what would four years of it give? (c) Find the true average yearly growth: the one rate that gives the same result if applied in every year. Do it with a fourth root, and again with the mean of the natural logarithms.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The factors multiply: $$1.30 \cdot 0.80 \cdot 1.10 \cdot 1.25 = 1.43$$.

(b) $$\tfrac{30 - 20 + 10 + 25}{4} = 11.25\%$$. Four years of it would give $$1.1125^4 \approx 1.532$$, not 1.43.

(c) The rate must have a factor g with $$g^4 = 1.43$$: $$g = 1.43^{1/4} \approx 1.0935$$, growth by 9.35% a year.

With logarithms: $$\ln 1.30 \approx 0.2624$$, $$\ln 0.80 \approx -0.2231$$, $$\ln 1.10 \approx 0.0953$$ and $$\ln 1.25 \approx 0.2231$$. Their sum is 0.3577 and their mean 0.0894. Then $$e^{0.0894} \approx 1.0935$$.

**Check.** $$1.0935^4 \approx 1.430$$. The sum of the logarithms, 0.3577, is ln 1.43. And the logarithms of 0.80 and of 1.25 cancel exactly, since $$0.80 \cdot 1.25 = 1$$: a fall of 20% is undone by a rise of 25%.

**Answer:** the fund grew by the factor 1.43. The brochure's 11.25% is the mean of the percentages, and it overstates the growth. The true average is 9.35% a year, the geometric mean of the factors. The mean of the logarithms, 0.0894, is the average rate constant in the sense of lesson 4.2.

</details>

**8.** By Shannon's measure in the last lesson, one choice among N equally likely possibilities carries $$\log_2 N$$ bits. (a) One symbol is chosen from 8 and another from 32. How many combinations are there, and how many bits? (b) A password has 8 characters, each chosen at random from 62 letters and digits. How many bits? (c) A passphrase has 4 words, each chosen at random from a list of 7,776 words. How many bits? (d) Which is harder to guess, and by what factor?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$8 \cdot 32 = 256$$ combinations, and $$\log_2 8 + \log_2 32 = 3 + 5 = 8$$ bits. The combinations multiply and the bits add.

(b) There are $$62^8$$ passwords. By the power law, $$\log_2 62^8 = 8 \cdot \log_2 62 = 8 \cdot \tfrac{\ln 62}{\ln 2} \approx 8 \cdot 5.954 \approx 47.6$$ bits.

(c) $$\log_2 7{,}776^4 = 4 \cdot \log_2 7{,}776 \approx 4 \cdot 12.925 = 51.7$$ bits.

(d) The passphrase has $$51.7 - 47.6 = 4.1$$ bits more. A difference of logarithms is the logarithm of a ratio: there are about $$2^{4.1} \approx 17$$ times as many passphrases as passwords.

**Check.** Directly: $$62^8 \approx 2.18 \times 10^{14}$$ and $$7{,}776^4 \approx 3.66 \times 10^{15}$$, with the ratio 16.7.

**Answer:** 256 combinations and 8 bits. The password has 47.6 bits and the passphrase 51.7 bits, so the four words are about 17 times harder to guess than the eight characters.

</details>

**9.** One book says that a search takes $$\log_2 n$$ steps, and another, about the same search, says "about $$\log_{10} n$$, up to a constant". (a) For $$n = 10^6$$, find both numbers and their ratio. (b) Find the ratio for $$n = 10^9$$. (c) The data grows from $$10^6$$ entries to $$10^{12}$$, the square of what it was. What happens to the number of steps? (d) What would happen to the steps of a method that needs n steps?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\log_{10} 10^6 = 6$$ and $$\log_2 10^6 = 6 \cdot 3.322 \approx 19.93$$. The ratio is 3.322.

(b) 9 and 29.9, with the same ratio. By the change of base the ratio is $$\log_2 10$$ for every n. The two books agree.

(c) By the power law, $$\log\left(n^2\right) = 2 \log n$$: the number of steps doubles, from about 20 to about 40.

(d) It would grow from $$10^6$$ to $$10^{12}$$ steps, a million times as many.

**Check.** $$\log_2 10^{12} = 12 \cdot 3.322 \approx 39.9$$, twice 19.93.

**Answer:** 6 and 19.93, always in the ratio 3.322. Squaring the amount of data only doubles the steps of a logarithmic search. That is the power law at work.

</details>

**10.** Find the mistakes. A student's notes contain these two lines.

$$\begin{aligned} \log_{10}(1{,}000 + 100) &= \log_{10} 1{,}000 \\[4pt] &\quad {} + \log_{10} 100 \\[4pt] &= 3 + 2 \\[4pt] &= 5 \end{aligned}$$

$$\frac{\log_2 12}{\log_2 4} = \log_2 \frac{12}{4} = \log_2 3 \approx 1.585$$

(a) Give the correct value of each left side. (b) Name the false rule in each line and the true rule that it was confused with. (c) What is the second left side, as a single logarithm?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) First line: $$\log_{10} 1{,}100 = \log_{10} 1.1 + 3 \approx 3.041$$. Second line: $$\log_2 12 = \log_2 4 + \log_2 3 \approx 2 + 1.585 = 3.585$$, and $$\tfrac{3.585}{2} \approx 1.792$$.

(b) The first line used "the logarithm of a sum is the sum of the logarithms". The true rule is for a product: $$3 + 2 = 5$$ is the logarithm of $$1{,}000 \cdot 100 = 100{,}000$$. The second line used "a quotient of logarithms is the logarithm of the quotient". The true rule is for a difference: $$\log_2 12 - \log_2 4 = \log_2 3$$.

(c) By the change of base, $$\tfrac{\log_2 12}{\log_2 4} = \log_4 12$$.

**Check.** $$10^5 = 100{,}000$$ is far from 1,100, so 5 could not be right. And $$4^{1.792} \approx 12.0$$.

**Answer:** 3.041 and 1.792. A sum inside a logarithm cannot be taken apart, and a quotient of two logarithms is a logarithm to another base.

</details>

### Stretch

**11.** (a) Show that $$\log_a b \cdot \log_b c = \log_a c$$ for positive a, b, c other than 1. (b) Without a calculator, find $$\log_2 3 \cdot \log_3 4 \cdot \log_4 5 \cdot \log_5 6 \cdot \log_6 7 \cdot \log_7 8$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Write both factors with natural logarithms, by the change of base.

$$\log_a b \cdot \log_b c = \frac{\ln b}{\ln a} \cdot \frac{\ln c}{\ln b} = \frac{\ln c}{\ln a} = \log_a c$$

The $$\ln b$$ cancels.

(b) Apply (a) five times. Each inner base cancels against the number before it, and what is left is $$\log_2 8 = 3$$.

**Check.** With the calculator: $$1.585 \cdot 1.262 \cdot 1.161 \cdot 1.113 \cdot 1.086 \cdot 1.069 \approx 3.00$$.

**Answer:** 3. In words, (a) says: if b is a to the power p, and c is b to the power q, then c is a to the power pq. Exponents multiply along a chain.

</details>

**12.** The table of Step 8 had no entry for 7. Use $$\log_{10} 2 \approx 0.3010$$ and $$\log_{10} 3 \approx 0.4771$$. (a) Estimate $$\log_{10} 7$$ from $$7^2 = 49 \approx 50$$. (b) Estimate it from $$7^4 = 2{,}401 \approx 2{,}400$$. (c) The true value is 0.84510. Which estimate is better, and why?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$50 = \tfrac{100}{2}$$, so $$\log_{10} 50 = 2 - 0.3010 = 1.6990$$. Then $$2 \log_{10} 7 \approx 1.6990$$ and $$\log_{10} 7 \approx 0.8495$$.

(b) $$2{,}400 = 2^3 \cdot 3 \cdot 100$$, so $$\log_{10} 2{,}400 = 3 \cdot 0.3010 + 0.4771 + 2 = 3.3801$$. Then $$4 \log_{10} 7 \approx 3.3801$$ and $$\log_{10} 7 \approx 0.8450$$.

(c) The second is far better: it is off by 0.0001, and the first by 0.0044. The reason is the size of the step that was waved through. 50 is 2% more than 49, while 2,400 is only 0.04% less than 2,401. A relative error of x in the number is an error of about $$\tfrac{x}{2.303}$$ in its $$\log_{10}$$, by $$\ln(1 + x) \approx x$$ and the change of base. For (a) that is $$\tfrac{0.0204}{2.303} \approx 0.0089$$, which is then halved, since the logarithm of 49 is twice that of 7: 0.0044.

**Check.** $$10^{0.8450} \approx 6.998$$ and $$10^{0.8495} \approx 7.071$$.

**Answer:** 0.8495 and 0.8450, against the true 0.8451. A nearly exact relation between small primes, such as $$7^4 \approx 2^3 \cdot 3 \cdot 10^2$$, gives a logarithm to four decimals by hand.

</details>

**13.** There is no law for the logarithm of a sum, but there is a way to work with one. (a) Show that $$\ln(a + b) = \ln a + \ln\left(1 + \tfrac{b}{a}\right)$$ for positive a and b. (b) Two probabilities are known only through their logarithms, $$\ln p = -1{,}000$$ and $$\ln q = -1{,}001$$. Neither can be stored. Find $$\ln(p + q)$$. (c) Of two positive numbers x and y you know only that $$\ln x + \ln y = 5$$. Find $$x \cdot y$$, and find $$x + y$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Factor a out of the sum: $$a + b = a \cdot \left(1 + \tfrac{b}{a}\right)$$. Now the inside is a product, and the product law applies.

(b) $$\tfrac{q}{p}$$ has the logarithm $$\ln q - \ln p = -1$$, so $$\tfrac{q}{p} = e^{-1} \approx 0.3679$$. By (a):

$$\begin{aligned} \ln(p + q) &= \ln p + \ln\left(1 + e^{-1}\right) \\[4pt] &= -1{,}000 + \ln 1.3679 \end{aligned}$$

Since $$\ln 1.3679 \approx 0.3133$$, this is −999.687.

At no point was p or q itself needed, only their ratio.

(c) $$\ln(xy) = 5$$, so $$xy = e^5 \approx 148.4$$. The sum cannot be found. $$x = 1$$ and $$y = e^5$$ give 149.4, and $$x = y = e^{2.5}$$ give 24.4. Both pairs have the same sum of logarithms.

**Check.** In (b), the result must lie a little above the larger of the two logarithms, since $$p + q$$ is a little more than p, and less than $$\ln(2p) = -1{,}000 + 0.693$$, since $$q < p$$. It does: −999.687.

**Answer:** $$\ln(p + q) \approx -999.687$$. The product in (c) is $$e^5$$, and the sum cannot be decided. A sum of logarithms fixes a product and nothing more. The trick in (b) is how programs add probabilities that they hold as logarithms, and it goes by the name "log-sum-exp".

</details>

## In a paper

The last lesson quoted the first page of Claude Shannon's "A Mathematical Theory of Communication" (1948) on the bit. The same page goes on to the other bases, and it does so with the formula of Step 7:

> If the base 10 is used the units may be called decimal digits. Since
>
> $$\log_2 M = \log_{10} M / \log_{10} 2 = 3.32 \log_{10} M,$$
>
> a decimal digit is about $$3\tfrac{1}{3}$$ bits. A digit wheel on a desk computing machine has ten stable positions and therefore has a storage capacity of one decimal digit. In analytical work where integration and differentiation are involved the base e is sometimes useful. The resulting units of information will be called natural units.

Among his reasons for using a logarithm at all, a little earlier on the page:

> One feels, for example, that two punched cards should have twice the capacity of one for information storage

Read it with this lesson.

- **"$$\log_2 M = \log_{10} M / \log_{10} 2$$"** is the change of base, with $$b = 2$$ and $$c = 10$$. The bottom is the constant 0.3010, and dividing by it is multiplying by 3.32. The three units, bits, decimal digits and natural units, are one quantity in three scales, with the factors of the table in Step 7.
- **"two punched cards should have twice the capacity of one"** is the product law. If one card can be punched in M ways, two cards can be punched in $$M \cdot M = M^2$$ ways. The number of ways is squared, and the logarithm is doubled: $$\log M^2 = 2 \log M$$. A measure that should add when devices are put side by side has to be a logarithm of the number of states.
- **"where integration and differentiation are involved the base e is sometimes useful"** is the property of lesson 4.2: only for base e is the rate of change of the exponential equal to its value.

<details class="check" markdown="1">
<summary>Work it: (a) How many bits is one decimal digit, to four figures? Compare with Shannon's fraction. (b) A measurement is recorded to 6 decimal digits. How many bits does that take? (c) How many natural units is one bit, and one decimal digit?</summary>

(a) $$\log_2 10 = \tfrac{1}{0.3010} \approx 3.322$$ bits. Shannon's $$3\tfrac{1}{3} = 3.333$$ is right to 0.3%.

(b) $$6 \cdot 3.322 \approx 19.9$$ bits, so 20 bits. Indeed $$2^{20} = 1{,}048{,}576$$ is just over a million.

(c) In natural units the measure is $$\ln M$$. One bit is $$\ln 2 \approx 0.693$$ natural units, and one decimal digit is $$\ln 10 \approx 2.303$$ natural units.

</details>

## In code

Optional. Nothing later depends on it.

The failure of the opening, and its repair.

```python
import math


def product(numbers):
    """The product of the numbers, as the machine computes it."""
    result = 1.0
    for x in numbers:
        result *= x
    return result


def log_product(numbers):
    """The base-10 logarithm of the product: the sum of the logarithms."""
    return sum(math.log10(x) for x in numbers)


if __name__ == "__main__":
    plausible = [0.03] * 300
    nonsense = [0.03] * 290 + [0.0003] * 10
    print(product(plausible), product(nonsense))
    print(round(log_product(plausible), 1), round(log_product(nonsense), 1))
    print(product([0.03] * 212), product([0.03] * 213))
    print(round(math.log(100, 5), 3), round(math.log2(10), 3), round(math.log10(2), 4))
```

```text
0.0 0.0
-456.9 -476.9
1.5e-323 0.0
2.861 3.322 0.301
```

The first line is the opening: both products are stored as 0. The second line tells the texts apart. The sums differ by 20, so the first text is $$10^{20}$$ times as likely as the second. The third line is problem 6: 212 factors still give a number, and 213 give 0.

**Task.** Write `log_sum(log_p, log_q)` for problem 13: it takes the natural logarithms of two positive numbers and returns the natural logarithm of their sum, without ever forming the numbers. Test it on −1,000 and −1,001, and on ln 3 and ln 5. Then write `geometric_mean(numbers)` with logarithms and run it on the fund of problem 7 and on the three samples of Example 3.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
import math


def log_sum(log_p, log_q):
    """ln(p + q) from ln p and ln q, without forming p or q."""
    high, low = max(log_p, log_q), min(log_p, log_q)
    return high + math.log(1 + math.exp(low - high))


def geometric_mean(numbers):
    """The nth root of the product, through the mean of the logarithms."""
    mean_log = sum(math.log(x) for x in numbers) / len(numbers)
    return math.exp(mean_log)


if __name__ == "__main__":
    print(round(log_sum(-1000, -1001), 3))
    print(round(log_sum(math.log(3), math.log(5)), 4), round(math.log(8), 4))
    print(round(geometric_mean([1.30, 0.80, 1.10, 1.25]), 4))
    print(round(geometric_mean([100, 1000, 1_000_000])))
    print(math.exp(-1000) + math.exp(-1001))
```

```text
-999.687
2.0794 2.0794
1.0935
4642
0.0
```

`log_sum` factors out the larger of the two numbers, so the exponent inside is never positive and `math.exp` cannot overflow. The last line shows what happens without it: both numbers are stored as 0, and their sum is 0, whose logarithm does not exist.

</details>
