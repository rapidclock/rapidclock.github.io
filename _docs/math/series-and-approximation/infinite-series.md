---
title: "Infinite Series"
description: "A hearing aid takes smaller and smaller steps, and its wearer keeps pressing 'louder'. How loud can it get? That question has no last step, so adding cannot answer it. You learn what a sum without an end means, how to read some of them at a glance, why small steps alone promise nothing, how much is still missing when you stop, and why the same endless list of numbers can have three different sums. You find food trucks that all close and still last for ever on average, cross the Arctic on fuel that is not there yet, and test the two conditions that an ancestor of all learning programs puts on its steps."
level: Intermediate
time: 4 h
math: true
prereqs:
  - /math/advanced-algebra/infinite-geometric-series/
  - /math/limits-and-continuity/limits-of-sequences/
  - /math/integral-calculus/sums-and-integrals/
next:
  - /math/series-and-approximation/tests-for-convergence/
---

## The problem

A hearing aid learns from its wearer. If a sound is too soft, she presses "louder" and it goes up by 4 decibels. If it is still too soft, she presses again. The maker does not want the volume to jump up and down for ever, so every step is smaller than the one before. After a while the changes are too small to hear, and the volume has settled.

Three engineers have each written a rule for the size of step number n.

- **Ada** halves the step each time: 4, 2, 1, 0.5, …
- **Bo** divides 4 by the number of the press: 4, 2, 1.33, 1, …
- **Cleo** divides by the square of that number: 4, 1, 0.44, 0.25, …

All three pass the test in the office. The steps get smaller, and they get as small as you like.

Now a man comes to the shop who needs 14 decibels more than the factory setting. He presses "louder", again and again. What happens?

| presses | Ada | Bo | Cleo |
| --- | --- | --- | --- |
| 1 | 4.00 | 4.00 | 4.00 |
| 2 | 6.00 | 6.00 | 5.00 |
| 5 | 7.75 | 9.13 | 5.85 |
| 10 | 7.99 | 11.72 | 6.20 |
| 20 | 8.00 | 14.39 | 6.38 |
| 1,000 | 8.00 | 29.94 | 6.58 |

With Bo's rule he is there after 19 presses. With Ada's rule he will *never* be there. He can press until the battery is empty, and he gets no further than 8 decibels. With Cleo's rule he does not even get to 7.

{% include figure.html name="is-dial" caption="How far each rule has come after n presses. Two of the three rules have a ceiling, and the man needs more than it. Nothing in the size of the first steps gives that away." %}

The obvious way to think about it was wrong twice. "The steps get smaller and smaller, so it settles": Bo's does not. "He only has to press often enough": with Ada and Cleo that does not help.

The right question is a strange one: *how much is 4 + 2 + 1 + 0.5 + … in all, if it never ends?* Nobody can carry out an addition with no last step. And yet the answer decides whether this man hears. So we first need to say what the question means, and then find out how to answer it without pressing a million times.

## Building the idea

### Step 1: Two lists, not one

Behind every endless sum there are two lists. Keep them apart, and most of the difficulty is gone.

The first is the list of the **terms** $$a_1, a_2, a_3, \dots$$ These are the single steps. The second is the list of the **partial sums**, the running total after each step:

$$\begin{aligned} S_1 &= a_1 \\[4pt] S_2 &= a_1 + a_2 \\[4pt] S_n &= a_1 + a_2 + \dots + a_n \end{aligned}$$

The terms say how big the steps are. The partial sums say *where you are*. In the table above you see partial sums only.

{% include figure.html name="is-two-lists" caption="The same series twice. Left: the terms, each a bar of its own. Right: the partial sums. Each new term is put on top of what is already there." %}

You know the rest from lesson 5.4. A sum that never ends is called an **infinite series**. If the partial sums close in on one number S, the series **converges**, and S is its sum:

$$\sum_{n=1}^{\infty} a_n = \lim_{n \to \infty} S_n = S$$

If they do not, it **diverges**, and then there is no sum. That is all. The sign ∞ does not mean that somebody has added up endlessly many things. It means: look at the list of the partial sums and ask whether it has a limit. And limits of lists you have known since lesson 8.5.

So a question about infinitely many additions has become a question about one list. For Ada it is 4, 6, 7, 7.5, 7.75, …, and its limit is 8.

It is possible to go back, too. If you know the partial sums, each term is the difference of two neighbours:

$$a_n = S_n - S_{n-1}$$

(For n = 1 read $$S_0 = 0$$: before the first step you have nothing.) This little line will do more work in this lesson than any other.

### Step 2: Sums that fold up

For most series there is no short formula for $$S_n$$. Two kinds that have one turn up again and again. The geometric series is the first (lesson 5.4), and Ada's rule belongs to it.

The second kind you have met in lessons 5.3 and 5.11. Take

$$\frac{1}{1 \cdot 2} + \frac{1}{2 \cdot 3} + \frac{1}{3 \cdot 4} + \frac{1}{4 \cdot 5} + \dots$$

Each term is a difference: $$\tfrac{1}{n(n+1)} = \tfrac1n - \tfrac{1}{n+1}$$. Think of a staircase of heights 1, ½, ⅓, ¼, … Each term is the drop from one height to the next. If you add up the first n drops, everything in between cancels, and only the start and the end count:

$$S_n = 1 - \frac{1}{n+1}$$

The end sinks to 0, so the sum is 1.

{% include figure.html name="is-stairs" caption="The heights 1, 1/2, 1/3, … as marks on a line. Each term of the series is the gap between two neighbouring marks. Together the gaps fill the stretch from 0 to 1." %}

Such a series is called a **telescoping series**, after the old spyglass whose tubes slide into each other. In general: if you find heights $$h_1, h_2, h_3, \dots$$ with $$a_n = h_n - h_{n+1}$$, then

$$\sum_{n=1}^{\infty} a_n = h_1 - \lim_{n \to \infty} h_n$$

Do not forget the second part. The sum is not "the first height". It is the first height *minus the height at which the staircase ends*. In the example this was 0. It need not be.

### Step 3: Small steps promise nothing

When a series converges, its terms go to 0. That is easy to see: if the partial sums close in on S, then two neighbours $$S_n$$ and $$S_{n-1}$$ both lie very close to S. So they lie very close to each other. And their distance is $$a_n$$.

This gives a first test, and it costs one look:

<div class="callout callout-tip" markdown="1">
**The look at the terms.** If the terms do *not* go to 0, the series diverges. If they do go to 0, you know nothing yet.
</div>

$$\tfrac12 + \tfrac23 + \tfrac34 + \tfrac45 + \dots$$ diverges, because its terms go to 1. After a thousand terms every new one still adds almost a whole unit.

The second sentence of the test is where people fall. Bo's steps 4, 2, 1.33, 1, … go to 0, and still his volume passes every number. His series is four times the **harmonic series** 1 + ½ + ⅓ + ¼ + …

You have seen two proofs that it has no end: groups that each add at least ½ (lesson 5.3), and the area below 1/x (lesson 10.13). Here is a third, and it takes two lines. Suppose the harmonic series had a sum H. Split it into its odd and its even terms.

$$\begin{aligned} \text{even:}\quad & \tfrac12 + \tfrac14 + \tfrac16 + \tfrac18 + \dots = \tfrac12 H \\[4pt] \text{odd:}\quad & 1 + \tfrac13 + \tfrac15 + \tfrac17 + \dots \end{aligned}$$

The even terms are the halves of 1, ½, ⅓, ¼, …, so together they make exactly half of H. Then the odd terms must make the other half. But 1 is more than ½, and ⅓ is more than ¼, and so on. Every odd term is larger than the even one below it. Two halves of the same number, and one is larger than the other: that cannot be. There is no such number H.

{% include figure.html name="is-halves" caption="Every odd term next to the even term that follows it. The odd ones win in every single pair. If the whole had a sum, both rows would have to be equal." %}

### Step 4: What is still missing

In practice you always stop somewhere. Then only one thing counts: how much would still have come? This is called the **tail** of the series:

$$r_n = a_{n+1} + a_{n+2} + a_{n+3} + \dots = S - S_n$$

Many people judge the tail by the last term. "The next term is only 0.001, so I am right to three digits." Compare Ada and Cleo at the moment when the next step is about 0.001 decibels.

- **Ada** gets there after 12 presses. All that is still to come is 0.002 decibels.
- **Cleo** gets there after 63 presses. What is still to come is 0.063 decibels, more than sixty times the next step.

Ada's terms fall by the *same factor* each time, so the tail is a fixed multiple of the next term. Cleo's terms fall more and more slowly, compared with their own size. There are many of them left, and they add up.

For Cleo you can say it exactly, with Step 2 as a measuring rod. Since n² lies between n(n − 1) and n(n + 1), each term of 1 + ¼ + ⅑ + …, from the second on, lies between two terms that telescope:

$$\frac1n - \frac{1}{n+1} < \frac{1}{n^2} < \frac{1}{n-1} - \frac1n$$

Add up everything from n + 1 on:

$$\frac{1}{n+1} < r_n < \frac1n$$

{% include figure.html name="is-tail" caption="The tail of the sum of 1/n² after five terms. Each bar lies between two bars that fold up, so the whole tail lies between 1/6 and 1/5. The next term alone is only 1/36." %}

So the tail of 1/n² is about 1/n, and not 1/n². After a million terms you have six correct digits and not twelve. But you can turn this into an advantage: do not only bound the tail, *add* it. After ten terms, $$S_{10} = 1.5498$$. The tail lies between 1/11 and 1/10. So the sum lies between 1.6407 and 1.6498. That is as good as about a hundred further terms. (The exact value is π²/6 = 1.6449. The paper lab of this stage finds out why.)

### Step 5: The beginning does not matter

Change the first million terms of a series in any way you like. Its partial sums from there on are all shifted by the same amount. If they closed in on a number before, they still do, on a shifted one. If they did not, they do not now.

So *whether* a series converges is decided by the far end alone. *What* the sum is depends on every term. That is the reason why the first five presses told us nothing about the three rules.

One more thing makes life easier when **all terms are positive**. Then the partial sums only climb. A list that only climbs has two fates (lesson 8.5): either there is a ceiling, and then it converges, or there is none, and it passes every number. So for positive terms you need not know the sum to know that it exists. *Any* ceiling will do.

- 1 + ¼ + ⅑ + … has the ceiling 2, because each term from the second on lies below $$\tfrac{1}{n-1} - \tfrac1n$$, and those fold up to 1. So Cleo's volume settles, before anybody knows where.
- Half of a ceiling is worth nothing. "It is only 14.4 after a million terms" is not a ceiling.

### Step 6: The same numbers, three sums

With finitely many numbers the order does not matter. With endlessly many *positive* numbers it does not matter either, and the next section shows why. Now let some of them be negative. Take

$$1 - \frac12 + \frac13 - \frac14 + \frac15 - \frac16 + \dots$$

You know its sum from lesson 10.13: ln 2 = 0.693. Now add up the same numbers in another order. Always take *two* positive ones and then one negative one:

$$1 + \frac13 - \frac12 + \frac15 + \frac17 - \frac14 + \dots$$

No number is left out, and none is used twice. Each will have its turn. But the partial sums now close in on 1.040. And if you take one positive number and then *four* negative ones, they close in on 0. Try it:

{% include viz.html type="function-plot" family="shares" caption="The terms are always the same: 1, 1/3, 1/5, … with plus and 1/2, 1/4, 1/6, … with minus. Choose how many of each kind are taken in every round." %}

How can the order change a sum? Look at the two heaps from which you take. All positive terms together, 1 + ⅓ + ⅕ + …, have no end. All negative terms together have none either. The sum is a race between endless income and endless debt, and what you have at any moment depends on how *fast* you draw from each heap. If you take from the positive heap twice as fast, you have had more income and fewer bills than with the old order, at every moment from the fourth number on, and that lead does not melt away.

{% include figure.html name="is-heaps" caption="Two heaps without a bottom. On the left with the usual order, one from each heap in turn. On the right with two from the positive heap in each round. Both use up every number in the end." %}

This can only happen if both heaps are endless. If the terms are so small that even their *sizes* have a sum,

$$\sum_{n=1}^{\infty} \lvert a_n \rvert \quad\text{converges,}$$

then both heaps are finite: a finite amount P of income and a finite amount N of debt. The sum is P − N, in whatever order the bills arrive. Such a series is called **absolutely convergent**. A series that converges, but not absolutely, is called **conditionally convergent**: it converges on condition that you respect the order.

1 − ¼ + ⅑ − … is absolutely convergent. 1 − ½ + ⅓ − … is not. This is the difference that lesson 5.1 warned about when it said that for some endless sums the order matters.

### Step 7: What you may do with a series

| You may | if |
| --- | --- |
| multiply every term by the same number | always |
| add two series term by term | both converge |
| change or drop finitely many terms | always (the sum changes) |
| put brackets around neighbours | the series converges |
| take brackets of a fixed length away | the terms go to 0 |
| change the order | it converges absolutely |

The two lines about brackets deserve an example. Look at 1 − 1 + 1 − 1 + … Its partial sums are 1, 0, 1, 0, …, so it diverges. With brackets it seems to converge, and even to two different sums:

$$\begin{aligned} (1-1)+(1-1)+(1-1)+\dots &= 0 \\[4pt] 1-(1-1)-(1-1)-\dots &= 1 \end{aligned}$$

Brackets throw partial sums away. In the first line only every second partial sum is left, and those are all 0. If the full list has a limit, then every part of it has the same limit, and brackets do no harm. If it has none, brackets can make it look as if it had one.

And the way back? Let the sum *with* brackets have a value, with two or ten terms in each bracket. Inside a bracket you are never more than a few terms away from its end. If the terms go to 0, these few together go to 0 as well, so the full list has the same limit. In 1 − 1 + 1 − 1 + … they do not, and there the brackets must stay.

## Where the formula comes from

**The terms of a convergent series go to 0.** Let $$S_n \to S$$. Then also $$S_{n-1} \to S$$, because it is the same list, one place later. The limit of a difference is the difference of the limits (lesson 8.5):

$$a_n = S_n - S_{n-1} \to S - S = 0$$

Only one direction has been proved. The other one is false, and the harmonic series is the witness.

**Folding up.** If $$a_n = h_n - h_{n+1}$$, then

$$\begin{aligned} S_n &= (h_1 - h_2) + (h_2 - h_3) + \dots \\[4pt] &\quad + (h_n - h_{n+1}) = h_1 - h_{n+1} \end{aligned}$$

So the series converges exactly when the heights have a limit h, and its sum is $$h_1 - h$$. By the way, *every* convergent series can be written like this. Take the tails as heights: $$a_n = r_{n-1} - r_n$$. The trick is only to know the tails before you know the sum.

**Positive terms: the order is free.** Let S be the sum in the old order. Take any n terms from the new order. All of them occur somewhere in the old list, say among its first m terms. So their sum is at most $$S_m$$, and that is at most S. The partial sums in the new order climb and have the ceiling S. So they converge to some S′ ≤ S. Now change the roles of the two orders: S ≤ S′. So S′ = S.

**Absolutely convergent: the order is free.** Let $$\sum \lvert a_n\rvert$$ converge. Sort the terms into two heaps. Each heap by itself has only terms of one sign, and its sum of sizes has the ceiling $$\sum \lvert a_n\rvert$$. So both have a sum, P for the positive heap and N for the sizes of the negative one, and these do not depend on any order. A partial sum of the whole series is a partial sum of the first heap minus one of the second. Both are used up in the end. So the limit is P − N. This proves at the same time that an absolutely convergent series converges at all.

**The sum with p positive and q negative terms per round.** After m rounds you have taken the first pm odd fractions and the first qm even ones. Write everything with the harmonic numbers $$H_n = 1 + \tfrac12 + \dots + \tfrac1n$$.

$$\begin{aligned} 1 + \tfrac13 + \dots + \tfrac{1}{2pm-1} &= H_{2pm} - \tfrac12 H_{pm} \\[4pt] \tfrac12 + \tfrac14 + \dots + \tfrac{1}{2qm} &= \tfrac12 H_{qm} \end{aligned}$$

The first line says: all fractions up to 2pm, without the even ones. For large n, $$H_n$$ is ln n + γ with γ = 0.5772, up to an error that goes to 0 (lesson 10.13). Put that in. The γ cancels: 1 − ½ − ½ = 0. The m cancels as well. What is left is

$$\begin{aligned} & \ln(2pm) - \tfrac12 \ln(pm) - \tfrac12 \ln(qm) \\[4pt] &\quad = \ln 2 + \tfrac12 \ln\frac pq \end{aligned}$$

For p = q = 1 this is ln 2. For p = 2, q = 1 it is $$\tfrac32 \ln 2 = 1.040$$. For p = 1, q = 4 it is ln 2 − ln 2 = 0. (Between two full rounds the partial sum can differ by a few terms, but these go to 0.)

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Two lists: the steps $$a_n$$ and the places $$S_n$$. The sum is the limit of the *places*. From $$a_n = S_n - S_{n-1}$$ you get everything else: the terms must go to 0, and if the steps are drops between heights, the sum is first height minus last. With positive terms any ceiling is enough. With mixed signs ask whether both heaps are finite.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Food trucks in two cities

Most food trucks close early. The longer one has been running, the safer it is. Two city offices have looked at their old lists and found a simple rule for the risk that a truck closes in its n-th year, if it is still running when that year begins.

- **Ashford:** the risk is 1/(n + 1). So ½ in the first year, ⅓ in the second, ¼ in the third.
- **Bellmar:** the risk is 1/(n + 1)². So ¼, then ⅑, then 1/16.

In both cities the risk goes to 0. Do all trucks close in the end? And how long does a truck last on average?

**Asked.** The sum of the shares that close in year 1, year 2, year 3 and so on. Then the mean number of years.

**Plan.** Find the share that is *still running* after n years. That is a list of heights. The share that closes in year n is the drop from one height to the next, so the sum folds up.

**Work.** *Ashford.* Of all trucks the share n/(n + 1) gets through year n. After n years there are left

$$\frac12 \cdot \frac23 \cdot \frac34 \cdots \frac{n}{n+1} = \frac{1}{n+1}$$

because every top cancels against the bottom before it. In year n the share closes that was there at its beginning and is gone at its end:

$$\frac1n - \frac{1}{n+1} = \frac{1}{n(n+1)}$$

This is the series of Step 2, and its sum is 1. *Every* truck in Ashford closes one day.

*Bellmar.* Here the share that gets through year n is

$$1 - \frac{1}{(n+1)^2} = \frac{n\,(n+2)}{(n+1)^2}$$

Multiply the first few: $$\tfrac{1 \cdot 3}{2 \cdot 2} \cdot \tfrac{2 \cdot 4}{3 \cdot 3} \cdot \tfrac{3 \cdot 5}{4 \cdot 4}$$. The 2, the 3 and the 4 cancel against their neighbours. Left over are a factor ½ at the start and a factor (n + 2)/(n + 1) at the end. So after n years the share is

$$\frac{n+2}{2\,(n+1)}$$

and this goes to ½. In year n the share 1/(2n(n + 1)) closes, exactly half as many as in Ashford, and the sum is ½. Half of the trucks in Bellmar *never* close.

| years | Ashford | Bellmar |
| --- | --- | --- |
| 1 | 50 % | 75 % |
| 5 | 16.7 % | 58.3 % |
| 10 | 9.1 % | 54.5 % |
| 50 | 2.0 % | 51.0 % |

{% include figure.html name="is-trucks" caption="The share of trucks still running. In both cities the risk goes to 0. In one city that is fast enough for half of the trucks to stay, in the other it is not." %}

Now the mean for Ashford. A truck that closes in year n counts n years, and the share of such trucks is 1/(n(n + 1)). So the mean is

$$\sum_{n=1}^{\infty} n \cdot \frac{1}{n(n+1)} = \frac12 + \frac13 + \frac14 + \dots$$

That is the harmonic series without its first term. It has no sum. Every single truck closes, and still *there is no average life*.

**Close.** Check the shares with the first three years. Ashford: ½ + ⅙ + 1/12 = ¾, and after three years ¼ is left ✓. Bellmar: ¼ + 1/12 + 1/24 = 0.375, and 0.625 is left ✓.

What does it mean that there is no average? Suppose the Ashford office follows all trucks that opened in one year, and counts those that are still running with the years they have so far. Then it does get a number. After n years it is 1 + ½ + … + 1/n, because the share 1/k of the trucks lives to see its k-th year. After ten years of watching it is 2.9 years. After a hundred years of watching it is 5.2, and it goes on growing, because once in a while there is a truck that lasts for centuries. The number says more about how long the office has watched than about the trucks. So do not ask for a mean here. Say instead: half of them close within a year, and one in ten lasts longer than nine years. Those numbers exist.

The two cities also show what decides. The risks of Ashford, ½ + ⅓ + ¼ + …, add up without end, and nobody escapes. Those of Bellmar have a sum, and some get away. Problem 12 shows that this is always so.

### Example 2: Your move. The hum of the heat pumps

A row of houses stands along a street, each 8 metres from the next. Behind each house but yours a heat pump hums. You live at the end of the row, so the pumps are 8, 16, 24, … metres away. The strength of a sound falls with the square of the distance, and the strengths of different sources add up. The pump next door alone gives 40 decibels. A strength that is s times as large is 10 log₁₀ s decibels more (lesson 4.7).

- (a) How loud are the first five pumps together?
- (b) How loud would an endless row be? Give two walls, with the tail from Step 4.
- (c) Now the houses stand on all sides, in rings around you. In ring number n, at the distance 8n metres, there are about 2πn houses. How loud is that for 100 rings, for 200 rings, for endlessly many?
- (d) The neighbours want to spend money on quieter pumps. For whom does it pay in the row, and for whom in the estate?

<details class="check" markdown="1">
<summary>Part (a): five pumps</summary>

In units of the nearest pump the strengths are 1, 1/4, 1/9, 1/16, 1/25. Their sum is 1.4636. In decibels that is 10 log₁₀ 1.4636 = 1.7 more, so 41.7 decibels.

</details>

<details class="check" markdown="1">
<summary>Part (b): the endless row</summary>

The tail after five terms lies between 1/6 and 1/5. So the whole sum lies between 1.6303 and 1.6636. That is 2.12 to 2.21 decibels more than the nearest pump alone: 42.1 to 42.2 decibels.

The rest of the world adds half a decibel to the first five houses. Nobody can hear that.

</details>

<details class="check" markdown="1">
<summary>Part (c): the estate</summary>

A pump in ring n has the strength 1/n², and there are 2πn of them. Ring n gives

$$2\pi n \cdot \frac{1}{n^2} = \frac{2\pi}{n}$$

This is a multiple of the harmonic series. For 100 rings the sum is 2π · 5.187 = 32.6, which is 15.1 decibels more than one pump: 55.1. For 200 rings it is 2π · 5.878 = 36.9, or 55.7 decibels. There is no limit: each doubling of the estate adds 2π ln 2 = 4.4 units.

In a real estate there is a limit all the same. Houses and air swallow a part of the sound on every metre. If only 90 per cent gets through each ring, then ring n gives less than 2π · 0.9ⁿ, and a geometric series is a ceiling.

</details>

<details class="check" markdown="1">
<summary>Part (d): whose pump?</summary>

In the row the nearest pump makes 1/1.645 = 61 per cent of all the noise. A quieter one next door is worth more than quieter ones in all other houses together.

In the estate no house is special. The rings 1 to 10 give 2π · 2.93 = 18.4 units, the rings 11 to 100 another 14.2. One quiet neighbour changes little. There only a rule for everybody helps, or something that swallows sound.

</details>

{% include figure.html name="is-row" caption="One listener, two worlds. In a row the number of houses at each distance stays the same, and the sum has a ceiling. In a field it grows with the distance, and the sum has none." %}

### Example 3: Off the usual path. The program that finds too much energy

In lesson 10.13 you calculated how strongly an ion is bound in a long row of alternating charges. In units of the energy of one pair it was

$$\begin{aligned} 2\left(1 - \frac12 + \frac13 - \frac14 + \dots\right) &= 2\ln 2 \\[4pt] &= 1.386 \end{aligned}$$

A student writes a program for this. One file holds the ions that attract, another those that repel, both sorted by distance. The disk delivers the first file twice as fast. So that nothing has to wait, the program takes *two* attracting ions and then one repelling ion, and so on. No ion is forgotten, and none is counted twice. She lets it run until the sixth digit does not move any more. It says 2.079444.

**The wrong turn.** "It has converged, every ion is counted once, so the number is right." With that number the ion would be bound with 10.6 electron volts and not with 7.1. The salt would be half as strong again.

Everything she says is true. Step 6 tells you what happened: 2 · 1.0397 = 2.0794. She has found the correct sum of a *different series*. The terms are the same and the order is not, and this series converges only conditionally.

**So which order is right?** Mathematics cannot say. It is a question about the crystal. Every partial sum describes a finite piece of the row, so look at the piece. After m rounds her program has counted 2m attracting ions on each side, out to the distance 4m − 1. But of the repelling ions it has only m, out to the distance 2m. In the outer half of her piece there are attracting ions *only*.

{% include figure.html name="is-ions" caption="The piece that a partial sum describes. Top: all ions up to a distance, as in a real crystal. Bottom: two of one kind for each one of the other. The outer half has only one kind of charge." %}

Such a crystal does not exist. It would have an enormous charge at its ends and would fly apart. You can even calculate what these extra ions do. They are the odd distances between 2m and 4m, on both sides, and together they give 2 · ½ ln 2 = 0.693. That is exactly the difference between 2.079 and 1.386, however large m is. The faulty ends move farther and farther away, but there are more and more of them, and so their effect never fades.

**The right way.** Take all ions up to a distance, in the order of the distance. Then every partial sum belongs to a real piece of a real crystal.

**How to notice.** Before you add up a series with mixed signs, make all signs positive in your mind. Does *that* series converge? If yes, take any order you like. If no, the order is a part of the question, and you must find out where it comes from: from the clock, from the distance, from the way in which the thing is cut. And be careful with a test like hers. Digits that no longer move do not even show that there is a limit: after a million terms the harmonic sum hardly moves either. And if there is one, they do not show that it is the right one.

## What people get wrong

**The terms are taken for the sums.** "1/n goes to 0, so the series converges." The *list* 1, ½, ⅓, … converges. The *series* does not. *How to notice:* say aloud what goes to a limit, $$a_n$$ or $$S_n$$. Only $$S_n$$ counts.

**The look at the terms is read backwards.** Terms that do not go to 0 prove that there is no sum. Terms that go to 0 prove nothing. *How to notice:* keep 1/n in your pocket. If your argument would also prove that 1 + ½ + ⅓ + … converges, it is wrong.

**The last height is forgotten.** Someone writes 1/(n(n + 1)) as (n + 1)/n − (n + 2)/(n + 1), which is correct. "Everything cancels but the first height, so the sum is 2." But these heights go down to 1 and not to 0. The sum is 2 − 1 = 1. *How to notice:* put a large number into the height. For n = 1,000 it is 1,001/1,000, close to 1 and not to 0. That is the height at which this staircase ends.

**The next term is taken for the error.** That is right for some series and wrong for most. *How to notice:* estimate the tail, with a series that folds up, with a geometric one, or with an area (lesson 10.13).

**Two divergent series are subtracted.** Someone splits 1/(n(n + 1)) into two sums and gets "∞ − ∞ = 0". The rule for adding series needs two series that converge. *How to notice:* before you split a sum, ask whether each half could live alone. If not, work with partial sums and split those.

**A sum is calculated before it exists.** Call S = 1 − 2 + 4 − 8 + … Then S = 1 − 2S, so S = ⅓. The algebra is fine and the result is nonsense, because the terms do not go to 0. *How to notice:* first the look at the terms, then the formula.

**The first terms are taken as evidence.** The dials of Ada and Bo stand at the same place after two presses, and a third of a decibel apart after three. A series shows its character at the far end only. *How to notice:* look at the *formula* of the terms for a large n and not at the first five numbers.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Work out the first four partial sums. Then say whether the series has a sum, and give a reason that covers *all* terms.

- (a) 0.9 + 0.99 + 0.999 + 0.9999 + …
- (b) $$\tfrac12 - \tfrac23 + \tfrac34 - \tfrac45 + \dots$$
- (c) $$(\sqrt2 - 1) + (\sqrt3 - \sqrt2) + (\sqrt4 - \sqrt3) + \dots$$
- (d) $$\tfrac{1}{2} + \tfrac{1}{6} + \tfrac{1}{18} + \tfrac{1}{54} + \dots$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 0.9, 1.89, 2.889, 3.8889. The terms go to 1 and not to 0. No sum.

(b) 0.5, −0.167, 0.583, −0.217. The sizes of the terms go to 1. In the long run the partial sums hop up and down by about 1. No sum.

(c) 0.414, 0.732, 1, 1.236. Here the terms do go to 0. The look at the terms says nothing. But the sum folds up: $$S_n = \sqrt{n+1} - 1$$, and that passes every number. No sum.

(d) 0.5, 0.667, 0.722, 0.741. A geometric series with the ratio ⅓. Its sum is 0.5/(1 − ⅓) = 0.75.

**Check.** (c) for n = 3: √4 − 1 = 1 ✓. (d) The gaps to 0.75 are 0.25, 0.083, 0.028, 0.009, each a third of the one before ✓.

**Answer:** (a), (b) and (c) have no sum. (d) has the sum 0.75.

</details>

**2.** Find heights and fold up.

- (a) $$\sum_{n=1}^{\infty} \left(\frac{1}{\sqrt n} - \frac{1}{\sqrt{n+1}}\right)$$
- (b) $$\sum_{n=1}^{\infty} \ln\frac{n+1}{n}$$
- (c) $$\sum_{n=1}^{\infty} \bigl(\arctan(n+1) - \arctan n\bigr)$$
- (d) $$\sum_{n=2}^{\infty} \frac{2}{n^2 - 1}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The heights are 1/√n. They start at 1 and go to 0. The sum is 1.

(b) ln((n + 1)/n) = ln(n + 1) − ln n. The heights *rise*: $$S_n = \ln(n+1)$$. It has no limit, although the terms go to ln 1 = 0.

(c) Again the heights rise, from arctan 1 = π/4 towards π/2. The sum is π/2 − π/4 = π/4.

(d) 2/(n² − 1) = 1/(n − 1) − 1/(n + 1). These heights are *two* steps apart. Write out the first few:

$$\left(1 - \tfrac13\right) + \left(\tfrac12 - \tfrac14\right) + \left(\tfrac13 - \tfrac15\right) + \dots$$

1 and ½ never find a partner. Everything else cancels in the end. The sum is 1.5.

**Check.** (d): ⅔ + ¼ + 2/15 + 1/12 = 1.133 after four terms. The rest is 1/5 + 1/6 = 0.367, together 1.5 ✓.

**Answer:** (a) 1. (b) No sum. (c) π/4. (d) 3/2.

</details>

**3.** The figure shows the first twelve partial sums of four series.

{% include figure.html name="is-four" caption="The partial sums of four series, in no particular order." %}

- (a) Which picture belongs to which terms? They are $$\tfrac1n$$, $$2 \cdot \left(\tfrac12\right)^{n}$$, $$(-1)^{n+1}\,\tfrac2n$$ and $$(-1)^{n+1}\,\tfrac{n+1}{n}$$.
- (b) Which of them converge?
- (c) How can you see the *terms* in a picture of the partial sums?
- (d) For which one would you not trust the picture?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A climbs quickly to a level: $$2 \cdot \left(\tfrac12\right)^n$$. B hops, and the hops get smaller: $$(-1)^{n+1}\tfrac2n$$. C climbs more and more slowly: $$\tfrac1n$$. D hops, and the hops stay about 1 high: $$(-1)^{n+1}\tfrac{n+1}{n}$$.

(b) A converges to 2. B converges to 2 ln 2 = 1.386. C and D diverge.

(c) The terms are the *steps* from one dot to the next, with their sign. In A, B and C they shrink to 0, in D they do not.

(d) C. It looks as if it were about to settle. It is the harmonic series, and after a million dots it would be at 14.4.

**Check.** The first dot is the first term: 1 for A, 2 for B, 1 for C, 2 for D ✓.

**Answer:** (a) A, B, C, D in the order: geometric, 2/n with changing signs, 1/n, (n + 1)/n with changing signs. (b) A and B. (c) As the steps between the dots. (d) C.

</details>

**4.** Of a series you know only its partial sums: $$S_n = \tfrac{3n}{n+2}$$.

- (a) What is the first term? What is the tenth?
- (b) Find a formula for $$a_n$$.
- (c) What is the sum, and how large is the tail after n terms?
- (d) From which n on are you within 0.01 of the sum? How large is the next term there?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$a_1 = S_1 = 1$$. $$a_{10} = S_{10} - S_9 = \tfrac{30}{12} - \tfrac{27}{11} = 2.5 - 2.4545 = 0.0455$$.

(b) Subtract neighbours and bring them to one bottom:

$$\begin{aligned} a_n &= \frac{3n}{n+2} - \frac{3(n-1)}{n+1} \\[4pt] &= \frac{3n(n+1) - 3(n-1)(n+2)}{(n+1)(n+2)} \\[4pt] &= \frac{6}{(n+1)(n+2)} \end{aligned}$$

(c) $$S_n \to 3$$. The tail is $$3 - \tfrac{3n}{n+2} = \tfrac{6}{n+2}$$.

(d) 6/(n + 2) ≤ 0.01 needs n + 2 ≥ 600, so n = 598. The next term is 6/(600 · 601) = 0.0000166. The tail is six hundred times as large as the next term.

**Check.** The formula of (b) gives 6/(2 · 3) = 1 for n = 1 and 6/(11 · 12) = 0.0455 for n = 10 ✓.

**Answer:** (a) 1 and 0.0455. (b) $$\tfrac{6}{(n+1)(n+2)}$$. (c) 3; the tail is $$\tfrac{6}{n+2}$$. (d) From n = 598 on; the next term is 0.0000166.

</details>

**5.** True or false? Give a reason or an example against it.

- (a) If $$\sum a_n$$ converges, then so does $$\sum 1000\,a_n$$.
- (b) If $$\sum a_n$$ and $$\sum b_n$$ both diverge, then $$\sum (a_n + b_n)$$ diverges.
- (c) If all terms are positive and no partial sum is ever above 100, then the series converges.
- (d) If all partial sums lie between −1 and 1, then the series converges.
- (e) If $$a_n > 0$$ and $$\sum a_n$$ converges, then so does $$\sum a_n^2$$.
- (f) If the terms go to 0 and the partial sums go up and down, then the series converges.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) True. Every partial sum is multiplied by 1,000, and so is the limit.

(b) False. Take $$a_n = 1$$ and $$b_n = -1$$. The sum of both is 0 + 0 + 0 + …

(c) True. The partial sums climb and have a ceiling.

(d) False. 1 − 1 + 1 − 1 + … has the partial sums 1, 0, 1, 0. A ceiling helps only if the way goes up all the time.

(e) True. The terms go to 0, so from some place on they are below 1. There $$a_n^2 < a_n$$. So the partial sums of the squares have a ceiling.

(f) False. Go up from 0 to 1 in one step, down to 0 in two steps of ½, up in three steps of ⅓, down in four of ¼, and so on. The steps go to 0. The partial sums walk between 0 and 1 for ever.

**Check.** Test (f) on its first terms: 1, −½, −½, ⅓, ⅓, ⅓. The partial sums are 1, ½, 0, ⅓, ⅔, 1 ✓.

**Answer:** (a), (c) and (e) are true. (b), (d) and (f) are false.

</details>

### In the wild

**6.** *Trying again.* A weather station in the mountains sends its data over a weak radio link. If a message does not get through, the station waits 1 second and tries again, then it waits 2 seconds, then 4, always twice as long. Each try fails with the probability p, whatever happened before.

- (a) With what probability does the station have to wait for the n-th time? How long is that wait? Write the mean total waiting time as a series.
- (b) How long is it for p = 0.3 and for p = 0.45?
- (c) In a storm p goes up to 0.5, and later to 0.6. What happens to the mean? Every message still gets through in the end. How do these two facts fit together?
- (d) The maker changes the program: no wait is ever longer than 64 seconds. What is the mean for p = 0.6 now?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) There is an n-th wait if the first n tries have failed. The probability for that is pⁿ. The wait lasts $$2^{n-1}$$ seconds. So the mean is

$$\sum_{n=1}^{\infty} 2^{n-1} p^n = p + 2p^2 + 4p^3 + \dots$$

This is geometric with the first term p and the ratio 2p.

(b) If 2p < 1, the sum is p/(1 − 2p). For p = 0.3 it is 0.3/0.4 = 0.75 seconds. For p = 0.45 it is 0.45/0.1 = 4.5 seconds.

(c) For p = 0.5 the ratio is 1, and every term is ½. For p = 0.6 the terms even grow. The mean has no value: it is above every number. Still, each single message gets through, because 0.6ⁿ goes to 0. A long wait is rare. But it is so long that it counts more than all the short ones together. In practice you would see mostly short delays, and once in a while the station is silent for a day.

(d) The first seven waits are 1, 2, 4, …, 64 seconds. They give

$$0.6 \cdot \frac{1.2^7 - 1}{1.2 - 1} = 0.6 \cdot 12.916 = 7.75$$

From the eighth on every wait lasts 64 seconds, and 0.6⁸ + 0.6⁹ + … = 0.6⁸/0.4 = 0.04199. That gives 64 · 0.04199 = 2.69. Together 10.4 seconds. One line in the program has turned "no mean" into ten seconds.

**Check.** The new ratio after the seventh wait is p itself, and p < 1 always. So with a longest wait there is a mean for every p below 1 ✓.

**Answer:** (a) pⁿ, $$2^{n-1}$$ seconds, $$\sum 2^{n-1}p^n$$. (b) 0.75 s and 4.5 s. (c) No mean from p = 0.5 on; rare waits are too long. (d) 10.4 s.

</details>

**7.** *Fuel on the ice.* A tractor in the Arctic can carry fuel for 400 kilometres, in its tank and on its sledge together. At the base there is as much fuel as you like. On the way there is none. But the crew may lay down fuel on the way and come back for more. They need not return in the end.

- (a) They have two full loads. First they drive out x kilometres, leave fuel there and return. How far out can they get in all? How should they choose x?
- (b) With n loads the first stretch is driven n times out and n − 1 times back. They choose it so that exactly one load is used up on it. How long is it? How far do they get in all?
- (c) How many loads do they need for 800 kilometres, and how many for 1,000?
- (d) Is there a distance that cannot be reached? The sum 1 + ⅓ + … + 1/(2n − 1) is close to ½ ln n + 0.982. How many loads are needed for 1,600 and for 2,000 kilometres?
- (e) Now they must also come back to the base. Find the new series. How many loads do 800 kilometres cost now?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Measure distances in full loads, so 1 is 400 kilometres. The first trip carries 1 out, uses x, needs x for the way back, and leaves 1 − 2x. The second trip arrives with 1 − x. Together that is 2 − 3x. The tractor can take only one full load along from there. So 2 − 3x = 1, x = ⅓. They get to ⅓ + 1 = 4/3 loads, 533 kilometres. A larger x wastes the third crossing, a smaller one leaves fuel behind that nobody can carry.

(b) The stretch is driven 2n − 1 times. If it uses one load in all, it is 1/(2n − 1) long. At its end there are n − 1 loads, and the game begins again with one load less. So

$$1 + \frac13 + \frac15 + \dots + \frac{1}{2n-1}$$

in units of 400 kilometres. The first load that is used up belongs to the *last* term of this sum.

(c) 800 kilometres are 2 units. The partial sums are 1, 1.333, 1.533, 1.676, 1.787, 1.878, 1.955, 2.022. So 8 loads. For 1,000 kilometres you need 2.5: the sum is 2.480 with 20 loads and 2.504 with 21. So 21 loads.

(d) No. Every second term of the harmonic series is left out, but the rest still has no end (Step 6). But look at the price. For 1,600 kilometres, 4 units: ½ ln n = 3.018, so n = $$e^{6.036}$$, about 420. For 2,000 kilometres n = $$e^{8.036}$$, about 3,100. Each further 400 kilometres costs e² = 7.4 times as many loads.

(e) The first stretch is now driven 2n times, n out and n back. So the distance is ½ + ¼ + ⅙ + … + 1/(2n) = ½ $$H_n$$. For 2 units $$H_n$$ must reach 4. $$H_{30} = 3.995$$ and $$H_{31} = 4.027$$: 31 loads.

{% include figure.html name="is-depots" caption="The depots for eight loads. On each stretch exactly one load is used up. The more crossings a stretch needs, the shorter it must be." %}

**Check.** For n = 2 formula (b) gives 1 + ⅓, as in (a) ✓. With one load and a return, (e) gives ½: half a load out, half back ✓.

**Answer:** (a) 533 km with x = 133 km. (b) 1/(2n − 1) loads; 400 · (1 + ⅓ + … + 1/(2n − 1)) km. (c) 8 and 21. (d) No; about 420 and 3,100. (e) ½ + ¼ + … + 1/(2n); 31 loads.

</details>

**8.** *The doubling coin.* At a fair there is this game. You toss a coin until it shows heads for the first time. If that happens at the first toss, you get 2 dollars, at the second 4, at the third 8, and so on. One game costs 15 dollars. A friend has read that the mean prize is infinite and wants to borrow money from you to play all evening.

- (a) Show that your friend has calculated correctly.
- (b) In how many games out of 100 do you win more than the 15 dollars?
- (c) The owner of the stall has 1,000 dollars in the cash box. So the highest prize that can be paid is 512 dollars, and whoever would get more gets 1,000. What is the mean prize now?
- (d) What if a bank with a million dollars stood behind the stall? Every prize up to 524,288 dollars is paid in full, and above that a million.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Heads for the first time at toss n has the probability 1/2ⁿ, and the prize is 2ⁿ. Each term of the mean is 2ⁿ · 1/2ⁿ = 1. The series 1 + 1 + 1 + … has no sum.

(b) More than 15 means 16 or more, so the first three tosses are tails. The probability is ⅛: 12 or 13 games out of 100.

(c) 512 = 2⁹. The first nine terms give 1 each, together 9. The probability of nine tails in a row is 1/512, and then there are 1,000 dollars: 1.95. The mean is 10.95 dollars. The game costs 15, so it is a good game for the owner.

(d) 524,288 = 2¹⁹, which gives 19. After that comes 1,000,000/524,288 = 1.91. The mean is 20.9 dollars. A bank that is a thousand times as rich makes the game only ten dollars better.

**Check.** Ten more doublings are a factor of 1,024 in money and exactly 10 further terms of the size 1: 20.9 − 10.95 ≈ 10 ✓.

**Answer:** (a) Every term is 1. (b) 12 or 13. (c) 10.95 dollars. (d) 20.9 dollars. Do not lend the money: the infinite mean rests on prizes that nobody can pay.

</details>

**9.** *Three colleagues, three mistakes.* Find the wrong step in each and give the right result.

- (a) "$$\tfrac{1}{1 \cdot 3} + \tfrac{1}{3 \cdot 5} + \tfrac{1}{5 \cdot 7} + \dots$$ folds up, since $$\tfrac{1}{(2n-1)(2n+1)} = \tfrac{n}{2n-1} - \tfrac{n+1}{2n+1}$$. The first height is 1. So the sum is 1."
- (b) "I have added up 1/n² for n = 1 to 1,000 and got 1.643935. The next term is 0.000001. So 1.64393 is right to five decimal places."
- (c) "S = 1 − ½ + ⅓ − ¼ + … I sort the terms: (1 − ½) − ¼ + (⅓ − ⅙) − ⅛ + (⅕ − 1/10) − 1/12 + … The brackets are ½, ⅙, 1/10. So S = ½ − ¼ + ⅙ − ⅛ + … = ½(1 − ½ + ⅓ − …) = ½ S. So S = 0."

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The splitting is correct: n(2n + 1) − (n + 1)(2n − 1) = 1. But the heights n/(2n − 1) do not go to 0. They go to ½. The sum is 1 − ½ = ½.

(b) The tail after 1,000 terms lies between 1/1,001 and 1/1,000. So the third decimal place is already wrong. Add the tail: 1.643935 + 0.0009995 = 1.644934, and now six decimals are right.

(c) The order was changed. For each positive term two negative ones are taken. The calculation is correct from there on, but it shows something else: *the series in the new order* has half the sum of the old one. The formula of this lesson agrees: ln 2 + ½ ln(1/2) = ½ ln 2 = 0.347. From "the new sum is half the old one" nothing follows about S. S = ln 2.

**Check.** (a) ⅓ + 1/15 + 1/35 = 0.4286, on the way to 0.5 and not to 1 ✓. (c) The partial sums of the old series after 1 and 2 terms are 1 and 0.5. All later ones lie between these two, so S cannot be 0 ✓.

**Answer:** (a) The last height is ½; the sum is ½. (b) The tail is about 0.001; the value is 1.64493. (c) The new order changes the sum; S = ln 2.

</details>

**10.** *Tiles from one plate.* From a square glass plate of 1 metre by 1 metre a workshop wants to cut square tiles with the sides ½, ⅓, ¼, ⅕, … metre, one of each kind, without an end.

- (a) Put the tiles with the sides ½ and ⅓ into the first row, ¼ to 1/7 into the second, ⅛ to 1/15 into the third. Show that every row fits, and that all the rows together fit on the plate.
- (b) What does that prove about ¼ + ⅑ + 1/16 + …, and about Cleo's hearing aid?
- (c) What share of the glass is left over?
- (d) All edges are to be sealed with tape. How much tape do the first 100 tiles need? How many tiles can be sealed with 100 metres? How much tape does the endless set need?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Row k begins with the tile $$1/2^k$$ and ends just before $$1/2^{k+1}$$. That is $$2^k$$ tiles, and none is wider than $$1/2^k$$. So together they are at most 1 metre wide. The row is as high as its first tile, $$1/2^k$$. The heights are ½ + ¼ + ⅛ + … = 1. All rows fit.

{% include figure.html name="is-tiles" caption="The first four rows of tiles. Each row is half as high as the one before and holds twice as many tiles." %}

(b) The areas of the tiles are ¼, ⅑, 1/16, … They lie next to each other on a plate of area 1. So their sum exists and is at most 1. Then 1 + ¼ + ⅑ + … is at most 2, and Cleo's volume can never get above 4 · 2 = 8 decibels, whatever the exact value is.

(c) The exact sum of the areas is 1.6449 − 1 = 0.6449. So 35.5 per cent of the glass is left over.

(d) A tile of side 1/n has the edge 4/n. For the first 100 tiles, n = 2 to 101, that is 4 · ($$H_{101}$$ − 1) = 4 · 4.197 = 16.8 metres. For 100 metres $$H_n$$ must reach 26. With $$H_n$$ ≈ ln n + 0.5772 that is n = $$e^{25.42}$$, about 110 billion tiles. The endless set needs endlessly much tape, although it lies on one square metre.

**Check.** The second row holds ¼ + ⅕ + ⅙ + 1/7 = 0.76 metres, below 1 ✓.

**Answer:** (a) Row k: at most 1 m wide and $$1/2^k$$ m high; heights together 1 m. (b) The sum is at most 1, so Cleo stays below 8 dB. (c) 35.5 %. (d) 16.8 m; about 110 billion tiles; no amount is enough.

</details>

### Stretch

**11.** *A quicker way to the same number.* The series S = 1 + ¼ + ⅑ + … is slow. Take something away from it whose sum you know.

- (a) Show that $$\tfrac{1}{n^2} - \tfrac{1}{n(n+1)} = \tfrac{1}{n^2(n+1)}$$. What does that give for S?
- (b) Show with the heights $$h_n = \tfrac{1}{2n(n+1)}$$ that $$\sum \tfrac{1}{n(n+1)(n+2)} = \tfrac14$$. Do the trick a second time.
- (c) Add five terms of the original series and five terms of the one from (b). How far is each from 1.644934?
- (d) How many terms of the original series give the same precision as five terms of the new one?
- (e) Do it a third time. The sum of $$\tfrac{1}{n(n+1)(n+2)(n+3)}$$ is 1/18. Look at the three numbers that you have split off. What do you notice?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Bring both to one bottom: (n + 1 − n)/(n²(n + 1)). The sum of 1/(n(n + 1)) is 1. So

$$S = 1 + \sum_{n=1}^{\infty} \frac{1}{n^2(n+1)}$$

(b) $$h_n - h_{n+1} = \tfrac{(n+2) - n}{2n(n+1)(n+2)} = \tfrac{1}{n(n+1)(n+2)}$$. The first height is ¼, the last is 0. Now

$$\begin{aligned} & \frac{1}{n^2(n+1)} - \frac{1}{n(n+1)(n+2)} \\[4pt] &\quad = \frac{(n+2) - n}{n^2(n+1)(n+2)} \\[4pt] &\quad = \frac{2}{n^2(n+1)(n+2)} \end{aligned}$$

and so S = 1 + ¼ + Σ 2/(n²(n + 1)(n + 2)).

(c) The original: 1.4636, off by 0.1813. The new one: the five terms are 0.33333, 0.04167, 0.01111, 0.00417, 0.00190. With 1.25 that makes 1.6422, off by 0.0028.

(d) The tail of the original is about 1/n. For 0.00275 you need n = 363 terms.

(e) The difference of 2/(n²(n + 1)(n + 2)) and 2/(n(n + 1)(n + 2)(n + 3)) is 6/(n²(n + 1)(n + 2)(n + 3)). What is split off is 2 · 1/18 = ⅑. The three numbers are 1, ¼, ⅑. They are the terms of the series itself! After three rounds the rest is quick: five terms bring you to 1.6442, off by 0.0008.

**Check.** In (a) the terms fall like 1/n³ and in (b) like 2/n⁴. The faster the terms fall, the smaller the tail ✓.

**Answer:** (a) 1 + Σ 1/(n²(n + 1)). (b) 1 + ¼ + Σ 2/(n²(n + 1)(n + 2)). (c) 0.1813 and 0.0028. (d) 363. (e) They are 1, 1/2², 1/3².

</details>

**12.** *How to keep a file for ever.* An archive keeps copies of a file on separate disks. Within a year each disk is lost with the probability 1/10, whatever happens to the others. At the end of the year the lost copies are made again from those that are left. If all copies are lost in the same year, the file is gone.

- (a) The archive keeps 3 copies. What is the risk per year? What is the chance that the file is still there after 1,000 years, and what happens in the long run?
- (b) Every year the archive adds a copy: n + 2 copies in year n. Show that the chance that the file survives *for ever* is at least 99.8 per cent. (Use: (1 − a)(1 − b) ≥ 1 − a − b for a, b ≥ 0.)
- (c) Let $$q_n$$ be the risk in year n, with $$0 \le q_n < 1$$. Show: if $$\sum q_n$$ diverges, the chance to survive n years goes to 0. If $$\sum q_n$$ converges, it stays above some positive number. (Use $$1 - q \le e^{-q}$$.)
- (d) One copy more every year is expensive. Show that 3 + 2 log₁₀ n copies in year n, rounded up, are enough for the same 99.8 per cent. How many are that in the year 1,000?
- (e) What about 3 + log₁₀ n copies? Judge it as a mathematician and as the head of the archive.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) (1/10)³ = 0.001 per year. After 1,000 years the chance is 0.999¹⁰⁰⁰ = 0.368. In the long run it goes to 0. A *constant* risk, however small, always wins.

(b) In year n the risk is $$10^{-(n+2)}$$: 0.001, 0.0001, … Use the hint again and again: the product of all (1 − $$q_n$$) is at least 1 minus the sum of all risks. That sum is 0.001 · 1/(1 − 0.1) = 0.00111. So the chance is at least 0.99889 for every number of years.

(c) If the series diverges: the chance after n years is

$$(1 - q_1)(1 - q_2) \cdots (1 - q_n) \le e^{-(q_1 + \dots + q_n)}$$

The exponent goes to −∞, so the chance goes to 0. If it converges: go so far out that the tail of $$\sum q_n$$ is below ½. From there on the hint gives a product of at least ½. The years before that are finitely many factors, each above 0, so their product is some positive number c. The chance stays above c/2.

(d) $$10^{-(3 + 2\log_{10} n)} = \tfrac{0.001}{n^2}$$. The sum of these risks is at most 0.001 · 1.645 = 0.0016. So the file survives for ever with a chance of at least 99.8 per cent. In the year 1,000 that takes 3 + 6 = 9 copies.

(e) Now the risk is 0.001/n. If you round up, you add less than one copy, so the risk is still more than 0.0001/n. In both cases the sum diverges. So a mathematician says: one day the file will be gone, for certain. But the sum of the risks is at most 0.001 $$H_n$$. It cannot reach 1 before $$H_n$$ is 1,000, and that takes about $$e^{999}$$ years. The head of the archive may sleep well. "Diverges" says what happens in the end, and nothing about when.

**Check.** For the trucks of Example 1: the risks of Ashford are ½ + ⅓ + …, which diverges, and all trucks close. Those of Bellmar add up to 0.645, and half of the trucks stay ✓.

**Answer:** (a) 0.001; 36.8 %; it goes to 0. (b) At least 99.889 %. (c) See above. (d) 9 copies in the year 1,000. (e) In theory lost, in practice safe for longer than the world exists.

</details>

**13.** *Any sum you like.* Take the numbers 1, −½, ⅓, −¼, … once more.

- (a) With p positive and q negative terms per round the sum is ln 2 + ½ ln(p/q). Which p and q bring you close to 2?
- (b) Here is a recipe that hits 2 exactly. Take positive terms, in their order, until the partial sum is above 2. Then take negative terms until it is not above 2. Then positive ones again, and so on. Which are the first ten terms? What is the partial sum after each change?
- (c) Why does this recipe never get stuck? Why does every number get its turn? Why do the partial sums close in on 2?
- (d) Try the recipe on 1 − ¼ + ⅑ − 1/16 + … What goes wrong? The positive terms 1 + ⅑ + 1/25 + … have the sum π²/8 = 1.2337, and the negative ones have the size π²/24 = 0.4112.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) ½ ln(p/q) = 2 − 0.6931 = 1.3069, so p/q = $$e^{2.6137}$$ = 13.65. Take 41 positive and 3 negative terms per round: ln 2 + ½ ln(41/3) = 2.0006.

(b) 1 + ⅓ + ⅕ + 1/7 + 1/9 + 1/11 + 1/13 + 1/15 = 2.0218. That is above 2 for the first time. Then −½ gives 1.5218. Now positive terms again, the tenth is 1/17. It takes until 1/41 to get above 2: 2.0041. Then −¼, 1.7541. Then up to 1/69: 2.0094.

(c) It never gets stuck because both heaps are endless. Wherever you are, the remaining positive terms are enough to get above 2, and the remaining negative ones are enough to get back. Every number has its turn, because at each change at least one term is taken from the other heap, and always the next one in line. And the partial sums overshoot 2 by at most the term that was taken last. These terms go to 0, so the overshoot does too.

(d) The positive heap is finite. Even all positive terms together only get to 1.234. You would take positive terms for ever, never get above 2, and no negative term would ever have its turn. This series converges absolutely. Its sum is 1.2337 − 0.4112 = 0.8225 in every order.

**Check.** (b) 2.0218 − 2 = 0.0218 is below 1/15 = 0.067, and 2.0041 − 2 = 0.0041 is below 1/41 = 0.024 ✓.

**Answer:** (a) For example p = 41, q = 3. (b) 1 to 1/15, then −½, then 1/17; 2.0218, 1.5218, 2.0041, 1.7541. (c) Both heaps are endless and the terms go to 0. (d) The positive heap is finite; the sum is 0.8225 in every order.

</details>

## In a paper

**The paper.** Herbert Robbins and Sutton Monro, "A Stochastic Approximation Method", *The Annals of Mathematical Statistics* 22, 1951. Eight pages. Most of the programs that learn from examples today use a descendant of its method.

**The question.** You turn a dial, x. The answer that comes back is noisy: at the same setting it is different each time. Only its *mean* M(x) rises with x, and nobody tells you how. In the words of the authors,

> it is desired to find the solution x = θ of the equation M(x) = α, where α is a given constant.

A hearing test is an example. At the level x a tone is played, and the listener says yes or no. Near the threshold the answer is a matter of luck. You are looking for the level at which half of the tones are heard.

**The method.** Try the level $$x_n$$, look at the answer $$y_n$$, and take a step:

$$x_{n+1} - x_n = a_n\,(\alpha - y_n)$$

Was the answer too high, go down. Was it too low, go up. The numbers $$a_n$$ are chosen before the test begins. For a yes or no (1 or 0) and α = ½ every step has the size $$a_n/2$$. That is the hearing aid from the beginning of this lesson, but now the wearer sometimes presses the wrong button.

If the $$a_n$$ do not shrink, x will tremble for ever. If they shrink too fast, x gets stuck on the way. So how fast may they shrink? The answer is two conditions on two series:

$$\sum_{n=1}^{\infty} a_n^2 < \infty \qquad\text{and}\qquad \sum_{n=1}^{\infty} a_n = \infty$$

{% include figure.html name="is-steps" caption="One hearing test with three rules for the steps, all from the level 60. The listener's threshold is 30. Steps that halve run out on the way, steps of the same size never come to rest." %}

**How the proof runs.** Let $$b_n$$ be the mean of the squared distance $$(x_n - \theta)^2$$, taken over many tests. Square one step and take the mean. Two things happen:

$$b_{n+1} - b_n = a_n^2\,e_n - 2\,a_n d_n$$

The first part is the *damage by noise*. $$e_n$$ is the mean of $$(y_n - \alpha)^2$$, and it has a ceiling. Call it C. The second part is the *pull* towards θ. $$d_n$$ is never negative, because on the average the steps go the right way.

Now the authors sum up all steps from 1 to n. The left side folds up, and since $$b_{n+1}$$ cannot be negative,

$$\begin{aligned} 2\sum_{j=1}^{n} a_j d_j &\le b_1 + \sum_{j=1}^{n} a_j^2 e_j \\[4pt] &\le b_1 + C \sum_{j=1}^{\infty} a_j^2 \end{aligned}$$

The right side is a fixed number, by the first condition. So the partial sums of the pulls climb and have a ceiling. From this the paper concludes:

> Hence the positive-term series … converges.

That is Step 5 of this lesson. And then all of $$b_n$$ converges, being a start plus one convergent series minus another.

It is not yet clear that $$b_n$$ goes to 0. For that comes the second condition. Suppose that the pull is at least in proportion to the damage that is left: $$d_n \ge k\,b_n$$. If $$b_n$$ stayed above some ε > 0 for ever, then $$\sum a_n d_n$$ would be at least $$k\varepsilon \sum a_n$$, and that is endless. But it was just shown to converge. So $$b_n$$ comes below every ε, and as it has a limit, the limit is 0.

So each condition has its own task. $$\sum a_n^2 < \infty$$ says: *all the noise together does only finite damage*. $$\sum a_n = \infty$$ says: *there is always enough step left to get anywhere*.

**Two things to notice in the print.** Where the pull is weaker far away, the authors ask for more than $$\sum a_n = \infty$$. Their condition (26) is

$$\sum_{n=2}^{\infty} \frac{a_n}{a_1 + \dots + a_{n-1}} = \infty$$

"It follows from (26) that" $$\sum a_n = \infty$$, they write. That sounds as if (26) were the stronger demand. In part (c) you show that it is not: each follows from the other. And on page 406 "all the hypotheses of Theorem 4 are satisfied". The paper has only two theorems. It must be Theorem 2.

**Work it.**

- (a) A tester uses $$a_n = 20 \cdot \left(\tfrac12\right)^n$$ with yes or no and α = ½. She starts at the level 60. Which thresholds can she never find, whatever the listener answers?
- (b) The paper calls $$a_n = \tfrac1n$$ a good choice. Check both conditions. With $$a_n = \tfrac{2}{n}$$ and the start at 60, how many tones does it take at least to get to 30?
- (c) Show: if $$\sum a_n$$ diverges ($$a_n > 0$$), then the series in (26) diverges too. (Look at a block of terms in which the total $$a_1 + \dots + a_n$$ doubles.)
- (d) Every $$a_n$$ that lies between c′/n and c″/n satisfies both conditions. This is the form (30) of the paper. The authors call each sequence that satisfies them "a sequence of type 1/n", "whether or not it is of the form (30)". Is there any of the other kind? Test $$n^{-3/4}$$, $$n^{-1/2}$$ and $$n^{-2}$$.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Each step has the size $$a_n/2$$, so all steps together are ½ · 20 · (½ + ¼ + …) = 10. She can only get to levels between 50 and 70. Everything else is out of reach, and the numbers on her screen will still settle nicely.

(b) Σ 1/n² converges, by the ceiling of Step 5. The paper gives the exact value π²/6. Σ 1/n diverges. Both conditions hold. With 2/n the steps have the size 1/n, so to get 30 levels down $$H_n$$ must reach 30. That is n = $$e^{30 - 0.577}$$, about 6 · 10¹² tones, even if *every* answer points down. Both conditions hold and the rule is useless. A convergence theorem promises the end of the road and not the length.

(c) Write $$S_n = a_1 + \dots + a_n$$. Since $$S_n$$ passes every number, you can go from any place N on to a place M with $$S_M \ge 2 S_N$$. In this block all bottoms are at most $$S_M$$. So the block gives at least

$$\frac{a_{N+1} + \dots + a_M}{S_M} = \frac{S_M - S_N}{S_M} \ge \frac12$$

There are endlessly many such blocks, one after the other. This is the old proof for the harmonic series, for any series at all. The other direction is easier: all bottoms are at least $$a_1$$. So if $$\sum a_n$$ converged, then the series in (26) would too.

(d) Compare with areas (lesson 10.13). $$\sum n^{-p}$$ converges for p > 1 and diverges for p ≤ 1. For $$n^{-3/4}$$ the squares are $$n^{-3/2}$$, which converges, and the terms themselves diverge. Both hold, although this rule does not lie between c′/n and c″/n. For $$n^{-1/2}$$ the squares are 1/n: the first condition fails. For $$n^{-2}$$ the second fails.

</details>

**Four things for a reader.** When a proof says "summing (14) we obtain", look for what folds up. When a series of positive terms is said to converge, look for the ceiling. When there are two conditions, ask which task each of them has, and what goes wrong without it. And when a condition looks strange, try whether a simpler one says the same.

## In code

Optional. Nothing later depends on it.

The program plays the hearing test of the paper. The listener's threshold is 30, the test starts at 60. For four rules it repeats the test with 200 listeners and prints the typical distance from 30 after 10, 100 and 1,000 tones.

```python
from math import exp, sqrt
from random import Random

QUIET = 30  # the level that this listener hears every second time


def heard(level, dice):
    """One trial: near QUIET the answer is a matter of luck."""
    return dice.random() < 1 / (1 + exp((QUIET - level) / 3))


def hearing_test(step, trials, dice, level=60):
    """Heard: softer. Not heard: louder. Step n has the size step(n) / 2."""
    for n in range(1, trials + 1):
        level += step(n) * (0.5 - heard(level, dice))
    return level


def typical_miss(step, trials, listeners=200):
    """Root of the mean squared distance from QUIET over many tests."""
    dice = Random(1951)
    ends = [hearing_test(step, trials, dice) for _ in range(listeners)]
    return sqrt(sum((x - QUIET) ** 2 for x in ends) / listeners)


def table(rules):
    print(f"{'step n':<14}" + "".join(f"{n:>9}" for n in (10, 100, 1000)))
    for name, step in rules:
        row = [typical_miss(step, n) for n in (10, 100, 1000)]
        print(f"{name:<14}" + "".join(f"{miss:>9.2f}" for miss in row))


if __name__ == "__main__":
    table([
        ("always 10", lambda n: 10),
        ("20 * 0.5^n", lambda n: 20 * 0.5 ** n),
        ("40 / n^2", lambda n: 40 / n**2),
        ("40 / n", lambda n: 40 / n),
    ])
```

```text
step n               10      100     1000
always 10          4.00     3.61     4.00
20 * 0.5^n        20.01    20.01    20.00
40 / n^2           2.85     2.25     2.24
40 / n             2.71     0.87     0.27
```

Steps that stay the same tremble around the target for ever, 4 levels away on the average. Steps that halve can cover 10 levels and need 30, so they are stuck at a distance of 20. The rule 40/n² has a total of 20 · 1.645 = 32.9 levels, just enough to get there. But after that nothing is left to correct the mistakes with, and it never gets better than 2.2. Only 40/n goes on improving, and a hundred times as many tones make it ten times as good.

**Your turn.** Try $$40/n^{1/2}$$, $$40/n^{3/4}$$ and 2/n beside 40/n. The first violates the condition on the squares. Does it fail? The last one satisfies everything. Does it work?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.


table([
    ("40 / n^0.5", lambda n: 40 / n**0.5),
    ("40 / n^0.75", lambda n: 40 / n**0.75),
    ("40 / n", lambda n: 40 / n),
    ("2 / n", lambda n: 2 / n),
])
```

```text
step n               10      100     1000
40 / n^0.5         4.96     2.75     1.36
40 / n^0.75        3.66     1.44     0.59
40 / n             2.71     0.87     0.27
2 / n             27.07    24.81    22.52
```

$$40/n^{1/2}$$ violates the first condition and gets better all the same, only more slowly. The conditions of the theorem are *enough* for success. Nobody said that they are needed. In fact, where the pull grows in proportion to the distance, it is enough that the steps go to 0 while their sum has no end. And 2/n, with every condition satisfied, is still 22 levels away after 1,000 tones. A theorem about the limit does not know your deadline.

</details>
