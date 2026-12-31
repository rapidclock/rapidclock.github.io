---
title: "Modular Arithmetic"
description: "You mistype one digit of an account number, and the phone says at once that it is wrong. It is in a tunnel, it has asked nobody, and it does not know which accounts exist. It only knows what is left over when a number of 24 digits is divided by 97. You learn to work that out on paper in a minute, by calculating on a dial instead of a line. On the way you find out why one wrong digit can never slip through, how to raise a number to a power with hundreds of digits, and why every list of powers runs in a ring. Then you date an old concert ticket, read a digit under a coffee stain, plan a table tennis evening, and find a hidden twin in a famous paper on random numbers."
level: Beginner
time: 5 h
math: true
prereqs:
  - /math/discrete-mathematics/divisibility-and-euclid/
  - /math/functions/functions-in-pieces/
next:
  - /math/discrete-mathematics/inverses-fermat-and-euler/
---

## The problem

Casey has found a room and wants to pay the first month's rent. The train is in a long tunnel. Casey types the landlord's account number from a photo into the bank's app, 22 characters, and presses "next".

{% include figure.html name="md-app" caption="One digit is wrong. The photo says 0532, and Casey typed 0582." %}

The answer comes at once. *This number is not correct.* Casey looks again, finds the mistake and corrects it.

Only later, back in the daylight, does Casey begin to wonder. In the tunnel the phone had no network. It could not ask the bank whether the account exists. It cannot have a list of all accounts of Europe in its memory either. Still, it was certain.

Three questions, then.

- How can a phone know that a number is wrong, if it does not know which numbers are right?
- The secret is a division by 97. But the number has 24 digits, and a pocket calculator shows ten or twelve. *How do you divide a number that does not fit?*
- Is there a mistake that slips through?

## Building the idea

### Step 1: A dial instead of a line

It is 22 o'clock. In nine hours it will be 7 o'clock, and nobody says 31 o'clock. A clock does not count how often the hand has gone round. It shows only what is left over.

Every whole number n has such a dial, with the places 0, 1, 2, up to n − 1. Wind the line of whole numbers round it like a thread round a reel.

{% include figure.html name="md-wound" caption="The whole numbers, wound round a dial with seven places. The numbers 3, 10, 17 and 24 lie on the same ray." %}

The numbers 3, 10, 17 and 24 come to lie on one ray. They differ by full turns, that is by multiples of 7. On this dial they are *the same place*. That is written

$$24 \equiv 3 \pmod 7$$

and read "24 is congruent to 3 modulo 7". The sign with three strokes and the word are from Carl Friedrich Gauss. There are two ways to say what it means, and you will need both.

- **By what is left over.** Divided by 7, both leave the same remainder.
- **By the difference.** 7 divides 24 − 3.

Two numbers with this relation are called **congruent**, and the number 7, the size of the dial, is called the **modulus**. You have met the sign in [lesson 3.8](/math/functions/functions-in-pieces/). There it was a way to speak. Now it becomes a way to calculate.

Going back works as well. One step to the left of 0 stands 6. So −1 and 6 are the same place, and

$$-1 \equiv 6 \pmod 7$$

Keep this one in mind. *A number just below a full turn is a small negative number.* It will save you a lot of work.

### Step 2: Full turns may be thrown away at any time

You want to know which weekday it will be in 17 + 9 days. You can add first, 26, and throw away the full weeks: 5. Or you throw away first: 17 is 3 and 9 is 2, together 5. The same.

That this works for a sum is no surprise. The full turns of the two parts are full turns of the sum. But it also works for a product, and that is not obvious at all. A garden has 9 rows of 17 lettuces. How many are left over when they are packed in sevens?

{% include figure.html name="md-rect" caption="17 wide, 9 high, cut into sevens. Every block that has a side of 7 can be packed without a rest." %}

Look at the blocks. Each block with a side of 7 is a multiple of 7, however long the other side is. Only the small corner has no such side. It holds 2 · 3 = 6 lettuces, and so 6 are left over. (Check: 9 · 17 = 153 = 21 · 7 + 6.)

So the rule of the dial is this.

> While you add, subtract or multiply, you may replace any number by another one that stands at the same place. The place of the result does not change.

You never have to carry a large number. What is 2,026 · 1,999 on the dial of 7? 2,026 is 3, because 2,023 is 7 · 289. And 1,999 is 4, because 1,995 is 7 · 285. So the product is at 12, which is 5. Two short divisions, and the number 4,049,974 was never needed. Calculating in this way is called **modular arithmetic**.

### Step 3: A number that does not fit

Now the 24 digits. A long number is nothing but a sum of products. 3,704 is 37 · 100 + 4. And you may replace the 100.

$$100 = 97 + 3 \equiv 3 \pmod{97}$$

*On the dial of 97 a hundred is only a three.* That is all you need. Read the number in pairs of digits from the left, and carry only one small number along:

> Multiply what you have by 3, add the next pair, throw away the 97s.

Before that, the app moves things round. The first four characters go to the end, and each letter becomes a number: A is 10, B is 11, and so on to Z, which is 35. Casey's correct number DE89 3704 0044 0532 0130 00 turns into

> 37 04 00 44 05 32 01 30 00 13 14 89

where 13 and 14 are D and E. Now go through it.

| next pair | times 3, plus pair | is at |
| --- | --- | --- |
| 37 | the start | 37 |
| 04 | 111 + 4 = 115 | 18 |
| 00 | 54 + 0 = 54 | 54 |
| 44 | 162 + 44 = 206 | 12 |
| 05 | 36 + 5 = 41 | 41 |
| 32 | 123 + 32 = 155 | 58 |
| 01 | 174 + 1 = 175 | 78 |
| 30 | 234 + 30 = 264 | 70 |
| 00 | 210 + 0 = 210 | 16 |
| 13 | 48 + 13 = 61 | 61 |
| 14 | 183 + 14 = 197 | 3 |
| 89 | 9 + 89 = 98 | **1** |

Twelve short lines, and you know what a number of 24 digits leaves on division by 97. The remainder is 1.

The same thought explains the rules for digits that you may know from school. On the dial of 9 a ten is a 1, and so are a hundred and a thousand. Therefore *a number leaves the same remainder on division by 9 as the sum of its digits.* On the dial of 11 a ten is −1. So there you take the digits with changing signs, from the right: 5,281 is at 1 − 8 + 2 − 5 = −10, which is 1. No rule has to be learned. Ask what 10 is on the dial, and the rule is there.

### Step 4: What the phone knows

Here is the whole secret. **An account number of this kind is built in such a way that the remainder on division by 97 is 1.** The phone goes through your table. If the last line is not 1, somebody has made a mistake.

The bank can always arrange this, because two of the characters are free. They stand after the country's letters, here 89, and are called **check digits**. The bank first puts 00 there. Then the last line of the table reads 9 + 00 = 9. To get from 9 to 1 on this dial, you have to go 89 further, since 9 + 89 = 98. So the check digits are 89. In general, if the remainder with 00 is r, they are 98 − r.

So the number carries a small statement about itself, and *a wrong number contradicts itself.* That is how one can know that something is wrong without knowing what is right.

### Step 5: Which mistakes does it see?

Follow Casey's mistake through the table. Up to 05 nothing is different. Then comes 82 instead of 32.

| pair | right | typed | gap |
| --- | --- | --- | --- |
| 32 or 82 | 58 | 11 | 50 |
| 01 | 78 | 34 | 53 |
| 30 | 70 | 35 | 62 |
| 00 | 16 | 8 | 89 |
| 13 | 61 | 37 | 73 |
| 14 | 3 | 28 | 25 |
| 89 | **1** | **76** | **75** |

The gap is taken on the dial, from right to typed. (From 58 to 11 it is −47, which is 50.) The gap is multiplied by 3 in every line. Can it become 0 by that?

Think of the whole number. One digit is wrong by d, and d is at most 9. If it stands k places from the right end, the number has changed by $$d\cdot 10^k$$. The phone is fooled only if 97 divides this. But 97 is a prime number, and [a prime cannot be shared out](/math/discrete-mathematics/divisibility-and-euclid/): it would have to divide d, or one of the tens. It divides neither. *So one wrong digit is always noticed.* Not nearly always. Always.

The second mistake that people make is to swap two digits. Say a stands in front of b, and you type b a. The change is

$$(10b + a) - (10a + b) = 9\,(b - a)$$

times a power of 10. Again 97 divides none of the factors, unless a = b, and then nothing was swapped. *So each swap of two neighbouring digits is noticed too.* (A letter next to a digit is another case. B becomes 11, so B1 and 1B both turn into 111, and the phone cannot tell them apart. British account numbers have such letters inside, German ones do not.)

And what slips through? Every change that is a multiple of 97. If you type 0141 instead of 0044, the number grows by 97 times a power of ten, and the phone is content. But for that you must make at least two mistakes that fit each other. Here they are 0 to 1 and 4 to 1. If somebody types digits without any sense, about one number in 97 passes.

So a green tick says: *this number can exist.* It does not say that it does exist, and it says nothing at all about whose it is. If a letter tells you that your landlord has a new account, the check will be passed. A swindler also has an account with correct check digits. Call the landlord, and not with the telephone number from the letter.

### Step 6: High powers

How much does a mistake in the very first digit weigh? It stands 23 places from the right end. So the question is where $$10^{23}$$ stands on the dial of 97.

You could multiply by 10 again and again, 22 times. But look what squaring does. From $$10^2$$ you come to $$10^4$$ in one step, then to $$10^8$$, then to $$10^{16}$$. *Each squaring doubles the exponent.*

$$\begin{aligned} 10^2 &= 100 \equiv 3 \\[4pt] 10^4 &\equiv 3^2 = 9 \\[4pt] 10^8 &\equiv 9^2 = 81 \\[4pt] 10^{16} &\equiv 81^2 \equiv 62 \end{aligned}$$

For the last line use the friend from Step 1. 81 is 16 below a full turn, so it is −16, and (−16)² = 256 = 2 · 97 + 62.

Now put 23 together from these exponents: 23 = 16 + 4 + 2 + 1.

{% include figure.html name="md-ladder" caption="Square your way up, and multiply those that add up to the exponent." %}

$$\begin{aligned} 10^{23} &= 10^{16}\cdot 10^4\cdot 10^2\cdot 10 \\[4pt] &\equiv 62\cdot 9\cdot 3\cdot 10 \equiv 56 \end{aligned}$$

Seven multiplications instead of 22. If Casey types a 4 instead of the 3 at the very beginning, the last line will be 1 + 56 = 57.

This is called **repeated squaring**. Seven instead of 22 is nice. But the gain grows. For an exponent of a million you need at most 38 multiplications. For an exponent with three hundred digits you need about two thousand at most, and multiplying one after the other would not be finished before the sun goes out. In lesson 19.4 this very calculation protects a secret.

### Step 7: Powers run in rings

Start at 1 and multiply by 3 again and again, on the dial of 7. You get 1, 3, 2, 6, 4, 5 and then 1. From here on everything repeats, because the next number depends only on the place where you are.

{% include figure.html name="md-rings" caption="Three multiplications as walks on a dial. The place 0 is never reached from 1. The first two walks come back to 1, the third does not." %}

It must be so on every dial. There are only n places. After n steps at the latest you stand on a place where you have been before ([lesson 2.7](/math/reading-and-reasoning/contradiction-and-contrapositive/): more visits than places). *So every list of powers ends in a ring.* That gives a second way to a high power. The ring of 3 on the dial of 7 has six places. 100 is 16 · 6 + 4, so $$3^{100}$$ stands where $$3^4$$ stands, at 4.

Two things in the figure are worth a second look. Times 2 on the dial of 7 makes a ring of only three, and those who start elsewhere run in another ring. And on the dial of 12 the walk begins with a tail, 1 and 2, to which it never comes back. When does that happen? If you can always tell where you came from, there can be no tail, since a tail is a place where two ways run together: from 2 and from 8 you both come to 4. For a multiplication by a, two ways run together exactly when a and n have a common divisor larger than 1.

What about the 10 on the dial of 97? Its ring has 96 places, all except 0. No smaller number of steps leads back to 1. That is worth gold for the bank. If two digits at a distance of m places are swapped, the change is (b − a) times a power of 10 times $$10^m - 1$$. And $$10^m$$ is not at 1 for any m from 1 to 95. *So a swap is noticed at any distance.* Of the numbers below 100, 97 is the largest one that is prime, and it does all this for the price of two digits.

{% include viz.html type="function-plot" family="dial" caption="A walk on a dial. Choose the size of the dial, the step, and whether the step is added or multiplied. The panel says how long the ring is and whether there is a tail." %}

*Try it:* choose "multiply", the dial of 13 and the step 5. The ring has four places. Now move the start to 2: another ring of four, and at 4 a third one. Then take the step 6: one ring through all twelve. You will meet these two again in the paper. At last take the dial of 24 and the step 10, and look at the tail.

### Step 8: Two things that are not allowed

On the dial you may add, subtract and multiply. With so much freedom one forgets easily that two things are missing.

**You may not simply divide.** On the dial of 10, 2 · 1 and 2 · 6 stand at the same place, 2. Still 1 and 6 are different. *From 2a ≡ 2b it does not follow that a ≡ b.*

{% include figure.html name="md-fold" caption="On the dial of 10. Times 2 lays two numbers on one place. Times 3 only changes the order." %}

The picture shows the reason. Times 2 folds the dial of 10 on itself. 0 and 5 land on the same place, 1 and 6 as well. Whoever stands at 2 cannot know where they came from. With times 3 nothing is folded, and one can go back. What decides is the common divisor of the factor and the modulus:

$$\begin{aligned} c\,a &\equiv c\,b \pmod n \\[4pt] \text{says only}\quad a &\equiv b \pmod{\tfrac{n}{\gcd(c,\,n)}} \end{aligned}$$

If c and n are relatively prime, the greatest common divisor is 1, and you may cancel c as usual. If not, you may cancel it too, but the dial becomes smaller. That is all of it. In the next lesson this going back gets a name and a method.

**You may not throw full turns out of an exponent.** On the dial of 7, 10 stands at 3. But $$2^{10} = 1{,}024$$ stands at 2 and $$2^3 = 8$$ stands at 1. The exponent is no number on this dial. It counts how often you multiply. If it has a dial at all, then it is the ring of Step 7: the ring of 2 has three places, so exponents may be reduced by threes, and $$2^{10}$$ stands where $$2^1$$ stands. If the walk has a tail, reduce only until you stand in the ring, not further. On the dial of 12 the powers of 2 are at 1, 2, 4, 8, 4, 8, and the ring has two places. The exponent 100 may be reduced to 2, and $$2^{100}$$ stands at 4. Reduced to 0 it would give 1, and that is wrong.

## Where the formula comes from

**Why ≡ behaves like an equals sign.** a ≡ b (mod n) means that n divides a − b. Then a is at the same place as itself, since n divides 0. If a is with b, then b is with a. And if a is with b and b with c, then a is with c, because

$$a - c = (a - b) + (b - c)$$

and both brackets are multiples of n. So the numbers fall into n classes, and no number is in two of them. These are the rays of the figure in Step 1.

**Sum and product.** Let a ≡ a′ and b ≡ b′. That means a = a′ + kn and b = b′ + ln with whole numbers k and l. For the sum, a + b = a′ + b′ + (k + l)n. For the product, multiply out:

$$ab = a'b' + n\,(a'l + b'k + kln)$$

The bracket is a whole number. So ab − a′b′ is a multiple of n. These are the four blocks of the lettuces: a′b′ is the corner, and the three others contain an n. A power is a product of equal factors, so $$a^k \equiv a'^{\,k}$$. And whatever is built from sums and products, each polynomial with whole coefficients too, may be calculated on the dial from the first line on.

**The rule for cancelling.** Let ca ≡ cb (mod n), so n divides c(a − b). Put d = gcd(c, n), c = d·c′ and n = d·n′. Divide by d: n′ divides c′(a − b). Now c′ and n′ have no common divisor any more, since d was the greatest one. By [lesson 19.1](/math/discrete-mathematics/divisibility-and-euclid/) (Problem 4) n′ must then divide a − b. That is a ≡ b (mod n/d). In the other direction, if a − b is a multiple of n′, then c(a − b) is a multiple of d·n′ = n. So the two statements say exactly the same.

**The number of multiplications.** Write the exponent e in twos: e = 16 + 4 + 2 + 1. If $$2^m$$ is the largest part, then you square m times, and you multiply the marked numbers, at most m + 1 of them, which are at most m multiplications. Together at most 2m, and since $$2^m \le e$$, that is at most $$2\log_2 e$$. For a million, m = 19, which makes 38.

**When a list of powers has no tail.** Let gcd(a, n) = 1. Two of the powers must stand at the same place, $$a^i \equiv a^j$$ with i < j. You may cancel $$a^i$$, and what remains is $$1 \equiv a^{j-i}$$. So the walk comes back to its start, and there is no tail. In the other direction: if $$a^k \equiv 1$$ for some k ≥ 1, then $$a\cdot a^{k-1} - 1$$ is a multiple of n. A number that divides both a and n would divide 1. So gcd(a, n) = 1. *The walk returns to 1 exactly when a and n are relatively prime.*

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Draw the rectangle with the corner. Everything with a side of n is gone, the corner stays: that is the rule for products, and the sum is easier. Then ask of every number that annoys you: what is it on this dial? A hundred is 3, a ten is −1, a thousand is −1. That gives you each rule for digits when you need it. And when you want to cancel, draw the arrows of times 2 on the dial of 10. You will see the fold, and you will ask for the common divisor.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Which year is it?

Keo buys an old coat at a flea market. In the inner pocket is a concert ticket. "Friday, 14 June, 8 p.m., row 7." The name of the band has faded, and there is no year. The hall printed on it stood from 1998 to 2010.

**Asked.** The year of the concert.

**Plan.** Weekdays live on a dial of 7. A year has 365 days, and 365 = 52 · 7 + 1. So from one 14 June to the next the weekday moves on by *one*, and by two if a 29 February lies between. Take a day that you know and walk back.

**Work.** Look at any calendar: 14 June 2026 is a Sunday. Between June 2010 and June 2026 lie 16 years and four days of 29 February, in 2012, 2016, 2020 and 2024. That moves the weekday on by

$$16 + 4 = 20 \equiv 6 \pmod 7$$

So 14 June 2010 stands six places before a Sunday, and that is a Monday. Now go back year by year. Each time it is one day earlier, and two days when you step over the 29 February of 2008, 2004 or 2000.

{% include figure.html name="md-ticket" caption="The weekday of 14 June. Read from left to right it goes one row down each year, and two rows after a 29 February." %}

2009 Sunday, 2008 Saturday, 2007 Thursday, 2006 Wednesday, 2005 Tuesday, 2004 Monday, 2003 Saturday, **2002 Friday**, 2001 Thursday, 2000 Wednesday, 1999 Monday, 1998 Sunday.

There is one Friday among them. The concert was in 2002.

**Close.** Test it in one leap. From 2002 to 2026 are 24 years with six days of 29 February, together 30, which is at 2. Two days after a Friday comes a Sunday ✓. How good was the clue? A weekday comes back after 5, 6 or 11 years (as long as no year like 1900 or 2100 lies between, which skips its leap day). So a window of 13 years gives one, two or three answers, most often two. Keo was lucky. If the hall had stood until 2013, there would have been a second Friday, in 2013. Then Keo would have needed another clue, for example a price in a currency that no longer exists.

### Example 2: Your move. The coffee stain

Micah has to pay an invoice from Austria. There is a coffee stain on the account number, and under it one digit cannot be read:

> AT70 9912 0042 1?60 3851

Try it for ten minutes before you open the rest. Moved round, with A = 10 and T = 29, the pairs are 99 12 00 42 1? 60 38 51 10 29 70. (For a first pair above 97, take away 97 at once.)

- (a) Put a 0 where the stain is. What is the remainder on division by 97?
- (b) How much does the remainder move if the hidden digit is one larger?
- (c) Which digit is under the stain?
- (d) Could a second digit fit as well?
- (e) Now the stain covers a whole pair. How many of the 100 possibilities fit?
- (f) Micah's app accepts the number. What does Micah know now, and what not?

<details class="check" markdown="1">
<summary>Part (a): the remainder with a 0</summary>

Times 3, plus the next pair, throw away the 97s:

99 → 2, then 6 + 12 = 18, then 54, then 162 + 42 = 204 → 10, then 30 + 10 = 40, then 120 + 60 = 180 → 83, then 249 + 38 = 287 → 93, then 279 + 51 = 330 → 39, then 117 + 10 = 127 → 30, then 90 + 29 = 119 → 22, then 66 + 70 = 136 → 39.

**Answer:** 39. It ought to be 1.

</details>

<details class="check" markdown="1">
<summary>Part (b): the weight of the hidden digit</summary>

The digit is the last one of the fifth pair. Six pairs come after it, and in each step the remainder is multiplied by 3. So one unit more grows to

$$3^6 = 729 = 7\cdot 97 + 50 \equiv 50$$

**Answer:** The remainder moves on by 50.

</details>

<details class="check" markdown="1">
<summary>Part (c): the digit</summary>

You need 39 + 50d ≡ 1, so 50d ≡ −38 ≡ 59. You may not divide by 50 (not yet). But there are only ten digits, so walk: 50, then 100 → 3, then 53, 6, 56, 9, **59**. That is the seventh step.

**Answer:** The digit is 7. The number is AT70 9912 0042 1760 3851.

**Close.** Put it in: 39 + 7 · 50 = 389 = 4 · 97 + 1 ✓.

</details>

<details class="check" markdown="1">
<summary>Part (d): a second one?</summary>

If d and e both fit, then 50(d − e) ≡ 0. The number 97 is prime and does not divide 50, so it divides d − e. But two digits differ by at most 9.

**Answer:** No. One missing digit can always be found, and it is always unique.

</details>

<details class="check" markdown="1">
<summary>Part (e): a whole pair</summary>

By the same reason, a pair p fits if it stands at one certain place on the dial of 97. The pairs 00 to 96 are all places once. The pairs 97, 98 and 99 are the places 0, 1 and 2 a second time.

**Answer:** Exactly one, and if it is 00, 01 or 02, there is a second one: 97, 98 or 99.

**Close.** So the two check digits can replace about two lost digits, not more. With three, about ten possibilities would be left.

</details>

<details class="check" markdown="1">
<summary>Part (f): what does Micah know?</summary>

If only the stain was the trouble, and everything else was read correctly, the number is certain, because of (d). If a second digit was read wrongly, then in most cases no digit at all would fit under the stain, because ten digits reach only ten of the 97 places. So it is a good sign that one was found. It is not a proof: about one misreading in fourteen leaves a digit that fits. Then "7" is wrong too, and the app is content all the same, because Micah has *made* the number fit.

**Answer:** Micah knows that the number is well formed, and that it is the only one that fits to all other digits as they were read. It is no proof that those were read correctly, and none that the account belongs to the firm.

**Close.** Most banks show the name of the owner or send a warning if it does not match. That is a second, independent check. Use both.

</details>

### Example 3: Off the usual path. The honey that was cat food

In Lennon's farm shop the scanner is broken, and Lennon types in the 13 digits under the bars of a jar of honey by hand. The till beeps and shows: cat food, 12 tins. Lennon types the number again, and now it is honey.

In such a barcode the last digit is a check digit. The digits get the weights 1, 3, 1, 3 and so on, in turn, and the total must end in 0. On the dial of 10 it must stand at 0. The honey is 4012345726091. Lennon had typed 4012345276091.

**Asked.** Does the check digit notice when two neighbours are swapped?

**The wrong turn.** Lennon writes down two neighbours a and b with the weights 1 and 3. Before, they give a + 3b. After the swap, b + 3a. The change is

$$(b + 3a) - (a + 3b) = 2a - 2b$$

"The till notices nothing only if the change is 0. So 2a − 2b = 0, then a = b, and then nothing was swapped. So each swap is noticed. It can't have been my typing. There must be a mistake in the list of goods."

**What went wrong.** The till notices nothing if the change is *at the place* 0. That is less than being 0. From 2a ≡ 2b (mod 10) Lennon has cancelled the 2. But 2 and 10 have the common divisor 2.

**How to notice.** Before you cancel on a dial, ask for the greatest common divisor of the factor and the modulus. If it is not 1, stop. A second warning was there as well: Lennon *had* an example. The shop had just shown that it can happen. An argument that says "impossible" about something that has happened has a hole in it, and one should look for the hole, not for somebody else.

**The right way.** Cancel the 2, and the dial shrinks to 10/2 = 5:

$$\begin{aligned} 2a &\equiv 2b \pmod{10} \\[4pt] \text{says}\quad a &\equiv b \pmod 5, \text{ no more} \end{aligned}$$

So the swap is not noticed when the two digits differ by 5: 0 and 5, 1 and 6, 2 and 7, 3 and 8, 4 and 9. Lennon had swapped 7 and 2.

{% include figure.html name="md-swap" caption="The two numbers. The swap changes the total by 10, and on the dial of ten that is nothing." %}

There are 10 · 9 = 90 ordered pairs of different digits, and 10 of them differ by 5. So if all pairs are equally common, one swap in nine slips through.

**Close.** One wrong digit, by contrast, is always noticed here too: the change is d or 3d with d from 1 to 9, and neither is a multiple of 10. That was the more important promise, because a scanner does not swap digits. A person does. So for typing by hand there is a second check that costs nothing: *look at the name that the till shows.* And who wants to do without it takes a prime number larger than 10 as the modulus, as the bank does. Problem 13 shows that with the ten digits and weights on a dial of 10 it can't be repaired at all.

## What people get wrong

**1. "It is at the same place, so it is the same number."** On the dial of 7, 24 and 3 are the same place. If the question was how many days, they are different. The dial throws something away, and it doesn't come back. *How to notice:* ask what the question wants, a place or an amount. Weekday: place. Rent for 24 days: amount.

**2. Throwing full turns out of an exponent.** From 10 ≡ 3 (mod 7) somebody makes $$2^{10} \equiv 2^3$$. *How to notice:* underline what the modulus may touch: numbers that are added or multiplied. An exponent counts. It has another dial, the length of the ring.

**3. Cancelling without asking.** From 6x ≡ 6 (mod 9) follows x ≡ 1 (mod 3), and that allows 1, 4 and 7. *How to notice:* say the greatest common divisor aloud before you strike out a factor. If it isn't 1, write a smaller modulus.

**4. The mean of two times.** A nurse sleeps from 23 o'clock and once from 1 o'clock. "On average from (23 + 1)/2 = 12 o'clock." At noon. A mean divides by 2, and on the dial of 24 the halves of 24 are two places: 12 and 0. *How to notice:* the mean lies far from all the values. Measure from a point near them, for example from midnight: −1 and +1, mean 0.

**5. Counting the wrong thing by one.** The course lasts from Monday the 3rd to Friday the 14th. Those are 11 steps but 12 days. *How to notice:* try it with one day. From the 3rd to the 3rd are 0 steps and 1 day. Weekdays move by steps.

**6. Trusting the sign of a program.** Ask some programming languages for the remainder of −1 by 7, and they answer −1, not 6. That was Example 3 in [lesson 3.8](/math/functions/functions-in-pieces/). *How to notice:* test with −1 before you use it. If it comes out negative, add n and take the remainder again.

**7. "The check was passed, so it is right."** The rule of nine, check digits, a look at the last digit: all of them can show that something is wrong, and none can show that it is right. *How to notice:* ask how many wrong results would pass as well. With the dial of 9 it is one in nine, with 97 one in 97. The more places a dial has, the more a pass is worth, but it is never a proof.

## Your turn

Thirteen problems. The first five train the hand, the next five take you out into the world, and the last three ask for more.

### Warm-up

**1.** Answer without a calculator, and never carry a number larger than you need.

- (a) Today is a Monday. Which weekday is it in 1,000 days?
- (b) At which place of the dial of 6 does −17 stand?
- (c) What is left over from 47 · 38 on division by 5?
- (d) It is 15 o'clock. What time is it in 100 hours, and what time was it 100 hours ago?
- (e) What is left over from 2,026³ on division by 5?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 1,000 = 142 · 7 + 6. Six days after a Monday is a Sunday. (Or: one day before a Monday.)

(b) Add full turns until you are on the dial: −17 + 18 = 1.

(c) 47 is 2 and 38 is 3. So 6, and that is 1.

(d) 100 = 4 · 24 + 4. So four hours later, 19 o'clock, and four hours earlier, 11 o'clock.

(e) 2,026 is 1, and 1³ = 1.

**Check.** (c) 47 · 38 = 1,786, which ends in 6, and 6 is at 1 ✓. (b) −17 = −3 · 6 + 1 ✓.

**Answer:** (a) Sunday. (b) 1. (c) 1. (d) 19 o'clock and 11 o'clock. (e) 1.

</details>

**2.** True or false? Give a reason, or an example that breaks it. All letters are whole numbers.

- (a) If a ≡ b (mod 12), then a ≡ b (mod 4).
- (b) If a ≡ b (mod 4), then a ≡ b (mod 12).
- (c) If a ≡ b (mod 4) and a ≡ b (mod 6), then a ≡ b (mod 24).
- (d) If a² ≡ b² (mod 8), then a ≡ b or a ≡ −b (mod 8).
- (e) If a ≡ b (mod 3), then $$2^a \equiv 2^b \pmod 3$$, for a and b from 0 on.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) True. 12 divides a − b, and 4 divides 12, so 4 divides a − b.

(b) False. 0 and 4 are together on the dial of 4, but not on the dial of 12.

(c) False. 0 and 12 are together on the dials of 4 and 6, but not on that of 24. What is true: a − b is a multiple of both, so a multiple of their least common multiple 12. For two sizes that are relatively prime the product would be right.

(d) False. 1² = 1 and 3² = 9 are at the same place on the dial of 8. But 3 is neither at 1 nor at −1, which is 7. On a line, a² = b² leaves only ±. On a dial it can be more, since 3² − 1² = 2 · 4, and a product can be a multiple of 8 without one of the factors being one.

(e) False. 0 ≡ 3, but $$2^0 = 1$$ and $$2^3 = 8$$, which is at 2. An exponent has another dial.

**Check.** In each "false" the example was put in and calculated. One example is enough to break a rule. In (a) an example would not have been enough.

**Answer:** Only (a) is true.

</details>

**3.** High powers.

- (a) Where does $$3^{100}$$ stand on the dial of 7? Find it by repeated squaring, and compare with Step 7.
- (b) What is the last digit of $$7^{222}$$?
- (c) What are the last two digits of $$2^{1000}$$?
- (d) How many multiplications does repeated squaring need for the exponent 1,000? And how many are needed if one multiplies one after the other?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$3^2 \equiv 2$$, $$3^4 \equiv 4$$, $$3^8 \equiv 16 \equiv 2$$, and from here on 2 and 4 take turns: $$3^{16} \equiv 4$$, $$3^{32} \equiv 2$$, $$3^{64} \equiv 4$$. Since 100 = 64 + 32 + 4, the result is 4 · 2 · 4 = 32, at 4.

(b) The last digit is the place on the dial of 10. The powers of 7 are at 7, 9, 3, 1, a ring of four. 222 = 55 · 4 + 2. So the last digit is that of 7², which is 9.

(c) Dial of 100. $$2^{10} = 1{,}024$$ is at 24. $$2^{20}$$ is at 24² = 576, so at 76. And now something nice happens: 76² = 5,776 is at 76 again. So each power of $$2^{20}$$ stands at 76, and $$2^{1000} = (2^{20})^{50}$$.

(d) 1,000 = 512 + 256 + 128 + 64 + 32 + 8. That is $$2^9$$ at the top, so 9 squarings, and six numbers to multiply, which are 5 multiplications.

**Check.** (a) Step 7 said 4 ✓. (c) $$2^{1000}$$ must be divisible by 4, and 76 is ✓.

**Answer:** (a) At 4. (b) 9. (c) 76. (d) 14 instead of 999.

</details>

**4.** Rules for digits, made on the spot. Take N = 123,456,789.

- (a) What does N leave on division by 9 and by 11?
- (b) 7 · 11 · 13 = 1,001. At which place does 1,000 stand on the dials of 7, 11 and 13? Make a rule for blocks of three digits, and find what N leaves on division by 7 and by 13.
- (c) Write any three digits twice, such as 417,417. Why is such a number always divisible by 7, 11 and 13?
- (d) Why do the last two digits decide whether a number is divisible by 4?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The digits add up to 45, and that is 0 on the dial of 9. For 11, change the signs from the right: 9 − 8 + 7 − 6 + 5 − 4 + 3 − 2 + 1 = 5.

(b) 1,001 is at 0 on all three dials, so 1,000 is at −1. Then a million is at 1, and so on in turn. The rule: *take the blocks of three with changing signs, from the right.* 789 − 456 + 123 = 456. On division by 7, 456 = 65 · 7 + 1. On division by 13, 456 = 35 · 13 + 1.

(c) The blocks cancel: 417 − 417 = 0. Or look at it directly: 417,417 = 417 · 1,001.

(d) 100 is a multiple of 4, so on the dial of 4 all hundreds are at 0. Only the last two digits are left.

**Check.** The rule of (b) must also give what (a) gave for 11: 456 = 41 · 11 + 5 ✓.

**Answer:** (a) 0 and 5. (b) It stands at −1 on each. N leaves 1 on division by 7 and 1 on division by 13. (c) It is a multiple of 1,001. (d) Because 100 is at 0 on the dial of 4.

</details>

**5.** Find all places x on the dial that fit. In two of them you may cancel, but then you must say on which dial.

- (a) 5x ≡ 1 (mod 12)
- (b) 4x ≡ 2 (mod 6)
- (c) 6x ≡ 4 (mod 9)
- (d) 6x ≡ 3 (mod 9)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 5 and 12 are relatively prime, so nothing is folded, and there is exactly one place. Walk in fives: 5, 10, 3, 8, **1**. That is the fifth step, so x = 5.

(b) Cancel the 2, and the modulus becomes 6/2 = 3: 2x ≡ 1 (mod 3), so x ≡ 2 (mod 3). On the dial of 6 these are two places, 2 and 5.

(c) 6x and 9 are both multiples of 3. So 6x can only stand at 0, 3 or 6, never at 4. There is no solution.

(d) Cancel the 3, and the modulus becomes 3: 2x ≡ 1 (mod 3), so x ≡ 2 (mod 3). On the dial of 9 these are 2, 5 and 8.

**Check.** (a) 25 = 24 + 1 ✓. (b) 8 and 20 are both at 2 ✓. (d) 12, 30 and 48 are all at 3 ✓.

**Answer:** (a) 5. (b) 2 and 5. (c) None. (d) 2, 5 and 8.

</details>

### In the wild

**6.** Ursa works in the control room of a waterworks: four days of work, two days free, over and over, also at the weekend. Day 0 is a Monday, and it is Ursa's first working day.

- (a) At which places of the dial of 6 are the free days? At which places of the dial of 7 are Saturday and Sunday?
- (b) Which is the first weekend that is free from Saturday morning to Sunday night? After how many weeks does this come back?
- (c) How many of the six weekends have at least one free day?
- (d) Ursa's sister marries on the weekend of the third week. By how many days would Ursa's rota have to begin later, so that both days are free?
- (e) The works council suggests five days of work and two days free. "The same rota for everybody, only with shifted beginnings, and everything stays fair." What is wrong with it? What would be better?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two dials that turn at the same time, one of 6 and one of 7. You look for a day that stands at given places on both.

(a) Free: 4 and 5. Saturday is at 5 and Sunday at 6 on the dial of 7.

(b) The Saturday must be at 5 on the dial of 7 and at 4 on the dial of 6. The Saturdays are the days 5, 12, 19, 26, 33, 40. On the dial of 6 they are at 5, 0, 1, 2, 3, **4**. So it is day 40, in the sixth week. It comes back when both dials are at the same places again, after 42 days, the least common multiple of 6 and 7.

{% include figure.html name="md-rota" caption="The tinted days are free. The next week they lie one day further to the left." %}

(c) In week 1 the Saturday, in week 5 the Sunday, in week 6 both. That is three.

(d) The Saturday of the third week is day 19, at place 1. If the rota begins s days later, this day is at 1 − s, and that should be 4. So s ≡ −3 ≡ 3.

(e) Five and two makes a dial of 7, just like the week. Then the free days stand still. Who begins on a Monday has each weekend free, and who begins on a Thursday never has one. *Fairness comes from the fact that the two dials run through each other,* and for this their sizes should have no common divisor. Eight days, for example six of work and two free, would do it, with a free weekend every eight weeks.

**Check.** (d) Begin on day 3. Then the days 3 to 6 are work and 7 and 8 free, then 13 and 14, then 19 and 20 ✓. Those are Saturday and Sunday of week 3 ✓.

**Answer:** (a) 4 and 5; 5 and 6. (b) The days 40 and 41, in the sixth week, and then every six weeks. (c) Three. (d) By three days (or 9, or 15). (e) On a dial of 7 the free days never move. Take a length that is relatively prime to 7.

</details>

**7.** Teo teaches the guitar and explains harmony with a dial of 12. The octave has twelve notes, a semitone apart, and after twelve steps the same name comes back: C is 0, C♯ 1, D 2, D♯ 3, E 4, F 5, F♯ 6, G 7, G♯ 8, A 9, A♯ 10, B 11.

- (a) A fifth is seven semitones. Begin at C and go up in fifths. Which notes do you come to, and when are you back?
- (b) Which step sizes from 1 to 11 visit all twelve notes? How many notes does a chain of steps of 3, of 4 and of 8 visit?
- (c) Teo's table for (a) says: the note number k of the chain is 7k. What do you get if you apply "times 7" a second time to this chain, and why?
- (d) A song uses the chords C, F and G. With a clamp on the third fret everything sounds three semitones higher. Which chords does one hear? Which chord does Teo have to grip so that one hears a D?
- (e) A major chord on C is 0, 4, 7. Turn the dial over: each x becomes −x. Which chord is that?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Octaves are full turns. Everything about names of notes happens on a dial of 12.

(a) 0, 7, 2, 9, 4, 11, 6, 1, 8, 3, 10, 5 and then 0: C, G, D, A, E, B, F♯, C♯, G♯, D♯, A♯, F and again C. All twelve notes, back after twelve steps.

{% include figure.html name="md-twelve" caption="Steps of seven. Seven and twelve have no common divisor, so no note is left out." %}

(b) A chain of steps of a comes back after 12/gcd(a, 12) steps. All twelve are visited if the greatest common divisor is 1: steps of 1, 5, 7 and 11. A step of 3 visits 4 notes, a step of 4 visits 3, a step of 8 also visits 3.

(c) 7 · 7k = 49k, and 49 is at 1. So you get k: the twelve notes in their usual order. *Times 7 undoes times 7.*

(d) Add 3: C becomes D♯, F becomes G♯, G becomes A♯. (On paper musicians mostly write E♭, A♭ and B♭ here.) For a D, the grip x must fulfil x + 3 ≡ 2, so x ≡ −1 ≡ 11. That is a B.

(e) 0, −4, −7 are 0, 8, 5. In order: 5, 8, 0, that is F, G♯, C. From F, the notes are 0, 3 and 7 semitones up. That is a minor chord, F minor. *Major and minor are mirror images of each other.*

**Check.** (b) Seven steps of 7: 49 semitones, at 1, and the chain in (a) has C♯ after seven steps ✓.

**Answer:** (a) The circle of fifths, all twelve notes, back after 12. (b) 1, 5, 7, 11; 4, 3 and 3 notes. (c) The usual order, because 49 ≡ 1. (d) D♯, G♯, A♯; one grips B. (e) F minor.

</details>

**8.** Shay plans a table tennis evening. Seven players come, there are three tables, and everybody shall play against everybody once. Shay numbers the players 0 to 6 and writes one single rule on a sheet: *in round r, i plays against j if i + j is at the place r of the dial of 7.* The rounds are 0 to 6.

- (a) Who plays whom in round 4, and who rests?
- (b) Why does it never happen that somebody has two opponents in the same round?
- (c) Why does each pair meet exactly once?
- (d) Show that in each round exactly one player rests. Give a formula for it.
- (e) At the last moment an eighth player arrives. What do you change?
- (f) Somebody suggests using a dial of 8 for eight players instead. Look at the rounds 4 and 5. What happens?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The opponent of i is r − i. Everything asks how often an equation on a dial has a solution.

(a) j = 4 − i: 0 plays 4, 1 plays 3, and 5 plays 6, because 11 is at 4. Player 2 would have to play against 4 − 2 = 2, so against themself. They rest.

{% include figure.html name="md-pairs" caption="Round 4. The lines are parallel. In the next round the whole pattern has turned." %}

(b) The opponent is r − i, one certain place. There is no second one.

(c) The pair i, j meets in round i + j, taken on the dial. That is exactly one of the seven rounds.

(d) Player i rests if i ≡ r − i, so 2i ≡ r. The numbers 2 and 7 are relatively prime, so times 2 folds nothing, and exactly one i fits. To find it, multiply by 4: 8i ≡ 4r, and 8 is at 1. So i ≡ 4r.

(e) The eighth player gets no number. They play against the one who would rest. That makes four tables and still seven rounds.

(f) On the dial of 8, times 2 folds. In round 4, 2i ≡ 4 is true for i = 2 and for i = 6. Two players rest, and only three tables are used. In round 5, 2i ≡ 5 has no solution, and all eight play. The evening gets eight rounds, and in every second one two players are bored.

**Check.** (d) For r = 4: 4 · 4 = 16, at 2 ✓, as in (a). Count the games in (e): 7 rounds with 4 games are 28, and 8 · 7/2 = 28 ✓.

**Answer:** (a) 0–4, 1–3, 5–6, and 2 rests. (b) The opponent is r − i. (c) They meet in round i + j. (d) Player 4r, on the dial of 7. (e) The new one plays against the one who rests. (f) In round 4 two rest, in round 5 nobody, and it takes eight rounds.

</details>

**9.** Quill keeps the cash book of a small theatre. In the evening the drawer holds 348.85, but the entries in the book add up to 294.85. The entries of the day are:

> 45.20, 28.75, 61.90, 93.60, 12.35, 7.80, 40.00, 5.25

Quill's old boss used to say: "If the difference is divisible by nine, look for swapped digits."

- (a) Why? What does a swap of two neighbouring digits change?
- (b) Which entry is suspicious, and what should it be?
- (c) Which other common slip makes a difference that is divisible by 9? Is there an entry here that it would explain?
- (d) On another day the difference is 27.10. What does the rule say, and what else could one look for?
- (e) Quill also checks products with the rule of nine. In an old book stands 4,837 · 628 = 3,037,363, and somebody else has written 3,073,636. Test both.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** On the dial of 9 the order of the digits does not count. So a wrong order leaves no trace there, and the difference is at 0.

(a) If ab is written as ba, the value changes by 9(a − b) times a power of ten, as in Step 5. In cents that is always divisible by 9.

(b) The book is short by 54.00, that is 5,400 cents = 9 · 6 · 100. So the two digits differ by 6, and they stand at the tens and the ones of the euros. In the book the amount is too small, so the smaller digit stands in front. Go through the list: 45 no, **28 yes**, 61 no, 93 has the right gap, but there the larger digit is in front, 12 no, 40 no, and 7.80 and 5.25 have no tens. The entry 28.75 should be 82.75.

(c) A slipped decimal point. If 60.00 is entered as 6.00, one has x instead of 10x, and 9x is missing. 54.00 = 9 · 6.00. No entry is 6.00, so this does not explain it.

(d) 2,710 has the sum of digits 10, so it is at 1, not at 0. It is neither a swap nor a slipped point. Then look for an amount of exactly 27.10 that was forgotten or entered twice. Or for one of 13.55 that has the wrong sign, because that counts twice.

(e) 4,837 has the sum 22, at 4. 628 has the sum 16, at 7. The product must be at 28, so at 1. The digits of 3,037,363 add up to 25, at 7: wrong. The digits of 3,073,636 add up to 28, at 1: passed. Still it is wrong as well. The right result is 3,037,636, and the second writer has swapped two digits. *The rule of nine is blind for one of the most common slips, the swap.* (One single wrong digit is more common still. That it sees, unless somebody writes 0 for 9 or 9 for 0.)

**Check.** (b) 82.75 − 28.75 = 54.00 ✓, and 294.85 + 54.00 = 348.85 ✓.

**Answer:** (a) It changes by a multiple of 9. (b) 28.75 should be 82.75. (c) A slipped decimal point; no entry fits. (d) No swap. Look for 27.10 or for 13.55 with a wrong sign. (e) The first is shown to be wrong, the second passes and is wrong all the same.

</details>

**10.** On a long train ride Imke plays a counting game with a friend. They begin at 0. In turn, each adds a whole number from 1 to 10 and says the new total. Whoever says 100 wins. Imke wins every time.

- (a) If you have just said 89, why can the other one not win any more? Which other totals are as good?
- (b) How does Imke play, and who wins if both know the trick?
- (c) Now one may add only 1 to 7. To which totals do you go?
- (d) Back to 1 to 10, but whoever has to say 100 *loses*, and nobody may go beyond 100. Who wins now?
- (e) Now one may add 1, 3 or 4, nothing else, and whoever says 100 wins. Work backwards from 100 and find the totals at which you want to leave the other one. What do you see?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Whatever the other one adds, you can complete it to a fixed sum. So only the place on a dial of this size matters.

(a) From 89 the other one gets to 90 at least and 99 at most. From there you get to 100. As good are all totals from which 89 can be reached in the same way: 78, 67, 56 and so on, always 11 less. They are the places of 100 on the dial of 11, and 100 is at 1.

(b) Imke completes each number of the friend to 11 and says 1, 12, 23, 34, 45, 56, 67, 78, 89, 100. The first player can say 1 right at the beginning. So whoever begins wins, if they know the trick. If the friend begins and does not know it, Imke waits for the first total that is not on this list and goes to the next number on it. From then on nothing can go wrong.

(c) Now you complete to 8, and 100 is at 4 on the dial of 8. The totals are 4, 12, 20, up to 92 and 100. Again the first player wins.

(d) Now you want to say 99. On the dial of 11, 99 is at 0. The total 0 stands there at the beginning, and it is the *first* player who has to leave it. So the second player wins, by completing to 11 each time.

(e) Let d be what is still missing. At d = 0 the player who has to move has lost. From d = 1, 3 and 4 one gets to 0 and wins. From 2 one gets only to 1, so 2 is bad for the one who has to move. Go on: 5 (take 3, leaves 2) and 6 (take 4, leaves 2) are good. From 7 one gets to 6, 4 and 3, all good for the other one, so 7 is bad. From 8 one gets to 7: good. From 9 to 8, 6 and 5: bad. The bad ones are 0, 2, 7, 9, 14, 16 and so on, *the places 0 and 2 on the dial of 7.* You leave the other one there.

**Check.** (e) At the beginning 100 is missing, and 100 = 14 · 7 + 2. So here the first player loses against somebody who knows it. Why 7? From a gap at 0 or 2 the three moves lead to 6, 4, 3 or to 1, 6, 5, never to 0 or 2. And from every other place one of them leads there: 1 → 0, 3 → 2, 4 → 0, 5 → 2, 6 → 2 ✓.

**Answer:** (a) One needs from 1 to 10 after any answer; 78, 67, and so on. (b) Says 1, then completes to 11; whoever begins wins. (c) 4, 12, 20, …, 92. (d) The second player. (e) The missing amount should be at 0 or 2 on the dial of 7.

</details>

### Stretch

**11.** The Fibonacci numbers 0, 1, 1, 2, 3, 5, 8, 13, … come from the rule "add the last two". Look only at their last digits: 0, 1, 1, 2, 3, 5, 8, 3, 1, 4, …

- (a) Why must the last digits repeat at some time, and after how many steps at the latest does a pair of neighbours come back?
- (b) Why is the first pair that comes back the pair 0, 1 from the very beginning, so that there is no tail?
- (c) The ring has 60 places. What is the last digit of the Fibonacci number with the index 2,026? (The number with index 0 is 0, that with index 1 is 1. You may use that the one with index 46 is 1,836,311,903.)
- (d) How long is the ring on the dial of 2? What does that say about even Fibonacci numbers?
- (e) Change the rule: new = last + 2 · the one before. Look at the last digits. Is there a tail?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) What comes next depends only on the last *pair* of digits. There are 10 · 10 = 100 pairs. Among the first 101 pairs two must be equal, and from there on everything repeats.

(b) The rule can be run backwards: the one before is the new one minus the last one. So a pair also fixes what came before it. If the pairs at the places i and j are equal, i < j, then the pairs one step before are equal too, and so on, down to the pair at place 0. It comes back at place j − i.

(c) 2,026 = 33 · 60 + 46. So it has the same last digit as the number with index 46: 3.

(d) 0, 1, 1, 0, 1, 1: a ring of three. Every third Fibonacci number is even, those with an index that is divisible by 3, and no others.

(e) 0, 1, 1, 3, 5, 11, 21, 43, 85, 171: the last digits are 0, 1, 1, 3, 5, 1, 1, 3, 5, 1, 1, … The ring is 1, 1, 3, 5, and the 0 at the beginning never comes back. It is a tail. Going backwards one would have to divide by 2, and on the dial of 10 times 2 is a fold.

**Check.** (d) with the list: 0, 2, 8, 34 are the numbers with index 0, 3, 6, 9 ✓.

**Answer:** (a) After at most 100 steps. (b) The rule can be reversed. (c) 3. (d) Three; exactly every third one is even. (e) Yes, the 0.

</details>

**12.** A dial can prove that something is impossible.

- (a) At which places of the dial of 4 can a square number stand? A sum of two squares?
- (b) Is 2,027 a sum of two squares? Is 2,026? Is 2,025?
- (c) Show with the dial of 8 that some numbers are not even a sum of *three* squares. Which is the next year after 2,026 of this kind?
- (d) None of the numbers 11, 111, 1,111, 11,111 and so on is a square. Why?
- (e) 21 is at 1 on the dial of 4. Is 21 a sum of two squares? What do you learn from this about (a)?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) There are infinitely many numbers but only four places. 0² = 0, 1² = 1, 2² = 4 is at 0, 3² = 9 is at 1. So a square is at 0 or 1, and a sum of two squares is at 0, 1 or 2. *Never at 3.*

(b) 2,027 is at 3 (27 is at 3, and hundreds do not count). So it is impossible, and nobody has to search. 2,026 is at 2, so the dial does not forbid it, and indeed 2,026 = 45² + 1². 2,025 = 45² + 0² = 27² + 36².

(c) The squares on the dial of 8: 0, 1, 4, 1, 0, 1, 4, 1. So they stand at 0, 1 or 4. Take three of them. Without a 4 the sum is at most 3. With one 4 it is at most 6. With two it is 8 or 9, at 0 or 1, and with three it is 12, at 4. So 7 is never reached, and no number at 7 is a sum of three squares. 2,024 is at 0, so 2,031 is at 7.

(d) Their last two digits are 11, so they are at 3 on the dial of 4. No square stands there.

(e) Try the squares up to 21: 21 − 0, 21 − 1, 21 − 4, 21 − 9 and 21 − 16 are 21, 20, 17, 12 and 5, and none is a square. So 21 is not a sum of two squares, although the dial allows it. *A dial can forbid, but it cannot promise.* It is a check digit once more: failing is a proof, passing is none.

**Check.** (b) 45² = 2,025, 27² = 729 and 36² = 1,296, together 2,025 ✓. (c) The smallest one is 7 itself: with 4, 1 and 0 one gets 4 + 1 + 1 = 6 and 4 + 4 + 0 = 8, never 7 ✓.

**Answer:** (a) At 0 or 1; at 0, 1 or 2. (b) No, yes, yes. (c) All numbers at 7 on the dial of 8; 2,031. (d) They are at 3 on the dial of 4. (e) No. The condition is necessary, not sufficient.

</details>

**13.** Can the barcode be repaired? You want to give every place its own weight, $$w_1$$, $$w_2$$, $$w_3$$ and so on, whole numbers, and the total must be at 0 on the dial of 10. It should notice each single wrong digit *and* each swap of two neighbours.

- (a) Which weights notice each single wrong digit?
- (b) Let two neighbouring places have the weights v and w. By how much does the total change if the digits a and b there are swapped? Show that some swap is always missed.
- (c) Until 2006, books had a number with ten places and the modulus 11, with the weights 10, 9, 8, down to 1. Show that it notices each wrong digit and each swap, at any distance.
- (d) What is the price for the 11?
- (e) In 1969 the Dutch mathematician Jacobus Verhoeff found a method with one check digit from 0 to 9 that notices every wrong digit and every swap of neighbours. Does that contradict (b)?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A digit that is wrong by d, from 1 to 9, changes the total by wd (up to the sign). It is missed if 10 divides wd. If w and 10 are relatively prime, 10 would have to divide d, which is impossible. If they have a common divisor g > 1, then d = 10/g is missed. So exactly the weights at 1, 3, 7 and 9 work.

(b) Before: va + wb. After: vb + wa. The change is (v − w)(b − a). By (a) both weights are odd, so v − w is even. Now take two digits that differ by 5. The change is an even number times 5, so a multiple of 10. Swapping 0 and 5 is missed, *whatever weights you choose*.

(c) A wrong digit changes the total by wd with w from 1 to 10 and d from 1 to 10. 11 is prime and divides neither. A swap changes it by (v − w)(b − a). The two weights are different and the two digits as well, and both differences are at most 10. Again 11 divides neither factor.

(d) The remainder can be 10, and then the check digit has to be a 10. There is no such digit. One wrote an X for it, and each keyboard, each form and each machine had to know this X.

(e) No. In (b) it was shown that *weights on the dial of 10* cannot do it. Verhoeff's method does not multiply by weights and add. It combines the digits with a different table, in which a with b and b with a do not always give the same. The proof in (b) says nothing about such a table.

**Check.** (b) with the weights 1 and 3 and the digits 0 and 5: before 0 + 15, after 5 + 0. Both are at 5 ✓.

**Answer:** (a) Those at 1, 3, 7 and 9. (b) By (v − w)(b − a); a swap of two digits that differ by 5 is always missed. (c) 11 is prime and divides neither factor. (d) The value 10 needs a sign of its own, the X. (e) No, it leaves the assumption of (b).

**What it teaches.** "It is impossible" is always short for "it is impossible *with these means*". Read which means were allowed.

</details>

## In a paper

Stephen K. Park and Keith W. Miller, *Random Number Generators: Good Ones Are Hard to Find*, Communications of the ACM 31, 1988, pages 1192 to 1201.

**The task.** Who wants to simulate a queue, a storm or a card game needs random numbers. A computer has none. It can only calculate, and for that people had written small formulas that looked wild. Park and Miller went through more than 50 textbooks and looked at what they recommend. Their judgement: "Most of these generators are unsatisfactory."

**The idea.** The formula they defend is from D. H. Lehmer, and it is one line from this lesson. Choose a prime number m and a factor a, begin anywhere, and go on by

$$z_{n+1} = a\,z_n \bmod m$$

It is a walk on a dial, multiplied by a in each step. Divide by m, and you have numbers between 0 and 1. Nothing about it is random. The authors say so themselves, and they add a sentence that one should hang over the desk: "strange and unpredictable is not necessarily random."

**Count along.** Their example is the dial of 13. With the factor 6 one gets

> 1, 6, 10, 8, 9, 2, 12, 7, 3, 5, 4, 11, and again 1

Count it: 6 · 6 = 36, at 10. 6 · 10 = 60, at 8. All twelve places except 0 come once, a *full period*. With the factor 7 it is

> 1, 7, 10, 5, 9, 11, 12, 6, 3, 8, 4, 2, and again 1

This is a full period too. But the authors point to the second half: "Because of the patterns evident in the second half of this sequence, however, most people would consider (3) to be less random than (1)." So they prefer the factor 6. With the factor 5, finally, the ring has only four places: 1, 5, 12, 8. Such a factor is useless.

For the real generator they take $$m = 2^{31} - 1$$, a prime number, and a = 16,807.

**Work it.** Five short questions about the paper. All you need is this lesson.

- (a) In the row for the factor 7 stand 12, 6, 3 and then 8, 4, 2, 1. Why? What does "times 7" do on the dial of 13?
- (b) At which place does −7 stand on this dial? Use it to compare the two rows, number by number. What do you find, and what does it mean for "more random"?
- (c) The product a · z can be too large for the computer. The paper divides m by a, $$m = aq + r$$, and calculates a · (z mod q) − r · (z div q), where "z div q" is the whole part of z/q. Show that this stands at the same place as a · z.
- (d) The notorious generator RANDU has $$m = 2^{31}$$ and $$a = 2^{16} + 3$$. Work out a² on its dial. Which relation follows for three numbers in a row?
- (e) A popular textbook used $$(25173\,z + 13849) \bmod 2^{16}$$. How do the last binary digits of these numbers behave? Look at them on the dials of 2 and 4.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 7 · 2 = 14, at 1. So times 7 undoes times 2, and that means: *times 7 halves.* Each even number becomes its half, 12 → 6 → 3 and 8 → 4 → 2 → 1. An odd number is first made even by one full turn: 3 is also 16, half of it is 8.

(b) −7 is at 6. So times 6 is the same as times 7 with the sign turned. After two steps the signs cancel, after one they do not. Therefore every second number is equal, and the others add up to 13:

| factor 7 | 1 | 7 | 10 | 5 | 9 | 11 | 12 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| factor 6 | 1 | 6 | 10 | 8 | 9 | 2 | 12 |

The row that is "more random" is the other row, with every second number mirrored. It has just as much of a pattern. The eye does not see it.

(c) m is at 0, so aq + r ≡ 0, and *aq ≡ −r*. Now write z = q · h + l, with h = z div q and l = z mod q. Then

$$\begin{aligned} a z &= aq\cdot h + a l \\[4pt] &\equiv a l - r h \pmod m \end{aligned}$$

If the result is negative, add m once. For a = 16,807 one has q = 127,773 and r = 2,836. As r is smaller than q, both parts stay below m, and nothing gets too large.

(d) $$a^2 = 2^{32} + 6\cdot 2^{16} + 9$$. On the dial of $$2^{31}$$ the first part is 0. And $$6\cdot 2^{16} + 9 = 6(2^{16} + 3) - 9$$. So a² ≡ 6a − 9. Multiply by $$z_n$$:

$$z_{n+2} \equiv 6z_{n+1} - 9z_n \pmod{2^{31}}$$

*Whoever knows two of them knows the third.* Divide by m. Then 9 · first − 6 · second + third is a whole number for each three in a row. It lies between −6 and 10, so it is one of the fifteen numbers from −5 to 9. If you draw the triples as points in a cube, all of them lie on 15 planes, and between the planes there is nothing.

{% include figure.html name="md-randu" caption="1,500 triples of RANDU, seen along the planes. The third number is drawn upwards." %}

(e) $$2^{16}$$ is a multiple of 2 and of 4, so one may look at the rule on these smaller dials directly. On the dial of 2 both numbers are 1, so the rule reads z + 1: even, odd, even, odd, for ever. On the dial of 4, 25,173 and 13,849 are both at 1 as well: the last two binary digits just count 0, 1, 2, 3. Who tosses a coin with "even or odd" gets heads and tails strictly in turn.

**Check.** (c) with small numbers: m = 13, a = 6, so q = 2 and r = 1. For z = 11: h = 5, l = 1, and 6 · 1 − 1 · 5 = 1. In the row, 11 is followed by 1 ✓. (d) The numbers after 1 are 65,539 and 393,225, and 6 · 65,539 − 9 = 393,225 ✓.

**Answer:** (a) It halves. (b) At 6. The two rows are the same up to a mirror in every second place. (c) Because aq ≡ −r. (d) $$z_{n+2} \equiv 6z_{n+1} - 9z_n$$. (e) The last digit alternates, the last two count 0, 1, 2, 3.

</details>

**What came out.** The factor 16,807 was in several program libraries already, and it stayed there. At the end the authors say that they themselves would perhaps change to 48,271 or 69,621 soon. The language C++ today offers 16,807 and 48,271 side by side, under names that are short for "minimal standard", and it prescribes the test value of the paper for the first. For large simulations both are outdated. The ring has about two thousand million places, and a computer of today has gone round it in a few seconds. And for secrets they were never made: whoever sees one number can calculate all that follow.

**Read closely.** Three things.

*First, the twin.* The question which of the factors 6 and 7 is better is decided by taste in the paper. Your part (b) shows that there is nothing to decide. The next figure shows the same with the kind of test that the paper trusts most: draw each number against the next one, and see on how few lines the points lie.

{% include figure.html name="md-lattice" caption="All pairs of neighbours for the factors 7 and 6. The right picture is the left one, turned upside down, and the lines lie equally far apart." %}

With 13 places this does not matter to anybody. But the lesson holds for large ones too: the rows of a and m − a always differ only by a mirror in every second place. One thing must be checked, the length of the ring. On the dial of 7 times 3 has a ring of six places, and its twin, times 4, closes after three: 1, 4, 2. That happens when (m − 1)/2 is odd, and it is so for $$m = 2^{31}-1$$. There the twin of 16,807 reaches only half of the places. *That you do not see a pattern does not mean that there is none.*

*Second, "without replacement".* The authors write that the numbers behave like a draw from an urn "albeit without replacement". It stands in brackets, and it is easy to read past. It means that no number comes twice before the ring is closed. True random numbers do repeat. Among 100,000 draws from $$2^{31}$$ numbers one expects about two pairs that are equal ($$n^2/2m = 2.3$$). The generator has none, ever. Whoever counts how often two of these numbers are exactly equal gets a wrong answer. (If only 365 birthdays are made of them, birthdays do repeat, as they should.)

*Third, everything can be recalculated.* The paper gives a number for testing: starting from 1, the value after 10,000 steps must be 1,043,618,065. It is a test "for correctness, not randomness", and the program below passes it. The authors also tell of a textbook in which only a "+ 1" had been forgotten. They tried 150 starts, and each ran into one of three rings, with 21,729, 11,330 or 9,181 places. Recalculated almost forty years later, this is right to the last digit. Their comment: "there is no such thing as getting the software almost right."

**Four things for a reader.**

- If a paper prints a row of small numbers, calculate the first three. Then look for a relation between two rows that stand below each other.
- Look for negative names. A factor that is large on the dial is often a small negative number, and suddenly one sees what it does.
- Take a smaller dial that divides the large one. What is regular there is regular in the large one as well.
- Prefer papers that give a test value. And give one yourself.

## In code

Optional. Nothing later depends on it.

The program divides the long number in pairs, raises to a power by repeated squaring and counts the products, follows any rule until it closes, and takes the step of Park and Miller without ever making a large number.

```python
def remainder_by_pairs(digits):
    """Divide a long number by 97 and keep only one small number."""
    if len(digits) % 2:
        digits = "0" + digits
    here = 0
    for k in range(0, len(digits), 2):
        here = (3 * here + int(digits[k:k + 2])) % 97
    return here


def check_iban(text):
    """True if the number can exist. It says nothing about the owner."""
    text = text.replace(" ", "")
    moved = text[4:] + text[:4]
    return remainder_by_pairs("".join(str(int(c, 36)) for c in moved)) == 1


def power(a, e, n):
    """a to the power e on the dial of n, and the number of products."""
    result, square, count = None, a % n, 0
    while True:
        if e % 2:
            if result is None:
                result = square
            else:
                result, count = result * square % n, count + 1
        e //= 2
        if e == 0:
            return result, count
        square, count = square * square % n, count + 1


def walk(step, start):
    """Follow a rule until a place comes back. Returns tail, ring."""
    seen, path, z = {}, [], start
    while z not in seen:
        seen[z] = len(path)
        path.append(z)
        z = step(z)
    return path[:seen[z]], path[seen[z]:]


def standard(z, a=16807, m=2**31 - 1):
    """Park and Miller's step. Nothing larger than m is ever made."""
    q, r = m // a, m % a
    test = a * (z % q) - r * (z // q)
    return test if test > 0 else test + m


if __name__ == "__main__":
    print("the photo:", check_iban("DE89 3704 0044 0532 0130 00"))
    print("typed    :", check_iban("DE89 3704 0044 0582 0130 00"))
    print("3^100 on the dial of 7:", power(3, 100, 7))
    e = 10**299 + 7
    place, count = power(3, e, 10**9 + 7)
    print(f"an exponent with 300 digits: {count} products, place {place}")
    print("the same as Python's own:", place == pow(3, e, 10**9 + 7))
    for a in (6, 7, 5):
        print(f"times {a}, dial of 13:", *walk(lambda z: a * z % 13, 1)[1])
    print("times 10, dial of 24:", *walk(lambda z: 10 * z % 24, 1))
    z = 1
    for _ in range(10_000):
        z = standard(z)
    print("the test value of the paper:", z)
```

It prints:

```text
the photo: True
typed    : False
3^100 on the dial of 7: (4, 8)
an exponent with 300 digits: 1340 products, place 118849042
the same as Python's own: True
times 6, dial of 13: 1 6 10 8 9 2 12 7 3 5 4 11
times 7, dial of 13: 1 7 10 5 9 11 12 6 3 8 4 2
times 5, dial of 13: 1 5 12 8
times 10, dial of 24: [1, 10, 4] [16]
the test value of the paper: 1043618065
```

For the exponent with 300 digits it needs 1,340 products. One after the other, at a thousand million a second, would take longer than the age of the universe many times over.

**Your turn.** Build the broken generator from the paper. A computer with 32 bits keeps the place of a product on the dial of $$2^{32}$$ and takes the upper half of this dial for negative numbers. The two printed lines multiply by 16,807 in this way, and *if the result is negative* they add 2,147,483,647, which is one too little. Start from 60 different seeds and count the lengths of the rings. Then check the planes of RANDU with 100,000 triples.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.


def broken(z):
    """The two printed lines, on a computer with 32 bits and a sign."""
    z = 16807 * z % 2**32
    if z >= 2**31:
        z -= 2**32  # what the computer takes for a negative number
    return z + 2147483647 if z < 0 else z


def randu(z):
    return 65539 * z % 2**31


if __name__ == "__main__":
    found = {}
    for seed in range(1, 61):
        size = len(walk(broken, seed)[1])
        found[size] = found.get(size, 0) + 1
    for size in sorted(found):
        print(f"ring of {size:6,}: {found[size]:2} of 60 seeds")

    stripes, a = {}, 1
    for _ in range(100_000):
        b = randu(a)
        c = randu(b)
        k, rest = divmod(9 * a - 6 * b + c, 2**31)
        assert rest == 0
        stripes[k] = stripes.get(k, 0) + 1
        a = b
    print("RANDU, triples lie on", len(stripes), "planes:", *sorted(stripes))
```

It prints, below the lines from above:

```text
ring of  9,181: 14 of 60 seeds
ring of 11,330:  3 of 60 seeds
ring of 21,729: 43 of 60 seeds
RANDU, triples lie on 15 planes: -5 -4 -3 -2 -1 0 1 2 3 4 5 6 7 8 9
```

Three rings, and exactly the three lengths of the paper. This is a tail in reality: the forgotten 1 has made the rule fold, so that different starts run together. (If one of the lines is missing in your list, you have taken too few seeds. And no list of seeds proves that there is no fourth ring.) And the 100,000 triples lie on fifteen planes.

</details>
