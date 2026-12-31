---
title: "Tail Bounds"
description: "How large must a boiler be if you only know what 200 guests use on the average? You learn to give promises about rare events that hold whatever the curve looks like: Markov from the average alone, Chebyshev from the scatter, Hoeffding and Chernoff from independence and limits. All of them are one idea, a lid over a stair. You learn why a whole year of mornings costs hardly more than a single one, what papers mean by 'with high probability', and when such a promise is worth nothing. In the paper a table of a few thousand counters keeps count of millions of things."
level: Beginner
time: 5 h
math: true
prereqs:
  - /math/probability-and-statistics/the-normal-distribution-in-one-and-many-dimensions/
  - /math/probability-and-statistics/variance-and-covariance/
next:
  - /math/probability-and-statistics/the-law-of-large-numbers-and-the-central-limit-theorem/
---

## The problem

A hotel with 200 guests gets a new boiler. Between seven and eight in the morning everybody wants to take a shower, and what is in the tank at seven must last for the hour. From the water bills you know one number: *a guest uses 40 litres in this hour on the average.* Some use nothing, since they sleep. Some stay under the shower and sing.

200 · 40 = 8,000 litres. But with a tank of 8,000 litres the water would run out on about every second morning. The hotel says: once in a hundred mornings is acceptable, not more.

**How large must the tank be?**

You do not know the distribution. You may not say "it is a bell", for nobody has checked. You only have an average. Can you promise anything at all?

You can. And with each further thing that you learn about the guests, the tank becomes smaller. At the end of this lesson it has shrunk to a seventy-fifth of its first size, and not a single guess was needed.

## Building the idea

### Step 1: What the average alone can promise

Take a morning on which the 200 guests use just their 8,000 litres. How many of them can use 120 litres or more? Suppose it were 67. Then these 67 alone would use at least 67 · 120 = 8,040 litres. That is more than all 200 together. So it can be at most 66, one third.

You needed only two things: the average, and that *nobody uses less than nothing*. In general, for a quantity X that is never negative:

$$P(X\ge a)\le\frac{E(X)}{a}$$

This is **Markov's inequality**. In words: at most half of them can have twice the average, at most a tenth ten times the average. *Not more, no matter what the distribution looks like.*

Now use it for the tank. X is the use of all guests in one morning, with the average 8,000. We want E(X)/a = 0.01, so a = 800,000 litres.

That is a swimming pool. The promise is true, and it is useless. But do not blame Markov. Imagine a hotel in which on 99 mornings nobody uses any water, and on the hundredth morning the guests use 800,000 litres. Its average is 8,000 as well. *From the average alone you cannot tell this hotel from yours.* So nobody can promise more than Markov does.

### Step 2: The scatter helps

You measure for a few weeks. One guest scatters around the 40 litres with a standard deviation of 25 litres, and the guests do not influence each other. So the total has the standard deviation 25 · √200 = 354 litres.

How do we use this? With a trick that is used again and again in this lesson: *Markov's inequality holds for every quantity that is not negative. So choose a clever one.* The squared distance from the average is never negative, and its average is the variance. Being kσ away or further means that the squared distance is at least k²σ². So

$$P\bigl(\lvert X-\mu\rvert\ge k\sigma\bigr)\le\frac{\sigma^2}{k^2\sigma^2}=\frac1{k^2}$$

This is **Chebyshev's inequality**. Beyond 2σ lies at most a quarter, beyond 3σ at most a ninth, beyond 10σ at most a hundredth. For a bell it would be far less. But this holds for *everything* that has a standard deviation.

For the tank: k = 10, and 8,000 + 10 · 353.6 = 11,536 litres. *One more number about the guests, and the swimming pool has become a tank.*

Often you want it for an average of n independent values. It has the variance σ²/n, so

$$P\bigl(\lvert\bar X-\mu\rvert\ge\varepsilon\bigr)\le\frac{\sigma^2}{n\,\varepsilon^2}$$

Take enough values, and the average comes as close to μ as you like, with a chance as near to 1 as you like. We shall come back to this in lesson 14.10.

### Step 3: A lid over a stair

Look at what we did. Draw the function that is 0 to the left of a and 1 from a on: a stair. Its average is P(X ≥ a), since it is the switch of this event. Now draw any other function that lies *nowhere below the stair*: a lid. Then the average of the lid is at least the average of the stair. That is all.

{% include figure.html name="tb-lids" caption="Three lids over the same stair. A straight line gives Markov, a parabola gives Chebyshev, and an exponential curve gives Chernoff. The chance is at most the average height of the lid." %}

Markov's lid is the line x/a. To the left of 0 this line runs *below* the stair, so it is a lid only if X is never negative. There you see Markov's condition. Chebyshev's lid is a parabola around the average. A good lid lies low where most of the values are. So take one that falls much faster to the left:

$$P(X\ge a)\le E\bigl(e^{s(X-a)}\bigr)\quad\text{for } s>0$$

You may choose s as you like, and you choose the one that makes the right side smallest. This is the **Chernoff bound**.

Why just this curve? Because the total is a sum, and the exponential function turns a sum into a product. For independent guests the average of the product is the product of the averages. *One hard question about 200 guests becomes 200 easy questions about one guest.*

If all you know about a guest is an upper and a lower limit, the calculation can be done once and for all. You find it in the next section. Let S be the sum of n independent values, each of them between a and b. Then

$$P\bigl(S-E(S)\ge t\bigr)\le e^{-2t^2/\left(n(b-a)^2\right)}$$

This is **Hoeffding's inequality**. For the average of n values between 0 and 1 it reads

$$P\bigl(\bar X-\mu\ge\varepsilon\bigr)\le e^{-2n\varepsilon^2}$$

and the same holds for the other side. If you want both sides at once, take it twice.

Back to the hotel. The showers have a timer, and nobody gets more than 120 litres. So a = 0, b = 120, and we want the right side to be 0.01:

$$\begin{aligned} \frac{2t^2}{200\cdot120^2} &= \ln 100 \\[4pt] t &= 120\,\sqrt{100\ln100} = 2{,}575 \end{aligned}$$

A tank of 10,575 litres. We did not even need the 25 litres of scatter. The timer and the independence were enough.

{% include figure.html name="tb-tanks" caption="The size of the tank after each step. With the average alone it does not fit into the drawing. The last bar is not a promise but an estimate: it holds if the total is a bell." %}

{% include viz.html type="function-plot" family="promise" %}

*Try it:* you flip a coin n times and want to know how likely it is that the share of heads is too large by the gap. Every line down is a factor of 10. Make n larger and watch which of the promises go down with the truth, and which stay behind.

If a sum counts *rare* things, Hoeffding is wasteful. It knows only the limits 0 and 1, so it must be ready for switches that are on half of the time. If you also know how rare the things are, put that into the exponential lid. If S counts independent events and has the average μ, then for d > 0

$$P\bigl(S\ge(1+d)\mu\bigr)\le e^{-\mu\left((1+d)\ln(1+d)-d\right)}$$

This too is called a Chernoff bound.

### Step 4: A whole year costs hardly more than a morning

Once in a hundred mornings is three or four times a year, and each time there are 200 angry guests. The hotel changes its mind: *the chance that it happens at all during the year shall be at most 1 in 100.*

Now there are 365 bad events, one for each morning. By the union bound of [lesson 14.1](/math/probability-and-statistics/outcomes-events-and-the-rules-of-probability/) their chances add up at most. So give each morning a 365th of the allowance: 0.01/365 = 1/36,500. Nobody has to ask whether the mornings are independent of each other. What do the tools say?

| Tool | One morning | A year |
| --- | --- | --- |
| Markov | 800,000 | 292,000,000 |
| Chebyshev | 11,536 | 75,546 |
| Hoeffding | 10,575 | 11,889 |

Chebyshev collapses. For Hoeffding *365 times as much safety costs 12 per cent more tank*. The reason is the logarithm: in place of ln 100 = 4.6 there is now ln 36,500 = 10.5, and of that you take the root.

{% include figure.html name="tb-year" caption="The tank for 1, 10, 100 and more mornings, with a chance of at most 1 in 100 for all of them together. The scale at the bottom goes in factors of ten. The exponential promise climbs slowly, the other one explodes." %}

This is the reason why exponential bounds are so loved. Something that fails with the chance $$e^{-\text{something}}$$ can be asked for a thousand things at once, or a million, and you pay only with the logarithm.

In papers about algorithms you will read that something holds **with high probability**. It means: the chance of failure is at most 1/n, or 1/n², or in general a power of 1/n that you may choose, where n is the size of the problem. *The larger the problem, the safer.* And you see why one wants to choose the power. If each of n things fails with a chance of at most 1/n², then by the union bound all together fail with at most n · 1/n² = 1/n. With only 1/n for each the sum is 1, and nothing is promised. When you see an ln n in such a result, look for the sentence with the union bound. That is where it usually comes from.

### Step 5: What kind of promise is this?

A bound is *not a forecast*. If Chebyshev says "at most 1 in 100", the truth may be 1 in 10,000. If the total is nearly a bell, then 8,000 + 2.33 · 354 = 8,824 litres would be enough for one morning. The next lesson shows why it very often is nearly a bell. But that is an estimate, and just at the far ends, where the accidents are, it is worst. So an engineer asks first: do I need to know what will happen, or do I need to be sure?

| You know | Use | Chance at most |
| --- | --- | --- |
| X ≥ 0, average | Markov | μ/a |
| average, σ | Chebyshev | 1/k² |
| n independent, limits | Hoeffding | $$e^{-2t^2/(n(b-a)^2)}$$ |
| rare, independent | Chernoff | $$e^{-\mu(\dots)}$$ |
| several bad events | union bound | the sum |

And a promise is only as good as its conditions. The strong ones stand on the word *independent*. If a bus with 50 skiers comes in, and all of them are cold at the same time, then the promise is broken, not by bad luck, but because it was never given for this case.

## Where the formula comes from

**Markov.** Throw away everything below a, and count everything above a only as a:

$$\begin{aligned} E(X) &= \sum_x x\,P(X=x) \\[4pt] &\ge \sum_{x\ge a}x\,P(X=x) \ge a\,P(X\ge a) \end{aligned}$$

The first step needs x ≥ 0. With a density take integrals in place of the sums.

**Chernoff for a walk.** The simplest case first. S is the sum of n independent steps, each of them +1 or −1 with the chance ½. For one step

$$\begin{aligned} E(e^{sX}) &= \tfrac12\left(e^s+e^{-s}\right) \\[4pt] &= 1+\frac{s^2}{2!}+\frac{s^4}{4!}+\frac{s^6}{6!}+\cdots \end{aligned}$$

Compare this with $$e^{s^2/2} = 1+\frac{s^2}{2}+\frac{s^4}{2^2\cdot2!}+\frac{s^6}{2^3\cdot3!}+\cdots$$. The numbers below the lines are never smaller in the first series, since (2k)! contains k! and then k more factors, each at least 2. So $$E(e^{sX})\le e^{s^2/2}$$, and for the sum

$$P(S\ge t)\le e^{-st}\cdot e^{ns^2/2}$$

The exponent −st + ns²/2 is a parabola in s. It is lowest at s = t/n, and there it is −t²/(2n). So

$$P(S\ge t)\le e^{-t^2/(2n)}$$

*It has the form of a bell, and nobody has mentioned a bell.*

**Hoeffding.** Now each value lies somewhere between a and b. Move it so that its average is 0, and call the width w = b − a. The curve $$e^{sx}$$ is bent upwards, so between the two limits it lies below its chord. Therefore *the worst case is a value that is only ever at one of its two limits.* Say it is at the upper one with the chance u, and hence at the lower one with 1 − u. For the average to be 0, the lower limit must be −uw and the upper one (1 − u)w. With h = sw:

$$\begin{aligned} E(e^{sX}) &\le (1-u)\,e^{-uh}+u\,e^{(1-u)h} \\[4pt] &= e^{L(h)} \\[4pt] L(h) &= -uh+\ln\left(1-u+ue^h\right) \end{aligned}$$

How large can L be? L(0) = 0. Also L′(0) = −u + u = 0. And the second derivative is

$$L''(h) = q(1-q),\qquad q=\frac{ue^h}{1-u+ue^h}$$

That is the variance of a switch with the chance q, and it is never more than ¼. By Taylor's formula with its remainder, from [lesson 11.7](/math/series-and-approximation/how-good-is-the-approximation/), L(h) is at most ½ · ¼ · h² = h²/8. So

$$P\bigl(S-E(S)\ge t\bigr)\le e^{-st+ns^2w^2/8}$$

The best choice is s = 4t/(nw²), and it gives $$e^{-2t^2/(nw^2)}$$. For steps of ±1 the width is 2, and we are back at $$e^{-t^2/(2n)}$$. ✓

**Counting rare things.** For a switch with the chance p we have $$E(e^{sX}) = 1+p(e^s-1)$$, and 1 + x is at most $$e^x$$. For the sum of many switches with the average μ this gives $$e^{\mu(e^s-1)}$$. So the exponent is $$-s(1+d)\mu+\mu(e^s-1)$$. Its derivative is 0 for $$e^s=1+d$$, and with that you have the formula of Step 3.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Draw the stair, put a lid on it, take the average of the lid. A line needs the mean, a parabola the variance, an exponential curve independence. For several dangers at once add the chances. And before you trust the result, say aloud what you have assumed about the values, and ask who could break it.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: How many people must you ask?

**Asked.** A town with 60,000 households thinks about a night bus. Which share of the households would use it? The town will ask some of them, chosen at random. The share found shall lie within 4 percentage points of the true share, with a certainty of at least 95 per cent. How many must be asked?

**Plan.** Each answer is a value 0 or 1. So the share found is an average of n independent values between 0 and 1. (Not quite independent, since no household is asked twice. But that only makes the scatter smaller, and both bounds stay true.) Set the bound for both sides equal to 0.05 and solve for n. Do it with Chebyshev and with Hoeffding.

**Work.** *Chebyshev.* The variance of one answer is p(1 − p). We do not know p, that is why we ask. But p(1 − p) is never more than ¼. So

$$\begin{aligned} \frac{1/4}{n\cdot0.04^2} &= 0.05 \\[4pt] n &= \frac{1}{4\cdot0.0016\cdot0.05} = 3{,}125 \end{aligned}$$

*Hoeffding.* Both sides, so twice:

$$\begin{aligned} 2e^{-2n\cdot0.0016} &= 0.05 \\[4pt] n &= \frac{\ln 40}{0.0032} = \frac{3.689}{0.0032} = 1{,}153 \end{aligned}$$

*Twenty questions at once.* The form has room for 20 questions. All 20 shares shall be right within 4 points, together with a certainty of 95 per cent. Then each may go wrong only with 0.05/20 = 0.0025:

$$n = \frac{\ln(2/0.0025)}{0.0032} = \frac{\ln 800}{0.0032} = 2{,}089$$

Not even twice as many people for twenty times as many questions. Chebyshev would ask for 62,500, more than there are households.

**Close.** Put it back: $$2e^{-0.0032\cdot1153}=2e^{-3.69}=0.05$$ ✓. Now look at what is *missing* in the calculation: the 60,000. For a country with 60 million households the answer is the same 1,153. *How sure you are depends on how many you ask, not on how many there are.* And look at what the calculation cannot see. If you call by telephone in the evening, those who work at night do not answer, and they are the very people who want the bus. The bound protects against bad luck, not against a bad list.

### Example 2: Your move. The box for returned books

At night a library takes back books through a slot in the wall. They fall into a box. On the average 60 books come in a night. For parts (d) and (e) you also know: 300 members have books at home, and each of them brings between 0 and 3 back, independently of the others. ($$e^{-6}$$ = 0.0025, ln 30,000 = 10.31.)

- (a) You know only the average. On how large a share of the nights can 150 books or more come, at most?
- (b) The standard deviation is 12 books. Improve the promise.
- (c) How many books must the box hold so that Chebyshev promises "too small on at most one night in a hundred"?
- (d) Use the members, and forget the 12. What is the chance of 150 or more now, at most?
- (e) The library is open on 300 nights a year. What do (b) and (d) say about the whole year? And which box is large enough for a whole year with a chance of 99 per cent?

<details class="check" markdown="1">
<summary>Part (a): only the average</summary>

Markov: 60/150 = 0.4.

</details>

<details class="check" markdown="1">
<summary>Part (b): with the scatter</summary>

150 lies 90 above the average, and 90/12 = 7.5 standard deviations. Chebyshev: 1/7.5² = 0.018, about one night in 56.

</details>

<details class="check" markdown="1">
<summary>Part (c): the box</summary>

k = 10: 60 + 10 · 12 = 180 books.

</details>

<details class="check" markdown="1">
<summary>Part (d): with the members</summary>

n = 300, limits 0 and 3, t = 90:

$$\frac{2\cdot90^2}{300\cdot3^2} = \frac{16{,}200}{2{,}700} = 6$$

So at most $$e^{-6}$$ = 0.0025, one night in 400.

</details>

<details class="check" markdown="1">
<summary>Part (e): a year</summary>

Add the chances of 300 nights. From (b): 300/7.5² = 5.3. *A chance of at most 5.3 says nothing.* From (d): 300 · 0.0025 = 0.75. That says something, but not enough.

For the year give each night 0.01/300 = 1/30,000:

$$t = \sqrt{\frac{300\cdot9\cdot10.31}{2}} = \sqrt{13{,}920} = 118$$

A box for 60 + 118 = 178 books. *That is less than Chebyshev wanted for a single night.*

</details>

### Example 3: Off the usual path. After the power cut

**Asked.** A cable feeds 500 houses with electric heating. On a winter evening one house draws 1.2 kW on the average, with σ = 1.5 kW. Its fuse allows at most 9 kW. The cable can carry 1,000 kW. Is it safe?

**The wrong turn.** "The sum has the average 600 kW. With Hoeffding and a chance of 1 in 1,000:

$$t = 9\sqrt{\frac{500\ln1000}{2}} = 374\text{ kW}$$

So 974 kW are enough, and I have not even used the bell. It is a hard promise."

Then the power fails for two hours. When it comes back, all 500 houses are cold, and all heaters start in the same minute, each with 4 kW. That makes 2,000 kW, and the cable is gone. *This happens in real networks. The people who run them switch the streets back on one after the other.*

**What went wrong.** The formula speaks about 500 *independent* decisions. After the cut there is only one: the cold. It moves all houses in the same direction, and then nothing is averaged away.

**How to notice.** Ask: *is there one event that would move all the values in the same direction?* Weather, a holiday, a strike, an error in a program that all of them use. If you find one, the strong bounds are gone. What stays is what needs no independence: Markov, Chebyshev with the true variance, and the union bound.

**The right way.** *First,* see how much depends on the word. If every pair of houses has only the correlation 0.2, then by [lesson 14.5](/math/probability-and-statistics/variance-and-covariance/) the variance of the sum is

$$\begin{aligned} 500\cdot1.5^2\,(1+499\cdot0.2) &= 113{,}400 \\[4pt] \sigma &= 337\text{ kW} \end{aligned}$$

In place of 1.5 · √500 = 34 kW. Now 1,000 kW lie only 1.19σ above the average, and Chebyshev allows a chance of 1/1.19² = 0.71. That is no promise any more.

{% include figure.html name="tb-cable" caption="The same 500 houses with the same average. If they are independent, the total hardly leaves its place. If they hang together a little, with a correlation of 0.2, the hill becomes ten times as wide." %}

*Second,* split it into cases, as with every tree. On an evening without a cut the houses are nearly independent, *once the weather is fixed*. So calculate with the average of the coldest evening that you expect, and then the 1 in 1,000 stands. (There is little room. If that average is above 1.25 kW per house, 374 kW on top no longer fit under 1,000.) For an evening after a cut do not look for a bound. There the load is 2,000 kW, and you need a plan: switch on in groups.

$$P(\text{too much}) \le \underbrace{0.001}_{\text{no cut}} + \underbrace{P(\text{cut})}_{\text{needs a plan}}$$

**Close.** Test the correlation with the two ends. With ρ = 0 the formula gives √1,125 = 34 ✓, and with ρ = 1 it gives 500 · 1.5 = 750, all houses as one ✓. *The number of houses protects you only against the houses, one by one. It does not protect you against the thing they have in common.*

## What people get wrong

**Using Markov for something that can be negative.** The average profit is 200 a day, so on at most a fifth of the days it is 1,000 or more? No. Large losses on some days leave room for large profits on many others. *How to notice:* ask for the smallest possible value.

**Reading a bound as a forecast.** "Chebyshev says that a quarter of the values lie beyond 2σ." It says *at most* a quarter. *How to notice:* say the sentence with "at most" and see if your conclusion survives.

**Keeping a bound above 1.** "The chance is at most 5.3" is true and says nothing. *How to notice:* compare each bound with 1 before you go on.

**Using a strong bound without independence.** This is the expensive one. *How to notice:* look for one event that moves all values in the same direction.

**Taking the largest value seen for the largest possible.** In three weeks nobody used more than 90 litres, so b = 90? The limit in Hoeffding's formula must be a *law*, like a timer or a fuse, not an observation. *How to notice:* ask what would stop a value from being larger.

**Looking until it fits.** A bound for one look does not hold for the best of ten looks. *How to notice:* count how often you *could* have stopped. Then use the union bound.

**Forgetting the second side.** "Within 4 points" has two sides, "at most 4 points too high" has one. *How to notice:* look for the words *within*, *differs*, *plus or minus*.

## Your turn

Thirteen problems. Work each one on paper before you open its solution. You need a calculator for the logarithms.

### Warm-up

**1.** At a tax office people wait 12 minutes on the average.

- (a) At most which share waits an hour or longer?
- (b) A newspaper writes: "Three people in ten wait at least 45 minutes." Can that be?
- (c) You learn that nobody waits less than 5 minutes. Improve (a).
- (d) In a town the average temperature in January is 4 °C. Is it warmer than 20 °C for at most a fifth of the time? What does Markov say?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 12/60 = 0.2.

(b) These three in ten alone would add 0.3 · 45 = 13.5 minutes to the average. That is more than 12. It cannot be.

(c) Look at the time above 5 minutes. It is never negative and has the average 7. An hour means 55 minutes above: 7/55 = 0.127.

(d) Markov says nothing, since temperatures can be negative. *The sentence may well be true, but not for this reason.* If you use the temperature above −20 °C, and it is never colder, you get (4 + 20)/(20 + 20) = 0.6.

**Check.** (c) must be smaller than (a), since you know more. ✓

**Answer:** (a) 0.2. (b) No. (c) 0.127. (d) Nothing.

</details>

**2.** A train needs 45 minutes on the average, with σ = 3 minutes. You know nothing about the shape.

- (a) At least which share of the trips takes between 39 and 51 minutes?
- (b) Between 36 and 54 minutes?
- (c) How much time must you allow so that you are late on at most one trip in a hundred, by Chebyshev?
- (d) What would you allow if the times were a bell? (Φ(2.33) = 0.99.)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) That is ±2σ: at least 1 − ¼ = ¾.

(b) ±3σ: at least 1 − 1/9 = 8/9.

(c) k = 10: 45 + 30 = 75 minutes.

(d) 45 + 2.33 · 3 = 52 minutes.

**Check.** The 23 minutes between (c) and (d) are the price for not knowing the shape. Trains are seldom much too early and sometimes very late, so (d) is too optimistic. ✓

**Answer:** (a) ¾. (b) 8/9. (c) 75 minutes. (d) 52 minutes.

</details>

**3.** Which tool fits? Give a reason for each.

- (a) People at a festival are 31 years old on the average. At most which share is 62 or older?
- (b) A book has 400 pages. On each page there are between 0 and 5 misprints, independently. How likely are 100 more than expected?
- (c) A bridge has 900 bolts. Each of them fails with a chance of at most one in a million. The bolts are of the same age and from the same factory. How likely is it that at least one fails?
- (d) A thermometer is read every second for a minute, and you take the average of the 60 readings. How likely is it that this average is far from the truth?
- (e) A garage gives 5,000 customers a voucher. Each of them uses it with the chance 0.01, independently. How likely is it that 80 come or more?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Markov: never negative, and only the average is known. At most ½.

(b) Hoeffding, with limits 0 and 5: 2 · 100²/(400 · 25) = 2, so at most $$e^{-2}$$ = 0.135.

(c) The union bound: at most 900/1,000,000 = 0.0009 that any bolt fails. Age and factory do not matter for it. *Independence would hardly improve it.*

(d) The readings of one minute hang together. If the thermometer is slow or lies in the sun, all are wrong together. Hoeffding is forbidden. Chebyshev with the true variance of the average is allowed, if you know the covariances.

(e) Rare and independent: Chernoff with μ = 50 and d = 0.6. The exponent is 50 · (1.6 · ln 1.6 − 0.6) = 7.6, and $$e^{-7.6}$$ = 0.0005.

**Check.** Hoeffding for (e): 2 · 30²/5,000 = 0.36, so at most 0.70. True, but a thousand times weaker. ✓

**Answer:** (a) Markov. (b) Hoeffding. (c) Union bound. (d) Chebyshev with covariances. (e) Chernoff for rare things.

</details>

**4.** You flip a fair coin 100 times.

- (a) Bound the chance of 60 heads or more with Chebyshev and with Hoeffding.
- (b) The same for 75 heads or more.
- (c) The exact values are 0.028 and 0.00000028. How many times too large is each bound?

<details class="check" markdown="1">
<summary>Solution</summary>

The average is 50, and σ = √(100 · ¼) = 5.

(a) 10 is 2σ: at most ¼ for both sides, and since the coin is symmetric, at most ⅛ for one. Hoeffding: 2 · 100 · 0.1² = 2, so $$e^{-2}$$ = 0.135.

(b) 25 is 5σ: 1/25 for both sides, 1/50 for one. Hoeffding: 2 · 100 · 0.25² = 12.5, so $$e^{-12.5}$$ = 0.0000037.

(c) (a): 4.4 and 4.8 times. (b): 70,000 times and 13 times.

**Check.** *Near the middle the two are alike. Far out only one of them is of any use.* ✓

**Answer:** (a) 0.125 and 0.135. (b) 0.02 and 0.0000037. (c) 4.4 and 4.8, 70,000 and 13.

</details>

**5.** A procedure works on n things, one after the other.

- (a) For each single thing it fails with a chance of at most 1/n². What do you know about "it fails at all"? Put in n = 1,000.
- (b) The same with 1/n for each thing.
- (c) A test for leaks misses a leaking pipe with the chance ½, each time anew. How often must you repeat it so that it misses the leak with a chance of at most 1/n²? Put in n = 1,000.
- (d) By how much does (c) grow if n is a million?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At most n · 1/n² = 1/n, for n = 1,000 so 0.001. *It works with high probability.*

(b) At most n · 1/n = 1. This says nothing. It may still work well, but you have not shown it.

(c) $$(1/2)^k\le1/n^2$$ means k ≥ 2 log₂ n. For 1,000: 2 · 9.97 = 19.9, so 20 times.

(d) 2 · 19.93 = 39.9, so 40 times. *A thousand times as many things, twice the work for each.*

**Check.** $$2^{-20}$$ is about one in a million, and 1/1,000² too. ✓

**Answer:** (a) At most 1/n = 0.001. (b) Nothing. (c) 20 times. (d) 40 times.

</details>

### In the wild

**6.** For a concert 1,000 visitors get a ticket with a gate on it. The gate is drawn at random among ten. No gate should be flooded.

- (a) Bound the chance that a given gate gets 160 visitors or more, with Hoeffding.
- (b) Use the bound for rare things.
- (c) How many visitors must a gate be able to handle so that, with a chance of 99 per cent, *no* gate gets more? Try d = 0.4.
- (d) The tickets do not have a gate any more, and people choose for themselves. What happens to your promise?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A sum of 1,000 independent switches, each on with the chance 0.1. Ten bad events: the union bound.

(a) The average is 100, t = 60: 2 · 60²/1,000 = 7.2, so $$e^{-7.2}$$ = 0.00075.

(b) d = 0.6: 1.6 · ln 1.6 − 0.6 = 0.152. The exponent is 100 · 0.152 = 15.2, so $$e^{-15.2}$$ = 0.00000025. *Three thousand times better*, since each switch is mostly off.

(c) Each gate may fail with 0.01/10 = 0.001. For d = 0.4: 1.4 · ln 1.4 − 0.4 = 0.0711, so at most $$e^{-7.11}$$ = 0.0008. That is enough: 140 visitors.

(d) It is gone. People take the gate next to the station, and friends go together. *Chance was not the problem here. It was the solution.*

**Check.** With a bell: σ = √(1000 · 0.1 · 0.9) = 9.5, so 140 lies 4.2σ above 100. That is rarer than 1 in 1,000 for each gate, so the promise is kept with room to spare. ✓

**Answer:** (a) 0.00075. (b) 0.00000025. (c) 140. (d) Gone.

</details>

**7.** A shop tests two window displays for ten weeks. Every Monday somebody looks at the numbers so far and calls out if the difference is "real". For a single look the limit is set so that it gives a false alarm with the chance 0.05. In truth the displays are equally good.

- (a) What does the union bound say about a false alarm in ten weeks?
- (b) A simulation gives 0.19. Why is it so much less than your answer? Can it be less than 0.05?
- (c) How must the limit for each look be set so that all ten together stay below 0.05?
- (d) By Hoeffding the limit grows like √ln(2/δ). By which factor does it grow in (c)?
- (e) The shop wants to go on for ever. Find allowances for look number 1, 2, 3, … that add up to 0.05.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Many chances to be wrong, and one is enough. That is the union bound.

(a) At most 10 · 0.05 = 0.5.

(b) The looks hang together, since the numbers of week 6 contain those of week 5. If one gives no alarm, the next one probably will not either. So the false alarms overlap, and the sum counts them several times. Below 0.05 it cannot be: one look alone has that already.

(c) 0.005 for each look.

(d) √(ln 400/ln 40) = √(5.99/3.69) = 1.27. *A quarter wider, and you may look ten times.*

(e) They must get smaller, and their sum must stay finite. For example 0.05/(k(k + 1)): since 1/(k(k + 1)) = 1/k − 1/(k + 1), the sum telescopes to 0.05.

**Check.** In (e) the first look gets 0.025, the second 0.0083, the third 0.0042. After three it is 0.0375, below 0.05. ✓

**Answer:** (a) At most 0.5. (b) Overlap, never below 0.05. (c) 0.005. (d) 1.27. (e) 0.05/(k(k + 1)).

</details>

**8.** A cheap range finder measures the width of a valley. With the chance ¾ it is right to within a metre. With the chance ¼ it gives nonsense, each time anew and independently, and sometimes that is 9,999 m.

- (a) You measure 15 times and take the average. What can go wrong?
- (b) You take the *median* in its place, the value in the middle. Show that it is wrong only if at least 8 of the 15 values are nonsense.
- (c) Bound this chance with Hoeffding.
- (d) How many measurements do you need for a chance of failure of at most 1 in a million?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The number of wrong values is a sum of independent switches. "Wrong at the end" means that this sum is far above its average.

(a) One value of 9,999 m moves the average by hundreds of metres. *An average listens to everybody, and most of all to the one who shouts.*

(b) If the median is more than a metre too high, then it and the 7 values above it are too high, so 8 values are nonsense. The same if it is too low.

(c) On the average 15/4 = 3.75 are nonsense. 8 is 4.25 more: 2 · 4.25²/15 = 2.41, so at most 0.09. (The exact value is 0.017.)

(d) In general at least half are nonsense if the share is ¼ above its average. So $$e^{-2n/16}\le10^{-6}$$, n ≥ 8 · 13.82 = 110.6. So 111 measurements.

**Check.** 111/8 = 13.9, and $$e^{-13.9}$$ = 0.0000009. ✓ *With an instrument that lies every fourth time you can be nearly certain, as long as its lies have nothing to do with each other.* If fog causes them, all 111 values may be wrong together.

**Answer:** (c) 0.09. (d) 111.

</details>

**9.** A weather service has 1,000 rules that predict frost for the next night. It tests all of them on the same 10,000 nights and takes the best one. This rule was wrong in 8.0 per cent of the nights. (ln 40 = 3.69, ln 40,000 = 10.60.)

- (a) If there were only this one rule: how far from the truth can the 8.0 per cent be, with a certainty of 95 per cent?
- (b) Why is this calculation wrong for the *best* of 1,000?
- (c) Give a limit that holds for all 1,000 rules at once. What do you know about the winner?
- (d) What would a million rules cost?
- (e) Name one thing in the setting that is not covered.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A share is an average of values 0 and 1. Choosing the best is looking 1,000 times.

(a) ε = √(ln 40/20,000) = √0.0001845 = 0.0136, so 1.4 points.

(b) The best one is probably good *and* lucky. By choosing you have chosen the luck as well.

(c) Each rule may fail with 0.05/1,000. So ε = √(ln 40,000/20,000) = √0.00053 = 0.023. With a certainty of 95 per cent *each* of the thousand shares is right within 2.3 points, and so also that of the winner. It is wrong in at most 10.3 per cent of the nights.

(d) ln(2 · 10⁶/0.05) = ln(4 · 10⁷) = 17.5: ε = 0.030. *A thousand times as many rules cost less than one point more.*

(e) The nights are not independent: frost comes in spells of several days. So there are fewer than 10,000 independent nights, and the true ε is larger. And the next years may be warmer than the tested ones.

**Check.** In (c) the root of 10.60/3.69 is 1.7, and 0.0136 · 1.7 = 0.023. ✓

**Answer:** (a) 1.4 points. (c) 2.3 points, at most 10.3 per cent. (d) 3.0 points.

</details>

**10.** An insurance covers the screens of 10,000 phones. Each breaks within a year with the chance 0.02, independently. A repair costs 150. How much money must be put aside so that it is not enough with a chance of at most 1 in 1,000? (ln 1,000 = 6.91.)

- (a) With Hoeffding.
- (b) With the bound for rare things. Try d = 0.25 and d = 0.28.
- (c) With the bell. (Φ(3.09) = 0.999.)
- (d) One of the phones is a new model, and 3,000 customers have it. Later it turns out that its glass breaks in the cold. What does each of the three answers know about this?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A sum of many rare independent switches. On the average there are 200 broken screens, or 30,000 in money.

(a) t = √(10,000 · 6.91/2) = 186 screens. 386 · 150 = 57,900.

(b) We need 200 · ((1 + d)ln(1 + d) − d) ≥ 6.91, so the bracket must be 0.0345. For d = 0.25: 1.25 · 0.2231 − 0.25 = 0.0289, not enough. For d = 0.28: 1.28 · 0.2469 − 0.28 = 0.0360, enough. So 256 screens: 38,400.

(c) σ = √(200 · 0.98) = 14: 200 + 3.09 · 14 = 243 screens: 36,500.

(d) Nothing. All three stand on "independently". If the glass is bad, the 3,000 phones share one cause. *The sum to put aside is decided by this one question, not by the choice of the bound.* An insurance limits how many customers have the same model, or it insures itself.

**Check.** (b) lies between (a) and (c), as it should: a promise is larger than the estimate, and the better promise is nearer to it. ✓

**Answer:** (a) 57,900. (b) 38,400. (c) 36,500. (d) Nothing.

</details>

### Stretch

**11.** Often only one side matters: too late, too heavy, too much.

- (a) Let X have the average 0 and the standard deviation σ, and let k > 0 and c > 0. Show that X ≥ kσ implies (X + c)² ≥ (kσ + c)². Use Markov for (X + c)².
- (b) Choose the best c, and show that P(X ≥ kσ) ≤ 1/(1 + k²).
- (c) What does this give for k = 1, where Chebyshev says nothing?
- (d) Use it to prove: *the median is never more than one σ away from the average.*

<details class="check" markdown="1">
<summary>Solution</summary>

(a) X + c ≥ kσ + c > 0, and squaring keeps the order of positive numbers. Now E((X + c)²) = σ² + c², since E(X) = 0. So

$$P(X\ge k\sigma)\le\frac{\sigma^2+c^2}{(k\sigma+c)^2}$$

(b) Let c = xσ. We minimise (1 + x²)/(k + x)². The derivative is 0 for x(k + x) = 1 + x², so x = 1/k. Put it in:

$$\frac{1+1/k^2}{(k+1/k)^2} = \frac{(k^2+1)/k^2}{(k^2+1)^2/k^2} = \frac1{1+k^2}$$

(c) At most ½. So at most half of all values lie σ or more above the average.

(d) At least half of the values are at the median or above it. If the median were kσ above the average with k > 1, then by (b) at most 1/(1 + k²) < ½ could be there. For the other side take −X.

**Check.** With two values, 0 and 1, each with the chance ½: the average is ½, σ is ½, and both 0 and 1 can be called a median. The distance is exactly σ. *So the statement cannot be improved.* ✓

**Answer:** (b) 1/(1 + k²). (c) ½.

</details>

**12.** In a hall there are 365 people. Say that each has a birthday at random among 365 days. On the average that is one person for each day.

- (a) Show that a given day is the birthday of k or more of them with a chance of at most 1/k!. *Hint: there are* $$\tbinom{365}{k}$$ *groups of k people.*
- (b) Which k is safe for *all* days at once, with a chance of 99 per cent?
- (c) Now n people and n days. How large must k! be? Put in a million people and a million days.
- (d) A program spreads a million files at random over a million boxes. What does (c) tell you?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) If k or more have this birthday, then at least one group of k has it completely. For one group that has the chance $$1/365^k$$. Union bound over all groups:

$$\binom{365}{k}\frac1{365^k} \le \frac{365^k}{k!}\cdot\frac1{365^k} = \frac1{k!}$$

(b) Union bound over 365 days: 365/k! ≤ 0.01 means k! ≥ 36,500. 7! = 5,040, 8! = 40,320. So k = 8: with 99 per cent certainty no day has 8 birthdays or more.

(c) k! ≥ 100n. For a million: k! ≥ 100,000,000. 11! = 39,916,800 is too small, 12! = 479,001,600 is enough. So k = 12.

(d) On the average there is one file in each box, and yet some boxes hold several. But with 99 per cent certainty *no box holds 12 or more*. Whoever plans with 11 places in each box is safe. The number of boxes went up from 365 to a million, and k only from 8 to 12.

**Check.** The union bound was used twice, once over groups and once over days. For (b) the expected number of days with 8 or more is at most 365/40,320 = 0.009. ✓

**Answer:** (b) 8. (c) 12.

</details>

**13.** Someone has 10,000 pictures. Each is a vector with a million numbers. All distances between the pictures are needed, but the vectors are too long. So take a random table A with k rows and a million columns, filled with independent standard normal numbers, and replace each picture **x** by the short vector $$\mathbf y = A\mathbf x/\sqrt k$$ with only k numbers.

- (a) Let **x** have the length 1. Show that each number of A**x** is standard normal. So $$\lvert\mathbf y\rvert^2$$ is the average of k values Z², and its average is 1.
- (b) Show that $$E(e^{sZ^2}) = 1/\sqrt{1-2s}$$ for s < ½.
- (c) Use the lid $$e^{sX}$$ and find the best s. Show that $$P\bigl(\lvert\mathbf y\rvert^2\ge1+\varepsilon\bigr)\le e^{-k(\varepsilon-\ln(1+\varepsilon))/2}$$.
- (d) For the other side the bound is even smaller. There are about 50 million pairs. How large must k be so that with 99 per cent certainty *all* squared distances are right within 20 per cent? (ln 1.2 = 0.1823, ln 10¹⁰ = 23.03.)
- (e) Which number of the setting does not appear in k at all?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) A number of A**x** is $$\sum_j A_{ij}x_j$$, a weighted sum of independent standard normal numbers. So it is normal with the average 0 and the variance $$\sum_j x_j^2$$ = 1. Different rows are independent.

(b) $$\frac1{\sqrt{2\pi}}\int e^{sz^2-z^2/2}\,dz$$ is a bell with (1 − 2s) in place of 1, so with the standard deviation $$1/\sqrt{1-2s}$$. Its area is that, times the 1 of the standard bell.

(c) The sum of the k values must reach k(1 + ε):

$$P\le e^{-sk(1+\varepsilon)}\,(1-2s)^{-k/2}$$

The exponent −sk(1 + ε) − (k/2) ln(1 − 2s) has the derivative 0 for 1 − 2s = 1/(1 + ε), so s = ε/(2(1 + ε)). Put it in: −kε/2 + (k/2) ln(1 + ε).

(d) Two sides for each of 5 · 10⁷ pairs are 10⁸ bad events. Each may have 0.01/10⁸ = 10⁻¹⁰. So k(0.2 − 0.1823)/2 ≥ 23.03, and k ≥ 23.03/0.00885 = 2,602. *About 2,600 numbers in place of a million.*

(e) The million. The length of the vectors does not matter, only how many there are, and that only by its logarithm.

**Check.** The difference of two pictures is a vector too, and A(**x** − **x**′) = A**x** − A**x**′. So what holds for lengths holds for distances. ✓

**Answer:** (d) About 2,600. (e) The length of the vectors.

</details>

## In a paper

Graham Cormode and S. Muthukrishnan, "An improved data stream summary: the count-min sketch and its applications", *Journal of Algorithms* 55, 2005. Quoted from the authors' version of December 2003. A device in the network sees millions of packets a minute and shall say how many came from each address. There are far too many addresses to keep a counter for each. The authors keep a small table of counters, let many addresses share one counter, and prove how wrong the answers can be. The proof fits on half a page, and its only tool is Markov's inequality.

**Count along.** The table has w columns and d rows. For each row there is a rule that sends every thing to one of the w cells. The rule is drawn at random at the beginning and then stays. It is called a *hash function*. When a thing comes, add 1 to its cell in every row. That is all.

Take a shop with four things, a table with three columns and two rows, and these rules:

| Thing | Sold | Row 1 | Row 2 |
| --- | --- | --- | --- |
| tea | 9 | cell 1 | cell 2 |
| jam | 4 | cell 2 | cell 3 |
| rice | 2 | cell 1 | cell 3 |
| salt | 1 | cell 3 | cell 1 |

At the end the first row holds 11, 4, 1, and the second row 1, 9, 6. Now forget the list. How often was tea sold? Its cells hold 11 and 9. Each of them holds the tea *plus* what others have thrown in. So each is too large or right, and the smaller one is the better. The answer is 9. From this comes the name:

> It is named after the two basic operations used to answer point queries, counting first and computing the minimum next.

{% include figure.html name="tb-table" caption="The table of the shop. Each thing goes into one cell of each row. Rice shares its first cell with tea and its second cell with jam, so the answer for rice is too large." %}

For rice the cells hold 11 and 6, and the answer is 6. The truth is 2. *How bad can that become?*

**Work it.** Let N be the number of all things that came, here 16. The paper writes $$\lVert\mathbf a\rVert_1$$ for it.

- (a) Fix one thing and one row. Every other thing lands in the same cell with the chance 1/w. What is the average amount that others throw into this cell?
- (b) Let w = e/ε, with e = 2.718…. Show that in one row the answer is too large by more than εN with a chance of at most 1/e.
- (c) The rows have independent rules. How many rows do you need so that the *smallest* of the d answers is too large by more than εN with a chance of at most δ?
- (d) Give the size of the table for ε = 0.001 and δ = 0.001.
- (e) Why just e? Let w = b/ε. How large is the table then, and which b is best?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Each other thing adds its amount times a switch. The averages add: at most N/w. *Nobody has to ask how the switches of different things hang together.*

(b) The surplus is never negative, and its average is at most N/w = εN/e. Markov with a = εN: at most (εN/e)/(εN) = 1/e.

(c) The smallest is too large only if *all* d are. The rows are independent, so the chance is at most $$(1/e)^d = e^{-d}$$. This is at most δ if d ≥ ln(1/δ).

(d) w = 2,719 and d = 7, since ln 1,000 = 6.9. That makes 19,033 counters. *No matter how many different things come, and no matter how many in all.*

(e) In (b) the chance becomes 1/b, and in (c) d = ln(1/δ)/ln b. So the table has $$\frac{b}{\ln b}\cdot\frac{\ln(1/\delta)}{\varepsilon}$$ cells. The derivative of b/ln b is 0 for ln b = 1. So b = e, and the factor is e. For b = 2 and for b = 4 it is 2.885, only 6 per cent more. For a program these two are more convenient.

</details>

**What came out.** Earlier methods of this kind used Chebyshev and needed about 1/ε² cells in a row, a million for ε = 0.001. This one needs 2.7/ε. That is surprising, since Chebyshev knows more than Markov and should do better. But the earlier methods let the errors go up *and* down, and then Markov is not allowed. Here all errors go up. *They have changed the method so that the simplest bound is enough:* "Perhaps surprisingly, in this way we get tighter, cleaner bounds."

But compare the promises too, and not only the sizes. The earlier tables promise an error of at most ε times the *length* of the list of amounts, the root of the sum of the squares. This one promises ε times the sum N. The length is never larger than the sum. For the shop it is √(81 + 16 + 4 + 1) = 10.1 and not 16, and with very many small things it is far smaller. So a part of the gain is paid for with a weaker promise.

For the case in which amounts can also be taken away, the authors take the median of the rows. They write that by Chernoff bounds the chance of a wrong median "is less than" $$\delta^{1/4}$$. Test it as in problem 8. By Markov one row is off by more than 3εN with a chance of at most 1/(3e), and that is below ⅛. The median is wrong only if at least half of the rows are. By Hoeffding that has at most the chance

$$e^{-2d\left(\frac12-\frac18\right)^2} = e^{-0.281d}$$

and with d = ln(1/δ) this is $$\delta^{0.281}$$. ✓ It is even a little better than they say. *But compare it with δ itself.* For δ = 0.001 and its seven rows you get 0.14. To promise 0.001 you would need 25 rows.

**Read closely.** Three things.

*A letter for its opposite.* The introduction explains ε and δ, "meaning that the error in answering a query is within a factor of ε with probability δ". And in the proof of Theorem 6 "the probability of mistakenly outputting an infrequent item is bounded by 1 − δ, using the union bound". Put in δ = 0.001. The first sentence promises a good answer once in a thousand times. The second one allows 999 errors in 1,000. In both places the opposite is meant: *good* with 1 − δ, *bad* with δ. The first slip stands twice in the text, and all three are still in the printed version of 2005. The theorems themselves have it right.

*The error is a share of everything.* The answer is too large by at most εN, and N counts *all* that has come. With a million packets and ε = 0.001 that is 1,000. For an address with 200,000 packets this is nothing. For one with 3 packets the answer may be 1,003. The authors say that for values "that are large relative to" the total the bound can be turned into a relative one. *The table finds the large ones. Do not ask it about the small ones.*

*Where is the chance?* Not in the data. The packets are what they are, and an enemy may even have chosen them. The chance is in the rules, which are drawn at the beginning. So the promise holds for every list of data. But the enemy must not know the rules. Whoever knows them can send many things into the cells of one address. And the promise is for one question at a time. For a thousand questions at once put δ/1,000 in place of δ. That costs 7 more rows.

**Four things for a reader.** First, put a number in for ε and δ before you believe a sentence about them. A slip then shows at once. Second, ask what the error is a share of: of the value, or of everything? Third, ask where the chance comes from, from the data or from the method. Fourth, when a bound is stronger than you expected, look for the property that made it possible. Here it is a single word: non-negative.

## In code

Optional. Nothing later depends on it.

First compare the promises with the truth for a coin. Then count 180,000 things of 5,000 kinds with 1,360 counters.

```python
"""Four promises about one tail, and a table that counts by chance."""
import math
import random


def promises(n, p, gap):
    """Chance that n coins with p show a share of p + gap or more."""
    first = math.ceil(n * (p + gap) - 1e-9)
    truth = sum(math.comb(n, k) * p**k * (1 - p) ** (n - k)
                for k in range(first, n + 1))
    return (p / (p + gap), min(1, p * (1 - p) / (n * gap**2)),
            math.exp(-2 * n * gap**2), truth)


def places(item, width, seeds):
    """One cell in each row, by a hash function that belongs to the row."""
    return [random.Random(f"{seed}/{item}").randrange(width) for seed in seeds]


def count_all(stream, width, seeds):
    table = [[0] * width for _ in seeds]
    for item, amount in stream.items():
        for row, cell in zip(table, places(item, width, seeds)):
            row[cell] += amount
    return table


def guess(item, table, width, seeds):
    return min(row[cell] for row, cell in zip(table, places(item, width, seeds)))


if __name__ == "__main__":
    print("share of heads at least 0.6, fair coin")
    print(f"{'n':>5} {'Markov':>8} {'Chebyshev':>10} {'Hoeffding':>10} {'truth':>9}")
    for n in (10, 50, 100, 200, 500):
        a, b, c, d = promises(n, 0.5, 0.1)
        print(f"{n:5} {a:8.3f} {b:10.3f} {c:10.2g} {d:9.2g}")
    # 5,000 different things, the k-th comes about 20,000/k times
    stream = {k: 20000 // k for k in range(1, 5001)}
    total = sum(stream.values())
    width, depth = 272, 5  # epsilon = 0.01, delta = 0.0067
    seeds = random.Random(4).sample(range(10**6), depth)
    table = count_all(stream, width, seeds)
    print(f"\n{total} things of 5000 kinds in {width * depth} counters")
    print(" kind    true  answer")
    for k in (1, 2, 3, 100, 4000):
        print(f"{k:5} {stream[k]:7} {guess(k, table, width, seeds):7}")
    errors = [guess(k, table, width, seeds) - stream[k] for k in stream]
    print(f"promised error {0.01 * total:.0f}, kept by "
          f"{sum(e <= 0.01 * total for e in errors)} of 5000 kinds")
    print(f"largest error {max(errors)}, average {sum(errors) / 5000:.0f}, "
          f"smallest {min(errors)}")
```

It prints:

```text
share of heads at least 0.6, fair coin
    n   Markov  Chebyshev  Hoeffding     truth
   10    0.833      1.000       0.82      0.38
   50    0.833      0.500       0.37       0.1
  100    0.833      0.250       0.14     0.028
  200    0.833      0.125      0.018    0.0028
  500    0.833      0.050    4.5e-05   4.5e-06

179511 things of 5000 kinds in 1360 counters
 kind    true  answer
    1   20000   20083
    2   10000   10202
    3    6666    6875
  100     200     455
 4000       5     129
promised error 1795, kept by 5000 of 5000 kinds
largest error 663, average 184, smallest 34
```

Look at the last lines. The promise is kept for all kinds, and with much to spare. But the answer for kind 4000 is 129 in place of 5.

**Your turn.** In problem 7 somebody looked at the same growing numbers ten times. Imitate it: add standard normal numbers one after the other. After each one divide the sum by the root of how many there are, and compare the size with 1.96. How often is there a false alarm in 1, 10 and 100 looks? And how often with the limit 2.81, which allows 0.005 for each look?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def false_alarms(limit, looks, runs, rng):
    """No difference in truth. How often does one of the looks find one?"""
    alarms = 0
    for _ in range(runs):
        total = 0
        for k in range(1, looks + 1):
            total += rng.gauss(0, 1)
            if abs(total) / math.sqrt(k) > limit:
                alarms += 1
                break
    return alarms / runs


rng = random.Random(9)
for name, limit in (("5 per cent each", 1.96), ("0.5 per cent each", 2.81)):
    row = [false_alarms(limit, looks, 20000, rng) for looks in (1, 10, 100)]
    print(f"{name:18}", " ".join(f"{share:7.3f}" for share in row))
```

```text
5 per cent each      0.052   0.195   0.376
0.5 per cent each    0.005   0.024   0.057
```

With ten looks the false alarms rise from 5 to about 19 per cent. The stricter limit keeps ten looks below 5 per cent, as the union bound promised, and in truth at about half of that. For a hundred looks it was not made, and there it is just passed.

</details>
