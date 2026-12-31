---
title: "Public-Key Cryptography by Hand"
description: "Two people who have never met agree on a secret number over a radio, while the whole coast listens. You learn how that is possible, and you do it by hand. The idea is a road that is easy to walk in one direction and hopeless in the other. On it you build a lock that anyone can close and only one can open, and a signature that anyone can test and only one can write. Then you read secret letters for a newspaper, deal cards by telephone, open a ballot box that nobody has broken into, and find the keys that thousands of machines gave away because their random numbers were bad."
level: Advanced
time: 5 h
math: true
prereqs:
  - /math/discrete-mathematics/inverses-fermat-and-euler/
next:
  - /math/discrete-mathematics/divide-and-conquer-recurrences/
---

## The problem

Aiko keeps the lighthouse on a small island. Tonight a helicopter takes Aiko to the mainland for an operation. Bram is already on the way, in a sailing boat, to take over the light. The two have never met.

Aiko can hang the key of the tower in a box with a number lock. The lock can be set to any number. But how does Bram learn the number? There is only the ship's radio, and everybody on the coast has one. Last year somebody stole the brass lamp.

They have agreed on no password and no code book. Whatever Aiko says, the whole coast hears it. Bram's answer comes over the radio, too.

"We take the dial of 101," says Aiko, "and the number 2. I say 75."

"I say 71," answers Bram.

{% include figure.html name="pk-radio" caption="Everything that the two say to each other is heard by everybody." %}

Then both of them calculate for two minutes. Aiko sets the lock to a number and climbs into the helicopter. Two hours later Bram stands in front of the box, sets the same number, and the box opens.

Nobody has said this number. It was not agreed on before. And the people on the coast, who have heard every word, do not know it.

- How can two people come to the same number without saying it?
- Why can a listener who has heard everything not do the same calculation?
- *And how certain is that? What must the two not do?*

## Building the idea

### Step 1: A road with one easy direction

Aiko has thought of a number, 17, and told nobody. Then Aiko has calculated $$2^{17}$$ on the dial of 101. With repeated squaring from [lesson 19.2](/math/discrete-mathematics/modular-arithmetic/) that takes five short steps:

- 2² = 4 and 4² = 16
- 16² = 256 is at 54
- 54² = 2,916 = 28 · 101 + 88, so at 88
- 88 is $$2^{16}$$. Once more times 2 is 176, at 75.

So Aiko says 75. Now stand on the coast. You know the dial, the 2 and the 75. *Which exponent did Aiko use?*

On the ordinary line of numbers that would be easy. If somebody says "a power of 2 is 131,072", you try. $$2^{10}$$ is too small, $$2^{20}$$ is too large, so it is between them, and you close in on 17. This is what a logarithm does ([lesson 4.3](/math/exponentials-and-logarithms/logarithms/)). It works because larger exponents give larger numbers.

On a dial they do not. Look at all the powers.

{% include figure.html name="pk-powers" caption="The powers of 2 on the dial of 101. The 75 is there exactly once. But nothing near it tells you where." %}

After 64 there is no order that you could see. The neighbours of 75 do not have neighbouring exponents: 74 is $$2^{57}$$, and 76 is $$2^{98}$$. "Too large" and "too small" have lost their meaning. What remains is to walk: 2, 4, 8, 16, and so on, until 75 comes up.

With 101 places a patient listener does it in a quarter of an hour. But look at how the two efforts grow. Forward, each squaring doubles the exponent. A number with 600 digits as the exponent needs about 2,000 squarings, and a telephone does them in the blink of an eye. Backward, by walking, it takes up to as many steps as the dial has places, and a number with 600 digits is more than there are atoms in the universe, by far.

> Raising to a power on a dial is fast. Finding the exponent again is slow. The longer the numbers, the wider the gap.

The exponent that leads from 2 to 75 is called the **discrete logarithm** of 75. "Discrete" means: in single steps, without anything in between.

### Step 2: Two roads to one place

Bram has done the same with a number of their own. It was 44, and $$2^{44}$$ stands at 71.

Now each of them takes *what the other one has said* and raises it to *their own* secret power. Aiko takes the 71 to the power 17:

- 71² = 5,041 = 49 · 101 + 92, so at 92, which is −9
- (−9)² = 81, and 81² = 6,561 = 64 · 101 + 97, so at −4
- (−4)² = 16. That is $$71^{16}$$.
- 16 · 71 = 1,136 = 11 · 101 + 25. So **25**.

Bram takes the 75 to the power 44, with 44 = 32 + 8 + 4. The squares run 70, 52, 78, 24, 71, and

- 71 · 78 = 5,538 = 54 · 101 + 84, so at 84
- 84 · 52 = 4,368 = 43 · 101 + 25. So **25**.

The box opens at 25.

It is no accident. Aiko has $$(2^{44})^{17}$$ and Bram has $$(2^{17})^{44}$$. Both are $$2^{17 \cdot 44}$$. *The order of two powers does not matter.* That is all there is to it: a rule from the first lessons on powers, on a dial.

{% include figure.html name="pk-roads" caption="Two roads to the same place. The two places in the middle are said aloud. The powers on the arrows are not." %}

This is the **Diffie-Hellman key exchange**. Whitfield Diffie and Martin Hellman published it in 1976. Until then it had been taken for granted that two people who want to share a secret must first meet, or send a trusted messenger. In the paper lab of this stage you read what they wrote.

### Step 3: What the coast can try

A listener knows four numbers: 101, 2, 75 and 71. What can one make from them?

Multiply: 75 · 71 = 5,325 = 52 · 101 + 73. So 73. That is $$2^{17} \cdot 2^{44} = 2^{61}$$. Multiplying *adds* the exponents. But the secret has the *product* of the exponents, and no one knows how to make it from the two powers alone. The only way that anybody knows needs one of the two exponents, and to get it one has to go back along the slow road.

So, as far as anyone knows, the secret hangs on one thing: that the way back is long. With the dial of 101 it is not. A thief with a pencil finds the 17 before Bram has landed. Worse still, the lock has only 100 numbers, so the thief simply tries them all. In earnest one takes a dial with more than 600 digits, and the shared number is not set on a lock. It is used to encrypt what comes afterwards. Your own telephone does something like this each time it opens a page on the internet. (Mostly it walks on the points of a certain curve and not on a dial. The two roads to one place are the same.)

### Step 4: The road must be long enough

Bram's nephew has a proposal. "Take 10 in place of 2. Powers of 10 are so much easier." They would have been. 10² = 100, and that is −1. So 10³ is at −10, which is 91, and $$10^4$$ is at 1. The ring of 10 on the dial of 101 has the length 4.

Whatever exponents the two choose, they say 10, 100, 91 or 1. And the shared number is one of these four as well. The coast has four numbers to try.

> The public number must have a long ring. The dial has 101 places, but what counts is the length of the ring. (Problem 12 will show that this length must also have a large prime divisor.)

The ring of 2 has the length 100, the full round. You can be sure of this without walking it. The length is a divisor of 100 ([lesson 19.3](/math/discrete-mathematics/inverses-fermat-and-euler/)). If it were shorter, it would also divide 50 or 20, the numbers that you get by dividing 100 by one of its primes. But $$2^{50}$$ is at 100 and $$2^{20}$$ is at 95. Neither is at 1.

{% include viz.html type="function-plot" family="whisper" caption="Across is the exponent, upwards the place on the dial. The two numbers that are said aloud are marked, and so is the one that both calculate." %}

*Try it:* leave the dial at 101 and the public number at 2, and move the two secrets. A small change of the exponent throws the place across the field. Then set the public number to 10: the cloud becomes four lines. Then try 5 and read off the last number below. How many powers does a listener have to try now?

### Step 5: A lock that anyone can close

The exchange needs both people at the radio at the same time. Aiko has another wish. Ships should be able to send a message at night, when Aiko is asleep, and nobody else should be able to read it.

What is needed is a letterbox. Anyone can throw something in. Only the owner can take it out. So closing and opening must be *two different things*, and knowing how to close must not tell you how to open.

You know such a pair. At the end of [the last lesson](/math/discrete-mathematics/inverses-fermat-and-euler/) you undid a power: *an exponent is undone by its inverse on the dial of φ(n).*

Aiko takes two primes, 5 and 11, and multiplies them: n = 55. Then φ(55) = 4 · 10 = 40. The exponent for closing is 3. The exponent for opening is the inverse of 3 on the dial of 40, and that is 27, because 3 · 27 = 81 = 2 · 40 + 1.

Then Aiko says over the radio: "My lock is *power 3 on the dial of 55*. Whoever wants to write to me, use it." The 27 remains secret.

A ship wants to send the number 8. It calculates 8³ = 512 = 9 · 55 + 17 and says 17. In the morning Aiko takes 17 to the power 27:

- 17² = 289 is at 14, 14² = 196 is at 31, 31² = 961 is at 26, 26² = 676 is at 16
- 27 = 16 + 8 + 2 + 1, so 16 · 26 · 14 · 17
- 16 · 26 = 416 is at 31, 31 · 14 = 434 is at 49, 49 · 17 = 833 is at **8**

{% include figure.html name="pk-box" caption="Two exponents, one public and one secret. What the first one closes, only the second one opens." %}

This is **RSA**, named after Ron Rivest, Adi Shamir and Leonard Adleman, who published it in 1978. The pair (n, e) = (55, 3) is the **public key**. The exponent d = 27 is the **private key**. (In the British secret service the exchange and the lock had both been found a few years earlier. That became known only in 1997.)

$$\begin{aligned} c &\equiv m^e, \qquad m \equiv c^d \pmod n \\[4pt] d &\equiv e^{-1} \pmod{\varphi(n)} \end{aligned}$$

### Step 6: Where the secret sits

The coast knows 55 and 3. Why does it not simply calculate the 27?

It would be easy with φ(55). But for φ(55) one must know that 55 is 5 · 11. With 55 every child sees it. With 4,189 you need a few minutes. And if n has 600 digits and is made of two primes with 300 digits each, nobody on earth can find them, as far as anyone knows.

In [lesson 19.1](/math/discrete-mathematics/divisibility-and-euclid/) you met this gap. A common divisor of two numbers is found at once, but the factors of *one* number are not. Here it is put to work. Multiplying two primes with 300 digits is a matter of a millionth of a second. For the way back, the largest number of this kind that anyone has taken apart in public has 270 digits. That was in September 2026, with a whole hall of graphics processors. The keys that are in use today have 617 digits or more.

Could there be another way to φ(n), without the factors? No. Whoever knows n and φ(n) knows the factors a moment later. You will see why below. *The key is exactly as well hidden as p and q.* (Whether one could open a single message without the key, on some other road, is not known. Nobody has found such a road for well-packed messages, and nobody has proved that there is none.)

Now look at what must stay secret: p, q, φ(n) and d. If one of them gets out, all of them are out.

### Step 7: The same lock, turned round

What happens if Aiko uses the *secret* exponent first?

Aiko wants to announce: "The light will be off on the 13th." Ships should be able to check that it was really Aiko who said so. So Aiko takes the number 13 to the power 27. On the dial of 55 it is at 7. Aiko sends the message 13 together with the 7.

Every ship knows the public 3 and calculates 7³ = 343 = 6 · 55 + 13. *There is the 13 again.* On a dial of honest size, only somebody with the 27 could have found the 7. So this is a **digital signature**. Everybody can check it, and nobody else can write it.

It is better than ink. A signature of ink looks the same under every letter, so one can copy it to another one. This one belongs to the message. For the 14th it would be a different number.

### Step 8: What the mathematics does not promise

It is a beautiful machine, and you should know where it ends.

**Nobody has proved that the way back is long.** Many clever people have looked for a short one, for fifty years, and found none that is short enough. That is a good reason, but it is no proof. For one kind of machine there even is a short way. Peter Shor showed in 1994 that a quantum computer would find the length of a ring quickly. From that come the factors of n, as in Example 3 of the last lesson, and in a similar way the discrete logarithm. Both secrets of this lesson would fall. No such machine is large enough yet. New locks that rest on other problems have been standardised since 2024.

**The lock does not tell you whose it is.** Bram heard "I say 75" and *believed* that it was Aiko. Problem 7 shows what a stranger in the middle can do.

**A perfect lock does not help if there are only a few things that can be in the box.** Example 3 is about that.

**And the secret numbers must really be random.** The paper at the end is about tens of thousands of machines for which they were not.

## Where the formula comes from

**The exchange.** Let p be a prime number and g the public number. The first person says $$A \equiv g^a$$, the second one says $$B \equiv g^b$$. On a dial one may replace a number by its place before one raises it to a power ([lesson 19.2](/math/discrete-mathematics/modular-arithmetic/)), so

$$B^a \equiv (g^b)^a = g^{ab} = (g^a)^b \equiv A^b \pmod p$$

**The lock opens for every message.** Let n = pq with two different primes, and let ed ≡ 1 on the dial of φ(n) = (p − 1)(q − 1). That means ed = 1 + k(p − 1)(q − 1) for some whole number k. The claim is that $$m^{ed} \equiv m$$ on the dial of n, for *every* m from 0 to n − 1.

If m has no common divisor with n, this is Euler's theorem. But what if m is a multiple of p? Then Euler says nothing. So look at the two small dials.

1. On the dial of p: if p divides m, then both m and $$m^{ed}$$ are at 0. They agree.
2. If p does not divide m, then $$m^{p-1} \equiv 1$$ by Fermat, and so $$m^{ed} = m \cdot (m^{p-1})^{k(q-1)} \equiv m$$. They agree again.
3. The same holds on the dial of q.
4. So $$m^{ed} - m$$ is a multiple of p and of q. These are different primes, so it is a multiple of pq = n.

There is no exception. (With n = p² it would go wrong: Problem 5.)

**Who knows φ(n), knows the factors.** Multiply out:

$$\varphi(n) = (p-1)(q-1) = n - (p + q) + 1$$

So p + q = n + 1 − φ(n). Now the sum and the product of the two primes are known, and two numbers with a known sum and a known product are the two roots of

$$x^2 - (p+q)\,x + n = 0$$

This is the quadratic from [lesson 1.8](/math/algebra-refresher/quadratics/). For n = 55 and φ = 40 the sum is 16, and x² − 16x + 55 = 0 has the roots 5 and 11.

**How long the two roads are.** Forward: an exponent with L binary digits takes L squarings and at most L multiplications. L is about $$\log_2$$ of the exponent ([lesson 4.3](/math/exponentials-and-logarithms/logarithms/)), and each decimal digit is worth $$\log_2 10 = 3.32$$ binary ones. So 617 digits make about 2,050 squarings.

Backward, the walk is not the best one can do. Problem 11 shows a way with about 2√p steps in place of p. That is a large gain, and it still does not help: if the number p gets twice as many digits, the square root gets as many digits as p had before. *Doubling the digits doubles the number of multiplications of the honest and squares the number of steps of this thief.* (A multiplication of longer numbers costs more, too, but only about four times as much. And there are thieves with better methods. Because of them one takes 617 digits, where 50 would do against this one.)

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Two people, one public number, two secret powers, and the order of powers does not matter: that is the exchange. For the lock ask: which exponent undoes the 3? Its inverse on the dial of φ(n). And who can find φ(n)? Only those who know the two primes. If you ever mix up the dials, say it aloud: *messages live on the dial of n, exponents on the dial of φ(n).*
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: A letter to the newspaper

Odile is an editor of a newspaper in a port. Some of the best stories come from people who must not be seen with Odile. So on page 2 of each issue stands, in small print: *"Write to us in confidence: n = 4,189, e = 3."* A reader who wants to tell something turns each pair of letters into a number, with A = 01 up to Z = 26, takes it to the third power on the dial of 4,189 and sends the result on a postcard. The postman may read it.

This morning's card says: **657, 3211**.

**Asked.** What does the card say?

**Plan.** Odile knows what no reader of the paper knows: 4,189 = 59 · 71. From this comes φ(n), from φ(n) the exponent d for opening. Then two powers must be calculated. We do it on the small dials of 59 and 71 and put the results together. That is much less work than on the dial of 4,189.

**Work.** First the key.

- φ(n) = 58 · 70 = 4,060.
- d is the inverse of 3 on this dial. 4,060 is at 1 on the dial of 3, so 2 · 4,060 + 1 = 8,121 is a multiple of 3. d = 8,121 : 3 = **2,707**.

On the small dials the exponents may be reduced as well, by Fermat. On the dial of 59 they run on the dial of 58, and 2,707 = 46 · 58 + 39. On the dial of 71 they run on the dial of 70, and 2,707 = 38 · 70 + 47. So 39 and 47 do the work of 2,707.

Now the first number, 657.

*On the dial of 59* it stands at 8, since 657 = 11 · 59 + 8. And 8 is 2³. So we look for $$2^{3 \cdot 39} = 2^{117}$$. Once more reduce: 117 = 2 · 58 + 1. *What remains is 2.*

*On the dial of 71* it stands at 18. Square: 18² = 324 is at 40, 40² = 1,600 at 38, 38² = 1,444 at 24, 24² = 576 at 8, 8² = 64. With 47 = 32 + 8 + 4 + 2 + 1:

- 64 · 24 = 1,536, at 45
- 45 · 38 = 1,710, at 6
- 6 · 40 = 240, at 27
- 27 · 18 = 486, at **60**

*Put together.* We look for a number at 2 on the dial of 59 and at 60 on the dial of 71. The candidates are 60, 131, 202, 273, 344, 415, and so on, in steps of 71. On the dial of 59 they are at 1, 13, 25, 37, 49, **2**. So it is 415, that is 04 15: **DO**.

The second number, 3,211, goes the same way.

- On the dial of 59 it is at 25 = 5². $$5^{78}$$ is $$5^{20}$$, and that is at 16.
- On the dial of 71 it is at 16 = $$2^4$$. $$2^{188}$$ is $$2^{48}$$, and that is at 27.
- 27, 98, 169, 240, 311: the last one is at 16 on the dial of 59. So 03 11: **CK**.

The card says DOCK. A photographer goes there tonight.

**Close.** The test costs one line, because closing is easy: 415² = 172,225 is at 476, and 476 · 415 = 197,540 is at 657 ✓.

See who has done how much. The writer needed two multiplications for each number. Odile needed about ten, and only because Odile knows 59 and 71. For the postman it would be five minutes of dividing: 4,189 by 7, by 11, by 13, up to 59. With primes of 300 digits the writer still needs two multiplications, and for taking n apart the postman needs longer than the world is old. (But then one must also put more than two letters into one number. For two letters there are only 26 · 26 = 676 possibilities, and Example 3 shows what a clever postman does with that.)

### Example 2: Your move. Three cards by telephone

Ezra lives in the north and Sol in the south. On Sunday evenings they play cards by telephone, without a screen and without a helper. There are three cards, a three, a four and a five. Each gets one, and the higher card wins.

It sounds impossible. If Ezra deals, Ezra knows both cards. If each says "I have drawn a five", nobody has to believe it. But they have a dial of 59 and a way to hang *two locks on one card*.

Ezra has a secret exponent, 5, and Sol has one, 11. A card x with Ezra's lock is $$x^5$$ on the dial of 59.

1. Ezra locks all three cards, shuffles them and reads them out: 57, 7, 21.
2. Sol chooses one for Ezra, the 7, and gives it back. Ezra takes the lock off and looks at it.
3. Sol chooses another one for themselves, the 21, and hangs Sol's lock on it as well. The card with both locks goes to Ezra. Ezra takes *Ezra's* lock off and sends the card back. Sol takes off the other one.

Try it for ten minutes before you open the rest.

- (a) Which exponents take the two locks off?
- (b) Lock the cards 3, 4 and 5 with Ezra's exponent. Do you get the three numbers that were read out?
- (c) Which card has Ezra?
- (d) Follow the card 21 on its way. Which card has Sol, and who wins?
- (e) Why may the locks come off in the same order in which they went on? With a parcel inside a parcel that would not work.
- (f) Ezra proposes to play with a two, a three and a four. Sol says: "Then I see at once where the two is." How? (Hint: 3 and 4 are squares on the dial of 59, since 11² = 121 is at 3. The 2 is not. What does the power 29 make of a square y²?)

<details class="check" markdown="1">
<summary>Part (a): the keys</summary>

59 is prime, so exponents live on the dial of 58. Ezra needs the inverse of 5 there: 5 · 35 = 175 = 3 · 58 + 1. So 35. Sol needs the inverse of 11: 11 · 37 = 407 = 7 · 58 + 1. So 37.

**Answer:** 35 for Ezra, 37 for Sol.

**Close.** Here the dial is a prime number and everybody knows it. So everybody could find 35 from 5. That does not matter, because the 5 is secret too. *This is a lock for its owner, not a lock for everyone.*

</details>

<details class="check" markdown="1">
<summary>Part (b): the locked cards</summary>

- 3⁵ = 243 = 4 · 59 + 7, at 7
- 4⁵ = 1,024 = 17 · 59 + 21, at 21
- 5⁵ = 3,125 = 52 · 59 + 57, at 57

**Answer:** Yes: 7, 21 and 57, read out in another order.

</details>

<details class="check" markdown="1">
<summary>Part (c): Ezra's card</summary>

The power 35 of 7, with 35 = 32 + 2 + 1. Use small negative numbers: 7² = 49 is −10. Then 100 is at −18, 324 is at 29, 841 is at 15, and 225 is at −11. That is $$7^{32}$$.

Now −11 · (−10) = 110 is at −8, and −8 · 7 = −56 is at 3.

**Answer:** Ezra has the three.

</details>

<details class="check" markdown="1">
<summary>Part (d): Sol's card</summary>

*Sol locks:* 21² = 441 is at 28, 28² at 17, 17² at 53. So $$21^{11}$$ is 53 · 28 · 21, at 12.

*Ezra takes Ezra's lock off:* $$12^{35}$$ is at 53.

*Sol takes the other one off:* 53 is −6. The squares of −6 run 36, −2, 4, 16, 20. With 37 = 32 + 4 + 1 it is 20 · (−2) · (−6) = 240, at **4**.

{% include figure.html name="pk-cards" caption="The way of Sol's card. Each of the two takes off only one lock, the one that they put on." %}

**Answer:** Sol has the four and wins.

**Close.** Ezra had the card 12 and the card 53 in hand and could not read either of them, because Sol's lock was on both. And Sol could not read the 21 before Ezra's lock was off.

</details>

<details class="check" markdown="1">
<summary>Part (e): the order</summary>

A lock is a power. Two powers one after the other are one power, with the product of the exponents: 5 · 11 · 35 · 37. In a product the order does not matter. And on the dial of 58, 5 · 35 is at 1 and 11 · 37 is at 1.

**Answer:** Because $$(x^a)^b = (x^b)^a$$. The locks hang side by side and not one inside the other.

**Close.** After the game both say their exponents aloud. Then each can calculate everything again, and whoever has read out four fives is found out.

</details>

<details class="check" markdown="1">
<summary>Part (f): the marked card</summary>

Three and four are squares on the dial of 59: 11² = 121 is at 3, and 2² is 4. The two is not a square. And that can be seen. Take the power 29, which is half of 58. A square y² becomes $$y^{58}$$, and that is 1. For 2 you get $$2^{29}$$, which is at 58, so at −1.

The lock does not hide this. Ezra's exponent 5 is odd, and an odd power of −1 is −1. So Sol takes each of the three locked cards to the power 29. Two of them give 1. The one that gives −1 is the two.

**Answer:** The power 29 gives 1 for squares and −1 for the others, and an odd exponent does not change this. So the cards must all be squares, like 3, 4 and 5 (5 is at 64 = 8²).

**Close.** This is a real story. Shamir, Rivest and Adleman described the game in 1979, and it was soon found that the cards were marked in this way. *A lock can be impossible to open and still let something shine through.*

</details>

### Example 3: Off the usual path. The ballot box that nobody broke

A choir votes on where to travel. There are four places, with the numbers 1 to 4. Tamsin counts the votes and wants to do it properly. Nobody shall see how the others vote, and still everybody shall be able to check that no vote gets lost.

So Tamsin makes a lock: n = 3,901, e = 7. Each of the twelve singers takes their vote to the seventh power on this dial and pins the result to the notice board. There hang 2,187, 128, 128, 780, 2,187, 1, 128, 2,187, 128, 780, 2,187 and 128. Only Tamsin has the key, 539.

**Asked.** Is the vote secret?

**The wrong turn.** "Yes. To read a vote one needs d. For d one needs φ(n), and for φ(n) the factors of 3,901. Let us take larger primes to be on the safe side. Then nobody can do it."

At the next rehearsal Isa, who is eleven, reads out who has voted for what.

**What went wrong.** Isa did not go backwards. *Isa went forwards.* The lock is public, so everybody can close it. There are only four things that can be in the box. Isa locked them all:

- the vote 1: $$1^7 = 1$$
- the vote 2: $$2^7 = 128$$
- the vote 3: $$3^7 = 2{,}187$$
- the vote 4: $$4^7 = 16{,}384$$. That is 4 · 3,901 + 780, so at 780.

{% include figure.html name="pk-ballots" caption="The notice board, and what Isa wrote below it." %}

Then Isa compared. The larger primes do not help at all. With primes of 300 digits the four numbers are 1, 128, 2,187 and 16,384, and Isa does not even need a dial.

**How to notice.** Do not ask only "How long does it take to break the lock?" Ask "*How many different messages are possible?*" If there are few, a thief makes a list. Yes or no, a date of birth, a number with four digits, a mark from 1 to 6: all of these can be tried. And a second sign: two equal messages give two equal numbers. You see on the board, without any calculation, that five singers have voted the same way.

**The right way.** Put chance into the box. Each singer draws a random number up to 389 and writes it *in front of* the vote. (More than 389 does not go, since the whole must stay below 3,901.) For the vote 2 one singer takes 137 and locks 1,372. Another one takes 254 and locks 2,542.

$$\begin{aligned} 1{,}372^7 &\equiv 860 \\[4pt] 2{,}542^7 &\equiv 1{,}955 \pmod{3{,}901} \end{aligned}$$

The two votes are equal, and the numbers have nothing in common. Tamsin opens both, looks at the last digit and throws the rest away.

Now Isa's list has 4 · 389 = 1,556 entries. A child with a computer still does that. With thirty random digits it has $$4 \cdot 10^{30}$$, and the primes must be larger, too.

**Close.** Everything that is encrypted in earnest today carries random digits. In 1982 Shafi Goldwasser and Silvio Micali made a theory of it. They asked for more than "nobody can open it": *whoever sees the locked box shall learn nothing at all, not even which of two known messages is inside.* The title of their paper speaks of cards by telephone, and you know why.

## What people get wrong

**1. The inverse on the wrong dial.** d is the inverse of e on the dial of φ(n), not of n. For n = 55 and e = 3 the inverse on the dial of 55 would be 37, and $$17^{37}$$ is at 52, not at 8. *How to notice:* close a few numbers and open them again before you use the key, or simply test whether e · d is at 1 on the dial of φ(n). One number is not enough: with the wrong 37, 33 of the 55 numbers come back all the same, for example the 4 (4³ is at 9, and $$9^{37}$$ is at 4).

**2. Your own lock for a letter to somebody else.** Whoever writes to Aiko uses Aiko's lock, not their own. For a signature you use your own *secret* number. *How to notice:* ask who shall be able to do the last step. Only Aiko: then Aiko's lock. Everybody: then your secret key first.

**3. An exponent that has no inverse.** e = 2 never works, since φ(n) is even. With n = 55, e = 5 does not work either, because 5 divides 40. *How to notice:* two different messages give the same number. 1² and 54² are both at 1.

**4. Multiplying what was said aloud.** 75 · 71 is at 73, and that is $$2^{17+44}$$. The secret is $$2^{17 \cdot 44}$$. *How to notice:* anyone on the coast could do it. A secret that comes from public numbers only is none.

**5. A long dial and a short ring.** A prime with 600 digits does not help if the public number is back at 1 after four steps. *How to notice:* before you use g, take it to the powers (p − 1)/2, (p − 1)/3 and so on, for each prime divisor of p − 1. None of them may be at 1.

**6. "It could be opened, so it is genuine."** Everybody can close a public lock, also in the name of somebody else. Secrecy and authorship are two different things, and each needs its own number. *How to notice:* ask how you know that the 75 came from Aiko.

**7. No turn at all.** With e = 3 and a small message m, m³ may be smaller than n. Then the dial has not turned, and the cube root on a pocket calculator opens the box. *How to notice:* c is a cube, such as 1,728. The random digits of Example 3 repair this too, if they make the number large.

## Your turn

Thirteen problems. The first five train the hand, the next five take you out into the world, and the last three ask for more.

### Warm-up

**1.** Two people take the dial of 29 and the public number 2. Their secrets are 5 and 11.

- (a) What does each of them say aloud?
- (b) What does each of them calculate? Do it in both ways.
- (c) What does a listener get who multiplies the two public numbers?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 2⁵ = 32, at 3. And $$2^{11}$$ = 2,048 = 70 · 29 + 18, at 18.

(b) The first one: 18⁵. 18² = 324 is at 5, 5² = 25 is at −4, and −4 · 18 = −72 is at 15. The second one: $$3^{11}$$. 3² = 9, 9² = 81 is at −6, 36 is at 7. That is 3⁸. Then 7 · 9 · 3 = 189 = 6 · 29 + 15, at 15.

(c) 3 · 18 = 54, at 25. That is $$2^{16}$$ and not $$2^{55}$$.

**Check.** 55 on the dial of 28 is 27, so the shared number is $$2^{27}$$, the inverse of 2. And 2 · 15 = 30, at 1 ✓.

**Answer:** (a) 3 and 18. (b) Both get 15. (c) 25, which is useless.

</details>

**2.** You want to make your own lock and take p = 11 and q = 17.

- (a) What are n and φ(n)?
- (b) Which of the exponents 3, 5, 7 and 15 can be used for closing?
- (c) Find d for e = 3.
- (d) Find d for e = 7 with Euclid.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) n = 187 and φ(n) = 10 · 16 = 160.

(b) e and 160 = $$2^5 \cdot 5$$ must have no common divisor. So 3 and 7 can be used, 5 and 15 cannot.

(c) 160 is at 1 on the dial of 3, so 2 · 160 + 1 = 321 is a multiple of 3. d = 107.

(d) 160 = 22 · 7 + 6 and 7 = 6 + 1. Backwards: 1 = 7 − 6 = 7 − (160 − 22 · 7) = 23 · 7 − 160. d = 23.

**Check.** 3 · 107 = 321 = 2 · 160 + 1 ✓. 7 · 23 = 161 ✓.

**Answer:** (a) 187 and 160. (b) 3 and 7. (c) 107. (d) 23.

</details>

**3.** The public key is n = 91, e = 5.

- (a) Close the message 10.
- (b) Find d.
- (c) Open the result again. Use the dials of 7 and 13.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$10^5$$ = 100,000 = 1,098 · 91 + 82. So 82.

(b) 91 = 7 · 13, φ = 6 · 12 = 72. The inverse of 5: 5 · 29 = 145 = 2 · 72 + 1. d = 29.

(c) On the dial of 7: 82 is at 5, and the exponent 29 runs on the dial of 6, so 5. 5⁵ = 3,125 is at 3. On the dial of 13: 82 is at 4, the exponent runs on the dial of 12, so 5 again. 4⁵ = 1,024 is at 10. Which number is at 3 on the dial of 7 and at 10 on the dial of 13? 10 is.

**Check.** 10 = 7 + 3 ✓, and it is the message that we began with ✓.

**Answer:** (a) 82. (b) 29. (c) 10.

</details>

**4.** Somebody has been careless and has let φ(n) be known. Find the two primes.

- (a) n = 2,173 and φ(n) = 2,080
- (b) n = 1,517 and φ(n) = 1,440
- (c) n = 187, and somebody claims that φ(n) = 158. Why can that not be true?

<details class="check" markdown="1">
<summary>Solution</summary>

The sum of the primes is n + 1 − φ(n). The square of their difference is the square of the sum minus 4n.

(a) The sum is 94. 94² − 4 · 2,173 = 8,836 − 8,692 = 144, so the difference is 12. The primes are 53 and 41.

(b) The sum is 78. 78² − 4 · 1,517 = 6,084 − 6,068 = 16, so the difference is 4. The primes are 41 and 37.

(c) The sum would be 30, and 30² − 4 · 187 = 900 − 748 = 152 is not a square. Then x² − 30x + 187 = 0 has no whole roots. (More quickly: φ(n) = (p − 1)(q − 1) has two even factors, so it is a multiple of 4, and 158 is not.)

**Check.** 53 · 41 = 2,173 ✓ and 41 · 37 = 1,517 ✓.

**Answer:** (a) 53 and 41. (b) 41 and 37. (c) 152 is not a square, and 158 is not a multiple of 4.

</details>

**5.** True or false? Give a reason or an example that breaks it.

- (a) The public exponent e should be large and hard to guess.
- (b) If you close the same message twice with the same lock, you get the same number twice (without random digits).
- (c) With n = p², e and d with ed ≡ 1 on the dial of φ(n) also work for every message.
- (d) If a computer needs a thousandth of a second to multiply p and q, it needs about a thousandth of a second to find p and q from n.
- (e) It has been proved that nobody can take a number with 600 digits apart in reasonable time.
- (f) If two people use the same prime number p for their exchange as a million others, this alone gives away nothing.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) False. e is public, and everybody is told what it is. It is often 65,537, which is $$2^{16} + 1$$, because that needs only 17 multiplications.

(b) True. A power is a calculation without chance. That was the trouble in Example 3.

(c) False. Take n = 9, φ = 6, e = 5 and d = 5, since 25 is at 1. The message 3 becomes 243, at 0, and stays there. Every message that is a multiple of 3 is lost.

(d) False. That the two directions differ is what the whole lesson lives on.

(e) False. No one has proved it. No one has found a way either.

(f) True as far as it is known, for p and g are public anyway. But if p is attractive, one attack on this p pays off for all who use it. That is a reason to take p large, and not to rest on an old one.

**Check.** (c) with a message without the divisor 3: 2⁵ = 32 is at 5, 5⁵ = 3,125 is at 2 ✓. So the test with *one* message can deceive you here.

**Answer:** True: (b), (f). False: (a), (c), (d), (e).

</details>

### In the wild

**6.** Ottilie writes the program for weather stations on lonely islands. They are to exchange keys with the dial of 101. A colleague has looked for "nice" public numbers and proposes 10, 5 and 100.

- (a) How long is the ring of each of them?
- (b) For each: how many different numbers can the shared secret be?
- (c) Ottilie wants a quick test whether a public number has the full ring of 100. Two powers are enough. Which ones, and why?
- (d) Test 3 and 4 with it.
- (e) For the dial of 83 the choice is much easier. Why? (82 = 2 · 41)

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The coast tries places on the ring of g, not on the whole dial. So the order of g is what counts.

(a) 10² = 100 is at −1, so $$10^4$$ is at 1: length 4. 100 is −1, length 2. For 5: 5² = 25, $$5^4$$ = 625 is at 19, $$5^5$$ is at 95 = −6. Then $$5^{10}$$ is at 36, $$5^{20}$$ at 1,296, that is at 84, and $$5^{25}$$ is at 84 · 95, or −17 · (−6) = 102, so at 1. The length divides 25, and it is neither 1 nor 5. So it is 25.

(b) The secret is a power of g too. So at most 4, 25 and 2.

(c) The order divides 100 = 2² · 5². A divisor of 100 that is smaller than 100 lacks a factor 2 or a factor 5. So it divides 50 or 20. If neither $$g^{50}$$ nor $$g^{20}$$ is at 1, the order is 100.

(d) For 3: 3⁴ = 81 is at −20, 3⁵ is at −60 = 41, $$3^{10}$$ is at 1,681 = 65, $$3^{20}$$ is at 4,225 = 84, $$3^{40}$$ is at (−17)² = 289 = 87, and $$3^{50}$$ is at 87 · 65, or −14 · 65 = −910, so at 100. Neither is at 1: the full ring. For 4 = 2²: $$4^{50} = 2^{100}$$ is at 1. Not full. The ring has the length 50.

(e) The only divisors of 82 are 1, 2, 41 and 82. Only 1 has the ring 1, and only 82, which is −1, has the ring 2. All other numbers have a ring of at least 41. *One can take any number and cannot make a bad choice.*

**Check.** (b) for 10: 10, 100, 91, 1 ✓.

**Answer:** (a) 4, 25 and 2. (b) 4, 25 and 2. (c) The powers 50 and 20. (d) 3 passes, 4 does not. (e) All except 1 and 82 have a long ring.

</details>

**7.** Fenn connects a telephone with new headphones. They agree on a secret with the dial of 83 and the number 2. The telephone has the secret 15, the headphones have 29. But on the next bench sits a stranger with a strong transmitter. The stranger catches both messages and sends *both sides* a different number, made from the secret 7.

- (a) What do the telephone and the headphones say? What does each of them hear?
- (b) Which number does the telephone take for the shared secret, and which one do the headphones?
- (c) Show that the stranger can calculate both. What can the stranger do now?
- (d) After connecting, both devices show a number, and the telephone asks: "Do you see the same number on both?" What is this good for?
- (e) Why does Fenn, who looks at the numbers, notice what no calculation on the telephone can notice?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The exchange says: "You share a secret with *the one who sent you this number*." It does not say who that is.

(a) $$2^{15}$$ is at 66 and $$2^{29}$$ at 20. The stranger's $$2^7$$ = 128 is at 45. So the telephone says 66 and hears 45, the headphones say 20 and hear 45.

(b) The telephone calculates $$45^{15}$$, at 47. The headphones calculate $$45^{29}$$, at 62. (Without the stranger both would have had 22.)

(c) $$66^7$$ is at 47 and $$20^7$$ is at 62. So the stranger has two secrets, one with each side. Whatever comes from the telephone is opened with 47, read or changed, closed again with 62 and sent on. Nobody hears a crackle.

{% include figure.html name="pk-middle" caption="Each side shares a secret, but with the wrong one." %}

(d) The number is calculated from the shared secret (and from what was said). With a stranger in the middle the two devices have different secrets, 47 and 62, so in all likelihood they show different numbers.

(e) The telephone knows only what came over the air, and all of that may come from the stranger. Fenn's eyes are a *second road* on which the stranger does not sit. Without such a road one cannot know who is on the other side. It may be a glance, a meeting, or a signature of somebody whom one already trusts.

**Check.** 66² = 4,356 is at 40, 40² = 1,600 at 23, and $$66^7$$ = 23 · 40 · 66: 920 is at 7, 7 · 66 = 462 is at 47 ✓.

**Answer:** (a) 66 and 20; both hear 45. (b) 47 and 62. (c) With the powers of 7; read and change everything. (d) It shows whether both have the same secret. (e) Fenn compares on a road that the stranger does not control.

</details>

**8.** Anouk sells a field by sealed bids. Each buyer closes the bid with Anouk's lock, n = 3,127 and e = 3, and sends it by post. The amounts are in hundreds of euros and must be multiples of 10. A rival opens the letters on the way, but cannot open the lock.

- (a) A bid says 2,660. The rival wants to bid exactly 10 per cent more, without knowing how much that is. Show that it is enough to multiply 2,660 by (11 · 10⁻¹)³ on this dial.
- (b) Carry it out. The inverse of 10 is 2,189.
- (c) The first buyer had bid 240. Check that the rival's letter says 264.
- (d) What happens if a bid is 245?
- (e) Why does the lock not notice that? How can Anouk protect the sale?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A power of a product is the product of the powers. So one can calculate *with a closed box*.

(a) c is at m³. Then c · 11³ · (10⁻¹)³ is at (m · 11 · 10⁻¹)³. On the dial, m · 10⁻¹ is the ordinary tenth part if m is a multiple of 10. So in the box there is now m · 11/10.

(b) 11 · 2,189 = 24,079 = 7 · 3,127 + 2,190. Then 2,190² = 4,796,100 is at 2,409, and 2,409 · 2,190 = 5,275,710 is at 461. Last, 2,660 · 461 = 1,226,260 is at 476.

(c) 264² = 69,696 is at 902, and 902 · 264 = 238,128 is at 476.

(d) Then the box contains 245 · 11 · 2,189 on the dial, and that is 1,833. It is a wild number. On the dial, "a tenth of 245" is not 24.5 but a whole number somewhere else.

(e) Every number is a valid letter. Nothing in it says "I have not been changed". Anouk can demand that the bid has a fixed form, for example the amount, random digits, and a check number that depends on both, over a long block. After a multiplication the form is destroyed, and Anouk throws the letter away. The random digits are needed for a second reason. There are only 312 multiples of 10 below 3,127, so the rival could have locked them all, like Isa in Example 3, and would even have read the 240.

**Check.** 2,189 · 10 = 21,890 = 7 · 3,127 + 1 ✓. And 240³ = 13,824,000 = 4,420 · 3,127 + 2,660 ✓.

**Answer:** (a) (m · 11 · 10⁻¹)³ is what the lock makes of 1.1 · m. (b) 476. (c) 264³ is at 476 too. (d) Nonsense, 1,833. (e) Every number opens to something; a fixed form with random digits and a check number helps.

</details>

**9.** Lotte runs a tiny cinema with 28 seats and sells the tickets by telephone message. A ticket is a pair (m, s). m is the number of the seat written twice, so 2,121 for seat 21. And s is Lotte's signature: s = $$m^d$$ on the dial of 2,911. At the door a cheap device tests whether $$s^3$$ is at m. It knows n = 2,911 and e = 3, but not d.

- (a) Somebody shows (2121, 35). Is the ticket good?
- (b) A joker has no key, takes s = 50 and calculates m = s³ on this dial. The test at the door says yes. So why does the joker not get in?
- (c) Which share of all s gives a number m that is a seat written twice? How many s must a joker try on average?
- (d) Two friends multiply their tickets: 1,212 · 2,121 and 2,013 · 35. Does the pair pass the test? Do they get in?
- (e) The device at the door is stolen. Can one print tickets with it? Compare with a secret password that Lotte and the device share.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** This is the lock turned round: signing needs the secret d, testing needs only e.

(a) 35² = 1,225. 1,225 · 35 = 42,875 = 14 · 2,911 + 2,121. Yes, the ticket is good.

(b) 50³ = 125,000 = 42 · 2,911 + 2,738. So (2738, 50) passes the test $$s^3 \equiv m$$. But 2,738 is not a seat written twice. *A forger can choose the signature and take what comes out as the message. The forger cannot choose the message.* The fixed form makes this worthless.

(c) There are 28 seats, so 28 good values of m. To each m belongs exactly one s, namely $$m^d$$. So 28 of the 2,911 values of s are good, about 1 in 104. On average a joker needs about a hundred tries. That is much too few. In earnest m is as long as n, and only a tiny share has the right form.

(d) The product of the signatures belongs to the product of the messages, so the pair passes $$s^3 \equiv m$$. On this dial, 1,212 · 2,121 = 2,570,652 is at 239, and 2,013 · 35 = 70,455 is at 591. But 239 is not a seat written twice. They do not get in with it.

(e) No. The device knows only how to *test*. With a shared password the thief could print as many tickets as there are seats, because then testing and making need the same secret.

**Check.** 591³ on this dial: 591² = 349,281 is at 2,872, which is −39. And −39 · 591 = −23,049 is at 239 ✓.

**Answer:** (a) Yes. (b) 2,738 is no seat written twice. (c) 1 in 104, about a hundred. (d) It passes the power test, but 239 has the wrong form. (e) No; with a password, yes.

</details>

**10.** Bodil looks after the printers of an office. In 2022 it became known that some printers made their keys badly. Probably they drew a large random number, took the next prime, and then *the next prime after that*. In any case the two primes were close together.

- (a) If p and q are close, both are close to √n. Write p = a + b and q = a − b, and show that a² − n = b².
- (b) Use it: n = 1,022,117. Begin with the first whole number above √n and look whether a² − n is a square.
- (c) Do the same for n = 1,078,351.
- (d) The number of steps is about (p − q)²/(8√n). Test this with (c).
- (e) A key has 2,048 binary digits, and its two primes agree in the first half of their digits, so they differ by about $$2^{512}$$. How many steps does Bodil need?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A difference of two squares: n = a² − b² = (a + b)(a − b). It is a method of Fermat from 1643.

(a) n = pq = (a + b)(a − b) = a² − b². So a² − n = b².

(b) √1,022,117 = 1,010.998. a = 1,011: a² = 1,022,121, and minus n this is 4 = 2². So p = 1,013 and q = 1,009. *One step.*

(c) √1,078,351 = 1,038.4. a = 1,039: 1,079,521 − n = 1,170, no square. a = 1,040: 1,081,600 − n = 3,249 = 57². So p = 1,097 and q = 983.

{% include figure.html name="pk-near" caption="The middle of the two primes lies just above the root of n." %}

(d) The difference is 114. 114²/(8 · 1,038.4) = 12,996/8,307 = 1.6. The middle a lies 1.6 above √n, so the second whole number hits it.

(e) √n has about 1,024 binary digits. $$(2^{512})^2/(8 \cdot 2^{1024}) = 1/8$$. So the very first number hits.

**Check.** 1,013 · 1,009 = 1,022,117 ✓, 1,097 · 983 = 1,078,351 ✓.

**Answer:** (a) n is a difference of two squares. (b) 1,013 · 1,009. (c) 1,097 · 983. (d) 1.6, and it took two steps. (e) One.

</details>

### Stretch

**11.** *Meeting in the middle.* Aiko has said 75 on the dial of 101 with the number 2. You want the exponent without walking up to a hundred steps.

- (a) Write the exponent as 10i + j with i and j from 0 to 9. Show that $$75 \cdot (2^{-10})^i \equiv 2^j$$.
- (b) Make a list of the ten numbers $$2^j$$.
- (c) $$2^{10}$$ is at 14, and the inverse of 14 is 65. Multiply 75 by 65 until you hit a number in the list. What is the exponent?
- (d) Find Bram's exponent from 71 in the same way.
- (e) How many steps does this take for a dial with p places? How large must p be if a thief can do $$2^{80}$$ steps and you want to be safe from this method?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) From $$2^{10i+j} \equiv 75$$ follows $$2^j \equiv 75 \cdot 2^{-10i}$$. Going back by ten is multiplying by the inverse of $$2^{10}$$.

(b) 1, 2, 4, 8, 16, 32, 64, 27, 54, 7.

(c) 75 is not in the list. 75 · 65 = 4,875 is at 27. That is in the list, at j = 7. One step back was made, so i = 1. The exponent is **17**.

(d) 71 · 65 = 4,615 is at 70, then 4,550 at 5, 325 at 22, and 1,430 at 16. That is in the list, at j = 4, after four steps. The exponent is **44**.

{% include figure.html name="pk-grid" caption="The hundred exponents as a table. The top row is written down. Each step goes up one row, until the top row is reached." %}

(e) About √p for the list and at most √p steps, so 2√p. For $$2^{80}$$ steps, √p must be about $$2^{80}$$ or more, so p must have at least 160 binary digits. There are better methods for dials of primes, and because of them one takes 2,048 or more. On the curves that telephones use, nobody knows anything better than this one, so 256 binary digits are enough there.

**Check.** 17 and 44 are the two secrets of Steps 1 and 2 ✓.

**Answer:** (a) Divide by $$2^{10i}$$. (b) 1, 2, 4, 8, 16, 32, 64, 27, 54, 7. (c) 17. (d) 44. (e) About 2√p; at least 160 binary digits.

</details>

**12.** *Cutting the exponent into pieces.* On the dial of 31 the number 3 has the full ring of 30 = 2 · 3 · 5. Somebody has said 11, which is $$3^x$$.

- (a) Take 11 to the power 15. What does the result say about x?
- (b) Take 11 to the power 10, and compare with 1, $$3^{10}$$ and $$3^{20}$$. What does it say about x on the dial of 3?
- (c) Do the same with the power 6 for the dial of 5.
- (d) Put the three pieces together.
- (e) What does this mean for the choice of a prime p for an exchange? What is good about p = 83?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$11^{15} = 3^{15x}$$. The exponent 15x is at 0 or at 15 on the dial of 30, as x is even or odd. $$11^2$$ is at 28 = −3, $$11^4$$ at 9, $$11^8$$ at 81, that is 19, and $$11^{15}$$ = 19 · 9 · (−3) · 11: 171 is at 16, −48 is at 14, 154 is at 30. So −1. x is odd.

(b) $$11^{10} = 3^{10x}$$ depends only on x on the dial of 3. $$11^{10}$$ = 19 · (−3) = −57, at 5. And $$3^{10}$$ is at 25, $$3^{20}$$ at 5. So x is at 2 on the dial of 3.

(c) $$11^6$$ = 9 · (−3) = −27, at 4. The powers $$3^{6k}$$ for k = 0, 1, 2, 3, 4 are 1, 16, 8, 4, 2. So k = 3: x is at 3 on the dial of 5.

(d) At 3 on the dial of 5: 3, 8, 13, 18, 23, 28. At 2 on the dial of 3: 8, 23. Odd: **23**.

(e) The work was not 30 steps, but 2 + 3 + 5. If p − 1 is made of small primes only, an exponent with 600 digits falls into small pieces, and the exchange is worthless. *The largest prime divisor of p − 1 counts.* For 83 it is 41, half of 82, the best that is possible.

**Check.** $$3^{23}$$ = $$3^{16} \cdot 3^4 \cdot 3^2 \cdot 3$$. 3² = 9, 3⁴ is at 19, 3⁸ at 20, $$3^{16}$$ at 28. 28 · 19 = 532 is at 5, 5 · 9 = 45 at 14, 14 · 3 = 42 at 11 ✓.

**Answer:** (a) x is odd. (b) x is at 2. (c) x is at 3. (d) 23. (e) p − 1 must have a large prime divisor; 82 = 2 · 41 is as good as it gets.

</details>

**13.** *One dial for the whole firm.* A firm wants to save work and gives all employees the same n = 91, but each one gets a different pair of exponents. The boss sends the same message to two of them, to e = 5 and to e = 7. On the way somebody reads 33 and 80.

- (a) Find whole numbers x and y with 5x + 7y = 1.
- (b) Show that $$33^x \cdot 80^y$$ is the message.
- (c) Carry it out by hand. (33 is comfortable to square: 33² = 1,089.)
- (d) Which conditions did you use?
- (e) It is even worse. Each employee knows an e and a d. Why can each of them take n apart, and so read everybody's letters?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 5 · 3 + 7 · (−2) = 1.

(b) 33 is $$m^5$$ and 80 is $$m^7$$. So $$33^3 \cdot 80^{-2}$$ is at $$m^{15 - 14} = m$$. *Something that can make 1 can make everything*, also in the exponent.

(c) 33² = 1,089 is at −3, and −3 · 33 = −99 is at −8. 80 is −11, and 121 is at 30. The inverse of 30: 91 = 3 · 30 + 1, so 30 · (−3) is at 1, and the inverse is −3. Then −8 · (−3) = **24**.

(d) The two exponents have no common divisor, and 80 has an inverse, so it has no common divisor with 91. (If it had one, that would give the factors of n at once.)

(e) ed − 1 is a multiple of φ(n). So every number without a common divisor with n is at 1 after ed − 1 steps. Now do as in Example 3 of the last lesson: halve the exponent again and again and look at the way on which the 1 is reached. As soon as a number shows up whose square is at 1, but which is neither at 1 nor at −1, a common divisor gives a factor of n.

**Check.** 24⁵ on the dial of 91: 24² = 576 is at 30, 30² = 900 is at −10, −10 · 24 = −240 is at 33 ✓. And 24⁷ = 33 · 30 = 990, at 80 ✓.

**Answer:** (a) x = 3, y = −2. (b) The exponents add up to 1. (c) 24. (d) gcd(5, 7) = 1 and an inverse of 80. (e) From e and d comes a multiple of φ(n), and from that the factors.

</details>

## In a paper

Nadia Heninger, Zakir Durumeric, Eric Wustrow and J. Alex Halderman, *Mining Your Ps and Qs: Detection of Widespread Weak Keys in Network Devices*, 21st USENIX Security Symposium, 2012.

**The task.** Every device that speaks encrypted on the internet has a public key, and it shows this key to everybody who asks. The authors asked all of them. Within a few days they knocked at every address there is, and they collected the keys of about 23 million devices. Then they looked at the numbers n. Nobody can take apart *one* number with 309 digits. But what if one has eleven million of them?

**The idea.** If all is well, each device has drawn its two primes at random. There are about 10¹⁵¹ primes of this size, so no two devices ever draw the same one. But if a device draws badly, two keys may have *one prime in common*. Then lesson 19.1 is enough: the greatest common divisor of the two numbers is this prime, and both keys lie open.

> distinct moduli that share exactly one prime factor will result in public keys that appear distinct but whose private keys are efficiently computable by calculating the greatest common divisor (GCD).

("Modulus", in the plural "moduli", is the size of the dial, our n.)

**Count along.** Take two keys that you have met, the newspaper's 4,189 and a new one, 3,763. Euclid: 4,189 − 3,763 = 426, then 3,763 = 8 · 426 + 355, then 426 − 355 = 71, and 355 = 5 · 71. The common divisor is 71. Neither of the two owners has made a mistake in the calculation. They only had the bad luck to draw the same number.

With eleven million keys there are $$6 \cdot 10^{13}$$ pairs. At 15 millionths of a second for each pair, the authors say, "this calculation would take 30 years". So they do something better. They multiply *all* keys, once, and test each key against the product:

1. P is the product of all keys $$N_1, N_2, \dots, N_m$$.
2. For each key, $$z_i$$ is the place of P on the dial of $$N_i^2$$.
3. The answer for the key is $$\gcd(N_i,\, z_i / N_i)$$.

{% include figure.html name="pk-tree" caption="The product is made in a tree: first pairs, then pairs of pairs." %}

**Work it.**

- (a) The key 3,763 has the public exponent 3. Find its private exponent.
- (b) Carry out the three steps for the four keys 15, 77, 26 and 35. (The product is 1,051,050.)
- (c) Why is the dial of $$N_i^2$$ used in step 2, and not that of $$N_i$$? Show that $$z_i/N_i$$ is the place of *the product of all other keys* on the dial of $$N_i$$.
- (d) 576 devices of one maker had keys that were made from only nine primes, two different ones for each key. How many keys are possible? With how many of the others does one of these keys share exactly one prime? And what does step 3 give for all of these keys?
- (e) For another kind of signature, DSA, each signature needs a new secret number k. On the dial of a prime q, the signer publishes r and $$s \equiv k^{-1}(H + x r)$$. Here H belongs to the message and x is the private key. A device with q = 29 has signed H = 9 and H = 22 with the *same* k, and has published r = 12 both times, with s = 16 and s = 22. Find k, and from it the private key x.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 3,763 = 53 · 71, so φ = 52 · 70 = 3,640. This is at 1 on the dial of 3, so 2 · 3,640 + 1 = 7,281 is a multiple of 3, and d = 2,427.

(b) For 15: 15² = 225, and 1,051,050 is at 75. 75/15 = 5, and gcd(15, 5) = **5**.

For 77: 77² = 5,929, the place is 1,617, and 1,617/77 = 21. gcd(77, 21) = **7**.

For 26: 26² = 676, the place is 546, and 546/26 = 21. gcd(26, 21) = **1**. This key is healthy.

For 35: 35² = 1,225, and the place is 0. gcd(35, 0) = **35**. The key itself comes back.

(c) Let R be the product of all other keys, so P = N · R. Divide R by N: R = qN + ρ, with ρ below N. Then P = qN² + Nρ, and Nρ is below N². So z = Nρ, and z/N = ρ. On the dial of N alone every P is at 0, because N is a factor of P. *The square keeps exactly the information that the smaller dial throws away.*

(d) Two out of nine: 9 · 8/2 = 36 keys. A key made of p and q shares p with 7 others and q with 7 others, so 14. Since each key shares *both* primes with others, the product of all others is a multiple of N, and step 3 gives N itself for all 36. It says that something is wrong, but not what. Then one takes the pairs one by one, for these few keys only.

{% include figure.html name="pk-nine" caption="Nine primes and the 36 keys that can be made of them. The marked key shares a prime with 14 others." %}

(e) Write down both signatures and subtract: $$s_1 - s_2 \equiv k^{-1}(H_1 - H_2)$$. So

$$k \equiv (H_1 - H_2)(s_1 - s_2)^{-1}$$

(A stranger sees that the same k was used, because r is made from k alone: the same 12 stands in both signatures.) Here that is (−13) · (−6)⁻¹ = 13 · 6⁻¹. Since 6 · 5 = 30 is at 1, k = 65, at **7**. Now solve for x: $$x \equiv r^{-1}(k s_1 - H_1)$$. 7 · 16 − 9 = 103 is at 16. The inverse of 12 is 17, because 204 = 7 · 29 + 1. 16 · 17 = 272 is at **11**.

**Check.** (e) $$k^{-1}$$ = 25, since 7 · 25 = 175 is at 1. 25 · (9 + 11 · 12) = 25 · 141 = 3,525 is at 16 ✓. (b) 26 = 2 · 13 has no divisor in common with 15, 77 or 35 ✓.

**Answer:** (a) 2,427. (b) 5, 7, 1 and 35. (c) z/N is the place of the product of the others. (d) 36; 14; the key itself. (e) k = 7 and x = 11.

</details>

**What came out.** The calculation took 5.5 hours on one processor, in place of 30 years. 16,717 keys had a prime in common with another one, and 64,081 devices used such a key. That is one in 200 of those that spoke the encrypted language of web pages. Almost all of them were small machines without a screen: routers, firewalls, cards for the remote control of servers. Such a machine makes its key when it is switched on for the first time. At this moment nothing random has happened to it. There is no mouse, no keyboard, and often no clock. So a thousand machines of one kind begin in the same state and draw the same first prime. Then a second passes on one of them, a little earlier or later than on the others, and the second prime is different.

The authors told the makers, and in the same year the random number generator of Linux was changed.

**Read closely.** Three things.

*First, look at the exception.* The authors write that a key may share both of its primes with others, and then their method gives back the key itself: "This occurred in a handful of instances in our dataset". They looked at these instances and found the nine primes. The most remarkable discovery of the paper was hidden in the case in which the method failed. *When a program reports something that it should not, do not repair the program first. Look.*

*Second, per cent of what?* The summary at the top speaks of private keys for "1.03% of SSH hosts", the introduction of "1.6% of SSH DSA hosts". Both mean the same 105,728 devices. Once they are compared with all devices that speak SSH, once with those that use DSA. And 1,013 of 3,821,639 keys are given as "0.02%", but the quotient is 0.027. Nothing depends on it. But calculate one share in each paper, and you know which whole it belongs to.

*Third, what one does not see.* A bad key is found here only if it meets a second one with the same prime. A badly drawn key that is alone looks healthy. The authors say so: "there may exist further classes of vulnerable keys that were not visible to our methods". So 0.5 per cent is a lower bound. And what was broken was not the mathematics: "the fundamental problem is an implementational issue rather than a cryptographic one."

**Four things for a reader.**

- Ask what a proof assumes. All of this lesson assumes that p and q are drawn at random. That is the sentence that failed.
- If something is too slow for all pairs, ask whether each one can be compared with *all others together*.
- Look for the case that the authors set aside in one sentence, and ask who lives there.
- Before you believe a small number of failures, ask which failures the method cannot see.

## In code

Optional. Nothing later depends on it.

The program runs the exchange and the postcard, finds an exponent by meeting in the middle, and searches keys for common factors as the paper does.

```python
from math import gcd, isqrt, prod


def exchange(p, g, a, b):
    """What the two say aloud, and what each of them calculates."""
    first, second = pow(g, a, p), pow(g, b, p)
    return first, second, pow(second, a, p), pow(first, b, p)


def make_key(p, q, e):
    """The public pair (n, e) and the private exponent d."""
    return p * q, e, pow(e, -1, (p - 1) * (q - 1))


def to_numbers(text):
    """Two letters make one number: A = 01 up to Z = 26."""
    n = [ord(c) - 64 for c in text]
    return [100 * n[i] + n[i + 1] for i in range(0, len(n), 2)]


def to_text(numbers):
    return "".join(chr(64 + z // 100) + chr(64 + z % 100) for z in numbers)


def way_back(p, g, place):
    """The exponent of g that leads to the place: meet in the middle."""
    m = isqrt(p) + 1
    listed = {pow(g, j, p): j for j in range(m)}
    stride = pow(g, -m, p)
    for i in range(m):
        if place in listed:
            return i * m + listed[place], m + i
        place = place * stride % p


def shared(keys):
    """For each key its common divisor with the product of all others."""
    everything = prod(keys)
    return [gcd(n, everything % (n * n) // n) for n in keys]


if __name__ == "__main__":
    print("said and shared:", *exchange(101, 2, 17, 44))
    n, e, d = make_key(59, 71, 3)
    closed = [pow(m, e, n) for m in to_numbers("DOCK")]
    print("on the card:", closed, "read:", to_text(pow(c, d, n) for c in closed))
    print("Aiko's exponent and the steps:", *way_back(101, 2, 75))
    p = 1_000_000_007
    print("a large dial:", *way_back(p, 5, pow(5, 271_828_182, p)))
    print("shared factors:", shared([15, 77, 26, 35]))
    print("three met before:", shared([4189, 3763, 3127, 3901]))
```

It prints:

```text
said and shared: 75 71 25 25
on the card: [657, 3211] read: DOCK
Aiko's exponent and the steps: 17 12
a large dial: 271828182 40218
shared factors: [5, 7, 1, 35]
three met before: [4189, 3763, 3127, 1]
```

On the large dial there are a thousand million places, and the exponent was found after about 40,000 steps. Look at the last line. The keys 4,189, 3,763 and 3,127 are 59 · 71, 53 · 71 and 53 · 59. Each of them shares *both* primes with the other two, so the method gives back the keys themselves. Only Tamsin's 3,901 is alone.

**Your turn.** Rebuild the fault. Let 400 machines make a key. The first prime of each comes from a random generator that has only few possible starting states, the second one is drawn freely. Count the keys that can be opened, for 10, 100, 1,000, 10,000 and a million million starting states. Then make the 36 keys from nine primes and look at what the method says.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
import random


def next_prime(z):
    """Fermat's test with 2: hardly ever deceived for random numbers."""
    while pow(2, z - 1, z) != 1:
        z += 1
    return z


def draw(rng):
    return next_prime(rng.randrange(10**19, 10**20))


if __name__ == "__main__":
    world = random.Random(2012)
    for starts in (10, 100, 1_000, 10_000, 10**12):
        keys = set()
        for _ in range(400):
            # A freshly switched-on machine knows only few starting states.
            first = draw(random.Random(world.randrange(starts)))
            second = draw(world)
            keys.add(first * second)
        found = sum(g > 1 for g in shared(sorted(keys)))
        print(f"{starts:13} starting states: {found:3} of 400 keys opened")
    nine = [next_prime(1000 * k) for k in range(1, 10)]
    cards = [p * q for i, p in enumerate(nine) for q in nine[:i]]
    same = sum(g == n for g, n in zip(shared(cards), cards))
    print(len(cards), "keys from nine primes, and", same, "times the")
    print("method gives back the key itself. One by one it opens",
          sum(any(1 < gcd(n, m) < n for m in cards) for n in cards))
```

It prints, below the lines from above:

```text
           10 starting states: 400 of 400 keys opened
          100 starting states: 390 of 400 keys opened
         1000 starting states: 122 of 400 keys opened
        10000 starting states:  14 of 400 keys opened
1000000000000 starting states:   0 of 400 keys opened
36 keys from nine primes, and 36 times the
method gives back the key itself. One by one it opens 36
```

With 1,000 states a third of the keys are open, although for two given machines the chance to begin alike is only 1 in 1,000. But there are 79,800 pairs of machines. It is the birthday surprise of [lesson 14.4](/math/probability-and-statistics/expectation/). With a million million states the 400 keys are safe from *this* test. But a thief who knows the program could walk through all the states.

</details>
