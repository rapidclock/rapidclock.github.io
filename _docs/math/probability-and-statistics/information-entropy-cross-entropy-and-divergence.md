---
title: "Information: Entropy, Cross-Entropy and Divergence"
description: "A hut on a mountain sends the weather to the valley with as few signs as possible. There is a limit that nobody can beat, and it depends only on the chances: the entropy. You see what is lost when the code book was made for another place, and that this loss also tells how fast data separate two worlds. You calculate all of it by hand, for weather, coins and a buoy at sea, you learn how much one thing says about another, and you see why the frame number of a bicycle looks like the best question of all. In the paper a student finds the best possible code."
level: Advanced
time: 6 h
math: true
prereqs:
  - /math/probability-and-statistics/expectation/
  - /math/probability-and-statistics/conditional-probability-and-bayes-rule/
  - /math/exponentials-and-logarithms/logarithms/
next:
  - /math/probability-and-statistics/mixed-practice/
---

## The problem

A hut stands on the south side of a mountain. Every evening the keeper sends one word to the valley: sun, cloud, rain or snow. In winter the battery is nearly empty. The transmitter knows only two signs, a low tone (0) and a high tone (1), and each of them costs the same. In the valley a machine prints the signs on a paper strip, one close behind the other. It prints no gap between two evenings, and nothing for silence. So only the signs themselves can say where a word ends.

With two signs one can say four things: 00, 01, 10, 11. That makes 730 signs a year.

But the weather is not evenly spread. Half of all days are sunny, a quarter are cloudy, one eighth brings rain and one eighth snow. So the keeper makes another code book:

| weather | chance | word |
| --- | --- | --- |
| sun | 1/2 | 0 |
| cloud | 1/4 | 10 |
| rain | 1/8 | 110 |
| snow | 1/8 | 111 |

Two of the words have become longer. On the average a day now costs

$$\tfrac12\cdot1+\tfrac14\cdot2+\tfrac18\cdot3+\tfrac18\cdot3=1.75$$

signs, and a year 639. The battery lasts longer, although not one report is left out.

**Can it be done with still fewer signs?** Somebody may be more clever than the keeper. Somebody may join several days together. The answer of this lesson is surprising: *no. Below 1.75 nobody will ever get, with no trick whatever.* The limit can be calculated without knowing any code. It depends only on the four chances. (This is true as long as one day says nothing about the next one. In real weather today says something about tomorrow, and Step 8 comes back to it.)

And there is a second question. In spring the keeper moves to the north side, where half of all days are cloudy, and takes the old book along. What does the wrong book cost? This loss is one of the most useful numbers in statistics. It measures how far apart two worlds are.

## Building the idea

### Step 1: Short words are expensive

Why not call the sun 0, the clouds 1, the rain 01 and the snow 10? Then every word would have at most two signs. But then the valley reads 0110 on its strip and does not know whether that is *sun, cloud, cloud, sun* or *rain, snow* or something else.

The keeper's book does not have this problem. 011010 can only be read as 0, 110, 10: sun, rain, cloud. As soon as a word is finished, one knows it, because **no word is the beginning of another**. Such a code is called a **prefix code**. Draw it as a tree, left for 0 and right for 1, and every word is the end of a branch.

Now you see what a short word costs. Whoever gives the sun the word 0 gives away *the whole left half of the tree*. No other word may begin with 0. A word with two signs costs a quarter of the tree, one with three signs an eighth. In general a word with ℓ signs costs $$2^{-\ell}$$, and all words together have a budget of 1:

$$\tfrac12+\tfrac14+\tfrac18+\tfrac18=1$$

*Spent to the last penny.* If you want a shorter word for the snow, you must make another one longer.

{% include figure.html name="in-tree" caption="The keeper's code as a tree. Every word takes away a part of the tree, and the parts below fill the whole width. They are as wide as the chances." %}

### Step 2: Surprise

Look at the words again. The sun has the chance 1/2 and one sign. The snow has 1/8 and three signs. One sign answers one question with two equally likely answers. It halves the possibilities. And 1/8 means: halve three times.

So the word for a thing with the chance p should have as many signs as it takes halvings to get from 1 to p. That number is a logarithm ([lesson 4.3](/math/exponentials-and-logarithms/logarithms/)):

$$\text{surprise}=\log_2\frac1p=-\log_2p$$

It is called the **surprise**, or the information, of the event, and it is counted in **bits**. Try it out:

- What is certain does not surprise: $$\log_2 1=0$$.
- A coin shows heads: 1 bit. A die shows six: $$\log_2 6=2.58$$ bits.
- A thing with a chance of one in a thousand: about 10 bits.
- *Independent pieces of news add up.* The chances of two dice are multiplied, and the logarithm makes a sum out of the product. Two sixes surprise twice as much as one.

The word says nothing about importance. "It is snowing" may be bad news or good news for the valley. *It has three bits because it comes one day in eight, and for no other reason.*

### Step 3: Entropy is the mean surprise

How much does one report bring on the average? Take each surprise times its chance:

$$H(p)=\sum_i p_i\log_2\frac1{p_i}$$

This is the **entropy** of the list p. You have met it with natural logarithms in problem 7 of [lesson 9.15](/math/differential-calculus/lhopitals-rule/), as a measure for the variety in a garden. Here it gets its meaning: *H is the number of yes-or-no questions that one needs on the average, if one asks as well as possible.* On the south side it is 1.75. (There it fits exactly, because every chance is a half of a half of a half. With other chances one thing alone needs more than H questions, for nobody can ask half a question. One only comes close to H by asking about many things at once. Step 4 shows how.)

Look at the smallest case, a thing with two possible results, p and 1 − p:

| p | entropy in bits |
| --- | --- |
| 0.5 | 1 |
| 0.3 | 0.881 |
| 0.1 | 0.469 |
| 0.01 | 0.081 |
| 0 | 0 |

(For p = 0.1 it is 0.1 · 3.322 + 0.9 · 0.152 = 0.469. For p = 0 the formula has the term 0 · log₂(1/0). It counts as 0, because x ln x goes to 0 together with x, as you saw in [lesson 9.15](/math/differential-calculus/lhopitals-rule/). What never comes adds nothing to the mean.) *Entropy measures how open the matter is before the news comes.* A fair coin is as open as two results can be. If a lamp works 99 days out of 100, the daily message "it works" brings hardly anything, and the entropy knows this.

{% include figure.html name="in-coin" caption="The entropy of a thing with two results. It is largest in the middle, and at both ends, where the result is certain, it is 0." %}

With n equally likely things H is $$\log_2n$$, and more is not possible with n things. So one often turns it around: $$2^H$$ says how many equally likely things would be just as open. On the south side it is $$2^{1.75}=3.4$$ kinds of weather, not 4. Such a number is called a *perplexity*. In papers about language models it is a mark for the model: there the exponent is the cross-entropy of Step 5, with the model as the book.

### Step 4: When the chances are not halves of halves

The south side was a lucky case. In the valley there is sun with 0.7, cloud with 0.15, rain with 0.10 and snow with 0.05. The surprises are 0.51, 2.74, 3.32 and 4.32 bits, and

$$\begin{aligned} H &= 0.7\cdot0.515+0.15\cdot2.737 \\[2pt] &\quad{}+0.1\cdot3.322+0.05\cdot4.322=1.319 \end{aligned}$$

But a word cannot have 0.51 signs. The best book has the words 0, 10, 110, 111 again, and it costs 0.7 + 0.3 + 0.45 = 1.45 signs a day. That is ten per cent above the limit.

*Is the limit only a dream, then?* No. Send two days with one word. There are 16 pairs. "Sun, sun" has the chance 0.49 and gets a word with one sign, so half a sign for each day. With the best book for pairs a day costs 1.329 signs. With four days in one word it is 1.324. One comes as close to 1.319 as one likes, but the book becomes long: 16 words, then 256.

(One would think that three days are better than two. They are not: 1.337. The pairs just happen to fit well. The rule only promises that with n days the loss is at most 1/n.)

### Step 5: The wrong book

Back to the mountain. On the north side the chances are different, but the keeper still has the old book:

| weather | world p | book q | word |
| --- | --- | --- | --- |
| sun | 1/8 | 1/2 | 1 sign |
| cloud | 1/2 | 1/4 | 2 signs |
| rain | 1/4 | 1/8 | 3 signs |
| snow | 1/8 | 1/8 | 3 signs |

(p says how often it really comes on the north side. The book was made for q.) A day now costs 1/8 + 1 + 3/4 + 3/8 = 2.25 signs. *That is more than with the simple book that knows nothing at all.* It is the mean surprise of somebody who believes q and lives in p. It is called the **cross-entropy**:

$$H(p,q)=\sum_i p_i\log_2\frac1{q_i}$$

The weights come from the world, the surprises from the book. With the right book the north side would cost 1.75 signs (the chances are the same four numbers in another order). So the wrong book costs half a sign more each day. This extra price is the **divergence**, after its inventors also called *Kullback-Leibler divergence*:

$$D(p,q)=H(p,q)-H(p)=\sum_i p_i\log_2\frac{p_i}{q_i}$$

Calculate it directly: $$\tfrac18\log_2\tfrac14+\tfrac12\log_22+\tfrac14\log_22+\tfrac18\log_21$$, which is −0.25 + 0.5 + 0.25 + 0 = 0.5. With the sun one even saves something, because the old book has a short word for it. *But on balance one always pays.* D is never negative, and it is 0 only if the book is right in every line. You will see why below.

{% include figure.html name="in-wrong" caption="The north side with the old book. Each column is as wide as the chance and as high as the surprise. The thick line is the old book, the dashed line would be the right one. All area below the thick line is the cross-entropy, 2.25. The area below the dashed line is the entropy, 1.75." %}

{% include viz.html type="function-plot" family="surprise" %}

*Try it:* the world has 20 per cent sun, 50 per cent cloud and 30 per cent snow. Set the book to 69 per cent sun and 30 per cent cloud, so that only 1 per cent is left for the snow. The column of the snow shoots up, and the divergence rises from 0.53 to about 1.5 bits. *A book is punished most for what it takes to be nearly impossible.* Then make the book right and watch the two lines become one.

### Step 6: D is the speed at which the truth shows itself

Suppose that you have a list of days and do not know on which side of the mountain it was written. Each day speaks for one side or the other, and how strongly is said by the ratio of the chances ([lesson 14.2](/math/probability-and-statistics/conditional-probability-and-bayes-rule/)). A cloudy day has 1/2 on the north side and 1/4 on the south side, so it doubles the odds for the north. A sunny day divides them by 4.

Take the logarithm to the base 2, and multiplying becomes adding: cloud +1, rain +1, snow 0, sun −2. How much is that on an average day, if the list really comes from the north?

$$\tfrac12\cdot1+\tfrac14\cdot1+\tfrac18\cdot0-\tfrac18\cdot2=0.5$$

*It is the divergence again.* D(p, q) is the evidence against q which one observation brings on the average, if p is true. After ten days that makes 5 bits, and whoever began with 1 : 1 has odds of 32 : 1. *But this is a mean.* One day scatters by 1 bit around its 0.5, so ten days scatter by √10 = 3.2 bits. One list of ten days brings 8 bits, another one only 2.

This also explains two numbers from earlier lessons. The coin of lesson 14.2 with 0.55 for heads has D = 0.55 log₂ 1.1 + 0.45 log₂ 0.9 = 0.0072 bits against a fair coin. That is 0.0218 decibans, and it means: about 600 throws for odds of 20 : 1. And the arms of [lesson 14.15](/math/probability-and-statistics/bayesian-inference/) with 0.4 and 0.5 had D = 0.0201 in natural logarithms. *Worlds with a small D look alike for a long time*, and so a program that has to choose between them needs many attempts.

Three things to remember about D:

- **The order counts.** If the south is true, a day speaks against the north with D(q, p) = 0.625 bits, not with 0.5. So D is no distance. Papers write $$D(p\parallel q)$$ with two strokes, and the first one is the world that is true.
- **A zero in the book is deadly.** If q gives the chance 0 to something that happens, the surprise is without limit, and so is D.
- **The unit depends on the logarithm.** With ln one gets *nats*. One nat is 1.443 bits.

### Step 7: Learning is looking for the better book

Where do the chances in the book come from? One counts, or one lets a program guess them. A language model is such a book. For each place in a text it says how likely every possible next word is. It is trained so that the mean surprise at real texts becomes small. That is a cross-entropy: the texts are the world p, the model is the book q.

Now read the equation H(p, q) = H(p) + D(p, q) as an engineer. *The first part is not in your hands.* Language is partly open, and no model can take that away. What training makes smaller is D. That is why nobody expects a loss of zero.

And what you did in [lesson 14.11](/math/probability-and-statistics/estimating-parameters/) was the same. The likelihood of a list of data is the product of its chances. Take the logarithm, a minus and the mean, and you have the mean surprise at the data. *The maximum likelihood is the book that is surprised least.*

### Step 8: What one thing says about another

A barometer falls or rises, and the next day is wet or dry. Over the years the four cases have the shares

| | wet | dry |
| --- | --- | --- |
| falling | 3/8 | 1/8 |
| rising | 1/8 | 3/8 |

Before you look at the barometer, wet and dry are equally likely: 1 bit is open. If you see it falling, wet has the chance 3/4, and only H = 0.811 bits are open. With a rising one it is the same. *So the barometer has answered 0.189 bits of the question.* This is called the **mutual information**:

$$I(X;Y)=H(Y)-H(Y\mid X)$$

Here $$H(Y\mid X)$$ is the mean of what is still open after one has seen X. There is a second way to the same number. Compare the real table with the one that would hold if the two had nothing to do with each other, 1/4 in each field:

$$D=2\cdot\tfrac38\log_2\tfrac{3/8}{1/4}+2\cdot\tfrac18\log_2\tfrac{1/8}{1/4}=0.189$$

*Mutual information is the price of the false belief that two things are independent.* So it is never negative, it is 0 only for independent things, and it is the same in both directions. Correlation sees only lines ([lesson 14.5](/math/probability-and-statistics/variance-and-covariance/)). Mutual information sees every kind of connection, but it does not tell you which kind.

{% include figure.html name="in-two" caption="What is open about the barometer and about the weather, 1 bit each. Together it is only 1.811 bits, because 0.189 bits are counted in both." %}

*And the weather of the next day?* If today already tells 0.2 bits about tomorrow, at most 1.55 of the 1.75 bits are new each day, and a code that joins many days into one word can come close to that. This is where packing programs for texts and pictures earn most: not from unequal chances, but from things that hang together.

(One warning about signs. H(p, q) with two *lists* is the cross-entropy. H(X, Y) with two *quantities* is the entropy of the pair, here 1.811 bits. Papers use the same H for both.)

## Where the formula comes from

**Why a logarithm?** We want a measure s(p) of surprise that depends only on the chance, that grows when the chance becomes smaller, and for which independent pieces of news add up: s(p · q) = s(p) + s(q). If 1/2 counts one bit, then 1/4 must count two, 1/8 three, and $$2^{-k}$$ must count k. And in between? A chance p for which p · p = 1/2 must count half a bit. In this way all fractions of a bit are fixed, and what lies between them is squeezed in, since s only goes one way. *So nothing except the logarithm is left.* The base is only the choice of the unit.

**The budget.** Take a prefix code whose longest word has L signs. Draw the full tree of depth L. It has $$2^L$$ ends. A word with ℓ signs takes away all ends below it, that is $$2^{L-\ell}$$ of them. No end is taken twice, since no word lies below another. So the sum of all $$2^{L-\ell}$$ is at most $$2^L$$. Divide by $$2^L$$:

$$\sum_i2^{-\ell_i}\le1$$

This is **Kraft's inequality**. It also holds the other way round: whoever has lengths that keep the budget finds a code for them. Hand out the parts of the tree from the left, the largest first, and there are never any gaps.

**D is never negative.** The line y = x − 1 touches the curve ln x at 1 and lies above it everywhere else, so ln x ≤ x − 1. Put x = q/p for every i that can happen, multiply by p and add up:

$$\begin{aligned} -D(p,q)\cdot\ln2 &= \sum p_i\ln\frac{q_i}{p_i} \\[4pt] &\le \sum p_i\Big(\frac{q_i}{p_i}-1\Big) \\[4pt] &= \sum q_i-\sum p_i\;\le\;0 \end{aligned}$$

The equals sign needs q = p in every line, for only at 1 does the line touch the curve. This is Gibbs' inequality from problem 12 of [lesson 9.11](/math/differential-calculus/maxima-and-minima/), in other clothes.

**No code beats the entropy.** Every code is secretly a belief. A word with ℓ signs says "I take this for a thing with the chance $$2^{-\ell}$$". If the budget is spent, these numbers have the sum 1, and they are a list q. The mean length is then

$$\sum p_i\,\ell_i=\sum p_i\log_2\frac1{q_i}=H(p,q)\ge H(p)$$

If something of the budget is left, the code is only worse. (We have proved the budget for prefix codes. A code of another kind that can still be read in one way only must keep it too. That is a theorem, and you meet it in problem 3. So this door is closed as well.) *So the limit is H, and it is reached exactly if every chance is a power of 1/2 and the book knows it.*

**And one comes as close as one likes.** Give every thing the length $$\log_2(1/p)$$, rounded up. Then $$2^{-\ell}\le p$$, so the budget holds. Each word is less than one sign too long, so the mean is below H + 1. Do that for n independent days in one word. Their entropy is n · H, because surprises add. So the word costs less than nH + 1, and one day less than H + 1/n. This is Shannon's theorem of 1948 about coding.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** *Surprise* is the number of halvings, log₂(1/p). *Entropy* is its mean with the right book: what is open, and the least number of signs. *Cross-entropy* is the mean with another book: weights from the world, surprises from the book. *Divergence* is the difference: the extra price, and the evidence that each observation brings. If you forget the formula, take the sun, clouds, rain and snow with 1/2, 1/4, 1/8, 1/8 and count signs.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: A buoy that must save its battery

**Asked.** A buoy far out at sea reports every hour by satellite how high the waves are. There are five steps, and in a normal season they have these shares: calm 0.45, light 0.25, moderate 0.15, rough 0.10, very rough 0.05. Every sign costs energy, and as in the valley the signs arrive without gaps. Find the best code. How far is it from the limit? And what happens in the season of storms, when the shares are 0.05, 0.10, 0.25, 0.35 and 0.25?

**Plan.** In the best code the two rarest things must have the longest words, for otherwise one could swap two words and save something. And a longest word never stands alone at the bottom: if it had no neighbour, one could cut off its last sign. *So the two rarest may be put side by side, as two ends of one branch.* Tie them together to one thing. Now you have the same task with four things. Go on until only one is left. This is the method from the paper below.

**Work.** *Tie together:*

- 0.05 + 0.10 = 0.15. Left are 0.45, 0.25, 0.15, 0.15.
- 0.15 + 0.15 = 0.30. Left are 0.45, 0.30, 0.25.
- 0.25 + 0.30 = 0.55. Left are 0.55, 0.45.
- 0.45 + 0.55 = 1.

*Go back from the top and give every branch a sign:* calm 0, light 10, moderate 110, rough 1110, very rough 1111.

{% include figure.html name="in-buoy" caption="The two smallest numbers are tied together, again and again. Read from the top, the branches give the words." %}

*The mean length:* 0.45 · 1 + 0.25 · 2 + 0.15 · 3 + 0.10 · 4 + 0.05 · 4 = 2.00 signs. There is a quicker way: each knot puts one more sign on everything that hangs below it, so one only needs to add up the knots, 0.15 + 0.30 + 0.55 + 1 = 2.00.

*The limit:*

$$\begin{aligned} H &= 0.45\cdot1.152+0.25\cdot2 \\[2pt] &\quad{}+0.15\cdot2.737+0.10\cdot3.322 \\[2pt] &\quad{}+0.05\cdot4.322=1.977 \end{aligned}$$

*The season of storms.* The shares change, the words do not: 0.05 · 1 + 0.10 · 2 + 0.25 · 3 + 0.35 · 4 + 0.25 · 4 = 3.40 signs. The entropy of the storm season is 2.08. So 1.32 bits an hour are the price of the wrong book. They are the divergence from what these words believe, namely 1/2, 1/4, 1/8, 1/16, 1/16.

**Close.** In the normal season the code is only one per cent above the limit. Without any thought one would need three signs for five things, so a third of the energy is saved. In a storm the same clever code is *worse* than three signs for everything. There is a gift in this: one need not even read the messages. *If their mean length climbs from 2.0 to 3.4, the sea has changed.* Whoever watches over a program by its cross-entropy does the same.

### Example 2: Your move. Does a red evening sky mean good weather?

Somebody has written down for 100 days whether the evening sky was red and whether the next day was dry.

| | dry | wet | all |
| --- | --- | --- | --- |
| red | 24 | 6 | 30 |
| not red | 36 | 34 | 70 |
| all | 60 | 40 | 100 |

- (a) How many bits are open before one looks at the sky?
- (b) How many are open after a red sky, how many after another one, and how many on the average?
- (c) What is the mutual information? How large a part of the question does the sky answer?
- (d) Find it again as the divergence from a table in which the two are independent.
- (e) These are only 100 days. Could chance do this?

<details class="check" markdown="1">
<summary>Part (a): before</summary>

Wet has the share 0.4. H = 0.4 · 1.322 + 0.6 · 0.737 = 0.971 bits.

</details>

<details class="check" markdown="1">
<summary>Part (b): after a look at the sky</summary>

After a red sky wet has the share 6/30 = 0.2, and H = 0.722. After another one it is 34/70 = 0.486, and H = 0.999. The mean with the weights 0.3 and 0.7 is 0.2166 + 0.6993 = 0.916.

*Notice that a sky that is not red makes the matter more open than before.* That may happen. It is only on the average that news never does harm.

</details>

<details class="check" markdown="1">
<summary>Part (c): the difference</summary>

0.971 − 0.916 = 0.055 bits. That is about 6 per cent of the question. The old rule is right, and it says little.

</details>

<details class="check" markdown="1">
<summary>Part (d): the other way</summary>

If the two were independent, the shares would be 0.3 · 0.6 = 0.18 for red and dry, 0.12 for red and wet, 0.42 and 0.28 for the rest. So

$$\begin{aligned} D &= 0.24\log_2\tfrac{0.24}{0.18}+0.06\log_2\tfrac{0.06}{0.12} \\[4pt] &\quad{}+0.36\log_2\tfrac{0.36}{0.42}+0.34\log_2\tfrac{0.34}{0.28} \\[4pt] &= 0.0996-0.06-0.0801+0.0952 \\[2pt] &= 0.055 \end{aligned}$$

</details>

<details class="check" markdown="1">
<summary>Part (e): the part of chance</summary>

With real shares from few data the mutual information is hardly ever exactly 0, even if there is no connection at all. For a table with two lines and two columns chance alone gives about 1/(2n · ln 2) bits on the average. With n = 100 that is 0.007. We have 0.055, nearly eight times as much. In the language of [lesson 14.13](/math/probability-and-statistics/hypothesis-tests-and-p-values/): 2n · I · ln 2 = 7.6 is about the square of a z, so z = 2.8. Chance does that in one case of 170. (Both rules are only quoted here. But you can test the second one with the difference of two shares from [lesson 14.12](/math/probability-and-statistics/confidence-intervals-and-error-bars/). It is 0.486 − 0.200 = 0.286. If the sky says nothing, both groups have the share 0.4, and the standard error is √(0.24/30 + 0.24/70) = 0.107. So z = 2.7, nearly the same.) So there is probably something in it, but it is little.

</details>

### Example 3: Off the usual path. The best question of all

**Asked.** A shop rents out bicycles. Six of its twelve bikes came back with a flat tyre last month. The owner wants to know what it depends on, and a program shall find the question that says most about it. In the list stand the kind of tyre, the colour and the frame number.

**The wrong turn.** "Calculate the mutual information of each column with *flat or not*, and take the largest."

- *Tyre.* Of six bikes with narrow tyres five had a flat, of six with wide ones one. What is left open is 0.650 bits in each case. So I = 1 − 0.650 = 0.350.
- *Colour.* Four colours with three bikes each, two flats, one, two and one. Left open: 0.918. So I = 0.082.
- *Frame number.* Each number has one bike, and it had a flat or it had not. Nothing is left open. So I = 1, the largest possible value.

The program reports: "The frame number explains everything." It advises the owner to avoid certain numbers.

**What went wrong.** Nothing in the arithmetic. But the formula wants *chances*, and it was fed with *shares from one bike each*. A single bike always gives a share of 0 or 1. So a column with a different entry in every line always "explains" everything, also the owner's telephone notes or the date of birth of the customer. For a new bike it says nothing at all.

**How to notice.** Ask how many cases stand behind each share. And do the test that costs nothing: *shuffle the results and calculate again.* If a column still scores high with shuffled results, its score came from its many different entries.

**The right way.** Shuffle many times and take the mean. For the frame number it is 1.000, as before. For the colour it is 0.249. *The colour has done worse than chance.* (0.082 is even the smallest value that four groups of three can have here.) For the tyre it is 0.069, and we found 0.350. So only the tyre has told us something.

**Close.** And how sure is that? In 8 of 100 shuffles even the tyre reaches 0.35 or more. Twelve bikes are few. The result is a good suspicion, and next month will show. *Every measure that counts how well something can be explained rewards columns with many entries, and it does so with nothing behind it.* That is as true for a decision tree with a million customers as for twelve bikes. The remedy is always the same: test on cases that the program has not seen.

## What people get wrong

**Confusing information with importance.** Noise has the highest entropy of all, and nobody wants to read it. *How to notice:* the word "information" is used as if it meant "value".

**Swapping world and book.** The weights come from what is true, the logarithm from what is believed. *How to notice:* a chance 0 on the wrong side. A thing that never happens may stand in the book, that costs little. A thing that happens and does not stand in the book costs without limit.

**Taking D for a distance.** *How to notice:* somebody writes "the divergence between p and q" and does not say which one is true.

**Comparing numbers with different units.** Bits with nats, bits per letter with bits per word. *How to notice:* two values for the same thing differ by the factor 0.693, or by about the length of a word.

**Taking shares from few cases for chances.** Then every connection looks stronger than it is, and the entropy comes out too small. *How to notice:* many fields of the table hold no case or a single one.

**Expecting the entropy of a mean day from every day.** H is a mean. A single message may surprise much more. *How to notice:* a buffer, a battery or a lock was made for the mean, and the worst case was never calculated.

**Adding up news that is not independent.** Two reports from the same source do not bring twice the bits. *How to notice:* the second report could have been guessed from the first.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Calculate in bits.

- (a) How large is the surprise if a die shows a six? How large is the entropy of the throw?
- (b) Find the entropy of a list with the chances 1/2, 1/4, 1/4.
- (c) A smoke detector is silent on 90 nights of 100. Find the surprise of a silent night and of a noisy one, and the entropy.
- (d) Three dice are thrown. How large is the entropy of the three numbers?
- (e) How large is the entropy of (c) in nats?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) log₂ 6 = 2.585. All six surprises are the same, so the mean is also 2.585.

(b) 1/2 · 1 + 1/4 · 2 + 1/4 · 2 = 1.5.

(c) log₂(1/0.9) = 0.152 and log₂ 10 = 3.322. The mean is 0.9 · 0.152 + 0.1 · 3.322 = 0.469.

(d) Independent pieces of news add up: 3 · 2.585 = 7.755. (Together there are 216 cases, and log₂ 216 = 7.755.)

(e) 0.469 · 0.693 = 0.325 nats.

**Check.** (b) has a code that fits exactly: 0, 10, 11, with the mean 1.5.

**Answer:** (a) 2.585 and 2.585. (b) 1.5. (c) 0.152, 3.322, 0.469. (d) 7.755. (e) 0.325.

</details>

**2.** True or false?

- (a) A thing with five possible values has an entropy of at most log₂ 5.
- (b) The rarer a value is, the more it adds to the entropy.
- (c) Half as likely means twice as surprising.
- (d) The cross-entropy H(p, q) can be smaller than the entropy of q.
- (e) If D(p, q) = 0, then p and q are the same list.
- (f) If two quantities have the correlation 0, their mutual information is 0.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) True. Take for q the list with 1/5 everywhere. Then H(p, q) = log₂ 5, whatever p is, and H(p) is never larger than H(p, q).

(b) False. The surprise grows, but the weight becomes smaller. A value with 0.37 adds 0.53 bits, one with 0.01 only 0.066.

(c) False. Half as likely means *one bit more*. From 1/2 to 1/4 that is indeed twice as much, from 1/1,000 to 1/2,000 it is a tenth more.

(d) True. If it is always sunny and one has the old book of the mountain, a day costs 1 sign. The entropy of the book is 1.75. Only below H(p) one never gets.

(e) True. For ln x ≤ x − 1 the equals sign holds only at x = 1, and that in every line.

(f) False. Take a number X that is −1, 0 or 1 with 1/3 each, and Y = X². The correlation is 0, but whoever knows X knows Y.

**Check.** For (b): 0.01 · log₂ 100 = 0.01 · 6.644 = 0.066.

**Answer:** (a) true, (b) false, (c) false, (d) true, (e) true, (f) false.

</details>

**3.** Four people propose code words. For each list: does it keep the budget? Can the valley read it as soon as a word is finished? Could one save something?

- (a) 0, 10, 110, 1110
- (b) 00, 01, 10, 11, 110
- (c) 1, 10, 100, 1000
- (d) Seven words are wanted with the lengths 2, 2, 3, 3, 3, 4, 4.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 1/2 + 1/4 + 1/8 + 1/16 = 15/16. No word is the beginning of another, so it can be read. But 1/16 of the budget is left over: nothing begins with 1111. The last word may be cut to 111.

(b) 4 · 1/4 + 1/8 = 9/8. Too much. 11 is the beginning of 110. And no other choice of words helps, since *with these lengths there is no code at all*.

(c) Again 15/16. Here 1 is the beginning of all others, so it is no prefix code. Nevertheless one can read it, for every word begins with a 1: 1101001 is 1, 10, 100, 1. But one knows that a word is finished only when the next one begins. And 1/16 of the budget is left over as in (a), so the longest word is one sign too long: 0, 10, 110, 111 does the same work. (A theorem of McMillan from 1956 says that such codes save nothing either. Every code that can be read in one way only has to keep the budget.)

(d) 1/4 + 1/4 + 3/8 + 2/16 = 1. It works, and nothing is left. For instance 00, 01, 100, 101, 110, 1110, 1111.

**Check.** In (d) go through the tree: 0 is used up by two words, 10 by two, 11 by 110 and the pair 1110, 1111.

**Answer:** (a) 15/16, readable, 111 is enough. (b) 9/8, impossible. (c) 15/16, readable with a delay, and one sign can be saved. (d) Possible, budget 1.

</details>

**4.** Let p be a fair coin and q a coin that shows heads with 0.9.

- (a) Find H(p, q) and D(p, q).
- (b) Find H(q, p) and D(q, p).
- (c) Say in words what the two divergences mean.
- (d) A book claims that heads *always* comes. Find D from the fair coin to this book, and from this book, if it were the truth, to the fair coin.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The surprises in the book q are 0.152 for heads and 3.322 for tails. H(p, q) = 0.5 · 0.152 + 0.5 · 3.322 = 1.737. The entropy of p is 1. So D(p, q) = 0.737.

(b) In the book p every surprise is 1, so H(q, p) = 1. The entropy of q is 0.469. So D(q, p) = 0.531.

(c) If the coin is fair, each throw brings on the average 0.737 bits against "0.9". If it is the other coin, each throw brings 0.531 bits against "fair". A fair coin is found out faster, since tails speaks very clearly against 0.9.

(d) D(p, q) has no limit, since half of all throws have the surprise ∞. The other way round: 1 · log₂(1/0.5) = 1 bit. One tail refutes "always heads" at once. "Always heads" can refute the fair coin only slowly, a bit at each throw.

**Check.** Directly: 0.5 · log₂(0.5/0.9) + 0.5 · log₂(0.5/0.1) = −0.424 + 1.161 = 0.737. ✓

**Answer:** (a) 1.737 and 0.737. (b) 1 and 0.531. (c) Evidence for each throw. (d) ∞ and 1.

</details>

**5.** A snack machine reports each sale: water 0.4, coffee 0.2, tea 0.2, soup 0.1, juice 0.1.

- (a) Tie together as in Example 1. On the way you have choices. Show that there is a code with the lengths 2, 2, 2, 3, 3 and one with 1, 2, 3, 4, 4.
- (b) Find both means and the entropy.
- (c) The line sends at a steady speed, only a little faster than the mean demands. But the machine sells in bursts. Which of the two codes do you take, and why?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Soup and juice give 0.2. Now there are 0.4 and three times 0.2. *Tie coffee and tea together:* 0.4. Then 0.4, 0.4 and 0.2 are left. The knot (soup, juice) goes together with one of the 0.4, for instance with water. This gives the lengths 2 for water, 2 and 2 for coffee and tea, 3 and 3. *Or tie the knot (soup, juice) to the tea:* 0.4. Then to the coffee: 0.6. Then to the water. This gives 1, 2, 3, 4, 4.

(b) 0.8 · 2 + 0.2 · 3 = 2.2, and 0.4 + 0.4 + 0.6 + 0.4 + 0.4 = 2.2. The entropy is 0.4 · 1.322 + 0.4 · 2.322 + 0.2 · 3.322 = 2.122.

(c) The first. The means are the same, but the scatter is not. The variance of the length is 0.8 · 0.2² + 0.2 · 0.8² = 0.16 for the first code and 0.4 · 1.2² + 0.2 · 0.2² + 0.2 · 0.8² + 0.2 · 1.8² = 1.36 for the second. If ten people in a row buy soup, the second one sends 40 signs and the first one 30. What cannot be sent at once has to wait in a memory, and that must be larger for the second.

**Check.** Knots of the first: 0.2 + 0.4 + 0.6 + 1 = 2.2. Knots of the second: 0.2 + 0.4 + 0.6 + 1 = 2.2. ✓

**Answer:** (a) As shown. (b) 2.2 and 2.2 against 2.122. (c) The first, its variance is 0.16 and not 1.36.

</details>

### In the wild

**6.** One of twelve coins is false. It is a little heavier or a little lighter than the others. You want to know which coin it is and whether it is too heavy or too light. You have a balance with two pans and no weights. In each weighing you learn: left heavier, right heavier, or level.

- (a) How many cases are there, and how many bits are open? How many weighings do you need at least?
- (b) How many bits does the first weighing bring on the average, if you put 6 against 6, 4 against 4, or 3 against 3?
- (c) With thirteen coins the count of (a) still allows three weighings. Show that it does not work all the same.
- (d) What is a good question, in general?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "How many attempts are needed at least" is a question about information. Count the bits that are open, and the bits that one answer can bring at most.

(a) Each of the twelve can be too heavy or too light: 24 cases, all equally likely, so log₂ 24 = 4.585 bits. A weighing has three answers and brings at most log₂ 3 = 1.585 bits. 4.585/1.585 = 2.9, so three weighings at least. (It is possible with three, but this calculation does not prove that.)

(b) *6 against 6:* never level, left and right with 1/2 each: 1 bit. *4 against 4:* left 8/24, right 8/24, level 8/24, that is 1.585 bits. *3 against 3:* 6/24, 6/24 and 12/24, that is 1.5 bits. So 4 against 4 is the best beginning. After it 8 cases are left, whatever happens.

(c) 26 cases are fewer than 27. But put k coins on each side. (Different numbers are useless, since then the side with more coins goes down in any case.) Then 2k cases remain if it tips, and 26 − 4k if it stays level. For the last two weighings at most 9 cases may be left. So 2k ≤ 9 gives k ≤ 4, and then 26 − 16 = 10 are left if it stays level. With k = 5 it is 10 if it tips. *The budget would be large enough, but it cannot be divided so evenly.*

(d) One whose answers are all as equally likely as possible. A question that is nearly certain to be answered with "no" is a weak one, even if a "yes" would settle everything.

**Check.** 3 · 1.585 = 4.755 is more than 4.585. ✓

**Answer:** (a) 24 cases, 4.585 bits, at least 3. (b) 1, 1.585 and 1.5 bits. (c) In one of the outcomes at least 10 cases are left, and two weighings separate only 9. (d) One with answers that are equally likely.

</details>

**7.** Two weather apps say for each day how likely rain is. App A always says 0.8 for the case that it takes for more likely, and it is right on 8 days of 10. App B always says 1, and it is right on 9 days of 10.

- (a) Each app shall be judged by its mean surprise at what really happened. Calculate it for both.
- (b) What should B say in place of 1, so that its mean surprise becomes as small as possible? How small does it become?
- (c) B does not want to be so modest and says 0.99. What does this pride cost? What would too much modesty cost, 0.8?
- (d) Somebody says: "One should simply count how often each app was right." What does one lose?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A forecast with chances is a book q. What happens is the world p. The mean surprise is the cross-entropy, and what is above the entropy is D.

(a) A: 0.8 · 0.322 + 0.2 · 2.322 = 0.722 bits. B: on one day of ten something happens to which it has given the chance 0. Its surprise has no limit, and so has the mean.

(b) If it is right with 0.9, it should say 0.9. Then the book is right, D = 0, and the mean surprise is the entropy, 0.469. *Honesty is the best strategy, and not because of morals. No other number gives a smaller mean.* B is the better app, and it hides this behind its claim.

(c) With 0.99: 0.9 · 0.0145 + 0.1 · 6.644 = 0.677. That is 0.208 bits too much. With 0.8: 0.9 · 0.322 + 0.1 · 2.322 = 0.522. That is 0.053 too much. Too much pride costs four times as much as too much modesty here.

(d) Then B would win with 9 against 8, and nobody would find out that its "certain" is wrong on one day in ten. For a picnic that hardly matters. For somebody who must close a pass it does.

**Check.** D for 0.8 directly: 0.9 · log₂(0.9/0.8) + 0.1 · log₂(0.1/0.2) = 0.153 − 0.1 = 0.053. ✓

**Answer:** (a) 0.722 and ∞. (b) 0.9; 0.469. (c) 0.208 and 0.053. (d) Whether the stated certainty is true.

</details>

**8.** A company sells a program that "makes every file at least ten per cent shorter, whatever it contains, and gives it back without any change".

- (a) How many files with exactly n bits are there? How many files are there that have fewer than n bits? What follows?
- (b) Show: of all files with n bits, fewer than one in 500 can become shorter by 10 bits or more.
- (c) Real packing programs often save half. How does that go together with (b)?
- (d) Somebody packs a file twice. Somebody else encrypts a file first and packs it afterwards. What will they see?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "Without any change" means that no two files may be packed into the same one. So one can count.

(a) $$2^n$$ files with n bits. With fewer bits there are 1 + 2 + 4 + … + $$2^{n-1}$$ = $$2^n-1$$. That is one too few. So at least one file cannot become shorter, even if all short files are used. And if one file becomes shorter by packing, some other one has to become *longer*: if none did, the short files alone would already fill all short places.

(b) The packed file has at most n − 10 bits. Of those there are $$2^{n-9}-1$$. That is less than $$2^{n-9}/2^n=1/512$$ of all files.

(c) Real files are not drawn by chance from all files. Texts and pictures are a tiny part of all possible files, and they are full of repetition. The program has a book in which such files have a large chance and hence short words. *It pays with longer words for files that nobody has.*

(d) The first pass has taken out what could be guessed. What remains looks like noise, with nearly the full entropy, and the second pass finds nothing. A good encryption also makes a file look like noise. So packing afterwards saves nothing. Pack first, then encrypt.

**Check.** For n = 3: 8 files, and 1 + 2 + 4 = 7 shorter ones, if the empty one is counted. ✓

**Answer:** (a) $$2^n$$ and $$2^n-1$$, so the promise is false. (b) Fewer than 1/512. (c) Real files are a small, uneven part. (d) Nothing more is saved.

</details>

**9.** The safe in a hotel room wants a code of four digits. Of all guests 10 per cent take 1234, 5 per cent take 0000, and 35 per cent take a birthday (366 possibilities, equally likely). The other half types something at random.

- (a) Find the entropy of the code. (Treat the four groups as separate.) Compare it with four digits at random.
- (b) How many equally likely codes would have the same entropy? How likely would a thief be to succeed with five attempts then?
- (c) How likely is it really?
- (d) Which number describes the danger better than the entropy? What helps?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Entropy is a mean over all guests. A thief does not try the average guest. They begin at the top of the list.

(a) The surprises: 1234 has log₂ 10 = 3.32, 0000 has log₂ 20 = 4.32. A certain birthday has the chance 0.35/366, so 10.03 bits. A certain random code has 0.5/10,000, so 14.29 bits.

$$\begin{aligned} H &= 0.1\cdot3.32+0.05\cdot4.32 \\[2pt] &\quad{}+0.35\cdot10.03+0.5\cdot14.29 \\[2pt] &= 11.2\ \text{bits} \end{aligned}$$

With digits at random it is log₂ 10,000 = 13.3 bits.

(b) $$2^{11.2}$$ is about 2,350. Five attempts would open 5/2,350 = 0.2 per cent of the safes.

(c) 1234, 0000 and three birthdays: 0.10 + 0.05 + 3 · 0.35/366 = 0.153. *Fifteen per cent, seventy times as much.* The loss of two bits looked harmless.

(d) The surprise of the most frequent code, here 3.3 bits. It says how well the best single attempt works. It helps if the safe locks after three wrong attempts, but not enough, since the first two already open 15 per cent. It helps much more if the safe refuses 1234 and 0000, or if the hotel gives out a random code.

**Check.** The entropy of the four groups alone is not enough: inside the groups the choice is open, too. 3.51 bits come from the birthdays and 7.14 from the random ones, together with 0.33 and 0.22 that is 11.2. ✓

**Answer:** (a) 11.2 against 13.3. (b) About 2,350; 0.2 per cent. (c) 15 per cent. (d) The surprise of the top code, 3.3 bits; forbid it or give out random codes.

</details>

**10.** One part in a hundred from a machine is bad. After a repair it may be that two in a hundred are bad. You test one part after the other and want to have odds of 20 : 1 for one of the two, starting with 1 : 1.

- (a) If the machine has become worse, how many bits does one part bring on the average? About how many parts do you need?
- (b) And if it has not become worse?
- (c) For chances p and q that are close together, D is about $$(p-q)^2/(2q(1-q))$$ in nats. Test it with 0.55 and 0.5. Compare the number of parts with n = 7.84σ²/d² from lesson 14.13.
- (d) A part is bad if its diameter is off by more than a limit. How could one decide with far fewer parts?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** "How many observations until one knows?" Divide the evidence that is wanted by the evidence that each one brings. That is D, with the true world first.

(a) D = 0.02 · log₂ 2 + 0.98 · log₂(0.98/0.99) = 0.02 − 0.01435 = 0.00565 bits. Wanted are log₂ 20 = 4.32 bits. So about 4.32/0.00565 = 765 parts.

(b) D = 0.01 · log₂(1/2) + 0.99 · log₂(0.99/0.98) = −0.01 + 0.0145 = 0.0045 bits. About 960 parts.

(c) 0.05²/(2 · 0.25) = 0.005. The exact value is 0.00501 nats. So the number of parts is ln 20 divided by this, which is 6.0σ²/d² with σ² = q(1 − q) and d = p − q. It has the same form as 7.84σ²/d². *Half the difference needs four times the parts*, in both ways of thinking.

(d) Do not count bad parts, but measure every diameter. "Good" or "bad" throws away nearly everything that the gauge knows. If the mean has moved by half a σ, one diameter brings 0.5²/2 = 0.125 nats or 0.18 bits (problem 11), so 24 parts are enough. *Before you ask for more data, ask for better ones.*

**Check.** In (a) one bad part brings 1 bit, a good one −0.0146. In 765 parts there are 15.3 bad ones: 15.3 − 749.7 · 0.01464 = 4.3. ✓

**Answer:** (a) 0.00565 bits, about 765. (b) 0.0045 bits, about 960. (c) 0.005 against 0.00501; the same law with 1/d². (d) Measure instead of counting.

</details>

### Stretch

**11.** For a density f one also writes h = −∫f(x) log₂ f(x) dx.

- (a) Show that a bell with the scatter σ has $$h=\log_2(\sigma\sqrt{2\pi e})$$. Calculate it for body heights with σ = 7 cm, once in centimetres and once in metres. What do you notice?
- (b) Show that two bells with the same σ and the means a and b have D = (a − b)²/(2σ²) in nats. What happens to D if one changes the unit?
- (c) A network predicts for each x a number f(x). Its book says: "y is a bell around f(x) with a fixed σ". What does it mean, then, to make the cross-entropy small?
- (d) For bells with the same mean, σ for the world and τ for the book, D = ln(τ/σ) + σ²/(2τ²) − 1/2. Compare σ = 1, τ = 2 with σ = 2, τ = 1. Which error is worse?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Take natural logarithms first. −ln f(x) = ln(σ√(2π)) + (x − μ)²/(2σ²). The mean of (x − μ)² is σ², so the mean of the last term is 1/2. Together ln(σ√(2π)) + ½ = ln(σ√(2πe)).

√(2πe) = 4.133. In centimetres: log₂ 28.93 = 4.85. In metres: log₂ 0.2893 = −1.79. *It depends on the unit, and it can be negative.* So h is no number of questions. A height has infinitely many digits, and to know all of them one would need infinitely many questions. h only says how one spread compares with another. With an accuracy of 1 cm one needs about 4.85 bits, with 1 mm log₂ 10 = 3.32 more.

(b) The mean of ln(f/g) under the bell around a: the roots cancel, and what stays is the mean of (x − b)² − (x − a)², divided by 2σ². The mean of (x − a)² is σ², that of (x − b)² is σ² + (a − b)². The difference is (a − b)². In another unit a − b and σ get the same factor, and it cancels. *D does not depend on the unit.* So with densities, use D and mutual information and do not trust h alone.

(c) The surprise at y is ln(σ√(2π)) + (y − f(x))²/(2σ²). The first part is fixed. So the network makes the mean of the squared errors small. *Least squares is cross-entropy with a bell as the book.* (That was Gauss's reason in lesson 14.11.)

(d) σ = 1, τ = 2: ln 2 + 1/8 − 1/2 = 0.318. σ = 2, τ = 1: −ln 2 + 2 − 1/2 = 0.807. A book that is too narrow is worse. It takes for impossible what happens again and again.

**Check.** (a) log₂ 100 = 6.64, and 4.85 − (−1.79) = 6.64. ✓

**Answer:** (a) 4.85 and −1.79 bits; h depends on the unit. (b) As shown; nothing. (c) Least squares. (d) 0.318 and 0.807, too narrow is worse.

</details>

**12.** In a dry land every day is sunny with 0.9 and has rain with 0.1, independently. A report covers 100 days.

- (a) Which single report is the most likely one, how likely is it, and how large is its surprise?
- (b) How large is the surprise of one report with exactly 10 days of rain? Compare it with 100 · H.
- (c) There are about 1.73 · 10¹³ reports with exactly 10 days of rain. How likely is it that one of them comes?
- (d) Number all reports with at most 16 days of rain. There are 1.65 · 10¹⁸ of them, and one of them comes in 97.9 cases of 100. How many signs does a number need? What is a complete code for 100 days, then, and what does it cost on the average?
- (e) Why is the result of (d) still above 46.9, and what happens with 10,000 days?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 100 days of sun. Its chance is 0.9¹⁰⁰ = 0.0000266, and its surprise is 100 · 0.152 = 15.2 bits.

(b) 90 · 0.152 + 10 · 3.322 = 46.9 bits. That is exactly 100 · 0.469. *Every report with the right share of rain has the surprise 100 · H.* The order plays no part.

(c) Each has the chance 0.9⁹⁰ · 0.1¹⁰ = 7.62 · 10⁻¹⁵. Times 1.73 · 10¹³ that is 0.13. The most likely single report hardly ever comes, since there is only one of it. *What is expected is not the most likely thing, but one of the many usual ones.*

(d) log₂(1.65 · 10¹⁸) = 60.5, so 61 signs. One more sign in front says "it is in the list" or "it is not", and in the second case the 100 days follow as they are. The mean is 0.979 · 62 + 0.021 · 101 = 62.8 signs, in place of 100.

(e) The list has to hold 16 days of rain, although 10 are expected, because 100 days scatter by √(100 · 0.1 · 0.9) = 3. With 10,000 days one expects 1,000 and has a scatter of 30. A list up to 1,060 is only 6 per cent too large in the share, and not 60. With this list a day costs about 0.50 signs, in place of 0.63 with 100 days. With more and more days it goes down to 0.469. This is the law of large numbers from [lesson 14.10](/math/probability-and-statistics/the-law-of-large-numbers-and-the-central-limit-theorem/) at work, and it is how Shannon proved his theorem.

**Check.** log₂(1.73 · 10¹³) = 44.0, a little less than 46.9, for these reports are only a part of the usual ones. ✓

**Answer:** (a) All sunny, 0.0000266, 15.2 bits. (b) 46.9 bits, the same. (c) 0.13. (d) 61 signs, 62.8 with the sign in front. (e) The scatter; the share of it goes to 0.

</details>

**13.** Every evening three boats race. You know their true chances p = (0.5, 0.3, 0.2). A bookmaker believes q = (0.25, 0.25, 0.5) and pays fairly by this belief: whoever puts 1 on a boat with the chance q gets 1/q back if it wins. You divide *all* your money among the three boats, with the shares b.

- (a) With which factor is your money multiplied if boat i wins? Can you ever lose everything?
- (b) Show that the mean of the logarithm of this factor is D(p, q) − D(p, b). Which b is the best?
- (c) How large is it for this race? What becomes of 1 dollar in ten evenings?
- (d) You do not know p exactly and believe r = (0.7, 0.2, 0.1). Do you still win?
- (e) A real bookmaker keeps 10 per cent. What changes?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) You get $$b_i/q_i$$ times your money. As long as every boat gets something, you never lose everything.

(b) The mean of the logarithm can be written as a difference, since the logarithms of p cancel:

$$\begin{aligned} \sum p_i\log_2\frac{b_i}{q_i} &= \sum p_i\log_2\frac{p_i}{q_i} \\[4pt] &\quad{}-\sum p_i\log_2\frac{p_i}{b_i} \end{aligned}$$

The first sum is D(p, q). The second sum is D(p, b). It is never negative and is 0 for b = p. *So bet as you believe, and look neither at the favourite nor at the odds.* It is Kelly's idea from lessons 8.5 and 9.11, now for several boats.

(c) 0.5 · log₂ 2 + 0.3 · log₂ 1.2 + 0.2 · log₂ 0.4 = 0.5 + 0.0789 − 0.2644 = 0.3145 bits. In ten evenings that is 3.145 doublings, a factor of about 8.8 for a usual course. *D is the speed at which knowledge becomes money.*

(d) D(p, r) = 0.5 · log₂(5/7) + 0.3 · log₂ 1.5 + 0.2 · log₂ 2 = −0.2427 + 0.1755 + 0.2 = 0.133. So 0.3145 − 0.1328 = 0.182 bits remain. *You need not be right. You must be less wrong than the bookmaker.*

(e) Every factor is multiplied by 0.9, so each evening costs log₂(1/0.9) = 0.152 bits. With the right p there still are 0.16 bits, with r only 0.03. Against a bookmaker with a better book, everything is lost in the long run. (Then one would not bet all the money any more, but keep something back.)

**Check.** With b = q every factor is 1: you win and lose nothing. The formula says D(p, q) − D(p, q) = 0. ✓

**Answer:** (a) $$b_i/q_i$$; no. (b) b = p. (c) 0.3145 bits, about 8.8 dollars. (d) Yes, 0.182 bits. (e) 0.152 bits less each evening.

</details>

## In a paper

David A. Huffman, "A Method for the Construction of Minimum-Redundancy Codes", Proceedings of the I.R.E., volume 40, September 1952, pages 1098 to 1101. In 1951 Huffman was a student at the Massachusetts Institute of Technology. In the course of Robert Fano one could write a paper in place of the examination, and one of the subjects was: find the best code. Fano did not say that nobody had solved this problem yet, he himself included. Huffman was near to giving up when the idea came. The paper is four pages long and has no formula more difficult than a mean.

**The task.** Huffman calls the list of all messages the *ensemble*, their number N, and the mean length of a word $$L_{av}$$. The code is to be read without any gaps or marks: "no additional indication is necessary to specify where a message code begins and ends once the starting point of a sequence of messages is known." About Shannon and Fano he says that their methods prove what is possible in the limit, and that they "are not optimum". Fano began at the top of the tree and divided the messages into two halves as equal as possible. *Huffman began at the bottom.*

**The idea.** You know it from Example 1. The two least probable messages get words of the same length that differ only in the last sign. Then "these two messages are equivalent to a single composite message", and the task has become smaller by one.

**Count along.** The example in the paper has 13 messages:

| chance | signs | word |
| --- | --- | --- |
| 0.20 | 2 | 10 |
| 0.18 | 3 | 000 |
| 0.10 | 3 | 011 |
| 0.10 | 3 | 110 |
| 0.10 | 3 | 111 |
| 0.06 | 4 | 0101 |
| 0.06 | 5 | 00100 |
| 0.04 | 5 | 00101 |
| 0.04 | 5 | 01000 |
| 0.04 | 5 | 01001 |
| 0.04 | 5 | 00110 |
| 0.03 | 6 | 001110 |
| 0.01 | 6 | 001111 |

The first knot is 0.03 + 0.01 = 0.04, and the next ones are 0.08, 0.08, 0.10, 0.14, 0.18, 0.20, 0.24, 0.36, 0.40, 0.60 and 1.00.

Huffman has a picture for what happens. Trickles flow together into brooks and brooks into a river, and an insect floats downstream and puts up a sign at each place where two waters meet. The word for a message is what "the insect must remember in order to work his way back upstream".

**Work it.**

- (a) Find the mean length in two ways, from the table and from the knots. Why must both be the same?
- (b) The entropy does not stand in the paper. Calculate it. How much of the 3.42 signs is lost?
- (c) From his conditions Huffman derives a rule (e): "Each possible sequence of L(N) − 1 digits must be used either as a message code or must have one of its prefixes used as a message code." (L(N) is the length of the longest word, here 6. A prefix is a beginning.) Test it with 00111.
- (d) At the end he takes four signs, 0, 1, 2 and 3, for eight messages with the chances 0.22, 0.20, 0.18, 0.15, 0.10, 0.08, 0.05 and 0.02. Now four are tied together each time, but the *first* knot has only two. The lengths are 1, 1, 1, 2, 2, 2, 3, 3. Find the mean. What would it be if one began with four and had only two left for the last knot?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) From the table: 0.40 + 0.54 + 0.90 + 0.24 + 0.30 + 0.80 + 0.18 + 0.06 = 3.42. From the knots: 0.04 + 0.08 + 0.08 + 0.10 + 0.14 + 0.18 + 0.20 + 0.24 + 0.36 + 0.40 + 0.60 + 1.00 = 3.42. Each knot gives one more sign to everything that lies upstream of it. *This is also why the method is right:* the mean length of the large task is that of the smaller one plus the first knot. The knot is fixed, so the best code for the small task gives the best code for the large one.

(b) $$\begin{aligned} H &= 0.2\cdot2.322+0.18\cdot2.474 \\[2pt] &\quad{}+0.3\cdot3.322+0.12\cdot4.059 \\[2pt] &\quad{}+0.16\cdot4.644+0.03\cdot5.059 \\[2pt] &\quad{}+0.01\cdot6.644=3.355 \end{aligned}$$

Only 0.065 signs are lost, two per cent. The budget is spent: 1/4 + 4/8 + 1/16 + 5/32 + 2/64 = 1. So 0.065 is the divergence from the true chances to those that the code believes, 1/4, 1/8, 1/16 and so on.

(c) 00111 has five digits. It is no word of the table. Its beginnings are 0, 00, 001 and 0011, and none of them is a word either. *His own code breaks his rule.* 00111 is the beginning of two words, 001110 and 001111. The rule needs a third possibility: "or be itself the beginning of a word".

(d) 0.60 · 1 + 0.33 · 2 + 0.07 · 3 = 1.47. If one begins with four: 0.02 + 0.05 + 0.08 + 0.10 = 0.25. Left are 0.25, 0.22, 0.20, 0.18, 0.15. Then 0.15 + 0.18 + 0.20 + 0.22 = 0.75. The last knot has only 0.75 and 0.25. The mean is 0.25 + 0.75 + 1 = 2.00. *Two places in the tree stay empty, and they must lie at the bottom, where they cost least.* At the top they throw away half of the most valuable signs. (With four signs the limit is H/2 = 1.377, since such a sign can carry two bits.)

</details>

{% include figure.html name="in-thirteen" caption="Above, the thirteen chances of the paper. Below, what the code believes: a word with 2 signs stands for 1/4, one with 3 signs for 1/8. In no line do the two differ by a factor of 2." %}

**What came out.** The method is optimal, it can be done with paper and pencil in ten minutes, and it is still in use after more than seventy years: in zip files, in PNG and JPEG pictures and in MP3 music it packs the last step. For chances like 0.99 and 0.01 it is bad, for no word can have less than one sign. Then one ties many things together to one word, as in Step 4, or uses later methods that spread one sign over several things.

**Read closely.** Three things.

*The rule that says too much.* You have found it in (c). In the text before it Huffman speaks of a sequence that is not used as a word "or which is not a prefix of a message code". So he knew the third possibility, and it was lost in the summary. The method does not suffer from it. But whoever writes a program that checks codes by rule (e) will reject the best ones. *Take a rule from the place where it is derived, not from the list in the box, and try it on the author's own example.*

*Necessary or only convenient?* From the wish that nothing more is needed to find the ends of the words Huffman concludes that it "necessitates" that no word is the beginning of another. In problem 3 you have seen a code that breaks this and can still be read, only later: 1, 10, 100, 1000. If the end has to be recognised *at once*, the conclusion is right. That nothing is lost by this was proved by McMillan only four years later. An unspoken "at once" has slipped in.

*What is compared with what.* The title speaks of the smallest *redundancy*, that is, of what lies above the entropy. But the word entropy does not occur, and neither does the number 3.355. The paper proves that no other code is better. It does not say how good the best one is. For this you need the other half, Shannon's limit. *"The best that is possible with this method" and "near the limit" are two statements,* and many papers show only the first.

**Four things for a reader.** First, which list is the world and which is the book? Second, which logarithm, and per what: per letter, per word, per picture? Third, were the chances known or counted, and from how many cases? Fourth, against which limit is the result compared, or only against other methods?

## In code

Optional. Nothing later depends on it.

The program ties the two smallest numbers together again and again, first with the thirteen messages of the paper. Then it joins one to six days in the valley into one word.

```python
"""Huffman's best code, and how close it comes to the entropy."""

import heapq
import itertools
import math


def entropy(chances):
    return sum(p * math.log2(1 / p) for p in chances if p > 0)


def best_lengths(chances):
    """Tie the two smallest together until one is left."""
    knots = [(p, i, [i]) for i, p in enumerate(chances)]
    heapq.heapify(knots)
    lengths = [0] * len(chances)
    number = len(chances)
    while len(knots) > 1:
        p, _, left = heapq.heappop(knots)
        q, _, right = heapq.heappop(knots)
        for i in left + right:
            lengths[i] += 1
        heapq.heappush(knots, (p + q, number, left + right))
        number += 1
    return lengths


def mean_length(chances):
    return sum(p * n for p, n in zip(chances, best_lengths(chances)))


if __name__ == "__main__":
    paper = [0.20, 0.18, 0.10, 0.10, 0.10, 0.06, 0.06]
    paper += [0.04, 0.04, 0.04, 0.04, 0.03, 0.01]
    print("Huffman's lengths:", *best_lengths(paper))
    print(f"mean {mean_length(paper):.3f}, entropy {entropy(paper):.3f}")

    valley = [0.7, 0.15, 0.1, 0.05]
    print(f"\nvalley, entropy {entropy(valley):.4f}")
    print("days in one word   words   signs a day")
    for days in range(1, 7):
        lists = itertools.product(valley, repeat=days)
        long = [math.prod(x) for x in lists]
        print(f"{days:9} {len(long):15} {mean_length(long) / days:11.4f}")
```

It prints:

```text
Huffman's lengths: 2 3 4 3 3 4 4 5 5 5 5 5 5
mean 3.420, entropy 3.355

valley, entropy 1.3190
days in one word   words   signs a day
        1               4      1.4500
        2              16      1.3287
        3              64      1.3370
        4             256      1.3239
        5            1024      1.3268
        6            4096      1.3230
```

The lengths are not those of the paper, and yet the mean is the same, 3.42. Where two numbers are equal the program has chosen differently from Huffman. *There is more than one best code.* This one has no word with six signs, so it is even a little more convenient. In the lower table you see the 1.337 of Step 4: longer words help in the long run, but not at each step.

**Your turn.** Step 6 says that a list of days brings 0.5 bits each day for the north side if it comes from there, and 0.625 bits for the south side if it comes from there. Draw days by chance and look how fast these means show themselves.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
import random


def evidence(true, other, days, rng):
    """Mean number of bits for the true list that one day brings."""
    kinds = range(len(true))
    seen = rng.choices(kinds, weights=true, k=days)
    return sum(math.log2(true[i] / other[i]) for i in seen) / days


north = [1 / 8, 1 / 2, 1 / 4, 1 / 8]
south = [1 / 2, 1 / 4, 1 / 8, 1 / 8]
rng = random.Random(5)
print("  days   north is true   south is true")
for days in (10, 100, 1000, 100_000):
    a = evidence(north, south, days, rng)
    b = evidence(south, north, days, rng)
    print(f"{days:6} {a:13.3f} {b:15.3f}")
```

```text
  days   north is true   south is true
    10         0.400           1.000
   100         0.360           0.470
  1000         0.428           0.685
100000         0.501           0.626
```

A single day brings +1, 0 or −2 bits, so the mean is unsteady for a long time. But the *sum* grows, and nothing else counts for the decision. After a hundred days there are 36 bits for the north, which is more than ten thousand million to one.

</details>
