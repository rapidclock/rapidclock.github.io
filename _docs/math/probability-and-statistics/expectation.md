---
title: "Expectation"
description: "A washing machine costs 600, and at the till you are offered protection for 90. What is it worth? You learn to put one number on something that may or may not happen, and why this number has a property that no other has: it can be added up, whatever hangs together with whatever. So you can count on the average what you could never list. You find the cheapest order in which to look for a fault, the number of tickets that brings the most money, the time until an album is full, and the flaw in a system that nearly always wins. In the paper a list with random shortcuts replaces a clever tree, and its analysis fits into three lines."
level: Beginner
time: 4 h
math: true
prereqs:
  - /math/probability-and-statistics/random-variables-and-their-distributions/
  - /math/advanced-algebra/infinite-geometric-series/
next:
  - /math/probability-and-statistics/variance-and-covariance/
---

## The problem

You buy a washing machine for 600. At the till they ask: "Would you like five years of protection with it? It is only 90." If the machine breaks down in that time, the repair costs you nothing.

You think of a flooded kitchen, and you hesitate. The sales assistant waits.

What would you have to know? How often such a machine breaks, and what a repair costs. Say that one machine in eight breaks within five years, and that a repair costs 240 on the average. But this still does not tell you what will happen to *yours*. Either it breaks or it does not.

**What is the protection worth, then?**

Change sides. Go behind the till. The shop does not sell one protection, but a thousand of them. It takes in 90,000. About 125 machines break, and that costs 30,000. For each customer the shop pays 30.

So that is the number. *For something that costs 30 on the average you are asked to pay 90.* It is not a number about your machine. It is a number about the whole list of what can happen, and each possibility stands in it with its weight.

## Building the idea

### Step 1: The average before anything has happened

At a fair there is a wheel with 20 fields. Ten of them pay nothing, five pay 2, four pay 5, and one pays 20. A turn costs 3. Should you play?

Think of 1,000 turns. About 500 bring nothing, 250 bring 2, 200 bring 5, and 50 bring 20. Add up what comes in, and divide by 1,000:

$$\frac{500\cdot0 + 250\cdot2 + 200\cdot5 + 50\cdot20}{1000} = 2.50$$

The thousand falls out. What remains is *each value times its probability*:

$$0\cdot\tfrac{10}{20} + 2\cdot\tfrac{5}{20} + 5\cdot\tfrac{4}{20} + 20\cdot\tfrac{1}{20} = 2.50$$

This is called the **expected value** of the random variable, or its **expectation**. One writes

$$E(X) = \sum_x x\cdot P(X = x)$$

and often the letter μ for it. You pay 3 for a turn that is worth 2.50. The owner of the wheel lives on the difference.

If you put the weights on a beam, each at its value, then the expected value is the point where the beam balances. You know it from [centres of mass](/math/multivariable-calculus/double-and-triple-integrals/). A small weight far out can hold up a large one that is near.

{% include figure.html name="ev-beam" caption="The wheel as weights on a beam. The large block at 0 is held up by the small one at 20, because it is so far away. The support is at 2.5." %}

The name is unlucky. *You should not expect the expected value.* The wheel never pays 2.50. A die has the expected value 3.5, and no side shows that. It is the average of very many repetitions, or the fair price of one.

### Step 2: When money hangs on the number

Back to the minibus from the last lesson. It has 8 seats, and each guest comes with the chance 0.8. A ticket costs 20. Whoever has a ticket and finds no seat is taken to the castle by taxi, and that costs the company 70. How many tickets should be sold?

The manager puts in the average: with 10 tickets 8 guests come, everybody has a seat, and the income is 200. But you know the distribution. For each number of guests write down the *money*, and take the average of that:

$$E\bigl(g(X)\bigr) = \sum_x g(x)\cdot P(X = x)$$

With 10 tickets one guest too many comes with 0.2684, and two too many come with 0.1074. So the taxis cost on the average

$$70\cdot(1\cdot0.2684 + 2\cdot0.1074) = 33.8$$

and there remain 166.2, not 200. Now do this for every number of tickets:

| tickets | sales | taxis | income |
| --- | --- | --- | --- |
| 8 | 160 | 0 | 160.0 |
| 9 | 180 | 9.4 | 170.6 |
| 10 | 200 | 33.8 | 166.2 |
| 11 | 220 | 71.8 | 148.2 |

*Nine tickets are best.* The average guest number would have recommended 10.

The mistake has a general form. The manager computed $$g(E(X))$$, the money for the average day. What counts is $$E(g(X))$$, the average of the money. *In general these are different numbers. Only for a straight line g can you be sure that they agree.* On a day with too few guests nothing good happens that could make up for the taxis.

{% include viz.html type="function-plot" family="seats" %}

*Try it:* start with 0.8 and 70, the numbers of the bus. The bars are right, the dots belong to the manager who calculates with the average day. Then make the taxi cheaper, 30, and then very expensive, 200. How does the best number of tickets move? What does the manager say each time? Now go back to 70, and let the guests be more reliable, 0.95.

### Step 3: Averages can be added, always

Throw two dice. What is the expected value of the sum? You could go through all 36 throws. But the first die has 3.5, the second one has 3.5, and together that is 7.

$$E(X + Y) = E(X) + E(Y)$$

This looks harmless. Here is what is remarkable about it: *it holds even if X and Y hang together.* To multiply chances you needed independence. Here you need nothing.

Glue two dice together so that they always show the same. The sum is now 2, 4, 6 and so on up to 12, each with ⅙. Its distribution has changed completely. Its expected value is still 7. Glue them so that they always add up to 7, and it is again 7.

In the last lesson the ten tickets of the bus belonged to ten single people, or to five couples, or to one class. The danger was quite different each time. But on the average 8 people came each time. *Now you see why. Ten times 0.8 is 8, whoever holds hands with whom.*

A factor can be taken out too. E(3X) = 3E(X), and E(X + 5) = E(X) + 5. All of this together is called the linearity of the expected value. You know the word from [derivatives](/math/differential-calculus/powers-multiples-and-sums/).

### Step 4: Counting without a list

Now comes the best trick of this lesson. At a party there are n guests. Each brings a present, the presents are mixed, and everybody draws one. In [lesson 14.1](/math/probability-and-statistics/outcomes-events-and-the-rules-of-probability/) you worked hard for the chance that *nobody* draws their own. Now ask: *how many* draw their own, on the average?

The number X has a complicated distribution. Do not compute it. Give each guest a switch: $$X_i$$ is 1 if guest i draws their own present, and 0 if not. Such a variable is called an **indicator variable**. Its expected value is just a probability:

$$\begin{aligned} E(X_i) &= 1\cdot P(\text{own}) + 0\cdot P(\text{not own}) \\[4pt] &= P(\text{own}) = \frac1n \end{aligned}$$

The number of all who draw their own is the sum of the switches. So add up the expected values:

$$E(X) = \underbrace{\frac1n + \frac1n + \dots + \frac1n}_{n\text{ times}} = 1$$

*One guest, on the average. With 5 guests, and with 5,000.* The switches do hang together. If all the others have their own present, then so has the last one. For the sum of the expected values it does not matter.

Learn this move by heart. *You want to know how many. So ask for each single one how likely it is, and add.* With the binomial distribution it takes one line: n tries, each with p, so E(X) = np. There is no binomial coefficient in sight.

### Step 5: How long on the average?

A lamp in the corridor has a bad contact. Each time you press the switch, it goes on with the chance p = 0.2. How often do you have to press on the average?

Ask what the first press brings. One press it costs in any case. With the chance 1 − p nothing has happened, and you stand there as at the beginning, with the same expected value in front of you:

$$E(T) = 1 + (1-p)\,E(T)$$

Solve for E(T):

$$E(T) = \frac1p$$

So 5 times. *What succeeds once in five tries takes five tries on the average.* That sounds as if it went without saying. But notice: the most likely value is 1, and with $$0.8^5$$ = 0.33 you need more than five.

With this you can finally settle the [sticker album](/math/limits-and-continuity/mixed-practice/) of Stage 8. There are n different stickers. If k of them are still missing, each new packet brings a missing one with the chance k/n. So it takes n/k packets on the average until the next one. Then one fewer is missing. Add up the times:

$$E(T) = \frac nn + \frac n{n-1} + \dots + \frac n1$$

which is $$n\bigl(1 + \tfrac12 + \dots + \tfrac1n\bigr)$$. For a die, until all six numbers have come: 14.7 throws. The last sticker alone takes n packets. *The end is what makes collecting long.*

## Where the formula comes from

**Why averages can be added.** Go back to the list of all outcomes ω, each with its weight. (ω is the small Greek omega.) A random variable gives a number X(ω) to each outcome. Then the expected value is a sum over the *outcomes*:

$$E(X) = \sum_\omega X(\omega)\,P(\omega)$$

This is the same as before. If you collect the outcomes that have the same value x, their weights add up to P(X = x). And now the addition is nothing but sorting:

$$\begin{aligned} &E(X+Y) \\[4pt] &= \sum_\omega\bigl(X(\omega) + Y(\omega)\bigr)P(\omega) \\[4pt] &= \sum_\omega X(\omega)P(\omega) + \sum_\omega Y(\omega)P(\omega) \end{aligned}$$

Each outcome brings its X and its Y with it. Whether the two hang together is never asked. (If the list is endless, both sums must converge even when all signs are taken as plus. For numbers that are never negative that is no problem, at worst the answer is ∞.)

**E(g(X))** follows in the same way. Sum g(X(ω)) over all outcomes, and collect those with the same x.

**From the tail.** For a T with the values 0, 1, 2 and so on there is a second formula that is often shorter:

$$E(T) = P(T>0) + P(T>1) + \dots$$

*Reason:* if T is 3, then the three events "T > 0", "T > 1" and "T > 2" happen, and no others. So T is the sum of their indicators. For the lamp: $$1 + (1-p) + (1-p)^2 + \dots = \tfrac1p$$, a geometric series. The two ways agree. ✓ And the series settles something that Step 5 took for granted, namely that E(T) is a finite number at all. The equation there would be true with ∞ on both sides too. So the method of the first step says: *if* the average is finite, it is 1/p.

{% include figure.html name="ev-tail" caption="The expected value as an area. The bar for the value k lies across k columns. If you add up by rows, you get the value times its weight. If you add up by columns, you get the tails." %}

**Case by case.** If exactly one of the causes $$H_1, \dots, H_n$$ is true, then

$$E(X) = \sum_i P(H_i)\,E(X\mid H_i)$$

Here $$E(X\mid H_i)$$ is the average within the case $$H_i$$. That is the law of total probability, for averages. In Step 5 the cases were "first press works" and "first press does not".

**Products are different.** E(XY) = E(X) · E(Y) holds if X and Y are *independent*, because then P(X = x and Y = y) is a product, and the double sum falls into two factors. In general it is wrong. For a die with itself, E(X · X) = 91/6 = 15.2, and 3.5 · 3.5 = 12.25. The gap between the two is the subject of the next lesson.

**The Poisson distribution.** Its λ was introduced as "the average number". Is it that? In $$\sum k\,\tfrac{\lambda^k}{k!}e^{-\lambda}$$ cancel k against k!. What is left is $$\lambda\sum\tfrac{\lambda^{k-1}}{(k-1)!}e^{-\lambda} = \lambda$$. ✓

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Imagine 1,000 repetitions, add up what comes out, and divide by 1,000. When the question is "how many on the average", do not look for the distribution. Give every candidate a switch, ask for its probability, and add. When the question is "how long on the average", ask what the first step brings, and where you stand after it.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: In which order do you look for the fault?

**Asked.** The heating is cold. Experience says: in 50 of 100 cases it is the pump, in 30 the thermostat, in 20 the valve. To check and repair the pump takes 60 minutes, the thermostat 15, the valve 5. You go through them one after the other until the heating runs. Which order takes the least time on the average?

**Plan.** The time is a random variable, since it depends on where the fault lies. For one order: the first part is always done. The second one only if the fault was not in the first. The third one only if it was in neither. So each time is multiplied by the chance that you get that far. Then compare the six orders, and look for the rule behind the best one.

**Work.** *Most likely first:* pump, thermostat, valve.

$$60 + 0.5\cdot15 + 0.2\cdot5 = 68.5\text{ minutes}$$

*Quickest first:* valve, thermostat, pump.

$$5 + 0.8\cdot15 + 0.5\cdot60 = 47\text{ minutes}$$

The other four orders take 67, 58, 48.5 and 57.5 minutes. So begin with the valve, although it is the *least* likely cause.

Why? Compare two neighbours in an order, A before B. All the others are not touched by exchanging the two. Let s be the chance that you come as far as this pair. The parts have the chances $$p_A, p_B$$ and the times $$c_A, c_B$$.

- A first: $$s\,c_A + (s - p_A)\,c_B$$
- B first: $$s\,c_B + (s - p_B)\,c_A$$

The difference is $$p_B\,c_A - p_A\,c_B$$. So A should come first if $$p_A c_B > p_B c_A$$, that is if

$$\frac{p_A}{c_A} > \frac{p_B}{c_B}$$

*Sort by chance per minute.* Valve 0.2/5 = 0.040, thermostat 0.3/15 = 0.020, pump 0.5/60 = 0.008.

**Close.** If an order is not sorted in this way, then somewhere two neighbours stand wrongly, and exchanging them saves time. So the sorted order is the best of all, for 3 parts and for 30. The rule helps with every search: a bug in a program, a lost key, a reason for a stomach ache. *Do not ask only what is likely. Ask what is likely per effort.* And what the model leaves out: if two parts can be broken at the same time, or if checking the pump makes the valve easy to reach, then the chances and times change on the way.

### Example 2: Your move. Ten pairs of socks

You have 10 different pairs of socks. In the course of a year 4 single socks get lost, any 4 of the 20 with the same chance. How many complete pairs do you have left on the average?

- (a) Take one certain pair, the red one. How likely is it that both of its socks are still there?
- (b) How many complete pairs are left on the average?
- (c) What are the best and the worst case?
- (d) How many single socks without a partner are left on the average?
- (e) How many pairs are left on the average if 10 socks get lost?
- (f) Do the switches of the ten pairs hang together? Does it matter?

<details class="check" markdown="1">
<summary>Part (a): the red pair</summary>

The first red sock is among the 16 that remain with 16/20. Given that, the second one is among the other 15 of the remaining 19: 15/19. So 240/380 = 0.632.

</details>

<details class="check" markdown="1">
<summary>Part (b): all pairs</summary>

Ten switches, each with 0.632. So 6.32 pairs.

</details>

<details class="check" markdown="1">
<summary>Part (c): best and worst</summary>

If the four lost socks form two pairs, 8 pairs are left. If they come from four pairs, 6 are left. The average 6.32 lies close to the worst case. *Chance hardly ever takes the socks in pairs.*

</details>

<details class="check" markdown="1">
<summary>Part (d): the singles</summary>

16 socks are left. On the average 2 · 6.316 = 12.63 of them are in pairs. So 3.37 are single. (Linearity again: E(16 − 2X) = 16 − 2E(X).)

</details>

<details class="check" markdown="1">
<summary>Part (e): ten lost</summary>

For one pair: 10/20 · 9/19 = 0.237. So 2.37 pairs. Half of the socks are left, but only a quarter of the pairs.

</details>

<details class="check" markdown="1">
<summary>Part (f): do they hang together?</summary>

Yes. If the red pair is complete, the lost ones must come from the other pairs, and those have it a little harder. For the average it does not matter. For the *distribution* of the number it would, and that would be much more work.

</details>

### Example 3: Off the usual path. The system that nearly always wins

**Asked.** In a casino you stake 1 coin on red. If red comes, you win 1 coin. If not, you double: 2 coins, then 4, then 8, until red comes. Then you have won all the lost coins back, and 1 more. You bring 1,023 coins with you, enough for ten stakes, 1 + 2 + 4 + … + 512. Red comes with 18/37. Is this a good system?

**The wrong turn.** "I lose only if red stays away ten times in a row. That has the chance $$(19/37)^{10}$$ = 0.0013. So I win in 99.87 of 100 evenings. A better system cannot be found."

**What went wrong.** Nothing in the calculation. What is missing is *how much*. In 9,987 of 10,000 evenings you win 1 coin. In 13 of them you lose 1,023.

**How to notice.** Somebody praises a plan by saying how *often* it works, and does not say what happens when it does not.

**The right way.** Each value with its weight:

$$\begin{aligned} E &= 0.998725\cdot1 - 0.001275\cdot1023 \\[4pt] &= 0.9987 - 1.3043 = -0.31 \end{aligned}$$

You lose 0.31 coins an evening on the average. There is a check that explains it as well. On each coin that is staked the casino wins 1/37 on the average, and this holds for every single stake, whenever and why ever it is made. By linearity the loss is the sum of all stakes, divided by 37. On the average 11.31 coins are staked in an evening, and 11.31/37 = 0.306. ✓ *No order of the stakes can make something good out of nothing but bad bets.* More money does not help either. If it is enough for n stakes, the same calculation gives $$1 - \left(\tfrac{38}{37}\right)^n$$, and that is −0.31 for 10 stakes and −0.70 for 20.

{% include figure.html name="ev-double" caption="The doubling system on a beam. Nearly all the weight lies at plus 1. A tiny weight of 0.0013 hangs at minus 1,023, and it wins." %}

**Close.** Turn it round, and you have the insurance: nearly always you lose a little, and rarely you are saved from something terrible. The expected value of an insurance is negative too, or the company could not live. Is it stupid, then? Not always. An expected value is right for things that happen *often*, and that you can bear each time. A washing machine you can bear. A burnt house you cannot. *Insure what would ruin you, and pay for the rest yourself.*

## What people get wrong

**Expecting the expected value.** *How to notice:* you say "it will be about 2.5" of a single turn. Ask which values can come at all.

**Putting the average into a formula.** The money for the average day is not the average of the money. *How to notice:* the formula has a bend in it, a "but at most", a square, a fraction. Then work with the whole distribution.

**Praising a plan by how often it works.** *How to notice:* a percentage without an amount. Ask what happens in the remaining cases.

**Thinking that averages can only be added if things are independent.** *How to notice:* you start to compute a complicated distribution although the question is "how many on the average". Use switches.

**Multiplying averages.** For products independence *is* needed. *How to notice:* there is a product of two uncertain things, such as price times amount, that move together.

**Taking the average for the middle.** The average of a lottery ticket is 0.50, and nearly everybody gets nothing. *How to notice:* a few very large values. Then ask for the value that half of the cases stay below. That is the median (the middle of the ordered list in [lesson 9.11](/math/differential-calculus/maxima-and-minima/)), and it does not care how large the largest is.

**Deciding by the average what cannot be repeated.** *How to notice:* one bad outcome would end the game. Then the average of a thousand games is of no use to you, because you will not play them.

## Your turn

Thirteen problems. Work each one on paper before you open its solution. If you find yourself writing down a long distribution, stop and ask whether you need it.

### Warm-up

**1.** A tombola has 200 tickets at 2 each. There is one prize of 100, there are five of 20 and twenty of 5.

- (a) What is a ticket worth on the average?
- (b) How large would the first prize have to be for a fair game?
- (c) You buy two tickets. What are they worth together? The two are not independent. Does that matter?
- (d) You buy all 200. What do you win or lose?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) All prizes together are 100 + 100 + 100 = 300. So 300/200 = 1.50.

(b) The prizes must be worth 400. So the first one 200.

(c) 3.00. It does not matter, averages can always be added.

(d) You pay 400 and get 300, for certain. The loss of 0.50 a ticket has become 100, and all chance is gone.

**Check.** 100 · 1/200 + 20 · 5/200 + 5 · 20/200 = 0.5 + 0.5 + 0.5 = 1.5. ✓

**Answer:** (a) 1.50. (b) 200. (c) 3.00, no. (d) You lose 100.

</details>

**2.** Use what you know about one die, and list as little as possible.

- (a) What is the expected sum of 10 dice?
- (b) X is one die. What is E(2X + 3)?
- (c) Two dice: what is the expected value of the *larger* number? (If they are equal, take that number.)
- (d) And of the smaller one? *Hint: what is larger plus smaller?*
- (e) Three dice: what is the expected value of the smallest number? *Hint: use the tails.*

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 10 · 3.5 = 35.

(b) 2 · 3.5 + 3 = 10.

(c) The larger number is k in 2k − 1 of the 36 throws. So (1·1 + 2·3 + 3·5 + 4·7 + 5·9 + 6·11)/36 = 161/36 = 4.47.

(d) Larger plus smaller is the sum of the two dice, always. So 7 − 161/36 = 91/36 = 2.53. *You need not list anything again.*

(e) The smallest is larger than k only if all three are: $$\left(\tfrac{6-k}{6}\right)^3$$. Add for k = 0 to 5: (216 + 125 + 64 + 27 + 8 + 1)/216 = 441/216 = 2.04.

**Check.** By (e) the smallest of *two* dice has (36 + 25 + 16 + 9 + 4 + 1)/36 = 91/36, the same as in (d). ✓

**Answer:** (a) 35. (b) 10. (c) 4.47. (d) 2.53. (e) 2.04.

</details>

**3.** A courier drives 60 km to a customer. On half of the days the road is free, and the courier goes at 60 km/h. On the other half there is a traffic jam, and it is 30 km/h.

- (a) What is the average of the speed over the days?
- (b) "So the drive takes 60/45 hours on the average." What is wrong?
- (c) What is right?
- (d) The delivery is promised after 1 hour and 45 minutes. How often is it late?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 45 km/h.

(b) 60/45 = 1.33 hours is the time at the average speed. Wanted is the average of the times. Time is 60/v, and that is not a straight line in v.

(c) ½ · 1 + ½ · 2 = 1.5 hours.

(d) On every second day. Neither of the two averages would have told you.

**Check.** 60/v is curved upwards. The average of the values lies above the value at the average (lesson 9.10): 1.5 > 1.33. ✓

**Answer:** (a) 45. (c) 1.5 hours. (d) On half of the days.

</details>

**4.** A young seal learns to catch fish. Each dive is successful with the chance 0.25, independently of the others.

- (a) How many dives does it take on the average until the first fish?
- (b) How many *unsuccessful* dives come before it on the average?
- (c) How many dives does it take on the average until the fourth fish?
- (d) It has dived six times without success. How many more dives will it take on the average?
- (e) Each dive costs the energy of 0.1 fish. How many fish does it gain on the average from 20 dives?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 1/0.25 = 4.

(b) 4 − 1 = 3.

(c) After each fish it begins anew. So 4 + 4 + 4 + 4 = 16.

(d) 4. No memory.

(e) 20 · 0.25 − 20 · 0.1 = 3.

**Check.** For (b) use the distribution of the last lesson: E = 0 · 0.25 + 1 · 0.1875 + 2 · 0.1406 + … goes towards 3. The tails are quicker: 0.75 + 0.75² + … = 0.75/0.25 = 3. ✓

**Answer:** (a) 4. (b) 3. (c) 16. (d) 4. (e) 3.

</details>

**5.** True or false? Give a reason or a counterexample.

- (a) E(X) is one of the values of X.
- (b) If X is never negative and E(X) = 0, then X is 0 with certainty.
- (c) If E(X) > E(Y), then X is larger than Y in more than half of the cases.
- (d) Half of the values lie below E(X).
- (e) E(X − Y) = E(X) − E(Y), also if X and Y hang together.
- (f) E(1/X) = 1/E(X).

<details class="check" markdown="1">
<summary>Solution</summary>

(a) False. A die has 3.5.

(b) True. A positive value with a positive weight would push the sum above 0, and nothing could pull it back.

(c) False. X is 1,000 with the chance 0.01 and otherwise 0. Y is always 1. Then E(X) = 10, but Y is larger in 99 of 100 cases.

(d) False. With the X of (c) 99 of 100 values lie below. In most countries clearly more than half of the people earn less than the average.

(e) True. It is linearity with the factor −1.

(f) False. That was the courier of Problem 3.

**Check.** (e) with the two dice of Problem 2: larger minus smaller is 161/36 − 91/36 = 70/36. From the table of Problem 1 in the last lesson: (0·6 + 1·10 + 2·8 + 3·6 + 4·4 + 5·2)/36 = 70/36. ✓

**Answer:** True: (b), (e). False: (a), (c), (d), (f).

</details>

### In the wild

**6.** A small bakery sells a special cake for 4 a slice. It must be baked in the morning and costs 1.50 a slice. What is left over in the evening is given away. Experience says how many slices are asked for on a day:

| slices | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- |
| chance | 0.10 | 0.20 | 0.30 | 0.25 | 0.15 |

- (a) How many are asked for on the average?
- (b) Five slices are ready. Is it worth making a sixth? Compute what this *one* slice brings and costs.
- (c) How many slices are best?
- (d) Find the general rule: bake one more as long as …
- (e) The bakery begins to sell the leftovers for 1 a slice the next morning, and all of them are bought. What changes?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Money hangs on a number that you do not know in advance. Do not start from the average. Ask about the *next* slice.

(a) 0.3 + 0.8 + 1.5 + 1.5 + 1.05 = 5.15.

(b) It is sold only if 6 or more are asked for: 0.25 + 0.15 = 0.40. So it brings 4 · 0.40 = 1.60 on the average and costs 1.50. Yes.

(c) The seventh would bring 4 · 0.15 = 0.60. No. So 6 slices.

(d) … as long as P(demand reaches it) is larger than cost/price, here 1.50/4 = 0.375. *The average does not appear in this rule at all.* If a slice costs little and brings much, one bakes far more than the average. If it is the other way round, one bakes less.

(e) A slice that is not sold loses only 0.50. Bake if 4q + 1 · (1 − q) > 1.5, so q > 1/6. The seventh has 0.15. It is still not worth it, but only just.

**Check.** Income with 5: 4 · (3 · 0.1 + 4 · 0.2 + 5 · 0.7) − 7.5 = 18.4 − 7.5 = 10.9. With 6: 4 · (0.3 + 0.8 + 1.5 + 6 · 0.4) − 9 = 20 − 9 = 11.0. The sixth brought 0.1. ✓

**Answer:** (a) 5.15. (b) Yes, by 0.10. (c) 6. (d) P(demand ≥ this number) > cost/price. (e) Still 6.

</details>

**7.** A space probe sends a picture in 20 packets. Each packet is damaged on the way with the chance 0.1, independently of the others.

- (a) In plan A the earth asks again for each damaged packet, until it arrives well. How many packets are sent on the average?
- (b) In plan B the *whole* picture is sent again if anything was damaged. How many packets are sent on the average?
- (c) A picture has 100 packets. Compare again.
- (d) What does this teach about long pieces of work that must succeed in one go?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Again and again until it works" is a geometric distribution, with the mean 1/p. The only question is what one try consists of.

(a) Each packet needs 1/0.9 = 1.11 tries. Together 22.2 packets.

(b) One go succeeds with $$0.9^{20}$$ = 0.12158. That means 1/0.12158 = 8.2 goes, each with 20 packets. Together 20/0.12158 = 164.5 packets.

(c) Plan A: 111. Plan B: $$0.9^{100}$$ = 0.0000266, so 37,649 goes and 3.8 million packets.

(d) Cut them into pieces, and save after each piece. The price of a mistake is then one piece. *Without saving, the time grows not in proportion to the length but exponentially.*

**Check.** With one packet both plans are the same: 1/0.9. ✓

**Answer:** (a) 22.2. (b) 164.5. (c) 111 against 3.8 million. (d) Save often.

</details>

**8.** In a school class there are 28 pupils. Assume that all 365 birthdays are equally likely.

- (a) How many *pairs* with the same birthday are there on the average?
- (b) From how many people on is this average at least 1?
- (c) The chance that there is at least one pair is already above ½ with 23 people. Why does this not contradict (b)?
- (d) Real birthdays are not spread evenly over the year. Are there more or fewer pairs then?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "How many pairs": give each pair a switch.

(a) There are 28 · 27/2 = 378 pairs. Each has the same birthday with 1/365. So 378/365 = 1.04.

(b) n(n − 1)/2 ≥ 365. With n = 27 it is 351, with 28 it is 378. So from 28 on.

(c) With 23 people there are 253 pairs, 0.69 on the average. Often there is none, sometimes there are two or three. "At least one" counts a class with three pairs once, the average counts it three times. So the average is never smaller than the chance, here 0.69 against 0.51. "The average is 1" and "the chance is ½" are two different marks, and they are reached at different places.

(d) More. The chance for one pair is $$\sum q_i^2$$, if $$q_i$$ is the share of the day i. This sum is smallest if all are equal (lesson 5.10, the mean of squares is at least the square of the mean).

**Check.** If the number of pairs is nearly a Poisson variable with 0.693, then P(none) = $$e^{-0.693}$$ = 0.50. ✓

**Answer:** (a) 1.04. (b) 28. (d) More.

</details>

**9.** A night program is supposed to run 20 tests. To save time it picks one of the 20 at random every night.

- (a) How many nights does it take on the average until every test has been run at least once?
- (b) After how many nights on the average have 10 different ones been run?
- (c) What would you do instead?
- (d) A colleague says: "After 20 nights we have seen most of them." How many different tests have been run after 20 nights on the average?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** An album with 20 stickers.

(a) 20 · (1 + ½ + … + 1/20) = 20 · 3.5977 = 72 nights.

(b) Only the first ten steps: 20/20 + 20/19 + … + 20/11 = 13.4 nights. *Half of the album is full after 13 nights, and the second half takes 59.*

(c) Go through them in turn. Then 20 nights are enough, for certain. If it must be random, shuffle all 20 and go through the shuffled list.

(d) A switch for each test: it has been run with 1 − $$0.95^{20}$$ = 1 − 0.358 = 0.642. So 12.8 of 20.

**Check.** (b) and (d) fit together: 10 after 13.4 nights, 12.8 after 20. ✓

**Answer:** (a) 72. (b) 13.4. (c) In turn. (d) 12.8.

</details>

**10.** Ten people get into a lift on the ground floor. There are 8 floors above. Each goes to one of them, all with the same chance and independently of the others.

- (a) How often does the lift stop on the average?
- (b) How often with 5 people? With 20?
- (c) Why does twice the number of people not mean twice the number of stops?
- (d) In truth people work in groups, and groups work on the same floor. Do you expect more or fewer stops?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** How many floors have at least one passenger: a switch for each *floor*, not for each person.

(a) Nobody wants a certain floor with $$(7/8)^{10}$$ = 0.263. So the lift stops there with 0.737, and there are 8 floors: 5.9 stops.

(b) 5 people: 8 · (1 − 0.5129) = 3.9. 20 people: 8 · (1 − 0.0692) = 7.4.

(c) The more people there are, the more often a newcomer wants to go where the lift stops anyway. At 8 it is over. *Things that share become cheaper with the number.* That is why a full bus costs little for each passenger.

(d) Fewer. If ten people are two groups of five, there are at most two stops.

**Check.** With one person: 8 · (1 − 7/8) = 1 stop. ✓

**Answer:** (a) 5.9. (b) 3.9 and 7.4. (d) Fewer.

</details>

### Stretch

**11.** A coin is thrown again and again. Kim waits until heads and tails have come directly after each other in this order, HT. Robin waits for HH. Each pattern has the chance ¼ in two throws.

- (a) How long does Kim wait on the average? *Hint: Kim first waits for a head.*
- (b) How long does Robin wait? *Hint: two unknowns, from the start and after a head.*
- (c) Why is there a difference, although both patterns are equally likely in each two throws?
- (d) In a row of 101 throws there are 100 places for a pattern. How often does HH come on the average, and how often HT?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Until the first head: 2 throws on the average. From then on every further head keeps the hope alive, and the next tail ends it: again 2. Together 4.

(b) Let a be the average time from the start, and b the time that remains after a head. Each throw costs 1:

$$a = 1 + \tfrac12b + \tfrac12a, \qquad b = 1 + \tfrac12\cdot0 + \tfrac12a$$

From the first: a = 2 + b. Put it into the second: b = 1 + 1 + b/2, so b = 4 and a = 6.

(c) If Kim fails after a head, it was because of another head, and that is already a new beginning. If Robin fails after a head, it was because of a tail, and everything is lost. On the other hand HH can overlap: HHH contains it twice. So HH comes in heaps, with longer gaps between them. *Equally often on the average, but not equally spread.*

(d) A switch for each place: 100 · ¼ = 25, for both.

**Check.** Look at the first three throws. Kim is done with HT at the start (¼) or with HHT, THT (¼), so with ½. Robin is done with HH at the start (¼) or with THH (⅛), so with ⅜. Kim is ahead. ✓

**Answer:** (a) 4. (b) 6. (c) What a failure leaves behind is different. (d) 25 each.

</details>

**12.** A bank offers a game. A coin is thrown until the first head comes. If that is at throw k, you get $$2^k$$ coins.

- (a) What is the expected value?
- (b) Would you pay 100 for one game? How likely is it that you get more than 100?
- (c) No bank has endless money. Say that this one can pay at most 1,024. What is the game worth now?
- (d) And if it can pay a million times as much, about $$2^{30}$$?
- (e) What does this teach about averages in which something enormous happens with a tiny chance?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\sum 2^k\cdot\tfrac1{2^k} = 1 + 1 + 1 + \dots$$ There is no finite expected value.

(b) More than 100 means k ≥ 7, and that has the chance $$1/2^6$$ = 1/64. In 63 of 64 cases you get at most 64. Hardly anybody would pay 100.

(c) For k = 1 to 10 each term gives 1. All larger k together have the chance $$1/2^{10}$$ and pay 1,024: once more 1. So 11.

(d) 31. *A million times more money in the bank makes the game worth only 20 more.*

(e) Such an average hangs on events that you will never see, and on whether somebody could pay. Ask where the sum gets its size from. If it comes from the far end, the average describes nobody's life.

**Check.** In (c) with the limit 4: ½ · 2 + ¼ · 4 + ¼ · 4 = 3 = 2 + 1. ✓

This is the paradox of Saint Petersburg. Daniel Bernoulli wrote about it in 1738, and suggested that one should not average the money but its *use*, for which he took the logarithm. You met this thought with the gambler of [lesson 8.5](/math/limits-and-continuity/limits-of-sequences/).

**Answer:** (a) Endless. (b) No, 1/64. (c) 11. (d) 31.

</details>

**13.** Count with a small memory. In 1978 Robert Morris described how to count very many events with only 8 bits for each counter. An ordinary counter would end at 255. In its simplest form the new one stands at C, beginning with 0. At each event it is raised by 1 *only with the chance* $$2^{-C}$$, and otherwise it stays.

- (a) Where does it stand after the first event? What can it be after three events, and with which chances?
- (b) Let $$Y_n = 2^C$$ after n events. Suppose that C has a certain value now. By how much does $$2^C$$ grow on the average with the next event?
- (c) Show that $$E(Y_n) = n + 1$$. So $$2^C - 1$$ is an estimate that is right on the average.
- (d) About how large is C after a million events? How far does the counter get with 8 bits?
- (e) What do you still not know about this estimate?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At first C = 0, and the chance is 1. So it stands at 1. At the second event it goes to 2 with ½. At the third: from 1 to 2 with ½, from 2 to 3 with ¼. So after three: C = 1 with ¼, C = 2 with ¼ + ½ · ¾ = 5/8, C = 3 with ⅛.

(b) With the chance $$2^{-C}$$ it doubles, so it grows by $$2^C$$. On the average by $$2^{-C}\cdot2^C = 1$$. *By exactly 1, wherever it stands.*

(c) At the start $$Y_0 = 1$$. Each event adds 1 on the average, in every case, and so also on the average over all cases. After n events: n + 1.

(d) $$2^{20}$$ is about a million. So C is about 20, and 5 bits would do. With 8 bits C goes up to 255, and $$2^{255}$$, a number with 77 digits, is more than any machine will ever have to count.

(e) How far it is off in a single case. After two events the estimate is 1 or 3, each with ½. *Right on the average* can mean: never right. For that you need the next lesson.

**Check.** After three events: ¼ · 2 + ⅝ · 4 + ⅛ · 8 = 0.5 + 2.5 + 1 = 4 = 3 + 1. ✓

**Answer:** (a) 1, then 1, 2 or 3 with ¼, ⅝, ⅛. (b) By 1. (d) About 20, and up to $$2^{255}$$. (e) How much it scatters.

</details>

## In a paper

William Pugh, "Skip Lists: A Probabilistic Alternative to Balanced Trees", *Communications of the ACM*, 1990. A program keeps a long sorted list and must find an entry quickly. If it goes from one entry to the next, it needs thousands of steps. Trees are faster, but they have to be kept in balance, and that is difficult to program. Pugh's idea is to leave the balance to chance.

**The list.** Every entry has a pointer to the next one. About half of the entries also have a second pointer, which leads to the next entry that has one too. Half of these have a third, and so on. It is like a railway line with a slow train, a fast train and an express. You take the express as far as you can without going too far, then change to the fast train, then to the slow one.

{% include figure.html name="ev-skip" caption="A search for entry 11 in a list of 12. The path starts at the top on the left. It goes right as long as it does not overshoot, and otherwise down. After five hops it stands right in front of the goal." %}

How high an entry becomes is decided by a coin, once, when it is put in. *Nobody ever has to repair anything.* The price is that a list may turn out badly. The paper asks how much a search costs on the average.

**Work it.** An entry of level k also gets level k + 1 with the chance p.

- (a) How many pointers does an entry have on the average? Compute it for p = ½ and for p = ¼.
- (b) Now walk the search path *backwards*, from the end to the start. You stand at an entry, on a certain level. If the entry goes higher, climb. If not, go one step to the left. Let C(k) be the average number of hops until you have climbed k levels (in a list that goes on to the left without end). Set up an equation for C(k), and solve it.
- (c) Among n entries, let M be the highest level. Show that E(M) is at most L + 1/(1 − p), if L is the level for which $$n\,p^L = 1$$. *Hint: use the tails, and the union bound.*

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The number of pointers is larger than k with the chance $$p^k$$. So by the tails 1 + p + p² + … = 1/(1 − p). That is 2 for p = ½, and 1.33 for p = ¼.

(b) One hop in any case. With the chance p it was a climb, and k − 1 levels remain. With 1 − p it was a step to the left, and there are still k. *Nothing is known about the entry on the left. So the situation is as if it were new:*

$$C(k) = 1 + p\,C(k-1) + (1-p)\,C(k)$$

So p · C(k) = 1 + p · C(k − 1), and

$$C(k) = \frac1p + C(k-1) = \frac kp$$

It is the lamp of Step 5, k times one after the other.

(c) E(M) = P(M > 0) + P(M > 1) + … The first L terms are at most 1 each. Together that is L. For the others: some entry is higher than k with a chance of at most $$n\,p^k$$. From k = L on these are at most 1, p, p² and so on, together 1/(1 − p). (This is for a whole number L. For the others it is true as well, because the curve $$p^x$$ hangs below its chord.)

</details>

**Putting it together.** The paper follows the path backwards in three pieces. Up to level L, which means climbing L − 1 levels: at most (L − 1)/p hops. From there on only entries of level L or higher can still be passed, and there are $$n\,p^{L-1} = 1/p$$ of them on the average. And up to the very top it is at most another 1/(1 − p). The averages may be added, although the three pieces belong to the same list and hang together:

$$\text{average cost} \le \frac Lp + \frac1{1-p}$$

For 65,536 entries and p = ½ we have L = 16, and at most 34 hops. For p = ¼ it is L = 8, and at most 33.3 hops. *Nearly the same speed with a third fewer pointers.* That is why the paper recommends ¼, unless it matters more that no search takes unusually long.

**What came out.** The proof of the main result takes three lines. And then comes a sentence that is worth more than it seems:

> The expected total time for a sequence of operations is equal to the sum of the expected times of each of the operations in the sequence.

Elsewhere the same paper warns in capital letters that successive searches in the same list are "NOT independent". Whoever looks for the same entry twice needs exactly the same time twice. *Both sentences are true, and you know why there is no contradiction.* For the scatter of the total time it is different, says the paper. That is the subject of the next lesson.

**Read closely.** At the end the paper reports the result of others, who had calculated the cost exactly with much more effort. For p = ½ and p = ¼ the upper bound is

> not more than 2 comparisons more than the exact expected cost.

You can test that. Ask for each entry how likely it is that it lies on the path: that happens if none of the entries between it and the goal is higher. That is one switch for each entry. Add up. The program below does it for 1,000 entries, for a search at the far end of the list. The bound is 1.3 hops too high for p = ½ and 1.7 for p = ¼. So here the sentence is right. And the two values of p belong to it: with p = ⅛ the bound would already be 2.8 too high. But if one searches at a *random* place in the list, the difference is 2.8 and 3.8. The paper does not say which of the two is meant. For you as a user the second is good news: *on the average it is even faster than promised.*

There is also a place that shows the difference between proving and doing. If the coin makes an entry absurdly high, one could simply cut it off, one level above the highest entry that is there at the moment. "In practice and intuitively" this works well, says the paper. But then the heights are no longer independent of what is already in the list, and it "totally destroys our ability to analyze the resulting algorithms". Pugh's advice:

> Programmers should probably feel free to implement this, purists should avoid it.

**Four things for a reader.** First, when a proof about averages is surprisingly short, look for the place where things are added that are not independent. It is allowed. Second, look for the direction. Walked forwards this path is hard to describe, and backwards each step is a fresh coin. Third, "at most" and "on the average" can stand in one sentence. Here the bound is for the average, not for a single search. Fourth, ask for whom an average is taken: for the coins, or for the places where one searches?

## In code

Optional. Nothing later depends on it.

First the bus and the die. Then the skip list, three times: the bound of the paper, the exact average by switches, and 2,000 random lists with 1,000 entries each. All searches go to the far end.

```python
import random
from math import comb, log


def income(tickets, come=0.8, seats=8, price=20, taxi=70):
    """The average income of the minibus."""
    total = 0.0
    for k in range(tickets + 1):
        chance = comb(tickets, k) * come**k * (1 - come) ** (tickets - k)
        total += chance * (price * tickets - taxi * max(0, k - seats))
    return total


def bound(n, p):
    """The paper: at most this many hops on the average."""
    return log(n) / log(1 / p) / p + 1 / (1 - p)


def highest(n, p):
    """The average of the highest level among n nodes, by the tails."""
    return sum(1 - (1 - p**k) ** n for k in range(100))


def passed(m, p):
    """A node is on the path if none of m others is higher."""
    return sum((1 - p) * p**k * (1 - p ** (k + 1)) ** m for k in range(100))


def hops(n, p):
    """The exact average for a search at the far end, by switches."""
    return sum(passed(m, p) for m in range(n)) + highest(n, p) - 1


def level(p):
    k = 1
    while random.random() < p:
        k += 1
    return k


def walk(n, p):
    """One random list, and the hops of the search at its far end."""
    top, steps = 1, 0
    for height in (level(p) for _ in range(n)):
        if height >= top:
            steps += 1 + height - top
            top = height
    return steps


if __name__ == "__main__":
    print("bus:", *(f"{n} {income(n):.1f}" for n in range(8, 12)))
    print("die, until all six:", round(sum(6 / k for k in range(1, 7)), 2))
    random.seed(1990)
    for p in (1 / 2, 1 / 4):
        mean = sum(walk(1000, p) for _ in range(2000)) / 2000
        print(f"p {p}: at most {bound(1000, p):.2f},",
              f"exact {hops(1000, p):.2f}, tried {mean:.2f}")
```

It prints:

```text
bus: 8 160.0 9 170.6 10 166.2 11 148.2
die, until all six: 14.7
p 0.5: at most 21.93, exact 20.60, tried 20.66
p 0.25: at most 21.26, exact 19.60, tried 19.65
```

**Your turn.** Compute the exact average if the search goes to a random place. For place number t there are t − 1 entries in front of it. So an entry that has m others between itself and the goal exists for n − 1 − m of the n places.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def anywhere(n, p):
    """The average over all n places that one may search for."""
    left = sum((n - 1 - m) * passed(m, p) for m in range(n - 1)) / n
    return left + highest(n, p) - 1


for p in (1 / 2, 1 / 4):
    exact, limit = anywhere(1000, p), bound(1000, p)
    print(f"p {p}: exact {exact:.2f}, below the limit by {limit - exact:.2f}")
```

```text
p 0.5: exact 19.16, below the limit by 2.78
p 0.25: exact 17.44, below the limit by 3.83
```

</details>
