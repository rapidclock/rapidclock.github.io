---
title: "Divisibility, Primes and Euclid's Algorithm"
description: "A bicycle without a free wheel wears its tyre through at three places, and one more tooth in front would make the tyre last six times as long. The reason is a number that 48 and 18 share. You learn to find it with a method that is 2,300 years old, needs no factors, and handles numbers with three hundred digits in no time. Run backwards, it tells you everything that two numbers can make together, and that gives the primes their power. Then you boil an egg with two wrong timers, rescue a balance with missing weights, and find the weight of a single bolt from three sealed bags, where the exact method gives nonsense. The paper hears Euclid's method in drum patterns from all over the world."
level: Advanced
time: 5 h
math: true
prereqs:
  - /math/reading-and-reasoning/contradiction-and-contrapositive/
  - /math/advanced-algebra/induction/
next:
  - /math/discrete-mathematics/modular-arithmetic/
---

## The problem

Xan rides a bicycle without a free wheel. While the rear wheel turns, the pedals turn too, always. On such a bicycle one can brake without a hand brake: lean forward, lock the legs, and the rear wheel stops and slides over the road.

Xan always locks with the left foot in front. After one summer the rear tyre is worn through at three places, exactly a third of the round apart. Between them it looks like new.

{% include figure.html name="dv-bike" caption="The rear wheel is fixed to the small cog. One turn of the crank moves the chain by 48 teeth." %}

The mechanic looks at the tyre and then at the chain. "48 in front and 18 at the back. Take 49 in front. One tooth more. Then the tyre lasts six times as long."

One tooth out of 48 is a change of two per cent. How can it make a factor of six? Such things were rare in the last ten stages. There, a small change of the cause nearly always made a small change of the effect, at least at first.

Three questions, then.

- Why three places, and not one, or eighteen, or everywhere?
- Why does one tooth matter so much?
- The next customer has 46 and 15. *How does the mechanic see the answer without turning a wheel?*

## Building the idea

### Step 1: What is left over

Turn the crank once. The chain moves by 48 teeth. The rear cog has 18, so the wheel makes two full turns, and 12 teeth are left over:

$$48 = 2\cdot 18 + 12$$

For the tyre the full turns do not matter. After a full turn the same place is on the road again. *Only what is left over matters.* It is 12 teeth out of 18, two thirds of a turn.

So mark the tyre with 18 marks, one for each tooth of the cog. In the first skid mark 0 lies on the road. One turn of the crank later it is mark 12. After two turns the chain has moved by 96 teeth. That is five times 18 and 6 left over, so it is mark 6. After three turns it is 144 = 8 · 18, and nothing is left over. Mark 0 again, and from here on everything repeats.

This splitting is so useful that it has a fixed form. For whole numbers a and b with b > 0 there is exactly one way to write

$$a = q\,b + r\qquad\text{with}\qquad 0\leqq r< b$$

The number q says how often b fits, and r is the **remainder**. If r = 0, then b **divides** a, and b is called a **divisor** of a. One writes $$b\mid a$$ and says "b divides a". So $$6\mid 48$$, because 48 = 8 · 6. Mind the order: the divisor stands in front, and the line is not a fraction bar. It is a *statement*, true or false.

### Step 2: A stick that measures both

Why does the wheel stop only at 0, 6 and 12? Because 48 and 18 are both multiples of 6. If the chain moves in portions of 6 teeth, and a full turn is three portions, then the wheel can never stop between two portions. *What divides both numbers divides everything that you can make from them.*

Think of it as a measuring stick. A stick of 6 fits exactly into 48 (eight times) and into 18 (three times). A stick of 3 fits into both as well, and so do 2 and 1. But the longest stick is the one that decides. It is called the **greatest common divisor**, in short

$$\gcd(48,18)=6$$

For 49 and 18 only the stick of length 1 fits into both. So nothing keeps the wheel from stopping at any mark. Two such numbers are called **relatively prime**, or coprime: they have no common divisor except 1.

{% include figure.html name="dv-spots" caption="The number at a spot says after how many turns of the crank it lies on the road. With 48 teeth three marks get everything. With 49 teeth all eighteen take their turn." %}

Now you see why one tooth can matter. The size of a number changes little from 48 to 49. Its *divisors* change completely. In this stage neighbours can be strangers.

(One thing is still open. The stick explains why no *other* marks are hit. It does not yet explain why every multiple of 6 really *is* hit. That comes in Step 6.)

### Step 3: Cut off squares

How does one find the longest stick? One could try all lengths, or take both numbers apart into factors. For 48 and 18 that is easy. For 10,403 and 9,991 it is a bad afternoon.

There is a better way, and a picture shows it. Draw a rectangle, 48 wide and 18 high. A stick that measures both sides is the same as a *square tile* that covers the rectangle without cutting. We look for the largest such tile.

A tile that fits must also fit into the square of side 18 at the left end, because 18 is one of the sides. So cut this square off. Nothing is lost: *a tile fits the whole rectangle exactly when it fits the rest.* Cut off a second square. A strip of 12 by 18 remains. From it cut a square of side 12. What is left is 12 by 6, and two squares of side 6 fill it.

{% include figure.html name="dv-cut" caption="Cut off the largest square, again and again. The last square is the largest tile that fits." %}

The last square has the side 6. It covers the 12, so it covers the 18, so it covers the 48. And no larger tile can do it, because every tile that fits the whole must fit the last square too.

In numbers, each round of cutting is one division with remainder. The larger number goes, and the remainder comes in:

$$\begin{aligned} 48 &= 2\cdot 18+12 \\[2pt] 18 &= 1\cdot 12+6 \\[2pt] 12 &= 2\cdot 6+0 \end{aligned}$$

When the remainder is 0, the last divisor is the answer. This is **Euclid's algorithm**. It stands in the *Elements*, about 300 BC, and was probably old already then.

Now the bad afternoon:

$$\begin{aligned} 10{,}403 &= 1\cdot 9{,}991+412 \\[2pt] 9{,}991 &= 24\cdot 412+103 \\[2pt] 412 &= 4\cdot 103+0 \end{aligned}$$

Three lines. The greatest common divisor is 103, and as a gift we get the factors: 10,403 = 101 · 103 and 9,991 = 97 · 103.

{% include viz.html type="function-plot" family="skid" caption="Left, the tyre with its marks. The more often a mark lies on the road, the larger the spot. Right, Euclid's squares for the same two numbers." %}

*Try it:* leave 48 and 18 and make more skids. The spots grow, but no new ones appear. Now move the front to 49. After 12 skids there are 12 spots, after 18 all marks are used. Then look for a pair in which the tyre has only *one* spot. How does the rectangle look then?

### Step 4: Why it is so fast

Each remainder is smaller than the number before it. So the numbers fall, and the method must end. But how quickly?

Look at two steps together. Say the larger number is a, the smaller one b, and the remainder r. If b is at most half of a, then r < b is at most half of a. And if b is more than half of a, it fits exactly once, and r = a − b is less than half of a. Either way:

> After two steps the number is less than half as large.

That is a promise worth having. A number with 300 digits can be halved about 1,000 times before it is 1 (lesson 4.3: 300 divided by log₁₀ 2 is 997). So at most 2,000 divisions are needed, and a computer does them in less than a millisecond.

Compare the other way, over the factors. Nobody knows a quick method for splitting a number with 300 digits into its factors. *The greatest common divisor is easy, and the factors are hard.* It is strange that one can find out what two numbers have in common without knowing what is in either of them. In lesson 19.4 a whole industry is built on this gap.

### Step 5: Run it backwards

Euclid's lines contain more than the last number. Read them from below. The 6 was what is left of 18 after taking away 12. And the 12 was what is left of 48 after taking away two times 18. Put it together:

$$\begin{aligned} 6 &= 18-1\cdot 12 \\[2pt] &= 18-(48-2\cdot 18) \\[2pt] &= 3\cdot 18-1\cdot 48 \end{aligned}$$

So the stick can be *made* from the two numbers: three times the one, minus once the other. That always works, and it has a name, **Bézout's identity**:

$$\gcd(a,b)=x\,a+y\,b$$

with whole numbers x and y, of which one is usually negative.

If 6 can be made, then 12, 18, 24 and every other multiple of 6 can be made. Take everything twice, or three times. And nothing else can be made, because 6 divides all that comes out. So this is the complete answer to the question what two numbers can do together:

> Together a and b make exactly the multiples of gcd(a, b).

{% include figure.html name="dv-reach" caption="Add and subtract 48 and 18 as often as you like. You reach every multiple of 6, and nothing in between." %}

For larger numbers reading backwards gets confusing. It is easier to carry the two factors *along*. Write three columns: a number, and how it is made from a and b. The first two lines are clear. Then every new line is the line before last, minus q times the last one, in all three columns. For 171 and 64:

| number | · 171 | · 64 | q |
| --- | --- | --- | --- |
| 171 | 1 | 0 | |
| 64 | 0 | 1 | 2 |
| 43 | 1 | −2 | 1 |
| 21 | −1 | 3 | 2 |
| 1 | 3 | −8 | |

Each line is a true equation. The last one says 3 · 171 − 8 · 64 = 1. Check: 513 − 512 = 1 ✓.

You have met this before. In [lesson 18.4](/math/complex-analysis/cauchys-theorem/) loops round two nails were worth 6 and 10, and one could only reach even totals. And [lesson 17.7](/math/fourier-analysis/sampling-and-aliasing/) had two loggers, one looking every 60 minutes and one every 45, which together were as good as a logger that looks every 15, at least for arrows. (For temperatures a small hole was left.) *15 = 60 − 45 is the stick that they share.*

### Step 6: Back to the tyre

After k turns of the crank the chain has moved by 48k teeth, and mark s lies on the road if 48k = 18m + s for some number m of full turns. So s = 48k − 18m. Step 5 says which values that can take: *all* multiples of 6. (If k comes out negative, add 18 to it as often as needed. That changes 48k by a multiple of 18, and the mark stays the same.) Between 0 and 17 there are three multiples of 6. In general:

$$\text{number of spots}=\frac{\text{teeth at the back}}{\gcd(\text{front},\text{back})}$$

For 48 and 18 that is 18/6 = 3. For 49 and 18 it is 18/1 = 18. Each spot gets a third of the skids in one case and an eighteenth in the other. There is the factor of six.

For 46 and 15: 46 = 3 · 15 + 1, so the stick is 1, and there are 15 spots. The mechanic needed one line.

### Step 7: Primes, the bricks

A number that is larger than 1 and has no divisors except 1 and itself is a **prime number**: 2, 3, 5, 7, 11, 13, … Every other number larger than 1 can be split, and its parts again, until only primes are left: 48 = 2 · 2 · 2 · 2 · 3.

You learned that at school. But did anybody tell you why the *result* is always the same? One person begins with 6 · 8, another with 4 · 12. Why do both end with four twos and one three? It might be different. In the world of the even numbers, for instance, 60 = 6 · 10 = 2 · 30, and none of 6, 10, 2 and 30 can be split there into two *even* numbers.

The reason is the prime's most important property, and it rests on Step 5:

$$\text{if a prime } p \text{ divides } a\cdot b\text{, then } p\mid a \text{ or } p\mid b$$

A prime cannot be shared out between two factors. (6 can: it divides 4 · 9 and neither 4 nor 9.) From this follows **unique factorisation**: every whole number larger than 1 is a product of primes in exactly one way, apart from the order.

{% include figure.html name="dv-bricks" caption="The bricks of 48 and of 18. What lies in both makes the greatest common divisor. All together make the least common multiple." %}

With bricks one can *see* the greatest common divisor: it consists of what both have. And there is a second useful number, the smallest one that contains both. It is the **least common multiple**, here lcm(48, 18) = 144. Since the common bricks are counted once instead of twice,

$$\operatorname{lcm}(a,b)=\frac{a\cdot b}{\gcd(a,b)}$$

It answers the question *when do two rhythms meet again*. The chain has 48 teeth a turn, the wheel 18. Both are back at the start after 144 teeth: three turns of the crank, eight of the wheel.

But do not use bricks for calculating. To find a common divisor with bricks you must first split both numbers, and that is the slow way. Use the bricks for thinking, and Euclid for calculating.

### Step 8: Equations in whole numbers

"Put weights of 171 and 64 grams together so that the sum is c" is an equation with two unknowns, and with real numbers it would have a line full of solutions. In whole numbers it has *points* on this line, or none.

$$a\,x+b\,y=c$$

- **Is there a solution?** Yes if gcd(a, b) divides c, and no if it does not. That is Step 5.
- **Find one.** Make the gcd with Euclid, and multiply everything by c/gcd.
- **Find all.** Let d = gcd(a, b). If you add b/d to x and take a/d from y, the sum does not change: the first part grows by ab/d, and the second falls by the same. So from one solution you get all the others in steps of (b/d, −a/d), in both directions. There are no more (the next section shows why).

So 171x + 64y = 5 has the solution x = 15, y = −40 (five times the line above). Add (−64, +171) or (+64, −171) as often as you like. *If the numbers must not be negative*, look through this list for one where both are fine. There may be none, although the equation has endlessly many solutions.

## Where the formula comes from

**The remainder does not change the sticks.** Let a = qb + r. If d divides a and b, say a = dm and b = dn, then r = a − qb = d(m − qn). So d divides r. The other way round, if d divides b and r, it divides a = qb + r. So the pairs (a, b) and (b, r) have *the same* common divisors, all of them, and in particular the same greatest one:

$$\gcd(a,b)=\gcd(b,r)$$

The numbers get smaller in each step and cannot go below 0, so at some point the remainder is 0. And gcd(d, 0) = d, because every number divides 0. This proves the algorithm.

**The stick can be made.** Every number in Euclid's column has the form xa + yb. The first two do: 1 · a + 0 · b and 0 · a + 1 · b. And if two lines have this form, so has the first minus q times the second. By induction ([lesson 5.5](/math/advanced-algebra/induction/)) all lines have it, also the last one before 0. This proves Bézout's identity. It does not only say that x and y exist. It hands them over.

**A prime cannot be shared out.** Let the prime p divide ab, and say that it does not divide a. Then gcd(p, a) = 1, since p has only the divisors 1 and p, and p is out. So there are x and y with

$$1=xp+ya$$

Multiply by b:

$$b=xpb+y\,(ab)$$

The first part is divisible by p, and the second as well, because p divides ab. So p divides b. That is the claim. Look at where the 1 did its work: *something that can make 1 can make everything.*

**There are no other solutions.** Step 8 said that all solutions of ax + by = c lie in steps of (b/d, −a/d). Take any two solutions, (x, y) and (x′, y′), and subtract the two equations: a(x′ − x) = b(y − y′). Divide by d, and call A = a/d and B = b/d. Then A(x′ − x) = B(y − y′), so B divides A(x′ − x). The longest stick has been taken out of A and B, so they have only the stick 1, and there are u and v with 1 = uA + vB. Multiply by x′ − x:

$$x'-x=u\,A(x'-x)+v\,B(x'-x)$$

Both parts on the right are divisible by B. So x′ − x is a multiple of b/d, and the two solutions are a whole number of steps apart.

**The bricks are unique.** Suppose that some numbers had two different lists of primes, and take the smallest such number n (lesson 5.5: if there is a counterexample, there is a smallest one). Let p be a prime of the first list. It divides n, so it divides the product of the second list, so it divides one of its primes. (Split off one factor after the other. If p does not divide the first, it divides the product of the rest.) But a prime has no divisor other than 1 and itself, so p *is* that prime. Cross out p in both lists. Then n/p is a smaller number with two different lists, against the choice of n. So there is no such number.

**Existence** is the easy half: if n is not prime, split it, and the parts are smaller, so the splitting ends.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Keep one picture and one sentence. The picture is the rectangle from which squares are cut, until the last square fits. The sentence is "what I can make from two numbers are the multiples of their common stick". The first gives you Euclid's algorithm, line by line. The second gives you the tyre (which marks are hit), the equation ax + by = c (when it can be solved), and with the stick 1 the whole theory of primes: multiply 1 = xp + ya by whatever you want to reach.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Ten minutes from two wrong timers

Arden wants an egg that is boiled for exactly ten minutes. The telephone is empty, and in the holiday house there are only two sand timers. One runs for 14 minutes, the other for 9.

**Asked.** Can ten minutes be measured with them? How long must Arden wait for the egg? And which times can these two timers measure at all?

**Plan.** A timer that is turned over at once when it is empty marks the multiples of its time. A stretch between two marks is x · 14 − y · 9 or the other way round. So this is the equation 14x + 9y = 10 in whole numbers, where a negative number means "at the beginning of the stretch". First the stick, then one solution, then the best one.

**Work.** *The stick.* 14 = 9 + 5, 9 = 5 + 4, 5 = 4 + 1. The stick is 1, so every whole number of minutes can be measured.

*Make the 1.* From below: 1 = 5 − 4 = 5 − (9 − 5) = 2 · 5 − 9 = 2 · (14 − 9) − 9. So

$$1=2\cdot 14-3\cdot 9$$

That is 28 − 27 ✓.

*Make the 10.* Ten times this line is 20 · 14 − 30 · 9. That is correct and useless: the egg would be ready after 280 minutes. But one may add 9 to the one number and take 14 from the other, because 9 · 14 and 14 · 9 cancel. Here it goes in the other direction: take 9 from the 20, twice, and give 14 to the −30, twice.

$$10=2\cdot 14-2\cdot 9=28-18$$

*Read it.* Start both timers together, with the water already boiling. When the short one runs out the second time (18 minutes), put the egg in. When the long one runs out the second time (28 minutes), take it out.

{% include figure.html name="dv-timers" caption="Both timers start at 0 and are turned over as soon as they are empty. The egg is in the water from 18 to 28." %}

*Is there a faster way?* The other solutions are 11 · 14 − 16 · 9, which is longer, and −7 · 14 + 12 · 9 = 108 − 98, also longer. So with stretches between two marks 28 minutes is the shortest.

**Close.** The two timers can measure every whole number of minutes, because 14 and 9 share no divisor. With timers of 15 and 9 minutes only multiples of 3 would be possible, and no trick would help. Before you look for a clever way, ask Euclid whether there is one.

(One can be faster by leaving the rules. A timer may also be turned *before* it is empty. Start both. At 9 minutes the short one is empty: put the egg in and turn the short one. At 14 minutes the long one is empty, and in the short one 5 minutes of sand have run down. Turn it, so that they run back. At 19 minutes the egg is done. The equation knew that it is possible. It did not know every way.)

### Example 2: Your move. The balance without its weights

At a flea market Bela finds an old balance. Of the set of weights only two kinds are left, but many of each: 60 grams and 84 grams. The weights may be put on both sides, also next to the parcel.

{% include figure.html name="dv-balance" caption="A weight next to the parcel counts as negative." %}

- (a) What does the parcel in the picture weigh?
- (b) Which weights can be measured exactly?
- (c) How can one weigh 300 grams, and how 24 grams? Use as few weights as you can for 24.
- (d) Bela may buy one more kind of weight, up to 20 grams. With which ones could every whole number of grams be weighed?
- (e) A parcel weighs somewhere between 100 and 130 grams. How close can Bela come to its weight?

<details class="check" markdown="1">
<summary>Part (a): the picture</summary>

Parcel + 84 = 2 · 60, so the parcel weighs 120 − 84.

**Answer:** 36 grams.

**Close.** A weight on the side of the parcel is a minus in the equation. The balance can subtract.

</details>

<details class="check" markdown="1">
<summary>Part (b): everything that can be weighed</summary>

84 = 60 + 24, 60 = 2 · 24 + 12, 24 = 2 · 12. The stick is 12.

**Answer:** the multiples of 12, and nothing else.

**Close.** One line of Euclid says more than an afternoon of trying. In particular it says what is *impossible*, and that no trying can ever show.

</details>

<details class="check" markdown="1">
<summary>Part (c): 300 and 24</summary>

300 = 5 · 60 needs no thought. For 24: 84 − 60 = 24, one weight on each side.

**Answer:** five weights of 60 opposite the parcel; and the 84 opposite the parcel, with one 60 next to it.

**Close.** Are fewer possible for 300? Divide by 12: 7x + 5y = 25. Solutions are (0, 5), (5, −2), (−5, 12). The first uses five weights, the next one seven. So five it is.

</details>

<details class="check" markdown="1">
<summary>Part (d): one more kind of weight</summary>

With a third number c everything that divides 12 *and* c divides all results, and as before the gcd of the three can be made. So we need gcd(12, c) = 1: c must be odd and not divisible by 3.

**Answer:** 1, 5, 7, 11, 13, 17 or 19 grams.

**Close.** The new weight need not be small. The 19 is as good as the 1 for reaching everything, only one needs more pieces. gcd(a, b, c) = gcd(gcd(a, b), c): one works through the numbers one after the other.

</details>

<details class="check" markdown="1">
<summary>Part (e): how close?</summary>

The steps are 12 grams wide. With one weighing for "heavier or lighter than" at 108, 120 and so on, Bela learns between which two multiples of 12 the parcel lies, for example between 108 and 120.

**Answer:** Bela can fix it within a range of 12 grams. The middle of this range is at most 6 grams wrong.

**Close.** A measuring instrument has a step. That is not a mistake of the balance, it is the stick.

</details>

### Example 3: Off the usual path. The bolt that weighed one gram

Vanya buys the rest of a workshop. Among the things are three sealed bags of the same kind of bolt. A label is missing: how heavy is one bolt, and how many are in each bag? The bags must stay closed. On the kitchen scale they weigh 423, 664 and 966 grams.

**The wrong turn.** Vanya has just read about Euclid. All bolts weigh the same, so each bag is a multiple of the weight of one bolt. The largest such weight is the greatest common divisor:

$$\begin{aligned} 664&=1\cdot 423+241 \\[2pt] 423&=1\cdot 241+182 \\[2pt] 241&=1\cdot 182+59 \\[2pt] 182&=3\cdot 59+5 \\[2pt] 59&=11\cdot 5+4 \\[2pt] 5&=1\cdot 4+1 \end{aligned}$$

So a bolt weighs 1 gram, and the first bag holds 423 of them. The arithmetic is right. But you can feel through the bag that there are about seven.

**What went wrong.** The scale rounds to whole grams, and it is not perfect either. Say that each number may be wrong by 1. Euclid asks *exact* questions, and the numbers are not exact. How much of the error is in each line? The three-column table tells it. A line x · 664 + y · 423 may be wrong by as many grams as x and y have together, without their signs:

| rest | · 664 | · 423 | wrong by |
| --- | --- | --- | --- |
| 241 | 1 | −1 | 2 |
| 182 | −1 | 2 | 3 |
| 59 | 2 | −3 | 5 |
| 5 | −7 | 11 | 18 |

The rests get smaller, and their errors get *larger*. The 59 is still a real number, give or take 5. The 5 may be wrong by 18. It is not a weight at all, it is noise.

{% include figure.html name="dv-bags" caption="The remainders and what they may be wrong by. From the sixth bar on, one divides noise by noise." %}

**How to notice.** Two signs. The answer is just the last digit of the scale. Whoever measures in grams gets "1 gram", and with a finer scale it would be 0.1 gram. *When a result depends on the instrument and not on the thing, it is not about the thing.* And the result does not fit what one knows without measuring: seven bolts, not four hundred.

**The right way.** Stop as soon as a rest is no longer clearly larger than its error. The last good one is 59 ± 5. So a bolt weighs *about* 59 grams, somewhere between 54 and 64, and that is enough to count. The first bag holds between 423/64 = 6.6 and 423/54 = 7.8 bolts, so it holds 7. Then a bolt weighs 423/7 = 60.4 grams, and the second bag holds 664/60.4 = 11.0 of them. Once the counts are known, use both weights together:

$$\frac{423+664}{7+11}=\frac{1087}{18}=60.4\text{ grams}$$

The third bag has not been used yet, so it is the test. 966/60.4 = 15.99. **Sixteen bolts, each 60.4 grams.**

One doubt remains. If the bolts weighed 30.2 grams and the bags held 14, 22 and 32, the scale would show the same. *A common measure tells you the largest piece that fits. The true piece may be a half or a third of it.* Here the fingers decide.

**Close.** Exact methods want exact numbers. Euclid's algorithm is still the right tool for measured numbers, if you carry the error along and stop in time. In 1909 and the years after, Robert Millikan found the charge of the electron in the same way: many drops of oil, each with a charge that is a multiple of one smallest portion, and nobody can look inside.

## What people get wrong

**1. "I see no common factor, so there is none."** 221 and 247 look like strangers, and both are multiples of 13. *How to notice:* you have looked, not calculated. Three lines of Euclid (247 = 221 + 26, 221 = 8 · 26 + 13, 26 = 2 · 13) settle it.

**2. Splitting into primes to find the gcd.** It works for school numbers and becomes hopeless with ten digits. *How to notice:* you are looking for factors although nobody asked for them.

**3. "Relatively prime" means that both are prime.** 8 and 9 are relatively prime, and neither is a prime. It is a statement about a *pair*, not about the numbers. For three numbers there are even two versions: 6, 10 and 15 have no common divisor, but each two of them have one. *How to notice:* you cannot say between which two numbers the statement holds.

**4. Losing a negative remainder.** −7 divided by 3 is not −2 with the rest −1, if the rest must lie between 0 and 2. It is −3 with the rest 2. Programming languages do not agree on this. *How to notice:* a remainder below zero, or a clock that shows −1 o'clock.

**5. "They meet again after the product."** Two lamps that flash every 48 and every 18 seconds meet after 144 seconds, not only after 864. *How to notice:* the two numbers have a common divisor. The product is right only without one.

**6. Forgetting that a number of things cannot be negative.** 7x + 5y = 23 can be solved in whole numbers, for instance with (4, −1). With seven-packs and five-packs of eggs you cannot buy 23. *How to notice:* ask what a negative x would mean. On a balance it is fine. In a shop it is not.

**7. Feeding measured numbers into an exact method.** See Example 3. *How to notice:* the answer is the last digit of your instrument.

## Your turn

Thirteen problems. The first five train the hand, the next five take you out into the world, and the last three ask for more.

### Warm-up

**1.** Find the greatest common divisor with Euclid's algorithm.

- (a) 126 and 90
- (b) 1,485 and 1,001
- (c) 2,021 and 1,763. Then split both numbers into factors, with the help of your result.
- (d) n and n + 1, for any whole number n > 0. And n and n + 2?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 126 = 1 · 90 + 36, 90 = 2 · 36 + 18, 36 = 2 · 18. So **18**.

(b) 1,485 = 1,001 + 484, 1,001 = 2 · 484 + 33, 484 = 14 · 33 + 22, 33 = 22 + 11, 22 = 2 · 11. So **11**.

(c) 2,021 = 1,763 + 258, 1,763 = 6 · 258 + 215, 258 = 215 + 43, 215 = 5 · 43. So **43**. Divide by it: 2,021 = 43 · 47 and 1,763 = 43 · 41.

(d) n + 1 = 1 · n + 1, so the stick is **1**: neighbours never share a divisor. For n and n + 2 the first remainder is 2, so the stick divides 2. It is **2** if n is even, and **1** if n is odd.

**Check.** In (b): 1,485 = 11 · 135 and 1,001 = 11 · 91, and 135 = 3 · 3 · 3 · 5 and 91 = 7 · 13 share nothing ✓.

**Answer:** (a) 18. (b) 11. (c) 43; 43 · 47 and 43 · 41. (d) 1; 2 for even n, 1 for odd n.

</details>

**2.** Make it from the two numbers.

- (a) Lesson 18.4 had one nail worth 35 and, with a trick, loops worth 6. Find x and y with 35x + 6y = 1.
- (b) Write 18 as x · 126 + y · 90.
- (c) Find x and y with 37x + 23y = 1.
- (d) Find all pairs of whole numbers that are *not negative* with 37x + 23y = 100, and all with 37x + 23y = 166.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 35 = 5 · 6 + 5 and 6 = 5 + 1. So 1 = 6 − 5 = 6 − (35 − 5 · 6) = **6 · 6 − 1 · 35**.

(b) 18 = 90 − 2 · 36 = 90 − 2 · (126 − 90) = **3 · 90 − 2 · 126**.

(c) The remainders are 14, 9, 5, 4, 1. With the three columns: 14 = (1, −1), 9 = (−1, 2), 5 = (2, −3), 4 = (−3, 5), 1 = (5, −8). So **5 · 37 − 8 · 23 = 1**.

(d) For 100: one solution is x = 500, y = −800. All others have x = 500 − 23k. The smallest x that is not negative is 500 − 21 · 23 = 17, and 17 · 37 = 629 is already more than 100. So y would be negative: **none**. For 166: x = 830 − 36 · 23 = 2, and y = (166 − 74)/23 = 4. The next x is 25, too large. So **only (2, 4)**.

**Check.** 6 · 6 = 36 and 36 − 35 = 1 ✓. 270 − 252 = 18 ✓. 185 − 184 = 1 ✓. 74 + 92 = 166 ✓.

**Answer:** (a) x = −1, y = 6. (b) x = −2, y = 3. (c) x = 5, y = −8. (d) none; only (2, 4).

</details>

**3.** Bricks.

- (a) Split 360 and 2,100 into primes. Read off the gcd and the lcm.
- (b) How many divisors has 360? *Hint:* a divisor is a choice of bricks.
- (c) Is 1,009 a prime? Is 1,007? Which divisors do you have to try, and why no others?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 360 = 2³ · 3² · 5 and 2,100 = 2² · 3 · 5² · 7. Of each prime take the smaller number of copies: 2² · 3 · 5 = **60**. Take the larger number: 2³ · 3² · 5² · 7 = **12,600**.

(b) A divisor takes 0, 1, 2 or 3 twos, 0, 1 or 2 threes, and 0 or 1 five. That makes 4 · 3 · 2 = **24**. (Two different choices give two different divisors, because the bricks are unique.)

(c) If n = a · b, one of the two is at most √n. Here √1,009 = 31.8. So try the primes 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31. None divides 1,009, so it **is a prime**. For 1,007 the test succeeds at 19: 1,007 = 19 · 53, **no prime**.

**Check.** 60 · 12,600 = 756,000 = 360 · 2,100 ✓.

**Answer:** (a) gcd 60, lcm 12,600. (b) 24. (c) 1,009 is a prime, 1,007 = 19 · 53 is not; the primes up to 31 are enough.

</details>

**4.** True or false? Give a reason for what is true, and a counterexample for what is false. All letters are whole numbers larger than 0.

- (a) If d divides a and b, then d divides 5a − 3b.
- (b) If d divides ab, then d divides a or b.
- (c) If a divides bc and gcd(a, b) = 1, then a divides c.
- (d) If a divides c and b divides c, then ab divides c.
- (e) gcd(2a, 2b) = 2 · gcd(a, b).

<details class="check" markdown="1">
<summary>Solution</summary>

(a) **True.** a = dm and b = dn, so 5a − 3b = d(5m − 3n).

(b) **False.** 6 divides 4 · 9 = 36 and neither of the two. It is true if d is a prime.

(c) **True.** Make 1 = xa + yb and multiply by c: c = xac + y(bc). Both parts are divisible by a. This is the proof for primes again, and it never used that a is a prime. It only used the 1.

(d) **False.** 4 and 6 both divide 12, and 24 does not. It is true if gcd(a, b) = 1. In general lcm(a, b) divides c.

(e) **True.** Everything that 2a and 2b can make is twice something that a and b can make. So the smallest positive one is twice as large too.

**Check.** (e) with 9 and 6: gcd(18, 12) = 6 = 2 · 3 ✓.

**Answer:** (a) true. (b) false, 6 divides 4 · 9. (c) true. (d) false, 4 and 6 in 12. (e) true.

</details>

**5.** Four lines from exercise books. Each contains a mistake. Find it and repair it.

- (a) "gcd(0, 12) = 0, because 0 is contained in everything."
- (b) "−17 divided by 5 is −3, remainder −2."
- (c) "lcm(4, 6, 10) = 4 · 6 · 10/gcd(4, 6, 10) = 240/2 = 120."
- (d) "12x + 18y = 100 has a solution in whole numbers, because all three numbers are even."

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Every number divides 0, since 0 = 0 · d. So the common divisors of 0 and 12 are those of 12, and the greatest is **12**.

(b) The remainder must lie between 0 and 4. −17 = −4 · 5 + 3, so **−4, remainder 3**. The calculation in the exercise book is a true equation, only not a division with remainder.

(c) The formula holds for *two* numbers. For three go step by step: lcm(4, 6) = 12, and lcm(12, 10) = **60**.

(d) That all are divisible by 2 is necessary and not enough. gcd(12, 18) = 6, and 6 does not divide 100. **No solution.**

**Check.** 60/4 = 15, 60/6 = 10, 60/10 = 6 ✓.

**Answer:** (a) 12. (b) −4, remainder 3. (c) 60. (d) no solution, because 6 does not divide 100.

</details>

### In the wild

**6.** *Either foot.* Xan practises and can now lock the legs with the left *or* the right foot in front. So the wheel can also stop half a turn of the crank later.

- (a) With 48 and 18: how many spots does the tyre get now?
- (b) With 49 and 18?
- (c) Find a rule. When does it pay to learn the other foot?
- (d) A shop offers for the front 44, 45, 46, 47, 48 and for the back 15, 16, 17, 18. Xan wants a gear ratio between 2.7 and 3.0, and as many spots as possible with either foot. Which pairs are best?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Where can it stop" is the question which numbers can be reached. Only the step has changed.

(a) Half a turn moves the chain by 24 teeth. gcd(24, 18) = 6, so there are 18/6 = **3 spots**, as before. The other foot hits the same places.

(b) Half a turn is 24.5 teeth. To stay with whole numbers count in half teeth: the step is 49 and the wheel has 36. gcd(49, 36) = 1, so there are **36 spots**, twice as many.

(c) In half teeth: spots = 2b/gcd(f, 2b), with f teeth in front and b at the back. Compare with b/gcd(f, b). Shorten the fraction f/b as far as possible: f = d · p and b = d · q, where d is the gcd and p and q share nothing. Then gcd(f, 2b) is d times gcd(p, 2q), and the only thing that p can share with 2q is the 2. If its top is *odd*, the number of spots doubles. If it is *even*, nothing changes. For 48/18 = 8/3 the 8 is even.

(d) Ratios between 2.7 and 3.0: 44/15 = 2.93, 44/16 = 2.75, 45/16 = 2.81, 46/16 = 2.88, 46/17 = 2.71, 47/16 = 2.94, 47/17 = 2.76, 48/17 = 2.82. (45/15 and 48/16 are exactly 3.) Spots with either foot: 15, 8, 32, 16, 17, 32, 34, 17. The best is **47 and 17 with 34 spots**, and 45/16 and 47/16 follow with 32.

**Check.** An odd prime in front, such as 47, shares nothing with any cog at the back, and it is odd. So it is always the best choice for the tyre.

**Answer:** (a) 3. (b) 36. (c) it doubles the number exactly when the shortened fraction has an odd top. (d) 47/17 with 34 spots, then 45/16 and 47/16 with 32.

</details>

**7.** *A floor of small squares.* A bathroom floor is 2,520 by 3,120 millimetres. Zeph wants to cover it with square tiles, all of the same size and none cut.

- (a) How large can the tiles be, if they touch each other?
- (b) In truth there is a joint of 5 mm between two neighbouring tiles (none at the walls). How large can they be now?
- (c) Zeph tries other joints, from 1 to 10 mm. What happens?
- (d) The tile layer laughs: "Take tiles of 115 mm." How is that possible?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A length that fits both sides without a rest: a common divisor. The joint only changes the numbers.

(a) 3,120 = 2,520 + 600, 2,520 = 4 · 600 + 120, 600 = 5 · 120. So **120 mm**, 21 by 26 tiles.

(b) n tiles and n − 1 joints: nt + 5(n − 1) = 2,520, so n(t + 5) = 2,525. For the other side it is 3,125. Tile plus joint must divide both. gcd(2,525, 3,125) = gcd(2,525, 600) = 25. So tile plus joint is at most 25, and the tile **20 mm**. That is a mosaic of 101 · 125 = 12,625 little stones.

(c) With a joint of j the stick is gcd(2,520 + j, 600), because the difference of the two sides is always 600. For j = 1, 2, 3, 4 it is 1, 2, 3, 4, and nothing is left for the tile. For 6, 8 and 10 it is the same, and for 7 and 9 the stick is even smaller than the joint. **Only j = 5 works at all.**

(d) The joints need not be exactly alike in both directions. 21 tiles of 115 make 2,415, and 105 mm are left for 20 joints: **5.25 mm** each. In the other direction 26 tiles make 2,990, and 130 mm are left for 25 joints: **5.2 mm**. Nobody sees a twentieth of a millimetre.

**Check.** 20 mm with 5 mm: 101 · 20 + 100 · 5 = 2,520 ✓ and 125 · 20 + 124 · 5 = 3,120 ✓.

**Answer:** (a) 120 mm. (b) 20 mm. (c) no tile fits except for j = 5. (d) joints of 5.25 mm in one direction and 5.2 mm in the other. An exact equation says no, and a quarter of a millimetre of freedom says yes. Ask which of your numbers are really fixed.

</details>

**8.** *Four walls.* In line dancing a sequence of steps is repeated again and again, and after each round everybody faces the next wall, a quarter turn further. Hollis teaches a dance of 48 counts. The music has phrases of 32 counts. At the start a phrase begins, the dance begins, and all face the front.

- (a) After how many counts do the dance and a phrase begin together again?
- (b) After how many counts do all three things come together: phrase, dance and front wall?
- (c) Answer both for a dance of 40 counts.
- (d) The song has 112 counts a minute and lasts 3 minutes and 20 seconds. How often after the start does the big moment of (b) happen, for each of the two dances?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "When do they meet again" asks for the least common multiple.

(a) gcd(48, 32) = 16, so lcm = 48 · 32/16 = **96**: two rounds of the dance, three phrases.

(b) The front wall comes back after four rounds, that is 192 counts. lcm(192, 32) = **192**, because 32 divides 192.

(c) gcd(40, 32) = 8, lcm = **160**: four rounds. And after four rounds one faces the front again. So all three come together after **160** as well.

(d) The song has 112 · 3⅓ = 373 counts. The multiples of 192 below that: 192. So **once**. The multiples of 160: 160 and 320. So **twice**. The dance that fits worse to the phrase has the big moment more often.

**Check.** 160/32 = 5 phrases ✓, 160/40 = 4 rounds ✓.

**Answer:** (a) 96. (b) 192. (c) 160 and 160. (d) once with 48 counts, twice with 40.

</details>

**9.** *The years of the cicadas.* In North America there are cicadas that live under the ground for 13 or for 17 years. Then all of one brood come out in the same summer. In 2024 a brood of 13 years and a brood of 17 years came out together.

- (a) There are several broods of each kind. When did *these same two* come out together before, and when will they do it again?
- (b) Suppose an enemy of the cicadas has a good year every p years. A brood comes out every n years. In what share of its summers does it meet a good year of the enemy, in the long run? (The two have met once.)
- (c) Work out this share for n = 12, 13, 14 and p = 2, 3, 4, 5, 6.
- (d) "So this is why the cicadas have chosen prime numbers." What does (c) show, and what does it not show?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two rhythms that meet: lcm for "when", gcd for "how often".

(a) lcm(13, 17) = 221. So **1803** and **2245**.

(b) They meet every lcm(n, p) = np/gcd(n, p) years. The brood comes every n years. So one summer in p/gcd(n, p) is a bad one: the share is **gcd(n, p)/p**.

(c)

| n | p = 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- |
| 12 | 1 | 1 | 1 | 1/5 | 1 |
| 13 | 1/2 | 1/3 | 1/4 | 1/5 | 1/6 |
| 14 | 1 | 1/3 | 1/2 | 1/5 | 1/3 |

(d) It shows that with n = 13 every share is as small as it can be, 1/p, while a brood of 12 years meets an enemy with p = 2, 3, 4 or 6 *every* time. That fits the story. It does not prove it. The table assumes that there was an enemy with such a rhythm for thousands of years. There are other stories for the same numbers, for example that broods with different periods would mix less often. *A calculation can show that an explanation is possible. Whether it is true must be looked up in nature.*

**Check.** For a prime n and p < n the gcd is always 1 ✓.

**Answer:** (a) 1803 and 2245. (b) gcd(n, p)/p. (c) see the table. (d) it shows that 13 avoids every short rhythm as well as possible, and it does not show that such an enemy existed.

</details>

**10.** *The fuse of the bakery.* In a bakery the cooler starts every 10 minutes and the compressor every 14 minutes. Each start takes a lot of current for a second. If both start in the same minute, the fuse blows and the ovens go out. This morning the cooler started at minute 0 and the compressor at minute 4.

- (a) When does the fuse blow for the first time, and how often after that?
- (b) The electrician sets the compressor to start at minute 3 instead. When does the fuse blow now?
- (c) Which starting minutes of the compressor are safe for ever?
- (d) Somebody replaces the compressor by one with a rhythm of 13 minutes. Is there a safe start?
- (e) What does the calculation leave out? What would you do besides?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Same minute means 10x = 14y + s, an equation in whole numbers with a given right side.

(a) 10x − 14y = 4, so 5x − 7y = 2. Try y = 0, 1, 2, … until 7y + 2 is divisible by 5: y = 4, x = 6. That is **minute 60**. After that every lcm(10, 14) = **70 minutes**.

(b) 10x − 14y = 3. The left side is always even. **Never.**

(c) gcd(10, 14) = 2. If s is even, there is a solution, and it comes within 70 minutes. If s is odd, there is none. So **all odd minutes**.

(d) gcd(10, 13) = 1, so each s can be reached. **No.** Whatever the start, the two meet every 130 minutes. Elsewhere the stick 1 is good news, because everything can be reached. Here it is bad news, for the same reason.

(e) Real clocks run a little fast or slow. After some weeks the odd minute has become an even one. So one couples both machines to *one* clock, or lets one of them wait as long as the other is starting.

{% include figure.html name="dv-fuse" caption="With a start at minute 3 the lower ticks are all at odd minutes and the upper ones at even minutes." %}

**Check.** Minute 60 = 14 · 4 + 4 ✓.

**Answer:** (a) at minute 60, then every 70 minutes. (b) never. (c) every odd minute. (d) no. (e) clocks drift, so couple the machines.

</details>

### Stretch

**11.** *What the shop cannot sell.* Lesson 5.5 had stamps of 3 and 5 cents, and from 8 cents on every amount could be put together. Now let a and b be any two numbers with gcd(a, b) = 1, and let only sums xa + yb with x ≥ 0 and y ≥ 0 count.

- (a) Show that every number n has exactly one representation n = xa + yb with 0 ≤ x < b (and y perhaps negative).
- (b) So when can n *not* be made? Which is the largest such number? Check it with 3 and 5.
- (c) How many numbers cannot be made for 3 and 5, and for 5 and 7? Guess a formula.
- (d) A bakery sells rolls in bags of 6, 9 and 20. Which is the largest number of rolls that one cannot buy?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Since the stick is 1, there is a representation with some x. Adding b to x and taking a from y changes nothing. So x can be moved in steps of b until it lies between 0 and b − 1. That is possible in exactly one way.

(b) With this x the y is as large as it can be. So n cannot be made exactly when this y is negative. The largest such n takes the largest x and the largest negative y: x = b − 1 and y = −1. That is (b − 1)a − b = **ab − a − b**. For 3 and 5: 15 − 8 = **7** ✓, so from 8 on everything works.

(c) For 3 and 5: 1, 2, 4, 7, so **4**. For 5 and 7: 1, 2, 3, 4, 6, 8, 9, 11, 13, 16, 18, 23, so **12**. That is **(a − 1)(b − 1)/2**: 2 · 4/2 = 4 and 4 · 6/2 = 12. It is half of all numbers from 0 to ab − a − b. (The reason: write n = xa + yb as in (a). Then ab − a − b − n = (b − 1 − x)a + (−1 − y)b, and b − 1 − x also lies between 0 and b − 1. Of the two numbers y and −1 − y exactly one is negative. So of the pair n and ab − a − b − n exactly one can be made.)

(d) With 6 and 9 alone one gets the multiples of 3 from 6 on. One bag of 20 gives the numbers with the rest 2 (divided by 3) from 26 on, and 20 itself. Two bags give those with the rest 1 from 46 on, and 40. So the largest gaps are: rest 0: 3, rest 2: 23, rest 1: 43. The largest is **43**.

**Check.** 44 = 20 + 4 · 6 ✓, 45 = 5 · 9 ✓, 46 = 40 + 6 ✓, 47 = 20 + 27 ✓, 48 = 8 · 6 ✓, 49 = 40 + 9 ✓. From here on add sixes.

**Answer:** (a) move x in steps of b. (b) exactly when y < 0; the largest is ab − a − b, and for 3 and 5 it is 7. (c) 4 and 12, (a − 1)(b − 1)/2. (d) 43.

</details>

**12.** *The slowest pair.* When does Euclid's algorithm take longest?

- (a) Each quotient is at least 1. Which numbers do you get if all are 1 except the last, which is 2? Begin with the remainders 0 and 1 and go upwards.
- (b) How many divisions do 21 and 13 need? Draw the rectangle.
- (c) Show: if n divisions are needed, the smaller number is at least $$F_{n+1}$$, where $$F_1=F_2=1$$, $$F_3=2$$ are the Fibonacci numbers of lesson 5.6.
- (d) They grow like $$\varphi^n$$ with φ = 1.618. So how many divisions are needed at most if the smaller number has D digits?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Upwards from 0 and 1 with the last quotient 2: 2 · 1 + 0 = 2, then 2 + 1 = 3, then 3 + 2 = 5, then 8, 13, 21, … Each number is the sum of the two before it: the **Fibonacci numbers**.

(b) 21 = 13 + 8, 13 = 8 + 5, 8 = 5 + 3, 5 = 3 + 2, 3 = 2 + 1, 2 = 2 · 1. **Six divisions.** From the rectangle only *one* square can be cut each time, until the very end.

{% include figure.html name="dv-golden" caption="21 by 13. The squares have the sides 13, 8, 5, 3, 2, 1 and 1." %}

(c) By induction. For n = 1 the smaller number is at least 1 = $$F_2$$. For n = 2 it is at least 2 = $$F_3$$, since with 1 one division is enough. If n divisions are needed for (a, b), then n − 1 are needed for (b, r) and n − 2 for the next pair (r, s). So r is at least $$F_n$$ and s at least $$F_{n-1}$$. And b = q · r + s is at least r + s, so at least $$F_n+F_{n-1}=F_{n+1}$$.

(d) $$F_{n+1}$$ is at least $$\varphi^{n-1}$$. For n = 1 both are 1, for n = 2 they are 2 and 1.618. From there on both obey the same rule, each number is the sum of the two before it (lesson 5.6: φ² = φ + 1), so the larger one stays the larger one. A number with D digits is smaller than $$10^D$$. So n − 1 < D/log₁₀ φ = 4.785 D. Gabriel Lamé proved in 1844 that **5 D** divisions always suffice. For 300 digits: at most 1,500, better than the 2,000 of Step 4.

**Check.** 21 and 13: D = 2, and 6 ≤ 10 ✓.

**Answer:** (a) the Fibonacci numbers. (b) six. (c) b ≥ r + s and induction. (d) fewer than 4.785 D + 1, so at most about five for each digit.

</details>

**13.** *A machine that shows the planets.* Around 1680 Christiaan Huygens built a clockwork in which the planets run round the Sun with their true speeds. According to his numbers the Earth goes round 77,708,431 times while Saturn does it 2,640,858 times. A wheel with 77 million teeth cannot be made. He needed two small numbers with nearly the same ratio.

- (a) Run Euclid's algorithm on the two numbers for five steps and note the quotients.
- (b) Stop after each step and pretend that the remainder is 0. Which fractions do you get?
- (c) Huygens took 206 teeth and 7 teeth. By how many degrees is Saturn's pointer wrong after 100 years?
- (d) Why are these fractions so good? *Hint:* in the three-column table the lines are (1, −29), (−2, 59), (5, −147), (−7, 206). Calculate 59 · 5 − 147 · 2 and 147 · 7 − 206 · 5.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 77,708,431 = **29** · 2,640,858 + 1,123,549. Then 2,640,858 = **2** · 1,123,549 + 393,760. Then 1,123,549 = **2** · 393,760 + 336,029. Then 393,760 = **1** · 336,029 + 57,731. Then 336,029 = **5** · 57,731 + 47,374.

(b) If the first remainder were 0, the ratio would be 29. With one more step: 29 + 1/2 = 59/2. Then 29 + 1/(2 + 1/2) = 29 + 2/5 = 147/5. Then 29 + 1/(2 + 1/(2 + 1/1)) = 29 + 3/7 = **206/7**. Then 1177/40. A fraction of this form is called a **continued fraction**.

(c) In 100 years the Earth's wheel makes 100 turns, and Saturn's pointer 100 · 7/206 = 3.39806. It should be 100 · 2,640,858/77,708,431 = 3.39842. The difference is 0.00036 turns, that is **0.13 degrees**.

(d) 59 · 5 − 147 · 2 = 295 − 294 = 1, and 147 · 7 − 206 · 5 = 1,029 − 1,030 = −1. So neighbours differ by exactly 1 over the product of their bottoms: 206/7 − 147/5 = 1/35. The true value always lies *between* two neighbours. The table shows why. Call the two large numbers A and B. The line (5, −147) says that 5A − 147B is a rest, so it is positive, and A/B is larger than 147/5. The line (−7, 206) says that 206B − 7A is positive, so A/B is smaller than 206/7. The signs change from line to line, and so does the side. So 206/7 is wrong by less than 1/(7 · 40) = 0.0036. An ordinary fraction with the bottom 7 would only promise 1/14 = 0.07.

**Check.** 206/7 = 29.42857 and the true ratio is 29.42545. The error is 0.0031, less than 0.0036 ✓.

**Answer:** (a) 29, 2, 2, 1, 5. (b) 29, 59/2, 147/5, 206/7, 1177/40. (c) 0.13 degrees. (d) neighbours differ only by 1 over the product of their bottoms, and the truth lies between them.

</details>

## In a paper

Godfried Toussaint, "The Euclidean Algorithm Generates Traditional Musical Rhythms", Proceedings of BRIDGES: Mathematical Connections in Art, Music and Science, Banff 2005, pages 47–56.

**The task.** In a particle accelerator a gate is to open 5 times within 13 short intervals of time, and the 5 openings should be spread as evenly as possible. 13 is not divisible by 5, so it cannot be done perfectly. Eric Bjorklund wrote a method for it in 2003. Toussaint, who worked on drum patterns, looked at the results and knew them: people all over the world have been clapping them for centuries. His first sentence asks

> What do African rhythms, spallation neutron source (SNS) accelerators in nuclear physics, string theory (stringology) in computer science, and an ancient algorithm described by Euclid have in common?

**The idea.** Write an x for a stroke and a dot for a rest. Begin with all strokes in front and all rests behind. That is as uneven as can be. Now put one rest behind each stroke, as long as they last. What is left over forms a second kind of piece. Then put the leftover pieces behind the others, as long as *they* last, and so on. The process stops when at most one piece is left over.

**Count along.** Here are 5 strokes on 13 places. In every line there are only two kinds of pieces:

| in front | left over |
| --- | --- |
| 5 pieces x | 8 pieces · |
| 5 pieces x· | 3 pieces · |
| 3 pieces x·· | 2 pieces x· |
| 2 pieces x··x· | 1 piece x·· |

Do not look at the drum. Look at the *numbers of pieces*: 8, 5, 3, 2, 1. Those are the numbers in Euclid's algorithm for 8 and 5. Every time the smaller number is taken away from the larger one. The result is x · · x · x · · x · x · · with the distances 3, 2, 3, 2, 3. Toussaint calls it E(5,13).

{% include figure.html name="dv-rhythm" caption="Rhythms on a circle, clockwise from the top. The first is the Cuban tresillo, the second the cinquillo." %}

**Work it.**

- (a) Find E(5,8) with the method, with a table like the one above. (Now there are fewer rests than strokes. The method does not mind.)
- (b) Find E(4,12). Where do you see the greatest common divisor?
- (c) The distances in E(5,13) are only twos and threes. How many of each must there be, and why, if only these two numbers occur?
- (d) A quick way: stroke number i on place ⌊13i/5⌋, for i = 0, 1, 2, 3, 4. Compare with E(5,13).
- (e) On its fifth page the paper prints E(5,16) = [x . . x . . x . . x . . x . . . .] and gives the distances as 33334. Check both.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Five x and three dots. One dot behind each of the first three: x·, x·, x· / x, x. Then the two leftover x: x·x, x·x / x·. One piece is left, stop. **x · x x · x x ·** with the distances 2, 1, 2, 1, 2. The numbers of pieces are 5, 3, 2, 1.

(b) Four x and eight dots: x·, x·, x·, x· / ·, ·, ·, ·. Then x··, x··, x··, x··, and nothing is left. **x · · x · · x · · x · ·**. The gcd of 4 and 12 is 4, and it is the number of times that the pattern repeats itself. In general E(k, n) consists of gcd(k, n) equal parts. That is why the paper looks at pairs that are relatively prime.

(c) The five distances add up to 13. Five twos make 10, and 3 are missing. So **three threes and two twos**: 13 = 2 · 5 + 3 is a division with remainder, and the remainder counts the longer distances.

(d) ⌊0⌋, ⌊2.6⌋, ⌊5.2⌋, ⌊7.8⌋, ⌊10.4⌋: places **0, 2, 5, 7, 10** with the distances 2, 3, 2, 3, 3. Begin E(5,13) at its second stroke: 2, 3, 2, 3, 3. It is **the same rhythm with another beginning**.

(e) Count the places: 5 strokes and 12 dots, that is **17 and not 16**. The distances 3 + 3 + 3 + 3 + 4 = 16 are right, so there is a dot too many at the end. The same slip stands again on the seventh page. The Bossa Nova rhythm in the next line of the paper has 16 places and is right.

**Check.** In (a): 2 + 1 + 2 + 1 + 2 = 8 ✓.

**Answer:** (a) x·xx·xx·, distances 2, 1, 2, 1, 2. (b) x··x··x··x··, four equal parts. (c) three threes, two twos. (d) the same rhythm, begun at the second stroke. (e) the distances are right, the pattern has one dot too many.

</details>

**What came out.** The paper lists more than twenty such patterns with the places where they are played: the tresillo E(3,8) from Cuba, E(2,5) from Persia in the thirteenth century, E(7,12) from West Africa, E(4,9) from Turkey. In a longer paper ("The Distance Geometry of Music", 2007) Toussaint and seven others proved what the word "evenly" promises. Put the strokes on a circle and add up the straight distances between all pairs of them: the Euclidean rhythms have the largest sum, and no others have it. Many drum machines now have a "Euclidean" setting with two knobs, one for k and one for n.

**Read closely.** Three things.

*A sentence that gives the wrong answer.* On the second page Euclid's algorithm runs for 8 and 5 until "2 divides into 3 once with a remainder of 1". The next sentence says: "Finally, 2 divides into 2 once with a remainder of 0." By the rule of Step 3 the last divisor would then be the answer, 2. It ought to say that *1 divides into 2 twice*. In the equation 2 = (1)(2) + 0 below it the two factors are exchanged, and so nobody sees it. The result, "therefore 1", is right.

*What the paper shows and what it does not.* That Bjorklund's method "has the same structure" as Euclid's is called clear, and with the numbers of pieces it *is* clear. That the result is spread "as evenly as possible" is said in the abstract, and not proved. It is not even defined what it means. The longer paper does both.

*A list of hits.* The list shows rhythms that are Euclidean *and* are played somewhere. It does not say how many famous rhythms are not Euclidean. One of them is printed in the paper itself, the *clave Son*, "x . . x . . x . . . x . x . . ." with the distances 3, 3, 4, 2, 4. An even spread of 5 strokes on 16 places would have only threes and one four. *A collection of examples that fit says that the idea works often. How often, you learn only if somebody counts the others as well.*

**Four things for a reader.**

- When a method seems to do something mysterious, count the pieces instead of following each one.
- If a sentence and an equation say the same thing, check them against each other. A slip rarely sits in both.
- Count printed patterns. Nobody proofreads dots.
- Ask of every list of examples what would have been left off it.

## In code

Optional. Nothing later depends on it.

The first function is the table with three columns from Step 5. It is applied to the pairs of this lesson and to two numbers with 300 digits. The second one is Bjorklund's method and prints the pieces.

```python
def euclid(a, b):
    """The gcd d, with d = x * a + y * b, and the number of divisions."""
    row, new, steps = (a, 1, 0), (b, 0, 1), 0
    while new[0]:
        q = row[0] // new[0]
        row, new = new, tuple(s - q * t for s, t in zip(row, new))
        steps += 1
    return (*row, steps)


def rhythm(strokes, places):
    """Bjorklund's method: put the leftover pieces behind the others."""
    front, rest = ["x"] * strokes, ["."] * (places - strokes)
    first = True
    while rest and (first or len(rest) > 1):
        n, first = min(len(front), len(rest)), False
        joined = [front[i] + rest[i] for i in range(n)]
        front, rest = joined, front[n:] or rest[n:]
        print("  ", " ".join(front + rest))
    return "".join(front + rest)


if __name__ == "__main__":
    print("     a     b   gcd     x     y  steps")
    for a, b in ((48, 18), (49, 18), (171, 64), (10403, 9991), (664, 423)):
        print(("{:6d}" * 5 + "{:7d}").format(a, b, *euclid(a, b)))
    a, b = 3**628, 7**354
    d, x, y, steps = euclid(a, b)
    print()
    print(len(str(a)), "and", len(str(b)), "digits: gcd", d, "after", steps)
    print("x has", len(str(abs(x))), "digits; test:", x * a + y * b)
    for strokes, places in ((5, 13), (5, 16)):
        print()
        print(strokes, "strokes on", places, "places")
        rhythm(strokes, places)
```

It prints:

```text
     a     b   gcd     x     y  steps
    48    18     6    -1     3      3
    49    18     1     7   -19      6
   171    64     1     3    -8      4
 10403  9991   103   -24    25      3
   664   423     1   -86   135      7

300 and 300 digits: gcd 1 after 596
x has 299 digits; test: 1

5 strokes on 13 places
   x. x. x. x. x. . . .
   x.. x.. x.. x. x.
   x..x. x..x. x..

5 strokes on 16 places
   x. x. x. x. x. . . . . . .
   x.. x.. x.. x.. x.. .
```

For two numbers with 300 digits 596 divisions were enough. The promise of Step 4 was at most 2,000, and that of Problem 12 at most 1,500. The line below it is the proof that nothing went wrong: x and y are numbers with about 300 digits, and x · a + y · b makes exactly 1. *Whoever gives you x and y together with the gcd gives you a way to check it.* For a gcd d larger than 1 the check has two parts: x · a + y · b must make d, *and* d must divide both numbers. (12 = 6 · 18 − 2 · 48 is true, and 12 is still not the gcd of 48 and 18.)

**Your turn.** Take two numbers at random. How often are they relatively prime? Try it with numbers up to 10, 1,000, a million and a million million. How does the number of divisions grow? And why might the share settle down at 6/π²? That is Euler's sum 1 + 1/4 + 1/9 + … = π²/6 from [Paper Lab 11](/math/series-and-approximation/paper-lab/), turned upside down.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
import math
import random

dice = random.Random(19)
for top in (10, 1000, 10**6, 10**12):
    pairs = [[dice.randint(1, top) for _ in range(2)] for _ in range(50000)]
    found = [euclid(max(p), min(p)) for p in pairs]
    share = sum(row[0] == 1 for row in found) / len(found)
    steps = sum(row[3] for row in found) / len(found)
    print(f"up to {top:<14d} gcd 1: {share:.3f}   steps: {steps:5.2f}")
print(f"6 / pi^2 = {6 / math.pi**2:.3f}")
```

It prints:

```text
up to 10             gcd 1: 0.631   steps:  1.76
up to 1000           gcd 1: 0.606   steps:  5.39
up to 1000000        gcd 1: 0.605   steps: 11.20
up to 1000000000000  gcd 1: 0.609   steps: 22.82
6 / pi^2 = 0.608
```

About 61 pairs in 100 are relatively prime, and the size of the numbers hardly matters. The reason: both numbers are divisible by 2 with the chance 1/4, by 3 with the chance 1/9, by p with the chance 1/p². To be relatively prime they must escape every prime, so the share is the product of all 1 − 1/p². Turn it over. Each factor 1/(1 − 1/p²) is a geometric series 1 + 1/p² + 1/p⁴ + …, and if you multiply all these series, unique factorisation gives you each 1/n² exactly once. So the product is 1 + 1/4 + 1/9 + 1/16 + … = π²/6. Euler saw this in 1737. A question about divisors is answered by a circle.

The number of divisions grows by about 11.6 whenever the number of digits grows by 6. That is a straight line against the digits, 1.94 divisions for each, less than half of the worst case.

</details>
