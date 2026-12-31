---
title: "Inverses, Fermat and Euler"
description: "Shuffle a deck of 52 cards perfectly eight times, and every card is back in its place. Shuffle it as perfectly, but let the top card slip under the first one, and it takes 52 times. You find out why, and how to foresee it for any deck. The key is a number that undoes another one: on a dial, dividing is multiplying by the right partner, and Euclid finds it. From the partners grows a theorem of Fermat, and Euler makes it fit every dial. Then you steer a store that turns only one way, paint a frieze from the digits of a single fraction, read how many people a newspaper really asked, and store a million keys so that no enemy can spoil it."
level: Advanced
time: 5 h
math: true
prereqs:
  - /math/discrete-mathematics/modular-arithmetic/
next:
  - /math/discrete-mathematics/public-key-by-hand/
---

## The problem

Nell practises card tricks. The hardest of them looks like nothing. Nell cuts a new deck of 52 cards exactly in the middle and lets the two halves fall into each other, one card from the left, one from the right, without a single mistake. The top card stays on top. That is called a *perfect shuffle*, and it takes months to learn.

{% include figure.html name="iv-cut" caption="A perfect shuffle with eight cards. The top card stays on top." %}

After one shuffle the deck looks well mixed. After three it is a mess. Nell shuffles on, five, six, seven. After the eighth shuffle Nell spreads the cards on the table. They lie in the order in which they came from the factory.

{% include figure.html name="iv-eight" caption="Across is the place in the deck, upwards the card. Eight perfect shuffles of 52 cards, and the line is back." %}

"And now the other one," says Nell, and shuffles again, just as perfectly. But this time the top card slips under the first card of the other half. Nothing else is different. Eight times, ten times, twenty times. The order does not come back. It comes back after 52 shuffles.

With two jokers in the deck it is the other way round. Then the first shuffle needs 52, and the second one needs 20.

Three questions, then.

- Why does a shuffle ever lead back, and why after eight times?
- Why does one slipped card turn 8 into 52?
- *How can one foresee it, for any deck, without touching a card?*

## Building the idea

### Step 1: The shuffle is a multiplication

Number the places from the top: 0, 1, 2, up to 51. Where does the card go that lies at place k?

A card of the upper half has as many cards of its own half above it as before. But now a card of the other half lies between any two of them. So 1 goes to 2, 2 goes to 4, 3 goes to 6. The place doubles. The lower half begins with the card at 26. It goes to 1, the next one, 27, goes to 3. That is 2k as well, only that 51 is taken away: 2 · 26 = 52, and 52 − 51 = 1.

> The shuffle sends the card at place k to the place 2k on the dial of 51.

(The bottom card stays where it is. On the dial, 51 is the same place as 0, and it is the one card that you have to keep apart.)

After two shuffles a card is at 4k, after three at 8k, and after eight at $$2^8k = 256k$$. And 256 is 5 · 51 + 1. *On the dial of 51, 256 is just 1.* So every card is where it was. That answers the first question.

In the other shuffle everything is one place lower. If you count from 1 instead of from 0, the card at place k goes to 2k again, but on the dial of 53. The eighth power of 2 stands at 44 there, and nothing comes back.

So the question about cards has become a question about a dial: *when does 2, multiplied by itself, come to 1?* In [the last lesson](/math/discrete-mathematics/modular-arithmetic/) you saw that it does so for certain, because 2 and 51 have no common divisor. When, nobody has told you yet.

### Step 2: A number that undoes another

Nell can also shuffle backwards: take out every second card and lay the two halves on each other. That undoes a shuffle. So there must be a number that undoes "times 2" on the dial of 51.

On the line of numbers it would be one half. On the dial it is 26, because 2 · 26 = 52 is at 1. Try it: 7 doubled is 14, and 14 · 26 = 364 = 7 · 51 + 7. *Back at 7, and no fraction was needed.*

{% include figure.html name="iv-undo" caption="On the dial of 7, times 5 undoes times 3, because 3 · 5 = 15 stands at 1. Follow the 4: to 5, and back to 4." %}

A number b with

$$a\,b \equiv 1 \pmod n$$

is called the **inverse modulo n** of a and is written $$a^{-1}$$. It works in both directions: 26 undoes 2, and 2 undoes 26.

Now look back at the nine pictures. The picture after seven shuffles is the picture after one, mirrored at the diagonal. That is no accident. Seven shuffles and one more make eight, so $$2^7$$ is the number that undoes 2. (Check: $$2^7 = 128 = 2\cdot 51 + 26$$ ✓.) *The way forward, far enough, is the way back.*

Not every number has an inverse. On the dial of 10, times 2 lays two numbers on one place, and from there no multiplication can lead back to both. This is the fold of the last lesson. So:

> a has an inverse on the dial of n exactly when a and n are relatively prime.

### Step 3: Finding the partner

For small dials you can walk: 3, 6, 9, … until you stand at 1. For large ones there is something better, and you have it already. If a and n are relatively prime, then Euclid's algorithm, run backwards, gives two whole numbers with

$$x\,a + y\,n = 1$$

Read this line on the dial of n. The second part is a full number of turns, and it disappears. What remains is $$x\,a \equiv 1$$. *The x of Euclid is the inverse.*

In Example 2 of the last lesson a digit of an account number was under a coffee stain, and you had to solve 50d ≡ 59 on the dial of 97. You were not allowed to divide by 50 and walked in steps instead. Now do it properly. Euclid for 97 and 50:

$$\begin{aligned} 97 &= 1\cdot 50 + 47 \\[3pt] 50 &= 1\cdot 47 + 3 \\[3pt] 47 &= 15\cdot 3 + 2 \\[3pt] 3 &= 1\cdot 2 + 1 \end{aligned}$$

Backwards, always putting in the remainder from the line above:

$$\begin{aligned} 1 &= 3 - 2 \\[3pt] &= 3 - (47 - 15\cdot 3) = 16\cdot 3 - 47 \\[3pt] &= 16\,(50 - 47) - 47 = 16\cdot 50 - 17\cdot 47 \\[3pt] &= 16\cdot 50 - 17\,(97 - 50) \\[3pt] &= 33\cdot 50 - 17\cdot 97 \end{aligned}$$

So 33 is the inverse of 50. (33 · 50 = 1,650 = 17 · 97 + 1 ✓.) Multiply both sides of 50d ≡ 59 by 33, and the 50 is gone:

$$d \equiv 33\cdot 59 = 1{,}947 \equiv 7 \pmod{97}$$

It is the 7 that you found by walking. With 97 places walking was possible. In the next lesson the dials have places with hundreds of digits, and Euclid still needs only a moment.

**So dividing on a dial is multiplying by the inverse.** To solve ax ≡ b, find the partner of a, multiply, done. There is exactly one solution, for each b.

### Step 4: The same numbers in another order

Now to the question *when*. Take the dial of 7 and the factor 3. Write down all places except 0, and below them three times each.

{% include figure.html name="iv-order" caption="Times 3 on the dial of 7. The lower row has the same six numbers, only in another order." %}

The lower row has the same numbers as the upper one. It must be so. No 0 can come up, no two can meet at the same place, since one can go back. Six different numbers from 1 to 6 are all of them.

And now comes one of the nicest moves in mathematics. *If both rows have the same numbers, then both rows have the same product.* The product of the upper row is 1 · 2 · 3 · 4 · 5 · 6. In the lower row each factor carries a 3 as well:

$$\begin{aligned} &3^6\cdot(1\cdot 2\cdot 3\cdot 4\cdot 5\cdot 6) \\[4pt] &\quad \equiv 1\cdot 2\cdot 3\cdot 4\cdot 5\cdot 6 \pmod 7 \end{aligned}$$

The product in the bracket is no multiple of 7, because a prime cannot be shared out. So you may cancel it. What remains is $$3^6 \equiv 1$$.

Nothing in this depended on the 3, and of the 7 only that it is prime. So for every prime number p and every a that is not a multiple of p:

$$a^{\,p-1} \equiv 1 \pmod p$$

This is **Fermat's little theorem**. Pierre de Fermat stated it in a letter in 1640, without a proof.

For Nell's second shuffle the dial has 53 places, and 53 is prime. So after 52 shuffles the deck *must* be in order again, whatever happens on the way.

### Step 5: Dials that are not prime

51 is 3 · 17. Here the move with the two rows needs a small change. Take only the numbers that have an inverse, those that are relatively prime to 51. Multiply all of them by 2. Again no two can meet, and again each result is relatively prime to 51. So again it is the same collection in another order, and the product can be cancelled. What counts is only how many there are.

How many of the numbers from 1 to n are relatively prime to n is written $$\varphi(n)$$, read "phi of n". It is **Euler's phi function**. And **Euler's theorem**, found by Leonhard Euler, says: if a and n are relatively prime, then

$$a^{\varphi(n)} \equiv 1 \pmod n$$

For a prime number p all of 1, 2, …, p − 1 count, so φ(p) = p − 1, and Fermat's theorem is a special case.

### Step 6: Counting without a list

For φ(51) you could go through 51 numbers. There is a better way, and it shows something larger. Take a smaller dial, 15 = 3 · 5. Each number from 0 to 14 has a place on the dial of 3 and one on the dial of 5. Write it into a table at this address.

{% include figure.html name="iv-two-dials" caption="Each number from 0 to 14 at its two places. The number 8 is at 2 on the dial of 3 and at 3 on the dial of 5." %}

Every field gets exactly one number. If two numbers had the same address, their difference would be a multiple of 3 and of 5, so a multiple of 15, and then they are the same on the dial of 15. Fifteen numbers, fifteen fields, no field twice: so none is empty. This is called the **Chinese remainder theorem**:

> If m and n are relatively prime, the dial of m · n is the same as the two dials of m and n side by side. To know a place on the large one is to know the two places on the small ones, and each pair of places occurs.

A problem of this kind stands in a Chinese book that is more than 1,500 years old.

Now count. A number is relatively prime to 15 if it has neither the divisor 3 nor 5. In the table that means: not in row 0 and not in column 0. There remain 2 rows with 4 fields each. So φ(15) = 2 · 4 = 8. In general, for two different prime numbers p and q,

$$\varphi(p\,q) = (p-1)(q-1)$$

So φ(51) = 2 · 16 = 32. After 32 shuffles at the latest Nell's deck is in order. That is true. But it was in order after eight already.

### Step 7: Why eight, and not thirty-two

The powers of 2 run in a ring. How long can it be? Look at the dial of 13 and the factor 5. You had this in the last lesson: 1, 5, 12, 8, a ring of four. If you begin at 2 instead, every number of the ring is multiplied by 2, and you get another ring of the same length. Begin at 4, and there is a third one.

{% include figure.html name="iv-rings" caption="Times 5 on the dial of 13. The twelve numbers fall into rings, and all rings have the same length." %}

Two rings either are the same or have no number in common. They are all equally long. So together they fill the φ(n) numbers *without a rest*. Therefore:

> The length of the ring of a is a divisor of φ(n).

The length of the ring is called the **order of a modulo n**. For the first shuffle it can only be a divisor of 32: 1, 2, 4, 8, 16 or 32. Try them: 2, 4, 16, 256. The last one is at 1, so it is 8.

For the second shuffle it is a divisor of 52: 1, 2, 4, 13, 26 or 52. On the dial of 53, $$2^4 = 16$$, $$2^{13}$$ is at 30, and $$2^{26}$$ is at 52, which is −1. None of them is at 1. So it takes the full 52. *That* is the difference between the two shuffles: 51 and 53 are neighbours on the line of numbers, but as dials they have nothing to do with each other.

And with two jokers, the first shuffle runs on the dial of 53, and the second one on the dial of 55. φ(55) = 4 · 10 = 40, and the order of 2 is 20.

{% include viz.html type="function-plot" family="riffle" caption="A deck, seen as in the opening: across is the place, upwards the card. Choose the size, the kind of shuffle and how often. One card is marked." %}

*Try it:* choose 52 cards and go from 0 to 8 shuffles. Stop at 4: the picture is its own mirror image, because four shuffles undo four shuffles. Then take the other kind of shuffle and look at 26: the deck is turned upside down, since $$2^{26}$$ is at −1. Now make the deck smaller, one pair at a time, and watch how wildly the number jumps. Which deck comes back after five shuffles?

### Step 8: What it is good for

**Large powers get small.** With Euler you may at last reduce an exponent, not on the dial of n, but on the dial of φ(n). What is $$3^{1000}$$ on the dial of 17? The exponent 16 leads to 1, and 1,000 = 62 · 16 + 8. So it stands where $$3^8$$ stands, at 16.

**An inverse as a power.** Since $$a\cdot a^{\varphi(n) - 1} \equiv 1$$, the inverse of a is $$a^{\varphi(n)-1}$$. Together with repeated squaring this is a second way to it.

**A power can be undone.** On the dial of 11 take the third power of 3: 27, at 5. Now take the seventh power of 5. You get 3 again. The reason: 3 · 7 = 21 = 2 · 10 + 1, so $$x^{21} = (x^{10})^2\cdot x \equiv x$$. *An exponent is undone by its inverse on the dial of φ(n)*, if x and n are relatively prime. And the exponent must have an inverse there. The 2 has none on the dial of 10, and you see it: 3² = 9 and 8² = 64 stand at the same place on the dial of 11, so nobody can go back from there. Keep this in mind. The next lesson is built on it.

**A proof that a number is not prime.** If $$2^{n-1}$$ is not at 1 on the dial of n, then n is no odd prime. You know that it has factors without knowing a single one. But be careful with the other direction. Example 3 is about this.

## Where the formula comes from

**Exactly the relatively prime ones have an inverse.** If gcd(a, n) = 1, then xa + yn = 1 with whole numbers x and y ([lesson 19.1](/math/discrete-mathematics/divisibility-and-euclid/)), so xa ≡ 1. If, in the other direction, ab ≡ 1, then ab − 1 is a multiple of n. A number that divides both a and n divides ab and ab − 1, so it divides 1. And there is only one inverse on the dial: if ab ≡ 1 and ac ≡ 1, then b ≡ b(ac) = (ba)c ≡ c.

**Euler's theorem.** Let $$r_1, r_2, \dots, r_m$$ be the numbers from 1 to n that are relatively prime to n, so m = φ(n). Let a be relatively prime to n as well.

1. Each $$a\,r_i$$ has an inverse, namely $$a^{-1}r_i^{-1}$$ taken together. So it stands at one of the places $$r_1, \dots, r_m$$.
2. If $$a\,r_i \equiv a\,r_j$$, multiply by the inverse of a: $$r_i \equiv r_j$$. So no two meet.
3. So the numbers $$a\,r_1, \dots, a\,r_m$$ are, on the dial, the numbers $$r_1, \dots, r_m$$ in another order. The products are equal: $$a^m\,r_1r_2\cdots r_m \equiv r_1r_2\cdots r_m$$.
4. The product $$r_1\cdots r_m$$ has an inverse. Multiply by it: $$a^m \equiv 1$$.

**φ for all numbers.** For a power of a prime, the numbers from 1 to $$p^k$$ that are *not* relatively prime to it are the multiples of p, and there are $$p^{k-1}$$ of them. So

$$\varphi(p^k) = p^k - p^{k-1} = p^k\left(1 - \tfrac1p\right)$$

For two relatively prime numbers m and n, a number is relatively prime to mn exactly when it is so to m and to n. In the table of the two dials these are φ(m) rows and φ(n) columns, so φ(mn) = φ(m)φ(n). Put together, each prime divisor p of n contributes a factor 1 − 1/p. For example 1,000 = 2³ · 5³ gives φ(1,000) = 1,000 · 1/2 · 4/5 = 400.

**The order divides φ(n).** Let k be the order of a. The k powers 1, a, a², … up to $$a^{k-1}$$ are all different, since otherwise one could cancel and be at 1 earlier. For each r the numbers r, ra, ra², … are different as well, for the same reason. If two such rings have a number in common, $$r\,a^i \equiv s\,a^j$$, then s is r times a power of a, so s is in the ring of r, and the rings are the same. So the φ(n) numbers are cut into rings with k numbers each, and k divides φ(n). The ring also tells which exponents lead to 1. Divide e by k: e = qk + r with r < k. Then $$a^e = (a^k)^q\cdot a^r \equiv a^r$$, and among the k different powers only $$a^0$$ is at 1. So $$a^e \equiv 1$$ exactly when r = 0, that is when k divides e.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Draw two rows: the numbers from 1 to p − 1, and below them each one times a. Same numbers, other order, same product, cancel. This is Fermat, in half a minute. For Euler, strike out in both rows what has a common divisor with n. And if you forget which exponent leads to 1, ask how many numbers stand in the row.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The store that turns only one way

In the back room of Dale's pharmacy stands a robot store: a ring with 96 compartments and one window. When somebody asks for a medicine, the ring turns until the right compartment stands at the window. But the motor turns only in one direction, and the old gear moves the ring by 35 compartments with each pulse, never less. A pulse takes two seconds.

{% include figure.html name="iv-store" caption="One pulse turns the ring by 35 compartments. The numbers say after how many pulses a place comes to the window." %}

**Asked.** How many pulses does it take to bring the next compartment to the window? How many for the one that lies k further? And how should Dale place two medicines that are often needed together?

**Plan.** x pulses move the ring by 35x, and on this dial of 96 only the place counts. So 35x ≡ 1 is the first question. That is the inverse of 35. All others follow from it by multiplying.

**Work.** 35 = 5 · 7 and 96 is made of twos and a three, so there is no common divisor. Euclid forwards:

$$\begin{aligned} 96 &= 2\cdot 35 + 26 \\[3pt] 35 &= 26 + 9 \\[3pt] 26 &= 2\cdot 9 + 8 \\[3pt] 9 &= 8 + 1 \end{aligned}$$

and backwards:

$$\begin{aligned} 1 &= 9 - 8 = 3\cdot 9 - 26 \\[3pt] &= 3\cdot 35 - 4\cdot 26 \\[3pt] &= 11\cdot 35 - 4\cdot 96 \end{aligned}$$

So **11 pulses** bring the next compartment, after four full turns. For the compartment that lies k further it takes 11k pulses, on the dial of 96. For k = 2 that is 22, for k = 13 it is 143, so 47. And one compartment *back* is −11, so 85 pulses, almost three minutes.

Now the two medicines, say an antibiotic and something for the stomach. If they lie side by side, as in every shop, then the second one costs 11 pulses after the first. If the second lies 35 compartments further, it costs one pulse. But the next customer begins with the second, and for the way back it takes −1, so 95 pulses.

**Close.** Test the inverse: 11 · 35 = 385 = 4 · 96 + 1 ✓. And a law for Dale, which one sees only on the dial: *the way there and the way back always make 96 pulses together*, wherever you put the two. No arrangement can be good for both directions. What helps is to put the long way where nobody waits: always fetch the two in the same order, with 1 pulse between them, and let the ring turn the other 95 pulses, a good three minutes, after the customer has gone. (It does not save the motor any work. If the next customer is already at the counter, begin with the medicine that stands at the window.) When every place is found by one multiplication, the shelf need not look tidy to the human eye.

### Example 2: Your move. The frieze that closes

Ximena paints a school corridor. Around the top of a round pillar runs a band of 42 tiles. On each tile stands one digit, and the row is to be the decimal expansion of a fraction, so that it closes: after the last tile the digits begin again from the front.

Ximena knows 1/7 = 0.142857 142857…, but that repeats after six. Try it for ten minutes before you open the rest.

- (a) When you divide 1 by 7 by hand, which remainders come up? What have they to do with a dial?
- (b) The fraction 1/n is given, where n has neither the divisor 2 nor 5. Why does the length of the repeating part divide φ(n)?
- (c) Which of these n, larger than 1 and without the divisors 2 and 5, give a repeating part of length 1, 2 or 3? (Think of 9, 99 and 999.)
- (d) Ximena looks for a length of 42. Show that n = 49 fits.
- (e) The digits begin 02 04 08 16 32 65 … Where do the powers of 2 come from, and why does it say 65 and not 64?

<details class="check" markdown="1">
<summary>Part (a): the remainders</summary>

Each step takes the remainder, puts a 0 behind it and divides by 7. So the remainder is multiplied by 10 and brought back to the dial of 7: 1, 3, 2, 6, 4, 5, and then 1 again.

**Answer:** The remainders are the powers of 10 on the dial of 7. When the remainder 1 comes back, the digits begin again.

</details>

<details class="check" markdown="1">
<summary>Part (b): the length</summary>

The length is the number of steps until 1 comes back, so the order of 10 modulo n. If n has no common divisor with 10, that is a ring without a tail, and its length divides φ(n), by Step 7.

**Answer:** The length is the order of 10 modulo n, and an order divides φ(n).

**Close.** For 1/7, φ = 6 and the length is 6. For 1/13, φ = 12, but the length is 6: 0.076923… It is a divisor, not always the whole.

</details>

<details class="check" markdown="1">
<summary>Part (c): short ones</summary>

Length 1 means 10 ≡ 1, so n divides 9: n = 3 and 9 (and n = 1). For the length 2, n divides 99 but not 9: 11, 33, 99. For the length 3, n divides 999 = 27 · 37 but not 9: 27, 37, 111, 333, 999.

**Answer:** 3 and 9; 11, 33, 99; 27, 37, 111, 333, 999.

**Close.** 1/37 = 0.027 027… ✓, and 27 · 37 = 999.

</details>

<details class="check" markdown="1">
<summary>Part (d): 42 digits</summary>

φ(49) = 49 − 7 = 42. So the length divides 42: it is 1, 2, 3, 6, 7, 14, 21 or 42. If it were smaller than 42, it would divide 21, 14 or 6, since these are 42 divided by its primes 2, 3 and 7. So three tests are enough. On the dial of 49, 10² = 100 is at 2. That makes it easy:

- $$10^6 = (10^2)^3$$ is at 8,
- $$10^{14}$$ is at $$2^7 = 128$$, so at 30,
- $$10^{21} = 10\cdot 2^{10}$$. Now 1,024 is at 44, and 440 is at 48, so at −1.

None is at 1.

**Answer:** The length is 42.

{% include figure.html name="iv-frieze" caption="The frieze: 1/49 has 42 digits that repeat." %}

**Close.** The last test says −1, and 21 is half of 42. So half way round the remainders have become their opposites, and each digit makes 9 together with the one on the opposite side. Look at the ring: 0 and 9, 2 and 7, 0 and 9 ✓.

</details>

<details class="check" markdown="1">
<summary>Part (e): powers of 2</summary>

$$\begin{aligned} \frac{1}{49} &= \frac{2}{98} = \frac{0.02}{1 - 0.02} \\[6pt] &= 0.02 + 0.0004 + 0.000008 + \dots \end{aligned}$$

It is a geometric series with the ratio 0.02 ([lesson 5.4](/math/advanced-algebra/infinite-geometric-series/)). Each member is doubled and moved two places to the right. At 64 the next one is 128. It has three digits, and its 1 is carried over: 64 + 1 = 65.

**Answer:** From a geometric series with the ratio 2/100. The 65 is 64 with a carry from 128.

</details>

### Example 3: Off the usual path. The light ring that would not light up

Jody builds a ring of small lights for a stage. A chase with a fixed step shall run over it: every third light, every eighth, every eleventh, whatever the show needs, and each time *every* light must get its turn. So the number of lights should be a prime number, because then no step has a common divisor with it. Jody would like about 340 lights and lets a program test the numbers.

The program is short. It knows Fermat's theorem and tests whether $$2^{n-1}$$ is at 1 on the dial of n. For 341 it reports: at 1. Jody orders 341 lights.

At the rehearsal the step of 3 is perfect, the step of 8 is perfect. At the step of 11 only 31 lights blink. The others stay dark.

{% include figure.html name="iv-lights" caption="The ring of 341 lights with a step of 11." %}

**Asked.** Is 341 prime? What did the program really show?

**The wrong turn.** "Fermat: if p is a prime number, then $$2^{p-1} \equiv 1$$. The program calculated $$2^{340} \equiv 1$$ on the dial of 341. So 341 is prime."

**What went wrong.** The theorem was read backwards. From "if it rains, the street is wet" nobody concludes that it has rained when the street is wet ([lesson 2.3](/math/reading-and-reasoning/statements/)). The calculation itself was right. You can do it in your head: 2 multiplied by itself ten times is 1,024 = 3 · 341 + 1. So $$2^{10} \equiv 1$$, and 340 is a multiple of 10.

**How to notice.** Write down what a wrong candidate would have to do in order to pass. It has to lead 2 back to 1 after n − 1 steps. That is not difficult if the ring of 2 is short. And: a test that can only ever say "no" with certainty should never be printed as "yes".

**The right way.** First, for a number of this size, simply divide by the primes up to its square root, 2, 3, 5, 7, 11, 13, 17. 11 fits: 341 = 11 · 31. Done.

Second, for large numbers make the test sharper. Look at the way on which 1 is reached. 340 = 4 · 85. The program could have looked at $$2^{85}$$ first and squared twice:

$$\begin{aligned} 2^{85} &= (2^{10})^8\cdot 2^5 \equiv 32 \\[4pt] 2^{170} &\equiv 32^2 = 1{,}024 \equiv 1 \end{aligned}$$

So 32 is a number whose square is 1, and it is neither 1 nor −1. On the dial of a prime number that cannot happen (Problem 11). So 341 is not prime. This time it is a proof. And the finding gives even more. 32² − 1 = 31 · 33 is a multiple of 341, so 341 must share something with 31 or with 33: gcd(31, 341) = 31 and gcd(33, 341) = 11. *There are the factors.*

**Close.** The nearest prime number is 337. Jody takes four lights out and moves the others a little apart. With 337 lights each step from 1 to 336 reaches all of them. The computers of today test numbers with hundreds of digits in this sharper way, with several random numbers in place of the 2. A number that is not prime slips through with one random number in at most a quarter of the cases, so after twenty of them hardly ever.

## What people get wrong

**1. "The inverse of 2 is 0.5."** On a dial there are only the whole places. The inverse of 2 on the dial of 51 is 26. *How to notice:* a decimal point in the middle of a calculation with remainders. Test: number times inverse must leave 1.

**2. Looking for an inverse that does not exist.** 6x ≡ 1 (mod 9) has no solution. *How to notice:* Euclid ends with a number larger than 1. Then ask whether the whole equation can be divided by it, as in the last lesson.

**3. Reducing the exponent on the wrong dial.** $$3^{1000}$$ on the dial of 17 is not $$3^{14}$$, although 1,000 is at 14 on the dial of 17. *How to notice:* say aloud which number leads to 1. It is φ(17) = 16.

**4. Using n − 1 where φ(n) belongs.** On the dial of 15, $$2^{14}$$ is at 4, not at 1. The exponent is φ(15) = 8. *How to notice:* before you write n − 1, find out whether n is prime.

**5. φ(p²) = (p − 1)².** The formula (p − 1)(q − 1) needs two *different* primes. φ(9) is 6, not 4. *How to notice:* list them once for a small case: 1, 2, 4, 5, 7, 8.

**6. Forgetting the condition.** Euler's theorem speaks about numbers that are relatively prime to n. $$2^{\varphi(12)} = 2^4 = 16$$ is at 4 on the dial of 12. *How to notice:* a power of a number that shares a divisor with n never comes to 1. If yours should, look for the common divisor first.

**7. Taking φ(n) for the length of the ring.** Nell's deck comes back after 8 shuffles, not after 32. φ(n) always works, but it is often not the shortest way. *How to notice:* the question says "for the first time" or "how long". Then divide φ(n) by one of its primes, and again, as long as the power stays at 1, and do so for each of its primes. From 32 you come to 16 (at 1), to 8 (at 1) and to 4 (at 16, too short). So it is 8.

## Your turn

Thirteen problems. The first five train the hand, the next five take you out into the world, and the last three ask for more.

### Warm-up

**1.** Find the inverse, or say why there is none. Walk where the dial is small, and take Euclid for the last one.

- (a) 3 on the dial of 10
- (b) 5 on the dial of 12
- (c) 6 on the dial of 9
- (d) 8 on the dial of 9
- (e) 27 on the dial of 40

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 3, 6, 9, 2, 5, 8, **1**: seven steps, so 7.

(b) 5 · 5 = 25, at 1. So 5 is its own inverse.

(c) There is none. 6 and 9 have the common divisor 3, and the multiples of 6 stand only at 0, 6 and 3.

(d) 8 is −1, and (−1)(−1) = 1. So 8 is its own inverse. The same is true for n − 1 on every dial.

(e) 40 = 27 + 13 and 27 = 2 · 13 + 1. Backwards: 1 = 27 − 2 · 13 = 27 − 2(40 − 27) = 3 · 27 − 2 · 40. So the inverse is 3.

**Check.** (a) 3 · 7 = 21 ✓. (e) 27 · 3 = 81 = 2 · 40 + 1 ✓.

**Answer:** (a) 7. (b) 5. (c) None. (d) 8. (e) 3.

</details>

**2.** Solve on the dial. Give all places that fit.

- (a) 7x ≡ 4 (mod 26)
- (b) 14x ≡ 6 (mod 26)
- (c) 14x ≡ 5 (mod 26)
- (d) 35x ≡ 40 (mod 96), with the inverse from Example 1

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The inverse of 7 is 15, because 105 = 4 · 26 + 1. So x ≡ 15 · 4 = 60, at 8.

(b) Everything is even: 7x ≡ 3 (mod 13). The inverse of 7 on the dial of 13 is 2, since 14 is at 1. So x ≡ 6 (mod 13), and on the dial of 26 these are 6 and 19.

(c) 14x and 26 are even, 5 is not. No solution.

(d) x ≡ 11 · 40 = 440 = 4 · 96 + 56. So 56.

**Check.** (a) 7 · 8 = 56 = 2 · 26 + 4 ✓. (b) 14 · 6 = 84 = 3 · 26 + 6 ✓, and 14 · 19 = 266 = 10 · 26 + 6 ✓.

**Answer:** (a) 8. (b) 6 and 19. (c) None. (d) 56.

</details>

**3.** The phi function.

- (a) Find φ(12) with a list and with the formula.
- (b) Find φ(77), φ(97) and φ(100).
- (c) How many proper fractions with the denominator 36 cannot be cancelled?
- (d) For which n from 2 on is φ(n) = n − 1?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) From 1 to 12: 1, 5, 7, 11 have no common divisor with 12. So 4. With the formula: 12 = 4 · 3, and 12 · 1/2 · 2/3 = 4.

(b) 77 = 7 · 11: 6 · 10 = 60. 97 is prime: 96. 100 = 2² · 5²: 100 · 1/2 · 4/5 = 40.

(c) k/36 cannot be cancelled exactly when k and 36 are relatively prime. So φ(36) = 36 · 1/2 · 2/3 = 12.

(d) φ(n) = n − 1 means that no number from 1 to n − 1 has a common divisor with n. That is so exactly for the prime numbers.

**Check.** (b) for 100: relatively prime to 100 are the numbers that end in 1, 3, 7 or 9. That is 4 in each ten, and 4 · 10 = 40 ✓.

**Answer:** (a) 4. (b) 60, 96, 40. (c) 12. (d) For the prime numbers.

</details>

**4.** Powers.

- (a) Where does $$5^{1000}$$ stand on the dial of 13?
- (b) What are the last two digits of $$3^{2026}$$? Reduce the exponent first.
- (c) Find the inverse of 7 on the dial of 13 as a power of 7.
- (d) On the dial of 11, a number x has the third power 5. Undo the power and find x.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The exponent 12 leads to 1, and 1,000 = 83 · 12 + 4. $$5^4 = 25^2$$, and 25 is at −1. So it is at 1.

(b) φ(100) = 40, and 2,026 = 50 · 40 + 26. So $$3^{26}$$. Now square: $$3^2 = 9$$, $$3^4 = 81$$, $$3^8$$ is at 61 (81² = 6,561), $$3^{16}$$ is at 21 (61² = 3,721). And 26 = 16 + 8 + 2: 21 · 61 = 1,281, at 81, and 81 · 9 = 729, at 29.

(c) The inverse is $$7^{11}$$. 7² = 49 is at 10, $$7^4$$ is at 100, so at 9, $$7^8$$ is at 81, so at 3. 11 = 8 + 2 + 1: 3 · 10 · 7 = 210 = 16 · 13 + 2. So 2.

(d) The exponent runs on the dial of 10. The inverse of 3 there is 7. So $$x \equiv 5^7$$. 5² = 25 is at 3, $$5^4$$ is at 9, and 7 = 4 + 2 + 1: 9 · 3 · 5 = 135 = 12 · 11 + 3. So x = 3.

**Check.** (c) 7 · 2 = 14, at 1 ✓. (d) 3³ = 27 = 2 · 11 + 5 ✓. (b) 3 has in fact the order 20 modulo 100, and 2,026 = 101 · 20 + 6, with $$3^6 = 729$$ ✓.

**Answer:** (a) At 1. (b) 29. (c) 2. (d) 3.

</details>

**5.** True or false? Give a reason or an example that breaks it.

- (a) If a and b have an inverse modulo n, then ab has one too.
- (b) If a and b have an inverse modulo n, then a + b has one too.
- (c) The inverse of the inverse of a is a.
- (d) If $$a^{n-1} \equiv 1 \pmod n$$ for one a, then n is prime.
- (e) If $$a^{n-1}$$ is not at 1, for some a from 1 to n − 1, then n is not prime.
- (f) If the order of a modulo n is n − 1, then n is prime.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) True. Undo b first and then a: $$(ab)\,(b^{-1}a^{-1}) \equiv 1$$.

(b) False. 1 and 1 have inverses on the dial of 10, and 2 has none.

(c) True. The equation ab ≡ 1 does not distinguish between a and b.

(d) False. Example 3: a = 2 and n = 341. It is even simpler with a = 1, which works for every n.

(e) True. If n were prime, Fermat's theorem would say that it is at 1 for all these a.

(f) True. The order divides φ(n), so n − 1 divides φ(n), and φ(n) is at most n − 1 for n > 1. So φ(n) = n − 1, and by Problem 3(d) n is prime.

**Check.** For (f) with a small case: 3 has the order 6 modulo 7 ✓, and 7 is prime.

**Answer:** True: (a), (c), (e), (f). False: (b), (d).

</details>

### In the wild

**6.** Nell wants to do more with perfect shuffles. Call the two kinds *out* (the top card stays outside, on top) and *in* (it slips inside).

- (a) In some card games a deck has 32 cards. How many out-shuffles bring it back? How many in-shuffles?
- (b) In front of the audience Nell has done three out-shuffles with 52 cards and is interrupted. How many more does it take until the deck is in order?
- (c) Count the places from 0. Show that an out-shuffle sends the top card's place k to 2k, and an in-shuffle sends it to 2k + 1, as long as the card lies in the upper half.
- (d) A spectator names the number 22. With a few shuffles Nell brings the top card to place 22, so that exactly 22 cards lie on it. Which shuffles, in which order? (Write 22 in twos.)
- (e) For which sizes of deck does the order come back after exactly eight out-shuffles?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Comes back" asks for the order of 2 on the dial of N − 1 or N + 1. And "double, or double and one more" is how one builds a number in twos.

(a) Out: the dial of 31. $$2^5 = 32$$ is at 1, so 5. In: the dial of 33. The order divides φ(33) = 2 · 10 = 20. $$2^5 = 32$$ is at −1, so $$2^{10}$$ is at 1, and 2⁴ = 16 and 2² = 4 are not. So 10.

(b) Eight in all, so five more.

(c) In the upper half, after the shuffle one card of the other half lies between each two. Above the card at k there were k cards of its half, and now also as many of the other half, k in an out-shuffle, and k + 1 in an in-shuffle, because the other half comes first. Together 2k or 2k + 1.

(d) 22 = 16 + 4 + 2, in twos 10110. Read from the left, and begin at 0: *in, out, in, in, out.* The card goes 0 → 1 → 2 → 5 → 11 → 22.

(e) $$2^8 - 1 = 255 = 3\cdot 5\cdot 17$$ must be a multiple of N − 1, but $$2^4 - 1 = 15$$ must not. So N − 1 is 17, 51, 85 or 255, and the deck has 18, 52, 86 or 256 cards.

**Check.** (d) All places before the last shuffle are below 26, so the rule of (c) was allowed ✓. (e) 52 is in the list ✓.

**Answer:** (a) 5 and 10. (b) Five. (c) k + k or k + (k + 1) cards lie above it. (d) In, out, in, in, out. (e) 18, 52, 86 and 256 cards.

</details>

**7.** In the attic Gerrit finds a notebook written in a secret script, and in the cover stands "7 and 3". Gerrit guesses: A is 0, B is 1, up to Z, which is 25, and each letter x was replaced by the letter 7x + 3 on the dial of 26.

- (a) Encrypt the word KEY.
- (b) Which rule turns it back?
- (c) Decrypt GAF VFP HZ NQYFS GAF EFDS.
- (d) How many different keys (a, b) for the rule ax + b are of any use? Why is a = 13 a bad idea, and a = 4 too?
- (e) A second notebook has no key in the cover. From the frequency of the letters Gerrit concludes that E stands as F and T stands as G. How does one get the key from this?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Encrypting is "times a, plus b". Undoing it means taking away b and then multiplying by the inverse of a.

(a) K = 10: 73, at 21, so V. E = 4: 31, at 5, so F. Y = 24: 171, at 15, so P. KEY becomes VFP.

(b) The inverse of 7 is 15. So x ≡ 15(y − 3).

(c) G = 6: 15 · 3 = 45, at 19, so T. A = 0: −45, at 7, so H. F = 5: 30, at 4, so E. And so on: THE KEY IS UNDER THE PEAR.

(d) a must be relatively prime to 26, so that no two letters fall together. φ(26) = 1 · 12 = 12 values for a, and 26 for b, together 312. One of them, a = 1 and b = 0, changes nothing. With a = 13 all letters fall on two, and with a = 4 always two letters fall on one, for example A and N. Nobody can read that any more, not even the friend with the key.

(e) E = 4 goes to 5 and T = 19 goes to 6: 4a + b ≡ 5 and 19a + b ≡ 6. Subtract: 15a ≡ 1. So a is the inverse of 15, and that is 7. Then b ≡ 5 − 28 = −23, at 3.

**Check.** (e) 19 · 7 + 3 = 136 = 5 · 26 + 6 ✓. It is the same key as in the first notebook. Two letters are enough to break this script, unless they lie 13 apart, as E and R do: then 13a ≡ 13 holds for each allowed a. That is why the next lesson needs something else.

**Answer:** (a) VFP. (b) x ≡ 15(y − 3). (c) THE KEY IS UNDER THE PEAR. (d) 312 (311 that change something); other a lay letters on top of each other. (e) From two equations: a = 7 and b = 3.

</details>

**8.** Wil leads a holiday camp and has to know each evening whether all children are there. Counting takes long and is always disturbed. Instead Wil lets them stand in rows. In rows of 5, two are left over. In rows of 7, four are left over. In rows of 11, three. Wil knows that there are fewer than 385.

- (a) Find the number by searching cleverly: begin with the largest rows.
- (b) Find a number that is at 1 on the dial of 5 and at 0 on the dials of 7 and 11. Do the same for the two other dials. How does one build the answer from these three blocks for *any* remainders?
- (c) The next evening Wil gets the remainders 1, 3 and 2. What has happened?
- (d) Why does it not work with rows of 6 and of 9? Which remainders can there never appear together?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Three small dials side by side are one large dial of 5 · 7 · 11 = 385. The remainders are the address.

(a) Numbers at 3 on the dial of 11: 3, 14, 25, 36, 47, … Which of them is at 4 on the dial of 7? 3, 14 (at 0), 25 (at 4) fits. From here on go in steps of 77: 25, 102, 179, … Which is at 2 on the dial of 5? 25 is at 0, **102** fits.

(b) It must be a multiple of 77. 77 is at 2 on the dial of 5, and the inverse of 2 is 3. So 3 · 77 = 231. For the dial of 7: 55 is at 6, that is −1, whose inverse is 6: 330. For the dial of 11: 35 is at 2, the inverse is 6: 210. With remainders r, s, t the number is 231r + 330s + 210t, on the dial of 385. Here: 462 + 1,320 + 630 = 2,412 = 6 · 385 + 102 ✓.

(c) Each remainder is smaller by 1. So one child is missing: 101.

(d) 6 and 9 have the common divisor 3. The remainder on 6 already tells the place on the dial of 3, and the remainder on 9 tells it again. If the two contradict each other, for example 1 and 2, no number fits. And if they fit, one knows the place only on the dial of 18, not of 54.

**Check.** 102 = 20 · 5 + 2 = 14 · 7 + 4 = 9 · 11 + 3 ✓.

**Answer:** (a) 102. (b) 231, 330 and 210; 231r + 330s + 210t on the dial of 385. (c) One child is missing. (d) They share the divisor 3; remainders that differ on the dial of 3 cannot appear together.

</details>

**9.** Yosi fits pipes. The flange of a pipe is held by bolts on a circle, and one must not tighten them one after the other, or the seal gets crooked. One jumps across, always by the same number of bolts, until every bolt has had its turn.

- (a) A flange has 12 bolts. With which jumps does one reach all? Which one leads furthest to the other side?
- (b) Explain why the number of jumps that work is φ(n), and why φ(n)/2 different patterns come out, if the direction does not count (n ≥ 3).
- (c) A flange with 6 bolts. Why is there no such star? What can one do?
- (d) Show that for n = 5 and for every n from 7 on there is a star. Hint: try (n − 1)/2 for odd n, n/2 − 1 if 4 divides n, and n/2 − 2 otherwise.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Always the same jump on a ring: all places are reached if the jump has an inverse on this dial.

(a) 1, 5, 7 and 11. The jumps 1 and 11 only go to the neighbour. 5 and 7 are the same star, run through in the two directions. Jumps of 5 come closest to the opposite bolt, which would be 6.

(b) With the jump a one reaches bolt number k after $$a^{-1}k$$ jumps. That works for all k exactly when a and n are relatively prime, so for φ(n) jumps. The jump n − a gives the same star backwards. For n ≥ 3, a and n − a are different, since a = n/2 would have the common divisor n/2 with n. So they come in pairs.

(c) φ(6) = 2, and that is only the jump to the neighbour, in two directions. One has to change the jump on the way, for example +3, then +4, in turn: 0, 3, 1, 4, 2, 5.

{% include figure.html name="iv-bolts" caption="Twelve bolts allow a star with one fixed jump. Six bolts do not." %}

(d) Let g be a common divisor of n and the jump a. Then g also divides n − 2a. For odd n and a = (n − 1)/2 this is 1. For n = 4k and a = 2k − 1 it is 2, but a is odd, so g = 1. For n = 4k + 2 and a = 2k − 1 it is 4, and a is odd, so g = 1. The jump is more than 1 in all these cases if n is 5 or at least 7.

**Check.** (d) n = 6 is the case k = 1, and there a = 1: no star ✓. n = 10: a = 3, and 0, 3, 6, 9, 2, 5, 8, 1, 4, 7 ✓.

**Answer:** (a) 1, 5, 7, 11; 5 (or 7). (b) Jumps with an inverse; a and n − a are the same star. (c) φ(6) = 2, both go to the neighbour; change the jump on the way. (d) The three jumps have no common divisor with n and are larger than 1.

</details>

**10.** Zita works for a newspaper and gets press releases with proud percentages. The numbers are often written with all the digits that the calculator showed. That tells more than the sender wanted.

- (a) "57.142857 per cent of the dentists recommend it." Which fraction is it, and how many dentists were asked at least?
- (b) "The rate rose to 23.0769 per cent." What is the smallest group with this result?
- (c) "13.5135 per cent" repeats after three digits. Find the fraction without guessing.
- (d) A colleague says: "Then I always know how many were asked." What is wrong with that?
- (e) "58.3 per cent", rounded to one place. Which groups with at most 40 people are possible? What has the rounding destroyed?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The length of the repeating part is the order of 10. It tells which numbers can stand at the bottom.

(a) 0.571428 571428… repeats after 6. The digits are those of 1/7, only turned: 4/7. At least 7 dentists, and 4 of them said yes.

(b) 0.230769 230769… As a fraction: 230,769/999,999 = 3/13. So at least 13.

(c) 0.135 135… = 135/999. Both are divisible by 27: 5/37.

(d) One knows only the fraction in lowest terms. 4 of 7 and 400 of 700 give the same percentage. What one gets is a divisor of the number, so a *lower bound*. Still it is worth a phone call. Who has asked 700 people writes the 700.

(e) Try the bottoms up to 40 for a value between 58.25 and 58.35 per cent. Only 7/12, 14/24 and 21/36 fit. (7/12 = 0.58333…) So here the rounding has destroyed little. With larger groups it does more: from about a thousand people on, every percentage with one place is possible, and the number says nothing about the group.

**Check.** (b) 3 : 13 = 0.230769… ✓, and 13 divides 999,999 = 27 · 7 · 11 · 13 · 37 ✓.

**Answer:** (a) 4/7, at least 7. (b) 13. (c) 5/37. (d) One knows only a divisor, so a lower bound. (e) 12, 24 and 36.

</details>

### Stretch

**11.** On the dial of a prime number p.

- (a) Show: if x² ≡ 1, then x ≡ 1 or x ≡ −1. Where do you use that p is prime?
- (b) For p = 11, pair each number from 1 to 10 with its inverse. Which ones are alone? What is 1 · 2 · 3 ⋯ 10 on this dial?
- (c) Show for every prime p: (p − 1)! ≡ −1 (mod p). This is Wilson's theorem.
- (d) What is (n − 1)! on the dial of n, if n is larger than 4 and not prime?
- (e) So this is a test that is right in *both* directions. Why does no computer use it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) x² − 1 = (x − 1)(x + 1) is a multiple of p. A prime cannot be shared out, so it divides one of the two factors. For 341 = 11 · 31 it was shared out: 11 divides 33 and 31 divides 31.

(b) 2 with 6, 3 with 4, 5 with 9, 7 with 8. Alone are 1 and 10, those of (a). Each pair makes 1. So the product is 1 · 10, at −1.

(c) The same for every p > 2: all numbers except 1 and −1 have a partner that is different from them, by (a). The pairs make 1, and 1 · (−1) remains. For p = 2 it is 1! = 1, and there 1 and −1 are the same place.

(d) Let n = a · b with 1 < a ≤ b < n. If a and b are different, both stand among the factors of (n − 1)!, so it is at 0. If n = a², then a > 2, and a and 2a are both smaller than n. So their product 2a² is contained, and again it is at 0.

(e) Because (n − 1)! needs about n multiplications. For a number with 100 digits nobody lives long enough. Fermat's test needs at most $$2\log_2 n$$ of them, some hundreds. *A perfect test that cannot be carried out is worth less than a good one that takes a moment.*

**Check.** (b) 10! + 1 = 3,628,801 = 11 · 329,891 ✓. (d) 5! = 120 is at 0 on the dial of 6 ✓, but 3! = 6 is at 2 on the dial of 4, which is why 4 was excluded.

**Answer:** (a) p divides one of the factors x − 1 and x + 1. (b) 1 and 10; −1. (c) All others cancel in pairs. (d) 0. (e) It takes about n steps.

</details>

**12.** The number 561 = 3 · 11 · 17 is the master of disguise.

- (a) Let a be relatively prime to 561. Show with Fermat that $$a^{560}$$ is at 1 on the dials of 3, of 11 and of 17.
- (b) Why is it then at 1 on the dial of 561 too? So what does the test of Example 3 say, whichever a you take?
- (c) Which a from 1 to 560 betray 561 all the same? How large is their share?
- (d) Now sharpen the test as in Example 3. You get $$2^{280} \equiv 1$$ and $$2^{140} \equiv 67$$. Find factors of 561 from this.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) By Fermat the exponents 2, 10 and 16 lead to 1 on these dials. And 560 = 2 · 280 = 10 · 56 = 16 · 35. So 560 is a multiple of all three.

(b) $$a^{560} - 1$$ is a multiple of 3, of 11 and of 17. These are different primes, so it is a multiple of 561. (That is the Chinese remainder theorem: the address (1, 1, 1) belongs to the 1.) The test says "at 1", for every a that is relatively prime to 561.

(c) Those that have a common divisor with 561. For them the power can never be at 1. There are φ(561) = 2 · 10 · 16 = 320 numbers that are deceived. The other 240 betray it, which is 43 per cent. For large numbers with large factors of this kind it would be next to nothing.

(d) 67² ≡ 1, but 67 is neither 1 nor −1. So 561 is not prime. 67 − 1 = 66 and 67 + 1 = 68: gcd(66, 561) = 33 and gcd(68, 561) = 17. And 33 · 17 = 561.

**Check.** (d) 67² = 4,489 = 8 · 561 + 1 ✓.

**Answer:** (a) 560 is a multiple of 2, 10 and 16. (b) It is a multiple of all three primes; for each such a the test says "at 1". (Numbers like 561 are called **Carmichael numbers**.) (c) The 240 with a common divisor, 43 per cent. (d) 33 and 17.

</details>

**13.** Write down the twelve fractions 1/12, 2/12, up to 12/12, and cancel each as far as it goes.

- (a) Sort them by their denominators. How many have the denominator 12, 6, 4, 3, 2 and 1? What have these numbers to do with φ?
- (b) Show for every n: if you add φ(d) for all divisors d of n, you get n.
- (c) Use this rule alone to find φ(p) and φ(pq) for two different primes p and q.
- (d) The octave has twelve notes. For how many of the jumps 1 to 12 does one visit exactly d different notes?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Four, two, two, two, one, one. These are φ(12), φ(6), φ(4), φ(3), φ(2) and φ(1). A cancelled fraction with the denominator d has a numerator from 1 to d that is relatively prime to d.

{% include figure.html name="iv-parts" caption="Each of the twelve fractions, cancelled, in the row of its denominator. The number in the circle is the numerator." %}

(b) Take the n fractions 1/n to n/n. Each has exactly one cancelled form, and its denominator d divides n. In the other direction each cancelled fraction with a denominator d that divides n appears among them. For each d there are φ(d) of them. So n fractions have been sorted into heaps, and the heaps together are n again.

(c) The divisors of p are 1 and p: 1 + φ(p) = p, so φ(p) = p − 1. The divisors of pq are 1, p, q and pq: 1 + (p − 1) + (q − 1) + φ(pq) = pq. So φ(pq) = pq − p − q + 1 = (p − 1)(q − 1).

(d) With the jump k one visits 12/gcd(k, 12) notes. That is the denominator of the cancelled fraction k/12. So there are φ(d) jumps: four for all 12, two each for 6, 4 and 3, one for 2 (the jump 6), and one for 1 (the jump 12).

**Check.** (a) 4 + 2 + 2 + 2 + 1 + 1 = 12 ✓.

**Answer:** (a) 4, 2, 2, 2, 1, 1: the values of φ. (b) Sort the n fractions by their cancelled denominators. (c) p − 1 and (p − 1)(q − 1). (d) φ(d), for each divisor d of 12.

</details>

## In a paper

J. Lawrence Carter and Mark N. Wegman, *Universal Classes of Hash Functions*, Journal of Computer and System Sciences 18, 1979, pages 143 to 154.

**The task.** Think of a cloakroom with 1,000 hooks. A million different names exist, but only about a thousand guests come. To find a coat quickly, one has a rule that leads from the name to a hook. Such a rule is called a hash function. If two guests get the same hook, their coats hang on top of each other, and one has to search. A good rule spreads the guests evenly.

But there is no rule that is good for all guests. Whatever rule you fix, a million names go to 1,000 hooks, so at least a thousand names share one hook ([lesson 2.7](/math/reading-and-reasoning/contradiction-and-contrapositive/)). If just these come, everything hangs on one hook. And real guests are not random: they come in families, their numbers all end in 0, or somebody wants to annoy you.

**The idea.** Do not look for a good rule. Take a whole *class* of rules and draw one of them by lot when the doors open. The guests can be as nasty as they like, as long as they do not know the lot. The authors call a class **universal** if any two different names meet at the same hook under at most the share 1/b of its rules, where b is the number of hooks. Their first class is made from this lesson. Choose a prime number p, larger than every key, and draw two numbers m and n at random, m not 0. Then

$$h(x) = \bigl((m\,x + n) \bmod p\bigr) \bmod b$$

**Count along.** Take p = 7 and b = 3, and two guests with the numbers 1 and 4. The lot says m = 2 and n = 1. Then guest 1 goes to 2 + 1 = 3 on the dial of 7, and that is hook 0. Guest 4 goes to 9, at 2, hook 2. With m = 1 and n = 0 they go to 1 and 4, and both of these are hook 1. They meet. There are 6 values for m and 7 for n, so 42 lots. Under how many do the two meet?

**Work it.** Let r be the place of x on the dial of p, before the division by b, and s the place of y.

- (a) Guests 1 and 4 on the dial of 7. Which lot (m, n) leads to r = 2 and s = 5? Which one to r = 0 and s = 4?
- (b) Show for every prime p and any two different keys x and y below p: to each pair (r, s) with r ≠ s belongs *exactly one* lot (m, n). Where do you need that p is prime?
- (c) So instead of the lots one may count the pairs (r, s). For p = 7 and b = 3: how many of the 42 pairs meet at the same hook? Is that allowed?
- (d) The authors ask what happens if one saves the n, so h(x) = (mx mod p) mod b. Take p = 23, b = 10 and the keys 1 and 11. Under how many of the 22 values of m do they meet?
- (e) For $$p = 2^j - 1$$ one can avoid the division by p. Explain why, and find 1,000 on the dial of 31 in this way.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Two equations: m + n ≡ 2 and 4m + n ≡ 5. Subtract: 3m ≡ 3, so m = 1 and n = 1. In the second case 3m ≡ 4. The inverse of 3 is 5, so m ≡ 20, at 6, and n ≡ 0 − 6, at 1.

(b) Subtract xm + n ≡ r and ym + n ≡ s: m(x − y) ≡ r − s. Since x and y are different and both below p, x − y is not at 0. On a *prime* dial each such number has an inverse. So

$$m \equiv (r - s)(x - y)^{-1}, \qquad n \equiv r - m x$$

is the only lot. It is a valid one, because r ≠ s makes m different from 0. In the other direction each lot gives a pair with r ≠ s. So lots and pairs correspond one to one, and there are p(p − 1) of each.

(c) Two places meet if they leave the same remainder on division by 3. The places 0, 3, 6 are one group, 1 and 4 one, 2 and 5 one. So there are 3 · 2 + 2 · 1 + 2 · 1 = 10 pairs. Allowed are 42/3 = 14.

{% include figure.html name="iv-meet" caption="The 42 pairs of places. In the tinted fields the two guests meet, at the hook that is written there." %}

(d) m = 1: 1 and 11, both at hook 1. m = 2: 2 and 22, both at hook 2. m = 3: 3 and 33, at 10, so hooks 3 and 0. The last two, m = 21 and 22, are −2 and −1: 21 and 1, both at hook 1, and 22 and 12, both at hook 2. That makes 4 of 22, and allowed are 22/10 = 2.2. Almost twice too many.

(e) $$2^j$$ is at 1. Cut the number into $$x = 2^j x_1 + x_2$$. Then $$x \equiv x_1 + x_2$$. That means: the front digits in twos are simply added to the back ones. 1,000 = 31 · 32 + 8 gives 39, and 39 = 1 · 32 + 7 gives 8.

**Check.** (e) 31 · 32 = 992, and 1,000 − 992 = 8 ✓. (c) The pair (2, 5) of part (a) is one of the ten: with m = 1 and n = 1 both guests go to hook 2 ✓.

**Answer:** (a) (1, 1) and (6, 1). (b) m comes from the inverse of x − y, and n from r. (c) 10, allowed are 14. (d) Under 4, allowed would be 2.2. (e) Because $$2^j \equiv 1$$; 1,000 stands at 8.

</details>

**What came out.** For a random lot each other guest hangs on your hook with a probability of at most 1/b. With 1,000 guests and 1,000 hooks you find on average less than one foreign coat on your hook, *for every list of guests*. It has become one of the standard ideas of computer science. In 2011 it turned out how much it is needed: programs on the internet with a fixed, publicly known rule could be brought to a halt by sending them many thousands of names that all belong to the same hook. After that many programming languages began to draw their rule by lot at each start. (They use other formulas than the one above. The idea is the same.)

**Read closely.** Three things.

*First, over what is the average taken?* "Once again, we emphasize that this result holds for any x and S, and that the average is over the class of hash functions." That is the heart. Most statements about an average speak of an average guest. This one speaks of the worst guest and an average lot. The lot is in your hands and the guest is not. If you read "on average" in a paper, ask: over whose luck?

*Second, the order.* The authors see the weak point themselves: first the rule is chosen, then the guests come. The bound holds "assuming that the user does not choose x based on any knowledge of the hash function chosen". Whoever knows m and n can calculate names for one hook as before. A lot that is printed on the wall is no lot.

*Third, where the prime number does its work.* In the proof there is one short sentence: the two equations "have a unique solution for m and n in the field". There the inverse of x − y is hidden, and with it two conditions. p must be prime, and it must be larger than the keys. Two keys that differ by exactly p always meet, whatever lot is drawn, since on the dial they are the same.

**Four things for a reader.**

- If a proof says "unique solution", write the solution down. Then you see which condition makes it possible.
- Turn a count of strange objects (lots) into a count of simple ones (pairs of places). It is worth looking for such an exchange.
- Try the claim that something "plays an unimportant role". In part (d) the n that is left out costs almost a factor of 2, and with a larger b it comes as close to 2 as you like.
- Ask which random choice an average belongs to.

## In code

Optional. Nothing later depends on it.

The program finds inverses with Euclid, φ from the prime factors and the order from the divisors of φ. Then it shuffles real lists and compares.

```python
from math import gcd


def inverse(a, n):
    """The partner of a on the dial of n, from Euclid's table."""
    r0, r1, x0, x1 = n, a % n, 0, 1
    while r1:
        q = r0 // r1
        r0, r1, x0, x1 = r1, r0 - q * r1, x1, x0 - q * x1
    if r0 != 1:
        raise ValueError(f"{a} and {n} share the divisor {r0}")
    return x0 % n


def phi(n):
    """How many numbers from 1 to n share no divisor with n."""
    left, result, p = n, n, 2
    while p * p <= left:
        if left % p == 0:
            result -= result // p
            while left % p == 0:
                left //= p
        p += 1
    return result - result // left if left > 1 else result


def order(a, n):
    """The length of the ring of a: test the divisors of phi(n)."""
    if gcd(a, n) > 1:
        raise ValueError("no ring through 1")
    size = phi(n)
    return next(k for k in range(1, size + 1)
                if size % k == 0 and pow(a, k, n) == 1 % n)


def shuffle(deck, top_stays):
    half = len(deck) // 2
    upper, lower = deck[:half], deck[half:]
    first, second = (upper, lower) if top_stays else (lower, upper)
    return [card for pair in zip(first, second) for card in pair]


def by_hand(size, top_stays):
    """Shuffle a real list until it is in order again."""
    new = list(range(size))
    deck, count = shuffle(new, top_stays), 1
    while deck != new:
        deck, count = shuffle(deck, top_stays), count + 1
    return count


if __name__ == "__main__":
    print("inverses:", inverse(50, 97), inverse(35, 96), inverse(7, 26))
    print("phi:", [phi(n) for n in (12, 51, 53, 55, 77, 1000)])
    print("cards   out: ring, shuffled    in: ring, shuffled")
    for size in (30, 32, 36, 52, 54, 104):
        out, inn = order(2, size - 1), order(2, size + 1)
        a, b = by_hand(size, True), by_hand(size, False)
        print(f"{size:5} {out:10} {a:9} {inn:11} {b:9}")
    big = 10**60 + 7
    print("a large dial:", inverse(3**100, big) * 3**100 % big)
```

It prints:

```text
inverses: 33 11 15
phi: [4, 32, 52, 40, 60, 400]
cards   out: ring, shuffled    in: ring, shuffled
   30         28        28           5         5
   32          5         5          10        10
   36         12        12          36        36
   52          8         8          52        52
   54         52        52          20        20
  104         51        51          12        12
a large dial: 1
```

The last line takes a dial with 61 digits. No list and no walk would help there.

**Your turn.** How often is Fermat's test deceived? Find all odd numbers below 10,000 that are not prime and still pass the test with 2, then those that also pass with 3, and then those that pass with every number that has no common divisor with them. After that, check the claim of the paper for p = 23 and b = 10: go through all pairs of keys and all lots, once with n and once without.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.


def prime(n):
    return n > 1 and all(n % d for d in range(2, int(n**0.5) + 1))


def deceived(n, a):
    """n is not prime, but Fermat's test with a does not notice it."""
    return not prime(n) and pow(a, n - 1, n) == 1


if __name__ == "__main__":
    odd = range(3, 10_000, 2)
    fools = [n for n in odd if deceived(n, 2)]
    print(len(fools), "numbers fool the 2:", *fools[:5], "...")
    both = [n for n in fools if deceived(n, 3)]
    print(len(both), "of them also fool the 3:", *both)
    masters = [n for n in fools
               if all(pow(a, n - 1, n) == 1
                      for a in range(2, 200) if gcd(a, n) == 1)]
    print("masters of disguise:", *masters)

    p, b = 23, 10
    worst = [0, 0]
    for x in range(p):
        for y in range(x):
            free = sum((m * x + n) % p % b == (m * y + n) % p % b
                       for m in range(1, p) for n in range(p))
            bare = sum(m * x % p % b == m * y % p % b
                       for m in range(1, p))
            worst = [max(worst[0], free / (p * (p - 1))),
                     max(worst[1], bare / (p - 1))]
    print(f"worst share of collisions: {worst[0]:.3f} with n, "
          f"{worst[1]:.3f} without")
```

It prints, below the lines from above:

```text
22 numbers fool the 2: 341 561 645 1105 1387 ...
7 of them also fool the 3: 1105 1729 2465 2701 2821 6601 8911
masters of disguise: 561 1105 1729 2465 2821 6601 8911
worst share of collisions: 0.063 with n, 0.182 without
```

There are 1,229 prime numbers below 10,000, and only 22 others pass the test with 2. So it is a good test, and still no proof. The 561 is missing in the second list although it is a master of disguise: 3 is one of its divisors, and that betrays it. For the lots: with n the worst share is below 1/b = 0.1, as promised. Without n it is 0.182, which is 4 of 22.

</details>
