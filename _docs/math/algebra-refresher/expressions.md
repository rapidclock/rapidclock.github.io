---
title: "Expressions"
description: "What a letter in a formula stands for, how to expand brackets and how to factor, and why the two are one law read in two directions. Afterwards you can simplify an expression, check the result with numbers, and see what a rearranged formula is telling you."
level: Beginner
time: 90 min
math: true
prereqs:
  - /math/algebra-refresher/powers-roots-scientific-notation/
next:
  - /math/algebra-refresher/equations-and-formulas/
---

## The problem

A square garden measures 30 m by 30 m. You may extend it by 5 m in both directions, so that it becomes 35 m by 35 m. How much area do you gain?

The obvious answer: the side grows by 5, the area is a square, so you gain 5² = 25 m². Check it.

```text
new garden   35 × 35 = 1,225 m²
old garden   30 × 30 =   900 m²
gained                   325 m²
```

Thirteen times the guess. The guess says that $$(30 + 5)^2$$ is $$30^2 + 5^2$$, and it is not.

You could work out every such case with numbers. But the same question comes back with other numbers every day: a screen that is 10% wider and taller, a measurement that is 1% off, a pipe with a slightly larger radius. What you want is to answer it **once, for all numbers at the same time**. That means calculating with numbers that you have not chosen yet.

**How do you calculate with a number before you know what it is?**

## Building the idea

### Step 1: A letter is a number that you have not chosen yet

Write x for "some number". Then $$3x + 2$$ is a recipe: take the number, multiply it by 3, add 2. Such a recipe is an **expression**, and the letter is a **variable**, because the number may vary.

Putting a number in for the letter and working out the result is **evaluating** the expression.

| x | 0 | 1 | 2 | 10 | −4 |
| --- | --- | --- | --- | --- | --- |
| $$3x + 2$$ | 2 | 5 | 8 | 32 | −10 |

A few habits of writing. A number next to a letter means "times": $$3x$$ is 3 × x, and when x is 4 it is 12, not 34. Powers come first, then multiplication and division, then addition and subtraction, and brackets overrule all of them, exactly as with plain numbers.

The parts of an expression that are added or subtracted are its **terms**. In $$3x^2 - 5x + 7$$ there are three: $$3x^2$$, $$-5x$$ and $$7$$. The minus sign belongs to the term behind it. The number in front of the letters is the **coefficient** (3, and −5), and a term without a letter is a **constant** (7).

One idea carries the whole of algebra: **a letter is a number.** Whatever is true for all numbers is true for letters. There are no separate "rules of algebra". There are the rules of arithmetic, used on numbers that are still hidden.

### Step 2: Like terms are counts of the same thing

$$3x + 2x$$ is three of something plus two of the same thing: five of it. $$3x + 2x = 5x$$.

$$3x + 2y$$ is three of one thing and two of another. Nothing can be combined, and it stays as it is. And $$3x + 2x^2$$ cannot be combined either: x and x² are as different as a length and an area. For x = 10 they are 10 and 100.

Terms with exactly the same letters and the same powers are **like terms**, and collecting them is called **simplifying**. It is the third time you meet this idea: fractions could only be added with the same denominator, $$5\sqrt{2} + 3\sqrt{2}$$ was $$8\sqrt{2}$$, and now $$4a - 3b + 2a - b = 6a - 4b$$. You can only count things of the same kind.

Multiplying is different. *Anything* can be multiplied: $$3x \times 2x = 6x^2$$, and $$3x \times 2y = 6xy$$. So $$x + x = 2x$$, but $$x \times x = x^2$$. Keep those two apart and you have avoided the most common slip in algebra.

### Step 3: One bracket, as an area

What is $$7 \times 103$$? In your head you do this: 7 × 100 is 700, 7 × 3 is 21, together 721. You have just used the most important law in algebra.

{% include figure.html name="expressions-distribute" caption="A rectangle of height a and width b + c is made of two rectangles. Its area can be written both ways." %}

The area of the whole rectangle is height times width, $$a(b + c)$$. It is also the sum of the two parts, $$ab + ac$$. So

$$a(b + c) = ab + ac$$

This is the **distributive law**: the factor outside goes to **every** term inside. Using it from left to right is called **expanding** the bracket.

Signs travel with their terms. Three cases cover everything:

$$\begin{aligned} 2(x - 3) &= 2x - 6 \\ -2(x - 3) &= -2x + 6 \\ 5 - (x - 3) &= 5 - x + 3 = 8 - x \end{aligned}$$

In the second, −2 times −3 is +6 (the reason comes below, under "Where the rules come from"). In the third, a minus sign in front of a bracket is a factor of −1, and it flips the sign of every term inside. Forgetting to flip the *second* term is the most frequent sign error there is.

### Step 4: Two brackets, and the garden

Now both sides of the rectangle are sums.

{% include figure.html name="expressions-garden" caption="The garden of 35 by 35 metres. The guess of 25 square metres counted only the small corner and forgot the two strips." %}

The garden is a square of side $$30 + 5$$. The picture cuts it into four parts: the old garden, two strips of 30 by 5, and a corner of 5 by 5.

$$\begin{aligned} (30 + 5)^2 &= 30^2 + 30 \times 5 + 5 \times 30 + 5^2 \\ &= 900 + 150 + 150 + 25 = 1{,}225 \end{aligned}$$

The gain is the two strips and the corner, 325 m². The guess of 25 saw only the corner.

Nothing in the picture depends on the numbers 30 and 5, or on the shape being a square. For any rectangle with sides $$a + b$$ and $$c + d$$:

$$(a + b)(c + d) = ac + ad + bc + bd$$

**Every term of the first bracket multiplies every term of the second.** Two terms times two terms gives four products. If you can count the products you expect, you will not lose one.

### Step 5: Three patterns worth knowing by sight

Three products come up so often that you should recognise them in both directions.

$$(a + b)^2 = a^2 + 2ab + b^2$$

$$(a - b)^2 = a^2 - 2ab + b^2$$

$$(a + b)(a - b) = a^2 - b^2$$

The first is the garden: a square, two strips and a corner. The second is the same with −b in place of b. In the third, the two middle products are $$-ab$$ and $$+ab$$, and they cancel.

They are useful even with plain numbers:

- $$47 \times 53 = (50 - 3)(50 + 3) = 2{,}500 - 9 = 2{,}491$$
- $$99^2 = (100 - 1)^2 = 10{,}000 - 200 + 1 = 9{,}801$$

And the first pattern answers the question from the top of the page for all numbers at once. If a square of side a grows by b, the area grows by $$2ab + b^2$$: two strips and a corner. When b is small compared with a, the strips are nearly everything and the corner hardly counts. Hold on to that thought. In Stage 9 it becomes the derivative of $$x^2$$.

### Step 6: Factoring is expanding, read backwards

Expanding turns a product into a sum. **Factoring** turns a sum back into a product. It is the same law, read from right to left: $$ab + ac = a(b + c)$$.

**Look for a common factor first.** In $$6x^2 + 9x$$ both terms contain 3 and x:

$$6x^2 + 9x = 3x(2x + 3)$$

**Then look for a pattern.** $$x^2 - 64$$ is a square minus a square, the third pattern: $$(x - 8)(x + 8)$$. And $$x^2 + 6x + 9$$ is the first pattern with b = 3: $$(x + 3)^2$$.

**For x² + (some number)x + (some number), look for two numbers.** Expand $$(x + p)(x + q)$$ and see what comes out:

$$(x + p)(x + q) = x^2 + (p + q)x + pq$$

The number in front of x is the **sum** of p and q, and the constant is their **product**. So to factor $$x^2 + 8x + 15$$, look for two numbers that multiply to 15 and add to 8. Try the pairs that multiply to 15: 1 and 15, 3 and 5. The last pair adds to 8.

$$x^2 + 8x + 15 = (x + 3)(x + 5)$$

Why bother? Because a product shows things that a sum hides. You can see at once when a product is zero (one of its factors must be, which solves equations in [Quadratics](/math/algebra-refresher/quadratics/)). You can see what cancels in a fraction. And you can see what a formula *does*, as the paper at the end of this page will show.

Not everything factors. $$x^2 + 9$$ has no two real numbers behind it. They would have to add to 0, so they would be opposites, like 3 and −3, and opposites have a negative product, never 9. So x² plus a positive number stays a sum.

## Where the rules come from

Algebra rests on a handful of laws that hold for all numbers. You have used them since primary school without naming them.

| Law | In symbols | In words |
| --- | --- | --- |
| Order does not matter | $$a + b = b + a$$ and $$ab = ba$$ | You may swap |
| Grouping does not matter | $$(a + b) + c = a + (b + c)$$ and $$(ab)c = a(bc)$$ | You may regroup |
| Multiplying spreads over adding | $$a(b + c) = ab + ac$$ | You may distribute |

Subtracting is adding the opposite, and dividing is multiplying by the reciprocal, so these three cover all four operations. Everything else on this page is built from them.

**Two brackets.** Treat the first bracket as one number, distribute it, then distribute again:

$$\begin{aligned} (a + b)(c + d) &= (a + b)c + (a + b)d \\[4pt] &= ac + bc + ad + bd \end{aligned}$$

**The three patterns** are this with $$c = a$$. Taking $$d = b$$ gives the first, and $$d = -b$$ gives the third. The second is the first with −b in place of b. For the third: $$(a + b)(a - b) = a^2 - ab + ba - b^2 = a^2 - b^2$$.

**Why minus times minus is plus.** It is not a convention. It is forced by the distributive law. Start from something that is certainly zero and distribute:

$$\begin{aligned} 0 &= (-1) \times 0 \\ &= (-1) \times \big(1 + (-1)\big) \\ &= (-1)(1) + (-1)(-1) \\ &= -1 + (-1)(-1) \end{aligned}$$

So $$(-1)(-1)$$ is the number that gives 0 when added to −1. That number is 1. Every other case follows by regrouping: $$(-2)(-3) = (-1)(-1) \times 2 \times 3 = 6$$. If minus times minus were anything else, the distributive law would fail for negative numbers, and the garden picture would give wrong areas.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Forgotten what $$(a + b)^2$$ is? Draw the garden: a square, two strips, a corner. Unsure about a sign? Distribute slowly, one product at a time, and count that you have as many products as you should. Unsure about the result? Put a number in on both sides. This check is so cheap and so strong that there is no reason ever to hand in an unchecked simplification.
</div>

## Worked by hand

### Example 1: Expand and simplify

Simplify $$(2x - 3)(x + 4) - (x - 1)^2$$.

**Asked.** One expression without brackets, with like terms collected.

**Plan.** Expand each product separately. Keep the second one in a bracket until its minus sign has been dealt with. Then collect.

**Work.** The first product has 2 × 2 = 4 terms:

$$\begin{aligned} (2x - 3)(x + 4) &= 2x^2 + 8x - 3x - 12 \\[4pt] &= 2x^2 + 5x - 12 \end{aligned}$$

The second is the pattern $$(a - b)^2$$:

$$(x - 1)^2 = x^2 - 2x + 1$$

Now subtract. The minus sign flips **all three** terms of the second result:

$$\begin{aligned} &2x^2 + 5x - 12 - (x^2 - 2x + 1) \\[4pt] &\quad = 2x^2 + 5x - 12 - x^2 + 2x - 1 \\[4pt] &\quad = x^2 + 7x - 13 \end{aligned}$$

**Close.** Check with x = 2. The original: $$(4 - 3)(2 + 4) - (2 - 1)^2 = 6 - 1 = 5$$. The result: $$4 + 14 - 13 = 5$$. They agree, so the expression is $$x^2 + 7x - 13$$.

Had the minus sign reached only the first term of the bracket, the result would have been $$x^2 + 3x - 11$$, which gives −1 for x = 2. The check would have caught it.

### Example 2: Factor as far as it goes

Factor $$3x^3 - 12x$$ completely.

**Asked.** A product whose factors cannot be split any further.

<details class="check" markdown="1">
<summary>Your move: what do both terms have in common? Take it out, then open.</summary>

Both contain 3 and both contain x:

$$3x^3 - 12x = 3x(x^2 - 4)$$

Check by expanding: $$3x \times x^2 = 3x^3$$ and $$3x \times (-4) = -12x$$.

</details>

<details class="check" markdown="1">
<summary>Your move: is the bracket finished? Look for a pattern, then open.</summary>

$$x^2 - 4$$ is a square minus a square, because 4 is $$2^2$$:

$$3x(x^2 - 4) = 3x(x - 2)(x + 2)$$

</details>

**Close.** Check with x = 3. The original: $$3 \times 27 - 36 = 45$$. The result: $$9 \times 1 \times 5 = 45$$. Completely factored, $$3x^3 - 12x = 3x(x - 2)(x + 2)$$.

Stopping after the first step is the usual mistake. "Completely" means: look again at every factor.

### Example 3: From a situation to an expression

A photo is 20 cm by 30 cm. It gets a frame that is w cm wide on every side. Write an expression for the area of the frame alone, and simplify it. A colleague says: "The frame runs along 20 + 30 = 50 cm twice, so its area is 2 × 50 × w = 100w." Is that right?

No expression is given here. You have to build it, and that is where the mistakes hide. Here is the plan. Try it before you open the solution.

**Plan.** Do not try to measure the frame directly. Take the area of the whole thing and subtract the photo. And draw it, to see how wide the whole thing really is.

<details class="check" markdown="1">
<summary>Solution</summary>

{% include figure.html name="expressions-frame" %}

**Asked.** The area of the frame, in cm², as an expression in w.

**Work.** The frame adds w on the left **and** on the right, so the whole is $$20 + 2w$$ wide, and for the same reason $$30 + 2w$$ high. (Writing $$20 + w$$ here is the most common slip.)

$$\text{frame} = (20 + 2w)(30 + 2w) - 20 \times 30$$

Expand: four products.

$$\begin{aligned} (20 + 2w)(30 + 2w) &= 600 + 40w + 60w \\[4pt] &\quad {} + 4w^2 \\[4pt] &= 600 + 100w + 4w^2 \end{aligned}$$

Subtract the photo's 600:

$$\text{frame} = 100w + 4w^2$$

**The colleague.** Their 100w is the four strips along the sides of the photo. They forgot the four corners, each w by w, which together are $$4w^2$$. For a thin frame the corners hardly matter. For w = 5 the strips are 500 cm² and the corners another 100 cm².

**Close.** Check with w = 5 by counting directly: the whole is 30 by 40, which is 1,200 cm², minus the photo's 600 leaves 600. The expression gives $$500 + 100 = 600$$. Check an extreme case too: for w = 0 there is no frame, and the expression gives 0.

The factored form says the same thing in another way: $$100w + 4w^2 = 4w(25 + w)$$.

</details>

## What people get wrong

- **"$$(a + b)^2 = a^2 + b^2$$."** That is the corner without the two strips. *How to notice:* a = 2, b = 3 gives 25 on the left and 13 on the right.
- **"$$-(x - 3) = -x - 3$$."** The minus sign must reach every term: $$-x + 3$$. *How to notice:* put in x = 0. The left side is 3.
- **"$$2(x + 3) = 2x + 3$$."** The factor goes to every term: $$2x + 6$$.
- **"$$x + x = x^2$$" or "$$3x \times 2x = 6x$$".** Adding counts: $$x + x = 2x$$. Multiplying multiplies everything: $$3x \times 2x = 6x^2$$. *How to notice:* x = 10.
- **"$$3x + 2x^2 = 5x^3$$."** Unlike terms cannot be collected at all, and collecting never changes an exponent.
- **"In $$\frac{x + 3}{3}$$ the 3s cancel, leaving x."** Only *factors* cancel, never terms. $$\frac{x + 3}{3} = \frac{x}{3} + 1$$. *How to notice:* x = 3 gives 2, not 3. [Algebraic Fractions and Roots](/math/algebra-refresher/algebraic-fractions-and-roots/) deals with this properly.
- **"Every expression can be factored."** $$x^2 + 9$$ cannot, with real numbers. If no pair of whole numbers has the right product and sum, stop looking. There may still be a pair with fractions or roots in it, as in $$x^2 - 2 = (x - \sqrt{2})(x + \sqrt{2})$$. [Quadratics](/math/algebra-refresher/quadratics/) gives a test that decides it.

## Your turn

Check every result by putting a number in on both sides. Use 3 or 5. The numbers 0, 1 and 2 let too many mistakes through: for x = 2 even the false $$x + x = x^2$$ comes out true.

### Warm-up

**1.** Evaluate $$3x^2 - 2x + 1$$ for x = −2.

<details class="check" markdown="1">
<summary>Solution</summary>

Put the −2 in brackets wherever x stood, so that the sign cannot get lost:

$$3(-2)^2 - 2(-2) + 1 = 3 \times 4 + 4 + 1 = 17$$

The square of −2 is +4, and −2 times −2 is +4.

**Check.** By another route: $$3x^2 - 2x + 1 = x(3x - 2) + 1$$, and $$-2 \times (-8) + 1 = 17$$. The usual wrong answers are 9 (from $$-2 \times -2 = -4$$ in the middle term) and −7 (from $$(-2)^2 = -4$$). Each of them needs a sign rule that you know to be false.

**Answer:** 17

</details>

**2.** Simplify $$4a - 3b + 2a^2 - a + 5b - a^2$$.

<details class="check" markdown="1">
<summary>Solution</summary>

Sort the terms by kind, each with the sign in front of it:

- a² terms: $$2a^2 - a^2 = a^2$$
- a terms: $$4a - a = 3a$$
- b terms: $$-3b + 5b = 2b$$

**Check.** With a = 2 and b = 3: the original is $$8 - 9 + 8 - 2 + 15 - 4 = 16$$, and the result is $$4 + 6 + 6 = 16$$.

**Answer:** $$a^2 + 3a + 2b$$

</details>

**3.** Expand: (a) $$-3(2x - 5)$$   (b) $$(x + 7)(x - 2)$$   (c) $$(3x - 2)^2$$

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** $$-3 \times 2x = -6x$$ and $$-3 \times (-5) = +15$$.

**(b)** Four products: $$x^2 - 2x + 7x - 14$$, and the middle ones collect to $$5x$$.

**(c)** The pattern $$(a - b)^2$$ with a = 3x and b = 2: $$a^2 = 9x^2$$, $$2ab = 12x$$, $$b^2 = 4$$. Note that $$(3x)^2$$ is $$9x^2$$, not $$3x^2$$.

**Check.** With x = 2: (a) $$-3 \times (-1) = 3$$ and $$-12 + 15 = 3$$. (b) $$9 \times 0 = 0$$ and $$4 + 10 - 14 = 0$$. (c) $$4^2 = 16$$ and $$36 - 24 + 4 = 16$$.

**Answer:** (a) $$-6x + 15$$, (b) $$x^2 + 5x - 14$$, (c) $$9x^2 - 12x + 4$$

</details>

**4.** Factor completely: (a) $$8x^3 - 12x^2$$   (b) $$x^2 - 49$$   (c) $$x^2 + 7x + 12$$   (d) $$x^2 - 2x - 15$$

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** Common factor: 4 divides both numbers, and $$x^2$$ divides both powers. $$4x^2(2x - 3)$$.

**(b)** A square minus a square: $$(x - 7)(x + 7)$$.

**(c)** Two numbers with product 12 and sum 7: 3 and 4. $$(x + 3)(x + 4)$$.

**(d)** Two numbers with product −15 and sum −2. The product is negative, so one of them is negative. Pairs: 3 and −5 add to −2. $$(x + 3)(x - 5)$$.

**Check.** Expand each answer, or test with x = 2: (a) $$64 - 48 = 16$$ and $$16 \times 1 = 16$$. (d) $$4 - 4 - 15 = -15$$ and $$5 \times (-3) = -15$$.

**Answer:** (a) $$4x^2(2x - 3)$$, (b) $$(x - 7)(x + 7)$$, (c) $$(x + 3)(x + 4)$$, (d) $$(x + 3)(x - 5)$$

</details>

**5.** In your head, using the patterns: (a) 103 × 97   (b) 51²

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** $$(100 + 3)(100 - 3) = 100^2 - 3^2 = 10{,}000 - 9$$.

**(b)** $$(50 + 1)^2 = 2{,}500 + 2 \times 50 + 1$$.

**Check.** (a) the last digits: 3 × 7 ends in 1, and so does 9,991. (b) 51² must be a little more than 50² = 2,500, by about two strips of 50.

**Answer:** (a) 9,991, (b) 2,601

</details>

### In the wild

**6.** Taxi firm A charges 3.50 to start and 1.80 per kilometre. Firm B charges 2.00 to start and 2.10 per kilometre. Write an expression for how much **more** B costs than A for a ride of k kilometres, and simplify it. For which rides is B the cheaper firm?

<details class="check" markdown="1">
<summary>Solution</summary>

**Asked.** B's price minus A's price, as an expression in k.

**Work.** A costs $$3.50 + 1.80k$$ and B costs $$2.00 + 2.10k$$. Subtract, with A's price in a bracket so that the minus sign reaches both of its terms:

$$\begin{aligned} &(2.00 + 2.10k) - (3.50 + 1.80k) \\[4pt] &\quad = 2.00 + 2.10k - 3.50 - 1.80k \\[4pt] &\quad = 0.30k - 1.50 \end{aligned}$$

B is cheaper when this is negative, which is when $$0.30k$$ is less than 1.50, so when k is less than 5.

**Check.** At k = 5 both should cost the same: A is $$3.50 + 9.00 = 12.50$$ and B is $$2.00 + 10.50 = 12.50$$. At k = 1, A is 5.30 and B is 4.10: B is cheaper by 1.20, and the expression gives $$0.30 - 1.50 = -1.20$$.

**Answer:** B costs $$0.30k - 1.50$$ more. B is cheaper for rides under 5 km, and A for longer ones.

</details>

**7.** A square sheet of metal has side s cm. From each corner a square of side 2 cm is cut away, and the four flaps are folded up to make an open box. Write the volume of the box as an expression in s, expand it, and find it for s = 10.

<details class="check" markdown="1">
<summary>Solution</summary>

**Asked.** A volume in cm³: base area times height.

**Work.** Each side loses 2 cm at **both** ends, so the base is a square of side $$s - 4$$. (Not $$s - 2$$: draw it.) The flaps are 2 cm high.

$$V = 2(s - 4)^2 = 2(s^2 - 8s + 16) = 2s^2 - 16s + 32$$

For s = 10: the base is 6 by 6 and the height 2, so $$V = 72$$.

**Check.** The expanded form at s = 10: $$200 - 160 + 32 = 72$$. An extreme case: at s = 4 the cuts meet, nothing is left of the base, and the expression gives $$32 - 64 + 32 = 0$$. Below 4 it still gives a number, 8 for s = 2, but there is no such box. An expression does not know when it has stopped making sense. You have to.

**Answer:** $$V = 2(s - 4)^2 = 2s^2 - 16s + 32$$, which is 72 cm³ for s = 10

</details>

**8.** A price p is raised by a fraction r and then lowered by the same fraction r. (For 20%, r = 0.2.) Write the final price as an expression, expand it, and say what it tells you about "up and down by the same percentage".

<details class="check" markdown="1">
<summary>Solution</summary>

**Work.** Raising multiplies by $$1 + r$$, lowering by $$1 - r$$:

$$p(1 + r)(1 - r) = p(1 - r^2)$$

That is the third pattern. The price always ends **lower**, by the fraction $$r^2$$ of p, whichever change comes first.

**Check.** For r = 0.2: $$1 - 0.04 = 0.96$$, the 4% loss from the [first lesson](/math/algebra-refresher/fractions-ratios-percentages/). For r = 0.5: $$1 - 0.25 = 0.75$$, the savings that fell from 1,000 to 750.

One line of algebra has answered every version of that puzzle at once. For small changes the loss is tiny (1% up and down loses 0.01%), and for large ones it is brutal.

**Answer:** $$p(1 - r^2)$$: a loss of the fraction $$r^2$$

</details>

**9.** (a) Show that the sum of any three whole numbers in a row is divisible by 3. (b) Take two odd numbers in a row, such as 5 and 7, multiply them and add 1. Show that the result is always a square number.

<details class="check" markdown="1">
<summary>Solution</summary>

A letter lets you talk about every case at once.

**(a)** Call the first number n. The three are n, n + 1 and n + 2.

$$n + (n + 1) + (n + 2) = 3n + 3 = 3(n + 1)$$

A product with the factor 3 is divisible by 3. More than that: the sum is three times the middle number.

**(b)** Any odd number is one less or one more than an even number. Write the two as $$2n - 1$$ and $$2n + 1$$.

$$\begin{aligned} (2n - 1)(2n + 1) + 1 &= 4n^2 - 1 + 1 \\[4pt] &= 4n^2 \\[4pt] &= (2n)^2 \end{aligned}$$

It is the square of the even number between them.

**Check.** (a) 7 + 8 + 9 = 24 = 3 × 8. (b) 5 × 7 + 1 = 36 = 6².

Checking examples would never settle these, because there are infinitely many cases. The algebra settles all of them. This is your first proof, and [Stage 2](/math/reading-and-reasoning/) is about what makes it one.

**Answer:** (a) the sum is $$3(n + 1)$$, (b) the result is $$(2n)^2$$

</details>

**10.** You measure the side of a square tile 1% too long. By what percentage is the area that you compute too large? And if the side is 10% too long? Write the exact expression for an error of fraction x first.

<details class="check" markdown="1">
<summary>Solution</summary>

**Work.** If the true side is s, you measure $$s(1 + x)$$, and compute the area

$$s^2(1 + x)^2 = s^2(1 + 2x + x^2)$$

So the area is too large by the fraction $$2x + x^2$$.

- For x = 0.01: $$0.02 + 0.0001 = 0.0201$$, which is 2.01%.
- For x = 0.10: $$0.20 + 0.01 = 0.21$$, which is 21%.

**Check.** Directly: $$1.01^2 = 1.0201$$ and $$1.1^2 = 1.21$$.

**What to take from it.** For a small error, the area is off by about *twice* the error of the side: the two strips. The corner $$x^2$$ only shows up when the error is large. Engineers use "(1 + x)² is about 1 + 2x for small x" every day.

**Answer:** $$2x + x^2$$: 2.01% and 21%

</details>

### Stretch

**11.** Find the mistake, and give the right result in two different ways.

$$(x + 4)^2 - (x - 4)^2 = (x^2 + 16) - (x^2 - 16) = 32$$

<details class="check" markdown="1">
<summary>Solution</summary>

Both squares were expanded without their middle terms, and the second also has a wrong sign: $$(x - 4)^2$$ ends in +16.

**First way: expand correctly.**

$$\begin{aligned} &(x^2 + 8x + 16) - (x^2 - 8x + 16) \\[4pt] &\quad = x^2 + 8x + 16 - x^2 + 8x - 16 = 16x \end{aligned}$$

**Second way: see the pattern.** The expression is a square minus a square, $$A^2 - B^2$$ with $$A = x + 4$$ and $$B = x - 4$$. So it is $$(A - B)(A + B)$$, and $$A - B = 8$$ while $$A + B = 2x$$:

$$8 \times 2x = 16x$$

**Check.** With x = 3: $$49 - 1 = 48 = 16 \times 3$$. The claimed 32 fails. With x = 2 it would have passed, because $$36 - 4 = 32$$. One unlucky test number is enough to hide a mistake, so choose 3 or 5, or test twice.

**Answer:** $$16x$$

</details>

**12.** To multiply two 2-digit numbers by the school method, you do four small multiplications: with digits a, b and c, d, the numbers are $$10a + b$$ and $$10c + d$$, and

$$(10a + b)(10c + d) = 100ac + 10(ad + bc) + bd$$

(a) Show that $$ad + bc = (a + b)(c + d) - ac - bd$$. (b) Why does this mean that **three** multiplications are enough? (c) Use it to work out 47 × 83.

<details class="check" markdown="1">
<summary>Solution</summary>

**(a)** Expand the product on the right: $$(a + b)(c + d) = ac + ad + bc + bd$$. Take away $$ac$$ and $$bd$$, and $$ad + bc$$ is left.

**(b)** The school method needs ac, ad, bc and bd. But ad and bc are only ever used as their sum. By (a) that sum comes from **one** new multiplication, $$(a + b)(c + d)$$, and the two products ac and bd that you need anyway. Three multiplications, and a few extra additions and subtractions, which are cheap.

**(c)** a = 4, b = 7, c = 8, d = 3.

- $$ac = 32$$
- $$bd = 21$$
- $$(a + b)(c + d) = 11 \times 11 = 121$$, so $$ad + bc = 121 - 32 - 21 = 68$$

$$47 \times 83 = 3{,}200 + 680 + 21 = 3{,}901$$

**Check.** Directly: $$47 \times 80 = 3{,}760$$ and $$47 \times 3 = 141$$, together 3,901. And $$ad + bc = 12 + 56 = 68$$.

For two digits this saves nothing worth having. For numbers with thousands of digits, split in halves again and again, it saves a great deal. Anatoly Karatsuba found the trick in 1960, and it was the first method for multiplying that beats the one from school. It rests on nothing more than the garden picture.

**Answer:** (c) 3,901

</details>

## In a paper

Most neural networks today are trained with a method called Adam. The heart of the paper that introduced it is a short list of update steps, and one of them is this:

> m<sub>t</sub> ← β<sub>1</sub> · m<sub>t−1</sub> + (1 − β<sub>1</sub>) · g<sub>t</sub>
>
> Kingma and Ba, *Adam: A Method for Stochastic Optimization*, 2014, Algorithm 1

Read it as a recipe. The small letters below are labels, not factors: $$g_t$$ is one number, the g that belongs to step t, and $$m_{t-1}$$ is the m of the step before. $$g_t$$ is a fresh measurement at step t, and a noisy one. $$m_{t-1}$$ is the running value from the step before, and $$m_t$$ is the new running value. $$\beta_1$$ is a fixed number, and the paper suggests 0.9. So the line says: the new value is 0.9 times the old value plus 0.1 times the new measurement. The two coefficients, $$\beta_1$$ and $$1 - \beta_1$$, add up to 1, which makes this a weighted average.

Now do what this page taught, and collect differently. $$\beta_1 m_{t-1}$$ is one whole $$m_{t-1}$$ with the fraction $$1 - \beta_1$$ of it taken away:

$$\beta_1 m_{t-1} = m_{t-1} - (1 - \beta_1)\,m_{t-1}$$

(Expand the right side to check it.) Put that into the line. Now two terms share the factor $$1 - \beta_1$$, so take it out:

$$\begin{aligned} &m_{t-1} - (1 - \beta_1)\,m_{t-1} + (1 - \beta_1)\,g_t \\[4pt] &\quad = m_{t-1} + (1 - \beta_1)(g_t - m_{t-1}) \end{aligned}$$

Nothing has changed except the grouping, and now the line says something that the first form hid: **start from the old value, and move a fraction $$1 - \beta_1$$ of the way towards the new measurement.** With $$\beta_1 = 0.9$$ that is a tenth of the way. If the running value is 2.0 and the measurement is 5.0, the gap is 3.0, and the new value is 2.3. The first form gives the same: $$0.9 \times 2.0 + 0.1 \times 5.0 = 2.3$$.

Two forms of one expression, and each tells a different story: "a weighted average" and "a small step towards the new value". Reading papers is largely this. When a line looks opaque, regroup it and see whether another form speaks more clearly.

## In code

Optional. A computer can do the number check for you a thousand times, with random numbers. This does not prove an identity, but a wrong one will not survive it.

```python
import random


def same(left, right, letters=1, trials=1000) -> bool:
    """Do the two expressions agree on many random whole numbers?"""
    for _ in range(trials):
        values = [random.randint(-50, 50) for _ in range(letters)]
        if left(*values) != right(*values):
            print("  they differ at", values)
            return False
    return True


def main() -> None:
    random.seed(1)
    print("(2x-3)(x+4) - (x-1)^2 = x^2 + 7x - 13:",
          same(lambda x: (2 * x - 3) * (x + 4) - (x - 1) ** 2,
               lambda x: x**2 + 7 * x - 13))
    print("(a+b)^2 = a^2 + b^2:")
    print(" ", same(lambda a, b: (a + b) ** 2, lambda a, b: a**2 + b**2, letters=2))
    print("ad + bc = (a+b)(c+d) - ac - bd:",
          same(lambda a, b, c, d: a * d + b * c,
               lambda a, b, c, d: (a + b) * (c + d) - a * c - b * d, letters=4))


if __name__ == "__main__":
    main()
```

The first and third lines print `True`. The second prints a pair of numbers at which the two sides differ, and then `False`. Use `same` to find out which of these is right: $$(a + b)^3 = a^3 + b^3$$, or $$(a + b)^3 = a^3 + 3a^2b + 3ab^2 + b^3$$? Then expand $$(a + b)(a + b)^2$$ by hand to see why.

<details class="check" markdown="1">
<summary>Answer</summary>

The second. By hand: $$(a + b)(a^2 + 2ab + b^2) = a^3 + 2a^2b + ab^2 + a^2b + 2ab^2 + b^3$$, and collecting like terms gives $$a^3 + 3a^2b + 3ab^2 + b^3$$. Two terms times three terms gave six products, as it must. The pattern in the coefficients 1, 3, 3, 1 is the subject of the binomial theorem in Stage 5.

</details>
